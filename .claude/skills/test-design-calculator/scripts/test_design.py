#!/usr/bin/env python3
"""Plan an A/B test before launch and check its split on launch day.

Python 3 standard library only. Four commands:

  size     users needed for a conversion-rate test (two proportions)
  revenue  users needed for a revenue-per-install test (two means, from a standard deviation)
  srm      sample ratio mismatch check: observed users per arm against the planned split
  dates    the readout dates of experiment-readout from a start date and trial length

Examples:
  python3 test_design.py size --baseline 0.04 --mde 0.15 --split 50,50 --daily 900 \
      --sprint-holdout 10 --start 2027-01-11 --trial-days 7
  python3 test_design.py revenue --mean 0.50 --sd 3.8 --mde 0.15 --split 50,50 --daily 900 --sprint-holdout 10
  python3 test_design.py srm --observed 4120,3985 --planned 50,50
  python3 test_design.py dates --start 2027-01-11 --trial-days 7 --days 21
  python3 test_design.py --self-test

Conventions:
  --split lists the planned shares of every arm of the test in percent, control first (e.g. 50,50).
  The sprint holdout is not an arm of any test: it is one audience above every sprint decision
  (experiment-launch). --sprint-holdout 10 takes its share off --daily (a floor: after the sprint's
  day 30 no new install joins the holdout). Only when the app cannot set the holdout attribute does
  a test carry its own holdout arm: then give it as the last share and add --holdout-arm
  (e.g. --split 45,45,10 --holdout-arm); the holdout arm is not compared, but it counts in the total.
  --mde is relative (0.15 = 15% of the baseline) unless --absolute is given.
"""
import argparse
import math
import sys
from datetime import date, timedelta
from statistics import NormalDist

N = NormalDist()

# Readout timing of experiment-readout, kept here so the dates match it.
MIN_ENROLMENT_DAYS = 14   # the cohort is the installs of at least the first 14 full days
REFUND_LAG_DAYS = 3       # "the call" waits trial length + 3 days for refunds and first charges
PROOF_DAY = 35            # revenue per install at day 35 proves the winner

SRM_STOP_P = 0.01         # experiment-readout's line: below it the split is broken; stop and find out why


# ---------------------------------------------------------------- maths

def z(p):
    return N.inv_cdf(p)


def gammq(a, x):
    """Regularized upper incomplete gamma Q(a, x) (Numerical Recipes), for chi-square p-values."""
    if x < 0 or a <= 0:
        raise ValueError("bad arguments to gammq")
    if x == 0:
        return 1.0
    gln = math.lgamma(a)
    if x < a + 1:  # series for P, then Q = 1 - P
        ap, s, d = a, 1.0 / a, 1.0 / a
        for _ in range(1000):
            ap += 1
            d *= x / ap
            s += d
            if abs(d) < abs(s) * 1e-15:
                break
        return max(0.0, 1.0 - s * math.exp(-x + a * math.log(x) - gln))
    b = x + 1 - a          # continued fraction for Q
    c = 1 / 1e-300
    d = 1 / b
    h = d
    for i in range(1, 1000):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        d = 1e-300 if abs(d) < 1e-300 else d
        c = b + an / c
        c = 1e-300 if abs(c) < 1e-300 else c
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-15:
            break
    return math.exp(-x + a * math.log(x) - gln) * h


def chi2_sf(chi, df):
    return gammq(df / 2.0, chi / 2.0)


def n_two_props(p1, p2, alpha=0.05, power=0.8, ratio=1.0):
    """Users in the control arm for a two-sided two-proportion z-test; treatment arm = ratio x that.

    Pooled variance under the null, unpooled under the alternative (the usual textbook formula,
    as in Fleiss / Evan Miller's calculator)."""
    if not (0 < p1 < 1 and 0 < p2 < 1) or p1 == p2:
        raise ValueError("rates must be between 0 and 1 and differ")
    k = ratio
    pbar = (p1 + k * p2) / (1 + k)
    za, zb = z(1 - alpha / 2), z(power)
    num = (za * math.sqrt(pbar * (1 - pbar) * (1 + 1 / k))
           + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2) / k)) ** 2
    return math.ceil(num / (p2 - p1) ** 2)


def n_two_means(sd, delta, alpha=0.05, power=0.8, ratio=1.0):
    """Users in the control arm for a two-sided test of two means with a common sd (normal approx)."""
    if sd <= 0 or delta == 0:
        raise ValueError("sd must be > 0 and the effect not 0")
    za, zb = z(1 - alpha / 2), z(power)
    return math.ceil((za + zb) ** 2 * sd ** 2 * (1 + 1 / ratio) / delta ** 2)


def srm(observed, planned):
    total = sum(observed)
    shares = [p / sum(planned) for p in planned]
    expected = [total * s for s in shares]
    chi = sum((o - e) ** 2 / e for o, e in zip(observed, expected))
    df = len(observed) - 1
    p = chi2_sf(chi, df)
    if p < SRM_STOP_P:
        verdict = "BROKEN (p < 0.01): stop, find the cause, do not read any result"
    else:
        verdict = "OK: the split matches the plan"
    return chi, df, p, expected, verdict


# ---------------------------------------------------------------- planning helpers

def parse_split(text):
    parts = [float(x) for x in text.split(",")]
    if abs(sum(parts) - 100) > 0.01:
        raise SystemExit(f"--split must add up to 100, got {sum(parts)}")
    if any(p <= 0 for p in parts):
        raise SystemExit("--split shares must be > 0")
    return parts


def split_arms(shares, holdout_last):
    if holdout_last and len(shares) >= 3:
        return shares[:-1], shares[-1]
    return shares, 0.0


def readout_dates(start, trial_days, enrol_days):
    enrol = max(enrol_days, MIN_ENROLMENT_DAYS)
    first_trials_end = start + timedelta(days=trial_days)
    enrol_end = start + timedelta(days=enrol)
    call = enrol_end + timedelta(days=trial_days + REFUND_LAG_DAYS)
    proof = enrol_end + timedelta(days=PROOF_DAY)
    return {
        "enrolment ends (last install day + 1)": enrol_end,
        "early look (first trials end)": first_trials_end,
        f"the call (day {trial_days + 1} revenue per install, matured)": call,
        "proof (day 35 revenue per install, last cohort day + 35)": proof,
    }


def plan_report(per_control, compared, holdout, daily, args, label):
    sprint = getattr(args, "sprint_holdout", 0) or 0
    if daily and sprint:
        daily_in = daily * (1 - sprint / 100)
    else:
        daily_in = daily
    ctrl_share = compared[0]
    out = []
    worst_total = 0
    for i, share in enumerate(compared[1:], start=1):
        ratio = share / ctrl_share
        n_treat = math.ceil(per_control * ratio)
        # eligible users needed so that BOTH arms reach their size
        total = math.ceil(max(per_control / (ctrl_share / 100), n_treat / (share / 100)))
        worst_total = max(worst_total, total)
        out.append(f"  arm {i} vs control: control {per_control:,} users, arm {i} {n_treat:,} users")
    out.insert(0, f"{label}")
    if holdout:
        out.append(f"  eligible users needed in total (all arms incl. the test's holdout arm {holdout:g}%): "
                   f"{worst_total:,}")
    else:
        out.append(f"  eligible users needed in total (all arms): {worst_total:,}")
    if daily:
        if sprint:
            out.append(f"  sprint holdout {sprint:g}% of new installs sits outside the test: {daily:,} a day at the "
                       f"trigger -> {daily_in:,.0f} a day in the test (a floor: after day 30 none join the holdout)")
        days = math.ceil(worst_total / daily_in)
        weeks = math.ceil(days / 7) * 7
        run = max(weeks, MIN_ENROLMENT_DAYS)
        out.append(f"  at {daily_in:,.0f} eligible users a day: {days} days; run full weeks, at least "
                   f"{MIN_ENROLMENT_DAYS} days -> enrol for {run} days")
        if run > 56:
            out.append("  WARNING: more than 8 weeks. Test a bigger change (larger effect), a higher-traffic "
                       "trigger, or fewer arms; do not plan to stop early.")
        if args.start:
            for k, v in readout_dates(date.fromisoformat(args.start), args.trial_days, run).items():
                out.append(f"  {k}: {v.isoformat()}")
    return "\n".join(out)


# ---------------------------------------------------------------- commands

def cmd_size(args):
    shares = parse_split(args.split)
    compared, holdout = split_arms(shares, args.holdout_arm)
    p1 = args.baseline
    p2 = p1 + args.mde if args.absolute else p1 * (1 + args.mde)
    alpha = args.alpha / max(1, len(compared) - 1) if args.bonferroni else args.alpha
    # size the control on the smallest treatment arm relative to control (the hardest comparison)
    ratio = min(compared[1:]) / compared[0]
    n_ctrl = n_two_props(p1, p2, alpha, args.power, ratio)
    label = (f"Conversion test: baseline {p1:.4f} -> {p2:.4f} "
             f"({'absolute' if args.absolute else 'relative'} effect {args.mde:g}), "
             f"alpha {alpha:.4g} two-sided, power {args.power:g}, split {args.split}")
    print(plan_report(n_ctrl, compared, holdout, args.daily, args, label))


def cmd_revenue(args):
    shares = parse_split(args.split)
    compared, holdout = split_arms(shares, args.holdout_arm)
    delta = args.mde if args.absolute else args.mean * args.mde
    alpha = args.alpha / max(1, len(compared) - 1) if args.bonferroni else args.alpha
    ratio = min(compared[1:]) / compared[0]
    n_ctrl = n_two_means(args.sd, delta, alpha, args.power, ratio)
    label = (f"Revenue per install test: mean {args.mean:g}, sd {args.sd:g}, effect {delta:.4g} "
             f"({'absolute' if args.absolute else 'relative ' + format(args.mde, 'g')}), "
             f"alpha {alpha:.4g}, power {args.power:g}, split {args.split}\n"
             "  (normal approximation; revenue is skewed, so treat this as a floor and read with the "
             "readout's bootstrap)")
    print(plan_report(n_ctrl, compared, holdout, args.daily, args, label))


def cmd_srm(args):
    observed = [int(x) for x in args.observed.split(",")]
    planned = [float(x) for x in args.planned.split(",")]   # any scale: rescaled to shares
    if any(x <= 0 for x in planned):
        raise SystemExit("--planned shares must be > 0")
    if len(observed) != len(planned):
        raise SystemExit("--observed and --planned need the same number of arms")
    chi, df, p, expected, verdict = srm(observed, planned)
    print(f"Sample ratio check: observed {observed}, planned {planned}")
    for i, (o, e) in enumerate(zip(observed, expected)):
        print(f"  arm {i}: observed {o:,}, expected {e:,.0f}, off by {(o - e) / e * 100:+.1f}%")
    print(f"  chi-square {chi:.3f}, df {df}, p = {p:.3g}")
    print(f"  {verdict}")
    return 2 if p < SRM_STOP_P else 0


def cmd_dates(args):
    for k, v in readout_dates(date.fromisoformat(args.start), args.trial_days, args.days).items():
        print(f"{k}: {v.isoformat()}")


# ---------------------------------------------------------------- self-test

def self_test():
    ok = True

    def check(name, cond, got):
        nonlocal ok
        print(("PASS " if cond else "FAIL ") + f"{name}: {got}")
        ok = ok and cond

    # 10% -> 12% (20% relative), 80% power, 5% two-sided: about 3,841 per arm in standard calculators
    n = n_two_props(0.10, 0.12)
    check("two proportions 10% -> 12%", 3800 <= n <= 3900, n)
    # 5% -> 6%: about 8,158 per arm
    n = n_two_props(0.05, 0.06)
    check("two proportions 5% -> 6%", 8100 <= n <= 8250, n)
    # two means, sd 1, delta 0.2: 2 * (1.96 + 0.8416)^2 / 0.04 = 392.4 -> 393
    n = n_two_means(1.0, 0.2)
    check("two means sd 1 delta 0.2", n == 393, n)
    # chi-square survival: chi 3.841, df 1 -> 0.05 ; chi 5.991, df 2 -> 0.05
    p = chi2_sf(3.841, 1)
    check("chi2 sf df1", abs(p - 0.05) < 0.001, round(p, 5))
    p = chi2_sf(5.991, 2)
    check("chi2 sf df2", abs(p - 0.05) < 0.001, round(p, 5))
    p = chi2_sf(40.0, 3)
    check("chi2 sf large chi", 0 < p < 1e-7, p)
    # SRM: exact split passes, 5200/4800 on 50/50 is broken (chi 16, p ~ 6.3e-5)
    _, _, p, _, v = srm([5000, 5000], [50, 50])
    check("srm exact", v.startswith("OK"), round(p, 4))
    _, _, p, _, v = srm([5200, 4800], [50, 50])
    check("srm broken", v.startswith("BROKEN") and abs(p - 6.33e-5) < 1e-5, f"{p:.3g}")
    # one rule, no warning band: 5140/4860 (chi 7.84, p ~ 0.0051) is broken too
    _, _, p, _, v = srm([5140, 4860], [50, 50])
    check("srm broken below 0.01", v.startswith("BROKEN") and 0.001 < p < 0.01, f"{p:.3g}")
    # 5100/4900 (chi 4.0, p ~ 0.0455) passes
    _, _, p, _, v = srm([5100, 4900], [50, 50])
    check("srm ok above 0.01", v.startswith("OK"), f"{p:.3g}")
    # dates: start 2027-01-11, 7-day trial, 14 days enrolment
    d = readout_dates(date(2027, 1, 11), 7, 14)
    check("call date", d["the call (day 8 revenue per install, matured)"] == date(2027, 2, 4),
          d["the call (day 8 revenue per install, matured)"])
    # program lift (experiment-data-pull stage 8): the 30-day holdout cohort is read at day 35
    d = readout_dates(date(2027, 1, 11), 7, 30)
    check("program lift read", d["proof (day 35 revenue per install, last cohort day + 35)"] == date(2027, 3, 17),
          d["proof (day 35 revenue per install, last cohort day + 35)"])
    print("self-test " + ("passed" if ok else "FAILED"))
    return 0 if ok else 1


# ---------------------------------------------------------------- cli

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true", help="run the built-in checks and exit")
    sub = ap.add_subparsers(dest="cmd")

    def common(p):
        p.add_argument("--mde", type=float, required=True,
                       help="smallest effect worth finding; relative (0.15 = 15%%) unless --absolute")
        p.add_argument("--absolute", action="store_true", help="--mde is an absolute difference")
        p.add_argument("--alpha", type=float, default=0.05, help="two-sided significance level (0.05)")
        p.add_argument("--power", type=float, default=0.8, help="power (0.8)")
        p.add_argument("--split", default="50,50",
                       help="planned shares of the test's arms in percent, control first (e.g. 50,50)")
        p.add_argument("--sprint-holdout", type=float, default=0,
                       help="share of new installs in the sprint holdout, taken off --daily (e.g. 10)")
        p.add_argument("--holdout-arm", action="store_true",
                       help="fallback only: the last share is the test's own holdout arm (no attribute possible)")
        p.add_argument("--bonferroni", action="store_true",
                       help="divide alpha by the number of treatment arms (3+ arm tests)")
        p.add_argument("--daily", type=int, default=0, help="eligible users a day reaching the trigger")
        p.add_argument("--start", help="planned start date YYYY-MM-DD (prints the readout dates)")
        p.add_argument("--trial-days", type=int, default=7, help="trial length in days (7)")

    p = sub.add_parser("size", help="users needed for a conversion-rate test")
    p.add_argument("--baseline", type=float, required=True, help="control's rate, e.g. 0.04")
    common(p)
    p = sub.add_parser("revenue", help="users needed for a revenue-per-install test")
    p.add_argument("--mean", type=float, required=True, help="control's revenue per install")
    p.add_argument("--sd", type=float, required=True, help="standard deviation of revenue per install")
    common(p)
    p = sub.add_parser("srm", help="sample ratio mismatch check")
    p.add_argument("--observed", required=True, help="users per arm, comma-separated, same order as --planned")
    p.add_argument("--planned", required=True,
                   help="planned shares, e.g. 50,50 (any scale; rescaled)")
    p = sub.add_parser("dates", help="readout dates from a start date")
    p.add_argument("--start", required=True)
    p.add_argument("--trial-days", type=int, default=7)
    p.add_argument("--days", type=int, default=14, help="enrolment days (at least 14 are used)")

    args = ap.parse_args(argv)
    if args.self_test:
        return self_test()
    if args.cmd == "size":
        cmd_size(args)
    elif args.cmd == "revenue":
        cmd_revenue(args)
    elif args.cmd == "srm":
        return cmd_srm(args)
    elif args.cmd == "dates":
        cmd_dates(args)
    else:
        ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
