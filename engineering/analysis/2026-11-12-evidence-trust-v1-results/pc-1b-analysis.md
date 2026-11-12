# P-C E7 map, Visit 1B: first-reader analysis of debug_261112-153348.log

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2` (S<n> below = its line n). Log: `.../tests/logs/debug_261112-153348.log` (L<n> = log line n; 1614 lines, 208,272 bytes, `grep -a`). Run 2026-11-12 15:33:48 to 15:34:53, PNut-Term-TS v1.1.2 (L2), reset-load to RAM with DEBUG.

This is a first reader's draft. No EF is written; §1.5.3 wants a second reader to re-derive before any entry is accepted. Everything is re-derived by hand from raw rows (maps, tallies, records); the program's VERDICT lines are quoted only to compare.

## 0. Identity of the run

- Binary: the log's download record says `test-evidence-trust-pc-e7-map.bin | Size: 37230 bytes | Modified: 2026-11-12T22:30:34.197Z` (L14), `P2 checksum verification: SUCCESS` (L16). The `.bin` in `tests/` is 37,230 bytes, mtime 2026-11-12 15:30:34.197 -0700 = 22:30:34.197Z (stat), sha256 `70bfb4143ae0cf1ebc6ca1b53b8f594bcaf16844c4086166c4bf6ad02d9bfe7f` (sha256sum, matches the prefix `70bfb4143ae0cf1e` given). The log carries no hash of the downloaded stream, so identity rests on size + millisecond mtime + checksum SUCCESS; the `.bin` is newer than the `.spin2` (14:14:30).
- The fix is present: S463 `sum0 := imgsum()`, S464 `gCan := canok()`. The gate flag is no longer the Visit-1 never-initialised VAR.
- The run is complete: RUN 0 .. RUN 322 (323 runs, as `pc-design.md` §1), `DEBUG_END_SESSION` (L1612). Trial arithmetic from the run headers: R 19 x 8 + 0A 8 x 1024 + 0B 16 x 256 + D 16 x 256 + P 3 x 256 + W 18 x 256 + F 208 x 16 + B 21 x 128 + Q 14 x 128 = 29,720 trials (design: ~29,700; one-cog 8,192).

## 1. Gates, confirmed on raw values

| Gate | Raw evidence | Result |
|---|---|---|
| Rulers (arm R) | RUN 0..18, all `map ........`, every `intervals:` line uniform: 2, 4, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 (waitx c_wx 0..12), 4 (rdfast no-wait), 4 (setq), 4 (setq2), 5 (waitx #1); each equals the `expected interval` in its RUN line (L33-L146; `CONTROL run n: as expected` x 19) | pass, 19 of 19 |
| Checksum steady over arm R | `checksum steady over arm R yes` (L1453) | pass |
| Canaries and image | `END: canaries and image unchanged` (L1450); `GATE canaries and image unchanged` (L1453); no `RIG FAIL: a canary or the program image changed` line anywhere (grep `canary`: no hit; S909 prints it on the first detected change after every trial that did not finish, and the 92+96+96+96+84+72+60+48+36+24+12 H trials of arm B all ran through `rig_check`, S1242). The log prints the program's own predicate ("unchanged"), not raw canary values | pass; evidence is the program's own flag, not a raw value |
| 0A (one cog per run, 16 reps) reproduces EF-084 | C1 all S 1024 (L150); PS all `.` 1024 (L155); T1 k0 `P 688 S 336`, 43 per rep x 16 (L160-L161), map identical string for string to 0B's T1 k0 (L206); T1 k7 all S (L165); C3, C4 all N (L170, L175); T3 `L 688 R 336` = T1 map with P to L, S to R (L180); T4 all D (L185) | pass |
| 0B (fresh cog per trial, 4 reps) | C1, PS, C2 clean (L191, L196, L201); T1 k = 0..8 per rep 43, 54, 61, 64, 48, 32, 16, 0, 0 (L207, L212, L217, L222, L227, L232, L237, L242, L247) = EF-084's sweep; k0 map re-checked by delta = (ar - af) mod 8: P cells per delta 8 8 7 6 5 4 3 2 (hand count from L206), EF-084's split; C3 C4 N (L251, L256); T3 = T1 with P to L (L261); T4 all D (L266) | pass |
| Cog pool, lock pool | `free locks $7FFF (start $7FFF); cogs left running 0; cogs stopped after trials 0` (L1450); L31 start `$7FFF`, no other cog; `GATE cogs free at the start yes ... cogs left at the end none` (L1454); `GATE lock pool at the end as at the start` (L1455); every run line `cogs left 0` | pass |
| Line cut | `output lines cut at 320 characters 0` (L1455) | pass |
| Hub data | `hub data changed 0` (L1450); no `first trial that changed hub data it only reads` and no `first WRFAST trial that changed hub data` line (grep `first trial that changed`, `first WRFAST`: no hit) | pass |
| Run-level counters | grep `not finished [1-9]`, `premise/no cog [1-9]`, `mixed cells [1-9]`, `cogs left [1-9]`: the only hits are the arm B H trials (design: no reading); nothing else. `CONTROL ... as expected` 62 lines, no other CONTROL text (design count: 19 R + 8 0A + 16 0B + 1 D + 1 P + 13 F + 3 B + 1 Q = 62) | pass |
| SETQ block positive control | af0/ar0 (cell 0) P, af0/ar4 (cell 4) P (L1288 row 0 `P...P...`), af2/ar0 (cell 16) H, af1/ar3 (cell 11) H (L1288 rows 2, 1): 4 of 4, reproducing EF-087's four cells (L1549 `4 of 4 - RIG OK`) | pass |
| Printed summary | `SUMMARY: every gate passed; verdicts above` (L1611) | consistent with the above |

Every gate the design lists passed on its own raw evidence. No RIG FAIL, no NO VERDICT line in the log.

## 2. Summary table (hand-derived from raw rows; printed verdict compared)

| Question | Printed verdict | Hand-derived (rows) | Agree |
|---|---|---|---|
| D filler premise g4..g16 even | `holds` x 7 (L1456) | map(waitx c_wx, g) = map(NOP, k = (g-2)/2) string for string: L272/L211, L280/L216, L288/L221, L296/L226, L304/L231, L312/L236, L320/L241 | yes |
| D released cells g2, 4..16 | 43 (g2), 54, 58, 61, 63, 64, 56, 48, 40, 32, 24, 16, 8, 0 (L1457-L1469) | 43 (L206), 54 (L272), 58 (L276), 61 (L280), 63 (L284), 64 (L288), 56 (L292), 48, 40, 32, 24, 16, 8 (L316), 0 (L320); 4 reps agree in every cell | yes |
| D odd gaps 5, 7 | BETWEEN (L1470-L1471) | S-sets nest: S(g4) {r0: 5-7; r1: 0, 5-7; r6: 5; r7: 5-6} ⊃ S(g5) {r0: 6-7; r1: 0, 6-7; r7: 6} ⊃ S(g6) {r0: 7; r1: 0, 7} ⊃ S(g7) {r1: 0} ⊃ S(g8) {}; 58 between 54 and 61 (sum 115 odd), 63 between 61 and 64 (sum 125 odd) | yes |
| D odd gaps 9, 11, 13, 15 | MIDWAY x 4 (L1472-L1475) | S = whole af rows: g9 r2; g10 r2-3; g11 r2-4; g12 r2-5; g13 r2-6; g14 r2-7; g15 r0, r2-7 (r1 released); g16 all; 56 = (64+48)/2, 40 = (48+32)/2, 24 = (32+16)/2, 8 = (16+0)/2; nested | yes |
| D boundary | SAFE FROM 16 (L1476) | g15 8 cells released (L316 r1), g16 0 of 256 trials (L320); also 7 NOPs fresh 256 (L241), 7 NOPs one cog 1024 (L165), 8 NOPs 256 (L246) | yes |
| Phase read, 3 clocks | ROTATED BY 3 (L1477) | L344 = ref (L206) rotated: row0' = ref row5 shifted, ... all 8 rows checked by hand (L344: `PPPPPPSS`, `SPPPPPSS`, `SSPPPPSS`, `SSSPPPSS`, `SSSSPPSS`, `PPPPPPPP` x 2, `PPPPPPSP`) | yes |
| Phase write, 3 clocks | ROTATED BY 3 (L1478) | L348 = L344 with P to L, S to R, all 8 rows | yes |
| Phase read, NOP shim 2 clocks | ROTATED BY 2 (L1479) | L326 = ref rotated by 2, all 8 rows checked (row0 `PPPPPSSS` = ref row6 shifted; row2 `SSPPPSSS` = ref row0 shifted; row6 `PPPPPSPP` = ref row4; row7 `PPPPPSSP` = ref row5) | yes |
| W1 k0..k6 | SAME CELLS at each k (L1480-L1493) | L-cells = 0B T1 P-cells at k = 0..6: L353/L206, L357/L211, L361/L216, L365/L221, L369/L226, L373/L231, L377/L236 (L to P, R and N to S) | yes |
| W1 k7, k8 | ALL LANDED (L1494-L1497) | 64 N per rep (256 N each; L381, L385) | yes |
| W2 k0..k8 | ALL LAND (L1498-L1507) | D 256 of 256 at each k (L389 .. L421), 2,304 trials | yes |
| Followers: WRFAST, LOCKNEW, LOCKRET, LOCKTRY, LOCKREL, COGINIT, COGSTOP; F1 and F2; waiting form | CLEAN, NONE RELEASED at any gap 2..16 (L1508-L1548) | all 208 F runs have map `........`, trials `. 16`, not finished 0, premise 0, mixed 0, cogs left 0 (grep: 208 all-dot maps; 62 CONTROL lines as expected) | yes (limits in §5) |
| SETQ block d4, 6..15 | d4 SUPERSET (here only 3); d6, d7, d8..d15 SAME CELLS (L1550-L1571) | **differs in basis, see §3**: non-`.` cells (P + H + X) = 64 at d4, 6, 7, 8; 56, 48, 40, 32, 24, 16, 8 at d9..d15, 0 at d16; the single read releases 54, 61, 63, 64 at g4, 6, 7, 8 and equals the block set from g9 | differs at d4, d6, d7 (see §3) |
| SETQ block d16 | RULE HOLDS (L1572) | all `.` 128 of 128, regs 0, LUT 0 (L1343-L1344) | yes |
| SETQ-first controls (3) | Q DID NOT SURVIVE (L1574-L1579) | q 128 of 128 each (L1348, L1352, L1356) | yes |
| SETQ-first d2, d4, d5 | NOT A BLOCK READ (L1580-L1585) | maps equal the NOP-shim single-read maps cell for cell (q where S): L1360/L326, L1364/L330, L1368/L334; cog regs changed 0 (L1361, L1365, L1369) | yes |
| SETQ2 waiting form | CLEAN (L1586) | all `.`, regs 0, LUT 0 (L1373, L1378) | yes |
| SETQ2 block d4, 6..15 | d4, 6, 7 SUPERSET (here only 10, 3, 1); d8..d15 SAME CELLS (L1587-L1608) | X cells = 64 at d4, 6, 7, 8 and 56, 48, ..., 8 at d9..d15; 64 - 54 = 10, 64 - 61 = 3, 64 - 63 = 1 | yes (here counts are over all 64 cells, no H) |
| SETQ2 block d16 | RULE HOLDS (L1609) | all `.`, regs 0, LUT 0 (L1448-L1449) | yes |

## 3. Differences from `pc-analysis.md` (Visit 1's hand derivation), stated loudly

The raw rows of Visit 1 and 1B agree everywhere I compared (every map string and tally `pc-analysis.md` quotes appears here; the first 1449 log lines have the same line numbers; I did not diff the two logs mechanically). The differences are in what was derived.

1. **`pc-analysis.md` L101: "In every X trial the 8 destination longs held the seed (L1385: `$C3C3_0003` x 8)" is wrong for arm Q.** The printed `first X trial` record is `xraw` = the first `REC_S + BLKN` = 16 longs of the record (S1452-S1453, S1852): eight scalars, then `R_BLK`, the **cog-register** block `c_blk0`. A SETQ2 block goes to the LUT, and the program classifies the LUT destination from `R_LUT + BLKN` (S1348), which the X print does not include. So the `$C3C3_0003` x 8 in L1385, L1391 .. L1445 is the unused cog block, not the destination. **What the log says about the SETQ2 destination: nothing.** What it does say: a released SETQ2 block read changed LUT longs outside the destination, 4 in each run's first changed trial (`longs changed 4`, L1382 ..), the first at LUT `$000`.
2. **SETQ block d6 and d7.** The printed verdicts say SAME CELLS (L1552, L1554), over the cells that finished (16 per rep). `pc-analysis.md` said the block read releases more cells at d = 4, 6, 7. Re-derived from the maps: no cell reads `.` (the right block) at d = 4, 6, 7, 8 (L1288, L1294, L1299, L1304: P, H, X only, 0 dots), while the single read escapes in 10, 3, 1, 0 cells at g = 4, 6, 7, 8 (L272, L280, L284, L288). So the block read does differ from the single read at d = 4, 6, 7; the printed d6 and d7 verdicts hide it because H cells (no reading) are excluded from the comparison. At d4 the printed "here only 3" counts the 3 X cells; the full count is 10 (3 X + 7 H, §4.4). The claim in §6 rests on the `.` count, which is a reading, not on H.
3. **Arm F `data changed 16`**: unexplained in `pc-analysis.md`; here it is explained as a counter artefact (§6).
4. **Arm B first X record (L1290), cell 5**: `pc-analysis.md` read it as "more than one long written". Re-read against the classifier: the block longs are `$5A5A_0105, $5A5A_0106, $5A5A_0107, $5A5A_0107`, then four seeds; for ar5 the right longs are `$5A5A_0105 + j` (S1523), so longs 0..2 are right, long 3 repeats long 2 (right would be `$5A5A_0108`), longs 4..7 unwritten. Printed once per run only; the other two X cells (af1/ar5, af1/ar6) were not printed.
5. Everything else in `pc-analysis.md`'s table is confirmed (D, P, W, F, SETQ-first, SETQ2 counts).

## 4. Hand-traces

### 4.1 Arm D, W, P (maps)

Done in §2; the delta split of 0B/0A T1 k0 (43 = 8 8 7 6 5 4 3 2) was counted from L160 and L206 row by row: row0 P at ar 0-2, row1 P at ar 1-2, rows 2-3 all, row4 all but ar3, row5 all but ar3-4, row6 all but ar3-5, row7 P at ar 0-2, 7; per-delta totals 8, 8, 7, 6, 5, 4, 3, 2.

Rotation check, "map'(af, ar) = ref((af - r) & 7, (ar - r) & 7)": r = 3 against L206 reproduces L344 row by row (row0' from ref row5 `PPPSSPPP` gives `PPPPPPSS`; row1' from row6 `PPPSSSPP` gives `SPPPPPSS`; row2' from row7 gives `SSPPPPSS`; row3' from row0 gives `SSSPPPSS`; row4' from row1 gives `SSSSPPSS`; row5', row6' from rows 2, 3 all P; row7' from row4 `PPPSPPPP` gives `PPPPPPSP`). r = 2 reproduces L326 the same way. Uniqueness of r is the program's rotation mask (`$08`, `$04`, one bit each, L1477-L1479); I did not re-derive it for r other than 3 and 2.

W1 k = 0..8: counts per rep L 43/54/61/64/48/32/16/0/0, R 21/10/3/0/0/0/0/0/0, N 0/0/0/0/16/32/48/64/64 (L1481-L1497): each cell is L or R for k = 0..3 and L or N for k = 4..8; the sums are 64.

### 4.2 Arm F (followers)

208 runs: WRFAST x 16 (runs 80-95: NOP control, waiting, gaps 2, 4..16) + 6 followers x F1/F2 x 16 (runs 96-287). Slot spot-checks (grep): gap 2 and gap 16 of each follower hold the intended template (`lnew $FD71_9404`, `lret $FD61_EA05`, `ltry $FD71_EA06`, `lrel $FD71_9407`, `cini $FCF1_94F8`, `cstp $FD61_EA03`, `wrf $FC81_389B` + `wfl $FD61_3E17`; F1 `frd $FB01_9699`, F2 `NOP`, then `wrc`, `back`), with `waitx c_wx = 12` before it at gap 16 (e.g. L433-L434, L1265-L1266 region greps). Every F map is `........`, 16 `.`.

### 4.3 Arm B: released SETQ block, d = 4, 6..15

- Non-`.` cells per rep: 64 (d4, L1288), 64 (d6, L1294), 64 (d7, L1299), 64 (d8, L1304), 56 (d9, L1309), 48, 40, 32, 24, 16, 8 (d15, L1339), 0 (d16, L1343). From d9 the `.` cells are exactly the single read's S cells (d9 row 2, d10 rows 2-3, d11 rows 2-4, d12 rows 2-5, d13 rows 2-6, d14 rows 2-7, d15 rows 0, 2-7), by comparing each map with the arm D map at g = d.
- In every non-`.` cell at d = 6..15, and in 61 of the 64 at d4, **P iff (ar - af) mod 4 = 0**, else H. Example d9 (L1309): row0 `PHHHPHHH` (P at ar 0, 4), row1 `HPHHHPHH` (1, 5), row3 `HHHPHHHP` (3, 7), row4 `PHHHPHHH`, row5 `HPHHHPHH`, row6 `HHPHHHPH`, row7 `HHHPHHHP`; same rule in every row of every map listed. It reproduces EF-087's four cells (af0/ar0, af0/ar4 P; af2/ar0, af1/ar3 H). Both reps of every cell agree: trial counts are exactly 2 x the cell counts (d4: P 30 = 2 x 15, X 6 = 2 x 3, H 92 = 2 x 46, L1288).
- d4's three X cells are af0/ar5, af1/ar5, af1/ar6 (L1288 row0 col5, row1 cols 5, 6). All three lie in the single read's S set at g4 (L272: row0 cols 5-7, row1 cols 0, 5-7, row6 col5, row7 cols 5-6 = 10 cells). The other 7 S cells read H.
- The extra cells vs the single read: d4 +10 (64 vs 54: 3 X, 7 H), d6 +3 (row0 col7, row1 cols 0, 7: all H), d7 +1 (row1 col0: H), d8 0.
- `cog regs changed in` counts per run: 36, 32, 32, 32, 28, 24, 20, 16, 12, 8, 4, 0 (L1289 .. L1344) = the number of P (+ X at d4) trials in the run. In the printed first trial: `registers changed 2, first $000 was $FB9D_D485 now $0000_0060` (L1287, cell 0 = af0/ar0; d15 L1338 cell 9 = af1/ar1). Only the first trial is printed: "2 registers changed" and "$000 becomes $0000_0060" are one trial per run; the per-run equality is a count of trials with a change, not of changed registers.
- `LUT changed in 0` in every run.

### 4.4 Arm Q: released SETQ2 block

- Cells with a non-`.` reading: all 64 at d4, 6, 7, 8 (L1383, L1389, L1395, L1401), then 56, 48, 40, 32, 24, 16, 8 at d9..d15 (L1407 .. L1443), 0 at d16 (L1448): the same sets as arm B (non-`.`) and as the single read from g8; in every run all non-`.` cells are X, none D, P, q or H; `not finished 0`.
- `LUT changed in` per run: 128, 128, 128, 128, 112, 96, 80, 64, 48, 32, 16, 0 (L1384 .. L1449) = the X trial count in each run; cog registers changed 0 in every run.
- First changed trial per run (printed once): d4..d14 cell 0 (af0/ar0), `longs changed 4`, first changed LUT long `$000`, now `$5A5A_0106` = block-source long j = 6 for ar0 (BLK_V + 0 + 6); `was` `$0000_0000` (L1382, first cog of the run; LUT is not cleared between fresh cogs) then `$5A5A_010D` (L1388 ..; = j = 6 for ar7, the previous run's last trial); d15 cell 8 (af1/ar0), `$000` was `$5A5A_010B` now `$5A5A_0107` (L1442) = j = 7 for ar0. So block-source data reached LUT `$000` in the printed trials, with a different j at d15; the other three changed addresses and values, whether the destination `$100..$107` received the block, and whether a guard long changed are **not printed**.

### 4.5 SETQ-first

Controls (SETQ #7 / NOP / RDLONG; SETQ / NOP / WAITX #1 / RDLONG; SETQ / no-wait RDFAST / WAITX #12 / RDLONG, the last at 16 clocks): q in 128 of 128 trials each (L1348, L1352, L1356), regs 0, LUT 0. d2, d4, d5 (L1360, L1364, L1368): the P cells are exactly the released cells of the NOP-shim single read at the same gap (L326: 43, L330: 54, L334: 58), the q cells the escaped ones, compared row by row; `cog regs changed in 0` (L1361, L1365, L1369). A released block read changes cog registers in every P trial (§4.3), so P here with 0 changed registers is a released *single* read.

## 5. Absences: what would make them transient (§1.5.5)

- **Followers.** Sampling: 8 af cells at one `ar` (ar 0; F1's follow-read is table slot 0), 2 reps, 14 gaps (2, 4..16), so 224 trials per follower variant; at ar0 the RDLONG single read in the same run releases 7 of 8 af cells at g2..g8 (L206, L272.. col 0) and 1 of 8 at g15 (L316 row 1), so a release of the same kind would have been visible in these cells for the RDLONG. **There is no in-arm positive control for any follower** (no known-released follower exists), so "not observed" cannot be separated from "this rig could not see it" for LOCK*/COGINIT/COGSTOP, whose effect is judged by the value or by the effect left; `.` for F2 is NOT SEPARABLE by the program's own note (L1523, L1548). Other `ar` values, other followers (e.g. `WMLONG`, `SETQ` block writes, `WRFAST` no-wait as a follower), `LOCKNEW` without `WC`, `COGINIT` of a COG-image variant, and hub-exec are not tested. Outcome for the entry: `NOT-OBSERVED`, never "safe".
- **Gap 16 and 18** for the single read: 256 (WAITX), 256 and 1024 (7 NOPs, fresh and one cog), 256 (8 NOPs); one filler family, one phase (fixed primer start), one board, 200 MHz.
- **W2 (write lands with a NOP after)**: landed cannot be told from released-then-landed (program note L1498).
- **SETQ block d16, waiting, 6-NOP**: 128 trials each, 2 reps.

## 6. The two unexplained Visit-1 observations

**(a) WRFAST follower `data changed 16` (L427 .. every WRFAST run 80..95; 16 runs, 16 `L...data changed 16` lines, none elsewhere).** This log explains it as a counter artefact, not a hub change: 16 is the trial count of the run (2 reps x 8 cells), it appears in all 16 WRFAST runs including the NOP control (L427) and waiting form (L432), and every cell reads `.`, which requires `wfOth == 0` in `cls_wrf` (S1574): no trial changed hub data outside the window. So the counter counts every trial, not every change. The code candidate is S1582, `if wfOth > 0 and info[...RI_DMG]++ == 0`: if Spin2's `and` evaluates both operands (not short-circuit) the increment runs on every trial. I did not verify that Spin2 rule (the Spin2 text I searched has no statement on it) and did not compile or run anything; the other two writers of that counter (S1154, S1249) are conditional and cannot give 16 per run. The end-of-run `hub data changed 0` (L1450) stands.

**(b) Arm Q LUT writes outside the destination.** Reproduced (L1382 .. L1442), not explained. The log adds: the LUT-changed trial count equals the X trial count in every run; block-source data reached LUT `$000` in the printed trials; cog registers are untouched (0), unlike arm B where the released read changes `$000`/`$001`. The log cannot say which four LUT addresses changed, what the destination holds (see §3.1), or whether a guard changed: `integ` prints only the first changed address (S1659-S1670). To explain it the rig must print, for the first X trial of a run, the LUT destination and guards from `R_LUT` and every changed LUT address with its old and new value.

Also unexplained: why three d4 cells read X (a partial right block, §3.4) while every other released cell reads P or H; and whether `H` (no DONE in 1 ms) is a stall or a slow finish.

## 7. F-653 (`silicon_errata.yaml` E7: "a write is lost if another hub instruction follows")

Confirmed not settled by this rig. Measured followers of a released write: a `RDLONG` of the same long (W1: write lost in the read-released cells, k = 0..6) and a `NOP` (W2: lands in 2,304 of 2,304). Arm F follows the **RDFAST** with the follower, not a released **write**; no run follows a released `WRLONG` with a `WRLONG`, `WRFAST`, `SETQ`, lock op, `COGINIT` or `COGSTOP`. A W3 arm (write, then each follower) is needed. `rdfast.yaml:66`, `wrlong.yaml:26`, `wrword.yaml:19`, `wrbyte.yaml:17` already say "if a hub read follows at once"; only `silicon_errata.yaml:121` says "another hub instruction". This log supports the narrower wording and refutes nothing.

## 8. Draft EF records (placeholders; second reader to confirm; id from `Next EF ID` at filing)

Common fields (each record): *Applicability:* Rev C P2, one board, bare, no pins, 200 MHz (L20 header); `pnut-ts` v1.55.10 `-d` (design header; not printed in the log); `.bin` 37,230 bytes, SHA-256 `70bfb4143ae0cf1ebc6ca1b53b8f594bcaf16844c4086166c4bf6ad02d9bfe7f` (the file in `tests/`; size and mtime equal the log's download record L14); log `debug_261112-153348`, 2026-11-12. *Support:* single-run; each cell 4 fresh-cog repetitions (arms 0B, D, P, W) or 2 (F, B, Q), all agreeing; re-derived by the first reader (`pc-1b-analysis.md`), second reader pending. *Status:* accepted (on acceptance). *How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2` arm named, log lines cited.

Common controls: EF-084 reproduced first in 0A and 0B (L147-L268), rulers 19 of 19, cog and lock pools, canaries unchanged, line cut 0 (§1).

### EF-NNN (1 of 7) · After a no-wait `RDFAST`, a `WRLONG` started 2 + 2k clocks later and followed at once by a `RDLONG` read-back of the same long is lost in exactly the alignments where a `RDLONG` at that distance is released (43, 54, 61, 64, 48, 32, 16 of 64 for k = 0..6), lands in all 64 from k = 7, and lands in all 64 at every k = 0..8 when a `NOP` follows instead — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/rdfast.yaml`; `language/pasm2/wrlong.yaml`
*Kind:* boundary-map · erratum-reproduction
*Relation to the documents:* silent (the P2 Documentation restricts only FIFO reads after a no-wait RDFAST, `silicon-doc-text.txt`:3043; EF-084 Grounds); agrees with EF-084 (k = 0: 43 lost, 21 `(primer,new)`) and EF-086; extends EF-084/EF-088 in k. Does not settle F-653.
*Coverage:* WRLONG `$F0F0_0005` over `$0F0F_0004`, 64 (af, ar) cells x 4 fresh-cog reps per k, k = 0..8 (gaps 2..18), follower = RDLONG of the same long (W1) or NOP (W2); cog execution. **not tested:** a follower other than a RDLONG of the same long or a NOP; WRBYTE/WRWORD/WMLONG and block writes at k > 0; k > 8; the second start phase for k > 0; W2 cannot separate "escaped" from "released then landed".
*Controls:* EF-084 maps reproduced (0A, 0B); T3, T4 at k0; W1 map = read map at each k.
*Verdicts:* execution completed · observation W1 L cells equal the read's P cells at k = 0..6 (L353 .. L377 vs L206 .. L236); W1 k7, k8: N 256 of 256 each (L381, L385); W2: D 256 of 256 at each k (L389 .. L421); where the write is not lost the read-back is released at k = 0..2 (R 21, 10, 3 per rep) and not from k = 3 · conformance not applicable
*Result:* W1 per rep L 43 54 61 64 48 32 16 0 0, R 21 10 3 0 0 0 0 0 0, N 0 0 0 0 16 32 48 64 64 (L1481-L1497); W2 D 64 each k (L1499-L1507).

### EF-NNN (2 of 7) · After a no-wait `RDFAST`, a `RDLONG` started g clocks later is released in 43, 54, 58, 61, 63, 64, 56, 48, 40, 32, 24, 16, 8, 0 of 64 alignments at g = 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16: the released sets nest and shrink two alignment rows per two clocks from g = 8, the odd gaps 5 and 7 lie strictly between their neighbours and 9, 11, 13, 15 at their mean; none at 16 or 18 — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/rdfast.yaml`; `language/pasm2/rdlong.yaml`
*Kind:* boundary-map
*Relation to the documents:* agrees with EF-084 (k = 0..8 sweep), EF-088 (16 clocks); silent on gaps 5..15 odd (the E7 text names 8-15 clocks as failing; this maps every alignment).
*Coverage:* gaps 2 (no filler), 4..16 (`WAITX c_wx`, c_wx = g - 4), 16 and 18 also with 7 and 8 NOPs; 64 cells x 4 fresh-cog reps per gap; premise: WAITX filler equals NOP filler at every even gap 4..16 (7 comparisons, string for string). **not tested:** g = 3 (not constructible); gaps above 18 with other fillers; other primer phases (see EF 3); hub execution; one board, 200 MHz.
*Controls:* NOP-for-RDFAST S 1024/256; PS; g16 S 256/256.
*Verdicts:* execution completed · observation counts L1457-L1469, maps L272 .. L320, odd-gap nesting §2 · conformance agrees with the documented 16-clock rule; no occurrence was observed at 16 or 18 in the tested configurations
*Result:* per rep 54 58 61 63 64 56 48 40 32 24 16 8 0 (g4 .. g16, L273 .. L321); g2 43 (L207); S sets: g9 af2, g10 af2-3, ... g14 af2-7, g15 af0, af2-7 (L292 .. L316).

### EF-NNN (3 of 7) · Starting the no-wait `RDFAST` 3 clocks (`WAITX #1`) or 2 clocks (`NOP`) later against the primer rotates the release map by 3 or 2 in both af and ar — the 43-of-64 single-read map for both shims, and the 43-of-64 lost-write map for 3 clocks — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/rdfast.yaml`
*Kind:* characterization · boundary-map
*Relation to the documents:* silent on the start-phase dependence beyond `silicon-doc-text.txt`:2999-3001 (one hub slice per clock), which the rotation fits.
*Coverage:* single read at gap 2 with a 3-clock shim (P1R, L344), WRLONG + RDLONG read-back at k0 with a 3-clock shim (P1W, L348), single read at gap 2 with a 2-clock NOP shim (L326); 64 cells x 4 reps. **not tested:** shims of 1 clock, 4 or more, other gaps with a shim, the 2-clock shim for the write, any shim for block reads.
*Controls:* P1C (shim + NOP for RDFAST) S 256/256 (L339); 0B T1 k0 reference (L206).
*Verdicts:* execution completed · observation every row of L344 = ref rotated by 3 (hand), L326 by 2 (hand), L348 = L344 with P to L, S to R · conformance not applicable
*Result:* L344 `PPPPPPSS SPPPPPSS SSPPPPSS SSSPPPSS SSSSPPSS PPPPPPPP PPPPPPPP PPPPPPSP` (43 per rep); L326 `PPPPPSSS SPPPPSSS SSPPPSSS SSSPPSSS PPPPPPPP PPPPPPPP PPPPPSPP PPPPPSSP`.

### EF-NNN (4 of 7) · After a no-wait `RDFAST`, a `SETQ #7` block `RDLONG` started d = 4, 6, 7, 8 clocks later reads the right block in none of 64 alignments, and from d = 9 reads the right block exactly where the single read escapes (8, 16, ..., 56 of 64 at d = 9..15, all 64 at 16); every other alignment completes with long 0 the primer, longs 1-7 not written and cog registers changed (exactly the alignments with (ar - af) mod 4 = 0) or does not finish within 1 ms — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/setq.yaml`; `language/pasm2/rdfast.yaml`
*Kind:* boundary-map · erratum-reproduction
*Relation to the documents:* agrees with EF-087 (d4 four cells, d16 clean) and extends it to d = 6..15; contradicts `language/pasm2/setq.yaml:22` "Distances between 4 and 16 clocks are not documented" only in that they are now measured.
*Coverage:* SETQ #7 directly before the RDLONG, 64 cells x 2 fresh-cog reps per d, d = 4, 6..16 (d = 2, 5 only via SETQ-first, EF 6), controls NOP, waiting, 6 NOPs (d16). **not tested:** d = 3; 18 or more; hub-execution; other block counts; second start phase; what H is (stall or slow finish); the other 6 cog-register values in a P trial (only the first trial per run printed).
*Controls:* NOP, waiting and 6-NOP all `.` 128/128, 0 registers, 0 LUT (L1272-L1284); d4 positive control 4 of 4.
*Verdicts:* execution completed · observation per rep non-`.` cells 64 64 64 64 56 48 40 32 24 16 8 0; P 15 16 16 16 14 12 10 8 6 4 2 0, X 3 0 ..., H the rest (L1551-L1573); cog registers changed in 36 32 32 32 28 24 20 16 12 8 4 0 trials; first trial: `$000` was `$FB9D_D485` now `$0000_0060` · conformance violates a block-read result of the right block; no occurrence of an anomaly at d16
*Result:* L1288 (d4: `PHHHPXHH HPHHHXXH ...`), L1294, L1309; X record L1290 (3 right longs, a repeat, 4 unwritten; printed once).

### EF-NNN (5 of 7) · A waiting `WRFAST` + `WFLONG`, `LOCKNEW`, `LOCKRET`, `LOCKTRY`, `LOCKREL` (by the holder), `COGINIT` of a free cog and `COGSTOP` of a started victim, issued 2 or 4..16 clocks after a no-wait `RDFAST` in 8 af alignments at one ar, showed no release (the result and the effect left were the documented ones) in 224 trials per follower variant; the waiting `RDFAST` form likewise — `NOT-OBSERVED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/rdfast.yaml`; `language/pasm2/wrfast.yaml`; `language/pasm2/locknew.yaml`; `language/pasm2/lockret.yaml`; `language/pasm2/locktry.yaml`; `language/pasm2/lockrel.yaml`; `language/pasm2/coginit.yaml`; `language/pasm2/cogstop.yaml`
*Kind:* characterization
*Relation to the documents:* silent for these followers (`silicon-doc-text.txt`:3041 implies the waiting form is clean).
*Coverage:* 7 followers; each with F1 (RDLONG after it) and F2 (NOP after it) except WRFAST (one form), NOP-for-RDFAST control and waiting-form run each; gaps 2, 4..16; 8 af cells, ar 0 only; 2 fresh-cog reps = 16 trials per gap, 224 per variant; total 208 runs, 3,328 trials. **not tested:** other ar (the alignment dimension the single read depends on), other followers, no-wait WRFAST as a follower, a follower after a released write, `LOCKNEW` without WC, COGINIT with a cog image variant, no in-arm positive control for any follower.
*Controls:* NOP control and waiting run per follower: `.` 16/16 (62 CONTROL lines in the log); arm 0/D positive control for the RDLONG in the same run.
*Verdicts:* execution completed · observation all 208 maps `........`, 0 not finished, 0 premise failures, 0 cogs left; no occurrence was observed in the tested configurations · conformance not applicable
*Result:* L427 (WRFAST), L489 .. L1268 greps, L1508-L1548 (14 zeros per follower line).

### EF-NNN (6 of 7) · A `SETQ #7` placed before a `NOP`, before `NOP` + `WAITX #1`, or before a no-wait `RDFAST` + `WAITX #12` does not make the following `RDLONG` a block read (one long read, in 128 of 128 trials each), and with the `SETQ` before a released no-wait `RDFAST` at 2, 4 and 5 clocks the `RDLONG` is a released single read with no cog register changed — `CONFIRMED`
*KB:* `language/pasm2/setq.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/concepts/special_registers.yaml`; `language/pasm2/rdlong.yaml`
*Kind:* characterization
*Relation to the documents:* silent on a SETQ separated from its RDLONG (`silicon-doc-text.txt`:3257 "By preceding RDLONG with ... SETQ"); in tension with the broad reading of :1181 ("The value written to the Q register ... will persist until any of these events occur": RDFAST, WAITX, NOP are not listed). The measurement is of the block transfer, not of the Q value itself (MUXQ readback not measured here).
*Coverage:* d = 2, 4, 5 (SETQ, RDFAST, 0 or 1 WAITX), controls at one NOP, NOP + WAITX #1, and the 16-clock case; 64 cells x 2 reps. **not tested:** SETQ2 first; Q across other instructions; whether Q's value (not its block use) persists; larger separations.
*Controls:* NOP-shim single reads at gaps 2, 4, 5 (L326, L330, L334) = the three maps cell for cell.
*Verdicts:* execution completed · observation q 128/128 x 3 (L1348, L1352, L1356); d2 P 43 q 21 (L1360), d4 P 54 q 10 (L1364), d5 P 58 q 6 (L1368) per rep, cog regs changed 0, LUT 0 · conformance silent
*Result:* L1574-L1585.

### EF-NNN (7 of 7) · After a no-wait `RDFAST`, a `SETQ2 #7` block `RDLONG` to LUT `$100` started d = 4..15 clocks later never read the right block with intact guards in the cells where the single read is released (all 64 at d = 4, 6, 7, 8; 56, 48, ..., 8 at d = 9..15), left every cog register unchanged, never hung, and in every such trial changed LUT longs outside the destination (4 in the first trial of each run, the first at `$000` holding a block-source long); d16 and the waiting form were clean — `CONFIRMED` (what was printed) 
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/setq2.yaml`; `language/pasm2/rdfast.yaml`
*Kind:* characterization · erratum-reproduction
*Relation to the documents:* silent (no source gives a SETQ2 block read after a no-wait RDFAST).
*Coverage:* d = 4, 6..16, 64 cells x 2 reps. **not tested/not printed:** the destination's contents; the other three changed LUT addresses and their values; whether a guard long moved; SETQ2 first; hub-execution.
*Controls:* NOP, waiting: `.` 128/128, 0 regs, 0 LUT (L1373, L1378).
*Verdicts:* execution completed · observation X 64 per rep at d4..d8, `LUT changed in` 128 128 128 128 112 96 80 64 48 32 16 0 equals the X trials; regs 0 · conformance violates a right-block LUT read
*Result:* L1382-L1449, L1587-L1610. Because the destination is not printed the claim stays at "right block not read, LUT outside the destination changed".

## 9. Served YAML under test (class search: `deliverables/ai/P2/`; `grep -rn -i -E "E7|no-wait|nowait"` on pasm2 and architecture, `grep -rln` on Q persistence)

| Where | Wording | Status against this log |
|---|---|---|
| `architecture/silicon_errata.yaml:121` | "a write is lost if another hub instruction follows" | over-wide (F-653): read-back lost, NOP lands, other followers not measured; narrow it to the measured followers (EF 1) |
| `architecture/silicon_errata.yaml:121`, `language/pasm2/rdfast.yaml:66`, `rdlong.yaml:25` | "a SETQ block read writes one wrong long ... or the cog does not finish", "leaves the rest unwritten" | consistent for P and H; the one printed X record (d4, af0/ar5) wrote three right longs, a repeat, four unwritten: "one wrong long, rest unwritten" is not exactly that; the P/H split by (ar - af) mod 4 is new |
| `architecture/silicon_errata.yaml:120` "affects" | hub read or write, SETQ block read, waiting RDFAST | omits SETQ2 block RDLONG, which changes LUT outside the destination (EF 7) |
| `language/pasm2/setq.yaml:22` | "Distances between 4 and 16 clocks are not documented." | stale: measured d = 4, 6..16 (EF 4) |
| `language/pasm2/setq.yaml:25`, `setq2.yaml:52`, `muxq.yaml:92`, `concepts/special_registers.yaml:57-58` | Q persists until XORO32, RDLUT, GETXACC, CRCNIB, COGINIT/QDIV/QFRAC/QROTATE | a persistence statement about Q's value; this log tests block use, not value; but a reader will infer a block read after an intervening instruction (EF 6): propose "the block transfer needs the SETQ immediately before the RDLONG" with the EF, and `rdlong.yaml:14-15` ("Prior SETQ/SETQ2 invokes ... block transfer") and `concepts/setq_block_ops.yaml:11-12` ("Before RDLONG") say "prior"/"before" without "immediately" |
| `architecture/silicon_errata.yaml:122`, `rdfast.yaml:57, 68` | "a no-wait WRFAST released no RDLONG or WRLONG", "A no-wait WRFAST has no such effect", "none from 16 clocks" | not touched (arm F tests a waiting WRFAST as a follower; 16-clock none stands for the single read) |
| `wrlong.yaml:26`, `wrword.yaml:19`, `wrbyte.yaml:17`, `rdfast.yaml:66` | "if a hub read follows at once, the write is lost" | already the narrow wording; agrees |

## 10. Not checked

- No mechanical diff of the Visit-1 and 1B logs; no re-derivation by a second reader.
- Arm F rows 424..1268 were checked by `grep -a` counts (208 all-dot maps, no non-zero field, control and slot spot-checks), not read line by line.
- `pnut-ts` version (not in the log); hash of the downloaded stream (not in the log).
- Spin2 short-circuit rule for `and` (§6a); uniqueness of the rotation r (program mask only).
- Whether `H` cells are a stall or a slow finish; nothing in this log decides it.
- Canary raw values: only the program's own flag is printed.
