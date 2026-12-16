# BV-04a hub-fifo, re-run 3: first-reader analysis (2026-12-15)

First reader of the re-run. Verdicts re-derived from the raw printed values against the pre-registered contract (header, ARM TABLE, rig-review rounds 5-7); the printed VERDICT lines were read last. Nothing is filed, staged or committed.

- Log (`L<n>` = file line): `bench/logs/headless_261215-213800.log`, 169 lines.
- Program `tests/test-bv-04a-hub-fifo.spin2`: not in `git status` (clean against HEAD `61058d90`). Build `bench/build/test-bv-04a-hub-fifo.bin` is 31,871 bytes (`ls -l`), the figure in `bench/run-summary.md` and in rig-review rounds 6 and 7. No binary hash in the log (not checked).
- Changed since re-run 2: arm R only (k = 0..127, a control streamer, a 32-clock fill wait for the blocks, extent and source classes; rig-review rounds 5-7). Arms P, U, T, K, L, M are untouched; they are compared with `headless_261215-181046.log` (`BV-04a-rerun2.md`).
- Board: one board, P2 Edge, Rev C, as in the earlier reads (N = 1). Pins: none driven (section 10).
- Scripts, in the scratchpad (`python3 -I`): `/tmp/claude-1000/s/525132025012/scratchpad/r3/check_bv04a.py <log> <previous log>` (integrity; arm R differences, extent, period and source from the printed rows; arms P, U, T, K, L, M re-derived from their raw values; per-arm line comparison with the previous log) and `/tmp/claude-1000/s/525132025012/scratchpad/r3/cmp_logs.py <new> <old>`.

## 0. Log integrity

| Check | Value |
|---|---|
| `--- end of report` | 1 (L164): `143 lines above` |
| Lines counted (title L21 to last VERDICT L163) | 143 = claimed (script) |
| `=== END ===` | present (L165), detected (L166) |
| `[CUT]` | 0 |
| Timestamps | none out of order; 0.42 s from the download's end (21:38:01.600) to END (21:38:02.022) |
| Download | completed (L18) |
| Build size | 31,871 bytes = run-summary and rig-review |

Replication, arm by arm against re-run 2 (`check_bv04a.py`, section "line-for-line"): U, T and L are line for line the same (0 differing lines). P differs only in B's address (`$7200` against `$6580`) and the raw GETPTR after read 17 that carries it; every GETPTR - B value is the same. K differs in the absolute clocks, which rotate with the load's hub phase (block at K: `29 28 27 26 25 24 31 30` against `31 30 29 28 27 26 25 24`); the differences, K + u less K, are +1 at every k in both loads. M differs only in the printed `GETPTR - W / R` absolute values of the legs, which carry the load address (as in re-run 2). R is the redesigned arm.

## 1. Summary

| Arm | Verdict (re-derived) | Printed agrees | Against re-run 2 | VOID | VO row |
|---|---|---|---|---|---|
| **R one RDLONG, streamer pulling the FIFO** | **DELAYED** (64 of 128 k, never shorter) | yes | DELAYED (10 of 26 k) | no | VO-J-121 |
| **R extent** | **NOT-ENDED** by the pre-registered order (last delayed k 119, within the last 32); the raw rows repeat with period 32 four times (section 2) | yes | not asked | no | VO-J-121 |
| **R source** | **FIFO-PULL** (the immediate-command streamer delays nothing, at 128 of 128 k and 8 of 8 block phases) | yes | not asked | no | VO-J-121 |
| P GETPTR after RDFAST wrap | LINEAR (5 of 5 runs) | yes | identical | no | VO-J-094 |
| U RDFAST block 1 at B + u, u = 1..3 | END-OF-BLOCK-TO-BASE for each | yes | identical | no | VO-J-115 |
| T RFLONG at once after a no-wait RDFAST | TAKES-NOTHING | yes | identical | no | VO-J-120 |
| K SETQ block at K + u, u = 1..3 | LONGER-EVERY-PHASE (+1 at every k), data AS-ADDRESSED | yes | same (clocks rotate) | no | VO-J-122 |
| L0, L1, L2, L3 | EVENT | yes | identical | no | VO-J-125 |
| L4 | LATE-EVENT | yes | identical | no | VO-J-125 |
| L S1, S2 sub-readings | NO-EVENT, NO-EVENT (the event follows the address) | yes | identical | no | VO-J-125 |
| M1 RFLONG after WRFAST, next writes | TAKES-NOTHING | yes | identical | no | VO-J-119 |
| M2 WFLONG after RDFAST | write NO-WRITE-SEEN (not excluded: outside R and W); reads TAKES-NOTHING | yes | identical | no | VO-J-119 |

VOID list for this log: none.

## 2. Arm R, one RDLONG while the streamer pulls the FIFO (the focus; VO-J-121; L75-L106)

**What the arm does.** After a hub read (fixes the cog's hub phase) and a blocking `RDFAST #0`, mode MR_STR starts the streamer (`SETXFRQ $4000_0000`, `XINIT $B001_FFFF`: RFLONG, D[23] = 0 so no pin, count `$FFFF`, EF-143's two values); mode MR_IMM starts it with the immediate command `$7001_FFFF` (D[31:28] = %0111 for %1011; same rate, no FIFO data, FIFO stays loaded and idle). Then `WAITX k` and one RDLONG (or a 64-long SETQ block), GETCT to GETCT. Late cells: `WAITX 200 + k`, no streamer, FIFO full and idle (200 is a multiple of 8, so the same hub phase). The pulling and imm blocks start 32 + k clocks after the XINIT (the fill is over). The program prints run 1's cells and gates that all three runs agree; runs 2 and 3 are not printed.

**Raw (run 1; L79-L91).**

| Row | k = 0..7 |
|---|---|
| no RDFAST, single | 14 13 12 11 18 17 16 15 |
| late single | 18 17 16 15 14 13 12 11 |
| late block (64 longs) | 79 78 77 76 83 82 81 80 |
| block 32 + k after the XINIT, streamer pulling | 143 142 141 140 163 162 161 160 |
| block 32 + k after the XINIT, imm streamer | 79 78 77 76 83 82 81 80 |

Single right after the RDFAST, k = 0..127 in four lines of 32: pulling streamer, every line `18 17 16 15 14 13 12 11 | 34 33 32 31 30 29 28 27 | 26 25 24 23 22 21 20 19 | 18 17 16 15 14 13 12 11`; imm streamer, every line `18 17 16 15 14 13 12 11` four times.

**Re-derived (script, from those rows).**
- d(k) = pulling single(k) less late single(k mod 8): `0` for k mod 32 in 0..7, `+16` in 8..15, `+8` in 16..23, `0` in 24..31, the same in all four 32-k periods (d(k) = d(k + 32) for k = 0..95, true). 64 of 128 k delayed, largest delay 16, no k shorter than late. The printed difference rows equal mine.
- dI(k) = imm single(k) less late single(k mod 8): 0 at all 128 k.
- Block: pulling less late: `64 64 64 64 80 80 80 80` at the eight phases; imm less late: 0 at all eight.
- + leg: the pulling block takes longer than the late block at 8 of 8 phases (D2 line L103 lists k = 0..7): held. - leg: the late singles over k = 0..7 take the clock set {11..18}, the same set as the no-RDFAST singles (the order differs: no-RDFAST k reads the late single's k + 4, so the RDFAST moves the hub phase): held. Control (POLLXRO read 1 in every streamer run and 0 in none that had no streamer): printed held (L102); the flag values are not printed (not re-derivable).
- Class: d > 0 at some k, never < 0: **DELAYED**. Extent by the pre-registered order: a delayed k (119) lies in the last 32 of the sweep, so **NOT-ENDED**, as printed. Source: dI = 0 everywhere and the imm block equals the late block: **FIFO-PULL**, as printed.

**What the extent reading does and does not say.** With the tail test removed the same data read RECURRING (a gap of 16 non-delayed k between delayed windows, none of one k). I do not change the class: the rule is pre-registered with NOT-ENDED first. What the raw rows add is that the sweep does not show an end of the delay: the 16-delayed-k window recurs at k = 8..23, 40..55, 72..87 and 104..119 with the same shape each time. Whether it goes on past k = 127 is not shown.

**Reference frame.** d(k) is a GETCT-to-GETCT clock count against the late single at the same k mod 8 (same instruction sequence, same RDFAST and hub read before it, WAITX 200 + k, no streamer). That reference could not produce the verdict by itself: a hub-phase mismatch between arm and late cell would put a difference at every k, and the arm is 0 at 64 of 128 k (k mod 32 in 0..7 and 24..31); the imm control runs the same RDFAST, SETXFRQ and an XINIT and is 0 at all 128 k, so the streamer starting, the NCO running and the instructions added in the engine are not the cause. The delay needs the FIFO pull (with this one immediate command; section 8).

**Alternatives and limits.** The sweep ends at k = 127. One streamer rate (EF-143's), one pulling command and one non-FIFO command. The streamer starts at the phase WAITX k sets, not at a controlled FIFO phase. Only run 1 is printed.

## 3. Arm P, GETPTR after an RDFAST wrap (VO-J-094; L35-L48)

Raw: B `$7200`, long i holds `$3C00_0000 + i`. Block count 1, runs 1-5: GETPTR - B after k = 14..21 reads is `56 60 64 68 72 76 80 84` (= 4k) in each; read 17 returned `$3C00_0000` (the wrap in the data), FBW 1. - leg (block count 0): the same GETPTR - B, read 17 returned `$3C00_0010`, FBW 0. + leg: the data wraps and FBW is set; control: GETPTR = B + 4k for k = 1..15: held.
Re-derived: after the wrap the data wraps and GETPTR keeps B + 4k (68 at k = 17): LINEAR in 5 of 5 runs. Agrees (L48).

## 4. Arm U, RDFAST block 1 at B + u (VO-J-115; L49-L65)

Raw (3 runs each): read i returns byte offset (u + i) mod 64 at the sampled reads 0..3, 60..67, 76..79 for u = 1, 2, 3 (script, every sampled position of every run), GETPTR - B = 80 + u, FBW 1. + leg (u = 0) wraps 63 to 0; - leg (block count 0) reads u..u+79 linearly: held.
Re-derived: the block read runs to the end of the 64-byte block B..B+63 and wraps to B: END-OF-BLOCK-TO-BASE for each u. A "64 bytes from the start" reading would read 61 62 63 64 at reads 60..63 for u = 1; not seen. Agrees (L65). Limit: sampled positions only.

## 5. Arm T, RFLONG at once after a no-wait RDFAST (VO-J-120; L66-L74)

Raw: + leg (blocking RDFAST, three RFLONGs) `$3C00_0000, 1, 2`; - leg (no-wait, WAITX #40, two RFLONGs) v1 `$3C00_0000`, v2 `$3C00_0001`; arm: v0 `$0000_0000` (the early read), v1 `$3C00_0000`, v2 `$3C00_0001`, GETPTR - B 8. D2: the early read was zero in 24 of 24 arm runs.
Re-derived: after the early zero read the next two reads are longs 0 and 1: TAKES-NOTHING. Agrees (L74). This arm reads inside EF-073's no-wait arming window on purpose (that early zero is what it measures); it is not the E7 release (no hub instruction follows the no-wait RDFAST).

## 6. Arm K, SETQ block at K + u (VO-J-122; L108-L119)

Raw (run 1): block at K + 0: `29 28 27 26 25 24 31 30`; K + 1, + 2, + 3: `30 29 28 27 26 25 32 31`; K + 4: `30 29 28 27 26 25 24 31`; one RDLONG at K: `16 15 14 13 12 11 18 17`, at K + 1: `17 16 15 14 13 12 19 18`; data AS-ADDRESSED printed 1 in every row.
Re-derived: K + u less K = +1 at every k for u = 1, 2, 3 (script); K + 4 has the clock set of K; the single at K + 1 is +1 at every k: LONGER-EVERY-PHASE, data AS-ADDRESSED. Agrees (L119). The load's phase rotates every absolute clock against re-run 2; the +1 does not.

## 7. Arm L and arm M (VO-J-125, VO-J-119; L120-L163)

L: (c1, c2) from the last run: L0, L1, L2, L3 `(1, 0)` EVENT; L4 `(0, 1)` LATE-EVENT; + legs `(1, 0)`; - legs and the $100 sub-readings S1, S2 `(0, 0)`; c0 = 0 everywhere; every block moved its longs (printed held). Re-derived by (c1, c2): as printed. The event follows the address (read side 3 EVENT and S1 NO-EVENT; write side L3 EVENT, L4 LATE-EVENT and S2 NO-EVENT). Only the last run is printed.
M1: arm runs 1-3 W[0..3] = A1, A2, `$7E00_0002`, `$7E00_0003`, the - leg's pattern; RFLONG value 0, Z 1, GETPTR - W 0: TAKES-NOTHING. M2: arm runs 1-3 R[0..2] unchanged, A3 in neither R (96 longs) nor W (16); v1 `$3C00_0000`, v2 `$3C00_0001`: NO-WRITE-SEEN (not excluded: a write outside R and W), reads TAKES-NOTHING. Legs held. Agree with L161 and L163. This is line for line re-run 2.

## 8. Alternatives, errata, pins

**Errata, for each instruction whose timing arm R relies on** (`p2kbArchSiliconErrata` E1-E7, the KB's `rdfast.yaml` note, ledger EF-073, EF-084, EF-086, EF-088, EF-208, EF-143):

| Instruction | Reading |
|---|---|
| `RDFAST #0` (blocking, D[31] = 0) | E7 and EF-084/086/208 concern the no-wait form (D[31] = 1) and a hub instruction started under 16 clocks after it; arm R never issues a no-wait RDFAST; the blocking form is the waiting form. Not in a window |
| `SETQ #63` + `RDLONG` block | E1 needs an ALTx/AUGS/AUGD or a pointer step between; SETQ sits directly before the RDLONG, destination a register, no PTRx step. Not in a window |
| `GETCT` | without WC only (E3 applies to WC, GETMS, GETSEC) |
| `SETXFRQ`, `XINIT`, `XSTOP`, `POLLXRO` | no erratum entry in the KB or the ledger; EF-143 is the reference for the pulling command, EF-149 (the XRO flag survives a restart) is handled by the clearing `POLLXRO` before the XINIT |
| arm T `RDFAST` no-wait + `RFLONG` | inside EF-073's no-wait arming window by design (it is the measurement); no hub instruction follows within 16 clocks |
| arm M `WRFAST`, `RDFAST #0` | no-wait WRFAST releases nothing (E7 text); M2's RDFAST is the blocking form |

No arm runs inside a documented erratum window except arm T, whose window is the thing it reads.

**Pins.** No pin instruction in the program. The streamer commands `$B001_FFFF` and `$7001_FFFF` both have D[23] = 0 (pin output off) and D[27:24] = 0 (no DAC); D[22:20] = %000 names pins 31..0 but with e = 0 none is driven. No DIR, OUT or smart-pin write. Nothing at P32 or above; the P0-P2 wire is not driven (not observable in the log).

**FIFO-PULL, what it means.** "Nothing is delayed unless the streamer takes FIFO data", with this one immediate command, at one rate. A different non-FIFO command could differ; the arm does not run one.

## 9. Unexplained observations (recorded, not chased)

1. Arm R: the delayed window for the single is `k mod 32` in 8..15 (+16) and 16..23 (+8) in this load, and was k = 16..23 (+16) and 24, 25 (+8) in re-run 2. The engine changed between the two (rig-review rounds 5 and 6: instructions before the WAITX); the 8-k move is not explained here, nor is the period of 32.
2. Arm R: the pulling block costs 64 clocks more at k = 0..3 and 80 more at k = 4..7 (the same blocks, 32 + k after the XINIT); re-run 2's block at k = 0..7 (not comparable: 32 earlier) cost 64 more at all eight.
3. Arm R: the pulling streamer's single is delayed in 16 of every 32 k, but never at k = 0..7 or 24..31 of a period.

## 10. Not checked

- Binary hash (none in the log). Operator facts from the dispatch.
- Arm R: runs 2 and 3 of every cell (gated by the program, not printed); the POLLXRO flag values; where, if anywhere, the delay ends beyond k = 127; other streamer rates, other non-FIFO commands, a controlled FIFO phase; the cause of the 32-k period.
- Arm L: only the last run is printed. Arm M: the legs' `GETPTR - W / R` absolute values.
- Process: no gate run; this file and the scratchpad scripts only.

## 11. Result table

| Arm | Re-derived verdict | VOID | Same as the printed verdict? |
|---|---|---|---|
| R class | DELAYED (64 of 128 k) | no | yes |
| R extent | NOT-ENDED (pre-registered order); raw rows recur with period 32 | no | yes |
| R source | FIFO-PULL | no | yes |
| P | LINEAR | no | yes |
| U, u = 1 | END-OF-BLOCK-TO-BASE | no | yes |
| U, u = 2 | END-OF-BLOCK-TO-BASE | no | yes |
| U, u = 3 | END-OF-BLOCK-TO-BASE | no | yes |
| T | TAKES-NOTHING | no | yes |
| K, u = 1, 2, 3 | LONGER-EVERY-PHASE (+1), AS-ADDRESSED | no | yes |
| L0, L1, L2, L3 | EVENT | no | yes |
| L4 | LATE-EVENT | no | yes |
| L S1, S2 | NO-EVENT, NO-EVENT (follows the address) | no | yes |
| M1 | TAKES-NOTHING | no | yes |
| M2 write / reads | NO-WRITE-SEEN / TAKES-NOTHING | no | yes |

## 12. EF candidates (one-line claims; none filed)

Strength for every line: one board (P2 Edge, Rev C), the run of 2026-12-15 21:38 (run 1 printed, the program gates that three runs agree), bare board, no pins driven, 200 MHz.

1. **R (new, delay).** "With a pins-off streamer pulling the FIFO (blocking `RDFAST #0`, `SETXFRQ $4000_0000`, `XINIT $B001_FFFF`), one RDLONG issued k clocks after the XINIT takes 16 clocks longer than with the FIFO idle at k mod 32 = 8..15 and 8 clocks longer at 16..23, and no longer at 0..7 and 24..31, the same in each of the four 32-k periods over k = 0..127 (64 of 128 k delayed, none shorter); a 64-long block started 32 + k clocks after the XINIT takes 64 more at k = 0..3 and 80 more at k = 4..7." Replicates re-run 2's direction (delay, in multiples of the 8-clock rotation); the window's position differs by load/engine.
2. **R (new, source).** "With the same RDFAST and the streamer running on an immediate command (`XINIT $7001_FFFF`, no FIFO data), no single RDLONG at any of k = 0..127 and no 64-long block at any of 8 phases is delayed against the FIFO-idle cells: the delays need the FIFO pulled." One immediate command, one rate.
3. **P.** "After an RDFAST block-count-1 wrap, GETPTR keeps B + 4k (68 at k = 17) while the data wraps to long 0 (5 of 5 runs, two loads)."
4. **U.** "RDFAST block count 1 at B + u (u = 1..3) reads to the end of the 64-byte block then wraps to B: read i returns byte (u + i) mod 64, GETPTR - B = 80 + u after 80 reads (3 of 3 runs per u, two loads)."
5. **T, K, L, M.** As the first read `BV-04a.md`; each replicated line for line in two loads (K's absolute clocks rotate with the hub phase, its differences do not).
6. **L (with BV-02 G).** "SE1 events from a LUT write become visible about one instruction later than those from a LUT read (BV-02: poll +2 against +1; BV-04a: a block write watching the last long reads LATE-EVENT)." Unchanged from re-run 2.
