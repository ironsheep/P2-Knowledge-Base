# BV-10 counters, re-run 2: first-reader analysis (2026-12-15)

First reader of the re-run. Every verdict is re-derived from the raw values in the log against the program's pre-registered contract (L23-L38 and the verdict code). I read the whole log, VERDICT lines included, so the independence is in the arithmetic, not the reading order. Hints from Chip's notes are not read and are cited nowhere as agreement. Nothing was filed, staged, committed or edited besides this file.

Log (cited `L<n>`, the file's own line numbers): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-181217.log`.
Program (cited `S<n>`): `.../campaigns/2026-12-from-chip-bench/tests/test-bv-10-counters.spin2` (2,313 lines).

## 0. What ran, and log integrity

| Item | Value |
|---|---|
| Program version | last commit touching `tests/test-bv-10-counters.spin2` = `f47e9e69` (2026-12-15 17:50:28); `git status` on `tests/` clean, so HEAD is the source. Source mtime 17:38:42, binary `bench/build/test-bv-10-counters.bin` 28,443 bytes, mtime 18:09:58 (run-summary.md:333 "28443 bytes"), run at 18:12:17 (L1). Equals the independent reviewer's build (28,443). The log carries a file name only; I did not rebuild. |
| Board | P2-EC, Rev C, N = 1, PropPlug `P6yh4spg` (L10), `pnut-term-ts` v1.1.4, `pnut-ts` 1.55.13. From the dispatch, not the log. |
| Pins | P12 (under test), P13 and P15 (stimuli), P8 and P9 (repositories); nothing attached (L22). |
| Report range | title L21, closing L123 `--- end of report: 102 lines above ---`; 123 - 21 = 102 = 102 (`bv10_rerun2.py`). **Not LOG TAIL LOST.** One `end of report` line. |
| END | L124 `=== END ===`, 96 ms after the closing line (L123 .788, L124 .884), as `waitms(100)` gives. |
| Cut and marks | `[CUT]` 0; no `*` or `~` mark anywhere in the report range (every row's runs, twin and release twin agree); no NO VERDICT, INCONCLUSIVE or NO-PLATEAU result; every report line is a `Cog0` line; timestamps never decrease. |
| Words | L39: the composed WRPIN words equal the hand-decoded words: yes. |
| Run time | the report spans 18:12:18.483 to 18:12:18.788 (0.3 s) against the 30 s hang limit. |

## 1. Summary

| Arm | Verdict (re-derived from raw) | Printed verdict | Agrees | VOID | VO row |
|---|---|---|---|---|---|
| CAP | held: pad reads 0 at f 2..8, 1 at f 9..19; knee f 9, f before it 8 (exact); counted rise 1; stamps 4 | held (L44, L45) | yes | no | gates L and C |
| L (g2 4) | COUNTS-AFTER-HOLD, exact: hold 1 through f 5, first counted f 6, D = f - 4 from f 5 | same (L54) | yes | no | VO-J-144 |
| L sub-reading | RESET-Z-AS-SD (Z in reset with A high read 1) | same (L55) | yes | no | VO-J-144 |
| **C1** (g2 24, %01110) | **KNEE: first counted r = -6, r before it -7 not counted, 24 uncounted rows before it, adjacent r so exact** | KNEE (L68) | yes | no | VO-J-146 |
| **C2** (g2 24, %01111) | **LEVEL-KNEE: plateau 404 on 25 rows (r -30..-6), first r that costs a clock -5 (403), count = 398 - r on every later row and at r 200; exact** | LEVEL-KNEE -5 (L71) | yes | no | VO-J-146 |
| C2 less C1 (sub-reading) | LATER-THAN-EDGE (+1) by the program's convention | same (L72) | yes | no | VO-J-146 |
| C2 plateau against L (sub-reading) | PLATEAU-AS-L (C2 404, L D(408) 404) | same (L73) | yes | no | VO-J-146 |
| C3 FLAG | FLAG-AFTER-PAD: knee f 10 less pad knee f 9 = 1 | same (L77) | yes | no | VO-J-146 |
| C3 Z | Z-AFTER-PAD: knee f 11 less pad knee f 9 = 2 | same (L80) | yes | no | VO-J-146 |
| T-AK (X 0) | TIMES-OUT; HIGH-AT-EVERY-POLL | same (L95) | yes | no | VO-J-145 |
| T-RD (X 0) | TIMES-OUT; HIGH-AT-EVERY-POLL | same (L96) | yes | no | VO-J-145 |
| T X 32 period (sub-reading) | PERIOD-OTHER: knees f 38 and 71, P = 33 | same (L97) | yes | no | VO-J-145 (gates nothing) |
| K DIRL | KEPT (z2 = -2 = the Y 1 count) | same (L108) | yes | no | VO-J-147 |
| K WRPIN-0 | KEPT | same (L109) | yes | no | VO-J-147 |
| K OTHER-MODE | CLEARED (z2 = 3 = the Y 0 count; D2 z1 = -2) | same (L110) | yes | no | VO-J-147 |
| **R** (g4 14) | **SPAN-ACKED; D FIRST-PIN (`$1234_0032`, P8's long); C 0** | same (L121) | yes | no | VO-J-148 |

**VOID list: none.** The first run's R result (P32 and P33, pins this board does not break out) is VOID; this run is arm R's only valid result and is read as such, with no comparison to the earlier run. The first run's C1 and C2 verdicts were not decided by a measured plateau; this run's are (section 3). Every printed verdict equals my re-derivation.
Same-program lines: against the first run's log (`headless_261215-160347.log`, `logdiff.py`), CAP, L, C3, T and K lines read identically (their code is unchanged); only the C1, C2, in-run L row, R and header lines differ. For those arms that is one board and N = 1 run twice (repeatability), not an independent replication.

## 2. CAP and the controls (raw)

CAP (L40-L45): P13 pad f:P13 = 0 at f 2, 4, 5, 6, 7, 8 and 1 at f 9..19 (one change, monotone); counted rise (%01110 started in setup, RQPIN 202 clocks after the rise) reads 1; stamps `4 at every good row`, one value per path (L43). Knee 9, f before 8: **exact**. Held (L44). The pad knee is the reference for C3 (same instruction sequence for FLAG; only the TESTP operand differs).

## 3. Per arm

### L, g2 4 (L46-L55), %01111, X 0, Y 0, A high since setup, RDPIN f clocks after DIRH
Raw (L47): f:D(f) = 2:1 4:1 5:1 6:2 7:3 8:4 ... 19:15, no marks. Re-derived (`bv10_rerun2.py`): the hold is 1 (f 2, 4, 5); D(f) = f - 4 from f 5 to f 19 (D(5) = 1, D(6) = 2 ... D(19) = 15); first f above the hold = 6; the row before it (f 5) is flat, so the knee is exact; D(19) - 19 = -4. In-run f 408 = 404, twin 404, f 409 = 405 (L48), i.e. f - 4 again at 404 and 405 clocks. + leg f 904 = 900 = 904 - 4 (L49): no count lost or added over 899 clocks. - leg (A low): f 2, 4, 904 read 0 (L49). Z in reset with A high read 1 (L49), equal to the hold. Control: CAP held, stamps `paths 2`, P13 as set before and after every row, P12's IN low in reset (L53). **COUNTS-AFTER-HOLD, first counted f 6, exact; agrees (L54).** Sub-reading RESET-Z-AS-SD (L55): the hold equals the adder value Z has in reset.
Reference frame: the run's own: the hold is read in the same run (1), and the count law f - 4 is read over 899 clocks. "First counted f 6" is the first f above the hold; at f 5 the hold and the law coincide (D(5) = 1 = 5 - 4), so the data say counting started no later than f 6 and, with the law, that the counter's first counted clock sits 4 clocks after DIRH's start in RDPIN's frame; they do not tell a hold ending at f 4 from one ending at f 5.
Not excluded: a different read instant inside RDPIN's two clocks (a constant on every row); X > 0, Y[0] = 1 and the other level modes (not run).

### C, g2 24 (L56-L80)
r is the clocks from DIRH's instruction start to DRVC's instruction start (a negative r puts the rise before DIRH). The sweep is r = -30 .. -4 every clock, then -2, 2, 4 .. 15 (41 rows; r = -3, -1, 0, 1, 3 are not buildable, S:1343 and the reviewer's `c_row` check). Every row's twin and release twin are printed and agree.

**C1, %01110, rises counted (L57, L58).**
- Raw: count 0 at r = -30, -29 ... -7 (24 consecutive rows); count 1 at r = -6, -5, -4, -2, 2, 4 ... 15. Release twins equal the rows (script: equal). Legs: a rise at r 200 reads 1 (+ leg), no rise reads 0 (- leg) (L63). Control held (L65).
- Re-derivation: the first row that is not 0 is r = -6; the row before it, r = -7, is adjacent (one clock) so the knee is exact; 24 uncounted rows precede it, so the two-flat-rows requirement holds (S:1410-1424); every row from r = -6 on reads 1. **KNEE: first counted r -6; agrees (L68).**
**C2, %01111, level count (L59, L60).**
- Raw: count 404 at every r = -30 .. -6 (25 rows), then 403 at -5, 402 at -4, 400 at -2, 396 at 2, 394 at 4, ... 383 at 15. Release twins are the row plus 1 on all 41 rows (405 on the plateau, 404 at -5, ... 384 at 15). + leg: a rise at r 200 reads 198 (fewer than the r -30 row's 404); - leg reads 0 (L63). Control held (L65).
- Re-derivation: plateau n0 = 404, measured on 25 equal rows; the first row that differs is r = -5 (403), adjacent to r = -6 (404), so exact; count + r = 398 on every row from r = -5 (script: the set is {398}), and at r = 200 (198 + 200). The count falls one per clock of r from the first row after the plateau, with no second step. **LEVEL-KNEE: first r that costs a counted clock -5; agrees (L71).**
- The knee is now read from a measured plateau (the first read took the sweep's first row as the plateau; that defect is gone by construction: the plateau is rows -30..-6, and the program prints NO-PLATEAU unless the first change comes at index 2 or later).

**Sub-readings.** C2 less C1: -5 - (-6) = +1, LATER-THAN-EDGE (+1), agrees (L72). The same data say the last row with no cost in the level mode (r = -6) is the first row counted in the edge mode (r = -6): the label's +1 is first-cost against first-counted, a convention, and both modes put the counting start at the same r. C2 plateau against L: 404 = L D(408) 404 measured in this run (not extrapolated as before), PLATEAU-AS-L, agrees (L73). That means a rise that arrives before the counting start gives the same count as an A that is already high at DIRH (arm L, preloaded by the reset adder), to the clock.

**C3 (L61, L62, L74-L80).** FLAG: IN reads 0 at f 2..9 and 1 at f 10..19 (knee 10, f before 9, exact); Z: count 0 at f 2..10 and 1 at f 11..19 (knee 11, f before 10, exact); CAP pad knee 9. FLAG less pad = 1; Z less pad = 2. + legs (f 204 reads 1 after a rise) and - legs (no rise reads 0) held (L63, L74-L79); control: P12's IN low after the start and AKPIN (L76). **FLAG-AFTER-PAD (1), Z-AFTER-PAD (2); agrees (L77, L80).**

**C1 and C2 knees against the in-run arm L rows (the requested comparison).**
- C2's plateau, 404, equals L D(408) = 404 and its twin: C2 reads at frame 408 after DIRH (the independent reviewer's frame check, `rig-review/BV-10.md` round 2 review), and L's rows at f 408 and 409 read in the same frame (L48). The release-twin plateau 405 equals L D(409) = 405.
- L's law says counting begins 4 clocks into the frame (D = f - 4). C2's sloped line is 398 - r, which crosses the 404 plateau at r = -6. If the A input rises d clocks after DRVC's start, the count is 408 - (r + d), so 398 = 408 - d gives d = 10, and the knee sits where the rise meets the counting start: r = 4 - 10 = -6, exactly the measured knee. The d = 10 agrees with C3 FLAG's knee f = 10 (P12's IN first high 10 clocks after DRVC's start, in the same instruction-start frame) and with CAP's pad knee 9 plus the one clock FLAG adds. **This three-way consistency is my inference from frames that are not separately calibrated (TESTP and RDPIN each have their own sample instant); I rest no class on it.**

Reference frame (what r is normalized against): r counts from the start of DIRH to the start of DRVC, both cog instructions. The pad does not rise at DRVC's start: CAP shows the first TESTP that reads P13 high starts 9 clocks after DRVC's start. So the rise reaches P12's A input roughly 7 to 10 clocks after DRVC starts, and the knee r = -6 is a rise arriving about 1 to 4 clocks after DIRH's start, not before it; rows r <= -7 have the rise arrive up to about 20 to 23 clocks before DIRH's start (r = -30), and those read 0 in %01110. The sweep now reaches rises that arrive well before DIRH (24 uncounted rows), which the first run's did not.
What the data say and do not say:
- In %01110 a rise at the A input that arrives before DIRH's effect (r <= -7) reads 0; one arriving at or after the counting start (r >= -6) reads 1, all 17 rows from r = -6 to 15 and at r = 200.
- Not separated: "the rise was not seen" from "the rise was counted and then cleared when DIRH took effect"; both read 0.
- In %01111 a high level that began at or before the counting start counts every clock (404 at the read frame), and a rise after it loses exactly one count per clock of delay.
- Not run: other counter modes, X > 0, A and B routes other than P13, a rise on a falling edge mode.

### T, g2 14 (L81-L97), %10010 timeout, Y[2] = 1, A low, DIRH, i1 at frame 1350, acknowledge, i2 at g
Raw (L82-L88): X 0 AKPIN and X 0 RDPIN: i1 = 1; i2 at g 2, 4, 5, 6, 7, 8, 9, 10, 11 = 1 1 1 1 1 1 1 1 1. X 900 (both acknowledges): i1 = 1; i2 = 1 at g 2, then 0 at g 4..11. X 5 (both): i1 = 1; i2 = 1 at g 2, 0 at g 4, 5, 6, then 1 at g 7..11. i1 release twins (frame 1351) AKPIN 1, RDPIN 1. - leg (X 900, A high): i1 0. X 0 with A high: i1 1, i2 (g 4) 1. Legs: + leg (X 900 AKPIN: i1 high, i2 low at g 4..11) held, - leg held (L91, L92); control held (L94).
Re-derivation: i1 = 1 on every X 0 row (twin and release twin agree): TIMES-OUT; i2 = 1 at all 8 polls g 4..11 for both acknowledges while the same acknowledge's X 900 rows read 0 at all 8 (D2): HIGH-AT-EVERY-POLL. g 2 reads 1 on every row and is printed only. **TIMES-OUT; HIGH-AT-EVERY-POLL for AKPIN and RDPIN; agrees (L95, L96).**
Sub-reading X 32 (L89, L90, L97): knee 1 first high at f 38 (37 reads 0), knee 2 (AKPIN at frame 52) first high at f 71 (70 reads 0): P = 71 - 38 = 33 and 71 - 52 = 19; a restart at the AKPIN would put the rise near 52 + 32 = 84. **PERIOD-OTHER (P 33); agrees (L97).** The two knees are on different instruction sequences with the same f origin.
Reference frame: i1 and i2 are read against the same path's X 900 and X 5 rows in the run. The X 5 rows are the nearest case: IN drops and comes back after a window of 3 clocks (g 4, 5, 6), so a window that short at X 0 would sit under the first buildable poll (g 4). The data support "IN reads high at 4 to 11 clocks after an acknowledge at X 0", not "IN is never lowered".

### K, g5 4 (L98-L110), %01110, A P13, B P15; 3 A rises, 5 B rises
Raw (L99-L103), each column group = row, twin, release twin (three identical): POS (Y 1) z1 -2; NEG (Y 0) z1 3; DIRL, DIRH z1 -2 z2 -2; WRPIN #0, mode, WXPIN #0 z1 -2 z2 -2; long repository then mode, WXPIN #0 z1 -2 z2 3; faults 0 everywhere. Legs: POS = 3 A rises less 5 B rises = -2 (+ leg), NEG = 3 (- leg) (L104, L105); control held (L107): every construction's z1 equals the Y 1 count (-2).
Re-derivation: z2 equals -2 (the Y 1 count) after DIRL then DIRH and after WRPIN #0 with the mode rewritten: KEPT, KEPT. z2 = 3 (the Y 0 count) after a long-repository mode ran between: CLEARED, and D2 holds (z1 = -2 and every pad read back). **KEPT, KEPT, CLEARED; agrees (L108-L110).**
Not separated: the OTHER-MODE row changes three things at once (WRPIN of the repository mode, a DIRH and a run in it, DIRL) before the mode is rewritten; the data do not say which one clears Y. z2 is the count of the second train alone (the count restarts at each DIRH).

### R, g4 14 (L111-L122), RDPIN with ADDPINS 1 over P8..P9, two long repositories
Longs written by WXPIN with DIR high (`e_v32` to P8, `e_v33` to P9, S:2198-2199): V32 = `$1234_0032` in P8, V33 = `$8765_0033` in P9. Raw (L112-L116), row = twin = release twin = 3 runs, identical:

| Instruction | D | C | INs before | INs after (bit 0 P8, bit 1 P9) |
|---|---|---|---|---|
| RDPIN span (P8 ADDPINS 1) | `$1234_0032` | 0 | 3 | **0** |
| RDPIN #8 (P8 alone) | `$1234_0032` | 0 | 3 | 2 (P8 lowered, P9 high) |
| AKPIN span | `$0000_0000` | 1 | 3 | 0 |
| RQPIN span (sub-reading) | `$1234_0032` | 0 | 3 | 3 |
| none | `$0000_0000` | 1 | 3 | 3 |

Legs and control: + leg (AKPIN span lowers both INs) held (L117); - leg (RDPIN #8 lowers P8 only, reads P8's long) held (L118); control (both INs high before, both longs read back after, no instruction leaves both high) held (L120).
Re-derivation: after the RDPIN span both INs are low: SPAN-ACKED. D = `$1234_0032` = V32; V33 = `$8765_0033`, V32 | V33 = `$9775_0033`, V32 & V33 = `$0224_0032` (script), so D is neither V33, OR nor AND: FIRST-PIN. C = 0. **SPAN-ACKED; D FIRST-PIN; C 0; agrees (L121).** Sub-reading RQPIN span: D = V32, INs after 3 (no acknowledge) (L122).
Cross-check with SD:3727 (C a flag or the MSB): V32 bit 31 = 0 and V33 bit 31 = 1, so C = 0 fits P8's long; the C = 1 on the AKPIN span and none rows is not a pin flag (`wrc` after the NOP or the AKPIN stores the carry the engine's earlier `testp #RPB wc` left, S:2203, S:2213-2215, S:2225-2227; the RDPIN, RDPIN #8 and RQPIN rows carry their own `wc`, S:2218, S:2222, S:2230) and is not read.
Reference frame: the longs are written in the run and read back after (control), and the `none` row shows nothing else lowers IN. Alternatives not excluded: the "first pin" is also the lowest-numbered pin and the pin D names (P8 is all three with a two-pin span, so these are not separable); spans longer than two pins and SETQ spans; other modes than the long repository. This run is arm R's only valid result (the earlier one, on P32 and P33, is VOID).

## 4. Reference frames, per arm (what each quantity is normalized against)

| Arm | Quantity | Against | Could the reference alone produce the verdict? |
|---|---|---|---|
| CAP | pad read f | itself: 0 then 1 | no |
| L | D(f) | the hold read in the same run (1, equal to the reset Z) and the f - 4 law over 899 clocks | no |
| C1 | counted or not | r from DIRH's start to DRVC's start; the rise reaches the input about 7 to 10 clocks later (CAP knee 9); - leg 0, + leg 1 | the knee's r is in instruction-start frame; read as a physical offset it moves by that latency (stated above) |
| C2 | count | the measured plateau (25 rows) and L's D(408) at the same frame | no: plateau measured; slope exactly 1 on 16 rows plus the r 200 leg |
| C3 FLAG | IN knee f | CAP's pad knee, same instruction (TESTP), same run | no |
| C3 Z | RQPIN knee f | CAP's pad knee (TESTP): a different instruction | the +2 includes RQPIN's sample instant; same frame only |
| T | i1, i2 | the same acknowledge's X 900 and X 5 rows | no |
| K | z2 | the run's own POS (-2) and NEG (3) | no |
| R | D, INs | V32, V33 written in the run; the `none` row | no |

## 5. Observations outside the registered classes (recorded, not fitted)
1. C1's first counted r (-6) and C2's last plateau r (-6) coincide; the printed LATER-THAN-EDGE (1) compares first-cost with first-counted.
2. C2's slope is exactly 1 count per clock of r, with no second step, over r = -5 .. 15 and at r = 200.
3. T: X 0 reads the same with A high (i1 1, i2 1); X 32's period is 33; z1 prints 1348 at frame 1350 on the X 0 rows (not decided).
4. K: the count restarts from zero at each DIRH (z2 is one train's count); which of three combined steps clears Y is not separated.
5. R: C on the AKPIN and `none` rows is a stale carry, not a flag.

## 6. VO rows
VO-J-144 (L), -145 (T), -146 (C1 to C3), -147 (K), -148 (R) all stay OPEN until acceptance. **VO-J-148's bench cell still reads "Pins P32 and P33 on the bench"** (`VERIFICATION-OPPORTUNITIES.md:201`); the program now uses P8 and P9, so the cell is stale (the arbiter's to change). VO-J-146's question, "is a rise just before or after DIRH counted", is answered for %01110 and %01111 on this route: a rise reaching the input before about 4 clocks after DIRH's start is not counted by %01110, the level mode counts a high level that began before it in full.

## 7. EF candidates (one line each, true strength; nothing drafted or filed; each needs the arbiter's overlap check against EF-097, EF-017, EF-138, EF-015)
1. **L (VO-J-144):** `%01111`, X 0, Y 0, P12's A high from before DIRH: RDPIN read 1 (the value read in reset) at f 2, 4, 5 clocks after DIRH's start, then f - 4 (2 at f 6, 15 at f 19, 900 at f 904, 404 at f 408); A low read 0; 3 runs; "first counted f 6" is the first f above the hold.
2. **C1 (VO-J-146):** `%01110` (A = P13, DRVC), a P13 rise started r clocks after DIRH's start was counted 0 for r = -30 .. -7 and once for r = -6 .. 15 and at 200, exact (adjacent r), no row read in between; the pad reaches the pin about 7 to 10 clocks after DRVC starts; 3 runs, one route.
3. **C2 (VO-J-146):** `%01111` read at frame 408 after DIRH counted 404 for r = -30 .. -6 and 398 - r for r = -5 .. 15 and at 200 (one fewer per clock of r); the plateau equals the count of an A that is high from before DIRH (arm L's D(408) = 404); the level mode's first costed r (-5) is one above the edge mode's first counted r (-6); 3 runs.
4. **C3 (VO-J-146):** a TESTP of P12 in `%10000` first read IN high 1 clock after the same TESTP read P13's pad high (f 10 against 9), and an RQPIN of P12 in `%01110` first read count 1 at f 11 (2 after); exact, 3 runs, this frame only.
5. **T (VO-J-145):** `%10010` with Y[2] = 1 and X 0: IN was high at frame 1350 and read high at 4 .. 11 clocks after an AKPIN and after an RDPIN, where X 900 read low at 4 .. 11 and X 5 read low at 4, 5, 6 and high from 7; X 0 with A high read the same; "never lowered" and "re-raised within 4 clocks" not separated; sub-reading X 32: IN first high at f 38, the next after an AKPIN at frame 52 at f 71 (33 after the first, 19 after the AKPIN, not a restart).
6. **K (VO-J-147):** `%01110` with Y[0] = 1 written once in reset still counted -2 for 3 A and 5 B rises after DIRL then DIRH and after WRPIN #0 with the mode rewritten, and counted 3 (the Y 0 count) after a long-repository mode ran between; the count restarted at each DIRH; which step clears Y not separated.
7. **R (VO-J-148):** RDPIN with ADDPINS 1 over P8..P9 (two long repositories, IN high) lowered both INs and returned P8's long with C = its MSB (0); RDPIN on P8 alone lowered P8's IN only; RQPIN over the span lowered neither and read P8's long; 3 runs, two pins, long-repository mode only.

## 8. Not sure, or not checked
- The in-frame physical offsets in C (d = 10, "arrives 1 to 4 clocks after DIRH") are inferences from instruction-start frames that are not separately calibrated; no class rests on them.
- The pad and IN bits behind the L and C controls print only `held`; I rely on that, and the dependent verdicts would fail closed.
- I did not rebuild the binary (size and mtime only) and did not read the engine instruction by instruction; board, revision and "nothing attached" are from the dispatch.
- I did not derive from the log why r = -3, -1, 0, 1, 3 are absent; that is from the program (S:1343 and the reviewer's frame arithmetic).

## 9. Scripts
`/tmp/claude-1000/s/525132025012/scratchpad/r2e/bv10_rerun2.py` (`python3 -I bv10_rerun2.py <log>`): integrity, CAP and C3 knees and exactness, arm L's hold, law and in-run rows, C1 and C2 sweeps (knee, flat rows, count + r, release twins, plateau against L, C2 less C1), T rows and X 32 period, K constructions and classes, R's rows with the V32 and V33 arithmetic. `/tmp/claude-1000/s/525132025012/scratchpad/r2e/logdiff.py` (first-run-against-re-run line diff for unchanged lines).
