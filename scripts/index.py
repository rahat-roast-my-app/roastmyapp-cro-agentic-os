#!/usr/bin/env python3
"""Builds 05-learnings/experiments.csv from the header of every 04-experiments/*/readout.md.

Run it after each readout: python3 scripts/index.py. Plain Python, no dependencies.
Another folder with the same stages (the worked example): python3 scripts/index.py reference/examples/example-screen-time
Rows already in the CSV with no readout folder (the team's tests from before) are kept.
Exit 1 if a header field is missing or a value is outside its list.
"""
import csv, re, sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
OUT = ROOT / '05-learnings' / 'experiments.csv'
FIELDS = ['id', 'name', 'focus_area', 'funnel_stage', 'type', 'bet', 'idea_source', 'start', 'end', 'outcome',
          'primary_metric', 'primary_result', 'decision', 'called_by', 'learning', 'readout']
ALLOWED = {
    'outcome': {'win', 'loss', 'inconclusive', 'contaminated'},
    'bet': {'run', 'change'},
    'idea_source': {'best practice', 'gut feeling', 'user research', 'competitor research', 'data', 'past test'},
}


def header(path):
    text = path.read_text(encoding='utf-8')
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        if ':' in line:
            k, v = line.split(':', 1)
            out[k.strip()] = v.strip()
    return out


def main():
    problems, rows = [], {}
    if OUT.exists():
        with OUT.open(newline='', encoding='utf-8') as fh:
            for r in csv.DictReader(fh):
                if r.get('id') and not r.get('readout'):
                    rows[r['id']] = r
    for readout in sorted((ROOT / '04-experiments').glob('*/readout.md')):
        if readout.parent.name.startswith('_'):
            continue
        h = header(readout)
        rel = readout.relative_to(ROOT).as_posix()
        if h is None:
            problems.append(f'{rel}: no header')
            continue
        if '<' in h.get('outcome', '<'):
            continue  # still running: the header is not filled yet
        for f in FIELDS[:-1]:
            if not h.get(f) or h[f].startswith('<'):
                problems.append(f'{rel}: {f} is empty')
        for f, allowed in ALLOWED.items():
            if h.get(f) and h[f] not in allowed:
                problems.append(f'{rel}: {f} "{h[f]}" is not one of {", ".join(sorted(allowed))}')
        h['readout'] = rel
        rows[h.get('id', rel)] = {f: h.get(f, '') for f in FIELDS}
    with OUT.open('w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        for r in sorted(rows.values(), key=lambda r: (r.get('end') or '', r['id']), reverse=True):
            w.writerow({f: r.get(f, '') for f in FIELDS})
    done = [r for r in rows.values() if r.get('outcome')]
    wins = sum(r['outcome'] == 'win' for r in done)
    print(f'{len(done)} tests in {OUT.relative_to(ROOT)}; win rate {wins}/{len(done)}')
    if problems:
        print('\n'.join(problems), file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
