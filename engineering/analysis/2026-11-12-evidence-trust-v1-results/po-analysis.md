# P-O analysis: bit-exact, LUT and CORDIC (run 2026-11-12, Visit 1)

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2`
Log: `.../tests/logs/debug_261112-134447.log` (git-ignored; "L" below = its line number). 886 lines; END line at L881; the 9-byte "ROUTING ERROR: Binary data in COG message" at L882-884 is the terminal after `=== END ===` (`Cog0  ESC CR LF`), not a rig line.
Build: `.bin` 58,800 bytes (L14 "Size: 58800 bytes"), SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414` (sha256sum of `tests/test-evidence-trust-po-bitexact-lut-cordic.bin`).
Reading rule applied: every verdict re-derived by hand from the raw lines below, not from a VERDICT line. **No verdict disagreed with its hand derivation; no canary line, no reading outside the pre-registered set except the arm W premise miss (section 3).**

Triage counts checked: 84 VERDICT lines (grep -c); 6 RIG FAIL lines, all arm W (L664, 672, 680, 686, 692, 698); `steps that hung 6` (L880), all six are arm W state-0 steps (L657, 660, 665, 668, 673, 676).
**The 36 "NO READING" hits are not readings.** `grep -n "NO READING"` matches only legend text: 23 are the legend of the arm C `case, reading (... 4 NO READING)` line (L231 .. L363, one per sequence case, every one printed 1, 2 or 3, never 4), 12 are the legend of the arm S block `reading (... 4 NO READING)` line (L741 .. L771, every one printed 1 or 2 as a control, never 4), and 1 is the hung-steps summary legend (L880). `grep -c "VERDICT.*NO READING"` = 0. There is no NO READING cell in this run. (The hung W steps would print NO READING by design, but arm W's gate prints RIG FAIL first.)

---

## 1. Summary table

Status column: **ACC** = accepted reading (EF draft in section 4); **RIG FAIL** = no result; **ctl** = control/premise, no EF of its own.

| # | Question (VO row) | Verdict as printed | My hand reading | Status | EF draft |
|---|---|---|---|---|---|
| X1 | XORO32 algorithm (VO-J-062, **F-651**) | TWO XOROSHIRO32++ [13,5,10,9] STEPS (L47) | variant 0 128/128, "+" variants 0/128; EF-101 control 48/48; model control 48/48 | ACC | E1 |
| X2 | `??` width on long / byte / word | EQUAL IN ALL 32 BITS (L49), BYTE STATE (L62), WORD STATE (L63) | 128/128; byte 3/3; word 3/3 (hand-checked, L50-61) | ACC | E2 |
| X3 | SEUSSF / SEUSSR | AFFINE PERMUTATION x2 (L108-109), inverse 50/50 (L110), period 32 x2 (L111-112) | bit maps distinct (checked), 17/17 checks, one check hand-computed, SEUSSR(SEUSSF(0)) = 0 hand-computed | ACC | E3 |
| X4 | RGBSQZ | D[30:0] AS CSV:411 (L118), D[31] ZERO (L119) | 40/40, 8 patterns hand-computed | ACC | E4 |
| X5 | ALTI Dest[18] | NOT SUBSTITUTED (L143) | 4/4 cases NOT SUBSTITUTED, both controls held (hand-traced) | ACC | E5 |
| X6 | second AUGS / AUGD | SECOND REPLACES x2 (L151-152), AUGD then AUGS INDEPENDENT (L153) | as printed; controls held | ACC | E6 |
| X7 | RETI1..3 in a debug ISR | NOT MEASURED by design (L154-155) | not a defect | n/a | - |
| L1 | PTRA forms | ALL AS PREDICTED (14 of 14) (L212) | each case's index and dPTR matched to its printed prediction | ACC | E7 |
| L2 | PTRB forms | ALL AS PREDICTED (14/14) (L214) | same | ACC | E7 |
| L3 | augmented PTRx index | ALL AS PREDICTED (4/4) (L216) | same | ACC | E7 |
| L4 | register-S address bits | ALL AS PREDICTED (7/7) (L218) | same | ACC | E8 |
| L5 | PTRx address bits | ALL AS PREDICTED (4/4) (L220) | same | ACC | E7 |
| L6 | augmented immediate address | ALL AS PREDICTED (3/3) (L222) | same | ACC | E8 |
| L7 | WRLUT with an index | ALL AS PREDICTED (2/2) (L224) | same | ACC | E7 |
| C1 | CORDIC read orders (VO-J-067, **F-652**) | ONE HELD RESULT PER CHANNEL (L368) | cases 7, 8, 12, 13 separate and all ONE HELD; 6, 9, 10, 11 BOTH; 0 INDEPENDENT, 0 NEITHER | ACC | E11 |
| C2 | hold depth | ONE RESULT PER CHANNEL, mask 1 (L371-372) | all eight delayed cases return only the last result; h = 1 only | ACC | E11 |
| C3 | empty GETQY | STALE (L369) | case 6 read 3: Y3 again, 2 clocks, QMT 1 | ACC | E12 |
| C4 | fill sweep N = 1..12 | CLEAN THROUGH N = 7 (L385) | N = 1..7 clean; N >= 8 loses the first N-7 results | ACC | E11 |
| C5 | hub op between commands and reads (WAIT), 6 ops | UNDISTURBED x6 (L493-498); WAITX #40 control LOST (L492) | all six clean; the control lost | ACC | E15 |
| C6 | hub op in drain / fill vs WAITX of equal period, 9 ops | 7 AS THE WAITX OF EQUAL PERIOD (L500, 504, 508, 510, 512, 514, 516); 2 NOT SEPARABLE FROM TIME (WRLONG and WRBYTE in DRAIN, L502, 506) | as printed | ACC (7), no reading (2, no rung of period 15) | E15 |
| C7 | QDIV over 32 bits (13 cases) | NO ONE RULE (L593) | 5 SATURATE-fit, 2 EF-116 PATTERN, 6 OTHER, 0 WRAP; none of the three rules holds | ACC (characterisation) | E16 |
| C8 | QDIV in range, {1,7}/2 and the largest quotient | EXACT x2 (L594-595) | exact, hand-checked | ACC | E17 |
| C9 | QFRAC in range {0,1000}/3 | EXACT (L596) | 333 r 1 | ACC | E17 |
| C10 | QFRAC over 32 bits vs QDIV (3 cases) | SAME AS QDIV x3 (L597-599) | equal q and r to cases 4, 5, 10 | ACC | E17 |
| C11 | first read after COGINIT of the same cog | KEPT ACROSS COGINIT (L603) | X -11, Y 10 returned, 2 clocks, QMT set | ACC | E14 |
| C12 | empty GETQX after QDIV | STALE (L606) | $14D (333) again, 2 clocks, QMT 1 | ACC | E12 |
| C13 | GETQY after QSQRT | NOT EMPTY, value 0 (L609) | 0 in 2 clocks, QMT 0 | ACC | E13 |
| C14 | empty GETQX after QSQRT | STALE (L612) | $C (12) again, 2 clocks, QMT 1 | ACC | E12 |
| C15 | QVECTOR angle unit | SAME UNIT AS QROTATE, counter-clockwise (L634) | 6/6 exact; round trip exact | ACC | E18 |
| C16 | QVECTOR then QROTATE | CONSISTENT (L635) | (300,400) returned exactly | ACC (in E18) | E18 |
| W1-W6 | WAITXMT WC/WZ/WCZ, no SETQ, flag set before / during | RIG FAIL x6 (L664 .. L698) | **RIG FAIL**: premise P0 missed (section 3) | **RIG FAIL** | none |
| S1 | SETLUTS #1 enable boundary | d0 = 2 (L734) | highest earlier-side d 1, lowest later-side d 2, adjacent, 3 repeats | ACC (+-1 clock) | E9 |
| S2 | SETLUTS #0 disable boundary | d1 = 2 (L738) | same | ACC (+-1 clock) | E9 |
| S3 | block sizes 1, 2, 3, 255, 256, 512 at starts 0, 5, $100, $1F0, $1FF | ALL ARRIVED x9 (L748-772) | each arrived = longs, unchanged = 512 - longs, other 0 | ACC | E10 |
| A1 | crossing access timing | ONE MORE THAN ALIGNED x8 (L778-802) | +1 in all 8 phases, every pair | ACC (premise, explains) | E19 |
| A2 | long at offsets 1, 2, 3; word at 3: torn? | NO TORN VALUE SEEN x4 (L876-879) | 0 torn in 2 repeats each, overlap proven; controls held | ACC (NOT-OBSERVED) | E20 |

Questions with a settled register finding: **F-651 settled, in favour of xoroshiro32++ [13,5,10,9] (two 16-bit-word steps per XORO32)**. **F-652 settled: the pages' "advance independently" is not the model; one held result per channel is.** Details in section 6.

---

## 2. Per-question hand-trace

### Arm X

**XORO32 (X1).** Model control L28: 48 of 48 EF-101 values. EF-101 control L37: hardware equals the EF-101 log in 48 of 48 (seed 1 row L29 equals `xlog` row 1: `$6269_0201 $8490_8405 $12A2_AE16 ...`; seed `$DEAD_BEEF` L30 `$6131_F82A $7A59_AE65 ...`; seed `$0001_0000` L31 `$4229_0200 $8410_A005 ...`, each equal to the table at source L3818-3823). Variants L38-L46: v0 (++, result {second,first}, state {s1,s0}) 128/128; v1 0, v3 0, v5 0, v7 0 (all four "+ [14,2,7]" variants 0 of 128); v2 (++ with result halves swapped) 64 (the 64 states, none of the 64 results); v4 8; v6 0. Out-of-sample seeds 3..7 under v0: 80 of 80 (L39).
Hand re-derivation (variant 0: r = rotl16(s0+s1, 9) + s0; s1 ^= s0; s0' = rotl16(s0,13) ^ s1 ^ (s1 << 5); s1' = rotl16(s1,10); two steps):
- seed `$0000_0001`: step 1 r1 = rotl(1,9)+1 = $0201, s0' = $2021, s1' = $0400; step 2 r2 = rotl($2421,9) + $2021 = $4248 + $2021 = $6269; s1^s0 = $2421, s0'' = rotl($2021,13) ^ $2421 ^ $8420 = $8405, s1'' = rotl($2421,10) = $8490. Result `$6269_0201`, state `$8490_8405`: equals L29 pair 1.
- out-of-sample seed `$8000_0000` (L32): s0 = 0, s1 = $8000: r1 = $0100, s0' = $8000, s1' = $0200; r2 = rotl($8200,9) + $8000 = $0104 + $8000 = $8104; state s0'' = $1000 ^ $8200 ^ $4000 = $D200, s1'' = rotl($8200,10) = $0208. Result `$8104_0100`, state `$0208_D200`: equals L32 pair 1.
- out-of-sample seed `$0000_FFFF` (L34): r1 = $FFFF + $FFFF = $FFFE; s0' = $FFE0, s1' = $FFFF; r2 = rotl($FFDF,9) + $FFE0 = $BFFF + $FFE0 = $BFDF. Result `$BFDF_FFFE`: equals L34 result 1.
Not hand-derived: the other 125 values (the program's own 128/128 count stands, plus the 48/48 EF-101 cross-check by independent recomputation in the log's own rows).

**`??` width (X2).** L48 128/128 on a long local against the PASM pairs. Byte (L50-55): start $01, `??` result `$6269_0201` = PASM result of the zero-extended byte; byte after $05 = low byte of PASM state `$8490_8405` ($05); neighbour longs `$05C3_C2C1` and `$C7C6_C5C4` = bytes $C1,$C2,$C3,(new byte $05) and $C4..$C7 intact. Start $EF: result `$2884_DEF0` both; byte after $93 = low byte of `$4504_3C93`; neighbours `$93C3_C2C1`, `$C7C6_C5C4`. Start $80: `$34B1_0081` both; byte $C0 = low byte of `$4842_00C0`. Word (L56-61): start $0001: result `$6269_0201`, word after $8405 = low word of `$8490_8405`, longs `$8405_C8C9` (neighbour $C8C9 intact), `$CCCD_CACB`; $BEEF: `$2F79_9E6C` both, word $3D93 = low word of `$A4A8_3D93`; $8000: `$9124_8100` both, $C000 = low word of `$0248_C000`. 3/3 and 3/3. The result is a 32-bit value (upper bits set in every row), so the result width is 32.

**SEUSSF / SEUSSR (X3).** SEUSSF(0) = `$354D_AE51` (L64: 894_283_345 = $354DAE51, checked). Single bits: bit 0 -> `$354D_A651`, XOR c = $0800 -> bit 11 (p(0) = 11, printed L66); bit 1 -> `$354D_AE71` -> bit 5; bit 2 -> `$3549_AE51` -> bit 18; bit 3 -> `$344D_AE51` -> bit 24: all equal the printed map. The 32 printed targets (L66) are 0..31 each once (checked), so a permutation. Hand check input `$1234_5678` (set bits 3,4,5,6,9,10,12,14,18,20,21,25,28 -> targets 24,27,19,20,26,21,3,7,16,15,1,29,14 = `$2D39_C08A`, XOR c = `$1874_6EDB` = 410_283_739): equals both predicted and measured at L68. All 17 further inputs: predicted == measured at L67-L83, 17/17 (the first, $FFFF_FFFF, is a consequence of the derivation, 16 are independent). SEUSSR: c = `$EB55_032D` (L85 = -346_750_163), map L87, again 32 distinct targets; its map is the inverse of SEUSSF's (p_F(0)=11 and p_R(11)=0, p_F(1)=5 and p_R(5)=1, p_F(2)=18 and p_R(18)=2); hand check SEUSSR(SEUSSF(0)): bits of `$354D_AE51` {29,28,26,24,22,19,18,16,15,13,11,10,9,6,4,0} map under p_R to `$EB55_032D` = c_R, so SEUSSR(SEUSSF(0)) = 0. 17/17 (L105). Inverse 50/50 both ways (L106); period 32 for both (L107). **Not hand-derived:** the 50-input inverse and the 32-iteration period (each needs 50 or 32 iterations; the log prints counts, not the iterates).

**RGBSQZ (X4).** Single bits (L113-114, status 1): bits 0..10 -> 0; bit 11 -> $1, 12 -> $2, 13 -> $4, 14 -> $8, 15 -> $10, 16-17 -> 0, 18 -> $20, 19 -> $40, 20 -> $80, 21 -> $100, 22 -> $200, 23 -> $400, 24-26 -> 0, 27 -> $800, 28 -> $1000, 29 -> $2000, 30 -> $4000, 31 -> $8000: exactly {D[31:27], D[23:18], D[15:11]} placed at bits 15:11, 10:5, 4:0. Patterns (source L3828) hand-computed: `$FFFF_FFFF` -> $FFFF; `$8000_0000` -> $8000; `$7FFF_FFFF` -> $7FFF; 0 -> 0; `$A5C3_96FF` -> $14<<11 | $30<<5 | $12 = $A612; `$5A3C_6900` -> $0B<<11 | $0F<<5 | $0D = $59ED; `$FFFF_FF00` -> $FFFF; `$8000_00FF` -> $8000: all equal L114. Computed column L115-116 equals measured column. Every output < 2^31 (largest $FFFF), including the inputs with D[31] set (bit 31, `$FFFF_FFFF`, `$8000_0000`, `$8000_00FF`): D[31] of the result reads 0, and bits 30..16 are 0 too.

**ALTI Dest[18] (X5).** Worker source L2544-2573. Case 0 (L120-123): template S = $BD (xa_m's cog address), I = 1, next `mov xa_r, 0-0` (register S). Substituted I would make $BD immediate: r = $BD. Measured r = `$1234_5678` = the register's value (L120) -> NOT SUBSTITUTED. Case 1 (L124-127): I = 0, next `mov xa_r, #0-0` (immediate S); substituted I would read register $BD = `$1234_5678`; measured r = $BD -> NOT SUBSTITUTED. Case 2 (L128-131): RRR = 100 (result -> template result field $BA = xa_r2), I = 1; measured r = $5E5E_5E5E (xa_r untouched, the result did go to xa_r2: r2 = `$1234_5678`) and r2 holds the register value $1234_5678 not the address $BD -> NOT SUBSTITUTED. Case 3 (L132-135): DDD = 100 alone, I = 1, next `mov 0-0, xa_s` (register S); measured d = $0000_0ABC = xa_s's value, not its address $BE -> NOT SUBSTITUTED. Controls: case 4 (I = 1, execute) r = 5 (L136); case 5 (I cleared, execute) r = `$F601_64A9` = `long[@x_ent][5]` (w5 = -167_680_855 = $F601_64A9, L142) -> both -1. nN = 4.

**AUGS / AUGD (X6).** Controls (L144-150): none r1 = 5; one AUGS r1 = `$A5A5_A005` = XG_A|5; one AUGD LUT[$10] = `$A5A5_A005`. Two AUGS (L146): r1 = `$5A5A_4005` = XG_B|5, r2 = 7: the second augment replaced the first, nothing pending. Two AUGD (L148): LUT[$10] = `$5A5A_4005`, LUT[$11] = 7. AUGD then AUGS (L149): r1 = `$5A5A_4005` (the AUGS B reached the immediate S), LUT[$13] = `$A5A5_A007` (the AUGD A reached the later immediate D): INDEPENDENT.

### Arm L (53 cases, every case run twice and repeated, else it would print NO READING)
Fill/dump: case 0 changed 0 (gFill true, L210 `-1`). Controls: cases 0, 36 as predicted; EF-118 forms (cases 1, 2, 37) as predicted (L210 `-1 -1 -1`). Each case's index and delta compared with the "pred" printed in its own name:
RDLUT PTRA forms L160-L170 (cases 3-13): PTRA-- 8 / -1; ++PTRA 9 / +1; --PTRA 7 / -1; PTRA[-3] 5; PTRA++[3] 8 / +3; ++PTRA[3] 11 / +3; --PTRA[3] 5 / -3; PTRA--[3] 8 / -3; PTRA[31] 39; PTRA[-32] at 40 -> 8; PTRA++[16] 8 / +16 (all equal their pred; none the scale-4 alternative). WRLUT PTRA forms 39, 40, 41 (L196-198): 8/-1, 9/+1, 7/-1, each exactly one changed long. PTRB (cases 14-22 L171-L179; WRLUT 43-47 L200-L204): 20; 22; 20/+1; 20/-1; 21/+1; 19/-1; 17; 20/+5; 16/-4; WRLUT 20, 20/+1, 22, 19/-1, 23/+3, each one changed long. Augmented index (23, 24, 25, 48; L180-182, L205): 48; 108/+100; 8/+300; WRLUT 48. Register-S bits (26-29; 49, 50, 52): $205 -> 5; $FFFF_FE05 -> 5; $8000_01F3 -> 499 = $1F3; $100 -> 256; WRLUT $205 -> 5, $FFFF_FE05 -> 5, $1F3 -> 499. PTRx value bits (30-33): PTRA $205 -> 5; PTRA++ at $1FF -> 511, dPTRA +1 (not wrapped); PTRA[5] at $1FE -> 3; PTRA[-5] at 2 -> 509 = $1FD. Augmented immediate (34, 35, 51): ##$105 -> 261; ##$2105 -> 261; WRLUT ##$105 -> 261 (so low 9 bits only, not PTRA[5] = 305). WRLUT with an index (38, 42): 10, 5. Family counts L211-L223: 14, 14, 4, 7, 4, 3, 2 AS PREDICTED, alternatives 0, OTHER 0. 53 cases = 2 plain + 3 EF-118 + 48 in the seven families.

### Arm C

Decode: X_k = -k = `$FFFF_FFFD` (k 3), `$FFFB` (5), `$FFF9` (7), `$FFF7` (9), `$FFF5` (11), `$FFF3` (13), `$FFF1` (15), `$FFEF` (17); Y_k = k-1 = 2 (k 3), 4 (5), 6 (7), 8 (9).
GETCT pair 2 in every sequence (every "2 0 :" line, L228 ..L363; EF-035). Controls L365-366: pair, EF-115 X X X X (case 0 L227) and Y X Y X (case 1 L233), EF-115 pairs (cases 2-4), EF-117 empty read (case 5: values X3, X3; first read 50 clocks, second 2, QMT 1; first-read comparison 50 > 6 L364), delayed N = 1 (case 14: X3, X3; QMT 1), pArr (X X X X reads 2..4 took 6 clocks: L228 `26 6 6 6`) all -1.
Read orders, measured (L226-L309):
| case | N, order | measured | independent predicts | one held predicts | reading |
|---|---|---|---|---|---|
| 0 | 4 XXXX | X3 X5 X7 X9 | same | same | BOTH |
| 1 | 2 YXYX | Y3 X3 Y5 X5 | same | same | BOTH |
| 2 | 2 XX | X3 X5 | same | same | BOTH |
| 3 | 2 XY | X3 Y3 | same | same | BOTH |
| 4 | 2 YY | Y3 Y5 | same | same | BOTH |
| 5 | 1 XX | X3 X3 (50, 2 clocks) | same | same | BOTH |
| 6 | 1 X Y Y | X3 Y3 Y3 | same | same | BOTH |
| **7** | 2 X X Y Y | **X3 X5 Y5 Y5** | Y3 Y5 | **Y5 Y5** | **ONE HELD** |
| **8** | 2 Y Y X X | **Y3 Y5 X5 X5** | X3 X5 | **X5 X5** | **ONE HELD** |
| 9 | 2 XYYX | X3 Y3 Y5 X5 | same | same | BOTH |
| 10 | 2 YXXY | Y3 X3 X5 Y5 | same | same | BOTH |
| 11 | 2 XYXY | X3 Y3 X5 Y5 | same | same | BOTH |
| **12** | 3 XXXYYY | **X3 X5 X7 Y7 Y7 Y7** | Y3 Y5 Y7 | **Y7 Y7 Y7** | **ONE HELD** |
| **13** | 3 YYYXXX | **Y3 Y5 Y7 X7 X7 X7** | X3 X5 X7 | **X7 X7 X7** | **ONE HELD** |
Cases 6..13: 0 INDEPENDENT, 4 ONE HELD, 4 BOTH, 0 NEITHER (L367): equals my counts. Verdict ONE HELD RESULT PER CHANNEL.
Delayed (WAITX 400 before the reads, L310-L363): case 14 N=1: X3 X3; case 15 N=2: X5 X5 X5; 16 N=3: X7 x4; 17 N=4: X9 x5; 18 N=6: X13 x7; 19 N=8: X17 x9; 20 N=2 YYY: Y5 x3; 21 N=4 Y x5: Y9 (=8) x5; 22 N=2 XYXY: X5 Y5 X5 Y5. Each channel returns only the last result, repeatedly (2 clocks, QMT set after the first): h = 1 only (mask $1, L371); h = 2 would give X3 X5 X5 for case 15, which was not read. Empty GETQY (case 6 read 3): Y3 = 2 again, 2 clocks (L270 col `50 2 2`), QMT 1 (L263) -> STALE.
Fill sweep (L373-L384): N = 1..7 equal X3.. in order; N = 8: first value `$FFFF_FFFB` (X5), then X7..X17, X17 again: the first result missing; N = 9 starts X7, N = 10 X9, N = 11 X11 (`$FFF5`), N = 12 X13: the first N-7 results are lost, 7 returned, then the last repeats. Gate N = 1..7 clean held -> CLEAN THROUGH N = 7. (This is what the one-held model predicts for a fill that takes 8 clocks per QMUL against arrivals 8 clocks apart: the read of result 1 starts after result 2 has arrived once N >= 8. I did not derive the arrival timing; the match is by the printed values.)
Hub ops (35 cases; position, op, clean, mean period): WAIT (4 QMULs then op then 4 reads): NOP clean period 4; RDLONG 14 clean; WRLONG 8 clean; RDBYTE 14 clean; WRBYTE 8 clean; COGID 6 clean; SETQ+RDLONG x4 17 clean; WAITX #8 12 clean; WAITX #40 44 **lost** (all four reads X9, L411) -> six UNDISTURBED, time control LOST. DRAIN (6 results): NOP period 8 clean; RDLONG 16 lost (X3 X7 X11 X13 X13 X13 pattern, L417), WRLONG 15 lost, RDBYTE 16 lost, WRBYTE 15 lost, COGID 14 lost; every WAITX rung (periods 10..30 nominal, L431-L460) lost. Rung periods read: #2 10, #4 12, #6 14, #8 16, #10 18, #12 20, #14 22, #16 24, #18 26, #22 30. RDLONG (16) vs rung #8 (16, lost) and RDBYTE (16) likewise: AS THE WAITX; COGID (14) vs rung #6 (14, lost): AS; WRLONG and WRBYTE period 15: no rung has period 15: NOT SEPARABLE FROM TIME. FILL (4 results): NOP 16 clean; RDLONG 24 lost; WRLONG 16 clean; RDBYTE 24 lost; WRBYTE 16 clean; rungs #6 (16, clean), #8 (24, lost), #14 (24, lost), #16 (32, lost), #22 (32, lost): RDLONG vs the period-24 rungs, WRLONG and WRBYTE vs the period-16 rung (clean), RDBYTE vs 24: all four AS THE WAITX. Controls L491 all -1. Totals: 7 AS, 2 NOT SEPARABLE, 0 DIFFERS.
QDIV (L517-L599). Long-division control passed (L517 -1). Controls L590: status 1, EF-116's two cases and EF-089 reproduced (case 4 `{3,7}/2` Q `$FFFF_FFFE` R `$B`; case 5 `{5,11}/4` Q `$FFFF_FFFE` R `$13`; case 6 `{$1234_5678,7}/0` Q `$EDCB_A987` = NOT hi, R 7). Per case (hi, lo, S -> Q, R; true low long):
- 7 `{2,7}/2` -> `$FFFF_FFFF`, 9 (true `$1_0000_0003`): q = $FFFF_FFFF -> SATURATE-fit
- 8 `{2,0}/2` -> `$FFFF_FFFF`, 2 (true `$1_0000_0000`) -> SATURATE-fit
- 9 `{4,0}/2` -> `$FFFF_FFFD`, 6 (true `$2_0000_0000`) -> OTHER
- 10 `{1,0}/1` -> `$FFFF_FFFF`, 1 (true `$1_0000_0000`) -> SATURATE-fit
- 11 `{7,5}/1` -> `$FFFF_FFF9`, `$C` (true `$7_0000_0005`) -> OTHER
- 12 `{$8000_0000,0}/$8000_0000` -> `$FFFF_FFFF`, `$8000_0000` (true `$1_0000_0000`) -> SATURATE-fit
- 13 `{-1,-1}/1` -> **0**, `$FFFF_FFFF` (true `$FFFF_FFFF_FFFF_FFFF`, r 0) -> OTHER (the pre-registered "WRAP OR SATURATE" outcome did not occur)
- 14 `{-1,-1}/-1` -> 0, `$FFFF_FFFF` (true `$1_0000_0001`) -> OTHER
- 15 `{100,0}/3` -> `$FFFF_FF9E`, `$126` (true `$21_5555_5555` r 1) -> OTHER
- 16 `{$1234_5678,$9ABC_DEF0}/$1000` -> `$EDCB_B864`, `$DF36_9EF0` (true `$1_2345_6789_ABCD` r `$EF0`) -> OTHER
- 17 `{3,7}/3` -> `$FFFF_FFFF`, `$A` (true `$1_0000_0002`) -> SATURATE-fit
- 18 `{6,1}/5` -> `$FFFF_FFFE`, `$B` (= 1 + 2x5) -> EF-116 PATTERN
- 19 `{9,9}/8` -> `$FFFF_FFFE`, `$19` (= 9 + 2x8) -> EF-116 PATTERN
Counts: WRAP 0, SATURATE-fit 5 (7, 8, 10, 12, 17), PATTERN 2 (18, 19), OTHER 6 (9, 11, 13, 14, 15, 16), WRAP-OR-SATURATE 0: equals L591-L592. No rule fits all 13 -> NO ONE RULE. In-range cases 2 (`{1,7}/2` = `$8000_0003` r 1) and 3 (`{$FFFF_FFFE,$FFFF_FFFF}/$FFFF_FFFF` = `$FFFF_FFFF` r `$FFFF_FFFE`, both checked by hand: (2^32-1)^2 = `$FFFF_FFFE_0000_0001`, plus `$FFFF_FFFE`... = numerator): EXACT. Case 23 QFRAC `{0,1000}/3` = `$14D` r 1 (the same as case 0): EXACT. QFRAC over range: case 20 (`{3,7}/2`) = `$FFFF_FFFE`, `$B` = case 4; case 21 = `$FFFF_FFFE`, `$13` = case 5; case 22 (`{1,0}/1`) = `$FFFF_FFFF`, 1 = case 10: SAME x3.
Invariant seen in all 24 cases including S = 0 and the over-range ones: Q*S + R = lo (mod 2^32) (the 1 in every "q*S+r = lo" column).
Empty reads (L600-L612): marker X `$FFFF_FFF5` (-11), Y 10 in cog 1. Restarted cog 1: first GETQX `$FFFF_FFF5` in 2 clocks, QMT after 1; GETQY 10 in 2 clocks, QMT 1; QMT at start 0 -> KEPT. After QDIV (333 r 1 read): GETQX again `$14D`, 2 clocks, QMT 1 -> STALE. After QMUL k=3 then `QSQRT 144`, GETQX read 12: GETQY returned **0** (not the QMUL's Y = 2), 2 clocks, QMT **0** -> NOT EMPTY, value 0. After QSQRT: second GETQX `$C` (12), 2 clocks, QMT 1 -> STALE.
QVECTOR (L613-L635): (1000,0) -> length 1000, angle 0; (0,1000) -> 1000, `$4000_0000`; (-1000,0) -> `$8000_0000`; (0,-1000) -> `$C000_0000`; (1000,1000) -> length `$586` (1414), `$2000_0000`; (-1000,-1000) -> `$586`, `$A000_0000`. Controls: QROTATE (1000,0) by `$4000_0000` -> (0, 1000); by `$2000_0000` -> (`$2C3`, `$2C3`) = (707, 707): both within 16 of expected (gR -1), Y positive (counter-clockwise). All six angles equal the QROTATE unit exactly (d = 0): nS 6; nC 2 (the angles whose negation coincides: 0 and $8000_0000); nH 1: only the unit reading holds for all six. Round trip: QVECTOR (300,400) = length `$1F4` (500), angle `$25C8_0A3B` (633_866_811 / 2^32 = 0.14758, atan2(400,300)/360 = 0.14758); QROTATE back = (`$12C`, `$190`) = (300, 400) exactly.

### Arm W: section 3.

### Arm S
Pair even cog 2, odd cog 3, formed (L700, L739). Counter control (L701-L717): 16 rounds, starter alternating even/odd (the second value in each line 0,1,0,1...), every round leg 1 = 6, leg 2 = 6, 2o = 0, flags 0; lowest and highest 2o 0 and 0, 0 rounds with a timeout or pending request (L717): one value, |2o| = 0 <= 1: premise held (to +-1 clock; offset and unequal legs not separable). Race arrays (L718-L729): modes 0 (enable) and 1 (disable), 3 repeats each, d = -20..+20. Enable: 22 non-arrivals for d = -20..1 then 19 arrivals for d = 2..20 in all three repeats; disable: arrivals for d = -20..1 (22), none for d = 2..20 (19), all three repeats. e = d - (k - 20) = 0 in every round (lowest 0 highest 0 spread 0, L733, L737; gate was <= 2). Handshakes ok, 0 LUT longs changed outside the written addresses (L730). Extremes: k = 0 earlier side and k = 40 later side in every repeat (L732, L736). Summaries: enable lowest later-side d 2, highest earlier-side d 1 -> d0 = 2; disable lowest later-side d 2, highest earlier-side 1 -> d1 = 2 (L731, L735). Blocks (L740-L772): disabled receiver 128: arrived 0, unchanged $180 = 384 -> NONE (control); (0,128): 128 arrived, 384 unchanged; ($100,64): 64/448; new: (0,1) 1/511; (0,2) 2/510; (5,3) 3/509; (0,255) 255/257; (0,256) 256/256; (0,512) 512/0; ($100,256) 256/256; ($1F0,16) 16/496; ($1FF,1) 1/511; other values 0 in all (the third value of each second line) -> ALL ARRIVED x9. Controls L773 -1 -1.

### Arm A
Timing (L775-L802), cost per phase (8 phases): WRLONG offset 0 `9 8 7 6 5 4 3 10`, offsets 1, 2, 3 `10 9 8 7 6 5 4 11`; RDLONG offset 0 `15 14 .. 9 16`, offsets 1..3 `16 15 .. 10 17`; WRWORD offset 2 `9 .. 10`, 3 `10 .. 11`; RDWORD 2 `15 .. 16`, 3 `16 .. 17`: every phase +1: crossing lowest/highest 4/11 vs aligned 3/10 (and 10/17 vs 9/16). Race (L803-L874): cases (source L3972-3979): 0 aligned long, 1 long@1, 2 long@2, 3 long@3, 4 word@3, 5 word@1 (in-long), 6 long@1 byte-by-byte, 7 word@3 byte-by-byte. For cases 0-5 each repeat read 40,000 = A + B + 0 torn (cases 1-3: `$8238 + $1A08` = 33,336 + 6,664 = 40,000; case 4: `$8239 + $1A07` = 33,337 + 6,663 = 40,000; cases 0 and 5: `$7EF4 + $1D4C` = 32,500 + 7,500), changes 4,164..5,000 (>= 1,250), `finished` 1, and the reader window inside the writer window in every repeat (e.g. case 1 r0 reader `$114E_AEFF..$116E_78FD` in writer `$114E_AD6F..$118B_B67A`; the same nesting in all twelve repeats, checked line by line). Cases 6 and 7 (the detector controls): torn 13,078 (A 11,923 + B 14,999 + torn 13,078 = 40,000) first torn `$A1A2_A3B8` (three bytes of A, one of B) and torn 12,858 `$0000_B5A2` -> TORN: the detector can see a torn value. Readers cog 1, writer cog 2.

---

## 3. RIG FAIL diagnosis: arm W (6 cells, one cause)

**What printed.** All six `WAITXMT {WC,WZ,WCZ}, no SETQ, flag set before / during` verdicts read `RIG FAIL, a POLLXMT premise missed` (L664, 672, 680, 686, 692, 698). The message comes from the first gate, source L1844-1845: `not (p0x and p1x and p3x)`.
**Which premise.** L655: `0 -1 -1`: P0 missed, P1 held, P3 held. P0 is `w_run(0,0,0,1) and rec[R_V] == 1` (source L1802): state 0 (`setq w_fq`, `xinit w_cs,#0`, `waitx #200`, source L3377-3380) then `pollxmt wc`, required C = 1. L637-638: preset 0,0, poll only: repeated -1, **C = 0** (both runs). P1 (state 1, XINIT 256 then XCONT, C = 0 required): L640 C = 0, held. P3 (NCO stopped, perpetual XINIT, perpetual XCONT buffered, C = 0 required): L642 C = 0, held.
**The pre-flagged cause did not occur.** The run-sheet worry (XCONT behind a perpetual XINIT at NCO 0 stalls the cog, SD:1407 vs SD:1311) did not happen: P3 held, and the timeout-first control (ctlT) passed for all three forms (L645-646, 649-650, 653-654: `C Z` = `1 0`, `0 1`, `1 1` from preset 0,0, interval `$181` = 385 clocks, inside 300..600; the named flag(s) written 1 by the timeout, the unnamed flag kept 0). The cog reached `waitxmt` and timed out at about 385 clocks as designed.
**What the rig assumed.** That after a lone completed XINIT (4 rollovers, no further command), 200 clocks later the XMT flag is set (SD:2175, "set whenever the streamer is ready for a new command"; VO-J-069 "streamer idle after a command (XMT set)"). **What the raw values show:** it is clear. Everything else that depends on that state fails the same way: (a) the event-first control, state 2 (same set-up as state 0, plus `SETQ CT+100000`), ran to its timeout: `C Z` = 1,1 from preset 1,1 after `$1_868D` = 99,981 clocks (L643-644, 647-648, 651-652): the event never occurred; ctlE = 0 (L656 `0 -1`); (b) the six no-SETQ state-0 steps never finished: STEP HUNG at 50 ms, mode 0 (L657, 660, 665, 668, 673, 676), nHung = 6 (L880): `waitxmt` with no SETQ waits forever when the flag is clear. The state-1 steps ran (240 clocks, above the 200 floor, L682, 684, 688, 690, 694, 696), because there the flag is set when the buffered XCONT starts.
**Where the defect is: the premise (the SD:2175 reading), not the code.** The worker does what the design says; the premise "XMT is set after a lone XINIT completes" is false in the tested shape (one config: NCO multiplier $8000_0000 via SETQ, XINIT `$4000_0004`, mode %0100 with D[23] = 0, S = 0, 200 clocks idle, POLLXMT). Hypothesis consistent with all of it (not tested): XMT is set when a **buffered** command moves into execution (the XCONT after the XINIT, the buffer emptying), and a lone XINIT never goes through the buffer, so after its XINIT clears the flag nothing sets it. State 1's wait ended about 240 clocks after the wait began, i.e. about when the XCONT started (XINIT of 256 rollovers, about 16-20 clocks of set-up before the wait): consistent. Unexplained beyond that: why a completed command with an empty buffer does not set it.
**Minimal fix (propose only, do not edit):** give states 0 and 2 an XCONT behind the XINIT so the flag is set by the buffer emptying, wait past its end:
- source L3378 (`xinit w_cs, #0` in `w_s0`): add a following line `xcont w_cs, #0` before `waitx #200` (L3379);
- source L3386 (`xinit w_cs, #0` in `w_s2`): add `xcont w_cs, #0` before `waitx #200` (L3387).
Then P0 (poll in the new state 0) must read C = 1 for the re-run to mean anything; if it does not, the XMT-set state is not reachable by this route and the arm's "flag set before" cell cannot be built this way. The text that says "idle after a command" (header L131-149, design section 5, VO-J-069 row) must then say "after a buffered command has started", since the tested state changes. Also: the gate prints the same "a POLLXMT premise missed" for the state-1 cells although P1 held (generic message, not a defect, but it hides which premise).
**Which verdicts are gated.** All six W verdicts, by the premise and by ctlE (the event-first control shares state 0's set-up). No W verdict stands. For the record, not as a result: the state-1 raw readings were CLEARED for all three forms from both presets (WC: C 0 from 1,1 and 0,0, Z kept; WZ: Z 0 from both, C kept; WCZ: both 0; L681-L698, cls 1, ok -1), with the state's own premises held but without its event-first positive control: a hint for the re-run's prediction only.
**Independent verdicts that still stand:** every arm X, L, C, S, A verdict (none reads W, none depends on W; canaries intact: no canary RIG FAIL line; arm C, S and A have their own controls, all held).

Finding candidate from this (unaccepted, unexplained): `waitxmt.yaml` ends its description "The streamer-empty event flag is set whenever the streamer is ready for a new command"; POLLXMT read 0 after an idle lone command in the one config above (L638). Record for planning; do not edit the page until a re-run states it.

---

## 4. Draft EF records

Common applicability for all drafts: Rev C P2 (one board, N = 1), 200 MHz (`_clkfreq 200_000_000` from the 20 MHz crystal), `pnut-ts` v1.55.10 `-d`, `tests/test-evidence-trust-po-bitexact-lut-cordic.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`. Source: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2`. Log `debug_261112-134447` (2026-11-12). Every KB path below was checked with `ls`.

### EF-NNN · XORO32 performs two xoroshiro32++ [13,5,10,9] steps on 16-bit words (state {s1,s0} = D[31:16],D[15:0]; result {second step, first step}); the "+ [14,2,7]" form reproduces none of 128 values — `CONFIRMED`
*KB:* `language/pasm2/xoro32.yaml`; `language/spin2/operators/op_rand.yaml`; `language/spin2/concepts/random_generation.yaml`; VO-J-062; F-651.
*Kind:* characterization; conformance (a documented algorithm name).
*Relation to the documents:* documents-conflict: the instruction CSV (`P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:413`), the PASM2 manual (`pasm2-manual-text.txt:681`, `:4875`) and the datasheet (`p2-datasheet-text.txt:1557`) name "xoroshiro32+"; the Silicon Doc says only "XORO32 improved" (`silicon-doc-text.txt:69`). The measured values contradict the "+" [14,2,7] form (0 of 128) and fit the "++" form; none of the documents gives constants.
*Applicability:* Rev C P2, 200 MHz (`_clkfreq 200_000_000` from 20 MHz crystal), pnut-ts v1.55.10 -d, `.bin` 58,800 B, SHA-256 `5587df96...da64414` (full hash above).
*Coverage:* PASM `XORO32 x` then `MOV r,x`, 8 seeds x 8 steps = 64 executions, result and new state each (128 values): seeds `$0000_0001`, `$DEAD_BEEF`, `$0001_0000` (EF-101's), `$8000_0000`, `$1234_5678`, `$0000_FFFF`, `$FFFF_FFFF`, `$5555_AAAA`. **not tested:** seed 0 here (EF-101 covers it), any other seed, XORO32 as the target of a non-`MOV` next instruction, the non-DEBUG build.
*Controls:* the program's model reproduces EF-101's 48 logged values (48/48) before any run; the hardware reproduces the same 48 (48/48); eight candidate models (constants ++ or +, result halves straight or swapped, state halves straight or swapped) compared on all 128 values.
*Support:* single-run (each seed run twice in fresh cogs, identical; the three EF-101 seeds additionally equal EF-101's separate earlier run).
*Verdicts:* execution completed · observation: variant 0 matched 128 of 128 (80 of 80 on the five out-of-sample seeds); variants with "+" [14,2,7] 0 of 128; result-halves-swapped 64 of 128 (the states only) · conformance: violates the CSV/PM/DS name "xoroshiro32+"; consistent with SD "XORO32 improved".
*Status:* accepted
*How proven:* the program's arm X `x_xoro`; step: r = rotl16(s0+s1, 9) + s0, s1 ^= s0, s0' = rotl16(s0,13) ^ s1 ^ (s1 << 5), s1' = rotl16(s1,10); XORO32 = two steps, result = (second r << 16) | first r, state = (s1 << 16) | s0.
*Result:* seed `$0000_0001` (`$6269_0201 $8490_8405 $12A2_AE16 $DFDA_9401 ...`), seed `$8000_0000` (`$8104_0100 $0208_D200 $DD25_E3A8 $23A0_F061 ...`), seed `$0000_FFFF` (`$BFDF_FFFE $7C00_1C03 ...`); "X model variant ... 0 128 128", "... 1 0 128", "... 2 64 128", "... 4 8 128", "X variant 0, out-of-sample seeds 3..7: matched, of 80  80 80", "X EF-101 control ... 48 $0000_0030".

### EF-NNN · Spin2 `??` on a long local returns XORO32's 32-bit result and leaves its new state; on a DAT byte and a DAT word it uses the zero-extended variable and the variable keeps the new state's low byte / low word — `CONFIRMED`
*KB:* `language/spin2/operators/op_rand.yaml`; `language/spin2/concepts/random_generation.yaml`; `language/pasm2/xoro32.yaml`; VO-J-062.
*Kind:* characterization.
*Relation to the documents:* silent: `op_rand.yaml:14` says "Not documented: the width of the ?? result"; the Spin2 v55 source for `??` says only "iterate long var per XORO32" (search: `op_rand.yaml:132`).
*Applicability:* as above (common).
*Coverage:* `??l` on a long local against the PASM pairs of EF draft 1: 128 of 128 (result and state); `??xbv` on a DAT byte with $01, $EF, $80; `??xwv` on a DAT word with $0001, $BEEF, $8000, neighbours fenced. **not tested:** `??` on an object VAR, on a signed or other-sized local, in a different cog than cog 0, `??` with the result discarded.
*Controls:* neighbour bytes/words read back unchanged ($C1..$C7, $C8C9, $CACB, $CCCD); the PASM XORO32 of the same zero-extended value is the oracle.
*Support:* single-run (n = 3 per width).
*Verdicts:* execution completed · observation: 128/128; byte `$6269_0201`, `$2884_DEF0`, `$34B1_0081` with the byte left `$05`, `$93`, `$C0`; word `$6269_0201`, `$2F79_9E6C`, `$9124_8100` with the word left `$8405`, `$3D93`, `$C000` · conformance: not applicable (nothing stated).
*Status:* accepted
*How proven:* arm X `x_qq`; log lines 48-63.
*Result:* "X ?? on a long local ... matched, of 128 128"; "X ?? on a DAT byte: start, ?? result, PASM XORO32 result ..., byte after `$0000_0001 $6269_0201 $6269_0201 $0000_0005`"; word "`$0000_0001 $6269_0201 $6269_0201 $0000_8405`".

### EF-NNN · SEUSSF and SEUSSR are affine permutations of the 32 bits, inverse to each other, each returning `$1234_5678` to itself on the 32nd iteration — `CONFIRMED`
*KB:* `language/pasm2/seussf.yaml`; `language/pasm2/seussr.yaml`; VO-J-062.
*Kind:* characterization; conformance (CSV:409-410 "returns to original value on 32nd iteration").
*Relation to the documents:* agrees for the period (CSV:409-410, the two YAML pages' description); silent for the bit permutation (both pages: "Not documented: the bit permutation, and which bits are inverted on which iteration"). "Inverse" follows the CSV's "Forward pattern" / "Reverse pattern".
*Applicability:* as above.
*Coverage:* 0, each single bit (32), `$FFFF_FFFF` and 16 further inputs per instruction; 50 inputs for the inverse test both ways; the period from `$1234_5678` over 64 applications, per instruction. SEUSSF(x) = P(x) XOR `$354D_AE51` where P moves input bit i to bit p(i): p = 11 5 18 24 27 19 20 30 28 26 21 25 3 8 7 23 13 12 16 2 15 1 9 31 0 29 17 10 14 4 6 22 (i = 0..31). SEUSSR(x) = P'(x) XOR `$EB55_032D` with p' = 24 21 19 12 29 1 30 14 13 22 27 0 17 16 28 20 18 26 2 5 6 10 31 15 3 11 9 4 8 25 7 23. **not tested:** the full 2^32 input space (the affine form rests on 33 measurements and 16 independent predictions per instruction), the iteration count at which other values first repeat, the iterates between.
*Controls:* the derived map must be 32 distinct single-bit targets and predict all 16 further inputs plus all-ones: 17/17 each; the inverse and period are separate runs.
*Support:* single-run (each step run twice, identical).
*Verdicts:* execution completed · observation: 17/17 and 17/17; SEUSSR(SEUSSF(x)) = x and SEUSSF(SEUSSR(x)) = x for 50 of 50; first return of `$1234_5678`: iteration 32 for both · conformance: satisfies (period).
*Status:* accepted
*How proven:* arm X `x_seuss`; log lines 64-112.
*Result:* SEUSSF(0) `$354D_AE51`, SEUSSR(0) `$EB55_032D`; "X checks equal to the prediction (of 17) ... 17 1" twice; "... 50 50"; "... 32 32".

### EF-NNN · RGBSQZ writes D = {15'b0, D[31:27], D[23:18], D[15:11]} and the result's bit 31 is 0 — `CONFIRMED`
*KB:* `language/pasm2/rgbsqz.yaml`; VO-J-062.
*Kind:* conformance; characterization (bit 31).
*Relation to the documents:* agrees for D[30:0] (CSV:411 and `rgbsqz.yaml:14`); silent for D[31] (`rgbsqz.yaml:15-16` "Not documented: the value written to D[31], because the listed fields total 31 bits").
*Applicability:* as above.
*Coverage:* 32 single-bit inputs and 8 patterns (`$FFFF_FFFF`, `$8000_0000`, `$7FFF_FFFF`, 0, `$A5C3_96FF`, `$5A3C_6900`, `$FFFF_FF00`, `$8000_00FF`). **not tested:** any other input (the 40 cover each input bit alone).
*Controls:* the expected value computed in the program from CSV:411 and compared on all 40; hand-recomputed here for the single bits and 8 patterns.
*Support:* single-run (twice, identical).
*Verdicts:* execution completed · observation: D[30:0] equal 40/40; result bit 31 = 0 for every input, including the four with input D[31] set · conformance: satisfies.
*Status:* accepted
*How proven:* arm X `x_rgb`; log lines 113-119.
*Result:* "X RGBSQZ D[30:0] equal to CSV:411 (of 40) ... 40 0 -1" (40 equal, 0 single-bit inputs set D[31]); e.g. `$A5C3_96FF` -> `$0000_A612`, `$8000_0000` -> `$0000_8000`.

### EF-NNN · ALTI does not use the template's Dest[18] (I) outside %RRR = %101 in the four configurations tested — `CONFIRMED`
*KB:* `language/pasm2/alti.yaml`; VO-J-062.
*Kind:* characterization.
*Relation to the documents:* silent: `alti.yaml:43` "Dest[18] ... under %RRR = %101 it is substituted ... Not documented: what Dest[18] does under any other %RRR value."
*Applicability:* as above.
*Coverage:* (a) %RRR = 000, %SSS = 100, template I = 1, next instruction a register-S `MOV`; (b) %SSS = 100, I = 0, next instruction an immediate-S `MOV`; (c) %RRR = 100, %SSS = 100, I = 1, register-S `MOV`; (d) %DDD = 100 alone, I = 1, register-S `MOV`. In all four the next instruction kept its own I. **not tested:** I = 0 for (c) and (d), %RRR values 001..011, 110, 111, other %SSS/%DDD values, the Src mask-size fields.
*Controls:* %RRR = %101 (execute the template) with I set executes `MOV xa_r,#5` (r = 5); with I cleared it executes `MOV xa_r,5` (r = the register's value `$F601_64A9`): both held.
*Support:* single-run (twice, identical).
*Verdicts:* execution completed · observation: 4/4 NOT SUBSTITUTED · conformance: not applicable.
*Status:* accepted
*How proven:* arm X `x_alti`, worker `xw_alti`; log lines 120-143.
*Result:* case 0 r `$1234_5678` (register value, not the address `$BD`); case 1 r `$BD`; case 2 r2 `$1234_5678`; case 3 d `$0000_0ABC`; controls r `$0000_0005`, `$F601_64A9`.

### EF-NNN · A second AUGS (or AUGD) before the first is used replaces it; an AUGD then an AUGS are independent — `CONFIRMED`
*KB:* `language/pasm2/augs.yaml`; `language/pasm2/augd.yaml`; VO-J-062.
*Kind:* characterization.
*Relation to the documents:* silent: `augs.yaml:46`, `augd.yaml:36` "Not documented: what happens when a second AUGS (AUGD) executes before the first ...". Extends EF-033 (augment survives intervening instructions) and EF-123.
*Applicability:* as above.
*Coverage:* `AUGS A, AUGS B, MOV r1,#5, MOV r2,#7`; `AUGD A, AUGD B, WRLUT #5,#$10, WRLUT #7,#$11`; `AUGD A, AUGS B, MOV r1,#5, WRLUT #7,#$13`, A = `$A5A5_A000`, B = `$5A5A_4000`. **not tested:** a second augment after an intervening instruction, AUGS then AUGD, three augments, an augment before a non-immediate target.
*Controls:* none gives 5; one AUGS gives `$A5A5_A005`; one AUGD gives `$A5A5_A005` (EF-033's behaviour): held.
*Support:* single-run (twice, identical).
*Verdicts:* execution completed · observation: AUGS pair r1 `$5A5A_4005`, r2 7; AUGD pair LUT[$10] `$5A5A_4005`, LUT[$11] 7; AUGD+AUGS r1 `$5A5A_4005`, LUT[$13] `$A5A5_A007` · conformance: not applicable.
*Status:* accepted
*How proven:* arm X `x_aug`, worker `xw_aug`; log lines 144-153.
*Result:* L146 `$5A5A_4005 $0000_0007`; L148 `... $5A5A_4005 $0000_0007`; L149 `$5A5A_4005 ... $A5A5_A007`.

### EF-NNN · RDLUT/WRLUT with PTRA, PTRB, an augmented index or a PTRx value outside 0..511 count lookup-RAM longs (scale 1) and use the low 9 bits of the address — `CONFIRMED`
*KB:* `language/pasm2/rdlut.yaml`; `language/pasm2/wrlut.yaml`; `architecture/lookup_ram.yaml`; VO-J-065; extends EF-118.
*Kind:* characterization; conformance (SD:3184-3205 table with scale 1).
*Relation to the documents:* agrees with the SD PTRx expression table (`silicon-doc-text.txt:3184-3205`) read with scale 1; the scale for RDLUT/WRLUT is not stated (`:3173` lists byte, word, long only); `rdlut.yaml:36-40` "Not documented: the PTRB, pre-increment and -- forms ...".
*Applicability:* as above.
*Coverage:* LUT[i] = `$C0DE_0000` + i, i = 0..511, PTRA 8 and PTRB 20 unless stated. RDLUT: PTRA[2], PTRA++, PTRA--, ++PTRA, --PTRA, PTRA[-3], PTRA++[3], ++PTRA[3], --PTRA[3], PTRA--[3], PTRA[31], PTRA[-32] (at 40), PTRA++[16]; PTRB, [2], ++, --, ++PTRB, --PTRB, [-3], ++[5], --[4]; PTRA[##40], ++PTRA[##100], PTRA++[##300]; PTRA = $205, PTRA++ at $1FF, PTRA[5] at $1FE, PTRA[-5] at 2. WRLUT: PTRA++, [2], --, ++PTRA, --PTRA, [-3]; PTRB, ++, [2], --PTRB, ++PTRB[3]; PTRA[##40]. All 38 cases of these families, and the 5 control cases, read the predicted index and the predicted PTR change (index = PTR + n, update = n LUT longs; PTRx after = before +- n unwrapped, e.g. PTRA++ at $1FF read 511 and left PTRA +1; index taken modulo 512: PTRA[5] at $1FE read 3). **not tested:** index and PTR combinations beyond those listed, forms inside REP or SKIP; the scale-4 and "augment ignored" alternatives were read in no case.
*Controls:* fill and dump read back 512 of 512; RDLUT #5 and WRLUT #7; EF-118's three forms reproduced (PTRA[2] 10, PTRA++ 8/+1, WRLUT PTRA++ 8/+1); each case run twice and repeated; a write is found by whole-LUT comparison (exactly one changed long holding the case's mark).
*Support:* single-run (each case twice, identical).
*Verdicts:* execution completed · observation: 38 of 38 AS PREDICTED in the families PTRA (14), PTRB (14), augmented index (4), PTRx bits (4), WRLUT with an index (2), none as the named alternative, none OTHER · conformance: satisfies (scale 1 assumed).
*Status:* accepted
*How proven:* arm L; log lines 157-224.
*Result:* e.g. "L 11 RDLUT PTRA[31] ... index 39 dPTRA 0"; "L 25 RDLUT PTRA++[##300] ... index 8 dPTRA 300"; "L 31 RDLUT PTRA++, PTRA $1FF ... index 511 dPTRA 1"; "L 33 RDLUT PTRA[-5], PTRA 2 ... index 509".

### EF-NNN · RDLUT/WRLUT with a register S use S[8:0] as the address and ignore the bits above; an augmented immediate (`##`) address uses its low 9 bits — `CONFIRMED`
*KB:* `language/pasm2/rdlut.yaml`; `language/pasm2/wrlut.yaml`; `architecture/lookup_ram.yaml`; VO-J-065.
*Kind:* characterization.
*Relation to the documents:* silent: `rdlut.yaml:34` "Not documented: which bits of the register form ...", `rdlut.yaml:44-45` ("RDLUT D,##256 assembles. Not documented: what RDLUT does with an augmented S"); SD:486 gives addresses $000..$1FF.
*Applicability:* as above.
*Coverage:* RDLUT register S = `$205`, `$FFFF_FE05` (both read 5), `$8000_01F3` (499), `$100` (256); WRLUT register `$205`, `$FFFF_FE05` (5), `$1F3` (499); RDLUT `##$105` and `##$2105` (both read 261 = `$105`, not PTRA[5] = 305), WRLUT `##$105` (261), with PTRA 300. **not tested:** other bit patterns above bit 8, augmented values with bit 8 or the PTR-expression pattern set in the upper field.
*Controls:* as the preceding record (512/512, plain forms, EF-118).
*Support:* single-run (twice, identical).
*Verdicts:* execution completed · observation: 7 of 7 register-S cases and 3 of 3 augmented-immediate cases AS PREDICTED · conformance: not applicable.
*Status:* accepted
*How proven:* arm L; log lines 183-186, 191-192, 206-209.
*Result:* "L 28 RDLUT register `$8000_01F3` (pred `$1F3`): index 499"; "L 35 RDLUT `##$2105`, PTRA 300 ...: index 261".

### EF-NNN · A partner's WRLUT arrives in an enabled lookup RAM exactly when it starts 2 or more clocks after SETLUTS #1 starts, and exactly when it starts fewer than 2 clocks after SETLUTS #0 starts (+-1 clock) — `CONFIRMED`
*KB:* `language/pasm2/setluts.yaml`; `architecture/lookup_ram.yaml`; VO-J-065; extends EF-096.
*Kind:* boundary-map.
*Relation to the documents:* silent: `setluts.yaml:29` "Not documented: the timing of a write against a concurrent enable"; `lookup_ram.yaml:85`, `:91` the same.
*Applicability:* as above; even/odd pair cogs 2 and 3 (`COGEXEC_NEW_PAIR`), even = sender, odd = receiver.
*Coverage:* offsets d = sender GETCT stamp minus receiver GETCT stamp (each stamp taken directly before its instruction) swept -20..+20 in 1-clock steps (k = 0..40), 3 repeats each mode; enable boundary `d0` = 2, disable boundary `d1` = 2 in every repeat; highest earlier-side d 1, lowest later-side d 2, adjacent. **not tested:** odd to even, other starting phases of the two cogs relative to the hub window, offsets beyond +-20, hub-exec senders.
*Controls:* cross-cog counter control (COGATN round trip, 16 rounds, starters alternating): leg 1 = leg 2 = 6 clocks, 2o = 0 in all rounds, no timeout or pending request, so d0/d1 carry +-1 clock (a counter offset and unequal legs are not separable); wake difference e = d - (k - 20) = 0 in all rounds; k = 0 and k = 40 on opposite sides in every repeat; handshakes ok; 0 LUT longs changed outside the written addresses.
*Support:* repeated (3) inside the run.
*Verdicts:* execution completed · observation: arrives for d >= 2 after SETLUTS #1; arrives for d < 2 after SETLUTS #0 · conformance: not applicable.
*Status:* accepted
*How proven:* arm S, `tests/...spin2`; log lines 699-738.
*Result:* L734 `d0 ... = 2`; L738 `d1 ... = 2`; L717 `0 0 0`; L733, L737 `0 0 0`.

### EF-NNN · SETQ2 + RDLONG block loads of 1, 2, 3, 255, 256 and 512 longs, at starts 0, 5, $100, $1F0 and $1FF, arrive whole in an enabled partner's lookup RAM and change nothing else — `CONFIRMED`
*KB:* `architecture/lookup_ram.yaml`; `language/pasm2/setluts.yaml`; VO-J-065; extends EF-096.
*Kind:* characterization.
*Relation to the documents:* silent: `lookup_ram.yaml:85` "Not documented: other block sizes".
*Applicability:* as above.
*Coverage:* (start, longs) = (0,1), (0,2), (5,3), (0,255), (0,256), (0,512), ($100,256), ($1F0,16), ($1FF,1), plus controls (0,128), ($100,64). **not tested:** blocks that run past LUT address 511, receiver enabled mid-block, SETQ2 with RDLONG from other hub alignments.
*Controls:* receiver disabled, 128 longs: 0 arrived (NONE); EF-096's (0,128) and ($100,64) arrived whole.
*Support:* single-run.
*Verdicts:* execution completed · observation: ALL ARRIVED in 9 of 9 new blocks (arrived = block size, unchanged = 512 - size, other values 0) · conformance: not applicable.
*Status:* accepted
*How proven:* arm S blocks; log lines 740-773.
*Result:* "arrived ... `$0000_0200 $0000_0000 $0000_0000 $0000_0001`" for (0,512); "`$0000_0001 $0000_01FF` ..." for ($1FF,1).

### EF-NNN · CORDIC results are held one per channel: each of the X and Y channels keeps only the latest result that arrived, an unread result is overwritten by the next arrival (QMUL, cog execution) — `CONFIRMED`
*KB:* `architecture/cordic.yaml` (`result_retrieval.read_order`, `pipeline_behavior`); `language/pasm2/getqx.yaml`; `language/pasm2/getqy.yaml`; VO-J-067; F-652.
*Kind:* characterization; conformance (HM:655 / DS:925 "overwritten by the following result, if any").
*Relation to the documents:* agrees with the Hardware Manual (`p2-hardware-manual-text.txt:655`) and the Datasheet (`p2-datasheet-text.txt:925`) hidden X and Y registers; contradicts the reading in `cordic.yaml:105` that the X and Y reads "advance independently" if that is read as independent queues (the four EF-115 orders do not separate the two models; this run's orders do).
*Applicability:* as above.
*Coverage:* `QMUL k,$FFFF_FFFF` (X = -k, Y = k - 1), k = 3, 5, 7 ..., back to back. Orders over N = 2 and 3 with no delay: X X Y Y reads X3 X5 Y5 Y5; Y Y X X reads Y3 Y5 X5 X5; X X X Y Y Y (N = 3) reads X3 X5 X7 Y7 Y7 Y7; Y Y Y X X X reads Y3 Y5 Y7 X7 X7 X7; the orders that cannot separate (X Y Y X, Y X X Y, X Y X Y, EF-115's four, an empty X) read as both models predict. After WAITX #400, N = 2, 3, 4, 6, 8: only the last result is read (X5, X7, X9, X13, X17) then repeated; N = 2 Y Y Y: Y5 x3; N = 4 Y x5: Y9 (value 8) x5; N = 2 X Y X Y: X5 Y5 X5 Y5; hold depth h = 1 only (h = 2..8 each predicted and each not fitting). Fill sweep (REP QMUL/ADD back to back, then REP drain): N = 1..7 read X3.. in order; N = 8..12 lose the first N-7 results (N = 8 first value X5, N = 12 first value X13). **not tested:** CORDIC commands other than QMUL queued between QMULs, reads interleaved with new commands, interrupts enabled, other fill spacing, hub operations other than as in the separate hub-op record.
*Controls:* GETCT pair = 2 in every run (EF-035); EF-115's X X X X and Y X Y X reproduced; EF-115's three pairs reproduced; EF-117's empty read reproduced (first read waited 50 clocks vs 6 for the delayed N = 1 read, second read 2 clocks, QMT set); the delayed N = 1 read; X X X X reads 2..4 took 6 clocks each (the arrival-spacing premise); N = 1..7 of the fill clean (EF-053).
*Support:* single-run (each sequence twice in fresh cogs, identical).
*Verdicts:* execution completed · observation: of the eight orders that can separate (cases 6-13), 4 read ONE HELD and 4 read as both models, 0 INDEPENDENT, 0 NEITHER; delayed cases 15-22 all ONE HELD · conformance: satisfies HM:655 / DS:925.
*Status:* accepted
*How proven:* arm C `c_seqs`, `c_fills`; log lines 226-385.
*Result:* case 7 values `$FFFF_FFFD $FFFF_FFFB $0000_0004 $0000_0004`; case 12 `$FFFF_FFFD $FFFF_FFFB $FFFF_FFF9 $0000_0006 $0000_0006 $0000_0006`; case 19 `$FFFF_FFEF` x9; "C delayed cases 15..22: ... that fit every case (bit h-1 set) 1 $0000_0001".

### EF-NNN · An empty GETQY, an empty GETQX after QDIV and an empty GETQX after QSQRT each return the last value read, in 2 clocks, with QMT set — `CONFIRMED`
*KB:* `architecture/cordic.yaml` (`result_retrieval.empty_read`); `language/pasm2/getqx.yaml`; `language/pasm2/getqy.yaml`; VO-J-067; extends EF-117.
*Kind:* characterization.
*Relation to the documents:* agrees on 2 clocks and QMT (SD:3413); the value is silent: `getqx.yaml:31-33` "Not documented: the value of an empty read before any result, or after a different CORDIC command"; `cordic.yaml` `empty_read` adds "or by GETQY".
*Applicability:* as above.
*Coverage:* GETQY after `QMUL 3` (read X then Y, then a second GETQY): Y3 = 2 again; GETQX after `QDIV 1000,3` (X 333, Y 1 read): `$14D` again; GETQX after `QSQRT 144` (root 12 read): `$C` again. **not tested:** GETQY after QDIV or QVECTOR, GETQX after QVECTOR/QROTATE/QLOG/QEXP, an empty read before any result since power-up.
*Controls:* GETCT pair 2; each case required 2 clocks and QMT set (L270-L271, L604-L605, L610-L611); EF-117's GETQX reproduced.
*Support:* single-run (twice for the sequence case; once each for the QDIV and QSQRT sub-cases).
*Verdicts:* execution completed · observation: stale value, 2 clocks, QMT 1 in all three · conformance: satisfies SD:3413 (clocks and flag).
*Status:* accepted
*How proven:* arm C `c_seqs` case 6, `c_emps`; log lines 262-267, 604-606, 610-612.
*Result:* case 6 `$FFFF_FFFD $0000_0002 $0000_0002`, clocks `50 2 2`; QDIV sub-case measured `$0000_014D`, clocks 2, QMT 1; QSQRT sub-case measured `$0000_000C`, 2, 1.

### EF-NNN · After `QMUL`, `QSQRT 144` and a GETQX that read the root, GETQY returns 0 in 2 clocks with QMT clear (not an empty read, not the earlier QMUL's Y) — `CONFIRMED`
*KB:* `language/pasm2/qsqrt.yaml`; `language/pasm2/getqy.yaml`; `architecture/cordic.yaml` (`square_root`); VO-J-067.
*Kind:* characterization.
*Relation to the documents:* silent: `cordic.yaml` `square_root.result` and SD:3353 name only the X root.
*Applicability:* as above.
*Coverage:* one operand, `QSQRT D=144, S=0` after a `QMUL 3,$FFFF_FFFF` whose X and Y had been read (Y = 2). **not tested:** any other radicand, S nonzero, GETQY before GETQX.
*Controls:* GETQX read the root 12 first; the earlier QMUL's Y (2) differs from the value read, so it is not a stale value.
*Support:* single-run (n = 1).
*Verdicts:* execution completed · observation: value `$0000_0000`, 2 clocks, QMT 0 · conformance: not applicable.
*Status:* accepted
*How proven:* arm C `c_emp1` sub-case 4; log lines 607-609.
*Result:* "C empty sub-case ... `$FFFF_FFFF $0000_000C $0000_0002 $0000_0000`"; "clocks, QMT after the read 2 0".

### EF-NNN · The CORDIC's last X and Y results survive a COGSTOP and COGINIT of the same cog: the first GETQX and GETQY in the restarted cog are empty reads returning the previous program's last X and Y — `CONFIRMED`
*KB:* `architecture/cordic.yaml`; `language/pasm2/getqx.yaml`; `language/pasm2/getqy.yaml`; VO-J-067.
*Kind:* characterization.
*Relation to the documents:* silent: `getqx.yaml:31-33` "Not documented: the value of an empty read before any result".
*Applicability:* as above; the marker ran in cog 1.
*Coverage:* marker `QMUL 11,$FFFF_FFFF` (X `$FFFF_FFF5` = -11, Y 10) read in cog 1, cog stopped, the same cog restarted with COGINIT; QMT clear at start; first GETQX and GETQY. **not tested:** a different cog id for the restart, a power-up or reset baseline, a restart after other CORDIC commands, a different marker.
*Controls:* each read took 2 clocks and set QMT (empty reads); QMT 0 at the start of the restarted program.
*Support:* single-run (n = 1).
*Verdicts:* execution completed · observation: X `$FFFF_FFF5` in 2 clocks, Y 10 in 2 clocks · conformance: not applicable.
*Status:* accepted
*How proven:* arm C `c_emps`; log lines 600-603.
*Result:* "C empty: marker run in cog ... `$0000_0001 $FFFF_FFFF $FFFF_FFF5 $0000_000A`"; "first reads after COGINIT ... `$FFFF_FFFF $0000_0000 $FFFF_FFF5 $0000_0002`", "`$0000_0001 $0000_000A $0000_0002 $0000_0001`".

### EF-NNN · With hub operations in a CORDIC wait, drain or fill, the results lost match those lost by a WAITX of the same period: elapsed time, not the hub access, explains the loss in the shapes tested — `CONFIRMED`
*KB:* `architecture/cordic.yaml`; `application-notes/p2an002-cordic-for-real-work.yaml`; VO-J-067; extends EF-053.
*Kind:* characterization (explains EF-053, which "measures where results are lost, not why").
*Relation to the documents:* agrees with HM:655 / DS:925 (a result not retrieved on time is overwritten); silent on hub operations.
*Applicability:* as above.
*Coverage:* WAIT (4 QMULs, op, then 4 reads): NOP, RDLONG, WRLONG, RDBYTE, WRBYTE, COGID, SETQ+RDLONG x4 all clean (op intervals 4, 14, 8, 14, 8, 6, 17 clocks); WAITX #8 (12) clean; WAITX #40 (44) lost (all four reads the last result). DRAIN (6 results, GETQX/GETQ/op each): NOP period 8 clean; RDLONG 16, WRLONG 15, RDBYTE 16, WRBYTE 15, COGID 14 all lost, as every WAITX rung (periods 10..30) lost. FILL (4 results, QMUL/ADD/GETCT/op each): NOP 16 clean; RDLONG 24 and RDBYTE 24 lost; WRLONG 16 and WRBYTE 16 clean; rungs of period 16 clean, 24 and 32 lost. Seven of nine DRAIN/FILL operations read AS THE WAITX OF EQUAL PERIOD; WRLONG and WRBYTE in DRAIN (period 15) have no rung of that period: not separable, no reading. **not tested:** other hub ops, other fill/drain counts, longer or other op mixes, hub-exec code.
*Controls:* NOP clean at each position; WAITX #8 clean and WAITX #40 lost in WAIT.
*Support:* single-run (each case twice in fresh cogs, identical).
*Verdicts:* execution completed · observation: WAIT 6 of 6 UNDISTURBED; DRAIN/FILL 7 AS WAITX, 2 NOT SEPARABLE, 0 DIFFERS · conformance: not applicable.
*Status:* accepted
*How proven:* arm C `c_hubs`; log lines 386-516.
*Result:* e.g. L410-411 WAITX #40 `$0000_0000 ... $FFFF_FFF7 x4`, period 44; L416-418 DRAIN RDLONG clean 0, `$FFFF_FFFD $FFFF_FFF9 $FFFF_FFF5 $FFFF_FFF3 $FFFF_FFF3 $FFFF_FFF3`, period 16; L467-469 FILL WRLONG clean -1, period 16.

### EF-NNN · QDIV with a numerator high long at or above the divisor follows none of WRAP, SATURATE or the EF-116 pattern across 13 cases; in all 24 divides measured, Q*S + R = the numerator's low long (mod 2^32) — `CONFIRMED`
*KB:* `language/pasm2/qdiv.yaml` (`quotient_over_32_bits`); `architecture/cordic.yaml`; VO-J-067; extends EF-116 and EF-089.
*Kind:* characterization.
*Relation to the documents:* silent for over-range quotients (`qdiv.yaml:118` "Not documented: the result for any other dividend whose quotient exceeds 32 bits"). Agrees with EF-116 (its two cases reproduced) and EF-089 (divide by zero reproduced).
*Applicability:* as above.
*Coverage:* `SETQ hi` + `QDIV lo,S`: {2,7}/2 -> Q `$FFFF_FFFF` R 9; {2,0}/2 -> `$FFFF_FFFF`, 2; {4,0}/2 -> `$FFFF_FFFD`, 6; {1,0}/1 -> `$FFFF_FFFF`, 1; {7,5}/1 -> `$FFFF_FFF9`, `$C`; {`$8000_0000`,0}/`$8000_0000` -> `$FFFF_FFFF`, `$8000_0000`; {`$FFFF_FFFF`,`$FFFF_FFFF`}/1 -> **0**, `$FFFF_FFFF`; {`$FFFF_FFFF`,`$FFFF_FFFF`}/`$FFFF_FFFF` -> 0, `$FFFF_FFFF`; {100,0}/3 -> `$FFFF_FF9E`, `$126`; {`$1234_5678`,`$9ABC_DEF0`}/`$1000` -> `$EDCB_B864`, `$DF36_9EF0`; {3,7}/3 -> `$FFFF_FFFF`, `$A`; {6,1}/5 -> `$FFFF_FFFE`, `$B`; {9,9}/8 -> `$FFFF_FFFE`, `$19`. Classes: 5 give Q = `$FFFF_FFFF` (the SATURATE shape), 2 give `$FFFF_FFFE` with R = lo + 2S (the EF-116 shape), 6 are neither, none is the low long of the true quotient (the true low long is `$FFFF_FFFF` only in {-1,-1}/1, which did not read it). **not tested:** signed forms, other numerators, QFRAC beyond the three cases of the next record, interrupts.
*Controls:* the 64/32 long division was checked against EF-116's stated true quotients and 1000/3 before use; EF-116's {3,7}/2 and {5,11}/4 and EF-089's {`$1234_5678`,7}/0 reproduced; 1000/3 and {1,0}/4 exact.
*Support:* single-run (twice, identical).
*Verdicts:* execution completed · observation: NO ONE RULE · conformance: not applicable.
*Status:* accepted
*How proven:* arm C `c_divs`; log lines 517-593.
*Result:* L591 "`$0000_0000 $0000_0005 $0000_0002 $0000_0006`" (WRAP, SATURATE, EF-116 PATTERN, OTHER), L592 "... `$0000_0000`".

### EF-NNN · QDIV {1,7}/2 and {$FFFF_FFFE,$FFFF_FFFF}/$FFFF_FFFF and QFRAC {0,1000}/3 are exact; QFRAC over 32 bits returns the same Q and R as QDIV in three cases — `CONFIRMED`
*KB:* `language/pasm2/qdiv.yaml`; `language/pasm2/qfrac.yaml`; `architecture/cordic.yaml`; VO-J-067.
*Kind:* conformance; characterization.
*Relation to the documents:* agrees with SD:3331-3341 ("Divide {Q:D} by S", QFRAC "{D:Q}"); extends EF-116.
*Applicability:* as above.
*Coverage:* QDIV {1,7}/2 = `$8000_0003` r 1; QDIV {`$FFFF_FFFE`,`$FFFF_FFFF`}/`$FFFF_FFFF` = `$FFFF_FFFF` r `$FFFF_FFFE`; QFRAC {0,1000}/3 (D = 0, Q = 1000) = 333 r 1; QFRAC {3,7}/2, {5,11}/4, {1,0}/1 equal QDIV of the same numerator and divisor ({3,7}/2 and {5,11}/4: Q `$FFFF_FFFE`, R `$B`, `$13`; {1,0}/1: `$FFFF_FFFF`, 1). **not tested:** QFRAC with D >= S across other operands, signed forms.
*Controls:* the measured controls of the preceding record.
*Support:* single-run.
*Verdicts:* execution completed · observation: exact x3, QFRAC over-range SAME x3 · conformance: satisfies.
*Status:* accepted
*How proven:* arm C `c_divs`; log lines 524-529, 578-589, 594-599.
*Result:* L525 `$8000_0003 r 1`; L528 `$FFFF_FFFF r $FFFF_FFFE`; L588 `$0000_014D r 1`.

### EF-NNN · QVECTOR's angle uses QROTATE's unit ($0000_0000..$FFFF_FFFF = 0..360 degrees, counter-clockwise from +X) — `CONFIRMED`
*KB:* `language/pasm2/qvector.yaml`; `architecture/cordic.yaml` (`vector`); VO-J-067.
*Kind:* characterization.
*Relation to the documents:* silent for QVECTOR: `qvector.yaml:60`, `:67` "the angle unit of the QVECTOR result is not stated ... (the Silicon Doc gives an angle unit only for the QROTATE input)"; the QROTATE unit is SD:3362.
*Applicability:* as above.
*Coverage:* QVECTOR (1000,0), (0,1000), (-1000,0), (0,-1000), (1000,1000), (-1000,-1000): angles `$0000_0000`, `$4000_0000`, `$8000_0000`, `$C000_0000`, `$2000_0000`, `$A000_0000` (exact), lengths 1000, 1000, 1000, 1000, 1414 (`$586`), 1414; round trip QVECTOR (300,400) -> length 500, angle `$25C8_0A3B` -> QROTATE -> (300, 400) exactly. **not tested:** accuracy (no source states it; only the unit is read), other points, large magnitudes.
*Controls:* QROTATE (1000,0) by `$4000_0000` -> (0, 1000) and by `$2000_0000` -> (707, 707), each coordinate within 16 of expected: held; Y positive (counter-clockwise).
*Support:* single-run (twice, identical).
*Verdicts:* execution completed · observation: 6 of 6 within 2^16 of QROTATE's unit counter-clockwise · conformance: not applicable.
*Status:* accepted
*How proven:* arm C `c_vecs`; log lines 613-635.
*Result:* L616 `$0000_03E8 $4000_0000`; L622 `$0000_0586 $2000_0000`; L630 `$0000_01F4 $25C8_0A3B $0000_012C $0000_0190`.

### EF-NNN · A hub access that crosses a long boundary costs one more clock than the aligned access — `CONFIRMED`
*KB:* `architecture/p2-architecture-mental-model.yaml`; VO-J-063.
*Kind:* conformance.
*Relation to the documents:* agrees: CSV:14 and CSV:20 "+1 if crosses hub long" (`p2-architecture-mental-model.yaml:80-85` repeats it).
*Applicability:* as above.
*Coverage:* WRLONG and RDLONG at offsets 0..3, WRWORD and RDWORD at 2 and 3, each over 8 hub phases (RDLONG sync, WAITX k, GETCT, op, GETCT). Crossing = aligned + 1 in every phase (WRLONG 3..10 aligned, 4..11 crossing; RDLONG 9..16 and 10..17). **not tested:** RDBYTE/WRBYTE (cannot cross), FIFO-based accesses, hub-exec fetches.
*Controls:* aligned offset 0 (long) and offset 2 (word) are the references.
*Support:* single-run.
*Verdicts:* execution completed · observation: +1 in all 8 phases for all 8 crossing forms · conformance: satisfies.
*Status:* accepted
*How proven:* arm A timing; log lines 775-802.
*Result:* WRLONG offset 0 `9 8 7 6 5 4 3 10`, offset 1 `10 9 8 7 6 5 4 11`.

### EF-NNN · No torn value was observed when a reader cog read a long at offsets 1, 2, 3 or a word at offset 3 while a writer cog alternated two patterns at the same address, 2 repeats of 40,000 reads each — `NOT-OBSERVED`
*KB:* `architecture/p2-architecture-mental-model.yaml` (`single_access`, line 111); VO-J-063.
*Kind:* characterization.
*Relation to the documents:* silent: `p2-architecture-mental-model.yaml:111` "Not documented: whether a word or long that crosses a hub long boundary is one atomic operation".
*Applicability:* as above; reader cog 1, writer cog 2.
*Coverage:* straddling WRLONG/RDLONG at offsets 1, 2, 3 and straddling WRWORD/RDWORD at offset 3, writer alternating `$A1A2_A3A4` / `$B5B6_B7B8` (words `$A1A2` / `$B5B6`), 160,000 writes against 40,000 reads, 2 repeats per case, the loops' WAITX varying the hub phase; each repeat read A + B = 40,000 with 0 torn, 4,164..5,000 value changes, reader window inside the writer window. This is the absence of a torn value in the tested relative phases, not a general atomicity property; a crossing access costs +1 clock (the preceding record), so a crossing read may be unable to fall between a crossing write's two halves when both cogs walk the slices in the same direction. **not tested:** a straddling write read by an aligned access of one half, crossing accesses at other phases than the loop WAITX provides, other cog pairs, more repeats.
*Controls:* the aligned long and the in-long word read 0 torn (the detector sees no false mix); the same straddling long (offset 1) written byte by byte read torn 13,078 of 40,000 (first torn `$A1A2_A3B8`) and the straddling word (offset 3) written byte by byte read torn 12,858 (first `$0000_B5A2`): the detector with the same code can see a torn value.
*Support:* repeated (2) inside the run.
*Verdicts:* execution completed · observation: torn 0 in 8 of 8 repeats on the four cases · conformance: not applicable.
*Status:* accepted
*How proven:* arm A race; log lines 803-879.
*Result:* long@1: "`$0000_0001 $0000_0000 $0000_8238 $0000_1A08`", torn `$0000_0000`, changes `$0000_1046`; byte-by-byte control L859 torn `$0000_3316`.

---

## 5. Not drafted

- **Arm W (six cells):** RIG FAIL, no result (section 3).
- **RETIn in a debug ISR:** NOT MEASURED by design (L154-155).
- **Nothing in this run reads NO READING.**

## 6. Finding candidates and the register findings

**F-651 (xoroshiro32+): SETTLED, in favour of "++".** XORO32 reproduces 128 of 128 values under two 16-bit-word xoroshiro32++ [13,5,10,9] steps and 0 of 128 under "+" [14,2,7], with 80 of 80 on five seeds out of sample and the EF-101 control 48/48 (L38-L47). Every other model variant is below 128 (64, 8, or 0). Proposed correction stands as filed: the pages state the measured algorithm (constants and the two-step halves order) and cite the new EF entry. The served mentions are broader than the two pages the register names (`grep -rn -i xoroshiro32 deliverables/ai/P2`):
- `language/spin2/operators/op_rand.yaml:5` ("the xoroshiro32+ algorithm");
- `language/spin2/concepts/random_generation.yaml:11` and `:35` ("xoroshiro32+ algorithm");
- `language/pasm2/xoro32.yaml:13` ("Iterate D with xoroshiro32+ PRNG algorithm ..."), `:17` (`name: "XORO32 (xoroshiro32+)"`), `:19` ("with the xoroshiro32+ algorithm"), `:90` (oneliner "Iterate D with xoroshiro32+ PRNG algorithm").
All five are findings under F-651; the register names only the first two. The CSV (`:413`), PM (`:681`, `:4875`) and datasheet (`:1557`) carry the same name in the sources; those are upstream documents and stay as ingested.

**F-652 (cordic.yaml "advance independently"): SETTLED. The documented model (one held result per channel, HM:655 / DS:925) holds; independent queues do not.** In every one of the four orders that separate the models, the Y channel (or X) returned only the result that had arrived last (X X Y Y: Y5 Y5; Y Y X X: X5 X5; X X X Y Y Y: Y7 Y7 Y7; Y Y Y X X X: X7 X7 X7), and after WAITX #400 every N = 2..8 case returned only the last result (hold depth h = 1). `cordic.yaml:105` ends "In these orders the X reads and the Y reads advance independently": that sentence holds for EF-115's four orders under either model but reads as independent queues; it should be replaced by the accepted model (the register's own proposed correction). Same file, other statements in line with the result: `:130` ("each result must be retrieved on time or else it is overwritten by the following result, if any"), `:138`. `getqx.yaml:34`, `getqy.yaml:31` repeat the EF-115 orders with "queued" and are not wrong, but carry the same word.

Other finding candidates (served statements the results answer or contradict):
1. `language/spin2/operators/op_rand.yaml:14` "Not documented: the width of the ?? result" -> measured 32 bits (EF draft 2).
2. `language/pasm2/rgbsqz.yaml:15-16` "Not documented: the value written to D[31]" -> 0.
3. `language/pasm2/alti.yaml:43` "Not documented: what Dest[18] does under any other %RRR value" -> unused in the four configurations tested.
4. `language/pasm2/augs.yaml:46`, `augd.yaml:36` "Not documented: ... a second AUGS (AUGD)" -> second replaces first.
5. `language/pasm2/seussf.yaml:15`, `seussr.yaml:15` "Not documented: the bit permutation ..." -> the maps and constants (EF draft 3).
6. `language/pasm2/rdlut.yaml:34`, `:36-40`, `:44-45`, `wrlut.yaml` (same) -> register-S bits, PTRB / pre-increment / -- forms, augmented S measured.
7. `language/pasm2/setluts.yaml:29`, `architecture/lookup_ram.yaml:85`, `:91` "Not documented: the timing of a write against a concurrent enable" / "other block sizes" -> measured (+-1 clock; nine block sizes).
8. `language/pasm2/qdiv.yaml:118`: statement stays accurate for its two cases, but its "neither is $FFFF_FFFF" does not generalise: five more over-range cases returned $FFFF_FFFF (EF draft "QDIV over 32 bits"). `qdiv.yaml:117` (divide by zero) fits the pattern in finding 12 below.
9. `language/pasm2/getqx.yaml:31-33` and `architecture/cordic.yaml` `empty_read` "Not documented: the value of an empty read before any result, or after a different CORDIC command, or by GETQY" -> after QDIV, after QSQRT and by GETQY: stale; after a COGSTOP/COGINIT of the same cog: the previous program's last X and Y. `cordic.yaml` `square_root.result` names only X: GETQY after QSQRT reads 0 (not empty).
10. `language/pasm2/qvector.yaml:60`, `:67` "Not documented: the angle unit" -> QROTATE's unit, counter-clockwise.
11. `architecture/p2-architecture-mental-model.yaml:111` "Not documented: whether a word or long that crosses a hub long boundary is one atomic operation": not observed torn in the tested phases (a NOT-OBSERVED, not an atomicity statement).
12. **Post-hoc, not pre-registered, not an EF claim (a lead for a next rig):** in 10 of the 13 over-range QDIV cases and both EF-116 cases, Q = (S - 1 - hi) mod 2^32: {2,7}/2 -> -1; {3,7}/2 -> -2; {5,11}/4 -> -2; {4,0}/2 -> -3 (`$FFFF_FFFD`); {7,5}/1 -> -7 (`$FFFF_FFF9`); {100,0}/3 -> -98 (`$FFFF_FF9E`); {6,1}/5 and {9,9}/8 -> -2; {3,7}/3, {1,0}/1, {2,0}/2, {$8000_0000,0}/$8000_0000 -> -1; with R = lo - Q*S. The divide-by-zero rule of EF-089 (Q = NOT hi) is the same formula at S = 0. The three exceptions have a large low long (`$FFFF_FFFF`, `$FFFF_FFFF`, `$9ABC_DEF0`). I did not test the formula beyond these cases; recorded as an observation.
13. **Unexplained, unaccepted:** `language/pasm2/waitxmt.yaml` ends "The streamer-empty event flag is set whenever the streamer is ready for a new command". POLLXMT read 0, 200 clocks after a completed lone XINIT (L638) (section 3). One config, one board, premise run only; for planning to assess after the arm W re-run.

## 7. Supersession and agreement with the ledger (EF-001..EF-123)

Nothing here supersedes an accepted entry.
- **EF-101:** agrees (48/48 control) and extends: the algorithm identity (draft 1) and the `??` width (draft 2); zero-state absorption untouched.
- **EF-115:** agrees (all four orders and the three pairs reproduced) and extends: its limit "no claim for other orders" is answered by the one-held result. Its own text says "In these orders X and Y advance independently"; the entry is frozen, so the EF-INDEX row for EF-115 should note that EF draft 11 settles the model (not a supersession).
- **EF-117:** agrees (stale, 2 clocks, QMT 1; first read waited 50 vs 6) and extends to GETQY, to GETQX after QDIV and after QSQRT.
- **EF-118:** agrees (its three forms reproduced) and extends to PTRB, `--`, pre-increment, the augmented forms and register/PTR value bits.
- **EF-116:** agrees (both cases reproduced: Q `$FFFF_FFFE`, R `$B` and `$13`) and extends: 11 more over-range cases show it is not the only shape.
- **EF-089:** agrees (`{$1234_5678,7}/0` = `$EDCB_A987` r 7).
- **EF-053:** agrees (N = 1..7 clean; N = 8 loses the first result) and extends: the loss with hub operations matches a WAITX of equal period (EF-053 states it measured where, not why).
- **EF-096:** agrees (128 and 64 arrive; a disabled receiver gets none) and extends to nine more block sizes and the enable/disable timing.
- **EF-033 / EF-123:** consistent (an augment survives; a second one replaces the first).
- **EF-035:** the 2-clock GETCT pair held in every sequence.
- **EF-099:** the counter control strobes the partner's bit only, as EF-099 requires.

## 8. Not checked

- Not hand-derived: the other 125 XORO32 values; the 50-input SEUSSF/SEUSSR inverse and the 32-iteration periods (counts taken from the log, the affine map and one check hand-verified); the `??` 128/128 (rests on the program's count and the six hand-checked byte/word cases); the exact timing causes of the fill-sweep and hub-op losses (matched by printed values, no clock model derived).
- Not recompiled or re-listed (the `.bin` hash is that of the file in `tests/`; the log's download line gives the same size, 58,800 B).
- Not read: `po-review-1.md` items beyond the BLOCKING and SHOULD-FIX list; EF texts beyond EF-033/053/101/115-118 headings and the cited bodies; SD text outside the cited lines.
- The post-hoc QDIV formula (section 6, item 12) and the XMT-set hypothesis (section 3) are untested conjectures.
