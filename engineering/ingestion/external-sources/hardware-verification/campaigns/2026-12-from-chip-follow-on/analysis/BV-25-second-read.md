# BV-25 second read (AUTHORITATIVE-SOURCES §1.5.3)

Logs `CB/bench/logs/headless_261219-132549.log` (load 1), `-132600` (load 2), `-132612` (load 3); L = log line (the same
number in all three), S = line of `CF/tests/test-bv-25-adc-fresh.spin2`. Bare board, nothing attached, Rev C, N = 1, 2026-12-19.
Rows VO-J-179, -192, -190, -195. Operator (Stephen, 2026-12-19): powered off before the batch, powered on to run it; load 1
first of the batch; loads 2 and 3 no power cycle. The log cannot show that (EF-382 says the same of its own power-cycle).
**Order kept.** Sections 0-7 written before opening `CF/analysis/BV-25.md` or `first-e/`; section 8 is the comparison.
**Method.** Scripts in `/tmp/claude-1000/s/184978638686/scratchpad/second-f/` (`python3 -I`): `cmp_loads.py` (the three logs
line by line, timestamps stripped), `rederive.py` (arm F slots, arm I triples, LAST u, arm C counts, arm Y periods),
`ratios.py` (Y scaling). Build `sha256sum CB/bench/build/test-bv-25-adc-fresh.bin` = `89b997fa82f8d211d8f42f49aed1551a9f6a26e36ae2181d8d01c739e45b3137`.

## 0. Log integrity and the three loads together
- Each log: `* Hi! from FLASH *` L15, download L18, program start L20, 167 report lines (L21-L187), closing line L188, `=== END ===` L189.
- `cmp_loads.py`: 193 lines each (`wc -l`). Outside timestamps, the lines that differ are only live-analog ones: arm R Z and pad counts
  of P21/P22 and Z-before-DIRL (L113-L117), arm Y conversions (L143-L152), arm C bit masks (L168-L174). **Identical in all
  three loads:** L34-L110 (arm F raw reports, every arm I row including every SINC3 hex report), every VERDICT line, arm S L187.
  Arm I is cycle-exact, so identical SINC3/SINC2 hex means the accumulators began each load in the same state, load 1 included.

## 1. VO-J-179, arm F (P20, first use in the load)  [S:776-920]
Per load, `rederive.py`: slot A (SINC3, as found) all ten Z = 0, a1 = 0, stamps 33 apart (L38); B (SINC2) all 0 (L39); C after a
fill 1000 (L40); D 1000, E 2000 (L41-L42). Control and + leg held for SINC3 and SINC2 (L44-L47). Verdict ZERO (L49), all three loads.
- Could the rows print the same without a zero state? A pin that counted but whose input was constant 0 would also print 0, so the
  readout was checked on the same pin in the same engine run (slots C to E, L40-L42): the fill reads 1000 and 2000; the twin reads 1001 (L85, L98).
  So 0 is a1 = 0 (and a2 = 0, Z = 0 in all ten). Not an unclocked pin: reports arrive every 33 clocks and later hold counts.
- Not WRPIN, DIRL or a fresh cog: within the same load those three acts carry a nonzero a1 in 72 of 72 triples (section 2);
  arm F's own E count 2000 is the A of arm I's first row (L53), through P20's Adj and no-mode writes by the P21/P22 rows.
- Arm S (L187) left P20 at 1,193,046, read back in slot C before the cog stopped, SINC3 FRESH COG CARRIED; mode word set, DIR low.
  Loads 2 and 3 therefore began from a pin holding SEED and read 0. By the program's own rule (S:43-66) load 1's ZERO then says
  nothing about the power-up. Second sign in the log: IN as found = 1 on P20 (L35) while the same pin configured and in reset reads
  0 (L35, L112), so the mode word arm S left (TT %01, driven low) was gone too; P20's Z as found is 0 (arm S's final Z not printed).
- **Source vs. word.** L187 says "a 0 ... is the chip reset's". The rule only supports "the chip-reset, flash-image, loader
  and program start-up sequence" (about 1.5 s from load 1's `=== END ===` 13:26:00.460, L189, to load 2's arm F, 13:26:01.964, L35;
  the flash image printed from 13:26:01.033, L15, to the download at 01.929). A long pause
  is listed as not tested (S:277-281), the program's own start-up code runs before arm F, and nothing separates the steps.
- VOID: no. Verdict per load: ZERO / ZERO / ZERO (agrees).

## 2. VO-J-179, arm I (P20; periods 33 and 34; slots A, B, D)  [S:925-1360, 1613-1712, eng_in S:2725-2960]
`rederive.py`: 8 plain rows x 9 triples = 72 of 72 with B = D and B != 0, in each load; fills 1000 / 1001 / 1000 (twin sees one
clock). The chain A(next) = D(previous) holds between consecutive printed rows (SINC2 base starts at 2000 = arm F's E, L53); it
jumps three times (to 101, 0, 0) where unprinted LAST and WRAP rows end at exactly 101 and 0 (L57-L69, L72, L75, L78, L81).
| Act | SINC2 first integrator | SINC3 first | SINC3 second (WRAP rows, 3 runs each) | SINC2 last accumulator |
|---|---|---|---|---|
| DIRL, 1000 clocks | CARRIED (L90) | CARRIED (L103) | KEPT, three different nonzero values (L75) | RUNS ON, u = 99 clocks |
| DIRL + WRPIN #0, 242 clocks no mode | CARRIED (L94) | CARRIED (L107) | KEPT (L78) | RUNS ON, u = 341 |
| fresh cog (stop, 5,900 clocks, new cog, DIRH, no WRPIN) | CARRIED (L97) | CARRIED (L110) | KEPT (L81) | RUNS ON, u = 429 |
Same in all three loads. VOID: no. Controls that could fail and held: raw leg slot D 0 and slot B all ones (L82), pad IN 0, 0 then 1 in
the no-mode stretch (L83), no time-outs, stamps 33 apart, k = 0.
- Constant-input trap: a1 carried and a1 unclocked read the same only if the input is 0; here "cleared" would read 0 and every
  before-value is nonzero (up to 38,012), so CARRIED is separable from CLEARED. The input is held low by OUT low, not tested with
  OUT high while DIR is low (A is OUT AND DIR on normal pins, EF-277; smart modes not tested there), so what the integrator does
  with a high input in reset is not shown.
- SINC2 last accumulator: LAST rows give the first report after DIRH = a1 x clocks summed (101 x 1104 = $1B390, L57). u (gap less
  summed) is one value over nine runs per act while the hold, and the DIRL point, move by 8: the hold is summed one for one and the
  fall of DIR changes nothing. The class "RUNS ON (it sums through the hold)" says more than the rule: u is 99, 341, 429, never 0, and
  the unexplained 99 and 330 (fresh-cog extra) clocks are not summed; 341 - 99 = 242 is the no-mode stretch. Only the nine-run
  invariance of u within an act is shown.
- Not tested: the third SINC3 accumulator (printed, L72-L81, not classed); %11001 and %11010 integrators; one period (33/34);
  OUT high while DIR is low; PINCLEAR; a COGSTOP from another cog; a pause longer than 6,400 clocks within a load.
- Log prints enough: A, B, D per run, second integrator C and D, k, u inputs (gap, p, h, summed). u was recomputed by script.

## 3. VO-J-192, arm R and the fresh rows  [S:1717-2008, eng_rs S:2966-3058]
After a run, 3 runs x 3 loads: IN 1 before DIRL, 0 at +24 and +1000 clocks for all three modes (L112, L114, L116): IN-LOW. Z: %11000
and %11001 equal to the run's Z at both reads (Z-KEPT), %11010 0 from Z = $FF (Z-ZERO). Pad: charged high reads 256 of 256, charged low
0, at GIO and at VIO; TT %01 reads 0 from both charges; no-mode - leg 256 and 0 (L113, L115, L117): "OUTPUT OTHER", the pad
follows its charge as with no mode, in all three modes. Bracket held (Z at GIO < VIO). Printed verdicts L124, L132, L140 agree; no VOID.
- IN-LOW stands (pin reads 1 on the same path just before; control and + leg held).
- **Z-KEPT, %11001: not separable.** The run's clock (B = own OUT, toggled by the cog, S:3010-3013) stops before the reads ("no
  report can fall between them", S:164), so Z cannot change in reset or not. Held and unclocked read the same. Treat the cell as NOT READ.
- **Z-KEPT, %11000:** input A = OUT high, constant; a still-running converter on a high input prints the same Z unless A is gated by DIR
  (EF-277, normal pins only). SINC2 reports not completing in reset is shown in arm I (first report after DIRH is a1 x 1104), a different
  filter and input. Stands as "Z read in reset equals the last Z", not as a statement that conversion stops.
- **Z-ZERO, %11010:** A = OUT AND DIR would fall to 0 at DIRL, so a scope that kept sampling reads 0 as well; reset clearing Z and a
  sample that followed the input down are not told apart (the +24 read is early, the filter residual unmodelled).
- OUTPUT OTHER limit: TT %00 only (EF-241 on P4); an undriven pad read 256 times in about 10 us; weak pull not excluded either way
  (neither a charged-high pad fell nor a charged-low pad rose).
- Fresh rows (L125, L133, L141): IN-LOW and Z-ZERO in all three loads, but both are reads of a pin just written by WRPIN and WXPIN
  (configured, in reset: L35-L37). IN as found is 1 (the pad) on all three pins in all three loads. The fresh Z is read after the WRPIN
  that configures it, and before-any-write Z (no mode) says nothing; so fresh Z-ZERO shows that a configured pin in reset reads Z 0,
  not that a reset cleared a held Z. Each pin's earlier program ended with WRPIN #0 (P21, P22) so the state a reset might clear is
  already gone there. Class "FRESH" overstates; pad not classed (the program says so).
- Verdict per load: after a run IN-LOW (3 modes), Z as above; fresh IN-LOW / Z-ZERO. Same in the three loads.

## 4. VO-J-190, arm Y (P20; WXPIN, WYPIN Y, DIRH; period from IN rises 2 to 7)  [S:2013-2229, eng_yp S:3083-3129]
`rederive.py`, every load: period = Y in SINC2 filtering at 100, 512, 600, 2000, 11585, 16383 and SINC3 at 320, 512, 600, five spans
alike, three runs, twin +1, release twin 0 (L143-L152); raw Y 600 reads 88 (+ leg, L153). Verdicts L160-L166. VOID: no.
- Own check that the window itself is Y, not just the report spacing (`ratios.py`, load 1, GIO conversion / Y^n): SINC2 0.1693,
  0.1697, 0.1695, 0.1696, 0.1696 at Y 100, 512, 600, 2000, 11585 and 0.1695 at 16383; SINC3 0.1695 at 320, 512, 600. VIO is
  0.823 x Y^n and, where Y^n > 2^27 (SINC2 16383, SINC3 600), equals that less 2^27 (16383: 86,660,101 against 86.73 M). So the
  sum covers Y samples. This is my reading of printed numbers; the program prints them without a gate.
- Limits: P20 on GIO and VIO only; `%11000`; X[3:0] = 5 then WYPIN; Y 14-bit; SINC3 above 600 and Y 0 untried; `%11001` and `%11010` not
  run. Above SD:4387's limits (SINC2 11,585, SINC3 512) the period holds and Z wraps modulo 2^27. Y 512 does not tell wrap from no wrap.
- Log prints enough: first rise and span per run and variant, period, one conversion. The twins are shown only by those numbers.

## 5. VO-J-195, arm C (P21 raw, X %11_0101, 16 reads x 3 runs, RQPIN and RDPIN)  [S:2234-2475, eng_cf S:3158-3240]
`rederive.py`: C = 0 in 672 of 672 reads per load (2016 of 2016). Z[31] was 1 in 343, 337, 328 of them (L168-L174; `$FFFF` rows,
96 reads, included). Classes C-ZERO x 3 runs x 2 instructions in every load (L181, L186). RUNS-AGREE. VOID: no.
- + leg: scope mode, input low, C = 1 in 16 of 16 on the same code path (L175, L178, L183); - leg input high, C = 0 (L176).
  Controls: all ones with OUT high, 0 with OUT low (L170-L171); bracket GIO < DAC $80 < VIO ones (L168-L174, 82-88 / 254 / 420-423).
- C is not Z[31] on any live input (about 230 of the Z[31] = 1 reads come from non-constant inputs). The rig prints the 32-clock
  spacing only as "held" (the gate's stamps are not printed); the first two reads of every run are dropped and not printed.
- Limits: `%11000` raw only (`%11001`, `%11010` not); P21; one X; Z[31] only (other bits not compared); C=0 does not tell a mode flag
  from a constant: it is "no read gave 1".

## 6. Claim sentences and what they do not say
- **179 (a):** "On P20 in SINC2 filtering and SINC3, DIRL held 1000 clocks, DIRL with WRPIN #0 and the pin reconfigured after 242
  clocks with no mode, and a cog stop with a new cog's DIRH without WRPIN each left the first integrator unchanged (count 1,000 to 38,012,
  72 of 72 starts per load, three loads) and the second integrator of SINC3 unchanged (3 of 3 per act, three loads)." Travels with:
  input low only, 33/34 clocks, one pin, no third accumulator.
- **179 (b):** "In SINC2 filtering the last accumulator kept summing the first integrator while DIR was low: the first report after DIRH
  was a1 x (clocks since the last report less a per-act constant), constant in nine runs while the hold and the DIRL moved by 8." Not:
  why 99, 341, 429.
- **179 (c) (load 2, 3 against arm S):** "After the chip-reset, flash-image and loader sequence that follows a program, P20's SINC3 first
  and second integrators read 0 at the first start in the load although the previous program left 1,193,046 there." Not: which step; not
  a power-up state.
- **192:** "In reset after a run IN read 0 in `%11000`, `%11001`, `%11010`; with TT %00 a pre-charged pad kept its charge in all three."
  (Z-KEPT, Z-ZERO and the fresh class are not in it.)
- **190:** "In SINC2 filtering at Y up to 16383 and in SINC3 at Y 600 the period between IN rises was Y; raw at Y 600 was 88, the same path."
- **195:** "C was 0 in 672 of 672 raw-mode reads per load (RDPIN and RQPIN, `%11000`, P21; 2016 over three loads); Z[31] was 1 in 343, 337
  and 328 of them (232 to 247 outside the constant-high rows); C was 1 on the same path in scope mode when armed."

## 7. What the three loads show about the state after a power-up, a loader's reset and an earlier program
- **After a power-up:** nothing separate. Load 1 prints rows identical to loads 2 and 3 (§0), and loads 2 and 3 started from a pin
  holding SEED and read 0. What load 1 saw is "after the power-up and at least two chip resets (port open, download), the flash
  image, the loader and this program's start-up". The power-cycle is the operator's statement only.
- **After a loader's reset (2 of 2):** P20's first and second integrators and its configuration word did not survive; cause among reset,
  flash image, loader, ~1.5 s, start-up not separated. P21 and P22 integrators were not read, so nothing is shown for them.
- **After an earlier program:** its SEED left P20 and did not reach arm F; within a program the integrators survive everything arm I did.
- **Not shown:** that a chip reset (alone) clears a smart pin; that a power-up clears one; any state of P21 or P22 beyond IN and Z.

## 8. Compared with the first read (`BV-25.md`, opened only after sections 0-7 were final)
**Agree (verdict, VOID, numbers):** every printed verdict reproduced in all three loads, no arm VOID; arm F ZERO and load 1 not a
power-up reading; arm I CARRIED / KEPT / RUNS ON with u 99, 341, 429 unexplained; arm Y (their wrap values 88, 464, 321, 511 check;
same Y^n ratios); arm C C-ZERO (their 50 to 61 Z[31] ones per run fits my 343, 337, 328 per load); %11001 Z-KEPT cannot separate
hold from no clock; the fresh Z-ZERO is confounded. Their arm-R treatment of %11000 (arm I's equal early and late Z while a1 is
nonzero) is a fair rescue; I read the same rows as "Z unchanged in reset", not "conversion stops". My verdicts unchanged.
**Differences of emphasis / scope:**
- I call the %11001 Z-KEPT cell NOT READ (clock frozen by design, S:164); they call it limited and keep it in their claim R sentence.
- I add: %11010 Z-ZERO may be the input going low at DIRL (A = OUT AND DIR); their §5 and §11 take it as "Z resets" (§11: "%11010's Z resets").
- I add: the arm S line "a 0 ... is the chip reset's" and the class names FRESH and RUNS ON say more than their rules; they note u only.
- I include the program's own start-up and the ~1.5 s in the sequence a ZERO can be attributed to; their §3 claim lists terminal reset, flash
  image and RAM load only.
**Statements of theirs my derivation does not support:**
- §9, first bullet: arm S "left a1 as read" after the stop of the last cog. Arm S reads a1 before the stop; the carry over a stop is arm I's
  FRESH COG row (~5,900 clocks), not a reading taken after arm S's own stop.
- §11: "%11010's Z resets" (above), and "EF-358: carried integrators are a sufficient cause for first reports that differ": not derived in
  the log; the LAST rows give the mechanism (first report = a1 x clocks summed) for a low input only, EF-358 held its input high.
- §5 line 64 calls SINC3 Z "equal while the integrators run on": it shows no report completed in reset, not that a2 advanced (not printed).
Not checked by me: their script internals, §11 served-page greps, §10 rig-change proposals. Unexplained: u = 99, 341, 429 (§2).
NOT CHECKED: the recompile; EF-230, -231, -252, -356, -357, -359 bodies; SD figures. Read: EF-241, -277, -355, -358, -381, -382, SD:3854-3856, :4387-4396, :4518-4548, HM:300-310.
