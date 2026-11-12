# P-L design — interrupt and execution timing (F05, F06, F16)

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2`

Sources: SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; CSV = `engineering/ingestion/sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` (8-cog columns cog/LUT then hub); DBG = `engineering/ingestion/external-inputs/source-code/spin-debugger/v51/Spin2_debugger.spin2`; EF = `P2-EMPIRICAL-FINDINGS.md` / `EF-INDEX.md`.

## Common construction

- Engine at cog $000..$07F (80 longs); case overlay loaded to cog $080 (largest 270 longs, overlay D, ending $18E; limit 368 = `$1F0 − OV_ORG`, so no overlay reaches IJMP3..PB at $1F0..$1F7); LUT image at LUT $000 (203 longs), executed at $200. Hub code in `orgh`, entered and left by absolute branches / register CALLs only (EF-106).
- Hub pairs. Two hub routines whose times are subtracted pass by pass (H1 32/96 NOP and ADD sleds, H2 REP and DJNZ 8/16) are padded to one place in the eight-long hub rotation (address difference a multiple of 32 bytes); `prep()` checks this and fails the layout otherwise. The I6 hub REP case and its control are one routine (below). Under SD:3001 (a hub access waits only for its first slice, then streams) each routine's timing follows its own entry address, so the old misaligned pairs probably matched already; the padding removes the need for that model.
- Run order: every control and in-run ruler runs before the cases it gates (T; I rulers; H1 controls, then hub sleds; H2 cog REP controls, then hub DJNZ references, then hub REP; H3 references, then hub branches; I1 explicit CALLDs, then TRGINT1; I3 flag control, then CT1 cases; I5 NOP sled, then shields; I6 controls, then cases; S controls, then variants; S skip controls, then cases; F1 controls, then F5 SKIP controls, then F2/F3, then F4).
- Canaries: one long (`CAN_V`) on each side of `rec`, `tres`, `tok`, `ssb` (the worker's arm S target) and `sres`; their adjacency is checked in `prep()` before any run. Checked after every hung run (a runaway can execute data longs: SKIPF across REP, REP #3,#0, hub-patched sites) and, with the sled and template words, after the last run. Any change is RIG FAIL for every verdict.
- 8 passes per run: RDLONG of a hub long, then `WAITX k` (k = 0..7), GETCT, case, GETCT. 3 fresh workers per case. Record per pass: dt, x1..x5.
- Ruler: BASE = back-to-back GETCT, gated = 2 (EF-035 line 73 of EF-INDEX). cost = dt − BASE. A start time = what a GETCT in that slot would read; so the instruction after a GETCT g starts at g + BASE.
- Phase sweep proven by WRLONG giving 8 distinct costs (CSV:247 "3...10").
- Placeholder sleds (ADD, POLLATN/RCL) filled by cog 0 before any run and checked; NOP sleds are zero longs (NOP = $0000_0000, CSV:25), checked.

## Arm T — controls

| Control | Expected | Oracle |
|---|---|---|
| GETCT pair | 2, flat | EF-035 |
| cog NOP NOP | 4 | CSV:25 |
| cog WAITX #10 | 12 | CSV:290 "2 + D" |
| WRLONG sweep | 8 distinct per repeat | CSV:247 |
| hub BASE, NOP NOP, WAITX #10 | = cog, 4, 12 | CSV "same" |
| LUT BASE, NOP NOP | = cog, 4 | CSV:25 cog/LUT column |

Gates gCog, gHub, gLut. RIG FAIL on miss.

## Arm H — F06

**H1 sustained hub execution.** Q: clocks per instruction in sustained hub execution. Alternatives: 2 (CSV hub column "same"), more (FIFO-limited), phase-dependent. Construction: 32 vs 96 NOPs, 32 vs 96 ADD acc,#1, in hub; d = dt(96) − dt(32) per (repeat, pass). Readings: 2 PER INSTRUCTION (d = 128 everywhere), OTHER d (one common value), NO READING (varies). Controls: cog sleds 64/192 (CSV:25), LUT sleds 64/192. Hand-trace: 2/instr → 64×2 = 128 in every pass → reading 1; 3/instr → 192 → OTHER 192; FIFO stalls varying by phase → d differs between passes → NO READING with lo/hi printed. Start cost (32-sled cost − 64) printed only.

**H2 REP hidden jump in hub (SD:773).** J = (dt(REP×16) − dt(REP×8)) − 16·len. Alternatives: no cost; a full hub branch (like DJNZ taken, CSV:193 "2 or 13...20"); partial. Reference: DJNZ loops of the same bodies give dd, which holds the whole taken DJNZ, the instruction's own clocks included; J holds only what the hidden jump adds. Readings: NO COST (J = 0), AS A TAKEN DJNZ (dr = dd: each hidden jump costs a whole taken DJNZ), LESS THAN A TAKEN DJNZ (0 < J < dd − 16·len), OTHER J, NO READING (dr varies), NOT SEPARABLE (dd varies with J ≠ 0; J and the DJNZ spread printed). Controls: cog REP 1×8 = 18, 1×16 = 34, 4×8 = 66, 4×16 = 130 (CSV:257 REP 2 + CSV:25 NOPs; SD:755). Hand-trace (len 1): no cost → dr = 16 → J = 0; 13-clock reload per iteration → dr = 16 + 8·13 → J = 104 → compared with dd. Totals printed.

**H3 branches.** JMP #\ to a target whose first instruction is GETCT: cog→cog and cog→LUT references (must be flat; self-calibrated, P-A arm C settles 4/5), hub→cog, hub→LUT (SD:743), hub→hub context (CSV:426 13...20, print only). Readings: SAME AS THE COG FORM / CONSTANT n / RANGE lo..hi.

## Arm I — F05

**Rulers (in-run, flat, gated).** 32 cog ADDs = 64 (CSV:34); cog and hub ADDCT1 = 2 (CSV:169); cog and hub TRGINT1 = 2 (CSV:328), measured under STALLI so no branch falls between the GETCTs (SD:2272; EF-112: held until ALLOWI), with no ISR counted inside the interval; ALLOWI then releases the held branch (count printed only). Premise: TRGINT1 costs under ALLOWI what the ruler measures under STALLI. CSV:328 gives one cost (2); its "regardless of STALLI mode" concerns the trigger registering (EF-112), not the cost. Under ALLOWI the branch follows TRGINT1, so that cost cannot be isolated; the I1 branch readings and every TRGINT1 hold-off print the premise. Hub ADDs: H1's 2 PER INSTRUCTION. A failing ruler is RIG FAIL for itself and NO READING for each branch figure that subtracts it (cog I1/I2 need cog ADD + cog TRGINT1/ADDCT1; hub main needs H1 ADD + hub TRGINT1/ADDCT1).

**I1 TRGINT1 latency and branch.** Q: interrupt-branch clocks (cog/hub main, cog/hub ISR). Construction: GETCT t0, TRGINT1, 16 ADDs; ISR first instruction GETCT g; ISR keeps acc (=k) and IRET1. B = (g − t0 − BASE) − TR − 2k, TR the TRGINT1 ruler of the main code's memory, 2 per ADD the ADD ruler. Explicit control: GETCT t0, `CALLD reg,reg WCZ` to a GETCT; Bx = g − t0 − BASE (SD:2359 says the branch is an inserted `CALLD IRETx,IJMPx WCZ`). Premises: IRET1[19:0] = address of ADD k+1; acc = 16 after; one ISR. Readings: BRANCH AFTER k / k VARIES (the lowest k is kept for I6's TRGINT1-before-WAITX gate); TRGINT1 TO ISR lo..hi (its text names TRGINT1, the k ADDs that ran and the branch); AS ITS CALLD / CALLD PLUS n / OTHER. Hub main gated on H1 ADD = 2. Hand-trace (cog): k = 1, branch 4 → g − t0 = 2 + 2 + 2 + 4 = 10 → B = 10 − 2 − 2 − 2 = 4; explicit CALLD 4 → Bx = 4 → AS ITS CALLD. Branch 6 → B = 6 → CALLD PLUS 2.

**I2 CT1 event latency.** ADDCT1 tg, D (D = 16 + pass; CSV:169), 32 ADDs. L = g − (t0 + D). B_ct = (g − t0 − BASE) − AR (ADDCT1 ruler) − 2n. The target sweeps the two clocks of an ADD, so B_ct holds the branch plus whatever the event's place inside an ADD adds; the two cannot be separated when B_ct varies. Readings: CONSTANT / RANGE for L (n lowest/highest printed beside it); for B_ct: one value in every pass → SAME BRANCH AS TRGINT1 (I1's B for the placement is one value and equal) / OTHER; I1's B varied or absent → NO READING against TRGINT1; B_ct varies → NOT SEPARABLE (lo, hi printed). Hand-trace: event at t0+16, detection d, branch at next boundary: n ADDs run, B_ct equals I1's B when the insertion is the same; L alternates by 1 across D parity → RANGE; if the mid-ADD passes add a clock, B_ct spans two values → NOT SEPARABLE.

**I3 flag clear by the branch.** Control (INT1 off, CT past CT1): first POLLCT1 must be 1 (SD:2137); second 0 (edge) or 1 (level, SD:2137 "MSB of CT minus CT1 is 0"). ISR's POLLCT1: CLEARED / NOT CLEARED when edge; NOT SEPARABLE when level. INT flag in ISR: SET (SD:2130) / CLEAR. Pre-registered source ambiguity: SD:2137 "passes" vs its level definition.

**I4 COGATN.** Sender and receiver wait on one CT2 time; sender strobes at +40+pass. Poll form: 32×(POLLATN WC, RCL) from GETCT r0, 4 clocks/pair (CSV:309, CSV:31). With s = ts + BASE and p(i) = r0 + BASE + 4i: λ ∈ (p(i−1) − s, p(i) − s]; intersect over 24 passes. Readings: EXACT / RANGE / NO READING (empty; or a first-poll hit, lower bound open). Premises: exactly one poll bit; sled 128. ISR form: INT1 on event 14 over 32 ADDs: g − s lo..hi; ATN flag in ISR CLEARED / NOT CLEARED (edge proven by the one-bit premise, SD:2203-2204); INT flag. Hand-trace: λ = 6, strobe offsets sweep 8 values → each pass gives a 4-wide window containing 6, intersection narrows to [6,6] → EXACT 6. Assumes one system counter for both cogs (CSV:284 "CT").

**I5 deferral.** Q: does the branch wait past SETQ/AUGS/ALTD/GETCT WC (SD:2349-2351; CSV shield column: SETQ :337, AUGS :432, ALTD :141, GETCT WC :284)? CT1 swept over 8 D into 16-pair sleds. Landing slot from IRET1; odd = between a pair. Premise: the NOP sled lands on both parities (else a shield cannot show). A pass whose ISR did not run (IRET1 not recorded, d_safe not reached) is NO READING; bit 21 (GETCT diverted) is set only when an ISR ran, and read only for ALTD. Readings: DEFERS / NOT SHIELDED (count: odd landings plus IRET1-not-written passes). In flight (only when NOT SHIELDED; a reading only when every such pass reads it, else MIXED; OTHER when every such pass reads another value): SETQ NOT SEPARABLE (the MUXQ after the ISR reads Q, which the ISR's SETQ sets, so it reads arm S's Q item (whether the branch keeps Q), not the deferral; survives/lost counts print); AUGS SURVIVES ($200·(p+1)|5) / LOST (5) / LEAKS INTO THE ISR (ISR's MOV #7 augmented); ALTD SURVIVES / LOST (d_ad = pair) / LEAKS INTO THE ISR (an ISR ran and its GETCT did not write t_g) / TAKEN BY THE BRANCH (IRET1 not written; RETI1 to preset d_safe). Hand-trace: plain lands at slots 9, 10, 10, 11, 11, 12, 12, 13 (both parities); SETQ shielded → odd landings move to the next even → gap 0 → DEFERS, in flight NOT REACHABLE.

**I6 hold-off.** TRGINT1 ×20 inside REP #2,#20 (cog, hub); CT1 inside REP #1,#60; CT1 inside WAITX #200; TRGINT1 just before WAITX #200 (cog). Controls are each case's own block with no branch possible, and the block's end is the control's measured time: cog TRGINT1 NOP REP #2,#20 under STALLI = 82 (CSV:257 REP 2 + 20 × (CSV:328 TRGINT1 2 + CSV:25 NOP 2)), no ISR inside; hub the same, self-calibrated pass by pass (stable), no ISR inside; ADDCT1 + REP #1,#60 NOP, INT1 off = 124 (CSV:169 + CSV:257 + 60 × CSV:25); ADDCT1 + WAITX #200, INT1 off = 204 (CSV:169 + CSV:290 "2 + D"); TRGINT1 + WAITX #200 under STALLI = 204 (CSV:328 + CSV:290), no ISR inside.

Hub case and control are one hub routine `hi_rtg`: `CALL t_p1` (register, absolute) to a cog set-up, WAITX k, GETCT t0, REP #2,#20 {TRGINT1, NOP}, GETCT t1 (the first instruction after the block), `JMP t_p2` to a cog tail. Case: set-up `i_alw` (ends ALLOWI), tail `i_rto` (ISR count → x5, then `i_out`). Control: `i_stl` (ends STALLI), tail `i_tro`. Each set-up runs one ALLOWI and one STALLI (in opposite orders), so the two cost the same with no premise on their separate costs. Entry, REP body and every later address are the same for both, so pass k of each starts at one hub phase. The remaining premise, printed, is the I1 ruler's: TRGINT1 costs the same under STALLI and ALLOWI.

TRGINT1 before WAITX gives the discriminator the CT1 forms lack: one TRGINT1 raises the branch once, and nothing raises it again. The case reads only when I1 (cog main, cog ISR) ran at least one ADD between TRGINT1 and the branch in every pass (`kLo[0] ≥ 1`), so the WAITX began before the branch could come; else NO READING (no I1 k) or NOT REACHABLE (k = 0 in some pass). Its HELD accepts IRET1 on any of the four ADDs after the WAITX: with the WAITX counted as one instruction, I1's k decides how many run before the branch. The place prints, lowest and highest.

Readings: HELD TO THE END (one ISR, IRET1 = after block, or in the WAITX case's ADD window, ISR start ≥ block end) / LOST (no ISR) / BREAKS IN (IRET1 inside the block or ISR start < block end) / OTHER / MIXED. Pre-registered disagreement: SD:775 "ignored" (LOST) vs SD:2352 (HELD). WAITX: SD:2354 "The cog must not be stalled in any WAITx instruction" with SD:2357 (pending branch waits) → HELD; LOST would be against them. SD:2353 (STALLI active) is not a hold-off case; the rulers only use STALLI. CT1 forms cannot separate held from re-raised (I3): both CT1 verdicts print that note and name the TRGINT1 form that discriminates. Hold-off (ISR start − block end) printed.

**Debug-interrupt entry: NOT MEASURED.** DEBUG_COGS = %0000_0001 → debugger HUBSET enables cog 0 only (DBG:121, DBG:172; SD:2759-2761). Cog 0's debug ISR is the debugger: ROM save/load $000..$00F (SD:2411-2415), lock 15 wait and $010..$1F7 save/load (DBG:201-208), host I/O before exit (DBG:232-242). The ISR image is in write-protected top hub (SD:2399; DBG:94-99, :121), writable only inside a debug ISR. A BRK round trip times the debugger, not the entry. Enabling a worker's debug interrupt starts the debugger in it at every COGINIT (SD:2397).

## Arm S — saved state

Main (cog and hub) presets items, TRGINT1, 8 ADDs; cog ISR records, overwrites, sets C/Z, RETI1; main re-reads. Variants A (C1 Z0, IJMP1 bit30, ISR leaves C0 Z1), B (C0 Z1, IJMP1 bit31, ISR leaves C1 Z0); two controls, run before them, a NOP at the site with A's flag set-up (C1 Z0) and with B's (C0 Z1). P1 bit 0 selects B's flags and IJMP1 bit 31, bit 1 the NOP site (`TESTB t_p1,#0/#1 WZ`). The ISR's C and its Z each differ from the main code's, so each flag alone separates RESTORED from NOT RESTORED; the ISR sets them with `TESTB s_lcz,#1 WC` / `TESTB s_lcz,#0 WZ` (CSV:58) of a register `s_pre` loads per variant (a condition-coded MODCZ pair cannot do it: the first MODCZ changes the Z the second is conditioned on). Values chosen so every pair of readings differs.

IJMP1 carries the ISR address with bit 30 (A) or 31 (B) set. The sources give C = S[31], Z = S[30] and "PC = register S" (CSV:181, CSV:5) and are silent on whether the PC takes S[19:0] only — pre-registered as source silence; a branch that does not reach the ISR leaves its first field SENT → NO READING.

Stack drain: after the site the main code pops until it finds G, at most 7 pops (the 8-level stack, SD:166, less the engine's return); found → normal RET; not found → absolute JMP to the engine's `w_back`, so a stack the branch disturbed loses the stack reading only, not the run.

| Item | Main / ISR value | Readings | Oracle |
|---|---|---|---|
| entry C/Z | A 1,0 / IJMP1 0,1 | FROM IJMP1 / KEPT / OTHER | CSV:181 (C=S[31], Z=S[30]); SD:2359 |
| IRET1 C/Z | main's | SAVED / OTHER | SD:2294 |
| IRET1 29..20 | — | ZERO / OTHER | CSV:181 "10'b0" |
| IRET1 PC | next ADD | NEXT INSTRUCTION / OTHER | SD:2359 |
| after C/Z | main's (A 1,0 / B 0,1) / ISR's (A 0,1 / B 1,0) | RESTORED / NOT RESTORED / OTHER | CSV:188 RETI1 = CALLD …,IRET1 WCZ |
| Q | $5A5A_0001 / $1A5 | UNTOUCHED / SAVED AND RESTORED / LOST / OTHER | SD:1181-1196 |
| PA, PB, PTRA, PTRB, cog reg | distinct / distinct | same four | silent (served: "Not documented") |
| stack | G,S1,S2 / +M | UNTOUCHED / RESTORED / PUSHED BY THE BRANCH (one) / PUSHED BY THE BRANCH, MORE THAN ONE / OTHER | CSV:181 (CALLD writes D, no push) |
| FIFO (cog main) | tbl[2] read by ISR | UNTOUCHED / RESTORED / OTHER; SAME POINTER | SD:2484 (debug ISR context only) |
| CORDIC QMUL in flight | product | UNTOUCHED / LOST / OTHER | EF-117 (empty GETQX: 2 clocks, QMT) |
| INT flag in ISR | — | SET / CLEAR | SD:2130 |
| skip pattern (cog/hub, SKIP/SKIPF) | $3406 | RESUMES / LOST AT THE ISR / ISR SKIPPED / NOT SEPARABLE / OTHER | SD:780, SD:791, SD:2591-2593; pre-registered: RESUMES agrees with SD:791 (and SD:780 read as "the ISR is not skipped"); LOST AT THE ISR contradicts SD:791, agrees with SD:780 only read as "a pattern does not outlive an ISR"; ISR SKIPPED contradicts both |
| REP state | — | not reachable (I6) | SD:775, SD:2352 |
| in-flight AUG/ALT/SETQ | — | via I5; NOT REACHABLE if DEFERS | SD:2349-2351 |

Control premise: each control reads every preset after the sled (its own flags, C1 Z0 or C0 Z1; Q, PA…, FIFO tbl[2], product, pops S2,S1,G, acc 8) else RIG FAIL, so a broken B flag set-up fails the rig instead of reading OTHER or MIXED. Hand-trace (UNTOUCHED Q): ISR MUXQ reads $5A5A_0001, sets $1A5; main MUXQ after reads $1A5 → e = m, a = i → UNTOUCHED. Stack UNTOUCHED: ISR pops S2, pushes S2, M; main pops M, S2, S1, G (4) → class 1. One branch entry X: pops M, X, S2, S1, G (5) → class 3; two: M, X2, X1, S2, S1, G (6) → class 4, returns normally. After C/Z, A: main 1,0; ISR TESTB %01 → C0 Z1; RETI1 restores → 1,0 = (1−v, v) → RESTORED; not restored → 0,1 = (v, 1−v) → NOT RESTORED. B: main 0,1; ISR TESTB %10 → C1 Z0; restored 0,1 → RESTORED; not 1,0 → NOT RESTORED. Both variants read one class for one effect. Skip RESUMES: mask $CBF1, ISR markers $F; LOST (landing slot 5): mask = $CBF1 | $3400 = $FFF1.

## Arm F — F16

| Case | Readings (x1,x2,x3,x4) | Oracle / control |
|---|---|---|
| nested REP both (cog/hub/LUT) | NESTS 5,15,15,5 / INNER REPLACES 1,3,3,1 / INNER IGNORED 5,5,5,5 / BOTH CANCELLED 1,1,1,1 | EF-121; controls outer-only 5,5,5,5, inner-only 1,3,3,1 |
| ends on outer's last | 5,15,15,1 / 1,3,3,1 / 5,5,5,1 | silent |
| one-instruction inner | 5,15,5,1 / 1,3,1,1 / 5,5,5,1 | silent |
| REP #0,#5 (cog, hub) | NOTHING REPEATED 1,1 | SD:759 |
| REP #3,#0 + JMP out (cog/hub/LUT) | UNTIL THE BRANCH 7,1,0 / RAN ONCE 1,1,1 | SD:759, SD:775 |
| JMP inside REP (cog/hub/LUT) | CANCELS 1,1,1 / CONTINUES 5,5,1 | SD:775 |
| SKIP $148 across REP #2,#4 (cog, hub, cog SKIPF) | AS ENCOUNTERED 3,2,1 / BY ADDRESS 4,4,0 / LOST AT THE REP 4,4,1 | SD:883, SD:885 |
| SKIP #1 inside REP (cog, hub) | EACH PASS 0,4,1 / NOT APPLIED 4,4,1 | SD:883 |
| call forms × SKIP/SKIPF/EXECF, pattern %1001 | SUSPENDED 48,13 / NOT SUSPENDED 16,15 / OTHER | controls inline 16,15; CALL 48,13 (SD:791, SD:889); EF-109 |
| SKIPF patterns 0, $BE, $55, $3FC, $AAA | cog SKIPF AGREES (26,14,20,12,14) / OTHER; hub SKIPF AS SKIP / LEAPS / NO EFFECT / OTHER | SD:876-881; cog SKIP 26 (CSV:349, SD:780); EF-122 |

Overlaps: F4 overlaps EF-109 (CALL, CALLA, CALLB, CALLD PA under SKIP, pattern %101, cog); new here are pattern %1001, CALLPA, CALLPB, SKIPF and EXECF. F5 overlaps EF-122 (hub SKIPF with %1011_1110 reverts to SKIP); new here are pattern 0, the first-instruction skip, eight in a row, and the alternating pattern.

Hand-trace SKIP across REP (encountered): REP b0, A b1, B b2, A b3(skip), B b4, A b5, B b6(skip), A b7, B b8(skip), C b9 → A 3, B 2, C 1. By address: C at b3 skipped → 4,4,0. Call form SUSPENDED: bit1 CALL, sub 16+32, resume b2 → +1, b3 skip +2, +4, +8 → 48,13.

## Not measured
Debug-interrupt entry (above); self-COGATN attention interrupt (measured by `test-evidence-trust-pa-instruction-flow.spin2`); INT2/INT3, priority, nesting; the STALLI hold-off as a case (SD:2353); CT1 ISR in hub; deferral and CT1/WAITX hold-off in hub main; RESIx; FIFO state in hub main; nested REP deeper than two; SKIPF across REP in hub/LUT; call forms in hub/LUT. One part.

## Re-run amendments 2026-11-12
Purpose: settle the two I4 timings that the first run held ("COGATN to flag" EXACT 2, "COGATN to ISR" 8..9) because the sender's GETCT offset from its target was never printed. Every other arm is unchanged in behaviour; no pins, no clock change.

**Sender (cog code).** Before it releases the receiver, the sender runs two rulers in its own cog: r1 = GETCT pair interval (must equal BASE, 2), r2 = GETCT, `COGATN #0` (strobes no cog), GETCT interval (must equal r1 + 2, CSV:340). Per pass it also writes the target it waited for, beside the GETCT it already wrote. The sender block is longer (29 longs) and the sender code grows by 24 longs, so every hub address after it moves by 96 bytes, a multiple of 32.

**Printed per run and case (poll form, then ISR form).** `RAW I4 poll|ISR sender rep, rulers GETCT pair, COGATN gap` (rep, r1, r2); `RAW I4 sender GETCT rep n` (8 stamps); `RAW I4 sender target rep n` (8 targets); `RAW I4 sender GETCT less target rep n` (8 offsets); then `I COGATN sender: GETCT less its target, lowest, highest`.

**Verdict.** s = the sender's GETCT + r1 (the sender's own GETCT interval, not the receiver's BASE); every pass is corrected by its own measured stamp.
- RIG FAIL: a run finished and a sender ruler missed (r1 <> BASE, or r2 <> r1 + 2).
- NO READING: a run hung, a pass did not see exactly one poll set, the sled did not cost 128, a strobe seen by the first poll, or the passes' bounds do not overlap (poll); an ISR did not run inside the sled, IRET1 did not name the next ADD, or the ADDs did not all run (ISR). Never counts toward EXACT.
- OTHER: the sender's GETCT is not one offset from its target in every pass (lowest, highest print).
- EXACT n (n and the sender's offset print): the poll bounds meet (poll), or the lowest and highest g - s are equal (ISR).
- RANGE a..b: otherwise.
The attention-flag and INT-flag verdicts are unchanged and do not use the sender's stamps.

**What a reader can now do from the log alone.** Offset = printed GETCT less printed target; the poll bounds follow from the receiver's raw lines (f1 pattern, f2 r0) and the printed GETCT; the ISR figure from f1 + f4 less the printed GETCT less r1.

**Layout.** The object's method table grew by one entry (4 bytes, the new print routine); the sender's 24 added longs are padded so each later hub address keeps its place in the eight-long rotation, and the variables after the sender block and its copy grow by whole multiples of 8 longs. Hub pair distances re-read from `pnut-ts -d -l`: h_s32/h_s96 $A0, h_a32/h_a96 $A0, h_r1a/h_r1b $20, h_r4a/h_r4b $40, h_d1a/h_d1b $20, h_d4a/h_d4b $40, each equal to the first run's, so `prep()`'s check (low 5 bits of the ORed distances) passes. Every symbol after the sender moved by the same $64 bytes (the engine's, before it, by $4), so no distance between hub routines changed. The variables' addresses move with a different offset from the code's, which only re-pairs which pass meets which hub phase; the eight passes still sweep all eight. DEBUG data 342 B (230 B before).

**Header note.** The CT1-in-WAITX window is unchanged (IRET1 at the first ADD after the WAITX); one instruction later prints OTHER and is pre-registered as LATE BY ONE, read from the raw lines.
