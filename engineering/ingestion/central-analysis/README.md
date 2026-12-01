# central-analysis/ — cross-source records

This folder holds the records that compare our ingested sources with each other. Facts live in the sources'
captures; what a comparison finds is filed in the registers. Nothing here is a source.

## What is here

| File | What it is | Status |
|---|---|---|
| `FORMAL-SET-CONFLICT-SWEEP.md` | The pairwise conflict sweep of the 25 formal Parallax documents on 14 topics (1,379 pairs). Every conflict it found is an entry in `../SOURCE-ERRATA.md`. It is the cross-source artifact each formal row of the dashboard (`../README.md`, column **X**) points at. | maintained; re-run per its head (tool `engineering/tools/validation/sweep-topic-matrix.py`, keyword lists in `engineering/tools/validation/sweep-topics/formal-set-topics.yaml`) |
| `conflict-sweep/topic-*-results.md` | The sweep's per-topic pair tables, kept as the executors returned them; their placeholders are mapped to filed entries in the sweep. | frozen with the sweep |
| `DESIGNER-PROVENANCE-AUDIT.md` | Where designer (Chip Gracey) hints reached the served KB and the manuals, under the ruling that they are hints that need proving. | maintained |
| `p1-p2-comparison/P1-P2-FEATURE-COMPARISON.md` | A derived P1↔P2 synthesis. **Not a source**: check each figure against the capture it footnotes. Named by `../DOCUMENT-LINEAGE.md`, `../P1-DOCUMENT-LINEAGE.md` and two manuals' planning documents. | kept, marked DERIVED |

## Where the current records are

| Question | Record |
|---|---|
| Do two Parallax documents disagree? Is a document wrong about itself, the compiler or our bench? | `../SOURCE-ERRATA.md` (and, for the formal set, `FORMAL-SET-CONFLICT-SWEEP.md`) |
| What do we not know, and whom could we ask? | `../KNOWLEDGE-GAPS.md` (Part A gaps, Part B expert questions) |
| How far is each source trusted, and for which question? | `../AUTHORITATIVE-SOURCES.md` |
| Which edition is current, and what was derived from what? | `../DOCUMENT-LINEAGE.md` |
| What is the served KB getting wrong? | `engineering/operations/P2KB-CORRECTION-FINDINGS.md` |
| How complete is our capture of one source? | `../sources/<src>/<src>-complete-extraction-audit*.md` |
| What does each instruction row say, and do the instruction tables agree? | `../sources/p2-instructions-csv/` (the `.csv` and its audit of record) and `engineering/tools/validation/reconcile-instruction-csv.py` |

## Retired 2025 files (2026-12-01)

The 2025 hub — question lists, gap lists, instruction trackers, coverage matrices, syntheses — was superseded by the
records above. Its files recorded unmeasured percentages and several "no conflicts" verdicts that the sweep refuted.
The retirement pass read each one; none held a fact the current records or a formal capture lack. Its decision
table, with the reason for each file and where each candidate fact already lives, is
`../archived/RETIREMENT-PASS-2026-12-01.md`.

**In `archived/` (tracked):**
- `archived/cross-source-qa/conflicts-and-trust-zones.md` — the 2025 "NO CONFLICTS FOUND" that the sweep refuted

**In `archive/` (git-ignored, a local copy; the restore path is `git show 48b6def9:engineering/ingestion/central-analysis/<path>`):**
- top level: `AREAS-NOW-UNDERSTOOD.md`, `code-generation-vs-deployment-gaps.md`, `COMPLETION-METRICS-REPORT.md`,
  `CSV-EXTRACTION-ANALYSIS.md`, `extraction-audit-report.md`, `FINAL-REMAINING-QUESTIONS-V2.md`,
  `FINAL-SCREENSHOT-NEEDS-V2.md`, `instruction-description-status.md`, `marketing-docs-cross-source-qa.md`,
  `missing-content-requests.md`, `NEXT-PHASE-ROADMAP.md`, `P2-COMPLETE-INSTRUCTION-MATRIX.json`,
  `P2-COMPLETE-INSTRUCTION-MATRIX.md`, `P2-DEVELOPER-FOCUSED-DESCRIPTION.md`, `P2DOCS-ADA-SOURCE-ANALYSIS.md`,
  `P2DOCS-COMPLETE-EXTRACTION.md`, `P2DOCS-TRUST-ASSESSMENT.md`, `p2-documentation-audit.md`,
  `P2-FEATURE-COVERAGE-MATRIX.md`, `P2-INSTRUCTION-COVERAGE-REPORT.md`, `P2-UNIFIED-AUTHORITATIVE-DESCRIPTION.md`,
  `PNUT-TS-INSTRUCTIONS-VERIFICATION.md`, `questions-for-chip-language-focused.md`,
  `screenshot-requirements-comprehensive.md`, `SMART-PINS-SOURCE-COMPARISON.md`, `V2-MASTER-SUMMARY-REPORT.md`,
  `who-to-ask-remaining-questions.md`
- also `INSTRUCTION-COVERAGE-FINAL-UPDATE.md`, a 2025-09-14 status report. **Do not cite.** It was never in git
  (`.gitignore:152` ignores `*-FINAL-*.md`), so it has **no git restore path**: the copy here, bannered ARCHIVED, and
  its backup under `.backups/` are the only copies. It was moved here on Stephen's word, 2026-12-01.
- `cross-source-qa/`: `questions-by-source.md`, `questions-master.md`, `questions-remaining.md`
- `instruction-analysis/`: `chip-clarifications-update-2025-09-02.md`, `instruction-completion-matrix.md`,
  `instruction-completion-tracking-2025-09-02.md`, `instruction-completion-tracking.md`,
  `INSTRUCTION-MASTER-REPOSITORY.md`, `INSTRUCTION-MASTER-REPOSITORY-PLAN.md`, `instruction-reference-table.md`,
  `INSTRUCTIONS-NEEDING-DOCUMENTATION.md`, `INSTRUCTION-TIMING-SAMPLE.md`, `MISSING-INFORMATION-HUNT-LIST.md`,
  `PASM2-COVERAGE-UPDATE-POST-PNUT-TS.md`, `pasm2-documentation-capability-assessment.md`,
  `PASM2-INSTRUCTION-COMPLETENESS-ASSESSMENT.md`
- `knowledge-gaps/`: `gaps-by-category.md`, `gaps-consolidated.md`
- `matrices/`: `source-quality-matrix.md`
- `p1-p2-comparison/`: `p1-knowledge-completion-matrix.md`

**Deleted (git history only):** `instruction-analysis/PTRA-PTRB-FINDINGS.md` (wrong PTR encodings),
`p1-p2-comparison/p1-instruction-reference-table.md` (lists P1-only instructions as their own P2 equivalents),
`P2-INSTRUCTION-MATRIX-ENHANCED.json` (an unreferenced restatement of the instruction CSV).

The same pass retired `engineering/ingestion/CROSS-SOURCE-CONNECTION-SUMMARY.md` (to `engineering/ingestion/archived/`)
and twelve of the thirteen 2025 per-source cross-source analyses (each source folder's
`RETIRED-2026-12-01-LEGACY-ANALYSES.md` records where its file went).

## When a source is ingested

Nothing in this folder is updated by hand on an ingestion. `ingest-source` pass 6 files its results in the registers;
for a formal Parallax document, the sweep's affected topics are re-run (`../INGESTION-UPDATE-WORKFLOW.md` §2).
