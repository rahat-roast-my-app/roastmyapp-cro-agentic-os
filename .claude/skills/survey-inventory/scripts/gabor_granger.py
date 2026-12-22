#!/usr/bin/env python3
"""Gabor-Granger demand and revenue curve.

Input CSV, one row per respondent, in one of two shapes.

Shape A, highest accepted price:
  max_yes        highest price the respondent said yes to, 0 if none

Shape B, one column per price, named p_<price> (p_14.99, p_24.99 ...):
  1 = yes, 0 = no, blank = not asked

Optional segment column, named with --segment.

Usage:
  python gabor_granger.py answers.csv
  python gabor_granger.py answers.csv --segment country_tier --floor 100

Stdlib only.
"""
import argparse
import csv
import sys
from collections import defaultdict


def num(v):
    try:
        return float(str(v).replace(",", ".").strip())
    except (TypeError, ValueError):
        return None


def load(path, segment):
    groups = defaultdict(list)
    prices = set()
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        price_cols = {c: num(c[2:]) for c in reader.fieldnames if c.startswith("p_") and num(c[2:]) is not None}
        prices.update(price_cols.values())
        for row in reader:
            if "max_yes" in row and row["max_yes"] not in (None, ""):
                top = num(row["max_yes"]) or 0.0
            else:
                yes = [p for c, p in price_cols.items() if str(row.get(c, "")).strip() in ("1", "yes", "Yes", "true")]
                top = max(yes) if yes else 0.0
            key = row.get(segment, "all") if segment else "all"
            groups[key or "blank"].append(top)
    return groups, sorted(prices)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--segment")
    ap.add_argument("--prices", help="comma list of tested prices, needed for shape A")
    ap.add_argument("--floor", type=int, default=100)
    args = ap.parse_args()

    groups, prices = load(args.csv, args.segment)
    if args.prices:
        prices = sorted(float(p) for p in args.prices.split(","))
    if not prices:
        prices = sorted({p for tops in groups.values() for p in tops if p > 0})

    for seg, tops in sorted(groups.items()):
        n = len(tops)
        print(f"\n== Segment: {seg} (n={n}) ==")
        if n < args.floor:
            print(f"Below the floor of {args.floor}. Directional only.")
        print(f"{'Price':>10} {'Demand':>8} {'Rev index':>10}")
        best = None
        for p in prices:
            demand = sum(t >= p for t in tops) / n if n else 0
            rev = p * demand
            print(f"{p:>10,.2f} {demand:>8.1%} {rev:>10.2f}")
            if best is None or rev > best[1]:
                best = (p, rev, demand)
        if best:
            print(f"Revenue index peak at {best[0]:,.2f} (demand {best[2]:.1%})")


if __name__ == "__main__":
    sys.exit(main())
