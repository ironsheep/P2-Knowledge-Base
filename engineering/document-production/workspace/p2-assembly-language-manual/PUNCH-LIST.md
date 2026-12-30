# Narrative Improvements TODO

This document catalogues narrative improvements to add more detail in future revisions.

---

## Unused `\HubWindowTimingDiagram` macro is wrong (OPEN)

Found 2026-12-27. `templates/p2kb-pasm2-diagrams.sty` defines it with a "2-clock window every 16 clocks", which is
not how the P2's hub works. No page uses it. Redraw it from `architecture/hub.yaml` before any use, or remove it
and its line in `templates/README.md`.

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

**Completion Summary:** the completed items are in
`engineering/history/sprints/2026-12-15-p2-assembly-language-manual-PUNCH-LIST-archive.md` and
`engineering/history/sprints/2026-12-30-p2-assembly-language-manual-PUNCH-LIST-archive.md`.
- ⊘ FIFO Knowledge Base Content - Not for this manual (YAML upgrade task)

### Open, carried to the next Assembly release (named expiry)

- [ ] **PLATFORM CANDIDATE: exact `\needspace` (found 2026-12-27, v3.1.13).** The needspace package's `\needspace` ends a
  page early, leaving it mostly blank, when the page has little stretch of its own. Fixed here in
  `p2kb-pasm2-local.sty`. The other manuals load the same package through `p2kb-platform-foundation.sty`, so the fix
  belongs there; that change re-paginates every manual and is not made from a document task. Same for the
  `Constant | Value | Description` column widths in `p2kb-platform-tables.lua`, corrected here in
  `p2kb-pasm2-entry-format.lua`. **Expiry: the next platform change.**

- [ ] **`style-guide.md` structural conformance (dimension #10) is unverified** (from the 2026-09-22 deep pass; the rest
  of that item closed at v3.1.13). **Expiry: the next deep audit.**
- [ ] **§Appendix H, p. 539: `{Spin2_vNN}` breaks before its closing brace** in v3.1.13, so the brace starts the next
  line. Readable; reword the sentence so the name does not fall at a line end. **Expiry: the next Assembly release.**
