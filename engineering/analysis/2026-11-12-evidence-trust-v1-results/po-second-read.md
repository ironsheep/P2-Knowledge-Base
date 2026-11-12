# P-O second read (independent re-derivation), run 2026-11-12 Visit 1

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2`
Log: `.../tests/logs/debug_261112-134447.log` ("L" = log line). Method: part A was done from the source header and raw log before `po-analysis.md` was opened; part B then checked each draft EF record against part A and against the cited documents.
Scratch scripts (re-runnable, Python 3 `-I`): `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/de1cbd16-1d26-4d65-9835-752af3fc90c9/scratchpad/xoro.py`, `.../seuss.py`, `.../qdiv.py` (each takes the log path as its argument).

## Tally

20 draft EF records: **17 AGREE** (5 of them with a one-line text correction, marked *), **3 CLAIM TOO WIDE** (E15, E19, E20), **0 DISAGREE**.
Arm W (6 cells, RIG FAIL) and RETIn (NOT MEASURED) not re-analysed. No other verdict depends on arm W (see A7).

---

## Part A. Independent derivation from the raw log

### A1. XORO32 (L29-L47) and `??` (L48-L63)
Implemented xoroshiro32++ [13,5,10,9] and xoroshiro32+ [14,2,7] on 16-bit words in `xoro.py`, eight candidate models (constants, result halves order, state halves order; two steps per XORO32), applied to the eight seeds, 8 steps each, against the 128 printed (result, state) values.

| variant (bit0 `+`, bit1 result halves swapped, bit2 state halves swapped) | my matches of 128 | program's (L38-L46) |
|---|---|---|
| 0 (++ [13,5,10,9], result {second,first}, state {s1,s0}) | **128** | 128 |
| 1 | 0 | 0 |
| 2 | 64 | 64 |
| 3 | 0 | 0 |
| 4 | 8 | 8 |
| 5, 6, 7 | 0, 0, 0 | 0, 0, 0 |

Per seed under variant 0: 16 of 16 for each of the 8 seeds (so the 5 out-of-sample seeds `$8000_0000`, `$1234_5678`, `$0000_FFFF`, `$FFFF_FFFF`, `$5555_AAAA` give 80 of 80). **XORO32 tally: 128/128 (++), 0/128 (every "+" variant).** The tally and every variant count equal the program's.
`??` byte/word (L50-L61), each of the 6 cases recomputed: model result of the zero-extended value equals the printed `??` result in all six (`$6269_0201`, `$2884_DEF0`, `$34B1_0081`, `$6269_0201`, `$2F79_9E6C`, `$9124_8100`); the low byte/word of my model state equals the variable afterwards (`$05`, `$93`, `$C0`, `$8405`, `$3D93`, `$C000`); neighbour longs read back intact (`$..C3_C2C1`, `$C7C6_C5C4`, `$..C8C9`, `$CCCD_CACB`). The `??` on a long (L48, 128 of 128) is the program comparing `??l` with the PASM pairs; those pairs equal my model on all 128, so it stands. Result is 32 bits wide (upper bits set in every row). BYTE STATE 3/3, WORD STATE 3/3 confirmed.

### A2. SEUSSF / SEUSSR (L64-L112)
`seuss.py` rebuilt the bit map and constant from the printed output of 0 and of each single bit, and predicted the 17 check inputs from it: SEUSSF 17/17 and SEUSSR 17/17 (the printed predictions are reproduced). Both maps are permutations (32 distinct targets); the printed `p` and `c` equal mine (c_F `$354D_AE51`, c_R `$EB55_032D`). p_R is exactly the inverse of p_F, and R(F(x)) = x and F(R(x)) = x on all 50 program inputs and on 100,000 random 32-bit inputs (0 failures). From `$1234_5678` the first return is iteration **32** for both (L107 confirmed). Further, not measured: each bit map is a single 32-cycle, F^32 is the identity on 0, every single bit and `$FFFF_FFFF` (so, being affine, on every input), and 2,000 random starts all had period 32. Inverse 50/50 and period 32/32 confirmed.

### A3. RGBSQZ, ALTI, AUGS/AUGD (L113-L153)
RGBSQZ: single-bit outputs L113-L114 and the 8 patterns recomputed from CSV:411 equal the printed column and the computed column; bit 31 of the result is 0 in all 40 (**six** of the 40 inputs have D[31] set: bit 31, `$FFFF_FFFF`, `$8000_0000`, `$A5C3_96FF`, `$FFFF_FF00`, `$8000_00FF`). ZERO confirmed.
ALTI: worker source (`xw_alti`, source L2530-L2573) read. Case 0 (I = 1, register-next): r = marker's value `$1234_5678`, not its address `$BD` (L120-L121): NOT SUBSTITUTED. Case 1 (I = 0, immediate-next): r = `$BD`, not the register's value: NOT SUBSTITUTED. Case 2: result went to r2 with r2 = `$1234_5678` (register read, not `$BD`): NOT SUBSTITUTED. Case 3: d = `$0ABC` = xa_s's value, not its address `$BE`: NOT SUBSTITUTED. Controls: execute with I set gave 5 (L136), I clear gave the register's value `$F601_64A9` = `long[@x_ent][5]` (L139, L142). 4/4 NOT SUBSTITUTED, both controls held.
AUGS/AUGD: controls 5, `$A5A5_A005`, `$A5A5_A005` (L144-L147); AUGS A,AUGS B,MOV #5,MOV #7 -> `$5A5A_4005`, 7; AUGD A,AUGD B -> LUT[$10] `$5A5A_4005`, LUT[$11] 7; AUGD A,AUGS B -> r1 `$5A5A_4005`, LUT[$13] `$A5A5_A007` (L146, L148, L149). SECOND REPLACES x2, INDEPENDENT confirmed.

### A4. CORDIC read orders, hold depth, fill sweep (L226-L385)
Cases 7, 8, 12, 13 are the only orders that separate the models. Measured (L233-L304 value lines, decoded: X = -k, Y = k-1):
- case 7, N = 2, X X Y Y: -3 -5 **4 4**; independent queues predict Y 2, 4 (printed L271); one held per channel predicts 4 4 (L272). Held.
- case 8, N = 2, Y Y X X: 2 4 **-5 -5**; independent predicts -3 -5. Held.
- case 12, N = 3, X X X Y Y Y: -3 -5 -7 **6 6 6**; independent predicts 2 4 6. Held.
- case 13, N = 3, Y Y Y X X X: 2 4 6 **-7 -7 -7**; independent predicts -3 -5 -7. Held.
Cases 6, 9, 10, 11 (and the controls 0-5) read as both models predict. Count independent 0, held 4, both 4, neither 0: equals L367. In every separating case the channel read last returned the last-arrived result and repeats it with 2-clock reads (L270, L276, L300, L306), the other channel read in order; so each channel keeps only the latest arrival. ONE HELD confirmed.
Hold depth: delayed (WAITX #400) cases 15..22 each return only the last result of their channel, repeatedly (N = 2: -5 x3; N = 3: -7 x4; N = 4: -9 x5; N = 6: -13 x7; N = 8: -17 x9; Y channel N = 2: 4 x3; N = 4: 8 x5; X Y X Y: -5 4 -5 4). h = 1 fits all, h >= 2 would show an earlier value in case 15 (X3 X5 X5), which was not read; mask `$1` (L371) confirmed.
Fill sweep (L373-L384): N = 1..7 in order from -3; N = 8 starts at -5, N = 9 at -7, N = 10 at -9, N = 11 at -11, N = 12 at -13 (the first N-7 results absent, 7 then the last repeated). N = 1..7 clean confirmed. The pattern is what one held result per channel gives when the first read starts after more than one result has arrived; I did not derive the clocks (the first reader did not either).
Empty reads: case 6 read 3 returns Y 2 again in 2 clocks, QMT 1 (L262-L267, L270 column `50 2 2`); after QDIV X `$14D` again in 2 clocks QMT 1 (L604-L606); after QSQRT 144 X `$C` again in 2 clocks QMT 1 (L610-L612). GETQY after QSQRT 144 returns 0 (not the earlier Y 2), 2 clocks, QMT 0 (L607-L609): n = 1, a perfect-square radicand, so 0 cannot be told apart from "the remainder" and from "a constant 0". Restarted cog: X `$FFFF_FFF5` (-11), Y 10 in 2 clocks each, QMT set after (L600-L603): the marker's X and Y.

### A5. QDIV over 32 bits (L517-L599)
`qdiv.py` recomputed the 64/32 true quotient and remainder for all 24 divides: the printed "true quotient" column equals mine in all 23 non-zero-divisor rows (case 6, S = 0, is the EF-089 control). In range (cases 0-3, 23): hardware equals the true Q and R exactly (case 2 `$8000_0003` r 1; case 3 `$FFFF_FFFF` r `$FFFF_FFFE`). Over range, cases 7..19:

| class (program) | cases | what I see |
|---|---|---|
| SATURATE-fit (Q = `$FFFF_FFFF`) | 7, 8, 10, 12, 17 | R = lo + S in all five (9, 2, 1, `$8000_0000`, `$A`), not the true R |
| EF-116 pattern (Q `$FFFF_FFFE`, R = lo + 2S) | 18, 19 | `$B` = 1 + 10, `$19` = 9 + 16; the two controls 4, 5 also (`$B`, `$13`) |
| OTHER | 9, 11, 13, 14, 15, 16 | Q = `$FFFF_FFFD`, `$FFFF_FFF9`, 0, 0, `$FFFF_FF9E`, `$EDCB_B864` |
| WRAP | none: no Q equals the low 32 bits of the true quotient (case 13's true low long is `$FFFF_FFFF`, hardware gave 0) | |

Counts 0 / 5 / 2 / 6 and "WRAP or SATURATE 0" equal L591-L592. Also: `Q*S + R = lo (mod 2^32)` holds in all 24 rows (every flag 1), and Q = (S - 1 - hi) mod 2^32 holds by hand in 10 of the 13 new over-range cases (7-12, 15, 17-19) and in both EF-116 controls (4, 5); cases 13, 14, 16 fail it: this reproduces the first reader's post-hoc observation (their item 12), untested beyond these rows. NO ONE RULE confirmed. QFRAC cases 20, 21, 22 equal QDIV cases 4, 5, 10 in Q and R (`$FFFF_FFFE`/`$B`, `$FFFF_FFFE`/`$13`, `$FFFF_FFFF`/1); QFRAC {0,1000}/3 = 333 r 1, exact.
QVECTOR: the six points give angles `$0`, `$4000_0000`, `$8000_0000`, `$C000_0000`, `$2000_0000`, `$A000_0000`, lengths 1000 x4 and `$586` (1414) x2 (L613-L624). Control QROTATE (1000,0): by `$4000_0000` -> (0,1000), by `$2000_0000` -> (`$2C3`,`$2C3`) = (707,707): counter-clockwise, 2^32 per turn. Round trip (300,400) -> length `$1F4`, angle `$25C8_0A3B` (0.14758 turn = atan2(400,300)/360) -> (300,400). SAME UNIT confirmed.

### A6. Arm A: crossing timing and the race (L775-L879)
Timing: aligned offset 0 / 2 costs `9 8 7 6 5 4 3 10` (WR) and `15 .. 9 16` (RD); every crossing form is the same list +1 in all 8 phases (L775-L802). Premise confirmed.
Race, from the raw counts: every repeat's A + B = 40,000 (case 0: `$7EF4` + `$1D4C`; cases 1-3: `$8238` + `$1A08`; case 4: `$8239` + `$1A07`; controls case 6: 11,923 + 14,999 + 13,078 torn; case 7 likewise 12,858 torn), reader window inside the writer window in every one of the 16 repeats (reader start later, reader end earlier; checked on every L806-L873 triple), changes 4,164..5,000 against the floor of 1,250. Controls: aligned long and in-long word 0 torn; the byte-by-byte writes torn in 13,078 and 12,858 of 40,000. So the detector sees a tear when the write is split by several clocks.
**NOT-OBSERVED, and what would make the absence transient (§1.5.5): not adequately checked by the rig.**
- The two loops are deterministic. The counts are identical across the two repeats of each case and identical across cases 1, 2, 3 (offsets 1, 2, 3: `$8238`/`$1A08`/`$1046` every time) and almost identical for case 4 (`$8239`/`$1A07`/`$1044`). Cases 0 and 5 give `$7EF4`/`$1D4C` and exactly 5,000 changes = 40,000 / 8, B in exactly 3 of 16 reads. That is a periodic interleaving of about 16-19 reads, replayed 2,000+ times, with at most a one-read drift over 40,000. The `WAITX i AND 7` (writer) and `WAITX (3 i) AND 7` (reader) vary the phase inside that period, but the rig does not record which reader-slot / writer-slot relative phases occurred. "Repeated (2)" therefore adds stability under one condition, not coverage (§1.5.5, second bullet).
- The detector control is wide-window: the byte-by-byte tear is a split of several clocks. It shows the counter works, not that a 1-clock window between the two halves of a crossing access was ever hit.
- One cog pair (reader 1, writer 2) only.
- My own hypothesis, not tested: the crossing access costs exactly +1 clock (A timing), so a crossing access touches its two hub slices on adjacent clocks; with both cogs doing that, a read cannot fall between a write's two halves at any phase. That would make the absence structural, but nothing in this run shows it.

### A7. Arm W and dependence
The premise P0 missed (L637-L638, L655), the state-0 steps hung (L657-L676, nHung 6, L880), all six W cells print RIG FAIL (L664-L698). No other verdict reads W state: the worker cogs are stopped (`cogstop`) after each step, hub buffers are canary-fenced, no canary line appears in the log (`grep -a -c canary` = 0, so no canary RIG FAIL), and arms S and A ran after W with their own controls held (L717, L730, L773, L875). Nothing depends on arm W.

### A8. Triage counts re-checked
`grep -a -c VERDICT` = 84; `RIG FAIL` = 6 (all arm W); `NO READING` = 36 matches, every one legend text as the first reader states (printed readings in arm C and arm S are 1, 2 or 3); `.bin` sha256 `5587df96...da64414`, 58,800 B (L14) equal to the report's.

---

## Part B. The 20 draft EF records

Documents opened: every KB path in the `*KB:*` lines exists (23 files under `deliverables/ai/P2/`). Cited lines checked: CSV:14, :20 (+1 if crosses hub long), CSV:409-410, :411, :413 (`xoroshiro32+`); PM:681, :4875; DS:925, :1557; HM:655 (hidden X/Y registers, "overwritten by the following result"); SD:69 ("XORO32 improved."), :486, :3173, :3184-3205, :3331-3341, :3362, :3413, :2174-2175; YAML: `op_rand.yaml:14`, `:132`, `random_generation.yaml:11`, `:35`, `xoro32.yaml:13/17/19/90`, `cordic.yaml:105/111/130/138`, `getqx.yaml:31-34`, `qdiv.yaml:117-118`, `qvector.yaml:60/67`, `p2-architecture-mental-model.yaml:80-85/111`, `alti.yaml:43`, `augs.yaml:46`, `augd.yaml:36`, `rgbsqz.yaml:14-16`, `rdlut.yaml:34/36-40/44-45`, `setluts.yaml:29`, `lookup_ram.yaml:85/91`, `seussf.yaml:15`: all real and as quoted.

| # | Record | Reading | Notes |
|---|---|---|---|
| E1 | XORO32 two xoroshiro32++ steps | **AGREE** | 128/128, "+" 0/128, 80/80 out of sample reproduced (A1). Result values verbatim. |
| E2 | `??` width, byte, word | **AGREE** * | Values verbatim (A1). Correction: "not tested: `??` on an object VAR" is not accurate as a gap: EF-101 ran `??` on a method local and an object VAR (P = L = V) for three nonzero seeds. |
| E3 | SEUSSF/SEUSSR | **AGREE** | p, c, 17/17, 50/50, period 32 reproduced; p lists verbatim (L66, L87). I can add: each map is a single 32-cycle and F^32 = identity on the basis, so the period holds for every input (derived from the printed maps, not a measurement; the record's own claim, `$1234_5678` only, is fine). |
| E4 | RGBSQZ | **AGREE** * | Correction: six inputs have D[31] set, not "the four" (it omits `$A5C3_96FF` and `$FFFF_FF00`); the verdict is unchanged. |
| E5 | ALTI Dest[18] | **AGREE** | Hand-traced from `xw_alti`; the claim is limited to the four configurations and says so. |
| E6 | second AUGS/AUGD | **AGREE** | Values verbatim. |
| E7 | RDLUT/WRLUT PTRx families | **AGREE** | 38 + 5 control cases; family counts 14/14/4/4/2 sum to 38; SD:3184-3205 table scale 1 read correctly. "Low 9 bits" rests on PTRA `$205`, `++` at `$1FF`, `[5]` at `$1FE`, `[-5]` at 2 (all as printed). |
| E8 | RDLUT/WRLUT register S and `##` | **AGREE** | Within the bit patterns listed (`$205`, `$FFFF_FE05`, `$8000_01F3`, `$100`; `##$105`, `##$2105`); the record's own "not tested" covers the rest. |
| E9 | SETLUTS enable/disable boundary d0 = d1 = 2, +-1 | **AGREE** | Arrays L718-L729: non-arrival d = -20..1 and arrival d = 2..20 (enable), the reverse (disable), 3 of 3 repeats; e = 0 in every round, 2o = 0 in all 16 counter rounds. The three repeats are one deterministic sweep; the sweep over d is the coverage. |
| E10 | block sizes | **AGREE** | Counts verbatim (arrived = longs, unchanged = 512 - longs, other 0, disabled receiver 0 of 128). |
| E11 | CORDIC one held result per channel | **AGREE** * | Reading reproduced (A4). Text correction: the Verdicts line says "of the eight orders that can separate (cases 6-13), 4 read ONE HELD and 4 read as both"; only the four orders 7, 8, 12, 13 can separate, the other four cannot, so "eight orders that can separate" is wrong as written. The fill-sweep sentence (N >= 8 loses the first N-7) is correct as a reading of the values; EF-053 sweeps FILL 1..7 only, so "N = 8 loses the first result" is new here, not agreement with EF-053. |
| E12 | empty GETQY / after QDIV / after QSQRT | **AGREE** | All three stale, 2 clocks, QMT 1 (A4). |
| E13 | GETQY after QSQRT 144 returns 0, QMT clear | **AGREE** * | n = 1 and one radicand, already stated; 144 is a perfect square, so Y = 0 may be a remainder, not a constant, and the record should say it does not tell them apart. Correction: "SD:3353 name only the X root": SD:3353 says only "Compute square root of {S:D}" and names neither register; the X-only wording is `cordic.yaml:69`. |
| E14 | X, Y survive COGSTOP/COGINIT of the same cog | **AGREE** | Values and clocks verbatim; n = 1, one marker, and the record says so. |
| E15 | hub ops in WAIT/DRAIN/FILL vs WAITX of equal period | **CLAIM TOO WIDE** | DRAIN/FILL part reproduced: 7 of 9 operations lost exactly when a WAITX of the same mean period lost; the two period-15 DRAIN operations have no rung. But the WAIT position lost nothing for any of six operations (op intervals 4..17 clocks); the only WAITX points are #8 (12 clocks, clean) and #40 (44 clocks, lost), so nothing between 17 and 44 was run and "UNDISTURBED" there says only that an op of up to 17 clocks did not lose a result, which a WAITX of 17 would not either. The title and the sentence "elapsed time, not the hub access, explains the loss" hold for DRAIN and FILL in the periods measured; for WAIT there is no loss to explain. Also the equality is of mean period only (RDLONG DRAIN: largest interval 18 against the rung's 16). One typo: "GETQX/GETQ/op". |
| E16 | QDIV over 32 bits, no one rule | **AGREE** | Table reproduced (A5). The record's coverage does not note that the five Q = `$FFFF_FFFF` cases carry R = lo + S, not the true remainder; adding that keeps "SATURATE" from being read as a true saturation. |
| E17 | QDIV in-range extremes, QFRAC | **AGREE** | Values verbatim; QFRAC cases equal QDIV 4, 5, 10. |
| E18 | QVECTOR angle unit | **AGREE** | 6 of 6 angles exactly the QROTATE unit, round trip exact; QROTATE controls reproduced. |
| E19 | crossing access +1 clock | **CLAIM TOO WIDE** | The numbers are right (+1 in all 8 phases). The title ("A hub access that crosses a long boundary costs one more clock than the aligned access") is unqualified; tested: cog-executed RDLONG, WRLONG at offsets 1, 2, 3 and RDWORD, WRWORD at offset 3, with the 8 phases set by one hub read and WAITX. Needs "for cog-executed RDLONG/WRLONG/RDWORD/WRWORD in the tested forms". |
| E20 | no torn value, NOT-OBSERVED | **CLAIM TOO WIDE** | Outcome NOT-OBSERVED is right, wording is not: (1) *Support: repeated (2)* and "torn 0 in 8 of 8 repeats" count identical deterministic runs as repeats (A6): the A/B/change counts are identical across the two repeats and across offsets 1, 2, 3, so the 8 repeats are one interleaving per case, and §1.5.5 says repeated identical runs add no coverage. (2) The record states "the loops' WAITX varying the hub phase" but the rig never recorded which relative slot phases occurred, so the §1.5.5 step "state what would make it transient and check that" is stated, not done; the record should say the relative phase was not logged. (3) The byte-by-byte control is a wide-window tear, so it does not show a 1-clock window can be hit. (4) The closing sentence ("a crossing read may be unable to fall between a crossing write's two halves ...") is speculation and belongs in a note, not the record. Wording to carry: "no occurrence was observed in this rig's fixed reader/writer loop pairing (one cog pair, one deterministic interleaving per case)". |

## Ledger and register remarks
- F-651 (xoroshiro32++): settled by A1; the five served mentions in the report (op_rand.yaml:5, random_generation.yaml:11/:35, xoro32.yaml:13/17/19/90) exist as listed.
- F-652: settled by A4; `cordic.yaml:105` ("advance independently") exists as quoted. `cordic.yaml:111` `empty_read` already says "or by GETQY" as a not-documented item.
- The report's §7 line "EF-053: agrees (N = 8 loses the first result)": EF-053 stops at FILL = 7; the N >= 8 loss is an extension. EF-053 says results are lost "silently ... wrong numbers, not missing ones"; the new fill-sweep values are the held-result pattern, consistent with that.

## Not checked
- Board revision (Rev C), `pnut-ts` v1.55.10: not in the log; I rely on the report and the `.bin` hash (matches).
- The arm-W diagnosis (premise P0, XMT hypothesis) and the proposed fix; deliberately not re-analysed.
- CORDIC clock timing (arrival spacing, fill-sweep loss) not derived; the held model is accepted from the values.
- Source text beyond the cited lines (the C/S worker code was not re-traced beyond what A6 and the ALTI case needed).
- No hardware; nothing was re-run.
