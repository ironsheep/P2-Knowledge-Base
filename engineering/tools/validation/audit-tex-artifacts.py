#!/usr/bin/env python3
"""Audit a generated .tex for markup that leaked through the pipeline.

WHY THIS EXISTS
---------------
Two defects shipped in the Assembly manual and were invisible to every gate we
owned, because both produce a CLEAN COMPILE LOG and CORRECT-LOOKING SOURCE:

  F-284  an unescaped '&' in a table cell became an alignment tab, eating the
         AND out of a bit-level instruction definition. Shipped ~2 releases.
  F-285  '&nbsp;' in prose printed literally, 16 times. Shipped 1 release.

The .tex handed back by the Forge is the ONLY artifact where "what LaTeX
actually received" is visible. This tool sweeps it for the whole class.

DESIGN RULE: ZERO FALSE POSITIVES, OR IT GETS IGNORED
-----------------------------------------------------
The first hand-run of this sweep (2026-08-17, across all 8 outbound .tex)
produced exactly ONE true finding and a pile of false positives. Every FP is
encoded as an exclusion here, because a gate that cries wolf is a gate that
gets ignored -- which is how the next real hole ships:

  ``            LaTeX's opening double-quote, NOT literal markdown.
  \\textbackslash{}   legitimate P2 '#\\label' absolute-address syntax (x15 in Assembly).
  [text](url)   real DEBUG[DBG_INIT]("...") code sitting inside Verbatim.
  {#1}          macro parameters in the preamble, not a markdown heading anchor.

Verbatim/lstlisting regions are excluded wholesale: they are code, and code
legitimately contains almost every signature below.

Exit 0 = clean. Exit 1 = findings. Exit 2 = usage/IO error.
"""
import re
import sys
from pathlib import Path

# Regions whose contents are code and must never be scanned.
VERBATIM_ENVS = ("Verbatim", "verbatim", "lstlisting", "minted", "alltt")
_BEGIN = re.compile(r"\\begin\{(" + "|".join(VERBATIM_ENVS) + r")\}")
_END = re.compile(r"\\end\{(" + "|".join(VERBATIM_ENVS) + r")\}")

# --- checks -----------------------------------------------------------------
# Each: (id, human description, compiled regex, preamble_ok)
# preamble_ok=True means "also scan before \begin{document}".
CHECKS = [
    # F-285's exact signature. The escaper turns & into \&, so a source entity
    # arrives here as '\&name;'. Match the bare form too, in case escaping is
    # ever reordered.
    ("html-entity",
     "HTML entity printing literally on the page (F-285)",
     re.compile(r"\\&(?:[A-Za-z][A-Za-z0-9]{1,10}|\#[0-9]{1,6}|\#[xX][0-9A-Fa-f]{1,5});"
                r"|(?<!\\)&(?:nbsp|amp|lt|gt|quot|apos|ndash|mdash|hellip|deg|times);"),
     False),

    # Raw HTML that pandoc did not convert. Anchored to real tag shapes so a
    # bare '<' or a math '<' never matches.
    ("raw-html-tag",
     "raw HTML tag emitted into LaTeX",
     re.compile(r"</?(?:div|span|br|hr|p|b|i|u|em|strong|code|pre|table|tr|td|th|"
                r"ul|ol|li|h[1-6]|img|a)(?:\s[^<>\n]{0,120})?/?>"),
     False),

    # A markdown heading that never became a sectioning command. After escaping
    # these appear as '\#\#\# Title' at line start.
    #
    # The trailing \s+ is REQUIRED, and is spec-correct rather than a fudge:
    # CommonMark only recognizes an ATX heading when whitespace follows the
    # hashes. Without it this fires on legitimate PASM2 AUGS syntax -- Assembly
    # prose carries '##Label for a 20-bit signed offset', where '##' is the
    # 32-bit-immediate prefix, not a heading. That was this check's only false
    # positive across all eight outbound .tex.
    #
    # The count is 2..6 (H2-H6), not 1..6, for the same reason: a table header
    # row whose first cell is '#' meaning "number" emits '\# & Region & ...',
    # which a 1..6 form flags three times in the Single-Step Debugger manual. A
    # leaked H1 is not a real risk here anyway -- the pagination filter converts
    # every level-1 header, and a missed one shows up as a missing chapter in the
    # TOC check, which release-manual already performs.
    ("literal-md-heading",
     "markdown heading left as literal text",
     re.compile(r"^\s*(?:\\\#){2,6}\s+\S"),
     False),

    # A fence that never became an environment.
    ("literal-md-fence",
     "markdown code fence left as literal text",
     re.compile(r"^\s*(?:```|\\`\\`\\`)"),
     False),

    # Unconverted emphasis. Requires non-space content and a closing pair on the
    # same line, so a lone '**' or a math '*' does not match.
    ("literal-md-bold",
     "markdown bold left as literal text",
     re.compile(r"\*\*[^\s*][^*\n]{0,120}\*\*"),
     False),

    # Escaping applied twice: the reader sees a backslash.
    ("double-escape",
     "double-escaped special character",
     re.compile(r"\\textbackslash\{\}\\[&%#_$]|\\\\[&%#_](?![a-zA-Z])"),
     False),

    # F-293: the escaper pre-escaped a bare '^' to \^{} in the MARKDOWN, so Pandoc
    # escaped the braces it found next and emitted \^{}\{\} -- which prints "^{}"
    # on the page. Eight sites across three manuals. The escaper no longer touches
    # carets; this is the backstop. A correct literal caret is a bare \^{}, so only
    # the brace pair that follows one is the defect.
    ("caret-brace-leak",
     "'\\^{}' followed by escaped braces (prints a literal '^{}')",
     re.compile(r"\\\^\{\}\\\{\\\}"),
     False),

    # Two wildcard names on one line, `P_REG_*, P_COUNT_*`: pandoc takes the
    # asterisks as emphasis marks, so both vanish and the text between is italic.
    # Written `P_REG_\*`, the escape script turns the backslash into a printed one.
    ("wildcard-eaten",
     "a wildcard name such as P_REG_* lost its asterisk or gained a backslash. "
     "Name each constant, or put the name in a code span",
     re.compile(r"\\_\\(?:(?:emph|textbf)\{|textbackslash\{\}\*)"),
     False),

    # A raw-latex passthrough block that leaked its own marker.
    ("latex-passthrough-leak",
     "'{=latex}' passthrough marker leaked into output",
     re.compile(r"\{=latex\}"),
     True),

    # Unresolved cross-reference. LaTeX prints '??' when a \ref finds no label.
    ("unresolved-ref",
     "'??' unresolved reference marker",
     re.compile(r"(?<![?\\])\?\?(?!\?)"),
     False),

    # A control sequence EATS the space that follows it, so `\DocVersion — x`
    # sets as "1.0.4— x" with the space gone. Found 2026-09-11 on the cover of
    # Getting Started v1.0.4: every other em dash on that page is spaced, and
    # that one was not. It is specific to the metadata single-sourcing
    # conversion -- the literal it replaced ("Version 1.0.3 — Community Review
    # Edition") had no macro and rendered correctly for three releases.
    #
    # Nine documents were swept and use the safe `\DocVersion\par` form, where
    # there is no following space to lose. This catches the other shape as the
    # remaining documents convert -- Debug Window, Architect's Guide, XBYTE and
    # app notes 003/005/006/007 have yet to, and each will meet the same hazard.
    # The fix is `\DocVersion{}`, which terminates the control sequence.
    ("macro-eats-space",
     "a \\Doc* macro followed by a space: TeX swallows it, gluing the next word "
     "on. Write \\DocVersion{} to keep the space",
     re.compile(r"\\Doc(?:Title|Subtitle|Version|Date|Author|Copyright|License)"
                r"[ ]+(?![\\%])\S"),
     False),

    # Pandoc's implicit_header_references turns a bracketed span into a LINK when
    # it happens to match a heading id -- and DROPS THE BRACKETS doing it. deSilva
    # wrote `Read LUT[S] into D` in an instruction table; `[S]` matched a heading
    # whose id is "s", so the page printed "Read LUTS into D" with a stray link to
    # an unrelated section. The sibling rows `LUT[100]` and `LUT[index]` were fine,
    # because nothing matched them -- which is what makes this so sneaky: it fires
    # only on the operand names short enough to collide, and it shipped in v3.0.6
    # and earlier with nothing to catch it.
    #
    # SINGLE-character targets only, and the narrowing is the lesson. This first
    # shipped matching 1-2 characters on the reasoning that "a real anchor is a
    # slug." That is false for a manual whose SUBJECT has two-character names: the
    # Assembly Language Reference legitimately links `\\hyperlink{pa}{PA}`,
    # `{pb}{PB}` and `{or}{OR}` -- PA and PB are P2 registers and OR is a PASM2
    # instruction, each with its own page. The gate blocked that manual's release
    # with 15 false positives the day after it was added.
    #
    # One character survives as a signature because a heading almost never slugs
    # to a single letter, while single-letter OPERANDS in brackets -- [S], [D] --
    # are exactly the PASM2 notation that collides. That is the shape deSilva hit.
    # Two characters is where real anchors begin, so the gate stops there.
    ("implicit-reference-link",
     "a \\hyperlink to a SINGLE-character target: pandoc turned a bracketed span "
     "into a link and swallowed the brackets. Escape them (LUT\\[S\\])",
     re.compile(r"\\hyperlink\{[A-Za-z0-9]\}\{"),
     False),

    # Authoring markers that must never ship.
    ("todo-marker",
     "TODO/FIXME/XXX marker in shipped text",
     re.compile(r"\b(?:TODO|FIXME|XXX|TBD|PLACEHOLDER)\b"),
     False),
]


# Inside a Verbatim region the content is LITERAL, so a backslash-escaped special
# is not escaping — it PRINTS the backslash. This is the one class that must be
# checked INSIDE the regions every other check skips, and skipping it is why this
# tool missed 5 shipped lines in Debug Window v1.1.2 (p88 "DEBUG(`SCOPE\_XY …",
# p159 "PC\_KEY"/"PC\_MOUSE"/"DEBUG\_END\_SESSION").
#
# Root cause was upstream, in latex_escape_processor.py: it did not recognize a
# fence carrying a blockquote marker ("> ```spin2") nor a double-backtick inline
# span (``DEBUG(`Name `PC_KEY(@v))``), so it escaped both as prose. Both fixed —
# this check is the backstop for whatever escapes next.
#
# `#\label` is legitimate PASM2 (backslash BEFORE a label), which is `\l`, not one
# of these, so it does not match.
_VERBATIM_ESCAPE_LEAK = re.compile(r"\\[_&#%$]")

# \lstinline!...! — pandoc's inline-code form. The delimiter is whatever char
# follows \lstinline, so match it and its partner.
_LSTINLINE = re.compile(r"\\lstinline(\W)(?:(?!\1).)*\1")


def scan_verbatim_escape_leaks(path):
    """Return [(line_no, line_text)] for escaped specials INSIDE verbatim regions."""
    findings = []
    depth = 0
    for i, ln in enumerate(Path(path).read_text(errors="replace").splitlines(), start=1):
        if _BEGIN.search(ln):
            depth += 1
            continue
        if _END.search(ln):
            depth = max(0, depth - 1)
            continue
        if depth > 0 and _VERBATIM_ESCAPE_LEAK.search(ln):
            findings.append((i, ln.strip()[:160]))
    return findings


def scan(path):
    """Return a list of (check_id, description, line_no, line_text)."""
    text = Path(path).read_text(errors="replace")
    lines = text.splitlines()

    # Locate \begin{document} so preamble-only noise can be skipped.
    doc_start = 0
    for i, ln in enumerate(lines):
        if "\\begin{document}" in ln:
            doc_start = i
            break

    findings = []
    depth = 0
    for i, ln in enumerate(lines, start=1):
        # Track verbatim nesting; the begin/end lines themselves are structural.
        if _BEGIN.search(ln):
            depth += 1
            continue
        if _END.search(ln):
            depth = max(0, depth - 1)
            continue
        if depth > 0:
            continue

        # A comment line never prints, so nothing on it can leak to the page.
        if ln.lstrip().startswith("%"):
            continue

        # INLINE CODE is verbatim too. pandoc emits a code span as
        # \passthrough{\lstinline!code!}, and its content is literal, so every
        # signature below is legitimate inside it. Blank the spans (length-preserving)
        # before checking. Without this, `??` — the authored Spin2 random operator,
        # ch02-getting-started.md:144 — trips the unresolved-ref check, which is the
        # second false positive this tool produced (the first was ##Label). A gate
        # that cries wolf gets ignored; each exclusion here is a real hit that wasn't.
        ln = _LSTINLINE.sub(lambda m: " " * len(m.group(0)), ln)

        in_preamble = i <= doc_start
        for cid, desc, rx, preamble_ok in CHECKS:
            if in_preamble and not preamble_ok:
                continue
            if rx.search(ln):
                findings.append((cid, desc, i, ln.strip()[:160]))
    return findings


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        print("Usage: audit-tex-artifacts.py <file.tex> [more.tex ...]")
        return 2

    total = 0
    for p in argv[1:]:
        if not Path(p).is_file():
            print(f"SKIP (not a file): {p}")
            continue
        # This gate reads the GENERATED .tex, which is the only artifact where
        # "what LaTeX actually received" is visible. Handed a master .md it
        # reports every legitimate ```pasm2 fence as a leaked artifact -- 1117
        # false findings across the Assembly manual's nine masters, 2026-09-10.
        # A gate pointed at the wrong artifact must refuse, not answer: a wall
        # of noise is how a real finding gets scrolled past.
        if Path(p).suffix.lower() != ".tex":
            print(f"ERROR: {p} is not a .tex -- this gate reads the generated "
                  f".tex handed back by the Forge, not the authored master.")
            return 2
        try:
            findings = scan(p)
        except OSError as e:
            print(f"ERROR reading {p}: {e}")
            return 2
        name = Path(p).name
        leaks = scan_verbatim_escape_leaks(p)
        if leaks:
            findings += [("verbatim-escape-leak",
                          "backslash-escaped special INSIDE verbatim (prints the backslash)",
                          ln, txt) for ln, txt in leaks]
        if not findings:
            print(f"CLEAN  {name}")
            continue
        total += len(findings)
        print(f"\nFINDINGS  {name}  ({len(findings)})")
        by_id = {}
        for cid, desc, ln, txt in findings:
            by_id.setdefault((cid, desc), []).append((ln, txt))
        for (cid, desc), hits in sorted(by_id.items()):
            print(f"  [{cid}] {desc} -- {len(hits)}")
            for ln, txt in hits[:8]:
                print(f"      {p}:{ln}: {txt}")
            if len(hits) > 8:
                print(f"      ... and {len(hits) - 8} more")

    print(f"\n{'CLEAN' if total == 0 else f'{total} finding(s)'}")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
