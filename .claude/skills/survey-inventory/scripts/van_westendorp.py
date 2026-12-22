#!/usr/bin/env python3
"""Van Westendorp price sensitivity meter with the Newton Miller Smith extension.

Input CSV, one row per respondent. Required columns:
  too_cheap      price where quality feels doubtful        (SRV-13 Q4)
  cheap          bargain price                              (SRV-13 Q7)
  expensive      starting to get expensive                  (SRV-13 Q5)
  too_expensive  too expensive to consider                  (SRV-13 Q3)
Optional:
  pi_cheap       purchase intent 1-5 at the cheap price     (SRV-13 Q8)
  pi_expensive   purchase intent 1-5 at the expensive price (SRV-13 Q6)
  any segment column, named with --segment

Usage:
  python van_westendorp.py answers.csv
  python van_westendorp.py answers.csv --segment plan --curves curves.csv
  python van_westendorp.py answers.csv --lenient   # allow equal neighbouring prices

Stdlib only.
"""
import argparse
import csv
import sys
from collections import defaultdict

# Sawtooth / pricesensitivitymeter default calibration, 5-point scale.
CALIBRATION = {5: 0.7, 4: 0.5, 3: 0.3, 2: 0.1, 1: 0.0}


def num(v):
    try:
        return float(str(v).replace(",", ".").strip())
    except (TypeError, ValueError):
        return None


def load(path, segment):
    groups = defaultdict(list)
    with open(path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            r = {k: num(row.get(k)) for k in ("too_cheap", "cheap", "expensive", "too_expensive",
                                              "pi_cheap", "pi_expensive")}
            key = row.get(segment, "all") if segment else "all"
            groups[key or "blank"].append(r)
    return groups


def valid(r, lenient):
    vals = [r["too_cheap"], r["cheap"], r["expensive"], r["too_expensive"]]
    if any(v is None or v < 0 for v in vals):
        return False
    pairs = zip(vals, vals[1:])
    return all(a <= b for a, b in pairs) if lenient else all(a < b for a, b in pairs)


def curves(rows):
    prices = sorted({r[k] for r in rows for k in ("too_cheap", "cheap", "expensive", "too_expensive")})
    n = len(rows)
    out = []
    for p in prices:
        too_cheap = sum(r["too_cheap"] >= p for r in rows) / n
        cheap = sum(r["cheap"] >= p for r in rows) / n
        expensive = sum(r["expensive"] <= p for r in rows) / n
        too_expensive = sum(r["too_expensive"] <= p for r in rows) / n
        out.append({"price": p, "too_cheap": too_cheap, "cheap": cheap,
                    "not_cheap": 1 - cheap, "expensive": expensive,
                    "not_expensive": 1 - expensive, "too_expensive": too_expensive})
    return out


def cross(rows, a, b):
    """First price where curve a minus curve b changes sign, linear interpolation."""
    prev = None
    for row in rows:
        d = row[a] - row[b]
        if d == 0:
            return row["price"]
        if prev is not None and (prev[1] > 0) != (d > 0):
            p0, d0 = prev
            p1, d1 = row["price"], d
            return p0 + (p1 - p0) * (d0 / (d0 - d1))
        prev = (row["price"], d)
    return None


def nms(rows):
    usable = [r for r in rows if r["pi_cheap"] in CALIBRATION and r["pi_expensive"] in CALIBRATION]
    if not usable:
        return None
    prices = sorted({r[k] for r in usable for k in ("too_cheap", "cheap", "expensive", "too_expensive")})

    def prob(r, p):
        pts = [(r["too_cheap"], 0.0), (r["cheap"], CALIBRATION[int(r["pi_cheap"])]),
               (r["expensive"], CALIBRATION[int(r["pi_expensive"])]), (r["too_expensive"], 0.0)]
        if p <= pts[0][0] or p >= pts[-1][0]:
            return 0.0
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if x0 <= p <= x1:
                return y0 if x1 == x0 else y0 + (y1 - y0) * (p - x0) / (x1 - x0)
        return 0.0

    table = []
    for p in prices:
        reach = sum(prob(r, p) for r in usable) / len(usable)
        table.append({"price": p, "reach": reach, "revenue": reach * p})
    best_reach = max(table, key=lambda t: t["reach"])
    best_rev = max(table, key=lambda t: t["revenue"])
    return {"n": len(usable), "reach_optimal": best_reach, "revenue_optimal": best_rev, "table": table}


def fmt(v):
    return "n/a" if v is None else f"{v:,.2f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--segment", help="column to split results by")
    ap.add_argument("--lenient", action="store_true", help="allow equal neighbouring prices")
    ap.add_argument("--curves", help="write curve table to this CSV")
    ap.add_argument("--floor", type=int, default=100, help="minimum valid n per segment (default 100)")
    args = ap.parse_args()

    groups = load(args.csv, args.segment)
    curve_rows = []
    for seg, rows in sorted(groups.items()):
        ok = [r for r in rows if valid(r, args.lenient)]
        print(f"\n== Segment: {seg} ==")
        print(f"Respondents {len(rows)}, valid {len(ok)}, removed as inconsistent {len(rows) - len(ok)}")
        if not ok:
            continue
        if len(ok) < args.floor:
            print(f"Below the floor of {args.floor}. Treat as directional, not as a number.")
        c = curves(ok)
        pmc = cross(c, "too_cheap", "not_cheap")
        pme = cross(c, "not_expensive", "too_expensive")
        opp = cross(c, "too_cheap", "too_expensive")
        idp = cross(c, "cheap", "expensive")
        print(f"Point of marginal cheapness   {fmt(pmc)}")
        print(f"Optimal price point           {fmt(opp)}")
        print(f"Indifference price point      {fmt(idp)}")
        print(f"Point of marginal expensiveness {fmt(pme)}")
        print(f"Acceptable range              {fmt(pmc)} to {fmt(pme)}")
        m = nms(ok)
        if m:
            print(f"NMS (n={m['n']}): reach-optimal {fmt(m['reach_optimal']['price'])} "
                  f"(reach {m['reach_optimal']['reach']:.1%}), revenue-optimal "
                  f"{fmt(m['revenue_optimal']['price'])} (reach {m['revenue_optimal']['reach']:.1%})")
            reach_by_price = {t["price"]: t for t in m["table"]}
        else:
            print("NMS: no purchase intent columns, skipped")
            reach_by_price = {}
        for row in c:
            extra = reach_by_price.get(row["price"], {})
            curve_rows.append({"segment": seg, **row,
                               "nms_reach": extra.get("reach", ""), "nms_revenue": extra.get("revenue", "")})

    if args.curves and curve_rows:
        with open(args.curves, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(curve_rows[0].keys()))
            w.writeheader()
            w.writerows(curve_rows)
        print(f"\nCurves written to {args.curves}")


if __name__ == "__main__":
    sys.exit(main())
