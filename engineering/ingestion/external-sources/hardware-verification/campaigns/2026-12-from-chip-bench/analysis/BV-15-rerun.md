# BV-15 pad-analog-jumpered re-run (arm TH finder fixed): first-reader analysis (2026-12-15)

First reader of the re-run. Method (AUTHORITATIVE-SOURCES §1.5.3, plan §6): the suite gate, the log's integrity and every control and leg first; then each arm's verdict re-derived from the raw values the program prints, and only then compared with the program's printed VERDICT line and with run 1. Every figure below was recomputed by script from the printed integers (`recompute` scripts named in §7; run 1's log was parsed by the same code, so the two runs are compared like for like). The program's `VERDICT` lines were in view when I read the log (I read it whole), so the derivation is independent in arithmetic, not in order of reading. I also read the first reader's file of run 1 (`BV-15.md`) and the ledger entries EF-252 to EF-257; of the second reader's file I looked at the arm TH section only.

Log (cited `L<n>`, the file's own line numbers): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-163856.log` (239 lines in the file, 2026-12-15 16:38:56).
Run 1 log (cited `R1:L<n>`): `.../bench/logs/headless_261215-160516.log` (16:05:16), the run the re-run answers.
Program (cited `S<n>`): `.../campaigns/2026-12-from-chip-bench/tests/test-bv-15-pad-analog-jumpered.spin2` (4,096 lines), last commit touching it `8986c5e37` (2026-12-15 16:36:44); `git status` of the `tests/` folder is clean, so the working tree equals that commit.
Run sheet `RUN-SHEET-RERUN.md`; rig review `rig-review/BV-15.md` round 8 (the re-run fix, read in full); run summary `bench/run-summary.md:244-273`.
Registers: VO-J-169 (SN), -170 (DR/DF), -171 (DO), -172 (AR), -173 (PS/PD/PC), -174 (ST); VO-J-173 is the register row of the arm this re-run answers.
Ledger entries compared: EF-252 (DO), EF-253 (DR), EF-254 (DF), EF-255 (SN), EF-256 (AR), EF-257 (ST), `P2-EMPIRICAL-FINDINGS.md:4222-4343`.

## 0. Binary, board, run

| Item | Value |
|---|---|
| Run | Group B re-run, one bare wire P0-P2, headless runner, manifest `manifest-rerun-b.txt` line 16, 2026-12-15 16:38:55 (`run-summary.md:244-271`; log L1, L8-L11); `pnut-term-ts` v1.1.4 (L2); `pnut-ts` v1.55.13 (`run-summary.md:249`); PropPlug `P6yh4spg` (L10) |
| Binary | `build/test-bv-15-pad-analog-jumpered.bin`, **48,103 bytes** (`run-summary.md:267`). Container file `bench/build/test-bv-15-pad-analog-jumpered.bin`: 48,103 bytes, mtime Dec 15 16:38, SHA-256 `525c3dd432f1feefcd827fa40e0480695556aaf01243d148ce1497eb2b3b4b4a` (computed here). The log carries no hash; the tie is name, size and mtime. I did not rebuild it. Run 1's binary was 45,615 bytes, so this is a different binary (the rig review gives the reviewed copy as 48,091 bytes and the final file as 48,103, the R1 wording). |
| Board | P2 Edge/Eval board, Rev C silicon, N = 1, the wire P0-P2 and nothing else on P0 to P15 (P1 and P3 unwired): from the dispatch and the program header (S:145-147), not from the log. Same board and wire as run 1 per the dispatch; whether the wire was reseated between the loads is not recorded. VIO not measured. 200 MHz from the 20 MHz crystal. |
| Download and end | download completed (L18); `=== END ===` L234 (L235 the runner's detection); exit 0, END found, PASS (`run-summary.md:271`, "0 line(s) failed") |
| Words | "equal to the hand-decoded words: yes" (L38). The three words new to this run, decoded by eye against SD:3731-3742: A OUT `$4000_0000` (AAAA %0100 = this pin's OUT bit), A OUT float `$4000_3F00` (HHH and LLL both %111 = float, M[5:0] at word bits 13:8), A -1 `$7000_0000` (AAAA %0111 = relative -1 pin's read state): equal. |
| Compare with | the program change is `git diff 9b8c24a16 8986c5e37`: the header RE-RUN FIX block, the finder's rows SN, SNP, D1L, D1H, D1F, the engine's `e_po` (pin whose OUT each step sets: pin b, or pin c under `O_OPC`), `dg_class` / `dg_report`, and the printed-line text. Every other arm's code, and the engine's path for the PS, PD, PC, PL, TF and CF rows (`e_po` = pin b there, as `e_pb` was), is unchanged. |

### 0.1 Log integrity (the LOG TAIL LOST test, S:478-481)

- The closing line is `--- end of report: 212 lines above ---` (L233), present and whole.
- The report runs from the `=== BV-15 ...` title line (L21) to the line before the closing line (L232): 232 - 21 + 1 = **212 lines**. N = 212 equals the count (script: claimed 212, counted 212). **Not LOG TAIL LOST.** The program's own estimate was 212 (204 plus the 8 lines the fix adds, S:541-542): equal. (The first reader of run 1 cited the earlier numbering of these header lines; they have moved by the 43 lines of the RE-RUN FIX block and its neighbours.)
- Timestamps rise monotonically L21-L234; no report line is repeated; `grep -c "CUT]"` = 0, so no line reached LINE_MAX and none ends in `[CUT]`.
- The report spans 16:38:57.791 to 16:39:02.692, 4.9 s, under the 30 s hang limit and near the program's own "about 5 s" estimate.
- **Build size equals 48,103** (`run-summary.md:267`; the container file's size is the same).
- Every `WIRE` line, arm header, control, leg and VERDICT line the ARM TABLE (S:487-510) names is present, plus the new TH lines (SN, SNP, D1L, D1H, D1F rows L153-L157; DIAGNOSTIC L173-L174).
- No `FAILED`, `NO VERDICT`, `INCONCLUSIVE`, `NOT FOUND`, `RIG FAIL` or `NOT RUN` outside the pre-registration text (L24-L36) and no meter timeout (`timeouts` is 0 on every bracket line: no `timeouts [1-9]`).

### 0.2 The suite gate and the 13 wire checks

All 13 checks read `3/3/3 0/0/0 3/3/3 0/0/0 | 3/3/3 0/0/0 3/3/3 0/0/0 -> FOUND (want 3 0 3 0 | 3 0 3 0)` (`grep -c` = 13): before any arm L39; SN L41, L42; DR L80, L81; DO L103, L104; AR L115, L116; TH L137, L138; ST L177, L178 (1 + 6 x 2). `WIRE GATE: PASSED` (L232). As in run 1 the gate speaks for the P0-P2 wire only; arm TH's own legs are in section 2.

## 1. Summary

See section 5 (the table) for the per-arm verdicts. In one paragraph: every arm's re-derived verdict equals the printed one; **no arm is VOID**; the five arms that ran in run 1 give the same class in every row as run 1; arm TH now has verdicts (PS HYSTERESIS, PD OFFSET-CONSTANT, PC OFFSET-CONSTANT) because the new finder legs held; the own-OUT diagnostic reads R1 (a lead, section 3); the PD / PC exact zero is quantisation at the sweep's one-code step, not sub-code precision (section 2.6).

## 2. Arm TH, pad input thresholds (VO-J-173)

**Inputs read.** Header L136; wires L137-L138; sweep rows L139-L157; bracket and legs L158-L165; verdicts L166-L168; sub-readings L169-L172; diagnostic L173-L174; values line L175. Program: design S:316-362; RE-RUN FIX S:65-106; `arm_th` S:3046-3177; reduction `sw_an` S:2788-2845; `inside` S:2857; `band_ok` S:2867; `th_offset` S:2944-3014; engine `p_sw` and `sw_step` S:3923-3958; `ln_q` S:1371-1386.

**How a row reads.** Per run, per half, the engine sums P2's 16 reads at each of 256 steps; `sw_an` stores `U16 = 256 x 16 - (rising sum)` and `D16 = 256 x 16 - (falling sum)` (units of 1/16 code), and the printed `sum` is rising plus falling. So U + Dn (in 1/16) = 8,192 - sum, an identity the script checks on every printed row of both logs: it holds on all 19 rows here (every run) and all 14 rows of run 1. A step that reads 1 to 15 of 16 is a "band" step; `band 0/0` on every row here means every one of the 512 x 3 steps of every row read 0 or 16 of 16, so U and Dn are whole numbers of codes, set by one clean 0 to 16 change in each half (`cross 1/1`).

### 2.1 The new finder legs SN and SNP, from their raw values

Pre-registered (S:337-340, 3114-3117): + leg SNP reads U = $A0 (160), Dn = $60 (96) exactly and inside; - leg SN reads U = Dn = $80 (128) exactly and inside; every run. Expected sums from the stand-in's definition (P1's OUT = code >= K; U = K; Dn = K for the falling half): SN (128 + 128) x 16 = 4,096; SNP (96 + 160) x 16 = 4,096 (rising: high from code 160, 96 codes; falling: high while the code is at least 96, 160 codes).

| Row (log line) | Run | U | Dn | ends (0 / 16 / 16 / 0) | band | cross | sum | expected sum | Held |
|---|---|---|---|---|---|---|---|---|---|
| SN P2 A = P1, K $80 (L153) | 1, 2, 3 | 128.00 | 128.00 | 0/16/16/0 | 0/0 | 1/1 | 4,096 | 4,096 | yes |
| SNP K $A0 up / $60 down (L154) | 1, 2, 3 | 160.00 | 96.00 | 0/16/16/0 | 0/0 | 1/1 | 4,096 | 4,096 | yes |

Both legs equal their pre-registered values to the 1/16 code in all three runs (script: `finder + leg ... True`, `finder - leg ... True`; printed `held` L159, L160). The + leg resolves a known hysteresis of 64 codes exactly, in both directions of the sweep, which also shows the reduction labels the rising and falling halves the right way round (an asymmetric K that came out swapped would print U 96, Dn 160).

**What these legs do and do not show.** They are digital: P1 (no wire) drives a pad in Pin Logic, DIR high, fast drive, its OUT set by the same `OUTNC` at each step to code >= K, and P2 (DIR low, Pin Logic) reads P1's read state through A = relative -1 (SD:3743). U = K exactly is therefore what any intact path gives: it shows the sweep loop, the `OUTNC` addressing of P1 (the `e_po` change), the A = -1 selector at DIR low, the 16 TESTP reads at 22-clock spacing and the reduction all work and agree with a threshold known by construction. They do not exercise the P0 DAC, the wire, P2's own pad or its comparators (the program says so itself, S:359-362, "not excluded"). That the A = -1 selector delivered P1's pad to P2 at DIR low is also relevant to section 3.

### 2.2 The other legs and the control

| Leg / control (log line) | Raw rows | Re-derived | Held |
|---|---|---|---|
| BRACKET PL (L158) | PL: U = Dn = 121.00, ends 0/16/16/0, sum 4,320 = (135 + 135) x 16, all runs (L139) | Pin Logic reads 0 at code 0 and 16 at code 255 in both halves, every run; U = Dn = 121 = 474 per mille of VIO nominal, inside the DS:2163 band (codes 77 to 178) (L172) | yes |
| PD + leg (L161) | TF1 (P0 at $FF, Pin > $80): sum 8,192 = 512 x 16 (L141) | 16 of 16 at all 512 steps | yes |
| PD - leg (L162) | TF0 (P0 at $00): sum 0 (L140) | 0 at all 512 steps | yes |
| PC + leg (L163) | CF1: sum 8,192 (L152) | 16 of 16 at all 512 steps | yes |
| PC - leg (L164) | CF0: sum 0 (L151) | 0 at all 512 steps | yes |
| PS control (L165) | PS: ends 0/16/16/0 (L144) | reads 0 at code 0 and 16 at code 255, both halves, every run | yes |
| Rows ran, bands | PD and PC rising bands 0 at all three levels, no half outside | `nb` = 0 <= 2, no `td_out` mask | yes |

PS, PD and PC each require the bracket, both finder legs, their own legs and (PD, PC) that their rows ran (S:3126-3168). All held, so the three verdicts are printed (not NO VERDICT).

### 2.3 PS, PD and PC re-derived from the raw rows

**PS (Pin Schmitt, `P_SCHMITT_A`, DIR low).** Raw (L144), every run: U 163.00, Dn 88.00, ends 0/16/16/0, band 0/0, cross 1/1, sum 4,176 = (93 + 168) x 16 (rising: high from 163, 93 codes; falling: high while the code is at least 88, 168 codes). H = U - Dn = 163 - 88 = **75.00 codes** (1,200 sixteenths) in each of three runs, against the class boundary H >= 2 (S:335) and the band rule (bands sum to 0, the limit is 2): **HYSTERESIS**. NO-HYSTERESIS (-2 < H < 2) and OTHER (H <= -2) are excluded by 73 codes. **Agrees with L166** (U 163.00 Dn 88.00 H 75.00 in each run).

**PD (Pin > D, `P_LEVEL_A`, D in M[7:0], DIR low).** Raw (L145-L147), every run: D = $40: U = Dn = 64.00, sum 6,144 = 2 x 192 x 16; D = $80: 128.00, sum 4,096 = 2 x 128 x 16; D = $C0: 192.00, sum 2,048 = 2 x 64 x 16. All ends 0/16/16/0, band 0/0. U - level = 64 - 64, 128 - 128, 192 - 192 = 0 (raw 0 sixteenths at every level, every run); spread (max - min over the three levels) = 0 against the boundary 2 codes; no half outside the sweep (no TRIP-OUTSIDE-SWEEP), bands 0 (no INCONCLUSIVE): **OFFSET-CONSTANT**. OFFSET-VARIES (> 2) is excluded. **Agrees with L167.**

**PC (Pin > Adj against P3's 990 ohm DAC at R, `P_COMPARE_AB`, DIR low).** Raw (L148-L150): the same numbers, row for row: R = $40, $80, $C0 give U = Dn = 64.00, 128.00, 192.00 with sums 6,144, 4,096, 2,048, every run. U - level = 0 at every level and run, spread 0: **OFFSET-CONSTANT. Agrees with L168.**

**The sub-readings.** PD's H(D) = 0.00 at all three D (L169-L171): no rising-against-falling difference at 1-code resolution. PL's H = 0 too.

### 2.4 The raw TH rows equal run 1's withheld rows

Every row that existed in run 1 (PL, TF0, TF1, PS, PD x 3, PC x 3, CF0, CF1) prints identical raw summaries here in all three runs (U, Dn, ends, band, cross, sum: script `identical raw summary all runs: True` for all 12). Run 1 withheld them; they are not a finding there. What the identity says: the P0-to-P2 sweep reads are reproducible across a reload and a different binary to the one-code step. What it does not say: that run 1's rows were valid (its finder had failed); this run's validity rests on this run's legs.

### 2.5 PS: H = 75 codes in the program's units, and at what confidence

The program's unit is a DAC code of P0's 990 ohm DAC, "VIO / 255 nominal per code" (L175; S:3177). So H = 75 / 255 = **0.294 of VIO nominal**, and U = 163 / 255 = 0.639, Dn = 88 / 255 = 0.345 of VIO nominal.

Two checks on the code-to-fraction map from this run's own DR rows (L83, P0's DAC read by P2's 1x ADC, as fractions of P2's GIO..VIO span): the span from code 0 to code 255 reads (999,155 - 2,463) / 255 = 3,908.6 ppm per code in run 1 (3,908.6 to 3,908.7 in all three), against the nominal 1,000,000 / 255 = 3,921.6, 0.33 % lower; the middle code ($80) reads 0.09 to 0.14 code below the straight line between the ends. With that slope 75 codes = 293,145 ppm of the span = **0.293**. The two maps give 0.2931 and 0.2941.

- **Resolution.** Band 0/0: each trip is resolved to one step. U = 163 means code 162 read low and code 163 read high (a trip in (162, 163]); Dn = 88 means 87 read low and 88 high on the way down. So H is in (74, 76) codes, 0.289 to 0.298 of VIO nominal using the extreme of both maps.
- **Repeatability.** U and Dn are identical to the sixteenth in 3 of 3 runs here and in the 3 withheld runs of run 1: the stability of one condition on one board, not independent repeats.
- **Why it is not a sweep artefact.** A settling lag or any direction-dependent shift in the path (P0's DAC, the wire, P2's pad, the 2,000-clock settle) would raise U and lower Dn by the same amount in every mode that uses the same sweep. On the same sweep, same engine and same reduction, Pin Logic reads U = Dn = 121 (L139) and Pin > D and Pin > Adj read U = Dn at all six levels (L145-L150). Those rows bracket PS's trips ($40 to $C0 contains 88 and 163). So the direction dependence belongs to the Schmitt mode, at this resolution. This is an argument from equal rows, not a leg: it is the strongest control the arm has for PS, and the program's own legs do not state it.
- **Confidence.** The class (H >= 2) is firm: 73 codes of margin, the finder legs resolved a known H of 64 exactly on the same reduction, the control rows show no sweep direction effect, three runs agree to the sixteenth. The size, 0.29 of VIO nominal (0.289 to 0.298 allowing one code at each trip and both code-to-fraction maps), rests on a DAC whose linearity and offset are unstated (the program prints codes for that reason, L175) and on two points of check (code 0 and 255 slope, code 128). N = 1 board, Rev C, P2's pad only, Pin Schmitt in DIR low, 200 MHz, VIO not measured, no absolute volts.
- **Routes to the verdict for another reason.** (1) A dwell artefact: excluded as above (PL / PD / PC H = 0). (2) The second half starting in a different smart-pin state than the first: the engine rewrites P2's word at the half turn (S:3933) at code 255, where P2 reads high in every row; a reset at 255 could not move a trip lying at 88 or 163. (3) A threshold that moved over the run (temperature or supply drift): it would show as a drift in PL, PD, PC between their rising and falling halves too; none (U = Dn exactly). (4) A pad that holds charge: the sweep steps one code per 10 microseconds in both directions; the rows above would show it. (5) P2's DIR low and the output field: not varied. None of these is a reading this arm measured; I name them so the class is not read as "the Schmitt trigger has 75 codes of hysteresis under all conditions".

### 2.6 PD and PC print `U - level 0.00` at every level in every run: exact equality, truncation or by construction?

The printed value is in no way hiding a small non-zero number, and it is not a quantity that cannot differ by arithmetic. It is an **exact equality of two whole numbers of codes at the sweep's one-code step**, which says less than "0.00" suggests.

1. **Not truncation.** `ln_q` (S:1371-1386) prints a value held in 1/16 code with two decimals computed as `(q16 // 16) x 100 / 16`: one sixteenth prints `.06`, and a negative value prints a leading `-`. A printed `0.00` is therefore raw 0 sixteenths exactly. The script confirms from the printed sums, not the printed hundredths: with band 0/0 every step reads 0 or 16, so each half's sum is a multiple of 16 (whole codes); the sums 6,144 / 4,096 / 2,048 equal 2 x (256 - D) x 16 for D = $40, $80, $C0, and U = Dn is printed at 64.00 / 128.00 / 192.00. U - level = 0 sixteenths and Dn - level = 0 sixteenths: 2 modes x 3 levels x 3 runs = 18 values of each, all zero (script: spread 0 in every run of both modes).
2. **Not by arithmetic construction.** U is computed from P2's own reads of the comparator output, not from the level the program passes (th_offset, S:2977 subtracts `th_lvl(i) x 16` from `sv(.., SV_U)`). The same arithmetic returns non-zero where the chip does: PL U = 121, PS U = 163 and Dn = 88 (H = 75), TNP U = 256. D enters only P2's word (`W_LVL | D << 8`, S:3077), and the three levels give three different U that track D: the comparator is read at the level it is given. Run 1's withheld values for these rows were identical, so the print is not an artefact of this build.
3. **Not "both sides from one ladder".** The sweeping side is P0's 990 ohm DAC (a different pin from the reader). The reference is, in PD, the level D generated on P2's own pin (DS:112, "8-bit-level-comparator input modes"; DS:1120), and in PC the pad of P3's DAC at R (HM:745, the partner pin). Three physical ladders (P0's, P2's, P3's) are compared in codes. What is true is that they are the same design on one supply group (P0-P3 share one VIO group), so matched codes mean matched voltages to within the step, and a common supply error cancels. That is a design match, not an identity of the quantity.
4. **What an exact zero does resolve.** The trip lies within the one step that U sits on: U = D means code D - 1 read low in every run and code D read high, so the trip (in codes of P0's ladder) is in (D - 1, D]; the same on the falling half. The offset, in the program's definition (U - level), is therefore in (-1, 0] code at each of the six cases. A strictly-greater-than comparator with perfectly matched ladders and no offset is undefined at the equal code; the reading at the equal code was high 16 of 16 in every run, so either the case reads high or the pad is higher by a sub-code amount. The sweep cannot tell which, and cannot say whether the comparator has any offset of order a tenth of a code.
5. **Rising and falling agree (U = Dn).** If P0's pad lagged its DAC word by even a fraction of a step, U would exceed the level and Dn fall below it by the same amount; both are exactly the level. So a lag does not combine with an offset to produce zero: U - level = offset + lag and Dn - level = offset - lag, both 0, gives lag 0 and offset 0 at this resolution, not a cancellation.
6. **Routes by which OFFSET-CONSTANT could be reached for a reason other than "the trip offset is constant":**
   - **The class boundary is 2 codes (S:755, S:2987).** A trip offset that varied by up to 2 codes between levels would also read OFFSET-CONSTANT; the data are tighter than the class (spread 0 sixteenths), but "constant" in the verdict means "within 2 codes", and what the data show is "within one step".
   - **Quantisation (4 above).** Three offsets inside (-1, 0] all print 0.
   - **Matched ladders hide a common shape.** Any integral or differential non-linearity shared by P0's, P2's and P3's ladders cancels in a code-to-code comparison, so U = D does not show either ladder equals the ideal, only that they agree with each other. For PC the "offset" lumps P0's ladder mismatch with P3's, and the comparator's own offset; for PD it lumps P0's with P2's level. A ladder-mismatch term and a comparator offset can cancel, and a zero at three levels does not separate them. SN's own sub-reading (the P0 and P2 ladders read through each other's ADC, 0.19 to 0.88 code, L77) shows ladder-to-ladder differences of the order of a fraction of a code exist on this board; PD / PC could not show them.
   - **Only three mid-scale levels.** D and R at 25, 50 and 75 % of the range; trips near the rails and between these are not read; "constant" is over three points.
   - **A common gain error cancels.** P0, P2 and P3 share VIO and GIO of one group; a ratiometric error is common to all three ladders.
   - **An index shift in the engine would shift every row equally.** The DAC word and `OUTNC` are written in the same step before the settle (S:3946-3948) and the finder legs hold the `OUTNC`-to-read alignment, but the DAC-write-to-read alignment has no leg of its own. A one-code shift would print `U - level = +1` (or -1) in PD and PC, and in PL the printed U would sit one code from the sum; neither is seen, so an engine shift is excluded unless a real offset of the opposite sign cancels it exactly at all three levels in both modes, which is the same cancellation as above.
   - **The reader reads the comparator.** Not the pad logic: PD's U moves with D (64, 128, 192) while PL (the pad's logic threshold) is 121.
7. **What would be needed to turn "within one step" into a number.** A step finer than one code on the swept side, levels near the rails as well as the three mid-scale ones, and a deliberately known offset as a + leg that shows the sweep resolves an offset of the size it is meant to resolve (a 1.5 kohm pull-up moves the SN null by about 10 codes, S:234-237, so a smaller known shift would have to be made). None is in this program: its D2 for the finder is digital only (S:342).

### 2.7 Disposition of arm TH

PS, PD and PC verdicts are printed and re-derived equal. No leg failed; **TH is not VOID in this run.** Three limits are carried into sections 6 and 7: the PD / PC result is "within one code step", the sweep reader's own analog path has no leg of its own (the finder is digital), and the finder's U = K shows reduction and addressing only.

## 3. The diagnostic (L173 and its rows)

Rows (L142-L143, L155-L157). The program reads them with `dg_class` (S:2711-2736): FOLLOWS-OUT = inside and U = Dn = $80 exactly; READS-0 = sum 0; READS-1 = sum 8,192; OTHER; SPLIT if runs differ.

| Row | What it is | Raw (every run) | Re-derived class | Printed (L173) |
|---|---|---|---|---|
| TN (L142) | P2, A = own OUT bit, DIR low, K $80; P0's DAC sweeps the wire to P2's pad | U 256.00 Dn 256.00, ends 0/0/0/0, sum 0 | READS-0 | READS-0 |
| TNP (L143) | as TN, K $A0 up / $60 down | the same, sum 0 | READS-0 (read by no reading) | not in L173 |
| D1L (L155) | P1, A = own OUT bit, DIR low, K $80; P1 unwired | U 256.00 Dn 256.00, ends 0/0/0/0, sum 0 | READS-0 | READS-0 |
| D1H (L156) | P1, A = own OUT bit, DIR high, fast drive, K $80 | U = Dn = 128.00, ends 0/16/16/0, band 0/0, sum 4,096 | FOLLOWS-OUT | FOLLOWS-OUT |
| D1F (L157) | P1, A = own OUT bit, DIR high, float drive (pad not driven, DS:1147), K $80 | U = Dn = 128.00, ends 0/16/16/0, sum 4,096 | FOLLOWS-OUT | FOLLOWS-OUT |

The class values are the same in all three runs of every row (no SPLIT). `sum 0` means 0 of 16 at all 512 steps; `sum 4,096` with U = Dn = 128 means 0 below code 128 and 16 from code 128, both ways.

**Which reading follows, by the header's order (S:92-104; decided in this order):** R4 (TN FOLLOWS-OUT): no, TN is READS-0. R6 (TN neither FOLLOWS-OUT nor READS-0): no. R5 (TN READS-0, D1L FOLLOWS-OUT): no, D1L is READS-0. R6 (D1L neither FOLLOWS-OUT nor READS-0): no. **R1 (TN and D1L READS-0; D1H and D1F FOLLOWS-OUT): yes.** (The script walks the same order and prints `header-order reading: R1`.) **Agrees with the printed reading (L174):**

> `DIAGNOSTIC reading: R1 the selector read 0 at DIR low (P2, P1) and followed OUT at DIR high (P1), fast or float drive, the same OUTNC writing OUT on every row; one board, a lead, not a cause`

**State as a lead, as pre-registered, not as a finding.** On this board, with P1 and P2 in Pin Logic and the A selector on this pin's OUT bit (SD:3740), P2 and P1 read 0 at every step while DIR was low, and P1 read the OUT bit it was written (a step at code 128) while DIR was high, with its pad driven fast or not driven. One board (N = 1, Rev C), two pins (P1, P2) of one VIO group, Pin Logic only, K = $80 only, the write by `OUTNC` only, DIR constant within each row, three runs each. R1 is a lead for a program that asks the question; it is not a cause, not a mechanism, and this arm's PS, PD and PC verdicts do not rest on it (no verdict reads it, S:357-358).

Facts from this log that bear on the lead and are not part of the reading: (1) in the same sweep the A = relative -1 selector at DIR low delivered P1's pad to P2 correctly (SN, SNP: section 2.1), so DIR low does not zero a selector input in general; (2) TN reads 0 with P0's DAC driving P2's pad, and D1L reads 0 with P1 unwired: R5 (the zero is P2's, its wire or P0's DAC) is excluded by D1L; (3) the D1F pad was not driven (float drive, nothing wired to P1) and its read still followed OUT in one clean step, which argues against a read of the pad; but an unwired floating pad is not a clean pad-versus-OUT discriminator (below).

**What a designed test needs to turn the lead into a finding.**

*Legs.* + leg: the same engine, reduction and a selector known to work at DIR low (A = -1 reading a driven neighbour, the SN construction) and one known to follow OUT at DIR high (D1H) in the same load, so a failing row is the selector's and not the rig's. - leg: OUT written low at DIR high reads 0 at every step (the low half of the sweep does this already), and a constant-input row that reads 0 and 1 by construction. A control that the `OUTNC` reaches the pin: P1's pad read by P2 through A = -1 in every state tried.

*States to cover* (each a static row read after settle, plus the transitions):
1. All four (DIR, OUT) combinations held static, on each pin, in both orders of arrival (OUT then DIR, DIR then OUT).
2. Transitions with a live read: DIR dropped while OUT is held high, and raised again; OUT toggled at DIR low and then DIR raised: whether the read is combinational (follows the DIR edge within the read latency) or holds a value loaded only while DIR is high. This is what separates "gates OUT by DIR" from "reads a register that is cleared in reset (DIR low) and loaded only at DIR high": both read 0 at DIR low in a static test.
3. The pad forced by another pin (a wired, driven opposing level) with the selector pin in float drive and DIR high: whether the read follows OUT or the pad. A floating unwired pad (D1F) cannot separate a read of OUT from a read of a pad that has no other drive.
4. Per-cog: the pin's DIR and OUT set from two cogs in each combination (OUT from one cog, DIR from the other), to separate "this pin's DIR" from "the DIR of the cog that wrote OUT".
5. Mode: Pin Logic (tested), Pin Schmitt, a smart ADC-sampling mode and a smart pin mode, to separate a gate in the selector from one in the mode; the inverting A selector (AAAA %1100) and the B selector (%0100), to see on which side of the inversion the zero is applied.
6. Write instruction: `OUTH` / `OUTL` / `OUTNC` (tested) and `DRVH` / `DRVL` (which also set DIR).
7. Pins and groups: P1 and P2 are tested; a pin in another group, P0 and P3, and the P32 to P47 pins; and a second board.

What separates "the selector gates OUT by DIR" from the other explanations is the combination of 2 (combinational against loaded-at-DIR-high), 3 (OUT bit against pad) and 4 (this pin's DIR against the writing cog's); 1 and 5 only locate it. The rig review (round 8) records that BV-12 and BV-13 read the same kind of zero; I did not read those programs' DIR states or analyses, so they are not used here and should be reconciled in the designed test.

## 4. Every other arm, re-derived and compared with run 1

Method: each arm's verdict re-derived from its raw rows by script (`rerun.py`); run 1's rows parsed by the same code (R1: = the first log). "Support" follows the ledger's convention: a second load of the same program on the same board and wire is stability across a reload (a different binary, 48,103 against 45,615 bytes, loaded about 33 minutes later), not independent coverage; it adds no new pins, gains, codes or conditions.

### 4.1 SN, per-pin offset-versus-gain nulls (EF-255)

Inputs: bracket L43; nulls L44-L53; shift rows L54-L55; repeats L56-L61; control and legs L62-L74; verdicts L75-L76; sub-reading L77; lend L78.

Re-derived (script; nulls restored to 1/16 code from the printed hundredths, as run 1's first reader did), per pin and run:

| Pin, run | 1x | 3.16x | 10x | 31.6x | 100x (1/16 code) | spread | largest residual of c + a / g |
|---|---|---|---|---|---|---|---|
| P2 run 1 | 2,017 | 2,033 | 2,038 | 2,039 | 2,040 | 23/16 = 1.4375 | 0.024 code |
| P2 run 2 | 2,016 | 2,033 | 2,038 | 2,039 | 2,040 | 24/16 = 1.5000 | 0.029 |
| P2 run 3 | 2,017 | 2,033 | 2,038 | 2,039 | 2,040 | 23/16 = 1.4375 | 0.024 |
| P0 run 1 | 2,020 | 2,044 | 2,051 | 2,053 | 2,054 | 34/16 = 2.1250 | 0.027 |
| P0 run 2 | 2,021 | 2,043 | 2,050 | 2,053 | 2,053 | 32/16 = 2.0000 | 0.034 |
| P0 run 3 | 2,020 | 2,043 | 2,051 | 2,053 | 2,054 | 34/16 = 2.1250 | 0.023 |

Every spread exceeds the 1-code boundary (NULL-FIXED excluded, and its D2, a known shift resolved: P2 plain-less-pulled 10.62 to 10.75 codes, P0 10.43 to 10.62, L54-L55, held L73-L74) and every residual is far under 1/2 code: **NULL-FITS-RECIPROCAL-GAIN for both pins. Agrees with L75, L76** (printed spreads 1.43 / 1.50 / 1.43 and 2.12 / 2.00 / 2.12, the hundredths truncated from 23, 24, 23, 34, 32, 34 sixteenths; printed `residual 0.00` is the integer truncation of 0.02 to 0.03 code, as before). + legs: slope at the null P2 154 to 162 at 1x against 13,984 to 14,026 at 100x; P0 156 to 174 against 14,566 to 14,612: held. Route legs: the 1x scan rise 10,458 to 10,468 (P2) and 10,650 to 10,654 (P0) of 65,536, each 3.2 times (Z1 - Z0) / 20 = 3,277: held. The ADC GND - legs' scans are not printed: not independently checked (as in run 1). Lend to ST: 127 at 10x, 128 at 100x, as in run 1 (L78).

Against run 1 (R1:L43-L77; EF-255): **same class, both pins.** P2's nulls equal run 1's to the sixteenth except one 3.16x null (the first run of the first load read 2,032, every other 2,033), so P2's spread is 1.4375 / 1.5000 / 1.4375, identical to run 1's. P0's nulls moved: the 1x null 126.25 to 126.31 against run 1's 126.37 to 126.50 (2 to 3 sixteenths lower), the other gains within one sixteenth (0.06 code), so P0's spread is 2.00 to 2.125 against run 1's 1.875 to 2.000 (0.125 to 0.19 code wider); residuals 0.023 to 0.034 against 0.010 to 0.040. The 1x-to-3.16x step: P2 1.00 to 1.06 (run 1 0.94 to 1.06), P0 1.375 to 1.50 (run 1 1.25 to 1.375); the 10x to 100x flatness P2 0.125, P0 0.19 (run 1 0.125 to 0.19). P0 less P2 per gain (codes): 1x 0.19 to 0.31 (run 1 0.31 to 0.50), 3.16x 0.62 to 0.69, 10x 0.75 to 0.81, 31.6x 0.875, 100x 0.81 to 0.875. Pooled over six runs: P2 spread 1.44 to 1.50, P0 1.88 to 2.12, P0 less P2 0.19 to 0.88 (EF-255's "0.31 to 0.87" widens at the low end). **Support:** adds support for the class and for P2's numbers to the sixteenth; P0's spread moved by up to 3 sixteenths between loads, more than within one load (0.125 code), which is the honest size of the run-to-run spread of this headline. Small addition. It does not separate the ADC input load from the offset (EF-255's own caveat stands).

### 4.2 DR and DF, DAC modes' source resistance and full scale (EF-253, EF-254)

Inputs: bracket L82; rows L83-L87; repeats L88-L89; control and legs L90-L92; verdicts L93-L100; sub-reading L101.

**Ro** from Ro / Rl = (fMID - fDN) / fDN (down) and (fUP - fMID) / (1 - fUP) (up), times 1.5 kohm nominal; the script's values equal the printed ones to within 0.01 (e.g. 990R run 1 976.79 / 972.33, printed 976.78 / 972.32). Ranges over three runs, ohm, with the deviation from the nominal 990, 600, 123.75, 75:

| Mode | down pull | up pull | deviation | run 1 (EF-253) deviation | Class |
|---|---|---|---|---|---|
| 990R | 975.64 to 977.08 | 972.33 to 974.30 | -1.79 to -1.30 % | -1.47 to -1.04 % | AT-NOMINAL |
| 600R | 595.04 to 596.51 | 594.68 to 595.40 | -0.89 to -0.58 % | -0.81 to -0.20 % | AT-NOMINAL |
| 124R | 124.68 to 124.80 | 124.12 to 124.69 | +0.30 to +0.85 % | +0.12 to +1.04 % | AT-NOMINAL |
| 75R | 76.22 to 76.28 | 76.09 to 76.30 | +1.45 to +1.74 % | +0.91 to +1.97 % | AT-NOMINAL |

Every pull of every run is within +/-25 % (the program's design band, not a documented tolerance): **AT-NOMINAL x 4. Agrees with L93-L96.** Pooled over both loads, the deviations run -1.79 % to +1.97 % (EF-253 states -1.5 % to +2.0 %: the low end becomes -1.8 %, the 990R up pull of this run). Each mode's down Ro against 990R's: 600R 0.609 to 0.611, 124R 0.1276 to 0.1278, 75R 0.0780 to 0.0781 (run 1: 0.610 to 0.612, 0.1275 to 0.1278, 0.0773 to 0.0781). Legs: the DAC route FS > MID > ZERO by at least 301,020 / 303,719 ppm per step (run 1: 300,943 / 303,505) against the 5,000 gate: held; + leg 15 kohm source Ro / Rl 9.64 to 9.66, resolved by 893,301 to 893,415 ppm (run 1 9.65 to 9.68, 893,336 to 893,461): held; - leg largest |FL - MID| 212 ppm (990R run 1; run 1's was 188) against 500: held.

**Full scale** at code $FF, ppm of P2's span (script): 990R 999,061 to 999,155; 600R 609,499 to 609,732; 124R 999,953 to 1,000,070; 75R 606,449 to 606,510. Bands: 3.3 V modes 956,522 to 1,047,619, 2.0 V modes 579,710 to 634,921 (S:743-746): all inside, every run: **IN-DS-BAND x 4. Agrees with L97-L100.** Against run 1: 990R 998,873 to 999,202 (same), 124R 999,906 to 1,000,000 (this run reaches 1,000,070, 70 ppm above the VIO reference's own reading; inside the program's 500-ppm resolution, S:167), 600R 608,625 to 608,952 (this run is 550 to 1,100 ppm higher, outside run 1's range), 75R 606,249 to 606,311 (this run 140 to 260 ppm higher). EF-254's ranges would widen to 998,873 to 1,000,070 and 606,249 to 609,732. 600R / 990R 0.610, 75R / 124R 0.6065 (nominal 2.0 / 3.3 = 0.606).

**Support.** Same class in all eight verdicts; Ro to within 0.3 % of itself between loads for 990R, within 0.6 % for the others; FS to 0.1 %. Adds support; the 600R full-scale shift (0.1 %) is larger than its within-load spread (0.03 %), so the within-load repeats understate the load-to-load spread, by a factor of about 3 here. Small to moderate addition; nothing new in coverage.

### 4.3 DO, a DAC pin's own ADC (EF-252)

Inputs: bracket L105; raw L106-L107; repeats L108; control and legs L109-L111; verdict L112; sub-reading L113.

Re-derived: d0 = f0(UP) - f0(DN), d2 = f2(UP) - f2(DN), tolerance |d2| / 10 + 1,000:

| Run | d0 | d2 | \|d0 - d2\| | tolerance | class | run 1 (R1) d0 / d2 / diff |
|---|---|---|---|---|---|---|
| 1 | 697,132 - 304,046 = 393,086 | 697,775 - 304,336 = 393,439 | 353 | 40,343 | SAMPLES-PIN | 393,700 / 394,224 / 524 |
| 2 | 697,165 - 304,014 = 393,151 | 697,874 - 304,377 = 393,497 | 346 | 40,349 | SAMPLES-PIN | 393,635 / 394,032 / 397 |
| 3 | 697,389 - 304,113 = 393,276 | 697,712 - 304,422 = 393,290 | 14 | 40,329 | SAMPLES-PIN | 393,671 / 393,938 / 267 |

d2 >= 10,000 and |d0| = 393,086 to 393,276, far above the 1,000 that SAMPLES-INTERNAL-LEVEL would need; no split: **SAMPLES-PIN. Agrees with L112** (printed d0 and d2 equal to the unit). Control: U0 P0 501,456 to 501,583, P2 502,065 to 502,263, inside 50,000 to 950,000 (run 1: 501,375 to 501,444 and 502,087 to 502,193). + leg DOP: d0 / d2 498,428 / 497,982, 498,358 / 497,983, 498,485 / 498,135, |d0 - d2| 446, 375, 350, each far under about 50,800 (run 1 87, 388, 199): held. - leg: FLH - FLL moves P0 / P2 by -92 / -70, -24 / -234, 0 / +47 ppm, all under 1,000: held. The OFF step reads -262,843 / -262,879 / -262,885 ppm, and -G / (V - G) with run 1's bracket (G 11,368, V 54,618, L105) is -262,844: the same all-zeros identity as in run 1 (EF-252's observation outside the classes holds again).

Against run 1: **same class.** d0 and d2 are both lower than run 1 by 360 to 614 ppm and 441 to 934 ppm (about 0.1 to 0.2 % of the 393,000-ppm change), the two ranges do not overlap (d0 393,086 to 393,276 against 393,635 to 393,700); |d0 - d2| 14 to 353 (0.004 to 0.09 % of d2) against run 1's 267 to 524 (0.07 to 0.13 %); pooled 14 to 524 (0.004 to 0.133 %). EF-252's stated ranges would be 393,086 to 393,700 and 393,290 to 394,224. **Support:** adds support for the class and for the near-equality of the two ADCs' change; the load-to-load shift (up to 0.2 %) is larger than the within-load spread (65 to 190 ppm), but is common to both ADCs and small against the 0.39-of-span change and the 0.5 of span between the two models.

### 4.4 AR, an ADC input's extra load (EF-256)

Inputs: bracket L117; rows L118-L124; repeats L125-L127; control and legs L128-L130; verdicts L131-L135.

Re-derived from d = Rload / (Rload + Rd) (script, both drives): the printed Rx equals the script's 150 kohm figure at 1x to 31.6x and the 15 kohm figure at 100x (dB at 150 kohm is 36,483 to 36,535, under the 50,000 floor), to the unit. dA - dB exceeds the 1,000-ppm margin by at least 143,000 at every gain and run: **LOADS x 5. Agrees with L131-L135.** + leg (the known 150 kohm load): dA - dB 336,501 to 336,726, Rx 148,611 / 148,492 / 148,644 (nominal 150,000: -0.9 to -1.0 %), held. - leg: dA - dB = -47, -162, 0 (within 1,000), bound printed above 88.7 to 88.8 million nominal ohms: held. Control: dA 769,541 or more (floor 50,000), |dA - dA2| at most 208 (limit 1,000): held.

Against run 1 (EF-256), ppm and nominal ohm of P0's drive:

| Gain | dA - dB, this run (run 1) | Rx printed this run (run 1) | 150 k / 15 k ratio, run 1 of each |
|---|---|---|---|
| 1x | 143,469 to 143,751 (143,415 to 143,679) | 502,792 to 503,719 (503,533 to 504,495) | 1.012 (1.011) |
| 3.16x | 324,138 to 324,193 (323,840 to 324,094) | 158,627 to 158,780 (158,970 to 159,129) | 1.011 (1.010) |
| 10x | 533,404 to 533,472 (533,132 to 533,297) | 51,141 to 51,189 (51,257 to 51,286) | 0.840 (0.840) |
| 31.6x | 673,950 to 674,104 (674,049 to 674,179) | 16,394 to 16,419 (16,413 to 16,447) | 0.523 (0.524) |
| 100x | 733,170 to 733,317 (733,228 to 733,850) | 23,937 to 23,962 (23,738 to 23,747) | 0.240 (0.242) |

**Same class at all five gains.** The headline differences move by at most 0.3 % (Rx) at 1x to 31.6x and 0.8 % at 100x (the 15 kohm figure). The cross-drive disagreement at 10x and above, the part of EF-256 that limits what it claims, **reproduces to three digits** (ratios 0.840, 0.523, 0.240 against 0.840, 0.524, 0.242). **Support:** the best replicated of the six: every number repeats within about 0.3 %, and the observation outside the classes repeats. Adds support of moderate size (still the same board, wire and drives).

### 4.5 ST, ADC overdrive and return (EF-257)

Inputs: SN lend L78; header and F L176, L179; capture rows L180-L187; OD rows L188-L203; controls and legs L204-L215, L219-L227; verdicts L216-L217, L228-L229; ODS L218, L230.

Capture control: CAP0 edge 1,541 in all three runs, F inside 1,008 to 3,000; CAP13 1,554 (+13), CAPJ 1,542 (+1), CAPR 1,541 (+0); the action stamps step the same (st - edge = 1); XFI set and 1,017 to 1,023 of 1,024 bytes changed on every capture; STG ones 180 / 181 / 180 before and 835 to 836 after, STV 836 / 836 / 837 before and 179 to 181 after: right order. The capture rows read the same edges as run 1 (1,541 / 1,554 / 1,542 / 1,541); the borrowed control (SN's lend, L78 and L205) held. Per OD row (script), pre window ones, then wd, we, tail, per run (bands: pre constant on the right rail; wd 26 to 230; we 4 to 28; tail 410 to 3,686):

| Row | pre ones | wd | we | tail | finder wl, el | class | run 1 wd / we |
|---|---|---|---|---|---|---|---|
| 10x ODH | 496, 496, 496 | 124 / 125 / 126 | 15 / 16 / 16 | 2,008 x 3 | 126 x 3; 16 x 3 | RETURN-WITHIN-W | 125 to 126 / 15 to 16 |
| 10x ODL | 0 x 3 | 125 / 126 / 125 | 15 / 16 / 16 | 2,013 / 2,010 / 2,011 | 125 to 127; 15 to 16 | RETURN-WITHIN-W | 125 to 126 / 15 to 16 |
| 100x ODH | 496 x 3 | 153 / 154 / 152 | 20 / 20 / 18 | 2,451 / 2,455 / 2,451 | 152 to 153; 18 to 20 | RETURN-WITHIN-W | 152 to 153 / 18 to 20 |
| 100x ODL | 0 x 3 | 155 / 155 / 156 | 19 / 19 / 20 | 2,478 / 2,471 / 2,477 | 154 to 155; 19 to 20 | RETURN-WITHIN-W | 154 to 155 / 18 to 19 |

The finder holds (ODT wd 256, ODTL wd 0), finder late windows (wl and el in range), visibility rows (ODX wd 0, ODXU wd 256, pre not constant) and the - leg ODN (pre ones 243 to 244 of 496 at 10x, 298 to 299 at 100x, tail 2,008 to 2,011 and 2,458 to 2,462) hold: **RETURN-WITHIN-W x 4. Agrees with L216, L217, L228, L229.** Against run 1: the first off-rail sample S moves by one or two samples (10x ODH 308 against 309, 10x ODL 343 against 345, 100x ODH 436 to 438 against 438 to 440, 100x ODL 344 to 345 unchanged); the in-range step ODS at 100x leaves its rail 127 samples after F (run 1 127 to 128); wd and we stay inside the same bands and EF-257's ranges widen by one count at most (10x wd 124 to 126, 100x wd 152 to 156). **Support:** same class, same numbers to a few samples out of 256; a reload of the same capture path. Small addition (the ledger entry's own "not tested" list is unchanged).

## 5. Summary table

"Same as run 1" compares the class of the re-derived verdict with run 1's (EF-252 to EF-257 for the arms that had an entry; "none (VOID in run 1)" for TH).

| Arm | Verdict (re-derived) | Agrees with printed | VOID | VO row | Same as run 1 |
|---|---|---|---|---|---|
| SN P2 | NULL-FITS-RECIPROCAL-GAIN (spreads 1.44 / 1.50 / 1.44 code; residual 0.024-0.029 code) | yes | no | VO-J-169 | yes (identical spreads) |
| SN P0 | NULL-FITS-RECIPROCAL-GAIN (spreads 2.12 / 2.00 / 2.12; residual 0.023-0.034) | yes | no | VO-J-169 | yes (class; spread 0.13-0.19 code wider than 1.88-2.00) |
| DR Ro 990R | AT-NOMINAL (972.3-977.1 nominal ohm, -1.8 to -1.3 %) | yes | no | VO-J-170 | yes |
| DR Ro 600R | AT-NOMINAL (594.7-596.5, -0.9 to -0.6 %) | yes | no | VO-J-170 | yes |
| DR Ro 124R | AT-NOMINAL (124.1-124.8, +0.3 to +0.9 %) | yes | no | VO-J-170 | yes |
| DR Ro 75R | AT-NOMINAL (76.1-76.3, +1.5 to +1.7 %) | yes | no | VO-J-170 | yes |
| DF FS 990R | IN-DS-BAND (999,061-999,155 ppm) | yes | no | VO-J-170 | yes |
| DF FS 600R | IN-DS-BAND (609,499-609,732 ppm) | yes | no | VO-J-170 | yes (550-1,100 ppm above run 1's range) |
| DF FS 124R | IN-DS-BAND (999,953-1,000,070 ppm) | yes | no | VO-J-170 | yes |
| DF FS 75R | IN-DS-BAND (606,449-606,510 ppm) | yes | no | VO-J-170 | yes |
| DO | SAMPLES-PIN (d0 393,086-393,276 vs d2 393,290-393,497 ppm) | yes | no | VO-J-171 | yes (about 0.1-0.2 % lower) |
| AR 1x | LOADS (Rx 502.8-503.7 k nominal ohm) | yes | no | VO-J-172 | yes |
| AR 3.16x | LOADS (158.6-158.8 k) | yes | no | VO-J-172 | yes |
| AR 10x | LOADS (51.1-51.2 k; the 15 k drive gives about 61 k) | yes | no | VO-J-172 | yes |
| AR 31.6x | LOADS (16.4 k; the 15 k drive about 31.4 k) | yes | no | VO-J-172 | yes |
| AR 100x | LOADS (23.9-24.0 k from the 15 k drive; the 150 k drive about 5.7-5.8 k) | yes | no | VO-J-172 | yes |
| **PS** | **HYSTERESIS** (U 163, Dn 88, H 75 codes = 0.29 of VIO nominal, 3 of 3 runs) | yes | **no** | VO-J-173 | none (VOID in run 1; its withheld raw rows are identical) |
| **PD** | **OFFSET-CONSTANT** (U = Dn = level at $40, $80, $C0: raw U - level 0; within one code step) | yes | **no** | VO-J-173 | none (VOID in run 1; withheld raw rows identical) |
| **PC** | **OFFSET-CONSTANT** (same numbers against P3's DAC at R) | yes | **no** | VO-J-173 | none (VOID in run 1; withheld raw rows identical) |
| TH diagnostic | R1 (printed, gates nothing; a lead, not a finding) | yes | no | VO-J-173 (printed only) | none (new) |
| ST 10x ODH | RETURN-WITHIN-W (wd 124-126, we 15-16) | yes | no | VO-J-174 | yes |
| ST 10x ODL | RETURN-WITHIN-W (125-126, 15-16) | yes | no | VO-J-174 | yes |
| ST 100x ODH | RETURN-WITHIN-W (152-154, 18-20) | yes | no | VO-J-174 | yes |
| ST 100x ODL | RETURN-WITHIN-W (155-156, 19-20) | yes | no | VO-J-174 | yes |

**VOID list: none.** Every printed verdict equals my re-derivation.

## 6. EF drafts for arm TH (for shape review; not filed)

**Choice.** Two entries: **EF-NNN (PS)** and **EF-NNN+1 (PD and PC, verdicts kept separate)**. PS answers "is there hysteresis, and how large", a magnitude with a 73-code margin over its class boundary. PD and PC answer the same question as each other, "where does the comparator trip against its reference", by the same reduction, with the same limit (one code step) and the same weakness, and their raw rows are numerically identical, so one entry with two verdicts avoids repeating a claim that must be hedged identically. Three entries would repeat that text; a single entry would join a firm magnitude to a null-like result and give one title two confidence levels (the ledger's DR and DF, EF-253 and EF-254, were split for the same reason). The placeholders are EF-NNN; the next free id is EF-258 (`P2-EMPIRICAL-FINDINGS.md:4343` is EF-257's `*Result:*`); not allocated here. Source references as in EF-252: `S:n` is a line of the program as committed in `8986c5e37`; `L<n>` is a line of `headless_261215-163856.log`.

### EF-NNN · With P0's 990 ohm DAC swept 0 to 255 to 0 through one wire and P2 reading its own pad in Pin Schmitt (`P_SCHMITT_A`, DIR low), P2's input first read high at DAC code 163 on the rising sweep and first read low at code 88 on the falling sweep, a hysteresis of 75 codes (0.29 of the pin group's VIO nominal; 74 to 76 codes at one-code resolution), the same to the 1/16 code in 3 of 3 runs, while Pin Logic and the level and pin-to-pin comparators read the same sweep with no rising-against-falling difference — `CONFIRMED`
*KB:* `architecture/io_pin_timing.yaml` (`input_logic_threshold_Vih`, `not_stated_by_any_source`, lines 207-212: "Schmitt-trigger switching thresholds, and hysteresis ... is not documented"); `language/spin2/symbols/spin2-builtin-symbols-complete.yaml` (`p_schmitt_a`, line 985, "Schmitt trigger A → IN, output OUT"); `architecture/pin-drive-configuration.yaml` (line 98, the logic / Schmitt / comparator mode family). No served line states a Schmitt threshold, a hysteresis or a trip as a fraction of VIO (search at filing to be repeated over `deliverables/ai/P2`; the files above were read for this draft).
*Kind:* characterization
*Relation to the documents:* silent. `DS:1103` and `DS:1104` list the Pin Schmitt modes and `DS:2163` gives one input logic threshold band (Vxxyy x 0.3 / 0.5 / 0.7); neither gives a Schmitt trip point or a hysteresis (VO-J-173's search of 2026-12-06, terms threshold, comparator, Schmitt; ledger check: no EF reads a pad threshold, `grep -c -i schmitt` over the ledger before this entry = 0). Both measured trips (0.345 and 0.639 of VIO nominal, from 88 and 163 of 255) lie inside the 0.3 to 0.7 band `DS:2163` gives for the logic threshold; that is an observation, not a conformance claim (the band is not a statement about the Schmitt mode). Lead: from-Chip hint g1 `pad_input_thresholds` asked the question; named as the lead, not as agreement.
*Applicability:* Rev C P2, one board (P2 Edge/Eval, from the operator and the run sheet; N = 1), one bare wire P0 to P2 and nothing else on P0 to P15, 200 MHz from the 20 MHz crystal; VIO not measured (the unit is a DAC code of P0's 990 ohm DAC, 1 code = VIO / 255 nominal, whose linearity and offset are unstated; the DR rows of the same load give 3,908.6 ppm of the group's span per code, 0.33 % under the nominal 3,921.6); `pnut-ts` v1.55.13 `-d`; built binary `build/test-bv-15-pad-analog-jumpered.bin`, 48,103 bytes, SHA-256 `525c3dd432f1feefcd827fa40e0480695556aaf01243d148ce1497eb2b3b4b4a` (the container file; the log carries name and size only; not rebuilt); loaded to RAM by `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`); source `campaigns/2026-12-from-chip-bench/tests/test-bv-15-pad-analog-jumpered.spin2` at commit `8986c5e37`; log `campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-163856.log`, 2026-12-15 16:38.
*Coverage:*
- Row PS (S:3075, S:3126-3156): P0 `P_DAC_990R_3V` (DIR high, OUT low) stepped by WRPIN through codes 0 to 255 then 255 to 0 (512 steps), each step waiting 2,000 clocks and then reading P2's IN 16 times 22 clocks apart; P2 `P_SCHMITT_A`, DIR low, no smart mode. Per half U = 256 - (rising sum) / 16 and Dn = 256 - (falling sum) / 16 in 1/16 code, H = U - Dn. 3 runs, each in a fresh cog.
- Raw, every run: U 163.00, Dn 88.00, H 75.00, ends 0/16/16/0 (0 of 16 at code 0 and 16 of 16 at code 255, both halves), band 0/0 (no step read 1 to 15 of 16), cross 1/1 (one change per half), sum 4,176 = (93 + 168) x 16.
- Same sweep, same engine and reduction, no rising-against-falling difference: Pin Logic U = Dn = 121.00 (474 per mille of VIO nominal, inside the DS:2163 band); Pin > D at D = $40, $80, $C0 and Pin > Adj against P3's DAC at R = $40, $80, $C0: U = Dn = the level (L139, L145-L150).
- **not tested:** P0's own thresholds, other pins, P2's other groups, a second board; Pin Schmitt with DIR high or an output driven; the Adj Schmitt (BV-13, VO-J-157); inverted-input and `P_SYNC_IO` options; other sweep rates (the step is 2,000 clocks, 10 microseconds, and 16 reads); the 600, 124 and 75 ohm DACs as the source; a finer step than one code; VIO and temperature; absolute volts.

*Controls:* the finder legs (digital stand-in on the same sweep, reads and reduction): SNP U $A0 (160), Dn $60 (96) exactly, inside, SN U = Dn = $80 exactly, inside, every run (L153-L154, held L159-L160; a hysteresis of 64 codes resolved exactly); BRACKET PL: Pin Logic reads 0 at code 0 and 16 at code 255 in both halves, every run (L158); PS control: its own route reads 0 and 16 at the ends, both halves, every run (L165); PD and PC legs TF1, TF0, CF1, CF0 (L161-L164, sums 8,192 / 0 / 8,192 / 0); band rule: bands 0 (limit 2); the wire check FOUND at the start and end of the arm (L137, L138) and at all 13 checks (L39 to L178, WIRE GATE PASSED L232); the composed words equal the hand-decoded ones (L38). The negative alternative, NO-HYSTERESIS, would give H of about 0, as Pin Logic, Pin > D and Pin > Adj do on the same sweep (H = 0).
*Support:* single load (the re-run), 3 repeats in fresh cogs (stability under one condition, §1.5.5; no added coverage); the same raw rows were also printed, and withheld, by the first load of this program (run of 16:05, finder failed: VOID), identical to the sixteenth in all three runs, which is load-to-load identity of the raw rows and not support for a verdict; re-derived by the first reader of the re-run (`campaigns/2026-12-from-chip-bench/analysis/BV-15-rerun.md`, by script from the printed rows); the second reader's re-derivation is **pending**; no external agreement.
*Verdicts:* execution completed (no RIG FAIL; every control and leg held) · observation HYSTERESIS: H = 75.00 codes against the 2-code boundary in every run (0.29 of VIO nominal, 0.289 to 0.298 at one-code resolution of each trip) · conformance not applicable (documents silent)
*Status:* accepted (proposed; second read pending)
*How proven:* `campaigns/2026-12-from-chip-bench/tests/test-bv-15-pad-analog-jumpered.spin2` arm TH row PS (design S:316-362; reduction S:2788-2845; verdict S:3126-3156; the fix S:65-106); log `headless_261215-163856`, L136-L175 (rows L139-L157, legs and control L158-L165, verdict L166, sub-readings L169-L172), wire L137-L138, suite gate L232.
*Result:* `VERDICT g1-thr PS: HYSTERESIS (H >= 2 codes in every run); run 1 U 163.00 Dn 88.00 H 75.00; run 2 U 163.00 Dn 88.00 H 75.00; run 3 U 163.00 Dn 88.00 H 75.00` (L166); raw `PS Pin Schmitt: | run 1 U 163.00 Dn 88.00 ends 0/16/16/0 band 0/0 cross 1/1 sum 4176 | ...` (L144).
*Feeds (candidates, for the arbiter; not edited here):* VO-J-173 to `DONE -> EF-NNN, EF-NNN+1` at acceptance (its text records the run-1 VOID); the served `io_pin_timing.yaml` statement that the Schmitt hysteresis is not documented; the hint `pad_input_thresholds` named as the lead that asked the question, not as agreement.

### EF-NNN+1 · P2's Pin > D (`P_LEVEL_A`, D = $40, $80, $C0) and its pin-to-pin comparator Pin > Adj (`P_COMPARE_AB`, P3's 990 ohm DAC at $40, $80, $C0), each read on P2's own pad (DIR low) while P0's 990 ohm DAC was swept 0 to 255 to 0 through one wire, first read high at the DAC code equal to its level on the rising sweep and last read high at that code on the falling sweep (U and Dn equal the level at all three levels in both modes), in 3 of 3 runs: the trip lies within one DAC code below the level, and the sweep does not resolve finer — `CONFIRMED`
*KB:* `language/spin2/symbols/spin2-builtin-symbols-complete.yaml` (`p_level_a`, line 1180, "A > Level → IN, output OUT"; `p_compare_ab`, line 998); `architecture/pin-drive-configuration.yaml` (line 98, the logic / Schmitt / comparator mode family; line 125, the drive fields' `applies_to` for the logic, Schmitt, comparator and level-comparison families). No served line states where a level or pin-to-pin comparator trips relative to its reference (the files above were read for this draft; search at filing to be repeated).
*Kind:* characterization
*Relation to the documents:* silent on a trip point or an offset: `DS:1106` lists Pin > Adj and `DS:1120` Pin > D (the 8-bit-level comparator, `DS:112`), `HM:745` says each pin circuit sees its partner (P2 and P3); none states where either trips against its reference or whether it has an offset (VO-J-173's search of 2026-12-06, terms threshold, comparator; ledger check: no EF reads a pad threshold). Not a conflict of documents. Lead: from-Chip hint g1 `pad_input_thresholds` asked the question; named as the lead, not as agreement.
*Applicability:* as the PS entry above (Rev C, one P2 Edge/Eval board, bare wire P0 to P2, 200 MHz, VIO not measured, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4, `.bin` 48,103 bytes, SHA-256 `525c3dd432f1feefcd827fa40e0480695556aaf01243d148ce1497eb2b3b4b4a`, source commit `8986c5e37`, log `headless_261215-163856`). Every value is in DAC codes of P0's 990 ohm DAC against the level's own code; the comparison is in codes of three ladders on one supply group (P0's, and P2's level or P3's DAC), not in volts. N = 1.
*Coverage:*
- Rows PD x 3 and PC x 3 (S:3076-3079, S:3157-3168, S:2944-3014): the sweep and reduction as in the PS entry; P2 `W_LVL | D << 8` (PD) or `W_CMP` with P3 a 990 ohm DAC at R, DIR high (PC), P2 DIR low.
- Raw, every run: PD $40 U = Dn = 64.00, sum 6,144; $80 128.00, 4,096; $C0 192.00, 2,048; PC the same, row for row; ends 0/16/16/0, band 0/0, cross 1/1 on all six rows. U - level is raw 0 sixteenths at every level, both modes, every run (spread 0 against the 2-code class boundary).
- **What the zero is and is not:** every step read 0 or 16 of 16, so U and Dn are whole codes: code D - 1 read low and code D read high on both halves of every run; the trip is in (D - 1, D] codes of P0's ladder, an offset in (-1, 0] code at each of the six cases. A printed `0.00` is exactly zero sixteenths (`ln_q`, S:1371-1386) and is quantisation at the one-code step, not a measurement of an offset of a hundredth of a code. The reading at the equal code was high, so the sweep cannot say whether the comparator reads high at equality or the pad was higher by a sub-code amount.
- **not tested:** levels other than $40, $80, $C0 and trips near the rails; a step finer than one code; separating the comparator's own offset from the ladders' mismatch (in PD, P0's ladder against P2's level; in PC, P0's against P3's), a common ladder shape or common supply error cancels in a code-to-code comparison; the Adj > D and Adj Schmitt inputs (BV-13); other pins and groups; a second board; VIO and temperature; absolute volts.

*Controls:* the finder legs, the PL bracket, TF1, TF0, CF1, CF0 and the band rule as in the PS entry (L153-L154, L158-L164, held, sums 8,192 / 0 / 8,192 / 0); no half outside the sweep; the wire check FOUND at the start and end of the arm and at all 13 checks (L137, L138, L232); words (L38). The negative alternative, OFFSET-VARIES (a spread above 2 codes), is excluded by a spread of 0; TRIP-OUTSIDE-SWEEP by `ends 0/16/16/0`. U does move with the level (64, 128, 192, against Pin Logic's 121), so the comparator output, not the pad's logic threshold, was read.
*Support:* single load (the re-run), 3 repeats in fresh cogs (stability under one condition, §1.5.5; no added coverage); the raw rows are identical to those the first load withheld (VOID); re-derived by the first reader of the re-run (`campaigns/2026-12-from-chip-bench/analysis/BV-15-rerun.md`, by script); the second reader's re-derivation is **pending**; no external agreement.
*Verdicts:* PD OFFSET-CONSTANT (U - level 0 at $40, $80, $C0, every run) · PC pin-to-pin OFFSET-CONSTANT (U - level 0 at R = $40, $80, $C0, every run) · execution completed (no RIG FAIL; every control and leg held) · observation the trip sits at the level's own code within one DAC code, in both modes, rising and falling alike (no hysteresis at this resolution) · conformance not applicable (documents silent)
*Status:* accepted (proposed; second read pending)
*How proven:* arm TH rows PD and PC of the test program (design S:343-354; reduction S:2788-3014; verdicts S:3157-3168); log `headless_261215-163856`, L136-L175 (PD L145-L147, PC L148-L150, legs L158-L164, verdicts L167-L168, sub-readings L169-L171), wire L137-L138, suite gate L232.
*Result:* `VERDICT g1-thr PD: OFFSET-CONSTANT (U - level spread <= 2 codes in every run); level $0000_0040 U - level per run 0.00 0.00 0.00; level $0000_0080 U - level per run 0.00 0.00 0.00; level $0000_00C0 U - level per run 0.00 0.00 0.00` (L167); PC pin-to-pin (L168) the same; raw `PD Pin > $40: | run 1 U 64.00 Dn 64.00 ends 0/16/16/0 band 0/0 cross 1/1 sum 6144 | ...` (L145).
*Feeds (candidates, for the arbiter; not edited here):* VO-J-173 as above; the hint `pad_input_thresholds` named as the lead, not as agreement.

## 7. Not checked, deviations

- **Not independently re-derivable from the log:** the SN ADC GND - legs (their scans are not printed); the 15 SN rows' brackets other than row 0 (printed as `brackets yes`); the DR / AR brackets of rows other than the first of each (`brackets yes`); XFI poll bits beyond the printed `xfi 1`. I trust the program's printed `held` for these; the dependent verdicts would fail closed if they did not.
- **Binary:** not rebuilt; the container `.bin`'s size, mtime and SHA-256 are above. The log carries no hash.
- **Operator facts** (board, Rev C, the same wire as run 1, P1 and P3 unwired, RAM load, no reseating of the wire between the loads) are from the dispatch and the program header, not the log. Whether anything on the bench changed between 16:05 and 16:38 is not recorded.
- **Not the same as independent replication.** Section 4's "support" is a second load on the same board, wire and PropPlug about 33 minutes later with a different binary; it tests reproducibility across a reload, not other boards, other wires, other VIO or temperature.
- **Run 1's TH raw rows were withheld.** I compare them with this run's only to show they are identical; I do not use them as support for any verdict.
- **Diagnostic:** R1 is printed by the program and re-derived here; the rig review's note that BV-12 and BV-13 read similar zeros is not checked (I did not read those programs' DIR states or their analyses). The diagnostic's mechanism is open.
- **The P0 SN spread** moved 0.125 to 0.19 code between loads while P2's did not; a cause is not offered (the 1x P0 null is the one that moved).
- **A leg the program does not have:** the DAC-write-to-read alignment of the sweep has no leg of its own (only the digital `OUTNC`-to-read alignment does); I argued it from PL, PD and PC (section 2.6) and do not claim it as a control.
- **Scripts** (read-only; scratchpad): `/tmp/claude-1000/s/525132025012/scratchpad/rerun/rerun.py` (integrity, TH rows and verdicts, diagnostic order, SN, DR, DO, AR, ST for both logs; `python3 -I rerun.py <new log> <run 1 log>`) and `/tmp/claude-1000/s/525132025012/scratchpad/rerun/summ.py` (the run-to-run ranges in section 4). They are not filed in the campaign folder.
- **Process:** I ran no project gate and built nothing. I wrote this file only (and the two scripts in the scratchpad); no ledger, register, EF-INDEX, VO row, YAML, test source, log or binary was touched, and nothing was staged or committed. The EF drafts are not filed.
