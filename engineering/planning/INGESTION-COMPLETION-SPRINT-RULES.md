# Ingestion completion sprint — rules every task carries

Read this file whole before starting any task tagged `ingestion-completion`. The plan is
`engineering/planning/INGESTION-COMPLETION-AND-PARALLAX-CONFLICTS-SPRINT-PLAN.md`; each task body names
its section there for the *why*. This file is the *how* that every task shares.

## 1. What may be edited, and how

- **Never edit under `deliverables/ai/P2/`.** Stephen's YAML hold (2026-11-10). Anything found wrong
  in served YAML is filed to `engineering/operations/P2KB-CORRECTION-FINDINGS.md`, never fixed.
- **Never edit a manual or an app note** (documentation work postponed, 2026-10-15). Findings go to
  that document's punch list.
- **Anything under `engineering/ingestion/sources/` or `engineering/ingestion/external-inputs/` is an
  ingested document or our extraction of one.** That includes `SUPERSEDED-*.md`, `INGEST.md`, folder
  READMEs and `external-inputs/p2/README.md`. They change **only** through an `ingest-source` pass
  carrying its full record. A re-extraction lands beside the old capture, and the supersession is
  recorded; the old capture is never edited by hand (overlay, *An ingestion run owns the data it
  produces*).
- **Maintained records are edited directly**: the dashboard `engineering/ingestion/README.md`,
  `AUTHORITATIVE-SOURCES.md`, `DOCUMENT-LINEAGE.md`, `KNOWLEDGE-GAPS.md`, `SOURCE-ERRATA.md`,
  `central-analysis/`, the methodology and work-mode documents, `DRAFTS/` and the skills.
- **Files over 100 lines get a backup first**, with `engineering/tools/backup-file.sh <path>` only.
- **Retiring a document:** one decision per document (keep-live, merge, archive, delete). Carry
  content across first, redirect references, then archive. Our scaffolding goes to a git-ignored
  `archive/`; anything with look-back value goes to a tracked `archived/`.

## 2. Trust (rulings, 2026-11-25 unless dated)

- Only a revision of a Parallax official document carries documentary trust. **Chip Gracey's
  clarifications, forum posts and comments are hints that would need proving** (bench, or a Parallax
  document revision). A hint is never cited as a source of a fact.
- "Designer" meaning **Stephen** (his own boards, `AUTHORITATIVE-SOURCES.md` :515, :550–556) is
  ground truth and is never touched.
- Agent output is an indicator only, never evidence (2026-11-13).
- For what the chip *does*, an accepted bench result (EF-NNN) outranks a document. For what Parallax
  *specifies*, only Parallax documents speak. EF results are cited, never re-run: this sprint has no
  bench.
- The ROM listing in the silicon is `rom_booter_v33_01j.lst`. `ROM_Booter.lst` is the 2018 FPGA
  build and is lineage only.
- The instruction CSV is a trusted source (its own 🏆 row).

## 3. Where a finding goes — three registers

| Finding | Register | Test |
|---|---|---|
| our shipped KB is wrong | `engineering/operations/P2KB-CORRECTION-FINDINGS.md` (next `F-719`) | fix later, under the YAML hold |
| no source tells us | `engineering/ingestion/KNOWLEDGE-GAPS.md` (next `G-040`, `Q-013`) | fill it, or ask |
| **the source document is wrong** | `engineering/ingestion/SOURCE-ERRATA.md` (next `E-040`) | report upstream; never edit the source |

**The test: if Parallax fixed their document tomorrow, would this entry disappear?** Yes → erratum.
No → our correction, or a gap. Every erratum records `Reached our KB?` (follows / diverges / never
carried). A conflict already in a register is linked to its row, never re-filed.

IDs are allocated by the arbiter. A dispatched agent proposes entries in its report with
placeholder IDs and writes no register; the arbiter assigns IDs and writes them (single writer).

## 4. Every source task reports the gap ledger in both halves

A task whose subject is a source names `KNOWLEDGE-GAPS.md` and `SOURCE-ERRATA.md` in its
deliverables and reports, per row examined:
- rows **moved** OPEN→ANSWERED, each with the source **@ edition** and a `file:line` trace;
- rows **re-tested and deliberately left open**, naming what was read and why it fell short.

The second list is the one that proves the pass ran. Run the check against the extract, never
against a belief about what the document covers (the «#308» failure: one confident sentence cost
six rows).

## 5. The standing sweep — the ingestion head's instruments, with entry values

Measured at the sprint-start entry baseline, 2026-11-25, at commit `042e86e0`:

| Instrument | Entry value |
|---|---|
| `python3 engineering/tools/validation/audit-extraction-digit-density.py --all` | `CLEAN 68 artifact(s)`, exit 0 |
| `python3 engineering/tools/validation/audit-ingestion-row-artifacts.py` | `CRITICAL 0 · WARN 33 · INFO 1 · not checked 0` |
| `python3 engineering/tools/validation/audit-register-hygiene.py --quiet engineering/ingestion/SOURCE-ERRATA.md` | CLEAN |
| `python3 engineering/tools/validation/audit-register-hygiene.py --quiet engineering/ingestion/KNOWLEDGE-GAPS.md` | CLEAN |
| `python3 engineering/tools/validation/audit-kb-pending.py --session` | KB v1.26.0, 0 uncommitted, 81 open entries (held batch v1.26.1) |

The WARN 33 is the subject of plan §12; it is the starting condition, not breakage. If a change moves
any number, report the delta and the reason; never absorb it silently. A new artifact must raise the
digit-density count, not leave it unchanged. The dispatched agent runs none of these; it names them
in its claims, and the arbiter re-runs them at the boundary.

## 6. Reading documents

- `pdftotext` rejoins line-end breaks: use `-layout`, with a control on a page you have read.
- Hyphenation and letterspacing hide real text from grep. Before calling anything "missing", look at
  the page.
- PDF tools: `pdf2md` first, `pdf-layout` for code, `camelot lattice -p all -f csv -o <out.csv> <pdf>`
  for ruled tables. No `pip install`, no `apt-get`.
- Code examples compile with `pnut-ts`, with `-d` for any `debug()` code.

## 7. Commits

A commit holds one silo; the `pre-commit` hook enforces it. Ingestion records are committed by the
arbiter at each task's close. `.claude/` is git-ignored, so skill and overlay edits are not commits.
Source comments and records describe the content, never the task ids or how they were built.
