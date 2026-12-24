#!/usr/bin/env python3
"""
audit-yaml-served-prose.py -- the served KB carries the fact, not its provenance.

Reads SERVED TEXT only: the text an agent receives after the delivery filter. The filter's rule
(the stripped key names, and whether column-0 comments go) is read from DELIVERY_FILTER in
engineering/tools/generate-p2kb-index.py, its one definition; this script holds no copy of it.
A line the filter removes (a stripped key with everything nested under it, a column-0 comment)
is never examined.

WHAT FAILS, on a served line:
  documentary attribution   "Parallax's documents / documentation ...", "Parallax's instruction
                            table", "the documents give / state / say / name / differ"
  provenance phrases        "hardware-verified", "on silicon", "in N of N" (a count of runs),
                            "measured", "tested", "in the tests", "not run on the board"
  register id               an EF-, CP-, XF-, F- or G- id with three digits (attribution class)
  document title            "Silicon Doc", "P2 Datasheet", "the Datasheet", "Hardware Manual",
                            "PASM2 Manual", "Spin2 Documentation", "the mode text", "its text
                            names" (attribution class; a part's own datasheet passes)
  served unknown            "not documented", "undocumented", "not established / known /
                            measured", "is unknown", "unknown:", "no source states",
                            "publishes no", "untested" (provenance class): an unknown is turned
                            into a known, a form, or no line at all (AUTHORITATIVE-SOURCES.md
                            §1.7.1), never served as an unknown

WHAT IS EXEMPT
  * A scope statement ("in cog execution") matches no pattern, so it passes by itself.
  * The erratum record keys `untested` and `not_affected` are content: their values (the key's
    line and every line nested under it) are exempt from the provenance patterns, never from
    the attribution patterns.
  * A line named in the allow-list file (served-prose-allowlist.yaml, beside this script): one
    reviewed entry per line, each with the file, the pattern it excuses, the exact line text
    and the reason. An entry that excuses a line only because it records where a fact came from
    is not a legal entry; the allow-list holds scope statements and content that happens to use
    a pattern word, nothing else. An entry with no reason, or one that matches no line, is
    refused.

Community catalogue files (deliverables/ai/P2/community/) are third-party catalogue text, not
claims the KB makes; they are skipped unless --include-community is given. manifest.yaml files
are skipped as the index generator skips them.

Usage:
    audit-yaml-served-prose.py [path ...]             # default: deliverables/ai/P2
    audit-yaml-served-prose.py --report-only          # list the failing lines, always exit 0
    audit-yaml-served-prose.py --report-md FILE       # also write the counts and line list as markdown
    audit-yaml-served-prose.py --allow-list FILE      # a different allow-list
    audit-yaml-served-prose.py --negative-control     # alias: --self-test

Exit 0 clean (or --report-only), 1 a failing line or a refused allow-list entry, 2 nothing measured.
"""
import argparse
import collections
import importlib.util
import re
import sys
import tempfile
from pathlib import Path

try:
    import yaml
except ImportError:
    print("PyYAML not available", file=sys.stderr)
    sys.exit(2)

ROOT = Path(__file__).resolve().parents[3]
SERVED_ROOT = ROOT / "deliverables" / "ai" / "P2"
DEFAULT_ALLOW_LIST = Path(__file__).resolve().parent / "served-prose-allowlist.yaml"
WS = " \t\n\v\f\r"

# name -> (class, regex). Class 'attribution' is never exempted by an erratum key.
PATTERNS = {
    "attribution": ("attribution", re.compile(
        r"Parallax'?s? (?:documents|documentation|instruction table)"
        r"|the documents (?:also )?(?:give|state|say|name|differ)"
        r"|documents differ", re.I)),
    "hardware-verified": ("provenance", re.compile(r"hardware[- ]verified", re.I)),
    "on silicon": ("provenance", re.compile(r"\bon silicon\b", re.I)),
    "in N of N": ("provenance", re.compile(r"\b\d[\d,_]* of (?:the )?\d[\d,_]*\b")),
    "measured": ("provenance", re.compile(r"\bmeasured\b", re.I)),
    "tested": ("provenance", re.compile(r"(?<![un])\btested\b", re.I)),
    "in the tests": ("provenance", re.compile(r"\bin the tests?\b", re.I)),
    "not run": ("provenance", re.compile(r"not (?:been )?run on the board|has not been run", re.I)),
    "register id": ("attribution", re.compile(r"\b(?:EF|CP|XF|F|G)-\d{3}\b")),
    "document title": ("attribution", re.compile(
        r"\bSilicon Doc(?:umentation)?\b|\bP2 Datasheet\b|\bthe Datasheet\b|\bHardware Manual\b"
        r"|\bPASM2 Manual\b|\bSpin2 (?:Language )?Documentation\b|\bthe mode text\b"
        r"|\b(?:its|the) texts? names?\b")),
    "served unknown": ("provenance", re.compile(
        r"\bnot documented\b|\bundocumented\b|\bnot (?:yet )?(?:established|known|measured)\b"
        r"|\bis unknown\b|\bunknown:|\bno source states\b|\bpublishes no\b|\buntested\b", re.I)),
}

CONTENT_KEYS = ("untested", "not_affected")
# In a --report-md file, text above this line is kept across runs; the tool rewrites from it down.
REPORT_MARKER = "<!-- served-prose gate output: rewritten by the tool from here down -->"


def load_filter():
    """DELIVERY_FILTER, from the one place the rule is defined."""
    spec = importlib.util.spec_from_file_location("gen_index", ROOT / "engineering/tools/generate-p2kb-index.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.DELIVERY_FILTER


def served_lines(text, rule):
    """Yield (lineno, line, exempt_provenance) for each line the filter delivers.

    The removal logic is the delivery filter's line rule: a stripped key drops itself and every
    following blank, comment or deeper-indented line; a column-0 comment drops when the rule
    says so. `exempt_provenance` marks the lines of an erratum content key's value.
    """
    fields = set(rule["remove_fields"])
    dropping, drop_indent = False, 0
    exempt_indent = None
    for n, line in enumerate(text.split("\n"), 1):
        body = line.lstrip(WS)
        indent = len(line) - len(body)
        if dropping:
            if body == "" or body.startswith("#"):
                continue
            if indent > drop_indent:
                continue
            dropping = False
        if rule["remove_column0_comments"] and line.startswith("#"):
            continue
        colon = body.find(":")
        if colon > 0 and body[:colon] in fields:
            dropping, drop_indent = True, indent
            continue
        if exempt_indent is not None:
            if body == "" or indent > exempt_indent:
                yield n, line, True
                continue
            exempt_indent = None
        key_part = body[2:].lstrip(WS) if body.startswith("- ") else body
        colon2 = key_part.find(":")
        if colon2 > 0 and key_part[:colon2] in CONTENT_KEYS:
            exempt_indent = indent
            yield n, line, True
            continue
        yield n, line, False


def scan_text(text, rule, patterns=PATTERNS):
    """Return [(lineno, line, [pattern names])] for the served lines that match a pattern."""
    hits = []
    for n, line, exempt in served_lines(text, rule):
        names = [name for name, (cls, rx) in patterns.items()
                 if rx.search(line) and not (exempt and cls == "provenance")]
        if names:
            hits.append((n, line, names))
    return hits


def load_allow_list(path):
    """Return (entries, problems). Each entry: file, pattern(s), text, reason."""
    if not path.exists():
        return [], []
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    entries, problems = [], []
    for i, e in enumerate(data.get("entries") or [], 1):
        if not isinstance(e, dict):
            problems.append(f"entry {i}: not a mapping")
            continue
        missing = [k for k in ("file", "pattern", "text", "reason") if not str(e.get(k, "")).strip()]
        if missing:
            problems.append(f"entry {i} ({e.get('file', '?')}): missing {', '.join(missing)}")
            continue
        pats = e["pattern"] if isinstance(e["pattern"], list) else [e["pattern"]]
        unknown = [p for p in pats if p not in PATTERNS]
        if unknown:
            problems.append(f"entry {i} ({e['file']}): unknown pattern {unknown}")
            continue
        entries.append({"file": e["file"], "pattern": set(pats), "text": str(e["text"]).strip(),
                        "reason": e["reason"], "used": False, "n": i})
    return entries, problems


def apply_allow_list(rel, line, names, entries):
    """Drop the pattern names an allow-list entry excuses for this exact file and line text."""
    left = []
    stripped = line.strip()
    for name in names:
        excused = False
        for e in entries:
            if e["file"] == rel and e["text"] == stripped and name in e["pattern"]:
                e["used"] = True
                excused = True
        if not excused:
            left.append(name)
    return left


def collect_files(paths, include_community):
    files = []
    for p in paths:
        p = Path(p)
        found = [p] if p.is_file() else sorted(p.rglob("*.yaml"))
        for f in found:
            if f.name == "manifest.yaml":
                continue
            if not include_community and "community" in f.parts:
                continue
            files.append(f)
    return files


def rel_name(f):
    try:
        return f.resolve().relative_to(SERVED_ROOT).as_posix()
    except ValueError:
        return f.as_posix()


def audit(files, rule, entries):
    """Return (failures, line_counts, file_counts, files_read).

    failures: [(rel, lineno, line, names)] after the allow-list.
    """
    failures = []
    lc, fc = collections.Counter(), collections.Counter()
    for f in files:
        rel = rel_name(f)
        text = f.read_text(encoding="utf-8", errors="replace")
        seen = set()
        for n, line, names in scan_text(text, rule):
            names = apply_allow_list(rel, line, names, entries)
            if not names:
                continue
            failures.append((rel, n, line.strip(), names))
            for name in names:
                lc[name] += 1
                if name not in seen:
                    fc[name] += 1
                    seen.add(name)
    return failures, lc, fc


def counts_table(lc, fc):
    rows = ["| pattern | lines | files |", "|---|---:|---:|"]
    for name in PATTERNS:
        rows.append(f"| {name} | {lc[name]} | {fc[name]} |")
    return rows


def write_report(path, failures, lc, fc, nfiles, include_community):
    total_files = len({f[0] for f in failures})
    keep = ["# Served-prose gate: failing lines", ""]
    target = Path(path)
    if target.exists():
        old = target.read_text(encoding="utf-8")
        if REPORT_MARKER in old:
            keep = old.split(REPORT_MARKER)[0].rstrip("\n").split("\n") + [""]
    out = keep + [REPORT_MARKER, "",
           f"Files read: {nfiles}" + (" (community catalogue included)" if include_community else " (community catalogue skipped)")
           + f". Failing lines: {len({(f[0], f[1]) for f in failures})} in {total_files} files "
           "(a line matching two patterns counts once here, once per pattern in the table).", ""]
    out += counts_table(lc, fc) + ["", "## Lines", ""]
    for rel, n, line, names in failures:
        out.append(f"- `{rel}:{n}` [{', '.join(names)}] {line[:200].replace('|', chr(92) + '|')}")
    Path(path).write_text("\n".join(out) + "\n", encoding="utf-8")


def run_audit(args):
    rule = load_filter()
    paths = args.paths or [SERVED_ROOT]
    files = collect_files(paths, args.include_community)
    if not files:
        print("served-prose: no YAML files to read", file=sys.stderr)
        return 2
    entries, problems = load_allow_list(Path(args.allow_list))
    failures, lc, fc = audit(files, rule, entries)
    read = {rel_name(f) for f in files}
    stale = [e for e in entries if not e["used"] and e["file"] in read]
    for p in problems:
        print(f"ALLOW-LIST REFUSED: {p}")
    for e in stale:
        print(f"ALLOW-LIST STALE: entry {e['n']} ({e['file']}) matches no line: {e['text'][:80]}")
    for rel, n, line, names in failures:
        print(f"{rel}:{n}: [{', '.join(names)}] {line[:160]}")
    print("\n".join(counts_table(lc, fc)))
    nlines = len({(f[0], f[1]) for f in failures})
    print(f"served-prose: {len(files)} files read, {nlines} failing lines in "
          f"{len({f[0] for f in failures})} files, {len(entries)} allow-list entries "
          f"({sum(e['used'] for e in entries)} in use)")
    if args.report_md:
        write_report(args.report_md, failures, lc, fc, len(files), args.include_community)
    if args.report_only:
        return 0
    return 1 if (failures or problems or stale) else 0


# ---------------------------------------------------------------- negative control

# (class, planted served line). Each is a removal class the evidence-trust sweeps target.
PLANTED = {
    "attribution": "    note: Parallax's documents also give a 20-bit signed offset for the label.",
    "hardware-verified": "    result: hardware-verified on every part.",
    "on silicon": "    note: the second form was tried on silicon and holds.",
    "in N of N": "    note: the flag was set in 5 of 5 runs.",
    "measured": "    note: the latency measured 9 clocks.",
    "tested": "    note: this form was tested on the board.",
    "in the tests": "    note: seen in the tests only.",
    "not run": "    note: the case is not run on the board.",
    "register id": "    note: the flag holds across a restart (EF-145).",
    "document title": "    note: the Silicon Doc gives the encoding as above.",
    "served unknown": "    note: Not documented: the state during reset.",
}
# pattern -> (substring of the regex source, replacement): a mutant that no longer detects its class
MUTANTS = {
    "attribution": ("documents|documentation", "documentz|documentation"),
    "hardware-verified": ("hardware", "hardwarf"),
    "on silicon": ("silicon", "silicom"),
    "in N of N": (" of ", " off "),
    "measured": ("measured", "measurd"),
    "tested": ("tested", "tester"),
    "in the tests": ("tests", "testz"),
    "not run": ("run on the board", "rum on the board"),
    "register id": ("EF|CP", "EZ|CP"),
    "document title": ("Silicon Doc", "Silicom Doc"),
    "served unknown": ("not documented", "not documentez"),
}

def negative_control():
    rule = load_filter()
    bad = 0

    def check(label, ok):
        nonlocal bad
        print(f"  {'ok  ' if ok else 'FAIL'} {label}")
        if not ok:
            bad += 1

    print("control 1: each planted removal-class line fails")
    for name, line in PLANTED.items():
        hit = [h for h in scan_text(line + "\n", rule) if name in h[2]]
        check(f"planted [{name}] fails", bool(hit))

    print("control 2: a mutated pattern flips the verdict")
    for name, (old, new) in MUTANTS.items():
        cls, rx = PATTERNS[name]
        mutated_src = rx.pattern.replace(old, new)
        changed = mutated_src != rx.pattern
        mutant = dict(PATTERNS)
        mutant[name] = (cls, re.compile(mutated_src, rx.flags))
        flipped = not [h for h in scan_text(PLANTED[name] + "\n", rule, mutant) if name in h[2]]
        check(f"mutant of [{name}] no longer fails the planted line", changed and flipped)

    print("control 3: lines that must pass")
    passes = {
        "scope statement 'in cog execution'": "    note: in cog execution the flag is set at once.",
        "column-0 comment is not served": "# Parallax's documents give this; measured in 3 of 3 runs\nkey: v",
        "stripped key's value is not served": "source: Parallax's documents, hardware-verified, measured\nkey: v",
        "stripped key's nested lines are not served": "sources:\n  - Parallax's documentation tested\n  - measured\nkey: v",
        "untested value is exempt from provenance": "untested: not tested on silicon, measured nowhere\nkey: v",
        "nested not_affected value is exempt": "silicon_errata:\n  not_affected:\n    - run in 3 of 3 tests, measured\n  effect: x",
        "a pin number is no register id": "    note: P58 and P59 carry the flash bus; 8-bit F-format.",
        "a sensor's own datasheet is no document title": "    note: take the supply range from the sensor's own datasheet.",
    }
    for label, text in passes.items():
        check(label, not scan_text(text + "\n", rule))
    untested = scan_text("    note: this form is untested.\n", rule)
    check("'untested' is a served-unknown hit, not a 'tested' hit",
          bool(untested) and "tested" not in untested[0][2] and "served unknown" in untested[0][2])

    print("control 4: exemptions that must NOT apply")
    check("attribution inside an untested value still fails",
          bool(scan_text("untested: Parallax's documents give this\n", rule)))
    check("a key after an exempt block is read again",
          bool(scan_text("not_affected:\n  - x\nnote: measured 4 clocks\n", rule)))
    check("a key after a stripped block is read again",
          bool(scan_text("source:\n  - x\nnote: measured 4 clocks\n", rule)))

    print("control 5: the allow-list")
    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        f = d / "p.yaml"
        f.write_text("a:\n  note: 4 of the 8 cogs run the loop.\n  other: measured 9 clocks\n", encoding="utf-8")
        al = d / "al.yaml"
        al.write_text(yaml.safe_dump({"entries": [
            {"file": f.as_posix(), "pattern": "in N of N", "text": "note: 4 of the 8 cogs run the loop.",
             "reason": "a count of cogs in the architecture, not of test runs"}]}), encoding="utf-8")
        entries, problems = load_allow_list(al)
        fails, lc, _ = audit([f], rule, entries)
        check("'4 of the 8 cogs' passes through its allow-list entry", lc["in N of N"] == 0 and not problems)
        check("the entry covers only its own line ('measured' still fails)", lc["measured"] == 1)
        check("the allow-list entry is marked in use", entries[0]["used"])
        entries2, _ = load_allow_list(Path(td) / "none.yaml")
        _, lc2, _ = audit([f], rule, entries2)
        check("without the entry the same line fails", lc2["in N of N"] == 1)
        al.write_text(yaml.safe_dump({"entries": [
            {"file": f.as_posix(), "pattern": "in N of N", "text": "note: 4 of the 8 cogs run the loop."}]}), encoding="utf-8")
        _, problems3 = load_allow_list(al)
        check("an entry with no reason is refused", bool(problems3))
        al.write_text(yaml.safe_dump({"entries": [
            {"file": f.as_posix(), "pattern": "in N of N", "text": "no such line", "reason": "x"}]}), encoding="utf-8")
        entries4, _ = load_allow_list(al)
        audit([f], rule, entries4)
        check("an entry matching no line is reported stale", not entries4[0]["used"])

    print("control 6: the filter rule is the generator's, not a copy")
    check("remove_fields come from DELIVERY_FILTER", "source" in rule["remove_fields"] and "sources" in rule["remove_fields"])
    check("this script defines no remove_fields list of its own", "remove_fields': " not in Path(__file__).read_text(encoding="utf-8").split("def load_filter")[0])

    print(f"negative control: {'PASS' if not bad else f'FAIL ({bad})'}")
    return 0 if not bad else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--report-only", action="store_true")
    ap.add_argument("--report-md")
    ap.add_argument("--allow-list", default=str(DEFAULT_ALLOW_LIST))
    ap.add_argument("--include-community", action="store_true")
    ap.add_argument("--negative-control", "--self-test", action="store_true", dest="negative_control")
    args = ap.parse_args()
    if args.negative_control:
        sys.exit(negative_control())
    sys.exit(run_audit(args))


if __name__ == "__main__":
    main()
