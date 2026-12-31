# Read-through record: P2AN005 v1.0.3

The whole note read against itself, 2026-12-30: cover, body, listings and revision history. Rules: `document-audit`,
dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
note and was not given the first reader's findings. Every line was read by both.

## Found and fixed

| Where | Mistake |
|---|---|
| | none found by either reader; every predicted result was worked out again by hand |

## Pages looked at

Every page of the first v1.0.3 build was looked at, then every page of the test renders made after the layout fixes. The
faults, all fixed:

| Where | Fault |
|---|---|
| How It Works | "A few behaviors are worth knowing" stood at the page foot, parted from its list |
| Recipe R1 | "falls into the first copy itself:" parted from its listing; a line after inline code started with a stray space |
| Revision History | the opening sentence parted from its table |

## Looked at and left

- The task table fills registers `$100`-`$11F`, inside the range P2AN004 offers for an interrupt routine. The two meet
  only in a cog that runs both, and this note already says to keep inline PASM below `$100` there.

## Record

second-reader: yes
open: 0
pages: 14
pages-viewed: 14
page-faults-open: 0
pointers: 4
file: 29804dbc1751fb1c55d7212415dcc55ae8d9db21f91170939f210a4e4c39684f 437 app-notes/P2AN005/opus-master/P2AN005.md
file: ca1071c4fbb577140906e17c1299cd5eec058d10cfcf8e1467f4a841bee732bc 73 app-notes/P2AN005/opus-master/front-matter.md
file: 5f26d8df0c3de5116cadd065ac4cf23e8c2c4beb502c603c9f2f0d5d9099fdeb 101 workspace/P2AN005/templates/p2kb-appnote-diagrams.sty
file: 6f1190a3d73ea78d379386ab4e8ae15851b89541ffd866f96618afcdd4fccd27 32 workspace/P2AN005/templates/p2kb-appnote-local.sty
file: 64c5ec08d5085e6712a265f466817cd44b6cff83a43435faff83b55ff9cbd21f 74 workspace/P2AN005/templates/p2kb-appnote-reference.latex
