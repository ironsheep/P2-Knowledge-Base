# Read-through record: P2AN002 v1.0.6

The whole note read against itself, 2026-12-30: cover, body, listings and revision history. Rules: `document-audit`,
dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
note and was not given the first reader's findings. Every line was read by both.

## Found and fixed

| Where | Mistake |
|---|---|
| Prerequisites, Acknowledgments | "the capstone", a section the note calls The Ceiling; its code said to be in this note |
| Recipe 6, tip | "Give eight" operations, for "Issue eight" |
| See It Work | every inexact result put within a count or two; Pitfalls says QEXP can be further out |
| Pitfalls | at most seven operations when pipelining, against the eight of the continuous stream |
| References | the heading was missing, so the sources ran on from Resources |

## Pages looked at

Every page of the first v1.0.6 build was looked at, then every page of the test render made after the layout fixes. The
faults, all fixed:

| Where | Fault |
|---|---|
| Recipe 5 | `sqrt(a*a + b*b)` split inside `b*b` |
| Recipe 6 | "CORDIC transform:" stood at the page foot, parted from its listing; "Three things break the pace:" parted from its list |
| See It Work | a line after inline code started with a stray space |

## Looked at and left

- Recipe 6 calls setting an index between the two loops harmless; its listing says to put nothing there. The comment
  is the rule for the reader's own changes and the text gives its limit.

## Record

second-reader: yes
open: 0
pages: 17
pages-viewed: 17
page-faults-open: 0
pointers: 7
file: a3242297bf2e17b5945893ff9f03764ee1dd3462ccda9e5072b009649565a798 479 app-notes/P2AN002/opus-master/P2AN002.md
file: 93111978066d08c41bd3f91697cba4e5b5fe5138d2aca70b7b44b1f60c153327 75 app-notes/P2AN002/opus-master/front-matter.md
file: 5f26d8df0c3de5116cadd065ac4cf23e8c2c4beb502c603c9f2f0d5d9099fdeb 101 workspace/P2AN002/templates/p2kb-appnote-diagrams.sty
file: 6f1190a3d73ea78d379386ab4e8ae15851b89541ffd866f96618afcdd4fccd27 32 workspace/P2AN002/templates/p2kb-appnote-local.sty
file: 64c5ec08d5085e6712a265f466817cd44b6cff83a43435faff83b55ff9cbd21f 74 workspace/P2AN002/templates/p2kb-appnote-reference.latex
