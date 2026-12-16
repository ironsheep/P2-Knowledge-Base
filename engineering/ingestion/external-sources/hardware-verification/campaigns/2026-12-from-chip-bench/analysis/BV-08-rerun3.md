# BV-08 output-mode-timing, re-run 3 (the diagnostic run reached END): first-reader analysis (2026-12-15)

First reader of the re-run. This is the first BV-08 log with arm data: the run of 2026-12-15 16:03 never reported an engine and the run of 18:11 stopped after the first engine (`BV-08-rerun2.md`). Verdicts are re-derived from the raw printed values against the pre-registered contract (header, ARM TABLE, rig-review rounds 4-7); the printed VERDICT lines were read last. Nothing is filed, staged or committed.

- Log (`L<n>` = file line): `bench/logs/headless_261215-213844.log`, 225 lines.
- Program `tests/test-bv-08-output-mode-timing.spin2`: not in `git status` (clean against HEAD `61058d90`). Build `bench/build/test-bv-08-output-mode-timing.bin` is 38,379 bytes (`ls -l`), the figure in `bench/run-summary.md` (run of 21:37) and in rig-review rounds 5 and 7. No binary hash in the log (not checked).
- Board: one board, P2 Edge, Rev C, as in the earlier reads (N = 1). Pins: P4..P7 only (section 12).
- Scripts, in the scratchpad (`python3 -I`): `/tmp/claude-1000/s/525132025012/scratchpad/r3/check_bv08.py <log>` (integrity; the DIAG dumps; an independent decode of capBuf's first 32 bytes; every arm re-derived from the printed values).

## 0. Log integrity

| Check | Value |
|---|---|
| `--- end of report` | 1 (L220): `199 lines above` |
| Lines counted (title L21 to last program line L219) | 199 = claimed (script) |
| `=== END ===` | present (L221), detected (L222) |
| `[CUT]`, `ENGINE HANG`, `RIG FAIL` | 0, 0, 0 |
| Timestamps | none out of order; 10.4 s from the download to END (limit 60 s; the header's estimate was under 10 s for the run) |
| Download | completed (L18) |
| Build size | 38,379 bytes = run-summary and rig-review |
| Coverage (L205-L213) | all rows 798 of 798, engine runs 2,394; per arm rows run = planned, all 3 runs agreed in every row, late action 0, capture not run out 0, marker off 0 |

## 1. What the single change established

**The change** (rig-review rounds 5-7, header item 7): the engine reads its parameter block through a register pointer (`mov p_, ptra` / `add p_, #BK_MODE * 4` / `setq #IN_N - 1` / `rdlong b_mode, p_`, the form of BV-09 and BV-15) in place of `rdlong b_mode, ptra[BK_MODE]`; it also writes the WRFAST pointer register `b_addr` to the result block after the capture (BK_PTR), and `blk` is one long longer. Cog 0 prints the pointer and capBuf evidence before the hub dump. The round-4 run (`headless_261215-181109.log`) ended with hub `$00..$47` overwritten by capture-shaped data (clkfreq and clkmode read `$EEEE_EEEE`) and nothing printed after the first engine.

**What this run shows (script, from the printed values).**

| Evidence (printed) | Value | Reads as |
|---|---|---|
| First engine: done flag, stage | done 1, stage 4 (both reads, L45 and L46) | the engine ran through to its last stage |
| `capBuf` / `blk[BK_ADDR]` sent / WRFAST pointer register as the engine saw it (L47) | `$0002_94E0` / `$0002_94E0` / `$0002_94E0`; not `$DEAD_BEEF` | the pointer is the buffer's address, not 0 |
| capBuf bytes that differ from the FILL byte `$A5` (L48) | 256 of 256 | the whole 256-byte capture was written to capBuf |
| capBuf first eight longs | `$0000_0000 x4, $C000_0000, $CCCC_CCCC x3` | decoded independently (low nibble first, lane n = P(4 + n)): samples 0..38 all low, lanes 2 and 3 first high at sample **39**, lanes 0 and 1 low through sample 63; arm K's rows print marker sample 39: they agree |
| Hub `$00..$7C` before the first engine, after it, and after all 2,394 engine runs (L25-L28, L49-L53, L215-L218) | the same three dumps, `$00..$3C` all zero, clkmode `$0100_09FB` at `$40`, clkfreq `$0BEB_C200` at `$44` | no overwrite, at the first engine or at the end |
| CT clocks across `waitms(1)` and `waitus(1000)` (L30, L54, L219) | 200,144 and 200,144 each time | the time base is intact (200,000 + 144; the same 144 in all three, not explained, immaterial: every wait and clock count in this program is on CT) |
| Run | 798 of 798 rows, 2,394 engine runs, no hang | the arms ran to the end |

**Reading, against the discrimination table as amended in round 6.** The row "pointer = capBuf, about 256 bytes differ, hub clean" is the one that holds. By the addendum it proves THIS EDIT cured the overwrite, not the read form alone: the edit also moves every later hub access in the engine by 4 clocks of slot alignment (two added instructions before the read), adds one hub write (the pointer, after the capture and after XSTOP), and makes `blk` one long longer. The rows for pointer 0, pointer `$DEAD_BEEF`, capBuf all FILL and hub overwritten did not occur.

**What is not established.** (1) Which of the co-changes cured it: the read form, the 4 clocks, or the post-capture write (the program was run once; the round-6 addendum names the separating repeat: the old form with a 4-clock delay, or the reverse). (2) The cause of the round-4 overwrite: the pointer was not printed in that run (the round-4 diagnostics could not show it), so "pointer 0 then" is an inference from where the data landed, not an observation. (3) Whether the cure holds on another board or another load: one run, one board. (4) BV-11's and BV-12's results, which the header says to read with this one: not read here. The old failing form is not a documented E1 case as the KB states E1 (it needs an ALTx/AUGx between the SETQ and the transfer or a pointer step; neither is present in the old form as read from the source), so no erratum is cited for it.

Everything below reads the arms as normal arms; arm K gates them.

## 2. Summary

| Arm | Verdict (re-derived) | Printed agrees | VOID | VO row |
|---|---|---|---|---|
| K capture control | held (K1 at rel 64 + d, d = 0..3; K2 marker one sample later, lanes still at 64) | yes | no | gate |
| W pulse, X = 3, 4, 5, 7, 12 | SYNCED each | yes | no | VO-J-096 |
| W transition, X = 3, 4, 5, 7, 12 | SYNCED each | yes | no | VO-J-096 |
| N, X = 1, 2, 4, 16 | WAITS-FOR-ADD each (with the limit in section 5) | yes | no | VO-J-133 |
| I pulse/cycle, transition, NCO frequency, sawtooth (both sets) | AHEAD each (lag 5, 5, 1, 5) | yes | no | VO-J-134 |
| G transition (g5 11) | FINISHES-PERIOD | yes | no | VO-J-136 |
| G pulse/cycle (g5 11) | FINISHES-PERIOD | yes | no | VO-J-136 |
| G NCO frequency (g5 6) | FINISHES-PERIOD | yes | no | VO-J-135 |
| Z NCO frequency | KEPT | yes | no | VO-J-137 |
| Z NCO duty | KEPT (against SD:4031) | yes | no | VO-J-137 |
| P transition RQPIN after a train | FIXED-VALUE (`$0000_0001`) | yes | no | VO-J-138 |
| S frame 0, Y = 0 | GOES-HIGH (3 highs counted) | yes | no | VO-J-093 |

VOID list for this log: none. Every leg and control line says held, and my own recomputation of each leg's condition from the printed values agrees.

## 3. Arm K, the capture control (L44-L65)

Raw: rows d = 0..3: marker sample 39, lane 3 on sample 39, lanes 0 and 1 at rel `64, 65, 66, 67`, one edge on each lane, direct reads after the capture `111`. Release row (capture one clock earlier): marker sample 40, lane 3 on 40, lanes 0 and 1 at rel 64. Filtered row: marker 39, lane 3 on sample 103, lanes 0 and 1 at rel 64 and 67.
Re-derived: K1 holds (rel = 64 + d on lanes 0 and 1, lane 3 on the marker, direct reads 1, one edge per lane); K2 holds (marker one sample later, lanes at 64); the filtered row's lane 1 is 3 samples after lane 0 and lane 3 is on lane 0's sample (103 = 39 + 64), as arm I's control needs. Agrees (L62-L65). The marker sample 39 is also the one an independent decode of capBuf gives (section 1).
Reference frame: rel is DRVH-equivalent clocks after the marker's target; arm K calibrates a plain DRVH of P4 only. The frames of WYPIN, WXPIN and DIRL against DRVH's are not measured; the arms below read patterns across a sweep where a class needs more than a clock count (the header says so).

## 4. Arm W, where a train starts against its base period (VO-J-096; L67-L103)

Raw: DIRH (DRVL) at rel 64, WYPIN Y = 1 at rel 128 + o, o = 0..2X - 1; R(o) = rel of the pad's first rise.

| Mode, X | R(o) | Lead R - (128 + o) | Grid phase (R(0) - 64) mod X |
|---|---|---|---|
| pulse and transition, 3 | 131 131 131 134 134 134 | 1..3 | 1 |
| pulse and transition, 4 | 129 133 133 133 133 137 137 137 | 1..4 | 1 |
| pulse and transition, 5 | 130 130 135 135 135 135 135 140 140 140 | 1..5 | 1 |
| pulse and transition, 7 | 135 x7, 142 x7 | 1..7 | 1 |
| pulse and transition, 12 | 137 x9, 149 x12, 161 x3 | 1..12 | 1 |

The pulse and transition R lists are identical for every X. Every triple's twin and release-twin steps read 1/0 (all 10 rows of every mode and X); the Y = 0 rows (X = 12, o = 0) have no pad edge and no IN edge in either mode; the D2 rows (Y = 1, same X and o) rose at 137.
Re-derived: for each (mode, X), R(o + X) = R(o) + X for o < X, R never falls, and every R is on one residue mod X: SYNCED (the FROM-WYPIN class needs R(o + 1) - R(o) = 1, which no row shows). The train starts on rel = 65 + nX, a grid of period X anchored one clock after the DIRH, whatever the WYPIN's own clock: a WYPIN at rel t starts the train at the first grid point after t, 1 to X clocks later. Agrees (L94-L103). + leg and - leg held (L90, L91).
Reference frame: the class is a pattern (R(o) against o), so a constant offset of the WYPIN's frame against DRVH's moves every R and the leads together, not the pattern; the lead range 1..X carries that offset (the smallest lead, 1, would be 1 + c). Alternatives (header): VO-J-096's own base period 100 not run; a WYPIN during a running train; pulse with X[31..16] > 0; Y above 1.

## 5. Arm N, does the pad show a set Z[31] before the first add? (VO-J-133; L105-L118)

Raw: for X = 1, 2, 4, 16: N7 (phase `$7FFF`, Y `$0001_0000`) R = 65, steps 1/0; N8 (phase `$8000`, Y 1) R = 65, steps 1/0; N8's pad at sample 0 (row, twin, release) 0/0/0; N0 (phase 0) no pad edge; no IN in any row. a(X) = R(N7) - 64 = 1 for every X; a(X) - a(1) = 0. + leg: N7 rises at every X; - leg: N0 has no edge, D2 N7 rose.
Re-derived: R(N8) = R(N7) with both triples stepping 1/0: WAITS-FOR-ADD at each X. Agrees (L115-L118).
**Limit, from the same numbers.** The first add comes 1 clock after the DIRH at every base period from 1 to 16, which is as early as any pad edge appears in the whole program (arm W's smallest lead is also 1). BEFORE-ADD would need N8's pad to rise before N7's, i.e. before rel 65, which is the clock the reset ends; the condition for separating "the pad shows Z[31] only from the first add" from "the pad shows Z[31] from the end of reset" (an add later than the reset's end) did not arise at any X. So the class is correct by the rule and the rig could not have printed BEFORE-ADD here; the first add's clock is the finding (a(X) = 1, independent of X), and the arm does not say whether the pad would show a set Z[31] earlier if an add came later.

## 6. Arm I, IN against the pad edge another pin sees (VO-J-134; L120-L136)

Raw (F = rel of IN's first rise, P = the pad's paired edge on P5, lag = P - F): pulse/cycle F 132 P 137 lag 5; transition F 128 P 133 lag 5; NCO frequency F 136 P 137 lag 1; sawtooth, WYPIN at 132: F 140 P 145 lag 5; WYPIN at 140: F 140 P 145 lag 5. Steps F 1/0 and P 1/0 in every set; IN edges and pad edges as D2 needs. Filtered row: lag 8, 8, 4, 8, 8, so the filtered lag less the row's lag is 3 in all five sets (EF-095). P7's P equals P5's P in the row, the twin and the release twin in every set (P7 less P5 = 0/0/0). Arm K's filtered row: lane 1 3 after lane 0, lane 3 on lane 0.
Re-derived (script): lag = P - F equals the printed lag in each set; every lag > 0: AHEAD for each mode; the sawtooth's two sets have equal lags (5, 5) under 8. Agrees (L132-L135). + leg and - leg held (L128, L129).
Cross-check from arm P (a different row, no leg or class): a transition train at X = 4 started by a WYPIN at rel 128 has pad edges at 129, 133, 137 (Y = 3) and 129, 133, 137, 141 (Y = 4); IN's first rise is at 132 and 136: 5 clocks before the last pad edge in both, and 5 before the last edge in arm I's Y = 2 (133). So the lag is 5 for Y = 2, 3 and 4.
Reference frame: F is IN as the capture samples it (a smart pin's flag path, lane 0); P is the pad as P5 reads it (a read-state path). The legs calibrate pad reader against pad reader (P7 against P5) and the filter's 3-clock shift; no leg and no source gives the clocks from a smart pin's event to its IN reaching the capture against a read state's (the header says so). So AHEAD is "IN, as sampled, before the pad, as read by P5". The lags differ by mode (5, 5, 1, 5), which no single constant offset of the flag path against the read path explains, but an offset of up to the smallest lag (1 clock) is not excluded for any mode, and for the NCO row (lag 1) the whole verdict could be that offset.

## 7. Arm G, when a new base period takes effect (VO-J-135, VO-J-136; L138-L163)

Raw: T (transition, X 8 to 2, Y = 24) E(w), w = 0..8: `223 229 229 229 229 229 229 229 229`, steps `6 0 0 0 0 0 0 0`; P (pulse/cycle, X 8 to 2, Y = 12): `201 207 207 207 207 207 207 207 207`, steps `6 0 0 0 0 0 0 0`; N (NCO frequency, X 16 to 8, phase 0, Y `$8000_0000`), w = 0..31: E = 321 at every w; E2 - E = 8 at every w; phase (E(0) - 64) mod 8 = 1. Steps twin/release 1/0 on every row of T, P and on E and E2 of N. + legs: T no-WXPIN row has exactly 24 pad edges, 8 apart; P no-WXPIN row has 2 pad edges (high for 96); N with Y = 0 and WXPIN phase `$8000` rises. - legs: Y = 0 with a WXPIN: no pad edge in T and P; N phase 0: none; D2 rows rose. Controls held.
Re-derived: T and P: of eight steps, one is 6 (= 8 - 2) and seven are 0: FINISHES-PERIOD (RESTARTS-AT-WXPIN would need seven 1s and one -1). N: E the same at all 32 w and E2 - E = 8: FINISHES-PERIOD. Agrees (L160-L162).
Reference frame: T and P read the pattern of steps over w, N the constancy of E; none depends on a WXPIN frame offset or the pad's lag. For N, E constant across w says the new grid does not move with the WXPIN's clock; E2 - E = 8 says the new period is in force at E (so the WXPIN did act, within the 97 clocks the arm waits).
Alternative: "the new grid is set by the old one" (the class text) is a statement about phase; it does not say the old period's counter value is kept, only that the grid phase is unaffected by the WXPIN clock.

## 8. Arm Z, does a running NCO pin's Z[31:16] survive DIRL? (VO-J-137; L165-L178)

Raw (frequency and duty alike): E(dl), dl = 0..31 (IN's first rise at or after rel 288): `316` for dl = 0..15, `300` for dl = 16..31; FRESH E = 316, PRESET E = 300, NEG (Y = 0) IN edges 0; steps twin/release 1/0 on all 32 M rows and on the references; the first 3 pad edges spaced 16 in 96 of 96 M rows; PRESET's pad at sample 0 low; D2 (3 or more first-run pad edges in every M row) arose.
Re-derived (script): every E is E(PRESET) or E(FRESH); E(dl + 16) differs from E(dl) for every dl < 16; E changes exactly twice around the sweep (cyclic count 2); + leg E(PRESET) < E(FRESH) (300 < 316; the 16-clock difference is one add of X = 16); - leg NEG has no IN. KEPT for both modes; ZEROED would need every E = 316. Agrees (L176, L177). For duty this contradicts SD:4031 (Z is set to zero in reset); for frequency SD:4014 is silent on Z[31:16].
Reference frame: no lag or DIRL frame enters the class (the header's construction); the two-block shape is set by the Z cycle (32 clocks) against one DIRL sweep of 32 clocks, so a Z reset by DIRL would have made all 32 rows read 316.
Alternatives (header): ZEROED does not separate a Z cleared by DIRL from a Z[31:16] reloaded from X[31..16] (0 in every M row); here KEPT, so that does not arise. A base-period counter kept over DIRL would give other E values (none seen). One phase, one base period, one Y.

## 9. Arm P, RQPIN and RDPIN after a transition train (VO-J-138; L180-L190)

Raw: transition X 4, DIRH at 64, WYPIN at 128. Y = 3: Z1 = Z2 = Z3 = `$0000_0001`, C 000, IN1 1, pad 1, IN2 0, 3 pad edges from 129, IN rose once at 132. Y = 4: Z1 = Z2 = Z3 = `$0000_0001`, C 000, IN1 1, pad 0, IN2 0, 4 pad edges from 129, IN at 136. No WYPIN: Z1 = Z2 = Z3 = `$0000_0001`, IN1 0, no edges. Gap row (Y = 3, RDPIN first): the same Z values, IN1 0.
Re-derived: Z1 after Y = 3 equals Z1 after Y = 4 (`$1`); bit 0 is 1 after both while the pad reads 1 and 0: FOLLOWS-LEVEL refuted, FIXED-VALUE. The same `$0000_0001` is read with no train. + leg: RDPIN acknowledges (IN2 = 0 in Y = 3 and Y = 4); - leg: RQPIN does not (IN1 = 1 in both); D2: the gap row's RDPIN at the same 4-clock gap reads IN1 = 0. Controls (3 and 4 pad edges, pad high and low, IN one rise) held. Agrees (L189).
Alternatives (header): Z during a train, other counts, pulse/cycle's Z, what the C flag means (C = 0 in all three reads).

## 10. Arm S, frame 0 with Y = 0 (VO-J-093; L192-L203)

Raw: P7 counts P4's pad highs from rel 64 to its read at rel 204,800; P4 started at rel 128. S81 (frame 8, Y 1): 25,584 highs, 12,790 frame ends; S80 (frame 8, Y 0): 0 highs; S00 (frame 0, Y 0): 3 highs, 3 frame ends; S01 (frame 0, Y 1): 7 highs, 3 frame ends.
Re-derived: + leg S81 25,584 in 25,576..25,600 (frame 8 clocks, one high base period per frame, 204,672 / 8 = 25,584); - leg S80 = 0; control S00 and S01 saw 3 frame ends (EF-100: frame 0 acts as 65,536 base periods, 204,672 / 65,536 = 3.1); D2 (S00 saw at least 2 frame ends) holds. S00 counted 3 highs: GOES-HIGH. Agrees (L201).
Alternatives and limits: the count holds no time (where in the frame a high falls is not measured), so 3 highs in 3 frames (one per frame) cannot be told from a start-up burst of 3; Y above 1, PWM triangle, a WXPIN with a new frame mid-frame are not run. S01 counted 7 (frame 0, Y = 1) against 3 frames: a sub-reading, printed only, not explained.

## 11. Errata

For each instruction the arms rely on, against `p2kbArchSiliconErrata` E1-E7 and the ledger:

| Instruction | Reading |
|---|---|
| `WRPIN`, `WXPIN`, `WYPIN`, `AKPIN`, `RQPIN`, `RDPIN`, `DIRH`/`DIRL`, `DRVH`/`DRVL`, `TESTP`, `WAITCT1` | smart-pin modes %00100, %00101, %00110, %00111, %01001, %01111 only; E6 is the DAC-noise mode (%00001) and does not apply; no other erratum names these |
| `WRFAST #0` (the capture) + the post-capture `WRLONG`s | E7 covers a no-wait RDFAST (and its later hub instruction); no RDFAST in the file (grep); the WRFAST is the waiting form |
| `SETQ #IN_N - 1` + `RDLONG` register-pointer block read | E1 needs an ALTx/AUGS/AUGD between or a pointer step: none; the SETQ is directly before the RDLONG |
| `GETCT` | without WC only (grep: none with WC, no GETMS/GETSEC): E3 does not apply |
| `COGINIT` per engine run | EF-149 and EF-216 (flags survive a restart): the engine's results do not read XFI, XRO, XMT, SE or PAT; BV-09's fresh-state preamble (`xstop`, `setxfrq`, polls) is not in this engine (rig-review round 5 M3) |

No arm runs inside a documented erratum window.

## 12. Pins

The program touches P4..P7 only; the printed PINS line says so (L23); no `P<n>` with n >= 8 appears anywhere in the log; the rig-review rounds 4, 5 and 7 grep the source (no P0-P3, no P32 and up, no INB). The P0-P2 wire is not touched and reaches no pin the program drives or reads. No result is read on an unexpected pin: none is VOID on that ground.

## 13. Unexplained observations (recorded, not chased)

1. Arm G N, the printed sub-reading "old period before the WXPIN's target in 0 of 96 rows" (L144), against 27 of 27 for T and P; the NCO's old pad edges (3 or more spaced 16) before the WXPIN were not seen by that sub-reading. It gates nothing, and the class does not need it.
2. Arm S: S00's 3 highs with Y = 0 and S01's 7 highs (section 10).
3. `waitms(1)` and `waitus(1000)` both read 200,144 CT clocks (144 over 200,000); the fixed 100 ms CT wait reads 89 ms between the host's stamps (L28 and L29), against 96-97 ms in the other logs (rig-review round 4). Not explained; immaterial to the classes, which count CT.
4. The pad edge of the NCO and the transition modes' IN lead (section 6): the lags 5, 5, 1, 5 differ by mode; nothing here explains why.

## 14. Not checked

- Which co-change cured the hub overwrite; the pointer in the round-4 run; BV-11's and BV-12's results.
- A second run, a second board; the binary hash (none in the log). Operator facts from the dispatch.
- Arm I's flag path against the read path (no leg measures it); arm W's WYPIN frame against DRVH's; VO-J-096's own base period of 100.
- Arm N when the first add comes later than the reset's end; arm S where in the frame the highs fall.
- Process: no gate run; this file and the scratchpad script only.

## 15. Result table

| Arm | Re-derived verdict | VOID | Same as the printed verdict? |
|---|---|---|---|
| K | held | no | yes |
| W pulse X = 3, 4, 5, 7, 12 | SYNCED (each) | no | yes |
| W transition X = 3, 4, 5, 7, 12 | SYNCED (each) | no | yes |
| N X = 1, 2, 4, 16 | WAITS-FOR-ADD (each; BEFORE-ADD could not arise) | no | yes |
| I pulse/cycle | AHEAD (lag 5) | no | yes |
| I transition | AHEAD (lag 5) | no | yes |
| I NCO frequency | AHEAD (lag 1) | no | yes |
| I sawtooth, both sets | AHEAD (lag 5, 5) | no | yes |
| G transition | FINISHES-PERIOD | no | yes |
| G pulse/cycle | FINISHES-PERIOD | no | yes |
| G NCO frequency | FINISHES-PERIOD | no | yes |
| Z NCO frequency | KEPT | no | yes |
| Z NCO duty | KEPT | no | yes |
| P | FIXED-VALUE (`$0000_0001`) | no | yes |
| S | GOES-HIGH (3 highs) | no | yes |
| DIAG: the hub overwrite | did not recur with this edit | no | n/a (diagnostic, no printed verdict) |

## 16. EF candidates (one-line claims; none filed)

Strength for every line: one board (P2 Edge, Rev C), one run of 2026-12-15 21:38, three fresh-cog runs per row all agreeing, twin and release steps 1/0 where the arm needs them, bare board on P4..P7, 200 MHz. None is a claim about the round-4 overwrite.

1. **W.** "A pulse/cycle or transition pin (X = 3, 4, 5, 7, 12; Y = 1) started by DIRH (DRVL) at rel 64 begins its train on the grid rel = 65 + nX, in both modes alike: a WYPIN at rel 128 + o starts the train at the first grid point after it (1 to X clocks later, 10 of 10 cases SYNCED, steps 1/0); the pulse/cycle counter runs from the end of reset as the transition counter does (SD:3991 for transition; SD:3972 is silent for pulse/cycle)." The lead carries the WYPIN's unmeasured frame against DRVH's.
2. **N.** "The first add of an NCO frequency pin comes 1 clock after DIRH (DRVL) at base periods 1, 2, 4 and 16 alike; a phase of `$8000` written in reset (pad low in reset) rises at the same clock as a `$7FFF` phase plus one add." The arm could not separate 'only from the first add' from 'from the end of reset' because the first add is at the end of reset.
3. **I.** "The IN flag of a pulse/cycle, transition and sawtooth pin rises 5 clocks before the pad edge another pin reads, and the NCO frequency pin's IN 1 clock before (transition: 5 for trains of Y = 2, 3 and 4; filtered reader +3, EF-095)." The flag path is not calibrated against the read path.
4. **G.** "A WXPIN written to a running transition or pulse/cycle pin (X 8 to 2) lets the base period under way finish on the old grid (one step of 6 in nine consecutive WXPIN clocks); a running NCO frequency pin (X 16 to 8) shows the same pad-edge clock for 32 consecutive WXPIN clocks, with the new period (8) in force at the first edge read." 27 rows per mode and 96 for the NCO.
5. **Z.** "DIRL on a running NCO frequency or duty pin (X 16, Y `$8000_0000`, phase 0) keeps Z[31:16]: the first IN rise after DIRH follows the add phase at the DIRL (16 consecutive DIRL clocks read E = 300, the other 16 read E = 316 in both modes; a fresh pin 316, a preset phase `$8000` 300); for duty this is against SD:4031 (Z set to zero in reset), for frequency SD:4014 is silent on Z[31:16]." Candidate for the corrections register; one X, one Y, one phase.
6. **P.** "RQPIN and RDPIN of a transition pin (X = 4) return `$0000_0001` with C = 0 after a Y = 3 train (pad ends high), after a Y = 4 train (pad ends low) and with no train at all; RQPIN leaves IN set and RDPIN clears it."
7. **S.** "A sawtooth pin with a frame count of 0, Y = 0 and base period 1 produced 3 highs counted by a neighbouring totalizer over 204,800 clocks (3 frame ends of 65,536 clocks), against none with frame 8 and Y = 0; the count holds no time." Against SD:4065 ("a zero will always output a low") if the highs are the pad's; start-up bursts are not excluded.
