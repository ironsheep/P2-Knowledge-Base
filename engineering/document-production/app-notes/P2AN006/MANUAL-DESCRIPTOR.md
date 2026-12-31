---
manual_slug: P2AN006
doc_class: reference                              # app note — YAML/KB-backed; verifies claims against KB YAML + pnut-ts
element_type: application-note                    # ships doc + first-party YAML companion (four-artifact model)
code_line_budget_K: 76                            # inherits platform K (creation-guide §6.3); Dimension #3b
spin2_blocking_rules: 2.1, 2.4, 3.2, 3.4, 4.1, 4.2, 4.2.1, 4.5, 4.9, 5.0, 5.1, 5.2, 5.3, 5.4.1   # 0 sites when armed, 2026-12-28. 3.1 is left out: the generated header precedes R4's {Spin2_v47}
last_published_tag: p2an006-v1.0.3   # baseline for Dimension #15 (released 2026-12-31, 16pp)
guide_paths:
  creation_guide: ../APP-NOTE-CREATION-GUIDE.md
  voice_guide: ../APP-NOTE-VOICE-GUIDE.md
  style_guide: ../APP-NOTE-VOICE-GUIDE.md
companion_yaml: deliverables/ai/P2/application-notes/p2an006-sizing-cog-task-stacks.yaml
authoritative_sources: see ../APP-NOTE-CREATION-GUIDE.md §5.1 # Spin2 Language Documentation (cogspin/coginit + TASKSPIN stack params; params->results->locals packing) + P2KB cogspin.yaml ("overflow not detected"; no stack size is stated by any Parallax document) + stack_operations.yaml (hardware-stack distinction, cited to keep separate) + isp_stack_check.spin2 (Stephen M. Moraco, MIT — the shipped instrument) + pnut-ts v1.55.0
high_risk_quant:
  - "isp_stack_check constants: NOT_WRITTEN_MARK = $a5a50df0 (fill pattern), DO_NOT_WRITE_MARK = $addee5e5 (sentinel just past the buffer)"
  - "API takes (pStack, nStackLongCt) in LONGS: prepStackForCheck (fill+sentinel, before launch), checkStack (on overflow holds the CALLING cog only), isStackGuardIntact (non-halting predicate, v1.0.2), getStackDepth (high-water, downward scan), reportStackUse (prints '^^^ STACK used N of M')"
  - "Sizing method: start 128 -> exercise deepest path -> confirm the guard -> reportStackUse reads N -> set buffer ~1.5xN (our margin, not a sourced figure) -> keep a guard. The note states no default stack size: a rule-of-thumb figure would be unsourced"
  - "Stack layout (cogspin.yaml stack_requirements): 6-long header; started method's params, results, locals; 7 longs per nested call plus that method's own; expression values; 8 for TASKSPIN, TASKNEXT or a self-halt"
  - "Predictions made from that layout: R1 worker 15; R2 77 at DEPTH 6, +10 per level; R3 check 25, initComms 85 at LINK_DEPTH 8; R4 57 at DEPTH 4, +10 per level. Not bench-measured"
  - "Two contexts, one technique: new-cog stack (cogspin) and intra-cog task stack (TASKSPIN); the instrument only watches a hub buffer"
fragile_areas:
  - "Every recipe keeps overflowRoom after endStackMark: the compiler places the program's own code right after its DAT block, so without it a deliberate overflow destroys the code that should report it"
  - "The sentinel long (endStackMark) MUST abut the stack buffer in the SAME DAT block — the utility always uses the long just past the buffer, so another variable there is overwritten by prepStackForCheck and its next write reads as an overflow"
  - "getStackDepth high-water only counts paths that ACTUALLY RAN — exercise the worst case before trusting the number (else you size too small)"
  - "checkStack detects the BOUNDARY was crossed (the one long past the buffer), not arbitrary corruption; sound because growth is contiguous, but frame it as 'boundary held/crossed'"
  - "From v1.0.2 the shipped isp_stack_check (Stephen's 2026-09-09 master) holds NO mutable state: every method works on the caller's buffer, so concurrent checkers are safe. getStackDepth scans DOWNWARD to the deepest long no longer holding the fill pattern. Do NOT claim the old upward scan under-reported in Spin2 code: Spin2 v55 text:286 zeroes results and locals on entry, so a pure Spin2 frame leaves no gap (F-575)"
  - "A full-size getStackDepth reading is SATURATED (a floor): overflow OR prepStackForCheck never ran -- pair with isStackGuardIntact + a prepared flag"
  - "The HUB Spin2 method stack sized here is NOT the P2 8-level HARDWARE call stack (PASM CALL/RET) — do not conflate; stack_operations.yaml's PTRA/PTRB CMP idiom is a different resource"
  - "R1-R3 are ordinary Spin2 (no directive); ONLY R4 needs {Spin2_v47} (it uses TASKSPIN) — keep the directive off R1-R3"
  - "isp_stack_check.spin2 (MIT, Stephen M. Moraco) ships with its license text retained. Stephen approved bringing it to our Spin2 standard, 2026-12-28; behavior and API are those of the 2026-09-09 master, except that its two depth messages print figures without variable names. Any later change to it needs Stephen's word"
  - "P2 operator is `<=` not `=<` (pnut-ts rejects `=<` with 'Expected end of line') — caught during authoring"
---

# P2AN006 — Sizing Cog & Task Stacks — Descriptor

Thin per-note overlay read by document-audit (and prepare-/release-/finalize-manual).
Sixth app note; reuses the companion schema piloted on [[P2AN001]] and carried by [[P2AN004]].
Roster C3 in the **Concurrency & New Language Features** family; the companion to [[P2AN005]]
(cooperative multitasking) — C3 answers the stack-sizing question C1 raises. Owning manual
(Spin2 Reference) is PARKED → this note is the guided home; advanced-fork-only.

- **Grounding model:** `reference` — verify against `cogspin.yaml` / `taskspin.yaml` (stack params),
  `stack_operations.yaml` (hardware-stack distinction, cited to keep separate), the Spin2 v55
  stack-packing text, `pnut-ts` v1.55.0, and the shipped `isp_stack_check.spin2` (MIT). No P1
  content read or cited (lineage only; AN019 un-ingested and not needed).
- **App-note agreement gate:** doc and `companion_yaml` must AGREE (instrument API, constants, sizing
  method, gotchas). Companion is a digest+links, never a prose clone.
- **Structure (Dimension #10):** techniques-catalog per creation-guide §1.1/§4 — shared base
  (Abstract → Prereqs → The Idea → How It Works/sentinel technique + sizing method → Choosing) then
  Recipes R1–R4 (each Build + 🔍 Verify) → Adapt It → Pitfalls → Conclusion → Resources → References →
  Revision History → Copyright/Acknowledgments. **No ToC.**
- **Verification model:** every embedded block + every `examples-library/*.spin2` compiles under
  `pnut-ts -d` (each OBJ-includes `isp_stack_check.spin2`; the utility uses `debug()`). Overflow
  detection + the halt/lockup are runtime behaviors described from the utility's design; observing
  them fire is a bench step (→ EF ledger when accepted). No invented DEBUG captures.
- **Attribution:** `isp_stack_check` is credited to Stephen M. Moraco (Iron Sheep Productions, LLC)
  under MIT in Resources, References, and Acknowledgments; the bundled file keeps its own MIT header.
- **Code (Dimensions #3/#3b):** K=76; inline code ASCII-only; no wrapped lines.
