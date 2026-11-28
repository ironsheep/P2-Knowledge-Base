# Narrative Improvements TODO

This document catalogues narrative improvements to add more detail in future revisions.

---

## ALTx "operate identically in cog-exec and hub-exec" has no source beyond "not forbidden" (OPEN)

Found 2026-11-27 by `engineering/ingestion/central-analysis/DESIGNER-PROVENANCE-AUDIT.md` §7 (PL-3).
`part-i/chapter-06-address-modes.md:471` (and `CHANGELOG.md:295`) says the ALTx instructions operate
identically in both modes. The Silicon Doc's HUB EXECUTION section (`silicon-doc-text.txt:353-358`) only
lists what cannot be used in hub execution, and no ALTx is on it; no document states that they behave
identically there. Re-word to what the document supports ("not in the hub-execution forbidden list"). For
the next documentation pass.

---

## Hub RDLONG/WRLONG "shapes" timing — hardware study TABLED (OPEN)

**Status:** ⏳ Tabled 2026-07-21 — the RDLONG half is measured on real P2; parked pending a decision to pursue hub-timing enrichment. (Was todo #203; relocated here as it has no pending action.)

A hardware study of how the *shape* of a hub read changes its cost was run on real P2 silicon (2026-07-12) and written up: 8 RDLONG shapes (single / consecutive-inline same+seq / REP same+ptra++ / DJNZ / SETQ-block / RDFAST+RFLONG), dual-tail (prove-true + prove-false) design, clean results. Artifacts — harness + logs + writeup — in `engineering/document-production/manuals/p2-assembly-language-manual/audit/verification-tests/hub-rdlong-shapes-timing/` (`STUDY.md`, `SPEC.md`, `hub-rdlong-shapes.spin2`).

**Not acted on by design.** To become source-of-truth it should be *paired with ~3 more hardware runs* — **WRLONG** (the write counterpart) and other RD/WR variants — to complete the hub-access-timing picture. Only then: route to Chip Gracey for confirm → fold into the KB hub-timing YAMLs + Assembly Ref ch04/SETQ/RDLONG/WRLONG → replicate to the empirical ledger (EF-NNN). Would add technical depth but is **not necessarily needed**. Surfaced by Rayman forum #68 + F-FB06 (the Silicon Doc gives no consecutive-RDLONG cadence).

---

## Platform-migration doc drift (OPEN)

**Status:** ⏳ Open — surfaced 2026-06-25 during the v3.1.0 dead-filter cleanup.

Two of this manual's docs still describe the retired `p2kb-pasm2-*` fork pipeline as current (the manual migrated to the shared platform stack on 2026-06-10):

- **`TEMPLATE-THEORY-OF-OPERATIONS.md`** — documents the old pasm2 filter/template pipeline as the active stack. Rewrite to the platform stack: `p2kb-platform-*` filters + the `p2kb-pasm2-local` / `p2kb-pasm2-diagrams` overlays + the 2 surviving `p2kb-pasm2-entry-*` filters. Substantial.
- **`style-guide.md` §7.4.2** (~L552) — says the 15%-min table column width "is enforced in the `p2kb-pasm2-tables.lua` filter"; that filter was removed. Confirm whether the min-width logic now lives in `p2kb-platform-tables.lua` and update the name (or relocate the note).

Cross-manual instances of this same migration drift are tracked in the Document Production punch list (`engineering/document-production/PUNCH-LIST.md`).

---

## Prose mnemonic style — backtick vs plain (OPEN)

**Status:** ⏳ Open — surfaced 2026-06-29 during the v3.1.1 release review.

Mnemonics in narrative prose render two ways: ~44 in Part I are backtick-wrapped (monospace, e.g. `` `RDLONG` ``) while others are plain (uppercased by `p2kb-platform-mnemonic-bold.lua`). The same mnemonic can appear both ways even within one paragraph — §1.4.4 shows `` `REP` `` (monospace) and plain REP. Decide one convention for prose mnemonics — plain uppercase (matching the filter) or backtick-monospace — and sweep Part I prose to it. Manual-wide; deliberately out of scope for the v3.1.1 patch that surfaced it.

---

## ~~Instruction Entry Header Format Audit~~ ✅ COMPLETED

**Status:** ✅ Completed 2025-12-04

All 314 PASM2 manual entries audited and updated with correct header format including color bar headers.

---

## ~~Related Links Audit~~ ✅ COMPLETED

**Status:** ✅ Completed 2025-12-04

Related links audited and fixed to use correct anchor targets for multi-instruction blocks.

---

## ~~Colored Vertical Bars for Entry Types~~ ✅ COMPLETED

**Status:** ✅ Completed 2025-12-04

Color bar headers implemented:
- **Instructions** - Red (`\colorbar{red}`)
- **Directives** - Amber (`\colorbar{amber}`)
- **Constants** - Violet (`\colorbar{violet}`)

All 314 entries updated with appropriate color bars.

---

## ~~Missing Diagrams (Part I)~~ ✅ COMPLETED

**Status:** ✅ Completed 2025-12-04

### Implemented Diagrams:
- ✅ 8-COG overview
- ✅ COG memory map ($000-$1FF)
- ✅ Special register map ($1F0-$1FF)
- ✅ Hub memory map (512KB)
- ✅ LUT memory layout

### Not Needed:
- ⊘ Egg beater timing - Text explanation in section 4.3.1 is sufficiently clear; diagram would be redundant

---

## ~~CORDIC Pipelining~~ ✅ COMPLETED

**Status:** ✅ Completed 2025-12-04

**Location:** Part I Chapter 5, Sections 5.1.3-5.1.6

**What was added:**
- ✅ 5.1.3 CORDIC Pipelining - Hub rotation access (8 clocks per COG), 6-7 ops in flight
- ✅ 5.1.4 The Pipeline Phases - Fill/steady-state/drain pattern with code examples
- ✅ 5.1.5 Result Retrieval Timing - GETQX/GETQY stalling, POLLQMT for non-blocking check, Event 15
- ✅ 5.1.6 Practical Pipelining Example - Complete rotate_points example with all three phases
- ✅ Performance comparison (3× speedup for pipelined vs sequential)
- ✅ Corrected previous misinformation about "queue depth of one"

---

## ~~PASM Code Examples - Right Edge Comments~~ ✅ CLOSED

**Status:** ✅ Closed 2026-09-22 («#348») — superseded by an automated gate.

This item predates the code-line-length gate. `audit-code-line-length.py` now measures every code
line in every master against this manual's `code_line_budget_K` (76, from `MANUAL-DESCRIPTOR.md`),
and it is **GREEN across all 44 files**. An over-long code line is now caught mechanically at
prepare time rather than by eye, and the standing rule is to shorten the content — never to
reintroduce wrapping.

---

---

## ~~DEBUG Instruction Chapter~~ ✅ COMPLETED

**Status:** ✅ Completed 2025-12-04

**Location:** Part I Chapter 5, Section 5.9

**What was added:**
- ✅ 5.9.1 DEBUG Fundamentals - Compile-time directive, basic syntax
- ✅ 5.9.2 Value Formatters - UDEC/SDEC/UHEX/SHEX/UBIN/SBIN/FDEC with underscore convention
- ✅ 5.9.3 Sized Formatters - _BYTE/_WORD/_LONG suffixes
- ✅ 5.9.4 Array Formatters - BYTE_ARRAY, WORD_ARRAY, LONG_ARRAY, REG_ARRAY
- ✅ 5.9.5 Special Formatters - ZSTR, LSTR, BOOL, C_Z, IF/IFNOT
- ✅ 5.9.6 Visual Debug Displays - SCOPE, PLOT, TERM, LOGIC, BITMAP
- ✅ 5.9.7 Practical DEBUG Patterns - Loop watching, conditional, timing, memory dump
- ✅ 5.9.8 DEBUG Performance Considerations - Timing impact, mitigation, production builds
- ✅ 5.9.9 DEBUG and Multi-COG Programs - Interleaving, strategies
- ✅ Updated Key Concepts box with DEBUG-related items

---

## FIFO Knowledge Base Content ⊘ NOT FOR THIS MANUAL

**Status:** ⊘ YAML knowledge base upgrade - not part of this manual

**Location:** `engineering/knowledge-base/P2-support/components/fifo.yaml` and `deliverables/ai/P2/`

**Current state:** A minimal 44-line FIFO YAML exists in `P2-support/components/` but:
- May not be in the correct location (support folder vs main deliverables)
- Content is sparse compared to Silicon Doc source material
- Missing key technical details (FBLOCK, RFVAR/RFVARS, D[31] modes, depth formula)

**Needed:** Verify and correct FIFO knowledge base content:
- Determine correct location for FIFO YAML in deliverables structure
- Expand content to match Silicon Doc detail level (lines 6660-6850)
- Include FBLOCK instruction for dynamic buffer management
- Include RFVAR/RFVARS variable-length encoding tables
- Include D[31] wait/no-wait mode operation
- Include hub execution restriction (FIFO unavailable during hub exec)
- Include WAITX cleanup requirement before COGSTOP after WRFAST

**Source:** Silicon Doc v35 (p2-documentation.txt lines 6660-6850)

**Tracking:** This item belongs in knowledge base maintenance, not the P2 Assembly Language Manual punch list.

---

## ~~XBYTE Bytecode Engine~~ ✅ COMPLETED

**Location:** Part I Chapter 5, Section 5.7 (Hardware)

**Status:** ✅ Completed 2025-12-04

**What was added:**
- ✅ 8-clock execution cycle table with phase/activity/description
- ✅ LUT table format section (bits [9:0] address, bits [31:10] SKIPF pattern)
- ✅ Complete SETQ D pattern configuration table (all 9 modes)
- ✅ Compressed mode explanation (%ABBBB00xF)
- ✅ Flag control section (F bit → C/Z from bytecode index)
- ✅ SETQ2 for temporary mode switching
- ✅ Bytecode routine requirements (location, exit, stack constraints)
- ✅ Practical code examples (setup sequence, minimal routine)
- ✅ Performance comparison table (software vs XBYTE dispatch)
- ✅ Applications list (VMs, interpreters, command processors, etc.)

**Source:** Silicon Doc v35 (p2-documentation.txt lines 1964-2360)

---

---

## ~~Processor Boot Sequence Section~~ ✅ COMPLETED

**Status:** ✅ Completed 2025-12-04

**Location:** Part I Chapter 5, Section 5.8

**What was added:**
- ✅ Section 5.8 Boot Process with 7 subsections
- ✅ 5.8.1 Initial Chip State (clock, COGs, RAM, pins, counter, PRNG)
- ✅ 5.8.2 Boot Source Selection (resistor pull-up detection table)
- ✅ 5.8.3 Boot Pin Assignments (serial, SPI, SD card pinouts)
- ✅ 5.8.4 The Boot Sequence (step-by-step ROM booter flow)
- ✅ 5.8.5 Serial Loading Protocol (auto-baud, commands, validation)
- ✅ 5.8.6 Clock Configuration After Boot (code example, ASMCLK explanation)
- ✅ 5.8.7 Rebooting from Software (HUBSET reset)
- ✅ Updated Key Concepts box with boot-related items

**Source:** Silicon Doc v35 (p2-documentation.txt lines 9200-9500)

---

## Content Audit Against Parallax Documentation

**Location:** All Part I and Part II content

**Current state:** Content was generated from Silicon Doc and other sources, but has not been systematically audited against the Parallax-developed documentation to ensure completeness.

**Needed:** Final validation pass comparing our content against the Parallax ingestion source to identify:
- Any instructions, modes, or features we may have missed
- Edge cases or behaviors documented by Parallax but not in our manual
- Terminology differences that should be reconciled
- Any corrections or clarifications from official sources

**Source:** Parallax-developed content in ingestion sources

**Priority:** This should be one of the final tasks before release - a quality assurance check to ensure completeness.

---

## Reserved Words Appendix Audit

**Location:** Part III Appendix E

**Current state:** Appendix E exists with 449 words across 6 categories, but this may be incomplete compared to the full reserved word sets in the actual PASM2 and Spin2 compilers.

**Needed:** Audit Appendix E against the complete reserved words list in the Draft Parallax Manual to ensure:
- All PASM2 reserved words are included
- All Spin2 reserved words are included (or clearly noted as Spin2-only)
- No missing keywords, constants, or special identifiers
- Categories are complete and accurate

**Source:** Draft Parallax Manual (ingestion source) - contains authoritative reserved words list

**Priority:** Part of final content audit before release.

---

*Created: 2025-12-02*
*Last updated: 2025-12-04*

**Completion Summary:**
- ✅ Instruction Entry Header Format Audit (2025-12-04)
- ✅ Related Links Audit (2025-12-04)
- ✅ Colored Vertical Bars for Entry Types (2025-12-04)
- ✅ XBYTE Bytecode Engine (2025-12-04)
- ✅ Processor Boot Sequence Section (2025-12-04)
- ✅ CORDIC Pipelining (2025-12-04)
- ✅ Missing Diagrams - Part I (2025-12-04)
- ✅ DEBUG Instruction Chapter (2025-12-04)
- ⊘ FIFO Knowledge Base Content - Not for this manual (YAML upgrade task)
- [x] ~~**RE-AUDIT AGAINST HEAD — KB v1.20.0 (2026-09-20).**~~ ✅ **Done 2026-09-22 («#348»)** — and the class was far wider than this line. The CT-event proposition was stated at **twelve** sites across five files, four of them already correct; the eight wrong ones are fixed. The KB carried the same defect at **eight more sites in six files** that F-443 never reached (`addct3.long_description`, `jct1/2/3`, and four Spin2 timing entries) — filed and applied as F-447, because fixing the manual alone would have left the correction one regeneration deep. Full findings: `audit/periodic-audit-2026-09-22.md`.

### Open, carried to the next Assembly release (named expiry)

- [ ] **RE-AUDIT AGAINST HEAD — KB v1.26.0 (pushed 2026-11-10).** The contract-gaps release changed
  ~130 claims this master carries: BRK and GETBRK bit layouts, RCR's C, TRGINT under STALLI, Q read by
  MUXQ, ADDCT/ADDPIX/ADDSX, CALLA/CALLB pointer step, COGATN/COGID/COGSTOP fields, AUGS bits and bug
  status, CALLD relative form, FLTxx, the DJNF/DJNZ/IJNZ wording, the S-branch `##` offset, JNxxx event
  branches, branch-timing order, ONES, SAR, REP, the FIFO, CORDIC and interrupt windows, and the
  hardware chapter's event and cog-state text. Every site is a row in
  `engineering/planning/P2KB-CONTRACT-GAPS-MANUAL-REACH.md` (Manual = Assembly Language Reference),
  with the master file:line and what it says. Flagged by `release-yamls` §8 at the v1.26.0 publish:
  not re-rendered or re-audited here. This is the drift signal `document-audit` drains on this
  manual's next pass. Documentation work is suspended (Stephen, 2026-10-15), so this waits for its
  resumption.

- [ ] **LOC moves from Arithmetic to Branch in the categorical index.** `loc.yaml` carried `category: "Math and Logic"`, which is why Appendix C and `instruction-categories.md` group LOC under Arithmetic — the manual was faithfully following its source. The YAML was corrected to `Branch` on 2026-09-22 (F-452, «#351»), matching `calld`/`callpa`/`callpb`/`jmp`. The manual now lags its source by one category on one instruction. **Deliberately not re-staged**: the v3.1.9 PDF is already built, and one category move does not justify a Forge cycle. **Expiry: the next Assembly release**, where Appendix C's Arithmetic and Branch sections and `instruction-categories.md` both need the row moved. Recount the per-category totals when it moves — Appendix C's counts are audited against the YAML.

- [ ] **F7-8 — Appendix A drops hub-exec timing on ~50 branch rows.** Rows for J\*/TJ\*/DJ\*/IJ\*, JMP, RET, CALLA/CALLB and RESI/RETI give `2 or 4` where Part II *and* the YAML both give `2 or 4 / 2 or 13-20`. Appendix A is internally inconsistent about it too — TJNF and TJS already carry the full form. Mechanical and bounded; deferred only for size. **Expiry: the next Assembly release.**
- [ ] **F7-5 — Result cell reads `---` though the instruction writes.** CALLD (`instructions-c.md:163,164`, which contradicts that entry's own Operation line), ALTI (`instructions-a.md:585`, which contradicts its own Explanation), CALL, LOC, AKPIN, AUGD/AUGS. **Expiry: the next Assembly release.**
- [ ] **Unaudited surface from the 2026-09-22 deep pass**: `part-ii/special-registers.md` (723 lines) and `part-ii/directives.md` (1,393) were never row-audited; appendices B, D, F, H, I, J were not opened; Part II prose was read only where it adjoined a table; `style-guide.md` structural conformance (#10) is unverified. **Expiry: the next deep audit.**
