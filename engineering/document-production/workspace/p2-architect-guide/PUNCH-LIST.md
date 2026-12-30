# The P2 Architect's Guide — Punch List

Active-work register. Completed items are swept into a dated archive file under
`engineering/history/sprints/` at each closeout; this list carries only **outstanding** work.

---

## Outstanding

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

Completed items are in `engineering/history/sprints/2026-12-15-p2-architect-guide-PUNCH-LIST-archive.md` and
`2026-12-30-p2-architect-guide-PUNCH-LIST-archive.md` in the same folder.
