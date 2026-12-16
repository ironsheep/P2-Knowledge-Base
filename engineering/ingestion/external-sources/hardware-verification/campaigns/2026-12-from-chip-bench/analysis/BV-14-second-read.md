# BV-14 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160425.log` (L = log line), program `tests/test-bv-14-streamer-pins.spin2`
(S = program line). Bare board, P0..P7 only, nothing attached, no wires, Rev C, N = 1. Written without opening
any first-analysis file (`BV-14.md` did not exist when I started). The log prints the swept values in full; the
classes were recomputed by hand against the rules in the program's header (S:270-395) and, for G, its code (S:2223-2253).

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line L138 | `--- end of report: 117 lines above ---`, whole |
| Report lines from the `=== BV-14` title (L21) to L137 | 117, all `Cog0`, no gap. N matches |
| End marker | `=== END ===` L139; the `finish()` gap L138 to L139 is 96 ms (26.575 to 26.671): waits ran at the programmed time |
| Disagreement marks | none (`*` is absent) |

LOG TAIL LOST does not apply.

## 1. K (capture control)

Static $A5 and $5A: 64 of 64 samples equal, twins 64 (L41). Edge: DRVH P0 at d = 24 .. 31 gives first high sample 31 .. 38 = d + 7 (L42): one sample per clock, offset 7, twins equal; XFI 2 of 2, 2 of 2, 16 of 16;
pre and post pads as set. Stamps: release less target 4, one length per path. **Held** (L45).

## 2. F-IN and F-OUT (g2-25)

F-IN (L47): d -> first high sample: -40 -> 0, -12 .. -7 -> 0, -6 -> 1, -5 -> 2, -4 -> 3, -2 -> 5, 2 -> 9, 4 -> 11, .. 12 -> 19, 40 -> 47. For d >= -6, e = d + 7 in all 14 rows past sample 1
(c' = 7, the same 7 as in K; L48), and for d <= -7 the sample is 0 = max(0, d + 7). d0 (largest d reading high at sample 0) = -7, the next d = -6 (adjacent, exact). Every row on the grid: **ON-GRID, reproduced** (L54). Legs
(DRVH 40 clocks before XINIT: sample 0 high; 40 after: sample 0 low and a later one high) held.
F-OUT (L56-L57): pad knee g* = 9 (DRVH then TESTP at g: 8 reads 0, 9 reads 1, exact); F-OUT immediate output to P0 read by TESTP: 2:0 .. 10:0, 11:1 and high through 56: first high g = 11, preceded by 10 (exact). **KNEE, reproduced** (L64).
Sub-readings recomputed: F = d0 + g* = -7 + 9 = 2; O = 11 - 9 = 2 (L65): the two derived numbers agree, which is a consistency check between the capture's sample 0 and the output's first visibility, both against the pad's own TESTP
calibration (g*). The assumption (TESTP and the capture see P0's pad at the same lag) is stated by the program and is not tested separately; their agreement (2 and 2) supports it. - leg (S = 0 reads low at g 2, 12, 40) held.
F-OUT post and post2 reads low (past the rollovers) held.
VOID: no.

## 3. L (g3-22): byte landing

Rows 0..2: mask `$07FF_0FFF`: bits 11..0 = `$FFF` (every one of the 12 bytes landed at its read, 64 clocks after its sample) and bits 26..16 = `$7FF` (bytes 0..10 as byte m - 1 at read m). Row 3 (the NOP, - leg) `$0000_0000`:
nothing landed, `bytes 0..11 $A5 after 0`. + leg: after 1,000 clocks bytes 0..11 read $A5 (12) and the guard $E7. Least CT1 lead 40 / 41 clocks (> 8). GETPTR less the buffer: 0 after WRFAST, then 1, 2, ... 12 at read m (per sample).
**LANDS-EACH-SAMPLE, reproduced** (L77); sub-reading GETPTR-PER-SAMPLE reproduced. The claim is that every byte had landed 64 clocks after its sample; it does not say how much earlier a byte lands (the reads are at one lag only). VOID: no.

## 4. W-Z, W1, W2 (g4-22)

- W-Z (L81): XFI row / twin / release twin at about 200 clocks: `#0,#0` 0 0 0; `$4000_0000` 0 0 0; count 1 (`#1` and `$4000_0001`) 1 1 1; NOP 0 0 0; at about 2,000 clocks all 0 (the XFI flag is read-and-cleared by the first read, which is why the
  count-1 rows read 0 at 2,000: this is the program's design, and the count-1 rows' 1 at 200 shows the flag is seen). Pre-check 0. So neither count-0 command raised XFI inside the window; **NO-XFI, reproduced** (L86, L88).
  **Caution on the class name:** the evidence is "no XFI within about 2,000 clocks" (the program's own wording), not "never". A count of 0 that the streamer treats as a long count (a count field of 0 read as 65,536, or perpetual) would give the same
  all-zero reads; no row reads XFI at a later time (for example 70,000 clocks), and the D2 (count 1 raises) cannot exclude it. The verdict text states the window, so it is correct as printed; a reader quoting "count 0 does not raise XFI" would go beyond it.
- W1 (L89): the count of bytes 0..15 reading $A5 after the capture is 0 for RDFAST (the buffer stays at its $E7 fill, L93), 16 for WRFAST, 0 for RDFAST + NOP; XFI 1 1 (the command ran), GETPTR moved 0 / 16 / 0. + leg (WRFAST writes 16) and - leg (NOP writes 0) held.
  **NOTHING-WRITTEN, reproduced** (L94).
- W2 (L96): RFBYTE data to the pins after WRFAST: INA reads 1..7 `$0000_0000`; after RDFAST `$A5A5_A5A5` (+ leg); WRFAST NOP `$0`: **NO-DATA-ON-PINS, reproduced** (L102). GETPTR moved 0 after WRFAST, 8 after RDFAST. Read 0 (64 clocks after the release) is printed only.

## 5. S-L, S-H (g1 scope pipe)

S-L (L106-L108): GETSCP at f: f 2 reads block 0 (0); f 4 and every later f reads block 1 (1); 200 and 2,000 clocks later all 1. Knee first f reading block 1 = 4, the f before it (2) block 0; f = 3 cannot be built, so the knee is in (2, 4]: the program says
"not exact", which I agree with. + leg (GETSCP 2,000 clocks after reads B1) and - leg (NOP rows read B0 throughout) held. **KNEE, reproduced** (L115).
S-H (L116-L119): with V $00 and V $04 (D[6] = 0) the pipe's reads h0, h1, h1b, h2 stay `$4433_2211` (B0) through block 0's change to `$CCBB_AA99`, while RQPIN of block 0 after the change reads `$CCBB_AA99`; V $40 (+ leg, pipe enabled): h2 reads B0N
(`$CCBB_AA99`); V $44 (- leg): h1 = h1b = h2 = B1. **HOLDS for V $00 and V $04, reproduced** (L124, L125).

## 6. G (g2-16): SINC2 first term

c from the calibration: CAL X -1216 / 64 = -19, Y -2368 / 64 = -37 (both exact integers; the run's own scale). Deltas (L128-L132, X then Y) against the program's rules (S:2223-2253):
- FIRST-TERM: d2 = c - c (N2 - 1)(N2 - 2) / 2, d3 = (1 - N2) c. N2 = 4: X d2 = -19 + 19 x 3 = 38, d3 = 3 x 19 = 57; Y 74, 111. N2 = 7: X d2 = -19 + 19 x 15 = 266, d3 = 6 x 19 = 114; Y 518, 222. Printed GT4 X 38 57, Y 74 111; GT7 X 266 114, Y 518 222. All equal.
- OLD-MODE-CLOCK would give d2 = c - c N2 (N2 - 1) / 2 = -19 + 19 x 6 = 95 (N2 = 4), -19 + 19 x 21 = 380 (N2 = 7): not observed.
- d1 = 7c (-133, -259) and d4 = 0 as the control requires. + leg: SINC2 -c x N from J = 0 reads -c N(N - 1)/2: N = 4: 114 / 222, N = 64: 38,304 = 19 x 2016 / 74,592 = 37 x 2016; SINC2 zero burst -4Nc: 304, 4,864 (X): equal to the printed GP4 and GP64; SINC1 zero bursts -Nc and 0.
- leg: SINC1 +c x 8 then SINC1 -c x 4 read 7c, -2c (X -133, 38 in GN), then -c and 0 (19, 0). Held.
All 4 cells FIRST-TERM, 0 OLD-MODE-CLOCK. **FIRST-TERM, reproduced** (L137). The values are in units of the run's own measured c, so there is no external reference to be off.

## 7. Reference frames

- All timing knees are in one frame (XINIT or DRVH or SETSCP at frame 0; TESTP, GETSCP or the capture sample index at f or d). F's two derived numbers are tied to the pad TESTP knee g* = 9, which is measured on the same path; the assumption is named by the program.
- The K offset of 7 is the same constant in F-IN (c' = 7), so the capture's sample 0 and its later samples share the offset; it is not applied to any figure beyond "ON-GRID".
- G is a ratio-free comparison in units of c measured in the run. No concern.
- L: "64 clocks after its sample" fixes the read time against the sample's own time (the sample's offset 7 and the 40 clock CT1 lead are far smaller than 64). The claim is a bound.
No concern.

## 8. Summary table

| Arm | My verdict | Printed reproduced | VOID | Reference-frame concern |
|---|---|---|---|---|
| K | held (c' = 7, one sample per clock) | yes | no | no |
| F-IN g2-25 | ON-GRID (d0 -7, c' 7) | yes | no | no |
| F-OUT g2-25 | KNEE g 11 (g* 9, O = 2, F = 2) | yes | no | no (TESTP knee measured on the same path; same-lag assumption stated) |
| L g3-22 | LANDS-EACH-SAMPLE | yes | no | no |
| W-Z #0,#0 | NO-XFI within about 2,000 clocks | yes | no | no (alternative: a long count 0 not excluded, section 4) |
| W-Z $4000_0000 | NO-XFI within about 2,000 clocks | yes | no | no (same) |
| W1 g4-22 | NOTHING-WRITTEN | yes | no | no |
| W2 g4-22 | NO-DATA-ON-PINS | yes | no | no |
| S-L g1 | KNEE (2, 4], not exact | yes | no | no |
| S-H $00 | HOLDS | yes | no | no |
| S-H $04 | HOLDS | yes | no | no |
| G g2-16 | FIRST-TERM | yes | no | no |

VOID list: none. Points I could not reproduce: none.

## NOT CHECKED

- The twin / release-twin step gates behind each verdict (printed as passing by the absence of INCONCLUSIVE; their raw values are not in the log).
- The program's classification code for every arm beyond G (I used the header's pre-registered rules and the printed legs for the rest).
- The binary hash and the build; the engine code.
