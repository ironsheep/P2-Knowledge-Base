# BV-35 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-155831.log` (L = log file line), program `CF/tests/test-bv-35-streamer.spin2`
(S = program line). One board, 200 MHz, one wire P0-P2, 2026-12-22. Second reader.

**Order kept.** Blind verdicts were recorded before `CF/analysis/BV-35.md`, the retrospective or the first reader's
scripts were opened. The comparison is the last section.
**Method.** `/tmp/claude-1000/s/339677076628/scratchpad/sr586/bv35.py`: line count; arm D recomputed from the printed
sums; arm X from the printed per-row values.

## 0. Log integrity
Printed 76 report lines, counted 76; `=== END ===` present. Wire FOUND before and after arm D (L30-L31).

## 1. Arm D, VO-J-207
**Legs** held: each ladder step rises 2815 counts or more (HALF = 83); 4DAC8 `$FF` and `$00` within 9 of the ladder;
`$80` between `$77` and `$88`; repeat drift 20 or less; with TT %00 the spread is 18 to 19.
**Values**, 3 runs: largest error against the repeated code 10 (1DAC1), 9 (1DAC2), 15 (1DAC4); every value at least
1332 from the `$80` level it replaced.
**Verdict: REPEATED for 1DAC1 (v x $FF), 1DAC2 (v x $55), 1DAC4 (v x $11).**
**Limits.** Each command repeats one value through all 32 data bits, so the run gives the level per value and not the
order in which a mixed long goes out. Channel 0 only; 2- and 4-channel modes not run.

## 2. Arm X, VO-J-211
**Legs** held: XC-E took 2; XC-F returned at 261 (EF-197); XZ-I and NP-F took 2.

| Row | took | returned (from t0) | streamer end |
|---|---|---|---|
| XC-E, XZ-E | 2 | 12 + w | 392 |
| XC-F, XZ-F | 251 - w | 261 | 1416 |
| XZ-I | 2 | 12 + w | w + 144 |

Three runs alike; the r = 1 twin reads the same "took". XZ-E's end equals XC-E's: the XZERO was queued behind the
running command and did not replace it.
**Verdict: XZ-E RETURNS-IN-2; XZ-F WAITS-FOR-PRIOR-END.**

**Attack.** The same ruler shows a wait in XC-F and none in the - legs, so a 2 is not an artefact. One rollover a
clock only; w to 201; a perpetual prior command and an XZERO behind a buffered XZERO were not run.

## 3. Summary
| Arm | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| D VO-J-207 | REPEATED, three modes | yes | no |
| X VO-J-211 | RETURNS-IN-2 (empty); WAITS-FOR-PRIOR-END (full) | yes | no |

## 4. NOT CHECKED
Recompile and the `.bin` hash; the engine code past S:560; the DAC's resistance and absolute volts.

## 5. Comparison with the first read
**AGREE** on both arms. Two precisions:

1. Arm D draft: add "each command held one value in every data position; which value of a mixed long goes out first
   was not measured".
2. Retrospective, VO-J-211, "it waits only when the buffer is full": accept the first reader's objection. Replace with
   "behind a running command `XZERO` returned in 2 clocks with the buffer empty, and waited for that command's end
   with one `XCONT` buffered; on an idle streamer it returned in 2".

**EFs.** EF-197: agrees, and its "XZERO behind a running command: not tested" (also EF-196's) is now measured for the
return time, not for the XMT flag. EF-323 idle XZERO: consistent. EF-063: agrees. EF-252 to EF-254: context.
