# Re-run 4: second reader

Second, independent reader of the four re-run 4 logs of 2026-12-15/16 (run 23:58, `bench/run-summary.md` lines 488-521). Written without opening `analysis/RERUN-4.md`. Read against: each program's header contract, `rig-review/RERUN-C.md` (rounds of the pn and vo-j-005r rigs), `rig-review/BV-11.md` (rounds 8 and 10), `rig-review/BV-12.md` header-level only (see NOT CHECKED), `P2-EMPIRICAL-FINDINGS.md` (EF-095, EF-225, EF-226, EF-227, EF-244..EF-247), `VERIFICATION-OPPORTUNITIES.md` (VO-J-092, -095, -149..-156), the Silicon Doc lines the programs cite (SD:3727, :4264-:4396, :4684-:4742), the served pages `p2kbArchSmartPin11110AsyncSerialTransmit` and `p2kbArchSmartPin11000AdcInternalClock`, the KB entries for RDPIN, AKPIN, WAITSE1, HUBSET, XINIT and the errata page `p2kbArchSiliconErrata` (E1-E7).

Logs are in `bench/logs/`. Every figure below was recomputed from the raw log text by throwaway scripts in the reader's scratchpad (`python3 -I`); the commands are at the end. The scratchpad is not part of the repo.

Classes: REPRODUCED, REPRODUCED-WITH-DIFFERENT-CONSTANT, CONTRADICTED, VOID, NOT RE-RUN; ANSWERED for an arm with no earlier measurement (its printed verdict equals my own derivation); PRINTED for an arm that prints a sub-reading and no verdict, by design.

Programs are the sources at HEAD 1bc2715d (`git status` on the three tests directories is clean). Sizes agree with run-summary: pn 32,118, vo-j-005r 23,666, BV-11 30,819, BV-12 37,415 bytes.

## Log integrity (all four)

| Log | Program | Log size (B) | N declared | N counted (Cog0 lines from the title line, before the end-of-report line) | END | `[CUT]` | Abort / RIG FAIL path | Wall time |
|---|---|---|---|---|---|---|---|---|
| 235830 | pn | 625,853 | 2,159 | 2,159 | yes | 0 | none; 1,810 RAW lines, indices 0..1809 consecutive, 0 HUNG, 1,810 of 1,810 `CAR ok CW ok`, done 1, late 0, pad intact, NUL lane 0 in every run | 169 s (23:58:30 to 00:01:19) |
| 000120 | vo-j-005r | 18,581 | 112 | 112 | yes | 0 | none (0 RIG FAIL lines; `GATES: all passed`) | 2.9 s of report |
| 000123 | BV-11 | 18,982 | 104 | 104 | yes | 0 | none (no RIG FAIL, no ENGINE HANG, clkfreq guard not tripped) | 3.9 s |
| 000127 | BV-12 | 30,225 | 186 | 186 | yes | 0 | none | 3.0 s |

Pins, from each report's own PINS line and every `P<n>` in its text: pn P4..P15 (CERT P4..P15 at 15 k low; SRC P4, REF P5, FX P6, NUL P7); vo-j-005r P16..P31 only; BV-11 P4 and P5 only; BV-12 P4..P15 (probe P4, P6, P10, P12; CAP-T P10; CAP-S P4/P5; arm S P8). Nothing above P31 in any log; P0..P2 (the bare wire) and P3 untouched by all four. No arm ran on an unintended pin.

BV-11 and BV-12 block-read check (the defect that voided every earlier run): the DIAG line after the first engine prints the WRFAST pointer register equal to the capture buffer's address (BV-11 `$0000_6D60`, BV-12 `$0000_8700`, neither `$DEAD_BEEF`), cap bytes 128 of 128 written, and the hub `$00..$7C` dump is the same text in every one of the dumps of each log (BV-11 12 dumps, 4 distinct offsets, 1 distinct text each; BV-12 the same), with `clkfreq $0BEB_C200` = 200,000,000 throughout. The fixed block read works on silicon in both programs.

Run order: re-run 4 was the first run after the operator's power-cycle (arbiter's statement; nothing in the log shows a power-cycle: the loader lines are identical to every other log). It matters only for the pn AF cells.

## test-evidence-trust-pn-filter-lag-wrap-order (EF-225, EF-226, EF-227; the rest repeats re-run C)

Frames. Lag is in clocks: (FX lane edge sample - REF lane edge sample) x K, K = 1 clock per sample at taps 0..7 and 2^(T-7) above. REF is P5 reading P4's pad by relative -1 (its sample equals the pad's own IN sample: the SRC-own-IN comparison below), FX is P6 reading P4 by relative -2 through the filter under test. psi is the GETCT value taken as the instruction after the DRVH (g mod 2^T); c = 4 is in that frame, 10 in the WAITCT1 target frame (g - target = 6). e_T is in the target-phase frame (e = (D + phi) mod 2^T, phi = target mod 2^T).

My parser read all 1,810 RAW lines. For every run I recomputed each edge's lag from the REF and FX edge lists: 0 differences from the printed lag, 0 direction mismatches. Printed hw (HUBSET) and fx (WRPIN) words decoded by my own rule (`$4000_0000 + (r<<7) + (L<<5) + T`; `$6000_0000 | ((4|r)<<21)`; `$0` and `$6000_0000` unfiltered) match in 1,810 of 1,810 runs (AF rows print the Table 30 word that is not issued; they decode too). NCO word vs K: 16 of 16 distinct K values map to `$8000_0000 >> log2 K`.

| Clause | Raw values (my derivation) | Class |
|---|---|---|
| EF-227 AF = Table 30 (restored arm, 19 cells: filt0 L0 T0 x2, filt1 L1 T5 x11 phases, filt2 L2 T19 x3, filt3 L3 T22 x3) | each AF cell's REF and FX edge lists equal the DEF cell's (same phase) exactly: 19 of 19, max lag difference 0 (filt0 2 of 2, filt1 11 of 11, filt2 3 of 3, filt3 3 of 3). Lags: filt0 3 3 3 3; filt1 phases 0 1 2 3 8 16 24 28 29 30 31 read 72 71 70 69 96 88 80 76 75 74 73; filt2 (K 4,096) 2,224,128 / 2,617,344 / 2,486,272; filt3 (K 32,768) 30,375,936 / 33,521,664 / 32,473,088. Each AF cell also fits the c = 4 model (T>0, within K) | REPRODUCED (identical cells to the Visit-2 coverage, equal in 19 of 19). Qualification: the "after a power-cycle" reading rests on the arbiter's statement, not on the log; the program itself says it cannot tell. The previous pn run (re-run C, 21:44) ended with RESTORE of the four Table 30 words, so an as-found = default result without a power-cycle would have been expected too |
| EF-226 SEL | filt0..3 each 2 of 2 runs lag 3 on every edge (the other three at 8 flip-flops would read 9) | REPRODUCED |
| EF-226 ID (tap 0, four lengths, filt1..3; restored) | 8 of 8 runs per filter, lag N + 1 on every edge: 3 / 4 / 6 / 9 | REPRODUCED (EF-226's "tap 0 at four lengths", NOT RE-RUN in re-run C) |
| EF-226 T3 (tap 3, four lengths x 8 phases, filt1..3; restored) | 32 of 32 cells per filter have REF and FX edge lists identical to filt0's LAD tap-3 cell of the same length and phase; 96 of 96 | REPRODUCED (EF-226's "tap 3 cell for cell", NOT RE-RUN in re-run C) |
| EF-225 LADX (filt0, taps 5..7, N = 3 and 5, the eleven phases 0 1 2 3 P/4 P/2 3P/4 P-4..P-1; restored) | 66 cells (11 per tap and length), every edge equals the model at c = 4 exactly, every lag inside the band (tap 5 N=3 69..96 in 66..97; N=5 133..160 in 130..161; tap 6 N=3 136..184 in 130..193; N=5 264..312 in 258..321; tap 7 N=3 280..376 in 258..385; N=5 536..632 in 514..641). e per tap in the target frame, N = 3 and 5: 6, 22, 54 at taps 5, 6, 7, the same as N = 2 and 8 in the ladder and EF-225's e_T | REPRODUCED (the clause "N = 3, 5 at taps 5..7" is now measured; judged at the ladder's c, not at its own e: the rule note in the rig-review applies) |
| EF-225 LAD (filt0 taps 1..7, N = 2, 3, 5, 8 at taps 1..4, N = 2, 8 at 5..7, every phase) | 568 of 568 runs fit one c per tap: c residues 0 (taps 1, 2), 4 (taps 3..7), i.e. c = 4 mod P at every tap; e (target frame) 1, 0, 2, 14, 6, 22, 54, one value per tap across all lengths; band filled exactly at every tap and length measured, including taps 5..7 (N = 2: 34..65, 66..129, 130..257; N = 8: 226..257, 450..513, 898..1025, every one of the 2^T lag values present) | REPRODUCED (e identical; "inside the band at taps 5-7" in the ledger became "exact" with full phase coverage, an extension) |
| EF-244 | c = 4 at taps 1..7; fill as above | REPRODUCED |
| EF-245 (SWEEP taps 8, 9, 11..13, 15..18, 20, 21 at 2 flip-flops; LONG taps 10, 14, 19, 22) | 750 of 750 cells: every edge within one sample of the model at c = 4 (worst |lag - model| / K = 0.50 at tap 8, 0.9998 at tap 22); a scan c' = -196..204 requiring every cell of a tap to fit leaves c' = 4 only, at each of the 15 taps. Wrap pair (phase index 8, 9): lag 129 / 256 samples at tap 8 (258 / 512 clocks) up to 128 / 256 samples at tap 22, the band's two ends | REPRODUCED |
| EF-246 (filt1..3 against filt0) | FT: 76 per filter, 228 of 228 edge-for-edge equal at taps 1, 2, 4..7; LONG: 160 per filter, 480 of 480 lag lists exactly equal to filt0's (max difference 0) | REPRODUCED |
| EF-247 clause 1 (frames) | g - target = 6, fall frame 6, XINIT frame -6, in 1,792 of 1,792 construction-P runs (1,568 + the 224 restored runs); target low bits = planned phase in all | REPRODUCED |
| EF-247 clause 2 (SRC own IN against REF) | 4,120 edges (K = 1 runs with a src list), 0 differ | REPRODUCED |
| Tap-0 controls (EF-095's numbers in this rig) | CTLT unfiltered 0; filt0 L0..L3 tap 0: 3 / 4 / 6 / 9 on every edge of 15 runs; CTLP the same in 10 runs; NIB: first REF edge 71, 72, 73, 74 for xlead + 0..3 (exactly +1 sample each) | REPRODUCED |
| Construction-T tap 3, 5 flip-flops (engagement point) | 35 on all 10 edges of 3 runs; LAD tap-3 5-flip-flop lag set 34..41 (8 of 8 values), so 35 and EF-095's 37 are both in it | REPRODUCED-WITH-DIFFERENT-CONSTANT (35 against EF-095's 37, Visit 2's 41; the phase of construction T is not controlled, EF-225 Coverage) |

Instruction check. SETXFRQ, WRFAST `#0` (the waiting form, D[31] = 0: E7 does not apply), ADDCT1 and WAITCT1, XINIT (zeroes the NCO phase, `p2kbPasm2Xinit`), GETCT with no WC (E3 does not apply; the run spans about 7.9 wraps of the low long and uses the low long only), DRVH, DRVL, POLLXFI WC, XSTOP; HUBSET only with D[31:28] = %0100 (R = D[8:7], L = D[6:5], T = D[4:0]; `p2kbPasm2Hubset`); no SETQ, ALTx or AUGx anywhere in the timed code (grep), so E1, E2 do not apply; E4-E6 not exercised. Words decode as above.

Against the ledger: no disagreement with EF-225, EF-226, EF-227, EF-244..EF-247. Disagreement with a served claim: none.

## test-vo-j-005r-streamer-capture-ceiling-and-skew (EF-095)

Frames. Pins P16..P31 (base P16, group %010; gate A proves lane N = P(16+N)). Edge positions are `sample << 1 | level`; one sample per clock (NCO `$8000_0000`). Skew = MON_F edge sample - MON_R edge sample, both lanes routed views of P16's pad (relative -1 and -2), MON_R unfiltered; positive = MON_F later. It is a lane-to-lane delay in the capture, not a pad-to-pad delay.

| Item | Raw values (my derivation) | Class |
|---|---|---|
| Gate A, six static patterns per mode | 4P 6 of 6, 8P 6 of 6, 16P 6 of 6: bytes written 512 / 1,024 / 2,048 exact, 0 differing samples, sample 0 equals the driven pattern (`$0`, `$1`, `$8`, `$2`, `$4`, `$6`) | REPRODUCED (re-based from P32 to P16) |
| Gate O (4-pin nibble order) | try 0 (no delay): first MON_R edge at sample 4 low-first, 4 high-first (agree); try 1 (sampler delayed 16 clocks): 3 low-first, 2 high-first (disagree), so decided at try 1: low nibble first | REPRODUCED (EF-095: low nibble first). Closes the earlier undetermined gate: the shifted sampler moved the edge index by one sample and flipped its parity, as the rig review predicted |
| Gate C (no streamer, 20 ms) | P16 own IN changes 1; P17 routed neighbour changes 40 | REPRODUCED (1 / 40, identical) |
| Gate D (4P, 1:1, 10-transition burst) | BUS lane 1 edge, MON_R 10, MON_F 10, NULL 0, bytes 512, late 0 | REPRODUCED (1 / 10 / 10 / 0, identical; first-edge sample values not comparable, rig note) |
| Ladder E, 4P / 8P / 16P at NCO 1:16, 1:8, 1:4, 1:2, 1:1 | 15 of 15 rungs EXACT 4 of 4: interval = 64/N samples (4, 8, 16, 32, 64), edges x interval <= 1,024 and within two intervals of it (4P 256 128 64 31 16; 8P 255 127 64 32 16; 16P 256 128 64 32 16), all bytes (512 / 1,024 / 2,048), late 0, bad 0, NULL 0. Reading NO CEILING REACHED in all three modes | REPRODUCED (EF-095: one sample per clock in the 4-, 8- and 16-pin modes). The 4-pin ladder was VOID in re-run C; it is a reading now |
| Skew S control | both unfiltered: rising 0, falling 0 in 3 of 3 reps (10 edges each, MON_R interval 64 samples) | REPRODUCED |
| Skew S engagement (filt0 = 5 flip-flops, tap 3) | rising 41, falling 41, every edge of 3 reps; ENGAGED (16..63) | REPRODUCED-WITH-DIFFERENT-CONSTANT (EF-095 37; 41 is inside the phase set 34..41 of EF-225, and the pn rig's 35 in the same load) |
| Skew S filt0 at tap 0 with 2 / 3 / 5 / 8 flip-flops | 3 / 4 / 6 / 9 clocks, rising and falling alike, constant over 3 reps (18 rep lines, 0 direction mismatches), edge by edge from the position lists: N + 1; the program prints OTHER only because its pre-registered classes were N and N - 1 | REPRODUCED (3 / 4 / 6 / 9 identical) |
| PAD guard | 0 of 99 captures changed (EF-095 0 of 98; one more capture because gate O now takes a second try) | REPRODUCED |

Instruction check. WRFAST `#0` waiting form (E7 n/a), GETCT without WC (E3 n/a), TJZ / WAITX before XINIT, XINIT, WYPIN to the TRANSITION pin, POLLXFI WC, XSTOP; HUBSET `$4000_0043` = %0100, R = 00, L = %10 (5 flip-flops), T = 3 (decoded by hand against the KB layout); no SETQ, ALTx, AUGx. The program restores the default at its end. No served claim disagrees. EF-095's text names "pins P32-P47, base P32 (group %100)": the limit must be restated for P16..P31 (group %010) where this log is cited; the entry itself is not contradicted.

## test-bv-11-async-serial (VO-J-095, VO-J-149, VO-J-150, VO-J-151)

Frames. k is the RDPIN's issue offset in clocks from the base WYPIN's issue clock (cog issue frame). f, edge0 and cEnd are capture sample indices on lane 1 (P5 routed to P4's pad, one sample per clock); `E = cEnd - kClr` is in issue clocks, not pad time (the header says so: Lr, Ls and Lo are unmeasured). Z values are the RDPIN long at issue offset k.

K controls re-derived: STEP pad lane k 0..7 = 113 114 115 116 117 118 119 120 (every step 1; P4's own lane identical); release twin 113 (step 0); edge0 113. K0 (words equal decoded), K1, K-STAMP and K-FRAME are printed flags (`yes` / `held`) that I cannot re-derive from the log (the rows are not printed).

| Arm | Raw values (my derivation) | Verdict |
|---|---|---|
| B VO-J-095 | BASE: kClr 85, f 114, stop end sample = f + 80 = 194, cEnd = 194 - 113 = 81, E = 81 - 85 = -4. Steps: TWIN kClr 86 (+1), f 115 (+1), REL kClr 85 (0), f 114 (0), edge0 twin +1, release 0 (all 1/0). POS (9 bits) kClr 93 = BASE + 8 (later: + leg held); NEG kClr 85 = BASE's, f 114 = BASE's (- leg held). Every sweep straddles (C changes 1), one located frame offset, idle H/H, whole pad alike. By the program's own rule E < 0 | **BUSY-CLEAR-AFTER-STOP-END-ISSUE, E = -4 (issue clocks)**, equal to the printed verdict. ANSWERED; VOID no |
| Z g3 6 (printed) | BASE word $55: first-k of each distinct Z 20, 21, 29, 37, 45, 53, 61, 69, 77, 85 (gaps 1 then 8 x 8); the ten values equal, in order, a right shift of $55 by one bit with the top bit filled by data bits 0..7 ($55 LSB first: 1,0,1,0,1,0,1,0) and then a 1 on the ninth shift: $0000_0055, $8000_002A, $4000_0015, $A000_000A, $5000_0005, $A800_0002, $5400_0001, $AA00_0000, $5500_0000, $AA80_0000. NEG $AA the same with fills 0,1,0,1,0,1,0,1 then 1 (ends $D500_0000). Every k alike in every run. PRINTED, no verdict (by design) |
| U VO-J-150 | U_ARM offsets: w1 2, w1-w2 0, w1-w3 1, w1-w2-w3 0; located start 114; pad before H, after the last stop H; IN at X+22 1, busy at X+48 1, IN at X+52 0 (D2 shown); every long alike. U_POS: w1-w2 1, w1-w3 0 (+ leg). U_NEG: w1 1, no pair, after-stop H (- leg), IN at X+52 1. By the rule (w1,w3 at one offset, w2 absent) | **REPLACED**, equal to the printed verdict. ANSWERED; VOID no. (w1 matches at two offsets in U_ARM and U_POS because $55's frame is a fully alternating 0101010101 and the next frame starts 01...; in U_NEG the idle H after the stop breaks it, so 1 offset: consistent, not a defect) |
| V VO-J-151 | V_ARM mid Z `$5500_0000*`, end `$3355_4000*`, top bytes $55 $33, runs differ; V_POS mid `$554C_D554`, end `$3355_5335`, top bytes $55 $33, alike; V_NEG mid `$554C_D554*`, end `$554C_D554*`, top bytes $55 $55, runs differ. Idle gate: U_POS and U_NEG H before / H after in every run, one offset each. D2 "V_ARM's quiet mid read is w1 and V_POS's end read is w2": no (V_ARM's longs differ between runs); - leg V_NEG "same long at the end": FAILED (the long differs between runs) | **NO VERDICT; VOID** (a leg failed and a D2 was not shown). I do not read OVERWRITES from the top bytes: the program's legs are the arm's own contract |

Z observation (finding R4-U1, recorded, not chased). The ninth Z shift (the 1 fill after the eight data bits) first appears at k = 85 in both Z sweeps, and so does the first busy-clear read (kClr 85 in BASE and in NEG). The shifts fall on the 8-clock grid of the pad's bit edges, but the log does not fix the offset: the pad-to-Z delay can be 12 clocks (shift n at the start of data bit n-1, ninth shift at the stop bit's start: busy would clear one bit period before the stop bit ends in the smart pin's own frame) or 4 clocks (shift n at the end of bit n-1, ninth shift at the stop bit's end: busy clears with the stop bit, matching the served "C = 0 means the transmission has completed"). Both fit the numbers; E = -4 is consistent with the second and says nothing against the first. Arm B's verdict is therefore an issue-frame statement only and must not be quoted as a pad time (the header already says so).

Z observation (finding R4-U2). The receiver's Z low 24 bits differ run to run and between RQPIN at X+118 (`$5500_0000`) and RDPIN at X+122 (`$554C_D554`) at nearly the same time; at the end read the top two bytes are $33 $55 (w2 above w1: the 32-bit shifter of SD:4738, shifted right by 32 minus the word size) in V_POS and V_ARM. The - leg compares the whole long, so it fails on bits the arm does not claim; the top bytes read as designed in every row. The arm needs a redesigned - leg (compare `Z >> 24`), not a chip reading.

Instruction check. RDPIN WC / RQPIN WC (`p2kbPasm2Rdpin`: C modal; the transmit page: busy, "C = 0 means completed", pollable three clocks after the WYPIN; k starts at 20 so the three-clock claim is not tested), WYPIN, TESTP, GETCT without WC (E3 n/a), WAITCT1, WAITX, XINIT, WRFAST `#0`; the parameter read is `mov p_, ptra / add p_, #BK_KIND * 4 / setq / rdlong kind_, p_` (the pointer is a register, SD:3283), nothing between SETQ and RDLONG (E1 n/a); no no-wait RDFAST (E7 n/a). Q = 14 persists after the block read; the capture, 128 of 128 bytes, and all arms ran, so EF-138's "a SETQ is used by the next instruction only" holds again on silicon.

Served claims. Transmit page "C = 0 means the transmission has completed": not contradicted (E = -4 in the issue frame; see R4-U1 for what this cannot show). Transmit page "Not documented: the Z register in this mode": the values are printed (a rotate-right shifter that takes the transmitted bit in at bit 31). The From-Chip hint behind VO-J-095 (busy clears before the last bit ends): not supported in the issue frame (AFTER, E = -4), not excluded in the pin's own frame (R4-U1). Single-stage buffer and "WYPIN into a full buffer": REPLACED, newly measured. No `smart-pin-11111` overrun statement exists to compare.

## test-bv-12-adc-internal (VO-J-092, VO-J-152..VO-J-156)

Frames. Arm Y periods are clocks between successive WAITSE1 releases on P4's IN rise (GETCT stamps, cog frame; rises 2..7). F and L frames f, A are cog issue frames: f = clocks from DIRH's start to TESTP's start. D knees are capture sample indices (lane 0 = P4's IN, lane 1 = P5's IN, one per clock) from the capture start; frame 0 is sample 64 plus the capture's fixed offset. S values are the raw 32-bit RDPIN reports. SP counts are the 13-bit-resolution SINC2 sample at 4,096 clocks (full scale 8,192 = two windows) taken against the pin's own run calibration: each pin's own Z0 (A = OUT low) = 0 and Z1 (A = OUT high) = 8,192 on all 12 pins, and its own group's GIO and VIO references (groups of four: P4-7, P8-11, P12-15). Fractions below are count / 8,192.

| Arm | Raw values (my derivation) | Verdict | VOID |
|---|---|---|---|
| Y control (raw, X %11_0101, no WYPIN) | periods 32 x 5, 0 timeouts, twin and release twin the same, first rise at 64 (twin step 1, release 0) | held (- leg is the same rows) | no |
| Y + leg (SINC3 X %10_0101, WYPIN 320) | 320 x 5, first rise 352 | held | no |
| Y per Y (raw, WYPIN after WXPIN) | Y 32 -> 32; 100 -> 100; 511 -> 511; 512 -> 512; **600 -> 88; 2000 -> 464; 16383 -> 511**; Y 0 -> 512 (printed only). All rows uniform over 5 periods, 0 timeouts, twins equal. Every row's period = ((Y - 1) mod 512) + 1 (0 -> 512, 600 -> 88, 2000 -> 464, 16383 -> 511): 8 of 8 values; first rise from the base target = period + 32 in all rows | AS-SD at Y 32, 100, 511, 512; OTHER at 600, 2000, 16383; summary **NOT-AS-SD-AT Y 600 2000 16383**, equal to the printed verdicts. ANSWERED | no |
| Y sub-reading SINC2 sampling, WYPIN 100 | period 32 (WYPIN not used in %00) | PRINTED | no |
| CAP-T | P10 high first at f 9 (previous f 8), string `00000011111111111` monotone, 17 of 17 reads | held | no |
| F g5-9 | IN of P4 at f = 2, 4..75: 73 reads, 0 up to f 36, 1 from f 37, monotone; the previous f is one clock earlier, so exact. + leg f 2000 reads 1, - leg (SINC2 8192, AKPIN at 200, TESTP at 206) reads 0; IN in reset 0 in every run | **KNEE-AT-F, F = 37 (exact)**, equal to the printed verdict. ANSWERED (X = 32 only) | no |
| L g5-9 | F = 37; A = 21..45, IN at F + 14: `1111111111111000000000000` (A 21..33 read 1, A 34..45 read 0); A* = 34 = F - 3, monotone. + leg (AKPIN at F + 12, TESTP at F + 20) 0; - leg (TESTP at F + 14 then AKPIN at F + 16) 1, twin 1, release twin 1; sub-readings AKPIN at F - 20 reads 1, the WRPIN sweep gives the same string | **CLEARS-BEFORE-KNEE, F - A* = 3**, equal to the printed verdict. ANSWERED | no |
| CAP-S | C1 (P4 at 0, P5 at 13): knees P4 73, P5 86; C2 (P5 first): P4 86, P5 73; C2.P4 - C1.P4 = 13, C1.P5 - C2.P5 = 13, lane skew (P5 - P4 - 13) in C1 = 0; twins +1, XFI 1 | held | no |
| D g1 counter_starts_at_dir | APART (P4 WRPIN/WXPIN at 0/2, P5 at 13/15, one DIRH at 24, one AKPIN at 26): knees P4 157, P5 157; TOGETHER 157, 157 (B = 0); SHIFT (P5's four instructions 13 later): 137, 150 (KD 13 = B + 13). Every knee = DIRH frame + 133 (APART 24 + 133, SHIFT P4 4 + 133, P5 17 + 133). Twins +1, release 0 | **STARTS-AT-DIRH** (KD = B, + leg KD = B + 13), equal to the printed verdict. ANSWERED (SINC2 filtering, 64 clocks only) | no |
| D sub-readings | IN in reset at frame 20: 0 on both pins in 3 of 3 runs; W (WRPIN VIO to P5 at 120 with DIR high, AKPIN P4 at 122): next knees P4 221, P5 221, difference 0, in 3 of 3 runs (221 = 157 + 64: P5's window was not restarted by the WRPIN) | PRINTED | no |
| S3 (SINC3) g1 sinc3_integrators | start 1 / start 2 first reports per run: run 1 `$0000_0E46` / `$0162_1447`; run 2 `$0506_06F7` / `$0556_5247`; run 3 `$0799_A80F` / `$04E5_BC47`: start 2 differs from start 1 in 3 of 3; POS (A low at start 2) differs in 3 of 3; start 3 (after 1,000 clocks) differs from start 1 in 3 of 3; computed sample `$0000_8000` = 32^3 in every run; samples equal and spacing 32 flags yes; first rise 42 after the DIRH stamp in every start | **FIRST-REPORT-DIFFERS**, equal to the printed verdict. ANSWERED | no |
| S2 (SINC2 filtering) | start 1 / start 2: run 1 `$0688_E873` / `$0013_E195`; run 2 `$0017_969D` / `$0017_9B95`; run 3 `$001B_84C9` / `$001B_5595`: differ in 3 of 3; POS differs; start 3 differs from start 1 in 3 of 3; sample `$0000_0400` = 32^2 | **FIRST-REPORT-DIFFERS**. ANSWERED | no |
| SP g1 adc_per_pin_spread | 12 pins x 12 reads. Z0 0..0 and Z1 8192..8192 on every pin; bracket Z0 < GIO < 4,096 < VIO < Z1 at every pin (both rails, pooled min and max); GIO set below VIO set at every pin. GIO pooled ranges 1,250..1,586 counts (0.153..0.193 of full scale); VIO 6,724..6,981 (0.821..0.852). All 66 GIO pairs have disjoint read sets, 64 of 66 VIO pairs. Widest disjoint pair, GIO: P12 (max 1,253) below P9 (min 1,576), gap 323; VIO: P4 (max 6,725) below P9 (min 6,979), gap 254; widest within-group range of pin means 252 (GIO, group P12-15) and 196 (VIO, group P8-11) counts (3.1 % and 2.4 % of full scale); group means range 104 (GIO) and 59-60 (VIO) | **PINS-DIFFER** for GIO (gap 323) and for VIO (gap 254), equal to the printed verdicts. ANSWERED (N = 1 chip, Rev C, own-group references only; VO-X-002 stays open). EF-024's single-pin GIO / VIO readings (about 20.5 k and 108 k of 131,072 = 0.156 and 0.824) fall inside these ranges | no |
| C g5-26 (printed) | In %00, %01, %10 (both GIO and VIO): C = 1 in 0 of 16 reads, Z[31] = 1 in 0 of 16, so C = Z[31] in 16 of 16 only because both are 0; RQPIN and RDPIN identical; 0 timeouts. In raw %11: C = 1 in 0 reads in both; Z[31] = 1 in 1 of 16 (GIO) and 12 of 16 (VIO), so C = Z[31] in 15 and 4 of 16 (the arithmetic equals 16 minus the Z[31] count); the raw rows carry the runs-differ mark (Z is the live bitstream) | PRINTED | no |

Unreproduced from the log: the nine reports of arm S beyond the first-report longs (the - leg's "samples equal" and "spacing 32" are printed flags), arm SP's FLOAT mean line (the 12 FLOAT reads per pin are not printed), the K-STAMP / stamp lines and the CAP-S "capture ran out" flags. I took them as printed.

Instruction check. SETSE1 on the pin's IN rise, WAITSE1 with a SETQ timeout (KB: with a SETQ the WC / WZ result reports the timeout; the log shows 0 timeouts in every row), AKPIN (the KB says a SETQ separated from AKPIN by other instructions is "not documented"; the ledger's EF-138 and the re-run C pj rows show it is not applied, and every Y, F, L and D row here behaved as an AKPIN on its own pin range), TESTP, RQPIN, WRPIN / WXPIN / DIRH / AKPIN with the pin-count field in bits 10..6 (KB AKPIN and the 11000 page: `#4 | 1 << 6` is P4..P5), WRFAST `#0` and `RDFAST #0` (both the waiting form, E7 n/a), ALTD with immediate `#S` and no AUGS before it (E2 n/a), GETCT without WC (E3 n/a), no SETQ block transfer with an ALTx between (E1 n/a), no DAC-noise mode (E6 n/a).

Disagreements with served claims in this program: **arm Y contradicts Silicon Doc :4387 and the served page `smart-pin-11000-adc-internal-clock.yaml` (registers.y_register.bits_13_0 and detailed_description.timing)**: both say that for X[5:4] > %00 a WYPIN after WXPIN replaces the period with "the arbitrary value in Y.[13..0]"; in raw mode (X[5:4] = %11) at Y = 600, 2000 and 16383 the period is 88, 464 and 511, and Y = 0 gives 512. The served rule holds at Y = 32, 100, 511, 512 and in SINC3 at 320 (+ leg). Not tested: SINC2 filtering or SINC3 above 512 (the served page limits SINC3 to 512 clocks; SINC2 filtering to 11,585), WYPIN with DIR high. The From-Chip hint behind VO-J-092 ("sinc_raw_mode_counter_9_bits") is supported for the raw mode. The served page's "Not documented: the C flag of RDPIN in this mode" is not contradicted: C read 0 in every read (arm C).

## Closing table

| Program | Arm | Verdict | VOID |
|---|---|---|---|
| pn | AF / DEF, filt0..3 (EF-227) | REPRODUCED (19 of 19 equal; power-cycle premise rests on the arbiter) | no |
| pn | SEL (EF-226) | REPRODUCED | no |
| pn | ID, filt1..3 tap 0, four lengths (EF-226) | REPRODUCED (24 of 24) | no |
| pn | T3, filt1..3 tap 3 (EF-226) | REPRODUCED (96 of 96) | no |
| pn | LADX, taps 5..7, N = 3, 5 (EF-225) | REPRODUCED (66 of 66 at c = 4; e 6, 22, 54) | no |
| pn | LAD taps 1..7, BAND (EF-225, EF-244) | REPRODUCED (568 of 568; c = 4; e 1, 0, 2, 14, 6, 22, 54; band exact) | no |
| pn | SWEEP / LONG (EF-245) | REPRODUCED (750 of 750; only c = 4 fits at 15 taps) | no |
| pn | FT / LONG vs filt0 (EF-246) | REPRODUCED (228 of 228; 480 of 480) | no |
| pn | frames, SRC vs REF (EF-247) | REPRODUCED (1,792 of 1,792; 4,120 edges) | no |
| pn | CTLT, CTLP, NIB | REPRODUCED (0; 3 / 4 / 6 / 9; +1 sample per clock) | no |
| pn | CTLT3 construction T tap 3 | REPRODUCED-WITH-DIFFERENT-CONSTANT (35 against 37) | no |
| vo-j-005r | Gate A 4P / 8P / 16P | REPRODUCED (18 of 18) | no |
| vo-j-005r | Gate O | REPRODUCED (low nibble first, decided at try 1) | no |
| vo-j-005r | Gates C, D | REPRODUCED (1 / 40; 1 / 10 / 10 / 0) | no |
| vo-j-005r | Ladder E 4P, 8P, 16P | REPRODUCED (15 of 15 rungs EXACT 4 of 4) | no |
| vo-j-005r | Skew control and tap 0 at 2 / 3 / 5 / 8 flip-flops | REPRODUCED (0; 3, 4, 6, 9) | no |
| vo-j-005r | Skew engagement (5 flip-flops, tap 3) | REPRODUCED-WITH-DIFFERENT-CONSTANT (41 against 37) | no |
| BV-11 | B VO-J-095 | BUSY-CLEAR-AFTER-STOP-END-ISSUE, E = -4 issue clocks (issue frame only, see R4-U1) | no |
| BV-11 | Z g3 6 | PRINTED (rotate-right shifter values, ninth shift at k = 85) | no |
| BV-11 | U g3 16 | REPLACED | no |
| BV-11 | V g3 17 | NO VERDICT (V_NEG leg failed, D2 not shown) | **yes** |
| BV-12 | Y VO-J-092 | AS-SD at Y 32, 100, 511, 512; NOT-AS-SD-AT Y 600, 2000, 16383 (period = ((Y - 1) mod 512) + 1) | no |
| BV-12 | CAP-T, CAP-S | held | no |
| BV-12 | F g5-9 | KNEE-AT-F 37 (exact) | no |
| BV-12 | L g5-9 | CLEARS-BEFORE-KNEE (F - A* = 3) | no |
| BV-12 | D g1 | STARTS-AT-DIRH | no |
| BV-12 | S3 g1 | FIRST-REPORT-DIFFERS | no |
| BV-12 | S2 g1 | FIRST-REPORT-DIFFERS | no |
| BV-12 | SP GIO g1 | PINS-DIFFER (gap 323) | no |
| BV-12 | SP VIO g1 | PINS-DIFFER (gap 254) | no |
| BV-12 | C g5-26 | PRINTED (C = 0 in every read) | no |

VOID list: BV-11 arm V only. No arm of any program ran on a pin above P31 or on an unintended pin. No CONTRADICTED within the ledger; one contradiction of a served claim (BV-12 arm Y against SD:4387 and the 11000 page).

## Findings not explained (for the register; not chased)

- **R4-U1** (BV-11 Z and B): the ninth Z shift and the first busy-clear read share k = 85; the pad-to-Z delay is 4 or 12 clocks on the same 8-clock grid, and the log cannot tell which, so whether busy clears at the stop bit's start or end in the pin's own frame is open (above).
- **R4-U2** (BV-11 V): Z low 24 bits vary run to run and between near-simultaneous RQPIN and RDPIN reads; the - leg compares the whole long and fails on them (above).
- **R4-U3** (BV-12 Y): raw-mode period = ((Y - 1) mod 512) + 1, a 9-bit period counter; whether the same wrap holds in SINC2 / SINC3 filtering above 512 is not measured.
- **R4-U4** (BV-12 S): start 1's first report differs between fresh-cog runs (S3 `$0000_0E46`, `$0506_06F7`, `$0799_A80F`; S2 `$0688_E873`, `$0017_969D`, `$001B_84C9`) with the same set-up and the same first rise (42 clocks after DIRH), although each run ends with DIRL and WRPIN #0: integrator state seems to survive a reset across cogs, which is wider than the arm's own question (start 2 against start 1 inside one run).
- **R4-U5** (BV-12 probe): cog 0 reads the undriven P4, P6, P10 and P12 as 1 by both PINREAD and INA, while a fresh engine cog reads the same pins 0 by TESTP and INA, before any drive. The probe judges only the driven reads. Same family as re-run C's U2 (INA all ones on unattached pins in the pj rig).
- **R4-U6** (BV-12 D sub-reading W): a WRPIN of a new reference to P5 with DIR high did not move P5's next knee (221 on both pins in 3 of 3 runs).
- **R4-U7** (BV-12 L): an AKPIN issued up to three clocks before the first TESTP that reads IN high (A = F - 3 .. F - 1) leaves IN low at F + 14; at F - 4 and earlier IN reads high. The issue-to-effect offset is not measured, so no clock count is claimed beyond "issue frames".
- **R4-U8** (BV-12 C): C reads 0 in every read of every sub-mode, in raw mode also where Z[31] = 1 (1 of 16 reads at GIO, 12 of 16 at VIO). In %00..%10 "C = Z[31]" in 16 of 16 is trivial.
- **R4-U9** (vo-j-005r, closes RERUN-C U1): gate O now decides on silicon at try 1 (first MON_R edge index 4 then 3). The cause named in the rig review (edge parity against the byte, changed by delaying the sampler) is consistent with the two try lines; it is not shown that the WYPIN-delay form was the earlier cause.

## Not checked

- `analysis/RERUN-4.md` (excluded by instruction) and the second half of `rig-review/BV-12.md` (read only through its header text in the program, not its rounds).
- The pn AF cells' power-cycle premise (no evidence in the log).
- K0 / K1 / K-STAMP / K-FRAME flags of BV-11 and the stamp and capture-ran-out flags of BV-12, arm S's nine reports, arm SP's FLOAT reads: printed summaries only.
- The reference calibration of the ADC arms beyond the run's own Z0 / Z1 and GIO / VIO (no external voltage; VO-X-002).
- The 32-pin capture rung, other bases of the vo-j-005r ladder, other bit periods and word sizes of BV-11.

## Commands

```
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/r4b/pn2.py  bench/logs/headless_261215-235830.log
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/r4b/vo2.py  bench/logs/headless_261216-000120.log
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/r4b/bv11.py bench/logs/headless_261216-000123.log
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/r4b/bv12.py bench/logs/headless_261216-000127.log
```

Run from `campaigns/2026-12-from-chip-bench` (or give absolute log paths). The scripts take the log path as their only argument and write nothing. The scratchpad is a temporary directory; say where the arbiter wants them kept.
