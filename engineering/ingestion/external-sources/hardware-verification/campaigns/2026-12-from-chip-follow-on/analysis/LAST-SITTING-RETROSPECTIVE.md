# The last sitting, 2026-12-22: retrospective

**A first read, by the arbiter.** No result here is accepted yet: acceptance needs the per-program analysis (`BV-NN.md`) and
a fresh second reader, and only then an EF entry. Logs: `campaigns/2026-12-from-chip-bench/bench/logs/`
`headless_261222-155831` to `-160031`; one board, 200 MHz except in BV-30.

## How the sitting went

- Eleven of eleven loads ended at END on the first try; no retry, resume or rewiring. 15:58:30 to 16:00:47, under 2.5 minutes.
- Every `.bin` size is the reviewed one. In every log the lines counted equal the number the program says it printed.
- No leg or control failed in any log, and no row came out NO VERDICT. The wire read FOUND before and after BV-35's DAC arm.
- `pnut-term-ts` was v1.1.4. No effect seen.

## What the runs say

| Row | Program | Reading |
|---|---|---|
| VO-J-197, 201 | BV-28 | A named, stopped cog 1..7 started in every case. With every other cog running, C was 1 for the odd cogs and 0 for the even ones; with cogs 1..7 all free, 0 for all. Spin2 `COGINIT()` and `COGSPIN()` return that C in bit 31, so a successful start of cog 1, 3, 5 or 7 can return a negative value. "Every other cog running" is this rig's case, not the condition: EF-297 read C 1 for cog 3 with cogs 5 and 7 free. Every named case held (EF-297, EF-386, these) fits EF-386's reading: C is the answer of the new-cog search that D[0] would select, for an odd id "no wholly free even/odd pair". No document states it. Not run: a named cog that is already running. |
| VO-J-202 | BV-28 | `GETPTR` survives the `COGINIT` of the same cog: buffer start plus the bytes written, for 1, 4 and 1000 bytes. |
| VO-J-203 | BV-28 | A pending `ALTD` never altered the new program's first instruction: running or stopped cog, D[5] 0 and 1, 8 phases, 3 runs. |
| VO-J-213 | BV-28 | `WAITMS(15_000)` at 200 MHz returns at once (328 clocks, the same as `WAITMS(0)`). `WAITMS(5_000)` waits 5,000 ms. |
| VO-J-200 | BV-31 | A released `WRLONG` is lost when the next instruction is a `RDLONG` of another long, a `RDBYTE`, a `WRLONG` to another long or a `SETQ` block read. It lands when that is an `RFLONG` or a `NOP`. `WRLONG` to the same long: **open**, see below. |
| VO-J-063 | BV-32 | The two parts of a crossing word or long land one clock apart, reads and writes alike. No half-done write was seen by a crossing read. The reads alone give 0 to 2; that it is 1 also rests on SD:2999. |
| VO-J-206 | BV-32 | One rule fits all 512 cells: a `RDLONG` of slice s after a `GETCT` that read p (mod 8) takes 9 + ((s - p - cog - 4) mod 8) clocks. |
| VO-J-204 | BV-33 | Largest error over the table and 4,096 random points each, in LSB: `QROTATE` 1.03, `QVECTOR` length 0.64, angle 1.15 (about the same from length 16 up, and mostly low), `QLOG` 0.68, `QEXP` 2.38 (below 1 until the result passes 2^30). Largest seen, not bounds; the edge cases printed beside them reach 1.14 for `QROTATE` and 0.96 for `QLOG`. With x = `$8000_0000`, `QROTATE` and `QVECTOR` returned 0 for both results in all four cases run. |
| VO-J-205 | BV-34 | Clocks from the start of the instruction that makes the event to the start of the one after the wait, fixed at every phase, with or without a `SETQ` timeout: `WAITSE1` on a pin edge 14, `WAITPAT` 13, `WAITATN` 4, `WAITXFI` 69 to 71 for a 63 to 65 clock command (its length + 6). EF-323 agrees: its figures give length + 6 from the `XINIT`'s start; the program's printed "+ 8" for it is a misreading (`BV-34.md` §3). |
| VO-J-207 | BV-35 | `1DAC1`, `1DAC2`, `1DAC4`: the value's bits repeat to fill the byte (0 to 255 in steps of 255, 85 and 17). |
| VO-J-211 | BV-35 | `XZERO` behind a running command returned in 2 clocks with the command buffer empty, and waited for that command's end with one `XCONT` buffered. |
| VO-J-198 | BV-29 | `DRVH`, `DIRL` or `WRPIN #0` at the first busy clear did not cut the stop bit, at 8, 12 and 16 clocks a bit; `DIRL` and `WRPIN #0` issued earlier did cut the last data bit or the stop bit. |
| VO-J-210 | BV-29 | Transmit is right down to 1 clock a bit. Receive is right down to 3 back to back; at 2 only with 8 idle clocks between words; at 1 never. |
| VO-J-209 | BV-36 | `P_COUNTER_PERIODS` and `P_COUNTER_TICKS` lose nothing up to `clkfreq`/2, the fastest rate run, for a source locked to `clkfreq`. |
| VO-J-212 | BV-37 | C equals Z[31] in all five modes, in every read; Spin2 `RDPIN()` and `RQPIN()` return the whole value. |
| VO-J-208 | BV-38 | The 32-pin capture kept one sample a clock for 1,024 samples, 64 phases, 3 runs, with no hub access by the capturing cog. |
| VO-J-199 | BV-30 | `P_SYNC_IO` on a pin that reads its neighbour (other routes differ: `BV-30.md` §3) costs 1 clock at 10, 20, 50, 100 and 150 MHz and 0 at 200. The latency with the bit is 7 at all six; without it 6 up to 150 MHz and 7 at 200. EF-401 reproduced. The PC's time stamps run 27 to 28 ms over the label for every clock, a constant, so all six labels stand. |

## What went wrong: BV-31

1. **The same-long write has no answer.** For two `WRLONG`s in a row to one long the outcomes set in advance were the first
   value, the second, or the old one. In all 256 trials at k = 3 (and 172 of 256 at k = 0) it read none of them, or cog 0
   and the measuring cog read this long or the other target differently. The program prints only `x`, not which. Rig
   defect: a class "none of the above" must print what it saw.
2. **A verdict line says less than its log.** At k = 3 with the second `WRLONG` to another long, the verdict is LOST for the
   first write. The line above it shows that the second long kept its old value too (`O2 256`; at k = 0, 172, the same count
   as the lost cells). So neither long took its write. E7's served text covers only the first loss.

Both want one small re-run of these two rows that prints the longs. The rest of BV-31 stands, with two notes at k = 0: 72 of
256 block-read trials did not finish, so a lost write there cannot be told from one the stop dropped; and 84 `RFLONG`s read
a value the program does not name.

The review and the whole-set audit both passed the unprinted value. Each looked for classes that were complete and
exclusive; neither asked what the log would show if the last class came up.

## What worked, to keep

- Wire program first, in its own manifest.
- Raw results in the log: BV-33's errors were computed again off-chip, by a separate script, with no bad line sum, and extend
  the table's largest figures (`QROTATE` 0.87 to 1.03).
- A second sign for a control the program cannot check alone (BV-30's time stamps).
- Reproducing a held result in the same load (BV-30 with EF-401, BV-31 with EF-207's 43 cells).

## What these runs do not show

One Rev C board. Not run: cog 0 as the named cog; hub access by the capturing cog during the 32-pin capture; a counter input not locked to
`clkfreq`; clocks between 150 and 200 MHz; `WAITMS` just past its bound; CORDIC arguments beyond those drawn.
