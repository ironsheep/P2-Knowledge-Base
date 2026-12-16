# BV-15 pad-analog-jumpered second re-run (arm SN's calibrated null, arm TH finder renamed, new arm OB): first-reader analysis (2026-12-15)

First reader of the second re-run. Method (AUTHORITATIVE-SOURCES §1.5.3, plan §6): the suite gate, the log's integrity and every control and leg first; then each arm's verdict re-derived from the raw values the program prints, and only then compared with the program's printed VERDICT line and with the earlier loads. Every figure below was recomputed by script from the printed values (scripts named in §9). I read the log whole, so the VERDICT lines were in view: the derivation is independent in arithmetic, not in order of reading. I read the first reader's file of the first re-run (`BV-15-rerun.md`, the form followed here) and the ledger entries EF-252 to EF-260; I did not read any second reader's file of this run.

Log (cited `L<n>`, the file's own line numbers): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-180925.log` (290 lines in the file, 2026-12-15 18:09:25).
Earlier loads (cited `R1:` and `R2:`): `.../bench/logs/headless_261215-160516.log` (16:05, 45,615-byte binary) and `.../bench/logs/headless_261215-163856.log` (16:38, 48,103-byte binary).
Program (cited `S<n>`): `.../campaigns/2026-12-from-chip-bench/tests/test-bv-15-pad-analog-jumpered.spin2` (4,793 lines), last commit touching it `f47e9e69` (2026-12-15 17:50:28), which is HEAD; `git status` of the campaign folder shows only `bench/run-summary.md` untracked, so the working tree equals that commit. The file's mtime (17:44:33) is before the commit and before the run.
Rig review `rig-review/BV-15.md` rounds 9 to 12 (read in full); run summary `bench/run-summary.md:296-304` (untracked).
Registers: VO-J-169 (SN), -170 (DR/DF), -171 (DO), -172 (AR), -173 (TH), -174 (ST), -176 (OB). Ledger entries compared: EF-252 (DO), EF-253 (DR), EF-254 (DF), EF-255 (SN), EF-256 (AR), EF-257 (ST), EF-258 (PS), EF-259 (PD, PC), EF-260 (the first re-run's replication); the next free id is EF-261 (not allocated here).

## 0. Binary, board, run

| Item | Value |
|---|---|
| Run | Group B re-run, one bare wire P0-P2, headless runner, `manifest-rerun-b.txt` line 18 (`run-summary.md:298-302`), 2026-12-15 18:09:25; `pnut-term-ts` v1.1.4 (L2); PropPlug `P6yh4spg` (L10); RAM load (L12) |
| Binary | `build/test-bv-15-pad-analog-jumpered.bin`, **55,603 bytes** (`run-summary.md:298`; rig review round 11 and 12 give the same size). Container file `bench/build/test-bv-15-pad-analog-jumpered.bin`: 55,603 bytes, mtime 18:09:25.31 (the log's first line is 18:09:25.567), SHA-256 `8346204d2f43751de8a45e4b22350fe4821450021483568895776d77ba5c4905` (computed here). The log carries no hash; the tie is name, size and mtime. I did not rebuild it. It is a third binary (45,615, 48,103, 55,603 bytes). |
| Board | P2 Edge/Eval-class module (the dispatch says P2-EC), Rev C silicon, N = 1, one bare wire P0-P2 and nothing else on P0 to P15 (P1, P3 unwired): from the dispatch and the program header (S:175-177), not the log. Same wire as the earlier loads per the dispatch; whether it was reseated between the loads is not recorded. VIO not measured. 200 MHz from the crystal. |
| Download and end | download completed (L18); `=== END ===` L286 (L287 the runner's detection); exit 0, END found, "0 line(s) failed" (`run-summary.md:302-304`) |
| Words | "equal to the hand-decoded words: yes" (L40). The two words new to this load, `W_OBS` $4006_3F00 (Schmitt, A = OUT, float) and `W_OBB` $7420_3F00 (A = relative -1, B = OUT bit, AND), are printed at L40 as "Schmitt A OUT $4006_3F00, -1 AND B OUT $7420_3F00"; I decoded `W_OBS` by eye against SD:3731-3743 (A = %0100 in bits 31:28, float drive $3F00 as in the printed "A OUT float $4000_3F00", Pin Schmitt $0006_0000: $4000_0000 + $0006_0000 + $3F00 = $4006_3F00) and `W_OBB` from the constants the rig review round 10 (check 5) names, `P_MINUS1_A` $7000_0000, `P_OUTBIT_B` $0400_0000, `P_AND_AB` $0020_0000, plus $3F00: $7420_3F00. Both equal; the program's own "yes" at L40 is the check, mine a second one by hand. |
| Change against the second load | `git diff 8986c5e37 f47e9e69 -- tests/test-bv-15-...` was not re-read here; the rig review (round 9, 11) lists it: SN's null reference (`sn_mid`, `sn_nullr`, `sn_midline`), TH's finder rows renamed FN / FNP, arm OB added with its engine path `PT_OB` and the control row OBDC. Every other arm's code is stated unchanged and I found no row of the other arms that behaves differently (section 6). |

### 0.1 Log integrity (the LOG TAIL LOST test, S:591-594)

- The closing line is `--- end of report: 264 lines above ---` (L285), present and whole.
- The report runs from the `=== BV-15 ...` title line (L21) to the line before the closing line (L284): 284 - 21 + 1 = **264 lines**. N = 264 equals the count (script: claimed 264, counted 264). **Not LOG TAIL LOST.** The program's own estimate was about 270 (S:667): the count is within it.
- Timestamps rise monotonically L21 to L286; no report line is repeated; `CUT]` count = 0, so no line reached LINE_MAX and none ends in `[CUT]`.
- The report spans 18:09:26.913 to 18:09:32.085, 5.17 s (6.5 s from the download's start to END), under the 30 s hang limit and inside the 5.5 to 6.5 s estimate.
- 30 VERDICT lines: SN 2, DR 4 + DF 4, DO 1, AR 5, TH 3, ST 4, OB 7 (five sequence rows, (c), (d)). Every arm header, the 54 `-- held` legs and controls, the 15 wire checks and the WIRE GATE line the ARM TABLE names are present; no leg or control line ends other than `-- held` (script: `legs/controls ending otherwise: []`).
- No `FAILED`, `NO VERDICT`, `INCONCLUSIVE`, `NOT FOUND`, `RIG FAIL`, `NOT RUN` or `LOG TAIL` after the pre-registration text (L23-L38), and `timeouts [1-9]` matches nothing.

### 0.2 The suite gate and the 15 wire checks

All 15 checks read `3/3/3 0/0/0 3/3/3 0/0/0 | 3/3/3 0/0/0 3/3/3 0/0/0 -> FOUND (want 3 0 3 0 | 3 0 3 0)`: before any arm L41; start and end of SN L44, L45; DR L101, L102; DO L124, L125; AR L136, L137; TH L158, L159; ST L198, L199; OB L254, L255 (1 + 7 x 2 = 15). `WIRE GATE: PASSED - wire P0 - P2 FOUND before any arm and at the start and end of all seven arms` (L284). As before, the gate speaks for the P0-P2 wire only. Arm OB's P1 and P3 rows have no wire (by design).

## 1. Summary

In one paragraph. No arm is VOID: every re-derived verdict equals the printed one. **SN** (calibrated null): P2's null is 127.50 to 127.56 code at all five gains in all three runs (spread 0.0625 code, one interpolation step), P0's rises from 127.56 to 127.69 at 1x to 128.38 at 31.6x and 100x (spread 0.69 to 0.81 code); both read NULL-FIXED by the pre-registered order, and EF-255's headline (nulls rise with gain by 1.44 to 1.50 and 1.88 to 2.00 codes) was in large part an artefact of crossing 32,768 instead of the pin's calibrated midspan. It agrees with `sn_cal.py`'s post-hoc recomputation to 0.06 code per gain. **OB** (new): the own-OUT selector %0100 read DIR AND OUT on all five sequence rows, with three identical runs; with P0 driving the pad opposite to P2's OUT the reading followed OUT, not the pad; and across cog 0 and the engine cog the 16-state reading matches none of the four pre-registered models (class OTHER) but equals, exactly, "each cog's own DIR AND OUT, ORed over the cogs", a model I formed after reading the data. **TH**: PS, PD, PC repeat to the sixteenth in a third load; the diagnostic still reads R1, and arm OB is the designed test of what R1 asked. **DR, DF, DO, AR, ST**: same class in every row as the earlier loads; ST's 10x rows ran at a different lent code (128, not 127), so they are not a same-condition repeat.

## 2. Arm SN, calibrated nulls (VO-J-169)

**Inputs read.** Header L42; wires L44-L45; bracket L46; nulls L47-L56; shift rows L57-L58; repeats L59-L64; midspan lines L65-L80; control L81; legs L82-L93; verdicts L94-L95; sub-readings L96-L98; lend L99. Program: SECOND RE-RUN FIX S:116-133; `sn_mid`, `sn_null`, `sn_nullr`, `sn_cross`, `sn_midline` S:1808-1899; `sn_fit` S:1997-2051; `NULL_FIX` 16, `NULL_RES` 8, `ROUTE_DIV` 20 (S:882-884, unchanged).

### 2.1 What the quantity is now, and what it is normalized against

- **Null** = the DAC code (interpolated to 1/16 code, scan codes 96 to 159, one code per step) of the *other* pin's 124 ohm DAC at which the pin under test, at gain g, reads **that pin's own calibrated midspan count**, `sn_mid` = (G start + V start + G end + V end) / 4, each row's own readings (S:1808-1817). G and V are the pin's readings in its ADC GND and ADC Vxxyy modes (S:189-195), not at gain g (they print about 11,700 and 54,300 for P2 in every row: L65-L80), so one midspan count serves all five gains of a row.
- The previous null crossed 32,768 = (Z0 + Z1) / 2 (Pin Logic counts 0 and 65,536). That is now printed beside each null as "raw 32,768 null (printed only)" (L47-L56) and its spread per run (L96, L97).
- The calibrated midspan sits above 32,768 by 237 to 250 counts (P2) and 218 to 231 counts (P0) (L65-L80; script `sn2.py`). Divided by the reading's slope at the crossing (160 to 180 counts per code at 1x, about 14,000 at 100x), that offset moves a raw null by 1.4 to 1.6 codes at 1x and 0.02 at 100x: the whole gain dependence EF-255 found for P2.
- Whether the calibrated count is the right pivot at gains above 1x is **an assumption of the definition, not a leg**. The data test it: if P2's gain-g transfer pivoted at 32,768 the calibrated nulls would still rise with gain; they are flat to 0.06 code. For P0 they are not flat (below).
- The code axis is one pin's 124 ohm ladder, the same ladder at every gain of that pin, so a ladder offset or gain error is common to all five gains.

### 2.2 The nulls, per pin and run (script `sn2.py`; printed hundredths restored to sixteenths)

| Pin, run | 1x | 3.16x | 10x | 31.6x | 100x | spread | c + a / g residual (largest) | class |
|---|---|---|---|---|---|---|---|---|
| P2 run 1 (L47-L51) | 127.5625 | 127.5000 | 127.5000 | 127.5000 | 127.5000 | 1/16 = 0.0625 | 0.014 code | NULL-FIXED |
| P2 run 2 | 127.5625 | 127.5625 | 127.5000 | 127.5000 | 127.5000 | 1/16 = 0.0625 | 0.036 | NULL-FIXED |
| P2 run 3 | 127.5625 | 127.5000 | 127.5000 | 127.5000 | 127.5000 | 1/16 = 0.0625 | 0.014 | NULL-FIXED |
| P0 run 1 (L52-L56) | 127.6250 | 128.1250 | 128.3125 | 128.3750 | 128.3750 | 12/16 = 0.7500 | 0.019 | NULL-FIXED |
| P0 run 2 | 127.5625 | 128.1250 | 128.3125 | 128.3750 | 128.3750 | 13/16 = 0.8125 | 0.009 | NULL-FIXED |
| P0 run 3 | 127.6875 | 128.1250 | 128.3125 | 128.3750 | 128.3750 | 11/16 = 0.6875 | 0.033 | NULL-FIXED |

**Class.** The decision order is spread <= 16/16 (NULL-FIXED), then residual <= 8/16 (NULL-FITS-RECIPROCAL-GAIN), else NULL-MOVES-OTHERWISE (S:2046-2051). Every spread is under 16/16: **NULL-FIXED for both pins in all three runs**, which **agrees with L94, L95** (printed spreads 0.06 / 0.06 / 0.06 and 0.75 / 0.81 / 0.68, the truncation of 0.0625 and of 12, 13, 11 sixteenths; script `printed ... equal True`; printed `residual 0.00` is below 1/16 code, my 0.009 to 0.036). The raw-null sub-readings (L96, L97: 1.43 x 3 and 2.06 / 2.12 / 2.06) re-derive equal.

**D2 and the other legs.** The shift leg resolves a known move: P2 plain less pulled 10.56 to 10.68 code at 1x and 10.62 at 100x, P0 10.43 to 10.62 and 10.50 (L57, L58; nominal about 10), against the 1-code threshold; + leg: the step per code at the null is 160 to 166 at 1x against 13,924 to 14,004 at 100x (P2), 168 to 180 against 14,534 to 14,656 (P0); route legs: the 1x scan rises 10,460 to 10,472 (P2) and 10,644 to 10,656 (P0) of 65,536 against the 3,277 needed (L86, L87); the control and the legs read `held` (L81-L93). The ADC GND - legs' scans are not printed, so I take their `held` from the program (as in the first re-run). Lend to ST: 128 at 10x and 128 at 100x (L99): re-derived as the mean of the three P2 nulls in sixteenths then (x + 8) / 16, 2,040 / 16 = 127.5 -> 128 at both gains (script). **The lent 10x code sits on the rounding boundary**: one sixteenth lower on every run would lend 127 (rig-review nit n4).

### 2.3 Against the post-hoc recomputation (`sn_cal.py` on the earlier logs; script `sn2.py` runs it)

`sn_cal.py` adds `offset / slope` to the earlier logs' rounded raw nulls, using row 0's bracket for every gain. The program now uses each row's own four readings and interpolates exactly.

| | P2 spread | P0 spread | P2 null at 100x | P0 null at 100x |
|---|---|---|---|---|
| `sn_cal.py`, R1 and R2 (six runs) | 0.091 to 0.163 | 0.566 to 0.775 | 127.517 to 127.518 | 128.327 to 128.390 |
| this log (the program's own calibrated nulls, three runs) | 0.0625 | 0.6875 to 0.8125 | 127.5000 | 128.3750 |

Per gain, this log's mean less the six-run post-hoc mean (codes): P2 1x -0.047, 3.16x -0.006, 10x -0.028, 31.6x +0.013, 100x -0.017; P0 1x -0.063, 3.16x -0.015, 10x +0.004, 31.6x +0.021, 100x +0.006. So the program reproduces the post-hoc nulls to 0.06 code at every gain and pin, and to 0.03 code at 10x and above. The P2 spread is a little below the post-hoc range (the post-hoc 1x null was 127.58 to 127.65 against 127.5625 here, a 0.02 to 0.09 code difference that is the row-0 bracket against each row's own bracket); the P0 spread is inside the post-hoc range at its low end and 0.04 above at its high end (0.8125 against 0.775). The header's expectation (S:129-130: "P2 about 0.1 to 0.2, P0 about 0.6 to 0.8", an audit recompute, not a prediction) is met for P0 to within 0.013 code and undershot for P2 (0.06). I also checked the program's printed calibrated null against `raw null + offset / slope` row by row (offset from the printed midspan line of that row, slope the printed one): the 30 differences are within -0.051 to +0.079 code, the largest at P0 1x (slope varies about 5 % across a step there).

The new log's raw 32,768 nulls (printed only) equal the earlier logs' raw nulls to a few sixteenths (P2 1x 126.0625 here against 126.00 to 126.0625; P0 1x 126.25 to 126.31 against 126.25 to 126.50): the quantity EF-255 recorded reproduces in a third load. What changed is the reference, not the data.

### 2.4 What the numbers support, and the alternative paths

1. **P2: fixed to one interpolation step.** 0.0625 code is the grid (`smd(..., 16, ...)`, S:1875), so the spread is "within the grid", not 0.06 as a measurement. The noise of the reference is smaller: the midspan count varies 6 to 11 counts across the five gain rows of a run (13 over all runs), which is 0.04 code at 1x (slope 160) and under 0.01 code at 10x and above.
2. **A consistency check on the 1x null from another arm** (script `xcheck.py`): in the same log, DR's 124R row has P0's DAC at code $80 read by P2's 1x ADC as a fraction of the pin's own GIO..VIO span (L106: ZERO 1,806, MID 501,619, FS 999,976 ppm run 1). Interpolating linearly between those three points the fraction 0.5 lies at code 127.586, 127.613, 127.596 (runs 1 to 3), against SN's 127.5625 for the same pin, DAC and mode: 0.02 to 0.05 code apart. This is the same path read by a different arm with the same definition of mid, so it checks the SN arithmetic and the bracket, not the pivot assumption. (R2's DR 124R rows give 127.614 to 127.664, so the 0.05 gap is stable.)
3. **P0: a real rise with gain, below the pre-registered bound.** 0.69 to 0.81 code, 0.19 to 0.31 code (3 to 5 sixteenths) under the 1-code bound, and the same pattern in every run: about 0.5 between 1x and 3.16x, 0.19 from 3.16x to 10x, 0.06 to 31.6x, nothing to 100x. The same nulls also satisfy the reciprocal-gain test (largest residual 0.033 code against 0.5), so both classes' conditions hold; the order of the pre-registered classes gives NULL-FIXED. A reader should not take NULL-FIXED as "P0's null does not move with gain": it moves 0.7 to 0.8 code, with the bound deciding the name.
4. **Ladder differential non-linearity is not excluded for P0's 1x step.** P2 reads P0's DAC and all five P2 nulls lie in one code interval (127, 128). P0's 1x null lies in the interval (127, 128) and its other four in (128, 129), so the 1x to 3.16x step (0.44 to 0.56 code) is the one step that crosses a code boundary of P2's ladder, and a differential error of that ladder at code 128 enters it directly. The part of P0's rise inside one interval (3.16x to 100x, 0.25 code) is not exposed to that. No leg varies it. (EF-255 already listed "ladder non-linearity between adjacent codes" as not tested.)
5. **P0 less P2, per gain** (each read through the other pin's ladder; L98, equal to my recomputation): 1x 0.06 / 0.00 / 0.12, 3.16x 0.62 / 0.56 / 0.62, 10x 0.81, 31.6x 0.87, 100x 0.87 code. At 1x the two pins agree to 0.12 code; from 31.6x up they differ by 0.87 code. The 1x agreement says the two ladders and the two 1x midspans agree at mid-scale; the high-gain difference then belongs to the P0-as-reader rows (P0's ADC at gain, its load on P2's ladder, or the pivot assumption failing for P0). This log cannot say which.
6. **The load question EF-255 left open.** EF-255's own arithmetic (127.5 x 123.75 / Rx codes for a load returned to GIO) predicts a 0.7 to 2.7 code move at 100x for the Rx EF-256 reads on P2's ADC (5.7 to 24 kohm nominal). P2's calibrated null moves 0.0625 code or less. So P2's load, if it exists at the null, does not show as a shift of the null at the 1/16-code level, which is what a load returned to the null's own level gives; it does not show that the load is absent (EF-256 measures a drive-current difference, not a shift). The same reading for P0 is not available (P0's load not measured).
7. **Interpolation.** At 31.6x and 100x the slope is 5,000 to 14,000 counts per code, so the null is read from one pair of adjacent codes and linearly interpolated across a transfer that is a sigmoid there. P2's flat 127.50 at 100x shows no bias that would exceed the grid; the same code serves P0, whose 100x and 31.6x nulls agree to 0 sixteenths.
8. **EF-255 is superseded in its definition and its headline, not in its measurements.** What it printed as the null is still printed (raw 32,768 nulls). Its claim "the null rose with gain by 1.44 to 1.50 (P2)" reads as a reference artefact (the calibrated offset divided by the slope is 1.5 code at 1x and 0.02 at 100x), and for P0 the 1.88 to 2.00 reduces to 0.69 to 0.81, about 1.2 to 1.3 code of it the reference. The part that remains (P0's 0.7 to 0.8 code, 0.25 of it within one ladder interval) is a smaller, different claim.

### 2.5 Draft EF superseding EF-255 (for shape review; not filed)

**Choice.** One entry, `EF-NNN`, in place of EF-255, with both pins in one entry (their numbers share one definition and one table). The placeholders are `EF-NNN`; the next free id is EF-261 (the last is EF-260 at `P2-EMPIRICAL-FINDINGS.md:4390`); not allocated here.

### EF-NNN · Across the five ADC gains 1x to 100x, a pin's ADC reads the other pin's 124 ohm DAC with a null (the DAC code at which the reading equals that pin's own calibrated midspan count, the mean of its readings at its GIO and VIO) of 127.50 to 127.56 code on P2 at every gain (spread 0.0625 code, one interpolation step) and of 127.56 to 127.69 code at 1x rising to 128.38 at 31.6x and 100x on P0 (spread 0.69 to 0.81 code), in 3 of 3 runs, both inside the 1-code NULL-FIXED bound; the 1.4 to 2 code rise EF-255 recorded came from crossing 32,768, which is 218 to 250 counts below those pins' calibrated midspan — `CONFIRMED`
*KB:* as EF-255 (`application-notes/p2an001-single-pin-instrumentation-adc.yaml` `gotchas`, line 100; `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` `gain_mode_window`, lines 223-225). No served line gives a null code, an offset or its change with gain (search at filing over `deliverables/ai/P2` to be repeated).
*Kind:* characterization
*Supersedes:* EF-255's definition of the null (the DAC code at which the reading is half of the pin's all-ones reading, 32,768) and its finding that P2's null rises by 1.44 to 1.50 code with gain; EF-255's measured raw nulls are reproduced (third load: P2 raw spread 1.43, P0 2.06 to 2.12) and are printed beside the calibrated ones in this load.
*Relation to the documents:* silent, as EF-255 (`DS:1111` to `DS:1115` give the five gains). Lead: from-Chip hint g1 `adc_per_pin_spread`, its offset-versus-gain nulls only; named as the lead, not as agreement.
*Applicability:* as EF-252 (Rev C, one P2 Edge/Eval-class board, bare wire P0 to P2, 200 MHz, VIO not measured, `pnut-ts` `-d` (version as in `run-summary.md`, not re-read here), `pnut-term-ts` v1.1.4, `.bin` 55,603 bytes, SHA-256 `8346204d2f43751de8a45e4b22350fe4821450021483568895776d77ba5c4905`, source commit `f47e9e69`, log `headless_261215-180925`). The nulls are in codes of the other pin's 124 ohm ladder, interpolated to 1/16 code; N = 1.
*Coverage:*
- Rows: P2's ADC at 1x, 3.16x, 10x, 31.6x, 100x with P0's 124 ohm DAC driving, and P0's ADC at each gain with P2's DAC driving; each scan codes 96 to 159, the null the single code step where the reading crosses `sn_mid`, the mean of the pin's G, V at the row's start and end (S:1808-1817); 3 runs, each in a fresh cog; every pin bracketed at both ends.
- Nulls in codes over the 3 runs: P2 1x 127.5625, 3.16x 127.5000 to 127.5625, 10x, 31.6x, 100x 127.5000; P0 1x 127.5625 to 127.6875, 3.16x 128.1250, 10x 128.3125, 31.6x and 100x 128.3750. Spread per run P2 0.0625 x 3; P0 0.7500, 0.8125, 0.6875. Largest residual of n = c + a / g 0.009 to 0.036 code. P0 less P2 per gain 0.00 to 0.12 (1x), 0.56 to 0.62 (3.16x), 0.81, 0.87, 0.87.
- The calibrated midspan counts: P2 33,005 to 33,018 and P0 32,986 to 32,999 (offsets 237 to 250 and 218 to 231 above 32,768); they vary 6 to 11 counts across the five gain rows of a run.
- The post-hoc recomputation from the first two loads' printed values (`sn_cal.py`, row-0 bracket for every gain) gives P2 spread 0.091 to 0.163 and P0 0.566 to 0.775; the program's own calibrated nulls here are within 0.06 code of those at every gain.
- Cross-check, same log: DR's 124R row read by the same ADC puts the fraction 0.5 of the pin's span at code 127.59 to 127.61.
- **not tested:** that the calibrated midspan count is the pivot of the gain-g transfer (it is the definition; P2's flat nulls support it, P0's do not make it false but leave 0.7 to 0.8 code); ladder differential non-linearity between codes 127, 128 and 129 (P0's 1x to 3.16x step crosses a code boundary of P2's ladder); the cause of P0's rise (its ADC at gain, its load on P2's ladder, an unequal pivot); the ADC input load as a shift (EF-256's load does not show as a shift of P2's null at the 1/16-code level); VIO and temperature; pins other than P0 and P2; DAC modes other than 124 ohm.
*Controls:* the program's control line (L81): every row's bracket Z0 < GIO < mid < VIO < Z1 for both pins at start and end, every run, no meter timeout; + leg (L82, L83) slope at the null 160 to 180 at 1x against 13,924 to 14,656 at 100x; - leg (L84, L85, not independently re-derived: the scans are not printed); route legs (L86 to L91) the 1x rise 10,460 to 10,656 of 65,536 against 3,277; shift leg (L92, L93; L57, L58) P2 and P0 pulled-up nulls 10.43 to 10.68 code lower at 1x and 100x (nominal about 10); wire checks FOUND at the start and end of the arm (L44, L45) and at all 15 checks (L284); words (L40).
*Support:* single load of the calibrated definition, 3 repeats in fresh cogs (stability under one condition, §1.5.5; no added coverage); the raw 32,768 nulls repeat EF-255's in a third load; re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-rerun2.md`, by script) and compared with the post-hoc recomputation of the earlier logs; the second reader's re-derivation is **pending**; no external agreement.
*Verdicts:* execution completed (every control and leg held) · observation P2 NULL-FIXED (spread 0.0625 code, one grid step); P0 NULL-FIXED by the pre-registered order (spread 0.69 to 0.81 code against the 1-code bound; residual of the reciprocal fit 0.009 to 0.033 code, so its condition also holds) · conformance not applicable (documents silent)
*Status:* proposed (second read pending)
*How proven:* arm SN of the test program (design S:231-300; fix S:116-133; `sn_mid` S:1808-1817; `sn_fit` S:1997-2051; arm `arm_sn`); log `headless_261215-180925`, L42-L99 (nulls L47-L56, shift rows L57-L58, midspan L65-L80, control and legs L81-L93, verdicts L94-L95, sub-readings L96-L98, lend L99), wire L44-L45, suite gate L284.
*Result:* `VERDICT g1-spread SN P2: NULL-FIXED (spread <= 1 code at the five gains, every run; D2: the shift leg ...); run 1 spread 0.06 residual 0.00; run 2 spread 0.06 residual 0.00; run 3 spread 0.06 residual 0.00` (L94); P0 `run 1 spread 0.75 residual 0.00; run 2 spread 0.81 residual 0.00; run 3 spread 0.68 residual 0.00` (L95); raw `SN P2 (P0's DAC drives) 1x: null code at the calibrated midspan (slope) per run 127.56 (160) 127.56 (166) 127.56 (160); raw 32,768 null (printed only) 126.06 126.06 126.06` (L47).
*Feeds (candidates, for the arbiter; not edited here):* VO-J-169 to `DONE -> EF-NNN`; arm ST's lent codes (10x 128, 100x 128); EF-255 marked superseded in the ledger's own convention.

## 3. Arm OB, the own-OUT selector (VO-J-176)

**Inputs read.** Header L253; wires L254, L255; step line L256; sequence rows L257-L261; (c) states and rows L262-L264; (d) states and rows L265-L267; control and legs L268-L276; verdicts L277-L283. Program: ARM OB block S:510-578; engine `p_ob` S:4639-4655; `ob_*` S:3417-3852; masks S:905-915. The hint "%0100 = DIR AND OUT" is the lead's origin for VO-J-176 only; **it is not cited here as agreement with any reading below**.

### 3.1 The sequence rows (11 steps), re-derived from the masks (script `ob2.py`)

Steps (DIR, OUT): 00 11 01 11 01 00 01 11 10 00 01 (`ob_step` f = 0 3 1 3 1 0 1 3 2 0 1, bit 0 OUT, bit 1 DIR; the engine writes OUT then DIR at every step, waits 2,000 clocks (10 microseconds) and reads once with TESTP, S:4639-4655). Models built from that table by script: LIVE (DIR AND OUT) 01010001000 = mask 138; REGISTER (loaded only while DIR is high, initial 0) 01111111000 = 254; UNGATED (OUT alone) 01111011001 = 1,246; all three equal the program's `OM_LIVE`, `OM_REG`, `OM_UNG` and its printed strings (L256).

| Row (log line) | What it is | Readings, runs 1 to 3 | Class | + leg (steps 1, 3, 7 = 1) | - leg (steps 0, 8, 9 = 0) | Printed (L277-L281) |
|---|---|---|---|---|---|---|
| OBL1 (L257) | P1, Pin Logic, A = OUT, float drive | 01010001000 x 3 | LIVE-DIR-GATED | yes | yes | LIVE-DIR-GATED |
| OBL3 (L258) | P3, Pin Logic, A = OUT, float drive | 01010001000 x 3 | LIVE-DIR-GATED | yes | yes | LIVE-DIR-GATED |
| OBF1 (L259) | P1, Pin Logic, A = OUT, fast drive | 01010001000 x 3 | LIVE-DIR-GATED | yes | yes | LIVE-DIR-GATED |
| OBS1 (L260) | P1, Pin Schmitt, A = OUT, float drive | 01010001000 x 3 | LIVE-DIR-GATED | yes | yes | LIVE-DIR-GATED |
| OBB1 (L261) | P1, IN = (A = P0 read state, P0 driven high) AND (B = OUT bit), float drive | 01010001000 x 3 | LIVE-DIR-GATED | yes | yes | LIVE-DIR-GATED |

All 15 reading strings are identical, equal the LIVE mask, and are stable (no `unstable or unwritten` flag, no `NO VERDICT`). **Re-derived class equals the printed class for each of the five rows.**

What discriminates, from the table: the (DIR, OUT) = (0, 1) steps are 2, 4, 6, 10 and read 0 on every row and run; a register loaded while DIR is high would read 1 at steps 2, 4, 5, 6 (it holds the last DIR-high OUT); OUT alone would read 1 at steps 2, 4, 6, 10. The readings at those steps are 0, so **REGISTER-LOADED-AT-DIR-HIGH and UNGATED-OUT are each excluded, in all five rows and all runs**, and the (1, 1) steps (1, 3, 7) read 1. Step 3 and 7 raise DIR with OUT already high, and read 1 again: the reading came back at the same DIR edge that left it.

**Alternative paths, and what is not read:**
- **Timing.** Every reading is taken 2,000 clocks (10 microseconds at 200 MHz) after both writes. "Live" here means "settled to DIR AND OUT within 10 microseconds"; a register that clears when DIR drops and loads from OUT while DIR is high reads the same pattern as the AND (my note; the program's classes do not separate them); the run cannot tell them apart and the name LIVE-DIR-GATED describes the pattern, not a gate.
- **Order of arrival.** The engine writes OUT then DIR every step. The sequence reaches (1, 1) from (0, 0) (OUT first, then DIR, step 1) and from (0, 1) (DIR raised, steps 3 and 7); it never reaches (1, 1) from (1, 0), that is OUT *rising while DIR is already high*. That arrival is read elsewhere in this load: TH's D1H and D1F (L177, L178) toggle OUT with `OUTNC` at DIR high on P1 and the reading follows in a clean step at code 128, both directions. So OUT-rising-at-DIR-high is covered by a different engine path on P1 only, not by the OB rows (P3 and P2 not).
- **Pad.** On the float-drive rows (OBL1, OBL3, OBS1, OBB1) the pad is never driven by the pin or by a wire (P1, P3 unwired), so a 1 at (1, 1) is not a read of a driven pad. OBF1's fast drive does drive the pad at (1, 1), so on OBF1 alone a pad read and a selector read cannot be told apart (an undriven pad at DIR low reads nothing known); the float rows and (c) carry the pad question.
- **A constant source in OBB1.** P0's level is held high for the whole row, so A = 1 at every step (the 1s at steps 1, 3, 7 need it); the 0s at DIR-low steps are therefore B's.
- **Pins and modes.** P1, P3 (and P2 in section 3.2) of one VIO group; Pin Logic and Pin Schmitt, the A selector and the B selector; the writes are `OUTC` and `DIRC` on the engine cog. Not read: P0 (a wire end), pins in other groups, the inverted selector (%1100), `OUTH` / `OUTL` / `DRVH` / `DRVL`, smart modes (ADC, counting).
- Three runs per row are one condition repeated (identical to the character), not independent.

### 3.2 (c) The wired pad against OUT (OBCS, control OBCP)

State s = P2 DIR x 4 + P2 OUT x 2 + P0 level; P0 drives the pad (fast drive, DIR high), P2 is on float drive so it never drives (S:3498-3534). Masks from the states (script): OUT gated by DIR 00000011 = $C0, OUT alone 00110011 = $CC, the pad 01010101 = $AA, DIR AND pad 00000101 = $A0, equal to `OM_CAND`, `OM_COUT`, `OM_CPAD`, `OM_CDP` and the printed expectations (L262).

| Row | Readings (state 000 first) | Class | Printed |
|---|---|---|---|
| OBCS (L263), P2 A = OUT | 00000011 x 3 | OUT gated by DIR, pad ignored | READS-OUT-NOT-PAD, GATED-BY-DIR (L282) |
| OBCP (L264), P2 A = own pad (control) | 01010101 x 3 | the pad | (control) |

**Control.** OBCP reads the pad in all eight states: 1 in the four pad-high states (001, 011, 101, 111), 0 in the four pad-low states, every run (+ leg and - leg held, L271, L272). So P0's level does reach P2's pad at every (DIR, OUT) combination, including the four where P2's OUT disagrees with it. **Reading.** With the pad opposite to OUT at DIR high, OBCS followed OUT: state 5 (DIR 1, OUT 0, pad 1) read 0, state 6 (DIR 1, OUT 1, pad 0) read 1; with DIR low and OUT high (states 2, 3) it read 0, not the 1 OUT alone would give. **Re-derived class equals the printed class.** This answers the question the first re-run's reader left open (D1F, an unwired floating pad, could not separate OUT from the pad): the selector is not the pad, on P2, with P2 on float drive and DIR high or low. Limits: P2 only, float drive only (P2's own drive not involved), one wire, N = 1; a pad read through a driven P2 pad (OBF1's case) is not separated here.

### 3.3 (d) Whose DIR and OUT (OBD, control OBDC)

State t = cog 0 DIR x 8 + cog 0 OUT x 4 + engine DIR x 2 + engine OUT, 16 states on P1, float drive; cog 0 sets its own DIR and OUT (`DIRA`, `OUTA`) before the engine cog starts and clears them after; the engine sets its own (S:3536-3574). The four pre-registered models, rebuilt by script from `ob_dm` (state sets): own DIR + own OUT {3, 7, 11, 15}; own DIR + OR OUT {3, 6, 7, 11, 14, 15}; OR DIR + own OUT {3, 7, 9, 11, 13, 15}; OR + OR {3, 6, 7, 9, 11, 12, 13, 14, 15}. They equal the printed strings (L265).

**Observed (L266), three runs identical: 0001000100011111, states {3, 7, 11, 12, 13, 14, 15} read 1.** It equals none of the four models: it differs from own+own at 12, 13, 14; from own DIR + OR OUT at 6, 12, 13; from OR DIR + own OUT at 9, 12, 14; from OR + OR at 6 and 9 (two states). It is not all zeros or all ones. **Class by the program's rule: OTHER. Re-derived equals the printed (L283).**

**The control that makes "OTHER" meaningful.** OBDC (L267): with P1 in plain Pin Logic (A = its own pad, fast drive), the engine driving nothing, and cog 0 setting DIR high with OUT 0 then OUT 1, the pad read 0 then 1 in all three runs (`01 x 3`): + leg and - leg held (L275, L276). So cog 0's `DIRA` / `OUTA` writes reach the pin, which is what states 12 to 15 (cog 0 alone) need. The engine-alone state reads 1 and the nothing-driven state reads 0 (+ and - legs, L273, L274). No unstable flag.

**What the reading is, as a description (not a pre-registered class).** I formed the following model after reading the string, so it carries no pre-registration: *the selector reads, per cog, that cog's DIR AND that cog's OUT, ORed over the cogs.* In state terms (cd co ed eo = cog 0 DIR, cog 0 OUT, engine DIR, engine OUT): reading = (cd AND co) OR (ed AND eo). Its mask is 0001000100011111 and equals the observed string in all three runs (script `ob2.py`: `observed equal: True`). The discriminating states: state 12 (cog 0 has DIR and OUT, the engine nothing) reads 1, so cog 0's pair alone suffices; state 3 (the engine's pair alone) reads 1; **state 6 (cog 0 OUT, engine DIR) and state 9 (cog 0 DIR, engine OUT) read 0**, so one cog's OUT with another cog's DIR does not count; states 5 and 10 (OUTs of both cogs, or DIRs of both cogs, without a matching pair) read 0.

**Strength.** The pattern itself is the finding: 16 states, 3 runs, identical, with the four pre-registered models excluded (hamming distance 2 to 3 each). The per-cog-AND model is a parameter-free description of that pattern chosen after seeing it, so it is a fit to one 16-bit string, N = 1 pin (P1), 2 cogs (cog 0 and one fresh engine cog; its number is not logged), float drive, Pin Logic, writes by `DIRA.[1]` and `OUTA.[1]` (cog 0) and `DIRC` / `OUTC` (engine). Whether the same holds for other cogs, other pins, the write instructions, or Pin Schmitt in the (d) arrangement is not read. A mechanism is not offered.

### 3.4 What VO-J-176 gets, at its true strength

The register row asks whether a pin's A input on %0100 (`P_OUTBIT_A`, "this pin's OUT bit from cogs", SD:3740) "follow[s] OUT only while the pin's DIR is high", with three discriminating points. Against the register's own wording:

1. **DIR.** Yes, on every pin and configuration read: P1 (Pin Logic float, Pin Logic fast, Pin Schmitt, B selector), P3 (Pin Logic float) and P2 (OBCS, eight static states): the selector read 1 only at (DIR, OUT) = (1, 1), and 0 at (0, 1), settled within 10 microseconds after each change, three runs identical. Point (1) of the register's design is answered: it is not a register loaded only while DIR is high (that model reads 1 at four DIR-low steps; every row reads 0 there). A register that is cleared at DIR low and loaded from OUT while DIR is high is not distinguishable from the AND by this timing. The sequence has no OUT-rising-at-DIR-high arrival (D1H, D1F cover it on P1, section 3.1).
2. **The pad.** No, on P2 with float drive and P0 driving: OBCS followed OUT, not P0's level (point (2), answered; control OBCP read the pad in all eight states).
3. **Another cog.** Yes, and per cog: the OBD pattern is that of a selector that counts both cog 0's and the engine cog's DIR-and-OUT pair, each pair separately (point (3), answered for cog 0 and one engine cog on P1; the four pre-registered models are excluded; the post-hoc description above fits all 16 states).
4. **Not reached.** P0, other groups, the inverted selector, `OUTH` / `OUTL` / `DRVH` / `DRVL`, smart modes (ADC-sampling, counting), cogs other than cog 0 and one fresh cog as the second, a second board. The register row notes that the served pages state no DIR condition for the selector; on this board, for the pins and modes read, the reading has one. Whether that is the chip's rule or a property of this board is not separated (N = 1).

**Relation to the arm TH diagnostic.** TN and D1L read 0 at DIR low and D1H, D1F followed OUT at DIR high (R1, section 5.3), which is what a selector gated by DIR gives; OB is the designed test the lead asked for and agrees with the lead on P1 and P2 for the cases it covers. It does not turn R1 into a cause.

## 4. Arm TH (VO-J-173): third load

**Rows.** PL, TF0, TF1, TN, TNP, PS, PD x 3, PC x 3, CF0, CF1, FN, FNP, D1L, D1H, D1F (L160-L178). The finder rows are now FN and FNP (the renamed SN and SNP): script `rerun2.py` compares all 19 rows with R2's by name (FN with SN, FNP with SNP) and **every row prints identical raw summaries in every run** (U, Dn, ends, band, cross, sum); the identity U + Dn = 8,192 - sum holds on every row and run.

| Item | Re-derived (script `rerun2.py`) | Printed |
|---|---|---|
| Finder + leg FNP | U $A0 (160), Dn $60 (96) exactly, inside, sum 4,096, every run | held (L180) |
| Finder - leg FN | U = Dn = $80 exactly, inside, sum 4,096, every run | held (L181) |
| Bracket PL | U = Dn = 121.00, ends 0/16/16/0, sum 4,320, every run | held (L179) |
| PD + / - legs, PC + / - legs | TF1 8,192; TF0 0; CF1 8,192; CF0 0 | held (L182-L185) |
| PS control | ends 0/16/16/0 | held (L186) |
| **PS** | U 163.00, Dn 88.00, H 75.00 in every run, bands 0/0: **HYSTERESIS** | HYSTERESIS (L187) |
| **PD** | U - level 0 at $40, $80, $C0 in every run (raw 0 sixteenths): **OFFSET-CONSTANT** | OFFSET-CONSTANT (L188) |
| **PC** | the same, row for row: **OFFSET-CONSTANT** | OFFSET-CONSTANT (L189) |
| Diagnostic | TN READS-0, D1L READS-0, D1H FOLLOWS-OUT, D1F FOLLOWS-OUT; header-order reading **R1** | R1 (L194, L195) |

All agree with the printed. **Not VOID.** The first re-run's alternative paths for PS (section 2.5, 2.6 of `BV-15-rerun.md`: the DAC scale, the equal rows as the control, the one-code step of the PD / PC zero) stand unchanged because the raw rows are the same to the sixteenth. In this load the DR rows' slope for P0's 990R DAC is 3,908.9 to 3,909.5 ppm per code (nominal 3,921.6), 0.3 % under nominal, as before; 75 codes = 0.293 of the span. A third load on the same board and wire adds stability, not coverage: three binaries (45,615, 48,103 and 55,603 bytes) give the same raw rows (the first load's finder had failed and its TH rows were withheld, so for the rows that existed then the identity is raw-row identity, not support for a verdict).

## 5. Every other arm, re-derived and compared with the earlier loads

Method: each arm's verdict re-derived from its raw rows by script (`rerun2.py` for DR, DF, DO, AR, ST, TH; the DR / AR pooled ranges by `off.py`); the earlier loads parsed by the same code. "Support" follows the ledger's convention (EF-260): another load of the same arms on the same board and wire is stability across a reload, not new coverage.

### 5.1 DR and DF (EF-253, EF-254)

Ro from Ro / Rl = (fMID - fDN) / fDN (down) and (fUP - fMID) / (1 - fUP) (up), times 1.5 kohm nominal; equal to the printed values to 0.01. Ranges, this load, nominal ohm (deviation from nominal in %):

| Mode | down | up | deviation | class | full scale ppm | band class |
|---|---|---|---|---|---|---|
| 990R | 976.05 to 977.15 | 972.88 to 974.22 | -1.73 to -1.30 | AT-NOMINAL | 999,108 to 999,249 | IN-DS-BAND |
| 600R | 596.73 to 597.31 | 594.68 to 595.29 | -0.89 to -0.45 | AT-NOMINAL | 609,526 to 609,764 | IN-DS-BAND |
| 124R | 124.82 to 125.05 | 124.02 to 124.19 | +0.22 to +1.05 | AT-NOMINAL | 999,906 to 1,000,046 | IN-DS-BAND |
| 75R | 76.21 to 76.70 | 75.94 to 76.08 | +1.26 to +2.27 | AT-NOMINAL | 606,373 to 606,508 | IN-DS-BAND |

**Agrees with L114-L121** (all eight). Legs L111-L113 held. The down Ro against 990R's: 600R 0.6107 to 0.6119, 124R 0.1278 to 0.1280, 75R 0.0780 to 0.0785. Pooled over three loads (script `off.py`): Ro deviation -1.79 % to +2.27 % (EF-253 states -1.5 to +2.0, EF-260 widened the low end to -1.8): **the high end widens to +2.3 %, from 75R's down pull in run 1 (76.70 ohm)**; FS 990R 998,873 to 999,249 (new maximum, +47 ppm above EF-260's), 600R 608,625 to 609,764 (+32 ppm), 124R 999,906 to 1,000,070 and 75R 606,249 to 606,510 unchanged. The 600R full-scale step seen between R1 and R2 (about +0.1 %) persists here (this load matches R2 within 30 ppm, not R1): so it is not a within-load noise, whatever it is.
**Same class as EF-253 and EF-254 in all eight rows.**

### 5.2 DO (EF-252)

d0 = f0(UP) - f0(DN), d2 likewise for P2's own ADC, tolerance |d2| / 10 + 1,000 (L127, L128; verdict L133): d0 393,106 / 393,368 / 393,096; d2 393,560 / 393,534 / 393,477; |d0 - d2| 454 / 166 / 381 against tolerance 40,356 / 40,353 / 40,347; d2 >= 10,000, no split: **SAMPLES-PIN. Agrees with L133** (printed d0 and d2 equal to the unit). Control U0 P0 501,560 to 501,826, P2 502,147 to 502,181, inside 50,000 to 950,000; + leg DOP |d0 - d2| 97, 677, 413 (script) under about 50,000; - leg held (L130-L132). The OFF step reads -262,710 / -262,885 / -262,842 and -G / (V - G) of the run's own start bracket (L126) is -262,710 / -262,885 / -262,843: the same all-zeros identity as EF-252's observation outside the classes, a third time (script `off.py`).
Against the earlier loads: d0 and d2 sit with R2's, not R1's (d0 393,096 to 393,368 against R2 393,086 to 393,276 and R1 393,635 to 393,700), so the R1-to-R2 shift (0.1 to 0.2 %) persisted; pooled ranges d0 393,086 to 393,700, d2 393,290 to 394,224 and |d0 - d2| 14 to 524 are unchanged. **Same class.**

### 5.3 AR (EF-256)

Re-derived with the program's rule (`ar_cls`, S:2754-2791): dA - dB at 150 kohm where dB >= 50,000 ppm, else at 15 kohm: LOADS at all five gains, every run. dA - dB (ppm): 1x 143,670 to 143,772; 3.16x 324,092 to 324,270; 10x 533,293 to 533,401; 31.6x 673,819 to 674,082; 100x (15 kohm drive) 733,302 to 733,518; printed Rx (nominal ohm of P0's drive) 502,707 to 503,382; 158,706 to 158,867; 51,181 to 51,218; 16,407 to 16,429; 23,932 to 23,940. **Agrees with L152-L156.** + leg 148,429 to 148,541 (nominal 150,000, about -1.0 %), held; - leg dA - dB -162 to +45 (within 1,000), held; control dA >= 769,706 and |dA - dA2| <= 277 (limit 1,000) held (L149-L151).
The cross-drive disagreement at 10x and above reproduces: 150 kohm / 15 kohm ratio of run 1 0.840 (10x), 0.524 (31.6x), 0.240 (100x) against 0.840, 0.524, 0.242 (R1) and 0.840, 0.523, 0.240 (R2). Pooled: dA - dB 1x 143,415 to 143,772 (+21), 3.16x 323,840 to 324,270 (+77), 31.6x 673,819 to 674,179 (-131); 10x and 100x unchanged; printed Rx pooled 502,707 to 504,495 (1x), 158,627 to 159,129, 51,141 to 51,286, 16,394 to 16,447, 23,738 to 23,962 (100x: this load matches R2's 23,937 to 23,962, not R1's 23,738 to 23,747: another R1 / R2 split that persisted). **Same class at all five gains.**

### 5.4 ST (EF-257): two conditions in one arm

Capture control: CAP0 edge 1,541, CAP13 1,554, CAPJ 1,542, CAPR 1,541 in all three runs, as in both earlier loads (L201-L204); the borrowed control (SN's controls and lent nulls, L226) held; finder holds, finder late windows, visibility rows and - legs held (L227-L236, L240-L248).

| Row | pre ones | wd | we | S (first off-rail) | class | earlier loads (wd / we) |
|---|---|---|---|---|---|---|
| 10x ODH (L209) | 496 x 3 | 131, 132, 131 | 16, 16, 17 | 321 x 3 | RETURN-WITHIN-W | R1 125 to 126 / 15 to 16; R2 124 to 126 / 15 to 16 |
| 10x ODL (L210) | 0 x 3 | 132 x 3 | 16, 17, 17 | 329 x 3 | RETURN-WITHIN-W | 125 to 126 / 15 to 16 |
| 100x ODH (L217) | 496 x 3 | 153, 152, 152 | 19, 19, 20 | 435, 437, 435 | RETURN-WITHIN-W | R1 152 to 153 / 18 to 20; R2 152 to 154 / 18 to 20 |
| 100x ODL (L218) | 0 x 3 | 155, 156, 155 | 19, 20, 19 | 344 x 3 | RETURN-WITHIN-W | R1 154 to 155 / 18 to 19; R2 155 to 156 / 19 to 20 |

**Agrees with L237, L238, L249, L250** (windows wd 26 to 230, we 4 to 28 in every run). **The 10x rows ran at a different code**: SN now lends 128 at 10x (L99, L200), where the earlier loads lent 127. At 100x both loads used 128. The change shows where it should: the 10x ODN pre-window density (the P2 bitstream at the lent code) is 0.5134 (254 to 255 of 496) against 0.4906 (243 to 244) at code 127, a step of 0.023 per code against the 1,600 counts per code / 65,536 = 0.024 the SN slope predicts (script `xcheck.py`); the 10x windows move with it (wd 131 to 132 against 124 to 126, about 0.5134 x 256 against 0.4906 x 256), and the first off-rail sample S shifts (321 and 329 against 308 to 309 and 343 to 345). So the 10x rows are a **different condition** (the null code the step lands on), not a same-condition repeat; the class is unchanged under both. The 100x rows repeat the earlier condition and stay inside EF-257's ranges (wd 152 to 156, we 18 to 20). EF-257's title names the lent codes (127 at 10x, 128 at 100x): a new entry for this load names 128 at both.

## 6. Replication, every arm's class against the earlier runs

| Arm | Earlier loads | This load | Same class? | Note |
|---|---|---|---|---|
| SN P2 | EF-255 (raw): NULL-FITS-RECIPROCAL-GAIN, spread 1.44 to 1.50 | NULL-FIXED, 0.0625 (calibrated) | **no: a different definition** | the raw nulls repeat (raw spread 1.43 printed, L96); the post-hoc recomputation of R1 and R2 gave 0.09 to 0.16 |
| SN P0 | EF-255 (raw): NULL-FITS-RECIPROCAL-GAIN, spread 1.88 to 2.00 | NULL-FIXED, 0.69 to 0.81 | **no: a different definition** | post-hoc 0.57 to 0.78; raw spread 2.06 to 2.12 here |
| DR x 4 | AT-NOMINAL x 4 (EF-253, EF-260) | AT-NOMINAL x 4 | yes | high end widens to +2.3 % |
| DF x 4 | IN-DS-BAND x 4 (EF-254, EF-260) | IN-DS-BAND x 4 | yes | 990R and 600R maxima widen |
| DO | SAMPLES-PIN (EF-252, EF-260) | SAMPLES-PIN | yes | with R2, not R1; OFF identity again |
| AR x 5 | LOADS x 5 (EF-256, EF-260) | LOADS x 5 | yes | three ranges widen; the 10x and above cross-drive disagreement reproduces |
| PS | HYSTERESIS 75 codes (EF-258) | HYSTERESIS 75.00 | yes | identical rows, three loads |
| PD, PC | OFFSET-CONSTANT, U - level 0 (EF-259) | OFFSET-CONSTANT, 0 | yes | identical rows |
| TH diagnostic | R1 (not filed) | R1 | yes | OB (section 3) is the designed test |
| ST x 4 | RETURN-WITHIN-W x 4 (EF-257, EF-260) | RETURN-WITHIN-W x 4 | yes | 10x at lent code 128, not 127 |

## 7. Summary table

"Same as earlier" compares the class of the re-derived verdict with the earlier loads' (EF-252 to EF-260; "none (new)" for arm OB).

| Arm | Verdict (re-derived) | Agrees with printed | VOID | VO row | Same as earlier |
|---|---|---|---|---|---|
| SN P2 | NULL-FIXED (calibrated nulls 127.50 to 127.56, spread 0.0625 code x 3) | yes | no | VO-J-169 | no: new definition (EF-255's raw class does not carry) |
| SN P0 | NULL-FIXED (127.56 to 128.38, spread 0.69 to 0.81 code; reciprocal-fit residual also under 0.5) | yes | no | VO-J-169 | no: new definition |
| DR 990R / 600R / 124R / 75R | AT-NOMINAL x 4 (-1.7 to +2.3 %) | yes | no | VO-J-170 | yes |
| DF 990R / 600R / 124R / 75R | IN-DS-BAND x 4 | yes | no | VO-J-170 | yes |
| DO | SAMPLES-PIN (d0 393,096 to 393,368, d2 393,477 to 393,560 ppm) | yes | no | VO-J-171 | yes |
| AR 1x / 3.16x / 10x / 31.6x / 100x | LOADS x 5 (Rx 502.7 k / 158.7 k / 51.2 k / 16.4 k / 23.9 k from the 15 k drive) | yes | no | VO-J-172 | yes |
| PS | HYSTERESIS (U 163, Dn 88, H 75 codes, 3 of 3 runs, 3 loads) | yes | no | VO-J-173 | yes |
| PD | OFFSET-CONSTANT (U - level 0 at $40, $80, $C0) | yes | no | VO-J-173 | yes |
| PC | OFFSET-CONSTANT (the same numbers) | yes | no | VO-J-173 | yes |
| TH diagnostic | R1 (printed, gates nothing) | yes | no | VO-J-173 (printed) | yes |
| ST 10x ODH / ODL | RETURN-WITHIN-W (wd 131 to 132, we 16 to 17) | yes | no | VO-J-174 | yes (class); **at lent code 128, not 127** |
| ST 100x ODH / ODL | RETURN-WITHIN-W (wd 152 to 156, we 19 to 20) | yes | no | VO-J-174 | yes |
| OB OBL1 | LIVE-DIR-GATED (01010001000 x 3) | yes | no | VO-J-176 | none (new) |
| OB OBL3 | LIVE-DIR-GATED | yes | no | VO-J-176 | none (new) |
| OB OBF1 | LIVE-DIR-GATED | yes | no | VO-J-176 | none (new) |
| OB OBS1 | LIVE-DIR-GATED | yes | no | VO-J-176 | none (new) |
| OB OBB1 | LIVE-DIR-GATED (B selector) | yes | no | VO-J-176 | none (new) |
| OB (c) | READS-OUT-NOT-PAD, GATED-BY-DIR (00000011 x 3; control OBCP 01010101) | yes | no | VO-J-176 | none (new) |
| OB (d) | OTHER (0001000100011111 x 3; per-cog AND, ORed over cogs, matches; control OBDC 01 x 3) | yes | no | VO-J-176 | none (new) |

**VOID list: none.** Every printed verdict equals my re-derivation.

## 8. EF candidates (one-line claims; none filed)

1. **EF-NNN (supersedes EF-255).** With the null defined at each pin's calibrated midspan, P2's ADC null was 127.50 to 127.56 code at all five gains (spread 0.0625) and P0's rose from 127.56 to 127.69 at 1x to 128.38 at 31.6x and 100x (0.69 to 0.81 code), both NULL-FIXED, 3 of 3 runs; EF-255's 1.4 to 2 code rise was mostly the 32,768 reference (draft in section 2.5).
2. **EF-NNN+1 (OB sequence).** On P1 (Pin Logic with float and fast drive, Pin Schmitt, B selector) and P3 (Pin Logic, float drive), the own-OUT selector %0100 read 1 only at (DIR, OUT) = (1, 1) within 10 microseconds of each change and 0 at (0, 1), through an 11-step DIR / OUT sequence, identically in 3 of 3 runs on all five rows; the register-loaded-at-DIR-high and OUT-alone models are each excluded.
3. **EF-NNN+2 (OB pad).** With P2 on float drive and P0 driving the pad opposite to P2's OUT, P2's own-OUT selector read DIR AND OUT in all eight states and not P0's level, which the control (A = own pad) read in all eight, in 3 of 3 runs. (Candidates 2 and 3 can share an entry: same arm, same engine, same confidence.)
4. **EF-NNN+3 (OB cogs, lower confidence).** On P1 with cog 0 and one engine cog each setting their own DIR and OUT, the own-OUT selector read 1 in states {3, 7, 11, 12, 13, 14, 15} of 16, in 3 of 3 runs, which none of the four pre-registered own-or-OR models gives; the pattern equals "each cog's DIR AND OUT, ORed over the cogs", a model formed after the reading, with a control that cog 0's writes reach the pin (OBDC 01 x 3). Separate entry because the model is post hoc and two cogs on one pin.
5. **EF-NNN+4 (third load, extends EF-252 to EF-254, EF-256 to EF-259).** The third load repeated every class of DO, DR, DF, AR, PS, PD, PC and ST, with the TH rows identical to the sixteenth in three loads and three binaries; ranges widen (DR high end to +2.3 %, DF 990R and 600R maxima, AR dA - dB at 1x, 3.16x, 31.6x) and the R1-to-R2 shifts in DO d0, 600R full scale and AR 100x persisted in this load; ST's 10x rows ran at lent code 128, not 127 (a different condition).

## 9. Not checked, deviations

- **Not independently re-derivable from the log:** the SN ADC GND - legs (their scans are not printed); the 15 SN rows' brackets other than row 0 (printed as `brackets yes`, though the `SN midspan` lines now print G and V at both ends of every row, which I used); the DR / AR brackets of rows other than the first (`brackets yes`); XFI poll bits beyond `xfi 1`. I trust the program's printed `held` for these.
- **Binary:** not rebuilt; size, mtime and SHA-256 above; the log carries no hash. The `pnut-ts` version of this build is in `run-summary.md` (not re-read here).
- **Operator facts** (the board is a P2-EC, Rev C, the same wire, P1 and P3 unwired, no reseating) are from the dispatch and the program header, not the log.
- **`git diff 8986c5e37 f47e9e69` of the program** was not re-read: the rig review's account of rounds 9, 11 and 12 and the program text itself are what I read. Round 12's reviewer diffed the OBDC addition.
- **Section 3.3's model** is formed after reading the data; it is a description of a 16-bit string, not a pre-registered class, and the cog number of the engine is not logged.
- **Order of arrival.** I claim OUT-rising-at-DIR-high is covered by TH's D1H and D1F on P1 only; I did not check that arm TH's engine path reaches the pin the same way the OB engine does (it uses `OUTNC` by the finder's own path).
- **SN pivot assumption and ladder DNL** (sections 2.1, 2.4) are named, not tested; no leg varies them. The cause of P0's rise is not offered.
- **Not the same as independent replication.** Section 5 and 6's "support" is a third load on the same board and wire, three binaries, over about 2 hours (16:05, 16:38, 18:09); it tests reproducibility across a reload, not other boards, wires, VIO or temperature.
- **Scripts** (read-only; in `/tmp/claude-1000/s/525132025012/scratchpad/r2a/`; they are not filed in the campaign folder): `rerun2.py` (integrity, TH rows and verdicts, DR, DF, DO, AR, ST for the three logs; `python3 -I rerun2.py <new> <R1> <R2>`), `sn2.py` (arm SN; `python3 -I sn2.py <new> <R1> <R2> <sn_cal.py>`, running `/tmp/claude-1000/s/525132025012/scratchpad/ref/sn_cal.py` on R1 and R2), `ob2.py` (arm OB; `python3 -I ob2.py <new>`), `xcheck.py` (the DR 124R against SN cross-check and the ST density step; `python3 -I xcheck.py <new> <R2>`), `off.py` (the OFF identity and the pooled DR / AR ranges; `python3 -I off.py <new> <R1> <R2>`).
- **Process:** I ran no project gate and built nothing. I wrote this file only (and the five scripts in the scratchpad); no ledger, register, EF-INDEX, VO row, YAML, test source, log or binary was touched, and nothing was staged or committed. The EF drafts are not filed.
