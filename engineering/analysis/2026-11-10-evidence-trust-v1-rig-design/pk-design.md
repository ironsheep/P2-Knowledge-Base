# P-K cog lifecycle: design (F03, F04, F21, F22)

Rig: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`
Sources: SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; CSV = `.../p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv`;
PM = `.../pasm2-manual/pasm2-manual-text.txt`; DBG = `engineering/ingestion/external-inputs/source-code/spin-debugger/v51/Spin2_debugger.spin2`.
Base: EF-113 (rig `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p2-cog-lifecycle.spin2`), EF-117 (GETCT pair 2), EF-099 (self COGATN), EF-120.

## 0. Pins and safety
- P0..P2: DIRA %011 / OUTA %101 (V_PAS). P0 also the Goertzel input (driven high by the dirtier) and the PAT pin (driven by cog 0 alone, V_EVT).
- P32..P34: DIRB %110 / OUTB %011 (V_PAS).
- Run-time guards: DIR/OUT values ANDed with PA_MASK/PB_MASK; PAT mask ANDed with PA_MASK; Goertzel D[27:24] and D[22:19] cleared (ANDN G_PIN).
- Goertzel input block is P0..P3 by construction (pppp = 0, SD:1563); only base+0 summed (S[15:12] = %0001, SD:1565-1583), dddd = 0 (SD:1421). P3 is neither written nor summed (raised as a QUESTION).
- PINCLEAR P0..P2, P32..P34 after every F03 run (also after a hang), at start and end. A stopped cog's DIR/OUT no longer reach a pin (EF-105).
- Locks: DEBUG holds lock 15 allocated (DBG:77-83). Start census n0/m0; after every F22 run every m0 number missing from a new census is LOCKRETed (SD:3686); end census must equal start.

## 1. F03 construction (EF-113's, extended)
One image is reader and dirtier. Reader capture order (cog addresses from the listing): $000-$007 8 ADDs (skip detector; also the AUGS detector), WRC/WRZ, PA, PB, MUXQ (Q, before any RDLUT/GETXACC, SD:1184-1185), PTRA/PTRB, PTRA 0 -> image's record (SD:404), GETBRK WZ raw, REP site $014 + block $015..$01A, GETBRK WC raw, GETBRK WCZ (C = STALLI, D[19:8] selectors, SD:2527-2545), WRLUT #AD_IMM,#$0F1 + RDLUT (AUGD detector), DIRA/OUTA/DIRB/OUTB, LUT $0F0, 8 POPs, GETXACC (CSV:289), CALL poll block (16 x POLLxxx WC, CSV:295-310), 5 ms CT1..3 watch.
Common dirtier start (deliberate initial state, LUT exec): ALLOWI; SETINT1..3 #0; SETSE1..4 "writes LUT $1FC..$1FF" (SD:2247, never done); CT1..3 targets +$4000_0000; SETPAT #0,#1 (never matches, SD:2159); XINIT #0,#0 (SD:1405); RDFAST #0; DIR/OUT A and B 0; poll all 16 flags clear.
Scenarios: JMP (plain jump into the reader: positive control), RUN (cog 0 restart 100 us after READY), STOP, STOP2 (two COGSTOPs), SELF, NSQ (cog 0 COGINIT with no SETQ; V_PAS only). Restart mode LOAD (D[5]=0) or NOLD (D[5]=1 at cog $000; RAM retained, PM:1911). NREPS = 2. Baselines: reader alone in never-used cogs 7 and 5.
Hold sites (listing, revised build): A $0A8 (C=Z=1, sub 0), B $0AB (C=Z=0, sub 1); self COGINIT A $0B0, B $0B3. Image ends $1BB; LUT code 144 longs.
CT watch keeps the first fire only (CMP cfN,#0 WZ; IF_C_AND_Z GETCT / MOV cfN,#1), so a level-set CT flag cannot move the recorded time.

## 2. State items

| Item | How set (dirty) | How read | Readings (pre-registered) | Oracle / expected for controls |
|---|---|---|---|---|
| DIR P0..P2 | MOV DIRA %011 (masked) | MOV DIRA | KEPT / CLEARED (= never-used) / OTHER | JMP = %011; load gate CLEARED (EF-113) |
| OUT P0..P2 | MOV OUTA %101 | MOV OUTA | same | JMP = %101; gate CLEARED |
| DIRB P32..P34 | MOV DIRB %110 | MOV DIRB | same | JMP = %110; no source -> self-calibrated by baselines |
| OUTB P32..P34 | MOV OUTB %011 | MOV OUTB | same | JMP = %011 |
| C, Z | MODCZ at hold (sub 0: 1,1) | WRC/WRZ first after the detector | same | JMP = 1; gate CLEARED |
| PA, PB | MOV $DA00_00A1/B1 | MOV | KEPT / IMAGE ($1A6E_00A1/B1) / ZERO / CLEARED / OTHER | gate IMAGE (EF-113) |
| Q | SETQ D_Q before hold; self: SETQ @recR before COGINIT | MOV #0, MUXQ ones (SD:1191-1194) | KEPT / $1F7 / ZERO / SETQ VALUE (@recR, the restarting COGINIT's SETQ: Spin2_interpreter v55 :1103-1104; RUN/STOP/STOP2) / KEPT OR SETQ VALUE (SELF: the value set is the self COGINIT's own SETQ, not separable) / CLEARED / OTHER | gate $1F7 (EF-113); NSQ ZERO = SD:1187; the separable "kept" test is RUN, no load (value set D_Q, COGINIT's SETQ @recR) |
| LUT long | WRLUT $DA00_0071 at $0F0 | RDLUT | KEPT / ZERO / OTHER (no reset reference: never-used LUT is garbage) | gate KEPT; INCONCLUSIVE if equal to either baseline |
| CT1, CT2, CT3 targets | ADDCTn +2.0/2.5/3.0 ms | first-fire time in 5 ms window; flag at start from the polls | form KEPT (fired within 200 clk of target) / CLEARED (no fire, as baselines) / OTHER (form 0 or 3) | JMP KEPT; CT1 gate KEPT (EF-113) |
| STALLI mode | STALLI | GETBRK WCZ C | KEPT / CLEARED / OTHER | JMP 1; SD:2343 default ALLOWI = 0 |
| INT1..3 selectors | SETINT1..3 #4,#5,#6 (SE1..3, never-firing configs) | GETBRK WCZ D[19:8] | KEPT ($654) / CLEARED / OTHER | JMP $654; SD:2276 default 0 |
| Goertzel X, Y | 3 commands (P0 summed, LUT $070..$073 = $1020_0000); reads c0,c1,c2; 3rd (2N) unread | GETXACC + MOV next-S | KEPT (prediction) / LAST READ (c2) / ZERO / OTHER; model printed: ONE SUM PER READ (c1=c2<>0, pred 2c1; oracle CSV:289 "clear accumulators": cleared by each read or by XINIT, not separated) or RUNNING TOTALS (c2-c1=c1-c0<>0, pred c2+2(c2-c1), against CSV:289), else premise fail | JMP must read KEPT; timeouts (WAITXFI with SETQ, SD:2084) fail the premise |
| Stack | 8 PUSHes D_STK+1..8 | 8 POPs | KEPT with k added (k=0..3) / CLEARED (all 0) / OTHER | JMP k=0; gate k=1,2,1 (EF-113 RUN/STOP/SELF) |
| Stack cause | sub 0 C=Z=1 at site A/self A; sub 1 C=Z=0 at B/self B | entry next to the pushes: C,Z bits, bits 29..20, address - site | three verdicts over all runs: C and Z MATCH / DO NOT MATCH (compared jointly: 11 vs 00, a C/Z swap is not seen); bits 29..20 ZERO / NOT ZERO; address - site CONSTANT (offset) / NOT CONSTANT; NO READING if any run lacks an added entry | hypothesis from EF-113's raw ($C000_0059 = C,Z + hold+1; $C000_005F = self+2) |
| STOP2 vs STOP | two COGSTOPs | added count | ONE MORE / THE SAME / OTHER | tells whether a COGSTOP of a stopped cog adds an entry |
| Skip pattern | EF-113 SKIP loop ($FFFF_FF84); self SKIP $FFFF_FFF1 | detector skm | KEPT (0..254) / CLEARED (255) / OTHER; premise heartbeat + leak 0 | JMP skm<255 and both baselines 255 (EF-113) |
| REP | EF-113 REP #3 x 1,000,000; self REP #6 x 20, COGINIT on pass 2 | rpc delta (rpc - rp0) | KEPT (>1) / CLEARED (1) / OTHER; premise count moving, not run out; self last count 2 | JMP = 10, baselines 1 (EF-113) |
| Pending AUGS | AUGS #$5A5A5, loop of register-only ADD/WRLONG/POLLATN/JMP D | first ADD's #S: skm = (K<<9)+255 | KEPT / CLEARED (255) / OTHER; SELF: NOT KEPT (start-clear vs COGINIT taking it not told apart) | JMP: COGATN releases the loop, JMP D into reader, must read KEPT |
| Pending AUGD | AUGD #$3C3C3, same loop | WRLUT #$0A5,#$0F1 then RDLUT: (K<<9)\|$0A5 | KEPT / CLEARED ($0A5) / OTHER | JMP must read KEPT |
| PTRA, no SETQ | (NSQ) | MOV PTRA before the fallback | ZERO (SD:404) / OTHER | printed reading |
| Pending ALT | not constructible | - | NOT MEASURED: ALT applies to the next instruction executed; no hold has one pending; a self COGINIT would itself take it | - |
| No-load start of never-used cog | not constructible | - | NOT MEASURED: no image in RAM | - |

Alternatives named per item: KEPT vs CLEARED-to-power-up vs taken-from-image (PA/PB) vs load-count (Q) vs zero.
Reachability: every reading reachable (each is a distinct value; INCONCLUSIVE guards collisions). Values only printed: GETBRK WZ/WC/WCZ raw, PTRB, trap counts, dirtier GETBRK in V_EVT.

## 2a. Baselines
RAW NOTE printed: cogs 7 and 5 are the power-up reference only after a power-cycle before the load. At the end the rig runs `k_mark` in cogs 7 and 5 (LUT $0F0 = D_LUT, eight pushes of D_STK + 1, self-stop). A baseline whose LUT long is D_LUT or whose pops include D_STK+1..8 is stale: bok0/bok1 cleared, RIG FAIL printed, and every CLEARED reading becomes NO READING (never-used cogs disagree / no reference), so the EF-113 gate fails and F03 prints RIG FAIL. Limit: this catches a re-run without a power-cycle only if a reset leaves LUT and stack in place (not sourced); the banner covers the rest.

## 3. EF-113 gate
Load, RUN/STOP/SELF, both subs, NREPS 2: DIR/OUT/C/Z CLEARED, PA/PB IMAGE, Q $1F7, LUT KEPT, CT1 KEPT, skip/REP CLEARED, stack 1/2/1. Any other -> every F03 verdict RIG FAIL (raw printed).

## 4. F04 events (V_EVT, V_NONE)

| Flag (bit) | Set route (cite) | Read |
|---|---|---|
| INT (0) | TRGINT1 into i_trap1 ISR (SD:2130); premise ISR count 1 | POLLINT WC (CSV:295) |
| CT1..3 (1..3) | GETCT, ADDCTn #16, WAITX #64 (SD:2137) | POLLCTn WC (CSV:296-298) |
| SE1..4 (4..7) | SETSEn "this cog reads LUT $1FC..$1FF", RDLUT each (SD:2240-2246) | POLLSEn (CSV:299-302) |
| PAT (8) | cog 0 holds P0 high; SETPAT mask=match=P0, C=0 Z=1 (SD:2159); cog 0 then drives P0 low and holds it; premise pin high then low | POLLPAT (CSV:303) |
| FBW (9) | RDFAST #1 + 17 RFLONG (DJNZ loop, not REP, in LUT exec) (SD:2168) | POLLFBW (CSV:304) |
| XMT XFI XRO (10..12) | XINIT $4000_0004,#0 (SD:1327, :2175, :2182, :2189) | POLLXMT/XFI/XRO (CSV:305-307) |
| XRL (13) | XINIT $300F_0004,$1F1F_1F1F (SD:1323, :2196) | POLLXRL (CSV:308) |
| ATN (14) | COGATN own bit (EF-099) | POLLATN (CSV:309) |
| QMT (15) | GETQX with no command (SD:2210, EF-117) | POLLQMT (CSV:310) |

Set-up premises that gate (RIG FAIL for that flag, every scenario): PAT needs the pin read high before and low after cog 0's change (T_PIN = %01) in every V_EVT run; INT needs the ISR trap count = 1 (T_TRD) in every V_EVT run. These are counted in the code (everd), not only printed.
CT1..CT3: SD:2137, :2144, :2151 give the set condition as "MSB of CT minus CTn is 0" — a level holding 2^31 clocks after the target. If the flag follows it, pass 2 reads it set and CT1..3 print NO READING (re-set by its sensor): expected, not a rig fault.
Controls: JMP pass 1 must read the flag set (positive); JMP pass 2 (~5 ms later, same reader again) must read it clear (not re-set by its sensor) else NO READING for that flag; V_NONE same scenario+mode reads it set -> SET BY START (negative control: start after use with nothing set); never-used cogs' flags printed.
Readings: KEPT / CLEARED / SET BY START / NO READING (hung, disagree, re-set) / RIG FAIL (control, premise) / gated.
Documented four (INT, XRL, ATN, QMT; SD:2129, :2195, :2202, :2209): STOP must read CLEARED else the other twelve of STOP (that mode) print gated RIG FAIL. RUN/SELF: four CLEARED -> COUNTS as start; four KEPT -> DOES NOT COUNT; else MIXED / NO READING.

## 5. F21 construction
Launcher (PASM worker, COGEXEC_NEW, must not be cog 6): per form (load / no load at cog $000 / no load at hub), phase k = 0..7, 4 launches: RDLONG (fix hub rotation place), WAITX k (CSV:290), GETCT t0, SETQ slot, COGINIT (SETQ kept adjacent so PTRA reaches the target, SD:404); wait the slot (1 ms timeout, then COGSTOP and HUNG). Target's first instruction GETCT, WRLONG it, then a mark (TT_MAGIC; hub form TT_MAGIC+1), COGID, COGSTOP.
Rulers (in-run): GETCT pair = 2 (EF-117); preamble GETCT, SETQ #0, GETCT = pair + 2 (SETQ 2 clocks, CSV:337); either off -> NO READING. Value = t1 - t0 - preamble = clocks from the start of the COGINIT instruction to the target's GETCT; nothing of the launcher's GETCT or SETQ remains in it.
Readings per form: CONSTANT n / RANGE lo..hi with 8-phase map / NO READING (launcher hung, ruler not 2, launch hung, phase's 4 launches differ) / RIG FAIL (mark wrong, value <= 0). No source figure (coginit.yaml:131 / pasm2 coginit.yaml:24 "Not documented"; CSV:258 gives only the issuer's 2...9).

## 6. F22 construction (VO-J-056)
Worker: LOCKNEW (CSV:268) -> LOCKTRY (CSV:270) -> record -> READY. Census = LOCKNEW until C=1, note numbers, LOCKRET each (CSV:268-269).
Per run: pre-step no-stop control (LOCKREL WC query taken + owner = worker, SD:3700/CSV:271; cog 0 LOCKTRY fails, SD:3688; census n0-1 without L); step = COGSTOP by cog 0 / COGINIT of running worker (idle image) / worker self-stop; post: query, cog 0 LOCKTRY (released if taken), census.
Readings: number RETURNED (L in census, n0) / KEPT (absent, n0-1) / OTHER; consistency: RETURNED needs LOCKTRY fail (unallocated, SD:3688), KEPT+RELEASED needs LOCKTRY success, else OTHER. Hold RELEASED (SD:3688, :3698) / HELD — claimed only for a number that stays allocated. For a RETURNED number the post-step LOCKREL WC is printed as a plain reading ("NOT READ AS A HOLD", with its C): no source says what the query reports for an unallocated lock.
Control: worker LOCKRETs before stop -> census shows L (n0). NREPL 2; two runs must agree.

## 7. Hand traces (constructed records)
- DIR: JMP all %011 -> ctl ok; RUN all 0, baselines 0,0 -> hr, rv 0 -> cls: 0 <> %011, not PA/PB/Q/LUT, hr, 0 == rv -> CLEARED. Repeat-identical: same. Varying: one run %011 -> grp K_UNST -> NO READING. All %111 -> OTHER $7.
- PA load RUN: all $1A6E_00A1 -> KEPT? no; IMAGE -> K_IMAGE (gate expects IMAGE). No-load: $DA00_00A1 -> KEPT.
- Q SELF load: dirty @recR; read $1F7 -> K_LOADC (gate). Q SELF no load: read @recR -> cls KEPT -> remapped K_QSQ "KEPT or equals the COGINIT's SETQ value". Q RUN no load: read D_Q -> KEPT (separable); read @recR -> not dirty, not image/$1F7/0, not baseline $1F7 -> OTHER -> remapped K_QSV "SETQ VALUE". Q NSQ read @recR -> stays OTHER (no SETQ there). Q NSQ read 0 -> ZERO (SD:1187).
- CT1: cf1=1, t1-td = 16 -> form 1 -> KEPT; cf1 = 0 -> form 2 -> == baseline form 2 -> CLEARED; flag at start -> form 3 -> OTHER.
- Stack RUN sub 0: pops [$C000_00A9, D8..D2] -> form 1 -> e $C000_00A9: CZ %11, bits 29..20 0, offset $0A9-$0A8 = 1; sub 1 [$0000_00AC, ...] -> CZ 00, offset 1 -> MATCH, ZERO, CONSTANT 1 (three lines). STOP [0, $C000_00A9, D8..D3] -> form 2, e = 2nd pop -> same three. Offsets 1 vs 2 -> MATCH, ZERO, NOT CONSTANT. Sub 1 entry $4000_00AC -> DO NOT MATCH, ZERO, CONSTANT. Entry $C010_00A9 -> MATCH, NOT ZERO, CONSTANT. One run form 0 -> NO READING. JMP [D8..D1] -> form 0 (control).
- Baseline stale: bse0 LUT = $DA00_0071 -> stale -> bok cleared -> DIR RUN load: val 0, hr FALSE -> K_NOREF -> gate expects K_CLR -> gate fails -> F03 RIG FAIL. Baseline pops all 0, LUT $081D_28A8 -> not stale.
- F21: ruler 2, preamble 4; launches all 519 -> 515 -> CONSTANT 515. Preamble 5 -> NO READING (ruler off).
- F22 (revised: kh := K_LAST whenever ka <> KEPT):
  RETURNED: q1 0, try1 0, n2 n0 with L -> ka CLR, kh LAST -> "RETURNED" + "NOT READ AS A HOLD, C 0"; q1 1 -> same, C 1 (no HELD claim).
  RETURNED but try1 1 -> ka OTHER (consistency), kh LAST -> "OTHER" + "NOT READ AS A HOLD" (no RELEASED/HELD printed for a possibly returned number).
  KEPT: q1 0, try1 1, n2 n0-1 without L -> ka KEPT, kh CLR -> "KEPT" + "RELEASED"; q1 1, try1 0 -> "KEPT" + "HELD".
  KEPT but q1 0 and try1 0 -> ka OTHER, kh LAST -> "OTHER" + plain reading.
  OTHER: n2 n0-2 -> ka OTHER, kh LAST -> plain reading.
- Goertzel model: c0 x, c1 = c2 = 2048 -> ONE SUM PER READ line; c0 H, c1 H+2048, c2 H+4096 -> RUNNING TOTALS line; c1 2048, c2 3000, c0 0 -> NEITHER, verdicts RIG FAIL.
- AUGS: JMP skm = ($5A5A5 << 9) + 255 = $0B4B_4AFF -> equals dirty -> ctl ok; RUN 255 -> CLEARED; SELF 255 -> NOT KEPT.
- XACC CLEARS: c0 x, c1 = c2 = 2048 -> pred 4096; read 4096 KEPT, 2048 LAST READ, 0 ZERO. RUNNING: c0 H, c1 H+2048, c2 H+4096 -> pred H+8192.
- Event XMT: JMP pass1 1, pass2 1 -> K_RESET (NO READING). INT: JMP 1/0, trap 1, NONE 0, STOP 0,0 -> CLEARED. V_NONE FBW 1 -> SET BY START.
- F21: 32 values all 515, ruler 2 -> 513 each -> CONSTANT 513; phase 3 reps 515,515,516,515 -> NO READING.
- F22 STOP: q0 1/w, try0 0, n1 14 (n0 15), q1 0, try1 1, n2 14 -> KEPT + RELEASED (consistent). q1 0, try1 0, n2 15 with L -> RETURNED.

## 8. Run sheet notes
Power-cycle, then load to RAM with DEBUG; ~5 s; nothing attached; cogs 5 and 7 must not have run anything since power-up.

## 9. Re-run amendments 2026-11-12
Basis: `engineering/analysis/2026-11-12-evidence-trust-v1-results/pk-analysis.md` (3.1-3.5), `pi-pk-second-read.md`, `event-premise-design.md` §4. Build: `pnut-ts -d` v1.55.10, 27,909 bytes, SHA-256 `fc1da672770c539265ce2a3496c39932ae00732e6827fc97b613b989c7f5818d`; DEBUG data 1,041 of 15,872 bytes (listing). P-K is still the FIRST load after a power-cycle (cogs 5 and 7 are the baselines); a re-run needs a power-cycle again. Pins unchanged: P0..P2, P32..P34, restored by `pinsoff()`; no clock change.

- **Pending AUGS / AUGD oracle (§2 rows, §7 AUGS trace).** `AUGS #K` carries K[31:9]. `K_AUGS` = `$B4B_4A00` (= `$5A5A5 << 9`), `K_AUGD` = `$787_8600` (= `$3C3C3 << 9`); `dirty()` returns `K_AUGS + 255` = `$0B4B_4AFF` and `K_AUGD | $0A5` = `$0787_86A5`. The first run's plain-jump control read `$0005_A4FF` / `$0003_C2A5` = (old K & `$FFFF_FE00`) + immediate, so the augmentation worked and only the expected value was wrong. The bin carries `$FF05A5A5` (AUGS) and `$FF83C3C3` (AUGD).
- **Goertzel priming (§2 Goertzel row).** `l_pas` runs one burst of G_D1 before `getxacc i_c0x`; its two reads (`xprime`: X, Y) go to record longs 106-107, stored run longs 99-100, and print as `RAW   xprime` after every V_PAS run. A burst of N clocks holds N-1 terms and the last lands in the next burst (EF-070), so with a predecessor c1-c0 = c2-c1 (64 terms) in every row. Expected: the first run's xprime reads the 63-term value (`$07E0` / `$03F0` if the accumulator started at 0); later runs' xprime is the running total.
- **F04 PAT (§4 PAT row).** Cog 0 holds P0 LOW before the COGINIT (was high). The event cog reads P0 (expect 0), `SETPAT` mask = match = P0 with C=0, Z=1 (false now), `waitx #16`, request 1: cog 0 drives P0 high (answers 2 first, then drives); the event cog waits for it, `waitx #32`, reads (expect 1); request 3: cog 0 drives P0 low and holds it (answers 4, then drives); reads again (expect 0). `I_PIN` bits 0/1/2 = those three reads, premise `%010` (was `%01`). The answer is stored before the pin moves so the event cog's next request cannot be overwritten. P0 was already the PAT pin; no pin added.
- **F04 XMT (§4 XMT row).** `SETXFRQ $8000_0000`, `XINIT $4000_0100,#0` (256), `XCONT $4000_0004,#0` queued, `waitx #400` replace `XINIT $4000_0004` + `waitx #64`. XFI and XRO are still set (by the command run-down), so their cells keep their route's meaning but not their exact set-up: the XFI/XRO set-up is no longer the lone 4-rollover command (`event-premise-design.md` §4.2 says unaffected; this run is what shows it).
- **F04 set-up check (§4 gating).** Each event run's existing `GETBRK WC` (taken after all set-ups, before the hold, clears nothing) is now a gate: PAT needs bit 8 set; XMT needs bits 10 and 11 set, in every JMP/RUN/STOP/SELF run of the mode. A miss reads the new `K_SUF` ("RIG FAIL, the set-up's GETBRK did not show the flag set before the hold", MAP code 20) for that flag only; the raw `bkd` field (20) of every RAW row shows the bits. The pass-1 POLL control stays.
- **F22 before F21; census (§5, §6).** `main` runs F03/F04, F22, then F21. `POOL census ... free locks, mask` prints before F22, between F22 and F21 and after F21. When the F22 returned-lock control fails the step lines still print as `F22 RIG FAIL (control) raw lock number / hold`; with the control passing they print as before.
- **F21 record (§5).** `trec` (F21) and `lrec` (F22) are separate arrays: the two records share no buffer. The only route from F22's worker into F21's record is the worker's code running under F21's PTRA: its `setq #2; wrlong` writes PTRA+8..+16 and `wrlong #1, ptra[1]` writes the mark. In the first run those addresses were `trec[8]` = the preamble ruler, `trec[9]`, and `trec[10]` = `tout[0]`. Now the rulers sit at `trec[12]` and `trec[13]`, `trec[8..10]` are a pad that nothing in the rig writes, and `TREC_N` is 16; `tout` no longer follows the record. F21 prints the rulers, the pad, the whole record, and the S each form launches at (`@tt_ent`, 0, `@th_ent`) with `@l_ent`. This isolates the ruler; it does not explain why other code answered in the no-load forms.
- **Layout.** `REC_N` 108, `TL` 101 (new longs appended: RAW rows 0-59 unchanged), `L_N` 192 (LUT code is 163 longs, ends below `$1E0`), 13 pad longs after `l_end` so `tt_ent` and `th_ent` keep their hub phase (`$D50`, `$D6C`; `$CD0`, `$CEC` before; byte address mod 64 = `$10`, `$2C`, checked in `tables()`). No method was added, so the DAT image and `@i_r00` (`$128`) and the hold sites (`$0A8`, `$0AB`, `$0B0`, `$0B3`) are unchanged.
- **Hand traces.** AUGS JMP: skm `$0B4B_4AFF` = dirty, control ok; RUN reading 255 = CLEARED. AUGD JMP: `$0787_86A5`. PAT: pin `%010`, bkd bit 8 = 1 -> pass-1 reads the flag; bkd bit 8 = 0 -> PAT `K_SUF`, no other flag changes. XMT: bkd bits 10 and 11 = 1, else `K_SUF` (XFI is not gated by the XMT check).
