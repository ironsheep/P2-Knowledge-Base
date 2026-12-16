# BV-10 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160347.log` (L = log line), program `tests/test-bv-10-counters.spin2`
(S = program line). Bare board, P12 under test, P13 and P15 stimuli, P32 and P33 repositories, nothing attached,
Rev C, N = 1. Written without opening any first-analysis file (`BV-10.md` did not exist when I started).
The log prints the swept values in full, so each class was recomputed by hand against the program's own scan code
(`bin_scan` S:735, `arm_l` S:1137, `arm_c` S:1284, `t_part` S:1549, `arm_k` S:1711, `arm_r` S:1772).

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line L120 | `--- end of report: 99 lines above ---`, whole |
| Report lines from the `=== BV-10` title (L21) to L119 | 99, all `Cog0`. N matches |
| End marker | `=== END ===` L121 |
| `WORDS` L38 | `%01110 $1000_001C`, `%01111 $1000_001E`, `%10000 $1000_0020`, `%10010 $1000_0024`, `%00001 $0000_0002`: each low byte is SSSSS << 1 ($1C = %01110, $1E = %01111, $20 = %10000, $24 = %10010, $02 = %00001) with TT %00, and `$1000_0000` is %AAAA = %0001 (A = P13, relative +1 from P12); read by hand, equal; the line also prints `equal to the hand-decoded words: yes` |
| Run-to-run agreement | every sweep row and its twin print one value; no `*` mark appears anywhere |

LOG TAIL LOST does not apply.

## 1. CAP (shared capture control, gates L and C)

P13 driven high at frame 0, TESTP at f: 0 for f = 2, 4, 5, 6, 7, 8 and 1 from f = 9 (L40): monotone, one knee, rows 8 and
9 are adjacent frames (4 + k, k = 4, 5), so exact (`gPadExact`). Counted rise: one count (L41). Stamps: target
release 4, 3 paths, one length per path (L42). Held. The pad knee f 9 (DRVC at frame 0, TESTP at f) means the pad's
voltage change is seen 8 to 9 clocks after the instruction that drives it: **this delay is the pad's own, and is
the quantity the C1 / C2 sweeps ignore** (section 4).

## 2. Arm L (g2-4, level counter first clock)

D(f) for f = 2, 4, 5, 6, ... 19 = 1 1 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 (L46). Code (S:1184-1222): s0 = D(4) - D(2) = 0;
first index with a step of 1 is i = 3 (D(6) - D(5) = 1), kI = 3, f 6; kI is not 2; s0 = 0 -> class 2 (AFTER-HOLD,
exact). D(19) less 19 = 15 - 19 = -4 (printed). + leg: f 904 reads 900 > 15 (held). - leg: A low reads 0 at f 2, 4 and 904
(held). Z in reset with A high reads 1 (RESET-Z-AS-SD). **Reproduced** (L52, L53). Note the reading hold: D = 1 for f =
2, 4, 5 includes the reset value 1; the count above it begins at f 6, so the printed "first counted f 6" is in
the f frame (clocks from DIRH's start to the RDPIN's start), as the program defines it (S:698). VOID: no.

## 3. Arm C1 (edge counter %01110): COUNTED-THROUGHOUT

r:count -5, -4, -2, 2, 4 .. 15 all 1; release twins the same; + leg (rise at r 200) = 1, - leg (no rise) = 0.
bin_scan: SW_ONE (the first index 0 is 1). **Reproduced** (L66). A rise driven 5 clocks before DIRH is counted.
Held in the r frame (r is the clock at which DRVC is issued, section 4).

## 4. Arm C2 (level counter %01111): the printed LEVEL-KNEE is not reproduced as a knee

r:count (L57): -5:403, -4:402, -2:400, 2:396, 4:394, 5:393, ..., 15:383; release twins (L58) are +1 at every r. I fitted
count = 398 - r: -5 -> 403, -4 -> 402, -2 -> 400, 2 -> 396, 4 -> 394, 15 -> 383, and r 200 -> 198 (the printed + leg
`C2 r 200 198`): **all 16 swept rows and the r 200 leg fit one line of slope -1**, no flat segment.

How the program reaches "first r that costs a counted clock -4 (exact)" (S:1401-1416): `n0` = the count at the first
swept r (-5); `m` = the first row that differs (r -4, count 402); `r1 = r_of(m) - (n0 - n_m)` = -4 - (403 - 402) = -5;
`bOk` needs `r1 >= r_of(m-1)` = -5 and `r1 < r_of(m)`; the later rows must equal n0 - (r - r1). The condition `r1 >=
r_of(m-1)` is true by construction whenever the first step is one count per clock, so it cannot fail here. The
verdict assumes the count at r = -5 is the full count (flat) without a flat row to show it. One row cannot show a
flat. A knee anywhere at or before r = -5 gives these same 16 values.

And the reference frame points to a knee below -5: CAP shows the pad's change is seen 8 to 9 clocks after the DRVC
that drives it. The r of C1 / C2 is the clock DRVC issues relative to DIRH; the rise reaches P12's input about 8 clocks
later. A rise that arrives at P12 at DIRH or before would be at r about -8 or earlier, outside the sweep. So the
whole swept range lies on the sloped part and the full-count knee was not straddled. **Printed "-4 (exact)" not
reproduced. My reading: no knee straddled; the count falls one per clock over every swept r (-5 .. 15), the knee
lies at or before r = -5 in the DRVC frame.** This is VOID for the knee value and for the sub-reading
(`not read (a knee not exact)` is already not read, consistent). The slope direction (+ leg) and the zero (- leg) hold.

## 5. Arm C3 (flag and Z against the pad)

FLAG f:IN (L59): 0 for f 2..9, 1 from f 10: knee f 10; pad knee f 9; difference +1 -> FLAG-AFTER-PAD. **Reproduced.**
FLAG rows and CAP rows use the same engine paths (PT_E0 / PT_E1, S:1106, S:1324) and the same TESTP instruction, so the two
knees are in one instruction frame: no reference-frame concern for the flag.
Z f:count (L60): 0 for f 2..10, 1 from f 11: knee f 11; pad knee 9; +2 -> Z-AFTER-PAD. **Reproduced** as arithmetic.
**Reference frame (yes for Z):** the Z row reads with RDPIN (paths PT_Z0 / PT_Z1, S:1330) and the pad with TESTP. The two
instructions sample the pin at different points of their own execution; no row measures that difference
(the stamp check holds one length per path, not across paths). "Z after pad by 2" therefore contains an
uncalibrated instruction offset, and "Z lags the flag by 1" (knee 11 vs 10) is the only intra-pin figure in the arm that
is not instruction-confounded in the same way (flag by TESTP, Z by RDPIN: also two instructions). Verdict class as
printed; the number 2 should not be read as the counter's own latency.

## 6. Arm T (timeout timer, X 0)

i1 = 1 (IN high at frame 1350), twins and the frame-1351 release twin the same (L79-L85). X 0 after AKPIN or RDPIN reads 1 at
every g (2, 4 .. 11) (L79, L80): the scan is SW_ONE; D2: X 900 with the same acknowledge reads 0 at g 4 .. 11 (L81, L82).
+ leg: X 900 i1 high, i2 low at g 4..11 held; - leg: X 900 with A high, i1 = 0 held. **Reproduced** (L92, L93): TIMES-OUT,
HIGH-AT-EVERY-POLL. Note "TIMES-OUT" is the program's class name for "i1 read high"; for X 0 the pin is high and stays
high after the acknowledge. The sub-reading `X 0 with A high: i1 1` shows A does not suppress the X 0 flag.
Sub-reading X 32: knee 1 at f 38, knee 2 at f 71, P = 33 (not X = 32): printed PERIOD-OTHER (L94). **Reference frame
(yes, sub-reading only):** knee 1 and knee 2 are scanned by two different row families (paths PT_DT1 and PT_TK2,
`K1_F0` and `K2_F0` + AKPIN frame, S:1652-1657), and the difference mixes their frames; and knee 2 sits 19 clocks after the
acknowledge, not 32, so the second knee is not "acknowledge + X". The arm does not say what P = 33 means; 33 against 32
is a one-clock discrepancy the arm cannot attribute. Not a verdict.

## 7. Arm K (g5-4), per construction

z1 is -2 (3 A rises less 5 B rises, Y[0] = 1) in every row of every column (L96-L100); K_UP = 3 - 5 = -2, K_PLAIN = 3.
POS z1 -2 (+ leg) and NEG z1 3 (- leg) held; every construction's z1 = -2 (control); faults 0. z2: DIRL -2, WRPIN #0 -2
-> KEPT; "long repository then mode" 3 -> CLEARED. Three columns (row, twin, release twin) identical per row. **Reproduced**
(L105-L107). Sequence read from the engine (S:2069-2095): the first two constructions never reach the step
(z2 0). In the OTHER-MODE construction the pin is put in repository mode, run for KOTH clocks, then reset, then the
counter mode is written again with X 0 and no WYPIN: Y is zero afterwards (z2 3). Verdict: DIRL KEPT, WRPIN-0 KEPT,
OTHER-MODE CLEARED. VOID: no. Alternative: "cleared" here means the count after the sequence is that of Y = 0; it does not
say whether the repository mode's run or its WRPIN cleared Y (the program says it does not).

## 8. Arm R (g4-14)

RDPIN with D = P32 addpins 1: D $1234_0032 (V32, the first pin), C 0, INs before %11 and after %00 (L109). AKPIN span: after 0
(+ leg held, twin and release equal). RDPIN #32: after %10 (P33 still high), D = V32 (- leg held). None row: INs after 3
(L113, no instruction leaves both high lowered). Control: both INs high before in every row; (the program reads
both longs back, "held"). **Reproduced** (L118): SPAN-ACKED, D FIRST-PIN, C 0. Sub-reading RQPIN span: INs after 3 (does not
acknowledge), D = V32. VOID: no.

## 9. Summary

| Arm | My verdict | Printed reproduced | VOID | Reference-frame concern |
|---|---|---|---|---|
| CAP | held, pad knee f 9 exact | yes | no | no |
| L g2-4 | COUNTS-AFTER-HOLD, first f 6, D(19) less 19 = -4 | yes | no | no (f is the program's own frame) |
| C1 g2-24 | COUNTED-THROUGHOUT | yes | no | yes, minor (r is DRVC issue, pad needs about 8 clocks to arrive) |
| C2 g2-24 | no knee straddled (count = 398 - r over the whole sweep) | **no** (printed "LEVEL-KNEE -4 exact") | **yes** (knee value) | **yes** (r in DRVC frame; the pad delay is not applied; count at r -5 assumed flat) |
| C3 FLAG | FLAG-AFTER-PAD (+1) | yes | no | no (same TESTP path as the pad row) |
| C3 Z | Z-AFTER-PAD (+2) | yes (arithmetic) | no | yes (RDPIN against TESTP, instruction offset not measured) |
| T-AK (X 0) | TIMES-OUT; HIGH-AT-EVERY-POLL | yes | no | no |
| T-RD (X 0) | TIMES-OUT; HIGH-AT-EVERY-POLL | yes | no | no |
| T X 32 period (sub) | P = 33, mixed frames, no claim | n/a | no | yes (sub-reading) |
| K DIRL | KEPT | yes | no | no |
| K WRPIN-0 | KEPT | yes | no | no |
| K OTHER-MODE | CLEARED | yes | no | no |
| R | SPAN-ACKED, D FIRST-PIN, C 0 | yes | no | no |

VOID list: C2 knee value (and the C2-less-C1 sub-reading, already "not read"). Cause: the knee is asserted from one
row (r = -5) that is assumed flat; the data fit a single sloped line across the sweep; the pad delay (CAP) is not
applied to r.

Points I could not reproduce: the C2 "LEVEL-KNEE -4 (exact)" (section 4). Everything else recomputes.

## NOT CHECKED

- The binary hash and the build.
- The control `both longs read back` in arm R and the pad-fault counts in arm K (reported as `held` / `faults 0` only; I
  did not see the raw RF_C / RF_RST values for arm R).
- Whether the pad delay of 8 to 9 clocks seen by TESTP is the delay to P12's input path (CAP reads P13's own pad; P12's
  input is P13's pad through A, with its own routing).
