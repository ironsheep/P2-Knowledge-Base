# BV-23 second read: P_SYNC_IO, which register does a route pass

Log: `campaigns/2026-12-from-chip-bench/bench/logs/headless_261219-132702.log` (173 lines, run 1 printed).
Source: `campaigns/2026-12-from-chip-follow-on/tests/test-bv-23-sync-io.spin2` (3045 lines), read whole.
Order kept: source, log, my script, then SD, EF and VO-J-181, then the first read (last section only).
Method: `/tmp/claude-1000/s/184978638686/scratchpad/second-d/bv23.py` (`python3 -I`): parses every printed edge list and recomputes
each shift as set 1 less set 0, per lane, with the twin and release-twin steps, set 2 equal to set 0, and the marker identical across sets. Cited as [bv23.py].
Build: `sha256sum` of `CB/bench/build/test-bv-23-sync-io.bin` = `29c1dc98823f521e0c3c4177c81fb726b831ced8e6fe5bb3eb5cd7eead8d4008`.

## 0 Log integrity
- Report L21 to L167 = 147; L168 prints 147. The 200 MHz part is L21 to L99 = 79; L100 prints 79. `=== END ===` L169. `* Hi! from FLASH *` L15 [bv23.py].
- No data line carries a `*` or `!` mark [bv23.py]. Marker P15 edges identical in sets 0, 1, 2 for D, O and I at both clocks (119/243 at 200 MHz, 118/242 at 10 MHz).
- K, K1, K2, KS, KL, KP, KN print held (L36-L44). Twins step +1 and release twins 0 on every row; set 2 equals set 0 on every row [bv23.py].

## 1 Shifts re-derived (set 1 less set 0; rise, fall and LATER-rise agree on every lane)
| Arm, lane | 200 MHz | 10 MHz |
|---|---|---|
| D, own P12 (lane 0) | +1 | +2 |
| D, Adj route P13 (lane 1) | +1 | +1 |
| D, A route P14 (lane 2) | +1 | +2 |
| O sub-reading, P13 own (lane 1) / P14 own (lane 2) | +1 / +1 | +2 / +2 |
| I, Adj route (lane 1) / A route (lane 2) | 0 / 0 | +1 / 0 |
| T, Adj route (lane 1) / A route (lane 2), all 8 offsets j and TL | +1 / +1 | +1 / +2 |
| T flag (lane 0) | unmoved | unmoved |
Lane map from the log (L114, L119): lane 0 = P12 own IN, lane 1 = P13 (Adj), lane 2 = P14 (A = -2), lane 3 = marker P15.
The printed summary at L167 reads `D own P12 2, A route 2, Adj route 1 ; O own P13 2, own P14 2 ; I Adj route 1, A route 0 ; T A route 2, Adj route 1`:
it matches mine number for number. At 200 MHz own, Adj and A all print +1 (L95-L97).
The own-P12 line (lane 0) is a pad lane of the driver with the bit on it, so it is D's own-side sum (output and input), +1 at 200 MHz and +2 at 10 MHz (L119).
- Verdict lines: I arm SAME-KNEE at 200 MHz (L73); answer lines L95 OUTPUT REGISTER SEEN, 1 clock; L96 INPUT REGISTER NOT SEEN; L97 SMART OUTPUT SEEN, 1 clock, plain output also +1.
  At 10 MHz L164 OUTPUT SEEN 1, L165 INPUT SEEN 1, L166 SMART OUTPUT SEEN 1 (plain also 1). All agree with my shifts. Additivity check at 10 MHz: D Adj 1 + I Adj 1 = own 2.

## 2 Rig attacks
- A shift caused by the marker moving: P15 identical in all sets, so no.
- A shift caused by the clock, not the bit: set 2 (bit off again) equals set 0 on every row, so the shift follows the bit.
- The 10 MHz frame: clock control L101 (before 87, slow 3, after 87; back yes, slow yes). Raw first rises printed (fast 71/100/none, slow 70/71/84, after 71/100/none).
  The rise time of the weak drive moved from 29 clocks to 1 at the 15k drive (3 vs 87 clocks summed), so the clock is at least 4 times slower. Whether it is 10 MHz exactly is not measured; the claim should say "a slower clock".
- A control that cannot fail: the I arm at 200 MHz reads 0 on both routes, the same row type that reads +1 at 10 MHz, so the arm can read 0 and non-zero.
- Which register a route passes: the program takes it from documents (Adj Logic, A relative -2), not from the chip. That is a premise, so "INPUT REGISTER SEEN" is a name for a bit on the readers moving the Adj route reading; it is not a probe of a particular flip-flop.
- Whole-clock quantization: a delay under one clock reads 0 or 1. Hence 200 MHz D = own = 1 cannot separate "output register" from "output plus a fraction of input"; the header says 200 MHz does not discriminate, and the 10 MHz data do.
- The T arm cannot separate "a register after the smart logic" from "the whole smart pin n clocks late"; the unmoved flag (lane 0, all 8 offsets) argues for a register after the logic.
- VOID: no (every control prints held, raw edges printed). SAME-KNEE never means "register absent": the program says so and I agree; EF-362 limits are the same.

## 3 Claim sentence
At 200 MHz, and again at a slower clock proved by a rise-time control, setting P_SYNC_IO on a plain driver (P12) moved the edges that a neighbour's Adj-route read saw by +1 at both clocks, an A-route read by +1 and +2, and P12's own read by +1 and +2; with the bit set on the readers only, the Adj-route read moved 0 at 200 MHz and +1 at the slower clock and the A-route read 0 at both; a transition output (`%00101`, X 8) on P12 with the bit moved the pad by the same amount as a plain output at all 8 offsets while its flag did not move.
Limits: the register a route passes rests on documents (SD:3742, SD:3869, DS:1102, SD-FIG panels), not on the chip; whole-clock resolution; the 10 MHz period unmeasured; `%00101` with X 8 only; P12 to P15 on one board; one run printed.
Not tested: other pins, Schmitt and comparator inputs, other modes or X, the bit on driver and readers together, other clocks, the sync bit effect on the DAC modes.
Log support: raw edge lists for every row (B and Lr), twin and release lists, NEG counts and the clock control are printed; labels (K held, FLAG UNMOVED) have raw lanes beside them.

## Summary
| Arm | Printed | My derivation | Agree | VOID |
|---|---|---|---|---|
| D | +1 all lanes (200); 2/1/2 (10) | same | yes | no |
| O | +1/+1 (200); +2/+2 (10) | same | yes | no |
| I | 0/0 (200); Adj +1, A 0 (10) | same | yes | no |
| T | +1 (200); A +2, Adj +1 (10); flag unmoved | same | yes | no |
| Answer lines | OUTPUT SEEN, INPUT NOT SEEN at 200 / SEEN at 10, SMART OUTPUT SEEN | follow from the shifts | yes, with the premise limit | no |

## Unexplained / NOT CHECKED
- Not unexplained, but a premise to name: the A route at 10 MHz moves +2 on D (bit on P12) yet 0 on I (bit on P14). That fits "relative -2 pin's read state" (SD:3742) meaning P12's own IN, which carries P12's output and input registers, while the A route does not pass P14's own input register. It rests on the document reading, not on a chip probe.
- Not checked: second-run equality; recompilation; EF-362, EF-364 bodies beyond the summary lines I read; SD-FIG panel renders; the exact 10 MHz period.

## Compared with the first read
Opened only after sections 0 to 3 above were written. I changed no verdict because of it.
Agreements: every shift in both clocks (all of D, O, I, T cells, same numbers, same twin and release steps, set 2 equals set 0, marker constant), the answer lines L95-L97 and L164-L166,
no VOID, line counts 147 and 79, the clock control L101, the premise that the route-to-register map rests on the documents (their section 4 limits), own-pin +1 agreeing with EF-364, I Adj 0 agreeing with EF-362,
SAME-KNEE not meaning "register absent".
Differences:
- Their claim 1 says a transition output moved "the same one clock" as the plain output, with the A route at 10 MHz at two. For T the Adj route is +1 at both clocks but the A route is +2 at 10 MHz (L161); I state the A-route value
  beside it in my claim sentence. Their "place: the output side of P12" is a document premise, not a chip reading.
- Their statement that "the fast pad's edge already arrives about a clock after the drive (K 71 against 70)" is not supported by my derivation: the first-edge sample is a frame number of the capture, and 71 at 200 MHz against 70 at 10 MHz is a difference in
  sample index, not a pad delay I can state. I do not use it.
- Their "10 MHz is a real slow clock ... 1 at 10 MHz" and mine agree on the control; I additionally limit it to "at least 4 times slower" and do not name 10 MHz as measured.
- Their claim 2 omits the I A-route 0 at both clocks; I include it as a limit-defining reading.
- I note the lane map (lane 0 own P12, lane 1 P13 Adj, lane 2 P14 A) and explain the A-route D +2 and I 0 pair as a document reading of "relative -2 pin's read state" (P12's own IN); they give D A less D Adj as the input-side reading, which is the same figure.
Not tested by me: their reading of the page-79 render (I did not view the SD figure panels); their remark that S:2459-2860 and the derived-line helpers were not read by them, while I read the whole source.
Re-run advice (more clocks, e.g. 50, 25 and 20 MHz) is sound for turning the 200 MHz zero into a named-clock knee; I have no objection.
