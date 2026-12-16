# BV-15 re-run second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-163856.log` (L = log file line), program
`tests/test-bv-15-pad-analog-jumpered.spin2` at commit 8986c5e3 (S = program line). One bare wire P0-P2, N = 1
board, Rev C. Every verdict below was re-derived from the raw log rows with the program's own thresholds
(S:556-770 constants, S:2646-3177 arm TH, S:3922-3958 sweep engine, S:1654-1840 arm SN code). Arithmetic by hand
from printed values; no script was written or run, and `analysis/recompute-bv15.py` was not run or read.
Not opened: any other reader's output. EF-252 .. EF-257 were read only after the derivations below, for the
comparison column.

Truncation note: `ln_q` truncates 1/16 code to two places (1/16 = .06, 3/16 = .18, 5/16 = .31, 6/16 = .37,
7/16 = .43, 9/16 = .56, 10/16 = .62, 11/16 = .68, 13/16 = .81, 14/16 = .87), so each printed null is one exact
multiple of 1/16 code and is restored below.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Title line (`=== BV-15`) | L21 |
| Last report line before the closing line | L232 (`WIRE GATE: PASSED`) |
| Report lines L21..L232 | 212 |
| Closing line (L233) | `--- end of report: 212 lines above ---`, whole, one line |
| N against count | 212 = 212: matches |
| `Cog0` lines in the file (grep -c) | 219 = 5 loader (L13, 14, 15, 19, 20) + 212 report + L233 + L234 (`=== END ===`); no foreign line inside L21..L232 |
| `[CUT]` (grep -c) | 0 |
| End marker | `=== END ===` L234, runner shutdown L235-236 |
| Words | L38 `equal to the hand-decoded words: yes` |
| Run time | L21 16:38:57.79 to L234 16:39:02.79 = 5.0 s (header estimate about 5 s; hang limit 30 s) |

LOG TAIL LOST does not apply. 212 matches the header's estimate (the run of 160516 had 204, plus 8).

Wire gate: 13 checks (L39; start/end L41-42 SN, L80-81 DR, L103-104 DO, L115-116 AR, L137-138 TH, L177-178 ST).
Each prints `3/3/3 0/0/0 3/3/3 0/0/0 | 3/3/3 0/0/0 3/3/3 0/0/0 -> FOUND`. 13 of 13, so `WIRE GATE: PASSED` (L232)
reproduced. Alternative path the wire check does not exclude: a stray short from P0 or P2 to P1 / P3 (the
meter / finder pins); no control reads it.

---

## 1. Arm TH (the arm this re-run exists for)

### 1.1 Rows, from raw (L139-L157); all three runs identical in every row

| Row | U / Dn | ends (0,255 up / 255,0 down) | band | cross | sum | check of sum |
|---|---|---|---|---|---|---|
| PL (L139) | 121.00 / 121.00 | 0/16/16/0 | 0/0 | 1/1 | 4320 | 2 x 16 x (256-121) = 4320 |
| TF0 (L140) | 256 / 256 | 0/0/0/0 | 0/0 | 0/0 | 0 | 0 at all 512 |
| TF1 (L141) | 0 / 0 | 16/16/16/16 | 0/0 | 0/0 | 8192 | 512 x 16 |
| TN (L142), diagnostic | 256 / 256 | 0/0/0/0 | 0/0 | 0/0 | 0 | 0 at all 512 |
| TNP (L143), diagnostic | 256 / 256 | 0/0/0/0 | 0/0 | 0/0 | 0 | 0 at all 512 |
| PS (L144) | 163.00 / 88.00 | 0/16/16/0 | 0/0 | 1/1 | 4176 | 16 x (93 + 168) = 4176 |
| PD $40 (L145) | 64 / 64 | 0/16/16/0 | 0/0 | 1/1 | 6144 | 2 x 16 x 192 |
| PD $80 (L146) | 128 / 128 | 0/16/16/0 | 0/0 | 1/1 | 4096 | 2 x 16 x 128 |
| PD $C0 (L147) | 192 / 192 | 0/16/16/0 | 0/0 | 1/1 | 2048 | 2 x 16 x 64 |
| PC R $40 / $80 / $C0 (L148-150) | 64 / 128 / 192 both halves | 0/16/16/0 | 0/0 | 1/1 | 6144 / 4096 / 2048 | as PD |
| CF0 (L151) | 256 / 256 | 0/0/0/0 | 0/0 | 0/0 | 0 | 0 at all 512 |
| CF1 (L152) | 0 / 0 | 16/16/16/16 | 0/0 | 0/0 | 8192 | 16 at all 512 |
| SN finder (L153) | 128.00 / 128.00 | 0/16/16/0 | 0/0 | 1/1 | 4096 | 2 x 16 x 128 |
| SNP finder (L154) | 160.00 / 96.00 | 0/16/16/0 | 0/0 | 1/1 | 4096 | 16 x (96 + 160) |
| D1L (L155) | 256 / 256 | 0/0/0/0 | 0/0 | 0/0 | 0 | 0 at all 512 |
| D1H (L156) | 128.00 / 128.00 | 0/16/16/0 | 0/0 | 1/1 | 4096 | |
| D1F (L157) | 128.00 / 128.00 | 0/16/16/0 | 0/0 | 1/1 | 4096 | |

Every sum equals the sum implied by the printed U and Dn. The capture buffer is pre-filled with $FF
(S:2674, S:2704), so a sum of 0 is 512 written zeros, not an unwritten buffer. `160.00` and `96.00` can only be
exact integers (a nonzero fraction would print as .06 or more).

### 1.2 Finder legs SN / SNP (the legs the first run failed)

- SNP: U = 160 = $A0 and Dn = 96 = $60 exactly, inside (0 at code 0, 16 at 255, both halves), 3 of 3 runs.
  S:3114 requires exactly this. **Held** (L159). Reproduced.
- SN: U = Dn = 128 = $80 exactly, inside, 3 of 3 runs. S:3115. **Held** (L160). Reproduced.
- Other legs: TF1 sum 8192 (PD + leg, L161), TF0 sum 0 (PD - leg, L162), CF1 sum 8192 (PC + leg, L163), CF0 sum 0
  (PC - leg, L164), PL bracket (L158, L139 ends 0/16/16/0, words yes), PS control (L165). All reproduced from the
  rows above. No band steps anywhere, so BAND RULE (sum of bands <= 2) holds for PS, PD and PC.
- What the finder legs exclude: an error in the sweep, the TESTP reads (16 per step, 2,000-clock settle) or the
  U / Dn reduction, because a known threshold and a known 64-code hysteresis come back exactly.
- What they do not exclude (the header says so, S:360-362): the stand-in reaches P2's IN through P1's pad and
  P2's A = pin - 1 selector, in Pin Logic mode; it never reads P2's own pad and never runs P2 in Schmitt,
  Pin > D or Pin > Adj mode. So the finder checks the counting path, not P2's input circuits in those modes.

### 1.3 PS: HYSTERESIS, reproduced

- Raw: PS U 163, Dn 88 in every run; H = 163 - 88 = 75 codes >= 2 (S:3138); bands 0 + 0 <= 2; PS inside.
- Legs: bracket PL held, SNP + held, SN - held, PS control held (L158-L160, L165). All needed legs (S:3127)
  held, so the class is read: nH = 3 of 3 -> `HYSTERESIS`. Printed L166 matches.
- Sub-reading (printed nowhere for PS, my arithmetic): rising trip 163/255 = 639 per-mille of VIO, falling
  88/255 = 345 per-mille; PL's single trip 121 = 474 per-mille lies between them (88 < 121 < 163).
- Alternative paths the controls do not exclude:
  1. A sweep-direction lag (DAC settling, read lag) producing H: excluded for Logic, Pin > D and Pin > Adj
     (PL, PD, PC and both finders read U = Dn exactly), so it would have to be specific to the Schmitt input.
     Not excluded for the Schmitt mode itself; the finder never runs Schmitt.
  2. The two trips are read on one pad of one board in one mode (P2, N = 1): a P2-only property or a board
     property is not separated from "the Pin Schmitt mode".
  3. No volts: values are codes of P0's 990 ohm DAC ladder.
- VOID: no.

### 1.4 PD and PC: OFFSET-CONSTANT, reproduced; the zero

- Re-derivation (S:2944-3014, S:2977): dOff = U - level x 16 per level and run: 64.00 - 64 = 0, 128.00 - 128 = 0,
  192.00 - 192 = 0, for PD (L145-147) and PC (L148-150), in every run. No half outside (all ends 0/16/16/0), no
  band step (nb = 0 <= 2), spread oMax - oMin = 0 <= 2 codes (S:2987) -> nC = 3 -> `OFFSET-CONSTANT`. Legs for
  PD: bracket, SNP, SN, TF1, TF0, rows ran: all held. For PC: bracket, SNP, SN, CF1, CF0, rows ran: all held.
  Printed L167, L168 match, `U - level 0.00` at all three levels in all three runs.

- **Is the zero structural?** From the code and the raw values:
  1. It is not a register or code identity. The two quantities are separate words on separate pins: the pad level
     is P0's WRPIN word `W_D990 | (code << 8)` (S:3946), stepped by the engine; the compared level is P2's own
     WRPIN word `W_LVL | (D << 8)` (PD, written once at setup, S:3077) or P3's DAC word `W_D990 | (R << 8)` (PC,
     S:3079). No instruction writes one from the other. By the documents the reference of Pin > D is "the pin's
     8-bit DAC" (SD:3893 lists a per-pin 8-bit DAC; SD:4090 calls it "internal-DAC-comparison mode"; the pin-mode
     table DS:1120 gives only "Pin > D"); I found no source line stating which ladder the comparator uses, so
     "P2's own ladder" is the reading, not a stated fact. PC uses P3's ladder through P3's pad.
  2. A nonzero value was possible and representable: U is the first code at which 16 of 16 reads are high, so
     U - level is an integer number of codes (ln_q would print -1.00, 2.00, ...) whenever no step sits in the
     0 < count < 16 band; PS shows the same machinery returning 163 / 88 against 121 for Logic.
  3. Raw values do show what the zero is. Band is 0/0 at every step of every Pin > D and Pin > Adj row, 18 sweeps
     (3 levels x 3 runs x 2 comparator kinds, each with 2 x 256 steps of 16 reads). A true tie between the pad
     level at code D and the reference at D would flip reads, so a count between 1 and 15 would turn up at the
     trip step somewhere. None did. So at code D the pad is cleanly on the high side of the reference (16 of 16)
     and at code D - 1 cleanly on the low side (0 of 16), in both halves: the offset of pad(D) over reference(D)
     is a small stable positive amount, below one code step. The printed 0.00 is that quantised to 1 code (this
     is my inference from the band count; no row measures a sub-code offset).
  4. What the quantity is, whatever it is called. U is a code of P0's DAC ladder and level is a code of another
     ladder of the same design in the same VIO group. Their ratio cancels VIO, GIO, temperature and any gain or
     offset error shared by the ladders. So U - level = 0 says: "the comparator trips where an identical ladder
     code sits, within one code". It cannot state a threshold as a fraction of VIO or in volts, and cannot
     separate a comparator offset from a ladder mismatch (the header says the same for PC, S:350-351). The zero is
     what ideal comparators and matched ladders return, so the result is consistent with, and does not test
     against, that ideal. PD and PC give identical trips with different references (P2's own ladder against P3's
     ladder), which supports that P0, P2 and P3 ladders match one another within a code at $40, $80, $C0.
  5. Conclusion for the arbiter: the zero is not a tautology of the program, so the verdict is not void, but
     OFFSET-CONSTANT here means "constant (zero) offset between two on-chip ladders, to one code". It must not be
     quoted as an input threshold in volts or in per-mille of VIO for Pin > D or Pin > Adj. Resolution is one code
     (no band step, no fractional U), against a class boundary of 2 codes.

- Alternative paths the controls do not exclude (PD and PC):
  1. A common-mode ladder error (all three ladders high or low together) is invisible by construction.
  2. Comparator offset and ladder mismatch cancelling at all three levels is not excluded, only unlikely.
  3. The rails (TF0 / TF1, CF0 / CF1) show the comparator follows the pad only at the extremes; the movement of the
     trip with D and R is the evidence the reference moves, and it is checked at three levels only ($40 $80 $C0).
  4. One sweep rate (2,000-clock step), one board, 990 ohm DAC only.
  5. Cross-coupling of P3's pad to P2's comparator in PD (P3 undriven) versus PC (P3 driven): identical results in
     both argue against it, but no row isolates it.
- VOID: no, with the scope limit of item 5 above.

### 1.5 Diagnostic (a lead; gates nothing)

Re-derived with dg_class (S:2711-2736): FOLLOWS needs inside and U = Dn = $80 x 16 exactly; READS-0 needs sum 0;
READS-1 needs sum 8192.
- TN (L142): sum 0 in 3 runs -> READS-0. D1L (L155): sum 0 -> READS-0. D1H (L156): inside, U = Dn = 128.00 ->
  FOLLOWS-OUT. D1F (L157): same -> FOLLOWS-OUT. Reproduces L173. TNP (L143) also zeros (read by no reading).
- Reading by S:2771-2786 in order: R4 no (TN not FOLLOWS), first R6 no (TN is READS-0), R5 no (D1L not FOLLOWS),
  second R6 no (D1L is READS-0), then cH and cF both FOLLOWS -> **R1**. Printed L174 matches.
- Context, from the rows: the same OUTNC (S:3948) writes OUT on every row; SN / SNP show OUTNC does set P1's OUT
  (P2 followed it through P1's pad). SN also shows a selector read works at DIR low on P2 (A = -1, x111), so DIR
  low does not gate selectors in general; the zero is specific to the own-OUT selector (x100) at DIR low, on both
  P1 (no wire) and P2 (wire to P0's DAC). D1F with float drive (pad not driven, DS:1147, P1 unwired) following K
  means the selector read OUT, not the pad.
- What this does not tell: whether the gating is DIR, a smart-pin reset state, or something about OUT at DIR low;
  Pin Logic mode, P1 and P2 only, N = 1. It is R1's "a lead, not a cause". The same shape as the from-Chip hint
  "x100 reads DIR AND OUT" (part4-group3:33), which stays a lead only (the header takes no side).
- VOID: not applicable (no verdict).

---

## 2. Arm SN, g1 adc_per_pin_spread

Raw lines: L43 (bracket row 0), L44-L53 (nulls, slopes), L54-L55 (shift rows), L56-L61 (drift), L62-L74 (control
and legs), L75-L78 (verdicts, sub-reading, lent nulls).

Nulls in 1/16 code (printed value restored), runs 1 / 2 / 3:

| Pin | 1x | 3.16x | 10x | 31.6x | 100x |
|---|---|---|---|---|---|
| P2 | 2017 / 2016 / 2017 | 2033 x3 | 2038 x3 | 2039 x3 | 2040 x3 |
| P0 | 2020 / 2021 / 2020 | 2044 / 2043 / 2043 | 2051 / 2050 / 2051 | 2053 x3 | 2054 / 2053 / 2054 |

- Spread (max - min): P2 23 / 24 / 23 sixteenths = 1.4375 / 1.50 / 1.4375 codes (printed 1.43 / 1.50 / 1.43);
  P0 34 / 32 / 34 = 2.125 / 2.00 / 2.125 (printed 2.12 / 2.00 / 2.12). All > 16, so not NULL-FIXED.
- Least-squares fit n = c + a / g with x = 1000 / g (1000, 316, 100, 32, 10), my own fit: P2 run 1: slope
  -0.0231, largest residual 0.39 sixteenth (units 1/16 code); P0 run 1: largest 0.44; P0 run 2: largest 0.54.
  Limit is 8 sixteenths. Every residual is far inside (the program prints residual 0.00 because its rmax is an
  integer in 1/16 code, S:1833, and every residual is under one sixteenth). -> NULL-FITS-RECIPROCAL-GAIN for both
  pins, every run. Reproduced (L75, L76).
- Legs, from raw: + leg: slope per code at 100x (P2 14026 / 13984 / 14024, P0 14602 / 14612 / 14566) larger than at
  1x (162 / 154 / 156, 162 / 174 / 156): held. Route legs: rise 159 less 96 at 1x, 10468 / 10458 / 10458 (P2) and
  10650 / 10650 / 10654 (P0), against (Z1 - Z0) / 20 = 3276: held. No null is missing (30 of 30 cells are
  codes), so the missing-null route leg is vacuous. Shift leg: pulled null at 1x / 100x P2 115.31 / 116.87, 115.37
  / 116.87, 115.31 / 116.87; plain less pulled 10.75 / 10.62, 10.62 / 10.62, 10.75 / 10.62 (my restoration of the
  1/16 values gives these exactly); P0 10.62 / 10.50, 10.62 / 10.43, 10.62 / 10.56. All >= 1 code, held. Brackets:
  row 0 whole at L43 (Z0 0 < G 11362 < 32768 < V 54616 < Z1 65536, end G 11370 and V 54620, P2 likewise, 3 runs,
  timeouts 0); rows 1-15 only through `brackets yes` (L44-L53), the drift lines and the control line (L62).
  - leg (ADC GND finds no null): only `held` printed (L65-L66); the raw GND scan is not printed, so not
  re-derivable.
- Sub-reading L77: P0 less P2 per gain recomputed: 1x 3 / 5 / 3 sixteenths = 0.18 / 0.31 / 0.18, 3.16x 11 / 10 /
  10 = 0.68 / 0.62 / 0.62, 10x 13 / 12 / 13 = 0.81 / 0.75 / 0.81, 31.6x 14 x3 = 0.87, 100x 14 / 13 / 14 =
  0.87 / 0.81 / 0.87: matches. Lent nulls (L78): 10x 2038 -> (2038 + 8) / 16 = 127; 100x 2040 -> 128: matches.
- Drift sub-reading (L56-L61) peaks at 586 ppm (row 1 run 2, P2 V end) and 508 ppm (row 7 run 2, P0 G); about
  0.15 code at the 1x slope of 160 per code against spreads of 1.4 to 2.1 codes. Sub-reading only.
- Alternative paths the controls do not exclude: (1) the movement is not shown to be the ADC's offset. The
  other pin's ADC load on the 124 ohm ladder is gain dependent (AR above: Rx 503 k at 1x, 159 k, 51 k, 16 k, 24 k);
  the code shift for such a load returned to GIO is about 127.5 x 123.75 / Rx: 0.03, 0.10, 0.31, 0.96, 0.66
  codes at the five gains from AR's printed Rx, a smaller and non-monotone shape against the observed monotone
  1.0, 1.3, 1.4, 1.4 (P2, relative to 1x); no leg varies it, and the Rx at 10x and above depends on the drive
  (AR). (2) The reciprocal-gain test is weak at this spread: a step between 1x and 3.16x then flat also keeps
  every residual under half a code, so NULL-FITS-RECIPROCAL-GAIN does not tell the 1/g shape from other
  monotone saturating shapes. (3) Ladder non-linearity between adjacent codes; offsets that depend on VIO or
  temperature (header).
- VOID: no.

---

## 3. Arms DR and DF, g1 dac_modes_resistance_and_full_scale

Raw lines: L80-L81 wire, L82 (bracket row 990R), L83-L87 (the five rows), L88-L89 (drift), L90-L92 (control,
legs), L93-L96 (Ro verdicts), L97-L100 (FS verdicts), L101 (sub-reading).

- Ro, recomputed (dn = (MID - DN) / DN, up = (UP - MID) / (1 - UP), x 1500): 990R run 1 198137 / 304268 ->
  976.78 and 195696 / 301899 -> 972.32 (printed 976.78 / 972.32); run 2 977.1 / 974.3; run 3 975.6 / 972.7.
  600R run 1 87419 / 220121 -> 595.71, 196589 / 495871 -> 594.67. 124R run 1 38519 / 462982 -> 124.79,
  38097 / 460402 -> 124.12. 75R run 1 14780 / 290651 -> 76.27, 33595 / 660974 -> 76.24 (printed 76.23). All
  within 0.01 ohm of print. Deviations from nominal 990 / 600 / 123.75 / 75: 990R -1.30 .. -1.78 %, 600R -0.58
  .. -0.89 %, 124R +0.30 .. +0.84 %, 75R +1.44 .. +1.73 %. All inside +/- 25 %, up and down in one class, every
  loaded difference (14,761 .. 195,696 ppm) over 5,000 -> AT-NOMINAL for all four, every run. Reproduced.
- FS: 990R 999155 / 999061 / 999108; 600R 609732 / 609721 / 609499; 124R 999953 / 999953 / 1000070; 75R 606451
  / 606449 / 606510. Bands 956,522 .. 1,047,619 (3.3 V modes) and 579,710 .. 634,921 (2.0 V modes): all inside
  -> IN-DS-BAND x4. Reproduced.
- Legs: DAC route FS > MID > ZERO by >= 5,000 each (e.g. 990R 999155 > 502405 > 2463): held. - leg |FL - MID|:
  largest 212 (990R run 1), 187 (124R run 2), 117 (600R run 1, 15 k run 1) ... all <= 500: held. + leg: 15 k row
  (985826 - 92523) / 92523 = 9.65 > 3, resolved: held. Raw 15 k up-pull values (L87) are 1.2 to 1.3 k ppm from
  the rail, so its up Ro of 14390 / 16115 / 16430 is low resolution; only the down Ro is used by the leg.
- Sub-reading (L101): 600R / 990R = 0.6099 (nominal 0.606), 124R 0.1278 (0.125), 75R 0.0781 (0.0758); the printed
  0.12 and 0.07 are truncated by `ln_cent`.
- Alternative paths: Ro rests on the 1.5 kohm drive taken at nominal and includes P2's ADC input in parallel
  (stated in the verdict text). The mode-to-mode ratios agree with nominal to +0.6 / +2.2 / +3.0 % independent
  of the load value. FS is a fraction of P2's own GIO .. VIO span with VIO unmeasured: a DAC peak that tracked
  VIO as a ratio would also be inside the band, so IN-DS-BAND says "peak over VIO within the band", not
  "3.3 V".
- VOID: no.

---

## 4. Arm DO, g1 dac_pin_own_adc

Raw lines: L103-L104 wire, L105 bracket, L106 main row, L107 DOP, L108 drift, L109-L111 control and legs, L112
verdict, L113 sub-reading.

- d0 = UP - DN on P0's own ADC: 697132 - 304046 = 393086; 697165 - 304014 = 393151; 697389 - 304113 = 393276.
  d2 on P2: 697775 - 304336 = 393439; 697874 - 304377 = 393497; 697712 - 304422 = 393290. Printed values
  (L112) match. |d0 - d2| = 353 / 346 / 14 against |d2| / 10 + 1000 = 40,344 / 40,350 / 40,329: SAMPLES-PIN.
  d2 >= 10,000 (no INCONCLUSIVE); |d0| is 393 k, far from the SAMPLES-INTERNAL-LEVEL bound of 1,000.
- Legs: + leg (DOP): d0 = 751213 - 252785 = 498428, d2 = 751208 - 253226 = 497982 (run 2 498358 / 497983, run 3
  498485 / 498135); |d0 - d2| 446 / 375 / 350 within 50,000: held. - leg FLH against FLL: P0 92 / 24 / 0, P2 70 /
  234 / 47 ppm, all <= 1000: held. Control: U0 501456 / 501549 / 501583 (P0) and 502065 / 502111 / 502263 (P2)
  inside 50,000 .. 950,000: held. OFF reading -262843 / -262879 / -262885 = (0 - 11368) / (54618 - 11368) =
  -0.2628: the P1 meter sees P0's ADC off as a constant-0 stream, so OUT high turned it on.
- Sub-reading f0(U0) - f2(U0) = -609 / -562 / -680: recomputed, matches (L113).
- Alternative paths: other DAC codes and modes, TT %01, the smart DAC modes (EF-071, EF-219) are not run.
  P0's ADC reads the pad; it cannot be told from the pad plus the DAC resistor drop at this load.
- VOID: no.

---

## 5. Arm AR, g1 adc_input_resistance

Raw lines: L115-L116 wire, L117 bracket, L118-L124 rows, L125-L127 drift, L128-L130 control and legs, L131-L135
verdicts.

- Class: dA - dB, run 1 / 2 / 3: 1x 143751 / 143469 / 143742; 3.16x 324193 / 324138 / 324193; 10x 533472 /
  533458 / 533404; 31.6x 673950 / 674104 / 673965; 100x 733175 / 733170 / 733317. All > 1,000 -> LOADS at every
  gain, every run. Reproduced.
- Rx, recomputed (Rd / Rx = 1 / dB - 1 / dA): 1x 1.59749 - 1.29917 = 0.29832 -> 150000 / 0.29832 = 502.8 k
  (printed 502792); 3.16x 158.7 k; 10x 51.19 k; 31.6x 16.39 k; 100x on the 15 k drive (dB at 150 k is 36483, under
  50,000) 15000 / (1 / 0.603172 - 1 / 0.969690) = 23.94 k (printed 23937). From the other drive's printed
  columns (my arithmetic, run 1): 1x 496.8 k, 3.16x 156.9 k, 10x 60.9 k, 31.6x 31.4 k, and at 100x the 150 k
  columns give 5.74 k. Agreement at 1x and 3.16x within 1.5 %, and a factor 1.2, 1.9, 4.2 apart at 10x, 31.6x,
  100x: Rx is drive dependent there, as the header's "not excluded" allows.
- Legs: control dA 769,5xx .. 770,0xx >= 50,000 on every row and run; drift |dA - dA2| at most 208 (AR-, run 3)
  <= 1,000: held. + leg AR+: 1.00938 -> 150000 / 1.00938 = 148.6 k (printed 148611 / 148492 / 148644): held.
  - leg AR-: dA - dB = -47 / -162 / 0: within +/- 1,000: held.
- Alternative paths: Rx at 10x and above is not one input resistance (above). A load that depends on the pad
  voltage is not excluded (the header names it).
- VOID: no.

---

## 6. Arm ST, g1 adc_step_response_and_overdrive

Raw lines: L177-L178 wire, L179 F and nulls, L180-L203 captures and OD rows, L204-L230 controls, legs,
verdicts.

- Capture controls: CAP0 edge 1541 in 3 of 3 runs (inside 1008 .. 3000, pre 1 ones 496, tail 0, B 4096): F =
  1541 (L179). CAP13 edge 1554 = F + 13; CAPJ edge 1542 = F + 1; CAPR edge 1541 = F + 0; stamps 1542 / 1555 /
  1543 / 1542 step the same (13, 1, 0). Every capture `xfi 1`, wr 1017 .. 1023 of 1,024 (>= 512). STG before 180
  / 181 / 180, end 836 / 836 / 835 (rise 656 >= 63); STV before 836 / 836 / 837, end 179 / 181 / 179: held.
  Borrowed control (SN controls, P2 legs and shift leg held; nulls 127 and 128): held (L78).
- Per row (pre ones of 496; wd of 256; we of 32; tail of 4096; windows 26 .. 230, 4 .. 28, tail 409 .. 3686):

| Row | pre | wd | we | tail | finder pre / hold wd / late wl, el | Result |
|---|---|---|---|---|---|---|
| 10x ODH (L188) | 1 (496) x3 | 124 / 125 / 126 | 15 / 16 / 16 | 2008 x3 | ODT (L191): 1; 256; 125 / 125 / 126, 16 | RETURN-WITHIN-W |
| 10x ODL (L189) | 0 (0) x3 | 125 / 126 / 125 | 15 / 16 / 16 | 2013 / 2010 / 2011 | ODTL (L192): 0; 0; 126 / 125 / 126, 16 | RETURN-WITHIN-W |
| 100x ODH (L196) | 1 x3 | 153 / 154 / 152 | 20 / 20 / 18 | 2451 / 2455 / 2451 | ODT (L199): 1; 256; 153 / 152 / 152, 19 | RETURN-WITHIN-W |
| 100x ODL (L197) | 0 x3 | 155 / 155 / 156 | 19 / 19 / 20 | 2478 / 2471 / 2477 | ODTL (L200): 0; 0; 154 / 156 / 155, 18 / 19 / 19 | RETURN-WITHIN-W |

  Visibility: ODX (10x and 100x) pre not constant (ones 242 .. 244, 298 .. 300), wd 0 (<= 13); ODXU wd 256
  (>= 243): held. - leg ODN: pre not constant, tail 2008 .. 2011 (10x), 2458 .. 2462 (100x): held. Finder late
  (ODT, ODTL): wl 125 .. 126 (10x), 152 .. 156 (100x), el 15 .. 20: inside. Reproduces L216, L217, L228, L229 incl.
  S 308 / 343 / 436 .. 438 / 344 .. 345 and the `fin` triples.
- The settled level: ODN (null held) wd 126 / 127 / 125 (10x), 154 / 153 / 154 (100x), against ODH 124 .. 126
  and 152 .. 154, ODL 125 .. 126 and 155 .. 156: the returned density is the null's density, within about 2.
- Alternative paths the controls do not exclude (as header): the window is placed from CAP0's DRVL edge, the OD
  rows act by WRPIN of P0's DAC; S (first departure from the rail) is 308 .. 343 clocks at 10x and 344 .. 438 at
  100x against ODS at 100x S = 127, so the large step includes pad settling and the DAC's travel to the window;
  the verdict bounds the whole chain by W + 28 = 540 clocks, and a lag under W is not told apart. ODS at 10x has
  no S (pre not constant). A recovery of the ADC itself faster than the pad's settling is not separated from the
  pad.
- VOID: no.

---

## 7. Comparison with EF-252 .. EF-257 (after my own derivation)

| Arm | This run | Run 1 (EF) | Same class | Spread between the two runs |
|---|---|---|---|---|
| DO (EF-252) | SAMPLES-PIN; d0 393086 .. 393276, d2 393290 .. 393497; \|d0 - d2\| 14 .. 353 | d0 393635 .. 393700, d2 393938 .. 394224; \|d0 - d2\| 267 .. 524 | yes | d0 lower by 360 .. 610 ppm, d2 by 440 .. 930 ppm: about 0.1 .. 0.2 % of the change |
| DR (EF-253) | AT-NOMINAL x4; -1.78 .. +1.73 % | -1.5 .. +2.0 % | yes | ends differ by 0.3 % of nominal; sign pattern (990R low, 75R high) the same |
| DF (EF-254) | IN-DS-BAND x4; 600R 609499 .. 609732 | 2.0 V modes 606249 .. 608952 | yes | 600R 550 .. 780 ppm above run 1's range; 990R, 124R overlap |
| SN (EF-255) | NULL-FITS-RECIPROCAL-GAIN both; P2 spread 1.44 .. 1.50, P0 2.00 .. 2.12 | P2 1.44 .. 1.50, P0 1.88 .. 2.00 | yes | P2 identical; P0 0.12 code larger |
| AR (EF-256) | LOADS x5; dA - dB 1x 143469 .. 143751, 10x 533404 .. 533472, 100x 733170 .. 733317; known load 148.5 .. 148.6 k | 1x 143415 .. 143679, 10x 533132 .. 533297, 100x 733228 .. 733850; 148.5 .. 148.7 k | yes | at most about 250 ppm of the span (10x) |
| ST (EF-257) | RETURN-WITHIN-W x4; wd 124 .. 126 (10x), 152 .. 156 (100x); we 15 .. 16, 18 .. 20 | wd 125 .. 126, 152 .. 155; we 15 .. 16, 18 .. 20 | yes | wd one sample outside the earlier range at two cells; S 1 to 2 samples lower |
| PS, PD, PC | verdicts read (below) | NO VERDICT (finder legs failed) | not comparable | the run-1 sub-readings in `BV-15-second-read.md` (PS 163 / 88, PD and PC U = Dn = level, PL 121) are the same values as these rows |

---

## 8. Summary table

| Arm | My verdict | VOID | Same as run 1 |
|---|---|---|---|
| Suite wire gate | PASSED (13 of 13 FOUND) | no | yes |
| SN P2 | NULL-FITS-RECIPROCAL-GAIN | no | yes |
| SN P0 | NULL-FITS-RECIPROCAL-GAIN | no | yes |
| DR 990R / 600R / 124R / 75R | AT-NOMINAL (each) | no | yes |
| DF 990R / 600R / 124R / 75R | IN-DS-BAND (each) | no | yes |
| DO | SAMPLES-PIN | no | yes |
| AR 1x / 3.16x / 10x / 31.6x / 100x | LOADS (each) | no | yes |
| TH finder + leg SNP, - leg SN | held, held | no | n/a (run 1: both FAILED) |
| TH PS | HYSTERESIS (H 75 codes; 163 / 88) | no | n/a (run 1 NO VERDICT) |
| TH PD | OFFSET-CONSTANT (U - level 0 at $40, $80, $C0), ladder-relative, see 1.4 | no, scope-limited | n/a (run 1 NO VERDICT) |
| TH PC | OFFSET-CONSTANT (same), see 1.4 | no, scope-limited | n/a (run 1 NO VERDICT) |
| TH diagnostic | R1 (lead only; TN, D1L READS-0; D1H, D1F FOLLOWS-OUT) | n/a | n/a (new rows) |
| ST 10x ODH / ODL | RETURN-WITHIN-W (each) | no | yes |
| ST 100x ODH / ODL | RETURN-WITHIN-W (each) | no | yes |

**VOID list:** none.

**Points I could not reproduce:** none. Display-only differences: the SN residual `0.00` is a truncation (each
residual is under 1/16 code); `ln_q` and `ln_cent` truncate (listed above).

## 9. NOT CHECKED

- A recompile and the binary's hash (the log carries a file name only).
- The SN ADC-GND scans (- leg: `held` printed, no raw), and Z0 / Z1 of rows 1-15 of SN and of every row after the
  first in DR, DO, AR (only the first row of each is printed whole; the rest rests on `brackets yes`, the control
  lines and the drift sub-readings).
- That the log came from the intended build and board (operator statement).
- Which ladder the Pin > D comparator uses as its reference: no source I read states it (item 1.4.1).
- Volts and ohms in absolute terms (not measured).
- A short from P0 or P2 to P1 or P3.
- The run-1 log itself (its comparison rests on EF-252 .. EF-257 and the first second-read file).
