# BV-42 second read (AUTHORITATIVE-SOURCES §1.5.3)

Row VO-J-219. Log `campaigns/2026-12-from-chip-bench/bench/logs/headless_261226-112809.log` (L = log file line), program
`tests/test-bv-42-lut-share-streamer.spin2` (S = program line). One board, 200 MHz, 2026-12-26. Second reader.

**Independence.** No other file in `analysis/` was opened. There is no comparison with a first read here.
**Method.** `/tmp/claude-1000/s/073422578145/scratchpad/second_read_bv42.py`: line count; the codes recomputed; every
printed row, map and STEP line rebuilt from one rule (section 3) and compared. The program was read whole.

## 0. Log integrity
Title L21, closing line L133 "112 lines above", counted 112 with no gap; `=== END ===` L134. The `.bin` in the bench's
`build/` and the one in `tests/` have the same md5, `ee585bae15853bf50e1bf7fd94903067`, the build the review names. The log
itself holds no hash. Three runs complete (L29, L31, L33). `-- FAILED` appears nowhere.

## 1. Legs and controls (1:1 L102-L108, 1:2 L110-L116, 1:4 L118-L124)
| Leg or control | Printed | What I could check from raw values |
|---|---|---|
| + no partner write, table whole | held at 3 rates | Only the start of run 1, 2, 3's last row (L30, L32, L34): right codes, 4 clocks each |
| - nine writes, `SETLUTS #0` | held at 3 rates | Nothing raw is printed when it holds |
| - loss put in, six kinds | held at 3 rates | Nothing raw is printed when it holds |
| LANDED | held; missing 0 of 4,725, 9,225, 18,225 (L106, L114, L122) | The totals are the due ones; all 32,175 longs landed |
| STAMPS | held; 6 6 6 6 198 32 in each run (L35-L37) | The design's numbers; BLOCK 32 is inside 30..37 |
| STEP (gates WHOLE only) | held (L62, L81, L100) | Falls once, by 20, 40, 80; rebuilt by the script |
| Before position 2 (never gated) | 0 rows of 1,638, 3,198, 6,318 (L38-L40) | Totals are the due ones |

All gates held at all three rates, so the "no write lands, NO VERDICT" case does not arise.

## 2. Lost sample
All 27 rows (L44-L99): only REPEAT is non-zero; ZERO, WRITTEN, OLD, ELSEWHERE, NONE, moved, hidden, flags and "unlike run 1"
are all 0.

| Rate | Form (the same at NEAR, FAR, READ) | k that lose | Clocks wrong in each | First loss: due, shown |
|---|---|---|---|---|
| 1:1 | ONE L44, L46, L48 | 63 of 63 | 1 | k 0, clock 207: `$04E5`, `$047C` |
| 1:1 | EIGHT L50, L52, L54 | 63 of 63 | 8 | k 0, clock 211: `$0429`, `$04F4` |
| 1:1 | BLOCK L56, L58, L60 | 63 of 63 | 16 | k 0, clock 218: `$04B0`, `$044F` |
| 1:2 | ONE L63, L65, L67 | 63 of 123 | 2 | k 0, clock 207: `$051B`, `$04A1` |
| 1:2 | EIGHT L69, L71, L73 | 63 of 123 | 16 | k 0, clock 211: `$04B0`, `$044F` |
| 1:2 | BLOCK L75, L77, L79 | 123 of 123 | 16 | k 0, clock 219: `$0539`, `$04C7` |
| 1:4 | ONE L82, L84, L86 | 60 of 243 | 4 | k 2, clock 205: `$04F4`, `$0483` |
| 1:4 | EIGHT L88, L90, L92 | 60 of 243 | 32 | k 2, clock 209: `$0429`, `$04F4` |
| 1:4 | BLOCK L94, L96, L98 | 243 of 243 | 16 | k 0, clock 221: `$0438`, `$050A` |

Decoded, each "due" is the position that belongs at that clock, and each "shown" is the position just before it.

**Matched outcome: REPEATS-LAST, at every rate, form and place.** My verdict equals the printed one (L128).

## 3. The rule behind the rows (my reconstruction, not a registered outcome)
Rule: if a write falls on the one clock of a sample's read, that whole sample (N clocks) is lost and the pins keep the value
they had; a write on any other clock costs nothing; the stream does not slip. With one fitted number (207, where ONE's write
meets the reads at k = 0) it reproduces 27 of 27 rows: map, counts, first clock, due and shown value, and the three STEP
lines. The places of the other writes are not fitted. They follow from the stamps: EIGHT starts 4 clocks after ONE, and
BLOCK's last write is 26 after ONE's (stamp 32 less 6), so BLOCK writes at 218 to 233.
- ONE at 1:2 loses at every second k, at 1:4 at every fourth k, at 1:1 at every k.
- BLOCK at 1:1 freezes the pins for 16 clocks on the last value; the stream then goes on where it would have been.

## 4. Written address
**Matched outcome: NOT** (L132), at all three rates (L129-L131). FAR and READ lose the same clocks and show the same values
as NEAR; EIGHT is exactly eight ONEs (504 = 8 x 63, 1,008 = 8 x 126, 1,920 = 8 x 240).
The write to the very address being read is among the READ rows: by the rule, k 16 at 1:1, k 10 at 1:2, k 78 at 1:4. Those k
read `R`, and hidden is 0. So there too the last value stays; the new value first shows one pass later (L62, L81, L100).

**Limit of NOT.** It covers the ranges printed: `$062`-`$071`, `$19A`-`$1A9`, `$042`-`$051`. ONE and EIGHT at FAR start at
`$19D`. In all of these, address bits 6 and 7 differ, so a rule keyed on those two bits would still read NOT.

## 5. Scope
**Tested:** one board, 200 MHz; an odd streaming cog, its even partner writing; the RFLONG 4 x 8-bit LUT mode with LUT base 0
and 20 addresses read (`$040`-`$053`); 1, 2 and 4 clocks a read; `WRLUT`, eight `WRLUT`s 24 clocks apart, `SETQ2` + `RDLONG`
of 16; every clock of one pass; 3 fresh-cog runs. Seen on P4 to P7 by a third cog, four captures a row.
**Not tested:** an even streaming cog; the other LUT modes, DDS and Goertzel; rates that are no power of 2; a write by the
streaming cog itself; other addresses; writes closer than 24 clocks apart other than the block.
Silicon Doc :500 says such writes are not intended while the streamer is in a DDS/LUT mode. This reading says what
happened, not that the use is supported.

## 6. Ledger
- **EF-112 does not bear on this row.** It is `TRGINT1` under `STALLI`. The number in the task looks like a slip.
- EF-096, EF-176, EF-177 (partner writes and block loads arrive): agree, 0 missing of 32,175, now with a streamer reading.
- EF-144 (16-long block, one long a clock): agrees; 16 losses on 16 clocks in a row at 1:1.
- Silicon Doc :500 (the write has priority): agrees; the write landed every time and the read was the one lost.
- No contradiction found. No accepted entry reads a LUT mode at the pins or covers this collision.

## 7. Anomalies
1. When a leg holds, its raw counts are not printed, so the + leg and both - legs rest on the program's own judging.
2. Runs 2 and 3 are known by "rows unlike run 1 0" and the per-run lines, not by raw rows of their own.
3. Per capture, only the first wrong clock's values are printed. The other wrong clocks are known by kind and count.
4. The row named P8 to P15 and an 8-pin capture; the program used P4 to P7 and 4 pins, as its design record says.
5. The header expects 114 report lines; the log has 112 before the closing line. 114 is right if the last two are counted.
6. Cosmetic: L1's time is 1 ms after L8's; the boot messages of the program in flash come before the download (L13-L18).

## 8. NOT CHECKED
Recompile of the source against the `.bin`; whether anything was attached to P4 to P7 (the log cannot show it).
