# 2025 cross-source analysis retired (2026-12-01)

| File | Moved to | Why |
|---|---|---|
| `edge-32mb-cross-source-analysis.md` (2025-09-02) | `archive/` (git-ignored) | It calls the module's 32 MB memory flash and the part #64000-ES. The guide routes P40-P57 "to on-module 32 MB RAM" (`edge-32mb-module-narrative.txt:417`); #64000-ES is the standard module (`AUTHORITATIVE-SOURCES.md` part-number table). Its "no conflicts" was never a pairwise comparison. |

**Superseded by:** the formal-set conflict sweep (`engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md`, topics 8, 13, 14) and the audit of record `edge-32mb-complete-extraction-audit.md`.
**Nothing carried:** every board fact it repeats is in `edge-32mb-module-narrative.txt`.
**References redirected first:** none outside history files. **Restore:** `git show 48b6def9:engineering/ingestion/sources/edge-32mb-module/edge-32mb-cross-source-analysis.md`.
