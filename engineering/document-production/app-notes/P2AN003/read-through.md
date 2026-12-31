# Read-through record: P2AN003 v1.0.4

The whole note read against itself, 2026-12-30: cover, body, listings and revision history. Rules: `document-audit`,
dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
note and was not given the first reader's findings. Every line was read by both.

## Found and fixed

| Where | Mistake |
|---|---|
| Choosing a Technique | every recipe said to use the phase accumulator; Recipes 3 and 4 do not |
| Recipes 1 and 2, listings | "IOSP", an abbreviation the note never explains (comment, also in the example files) |
| Recipe 1, Verify | a sentence that did not hold together, about DEBUG |
| Recipe 3, listing | "An 8-bit DAC level is $100 apart from the next" (comment, also in the example file) |
| Recipe 4, pitfall | changing the period needs each sample rescaled, which was not said |
| Going Further | "monotonic" for a tone of one pitch |
| See It Work, Pitfalls | "Tier-0", a term the note never explains |
| See It Work | the merge with P2AN001 left out the scope method and the mailbox its loop needs |
| Pitfalls | a "but" with nothing to contrast; a period "bounded" with no clear subject |

## Pages looked at

Every page of the first v1.0.4 build was looked at, then every page of the test renders made after the layout fixes. The
faults, all fixed:

| Where | Fault |
|---|---|
| Overview | "So the mental model is:" stood at the page foot, parted from the quote it introduces |
| Recipe 4 | only the file name of the listing went over to the next page |

One sentence was reworded in the same pass (Recipe 3, the tone that random dither does not add) and read by both readers.

## Looked at and left

- The cover says any P2 board and the hardware list says Edge or Eval. Both are true.
- Page 13 (Recipe 5, seen again on the release build, 2026-12-31): the listing starts with two code lines at the page
  foot and its "continues" note, then goes on over three pages. A listing of about 130 lines has to be split, and the
  first lines are complete in themselves. Moving them over would only leave the page foot empty.

## Record

second-reader: yes
open: 0
pages: 21
pages-viewed: 21
page-faults-open: 0
pointers: 30
file: a0195a3d81070f33deb8d60c1604a2922bf00bebe620efbab5516309ca594fdc 688 app-notes/P2AN003/opus-master/P2AN003.md
file: 095367852d26c2d3b6fa9d117c325e33545398b48f07c9277b18380eb6e78006 75 app-notes/P2AN003/opus-master/front-matter.md
file: 5f26d8df0c3de5116cadd065ac4cf23e8c2c4beb502c603c9f2f0d5d9099fdeb 101 workspace/P2AN003/templates/p2kb-appnote-diagrams.sty
file: 6f1190a3d73ea78d379386ab4e8ae15851b89541ffd866f96618afcdd4fccd27 32 workspace/P2AN003/templates/p2kb-appnote-local.sty
file: 64c5ec08d5085e6712a265f466817cd44b6cff83a43435faff83b55ff9cbd21f 74 workspace/P2AN003/templates/p2kb-appnote-reference.latex
