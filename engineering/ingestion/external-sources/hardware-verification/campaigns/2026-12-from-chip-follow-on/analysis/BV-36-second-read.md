# BV-36 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-160008.log` (L = log file line), program `CF/tests/test-bv-36-counter-rate.spin2`
(S = program line). One board, 200 MHz, 2026-12-22. Second reader.

**Order kept.** Blind verdicts were recorded before `CF/analysis/BV-36.md`, the retrospective or the first reader's
scripts were opened. The comparison is the last section.
**Method.** `/tmp/claude-1000/s/339677076628/scratchpad/sr586/bv36.py`: line count; every printed Z of the judged
windows against its expected count and tolerance. Pad, in-step and read-twice controls are the program's counts.

## 0. Log integrity
Printed 193 report lines, counted 193; `=== END ===` present.

## 1. VO-J-209
**Pre-registered** (S:107-118): NO-LOSS / LOSS / LOSS-IN-SOME / NOT-COUNTED / OTHER / INCONCLUSIVE / NO VERDICT.
**Legs**: a gate 40 clocks short reads PERIODS -5 and TICKS -33 (L155, L161); 5 missing rises are seen in window 2;
TICKS set to rise-to-edge reads 500004 against 1000001 (L173). The paused-input TICKS row reads NO-LOSS (printed only).
**Values**, 432 judged windows, all in tolerance. PERIODS: Z less expected is 0 in every window at all six inputs.
TICKS, gate 1,000,001: +7 (/8), +3 (/4), +1 (/3, /2), +1 to +2 (/2.5), each less than one input period; gate
20,000,000: 0, or +1 at /3.
**Verdict: NO-LOSS for both modes at clkfreq/8, /4, /3 (both duties), /2.5 and /2.**

**Attack and limits.** The source is an NCO on the same chip, so every edge is locked to the clock: nothing is shown
for an asynchronous input. A TICKS window reads in tolerance even with rises missing inside it (the paused row), so
the "no rise lost" claim rests on PERIODS.

## 2. Summary
| Arm | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| VO-J-209 | NO-LOSS, 6 inputs x 2 modes | yes | no |

## 3. NOT CHECKED
Recompile and the `.bin` hash; the engine code past S:420.

## 4. Comparison with the first read
**AGREE** on the verdicts; the draft sentence claims no more than the run shows. Add "gates of 1,000,001 and
20,000,000 clocks".

1. Legs table, "500004 clocks short": wrong. Z **read** 500004 where 1000001 was wanted, 499997 short. (500004 is the
   window's clocks less Z, L178.)

The retrospective's "lose nothing" is better as the first reader gives it: no loss within the registered tolerance, for
a locked source.

**EFs.** EF-229: agrees (the TICKS offsets are ceil(X/T)·T - X). EF-017: agrees. EF-235, EF-097, EF-265: context.
