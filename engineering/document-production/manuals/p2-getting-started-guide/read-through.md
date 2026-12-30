# Read-through record: Getting Started with the Propeller 2 v1.0.5

The whole guide read against itself, 2026-12-30: front matter, body, listings and tables. Rules: `document-audit`,
dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
guide and was not given the first reader's findings. Every line was read by both.

## Found and fixed

| Where | Mistake |
|---|---|
| Ch 2, Ch 3 | the two serial examples used raw numbers; the Conventions promise named constants |
| Ch 2 | "six blocks" for six kinds of block; every program said to need a `PUB`, and an all-PASM2 program has none |
| Ch 3 | the `PUB`/`PRI` split called the run-time model; it is about visibility |
| Ch 3 | locks said to work "just as they did on the P1"; the P2 has 16 and takes them in another way |
| Front matter, Ch 1-3, Where to Next | the P2 Assembly Language Reference Manual and P2 Assembly Programming called by other titles |

## Looked at and left

- Chapter 1, "the first place we've met where a cog may have to wait": the section before it mentions the wait only to
  say that it is explained here.

## Record

second-reader: yes
open: 0
pointers: 37
file: acbdc919ea42b445615d2f1248312000c4bf520bf96f306881d7b6effae4adb2 135 manuals/p2-getting-started-guide/opus-master/front-matter.md
file: dbf8a87a9760c04c3cbd9b774730ee1e27834c11b289f58f8ddb5ca1eec83972 870 manuals/p2-getting-started-guide/opus-master/getting-started-body.md
file: 5936b95e276376d3ef8ef4d5c4c6dce8209b93058f820d7b02c3c840995be458 187 workspace/p2-getting-started-guide/templates/p2kb-getting-started-diagrams.sty
