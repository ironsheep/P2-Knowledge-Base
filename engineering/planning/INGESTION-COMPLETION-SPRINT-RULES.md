# Ingestion completion sprint — rules every task carries

Read this file whole before starting any task tagged `ingestion-completion`. The plan is
`engineering/planning/INGESTION-COMPLETION-AND-PARALLAX-CONFLICTS-SPRINT-PLAN.md`; each task body names
its section there for the *why*. This file is the *how* that every task shares.

> **Closed 2026-12-01.** The IDs and line numbers below are the sprint's entry values (2026-11-25). At close the
> next IDs are `G-050`, `Q-013`, `E-096` and `F-735`, and Stephen's route-2 block in `AUTHORITATIVE-SOURCES.md` is at
> `:552-558`. Read a register's next ID from the register itself.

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
- **Before anything is removed, confirm a restore path for it** (`.claude/skills/SOURCE-REPAIR-ORDER.md`
  §3). A tracked file can be restored from git history. A file that has never been in git
  (`git log --all -- <path>` is empty) has no restore path, so moving it into an ignored folder or
  deleting it is permanent. Such a file is never deleted, and it is kept where git or a recorded
  backup holds it.

## 2. Trust (rulings, 2026-11-25 unless dated)

- Only a revision of a Parallax official document carries documentary trust. **Chip Gracey's
  clarifications, forum posts and comments are hints that would need proving** (bench, or a Parallax
  document revision). A hint is never cited as a source of a fact.
- "Designer" meaning **Stephen** (his own boards, `AUTHORITATIVE-SOURCES.md` :486, :515, :550–556, and the dashboard's
  HUB75 row, `engineering/ingestion/README.md:74`) is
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
| our shipped KB is wrong | `engineering/operations/P2KB-CORRECTION-FINDINGS.md` (next ID: read its head line) | fix later, under the YAML hold |
| no source tells us | `engineering/ingestion/KNOWLEDGE-GAPS.md` (next `G-040`, `Q-013`) | fill it, or ask |
| **the source document is wrong** | `engineering/ingestion/SOURCE-ERRATA.md` (next `E-040`) | report upstream; never edit the source |

**The test: if Parallax fixed their document tomorrow, would this entry disappear?** Yes → erratum.
No → our correction, or a gap. Every erratum records `Reached our KB?` (follows / diverges / never
carried). A conflict already in a register is linked to its row, never re-filed.

IDs are allocated by the arbiter. A dispatched agent proposes entries in its report with
placeholder IDs and writes no register; the arbiter assigns IDs and writes them (single writer).
The same holds for every single-writer file in `EXCLUSIVE_RESOURCES` (`.claude/skill-conventions.md`)
this sprint touches: the three registers above and the ingestion dashboard
`engineering/ingestion/README.md`. An agent proposes the edit; the arbiter makes it.

**Consulting a register** (the protocol is `.claude/skills/REGISTER-CONSULTATION.md`; read it whole):
- Never cite an entry without **its status and its line number**, read from the entry itself, e.g.
  `E-029 (CONFIRMED, SOURCE-ERRATA.md:877)`. A bare ID is not a citation.
- **Every line number in a task body was read on 2026-11-25 or 2026-11-27,** the dates of the tasking
  and of its fold. Registers grow during this sprint:
  E-rows are added and a head summary table is inserted. So before relying on a cited line,
  re-locate the entry by its ID (`grep -n '^## E-029'`), re-read its status there, and cite the line
  you read. A cited line that no longer holds its entry is drift, not a finding against the entry.
- An ID that resolves to two entries is a step halt: reconcile it, and run
  `audit-register-hygiene.py` after any status change.
- Grep the register for a fact before researching it; the answer may already be filed.
- Point at an entry; never restate its verdict, reasoning or numbers in another document.
- A correction is filed in the register **before** the fix it names is applied.

## 2a. Clean-room exclusions (`CLEAN_ROOM_EXCLUSIONS`, `.claude/skill-conventions.md`)

- **The published KB (`deliverables/ai/P2/`, and anything `p2kb-mcp` serves) is never evidence**
  in a pass whose job is to check: a capture, a conflict verdict, a gap closure, an erratum. It is
  the artifact under test. It may be read only in the step that **compares** it against the
  ingestion tree, e.g. to find whether a wrong value reached served YAML.
- **P2 source we hold that was generated from the KB** is not a source for the claim it came from.
- **One manual or app note is never evidence about another**; they are peer derivations.
- Community, forum and Titus material is an upstream lead, never a citable authority.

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

**Who runs these.** The arbiter, never a dispatched agent (`GATE_COMMANDS`,
`.claude/skill-conventions.md`). That includes the digit-density run that `ingest-source` requires on
every new extraction: the agent produces the artifact and names the run in its claims; the arbiter
runs the gate on it and the result is recorded in the audit of record. A task body that says "run the
gate" means the arbiter's run at the task boundary.

**Scripts a task writes** (a comparison, a join, a detector). Stephen, 2026-11-27: *"Prefer scripts
that are usable over throwaway, but anytime you need to make a throwaway script, why would you need to
ask my permissions?"*
- A script that a later pass or another source would run is a **kept tool**. It goes under
  `engineering/tools/` (`validation/` for a check, `extraction/` for an extractor), with a docstring
  that states its question, its inputs and its control. It is committed with the records of the task
  that first uses it, in that task's commit.
- A truly single-use script goes in the session scratchpad and is never committed.
- Either way, the task body names it, since a dispatched agent creates nothing the task does not
  name. The audit of record states its method and its output.
- Every kept tool has a control that must fail: a known instance it has to find, run on real
  material.

**Fan-out staging.** A fanned-out agent writes only under
`engineering/ingestion/_staging/<task-slug>/<unit>/` (git-ignored). The plan's § Tasks, Dispatch,
names each task's folder. The arbiter merges from there and is the single writer of the destination.

**What a dispatched agent can run** (`~/.claude/agents/task-*.md`): one plain command per call, with
no pipes, redirects, `cd … &&`, heredocs, `$(…)` or `python -c`. A step that needs one is either
prepared by the arbiter before dispatch, with its output handed over, or returned as a QUESTION
naming the command. The agent can view an image with Read and run `tesseract` and `pdftoppm`.

**Image operations** (crop, rotate, OCR by region, upscale, colour cleanup) go through the arbiter's
`image-tools-mcp`, because no dispatch profile carries it. A task with image steps runs in two
phases:
1. The first dispatch does what it can and returns, per image, the operations it needs (image,
   region, operation, purpose).
2. The arbiter runs them into `engineering/ingestion/_staging/image-ops/<task>/`, with each output
   named `<image>-<op>-<region>.png` and any OCR text beside it as `.txt`.
3. A second dispatch reads those outputs and records the readings.

A reading from an image operation still needs a second witness.
**HELD is a holding state, not an outcome.** A task with any step HELD does not close. Its
hand-back lists the held steps, and the task stays open until they run.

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
- **Re-extracted captures.** After a re-extraction, the source folder's
  `SUPERSEDED-BY-<run date>-REEXTRACTION.md` names the current files, and marks any file that still
  carries a defect as *"do not read"*. Read only the files it names as current. The Hardware Manual,
  PASM2 Manual and Spin2 v55 are re-extracted this sprint. A line number taken from an old capture,
  whether in a task body, a register entry (for example E-029's `p2-hardware-manual-text.txt:276`)
  or an audit, is re-located in the new file and cited there. It is never cited as it stood.

## 7. Commits

A commit holds one silo; the `pre-commit` hook enforces it. Ingestion records are committed by the
arbiter at each task's close. `.claude/` is git-ignored, so skill and overlay edits are not commits.
Source comments and records describe the content, never the task ids or how they were built.
