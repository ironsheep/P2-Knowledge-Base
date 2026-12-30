# Read-through record: The P2 Architect's Guide v1.1.3

The whole guide read against itself, 2026-12-30: front matter, body, figure text. Rules: `document-audit`, dimension #16.
The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
guide and was not given the first reader's findings. Each read every line of the three files.

## Found and fixed

| Where | Mistake |
|---|---|
| Ch 1 | "The first real one" named nothing |
| Ch 2 | three hard questions said to be raised in Part I, which does not raise them |
| Part II intro | one worked application promised; there are two |
| Ch 3, 5, 6, 7 | a cog called a core, against the guide's own Conventions |
| P1 notes | two of three without the label the Conventions promise |
| Ch 5, Force 1 | pointed to Force 3 for moving a resource off a cog; the smart pins do that |
| Ch 5, planes | "inverse order" said the opposite of what was meant |
| Ch 5, Force 3 | "a third situation" with no first or second; pointed to a pattern library that is not published |
| Ch 7 | judging tools "from the last section" (Chapter 6); as-built audit "at the end of this chapter" (its first section) |
| Ch 7 | forces called orthogonal, though the guide shows them colliding |
| Ch 7, Steps 1 and 3 | three signals called three pins; the third cog of the budget never assigned |
| Ch 7, second application | a cog justified by determinism called an example of Force 1, which is ownership |
| Ch 12 | the six-axis arm "of the last chapter" (Chapter 8) |
| Ch 14 | a vision system "already met" that appears nowhere |
| Appendix B, glossary | concerns C1–C5 called forces; "latency tiers" and "request/response" that the guide never teaches; a name for Force 4 the text never uses; two entries out of order |
| Where to Next | called the guide the orientation layer, which the Preface says it is not |
| Throughout | two manuals under titles they are not published under |

## Looked at and left

Style, not mistakes, in text already approved: "back-pressure" in two related senses, "egg-beater" (from *Getting
Started*), "about eight" pins, the PWM-chip passage told in both Chapters 12 and 13, "anti-corruption edge" in Figure 7.1.

## Record

second-reader: yes
open: 0
pointers: 192
file: 7cec12235bf1e06d46c53f77852f5031f7478d192fe0a89aacc82d694bf48230 1811 manuals/p2-architect-guide/opus-master/architect-guide-body.md
file: 8960e7274c62208e1248ecf61dcdcffe81ed8aa491d1a9132a7d700bd0d54b41 160 manuals/p2-architect-guide/opus-master/front-matter.md
file: 37c4f60c2f63fb08851f8a8dbb94f1891029178f44b9232545155226e650a623 264 workspace/p2-architect-guide/templates/p2kb-architect-diagrams.sty
