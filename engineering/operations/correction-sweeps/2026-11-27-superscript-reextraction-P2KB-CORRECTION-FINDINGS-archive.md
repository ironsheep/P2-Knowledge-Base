# P2KB Correction Findings — Archive: closed 2026-11-27, the superscript re-extraction

**This is an archive, not the register.** It holds the three findings closed on 2026-11-27 by the
re-extraction of the Hardware Manual and the PASM2 Manual with superscript runs marked, and by the
re-run of the checks the retirement of the loose `sources/` files was waiting on: F-332, F-341,
F-719. The live register is `engineering/operations/P2KB-CORRECTION-FINDINGS.md`, and it carries
open work only.

The evidence for the first two closings is in each source's audit of record:
`sources/p2-hardware-manual/p2-hardware-manual-complete-extraction-audit.md` §7 and
`sources/pasm2-manual/pasm2-manual-complete-extraction-audit.md`, section "2026-11-27 —
re-extraction with superscript runs marked"; the supersession and the files not to read are in each
folder's `SUPERSEDED-BY-2026-11-27-REEXTRACTION.md`.

---

### F-719 — the PASM2 Manual's captures fuse Word superscript footnote digits onto the text before them (`Hub1 and PC`, `5–122 / 14–322`), the F-332 class in a second formal source — `RESOLVED` (found 2026-11-27; closed 2026-11-27)
> **KB decision:** not KB: no fused value is in `deliverables/ai/P2/`
> **Closed 2026-11-27:** re-extracted beside the old files as `pasm2-manual-text-2026-11-27.txt` and
> `complete-pasm2-manual-reference-2026-11-27.md` (`docx_walk.py --mark-superscript --text-form
> banner`). `audit-docx-superscript-fusion.py` on the new pair: 230 of 230 superscript runs marked,
> 0 fused, exit 0; on the old pair: 0 of 230, 448 fused occurrences, exit 1. Parity: with each
> `^{…}` written back as a bare digit, every changed line equals its old line (204 of 204 in each
> file); only the headers differ. `audit-extraction-digit-density.py --all` CLEAN 72. The other
> carriers in the folder (`pasm2-manual-narrative.txt`, `extracted-instruction-tables.json`,
> `ENCODING-UPDATE-SUMMARY.md`, fifteen `updated-yamls/` files and `updated-yamls.zip`) are listed in
> the SUPERSEDED-BY note as "do not read". The served-KB comparison (every fused string, and the
> JSON escape form) found no hit.

**Location:** `engineering/ingestion/sources/pasm2-manual/complete-pasm2-manual-reference.md:3870-3873`
(the CALLA/CALLB family rows: Write column `Hub1 and PC`, Clocks column `5–122 / 14–322`); the same
string is in `pasm2-manual-text.txt`, `pasm2-manual-narrative.txt` and `updated-yamls/callb.yaml`
in that folder (`grep -rlF '5–122 / 14–322'`, 2026-11-27).

**Mechanism:** the DOCX (`Propeller 2 Assembly Language (PASM2) Manual - 20221101.docx`) carries
230 runs whose own `w:rPr` sets `w:vertAlign w:val="superscript"`, of 25,163 `w:r` (XML parse,
2026-11-27). The capture joins each run's text onto the text before it, so the clock range the manual
prints as 5–12² / 14–32² reads as `5–122 / 14–322` and the footnote 1 marker on `Hub` reads as
`Hub1`. Same mechanism as F-332 (the Hardware Manual, 49 such runs).

**Exposure:** every task that reads the PASM2 captures for a value: the instruction-CSV
reconciliation and the instruction-timing sweep read these tables. Whether a fused value reached
`deliverables/ai/P2/` is not yet measured; the comparison step searches for every fused token the
fusion audit lists, and any hit is filed here as its own entry.

**Proposed correction (ingestion head, not a YAML edit):** re-extract the PASM2 Manual with the
superscript runs marked (`^{…}`), each new file beside its old one, the supersession recorded in
`sources/pasm2-manual/SUPERSEDED-BY-<run date>-REEXTRACTION.md`; every other file in the folder that
carries a fused token is listed there as superseded by a named file or as "carries fused values; do
not read". Closes when the fusion audit reports 230 of 230 marked on the new captures.

---

## WRPIN D-operand field map: three field descriptions wrong in the YAML, ten mode numbers footnote-fused in an ingestion artifact (2026-08-24, `KNOWLEDGE-GAPS` pass-6 catch-up) — F-331, F-332 (the section's heading moved here with its last live entry; F-331 was archived earlier)

> **Origin.** The pass-6 gap-ledger catch-up read the WRPIN bit-field map in both 2026-08-24
> repaired captures (P2 Datasheet pp.23-25, P2 Hardware Manual Tables 16-25) to close
> `KNOWLEDGE-GAPS.md` **G-001** and **G-008**. Both defects below were found while doing that
> reading. **Nothing is fixed in this filing.**

### F-332 — the P2 Hardware Manual's table artifact carries ten six-digit `%SSSSS` values for a five-bit field, with no reconciliation note — `RESOLVED` (closed 2026-11-27)
> **KB decision:** not KB: the table artifact in the ingestion tree
> **Closed 2026-11-27:** re-extracted beside the old files as `p2-hardware-manual-text-2026-11-27.txt`
> and `complete-tables-reference-2026-11-27.md`; the ten values read `00100^{1}` … `11110^{1}` (new
> tables `:288-294`, `:311`, `:312`, `:314`) and the R1/R2 reading sits directly below Table 25
> (`:317-324`). `audit-docx-superscript-fusion.py`: 49 of 49 marked, 0 fused, exit 0 on the new pair;
> 0 of 49 and 77 fused, exit 1, on the old pair, with all ten values listed. Parity: every difference
> is a superscript removal, a header or title line, or the Table 25 reading.
> `audit-extraction-digit-density.py --all` CLEAN 72. The served-KB comparison found none of the ten
> (the near-hit is still the unrelated COGINIT `%010001`). The "wider question" below is answered:
> the Hardware Manual has 49 superscript runs, every one a footnote or table-note mark.

**Location:** `engineering/ingestion/sources/p2-hardware-manual/complete-tables-reference.md:287-314`
(Table 25) and the same table in
`engineering/ingestion/sources/p2-hardware-manual/p2-hardware-manual-text.txt:1030-1036, 1053, 1054, 1056`.

**Ten values, each a 5-bit mode with its superscript footnote `¹` fused on:** `001001` `001011`
`001101` `001111` `010001` `010011` `010101` `110111` `111001` `111101` — correctly
`%00100¹` `%00101¹` `%00110¹` `%00111¹` `%01000¹` `%01001¹` `%01010¹` `%11011¹` `%11100¹`
`%11110¹`, footnote 1 being *"OUT signal overridden"* (the artifact carries that footnote
immediately below the table).

**This is a known, already-adjudicated class — and the adjudication is in the wrong file.** The
`p2-datasheet` artifact names the identical defect as reconciliations **R1** and **R2**
(`sources/p2-datasheet/complete-tables-reference.md:49-50`), decided by three of four extraction
paths plus a visual read of the rendered pp.34-35, and its **R8** even records that "The Hardware
Manual's DOCX (Table 9) carries the identical fusion, so this reconciliation applies to both
sources" — for Table 9's `INA`/`INB` only. **No such note exists anywhere in the Hardware
Manual's own artifact** (a case-insensitive search of that file for *footnote*, *superscript*,
*reconcil*, and *OUT signal overridden* returns nothing).

**KB impact: NONE today — recorded so it stays that way.** No fused value reached
`deliverables/ai/P2/` (grepped for all ten; the only near-hits are COGINIT mode bits in
`spin2/patterns/implementation/spin2_cog_management.yaml`, unrelated). The exposure is forward:
an agent deriving smart-pin YAML from the Hardware Manual artifact alone gets `%001001` for
pulse/cycle output.

**Proposed correction (ingestion head, not a YAML edit):** add the R1/R2 reconciliation note to
`sources/p2-hardware-manual/complete-tables-reference.md` beside Table 25, in the form the
datasheet artifact already uses. **Wider question worth one pass:** the DOCX walk drops
superscript markers into the adjacent numeral generally — Table 9's `INA1`/`INB2` is the same
mechanism, so Table 25 is unlikely to be the only other instance.

---

### F-341 — six of our own derived analysis documents sat at the root of `engineering/ingestion/sources/`, repeat the pull-up mislabel F-321 exists to kill, and were inside the fidelity gate's declared *Parallax documentary* truth root — moved out 2026-11-13 — `RESOLVED` (closed 2026-11-27)
> **KB decision:** not KB: the derived analysis files in the ingestion tree
> **Closed 2026-11-27, the owed re-run done:** each of the nine moved files exists at its new path
> (`engineering/analysis/archived/` ×7, `engineering/ingestion/methodology/CROSS-SOURCE-CONNECTION-TEMPLATE.md`,
> `engineering/quickbytes-integration/quick-bytes-discovery-manifest.md`), none exists at its old
> path, and `engineering/ingestion/sources/` holds no loose file but an untracked `.DS_Store`. One
> `grep -rn -F "sources/<name>"` per file (excluding `.git`, `.backups`): **0 live references**. The
> only remaining hit outside history files is `DOCUMENT-LINEAGE.md:50`, which is the retirement note
> itself. History files that still name the old paths and are not edited, under this entry's own
> classes: `analysis/2026-08-26-yaml-differential-read.md:390`;
> `analysis/2026-10-08-p2kb-close-out-evidence/gaps-groupC-specs.md:198`, `:214`, `:355`, `:356`;
> the correction-sweep archives; `planning/P2KB-EVIDENCE-TRUST-SPRINT-PLAN.md:117-120`; the sprint
> plans `INGESTION-COMPLETION-AND-PARALLAX-CONFLICTS-SPRINT-PLAN.md:501-506`,
> `YAML-CONSTANT-FIDELITY-SPRINT-PLAN.md:295`,
> `history/sprints/P2-CAPABILITY-COVERAGE-AND-APP-NOTE-ROSTER-SPRINT-PLAN.md:172`, `:245` and
> `ingestion/plans/hardware-yaml-enhancement-sprint-plan.md:147-150`, `:407` (a sprint plan dated
> 2025-12-27, never revised); `INGESTION-PERSPECTIVES-STUDY.md:41`, `:59`, `:66`, under its own dated
> redirect notes.

**CLOSED — the six are retired out of `sources/` (Stephen, 2026-11-10, "yes A" twice: F-341 joins Phase 1; disposition A, retire). Move applied 2026-11-13; only the arbiter's re-run of the checks below is owed.** This block is the entry's current state; the quoted blocks beneath it are dated history and are deliberately **unedited** — the F-321-era blockquotes keep their original counts and present tense ("sit at `sources/` top level", "still open", "owed").

- **Moved (`git mv`, filenames unchanged)** from `engineering/ingestion/sources/` to the tracked `engineering/analysis/archived/`: `p2-addon-board-circuit-knowledge.md`, `p2-board-addon-compatibility-matrix.md`, `p2-board-pin-mapping-knowledge.md`, `p2-board-power-analysis-matrix.md`, `p2-complete-signal-flow-matrix.md`, `p2-hardware-validation-checklist.md`. Each now opens with a **5-line** header (four blockquote lines and a blank): our own derived analysis, no Parallax source, unverified, not for citation, superseded by the `hardware/` YAMLs, retired 2026-11-10. Nothing else in them changed, so **every line number in them has moved down by 5** — the `:100`, `:127`, `:62`, `:65`, `:79`, `:84`, `:198`, `:102`, `:150`, `:191` anchors quoted below are the old numbers.
- **Counts reconciled.** The quoted blocks say *"four files"* (three places), *"six"* (two) and *"twelve loose files"*. Four was the number examined when the invented part numbers were found (the four files whose sites were cut in the 2026-08-26 table); **six is the number that existed and the number moved.** Twelve was the loose-file count of 2026-08-25; at 2026-11-10 the tracked loose files at the `sources/` root were nine — these six plus three — and after this move **three remain**: `CROSS-SOURCE-CONNECTION-TEMPLATE.md`, `FINAL-CLEANUP-COMPLETE.md`, `quick-bytes-discovery-manifest.md`. Those three were outside the ruling and were **not** moved under F-341; Stephen ruled on them separately on 2026-11-13 ("yes A"): the template went to `engineering/ingestion/methodology/`, the status note to `engineering/analysis/archived/` with a provenance header, and the manifest to `engineering/quickbytes-integration/`. The `sources/` root now holds no loose file.
- **The four further unverified part numbers** (#64028, #64029-as-combo, #40003, #40007) were not repaired; the files that carry them are retired under a header that says they are unverified and not for citation.
- **Live pointers redirected:** `engineering/ingestion/DOCUMENT-LINEAGE.md` (the *Board × adapter* line, now pointing at the `hardware/` YAMLs and the board guides they cite; the #64032 row, now at the new path and marked retired analysis); `engineering/ingestion/KNOWLEDGE-GAPS.md` G-019 (`:155`→`:160`, `:395`→`:400`) and G-020 (`:143`→`:148`); a dated note on `engineering/ingestion/INGESTION-PERSPECTIVES-STUDY.md` (its two proposals to register these files are not carried out). Dated history files (sprint plans, the 2026-08-26 and 2026-10-08 analyses, the correction-sweep archives, `P2KB-EVIDENCE-TRUST-SPRINT-PLAN.md`) still name the old paths and are not edited.
- **Instrument:** `engineering/tools/validation/audit-constant-fidelity.py` path comments now say where the files went; `truth_candidates()` takes a `roots` parameter (default `TRUTH_ROOTS`), and the structural control that asserted its own output now runs it over a scratch root holding a loose `.md` and `x/y.md` (loose excluded, `x/y.md` kept). With `MIN_DEPTH_BELOW_ROOT = 0` in a scratch copy that control FAILS; as shipped it passes. The audit's overall result is unchanged by the move.
Status: `RESOLVED` — the move and redirects are applied, and the re-run of the checks above was done on 2026-11-27 (closing note under the heading). (The older `PARTIAL` status line in the quoted history below is superseded by this one.)

- **Summary row:** this entry's heading and status are its only summary line in this file; the `Not YAML` row of the 2026-09-22 drain-gate table above lists F-341 as a dated classification and is left as written.

> 🔴 **F-341 IS SHARPER THAN "LATENT" — THOSE FILES INVENT PARALLAX PART NUMBERS. Confirmed by
> Stephen 2026-08-26.**
>
> Asked whether our board coverage was complete, the inventory turned up three part numbers with
> **zero occurrences in any ingested source directory** — i.e. in any actual captured Parallax
> document. They exist only in the loose analysis files at `engineering/ingestion/sources/`:
>
> | Invented | Where it appears | What it actually is |
> |---|---|---|
> | **#64025 "LED Board"** | `p2-hardware-validation-checklist.md:102`, `p2-board-power-analysis-matrix.md` | **does not exist** — the real board is **#64006C LED Matrix** |
> | **#64026 "7-Segment Display"** | `p2-hardware-validation-checklist.md:150` | **does not exist** |
> | **#64027 "Switches Board"** | `p2-hardware-validation-checklist.md:191` | **does not exist** — switches are on the **#64006A Control** add-on |
>
> **Stephen, asked directly: "LED board, no. 7-segment, no. Switches, no."**
>
> **Why this is worse than a wrong name.** The inventions are *plausible* — they describe real
> capabilities (LEDs, a display, switches) that map onto real boards, at part numbers adjacent to
> the real #64019/#64020/#64029 range. And `#64027`'s validation section is headed **"Test 1:
> Pull-up Test"**, so the fabricated board carries the fabricated mechanism. A reader has nothing to
> catch it with.
>
> **None of the four files names a Parallax document anywhere.** Their headers are
> *"Comprehensive testing procedures…"*, *"Complete power budget calculations…"*, *"Complete
> cross-reference for automatic code generation"* — authored analysis, with no provenance, sitting
> in the directory reserved for captured sources. **Location is doing the work of attribution.**
>
> 🟢 **CONTAINMENT VERIFIED: zero leakage.** `grep -rl` for all three across `deliverables/ai/P2/`
> returns **0 files**. The shipped KB never carried them, and «#305» had already excluded loose
> root files from the fidelity tool's truth side. The damage is confined to the ingestion tree.
>
> **Still open, and it is a scope call:** the four files remain where sources live, they still assert
> the pull-up mislabel, and the compatibility/power matrices cross-reference boards that do not
> exist — so anything derived from them is derived from fiction. Options: correct them in place and
> relabel as analysis, relocate them out of `sources/`, or retire them. **Not actioned pending
> Stephen's decision.**
>
> 🟢 **THE INVENTED-PART-NUMBER HALF IS CLOSED 2026-08-26 («#323»).** Stephen's standing rule —
> *"no fabricated names in the KB tree, delete invalid names outright"* — settled the disposition
> without needing a further decision, so it was executed. **Every `#64025` / `#64026` / `#64027`
> site in the repository was worked**, which was more than the three the finding names:
>
> | File | What was there | What was done |
> |---|---|---|
> | `sources/p2-hardware-validation-checklist.md` | three validation sections (`:102`, `:150`, `:191`), incl. the `#64027` "Pull-up Test" that carries the F-321 mislabel | sections deleted, dated removal note left in place |
> | `sources/p2-board-power-analysis-matrix.md` | three power-analysis sections, two `case` arms in worked code, five Quick-Reference rows | all deleted, removal note left |
> | `sources/p2-complete-signal-flow-matrix.md` | three signal-path sections, a VIO-load `case`, three `ADDON_*` constants, an impedance-detect routine returning two of the invented boards | all deleted, removal note left |
> | `sources/p2-board-addon-compatibility-matrix.md` | three grid rows, five detailed configurations across two boards, three power rows, three `case` arms | all deleted, removal notes left |
> | `plans/quick-bytes-ingestion-plan.md` | `parallax_id: "64025"` against **"P2 RTC Add-on Board"** | **corrected to `64013`** — the real part number, from `sources/edge-breakout-board/edge-breakout-board-narrative.txt:137` |
> | `knowledge-base/P2-support/extractors/hardware-specs-extractor.py` | a YAML **generator** with all three baked in, emitting them under `source: P2 Documentation Collection` | the three entries deleted, note left |
>
> **Deleted rather than relabelled, deliberately.** The nearest real boards are the **#64006C LED
> Matrix** (an 8×7 Charlieplexed grid driven on 8 pins) and the **#64006A Control** add-on (four
> buttons and four LEDs); there is no 7-segment board in the #64006 series at all. The removed pin
> maps, currents and test procedures described none of those, so relabelling would have attached
> fabricated numbers to real boards — a worse defect than the one being fixed.
>
> After: `grep -rn '64025\|64026\|64027'` across the repository returns **no hit that presents a
> board**. Every surviving occurrence is one of four kinds: a dated removal note at the site the
> content was cut from, the `#64013` correction comment, the sprint plan's task row, or this
> register's own documentation above. Deliberately stated as classes rather than a count — the
> count changes every time this register is edited, and a self-referential tally is stale the
> moment it is written. (Arbiter check, «#323»: the figure first written here was 11; the live
> number was already 15, because writing the table above added hits to the thing being counted.)
>
> **Two halves remain open**, both unchanged by this pass: the four files still sit at
> `sources/` top level asserting the pull-up mislabel (the relocate-or-repair-or-retire call), and
> the *same class* of unverified part numbers survives in them — `#64028` "Buttons Board",
> `#64029` relabelled "Switches and LEDs Combo", `#40003` "Protoboard", `#40007` "Digital I/O
> Board". Those four were left strictly alone because Stephen confirmed three numbers, not seven,
> and «#323» would have been widening its own scope to act on them.

> 🔴 **THE LATENT DISARM WENT ACTIVE, EXACTLY AS THIS FINDING PREDICTED — and is now closed
> at the instrument (2026-08-25, «#305»).** This entry says the disarm is "a shape away, not a
> policy away". «#305» changed the shape (the harvest had to read the current-edition v55
> table, whose rows put the name in column 2), and with the repaired parser and no guard,
> `p2-complete-signal-flow-matrix.md:100` — a **signal-flow** table whose last cell happens to
> hold a constant name — defined `P_PWM_SAWTOOTH` as **"P38"**, the pin number in the
> neighbouring cell. One of our own derived documents teaching the instrument our own
> inference, in the first run after the shape changed.
>
> **Closed structurally, not by a list of six names.** An ingested source **is a directory**:
> every real source under `sources/` lives in its own folder because that is what the ingestion
> process creates, so a loose file at the root of a truth root was put there by something else
> and is not an ingested source document (`MIN_DEPTH_BELOW_ROOT`). That rule excludes all
> **twelve** loose files at `sources/` top level, not just these six, and it catches the next
> stray file without an edit. A second, independent guard bounds the name cell to the first two
> columns — a constant in the last column is a *use*, not a definition. Both carry negative
> controls, including the exact `P_PWM_SAWTOOTH | P38` row.
>
> **`TRUTH_ROOTS` was NOT widened or narrowed** — the roots are unchanged; only what counts as
> a file inside them is now defined.
>
> **Still open, and it is the half this finding actually asked for:** the six documents remain
> at `sources/` top level, still asserting a 15 kΩ internal pull-up the P2 does not have. The
> instrument can no longer be misled by them; a reader still can. Relocating them to a derived/
> analysis area, or repairing them against the Datasheet legend, is unchanged and unowned.
>
> Status: `PARTIAL` — instrument disarm closed and controlled; the invented-part-number half
> is closed at every site in the repository (2026-08-26, «#323» — see the boxed note under
> F-356); the content relocation, and the four further unverified part numbers those files
> carry (#64028, #64029-as-combo, #40003, #40007), are owed.

> **The six**, all at `engineering/ingestion/sources/` top level, all self-describing as
> generated cross-references rather than Parallax publications:
> `p2-board-addon-compatibility-matrix.md` · `p2-complete-signal-flow-matrix.md` ·
> `p2-hardware-validation-checklist.md` · `p2-board-power-analysis-matrix.md` ·
> `p2-board-pin-mapping-knowledge.md` · `p2-addon-board-circuit-knowledge.md`.
> Their own subtitles give them away — *"Complete cross-reference for automatic code generation"*,
> *"Comprehensive testing procedures"*, *"Knowledge Base"*. No Parallax document is named on any
> of them.
>
> **What they assert.** The F-321 mislabel, verbatim and repeatedly:
> `p2-complete-signal-flow-matrix.md:127` *"WRPIN(pin, P_HIGH_15K) ' 15kΩ pull-up"*, `:62`
> *"Input Type: Digital with internal pull-up"*, `:65` *"220µA through pull-up when pressed"*;
> `p2-board-power-analysis-matrix.md:79` *"Internal pull-up: 15kΩ to 3.3V"*;
> `p2-board-addon-compatibility-matrix.md:84` *"8 × 220µA pull-up current = 1.76mA"*;
> `p2-hardware-validation-checklist.md:198` *"Enable internal pull-ups"*. The P2 has no such
> component — `P_HIGH_15K` selects **drive strength**, per the Datasheet p.24 Pin Mode Legend
> (`p2-datasheet-text.txt:1139-1147`). The 220 µA and 1.76 mA figures are stated by no Parallax
> source.
>
> **Why it is more than stale prose.** `audit-constant-fidelity.py` scopes its truth side to
> `TRUTH_ROOTS = [ingestion/sources, ingestion/smart-pins-catalog]` with a comment explaining that
> an unauthoritative source does not add a wrong answer, it **DISARMS the check** — that is why
> `external-inputs/` was excluded. These six are unauthoritative and are *inside* the root.
> **Measured today: they contribute 0 entries to the truth table**, because their pull-up lines do
> not happen to match `ROW_RE` or `BULLET_RE`. The disarm is latent, not active — a shape away, not
> a policy away.
>
> **What is owed.** Decide what these files are and put them where that is true: relocate to a
> derived/analysis area outside `sources/`, or repair them against the Datasheet legend and label
> their provenance. Either way they must stop reading as Parallax documentary sources.
> **Same class as the arbiter's F-322 correction** — a derived extract inside the ingestion tree
> mistaken for the source it was derived from. Two instances in two days makes it a class, not an
> accident: an audit of what actually lives under `ingestion/sources/` is owed.
