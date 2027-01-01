#!/usr/bin/env python3
"""
audit-pdf-page-faults.py - layout faults a reader sees on the page, found by measuring it.

WHY THIS EXISTS
    A compile log is silent about most of what looks wrong on a page: a listing that
    runs on with no "continues" note, a line that starts with a stray space, a lead-in
    left at the foot while its listing starts the next page. These were found by eye,
    late, and manuals were built twice for them. What can be measured is measured here,
    on the test render before staging and again on the returned build.

KINDS (each one FAILS)
    NO-CONTINUES   a box goes on over the page and the page before has no "continues" note
    STRAY-SPACE    a line starts a few points in, after an inline code span broke at a space
    LEADIN-FOOT    the last line of a page ends in ":" and what it introduces is overleaf
    HEADING-FOOT   a heading is the last line of a page
    HYPHEN-HEAD    a heading is hyphenated at a line end
    NO-TITLE       a table or figure caption has a number and no words
    PAST-EDGE      a line of text ends more than 3pt past the right edge of the text
    RULE-ON-TEXT   a horizontal rule runs through a line of text
    NAME-SPLIT     a code name breaks after "_" or ".", or a product name at its hyphen: "PNut-", "Term-TS"
    NUMBER-SPLIT   a number starts the line after its word: "Chapter", "6)"
    SEP-HEAD       a line of text starts with a "/", an arrow or a dot that belongs to the line before
    SLASH-SPLIT    two words joined by "/" break before it, with a hyphen: "load-", "/store"
    SHORT-PAGE     a page stops above half way and the next one is not a new chapter
    LISTING-TAIL   one or two lines of a listing are left alone on the next page
    CALLOUT-TAIL   one line of a callout is left alone on the next page
    CALLOUT-HEAD   a callout shows one line at the foot of a page and the rest is overleaf
    BOX-ON-TEXT    a table or a listing starts against the line above it, with no space
    LABEL-ON-FRAME a figure's label sits against the frame or rule just above it

These are printed and do not fail:
    LOOK           a page of four lines or fewer, which may be a chapter's end
    WORD-TAIL      a paragraph's last line holds only the end of a hyphenated word

LIMITS
    It replaces no viewing. Overlaps inside a figure, a label struck by an arrow, uneven
    columns and tables that are hard to read still need someone to look at every page.
    Exit 0 clean, 1 faults found, 2 could not run.
"""
import argparse
import collections
import re
import sys

try:
    import pymupdf
except ImportError:
    print("ERROR: PyMuPDF is not installed (pip install --user pymupdf)")
    sys.exit(2)

NEXT, PREV = "continues on next page", "continued from previous page"
FAILS = ("NO-CONTINUES", "STRAY-SPACE", "LEADIN-FOOT", "HEADING-FOOT", "HYPHEN-HEAD", "NO-TITLE", "PAST-EDGE",
         "RULE-ON-TEXT", "NAME-SPLIT", "NUMBER-SPLIT", "SEP-HEAD", "SLASH-SPLIT", "SHORT-PAGE", "LISTING-TAIL", "CALLOUT-TAIL",
         "CALLOUT-HEAD", "BOX-ON-TEXT", "LABEL-ON-FRAME")


def lines_of(page):
    """Printed lines, top to bottom: position, text, font at each end, largest size."""
    rows = collections.defaultdict(list)
    for block in page.get_text("rawdict")["blocks"]:
        for line in block.get("lines", []):
            if abs(line["dir"][1]) > .01:
                continue
            for span in line["spans"]:
                if "CIRCLE" in span["font"]:  # the rounded corners of a frame
                    continue
                for c in span["chars"]:
                    rows[round(c["origin"][1])].append((c["bbox"][0], c["bbox"][2], c["c"], span["font"], span["size"]))
    out = []
    for y in sorted(rows):
        row = sorted(rows[y])
        ink = [c for c in row if c[2].strip()]
        if ink:
            out.append({"y": y, "x0": ink[0][0], "x1": ink[-1][1], "text": "".join(c[2] for c in row).strip(),
                        "first": ink[0][3], "last": ink[-1][3], "size": max(c[4] for c in ink)})
    return out


def right_edge(pages):
    """The text block's right edge: where most full lines end."""
    ends = collections.Counter(round(r["x1"]) for body in pages for r in body if r["x1"] - r["x0"] > 250)
    return ends.most_common(1)[0][0] if ends else None


def audit(doc):
    pages, texts = [], []
    for page in doc:
        pages.append([r for r in lines_of(page) if 50 < r["y"] < page.rect.height - 40])
        texts.append(page.get_text())
    edge = right_edge(pages)
    found = []
    contents = max([n for n, text in enumerate(texts, 1) if text.count(". . .") > 5] or [1])
    for n, (page, body) in enumerate(zip(doc, pages), 1):
        if n > 1 and PREV in texts[n - 1] and NEXT not in texts[n - 2]:
            found.append(("NO-CONTINUES", n - 1, "the box goes on overleaf"))
        goes_on = PREV in texts[n - 1]
        body = [r for r in body if NEXT not in r["text"] and PREV not in r["text"]]
        if goes_on and body and "Mono" in body[0]["first"]:
            code = 0
            while code < len(body) and "Mono" in body[code]["first"]:
                code += 1
            named = re.search(r"\.spin2$", body[code - 1]["text"]) is not None
            if code - named <= 2:
                found.append(("LISTING-TAIL", n, body[0]["text"][:60]))
        for a, b in zip(body, body[1:]):
            if 8 < b["y"] - a["y"] < 20 and re.search(r"\w-$", a["text"]) and re.match(r"/\w", b["text"]):
                found.append(("SLASH-SPLIT", n, f"{a['text'][-28:]} | {b['text'][:34]}"))
            if 8 < b["y"] - a["y"] < 20 and "Mono" not in b["first"] and "Mono" not in a["last"]:
                if re.search(r"\b(?:[A-Z]{2,}[a-z]|[A-Za-z]*[a-z][A-Z])[A-Za-z]*(?:-[A-Za-z]+)*-$", a["text"]):
                    found.append(("NAME-SPLIT", n, f"{a['text'][-28:]} | {b['text'][:34]}"))
                if (re.search(r"\b(Chapter|Ch|Appendix|Section|Erratum|Figure|Table|Part|Recipe|code)$", a["text"])
                        and re.match(r"\d|[A-Z][).,;:]|[IVX]+\b", b["text"])):
                    found.append(("NUMBER-SPLIT", n, f"{a['text'][-28:]} | {b['text'][:34]}"))
            if (8 < b["y"] - a["y"] < 20 and a["x1"] - a["x0"] > 250 and abs(a["x0"] - b["x0"]) < 30
                    and ("Mono" not in b["first"] and re.match(r"[/·|] ", b["text"]) or b["text"].startswith("→ "))):
                found.append(("SEP-HEAD", n, f"{a['text'][-28:]} | {b['text'][:34]}"))
            if (8 < b["y"] - a["y"] < 20 and "Mono" in a["last"] and "Mono" not in a["first"]
                    and "Mono" not in b["last"] and 1.5 < b["x0"] - a["x0"] < 7):
                found.append(("STRAY-SPACE", n, f"{a['text'][-28:]} | {b['text'][:34]}"))
            if (8 < b["y"] - a["y"] < 20 and "Mono" in a["last"] and "Mono" in b["first"]
                    and "Mono" not in a["first"] and re.search(r"\w[_.]$", a["text"])
                    and re.match(r"\w", b["text"]) and "://" not in a["text"][-60:]):
                found.append(("NAME-SPLIT", n, f"{a['text'][-28:]} | {b['text'][:34]}"))
        for r in body:
            if 11.6 < r["size"] < 30 and r["text"].endswith("-"):
                found.append(("HYPHEN-HEAD", n, r["text"]))
            if re.match(r"(Table|Figure) [\dA-Z.]+\.?( \(Continued\))?$", r["text"]):
                found.append(("NO-TITLE", n, r["text"]))
            hang = 4.5 if r["text"].endswith((".", ",")) else 3  # end punctuation hangs in the margin by design
            if edge and n > 1 and "Mono" not in r["first"] and hang < r["x1"] - edge and r["size"] > 8.9:
                found.append(("PAST-EDGE", n, f"{r['x1'] - edge:.1f}pt: {r['text'][-50:]}"))
        if body and n > 1:
            last = body[-1]
            if last["size"] > 12.5:
                found.append(("HEADING-FOOT", n, last["text"]))
            elif last["text"].endswith(":") and "Mono" not in last["first"] and not any(
                    y > last["y"] + 20 for y in
                    [d["rect"].y1 for d in page.get_drawings() if d["rect"].y1 < 740]
                    + [i["bbox"][3] for i in page.get_image_info()]):
                found.append(("LEADIN-FOOT", n, last["text"][-60:]))
        if len(body) <= 4 and n > 1 and not page.get_images() and len(page.get_drawings()) < 6:
            found.append(("LOOK", n, f"a page of {len(body)} lines"))
        if contents < n < len(pages) and body and pages[n]:
            drawn = [d["rect"].y1 for d in page.get_drawings() if 60 < d["rect"].y1 < 740]
            drawn += [b["bbox"][3] for b in page.get_image_info()]
            foot = max([body[-1]["y"]] + drawn)
            if foot < page.rect.height / 2 and max(r["size"] for r in pages[n][:3]) < 20:
                found.append(("SHORT-PAGE", n, f"stops at {foot:.0f} of {page.rect.height:.0f}pt"))
        frames = [d["rect"] for d in page.get_drawings() if d["rect"].width > 150]
        if goes_on:
            ends = [q.y1 for q in frames if q.y0 < 80 and q.y1 < 140]
            if ends and sum(r["y"] < max(ends) for r in body) == 1:
                found.append(("CALLOUT-TAIL", n, body[0]["text"][:60]))
        bars = [q for q in frames if 10 < q.height < 26]  # a callout's title bar
        if NEXT in texts[n - 1] and len(body) > 1 and "Mono" not in body[-1]["first"] and any(
                q.y0 < body[-2]["y"] < q.y1 for q in bars):
            found.append(("CALLOUT-HEAD", n, body[-1]["text"][:60]))
        for a, b in zip(body, body[1:]):
            if any(q.y0 < a["y"] < q.y1 for q in bars):
                continue
            if "Mono" not in a["first"] and 9 < a["size"] < 12 and any(
                    0 < q.y0 - a["y"] < 4.5 and q.x0 - 2 < a["x0"] < q.x1 and b["y"] - q.y0 > 9 for q in frames):
                found.append(("BOX-ON-TEXT", n, a["text"][-60:]))
        for a, b, c in zip(body, body[1:], body[2:] + [None]):
            if (8 < b["y"] - a["y"] < 20 and re.search(r"[A-Za-z]-$", a["text"]) and abs(a["size"] - b["size"]) < .5
                    and re.fullmatch(r"[a-z]+[.,:;)”\"]*", b["text"]) and (c is None or c["y"] - b["y"] > 1.15 * (b["y"] - a["y"]))):
                found.append(("WORD-TAIL", n, f"{a['text'][-28:]} | {b['text']}"))
        stroked = [d for d in page.get_drawings() if "s" in d["type"] and d["rect"].width > 60]
        for r in body:
            if r["size"] > 9 or "Mono" in r["first"] or not re.search(r"[bdfhkltA-Z]", r["text"]):
                continue
            top = r["y"] - .74 * r["size"]  # where the tall letters reach
            for d in stroked:
                foot = d["rect"].y1 + (d["width"] or 0) / 2
                if d["rect"].height > 30 and -1 < top - foot < 1.5 and r["x0"] > d["rect"].x0 and r["x1"] < d["rect"].x1:
                    found.append(("LABEL-ON-FRAME", n, f"{top - foot:.1f}pt: {r['text'][:60]}"))
                    break
        words = page.get_text("words")
        for drawing in page.get_drawings():
            q = drawing["rect"]
            if q.height < 1.2 and q.width > 60:
                hit = [w[4] for w in words if w[0] < q.x1 and w[2] > q.x0 and w[1] + 2.2 < q.y0 < w[3] - 2.6]
                if hit:
                    found.append(("RULE-ON-TEXT", n, " ".join(hit)[:60]))
    return found


def self_test():
    """One made page set for the kinds that need no special font, and a clean one."""
    def build(faulty):
        doc = pymupdf.open()
        full = "word " * 22
        for n in range(4):
            page = doc.new_page(width=612, height=792)
            for y in range(100, 560, 20):
                page.insert_text((72, y), full, fontsize=9.5)
        doc[1].insert_text((400, 580), "" if faulty else NEXT, fontsize=8)
        doc[2].insert_text((400, 80), PREV, fontsize=8)
        doc[2].insert_text((72, 640), "Use these:" if faulty else "Use these.", fontsize=9.5)
        doc[3].insert_text((72, 620), "Table 2.1." if faulty else "Table 2.1. Names", fontsize=9.5)
        doc[3].insert_text((90 if faulty else 72, 640), full, fontsize=9.5)
        if faulty:
            doc[0].insert_text((72, 580), "each load-", fontsize=9.5)
            doc[0].insert_text((72, 592), "/store pair", fontsize=9.5)
            doc[0].insert_text((72, 612), "under the MIT Li-", fontsize=9.5)
            doc[0].insert_text((72, 624), "cense.", fontsize=9.5)
            doc[2].insert_text((72, 580), "as described (Chapter", fontsize=9.5)
            doc[2].insert_text((72, 592), "6) says so in PNut-Term-", fontsize=9.5)
            doc[2].insert_text((72, 604), "TS. " + full, fontsize=9.5)
            doc[2].insert_text((72, 616), "/ and more", fontsize=9.5)
            doc[0].draw_rect(pymupdf.Rect(72, 640, 400, 680))
            doc[0].insert_text((90, 686.5), "both are wider", fontsize=8)
            doc[3].draw_line((72, 196), (300, 196))
            doc[1].insert_text((72, 700), "A heading", fontsize=16)
        return doc
    clean = {k for k, *_ in audit(build(False)) if k in FAILS}
    bad = {k for k, *_ in audit(build(True))}
    want = {"SLASH-SPLIT", "NO-CONTINUES", "LEADIN-FOOT", "NO-TITLE", "PAST-EDGE", "RULE-ON-TEXT", "HEADING-FOOT",
            "WORD-TAIL", "LABEL-ON-FRAME", "NAME-SPLIT", "NUMBER-SPLIT", "SEP-HEAD"}
    print(f"clean pages: {sorted(clean) or 'nothing found'}; faulty pages: {sorted(bad)}")
    ok = not clean and want <= bad
    print("SELF-TEST " + ("PASS" if ok else f"FAIL, missed {sorted(want - bad)}"))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("pdf", nargs="?")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not args.pdf:
        ap.error("a PDF is required")
    try:
        doc = pymupdf.open(args.pdf)
    except Exception as error:
        print(f"ERROR: {error}")
        return 2
    found = audit(doc)
    for kind, page, what in found:
        print(f"  {kind:<13} p{page}: {what}")
    faults = sum(kind in FAILS for kind, *_ in found)
    print(f"{'FAULTS' if faults else 'CLEAN'}  {faults} page fault(s) on {len(doc)} pages")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
