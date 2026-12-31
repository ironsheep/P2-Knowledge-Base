# Read-through record: P2AN006 v1.0.3

The whole note read against itself, 2026-12-30: cover, body, listings and revision history. Rules: `document-audit`,
dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
note and was not given the first reader's findings. Every line was read by both.

Read again 2026-12-31, after the release check found mistakes in the built PDF: by the releasing session, and whole by a
fresh agent that had not seen the note and was not given the findings.

## Found and fixed

| Where | Mistake |
|---|---|
| How to size a stack | the note said to begin at 128 longs; R1 and R3 begin at 64 |
| How It Works | every stack method said to take two arguments; the utility has one more that takes four |
| Cover, subtitle | "before it corrupts memory": the guard is polled, so memory can be overwritten first |
| Cover, subtitle | "exactly the stack it needs": the note adds headroom |
| Recipe R1, Use it when | an error "instead of distant corruption": the same promise as the subtitle |
| How to size a stack | the layout table left out what `CASE` and `REPEAT` hold |
| Going Further | the compile-out advice left the utility's `OBJ` line, so 336 bytes stayed in the program |
| Pitfalls & Notes | a full reading was given two causes; an exact fit is a third |

## Pages looked at

Every page of the first v1.0.3 build was looked at, then every page of the test renders made after the layout fixes. The
faults, all fixed:

| Where | Fault |
|---|---|
| The Idea, Going Further | two lines ran past the right edge |
| Recipe R3 | a line after inline code started with a stray space |
| Going Further | `pnut-ts -d` split at its first hyphen |
| Cover box | "message" split over two lines, one syllable alone on the last |

All 16 pages of the test render `P2AN006-look-v6` were looked at on 2026-12-31.

## Looked at and left

- Recipes R3 and R4: the listing breaks over the page just after `OBJ`, and just before the last constant.
- Nothing else was raised. Every predicted stack depth was added up again by hand.

## Record

second-reader: yes
open: 0
pages: 16
pages-viewed: 16
page-faults-open: 0
pointers: 6
file: e75837303cbbb5d38bb1fb33e73c6f609e84ad2bef5b10a1e040bf38bf35ebd1 482 app-notes/P2AN006/opus-master/P2AN006.md
file: a524107b0da2fecfbfe9d1c03d613e97a8a20aed578c5f507fcef569e3dc5141 70 app-notes/P2AN006/opus-master/front-matter.md
file: 5f26d8df0c3de5116cadd065ac4cf23e8c2c4beb502c603c9f2f0d5d9099fdeb 101 workspace/P2AN006/templates/p2kb-appnote-diagrams.sty
file: 6f1190a3d73ea78d379386ab4e8ae15851b89541ffd866f96618afcdd4fccd27 32 workspace/P2AN006/templates/p2kb-appnote-local.sty
file: 64c5ec08d5085e6712a265f466817cd44b6cff83a43435faff83b55ff9cbd21f 74 workspace/P2AN006/templates/p2kb-appnote-reference.latex
