# Closeout — Ingestion completion and Parallax-document conflicts

Retrospective: `engineering/history/sprints/2026-12-01-INGESTION-COMPLETION-AND-PARALLAX-CONFLICTS-Retrospective.md`

**Plan:** `engineering/history/sprints/INGESTION-COMPLETION-AND-PARALLAX-CONFLICTS-SPRINT-PLAN.md` (archived with
this closeout; opened 2026-11-25, Planning Gate met 2026-11-25, set re-cut and SET READY 2026-11-27).
**Sprint range:** `042e86e0..332296b8` (42 commits), plus the follow-up «#521» (`a1494af7`, `93668282`,
`833e4deb`, `b5c29266`, `bdfc5143`), which Stephen authorized after the close.
**Close record:** `INGESTION-COMPLETION-SPRINT-CLOSE-2026-12-01.md` (archived beside the plan): one row per
record the sprint touched, each re-checked by the arbiter, and every OPEN row resolved. This closeout audits the
plan's commitments; the close record audits the artifacts. Read them together.
**Closed:** 2026-12-01.

## 1. Cross-reference table reconciled

The plan's § Tasks table has 25 rows over plan sections §3, §4 (×2), §5, §6, §7.1–§7.6, §8 (×2), §9, §10 (×4),
§11, §12 (×2), §13, §14 + Blast Radius, §15 (×2). Every numbered work section (§3–§15) has a row; §1 (order and
dispatch) and §2 (entry state) are process sections with no deliverable. Every task in the table maps to a real
section. Nine tasks were superseded by dated revision lines, each naming its live replacement (plan § Tasks,
"Superseded 2026-11-25"). **No mismatch.**

## 2. Commitments, section by section

Every task is completed on the board with its close line. «#504» and «#511» write it as `CLOSED 2026-11-30`
without the colon; the content is the same. The evidence column cites the commit; the close record's row numbers
give the file-level checks.

| Plan § | Commitment | Task | Commit | Status | Evidence |
|---|---|---|---|---|---|
| §7.5 | DOCX footnote fusion repaired at the walker; Hardware Manual and PASM2 Manual re-extracted; F-332, F-341 closed | «#519» | `0036d880` | SHIPPED | close record rows 6a, 6b, 8f, 8g, 17a, 17b |
| §3 | ROM booter listing gets its audit of record; E-040, F-721, G-040 | «#487» | `0fa962d0` | SHIPPED | row 8a |
| §4 (1/2) | Spin2 v55 run-join sweep and re-extraction, with control | «#513» | `54dee821` | SHIPPED | rows 8b, 17c, 17d |
| §4 (2/2) | Spin2 v55 compile record, image catalog, review comments | «#489» | `989e03a7` | SHIPPED | rows 8b, 17e |
| §5 | Instruction CSV row-level reconciliation; E-041..E-044 | «#514» | `1c1477c0` | SHIPPED | rows 8c, 17f |
| §6 | P2 Spec Sheet ingested; E-045 | «#491» | `8641f753` | SHIPPED | row 8d |
| §7.1 | Silicon Doc legacy files reconciled; E-046, E-047 | «#492» | `1520ea71` | SHIPPED | row 8j (O3 resolved). The five files were retired in «#521» (`93668282`), and the audit was amended there: three of its "agrees" verdicts were wrong |
| §7.2 | Datasheet residuals | «#493» | `b775caa9` | SHIPPED | row 8e |
| §7.3 | Hardware Manual figures read | «#495» | `b9a39e9d` | SHIPPED | row 8f |
| §7.4 | Edge Mini Breakout fully captured; E-048 | «#496» | `4f00adb7` | SHIPPED | row 8i |
| §7.6 | #64014 HD-Audio schematic read; F-723 | «#520» | `5c54844d` | SHIPPED | row 8h (O4 resolved) |
| §8 (1/2) | Designer input stated as hints in the records | «#497» | `aadd1055` | SHIPPED | rows 2, 9a–9h, 12a–12l; carried further in «#521» (`a1494af7`, 24 files) |
| §8 (2/2) | Designer-only content in the KB and masters traced; F-724, F-725 | «#498» | `3e43359f` | SHIPPED | row 6a |
| §9 | Every bench-versus-document conflict has an erratum: E-049..E-068 | «#499» | `5240a1fb` | SHIPPED | rows 5, 7a (O2: back-pointers not owed) |
| §11 | Errata register summarised by kind at its head | «#500» | `010843aa` | SHIPPED | row 5; gate `audit-errata-summary-lines.py` CLEAN |
| §10 (1/4) | Topic × document matrix and pair count | «#501» | `ebeac877` | SHIPPED | row 10d, 17h |
| §10 (2/4) | Topics 1–5; E-069..E-078 | «#502» | `60675223` | SHIPPED | row 10d |
| §10 (3/4) | Topics 6–10; E-079..E-089 | «#503» | `1e84d631` | SHIPPED | row 10d |
| §10 (4/4) | Topics 11–14, negative control (0 misses), supersede marks; E-090..E-095 | «#504» | `0763c4f0` | SHIPPED | row 10d |
| §15 (1/2) | Every open gap researched; F-731..F-734 | «#511» | `135e1eb1` | SHIPPED | row 4 |
| §15 (2/2) | Every open expert question researched | «#515» | `77c95116` | SHIPPED | row 4 |
| §12 (1/2) | Dashboard and trust ledgers state only what is proven | «#507» | `e0a6154b` | SHIPPED | rows 1, 2, 3 (O1 resolved) |
| §12 (2/2) | Retirement pass, restore path first | «#512» | `5e3c0836` (+ `af90413f`, `12e7d2b4`) | SHIPPED | rows 10a–10c, 11b, 12m; second pass in «#521» (`93668282`) |
| §13 | `ingest-source` states the topic-indexed pass-6 method | «#509» | none: the skill is git-ignored | SHIPPED | row 16a (`.claude/skills/ingest-source/SKILL.md` §5a) |
| §14 + Blast Radius | Every related record current; the sprint can close | «#510» | `ac3d90dd`, `332296b8` | SHIPPED | the close record entire |

**Certified: 25 of 25 commitments SHIPPED.** No PARTIAL, MISSING or AMBIGUOUS. No carry-over.

**Documentation deliverables.** The plan's § Documentation Blast Radius is the record list the close record walks
(rows 1–18). Each row is marked C (changed, with commits), CU (changed, untracked), or N (checked, no change).
Every OPEN row (O1–O4) was resolved by the arbiter (close record, "Arbiter's close"). No spec, help or manual
surface was in scope: the plan excluded manual and YAML edits.

**Conformance.** The binding row for the folder READMEs the sprint edited, quoted verbatim from
`.claude/skill-conventions.md`:

> `surface: every tracked, hand-written markdown file a user of the repo reads (the root README.md, deliverables
> READMEs, folder READMEs) and its .txt/.html user documents, except CHANGELOG.md, release notes, frozen changelog
> archives and GitHub templates. A manual's or app note's prose stays under its own rows above.` ·
> `guide: central:repo-doc-voicing` · `when: before writing or editing such a page` · `strength: reference`

It is a `reference` row, so no gate. *Inverse question:* the ingestion registers (`SOURCE-ERRATA.md`,
`KNOWLEDGE-GAPS.md`, `P2KB-CORRECTION-FINDINGS.md`) have no conformance row. They are governed by gates instead:
`audit-register-hygiene.py`, `audit-errata-summary-lines.py`. Proposed row: none; a voice guide would add nothing
the gates do not hold.

**Assertions.** The sprint asserted facts only into ingestion records. Each was cited to the formal set or to an
EF (the gap and question research and the sweep, rows 4, 5, 10d). No served-content edit was made: the YAML hold
held. Served defects found were filed as F-entries for batch v1.26.1.

**Tag.** The plan does not tag a build. An ingestion sprint has no release, so there is nothing to tag.

## 3. Exit baseline (2026-12-01, tree at `bdfc5143` plus this closeout)

| Gate | Entry (2026-11-25, re-taken 2026-11-27 at `d70f5e1f`) | Exit | Movement |
|---|---|---|---|
| `audit-extraction-digit-density.py --all` | CLEAN 68 | CLEAN 76 | +8 new captures |
| `audit-ingestion-row-artifacts.py` | CRIT 0 · WARN 33 · INFO 1 | CRIT 0 · WARN 10 · INFO 1 | 23 formal WARN cleared by artifacts |
| `audit-register-hygiene.py --quiet` ×3 | CLEAN | CLEAN | — |
| `audit-errata-summary-lines.py` | (built in the sprint) | CLEAN, summary block lines 8–139 | — |
| `audit-gate-arming.py` | — | CLEAN (ARMED 40 · PROSE 7 · EXEMPT 1 · UNASSIGNED 10 · UNWIRED 0) | — |
| `audit-kb-pending.py --session` | v1.26.0, 0 uncommitted, 81 open | v1.26.0, 0 uncommitted, 94 open | +13 served-KB findings filed and held under the YAML hold (F-720..F-735, less those closed) |

**Not worsened.** No closeout fix was needed.

**Verification mode.** This is a records sprint. Every commitment is verified by its gate or by the arbiter's
re-check of the cited lines (close record). There is no canonical-target run to await.

## 4. Tracking at close

- **Roster:** 25 live tasks completed with close lines. 9 `SUPERSEDED`: «#488» → «#513», «#490» → «#514»,
  «#505» → «#511», «#508» → «#512», «#506» → «#515», «#494» → «#516» → «#517» → «#518» → «#519». Full board
  exported before archiving: `tasks/exports/export_20261201_123426.md` (git-ignored, 41 tasks).
- **Also on the board, closed outside the sprint:** «#521» (follow-up: Chip relabel and second retirement pass)
  and «#441» (manual release gate for upper-case line-end breaks, `5e61934a`).
- **`CLOSED:` count:** 25 of 25 live tasks (two written without the colon). The 9 superseded tasks are exempt.
- **Paused tasks:** none.

## 5. Follow-ups (each owned elsewhere)

- The from-Chip agent-document study (`engineering/analysis/2026-12-01-from-chip-study/STUDY.md`, findings S1–S9
  and a chase of 136 hints). Two plans follow it, by Stephen's choice of 2026-12-01: a register sprint (S3–S9),
  and a bench-visit plan for the 82 hints that owe a bench run.
- Batch v1.26.1 (94 open register entries naming the KB): held under the YAML hold, Phase 2 of the evidence-trust plan.
- Planning-gap paragraphs from this sprint and its follow-up are in `feedback_skill_evolution_candidates.md`, for
  the retrospective's triage.
