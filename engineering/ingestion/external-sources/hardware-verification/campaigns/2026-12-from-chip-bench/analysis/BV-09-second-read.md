# BV-09 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160340.log` (L = log line), program `tests/test-bv-09-smart-pin-writes.spin2`
(S = program line). Bare board, P8..P11, nothing attached, Rev C, N = 1. Written without opening any first-analysis
file (`BV-09.md` did not exist when I started). Method: the printed class names, counts and sample indices were
re-derived by hand against the program's own class code (S:1421-1440, S:1518-2690); no script was needed
because the log prints reduced values only (no raw capture), so the recomputation is arithmetic on printed
cells. Raw captures are not printed in this program (see NOT CHECKED).

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line L158 | `--- end of report: 137 lines above ---`, whole |
| Report lines from the `=== BV-09` title (L21) to L157 | 137, all `Cog0`, no gap or foreign line. N matches |
| End marker | `=== END ===` L159 |
| Run-to-run disagreement marks (`*`) | only on the pulse sub-reading row (L143, L156); none on any gated row |
| `WORDS` L41-L42 against the decoded words | monitors `$6000_0000`; NCO freq `$4C` (%00110), duty `$4E` (%00111), duty or 1 `$4F`, off or 1 `$41`, pulse `$48`, PWM saw `$52` (%01001): = SSSSS << 1 plus TT %01 << 6, read by hand, equal |
| Timing sanity | arm C took 3.8 s (L94 .709 to L95 46.492), arm D 0.7 s: the log shows real elapsed time, in contrast with BV-08 |

LOG TAIL LOST does not apply.

## 1. Arm K (capture first)

- k = 0..3: first 1 on lanes 0..3 = 431 431 431 431, 432 x4, 433 x4, 434 x4 (L45-L48): = p0 + k, edges 4 per row
  (one per lane). c0 = 431 - 424 = 7, inside -8..16. + leg (later by k) and - leg (one edge per lane) held. **Held.**
- Single (DRVH of P9 alone): first 1 on lanes 0..3 = 1024 431 1024 431 (L51). 1024 is `CAP_SAMPLES`, the "never
  rises" value (S:490), not a sample index. Lanes 1 and 3 rise once at p0s = 431, lanes 0 and 2 stay 0, edges 2,
  c0s = 7. **Held.**

Plain pins show the same latency on their own IN and on a relayed reader, so within the program's frame a DRVH
issued at sample 424 shows at 431 on every lane.

## 2. Arm A (g5 25, WRPIN with D[0] = 1)

Class code S:1421: 128-sample window; PERIOD-4 = 64 ones and 63 .. 64 edges; QUARTER-DUTY = 32 ones, 63 .. 64 edges.

| Row | P8 ones / edges (L55-L60) | Class from the rule | Printed |
|---|---|---|---|
| control (second write = WRPIN A $4C) | 64 / 63 | PERIOD-4 | PERIOD-4 |
| + leg (second write = WRPIN B $4E) | 32 / 63 | QUARTER-DUTY | QUARTER-DUTY |
| - leg (second write = AKPIN) | 64 / 63 | PERIOD-4 | PERIOD-4 |
| arm (second write $4F) | 64 / 63 | PERIOD-4 | PERIOD-4 |
| arm (second write $41) | 64 / 63 | PERIOD-4 | PERIOD-4 |
| sub-reading (running) | 64 / 63 | PERIOD-4 | PERIOD-4 |

P9 reads PERIOD-4 in all rows; P8 pad ones before the enable 0 (the OUTL ensures a mode-off pin with OUT low would
show 0, so D2 distinguishes "mode off, OUT low" only in that FLAT-0 would have appeared; PERIOD-4 is not FLAT-0).
Controls and legs held from the values: the + leg proves a second write of B in reset is seen (duty class);
the - leg that a non-WRPIN second write leaves A. MODE-NOT-WRITTEN needs both arm rows PERIOD-4 and D2: yes.
**Reproduced** (L65). Verdict: MODE-NOT-WRITTEN. VOID: no.

## 3. Arm B (g3 18, WYPIN/WXPIN to an off pin), per variant

Prelude: Y variant X 1, Y $1000_0000 (PERIOD-16); X variant X 2, Y $4000_0000 (PERIOD-8) (S:1685-1695).

- Y arm: WRPIN A, X 1, Y $1000_0000; WRPIN #0; WYPIN $4000_0000; WRPIN A; WXPIN 1. P8 64 ones / 15 edges =
  PERIOD-16 (F16 needs 64 ones, 15 .. 16 edges). If the WYPIN had held it would read PERIOD-4 (the + leg row does:
  64/63). P9 PERIOD-16 (the prelude). The write did not survive.
- Y - leg: PERIOD-16 as required. Y + leg: PERIOD-4 as required. Conditions: WRPIN A row (write, then WRPIN A with no
  WRPIN #0 between) PERIOD-4: WRPIN A alone keeps a write; off-step row (WRPIN #0, then WRPIN A, no write)
  PERIOD-16: WRPIN #0 plus WRPIN A keeps the prelude's value. Both conditions of WRITE-NOT-IN-FORCE shown.
- X arm: WXPIN 1 written while off; P8 64 / 32 = PERIOD-8 (F8: 64 ones, 31 .. 32 edges) = the prelude's period,
  not the PERIOD-4 that X 1 would give (the + leg row: 64/63). Legs and condition rows as for Y.
- D2 (L75): the off pin enabled with OUT high reads FLAT-1, 128 ones on its pad, and 128 on its own IN (S:1835
  needs both = 128): shown.
- Control rows: P9 PERIOD-16 (Y) or PERIOD-8 (X) in every row of its variant, P8 pad 0 before the enable: from L69-L79,
  all held.

**Reproduced** (L88, L92): both WRITE-NOT-IN-FORCE. VOID: no.
Alternative path: the program reads the class of the final period; "not in force" means the final Y (X) equals the
prelude's. A write that was lost and a write that was applied and then restored to the prelude by WRPIN A are not
told apart, but the condition rows show WRPIN #0 plus WRPIN A alone keeps the prelude and not a reset value, which makes
"lost" the simple reading. The verdict text names only what was seen.

## 4. Arm C (g3 25): acknowledge to IN

From L95-L102: every set 0..7 reads D = f - m = 19 19 19 19 20 for gaps 2, 4, 5, 6 and the twin; e.g. set 0:
f 450, m 431: 450 - 431 = 19. Steps: twin less G4 = 20 - 19 = 1; release twin (G5) less G4 = 0: 1/0 in all eight sets
(S:1975-1984 satisfied). Control (S:1986-1996): marker at p0s = 431 once, IN risen before the marker. + leg row (AKPIN
at gap 24): probe 0, fall 450 > marker 431 and under 1024. - leg row (RQPIN): probe 1, fall 1024 = never. Held.
UNIFORM-LAG: bSame (all D = 19) and bRes. Printed "-5 samples" = D - MARK_TO_ACT = 19 - 24 (the acknowledge issued 24
after the marker). **Reproduced** (L108).
Poll: probes at gaps 2 4 5 6 read 1 0 0 0 in every set (L95-L102). c_poll: t4 = t5 = t6 = 0 -> DOC in 7 of 7 main
sets -> LOW-AT-DOCUMENTED-POLL. Gap 2 reads 1 in every set (HIGH-RIGHT-AFTER, L110). **Reproduced** (L109). The WRPIN
$0000_0003 set 7 gives the same D 19 (ACKS-AS-AKPIN), reproduced (L111).

**Reference frame (minor).** The "-5 samples" compares the IN lane of a smart pin with the frame of a plain DRVH edge
(c0, p0s from arm K, where P8 was plain). A smart pin's IN could reach the capture through a different delay from a
plain pin's pad read; BV-07 saw a smart-pin flag lead the pad by 5 samples, and the same 5 appears here and in
arm D (-5). It does not touch UNIFORM-LAG (a comparison inside one frame) or the poll verdict (probe values). It
does touch any quote of "5 samples earlier" as an acknowledge latency.

Verdicts: UNIFORM-LAG; LOW-AT-DOCUMENTED-POLL. VOID: no.

## 5. Arm D (g5 3): WRPIN of the running mode

- Control NOP (L114): IN high before 32 of 32; IN lanes differ before 0; pads differ before 0, after 0; P8 pad edges
  after 14 (EDGE_MIN 8). "IN fall less the command's sample 537" is the never-falls value: 1024 - (480 + 7) = 537.
- - leg RQPIN: same 537, pads 0/0, 14 edges: held.
- + leg WXPIN $C000_0001: IN fall -5; pads differ after 247 (of the after window); s = -17; twin -4, 233, s = -16.
  Pad-compare resolution = -16 - (-17) = 1. So the pad compare resolves a 1-clock shift and detects a 48/64 phase
  write with 247 differing samples. Held.
- Arm rows 1..3 (WRPIN $4C, $1000_004C, $0080_004C): fall -5 (row), -4 (twin), -5 (release twin): steps 1/0 as
  required; pads differ before 0, after **0**; edges after 14; s = 0 in all three. Per S:2261-2292: pads differ after = 0,
  edges >= 8, twin - row = 1, release = row, bRes -> NO-PHASE-CHANGE x 3.
- **Reproduced** (L134-L137): SAME-MODE-WRPIN-NO-RESTART. VOID: no.
- Why a restart would have shown: the command is at 480 clocks with Y $0400_0000 (period 64 clocks), Z mod 2^32 phase
  = 480 mod 64 = 32 clocks, away from the overflow, so a Z reset would shift P8 by about 32 clocks against P9, and the
  + leg shows shifts of that order are seen.
- The same acknowledgement is visible: all three WRPIN rows also fall at -5 (acknowledging IN like WXPIN).
Reference frame (minor, as in arm C): -5 is against the plain-DRVH frame c0 = 7.

## 6. Arm E (g2 22), NCO frequency

Values (L141): X 1, Y $0100_1234. r1 = r2 = $0012_3400; r3 = $0024_6800; r4 = r5 = r3.
Recomputed: 256 x $0100_1234 = $1_0012_3400, mod 2^32 = **$0012_3400** (the first overflow at add 256); 512 x Y mod
2^32 = **$0024_6800** (the second). So r1 and r2 are Z after the first overflow and r3 after the second.
r1 and r2 are 16 clocks apart with no rise between (i2 = 0): a live Z would differ by 16 x Y = $1001_2340
(printed 268510016 = $1001_2340, checked) and does not (r2 - r1 = 0). So RQPIN holds the value between rises.
- + leg (instrument): repository mode on NCO's read sequence: r1 = r2 = $1234_5678, r3 = $9ABC_DEF0 after a WXPIN
  between r2 and r3; poll saw the rise. Shows the read path can see a change. Held.
- - leg: NCO with Y 0: r1 = r2 = $9ABC_DEF0 (no-rise 0, i3 0). Held. Note this row's r1..r5 carry $9ABC_DEF0, the
  repository row's last value: Y 0 means Z stayed at whatever the pin held; the leg reads "r1 = r2" and cannot be
  more than a consistency check (the program states "true under every outcome").
- Control: the poll saw IN rise, i3 = 1, 4 pad edges to r3 (>= 2). Held. D2: i2 = 0.
**Reproduced** (L151): HELD-BETWEEN-RISES. VOID: no.
Alternative path: the same r1 = r2 would appear if RQPIN returned a value latched at the overflow *or* a Z snapshot
refreshed only by the IN event; the verdict does not tell them apart, nor does it claim to.
Sub-readings (printed, not gated): PWM saw r1..r5 all $0040_0040; pulse r1 = r2 = $0040_0040 with `*` (runs differ)
and r3..r5 = 0. The pulse row's non-zero value is the same long as the PWM row's, and pulse (X 4, Y 40) has no
reason to produce $0040_0040 (PWM X is $0040_0001). A smart pin's Z is chip state that survives the
engine's `WRPIN #0` (arm E runs the PWM row immediately before the pulse row, S:2631-2633); that would explain a
stale read that appears in some runs and not others (the `*`). Not proven; the program rightly makes no verdict
of those rows.

## 7. Summary

| Arm | My verdict | Printed reproduced | VOID | Reference-frame concern |
|---|---|---|---|---|
| K capture first | held (c0 = 7) | yes | no | no |
| K single | held (c0s = 7) | yes | no | no |
| A g5 25 | MODE-NOT-WRITTEN | yes | no | no |
| B-Y g3 18 | WRITE-NOT-IN-FORCE | yes | no | no |
| B-X g3 18 | WRITE-NOT-IN-FORCE | yes | no | no |
| C lag g3 25 | UNIFORM-LAG (D = 19) | yes | no | yes, minor: "-5" is smart-pin IN against a plain-DRVH frame; uniformity not affected |
| C poll g3 25 | LOW-AT-DOCUMENTED-POLL | yes | no | no |
| C sub (WRPIN $3 acks) | ACKS-AS-AKPIN | yes | no | no |
| D g5 3 | SAME-MODE-WRPIN-NO-RESTART | yes | no | yes, minor (same -5 frame, no effect on the verdict) |
| E g2 22 NCO | HELD-BETWEEN-RISES | yes | no | no |
| E PWM, pulse (printed) | not decided; pulse runs disagree | n/a | no | no |

VOID list: none.
Points I could not reproduce: none from the printed values. Not derivable: the underlying captures (not printed).

## NOT CHECKED

- The raw capture lanes: BV-09 prints reduced counts and sample indices only, so class assignment and sample indices
  are checked against the program's rule, not against bits.
- The binary hash and that the log came from the HEAD build.
- Whether the stale-Z explanation of the pulse row's `$0040_0040` is right (needs a run that clears the pin).
- The arm A and B lines' "P9 reference" rows as an independent source (they are another smart pin configured by the
  same cog, in the same frame).
