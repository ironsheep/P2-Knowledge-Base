# Retirement pass — decision table (carried out 2026-12-01)

The 2025-era analysis documents superseded by the formal-set conflict sweep and the maintained records, one decision
each. Carried out 2026-12-01; the last commit before the moves is `48b6def9`, so every retired path is restorable with
`git show 48b6def9:<path>`. References were redirected before the moves (`central-analysis/README.md` lists where each
file went; each affected source folder carries `RETIRED-2026-12-01-LEGACY-ANALYSES.md`). No retiring file held a fact
the current records or a formal capture lack, so nothing was carried across.

**Reconciliation.** 75 rows in scope (54 `central-analysis/` files of 2025, 3 ingestion-root audits, 13 per-source
cross-source files, 5 Silicon Doc legacy files) + 4 extra rows from the designer grep = **79 rows**. The 22
`central-analysis/` files this sprint built (the sweep, its 20 topic results, the designer-provenance audit) are
outside the scope and stay.

- Designer grep, run once: `grep -rliE "chip.?gracey|designer|cgracey" engineering/ingestion --include=*.md` → **133 hits**.
  27 are in the 75; 6 are the kept-without-discussion files (`FORMAL-SET-CONFLICT-SWEEP.md`,
  `DESIGNER-PROVENANCE-AUDIT.md`, `conflict-sweep/topic-08bc`, `-14a`, `-14be`, `-14c`). **100 checked outside the 75**:
  10 under `_staging/` (staging), 26 under `external-inputs/` (ingested inputs), 39 under `sources/`, 25 elsewhere.
  **4 added** (E1–E4 below): superseded 2025 analyses that are not maintained records, captures, or methodology in use.
  The other 96 and why not: registers, dashboard, trust and lineage records, P1 records, hardware-verification
  records (maintained); work-modes, methodology docs and `INGESTION-UPDATE-WORKFLOW.md` (methodology in current use —
  the skills `ingest-source` :52/:190, `whats-next` :182 and `HEAD-DISPATCH-DRAFT.md` :154 point at it; its retiring
  references were redirected in the same commit); `INGESTION-PERSPECTIVES-STUDY.md` (a dated 2026-06-11 study, history);
  `plans/P1-KB-BOOTSTRAP-CHARTER.md` (plan); `archive/AUTHORITATIVE-SOURCES.md`, `archive/DOCUMENT-LINEAGE.md`
  (already archived); `ingestion-metadata/README.md` (a 2025 folder README, not an analysis — raised as a discovery);
  every `sources/` capture, ingest record, reviewer harvest and audit of record (incl. `silicon-doc-v35-facts-only.md`,
  which the Silicon Doc audit of record :107 rates "agrees", and `p2docs-validation-report.md`, the record of a
  ruled-out source with no superseding record); `chip-gracey-clarifications/` and `forum-threads/` (ingested inputs);
  `p2-hub75-adapter/` (Stephen's board).
- **Tracked**: for the 75, the arbiter's measurement is used (all tracked except `INSTRUCTION-COVERAGE-FINAL-UPDATE.md`);
  that one was re-run here (`git log --all --oneline -- engineering/ingestion/central-analysis/INSTRUCTION-COVERAGE-FINAL-UPDATE.md`
  → empty). E1–E4 were measured one `git log --all --oneline -- <path>` each (all have history).
- **Destinations**: `archived/` = tracked; `archive/` = git-ignored (`.gitignore:197`). **Execution caution:** `git mv` into an
  ignored folder keeps the file tracked (ignore rules apply only to untracked files). An *archive-ignored* move is
  `mv` + `git rm --cached <old path>`, not `git mv`.
- "Live refs" counts LIVE references to redirect; every one was redirected in the commit that carried out the moves
  (`git show --stat` on it lists the files). References from dated history records were left as they are.

Counts: **keep-live 5 · merge 0 · archive-tracked 5 · archive-ignored 64 · delete 5** (= 79).

CA = `engineering/ingestion/central-analysis/`; ING = `engineering/ingestion/`; SRC = `engineering/ingestion/sources/`.

| # | Path | Tracked | Decision | Destination | Reason | Live refs | Carry-across |
|---|---|---|---|---|---|---|---|
| 1 | CA/AREAS-NOW-UNDERSTOOD.md | yes | archive-ignored | CA/archive/ | 2025 status report; "zero conflicts", "timing 100%" false; its one fact (hub-long +1) is the CSV's own (E-036) | 3 | none |
| 2 | CA/code-generation-vs-deployment-gaps.md | yes | archive-ignored | CA/archive/ | 2025 opinion memo ("boot, errata not needed"); contradicts served scope | 0 | none |
| 3 | CA/COMPLETION-METRICS-REPORT.md | yes | archive-ignored | CA/archive/ | 2025 percentage report; unmeasured figures | 0 | none |
| 4 | CA/cross-source-qa/conflicts-and-trust-zones.md | yes | archive-tracked | CA/archived/cross-source-qa/ | the refuted "NO CONFLICTS FOUND" the sweep cites (:423-426) and the plan names (§10); look-back value; already bannered | 4 | none |
| 5 | CA/cross-source-qa/questions-by-source.md | yes | archive-ignored | CA/archive/cross-source-qa/ | 2025 question list; answered by captures or held in KNOWLEDGE-GAPS | 2 | none |
| 6 | CA/cross-source-qa/questions-master.md | yes | archive-ignored | CA/archive/cross-source-qa/ | 2025 question list superseded by KNOWLEDGE-GAPS | 3 | none |
| 7 | CA/cross-source-qa/questions-remaining.md | yes | archive-ignored | CA/archive/cross-source-qa/ | 2025 tracker; its "community claims" are the Q&A spreadsheet's (held, ruled hints) | 4 | none |
| 8 | CA/CSV-EXTRACTION-ANALYSIS.md | yes | archive-ignored | CA/archive/ | 2025 extraction plan; superseded by the CSV audit of record | 0 | none |
| 9 | CA/extraction-audit-report.md | yes | archive-ignored | CA/archive/ | 2025 self-audit ("VERIFIED", "approved for v1.0") of v51 extracts | 0 | none |
| 10 | CA/FINAL-REMAINING-QUESTIONS-V2.md | yes | archive-ignored | CA/archive/ | 2025 status; "390 MHz verified", "<2 ns jitter" unsourced | 0 | none |
| 11 | CA/FINAL-SCREENSHOT-NEEDS-V2.md | yes | archive-ignored | CA/archive/ | 2025 to-do list; image catalogs per source replace it | 1 | none |
| 12 | CA/instruction-analysis/chip-clarifications-update-2025-09-02.md | yes | archive-ignored | CA/archive/instruction-analysis/ | 2025 tracker of designer hints; the hints themselves are in `sources/chip-gracey-clarifications/` | 1 | none |
| 13 | CA/instruction-analysis/instruction-completion-matrix.md | yes | archive-ignored | CA/archive/instruction-analysis/ | 2025 question tracker | 3 | none |
| 14 | CA/instruction-analysis/instruction-completion-tracking-2025-09-02.md | yes | archive-ignored | CA/archive/instruction-analysis/ | 2025 snapshot; "ZERO CONFLICTS" false (E-034 et al.) | 0 | none |
| 15 | CA/instruction-analysis/instruction-completion-tracking.md | yes | archive-ignored | CA/archive/instruction-analysis/ | 2025 tracker; "119 mnemonics" refuted (Silicon audit W23) | 4 | none |
| 16 | CA/instruction-analysis/INSTRUCTION-MASTER-REPOSITORY.md | yes | archive-ignored | CA/archive/instruction-analysis/ | 9-entry 2025 repository built on hints; "NO CONFLICTS FOUND"; its known bugs are the Silicon Doc's (`silicon-doc-text.txt:121-129`) | 0 | none |
| 17 | CA/instruction-analysis/INSTRUCTION-MASTER-REPOSITORY-PLAN.md | yes | archive-ignored | CA/archive/instruction-analysis/ | plan for #16 | 0 | none |
| 18 | CA/instruction-analysis/instruction-reference-table.md | yes | archive-ignored | CA/archive/instruction-analysis/ | every field "MISSING"; scaffolding | 1 | none |
| 19 | CA/instruction-analysis/INSTRUCTIONS-NEEDING-DOCUMENTATION.md | yes | archive-ignored | CA/archive/instruction-analysis/ | 2025 to-do list, all answered by the formal captures | 0 | none |
| 20 | CA/instruction-analysis/INSTRUCTION-TIMING-SAMPLE.md | yes | archive-ignored | CA/archive/instruction-analysis/ | 5-row sample of CSV timing; the CSV is the source | 0 | none |
| 21 | CA/instruction-analysis/MISSING-INFORMATION-HUNT-LIST.md | yes | archive-ignored | CA/archive/instruction-analysis/ | 2025 shopping list; contents are Silicon Doc/CSV restatements | 0 | none |
| 22 | CA/instruction-analysis/PASM2-COVERAGE-UPDATE-POST-PNUT-TS.md | yes | archive-ignored | CA/archive/instruction-analysis/ | 2025 status; names "DIVU", which the instruction CSV does not have (0 rows) | 0 | none |
| 23 | CA/instruction-analysis/pasm2-documentation-capability-assessment.md | yes | archive-ignored | CA/archive/instruction-analysis/ | 2025 capability estimate | 1 | none |
| 24 | CA/instruction-analysis/PASM2-INSTRUCTION-COMPLETENESS-ASSESSMENT.md | yes | archive-ignored | CA/archive/instruction-analysis/ | 2025 assessment; "zero conflicting information" false | 0 | none |
| 25 | CA/instruction-analysis/PTRA-PTRB-FINDINGS.md | yes | delete | — (git history) | corrupt: gives `PTRA--` as `101011111` (the `--PTRA` code; Silicon Doc `silicon-doc-text.txt:3191` gives `101111111`) and contradicts its own bit layout; everything else is in the Silicon Doc | 1 | none |
| 26 | CA/INSTRUCTION-COVERAGE-FINAL-UPDATE.md | **no** | keep-live, unmodified | in place | never in git, ignored by `.gitignore:152`: no restore path, so it is neither moved nor edited (sha256 `f977955c…8802` before and after); holds unmeasured percentages and a false claim (a `DIVU` instruction; 0 CSV rows) → marked do-not-cite in `central-analysis/README.md`, not in the file; nothing unique to carry; removal is Stephen's word only. **Amended 2026-12-01, on Stephen's word:** backed up (`.backups/…/INSTRUCTION-COVERAGE-FINAL-UPDATE.md.20261201-025454`, sha256 `f977955c…8802`), moved with `mv` to CA/archive/ and bannered ARCHIVED; the banner and backup are its only restore path | 0 | none |
| 27 | CA/instruction-description-status.md | yes | archive-ignored | CA/archive/ | 2025 status | 0 | none |
| 28 | CA/knowledge-gaps/gaps-by-category.md | yes | archive-ignored | CA/archive/knowledge-gaps/ | 2025 question list for Chip; superseded by KNOWLEDGE-GAPS | 3 | none |
| 29 | CA/knowledge-gaps/gaps-consolidated.md | yes | archive-ignored | CA/archive/knowledge-gaps/ | 2025 gap ledger superseded by KNOWLEDGE-GAPS (whose :130-131 already plans the fold) | 8 | none |
| 30 | CA/marketing-docs-cross-source-qa.md | yes | archive-ignored | CA/archive/ | 2025 datasheet/spec Q&A; "no conflicts" false (E-091, E-092); its board-design leads are G-020's | 0 | none |
| 31 | CA/matrices/source-quality-matrix.md | yes | archive-ignored | CA/archive/matrices/ | 2025 priority matrix; trust now in AUTHORITATIVE-SOURCES; its flash-loader line leaves with it | 3 | none |
| 32 | CA/missing-content-requests.md | yes | archive-ignored | CA/archive/ | 2025 screenshot request list | 0 | none |
| 33 | CA/NEXT-PHASE-ROADMAP.md | yes | archive-ignored | CA/archive/ | 2025 roadmap | 0 | none |
| 34 | CA/p1-p2-comparison/p1-instruction-reference-table.md | yes | delete | — (git history) | corrupt: lists MOVI/MOVS/MOVD/JMPRET/WAITCNT/WAITPEQ/WAITPNE/LOCKSET/LOCKCLR/CLKSET as their own P2 equivalents; the P2 CSV has none of them (0 rows) | 1 | none |
| 35 | CA/p1-p2-comparison/p1-knowledge-completion-matrix.md | yes | archive-ignored | CA/archive/p1-p2-comparison/ | 2025 tracker; P1 corpus now has its own dashboard and gap ledger | 1 | none |
| 36 | CA/p1-p2-comparison/P1-P2-FEATURE-COMPARISON.md | yes | keep-live (marked) | in place | current consumers: DOCUMENT-LINEAGE :55, P1-DOCUMENT-LINEAGE :33, two manuals' creation-guide/PLANNING (manual hold: cannot be redirected); it is derived, not a source → its status line now reads DERIVED | 0 | none (each manual's `PUNCH-LIST.md` carries an item to source its P1 sidebars from the P1 corpus or a P2 capture) |
| 37 | CA/P2-COMPLETE-INSTRUCTION-MATRIX.json | yes | archive-ignored | CA/archive/ | 491-row JSON restatement of the CSV (read: head 80 lines, tail 46 lines; 6,875 lines, rows `order` 1–491); the CSV is the source; no script reads it | 2 (+1 glob) | none |
| 38 | CA/P2-COMPLETE-INSTRUCTION-MATRIX.md | yes | archive-ignored | CA/archive/ | 2025 summary of the CSV | 1 | none |
| 39 | CA/P2-DEVELOPER-FOCUSED-DESCRIPTION.md | yes | archive-ignored | CA/archive/ | derived synthesis; "no interrupts", "single-cycle multiply" wrong | 0 | none |
| 40 | CA/P2DOCS-ADA-SOURCE-ANALYSIS.md | yes | archive-ignored | CA/archive/ | analysis of p2docs, ignored by ruling 2026-11-25 (dashboard :129) | 0 | none |
| 41 | CA/P2DOCS-COMPLETE-EXTRACTION.md | yes | archive-ignored | CA/archive/ | same source, same ruling | 0 | none |
| 42 | CA/P2DOCS-TRUST-ASSESSMENT.md | yes | archive-ignored | CA/archive/ | same source, same ruling | 0 | none |
| 43 | CA/p2-documentation-audit.md | yes | archive-ignored | CA/archive/ | 2025 audit of the PDF-era capture; superseded by the Silicon Doc audit of record | 0 | none |
| 44 | CA/P2-FEATURE-COVERAGE-MATRIX.md | yes | archive-ignored | CA/archive/ | 2025 coverage percentages | 2 | none |
| 45 | CA/P2-INSTRUCTION-COVERAGE-REPORT.md | yes | archive-ignored | CA/archive/ | 2025 report; "zero conflicts", leans on p2docs | 1 | none |
| 46 | CA/P2-INSTRUCTION-MATRIX-ENHANCED.json | yes | delete | — (git history) | purposeless: CSV restatement with parsed C/Z fields (read: head 80 lines, tail 58; 7,857 lines, rows 1–491); 0 references | 0 | none |
| 47 | CA/P2-UNIFIED-AUTHORITATIVE-DESCRIPTION.md | yes | archive-ignored | CA/archive/ | derived synthesis titled "authoritative"; formal captures hold every fact | 1 | none |
| 48 | CA/PNUT-TS-INSTRUCTIONS-VERIFICATION.md | yes | archive-ignored | CA/archive/ | 2025 status of old YAML tree | 0 | none |
| 49 | CA/questions-for-chip-language-focused.md | yes | archive-ignored | CA/archive/ | 2025 ask list; its 2026-07-11 resolution (pnut-ts DEBUG pin set-path bug) is recorded at `engineering/history/sprints/CHANGESET-AUDIT-INDEX-2026-07-11.md:103-107` | 0 | none |
| 50 | CA/README.md | yes | keep-live (rewritten) | in place | the folder's index; rewritten to what remains and where each retired file went (`central-analysis-README.md`) | — | n/a |
| 51 | CA/screenshot-requirements-comprehensive.md | yes | archive-ignored | CA/archive/ | 2025 screenshot list | 0 | none |
| 52 | CA/SMART-PINS-SOURCE-COMPARISON.md | yes | archive-ignored | CA/archive/ | "NO CONFLICTS FOUND" false (Titus WRPIN swap, G-001); mode labels wrong (%01111 "comparator") | 3 | none |
| 53 | CA/V2-MASTER-SUMMARY-REPORT.md | yes | archive-ignored | CA/archive/ | 2025 status ("390 MHz", "100% extraction") | 0 | none |
| 54 | CA/who-to-ask-remaining-questions.md | yes | archive-ignored | CA/archive/ | 2025 routing list | 0 | none |
| 55 | ING/COMPLETE-PATTERN-AUDIT-730-FILES.md | yes | keep-live | in place | hub of a live 2025-09-15 pattern-analysis family (OBJECT-PATTERN-ANALYSIS-INDEX.md :5, object-patterns-supplemental-analysis.md :6, P2-Object-Architectural-Patterns-Analysis.md :9, p2-complete-pattern-catalog.yaml :362) this pass does not own; its flash-loader mention (`:14` "spin-flash-loader: 1 file", `:201`) counts a `.spin2` folder of `external-inputs/source-code/`, not the `flash-loader` registry row → no edit. **Amended 2026-12-01 (second pass):** the family had no live reader, so it moved with its siblings to `archived/pattern-analysis-2025/` | 0 | none |
| 56 | ING/CROSS-SOURCE-CONNECTION-SUMMARY.md | yes | archive-tracked | ING/archived/ | the 2025 ticks the sweep superseded (bannered; sweep :425; plan §10); look-back value | 2 | none |
| 57 | ING/SOURCE-CODE-COVERAGE-AUDIT.md | yes | archive-ignored | ING/archive/ | superseded by #55 ("supersedes all previous partial analyses"); its flash-loader mentions (`:34-35`, `:47`, `:57-60`, `:78`, `:88`) leave with it | 0 | none |
| 58 | SRC/edge-32mb-module/edge-32mb-cross-source-analysis.md | yes | archive-ignored | SRC/edge-32mb-module/archive/ | "32MB flash", "64x more flash" false (P40-P57 "routed to on-module 32 MB RAM", `edge-32mb-module-narrative.txt:417`); gives the part as "#64000-ES" (AUTHORITATIVE-SOURCES :536-537: that is the standard module; this one is #64000-32MB); formal X = sweep | 0 | none |
| 59 | SRC/edge-breakout-board/edge-breakout-board-cross-source-analysis.md | yes | archive-ignored | SRC/edge-breakout-board/archive/ | 2025 template analysis; guide facts it repeats are in the capture; "no conflicts" | 0 | none |
| 60 | SRC/edge-mini-breakout/edge-mini-breakout-cross-source-analysis.md | yes | archive-ignored | SRC/edge-mini-breakout/archive/ | 2025 template analysis ("subset only"); formal X = sweep | 1 (sources) | none |
| 61 | SRC/edge-module-breadboard/edge-module-breadboard-cross-source-analysis.md | yes | archive-ignored | SRC/edge-module-breadboard/archive/ | 2025 template analysis ("DIP-style") | 0 | none |
| 62 | SRC/edge-standard-module/edge-standard-module-cross-source-analysis.md | yes | archive-ignored | SRC/edge-standard-module/archive/ | "W25Q32 4MB" false (`edge-standard-module-text.txt:55`, `:77`: 16 MB SPI flash); "Rev D silicon" confuses the module's Rev D with the chip |  0 | none |
| 63 | SRC/p2-datasheet/p2-datasheet-cross-source-analysis.md | yes | archive-ignored | SRC/p2-datasheet/archive/ | "No conflicts possible" false (E-091 `SOURCE-ERRATA.md:2665`, E-092 `:2687`, both CONFIRMED) | 0 | none |
| 64 | SRC/p2-eval-add-on-boards/p2-eval-add-on-boards-cross-source-analysis.md | yes | delete | — (git history) | already a SUPERSEDED stub over fabricated content; 0 references; git history holds both | 0 | none |
| 65 | SRC/p2-eval-board/p2-eval-board-cross-source-analysis.md | yes | archive-tracked | SRC/p2-eval-board/archived/ | carries the 2026-08-24 in-place F-250 corrections (what a digit-free capture led an analysis to assert); its true facts are in `p2-eval-board-text.txt` (:63-108, :315, :538, :675, :731) | 1 | none |
| 66 | SRC/pasm2-manual/pasm2-manual-cross-source-analysis.md | yes | archive-ignored | SRC/pasm2-manual/archive/ | "10,771 paragraphs", "~45% coverage" false; superseded by the audit of record | 0 | none |
| 67 | SRC/silicon-doc/silicon-doc-cross-source-analysis.md | yes | archive-ignored | SRC/silicon-doc/archive/ | 2025 template; "No conflicts" false (E-012..E-015, E-024..E-029) | 0 | none |
| 68 | SRC/silicon-doc/silicon-doc-v35-comparative-analysis.md | yes | delete | — (git history) | adopted (audit :293): 62 of 66 units market opinion; nothing to carry | 1 (sources) | none |
| 69 | SRC/silicon-doc/silicon-doc-v35-critical-findings.md | yes | archive-tracked | SRC/silicon-doc/archived/ | adopted (audit :292): the walkthrough's summary, moves with it | 2 | none |
| 70 | SRC/silicon-doc/SILICON-DOC-V35-INTEGRATION-SUMMARY.md | yes | archive-ignored | SRC/silicon-doc/archive/ | adopted (audit :294): status report, false authority claim | 1 (sources) | none |
| 71 | SRC/silicon-doc/silicon-doc-v35-walkthrough-audit.md | yes | archive-tracked | SRC/silicon-doc/archived/ | adopted (audit :291): 27 refuted claims; 140-question record has look-back value; read whole (4,145 lines) | 2 | none |
| 72 | SRC/silicon-doc/silicon-extraction-audit.md | yes | archive-ignored | SRC/silicon-doc/archive/ | adopted (audit :295): superseded, 23 refuted claims | 2 | none |
| 73 | SRC/smart-pins/smart-pins-cross-source-analysis.md | yes | archive-ignored | SRC/smart-pins/archive/ | non-formal source; calls Titus "Official Parallax documentation" (AUTH :525: community) and finds no conflicts (Titus swap, G-001); dashboard X cell must change with it | 1 (dashboard) | none |
| 74 | SRC/smart-pins-titus/cross-source-qa.md | yes | keep-live | in place | non-formal source's 2026-06-12 pass-6 record; dashboard Titus row's X rests on it; its WRPIN verdict re-verified 2026-08-26 (dashboard :36) | 0 | none |
| 75 | SRC/spin2-v51/spin2-v51-cross-source-analysis.md | yes | archive-ignored | SRC/spin2-v51/archive/ | lineage edition (NOT_A_SOURCE in the gate); "precedence missing", "no conflicts" false | 0 | none |
| E1 | ING/P2-SOURCE-STUDY-COMPLETE-MAP.md | yes | archive-ignored | ING/archive/ | 2025-08-16 study map: "No Conflicts Found", "390 MHz", "100% table integrity"; superseded by dashboard + AUTHORITATIVE-SOURCES + sweep | 0 | none |
| E2 | ING/extraction-matrices/instruction-gap-tracking.md | yes | archive-ignored | ING/archive/extraction-matrices/ | 2025-08-18 instruction-gap tracker counting designer hints as completion | 0 | none |
| E3 | SRC/p2-datasheet/pasm2-source-comparison.md | yes | archive-ignored | SRC/p2-datasheet/archive/ | 2025 datasheet×CSV comparison: "CSV: no descriptions" false, "no conflicts" false, names a person as the CSV's authority | 0 | none |
| E4 | SRC/p2-datasheet/p2-datasheet-critical-insights.md | yes | archive-ignored | SRC/p2-datasheet/archive/ | 2025-09-05 insights, wrong against the Silicon Doc: "COGATN 8-bit mask" (`silicon-doc-text.txt:2020`: 16-bit) and "issue another CORDIC op and the previous result is lost" (`:3413`: commands overlap; results are lost only if read too late); facts it repeats are in the capture | 1 (+1 inert script) | none |

## Why nothing was carried across

Each candidate that looked unique, and where it already lives (line numbers as read on 2026-12-01; paths in the first
column are the pre-move paths, restorable from `48b6def9`):

| Retiring file:line | Candidate | Already in |
|---|---|---|
| `AREAS-NOW-UNDERSTOOD.md:12`, `:124`; `MISSING-INFORMATION-HUNT-LIST.md:33-37`; `INSTRUCTION-MASTER-REPOSITORY.md:37` | "+1 clock if the access crosses a hub long" | the instruction CSV's own rows; the document conflict on its wording is E-036 (`CONFIRMED`, `SOURCE-ERRATA.md:1356`) |
| `INSTRUCTION-MASTER-REPOSITORY.md:380-406`; `PTRA-PTRB-FINDINGS.md:158-176`; `P2-FEATURE-COVERAGE-MATRIX.md:122-123` | the two known silicon bugs (SETQ/PTRx, AUGS/ALTx) | `sources/silicon-doc/silicon-doc-text.txt:121-129` |
| `MISSING-INFORMATION-HUNT-LIST.md:70-87` | the 16 EEEE condition codes "from pnut_ts" | the instruction CSV's condition-prefix rows; the compiler settles legality, not semantics |
| `questions-for-chip-language-focused.md:15-31` | DEBUG_PIN_TX/RX "reversal" was a `pnut-ts` set-path bug (2026-07-11) | `engineering/history/sprints/CHANGESET-AUDIT-INDEX-2026-07-11.md:103-107`; a tool behaviour, not a P2 fact |
| `sources/p2-eval-board/p2-eval-board-cross-source-analysis.md:136-161`, `:193-194` | BOD wired to the 1.8 V regulator, P0-P15/P32-P47 length-matched, AUX-USB 2000 mA, LED buffer, W25Q128JVSIM | `sources/p2-eval-board/p2-eval-board-text.txt:63-65`, `:92`, `:106-108`, `:315`, `:538-539`, `:675`, `:731` |
| `SMART-PINS-SOURCE-COMPARISON.md` | Titus rev 5 swaps WRPIN `x101`/`x111` | G-001 (`ANSWERED 2026-08-24`, `KNOWLEDGE-GAPS.md:29`); `AUTHORITATIVE-SOURCES.md:526`; `sources/smart-pins-titus/cross-source-qa.md` (kept) |
| the five Silicon Doc legacy files | any fact the capture lacks | audit of record `silicon-doc-complete-extraction-audit.md:248-257` (*re-extraction findings: none*; 64 refuted claims ledgered `:173-246`) |
| the five `sources/edge-*/…-cross-source-analysis.md` | board facts (LDOs, temperature range, header power) | each guide's capture; the sweep's topic 14 pair tables (`central-analysis/conflict-sweep/topic-14*-results.md`) |
| `marketing-docs-cross-source-qa.md:104-135`; `p2-datasheet-cross-source-analysis.md:52-59` | 36 datasheet and spec-sheet "new questions" (thermal, PCB layout, decoupling, EMI) | G-020 (thermal and layout, `KNOWLEDGE-GAPS.md:48`); `sources/p2-datasheet/datasheet-audit-report.md:29-35` rules them leads outside Parallax's documents |
| `questions-remaining.md:130-148` | Q&A-spreadsheet claims ("hub miss 6 clocks", "FIFO 160 MB/s", "cog start 16 clocks") | the source itself, `sources/p2-qa-spreadsheet/` (hints, ruled 2026-11-25) — not unique, and not facts |
| `P2DOCS-TRUST-ASSESSMENT.md:3-4` | the p2docs site may mix compiler features with hardware | moot: the source is ignored by ruling (dashboard) |
| `questions-for-chip-language-focused.md`, `gaps-by-category.md`, `who-to-ask-remaining-questions.md`, the walkthrough's question blocks | open questions | each read against KNOWLEDGE-GAPS Parts A and B; those with a code need are already rows (G-002..G-008, G-028, G-032, G-033, G-040, G-045, G-047, G-048); the rest are design-rationale, roadmap or tool questions outside the need test |
| `FINAL-REMAINING-QUESTIONS-V2.md:45`; `questions-remaining.md:62-68`; `gaps-by-category.md:76-79` | clocks from an interrupt event to the first ISR instruction | measured on the bench: EF-153 (the branch costs 4 clocks to a cog ISR, 13..20 to a hub ISR) and EF-154 (a `CT1` event reaches a cog ISR 8 or 9 clocks after its target), via VO-J-061 (`external-sources/hardware-verification/VERIFICATION-OPPORTUNITIES.md:114`) |

## Second pass (carried out 2026-12-01)

These are the 2025 groups the first pass left undecided, on Stephen's word of 2026-12-01. The method is the same. The
last commit before these moves is `a1494af7`, so every tracked path here restores with `git show a1494af7:<path>`.
References were redirected in the same commit, and a live-reference grep was run for each file beforehand. All files
were read whole except two. `idiom-extraction-report.md` and `P2-Object-Architectural-Patterns-Analysis.md` were read
in part, and each keeps one format throughout.

Counts: **keep-live 0 · merge 0 · archive-tracked 14 · archive-ignored 16 · delete 1** (= 31), plus the amended row 26.
One file is left in place because it has no git restore path.

| # | Path | Decision | Destination | Reason | Live refs redirected |
|---|---|---|---|---|---|
| S1–S13 | ING/`COMPLETE-PATTERN-AUDIT-730-FILES.md`, `p2-complete-pattern-catalog.yaml`, `idiom-extraction-report.md`, `IDIOM-EXTRACTION-SUMMARY.md`, `P2-Object-Architectural-Patterns-Analysis.md`, `OBJECT-PATTERN-ANALYSIS-INDEX.md`, `object-patterns-supplemental-analysis.md`, `PATTERN-INTEGRATION-PLAN.md`, `source-code-study-domains.md`, `p2-object-pattern-catalog.yaml`, `object-pattern-template.yaml`, `patterns-meta-context.yaml`, `example-pattern-single-object.yaml` | archive-tracked, as one folder | ING/`archived/pattern-analysis-2025/` (with a README) | the 2025 pattern-analysis family. Every referrer is inside the family or dated history. It is kept tracked because served pages carry its unmeasured corpus statistics, filed as **F-735**. Moved together so its relative links still resolve | none (no live referrer) |
| S14 | ING/`NARRATIVE-GENERATION-COMPLETE.md` | archive-tracked | ING/`archived/` | already bannered HISTORICAL; kept as provenance for the digit-density gate's exemptions | `.claude/skills/ingest-source/SKILL.md:201`; `engineering/tools/validation/audit-extraction-digit-density.py:111` (a comment) |
| S15 | ING/`ABOUT.md` | archive-ignored | ING/`archive/` | not the folder's live context. It calls the PDF the "PRIMARY AUTHORITY" over the DOCX (`:11-16`), the reverse of the audit of record. Its counts ("119 unique mnemonics", "114 pages") are refuted or unmeasured | none |
| S16 | ING/`CLEANUP-NEEDED.md` | archive-ignored | ING/`archive/` | 2025-09-02 to-do; "10,771 paragraphs" refuted (`sources/pasm2-manual/pasm2-manual-complete-extraction-audit.md:37`: 10,867) | none (mentions in `sources/silicon-doc/` records are dated text) |
| S17 | ING/`debt.md` | archive-ignored | ING/`archive/` | dated 2025-08-31; unmeasured metrics and wishes, no P2 fact | `engineering/knowledge-base-debt.md:93` |
| S18 | ING/`IMAGE-ENHANCEMENT-PLAN.md` | archive-ignored | ING/`archive/` | 2025 plan; the Spin2 half is done (`sources/spin2-v51/assets/SPIN2-ENHANCEMENT-COMPLETE.md`), the Silicon half overtaken (34/34 media) | none |
| S19 | ING/`NARRATIVE-TEXT-STATUS.md` | archive-ignored | ING/`archive/` | 2025 status of the deprecated narrative form | none |
| S20–S25 | ING/`ingestion-metadata/` (`README.md`, `extraction-health-status.md`, `EXTRACTION-INDEX.md`, `EXTRACTION-INDEX-V2.md`, `V1-TO-V2-MIGRATION-AUDIT.md`, `V2-MIGRATION-COMPLETE.md`) | archive-ignored; folder removed | ING/`archive/ingestion-metadata/` | 2025-08 scaffolding. Unmeasured percentages; per-document counts superseded by the audits of record; the V1 folder it migrates is gone | none live. `.claude/project-structure.md:59` names `EXTRACTION-INDEX-V2.md`, but nothing reads that file and none of its paths resolve (a discovery) |
| S26–S31 | SRC/`silicon-doc/` six PDF-era derived files | five archive-ignored, one deleted | SRC/`silicon-doc/archive/` | `sources/silicon-doc/RETIRED-2026-12-01-LEGACY-ANALYSES.md`, second table. The audit of record's "agrees" was wrong for three; amended there | `work-modes/central-repository-build.md`, `methodology/central-repository-build-methodology.md`, `work-modes/download-on-demand-api.md:168` |
| — | CA/`INSTRUCTION-COVERAGE-FINAL-UPDATE.md` | archive (amended row 26) | CA/`archive/` | Stephen's word, 2026-12-01: backed up, moved with `mv`, bannered ARCHIVED | `central-analysis/README.md` |
| — | ING/`enriched-instructions.zip` | **delete** | — | Never in git (`.gitignore:230` `*.zip`). It held 115 instruction YAML stubs of about 700 bytes each, 2025 copies of KB instruction pages in the old format; the enrichment was never done. First moved to `archive/` on Stephen's word, then deleted with its backup on his word the same day: "they've caused problems in the past by being a distraction to our audit the live .yamls" | none |
| — | ING/`enriched-instructions/` (`README.md`, `enrichment-status.md`) | archive-ignored | ING/`archive/enriched-instructions/` | the 2025-09-22 work order for the zip's stubs; read as a live to-do ("will be integrated in a future release") and names a `knowledge-base/P2/` path that no longer exists | none live. `INGESTION-PERSPECTIVES-STUDY.md:46` is a dated study row. `engineering/tools/fix-enriched-categories.py` targets the stubs; it is a 2025 one-off |
| — | ING/`enriched-instructions/pasm2-narratives/` (115 files) | **delete** | — | git-ignored (`.gitignore:246`), so no restore path. The zip's stubs after the 2025-10-20 run of `fix-enriched-categories.py` (`group:` became `category:` plus `oneliner:`). Deleted on Stephen's word, 2026-12-01, with the zip, and with the script's own 2025-10-20 backup under `.backups/`. The script now targets a folder that no longer exists | `engineering/tools/fix-enriched-categories.py:12` (a spent 2025 one-off) |

**Nothing carried across.** Each candidate in these files is already in a current record, or is a count nobody
measured:
- Silicon Doc facts: the capture, the instruction CSV and the bench ledger.
- Style guides: `engineering/standards/documentation-standards/*-style-guide.md`.
- Image IDs: `sources/spin2-v51/assets/SPIN2-ENHANCEMENT-COMPLETE.md`.
- Corpus statistics: not facts, so not carried; the served copies are F-735.
- Wishes in `debt.md`: not P2 facts.

**Errata found on the way.** The PDF rendering of v35 says a branch costs "at least five" clocks
(`p2-documentation.txt:632`); the DOCX rendering says four. This is added to E-035 as a further side.
