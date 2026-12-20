# BV-21 output-timing-3 (the re-run): first-reader analysis (2026-12-19)

First reader. `L<n>` is a line of `CB/bench/logs/headless_261219-210606.log`; `S<n>` a line of `CF/tests/test-bv-21-output-timing-3.spin2` (commit `9cedb626`); "first sitting" is `headless_261219-132635.log`, read in `BV-21.md`. Rows: VO-J-194 (one shape open, the reason for the re-run); VO-J-182, -186, -188, -196 (accepted as EF-393, -394, -396, -397; repeated here).

## 0. Run

| Item | Value |
|---|---|
| Binary | `test-bv-21-output-timing-3.bin`, 34,983 bytes, SHA-256 `c54c3894…51aa`; rebuilt here from the committed source, identical (`cmp`) |
| Board | P2 Edge, Rev C, N = 1, 200 MHz, PropPlug `P6yh4spg`, pnut-term-ts v1.1.4; nothing attached |
| Run | flash banner; capture control HELD (L36-L43); 316 report lines = N (L337); `=== END ===`; no RIG FAIL |

## 1. Verdicts

| Arm | Re-derived | Printed |
|---|---|---|
| Z VO-J-194, all four shapes, both reads | ZERO at p 1..23 | the same (L261-L287) |
| ZS VO-J-194, all four shapes | CLEARED; p E not cleared without a `WYPIN` | the same (L291-L297) |
| G, I, F, P | as in the first sitting | the same |

No arm is void.

## 2. The cause that voided the shape, and whether it is gone

The repository control rows left `$5A5A_A5A5` in Z before the first shape. They now run after the shapes, with a preparation row before the shapes and after each control. All four preparation reads are 0 (L255), all readings of the shape X `$0002_0003` Y 1 are alike and 0 (L260-L263), and its control holds (L259). The void is gone.

## 3. What the zeros mean: set ZS

Set ZS writes `$5A5A_A5A5` before every reading. All 84 seed runs read it back (L289). Readings, three alike at every point:

| Shape (X, Y) | p 0 (DIR low) | p 1, 2, 3 | p 5 | p 23 (400 clocks) | `DIRH`, no `WYPIN`, 400 clocks |
|---|---|---|---|---|---|
| `$0002_0003`, 1 | seed | seed | **0** | 0 | seed |
| `$0002_0003`, 3 | seed | seed | seed | 0 | seed |
| `$0000_0008`, 1 | seed | seed | **0** | 0 | seed |
| `$0000_0008`, 3 | seed | seed | seed | 0 | seed |

Read against the train on the pad (L291-L297; pad samples, the read's own sample as printed):

| Shape | last pad edge (a fall) | last read that returned the seed | first read that returned 0 |
|---|---|---|---|
| `$0002_0003`, 1 | 91 | 95 (p 3) | 97 (p 5) |
| `$0002_0003`, 3 | 97 | 97 (p 5) | 487 (p 23) |
| `$0000_0008`, 1 | 96 | 97 (p 3) | 101 (p 5) |
| `$0000_0008`, 3 | 112 | 101 (p 5) | 487 (p 23) |

- **The mode leaves Z alone at first and has set it to 0 by some time after the train.** For Y = 1 the change comes within a few clocks after the last pad fall. For Y = 3 the seed is still there at the last early read (the last fall itself at X `$0002_0003`, 11 clocks before it at X `$0000_0008`) and gone by 400 clocks, so a clear late inside the second of these trains is not excluded (corrected after the second read; the first wording said "when the train is over" for all four). At the same read offset after the `WYPIN` (d 10 for X `$0002_0003`, d 14 for X `$0000_0008`) the one-pulse shape reads 0 and the three-pulse shape still reads the seed. So the change is tied neither to the `WYPIN` nor to the first pulse; it moves with the length of the train. `DIRH` does not cause it.
- How close the points bound it: for Y = 1, between 4 and 6 clocks after the last fall at X `$0002_0003` and between 1 and 5 at X `$0000_0008`, in the program's printed read samples. The read's delay against the pad is not calibrated, so no clock is claimed. For Y = 3 only "after the p 5 read and by 400 clocks".
- Not shown: whether the event is Y reaching 0 or IN rising (SD:3982 puts them together); X and Y other than these; a second train.

**Consequence for the unseeded rows, here and in EF-395.** Their 0 at p 1 to 3 (p 1 to 5 for Y = 3) is the value the row before left, not a value the mode gives; for Y = 1 from p 5 on, and at 400 clocks in every shape, 0 is the mode's own. The first sitting's voided log fits: its p 1 read the seed in run 1 and 0 in the later runs, each of which followed a finished train. EF-395's readings are right; its heading reads as if the mode returned 0 during the train, and that is now shown to be wrong as a general statement. EF-399 already recorded the same from the other side (a repository value kept "until the train's end").

## 4. Repeated arms

A diff of the two reports shows no changed value in arms G, I, F and P, and none in arm Z's three sound shapes. The `*` cells of arm G (first edge at X 4, 8, 12, start S2) repeat too.

New in the print, arm G set C (after an NCO run, L87-L161): the first six edges are one clock apart, from sample 72 on, in every row, twin and release. With `WXPIN` before the `WRPIN` the count grows by one for each clock the `WYPIN` is later (33 + j), which is an edge on every clock from 72 to about the `WYPIN`'s pad sample (103 + j). With `WXPIN` after it the count is smaller (17-18, 15-16, 12-13, 11-12 for X 3, 4, 8, 12). So the pin toggles on its own from the `WRPIN` until the `WYPIN`. That fills part of EF-393's "not shown: what the later edges are". Why is not shown; a count left in the pin by the NCO run is a guess the log does not test. Only the first six edges are printed, so "every clock" beyond them is inferred from the count.

## 5. Second read

`BV-21-rerun-second-read.md`: every verdict agrees. Its two corrections to §3 (the Y = 3 window; which unseeded zeros are leftovers) are taken in above.

## 6. Registers

VO-J-194: DONE (EF-395 and EF-409). EF-409 partly supersedes EF-395's heading clause; EF-395 itself is frozen and not edited. The set C edges and the second sitting of EF-393, -394, -396 and -397 are recorded in the re-run section's note.
