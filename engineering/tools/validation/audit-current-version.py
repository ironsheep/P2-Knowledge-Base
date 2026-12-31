#!/usr/bin/env python3
"""Every page that states a document's current version states the right one.

WHY THIS EXISTS
    `release-manual` Phase 4 searched for the version just replaced. A table that had
    been stale for several releases never matched: app-notes/README.md still listed
    P2AN001 to P2AN004 at 1.0.0 and 1.0.1 on 2026-12-31, each several releases behind.
    This check looks for any version that is not the current one.

WHAT IT CHECKS
    Homes     the download index, the publication roster and the document dashboard must
              state the current version, and so must the announcement draft when it is on
              this machine and lists the document. A home that is missing fails.
    Anywhere  in every other Markdown page, a version printed for a document must be the
              current one: in a table row that names it, right after its name, or in
              words such as "is at v1.1.2".

WHAT IT LEAVES ALONE
    History: changelogs, archives, audits, plans, talks, campaign records, registers, and
    any line that carries a day (2026-07-03) or says "prior". A dated line is a record of
    that day, unless it also says "is at". Give a line a date only when it is a record.
    A document's own text (opus-master) is also left alone: changing it needs a new build.

USAGE   audit-current-version.py --slug <slug> --version <X.Y.Z>   the release being cut
        audit-current-version.py                                   all, against their tags
Exit 0 = clean. Exit 1 = a wrong version. Exit 2 = usage, or a document not in NAMES.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DOCPROD = "engineering/document-production"
INDEX = "deliverables/documents/README.md"
HOMES = [f"{DOCPROD}/PUBLICATION-ROSTER.md", f"{DOCPROD}/README.md"]

# slug -> (PDF stem, index page, every name our pages use for it). App notes need no entry.
NAMES = {
    "ai-privacy-guide": ("Claude-Code-Privacy-Guide-for-P2-Developers",
                         "deliverables/developer-docs/ai-development/README.md",
                         ["AI Privacy Guide", "Privacy Guide for P2 Developers"]),
    "p2-architect-guide": ("P2-Architect-Guide", INDEX, ["Architect's Guide"]),
    "p2-assembly-language-manual": ("P2-Assembly-Language-Manual", INDEX, [
        "Assembly Reference", "Assembly Language Reference", "Assembly Language Manual"]),
    "p2-debug-window-manual": ("P2-Debug-Window-Manual", INDEX, ["Debug Window"]),
    "p2-getting-started-guide": ("P2-Getting-Started-Guide", INDEX, ["Getting Started"]),
    "p2-io-and-smart-pins-user-guide": ("P2-IO-and-Smart-Pins-User-Guide", INDEX, [
        "I/O & Smart Pins", "I/O and Smart Pins", "IOSP"]),
    "p2-pasm-desilva-style": ("P2-PASM-deSilva-Style", INDEX, [
        "deSilva", "P2 Assembly Programming"]),
    "p2-single-step-debugger-manual": ("P2-Single-Step-Debugger-Manual", INDEX, [
        "Single-Step Debugger"]),
    "p2-streamer-programming-guide": ("P2-Streamer-Programming-Guide", INDEX, [
        "Streamer Guide", "Streamer Programming Guide"]),
    "p2-xbyte-programming-guide": ("P2-XBYTE-Programming-Guide", INDEX, [
        "Interpreters & Emulators", "XBYTE Guide", "XBYTE Programming Guide"]),
    "pnut-term-ts-user-guide": ("PNut-Term-TS-User-Guide", INDEX, [
        "PNut-Term-TS User Guide", "PNut-Term-TS Guide"]),
}
HISTORY = re.compile(
    r"(^|/)(history|archive[^/]*|correction-sweeps|sources|external-(sources|inputs)|audit|"
    r"sprint|verification|code-validation|initial-chapter-generation|presentation|"
    r"opus-master|REF[^/]*)/"
    r"|(^|/)[^/]*changelog[^/]*$|engineering/analysis/20\d\d-|engineering/planning/"
    r"|deliverables/ai/|-REPORT\.md$|(^|/)(release-steps|read-through|PLANNING)\.md$"
    r"|20\d\d-\d\d-\d\d[^/]*\.md$|pipelines/document-production-pipeline\.md$"
    r"|(^|/)(PUNCH-LIST|PLATFORM-FEATURE-ADOPTION|P2KB-CORRECTION-FINDINGS|"
    r"YAML-HEAD-DASHBOARD)\.md$"
    r"|document-production/workspace/[^/]+/(?!README)[^/]+\.md$", re.I)
DATED = re.compile(r"\b20\d\d-\d\d-\d\d\b")
PRIOR = re.compile(r"\bprior\b", re.I)
ANY = re.compile(r"\d+\.\d+\.\d+")
BREAK = re.compile(r"\||\. |;|pnut-ts|\d+\.\d+\.\d+", re.I)
VER = r"v?(\d+\.\d+\.\d+)\b"
CELL = re.compile(rf"^\W*(?:version )?{VER}\W*$", re.I)
SAYS = re.compile(rf"(?:\bis (?:now )?at|\bcurrently(?: released)?(?: at)?|\bcurrent version:?)\W*{VER}", re.I)
SPAN = 60        # letters allowed between a name and the version printed for it


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True,
                          text=True, check=True).stdout.splitlines()


def latest_tag(slug, tags):
    mine = [t.split("-v")[-1] for t in tags if re.fullmatch(
        re.escape(slug) + r"-v\d+\.\d+\.\d+", t, re.I)]
    return max(mine, key=lambda v: [int(x) for x in v.split(".")], default=None)


def documents():
    docs = {s: (p, i, [s, p, *n]) for s, (p, i, n) in NAMES.items()}
    for d in sorted((ROOT / DOCPROD / "app-notes").glob("P2AN*")):
        if d.is_dir():
            docs[d.name] = (d.name, INDEX, [d.name])
    return docs


def index_version(text, stem):
    """The version in the entry whose download link is this PDF."""
    at = text.find(f"/{stem}.pdf")
    if at < 0:
        return None
    start = max(text.rfind("\n#", 0, at), text.rfind("\n- ", 0, at))
    ends = [e for e in (text.find("\n#", at), text.find("\n- ", at)) if e >= 0]
    m = re.search(VER, text[start:min(ends, default=len(text))])
    return m and m[1]


def statements(rel, text, docs):
    """Yield (line number, slug, version, line) for every current-version statement."""
    names = sorted(((n, s) for s, (_, _, ns) in docs.items() for n in ns),
                   key=lambda x: -len(x[0]))
    find = re.compile("|".join(re.escape(n) for n, _ in names), re.I)
    slug_of = {n.lower(): s for n, s in names}
    own = next((s for s in docs if f"/{s}/" in rel), None)
    for no, raw in enumerate(text.splitlines(), 1):
        if not ANY.search(raw) or PRIOR.search(raw):
            continue
        dated = DATED.search(raw)
        line = re.sub(r"v[\d.]+ *-> *(?=v\d)", "", raw)
        hits = [(m.end(), slug_of[m[0].lower()]) for m in find.finditer(line)]
        seen = set()
        if line.lstrip().startswith("|") and hits and not dated:
            for cell in line.split("|"):
                m = CELL.match(cell)
                if m:
                    seen.add((hits[0][1], m[1]))
        for m in () if dated else re.finditer(VER, line):
            before = [h for h in hits if h[0] <= m.start()]
            if before and m.start() - before[-1][0] <= SPAN and not BREAK.search(
                    line[before[-1][0]:m.start()]):
                seen.add((before[-1][1], m[1]))
        m = SAYS.search(line)
        if m and (own or hits):
            seen.add((hits[0][1] if hits else own, m[1]))
        for slug, version in sorted(seen):
            yield no, slug, version, raw.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug")
    ap.add_argument("--version")
    a = ap.parse_args()
    if bool(a.slug) != bool(a.version):
        ap.error("--slug and --version go together")
    docs, tags = documents(), git("tag")
    if a.slug and a.slug not in docs:
        print(f"ERROR: {a.slug} is not in NAMES; add its PDF and the names our pages use")
        return 2
    want = {a.slug: a.version} if a.slug else {
        s: v for s in docs if (v := latest_tag(s, tags))}

    pages = [p for p in git("ls-files", "-co", "--exclude-standard", "*.md")
             if not HISTORY.search(p) and (ROOT / p).is_file()]
    drafts = sorted((ROOT / "DRAFTS").glob("COMMUNITY-REVIEW-ANNOUNCEMENT-v*.md"),
                    key=lambda p: int(re.search(r"-v(\d+)", p.name)[1]))
    post = [str(drafts[-1].relative_to(ROOT))] if drafts else []
    bad, stated = [], {}
    for rel in pages + post:
        text = (ROOT / rel).read_text(encoding="utf-8", errors="replace")
        for no, slug, version, line in statements(rel, text, docs):
            if slug in want:
                stated.setdefault((rel, slug), set()).add(version)
                if version != want[slug]:
                    bad.append(f"{rel}:{no}: {slug} is {want[slug]}, this says {version}: {line[:110]}")

    for slug, version in want.items():
        stem, index, _ = docs[slug]
        got = index_version((ROOT / index).read_text(encoding="utf-8"), stem)
        if got != version:
            bad.append(f"{index}: the entry for {slug} says {got}, not {version}")
        listed = post and f"/{stem}.pdf" in (ROOT / post[0]).read_text(encoding="utf-8")
        for home in HOMES + (post if listed else []):
            if version not in stated.get((home, slug), ()):
                bad.append(f"{home}: does not state {slug} {version}")

    for b in dict.fromkeys(bad):
        print("  " + b)
    n = sum(len(v) for (_, s), v in stated.items() if s in want)
    print(f"{'RED' if bad else 'GREEN'}: {len(want)} document(s), {len(pages) + len(post)} pages read, "
          f"{n} version statement(s); {len(dict.fromkeys(bad))} wrong or missing")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
