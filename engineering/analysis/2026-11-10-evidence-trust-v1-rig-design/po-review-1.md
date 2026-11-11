# P-O review 1 (fresh task-survey reader, 2026-11-11) — NOT READY

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` (55,104 B; DEBUG 254 B). Line numbers are into that file at review time. Arms X, L, C, S, A read as runnable; arm W is blocked.

**BLOCKING**
1. Arm W "timeout first" control (state 3) very likely never times out → every arm W verdict prints RIG FAIL (`w_s3` :3192-3196; `w_fq` `w_cs` `w_cx` :3260-3263; gate :1683). State 3 runs `SETQ $8000_0000`, `XINIT $4000_FFFF` (perpetual), then `XCONT $4000_0004`; SD:1405 says an XCONT behind a perpetual command begins "at the next NCO rollover", so with the NCO rolling every 2 clocks the buffered command starts at once and runs out ~8 clocks later. XMT is set well before WAITXMT (~20+ clocks of setup), the event comes first, `ck1 > 300 and ck1 < 600` fails, `ctl` goes FALSE, all six form verdicts print RIG FAIL (:1714-1715). Sibling `test-evidence-trust-pi-sbranch-aug.spin2:1130-1138` builds "XMT clear" with `SETXFRQ #0` (no rollover). Reviewer confidence ~70% (SD:1403-1405). Fix: NCO 0 in state 3 with a perpetual XCONT, as the sibling; add a POLLXMT premise run for state 3 (expect C = 0) beside P0/P1 (:1675-1676).

**SHOULD-FIX**
- S1. QDIV case 13 (`{$FFFF_FFFF,$FFFF_FFFF}/1`, cdiv :3695; classification :1491-1496; verdict :1514-1521): true quotient's low long equals the saturate value; `q == tl and r == tr` is tested before `q == $FFFF_FFFF`; a saturating machine with remainder 0 reads WRAP on case 13 → nW 1, nS 12 → "NO ONE RULE". Fix: case 13 with `q == $FFFF_FFFF and r == tr` counts as ambiguous; require 12 of 12 on the rest.
- S2. Arm S assumes a shared system counter silently (:1887, :1894): `d = gS − gR` from two cogs' stamps; the late-wake gate only bounds each stamp within 0..200 of the target, so a counter offset of tens of clocks would shift d0/d1 unflagged. Fix: gate on the spread of `d − (k − RWX)` across rounds (a few clocks), else NO READING.
- S3. QDIV gate includes hand-derived extreme cases (cdiv rows 2 and 3, gate :1506-1507): `{1,7}/2` and `{$FFFF_FFFE,$FFFF_FFFF}/$FFFF_FFFF` come from SD:3331-3346, not a measurement; a miss voids the over-range readings. Fix: gate on EF-116/EF-089 cases 0, 1, 4, 5, 6; report case 3 as its own reading.

**MINOR**
- M1. `abs(d) <= TOL_A` (:1623-1629) is wrong at d = $8000_0000 (ABS stays negative). No verdict flips today. Use an unsigned compare on a non-negative value.
- M2. ALTI (:960-966) prints "CASES DIFFER" when none is SUBSTITUTED and one is OTHER; print the OTHER count separately.
- M3. `ctmp[0]` for read 0 (:1225) includes `jmp c_e` and the `getct c_tb`; the label at :1248 ("holds one GETQX/GETQY") is false for j = 0.
- M4. :1540 prints 3 values under a 4-name label.
- M5. QROTATE control tolerance of 2 (:1614-1615) may be tight at magnitude 1000 (miss → loud RIG FAIL).
- M6. A boundary outside the swept range (:1942) reads RIG FAIL; should read NO READING, boundary outside ±20.
- M7. VO-J-069's "C/Z as the pin's state" alternative has no arm and no stated reason; add the header line (WAITXMT has no pin operand).
- M8. Header :158 "One part, N = 1" reads like a part id; say "one board".
- M9. Hold depth for delayed cases (:1303-1308) is whole-or-nothing; a hold-of-two machine reads NO SINGLE MODEL (raw values printed, recoverable).

**Known-by-design judgements:** RETIn not built — justified (DBG:96-100, :121, :172; SD:2747-2761); route as a question so it is marked NOT MEASURED, not dropped. Byte-by-byte race control — justified, gated (:2141, :2147-2149); validates a coarse tear only, NO TORN text hedges to tested phases. SETLUTS as a timing boundary — justified (`setluts.yaml:29`, `lookup_ram.yaml:85/91`). One held CORDIC result per channel — justified, supported by EF-053.

**Verified:** helper scripts (XORO32 48/48 vs 0/48; long division vs Python big-int on all 24 cases; c_pred separation); `xlog` vs EF-101 log; read-order cases 7, 9-12 by hand; RGBSQZ vs CSV:411; PTRx tables vs SD:3162-3205; `l_tab` 53×2 longs; WAITXMT SETQ semantics vs CSV:321/PM:4359; QMT/empty read vs SD:3413; CSV:14/:20; image sizes all below $1F0, no overlays; buffer indexing and canaries; fresh cog per step, repeat-twice, step limits, cogstop/canary after hung steps; arm A overlap proof (loud); arm S handshake; no pin/clock instructions; comments clean; precedence.

**Not read:** AUGS encodings of the three `##` forms in `l_tab`; SD:486, 493-498, 502, 2186-2211; EF texts beyond index rows; no timing re-measured.
