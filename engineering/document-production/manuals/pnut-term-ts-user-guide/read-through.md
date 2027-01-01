# Read-through record: PNut-Term-TS User Guide v1.0.2

The whole guide read against itself, 2026-12-30: front matter, body, tables, diagrams and screenshots. Rules:
`document-audit`, dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
guide and was not given the first reader's findings. Every line was read by both. `pnut-term-ts` is not installed in the
container, so behavior was checked against the program's own notes in `REF-NO-COMMIT/`.

## Found and fixed

| Where | Mistake |
|---|---|
| Ch 4 | settings said to be in Part 4; they are in Chapter 10 |
| Ch 5 | Chapter 11 named for a transport strip it does not describe; a sentence that put the output "at the end of this chapter" |
| Ch 6 | "one-line summary" for summaries of several lines; the up-arrow switch named in Troubleshooting only |
| Ch 8 | the cog logger and the debugger listed among windows that a display directive opens |
| Ch 8 | windows said to fill "row by row"; the figure and `WINDOW-LAYOUT-FEED.md` §5 say otherwise. The five-column facts stated for every screen; the wrong columns said to run off a 1920-wide screen |
| Ch 8, Figure 8.2 | one TERM readout in the caption, two in the picture |
| Ch 10 | an order "for several devices" with a step for exactly one |
| Ch 11 | `Ctrl+P` printed as the shortcut of Open Recording, against the menu table; it is a second way to the same file chooser (`User-Guide-FEED.md`, Playback) |
| Ch 12, 13, 15 | the headless reader assumed to have read Part 2; exit code 0 said not to be about the shutdown; "one more member" for a table that keeps its size |
| Ch 18, 19 | `-b` advice wrong for a program that sends serial text with its own code; "each tool has" a forum thread |

## Pages looked at

Every page of the first v1.0.2 build was looked at, then every page of a test render made after the layout fixes, then
each page that a later fix changed. The faults, all fixed:

| Where | Fault |
|---|---|
| Contents | three lines alone on a last page |
| List of Figures | the numbers 10.1, 10.2 and 15.1 touched their titles; long captions printed whole |
| Figures 1.1 and 15.1 | the curved arrow ran through its label |
| Ch 2, Resources | a heading and a line past the right edge |
| Ch 5, Ch 6 | plain output boxes wider than the text and tight under it; one heading stretched across the line |
| Figure 8.1 | the right-hand cells touched the screen frame, and so did the note under it |
| Ch 15 | an option split after its `--` |
| Ch 16 | the option table numbered, with no title; two example comments out of line |
| Ch 18 | a line after inline code started with a stray space |
| Copyright page, Ch 2 | a paragraph's last line held only the end of a hyphenated word ("cense.", "erywhere.") |
| Ch 10, 16, 18 | a table cell's second line started with its separator; "6)" and "5)." stood alone on a line, parted from "Chapter" |
| Ch 1, 6 | PNut-Term-TS split at its hyphens, three times |
| Ch 6, 8, 18 | "10)", "4" and "6)" at a line's start, parted from "Chapter" and "code" |
| Ch 13, copyright page | "ter 12." and "tions, LLC." as a paragraph's last line |
| Ch 17, 18 | a line that started with "/", and one that started with an arrow |
| Ch 2, 6, 11, 14, 15 | a line that started with a dash |
| Ch 10, 16 | command options printed left of their column |
| Ch 14, 17 | two small tables in larger type than the others |
| Ch 12 | the text of two code boxes indented two characters more than in the others |
| List of Figures | entry 9.1 stretched over two lines; four entries ended in a full stop |
| Copyright page, Ch 19 | the license address not in the font of the other addresses; the colon of each address in another font |
| Ch 2, 5, 6, 10 | eight British spellings in an American text |
| Figures 1.1 and 15.1 | boxes of unequal height in one row, their text at different heights; "you" and "your" tight under the top edge |
| Ch 1, 18 | "VS Code" and "P2 Edge Module" split over two lines |
| Ch 6 | two comments in one code box out of line by a character |
| Ch 1, 2 | two stretched lines |
| Ch 8, 10, 15, 19 | "debug logger" in lower case; "tool chain", "tool-chain" and "toolchain" mixed; ranges spaced in one table and closed in the next |

Four short sentences changed by a word or two so that their lines are not stretched: the copyright line ("itself"), the
last paragraph before Figure 1.1 ("tools", "and"), "What the name tells you" (without "written") and the last of "Three ways
to stop" ("also"). No other sentence was reworded for these.

The rows from "Ch 1, 6" on were found on the returned second v1.0.2 build, 2026-12-31, by a fresh reader of the pages
who was not told what had been fixed. The session that made the corrections had viewed the same pages and passed them.
The last five rows came from another fresh reader, of the test render made after those fixes.

The note in Figure 8.1 and the two rows before "Ch 1, 6" were found on the returned first v1.0.2 build, 2026-12-31. The record had
listed the note as fixed when only the cells had been moved. `audit-pdf-page-faults.py` now measures a
label against a frame, a split product name, a number parted from its word and a separator at a line's start, and lists
the word ends.

## Looked at and left

- The Logging light is lit in Figure 5.1 while the log reads "No file": the picture shows the program as it is.
- The blue Spin2 box in Chapter 6 indents its text further than the gray boxes: that is the shared design of Spin2 and
  PASM2 boxes in every manual, which leaves room for line numbers.
- "Three ways to stop" ends short of the page foot because the exit-code table moves whole to the next page.
- The terminal area is light blue in two screenshots: the default is stated in Chapter 7 and shown in Chapter 10.

## Record

second-reader: yes
second-page-reader: yes
open: 0
pages: 46
pages-viewed: 46
page-faults-open: 0
pointers: 110
file: 725daffea0f8d3207efb8c3cb3e4fc9e3ed258e1e7daf78d1f6cf2fbb0de3751 108 manuals/pnut-term-ts-user-guide/opus-master/CHANGELOG-0.x-development.md
file: 26886d89db2b4cc3180ab8955afb4b394f98ae6848d8392cb598368172048219 126 manuals/pnut-term-ts-user-guide/opus-master/front-matter.md
file: b073a44cedabd84ceda5a0bec62ccce16d11fd7cf5a632c5467708b19ba9b32e 1613 manuals/pnut-term-ts-user-guide/opus-master/pnut-term-ts-body.md
file: 31bba7cc2b536778a758d96faa8c69d5aa57a7463371f1344a76554ad9f5412a 100 workspace/pnut-term-ts-user-guide/templates/p2kb-pnut-term-ts.latex
