# BV-04a hub-fifo, re-run 2: first-reader analysis (2026-12-15)

First reader of the re-run. Verdicts re-derived from raw values against the pre-registered contract; printed VERDICT lines were in view. Nothing is filed.

- Log (`L<n>` = file line): `bench/logs/headless_261215-181046.log`, 149 lines.
- Program `tests/test-bv-04a-hub-fifo.spin2`: clean in `git status`, last commit `f47e9e69` (17:50, before the 18:10 run): HEAD ran. Changed since the first run: arm R only (the streamer pulls the FIFO, EF-143's two values; the block is 64 longs); rig review round 4 in `rig-review/BV-04a.md`.
- First run for replication: `headless_261215-160306.log` (`BV-04a.md`, `BV-04a-second-read.md`). Board P2-EC, Rev C, N = 1 (dispatch).
- Script: `/tmp/claude-1000/s/525132025012/scratchpad/r2c/check_r2.py` (integrity; arm R differences; arm U byte model; arm K differences); the timestamp-stripped diff of the two logs (shell).

## 0. Log integrity

| Check | Value |
|---|---|
| `--- end of report` | 1 (L144): `123 lines above` |
| Lines counted (title L21 to last VERDICT L143) | 123 = claimed (script) |
| `=== END ===` | present (L145), detected (L146) |
| `[CUT]` | 0 |
| Timestamps | 140 stamped lines, none out of order; run 1.4 s |
| Download | completed (L19) |

## 1. Summary

| Arm | Verdict (re-derived) | Printed agrees | First run | VOID | VO row |
|---|---|---|---|---|---|
| P GETPTR after RDFAST wrap | LINEAR | yes | identical (addresses only) | no | VO-J-094 |
| U RDFAST block 1 at B + u, u = 1..3 | END-OF-BLOCK-TO-BASE for each | yes | identical | no | VO-J-115 |
| T RFLONG at once after no-wait RDFAST | TAKES-NOTHING | yes | identical | no | VO-J-120 |
| **R one RDLONG, streamer pulling the FIFO** | **DELAYED** (at 10 of 26 k, never below) | yes | NO VERDICT (VOID, + leg failed) | **no longer** | VO-J-121 |
| K SETQ block at K + u, u = 1..3 | LONGER-EVERY-PHASE (+1 clock at every k), data AS-ADDRESSED | yes | identical | no | VO-J-122 |
| L0 read $1FC, SETQ2 #3 WRLONG $1FC | EVENT | yes | identical | no | VO-J-125 |
| L1 read $1FF, SETQ2 #3 WRLONG $1FC | EVENT | yes | identical | no | VO-J-125 |
| L2 read $1FC, SETQ2 #5 WRLONG $1FA | EVENT | yes | identical | no | VO-J-125 |
| L3 write $1FC, SETQ2 #3 RDLONG $1FC | EVENT | yes | identical | no | VO-J-125 |
| L4 write $1FF, SETQ2 #3 RDLONG $1FC | LATE-EVENT | yes | identical | no | VO-J-125 |
| L S1, S2 sub-readings ($100 blocks) | NO-EVENT, NO-EVENT; the event follows the address (read side 3 vs 0, write side 1 vs 0) | yes | identical | no | VO-J-125 |
| M1 RFLONG after WRFAST, next writes | TAKES-NOTHING | yes | identical | no | VO-J-119 |
| M2 WFLONG after RDFAST | write NO-WRITE-SEEN (not excluded: outside R and W); reads TAKES-NOTHING | yes | identical | no | VO-J-119 |

Replication: a stripped-timestamp diff of the two logs shows only the header lines, B's address (`$6580` against `$64C0`) and the `GETPTR - W / R` absolute differences that track the load address, and arm R. Every other arm is line-for-line the same raw.

VOID list for this log: none.

## 2. Arm R, one RDLONG while the streamer pulls the FIFO (the focus; VO-J-121; L74-L86)

**What changed and what the arm reads.** After a blocking RDFAST (from a hub read that fixes the cog's hub phase), mode MR_STR starts the streamer (`SETXFRQ $4000_0000`, `XINIT $B001_FFFF`, RFLONG, D[23] = 0 so no pin, count `$FFFF`: EF-143's two values), then WAITX k, then one RDLONG (or SETQ #63 and a 64-long block), GETCT to GETCT. `XSTOP` runs after the second GETCT (S:2073-2113). Late cells: WAITX 200 + k, no streamer (the FIFO never read, full and idle). The 2 clocks of TEST/SETXFRQ/XINIT run or skipped are the same in every mode, so a cell's k phase matches the late cell's.

**Raw (run 1; the program gates that every compared cell is the same in every run, 3 runs).**

| Row | k = 0..7 |
|---|---|
| no RDFAST, single | 16 15 14 13 12 11 18 17 |
| late single | 18 17 16 15 14 13 12 11 |
| late block (64 longs) | 79 78 77 76 83 82 81 80 |
| block right after RDFAST, streamer on | 143 142 141 140 147 146 145 144 |

Single right after the RDFAST, streamer on, k = 0..25: `18 17 16 15 14 13 12 11 | 18 17 16 15 14 13 12 11 | 34 33 32 31 30 29 28 27 | 26 25`.

**Differences re-derived (script).** Block less late block at each k: +64 at all eight phases. Single less late single at k mod 8: 0 for k = 0..15; +16 for k = 16..23; +8 for k = 24 and 25 (26 - 18 = 8, 25 - 17 = 8). nUp = 10, nDown = 0. The printed difference row equals mine. Late single and no-RDFAST multisets are both {11..18}.

**Legs.**
- + leg (streamer-on block takes longer than the late block at one k in 0..7 at least, every run): +64 at 8 of 8 k: held. This is the first run's failing leg, now firing: with the streamer pulling, the block is 64 clocks longer at every phase (8 of 8).
- - leg (the late single RDLONGs over k = 0..7 take the same set of clocks as with no RDFAST): {11..18} against {11..18}: held. The per-k values are offset by 2 (late 18 against no-RDFAST 16 at k = 0): the RDFAST itself shifts the phase of the later read, which is why the leg compares sets and the arm compares cells of identical instruction sequence.
- D2 (the block waited at all k = 0..7): printed, agrees with the +64.

**Verdict re-derived.** d(k) > 0 at 10 k, d(k) < 0 at none, runs agree (gated): **DELAYED**. Agrees with L86 ("10 of the 26 k").

**What the verdict means and does not mean.**
- The delay is not at every k. Single reads at k = 0..15 took exactly the late clocks (no delay); at k = 16..23 +16; at k = 24, 25 +8. The effect depends on how long after XINIT the read is issued, not on k mod 8 (the eight phases at 16..23 all read +16). The program's outcome (some k, never lower) is DELAYED; the reading "a single RDLONG is delayed by the pulled FIFO" holds for k >= 16 in this sweep, and is not shown for k < 16 (the streamer may not have begun pulling hub data by then; the sweep stops at k = 25, so where the delay ends is not shown).
- Whether the delay is the FIFO taking the slice or the streamer's start (XINIT, NCO) itself: no control runs the streamer with the FIFO idle, so the attribution to the FIFO rests on the + leg (block delayed with the streamer on) and EF-143, not on a control of this program.
- The streamer's rate (one RFLONG per NCO rollover at `$4000_0000`) is EF-143's only.

**VOID or not.** Not VOID: both legs held; the first run's cause (FIFO filled before the access began) is the mechanism the redesign removed.

**Alternative paths and reference frame.** Clocks are GETCT to GETCT around the access: each carries a fixed GETCT overhead which cancels in d(k). The late and arm cells differ in WAITX 200 against the streamer, and share an RDFAST and a hub read before it, so they have the same hub phase (200 = 25 x 8). The arm's FIFO phase at the read is whatever WAITX k set; not controlled. VO row VO-J-121: the answer is DELAYED with the k >= 16 qualification above.

## 3. Arm P, GETPTR after an RDFAST wrap (VO-J-094; L34-L45)

Raw: B `$6580`, long i holds `$3C00_0000 + i`. Block count 0 (- leg): GETPTR - B after k = 14..21: 56 60 64 68 72 76 80 84 (= 4k), read 17 returned `$3C00_0010`, FBW 0. Block count 1, runs 1-5: the same GETPTR - B (56 .. 84), read 17 returned `$3C00_0000` (the wrap in the data), FBW 1; raw GETPTR after read 17 = `$65C4` = B + 68. Legs: + read k returns long (k - 1) mod 16 and FBW set; - block count 0 reads long k - 1, no wrap, FBW clear; control GETPTR = B + 4k for k = 1..15: held.
Re-derived: after the wrap the data wraps but GETPTR keeps B + 4k (68 at k = 17), not the next long's address: LINEAR, all 5 runs. Agrees (L45). Alternative: GETPTR's value in a different reading (raw before any read 0). VO row VO-J-094.

## 4. Arm U, RDFAST block 1 at B + u (VO-J-115; L46-L64)

Raw (runs 1-3 identical per u): byte offsets at reads 0..3, 60..67, 76..79 and GETPTR - B: u 1: `1 2 3 4`, `61 62 63 0 1 2 3 4`, `13 14 15 16`, 81; u 2: `2 3 4 5`, `62 63 0 1 2 3 4 5`, `14 15 16 17`, 82; u 3: `3 4 5 6`, `63 0 1 2 3 4 5 6`, `15 16 17 18`, 83. + leg (u 0) wraps 63 -> 0; - leg (block count 0) reads u..u+79 linearly: held.
Re-derived (script): read i returns byte (u + i) mod 64 in every sampled position for u = 1, 2, 3: the read runs to the end of the 64-byte block B..B+63 and wraps to B (END-OF-BLOCK-TO-BASE). A 64-bytes-to-start reading would give bytes 61 62 63 64 1 2 3 4 for u 1 at reads 60..67; not printed. GETPTR - B = 80 + u (linear). Agrees (L64). Alternative: sampled positions only (0..3, 60..67, 76..79). VO row VO-J-115.

## 5. Arm T, RFLONG at once after a no-wait RDFAST (VO-J-120; L65-L73)

Raw: + leg (blocking RDFAST, three RFLONGs): `$3C00_0000, $...0001, $...0002`, GETPTR - B 12. - leg (no-wait, WAITX #40, two RFLONGs): v0 not read, v1 `$3C00_0000`, v2 `$3C00_0001`. Arm: v0 `$0000_0000` (the early read), v1 `$3C00_0000`, v2 `$3C00_0001`, GETPTR - B 8. D2: early read zero in 24 of 24 arm runs (3 runs x 8 phases).
Re-derived: after the early zero read the next two reads return longs 0 and 1: the early read took no long: TAKES-NOTHING. Agrees (L73). Alternatives: RFLONG at one delay only; B holds no zero long (so the zero is not data). VO row VO-J-120.

## 6. Arm K, SETQ block at K + u (VO-J-122; L87-L98)

Raw (run 1): block at K + 0: 31 30 29 28 27 26 25 24; K + 1, +2, +3: 32 31 ... 25; K + 4: 24 31 30 ... 25; one RDLONG at K + 0: 18 .. 11; at K + 1: 19 .. 12; data as addressed 1 (every run and phase).
Re-derived: block at K + u less K = +1 at every k for u 1, 2, 3 (script); K + 4 has the same set as K (multiset equal); one RDLONG at K + 1 is +1 at every k. LONGER-EVERY-PHASE by 1, data AS-ADDRESSED. Agrees (L98). VO row VO-J-122.

## 7. Arm L, SETQ2 block LUT access against SETSE1 (VO-J-125; L99-L123)

Raw (last run; (c0, c1, c2)): L0, L1, L2, L3 `0 1 0`; L4 `0 0 1`; + legs (one RDLUT, one WRLUT of $1FC) `0 1 0`; - legs ($100) `0 0 0`; S1, S2 `0 0 0`. Controls: c0 = 0 everywhere; every block moved its longs.
Re-derived by (c1, c2): (1, 0) EVENT for L0..L3; (0, 1) LATE-EVENT for L4; (0, 0) NO-EVENT for S1 and S2. Agrees. The sub-reading: event at blocks reaching a named address, none at the $100 block, on both sides: the event follows the address (read side 3 EVENT and 0 NO-EVENT against NO-EVENT at $100; write side 1 and 0 against NO-EVENT). The runs-agree gate is the program's; only the last run is printed.
Cross-check with BV-02 arm G (derived from the source, not printed): the single-access legs here have a JMP between the access and the first POLLSE1 (S:2211-2214, :2230), a poll two instructions after the action; L3 and L4 fall straight through to the poll one instruction after. A write's flag is first visible at +2 in BV-02 arm G (lag +2 for LUT writes, +1 for reads); here L4 (the watched address `$1FF` is the block's last long, written last) reads LATE-EVENT, as a flag that comes about one instruction late would. This is consistent, not a new test.
Alternatives: one block size per case; LUT addresses `$1FC..$1FF`/`$1FA`; only SE1. VO row VO-J-125.

## 8. Arm M, RFLONG after WRFAST; WFLONG after RDFAST (VO-J-119; L124-L143)

M1 raw: + leg (WRFAST, WFLONG X, A1, A2): W[0..3] = X, A1, A2, `$7E00_0003`. - leg (NOP, A1, A2): A1, A2, `$7E00_0002`, `$7E00_0003`. Arm runs 1-3 (RFLONG at once, then A1, A2): W[0..3] = A1, A2, `$7E00_0002`, `$7E00_0003` (the - leg's pattern); RFLONG value 0, Z 1, GETPTR - W 0. Re-derived: the writes land at W[0], W[1] as with a NOP: the RFLONG took nothing from the write sequence: TAKES-NOTHING (3 of 3). Agrees (L141).
M2 raw: + leg (WRFAST R, WFLONG A3): A3 at R[0]. - leg (RDFAST, NOP, two RFLONGs): R[0], R[1], A3 in neither R nor W. Arm runs 1-3 (RDFAST, WFLONG A3, RFLONG v1, v2): R[0..2] unchanged (`$3C00_0000..0002`), A3 found nowhere in R's 96 longs or W's 16; v1 `$3C00_0000`, v2 `$3C00_0001`. Re-derived: no write seen, and the reads return longs 0 and 1: write NO-WRITE-SEEN, reads TAKES-NOTHING. Agrees (L143). D2: 3 of 3 reported; the scan covered R (96) and W (16) and found the + leg's write.
Alternatives: the write may have gone outside R and W (stated); the printed `GETPTR - W / R` values of the legs (-26,432, -25,984) track the load address (-26,240 and -25,792 in the first run) and are not explained here; they are not gated. VO row VO-J-119.

## 9. EF candidates (one-line claims; none filed)

1. R: "With the streamer pulling the FIFO (RDFAST #0 blocking, SETXFRQ $4000_0000, XINIT $B001_FFFF, pins off), a 64-long SETQ block RDLONG takes 64 clocks longer than with the FIFO idle at every one of 8 hub phases, and a single RDLONG issued 16 to 23 clocks after the XINIT takes 16 clocks longer and 24 to 25 clocks after takes 8 longer (none longer for 0 to 15), 3 of 3 runs; the sweep stops at 25."
2. P: "After an RDFAST block-count-1 wrap, GETPTR keeps B + 4k (68 at k = 17) while the data wraps to long 0 (5 of 5 runs)."
3. U: "RDFAST block count 1 at B + u (u = 1..3) reads to the end of the 64-byte block then wraps to B (read i returns byte (u + i) mod 64), GETPTR - B = 80 + u after 80 reads, 3 of 3 runs."
4. T, K, L, M as the first-read `BV-04a.md` (each replicated line for line).
5. L (with BV-02 G): "SE1 events from a LUT write become visible about one instruction later than those from a LUT read (BV-02: poll +2 against +1; BV-04a: block write watching the last long LATE-EVENT)."

## 10. Not checked, unsure

- Arm R: where the delay ends beyond k = 25; whether the delay at k >= 16 is the FIFO or the streamer's own start (no FIFO-idle streamer control); the runs' agreement beyond run 1 is gated but only run 1 is printed.
- Arm L and M: only the last run is printed for L; the - leg `GETPTR` figures in M.
- Binary hash; operator facts from the dispatch.
- Process: no gate run; this file and the scratchpad script only; nothing staged or committed.
