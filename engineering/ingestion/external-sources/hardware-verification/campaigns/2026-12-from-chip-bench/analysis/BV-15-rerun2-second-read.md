# BV-15 re-run 2 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-180925.log` (L = log file line), program
`tests/test-bv-15-pad-analog-jumpered.spin2` at HEAD f47e9e69 (S = program line). One bare wire P0-P2, N = 1
board, Rev C. Every verdict below was re-derived from the raw log rows with the program's own thresholds (S:865-916
constants, S:1783-2280 arm SN, S:2340-2688 DR / DO, S:2736-2878 AR, S:2948-3414 TH, S:3419-3852 OB,
S:3947-4439 ST, S:4498-4755 engine). Scripts (they read the log as data and print the recomputation):
`/tmp/claude-1000/s/525132025012/scratchpad/r2b/` - `common.py`, `sn.py`, `dr_do_ar.py`, `th.py`, `st.py`, `ob.py`;
run as `python3 -I <file>`. Not opened: the first reader's output for this run (`BV-15-rerun2.md`), nor any EF
entry. The earlier `BV-15-rerun-second-read.md` was read for its form and, in section 8, for a comparison of numbers
only.

Truncation note: `ln_q` truncates 1/16 code to two places (1/16 = .06 ... 15/16 = .93; unique), so every printed
null is restored to an exact multiple of 1/16 (`common.q16`); `ln_cent` and `ln_pm` truncate the same way.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Title line (`=== BV-15`) | L21 |
| Last report line before the closing line | L284 (`WIRE GATE: PASSED`) |
| Report lines L21..L284 | 264 |
| Closing line (L285) | `--- end of report: 264 lines above ---`, whole, one line |
| N against count | 264 = 264: matches |
| `Cog0` lines in the file (grep -c) | 271 = 5 loader (L13, 14, 15, 19, 20) + 264 report + L285 + L286 (`=== END ===`); no foreign line inside L21..L284 |
| `[CUT]` (grep -c) | 0 |
| FAILED / NO VERDICT / INCONCLUSIVE / NOT RUN / NOT FOUND outside the pre-registered text | none: all 17 hits are on L24-L38 (the pre-registered outcome lines) |
| End marker | `=== END ===` L286, runner shutdown L287-L288 |
| Words | L39-L40 `equal to the hand-decoded words: yes` |
| Run time | L21 18:09:26.913 to L286 18:09:32.085 = 5.2 s (hang limit 30 s) |
| Report-line estimate | header says "about 270"; 264 printed |
| Version | `git status` shows the program unmodified against HEAD f47e9e69; source mtime 17:44:33, `bench/build/...bin` mtime 18:09:25.31, download L12 at 18:09:25.607: the binary was built after the source and just before the run. The .bin hash is not in the log. |

LOG TAIL LOST does not apply.

Wire gate: 15 lines `WIRE P0 - P2 (` in the file (grep -c 15); 15 of 15 read exactly
`3/3/3 0/0/0 3/3/3 0/0/0 | 3/3/3 0/0/0 3/3/3 0/0/0 -> FOUND` (grep -c of the whole string: 15): before any arm (L41),
and the start and end of each of the seven arms (L44-45 SN, L101-102 DR, L124-125 DO, L136-137 AR, L158-159 TH,
L198-199 ST, L254-255 OB). `WIRE GATE: PASSED - ... all seven arms` reproduced. Alternative path the wire check does
not exclude: a stray short from P0 or P2 to P1 or P3 (the meter pins, and arm OB's reading pins P1 / P3); no
control reads it.

---

## 1. Arm SN (what the second re-run changed: the null's reference)

Raw lines: L42-L43 (title, definition), L46 (bracket row 0), L47-L56 (nulls, slopes, raw nulls), L57-L58 (shift rows),
L59-L64 (drift), L65-L80 (midspans), L81-L93 (control and legs), L94-L95 (verdicts), L96-L99.

### 1.1 The midspans (`sn.py`)

All 16 midspan lines (L65-L80), 3 runs each: the printed mid recomputed as (G + V + G end + V end) / 4 with integer
division from the four printed readings: 48 of 48 equal the printed mid, and `mid less 32,768` equals the printed
offset in 48 of 48. Each mid lies inside (G, V) at both ends. The offsets are +237 .. +251 counts (P2) and +218 ..
+238 (P0); the header quotes 207 .. 253 from the earlier logs.

### 1.2 The nulls, restored to 1/16 code (calibrated | raw 32,768)

| Pin | gain | calibrated, run 1 / 2 / 3 | raw, run 1 / 2 / 3 |
|---|---|---|---|
| P2 | 1x | 2041 / 2041 / 2041 | 2017 x3 |
| P2 | 3.16x | 2040 / 2041 / 2040 | 2033 x3 |
| P2 | 10x, 31.6x, 100x | 2040 x3 each | 2038, 2039, 2040 x3 |
| P0 | 1x | 2042 / 2041 / 2043 | 2020 / 2020 / 2021 |
| P0 | 3.16x | 2050 x3 | 2044 / 2043 / 2043 |
| P0 | 10x | 2053 x3 | 2050 / 2051 / 2051 |
| P0 | 31.6x, 100x | 2054 x3 | 2053 / 2053 / 2053 and 2053 / 2054 / 2054 |

(units of 1/16 code; 2040 = 127.50.) Every one of the 30 calibrated and 30 raw cells printed as a code, none `none` /
`several`, so no sentinel is in any fit.

Independent check of the reference swap, using only printed values: on the same segment the calibrated null less the
raw null must equal 16 x (mid - 32,768) / slope. Printed difference vs predicted, in 1/16 code: P2 1x 24 vs 24.4 / 23.9 /
24.5; 3.16x 7, 8, 7 vs 7.7 / 7.6 / 7.8; 10x 2 vs 2.4 / 2.5 / 2.5; 31.6x 1 vs 0.8; 100x 0 vs 0.3. P0 1x 22 / 21 / 22 vs
21.1 / 19.7 / 20.8; 3.16x 6, 7, 7 vs 6.6 / 6.7 / 7.0; 10x 3, 2, 2 vs 2.2 / 2.1 / 2.2; 31.6x 1 vs 0.7; 100x 1, 0, 0 vs 0.25.
All within 1.3 sixteenths (0.08 code). Not exact for P0 1x because the raw and calibrated crossings can sit on
neighbouring segments of different slope (160 .. 180 counts per code at 1x); I take that as the reason, I did not
see the scans.

### 1.3 Class, re-derived (S:1997-2051, S:2201-2228)

Spread = max - min over the five gains per run; fit n(g) = c + a / g by least squares on x = 1000, 316, 100, 32, 10
(exact floats, not the program's integer arithmetic).

| | run 1 | run 2 | run 3 | printed |
|---|---|---|---|---|
| P2 calibrated spread | 0.0625 | 0.0625 | 0.0625 | 0.06 x3 |
| P0 calibrated spread | 0.75 | 0.8125 | 0.6875 | 0.75 / 0.81 / 0.68 |
| fit residual, largest, P2 / P0 | 0.014 / 0.019 code | 0.036 / 0.009 | 0.014 / 0.033 | 0.00 (integer 1/16 truncation) |

Spread <= 16 sixteenths in all six pin-runs -> **NULL-FIXED** for P2 and for P0, every run. Reproduced (L94, L95).
The 1-code boundary is 0.19 code above P0's worst run (0.8125).

### 1.4 Legs and controls

- + leg: |slope| at 100x against 1x: P2 13970 / 14004 / 13924 vs 160 / 166 / 160; P0 14656 / 14590 / 14534 vs 168 /
  180 / 170. Held, both pins.
- Route legs: 1x rise 10460 / 10472 / 10466 (P2), 10650 / 10656 / 10644 (P0) against 65536 / 20 = 3276: held; 3.16x rise
  33200 ..., 10x and above 65536 / 65536. No null is missing (30 of 30), so the missing-null route leg is vacuous.
- Shift leg: pulled nulls restored: P2 1x 1872 / 1870 / 1871, 100x 1870 x3; P0 1x 1874 / 1874 / 1873, 100x 1886 x3. Plain
  less pulled = 169 / 170, 171 / 170, 170 / 170 (P2) and 168 / 168, 167 / 168, 170 / 168 (P0) sixteenths, equal to the
  printed 10.56 / 10.62 ..., each >= 16: held. (The known pull-up shifts the null by 10.5 codes against the 1-code spread
  it must resolve.)
- Brackets: row 0 whole at L46 (Z0 0 < G < 32768 < V < Z1 65536; end G, V inside; timeouts 0, three runs, both pins). Rows
  1..15: only `brackets yes` (L47-L56), the 16 midspan lines (every G and V pair, start and end, is in range and the
  mid is inside), and the control line. Z0, Z1 are a constant 0 / 1 stream, 0 and 65,536 in row 0.
- - leg (ADC GND finds no null): only `held` printed (L84-L85). The GND scans are not printed; the two GND midspans
  (L75-L76) are. Not re-derivable.
- Lent nulls (L99): P2 10x and 100x, 2040 x3 each -> (2040 + 8) / 16 = 128 for both; printed 128 / 128. Reproduced.
- Sub-reading L98, P0 less P2: 1x 0.06 / 0.00 / 0.12, 3.16x 0.62 / 0.56 / 0.62, 10x 0.81 x3, 31.6x 0.87 x3, 100x 0.87 x3:
  recomputed equal.
- Drift (L59-L64): largest |end - start| is 516 ppm of the span (row 4 run 2, P2's G), about 22 counts, 0.14 code at
  the 1x slope.

### 1.5 Reached another way: the reference frame

The class is a function of the reference. With the printed raw 32,768 nulls and the same thresholds the program would
read **NULL-FITS-RECIPROCAL-GAIN for both pins, every run**: P2 spread 1.4375 (every run), P0 2.0625 / 2.125 / 2.0625,
largest residual 0.024 and 0.05 code. So FIXED-versus-FITS is decided entirely by the choice of (G + V) / 4 against
32,768, a choice the program fixes before the run and prints beside. What supports the calibrated frame in the data:
the 31.6x and 100x nulls move by at most 1/16 code between the two frames (slope 5000 .. 14000 counts per code), so they
are frame-independent; P2's calibrated 1x null (127.56) lands within 0.06 code of them (127.50), while its raw 1x null is
1.4 codes away. For P0 the calibrated 1x null (127.62) is 0.75 code below its frame-independent 100x null (128.37) and the
raw 1x null 2.06 codes below: the frame removes most of P0's move, not all (next paragraph). What no leg tests: that the ADC's
transfer is symmetric between its G and V readings (header "not excluded"), and that a count offset, not a code
offset, is what the ADC has. Both are the program's stated assumptions.

P0 is not "no movement": its calibrated null rises 1x 127.62 -> 3.16x 128.12 -> 10x 128.31 -> 31.6x / 100x 128.37, the same
in all three runs (run-to-run spread of the P0 1x cell 0.125 code, the other cells 0; the largest drift peak 0.14), a 0.69 .. 0.81 code
monotonic move that fits c + a / g (residual 0.01 .. 0.03 code). NULL-FIXED here is the pre-registered class
(spread <= 1 code), not an absence of gain dependence. P2 moves 0.06 code. P0's 100x null is 0.87 code above P2's
(the P0-less-P2 sub-reading), while at 1x they agree to 0.06: a pin-to-pin difference that appears only with gain, and
is not a ladder difference (a ladder difference would show at 1x).

A load path not excluded: the other pin's ADC loads the 124 ohm DAC at the higher gains (AR, section 5: 503 k at 1x
down to 16 k at 31.6x); at the null the pad sits at the ADC's own midpoint, so a load returned there draws no current
and the null would not show it. No leg varies it.

- VOID: no. Scope: the verdict is relative to the calibrated midspan reference; under the raw reference both pins read
  NULL-FITS-RECIPROCAL-GAIN.

---

## 2. Arms DR and DF (unchanged arm; `dr_do_ar.py`)

- Ro: dn = (MID - DN) / DN, up = (UP - MID) / (1 - UP), x 1500 ohm; the six printed Ro values per mode and run (60 in
  all, with the 15 k row) equal my recomputation to the printed 0.01 ohm. Deviation from nominal (990 / 600 / 123.75 / 75):
  990R -1.2 .. -1.7 %, 600R -0.4 .. -0.8 %, 124R +0.2 .. +1.0 %, 75R +1.2 .. +2.2 %. All inside +/- 25 % (250 per-mille);
  every loaded difference >= 5,000 ppm -> **AT-NOMINAL** x4, every run.
- FS: 990R 999108 .. 999249, 600R 609526 .. 609764, 124R 999906 .. 1000046, 75R 606373 .. 606508 against 956,522 ..
  1,047,619 (3.3 V modes) and 579,710 .. 634,921 (2.0 V modes): **IN-DS-BAND** x4. Reproduced.
- Legs: FS > MID > ZERO by >= 5,000 each (least margin 301 k, 75R run 1): held; - leg |FL - MID| <= 500: largest 234 (600R run 3),
  188 (75R run 3), 165 (15 k run 2): held; + leg 15 k row Ro / Rl = 9.66 M, 9.66 M, 9.67 M ppm against 3 M, resolved: held.
- Sub-reading ratios to 990R: 600R 0.61 / 0.61 (nominal 0.606), 124R 0.12 (0.125), 75R 0.07 (0.076): equal.
- Alternative paths: Ro rests on 1.5 kohm nominal and includes P2's ADC input in parallel (the verdict says so); FS is a
  fraction of P2's own GIO .. VIO span, VIO unmeasured.
- VOID: no.

## 3. Arm DO (`dr_do_ar.py`)

- d0 = UP - DN on P0, d2 on P2: 393106 / 393560, 393368 / 393534, 393096 / 393477 (printed L133 equal). |d0 - d2| 454 / 166 /
  381 against |d2| / 10 + 1000 = 40356 / 40353 / 40347 (my arithmetic: |d2| / 10 + 1,000, the program's do_tol uses
  |d2| / 10 + 2 x 500 = the same); d2 >= 10,000: **SAMPLES-PIN**, every run.
- + leg DOP: d0 498255 / 498601 / 498255, d2 498158 / 497924 / 497842 (|d0 - d2| 97 / 677 / 413 against a tolerance of
  about 50.8 k): held. - leg FLH - FLL: P0 23 / -185 / -23, P2 0 / 0 / -118 ppm, all <= 1,000: held. Control: U0
  501560 .. 501826 (P0) and 502147 .. 502181 (P2) inside 50,000 .. 950,000: held. OFF -262710 / -262885 / -262842 (P0's ADC
  off reads as a constant-0 stream): printed only.
- Sub-reading f0 - f2 at U0: -610 / -574 / -321, equal to L134.
- VOID: no.

## 4. Arm AR (`dr_do_ar.py`)

- Class per gain from (dA, dB, dA2, dA15, dB15): drift |dA - dA2| <= 1,000 in every cell; dB >= 50,000 at 1x, 3.16x, 10x,
  31.6x -> dl = dA - dB (run 1) = 143.7 k, 324.3 k, 533.3 k, 673.8 k > 1,000 -> LOADS; at 100x dB (150 k) is 36.4 .. 36.6 k < 50,000,
  so the 15 k drive: dA15 969850 >= 50,000, dl = 366.6 k > 1,000 -> LOADS. Rx = Rd x 1 / (1 / dB - 1 / dA) recomputed
  with integer division: 21 of 21 printed Rx equal (e.g. 503382, 158706, 51206, 16429, 23940).
- Legs: AR+ LOADS x3, Rx 148508 / 148429 / 148541 vs 150 k nominal: held. AR-: dA - dB = 45 / -47 / -162 (within +/- 1,000):
  NO-EXTRA-LOAD-RESOLVED, printed `Rx above 88809946 / 88809946 / 88757396` equal: held. Control: dA >= 50,000 at 150 k or
  15 k on all 7 rows, 3 runs: held.
- Alternative path: Rx at 10x and above is drive dependent (the 100x row is read on the 15 k drive and gives 23.9 k, the
  31.6x row on the 150 k drive 16.4 k): not one input resistance; the header names it.
- VOID: no.

## 5. Arm TH (`th.py`; the finder rows renamed FN / FNP)

- All 19 rows x 3 runs parsed. For every row and run: printed sum = 8192 - U16 - Dn16 (the identity from `sw_an`, S:3072),
  so the printed U, Dn and sum agree.
- Finder legs (S:3351-3354): FNP U = 160.00, Dn = 96.00 exactly ($A0 x 16 = 2560, $60 x 16 = 1536), inside (ends 0/16/16/0),
  3 of 3 runs: held. FN U = Dn = 128.00 exactly, inside, 3 of 3: held. The renamed rows' values are the earlier run's
  SN / SNP values unchanged (128 / 128, 160 / 96).
- Other legs: PL bracket 0/16/16/0 x3 held; TF1 sum 8192 held; TF0 sum 0 held; CF1 8192 held; CF0 0 held; PS inside held.
- PS: U 163.00, Dn 88.00, H 75.00 (>= 2), band 0/0 -> **HYSTERESIS** x3. Reproduced. PL trip 121 (474 per-mille of VIO)
  lies between PS's falling 88 (345) and rising 163 (639).
- PD, PC: U - level = 0 at $40, $80, $C0 in all three runs, band 0, no half outside, spread 0 <= 2 codes ->
  **OFFSET-CONSTANT** x2. Reproduced. As in the earlier second read, the zero is "the comparator trips where an identical
  ladder code sits, to one code", a ladder-relative result (not a threshold in volts or per-mille of VIO); no band step
  appears at the trip in any of the 18 sweeps.
- Diagnostic: TN ZERO, TNP ZERO (read by nothing), D1L ZERO, D1H FOLLOWS-OUT, D1F FOLLOWS-OUT -> **R1** (S:3008-3017).
  Printed L194-L195 equal. It gates nothing.
- Alternative paths: PS's hysteresis was not separated from a Schmitt-specific path artefact by the finder (the finder
  runs Pin Logic only); one board, one pad (P2), codes of P0's 990 ohm ladder. Same as the earlier second read.
- VOID: no (PD, PC scope-limited as above).

## 6. Arm ST (`st.py`)

- Capture controls: CAP0 edge 1541 in 3 of 3 runs (1008 .. 3000), so F = 1541; CAP13 1554 = F + 13, CAPJ 1542 = F + 1,
  CAPR 1541 = F + 0; stamps 1542 / 1555 / 1543 / 1542 step 13 / 1 / 0; every one of 24 capture rows x 3 runs has xfi 1 and
  wr 1015 .. 1023 (>= 512). STG before 180 / 180 / 181 vs end 835 / 836 / 837 (rise >= 63); STV before 837 / 836 / 835, end
  180 / 180 / 179: held. Borrowed control (SN's controls, P2 legs, P2 shift leg held; lent 128 / 128): held.
- Per row, per run (pre of 496 ones = constant 1, 0 = constant 0; wd of 256; we of 32; tail of 4096 in 409 .. 3686):

| Row | pre | tail | wd | we | finder pre / hold wd / wl, el | class |
|---|---|---|---|---|---|---|
| 10x ODH | 1 x3 | 2107, 2107, 2108 | 131, 132, 131 | 16, 16, 17 | 1; 256; 131, 132, 132 / 16, 16, 16 | RETURN-WITHIN-W |
| 10x ODL | 0 x3 | 2110 x3 | 132 x3 | 16, 17, 17 | 0; 0; 132, 131, 132 / 17, 16, 17 | RETURN-WITHIN-W |
| 100x ODH | 1 x3 | 2440, 2449, 2445 | 153, 152, 152 | 19, 19, 20 | 1; 256; 153, 152, 153 / 19, 18, 19 | RETURN-WITHIN-W |
| 100x ODL | 0 x3 | 2477, 2481, 2480 | 155, 156, 155 | 19, 20, 19 | 0; 0; 156, 155, 155 / 19 x3 | RETURN-WITHIN-W |

  Visibility: ODX (10x, 100x) pre not constant, wd 0 (<= 13); ODXU wd 256 (>= 243): held. - leg ODN pre not constant, tail
  2109 / 2109 / 2109 (10x), 2469 / 2464 / 2470 (100x) in range: held. Finder hold ODT wd 256, ODTL wd 0; late wl 26 .. 230
  and el 4 .. 28 on all four finders: held. The printed `fin a/b/c` triples (L237-L250) equal mine.
- The null lent is now 128 at 10x (it was 127 before the SN fix) and 128 at 100x, 0.5 code above the true 127.5. The ODN
  density at code 128 against the gain's slope is consistent: the null's reading 33013 / 65536 x 256 = 129 ones, plus
  0.5 code x slope / 65536 x 256 = +3.1 at 10x (1590 counts per code) and +27.3 at 100x (13970): expected 132 and 156,
  observed ODN wd 132 .. 133 and 154 .. 155.
- Alternative paths: as the header says, the windows are placed from CAP0's DRVL edge, the OD rows act by WRPIN of P0's
  DAC word; S 321 .. 329 (10x) and 344 .. 437 (100x) against ODS at 100x S = 127 means the step includes pad settling and
  the DAC's travel, and a lag under W is not told apart. ODS at 10x has no S (pre not constant).
- VOID: no.

## 7. Arm OB (new; `ob.py`; the question VO-J-176)

All masks derived here from the stated semantics, not from the source's constants: the sequence steps (DIR, OUT) =
00 11 01 11 01 00 01 11 10 00 01 (S:3438 flags 0, 3, 1, 3, 1, 0, 1, 3, 2, 0, 1; bit 0 OUT, bit 1 DIR).

| Model | my string | source mask | equal |
|---|---|---|---|
| LIVE DIR AND OUT | 01010001000 | OM_LIVE 138 | yes |
| REGISTER (value of OUT when DIR was last high, initial 0) | 01111111000 | OM_REG 254 | yes |
| UNGATED OUT alone | 01111011001 | OM_UNG 1246 | yes |
| (c) state s = DIR x4 + OUT x2 + P0 level: OUT gated by DIR | 00000011 | OM_CAND $C0 | yes |
| (c) OUT alone / pad / DIR AND pad | 00110011 / 01010101 / 00000101 | $CC / $AA / $A0 | yes |
| (d) state t = cog0 DIR x8 + cog0 OUT x4 + engine DIR x2 + engine OUT: own+own | 0001000100010001 | ob_dm(0) | yes |
| (d) own DIR + OR OUT / OR DIR + own OUT / OR + OR | 0001001100010011 / 0001000101010101 / 0001001101011111 | ob_dm(1..3) | yes |

The six strings printed on L256, L262, L265 equal mine.

### 7.1 Sequence rows (L257-L261)

Each of OBL1 (P1 Pin Logic, float drive), OBL3 (P3, float), OBF1 (P1, fast drive), OBS1 (P1 Pin Schmitt, float), OBB1 (P1,
IN = (A = P0 high) AND (B = OUT), float) prints `01010001000` in all three runs (15 of 15 strings identical).
- + leg (steps 1, 3, 7 read 1): 15 of 15. - leg (steps 0, 8, 9 read 0): 15 of 15. The program's - leg omits step 5 (also
  OUT low); step 5 reads 0 in 15 of 15 anyway.
- Class by comparison with the three models: the string equals LIVE. REGISTER would read 1 at steps 2, 4, 5, 6 and
  UNGATED at steps 2, 4, 6, 10; every row reads 0 at all of them, so neither is reachable -> **LIVE-DIR-GATED** x5 rows.
  Reproduced (L277-L281).
- Control (stability): every step is written 0 or 1 (capBuf pre-filled $FF, an unwritten step would set the unwritten
  mask and fail the control); the printed control line says "every read a 0 or 1 that its final read repeated", but
  sequence rows read each step once, so for them only the written-0-or-1 part exists (S:3490-3494); (c), (d), (d) control
  rows do compare a setup read with a final read (S:3529-3533).

### 7.2 (c) the wired pad against OUT (L263-L264)

OBCS (P2, A = OUT, float, P0 driving the pad) reads `00000011` x3. It equals "OUT gated by DIR, pad ignored" and differs from OUT
alone at states 2, 3, from the pad at 1, 3, 5, 6, from DIR AND pad at 5, 6. OBCP (A = own pad) reads `01010101` x3: + leg (1 where
P0 high: states 1, 3, 5, 7) 12 of 12, - leg (0 where P0 low: 0, 2, 4, 6) 12 of 12. The discriminating states: state 5 (DIR 1,
OUT 0, pad high) reads 0 and state 6 (DIR 1, OUT 1, pad low) reads 1 - the reading follows OUT and not the pad when DIR is
high; states 2, 3 (DIR 0, OUT 1) read 0 with the pad low and high - DIR low gates it. Class **READS-OUT-NOT-PAD, GATED-BY-DIR**.
Reproduced (L282).

### 7.3 (d) whose DIR and OUT (L266-L267)

OBD reads `0001000100011111` x3. The states that read 1 are 3, 7, 11 (engine DIR and OUT both high, cog 0 anything) and 12,
13, 14, 15 (cog 0 DIR and OUT both high, the engine anything). None of the four pre-registered models equals it:

| model | differs from the reading at states |
|---|---|
| own+own | 12, 13, 14 |
| own DIR + OR OUT | 6, 12, 13 |
| OR DIR + own OUT | 9, 12, 14 |
| OR + OR | 6, 9 |

It equals, exactly, a fifth model that the program does not carry: (cog 0 DIR AND cog 0 OUT) OR (engine DIR AND engine OUT), i.e. each
cog's DIR AND OUT on its own, ORed. States 6 (engine DIR + cog 0 OUT) and 9 (cog 0 DIR + engine OUT) read 0, so a DIR from one cog
and an OUT from the other do not combine. Legs: + (state 3 reads 1) 3 of 3, - (state 0 reads 0) 3 of 3; control OBDC (cog 0
alone drives P1 in Pin Logic, fast drive) reads `01` x3 (cog 0's OUTA / DIRA writes reach the pin). Class **OTHER**, as printed
(L283). The OB (d) answer I take from the data is the fifth model's string, not a class the program names.

### 7.4 The OB answer as I read it

Does the own-OUT A input (selector %0100) depend on DIR? **Yes, on this board.** In all five sequence rows (P1 and P3, float and
fast drive, Pin Logic and Pin Schmitt, and through the B selector) the reading is DIR AND OUT at all 11 steps, every run; it is
neither a register that holds OUT across DIR low (steps 5 and 6 read 0) nor OUT alone (steps 2 and 4 read 0). In the wired (c)
rows it follows P2's OUT, not the pad P0 drives against it, and is 0 whenever DIR is low. In (d) a cog's own DIR AND OUT counts, and
cog 0's counts on P1 as well, but the DIR of one cog does not gate the OUT of the other. One board, Pin Logic / Pin Schmitt only,
P1, P2, P3 only; the program claims no mechanism and neither do I. It agrees with the TH diagnostic (L194: TN and D1L, DIR low,
read 0; D1H, D1F, DIR high, follow OUT).

- Alternative paths not excluded: the reading is taken with TESTP on the IN of a pin whose A is the selector: a path that
  gates the reading in the pin's IN logic rather than the selector itself cannot be told apart (the program says it names no
  mechanism). Float drive (DS:1147) is used in every row but OBF1 and the OBDC control, so a pad read cannot be the source;
  OBF1 (fast) gives the same string. One 2,000-clock settle per step: a slower register is not excluded (the +/- legs would not
  see it). Cogs other than cog 0 as the second cog and OUTH / OUTL / DRVH / DRVL writes are not run.
- VOID: no (the (d) class is OTHER, reported with its string).

---

## 8. Comparison with the earlier run's second read (numbers only)

| Arm | This run | Earlier run (`BV-15-rerun-second-read.md`) | Same class | Note |
|---|---|---|---|---|
| SN P2 | NULL-FIXED, spread 0.06 | NULL-FITS-RECIPROCAL-GAIN, 1.44 .. 1.50 | no (the reference) | raw nulls equal the earlier ones: P2 2017, 2033, 2038, 2039, 2040 |
| SN P0 | NULL-FIXED, spread 0.69 .. 0.81 | NULL-FITS-RECIPROCAL-GAIN, 2.00 .. 2.12 | no (the reference) | raw P0 2.06 .. 2.13, as before |
| DR / DF | AT-NOMINAL x4, IN-DS-BAND x4 | same | yes | 990R run 1 up 974.22 vs 972.32 earlier |
| DO | SAMPLES-PIN, d0 393096 .. 393368 | SAMPLES-PIN, d0 393086 .. 393276 | yes | |
| AR | LOADS x5; 1x dA - dB 143.7 k | 143.5 .. 143.8 k | yes | |
| TH PS / PD / PC | HYSTERESIS; OFFSET-CONSTANT x2 | same | yes | U / Dn identical |
| ST | RETURN-WITHIN-W x4 | same | yes | 10x wd 131 .. 132 vs 124 .. 126 before; the lent null moved 127 -> 128 (+1 code x 1590 counts per code = +6.2 ones of 256, observed +6 .. +7); 100x wd 152 .. 156 as before (null unchanged) |

---

## 9. Summary table

| Arm | My verdict | VOID |
|---|---|---|
| Suite wire gate | PASSED (15 of 15 FOUND) | no |
| SN P2 | NULL-FIXED (spread 0.0625 code, every run); under the raw 32,768 reference NULL-FITS-RECIPROCAL-GAIN | no, reference-relative |
| SN P0 | NULL-FIXED (spread 0.6875 .. 0.8125 code; a 0.7 .. 0.8 code monotonic move, below the 1-code class edge) | no, reference-relative |
| DR 990R / 600R / 124R / 75R | AT-NOMINAL (each) | no |
| DF 990R / 600R / 124R / 75R | IN-DS-BAND (each) | no |
| DO | SAMPLES-PIN | no |
| AR 1x / 3.16x / 10x / 31.6x / 100x | LOADS (each); Rx at 10x and above drive dependent | no |
| TH finder + leg FNP, - leg FN | held, held | no |
| TH PS | HYSTERESIS (H 75 codes; 163 / 88) | no |
| TH PD | OFFSET-CONSTANT (U - level 0), ladder-relative | no, scope-limited |
| TH PC | OFFSET-CONSTANT (same) | no, scope-limited |
| TH diagnostic | R1 (lead only) | n/a |
| ST 10x ODH / ODL | RETURN-WITHIN-W (each) | no |
| ST 100x ODH / ODL | RETURN-WITHIN-W (each) | no |
| OB OBL1, OBL3, OBF1, OBS1, OBB1 | LIVE-DIR-GATED (each) | no |
| OB (c) pad against OUT | READS-OUT-NOT-PAD, GATED-BY-DIR | no |
| OB (d) whose DIR and OUT | OTHER: reading = (cog 0 DIR AND OUT) OR (engine DIR AND OUT) | no |

**VOID list:** none.

**Points I could not reproduce:**
- SN - leg (ADC GND finds no null, both pins) and the bracket Z0 / Z1 of SN rows 1-15 (and every row after the first in DR,
  DO, AR): only `held` / `brackets yes` are printed, the scans are not.
- The SN null cells themselves: the scans are not printed, so the 30 calibrated nulls are checked against their midspans and
  raw nulls (section 1.2, within 0.08 code), not recomputed from the scan.
- The OB control wording: "every read a 0 or 1 that its final read repeated" is true of the (c), (d) and (d) control rows only; the
  sequence rows have a written-0-or-1 check and no repeat read.

## 10. NOT CHECKED

- A recompile and the .bin's hash (only the mtimes, section 0).
- That the log came from the intended board and wiring (operator statement); a short from P0 or P2 to P1 or P3.
- Which ladder the Pin > D comparator uses as its reference (no source read here states it).
- Volts and ohms in absolute terms; any mechanism for the OB result.
- The run of the earlier log itself; EF entries.
