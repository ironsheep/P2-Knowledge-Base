# Three 2025 analyses retired (2026-12-01)

| File | Moved to | Why |
|---|---|---|
| `p2-datasheet-cross-source-analysis.md` (2025-09-02) | `archive/` (git-ignored) | "No conflicts possible": the sweep filed E-091 and E-092 against this document (both `CONFIRMED`, `SOURCE-ERRATA.md:2665`, `:2687`). |
| `pasm2-source-comparison.md` (2025) | `archive/` (git-ignored) | Says the instruction CSV has "no descriptions, only instruction names" (the CSV carries a description column) and that the two sources have no conflicts; names a person as the CSV's authority. |
| `p2-datasheet-critical-insights.md` (2025-09-05) | `archive/` (git-ignored) | Gives COGATN an 8-bit mask (the Silicon Doc: 16 bits, `silicon-doc-text.txt:2020`) and says a second CORDIC command loses the first result (the Silicon Doc describes overlapping commands, `:3413`). |

**Superseded by:** the formal-set conflict sweep and the audit of record `p2-datasheet-complete-extraction-audit.md`.
**References redirected first:** `methodology/central-repository-build-methodology.md:130`. The 2025 extractor
`engineering/knowledge-base/P2-support/extractors/meta-knowledge-extractor.py:369` reads the insights file only if it
exists (`:370`), from a 2025 host path (`:392`); left as is.
**Restore:** `git show 48b6def9:engineering/ingestion/sources/p2-datasheet/<file>`.
