# Read-through record: P2 Single-Step Debugger Manual v1.0.3

The whole manual read against itself, 2026-12-30: front matter, body, listings, tables, figures and their markers.
Rules: `document-audit`, dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
manual and was not given the first reader's findings. Every line was read by both.

## Found and fixed

| Where | Mistake |
|---|---|
| Ch 1, 3, 7, 8 | the heat maps said to show reads and writes; they show recent changes only (PNut's design, in `REF-NO-COMMIT/`) |
| Ch 3, Pass 3 figure | marker 17 on the ASCII column, not on the hub heat map |
| Ch 1, Ch 7 | smart-pin "configuration and state"; the window shows `RQPIN` results only |
| Ch 2 | "three ways place a breakpoint in your code"; two do |
| Ch 3, Pass 1 table | B called a toggle; the hint bar called empty until you hover, and said to describe every region |
| Ch 3 | "stacked" columns that sit side by side; "only configured pins" for pins with DIR set; right-click without its effect on DEBUG; "SFR" used later and never explained |
| Ch 5 | five Ctrl combinations "reach the hub-navigation commands"; one is run/stop. Ctrl+PgUp said to do nothing |
| Ch 5 | Go left out of the regions that read the button; the unmodified hub step called the coarse one |
| Ch 6 | "that rule" with no rule before it; a pointer to Chapter 8 for something Chapter 8 does not cover |
| Ch 7 | "the disassembly indicates call depth"; it does not |
| Ch 8 | the download said to stop `main`; the `DEBUG` does. Interrupt breakpoints set by left-click, which clears MAIN |
| Appendix A | five of seven rows did not agree with the release notes in the Spin2 documentation v55 |

## Pages looked at

Every page of the first v1.0.3 build was looked at, then every page of a test render made after the layout fixes, then
each page that a later fix changed. The faults, all fixed:

| Where | Fault |
|---|---|
| Cover | the first chapter title touched the second column of the box |
| List of Figures | the numbers 3.10 to 3.12 touched their titles |
| Ch 1 | "Three present it:" stood at the page foot, parted from its list |
| Ch 2, Ch 4, Ch 5 | names split inside inline code; a line after inline code started with a stray space |
| Ch 2 | one listing comment a column out of line |
| Ch 3 | two section headings hyphenated |
| Ch 6 | a plain output box wider than the text and tight under it |
| Ch 5, Ch 7 | tables parted from the sentence that introduces them, and pages left half empty |
| Ch 10 | a line starting with a comma |

The sentences reworded in the same pass (Ch 7, the two banks of I/O pins, among them) were read by both readers.

## Looked at and left

- The first page of Ch 7 ends early: the register figure after it is one piece and needs a page of its own.

- Chapter 5's note on how `Ctrl+K` and `Ctrl+L` differ from PNut, beside Chapter 1's promise not to catalogue
  differences between hosts. The note says itself that it is a single deliberate exception.

## Record

second-reader: yes
open: 0
pages: 46
pages-viewed: 46
page-faults-open: 0
pointers: 48
file: 1b12b36f210e3b6776f1694d1a9e98de55d95035d0ec66d1bf40fdfc141eb681 1321 manuals/p2-single-step-debugger-manual/opus-master/P2-Single-Step-Debugger-Manual.md
file: e74a66d48173230bb6782c5bbc913b0bae832124a3cf14656c6a9c0c0279f7ec 104 manuals/p2-single-step-debugger-manual/opus-master/front-matter.md
file: 1c7b9dcaa7c40ba9a31bfebf5dd8a844b29020e33c168a166cf124bcd9570fdf 128 workspace/p2-single-step-debugger-manual/templates/p2kb-ssdbg-regions.sty
file: dd34cac012c850094f3092544983e1313c972974c19b6ebc9279d7d88973f839 65 workspace/p2-single-step-debugger-manual/templates/p2kb-ssdbg.latex
