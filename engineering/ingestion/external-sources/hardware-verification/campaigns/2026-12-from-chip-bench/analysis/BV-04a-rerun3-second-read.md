# BV-04a hub-fifo, re-run 3: second read

Second, independent reader. I did not open any `*-rerun3.md` file. Source `tests/test-bv-04a-hub-fifo.spin2` at HEAD 61058d90. Log `bench/logs/headless_261215-213800.log`. Verdicts re-derived from the raw printed values by `check04a.py` (scratchpad, `python3 -I`).

## 1. Log integrity

| Check | Result |
|---|---|
| `--- end of report: N` against my count (title `=== BV-04a` to the line before the end line) | 143 counted, 143 claimed: match |
| `=== END ===` present | yes |
| `[CUT]` | none |
| FAILED lines | 0 (21 lines end `-- held`) |
| Build size | `bench/build/test-bv-04a-hub-fifo.bin` 31,871 bytes; `run-summary.md:402` says 31,871 |
| Pins | none driven; the two streamer commands in arm R have D[23] = 0 and D[27:24] = 0 (no pin, no DAC). No pin at P32 or above |

## 2. Errata and ledger check (timed instructions)

- E7 (no-wait RDFAST, the next hub instruction within 16 clocks completes early; EF-084, EF-086, EF-088, EF-208). Which arms run a no-wait RDFAST: only arm T's arm and its - leg. Every other RDFAST is the blocking form (`RDFAST #0`), which releases nothing. In arm T's arm the RFLONG comes 2 clocks after a no-wait RDFAST, so it is inside the window. RFLONG is a FIFO read and is not in E7's list (RDLONG, RDWORD, RDBYTE, WRxxx, SETQ block, a waiting RDFAST). The zero it returns in 24 of 24 runs (`$0000_0000`; B holds no zero long) fits EF-073's "read before the first long returns zero". It also equals what E7 would return if it reached an RFLONG, "the previous hub read's long": in the engine source (`etn`) that previous hub read is `rdlong tn_x, ptra`, the block's done flag, which is 0 until the engine finishes. So the two readings are not separated by v0. Arm T is in-window by construction. The later reads at 42 clocks are outside the window, and they are what the verdict rests on.
- EF-141 (a SETQ2 block past LUT `$1FF` wraps): every arm-L block ends at `$1FF` (`$1FC..$1FF`, `$1FA..$1FF`), so the wrap is not engaged.
- E1 (ALTx/AUGx between SETQ and a PTRx-stepping block): no PTRx step is used.
- EF-143 (streamer-pulled FIFO delays a 64-long SETQ block by 48..72): arm R's pulling block is longer than the late block by 64 (phases 0..3) and 80 (phases 4..7). 80 is above EF-143's range; the configuration differs (a block started 32 + k clocks after the XINIT, here), so I do not call it a disagreement. The + leg only needs "longer", which holds.
- EF-186 (+1 clock for a long crossing a hub long boundary): arm K's + leg reproduces +1 at all eight phases.
- E3, E6: not engaged (no GETCT WC, no DAC-noise pin).

## 3. Arms

Normalization first: clocks are GETCT to GETCT around the instruction (a 2-clock GETCT stamp pair; the smallest single RDLONG reads 11), counted in CT clocks. GETPTR is printed as GETPTR - B in bytes, B 64-byte aligned.

### P, VO-J-094 (GETPTR after an RDFAST block wrap)

Raw: five arm runs identical. GETPTR - B after k = 14..21 reads: 56 60 64 68 72 76 80 84 (= 4k). WRAPPED would give 56 60 0 4 8 12 16 20. Read 17 returned `$3C00_0000` (long 0: the data did wrap), FBW 1. - leg (block count 0): the same GETPTR series, read 17 returned `$3C00_0010` (long 16), FBW 0. Control held.

My class LINEAR, same as printed. GETPTR keeps adding bytes read (`B + 4k`) after the data has wrapped. Only k = 14..21 is printed, so the k = 1..15 control is checked by me at k = 14 and 15 only.

### U, g4-4 (RDFAST block count 1 at B + u)

Raw (three runs identical per u): reads 60..67 are `61 62 63 0 1 2 3 4` (u 1), `62 63 0 1 2 3 4 5` (u 2), `63 0 1 2 3 4 5 6` (u 3); reads 76..79 `13 14 15 16`, `14 15 16 17`, `15 16 17 18`; GETPTR - B = u + 80; FBW 1. I generated the four candidate sequences for each u and compared them with all printed windows: only END-OF-BLOCK-TO-BASE (bytes u..63, then 0, 1, ...) matches, for u = 1, 2 and 3; the four candidates are pairwise different within 80 reads. Same as printed. + leg (u 0: 0..63 then 0..15) and - leg (count 0: u..u+79) held. Normalized against byte offsets from B (byte - `$80`).

### T, g3-24 (an RFLONG at once after a no-wait RDFAST)

Raw, last run: arm v0 `$0000_0000`, v1 `$3C00_0000`, v2 `$3C00_0001`, GETPTR - B 8; the - leg (no early read) v1 `$3C00_0000`, v2 `$3C00_0001`, GETPTR - B 8; + leg blocking, three reads, longs 0, 1, 2. v0 = 0 in 24 of 24 arm runs.

Class TAKES-NOTHING, same as printed: the early read returns zero and the two reads after it are the same longs 0 and 1 as with no early read, GETPTR unmoved. Only the last run's values are printed; "every run and phase" is the program's. See the E7 note above: the early read is inside the window by design, and v0 = 0 does not tell EF-073's zero from E7's "previous hub read" (the done flag, also 0). The verdict does not depend on which, because it reads v1 and v2 at 42 clocks.

### R, g1 hub_fifo (one RDLONG while the streamer pulls the FIFO)

I rebuilt both 128-k arrays and the late-single table. My d(k) = pulling single(k) - late single(k mod 8), and dI(k) the same for the imm streamer, equal the printed rows exactly.

- d(k) over k = 0..31, repeated four times: 0 for k 0..7, 16 for k 8..15, 8 for k 16..23, 0 for k 24..31. It is exactly periodic with period 32 over 0..127. 64 of 128 k are delayed (k 8..23, 40..55, 72..87, 104..119), none negative, largest delay 16 clocks.
- dI(k) = 0 at every k; the imm block (79 78 77 76 83 82 81 80) equals the late block at every phase. The pulling block is 64 longer at phases 0..3 and 80 longer at phases 4..7 (the + leg's D2: every phase waited).
- - leg: the no-RDFAST singles and the late singles are the same set {11..18}.
- Classes: DELAYED, same as printed (64 of 128 k). Source FIFO-PULL, same as printed (dI 0 everywhere, imm block = late block).
- Extent: the printed NOT-ENDED follows the pre-registered rule (a delayed k, 119, lies in the last 32 of the sweep). By the data the delay is not a window that fails to end: it recurs with period 32, 16 delayed k then 16 clear, four times. RECURRING with a 32-clock period is the better description; the rule's order made NOT-ENDED win. Whether it continues past 127 is not shown.
- Normalization: each delay is the arm's GETCT-to-GETCT clocks less the late single's at the same hub phase (k mod 8) with no streamer and the FIFO idle and full. The imm and pulling streamers run the same NCO rate ($4000_0000) and differ only in D[31:28] of the XINIT command.
- Only run 1's rows are printed. The program's "the same in every run" for the cells is not re-derivable (see section 6).

### K, g2-2 (SETQ block RDLONG at K + u)

Raw run 1 (k = 0..7): block at K+0 29 28 27 26 25 24 31 30; K+1, K+2, K+3 30 29 28 27 26 25 32 31; K+4 30 29 28 27 26 25 24 31. Differences of K+u less K+0 at k = 0..7: all 1, for u = 1, 2, 3. The single RDLONG at K+1 less K: all 1. K+4 uses the same set of clocks as K+0 ({24..31}), so the - leg holds. Data AS-ADDRESSED printed 1.

Class LONGER-EVERY-PHASE (+1) for u = 1, 2, 3, same as printed. Consistent with EF-186's +1 for a single access and with EF-144's one clock per long: the block is 12 longs and costs one extra clock, not one extra per long.

### L, g4-25 (SETQ2 block LUT access against SE1)

(c0, c1, c2) last run: L0 (read `$1FC`, block `$1FC..$1FF`) 0 1 0; L1 (read `$1FF`) 0 1 0; L2 (read `$1FC`, block `$1FA..$1FF`) 0 1 0; L3 (write `$1FC`, block hub to LUT `$1FC..$1FF`) 0 1 0; L4 (write `$1FF`, same block) 0 0 1. Single RDLUT and WRLUT of `$1FC`: 0 1 0. Singles at `$100`: 0 0 0. Blocks at `$100` (S1, S2): 0 0 0. Controls held.

Classes as printed: L0..L3 EVENT, L4 LATE-EVENT, S1 and S2 NO-EVENT; the event follows the address on both sides. L4's event shows one POLLSE1 later than the single write's: with the block writing one long per clock, `$1FF` is its last long, so a late flag fits; the program does not test the cause. Only the last run is printed.

### M, g5-18 (RFLONG after WRFAST; WFLONG after RDFAST)

M1 arm, three runs identical: W[0..3] = A1, A2, `$7E00_0002`, `$7E00_0003`; the RFLONG returned `$0000_0000`, Z 1, GETPTR - W 0. The - leg (NOP for the RFLONG) gives the same W. + leg: W[0..2] = X, A1, A2. So the RFLONG after WRFAST took nothing: TAKES-NOTHING, same as printed. Not separated: the RFLONG here comes straight after a write FIFO is started, so a zero read could be "no read data in write mode" or the early-read zero of EF-073; the arm does not tell them apart.

M2 arm, three runs identical: R[0..2] unchanged (`$3C00_0000..2`), A3 found in neither R's 96 longs nor W's 16, v1 `$3C00_0000`, v2 `$3C00_0001`, GETPTR - R 8. + leg: A3 at R[0]. Write NO-WRITE-SEEN (not excluded: a write outside R and W), reads TAKES-NOTHING; same as printed.

## 4. Unexplained observations (recorded, not chased)

1. Arm R: the pulling block's excess is 80 clocks at phases 4..7, above EF-143's 48..72; likely a different start phase relative to the XINIT, not tested.
2. Arm R: k 0..7 are not delayed although the FIFO is filling then (the pulling single equals the late single there).
3. Host stamps: the 100 ms before `=== END ===` reads 96 ms (see the BV-03 note); no figure here uses wall time.

## 5. Results

| Arm | Verdict (mine) | VOID |
|---|---|---|
| P, VO-J-094 | LINEAR (GETPTR - B = 4k for k = 14..21 after the data wrapped; WRAPPED excluded) | no |
| U, g4-4 | END-OF-BLOCK-TO-BASE for u = 1, 2, 3 | no |
| T, g3-24 | TAKES-NOTHING (early zero read in 24 of 24; later reads longs 0, 1); the early read is inside the E7 window by design and v0 = 0 does not separate EF-073 from E7 | no |
| R, g1 hub_fifo | DELAYED (64 of 128 k, up to 16 clocks, period 32); source FIFO-PULL; extent printed NOT-ENDED by rule, data show RECURRING with period 32 | no |
| K, g2-2 | LONGER-EVERY-PHASE, +1 clock, u = 1, 2, 3, data AS-ADDRESSED | no |
| L, g4-25 | L0..L3 EVENT, L4 LATE-EVENT (one poll late), S1 and S2 NO-EVENT; the event follows the address | no |
| M, g5-18 | M1 TAKES-NOTHING; M2 write NO-WRITE-SEEN (R and W only), reads TAKES-NOTHING | no |

## 6. VOID list

None.

## 7. Points I could not reproduce

- R, K, L, T print run 1 or the last run only. The pre-registered "every cell the same in every run, else INCONCLUSIVE" gate is the program's; I verified the printed run's values, not the other two runs.
- P (5 runs), U (3 runs per u) and M (3 runs) print every run: reproduced.
- P: k = 1..13 of the control (GETPTR = B + 4k before the wrap) are not printed; I checked k = 14 and 15.
- R extent: I get RECURRING with period 32; the printed class is NOT-ENDED. The difference is the rule's precedence, not a data disagreement.

## 8. Re-running my script

```
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/sr3/check04a.py \
  /workspaces/P2-Knowledge-Base/engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-213800.log
```
