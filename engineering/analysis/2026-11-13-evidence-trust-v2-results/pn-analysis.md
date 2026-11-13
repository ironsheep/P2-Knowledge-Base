# P-N streamer filter lag and wrap-around group order, Visit 2: first-reader analysis (2026-11-13)

First reader. Method: AUTHORITATIVE-SOURCES §1.5.3. I checked the gates first. I derived every cell from the RAW rows (N1 L35-L496, N4 L579-L599), using the pre-registered readings in the source header (`S:134-257`) and the design (`pn-design.md` §4-§5). I opened the program's gate and reading lines (L497-L577, L600-L624) only after that, to compare.

Log (git-ignored; cited `L<n>`): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/logs/debug_261113-102946.log` (628 lines, 2026-11-13 10:29:46-10:30:01 local; Visit-2 load 4 of 5, per the operator).
Program (cited `S<n>`): `.../campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pn-filter-lag-wrap-order.spin2`, commit `2f464885` (the only commit that touches it; the working-tree file is unmodified).
Design and reviews: `engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pn-design.md`, `pn-review-1.md`, `pn-review-2.md`; need screen `need-screen.md` (N1, N4 KEEP).
Question: VO-J-086 (`VERIFICATION-OPPORTUNITIES.md:131`). Ledger entries compared: EF-095 (`P2-EMPIRICAL-FINDINGS.md:1730-1750`), EF-064 (`:911-930`), EF-105 (`:1924-1932`).
Arbiter rulings applied: only P32-P35 (N1) and P0-P7, P32-P47 (N4) are driven. Lanes on P8-P31 and P48-P63 are asked only whether they carry a rig code. Nothing here states or interprets a level on those pins. `-` and `u` in the lane maps are by design.

## 0. Binary, board and counts

| Item | Value |
|---|---|
| Binary the log downloaded | `test-evidence-trust-pn-filter-lag-wrap-order.bin`, **28,802 bytes**, modified 2026-11-13T06:51:55Z (L14); checksum SUCCESS (L16). The log carries the size only, not the hash. |
| Container file | `tests/test-evidence-trust-pn-filter-lag-wrap-order.bin`, 28,802 bytes, mtime 2026-11-12 23:51:55 -0700 (= the L14 time), SHA-256 `49af4e0f770ee88c5447de2d45410e9023f1229b6572a7503d9301068163c269` |
| Rebuild here | `pnut-ts -d` v1.55.12 (build date 11/12/2026) on a copy in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pn1/`: 28,802 bytes, SHA-256 `49af4e0f…c269`. This equals the container file and the design's expected build (`pn-design.md:4`). |
| Size match | log = container = rebuild = run sheet row 4 (`RUN-SHEET-VISIT-2.md:28`) = 28,802 |
| Run conditions | From the operator: Rev C P2 Edge, bare, nothing attached, no jumpers, 20 MHz crystal, 200 MHz; built `pnut-ts -d` v1.55.12; loaded to RAM; no power-cycle. The log's header line names the program, v1.55.12 `-d` and 200 MHz (L20). |
| Gates printed | `=== GATES: CFG 1 CERT 1 CTLT 1 CTLT3 1 NIB 1 CTLP 1 SEL 1111 N4CTL 1` (L624). CFG: the WORDS line L31 equals every `_X` constant (`S:320-347`); no RIG FAIL CFG line. CERT passed (L32). |
| Run counts | L33: 462 N1 runs, 0 HUNG; N4 10 runs, 0 HUNG; plan errors 0. Parsed: 462 RAW lines L35-L496, indices #0..#461 contiguous. By group: AF 19, CTLT 18, NIB 4, CTLP 10, SEL 8, ID 24, LAD 252, T3 96, LONG 12, DEF 19. The order of (group, filter, length, tap, phase, xs, rep) equals the plan rebuilt from `run_n1` / `af_cells` / `nph` / `phv` (`S:453-519`, `S:1062-1089`) cell for cell. |
| Per-run integrity | All 462 runs: done 1, bytes written = planned (recomputed from `leg`'s count formula, `S:559-561`), late 0, pad 1, null 0. CAR ok in 462 of 462 (my recomputation equals the printed `CAR ok` in every row). Every printed lag list equals (FX − REF sample) × K recomputed from the edges. The SRC own-IN edges equal the REF edges in every construction-P row. |
| Timed-path determinism | `tr − tx` = 64·K + xs − 6 in every construction-P row: 58 (K 1, 417 rows), 59/60/61 (NIB xs 1/2/3), 506 (K 8), 8,186 (K 128), 262,138 (K 4,096), 2,097,146 (K 32,768). The XINIT-to-rise interval is the same for every tap. |
| N4 | 10 patterns, done 1 each; every 32-pin capture has change mask 0, 16 longs written, flags 0; no 1-pin offset printed `u`; `N4 captures: pad changed 0, late 0` (L599). Printed `vec` = the pattern recomputed from `pat_vec` (`S:1091-1107`) for all 10. |
| Timing | Measurement (CERT + 472 runs) 10:29:47.065 → 10:29:58.311 = about 11.2 s, against the design's about 15 s (estimate). `=== END ===` L625, `<END_SESSION>` L626. |
| Non-result tokens | No `RIG FAIL`, `HUNG` (except the count line L33), `NO READING`, `WITHHELD`, `OTHER`, `DIFFERS`, `NOT SEPARABLE`, `UNSTABLE` or `CAR FAIL` outside the legend lines L23-L28. Non-results: `NO PREDICTION` ×7 (L557, 559, 561, 563, 569, 571, 573), `NOT TESTED` ×1 (L555), `NOT COMPARED` ×2 (L620, L622). The reading behind them is `INCONSISTENT ACROSS TAPS` (L547). |

Scripts (mine, scratch dir above, run with `python3 -I <script> <log>`):
- `derive.py`: parser and independent re-derivation of CAR, every gate, the ladder, ID, T3, the PREMISE/LONG/DEF gating, AF, and N4 decode/match/readings, from the RAW lines only.
- `posthoc.py`: the post-hoc fit in §3.4. It is not pre-registered.

## 1. Summary

| Question | Cell | Printed (line) | Re-derived | Status |
|---|---|---|---|---|
| Gates | CTLT, NIB, CTLP | REPRODUCED, PASSED, REPRODUCED (L498-500) | same | passed |
| | SEL filt0..3 | SELECTS FILT0..3, 2 of 2 runs lag 3 each (L501-504) | same | passed |
| | CTLT3 | S_rise = S_fall = {34..41}; construction T runs #34-36 rise 41 / fall 41; REPRODUCED (L505-510) | same | passed |
| | N4CTL | PASSED (L614) | same | passed |
| N1 filt0 ladder | LAD taps 1..7 | MODEL HOLDS, e = 1 mod 2, 0 mod 4, 2 mod 8, 14 mod 16, 6 mod 32, 22 mod 64, 54 mod 128 (L516, 521, 526, 531, 536, 541, 546) | same, 0 out-of-band edges, 0 mixed-e edges, 0 CAR fails | **accepted** |
| | MODEL taps 1..7 | INCONSISTENT ACROSS TAPS (L547) | same: all six adjacent pairs disagree | **accepted** (a pre-registered reading) |
| | BAND (printed, not judged) | taps 1-4: lag range = model band exactly; taps 5-7: inside it (L512-545) | same | observation |
| N1 filt1..3 | ID filt1, 2, 3 | IDENTICAL TO FILT0 AT TAP 0, 8 of 8 cells each (L549-551) | same | **accepted** |
| | T3 filt1, 2, 3 | SAME AS FILT0 AT TAP 3, 32 of 32 cells each (L552-554) | same | **accepted** |
| Taps > 7 | PREMISE | NOT TESTED (L555) | same | non-result (§3.2) |
| | LONG tap 10 / 14 × 2, 8 FF | NO PREDICTION (L557-563) | same | non-result (§3.2) |
| | DEF filt0 | AGREES WITH THE MODEL (L564-567) | same | reproduces tap 0 |
| | DEF filt1, 2, 3 | NO PREDICTION (L569-573) | same | non-result (§3.2) |
| As found | AF filt0..3 | AS FOUND = TABLE 30 DEFAULT, 2 / 11 / 3 / 3 cells equal (L574-577) | same; equal exactly, including K > 1 | **accepted** |
| N4 32-pin | %101, %110, %111 | WRAP (L617, 619, 621) | same: WRAP 0 of 16/8/8 driven lanes off, LOW refuted | **accepted** |
| N4 1-pin | %101 | WRAP; OFFSET k = 32-PIN LANE k at 8 offsets (L618) | same | **accepted** |
| | %110, %111 | LOW EXCLUDED - NO DRIVEN PIN AT ANY OFFSET; NOT COMPARED (L620, L622) | same | accepted as exclusion only |

The program's lines and my derivation agree everywhere: 0 differences across gates, 7 LAD lines, MODEL, 3 ID, 3 T3, PREMISE, 4 LONG, 4 DEF, 4 AF, 13 map lines and 6 N4 readings. No reading fell outside the pre-registered set.

## 2. Per-item hand-trace

Phase φ = the low T bits of the rise target `tr` (the CT value of the WAITCT1 before DRVH, `S:799-815`). CAR reads it back per row (`tr&(P-1)`). For tap T and length N: P = 2^T, H = max((N+2)·P, 64), lag = (FX − REF sample) × K, and D = lag − (N−1)·P − 2. When 0 ≤ D < P, the implied e = (D + φ) mod P (`S:102-109`, `S:1679-1687`).

### 2.1 Gates

- **CAR, row #112 (L147)**, LAD f0 L0 T3 φ5. N 2, P 8, H 64, np 2, count 64 + 3·64 + 24 + 128 = 408 samples → 204 bytes. Printed 204/204.
  - REF 143, 270, 399, 526 = samples 71↑, 135↓, 199↑, 263↓: intervals 64 = H/K, rise first, alternating.
  - FX 173, 300, 429, 556 = 86↑, 150↓, 214↑, 278↓: same count and directions.
  - SRC = REF; tr&7 = 5 = φ; late 0, pad 1, null 0 → CAR ok.
  - Lag 15 on every edge; D = 15 − 8 − 2 = 5; e = (5 + 5) & 7 = 2.
- **CTLT** (L54-L68, `S:1471-1497`): 15 tap-0 runs.
  - Unfiltered: REF = FX edge for edge (61 … 1212), lag 0.
  - filt0 L0..L3: FX 67 / 69 / 73 / 79 against REF 61, so lags 3 / 4 / 6 / 9 on all 10 edges of each of 3 runs.
  - Count = 15 → REPRODUCED.
- **NIB** (L72-L75): REF/FX samples 71, 135, 199, 263 at xs 0; 72 … 264 at xs 1; 73 … 265 at xs 2; 74 … 266 at xs 3. Every edge moves exactly xs samples, lag 0 → PASSED.
- **CTLP** (L76-L85): unfiltered 0, 0; filt0 L0..L3 3, 3 / 4, 4 / 6, 6 / 9, 9 → REPRODUCED.
- **SEL** (L86-L93): every run has all lags 3, so 2 of 2 per filter, n9 = 0 → SELECTS FILT r for r = 0..3. In each run filter r is set to 2 flip-flops at tap 0 and the other three to 8, with FX `%FFF = %1rr`. So `%1rr` reads filter r, and the `$4000_0080/_0100/_0180 + L<<5 + T` words reach filt1..3.
- **CTLT3** (`S:1775-1857`):
  - The 32 edges of the 8 LAD T3 L2 cells give S_rise = S_fall = {34..41}.
  - Construction-T runs #34-36 (L69-L71): lag 41 on all 10 edges, rise and fall, so one value per direction, 41 ∈ both sets.
  - 37 ∈ S; three runs; timed_ok → REPRODUCED.
- **N4CTL**: see §2.6.

### 2.2 filt0 tap ladder (taps 1..7, all lengths)

| Tap | Cells (phases × 4 lengths) | Hand-traced rows | e (all edges) | Lag range per length = band? |
|---|---|---|---|---|
| 1 | 8 (φ 0, 1) | #83 L0 φ0 lag 5 (D 1, e 1); #84 φ1 lag 4 (D 0, e 1) | 1 (32 of 32 edges) | 4..5, 6..7, 10..11, 16..17 = band |
| 2 | 16 (φ 0..3) | #91 φ0 lag 6 (D 0, e 0); #92 φ1 lag 9 (D 3, e 0); #93 φ2 8; #94 φ3 7 | 0 (64 of 64) | 6..9, 10..13, 18..21, 30..33 = band |
| 3 | 32 (φ 0..7) | #107 φ0 12 (D 2, e 2); #110 φ3 17 (D 7, e 10&7 = 2); #112 φ5 15 | 2 (128 of 128) | 10..17, 18..25, 34..41, 58..65 = band |
| 4 | 64 (φ 0..15) | #139 L0 φ0 lag 32 (D 14, e 14); #154 φ15 lag 33 (D 15, e 30&15 = 14) | 14 (256 of 256) | 18..33, 34..49, 66..81, 114..129 = band |
| 5 | 44 (11 φ) | AF/DEF filt1 cells too (§2.5) | 6 (176 of 176) | 37..64 in 34..65, … |
| 6 | 44 | (script) | 22 (176 of 176) | 72..120 in 66..129, … |
| 7 | 44 (φ 0 1 2 3 32 64 96 124..127) | #324 L3 φ0 lag 952 (D 54, e 54); #329 φ64 1016 (D 118, e 182&127 = 54); #334 φ127 953 (D 55, e 54) | 54 (176 of 176) | 152..248 in 130..257, … |

- In every LAD cell all edges of the cell are equal.
- Rise and fall imply the same e at every tap (`derive.py` rise/fall split), so the design's risk 7 (rise ≠ fall) did not occur.
- The implied e is the same at all four lengths at every tap. The length enters only as (N−1)·2^T.

**MODEL** (`S:1737-1770`). Pairs (e_t, e_{t+1} mod 2^t) are:

| Pair | e_t | e_{t+1} mod 2^t |
|---|---|---|
| (1, 2) | 1 | 0 |
| (2, 3) | 0 | 2 |
| (3, 4) | 2 | 6 |
| (4, 5) | 14 | 6 |
| (5, 6) | 6 | 22 |
| (6, 7) | 22 | 54 |

Every pair disagrees, so `ok` = FALSE. No tap is in fail or no-reading status → INCONSISTENT ACROSS TAPS, and `modelOk` stays FALSE. eAll = 54 and eStar = 54 are printed in DEF filt0's cell lines (L565-566); they are not used anywhere that matters (tap 0).

### 2.3 filt1..filt3 at tap 0 (ID) and tap 3 (T3)

- **ID** (L94-L117): every cell has lag N + 1 on all 4 edges, e.g. #81/#82 f3 L3 lag 9 9 9 9 (L116-117). 8 of 8 per filter → IDENTICAL.
- **T3**: each of the 32 cells per filter equals the filt0 LAD cell at the same length and φ, edge for edge. Example: #388 T3 f2 L2 φ5 lag 39 (L423) against filt0 L2 φ5, D 5 (34 + ((2 − 5) mod 8) = 39). 32 of 32 per filter, 0 different, 0 no reading → SAME.

### 2.4 Taps 10, 14, 19, 22 (LONG, DEF filt2/3, AF filt2/3): raw only

No verdict was reached (§3.2). Raw lags, each cell constant over its edges:
- **LONG tap 10** (K 8):
  - L0 φ256/512/768 → 1272 / 2040 / 1784
  - L3 → 7416 / 8184 / 7928
- **LONG tap 14** (K 128):
  - L0 φ4096/8192/12288 → 20352 / 32640 / 28544
  - L3 → 118656 / 130944 / 126848
- **Tap 19** L2 (K 4096), AF = DEF: φ131072/262144/393216 → 2224128 / 2617344 / 2486272.
- **Tap 22** L3 (K 32768), AF = DEF: φ1048576/2097152/3145728 → 30375936 / 33521664 / 32473088.

Each lies inside its band [(N−1)·2^T + 2, N·2^T + 1]. That is not a judged reading. Hand-traced:
- #431 (L466): REF samples 65, 577 (interval 512 = H/K = 4096/8); FX 224 → (224 − 65)·8 = 1272.
- #460 (L495): REF 65, 1345 (interval 1280 = 41,943,040/32,768); FX 1088 → 1023·32768 = 33,521,664.

### 2.5 As found (AF) against explicit Table 30 (DEF)

AF ran first, before any `%0100` HUBSET of this program (`S:465`). Each AF cell equals its DEF cell (same filter, length, tap, φ, rep) on every edge, exactly:

| Filter | Setting | Cells | Values (φ → lag) |
|---|---|---|---|
| filt0 | L0 T0 | 2 | lag 3 (#0, #1 vs #443, #444) |
| filt1 | L1 T5 | 11 | φ0 72, φ1 71, φ2 70, φ3 69, φ8 96, φ16 88, φ24 80, φ28 76, φ29 75, φ30 74, φ31 73. Hand: #6 (L41) and #449 (L484) both 96. |
| filt2 | L2 T19 | 3 | difference 0 against a tolerance of 2K − 1 = 8191 |
| filt3 | L3 T22 | 3 | difference 0 against a tolerance of 65,535 |

→ AS FOUND = TABLE 30 DEFAULT for all four. The filt1 values show e = 6 mod 32, the ladder's tap-5 e, so filt1 at its default follows filt0's tap-5 behaviour too.

Discrimination: a different tap changes the period; a different length moves the lag by at least 2^T, which is ≥ K and ≥ 32 here. So equal lags at 11 / 3 / 3 phases separate the Table 30 setting from its neighbours.

### 2.6 N4

Decode (`S:2377-2444`): pin i carries code i + 1; patterns 0..4 carry its bits, 5..9 the complements. Hand trace: P40 is index 16, code 17 = %10001.
- In `%101`, 32-pin lane 0, the first-sample words give bits `$553F_FF55`, `$663F_FF66`, `$783F_FF78`, `$803F_FF80`, `$003F_FFFF` for patterns 0..4, so bit 0 = 1, 0, 0, 0, 1 → 17.
- Patterns 5..9 give `$AA…AA`, `$99…99`, `$87…87`, `$7F…7F`, `$FF…00`, so bit 0 = 0, 1, 1, 1, 0 → 14 = 17 ^ 31 → P40.

Lane maps (my derivation = L601-L613):

| Capture | Lanes carrying rig codes | Other lanes |
|---|---|---|
| 32P %000 | 0..7 = P0..P7 | `-` |
| 32P %001 | 24..31 = P32..P39 | `-` |
| 32P %010 | 16..31 = P32..P47 | `-` |
| 32P %011 | 8..23 = P32..P47 | `-` |
| 32P %100 | 0..15 = P32..P47 | `-` |
| 32P **%101** | **0..7 = P40..P47, 24..31 = P0..P7** | `-` |
| 32P **%110** | **16..23 = P0..P7** | `-` |
| 32P **%111** | **8..15 = P0..P7** | `-` |
| 1P %000 / %100 / **%101** | offset k = P(k) / P(32+k) / **P(40+k)** | none |
| 1P **%110**, **%111** | none | all 8 offsets `-` |

- **N4CTL**: 32-pin %000..%100 match base + n at every driven-pin lane, with no rig code elsewhere; 1-pin %000 / %100 match P(k) / P(32+k); no pad change; no hung pattern → PASSED.
- **Readings** (`match`, `n4_reading`, `S:2464-2717`):

| Capture | WRAP: off-lanes / driven-pin lanes | LOW | Reading |
|---|---|---|---|
| 32-pin %101 | 0 of 16 | 1 (lane 0 expected P0, saw P40) | WRAP |
| 32-pin %110 | 0 of 8 | 1 | WRAP |
| 32-pin %111 | 0 of 8 | 1 | WRAP |
| 1-pin %101 | 0 of 8 | 1 | WRAP; 8 of 8 offsets equal 32-pin lane k |
| 1-pin %110 / %111 | 0 of 0 (all undriven) | 1 (P0..P7 absent) | LOW EXCLUDED; 0 offsets carry a driven pin → NOT COMPARED |

## 3. Non-result diagnoses

### 3.1 The reading that caused them: MODEL INCONSISTENT ACROSS TAPS (L547)

This is a pre-registered reading, not a rig failure. Every tap 1..7 holds its own model exactly: every edge is in band, every edge of a tap implies one e, and rise and fall agree. But the offset e is not one integer across taps (§2.2). The design's model (`S:102-109`, design §2) needs one e for all taps. The data reject that for every adjacent pair, while each tap on its own is coherent.

The reviewers' prediction (`pn-review-1.md` N6: a tap-dependent constant "pushes some phase out of band" at taps 1-4) did not apply. The departure is a shift of the phase, which inside the mod-2^T term shows up as a different e per tap with every cell in band. The rig still printed a pre-registered reading, so the review's conclusion "no departure prints MODEL HOLDS" stands.

### 3.2 PREMISE NOT TESTED (L555); LONG ×4 NO PREDICTION (L557-563); DEF filt1, 2, 3 NO PREDICTION (L569-573)

- **Cause:** `modelOk` FALSE (§3.1). `v_prem` prints NOT TESTED (`S:2207-2208`); `v_long` returns NO PREDICTION before it judges any cell (`S:2151-2153`); `v_def` does the same for taps > 0 (`S:2261-2263`).
- **Consequence:** every reading at taps > 7, and DEF filt1 at tap 5, has no verdict. filt1's tap-5 behaviour is still covered by AF = DEF (§2.5), which needs no model.
- **Not a rig defect.** The CAR, gate and raw data of all 30 affected cells are clean (§0).
- **Fix route (§1.5.3):** the raw lines are never re-labelled. A re-run must pre-register a model that admits a tap-dependent phase term (§3.4 gives the candidate that fits) and judge taps 10, 14, 19, 22 against it. That is a planning item for the arbiter, not done here.

### 3.3 NOT COMPARED ×2 (L620, L622), and LOW EXCLUDED

These are pre-registered by design (`S:248-257`, design §3). For 1-pin `%110` / `%111`, WRAP puts P48..P63 at offsets 0..7, and those pins are not driven on this bench. So neither capture has a rig code at offsets 0..7, and the comparison has nothing to compare. LOW EXCLUDED is a reading: it rules out offsets 0..7 = P0..P7. It does not confirm base + offset (P48+k / P56+k); the program says so on the line. No fix is possible on this bench (P48-P63 are off the free set).

### 3.4 Observation, post-hoc, not pre-registered: one formula fits every timed cell

Script `posthoc.py`. The formula is:

lag = (N−1)·2^T + ((2^(T−1) + c − φ) mod 2^T) + 2, with c = −10.

- **Taps 0..7:** of all c in −64..63, only c = −10 fits all 414 filtered construction-P cells exactly.
- **Constant e:** no constant e in −128..127 fits taps 0..7. That search covers every residue mod 128, so it is exhaustive.
- **Taps 10, 14, 19, 22:** c = −10 fits all 24 cells (12 LONG + 6 AF + 6 DEF) within one sample.
  - Exact at tap 10 (K 8).
  - At K = 128 / 4,096 / 32,768 every measured lag is exactly K − 8 below the formula. The formula's value is ≡ −8 mod K there, and the capture rounds the edge interval down to whole samples. That is arithmetic, not a second effect.
- **Equivalently:** the per-tap e values are 2^(T−1) − 10 mod 2^T (1, 0, 2, 14, 6, 22, 54), and 502, 8,182, 262,134, 2,097,142 at taps 10, 14, 19, 22. The measured coarse-tap e is within one sample of these.

**Unexplained (recorded, not chased).** Within this rig, the filter's shift instant at tap T falls every 2^T clocks at a CT phase that moves by 2^(T−1) from tap to tap.
- This is consistent with a shift on the 0→1 transition of CT bit T−1. It is not consistent with a shift at a tap-independent phase, which is what "every transition of CT bit T" would give (SD:2780, "Each time the selected tap transitions").
- That mechanism is my reading, not a measured fact.
- c = −10 also contains this rig's WAITCT1 → DRVH → pin → REF path, so the absolute phase is not established. Only the phase relation between taps is.
- It is not EF-able from this run (§1.5.3: an EF needs a pre-registered verdict). It is the natural pre-registered model for a re-run.

### 3.5 Values that look unusual but are pre-registered results

- Construction T read 41 at tap 3 / 5 flip-flops this run (L507-509), against EF-095's 37. Construction T's CT phase is not controlled (design §10), and both values are in S = 34..41. Under the §3.4 formula, 41 is φ ≡ 3 mod 8 and 37 is φ ≡ 7 mod 8.
- DEF filt0 cell lines print "model (e = 54)" (L565-566). At tap 0, e has no effect (P = 1).

## 4. Draft EF records

Placeholders EF-NNN(a)..(e). No id allocated.

**Common Applicability:**
- Rev C P2, one board, bare P2 Edge, nothing attached, no jumpers.
- 200 MHz (`_clkfreq`, 20 MHz crystal, CLKMODE `$010009FB` per design); VIO not relevant (digital input path).
- `pnut-ts` v1.55.12 `-d`; `.bin` 28,802 bytes, SHA-256 `49af4e0f770ee88c5447de2d45410e9023f1229b6572a7503d9301068163c269`.
  - Rebuilt here from commit `2f464885` = the container file.
  - The log carries size only.
- Loaded to RAM, no power-cycle (operator; the run sheet says none needed). Visit-2 load 4 of 5.
- Log `debug_261113-102946`, 2026-11-13 10:29.
- N1 pins: P32 SRC (plain pin), P33 REF (A = relative −1, unfiltered), P34 FX (A = relative −2, `%FFF` under test), P35 low; 4-pin capture `X_4P_4DAC1_WFBYTE` at base P32.
- N4 pins: P0-P7 and P32-P47 driven as plain pins; the 32-pin capture reads every pin as input only.

**Common Support:** single-run; re-derived by a second reader: **pending** (this is the first reader; my derivation from the raw agrees with every printed line).

### EF-NNN(a) · In streamer pin capture, filt0 at timing tap T = 1..7 with N = 2, 3, 5 or 8 flip-flops delays its lane by (N − 1)·2^T + 2 + D clocks against an unfiltered lane, where D in 0..2^T − 1 is set by the CT phase φ of the edge as D = (e_T − φ) mod 2^T with one e_T per tap (the same for all four lengths and for rising and falling edges); over the phase scan the delay covered the whole range (N − 1)·2^T + 2 .. N·2^T + 1 at taps 1-4 and stayed inside it at taps 5-7 — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (`input_routing.global_digital_filters.filter_delay`, lines 234-236); `architecture/streamer/pin-capture.yaml` (`capture_behaviour.filter_delay`, lines 183-188)
*Kind:* characterization
*Relation to the documents:* silent on a delay figure.
- SD:2780 says the flip-flops "shift pin state data at the timing tap rate" and that "Each time the selected tap transitions, the current pin state is shifted into the flipflops". SD:2792 gives "every single clock, every 2nd clock, every 4th clock, ..." for taps 0..31.
- The measured period of the phase dependence (2^T clocks) agrees with that rate.
- No delay or phase figure is in SD:2776-2847 or the hardware manual (VO-J-086 search record, `VERIFICATION-OPPORTUNITIES.md:131`).
- Served: "Not documented: the lag … for any other tap" (`smart_pins.yaml:235`).

*Applicability:* common, above.
*Coverage:*
- filt0, construction P (a CT-targeted DRVH/DRVL pulse pair on a plain pin, every edge at the same CT phase φ, 1 sample per clock), taps 1..7 × lengths 2/3/5/8.
- Phases: every φ at taps 1-4; φ = 0, 1, 2, 3, P/4, P/2, 3P/4, P−4..P−1 at taps 5-7.
- 252 cells, 4 edges each (2 rising, 2 falling), one capture per cell in a fresh worker cog. Every filter set by HUBSET in the run itself.
- **e_T in this rig:** 1, 0, 2, 14, 6, 22, 54 for T = 1..7. These are relative to the rig's WAITCT1 target, not an absolute CT phase.
- **not tested:**
  - taps 8-31 with a verdict (taps 10, 14, 19, 22 were captured but have no verdict: EF-NNN(b), analysis §3.2);
  - phases other than the 11 at taps 5-7;
  - filt1..filt3 at taps 1, 2, 4..7 (filt1 at tap 5 only through EF-NNN(d));
  - the B input; a pin running a smart-pin mode; capture modes other than 4-pin; pulses shorter than (N + 2)·2^T clocks (rejection width);
  - an absolute CT phase of the shift instant; other clock frequencies; other boards.

*Controls:*
- CTLT: construction T reproduced EF-095's tap-0 lags 0 / 3 / 4 / 6 / 9 in 15 of 15 runs.
- CTLP: construction P reproduced them in 10 of 10.
- NIB: one clock more of XINIT lead moves every edge exactly one sample (4 of 4).
- CAR in 462 of 462 runs: edge count, direction, interval H/K, the rise target's low T bits = φ, no over-run, NUL lane never high.
- CTLT3: construction-T tap-3 runs read 41 rise and fall, inside S = {34..41}, and EF-095's 37 ∈ S.
- SEL filt0 passed.

*Support:* single-run; re-derived by a second reader: pending.
*Verdicts:* execution completed · observation MODEL HOLDS at each of taps 1..7 (0 out-of-band edges, 0 edges implying another e, 0 CAR failures) · conformance not applicable (no documented figure).
*Status:* accepted (proposed)
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pn-filter-lag-wrap-order.spin2`; log `debug_261113-102946`, L118-L369 (LAD rows), L505-L546.
*Result:* `LAD tap 1: cells 8, out of band 0 edges, another e 0 edges, CAR failed 0 cells: MODEL HOLDS, e = 1 mod 2` … `LAD tap 4: cells 64 … MODEL HOLDS, e = 14 mod 16` … `LAD tap 7: cells 44 … MODEL HOLDS, e = 54 mod 128`; `BAND tap 4 8 flip-flops: lag 114..129 clocks over 16 phases (model band 114..129)`; raw `RAW #139 LAD f0 L0 T4 ph0 … lag 32 32 32 32`, `RAW #154 … ph15 … lag 33 33 33 33`, `RAW #324 LAD f0 L3 T7 ph0 … lag 952`, `RAW #329 … ph64 … lag 1016`.

### EF-NNN(b) · The CT-phase offset of an input filter's shift instants is not one constant across taps: e_T (EF-NNN(a)) for taps 1..7 disagrees with e_{T+1} mod 2^T for every adjacent pair, so no single offset describes filt0's delay at taps 1-7 — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (lines 234-236); feeds the re-run that would judge taps > 7 (analysis §3.2, §3.4)
*Kind:* characterization
*Relation to the documents:* silent. SD:2780 ("Each time the selected tap transitions") states no CT phase for the shift instant.
*Applicability:* common, above.
*Coverage:*
- As EF-NNN(a): pairs (1, 2) … (6, 7) give e_t = 1, 0, 2, 14, 6, 22 against e_{t+1} mod 2^t = 0, 2, 6, 6, 22, 54.
- **not tested:** the absolute phase; taps above 7 with a verdict.
- The formula that does fit every cell (analysis §3.4, offset 2^(T−1) − 10) is post-hoc and is **not** part of this entry.

*Controls:* as EF-NNN(a).
*Support:* single-run; re-derived by a second reader: pending.
*Verdicts:* execution completed · observation INCONSISTENT ACROSS TAPS · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* as EF-NNN(a); L547.
*Result:* `MODEL taps 1..7: INCONSISTENT ACROSS TAPS (the e values above disagree mod the smaller tap period)`.

### EF-NNN(c) · filt1, filt2 and filt3 delay a streamer-captured lane exactly as filt0 does at tap 0 (N + 1 clocks for 2, 3, 5 and 8 flip-flops) and at tap 3 (cell for cell over all four lengths and all eight CT phases); WRPIN `%FFF` = `%1rr` reads filter r, and the HUBSET words `$4000_0080 / _0100 / _0180 + Length<<5 + Tap` set filt1..filt3 — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (lines 211-214 `%FFF`, 221-224 HUBSET, 234-236 `filter_delay`); `architecture/streamer/pin-capture.yaml` (lines 183-188)
*Kind:* characterization · conformance (the `%FFF` selector and the HUBSET layout)
*Relation to the documents:*
- The selector and the words agree with SD:3757-3765 ("A, B, both filtered using global filt0..filt3 settings") and SD:2784-2787.
- The delay is silent (no figure; VO-J-086 search). Served: "Not documented: the lag for filt1, filt2 and filt3" (`smart_pins.yaml:235`).

*Applicability:* common, above.
*Coverage:*
- SEL: filter r at 2 flip-flops / tap 0, the other three at 8 / tap 0, FX `%FFF = %1rr`, r = 0..3, 2 runs each.
- ID: filt1..3 × 4 lengths × tap 0 × 2 runs (24 cells).
- T3: filt1..3 × 4 lengths × φ 0..7 at tap 3 (96 cells), each compared edge for edge with the filt0 LAD cell of the same length and phase.
- **not tested:** filt1..3 at taps other than 0, 3 and their Table 30 tap (filt1 tap 5: EF-NNN(d)); the B input; all four filters active on different pins at once (only P34 selected a filter).

*Controls:* SEL's other three filters at 8 flip-flops would give 9; every SEL run read 3 (so the selected filter, not another, was read); CTLT, CTLP, NIB, CAR as EF-NNN(a).
*Support:* single-run; re-derived by a second reader: pending.
*Verdicts:* execution completed · observation SELECTS FILT0..3; IDENTICAL TO FILT0 AT TAP 0 (8 of 8 cells per filter); SAME AS FILT0 AT TAP 3 (32 of 32 per filter) · conformance satisfies SD:3757-3765 and SD:2784-2787.
*Status:* accepted (proposed)
*How proven:* as EF-NNN(a); log L86-L117, L370-L465, L501-L504, L549-L554.
*Result:* `SEL filt2 (filt2 = 2 flip-flops tap 0, the others 8; FX %FFF = %110): runs 2, all lags 3 in 2, all 9 in 0, CAR failed 0: SELECTS FILT2`; `ID filt3 tap 0, 2/3/5/8 flip-flops: cells 8, lag N + 1 on every edge 8, other 0, CAR failed 0: IDENTICAL TO FILT0 AT TAP 0 (N + 1 at all four lengths)`; `T3 filt1 tap 3, 4 lengths x 8 phases: cells 32, equal to filt0 32, differ 0, no reading 0: SAME AS FILT0 AT TAP 3 (every cell, edge for edge)`; raw `RAW #388 T3 f2 L2 T3 ph5 … lag 39 39 39 39`.

### EF-NNN(d) · At program start after a RAM load, the four global filters delay a captured lane exactly as the Table 30 settings (filt0 2 flip-flops tap 0, filt1 3 tap 5, filt2 5 tap 19, filt3 8 tap 22) set explicitly by HUBSET do, at every phase tested — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (`reset_defaults`, lines 228-233)
*Kind:* conformance
*Relation to the documents:* agrees with SD:2794-2847 ("The filters are set to the following defaults on reset", Table 30). The load passes through the ROM booter; whether a reset or the loader set the filters is not separated (design §11 risk 4; `pn-review-1.md` N7).
*Applicability:* common, above; the as-found cells ran before any `%0100` HUBSET of this program, and no power-cycle preceded the load.
*Coverage:*
- filt0 2 cells (tap 0, phase-independent).
- filt1 11 phases (tap 5, φ 0, 1, 2, 3, 8, 16, 24, 28, 29, 30, 31), 4 edges each.
- filt2 3 phases (tap 19, K 4,096), filt3 3 phases (tap 22, K 32,768), 2 edges each.
- Each compared edge for edge with the cell run after HUBSET of the four Table 30 words; tolerance 0 at K = 1 and 2K − 1 at K > 1; every difference was 0.
- **not tested:** the state after a power-on reset without a load, or after a flash boot; whether the loader or the reset sets them; other phases at taps 19 and 22.

*Controls:* the DEF cells read the expected tap-0 lag (filt0: 3, L564-567); CAR in all 38 AF/DEF runs; SEL for each filter; CTLT3.
*Support:* single-run; re-derived by a second reader: pending.
*Verdicts:* execution completed · observation AS FOUND = TABLE 30 DEFAULT for filt0..3 · conformance satisfies SD:2794-2847.
*Status:* accepted (proposed)
*How proven:* as EF-NNN(a); log L35-L53, L443-L496 (DEF rows), L574-L577.
*Result:* `AF filt1 as found at program start vs set to Table 30: cells 11, equal 11, differ 0, no reading 0: AS FOUND = TABLE 30 DEFAULT` (and filt0 2/2, filt2 3/3, filt3 3/3); raw `RAW #6 AF f1 L1 T5 ph8 … lag 96 96 96 96` = `RAW #449 DEF f1 L1 T5 ph8 … lag 96 96 96 96`; `RAW #17 AF f3 L3 T22 ph2097152 K32768 … lag 33521664 33521664` = `RAW #460 DEF …`.

### EF-NNN(e) · In a 32-pin streamer capture, the wrap-around groups follow lane n = P((8·%ppp + n) mod 64) at every lane that holds a driven pin: `%101` puts P40..P47 in lanes 0..7 and P0..P7 in lanes 24..31, `%110` puts P0..P7 in lanes 16..23, `%111` puts P0..P7 in lanes 8..15; a 1-pin `%pppa` capture at `%101` reads P(40 + offset), equal to 32-pin lane k; at `%110` and `%111` the 1-pin offsets 0..7 do not read P0..P7 — `CONFIRMED`
*KB:* `architecture/streamer/pin-selection.yaml` (`pin_groups` lines 54-64; `one_pin_mapping.note` lines 95-98); `architecture/streamer/pin-capture.yaml` (`lane_order`, line 101)
*Kind:* conformance (the group table) · characterization (the order within the group, and the 1-pin offsets)
*Relation to the documents:*
- Agrees with SD:1443-1452 ("The selection wraps around": `101 = select pins 7..0, 63..40`, `110 = 15..0, 63..48`, `111 = 23..0, 63..56`), read in the same highest-lane-first order as the rows `000 = select pins 31..0` … `100 = 63..32`, which the controls show is the hardware's order for those rows.
- It excludes reading the wrap rows with the low-pin segment in lanes 0 upward (LOW).
- SD:1454 gives the 1-pin field only as "lower-order %p bit(s) in D[19:19..17] are used to further resolve the pin number(s)".
- Served: "Not documented: the offset order within the wrap-around groups %101..%111" (`pin-selection.yaml:97-98`).

*Applicability:* common, above. N4 used 1:16 sampling, 16 samples (32-pin) / 64 samples (1-pin), static levels; P8-P31 and P48-P63 only read.
*Coverage:*
- 24 driven pins (P0-P7, P32-P47) each carry a 5-bit code and its complement over 10 patterns.
- 32-pin captures at `%ppp` = 0..7; 1-pin captures at `%000, %100, %101, %110, %111`, offsets 0..7.
- **not tested:**
  - which pin occupies a lane that holds none of the rig's pins (32-pin `%101` lanes 8..23, `%110` lanes 0..15 and 24..31, `%111` lanes 0..7 and 16..31, and the 1-pin `%110` / `%111` offsets): no pin there is driven, so base + offset (P48 + k, P56 + k) is consistent with but not shown;
  - 2-, 4-, 8- and 16-pin modes at the wrap groups; output modes at the wrap groups;
  - the `%a` bit; sample rates other than 1:16.

*Controls:* N4CTL:
- 32-pin `%000..%100` read lane n = P(8·%ppp + n) at every driven pin, with no rig code in any other lane. Together they place driven pins in all four lane octets.
- 1-pin `%000` / `%100` offset k = P(k) / P(32 + k).
- No over-run in any capture; no capture late; every pattern run done.

*Support:* single-run; re-derived by a second reader: pending.
*Verdicts:* execution completed · observation WRAP for 32-pin `%101`, `%110`, `%111`; 1-pin `%101` WRAP with OFFSET k = 32-PIN LANE k at 8 offsets; 1-pin `%110`, `%111` LOW EXCLUDED, NOT COMPARED · conformance satisfies SD:1450-1452 read highest-lane-first.
*Status:* accepted (proposed)
*How proven:* as EF-NNN(a); log L579-L599 (raw), L601-L622.
*Result:* `MAP 32P %101: 0:P40 … 7:P47 8:- … 23:- 24:P0 … 31:P7`; `MAP 32P %110: … 16:P0 … 23:P7 …`; `MAP 32P %111: … 8:P0 … 15:P7 …`; `MAP 1P  %101 offsets: 0:P40 … 7:P47`; `N4 32-pin %101 (WRAP 0 over 16 driven-pin lanes, LOW 1 over 16; 0 = fits): WRAP (lane n = P((8*ppp + n) mod 64))`; `N4 1-pin  %110 … LOW EXCLUDED - NO DRIVEN PIN AT ANY OFFSET (base + offset not testable: P48..P63 undriven) | NOT COMPARED (no driven pin at any offset, in either capture)`; `N4CTL PASSED`.

No EF is drafted for:
- the taps above 7 (no verdict, §3.2);
- the post-hoc phase formula (§3.4);
- DEF filt0 / CTLT / CTLP alone, which reproduce EF-095 (§6).

## 5. Finding candidates against served YAML (candidates only)

The need screen kept N1 and N4 because each changes code an agent writes: aligning filtered captured data, and knowing which pin a wrap-group lane is (`need-screen.md:30-31`).

1. **`deliverables/ai/P2/architecture/smart_pins.yaml:235`** (`filter_delay.fact`), served text: "In streamer pin capture, an input taking filt0 at tap 0 (every clock) lags an unfiltered input by 3, 4, 6 and 9 clocks for filters of 2, 3, 5 and 8 flipflops, rising and falling edges alike; an unfiltered input lags by 0 clocks; filt0 with 5 flipflops at tap 3 (every 8th clock) lags by 37 clocks. Not documented: the lag for filt1, filt2 and filt3, for any other tap, and as a general rule."
   - **(i) A wrong-shaped claim.** "lags by 37 clocks" presents one uncontrolled-phase value as *the* lag. At tap 3 with 5 flip-flops the lag is 34..41 depending on the CT phase of the edge (EF-NNN(a); this run's construction T read 41). An agent would hard-code 37.
   - **(ii) Fill from EF-NNN(a, c, d):**
     - filt1..3 equal filt0 at tap 0 and tap 3;
     - at taps 1..7, N flip-flops delay (N−1)·2^T + 2 to N·2^T + 1 clocks, the value set by the edge's CT phase, rising and falling alike;
     - the reset defaults behave as Table 30.
   - **(iii) Keep "Not documented"** for taps above 7, and for filt1..3 at taps other than 0, 3 and their Table 30 tap. Raw lags at taps 10, 14, 19, 22 fell inside the same band, but no verdict exists (§3.2).
   - Line 236 `source` names EF-095 only; it would gain the new entries.
2. **`deliverables/ai/P2/architecture/streamer/pin-capture.yaml:183-187`** (`capture_behaviour.filter_delay`): "… With 5 flipflops at tap 3 (every 8th clock) the delay is 37 clocks." Same defect and fill as 1. Scope line 172 ("one stimulus pin with one transition every 64 clocks …") describes EF-095's construction only and would need widening for the new results.
3. **`deliverables/ai/P2/architecture/streamer/pin-selection.yaml:97-98`** (`one_pin_mapping.note`): "Not documented: the offset order within the wrap-around groups %101..%111."
   - Fill from EF-NNN(e): `%101` offset k = P40 + k (measured); `%110` / `%111` offsets 0..7 are not P0..P7. Base + offset (P48 + k, P56 + k) is consistent but untested.
   - Line 96 ("Offsets are from the lowest pin of the groups %000..%100") can include `%101`.
   - Lines 54-64 (`description: "Wrap-around (32 pins)"`) can carry the measured lane order: `%101` lanes 0..7 = P40..P47 and 24..31 = P0..P7; `%110` lanes 16..23 = P0..P7; `%111` lanes 8..15 = P0..P7; lane n = P((8·%ppp + n) mod 64) wherever a driven pin was.
4. **`deliverables/ai/P2/architecture/streamer/pin-capture.yaml:101`** (`lane_order`): "In the 4-, 8- and 16-pin modes, lane N is pin base + N." The 32-pin mode was measured here (EF-NNN(e) controls and readings), at the driven pins only. Line 191 (`sustained_sample_rate_32_pin` "Not documented") is unaffected: N4 ran at 1:16.
5. **Citation only (no wording change needed; the arbiter judges whether a citation earns its place):**
   - `smart_pins.yaml:228-233` (`reset_defaults`) could cite EF-NNN(d) beside Table 30;
   - `smart_pins.yaml:211-214` and `:221-224` could cite EF-NNN(c).
6. **Context for wording, not a defect.** `smart_pins.yaml:229-233` quotes Table 30's "low-pass time" = N·2^T clocks (e.g. filt1 600 ns = 96 clocks). The measured capture delay band for filt1 at its default is 66..97 clocks, phase-dependent (§2.5: 69..96 seen over 11 phases). The two are different quantities, and pulse rejection was not tested. A served delay line should not be phrased so that the low-pass time reads as the delay.

## 6. Agreement with prior EF entries; supersession

| Entry | This run | Agreement |
|---|---|---|
| EF-095 (filt0 tap 0: 3 / 4 / 6 / 9 clocks for 2 / 3 / 5 / 8 flip-flops, rising and falling; unfiltered 0; tap 3 / 5 FF engagement leg 37) | Reproduced at tap 0 by construction T (15 runs, its own construction, L54-L68), construction P (CTLP 10 runs, SEL filt0, DEF filt0, AF filt0). Tap 3 / 5 FF: construction T read 41 (3 runs); 37 is in the phase-scanned set 34..41 (EF-NNN(a)). | **agrees.** EF-095's 37 is one of the eight phase values, not a conflict. Not a supersession; its index row could note that the tap-3 value is phase-dependent (34..41, EF-NNN(a)). |
| EF-064 (a 1-pin mode's pin field spans D[22:17]) | 1-pin `%101` offset k reads P40 + k: the field continued into the wrap group, at the driven pins | **agrees** (extends to `%101`; `%110` / `%111` not decidable on this bench) |
| EF-105 (4-pin bases 32/36/40/44 read the named pins; a stopped cog's OUT/DIR no longer reach a pin) | Every N1 run's 4-pin base P32 read SRC/REF/FX/NUL in lanes 0..3 (CAR, NUL never high); 32-pin `%001..%100` read each of P32..P47 at lane = pin − 8·%ppp (base + n); each run's worker cog was stopped and the pins cleared without a stray edge in the next capture | **agrees**; extends the lane-order fact to 32-pin captures at the driven pins |
| EF-011 (WYPIN after DIRH in the trigger modes) | Construction T used it and reproduced EF-095 | consistent, not re-tested |

Supersession: **none proposed.** EF-095, EF-064 and EF-105 stay frozen. EF-095's Limits ("tap 0 lengths plus one tap-3 point"; "32-pin capture not run") are now covered by EF-NNN(a, c) and EF-NNN(e).

## 7. Not checked, deviations

- **No project gate run.** One rebuild with `pnut-ts -d` into the scratch dir; not over `tests/*.bin`. I did not build with `-l`, so the header's OPCODES rows (`S:276-294`) and CLKMODE were not re-read from a listing. The run-time checks (CFG, `tr&(P-1)` = φ, `tr − tx` constant, NIB) cover the timed block's behaviour.
- **Not checked:**
  - That the downloaded image equals the container beyond size and mtime. The log has no hash; container hash = rebuild hash = the design's.
  - That a reset precedes a RAM load (`pn-review-1.md` N7 says so; I did not re-derive it), so EF-NNN(d) says "after a RAM load".
  - The operator's run conditions (board, crystal, no power-cycle, load order) are taken from the dispatch.
  - I did not compare this log with the other Visit-2 logs.
- **Independence disclosure.** I read the program's analysis functions (`car_x`, `v_*`, `match`, `decode`) before writing `derive.py`, to get the gate definitions exactly. The header and the design state the same definitions. So my derivation is independent of the program's arithmetic and its printed values, not of its definitions. I opened the gate and reading lines (L497-L577, L600-L624) only after `derive.py`'s output was final.
- **Not explained (recorded, not chased):** the 2^(T−1) phase term between taps (§3.4). The fit is exact; the mechanism is not established. The rig-relative constant c = −10 is not separated into silicon and rig parts.
- **Planning items for the arbiter:**
  - A re-run (or a Visit-3 arm) that pre-registers the §3.4 formula, so taps 10, 14, 19, 22 get a verdict and the cross-tap rule becomes an EF candidate.
  - Possibly a direct test of the shift instant against a CT bit.
  - The raw data of this run already fit it.
- **Process:** every Bash call was a single read-only command or a scratch-dir action (`mkdir -p`, `cp`, `pnut-ts`, `sha256sum`, `stat`, `grep`, `find`, `git log`, `git status`, `python3 -I`). Nothing outside this file and the scratch directory was written. No ledger, index, register, RESULTS.md, YAML, test source, binary or log was touched. Nothing committed.
