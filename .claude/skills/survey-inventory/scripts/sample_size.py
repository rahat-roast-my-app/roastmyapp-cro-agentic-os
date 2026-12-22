#!/usr/bin/env python3
"""Sample size and fielding window for a survey.

Two questions answered:
  1. How many completes do I need for a share to land within +/- a margin?
  2. How many days will the survey take to reach a target?

Usage:
  python sample_size.py margin --moe 0.07
  python sample_size.py window --target 600 --eligible-per-day 4000 --reach 0.35 --completion 0.06
  python sample_size.py window --target 120 --eligible-per-day 900 --reach 1.0 --completion 0.15 --segments 1

--eligible-per-day  users per day who pass the trigger's audience filter
--reach             share of those who hit the trigger moment
--completion        share of prompted users who finish (in-app sheet ~0.15,
                    hosted form ~0.05 to 0.08, RMA planning defaults)
--segments          analysed segments sharing the volume (each needs --target)

Stdlib only.
"""
import argparse
import math
import sys


def margin(args):
    z = {0.90: 1.645, 0.95: 1.96, 0.99: 2.576}[args.confidence]
    p = args.p
    n = math.ceil((z ** 2) * p * (1 - p) / (args.moe ** 2))
    print(f"Completes for +/-{args.moe:.0%} at {args.confidence:.0%} confidence (p={p}): {n}")


def window(args):
    per_day = args.eligible_per_day * args.reach * args.completion
    if per_day <= 0:
        sys.exit("Zero completes per day. Check inputs.")
    total = args.target * args.segments
    days = math.ceil(total / per_day)
    print(f"Completes per day: {per_day:,.1f}")
    print(f"Total needed: {total:,} ({args.target:,} x {args.segments} segment(s))")
    print(f"Days to target: {days}")
    if days > 42:
        print("Over 6 weeks. Widen the trigger, add existing users, or move the study to a higher-volume app.")
    elif days < 7:
        print("Under a week. Hold the window at 14 days anyway to cover two weekends and both halves of a month.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("margin")
    m.add_argument("--moe", type=float, default=0.07)
    m.add_argument("--p", type=float, default=0.5)
    m.add_argument("--confidence", type=float, default=0.95, choices=[0.90, 0.95, 0.99])
    w = sub.add_parser("window")
    w.add_argument("--target", type=int, required=True)
    w.add_argument("--eligible-per-day", type=float, required=True)
    w.add_argument("--reach", type=float, default=1.0)
    w.add_argument("--completion", type=float, default=0.15)
    w.add_argument("--segments", type=int, default=1)
    args = ap.parse_args()
    margin(args) if args.cmd == "margin" else window(args)


if __name__ == "__main__":
    sys.exit(main())
