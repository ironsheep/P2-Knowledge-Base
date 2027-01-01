# What counts as a page fault

One standard for every manual, guide and app note. Preparation (`prepare-manual` Step 4), the second reader of the
pages, and the release all judge by it. A fault is fixed before anything is staged, whether or not the last edition had it.

## Always a fault

Measured by `audit-pdf-page-faults.py`, which lists each kind and stops the document: a missing "continues" note, a
stray space at the start of a line, a lead-in or heading alone at a page foot, a hyphenated heading, a caption with no
title, text past the edge, a rule through text, a name split over two lines (a product name at its hyphens included), a
number parted from its word ("Chapter" at one line's end and "6)" on the next), a line of text that starts with a
separator (`/`, `→`, `·`) that belongs to the line before, a short page inside a chapter, one or two
lines of a listing or one line of a callout alone on a page, a table or listing tight against the text above it, a
figure label against a frame.

Seen only by looking, so every page is viewed and every figure is viewed enlarged:

- in a figure: labels or boxes that overlap, touch, or are cut off; an arrow or line through a label; an arrow that
  ends at the wrong thing; cells or gaps that should match and do not
- a bracket or full stop parted from its word
- in a list of figures or tables: an entry too long for its line, or some entries ending in a full stop and others not
- a code box whose text is indented further than in the document's other boxes of the same color, or comments in one box
  that are out of line with each other
- a product name of several words split over two lines ("VS / Code", "P2 / Edge Module")
- in a diagram: boxes in one row of unequal height, or their text at different heights
- one term written in two ways ("toolchain" and "tool chain", "Debug Logger" and "debug logger")
- British and American spellings mixed in one document (American is the house spelling)
- words stretched far apart across a line, or squeezed together
- a table that is hard to read: narrow columns, text run together, columns out of line
- a picture that is blurred, cut off, or does not show what its caption says
- markup printed as text, a missing character, an empty cell that should hold something
- one kind of element styled in two ways in the same document

## Not a fault

- ordinary hyphenation inside a paragraph
- punctuation that hangs a point or two into the right margin (the house style does this on purpose)
- white space at the end of a chapter
- the wider left margin in the blue Spin2 and green PASM2 boxes (shared design: room for line numbers)
- `debug()` printed as `DEBUG()` in running text (house style)
- a listing or table that runs over a page with its "continues" notes and at least three lines on each side

## Waiting for Stephen's ruling

Until he rules, each is treated as a fault in the document being prepared.

| Kind | Example |
|---|---|
| a paragraph's last line holds only the end of a hyphenated word (`WORD-TAIL`, printed but not stopped) | "the MIT Li- / cense." |
| a word hyphenated over a page turn | "pub-" at a page foot, "lishing" overleaf |
| a listing that starts with three lines or fewer at a page foot, with its "continues" note | |
| a last page of a chapter with only a line or two, or one short callout | |

## A new kind

When a fault is found that is not here, add it here and, if it can be measured, to `audit-pdf-page-faults.py`. Then look
for that kind in every other document at once, not one manual at a time.
