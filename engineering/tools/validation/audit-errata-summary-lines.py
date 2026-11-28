#!/usr/bin/env python3
"""
audit-errata-summary-lines.py — does the errata register's summary-by-kind table agree with its entries?

QUESTION
    `engineering/ingestion/SOURCE-ERRATA.md` opens with "Errata by kind", five tables (kinds i-v) whose rows
    carry an entry's ID, status and the line its `## E-NNN` heading sits on, and a `**Count:**` line. Every
    filing below the head shifts the headings, so the Line cells go stale on every filing, and a status change
    in an entry is not mirrored by anything. This tool answers, for each summary row: is the Line cell the
    heading's line, and is the Status cell the heading's status? And for the table as a whole: is every entry
    listed exactly once, and does the Count line equal the per-kind row counts and the number of entries?

INPUTS
    PATH            the register (default: engineering/ingestion/SOURCE-ERRATA.md under the repository root).
    --print-fixed   print the summary block (from "## Errata by kind" to the Count line) with every Line and
                    Status cell set from the headings and the Count line recomputed; the file is not written.
                    The block is printed for an editor to apply: this tool never changes the register.
    --self-test     run the control (below) and exit.

OUTPUT
    One line per mismatch (`LINE E-NNN: cell 2207, heading at 2290`, `STATUS …`, `MISSING E-NNN`,
    `DUPLICATE E-NNN`, `UNKNOWN E-NNN`, `COUNT …`), then a verdict line. Exit 0 when nothing mismatches, 1
    when something does, 2 when the file or its summary block cannot be found.

CONTROL
    `--self-test` builds a two-entry register in memory, checks that the clean copy passes, then plants a
    wrong Line cell, a wrong Status cell, a missing row and a wrong Count line, one at a time, and checks that
    each is reported. A checker that cannot fail is not a check.
"""
import argparse
import re
import sys
from pathlib import Path

HEADING = re.compile(r"^## (E-\d{3}) .*· `(\w+)`\s*$")
ROW = re.compile(r"^\| (E-\d{3}) \| `(\w+)` \| (\d+) \|(.*)$")
KIND = re.compile(r"^### \((i|ii|iii|iv|v)\) ")
COUNT = re.compile(r"^\*\*Count:\*\*")
KINDS = ("i", "ii", "iii", "iv", "v")


def audit(lines):
    """Return (problems, fixed_block, (start, end)) for the register given as a list of lines."""
    heads = {}
    for n, line in enumerate(lines, 1):
        m = HEADING.match(line)
        if m:
            heads[m.group(1)] = (n, m.group(2))
    try:
        start = next(i for i, l in enumerate(lines) if l.startswith("## Errata by kind"))
        end = next(i for i, l in enumerate(lines) if i > start and COUNT.match(l))
    except StopIteration:
        return None, None, None
    problems, seen, per_kind, fixed, kind = [], {}, {k: 0 for k in KINDS}, [], None
    for line in lines[start:end]:
        km = KIND.match(line)
        if km:
            kind = km.group(1)
        m = ROW.match(line)
        if m:
            eid, status, cell, rest = m.group(1), m.group(2), int(m.group(3)), m.group(4)
            seen[eid] = seen.get(eid, 0) + 1
            if kind:
                per_kind[kind] += 1
            if eid not in heads:
                problems.append(f"UNKNOWN {eid}: in the summary, no `## {eid}` heading")
                fixed.append(line)
                continue
            at, hstatus = heads[eid]
            if cell != at:
                problems.append(f"LINE {eid}: cell {cell}, heading at {at}")
            if status != hstatus:
                problems.append(f"STATUS {eid}: cell `{status}`, heading `{hstatus}`")
            line = f"| {eid} | `{hstatus}` | {at} |{rest}"
        fixed.append(line)
    for eid in sorted(heads):
        if seen.get(eid, 0) == 0:
            problems.append(f"MISSING {eid}: a heading with no summary row")
        elif seen[eid] > 1:
            problems.append(f"DUPLICATE {eid}: {seen[eid]} summary rows")
    total = sum(per_kind.values())
    want = (f"**Count:** (i) {per_kind['i']} · (ii) {per_kind['ii']} · (iii) {per_kind['iii']} · "
            f"(iv) {per_kind['iv']} · (v) {per_kind['v']} = **{total}**, equal to the Index and to "
            f"`grep -c '^## E-'`.")
    if lines[end] != want:
        problems.append(f"COUNT: the Count line differs from the rows ({total} rows, {len(heads)} headings)")
    if total != len(heads):
        problems.append(f"COUNT: {total} summary rows against {len(heads)} headings")
    fixed.append(want)
    return problems, fixed, (start + 1, end + 1)


def self_test():
    clean = [
        "## Errata by kind",
        "### (i) A document against itself",
        "| E-001 | `CONFIRMED` | 9 | a | — |",
        "### (ii) One document against another",
        "| E-002 | `RESOLVED` | 11 | b | — |",
        "**Count:** (i) 1 · (ii) 1 · (iii) 0 · (iv) 0 · (v) 0 = **2**, equal to the Index and to "
        "`grep -c '^## E-'`.",
        "",
        "",
        "## E-001 — x · `CONFIRMED`",
        "",
        "## E-002 — y · `RESOLVED`",
    ]
    cases = {
        "clean copy passes": (clean, 0),
        "wrong Line cell": ([l.replace("| 9 |", "| 8 |") for l in clean], 1),
        "wrong Status cell": ([l.replace("`RESOLVED` | 11", "`CONFIRMED` | 11") for l in clean], 1),
        "missing row": ([l for l in clean if not l.startswith("| E-002")], 1),
        "wrong Count line": ([l.replace("= **2**", "= **3**") for l in clean], 1),
    }
    ok = True
    for name, (lines, want) in cases.items():
        problems, _, _ = audit(lines)
        got = 1 if problems else 0
        print(f"{'PASS' if got == want else 'FAIL'}  {name}: {len(problems)} problem(s)")
        ok &= got == want
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("path", nargs="?")
    ap.add_argument("--print-fixed", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    root = Path(__file__).resolve().parents[3]
    path = Path(args.path) if args.path else root / "engineering/ingestion/SOURCE-ERRATA.md"
    if not path.is_file():
        print(f"ERROR: no such file: {path}")
        return 2
    problems, fixed, span = audit(path.read_text().split("\n"))
    if problems is None:
        print(f"ERROR: no '## Errata by kind' block ending in a Count line in {path}")
        return 2
    if args.print_fixed:
        print("\n".join(fixed))
        return 0
    for p in problems:
        print(p)
    print(f"{'MISMATCH' if problems else 'CLEAN'}: {len(problems)} problem(s) in the summary block, "
          f"lines {span[0]}-{span[1]} of {path.name}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
