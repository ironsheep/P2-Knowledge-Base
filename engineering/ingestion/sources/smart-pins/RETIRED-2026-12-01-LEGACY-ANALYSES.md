# 2025 cross-source analysis retired (2026-12-01)

| File | Moved to | Why |
|---|---|---|
| `smart-pins-cross-source-analysis.md` (2025-09-02) | `archive/` (git-ignored) | It calls this PDF "Official Parallax documentation" (it is Jon Titus's rev 5, community: `AUTHORITATIVE-SOURCES.md:525`, `DOCUMENT-LINEAGE.md:28`) and finds no conflicts (the same edition swaps WRPIN `x101`/`x111`: G-001). |

**This source is outside the formal set (ruled 2026-11-25, "yes A"); no cross-source pass is owed.** The same rev 5
edition's pass-6 record is `sources/smart-pins-titus/cross-source-qa.md`. The dashboard row's X cell changes from ✅
to — in the same change (otherwise `audit-ingestion-row-artifacts.py` reports a new X WARN for this row).
**Restore:** `git show 48b6def9:engineering/ingestion/sources/smart-pins/smart-pins-cross-source-analysis.md`.
