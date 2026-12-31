# Read-through record: P2AN007 v1.0.5

The whole note read against itself, 2026-12-30: cover, body, listings and revision history. Rules: `document-audit`,
dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
note and was not given the first reader's findings. Every line was read by both.

## Found and fixed

| Where | Mistake |
|---|---|
| Abstract | "answers both" after one question |
| Cover | four ways to share records between cogs; the abstract counts three and a facility |
| Resources | "cogs" that are tasks in one cog; the note said to implement every choice in the Architect's Guide |
| References | four contracts said to be implemented here; two are |

## Pages looked at

Every page of the first v1.0.5 build was looked at, then every page of the test renders made after the layout fixes. The
faults, all fixed:

| Where | Fault |
|---|---|
| Recipes R2, R3, R6 | a line after inline code started with a stray space |
| Recipes R1, R5, Pitfalls | names split inside the code (`staged.` / `opcode`, `^` / `structName`) |
| The Idea | half a page left empty before How It Works |
| Recipe R5 | only the file name of the listing went over to the next page |

One sentence was reworded in the same pass (Recipe R5, the read-modify-write of `staged.opcode`) and read by both readers.

## Looked at and left

- Nothing else was raised. Recipe R3's predicted timeline was worked out again by hand.

## Record

second-reader: yes
open: 0
pages: 19
pages-viewed: 19
page-faults-open: 0
pointers: 5
file: 6aa604954efbc73ceb32e9bfa9ba4494a48e58b43cc92d1f99b92c04b9b2d691 595 app-notes/P2AN007/opus-master/P2AN007.md
file: e829c23e08a6724955205903494b8477b6b18da9ba0aee593d9a449b23652261 75 app-notes/P2AN007/opus-master/front-matter.md
file: 5f26d8df0c3de5116cadd065ac4cf23e8c2c4beb502c603c9f2f0d5d9099fdeb 101 workspace/P2AN007/templates/p2kb-appnote-diagrams.sty
file: 6f1190a3d73ea78d379386ab4e8ae15851b89541ffd866f96618afcdd4fccd27 32 workspace/P2AN007/templates/p2kb-appnote-local.sty
file: 64c5ec08d5085e6712a265f466817cd44b6cff83a43435faff83b55ff9cbd21f 74 workspace/P2AN007/templates/p2kb-appnote-reference.latex
