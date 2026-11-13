# P-N streamer filter lag at taps 1..22, Visit 4: first-reader analysis (2026-11-13)

First reader. Method: AUTHORITATIVE-SOURCES §1.5.3. I checked the gates first. I derived every cell from the RAW rows (L33-L1459 and L1600-L1759) against the pre-registered model, cells and readings (`pn-design.md` §V4, V4.1-V4.7; the source header `S:74-253`). I fitted the model's constant from filt0 at taps 1..7 as the design says. I opened the program's INTERIM and FINAL REPORT lines (L1460-L1599, L1760-L1915) only after my derivation was final, then compared line for line.

Log (git-ignored; cited `L<n>`): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/logs/debug_261113-154722.log` (1,918 lines, 545,383 bytes; 2026-11-13 15:47:22-15:49:59 local; Visit-4 load 2).
Program (cited `S<n>`): `.../campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pn-filter-lag-wrap-order.spin2`, commit `9825e495` (the working tree equals it).
Design: `engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pn-design.md` §V4; review `pn-review-v4-1.md`; run sheet `RUN-SHEET-VISIT-4.md` (its INTERIM lines are superseded by the FINAL REPORT).
Ledger entries compared: EF-095 (`P2-EMPIRICAL-FINDINGS.md:1730`), EF-225..EF-228 (`:3546`, `:3585`, `:3606`, `:3625`). Visit-2 analysis format: `engineering/analysis/2026-11-13-evidence-trust-v2-results/pn-analysis.md`.

**Headline.** Every gate passed. Every one of the 1,586 runs is clean (CAR ok and CW ok in 1,586 of 1,586, 0 HUNG). The cross-tap model

lag = (N − 1)·P + ((P/2 − c − ψ) mod P) + 2, with P = 2^T

fits every cell at every tap tested, 1..22, for all four filters, with one constant fixed from taps 1..7: **c = 4** in the GETCT frame (δ = 6, so c + δ = 10 in the rig's CT-target frame). My own scan shows that at every tap 8..22 only c ≡ 4 (mod P) fits the cell set; no other integer residue does. filt1, filt2 and filt3 equal filt0 cell for cell (exactly, not only within a sample) at taps 1, 2, 4..7 and at 10, 14, 19, 22. The target of the re-run (taps 10, 14, 19, 22) therefore has a verdict. My derivation and the program's printed lines agree on every gate and every reading: no difference, no non-result word.

Scripts (mine, scratch dir `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/v4pn1/`, run with `python3 -I <script> <log>`; they only read the log):
- `parse.py`: parser of the RAW rows.
- `derive.py`: plan rebuild from the loops, CAR, CW, GPH, XINIT, FALL, SRC VS REF, CTLT, NIB, CTLP, SEL, CTLT3, ladder and c fit, FT, SWEEP and LONG fits, LONG vs filt0.
- `discrim.py`: for each tap 8..22, every integer c' residue tested against the cells; the no-P/2-term alternative; the wrap-pair raw values; the c ± 1 and c ± 128 alternatives.
- `etarget.py`: the Visit-2-style e_T in the target frame from this run's LAD cells.
- `extra.py`: exact-equality tallies, line ranges, cell citations, timing by group.
- `words.py`: non-result word counts by region and the interim-against-final comparison.
- `gaps.py`: the line-to-line time gaps.
- `v2cmp.py`: the 18 Visit-2 long-tap lags (typed from the Visit-2 analysis §2.4) against this run's cells.
- The rebuild is in `.../scratchpad/v4pn1/build/`.

## 0. Binary, board and counts

| Item | Value |
|---|---|
| Binary the log downloaded | `test-evidence-trust-pn-filter-lag-wrap-order.bin`, **28,454 bytes**, modified 2026-11-13T19:52:41.079Z (L14); checksum SUCCESS (L16). The log carries the size and time, not the hash. |
| Container file | `tests/test-evidence-trust-pn-filter-lag-wrap-order.bin`, 28,454 bytes, mtime 2026-11-13 12:52:41 -0700 (= 19:52:41Z, equal to the L14 time), SHA-256 `e586d0486f37ae38e1c296566952ab6667918b384030520a66e0d7e1bceec770` |
| Rebuild here | `pnut-ts -d` v1.55.12 (build date 11/12/2026) on a copy of the committed source (byte-identical to `git show 9825e495:<path>`; `git diff HEAD` empty): 28,454 bytes, SHA-256 `e586d048…c770`. `cmp` with the container `.bin`: identical. |
| Size and expected build | log = container = rebuild = run sheet row 2 (`RUN-SHEET-VISIT-4.md:23`) = design V4 (28,454 B, `e586d048…`) |
| Run conditions | From the operator: bare Rev C P2 Edge, nothing attached, no jumpers, 20 MHz crystal, 200 MHz, `pnut-ts -d` v1.55.12, RAM load, no power-cycle. The log's header line names the program, v1.55.12 `-d`, 200 MHz, nothing attached (L20). |
| Run count | L1761: 1,586 runs, 0 HUNG, plan errors 0. Parsed: 1,586 RAW lines, indices #0..#1585 contiguous, no truncated line (none ends in `~`). Group counts equal V4.3: CTLT 18, NIB 4, CTLP 10, SEL 8, LAD 568, FT 228, SWEEP 110, LONG 640 (= 1,586). The order of (group, filter, length, tap, phase, index, xs, rep, K) equals the plan I rebuilt from `run_n1` / `phv_long` / `lad_*` / `ft_tap` / `swp_tap` / `long_tap` (`S:457-512`, `S:980-1048`) cell for cell: 0 field mismatches. |
| Line ranges | CTLT L33-50 (#0-17) · NIB L51-54 · CTLP L55-64 · SEL L65-72 · LAD L73-640 (#40-607) · FT L641-868 (#608-835) · WRAP PLAN L869 · SWEEP L870-979 (#836-945; tap 8 L870-879, 9 L880-889, 11 L890-899, 12 L900-909, 13 L910-919, 15 L920-929, 16 L930-939, 17 L940-949, 18 L950-959, 20 L960-969, 21 L970-979) · LONG tap 10 L980-1139, 14 L1140-1299, 19 L1300-1459 (#946-1425) · INTERIM REPORT L1460-1599 · LONG tap 22 L1600-1759 (#1426-1585) · FINAL REPORT L1760-1915 · `<END_SESSION>` L1916 |
| Per-run integrity | All 1,586 runs: done 1, bytes written = planned (recomputed from `leg`'s count formula, `S:588-590`), late 0, pad 1, null 0. CAR ok in 1,586 of 1,586 by my recomputation (REF edge count 2·np, SRC count = n, `tr&(P-1)` = φ, first REF edge a rise, REF intervals = H/K exactly and alternating, FX directions = REF directions, construction T 8..12 edges at interval 64); my CAR equals the printed `CAR ok` in every row. CW ok in 1,586 of 1,586 by my decode of `hw`, `fx`, `nco` (`S:1324-1365`). Every printed lag list equals (FX − REF sample)·K recomputed from the edges. Every `psi` equals (`ph` + `g-tr`) mod 2^T. |
| Gates printed | `=== GATES: CFG 1 CERT 1 CW 1 CTLT 1 NIB 1 CTLP 1 SEL 1111 CTLT3 1 GPH 1 CFIX 1` (L1914); interim the same (L1599). CFG: the WORDS line (L30) equals every `_X` constant (`S:341-353`, `S:282-285`); no RIG FAIL CFG. CERT passed (L31). |
| Timing | Download L14 15:47:22.282 → first RAW 15:47:23.302 → last RAW (#1585, L1759) 15:49:50.379 → `=== END ===` L1915 15:49:59.576: **157.3 s** load to end, 147.1 s of RAW lines, against the design's about 150 s (estimate). By group: LAD 13.4 s, FT 4.5 s, LONG tap 10 / 14 / 19 / 22 3.2 / 3.5 / 14.7 / 101.9 s (design estimates 8.2 / 3.3 / 2.3 / 2.7 / 13.9 / 94.6). The estimates were not silicon timing; the shortfall is not chased, no reading depends on it. |
| Hang check | Largest gap between any two timestamped lines: 0.958 s (L15 to L16, the download), then 0.905 s at several tap-22 runs (the run's own settle). Between RAW #1425 and #1426 the INTERIM REPORT ran 6.80 s (L1460 15:48:08.486 to L1599 15:48:15.284); its lines are at most about 0.4 s apart. **Gaps over 10 s: 0.** No hang. |
| Size | 1,918 lines and 545,383 bytes against the design's about 1,950 and 530 KB. Link: no dropped line (contiguous indices, report complete, `<END_SESSION>` printed). |
| Non-result words | RIG FAIL 0, NO READING 0, NOT SEPARABLE 0, WITHHELD 0, HUNG 0 (only the two count lines `0 HUNG`, L1461 and L1761), OTHER 0, MIXED 0, DISAGREE 0, DIFFERS 0. The words appear only in the header legend (L26-L28) and as zero counts: `differ 0` ×57 and `no reading 0` / `off 0` / `CAR failed 0` in every reading line, and the phrase `direction differs on 0`. No count is non-zero (grep `differ [1-9]`, `no reading [1-9]`, `off [1-9]`, `failed [1-9]`: 0 matches). §3 lists them. |
| Interim against final | Every `INTERIM ` line (140, all L1460-L1599, none outside) equals its final line after the prefix and timestamp are removed, except 8: the report header, the `RUNS` count (1,426 against 1,586), `CW` (1,426 runs), `GPH`, `XINIT FRAME` and `FALL FRAME` (1,408 against 1,568 runs with CAR), the LONG header (`taps 10, 14, 19 (tap 22 not yet run)`), and the `GATES` line. The final adds the 14 tap-22 LONG lines (7 readings with their headers) and `RESTORE`. No reading changed between the two reports. The final supersedes the interim; the interim was not needed as the record. |

## 1. Summary

| Cell | Printed (line) | Re-derived | Status |
|---|---|---|---|
| CFG, CERT | passed (L30-31) | CFG words equal the decode; CERT passed | passed |
| CW | PASSED, 1,586 runs (L1763) | 1,586 of 1,586 | passed |
| CTLT | REPRODUCED, 15 runs (L1764) | 15 of 15: 0 / 3 / 4 / 6 / 9 | passed |
| NIB | PASSED (L1765) | edges at 71 / 72 / 73 / 74, each +1 per xs, lag 0 | passed |
| CTLP | REPRODUCED, 10 runs (L1766) | 10 of 10 | passed |
| SEL filt0..3 | SELECTS FILT0..3, 2 of 2 each (L1767-1770) | same | passed |
| CTLT3 | REPRODUCED; S_rise = S_fall = {34..41}; construction T runs #15-17 read 35 on rise and fall (L1771-1776) | same | passed |
| GPH | PASSED, one value 6 clocks over 1,568 runs (L1777) | δ = 6 in 1,568 of 1,568 | passed |
| CFIX | PASSED, c = 4, c + δ = 10 (L1778) | c = 4 at every tap; the WRAP PLAN x = 10 (L869) equals c + δ | passed |
| XINIT FRAME | ONE VALUE -6 (L1780) | −6 in 1,568 of 1,568 | observation |
| FALL FRAME | SAME FRAME AS THE RISE, 6 (L1781) | gf − tf = 6 in 1,568 of 1,568 = δ | observation |
| SRC VS REF | SAME SAMPLE ON EVERY EDGE, 3,272 edges (L1782) | 3,272 of 3,272 at difference 0; 0 direction mismatches | observation |
| BAND taps 1..7 | FILLS THE BAND at every tap and length (L1784-1811) | the lag range equals the model band at all 22 tap/length sets | **accepted** |
| LAD taps 1..7 | MODEL HOLDS, c = 0 mod 2, 0 mod 4, 4 mod 8, 4 mod 16, 4 mod 32, 4 mod 64, 4 mod 128 (L1788, 1793, 1798, 1803, 1806, 1809, 1812) | same; 0 out-of-band edges, one c per tap, 0 CAR fails | **accepted** |
| MODEL taps 1..7 | HOLDS FOR TAPS 1..7, c = 4 (L1813) | all six adjacent pairs agree | **accepted** |
| FT filt1..3, taps 1, 2, 4..7 | SAME AS FILT0, every cell, 18 of 18 lines (L1815-1832) | same: 228 of 228 cells equal edge for edge | **accepted** |
| SWEEP taps 8, 9, 11, 12, 13, 15..18, 20, 21 (filt0 L0) | FITS THE MODEL, 10 of 10 cells each (L1834-1855) | same; largest \|lag − model\| = K − 8 or less at each tap | **accepted** |
| LONG filt0..3 × L0..L3 × taps 10, 14, 19, 22 | FITS THE MODEL, 40 of 40 cells each, 16 lines (L1857-1910) | same | **accepted** |
| LONG filt1..3 vs filt0, 4 taps | SAME AS FILT0 WITHIN ONE SAMPLE, 40 of 40, 12 lines (L1861-1912) | same, and in fact exactly equal (difference 0) in all 480 cells | **accepted** |

The program's lines and my derivation agree everywhere: 0 differences across 11 gate verdicts, 3 frame readings, 22 BAND lines, 7 LAD lines, MODEL, 18 FT lines, 11 SWEEP lines, 16 LONG fit lines and 12 LONG-vs-filt0 lines. No reading fell outside the pre-registered set.

## 2. Per-cell derivation

Notation: P = 2^T, N = 2, 3, 5 or 8 flip-flops, K = clocks per sample (1 at taps 0..7, 2^(T−7) above), lag = (FX sample − REF sample)·K, ψ = the printed `psi` (= g mod P), D = lag − (N−1)·P − 2, model(c) = (N−1)·P + ((P/2 − c − ψ) mod P) + 2. A cell fits when every edge has \|lag − model\| < K.

### 2.1 Gates

- **CAR, row #69 (L102)**, LAD f0 L0 T3 φ5. N 2, P 8, H 64, np 2, count 64 + 3·64 + 24 + 128 = 408 samples, 204 bytes. Printed 204/204.
  - REF 143 270 399 526 = samples 71↑ 135↓ 199↑ 263↓: intervals 64 = H/K, rise first, alternating.
  - FX 173 300 429 556 = 86↑ 150↓ 214↑ 278↓: same directions; SRC = REF.
  - `tr&(P-1)` 5 = φ; late 0, pad 1, null 0. CAR ok.
  - Lag 15 on all four edges. ψ = 3, so D = 15 − 8 − 2 = 5, and c = (P/2 − ψ − D) mod 8 = (4 − 3 − 5) mod 8 = 4. Model(4) = 8 + ((4 − 4 − 3) mod 8) + 2 = 15.
- **CW**: LONG f2 L2 T19 (#1370, L1404): `hw $4000_0153` decodes to filter 2, length 2, tap 19; `fx $60C0_0000` to A = rel −2, `%FFF` = %110; `nco $0008_0000` << 12 = `$8000_0000`, so K = 4,096. H multiple of P and np = 1 above tap 7. All 1,586 rows decode.
- **CTLT** (L33-47, 15 runs): unfiltered lag 0 ×3; filt0 L0..L3 at tap 0 lag 3 / 4 / 6 / 9 on all 10 edges of 3 runs each. 15 of 15 → REPRODUCED.
- **NIB** (L51-54): REF samples 71 135 199 263 at xs 0, 72 136 200 264 at xs 1, 73 … 265 at xs 2, 74 … 266 at xs 3; FX moves with it; lag 0. Each extra clock moves every edge exactly one sample → PASSED.
- **CTLP** (L55-64): unfiltered 0, 0; filt0 L0..L3: 3, 3 / 4, 4 / 6, 6 / 9, 9 → REPRODUCED.
- **SEL** (L65-72): every run's lags are all 3 → SELECTS FILT r for r = 0..3 (the other three filters at 8 flip-flops would give 9).
- **CTLT3**: the 32 edges of the 8 LAD T3 L2 cells give S_rise = S_fall = {34, …, 41}. Construction-T tap-3 runs #15-17 (L48-50) read lag 35 on all 10 edges, rise and fall, in both sets; 37 ∈ S → REPRODUCED.
- **GPH**: δ = g − (last rise target) = 6 in 1,568 of 1,568 construction-P runs with CAR (all the runs but the 18 construction-T ones).
- **CFIX**: see §2.3.

### 2.2 Timing frames (gate nothing)

- **XINIT FRAME**: tr − tx − xlead = −6 in 1,568 of 1,568 runs, at every tap and K. This is the Visit-2 finding `tr − tx = 64·K + xs − 6`.
- **FALL FRAME**: gf − (the last fall's target) = 6 in 1,568 of 1,568 runs, equal to δ. So `drvl #pin` / `getct x` is in the same frame as `drvh #pin` / `getct x`, measured (`S:84-86`).
- **SRC VS REF**: over the 3,272 edges of the K = 1 construction-P runs (every NIB, CTLP, SEL, LAD and FT run), the SRC own-IN sample minus the REF sample is 0 on every edge, and the new level is equal on every edge. Relative-A routing adds no clock against the pin's own IN (K > 1 rows print no `src` edges, by design: 0 rows do).

### 2.3 The ladder: filt0 at taps 1..7, every phase (568 cells)

For each edge, D = lag − (N−1)·P − 2 must lie in 0..P−1, and c mod P = (P/2 − ψ − D) mod P. Result of my script:

| Tap | Cells | Phases | c mod P (values over all edges) | Out-of-band edges | BAND lag range per N (equals the model band) |
|---|---|---|---|---|---|
| 1 | 8 (4 lengths × 2) | 2 | 0 mod 2 (32 of 32) | 0 | 4..5, 6..7, 10..11, 16..17 |
| 2 | 16 | 4 | 0 mod 4 (64 of 64) | 0 | 6..9, 10..13, 18..21, 30..33 |
| 3 | 32 | 8 | 4 mod 8 (128 of 128) | 0 | 10..17, 18..25, 34..41, 58..65 |
| 4 | 64 | 16 | 4 mod 16 (256 of 256) | 0 | 18..33, 34..49, 66..81, 114..129 |
| 5 | 64 (L0, L3 × 32) | 32 | 4 mod 32 (256 of 256) | 0 | 34..65 (N 2), 226..257 (N 8) |
| 6 | 128 (L0, L3 × 64) | 64 | 4 mod 64 (512 of 512) | 0 | 66..129, 450..513 |
| 7 | 256 (L0, L3 × 128) | 128 | 4 mod 128 (1,024 of 1,024) | 0 | 130..257, 898..1025 |

- Hand-traced rows: #69 above (tap 3, c = 4); #544 (L577) LAD f0 L3 T7 φ64: ψ = 70, lag 1,016, D = 1,016 − 7·128 − 2 = 118, c = (64 − 70 − 118) mod 128 = 4.
- Every edge of every cell has the same lag (rise and fall alike; 0 cells with differing edges).
- Adjacent pairs agree: c mod 2 = 0 = (4 mod 2); c mod 4 = 0 = (4 mod 4); and every later tap's c ≡ 4 reduces to the earlier tap's. So one c mod 128 = 4; taken in −64..63, **c = 4**. δ = 6, so the target-frame constant c + δ = 10, which equals the WRAP PLAN's x (L869; a planning value I did not use to derive it).
- BAND: at every tap and length the lag range fills the model band exactly. This closes EF-225's "taps 5-7, phases other than the eleven" at lengths 2 and 8.
- **Equivalence with EF-225's e_T.** The Visit-2 form D = (e_T − φ) mod P, φ = the CT target mod P, follows from this model with e_T = (P/2 − (c + δ)) mod P = (P/2 − 10) mod P. From this run's LAD cells, e = (D + φ) mod P is one value per tap: 1, 0, 2, 14, 6, 22, 54 for T = 1..7 (1 of 1 value per tap over 32 / 64 / 128 / 256 / 256 / 512 / 1,024 edges). These are EF-225's values exactly. The cross-tap structure that Visit 2 printed as INCONSISTENT is therefore one constant with a P/2 term.

### 2.4 FT: filt1, filt2, filt3 against filt0 at taps 1, 2, 4..7

Each FT cell equals the filt0 LAD cell of the same length (L0 or L3) and phase on every edge (exact at K = 1): filt1, filt2 and filt3 each 4 + 8 + 16 + 16 + 16 + 16 = 76 cells at taps 1, 2, 4, 5, 6, 7; 228 of 228 equal, 0 differ, 0 no reading. Hand-trace: #835 (L868) FT f3 L3 T7 φ112: ψ 118, lag 968 = model(4) = 7·128 + ((64 − 4 − 118) mod 128) + 2 = 896 + 70 + 2 = 968.

### 2.5 SWEEP: filt0, 2 flip-flops, taps 8, 9, 11, 12, 13, 15, 16, 17, 18, 20, 21

c = 4 from §2.3, applied unchanged. Ten cells per tap (8 spread phases j·P/8, then the wrap pair at x = 10). All 110 cells fit, 0 off, 0 no reading:

| Tap | K | Largest \|lag − model\| | Tap | K | Largest \|lag − model\| |
|---|---|---|---|---|---|
| 8 | 2 | 1 | 16 | 512 | 504 |
| 9 | 4 | 2 | 17 | 1,024 | 1,016 |
| 11 | 16 | 8 | 18 | 2,048 | 2,040 |
| 12 | 32 | 24 | 20 | 8,192 | 8,184 |
| 13 | 64 | 56 | 21 | 16,384 | 16,376 |
| 15 | 256 | 248 | | | |

The deviation is always inside K and equals a quantisation residue (V4.2); at taps ≥ 12 it is K − 8, the same arithmetic EF-225's analysis noted.

**The wrap pair (the discriminating cell).** Index 8 sits at ψ = P/2 − c (model D = 0, the least lag) and index 9 one clock later (D = P − 1, the greatest). Observed, filt0 L0 (my table `discrim.py`):
- tap 8: ψ 124, lag 258 (model 258, #844 L878); ψ 125, lag 512 (model 513, #845 L879);
- tap 22: ψ 2,097,148, lag 4,194,304 (model 4,194,306); ψ 2,097,149, lag 8,388,608 (model 8,388,609).
- At each tap the index-9 lag minus the index-8 lag is within K of P − 1: the sawtooth's wrap sits exactly where ψ = P/2 − c.

**Which c fit.** For each tap 8..22 I tried every integer residue c' = −P/2 .. P/2 − 1 against all cells of that tap (SWEEP, or LONG all four filters and lengths):
- exactly one fits, c' = 4, at all 15 taps. The 8 spread phases alone leave a window of 3 (tap 8) to 65,535 (tap 22) values; the wrap pair removes all but c' = 4. This is what V4.2 predicted.
- The "no P/2 term" alternative (the same formula with the half-period term removed, one constant per tap) fits each tap alone only with a tap-specific constant: c'_T = 4 − P/2 (mod P), i.e. −124, −252, −508, −1,020, … −2,097,148 at taps 8, 9, 10, 11, … 22 (one fitting residue per tap in −P/2 .. P/2 − 1). It is the same function with c shifted by P/2, so it is not a rival model; what it cannot do is serve two taps with one number. With no P/2 term, no single offset describes taps 8..22 (the constants above all differ), and none of them is the taps-1..7 constant (4 mod 128 reduces to a different residue at each of these taps).
- c = 3 and c = 5 (tap 10 and tap 22, filt0, all lengths): 4 of 40 cells off; the off cells are the wrap pair (index 9 off by +4,194,302 for c = 3 at tap 22; index 8 off by −4,194,305 for c = 5).
- c = 132 (= c + 128): off at 40 of 40 cells at tap 10; 4 of 40 at tap 22 (index 8 off by −4,194,178). c = −124 (= c − 128): off at 40 of 40 at tap 10 and 36 of 40 at tap 22.

### 2.6 LONG: filt0..filt3 × L0..L3 × taps 10, 14, 19, 22 (640 cells)

Ten phases per cell group, two edges per run (one pulse), K = 8 / 128 / 4,096 / 32,768. All 16 filter-tap sets: 40 of 40 cells fit, 0 off, 0 no reading.

| Tap | K | Largest \|lag − model\| (all four filters) |
|---|---|---|
| 10 | 8 | 6 |
| 14 | 128 | 120 |
| 19 | 4,096 | 4,088 |
| 22 | 32,768 | 32,760 |

- Hand traces:
  - Tap 10: #948 (L982) LONG f0 L0 T10 φ256: REF 131, FX 449, (224 − 65)·8 = 1,272 (REF/FX samples 65 and 224). ψ 262, model = 1,024 + ((512 − 4 − 262) mod 1,024) + 2 = 1,272. Equals Visit-2's raw 1,272.
  - Tap 19: #1370 (L1404) LONG f2 L2 T19 φ262,144: lag 2,617,344 = Visit-2's AF = DEF value (filt2 L2 at its Table 30 setting).
  - Tap 22 wrap pair: #1464 (L1638) f0 L3 ψ 2,097,148: model 7P + 0 + 2 = 29,360,130; REF 131 → 65, FX 1,923 → 961, (961 − 65)·32,768 = 29,360,128; lag − model = −2, inside K → fits. #1465 (L1639) ψ 2,097,149: model 7P + (P − 1) + 2 = 33,554,433; (1,089 − 65)·32,768 = 33,554,432; −1 → fits.
  - Tap 22 filt3 L3 at its Table 30 setting: #1580 (L1754) φ P/2: lag 33,521,664 = Visit-2's AF = DEF value (EF-227); ψ 2,097,158, model(4) = 7P + ((P/2 − 4 − 2,097,158) mod P) + 2 = 33,554,424; lag − model = −32,760, inside K → fits.
- Each filter was set by the run's own HUBSET word (CW decodes it); filt2 L2 T19 and filt3 L3 T22 are their Table 30 settings, set explicitly here.

**LONG filt r vs filt0** (r = 1..3, same length and phase): 40 of 40 cells within one sample at each of 12 filter-tap sets. My stricter tally: the lags are **exactly equal** (difference 0) in 480 of 480 cells, not just inside K. So the filter index changes nothing at these taps, lengths, phases and edges, up to a sample at which the capture would otherwise show it: a difference of one sample or more would have been visible, and none was.

### 2.7 Quantisation

At K > 1 a lag is a whole multiple of K, so a fit means "within one sample of the model", which is what the program judges (`|lag − model| < K`). The scan in §2.5 shows the wrap pair fixes c to the clock regardless. Visit-4 rows at one sample per clock (taps 1..7) are exact integers: no quantisation is involved in the ladder, which is where c is fixed.

## 3. Non-result words

Counts, over the whole log (`words.py`, `grep`):

| Word | Count in results | Where it appears |
|---|---|---|
| RIG FAIL | 0 | absent from the whole log (it prints only on a failed gate) |
| NO READING | 0 | header legend L27; every reading line prints `no reading 0` |
| NOT SEPARABLE | 0 | absent |
| WITHHELD | 0 | header legend L27 only |
| HUNG | 0 | `0 HUNG` on the two RUNS lines (L1461, L1761) |
| OTHER | 0 | header legend L27-28 only |
| MIXED, DISAGREE | 0 | absent |
| DIFFERS | 0 | header legend L27-28 only; `differ 0` ×57 and `direction differs on 0` ×2 in reading lines |

Every program line that carries a count carries zero for each of these. There is nothing to explain.

Not a result, and recorded: the INTERIM REPORT (L1460-L1599) is a complete earlier pass over runs #0-#1425 (see §0).

## 4. Draft EF records

Placeholders EF-NNN(a)..(d). No id allocated.

**Common Applicability:**
- Rev C P2, one board, bare P2 Edge, nothing attached, no jumpers.
- 200 MHz (`_clkfreq`, 20 MHz crystal, CLKMODE `$010009FB` per design); VIO not relevant (digital input path).
- `pnut-ts` v1.55.12 `-d`; `.bin` 28,454 bytes, SHA-256 `e586d0486f37ae38e1c296566952ab6667918b384030520a66e0d7e1bceec770`. Rebuilt here from commit `9825e495` = the container file. The log carries the size and time of the download, not the hash.
- Loaded to RAM, no power-cycle (operator). Visit-4 load 2; log `debug_261113-154722`, 2026-11-13 15:47.
- Pins: P32 SRC (plain pin, driven by cog DRVH/DRVL from cog RAM at a CT target), P33 REF (A = relative −1, unfiltered), P34 FX (A = relative −2, `%FFF` under test), P35 low; 4-pin capture `X_4P_4DAC1_WFBYTE` at base P32; one sample per clock at taps 0..7, one per 2^(T−7) clocks above.
- **Model frame:** ψ = g mod 2^T where g is the value a GETCT returns when it is the instruction directly after the DRVH or DRVL that changes the pin, executed in cog RAM. Not covered: hub execution, Spin2 `pinhigh()` / `getct()`, a GETCT that is not the next instruction, an edge from outside the chip (for it only the band (N−1)·P + 2 .. N·P + 1 applies, from the model's range).

**Common Support:** single-run for each claim in this load; **re-derived by me as first reader** (derivation from the raw rows agrees with every printed line); second reader pending. Taps 1..7 and the Visit-2 raw values at taps 10, 14, 19, 22 reproduce across two loads of two builds (§6), which shows stability, not wider coverage (§1.5.5).

### EF-NNN(a) · In streamer pin capture, filt0 at timing taps T = 1..7 with N = 2, 3, 5 or 8 flip-flops delays its lane against an unfiltered lane by (N − 1)·2^T + ((2^(T−1) − c − ψ) mod 2^T) + 2 clocks, where ψ is the CT phase of the edge in the frame of a GETCT right after the DRVH/DRVL that makes it and **one constant c = 4 (c + 6 = 10 in the CT-target frame) serves all seven taps**; the delay filled the whole range (N − 1)·2^T + 2 .. N·2^T + 1 at lengths 2 and 8 at every phase of taps 1..7 and at all four lengths at taps 1..4 — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (`input_routing.global_digital_filters.filter_delay`, lines 234-236); `architecture/streamer/pin-capture.yaml` (`capture_behaviour.filter_delay`, lines 183-187)
*Kind:* characterization
*Relation to the documents:* silent on a delay figure (as EF-225; SD:2780 gives the tap rate, SD:2792 the tap list, no phase or delay). Served: "Not documented: the lag … for any other tap".
*Relation to earlier entries:* **extends EF-225**, whose per-tap e_T = 1, 0, 2, 14, 6, 22, 54 are reproduced exactly (this run's e = (D + φ) mod 2^T: one value per tap over 32 / 64 / 128 / 256 / 256 / 512 / 1,024 edges). EF-225's "no single e for all seven taps" stays true for e_T; the cross-tap form is e_T = (2^(T−1) − 10) mod 2^T in the target frame. EF-225 should not be edited; the arbiter decides whether its Status line points here (partial supersession of its cross-tap remark). EF-225's *not tested* "taps 5-7, phases other than the eleven" is closed for lengths 2 and 8.
*Applicability:* common, above.
*Coverage:*
- filt0, construction P, both edge directions (2 rises, 2 falls per cell), 568 cells.
- Taps 1..4 at all four lengths and every phase; taps 5..7 at lengths 2 and 8 (L0, L3) and every phase (32 / 64 / 128 phases).
- δ = 6 clocks (g − the rise's CT target), the same for the fall.
- c is fixed by taps 1..7 alone: c mod 2 = 0, mod 4 = 0, mod 8 = 4 … mod 128 = 4; c taken in −64..63.
- **not tested:**
  - taps 5..7 at lengths 3 and 5 (covered at eleven phases by EF-225);
  - taps 0 and 23..31 with this model (tap 0 is N + 1, EF-095);
  - the B input; a pin in a smart-pin mode; capture modes other than 4-pin; pulses shorter than (N + 2)·2^T clocks;
  - an absolute CT phase of the shift instant (c includes the OUT → pin → IN path);
  - other clock frequencies; other boards; psi from hub-executed or Spin2 code.

*Controls:* CTLT 15 of 15 (EF-095 tap-0 values), CTLP 10 of 10, NIB 4 of 4, SEL filt0, CTLT3 (S = 34..41; construction T read 35, EF-095's 37 ∈ S), CAR and CW in 1,586 of 1,586, GPH one value, FALL FRAME = δ.
*Support:* single-run (cross-load agreement with EF-225's e_T); re-derived by first reader; second reader pending.
*Verdicts:* execution completed · observation LAD MODEL HOLDS at each of taps 1..7 (0 out-of-band edges, 1 c per tap, 0 CAR fails), MODEL HOLDS FOR TAPS 1..7 c = 4, BAND FILLS THE BAND (22 of 22 sets) · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pn-filter-lag-wrap-order.spin2`; log `debug_261113-154722`, L73-L640 (LAD rows), L1777-L1778, L1784-L1813.
*Result:* `LAD tap 3: cells 32, out of band 0 edges, another c 0 edges, CAR failed 0 cells: MODEL HOLDS, c = 4 mod 8` … `LAD tap 7: cells 256 … MODEL HOLDS, c = 4 mod 128`; `MODEL taps 1..7 … HOLDS FOR TAPS 1..7, c = 4 (c mod 128 = 4, taken in -64..63; frame: the GETCT after the DRVH; target frame c + delta = 10)`; raw `RAW #69 LAD f0 L0 T3 ph5 … psi 3 | lag 15 15 15 15`, `RAW #544 LAD f0 L3 T7 ph64 … psi 70 | lag 1016`.

### EF-NNN(b) · The model of EF-NNN(a), with the constant c = 4 fixed at taps 1..7 and no refit, predicts filt0's capture lag at every tested tap from 8 to 22 to within one sample (K = 2^(T−7) clocks): at taps 8, 9, 11, 12, 13, 15, 16, 17, 18, 20, 21 for 2 flip-flops, and at taps 10, 14, 19, 22 for 2, 3, 5 and 8 flip-flops; at each of these taps c is fixed to the clock, since a cell pair one clock apart across the wrap (ψ = P/2 − c and P/2 − c + 1, the least and greatest lag) is predicted and no other c residue fits — `CONFIRMED`
*KB:* as (a).
*Kind:* characterization · boundary-map
*Relation to the documents:* silent (as (a)).
*Relation to earlier entries:* **extends EF-225**, whose *not tested* "taps 8-31 with a model verdict" is closed for taps 8..22 (the taps listed), and **gives a verdict to its raw-only cells** at taps 10, 14, 19, 22 (Visit-2 lags at these taps are reproduced exactly, §6). Taps 23..31 stay untested.
*Applicability:* common, above.
*Coverage:*
- SWEEP: filt0, 2 flip-flops, taps 8, 9, 11, 12, 13, 15, 16, 17, 18, 20, 21, 10 cells each (110).
- LONG filt0: 2, 3, 5, 8 flip-flops at taps 10, 14, 19, 22, 10 cells each (160).
- Per tap: 8 phases at j·P/8, then the wrap pair; one pulse (a rise and a fall), K·samples quantisation.
- Largest \|lag − model\|: 1, 2, 6, 8, 24, 56, 120, 248, 504, 1,016, 2,040, 4,088, 8,184, 16,376, 32,760 at taps 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22 (each inside its K).
- Alternatives refuted per tap by the same cells: c' ≠ 4 mod P (all residues scanned at every tap, `discrim.py`); c ± 1 (wrap cell off by about P at taps 10 and 22); c ± 128 (off at taps 10 and 22); a model without the half-period term at one constant across taps.
- **not tested:**
  - taps 23..31;
  - lengths 3, 5, 8 at the SWEEP taps (8, 9, 11..13, 15..18, 20, 21); filt1..3 at the SWEEP taps;
  - rise-only and fall-only separation beyond one pulse (both edges fit; the two directions are not separately tabulated here beyond the raw rows);
  - the absolute phase of the shift instant; a GETCT that is not the next instruction; hub-executed or Spin2 code; the B input; smart-pin mode on the pin; other clock frequencies; other boards.

*Controls:* as (a); GPH one value δ = 6 in 1,568 of 1,568 runs; FALL FRAME = δ; CFIX passed (the WRAP PLAN x = 10 = c + δ).
*Support:* single-run; re-derived by first reader; second reader pending. Reproduces 18 of 18 Visit-2 raw lags at taps 10, 14, 19, 22 exactly (§6; `v2cmp.py`).
*Verdicts:* execution completed · observation SWEEP T FITS THE MODEL (11 of 11 taps, 10 of 10 cells each), LONG filt0 FITS THE MODEL (4 of 4 taps, 40 of 40 cells each) · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* as (a); log L870-L1459, L1600-L1759 (rows), L1834-L1855, L1857, L1871, L1885, L1899 (readings).
*Result:* `LONG tap 22 filt0 2/3/5/8 flip-flops (K = 32768 clocks per sample; … model c = 4): reading: cells 40, fit 40, off 0, no reading 0, largest |lag - model| 32760 clocks: FITS THE MODEL (every edge within one sample, the wrap pair included)`; `SWEEP tap 8 … cells 10, fit 10, off 0, no reading 0, largest |lag - model| 1 clocks: FITS THE MODEL`; raw `RAW #1464 … T22 ph2097142 i8 … lag 29360128`, `RAW #1465 … ph2097143 i9 … lag 33554432`.

### EF-NNN(c) · filt1, filt2 and filt3 delay a streamer-captured lane exactly as filt0 does at every tap tested: at taps 1, 2, 4, 5, 6, 7 (2 and 8 flip-flops; every phase at taps 1 and 2, eight phases at 4..7), cell for cell and edge for edge; and at taps 10, 14, 19, 22 (2, 3, 5 and 8 flip-flops; ten phases each, the wrap pair included), where each filter fits the EF-NNN(b) model and its lag equals filt0's in all 480 cells — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (lines 211-214 `%FFF`, 221-224 HUBSET, 234-236 `filter_delay`); `architecture/streamer/pin-capture.yaml` (lines 183-188)
*Kind:* characterization
*Relation to the documents:* silent on the delay (no figure; VO-J-086 search; served "Not documented: the lag for filt1, filt2 and filt3"). Agrees with SD:2784-2787 (the HUBSET words) and SD:3757-3765 (`%FFF` = `%1rr`), as EF-226.
*Relation to earlier entries:* **extends EF-226** (tap 0 and tap 3). EF-226's *not tested* "filt1..3 at every tap other than 0 and 3" is closed for taps 1, 2, 4..7 (L0, L3 only) and 10, 14, 19, 22 (all four lengths). EF-227's Table 30 settings filt2 L2 T19 and filt3 L3 T22 are measured here by explicit HUBSET, not as start-up state.
*Applicability:* common, above.
*Coverage:*
- FT: filt1..3 × taps 1, 2, 4, 5, 6, 7 × L0, L3; every phase at taps 1 (2) and 2 (4), eight phases j·P/8 at taps 4..7; 228 cells, each compared with the filt0 LAD cell of the same length and phase.
- LONG: filt1..3 × L0..L3 × taps 10, 14, 19, 22 × 10 phases (480 cells), each against the model and against filt0's cell.
- SEL: filt r at 2 flip-flops tap 0, the others at 8, FX `%FFF` = `%1rr`: lag 3 in 2 of 2 runs per filter.
- **not tested:**
  - filt1..3 at the SWEEP taps (8, 9, 11..13, 15..18, 20, 21) and taps 23..31;
  - lengths 3 and 5 at taps 1..7 in FT; at taps 5..7 FT has eight of 32 / 64 / 128 phases;
  - the filters' state at program start (the as-found test was not in this build);
  - the B input; all four filters active on different pins at once (only P34 selected a filter).

*Controls:* SEL (the other three filters at 8 flip-flops would give 9; every run read 3); GPH, CFIX, CAR, CW as (a).
*Support:* single-run; re-derived by first reader; second reader pending.
*Verdicts:* execution completed · observation FT SAME AS FILT0 (18 of 18 lines, 228 of 228 cells), LONG filt1..3 FITS THE MODEL (12 of 12, 40 of 40 cells each) and SAME AS FILT0 WITHIN ONE SAMPLE (12 of 12, 40 of 40; exactly equal in 480 of 480 by my tally) · conformance satisfies SD:3757-3765 and SD:2784-2787.
*Status:* accepted (proposed)
*How proven:* as (a); log L641-L868 (FT rows), L980-L1459, L1600-L1759 (LONG rows), L1767-L1770, L1815-L1832, L1859-L1912.
*Result:* `FT filt3 tap 7, 2 and 8 flip-flops x 8 phases: cells 16, equal to filt0 16, differ 0, no reading 0: SAME AS FILT0 AT TAP 7 (every cell, edge for edge)`; `LONG tap 22 filt3 vs filt0 (same length and phase, within one sample = 32768 clocks): reading: cells 40, within one sample 40, differ 0, no reading 0: SAME AS FILT0 WITHIN ONE SAMPLE`; raw `RAW #835 FT f3 L3 T7 ph112 … lag 968`, `RAW #1580 LONG f3 L3 T22 ph2097152 … lag 33521664`.

### EF-NNN(d) · Timing frames of the rig's construction P, which the model's ψ and the lag definition rest on: the GETCT executed as the next instruction after `DRVH #pin` returns the DRVH's CT target + 6 and the GETCT after `DRVL #pin` returns its target + 6 (same frame for rise and fall) in 1,568 of 1,568 runs, at every tap and every phase tested; the streamer's first sample follows `XINIT` by tr − tx − xlead = −6 clocks in every run; and a pin read through relative-A routing (REF, A = pin − 1) is sampled on the same sample as the pin's own IN in all 3,272 edges of the one-sample-per-clock runs, so relative routing adds no clock — `CONFIRMED`
*KB:* `architecture/streamer/pin-capture.yaml` (the capture sample frame); `architecture/smart_pins.yaml` (`input_routing`, relative A); no served line states these.
*Kind:* characterization
*Relation to the documents:* silent. The agent-facing claim that `drvl #pin` / `getct x` is in the rise's frame is measured, not assumed.
*Applicability:* common, above; the DRVH/DRVL and the GETCT executed from cog RAM, the GETCT as the very next instruction, after a WAITCT1 target.
*Coverage:*
- δ and gf − tf: 1,568 construction-P runs (every NIB, CTLP, SEL, LAD, FT, SWEEP, LONG run), taps 0..22.
- XINIT frame: the same 1,568 runs.
- SRC vs REF: 3,272 edges (K = 1 runs: NIB, CTLP, SEL, LAD, FT), no unfiltered-vs-filtered comparison involved.
- **not tested:** hub-executed code; Spin2 `pinhigh()` / `getct()`; a GETCT that is not the next instruction; other clock frequencies; other boards. These are rig frames: the numbers 6 and −6 depend on the rig's WAITCT1 and XINIT sequence, not on the filter. EF-NNN(d) is the frame on which (a) and (b) state c = 4; only c + δ = 10 is independent of where the GETCT is read, within the rig.

*Controls:* NIB (each extra XINIT clock moves every edge one sample), CAR and CW as above.
*Support:* single-run; re-derived by first reader; second reader pending.
*Verdicts:* execution completed · observation GPH PASSED δ = 6, FALL FRAME SAME FRAME AS THE RISE, XINIT FRAME ONE VALUE −6, SRC VS REF SAME SAMPLE ON EVERY EDGE · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* as (a); log rows, L1777, L1780-L1782.
*Result:* `GPH: … over 1568 construction-P runs with CAR: PASSED, one value 6 clocks`; `FALL FRAME … SAME FRAME AS THE RISE (6 clocks in every run)`; `XINIT FRAME … ONE VALUE -6 CLOCKS IN EVERY RUN`; `SRC VS REF … over 3272 edges, direction differs on 0: SAME SAMPLE ON EVERY EDGE`.

No EF is drafted for:
- CTLT / CTLP alone, which reproduce EF-095 (§6);
- the construction-T tap-3 value 35 (a control; §6, §7);
- the BAND readings alone (carried in (a));
- the interim report (not the record).

## 5. Finding candidates against served YAML (candidates only)

1. **`deliverables/ai/P2/architecture/smart_pins.yaml:235`** (`filter_delay.fact`): "… filt0 with 5 flipflops at tap 3 (every 8th clock) lags by 37 clocks. Not documented: the lag for filt1, filt2 and filt3, for any other tap, and as a general rule."
   - (i) The 37 is still the wrong-shaped claim noted at Visit 2: at tap 3 with 5 flip-flops the lag is 34..41 by phase (this load: ψ 5 → 37, ψ 7 → 35, ψ 3 → 39).
   - (ii) Fill from (a)-(c): at taps 1..22 N flip-flops delay (N − 1)·2^T + 2 to N·2^T + 1 clocks, set by the edge's phase, with the formula; filt1..3 equal filt0 at every tap tested.
   - (iii) Keep "Not documented" for taps 23..31, non-clock-aligned edges, the B input, and any pulse-rejection width.
   - Line 236 `source` names EF-095 only.
2. **`deliverables/ai/P2/architecture/streamer/pin-capture.yaml:183-187`**: the same "37 clocks" defect and fill. The served formula must state ψ's definition (a GETCT right after the DRVH/DRVL, from cog RAM) or give only the band for an edge the cog did not time.
3. **Context for wording.** The band (N − 1)·2^T + 2 .. N·2^T + 1 is the delay of a lane in a streamer capture, not the filter's low-pass time N·2^T (Table 30). The two are different quantities; pulse rejection was not tested.

## 6. Agreement with prior EF entries

| Entry | This run | Agreement |
|---|---|---|
| EF-095 (filt0 tap 0: 3 / 4 / 6 / 9 clocks; unfiltered 0; tap 3 / 5 FF leg 37) | Reproduced at tap 0 by construction T (15 of 15, L33-47), CTLP (10 of 10), SEL filt0. Construction T tap-3 5 FF read 35 on all 10 edges of 3 runs (L48-50); 37 is in S = {34..41}. | **agrees.** Three loads, three construction-T tap-3 values (37, 41, 35), all in S; the phase of construction T is not measured (§7). |
| EF-225 (filt0 taps 1..7: (N−1)·2^T + 2 + D, e_T = 1, 0, 2, 14, 6, 22, 54, no single e; taps 8..22 no verdict) | Same e_T from 568 cells (LAD, every phase at taps 5..7 at L0 and L3). Taps 10, 14, 19, 22 now judged. Raw values equal Visit 2's: all 18 lags listed in the Visit-2 analysis §2.4 (tap 10 L0 and L3, tap 14 L0 and L3, tap 19 L2 filt2, tap 22 L3 filt3, three phases each) are reproduced exactly (`v2cmp.py`; e.g. tap 10 L0 φ256 lag 1,272, #948 L982; tap 19 L2 φ262,144 filt2 2,617,344, #1370 L1404; tap 22 L3 φ2,097,152 filt3 33,521,664, #1580 L1754). | **agrees and extends** (a), (b). Not a supersession of its observation. |
| EF-226 (filt1..3 = filt0 at tap 0 and tap 3; `%FFF` = `%1rr`; the HUBSET words) | SEL passes; FT at taps 1, 2, 4..7; LONG at 10, 14, 19, 22. | **agrees and extends** (c). |
| EF-227 (as-found filters = Table 30 settings after a RAM load) | Not re-tested: the AF arm was dropped. Table 30's filt2 L2 T19 and filt3 L3 T22 measured here with explicit HUBSET equal their filt0 cells. | not applicable to the start-state claim; no conflict. |
| EF-228 (32-pin wrap groups) | Not in this build (the N4 arm was dropped). | not applicable. |

Supersession: **none proposed.** EF-225 and EF-226 stay frozen. Their *not tested* lists shrink as shown in (a)-(c); whether their Status lines name the new entries is the arbiter's call.

## 7. Not checked, deviations, unexplained

- **No project gate run.** One rebuild with `pnut-ts -d` into my scratch `build/` dir; not over `tests/*.bin`. I did not build with `-l`, so the OPCODES rows (`S:280-302`) and CLKMODE were not re-read from a listing; the run-time checks (CFG words, `tr&(P-1)` = φ, `tr − tx − xlead`, NIB, CAR on every run) cover the timed block's behaviour.
- **Independence disclosure.** Before deriving I read the source header, the CON block, `run_n1` / `plan_wrap` / `leg`, `car`, `cw_ok`, the `lad_*` / `*_tap` / `phv_*` helpers and `pred_c` (for the gate and plan definitions), and `pn-design.md` §V4. I did not read the `v_*` judging functions or `fit_ladder` before writing my scripts. Before the derivation was final I had also seen, by line number when sampling rows: the WRAP PLAN line (L869, x = 10, a planning value printed before the gates), the two RUNS lines (L1461, L1761: 1,586 runs, 0 HUNG), the first and last lines of both reports' headers, and one INTERIM BAND line (L1500, tap 4, 3 flip-flops: FILLS THE BAND). My script does not use any of them; it recomputes x and the counts. I opened the readings (L1460-L1599 via `words.py`, L1760-L1915 by reading) only after `derive.py` was final.
- **Not checked:**
  - that the downloaded image equals the container beyond size, mtime and my rebuild's hash; the log carries no hash;
  - that a reset precedes a RAM load, and the operator's run conditions (taken from the dispatch);
  - the other Visit-4 logs; the second Visit-4 P-N log does not exist;
  - the direction-by-direction tabulation of lag at K > 1 beyond the fit (each cell fits on both edges; every cell's two edges are equal).
- **Unexplained (recorded, not chased):**
  1. **The mechanism of the P/2 term.** The sawtooth's wrap sits at ψ ≡ P/2 − c (mod P) at every tap 1..22, c fixed. In the target frame the shift instants fall where CT mod 2^T = 2^(T−1) − 10 + (a per-cell phase constant), the same distance from the half-period at every tap. That is consistent with a shift on the 0→1 transition of CT bit T−1 plus a fixed 10-clock path, as Visit 2's analysis suggested. It is an interpretation, not a measured fact: this run did not read a CT bit directly, so which bit and which edge shifts is not established. The absolute CT phase is not separated from the OUT → pin → IN path (c includes both).
  2. **Construction T's tap-3 value changes between loads** (EF-095 37, Visit-2 41, this load 35). All three are in S; the phase of construction T is not controlled and not measured, so which ψ each corresponds to is not known. Nothing depends on it; no claim is made.
  3. **Tap-22 run time** about 7% over the estimate (101.9 s against 94.6 s) and the short-run groups 10 to 60% over; the estimates were not silicon timing, and no reading, gate or hang limit was reached (largest gap 0.905 s against a 2,102 ms limit at tap 22).
- **Planning items for the arbiter:**
  - EF numbers and ledger placement for (a)-(d), and whether (d) is one entry or folded into (a);
  - whether EF-225 and EF-226 Status lines name the new entries;
  - the YAML fill in §5 and the 37-clock correction;
  - a direct CT-bit test for the mechanism (item 1) and taps 23..31 if wanted, which the run sheet does not schedule.
- **Process:** every Bash call was a single read-only command or a scratch-dir action (`mkdir -p`, `cp`, `pnut-ts`, `sha256sum`, `stat`, `cmp`, `grep`, `git show`, `git diff`, `git log`, `python3 -I`). Written: this file and the scratch scripts. No ledger, index, register, RESULTS.md, YAML, test source, binary or log was touched. Nothing committed.
