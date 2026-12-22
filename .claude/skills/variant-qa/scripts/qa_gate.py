#!/usr/bin/env python3
"""Gate a variant's qa-<variant>.md before launch, and compute colour contrast.

Usage:
  python3 qa_gate.py path/to/qa-<variant>.md  exit 0 only if the QA file passes the gate
  python3 qa_gate.py --contrast FG BG         contrast ratio of two hex colours (e.g. "#777777" "#FFFFFF")
  python3 qa_gate.py --self-test              run the built-in test
  python3 qa_gate.py --help

The gate (what experiment-launch requires):
  - the head names Variant and Version;
  - every row of the check table has a status of PASS, FAIL or N/A (no blank);
  - no row is FAIL;
  - every PASS has evidence; every N/A has a reason in the evidence column;
  - row P12 (opened on a real phone once) is PASS, never N/A;
  - the file ends with "Verdict: PASS".
Python 3 standard library only.
"""
import re
import sys

ROW = re.compile(r"^\|\s*([A-Z]\d+)\s*\|(.*)\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*$")


def rows(text):
    out = []
    for line in text.splitlines():
        m = ROW.match(line.strip())
        if m:
            out.append((m.group(1), m.group(2).strip(), m.group(3).strip().upper(), m.group(4).strip()))
    return out


def gate(text):
    problems = []
    for field in ("Variant", "Version"):
        m = re.search(rf"^{field}:\s*(\S.*)$", text, re.M)
        if not m or m.group(1).startswith("<"):
            problems.append(f"head: {field} missing")
    table = rows(text)
    if not table:
        problems.append("no check table found")
    for rid, _check, status, evidence in table:
        if status not in ("PASS", "FAIL", "N/A"):
            problems.append(f"{rid}: status blank or unknown ({status or 'blank'})")
        elif status == "FAIL":
            problems.append(f"{rid}: FAIL")
        elif status == "PASS" and not evidence:
            problems.append(f"{rid}: PASS without evidence")
        elif status == "N/A" and not evidence:
            problems.append(f"{rid}: N/A without a reason")
        if rid == "P12" and status != "PASS":
            problems.append("P12: must be PASS (open it on a real phone once)")
    m = re.search(r"^Verdict:\s*(\S+)", text, re.M)
    if not m or m.group(1).upper() != "PASS":
        problems.append("Verdict line is not 'Verdict: PASS'")
    return problems


def _lum(hex_colour):
    h = hex_colour.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6 or not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"not a hex colour: {hex_colour}")
    chans = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        chans.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    r, g, b = chans
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(fg, bg):
    a, b = _lum(fg), _lum(bg)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


GOOD = """# QA: fictional test - variant b
Variant: pw_123
Version: 4

| ID | Check | Status | Evidence |
|---|---|---|---|
| W1 | Longest locale | PASS | qa-screens/se-de.png |
| D6 | Tablet | N/A | app is iPhone only |
| P12 | Opened on a real phone once | PASS | qa-screens/real-iphone.png |

Verdict: PASS
"""


def self_test():
    assert gate(GOOD) == [], gate(GOOD)
    bad = GOOD.replace("| PASS | qa-screens/se-de.png |", "| PASS |  |").replace("app is iPhone only", "")
    bad = bad.replace("| P12 | Opened on a real phone once | PASS |", "| P12 | Opened on a real phone once | N/A |")
    probs = gate(bad)
    assert any(p.startswith("W1") for p in probs), probs
    assert any(p.startswith("D6") for p in probs), probs
    assert any(p.startswith("P12") for p in probs), probs
    assert gate(GOOD.replace("Verdict: PASS", "Verdict: FAIL"))
    assert abs(contrast("#000000", "#FFFFFF") - 21.0) < 0.01
    assert abs(contrast("#777777", "#FFFFFF") - 4.48) < 0.01
    print("self-test passed")


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[1] == "--self-test":
        self_test()
        return 0
    if argv[1] == "--contrast":
        if len(argv) != 4:
            print("usage: qa_gate.py --contrast FG BG")
            return 2
        r = contrast(argv[2], argv[3])
        body = "PASS" if r >= 4.5 else "FAIL"
        large = "PASS" if r >= 3.0 else "FAIL"
        print(f"{r:.2f}:1  body text (>= 4.5): {body}  large text (>= 3.0): {large}")
        return 0
    with open(argv[1], encoding="utf-8") as fh:
        problems = gate(fh.read())
    if problems:
        for p in problems:
            print("FAIL:", p)
        return 1
    print("QA gate passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
