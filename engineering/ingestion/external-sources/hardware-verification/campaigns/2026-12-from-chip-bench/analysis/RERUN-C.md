# Re-run C - first read of the twelve moved rigs (2026-12-15, run 21:44)

First reader. Sources at HEAD 61058d90. Logs in `bench/logs/` (names below). Manifest `bench/manifest-rerun-c.txt`, rig review `rig-review/RERUN-C.md`, build sizes `bench/run-summary.md` (run 21:44:22).
Board: the bench P2 on PropPlug serial P6yh4spg (log shows `Prop_Ver G`; Rev C per the project record), 200 MHz (`_clkfreq`), `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless, loaded to RAM. The run summary lists no wire for this manifest; whether the P0-P2 wire was physically fitted is not recorded, and no rig touches P0-P3.
Every number below was re-derived by the scripts listed at the end (`python3 -I`, scratchpad), not copied from a printed verdict line unless the section says so.

Class key: REPRODUCED (same claim, same numbers within the entry's stated tolerance) | REPRODUCED-WITH-DIFFERENT-CONSTANT | CONTRADICTED | VOID | PARTIAL (some clauses reproduced, the rest not measured by this run).

## 0. Log integrity, all twelve (script 1)

| Rig | Report lines counted | `end of report: N` | END once | `[CUT]` | `.bin` on disk = run-summary | Abort path taken |
|---|---|---|---|---|---|---|
| test60 | 2 | 2 | yes | no | 9,815 | no |
| test61 | 2 | 2 | yes | no | 9,812 | no |
| test62 | 2 | 2 | yes | no | 9,824 | no |
| test63 | 2 | 2 | yes | no | 9,828 | no |
| batch1 | 5 | 5 | yes | no | 10,382 | no |
| test50 | 3 | 3 | yes | no | 9,830 | no |
| test72 | 5 | 5 | yes | no | 10,083 | no |
| test73 | 6 | 6 | yes | no | 10,238 | no |
| vo-j-005r | 75 | 75 | yes | no | 22,982 | **partly: two RIG FAIL lines (gate A 4P, gate O), the 4-pin mode and every S leg are VOID; 8-pin and 16-pin ran** |
| f361 | 26 | 26 | yes | no | 13,415 | no |
| pn | 1,895 | 1,895 | yes | no | 28,438 | no (all gates CFG CERT CW CTLT NIB CTLP SEL CTLT3 GPH CFIX = 1; 1,586 runs, 0 HUNG) |
| pj | 1,320 | 1,320 | yes | no | 28,623 | no (`NOT RUN` x3 by design; the legend line names "RIG FAIL" but none printed) |

The `.bin` sizes are the files in `bench/build/` compared with run-summary; I did not rebuild them (see NOT CHECKED). The log itself carries no size.
Every report line in every log is a `Cog0` line (no stray system line inside the count).

## 1. test60 / test61 / test62 / test63 - EF-011 (pin P4)

Raw: test60 old 0, new 1; test61 old 200, new 200; test62 old 0, new 1; test63 old 305, new 305 (script 2).
Verdict re-derived from the two counts (`new>0 and old==0` PASS-REQUIRED; `new>0 and old>0` PASS-SAFE): test60 PASS-REQUIRED, test61 PASS-SAFE, test62 PASS-REQUIRED, test63 PASS-SAFE. Printed verdicts agree.
test63's 305 is the expected 20,000,000 / 65,536 = 305.2 sample-period IN events in the 100 ms window; test61's 200 is a 2 kHz NCO over 100 ms.
Ledger EF-011: pulse 0 -> 1 PASS-REQUIRED, NCO 200/200 PASS-SAFE, async-TX 0 -> 1 PASS-REQUIRED, DAC-noise 305/305 PASS-SAFE.
**Class: REPRODUCED**, all four, numbers identical. The `test4` (transition) arm cited by EF-011 is not in this manifest and stays void (rig review MINOR 3); the re-filing must say test60..63 only.
Errata: no E1-E7 instruction here (plain `GETCT` without WC for the window, no SETQ, no FIFO). E6 (DAC-noise `%00001` TT=00 and OUT) concerns the ADC reading; test63 counts the sample-period IN flag, and EF-221 records IN still rising in the DAC modes at TT=00; not relied on.

Draft re-filing line, EF-011: *test60..test63 re-run on the bench P2 (Prop_Ver G, 200 MHz, pnut-ts v1.55.13 -d, no wire, RAM load, one run each, logs headless_261215-214424/-214425/-214427/-214428), one plain pin P4 per rig: pulse %00100 old order 0, universal order 1 (PASS-REQUIRED); NCO %00110 200 / 200 (PASS-SAFE); async-TX %11110 0 -> 1 (PASS-REQUIRED); DAC-noise %00001 305 / 305 (PASS-SAFE). The transition arm (test4) was not re-run and stays void. Replaces the void reading taken on P32.*

## 2. iosp-titus-verification-batch1 - EF-012, EF-013, EF-014 (arms RA-06, RA-12, RA-17, pin P4)

Raw (script 2): RA-06 running c1 = 200, after c2 = 0; RA-12 Y=0 events c0 = 0, control (Y>0) cN = 200; RA-17 period = 65,542 clocks.
Re-derived: RA-06 PASS (`c1>0 and c2==0`); RA-12 PASS (`c0==0 and cN>0`); RA-17 inside the rig's own band 65,000..66,072.
- **EF-012: REPRODUCED** (ledger `running=200, after=0`; same).
- **EF-013: REPRODUCED** (ledger `Y=0 events=0`, control 200; same).
- **EF-014: REPRODUCED-WITH-DIFFERENT-CONSTANT: 65,542 (ledger 65,534), +8 clocks.** The claim ("approximately 65,536") holds. The poll loop that detects the IN flag is `TESTP` (2) + not-taken conditional `JMP` (2) + taken `DJNZ` (4) = 8 clocks a pass, so a difference of exactly 8 is one pass; both readings are 65,536 + 6 and 65,536 - 2, i.e. both = 6 mod 8, inside the detection quantum. The re-filing should quote 65,542 and say "within one 8-clock poll pass of 65,536".
Errata: E6 as in section 1 (the rig measures the IN-flag period, not the ADC; EF-221). No other.

Draft re-filing lines:
- EF-012: *`batch1` RA-06 re-run on P4, one run (log headless_261215-214430): a running NCO pin counted 200 IN events in 100 ms; after `WRPIN #0` with no DIR cycle it counted 0. Replaces the void P32 reading.*
- EF-013: *`batch1` RA-12 re-run on P4, one run: NCO Y = 0 gave 0 IN events in 100 ms, the same pin with Y > 0 gave 200. Replaces the void P32 reading.*
- EF-014: *`batch1` RA-17 re-run on P4, one run: DAC-noise %00001 with X = 0, IN-flag period 65,542 clocks (poll-loop resolution 8 clocks; the earlier reading was 65,534); approximately 65,536 as claimed. Replaces the void P32 reading. The "reduces switching power" half stays with Chip.*

## 3. test50-eventtiming-rdpin-restart - EF-015 (pins P4 timer, P5 NCO source)

Raw (script 2): ok1 = 1, Z1 = 99,949,008; ok2 = 1, Z2 = 99,999,239. Derived verdict CONFIRMED (both measurements arrived).
Ledger: Z1 99,949,010, Z2 99,999,239. Z2 identical; Z1 is 2 clocks lower. The NCO (Y = 42,950, X = 1) gives f = 2,000.015 Hz, 1,000 rises = 99,999,239 clocks, equal to Z2 exactly.
The run took about 1 s (21:44:32.58 to 33.57); the 300 s hang limit was not needed.
**Class: REPRODUCED.** Errata: none (`PINREAD` polling, no GETCT WC).
Draft re-filing line, EF-015: *`test50` re-run, timer P4 reading the +1 neighbour P5 (NCO, Y = 42,950), one run (log headless_261215-214431): two successive 1,000-rise measurements both arrived without reconfiguration (ok1 = ok2 = 1, Z1 = 99,949,008, Z2 = 99,999,239); RDPIN acknowledge auto-restarts the measurement. Replaces the void P32/P33 reading.*

## 4. test72 / test73 - EF-019 (P4-P7 and P4/P5)

test72 (script 2): T = 2,000; offsets 1,580 x4; offset/T x1000 = 790 x4; spread 0; the rig's own check (spread <= 50, cluster in 700..800) passes. **Identical to the ledger** (T = 2,000, 1,580 x4, 0.79 T). Routing is relative and unchanged (PH cell P6 A = P4, B = P5; PD cell P7 A = B = P4). **Class: REPRODUCED.**
test73 (script 2): steady gaps 1,600 1,600 1,608 1,616; warm-up gap 1,768; spread 16; rig check (all within word-time +/- 200, spread < 100) passes. Ledger 1,584 1,584 1,592 1,600, spread 16. **Every gap is exactly +16 against the ledger**; spread equal; all gaps are multiples of 8 away from 1,600. The claim (steady, gapless, spread far under a word-time) holds. **Class: REPRODUCED-WITH-DIFFERENT-CONSTANT for the cadence figures** (new 1,600/1,600/1,608/1,616). Not explained (see finding U-2). The informational "IN = 0 after prime word0, no clock" was not recorded in the ledger entry.
The F-554 scope note on EF-019 (b) is unchanged: cadence only, never content.
Errata: Spin2 `getct()` (no WC), no E1-E7 instruction.

Draft re-filing line, EF-019: *(a) `test72` re-run on P4-P7, one run (log headless_261215-214434): two NCOs set up with the reordered init, 90 degrees loaded by WXPIN, measured with mode %10011 through relative routing: T = 2,000 clocks, A -> next B offset 1,580 clocks in each of 4 repeats (0.79 T, spread 0). (b) `test73` re-run on P4/P5, one run (log headless_261215-214435): %11100 continuous TX, reordered prime-after-enable: steady inter-word gaps 1,600 / 1,600 / 1,608 / 1,616 clocks (spread 16; earlier reading 1,584..1,600), gapless double-buffer. Replaces the void P40-P43 / P40-P41 readings. Scope note of 2026-10-07 (F-554) unchanged.*

## 5. test-vo-j-005r - EF-095 (P16-P31, group %010, INA side)

Log is not void as a whole: CERT passed (P16..P31 read 0 under the 15k low); gate A passed for 8P and 16P; gate PAD 0 over-runs in 67 captures; arm C and arm D agree with the documented IN rule. Two RIG FAIL lines: **gate O** (nibble order undetermined: all 8 of 8 tries at 1:16 had both nibble orders exact, none discriminated) and, as a consequence, **gate A 4P** is printed as failed although all six 4P static captures are exact (script 3: 512 bytes each, 0 differing samples, sample 0 = pattern; the source sets `modeOk` false in `calibrate_order()`). The 4-pin ladder was not run; all six S (filter skew) legs are VOID because they are 4-pin.
Re-derived (script 3), ceiling arm E:
- 8-pin: 1:16, 1:8, 1:4, 1:2, 1:1 each EXACT 4 of 4; bytes 1,024/1,024, late 0, interval = 4, 8, 16, 32, 64 (want 64/N), bad 0, NULL lane silent. No ceiling reached.
- 16-pin: the same at 2,048/2,048 bytes. No ceiling reached.
- 4-pin: **VOID** (no ladder).
- Skew arm S (filt0 at tap 0 delays its lane by N + 1; the 5-flip-flop tap-3 engagement figure): **not measured by this rig (VOID).**
**Class: PARTIAL.** The sustained-rate clause is REPRODUCED for the 8- and 16-pin modes as a *new measurement on INA* (group %010, base P16), not a reproduction of the INB one. The 4-pin clause and the skew clause are not re-measured here.
Support from the pn rig (section 9, same 4-pin streamer capture at base P4, group %000): filt0 tap 0 with 2/3/5/8 flip-flops read 3/4/6/9 clocks on every edge (N + 1), unfiltered 0, in 15 of 15 construction-T runs and 10 of 10 construction-P runs; construction T at tap 3 with 5 flip-flops read 37 on rise and fall in 3 of 3 runs (EF-095's 37). That is the skew clause measured by a different rig on P4-P7; whether EF-095's re-filing cites it or only EF-225's does is the arbiter's call. 4-pin sustained rate at 1:1 is not shown by it (it runs 1 sample per clock 4-pin captures, 196-216 bytes, but with no ladder gate).
Errata: `WRFAST #0` is the waiting form, so E7 does not apply; `GETCT` without WC; no E1-E6 instruction. Header text still says `pnut-ts v1.55.8` (builds were v1.55.13): cosmetic.

Draft re-filing line, EF-095 (replacement wording; two parts): *`test-vo-j-005r` re-run on pins P16-P31, base P16, pin group %010 (INA side), one run (log headless_261215-214436, `.bin` 22,982 bytes): stimulus P16 TRANSITION, one transition per 64 clocks; MON_R P17 (A = rel -1), MON_F P18 (A = rel -2), NULL P19, P20-P31 held low. Gate A: six static patterns exact in the 8- and 16-pin modes, lane N = P(16+N). **Ceiling:** 8-pin (P16-P23) and 16-pin (P16-P31) captures of 1,024 samples at NCO 1:16, 1:8, 1:4, 1:2 and 1:1 were EXACT in 4 of 4 repetitions at every rung (interval = 64/N samples, all bytes written, no LATE): no ceiling reached, one sample per clock. **Not measured:** the 4-pin mode (gate O undetermined in 8 of 8 tries: both nibble orders exact; the 4-pin ladder was not run) and the filter-skew arm (4-pin, VOID). This is a new INA-side measurement; it replaces the void P32-P47 (group %100) reading only for the 8- and 16-pin rates. The filt0 N + 1 claim is not carried by this rig.*

## 6. test-f361-f564-subpin-cogstop - EF-105, capture clause only (bases P16-P30)

Raw (script 3), no gate failed, all rows re-derived:
- 4-pin bases 16, 20, 24, 28: rails 0 / 255; pattern S1 and its complement S2 both read group 0, 1, 2, 3 (S1 xor S2 = $FF each); reversing tail: base 20 under swapped levels decodes group 0 (must be 0); VERDICT 4P RULE HOLDS.
- 2-pin bases 16, 18, ..., 30: read pairs 0..7 exactly; reversing tail: base 18 decodes pair 0; VERDICT 2P RULE HOLDS.
**Class: REPRODUCED for the capture clause as a new measurement on INA (bases P16-P30; pin codes %010 and %011, not %100/%101).** The ledger's "Bases in P32..P47 only" limit is replaced by "bases P16..P31 only" (rig review NIT 3). The original's swapped-level tail read `$11` at base 36 and pair 0 at base 34; the new tail reads group 0 at base 20 and pair 0 at base 18, the same test shifted to the new bases.
The rest of EF-105 (stands): the plain-pin and smart-pin arms were re-run on P4-P6 and read the same numbers (plain: no worker 0; alive 1 then 1; stopped 0. Smart: quiet 0; alive 200 then 200; stopped 0; DIR back 200; after WRPIN 0 -> 0; held 200 then stopped 200; DIR dropped 0), RELEASED / QUIET / RUNNING / RUNNING / QUIET. Corroboration only; not re-filed.
Arm names in the log ("P0 no worker", "P1 alive", "P2 stopped") are arm names, not pins (rig review NIT 3).
Errata: `WRFAST #0` waiting form, `GETCT` without WC: none apply.

Draft re-filing line, EF-105 (capture clause): *`test-f361-f564-subpin-cogstop` re-run, one run (log headless_261215-214438, `.bin` 13,415 bytes), capture arm on P16-P31 (INA side): static levels at 1:16, every lane group carrying a value that names it, at every 4-pin base (16, 20, 24, 28; groups 0..3 under the pattern and its complement) and every 2-pin base (16, 18, ..., 30; pairs 0..7); with the first groups' levels swapped on purpose base 20 read group 0 and base 18 read pair 0, so the decoder reports a wrong base when there is one. Replaces the void P32-P47 reading. The limit "bases in P32..P47 only" becomes "bases in P16..P31 only; the 1-pin and 8-pin families are EF-064 and EF-065". The plain-pin and smart-pin clauses of EF-105 stand.*

## 7. test-evidence-trust-pn-filter-lag-wrap-order - EF-225, 226, 227, 244, 245, 246, 247 (P4-P7, CERT P4-P15, 4-pin capture base P4)

All 1,586 `RAW` lines parsed (script 5); contiguous 0..1585; CAR ok and CW ok in all; done 1, late 0, pad 1, null 0 in all; the printed `lag` equals `(fx - ref samples) x K` recomputed from the raw edge words in every run (direction equal on every edge). Runs by kind: CTLT 18, NIB 4, CTLP 10, SEL 8, LAD 568, FT 228, SWEEP 110, LONG 640.

Re-derived readings (scripts 5, 5b):
- **Model with c = 4, every run at taps 1..22:** exactly equal at taps 1..7 (K = 1; 0 clocks off in all 796 runs of taps 1..7, filters 0..3), within one sample (|lag - model| < K) at taps 8..22 (750 runs). Largest |lag - model| at taps 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22: 1, 2, 6, 8, 24, 56, 120, 248, 504, 1,016, 2,040, 4,088, 8,184, 16,376, 32,760 (**the ledger's EF-245 list, number for number**).
- **c is fixed by the cells, not assumed:** the set of c residues mod P that fit every filt0 cell of the tap is one value at each of taps 1..22: {0} at taps 1 and 2 (c = 0 mod 2, mod 4), {4} at taps 3..22.  So c = 4 (taken mod 128 in -64..63), exactly as the rig's CFIX line and EF-244/245.
- **e_T** = (D + phi) mod 2^T over the filt0 LAD cells, rise and fall: 1, 0, 2, 14, 6, 22, 54 for T = 1..7 (edges 32 / 64 / 128 / 256 / 256 / 512 / 1,024). **Unchanged from EF-225 and EF-244**; (2^(T-1) - 10) mod 2^T gives the same.
- **delta** (g - the rise's CT target): 6 in 1,568 of 1,568 construction-P runs; fall frame gf - tf = 6 in 1,568 of 1,568; XINIT frame tr - tx - xl = -6 in all. c + delta = 10. **Unchanged.**
- **SRC vs REF:** 818 K = 1 runs, 3,272 edges, same sample on every edge, direction differs on 0. **Same count and result as EF-247.**
- **BAND:** the lag range equals (N-1)*2^T + 2 .. N*2^T + 1 exactly in 22 of 22 tap/length sets: taps 1..4 at all four lengths (every phase), taps 5..7 at N = 2 and 8 (every phase: 32 / 64 / 128).
- rise lag = fall lag, one value per run, in 796 of 796 LAD + FT runs and in 750 of 750 SWEEP + LONG runs.
- **FT:** filt1, filt2, filt3 equal the filt0 cell of the same tap, length and target phase edge for edge in 228 of 228 cells (76 per filter) at taps 1, 2, 4, 5, 6, 7 (L0 and L3).
- **LONG:** filt0..3 x 4 lengths x taps 10, 14, 19, 22 x 10 phases: 640 of 640 fit the model within one sample; filt1..3 equal filt0's lag **exactly** in 480 of 480 cells.
- **SWEEP:** 11 taps x 10 cells, filt0 2 flip-flops, 110 of 110 fit.
- Tap 0 controls: unfiltered 0; filt0 with 2/3/5/8 flip-flops 3/4/6/9 on every edge, CTLT 15 of 15 runs and CTLP 10 of 10; SEL filt0..3 at 2 flip-flops tap 0, lag 3 in 2 of 2 runs each.
- CTLT3 (construction T, tap 3, 5 flip-flops): rise and fall lag **37** in 3 of 3 runs; S_rise = S_fall = {34..41} (construction P, 8 phases). The ledger read 41 (EF-225) and 35 (EF-244) for the same control: a phase-dependent draw inside the same set, not a constant (EF-225 says so itself). New value 37 = EF-095's.
- NIB: each extra clock of XINIT lead moves every REF and FX edge exactly one sample (edge word +2), 4 of 4.

Coverage this build does **not** have (script 5b): no AF / DEF cells (no kind other than CTLT, NIB, CTLP, SEL, LAD, FT, SWEEP, LONG; the DEF words are only printed in the WORDS line); filt1..3 are not run at tap 0 beyond the SEL arm (2 flip-flops) and not at tap 3 at all; filt0 at taps 5..7 is run at lengths 2 and 8 only.

Entry by entry:
- **EF-225: PARTIAL.** REPRODUCED at taps 1..4, all four lengths, every phase (FILLS), e_T unchanged (1, 0, 2, 14, 6, 22, 54), same e for all four lengths and for rise and fall; at taps 5..7 REPRODUCED for N = 2 and 8 at every phase (and the band is filled, tighter than the entry's "stayed inside it"). **Not re-measured: N = 3 and 5 at taps 5..7** (EF-244 lists them as not tested for the same reason). "INCONSISTENT ACROSS TAPS" for a single e per tap still holds on these e values (they disagree mod the smaller period) while the c = 4 model holds. Constants: **no change** (e_T identical). CTLT3 control now 37 (was 41).
- **EF-226: PARTIAL.** REPRODUCED: `%FFF = %1rr` selects filter r (SEL, 2 of 2 runs each, lag 3) and every HUBSET word decodes to the cell's filter, length and tap (gate CW, 1,586 of 1,586); filt1..3 equal filt0 at taps 1, 2, 4..7 (L0, L3) and at 10, 14, 19, 22 (EF-246's ground). **Not re-measured: the tap-0 lag N + 1 for filt1..3 at all four lengths and the tap-3 cell-for-cell comparison over four lengths and eight phases** - the build has no such cells. Those two clauses stay void until a run measures them.
- **EF-227: VOID (not measured).** No as-found / Table 30 default cells in this build.
- **EF-244: REPRODUCED**, all clauses, **c = 4 and delta = 6 unchanged** (c mod 2 = 0, mod 4 = 0, mod 8..128 = 4; c + delta = 10). 568 LAD cells, 796 LAD + FT runs with rise = fall, CAR and CW 1,586 of 1,586.
- **EF-245: REPRODUCED**, c = 4 not refitted; taps 8, 9, 11, 12, 13, 15..18, 20, 21 (2 flip-flops, 10 cells each) and 10, 14, 19, 22 (2/3/5/8 flip-flops, 10 phases each, wrap pair included): 110 + 160 cells all within one sample; the wrap pair (index 8 and 9) separates by about P at every tap checked (tap 22: lag 4,194,304 then 8,388,608); one c residue fits at every tap 8..22 (4).
- **EF-246: REPRODUCED**, 228 of 228 FT cells equal, 480 of 480 LONG cells equal to filt0 exactly, SEL 4 of 4.
- **EF-247: REPRODUCED** (both clauses): delta = 6 in 1,568 of 1,568, fall frame the same, SRC vs REF same sample on 3,272 of 3,272 edges. **delta unchanged at 6.**
The new rig measures on OUTA/DIRA/INA at base P4 (`DRVH #4`, `CAP4 $E088_0000`), not OUTB/INB at P32; these are new INA-side measurements, not carried from the INB ones.
Errata: `GETCT` without WC (E3 not applicable), `WRFAST #0` waiting (E7 not applicable); no SETQ, ALTx, AUGS or Goertzel in this rig (E1, E2, E4, E5 not applicable); E6 not applicable (digital capture).

Draft re-filing lines (all: pn rig re-run, one load, 1,586 runs, 0 hung, pins P4 SRC, P5 REF A = rel -1, P6 FX A = rel -2, P7 low, CERT P4-P15, 4-pin capture base P4, 200 MHz, bench P2, pnut-ts v1.55.13 -d, `.bin` 28,438 bytes, log headless_261215-214440, 2026-12-15 21:44):
- EF-225: *filt0 at timing tap T = 1..4 with N = 2, 3, 5, 8 flip-flops and at taps 5..7 with N = 2 and 8 delays its lane by (N - 1)*2^T + 2 + D clocks, D = (e_T - phi) mod 2^T with e_T = 1, 0, 2, 14, 6, 22, 54, the same for rising and falling edges and the same for the lengths tested; the delay filled (N - 1)*2^T + 2 .. N*2^T + 1 exactly at every phase at those taps. N = 3 and 5 at taps 5..7 not re-measured. Replaces the void P32-P35 reading for what is listed.*
- EF-226: *`%FFF = %1rr` selects filter r (filt0..filt3 each read lag 3 at 2 flip-flops, tap 0, 2 runs each), and the rig's CW gate decodes every HUBSET word to the cell's filter, length and tap in 1,586 of 1,586 runs; filt1..3 equal filt0 cell for cell at taps 1, 2, 4..7 (L0, L3) and at 10, 14, 19, 22. The tap-0 four-length and tap-3 clauses were not re-measured and stay void.*
- EF-227: *not re-measured; stays void.*
- EF-244: *the model lag = (N - 1)*2^T + ((2^(T-1) - c - psi) mod 2^T) + 2 with c = 4 holds at every cell of taps 1..7 (568 LAD cells, exact), delay fills the whole range at lengths 2 and 8 at every phase of taps 1..7 and at all four lengths at taps 1..4; rise = fall in 796 of 796 runs. c = 4 and delta = 6 are the same on the INA side (base P4) as measured earlier on the INB side.*
- EF-245: *c = 4, not refitted, predicts the lag within one sample (K = 2^(T-7)) at taps 8, 9, 11, 12, 13, 15, 16, 17, 18, 20, 21 (2 flip-flops) and 10, 14, 19, 22 (2/3/5/8 flip-flops): 270 of 270 cells; c = 4 is the only residue that fits at each tap.*
- EF-246: *filt1, filt2, filt3 equal filt0 cell for cell and edge for edge at taps 1, 2, 4..7 (2 and 8 flip-flops; 228 of 228) and equal filt0's lag exactly at taps 10, 14, 19, 22 (2/3/5/8 flip-flops, 10 phases each; 480 of 480), each fitting the EF-245 model.*
- EF-247: *a GETCT executed as the next instruction after `DRVH #4` / `DRVL #4` returned the WAITCT1 target + 6 in 1,568 of 1,568 runs (rise and fall); a pin read through relative-A routing (P5 for P4) was sampled on the same sample as the pin's own IN on 3,272 of 3,272 edges.*

## 8. test-evidence-trust-pj-setq-spans - EF-138 (WRPIN, WXPIN, WYPIN, AKPIN; P16-P23)

Script 6, all 359 cases (45 instructions x layouts) parsed; 3 repeats per case, 32 trials per repeat (`NT = 32`, `NREPS = 3`). All 45 PROBE lines held the premise (Q = 2 after RDLUT, no span). Deviations from the pre-registered layout expectations (class, c_n, Q after, three equal repeats): **0**.
The four instructions, class by layout (class 1 TAKEN, 2 NOT TAKEN; mask relative to P16): NOSQ NOT TAKEN mask 1, Q after 2; FIELD TAKEN mask F, Q after 2; S0 TAKEN mask F, Q after 3; **S1, S2, S4, CANC, SKIP NOT TAKEN, mask 1 (one pin), Q after 3** - identical for all four instructions. Re-derived from the raw registers of the first trial: INA[23:16] changes by 1 pin (WRPIN, WYPIN, AKPIN) or Z changes on 1 pin (WXPIN, `$5A00_0000 -> $C3C3_0000` on P16, P17..P23 unchanged) for S1, S2, S4, CANC, SKIP and NOSQ; 4 pins for S0 and FIELD. Premises before the span: INA[23:16] = $FF (every pin reads 1), WXPIN Z = $5A00_000k.
The other 40 instructions plus RDLONG ran too (DIRx, OUTx, FLTx, DRVx on P8..P15, BITx on bits 4..): S1..SKIP NOT TAKEN in 40 of 40, S0 TAKEN, EF-108 control (RDLONG CANC and SKIP read one long) reproduced; the rig's own SUMMARY lines read `0 44 0 0 0` for each of S1, S2, S4, CANC, SKIP. These are not the void arms; they agree with the earlier P0-P7 run.
The register block (EF-202, EF-203) prints `NOT RUN` for x = 511, 512, 600 as designed; F14 section ran (no pins) and `F14 rulers held in every run` = 1. EF-139 to EF-144 are not re-read here.
**Class: REPRODUCED** for the four void arms.
Errata: E1 (a SETQ block transfer with ALTx/AUGS/AUGD between): this part of the rig separates SETQ from the span by `ADD`s only, no ALTx, and the rig runs E1 on purpose only in `k_e67` / `k_oor` (F14, EF-067 / EF-142). E7 not applicable (waiting `RDFAST #0`). E3 not applicable (no GETCT WC).

Draft re-filing line, EF-138 (the four arms): *`test-evidence-trust-pj-setq-spans` F02 arm re-run, one run (log headless_261215-214717, `.bin` 28,623 bytes), pins P16-P23, nothing attached: `SETQ #3` followed by one, two or four executed `ADD`s, a cancelled `ADD` or a `SKIP`-skipped `ADD`, then WRPIN, WXPIN, WYPIN or AKPIN with an immediate operand, is not applied: the span covers one pin (INA[23:16] for WRPIN, WYPIN, AKPIN; Z of the pin for WXPIN) and Q still reads 3 afterwards; 20 of 20 cases, 3 fresh-cog repeats x 32 trials each. Controls: adjacent SETQ (S0) TAKEN, 4 pins; no SETQ (NOSQ) NOT TAKEN; count in the instruction's own field (FIELD) TAKEN; probe Q = 2; EF-108 on RDLONG reproduced. Replaces the void P32-P39 reading for these four instructions; the DIRx..DRVx and BITx cases stand (also re-run, on P8..P15, same result).*

## 9. Closing table

| Rig | Entries | Class | New values where they changed | VOID parts |
|---|---|---|---|---|
| test60 | EF-011 | REPRODUCED | none (0 -> 1) | |
| test61 | EF-011 | REPRODUCED | none (200/200) | |
| test62 | EF-011 | REPRODUCED | none (0 -> 1) | |
| test63 | EF-011 | REPRODUCED | none (305/305) | transition arm (`test4`) not in the manifest, still void |
| batch1 RA-06 | EF-012 | REPRODUCED | none (200 -> 0) | |
| batch1 RA-12 | EF-013 | REPRODUCED | none (0 vs 200) | |
| batch1 RA-17 | EF-014 | REPRODUCED-WITH-DIFFERENT-CONSTANT | 65,542 (was 65,534; +8 = one poll pass) | |
| test50 | EF-015 | REPRODUCED | Z1 99,949,008 (was 99,949,010); Z2 same | |
| test72 | EF-019 (a) | REPRODUCED | none (T 2,000; 1,580 x4) | |
| test73 | EF-019 (b) | REPRODUCED-WITH-DIFFERENT-CONSTANT | steady gaps 1,600/1,600/1,608/1,616 (was 1,584/1,584/1,592/1,600; every gap +16) | |
| vo-j-005r | EF-095 | PARTIAL | 8P/16P: no ceiling, 1:1 EXACT (new INA measurement, group %010, P16-P31) | **4-pin mode (gate O undetermined, 8/8 tries); filter-skew arm (all six legs); both RIG FAIL lines** |
| f361 | EF-105 (capture clause) | REPRODUCED (new INA measurement, bases P16-P30) | bases 16..28 (4P), 16..30 (2P); the rest of EF-105 re-ran with identical numbers | |
| pn | EF-225 | PARTIAL | e_T unchanged: 1, 0, 2, 14, 6, 22, 54; CTLT3 control 37 (was 41) | N = 3, 5 at taps 5..7 |
| pn | EF-226 | PARTIAL | none | tap-0 four-length and tap-3 clauses (no cells) |
| pn | EF-227 | **VOID (not measured)** | | whole entry (no AF/DEF cells) |
| pn | EF-244 | REPRODUCED | c = 4 unchanged, delta = 6 unchanged, c + delta = 10 | |
| pn | EF-245 | REPRODUCED | c = 4 unchanged; largest \|lag-model\| list identical | |
| pn | EF-246 | REPRODUCED | none (228/228, 480/480 exact) | |
| pn | EF-247 | REPRODUCED | delta = 6 unchanged; SRC vs REF 3,272/3,272 | |
| pj | EF-138 (WRPIN, WXPIN, WYPIN, AKPIN) | REPRODUCED | none (NOT TAKEN, one pin, Q = 3, 20 of 20) | EF-202 / EF-203 register block `NOT RUN` by design |

CONTRADICTED: none.
The OUT -> pin -> IN constants the brief expected might move on port A (EF-225/244/245 c and e_T, EF-247 delta): **none moved**. c = 4, e_T = 1/0/2/14/6/22/54, delta = 6.

## 10. Findings recorded, not chased

- **U-1 (vo-j-005r, gate O).** At 1:16 with the burst start shifted 16 clocks (one sample) per try, both nibble orders analysed as exact in all 8 of 8 tries, so the order could not be decided and the 4-pin mode was voided. The source's own reasoning says a one-sample shift should move edge parity against the byte on alternate tries; it did not here. The earlier INB run decided the order. Not explained (the rig's logic is unchanged apart from the pins; whether the P0-P2 wire was fitted is not recorded and no pin of the rig is P0-P3). Cost: EF-095's 4-pin ceiling and the whole skew arm are unmeasured by this rig.
- **U-2 (test73).** All four steady gaps are exactly 16 clocks larger than in the earlier run (spread unchanged). Pin literals moved 40/41 -> 4/5, so the Spin2 byte-code of the poll loop differs in its constant sizes; the loop's pass time is not measured. Not established.
- **U-3 (pj, informational).** Before every span, INA reads `$FFFF_FFFF` apart from the pins the rig drives: the 16 pins the rig never touches read 1 with nothing attached (the earlier INB reading `$3FFF_FFFF` shows the same). The rig sets its own premises (WRPIN `$C000_0000` and the Z/IN checks), so no verdict depends on it; recorded as a board observation.
- **U-4 (headers).** `vo-j-005r` header names `pnut-ts v1.55.8`, `pn` header names `v1.55.12`; the builds were made with v1.55.13 (run-summary). Cosmetic; the logs' own build sizes match the run-summary.
- **U-5 (pn build).** This build has no AF/DEF cells and no tap-3 / tap-0-four-length cells for filt1..3, and runs taps 5..7 at lengths 2 and 8 only; EF-226 / EF-227 / part of EF-225 cannot be re-filed from it. (EF-244 and EF-246 say the same about the as-found test.)

## 11. Commands that re-run my scripts

All in `/tmp/claude-1000/s/525132025012/scratchpad/` (scratch, not in the repo). `LOGS` = `/workspaces/P2-Knowledge-Base/engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs`.
```
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/rerun_c_1_integrity.py  $LOGS    # section 0
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/rerun_c_2_simple.py     $LOGS    # sections 1-4
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/rerun_c_3_streamer.py   $LOGS    # sections 5, 6
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/rerun_c_5_pn.py         $LOGS    # section 7
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/rerun_c_5b_pn_coverage.py $LOGS  # section 7, coverage
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/rerun_c_6_pj.py         $LOGS    # section 8
```
(`rerun_c_common.py` in the same folder is imported by all of them.)
