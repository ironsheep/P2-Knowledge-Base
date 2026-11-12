# P-L analysis: interrupt and execution timing (F05, F06, F16)

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2`
Log: `.../tests/logs/debug_261112-134433.log` (2161 lines, run 2026-11-12 by Stephen, PNut-Term-TS v1.1.1; line numbers below are that log's).
Sources cited: SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; CSV = `engineering/ingestion/sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` (cited by file line, as the program does).

## 0. What was checked before any reading was accepted

**Build.** The log (line 14) downloaded `test-evidence-trust-pl-interrupt-timing.bin`, 60,526 bytes. The `.bin` in `tests/` is 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`. A fresh `pnut-ts -d -l` of a copy of the source (pnut-ts v1.55.10, build 11/5/2026) gave 60,526 bytes and the same SHA-256. The compile artifacts are in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/de1cbd16-1d26-4d65-9835-752af3fc90c9/scratchpad/recompile/` (`pl.spin2`, `pl.lst`, `pl.bin`). `pl.lst` is a symbol table; an overlay symbol reads `VALUE: aaabbbbb` with the cog (or LUT) address in the top bits (`I_WTG_A 17600A8C` = cog `$176`); a hub symbol's real address = its listing offset + `$1888` (`HI_RTG_A` listing `$23BC` + `$1888` = `$3C44`, the address the log prints at line 27). I used it only to resolve IRET1 values to labels.

**Canaries.** All seven canary addresses (log lines 25-26) were recomputed from the printed layout and the source's size constants: `cnR0 $DFFC`, `rec $E000` (= cnR0 + 4), `cnR1 $E0EC` (= rec + 59 x 4), `tres $E0F0`, `cnT1 $236F0` (= tres + 152 x 3 x 48 x 4 = `$15600`), `tok $236F4`, `cnK1 $23E14` (= tok + 456 x 4), `cnS0 $23F94`, `ssb $23F98`, `cnS1 $24478` (= ssb + 312 x 4), `sres $2447C`, `cnQ1 $2B97C` (= sres + 8 x 3 x 8 x 39 x 4 = `$7500`). Every one sits against its buffer, so `prep()`'s adjacency premises hold. The hub-pair premise: distances ORed `$E0`, low five bits 0 (line 27). At the end of the run `main()` prints "RIG FAIL: a canary ... changed" and suppresses every verdict if any canary, sled or template word changed; verdicts printed, so none changed. No run hung: a case-insensitive search of the log for "RIG FAIL", "HUNG", "NO READING", "MIXED" and "canary" matched nothing, and adding "NOT REACHABLE" matched only the three conditional in-flight lines (1960, 1965, 1970); so no per-hung-run canary check was due. Lines 2157-2159 (a 9-byte "binary data in COG message" after `=== END ===`) are the host logger meeting the DEBUG end-of-session escape; they are outside the run.

**The premise "TRGINT1 costs under ALLOWI what its ruler measured under STALLI".** The program cannot isolate it (the branch follows TRGINT1) and prints it beside every verdict that leans on it. I tested it against the raw numbers three ways.

1. *Rulers hold.* Cog and hub TRGINT1 under STALLI: dt 4 = cost 2 in every pass (lines 64-87, f0 = 4); ISRs inside the interval 0 (f5 = 0), ISRs after ALLOWI 1 (f4 = 1). That also reproduces EF-112 in hub execution.
2. *Three independent branch figures agree.* If TRGINT1 costs 2 + d under ALLOWI, the printed branch B = (g - t0 - BASE) - 2 - 2k reads B_true + d. Cog main, cog ISR: g - t0 = 10 (lines 236, f1), k = 1 (line 237): B = 10 - 2 - 2 - 2 = 4. The explicit CALLD (no TRGINT1 in it): g - t0 = 6 (line 164), Bx = 4. The CT1 event (ADDCT1 ruler, no TRGINT1): g - t0 = 24, n = 8 (lines 317-318): 24 - 2 - 2 - 16 = 4, and 4 in all eight passes. Equal, so d = 0 if the three branches are the one operation (that is what SD:2359 says it is).
3. *The REP hold-off carries a 20x amplifier.* The case runs 20 TRGINT1 under ALLOWI inside REP #2,#20; its control runs the same 20 under STALLI. The ISR's start less the control's block end is h = B_true + 20d. Printed h = 4 in 24 of 24 passes, cog and hub (lines 1979, 1984, 1988: "4 4"; per pass: cog f1 88 against control dt 84, hub f1 321 320 319 318 317 316 315 322 against control dt 317 316 315 314 313 312 311 318 = 4 each). With B_true = 4 from step 2, 20d = 0, so d = 0; any non-zero d would need the held branch to cost 4 - 20d.
   *Limit:* steps 2 and 3 assume the branch taken at a REP end costs what an unheld branch costs. Nothing in the raw numbers contradicts the premise; it is supported, not isolated.

## 1. Summary table

All 144 VERDICT lines were re-derived (section 2). No derivation disagrees with its printed verdict. No RIG FAIL printed; none is warranted by the raw values. No NO READING printed. Two readings came out "OTHER" (listed; not rig defects, section 3).

| Question | Printed verdict (derivation agrees) | Status |
|---|---|---|
| T cog / hub / LUT controls (BASE 2, NOP NOP 4, WAITX #10 12, WRLONG 8 distinct) | pass | gate passed; reproduces EF-035 |
| H LUT NOP sleds 64 / 192 | as CSV | gate passed |
| H1 sustained NOP, sustained ADD in hub | 2 PER INSTRUCTION (128 for 64 more, every pass; start cost 0) | accepted |
| H2 REP of 1, REP of 4 in hub | AS A TAKEN DJNZ (J 112, 128) | accepted |
| H3 hub to cog, hub to LUT | SAME AS THE COG FORM (4); hub to hub 13..20 (context) | accepted |
| I rulers: cog ADD 64, cog ADDCT1 2, cog TRGINT1 2, hub ADDCT1 2, hub TRGINT1 2 | pass | gates passed |
| I1 four placements (cog/hub main x cog/hub ISR) | BRANCH AFTER k = 1; TRGINT1 TO ISR 8 / 8 / 17..24 / 17..24; AS ITS CALLD (4 / 4 / 13..20 / 13..20) | accepted, premise-dependent (section 0: premise supported) |
| I2 CT1 cog main, hub main | RANGE 8..9; SAME BRANCH AS TRGINT1 (4) | accepted |
| I3 CT1 flag | NOT SEPARABLE (control polls read 1, 1) | no reading on "cleared by the branch"; the control's two reads are an accepted observation |
| I3 INT flag | SET | accepted |
| I4 COGATN to flag | EXACT 2 | accepted, conditional on one assumption (section 2, I4) |
| I4 COGATN to ISR | 8..9 | accepted (same assumption) |
| I4 ATN flag in ISR | NOT CLEARED | accepted |
| I4 ATN INT flag | SET | accepted |
| I5 SETQ, AUGS, ALTD, GETCT WC | DEFERS (x4); in flight NOT REACHABLE (x3) | accepted; "NOT REACHABLE" is not a reading |
| I6 TRGINT1 in cog REP, CT1 in cog REP, TRGINT1 in hub REP | HELD TO THE END (h = 4) | accepted |
| I6 TRGINT1 before WAITX | HELD TO THE END (h = 4) | accepted |
| I6 CT1 during WAITX | OTHER (IRET1 = first instruction after + 1, h = 6) | accepted as an observation; unexplained mechanism (section 3) |
| S cog main, 16 items | entry C/Z FROM IJMP1; IRET1 C/Z SAVED; bits 29..20 ZERO; PC NEXT INSTRUCTION; after C/Z RESTORED; Q, PA, PB, PTRA, PTRB, cog register UNTOUCHED; stack UNTOUCHED; FIFO UNTOUCHED; FIFO pointer SAME; CORDIC UNTOUCHED; INT flag SET | accepted |
| S hub main, 14 items + 2 | same 14; FIFO and FIFO pointer NOT MEASURED (by design) | accepted; 2 cells are not readings |
| S skip, cog and hub, SKIP and SKIPF | RESUMES (x4) | accepted |
| F nested REP, cog / hub / LUT x (both, ends on outer's last, one-instruction inner) | INNER REPLACES (x9) | accepted |
| F SKIPF patterns 0, A, first, eight, alternate | cog SKIPF AGREES (26, 14, 20, 12, 14); hub SKIPF AS SKIP (x5 each) | accepted |
| F REP #0,#5 cog, hub | NOTHING REPEATED | accepted |
| F REP #3,#0 left by JMP: cog, hub, LUT | UNTIL THE BRANCH | accepted |
| F JMP in REP: cog, hub, LUT | CANCELS | accepted |
| F SKIP across REP: cog, hub | AS ENCOUNTERED | accepted |
| F SKIPF across REP, cog | OTHER (4, 3, 2, 0) | accepted as an observation; mechanism unexplained (section 3) |
| F SKIP inside REP: cog, hub | EACH PASS | accepted |
| F call forms x SKIP / SKIPF / EXECF (pattern %1001) | CALL, CALLPA, CALLPB SUSPENDED; CALLA, CALLB, CALLD NOT SUSPENDED (x15) | accepted |

## 2. Per-question hand-trace

Method: every figure below was derived by hand from the raw values printed in the log; no script was used. The log prints all eight passes of every field, and the program prints its own lowest/highest over 24 passes; I read the three repeats of the nested REP, deferral, hold-off, S and REP-edge blocks, and cases whose raw rows I did not read line by line (the F call forms, F pattern 0/A summaries) I derived from the program's own raw-value summary lines (it prints first-pass sums, masks and costs) plus its `fok()` gate (every pass and repeat equals the first). In the raw rows, dt includes the 2-clock BASE; "cost" = dt - 2.

### T controls (lines 28-54, 1879-1884)
GETCT pair dt 2 in all 8 passes x 3 repeats in cog (28-30), hub (40-42), LUT (49-51): BASE 2. NOP NOP dt 6 = cost 4 (cog 31-33, hub 43-45, LUT 52-54). WAITX #10 dt 14 = 12 (cog 34-36, hub 46-48). WRLONG: 12 11 10 9 8 7 6 5, costs 10..3, eight distinct values (37-39). All flat as CSV:25 and CSV:290 give. Verdicts agree.

### H1 sustained hub execution (lines 88-111, 1889-1892)
Hub 32 NOPs dt 66, 96 NOPs dt 194; hub 32 ADD acc,#1 dt 66, 96 ADDs dt 194; every pass, every repeat. 194 - 66 = 128 = 64 extra instructions x 2; start cost (32-sled cost 64, less 64) = 0. Cog sleds 66 / 194 (88-93) and LUT sleds 66 / 194 (94-99) = costs 64 / 192 (the controls). "2 PER INSTRUCTION" agrees. (Prediction table: 3 per instruction would be 192; phase-dependent stalls would vary by pass; neither happened.)

### H2 REP in hub (lines 112-147, 1893-1898)
Cog REP controls dt 20, 36, 68, 132 flat = costs 18, 34, 66, 130 = CSV:257 REP 2 + NOPs 2 each (no per-iteration cost in cog; 16 iterations less 8 = 16 for the 1-NOP body).
Hub, per pass 0..7 (dt):
- DJNZ 1 x 8: 123 122 121 120 119 118 117 124; 1 x 16: 251 250 249 248 247 246 245 252; difference 128 in every pass. dd = 128.
- REP 1 x 8: 115 122 121 120 119 118 117 116; 1 x 16: 243 250 249 248 247 246 245 244; difference 128 in every pass. REP difference = dd.
- DJNZ 4 x 8: 177 184 183 182 181 180 179 178; 4 x 16: 369 376 375 374 373 372 371 370; difference 192.
- REP 4 x 8: 177 176 175 182 181 180 179 178; 4 x 16: 369 368 367 374 373 372 371 370; difference 192.
J = REP difference - 8 x 2 x body: 128 - 16 = 112 (body 1); 192 - 64 = 128 (body 4). REP difference = DJNZ difference exactly in all 16 (case, pass) cells: AS A TAKEN DJNZ. Per iteration: body 1 = 16 clocks (2 + 14), body 4 = 24 (8 + 16), the same for DJNZ loops. The totals vary by pass (113..120, 173..180) because the pass sweeps the hub phase; the differences do not. Verdicts agree.

### H3 branches (lines 148-162, 1899-1903)
`JMP #\` cog to cog, cog to LUT, hub to cog, hub to LUT: dt 6 = 4, flat in 8 passes x 3. Hub to hub: dt 17 16 15 22 21 20 19 18 (line 160), so cost 15 14 13 20 19 18 17 16 = 13..20 (CSV:426 gives 13...20; printed "13 20", line 1901). Verdicts agree (hub to cog and hub to LUT = the cog form).

### I rulers (lines 55-87, 1904-1912)
32 cog ADDs dt 66 = 64; ADDCT1 cog and hub dt 4 = 2; TRGINT1 under STALLI cog and hub dt 4 = 2; f5 (ISRs inside) 0, f4 (after ALLOWI) 1 in all 3 repeats; flat. All five gate conditions of `i_rul()` hold. Hub ADDs 2 per instruction: H1 (`gRateA`).

### I1 TRGINT1 and the explicit CALLD (lines 163-306, 1913-1936)
Cog main, cog ISR: f1 = g - t0 = 10 (all passes), k (f2) = 1, acc after (f4) 16, ISRs (f5) 1, IRET1 (f3) 138 = `$8A`; `i_tc_s` is cog `$089` (listing `09100...`: `I_TC_S 089006D8`), so IRET1 = `i_tc_s` + 1 = the address of the 2nd ADD, the first that had not run. B = 10 - 2 (BASE) - 2 (TRGINT1 ruler) - 2 x 1 = 4. Explicit CALLD cog to cog: f1 = 6, f2 = 0, f3 = 173 = `i_xc_r` (`$0AD`): Bx = 6 - 2 = 4. AS ITS CALLD: 4 = 4.
Hub main, cog ISR: f1 10 (all passes), k 1, IRET1 15,108 = `$3B04` = `hi_tc_s` (`$2278` + `$1888` = `$3B00`) + 4: B = 4; explicit hub-to-cog CALLD f1 = 6: Bx = 4.
Cog main, hub ISR: f1 = 20 19 26 25 24 23 22 21; B = f1 - 6 = 14 13 20 19 18 17 16 15 (13..20, every value once); explicit cog-to-hub CALLD f1 = 22 21 20 19 18 17 16 15, Bx = f1 - 2 = 20 19 18 17 16 15 14 13 (13..20, every value once). Hub main, hub ISR: f1 = 22 21 20 19 26 25 24 23, B = 16 15 14 13 20 19 18 17; explicit hub-to-hub f1 = 15 22 21 20 19 18 17 16, Bx = 13 20 19 18 17 16 15 14. In both hub-ISR placements the program compares lowest and highest only (13 20 = 13 20); per-pass B and Bx differ by a phase offset, but each covers the full set 13..20 once. The claim that stands is the range, not a pass-by-pass equality. TRGINT1 to ISR = f1 - 2: 8, 8, 17..24, 17..24 (2 + 2 + B).
Hand-trace check against the design note: k = 1, branch 4: g - t0 = 2 + 2 + 2 + 4 = 10. Agrees. Verdicts agree.

### I2 CT1 event (lines 307-351, 1937-1944)
Target D = 16 + pass, so D = 16..23. f1 (g - t0) = 24 26 26 28 28 30 30 32, n (f2) = 8 9 9 10 10 11 11 12 (cog main and hub main identical rows; lines 317-318, 335-336). L = f1 - D = 8 9 8 9 8 9 8 9: RANGE 8..9. B = f1 - 2 - 2 (ADDCT1 ruler) - 2n = 4 in all 8 passes (e.g. pass 0: 24 - 4 - 16; pass 7: 32 - 4 - 24). One value, equal to I1's 4: SAME BRANCH AS TRGINT1. IRET1 191 = `i_ec_s` (`$0B7` = 183) + 8 for pass 0, as the n = 8. Verdicts agree.

### I3 flags (lines 307-315, 1945-1948)
Control (INT1 off, CT past CT1, waitx #200): first POLLCT1 read 1, second read 1, all 24 passes. So the CT1 flag sets again while CT is past CT1 (SD:2137 "MSB of CT minus CT1 is 0"), and a clear by the branch cannot be seen: NOT SEPARABLE. The ISR's POLLCT1 read 1 and POLLINT read 1 in all 48 passes (f5 = 259 = `$103`: bits 0 and 1 set, ISR count 1 in byte 1; line 321). INT flag SET. Verdicts agree.

### I4 COGATN (lines 352-381, 1949-1954)
Poll form: dt 130 = 128 (sled premise). `a` is a single set bit in all 24 passes (1,048,576 = bit 20, 524,288 = bit 19, 262,144 = bit 18), so i = 31 - encod(a) = 11, 11, 11, 12, 12, 12, 12, 13 and exactly one poll saw the flag; none by the first poll. The receiver's GETCT is 4 after its target in every row (f2 - f3 = 4, e.g. 54,132,754 - 54,132,750). **The sender's `ts` values are not printed** (they live in `ats`, used at source lines 1703 and 1742). Assuming the sender's GETCT also reads its CT2 target + 4 (the same instruction sequence: `addct2; waitct2; getct`), ts = target + 40 + pass + 4, and the bounds are ub = 4i - 40 - k, lb = ub - 3: the least ub is 2 (pass 2 and pass 6) and the greatest lb is 2 (passes 3 and 7): lambda = 2 exactly, which reproduces the printed `2 2 0`. In words: a POLLATN that starts 1 clock after the COGATN's start did not see the flag and one that starts 2 clocks after did.
ISR form: f1 = 50 52 52 54 54 56 56 58 (g - t0), f4 = t0; with ts = t0 + 40 + pass (same assumption), g - s = f1 - 42 - pass = 8 9 8 9 8 9 8 9: 8..9. ISR POLLATN flag = bit 0 of f5 (8,195 = `$2003`): 1 in all 24 passes while a single POLLATN in the poll form clears the flag and none of the following 20 or more polls re-sets it (single set bit), so the branch did not clear it: NOT CLEARED. POLLINT bit 1 = 1: SET. Verdicts agree, the two latency figures under the stated assumption.

### I5 deferral (lines 382-471, 1955-1974)
IRET1 minus the sled's base gives the landing slot (bases from `pl.lst`: `d_pl_s` 145, `d_sq_s` 182, `d_au_s` 219, `d_al_s` 256, `d_gw_s` 293). NOP control IRET1 153 154 154 155 155 156 156 157: slots 8 9 9 10 10 11 11 12, four even and four odd per repeat (12 even, 12 odd over 24: line 1955), so the premise holds: the sled lands on odd slots. Shielded sleds: SETQ IRET1 190 192 192 192 192 194 194 194 = slots 8 10 10 10 10 12 12 12; AUGS 227 229 229 229 229 231 231 231 and ALTD 264 266 266 266 266 268 268 268 and GETCT WC 301 303 303 303 303 305 305 305 = the same slots. Each odd landing of the control (slots 9, 9, 11, 11) moves to the next even slot, and the ISR starts 2 clocks later in exactly those passes (target-to-ISR f1: control 8 9 8 9 8 9 8 9; shielded 8 11 10 9 8 11 10 9). 24 landings inside, 0 between a pair, for each of the four prefixes: DEFERS. In flight not reachable. Verdicts agree. Scope: CT1 event, INT1, ISR and main in cog, pairs 0..15 of a 16-pair sled, eight event alignments D = 16..23.

### I6 hold-off (lines 472-603, 1975-2000)
Controls: cog TRGINT1 NOP REP #2,#20 under STALLI dt 84 = cost 82 (CSV:257 + 20 x (2 + 2)), flat, ISRs inside 0 (472-475); ADDCT1 + REP #1,#60 dt 126 = 124; ADDCT1 + WAITX #200 dt 206 = 204; TRGINT1 + WAITX #200 under STALLI dt 206 = 204, ISRs inside 0 (484-501). Hub control stable per pass 317 316 315 314 313 312 311 318 (502-513).
Cases, h = f1 - control dt (the ISR's start less the block's end):
- TRGINT1 in cog REP: f1 88, control 84: h = 4; IRET1 268 = `i_rtg_a` (`$10C`), the first instruction after the block; ISR count 1 (f5), acc 4 (all four ADDs after the block ran). HELD.
- CT1 in cog REP: f1 130, control 126: h = 4; IRET1 332 = `i_rct_a` (`$14C`); count 1. HELD.
- TRGINT1 in hub REP: h = 4 in each of 8 passes (see section 0); IRET1 15,428 = `$3C44` = `hi_rtg_a`; count 1. HELD.
- TRGINT1 before WAITX #200: f1 210, control 206: h = 4; IRET1 374 = `i_wtg_a` (`$176`), the first instruction after the WAITX; count 1. I1's k (1, line 1977) says one instruction (the WAITX) runs before the branch could come, so the branch is taken at the first boundary after the WAITX: HELD.
- CT1 during WAITX #200: f1 212, control 206: h = 6; IRET1 349 = `i_wct_a` (`$15C` = 348) + 1; count 1; acc 4. The branch was held through the wait and taken after one more instruction; outside the accept window (`aZ = aA + 1`), so OTHER, as printed.
One ISR for 20 TRGINT1 in both REP cases (the other 19 triggers raised nothing further). Verdicts agree.

### S what the branch saves (lines 604-819, 2001-2032)
Variant A (main C = 1, Z = 0; IJMP1 bit 30), pass 0, rep 0 (lines 664-665): entry C 0, Z 1 = IJMP1's bits (Z = bit 30) and not the main code's; IRET1 `$8000_0096`: bits 31/30 = 1/0 = the main code's C and Z; bits 29..20 = 0; PC `$96` = 150 = `s_sl` (`$095`) + ACC seen by the ISR (1). After RETI1: C 1, Z 0 = main's. Variant B (line 691-692): entry C 1, Z 0 = IJMP1 bit 31; IRET1 `$4000_0096` = main's (0, 1); after: 0, 1. Hub main: IRET1 `$8000_3CA0` / `$4000_3CA0`; `$3CA0` = `hs_sl` (`$2414` + `$1888` = `$3C9C`) + 4. In every set the ISR reached its first instruction with bit 30 or 31 of IJMP1 set (G, EC, EZ written), so those bits did not stop the branch.
Items (A, pass 0): Q seen by the ISR `$5A5A_0001` = main's, main's MUXQ after = `$0000_01A5` = the ISR's SETQ; PA `$A5A5_0002` seen, `$1111_0002` after (the ISR's); PB, PTRA, PTRB, GR the same pattern; stack: the ISR popped `$6000_0003` (= S2) so the branch pushed nothing; the main pops read `$6000_0004` (the ISR's M), `$6000_0003`, `$6000_0002`, `$6000_0001` = G at the 4th pop (NP 4); FIFO: the ISR read `$F1F0_0002`, the main read `$F1F0_0003` after, and GETPTR in the ISR `$0002_3F7C` = the main's `$0002_3F7C`; CORDIC: GETQX `$04FE_D79D` = 12,345 x 6,789 = 83,810,205, POLLQMT clear; INT flag 1. B and the hub variants read the same classes.
Controls (NOP at the site; lines 604-657, 712-765): every item read the main code's value, C/Z included (A: after C 1, Z 0; B: 0, 1; Q `$5A5A_0001`; ... pops 3 = S2, S1, G; ACC 8), ISR not run (G = `$5E5E_5E5E`). Control premise holds.
"Fields that differ between passes" = 0 in all 24 sets of three repeats (lines 612, 621, ..., 819). Verdicts agree. Two readings are weaker than their names: **FIFO pointer SAME** is trivially so (no FIFO read lay between the two GETPTRs); **CORDIC UNTOUCHED** is a result that survives a branch and an ISR that issues no CORDIC op; the QMUL was issued about 14 clocks (setq, testb, modcz, jmp #s_site 4, site, one ADD) before the branch, well inside its latency, but the figure is derived from the instruction list, not measured.

### S skip (lines 820-963, 2033-2044)
Control (NOP at slot 3): mask 52,209 = `$CBF1` (bits 0, 4-9, 11, 14, 15) in all passes, no ISR (G = SENT). Case: mask 52,209 again in all passes; ISR markers 15 = all four BITHs ran; IRET1 257 = `sk_site` (`$0FB` = 251) + 6, i.e. slot 5 (slot 0 at 252); hub IRET1 15,576 = `$3CD8`, (`$3CD8 - $3CC4`)/4 = 5. LOST would give lp = (`$CBF1` & 31) | (`$FFF7` & ~31) = `$FFF1`; the mask is `$CBF1`, so slots 10, 12 and 13 stayed skipped after RETI1. GETBRK WZ in the ISR = 416 = `$1A0` = `$3406` >> 5: the queued pattern after five consumed bits. With bit 5 of that (the 6th ISR instruction, BITH #2) set, an ISR subject to the pattern would have lost a marker; all four ran. RESUMES in all 4 sets (24 of 24 passes each: line 2034). Verdicts agree.

### F nested REP, REP edges, SKIP across REP (lines 964-1188, 1369-1548, 2045-2119)
Controls outer only 5 5 5 5 and inner only 1 3 3 1 in cog, hub, LUT (lines 964-1143). Both: 1 3 3 1 (994-1008, 1069-1083, 1144-1158); ends on outer's last: 1 3 3 1; one-instruction inner: 1 3 1 1; identical in 8 passes x 3 repeats: INNER REPLACES x 9, per the three printed model sets.
REP #0,#5: 1 1 (cog 1369-1383, hub): NOTHING REPEATED. REP #3,#0 with conditional JMP on pass 7: 7 1 0 (1399-1413; hub and LUT the same): the REP ran seven passes; the six not-taken (cancelled) conditional JMPs did not end it, the seventh, taken, did. JMP inside REP #3,#5: 1 1 1 (1444-1458): CANCELS. SKIP $148 across REP #2,#4: 3 2 1 (cog 1489-1493, hub 1504-1508): bits consumed per instruction encountered (REP b0, A b1, B b2, A b3 skipped, B b4, A b5, B b6 skipped, A b7, B b8 skipped, C b9): A 3, B 2, C 1: AS ENCOUNTERED. SKIP #1 inside REP #3,#4: 0 4 1 (1534-1548): the SKIP applied on each pass.
SKIPF $148 across REP #2,#4, cog: **4 3 2 0** (1519-1533), identical in 24 passes. Not one of the three models; see section 3.

### F SKIPF patterns (lines 1189-1368, 2069-2093)
Cog SKIP dt 28 = 26 for all five patterns; masks 4,095, 3,905, 4,010, 3,075, 1,365 = `!pattern & $FFF` for 0, `$BE`, `$55`, `$3FC`, `$AAA`. Cog SKIPF dt 28, 16, 22, 14, 16 = 26, 14, 20, 12, 14 with the same masks. My own count from SD:856 and SD:876-881 (skipped instructions in cog/LUT are stepped over for free; the first-instruction skip and the 8th in a row are cancelled instead, 2 clocks each): pattern 0: SKIPF 2 + 12 x 2 = 26; `$BE` (six stepped over, none cancelled) 2 + 6 x 2 = 14; `$55` (four skipped, the first cancelled) 2 + 8 x 2 + 2 = 20; `$3FC` (eight in a row, the 8th cancelled) 2 + 4 x 2 + 2 = 12; `$AAA` (six stepped over) 2 + 12 = 14. The measured costs equal these five predictions. Hub SKIP and hub SKIPF dt 28 = 26 in all 8 passes and 3 repeats for every pattern, masks equal to cog SKIP's: AS SKIP. Site read-back (f2 -43,849,679 for SKIP, -43,849,678 for SKIPF) shows each case ran its own instruction.

### F call forms (lines 1564-1878, 2120-2155)
Inline control: sub 16, main 15, marker 0 for SKIP, SKIPF, EXECF. CALL control: 48, 13. Pattern %1001 (bits 0 and 3): slot after the site (bit 0) skipped, the call executed, the instruction after the return (bit 2) executed, the following (bit 3) skipped: suspended = the subroutine's two ADDs both run (16 + 32 = 48) and main loses only the bit-3 ADD (1 + 4 + 8 = 13); not suspended = the subroutine's second ADD takes bit 3 (16) and main runs all four (15). CALL, CALLPA, CALLPB: 48, 13 under all three initiators. CALLA, CALLB, CALLD PA: 16, 15 under all three. Depth in GETBRK D WC: D[31:28] = 0 in all (D = `$0800_000C` under SKIP, `$0000_000C` under SKIPF and EXECF; D[27] = 1 only in SKIP mode, as SD:2563 says). Verdicts agree.

## 3. RIG FAIL diagnoses and the two OTHER readings

**RIG FAIL: none printed, none warranted.** Every control and ruler passed (summary lines 1879-1884, 1904-1912, S controls lines 604-657 and 712-765, F controls 964-1143). No verdict is gated; all stand independently.

The brief treats a reading outside the pre-registered set as a rig defect to diagnose. Two readings printed OTHER. "OTHER" is itself a pre-registered class, and each has an explanation of what the rig assumed and what the raw values show.

**3a. I6 "CT1 during WAITX": OTHER.** The rig assumed HELD: IRET1 on the first instruction after the WAITX (`i_wct_a`, 348), h = 4. `hold1` accepts only `[aA, aA + 1)` for the CT1 forms (source line 1953: `cga(@i_wct_a, @ov_i) + 1`) but four ADDs for TRGINT1 before WAITX (`i_wtg_z`, line 1962). Raw: IRET1 = 349 = `i_wct_a` + 1 in all 24 passes, ISR count 1, h = 6 (line 569-571: f1 212, f2 1, f3 349; control 206). The ISR ran once, after the wait ended and one instruction later than the TRGINT1 form, so the interrupt was held, not lost, and not taken inside the wait. This matches the pre-registered note (run-sheet-notes.md line 34: IRET1 one instruction past the block end is "taken one instruction late"). The defect, if any, is in the rig's accept window, not its premise. **Optional minimal fix:** source line 1953 `cga(@i_wct_a, @ov_i) + 1` -> `cga(@i_wct_a, @ov_i) + 2` (and the same change at line 1940 is not needed: the REP form read h = 4 at `aA`). The program would then print HELD TO THE END and print the place (the "IRET1's place after the block" line 1979-style: 1 1) and h = 6; leaving it OTHER is also faithful, since the CT1 forms "cannot tell held from raised again by a flag that stays set". **Mechanism unexplained.** Candidates, untested: (a) an event that arrives while a WAITx stalls the cog is latched only when the stall ends, costing an instruction (TRGINT1, executed before the WAITX, is already latched); (b) the pending request is lost at the stall and re-formed from the level CT1 flag (I3) after it. The CT1 form cannot separate them; the TRGINT1 case shows an interrupt latched before the WAITX is taken at once after it.

**3b. F "cog SKIPF across REP": OTHER (4, 3, 2, 0).** The rig assumed three models (AS ENCOUNTERED 3 2 1; BY ADDRESS 4 4 0; LOST AT THE REP 4 4 1). Raw (1519-1533): A 4, B 3, C 2, stable across 24 passes. The controls this case needs (nest controls, cog SKIP controls, SKIP across REP = 3 2 1) all passed, and the SKIPF case differs from the SKIP case only in its site (`f_srf` against `f_sr`, source lines 3962-3968), so this is not a rig fault. SD:885 says SKIPF would only work with REP "if all SKIPF patterns resulted in the same instruction counts", and this pattern does not, so a count that matches none of the three models is a reading, not an error. I could not derive the (4, 3, 2) split from any simple model (a model that counts executed instructions only, or one that loops when the PC passes the block end, did not reproduce A 4 with a skip bit at A's second encounter). **Unexplained.** Not minimally fixable in this program; a follow-up that records which instruction ran on each pass (one distinct register per pass) would separate the models.

**Cosmetic print defect (not a rig fault).** `f_nest` prints "(EF-121 in cog)" on the hub and LUT lines (source line 2508), so the hub and LUT verdicts read as if measured in cog. Fix: drop the parenthesis from the shared string, or pass it only for m = 0.

## 4. Draft EF records

Common to all records: Rev C P2, 200 MHz (`_clkfreq` 200_000_000 from the 20 MHz crystal), bare board with nothing attached (no pin touched), `pnut-ts` v1.55.10 `-d`, `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb` (matches a fresh compile). Log `debug_261112-134433`, 2026-11-12, PNut-Term-TS v1.1.1. Every case ran in 3 fresh worker cogs x 8 passes (pass k = a hub read, then `WAITX k`, k = 0..7, so the cog's place in the hub rotation sweeps); every repeat and pass agreed unless a record says otherwise. Source for all: `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2`. Intervals are `GETCT` to `GETCT` less the 2-clock BASE (EF-035).

### EF-NNN (A) · In hub execution, 64 additional straight-line `NOP`s or `ADD acc,#1` cost 128 clocks in every one of eight hub phases, 2 clocks per instruction, and a 32-instruction run costs exactly 64 — `CONFIRMED`
*KB:* `language/pasm2/hubexec.yaml` (notes: "Not documented - the clocks per sequential instruction in hub execution as a general rule"); `language/pasm2/concepts/execution_modes.yaml`; `language/pasm2/concepts/cog_hub_execution.yaml`; `architecture/cog.yaml`; `architecture/fifo.yaml`; `language/spin2/constructs/inline_pasm.yaml`; `language/spin2/integration/spin2-pasm2-integration.yaml`; `guides/pasm2-getting-started.yaml`; VO-J-064 (arm H, H1).
*Kind:* characterization
*Relation to the documents:* agrees with the instruction table's hub column "same" for NOP and ADD (CSV:25, CSV:34); silent on a general rule (hubexec.yaml records "Not documented"); the measured rule is stated for these two instructions only.
*Applicability:* Rev C P2, 200 MHz, `pnut-ts` v1.55.10 `-d`, `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`.
*Coverage:* 32 and 96 `NOP`s and 32 and 96 `ADD acc,#1` in hub, eight hub phases; cog and LUT 32/96 NOP sleds as controls. **not tested:** other instructions, runs outside 32..96, other cogs loading the hub, a streamer or FIFO client active, a branch into the run at other alignments.
*Controls:* cog and LUT sleds cost 64 and 192 flat (lines 88-99); GETCT pair 2; hub NOP NOP 4.
*Support:* single run, 24 passes per case, all equal.
*Verdicts:* execution completed · observation 128 per 64 instructions in every pass; start cost 0 · conformance satisfies the table's "same".
*Status:* accepted
*How proven:* the program's arm H1; log `debug_261112-134433`.
*Result:* dt (BASE 2 included), every pass and repeat: hub 32 NOPs 66, 96 NOPs 194; hub 32 ADDs 66, 96 ADDs 194 (lines 100-111); printed "64 more instructions lowest, highest; start cost lowest, highest 128 128 0 0" (lines 1889, 1891).

### EF-NNN (B) · A `REP` over one or four `NOP`s executed from hub costs, per extra iteration, the same as the same body as a `DJNZ` loop: 16 clocks for a one-`NOP` body and 24 for a four-`NOP` body, so the hidden jump costs 14 and 16 clocks — `CONFIRMED`
*KB:* `language/pasm2/hubexec.yaml` ("Not documented: the cost of the hidden jump"); `language/pasm2/concepts/execution_modes.yaml`; `language/pasm2/concepts/cog_hub_execution.yaml`; `language/pasm2/concepts/rep_instruction.yaml`; `language/pasm2/rep.yaml`; `language/pasm2/idioms/loop-control.yaml`; `language/pasm2/djnz.yaml`; VO-J-064 (H2).
*Kind:* characterization
*Relation to the documents:* silent on the cost (SD:773 says only "a hidden jump to get back to the top"); agrees that it is a jump-like cost; CSV:193 gives a taken hub `DJNZ` "2 or 13...20"; the 14 and 16 measured here lie inside that range. The cog form has no cost (SD:755 "without branching delays"): cog REP 8 -> 16 iterations adds 16 and 128 clocks (2 per `NOP`).
*Applicability:* as the common block.
*Coverage:* `REP #1,#8`/`#16` over one `NOP` and `REP #4,#8`/`#16` over four `NOP`s, and `DJNZ` loops of the same bodies, in hub at the program's two paired routine addresses (equal modulo 32 bytes), eight hub phases; cog REP as controls. **not tested:** other bodies, lengths other than 1 and 4, counts other than 8 and 16, other alignments, `REP` with a register count or count 0, the first iteration's cost.
*Controls:* cog REP costs 18, 34, 66, 130 flat (lines 112-123); hub `DJNZ` loops give `dd` per pass.
*Support:* single run, 24 passes per case.
*Verdicts:* execution completed · observation REP difference = DJNZ difference in all 16 (case, pass) cells · conformance not applicable.
*Status:* accepted
*How proven:* arm H2.
*Result:* 8 more iterations: hub REP 1 x 16 less 1 x 8 = 128 and hub DJNZ 1 x 16 less 1 x 8 = 128 in every pass; REP 4 and DJNZ 4 = 192 in every pass; J = 128 - 16 = 112 and 192 - 64 = 128 (lines 1893-1898). Totals dt: hub REP 1 x 8 115 122 121 120 119 118 117 116; hub DJNZ 1 x 8 123 122 121 120 119 118 117 124; hub REP 4 x 16 369 368 367 374 373 372 371 370; hub DJNZ 4 x 16 369 376 375 374 373 372 371 370.

### EF-NNN (C) · `JMP #\` from hub code to a cog or LUT target takes 4 clocks in every hub phase, as from cog; hub to hub takes 13..20 — `CONFIRMED`
*KB:* `language/pasm2/concepts/branch_addressing.yaml`; `language/pasm2/jmp.yaml`; `language/pasm2/concepts/cog_hub_execution.yaml`; `language/pasm2/hubexec.yaml`; VO-J-064 (H3).
*Kind:* characterization
*Relation to the documents:* agrees with CSV:402 (JMP 4 cog/LUT, 13...20 hub) for the cog target; the table's hub column "13...20" is the hub-to-hub figure, and the hub-to-cog figure is the cog one (SD:743 gives hub-to-cog as always absolute; no clock count).
*Applicability:* as the common block.
*Coverage:* `JMP #\` to a `GETCT` target: cog-to-cog, cog-to-LUT, hub-to-cog, hub-to-LUT (flat), hub-to-hub (context). **not tested:** relative forms, other source or target addresses, conditional jumps.
*Controls:* cog-to-cog and cog-to-LUT flat (lines 148-153).
*Support:* single run, 24 passes per case.
*Verdicts:* execution completed · observation 4 and 4 flat; 13..20 over the phases · conformance satisfies.
*Status:* accepted
*How proven:* arm H3.
*Result:* dt 6 in all 8 passes for cog to cog, cog to LUT, hub to cog, hub to LUT (lines 148-159); hub to hub 17 16 15 22 21 20 19 18 (line 160), "13 20" (line 1901).

### EF-NNN (D) · A `TRGINT1` interrupt branch taken one instruction after the trigger costs 4 clocks to a cog ISR and 13..20 to a hub ISR, the same as an explicit `CALLD reg,reg WCZ` to the same place, whether the main code runs from cog or from hub — `CONFIRMED`
*KB:* `architecture/interrupts.yaml` (lines 75, 475-476, 485-486, 497: "Not documented: a clock count for the interrupt branch"); `language/pasm2/trgint1.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml` (lines 268-269); `architecture/event_system.yaml` (lines 54-55, 532); `language/pasm2/reti1.yaml`; VO-J-061.
*Kind:* characterization
*Relation to the documents:* the clock count is silent (interrupts.yaml:475-476 "Not documented"); agrees with SD:2359 that the branch is an inserted `CALLD IRETx,IJMPx WCZ` and with CSV:181 (CALLD 4 cog/LUT, 13...20 hub).
*Applicability:* as the common block. **Premise:** `TRGINT1` costs under ALLOWI what its STALLI ruler measured (2); supported, not isolated (section 0).
*Coverage:* INT1 by `TRGINT1`, 16 `ADD acc,#1` after it; main code in cog and in hub (ADD 2 clocks, EF-A), ISR in cog and in hub; one `TRGINT1`, one ISR. **not tested:** INT2/INT3, an ISR in LUT, other trigger sources here (see EF-E), TRGINT1 immediately before a multi-clock instruction other than WAITX, an ISR's return time.
*Controls:* explicit `CALLD reg,reg WCZ` to the ISR's first instruction (self-calibrated; no interrupt); rulers: 32 cog ADDs 64, TRGINT1 under STALLI 2 cog and hub, ADDCT1 2.
*Support:* single run, 24 passes per placement.
*Verdicts:* execution completed · observation branch = explicit CALLD's lowest and highest · conformance satisfies.
*Status:* accepted
*How proven:* arm I1.
*Result:* ADDs before the branch k = 1 in every pass. TRGINT1 start to ISR first instruction: 8 8 (cog ISR, main in cog and hub), 17..24 (hub ISR, both mains). Branch B = (g - t0 - 2) - 2 - 2k: 4 (cog ISR), 13..20 (hub ISR, every value once in the eight phases). Explicit CALLD Bx: 4 (cog and hub main to cog), 13..20 (to hub). Lines 1913-1936; raw f1 (g - t0): cog main cog ISR 10 x 8 (236); hub ISR cog main 20 19 26 25 24 23 22 21 (272); explicit CALLD cog to hub 22 21 20 19 18 17 16 15 (200). IRET1 `$8A` = the 2nd ADD (line 238).

### EF-NNN (E) · A `CT1` event reaches a cog ISR 8 or 9 clocks after its target, with the branch costing the same 4 clocks as the `TRGINT1` branch, whether the main code runs from cog or hub — `CONFIRMED`
*KB:* `architecture/interrupts.yaml` (lines 475, 497); `architecture/event_system.yaml` (lines 56, 60, 527-532); `language/pasm2/concepts/event_interrupt_config.yaml`; `language/pasm2/addct1.yaml`; VO-J-061.
*Kind:* characterization
*Relation to the documents:* silent on a clock count (event_system.yaml:60 "Not documented as a clock count").
*Applicability:* as the common block.
*Coverage:* `ADDCT1` to D = 16..23 clocks after its `GETCT`, 32 ADDs, INT1 on CT-passed-CT1, ISR in cog, main in cog and in hub. **not tested:** CT2/CT3, other event sources, ISR in hub, D beyond 23, an event during a multi-clock instruction.
*Controls:* ADDCT1 ruler 2 (cog and hub), ADD ruler 64 per 32.
*Support:* single run, 24 passes per placement.
*Verdicts:* execution completed · observation L 8..9; B 4 in every pass · conformance not applicable.
*Status:* accepted
*How proven:* arm I2.
*Result:* L = g - target = 8 9 8 9 8 9 8 9 (D = 16..23); ADDs before the branch n = 8 9 9 10 10 11 11 12; B = 4 in all passes; "RANGE ... 8 9", "SAME BRANCH AS TRGINT1 ... 4" for both mains (lines 1937-1944; raw f1 24 26 26 28 28 30 30 32, f2 8 9 9 10 10 11 11 12, lines 317-318).

### EF-NNN (F) · A `POLLATN` that starts 2 clocks after a `COGATN`'s start sees the strobe and one that starts 1 clock after does not; the first instruction of an ISR on the attention event starts 8 or 9 clocks after the `COGATN`'s start — `CONFIRMED`
*KB:* `architecture/cog_attention.yaml` (lines 310, 315: "Not documented: the clocks from a COGATN to the receiving cog's flag being set"); `language/pasm2/cogatn.yaml`; `language/pasm2/pollatn.yaml`; `architecture/event_system.yaml`; VO-J-061.
*Kind:* characterization
*Relation to the documents:* silent (COGATN 2 clocks is documented; the latency to the receiver's flag is not).
*Applicability:* as the common block. **Assumption:** the sender's `GETCT` after `WAITCT2` reads its target + 4, as the receiver's does (f2 - f3 = 4 in every poll row); the sender's `GETCT` values are not in the log, so the two figures are re-derived under that assumption (section 2, I4).
*Coverage:* two cogs; one `COGATN` from a sender cog to the receiver 40 + pass clocks after an agreed `CT2` time (8 offsets); poll form 32 x (POLLATN WC, RCL) at 4 clocks a pair; ISR form INT1 on event 14 over 32 ADDs. **not tested:** more than two cogs, a strobe to several cogs, the self-`COGATN` interrupt (PA covers it), other offsets, an ISR in hub.
*Controls:* sled costs 128; exactly one poll sees the flag in every pass; none by the first poll.
*Support:* single run, 24 passes.
*Verdicts:* execution completed · observation EXACT 2; ISR 8..9 · conformance not applicable.
*Status:* accepted
*How proven:* arm I4.
*Result:* "I COGATN poll: latency bounds lower, upper; passes seen by the first poll 2 2 0" (line 1949); "COGATN to ISR lowest, highest ... 8 9 24 24" (line 1951); `a` single bit 20, 19, 18 (lines 353, 357, 361).

### EF-NNN (G) · The interrupt branch does not clear the attention flag (the ISR's `POLLATN` reads 1); `POLLINT` reads 1 in every ISR; and `POLLCT1` read twice with CT past CT1 reads 1 both times — `CONFIRMED`
*KB:* `architecture/interrupts.yaml` (line 450: "Not documented: whether an interrupt branch clears its source's event flag"); `architecture/event_system.yaml`; `language/pasm2/pollatn.yaml`; `language/pasm2/pollint.yaml`; `language/pasm2/pollct1.yaml`; `architecture/cog_attention.yaml`; VO-J-061.
*Kind:* characterization
*Relation to the documents:* silent on the branch and the ATN flag; agrees with SD:2130 (INT flag set whenever interrupt 1, 2 or 3 occurs) and with SD:2137's level definition for CT1 ("MSB of CT minus CT1 is 0"); the clear-by-the-branch question for the CT1 flag is not answerable from the second read (a level flag sets again).
*Applicability:* as the common block.
*Coverage:* ATN as the INT1 source (24 passes), CT1 as the INT1 source (48 passes), TRGINT1 (arm S); the control polls CT1 twice, INT1 off. **not tested:** other flags or sources, INT2/INT3, whether the flag clears later in the ISR, CT1 clear.
*Controls:* in the poll form a single `POLLATN` clears the flag and 20 or more later polls read 0, so a 1 in the ISR is the flag still set; CT1: first poll 1, second 1.
*Support:* single run.
*Verdicts:* execution completed · observation ATN 1 in 24 of 24; INT 1 in all; CT1 control 1, 1 · conformance satisfies SD:2130, SD:2137.
*Status:* accepted
*How proven:* arms I3, I4.
*Result:* "ATN flag: NOT CLEARED" (line 1953); f5 8,195 = `$2003` (bit 0 attention flag 1, bit 1 INT flag 1, acc 32 in the upper byte); "I flags: control first poll lowest, highest; second poll lowest, highest 1 1 1 1"; "CT1 ISR passes read, CT1 flag set in, INT flag set in 48 48 48" (lines 1945-1946); "INT flag: SET" (1948).

### EF-NNN (H) · A `CT1` interrupt branch is not taken between `SETQ` and the instruction after it, between `AUGS` and the instruction after it, between `ALTD` and its target, or between `GETCT ... WC` and the next `GETCT` — `CONFIRMED`
*KB:* `architecture/interrupts.yaml` (lines 488-495); `language/pasm2/setq.yaml`; `language/pasm2/augs.yaml`; `language/pasm2/altd.yaml`; `language/pasm2/getct.yaml`; `architecture/event_system.yaml`; `language/pasm2/concepts/special_registers.yaml`; VO-J-061.
*Kind:* conformance
*Relation to the documents:* agrees with SD:2349-2351 and the CSV shield column (CSV:337 SETQ, CSV:432 AUGS, CSV:141 ALTD, CSV:284 GETCT with WC).
*Applicability:* as the common block.
*Coverage:* CT1 event, INT1, ISR and sleds in cog RAM, eight event alignments D = 16..23, 16-pair sleds; plain `NOP` sled lands on both parities. **not tested:** main in hub, other sources, ISR in hub, in-flight state (not reachable: the branch never came inside a pair), `CRCNIB`/`SCA`/`SCAS`/`GETXACC`/`XORO32`/`XBYTE`, `AUGD`.
*Controls:* `NOP` sled: 12 even and 12 odd landings, 0 bad.
*Support:* single run; 24 passes per shield.
*Verdicts:* execution completed · observation 24 of 24 landings on pair boundaries per shield · conformance satisfies.
*Status:* accepted
*How proven:* arm I5.
*Result:* landing slot = IRET1 - sled base: NOP 8 9 9 10 10 11 11 12 (IRET1 153..157, line 384); SETQ 8 10 10 10 10 12 12 12 (402); AUGS (420) ALTD (438) GETCT WC (456) the same; ISR after the CT1 target: NOP 8 9 8 9 8 9 8 9; shielded 8 11 10 9 8 11 10 9. "DEFERS" x 4 (1959, 1964, 1969, 1974).

### EF-NNN (I) · An interrupt that arrives inside a `REP` block, in cog or in hub, is held to the end of the block, not lost: one ISR starts 4 clocks after the block's end with IRET1 at the first instruction after it — `CONFIRMED`
*KB:* `language/pasm2/rep.yaml` (lines 19-20); `language/pasm2/concepts/rep_instruction.yaml` (lines 11, 58, 66-67, 86, 199); `architecture/cog_state.yaml` (line 180); `language/pasm2/idioms/loop-control.yaml` (lines 76-77); `architecture/interrupts.yaml` (line 493); `language/pasm2/concepts/event_interrupt_config.yaml`; VO-J-061.
*Kind:* conformance
*Relation to the documents:* agrees with SD:2352 ("REP must not be executing or active ... before the interrupt branch can happen; ... any pending interrupt is allowed to branch"); the literal reading of SD:775 "Interrupts will be ignored during REP looping" (an interrupt during the REP is lost) is contradicted. The served YAML carries both sentences (rep.yaml:19 and :20).
*Applicability:* as the common block. **Premise:** TRGINT1 costs alike under STALLI (control) and ALLOWI (case); the 20-fold amplifier here supports it (section 0).
*Coverage:* `TRGINT1` x 20 inside `REP #2,#20` in cog and in hub; a CT1 target 30 clocks into `REP #1,#60` over `NOP`s (cog); ISR in cog; cog main. **not tested:** debug interrupt (the YAML says non-stallable debug interrupts too), hub CT1, INT2/INT3, other REP forms, an interrupt arriving at the REP's first or last iteration.
*Controls:* the same blocks with no branch possible (STALLI, or INT1 off): cog REP 82, CT1 REP 124, hub REP self-calibrated pass by pass; ISRs inside 0.
*Support:* single run, 24 passes per case.
*Verdicts:* execution completed · observation 24 of 24 held, 0 lost, 0 broke in · conformance agrees with SD:2352, violates the literal SD:775.
*Status:* accepted
*How proven:* arm I6.
*Result:* "passes held, lost, broke in, other 24 0 0 0"; "the ISR's start less the block's end ... 4 4 0 0" for cog TRGINT1, cog CT1, hub TRGINT1 (lines 1978-1979, 1983-1984, 1987-1988); IRET1 268 (`i_rtg_a`), 332 (`i_rct_a`), 15,428 (`hi_rtg_a`); ISR count 1 for the 20 triggers.

### EF-NNN (J) · An interrupt pending when a `WAITX #200` begins, or raised by a `CT1` target during it, is held until the wait ends: a `TRGINT1` before the `WAITX` branches 4 clocks after it, a `CT1` raised during it 6 clocks after, one instruction later — `CONFIRMED`
*KB:* `architecture/interrupts.yaml` (line 495: "WAITx stall"); `language/pasm2/waitx.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`; VO-J-061.
*Kind:* conformance (TRGINT1 form) / characterization (CT1 form)
*Relation to the documents:* agrees with SD:2354 ("The cog must not be stalled in any WAITx instruction"); silent on the extra instruction in the CT1 case.
*Applicability:* as the common block. **Premise** as EF-I (TRGINT1 forms).
*Coverage:* cog main, cog ISR, `WAITX #200`; TRGINT1 immediately before it (I1's k = 1, so the wait had begun before the branch could come); CT1 target 30 clocks into it. **not tested:** hub main, `WAITX` of other lengths, `WAITx` other than `WAITX`, `WAITSEx`/`WAITCT`/`WAITATN`, `WAITX` with the CT1 target before it.
*Controls:* ADDCT1 + `WAITX #200` 204; TRGINT1 + `WAITX #200` under STALLI 204, ISRs inside 0.
*Support:* single run, 24 passes each.
*Verdicts:* execution completed · observation TRGINT1: ISR once, h 4, IRET1 = first instruction after the wait; CT1: ISR once, h 6, IRET1 = the second · conformance satisfies SD:2354.
*Status:* accepted
*How proven:* arm I6.
*Result:* TRGINT1 before WAITX: f1 210, f3 374 (= `i_wtg_a`), f5 1, "HELD TO THE END" (lines 586-591, 1996-1998). CT1 during WAITX: f1 212, f2 1, f3 349 (= `i_wct_a` + 1), f5 1 (lines 568-573), "passes held, lost, broke in, other 0 0 0 24" (line 1992), verdict OTHER (1994). The CT1 form cannot separate a pending request from one re-raised by the level flag (EF-G); the mechanism of the extra instruction is not established.

### EF-NNN (K) · An INT1 branch starts the ISR with C and Z taken from IJMP1 bits 31 and 30, stores the main code's C, Z and the address of the next instruction in IRET1 as `{C, Z, 10'b0, PC[19:0]}` (a hub address when the main code runs from hub), and `RETI1` restores C and Z — `CONFIRMED`
*KB:* `architecture/interrupts.yaml` (registers IJMP1/IRET1, lines 152-162; automatic_state_save lines 63-72); `language/pasm2/concepts/event_interrupt_config.yaml`; `language/pasm2/reti1.yaml`; `language/pasm2/special-registers.yaml`; `architecture/debug_interrupt.yaml`; VO-J-061.
*Kind:* conformance
*Relation to the documents:* agrees with CSV:181 (CALLD writes `{C, Z, 10'b0, PC[19:0]}`, C = S[31], Z = S[30]), SD:2294 and SD:2359; the sources are silent on whether the PC takes S[19:0] only, and the ISR was reached with IJMP1 bit 30 or 31 set, so those bits did not disturb the branch.
*Applicability:* as the common block.
*Coverage:* TRGINT1, INT1, ISR in cog; main code in cog and in hub; variant A (main C 1, Z 0, IJMP1 bit 30) and B (main C 0, Z 1, IJMP1 bit 31); 8 passes x 3 repeats each. **not tested:** INT2/INT3, hub ISR, IJMP1 with both bits set, bits above 19 of the PC field set in IJMP1.
*Controls:* NOP-at-the-site controls with each variant's flags read every value the main code set, C and Z included (lines 604-657, 712-765).
*Support:* single run, 24 passes per variant.
*Verdicts:* execution completed · observation entry C,Z = IJMP1; IRET1 C,Z = main's; bits 29..20 0; PC = next ADD; after C,Z = main's · conformance satisfies.
*Status:* accepted
*How proven:* arm S.
*Result:* variant A cog main: entry C 0, Z 1; IRET1 `$8000_0096`; after C 1, Z 0. Variant B: entry C 1, Z 0; IRET1 `$4000_0096`; after C 0, Z 1 (lines 664-665, 691-692). Hub main IRET1 `$8000_3CA0`, `$4000_3CA0`. Verdicts at lines 2001-2005, 2017-2021.

### EF-NNN (L) · The INT1 branch and `RETI1` save and restore nothing but C, Z and PC: Q, PA, PB, PTRA, PTRB, a cog register and the 8-level stack are shared with the ISR and keep its changes, the branch pushes nothing, the FIFO read position is shared, and a `QMUL` started before the branch returns its product after `RETI1` — `CONFIRMED`
*KB:* `architecture/interrupts.yaml` (line 68 "Not documented: any other automatic save of registers (PA, PB, PTRA, PTRB or general registers)", 450-458); `language/pasm2/concepts/event_interrupt_config.yaml` (lines 182-188, 279); `architecture/cog_state.yaml`; `language/pasm2/concepts/special_registers.yaml` (Q); `language/pasm2/muxq.yaml`; `architecture/fifo.yaml`; `architecture/cordic.yaml`; VO-J-061.
*Kind:* characterization
*Relation to the documents:* silent beyond "C/Z flags and return address" (interrupts.yaml says "Not documented: any other automatic save"); consistent with SD:2359 (an inserted `CALLD`, which saves only C, Z and PC).
*Applicability:* as the common block.
*Coverage:* TRGINT1, INT1, ISR in cog; main in cog (FIFO items) and in hub (FIFO not measured); items: Q (`SETQ` then `MUXQ`), PA, PB, PTRA, PTRB, one cog register, the hardware stack (main pushes three, the ISR pops one and pushes it back and pushes one more), the FIFO (`RDFAST`, two `RFLONG`, the ISR reads one), a `QMUL` issued a few instructions before the trigger, the INT flag. **not tested:** INT2/INT3, an ISR that issues CORDIC or FIFO operations of its own, nested interrupts, the debug interrupt, an interrupt landing at any other instruction boundary, hub-main FIFO.
*Controls:* NOP at the site: every item read the main code's value back (both flag variants).
*Support:* single run, 24 passes per variant and memory.
*Verdicts:* execution completed · observation each ISR value stayed; the ISR saw each main value first · conformance not applicable.
*Status:* accepted
*How proven:* arm S.
*Result:* ISR saw Q `$5A5A_0001`, PA `$A5A5_0002`, PB `$5A5A_0003`, PTRA `$0003_4561`, PTRB `$0006_789A`, register `$C0DE_0007`, stack top `$6000_0003`; main saw after RETI1 Q `$0000_01A5`, PA `$1111_0002`, PB `$2222_0003`, PTRA `$0001_1111`, PTRB `$0002_2222`, register `$15A0_0007`; stack pops `$6000_0004 $6000_0003 $6000_0002 $6000_0001` (4 pops to the guard); FIFO ISR read `$F1F0_0002`, main after `$F1F0_0003`; GETQX `$04FE_D79D`, QMT 0; INT flag 1 (lines 664-665; verdicts 2006-2016, 2022-2032).

### EF-NNN (M) · A skip pattern in force when an INT1 branch lands resumes after `RETI1` at the slots it would have skipped, and the ISR runs unskipped, for `SKIP` and `SKIPF` in cog and in hub — `CONFIRMED`
*KB:* `language/pasm2/concepts/instruction_skipping.yaml` (lines 18, 120-122, 185); `language/pasm2/concepts/skipf_branching.yaml` (lines 68-70); `language/pasm2/skip.yaml`; `language/pasm2/skipf.yaml`; `language/pasm2/getbrk.yaml`; `architecture/interrupts.yaml`; VO-J-061.
*Kind:* conformance
*Relation to the documents:* agrees with SD:791 ("an interrupt service routine will execute normally during a skipping sequence, with the skipping sequence resuming upon its completion") and with SD:780 read as "the ISR's own instructions are not skipped".
*Applicability:* as the common block.
*Coverage:* pattern `$3406` over 16 `BITH` slots (slots 1, 2, 10, 12, 13 skipped), TRGINT1 at slot 3, landing at slot 5, ISR in cog; `SKIP` and `SKIPF`, cog and hub bodies. **not tested:** other patterns or landing slots, `EXECF`/`XBYTE`, an ISR containing calls, an ISR in hub, a landing between skipped slots.
*Controls:* NOP at slot 3: mask `$CBF1`, no ISR.
*Support:* single run, 24 passes per case.
*Verdicts:* execution completed · observation mask `$CBF1` (not `$FFF1`); ISR markers 15 · conformance satisfies SD:791.
*Status:* accepted
*How proven:* arm S skip.
*Result:* "S skip: control mask, its ISR markers; GETBRK WZ in the ISR lowest, highest 52_209 0 416 416"; "passes resume, lost, ISR skipped, not separable 24 0 0 0" x 4 (lines 2033-2044). IRET1 257 (cog), 15,576 (hub): slot 5. `GETBRK D WZ` in the ISR = 416 = `$3406 >> 5`.

### EF-NNN (N) · A `REP` block that contains a second `REP` runs the inner one and drops the outer in hub and in LUT as in cog, also when the inner block ends on the outer's last instruction and when the inner block is one instruction — `CONFIRMED`
*KB:* `language/pasm2/rep.yaml`; `language/pasm2/concepts/rep_instruction.yaml`; `architecture/cog_state.yaml`; VO-J-068.
*Kind:* characterization (extends EF-121)
*Relation to the documents:* silent (SD:753-775 describe one REP at a time).
*Applicability:* as the common block.
*Coverage:* EF-121's block in cog, hub and LUT; plus (outer `REP #4,#5`, inner `REP #2,#3` ending on the outer's last instruction) and (inner `REP #1,#3`). **not tested:** nesting deeper than two, a count 0, other counts, the inner REP in the outer's first instruction.
*Controls:* outer only 5 5 5 5 and inner only 1 3 3 1 in all three memories.
*Support:* single run, 24 passes per case.
*Verdicts:* execution completed · observation both = inner only · conformance not applicable.
*Status:* accepted
*How proven:* arm F1.
*Result:* both 1 3 3 1 (cog, hub, LUT: lines 2047, 2055, 2063); ends on outer's last 1 3 3 1; one-instruction inner 1 3 1 1 (2049-2052, 2057-2060, 2065-2068).

### EF-NNN (O) · `REP #0,#5` repeats nothing; `REP #3,#0` repeats until a taken `JMP` leaves it, and a conditional `JMP` that is not taken does not end it; a `JMP` to the next instruction inside a `REP` ends the `REP`; in cog, hub and LUT as listed — `CONFIRMED`
*KB:* `language/pasm2/rep.yaml`; `language/pasm2/concepts/rep_instruction.yaml`; `language/pasm2/idioms/loop-control.yaml`; `architecture/cog_state.yaml`; VO-J-068.
*Kind:* conformance
*Relation to the documents:* agrees with SD:759 (D = 0 repeats nothing; S = 0 repeats indefinitely) and SD:775 ("Any branch within the repeating instruction block will cancel REP activity").
*Applicability:* as the common block.
*Coverage:* `REP #0,#5` in cog and hub; `REP #3,#0` over (ADD, CMP, `IF_Z JMP`) left on the 7th pass in cog, hub, LUT; `JMP` to the next instruction inside `REP #3,#5` in cog, hub, LUT. **not tested:** `REP #0,#0`, a register count, a `CALL`/`RET` or a skip inside, an interrupt inside (EF-I).
*Controls:* none beyond the program's own gates (nested-REP controls must pass).
*Support:* single run, 24 passes per case.
*Verdicts:* execution completed · observation `REP #0,#5` 1 1; `REP #3,#0` 7 1 0; JMP in REP 1 1 1 · conformance satisfies.
*Status:* accepted
*How proven:* arm F2.
*Result:* lines 2094-2109 and raw 1369-1383, 1399-1413, 1444-1458 (JMP inside REP f1 1, f2 1, f3 1).

### EF-NNN (P) · A `SKIP` pattern started before a `REP #2,#4` is consumed one bit per instruction encountered, in cog and in hub, and a `SKIP #1` inside the block applies on every pass; `SKIPF` before the same `REP` leaves counts 4, 3, 2 in cog — `CONFIRMED`
*KB:* `language/pasm2/concepts/instruction_skipping.yaml`; `language/pasm2/concepts/skipf_branching.yaml`; `language/pasm2/rep.yaml`; `language/pasm2/skip.yaml`; `language/pasm2/skipf.yaml`; VO-J-068.
*Kind:* characterization
*Relation to the documents:* agrees with SD:883 ("SKIP is fully compatible with REP, since SKIP only cancels instructions") for SKIP; for SKIPF, SD:885 says it "would only work with REP if all SKIPF patterns resulted in the same instruction counts"; the measured counts match none of the three models in the design.
*Applicability:* as the common block.
*Coverage:* `SKIP $148` before `REP #2,#4` over three ADDs (A, B in the block, C after) in cog and hub; the same with `SKIPF` in cog; `SKIP #1` inside `REP #3,#4` in cog and hub. **not tested:** `SKIPF` across REP in hub or LUT, other patterns, other REP shapes. The SKIPF counts are an observation; no mechanism is claimed.
*Controls:* nested-REP and SKIP controls gate.
*Support:* single run, 24 passes per case.
*Verdicts:* execution completed · observation SKIP 3 2 1, SKIPF 4 3 2, SKIP inside 0 4 1 · conformance SKIP satisfies SD:883; SKIPF not applicable.
*Status:* accepted
*How proven:* arm F3.
*Result:* A, B, C: cog SKIP 3 2 1 (line 2110), hub SKIP 3 2 1 (2112), cog SKIPF 4 3 2 0 (2114, packed `$0002_0304`), cog SKIP inside REP 0 4 1 (2116), hub 0 4 1 (2118).

### EF-NNN (Q) · Under `SKIP`, `SKIPF` and `EXECF` with pattern `%1001`, a not-skipped `CALL`, `CALLPA` or `CALLPB` suspends the pattern for its subroutine and `CALLA`, `CALLB` and `CALLD PA` do not — `CONFIRMED`
*KB:* `language/pasm2/concepts/instruction_skipping.yaml` (lines 84-85, 91); `language/pasm2/concepts/skipf_branching.yaml` (lines 73-74, 112); `language/pasm2/skip.yaml`; `language/pasm2/skipf.yaml`; `language/pasm2/execf.yaml`; `language/pasm2/getbrk.yaml`; `language/pasm2/call.yaml`; `language/pasm2/calla.yaml`; `language/pasm2/callb.yaml`; `language/pasm2/callpa.yaml`; `language/pasm2/callpb.yaml`; `language/pasm2/calld.yaml`; VO-J-068.
*Kind:* conformance (CALL, CALLPA, CALLPB) / characterization (CALLA, CALLB, CALLD PA)
*Relation to the documents:* agrees with SD:791, which names only CALL, CALLPA, CALLPB; extends EF-109 (CALLA, CALLB, CALLD PA under SKIP, pattern `%101`) to SKIPF and EXECF, to pattern `%1001`, and to `CALLPA`/`CALLPB`.
*Applicability:* as the common block.
*Coverage:* cog execution; absolute forms (`CALL #\`, `CALLA #\`, `CALLB #\`, `CALLD PA,#\`), `CALLPA`/`CALLPB` with a register target; one call per pattern; each form under the three initiators. **not tested:** hub or LUT execution, relative call forms, a second call in the subroutine, other patterns, other CALLD registers.
*Controls:* inline (no call) sub 16, main 15 and CALL sub 48, main 13, marker 0, for each initiator.
*Support:* single run, 24 passes per case.
*Verdicts:* execution completed · observation 48 13 for CALL, CALLPA, CALLPB; 16 15 for CALLA, CALLB, CALLD · conformance satisfies SD:791.
*Status:* accepted
*How proven:* arm F4.
*Result:* lines 2120-2155; depth D[31:28] 0 in all; D `$0800_000C` (SKIP), `$0000_000C` (SKIPF, EXECF), D[27] = SKIP mode (SD:2563).

### EF-NNN (R) · `SKIPF` costs 26, 14, 20, 12 and 14 clocks in cog under five 12-slot patterns and `SKIP` 26 in cog and hub; `SKIPF` in hub follows its pattern exactly like hub `SKIP` at 26 clocks for every pattern — `CONFIRMED`
*KB:* `language/pasm2/skipf.yaml` (lines 18-20: "Not documented: SKIPF in hub execution under other patterns"); `language/pasm2/skip.yaml`; `language/pasm2/execf.yaml`; `language/pasm2/concepts/skipf_branching.yaml`; `language/pasm2/concepts/instruction_skipping.yaml`; VO-J-068.
*Kind:* conformance
*Relation to the documents:* agrees with SD:856 ("If SKIPF is used in hub exec, it will revert to SKIP behavior") and SD:876-881 (the first-instruction skip and the 8th skip in a row are cancelled, 2 clocks each) and with EF-122; CSV:350 gives `ILLEGAL` for SKIPF in hub execution, yet it ran and followed the pattern.
*Applicability:* as the common block.
*Coverage:* 12 `BITH` after the site; patterns 0, `%1011_1110`, `%0101_0101` (first skipped), `%11_1111_1100` (8 in a row), `%1010_1010_1010`; `SKIP` and `SKIPF`, cog and hub; hub placement in 8 phases. **not tested:** `EXECF` timing, LUT execution, other lengths, more than 12 slots.
*Controls:* cog `SKIP` leaves mask `!pattern & $FFF` and costs 26 for every pattern; hub `SKIP` stable; site read-back shows each case's instruction.
*Support:* single run, 24 passes per case.
*Verdicts:* execution completed · observation cog SKIPF equals the five costs derived from SD; hub SKIPF = hub SKIP · conformance satisfies.
*Status:* accepted
*How proven:* arm F5.
*Result:* masks 4,095 / 3,905 / 4,010 / 3,075 / 1,365 for cog SKIP, cog SKIPF, hub SKIP, hub SKIPF alike; cog SKIP 26 for all; cog SKIPF 26 14 20 12 14; hub SKIP and SKIPF 26 26 (lowest, highest) for every pattern (lines 2069-2093).

### EF-NNN (S) · `TRGINT1` under `STALLI` costs 2 clocks and is held in hub execution as in cog — `CONFIRMED`
*KB:* `language/pasm2/trgint1.yaml`; `language/pasm2/stalli.yaml`; `language/pasm2/allowi.yaml`; VO-J-061.
*Kind:* conformance (extends EF-112 to hub)
*Relation to the documents:* agrees with EF-112 and SD:2272; CSV:328 gives 2 for every mode.
*Applicability:* as the common block.
*Coverage:* one `TRGINT1` under `STALLI`, main in cog and in hub, `ALLOWI` then four NOPs. **not tested:** INT2/INT3, more than one trigger.
*Controls:* `STALLI` and `ALLOWI` each run once in the set-up so costs match.
*Support:* single run, 24 passes per placement.
*Verdicts:* execution completed · observation 0 ISRs inside the interval, 1 after `ALLOWI`; cost 2 · conformance satisfies.
*Status:* accepted
*How proven:* arm I rulers.
*Result:* dt 4 (cost 2); f5 0 inside; f4 1 after (lines 64-87; summary 1904-1907, 1910, 1912).

## 5. Finding candidates

(a) **Served statements a result contradicts or sharpens:**
- `deliverables/ai/P2/language/pasm2/rep.yaml:19` "Interrupts are ignored during REP looping. A REP block is automatically shielded from interrupts, including non-stallable debug interrupts" and the same sentence at `language/pasm2/concepts/rep_instruction.yaml:58,66,86`, `:199` ("Interrupts, including non-stallable debug interrupts, are ignored during REP looping"), `:11`, `architecture/cog_state.yaml:180` ("consumed_by: The repeating block. Interrupts are ignored during REP looping.") and `language/pasm2/idioms/loop-control.yaml:76-77`. Read literally ("ignored" = lost) this is contradicted: 20 TRGINT1 and a CT1 event inside a REP gave one ISR, 4 clocks after the REP ended (EF-I). `rep.yaml:20` and `rep_instruction.yaml:67` ("any pending interrupt is allowed to branch") agree with the measurement. A finding to resolve in the same pass: say "held until the REP ends" and cite the entry; the debug-interrupt part is not measured.
- `deliverables/ai/P2/language/pasm2/hubexec.yaml:31` ("Not documented: the cost of the hidden jump") and `language/pasm2/concepts/execution_modes.yaml:68`: now answerable (EF-B).

(b) **"Not documented" lines this run answers (not contradictions; candidates to update on release):** `architecture/interrupts.yaml:68` (automatic save: EF-L), `:75`, `:475-476`, `:485-486`, `:497` (branch clock count: EF-D; the return times are not measured here), `:450` (flag cleared by the branch: ATN not cleared, CT1 not separable: EF-G); `language/pasm2/concepts/event_interrupt_config.yaml:188,268-269,279`; `architecture/event_system.yaml:54-55,60,527-532`; `architecture/cog_attention.yaml:64,310-315` (EF-F; the branch part EF-D/E); `language/pasm2/concepts/instruction_skipping.yaml:85` ("Not documented for these three forms: SKIPF, hub execution, ..."): SKIPF and EXECF now measured, hub execution still not; `language/pasm2/concepts/skipf_branching.yaml:74`; `language/pasm2/skipf.yaml:20` ("SKIPF in hub execution under other patterns": EF-R).

(c) **Rig findings (records, not defects):** the sender's GETCT values (`ats`) are not printed, so the COGATN figures (EF-F) are re-derived under one stated assumption; printing `s` per pass at source lines 1703 and 1742 would let the ledger cite them. The QMUL "in flight" and FIFO-pointer items are weaker than their names (section 2, S).

## 6. Supersession and agreement notes

- **EF-035** (BASE 2): reproduced in cog, hub and LUT (lines 28-30, 40-42, 49-51).
- **EF-109** (CALLA/CALLB/CALLD PA do not suspend SKIP %101; CALL does): agrees, and extends: the same split under pattern `%1001`, under SKIPF and EXECF, with CALLPA and CALLPB suspending as CALL does (EF-Q). EF-109's limits ("SKIPF, CALLPA/CALLPB ... not run") are now closed; hub and LUT execution are still open. No supersession.
- **EF-112** (TRGINT1 held under STALLI): agrees in cog and extends to hub (EF-S).
- **EF-117** (empty GETQX 2 clocks, QMT): not exercised (the S arm's GETQX is a pending read with QMT clear).
- **EF-121** (nested REP, cog): agrees and extends to hub and LUT and to the two edge forms EF-121 listed as not measured (EF-N).
- **EF-122** (hub SKIPF reverts to SKIP, 22 clocks, pattern `%1011_1110`): agrees (26 clocks here, a different body: 12 `BITH`s) and extends to four more patterns, including a first-instruction skip and eight in a row (EF-R). EF-122's "pattern 0 ... not measured" is closed.
- **EF-108, EF-123, EF-033** (SETQ/AUGS survive a cancelled instruction): neither agree nor conflict; the I5 deferral result is the branch's behaviour at a prefix, not a cancelled instruction.
- The CSV hub column for `CALLD`, `RETI1` and `JMP` ("13...20") is reproduced for the hub-ISR branch and the hub-to-hub `JMP` (EF-C, EF-D).
- No existing entry is superseded by these results.

## 7. Not checked and unexplained

- The COGATN latencies rest on an assumption about the sender's GETCT (section 2, I4); `ats` is not in the log.
- I ran nothing on a board and no script; every figure was derived by hand from printed values.
- Unexplained: the CT1-in-WAITX extra instruction (section 3a); the (4, 3, 2) counts of SKIPF across REP (section 3b).
- Not measured by design (the program says so): debug-interrupt entry, self-COGATN interrupt (PA), INT2/INT3, hub-main FIFO and FIFO pointer, a CT1 ISR in hub, hub-main deferral, RESIx.
