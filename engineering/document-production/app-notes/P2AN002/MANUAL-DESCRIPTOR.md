---
manual_slug: P2AN002
doc_class: reference                              # app note — YAML/Silicon-backed; verifies claims against KB YAML (§3 grounding)
element_type: application-note                    # ships doc + first-party YAML companion (four-artifact model)
code_line_budget_K: 76                            # inherits platform K (creation-guide §6.3); Dimension #3b
spin2_blocking_rules: 2.1, 2.4, 3.1, 3.2, 3.4, 4.1, 4.2, 4.2.1, 4.5, 4.9, 5.0, 5.1, 5.2, 5.3, 5.4.1   # 0 sites when armed, 2026-12-27
last_published_tag: p2an002-v1.0.6   # baseline for Dimension #15 (released 2026-12-31, 17pp)
guide_paths:
  creation_guide: ../APP-NOTE-CREATION-GUIDE.md
  voice_guide: ../APP-NOTE-VOICE-GUIDE.md
  style_guide: ../APP-NOTE-VOICE-GUIDE.md
companion_yaml: deliverables/ai/P2/application-notes/p2an002-cordic-for-real-work.yaml
authoritative_sources: see ../APP-NOTE-CREATION-GUIDE.md §5.1 # P2 Documentation v35 (CORDIC Solver section) + P2 Datasheet + Spin2 docs (ROTXY/POLXY/XYPOL/QSIN/QCOS/MULDIV64) + PASM2 Reference (companion manual) + OBEX (#2811/#2812/#5278/#5361) + pnut-ts
high_risk_quant:
  - "Pipeline geometry: 54-stage pipeline, 55-clock result latency, issue every 8 clocks; 7 in a register-only fill-then-drain batch, 8 in a continuous SETQ+QROTATE stream (architecture/cordic.yaml). Results are held, not queued: read each within 8 clocks of the last"
  - "Batch time: first QMUL to last result = 55 + 6*8 = 103 clocks for 7 values"
  - "Binary angle convention: full circle = 2^32; $4000_0000=90, $8000_0000=180, $C000_0000=270, $5555_5555=120, $AAAA_AAAA=240"
  - "QLOG/QEXP = 5.27 fixed-point (5 whole + 27 fractional)"
  - "Precision (architecture/cordic.yaml, EF-418): errors of about 1 to 2 LSB in rotate, vector
    and log results, above 2 LSB in QEXP for large results. Integer ops (QMUL/QDIV/QSQRT) exact,
    the root truncated."
  - "Worked numbers: XYPOL(3,4)=5 heading ~$25C8 (~53); muldiv64(123456,789012,1000)=97,408,265; mag(123456,789012)=798,612; log2(123456) whole part 16"
fragile_areas:
  - "QMUL/QDIV/QFRAC/QSQRT are UNSIGNED; QVECTOR/QROTATE are signed — must not swap (register F-166/F-171 history)"
  - "QFRAC is a DIVIDE (fractional), not a multiply (register CRITICAL correction)"
  - "GETQX = X/length/quotient, GETQY = Y/angle/remainder — must not swap"
  - "Recipe 6 never reads and issues in one array-indexed pass: 14 clocks of instructions become 16 and results are lost (F-813)"
  - "The 3-phase-motor/Park ceiling is described/linked (OBEX #2811) ONLY — not rebuilt in-note"
---

# P2AN002 — CORDIC for Real Work — Descriptor

Thin per-note overlay read by document-audit (and prepare-/release-/finalize-manual).
Second app-note release; reuses the companion schema piloted on [[P2AN001]].

- **Grounding model:** `reference` — verify against `architecture/cordic.yaml`, the PASM2
  CORDIC instruction pages (`language/pasm2/q*.yaml`, `getqx/getqy`), the Spin2 method pages
  (`rotxy/polxy/xypol/qsin/qcos/muldiv64`), and the **Parallax Propeller 2 Documentation v35 - Rev B/C** CORDIC Solver section.
  The note *applies* the solver; the PASM2 Reference owns the full encoding.
- **App-note agreement gate:** doc and `companion_yaml` must AGREE (composition recipe, key
  parameters, gotchas). Companion is a digest+links, never a prose clone.
- **Structure (Dimension #10):** techniques-catalog per creation-guide §1.1/§4 — shared base
  (Abstract → Prereqs → Idea → How It Works) then decision table + Recipes 1-6 + the FOC ceiling
  (described) + Going Further, then Verify → Pitfalls → Conclusion → Resources → References →
  Revision History → Copyright/Acknowledgments. **No ToC.**
- **Verification model:** the CORDIC computes deterministic math, so every recipe's expected
  output is closed-form and checkable by hand — the note's Verify steps cite those answers
  with their tolerance (XYPOL(3,4)=5, etc.). No bench instruments; DEBUG-window confirmation only.
- **Code (Dimensions #3/#3b):** every embedded block + every `examples-library/*.spin2` compiles
  under `pnut-ts` (`-d`, uses `debug()`); K=76; inline code ASCII-only.
