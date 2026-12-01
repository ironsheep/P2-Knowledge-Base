# The 2025 PDF-era extraction is SUPERSEDED — but deliberately NOT moved

**Superseded artifact:** `p2-documentation.txt` (247,173 bytes, 2025-08-14) and the
`part*-*.txt` slices beside it.
**Superseding artifact:** `silicon-doc-text.txt` + `complete-silicon-doc-reference.md`
(DOCX-primary, 2026-08-26).

## Why it is superseded

The prior capture is PDF-derived and carries **zero of the document's 48 tables**. It also
splits code lines: `p2-documentation.txt:208` holds `'ready to load 16 longs` with its
`SETQ #16-1` torn away onto another line, where the DOCX capture keeps the whole statement
with its tabs intact (`silicon-doc-text.txt:37`).

That damage produced at least one wrong fact that reached the shipped KB: the `$1F6`/`$1F7`
row lost the `CALLD-imm return, CALLPA parameter` wording and shipped as `CALLD-imm
parameter` — see **F-363**. The mechanism is visible in the artifact itself:
`p2-documentation.txt:907-908` are the bare token `CALLD-imm` on a line of its own, its row
shredded.

## Why it is NOT archived or moved

`ingest-source` §0.6 gates the archive-move on first redirecting downstream references, and
a move that strands a referenced path is a Sacred Rule #7 violation. Measured 2026-08-26:

| Referencing | Count |
|---|---|
| shipped KB (`deliverables/ai/P2/`) | **24** (23 with `:line` locators) |
| other `deliverables/` | 3 |
| `engineering/` working docs | 266 |
| **total** | **293** |

**So this is a mark-in-place supersession.** The file stays exactly where it is and every one
of those 293 paths keeps resolving. The physical move happens only after the references are
re-pointed, and not before.

## Status of the existing citations

Spot-checked 2026-08-26: the sampled shipped-KB locators (`:188`, `:3602`, `:3606`, `:3961`,
`:3997`, `:3999`) all resolve to content that matches what cites them. **They are not broken.**
The concern is lineage rather than correctness — they cite a capture now known to be lossy,
and that capture has produced at least one demonstrated error. **F-365 is now DONE (2026-08-26, «#320»): all 23 have been re-anchored to `silicon-doc-text.txt`,
each verified by reading the old target's content and finding it in the new artifact rather than
translating line numbers.** The shipped KB no longer references this file at all.

**One re-anchor did not resolve, and it was the valuable one.** `%11011 USB`'s sentence *"A new
WRPIN can be done to effect such a change without resetting the smart pin"* exists here at `:8886`
and **nowhere in the DOCX capture** — the two editions of v35 write that paragraph differently, and
the DOCX both adds material (DM/DP naming, `%HHH_LLL` override) and drops that sentence, which
contradicts the general WRPIN rule. Filed as **F-372** / **G-027**.

**The physical archive-move is still gated**, now on the 266 `engineering/` working-doc references
rather than on shipped KB citations.

## Prior derived artifacts in this folder

Eleven files in this folder were built from the superseded capture. Each has been read against
`silicon-doc-text.txt`; the results are the reconciliation table and the dated section
*Reconciliation of the five remaining legacy files* in `silicon-doc-complete-extraction-audit.md`.

Six were rated as agreeing with the new extraction, apart from the one disagreement F-363: `COG-RAM-REGISTER-MAP.md`,
`INSTRUCTION-TIMING-AND-ENCODING.md`, `WW-FIELD-ENCODING.md`, `KNOWN-BUGS-CRITICAL.md`,
`instruction-encodings-for-verification.md` and `silicon-doc-v35-facts-only.md`. *(Amended 2026-12-01: re-read, three
of them disagree. See the audit of record's amended reconciliation rows. All six were retired the same day,
`RETIRED-2026-12-01-LEGACY-ANALYSES.md`.)*

Five do not, and none is a safe source to read: `silicon-doc-v35-walkthrough-audit.md` (27 refuted
claims), `silicon-doc-v35-comparative-analysis.md` (2), `silicon-doc-v35-critical-findings.md` (5),
`SILICON-DOC-V35-INTEGRATION-SUMMARY.md` (7) and `silicon-extraction-audit.md` (2025-08-14; 23).
None of the five holds a passage the current capture lacks. They were retired on 2026-12-01
(`RETIRED-2026-12-01-LEGACY-ANALYSES.md`): the walkthrough and critical findings to `archived/`, the integration summary
and the extraction audit to `archive/`, the comparative analysis deleted. The 2025-08-15 audit of record is
preserved at `archive/silicon-doc-complete-extraction-audit-2025-08-15.md`.

The six were retired on 2026-12-01: five to the git-ignored `archive/`, and `instruction-encodings-for-verification.md`
deleted (restore with `git show a1494af7:engineering/ingestion/sources/silicon-doc/<file>`).
