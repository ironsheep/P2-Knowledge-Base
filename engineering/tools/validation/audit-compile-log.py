#!/usr/bin/env python3
"""
audit-compile-log.py - the compile log reports a complete, error-free build of this PDF.

WHY THIS EXISTS
    The Forge runs xelatex in batch mode, so it can report success and still have
    dropped content. The log says so. Reading it was a manual step at each release.

WHAT IT CHECKS
    1. no serious signature (LaTeX errors, a runaway argument, lost floats, ...)
    2. no "Missing character": the font had no such glyph, so nothing was printed
    3. the page count of the LAST "Output written" line equals the PDF's. Earlier
       passes report fewer pages, because the contents list has not settled. A
       mismatch also means the log belongs to another build.

    Overfull boxes are audit-render-overfulls.py's job.

USAGE
    audit-compile-log.py DOC.compile.log --pdf DOC.pdf
    audit-compile-log.py --self-test

EXIT STATUS
    0  clean
    1  a finding
    2  could not run (never treat as clean)
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

SERIOUS = (
    "! LaTeX Error", "! Undefined control sequence", "! Missing", "! Extra",
    "! Misplaced", "! Package", "! TeX capacity", "! Unable to load",
    "Runaway argument", "Emergency stop", "Fatal error", "Float(s) lost",
    "No pages of output", "Missing character",
)
WRITTEN = re.compile(r"Output written on .*?\((\d+)\s+pages?", re.S)


def findings_in(text, pdf_pages):
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        if any(s in line for s in SERIOUS):
            out.append(f"line {n}: {line.strip()[:150]}")
    # xelatex wraps its log at 79 columns, so the line may be split.
    written = WRITTEN.findall(text)
    if not written:
        out.append("no 'Output written' line: the build did not finish, or this is not its log")
    elif pdf_pages is not None and int(written[-1]) != pdf_pages:
        out.append(f"the log's last pass wrote {written[-1]} pages; the PDF has {pdf_pages}")
    return out, (int(written[-1]) if written else None)


def page_count(pdf):
    try:
        r = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True)
    except OSError as e:
        print(f"ERROR: pdfinfo could not run: {e}")
        sys.exit(2)
    m = re.search(r"^Pages:\s+(\d+)", r.stdout, re.M)
    if not m:
        print(f"ERROR: pdfinfo gave no page count for {pdf}: {r.stderr.strip()[:120]}")
        sys.exit(2)
    return int(m.group(1))


def self_test():
    good = "Output written on a.pdf (3 pages).\nOutput written on a.pdf (5 pages).\n"
    cases = {
        "last pass matches": (good, 5, False),
        "wrong page count": (good, 3, True),
        "missing glyph": ("Missing character: There is no X in font Y!\n" + good, 5, True),
        "LaTeX error": ("! LaTeX Error: oops\n" + good, 5, True),
        "lost float": ("LaTeX Warning: Float(s) lost.\n" + good, 5, True),
        "ordinary word 'lost'": ("(./lost-pulses.png)\n" + good, 5, False),
        "unfinished build": ("nothing\n", 5, True),
    }
    ok = True
    for name, (text, pages, expect) in cases.items():
        got = bool(findings_in(text, pages)[0])
        ok &= got == expect
        print(f"{'ok  ' if got == expect else 'FAIL'} {name}")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("log", nargs="?")
    ap.add_argument("--pdf")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not (args.log and args.pdf):
        ap.error("give the compile log and --pdf")
    try:
        text = Path(args.log).read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        print(f"ERROR: {e}")
        return 2
    out, pages = findings_in(text, page_count(args.pdf))
    if out:
        print(f"{len(out)} finding(s) in {args.log}:")
        for f in out[:20]:
            print("  " + f)
        return 1
    print(f"CLEAN  {pages} pages, 0 serious signatures, 0 missing characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
