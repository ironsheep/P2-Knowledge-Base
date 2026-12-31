#!/usr/bin/env python3
"""Block a release until every step of the release skill has a recorded result.

The list of steps is read from the skill and its project overlay on every run. It is
never copied here, so it cannot become a shortened list. On 2026-12-31 four documents
were released from a condensed checklist that had dropped the overlay, both changelog
guides and the side-by-side with the released PDF; every other gate was green.

The record is <document folder>/release-steps.md, written fresh for each build:

    build: <md5 of the PDF>
    read: SKILL.md <md5>
    read: project-overlay.md <md5>
    read: changelog-voicing.md <md5>
    read: changelog-style-guide.md <md5>
    sheets viewed: <n> of <n>
    changelog lines checked: <n> of <n>
    source changes matched: <n> of <n>
    step 1a: <what was run or looked at, and what it showed>
    overlay "<heading>": <the same>

A step that does not apply says so and why. Steps 5b onward happen after this gate.

USAGE   audit-release-steps.py --slug <slug> --pdf <PDF> [--pdf <PDF>]
        audit-release-steps.py --slug <slug> --pdf <PDF> --show     (print the empty record)
Exit 0 = complete. Exit 1 = something missing. Exit 2 = usage or a file not found.
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DOCPROD = ROOT / "engineering/document-production"
SKILL = ROOT / ".claude/skills/release-manual/SKILL.md"
OVERLAY = ROOT / ".claude/skills/release-manual/project-overlay.md"
READ = [SKILL, OVERLAY,
        Path.home() / ".claude/skills-docs/guides/changelog-voicing.md",
        DOCPROD / "methodology/changelog-style-guide.md"]
MIN_WORDS = 4
MAX_CHANGELOG_WORDS = 25
BANNED = re.compile(r"no longer|previously|corrected from|before this fix", re.I)


def md5(p):
    return hashlib.md5(p.read_bytes()).hexdigest()


def skill_steps():
    text = SKILL.read_text(encoding="utf-8")
    steps = ["Phase " + n for n in re.findall(r"^## Phase (\d)\b", text, re.M)
             if not re.search(rf"^\*\*{n}[a-z] ", text, re.M)]
    steps += [s for s in re.findall(r"^\*\*(\d[a-z]) ", text, re.M)
              if not (s[0] == "5" and s[1] > "a")]
    return sorted(steps, key=lambda s: s.replace("Phase ", ""))


def overlay_parts():
    return re.findall(r"^## (.+?)\s*$", OVERLAY.read_text(encoding="utf-8"), re.M)


def top_entry_lines(changelog):
    entry = re.split(r"^## ", changelog.read_text(encoding="utf-8"), flags=re.M)[1]
    return re.findall(r"^- .+$", entry, re.M)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", required=True)
    ap.add_argument("--pdf", action="append", required=True)
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args()

    doc = next((DOCPROD / d / a.slug for d in ("manuals", "app-notes")
                if (DOCPROD / d / a.slug).is_dir()), None)
    pdfs = [Path(p) for p in a.pdf]
    need = READ + pdfs + ([doc / "opus-master/CHANGELOG.md"] if doc else [])
    gone = [str(p) for p in need if not p.is_file()]
    if doc is None or gone:
        print("ERROR: not found: " + (", ".join(gone) or a.slug))
        return 2
    steps, parts = skill_steps(), overlay_parts()
    if len(steps) < 15 or len(parts) < 8:
        print(f"ERROR: read only {len(steps)} steps and {len(parts)} overlay parts; "
              "the skill's headings have changed form")
        return 2
    lines = top_entry_lines(doc / "opus-master/CHANGELOG.md")

    if a.show:
        for p in pdfs:
            print("build:", md5(p))
        for p in READ:
            print("read:", p.name, md5(p))
        print("sheets viewed:  of \nchangelog lines checked:  of", len(lines))
        print("source changes matched:  of ")
        for s in steps:
            print(f"step {s}: ")
        for h in parts:
            print(f'overlay "{h}": ')
        return 0

    bad = []
    rec = doc / "release-steps.md"
    text = rec.read_text(encoding="utf-8") if rec.is_file() else ""
    if not text:
        bad.append(f"no record: {rec.relative_to(ROOT)}")
    for p in pdfs:
        if f"build: {md5(p)}" not in text:
            bad.append(f"the record is not for this build of {p.name}")
    for p in READ:
        if f"read: {p.name} {md5(p)}" not in text:
            bad.append(f"{p.name}: the current text is not recorded as read")

    for label in ("sheets viewed", "changelog lines checked", "source changes matched"):
        m = re.search(rf"^{label}: *(\d+) of (\d+)", text, re.M)
        if not m or m[1] != m[2] or m[1] == "0":
            bad.append(f"{label}: needs equal counts above zero")
        elif label.startswith("changelog") and int(m[2]) != len(lines):
            bad.append(f"{label}: the entry has {len(lines)} lines, the record says {m[2]}")

    for label in [f"step {s}" for s in steps] + [f'overlay "{h}"' for h in parts]:
        m = re.search(rf"^{re.escape(label)}: *(.*)$", text, re.M)
        if not m or len(m[1].split()) < MIN_WORDS:
            bad.append(f"no result recorded for {label}")

    for ln in lines:
        words = len(ln.split()) - 1
        if words > MAX_CHANGELOG_WORDS:
            bad.append(f"changelog line of {words} words (limit {MAX_CHANGELOG_WORDS}): {ln[:60]}")
        if BANNED.search(ln):
            bad.append(f"changelog line describes the past: {ln[:70]}")

    for b in bad:
        print("  " + b)
    print(f"{'RED' if bad else 'GREEN'}: {len(steps)} skill steps, {len(parts)} overlay parts, "
          f"{len(lines)} changelog lines; {len(bad)} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
