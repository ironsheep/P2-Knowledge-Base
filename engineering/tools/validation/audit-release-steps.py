#!/usr/bin/env python3
"""Block staging or a release until every step of its skill has a recorded result.

The list of steps is read from the skill and its project overlay on every run. It is
never copied here, so it cannot become a shortened list. On 2026-12-31 four documents
were released from a condensed checklist that had dropped the overlay, both changelog
guides and the side-by-side with the released PDF; every other gate was green.

--phase release (the default) reads release-manual and <document folder>/release-steps.md, for the
returned build. --phase prepare reads prepare-manual and <document folder>/prepare-steps.md, for the
approved test render. Each record is written fresh for each build:

    build: <md5 of the PDF>
    read: SKILL.md <md5>
    read: project-overlay.md <md5>
    read: changelog-voicing.md <md5>
    read: changelog-style-guide.md <md5>
    pages confirmed: <n> of <n>       (release: viewed, or the same as the approved render)
    pages viewed: <n> of <n>          (prepare)
    figures viewed enlarged: <n> of <n>              (prepare)
    faults closed on an enlarged picture: <n> of <n>   (prepare)
    changelog lines checked: <n> of <n>
    source changes matched: <n> of <n>
    step 1a: <what was run or looked at, and what it showed>
    overlay "<heading>": <the same>

A step that does not apply says so and why. Release steps 5b onward and preparation steps 6
and 7 happen after this gate.

USAGE   audit-release-steps.py --slug <slug> --pdf <PDF> [--pdf <PDF>] [--phase prepare]
        audit-release-steps.py --slug <slug> --pdf <PDF> --show     (print the empty record)
Exit 0 = complete. Exit 1 = something missing. Exit 2 = usage or a file not found.
"""
import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DOCPROD = ROOT / "engineering/document-production"
GUIDES = [Path.home() / ".claude/skills-docs/guides/changelog-voicing.md",
          DOCPROD / "methodology/changelog-style-guide.md",
          DOCPROD / "methodology/page-fault-standard.md"]
# phase: record, fewest steps and overlay parts a sound reading finds, counts to give.
# A count marked True may be 0 of 0.
PHASES = {
    "release": ("release-steps.md", 15, 8,
                {"pages confirmed": False, "changelog lines checked": False, "source changes matched": False}),
    "prepare": ("prepare-steps.md", 12, 6,
                {"pages viewed": False, "figures viewed enlarged": True,
                 "faults closed on an enlarged picture": True, "changelog lines checked": False,
                 "source changes matched": True}),
}
MIN_WORDS = 4
MAX_CHANGELOG_WORDS = 25
BANNED = re.compile(r"no longer|previously|corrected from|before this fix", re.I)


def md5(p):
    return hashlib.md5(p.read_bytes()).hexdigest()


def page_count(pdf):
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", out, re.M)[1])


def prepare_steps(text):
    steps = ["Step " + n for n in re.findall(r"^### Step (\d)\b", text, re.M)
             if n < "6" and not re.search(rf"^\*\*{n}[a-z] ", text, re.M)]
    steps += re.findall(r"^\*\*([1-5][a-z]) ", text, re.M)
    return sorted(steps, key=lambda s: s.replace("Step ", ""))


def skill_steps(skill, phase):
    text = skill.read_text(encoding="utf-8")
    if phase == "prepare":
        return prepare_steps(text)
    steps = ["Phase " + n for n in re.findall(r"^## Phase (\d)\b", text, re.M)
             if not re.search(rf"^\*\*{n}[a-z] ", text, re.M)]
    steps += [s for s in re.findall(r"^\*\*(\d[a-z]) ", text, re.M)
              if not (s[0] == "5" and s[1] > "a")]
    return sorted(steps, key=lambda s: s.replace("Phase ", ""))


def overlay_parts(overlay):
    return re.findall(r"^## (.+?)\s*$", overlay.read_text(encoding="utf-8"), re.M)


def top_entry_lines(changelog):
    entry = re.split(r"^## ", changelog.read_text(encoding="utf-8"), flags=re.M)[1]
    return re.findall(r"^- .+$", entry, re.M)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", required=True)
    ap.add_argument("--pdf", action="append", required=True)
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--phase", choices=PHASES, default="release")
    a = ap.parse_args()
    record, few_steps, few_parts, counts = PHASES[a.phase]
    home = ROOT / ".claude/skills" / f"{a.phase}-manual"
    skill, overlay = home / "SKILL.md", home / "project-overlay.md"
    read = [skill, overlay] + GUIDES

    doc = next((DOCPROD / d / a.slug for d in ("manuals", "app-notes")
                if (DOCPROD / d / a.slug).is_dir()), None)
    pdfs = [Path(p) for p in a.pdf]
    need = read + pdfs + ([doc / "opus-master/CHANGELOG.md"] if doc else [])
    gone = [str(p) for p in need if not p.is_file()]
    if doc is None or gone:
        print("ERROR: not found: " + (", ".join(gone) or a.slug))
        return 2
    steps, parts = skill_steps(skill, a.phase), overlay_parts(overlay)
    if len(steps) < few_steps or len(parts) < few_parts:
        print(f"ERROR: read only {len(steps)} steps and {len(parts)} overlay parts; "
              "the skill's headings have changed form")
        return 2
    lines = top_entry_lines(doc / "opus-master/CHANGELOG.md")
    totals = {"changelog lines checked": len(lines),
              "pages viewed": sum(map(page_count, pdfs)), "pages confirmed": sum(map(page_count, pdfs))}

    if a.show:
        for p in pdfs:
            print("build:", md5(p))
        for p in read:
            print("read:", p.name, md5(p))
        for label in counts:
            print(f"{label}:  of {totals.get(label, '')}")
        for s in steps:
            print(f"step {s}: ")
        for h in parts:
            print(f'overlay "{h}": ')
        return 0

    bad = []
    rec = doc / record
    text = rec.read_text(encoding="utf-8") if rec.is_file() else ""
    if not text:
        bad.append(f"no record: {rec.relative_to(ROOT)}")
    for p in pdfs:
        if f"build: {md5(p)}" not in text:
            bad.append(f"the record is not for this build of {p.name}")
    for p in read:
        if f"read: {p.name} {md5(p)}" not in text:
            bad.append(f"{p.name}: the current text is not recorded as read")

    for label, may_be_zero in counts.items():
        m = re.search(rf"^{label}: *(\d+) of (\d+)", text, re.M)
        if not m or m[1] != m[2] or (m[1] == "0" and not may_be_zero):
            bad.append(f"{label}: needs two equal counts" + ("" if may_be_zero else " above zero"))
        elif label in totals and int(m[2]) != totals[label]:
            bad.append(f"{label}: there are {totals[label]}, the record says {m[2]}")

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
