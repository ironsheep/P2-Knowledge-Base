"""Prototype of the served-prose gate: apply the delivery filter's line rule, then count pattern hits."""
import re, sys, pathlib, collections

ROOT = pathlib.Path(sys.argv[1])
REMOVE = {"documentation_level", "documentation_source", "enhancement_source", "last_updated",
          "manual_extraction_date", "scrape_tracking", "source", "source_reference", "sources",
          "verified_against"}
KEY = re.compile(r'^(\s*)(?:-\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*:')
PATS = {
    "attribution": re.compile(r"Parallax'?s? (documents|documentation|instruction table)|the documents (also )?(give|state|say|name|differ)|documents differ", re.I),
    "hardware-verified": re.compile(r"hardware[- ]verified", re.I),
    "on silicon": re.compile(r"\bon silicon\b", re.I),
    "in N of N": re.compile(r"\b\d[\d,_]* of \d[\d,_]*\b"),
    "measured": re.compile(r"\bmeasured\b", re.I),
    "tested": re.compile(r"(?<![un])\btested\b", re.I),
    "in the tests": re.compile(r"\bin the tests?\b", re.I),
    "not run": re.compile(r"not (been )?run on the board|has not been run", re.I),
}

def served_lines(text):
    skip_indent = None
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        if skip_indent is not None:
            if line.strip() == "" or indent > skip_indent:
                continue
            skip_indent = None
        m = KEY.match(line)
        if m and m.group(2) in REMOVE:
            skip_indent = len(m.group(1))
            continue
        yield n, line

files = collections.Counter(); lines = collections.Counter()
for f in sorted(ROOT.rglob("*.yaml")):
    if "community" in f.parts:
        continue
    seen = set()
    for n, line in served_lines(f.read_text(encoding="utf-8", errors="replace")):
        for name, p in PATS.items():
            if p.search(line):
                lines[name] += 1
                if name not in seen:
                    files[name] += 1; seen.add(name)
for name in PATS:
    print(f"{name:18} lines {lines[name]:5}  files {files[name]:4}")
