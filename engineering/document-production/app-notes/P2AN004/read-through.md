# Read-through record: P2AN004 v1.0.5

The whole note read against itself, 2026-12-30: cover, body, listings, figures and revision history. Rules:
`document-audit`, dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
note and was not given the first reader's findings. Every line was read by both.

## Found and fixed

| Where | Mistake |
|---|---|
| How It Works, Pitfalls | the guide's reciprocal counting placed in §15.3 only; §15.4 is where it is worked through |
| Going Further | every recipe said to adapt by constants alone; R3 needs a second pin, R2 prints fixed labels |
| Recipe R3, pitfall | "the routing constant" after naming the one that reaches the next pin only |

## Pages looked at

Every page of the first v1.0.5 build was looked at, then every page of a test render made after the layout fixes; the
last render has the same pages. The faults, all fixed:

| Where | Fault |
|---|---|
| Figure 2 | the OUT label touched the sensor's name |
| Recipe R2 | one listing comment a column out of line |
| Recipe R3 | "two jumpers and no encoder:" stood at the page foot, parted from its listing |
| Resources | a file name past the right edge and split before `.spin2` |

## Looked at and left

- Going Further gives registers `$000`-`$11F` for a reader's own interrupt routine; the published object it names uses
  others. The text speaks only of code you write.

## Record

second-reader: yes
open: 0
pages: 18
pages-viewed: 18
page-faults-open: 0
pointers: 11
file: fb28d1749636d0a774a7bd9853068111b8d3a1928aa49f3779cdab689c59aed6 536 app-notes/P2AN004/opus-master/P2AN004.md
file: 827a7558844ef67743b72398ea66d4fe5bfca3f645dd3edbad53008356d1c4a4 72 app-notes/P2AN004/opus-master/front-matter.md
file: 5f26d8df0c3de5116cadd065ac4cf23e8c2c4beb502c603c9f2f0d5d9099fdeb 101 workspace/P2AN004/templates/p2kb-appnote-diagrams.sty
file: 6f1190a3d73ea78d379386ab4e8ae15851b89541ffd866f96618afcdd4fccd27 32 workspace/P2AN004/templates/p2kb-appnote-local.sty
file: 64c5ec08d5085e6712a265f466817cd44b6cff83a43435faff83b55ff9cbd21f 74 workspace/P2AN004/templates/p2kb-appnote-reference.latex
