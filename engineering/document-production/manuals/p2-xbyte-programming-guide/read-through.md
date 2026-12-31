# Read-through record: P2 Interpreters & Emulators Guide v1.1.3

The whole guide read against itself, 2026-12-30: front matter, body, tables, diagrams, programs and index. Rules:
`document-audit`, dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
guide. Every line was read by both; the first reader had seen the second's findings before the body. Claims about other
people's emulators were checked against the sources in `REF-NO-COMMIT/` and against `TECHNIQUE-MINING.md`.

## Found and fixed

| Where | Mistake |
|---|---|
| §1.2, §3.2, §3.4, §15 opener | "closing chapter" for Chapter 19 of 21; Chapter 4 given what Chapters 5 and 6 teach; handler rules given to Chapter 10; "since Part II" for Part IV sections |
| §3.5 | "if one of the first two holds" about two requirements, so the advice read backwards |
| §3.5 | a Spin2 cog refused for having 16 free longs, under a sentence that allows a 16-long table |
| §6.4 | "this loop" for emulators that cannot use its `RFBYTE` |
| §7.2 | the two 8086 programs "by different hands"; §C.6 gives one author |
| §7.3 | an exception credited to §8.9 that §8.9 does not make |
| §7.4 | the poll before a handler's work recommended, against §17.4, and without saying that the fetched instruction must be returned to |
| §7.6 | the Z80 "fits equally well"; §8.2 puts it on rung 2 |
| §7.6, §C.5 | "everything else in Appendix C" on rung 2, where three are on rung 3 |
| §8.2, Appendix C | the working 6502 not marked; the 68000 and one 8086 put on rung 2, though both jump through a table, which §7.2 calls rung 1 |
| §10.3, §11.3 heading | "already used both ways" before the second use; "16 primary plus 240" for one threshold of fifteen |
| §13.4 | "a few longs" for a loop with a 21-long pad |
| §14.4 | `COGINIT` said to start a cog with its LUT loaded |
| §15.2 | a rule credited to §4.6 that §4.6 states about size |
| §16.2, §16.3 | `reset_vector` naming code, not a vector; the one shared body without a column map |
| §16.4 | cycle timing listed among things that leave the design alone; two-stage dispatch credited to the 68000 core, it is the 65816's |
| §19.2, §19.6, §19.7 | a row one cell short; Forth words on a byte engine; MIDI System Exclusive as a one-byte shift; "five clocks" for "at least five" |
| Part VI opener, Appendix B | "everything XBYTE is built from" without `RDLUT`; `RFWORD` and `RFLONG` missing |
| §C.5, §C.9 | two `NOP`s "as §13.3 recommends", which recommends 21; the demo called production code |
| Figure 9.1 | the overhead braced over clocks 1 to 6, leaving clock 7 in neither part |
| Front matter | a cited source missing from Sources; the Rev C tag not explained; instructions said to be always bold |

## Pages looked at

Every page of the first v1.1.3 build was looked at, then every page of a test render made after the layout fixes, then
each page that a later fix changed. The faults, all fixed:

| Where | Fault |
|---|---|
| List of Figures | the numbers 11.1 and 18.1 touched their titles |
| Figure 3.1 | an arrow ran through two labels |
| Ch 5, 7, Appendix C | lines, web addresses and two headings past the right edge |
| Ch 5, 14 | a line after inline code started with a stray space |
| Ch 6, 14 | listing comments out of column |
| Ch 7, 15, 17, 19 | five lead-ins parted from what they introduce |
| Ch 7 | a page of two lines |
| §11.2, §11.4 | a page nearly half empty; a lead-in too long to stay with its listing. One paragraph split in each, no word changed |
| Ch 15 | split listings without their "continues" notes |
| §19.4 | stray underscores printed in the MIDI byte values |
| Ch 20 | instruction tables badly proportioned |
| Appendix A, Appendix B | a table cell and a column too narrow for their text |
| Appendix D | its introduction alone on a page |
| Index | entries out of order |

The two split paragraphs were read again by the second reader.

## Looked at and left

- §12.3 lets a handler call hub code and re-point the FIFO afterwards. The knowledge base says "must not". The 8080
  emulator in `REF-NO-COMMIT/P2_Space_Invaders` ships exactly this ("resume xbyte after hub call"), so the text stands.

## Record

second-reader: yes
open: 0
pages: 118
pages-viewed: 118
page-faults-open: 0
pointers: 583
file: eb7d2e4289f4f0dcdaa9b7060843eae370f81ec8bc1b23d43d7f937e98ae8579 276 manuals/p2-xbyte-programming-guide/opus-master/front-matter.md
file: 2ef57e1fa422c97236d1b2fa17fedc97f66eca846bd25127b155c79e83add572 2675 manuals/p2-xbyte-programming-guide/opus-master/xbyte-body.md
file: 059ce670e586db0b68fd4ede53855972b9c36ccf4eb14cd089f99aebcabe98cd 244 workspace/p2-xbyte-programming-guide/templates/p2kb-xbyte-diagrams.sty
file: 117cf5d83e9a4e36209e6b52202db53e3d876ea8ccef06c39ece74c98c416ba8 18 workspace/p2-xbyte-programming-guide/templates/p2kb-xbyte-local.sty
file: 2b8f9065cb7e202986cae50eaddf67ff1d403efd5f5d064bbb2aecf912563dcd 66 workspace/p2-xbyte-programming-guide/templates/p2kb-xbyte-reference.latex
