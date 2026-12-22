#!/usr/bin/env python3
"""MaxDiff design generator and counting-based scorer.

DESIGN
  python maxdiff.py design --items items.txt --per-set 4 --times 3 --versions 10 --out design.csv
  items.txt holds one item per line. Items per set must stay below half the
  item count. Each item appears --times per respondent version.

SCORE
  python maxdiff.py score answers.csv [--segment plan]
  answers.csv, one row per screen answered:
    respondent_id, shown, best, worst
  shown holds the items on that screen separated by |

Score per item = (times best - times worst) / times shown, range -1 to 1.
Also prints a 0-100 rescale. Counting scores rank items reliably at the sample
sizes in the catalog. Use hierarchical Bayes software for individual-level
utilities.

Stdlib only.
"""
import argparse
import csv
import math
import random
import sys
from collections import defaultdict


def design(args):
    items = [l.strip() for l in open(args.items, encoding="utf-8") if l.strip()]
    n, k, r = len(items), args.per_set, args.times
    if k >= n / 2:
        print(f"Warning: {k} items per set is not below half of {n} items.", file=sys.stderr)
    sets = math.ceil(n * r / k)
    rng = random.Random(args.seed)
    rows = []
    for v in range(1, args.versions + 1):
        for _ in range(200):
            pool = items * r
            rng.shuffle(pool)
            pool += rng.sample(items, sets * k - len(pool))
            chunks = [pool[i * k:(i + 1) * k] for i in range(sets)]
            if all(len(set(c)) == k for c in chunks):
                break
        else:
            sys.exit("Could not build a design without duplicates. Lower --per-set or raise item count.")
        for s, c in enumerate(chunks, 1):
            rows.append({"version": v, "set": s, "shown": "|".join(c)})
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["version", "set", "shown"])
        w.writeheader()
        w.writerows(rows)
    print(f"{n} items, {k} per set, {sets} sets per respondent, {args.versions} versions -> {args.out}")


def score(args):
    groups = defaultdict(lambda: {"shown": defaultdict(int), "best": defaultdict(int),
                                  "worst": defaultdict(int), "resp": set()})
    with open(args.csv, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            g = groups[row.get(args.segment, "all") if args.segment else "all"]
            g["resp"].add(row["respondent_id"])
            for item in row["shown"].split("|"):
                g["shown"][item.strip()] += 1
            g["best"][row["best"].strip()] += 1
            g["worst"][row["worst"].strip()] += 1
    for seg, g in sorted(groups.items()):
        n = len(g["resp"])
        print(f"\n== Segment: {seg} (respondents {n}) ==")
        if n < args.floor:
            print(f"Below the floor of {args.floor}. Directional only.")
        scored = []
        for item, shown in g["shown"].items():
            s = (g["best"][item] - g["worst"][item]) / shown
            scored.append((item, s, g["best"][item], g["worst"][item], shown))
        scored.sort(key=lambda x: -x[1])
        print(f"{'Rank':>4}  {'Score':>6} {'0-100':>6} {'Best':>5} {'Worst':>6} {'Shown':>6}  Item")
        for i, (item, s, b, w, sh) in enumerate(scored, 1):
            print(f"{i:>4}  {s:>6.2f} {(s + 1) * 50:>6.1f} {b:>5} {w:>6} {sh:>6}  {item}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("design")
    d.add_argument("--items", required=True)
    d.add_argument("--per-set", type=int, default=4)
    d.add_argument("--times", type=int, default=3)
    d.add_argument("--versions", type=int, default=10)
    d.add_argument("--seed", type=int, default=7)
    d.add_argument("--out", default="maxdiff_design.csv")
    s = sub.add_parser("score")
    s.add_argument("csv")
    s.add_argument("--segment")
    s.add_argument("--floor", type=int, default=200)
    args = ap.parse_args()
    design(args) if args.cmd == "design" else score(args)


if __name__ == "__main__":
    sys.exit(main())
