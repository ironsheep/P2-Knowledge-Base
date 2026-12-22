# BV-30 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-160031.log` (L = log file line), program
`CF/tests/test-bv-30-sync-io-clocks.spin2` (S = program line). One board, 2026-12-22. Second reader.

**Order kept.** Blind verdicts were recorded before `CF/analysis/BV-30.md`, the retrospective or the first reader's
scripts were opened. The comparison is the last section.
**Method.** `/tmp/claude-1000/s/339677076628/scratchpad/sr586/bv30.py`: line count; latency from every printed edge
sample less its issue clock (rise 64, fall 88, late rise 220); twins and NEG rows checked; clock control recomputed
from the printed first-rise samples.

## 0. Log integrity
Printed 228 report lines, counted 228; `=== END ===` present.

## 1. Clock labels
W = 1131 (200), 54 (10), 111 (20), 282 (50), 566 (100), 850/849 (150): each fits its own label only. The host time
stamps, which the program cannot read, give 2038, 2874, 2037, 2038, 2037, 2037 ms for stays the program puts at 2010,
2847 ms and so on: 27 to 28 ms over, the same at every clock (L31-L32, L68-L69). Held.

## 2. Latencies, without the bit to with it
| Arm and lane | 200 MHz | 10, 20, 50, 100, 150 MHz |
|---|---|---|
| I, P4 own read | 7 to 7 | 6 to 6 |
| I, P5 Adj reader (the registered lane) | 7 to 7 | 6 to 7 |
| I, P6 relative-A reader | 7 to 7 | 6 to 6 |
| D, P4 own read | 7 to 8 | 6 to 8 |
| D, P5 Adj reader | 7 to 8 | 6 to 7 |
| D, P6 reader | 7 to 8 | 6 to 8 |
| O, P5 and P6 own reads | 7 to 8 | 6 to 8 |

Twins step 1 and 0 and set 2 repeats set 0 in every row. K captures held, by the program's line and the printed edges.

**Verdict: VO-J-199 COST 0 at 200 MHz, COST 1 at 10, 20, 50, 100 and 150 MHz; the EF-401 reproduction held.**

**Attack.** A wrong clock setting is excluded by two independent signs. The change in the cost lies between 150 and
200 MHz; no clock between them was run. P6's own input register is not in its path, so its 0 says nothing of a cost.

## 3. Summary
| Arm | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| I (with K, D, O) VO-J-199 | 0 at 200; 1 at the other five | yes | no |

## 4. NOT CHECKED
Recompile and the `.bin` hash; the engine code past S:700; the mode words against SD:2621-2724.

## 5. Comparison with the first read
AGREE on the verdict at all six clocks, on the table of latencies by route (every cell) and on the draft sentence.
The draft does not claim more than the run shows.

1. EF list: "EF-364 ... extends: +2 at 10 to 150". +2 at 10 MHz is already held (EF-401's own-pin reads, 1 and 2).
   Accept "extends to 20, 50, 100 and 150".
2. Retrospective, VO-J-199: "on a pin that reads its neighbour" is wider than the run, since P6 also reads the
   neighbour and showed 0. Accept: "`P_SYNC_IO` on P5, reading P4 by the Adj route, costs 1 clock at 10, 20, 50, 100
   and 150 MHz and 0 at 200 MHz (other routes differ: `BV-30.md` §3)".

**EFs.** EF-401: agrees. EF-400: agrees. EF-364, EF-362: agree at 200 MHz. EF-361, EF-363: context.
