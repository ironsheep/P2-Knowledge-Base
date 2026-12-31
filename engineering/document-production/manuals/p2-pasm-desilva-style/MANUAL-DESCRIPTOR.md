---
manual_slug: p2-pasm-desilva-style
doc_class: tutorial                               # deSilva teaching voice — tutorial voice IS permitted (Dimension #9)
code_line_budget_K: 76                            # platform-inherited (creation-guide "Code Line Budget"); LM-Mono calibrated
spin2_blocking_rules: 2.1, 2.4, 3.1, 3.2, 3.4, 4.1, 4.2, 4.2.1, 4.5, 4.9, 5.0, 5.1, 5.2, 5.3, 5.4.1   # 0 sites when armed, 2026-12-27
last_published_tag: p2-pasm-desilva-style-v3.0.11   # baseline for Dimension #15 (released 2026-12-30, 175pp)
guide_paths:
  creation_guide: ./creation-guide.md
  voice_guide: ./voice-guide.md                   # thin per-document guide: ADOPT/ADAPT/REJECT against house rules R1-R4 (added 2026-08-15); voice rationale in ./why-desilva-voice-works.md
  style_guide: ./desilva-style-guide.md
authoritative_sources: see ./creation-guide.md    # canonical source list + Content Verification Protocol live there
source_highlights:
  - deliverables/ai/P2/language/pasm2/             # primary derived YAML (instruction behavior / flags / clocks)
  - deliverables/ai/P2/language/spin2/             # Spin2 interop used in examples
  - engineering/ingestion/sources/silicon-doc/     # silicon truth (architecture / cog memory / egg-beater)
  - engineering/ingestion/external-sources/hardware-verification/   # empirical ledger (smart-pin ordering, etc.)
  - pnut-ts                                        # compiler validation (use -d for any DEBUG-window code)
high_risk_tables:
  - "SKIP / SKIPF bit-order table (LSB-first) — historically inverted, fixed in the v3.0.0 re-audit"
  - "Smart-pin mode / recipe table (Ch 14) — DIRH-before-WYPIN ordering (v3.0.1 fix)"
  - "Instruction summary / flag tables embedded in chapter prose"
fragile_areas:
  - "Ch 2 'Cog Anatomy 101' — the `\\CogAnatomyDiagram` image was repaired in v3.0.1 ('Each Cog Contains:' / 'Cog RAM'); egg-beater diagram fixed in v3.0.0. Re-verify the diagram still reads as a P2 part each render."
  - "Smart-pin recipe (Ch 14) — enable pin (DIRH) before writing Y (WYPIN); the one ordering correct for every mode (v3.0.1)"
  - "LOCKTRY spin-locks — correct carry polarity on retry (two were inverted pre-v3.0.0)"
  - "SETSE edge/level modes — a fabricated edge mode was removed in v3.0.0; re-verify against silicon"
  - "Built-in code examples — ALL examples pnut-ts compile-certified in v3.0.1 (use -d for DEBUG blocks); re-certify against the current compiler every release"
---

# DeSilva PASM2 Tutorial — Manual Descriptor

Thin per-manual overlay read by `document-audit` (and, going forward, `prepare-manual` /
`release-manual` / `document-finalize`). Everything not listed in the front matter is inherited
from the central `document-audit` skill body + the guides referenced above.

**Doc-class note:** `tutorial` (deSilva-style). Factual dimensions (A, B, #1, #5, C) still verify
against the reference KB read from disk under `deliverables/ai/P2/language/` (not `p2kb-mcp`, which
serves the lagging published index) and P2 Documentation v35 for architecture claims. **Dimension #9
permits tutorial voice** — the deSilva voice (encouragement, "Your Turn", Medicine Cabinet,
celebration moments) is intentional per `./desilva-style-guide.md` and is NOT a finding.

**Settled by Stephen, never a finding and never raised again:** the Chip Gracey quote at the front
of the book stays as printed (2026-12-30: "leave the quote!"). It needs no source.

**Unreleased efforts since `last_published_tag`** (the changeset-integrity baseline, Dimension #15):
**None. The baseline is clean** — the effort below shipped in **v3.0.8 on 2026-09-22**, alongside
Assembly v3.1.10.

**SHIPPED in v3.0.8 — the KB-HEAD drain co-release with the Assembly Reference («#352»).**
This manual and the Assembly Reference are the project's two core PASM2 references, and this was the
first deep audit this one has had against KB HEAD. It ran from **v3.0.7** (2026-09-11), across the
**16 KB commits** that had landed through KB v1.21.0.

**Baseline corrections made 2026-09-22:** this field said `v3.0.6` while `v3.0.7` was tagged, and the
narrative below it still described `v3.0.1` as the baseline — two different stale values in one
descriptor. Dimension #15 would have measured the wrong range either way. **The identical defect was
found on the Assembly Reference's descriptor the same week**, which makes it a pattern rather than an
oversight: nothing updates `last_published_tag` at release time, so it is only ever corrected when an
audit trips over it. That is the F-301 shape — a field no step owns.
