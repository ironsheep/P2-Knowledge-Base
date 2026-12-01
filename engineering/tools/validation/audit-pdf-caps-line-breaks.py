#!/usr/bin/env python3
"""Find upper-case names broken at a line end in a generated PDF.

WHY THIS EXISTS
---------------
A name such as WRLONG broken across two lines prints as "WR-" at a line end and
"LONG" on the next. A reader sees a name with a hyphen in it, and an agent
copying the text gets a name that does not exist (F-634). The search for it was a
manual VERIFY step in the release overlay, which is how a check gets forgotten;
this script makes it a gate in validate-manual-release.py.

THE SEARCH MUST READ THE PDF IN LAYOUT MODE
-------------------------------------------
Plain `pdftotext` rejoins a word broken at a line end, so it cannot see this
defect. On the Assembly Language Manual v3.1.11 it finds 0 where `pdftotext
-layout` finds 23. The gate therefore runs a CONTROL on every invocation: it
reads that release's PDF from its git tag and requires exactly CONTROL_HITS. A
control that comes back different means the instrument changed (poppler, the
pattern, the tag), not that the documents got cleaner, and the gate stops with
exit 2 instead of reporting a pass it did not earn.

NOT EVERY HIT IS A DEFECT
-------------------------
A compound that really has a hyphen ("LSB-first", "JNSE1-4") can break at that
hyphen, and a table cell can end in one ("RED-"). Each such site is judged once
and written to the document's verdict file; the gate then passes it. A site
is identified by the broken token and the first word of the next line, not by
page, so a verdict survives a reflow that moves the page but not the break.

VERDICT FILE (one site per line; '#' starts a comment):

    <TOKEN-> <next-word>: REAL HYPHEN — <why>
    <TOKEN-> <next-word>: TABLE CELL — <why>

Only REAL HYPHEN and TABLE CELL pass a site. Any other verdict, or a hit with no
verdict, is a failure. A verdict that matches no hit is reported as stale (not a
failure), so the file can be trimmed.

USAGE
    audit-pdf-caps-line-breaks.py <pdf> [--verdicts FILE]

Exit 0 = every hit has a passing verdict. Exit 1 = a hit is unjudged or judged a
break. Exit 2 = usage error, or the control failed (the instrument is wrong).
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

PATTERN = re.compile(r"(^|[^A-Za-z0-9_-])([A-Z][A-Z0-9_]+-)\s*$")
CONTROL_TAG = "p2-assembly-language-manual-v3.1.11"
CONTROL_PATH = "deliverables/documents/DOCs/P2-Assembly-Language-Manual.pdf"
CONTROL_HITS = 23
PASSING = ("REAL HYPHEN", "TABLE CELL")


def repo_root() -> Path:
    here = Path(__file__).resolve()
    for p in here.parents:
        if (p / ".git").exists() and (p / "engineering").is_dir():
            return p
    sys.exit("ERROR: could not locate the repository root.")


def layout_text(pdf_bytes: bytes = None, pdf_path: str = None) -> str:
    src = "-" if pdf_bytes is not None else pdf_path
    p = subprocess.run(["pdftotext", "-layout", src, "-"], input=pdf_bytes,
                       capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.decode(errors="replace").strip()[:200])
    return p.stdout.decode("utf-8", errors="replace")


def hits(text: str):
    """(page, token, next_word, line) for each line ending in an upper-case name and a hyphen."""
    out = []
    for pageno, page in enumerate(text.split("\f"), start=1):
        lines = page.split("\n")
        for i, line in enumerate(lines):
            m = PATTERN.search(line)
            if not m:
                continue
            nxt = ""
            for later in lines[i + 1:]:
                if later.strip():
                    nxt = later.split()[0]
                    break
            out.append((pageno, m.group(2), nxt, line.strip()))
    return out


def control(root: Path):
    """Exit 2 unless the known-broken release still reads CONTROL_HITS."""
    p = subprocess.run(["git", "show", f"{CONTROL_TAG}:{CONTROL_PATH}"],
                       cwd=root, capture_output=True)
    if p.returncode != 0:
        print(f"CONTROL could not run: {CONTROL_TAG}:{CONTROL_PATH} is not readable "
              f"from git ({p.stderr.decode(errors='replace').strip()[:120]}).")
        sys.exit(2)
    n = len(hits(layout_text(pdf_bytes=p.stdout)))
    if n != CONTROL_HITS:
        print(f"CONTROL FAILED: {CONTROL_TAG} reads {n} breaks, expected {CONTROL_HITS}. "
              "The search changed, not the documents. Fix the instrument before trusting it.")
        sys.exit(2)
    return n


def load_verdicts(path):
    v = {}
    if not path:
        return v
    for ln in Path(path).read_text(encoding="utf-8").splitlines():
        ln = ln.split("#", 1)[0].rstrip()
        if not ln.strip() or ":" not in ln:
            continue
        key, verdict = ln.split(":", 1)
        parts = key.split()
        if len(parts) != 2:
            continue
        v[(parts[0], parts[1])] = verdict.strip()
    return v


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pdf")
    ap.add_argument("--verdicts", help="the document's line-break verdict file")
    args = ap.parse_args()

    if not Path(args.pdf).is_file():
        print(f"ERROR: no PDF at {args.pdf}")
        return 2
    if args.verdicts and not Path(args.verdicts).is_file():
        args.verdicts = None  # no file yet: every hit is unjudged

    n_ctl = control(repo_root())
    try:
        found = hits(layout_text(pdf_path=args.pdf))
    except RuntimeError as e:
        print(f"ERROR: pdftotext failed on {args.pdf}: {e}")
        return 2
    verdicts = load_verdicts(args.verdicts)

    bad, passed, used = [], [], set()
    for page, tok, nxt, line in found:
        key = (tok, nxt)
        verdict = verdicts.get(key)
        if verdict and verdict.upper().startswith(PASSING):
            passed.append((page, tok, nxt, verdict))
            used.add(key)
        else:
            if verdict:
                used.add(key)
            bad.append((page, tok, nxt, line, verdict))

    print(f"caps line-end breaks — {args.pdf}")
    print(f"  control: {CONTROL_TAG} reads {n_ctl} (expected {CONTROL_HITS}) — instrument OK")
    for page, tok, nxt, verdict in passed:
        print(f"  ok    p{page}  {tok} {nxt}: {verdict[:70]}")
    for page, tok, nxt, line, verdict in bad:
        why = f"judged: {verdict}" if verdict else "no verdict"
        print(f"  BREAK p{page}  {tok} {nxt}  ({why})\n          {line[-90:]}")
    for key in sorted(set(verdicts) - used):
        print(f"  stale verdict (no such site in this PDF): {key[0]} {key[1]}")
    print(f"\n{len(found)} hit(s): {len(passed)} judged not a break, {len(bad)} to fix or judge.")
    if bad:
        print("FIX: rebreak the source so the name stays on one line, or, if the "
              "hyphen is real or the hit is a table cell, add a verdict line "
              f"to {args.verdicts or '<doc>/line-break-verdicts.txt'}.")
        return 1
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(2)
