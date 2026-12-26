# BV-46 second read (smart-pins: VO-J-229, 230, 232)

Log `campaigns/2026-12-from-chip-bench/bench/logs/headless_261226-112823.log` (L = log file line). Program
`../tests/test-bv-46-smart-pins.spin2` (S = program line). One board, 200 MHz (L22), 2026-12-26. Second reader.

**Independent.** No first reading was opened. **Method.** The whole log was read, then every printed value was judged again
by a scratch script, `/tmp/claude-1000/s/073422578145/scratchpad/sr4346.py`, written from the header's rules and not from
the printed verdicts.

## 0. Log and binary

- Closing line says 374 report lines (L395); L21 to L394 is 374. `=== END ===` is last (L396). No `[CUT]`, no `FAILED`.
- 23 leg lines, all held: D 6, A 16, U 1. Pin words equal the hand-decoded ones (L27).
- The bench `.bin` equals `tests/` (`cmp`) and a scratch rebuild (`pnut-ts` 1.55.13 `-d`): 20,023 bytes, SHA-256 `116996db...`.
- The source's SHA-256 is `ca3b9d43...`, not the `9799d5ea...` that the rig review's round 2 names. The size of the `.bin` is
  the one reviewed, and the header now holds the wording of that review's optional item P1, so a comment edit after the review
  is likely. The reviewed copy was not available to prove it.

## 1. Arm D, VO-J-229

**Legs and controls** (L111, L114, L117, L120, L123, L126), all held. PATH 0 and 4,096 (L30, L59). + leg TT `%01` OUT high ON.
- leg P4 TT `%00` OUT high all 0 (L32, L41, L50). - leg P7 TT `%00` and `%01` OUT low all 0. OTHER on P7 4,096 with P6 low and 0
with P6 high (L59). FLOAT 1,979 to 2,220. No time-out in any cell.

**Raw.** All 72 cells were classed again from 5 counts and 40 `RQPIN` values each: 72 of 72 agree.

| Mode, each of three | Pin | TT `%10` | TT `%11` |
|---|---|---|---|
| `%00001` `%00010` `%00011` | P4 | every count and `RQPIN` 0, OUT 0 and 1 | in range, OUT 0 and 1 |
| `%00001` `%00010` `%00011` | P7, OTHER 1 | 0, OUT 0 and 1 | counts 2,069 to 2,250, `RQPIN` 124 to 137, OUT 0 and 1 |
| `%00001` `%00010` `%00011` | P7, OTHER 0 | 0, OUT 0 and 1 | 0, OUT 0 and 1 |

Rows: P4 L35-L38, L44-L47, L53-L56; P7 L68-L75, L85-L92, L102-L109.

**Matched outcomes**, the same in all three modes:
- **TT `%10`: NO-ADC** on P4 and on P7 (L112, L115, L118, L121, L124, L127).
- **TT `%11`, P7: other, ON WHERE OTHER IS 1, WHATEVER OUT IS** (L122, L125, L128).
- **TT `%11`, P4: other, ON IN EVERY CELL, WHATEVER OUT IS** (L113, L116, L119).
- OUT-RUNS-ADC was not read at either setting. The row's question, does OUT run the ADC at TT `%10`: no.

**Printed without a gate:** P7, TT `%00`, OUT high reads all 0 in all three modes and at both levels of P6 (L61, L63, L78,
L80, L95, L97). It is the first odd pin on which EF-071's case has been read. It was not a registered verdict.

**A limit on the P4 `%11` reading.** "ON" there means only that the values are in range. Their scatter is not that of the ADC
seen elsewhere in this log:

| Cell | `RQPIN` spread (standard deviation), 40 values |
|---|---|
| P4 TT `%01` OUT high, `%00010` and `%00011` | 0.6 and 0.6 (126 to 128) |
| P7 TT `%11` OTHER 1, `%00010` and `%00011` | 0.5 to 0.6 (130 to 133) |
| P4 TT `%11`, all three modes, OUT 0 and 1 | 7.2 to 9.3 (103 to 146), mean 127.4 to 128.1 |

A fair random bit counted over 256 clocks gives a mean of 128 and a spread of 8. P4's `%11` cells look like that, and OTHER on
an even pin is documented as a random bit (SD:3777). So this log does **not** show that a usable ADC result exists on P4 at TT
`%11`. What the pin's read state carries there is unexplained. The registered outcome is unchanged.

**Scope.** `P_DAC_990R_3V`, X 256, Y `$8080`, DIR high, P4 and P7, nothing attached. **Not tested:** an even pin's OTHER held at
a known level; other drive settings, X, Y and pins; whether the DAC drives; `RDPIN`. That P7's OTHER serves the smart mode is
shown by the `%11` cells, where P6 alone switches the reading.

**Against the documents.** SD:3801 (`1x` = OTHER enables the ADC) holds on P7 at `%11` and fails at `%10`. With EF-071 this
fits one statement: with TT bit 0 clear neither OUT nor OTHER runs the ADC.

## 2. Arm A, VO-J-230

**Legs and controls**, all 16 lines held (L183 to L372, the lines before each verdict). + leg, SINC2 filtering: first settled 3 in
10 of 10 at every period, differences `$400`, `$4000`, `$10_0000`, `$400_0000` (L134, L195, L256, L317). - leg: OUT high and low, reports
6 to 8 equal the one late value (`$40`, `$100`, `$800`, `$4000`; 0). No missed rise, no wait taken again, one period apart: 68 of 68 cells.

**Raw.** First settled was worked again for all 680 starts from the reports: 680 of 680 agree with the print.

| Period | Fresh `WRPIN` | `DIRL` then `DIRH` | Input changed just after a report | Input changed half a period later | Whole period, by S:83-88 |
|---|---|---|---|---|---|
| 32 | **VARIES** 3 to 4 (L184) | **3** (L186) | **3** (L188) | **3** (L190) | **VARIES** |
| 128 | **3** (L245) | **3** (L247) | **3** (L249) | **3** (L251) | **FIRST-SETTLED = 3** |
| 1,024 | **3** (L306) | **3** (L308) | **2** (L310) | **3** (L312) | **VARIES** |
| 8,192 | **3** (L367) | **3** (L369) | **2** (L371) | **3** (L373) | **VARIES** |

The program prints no line for a whole period; the last column applies the registered rule.

**The answer the rows support.** After `DIRH`, reports 1 and 2 were never settled and report 3 was, in every start of the digital
inputs at every period (80 of 80 fresh, 80 of 80 `DIRL`/`DIRH`). GIO and VIO agree from period 128 up.

**Period 32, fresh `WRPIN`, GIO and VIO** (L141-L146). VIO: report 3 reads `$3B` to `$3E` against `$34` to `$35`, so 4 in 10 of 10. GIO:
report 3 reads 8 to `$A` against `$A` to `$B`; 4 in 5 starts and 3 in 5. GIO's 4 is a matter of one count at the edge of the band;
VIO's is not. Both miss **away** from the input before, so it is not a remainder of that input. The digital inputs read 3 there,
and the `DIR` starts of GIO and VIO, where no `WRPIN` was made, read 3. The ADC's own settling is the likely cause (design note);
it is not shown.

**Input changed just after a report.** Report 2 is short by 12 of 64 counts at period 32 and 3 of 256 at 128, and exact at 1,024 and
8,192 (L159, L220, L281, L342). The 2 holds only for a change made within about 20 clocks of the report (worked out from those
shortfalls). Changed half a period later, report 2 still holds one eighth of the old input (`$37F4` of `$4000`, L354) and n is 3.
A reader that does not control when the input changes needs 3.

**Scope.** P4, TT `%00`, `%11000` with X[5:4] = `%00`, 200 MHz, four periods, on-chip inputs. "Settled" on GIO and VIO means within the
late reports' own spread: 1 or 2 counts up to period 1,024, 4 to 7 at 8,192. With no margin, single starts there read 3 to 9 by
noise. **Not tested:** periods 64, 256, 512, 2,048, 4,096 and above 8,192; an outside voltage; other pins; other change points;
`%11001`. The `DIR` starts of GIO and VIO repeat one input, so they are a weak test of a remainder.

## 3. Arm U, VO-J-232

**Legs and control** (L393), held. + leg BOTH: a fall after 30 of 30 writes, IN 0 at 4 clocks in 30 of 30 (L385-L389, L392).
- leg NONE: IN 1 in all 480 reads, line at J (L375-L379, L390). First J: IN 1 in 15 of 15.

**Raw.** Every string of reads was counted again. LOWER (L380-L384, L391): IN 1 before 30 of 30, 1 in all 480 reads, 1 about 400
clocks later in 30 of 30; the status shows each state written (K `%010`, J `%001`, SE0 `%100`) in 30 of 30.

**Matched outcome: STAYS-HIGH** (L394). The lower-pin write reaches the line and does not lower the upper pin's IN.

**Scope.** Full-speed host, `$CF5C`, P4 and P5, nothing attached, line states K, J and SE0, IN already high and never acknowledged.
**Not tested:** IN between 64 and about 400 clocks after a write; `$80` and data bytes; low speed; device mode; a write before the
buffer has emptied; other pairs. A dip shorter than the 4-clock spacing is not excluded, but the same reads saw every fall in BOTH.

**Against the documents.** Agrees with SD:4589 and SD:4595 (only an access to the upper pin acknowledges it). The Hardware
Manual's one-pin form (HM:1494, :1502, wait for "each IN rise" after a `WYPIN` to the lower pin) gives no new rise here, because IN
never falls: a level test passes at once, and an edge wait would not end.

## 4. Accepted entries

| Entry | Bearing | |
|---|---|---|
| EF-071, EF-219, EF-220 | TT `%00` OUT high off, TT `%01` on, even pins | reproduced on P4; also read on P7 |
| EF-221 | `RQPIN` 129 to 133 of 256 with the ADC on | function agrees; **level differs**: P4 reads 126 to 128 in `%00010` and `%00011`, 119 to 135 in `%00001` |
| EF-365 | an odd pin's OTHER is NOT of the even pin's OUT | agrees |
| EF-358 | first report after a restart varies; filtering accurate from the third | agrees |
| EF-359 | P4 GIO 1,381, VIO 6,724 of 8,192 | agrees (`$158` and `$690` of `$800`) |
| EF-403 | integrators are not cleared by a restart | fits: reports 1 and 2 differ from start to start |
| EF-249 | first J raises IN; status `$000C`, `$0009` | agrees |
| EF-342 | IN low 4 clocks after an acknowledge | agrees; BOTH adds the USB upper pin |

No contradiction with an accepted entry. EF-221's figures are a level on its own load, not a rule; the difference should be
noted beside it.

**The row's own note on BV-27 needs a correction.** VO-J-230 says that in BV-27 "the first report after `DIRH` was wrong and the
second settled". The value there is F2, read after a further wait T of many periods (`test-bv-27-adc-reset-z.spin2:51`, `:1040-1043`), so
it is not the second report. It does not conflict with n = 3, and it never showed n = 2.

## 5. Anomalies and small points

1. P4 at TT `%11` scatters like a random bit, not like the ADC (section 1). Unexplained.
2. P4's ADC level at TT `%01` is below the design table's 129 to 133 (section 4). No gate rests on it. Unexplained.
3. NONE run 1 reads status `$004C` then `$0049` (L375); the other 14 runs read `$000C` and `$0009`. Bit 6 is the receiver's error flag
   (SD:4623). It was the program's first USB start, straight after arm A. Only bits [2:0] are judged. Unexplained.
4. In BOTH, IN was still 0 at 20 clocks after 2 of 30 writes (L387 SE0, L388 the first J) and 1 at 24. The header expects it back by about 18.
   No gate rests on it. First read of 1 at 8, 12, 16, 20 and 24 clocks: 6, 9, 6, 7 and 2 writes.
5. Late reports at period 8,192 drift between starts by more than within one (L324, `$ABC` against `$AC3`), which sets the wide margin.
6. A few FLOAT counts on P4 lie under the design's 2,050 (lowest 1,979, L39). Inside the gate of 1 to 4,095.
7. All rounds and runs are one load on one board.

## 6. Summary

| Row | Matched outcome | Printed verdict reproduced |
|---|---|---|
| VO-J-229 | TT `%10` NO-ADC (P4, P7); TT `%11` other: on where OTHER is 1 (P7), on in every cell (P4) | yes, 12 of 12 |
| VO-J-230 | per kind as the table; 128 FIRST-SETTLED = 3; 32, 1,024 and 8,192 VARIES | yes, 16 of 16 |
| VO-J-232 | STAYS-HIGH | yes |

## 7. Not checked

OUT, DIR and P6's read-back and the read stamps themselves (printed only as held or yes); the engine's machine code; the clock counts
of the read loops; what makes P4 scatter at TT `%11`.
