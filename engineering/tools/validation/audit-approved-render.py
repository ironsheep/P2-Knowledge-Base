#!/usr/bin/env python3
"""
audit-approved-render.py - the build he returns is the render that preparation approved.

WHY THIS EXISTS
    A fault found on the returned build costs a second build. So every page is judged in
    preparation, on a test render, and that render is approved and kept. At the release this
    compares the returned build with it. Where the two are the same, the judgement already
    made holds. Where they differ, the pages are named and must be looked at.

USAGE
    audit-approved-render.py --slug SLUG --approve       keep the newest test render
    audit-approved-render.py --slug SLUG                 is the approved render still current?
    audit-approved-render.py --slug SLUG --pdf PDF       is this build the approved render?
    audit-approved-render.py --self-test

    --approve refuses a render that was not made from the current files: the text as escaped
    for production, the template and styles, the filters, the images and the settings.
    --pdf is repeated when the request builds more than one document.

    The approved copies are in pdf-forge/interactive-testing/approved/<slug>/, which git
    ignores. Test runs are deleted after 7 days; these are not.

A DIFFERENCE AT THE RELEASE
    It is settled in <document folder>/release-steps.md, after looking:
        differing pages viewed: 3, 17
        tex and log differences: <what they are and why they do no harm>

EXIT STATUS
    0  approved and current, or the build is the approved render
    1  not approved, out of date, or different and not settled
    2  could not run (never treat as clean)
"""
import argparse
import collections
import difflib
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import pymupdf
except ImportError:
    print("ERROR: PyMuPDF is not installed (pip install --user pymupdf)")
    sys.exit(2)

ENG = Path(__file__).resolve().parents[2]
DOCPROD = ENG / "document-production"
STORE = ENG / "pdf-forge/interactive-testing"
APPROVED = STORE / "approved"
PLATFORM = DOCPROD / "platform"
WARNING = re.compile(r"Warning|Overfull|Underfull|Missing character|^!")


def md5(path):
    return hashlib.md5(path.read_bytes()).hexdigest()


def documents(slug):
    request = DOCPROD / "workspace" / slug / "request.json"
    return json.loads(request.read_text(encoding="utf-8"))["documents"]


def stem(document):
    return Path(document["output"]).stem


def inputs(slug):
    """{file in the repository: its copy in the test store}, for everything the render reads."""
    ws, pairs = DOCPROD / "workspace" / slug, {}
    for d in documents(slug):
        text = ws / d["input"]
        pairs[text] = STORE / "test-documents" / d["input"]
        for image in set(re.findall(r"inbox/assets/([\w. -]+?\.\w{3,4})\b", text.read_text(encoding="utf-8"))):
            pairs[ws / "assets" / image] = STORE / "inbox/assets" / image
        for name in d.get("lua_filters", []):
            name = Path(name).name.removesuffix(".lua") + ".lua"
            source = next((p for p in (ws / "filters" / name, PLATFORM / "filters" / name) if p.is_file()),
                          ws / "filters" / name)
            pairs[source] = STORE / "filters" / name
        name = d["template"].removesuffix(".latex") + ".latex"
        pairs[ws / "templates" / name] = STORE / "templates" / name
    for folder in (ws / "templates", PLATFORM / "templates"):
        for style in folder.glob("*.sty"):
            if (STORE / "templates" / style.name).is_file():
                pairs[style] = STORE / "templates" / style.name
    return pairs


def escaped(path):
    """The text as production receives it. Escaped on a copy, so no backup lands in the workspace."""
    with tempfile.TemporaryDirectory() as tmp:
        source, out = Path(tmp, path.name), Path(tmp, "out", path.name)
        out.parent.mkdir()
        shutil.copy(path, source)
        subprocess.run([str(ENG / "tools/conversion/latex-escape-all.sh"), str(source), str(out)],
                       check=True, capture_output=True, cwd=tmp)
        return out.read_bytes()


def newest_run(slug):
    runs = [p for p in (STORE / "test-runs").glob(f"{slug}-*_*") if (p / "summary.json").is_file()]
    return max(runs, key=lambda p: int(p.name.rsplit("_", 1)[1]), default=None)


def stale_inputs(slug, run):
    """Why this run was not made from the current files."""
    started, problems = int(run.name.rsplit("_", 1)[1]) / 1000, []
    texts = {DOCPROD / "workspace" / slug / d["input"] for d in documents(slug)}
    for source, copy in inputs(slug).items():
        if not source.is_file() or not copy.is_file():
            problems.append(f"missing: {source if not source.is_file() else copy}")
        elif (escaped(source) if source in texts else source.read_bytes()) != copy.read_bytes():
            problems.append(f"the test store has another version of {source.name}")
        elif copy.stat().st_mtime > started:
            problems.append(f"{source.name} was staged after this render started")
    spec = importlib.util.spec_from_file_location("make_request", ENG / "tools/make-forge-test-request.py")
    maker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(maker)
    used = json.loads((run / "request.json").read_text(encoding="utf-8")).get("tests")
    if used != maker.build(slug, "x")["tests"]:
        problems.append("the render's settings are not those of request.json")
    return problems


def approve(slug):
    run = newest_run(slug)
    if run is None:
        print(f"NOT APPROVED  no test render of {slug}")
        return 1
    problems = stale_inputs(slug, run)
    for d in documents(slug):
        if not (run / stem(d) / "output.pdf").is_file():
            problems.append(f"no PDF for {stem(d)}")
    if problems:
        print("\n".join("  " + p for p in problems))
        print(f"NOT APPROVED  {run.name}")
        return 1
    home = APPROVED / slug
    home.mkdir(parents=True, exist_ok=True)
    for d in documents(slug):
        for kept in (".pdf", ".tex", ".compile.log"):
            shutil.copy(run / stem(d) / f"output{kept}", home / f"{stem(d)}{kept}")
            print(f"  {md5(home / (stem(d) + kept))}  {home / (stem(d) + kept)}")
    record = {"run": run.name, "settings": documents(slug),
              "inputs": {str(p.relative_to(ENG)): md5(p) for p in inputs(slug)}}
    (home / "approved.json").write_text(json.dumps(record, indent=1), encoding="utf-8")
    print(f"APPROVED  {run.name}")
    return 0


def current(slug):
    home = APPROVED / slug
    if not (home / "approved.json").is_file():
        print(f"NOT APPROVED  no approved render of {slug}")
        return 1
    record = json.loads((home / "approved.json").read_text(encoding="utf-8"))
    now = {str(p.relative_to(ENG)): md5(p) if p.is_file() else None for p in inputs(slug)}
    changed = [p for p in sorted(set(now) | set(record["inputs"])) if now.get(p) != record["inputs"].get(p)]
    if record["settings"] != documents(slug):
        changed.append("request.json settings")
    for p in changed:
        print(f"  changed since the approved render: {p}")
    print(f"{'OUT OF DATE' if changed else 'CURRENT'}  {record['run']}, {len(now)} files")
    return 1 if changed else 0


def differing_pages(a, b):
    """Page numbers whose picture or text is not the same; a page only one of them has counts."""
    out = [n + 1 for n in range(min(len(a), len(b)))
           if a[n].get_text() != b[n].get_text() or a[n].get_pixmap(dpi=100).samples != b[n].get_pixmap(dpi=100).samples]
    return out + list(range(min(len(a), len(b)) + 1, max(len(a), len(b)) + 1))


def warnings_of(text):
    last = text[max(text.rfind("This is XeTeX"), 0):]
    return collections.Counter(re.sub(r"(at|on input) lines? [\d-]+.*", "", line)
                               for line in last.splitlines() if WARNING.search(line))


def compare(slug, pdfs):
    home, status = APPROVED / slug, 0
    doc = next((DOCPROD / d / slug for d in ("manuals", "app-notes") if (DOCPROD / d / slug).is_dir()), None)
    record = doc / "release-steps.md"
    notes = record.read_text(encoding="utf-8") if record.is_file() else ""
    prepared = doc / "prepare-steps.md"
    prepared = prepared.read_text(encoding="utf-8") if prepared.is_file() else ""
    for pdf in pdfs:
        kept = home / pdf.name
        if not kept.is_file():
            print(f"NO APPROVED RENDER of {pdf.name}: every page of this build must be judged in full")
            status = 1
            continue
        if f"build: {md5(kept)}" not in prepared:
            print(f"  prepare-steps.md is not for the approved render of {pdf.name}")
            status = 1
        a, b = pymupdf.open(kept), pymupdf.open(pdf)
        pages = differing_pages(a, b)
        back = DOCPROD / "outbound" / slug
        tex = [p.read_text(encoding="utf-8", errors="replace").splitlines()
               for p in (kept.with_suffix(".tex"), back / f"{pdf.stem}.tex")]
        lines = [x for x in difflib.unified_diff(*tex, lineterm="", n=0) if not x.startswith(("---", "+++", "@@"))]
        logs = [warnings_of(p.read_text(encoding="utf-8", errors="replace"))
                for p in (home / f"{pdf.stem}.compile.log", back / f"{pdf.stem}.compile.log")]
        logged = [f"- {w}" for w in logs[0] - logs[1]] + [f"+ {w}" for w in logs[1] - logs[0]]
        print(f"{pdf.name}: {len(b)} pages, approved {len(a)}; pages that differ: {pages or 'none'}; "
              f".tex lines that differ: {len(lines)}; log warnings that differ: {len(logged)}")
        for x in lines + logged:
            print("    " + x[:160])
        viewed = re.search(r"^differing pages viewed: *(.*)$", notes, re.M)
        if len(a) != len(b):
            status = 1
            print("  the page counts differ: this is another build, and every page must be judged in full")
        elif pages and (not viewed or [int(n) for n in re.findall(r"\d+", viewed[1])] != pages):
            status = 1
            print("  look at these pages, then list them in release-steps.md")
        reason = re.search(r"^tex and log differences: *(.*)$", notes, re.M)
        if (lines or logged) and (not reason or len(reason[1].split()) < 4):
            status = 1
            print("  explain the .tex and log differences in release-steps.md")
    print("DIFFERENT, not settled" if status else "SAME as the approved render, or every difference settled")
    return status


def self_test():
    def build(words):
        doc = pymupdf.open()
        for w in words:
            doc.new_page().insert_text((72, 72), w)
        return doc
    base = build(["one", "two", "three"])
    moved = build(["one", "two", "three"])
    moved[1].draw_line((72, 300), (200, 300))
    head = "This is XeTeX\n"
    checks = {
        "the same build": differing_pages(base, build(["one", "two", "three"])) == [],
        "a changed word": differing_pages(base, build(["one", "too", "three"])) == [2],
        "a changed drawing": differing_pages(base, moved) == [2],
        "a missing page": differing_pages(base, build(["one", "two"])) == [3],
        "line numbers in a warning do not count": warnings_of(head + "Overfull \\hbox (3pt) at lines 1--2")
        == warnings_of(head + "Overfull \\hbox (3pt) at lines 5--6"),
        "a new warning counts": warnings_of(head + "Overfull \\hbox (3pt)") != warnings_of(head),
    }
    for name, ok in checks.items():
        print(f"{'ok  ' if ok else 'FAIL'} {name}")
    return 0 if all(checks.values()) else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--slug")
    ap.add_argument("--approve", action="store_true")
    ap.add_argument("--pdf", action="append", type=Path)
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not args.slug:
        ap.error("--slug is required")
    try:
        if args.approve:
            return approve(args.slug)
        return compare(args.slug, args.pdf) if args.pdf else current(args.slug)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, pymupdf.FileDataError) as error:
        print(f"ERROR: {type(error).__name__}: {error}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
