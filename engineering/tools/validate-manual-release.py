#!/usr/bin/env python3
"""Run every manual-head gate for one document, and BLOCK on failure.

WHY THIS EXISTS
---------------
The YAML head has had a runner since it needed one: `validate-dod-release.py`
executes its gates, so they run whether or not anyone remembers them. The manual
head had nothing. Its fifteen-odd gates were invoked only by prose inside
`prepare-manual` and `release-manual` -- real instructions, but ones a reader has
to notice, in skills thousands of lines long.

Measured 2026-09-10 with `audit-gate-arming.py`: of 31 gate scripts in this
repo, **4** were executed by a runner. Ten were invoked by nothing at all,
including two whose own docstrings record the incident that caused them:

  audit-license-block.py       "License drift reached 17 documents and shipped
                                publicly for two months because nothing checked
                                it. Every other class of render defect we have
                                been bitten by has a gate; this is that gate."
                                -- and nothing ran that gate either.
  audit-review-scaffolding.py  guards against publishing a private question to a
                                named third-party developer. Unwired.
  audit-inline-run-width.py    referenced by NO file in the repository, yet run
                                by hand during the v1.18.0 sweep. A gate living
                                on tribal memory.

This runner is the manual head's answer. Gates are declared in GATES below, so
adding one is a row rather than a paragraph, and `audit-gate-arming.py` -- run
here as the last gate -- turns red if a gate script exists that no manifest
mentions. That is the part that keeps this honest: without it, the next gate
gets built and forgotten exactly like the ten before it.

WHAT A SKIP MEANS (read this before trusting a green)
-----------------------------------------------------
A gate that cannot run is reported SKIP and **never counts as a pass**. A missing
dependency, an absent artifact, or a document with no example corpus disarms that
check -- and a disarmed check that reads green is worse than no check, because it
buys confidence it did not earn. The verdict line always states how many gates
actually ran. In the release phase there are no skips: a gate that cannot run FAILS.

USAGE
    validate-manual-release.py --slug <slug> --phase prepare
    validate-manual-release.py --slug <slug> --phase release --pdf <path>
    validate-manual-release.py --list

Exit 0 = every applicable gate passed. Exit 1 = at least one BLOCKING failure.
Exit 2 = usage/IO error.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

VALIDATION = "engineering/tools/validation"


def repo_root() -> Path:
    here = Path(__file__).resolve()
    for p in here.parents:
        if (p / ".git").exists() and (p / "engineering").is_dir():
            return p
    sys.exit("ERROR: could not locate the repository root.")


ROOT = repo_root()
DOCPROD = ROOT / "engineering/document-production"


def doc_dirs(slug: str):
    """A document lives under manuals/ or app-notes/. Resolve which."""
    for parent in ("manuals", "app-notes"):
        d = DOCPROD / parent / slug
        if d.is_dir():
            return d, DOCPROD / "workspace" / slug
    sys.exit(f"ERROR: no manuals/{slug} or app-notes/{slug} under {DOCPROD}")


def source_mds(doc: Path):
    """The authored markdown a source-side gate reads.

    CHANGELOG and README are excluded: they are authored, but they are not
    rendered into the PDF, so a finding in them is noise at this gate.
    """
    return sorted(
        str(p) for p in (doc / "opus-master").rglob("*.md")
        if p.name not in ("CHANGELOG.md", "README.md")
        and "archived" not in p.parts and "archive" not in p.parts
        and "audit" not in p.parts and ".backup." not in p.name
    )


def workspace_docs(ws: Path):
    """Every document the Forge request builds: (input .md path or None, output stem).

    EVERY document, not documents[0]. P2 Errata v0.3.0 builds a second PDF (the
    errata sheet) from the same request; reading only the first entry would have
    shipped the second through no workspace-level gate at all (RESHAPE-SPEC §7).
    The input path is None while that markdown is not assembled yet.
    """
    req = ws / "request.json"
    if not req.is_file():
        return []
    try:
        entries = json.loads(req.read_text())["documents"]
    except (KeyError, json.JSONDecodeError):
        return []
    docs = []
    for e in entries:
        inp, out = e.get("input"), e.get("output")
        if not inp:
            continue
        p = ws / inp
        stem = Path(out).stem if out else Path(inp).stem
        docs.append((str(p) if p.is_file() else None, stem))
    return docs


def spin2_blocking_rules(doc: Path):
    """The style-guide rules a manual arms as BLOCKING for its own example corpus.

    Read from MANUAL-DESCRIPTOR.md `spin2_blocking_rules:` (comma list of section
    numbers). Arming is per manual on purpose: a rule is armed only where it has
    been measured at 0 sites, so the fleet's un-conformed corpora are not turned
    RED by a rule nobody has worked through yet (the §2.1 lesson, «#217»/«#360»).
    """
    desc = doc / "MANUAL-DESCRIPTOR.md"
    if not desc.is_file():
        return None
    for ln in desc.read_text(encoding="utf-8").split("\n"):
        if ln.startswith("spin2_blocking_rules:"):
            val = ln.split(":", 1)[1].split("#", 1)[0]
            rules = [r.strip() for r in val.split(",") if r.strip()]
            return ",".join(rules) or None
    return None


def has_corpus(doc: Path):
    d = doc / "examples-library"
    return d.is_dir() and any(d.glob("*.spin2"))


def app_note_corpus_gap(doc: Path) -> bool:
    """True for an app note whose printed fences carry no caption= yet.

    Measured 2026-08-22: 31 of the 32 app-note example files are already
    byte-identical to a printed fence, but none of the fences is captioned, so
    the identity checker pairs nothing and reports every file an orphan. Making
    that a blocker would put a permanent RED in front of every app-note release
    -- and a gate that is always red is a gate everyone learns to skip. It stays
    VISIBLE and non-blocking until the captions are added.
    """
    if doc.parent.name != "app-notes":
        return False
    body = doc / "opus-master" / f"{doc.name}.md"
    if not body.is_file():
        return True
    return "caption=" not in body.read_text(encoding="utf-8", errors="replace")


def newest_render(slug: str) -> str:
    """The newest forge-test PDF of this document, or a path that names what is missing."""
    runs = (DOCPROD.parent / "pdf-forge/interactive-testing/test-runs").glob(f"{slug}-*/*/output.pdf")
    return str(max(runs, key=lambda p: p.stat().st_mtime, default=f"no-test-render-of-{slug}.pdf"))


def build_gates(slug: str, phase: str, pdfs: list[str] | None):
    doc, ws = doc_dirs(slug)
    srcs = source_mds(doc)
    wsdocs = workspace_docs(ws)
    multi = len(wsdocs) > 1
    corpus = has_corpus(doc)
    pdfs = pdfs or []

    def per_doc(name: str, stem: str) -> str:
        # One gate line per document; the bare name when the request builds one.
        return f"{name}[{stem}]" if multi else name
    V = f"{VALIDATION}"
    G = []

    if phase == "prepare":
        if not srcs:
            sys.exit(f"ERROR: no authored markdown under {doc}/opus-master -- "
                     "the scan is mis-scoped and would pass over nothing.")
        G += [
            # Prepare only: the read belongs before the build. Architect v1.1.2 shipped a
            # pointer to the wrong chapter that two editions had carried: every gate
            # compared the text with something else, and nobody had read the book
            # against itself.
            ("read-through", f"{V}/audit-read-through.py", ["--slug", slug], True,
             "this exact text must have been read whole, by two readers, with no mistake open"),
            # The look at the pages happens before staging, on the newest test render of
            # this document. With no render to measure, the gate cannot run and says so.
            ("pdf-page-faults", f"{V}/audit-pdf-page-faults.py", [newest_render(slug)], True,
             "faults seen on the page, measured on the newest test render"),
            # The render whose pages were judged is kept, so the returned build can be
            # compared with it. A change after the approval makes it stale here.
            ("approved-render", f"{V}/audit-approved-render.py", ["--slug", slug], True,
             "the render whose pages were judged must be of the files being staged"),
            ("code-line-length", f"{V}/audit-code-line-length.py", srcs, True,
             "code boxes do not wrap; an over-long line is an authorship defect"),
            ("inline-code-ascii", f"{V}/audit-inline-code-ascii.py", srcs, True,
             "a non-ASCII char in \\lstinline aborts xelatex"),
            ("backtick-balance", f"{V}/audit-backtick-balance.py", srcs, True,
             "a backtick inside a span inverts every span after it (F-294)"),
            ("inline-run-width", f"{V}/audit-inline-run-width.py", srcs, True,
             "glued inline spans form one unbreakable box that runs past the margin"),
        ]
        # 2026-09-22: three manuals released in one evening, and all three
        # reached the PROMOTE step with a changelog that did not describe the
        # version on their own cover. The version lives in request.json because
        # the render needs it; the changelog is a different file nothing forces
        # you to touch. audit-changelog reads the entry well but runs at promote,
        # after the render is spent -- so the defect travelled to the last step
        # before publication, three times, each fix made under time pressure at
        # the wrong moment. Here it is free.
        G.append(("changelog-version-sync",
                  f"{V}/audit-changelog-version-sync.py", ["--slug", slug], True,
                  "the version the cover renders must have a changelog entry, "
                  "and metadata.version must be a bare number (the cover "
                  "supplies the word 'Version' itself)"))
        # 2026-10-04: the XBYTE guide's production build died on "! Misplaced
        # alignment tab character &" at \DocTitle -- the Forge passes request.json
        # metadata as pandoc --variable, which is inserted RAW. Read the directive
        # here, before the render, the same way changelog-version-sync does.
        G.append(("request-metadata-latex",
                  f"{V}/audit-request-metadata-latex.py", ["--slug", slug], True,
                  "request.json metadata reaches LaTeX unescaped (pandoc --variable); "
                  "a bare & % $ # _ { } ~ ^ aborts xelatex at \\DocTitle"))
        for wsmd, stem in wsdocs:
            G.append((per_doc("font-glyphs", stem), f"{V}/audit-font-glyphs.py",
                      [wsmd, "--source-dir", str(doc / "opus-master"),
                       "--templates", str(ws / "templates"),
                       str(DOCPROD / "platform/templates")] if wsmd else None, True,
                      "a glyph the font lacks prints NOTHING, with a clean log"
                      if wsmd else
                      "workspace markdown not assembled yet -- run the assemble step"))

        # F-319: a LaTeX internal (\@empty) used where @ is catcode 12 does not
        # mean what it reads as -- it tokenises as \@ plus letters, so the guard
        # around it silently never fires. Invisible to reading; it survived one
        # confident fix and was only caught by rendering an unadopted document.
        # Scans this manual's own templates AND the shared platform layer it loads.
        tpls = sorted(
            [str(f) for f in (ws / "templates").glob("*.sty")]
            + [str(f) for f in (ws / "templates").glob("*.latex")]
            + [str(f) for f in (DOCPROD / "platform/templates").glob("*.sty")]
        )
        if tpls:
            G.append(("latex-at-catcode", f"{V}/audit-latex-at-catcode.py", tpls, True,
                      "\\@empty outside \\makeatletter means \\@ plus letters, so the "
                      "guard using it never fires (F-319 shipped a malformed rights "
                      "string this way, past a clean compile AND a landed fix)"))
        else:
            # This else once reported "font-glyphs: not assembled" when the
            # TEMPLATES were missing, and nothing at all when the markdown was --
            # it had drifted off the `if wsmd` it was written for. Unassembled
            # markdown is reported per document above.
            G.append(("latex-at-catcode", None, None, True,
                      "no templates found for this manual or the platform"))
        if corpus:
            G += [
                ("spin2-ascii", f"{V}/audit-spin2-ascii.py",
                 [str(doc / "examples-library")], True,
                 "non-ASCII in a shipped .spin2 is a portability defect"),
            ]
            armed = spin2_blocking_rules(doc)
            if armed:
                G.append(("spin2-style", f"{V}/audit-spin2-ascii.py",
                          ["--quiet", "--blocking", armed, str(doc / "examples-library")], True,
                          "the shipped programs must conform to the authoring guide; "
                          "these rules were measured at 0 sites for this manual and armed"))
            G += [
                ("example-headers", "engineering/tools/sync-manual-examples.py",
                 ["--doc", str(doc), "--check"], True,
                 "generated headers carry the released version; they re-sync on a bump"),
                ("corpus-identity", "engineering/tools/verify-example-corpus-identity.py",
                 ["--manual", str(doc)], not app_note_corpus_gap(doc),
                 "a loose .spin2 must be byte-identical to its printed listing"
                 if not app_note_corpus_gap(doc) else
                 "KNOWN GAP: app-note fences carry no caption=, so identity reads "
                 "RED with every file an orphan and has never gated these. "
                 "Tracked on PUNCH-LIST.md -> 'App-note example corpora have "
                 "never been gated at all'. Non-blocking until captions land."),
            ]
    else:  # release
        G += [
            ("license-block", f"{V}/audit-license-block.py", [], True,
             "license drift reached 17 documents and shipped for two months"),
            # Takes paths, not a bare invocation: run over the opus-master sources AND
            # the generated .tex, because either alone misses a case -- a box
            # hand-written in raw LaTeX never appears as a fence, and a stale .tex
            # never appears in the source.
            ("review-scaffolding", f"{V}/audit-review-scaffolding.py",
             [str(doc / "opus-master")], True,
             "a tool-review box puts a private question to a third party in public"),
        ]
        if corpus:
            G.append(("zip-currency",
                      f"{V}/verify-published-zip-currency.py",
                      ["--manual", str(doc)], True,
                      "the published ZIP must match the corpus, byte for byte"))
        # The .tex + compile log the Forge hands back are the only artifacts
        # showing what LaTeX actually RECEIVED. A missing hand-back fails the
        # release phase, as every check that could not run there does (see main).
        ob = DOCPROD / "outbound" / slug

        def handback(stem, suffix):
            # Each document's hand-back is named for its output stem. A one-document
            # request also accepts the first file of that kind in outbound, as the
            # lookup always did; with several documents that would be another's.
            named = ob / f"{stem}{suffix}"
            if named.is_file():
                return named
            if multi or not ob.is_dir():
                return None
            return next(iter(sorted(ob.glob(f"*{suffix}"))), None)

        # A fault found on the returned build is written in the read-through record as
        # open, and an open fault stops the release here. deSilva v3.0.11 was tagged with
        # one noted for later, because this gate ran in preparation only (2026-12-30).
        G.append(("read-through", f"{V}/audit-read-through.py", ["--slug", slug], True,
                  "every page looked at, and no mistake or page fault still open"))
        # Every other gate here was green for four documents released on 2026-12-31 from a
        # condensed checklist. This one takes its steps from the skill file on every run.
        G.append((("release-steps"), f"{V}/audit-release-steps.py" if pdfs else None,
                  ["--slug", slug] + [x for p in pdfs for x in ("--pdf", p)] if pdfs else None,
                  True, "every step of the release skill has a recorded result for this build"
                  if pdfs else "no --pdf given"))
        for stem in ([s for _, s in wsdocs] or [None]):
            tex, log = handback(stem, ".tex"), handback(stem, ".compile.log")
            pdf = next((p for p in pdfs if Path(p).stem == stem),
                       None if multi else (pdfs[0] if pdfs else None))
            G.append((per_doc("compile-log", stem),
                      f"{V}/audit-compile-log.py" if log and pdf else None,
                      [str(log), "--pdf", pdf] if log and pdf else None, True,
                      "errors, glyphs that printed nothing, and the log's page count"
                      if log and pdf else
                      "no compile log in outbound" if not log else "no --pdf given"))
            G.append((per_doc("tex-artifacts", stem), f"{V}/audit-tex-artifacts.py",
                      [str(tex)] if tex else None, True,
                      "markup that leaked into LaTeX: F-284 ate an AND, F-285 printed "
                      "&nbsp; 16 times, both with a CLEAN compile log"
                      if tex else "no .tex hand-back in outbound"))
            # --tex/--pdf resolve each site to a printed page; --verdicts carries the
            # judgements forward. Without all three the gate could not be SATISFIED
            # through this runner: it reported page=? for every site and had no file
            # to read a verdict from, so any document with a >=20pt overfull was a
            # permanent RED here -- the same could-not-reach-a-fixpoint shape as F-420.
            ovf = [str(log)] if log else None
            if ovf:
                if tex:
                    ovf += ["--tex", str(tex)]
                if pdf:
                    ovf += ["--pdf", pdf]
                # Doc ROOT, not audit/ -- `manuals/*/audit/` is gitignored (those
                # folders are workspace history). A verdict recorded there would be
                # local-only, so the next machine or session would re-adjudicate the
                # same sites, which is the exact "moving bar" this gate exists to stop.
                ovf += ["--verdicts", str(doc / "render-overfull-verdicts.txt")]
            G.append((per_doc("render-overfulls", stem), f"{V}/audit-render-overfulls.py",
                      ovf, True,
                      "overfull boxes exist only in the render, in no markdown"
                      if log else "no compile log in outbound"))
            for gate, script, argv, why in (
                    ("pdf-metadata", "audit-pdf-metadata.py",
                     [pdf, "--request", str(ws / "request.json")],
                     "the PDF must carry the identity it declares"),
                    ("pdf-page-faults", "audit-pdf-page-faults.py", [pdf],
                     "faults seen on the page: parted lead-ins, missing notes, stray spaces"),
                    ("pdf-margin-overflow", "audit-pdf-margin-overflow.py", [pdf],
                     "text crossing the right margin, measured not eyeballed")):
                G.append((per_doc(gate, stem), f"{V}/{script}" if pdf else None,
                          argv if pdf else None, True, why if pdf else "no --pdf given"))
            # A silicon-note index prints page NUMBERS, which no other gate compares
            # with the page they name. Assembly v3.1.11's index sent the WMLONG note
            # to p352 while it printed on p353, behind a clean log and a green runner
            # (2026-10-05). The source says whether an index was asked for and how
            # many notes it must list.
            md = dict((s, m) for m, s in wsdocs).get(stem)
            G.append((per_doc("pdf-silicon-notes", stem),
                      f"{V}/audit-pdf-silicon-notes.py" if pdf else None,
                      ([pdf] + (["--source", md] if md else [])) if pdf else None, True,
                      "every silicon-note index entry names the page its note is on"
                      if pdf else "no --pdf given"))
            # An upper-case name broken at a line end prints as "WR-" + "LONG", which
            # reads as a name with a hyphen in it (F-634). This was a manual VERIFY
            # step in the release overlay until 2026-12-01. The gate reads the PDF in
            # layout mode, because plain pdftotext rejoins the break and sees nothing,
            # and it checks that against a control release on every run.
            G.append((per_doc("pdf-caps-line-breaks", stem),
                      f"{V}/audit-pdf-caps-line-breaks.py" if pdf else None,
                      [pdf, "--verdicts", str(doc / "line-break-verdicts.txt")] if pdf else None,
                      True,
                      "an upper-case name broken at a line end reads as a hyphenated name"
                      if pdf else "no --pdf given"))

    # The meta-gate runs in BOTH phases and is the reason this manifest stays
    # honest: it turns red when a gate script exists that nothing invokes.
    if phase == "release":
        # ADVISORY, and it PRINTS rather than merely passing. Stephen asked to see
        # the state of ingestion we consider critical at the moment of release --
        # a check that only reports pass/fail would tell him nothing at all.
        G.append(("ingestion-state", f"{V}/audit-ingestion-row-artifacts.py",
                  ["--critical-only"], "advisory",
                  "ingestion rows whose ✅ has no artifact behind it"))

        # ADVISORY for the same reason, and it belongs at a RELEASE specifically:
        # this is the moment someone is thinking about publishing. KB v1.18.1 was
        # tagged 2026-09-10 and sat local-only for a day while manual releases ran
        # on top of it -- p2kb-mcp kept serving v1.18.0, so every agent read the
        # superseded CORDIC formats. `release-yamls` was right to leave the push to
        # Stephen (irreversible, sprint stop 2) and wrong to END there: the release's
        # unfinished half became a line in a resume note, which is the F-301 shape.
        # Advisory, never blocking -- an unpushed KB tag is not a reason to hold a
        # manual, but it must never again be something only a note remembers.
        G.append(("unpushed-releases", f"{V}/audit-unpushed-releases.py",
                  [], "advisory",
                  "release tags that exist locally but not on the remote"))

        # BLOCKING, unlike the advisory above, because here the manual release's
        # own push is the harm (F-476, 2026-09-28). A push sends EVERY commit on the
        # branch; KB content committed past the last KB tag goes out without an
        # index that describes it, and p2kb-mcp refuses those entries ("verification
        # failed") to every uncached client. Two manual releases did exactly that to
        # F-475's five files. The remedy is `release-yamls` BEFORE this push, never
        # waving the gate: release the KB, then re-run this runner.
        G.append(("kb-content-released", f"{V}/audit-unpushed-releases.py",
                  ["--kb-content"], True,
                  "a push sends every commit; KB content must be released (indexed) first"))

        # BLOCKING: a mixed commit under this release ties its push to another silo's
        # readiness, which is what held P2AN007 up on 2026-11-05.
        G.append(("commit-silos", f"{V}/audit-commit-silos.py", [], True,
                  "each commit ahead of upstream holds one silo"))

        # BLOCKING: the descriptor must name the tag THIS release creates. F-282 fixed
        # the baseline fleet-wide once (2026-08-25) and left the per-release step as
        # overlay prose; by 2026-10-05 twelve of seventeen were stale again, four of
        # them released that day, because nothing loaded the overlay at release time.
        try:
            version = json.loads((ws / "request.json").read_text())["documents"][0][
                "metadata"]["version"]
        except (OSError, KeyError, IndexError, json.JSONDecodeError):
            version = None
        G.append(("descriptor-baseline", f"{V}/audit-descriptor-baseline.py" if version else None,
                  ["--slug", doc.name, "--version", version] if version else None, True,
                  "MANUAL-DESCRIPTOR names the release being cut (diff-since-published baseline)"
                  if version else "no metadata.version in request.json"))
        # BLOCKING: the search it replaces looked only for the version just replaced, so a
        # page several releases behind never matched (app-notes/README.md, 2026-12-31).
        G.append(("current-version", f"{V}/audit-current-version.py" if version else None,
                  ["--slug", doc.name, "--version", version] if version else None, True,
                  "every page that states this document's version states the one being released"
                  if version else "no metadata.version in request.json"))
        # ADVISORY: every OTHER document's baseline, so a stale one is seen at the
        # next release of anything rather than at the next audit of that document.
        G.append(("descriptor-fleet", f"{V}/audit-descriptor-baseline.py", [], "advisory",
                  "every MANUAL-DESCRIPTOR names its latest release tag"))

    # --head manual on purpose: a YAML- or ingestion-head gate left unwired must
    # not block a manual release, or the meta-gate becomes the thing everyone
    # routes around -- which is how gates die in the first place.
    G.append(("gate-arming", f"{V}/audit-gate-arming.py", ["--head", "manual"],
              True, "a gate nobody runs is not a gate"))
    return G


def run_gate(script, argv):
    try:
        p = subprocess.run([sys.executable, script] + list(argv),
                           cwd=ROOT, capture_output=True, text=True, timeout=900)
        return p.returncode, (p.stdout + p.stderr)
    except subprocess.TimeoutExpired:
        return 124, "TIMEOUT"
    except OSError as e:
        return 125, f"could not execute: {e}"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--slug")
    ap.add_argument("--phase", choices=("prepare", "release"))
    ap.add_argument("--pdf", action="append",
                    help="a generated PDF (release phase); repeat it once per document "
                         "when the request builds more than one")
    ap.add_argument("--list", action="store_true",
                    help="list the gates for the phase and exit, running none")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    if not args.slug or not args.phase:
        ap.error("--slug and --phase are required")

    gates = build_gates(args.slug, args.phase, args.pdf)
    if args.list:
        for name, script, _, blocking, why in gates:
            print(f"  {'BLOCK' if blocking else 'warn ':<6} {name:<22} "
                  f"{script or '(not runnable here)'}\n{'':>31}{why}")
        return 0

    print(f"manual-release gates — {args.slug} — phase {args.phase}\n")
    failed, skipped, passed, known, advisory = [], [], [], [], []
    phase_blocks_on_skip = args.phase == "release"
    for name, script, argv, blocking, why in gates:
        if script is None or argv is None:
            # At a release a check that cannot run is a stop. Otherwise a missing
            # .tex or log would let a build out that nobody had read.
            if phase_blocks_on_skip:
                print(f"  \033[1mFAIL\033[0m    {name:<22} could not run: {why}")
                failed.append(name + " (not run)")
                continue
            print(f"  SKIP    {name:<22} {why}")
            skipped.append(name)
            continue
        rc, out = run_gate(script, argv)
        if blocking == "advisory":
            print(f"  ADVISORY {name} — {why}")
            for line in out.strip().splitlines():
                if line.strip():
                    print(f"            {line}")
            advisory.append(name)
        elif rc == 0:
            print(f"  PASS    {name}")
            passed.append(name)
        elif rc == 2:
            # Usage/IO error: the gate did not evaluate anything. That is a WIRING
            # defect and it must be loud -- reporting it as a failure blames the
            # document, and reporting it as a skip lets a mis-wired gate go quiet,
            # which is the whole failure class this runner exists to end.
            print(f"  \033[1mERROR\033[0m   {name:<22} the gate could not run "
                  f"(exit 2 = bad invocation). Fix the wiring, not the document.")
            for line in out.strip().splitlines()[:4]:
                print(f"            {line}")
            failed.append(name + " (wiring)")
        elif rc in (124, 125):
            if phase_blocks_on_skip:
                print(f"  \033[1mFAIL\033[0m    {name:<22} could not run ({out.strip()[:60]})")
                failed.append(name + " (not run)")
                continue
            print(f"  SKIP    {name:<22} could not run ({out.strip()[:60]})")
            skipped.append(name)
        elif not blocking:
            # Declared non-blocking: a KNOWN, RECORDED gap. It is printed every
            # run precisely so it cannot fade into background -- but it does not
            # hold the release, because a permanently-red gate is one people
            # learn to skip, and then it protects nothing.
            print(f"  KNOWN   {name:<22} exit {rc} — {why}")
            known.append(name)
        else:
            print(f"  \033[1mFAIL\033[0m    {name:<22} exit {rc} — {why}")
            if not args.quiet:
                for line in out.strip().splitlines()[-12:]:
                    print(f"            {line}")
            failed.append(name)

    total = len(gates)
    print(f"\n{len(passed)} passed · {len(failed)} failed · {len(known)} "
          f"known-gap · {len(skipped)} skipped · {len(advisory)} advisory, "
          f"of {total} declared.")
    if known:
        print("  A KNOWN gap is a recorded decision, not a clean result: "
              + ", ".join(known))
    if skipped:
        print("  A SKIP is not a pass — each one is a check that did not happen: "
              + ", ".join(skipped))
    if failed:
        print(f"\nRED  {args.slug} is not clear to proceed: " + ", ".join(failed))
        return 1
    print(f"\nGREEN  {args.slug} cleared {len(passed)} gate(s).")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(2)
