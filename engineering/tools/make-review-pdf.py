#!/usr/bin/env python3
"""Make a side-by-side review PDF of two builds of one document.

Each sheet shows the released page on the left and the updated page on the right.
Removed words are marked red on the left, added words green on the right. Only
sheets with a change are included. Text that merely moved is not marked.

    make-review-pdf.py OLD.pdf NEW.pdf OUT.pdf [--changes changes.tsv]

changes.tsv is optional: one change per line, "number<TAB>new page<TAB>what changed".
Its lines are printed above the sheets they belong to. A change naming a page with
no text difference (a figure, for example) still gets a sheet.

The comparison is of text only: a redrawn figure is found only through changes.tsv.
"""
import argparse
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

import pymupdf

HEADER_BOTTOM = 45      # running page numbers sit above this
RED, GREEN = (0.95, 0.35, 0.35), (0.3, 0.8, 0.4)
HUNK = re.compile(r"^(\d+)(?:,(\d+))?([acd])(\d+)(?:,(\d+))?$")


def words(doc):
    """[(key, page, [rects])]; a word hyphenated across lines counts as one."""
    out = []
    for number, page in enumerate(doc):
        joined, last_line = False, None
        for x0, y0, x1, y1, text, block, line, _ in page.get_text("words"):
            if y1 < HEADER_BOTTOM:
                continue
            rect = pymupdf.Rect(x0, y0, x1, y1)
            if joined and (block, line) != last_line:
                key, first, rects = out[-1]
                out[-1] = (key + text.replace("-", ""), first, rects + [(number, rect)])
            else:
                out.append((text.replace("-", "") or "-", number, [(number, rect)]))
            joined, last_line = text.endswith("-") and len(text) > 1, (block, line)
    return out


def hunks(old, new):
    with tempfile.TemporaryDirectory() as folder:
        paths = []
        for name, items in (("old", old), ("new", new)):
            path = Path(folder) / name
            path.write_text("".join(k + "\n" for k, _, _ in items), encoding="utf-8")
            paths.append(str(path))
        result = subprocess.run(["diff", "-a", *paths], capture_output=True, text=True)
    if result.returncode > 1:
        sys.exit(f"diff failed: {result.stderr}")
    for line in result.stdout.splitlines():
        match = HUNK.match(line)
        if match:
            a, b, kind, c, d = match.groups()
            a, c = int(a), int(c)
            b, d = int(b or a), int(d or c)
            yield (a, a) if kind == "a" else (a - 1, b), (c, c) if kind == "d" else (c - 1, d)


def read_changes(path):
    notes = defaultdict(list)
    if path:
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            if line.strip():
                number, page, text = line.split("\t", 2)
                notes[int(page) - 1].append(f"{number}. {text}")
    return notes


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("old")
    parser.add_argument("new")
    parser.add_argument("out")
    parser.add_argument("--changes")
    args = parser.parse_args()

    old_doc, new_doc = pymupdf.open(args.old), pymupdf.open(args.new)
    old, new = words(old_doc), words(new_doc)
    notes = read_changes(args.changes)
    bad = [p + 1 for p in notes if not 0 <= p < len(new_doc)]
    if bad:
        sys.exit(f"changes name pages that are not in the new PDF: {bad}")

    marks_old, marks_new = defaultdict(list), defaultdict(list)
    pairs, partners = set(), defaultdict(Counter)
    at_old = at_new = count = 0
    for (a, b), (c, d) in hunks(old, new):
        for i in range(a - at_old):
            partners[new[at_new + i][1]][old[at_old + i][1]] += 1
        at_old, at_new, count = b, d, count + 1
        for item in old[a:b]:
            for page, rect in item[2]:
                marks_old[page].append(rect)
        for item in new[c:d]:
            for page, rect in item[2]:
                marks_new[page].append(rect)
        old_pages = sorted({w[1] for w in old[a:b]}) or [old[min(a, len(old) - 1)][1]]
        new_pages = sorted({w[1] for w in new[c:d]}) or [new[min(c, len(new) - 1)][1]]
        for i in range(max(len(old_pages), len(new_pages))):
            pairs.add((new_pages[min(i, len(new_pages) - 1)], old_pages[min(i, len(old_pages) - 1)]))
    for i in range(len(old) - at_old):
        partners[new[at_new + i][1]][old[at_old + i][1]] += 1

    shown = {n for n, _ in pairs}
    for page in notes:
        if page not in shown:
            best = partners[page].most_common(1)
            pairs.add((page, best[0][0] if best else min(page, len(old_doc) - 1)))

    for doc, marks, colour in ((old_doc, marks_old, RED), (new_doc, marks_new, GREEN)):
        for page, rects in marks.items():
            for rect in rects:
                doc[page].draw_rect(rect, color=None, fill=colour, fill_opacity=0.35)

    out, printed = pymupdf.open(), set()
    for n, o in sorted(pairs):
        lines = notes[n] if n in notes and n not in printed else []
        printed.add(n)
        left, right = old_doc[o].rect, new_doc[n].rect
        gap = 12
        text = "\n".join(lines)
        rows = sum(1 + len(line) // 170 for line in lines)
        top = 26 + 13 * rows
        width = left.width + right.width + gap
        sheet = out.new_page(width=width, height=top + max(left.height, right.height))
        sheet.insert_text((10, 17), f"RELEASED, page {o + 1}", fontsize=11, color=(0.7, 0, 0))
        sheet.insert_text((left.width + gap + 10, 17), f"UPDATED, page {n + 1}", fontsize=11, color=(0, 0.45, 0.1))
        if text:
            box = pymupdf.Rect(10, 22, width - 10, top)
            if sheet.insert_textbox(box, text, fontsize=9) < 0:
                sys.exit(f"change notes for page {n + 1} do not fit; shorten them")
        sheet.show_pdf_page(pymupdf.Rect(0, top, left.width, top + left.height), old_doc, o)
        sheet.show_pdf_page(pymupdf.Rect(left.width + gap, top, width, top + right.height), new_doc, n)
        sheet.draw_line((left.width + gap / 2, 0), (left.width + gap / 2, sheet.rect.height), color=(0.6, 0.6, 0.6))

    if not len(out):
        print("no differences: nothing written")
        return
    out.save(args.out, garbage=3, deflate=True)
    print(f"{count} text differences, {len(out)} sheets, updated pages "
          f"{sorted({n + 1 for n, _ in pairs})} -> {args.out}")


if __name__ == "__main__":
    main()
