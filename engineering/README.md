# Engineering — Heads Board (front door)

> The **operational map** of the P2-Knowledge-Base engineering effort: the *heads*
> (independent work-fronts under one repo), each head's status at a glance, and
> **the next actionable thing in each**. Per-head detail lives in that head's own
> dashboard — this board links out, it does not duplicate.
>
> **This is the static map. `whats-next` is the guided entry.** Run the
> `whats-next` skill at session start — it reads the `active_element` pointer,
> resumes your thread, and routes you into the right head. This README is what you
> read to see the *whole board* and decide where to push next.
>
> _Last refreshed: 2026-12-23 (YAML and Ingestion next-actions; the other rows as of 2026-11-09)_

## The heads — status & next action

Glance only — one line per head; each head's own dashboard (Dashboard column) holds the detail.

| Head | Dashboard | Status at a glance | Next actionable |
|------|-----------|--------------------|-----------------|
| **Ingestion** | [`ingestion/README.md`](ingestion/README.md) | **37 logical sources** (🏆 26) · gap ledger 3 OPEN + 3 PARTIAL · expert queue 10 open | Formal Parallax documents only (Stephen, 2026-11-25; p2-debug-techniques not ingested further); the next source is Stephen's call |
| **YAML (P2KB)** | [dashboard](operations/YAML-HEAD-DASHBOARD.md) · [register](operations/P2KB-CORRECTION-FINDINGS.md) | **v1.26.0** 2026-11-09 — cog, hub and instruction behaviour measured on silicon (EF-106..EF-123); four new pages; instruction encoding key | **batch v1.27.0** (hold lifted 2026-12-22; minor bump, Stephen 2026-12-23): 721 files corrected, all release checks pass; next the change-set audit, then his review; then «#553», «#555», debug toolbox «#435»..«#437»; p2kb-mcp 1.5.1 OBEX summary (F-571) |
| **Manual** | [`document-production/README.md`](document-production/README.md) · [roster](document-production/PUBLICATION-ROSTER.md) | **18 published** · 9 manuals · 7 app-notes · 1 guide · 1 tool-guide — latest **P2AN001 v1.0.6**, **P2AN002 v1.0.5**, **P2AN003 v1.0.3**, **P2AN004 v1.0.4**, **P2AN007 v1.0.4**, **Single-Step v1.0.2**, **PNut-Term-TS v1.0.1**, **Streamer v1.1.4**, **XBYTE v1.1.2**, **Debug Window v1.1.5**, **deSilva v3.0.10** (2026-11-06); **I/O & Smart Pins v1.0.12**, **Assembly v3.1.12** (11-07); **P2AN006 v1.0.2** (10-12) | The 2026-11-06 document pass is fully released; P2 Errata's design-reason paragraphs parked on its punch list until the amended P2 Documentation publishes; Parallax review |
| **OBEX** | [`obex-integration/README.md`](obex-integration/README.md) | ✅ **130 P2 objects**, a pure catalog mirror (KB v1.24.4) · one-liners · MCP-served · listing re-scanned 2026-10-12, 0 new | p2kb-mcp 1.5.1 (F-571); next re-scan vs the **2026-10-12** baseline |
| **Operations** | [`operations/README.md`](operations/README.md) | Cross-cutting process · owns register + lessons-learned | (infrastructure — supports the content heads) |
| **Quick Bytes** | [`quickbytes-integration/README.md`](quickbytes-integration/README.md) | 🔴 NOT processed · ~15% discovered | Parked — not moving soon (tracked so it isn't lost) |

## How the heads work (the model)
- **~70% of work is single-head run-to-completion; ~30% interleaved** — progress a head, set it aside,
  pick another, sometimes return. The only state we actively store is one pointer: the todo-mcp context
  key `active_element` (`head:element`). Everything else is reconstructed from these dashboards + git.
- **Each head has a working skill** (its execution counterpart): ingestion → `ingest-source`;
  manual → `prepare-manual` / `release-manual`; yaml → `yaml-knowledge-base-maintenance`;
  obex/quickbytes → their integration pipelines.
- **Trust chain (sacred):** Trusted Sources → Trusted YAML → Trusted Documentation → Community.
  Every head preserves fidelity along this chain.

## Cross-cutting references
- **Process map** → [`operations/PROCESS-GUIDANCE-ARCHITECTURE.md`](operations/PROCESS-GUIDANCE-ARCHITECTURE.md)
- **Why the rules exist** → [`operations/lessons-learned/INDEX.md`](operations/lessons-learned/INDEX.md)
- **Repo structure** → [`STRUCTURE-GUIDE.md`](STRUCTURE-GUIDE.md) · [`ABOUT.md`](ABOUT.md)
- **Standards / procedures** → [`standards/`](standards/) · [`procedures/`](procedures/)
- **Public landing page** (project intent + content availability) → the repo-root `README.md`
  *(separate concern — the GitHub-facing pitch, not this operational board)*

---
*This board is the operational front door. Keep each row's "status / next" honest and current — a stale
board is worse than none. Detail belongs in the per-head dashboards; this stays glanceable.*
