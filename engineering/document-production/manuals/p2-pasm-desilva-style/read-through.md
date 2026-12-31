# Read-through record: P2 Assembly Programming (deSilva tutorial) v3.0.11

The whole tutorial read against itself, 2026-12-30: cover, front pages, body, tables, diagrams, programs, appendix and
index. Rules: `document-audit`, dimension #16. The gate `audit-read-through.py` compares the lines at the end with the
text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
tutorial. Every line was read by both; the first reader had seen the second's findings before the body.

## Found and fixed

| Where | Mistake |
|---|---|
| Cover | the color key lists purple for CORDIC code; no listing in the book is purple |
| Preface, Further Reading | the companion reference called by two names, one of them the title of Parallax's own document |
| Ch 1 | the 15 kΩ drive credited to Chapter 14, it is in Chapter 8; 25 million clocks for 0.25 s, it is 50 million; "like SOS" for short-short-long; "omit this preamble from examples" though complete programs keep it |
| Ch 3 | an error comment saying "error" twice; bracket forms in the heading over the parenthesis forms; Chapter 4 said to teach hub execution |
| Ch 4, Ch 5 | Chapter 5 promised fixed-point trigonometry it does not have; `SUBX` listed as learned but never shown; `QDIV` "if you want exact", when both divisions are |
| Ch 6 | a condition said to govern the next instruction, it governs its own; Chapter 7 promised a square-root instruction it does not show |
| Ch 7 | the tone generator writes to a DAC pin that nothing sets up |
| Ch 8 | "Smart Events", a name used nowhere else; the light chaser on pins 56 to 63, which Chapter 2 says not to use |
| Ch 12 | "50% faster" for a loop that takes 4 clocks in place of 8 |
| Ch 13 | "the key instruction is" before two instructions |
| Ch 16 | "Video" and "I/O" manuals that do not exist |
| Appendix A | hub access called round-robin, the P1 scheme Chapter 2 contrasts with the P2; "timing tables" that are not there; "the table above" for more than one table |
| Index | the egg beater listed in Chapter 4; seven entries missing the chapter that teaches the item |
| Summaries of Ch 3, 11, 13, 14 | bullets starting in lower case |
| Instruction figure | labels said to be for jumps only; Chapter 3 uses them for data too |

## Pages looked at

Every page of the built v3.0.11 was looked at, then every page that the layout fixes changed. The faults, all fixed:

| Where | Fault |
|---|---|
| About thirty listings | the comments stood one or two columns out of line |
| Ch 1, Ch 3, Ch 14 | a line after inline code started with a stray space |
| Contents | one entry alone on its last page |
| Long headings | split with a hyphen, or stretched |
| Instruction figure (Ch 3), `WRPIN` figure (Ch 14) | captions touched; fields drawn out of proportion and cut off |
| Ch 4 | a list item split over the page foot |
| Ch 15 | Table 15.1 had a number and no title; a lead-in parted from its listing |
| Callouts | tables tight under the text |

The second build was then checked page by page, with the gate `audit-pdf-page-faults.py` and by eye, and test renders
were made until none was left:

| Where | Fault |
|---|---|
| Ch 16, the robot listing | no "continues on next page" note on its middle page |
| Listings of a few lines over a page | one or two lines alone on the next page |
| Ch 7, Ch 8, Ch 15, Ch 16 | pages less than half full, because a Medicine Cabinet or a listing was moved whole |
| Ch 15 | the heading "Medicine Cabinet" parted from its box; Event Modes alone on a page |
| Ch 7, Ch 8 | the closing line of a Medicine Cabinet alone on the next page |

For the Ch 15 page, "Smart Pin Events" and "Pin Edge Events" moved ahead of the interrupt constants. The passages changed
for these were read again by both readers.

## Looked at and left

- The storyteller's "15 years of Propeller programming" (Ch 11) and first P2 project (Epilogue) belong to the voice.
- The last bullet of the CT timer list starts a page (Ch 15).
- Ch 1 blinks pin 56 although Edge 32MB boards use 38 and 39: its first sidetrack says so.

## Record

second-reader: yes
open: 0
pages: 174
pages-viewed: 174
page-faults-open: 0
pointers: 82
file: 7ee6cb5104c2aa2a5c5a8977c664115319fd13d0eb9abd5ac2f18c562e4c2fe1 6489 manuals/p2-pasm-desilva-style/opus-master/COMPLETE-OPUS-MASTER.md
file: 1bf0c19571918be40a3cce71e046ef380b1db663bdb781d7de9b9b3d2a9c1b93 438 workspace/p2-pasm-desilva-style/templates/p2kb-desilva-diagrams.sty
file: eac4c6810eaa0921e9f0647658e24361f4da353000b93d1d5f6444c750137331 139 workspace/p2-pasm-desilva-style/templates/p2kb-desilva-local.sty
file: 36a03338a449de8e34de08cb85be0df61a53e37e4e21a30f3a20755eb612b0c6 73 workspace/p2-pasm-desilva-style/templates/p2kb-desilva.latex
