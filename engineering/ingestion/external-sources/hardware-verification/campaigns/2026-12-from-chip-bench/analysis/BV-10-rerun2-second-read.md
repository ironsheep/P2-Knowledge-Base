# BV-10 re-run 2 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-181217.log` (L = log file line), program `tests/test-bv-10-counters.spin2` at HEAD
f47e9e69 (S = program line; `tests/` clean, file's last commit 17:50, run 18:12). P12 under test, P13 / P15 stimuli, P8 / P9
repositories (arm R now P8, P9), nothing attached, N = 1 board, Rev C.
Second reader: every verdict re-derived from the raw log lines with the program's own gates (CAP S:1116-1158, L S:1163-1279,
C S:1284-1515 and `c3_class` S:1532-1574, T S:1579-1765, K S:1770-1826, R S:1831-1905, `bin_scan` S:760-805, `r_of` S:730-743,
header S:15-300).

**Order kept.** Written without opening any `CF/analysis/BV-*-rerun2.md` (none existed when I listed the folder) or the older
`BV-10*.md` analysis files. Script: `/tmp/claude-1000/s/525132025012/scratchpad/r2f/bv10.py`; integrity in `integrity.py`.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line (L123) | `--- end of report: 102 lines above ---`, whole |
| Report lines from the `=== BV-10` title (L21) to the line before L123 | L21..L122 = 102, all `Cog0`, no foreign line |
| N against count | 102 = 102, matches |
| `[CUT]` | 0; longest line 327 characters (the C2 r:count twins line, L59-60) against LINE_MAX 400 |
| End marker / timestamps | `=== END ===` L124; monotone; no non-ASCII |
| `*` / `~` marks (a run or a twin differs) | none in any sweep or leg (the only `*` in the file is "Hi! from FLASH") |
| Binary named | `build/test-bv-10-counters.bin` (L12, L18) |
| Words | L39 "equal to the hand-decoded words: yes" |

LOG TAIL LOST does not apply. VOID: no.

---

## 1. CAP (shared capture control; gates L and C)

L41-45: P13 reads 0 at f 2..8 and 1 at f 9..19; monotone, no `~`; the knee f 9 with the f before it 8 (exact). Counted rise
reads 1. Stamps: release less target 4, paths 3, one length per path: yes. **CAP held** (L44). Reproduced.

---

## 2. Arm L, g2-4 (level counter, first clock)

Raw L47-55. D(f): f 2 4 5 6 7 ... 19 = 1 1 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15. In-run: f 408 404, its twin 404, f 409 405.

- Steps between consecutive reads: 0, 0, 1, 1, ... 1 (15 ones). s0 (f 2 to f 4) = 0. Flat, then one per clock: yes; first step of 1 lands on
  f 6, the flat row before it is f 5, one clock earlier -> exact. D(19) less 19 = 15 - 19 = -4. D(f) = f - 4 for every f >= 5.
- + leg: f 904 reads 900 > D(19) = 15: held. - leg (A low): f 2, 4, 904 read 0: held. Control: CAP, stamps (paths 2), P13 as set, P12 IN low in reset: held.
- **COUNTS-AFTER-HOLD, exact, first counted f 6; D(19) less 19: -4** (L54). Reproduced (S:1219-1262: s0 = 0, kI = 3, class 2).
- Sub-reading Z in reset with A high = 1 (L49, L55): the hold value D = 1 is that reset value. The count therefore reads 1 from f 2
  to f 5 and first reads 2 at f 6, so the reading is "the first extra count appears at f 6", not "the count starts from 0".
- The in-run rows f 408 / 409 are on the control (P13 high before and after: S:1214) and feed C2's sub-reading.

Alternative routes: stale value excluded (A low reads 0 at the same f, A high reads 1 at the same f; the sweep moves with f);
a race excluded by the twin (j = 1) equal on every row and by the stamps. Not excluded (header): counting that starts after f 19
and is seen by f 904 would read NO-COUNT-IN-SWEEP, not this class; it did not occur.

Verdict: **COUNTS-AFTER-HOLD, exact, f 6**, reproduced. VOID: no.

---

## 3. Arm C, g2-24 (counter start and report timing)

### C1 (%01110, rise at r from DIRH)
Raw L57-58. The 41 rows r = -30..-4, -2, 2, 4..15 are all present, in order. Counts: 0 for r -30..-7 (24 rows), then 1 for r -6..15.
Release-twin line identical to the row line; no `~`. + leg (r 200) 1, - leg (no rise) 0: held. Control (stamps paths 8, CAP, pads) held.
`bin_scan`: 0..0 then 1..1, kI = 24 >= 2 (two flat rows), r before it -7 and the first counted -6 one clock apart: **KNEE: first counted r -6, the r before it
not counted -7, uncounted rows before it 24 (exact)** (L68). Reproduced.

### C2 (%01111, the same rises)
Raw L59-60. Plateau n0 = 404 for r -30..-6 (25 rows), then 403 at -5, 402 at -4, 400 at -2, 396 at 2, 394 at 4, 393, ... 383 at 15.
Every row after the plateau equals 398 - r exactly (my script: all 16 rows). Release twin = row + 1 on all 41 rows, no `~`.
m = 25 (first row differing from row 0), r_m = -5, r1 = r_m - (n0 - count(m)) = -5 - 1 = -6, condition `r1 >= r_of(m-1)` (-6) and `r1 < r_of(m)` (-5) holds,
slope test holds on every later row. LEVEL-KNEE = r1 + 1 = **-5**, exact (-5 and -6 are one clock apart). + leg (r 200) reads 198 < 404 and - leg 0: held.
**LEVEL-KNEE: first r that costs a counted clock -5 (exact)** (L71). Reproduced. This also shows the arm's earlier defect fixed:
the plateau is measured on 25 rows (not assumed) and the knee sits well inside the sweep.

- Sub-reading plateau against L's D(408): 404 = 404, **PLATEAU-AS-L** (L73). Reproduced.
- Sub-reading "C2 LEVEL-KNEE less C1 KNEE": -5 - (-6) = 1, printed **LATER-THAN-EDGE (1)** (L72). Reproduced as arithmetic
  and as the header defines it; but **as a statement about the chip it is a bookkeeping offset**: C2's "knee" is the first r that costs a clock (-5) while C1's is the
  first counted r (-6). On the same rows, C2's last r that costs nothing is -6, the same r as C1's first counted row. Both counters
  therefore pivot on one arrival clock; read that way the level and edge starts agree. It gates nothing, but a reader quoting "level counter starts one clock later than the edge counter"
  would be quoting the definition, not a measurement.

### C3 (FLAG, Z, against CAP's pad knee 9)
Raw L61-62. FLAG (TESTP of P12): 0 at f 2..9, 1 from f 10; the row before the knee is f 9 (exact). Z: 0 at f 2..10, 1 from f 11, row before 10 (exact). CAP knee 9 exact.
FLAG knee 10 - 9 = 1 -> FLAG-AFTER-PAD; Z knee 11 - 9 = 2 -> Z-AFTER-PAD. Legs (L63): FLAG f 204 1 / no rise 0; Z f 204 1 / no rise 0; held (L74-79).
`c3_class` (S:1558-1570): gPadExact and kI >= 2, dVal > 0 -> AFTER. **Both reproduced** (L77, L80).
Alternative route: the instructions compared (TESTP of P12 / RQPIN of P12 against TESTP of P13) sample at different instants inside their two clocks, so the
differences 1 and 2 are for these instructions at this frame (header says so); they are not flag latencies on their own.

Verdicts: C1 **KNEE r -6 (exact)**; C2 **LEVEL-KNEE r -5 (exact)**; C3 FLAG **FLAG-AFTER-PAD (1)**; C3 Z **Z-AFTER-PAD (2)**. Reproduced. VOID: no.

---

## 4. Arm T, g2-14 (%10010 timeout, X 0)

Raw L82-92. i1 (frame 1350) and i2 at g 2 4 5 .. 11:
- X 0 AKPIN and X 0 RDPIN: i1 1; i2 1 at every g (2..11).
- X 900 (D2 and + leg): i1 1; i2 1 at g 2, then 0 at g 4..11 (both acknowledges).
- X 5 (D2): i1 1; i2 1 at g 2, 0 at g 4, 5, 6, then 1 at g 7..11 (both acknowledges).
- i1 release twins (frame 1351): AKPIN 1, RDPIN 1. - leg (X 900, A high): i1 0. X 0 with A high: i1 1, i2 (g 4) 1.

Legs / control (S:1731-1742): + leg X 900 AKPIN i1 1 on every g and i2 0 at g 4..11: held. - leg i1 0: held. Control words, stamps (paths 6), pads, IN low in reset: held.
`t_part`: i1 = 1 -> TIMES-OUT; the i2 scan over g 4..11 is all 1 (SW_ONE) and D2 (X 900 with the same acknowledge reads 0 at g 4..11, every row good) holds ->
**HIGH-AT-EVERY-POLL** for AKPIN and for RDPIN (L95-96). Reproduced (printed i2 at g 2 = 1, z1 1348).

Sub-reading X 32 (L89-90, L97): knee 1 f 38 (0 for f 28..37), knee 2 f 71 (0 for f 62..70), P = 71 - 38 = 33, knee 2 less the AKPIN frame (52) = 19:
printed **PERIOD-OTHER (P 33)**. Reproduced. It does not say the period is X + 1: both knees carry the same read latency, and the sub-reading gates nothing.

Alternative routes: with X 0 and A high the pin also reads i1 1, so "TIMES-OUT" at X 0 does not depend on A; that is consistent with the
arm's question ("IN always high at X 0") and is printed, not hidden. The X 5 rows show the instrument can see a re-timeout after an
acknowledge (low at g 4..6, high from g 7), so "high at every poll" at X 0 is not a blind read.

Verdicts: T-AK and T-RD **TIMES-OUT; HIGH-AT-EVERY-POLL**, reproduced. VOID: no.

---

## 5. Arm K, g5-4 (does WYPIN's Y[0] survive)

Raw L99-103 (three columns per line = row, twin, release twin; all identical, `faults 0`):

| Construction | z1 | z2 |
|---|---|---|
| POS (Y 1) | -2 | 0 (unused) |
| NEG (Y 0) | 3 | 0 (unused) |
| DIRL, DIRH | -2 | -2 |
| WRPIN #0, mode, WXPIN #0 | -2 | -2 |
| long repository, then mode, WXPIN #0 | -2 | **3** |

+ leg: POS reads 3 - 5 = -2: held. - leg: NEG reads 3: held. Control: every construction's z1 = -2 (the Y 1 count), no pad fault, P13 / P15 low before and after, IN low in reset: held.
Verdicts (S:1811-1826): DIRL z2 = -2 = K_UP -> **KEPT**; WRPIN-0 z2 = -2 -> **KEPT**; OTHER-MODE z2 = 3 = K_PLAIN -> **CLEARED** (D2: z1 was the Y 1 count and every pad read back).
Reproduced (L108-110).

Alternative route: "KEPT" is not a carried-over count: a count that had survived DIRL would have read -4, but z2 = -2 equals a fresh Y 1 count; the same arm's CLEARED row reads +3, so z2 can show a cleared Y.

---

## 6. Arm R, g4-14 (RDPIN over a span of two repositories, now P8 / P9)

Raw L112-116 (row, twin, release twin identical in every line):

| Instruction | D | C | INs before | INs after |
|---|---|---|---|---|
| RDPIN span | $1234_0032 | 0 | 3 | **0** |
| RDPIN #8 (- leg) | $1234_0032 | 0 | 3 | 2 (P9 high) |
| AKPIN span (+ leg) | 0 | 1 | 3 | 0 |
| RQPIN span (sub-reading) | $1234_0032 | 0 | 3 | 3 |
| none | 0 | 1 | 3 | 3 |

+ leg: AKPIN span after = 0, twin and release the same: held. - leg: RDPIN #8 after = %10, D = V32 ($1234_0032): held. Control: both INs high before every row (3), both longs read back (gated; verdict
printed), no instruction leaves both high (none = 3), twin and release same: held. **SPAN-ACKED; D FIRST-PIN; C 0** (L121). Reproduced.
The C flag 0 agrees with D's bit 31 being 0 (V32); the AKPIN / none rows' D 0 and C 1 are the engine's unwritten defaults, printed only.

The pins moved from P32 / P33 to P8 / P9 (RSPAN = 8 | 1 << 6 = 72): the + and - legs read the same as the unchanged arm, so the move did not change what the rows can show.
Alternative route: D FIRST-PIN means the data come from P8 while the acknowledge reaches P9 too; the verdict says exactly that, no more.

Verdict: **SPAN-ACKED; D FIRST-PIN; C 0**, reproduced. VOID: no.

---

## 7. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| CAP | held (knee f 9 exact) | yes | no |
| L g2-4 | COUNTS-AFTER-HOLD, exact, first counted f 6, D(19) - 19 = -4 | yes | no |
| C1 g2-24 | KNEE: first counted r -6, uncounted rows before it 24, exact | yes | no |
| C2 g2-24 | LEVEL-KNEE r -5, exact (plateau 404 on 25 rows) | yes | no |
| C2 sub-reading vs C1 | LATER-THAN-EDGE (1): arithmetic reproduces; a definition offset (see section 3) | yes (as defined) | no |
| C2 sub-reading vs L | PLATEAU-AS-L (404 = 404) | yes | no |
| C3 FLAG | FLAG-AFTER-PAD (1) | yes | no |
| C3 Z | Z-AFTER-PAD (2) | yes | no |
| T-AK | TIMES-OUT; HIGH-AT-EVERY-POLL | yes | no |
| T-RD | TIMES-OUT; HIGH-AT-EVERY-POLL | yes | no |
| T sub-reading X 32 | PERIOD-OTHER (P 33) | yes | no |
| K DIRL | KEPT | yes | no |
| K WRPIN-0 | KEPT | yes | no |
| K OTHER-MODE | CLEARED | yes | no |
| R | SPAN-ACKED; D FIRST-PIN; C 0 | yes | no |

**VOID list:** none.

**Points where I could not reproduce a printed value:** none numerically. One reading, not a number: the printed class
LATER-THAN-EDGE (1) reproduces as arithmetic but compares two different quantities (first-costing r against first-counted r); on the printed rows the
physical pivot is the same arrival clock (r -6) in both counters.

## 8. NOT CHECKED

- The per-row stamp, pad-before / after and IN-low-in-reset values behind the printed `held` (not in the log; `stamps_ok` and `pads_ok` skip a row that
  is not good, but every row printed here carries no `*` and `bin_scan` / `same()` require every row and twin good).
- C2's and C1's rows at r -3 .. 1 (not built; the header names the gap, and the knees sit clear of it at -6 / -5).
- That the log came from the intended build and board (names the bin and port only); no hash.
- The cause of the PERIOD-OTHER 33 in the X 32 sub-reading, and what a live Z does in %01111 beyond the counts printed.
