# P-O bit-exact, LUT and CORDIC: design (F13, F15, F17, F18, F23)

Rig: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2`
Sources: SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; CSV = `.../p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` (file line numbers);
PM = `.../pasm2-manual/pasm2-manual-text.txt`; HM = `.../p2-hardware-manual/p2-hardware-manual-text.txt`; DS = `.../p2-datasheet/p2-datasheet-text.txt`;
DBG = `engineering/ingestion/external-inputs/source-code/spin-debugger/v51/Spin2_debugger.spin2`; EF = `P2-EMPIRICAL-FINDINGS.md` / `EF-INDEX.md`.
VO rows: VO-J-062 (arm X), VO-J-063 (arm A), VO-J-065 (arms L, S), VO-J-067 (arm C), VO-J-069 (arm W).
Base rigs: EF-115..118 (`campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p2-cog-lifecycle.spin2` arms K-N), EF-053 (`campaigns/2026-08-manual-corrections/tests/test-f263-cordic-pipeline-depth.spin2` arm D), EF-096 (`campaigns/2026-10-p2kb-close-out/tests/test-vo-j-006-lut-share-block-load-and-spin2.spin2` node), EF-101 (`.../test-vo-s059-xoro-zero-seed.spin2` and its log `tests/logs/debug_261009-125412.log`), EF-066, EF-089.

## 0. Engine and safety
- Bare board. No pin is driven, configured or read. The streamer (arm W) runs mode `%0100` with `dddd` = 0 and D[23] (`%e`) = 0: no DAC channel and no pin output (SD:1327, SD:1439). No clock change (the house `_clkfreq`).
- Cog 0 supervises and prints (DEBUG_COGS = `%0000_0001`). Every step is a fresh `COGINIT` worker that writes its hub record and DONE last; a worker not done in its limit (50 ms; arm A 400 ms; pair handshakes 20 ms) is stopped and the step reads NO READING. Arms X, L, C, W run each step twice in fresh cogs and require the result longs to repeat (`run2` / `runb`), else NO READING.
- Six worker images, each loaded whole by `COGINIT`: X 203, L 168, C 474, W 123, S 125, A 190 longs (from the listing); `layout_ok()` checks each is <= `$1F0` before anything runs. No overlay exists, so nothing writes `$1F0..$1F7`; every `ALTD`-indexed register write stays inside its image (cr0..cr9, ct0..ct9, cb0..cb11, e_v0..e_f2).
- Hub buffers (`rec`, `rec2`, `dmp` 512, `bsrc` 512, `mbx`, `sbx`, `hscr`) sit in one `orgh` DAT block, each between canary longs (`CAN_V`); adjacency and long alignment are checked first. Canaries are checked after every hung step (`runc`, `s_wait`, `a_run`) and before each arm's verdicts; the first change sets `rigFail`, and `pv()` then prints RIG FAIL for every later verdict.
- DEBUG data 254 of 15,872 bytes, 12 records (`pnut-ts -d -l` on an identical copy outside the repo). `.bin` 58,680 bytes (pnut-ts 1.55.10).

## 1. Arm X: bit-exact (VO-J-062, F17)

| Item | Construction | Readings (pre-registered) | Control / oracle |
|---|---|---|---|
| XORO32 | 8 seeds x 8 steps, `xoro32 x` / `mov r,x` (S replaced, CSV:413, SD:1183) | the one of 8 candidate models matching all 128 values; NO MODEL MATCHES | model control: the program's two-step xoroshiro32++ [13,5,10,9] model reproduces EF-101's 48 logged values (desk-checked 48/48 against the log before writing); EF-101 control: hardware reproduces the same 48; seeds 3..7 out of sample |
| candidate models | constants ++[13,5,10,9] or +[14,2,7] (the "xoroshiro32+" CSV:413/PM:4875 name; SD:69 "XORO32 improved"), result halves {second,first} or swapped, state {s1,s0} or swapped | variant number | pre-registered source disagreement: CSV/DS/PM say "xoroshiro32+"; EF-101's log fits "++" only (variant 0 48/48, the "+" variant 0/48) |
| `??` on a long | `??l` in cog 0 against the hardware XORO32 values | EQUAL IN ALL 32 BITS / DIFFERS | spin2-v55:412; EF-101 (P = L = V) |
| `??` on a DAT byte, word | `??xbv` with $01/$EF/$80, `??xwv` with $0001/$BEEF/$8000; neighbours fenced | BYTE/WORD STATE (result = PASM XORO32 of the zero-extended value in a worker, variable = new state's low byte/word, neighbours unchanged) / OTHER | prediction from hardware, not the model; pnut-ts 1.55.10 accepts `??` on BYTE/WORD (compile probe) |
| SEUSSF, SEUSSR | 0, 32 single bits, $FFFF_FFFF, 16 fixed inputs | AFFINE PERMUTATION (single bits land on 32 distinct bits; f(x) = P(x) XOR f(0) predicts all 17 further inputs) / NOT A PERMUTATION / NOT AFFINE | no stated definition exists (CSV:409-410); the derived map and both full values printed |
| inverse | SEUSSR(SEUSSF(x)), SEUSSF(SEUSSR(x)) on 50 inputs | EACH UNDOES THE OTHER / NOT INVERSES | CSV:409-410 "Forward/Reverse pattern" |
| period | 64 applications to $1234_5678 | 32 / OTHER k / none in 64 | CSV:409-410 "returns to original value on 32nd iteration" |
| RGBSQZ | 32 single bits + 8 patterns | D[30:0] AS CSV:411 / DIFFERS; D[31] ZERO / COPIES INPUT D[31] / ALWAYS 1 / FOLLOWS INPUT BIT j / OTHER | expected D[30:0] computed in-program from CSV:411 `{15'b0, D[31:27], D[23:18], D[15:11]}` (31 bits; ZERO is the zero-extended reading) |
| ALTI Dest[18] | template I set/clear; (0) SSS=100 + register-S MOV; (1) SSS=100 + immediate MOV; (2) RRR=100 + SSS=100; (3) DDD=100 alone | per case SUBSTITUTED / NOT SUBSTITUTED / OTHER (each reading is a distinct value: marker $1234_5678 vs its cog address; $ABC vs `xa_s`'s address); summary NOT SUBSTITUTED / SUBSTITUTED / CASES DIFFER (both seen) / NO SINGLE READING (a case OTHER, the rest agree; the OTHER count printed) | controls: RRR=101 executing `mov xa_r,#5` gives 5, with bit 18 cleared gives cog register 5 (= `long[@x_ent][5]`) (SD:634, PM:1242) else RIG FAIL; case 2 premise: result went to r2 (SD:633) |
| second AUGS / AUGD | `augs A`/`augs B`/`mov r1,#5`/`mov r2,#7`; AUGD the same with `wrlut #5,#$10`/`wrlut #7,#$11`; AUGD then AUGS | SECOND REPLACES (B|5, 7) / FIRST KEPT (A|5, 7) / BOTH QUEUED (A|5, B|7) / REVERSED (B|5, A|7) / OTHER; AUGD+AUGS INDEPENDENT (B|5, LUT A|7) | controls: none 5, one AUGS A|5, one AUGD A|5 (CSV:432-433, EF-033) else RIG FAIL; after the augments only register operands are used, so a leftover cannot change the readback |
| RETIn in a debug ISR | NOT MEASURED | printed line | see section 7 |

## 2. Arm L: RDLUT/WRLUT addressing (VO-J-065, F13)
Construction (EF-118 extended): fresh cog; `LUT[i] = $C0DE_0000 + i`, i = 0..511 (register-S WRLUT, SD:486); PTRA, PTRB, a register preset; one form copied from a 2-long case table into an execution slot (NOP or the AUGS a `##` form emits, then the instruction; >= 8 instructions between patch and execution); PTRA/PTRB read back; whole LUT dumped by an RDLUT loop. Read: index = value - LB. Write: exactly one changed long holding `MKB | case`. Two runs per case must agree.
Prediction: SD:3184-3205 PTRx table with LUT scale 1 (EF-118), LUT address = low 9 bits (SD:486). Named alternative per case (in the printed name): scale 4 (SD:3173 long scale), augment ignored, `##` immediate read as a 9-bit PTR expression (SD:3164).

| Family | Cases (pred; alternative) |
|---|---|
| controls | RDLUT #5 (5); WRLUT #7 (7); fill/dump 512/512; EF-118: PTRA[2] (10; 16), PTRA++ (8,+1; +4), WRLUT PTRA++ (8,+1) |
| PTRA forms | PTRA-- (8,-1), ++PTRA (9,+1), --PTRA (7,-1), PTRA[-3] (5; 508), PTRA++[3], ++PTRA[3] (11,+3), --PTRA[3] (5,-3), PTRA--[3], PTRA[31] (39), PTRA[-32] @40 (8), PTRA++[16] (+16); WRLUT --, ++pre, --pre |
| PTRB forms | PTRB (20; as PTRA 8), [2], ++, --, ++pre, --pre, [-3], ++[5], --[4]; WRLUT PTRB, ++, [2], --pre, ++[3] |
| augmented PTR index | PTRA[##40] (48; 40), ++PTRA[##100] (108,+100; 100), PTRA++[##300] (8,+300; PTRA[-20] = 500); WRLUT PTRA[##40] — encodings checked in the listing: AUGS `$0080_0000`/`$00A0_0000`/`$00B0_0000` (SD:3166) |
| register-S bits | $205 (5), $FFFF_FE05 (5), $8000_01F3 ($1F3), $100 ($100); WRLUT $205, $FFFF_FE05, $1F3 |
| PTRx bits | PTRA $205 (5), PTRA++ @$1FF ($1FF, +1), PTRA[5] @$1FE (3; 18), PTRA[-5] @2 ($1FD; $1EE) |
| augmented immediate | `##$105`, `##$2105`, WRLUT `##$105`, PTRA 300 ($105; PTRA[5] = 305) |
| WRLUT index | PTRA[2] (10), PTRA[-3] (5) |

Readings per case: AS PREDICTED / AS THE ALTERNATIVE / OTHER / NO READING. Per family: ALL AS PREDICTED / NOT ALL (counts) / NO READING / RIG FAIL (controls; EF-118 gate for every PTRx family).

## 3. Arm S: LUT sharing (VO-J-065, F13)
Pair from `COGEXEC_NEW_PAIR` (SD:502), the EF-096 node shape (mailbox commands SETLUTS/FILL/DUMP/BLOCK/RACE/READ); even = sender, odd = receiver; both start at SETLUTS #0.
- Race: receiver FILL RBASE; per round: receiver SETLUTS pre (enable race #0, disable race #1); both `ADDCT1 T,#0`/`WAITCT1` on one target T 1 ms ahead; receiver `WAITX #20`, `GETCT gR`, SETLUTS (#1 or #0); sender `WAITX k`, `GETCT gS`, `WRLUT mark, $100+n`. d = gS - gR = offset between the two instructions' starts (each GETCT directly precedes its instruction in cog execution). k = 0..40, 3 repeats, 246 distinct addresses; receiver RDLUT reads each; finally the whole receiver LUT is dumped (nothing outside the written addresses may change).
- Shared-counter premise: both stamps read the hub's one counter ("The hub provides the cogs with: ... 64-bit free-running counter", SD:169/SD:186; "the free-running 64-bit global counter", SD:2040). Both cogs run the same path after WAITCT1 (`waitx s_a1`, `getct s_g`, the action), so e = d - (k - RWX) is their wake difference; per mode, max(e) - min(e) over the 123 rounds must be <= 2 clocks (`S_SPR`), else NO READING. The gate shows d tracks k clock for clock; a constant offset between two counters would not show in it, so a cross-cog counter control runs first.
- Cross-cog counter control (`s_atn`, worker `s_at`; before the SETLUTS rounds, same pair, after the receiver FILL): 16 rounds, the even cog starting in even rounds and the odd cog in odd rounds. Both cogs `POLLATN WC` (clear and record a pending request), `ADDCT1`/`WAITCT1` on one target T. The answerer then `SETQ T+10,000`, `WAITATN WC`, `GETCT tB`, `COGATN partner`. The starter `WAITX #32` (the answerer has been in WAITATN since about 6 clocks after T), `GETCT t1`, `COGATN partner`, `SETQ T+10,000`, `WAITATN WC`, `GETCT t2`. The mask is the partner's bit only: a cog's own bit strobes itself (EF-099). Sources: COGATN 2 clocks and the OR'd composite strobes (CSV:364, SD:2017-2020), WAITATN "2+" with SETQ timeout (CSV:325), event 14 (SD:2053), GETCT 2 (CSV:284).
  - Legs: leg 1 = t → answerer's stamp = GETCT, COGATN, the strobe into the answerer's WAITATN, GETCT; leg 2 = answerer's stamp → t2 = GETCT, COGATN, the strobe into the starter's WAITATN, GETCT. The same instructions in mirror; the starter's SETQ and WAITATN entry fall inside leg 2's span but are done 4 clocks after its COGATN, before the answer can arrive (the answer needs the answerer's release, GETCT and COGATN). 2o = leg 1 - leg 2 (printed as odd minus even, so an even-start round's 2o is used as is and an odd-start round's is negated).
  - Bound: with one counter every named instruction cancels; what no source fixes is where each cog's WAITATN releases within its 2-clock instruction step (CSV:325 "2+"), which can differ between the two legs by at most 1 clock: |2o| <= 1 (`ATN_B`). None of the instructions waits on the hub, so every round gives the same 2o: gate one value over all 16 rounds, |2o| <= 1, no timeout, no pending request. Else `RIG FAIL: cross-cog counter premise` prints and both boundary verdicts read NO READING. Printed per round: leg 1, leg 2, 2o, flags (bit 0/1 starter timeout/pending, bit 2/3 answerer).
  - What it separates: a counter offset Δ gives 2o = 2Δ in both orders; an even→odd leg longer than odd→even by a gives 2o = a in both orders; the two cannot be told apart, and both fail. A first-leg/second-leg difference f gives +f and -f in the two orders, so the one-value gate fails it. An offset of 2 clocks or more always fails; 1 clock can pass if the release point offsets it, so d0/d1 carry +-1 clock from this premise.
- Readings: ENABLE BOUNDARY d0 (arrives exactly when d >= d0), DISABLE BOUNDARY d1 (arrives exactly when d < d1), NOT MONOTONE, NO READING (a cog woke > 200 clocks late, other value, e spread > 2, or the boundary outside the swept offsets, about -20..+20: the k = 0 / k = 40 rounds not on opposite sides in every repeat), RIG FAIL (handshake, stray LUT change).
- Blocks: per entry receiver #0, sender FILL SBASE, receiver FILL RBASE, receiver #en, sender `SETQ2 n-1` + `RDLONG start,bsrc` (D set by SETD), receiver #0, receiver DUMP. Readings ALL ARRIVED / NONE / PARTIAL / STRAY. Controls: disabled receiver 128 -> NONE; EF-096's (0,128) and ($100,64) -> ALL ARRIVED. New: (0,1), (0,2), (5,3), (0,255), (0,256), (0,512), ($100,256), ($1F0,16), ($1FF,1).
- Oracle: SD:493-498 (writes arrive only when enabled); setluts.yaml:29 and lookup_ram.yaml:85/:91 are the served unknowns. No source gives the boundary; the controls are EF-096 (measured).

## 4. Arm C: CORDIC (VO-J-067, F15)
`QMUL k,$FFFF_FFFF` gives X = -k, Y = k-1 (EF-115), k = 3, 5, 7 ... GETCT pair measured every run, must be 2 (EF-035, EF-117).

Models (pre-registered, computed in-program by `c_pred`): INDEPENDENT QUEUES — each channel returns its results in order, then repeats its last (EF-117 shape); ONE HELD RESULT PER CHANNEL — "deposited into the cog's hidden X and Y registers ... overwritten by the following result" (HM:655, DS:925): a read takes the latest arrived result if unread, else waits for the next arrival, else is empty (stale, QMT). Timing premise for the second: results 8 clocks apart, reads 4 clocks apart (checked: X X X X reads 2..4 take 6 clocks).

| Case | N, WAITX, order, reads | INDEPENDENT | ONE HELD |
|---|---|---|---|
| 0 X X X X (EF-115 ctl) | 4,0,X4 | X3 X5 X7 X9 | same |
| 1 Y X Y X (EF-115 ctl) | 2 | Y3 X3 Y5 X5 | same |
| 2-4 EF-115 pairs | 2 | X3 X5 / X3 Y3 / Y3 Y5 | same |
| 5 EF-117 empty X | 1 | X3, X3 (2 clk, QMT) | same |
| 6 empty Y | 1, X Y Y | X3 Y3 Y3 | same |
| 7 X X Y Y | 2 | X3 X5 Y3 Y5 | X3 X5 Y5 Y5 |
| 8 Y Y X X | 2 | Y3 Y5 X3 X5 | Y3 Y5 X5 X5 |
| 9-11 X Y Y X, Y X X Y, X Y X Y | 2 | in order | same (cannot separate) |
| 12 X X X Y Y Y | 3 | ... Y3 Y5 Y7 | ... Y7 Y7 Y7 |
| 13 Y Y Y X X X | 3 | ... X3 X5 X7 | ... X7 X7 X7 |
| 14 delayed N=1 (ctl) | 1,400 | X3 X3 | same |
| 15-19 delayed N = 2,3,4,6,8, X x N+1 | 400 | X3 .. X(N), last again | X(N) every read |
| 20-22 delayed Y Y Y; Y x5; X Y X Y | 400 | in order | last result only |

Readings per case: INDEPENDENT / ONE HELD / BOTH / NEITHER / NO READING. Verdicts: read orders (cases 6-13), empty GETQY (STALE / ZERO / OTHER), hold depth (15-22, a depth model: each channel keeps its last h results, h = 1..8 each predicted by `c_hpred`; the set of h fitting all eight cases is printed as a mask: h = 1 ONE RESULT PER CHANNEL / h = 8 ALL HELD THROUGH N = 8 / one other h HOLDS h / several NOT SEPARATED / none NO SINGLE MODEL; the eight cases separate every h in 1..8). Gates: GETCT pair, EF-115 controls and pairs, EF-117 (stale value, first read pending, empty 2, QMT 1), delayed N = 1. Read 1's clocks hold `jmp c_e` (the jump into the read slots) and one GETQX/GETQY; later reads one GETQX/GETQY. EF-117's "first read pending" is therefore case 5's read 1 > case 14's read 1 (the same JMP and GETQX with the result already there after WAITX #400), not > 2, which the JMP alone made true.

Fill sweep: EF-053 arm D's REP fill (`qmul`/`add`) and REP ALTD drain, N = 1..12. Gate N = 1..7 clean (EF-053). Reading CLEAN THROUGH N.

Hub ops (op pair = NOP + op copied into slots): WAIT (N = 4, op between the last QMUL and the drain; NOP, RDLONG, WRLONG, RDBYTE, WRBYTE, COGID, SETQ+RDLONG x4; WAITX #8 control, WAITX #40 time control); DRAIN (N = 6, GETQX/GETCT/op x 6; ops 1-5 and WAITX rungs #2..#22, periods 10..30); FILL (N = 4, QMUL/ADD/GETCT/op x 4; ops 1-4 and rungs #6, #8, #14, #16, #22). Interval naming: WAIT op clocks = `cw1 - cw0 - pair`, holding the NOP and the op; DRAIN period holds one GETQX, one GETCT and the op pair; FILL period holds QMUL, ADD, GETCT and the op pair. Readings: WAIT UNDISTURBED / LOST WITH NO TIME CAUSE (op clocks <= the clean WAITX #8's) / NOT SEPARABLE FROM TIME; DRAIN/FILL AS THE WAITX OF EQUAL PERIOD / DIFFERS FROM IT / NOT SEPARABLE FROM TIME (no rung with that mean period). Controls: NOP clean per position.

QDIV over 32 bits: true quotient by a 64/32 long division in Spin2, checked first against EF-116's stated true quotients ($1_8000_0003 r 1, $1_4000_0002 r 3) and 1000/3. Controls (status, exact; measured only): EF-116's 1000/3 and {1,0}/4 (cases 0, 1) and two over-range cases ($FFFF_FFFE r $B, r $13; cases 4, 5), EF-089 ({$1234_5678,7}/0 = $EDCB_A987 r 7; case 6). Readings of their own (hand-derived from SD:3333-3341, EXACT / NOT EXACT): {1,7}/2 = $8000_0003 r 1 (case 2), {$FFFF_FFFE,$FFFF_FFFF}/$FFFF_FFFF = $FFFF_FFFF r $FFFF_FFFE (largest fitting quotient, case 3), QFRAC {0,1000}/3 = 333 r 1 ({D:Q}, SD:3341; case 23). New over-range: {2,7}/2, {2,0}/2, {4,0}/2, {1,0}/1, {7,5}/1, {$8000_0000,0}/$8000_0000, {-1,-1}/1, {-1,-1}/-1, {100,0}/3, {$1234_5678,$9ABC_DEF0}/$1000, {3,7}/3, {6,1}/5, {9,9}/8 (hi >= S in each). Readings per case WRAP / SATURATE / EF-116 PATTERN ($FFFF_FFFE, r = lo + 2S) / WRAP OR SATURATE (the true low long is $FFFF_FFFF and came back with the true remainder: only {-1,-1}/1, true $FFFF_FFFF_FFFF_FFFF r 0) / OTHER (q*S + r = lo printed only); summary WRAP (WRAP + WRAP OR SATURATE = 13) / SATURATE (likewise) / EF-116 PATTERN / NO ONE RULE. True low longs of cases 7-19 (desk): 3, 0, 0, 0, 5, 0, $FFFF_FFFF, 1, $5555_5555, $6789_ABCD, 2, $3333_3333, $2000_0001; none is $FFFF_FFFE, so EF-116 PATTERN never collides with WRAP. QFRAC {3,7}/2, {5,11}/4, {1,0}/1 against the QDIV of the same numerator: SAME / DIFFERENT (SD:3333-3341, CSV:260-261); NO READING unless case 23 read EXACT (else the QFRAC numerator is not shown to be the QDIV one).

Empty reads: marker run (X -11, Y 10) in cog M, then `COGINIT` of cog M whose first instructions are POLLQMT, GETQX, GETQY, each timed and polled: KEPT ACROSS COGINIT / ZERO / OTHER; premise 2 clocks and QMT set (SD:3413, SD:2210), else NO READING. GETQX after QDIV (STALE 333); GETQY after QSQRT following a QMUL (EMPTY, STALE Y OF THE QMUL / NOT EMPTY with value); GETQX after QSQRT (STALE 12).

QVECTOR: (1000,0), (0,1000), (-1000,0), (0,-1000), (1000,1000), (-1000,-1000). Controls first: QROTATE (1000,0) by $4000_0000 and $2000_0000 gives |X| ~ 0, |Y| ~ 1000 and (707, |707|), each coordinate within 16 (`TOL_R`; no source states CORDIC accuracy; a 2^32-per-half-turn unit gives (707,707) and (924,383), missing by about 700 and 200) (SD:3362 gives the unit, not the direction; the direction is printed). Readings: SAME UNIT AS QROTATE counter-clockwise / clockwise (each point within 2^16 of e or -e) / HALF-TURN UNIT / OTHER; round trip QVECTOR (300,400) -> QROTATE: CONSISTENT within 4 / NOT. Every tolerance test is `abs(d) +<= tol` (unsigned), so d = $8000_0000, whose ABS stays $8000_0000, reads far.

## 5. Arm W: WAITXMT flags with no SETQ (VO-J-069, F18)
Setup: `XINIT #0,#0`; `SETQ $8000_0000` (NCO rollover every clock: $8000_0000 is multiplier 1, SD:1296; SETQ form SD:1307) before each `XINIT` of states 0-2. State 0: `XINIT $4000_0004` then `WAITX #200` (command done; XMT set, SD:2175). State 1: `XINIT $4000_0100` (256 clocks; the wait starts about 20 clocks in, so it lasts about 234, above the 200 premise) then `XCONT $4000_0004` (buffered, SD:1311; clears XMT, SD:2174). Entry point chosen and flags preset (`TESTB pre,#1 WC` / `TESTB pre,#0 WZ`, CSV:58) before an absolute `JMP D`, so nothing alters C/Z between preset and wait.

| Item | Readings | Oracle / control |
|---|---|---|
| premise P0 (state 0, POLLXMT) | C = 1 required | SD:2175 |
| premise P1 (state 1, POLLXMT right after XCONT) | C = 0 required | SD:2174 |
| premise P3 (state 3, POLLXMT where the wait would start) | C = 0 required | SD:1407 (a command buffered behind a perpetual one begins at the next NCO rollover), SD:2174-2175 |
| control event first (state 2): state 0's setup, SETQ CT+100,000, preset 1,1 | written flags 0 | CSV:321, PM:4359 ("cleared (0) if the event occurred before the timeout") |
| control timeout first (state 3): `SETXFRQ #0`, `XINIT $4000_FFFF`, `XCONT $4000_FFFF`, SETQ CT+400, preset 0,0 | written flags 1, interval 300..600 | CSV:321, PM:4359 |
| no SETQ, state 0/1 x WC/WZ/WCZ, presets 1,1 and 0,0 | CLEARED (0 from both) / SET (1 from both) / UNCHANGED (= preset) / OTHER; unnamed flag must keep its preset | silent (waitxmt.yaml:3); per-run premise: state 0 wait <= 10 clocks, state 1 >= 200 |
Interval: `t1 - t0 - pair` holds WAITXMT (and SETQ in the controls).

State 3 stops the NCO, as `test-evidence-trust-pi-sbranch-aug.spin2`'s "XMT clear" slot does. The earlier construction (`SETQ $8000_0000` before a perpetual XINIT, then `XCONT $4000_0004`) could not time out: SD:1407 says the buffered XCONT starts at the next rollover, every clock at that frequency, and runs out 4 rollovers later, so XMT would be set long before the 400-clock timeout. With frequency 0 no rollover follows the XINIT's first clock (phase = (phase & $7FFF_FFFF) + 0, SD:1290), the XCONT stays buffered, and the streamer is never ready for a new command. P3 checks this in-run. The two SETQ controls can each pass or fail: event first fails if the event-first wait writes 1 or XMT was never set (it then times out at 100,000 and writes 1); timeout first fails if the flags are written 0 or the event comes first (flags 0, interval < 300). A missed premise prints "RIG FAIL, a POLLXMT premise missed"; a missed control with every premise held prints "RIG FAIL, a SETQ control missed while every POLLXMT premise held"; the premises and the controls each have their own line.

The question's third alternative, "C/Z as the pin's state" (VO-J-069), has no arm: WAITXMT names no pin (CSV:321; its D and S fields are fixed opcode bits) and the streamer here drives none. A value that is neither written nor kept reads OTHER.

## 6. Arm A: a word or long crossing a hub long (VO-J-063, F23)
- Timing premise: WRLONG/RDLONG at offsets 0..3 and WRWORD/RDWORD at 2, 3 over eight hub phases (RDLONG sync, WAITX k, GETCT, op, GETCT; the interval holds the op). Reading: ONE MORE THAN ALIGNED in lowest and highest (CSV:14, :20) / OTHER. Explains, does not gate.
- Race: reader and writer cogs from one CT1 target (reader 400 clocks later); writer alternates A/B patterns (`$A1A2_A3A4`/`$B5B6_B7B8`, words `$A1A2`/`$B5B6`) with WAITX (i & 7); reader 40,000 reads with WAITX (3i & 7), counts A, B, torn, changes, first torn value. Writer 160,000 writes.
- Overlap (FAILS LOUDLY): reader start after writer start, reader end before writer end (signed CT differences), changes >= R/32, both runs finished; else the case prints `RIG FAIL, THE TWO COGS DID NOT PROVABLY OVERLAP` and no reading.
- Controls: aligned long (offset 0) and in-long word (offset 1) must read NO TORN VALUE (detector or pattern fault otherwise: an aligned long is one atomic entity, HM:531-532); the same offset-1 long written byte by byte (4 WRBYTEs) and the offset-3 word written byte by byte must read TORN (the detector, with the same code, can see a torn value). The aligned control cannot show a torn value from the silicon; the byte-by-byte control is the one that can.
- Cases: long at offsets 1, 2, 3; word at offset 3. Readings: NO TORN VALUE SEEN (both repeats, overlap proven) / TORN VALUE SEEN (write or read split, NOT SEPARABLE).
- Premise to state with the result: if a crossing access touches its two slices in consecutive clocks (the +1 of CSV:14/:20) and both cogs walk the slices in the same direction, a crossing read cannot land between a crossing write's halves; a NO TORN reading is then "not observable by a crossing read in the tested phases", not a general atomicity property.

## 7. RETIn in a debug ISR: NOT MEASURED
DEBUG's loader writes the debug ISR to every cog's image slot and then executes `HUBSET _hubset_` with `_hubset_ = $2003_00xx` (DBG:96-100, :121, :172): W = 1 (top 16 KB write-protected except inside debug ISRs) and L = 1 (debug enables locked until reset) (SD:2747-2761). With DEBUG_COGS = %0000_0001 only cog 0 is debug-enabled, and its ISR is the debugger (DBG:191-210; SD:2409-2431). No rig code can run inside any debug ISR in a DEBUG build, and a non-DEBUG build has no output path on a bare board without touching P62/P63. Raised as a QUESTION.

## 8. Hand traces (constructed records)
- X XORO32: seed 1 -> model `$6269_0201`/`$8490_8405` (desk: 48/48 against EF-101's log; the + variant 0/48). Hardware all 128 equal -> variant 0 128/128 -> TWO XOROSHIRO32++ STEPS. One out-of-sample value different -> 127/128, no variant 128 -> NO MODEL MATCHES. Hardware seed-1 values not EF-101's -> nE < 48 -> RIG FAIL.
- `??` byte: PASM XORO32(1) = `$6269_0201`/`$8490_8405`; `??xbv` from $01 returns `$6269_0201`, xbv = $05, neighbours $C1..$C7 intact -> BYTE STATE. xbv = $01 (not written) -> OTHER.
- SEUSSF: if f(x) = rol(x,1) ^ $8000_0001: c = $8000_0001, p(i) = i+1 mod 32, 17 checks equal -> AFFINE PERMUTATION; f(1<<3) ^ c with two bits -> NOT A PERMUTATION; one check differing -> NOT AFFINE.
- RGBSQZ: input $8000_0000 -> CSV `$8000`; measured `$0000_8000` and every output < 2^31 -> D[30:0] AS CSV:411, D[31] ZERO; measured `$8000_8000` with every y31 = x31 -> COPIES INPUT D[31].
- ALTI case 0: r = `$0BD` (xa_m's cog address) -> SUBSTITUTED; r = `$1234_5678` -> NOT. Case 3: d = xa_s's address -> SUBSTITUTED; `$ABC` -> NOT. Controls: r = 5 and r = `long[@x_ent][5]`.
- AUGS: r1 `$5A5A_4005`, r2 7 -> SECOND REPLACES; r1 `$A5A5_A005`, r2 `$5A5A_4007` -> BOTH QUEUED.
- L case 3 (PTRA--): value LB+8, PTRA 7 -> index 8, dA -1 -> AS PREDICTED; PTRA 4 -> dA -4 -> AS THE ALTERNATIVE. Write case 38 (PTRA[2]): one changed long, index 10, value `$5A00_0026` -> AS PREDICTED; two changed longs -> index -1 -> OTHER. The two runs differ -> NO READING.
- C case 7 (X X Y Y): X3 X5 Y5 Y5 -> ONE HELD; X3 X5 Y3 Y5 -> INDEPENDENT; anything else NEITHER. Delayed N = 4: X9 x5 -> ONE HELD; X3 X5 X7 X9 X9 -> INDEPENDENT. Predictions traced in Python against `c_pred` for all 23 cases (scratch): 0-6, 9-11, 14 identical under both models; 7, 8, 12, 13, 15-22 separate.
- C hold depth (`c_hpred`): N = 4, h = 2 -> start max(0, 4-2) = 2: X7 X9 X9 X9 X9. A hold-of-two machine fits h = 2 in all eight cases, not h = 1 (case 15 X5 X5 X5) nor h = 3 (case 16 X3 X5 X7 X7) -> mask %10 -> HOLDS h = 2. h = 1 equals ONE HELD and h >= N equals INDEPENDENT; case 19 (N = 8) separates h = 7 (from X5) from h = 8 (from X3).
- C EF-117 first read: case 5 read 1 = JMP + a GETQX waiting about 43 clocks for the QMUL (issued 12 clocks earlier: ADD, TJZ, GETCT, JMP); case 14 read 1 = JMP + a 2-clock GETQX; 5 > 14 passes; equal fails.
- C div case 13 {-1,-1}/1 (true $FFFF_FFFF_FFFF_FFFF r 0): q $FFFF_FFFF r 0 -> WRAP OR SATURATE (counts for both). Saturating machine: 12 SATURATE + 1 -> SATURATE (it read NO ONE RULE before). Wrapping machine: 12 WRAP + 1 -> WRAP. Case 13 q $FFFF_FFFF r 5 -> SATURATE only.
- C div case 2 not exact, every measured control exact -> case 2 prints NOT EXACT; the over-range verdict is unaffected. Case 23 not exact -> the three QFRAC readings print NO READING.
- C vec: d = $8000_0000 -> abs $8000_0000 +<= $1_0000 false -> not counted (the signed compare counted it).
- X ALTI: 3 NOT SUBSTITUTED + 1 OTHER -> NO SINGLE READING (it read CASES DIFFER before); 1 SUBSTITUTED + 3 NOT -> CASES DIFFER.
- W P3: SETXFRQ #0, perpetual XINIT, perpetual XCONT buffered -> POLLXMT C = 0 -> held; C = 1 (the XCONT started) -> every arm W verdict prints the premise RIG FAIL. W timeout first: w_to = G + 400 at `getct w_to`; t0 is G + 16 (GETCT 2, ADD 2, TJZ taken 4, TESTB 2, TESTB 2, JMP D 4); the wait times out at G + 400 -> interval about 382..390 (holds SETQ and WAITXMT), inside 300..600, flags 1 -> held.
- C fill: N = 8 X3..X17 clean, N = 9 first value X5 -> CLEAN THROUGH N = 8.
- C hub DRAIN RDLONG: period 16, rung WAITX #10 (period 16) case clean, RDLONG clean -> AS THE WAITX OF EQUAL PERIOD; RDLONG lost while the rung is clean -> DIFFERS; period 20 with no rung run at 20 -> NOT SEPARABLE (rungs exist at 10, 12, 14, 16, 18, 20, 22, 24, 26, 30 nominal).
- C div case 7 {2,7}/2: true `$1:$0000_0003` r 1; measured `$FFFF_FFFE` r `$B` -> EF-116 PATTERN; `$0000_0003` r 1 -> WRAP.
- C vec: (0,1000) angle `$4000_0012` -> within 2^16 of `$4000_0000` -> counts for counter-clockwise; `$C000_0000` -> clockwise.
- W state 0 WC: preset 1,1 -> C 0, Z 1; preset 0,0 -> C 0, Z 0 -> written 0/0, Z kept -> CLEARED. C 1 then 0 -> UNCHANGED.
- S enable race: arrivals exactly for d >= 1 over d = -20..+20 -> lo 1, hi 0 -> ENABLE BOUNDARY d0 = 1; one non-arrival at d = 3 -> hi 3 >= lo -> NOT MONOTONE. e = d - (k - 20) = 0 in every round -> spread 0, passes; e of 0 and 3 -> spread 3 -> NO READING. Every round arrived (boundary below d = -20) -> k = 0 not on the earlier side -> NO READING, boundary outside the swept offsets (it read RIG FAIL before).
- S counter control, one counter, equal legs L: even start t1 = t, tB = t + L, t2 = t + 2L -> legs L, L -> 2o 0; odd start likewise 0 -> 16 rounds one value 0, flags 0 -> held, the race verdicts proceed. Odd counter ahead by 5: even start legs L + 5, L - 5 -> 2o 10; odd start legs L - 5, L + 5 -> -10, negated 10 -> one value but |10| > 1 -> RIG FAIL: cross-cog counter premise, both boundaries NO READING. First leg 2 clocks longer: +2 and -2 -> two values -> fails. Strobe never delivered: both WAITATNs time out at T + 10,000 (flags 1 and 4) -> fails, and no cog hangs.
- S block (0,255): 255 in, 257 unchanged, 0 other -> ALL ARRIVED.
- A long offset 1: na 20,012, nb 19,988, torn 0, changes 15,000, windows nested -> NO TORN VALUE SEEN; writer ended before reader -> RIG FAIL (not overlapped). Byte-by-byte control torn 3,000 -> TORN (gate passes).

## 9. Premises only hardware can settle
- One system counter for all cogs (SD:169/SD:186, SD:2040; CSV:284 gives only "CT++ on every clock"); WAITCT1 wakes both pair cogs on target (each round checks both woke within 200 clocks, and the wake difference e varies by at most 2 clocks across rounds; neither sees a constant counter offset, which the cross-cog COGATN round trip checks first, to 2 clocks: |2o| <= 1, one value in 16 rounds, else RIG FAIL).
- Back-to-back QMUL results arrive 8 clocks apart (checked in-run by case 0's read clocks).
- The XMT flag is set while the streamer is idle after a command, clear after XCONT, and stays clear with the NCO stopped and a command buffered behind a perpetual one (premise runs P0, P1, P3).
- `??` on a BYTE/WORD variable is accepted by pnut-ts 1.55.10; what the interpreter does with it is measured.
- QROTATE's direction (printed, not assumed).
- The relative hub phase of the race cogs is varied only by the loop WAITX; the cogs' slot offsets are whatever COGINIT gives (both cog ids are printed per run).

## 10. Run sheet
Bare board, nothing attached, no pins used. Load to RAM with DEBUG; about 5 s (arm S ~0.3 s, arm A ~0.7 s, the rest is printing). No power-cycle needed (no power-up baseline is used). END line `=== END ===`.

## Not measured
RETIn in a debug ISR; sharing from odd to even; CORDIC with commands other than QMUL queued; signed QDIV forms (none exist in PASM; Spin2 operators not run); QVECTOR accuracy; WAITXMT with other streamer states; a crossing write against an aligned read of one half. One board.
