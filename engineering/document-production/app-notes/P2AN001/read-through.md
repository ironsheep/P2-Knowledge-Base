# Read-through record: P2AN001 v1.0.7

The whole note read against itself, 2026-12-30: cover, body, listings and revision history. Rules: `document-audit`,
dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
note and was not given the first reader's findings. Every line was read by both.

## Found and fixed

| Where | Mistake |
|---|---|
| Hardware, cover | one jumper wire for the whole note, where Recipe 2 ties four pins together |
| Choosing a Technique | reading above 3.3 V and hum asked as questions of sample rate |
| Recipe 5, Verify | the base build called un-averaged; it averages 64 rotations |
| When it doesn't work | a reading stuck at full scale blamed on a near-zero span, which gives a huge value instead |

## Pages looked at

Every page of the first v1.0.7 build was looked at, then every page of a test render made after the layout fixes, then
each page that a later fix changed. The faults, all fixed:

| Where | Fault |
|---|---|
| Abstract | "ask a ratiometric question:" stood at the page foot, parted from the quote it introduces |
| How It Works | one line past the right edge; "3.3 V" split between number and unit |
| End pages | the last lines of the note alone on a page of their own |

The revision table's short descriptions, shortened in the same pass, were read by both readers.

## Looked at and left

- The pin's input resistance is described here as finite and unpublished; the I/O & Smart Pins User Guide §16.8 said
  "high input impedance". The guide is the one to correct.

## Record

second-reader: yes
open: 0
pages: 23
pages-viewed: 23
page-faults-open: 0
pointers: 29
file: 73c98ba23fc41150bf378c3a4bff73ca92f0b9780a580e70a2347d0fb709dd0b 822 app-notes/P2AN001/opus-master/P2AN001.md
file: 749f27dbc7e4f9fd65be40188d8c5513853426430009499e683896ce6b4802d1 75 app-notes/P2AN001/opus-master/front-matter.md
file: 5f26d8df0c3de5116cadd065ac4cf23e8c2c4beb502c603c9f2f0d5d9099fdeb 101 workspace/P2AN001/templates/p2kb-appnote-diagrams.sty
file: 6f1190a3d73ea78d379386ab4e8ae15851b89541ffd866f96618afcdd4fccd27 32 workspace/P2AN001/templates/p2kb-appnote-local.sty
file: 64c5ec08d5085e6712a265f466817cd44b6cff83a43435faff83b55ff9cbd21f 74 workspace/P2AN001/templates/p2kb-appnote-reference.latex
