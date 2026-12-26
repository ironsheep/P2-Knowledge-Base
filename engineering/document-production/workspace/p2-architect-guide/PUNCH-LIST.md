# The P2 Architect's Guide — Punch List

Active-work register. Completed items are swept into a dated archive file under
`engineering/history/sprints/` at each closeout; this list carries only **outstanding** work.

---

## Outstanding

- [ ] **P1 sidebars name a derived synthesis as their source.** `creation-guide.md:201` and
  `PLANNING.md:218`, `:272` list `engineering/ingestion/central-analysis/p1-p2-comparison/P1-P2-FEATURE-COMPARISON.md`
  beside `P1-DOCUMENT-LINEAGE.md`. That file is our own synthesis, now marked DERIVED (found 2026-12-01, when the
  2025 central-analysis files were retired); it is not a source (`AUTHORITATIVE-SOURCES.md` §1.1). Each P1 or P2
  figure a sidebar uses comes from the P1 corpus (`P1-DOCUMENT-LINEAGE.md` edges) or a P2 formal capture, and the
  two planning lines name those instead. This waits for documentation work to resume (suspended 2026-10-15).

- [ ] **RE-AUDIT AGAINST HEAD — KB v1.27.0 (pushed 2026-12-25).** 832 KB files changed, this guide's
  declared sources among them: `architecture/` (cog, hub, locks, events, CORDIC, streamer, smart pins,
  the decomposition set) and `language/`. Flagged by `release-yamls` §8; sites not yet located. The
  v1.26.0 flag below still applies.

- [ ] **RE-AUDIT AGAINST HEAD — KB v1.26.0 (pushed 2026-11-10).** The contract-gaps release changed
  three things this guide states: cog OUT is gated by the cog's own DIR (EF-114,
  `architect-guide-body.md:358-362`), the GALS and Transputer glosses (`:522,1610,1648,1664,1732`), and
  the register count (`:602`). The rows are in `engineering/history/sprints/P2KB-CONTRACT-GAPS-MANUAL-REACH.md`
  (Manual = Architect Guide). Flagged by `release-yamls` §8 at the v1.26.0 publish: not re-rendered or
  re-audited here. This is the drift signal `document-audit` drains on the guide's next pass, after
  documentation work resumes (suspended 2026-10-15).

- [ ] **Appendix B's Carloni citation overflows the right margin by 24.1pt — and has in every
      release.** `audit-pdf-margin-overflow.py` **exits 1** on it (tolerance 20pt, so 4.1pt
      beyond). Measured 2026-09-12 on both the v1.1.0 daemon render (p57) and the **released
      v1.0.3** (p49) — byte-identical overflow, so this is not new work, it is a defect that has
      been shipping.
      **The line:** `Carloni, L.P., McMillan, K.L. & Sangiovanni-Vincentelli, A.L. — "Theory of
      Latency-Insensitive` — bold IBM Plex Sans in a justified measure. TeX already broke inside
      *Sangiovanni-Vinc|entelli* and then preferred an overfull box to the badness of breaking
      after `A.L. —`. It is the longest bold author run in the appendix; the other eleven
      citations are clean.
      **Why it was NOT fixed in the v1.1.0 pass** (a dated carve-out, not a deferral): the two
      available local fixes are both worse than the defect. (a) Editing the citation — shortening
      the author list to *et al.*, or splitting the bold span — alters verified bibliographic
      text, which this project does not trade against cosmetics. (b) Inline raw LaTeX
      (`\allowbreak`, a discretionary `\-`) is **not safe in this pipeline**: the latex-escape
      pre-pass mangles inline `{=latex}` attributes, which is the documented reason
      `p2kb-architect-local.lua` converts emoji in a filter rather than in the markdown.
      **The correct fix is platform-level and belongs to its own change:** `\emergencystretch`
      (or a modest `\tolerance` lift) in `p2kb-platform-foundation.sty`, which engages only where
      a line would otherwise go overfull. That file is loaded by **every** manual, so it must be
      proven across the family on `p2-layout-torture-test`, not slipped into a content release.
      **What expires this carve-out:** the next platform-stack change that touches
      `p2kb-platform-foundation.sty` — fix it in that pass and re-run this gate on the Architect's
      Guide and at least two other manuals. Raised from the 2026-09-12 structure pass.

- [ ] **`audit-font-glyphs.py` reads the authored source, not the post-filter stream — so it
      FAILS this manual on every run, by design-accident.** The 💡 / ⚠️ / U+FE0F markers are
      deliberately left in the markdown because `filters/p2kb-architect-local.lua` `Str()`
      converts them to `\WatchoutIcon{}` / `\TipIcon{}` **before** they reach xelatex (see
      AG-14 below, and the filter's own comment explaining why the conversion lives there
      rather than in an inline `{=latex}` span). The characters never reach the font, so the
      gate's verdict is false for this document — verified 2026-09-12 twice over: by reading
      the filter, and then by finding the icons actually present in the released PDF. **Why this matters:** a gate that fails every run stops being read, and
      this one is the project's only guard against xelatex *silently* leaving a hole in the
      page. It is also the exact class the doctrine names — a gate reading the declaration
      side rather than the produced artifact.
      **Proposed fix (needs a call — it touches a shared validator every manual uses):** either
      teach the gate to apply each manual's declared glyph-converting filters before judging,
      or give it a per-manual suppression list keyed to the converting filter, so a
      *genuinely* missing glyph still fails loudly. Raised from the 2026-09-12 structure pass.

- [ ] **Platform: tall non-encoding tables silently drop overflow rows** (flagged for
      `project_manual_layout_standards`). `p2kb-platform-tables.lua` routes a tall, non-encoding
      multi-col table to a **non-breaking `tblr`** (tabularray), which clips rows past the
      page bottom with **no compile error**. Caught here on the Appendix A 12-row table
      (worked around by splitting it into two 6-row tables); the 5-row budget table was fine.
      The filter's breakable-vs-non-breaking heuristic should route tall tables to `longtblr` —
      it can bite any manual with a long explanatory table.
      **Fix:** in `p2kb-platform-tables.lua`, route a tall / non-encoding multi-column table to
      **`longtblr`** (breakable) instead of `tblr`. **How to prove it's fixed — use the layout
      torture test** (`engineering/document-production/workspace/p2-layout-torture-test/`): add a
      fixture case with a **non-encoding multi-column table long enough to overflow one page**
      (~20+ rows), generate it on the PDF Forge, and confirm **every row appears** — the overflow
      rows flow onto the next page rather than being silently clipped, with no compile error.
      Proven fixed when that fixture's full row count is present in the rendered PDF. *(Also logged
      to the platform layout-standards effort — `methodology/manual-layout-standards-INPUTS.md`.)*

---

Completed items are in `engineering/history/sprints/2026-12-15-p2-architect-guide-PUNCH-LIST-archive.md`.
