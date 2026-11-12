# P-C E7 map, Visit 1B: second reader on debug_261112-153348.log

Program `.../campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2` (S<n> = its line), log `.../tests/logs/debug_261112-153348.log` (L<n> = log line, `grep -a`), design `engineering/analysis/2026-11-10-evidence-trust-v1-rig-design/pc-design.md`. §1.5.3 second read.

Order kept: part A was derived from the program header, the design and the raw rows **before** `pc-1b-analysis.md` was opened; part B rules on its seven draft records.

Method. Mechanical where stated: a parser over the raw `map af0-7:`, `trials:`, `tallies run`, `intervals:` and `CONTROL run` lines (scratch script `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/de1cbd16-1d26-4d65-9835-752af3fc90c9/scratchpad/sr2.py`, output `.../scratchpad/out.txt`; cell sets compared as (af, ar) sets, rotations tried for r = 0..7). Everything else by reading the lines. The program's VERDICT lines were used only to compare.

## A. Re-derivation from the raw rows

### A1. Gates

| Gate | Raw evidence | Result |
|---|---|---|
| Rulers, 19 runs | script over L33-L146: every `intervals:` line has 8 equal values equal to the RUN line's `expected interval` (2; 4; 4,5,6,...,16 for waitx c_wx 0..12; 4 rdfast; 4 setq; 4 setq2; 5 waitx #1); 19 `CONTROL ... as expected` | pass 19/19 |
| Checksum over arm R | L1453 `checksum steady over arm R yes` (a program flag; no raw checksum is printed) | pass (flag only) |
| Canaries, image | L1450, L1453 flags; grep `RIG FAIL`, `NO VERDICT`, `canary` find only header text (L29, L147, L188) and the two flag lines | pass (flag only; no raw canary value in the log) |
| Pools | L31 start `$7FFF`, "running cogs other than cog 0: none"; L1450 end `$7FFF (start $7FFF)`, cogs left 0; L1454-L1455 | pass |
| Line cut | L1455 `output lines cut at 320 characters 0`; script: longest line in the file is 279 characters including the 32-character timestamp prefix | pass |
| 0A (one cog per run) | script: run 19 C1 S 1024 (L150); 20 PS `.` 1024 (L155); 21 T1 k0 P 688 S 336 (L160); 22 g16 S 1024 (L165); 23, 24 N 1024 (L170, L175); 25 T3 L 688 R 336 (L180); 26 T4 D 1024 (L185). Run 21 map == run 30 map cell for cell == the eight rows LO:151-158 (string compare against `debug_261001-000927.log`). T3 L-set == T1 P-set and R-set == T1 S-set, cell for cell | pass |
| 0B (fresh cog per trial) | script: C1 S, PS `.`, C2 S, C3/C4 N, T4 D (L191-L201, L251-L266); T1 P cells k = 0..8: 43, 54, 61, 64, 48, 32, 16, 0, 0 (L206, L211, L216, L221, L226, L231, L236, L241, L246); P cells split by delta = (ar - af) mod 8 equal LO:25-33's predicted splits for all nine k (e.g. k0 8 8 7 6 5 4 3 2); T3 (L261) L-set == T1 P-set | pass |
| Controls printed | 62 `CONTROL run n: as expected` lines (grep -c), none with other text | pass |
| Positive control d4 | L1288: af0/ar0 P, af0/ar4 P, af2/ar0 H, af1/ar3 H = EF-087's four outcomes | pass (4/4) |

All gates pass on raw evidence. Four identity facts I re-did: `.bin` sha256 `70bfb414...bfe7f` and size 37,230 (sha256sum, stat) equal the draft's; mtime 15:30:34.197 -0700 = 22:30:34.197Z = the log's download record (L14). The program ends at L1612 `DEBUG_END_SESSION` (15:34:23.645); 15:34:53 is the logger's session end (L1614), not the program's.

### A2. Single read at every gap (arm D, runs 43-58; script)

P cells per gap g (4 reps agree in every cell, `mixed cells 0` in every run): g2 43 (run 30), g4 54, g5 58, g6 61, g7 63, g8 64, g9 56, g10 48, g11 40, g12 32, g13 24, g14 16, g15 8, g16 0 (L273, L277, L281, L285, L289, L293, L297, L301, L305, L309, L313, L317, L321).

- Filler premise: map(waitx c_wx, g) == map(k NOPs, k = (g-2)/2) as strings at g = 4, 6, 8, 10, 12, 14, 16: holds 7/7.
- Odd gaps, released sets as sets: g5 ∈ [g4, g6] (54 ⊂ 58 ⊂ 61 nested), g7 nested between g6 and g8 (61 ⊂ 63 ⊂ 64): BETWEEN. g9, 11, 13, 15: g+1 ⊂ g ⊂ g-1 nested and the count is exactly the mean (64/48 -> 56, 48/32 -> 40, 32/16 -> 24, 16/0 -> 8): MIDWAY.
- Boundary 16/18: g15 8 cells (af1); g16 0 in D (L320, 256 S), in 0B k7 (L241, 256 S), in 0A (L165, 1024 S); g18 0 in 0B k8 (L246, 256 S). No release at 16 or 18. SAFE FROM 16.
- NOP-shim comparators (runs 56-58): gap 2 P 43, gap 4 P 54, gap 5 P 58.

### A3. Second start phase (script, r = 0..7)

Reference = run 30 (read) / run 41 (write), map'(af, ar) = ref((af-r)&7, (ar-r)&7):
- P1R (run 60, L344): fits r = 3 only. P1W (run 61, L348): fits r = 3 only; its L-set == P1R's P-set.
- NOP-shim single read (run 56, L326): fits r = 2 only.
P1C (run 59, L339) S 256/256 (control).

### A4. Write window (script)

W1 k0..8 (runs 62-70) counts L/R/N: 43/21/0, 54/10/0, 61/3/0, 64/0/0, 48/0/16, 32/0/32, 16/0/48, 0/0/64, 0/0/64. L-set == 0B T1 P-set at every k = 0..6 (and k7, k8 both empty); non-L cells are exactly the T1 S cells, R at k = 0..2, N at k = 4..8. W2 k0..8 (runs 71-79): D 64 of 64 at every k, 4 reps agree. 0A/0B T3/T4 reproduced (A1).

### A5. Followers (script over runs 80-287, then lines read)

208 runs = 13 variants x 16 runs (NOP control, waiting, gap 2, gaps 4..16): WRFAST (one form), and LOCKNEW, LOCKRET, LOCKTRY, LOCKREL, COGINIT, COGSTOP each as F1 and F2. All 208 maps are `........` (16 `.`), `not finished 0 premise/no cog 0 mixed cells 0 cogs left 0` in every run. 13 NOP controls `as expected` (L428, L493, L558, L623, L688, L753, L818, L883, L948, L1013, L1078, L1143, L1208). `data changed 16` appears in exactly the 16 WRFAST runs (L427 ... , including the NOP control and the waiting form); 160 runs show 0, 32 LOCKREL runs add `C=1 after the holder's LOCKREL WC in 0`. Per-variant sampling: 8 af cells x 2 reps x 14 gaps = 224 trials. L1523 and L1548: for F2 of LOCKRET and COGSTOP "a . here is NOT SEPARABLE (escaped, or released and done later)". There is no in-arm positive control for any follower (nothing released), only the RDLONG single read in the same run.

### A6. SETQ block read (arm B, runs 288-302; script, cell counts per d)

Per-d outcome cells (2 reps agree in every cell: trial counts are exactly 2 x cells, `mixed 0`):

| d | P | H | X | `.` | single-read P at g=d | P ⊂ single P | `.` == single S | regs changed (trials) |
|---|---|---|---|---|---|---|---|---|
| 4 | 15 | 46 | 3 | 0 | 54 | yes | no (single S = 10, none `.`) | 36 |
| 6 | 16 | 48 | 0 | 0 | 61 | yes | no (single S = 3, none `.`) | 32 |
| 7 | 16 | 48 | 0 | 0 | 63 | yes | no (single S = 1, none `.`) | 32 |
| 8 | 16 | 48 | 0 | 0 | 64 | yes | yes (both empty) | 32 |
| 9 | 14 | 42 | 0 | 8 | 56 | yes | yes | 28 |
| 10 | 12 | 36 | 0 | 16 | 48 | yes | yes | 24 |
| 11 | 10 | 30 | 0 | 24 | 40 | yes | yes | 20 |
| 12 | 8 | 24 | 0 | 32 | 32 | yes | yes | 16 |
| 13 | 6 | 18 | 0 | 40 | 24 | yes | yes | 12 |
| 14 | 4 | 12 | 0 | 48 | 16 | yes | yes | 8 |
| 15 | 2 | 6 | 0 | 56 | 8 | yes | yes | 4 |
| 16 | 0 | 0 | 0 | 64 | 0 | - | yes | 0 |

- Counting the cells myself (not the program's headline): at every d the right block `.` occurs exactly in the cells where the single read escapes, **except** d = 4, 6, 7, where 10, 3, 1 single-S cells are not `.`: at d4 3 are X and 7 are H, at d6 all 3 are H ((0,7), (1,0), (1,7)), at d7 the 1 is H ((1,0)).
- P cells: every P cell has (ar - af) mod 4 = 0, and at every d >= 6 every cell outside `.` with (ar - af) mod 4 = 0 is P and every other one is H (no H cell with (ar - af) mod 4 = 0). At d4 the rule has one exception: af1/ar5 has (5-1) mod 4 = 0 but is X (L1288 row 1 col 5).
- d4 X cells: (0,5), (1,5), (1,6) (L1288 rows 0, 1). Their printed record (L1290, cell 5 = af0/ar5, rep 0): scalars $C3C3_0003 $C3C3_0003 $0F0F_0004 0 0 1 $8000_0000 $C3C3_0003, then the cog block $5A5A_0105 $5A5A_0106 $5A5A_0107 $5A5A_0107 $C3C3_0003 x4. Right for ar5 is $5A5A_0105 + j (S1523): longs 0-2 right, long 3 repeats long 2 (right is $5A5A_0108), longs 4-7 seed. Only this one X record is printed (S1453 keeps the run's first X trial).
- `cog regs changed` per run equals the number of P trials (plus the 6 X trials at d4), all `LUT changed in 0`. The printed first change: cell 0, 2 registers, `$000` was `$FB9D_D485` now `$0000_0060` (L1287 and the same at every d); the new value is not a block value.
- Controls (runs 288-290): `.` 128 of 128, regs 0, LUT 0.

### A7. SETQ first (runs 303-308; script)

Controls: setq/nop/rdlong (L1348), setq/nop/waitx #1/rdlong (L1352), setq/rdfast/waitx #12/rdlong (L1356): every cell q, 128 of 128 each, regs 0, LUT 0. Cells: d2 (run 306, L1360) P 43 q 21; d4 (run 307, L1364) P 54 q 10; d5 (run 308, L1368) P 58 q 6. In each, the P set equals the NOP-shim single read's P set (runs 56, 57, 58) and the q set its S set, cell for cell; `cog regs changed in 0` (L1361, L1365, L1369), against a regs-changed count equal to the P trial count in arm B.

### A8. SETQ2 block read (arm Q, runs 309-322; script)

Controls: NOP and waiting `.` 128/128, regs 0, LUT 0 (L1373, L1378). Released runs: `not finished 0`, `cog regs changed in 0`. X cells per d: 64 at d4, 6, 7, 8; 56, 48, 40, 32, 24, 16, 8 at d9..d15; 0 at d16. As sets: X contains the single read's P set at every d; extra X cells outside the single P set: d4 10 ((0,5), (0,6), (0,7), (1,0), (1,5), (1,6), (1,7), (6,5), (7,5), (7,6): the same 10 single-S cells that are X/H in arm B), d6 3 ((0,7), (1,0), (1,7)), d7 1 ((1,0)), d8 and above 0. The `.` cells are the single-S cells not X (d9 af2, d10 af2-3, ...). `LUT changed in` (trials) per run = 128, 128, 128, 128, 112, 96, 80, 64, 48, 32, 16, 0, equal to the X trial count of each run (equality of totals; the log has no per-trial pairing). First LUT change per run: `longs changed 4`, first at `$000`, now `$5A5A_0106` (d4..d14, cell 0; L1382, L1388, ...) or `$5A5A_0107` (d15, cell 8, L1442); the `was` value `$5A5A_010D` at d6 is the previous run's last trial. The printed `first X trial` record (e.g. L1385) is the first 16 longs of the record: eight scalars and the **cog-register** block `R_BLK` (S311-S315, S1453 `longmove(@xraw, HUB_REC, REC_S + BLKN)`); the LUT destination lives at `R_LUT + BLKN` (S1348) and is not printed. S1534-S1543: an X is any block that is not (right and guards intact), not P, not q, not D; a right destination with a moved guard is also X. The four changed LUT addresses, their values, the destination and the guard longs are not printed (`integ` prints only the first changed address, S1659-S1670).

### A9. Other numbers

Runs 0-322 present (323), trials 29,720 (R 152, 0A 8,192, 0B 4,096, D 4,096, P 768, W 4,608, F 3,328, B 2,688, Q 1,792). 

## B. Rulings on the seven draft records

Common for all seven: the common fields (applicability, sha256, support) are correct (A1); each record's *KB:* paths exist (checked with ls: silicon_errata.yaml, rdfast, wrlong, rdlong, setq, setq2, wrfast, locknew, lockret, locktry, lockrel, coginit, cogstop, concepts/setq_block_ops, concepts/special_registers). Quoted Results match the log lines cited.

| # | Ruling | Why |
|---|---|---|
| 1 W1/W2 | **AGREE** | Title, Result (L1481-L1497, L1499-L1507) and cited rows (L353..L377 vs L206..L236, L381, L385, L389..L421) verified by A4. Outcome CONFIRMED right. W2 "lands" is held to its stated scope (cannot separate escaped from released-then-landed). |
| 2 D, every gap | **AGREE** (one wording fix) | Counts, nesting, MIDWAY/BETWEEN, premise, 16/18 absence verified (A2). Fix: the Relation line says "the E7 text names 8-15 clocks as failing"; `silicon_errata.yaml:120` says "fewer than 16 clocks later"; 8-15 appears in `rdfast.yaml:56, 66` for a different symptom (first RFLONG, a blocking RDFAST), so drop that clause. Outcome right; the absence at 16/18 is stated as "no occurrence in the tested configurations" and lists its fillers: §1.5.5 met. |
| 3 phase | **AGREE** | Counts and rows verified; I closed the draft's own gap (§10, "uniqueness of r"): only r = 3 fits P1R and P1W and only r = 2 fits the NOP shim (A3). Outcome right. |
| 4 SETQ block | **CLAIM TOO WIDE** (title) | (a) "exactly the alignments with (ar - af) mod 4 = 0": false at d4 for af1/ar5 (mod 0, but X, L1288 row 1 col 5). (b) "every other alignment completes with ... the primer ... or does not finish": three d4 cells are X (L1288, X 6 trials), so the title must carry them (the Verdicts line does). (c) Relation: "contradicts `setq.yaml:22` ... only in that they are now measured" mixes a KB line with the Parallax documents; against the documents the relation is `silent` (SD:3257 gives no block timing after a no-wait RDFAST). The rest verified: none of 64 `.` at d4, 6, 7, 8; `.` exactly the single-S cells from d9; P 15 16 16 16 14 12 10 8 6 4 2 0; regs 36 32 32 32 28 24 20 16 12 8 4 0; d16 clean. Suggested title tail: "every other alignment completes with long 0 the primer and longs 1-7 not written and cog registers changed (all and only the alignments with (ar - af) mod 4 = 0 at d >= 6; at d4 one more of them reads X and two other cells read X) or does not finish within 1 ms". Outcome CONFIRMED right. |
| 5 followers | **CLAIM TOO WIDE** | (a) The title and verdict say "no release in 224 trials per follower variant" for all 13 variants, but for F2 of LOCKRET and of COGSTOP the program's own note (L1523, L1548) says a `.` is NOT SEPARABLE (escaped, or released and done later); those two variants observed "the documented effect" and cannot say "no release". The record must carve them out in the title and in *Coverage*. (b) "at one ar": the LOCK*/COGSTOP followers have no address operand and F1's follow-read is at table slot 0; only WRFAST (window address) and COGINIT (image address) carry an address, fixed. State "no ar swept" instead of implying an alignment dimension that only exists for those two. (c) Claim count: 13 variants x 16 runs = 208 runs, 3,328 trials: verified. Outcome NOT-OBSERVED right; "no in-arm positive control" stated: §1.5.5 met except (a). |
| 6 SETQ first | **AGREE** (wording note) | q 128/128 x 3 and P/q cell sets verified (A7). The "released single read" wording is true of the P cells; the q cells are escaped single reads. The discriminator "cog regs changed 0" is post-hoc (arm B's P trials changed registers in a count equal to the P trial count, not paired trial by trial), and the header's NOT TESTED (Q lost only when the RDFAST releases) is covered only through that discriminator: say so in *Coverage*. Outcome right. See the served-line note on ALTx/AUGS/AUGD below before proposing the "immediately before" wording. |
| 7 SETQ2 | **CLAIM TOO WIDE** | (a) Title: "in the cells where the single read is released (all 64 at d = 4, 6, 7, 8 ...)" is inconsistent: the single read is released in 54, 61, 63, 64 cells at g4, 6, 7, 8; the 64 X include the 10, 3, 1 cells where it escapes. (b) "in every such trial changed LUT longs" rests on equal totals (LUT-changed trials = X trials per run), not on a per-trial pairing: say "in as many trials as were X". (c) The Result's closing sentence "right block not read" is wider than the title's "right block with intact guards"; X also covers a right destination with a moved guard (S1534-S1543) and the destination is not printed. (d) Outcome "CONFIRMED (what was printed)": the parenthesis is not in the §1.5.4 legend; use `CONFIRMED` for the narrowed claim. (e) Kind `erratum-reproduction`: E7 as served does not list SETQ2 (it is listed as untested, `rdfast.yaml:69`), so `characterization` is what the run supports. Verified: X counts, regs 0, never hung, first-change facts, d16 and waiting clean. |

Totals: AGREE 1, 2 (fix), 3, 6 (note); CLAIM TOO WIDE 4, 5, 7; no DISAGREE.

## C. The three "differences" claims

1. **Arm Q's printed X record is the cog-RAM block, not the LUT destination: CONFIRMED.** The record layout is `R_BLK = REC_S = 8`, `R_LUT = R_BLK + BLKN` (S311-S315); `xraw` is the first `REC_S + BLKN` = 16 longs (S430, S1453) = eight scalars + `R_BLK`; the Q classification reads `R_LUT + BLKN` (S1348). So the `$C3C3_0003` x 8 in L1385 .. L1445 is the unused cog block. The log says nothing about the destination.
2. **The printed d6/d7 SAME CELLS exclude H cells: CONFIRMED.** L1552 and L1554 say "over the 16 cells that finished (H, ... left out)". By my cell counts the single read escapes in 3 (d6) and 1 (d7) cells that are all H in the block run, and no cell at d4, 6, 7, 8 reads `.`. The draft's 10/3/1/0 and "d4: 3 X + 7 H" are right. One qualification for the filing: H is "no reading", so the supported statement is "no right block in these cells", not "released there".
3. **Arm B's "partial right block": CONFIRMED for the one printed record only; TOO WIDE as the draft's §6 puts it** ("three d4 cells read X (a partial right block)"). The printed record (L1290, af0/ar5) has three right longs, a repeat of the third, four seeds. The other two X cells (af1/ar5, af1/ar6) are not printed (S1453 keeps one X per run). Also "partial right block" is slightly generous: long 3 is not a right long. Wording to file: "the one printed X record: longs 0-2 right, long 3 a repeat of long 2, longs 4-7 unwritten; the other two X cells were not printed".

## D. SETQ2 filing: "right block not read in any released cell" with the LUT writes as an unexplained observation

**Not supported as worded; a narrower sentence is.** Supported: in no cell of the 64 (including every cell where the single read is released, and 10, 3, 1 cells where it escapes at d4, 6, 7) was the SETQ2 block classified `.` (right block, guards intact); every such cell is X, none P, q, D or H; cog registers unchanged; the LUT-changed trial count equals the X trial count at every d; the first changed LUT long is `$000` holding a block-source long (j = 6 for ar0, j = 7 at d15 cell 8), 4 longs changed in the first changed trial of each run. Not supported: that the right block was *not read*. `cls_blk` returns X also for a right destination with a changed guard long, and neither the destination nor the guards are printed. Also "released cell" must be defined (cells where the single read releases) and the 10/3/1 extra cells named. The LUT writes themselves are correctly an unexplained observation (four addresses, values, destination and guards unknown). To explain it the rig must print, for the first X trial of a run, `R_LUT` (24 longs) and every changed LUT address with old and new value.

## E. Served YAML list (§9 of the draft), each line opened

| Draft entry | Line real and text as quoted? | Judgement |
|---|---|---|
| `silicon_errata.yaml:121` "a write is lost if another hub instruction follows" | yes (effect) | right to list; over-wide against W1 (read follower lost, NOP follower lands) |
| `:121`, `rdfast.yaml:66`, `rdlong.yaml:25` SETQ block "writes one wrong long ... leaves the rest unwritten" | yes; but `:121` has no "leaves the rest unwritten" (only `rdfast.yaml:66`, `rdlong.yaml:25`) | list is fine, cite `:121` for "writes one wrong long ... or the cog does not finish" |
| `:120` "affects" | yes | omits SETQ2 block read: right |
| `setq.yaml:22` "Distances between 4 and 16 clocks are not documented" | yes, exact | right |
| `setq.yaml:25`, `setq2.yaml:52`, `muxq.yaml:92`, `concepts/special_registers.yaml:57-58` (Q persists until ...) | all real | **`muxq.yaml:92` is wrongly listed**: it concerns a MUXQ directly after its SETQ and nothing run here touches MUXQ or Q's value. The other three are statements about Q's *value*, which the log does not test; they are adjacent wording at most. The block-use wording a reader would infer from is `rdlong.yaml:14`, `concepts/setq_block_ops.yaml:11-12` and `setq2.yaml:12` ("Use before RDLONG/WRLONG/WMLONG"). |
| `rdlong.yaml:14-15`, `concepts/setq_block_ops.yaml:11-12` "prior"/"before" | real | right |
| `silicon_errata.yaml:122`, `rdfast.yaml:57, 68` no-wait WRFAST | real; 57 "has no such effect", 68 "releases nothing" | "not touched": right |
| `wrlong.yaml:26`, `wrword.yaml:19`, `wrbyte.yaml:17`, `rdfast.yaml:66` "if a hub read follows at once" | real | already narrow: right |

**Missing from the list:** (1) `language/pasm2/rdfast.yaml:69` `untested: ... SETQ2 block reads ...` is made stale by record 7. (2) Before proposing "the block transfer needs the SETQ immediately before the RDLONG" (draft §9), note that the served `rdlong.yaml:22`, `wrlong.yaml:23`, `wmlong.yaml:23` and `concepts/setq_block_ops.yaml:19-26` (EF-067) say a block transfer with an ALTx, AUGS or AUGD between the SETQ and the transfer still moves the expected number of longs. The wording must carve those prefixes out (the log tested NOP, WAITX and RDFAST between, not ALTx/AUGx).

## F. Other points on the draft

- §6a (WRFAST `data changed 16`): the log supports "16 in all 16 WRFAST runs, NOP control and waiting form included, every cell `.`", which fits a counter incremented on every trial (S1582 `wfOth > 0 and info[...]++`); the short-circuit rule is unverified (no hit for ANDALSO or short-circuit in `spin2-v55-text.txt`), so file it as "candidate cause", not "explained".
- §1 "Run ... to 15:34:53" is the logger session; the program ran 15:33:49 to 15:34:23.
- §7 (F-653) is right: no run follows a released WRLONG with a non-read hub instruction.

## G. Not checked

- No raw canary or checksum value exists in the log (flags only).
- Visit-1 vs 1B mechanical diff, the draft's §3 statements about `pc-analysis.md`, and the draft's per-line greps of arm F other than the script's counts.
- The spin2 compiler's `and` evaluation; `pnut-ts` version; the downloaded stream's hash.
- Whether H is a stall or a slow finish; what the SETQ-block `$000` value `$0000_0060` is.
