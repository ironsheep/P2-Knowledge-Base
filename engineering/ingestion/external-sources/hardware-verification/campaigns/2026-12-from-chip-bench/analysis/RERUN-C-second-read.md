# Re-run C: second reader

Second, independent reader of the twelve re-run C logs of 2026-12-15 (run 21:44, `bench/run-summary.md`). Written without opening `analysis/RERUN-C.md`. Read against: `rig-review/RERUN-C.md` (rig changes), `bench/manifest-rerun-c.txt`, the ledger entries in `P2-EMPIRICAL-FINDINGS.md`, the rig sources, and the P2KB errata page (`p2kbArchSiliconErrata`, E1-E7).

Logs are in `bench/logs/`, named `headless_261215-HHMMSS.log`. Every figure below was recomputed from the raw log text by throwaway scripts in the reader's scratchpad (`python3 -I`); the commands are at the end. The scratchpad is not part of the repo.

Classes: REPRODUCED, REPRODUCED-WITH-DIFFERENT-CONSTANT, CONTRADICTED, VOID, plus NOT RE-RUN where the rig has no cell for the clause.

## Log integrity (all twelve)

| Log | Rig | Size (B) | N declared | N counted (Cog0 lines after the rig's own INIT, before the end-of-report line) | END | `[CUT]` | Abort or premise-fail path |
|---|---|---|---|---|---|---|---|
| 214424 | test60 | 1,658 | 2 | 2 | yes | 0 | none |
| 214425 | test61 | 1,651 | 2 | 2 | yes | 0 | none |
| 214427 | test62 | 1,667 | 2 | 2 | yes | 0 | none |
| 214428 | test63 | 1,667 | 2 | 2 | yes | 0 | none |
| 214430 | batch1 | 1,933 | 5 | 5 | yes | 0 | none |
| 214431 | test50 | 1,784 | 3 | 3 | yes | 0 | none (CONFIRMED path, not INCONCLUSIVE) |
| 214434 | test72 | 1,865 | 5 | 5 | yes | 0 | none (PASS line) |
| 214435 | test73 | 2,040 | 6 | 6 | yes | 0 | none (normal path, 6 lines, not the 4-line STALL path) |
| 214436 | vo-j-005r | 11,962 | 75 | 75 | yes | 0 | **yes: 2 RIG FAIL lines (gate A 4P / gate O), 4-pin mode and the whole skew arm withheld** |
| 214438 | f361-f564 | 4,009 | 26 | 26 | yes | 0 | none |
| 214440 | pn | 545,348 | 1,895 | 1,895 | yes | 0 | none (no STOP; all gates 1; 1,586 runs, 0 HUNG) |
| 214717 | pj | 279,523 | 1,320 | 1,320 | yes | 0 | none (3 `NOT RUN` lines are by design) |

The sizes in the summary table agree with the builds listed at run-summary line 458-469. All twelve logs end with `=== END ===` followed by the end-session line.

Only vo-j-005r took a RIG FAIL path. By the rig's own design a failed mode is withheld and the others run on, so its 8-pin and 16-pin arms stand on their own gates, but its 4-pin ladder and its skew arm are VOID (section vo-j-005r below). The arbiter may prefer to void the whole rig; the table gives the split.

## test60, test61, test62, test63 (EF-011)

Raw values: test60 old=0 new=1; test61 old=200 new=200; test62 old=0 new=1; test63 old=305 new=305. Own verdict from the two counts (new>0 and old=0 is REQUIRED; both>0 is SAFE): REQUIRED, SAFE, REQUIRED, SAFE.

Independent check of the counts from the rig constants: test61 window 20,000,000 clocks / (2^32 / 42,950) = 200.0; test63 window / 65,536 = 305.2. Both match.

**Class: REPRODUCED**, every constant identical to the fact line (PASS-REQUIRED 0 -> 1, PASS-SAFE 200/200, PASS-REQUIRED 0 -> 1, PASS-SAFE 305/305). The rigs count their own pin's IN flag, so no OUT->pin->IN path is in the number.

Limit (not new): EF-011 also cites `test4` (transition); it is not in this manifest, so the transition clause stays unre-run.

Errata: all four use `getct` without WC (E3 does not apply). test63 uses the DAC-noise mode %00001 with DAC_MODE and TT = %00 and raises OUT through PINHIGH: that is E6's configuration, but E6 concerns the ADC running (read-back value), and the rig counts the IN sample flag, which pulsed 305 times in the window, so E6 neither applies nor is contradicted.

## iosp-titus-verification-batch1 (EF-012, EF-013, EF-014)

| Test | Raw | Own verdict | Ledger | Class |
|---|---|---|---|---|
| RA-06 (EF-012) | running 200, after 0 | reset with no DIR cycle: yes | 200 / 0 | REPRODUCED |
| RA-12 (EF-013) | Y=0 events 0, control (Y>0) 200 | static: yes | 0 / 200 | REPRODUCED |
| RA-17 (EF-014) | period 65,542 clocks | inside the rig's band 65,000..66,072: yes | 65,534 | REPRODUCED-WITH-DIFFERENT-CONSTANT (+8) |

RA-17 note: both readings are within 8 clocks of 65,536 and the program's poll loop is TESTP (2) + a not-taken JMP (2) + DJNZ (4) = 8 clocks, so a period taken between two polled detections has a quantum of about 8 clocks. That the change is 8 is consistent with it but is not proven; the claim ("about 65,536") holds both times. There is no pin path in the number (own IN flag).

Errata: E6 as for test63 (RA-17 is the same mode); no other.

## test50 (EF-015)

Raw: ok1 = 1, Z1 = 99,949,008, ok2 = 1, Z2 = 99,999,239. The second measurement arrived, so CONFIRMED.

Independent check: 1,000 NCO cycles at Y = 42,950, X = 1 is 1000 x 2^32 / 42,950 = 99,999,238.6 clocks; Z2 is 99,999,239 (0.4 off). Z1 is 50,231 clocks shorter, about half an NCO cycle: the timer starts mid-cycle, which depends on the Spin2 time between `WYPIN(SRC)` and `PINHIGH(TMR)` (about 231 clocks by the arithmetic, not measured).

**Class: REPRODUCED-WITH-DIFFERENT-CONSTANT** for Z1 only: 99,949,008 against 99,949,010 (-2). Z2 is identical (99,999,239). The two-clock change is in the start phase set by Spin2 statement timing, not in the measured claim; the fact line (two successive measurements both arrive) is reproduced. The timer reads the +1 neighbour pin, which is a pin path, and the steady Z2 did not move.

The hang limit (300 s) was not needed (the run took 1.9 s).

## test72 (EF-019 proof a)

Raw: T = 2,000; offsets 1,580 1,580 1,580 1,580; offset/T x 1000 = 790 x 4; spread 0. Own lock test (T in 1,900..2,100, spread <= 50, cluster in 700..800): passes.

**Class: REPRODUCED**, constants identical to the fact line (T = 2,000, 1,580 clks x 4, spread 0). The relative routing (-2, -1, -3) is unchanged by the pin move, and the offset did not move.

Unexplained, recorded as finding U4: the offset is 80 clocks (4.0 % of T) above the ideal three-quarter period of 1,500, and the same 80 on P40-P43 and on P4-P7. The ledger calls it "a fixed ~4% measurement/edge-definition offset". The source starts the two NCOs with two separate Spin2 calls (`WYPIN(NCO_A, yval)` then `WYPIN(NCO_B, yval)`); a Spin2 call gap of about 80 clocks (0.4 us) would produce exactly this and would also be perfectly stable. This is a hypothesis, not tested; if right, the offset is a start-order skew of the rig and the ledger's explanation is wrong, but the claim (the pair starts and stays locked) stands either way.

## test73 (EF-019 proof b)

Raw: steady gaps 1,600 1,600 1,608 1,616 (spread 16); warm-up gap 1,768; IN after prime word 0 and before the clock = 0. Own test (all within 1,600 +- 200, spread < 100): passes.

**Class: REPRODUCED-WITH-DIFFERENT-CONSTANT.** Ledger: 1,584 1,584 1,592 1,600 (spread 16). Each position is +16 clocks, mean 1,606 against 1,590; the spread is the same 16 and the claim (steady, gapless cadence of about 1,600 clocks per 8-bit word) holds. The gaps are timed by a Spin2 poll loop and are multiples of 8, so the 16-clock shift is poll quantization; the pin path (clock on the +1 neighbour through `P_PLUS1_B`) is in the word time, which stayed at about 1,600.

Observation U3: the source comment expects `IN = 1` after the prime and before the clock ("buffer empty, no clock -> expect 1 (ready)") and the log reads 0; the header string says "0 = word held in buffer at rest; informational". It gates nothing. The ledger scope note on (b) (cadence, not content) still stands.

## test-vo-j-005r (EF-095)

Gate results from the raw lines:

| Item | New (P16..P31, base P16, group %010) | Old (log `debug_261009-123908`, P32..P47) |
|---|---|---|
| Gate A, six static patterns, 4P / 8P / 16P | each 6 of 6 exact, bytes 512 / 1,024 / 2,048, lane N = P(16+N) | same |
| Gate O (4-pin nibble order) | **8 captures, both orders exact in 8, neither in 0: undetermined** | decided at capture 1: low nibble first |
| C (no streamer) | P16 own IN changes 1; P17 routed neighbour changes 40 | 1 / 40 |
| D (4-pin 1:1 burst) | BUS lane 1 edge, MON_R 10, MON_F 10, NULL 0 | 1 / 10 / 10 / 0 |
| Ladder 4P (1:16 .. 1:1, 4 reps, interval = 64 / rate in samples, all bytes, no late, NULL silent) | **not run: VOID** | EXACT at every rung |
| Ladder 8P | EXACT 4 of 4 at all five rungs, intervals 4, 8, 16, 32, 64 | same |
| Ladder 16P | EXACT 4 of 4 at all five rungs, intervals 4, 8, 16, 32, 64 | same |
| Skew arm (control, engagement, 2/3/5/8 flip-flops) | **not run: VOID** (every leg printed "the 4-pin mode failed gate A or O") | 0, 37, 3, 4, 6, 9 |
| PAD guard | 0 of 67 captures changed | 0 of 98 |

Classification by clause of the fact line:

- Sustained one sample per clock in the 8-pin and 16-pin modes: **REPRODUCED** (on the INA side, group %010; the original read the INB side group %100; this is a new measurement on a different group, as review NIT 4 said).
- The same in the 4-pin mode: **VOID** (gate O undetermined; the program withheld the 4-pin mode, which is its design for a failed gate).
- Filter of N flip-flops at tap 0 delays its lane by N + 1 clocks, from this rig: **VOID** (arm S withheld entirely).
- Gates C and D (documented IN rule): **REPRODUCED** (identical counts).

Nothing here is a contradiction: no reading disagrees with the ledger; the 4-pin readings are missing.

Cross-rig evidence for the withheld skew clause: the pn rig (below) re-measured the same facts at base P4 (group %000): unfiltered lane 0, filt0 tap 0 with 2/3/5/8 flip-flops 3/4/6/9 clocks on every edge of 15 construction-T runs (and of 10 construction-P runs), and the 5-flip-flop tap-3 construction-T runs read 37 on both edges (3 of 3). That reproduces EF-095's skew numbers and its engagement 37, but it is a different rig and the arbiter should say whether EF-095 may be cited on it.

Unexplained, finding U1 (gate O): the shift loop moves the burst one 1:16 sample (16 clocks) per capture; one sample later flips the parity of the edge position relative to the nibble pairs, so over eight captures at least one should have had an edge on an odd sample, where the high-first reading is not exact (my parity argument: swapping the two samples of every byte turns an edge at an odd position into extra edges). All eight read exact both ways. In the old log the order was decided at the first capture, so the shift path (`TJZ` / `WAITX`) has never decided anything on silicon. Either the shift does not move the burst against the sampler on this build, or the group change matters. I could not tell which from the logs. The nibble order itself is corroborated in this batch by the pn rig's NIB gate (edges at odd and even samples all decode cleanly low-nibble-first at base P4), so nothing in EF-095's claim depends on it.

Cosmetic: the line "RIG FAIL: A 4P - a static capture was not exact (or the order gate O failed)" fires although all six 4P static captures are exact (6 of 6); the cause is gate O only.

Errata: E3 not used (`GETCT` without WC); E7: both `WRFAST` calls use `#0` (D[31] = 0, the waiting form), not the no-wait form.

## test-f361-f564 (EF-105, capture clause)

Re-derived from the raw lines (base b, group g = (b - 16) / 4; S1 byte = nibble(1 << g) twice; S2 its complement; the swapped pattern exchanges groups 0 and 1):

- 4-pin: bases 16, 20, 24, 28 read groups 0, 1, 2, 3 under S1 and S2 ($11/$EE, $22/$DD, $44/$BB, $88/$77), rails $00 and $FF; swapped levels give $22, $11, $44, $88; the tail (base 20 under swapped levels) decodes as group 0, as it must. All as expected.
- 2-pin: bases 16..30 read pairs 0..7 ($00/$55/$AA/$FF for A, $00 then $55 for B), rails $00 and $FF; the tail (base 18) decodes as pair 0. All as expected.
- Plain pin P4: no worker 0, alive 1 then 1, stopped 0 (released).
- Smart pin P5 with monitor P6 (A from -1): quiet 0, alive 200 and 200, **stopped 0**, DIR raised by cog 0 **200**, after WRPIN 0 gives 0, cog 0 holding DIR **200 and 200 after the stop**, DIR dropped 0. Expected change count in 20 ms with one transition per 100 us: 200.

**Class: REPRODUCED** for the capture clause and for the COGSTOP arms (same counts 0 / 200 / 0 / 200 / 0 / 200 / 0 as the fact line). It is re-based, not identical in coverage: bases 16..28 and 16..30 in groups %010 / %011, not 32..44 / 32..46 in %100 / %101 (review NIT 3); the limit "Bases in P32..P47 only" must be restated, not carried. The wrap-around group %101 is no longer in this rig (EF-228 covers it separately).

Errata: no hub FIFO no-wait form (`wrfast #0`), no GETCT WC.

## test-evidence-trust-pn-filter-lag-wrap-order (EF-225, EF-226, EF-227, EF-244, EF-245, EF-246, EF-247 clause 2)

Parsed: 1,586 RAW lines (CTLT 18, NIB 4, CTLP 10, SEL 8, LAD 568, FT 228, SWEEP 110, LONG 640), all parsed. For every run I recomputed each edge's lag from the REF and FX edge lists ((FX sample - REF sample) x K) and compared it with the printed lag: 0 differences; edge directions agree on every edge; every run passes my own CAR-style test (done, bytes full, no late, pad intact, NUL lane silent).

Model reading (EF-244): lag = (N-1) x P + ((P/2 - c - psi) mod P) + 2, psi = (target phase + the printed g - tr) mod P.

- Taps 1..7 (P = 2..128), filt0, every phase at lengths 2 and 8 (and all four lengths at taps 1..4): the printed lags fit one integer c at each tap: c = 0 (taps 1, 2), 4 (taps 3..7); that is c = 4 modulo each tap's period. All cells in band. 568 of 568 LAD runs fit.
- Band fill: every tap and length measured fills (N-1) x 2^T + 2 .. N x 2^T + 1 **exactly**, including taps 5..7 (the new LAD covers all 32, 64, 128 phases at lengths 2 and 8; the earlier run had 11 phases there and "stayed inside").
- Taps 8, 9, 11, 12, 13, 15, 16, 17, 18, 20, 21 (SWEEP, filt0, 2 flip-flops) and taps 10, 14, 19, 22 (LONG, filt0..filt3, 2/3/5/8 flip-flops, 10 phases each, wrap pair included): 750 of 750 cells within one sample (|lag - model| < K) of the model at c = 4; the worst ratio is 0.998 K at tap 19 and 0.9999 K at tap 22, so the criterion is a loose one at the top taps (the whole band there is 128 samples wide).
- c is fixed to the clock: scanning c' = -196..204 at each tap 8..22 and requiring every cell of that tap to fit leaves only c' = 4 at every one of the 15 taps. At every tap the wrap pair (phase index 8, 9) reads the band's two ends: lag at index 8 = the least, at index 9 = the greatest (for example tap 22, 2 flip-flops: 128 and 256 samples).
- Frames over all 1,568 construction-P runs: g - target = 6 in 1,568 of 1,568; the fall frame gf - tf = 6 in 1,568 of 1,568; XINIT frame -6 in 1,568 of 1,568; the target's low bits equal the planned phase.
- SRC own IN against REF (relative -1): 818 runs at one sample per clock, **3,272 edges, 0 differ** in sample or direction.

Clause by clause:

| Entry | Fact line | New raw values | Class |
|---|---|---|---|
| EF-225 | filt0 taps 1..7, N = 2, 3, 5, 8: lag (N-1)2^T + 2 + D, D = (e_T - phi) mod 2^T; e = 1, 0, 2, 14, 6, 22, 54; no single e; range filled exactly at taps 1-4, inside at 5-7 | e per tap from the raw lags in the target-phase frame: **1, 0, 2, 14, 6, 22, 54** (identical); inconsistent across taps in that frame (e_7 = 54 against e_1 = 1 differ modulo 2); range filled exactly at **all seven** taps (now with full phase coverage at 5-7) | REPRODUCED (e identical; the "inside" at 5-7 became "exact" because the coverage grew, not a contradiction) |
| EF-226 | %FFF = %1rr reads filter r; HUBSET words $4000_0080 / _0100 / _0180 + L << 5 + T; filt1..3 equal filt0 at tap 0 (N + 1 at four lengths) and at tap 3 | SEL 8 of 8 runs lag 3 on every edge for r = 0..3; HUBSET and FX WRPIN words decode as $4000_0000 + (r << 7) + (L << 5) + T and $6000_0000 \| ((4 \| r) << 21) in 1,586 of 1,586 runs; equality at **other** taps: 228 of 228 FT runs have edge lists identical to filt0's at taps 1, 2, 4..7 | selector and words: REPRODUCED. Tap 0 at four lengths and tap 3 for filt1..3: **NOT RE-RUN** (this rig has no such cells; only filt0 is run at tap 3) |
| EF-227 | at program start after a load, the four filters equal the Table 30 settings | the rig has no as-found cells (the source sets all four filters before every run and restores Table 30 at the end; "DEF0..3" are only the restore words) | **NOT RE-RUN**; the entry stays void |
| EF-244 | c = 4, one constant for taps 1..7; range filled at lengths 2 and 8 at every phase of 1..7 and at all four lengths at 1..4 | c = 4 at every tap; fill as stated | REPRODUCED (identical, same c) |
| EF-245 | model with c = 4 predicts taps 8..22 within one sample; c fixed to the clock; wrap pair | as above; c' scan leaves c' = 4 only | REPRODUCED |
| EF-246 | filt1..3 equal filt0 cell for cell at taps 1, 2, 4..7 and at 10, 14, 19, 22 (480 cells) | 228 of 228 FT cells edge-for-edge equal; 480 of 480 LONG cells, each fits the model and its lag list is **exactly** equal to filt0's (largest difference 0 samples) | REPRODUCED |
| EF-247 clause 2 | SRC own IN sampled with REF on 3,272 of 3,272 edges | 3,272 edges, 0 differ | REPRODUCED |
| EF-247 clause 1 (extra) | GETCT after DRVH / DRVL returns target + 6, 1,568 of 1,568 runs | 6 in 1,568 of 1,568 (rise), 6 in 1,568 of 1,568 (fall) | REPRODUCED |

Tap-0 controls (EF-095's numbers, in this rig): unfiltered 0; filt0 L0..L3 tap 0 3, 4, 6, 9 on every edge of 15 CTLT and 10 CTLP runs; construction-T tap 3, 5 flip-flops: 37 on every edge (3 of 3), inside the 34..41 of the ladder.

The pins moved from P32..P35 on OUTB/DIRB to P4..P7 on OUTA/DIRA; none of c, the frame 6, or the e values changed. The pn rig is thus as strong a reproduction as the data allow for its entries, except EF-226 (tap 0, tap 3) and EF-227.

Errata: E3 (GETCT upper long): the rig uses GETCT without WC; the run lasted 157 s, crossing about seven wraps of the low long (21.47 s each at 200 MHz); each target is the CT low long plus an offset and every P divides 2^32, so the phase arithmetic is not disturbed by a wrap. E7: `wrfast #0` only. E1, E2, E4, E5, E6: not exercised.

## test-evidence-trust-pj-setq-spans (EF-138, WRPIN / WXPIN / WYPIN / AKPIN arms)

From the 359 CASE lines (3 repeats of 32 trials each, as before) I re-derived, for each of the four instructions and each of the eight layouts (NOSQ, FIELD, S0, S1, S2, S4, CANC, SKIP): the pins covered by the span from the mask popcount, the pins that actually changed from the raw `INA` (WRPIN, WYPIN, AKPIN) or `Z` words (WXPIN) of the first trial, the intervening-instruction count c_n and Q after. All 32 cases:

- NOSQ: 1 pin, c_n 0, Q after 2 (NOT TAKEN).
- FIELD (count 3 in the span's own field): 4 pins, c_n 0, Q after 2 (TAKEN).
- S0 (adjacent SETQ #3): 4 pins, Q after 3 (TAKEN).
- S1, S2, S4, CANC, SKIP: **1 pin each, Q after 3**, c_n = 1, 2, 4, 0, 0 (NOT TAKEN: the SETQ is not applied; the intervening ADDs ran, or did not, as laid out).
- Three repeats identical in every case; pins that changed equal the pins covered; the probe line reads Q = 2 in all six repeats for each instruction and "premise held".

Raw shapes agree with the ledger's with the pin moved: WRPIN S1 `INA $FFFF_FFFF -> $FFFE_FFFF` (P16 fell; old `INB $3FFF_FFFF -> $3FFF_FFFE`, P32), S0 `-> $FFF0_FFFF` (four pins); WXPIN S1 `Z of P16: $5A00_0000 -> $C3C3_0000`, P17..P23 unchanged (old: Z of P32 `$C3C3_0000`, P33..P39 `$5A00_000k`); WYPIN S0 four pins.

**Class: REPRODUCED** for WRPIN, WXPIN, WYPIN and AKPIN in S1, S2, S4, CANC and SKIP (20 of 20 NOT TAKEN, Q after 3), with the controls (probe Q = 2, S0 TAKEN, NOSQ NOT TAKEN, FIELD TAKEN) held. The 40 other instructions (DIRx, OUTx, FLTx, DRVx on P8..P11 and BITx) were also re-read in this run and are NOT TAKEN in all five layouts (200 of 200); the run's SUMMARY line is "S1 all 44 spans: 0 44 0 0 0". The log has 359 CASE lines and 297 VERDICT lines, equal to the ledger's counts. The mask shapes for the DIRx..DRVx family are absolute bits now (TAKEN `$0000_0F00`) as the header says; read by class, not by mask.

Not re-run (by design, `NOT RUN` x3): the EF-202 / EF-203 register block (DIRB, OUTB, INB); it was not in the list, and those entries stay void.

Errata: E1 (SETQ block transfer with ALTx / AUGS / AUGD between): the spans are not block transfers and have no ALTx between, and the rig's deliberate E1 arms (`k_e67`, `k_oor`) are unrelated to these results. E3: `GETCT` without WC. E7: `rdfast #0`, the waiting form.

Observation U2: `INA` reads `$FFFF_FFFF` before the span in every pin-instruction case: P0..P7 and P24..P31 (nothing attached, P0-P2 wired together) and P8..P15 with DIR low read 1 in this rig, which has no weak-low CERT as the pn rig does. A floating or leakage high is the likely reading, but the rig's verdicts do not depend on those pins (they read DIRA / OUTA registers, or P16..P23 whose premise is gated), so nothing is affected.

## Findings not explained (for the register)

- **U1**: vo-j-005r gate O never decided in 8 shifted captures (above). The shift path has no silicon history before this run. Open.
- **U2**: pj `INA` all ones on unattached pins (above). Open, low weight.
- **U3**: test73 `IN` after the prime reads 0 while the source comment expects 1 (above). Open, gates nothing.
- **U4**: test72 offset 1,580 against the ideal 1,500; the ledger's "measurement / edge-definition offset" is untested, and a Spin2 start gap of about 80 clocks between the two `WYPIN` calls would explain it. Open.
- **U5**: test73 gaps +16 against the old run and RA-17 +8, test50 Z1 -2: all in the Spin2 poll or start timing of rigs that time with it; unexplained in detail, not contradictions.
- **U6** (rig text): the vo-j-005r `RIG FAIL: A 4P` message names gate A although only gate O failed.

## Closing table

| Rig | Entries | Class | New values | VOID |
|---|---|---|---|---|
| test60 | EF-011 | REPRODUCED | old 0, new 1 (PASS-REQUIRED) | no |
| test61 | EF-011 | REPRODUCED | 200 / 200 (PASS-SAFE) | no |
| test62 | EF-011 | REPRODUCED | old 0, new 1 (PASS-REQUIRED) | no |
| test63 | EF-011 | REPRODUCED | 305 / 305 (PASS-SAFE) | no |
| batch1 RA-06 | EF-012 | REPRODUCED | running 200, after 0 | no |
| batch1 RA-12 | EF-013 | REPRODUCED | Y=0 0, control 200 | no |
| batch1 RA-17 | EF-014 | REPRODUCED-WITH-DIFFERENT-CONSTANT | 65,542 (ledger 65,534; band 65,000..66,072) | no |
| test50 | EF-015 | REPRODUCED (Z1 constant differs by -2) | Z1 99,949,008, Z2 99,999,239 (ledger 99,949,010, 99,999,239) | no |
| test72 | EF-019 (a) | REPRODUCED | T 2,000; 1,580 x 4; spread 0 | no |
| test73 | EF-019 (b) | REPRODUCED-WITH-DIFFERENT-CONSTANT | steady gaps 1,600 1,600 1,608 1,616 (ledger 1,584 1,584 1,592 1,600); spread 16 both | no |
| vo-j-005r | EF-095 | 8P and 16P ceiling, gates C and D: REPRODUCED. 4P ceiling and skew clause: VOID | 8P and 16P EXACT 4 of 4 at 1:16..1:1; C 1 / 40; D 1 / 10 / 10 / 0; gate O undetermined (8 of 8 both-exact) | **partial: 4-pin mode and the whole skew arm** |
| f361-f564 | EF-105 (capture clause, COGSTOP arms) | REPRODUCED | 4P bases 16/20/24/28 read groups 0..3, 2P bases 16..30 read pairs 0..7; plain 0, 1, 1, 0; smart 0, 200, 200, 0, 200, 0, 200, 200, 0 | no (limit "P32..P47 only" must be restated as P16..P31) |
| pn | EF-225 | REPRODUCED | e = 1, 0, 2, 14, 6, 22, 54; band exact at taps 1-7 | no |
| pn | EF-226 | selector and words REPRODUCED; tap 0 and tap 3 equality for filt1..3 NOT RE-RUN | SEL lag 3 x 8; words 1,586 of 1,586; FT 228 of 228 | tap 0 / tap 3 clauses not re-run |
| pn | EF-227 | NOT RE-RUN | none (no as-found cells in the rig) | yes, stays void |
| pn | EF-244 | REPRODUCED | c = 4 at taps 1..7 | no |
| pn | EF-245 | REPRODUCED | 750 of 750 cells within one sample at c = 4; only c' = 4 fits | no |
| pn | EF-246 | REPRODUCED | 228 of 228 FT; 480 of 480 LONG (lag lists equal) | no |
| pn | EF-247 clause 2 | REPRODUCED | 3,272 edges, 0 differ | no |
| pj setq-spans | EF-138 (WRPIN, WXPIN, WYPIN, AKPIN) | REPRODUCED | 20 of 20 NOT TAKEN, Q after 3; controls held | no (register block EF-202 / EF-203: NOT RUN, stays void) |

No contradiction in any rig.

## Commands

```
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/integrity.py
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/small.py
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/vo.py
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/f361.py
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/pn.py
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/pj.py
```

`integrity.py` prints a loose abort-pattern list (it matches words such as "stopped" and "STOP" in report text); read the counts, not that list. The scratchpad is a temporary directory; if the arbiter wants the scripts kept, say where.
