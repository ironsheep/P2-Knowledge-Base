# BV-08 output-mode-timing, re-run 3 (diagnostic run): second read

Second, independent reader. I did not open any `*-rerun3.md` file. I read the header contract, `rig-review/BV-08.md` by grep only, and the form of `BV-08-rerun2.md`. Source `tests/test-bv-08-output-mode-timing.spin2` at HEAD 61058d90. Log `bench/logs/headless_261215-213844.log`. Verdicts re-derived from the raw printed values by `check08.py` (scratchpad, `python3 -I`).

## 1. Log integrity and the diagnostic

| Check | Result |
|---|---|
| `--- end of report: N` against my count (title `=== BV-08` to the line before the end line) | 199 counted, 199 claimed: match |
| `=== END ===` present | yes |
| `[CUT]`, `ENGINE HANG`, `RIG FAIL` | none, none, none |
| FAILED | 1 text hit: the pre-registration line "K capture control: held ... \| FAILED". No leg or control failed; 29 lines end `-- held` |
| Coverage | rows 6, 374, 28, 20, 156, 206, 4, 4 = 798 of 798; engine runs 2394 = 3 x 798; rows with all three runs agreeing 798; late, not run out, marker off all 0 |
| Build size | `bench/build/test-bv-08-output-mode-timing.bin` 38,379 bytes; `run-summary.md:404` says 38,379 |
| Pins | P4..P7 only (a PINS line says so). No pin at P32 or above; the wire on P0..P2 untouched |

The one change of this run (the block read through a register pointer). Re-run 2's failure was a capture stream written from hub `$00` and no output after the first engine. Here:

- DIAG hub `$00` and `$20` rows are all zero at the start, after the first engine and at the end; the `$40` and `$60` rows are identical across the three dumps (clkmode `$0100_09FB`, clkfreq `$0BEB_C200` = 200,000,000).
- The first engine reached stage 4 and its done flag. `capBuf` `$0002_94E0`, the address sent `$0002_94E0` and the WRFAST pointer register as the engine saw it `$0002_94E0`: equal (it is not `$DEAD_BEEF` and not 0).
- capBuf differs from the fill byte in 256 of 256 bytes, and its first eight longs are consistent with arm K: 16 zero bytes (samples 0..31, all lanes low), then `$C000_0000` (sample 39 is the high nibble `$C` of byte 19: lanes 2 and 3 high = the marker, which K prints at sample 39) and `$CCCC_CCCC` (the marker held).
- The run went on through all eight arms and printed 798 rows' worth of verdicts.

So the edit cured the hub overwrite, and the pointer was right. As the header says, this does not separate the read form from the move of the engine's hub-slot alignment by four clocks; both rode in one edit. Nothing here tests that.

## 2. Errata and ledger check (timed instructions)

- E7 (no-wait RDFAST window): the engine's only FIFO start is `wrfast #0, b_addr` (blocking; source line 3447), with no hub instruction inside the timed section (the stage and result writes are before or after it). E7 also found a no-wait WRFAST releases nothing. Not engaged.
- E3 (GETCT WC): the engine uses GETCT without WC before each WAITCT1. Not engaged.
- E6 (DAC-noise mode with OUT): no pin runs `%00001`. E4 and E5 (Goertzel): not used.
- No KB erratum (E1 to E7) covers DRVL, DIRH, DIRL, WRPIN, WXPIN, WYPIN, RQPIN, RDPIN, AKPIN, TESTP or XINIT. The ledger entries the arms lean on (EF-010, 011, 013, 095, 098, 100, 105, 232, 235, 247) are timing findings, not errata.

## 3. Arms

Normalization first: `rel` = a lane's edge sample less the marker's sample in the same capture, one sample per clock (EF-095). Arm K shows a plain DRVH at marker + 64 + d reads `rel` = 64 + d on lanes 0 and 1 exactly, so `rel` is "DRVH-equivalent clocks after the marker's target". Twin and release steps (1 and 0) check the edge follows the pin's own timeline and not the capture.

### K, capture control

d = 0..3: marker sample 39, lane 3 on 39, lanes 0 and 1 at rel 64, 65, 66, 67, one edge each. Release row: marker 40, rel 64. Filtered row: lane 1 at rel 67 (3 after lane 0), lane 3 (P7 reading P4) at 103 = 39 + 64 = lane 0's. K1 and K2 hold. Class held, same as printed.

### W, VO-J-096 (where a train starts against its base period)

For all ten rows (pulse and transition, X = 3, 4, 5, 7, 12; 2X offsets each) I tested my own definitions on the printed R(o): R(o) all equal mod X, R(o + X) = R(o) + X for o < X, R never falls: true. FROM-WYPIN (R(o+1) - R(o) = 1 for all o): false. The lead R(o) - (128 + o) is 1..X in every row (as printed). The phase (R(0) - 64) mod X is 1 for every X and both modes: the grid points are at 65 + nX after the DIRH. Every step prints 1/0. Class SYNCED for all ten, same as printed. The - leg (Y = 0) has no pad edge and no IN edge; its D2 row rose.

### N, g2-20 (does the pad show a set Z[31] before the first add)

X = 1, 2, 4, 16: N7 (phase `$7FFF`, one add sets Z[31]) rose at rel 65; N8 (phase `$8000`, Z[31] set from the WXPIN) rose at rel 65; N0 had no pad edge; steps 1/0 on both triples; N8's pad low at sample 0; no IN edge. a(X) = R(N7) - 64 = 1 for every X. My class WAITS-FOR-ADD (R(N8) = R(N7)), same as printed.

What it can and cannot tell: the first add falls one clock after the DIRH at every X, and that is also the earliest the pad rises. BEFORE-ADD would show as R(N8) < 65, that is a rise at 64 or earlier, with no pipeline from the DIRH to the pad. So the arm excludes "the pad shows Z[31] at the DIRH clock itself". It does not separate "the pad waits for the first add" from "the pad is a register one clock behind the DIRH" (both give 65). The hint's wording, "output is registered", is not contradicted.

### I, g2-21 (IN against the pad edge another pin sees)

| Mode | F (IN rise) | P (pad edge, P5) | lag P - F | Filtered row lag less row lag | P7 less P5 (row, twin, release) |
|---|---|---|---|---|---|
| pulse/cycle | 132 | 137 | 5 | 8 - 5 = 3 | 0, 0, 0 |
| transition | 128 | 133 | 5 | 3 | 0, 0, 0 |
| NCO frequency | 136 | 137 | 1 | 4 - 1 = 3 | 0, 0, 0 |
| sawtooth (WYPIN 132) | 140 | 145 | 5 | 3 | 0, 0, 0 |
| sawtooth (WYPIN 140) | 140 | 145 | 5 | 3 | 0, 0, 0 |

Every F and P step prints 1/0. All five lags are positive: AHEAD, same as printed. The sawtooth's two lags are equal (5, 5) and under 8. The filtered-row +3 (filt0) and the P7 = P5 legs hold. Cross-check from arm P: IN rose at rel 132 after Y = 3 and at 136 after Y = 4 on a transition pin whose pad edges are 4 apart from 129 (so the last edges are at 137 and 141 by that spacing, derived, not printed): IN is again 5 clocks before the last edge, the same lag as here. Normalized against the pad as P5's input sees it (P4's read state through relative-A routing), with the smart flag's own path included (the header's own caveat).

### G, g5-6 and g5-11 (when a new base period takes effect)

- T (transition, X 8 to 2, Y 24): E(w) = 223 229 229 229 229 229 229 229 229; steps 6 0 0 0 0 0 0 0, exactly one 6 (= 8 - 2) and the rest 0. FINISHES-PERIOD (not RESTARTS-AT-WXPIN, which would give seven 1s and one -1), same as printed. + leg (24 edges, 8 apart) and - leg held.
- P (pulse/cycle, X 8 to 2, Y 12): E(w) = 201 207 207 ...; steps 6 0 0 0 0 0 0 0. FINISHES-PERIOD, same as printed. Legs held.
- N (NCO frequency, X 16 to 8): E(w) = 321 for all 32 w; E2 - E = 8 at all 32; steps 1/0. FINISHES-PERIOD as printed: the new grid does not move with the WXPIN. The phase (E(0) - 64) mod 8 is 1, the same grid origin as in arm W (65 + 8n). Reading stands as "a WXPIN to a running NCO pin does not re-anchor the grid". Reduced strength: the sub-reading "old period before the WXPIN's target" is 27 of 27 for T and for P but 0 of 96 for N. By the program's definition that is "3 or more pad edges before the WXPIN's target, all spaced 16 from the first". The old period of 16 was therefore not seen in force before the WXPIN in any N row, so the second half of the printed text, "the new grid is set by the old one", is not shown for N. Raw N pad edges before the WXPIN are not printed. Left as an unexplained observation.
- N + leg (Y = 0 NCO given phase `$8000`): pad rose, first rise less 192 = 0; - leg (phase 0): no edge. Both held.

### Z, g3-19 (does a running NCO's Z[31:16] survive DIRL)

Frequency and duty give the same numbers: FRESH E 316, PRESET E 300; E(dl) for dl = 0..31 is 316 for dl 0..15 and 300 for dl 16..31; E(dl + 16) differs from E(dl) for every dl < 16; the sweep changes value exactly twice around the cycle; only the two reference values occur; NEG has no IN edge. My class KEPT for both, same as printed (ZEROED would give 316 throughout). For duty this goes against SD:4031 ("Z is set to zero" in reset), as the program prints. Not excluded (header): Z[31:16] reloaded from X[31..16] (0 in every row), a reset shorter or longer than 65..96 clocks, other phases. E is normalized against FRESH and PRESET at the same configuration.

### P, g5-20 (RQPIN and RDPIN of a transition pin after a train)

Z1 = `$0000_0001` after Y = 3 (ends high), after Y = 4 (ends low), with no WYPIN, and for the gap row; Z2 = Z3 = `$0000_0001`; C 0 on all three reads. IN1 = 1 after RQPIN and IN2 = 0 after RDPIN (legs); the gap row's IN1 = 0 (D2). Pad edges 3 and 4, pad 1 and 0 at the end: control held. My class FIXED-VALUE, same as printed. The no-train row also reads 1, so the value is not tied to a train at all.

### S, VO-J-093 (frame 0 with Y = 0)

S81 (frame 8, Y 1): 25,584 highs, the expected 204,672 / 8 = 25,584 exactly, inside the + leg's 25,576..25,600. S80 (frame 8, Y 0): 0. S00 (frame 0, Y 0): 3 highs, 3 frame ends. S01 (frame 0, Y 1): 7 highs, 3 frame ends. D2 (at least 2 frame ends in S00): met. My class GOES-HIGH, same as printed: a sawtooth pin with frame 0 and Y = 0 was counted high for 3 base periods in 204,672 clocks. The counts do not say when the highs fall.

## 4. Unexplained observations (recorded, not chased)

1. Arm G, N rows: 0 of 96 show the old period before the WXPIN (T and P: 27 of 27). Raw edges not printed.
2. Arm S: S01 counts 7 highs on 3 frame ends and S00 counts 3 on 3. A pattern consistent with "the counter's value 0 sits inside the high window when the frame is 0" (1 high per frame for Y = 0, 2 for Y = 1, plus one at the start) would give about 3 and 7; this is a note, not a finding, and the log cannot test it.
3. Host stamps: the DIAG wait of 20,000,000 CT clocks reads 89 ms between the host's stamps of the two DIAG lines (the line above is stamped 15 ms after the one before it), against about 100 ms nominal; the closing 100 ms reads 95 ms. Probably serial or host buffering; the log cannot tell it from a clock-rate difference. No quantity here uses wall time: all are CT or sample clocks.
4. `waitms(1)` and `waitus(1000)` both read 200,144 CT clocks (144 above 200,000), identical to each other in all three DIAG lines.

## 5. Results

| Arm | Verdict (mine) | VOID |
|---|---|---|
| K capture control | held | no |
| W pulse X = 3, 4, 5, 7, 12 | SYNCED (each); grid origin DIRH + 1 | no |
| W transition X = 3, 4, 5, 7, 12 | SYNCED (each) | no |
| N X = 1, 2, 4, 16 | WAITS-FOR-ADD as printed; cannot separate "waits for the add" from "registered one clock after the DIRH" (the first add is at the earliest pad clock) | no |
| I pulse/cycle, transition, NCO frequency, sawtooth | AHEAD (lags 5, 5, 1, 5) | no |
| G transition | FINISHES-PERIOD | no |
| G pulse/cycle | FINISHES-PERIOD | no |
| G NCO frequency | FINISHES-PERIOD as printed (E = 321 for all w, E2 - E = 8); old period not shown in force (0 of 96): reduced strength | no |
| Z NCO frequency | KEPT | no |
| Z NCO duty | KEPT (against SD:4031) | no |
| P transition RQPIN after a train | FIXED-VALUE (`$0000_0001`, also with no train) | no |
| S sawtooth frame 0, Y 0 | GOES-HIGH (3 highs in 204,672 clocks) | no |

## 6. VOID list

None. Every leg and control held, coverage is 798 of 798 with all runs agreeing, no pin at P32 or above, the hub is clean and the log whole.

## 7. Points I could not reproduce

- Rows print run 1's values only where all three runs agree (coverage: 798 of 798). I cannot re-derive the three-run agreement or the late, run-out and marker-off flags from the log.
- Arm W's steps are printed for every row and I tested them; arm N's steps for N7 and N8 are printed, N0's are not (no edge to step).
- Arm Z: only E's twin/release steps are printed (all 1/0), not the reference rows' beyond what the class lines state.
- Arm G, N: the old-period spacing before the WXPIN (0 of 96) cannot be examined, no raw edge lists.
- Arm I: the cross-check of arm P's last pad edges (137, 141) uses the 4-clock spacing, not printed edge values.
- The DIAG 100 ms wait I could not reproduce as 100 ms by host stamps (89 ms).

## 8. Re-running my script

```
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/sr3/check08.py \
  /workspaces/P2-Knowledge-Base/engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-213844.log
```
