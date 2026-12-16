# BV-09 smart-pin-writes, re-run 2: first-reader analysis (2026-12-15)

First reader of the re-run. Every verdict is re-derived from the raw values in the log against the program's pre-registered contract (the header's PRE-REGISTERED OUTCOMES, L23-L40, and the verdict code). I read the whole log, VERDICT lines included, so the independence is in the arithmetic, not the reading order. Hints from Chip's notes are not read and are cited nowhere as agreement. Nothing was filed, staged, committed or edited besides this file.

Log (cited `L<n>`, the file's own line numbers): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-181210.log`.
Program (cited `S<n>`): `.../campaigns/2026-12-from-chip-bench/tests/test-bv-09-smart-pin-writes.spin2` (3,169 lines).

## 0. What ran, and log integrity

| Item | Value |
|---|---|
| Program version | `git log` last commit touching `tests/test-bv-09-smart-pin-writes.spin2` = `f47e9e69` (2026-12-15 17:50:28); `git status` on `tests/` is clean, so HEAD is the source. Source mtime 17:44:44, binary `bench/build/test-bv-09-smart-pin-writes.bin` 35,303 bytes mtime 18:09:58, run-summary.md:332 "35303 bytes", the run at 18:12:10 (L1). Size equals the reviewers' round 6 and 7 build (35,303). The log carries a file name only, no hash; I did not rebuild. |
| Board | P2-EC, Rev C, N = 1, PropPlug `P6yh4spg` (L10), `pnut-term-ts` v1.1.4 (L2), `pnut-ts` 1.55.13 (run-summary). From the dispatch, not the log. |
| Pins | P8..P11, nothing attached (L22). |
| Report range | title L21 (`=== BV-09`), closing L167 `--- end of report: 146 lines above ---`; 167 - 21 = 146 = 146 (`bv09_rerun2.py`). **Not LOG TAIL LOST.** One `end of report` line. |
| END | L168 `=== END ===`, 96 ms after the closing line (L167 .018, L168 .114), as `waitms(100)` gives; runner detection L169-L170. |
| Cut and marks | `[CUT]` 0; no `RIG FAIL`, no `did not report`; timestamps never decrease; every report line is a `Cog0` line. The only `*` marks are on arm E's `found` values (section 3, E). |
| Words | `WORDS:` L41-L42 print the composed words; the program checks them against hand-decoded values before any arm (no RIG FAIL line). |
| Run time | the report spans 18:12:11.151 to 18:12:17.018 (5.9 s) against the 60 s hang limit. |

## 1. Summary

| Arm | Verdict (re-derived from raw) | Printed verdict | Agrees | VOID | VO row |
|---|---|---|---|---|---|
| K capture first | held: all four lanes of every k rise once at p0 + k = 431..434, c0 = 7 in -8..16; K single: lanes 1, 3 at 431, lanes 0, 2 never (1024), c0s 7 | held (L50, L52) | yes | no | gate for all arms |
| A (g5 25) | MODE-NOT-WRITTEN | MODE-NOT-WRITTEN (L65) | yes | no | VO-J-141 |
| B-Y (g3 18) | WRITE-NOT-IN-FORCE | WRITE-NOT-IN-FORCE (L92) | yes | no | VO-J-142 |
| B-X (g3 18) | WRITE-NOT-IN-FORCE | WRITE-NOT-IN-FORCE (L96) | yes | no | VO-J-142 |
| C lag (g3 25) | UNIFORM-LAG, D = 19 in sets 0..6, steps 1/0 | UNIFORM-LAG (L112) | yes | no | VO-J-143 |
| C poll (g3 25) | LOW-AT-DOCUMENTED-POLL (gap 2 reads 1; gaps 4, 5, 6 read 0, in all 7 sets) | same (L113) | yes | no | VO-J-143 |
| D (g5 3) | SAME-MODE-WRPIN-NO-RESTART (3 of 3 words NO-PHASE-CHANGE) | same (L141) | yes | no | VO-J-140 |
| E NCO frequency (g2 22) | HELD-BETWEEN-RISES | same (L155) | yes | no | VO-J-139 |
| E PWM sawtooth, pulse | printed, no verdict by design | n/a | n/a | no | VO-J-139 |
| E survival (printed only) | the result register survives DIRL, WRPIN #0 and a cog restart: found value = the predecessor's r5 in 4 of 4 testable rows; the DIR-high repository preset taken 5 of 5 (section 3, E) | printed, no class | n/a | no | VO-J-139 (new question, not a VO row yet) |

**VOID list: none.** Every re-derived class equals the printed one (script recomputes each from the printed ones and edges with the program's rule S:1421-1440 and the verdict code S:1894-1933, S:2767-2778). Observations that fit no registered class: section 5.

Same-program lines: against the first run's log (`headless_261215-160340.log`, `logdiff.py`), every report line of arms K, A, C, D and the old B and E rows reads identically; only the B trailing-write rows and the B control text, the arm E pulse and NCO - leg rows and the E control and survival lines, and the closing count differ (16 lines only in the re-run, 7 only in the first run). That is the same program, the same board and N = 1 run twice: repeatability of one board, not an independent replication.

## 2. Controls and legs (raw)

K (L44-L52): row k = 0..3 first 1 on lanes 0..3 = 431 431 431 431, 432 ..., 433 ..., 434 ... ; four edges per row; p0 = 431, c0 = 431 - 424 = 7 in -8..16. Single (DRVH of P9 alone): lanes 1, 3 at 431, lanes 0, 2 at 1024 (the no-rise sentinel), two edges, c0s 7. All held.

A (L54-L66), P8's class from ones/edges over 128 samples (class rule of S:1421-1440, recomputed): control (second write `$004C`) PERIOD-4 (64, 63); + leg (`$004E`) QUARTER-DUTY (32, 63); - leg (AKPIN) PERIOD-4; both arm words (`$004F`, `$0041`) PERIOD-4; the live `$004F` to a running pin PERIOD-4 (sub-reading); P9 PERIOD-4 in every row; P8's pad 0 before the enable in every row (D2); P8 IN 128 of 128 in the window.

## 3. Per arm

### K, capture first (L44-L52)
Held, as above. Reference frame: first-high sample index against the XINIT's CT target 424; the window -8..16 is wide, and the shown c0 = 7 is the frame arms C and D then use. It decides nothing by itself.

### A, g5 25 (L54-L66)
Contract: MODE-NOT-WRITTEN needs both D[0] = 1 words to leave A (PERIOD-4) in force, D2 (P8 pad 0 before the enable), the + leg (a D[0] = 0 second write changes the mode) and the - leg. Raw: both arm rows PERIOD-4 (L58, L59), + leg QUARTER-DUTY (L56), - leg PERIOD-4 (L57), D2 shown (L64). **MODE-NOT-WRITTEN; agrees (L65).** Sub-reading, the same word to a running pin: PERIOD-4 (L60, L66).
Alternatives not excluded: other D[0] = 1 words (other mode, A, B, F, M bits); the class is a pad pattern over a fixed 128-sample window and says only "the mode did not change to duty", not that nothing was latched; a held-back write that takes effect after a later WRPIN (none follows in these rows). Frame: counts over a fixed window against P9's pad in the same capture; no clock reference.

### B, g3 18 (L68-L96), now with the BR_TW row
Raw, P8's class (ones, edges) per row, both variants:

| Row | Y variant | X variant |
|---|---|---|
| arm: prelude, WRPIN #0, write, WRPIN A, other write | PERIOD-16 (64, 15) L69 | PERIOD-8 (64, 32) L72 |
| + leg: prelude, write | PERIOD-4 L70 | PERIOD-4 L73 |
| - leg: arm sequence, then the prelude's value written last | PERIOD-16 L71 | PERIOD-8 L74 |
| condition WRPIN A: prelude, write, WRPIN A | PERIOD-4 L76 | PERIOD-4 L78 |
| condition off step: prelude, WRPIN #0, no write, WRPIN A | PERIOD-16 L77 | PERIOD-8 L79 |
| **condition trailing write (new): prelude, write, WRPIN A, other write, no WRPIN #0** | **PERIOD-4 L80** | **PERIOD-4 L81** |
| P9 (reference) in every row | PERIOD-16 | PERIOD-8 |
| P8 pad ones before the enable | 0 in every row | 0 in every row |
| D2 row (off pin, OUT high, DIRH) | FLAT-1, P8 IN 128 of 128 (L75, L82) | same row |

Prelude values: Y variant X 1, Y `$1000_0000` (PERIOD-16); X variant X 2, Y `$4000_0000` (PERIOD-8). The written value gives PERIOD-4 in both (X 1, Y `$4000_0000`).
Re-derivation (S:1894-1933): control (P9 = the prelude's period and pad 0 before the enable in all six rows) held; + leg PERIOD-4 held; - leg = the prelude's period held; arm class = the prelude's period (not PERIOD-4); D2 shown; WRPIN A row PERIOD-4; off-step row = prelude's period; **trailing-write row PERIOD-4**. So the WRITE-NOT-IN-FORCE branch is reached with all four conditions. **WRITE-NOT-IN-FORCE both variants; agrees (L92, L96).**
What the new row closes: the first read's gap (the arm row's trailing write of the other parameter could, on a chip that re-latched the other parameter, give the arm reading with no off pin involved). The trailing row, identical to the arm row except for the missing WRPIN #0, keeps the written value (PERIOD-4), so the trailing write does not undo the first write. The sub-reading line prints TRAILING-WRITE-KEPT-WRITE for both (L85, L88).
What the data now fix, and what they do not:
- The cause sits at WRPIN #0 and the write that follows it: the arm row and the trailing row differ only by that WRPIN #0, and DIR is low in both rows at the write. DIR low alone is therefore not why the write is lost; the pin being in mode 0 at the write is (the pin is in mode A with DIR low at the write in the trailing row and the write lands).
- Not separated: a write dropped at the moment it is given to a mode-0 pin, against a write accepted and then overwritten when WRPIN A re-establishes the saved X and Y. No row reads the pad between the write and WRPIN A, and the enable always follows WRPIN A. The reading is about the sequence, not about the write instant.
- The trailing write has the prelude's own value (Y variant: WXPIN 1 = the prelude's X; X variant: WYPIN `$4000_0000` = the prelude's Y), so a chip that re-latched a *different* value from a shadow is not tested; it is excluded only for this value.
- One mode (NCO frequency), one X/Y pair per variant, WRPIN #0 as the "off" step; other modes and TT/DIR combinations not run.
Reference frame: the class counts are against the prelude's and the written value's own signatures, measured in the same rows (the + and - legs), and P9 in the same capture is the period reference. A single count never decides alone.

### C, g3 25 (L98-L115)
Per set (G2 G4 G5 G6 TW): D = f - m = 19 19 19 19 20 in all 8 sets; steps (twin less row, release twin less row) = 1 / 0 in all 8; f = 450, m = 431 in each G4 row (so f - m = 19); rise samples 99 (repository), 103 (pulse), 355 (NCO); probes at gaps 2, 4, 5, 6 read 1 0 0 0 in all 8 sets (`bv09_rerun2.py`). + leg (repository AKPIN at gap 24): probe 0, f 450; - leg (RQPIN gap 4): probe 1, f 1024 (never falls). Control: K single held. Set 7 (WRPIN `$0003` to the repository pin) has D 19, steps 1/0: ACKS-AS-AKPIN.
**UNIFORM-LAG (D = 19 in sets 0..6, each set 1/0) and LOW-AT-DOCUMENTED-POLL (gap 2 reads 1; 4, 5, 6 read 0); agrees (L112, L113).**
Reference frames: (a) the poll is the cog's own TESTP, no capture frame. (b) D mixes P8's IN lane (the flag) with P9's pad lane (the marker via P11): only the uniformity across sets is claimed, because it is a difference between rows of one construction; the absolute 19 (printed as -5 against K single's frame) is not claimed. Coverage: AKPIN (repository, pulse, NCO), RDPIN (repository, NCO), WYPIN 0 and WXPIN 4 (pulse), WRPIN D[0] = 1 (repository, sub-reading). A WRPIN with D[0] = 0 is not in arm C's poll (arm D shows it acknowledging a running NCO pin).

### D, g5 3 (L117-L141)
Every row: IN high 32 of 32 before the command; IN lanes differ 0 before; pads differ 0 before; 14 P8 pad edges after. Control (NOP) and - leg (RQPIN): pads differ 0 after, fall 537 = 1024 - (480 + 7) (the sentinel for no fall). + leg (WXPIN `$C000_0001`): pads differ after 247, shift s -17, IN falls at -5; its twin 233, s -16, falls at -4: pad-compare resolution 1. Each of the three words (own `$004C`, A relative +1 `$1000_004C`, filt0 `$0080_004C`): row / twin / release twin fall -5 / -4 / -5 (steps 1/0, D2), pads differ after 0, 14 edges, probe 0. Rule (S:2261-2292): pads differ 0, at least 8 edges, D2 with 1/0, resolution 1 gives NO-PHASE-CHANGE x3. **SAME-MODE-WRPIN-NO-RESTART; agrees (L141).**
Reference frame: decision is differential, P8's pad against an untouched P9's in one capture, same routing; the -5 is the flag-lane-against-DRVH constant (the same as arm C's), printed not claimed. Scope: X = 1 and Y `$0400_0000` (a base period of one clock), so a base-counter restart has nothing to show; the reading is about Z (the accumulator's phase). Three words, one mode.

### E, g2 22 (L143-L166)

**NCO frequency verdict.** r1..r5 = `$0012_3400 $0012_3400 $0024_6800 $0024_6800 $0024_6800` (L145); i2 = 0 and i3 = 1 in every run; r1 = r2 yes, r2 = r3 no; the poll saw the rise; at least 2 pad edges to r3; D2 shown (L154). `bv09_rerun2.py`: 256 x Y mod 2^32 = `$0012_3400` and 512 x Y mod 2^32 = `$0024_6800` exactly. r1 and r2 are read about 31..37 and 47..53 clocks after the IN rise, where a live accumulator would have moved by about 34 x Y = `$2202_6AE8` (mod 2^32); r2 - r1 = 0 against 16 x Y = 268,510,016. Control: held, and **new** r1 differs from the row's preset `$C0DE_0001` (the row overwrote it) (L152). + leg (the repository instrument on NCO's read sequence: r1 = r2 = `$1234_5678`, r3 = `$9ABC_DEF0` after a WXPIN) held (L150). - leg (Y 0: r1 = r2) held (L151). **HELD-BETWEEN-RISES; agrees (L155).**
Reference frame: the values read; no clock reference in the decision; the poll places r1..r3 from the IN rise seen, and i2 = 0 / i3 = 1 bracket the events. The mechanism ("a result register loaded at the overflow") is an interpretation; the registered reading is "r1 = r2, r3 differs after a rise".

**The survival reading (arm E, printed only, L162-L166), read row by row.**
What `found` is: `rqpin lft_` at the engine's start, after that cog's own `dirl` and `wrpin #0` of P8..P11 and a wait (S:2816-2826); it is run 1's value, `*` meaning runs 2 and 3 differ from it (the printed lines carry run 1 only). What the preset is: `wrpin ##REPO_WORD_X`, `dirh`, wait, `wxpin psv_`, wait, `rqpin prb_`, `dirl`, wait (S:2828-2835): the long is written with DIR high, read back in the same mode before DIRL (`taken`), then the pin is reset again before the row's own script. The execution order is NCO, repository, NCO - leg, PWM, pulse (S:2734-2742); the print order is NCO, PWM, pulse, repository, NCO - leg (S:2790). Between rows nothing but each engine's own tail (`dirl`, `wrpin #0`, `cogstop`) and the next engine's start (`dirl`, `wrpin #0`) touches P8; the only `PINCLEAR` is after the last arm (S:732).

| Row (execution order) | found at the row's start (run 1) | predecessor's r5 (line) | equal | preset | read back | taken | r1..r5 equal the preset | row overwrote the preset |
|---|---|---|---|---|---|---|---|---|
| NCO | `$0000_0000*` | arm D's last cog, not read | not testable | `$C0DE_0001` | `$C0DE_0001` | yes | no no no no no | yes |
| repository (NCO's + leg) | `$0024_6800*` | NCO r5 `$0024_6800` (L145) | **yes** | `$C0DE_0004` | `$C0DE_0004` | yes | no no no no no | yes |
| NCO - leg | `$9ABC_DEF0*` | repository r5 `$9ABC_DEF0` (L148) | **yes** | `$C0DE_0005` | `$C0DE_0005` | yes | **yes yes yes yes yes** | **no** |
| PWM sawtooth | `$C0DE_0005*` | NCO - leg r5 `$C0DE_0005` (L149) | **yes** | `$C0DE_0002` | `$C0DE_0002` | yes | no no no no no | yes |
| pulse | `$0040_0040*` | PWM r5 `$0040_0040` (L146) | **yes** | `$C0DE_0003` | `$C0DE_0003` | yes | **yes yes** no no no | **no** |

What this shows, and the strength of each part:
1. **The preset takes.** Read back equals the preset in 5 of 5 rows, in every run (no `*` on `taken`): a WXPIN given with DIR high in repository mode sets the long and RQPIN in the same mode returns it. This run does not test the Silicon Doc's statement that WXPIN is ignored in reset in this mode, because the rig now writes with DIR high.
2. **A result register survives DIRL, WRPIN #0 and a cog restart, in 4 of 4 rows where the predecessor's final value is printed.** `found` equals the predecessor's r5 in the repository, NCO - leg, PWM and pulse rows, on four different values (`$0024_6800`, `$9ABC_DEF0`, `$C0DE_0005`, `$0040_0040`). Between that r5 (itself read after the predecessor's DIRL, in reset) and `found` lie: the predecessor's tail `dirl`/`wrpin #0`, its cog stop, the next cog's start and its `dirl`/`wrpin #0`. A coincidence of four independent values is not a reasonable reading. The PWM row's found value `$C0DE_0005` is a value no PWM event produces (it is the NCO - leg row's preset), which excludes "the PWM mode reset to a constant that happens to match". The NCO row's `found` (`$0000_0000`) cannot be tested: its predecessor, the last cog of arm D, did not read the register, and a Z at overflow of 0 for Y `$0400_0000` is plausible (64 adds of 2^26 make 2^32), so the value does not discriminate survival from a reset to 0.
3. **The preset itself survives DIRL and a change of mode, until an event.** NCO - leg row: r1..r5 all equal `$C0DE_0005`, including r4 (after the row's own DIRL) and r5 (RDPIN in reset); Y = 0 means no event can overwrite it, so the long set in repository mode (DIR high) survived: the engine's DIRL after `prb_`, the row's WRPIN to NCO frequency, WXPIN X and WYPIN 0, DIRH, and two phase WXPINs. Pulse row: r1 = r2 = `$C0DE_0003` before any pulse event, then r3 = r4 = r5 = `$0000_0000` after it. In the three rows with events (NCO, repository, PWM) the first read already differs from the preset: the first event overwrote it.
4. **The first run's stale-register defects are removed.** The first run's NCO - leg row read `$9ABC_DEF0` (the repository row's long) in all five reads; this run it reads its own preset. The pulse row, which printed `$0040_0040*` for r1, r2 (the PWM row's constant) and a `*` on r2 = r3, now prints `$C0DE_0003` for r1, r2 with no `*`: the register was set deliberately and the row agrees across its three runs.
5. **The `*` on every `found`** says runs 2 and 3 found something other than run 1's value. That is what survival predicts (a row's later runs find that row's own earlier run's r5: NCO `$0024_6800`, repository `$9ABC_DEF0`, NCO - leg `$C0DE_0005`, PWM `$0040_0040`, pulse `$0000_0000`), but the log prints run 1 only, so the prediction is not checked by a printed value.
6. **Not shown:** survival across PINCLEAR, a power cycle, a different pin, a long pause, or another mode's events; that the register is the same one RDPIN and RQPIN read in all modes (read here by RQPIN, and RDPIN in r5 in reset); that survival depends on no other cog touching the pin.
Alternatives: (i) "found" equals the previous r5 because r5 and `found` read one stored register that nothing writes between: that is the survival reading itself. (ii) A reset that restores the register from a copy kept outside the pin (a shadow) is indistinguishable here from the register simply persisting.

**Sub-reading, a phase write (L157, now meaningful).** NCO - leg row (Y 0, WXPIN `$ABCD_0001` at 96, `$1234_0001` 16 before r3): r1..r3 all equal the preset, so RQPIN did not return a phase-written Z (`$ABCD_0000`, `$1234_0000`): "RQPIN followed a phase write: no". Corroboration, indicative only: the pad was high for 16 of 16 samples between r1 and r2 and made one edge up to r3 (`pad ones r1..r2 16`, `pad edges to r3 1`), which fits the phase write having moved the live Z (the NCO output follows Z's top bit at Y = `$4000_0000`, PERIOD-4); I did not derive the edge count (two phase writes, one edge printed), so I do not rest the reading on it.
**PWM and pulse** printed, no verdict: PWM r1..r5 `$0040_0040` x5 (the event overwrote the preset, r1 = r2 = r3); pulse r1 = r2 = preset and r2 <> r3 (the pulse event wrote `$0000_0000`); each with i2 = 0 and i3 = 1 in every run.

## 4. Reference frames, per arm (what each quantity is normalized against)

| Arm | Quantity | Against | Could the reference alone produce the verdict? |
|---|---|---|---|
| K | first-high sample | XINIT CT target 424, c0 = 7 in -8..16 | no (the frame is shown, then used) |
| A | ones, edges of P8's pad | fixed 128 samples; + leg changes the count 64 to 32 on the same path; P9 same capture | no |
| B | ones, edges | the prelude's and written values' signatures in the same rows; P9 | no: the arm row and the trailing-write row differ only by WRPIN #0 |
| C lag | f less m | one marker (K single's frame), rows of one construction | uniformity: no; absolute 19: mixes two lane types, printed only |
| C poll | TESTP at 4 gaps | the cog's own clock, no capture | no |
| D | P8's pad against P9's pad | same capture, same routing, P9 untouched | no |
| E NCO | r1, r2, r3 values | 256 Y and 512 Y mod 2^32 (exact), the control's preset, the instrument leg | no |
| E survival | found, r1..r5 | the preset (a value no event of any E row produces), the predecessor's r5 | no |

## 5. Observations outside the registered classes (recorded, not fitted)
1. The result register of P8 persists across the row boundary (section 3, E). The program's header (S:452) already states it as found in the first run; this run reads it per row and across 4 transitions.
2. The `-5` acknowledge-fall constant is common to arm C and D rows (printed).
3. Arm D's "no fall" prints as 537, a sentinel.
4. Arm E pulse: after its event the register reads `$0000_0000` (r3..r5), not a registered reading.

## 6. VO rows
VO-J-139 (E), -140 (D), -141 (A), -142 (B), -143 (C) all stay OPEN until acceptance (`VERIFICATION-OPPORTUNITIES.md:192-196`). VO-J-139's bench cell says "RDPIN read at steps through a period"; the program reads at fixed distances from the poll's IN rise (stale wording, the arbiter's). VO-J-142 is answered for NCO frequency only; VO-J-143 names WRPIN, WXPIN, WYPIN, RDPIN, AKPIN: covered here except a D[0] = 0 WRPIN in arm C's poll.

## 7. EF candidates (one line each, true strength; nothing drafted or filed; each needs the arbiter's overlap check against EF-011, EF-097, EF-232, EF-012)
1. **A (VO-J-141):** on P8 in NCO frequency (`$004C`) set in reset, a second WRPIN of `$004F` or `$0041` (D[0] = 1) leaves NCO frequency in force (64 of 128 pad ones), `$004E` (D[0] = 0) switches to NCO duty (32 of 128) and an AKPIN leaves it; the same `$004F` to a running pin leaves it; 3 runs, X 1, Y `$4000_0000`, one board, other D[0] = 1 words not run.
2. **B (VO-J-142):** on P8 after WRPIN of NCO frequency with X and Y in reset, then WRPIN #0, a WYPIN `$4000_0000` (Y variant) or a WXPIN 1 (X variant) given with DIR low is not in force after WRPIN of NCO frequency and the other parameter's rewrite (the pad reads the prelude's period, PERIOD-16 / PERIOD-8, not PERIOD-4); the same sequence without WRPIN #0 keeps the write (PERIOD-4), so DIR low alone does not lose a write; 3 runs; whether the write is dropped at the write or overwritten at WRPIN A is not separated.
3. **C poll (VO-J-143):** after an AKPIN, RDPIN, WYPIN or WXPIN to a smart pin whose IN is high (repository, pulse, NCO frequency), a TESTP started 2 clocks after the acknowledge reads IN high and one started 4, 5 or 6 clocks after reads it low, in all seven sets, 3 runs (WRPIN D[0] = 1 in repository mode behaves as AKPIN); cog-side reads.
4. **C lag (VO-J-143):** the streamer's first low sample of P8's IN follows the acknowledge's target by a constant (sample 450 for target 448; twin +1, release twin 0) for AKPIN, RDPIN, WYPIN and WXPIN in repository, pulse and NCO modes; the absolute offset is in the capture's frame, printed not claimed.
5. **D (VO-J-140):** a WRPIN of P8's own word, of the same mode with A relative +1, or with filt0, to a running NCO frequency pin (X 1, Y `$0400_0000`) leaves its pad identical to an untouched P9's (0 of about 450 samples differ), acknowledges it, and does not stop it (14 edges), where a phase write in the same slot moves the pad by 16 clocks; X 1 only, a base-counter restart is not observable.
6. **E NCO (VO-J-139):** on NCO frequency with X 1 and Y `$0100_1234`, RQPIN returned `$0012_3400` (256 Y mod 2^32) twice, 16 clocks apart and 31..37 and 47..53 clocks after the IN rise, then `$0024_6800` (512 Y) after the next rise, and the same value again after DIRL; not the running accumulator; 3 runs, one X and Y.
7. **E survival (VO-J-139, outside its registered classes):** P8's result register kept its value across the previous row's DIRL and WRPIN #0, a cog stop and the next cog's DIRL and WRPIN #0 in 4 of 4 rows whose predecessor's value was read (four distinct values), and a long set by WXPIN with DIR high in repository mode (read back in that mode) survived DIRL and a WRPIN to NCO frequency and to pulse until an event (r1..r5 of the Y 0 NCO row all equal; r1, r2 of the pulse row equal); not tested across PINCLEAR or a power cycle.

## 8. Not sure, or not checked
- The `found` lines print run 1 only; runs 2 and 3 are inferred, not read (section 3, E point 5).
- The NCO - leg row's phase-write corroboration (pad edges 1) is not derived.
- I did not rebuild the binary (size and mtime only), did not read the engine instruction by instruction beyond the preset block and the structure, and did not check that the three runs of each row agree beyond the program's `*` marks (none on any A to D row).
- Board, revision, N = 1 and "nothing attached" are from the dispatch.

## 9. Scripts
`/tmp/claude-1000/s/525132025012/scratchpad/r2e/bv09_rerun2.py` (`python3 -I bv09_rerun2.py <log>`): integrity (title, closing, END, `[CUT]`, monotone timestamps), every A and B signature class against the program's rule, the A and B verdict rules including the new trailing-write rows, C's D rows, steps, probes and f - m, D's readings, E's 256 Y and 512 Y, the survival table and the found-against-predecessor check. `/tmp/claude-1000/s/525132025012/scratchpad/r2e/logdiff.py` (the first-run-against-re-run line diff for the same-program lines).
