# P-A design — instruction flow and cog (Visit 1, bare board, no pins)

Rig: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pa-instruction-flow.spin2`
Build: `pnut-ts -d <rig>` exit 0; `.bin` 23,423 bytes; DEBUG data 131 of 15,872 bytes (listing line "DEBUG data:" from `pnut-ts -d -l`, the `.lst` then removed).

Revision after review: (1) arm A mask and arm C summaries gain an all-OTHER branch (and arm C an all-unstable NO READING branch) instead of MIXED; (2) hub CALLB gains the (unaligned, +1) case HB_U1, so "both" is measured for CALLB as for CALLA, not assumed additive; (3) the WRLONG sweep gate cites CSV:247 and prints each repeat's distinct count on its own line; (4) arm B gains a SETQ→PTRA positive control (case 8, Q = $0001_2340); (6) the no-SETQ stale-Q caveat is stated in the header.
Clock `_clkfreq = 200_000_000` (house setting, crystal + PLL, as the p1 program). No pins.

Abbreviations: SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; CSV =
`engineering/ingestion/sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` (file line);
DS = `.../p2-datasheet/p2-datasheet-text.txt`; HM = `.../p2-hardware-manual/p2-hardware-manual-text.txt`;
PM = `.../pasm2-manual/pasm2-manual-text.txt`; INT = `engineering/ingestion/external-inputs/source-code/spin-interpreter/v55/Spin2_interpreter.spin2`;
EFL = `hardware-verification/P2-EMPIRICAL-FINDINGS.md`. Served = `deliverables/ai/P2/`.

## Shared machinery

- Supervisor cog 0 (only cog with DEBUG). Workers: fresh cog per step, DONE last, `STEP_MS` = 50 ms limit, hung → reported.
- Spin2 `COGATN(mask)` passes the full 32-bit value to `COGATN x` (INT:1109). Spin2 `COGINIT(d,s,p)` is `SETQ w` + `COGINIT x,y WC` (INT:1103-1104); arm B uses inline PASM instead so SETQ can be absent.
- Arms C/D timing: interval Δ = GETCT-after − GETCT-before. **Base** = Δ of back-to-back GETCT, measured each run (EF-035 measured 2; the rig does not assume it). cost = Δ − base. Each case runs 8 passes (K = 0..7: hub read of the slot long, `WAITX K`, GETCT, case, GETCT) × 3 repeats in fresh cogs. Per case per repeat: lowest, highest, distinct-count; `stab` = all repeats finished with identical lowest and highest; `flat` = stab and lowest = highest.

## Arm A — COGATN

### A mask — D[15:8] on the 8-cog part (VO-J-071)
- **Sources.** SD:2020 "16-bit value in which bits 0..15 represent cogs 0..15 … 16 attention strobe outputs … OR'd". CSV:364 "D[15:0]". DS:682-684 "the D operand's lower 8 bits". PM:1846 "(lower 8-bit pattern)", PM:1853 "Dest bit positions 7:0". None says what a bit for an absent cog 8..15 does on the 8-cog part. Served: `language/pasm2/cogatn.yaml:8-9`, `architecture/cog_attention.yaml:24-27` give both statements.
- **Alternatives.** IGNORED (bits 8..15 drive strobes no cog receives); ALIASED (bit 8+n reaches cog n, e.g. a 3-bit cog decode of the composite); anything else.
- **Oracle.** No source fixes the value for b ≥ 8: this is the question, both readings pre-registered. Controls follow SD:2020 for bits 0..7 and EF-099 for the self bit.
- **Method.** 7 listener cogs + cog 0 (all 8). Per case: phase++ ; every cog `POLLATN` (clear; SD:2202-2204); supervisor waits for all 7 acks; `COGATN(mask)`; wait 100 µs; every cog `POLLATN WC` and reports. Structural (handshake), not a race (lesson two-cog-race-rigs): clear precedes ack precedes strobe precedes read.
- **Cases.** 0; 1<<n, n=0..15; $FF00 (18).
- **Controls.** mask 0 → vector 0 (negative: no spurious attention). mask 1<<n, n=0..7 → vector exactly 1<<n (positive, per lane; n = supervisor's id is the EF-099 self strobe). Any miss → RIG FAIL. All eight cogs running (have = $FF) else RIG FAIL.
- **Readings.** Per upper case: class 1 IGNORED (vector 0), 2 ALIASED (1<<(b−8); $FF00 → $FF), 0 other. Arm: 9×IGNORED → IGNORED; 9×ALIASED → ALIASED; 9×class 0 (nI = nA = 0) → OTHER; else MIXED (raw lines). A listener timeout → NO READING.
- **Reachable.** IGNORED needs only that the absent strobe lines go nowhere; ALIASED needs a decode that folds bits; both are physical possibilities the documents leave open; MIXED if the fold is partial.
- **Hand-trace.**
  - Record R1 (IGNORED): avec = [0, 1,2,4,8,$10,$20,$40,$80, 0×8, 0]. ctl: avec[0]=0 ✓, avec[k]=1<<(k−1) k=1..8 ✓. k=9..17: a_up(8..16, 0) = 1 each → nI=9 → "IGNORED". ✓
  - R2 (ALIASED): avec[9..16] = 1,2,4,…,$80; avec[17] = $FF. a_up(b, 1<<(b−8)) = 2; a_up(16,$FF)=2 → nA=9 → "ALIASED". ✓
  - R3 (MIXED): as R1 but avec[12] = 8 (bit 11 → cog 3): nI=8, nA=1 → MIXED. ✓
  - R4 (RIG FAIL): avec[0] = 1 (spurious) → ctl FALSE → RIG FAIL before any reading. ✓ Also avec[3] = 0 (bit 2 lost) → RIG FAIL. ✓
  - R5 (hang): a_case returns −1 → hung → NO READING (checked first). ✓
  - R6 (OTHER per bit): avec[9] = $81, rest IGNORED → a_up(8) = 0, nI = 8, nA = 0 → not 9, not (0,0) → MIXED. ✓
  - R7 (all OTHER, repeated-identical class): avec[9..16] = $FF each (every cog), avec[17] = $80 → a_up = 0 for all nine → nI = 0, nA = 0 → OTHER (not MIXED). ✓
  - R8 (two-way split, nI + nA = 9): avec[9..12] = 0, avec[13..16] = 1<<(b−8), avec[17] = 0 → nI = 5, nA = 4 → MIXED. ✓

### A interrupt — does a self strobe raise the attention interrupt (VO-J-071 open part; EF-099 covers the flag)
- **Sources.** SD:2020 strobe causes "an 'attention' event for POLLATN/WAITATN and interrupt use"; SD:2290 interrupt source 14 "Attention requested by other cog(s)"; SD:2053 event 14 "requested by another cog or other cogs". EF-099: self strobe sets the flag (four detectors), interrupt untested. Served: `cogatn.yaml:26`, `cog_attention.yaml:49` "Not documented: whether a self strobe also triggers an attention interrupt".
- **Alternatives.** INTERRUPTS (self strobe is the same event the interrupt sees); FLAG ONLY (the interrupt path excludes the cog's own strobe, as "other cog(s)" could be read); NEITHER (arming INT1 changes the flag path); other counts.
- **Oracle.** The documents conflict in wording (SD:2020 vs SD:2290); no value is fixed → both pre-registered.
- **Method.** Worker: `IJMP1 = isr` (count++, RETI1), `POLLATN` clear, `SETINT1 #14`. Windows are a DJNZ loop of 1,000 passes (interruptible: SD:2354 excludes WAITx, SD:2352 REP). Phases: (n0) no strobe; (c1,f1) self strobe; (c2,f2) cog 0 strobes after the worker posts READY, worker reads after HDONE + window; (c3,f3) `SETINT1 #0`, clear, self strobe. Three fresh workers.
- **Controls.** n0 = 0 (negative); c2 ≥ 1 (positive: the rig sees an attention interrupt); premise c3 = 0 and f3 = 1 (INT1 off: no ISR, flag set = EF-099 reproduced). Any → RIG FAIL.
- **Readings.** c1 = c2 → INTERRUPTS (plus sub-line: f1 = f2 in every repeat → "flag after the ISR same as other cog's", else "differs"); c1 = 0, f1 = 1 → FLAG ONLY; c1 = 0, f1 = 0 → NEITHER; else OTHER. Repeats differ → MIXED; any hang → NO READING.
- **Reachable.** Each follows from a distinct wiring of the self strobe into the event / interrupt logic; none is excluded by the rig.
- **Hand-trace.** (n0,c1,f1,c2,f2,c3,f3)
  - (0,1,0,1,0,0,1)×3 → not RIG; c1=c2 → INT; all three INT → INTERRUPTS; f1=f2 → "same". ✓ (repeated-identical record)
  - (0,0,1,1,0,0,1)×3 → c1≠c2, c1=0, f1=1 → FLAG ONLY. ✓
  - (0,0,0,1,0,0,1) → NEITHER. ✓
  - (0,2,1,1,0,0,1) → c1≠c2, c1≠0 → OTHER. ✓
  - (0,0,1,0,0,0,1) → c2<1 → RIG FAIL. ✓; (0,1,0,1,0,0,0) → f3=0 → RIG FAIL. ✓
  - varying: repeat 0 INT, repeat 1 FLAG, repeat 2 INT → not same → MIXED. ✓
  - one repeat hung → NO READING (checked before RIG). ✓

## Arm B — COGINIT S → PTRB width, SETQ → PTRA (VO-J-072)
- **Sources.** SD:395-398 "This 32-bit value will be written into the target cog's PTRB register"; CSV:258 (row 234) "S[19:0] sets hub startup address and PTRB of cog. Prior SETQ sets PTRA of cog."; SD:404 SETQ "32-bit parameter"; "If no SETQ is used, the target cog's PTRA register will be cleared to zero". HM:447 PC is 20 bits. Served `language/pasm2/coginit.yaml:5` serves both PTRB statements.
- **Alternatives.** PTRB FULL (= S) vs LOW20 (= S[19:0]) vs other; PTRA after SETQ FULL vs LOW20 vs other; no SETQ: 0 (SD:404) vs other; a start that fails when S has bits above 19 (DID NOT START).
- **Oracle.** Conflict SD:398 vs CSV:258 (a standing bench reason, AUTHORITATIVE-SOURCES §1.5.1); values computed from the case's S and Q, not assumed.
- **Method.** Inline PASM `[SETQ q] / COGINIT d,s WC`. Started cog's first instructions: `WRLONG PTRB,##H_REC+4`, `WRLONG PTRA,##H_REC+8`, DONE, self-stop. Load form (D=COGEXEC_NEW, S=@p_ent|hi) and hub-exec form (D=HUBEXEC_NEW, S=@p_hent|hi).
  | k | form | S bits 31..20 | SETQ |
  |---|---|---|---|
  | 0 | load | 0 (control) | none |
  | 1 | load | $A5A | $C3C3_C3C3 |
  | 2 | load | $5A5 | none |
  | 3 | load | bit 20 | $0018_0000 (bits 19, 20) |
  | 4 | load | bit 31 | $8000_1234 |
  | 5 | hub | 0 (control) | $3C3C_3C3C |
  | 6 | hub | $A5A | $C3C3_C3C3 |
  | 7 | hub | bit 31 | none |
  | 8 | load | 0 (SETQ control) | $0001_2340 |
- **Controls / premises.** k=0, k=5 and k=8 report and PTRB = S (the rig reads PTRB; FULL and LOW20 coincide there) else NO READING / RIG FAIL. k=8: PTRA = Q with Q below bit 20, where FULL and LOW20 coincide (the SETQ→PTRA path works at all) else RIG FAIL; its S and Q must have no bits above 19 else RIG FAIL. Every test S and Q differs from its low 20 bits (so FULL ≠ LOW20) else RIG FAIL. @p_hent ≥ $400 (else S would be a cog address) else RIG FAIL. Distinct S per case, so a stale PTRB from a previous use of the cog shows as OTHER.
- **Readings.** `B PTRB load form` over k=1..4 and `B PTRB hub-exec form` over k=6..7: all FULL / all LOW20 / all DID NOT START / else OTHER. `B PTRA after SETQ` over k=1,3,4,5,6: all FULL / all LOW20 / else OTHER (a SETQ case not reporting → NO READING). `B PTRA without SETQ` over k=0,2,7: all 0 → ZERO, else OTHER. A non-zero PTRA there may be a Q left by an earlier SETQ in cog 0's interpreter rather than a departure from SD:404; it reads OTHER with raw values (the safe direction), never a width. k=8 is excluded from both PTRA reading sets (it is the control).
- **Reachable.** FULL if PTRB is a full register write; LOW20 if the S path is 20 bits wide; both plausible from the sources. DID NOT START only if the start address used bits above 19 (HM:447 makes it unlikely, but it is printed, not forced).
- **Hand-trace.** S0=@p_ent=$1234 (example), hub base $1300.
  - FULL: bpb = [$1234, $A5A0_1234, $5A50_1234, $0010_1234, $8000_1234, $1300, $A5A0_1300, $8000_1300, $1234], bpa[8] = $0001_2340, bok all TRUE. ok ✓, controls ✓; b_form(1,4): b_cls each = FULL → nF=4 → FULL. ✓ PTRA bpa = [0,$C3C3_C3C3,0,$0018_0000,$8000_1234,$3C3C_3C3C,$C3C3_C3C3,0] → nQ=5, nF=5 → FULL; nZ=3=nN → ZERO. ✓
  - LOW20: bpb[k] = S & $F_FFFF; b_cls: v≠x, v = x&$FFFFF → LOW → LOW20. ✓ PTRA bpa[1]=$3_C3C3, [3]=$8_0000, [4]=$1234, [5]=$C_3C3C, [6]=$3_C3C3 → nL=5 → LOW20. ✓
  - DID NOT START: bok[1..4] FALSE → nH=4 → DID NOT START (load). ✓ (PTRA nQ<5 → NO READING.)
  - Mixed: bpb[1] full, bpb[2] low → OTHER. ✓
  - Control fail: bpb[0] = $5E5E_5E5E (SENT) with bok[0] TRUE → RIG FAIL. ✓; bok[5] FALSE → NO READING. ✓
  - PTRA no SETQ: bpa[2] = $C3C3_C3C3 (stale Q) → nZ=2 ≠ 3 → OTHER. ✓
  - SETQ control fails: bpa[8] = 0 (PTRA never taken from Q) with bok[8], bpb[8] = bs[8] → "RIG FAIL, the SETQ control's PTRA is not the Q", before any PTRA width reading. ✓; bok[8] FALSE → NO READING. ✓
  - The control is excluded from the counts: in the FULL record nQ counts k=1,3,4,5,6 only (lookupz row 0,1,0,1,1,1,1,0,0) → nQ = 5; nN counts k=0,2,7 (row 1,0,1,0,0,0,0,1,0) → nN = 3. ✓

## Arm C — first instruction after a taken branch: 4 or 5 clocks (VO-J-073)
- **Sources.** SD:286 "the first instruction following the branch will take at least four clock cycles". HM:394 and HM:438, DS:622 "at least five". CSV:426 (row 402, JMP #A) and CSV:341 (row 317, JMP D): 4 clocks cog; CSV:198 (row 174, TJZ) "2 or 4"; CSV:25 (row 1, NOP) 2; CSV:290 (row 266, WAITX) 2 + D. HM:395 a cancelled instruction after a branch "at least five". SD:351 hub branch minimum 13, +1 if not long-aligned; HM:394 "13 or 14". Served: `architecture/cog.yaml:18,219`, `language/pasm2/concepts/cog_hub_execution.yaml:62` and others serve both 4 and 5.
- **What is observable.** GETCT intervals give the cost of a sequence, not how it splits between the branch and the next instruction. So each form is the branch followed by a NOP at its target, then GETCT: cost = branch + first instruction.
- **Readings (cost of branch + first instruction).**
  - 6 FOUR — CSV 4-clock JMP + 2-clock NOP, equally SD:286's 2-clock branch + 4-clock first instruction.
  - 7 FIVE — 2-clock branch + HM:438/DS:622 5-clock first instruction.
  - 8 FOUR ADDED — CSV 4 + SD 4 counted separately.
  - 9 FIVE ADDED — CSV 4 + HM 5 counted separately.
  - else OTHER; a form not flat → NO READING for that form.
  Arm reading over the five forms (JMP #rel, JMP #\abs, JMP D, TJZ taken, JMP to a cancelled `if_c` first instruction with C clear): all the same named reading → that reading; all C_OTHER with one common cost → "OTHER, all forms cost the same unrecognised value" (with that cost); all C_OTHER with differing costs → "OTHER, every form cost an unrecognised value, not all the same"; all C_NR → NO READING; else MIXED.
- **Controls.** base flat; NOP NOP = 4, WAITX #10 = 12, WAITX #11 = 13 (CSV:25, CSV:290; #11 vs #10 proves 1-clock resolution), each flat; WRLONG sweep 8 distinct values in every repeat (the passes reach every hub phase; CSV:247, `WRLONG {#}D,{#}S/P`, gives `3...10*` in cog execution, eight values — cited in the gate's comment and the header). Each repeat's distinct count is printed on its own line ("CD cog WRLONG sweep: distinct costs in repeats 0, 1, 2"), so a RIG FAIL here names which repeat fell short. Nearby: TJZ not taken + NOP must cost less than every taken form else RIG FAIL; read 4 (CSV TJZ 2 + NOP 2) or OTHER. Second instruction: JMP→NOP NOP − JMP→NOP = 2 → NORMAL else OTHER. A wrongly fallen-through TJZ or a wrongly taken not-taken TJZ writes interval 0 (shows as OTHER/RIG FAIL). A cancelled instruction that ran sets t0 = 0 → huge interval → OTHER.
- **Hub.** JMP D hub→long-aligned hub NOP: lowest cost 15 → MIN 13 (SD:351, CSV JMP hub 13 + NOP 2); 16 → MIN 14 (HM:394); else OTHER. Highest ≤ 22 → WITHIN (CSV 20 + 2) else ABOVE. Gated on the hub controls (hub base = cog base, hub NOP NOP 4, WAITX 12/13, each flat).
- **Reachable.** 6 and 7 are the two documents' totals; 8, 9 the additive readings; each is an integer the pipeline could produce.
- **Hand-trace.** base=2.
  - FOUR: tmn=tmx=8 for J_REL..J_CAN, all repeats → flat, cost 6 → C_FOUR ×5 → same → "C: FOUR". J_NT tmn=tmx=6 → cost 4 < 6 ✓ → "4". J_TWO 10 → 8−6=2 → NORMAL. ✓
  - FIVE: all 9 → cost 7 → FIVE. ✓; FOUR ADDED 10 → 8; FIVE ADDED 11 → 9. ✓
  - MIXED: J_REG cost 6, others 7 → r≠r0 → MIXED. ✓
  - All OTHER, one cost: all five flat at 12 → cost 10 → C_OTHER ×5 → same, r0 = C_OTHER, eqc TRUE → "OTHER, all forms cost the same unrecognised value … 10". ✓ (J_NT 4 < 10 passes the gate first.)
  - All OTHER, differing: costs 10, 10, 11, 10, 12 → all C_OTHER → same TRUE, eqc FALSE → "OTHER, every form cost an unrecognised value, not all the same". ✓
  - All NO READING: every form tmn 8 tmx 9 → c_read = C_NR ×5 → same, r0 = C_NR → "NO READING, every form varied". ✓ (minT = 6 from the lowest values; J_NT 4 < 6 so the gate passes and this branch is reached.)
  - Mixed NR and named: J_REL C_NR, others C_FOUR → r0 = C_NR, r≠r0 → MIXED. ✓
  - WRLONG gate: tdc = 8, 8, 7 → dmin 7 → "RIG FAIL, the phase sweep did not reach eight hub phases"; the distinct line shows 8 8 7. ✓
  - Varying (repeat-to-repeat): J_ABS repeat 1 lowest 9, others 8 → stab FALSE → flat FALSE → C_NR for that form → not same → MIXED (form line "NO READING"). ✓
  - Varying within a repeat (phase dependent): J_REL tmn 8 tmx 9 → not flat → NO READING form. ✓
  - RIG FAIL: J_NT cost 6, min taken 6 → 6 ≥ 6 → RIG FAIL. ✓ Controls: NOP NOP cost 5 → gCog FALSE → "C: NO READING, controls did not pass" (CD line says RIG FAIL). ✓
  - Hub: HJ_A tmn 17 tmx 24 stable → hm 15 → MIN 13; hx 22 → WITHIN. ✓ tmn 18 → MIN 14; tmx 25 → ABOVE. ✓

## Arm D — CALLA/CALLB +1: PTRx straddle or target alignment (VO-J-074)
- **Sources.** CSV:344-347, 428-429 (rows 320-323, 404-405): CALLA/CALLB 5...12 * cog, 14...32 * hub; RETA/RETB 11...18 * / 20...40 *; header CSV:14 "* +1 if crosses hub long". PM:1671 "+1 clock cycle if target address isn't long-aligned in Hub RAM". CSV:427 CALL 4. SD:351 hub branch +1 if target not long-aligned. Served `language/pasm2/calla.yaml:22`, `callb.yaml:24`, `reta.yaml:13` serve both.
- **Alternatives.** STRADDLE (a PTRx not long-aligned makes the hub long access cross a long: +1); ALIGNMENT (an unaligned hub-exec target: +1); BOTH; NEITHER. In cog execution the target is a cog address, so only STRADDLE can apply there; the hub cases separate the two.
- **Oracle.** "crosses hub long" (CSV) and "target address isn't long-aligned" (PM) each name a cause; neither fixes which; differences are computed from measured costs, not assumed.
- **Method.** PTRx = slot + o (slot long-aligned in VAR). Cog: `CALLA #\t_tg` (o=0..3), `CALLB #\t_tg` (o=0,1), `RETA`/`RETB` with the return long placed at slot+o and PTRx = slot+o+4 (o as CALLA/CALLB). `CALL #\t_tgc` control. Hub: one caller each, `CALLA D` / `CALLB D` / `JMP D` with D = @h_ta (aligned) or @h_tu (one byte past a long, 64 bytes on: same bank; premise checked at run time). CALLA and CALLB each run all four (target, offset) cases: (A,+0), (A,+1), (U,+0), (U,+1) — HA_A0..HA_U1 and HB_A0..HB_U1 — so "both" is measured for each form, never computed as s + a.
- **Premises.** each call case's long at PTRx after the last pass, masked to 20 bits, = the return address (c_calla_r / c_callb_r cog address; @h_calla_r / @h_callb_r hub); layout premise; cog and hub controls as arm C.
- **Readings.** Cog per form (CALLA, CALLB, RETA, RETB): every offset's lowest and highest cost minus offset 0's = 1 → STRADDLE +1; = 0 → NO STRADDLE COST; else OTHER; any repeat instability or bad return long → NO READING. Over CALL: CALLA +0 lowest cost − CALL cost = 1 → +1 OVER CALL (CSV 5 vs 4) else OTHER (value). Hub per form: s = lowest(A,+1) − lowest(A,+0), a = lowest(U,+0) − lowest(A,+0), b = lowest(U,+1) − lowest(A,+0), for CALLA and CALLB alike: (1,0,1) STRADDLE ONLY, (0,1,1) ALIGNMENT ONLY, (1,1,2) BOTH, (0,0,0) NEITHER, else OTHER. Hub JMP: U − A = 1 → +1 (SD:351); 0 → NO ALIGNMENT COST; else OTHER.
- **Reachable.** Each corresponds to a distinct hardware cause; none is forced by the rig. The 1-clock resolution control (WAITX #10/#11 in cog and hub) shows a +1 can be seen.
- **Hand-trace.** base 2.
  - Cog STRADDLE: QA_0 tmn 7 tmx 14 (cost 5..12), QA_1..3 tmn 8 tmx 15, all repeats; tpr&$FFFFF = $54 (c_calla_r) → okA; sm=sx=1 → all1 → STRADDLE +1. ✓ (repeated-identical)
  - Cog NONE: QA_1..3 = 7/14 → all0 → NO STRADDLE COST. ✓
  - Cog OTHER: QA_1 8/15, QA_2 7/14 → neither → OTHER. ✓; QA_1 tmn 8, tmx 14 → sm 1, sx 0 → OTHER. ✓
  - Varying: QA_2 repeat 2 tmn 9 → stab FALSE → NO READING. ✓; tpr = SENT → wrote FALSE → NO READING. ✓
  - Over CALL: Q_CALL flat 8 (cost 6), QA_0 cost 7 → v=1 → +1 OVER CALL. ✓ v=0 → OTHER 0. ✓
  - Hub: HA_A0 lowest 20, A1 21, U0 20, U1 21 → s1 a0 b1 → STRADDLE ONLY. ✓; A1 20, U0 21, U1 21 → ALIGNMENT ONLY. ✓; A1 21, U0 21, U1 22 → BOTH. ✓; all 20 → NEITHER. ✓; A1 21, U0 21, U1 21 → (1,1,1) OTHER. ✓
  - Hub JMP: HJ_A 15, HJ_U 16 → +1. ✓
  - Hub CALLB, non-additive: HB_A0 20, HB_A1 21, HB_U0 21, HB_U1 21 → (s,a,b) = (1,1,1) → OTHER (before the change, b = s + a = 2 would have forced BOTH). ✓
  - Hub CALLB, BOTH measured: HB_A0 20, A1 21, U0 21, U1 22 → (1,1,2) → BOTH. ✓
  - Hub CALLB, HB_U1 unstable (repeat 2 lowest 23) → stab FALSE → okA FALSE → NO READING. ✓; HB_U1 long at PTRx = SENT → wrote FALSE → NO READING. ✓

## What this program does not measure
COGATN bits 16..31 and the immediate form; attention latency; INT2/INT3 on attention; PTRB with S bit 19; COGINIT of a named cog; LUT execution; hub RETA/RETB; RETA/RETB alignment in hub; hub PTRx offsets other than +1. One part, N = 1. (CALLB's straddle-plus-alignment case is now measured, so it is not listed.)

## Readings left open by design
Arm C's FOUR reading cannot say whether the 6 clocks are 4+2 or 2+4: GETCT intervals do not show the split. The verdict text says so.
