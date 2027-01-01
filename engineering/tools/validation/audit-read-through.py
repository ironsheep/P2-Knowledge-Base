#!/usr/bin/env python3
"""
audit-read-through.py - this exact text has been read, and its pages looked at, first to last.

WHY THIS EXISTS
    A document can agree with every source and still be wrong about itself: a chapter
    pointer that names the wrong chapter, a count that does not match its list, a rule
    the text breaks. Only reading the whole document finds these. When that reading
    waits until the PDF is built, each find costs another build and another release.
    The same holds for the look of the pages: an overlapped figure or a rule through a
    label is seen only on the page, and one the last edition had too is still a fault.

WHAT IT DOES
    Compares the document's source with its read-through record, read-through.md in the
    document's folder. The record names each source file and each of the document's own
    style files with its hash and line count, so any later change to one makes the
    record stale, for that file only. It also holds the look at the test render.

    --list prints every pointer from one place in the document to another ("the last
    chapter", "Step 2", "described above"). Each one is followed to its target.
    --stamp puts the pointer count and the file lines for the current text into the
    record. Run it after the reading, never before. With no record yet, it prints them.

THE RECORD
    second-reader: yes          someone who did not write or edit the text read it too
    pointers: 212               every pointer --list prints, followed
    open: 0                     mistakes found and not yet fixed
    pages: 176                  pages in the last test render
    pages-viewed: 176           pages looked at in it, at a size that can be read
    page-faults-open: 0         layout faults not yet fixed, old ones included
    second-page-reader: yes     someone not told what was found or fixed looked at every page too
    file: <sha256> <lines> <path>      one for each source file

LIMITS
    It proves that a reading was recorded for this text. It cannot judge the reading.

USAGE
    audit-read-through.py --slug SLUG [--list | --stamp]
    audit-read-through.py --self-test

EXIT STATUS
    0  the record covers this text, with nothing open
    1  no record, a stale record, or open mistakes
    2  could not run (never treat as clean)
"""

import argparse
import hashlib
import re
import sys
from pathlib import Path

DOCPROD = Path(__file__).resolve().parents[2] / "document-production"
UNREAD = {"CHANGELOG.md", "README.md", "README-SACRED.md"}
PLACE = r"(?:chapter|section|part|appendix|step|table|figure|page|list|example|sidebar)s?"
POINTER = re.compile(
    r"\b(?:last|next|previous|earlier|later|preceding|following|coming|this|that|same|first|second|third)\s+"
    + PLACE + r"\b"
    r"|\b(?:chapter|section|part|appendix|step|table|figure|force|page)s?\s+(?:\d[\d.]*|(?-i:[IVX]+|[A-H]))\b"
    r"|§\s*\d[\d.]*"
    r"|\b(?:end|start|beginning|top|bottom)\s+of\s+(?:this|the|that)\s+" + PLACE + r"\b"
    r"|\b(?:above|below|earlier|later on|further on|as (?:we|you) saw|you(?:'|’)ll meet|we(?:'|’)ll meet|"
    r"we met|already met|back in|comes? back to)\b",
    re.I)


def sources(slug):
    for parent in ("manuals", "app-notes"):
        doc = DOCPROD / parent / slug
        if doc.is_dir():
            break
    else:
        raise ValueError(f"no manuals/{slug} or app-notes/{slug}")
    texts = [p for p in (doc / "opus-master").rglob("*.md")
             if p.name not in UNREAD and "backup" not in p.name
             and not {"archive", "archived", "archived-2025", "audit"} & set(p.parts)]
    if not texts:
        raise ValueError(f"no source text under {doc}/opus-master")
    templates = DOCPROD / "workspace" / slug / "templates"
    styles = [p for p in templates.glob("*") if p.suffix in (".sty", ".latex") and "backup" not in p.name]
    return doc, sorted(texts), sorted(styles)


def stamp(path):
    data = path.read_bytes()
    return hashlib.sha256(data).hexdigest(), data.count(b"\n")


def pointers(text):
    """Yield (line number, matched words, line). Comments are not printed, so not checked."""
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    text = re.sub(r"^#.*$", "", text, flags=re.M)
    lines = text.split("\n")
    for match in POINTER.finditer(text):
        if "\n\n" in match.group(0):
            continue
        number = text.count("\n", 0, match.start()) + 1
        last = number + match.group(0).count("\n")
        yield number, " ".join(match.group(0).split()), " ".join(s.strip() for s in lines[number - 1:last])


def judge(record, files, pointer_count):
    """Return the reasons this record does not cover the text."""
    problems = []
    field = lambda name: (re.search(rf"^{name}:\s*(\S+)", record, re.M) or [None, None])[1]
    noted = {path: (sha, int(lines)) for sha, lines, path in
             re.findall(r"^file:\s+([0-9a-f]{64})\s+(\d+)\s+(\S+)", record, re.M)}
    for path, (sha, lines) in files.items():
        if path not in noted:
            problems.append(f"never read: {path}")
        elif noted[path] != (sha, lines):
            problems.append(f"changed since it was read: {path}")
    if field("second-reader") != "yes":
        problems.append("no second reader recorded")
    if field("pointers") != str(pointer_count):
        problems.append(f"pointers followed: {field('pointers')}, in the text: {pointer_count}")
    if field("open") != "0":
        problems.append(f"mistakes still open: {field('open')}")
    if not (field("pages") or "").isdigit() or int(field("pages")) == 0 or field("pages-viewed") != field("pages"):
        problems.append(f"pages looked at: {field('pages-viewed')} of {field('pages')}")
    if field("page-faults-open") != "0":
        problems.append(f"layout faults still open: {field('page-faults-open')}")
    if field("second-page-reader") != "yes":
        problems.append("no second reader of the pages recorded")
    return problems


def self_test():
    sha = "a" * 64
    files = {"body.md": (sha, 10)}
    good = ("second-reader: yes\npointers: 2\nopen: 0\npages: 9\npages-viewed: 9\npage-faults-open: 0\n"
            "second-page-reader: yes\n"
            f"file: {sha} 10 body.md\n")
    cases = {
        "a complete record": (good, 0),
        "no record": ("", 7),
        "text changed after reading": (good.replace("a" * 64, "b" * 64), 1),
        "a pointer added": (good.replace("pointers: 2", "pointers: 1"), 1),
        "one reader only": (good.replace("second-reader: yes", "second-reader: no"), 1),
        "one reader of the pages": (good.replace("page-reader: yes", "page-reader: no"), 1),
        "a mistake left open": (good.replace("\nopen: 0", "\nopen: 1"), 1),
        "a page not looked at": (good.replace("viewed: 9", "viewed: 8"), 1),
        "no pages counted": (good.replace(": 9", ": 0"), 1),
        "a layout fault left open": (good.replace("faults-open: 0", "faults-open: 1"), 1),
    }
    ok = True
    for name, (record, expect) in cases.items():
        got = len(judge(record, files, 2))
        ok &= got == expect
        print(f"{'ok  ' if got == expect else 'FAIL'} {name}")
    sample = "The arm of the last\nchapter.\nSee Step 2 and the table.\n<!-- the next chapter -->\n# Chapter 3: Name"
    found = [(number, words) for number, words, _ in pointers(sample)]
    passed = found == [(1, "last chapter"), (3, "Step 2")]
    print(f"{'ok  ' if passed else 'FAIL'} pointers found in prose and across lines, not in comments or headings")
    return 0 if ok and passed else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--slug")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--stamp", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not args.slug:
        ap.error("--slug is required")
    try:
        doc, texts, styles = sources(args.slug)
        found = [(p, *hit) for p in texts for hit in pointers(p.read_text(encoding="utf-8"))]
        files = {str(p.relative_to(DOCPROD)): stamp(p) for p in texts + styles}
        record_path = doc / "read-through.md"
        record = record_path.read_text(encoding="utf-8") if record_path.is_file() else ""
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}")
        return 2
    if args.list:
        for path, number, words, line in found:
            print(f"{path.name}:{number}: [{words}] {line}")
        print(f"{len(found)} pointers")
        return 0
    if args.stamp:
        block = f"pointers: {len(found)}\n" + "".join(
            f"file: {sha} {lines} {path}\n" for path, (sha, lines) in files.items())
        if record:
            kept = re.sub(r"^(?:pointers|file):.*(?:\n|\Z)", "", record, flags=re.M).rstrip("\n")
            record_path.write_text(f"{kept}\n{block}", encoding="utf-8")
            print(f"stamped {record_path}")
        else:
            print(block, end="")
        return 0
    problems = judge(record, files, len(found))
    for problem in problems:
        print(f"  {problem}")
    lines = sum(n for _, n in files.values())
    print(f"{'NOT READ' if problems else 'CLEAN'}  {len(files)} files, {lines} lines, {len(found)} pointers: {args.slug}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
