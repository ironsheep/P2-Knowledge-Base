# P2KB Correction Findings — Archive: closed 2026-11-10, the Control add-on re-extraction

**This is an archive, not the register.** It holds the finding closed on 2026-11-10 by the
re-extraction of the #64006A Control add-on section (evidence-trust sprint plan, Q6): F-344. The live
register is `engineering/operations/P2KB-CORRECTION-FINDINGS.md`, and it carries open work only.

---

### F-344 — the derived board extract contradicts itself in one sentence about switch polarity — `RESOLVED` (found 2026-08-25, «#296» §5; closed 2026-11-10)
> **KB decision:** not KB: the derived extract in the ingestion tree
> **Closed 2026-11-10:** the extract was re-extracted from the guide, and the contradiction was ours,
> not the guide's. The guide reads *"Each active-high push-button has a 470 Ω series resistor **to
> allow** the I/O pin to be driven low while the button is asserted"* (v2.0 p.2,
> `p2-eval-add-on-boards-text.txt:60-64`; the older edition word for word, `…-2020-edition-ocr-text.txt:45`):
> the resistor lets the P2 drive the pin low as an output while the button is pressed. Our 2026-06-22
> capture rewrote "to allow the I/O pin to be driven low" as "so the I/O pin **is driven low**",
> which made the sentence contradict "active-high". `boards/addon-control-64006a.md` now quotes the
> guide verbatim and says what it does not state (the released-state level; no schematic). The prior
> capture is archived locally in the source folder's `archive/` and in git. Same-class sweep of the
> other seven board extracts: no other modality or polarity reversal; three other drifts fixed in the
> same pass (Digital Video Out, Serial Device, Goertzel), one of which reached served YAML → F-644.
> E-006 in `SOURCE-ERRATA.md` rests on the same misreading; the evidence-trust sprint resolves it.

> **Where:** `engineering/ingestion/sources/p2-eval-add-on-boards/boards/addon-control-64006a.md:9-11`
> — *"each **active-high** push-button has a **470 Ω series resistor** so the I/O pin is **driven
> low** while the button is asserted."*
>
> **Active-high and driven-low-when-asserted cannot both be true of the same switch.** The rest of
> that same file says active high in the pin map (`:20-23`), and the shipped
> `hardware/addon-control-board.yaml:16-20` says *"the I/O pin reads high while the button is
> pressed"* — so the KB already resolved it the other way. The extract's own summary sentence is
> the outlier.
>
> **Ingestion-tree defect, not a YAML edit** — this file is derived source-research and is frozen
> to KB maintenance. Same class as **F-341** (our own derived documents inside the truth root).
> **What is owed:** re-read the #64006A Product Guide v2.0 page and correct the extract's summary
> sentence, or record why the guide itself says both.
