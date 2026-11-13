# P-F sync-serial transmit first word, Visit 2: first-reader analysis (2026-11-13)

First reader. Method: AUTHORITATIVE-SOURCES §1.5.3. Gates first, then every cell is derived from the raw `RAW` rows against the pre-registered readings (design `pf-design.md` §6 and the source header `S:116-213`), then compared with the program's own GATE / READ / factor / VERDICT lines. **Disclosure on order:** the log is 303 lines and I read it whole in one view, so the program's verdict lines were in front of me before my derivation. To limit that, the derivation is a script that parses only the `ARM` and `RAW` lines and applies the readings as the design states them (§0, script). See §7.

Log (git-ignored; read with Read / `grep -a`; cited `L<n>`): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/logs/debug_261113-102916.log` (303 lines, 2026-11-13 10:29:16-18 local). This was load 2 of the five Visit-2 loads; load 1 was P-E (`debug_261113-102905.log`, `DOWNLOAD TO RAM ... test-evidence-trust-pe-dac-adc-enable.bin`, 10:29:05, reached `=== END ===`).
Program (cited `S<n>`): `.../campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pf-sync-tx-first-word.spin2`, commit `927c1f54`. The file is unmodified in the working tree (`git status --short` on `tests/` is empty).
Design and reviews: `engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pf-design.md` (§5 arms, §6 readings, §7 hypotheses, §13-14 round 2-3), `pf-review-1.md`, `pf-review-2.md`, `pf-review-3.md` (round 4: READY). Need screen: `need-screen.md:23` (F2-F4 KEEP; F1 cut, `:42`).
Question answered: **VO-J-081** (`VERIFICATION-OPPORTUNITIES.md:126`). Prior entry tested: **EF-090** (`P2-EMPIRICAL-FINDINGS.md:1631-1649`). Other entries touched: EF-019 scope note (`:323-338`), EF-011 (`:253-263`), EF-012 (`:265-268`).

## 0. Binary, board and counts

| Item | Value |
|---|---|
| Binary the log downloaded | `test-evidence-trust-pf-sync-tx-first-word.bin`, **23,926 bytes**, `Modified: 2026-11-13T06:55:05.645Z` (L14); checksum `SUCCESS` (L16); `DOWNLOAD SUCCESS ... to RAM` (L17). The log has no hash. |
| Container file | `tests/test-evidence-trust-pf-sync-tx-first-word.bin`, 23,926 bytes, mtime `2026-11-12 23:55:05.644675427 -0700` = 06:55:05.645Z, **equal to L14's Modified stamp** (`stat -c "%s %y"`); SHA-256 `a1e88a2ae4c0f20371334b11686e3acccba4ab457bc4b8aebb878a4ced475e6b` (`sha256sum`) |
| Rebuild here | `pnut-ts -d` v1.55.12 (build date 11/12/2026) on a copy of the source in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pf1/`: exit 0, "Wrote ... (23926 bytes)", SHA-256 `a1e88a2a...475e6b`, **equal to the container file and to the design's expected build** (`pf-design.md:4-5`, :835-836; `pf-review-3.md:167`) |
| Tie to the run | size (L14) = container = rebuild = run sheet row 2 (`RUN-SHEET-VISIT-2.md:26`), and L14's modification time equals the container file's mtime to the millisecond. So the downloaded file is that container file, whose hash is the expected one. This is a stronger tie than size alone, but it is still not a hash of the downloaded bytes. |
| Board and conditions | Operator's statement (dispatch): Rev C P2 Edge, 20 MHz crystal, 200 MHz set by the program (`S:229`), bare board, nothing attached, no jumpers, loaded to RAM, no power-cycle (`RUN-SHEET-VISIT-2.md:14`). From the log: `Cog0 INIT` only (L18-19), one DEBUG cog; title and header lines L20-21 carry "200 MHz; NREP 5; step limit 20 ms". |
| Lines | 303 in all; program output L20-L299 (280 lines): title + header + 4 legend (L20-25), 35 `ARM` + 175 `RAW` (L26-235), 8 `GATE` (L236-243), 35 `READ` (L244-278), 19 factor lines (L279-297), `PINS` (L298), `=== END ===` (L299), `<END_SESSION>` (L300). Design forecast "about 277" (`pf-design.md:462`, 7 legend lines, about 20 factor lines); actual 6 legend + 19 factor lines. No discrepancy of substance. |
| Counts (grep / script) | `grep -c -a " RAW "` = 175; `grep -c -a " ARM \| READ \| GATE "` = 78 = 35 + 35 + 8; the script parses 35 arms, 175 rows (5 per arm). 100 rows carry pre-run fields (`grep -c -a " p n "`) = 20 pre-run arms x 5: AH, BH, BP, BN, BG1-3, BD, AGP, AGQ, AA, AAG and AH@N, BH@N at 4 rates. All 100 read `p n $02 w $A5 $3C cd $01` (`grep -c -a -F ' p n $02 w $A5 $3C cd $01'` = 100). |
| Non-result tokens | `grep -n -a "RIG FAIL\|NO READING\|HUNG\|OTHER\|NOT SEPARABLE\|MIX\|INCOMPLETE\|WRONG\|observation"`: **two hits, both legend text**: L23 (`... | OTHER`) and L24 (`controls: EXACT/WRONG; PRE CLK RX TIME = RIG FAIL; HUNG = NO READING`). No `HUNG <arm>` line, no `HISTORY observation` line (it prints only when gBH is FALSE, `S:1006-1015`; gBH is TRUE here), no `NO VERDICT`. |
| Every RAW row | n = expected (1 for the C arms, 2 for every other), x (extra) = `$00`, cd = `$01` in 175 of 175 (script). |

Scripts (mine, in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pf1/`, run with `python3 -I`): `pf_derive.py <log>`. It parses `ARM` and `RAW` lines only. It applies the round classes (HUNG, PRE, CLK, RX, TIME in that order, then the word classes), the arm status, the gates gRate[N], gEf, gAH and gBH, the factor rules for HISTORY, PRE-LOAD WORD, ORDER, GAP (ladder, DIRH->W1, primed), RATE, W1'S PLACE, RESET-ONLY, and VERDICT, all as `pf-design.md` §6 states them. Run: `python3 -I .../pf1/pf_derive.py <log>`.

RAW layout (`rawline`, `S:1392-1427`): `RAW <arm> <round> n <words received> w <word1> <word2> x <RX IN after the run> cd <clock run done> t <t1> <t2>` and, for pre-run arms, ` p n <pre-run words> w <p1> <p2> cd <pre-run clock done>`. t is in clocks from the GETCT just before the clock WYPIN (`S:1734-1735`, `S:1777-1780`).

Arm line ranges: C1 L26-31, C2 L32-37, A L38-43, B0 L44-49, B L50-55, BS L56-61, R L62-67, AH L68-73, BH L74-79, BP L80-85, BN L86-91, BG1 L92-97, BG2 L98-103, BG3 L104-109, BD L110-115, AGP L116-121, AGQ L122-127, AA L128-133, AAG L134-139; rate groups N = 10 L140-163, N = 30 L164-187, N = 300 L188-211, N = 1000 L212-235.

---

## 1. Summary

| Question / cell | Derived from the RAW rows | Printed | Status here |
|---|---|---|---|
| gRate, N = 10, 30, 100, 300, 1000 | C1 EXACT 5 and C2 EXACT 5 at every N | PASS x 5 (L236-240) | gate passed |
| gEf (EF-090 reproduced) | A K 5 (`$A5 $3C`), B0 L3C 5 (`$3C $3C`) | PASS (L241) | gate passed |
| gAH, the pre-run keep premise | AH K 5 | PASS (L242) | gate passed |
| gBH, the pre-run loss premise | BH L3C 5 | PASS (L243) | gate passed |
| **ORDER (F3)** | BP lost (L3C 5), BN lost (L3C 5), BP = BN | DECIDES (L282) | **accepted** |
| **GAP (F2)**, W1->W2 ladder | BH 2, BN 4, BG1 34, BG2 4004, BG3 100004: all lost | does not decide (L283) | **accepted** |
| GAP, DIRH->W1 | BD (4004) lost = BH lost | does not decide (L284) | accepted |
| GAP, primed | AGP K, AGQ K (4006 each) | does not decide (L285-286) | accepted |
| **RATE (F4)** | AH@N K and BH@N L3C at N = 10, 30, 300, 1000, the same as at N = 100 | does not decide (L288-292) | **accepted** |
| HISTORY | B L3C, BH L3C: both lost, same class | does not decide (L280) | accepted |
| PRE-LOAD WORD | B L3C, BS LM: both lost; the replacement word differs | does not decide; "replacement word differs: L3C vs LM" (L281) | accepted |
| **W1'S PLACE** | BS LM (`$C6 $3C`) with R RMM (`$C6 $C6`) | STALE (L293) | **accepted** |
| RESET-ONLY | AA L3C, AAG L3C | "the later write in reset replaces the first (SD:4656)" (L294-295) | accepted |
| VERDICT | all five read; only ORDER decides | `VERDICT: DECIDES: ORDER (the others do not, in the tested range; ORDER GAP RATE read after a pre-run of arm A, EF-090's state)` (L297) | **accepted** |

**Agreement:** my derivation (`pf_derive.py`) and the program agree on all 35 READ lines, all 8 GATE lines, every factor line, the CAUSE line (L296) and the VERDICT (L297). There are no disagreements to explain.

**Which hypothesis the record matches:** the `pf-design.md` §7 column **H-ORD/stale**, in every row:
- AH kept and BH L3C;
- BP, BN, BG1-3 and BD lost; AGP and AGQ kept;
- AH@N and BH@N the same as at N = 100;
- B L3C, BS LM, R RMM; AA and AAG L3C.

It equals design §9's hand-trace "Repeated identical, H-ORD/stale", which predicted `VERDICT: DECIDES: ORDER`.

Every other named hypothesis is contradicted by at least one cell:
- **H-ORD/W2-first** predicts BS L3C; BS read LM.
- **H-GAP T ≤ 4** predicts BN, BP and BG1-3 kept; all were lost.
- **H-GAP 4 < T ≤ 34** predicts BG1-3 kept; all were lost.
- **H-RATE**: no rate cell flips.
- **H-HIST** predicts B and BS kept; both were lost.
- **H-PRE** predicts BS kept; BS was lost.

**What the run establishes, in plain words** (in the tested domain: 8-bit words, LSB first, the clock started only after the writes, P4/P5/P6, one board):
1. **Order decides.** A first word written with WYPIN while DIR is low is sent first. That held with 4,000 clocks between the write and DIRH (AGP), and with 4,000 clocks between DIRH and the second write (AGQ). A first word written after DIRH was never among the two words sent:
   - at W1->W2 intervals of 2, 4, 34, 4,004 and 100,004 clocks;
   - with 4,004 clocks from DIRH to W1;
   - at 10, 30, 100, 300 and 1,000 clocks per transition.

   It is not a race: no tested delay let a post-DIRH word reach the shifter.
2. **What goes out in W1's place is the word the pin already held, not "W2 twice".**
   - BS: `$C6` was written in reset, then DIRL, WRPIN #0, OUTL, then reconfiguration (WRPIN, WXPIN) in reset, then DIRH, W1, W2. It sent `$C6, $3C` in 5 of 5.
   - R: the same, but with no write after DIRH. It sent `$C6, $C6` in 5 of 5.
   - So the word held before the DIRH survives DIRL + WRPIN #0 and reconfiguration, and it is sent first. The buffer then holds the last word written (W2, or the held word itself when nothing was written).
   - EF-090's `$3C, $3C` is "held `$3C` (arm A's last word), then W2". This is the ambiguity design §3.1 set out to resolve.
3. One summary fits all 35 arms (an inference across the arms, not a separate registered reading):
   - word 1 = the last word written with WYPIN before the DIRH (AA, AAG: the later of two reset-time writes);
   - word 2 = the last word written before the clock started.

---

## 2. Per-item hand-trace

### 2.0 Gates and premises first

**Pins and tables (gPins).** Nothing prints RIG FAIL before the arms (`S:344-345`), and the run reached the arms, so `pins_ok()` (`S:361-411`) returned TRUE. I re-checked the constants it tests against the source:
- `CFG_TX` = `P_SYNC_TX|P_OE|P_PLUS1_B`, `CFG_CLK` = `P_TRANSITION|P_OE`, `CFG_RX` = `P_SYNC_RX|P_MINUS2_A|P_MINUS1_B` (`S:236-238`).
- `X_CONT` %0_00111, `X_SS` %1_00111, `X_RX` %0_00111 (`S:240-242`).
- The arm table `S:1553-1587` matches the 35 `ARM` lines L26-L230 field by field (seq, N, pre, gap, words, tr, x). Example: L104 `ARM BG3 seq BG: DIRH W1 WAITX W2 | N 100 pre pre-run gap 100000 w $A5 $3C tr 32 x %000111` = `S:1566`.

**TIME windows** (`S:584-587`; design §6: t1 in [13N, 16N+64]; two-word arms t2 - t1 in 16N ± (N+32)). Script table:

| N | t1 seen (all arms at that N) | window | t2 - t1 seen | window |
|---|---|---|---|---|
| 10 | 166 | [130, 224] | 158 | [118, 202] |
| 30 | 446 | [390, 544] | 480 | [418, 542] |
| 100 | 1482 (BG1: 1454) | [1300, 1664] | 1600 | [1468, 1732] |
| 300 | 4380 | [3900, 4864] | 4806 | [4468, 5132] |
| 1000 | 14880 | [13000, 16064] | 16006 | [14968, 17032] |

- Every round is inside both windows.
- t2 - t1 is 16N to within 6 clocks at every N, which measures the commanded clock rate in-run (review 1 check 3, `pf-review-1.md:118`).
- t1 / N is 16.6, 14.87, 14.82, 14.6 and 14.88: d0 + 14N + latency, as review 1 derived (`pf-review-1.md:114-115`).
- BG1's 1454 is explained in §3.2.

**gRate** (`S:702-719`): C1@N reads `$A5` and C2@N reads `$3C`, n 1, x 0, cd 1 in 5 of 5 at every N. Lines: N = 100 L27-37, N = 10 L141-151, N = 30 L165-175, N = 300 L189-199, N = 1000 L213-223. All EXACT, so gRate is TRUE for all five rates. The printed L236-240 agree.

**gEf** (`S:720-734`): A L39-43 is `$A5 $3C` x 5 (K); B0 L45-49 is `$3C $3C` x 5 (L3C). gRate[100] is TRUE, so gEf is TRUE. Printed L241 agrees. This is EF-090's arm A and arm B result, reproduced with a different binary and rig engine on the same pins, words and N.

**PRE (per round).** All 100 pre-run rows carry `p n $02 w $A5 $3C cd $01`. No round is PRE. Every factor arm therefore started from EF-090's state, set inside that round: arm A at N = 100 in the same worker, then a reset (`S:1621-1637`).

**gAH** (`S:735-746`): AH L69-73 is `$A5 $3C` x 5 (K), so gAH is TRUE. Printed L242 agrees.

**gBH** (`S:747-760`): BH L75-79 is `$3C $3C` x 5 (L3C), so gBH is TRUE, with no "(class differs from B0's L3C)" suffix. Printed L243 agrees.
- BH reproduces B0, so the in-worker pre-run plus reset is equivalent to "A's run in a stopped worker plus PINCLEAR", as far as kept/lost and the lost class go. That retires risk 9 (`pf-design.md:490-494`) for this run.

### 2.1 ORDER (F3) (`S:810-839`; design §6 ORDER)

| Arm | Sequence (worker `S:1657-1708`) | W1->W2 | Raw (5 of 5) | Class |
|---|---|---|---|---|
| AH | `wypin W1` (DIR low), `dirh`, `wypin W2` | 4 | `$A5 $3C` (L69-73) | K |
| BP | `dirh`, `wypin W1`, `dirh` (DIR already high), `wypin W2` | 4 | `$3C $3C` (L81-85) | L3C |
| BN | `dirh`, `wypin W1`, `nop`, `wypin W2` | 4 | `$3C $3C` (L87-91) | L3C |

- BP and AH have the same interval and the same instruction between the writes. Only the leading DIRH differs, so W1 is written after release in BP and in reset in AH. Kept against lost: the order flips the outcome.
- BN equals BP, so the second DIRH (DIR already high) did nothing, and the reading is not NOT SEPARABLE.
- Rule (§6): BN read, BP and BN both lost and equal, so "BP lost -> DECIDES". Derived DECIDES; printed L282 `DECIDES: at arm A's spacing, W1 written after DIRH is lost`.

### 2.2 GAP (F2) (`S:841-849`, `ladder` `S:1033-1094`, `pairf` `S:1096-1119`, `primed` `S:1121-1139`)

- **Ladder** (B order after the pre-run, W1->W2 interval in clocks, from the start of one WYPIN to the start of the next; WAITX g = 2 + g, CSV:290):
  - BH 2 (L75-79);
  - BN 4 (L87-91);
  - BG1 34 (L93-97);
  - BG2 4004 (L99-103);
  - BG3 100004 (L105-109).

  All five are `$3C $3C` x 5, so lost. No kept cell, so "does not decide: lost at every interval up to 100004 clocks". Printed L283 agrees.
- 4,004 and 100,004 clocks are 2.5 and 62.5 word times at N = 100 (1,600 clocks per word). No clock runs during any gap (`S:105-106`); the clock starts only at `w_col`'s WYPIN.
- **DIRH->W1:** BD (`dirh`, `waitx 4000`, W1, W2; L111-115) is `$3C $3C` x 5, so lost, the same as BH. Does not decide. Printed L284 agrees.
- **Primed:**
  - AGP (W1 in reset, `waitx 4000`, `dirh`, W2; L117-121) is `$A5 $3C` x 5, kept.
  - AGQ (W1 in reset, `dirh`, `waitx 4000`, W2; L123-127) is `$A5 $3C` x 5, kept.
  - Both "does not decide". Printed L285-286 agree.
- GAP = comb(NOT, NOT, NOT, NOT) = does not decide. Printed L287 agrees.

### 2.3 RATE (F4) (`S:851-885`)

| N | AH@N (raw, 5 of 5) | BH@N (raw, 5 of 5) | vs N = 100 (AH K, BH L3C) |
|---|---|---|---|
| 10 | `$A5 $3C` K (L153-157) | `$3C $3C` L3C (L159-163) | same |
| 30 | K (L177-181) | L3C (L183-187) | same |
| 300 | K (L201-205) | L3C (L207-211) | same |
| 1000 | K (L225-229) | L3C (L231-235) | same |

- No pair flips, and the lost class is L3C at every N, so no "replacement word differs" text.
- RATE does not decide. Printed L288-292 agree.
- In every rate cell the pre-run is at N = 100 (`S:1623` `mov w_cn,#N_EF`); only the arm's own clock run is at N.

### 2.4 HISTORY and PRE-LOAD WORD (`hline` `S:989-1031`, `pwline` `S:958-987`)

| Arm | Starting state | Raw (5 of 5) | Class |
|---|---|---|---|
| B | pre-load `$3C`: DRVL P5, TX WRPIN, WXPIN, `wypin $3C` with DIR low, WAITX 100, then `w_reset` (`S:1613-1620`) | `$3C $3C` (L51-55) | L3C |
| BS | the same with `$C6` | `$C6 $3C` (L57-61) | LM |
| BH | the pre-run (§2.0) | `$3C $3C` (L75-79) | L3C |

- **HISTORY** (gBH TRUE): B lost and BH lost, the same class, so "does not decide". Printed L280 agrees. A reset-time WYPIN since the pin last ran (B) does not rescue W1.
- **PRE-LOAD WORD:** B lost and BS lost, so "does not decide"; the classes differ (L3C vs LM), so "replacement word differs: L3C vs LM". Printed L281 agrees.
- Note N2 (`pf-design.md:772-774`) does not apply: B is not the odd arm.
- The PRE-LOAD WORD class difference is the evidence for §2.5. The word sent first follows the pre-load word: `$3C` gives `$3C`, `$C6` gives `$C6`.

### 2.5 W1'S PLACE (`place` `S:1141-1175`)

- BS reads LM: the pre-load word `$C6` was sent first, then W2.
- R (pre-load `$C6`, then reset, reconfiguration, DIRH, no WYPIN; `S:1707-1708`) reads `$C6 $C6` x 5 (L63-67): RMM.
- Rule: BS LM with R RMM gives **STALE**. Printed L293 agrees: "the word the pin held before the reconfiguration is sent first, W2 after it".
- Between the `$C6` write and the DIRH, the worker ran:
  - `w_reset` (`S:1784-1794`): DIRL, WRPIN #0 and OUTL on all three pins, then WAITX 100;
  - `w_cr` (CLK and RX set-up);
  - TX `wrpin w_cfgtx` and `wxpin h_xtx`, with DIR still low (`S:1641-1642`).

  The word survived all of this. Under SD:4656 ("During reset, the buffer flows straight into the shifter"), the held word is in both the shifter and the buffer at release, so R sends it twice.
- `$C6` = %1100_0110 cannot be produced by framing `$3C` or `$A5` wrongly. C1/C2 prove exact framing at N = 100 (L27-37).

### 2.6 RESET-ONLY (`resetonly` `S:1177-1195`)

- AA: W1, W2 both with DIR low, then DIRH (L129-133).
- AAG: W1, `waitx 4000`, W2, both with DIR low, then DIRH (L135-139).
- Both read `$3C $3C` x 5 (L3C): the later reset-time write replaced the first, with or without a 4,000-clock gap. This agrees with SD:4656. Printed L294-295 agree.

### 2.7 VERDICT (`S:890-920`)

- ORDER DECIDES; GAP, RATE, HISTORY and PRE-LOAD WORD do not decide. All five are ≥ 0 and `vlist(F_DEC)` = 1.
- So: `VERDICT: DECIDES: ORDER (the others do not, in the tested range; ORDER GAP RATE read after a pre-run of arm A, EF-090's state)`.
- Derived identically; printed L296 (CAUSE) and L297.

---

## 3. Non-result diagnoses

### 3.1 RIG FAIL, NO READING, NOT SEPARABLE, HUNG, OTHER, MIXED

**None in this log.** The only hits for these tokens are the legend lines L23 and L24 (§0). No arm is ST_GATE, ST_RIG, ST_HUNG or ST_MIX (script: every arm's five rounds share one class, and all gates pass). No `HISTORY observation` line printed. That is expected: it follows `HISTORY ... NO READING` only when gBH is FALSE (`S:1006-1015`, `RUN-SHEET-VISIT-2.md:53`), and here gBH is TRUE.

### 3.2 A raw value that looks odd but is explained: BG1's t1 = 1454 (L93-97)

At N = 100, every arm but BG1 reads t1 = 1482; BG1 reads 1454, 28 clocks earlier, with t2 - t1 = 1600 like the rest. Explanation:
1. The clock pin's base period free-runs from its release (SD:3991, `w_cr`'s `dirh #PIN_CLK`, `S:1724`), and the first transition comes at the next base-period boundary after the clock WYPIN (SD:3993).
2. From the CLK DIRH to the clock WYPIN, every arm runs the same instructions except its TX sequence. The sequences take, in clocks (2 per instruction; WAITX 2 + D, CSV:290):
   - C 4, R 2;
   - A, B and AA 6;
   - BP and BN 8;
   - BG1 38;
   - BG2, BD, AGP, AGQ and AAG 4,008; BG3 100,008.

   Modulo the 100-clock base period that is 2, 4, 6 or 8 for every arm but BG1, and 38 for BG1. BG1's WYPIN lands 30 to 36 clocks later in the base period, so its first transition comes 30 to 36 clocks sooner.
3. `w_word`'s poll loop is 14 clocks: TESTP, IF_C JMP not taken, GETCT, SUB, CMP, IF_C JMP taken (4) (`S:1770-1775`). A detection earlier by 30-36 clocks moves t by two poll steps, 28. Observed: 28.

Review 1 registered this as a NOTE ("d0 differs slightly between arms but not between rounds ... visible in raw t1", `pf-review-1.md:147`). It moves no class: 1454 is inside [1300, 1664]. At the other rates the AH@N and BH@N sequences are both 6 clocks, and their t1 values are equal (166, 446, 4380, 14880).

### 3.3 Unexplained

Nothing in this log is unexplained.

---

## 4. Draft EF records

Placeholders `EF-NNN(a)`, `(b)`, `(c)`; the ledger's next free id is `EF-219` (`P2-EMPIRICAL-FINDINGS.md:21`), not allocated here.

**Applicability common to all:**
- Rev C P2, one board, bare P2 Edge, nothing attached, no jumpers (operator).
- 200 MHz from the 20 MHz crystal (`S:229`), set once.
- VIO not relevant: internal relative routing only; TX P4, CLK P5, RX P6.
- `pnut-ts` v1.55.12 `-d`; `.bin` 23,926 bytes, SHA-256 `a1e88a2ae4c0f20371334b11686e3acccba4ab457bc4b8aebb878a4ced475e6b` (container file and rebuild; the log carries the size and a matching modification time, §0); source commit `927c1f54`.
- Log `debug_261113-102916`, 2026-11-13 10:29, load 2 of 5 of Visit 2 (after P-E), no power-cycle.

**Support for all:** single-run, 5 rounds per arm, each round a fresh worker cog and a full reset of P4-P6. Re-derived by a second reader: **pending** (this is the first reader).

### EF-NNN(a) · In sync serial TX `%11100` continuous mode, with the clock started only after the writes, the order of the first WYPIN and DIRH decides whether the first word is sent: a word written while DIR is low was sent first (also with 4,000 clocks between it and DIRH, or between DIRH and the second write), and a word written after DIRH was never among the two words sent, at W1->W2 intervals from 2 to 100,004 clocks, with 4,004 clocks from DIRH to W1, and at 10 to 1,000 clocks per clock transition — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml` (`timing.continuous_mode`, lines 155-156); `language/pasm2/wypin.yaml` (lines 72-73); `language/spin2/methods/pinstart.yaml` (lines 18-23); `architecture/smart_pins.yaml` (line 495, and the `correct_sequence` source at line 105); VO-J-081
*Kind:* conformance (the SD:4650 procedure) · characterization (gap, delay and rate do not change the outcome)
*Relation to the documents:*
- **Agrees** with `silicon-doc-text.txt:4650`: "a first word is written via WYPIN during reset (DIR=0) to prime the shifter. Then, after reset (DIR=1), the second word is buffered via WYPIN". Also with `:4656` ("During reset, the buffer flows straight into the shifter") and `:4660`.
- **Silent** on a WYPIN after release and before the first clock, and on any gap or rate dependence. Search record in VO-J-081 (`VERIFICATION-OPPORTUNITIES.md:126`): terms `prime the shifter`, `written via WYPIN during reset`, `first word`, and `WYPIN.{0,60}(clock|gap|delay|after|before)` over the Silicon Doc, the hardware manual and the Titus text; control hit `silicon-doc-text.txt:4650`.
- Contrast, also measured here: in start-stop mode (`:4652`) a WYPIN after DIRH and before the first clock is the word sent (C1/C2, see Controls).

*Applicability:* common, above.
*Coverage:* 8-bit words, LSB first. W1 = `$A5`, W2 = `$3C`; 32 clock transitions (two words) per run. Every arm starts from a pre-run: arm A's own sequence at N = 100 in the same worker, checked `$A5 $3C` with the clock done in 100 of 100 rounds, then DIRL, WRPIN #0 and OUTL on all three pins. Arms:
- AH: W1 in reset, DIRH, W2: kept.
- BP: DIRH, W1, DIRH, W2: lost.
- BN: DIRH, W1, NOP, W2: lost.
- BH, BG1, BG2, BG3: DIRH, W1, a W1->W2 interval of 2, 34, 4,004 or 100,004 clocks, W2: lost.
- BD: DIRH, 4,004 clocks, W1, W2: lost.
- AGP: W1 in reset, 4,000 clocks, DIRH, W2: kept.
- AGQ: W1 in reset, DIRH, 4,000 clocks, W2: kept.
- AH and BH again at N = 10, 30, 300 and 1,000 clocks per transition: kept and lost respectively.

"Lost" means W1 was not among the two words sent: the first word was the word the pin already held (EF-NNN(b)) and the second was W2.

**not tested:**
- whether W1 would be sent later, as a third word: only two words were clocked, though SD:4656 says the buffer is single-stage;
- a post-DIRH W1 on a pin that has never held a word (every arm's pin held one from the pre-run);
- a gap with the clock running (streaming), or a W1 written after the clock has started;
- word lengths other than 8 bits; MSB-first data; B inverted (`P_INVERT_B`); RX X[5] = 1;
- other pins; other system clocks; N outside 10..1,000;
- a pre-run at the cell's own N (rate cells use a pre-run at N = 100);
- start-stop mode with a reset-time write;
- DIRH->W1 delays other than 2 and 4,004 clocks.

*Controls:*
- Start-stop C1 (`$A5`) and C2 (`$3C`): DIRH, then WYPIN, 16 transitions. Each was received exactly in 5 of 5 rounds at each of N = 10, 30, 100, 300 and 1,000, so the rig receives each word identity in its slot at every rate.
- EF-090 reproduced: A `$A5 $3C` 5 of 5 and B0 `$3C $3C` 5 of 5, at N = 100.
- The pre-run is checked in every round.
- Premise pair: AH kept 5 of 5 and BH lost 5 of 5, the positive and the negative from the same starting state.
- BN = BP: the extra DIRH is inert.
- Timing: t1 and t2 - t1 inside the pre-registered windows in 175 of 175 rounds; t2 - t1 = 158, 480, 1,600, 4,806 and 16,006 clocks at N = 10, 30, 100, 300 and 1,000, which is 16N within 6 clocks.

*Support:* single-run, 5 rounds per arm, every arm's 5 rounds identical; re-derived by a second reader: pending.
*Verdicts:* execution completed · observation ORDER decides; GAP, RATE (and the HISTORY and PRE-LOAD WORD state factors) do not, in the tested range · conformance satisfies SD:4650 / :4656 / :4660.
*Status:* accepted (proposed)
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pf-sync-tx-first-word.spin2`; TX P4 `P_SYNC_TX | P_OE | P_PLUS1_B`, clock P5 `P_TRANSITION | P_OE` driving P4's B through relative routing, receiver P6 `P_SYNC_RX | P_MINUS2_A | P_MINUS1_B`; log `debug_261113-102916`, L26-235 (rows), L236-243 (gates), L282-292 (factors), L296-297.
*Result:*
- `ORDER (BP vs AH, interval 4, DIRH between in both): BP lost, BN lost -> DECIDES: at arm A's spacing, W1 written after DIRH is lost`
- `GAP W1->W2 ladder (B order, after the pre-run): 2 lost 4 lost 34 lost 4004 lost 100004 lost -> does not decide: lost at every interval up to 100004 clocks`
- `GAP DIRH->W1 (BD 4004 vs BH 2): lost vs lost -> does not decide`
- `RATE (F4): does not decide`
- `VERDICT: DECIDES: ORDER (the others do not, in the tested range; ORDER GAP RATE read after a pre-run of arm A, EF-090's state)`
- Raw: `RAW AH 1 n $02 w $A5 $3C x $00 cd $01 t 1482 3082 p n $02 w $A5 $3C cd $01`; `RAW BG3 1 n $02 w $3C $3C x $00 cd $01 t 1482 3082 p n $02 w $A5 $3C cd $01`; `RAW AGQ 1 n $02 w $A5 $3C ...`.

### EF-NNN(b) · In sync serial TX `%11100` continuous mode, the first word sent after DIRH is the word the pin held at DIRH, even when that word was written before a DIRL, a `WRPIN #0` and a reconfiguration: a pin given `$C6` in reset, then reset and reconfigured, sent `$C6` first and then the last word written after DIRH (`$3C`), or `$C6` twice when nothing was written after DIRH; of two words written while DIR is low, the later is sent first — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml` (line 155, "the first of two words is lost and the second is sent twice"; line 159 `reset_state`); `architecture/smart_pins.yaml` (line 495); `language/spin2/methods/pinclear.yaml` (lines 18, 31-32); `language/pasm2/wypin.yaml` (line 72)
*Kind:* characterization · conformance (the reset-only arms)
*Relation to the documents:*
- **Agrees** with `silicon-doc-text.txt:4656` ("During reset, the buffer flows straight into the shifter"; AA, AAG) and `:4660`.
- **Silent** on whether the word survives DIRL and `WRPIN #0`. `:3856` says only that the configuration survives DIR low and that "some mode-related state bits will be reset while DIR is low"; `:3862` gives `WRPIN #0` to return a pin to normal mode. No statement on the %11100 word was found in the %11100 text (`:4640-4660`) or the reset text (`:3854-3862`).
- **Contradicts** EF-090's headline wording "sends the second twice" as a general statement (§6).

*Applicability:* common, above.
*Coverage:* three arms with a pre-load. Each: DRVL P5; TX WRPIN, WXPIN continuous, WYPIN pre-load with DIR low, WAITX 100; then DIRL, WRPIN #0 and OUTL on P4-P6 (the worker's `w_reset`, `S:1784-1794`: PINCLEAR's two operations plus OUTL); then CLK and RX set-up; then TX WRPIN and WXPIN with DIR low; then:
- BS (`$C6`): DIRH, W1 `$A5`, W2 `$3C`: sent `$C6, $3C`.
- R (`$C6`): DIRH and no write: sent `$C6, $C6`.
- B (`$3C`): DIRH, W1, W2: sent `$3C, $3C`.

Also:
- AA: W1 then W2, both with DIR low, then DIRH: sent `$3C, $3C`.
- AAG: the same with 4,000 clocks between the writes: sent `$3C, $3C`.
- Every pre-run arm in the B order sent the pre-run's last word `$3C` first (EF-NNN(a)).

**not tested:**
- a different smart-pin mode, or WRPIN of other non-zero values, between the held word and the reconfiguration;
- longer times in reset (the pre-load to DIRH span is some hundreds of clocks);
- a COGSTOP or chip reset in between (the B0 history crossed cog 0's PINCLEAR and a worker stop, but B0 alone cannot tell a held `$3C` from W2);
- other held values and other word lengths;
- what a never-written pin sends (a power-up value);
- whether the held word sits in the shifter, the buffer, or both (the rig sees only the sent words; "held word" is used here at that level).

*Controls:*
- C1/C2 exact framing at N = 100 (L27-37). `$C6` is neither W1 nor W2, so `$C6` received can only come from the pre-load.
- B (pre-load `$3C`) against BS (pre-load `$C6`): the first word follows the pre-load word with everything else equal (the PRE-LOAD WORD comparison).
- R cross-checks BS (W1'S PLACE reads STALE only with R RMM or RM).
- TIME and RX classes clean in all rounds.

*Support:* single-run, 5 rounds per arm, identical; re-derived by a second reader: pending.
*Verdicts:* execution completed · observation STALE (BS LM, R RMM), RESET-ONLY L3C (AA, AAG) · conformance satisfies SD:4656 for the reset-only arms; survival through WRPIN #0: documents silent.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-102916`, L50-67, L128-139, L281, L293-295.
*Result:*
- `RAW BS 1 n $02 w $C6 $3C x $00 cd $01 t 1482 3082`; `RAW R 1 n $02 w $C6 $C6 x $00 cd $01 t 1482 3082`
- `PRE-LOAD WORD (B pre $3C vs BS pre $C6): B lost, BS lost -> does not decide; replacement word differs: L3C vs LM`
- `W1'S PLACE (BS LM, R RMM) -> STALE: the word the pin held before the reconfiguration is sent first, W2 after it`
- `RESET-ONLY AA: L3C - the later write in reset replaces the first (SD:4656)`

### EF-NNN(c) (optional; the arbiter may fold it into (a)'s Controls) · In sync serial TX `%11100` start-stop mode (X[5] = 1), a WYPIN after DIRH and before the first clock is the word sent, at 10 to 1,000 clocks per clock transition — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml` (line 157 `start_stop_mode`; the `spin2_complete` and `spin2_inline` examples, lines 62-64 and 147-150)
*Kind:* conformance
*Relation to the documents:* agrees with `silicon-doc-text.txt:4652`: "the current output word can always be updated via WYPIN before the first clock, flowing right through the buffer into the shifter".
*Applicability:* common, above.
*Coverage:* TX WRPIN, WXPIN `%1_00111` with DIR low, DIRH, WYPIN W (C1 `$A5`, C2 `$3C`), 16 transitions, at N = 10, 30, 100, 300 and 1,000. The pin held the previous run's word: C2 follows C1's `$A5`, and C1 at N = 100 round 1 follows P-E's load. **not tested:** a reset-time write in start-stop mode; a WYPIN after the first clock; other word lengths.
*Controls:* exact reception is the gate itself; the continuous-mode arms in the same run read the other outcome (EF-NNN(a)).
*Support:* single-run, 5 rounds per cell, 10 cells; re-derived by a second reader: pending.
*Verdicts:* execution completed · observation EXACT 50 of 50 rounds · conformance satisfies SD:4652.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-102916`, L26-37, L140-151, L164-175, L188-199, L212-223, L236-240.
*Result:* `GATE RATE N=10: C1 EXACT 5 C2 EXACT 5 -> PASS, both start-stop words received exactly at this rate` (and N = 30, 100, 300, 1000); `RAW C2 1 n $01 w $3C none x $00 cd $01 t 1482 none`.

No EF is drafted for HISTORY ("does not decide") or for the BG1 t1 phase effect (§3.2). Both are recorded inside (a) and (b), or are rig notes.

---

## 5. Finding candidates against served YAML (candidates only)

1. **`deliverables/ai/P2/architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml:155`.** Served: "Written after DIR rises, the first of two words is lost and the second is sent twice."
   - **Wrong as a general statement.** The first word sent is the word the pin already held at DIRH. It survives `PINCLEAR` / `WRPIN #0` and reconfiguration, so it may be a word left from the pin's earlier use. The second word sent is the last word written after DIRH. "Sent twice" happens only when the held word equals W2: EF-090's case, and BH, where the pin's last word was `$3C`.
   - **Scope to add:** the loss does not depend on the delay (up to 100,004 clocks between the writes, 4,004 between DIRH and W1) or on the clock rate (10-1,000 clocks per transition). So an agent should not try to fix it with a wait. The reset-time write is kept across 4,000-clock gaps on either side of DIRH.
   - **It changes code:** an agent re-enabling the pin must write the first word, or an idle word, while DIR is low, or a stale word goes out.
   - **Source `:156`:** add EF-NNN(a) and (b) beside EF-090.
2. **`deliverables/ai/P2/architecture/smart_pins.yaml:495`** (reset-state row `%11100`). Served: "a first word written with WYPIN during reset primes the shifter; during reset the buffer flows straight into the shifter." Candidate addition: "the word is kept through DIRL and `WRPIN #0`; re-enabled with no word written in reset, the pin sends the word it last held" (EF-NNN(b)). The row already says the output at release reflects "the LSB of the word written by any WYPIN during reset" (SD:4660), which is consistent.
3. **`deliverables/ai/P2/language/spin2/methods/pinclear.yaml:18`, `:31`, `:32`.** Served: "Reset pin 16 to default state", "Resets pin to simple input state", "Clears all smart pin configuration".
   - For a `%11100` pin, the transmit word survives DIRL + `WRPIN #0` (PINCLEAR's two operations, `pinclear.yaml:36-37`, issued in PASM by the worker, plus OUTL) and is sent first after a later continuous-mode start.
   - "Default state" over-reads for the data word. A one-line note that PINCLEAR does not clear a sync-TX word changes what an agent writes when restarting a transmitter.
   - Caveat for the YAML pass: Spin2 `PINCLEAR` itself was not run between the write and the DIRH; the worker's PASM did the same two operations.
4. **`deliverables/ai/P2/language/pasm2/wypin.yaml:72`.** Served: "enabling first and then writing loses that first word." True in the tested domain. Candidate: add "and the pin sends the word it held instead (EF-NNN(b))". Lower priority: the code it leads to (write the first word in reset) is already right. Source `:73` could add EF-NNN(a).
5. **`deliverables/ai/P2/language/spin2/methods/pinstart.yaml:18-20`.** Served: "a word written while DIR is low primes its shifter and is sent once clocking starts, so PINSTART's Yval is the first word transmitted."
   - Supported for continuous mode by A, AH, AGP and AGQ (WYPIN in reset in PASM, not PINSTART itself).
   - Start-stop with a reset-time write is still untested (EF-090's limit stands; C1/C2 wrote after DIRH).
   - No wording change is forced. The source `:23` could cite EF-NNN(a).
6. **`smart-pin-11100-sync-serial-transmit.yaml:157`** (start-stop) and its start-stop examples (`:62-64`, `:147-150`) are supported by C1/C2 at five rates (EF-NNN(c)). No change; a source cite could be added.
7. Not served YAML: `VERIFICATION-OPPORTUNITIES.md:126` (VO-J-081) status → DONE with the EF ids, once the arbiter files them. The VO's discriminator wording "`$3C,$3C` (lost)" should be read with (b): the lost first word is replaced by the held word, which in EF-090's arrangement is `$3C`.

## 6. Agreement with prior EF entries; supersession

| Entry | This run | Agreement |
|---|---|---|
| EF-090 (`:1631-1649`): arm A `$A5,$3C` 5 of 5, arm B `$3C,$3C` 5 of 5 at N = 100 | A `$A5 $3C` 5 of 5 (L39-43); B0 `$3C $3C` 5 of 5 (L45-49), run straight after A as in EF-090 | **The observations agree** (different binary 23,926 B against 12,513 B, and a different engine; same pins, configuration words, words and N). |
| EF-090's claim wording: "enabling first and then writing two words loses the first and sends the second twice" | BS sends `$C6, $3C`; R sends `$C6, $C6` | **The first half agrees; the second half is contradicted as a general statement.** The first word sent is the held word. In EF-090's arm B the pin held `$3C`: arm A's last word in round 1, B's own in rounds 2-5. "Sends the second twice" is a coincidence of that arrangement. |
| EF-090's Grounds: SD:4650 / :4660 hold; the KB's v1.23.0 claim that the reset-time Y is lost for `%11100` is wrong | A, AH, AGP and AGQ keep the reset-time word | agrees |
| EF-090's Limits: "8-bit words at one clock rate ... start-stop with a reset-time write not tested" | rate now 10-1,000 (RATE does not decide) | extends; the start-stop limit still stands |
| EF-019 scope note (`:325-328`): proof (b) measured cadence, not content; priming after enable loses the first word | consistent; proof (b)'s prime-after-enable stream would have sent a held word first, unobserved | agrees; nothing to supersede |
| EF-011 (`:253-263`): Y is held 0 in reset for the trigger and async-TX modes, so a WYPIN before enable never triggers | `%11100` keeps a reset-time word and even a word written before a WRPIN #0 | no conflict: EF-011 did not test `%11100` (EF-090 already records the difference) |
| EF-012 (`:265-268`): WRPIN #0 resets a running smart pin with no DIR cycle | WRPIN #0 (with DIRL) did not clear the `%11100` word | no conflict: EF-012 measured that the activity stops (`running=200, after=0`), not the data word. A scope note for the KB, not a supersession. |

**Supersession: proposed, for the arbiter to decide.** EF-090's headline states, as a general fact, that the second word is "sent twice". EF-NNN(b) shows the first word sent is the pin's held word, and the served page quotes EF-090's wording (`smart-pin-11100-sync-serial-transmit.yaml:155`). Under §1.5.6 an accepted entry is corrected only by a superseding entry, and the legend has no "partly superseded" status. My recommendation:
- EF-090 → `superseded → EF-NNN(b)` (or → EF-NNN(a) and (b) together, if the index allows two);
- the index row should note that its observations are reproduced and only the "sent twice" reading is replaced.

The alternative is to keep EF-090 accepted and carry the correction only in the new entries and the YAML; that leaves a frozen ledger headline that a reader would quote wrongly.

## 7. Not checked, deviations

- **Derivation order.** I read the log in one Read call (303 lines), so the program's GATE, READ, factor and VERDICT lines were visible before my derivation. Step 2 of the method was therefore not done blind. Mitigation:
  - the derivation is a script that reads only `ARM`/`RAW` lines and states the rules as design §6 gives them;
  - every class was also checked by eye against the raw pairs in §2.

  I also read the program's judging code (`S:562-1236`) before writing the script, so the script is not independent of the code's reading of the design. A second reader working from the design alone would close that gap.
- **Ran no project gate.** I compiled the source once with `pnut-ts -d` into my scratch dir (not over `tests/*.bin`). I did not make a listing (`-l`). The worker image and listing facts come from the design (§13-14) and review 3, not re-checked here.
- **Not checked:**
  - that the downloaded bytes hash to `a1e88a2a...`: the log has size and modification time only, both matching;
  - board, crystal, nothing attached, no jumpers and no power-cycle: operator statements;
  - SD lines other than :3854-3862, :3987-3997 and :4640-4660, which I read; CSV:290 (WAITX 2 + D) was taken from the design's source table;
  - the BG1 explanation (§3.2) is arithmetic on the base-period model and the poll loop. It fits the observed 28 clocks but was not separately measured.
- **Not explained:** nothing.
- **Process notes:**
  - One `grep -c` with `\$` inside double quotes returned 0 for the pre-run pattern because of shell quoting. Re-run with `-F` and single quotes, it gave 100. Not a finding.
  - Commands: `stat`, `sha256sum`, `git log`, `git status` and `grep`, all read-only.
- **Nothing was edited** outside this file and the scratch directory. No ledger, index, register, RESULTS.md, VO row, YAML, test source, binary or log was touched; nothing committed.
