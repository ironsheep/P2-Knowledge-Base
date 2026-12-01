# Forum-Thread Ingestions — Index

Ingested Parallax P2 forum threads. Process, trust model, and placement convention:
**[FORUM-THREAD-INGESTION-POLICY.md](FORUM-THREAD-INGESTION-POLICY.md)**.
Trust rule in one line: **every poster, `cgracey` (Chip Gracey, P2 designer)
included, is a hint (🟡) that needs proving by a bench run or a Parallax document
revision; the other posters are individually qualified 🟢 domain-expert / 🟡
community = cross-check (verify before use).**

## Batch 1 — 2026-07-01 (4 threads)

| Thread | ID | Pg | Posts | CG hint posts | Topic | Primary doc targets |
|--------|----|----|-------|------|-------|---------------------|
| [Reciprocal Counter Demo](ReciprocalCounterDemo/INGEST.md) | 170882 | 5 | ~118 | 8 | smart-pin reciprocal counting + clock/PLL accuracy | **IOSP Ch.14/15 · P2AN004** |
| [Problem: streamer Goertzel SINC2](ProblemGoertzelSINC2mode/INGEST.md) | 176065 | 1 | 3 | 2 | **silicon erratum** (SINC2 GETXACC), proved by the Silicon Doc note (`silicon-doc-text.txt:1704-1705`) and EF-072 | **Streamer Guide · IOSP ADC** |
| [1024-point FFT in 79 longs](1024-point-FFTin79longs/INGEST.md) | 170948 | 4 | 110 | 22 | CORDIC FFT butterfly, pipelining | **P2AN002 · Streamer** |
| [Anti-aliased 24-bpp HDMI](HDMIAnti-aliased-24-bits-per-pixel/INGEST.md) | 175725 | 3 | 85 | 13 | HDMI/DVI streamer output, blanking, pixel-blend | **Streamer Guide · PASM2 YAML** |

Each folder holds `raw-capture.md` (verbatim evidence) + `INGEST.md` (digest).

**Capture caveats** (WebFetch summarizer limits — noted in each thread's Open
Questions): Reciprocal Counter's OP PASM was initially refused on copyright grounds
and load-bearing lines recovered individually; the FFT thread's large attachment-style
listings (Chip's ~500-line spectrographs, OBEX lib) were elided. Re-fetch specific
posts if full source is needed for authoring.

---

## Merged reconciliation queue

Findings to disposition in the **separate reconciliation pass** (audit each target
against these, per policy §5). 🟡 hint = Chip Gracey (needs proving); 🟢 = credible-community
(verify); ⚠️ = flagged even at its tier (contested or relayed — must verify before publishing).

### → I/O & Smart Pins User Guide (IOSP)
| # | Finding | Section | Action | Trust |
|---|---------|---------|--------|-------|
| I1 | Reciprocal counter = 3 cells, modes `%10101/%10110/%10111` = `P_COUNTER_TICKS/HIGHS/PERIODS` | Ch.14/15 | verify present + correct; enrich | 🟡 hint |
| I2 | 64-bit intermediate math (QMUL→SETQ→QDIV) prevents overflow computing freq=periods·sysfreq/clocks | Ch.15 | verify example uses it | 🟡 hint |
| I3 | Counter terminology: "ticks/highs/periods"; duty = highs÷ticks ("density") | Ch.14/15 | align wording | 🟡 hint |
| I4 | Counter pins are NOT consumed — still usable as general I/O; 2-cell wireless measure via `P_MINUS2/3_A/B` (±3 pins, no jumper) | Ch.14 | verify + add technique | 🟡 hint/🟢 |
| I5 | Smart-pin ADC self-biases to ~VIO/2 (mic input needs no divider) | ADC ch. | verify + note | 🟡 hint |
| I6 | Goertzel SINC2 sensitivity (noise every 30–60 ms) if iteration count varies | ADC/Goertzel ch. | add caveat + cross-ref Streamer | 🟡 hint |

### → P2AN004 (Frequency / Period / Pulse Measurement)
| # | Finding | Action | Trust |
|---|---------|--------|-------|
| A1 | Reciprocal modes + 64-bit compute (`muldiv64`) as the core method | fold into recipe | 🟡 hint |
| A2 | Reciprocal auto-scales any input; ceiling ≤ ~100 MHz @250 MHz sysclk | method-selection + range note | 🟢 ⚠️ (exact ceiling) |
| A3 | Reciprocal vs fixed-gate tradeoff; does NOT measure jitter | method-selection | 🟢 |
| A4 | Canonical Ariba Spin2 port `muldiv64(clkfreq, periods, ticks-1)` | example (compile-cert) | 🟢 ⚠️ (`ticks-1` rationale) |
| A5 | Crystal `%CC` cap modes shift ppm → duty aperture-walk; `%10/%11` pF value **contested** (Chip 7.5/15 vs jmg 15/30) | accuracy caveat | 🟡 hint ⚠️ (verify vs Silicon Doc) |
| A6 | TSL235R light-to-frequency Quick-Byte drivers as a related measure source | related-links | 🟢 |

**Status (2026-07-01) — RECONCILED into P2AN002/P2AN004 opus-masters.** A1 already present (reciprocal + `muldiv64` core; MULDIV64 prose ripple in commit 9f5473e7). A2/A3/A5 folded as method-selection & accuracy notes (range below ½ sysclk; averages so does not measure jitter; reading only as accurate as clkfreq — no contested pF/ceiling figures cited). A6 already in Resources. **A4 `ticks-1` NOT adopted** — the correction's rationale is unverified in-thread; our formula `MULDIV64(periods, clkfreq, ticks)` is the correct reciprocal form and stays. C1/C2/C3 folded into the "Going Further" FFT paragraph (butterfly = one QROTATE; pipelined; 79-long ~3 ms / hand-tuned ~700 µs @250 MHz). C4 folded as a library pointer (**OBEX #5361** SaucySoliton FFT/IFFT — real-input, windowing, radix-4 digit reversal) rather than a full DSP appendix, matching the note's pointer-altitude scope. P2AN002 since released v1.0.0 (2026-07-03); P2AN004 still a v0.1.0 draft.

### → P2AN002 (CORDIC for Real Work)
| # | Finding | Action | Trust |
|---|---------|--------|-------|
| C1 | **Crown jewel:** one `SETQ`+`QROTATE` = a complete complex twiddle multiply = one FFT butterfly rotation | worked example | 🟡 hint |
| C2 | CORDIC pipelining (8-cycle cadence, unroll to hide latency): ~3 ms → ~700 µs @250 MHz for 1024-pt | throughput section | 🟡 hint/🟢 |
| C3 | 10-pass FFT structure with skip-when-angle-0 optimization | structure | 🟡 hint |
| C4 | Real-input FFT, radix-4 digit reversal, windowing (SaucySoliton OBEX fft-ifft) | DSP appendix | 🟢 |

### → Streamer Programming Guide
| # | Finding | Action | Trust |
|---|---------|--------|-------|
| S1 | **Goertzel SINC2 requires constant iterations/cycle** — non-power-of-two `SETXFREQ` D corrupts current+next GETXACC sample. Workarounds: (1) power-of-two sysclk (256 MHz not 250 for 1 MHz), (2) use SINC1, (3) SINC2 with XZERO start + period < 20 ms | new subsection (erratum) | 🟡 hint |
| S2 | HDMI/DVI blanking is display-limited not analog-mandated; hblank floor ~16→68 px, multiple-of-8; vblank floor 8 lines | HDMI timing | 🟡 hint/🟢 |
| S3 | HDMI audio (data-island) needs ~34 hblank pixel-periods vs ~16 video-only | HDMI audio | ❌ **RETRACTED** — Wuerfel_21 later corrected 34 as ~40% low; relay-by-cgracey ≠ endorsement, never spec-sourced. Figure **removed in v1.0.4**; §15.2 now points to the HDMI data-island spec. |
| S4 | SETQ block RDLONG/WRLONG burst = 1 clock/long | FIFO/burst section | 🟡 hint |
| S5 | Streamer scope-mode MSPS capture feeding FFT | capture example | 🟢 |

**Status (2026-07-01) — RECONCILED into the Streamer Programming Guide; shipped in v1.0.3 (2026-07-03).** S1 folded as a §10.4 caution (SINC2 constant-iteration-count silicon limitation + 3 workarounds; Silicon-Doc note 2024.12.16) + an App-D checklist item. S2 + S3 folded into §15.2 (blanking display-limited 16–68 px / mult-of-8 / ~8-line vblank; audio ~34 px flagged community-measured, verify vs data-island spec).

**CORRECTION (2026-07-04, shipped v1.0.4) — forum-provenance sweep.** Two of the S2/S3 figures were forum-tier numbers stated above their source's confidence and were removed/reframed per the Titus-tier discipline (`feedback_forum_material_is_titus_tier`; `document-audit` #4b / `ingest-source` §5): **S3 (~34 px audio)** — RETRACTED by its author (Wuerfel_21: ~40% low), relayed-not-endorsed by cgracey, never spec-sourced → removed; §15.2 now points to the HDMI data-island spec. **S2 "multiple-of-8"** — that rule is documentary for the `hdmi_base` *pin number* (Silicon Doc), NOT for blanking width → the blanking-width "must be mult-of-8" assertion removed. The genuinely-observed per-display floors (16–68 px, ~8-line vblank) stay, framed as display-specific observations. S1's "< 20 ms" bound reframed as approximate/verify (Chip's forum figure, not in the Silicon-Doc note). S5 folded as a §9.2 capture-to-spectrum pointer (→ P2AN002). **S4 DEFERRED** — "SETQ block RDLONG/WRLONG = 1 clk/long" is a hub-transfer fact, a *different* mechanism from the streamer's RDFAST/WRFAST FIFO; folding it into the FIFO discussion would be a technical conflation. Route to PASM2/hub docs, not this guide. **Y5 (SETPIV/BLNPIX)** → PASM2 YAML (yaml head), ⚠️ community-reverse-engineered — verify semantics before use. **D1 (8-bit sub-pixel model)** → DEBUG-window manual, not the Streamer guide.

### → YAML / Silicon-Doc reconciliation
| # | Finding | Target | Action | Trust |
|---|---------|--------|--------|-------|
| Y1 | Confirm the Silicon-Doc **2024.12.16 SINC2 note** is present in our ingested copy | Silicon Doc extract | verify presence | 🟡 hint |
| Y2 | `REP` blocks interrupts | rep.yaml | verify documented | 🟡 hint |
| Y3 | CORDIC auto-waitstate 8/16-clk spacing (explicit NOPs unnecessary) | cordic/qrotate YAML | cross-check | 🟢 |
| Y4 | QMUL/QDIV signed-word limitation | qmul/qdiv YAML | cross-check | 🟢 |
| Y5 | `SETPIV`(alpha=low 8 bits)+`BLNPIX` pixel-blend; `RGBSQZ`/`RGBEXP` for 16bpp; 32bpp/LUMA only | setpiv/blnpix/rgbsqz/rgbexp YAML | verify semantics | ⚠️ community-reverse-engineered |

**Status (2026-07-02) — RECONCILED into the served YAML (ships in a release-yamls patch).** **Y1** applied: added a `sinc2_constraint` field to `language/pasm2/getxacc.yaml` (register F-190) — attributed to the Silicon Doc's own note "NOTE ABOUT GOERTZEL SINC2 MODE (2024.12.16)" (`sources/silicon-doc/silicon-doc-text.txt:1704-1705`, found in the DOCX re-extraction of 2026-08-26), not to the forum post; when this status was written the released copy was believed to lack the note. **Y2** verified already present — `pasm2/rep.yaml` states "Interrupts stalled during execution." **Y3** no change — `qrotate`/`qvector`/`cordic` already document the 8-clock hub-window spacing; the "no manual NOPs needed" corollary is derivable from that and only a 🟢 community claim (not shipped as new authoritative fact). **Y4** no change — `qmul`/`qdiv` already documented unsigned throughout (the "signed-word" note = the unsigned nature; digest itself flags it as possibly interpretation, not a hardware limit). **Y5** no change — `setpiv` ("blend factor to D[7:0]"), `blnpix`, `rgbsqz`, `rgbexp` already carry the correct semantics; the ⚠️ community reverse-engineering merely confirms them. (The F-188 overflow sweep also surfaced F-189 in `timing_operations.yaml` — fixed same pass.)

### → DEBUG display docs
| # | Finding | Action | Trust |
|---|---------|--------|-------|
| D1 | 8-bit sub-pixel (1/256 px) coordinate+diameter model behind DEBUG anti-aliased line draw | reference note | 🟡 hint |

---

*Next step: the reconciliation pass — audit each target doc/YAML against its rows,
route Chip Gracey hint contradictions/extensions to `P2KB-CORRECTION-FINDINGS.md` with their proof route, verify
🟢/⚠️ items before use. Ingestion (this batch) is finding + understanding only.*

---

## Re-label record 2026-11-27

The trust ruling of 2026-11-25 says only a revision of a Parallax official document
carries documentary trust; Chip Gracey's clarifications, forum posts and comments are
hints that would need proving (a bench run, or a Parallax document revision), and a
hint is never cited as a source of a fact. This folder was re-labelled to it:

- `FORUM-THREAD-INGESTION-POLICY.md` §1 trust table, §3 `INGEST.md` section set, §5
  routing: `cgracey` moves from 🏆 AUTHORITATIVE to 🟡 HINT; findings are routed with
  their proof route and do not flow into docs or YAML until proved.
- Each thread's `INGEST.md`: participant-table row for `cgracey`, the findings heading
  ("trusted gold" becomes "hint findings"), and the topic-class lines that called him
  authoritative. The CG-N findings are unchanged in content; only their label changed.
- This index: the Trust cells that read 🏆 for a Chip Gracey finding now read 🟡 hint;
  the SINC2 note in the 2026-07-02 status is attributed to the Silicon Doc
  (`silicon-doc-text.txt:1704-1705`), not to "Chip's designer report".
- `raw-capture.md` files: not touched (verbatim evidence).
- Not re-opened here: the 2026-07-01 to 2026-07-04 reconciliation statuses record what
  was done at the time. Any served YAML field that cites a forum post as its source is
  for the served-content audit, not edited in this record.

## Re-label record 2026-12-01

A second pass over `sources/` and `external-inputs/` found authority language the first one left. Changed:

- `HDMIAnti-aliased-24-bits-per-pixel/INGEST.md`: CG-4's title, Means and Affects lines, findings row 3 and the open
  question no longer state the ~34 px HDMI-audio figure as a requirement; they say it is retracted (S3 above). The
  SETPIV/BLNPIX question reconciles against the Silicon Doc and the instruction CSV, not the served YAML.
- `ReciprocalCounterDemo/INGEST.md`: the `%10`/`%11` crystal-cap discrepancy (CG-5) is settled by the Silicon Doc
  (`silicon-doc-text.txt:2710`, `:2715`: 15 pF and 30 pF per pin), not by the served YAML.
- `1024-point-FFTin79longs/INGEST.md`: "confirmed by Chip" reads as a hint; the QMUL/QDIV open point needs a bench result
  or a Parallax passage, not Chip's confirmation.
- This index: the SINC2 row names its proof (the Silicon Doc note and EF-072).
- `raw-capture.md` files: not touched.
