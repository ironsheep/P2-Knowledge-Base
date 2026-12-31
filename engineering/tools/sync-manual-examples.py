#!/usr/bin/env python3
"""
sync-manual-examples.py — generate example-file headers, and keep the file body
byte-identical to the manual's printed code block.

WHY THIS EXISTS
---------------
`central:spin2-authoring-guide` requires every .spin2 to carry a file header
(§4.2) and a licence footer (§4.2.1). A manual's example corpus could not
satisfy that, because each file must also be byte-identical to the listing
printed in the manual, and ~20 lines of boilerplate cannot appear in a teaching
code block. The two gates were individually satisfiable and jointly impossible,
so the whole fleet quietly ran without headers (93 files, 13 documents).

The resolution is to stop hand-maintaining the thing that conflicts. The FILE is
the source of truth; its header is GENERATED from what the repo already knows,
and the manual's block holds the BODY only. Identity is then asserted between
the block and the file's body, which is the promise readers were always given:
the code you read is the code that builds.

Deriving the header is also what makes `Appears in.` maintainable. It is read
back out of the heading that encloses the matched block, so renumbering a
manual's chapters costs nothing -- the next sync absorbs it. A hand-typed
location would have been stale the moment chapters moved, which is exactly what
happened to this manual on 2026-08-18.

PAIRING
-------
Same convention as verify-example-corpus-identity.py: a file is paired to its
block by the fence caption, ```{.spin2 caption="<name>.spin2"}.

WHOLE-PROGRAM ARCHIVE MODE
--------------------------
Some manuals ship programs they never print whole. P2 Errata prints only
excerpts of its test programs, yet every program that ran is in its
examples-library, named in the chapters by filename. Such a file has no
captioned block, so the pairing above cannot hold it, and before this mode it
could only be reported as unpaired.

A file that no captioned block claims, but whose exact filename appears in the
text of a chapter-level section (`# Chapter N:`, `# Appendix X:` or
`# Erratum EN:`), is an ARCHIVE file. For it the tool:
  - checks that it is named by at least one such section (a file named
    nowhere is still a failure: nothing tells the reader it exists);
  - derives `Appears in.` from the headings of every section that names it,
    chapters first, appendices last, in manual order;
  - checks the header and licence footer are in sync, and Purpose is present
    and ASCII, exactly as for a paired file;
  - does NOT compare the body with any block, because there is none. The
    body is the file's own; the header says it is the whole program and that
    the manual quotes only excerpts of it.
A captioned block always wins: a file that has one is paired, never archived.

ADOPTION IS PER-DOCUMENT
------------------------
A document is "adopted" once its files carry generated headers. Un-adopted
documents are left exactly as they are -- this tool never rewrites a file that
has no generated header unless --adopt is passed. That is what lets the fleet
move one release at a time instead of churning 12 published corpora at once.

USAGE
    sync-manual-examples.py --doc DIR [--check] [--adopt]

    --doc DIR   Document dir containing opus-master/ and examples-library/.
    --check     Verify only; write nothing. Exit 1 if anything is out of sync.
                This is the release/prepare gate.
    --adopt     Add generated headers to a document that has none yet.
                Requires each file to already carry a Purpose line (see below).

PURPOSE IS THE ONE HUMAN FIELD
    Everything else is derived. On adoption, provide it either as an existing
    "Purpose...." line in a file's header, or via examples-library/PURPOSES.md
    as "<filename>: <one-line purpose>". The tool refuses to invent one.
    When PURPOSES.md has an entry for a file, that entry WINS over the header's
    Purpose line, so editing PURPOSES.md takes effect on the next sync and
    --check reports a header that disagrees with it. (Until 2026-10-01 the
    header won, so a PURPOSES.md edit was silently ignored and a corrupted
    header Purpose in the XBYTE guide went unreported.)

Exit: 0 clean / 1 out of sync or missing input / 2 usage error.
"""

import argparse
import datetime
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

# A chapter-level heading. `Erratum` joined `Chapter` and `Appendix` on
# 2026-09-26: P2 Errata's chapters read "# Erratum E1: <title>", and without it
# every archive file's `Appears in.` would have come out empty.
CHAPTER_RE = re.compile(r"^# (Chapter|Appendix|Erratum) ")
# An example filename as prose names it: not preceded by a filename character,
# so `e3-fix-keeper-cog-test.spin2` is not also found inside a longer name.
SPIN2_NAME_RE = re.compile(r"(?<![\w.\-])([\w.\-]+\.spin2)\b")

MARK_BEGIN = "'' ==========================================================================="
# Adoption is detected by this exact sentence, never by the banner rule: other
# hand-written headers in the fleet open with their own '' ==== banner (e.g.
# P2AN006's isp_stack_check.spin2, a shipped utility object, not an example),
# and a prefix match on the banner pulls un-adopted documents into checks they
# should not face.
ADOPT_SENTINEL = "This file is an EXAMPLE from the manual above."
# The words that follow ADOPT_SENTINEL in an ARCHIVE header, and nowhere else.
# verify-example-corpus-identity.py detects archive files by the same words
# (its ARCHIVE_SENTINEL); change one and change the other, or that gate files
# every archive program as an orphan and goes RED.
ARCHIVE_SENTINEL = "It is the whole"
AUTHORS = "Iron Sheep Productions, LLC"
EMAIL = "stephen@ironsheep.biz"

# The repo is dual-licensed: MIT for code, CC BY-SA 4.0 for the documents.
# An example is CODE. It must not claim the manual's terms.
LICENSE_FOOTER = """{{
 ---------------------------------------------------------------------------
  MIT License -- Copyright (c) @YEAR@ Iron Sheep Productions, LLC

  Permission is hereby granted, free of charge, to any person obtaining a
  copy of this software and associated documentation files (the "Software"),
  to deal in the Software without restriction, including without limitation
  the rights to use, copy, modify, merge, publish, distribute, sublicense,
  and/or sell copies of the Software, and to permit persons to whom the
  Software is furnished to do so, subject to the following conditions:

  The above copyright notice and this permission notice shall be included in
  all copies or substantial portions of the Software.

  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
  IMPLIED. See the repository LICENSE file for the full text.
 ---------------------------------------------------------------------------
}}"""


# Derived fields come from Markdown, which legitimately uses typographic
# punctuation; the header they land in is .spin2 source, where guide §1.1
# forbids every codepoint above 127. Transliterate what has an ASCII meaning
# and refuse the rest -- a derived field cannot be policed by hand.
ASCII_MAP = {
    "\u2014": " - ", "\u2013": "-", "\u2018": "'", "\u2019": "'",
    "\u201c": '"', "\u201d": '"', "\u2026": "...", "\u00a0": " ",
    "\u00b7": "-", "\u2192": "->", "\u2264": "<=", "\u2265": ">=",
    "\u00d7": "x", "\u00a7": "sec ", "\u2212": "-",
}


def asciify(text):
    for k, v in ASCII_MAP.items():
        text = text.replace(k, v)
    return re.sub(r"\s{2,}", " ", text).strip()


class GitUnavailable(RuntimeError):
    """git could not be RUN. Distinct from git running and having no answer."""


def git(*args, default=""):
    """Run a git query. A git that CANNOT RUN is a hard error, not a default.

    WHY THIS IS NOT A try/except-return-default (learned the expensive way,
    2026-08-22). Every header field below `Purpose` is DERIVED from git --
    Started, Updated, the licence year. The previous form swallowed every
    exception and substituted the default, which conflated two situations that
    must never be conflated:

      git ran, and has no answer   -> legitimate. A never-committed file has no
                                      first-commit date. `default` is correct.
      git could not run at all     -> the environment is broken. `default` is a
                                      LIE, and it gets written into the file.

    The second case is real, not theoretical. It was first met as an
    intermittent "dubious ownership" refusal in this devcontainer -- THAT
    particular cause is gone (the image now carries a system-scope
    `safe.directory=/workspaces/*`, .devcontainer/Dockerfile) -- and the
    observed consequence was that `--check` reported the ONE adopted document
    RED six times, then GREEN twelve times, with nothing on disk changing,
    reproduced deterministically by stubbing git to exit 128. The verdict of a
    release gate depended on whether git happened to work that second. Closing
    one cause does not retire the rule: any git that cannot run tells the same
    lie, so the raise stays.

    The unshipped half is worse. Under `--adopt` the same substitution would
    have written `Started.... unknown` / `Updated.... unknown` into the header
    of every file it touched -- 88 files across 11 documents were queued for
    exactly that sweep -- and the next run, with git working, would have called
    them all out of sync.

    So: raise. A caller that genuinely wants a fallback can catch it.
    """
    try:
        out = subprocess.run(["git", "-C", str(REPO), *args],
                             capture_output=True, text=True)
    except OSError as e:                      # git missing / not executable
        raise GitUnavailable(f"cannot execute git: {e}") from e
    if out.returncode != 0:
        raise GitUnavailable(
            f"git {' '.join(args)} exited {out.returncode}: "
            f"{(out.stderr or '').strip()}")
    # Ran fine and simply had nothing to say -- THAT is what `default` is for.
    return out.stdout.strip() or default


def heading_text(ln: str, level: int) -> str:
    """A '#'*level heading's title, with its {#anchor} stripped."""
    return re.sub(r"\s*\{#[^}]*\}\s*$", "", ln[level + 1:]).strip()


def not_examples(lib: Path) -> set:
    """Files declared under '## Not examples' in examples-library/PURPOSES.md.

    A corpus may ship a file that is not an example: P2AN006's isp_stack_check is
    a utility object shipped verbatim with its own header. Such a file gets no
    generated header and is not required to have a printed block. Keep in step
    with verify-example-corpus-identity.py's not_examples().
    """
    pf = lib / "PURPOSES.md"
    names, inside = set(), False
    if pf.is_file():
        for ln in pf.read_text(encoding="utf-8").split("\n"):
            if ln.startswith("#"):
                inside = ln.strip().lower() == "## not examples"
                continue
            m = re.match(r"^\s*[-*]\s*`?([\w.\-]+\.spin2)`?", ln) if inside else None
            if m:
                names.add(m.group(1))
    return names


def blocks_with_context(md: Path):
    """Yield (caption, body_text, enclosing_heading) per captioned fence.

    The enclosing heading is the nearest preceding '## N.M Title' (falling back
    to '# Chapter N: Title'), with its {#anchor} stripped. This is what makes
    the header's 'Appears in.' line free to maintain.
    """
    lines = md.read_text(encoding="utf-8").split("\n")
    heading = ""
    chapter = ""
    i, n = 0, len(lines)
    while i < n:
        ln = lines[i]
        if CHAPTER_RE.match(ln):
            chapter = heading_text(ln, 1)
            heading = ""
        elif ln.startswith("## "):
            heading = heading_text(ln, 2)
        s = ln.strip()
        if s.startswith("```") and 'caption="' in s and ".spin2" in s:
            a = s.index('caption="') + len('caption="')
            cap = s[a:s.index('"', a)]
            body, j = [], i + 1
            while j < n and lines[j].strip() != "```":
                body.append(lines[j]); j += 1
            # Join only the parts that exist. `chapter + " -- " + heading` wrote a
            # LEADING separator for any document with no `# Chapter N` headings at
            # all -- every app note -- so the shipped header read
            # "Appears in.  -- The Base Build" (found 2026-09-10, on the first
            # app-note adoption).
            where = " -- ".join(p for p in (chapter, heading) if p)
            yield cap, "\n".join(body) + "\n", where
            i = j + 1
        else:
            i += 1


def chapters_naming(opus: Path):
    """{filename: [chapter heading, ...]} for every .spin2 named in a chapter.

    The archive mode's `Appears in.` source. A name counts only inside a
    chapter-level section (CHAPTER_RE); any other `# ` heading (front matter,
    copyright) ends the current chapter, so a name there is not attributed to
    the chapter before it. Headings keep manual order, appendices after the
    chapters: the files sort appendix-first by name, and a reader looks for a
    program in its chapter before the appendix that lists them all.
    """
    found = {}
    order = []
    for md in sorted(opus.rglob("*.md")):
        chapter = ""
        for ln in md.read_text(encoding="utf-8").split("\n"):
            if CHAPTER_RE.match(ln):
                chapter = heading_text(ln, 1)
                if chapter not in order:
                    order.append(chapter)
                continue
            if ln.startswith("# "):
                chapter = ""
                continue
            if not chapter:
                continue
            for name in SPIN2_NAME_RE.findall(ln):
                names = found.setdefault(name, [])
                if chapter not in names:
                    names.append(chapter)
    rank = {c: (c.startswith("Appendix"), i) for i, c in enumerate(order)}
    return {n: sorted(cs, key=rank.get) for n, cs in found.items()}


def body_updated_month(basename, body):
    """Month of the newest change to this example's BODY (F-420).

    `body` is the file's body as it stands in the working tree. When it differs
    from the last committed one the change is this month's: a release writes the
    headers before it commits, so history alone names the month of the change
    before, and the check then fails as soon as the release is committed.

    Walks the file's history newest-first, strips each revision's generated
    header + licence footer, and returns the first revision whose body differs
    from its predecessor's. A header-only commit -- a re-sync -- is therefore
    invisible here, which is what lets the gate reach a fixpoint.

    Matched on basename for the same reason the rest of this tool is: a `git mv`
    changes the path but never the name, and --follow cannot trace a rename that
    is not committed yet.

    Returns "" when git has no answer (a never-committed file) -- a legitimate
    empty, distinct from git being unable to RUN, which `git()` still raises on.
    """
    log = git("log", "--format=%H %ad", "--date=format:%b %Y",
              "--", f"*/{basename}", default="")
    if not log:
        return ""
    revs = [ln.split(" ", 1) for ln in log.split("\n") if ln.strip()]

    def body_at(sha):
        path = ""
        for ln in git("ls-tree", "-r", "--name-only", sha, default="").split("\n"):
            if ln.rsplit("/", 1)[-1] == basename:
                path = ln
                break
        if not path:
            return None
        blob = git("show", f"{sha}:{path}", default=None)
        return None if blob is None else split_file(blob)[1]

    if body_at(revs[0][0]) != body:
        return datetime.date.today().strftime("%b %Y")
    newer = None
    for sha, when in revs:
        cur = body_at(sha)
        if newer is not None and cur != newer:
            # `newer` is the revision AFTER this one, and it differs -> that is
            # where the body last changed.
            return prev_when
        prev_when, newer = when, cur
    # Fell through: the body never changed after its introduction, so the
    # introducing commit is the answer.
    return revs[-1][1] if revs else ""


def split_file(text):
    """Return (header_or_None, body, footer_or_None) for an example file."""
    header = None
    if ADOPT_SENTINEL in text and text.startswith(MARK_BEGIN):
        end = text.find(MARK_BEGIN, len(MARK_BEGIN))
        if end != -1:
            cut = text.index("\n", end + len(MARK_BEGIN)) + 1
            header, text = text[:cut], text[cut:]
            text = text.lstrip("\n")
    footer = None
    m = re.search(r"\n\{\{\n(?:.|\n)*?\n\}\}\s*$", text)
    if m:
        footer, text = text[m.start():].strip("\n"), text[:m.start()]
    return header, text.rstrip("\n") + "\n", footer


def existing_purpose(header):
    if not header:
        return None
    got = []
    for ln in header.split("\n"):
        m = re.match(r"''\s+Purpose\.+\s*(.*)$", ln)
        if m:
            got.append(m.group(1).strip()); continue
        if got and re.match(r"''\s{15,}\S", ln) and "...." not in ln:
            got.append(ln.strip("' ").strip())
        elif got:
            break
    return " ".join(x for x in got if x) or None


def wrap(label, text, width=74):
    text = asciify(text)
    """'   Label..... text' with continuation lines aligned under the text."""
    lead = f"''   {label}"
    pad = " " * len(lead[2:])
    words, out, cur = text.split(), [], lead + " "
    for w in words:
        if len(cur) + len(w) > width and cur.strip() != lead.strip():
            out.append(cur.rstrip()); cur = "''" + pad + " " + w + " "
        else:
            cur += w + " "
    out.append(cur.rstrip())
    return "\n".join(out)


def build_header(fname, purpose, doc_title, version, where, started, updated,
                 archive=False):
    L = [MARK_BEGIN, "''"]
    L.append(wrap("File....... ", fname))
    L.append(wrap("Purpose.... ", purpose))
    L.append(wrap("Manual..... ", doc_title))
    if version:
        L.append(wrap("Version.... ", version))
    if where:
        L.append(wrap("Appears in. ", where))
    L.append(wrap("Authors.... ", AUTHORS))
    L.append(wrap("E-mail..... ", EMAIL))
    L.append(wrap("Started.... ", started))
    L.append(wrap("Updated.... ", updated))
    # Reader-facing only. The header is shipped in the src ZIP, so it carries
    # what serves the person who opens the file and nothing that serves us --
    # no generated-by banner, no do-not-edit warning. Drift is caught by
    # `sync-manual-examples.py --check` in the release gate, which is a stronger
    # guarantee than a comment asking politely.
    if archive:
        # An archive file is no printed listing, so the byte-identity promise
        # below would be false. It keeps ADOPT_SENTINEL verbatim: that sentence
        # is how split_file() and the adoption check find a generated header.
        L += ["''",
              f"''   {ADOPT_SENTINEL} {ARCHIVE_SENTINEL}",
              "''   program the chapters listed above name; where the manual",
              "''   quotes it, it quotes excerpts.",
              "''", MARK_BEGIN, ""]
    else:
        L += ["''",
              f"''   {ADOPT_SENTINEL} Everything below",
              "''   this header is byte-identical to the listing printed there --",
              "''   what you read in the manual is what builds here.",
              "''", MARK_BEGIN, ""]
    return "\n".join(L)


def doc_meta(doc: Path):
    """(title, version) for the document. CHANGELOG.md lives under opus-master/
    in this fleet, with the doc root as a fallback."""
    title, version = doc.name, ""
    for ch in (doc / "opus-master" / "CHANGELOG.md", doc / "CHANGELOG.md"):
        if not ch.is_file():
            continue
        txt = ch.read_text(encoding="utf-8")
        # The H1 is authored per manual and comes in three shapes across this
        # fleet, so match all of them rather than the one this was written
        # against. Measured 2026-08-22:
        #   "P2 XBYTE Programming Guide - Changelog"          title first
        #   "P2 Debug Window Manual: Change Log"              colon, TWO words
        #   "Changelog: Getting Started with the Propeller 2" title LAST
        # Only the first matched before, so Getting Started, Debug Window and
        # IOSP silently fell back to the SLUG -- and the slug is what would have
        # been written into 49 shipped example headers a reader opens.
        CL = r"[Cc]hange\s*[Ll]og"
        # A FOURTH shape, found 2026-09-10 when the app notes adopted: every one
        # of the seven reads "# P2AN00N Changelog: <Title>" -- a slug BEFORE the
        # keyword and the title after it. Neither pattern matched, so all seven
        # fell back to the slug and wrote "Manual..... P2AN001" into a header a
        # reader opens. Same failure as the one this loop was widened for; the
        # optional prefix closes it. It cannot swallow shape B ("<Title> -
        # Changelog"), which has no separator+text AFTER the keyword.
        for pat in (rf"^#\s+(?:.*?\s)?{CL}\s*[:\-\u2013\u2014]\s*(.+?)\s*$",  # [slug ]Changelog: Title
                    rf"^#\s+(.+?)[\s:\-\u2013\u2014]*{CL}\s*$"):      # Title - Changelog
            m = re.search(pat, txt, re.M)
            if m and m.group(1).strip(" -:"):
                title = m.group(1).strip(" -:")
                break
        v = re.search(r"^##\s*\[?v?(\d+\.\d+\.\d+)\]?\s*(?:\(([^)]*)\))?", txt, re.M)
        if v:
            version = "v" + v.group(1)
            if v.group(2):
                version += " (%s)" % v.group(2).strip()
        break
    return title, version


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("USAGE")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--doc", required=True)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--adopt", action="store_true")
    a = ap.parse_args()

    doc = Path(a.doc).resolve()
    opus, lib = doc / "opus-master", doc / "examples-library"
    if not opus.is_dir():
        print(f"ERROR: no opus-master/ under {doc}", file=sys.stderr); return 2
    if not lib.is_dir():
        print(f"GREEN: {doc.name} has no examples-library/ — nothing to sync."); return 0

    blocks = {}
    for md in sorted(opus.rglob("*.md")):
        for cap, body, where in blocks_with_context(md):
            blocks[cap] = (body, where)
    named = chapters_naming(opus)

    purposes = {}
    pf = lib / "PURPOSES.md"
    if pf.is_file():
        for ln in pf.read_text(encoding="utf-8").split("\n"):
            m = re.match(r"^\s*[-*]?\s*`?([\w.\-]+\.spin2)`?\s*[:—-]\s*(.+?)\s*$", ln)
            if m:
                purposes[m.group(1)] = m.group(2)

    title, version = doc_meta(doc)
    utilities = not_examples(lib)
    for name in sorted(utilities):
        print(f"  SKIP  {name}: declared not an example (PURPOSES.md); header untouched")
    files = sorted(f for f in lib.glob("*.spin2") if f.name not in utilities)
    if not files:
        print(f"GREEN: {doc.name} has no example files."); return 0

    adopted = any(ADOPT_SENTINEL in f.read_text(encoding="utf-8") for f in files)
    if not adopted and not a.adopt:
        print(f"INFO: {doc.name} has not adopted generated headers "
              f"({len(files)} files) — whole-file identity still gated by "
              f"verify-example-corpus-identity.py. Pass --adopt to adopt.")
        return 0

    problems, wrote, archived = [], 0, 0
    for f in files:
        raw = f.read_text(encoding="utf-8")
        header, body, footer = split_file(raw)
        archive = f.name not in blocks
        if archive:
            # Whole-program archive mode (see the module docstring): the file
            # is its own body, and the chapters that name it are its location.
            if f.name not in named:
                problems.append(f"{f.name}: no captioned block in opus-master, "
                                f"and no chapter names it"); continue
            blk_body, where = body, "; ".join(named[f.name])
            archived += 1
        else:
            blk_body, where = blocks[f.name]

        if body != blk_body:
            problems.append(f"{f.name}: BODY differs from its printed code block")

        purpose = purposes.get(f.name) or existing_purpose(header)
        if purpose and not purpose.isascii():
            bad = sorted({c for c in purpose if not c.isascii()})
            problems.append(f"{f.name}: Purpose contains non-ASCII {bad} — the "
                            f"header is .spin2 source and guide §1.1 is absolute")
            continue
        if not purpose:
            problems.append(f"{f.name}: no Purpose — add a Purpose line or a "
                            f"PURPOSES.md entry (the tool will not invent one)")
            continue

        # Match on basename: a `git mv` changes the path but never the name, and
        # --follow cannot trace a rename that is not committed yet.
        hist = git("log", "--diff-filter=A", "--format=%ad", "--date=format:%b %Y",
                   "--", f"*/{f.name}", default="")
        # A file git has never seen was started now. The fallback used to be the
        # literal "Aug 2026" -- right for the corpus it was written for, and a
        # false date for every file created later (found 2026-09-26, when the
        # P2 Errata archive's nine new files would all have claimed August).
        started = (hist.split("\n")[-1] if hist
                   else datetime.date.today().strftime("%b %Y"))
        # F-420 FIXED 2026-09-11. `Updated` is the last commit that changed the
        # file's BODY -- not the last commit that touched the file.
        #
        # It used to be `git log -1 -- */<name>`, which counts a header-only
        # re-sync as an update. That gate could not reach a fixpoint: satisfying
        # it (sync, then commit) re-broke it, because the fixing commit is one it
        # reads. Month granularity was the mitigation and its premise was false --
        # the field moves whenever a re-sync crosses a month boundary, which is
        # exactly what a release does, since a release is when the version bumps.
        # A blocking gate that goes red immediately after being satisfied teaches
        # an operator to skip it.
        #
        # Reading the body also makes the ALREADY-PUBLISHED headers right rather
        # than forcing a re-release: P2AN001/002 shipped Jun/Jul/Aug dates, which
        # is when their code was actually last written, and the old rule wanted
        # to rewrite them to September purely because the header was added then.
        updated = body_updated_month(f.name, blk_body) or started
        new = build_header(f.name, purpose, title, version, where,
                           started or "unknown", updated or "unknown",
                           archive=archive)
        if not new.isascii():
            bad = sorted({c for c in new if not c.isascii()})
            problems.append(f"{f.name}: generated header holds non-ASCII {bad} "
                            f"— extend ASCII_MAP"); continue
        year = git("log", "-1", "--format=%ad", "--date=format:%Y", default="2026")
        out = new + "\n" + blk_body.rstrip("\n") + "\n\n" + LICENSE_FOOTER.replace("@YEAR@", year) + "\n"
        if out != raw:
            if a.check:
                problems.append(f"{f.name}: header/footer out of sync")
            else:
                f.write_text(out, encoding="utf-8"); wrote += 1

    for p in problems:
        print(f"  FAIL  {p}")
    if problems:
        print(f"RED: {doc.name} — {len(problems)} problem(s)."); return 1
    verb = "verified" if a.check else f"synced ({wrote} rewritten)"
    # Say how many were held by the archive mode, so a file that lost its
    # caption and slid into it is visible in the summary. Silent when zero,
    # which keeps every block-paired document's output exactly as before.
    kind = f" ({archived} whole-program archive)" if archived else ""
    print(f"GREEN: {doc.name} — {len(files)} example(s){kind} {verb}.")
    return 0


if __name__ == "__main__":
    # A broken git must stop the run with an explanation, never degrade into a
    # verdict. Exit 2 = "could not determine", distinct from 1 = "out of sync".
    try:
        sys.exit(main())
    except GitUnavailable as e:
        print(f"ERROR: {e}")
        print("  Every derived header field (Started / Updated / licence year) "
              "comes from git,")
        print("  so this tool cannot report a verdict while git is failing -- "
              "and MUST NOT")
        print("  write a header built from placeholder values. Fix git, re-run.")
        sys.exit(2)
