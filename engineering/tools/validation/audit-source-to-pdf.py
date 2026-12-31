#!/usr/bin/env python3
"""
audit-source-to-pdf.py - every piece of the assembled markdown is printed in the PDF.

WHY THIS EXISTS
    A build can succeed and still drop content. A page count or a comparison with the
    previous release shows a large loss; a lost sentence or table row can hide in both.

WHAT IT DOES
    Cuts the source into runs of six words (table rows by cell) and looks for each run
    in the PDF's text, ignoring case, spacing, punctuation and line breaks. Running
    heads and page numbers are left out, so a run may cross a page.

    Each run not found is listed with its source line. Every one is looked up on the
    page: it is either lost content, or text the build prints in another form.

    Command options ("--debug") are looked for again with their capitals as written: a
    program rejects "--DEBUG", and a build that changes capitals passes the check above.

LIMITS
    Raw LaTeX, comments, link targets and attributes are not checked. Figures and
    page layout are not text: look at the pages. A run that is also printed elsewhere
    counts as found.

USAGE
    audit-source-to-pdf.py SOURCE.md DOC.pdf
    audit-source-to-pdf.py --self-test

EXIT STATUS
    0  every run is in the PDF
    1  runs to look up
    2  could not run (never treat as clean)
"""

import argparse
import re
import sys
import unicodedata

RUN = 6
MIN_CHARS = 8
HEAD_PT = 60
FOOT_PT = 740


def norm(text):
    text = unicodedata.normalize("NFKC", text).lower()
    return "".join(c for c in text if c.isalnum())


def runs_of(source):
    """Yield (line number, text) for each run of words the reader should see."""
    keep_lines = lambda m: "\n" * m.group(0).count("\n")
    source = re.sub(r"\A---\n.*?\n---\n", keep_lines, source, flags=re.S)
    source = re.sub(r"<!--.*?-->", keep_lines, source, flags=re.S)
    source = re.sub(r"```\{=latex\}.*?```", keep_lines, source, flags=re.S)
    fenced = False
    for number, line in enumerate(source.split("\n"), 1):
        if re.match(r"\s*(```|~~~)", line):
            fenced = not fenced
            continue
        if line.lstrip().startswith(":::"):
            continue
        cells = [line]
        if not fenced:
            line = re.sub(r"\]\([^)]*\)", "]", line)
            line = re.sub(r"(?<=[\])\s])\{[^}]*\}", "", line)
            line = re.sub(r"\\[a-zA-Z]+(\[[^\]]*\])?", " ", line)
            cells = re.split(r"(?<!\\)\|", line) if line.lstrip().startswith("|") else [line]
        for cell in cells:
            words = cell.split()
            for k in range(0, len(words), RUN):
                yield number, " ".join(words[k:k + RUN])


def missing(source, pdf_texts):
    total, lost = 0, []
    for number, run in runs_of(source):
        key = norm(run)
        if len(key) < MIN_CHARS:
            continue
        total += 1
        if not any(key in text for text in pdf_texts):
            lost.append((number, run))
    return total, lost


def exact(text):
    """The text with capitals and hyphens kept, and only spacing and line breaks removed."""
    return "".join(unicodedata.normalize("NFKC", text).replace("\u2013", "--").split())


def wrong_options(source, pdf_exact):
    """Command options the PDF does not print exactly as the source writes them."""
    wrong = []
    for number, run in runs_of(source):
        for option in re.findall(r"(?<![\w-])--[A-Za-z][\w-]*", run):
            if not any(option in text for text in pdf_exact):
                wrong.append((number, option))
    return wrong


def pdf_texts(path):
    """The body text in two reading orders, plus column by column for table cells."""
    import pymupdf
    flow, ordered, columns = [], [], []
    with pymupdf.open(path) as doc:
        for page in doc:
            body = pymupdf.Rect(0, HEAD_PT, page.rect.width, FOOT_PT)
            flow.append(page.get_text(clip=body))
            ordered.append(page.get_text(clip=body, sort=True))
            columns.append(column_text(page, body))
    joined = [" ".join(t) for t in (flow, ordered, columns)]
    return [norm(t) for t in joined], [exact(t) for t in joined]


def column_text(page, body):
    """Words grouped by the left edge of their column, so a wrapped cell reads in order."""
    lines = {}
    for x0, y0, _, _, word, block, line, _ in page.get_text("words", clip=body):
        lines.setdefault((block, line), [x0, y0, []])[2].append(word)
    ordered = sorted(lines.values(), key=lambda item: (round(item[0] / 3), item[1]))
    return " ".join(" ".join(words) for _, _, words in ordered)


def self_test():
    page = [norm("The hub is shared by eight cogs and every cog has its own turn. Left cell text here")]
    cases = {
        "all text printed": ("The hub is shared by eight cogs and\nevery cog has its own turn.", 0),
        "a sentence dropped": ("The hub is shared by eight cogs and\nthis sentence never reached the page.", 1),
        "a table cell dropped": ("| Left cell text here | Right cell text lost |", 1),
        "raw LaTeX and comments ignored": ("<!-- a hidden note for authors -->\n```{=latex}\n\\vspace something long\n```", 0),
        "ligature": ("The hub is shared by eight cogs", 0),
    }
    ok = True
    for name, (source, expect) in cases.items():
        got = len(missing(source, page)[1])
        ok &= got == expect
        print(f"{'ok  ' if got == expect else 'FAIL'} {name}")
    options = {
        "an option printed as written": ("-d (or --debug) tells", 0),
        "an option printed in capitals": ("-d (or --DEBUG) tells", 1),
        "an option broken across lines": ("-d (or --de\nbug) tells", 0),
    }
    for name, (printed, expect) in options.items():
        got = len(wrong_options("`-d` (or `--debug`) tells -- and a word--dash", [exact(printed)]))
        ok &= got == expect
        print(f"{'ok  ' if got == expect else 'FAIL'} {name}")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("source", nargs="?")
    ap.add_argument("pdf", nargs="?")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not (args.source and args.pdf):
        ap.error("give the assembled markdown and the PDF")
    try:
        with open(args.source, encoding="utf-8") as handle:
            source = handle.read()
        texts, exact_texts = pdf_texts(args.pdf)
    except Exception as error:
        print(f"ERROR: {error}")
        return 2
    total, lost = missing(source, texts)
    if not total:
        print("ERROR: no text found in the source")
        return 2
    for number, run in lost:
        print(f"  line {number}: {run}")
    wrong = wrong_options(source, exact_texts)
    for number, option in wrong:
        print(f"  line {number}: option {option} is not printed as written")
    print(f"{'LOOK UP' if lost or wrong else 'CLEAN'}  {total} runs checked, {len(lost)} not found, "
          f"{len(wrong)} options misprinted in {args.pdf}")
    return 1 if lost or wrong else 0


if __name__ == "__main__":
    sys.exit(main())
