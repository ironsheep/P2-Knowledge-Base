# BV-38 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-160025.log` (L = log file line), program `CF/tests/test-bv-38-capture-32.spin2`
(S = program line). One board, 200 MHz, 2026-12-22. Second reader.

**Order kept.** Blind verdicts were recorded before `CF/analysis/BV-38.md`, the retrospective or the first reader's
scripts were opened. The comparison is the last section.
**Method.** `/tmp/claude-1000/s/339677076628/scratchpad/sr586/bv38.py`: line count; one common offset fitted to the
printed first-edge indices of run 1 at all five rates.

## 0. Log integrity
Printed 36 report lines, counted 36; `=== END ===` present.

## 1. VO-J-208
**Pre-registered** (S:35-52): NO-LOSS-TO-1:1 / LOSS-AT / INCONCLUSIVE / MATCHES-NONE / NO VERDICT.
**Raw**: the first-edge indices fit one offset at every rate (24 mod 64; the program's e = 88).
**Labels only**: 64 of 64 phases in place, 1024 longs, XFI clocks, the DROP, REPEAT, SHORT and EMPTY legs, the model.
No captured sample is printed, so the verdict rests on the program's checker.
**Verdict: NO-LOSS-TO-1:1.**

**Attack and limits.** 1,024 samples, pin group %000, lanes 4 to 7 read and 28 masked. The limit on hub use is on the
**capturing cog**, which made no hub access between `XINIT` and `WAITXFI`. Other cogs were not idle: cog 0 runs Spin2
and polls the engine's done long in hub RAM throughout (S:361). The header says "a cog that does nothing else"; its
EF-143 note is one cog's block moves against its own FIFO.

## 2. Summary
| Arm | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| C VO-J-208 | NO-LOSS-TO-1:1 (from labels and first edges) | yes | no |

## 3. NOT CHECKED
Recompile and the `.bin` hash; the checker code; runs 2 and 3 first edges.

## 4. Comparison with the first read
**AGREE** on the verdict. **DISAGREE** with "with no other cog using hub" (draft, §3), with "EF-143 (hub contention)",
and with the retrospective's "with no other hub load" and "Not run: hub load beside the 32-pin capture": cog 0 was
using hub.

**Draft sentence, replacement:** "On one board at 200 MHz, a 32-pin streamer capture to hub of 1,024 samples showed no
dropped or repeated sample at 1:16, 1:8, 1:4, 1:2 and 1:1, over 64 start phases and 3 runs, with the capturing cog
making no hub access of its own during the capture. Checked on P4..P7 only."
**Retrospective:** "Not run: hub access by the capturing cog during the capture."

**EFs.** EF-267: extends to 32 pins. EF-228, EF-372, EF-374: consistent. EF-095: void already (EF-267 supersedes it).
EF-143: not excluded (same cog's block moves against its FIFO).
