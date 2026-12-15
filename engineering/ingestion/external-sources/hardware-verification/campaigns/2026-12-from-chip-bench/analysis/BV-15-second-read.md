# BV-15 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160516.log` (L = log file line), program
`tests/test-bv-15-pad-analog-jumpered.spin2` (S = program line). One bare wire P0-P2, N = 1 board, Rev C.
Second reader: every verdict re-derived from the raw log lines with the program's own pre-registered
thresholds (S:151-406, constants S:660-694, verdict code S:1763-1965, 2104-2226, 2277-2373, 2495-2563,
2861-2981, 3372-3568).

**Order kept.** This file was written without opening `CF/analysis/BV-15.md`. The `analysis/` folder did not
exist when I started (`ls` failed), so there was nothing of the other reader's to see. I did not run or read
any other reader's scripts.

**Method.** Arithmetic by hand from the printed raw values (no script was written or run). Where a printed
number is rounded or truncated by the program (`ln_q` truncates 1/16 code to two places; `ln_cent` truncates),
I say so and compare at full precision. Shell use was read-only (`grep`, `awk`, `ls`) plus one `mkdir -p` for
`analysis/`. The only file written is this one.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line (L225) | `--- end of report: 204 lines above ---`, whole, on one line |
| Report lines counted from the `=== BV-15` title (L21) to the line before L225 | L21..L224 = 204 lines, no gaps, no foreign line between (all `Cog0` lines) |
| N against count | 204 = 204: **matches** |
| Cross-check: `Cog0  ` lines in the whole log (`grep -c`) | 211 = 5 loader/boot lines (L13-15, L19-20) + 204 report + L225 + L226 (`=== END ===`) |
| Truncated lines | `grep -c "[CUT]"` = 0; longest report line is 378 characters (L220) against LINE_MAX 400 |
| End marker | `=== END ===` L226, then the runner's shutdown lines |
| Words | L37 `equal to the hand-decoded words: yes` |

LOG TAIL LOST does not apply. (The header's "about 209 lines" was an estimate; the count is 204.)

---

## 1. Suite wire gate

13 wire checks: L38 (before any arm), then start/end of SN (L40, L41), DR (L79, L80), DO (L102, L103),
AR (L114, L115), TH (L136, L137), ST (L169, L170). Every one prints
`3/3/3 0/0/0 3/3/3 0/0/0 | 3/3/3 0/0/0 3/3/3 0/0/0 -> FOUND`.

- Through rows W1..W4 want 3 0 3 0 (pre and post both at the through level): read 3 0 3 0 in every run of every
  check. W1/W2 read P2's pad with P0 driving; W3/W4 read P0's pad with P2 driving, so the wire carries both
  directions. A missing wire would make each through row read its own 15 k pull (the opposite level), so the
  through rows can fail; they did not.
- Pull-only rows N1..N4 want 3 0 3 0: read 3 0 3 0 in every run. The negative (rig reads a pull as a pull)
  held.
- Gate arithmetic: 1 + 6 x 2 = 13 checks, all FOUND -> L224 `WIRE GATE: PASSED`. Reproduced.
- Alternative path: the wire check cannot tell P0-P2 from P0-P2 plus a stray short to P1 or P3 (the meter
  pins). Nothing in this log suggests one (the brackets would fail), but no control reads it.

Verdict: **FOUND at 13 of 13; gate PASSED; reproduced.** VOID: no.

---

## 2. Arm SN, g1 adc_per_pin_spread (offset-versus-gain nulls)

**Raw lines used:** L42 (row P2 1x bracket, raw), L43-L47 (P2 nulls), L48-L52 (P0 nulls), L53-L54 (shift rows),
L55-L60 (bracket repeat), L61-L73 (control and legs), L66-L67 (rises), L74-L75 (verdicts), L76 (sub-reading),
L77 (lent nulls).

**Controls and legs, from raw values**

- Bracket: only row 0 is printed whole (L42). Run 1: P0 Z0 0, G 11343, V 54616, Z1 65536, end G 11347, end V
  54616; P2 0, 11705, 54319, 65536, 11699, 54320. mid = 32768; Z0 < G < mid < V < Z1 at both ends, both pins, all
  three runs (e.g. run 3 P2 G 11702 / 11691, V 54320 / 54315). Timeouts 0 in all three runs. The other 15 rows'
  Z0/Z1 are not printed; I rely on `brackets yes` (L43-L52, rows 0-9), the control line (L61, rows 0-15) and the
  drift sub-reading (L55-L60: largest |G end - G start| 554 ppm of span, row 8 run 2 P0, a sub-reading that
  gates nothing; all others under 400).
- + leg (step per code larger at 100x than 1x, every run): P2 slopes 1x 154/150/156, 100x 14020/14034/13974;
  P0 1x 160/160/154, 100x 14608/14592/14594 (L43-L52). Held, reproduced.
- - leg (ADC GND scan finds no null): the two GND rows' raw scan is not printed; only `held` (L64-L65). Not
  re-derivable from raw.
- Route legs: rise 159 less 96 at 1x = 10460/10460/10472 (P2) and 10646/10640/10638 (P0), threshold
  (Z1 - Z0) / 20 = 65536 / 20 = 3276 (L66-L67): held by a factor of 3. No gain has a missing null in any run
  (all 30 null cells printed as codes), so the missing-null route leg is vacuously held (L70-L71).
- Shift leg: pulled less plain, per run (L53-L54), recomputed from the printed nulls at full 1/16 precision:
  P2 1x 126.0625 - 115.375 = 10.6875 (printed 10.68), 126.00 - 115.50 = 10.50, 126.0625 - 115.375 = 10.6875;
  P2 100x 127.50 - 116.875 = 10.625 (printed 10.62) in all runs; P0 1x 126.375 - 115.75 = 10.625,
  126.50 - 115.6875 = 10.8125, 126.375 - 115.625 = 10.75; P0 100x 128.3125 - 117.875 = 10.4375,
  128.375 - 117.875 = 10.50 (twice). All >= 1 code (nominal about 10): held, reproduced.

**Re-derivation of the class.** Nulls in 1/16 code (printed value x 16, truncated display restored):

| Pin | run | 1x | 3.16x | 10x | 31.6x | 100x | spread (codes) |
|---|---|---|---|---|---|---|---|
| P2 | 1 | 2017 | 2032 | 2038 | 2039 | 2040 | 23/16 = 1.4375 (printed 1.43) |
| P2 | 2 | 2016 | 2033 | 2038 | 2039 | 2040 | 24/16 = 1.50 (1.50) |
| P2 | 3 | 2017 | 2033 | 2038 | 2039 | 2040 | 23/16 = 1.4375 (1.43) |
| P0 | 1 | 2022 | 2044 | 2051 | 2053 | 2053 | 31/16 = 1.9375 (1.93) |
| P0 | 2 | 2024 | 2044 | 2051 | 2053 | 2054 | 30/16 = 1.875 (1.87) |
| P0 | 3 | 2022 | 2044 | 2051 | 2053 | 2054 | 32/16 = 2.00 (2.00) |

Every spread > 1 code (16/16), so not NULL-FIXED. Least-squares of n against x = 1000/g (1000, 316, 100, 32, 10),
largest |residual| in 1/16 code, my own fit: P2 runs 0.64 / 0.46 / 0.39; P0 runs 0.55 / 0.47 / 0.16. The limit is
8 (1/2 code). The program prints `residual 0.00`: its `rmax` is an integer division by 5 (S:1755), so any
residual under 1/16 code prints as 0.00; the printed 0.00 is a truncation, not an exact fit, and my values
(0.04 code at most) agree. -> NULL-FITS-RECIPROCAL-GAIN for both pins, every run, no split.
**Reproduced** (L74, L75, including the printed spreads 1.43/1.50/1.43 and 1.93/1.87/2.00).

Sub-reading L76 (P0 less P2 per gain) recomputes exactly: e.g. 1x 126.375 - 126.0625 = 0.3125 (0.31); 10x
128.1875 - 127.375 = 0.8125 (0.81). Lent nulls (L77): 10x mean 2038 -> (2038 + 8) / 16 = 127; 100x 2040 ->
(2040 + 8) / 16 = 128. Reproduced.

**Alternative paths the controls do not exclude**

1. The class says only that the null moves with gain by 1.4 to 2 codes in a reciprocal-gain shape. It does not
   say the movement is the ADC's offset. P2's ADC input loads P0's 124 ohm drive and that load is gain-dependent
   (arm AR: nominal Rx 504 k at 1x down to 16 to 24 k at 31.6x / 100x). Order of magnitude only: 124 / 23,700 =
   0.5 % of a node-to-reference difference of up to about 128 codes is up to about 0.7 code, the same size as the
   observed spread. No SN control varies that load, and the header's "not excluded" omits it. The shift leg
   resolves a known move, but a known pull-up is not this effect.
2. The reciprocal-gain test is weak here: with a total spread of 1.4 to 2 codes and a half-code residual limit,
   the fit would accept most monotone saturating curves. The pre-registered class is reproduced; its
   discriminating power against NULL-MOVES-OTHERWISE is low at this spread.
3. 10x and above scans reach both rails (rise 65536/65536, L66-L67), so the null at those gains is read from
   the one steep step; the crossing is unique in every cell. No sentinel (-1, -2) is in a printed null.

Verdict: SN P2 **NULL-FITS-RECIPROCAL-GAIN**; SN P0 **NULL-FITS-RECIPROCAL-GAIN**. Printed verdicts reproduced.
VOID: no (all controls and legs held; the - leg's raw scans are not printed, see NOT CHECKED).

---

## 3. Arms DR and DF, g1 dac_modes_resistance_and_full_scale

**Raw lines used:** L79-L80 (wire), L81 (row 990R bracket), L82-L86 (rows), L87-L88 (bracket repeat),
L89-L91 (control, legs), L92-L99 (verdicts), L100 (sub-reading).

**Controls and legs, from raw values**

- Bracket row 990R (L81): P0 0, 11350, 54616, 65536, end 11355, 54615; P2 0, 11699, 54319, 65536, end 11697,
  54320; run 2 and 3 likewise; timeouts 0. Other rows: control line only (drift L87-L88 under 450 ppm).
- DAC route (FS > MID > ZERO by >= 5,000 ppm): 990R run 1 999202 > 502111 > 2393; 600R 608625 > 306764 > 1877;
  124R 1000000 > 501524 > 1829; 75R 606249 > 305306 > 1736; same order in runs 2 and 3. Held.
- - leg (|FL - MID| <= 500 ppm): largest differences 990R 94 (run 2), 600R 70, 124R 164 (run 3), 75R 188
  (run 2), 15k row 71. All under 500. Held.
- + leg (15 k source: Ro / Rl > 3, resolved): 15k row run 1 (985780 - 92331) / 92331 = 9.68 (printed Ro 14514.88
  ohm); run 2 14509; run 3 14479. Resolved difference 893,449 ppm. Held. (The 15k row's up-pull value is
  1.1 to 1.4 k ppm from the rail, so 13.5 k / 13.6 k / 17.9 k are low resolution; they are not used.)

**Ro re-derivation** (Ro / Rl = (MID - DN) / DN and (UP - MID) / (1 - UP), x 1.5 kohm), recomputed:

| Mode | run 1 dn / up (ohm) | printed | dev from nominal |
|---|---|---|---|
| 990R | 198287 / 303824 = 0.6526 -> 978.9; 196387 / 301502 = 0.6514 -> 977.0 | 978.95 / 977.04 | -1.1 % / -1.3 % |
| 600R | 87520 / 219244 -> 598.8; 196931 / 496305 -> 595.2 | 598.78 / 595.19 | -0.2 % / -0.8 % |
| 124R | 38519 / 463005 -> 124.8; 38074 / 460402 -> 124.05 | 124.78 / 124.04 | +0.8 % / +0.2 % |
| 75R | 14756 / 290550 -> 76.18; 33571 / 661123 -> 76.17 | 76.17 / 76.16 | +1.5 % / +1.5 % |

Runs 2 and 3 recomputed the same way (990R run 3 979.7 / 975.5; 124R run 3 125.0 / 124.2): all within the
printed values to the program's integer rounding. Every deviation is under 2 %, so far inside the +/- 25 %
band (RO_BAND 250 per-mille) and both pulls are in the same class: AT-NOMINAL for all four, every run.
**Reproduced** (L92-L95).

**FS re-derivation** (fFS, every run inside its band): 990R 999202 / 999084 / 998873 in 956,522 .. 1,047,619;
124R 1,000,000 / 999,953 / 999,906 in the same band; 600R 608625 / 608830 / 608952 and 75R 606249 / 606259 /
606311 in 579,710 .. 634,921. IN-DS-BAND for all four. **Reproduced** (L96-L99). (124R reading exactly
1,000,000 is the value of the VIO reading itself, not a rail: the 1x window's V reading is 54319, well below
its 65536 rail.)

Sub-reading L100: 600R / 990R = 0.399 / 0.6526 = 0.611 (printed 0.61; nominal 0.606); 124R / 990R = 0.1275
(printed 0.12: truncated by `ln_cent`; nominal 0.125); 75R / 990R = 0.0778 (printed 0.07, truncated; nominal
0.076). The mode-to-mode ratios agree with nominal to about 2 to 3 %, independent of the 1.5 k load value.

**Alternative paths**

- The Ro class rests on Rl = 1.5 kohm nominal (stated in the verdict text) and includes P2's ADC input in
  parallel (also stated). The ratio test above removes Rl: the four Ro values stand in the nominal ratio, so the
  AT-NOMINAL class is not an artefact of a mis-stated load, though it does say nothing about Rl itself.
- A stale or floating reading cannot produce this: the readings track the DAC code (FS > MID > ZERO), move with
  each load in the right direction, and the 15 k row (a different source) gives a 9.7 x ratio.
- Neither verdict claims the DAC's own unloaded level; arm DO supplies a separate check (U0 within 818 ppm
  between two ADCs on one node).

Verdicts: DR 990R / 600R / 124R / 75R **AT-NOMINAL**; DF 990R / 600R / 124R / 75R **IN-DS-BAND**. Reproduced.
VOID: no.

---

## 4. Arm DO, g1 dac_pin_own_adc

**Raw lines used:** L102-L103 (wire), L104 (bracket row DO), L105 (main row), L106 (DOP), L107 (drift),
L108-L110 (control, legs), L111 (verdict), L112 (sub-reading).

**Controls and legs**

- Control (bracket, U0 in 50,000 .. 950,000 for both ADCs, no timeout): U0 501375 / 502193, 501432 / 502099,
  501444 / 502087; bracket row L104 ordered, timeouts 0. Held. P0's own ADC is on with OUT high: P0's reading
  follows the load (DN 303704, UP 697404) and, with OUT low (OFF), it reads -262220 ppm = all-zero bitstream
  ((0 - 11346) / (54615 - 11346) = -0.2622). That ON/OFF pair is the evidence the P1 meter sees P0's ADC and
  that OUT high switches it on (SD:3790); the OFF reading is printed only.
- + leg (DOP: unloaded node, $40 to $C0): d0 / d2 = 498221 / 498134, 498394 / 498006, 498393 / 498194;
  |d0 - d2| 87, 388, 199, each far under |d2| / 10 + 1000 = about 50,800; d2 >= 10,000. Held.
- - leg (FLH against FLL moves neither reading by more than 1000): P0 69 / 46 / 93, P2 23 / 71 / 24. Held.

**Re-derivation.** d0 = UP - DN on P0: 697404 - 303704 = 393700; 697545 - 303910 = 393635; 697459 - 303788 =
393671. d2 on P2: 698261 - 304037 = 394224; 698200 - 304168 = 394032; 698048 - 304110 = 393938. These equal the
printed values (L111). |d0 - d2| = 524, 397, 267 against tolerance |d2| / 10 + 1000 = 40,422 / 40,403 / 40,394.
d2 >= 10,000 (no NOD2), |d0 - d2| inside tolerance in every run -> SAMPLES-PIN. d0 is 394 k, not near zero,
so SAMPLES-INTERNAL-LEVEL (|d0| <= 1000) is excluded by the raw values. **Reproduced.** Sub-reading L112:
501375 - 502193 = -818, -667, -643: reproduced.

**Alternative paths:** P0's change could be the DAC's internal level only if d0 were near zero (it is not). A
floating or stale P0 reading is excluded by the ON/OFF pair and by d0 tracking d2 within 0.2 % in three runs.
Not excluded: other DAC codes and modes, and the TT %01 and smart-DAC cases, as the header says.

Verdict: **SAMPLES-PIN**. Reproduced. VOID: no.

---

## 5. Arm AR, g1 adc_input_resistance

**Raw lines used:** L114-L115 (wire), L116 (bracket row 1x), L117-L123 (rows), L124-L126 (drift),
L127-L129 (control, legs), L130-L134 (verdicts).

**Controls and legs**

- Control (reader sees its own drive, dA >= 50,000): dA = 769,8xx to 770,2xx on every row and run. Bracket row
  1x (L116): ordered, timeouts 0. Held.
- A against A-repeat (drift limit 1000): largest |dA - dA2| across all rows and runs is 185 (1x run 2; next AR+ run 2
  161, 100x run 2 139). No AC_DRIFT.
- + leg (AR+: P2 low through 150 k reads LOADS): dA 770117, dB 433138; 1e12 / 433138 - 1e12 / 770117 =
  2,308,680 - 1,298,550 = 1,010,130 ppm of Rd / Rx -> Rx = 150000 / 1.01013 = 148.5 k (printed 148481). Runs 2
  and 3 148.7 k / 148.5 k. dA - dB = 336,979 > 1000 in all runs. Held, and the known 150 k load is read within
  1 % of nominal.
- - leg (AR-: float drive reads NO-EXTRA-LOAD-RESOLVED): dA - dB = 185, -23, 138 (all within +/- 1000);
  bound printed 88.8 M ohm. Held.

**Per gain, re-derived** (dA ~ 770 k all rows; loaded class when dA - dB > 1000; the 15 k drive replaces the
150 k when dB150 < 50,000):

| Gain | dB (150 k) | dA - dB | drive used | Rx recomputed | printed |
|---|---|---|---|---|---|
| 1x | 626589 | 143,484 | 150 k | 150000 / 0.29736 = 504.4 k | 504432 |
| 3.16x | 446012 | 324,094 | 150 k | 150000 / 0.94353 = 159.0 k | 158970 |
| 10x | 236680 | 533,297 | 150 k | 150000 / 2.9264 = 51.3 k | 51257 |
| 31.6x | 95950 | 674,125 | 150 k | 150000 / 9.1236 = 16.44 k | 16441 |
| 100x | 36541 (< 50,000) | - | 15 k: dA15 969560, dB15 601165 | 15000 / 0.63204 = 23.73 k | 23738 |

Runs 2 and 3 agree to the same few hundred ohms. Every run of every gain is LOADS. **Reproduced** (L130-L134).

**Alternative paths, and a point the verdict text hides**

- The value printed as Rx is drive-dependent above 3.16x, so it is not a single input resistance. The same
  gain computed from the other drive (from the printed dA15 / dB15, my arithmetic): 1x 15 k gives 500 k (150 k
  gave 504 k); 3.16x 157 k (159 k); 10x 61 k (51 k); 31.6x 31.4 k (16.4 k); and at 100x the 150 k drive would
  give 5.75 k against 23.7 k from the 15 k drive. Agreement at 1x and 3.16x (within 3 %), disagreement of a
  factor of 1.2, 1.9 and about 4 at 10x, 31.6x and 100x. The load seen by P0 changes with the pad voltage that
  P0's drive sets, which the header lists under "not excluded" (a load that depends on the pad voltage).
  The verdict LOADS (a class) stands; the Rx figures at 10x and above must not be quoted as a resistance
  without naming the drive and the pad level.
- The - leg shows that re-configuring P2 (here to Pin Logic with float drive) does not change dA - dB, so the
  difference is not produced by the act of writing P2's word. The + leg shows a known load is seen on the same
  path. Both excluded.

Verdicts: AR 1x / 3.16x / 10x / 31.6x / 100x **LOADS**. Reproduced. VOID: no.

---

## 6. Arm TH, g1 pad_input_thresholds (PS, PD, PC)

**Raw lines used:** L136-L137 (wire), L138-L151 (all fourteen rows, three runs each), L152-L159 (bracket,
legs, control), L160-L162 (verdicts), L163-L167 (sub-readings).

**Controls and legs, from raw values**

| Item | Required | Raw | Result |
|---|---|---|---|
| BRACKET PL (L138) | 0 at code 0, 16 at code 255, both halves, every run | ends 0/16/16/0 in 3 of 3 runs, U = Dn = 121.00, sum 4320 (= 2 x 2160) | held (L152) |
| Finder + leg TNP (L142) | U $A0 (160), Dn $60 (96), inside | **U 256.00 Dn 256.00, ends 0/0/0/0, sum 0, all 3 runs** (never read 1) | **FAILED** (L153) |
| Finder - leg TN (L141) | U = Dn = $80 (128), inside | **U 256.00 Dn 256.00, ends 0/0/0/0, sum 0, all 3 runs** | **FAILED** (L154) |
| PD + leg TF1 (L140) | 16 at all 512 steps | sum 8192 = 512 x 16, all runs | held (L155) |
| PD - leg TF0 (L139) | 0 at all 512 steps | sum 0 | held (L156) |
| PC + leg CF1 (L151) | 16 at all 512 steps | sum 8192 | held (L157) |
| PC - leg CF0 (L150) | 0 at all 512 steps | sum 0 | held (L158) |
| PS control (L143) | inside | ends 0/16/16/0 | held (L159) |

**Why the verdicts are what they are.** The program requires the finder legs (TNP, TN) for PS, PD and PC
(S:2932, S:2964, S:2970; header "and the finder's + leg (TNP)"). Both finder legs failed, so PS, PD and PC each
read NO VERDICT (L160-L162). That follows from the printed legs. **Printed verdicts reproduced; they are
NO VERDICT, and I do not override them from the raw lines** (AUTHORITATIVE-SOURCES §1.5.3: a withheld verdict
is fixed and re-run, not rescued).

**Cause the raw lines point to.** TN and TNP are digital stand-ins: P2 is set to `P_OUTBIT_A` (A = its own OUT
bit) and the engine writes `outnc P2` each step (S:3748-3749). Both read all zeros over all 512 steps in every
run, identical to the always-low rows TF0 and CF0, so P2's IN never saw a 1 from its OUT bit. The same reader
(P2's own pad through PL, TF1, CF1) proves that the sweep, the wire, P0's DAC and the count reader work. The
defect is therefore in the stand-in path itself, not in P0, the wire or P2's pad reader. I could not identify
which of three things it is from the log: (a) the engine's per-step OUT write does not reach P2's IN with P2's
DIR low (the sweep rows set only P0's DIR, S:2595: `O_ADIR | opt`; P2's DIR stays low from engine start,
S:3634); (b) the A = OUT-bit selection (SD:3740) does not feed IN in this configuration; (c) the K compare
(`cmp e_code, e_kk wc`, `outnc`) does not produce a 1. A rig defect, so TH is VOID for these three verdicts.

**Sub-readings the raw lines give (no verdict, no leg: "not a finding").** PS rows are U 163.00 / Dn 88.00,
identical in three runs, band 0/0 (H = 75 codes, L143). PD at D = $40, $80, $C0: U = Dn = D exactly (H 0.00,
L144-L146, L163-L165). PC at R = $40, $80, $C0: U = Dn = R exactly (L147-L149). PL: U = Dn = 121 (474 per
mille of VIO, in the DS:2163 band, L166). I checked the printed sums are consistent (PL 4320, PS 4176 =
2 x 2088 = 16 x (93 + 168), PD 6144 / 4096 / 2048). These carry no support, because the finder that would show
the reader can resolve a known hysteresis failed.

Verdicts: PS **VOID (NO VERDICT)**, PD **VOID (NO VERDICT)**, PC **VOID (NO VERDICT)**.
Not reproducible as a class: none (the printed NO VERDICT follows from the printed legs).

---

## 7. Arm ST, g1 adc_step_response_and_overdrive

**Raw lines used:** L169-L170 (wire), L171 (F and lent nulls), L172-L175 (CAP rows), L176-L179 (STG, STV,
STN, STD), L180-L195 (OD rows), L196-L219 (control and legs), L208-L209 and L220-L221 (verdicts),
L210 and L222 (ODS sub-readings).

**Capture controls (re-derived)**

- CAP0 (L172): one edge at 1541 in all three runs, inside 1008 .. 3000; pre window 496 ones of 496 (constant
  1); before 1008 of 1008; tail 0, B 4096 (a clean 1-then-0 capture). F = 1541.
- CAP13 edge 1554 = 1541 + 13, stamp 1555 = 1542 + 13 (L173); CAPJ edge 1542 = 1541 + 1, stamp 1543 = 1542 + 1
  (L174); CAPR edge 1541, stamp 1542 (L175). All exact in all three runs.
- Note on the printed S of CAP13 / CAPJ / CAPR (18, 6, 5): those rows ran while F was still the provisional
  1536 (S:3407, F updated at S:3414), so S = edge - 1536 = 18 / 6 / 5. Printed-only values; no verdict reads
  them. Consistent with the edges above.
- Every capture row: `xfi 1` (first poll) and 1013 to 1023 of 1024 bytes changed (>= 512). Held.
- STG / STV order: STG before 179 / 179 / 181, end 836 / 837 / 835 (end - before = 657 / 658 / 654, each >= 1008 / 16 =
  63); STV before 834 / 836 / 835, end 179 / 180 / 179. Held. The densities (17.8 % and 82.7 to 82.9 %) equal
  P2's bracket G and V fractions (11705 / 65536 = 17.9 %, 54319 / 65536 = 82.9 %), so the streamer is capturing
  P2's ADC bitstream and not another pin.
- Borrowed control (L197, L77): SN held, P2 legs and shift leg held; lent nulls 127 and 128 recomputed in
  section 2.

**Per verdict row, from the printed counts** (pre = ones in F-512 .. F-16 of 496; wd = ones in the 256-sample
class window at F + 512; we = first 32 of it; tail = ones in samples 4096 .. 8191 of 4096; thresholds: pre
constant on the right rail, tail 410 .. 3686, wd 26 .. 230, we 4 .. 28):

| Row | pre | S | tail (3 runs) | wd | we | finder ODT / ODTL: pre, wd (hold), wl, el | Result |
|---|---|---|---|---|---|---|---|
| 10x ODH (L180) | 1 (496) x3 | 309 x3 | 2008 / 2006 / 2009 | 126 / 126 / 125 | 16 / 16 / 15 | pre 1, wd 256, wl 125 / 126 / 125, el 16 / 16 / 16 (L183) | RETURN |
| 10x ODL (L181) | 0 (0) x3 | 345 x3 | 2009 / 2010 / 2009 | 126 / 125 / 125 | 15 / 16 / 15 | pre 0, wd 0, wl 125 / 125 / 125, el 15 / 16 / 15 (L184) | RETURN |
| 100x ODH (L188) | 1 (496) x3 | 438 / 439 / 440 | 2451 / 2444 / 2453 | 152 / 152 / 153 | 18 / 19 / 20 | pre 1, wd 256, wl 152 / 152 / 154, el 19 / 18 / 20 (L191) | RETURN |
| 100x ODL (L189) | 0 (0) x3 | 344 / 345 / 345 | 2477 / 2478 / 2479 | 155 / 154 / 155 | 19 / 18 / 19 | pre 0, wd 0, wl 156 / 155 / 155, el 20 / 19 / 19 (L192) | RETURN |

All four rows: pre constant on the right rail (ODH at 1, ODL at 0, EF-024) in every run, tail inside range,
wd inside 26 .. 230, we inside 4 .. 28 -> RETURN-WITHIN-W for each, every run, no split. The printed verdict
lines carry the same S, ones, wd, we and `fin` triples as the raw rows (checked against L180-L192:
`fin 496/125/16`, `0/125/15`, `496/152/19`, `0/156/20` and the runs after them).

**Legs, re-derived**

- Saturation finder (CAP0 pre constant 1): held. Finder hold (ODT / ODTL: pre on the rail, wd >= 243 or <= 13):
  ODT wd 256 (all runs, both gains), ODTL wd 0 (all runs, both gains). Held. Finder late (wl 26 .. 230, el 4 ..
  28): see the table; all inside. Held.
- Visibility: ODX 10x and 100x pre not constant (ones 242 .. 244 and 298 .. 299, i.e. in range), wd 0 (<= 13);
  ODXU wd 256 (>= 243) in every run (L203-L204, L215-L216). Held.
- - leg (ODN: pre not constant, tail in range): 10x tail 2008 / 2009 / 2009; 100x 2465 / 2465 / 2467. Held.

**Is the "return" the settled level, and could another reason produce it?**

- The returned density equals the settled level, not just "inside 26 .. 230": ODN (null held) wd at 10x is
  126 / 126 / 126 against ODH 126 / 126 / 125; at 100x ODN 155 / 155 / 154 against ODH 152 / 152 / 153 and ODL
  155 / 154 / 155. The early window we matches too (10x 16 against 16; 100x 19 to 20 against 18 to 20).
- Right-rail pre, finder hold, finder late and the visibility legs close the three alternatives the header
  names: a bitstream that was never saturated (pre constant, S 309 to 440 samples after the action), one that
  leaves the rail whether or not the action happens (ODT / ODTL hold at wd 256 / 0 until the late action), and
  an action that does not reach the pad (ODX / ODXU).
- What the verdict does not say, and the raw values show: S (first sample off the rail) is 309 / 345 at 10x and
  438 / 344 at 100x, while the only in-range-chain reading printed is ODS at 100x, S = 128 / 127 / 127 (L193).
  The first departure from the rail is therefore a few hundred clocks after the action, beyond the chain lag of
  an in-range step at 100x; the verdict bounds the whole return by W + 28 = 540 clocks and states a lag under W
  is not told apart. At 10x ODS has no defined S (pre not constant, L185), so no chain-lag figure exists there.
- The window is placed from CAP0's DRVL edge, but the OD rows act by WRPIN of P0's DAC; ODX / ODXU measure the
  WRPIN path from in-range and read rail by F + 512; the header states this.

Verdicts: 10x ODH, 10x ODL, 100x ODH, 100x ODL **RETURN-WITHIN-W** (W = 512 clocks, a design window, within
W + 28), one board, 200 MHz, drive and gains as run. Printed verdicts reproduced. VOID: no.

---

## 8. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| Suite wire gate | PASSED (FOUND at 13 of 13) | yes | no |
| SN P2 | NULL-FITS-RECIPROCAL-GAIN | yes | no |
| SN P0 | NULL-FITS-RECIPROCAL-GAIN | yes | no |
| DR 990R | AT-NOMINAL | yes | no |
| DR 600R | AT-NOMINAL | yes | no |
| DR 124R | AT-NOMINAL | yes | no |
| DR 75R | AT-NOMINAL | yes | no |
| DF 990R | IN-DS-BAND | yes | no |
| DF 600R | IN-DS-BAND | yes | no |
| DF 124R | IN-DS-BAND | yes | no |
| DF 75R | IN-DS-BAND | yes | no |
| DO | SAMPLES-PIN | yes | no |
| AR 1x | LOADS | yes | no |
| AR 3.16x | LOADS | yes | no |
| AR 10x | LOADS | yes | no |
| AR 31.6x | LOADS | yes | no |
| AR 100x | LOADS | yes | no |
| TH PS | NO VERDICT (finder legs TNP, TN failed) | yes | **yes** |
| TH PD | NO VERDICT (same) | yes | **yes** |
| TH PC | NO VERDICT (same) | yes | **yes** |
| ST 10x ODH | RETURN-WITHIN-W | yes | no |
| ST 10x ODL | RETURN-WITHIN-W | yes | no |
| ST 100x ODH | RETURN-WITHIN-W | yes | no |
| ST 100x ODL | RETURN-WITHIN-W | yes | no |

**VOID list:** TH PS, PD and PC. Cause the raw lines point to: the digital-stand-in finder legs TNP and TN read
all zeros over 512 steps in every run (L141, L142), a rig defect in the A = OUT-bit stand-in path (section 6),
not in the wire, P0, or P2's pad reader. The finder legs are the legs of all three verdicts, so none of them can
be read.

**Points where I could not reproduce a printed value:** none. Every printed spread, residual (to its 1/16-code
truncation), Ro, deviation, fraction, d0 / d2, Rx, CAP offset and ST window count recomputes from the raw lines.
Display-only differences, all explained above: residual `0.00` is a truncation (section 2); `0.12` and `0.07` in
the DR sub-reading are truncated (section 3); the CAP13 / CAPJ / CAPR S values are measured from the provisional
F (section 7).

## 9. NOT CHECKED

- A recompile and the built binary's hash (no hash in the log; not in scope here).
- The raw scan rows of the SN ADC-GND legs (`held` only is printed), and Z0 / Z1 of every row other than the
  first of each arm (only row 0 of SN, DR, DO, AR is printed whole; the rest rests on the printed `brackets yes`
  and control lines and the drift sub-reading).
- That the log came from the intended build and load (operator statement, not in the log).
- The cause of the TN / TNP all-zero reading beyond the three candidates in section 6.
- VIO and any pin voltage in volts (the program does not measure them).
- Whether a short to P1 or P3 exists (the wire check does not read it).
