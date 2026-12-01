# The 2025 Edge Mini Breakout audit is SUPERSEDED by the 2026-11-27 re-extraction — marked in place, not moved

**Source:** `64019-P2-Edge-MiniBreakoutBoardGuide-v1.1.pdf` (this folder), v1.1, 11/30/2020, 10 pages.

| Old file (2025) | Superseded by (2026-11-27) | Status of the old file |
|---|---|---|
| `edge-mini-breakout-complete-extraction-audit.md` | `edge-mini-breakout-complete-extraction-audit-2026-11-27.md` | its completeness claim is retired; it lists P48-P55 as a header with 5V, which the board does not have; do not read as a measure of the extraction |

Current capture files, all dated by this run:

| File | Content |
|---|---|
| `edge-mini-breakout-text.txt` | `pdftotext -layout` of all 10 pages |
| `complete-edge-mini-breakout-reference.md` | `pdf2md` structured reference (carries the defects listed in section 4 of the audit of record) |
| `edge-mini-tables-page-8-table-1.csv`, `edge-mini-tables-page-9-table-1.csv` | `camelot lattice` tables |
| `assets/images-edge-mini-breakout-2026-11-27/` | 21 extracted files and `image-catalog.md` (13 image objects) |

## Files not changed and not superseded here

- `edge-mini-breakout-narrative.txt` (2025): a text capture of the same PDF. It is not edited here. Read the raw text above in its place.
- `edge-mini-breakout-cross-source-analysis.md` (2025): retired to `archive/` on 2026-12-01 (`RETIRED-2026-12-01-LEGACY-ANALYSES.md`). *(Corrected 2026-12-01: the P32-P39 "Used by PSRAM" table this line once attributed to it is the 2025 audit's, `edge-mini-breakout-complete-extraction-audit.md:122`.)*

## Why the old audit is not edited

The old audit carried no raw text, structured reference or image catalog behind its completeness claim. The claim is retired with the file; the new audit states only what was measured. The old file stays where it is so that existing references keep resolving.
