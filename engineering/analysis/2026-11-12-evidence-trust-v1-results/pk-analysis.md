# P-K cog lifecycle: analysis of the 2026-11-12 bench log

Log: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/logs/debug_261112-134124.log` (596 lines, git-ignored; line numbers below are that file's).
Rig: `.../tests/test-evidence-trust-pk-cog-lifecycle.spin2`. Design: `engineering/analysis/2026-11-10-evidence-trust-v1-rig-design/pk-design.md`.
Rows answered: VO-J-059, VO-J-060, VO-J-070, VO-J-056.
Binary: the log's download line (14) says 26,638 bytes; a fresh `pnut-ts -d -l` compile of the source (v1.55.10, in the scratchpad) wrote 26,638 bytes with SHA-256 `cca06ab978590cb770b155375691278b24af54a9d003bbcd7e44bffe9c9ac3f0`, equal to `tests/test-evidence-trust-pk-cog-lifecycle.bin`.
Listing sites (compile listing): `i_holda` $0A8, `i_holdb` $0AB, `i_selfa` $0B0, `i_selfb` $0B3.

Log layout (so every row can be found again): the 140 `RAW v ...` rows are lines 28-171 in loop order (mode, variant, sub, scenario, rep). Mode 0 = lines 28-99, mode 1 = lines 100-171, each mode = PAS sub 0 (12 rows, scenarios JMP, RUN, STOP, SELF, STOP2, NSQ, two reps each), PAS sub 1 (12), SKIP (8: JMP, RUN, STOP, SELF), REP (8), AUGS (8), AUGD (8), EVT (8 rows + 2 second-pass lines), NONE (6: RUN, STOP, SELF). Mode 0 PAS sub 0 = lines 28-39; mode 1 PAS sub 0 = lines 100-111. Baselines: cog 7 = line 26, cog 5 = line 27. A RAW row's fields are: 0 ok, 1 held, 2 dd, 3 src, 4-6 CT targets, 7-12 Goertzel reads c0x c1x c2x c0y c1y c2y, 13 xto, 14 pin, 15 trd, 16-18 b1 b2 b3, 19 leak, 20 bkd, 21.. the captures (21 skm, 22 C, 23 Z, 24 PA, 25 PB, 26 Q, 27 PTRA, 28 PTRB, 29 bkz, 30 rep, 31 bkc, 32 bkcz, 33 stalli, 34 augd, 35 DIR, 36 OUT, 37 DIRB, 38 OUTB, 39 LUT, 40-47 pops, 48 xaccX, 49 xaccY, 50 trap, 51 evt, 52-57 cf/t, 58 ctst, 59 trap2).

Counts checked: 346 `VERDICT` lines (grep -c), 43 lines containing "RIG FAIL" (12 AUG + 10 Goertzel-load + 2 "NEITHER" model lines + 12 F04 PAT/XMT + 6 `MAP F04` legends that contain the words "9 RIG FAIL" + 1 F22 = 43), 21 NO READING (18 F04 CT1..3 + 3 F21). All 140 rows have ok = held = TRUE (grep -c on `$FFFF_FFFF $FFFF_FFFF` = 140). Baselines were not stale (no stale RIG FAIL line; cog 7 LUT $FDA7_C4F9, cog 5 LUT $FD63_A81A, all eight pops 0; lines 26-27); the EF-113 gate printed 1 (line 172).

---

## 1. Summary table

| Question | Item / cell | Verdict printed | Status here |
|---|---|---|---|
| F03 / VO-J-059 | EF-113 gate (load, run/stop/self, both subs) | gate 1 (172) | passed: every overlapping EF-113 reading reproduced |
| | DIR, OUT, DIRB, OUTB, C, Z, STALLI, INT1..3 selectors, mode 0 and mode 1, 5 scenarios each (150 lines) | CLEARED | accepted |
| | PA, PB mode 0 | IMAGE ($1A6E_00A1/B1) | accepted (agrees EF-113) |
| | PA, PB mode 1 | KEPT ($DA00_00A1/B1) | accepted |
| | Q mode 0 | $1F7 (all 5 scenarios, incl. no SETQ) | accepted |
| | Q mode 1 | KEPT (running, stopped, stopped twice, no SETQ = $DA00_0051); itself = "KEPT or equals the COGINIT's SETQ value" ($5A40) | accepted |
| | LUT long, CT1, CT2, CT3 target, both modes | KEPT | accepted |
| | skip pattern, REP, both modes | CLEARED | accepted |
| | PTRA after no-SETQ COGINIT | ZERO both modes | accepted |
| | stack, added entries: running 1, stopped 2, stopped twice 3, itself 1, no-SETQ 1, both modes | KEPT with k | accepted |
| | stack cause C/Z, bits 29..20 | MATCH / ZERO (all runs) | accepted |
| | stack cause address minus site | NOT CONSTANT (hold: +1 at site A, +0 at site B); itself: CONSTANT +2 | accepted as printed |
| | stack, two COGSTOPs against one | ONE MORE | accepted |
| | pending AUGS, pending AUGD (12 lines) | RIG FAIL (control) | RIG FAIL (oracle value wrong, section 3.1) |
| | Goertzel X/Y mode 0 (12 lines) | RIG FAIL (control) | RIG FAIL (model premise, section 3.2); raw is consistent |
| | Goertzel X/Y mode 1 (12 lines) | model RUNNING TOTALS; KEPT, 5 scenarios each | accepted |
| | pending ALT, no-load start of a never-used cog | not measured | not measured (by design) |
| F04 / VO-J-060 | INT, XRL, ATN, QMT after running, stopped, itself, both modes | CLEARED | accepted |
| | the four documented flags, running and itself, both modes | COUNTS as a cog start | accepted |
| | SE1..SE4, FBW, XFI, XRO, 6 combinations each | KEPT | accepted |
| | CT1, CT2, CT3 (18 lines) | NO READING (level flag re-set by its sensor) | no reading (expected by design) |
| | PAT (6), XMT (6) | RIG FAIL (control read clear) | RIG FAIL (section 3.3) |
| F21 / VO-J-070 | load, no load cog $000, no load hub | NO READING, ruler off | no reading; further anomalies (section 3.4) |
| F22 / VO-J-056 | lock number / hold for COGSTOP, COGINIT of running cog, self-stop | RIG FAIL (control run 1) | RIG FAIL (section 3.5); the six step runs are printed raw only |

---

## 2. Per-question hand-trace

Hand derivation uses only raw fields (grep -oP windows over the RAW rows). Definitions are the rig's own (cls, verd, ctl, sform, ebit, everd).

### 2.1 F03: the EF-113 gate and the controls

* Plain-jump control (scenario JMP), mode 0 sub 0 (lines 28-29): skm $FF (no skip pattern is queued in V_PAS; the field is not used there). C 1, Z 1; PA $DA00_00A1; PB $DA00_00B1; Q $DA00_0051; DIR 3; OUT 5; DIRB 6; OUTB 3; LUT $DA00_0071; stalli 1; bkcz $0006_5402 (D[19:8] = $654 = SEL_D, D[1] = 1); eight pops $5A00_0008 .. $5A00_0001 (k = 0). Sub 1 (lines 40-41): C 0, Z 0. Mode 1 identical (lines 100-101, 112-113), with bkc $0800_1000 (see 5.5).
* Never-used cogs (lines 26-27): skm $FF, C 0, Z 0, PA $1A6E_00A1, PB $1A6E_00B1, Q $01F7, DIR/OUT/DIRB/OUTB 0, LUT $FDA7_C4F9 and $FD63_A81A (not the rig's $DA00_0071), pops all 0, REP count 1, bkcz 0, evt $E. They agree on every item the rig compares (hr TRUE), and no dirty value equals a baseline value (no INCONCLUSIVE).
* Gate: EF-113 readings (DIR, OUT, C, Z, skip, REP CLEARED; PA, PB IMAGE; Q $1F7; LUT, CT1 KEPT; stack 1, 2, 1) all read for the 4 runs of each of RUN, STOP, SELF (rows 30-35, 42-47): see items below. Gate 1.

### 2.2 F03 per item (all 4 runs of a scenario = sub 0/1 x rep 0/1; every group agreed)

Window prints of fields 21-39 for lines 28-51 and 100-123 were read; every non-JMP row shows:

| Item | Mode 0 (load) raw | Mode 1 (no load) raw | Reading |
|---|---|---|---|
| DIR, OUT, DIRB, OUTB (fields 35-38) | 0, 0, 0, 0 in all 40 non-JMP rows | 0, 0, 0, 0 in all 40 non-JMP rows | CLEARED = baseline 0 (dirty 3, 5, 6, 3 not equal to baseline) |
| C, Z (22-23), sub 0 | 0, 0 (dirty 1, 1) | 0, 0 | CLEARED |
| STALLI (33) | 0 (control 1) | 0 | CLEARED = baseline 0 |
| INT selectors ((bkcz >> 8) & $FFF) | bkcz 0 -> 0 (control $654) | bkcz 1 -> 0 | CLEARED = baseline 0 |
| PA, PB (24-25) | $1A6E_00A1, $1A6E_00B1 | $DA00_00A1, $DA00_00B1 | IMAGE / KEPT |
| Q (26) | $01F7 in RUN, STOP, SELF, STOP2 and NSQ | $DA00_0051 (RUN, STOP, STOP2, NSQ); $0000_5A40 (SELF) | $1F7 / KEPT; SELF = @recR = the SETQ value = the value set, not separable |
| PTRA (27) | $5A40 = @recR (SETQ value) in RUN/STOP/SELF/STOP2; $0 in NSQ | same | SETQ value / ZERO (SD:404) |
| PTRB (28), not a rig item | $19B0 = @i_r00 (the S of the load) | $0 = S (no load, S = 0) | raw only: PTRB = S |
| LUT (39) | $DA00_0071 | $DA00_0071 | KEPT (neither baseline holds it) |
| CT1..CT3 | T - target = 13..39 clocks for all 48 rows (CT1 fields 53-4, CT2 55-5, CT3 57-6; every difference was computed, max 39), cf = 1, evt bits 1..3 clear ($1000) | same | KEPT (form 1, within 200) |
| skip (21, V_SKIP rows 54-59, 126-131) | $FF, leak 0, beat moving ($37A -> $428) | $FF | CLEARED (premise held) |
| REP (30, V_REP rows) | 1 (control $0A) | 1 | CLEARED (premise: beat moving, not run out, dd 0; self last count 2) |

Every one of these groups is uniform over the 4 runs, so no run printed NO READING or UNSTABLE. Q SELF mode 1 is the rig's K_QSQ ("KEPT or equals the COGINIT's SETQ value"): $5A40 = @recR is both the value set and the SETQ value of the self COGINIT. Q RUN mode 1 is the separable row: the value set was $DA00_0051, the SETQ value $5A40, and the target read $DA00_0051 (KEPT, not SETQ VALUE).

Reading note on NSQ Q: the rig pre-registered ZERO for Q after the no-SETQ restart on the basis of SD:1187. That sentence ("COGINIT/QDIV/QFRAC/QROTATE executes without a preceding SETQ instruction - Q is set to zero") is about the cog that executes the COGINIT (here cog 0, via the Spin2 `org` block, `nsq()`), not the target. The target read $1F7 (load) or kept D_Q (no load). The rig's reading set (KEPT, $1F7) caught both; the ZERO branch was never a test of SD:1187.

### 2.3 F03 stack (lines 273-313, 416-456)

Pops, mode 0 sub 0 (fields 40-47, lines 28-39): JMP $5A00_0008..$5A00_0001 (k = 0); RUN $C000_00A9, $5A00_0008..$5A00_0002 (k = 1: pops 1..7 are pushes 8..2 newest first, pop 0 added); STOP $0000_0000, $C000_00A9, $5A00_0008..$5A00_0003 (k = 2); SELF $C000_00B2, $5A00_0008..2 (k = 1); STOP2 $0, $0, $C000_00A9, $5A00_0008..$5A00_0004 (k = 3); NSQ $C000_00A9, ..(k = 1). Sub 1: RUN $0000_00AB, ...; STOP $0, $0000_00AB, ...; SELF $0000_00B5; STOP2 $0, $0, $0000_00AB; NSQ $0000_00AB. Mode 1 (lines 100-123, first four pops printed) identical in every pop. The four runs of each scenario agree -> forms 1, 2, 1, 3, 1 (gate: 1, 2, 1 as EF-113).

Cause, from the CAUSE lines (274-277 etc.): entry next to the pushes = the pop at index k-1. Sub 0: $C000_00A9 = C 1, Z 1 (bits 31:30 = %11), bits 29..20 = 0, address $0A9 = site A ($0A8) + 1. Sub 1: $0000_00AB = C 0, Z 0, bits 29..20 = 0, address $0AB = site B ($0AB) + 0. Self: $C000_00B2 (site A $0B0 + 2), $0000_00B5 (site B $0B3 + 2). Verdicts re-derived: C/Z MATCH the flags at the hold (sub 0 1,1; sub 1 0,0) in every run; bits 29..20 ZERO in every run; address minus site is NOT CONSTANT for RUN/STOP/STOP2/NSQ (A: 1, B: 0) and CONSTANT 2 for SELF. STOP2 adds one entry beyond STOP (3 vs 2) -> "ONE MORE". Both modes.

### 2.4 F03 Goertzel

Mode 1 (lines 100-123): c0x c1x c2x for row 1 = $0002_FFE0 $0003_07E0 $0003_0FE0 (diffs $800, $800 -> RUNNING TOTALS), c0y c1y c2y = $0001_7FF0 $0001_83F0 $0001_87F0 (diffs $400, $400). Prediction c2 + 2(c2 - c1) = $0003_1FE0 / $0001_8FF0; reader's xaccX/xaccY (fields 48-49) = $0003_1FE0 / $0001_8FF0: KEPT. All 24 rows verified: in each, c1 = c0 + $800, c2 = c1 + $800 and xaccX = c2 + $1000 (e.g. row 24 c2x $0005_EFE0, xaccX $0005_FFE0; Y c2y $0002_F7F0, xaccY $0002_FFF0). So KEPT in every run of RUN, STOP, SELF, STOP2, NSQ; JMP control KEPT (xgrp) -> the 10 mode 1 verdicts and the two model lines stand. Also, row n+1's c0 equals row n's xacc (row 1 xaccX $0003_1FE0 = row 2 c0x $0003_1FE0), i.e. the totals ran on across all 24 mode-1 rows and, from mode 0, across the whole program: mode 0 row 24 xaccX $0002_FFE0 = mode 1 row 1 c0x $0002_FFE0. Never-used cogs read 0 (field 48 = 0 in lines 26-27).

Mode 0 (lines 28-51): row 1 (the first Goertzel burst of the program) c0x c1x c2x = $0 $07E0 $0FE0 (diffs $7E0, $800); c0y c1y c2y = $0 $03F0 $07F0 (diffs $3F0, $400). `xpred` needs c2 - c1 == c1 - c0 or c1 == c2: neither -> ok FALSE -> K_PREM; `xgrp(JMP)` returns K_PREM, `kc <> K_KEPT` -> every verdict K_RIG (lines 260-271). Rows 2-24 (c0 = previous xacc) all fit the same running-total model and xacc = c2 + $1000 / c2y + $800. See 3.2.

### 2.5 F04 (lines 459-565; raw rows 84-99, 156-171)

Event field (51), mode 0 (mode 1 identical):
* JMP pass 1 (lines 84, 86): evt $FAFF = bits 0-7 set (INT, CT1-3, SE1-4), bit 8 PAT 0, bit 9 FBW 1, bit 10 XMT 0, bits 11-15 set. Pass 2 (lines 85, 87): $000E: only CT1-3 set. Premises (fields 14, 15): pin = 1 (high before, low after), ISR count = 1 in all 16 EVT rows.
* RUN, STOP, SELF (lines 88-93, 160-165): evt $1AFE in all 12 rows = INT 0, CT1-3 1, SE1-4 1, PAT 0, FBW 1, XMT 0, XFI 1, XRO 1, XRL 0, ATN 0, QMT 0.
* NONE (lines 94-99, 166-171): evt $0000 in all 12 rows (no flag set by the common start).
* Per flag, `everd`: INT: control 1, pass 2 0, NONE 0, restart 0 -> CLEARED. XRL, ATN, QMT: the same -> CLEARED. SE1..4, FBW, XFI, XRO: control 1, pass 2 0 (so their sensors do not re-set them), NONE 0, restart 1 -> KEPT. CT1..3: pass 2 reads 1 -> K_RESET -> NO READING. PAT (bit 8) and XMT (bit 10): control pass 1 reads 0 -> K_RIG.
* MAP lines (476, 494, 511, 529, 547, 564): `2 15 15 15 1 1 1 1 9 1 9 1 1 2 2 2` = INT CLEARED; CT x3 re-set; SE1-4 KEPT; PAT RIG; FBW KEPT; XMT RIG; XFI KEPT; XRO KEPT; XRL, ATN, QMT CLEARED. Matches my derivation flag by flag.
* The four documented flags INT, XRL, ATN, QMT: STOP reads all four CLEARED (the gate; 478-493 and 531-546), so the other twelve of STOP are not gated. RUN and SELF: all four CLEARED in both modes -> "COUNTS as a cog start" (lines 477, 512, 530, 565).
* Never-used cogs: evt $0E (CT1-3 set at start because CTn = 0 at reset; line 459).

### 2.6 F21 (lines 566-578)

Printed: ok 1, GETCT pair $2 (EF-117: agrees), GETCT SETQ GETCT $0 (line 566). The rig requires pair + SETQ_CLK = 4: $0 is off -> NO READING for all three forms (lines 570, 574, 578), as the code orders its tests (the ruler test precedes the hung, mark, stability and positivity tests). A real GETCT, SETQ, GETCT cannot read 0 (GETCT 2 clocks, SETQ 2 clocks, CSV:284, :337), so the value is not a measurement.
Raw (not recorded as a reading):
* Load form (lines 567-568): t1 - t0 per phase 0..7 = $221 ($AD60_2607 for the first launch), $220, $21F, $21E, $21D, $224, $223, $222 = 545 544 543 542 541 548 547 546, four equal per phase except the first launch of phase 0 ($AD60_2607); marks all $7A6E_0001.
* Hub form (lines 575-576): $26 $25 $24 $23 $22 $29 $28 $27 = 38..34, 41..39; four equal per phase; marks all $7A6E_0002.
* Load minus hub = 507 in every phase (545 - 38, 548 - 41), i.e. 504 longs loaded at one per clock plus 3: the load form is internally consistent.
* No-load cog $000 form (lines 572-573): $E388_DD65, $FFFF_FFFF (hung), $E385_CED5 ... (negative: about -4.77e8 clocks, falling by 176..192 per launch), $2B, $FFFF_FFFF x3, $4A, $42, ..., five hung launches; marks: $7A6E_0001 in phases 0, 1, 4, 6, 7 launches but $7A6E_0002 (the hub target's mark) in 9 launches, $0000_0001 once, $5E5E_5E5E (sentinel) twice.

### 2.7 F22 (lines 579-587)

RAW rows [op step cog lock newC tryC q0C q0own try0 n1 m1 q1C q1own try1 n2 m2]. n0 = $F, m0 = $7FFF (line 24).
* Control run 1 (line 579): op LK_RET, cog 1, lock 6, newC 0, tryC 1, n1 = 9, m1 = $7FC0, n2 = 9, m2 = $7FC0. `okc := n1 == n0 and (m1 & bit) <> 0` -> 9 <> 15 -> FALSE.
* Control run 2 (line 580): lock 0, n1 = $F, m1 = $7FFF -> okc TRUE. `okctl` needs both -> FALSE -> "VERDICT F22: RIG FAIL" (581) and the step verdicts are skipped by the `next` at the top of the step loop.
* Step runs (582-587), each twice, identical pairs: COGSTOP: lock 0, newC 0, tryC 1, q0C 1, q0own 1 (= cog 1), try0 0, n1 14, m1 $7FFE, q1C 0, q1own 1, try1 1, n2 14, m2 $7FFE. COGINIT of the running worker (idle image reported): the same values. Self-stop: the same values. Per-run no-stop control (`okc`): t0c 0, q0c 1, owner 1 = w, n1 14 = n0 - 1, bit absent -> held in all six.
* Re-derived: number reading KEPT (n2 14 = n0 - 1, lock 0 absent in m2), hold RELEASED (q1C 0), consistency held (KEPT and RELEASED need try1 = 1: it is). Not printed by the rig because of the gate.

---

## 3. RIG FAIL diagnoses

### 3.1 Pending AUGS / AUGD: 12 lines (254-259, 397-402)

Rig assumed: an AUGS held at the restart gives the first `ADD`'s #S as `(K_AUGS << 9) + 255`; an AUGD gives the `WRLUT` #D as `(K_AUGD << 9) | AD_IMM` (`dirty()`, lines 877-878; constants lines 382-383).
Raw: the plain-jump control read skm $0005_A4FF (AUGS, lines 68-69 etc.: `$0005_A4FF`) and augd $0003_C2A5 (AUGD); expected $0B4B_4AFF and $0787_86A5. Restart rows read skm $FF / augd $A5 (no augmentation) in RUN, STOP, SELF, both modes; held = TRUE with the beat moving ($535 -> $63B).
Cause: premise defect in the rig (the oracle), not in the silicon. `augs #K_AUGS` encodes bits 31:9 of the constant. $5_A5A5 & $FFFF_FE00 = $5_A400, so the augmented #S is $5A400 + $FF = $5_A4FF, exactly the control's value; likewise ($3_C3C3 & $FFFF_FE00) | $A5 = $3_C2A5, exactly the control's value. The augmentation did take effect (the control reads the dirty value) but the expected value was computed as if K were already the 23-bit field.
Fix (minimal, two spots): CON lines 382-383 `K_AUGS = $B4B_4A00` (= $5A5A5 << 9) and `K_AUGD = $787_8600` (= $3C3C3 << 9); `dirty()` lines 877-878 `d := K_AUGS + 255` and `d := K_AUGD | AD_IMM`. Every `augs #K_AUGS` / `augd #K_AUGD` in the image keeps working unchanged. A re-run is needed: gated cells (the 12 AUG verdict lines) carry no reading.
Independent verdicts: none of the other F03 rows depend on the AUG variants.

### 3.2 Goertzel, mode 0: 12 lines (260-271)

Rig assumed: in the JMP control every burst of N clocks adds the same number of terms, so c1 - c0 == c2 - c1 (`xpred` line 1138, `xmodel` line 1203).
Raw: the first Goertzel burst of the program (line 28) added $7E0 = 63 terms of 32 (X) and $3F0 = 63 terms of 16 (Y); every later burst of the same length added $800 / $400 (64 terms); the third burst (128 clocks) added $1000 / $800 (128 terms).
Cause: premise defect (the model ignores a documented effect). EF-070 (served in `getxacc.yaml:29`): a burst of N clocks holds N - 1 terms and the last term is added at the first active clock of the next burst. The very first burst after power-up has no waiting term, so it reads 63 terms; every later burst reads 64 (63 + the previous burst's waiting term). Mode 1 and all rows after the first are in that steady state; the model is fine there.
Fix: prime the accumulator state so every measured burst has a predecessor: in `l_pas` (DAT, between lines 2421 and 2422, before `getxacc i_c0x`) add `mov i_gd, i_gd1` and `call #\i_gz`. (Alternative with no new burst: use the rep-1 JMP row for the model, `xacc()` line 1212 `row(V_PAS, 0, SC_JMP, lm, NREPS - 1)`, and skip the first-ever row in `xgrp`.)
Gated: the 10 mode-0 Goertzel verdicts and the two NEITHER model lines. Standing: mode-1 Goertzel (section 2.4). The mode-0 raw rows 2-24 all read the prediction exactly, so the re-run is expected to read KEPT, but that is not a recorded reading.

### 3.3 F04 PAT and XMT: 12 lines (468, 470, 486, 488, 503, 505, 521, 523, 539, 541, 556, 558)

Rig assumed: PAT set by `SETPAT` mask = match = P0, C = 0, Z = 1 (SD:2159) while P0 is high, then P0 driven low, still reads set at the control (pass 1); XMT set by `XINIT $4000_0004,#0` (SD:2175).
Raw: pin premise held (T_PIN = 1: read high before, low after; trap count 1). Control pass 1 (lines 84, 86, 156, 158) evt $FAFF: bit 8 (PAT) = 0 and bit 10 (XMT) = 0 while XFI (bit 11), XRO (12), FBW (9), SE and the four documented flags read 1; pass 2 reads 0 for both.
Cause: **unexplained** (the control did not read set, so the flag's behaviour in this construction is unknown). What the raw data say: the flag was clear at the first POLLPAT ~100 us after the match had ended, and clear for XMT ~100 us after a single XINIT. Hypotheses, not tested: (PAT) the flag follows or only fires on a transition into the match rather than latching a match that existed at SETPAT; (XMT) a lone `XINIT` leaves the command buffer empty at the moment XINIT clears XMT, so nothing sets it afterwards, and a second queued command is needed. The rig reads the control honestly; the fault is the premise that these two routes latch a set flag.
Suggested route (untested, needs its own control): PAT: pin high at SETPAT, `modcz _clr,_clr wcz` (line 2492, C = 0, Z = 0, "!=") so the event is the pin falling, then have cog 0 raise the pin again after the dirtier reads it low (a third `I_PATQ` state, lines 573-575 and 2495-2504), so the match is gone at the restart whether the flag latches or follows the level. XMT: queue a second command, `xcont i_xs, #0`, after line 2460's `xinit i_xs, #0` so the buffer empties while the streamer runs. Any such change needs the same JMP pass-1 control.
Gated: PAT and XMT cells only; the other 14 flags read their own controls and are independent.

### 3.4 F21: 3 NO READING lines (570, 574, 578); extra anomalies, unexplained

Printed cause: `trec[TR_OVH2]` = 0 (rig needs 4). That cannot be a GETCT, SETQ, GETCT measurement. Two facts bear on it: (a) in the no-load cog $000 form, the target's slot marks include $7A6E_0002 (the hub target's mark) and one $0000_0001 and some untouched sentinels (line 573); $0000_0001 is what the F22 worker writes with `wrlong #1, ptra[LR_READY]` (LR_READY = 1 = the slot's mark long), and the worker's `setq #2` / `wrlong l_num, l_p` writes 3 longs from `ptra + 8`, which is `trec[8]` = `TR_OVH2` and `trec[10]` = `tout[0]`; (b) in the cog $000 form the cog's t1 - t0 values are a constant stale time minus t0 (t1 = 0), as if `tt_ent`'s first instruction (`getct tt_t`) had not run, or tt_t read 0. In the cog image loaded from `@tt_ent`, registers 7..13 hold `th_ent` and 14.. hold `l_ent` (listing: TT_ENT $CD0, TH_ENT $CEC, L_ENT $D08), so a cog $000 start that runs past `tt_ent` would run them. I could not establish why that happened; **unexplained**. I cannot attribute `TR_OVH2` = 0 to that mechanism either (tout[0] holds $AD60_2607, not a worker write).
Also unexplained: the first launch of the load form (tout[0] = $AD60_2607).
What stands as raw: load form 541..548 (first launch excluded), hub form 34..41, each with four equal launches per phase, load - hub = 507. None of it is recorded because the ruler gate is the rig's rule and the cog $000 form shows other code answering.
Fix proposal (to find the cause on a re-run, no claim): print, per launch, the slot's long 0 and long 1 and `trec[8..10]` before and after; move the ruler results out of the slot neighbourhood (`TREC_N` 10 -> 16, `TR_OVH2` away from `TR_SLOT + 2`); put F22 before F21 in `main` (lines 493-494) so a lock leak, if F21 causes it, shows in F22's first census.

### 3.5 F22: control run 1 (line 579, verdict 581)

Rig assumed: at each F22 run the pool equals the start census (n0 = 15, m0 = $7FFF), so a returned lock shows as n1 = n0.
Raw: in control run 1 the worker's LOCKNEW returned 6 (not 0) and the census after the worker returned its lock found only locks 6..14 free (n1 = 9, m1 = $7FC0): locks 0..5 were allocated when F22 began. The start census (line 24) found all 15 free, and the pool at the end is whole again (588-589), because `repool()` (lines 1553-1566) returns every start-census number a later census lacks, at the end of each run: run 2 and every step run saw n = 15 / 14 as expected.
Cause: **unexplained**: six locks (0..5) were allocated, and not returned, by something that ran between the start census (before F03) and F22, in code that contains no LOCKNEW; the rig's own census only allocates and returns within `census()`. Candidate (not shown): the F21 anomalies in 3.4 (stray execution of `l_ent`, which does a LOCKNEW).
Fix proposal: print `census()` before the first F22 run (after line 1681), and for the control compare n1 with the pre-run census instead of the start census; put F22 before F21 (lines 493-494) to bisect.
Independent: the six step runs and the second control run each held their own no-stop control (section 2.7); the rig's printed F22 verdicts are suppressed, so no F22 reading is recorded.

---

## 4. Draft EF records

(placeholders `EF-NNN`; one record per claim width. Applicability for all: Rev C P2 board, 200 MHz (`_clkfreq 200_000_000` from the 20 MHz crystal), `pnut-ts` v1.55.10 `-d`, `.bin` 26,638 bytes, SHA-256 `cca06ab978590cb770b155375691278b24af54a9d003bbcd7e44bffe9c9ac3f0`, board power-cycled before this first load, nothing attached, pins P0..P2 and P32..P34 only; test cog 6, never-used baselines cogs 7 and 5.)

### EF-NNN (a) · After `COGINIT` with D[5] = 0 and with D[5] = 1, of a running cog, a stopped cog, a cog stopped twice, the cog itself and a running cog with no `SETQ` before the `COGINIT`, DIRA, OUTA, DIRB, OUTB, C, Z, STALLI mode and the INT1..3 selectors read as in a never-used cog (0, 0, 0, 0, 0, 0, ALLOWI, selectors 0), a pending skip pattern is gone and a REP count reads 1 — `CONFIRMED`
*KB:* `architecture/cog_state.yaml` (c_z_flags, interrupt_event_selectors, interrupt_mode, skip_pattern, rep coginit cells); `architecture/system-registers/dira-dirb-registers.yaml:109`; `architecture/system-registers/complete-system-registers-index.yaml`; `language/spin2/methods/cogstop.yaml`; VO-J-059.
*Kind:* characterization (extends EF-113 from D[5] = 0 to D[5] = 1, to DIRB/OUTB, STALLI and the INT selectors, to a twice-stopped cog and to a COGINIT without a SETQ).
*Relation to the documents:* silent for D[5] = 1 and for these items after COGINIT; INT selectors default 0 and ALLOWI default "on cog start" (`silicon-doc-text.txt:2276`, `:2343`), the documents do not say a COGINIT of a running or stopped cog is a cog start for them (`cog_state.yaml:210`, `:224`: "Not documented"); agrees with the load case of EF-113.
*Applicability:* as above.
*Coverage:* scenarios RUN, STOP, STOP2, SELF and NSQ (no SETQ), D[5] = 0 and D[5] = 1, sub-variants C = Z = 1 (sub 0) and C = Z = 0 (sub 1) for the DIR, OUT, DIRB, OUTB, STALLI, selector items, 2 repeats each (4 runs per cell); C and Z read on sub 0 only; skip pattern and REP on RUN, STOP, SELF (skip, REP variants), 2 repeats. **not tested:** a start at an address other than $000, `COGINIT` of a never-used cog without a load, other cogs than 6, other skip patterns/REP forms, the Z/C state of the first instruction beyond C and Z (WRC/WRZ), pending ALT.
*Controls:* plain jump into the reader reads every item dirty (DIR 3, OUT 5, DIRB 6, OUTB 3, C 1, Z 1, STALLI 1, selectors $654, skip $00, REP $0A); never-used cogs 7 and 5 agree on all (0, 0, 0, 0, 0, 0, 0, 0, skip $FF, REP 1); the EF-113 gate reproduced.
*Support:* single-run, n = 2 repeats x 2 sub-variants per cell.
*Verdicts:* execution completed · observation CLEARED, equal to the never-used cogs · conformance not applicable (no documented claim).
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`, log `debug_261112-134124`, lines 173-202, 238-253, 316-345, 381-396.
*Result:* `VERDICT F03 DIR P0..P2 running no load (D[5]=1): CLEARED, the never-used cogs' value $0000_0000` and the same line for each item and scenario; raw fields 35-38 0, 22-23 0, 33 0, bkcz $0 (load) or $1 (no load, selector bits 0); skip $FF; REP 1.

### EF-NNN (b) · `COGINIT` with D[5] = 1 keeps PA, PB, Q, a lookup-RAM long and the CT1, CT2 and CT3 targets; with D[5] = 0 the CT1..CT3 targets and the lookup-RAM long also survive, and the SETQ value goes to PTRA, not into the target's Q — `CONFIRMED`
*KB:* `architecture/cog_state.yaml` (pa_pb, q_register, lookup RAM, ct targets); `language/pasm2/coginit.yaml:5`; VO-J-059.
*Kind:* characterization.
*Relation to the documents:* silent on PA/PB/Q/LUT/CT after COGINIT D[5] = 1 (`cog_state.yaml:79-80`, `:310`, `:371`: "Not documented"); consistent with SD:404 (SETQ value into PTRA; cleared without a SETQ) and with `silicon-doc-text.txt:395-398` (S into PTRB: PTRB read $19B0 = S after a load and $0 = S after a no-load start at 0).
*Applicability:* as above.
*Coverage:* D[5] = 1: PA $DA00_00A1, PB $DA00_00B1, Q $DA00_0051, LUT $DA00_0071, CT1..3 fire 7..39 clocks after targets set 2.0, 2.5, 3.0 ms ahead, RUN, STOP, STOP2, NSQ (SELF: Q equals the SETQ value as well as the value set); D[5] = 0: CT1..3 fire 9..37 clocks after target and LUT $DA00_0071 (RUN, STOP, STOP2, SELF, NSQ), PA/PB take the image's $1A6E_00A1/$1A6E_00B1 and Q reads $01F7 (also with no SETQ, NSQ). **not tested:** LUT beyond one long, CT after more than 3 ms, the no-load start of a never-used cog, PTRA/PTRB beyond one value each, other cogs.
*Controls:* plain-jump control reads all dirty; never-used cogs read PA $1A6E_00A1, PB $1A6E_00B1, Q $1F7, LUT $FDA7_C4F9/$FD63_A81A, CT1..3 flags already set at start (evt $E); the dirty values equal neither.
*Support:* single-run, 4 runs per cell.
*Verdicts:* execution completed · observation KEPT / IMAGE / $1F7 as stated · conformance agrees (SD:404).
*Status:* accepted
*How proven:* same rig and log; lines 203-237, 346-380 (and rows 28-51, 100-123).
*Result:* `VERDICT F03 Q running no load (D[5]=1): KEPT, the value set before the COGINIT $DA00_0051` (SETQ value in PTRA was $0000_5A40); `VERDICT F03 Q running, no SETQ no load (D[5]=1): KEPT ... $DA00_0051`; `VERDICT F03 Q running, no SETQ load (D[5]=0): $1F7, as with a load (EF-113) $0000_01F7`; `VERDICT F03 PTRA, no SETQ load (D[5]=0): ZERO, as SD:404 says`; raw PTRB $0000_19B0 (load) / $0000_0000 (no load, S = 0).

### EF-NNN (c) · A cog's hardware stack is not cleared by `COGSTOP` or `COGINIT`; one `COGINIT` of a running cog or of itself adds one entry, `COGSTOP` then `COGINIT` adds two, two `COGSTOP`s then `COGINIT` adds three; the first entry is the cog's C, Z and the address of the interrupted instruction, the rest read 0 — `CONFIRMED`
*KB:* `architecture/cog_state.yaml` hardware_stack cells (lines 96-99); VO-J-059.
*Kind:* characterization (explains the extra entries EF-113 left open).
*Relation to the documents:* silent (the Silicon Doc names the 8-level stack, `silicon-doc-text.txt:166`, nothing about COGSTOP/COGINIT); extends EF-113 (its `$C000_0059`, `$C000_005F` and leading 0).
*Applicability:* as above.
*Coverage:* eight pushes ($5A00_0001..8), then RUN (1 entry), STOP (2), STOP2 (3), SELF (1), NSQ (1), D[5] = 0 and D[5] = 1, sub 0 (C = Z = 1) and sub 1 (C = Z = 0), 2 repeats: pops read k added entries ahead of the newest remaining pushes; the entry next to the pushes: sub 0 $C000_00A9 (C 1, Z 1, bits 29..20 0, address = hold + 1 at $0A8), sub 1 $0000_00AB (C 0, Z 0, address = hold + 0 at $0AB), self $C000_00B2 / $0000_00B5 (COGINIT address + 2); the entries after it read 0. **not tested:** which of COGSTOP/COGINIT pushes a given entry (only the counts and the STOP2 - STOP difference are measured), other hold instructions, depth beyond 3 added, interrupt cases, why the held-JMP offset is 1 at one site and 0 at the other (unexplained), other cogs.
*Controls:* plain jump reads the eight pushes with no added entry; never-used cogs read all 0.
*Support:* single-run, 4 runs per cell, identical in both modes.
*Verdicts:* execution completed · observation as stated · conformance not applicable.
*Status:* accepted
*How proven:* same rig and log; lines 272-313, 415-456 and rows 28-51, 100-123.
*Result:* `VERDICT F03 stack stopped twice load (D[5]=0): KEPT, ... this many added entries 3`; pops stopped twice `$0000_0000 $0000_0000 $C000_00A9 $5A00_0008 ... $5A00_0004`; `VERDICT F03 stack, two COGSTOPs against one load (D[5]=0): ONE MORE added entry: the second COGSTOP of a stopped cog adds one`; `VERDICT F03 stack cause, C and Z (jointly) running: MATCH the flags at the hold in every run`; `... bits 29..20 running: ZERO in every run`; `... address minus site running: NOT CONSTANT`; `... itself: CONSTANT at both sites, offset 2`.

### EF-NNN (d) · After `COGINIT` with D[5] = 1, the Goertzel accumulators keep their totals; a `GETXACC` with the streamer idle between commands does not clear them — `CONFIRMED`
*KB:* `architecture/cog_state.yaml` goertzel_accumulators (lines 393-405); `language/pasm2/getxacc.yaml`; `architecture/streamer/dds-goertzel.yaml`; VO-J-059.
*Kind:* characterization.
*Relation to the documents:* the accumulator-clearing part contradicts `silicon-doc-text.txt:1604` and `P2 Instructions v35 ... CSV:289` ("clear accumulators") for the idle streamer, as already recorded by EF-069 (agrees with EF-069 and `getxacc.yaml:25-27`); COGINIT part silent (`cog_state.yaml:399-403`).
*Applicability:* as above.
*Coverage:* SINC1 DDS/Goertzel, 3 commands of 64, 64, 128 clocks, input P0 driven high, base+0 summed, sine/cosine bytes $10/$20, reads between them; reader reads after RUN, STOP, STOP2, SELF, NSQ with D[5] = 1, 24 rows: reader's xaccX = c2x + $1000, xaccY = c2y + $800 in every row. The same constants ran on in cog 6 across the whole program (c0 of a row = the previous row's xacc). **not tested:** D[5] = 0 (gated, 3.2), a different cog (all commands ran in cog 6, so a per-cog accumulator cannot be told from one kept by the hardware across cogs; never-used cogs 7 and 5 read 0 before any Goertzel use), a non-idle streamer at the COGINIT, SINC2, XZERO.
*Controls:* plain jump reads KEPT; never-used cogs read 0.
*Support:* single-run, 24 rows.
*Verdicts:* execution completed · observation RUNNING TOTALS, KEPT · conformance violates the documented "clear accumulators" for the idle streamer (known, EF-069).
*Status:* accepted
*How proven:* same rig and log; lines 403-414 and rows 100-123.
*Result:* `VERDICT F03 Goertzel X model no load (D[5]=1): RUNNING TOTALS: a read does not clear them, against CSV:289`; `... Goertzel X (cosine) stopped no load (D[5]=1): KEPT ... $0003_9FE0`; row 1: c0x $0002_FFE0, c1x $0003_07E0, c2x $0003_0FE0, xaccX $0003_1FE0.

### EF-NNN (e) · After `COGINIT` of a running cog, of a stopped cog and of the cog itself, with D[5] = 0 and with D[5] = 1, the INT, XRL, ATN and QMT event flags read cleared and the SE1..SE4, FBW, XFI and XRO flags read as they were set before the restart — `CONFIRMED`
*KB:* `architecture/event_system.yaml` (`event_clearing` rows 0, 4-7, 9, 11-15, `cleared_on_cog_start` cells, lines 66-); `architecture/cog_state.yaml:197-198`; VO-J-060.
*Kind:* characterization and conformance (the four documented flags).
*Relation to the documents:* agrees with "Cleared on cog start" for INT, XRL, ATN, QMT (`silicon-doc-text.txt:2129`, `:2195`, `:2202`, `:2209`) and shows `COGINIT` of a running cog and of the cog itself count as a start for them; the documents are silent on the other twelve and on whether the others clear (`event_system.yaml:77-78`).
*Applicability:* as above.
*Coverage:* each flag set before the restart by its own route (INT: TRGINT1 into a counting ISR, ISR count 1; SE1..4: SETSEn "reads LUT $1FC..$1FF" then RDLUT; FBW: RDFAST + 17 RFLONG; XFI, XRO: XINIT $4000_0004,#0; XRL: XINIT $300F_0004,$1F1F_1F1F; ATN: own COGATN; QMT: GETQX with no CORDIC command), restart by cog 0 100 us later (RUN, STOP) or by the cog itself (SELF), D[5] = 0 and 1, 2 repeats. **not tested:** CT1, CT2, CT3 (level flags re-set by their sensor: no reading), PAT and XMT (control did not read set: RIG FAIL), other set-up routes, restart delay other than 100 us, other cogs.
*Controls:* plain jump pass 1 reads the flag set (evt $FAFF; 14 of 16 flags); pass 2 about 5 ms later reads it clear except CT1..3 (evt $000E): the sensors of the 12 non-CT flags do not re-set them; V_NONE (same start, nothing set) reads 0 for every flag ($0000 in all 12 rows); STOP reads the four documented flags cleared.
*Support:* single-run, 2 repeats per cell, identical in all 12 EVT restart rows.
*Verdicts:* execution completed (PAT and XMT RIG FAIL excluded) · observation as stated · conformance satisfies (the four flags).
*Status:* accepted
*How proven:* same rig and log; lines 459-565 and rows 84-99, 156-171.
*Result:* restart rows evt `$0000_1AFE` (12 of 12), JMP pass 1 `$0000_FAFF`, pass 2 `$0000_000E`; `VERDICT F04 the four documented flags running: COUNTS as a cog start: all four CLEARED`; `MAP F04 running load (D[5]=0) ... 2 15 15 15 1 1 1 1 9 1 9 1 1 2 2 2`.

No EF is drafted for VO-J-070 (F21) or VO-J-056 (F22): no accepted reading.

---

## 5. Finding candidates

5.1 `deliverables/ai/P2/architecture/cog_state.yaml:397`: `ended_by: "GETXACC clears X and Y. With a discrete XINIT, WAITXFI, GETXACC sequence the reads are running totals ..."`. The first sentence repeats the Silicon Doc statement that EF-069 and `language/pasm2/getxacc.yaml:25-27` ("clears nothing") contradict, and this run reads running totals with the streamer idle (24 of 24 rows). Candidate: reword to the idle/burst distinction.
5.2 `deliverables/ai/P2/language/spin2/methods/cogstop.yaml:75-76`: "The lock's ALLOCATION does not go free ... LOCKNEW will not hand it out again" and ":102 every LOCKNEW needs a matching LOCKRET or the number is gone until reset", `:107`. These are stated as fact while VO-J-056 says no source states it and `architecture/locks.yaml:64` says "Not documented". The raw F22 step runs read it (KEPT, released) but the F22 gate failed, so it is still unaccepted: candidate to mark as unmeasured until the re-run.
5.3 `deliverables/ai/P2/language/pasm2/getbrk.yaml:28-29` ("D[00] = 1 if the cog started in hubexec / 0 if cogexec") against raw bkcz D[0] = 1 after every no-load restart that began at cog $000 and cogexec code (rows 102-123: bkcz `$0000_0001`) and 0 after every load start ($0000_0000) and in the JMP control ($0006_5402). Raw only (the rig did not capture Z or vary S); the bit may follow D[5] rather than the start address. Candidate for a bench question.
5.4 `deliverables/ai/P2/architecture/cog_state.yaml:79-80` ("Not documented: Q after a COGINIT with D[5] = 1 or with no SETQ before it") is now measured (EF (b)); `:96-97` ("displaced by one entry", "two entries") should gain the three-entry case and the cause (EF (c)); `:59-60`, `:96`, `:167-168`, `:183-184`, `:197-198`, `:210`, `:224`, `:310-311`, `:371-372`, `:399` "Not documented ... D[5] = 1" cells are filled by EF (a)-(e).
5.5 Incidental raw, not claims: GETBRK WC D[27] (SKIP vs SKIPF mode) reads 1 in every row from the first V_SKIP row on (bkc $0800_0000 in lines 52-99, and $0800_1000 in the mode 1 PAS rows 100-123, which start with a load) and 0 in the mode 0 PAS rows 28-51 that precede it ($0000_1000); it is retained across COGSTOP and a load COGINIT in cog 6. The never-used cogs, which never ran a SKIP, read 0. Not pre-registered; whether it is a retained mode or a skip residue was not separated.
5.6 `deliverables/ai/P2/language/pasm2/coginit.yaml:5` ("A COGINIT that executes without a preceding SETQ also sets Q to zero"): this run does not exercise it (the issuer is cog 0 in Spin2 and its Q was not read). The rig's ZERO pre-registration for the target's Q was a misreading of SD:1187; the observed target Q is $1F7 (load) or kept (no load), no conflict.

## 6. Supersession / agreement

* EF-113 (COGINIT D[5] = 0 of running/stopped/itself): reproduced by the gate in every overlapping cell; nothing superseded. The new stack entries (EF (c)) extend EF-113's "what writes those entries is not established": the counts follow the COGSTOP and COGINIT events on the cog and the first entry carries C, Z and an address 0..2 from the interrupted instruction; EF-113's `$C000_0059` / `$C000_005F` have the same shape as the entries read here (`$C000_00A9` = hold + 1, `$C000_00B2` = COGINIT + 2). EF-113 itself stays frozen.
* EF-069 (GETXACC clears only in a Goertzel burst) and EF-056 (running totals; "a fresh cog's first read equals the previous cog's last read across COGINIT", cause unknown): agree; EF (d) extends them: not cleared by the no-load restart of the same cog in 24 of 24 rows; per-cog vs global is not separable here.
* EF-070 (a burst's last term lands in the next burst): explains the first-burst 63-term read that failed the mode-0 Goertzel premise (3.2).
* EF-117 (GETCT pair reads 2): agrees (line 566 pair $2).
* EF-099 (own-bit COGATN raises ATN): agrees (control pass 1 bit 14 set).
* EF-105: not exercised here (pins cleared by `pinsoff()`; no pin read).
* EF-112 (TRGINT1 under STALLI held), EF-123 (AUGS/AUGD survive cancelled instructions): not exercised; the pending-AUG cells are RIG FAIL.

## 7. Not checked, deviations

* I did not run any project gate. I compiled the source once with `pnut-ts -d -l` into `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/de1cbd16-1d26-4d65-9835-752af3fc90c9/scratchpad/pk-lst/` (pk.spin2 copy, pk.lst, pk.bin) only to take the label addresses and confirm size and hash.
* No per-row derivation was printed for every one of the 140 rows: I derived each verdict group from the uniform windows above and read the CAUSE lines the rig prints for the stack (their fields are the pop and site values the rig itself computed, cross-checked against the pops I read for modes 0 and 1).
* CT3 differences were computed for all 48 PAS rows; the AUGS/AUGD, EVT and NONE row windows for fields not listed above (e.g. fields 2-3 of every row) were read, not exhaustively compared.
* Early in the work I used a few commands with pipes (grep | cut | sed) against the log, which the dispatch rules discourage; they were read-only.
