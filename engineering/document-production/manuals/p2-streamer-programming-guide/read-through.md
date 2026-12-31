# Read-through record: P2 Streamer Programming Guide v1.1.5

The whole guide read against itself, 2026-12-30: front matter, body, tables, diagrams and programs. Rules:
`document-audit`, dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
guide. Every line was read by both; the first reader had seen the second's findings before the body.

## Found and fixed

| Where | Mistake |
|---|---|
| §2.2 | "hub →" over a list that starts with two immediate paths |
| §3.2 | the +1 said to be where the *exact* ratios need it |
| Ch 4 | "Chapter 1's four questions" named for four other things |
| §4.2 | `%1111` counted twice, printed three times; `%1111_x111` in the table, `%1111_p111` in its note |
| §5.1, §6.1 | digital output said to need only DIR high; §11.0 and Appendix D also need `OUT` low |
| §8.0 | `DIRH` given to §16.1, which uses **DRVL** |
| §9.2 | P2AN002 said to work an FFT; it introduces one and names code for it |
| §10.2 | ±1 per pin without the halving §17.1 describes |
| §10.3 | RF modulation given to Chapter 10's applications; §17.2 lists it |
| §11.0 | a listing without a label ran on into its own data |
| Ch 13 | "the symbols this book uses", with several it uses left out |
| §15.2 | the visible height named as a change from §15.1; it is the same 350 lines |
| Appendix A | `b` said to serve every LUT mode; RFLONG → LUT takes its base from `S[3:0]` |
| Index | the hub FIFO is explained in the Chapter 6 opening, not in §6.1 |
| Front matter | the Rev C tag not explained; instructions said to be always bold |

## Pages looked at

Every page of the first v1.1.5 build was looked at, then every page of a test render made after the layout fixes, then
each page that a later fix changed. The faults, all fixed:

| Where | Fault |
|---|---|
| List of Figures | the numbers 10.1 and 15.1 touched their titles |
| Front pages, §15.0 | a sentence stood at the page foot, parted from the list or table it introduces |
| Figure 2.1 | the "on DAC-mode pins" label joined to nothing |
| Ch 4 | listing comments a column out of line |
| Ch 7, 9, 10, 11 | field patterns (`%1111_DDDD`, `S[19:16]`) split inside the code |
| Ch 9, Ch 15, Appendix B | lines and one heading past the right edge |
| §10.2 | "two OR four pins": an English word printed as an instruction |
| Ch 13 | labels tight under the table above; a page left half empty |
| Ch 16 | two lines of a listing alone on the next page |
| Ch 17 | a line after inline code started with a stray space |
| Appendix A | the long table numbered, with no title |
| Appendix B | columns of the symbol list shifted where a name is long; text touching the box |

The passages reworded in the same pass (§9.2 callout, §13.4 opening, §10.2 formula) were read by both readers.

## Looked at and left

- §12.0 says to compose with `|`, and some programs use `+`: §13.4 says when the two agree, and those bases are aligned.

## Record

second-reader: yes
open: 0
pages: 98
pages-viewed: 98
page-faults-open: 0
pointers: 257
file: b31fb2f157eb50c421aaf3c09a23b835568e523483eac0f945b09b8986098c4c 192 manuals/p2-streamer-programming-guide/opus-master/front-matter.md
file: 6ea730ebb50ea6382492bc764d4367d1f64bdc9546972a990bb0dd8aa0b0f748 2507 manuals/p2-streamer-programming-guide/opus-master/streamer-body.md
file: 4070009577660c93d18a55f8e6de3a80906cd05133f6ac9f5ebfaf2bcf80694a 266 workspace/p2-streamer-programming-guide/templates/p2kb-streamer-diagrams.sty
file: 3b8f4ac3202a131a39093b41c1247ba507e1903c559297f87780618f7978ff03 18 workspace/p2-streamer-programming-guide/templates/p2kb-streamer-local.sty
file: d34538c2f1a1a6a83c7a619c4fd33e2f394e4a25f74c8e80cb31f463270bff10 65 workspace/p2-streamer-programming-guide/templates/p2kb-streamer-reference.latex
