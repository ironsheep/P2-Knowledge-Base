#!/usr/bin/env python3
"""
compare-with-released.py - has this build changed substantially from the released edition?

WHY THIS EXISTS
    An update to a released document corrects it; it does not rewrite it. The new build is
    compared with the PDF readers have now, so that lost content, rewritten passages or a
    changed look are seen before the release and each one is explained.

WHAT IT REPORTS
    SIZE      pages and words; the share of the released words that is gone, and the share
              of the new words that is new
    OUTLINE   headings gone and headings added
    STYLE     page size, text edges, and the share of the text in each font, size and
              colour; pictures, and figure and table captions
    SECTIONS  the sections that changed most
    PASSAGES  every long passage removed or added, with its page and opening words.
              Text found elsewhere in the other edition is reported as moved.

    Lines marked LOOK are the ones a reader of the released edition would notice. Each is
    explained by an intended change, or it is a defect. The tool cannot judge that.

USAGE
    compare-with-released.py NEW.pdf --tag <prior release tag>
    compare-with-released.py NEW.pdf --released OLD.pdf
      --tag reads the PDF of the same path from git, because a new build overwrites it.

EXIT STATUS
    0  nothing marked LOOK
    1  something is marked LOOK
    2  could not run (never treat as unchanged)
"""

import argparse
import importlib.util
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

try:
    import pymupdf
except ImportError:
    print("ERROR: PyMuPDF is not installed; run: pip install --user pymupdf")
    sys.exit(2)

TOOLS = Path(__file__).resolve().parent
PASSAGE = 25            # words in a removed or added run worth listing
LONG_PASSAGE = 60       # words in a removed run that must be explained
SECTION_LOSS = 0.30     # share of a section's released words gone
SECTION_MIN = 40        # and at least this many words
STYLE_SHIFT = 2.0       # percentage points of the text changing font, size or colour
EDGE_SHIFT = 3          # points
SHINGLE = 6             # words in a row that identify a passage
CAPTION = re.compile(r"^(?:Figure|Table) [A-Z0-9]+[.\-]?\d*[.:]", re.M)


def word_tools():
    """words() and hunks() of make-review-pdf.py: one definition of "a changed word"."""
    spec = importlib.util.spec_from_file_location("review", TOOLS / "make-review-pdf.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def outline(doc):
    """[(page index, y from the top, title)] in reading order."""
    out = []
    for _, title, page, dest in doc.get_toc(simple=False):
        if page < 1:
            continue
        to = dest.get("to")
        # LaTeX destinations are measured from the foot of the page.
        y = doc[page - 1].rect.height - to.y if to is not None else 0
        out.append((page - 1, y, " ".join(title.split())))
    return out or large_lines(doc)


def large_lines(doc):
    """Headings of a document whose PDF has no outline: lines set larger than the body."""
    found, sizes = [], Counter()
    for number, page in enumerate(doc):
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", ()):
                text = " ".join("".join(s["text"] for s in line["spans"]).split())
                if text:
                    size = max(s["size"] for s in line["spans"])
                    sizes[round(size)] += len(text)
                    found.append((number, line["bbox"][1], text, size))
    body = sizes.most_common(1)[0][0] if sizes else 0
    return sorted((n, y, text) for n, y, text, size in found
                  if n > 0 and size > body + 1.5 and 3 < len(text) < 90)


def sections_of(words, heads):
    """The heading each word stands under, by position."""
    names, at = [], -1
    for _, page, rects in words:
        y = rects[0][1].y0
        while at + 1 < len(heads) and (heads[at + 1][0], heads[at + 1][1] - 4) <= (page, y):
            at += 1
        names.append(heads[at][2] if at >= 0 else "(before the first heading)")
    return names


def style(doc):
    fonts, sizes, colours = Counter(), Counter(), Counter()
    left, right = Counter(), Counter()
    pictures = captions = 0
    for page in doc:
        pictures += len(page.get_images())
        captions += len(CAPTION.findall(page.get_text()))
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", ()):
                for span in line["spans"]:
                    n = len(span["text"].strip())
                    if n:
                        fonts[span["font"].split("+")[-1]] += n
                        sizes[round(span["size"] * 2) / 2] += n
                        colours[f"#{span['color']:06x}"] += n
                left[round(line["bbox"][0])] += 1
                right[round(line["bbox"][2])] += 1

    def share(counter):
        total = sum(counter.values()) or 1
        return {k: 100 * v / total for k, v in counter.items()}

    return {
        "page": tuple(round(v) for v in doc[0].rect[2:]),
        "font": share(fonts), "size": share(sizes), "colour": share(colours),
        "left edge": left.most_common(1)[0][0] if left else 0,
        "right edge": right.most_common(1)[0][0] if right else 0,
        "pictures": pictures, "figure and table captions": captions,
    }


def shingles(keys):
    return {tuple(keys[i:i + SHINGLE]) for i in range(len(keys) - SHINGLE + 1)}


def is_moved(run, other):
    own = shingles(run)
    return bool(own) and len(own & other) / len(own) > 0.6


def compare(new_path, old_path):
    tools = word_tools()
    new, old = pymupdf.open(new_path), pymupdf.open(old_path)
    looks, lines = [], []

    def say(text, look=False):
        lines.append(("LOOK  " if look else "      ") + text)
        if look:
            looks.append(text)

    new_words, old_words = tools.words(new), tools.words(old)
    if not new_words or not old_words:
        print("ERROR: one of the PDFs has no readable text")
        sys.exit(2)
    new_keys, old_keys = [w[0] for w in new_words], [w[0] for w in old_words]
    new_heads, old_heads = outline(new), outline(old)
    new_in, old_in = sections_of(new_words, new_heads), sections_of(old_words, old_heads)
    new_seen, old_seen = shingles(new_keys), shingles(old_keys)

    removed, added, passages = Counter(), Counter(), []
    for a1, a2, b1, b2 in runs(old_keys, new_keys):
        for kind, i, j, keys, where, words, other, tally in (
                ("removed", a1, a2, old_keys, old_in, old_words, new_seen, removed),
                ("added", b1, b2, new_keys, new_in, new_words, old_seen, added)):
            if j <= i:
                continue
            moved = j - i >= PASSAGE and is_moved(keys[i:j], other)
            if not moved:
                for k in range(i, j):
                    tally[where[k]] += 1
            if j - i >= PASSAGE:
                passages.append(("moved" if moved else kind, kind, j - i, words[i][1] + 1,
                                 where[i], " ".join(keys[i:i + 16])))

    gone, fresh = sum(removed.values()), sum(added.values())
    say(f"SIZE      pages {old.page_count} -> {new.page_count}; words {len(old_keys)} -> {len(new_keys)}")
    say(f"          {100 * gone / len(old_keys):.1f}% of the released words are gone; "
        f"{100 * fresh / len(new_keys):.1f}% of the new edition's words are new",
        look=gone / len(old_keys) > 0.15 or new.page_count < old.page_count)

    old_titles, new_titles = Counter(h[2] for h in old_heads), Counter(h[2] for h in new_heads)
    if not old_heads:
        say("OUTLINE   no headings found in the released edition", look=True)
    else:
        lost, extra = old_titles - new_titles, new_titles - old_titles
        say(f"OUTLINE   {len(old_heads)} headings -> {len(new_heads)}; "
            f"{sum(lost.values())} gone, {sum(extra.values())} added")
        for title in lost.elements():
            say(f"          gone:  {title}", look=True)
        for title in extra.elements():
            say(f"          added: {title}")

    was, now = style(old), style(new)
    shifts = 0
    for name in ("page", "left edge", "right edge", "pictures", "figure and table captions"):
        if was[name] != now[name]:
            limit = EDGE_SHIFT if "edge" in name else 0
            serious = (name == "page"
                       or "edge" in name and abs(was[name] - now[name]) > limit
                       or name in ("pictures", "figure and table captions") and now[name] < was[name])
            say(f"STYLE     {name}: {was[name]} -> {now[name]}", look=serious)
            shifts += 1
    for name in ("font", "size", "colour"):
        # A font, size or colour that comes or goes changes the look, and so does a new
        # body style. A shifted share alone only says there is more code or less.
        body_moved = max(was[name], key=was[name].get) != max(now[name], key=now[name].get)
        for key in sorted(set(was[name]) | set(now[name]), key=str):
            before, after = was[name].get(key, 0), now[name].get(key, 0)
            came_or_went = min(before, after) == 0 and max(before, after) > 0.2
            if abs(before - after) > STYLE_SHIFT or came_or_went:
                say(f"STYLE     {name} {key}: {before:.1f}% -> {after:.1f}% of the text",
                    look=came_or_went or body_moved)
                shifts += 1
    if not shifts:
        say("STYLE     page, text edges, fonts, sizes, colours and figures as released")

    size = Counter(old_in)
    ranked = sorted(set(removed) | set(added), key=lambda s: -(removed[s] + added[s]))
    say(f"SECTIONS  {len(ranked)} of {len(set(old_in) | set(new_in))} changed; the most changed:")
    for i, name in enumerate(ranked):
        loss = removed[name] / size[name] if size[name] else 0
        serious = bool(old_heads) and removed[name] >= SECTION_MIN and loss >= SECTION_LOSS
        if i < 12 or serious:
            say(f"          {removed[name]:>5} gone ({100 * loss:.0f}%) {added[name]:>5} new   {name[:80]}",
                look=serious)

    for label in ("removed", "added", "moved"):
        chosen = sorted((p for p in passages if p[0] == label), key=lambda p: -p[2])
        if label == "moved":
            chosen = [p for p in chosen if p[1] == "added"]
        say(f"PASSAGES  {len(chosen)} {label}, {PASSAGE} words or more")
        for _, _, n, page, where, opening in chosen[:40]:
            say(f"          {n:>4} words, p{page} of the {'new' if label != 'removed' else 'released'} "
                f"edition, {where[:44]}: \"{opening} ...\"", look=label == "removed" and n >= LONG_PASSAGE)
    return lines, looks


def runs(old, new):
    """(a1, a2, b1, b2) half-open changed runs. Runs parted by one or two kept words are one."""
    with tempfile.TemporaryDirectory() as folder:
        paths = []
        for name, keys in (("old", old), ("new", new)):
            path = Path(folder) / name
            path.write_text("".join(k + "\n" for k in keys), encoding="utf-8")
            paths.append(str(path))
        r = subprocess.run(["diff", "-a", "--minimal", *paths], capture_output=True, text=True)
    if r.returncode > 1:
        print(f"ERROR: diff failed: {r.stderr[:200]}")
        sys.exit(2)
    out = []
    for line in r.stdout.splitlines():
        if not line or not line[0].isdigit():
            continue
        op = next(c for c in line if c in "acd")
        left, right = ([int(n) for n in side.split(",")] for side in line.split(op))
        a1, a2 = (left[0], left[0]) if op == "a" else (left[0] - 1, left[-1])
        b1, b2 = (right[0], right[0]) if op == "d" else (right[0] - 1, right[-1])
        if out and a1 - out[-1][1] <= 2 and b1 - out[-1][3] <= 2:
            out[-1] = (out[-1][0], a2, out[-1][2], b2)
        else:
            out.append((a1, a2, b1, b2))
    return out


def from_tag(tag, new_path):
    root = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"],
                               capture_output=True, text=True, cwd=TOOLS).stdout.strip())
    try:
        path = Path(new_path).resolve().relative_to(root)
    except ValueError:
        print("ERROR: --tag needs the new PDF at its published path; otherwise use --released")
        sys.exit(2)
    r = subprocess.run(["git", "show", f"{tag}:{path}"], capture_output=True, cwd=root)
    if r.returncode:
        print(f"ERROR: {tag} holds no {path}: {r.stderr.decode()[:150]}")
        sys.exit(2)
    handle = tempfile.NamedTemporaryFile(suffix=".pdf", delete=False)
    handle.write(r.stdout)
    handle.close()
    if Path(new_path).read_bytes() == r.stdout:
        print(f"ERROR: {path} is still the PDF released as {tag}; the new build is not in place")
        sys.exit(2)
    return handle.name


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("new")
    source = ap.add_mutually_exclusive_group(required=True)
    source.add_argument("--tag")
    source.add_argument("--released")
    args = ap.parse_args()
    for path in (args.new, args.released):
        if path and not Path(path).is_file():
            print(f"ERROR: no such file: {path}")
            return 2
    old = args.released or from_tag(args.tag, args.new)
    lines, looks = compare(args.new, old)
    print("\n".join(lines))
    print(f"\n{len(looks)} item(s) marked LOOK: explain each by an intended change."
          if looks else "\nNothing marked LOOK.")
    return 1 if looks else 0


if __name__ == "__main__":
    sys.exit(main())
