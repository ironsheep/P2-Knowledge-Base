#!/usr/bin/env python3
"""Require a re-read sample for every carriage-walk range file that carries MATCH rows.

WHY THIS EXISTS. A walk's MATCH verdict says a ledger row's fact agrees with the
YAML. It is only worth anything if someone read both ends. A walk range file that
carries MATCH rows must therefore carry a `### Sample MATCH rows re-read` section in
which a sample of those rows was re-read by hand against the source line and the
YAML line, with the result written beside each row.

THE RULE. For every file matching
    engineering/ingestion/sources/*/carriage-walk-*/range-*.md
that has at least one table row containing `| MATCH |` outside the sample section:
  * the file must contain a heading line `### Sample MATCH rows re-read`;
  * that section (up to the next heading) must hold at least min(4, MATCH count)
    qualifying rows.
A row qualifies when it is a table row, its FIRST cell begins with a source line or
line range (digits, optionally a `-` range or a `,` list, optionally prefixed
`SD:`), and its LAST cell begins with one of MATCH, MISMATCH, PARTIAL, NOT CARRIED.
A file with no MATCH rows needs no section.

Usage:
    audit-walk-match-sample.py [file ...]      # default: every range file
    audit-walk-match-sample.py --negative-control

Exit 0 every file passes, 1 a file fails, 2 nothing measured.
"""
import glob
import os
import re
import sys
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
PATTERN = os.path.join('engineering', 'ingestion', 'sources', '*', 'carriage-walk-*', 'range-*.md')
HEADING = '### Sample MATCH rows re-read'
VERDICTS = ('MATCH', 'MISMATCH', 'PARTIAL', 'NOT CARRIED')
LEDGER_REF = re.compile(r'^(?:SD\s*:?\s*)?\d+(?:\s*[-–]\s*\d+)?(?:\s*,\s*\d+(?:\s*[-–]\s*\d+)?)*(?!\w)')
SAMPLE_CAP = 4


def cells(line):
    """The cells of a markdown table row, or None for a line that is not one."""
    s = line.strip()
    if not (s.startswith('|') and s.endswith('|')):
        return None
    return [c.strip() for c in re.split(r'(?<!\\)\|', s[1:-1])]


def qualifies(row_cells):
    if not row_cells or len(row_cells) < 2:
        return False
    if not LEDGER_REF.match(row_cells[0]):
        return False
    return row_cells[-1].startswith(VERDICTS)


def measure(text):
    """Return (match_rows, section_found, qualifying_rows) for one range file."""
    lines = text.split('\n')
    start = next((i for i, ln in enumerate(lines) if ln.strip() == HEADING), None)
    end = len(lines)
    if start is not None:
        end = next((i for i in range(start + 1, len(lines)) if lines[i].lstrip().startswith('#')),
                   len(lines))
    outside = lines[:start] + lines[end:] if start is not None else lines
    match_rows = sum(1 for ln in outside if '| MATCH |' in ln)
    qualifying = 0
    if start is not None:
        qualifying = sum(1 for ln in lines[start + 1:end] if qualifies(cells(ln)))
    return match_rows, start is not None, qualifying


def judge(text):
    """Return (ok, message) for the text of one range file."""
    match_rows, found, qualifying = measure(text)
    if match_rows == 0:
        return True, "no MATCH rows, no sample required"
    need = min(SAMPLE_CAP, match_rows)
    if not found:
        return False, f"{match_rows} MATCH rows and no '{HEADING}' section (needs {need} rows)"
    if qualifying < need:
        return False, (f"{match_rows} MATCH rows: '{HEADING}' holds {qualifying} qualifying "
                       f"rows, needs {need}")
    return True, f"{match_rows} MATCH rows, {qualifying} sample rows (needs {need})"


def audit(paths):
    bad = 0
    for p in paths:
        try:
            with open(p, encoding='utf-8') as fh:
                ok, msg = judge(fh.read())
        except OSError as e:
            print(f"  UNREADABLE {p}: {e}")
            bad += 1
            continue
        rel = os.path.relpath(p, ROOT) if os.path.abspath(p).startswith(ROOT) else p
        if not ok:
            print(f"  FAIL {rel}: {msg}")
            bad += 1
    return bad


def fixture(match_rows, sample_rows, heading=True):
    out = ["# range", "", "## Ledger", "", "| SD lines | Fact | Disposition |", "|---|---|---|"]
    out += [f"| {100 + i} | fact {i} | MATCH |" for i in range(match_rows)]
    out += ["", "## Findings", "", "none", ""]
    if heading:
        out += [HEADING, "", "| Ledger row | Result |", "|---|---|"]
        out += list(sample_rows)
        out += ["", "## Closing", ""]
    return "\n".join(out)


def negative_control():
    good = [f"| {100 + i} | MATCH. read both ends |" for i in range(4)]
    cases = [
        ("four MATCH rows and four sample rows", fixture(6, good), True),
        ("section removed", fixture(6, good, heading=False), False),
        ("two MATCH rows need only two sample rows", fixture(2, good[:2]), True),
        ("one MATCH row needs only one sample row", fixture(1, good[:1]), True),
        ("one sample row short of four", fixture(6, good[:3]), False),
        ("no MATCH rows needs no section", fixture(0, [], heading=False), True),
        ("result cell without a verdict token is not counted",
         fixture(6, good[:3] + ["| 103 | holds |"]), False),
        ("first cell not naming a ledger row is not counted",
         fixture(6, good[:3] + ["| the fourth row | MATCH. read both ends |"]), False),
        ("MISMATCH, PARTIAL and NOT CARRIED verdicts count",
         fixture(6, ["| 100 | MISMATCH. x |", "| 101-102 | PARTIAL. x |",
                     "| SD:103 | NOT CARRIED. x |", "| 104, 105 | MATCH. x |"]), True),
        ("an escaped pipe inside the result cell does not end it",
         fixture(6, good[:3] + [r"| 103 | MATCH. syntax `A\|B` agrees |"]), True),
        ("rows after the next heading are not counted",
         fixture(6, good[:3]) + "\n| 104 | MATCH. read both ends |\n", False),
    ]
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        for i, (name, text, expect) in enumerate(cases):
            path = os.path.join(tmp, f"range-{i}.md")
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(text)
            with open(path, encoding='utf-8') as fh:
                ok, msg = judge(fh.read())
            if ok != expect:
                failures += 1
                print(f"  CONTROL FAIL: {name}: expected {'pass' if expect else 'fail'}, "
                      f"got {'pass' if ok else 'fail'} ({msg})")
    if failures:
        print(f"Negative control FAILED: {failures} of {len(cases)} cases wrong")
        return 1
    print(f"Negative control: {len(cases)} cases, each decided as expected")
    return 0


def main(argv):
    if '--negative-control' in argv:
        return negative_control()
    paths = [a for a in argv if not a.startswith('--')]
    if not paths:
        paths = sorted(glob.glob(os.path.join(ROOT, PATTERN)))
    if not paths:
        print("ERROR: no carriage-walk range files found; nothing measured")
        return 2
    bad = audit(paths)
    if bad:
        print(f"FAIL: {bad} of {len(paths)} range files lack their MATCH sample")
        return 1
    print(f"PASS: {len(paths)} range files, each with the MATCH sample its MATCH rows require")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
