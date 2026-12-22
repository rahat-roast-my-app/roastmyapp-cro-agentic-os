#!/usr/bin/env python3
"""Predicted day-180 LTV per install, per arm, with a Bayesian chance to win.

Roastmyapp, experiment-readout skill (19 Dec 2026). Standard library only.

    python3 pltv.py arms.json            # readout table
    python3 pltv.py arms.json --json     # the same as JSON

Why day 180: a weekly and a yearly subscriber earn on different curves. A test called on trial starts or day-8
revenue can pick the arm that loses by month 6. Within 180 days a yearly plan pays once, so its value needs no
renewal guess; only weekly and monthly plans need a retention curve, and that curve comes from the app's own renewals.

The model, per install of an arm:

    pLTV180 = trial_rate x trial_to_paid x value(trial plan)
            + sum over products of direct_rate(product) x value(product)
    value(product) = price x expected payments within 180 days x (1 - store fee) x (1 - refund rate)

Every rate is drawn from its posterior (Beta for rates, Dirichlet for the product mix, Beta for renewals), so the
uncertainty of each input flows into the answer. The output is the mean and 90% credible interval per arm, the lift of
each arm over the control, the chance it beats the control, and the expected loss of shipping it if it is worse.

Input JSON (example.json beside this file is a filled, made-up one):

{
  "horizon_days": 180,
  "store_fee": 0.15,              # Apple / Google cut; 0.15 small business, 0.30 above $1M
  "refund_rate": 0.0,             # share of revenue refunded; per product overrides it
  "draws": 20000,
  "control": "A",
  "products": {
    "yearly":   {"price": 39.99, "period_days": 365},
    "weekly":   {"price": 6.99, "period_days": 7,
                 "first_renewal": [60, 120],          # renewed, eligible (counts, from RevenueCat)
                 "later_retention": [0.72, 0.85]},    # 90% range of each later period's retention
    "lifetime": {"price": 99.0, "period_days": null}  # null = paid once
  },
  "arms": {
    "A": {"installs": 2000, "trials": 60, "trial_product": "yearly",
          "trial_to_paid": {"paid": 12, "ended": 55},          # ended trials only, or
          # "trial_to_paid": {"mean": 0.18, "low80": 0.14, "high80": 0.22},  # a projection with its 80% range
          "direct": {"yearly": 20, "weekly": 15}}
  }
}
"""
import json
import math
import random
import sys


def beta_from_range(mean, low, high, z=1.2816):
    """A Beta with this mean whose 80% range is about (low, high)."""
    sd = (high - low) / (2 * z)
    var = sd * sd
    k = mean * (1 - mean) / var - 1
    if k <= 0:
        k = 2.0
    return mean * k, (1 - mean) * k


def payments_within(horizon, period, r1, q):
    """Expected number of payments within the horizon: the first, then renewals."""
    if not period:
        return 1.0
    n = int(math.ceil(horizon / period))          # billing events on days 0, period, 2 x period ...
    if n <= 1:
        return 1.0
    later = n - 2                                 # renewals after the first renewal
    geo = (1 - q ** (later + 1)) / (1 - q) if q < 1 else later + 1
    return 1.0 + r1 * geo


def dirichlet(alphas):
    g = [random.gammavariate(a, 1.0) for a in alphas]
    s = sum(g)
    return [x / s for x in g]


def quantile(xs, p):
    xs = sorted(xs)
    i = (len(xs) - 1) * p
    lo, hi = int(math.floor(i)), int(math.ceil(i))
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def run(cfg, seed=7):
    random.seed(seed)
    H = cfg.get("horizon_days", 180)
    fee = cfg.get("store_fee", 0.15)
    refund = cfg.get("refund_rate", 0.0)
    draws = cfg.get("draws", 20000)
    products = cfg["products"]
    arms = cfg["arms"]
    control = cfg.get("control", next(iter(arms)))

    # Per-arm priors that do not change between draws
    prep = {}
    for name, a in arms.items():
        ttp = a.get("trial_to_paid", {})
        if "mean" in ttp:
            ta, tb = beta_from_range(ttp["mean"], ttp["low80"], ttp["high80"])
        else:
            prior = cfg.get("trial_to_paid_prior", {"mean": 0.2, "weight": 20})
            ta = prior["mean"] * prior["weight"] + ttp.get("paid", 0)
            tb = (1 - prior["mean"]) * prior["weight"] + ttp.get("ended", 0) - ttp.get("paid", 0)
        direct = a.get("direct", {})
        names = list(products.keys())
        counts = [direct.get(p, 0) for p in names]
        none = a["installs"] - a.get("trials", 0) - sum(counts)
        prep[name] = dict(ta=ta, tb=tb, names=names, alphas=[c + 0.5 / len(names) for c in counts] + [none + 0.5])

    out = {n: [] for n in arms}
    for _ in range(draws):
        # Product values: renewals are shared across arms (one app, one price list)
        val = {}
        for p, d in products.items():
            per = d.get("period_days")
            r1 = q = 0.0
            if per and per < H:
                fr = d.get("first_renewal")
                r1 = random.betavariate(fr[0] + 1, fr[1] - fr[0] + 1) if fr else d.get("first_renewal_rate", 0.5)
                lr = d.get("later_retention", [0.8, 0.8])
                q = random.uniform(lr[0], lr[1])
            pay = payments_within(H, per, r1, q)
            val[p] = d["price"] * pay * (1 - fee) * (1 - d.get("refund_rate", refund))
        for name, a in arms.items():
            pr = prep[name]
            n = a["installs"]
            t = a.get("trials", 0)
            trial_rate = random.betavariate(t + 1, n - t + 1) if n else 0
            ttp = random.betavariate(pr["ta"], pr["tb"])
            mix = dirichlet(pr["alphas"])
            ltv = trial_rate * ttp * val[a.get("trial_product", "yearly")]
            ltv += sum(mix[i] * val[p] for i, p in enumerate(pr["names"]))
            out[name].append(ltv)

    res = {"horizon_days": H, "store_fee": fee, "refund_rate": refund, "draws": draws, "control": control, "arms": {}}
    c = out[control]
    for name, xs in out.items():
        r = {"mean": sum(xs) / len(xs), "low90": quantile(xs, 0.05), "high90": quantile(xs, 0.95)}
        if name != control:
            diff = [x - y for x, y in zip(xs, c)]
            lift = [x / y - 1 for x, y in zip(xs, c) if y > 0]
            r.update({
                "diff_mean": sum(diff) / len(diff),
                "diff_low90": quantile(diff, 0.05), "diff_high90": quantile(diff, 0.95),
                "lift_mean": sum(lift) / len(lift),
                "lift_low90": quantile(lift, 0.05), "lift_high90": quantile(lift, 0.95),
                "p_beats_control": sum(1 for d in diff if d > 0) / len(diff),
                "expected_loss": sum(max(0.0, -d) for d in diff) / len(diff),
            })
        res["arms"][name] = r
    return res


def table(res):
    lines = [f"Predicted day-{res['horizon_days']} LTV per install, net of a {res['store_fee']:.0%} store fee"
             f" and {res['refund_rate']:.0%} refunds ({res['draws']:,} draws). Control: {res['control']}.", "",
             "| Arm | pLTV per install (90%) | vs control (90%) | Chance it beats the control | Expected loss if shipped |",
             "|---|---|---|---|---|"]
    for name, r in res["arms"].items():
        a = f"${r['mean']:.2f} ({r['low90']:.2f}-{r['high90']:.2f})"
        if "lift_mean" in r:
            b = f"{r['lift_mean']:+.0%} ({r['lift_low90']:+.0%} to {r['lift_high90']:+.0%})"
            lines.append(f"| {name} | {a} | {b} | {r['p_beats_control']:.0%} | ${r['expected_loss']:.3f} per install |")
        else:
            lines.append(f"| {name} | {a} | control | | |")
    return "\n".join(lines)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cfg = json.load(open(sys.argv[1]))
    res = run(cfg)
    print(json.dumps(res, indent=2) if "--json" in sys.argv else table(res))
