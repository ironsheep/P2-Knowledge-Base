# BV-08 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160338.log` (L = log line), program `tests/test-bv-08-output-mode-timing.spin2`
(S = program line). Bare board, P4..P7, nothing attached, Rev C, N = 1. Written without opening any first-analysis
file (`BV-08.md` did not exist when I started). Arithmetic by hand and from the printed counts; no script
was needed (the log carries no measured value to compute from, see section 1).

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line L204 | `--- end of report: 183 lines above ---`, whole |
| Report lines from the `=== BV-08` title (L21) to L203 | 183, all `Cog0`, no gap. N matches |
| End marker | `=== END ===` L205 |
| Coverage totals L195-L203 | rows planned 6 + 374 + 28 + 20 + 156 + 206 + 4 + 4 = 798, equals the printed `0 of 798`; arithmetic reproduced |
| `words checked` L34 against the program's decoded words (S:231-240 style) | P4 pulse `$48`, transition `$4A`, NCO freq `$4C`, NCO duty `$4E`, sawtooth `$52` = SSSSS << 1 plus TT %01 << 6 for %00100, %00101, %00110, %00111, %01001; P7 counter `$5000_001E`; read by hand, equal |

LOG TAIL LOST does not apply. The log is whole; it is whole because it holds no measurement.

## 1. What the log contains

No row of any arm ran. Every "row" line prints `-` for every value. The first engine cog of every arm did not set
its done flag, so cog 0 stopped it and the arm's later rows were skipped (S:837-854, S:891-892: `start_wait()` FALSE
returns FALSE from `run_row`, `bLost` TRUE):

| Arm | Line of "an engine cog did not report done within 100 ms" | Rows run |
|---|---|---|
| K (capture control) | L37 | 0 of 6 (L47) |
| W | L51 | 0 of 374 (L77) |
| N | L90 | 0 of 28 (L99) |
| I | L106 | 0 of 20 (L117) |
| G | L124 | 0 of 156 (L146) |
| Z | L152 | 0 of 206 (L163) |
| P | L168 | 0 of 4 (L177) |
| S | L181 | 0 of 4 (L190) |

Arm K failed (L48 `VERDICT capture control (arm K): FAILED`), so by the program's rule every capture arm (W, N, I,
G, Z, P) reads NO VERDICT; S, which does not rest on K, also lost its engine. All 26 printed VERDICT lines
(L78-L87, L100-L103, L118-L121, L147-L149, L164-L165, L178, L191) read NO VERDICT. **Printed verdicts
reproduced: all NO VERDICT, correctly.** A raw value cannot be re-derived because none was recorded.

## 2. Cause of the VOID

Every arm's first engine never reported, including arm K's d = 0 row, the plainest row of the program (a plain DRVH
of P4). So the cause is in the engine or its start-up, not in any arm's design. I read the engine (S:3264-3416)
and cog 0's start code (S:837-909) and could not find a defect by reading. What the log fixes:

- It is the same failure in 8 of 8 arms, so it is deterministic, not a one-off.
- Arm S's engine is a different mode (no capture wait for the marker in the same way) and failed as well.
- The interpretation "the engine ran and the done flag was written but cog 0 missed it" is not excluded, nor
  is "the engine hung before its last write".

**A timing point I cannot reconcile.** Cog 0's wait is `ENG_WAIT_MS * (1000 / POLL_US)` = 100 * 100 = 10,000
iterations of `waitus(10)`, 100 ms at 200 MHz (S:503-504, S:864-868). Eight arms each waiting once is 0.8 s. The log's
host timestamps run L21 16:03:39.661 to L204 16:03:40.101, 0.44 s, and the gap between an arm's header and its
"did not report" message is 3 ms (arm K: L36 .679, L37 .682; arm N: L89 .823, L90 .827; arm S: L180 .075,
L181 .077). Either the host timestamps are not program time (the debug text can arrive in bursts) or
the wait was far shorter than the source says (for example the clock the program ran at differed from
`_clkfreq`, or `waitus` ran short). I cannot decide which from this log. It matters for the diagnosis: a wait
of 3 ms is shorter than the engine's own scheduled run (tail 2,000 clocks plus drain 10,000 clocks is only 60 us at
200 MHz, so a 3 ms wait would still have been long enough). I record it as unexplained, not as a cause.

The same anomaly shows at the end of the log: `finish()` waits `waitms(100)` between the closing line and `=== END ===`
(the program's own `finish()`, as in the other programs), and the log shows 16 ms (L204 40.101, L205 40.117). In BV-07, BV-09 and
BV-10 of the same batch the gap is 96 ms (the 4 ms difference being line transmission). So in this run the program's
timed waits ran at about a sixth of the programmed time (the engine wait of "100 ms" at about 3 ms is the same kind of
shortfall, larger). A wait shorter than the engine's run would declare every engine lost even though it works. This points
at a time-base problem in this one run (the `clkfreq` the waits use against the chip's real clock), not at the engine design,
but I could not verify it: the log has no `clkfreq`, and an engine that never starts would look the same.

**Candidate causes I could not tell apart or test from the log** (a recompile and a bench probe are needed;
they are not mine to run):

1. The engine never reaches `wrlong #ENGINE_DONE, ptra` (hang in a `waitct1` after a CT1 target, the streamer, or
   the `pollxfi` wait).
2. The hub block `blk` the engine writes (`ptra`) is not the block `wait_done` polls.
3. The engine does not load (COGINIT image) for a reason that differs from BV-07's engine, which ran 120 of 120.

Whichever it is, the run is a rig failure: **VOID, NO VERDICT, nothing about the chip is concluded.**

## 3. Reference frame

No quantity was measured. Nothing is compared to any reference. The design's frames (offsets from the marker's
sample, capture start by XINIT at CT1 target) are untested by this run.

## 4. Summary

| Arm | My verdict | Printed reproduced | VOID | Reference-frame concern |
|---|---|---|---|---|
| K capture control | FAILED, no row run | yes | yes | n/a (no data) |
| W pulse X=3, 4, 5, 7, 12 (5 verdicts) | NO VERDICT | yes | yes | n/a |
| W transition X=3, 4, 5, 7, 12 (5 verdicts) | NO VERDICT | yes | yes | n/a |
| N X=1, 2, 4, 16 (4 verdicts) | NO VERDICT | yes | yes | n/a |
| I pulse, transition, NCO, sawtooth (4 verdicts) | NO VERDICT | yes | yes | n/a |
| G transition, pulse, NCO frequency | NO VERDICT | yes | yes | n/a |
| Z NCO frequency, NCO duty | NO VERDICT | yes | yes | n/a |
| P transition RQPIN after a train | NO VERDICT | yes | yes | n/a |
| S frame 0, Y = 0 | NO VERDICT | yes | yes | n/a |

VOID list: the whole run (26 verdict lines). Cause: the first engine cog of every arm did not report done (section 2).

Points I could not reproduce: the 100 ms wait against the logged 3 ms (section 2); the root cause of the
engine failure.

## NOT CHECKED

- A recompile, the binary's hash, and whether the loaded image is the HEAD source.
- The engine's behaviour on the chip (no probe was available).
- Every arm's design, since no row ran.
