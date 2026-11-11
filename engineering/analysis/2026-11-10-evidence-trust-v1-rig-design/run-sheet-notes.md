# Notes collected for RUN-SHEET-VISIT-1.md (from the reviews)

## P-A (test-evidence-trust-pa-instruction-flow) — READY
- Arm C FOUR (6) cannot split branch vs first instruction (4+2 or 2+4); published wording must not claim the split.
- Hub-exec timing stability unknown; the stability gate prints NO READING if it does not repeat.

## P-B (test-evidence-trust-pb-e1-map) — READY
- 60 cases × 3 fresh-cog runs. N-field ALTx cases may read NOT AS RDLONG (the next instruction did not execute as RDLONG); that is a recorded reading, not a rig failure.

## P-I (test-evidence-trust-pi-sbranch-aug) — READY
- If JXMT/JNXMT read HUNG in both executions, that is the XCONT-after-perpetual stall (SD:1407 vs SD:1311 disagree); it is not an instruction effect. Those cases then print RIG FAIL.
- The harness reuses one physical cog by COGINIT; "cleared on cog start" (SD:2129, 2195, 2202, 2209) is guarded by the N/P near controls, which print RIG FAIL on a stale flag.
- A hub-only RIG FAIL for JFBW/JNFBW can come from hub entry restarting the FIFO (SD:348).
- Odd-byte hub landings read NO READING or OTHER, never OFF BY k.
- Summary prints the class as a number; the legend maps it.

## P-K (test-evidence-trust-pk-cog-lifecycle) — READY
- POWER-CYCLE the board immediately before loading P-K: cogs 7 and 5 are the power-up reference and must not have run since power-up. A re-run without a power-cycle should print the stale-baseline RIG FAIL (only if a reset keeps LUT/stack, which is unsourced; the banner is the guard).
- Pins: P0–P2 and P32–P34; P3 only as the Goertzel input-block address (not driven, not summed). ~5 s, nothing attached.
- Locks: DEBUG holds lock 15 (Spin2_debugger.spin2:77-83); the rig checks end pool == start pool, not "all 16 free".
- CT1–CT3 pass-2 likely prints NO READING (level flags, SD:2137/2144/2151) — expected, not a rig fault.

## P-J (test-evidence-trust-pj-setq-spans) — READY
- Pins: P0..P7 and P32..P39 driven/configured (non-driving smart modes), WRPIN #0 to P40..P47 in clean-up. Keep P0–P7 and P32–P47 clear of attachments.
- PM:2115/:951/:1523 speak of register Dest/Src; the rig tests immediate forms — reading A for them extends the PM text (source limit, stated in the header).
- EF-034 check is non-gating (integer division in EF-034's rig: t in 16..23).
- ARBITER EDIT, NEEDS INDEPENDENT CHECK in the final cross-review: line 742 — Q-after removed from the repeat-stability gate (it was turning differing Q-after into NO READING, contrary to the header); per-repeat Q-after is still printed raw (line 752).

## P-L (test-evidence-trust-pl-interrupt-timing) — READY (third fresh review, 2026-11-11)
- Bare board: no pins, no clock change. Runs once, a few seconds; 152 cases, 50 ms step limit per run; DEBUG data 230 B.
- Premise only hardware settles: TRGINT1 costs the same under STALLI (controls) as under ALLOWI (cases). Printed beside the I1 branch and the TRGINT1 hold-off verdicts; nothing gates on it silently.
- Hub hold-off case and its control are one hub routine (STALLI/ALLOWI set-up chosen per run); every pass-by-pass hub pair is aligned mod 8 and `prep()` prints RIG FAIL if not. Hub-fetch phase dependence is otherwise unknown.
- CT1 hold-off verdicts (REP and WAITX) cannot tell HELD from LOST-then-raised-again (CT1 is a level flag); the TRGINT1 cases are the discriminators.
- REP hold-off: OTHER with IRET1 one instruction past the block end means the branch was taken one instruction late, not lost.
- In-flight SETQ reads NOT SEPARABLE from arm S's Q reading by design.
- Canaries around every result buffer: a runaway case prints RIG FAIL for every verdict, never a reading.

## P-O (test-evidence-trust-po-bitexact-lut-cordic) — READY (re-check 2026-11-11)
- Bare board: no pins, no clock change. About 5 s (estimate); nothing attached; no power-cycle.
- ARBITER EDIT, NEEDS INDEPENDENT CHECK in the final cross-review: the two SETLUTS boundary strings (`sraceb`) now carry "+-1 clock: the cross-cog counter control passes |2o| <= 1". 58,800 B.
- RETIn in a debug ISR prints NOT MEASURED (DEBUG's HUBSET locks the debug ISR; DBG:121/:172, SD:2747-2761) — pending Stephen's call on a separate non-DEBUG build.
- Arm W rests on XCONT behind a perpetual XINIT at NCO 0 not stalling the cog (SD:1407 reading). If it does, the POLLXMT premise or the timeout-first control fails and all six W cells print RIG FAIL — loud, the arm is lost, nothing is misread.
- Arm W state 1 has about 36 clocks of margin over its 200-clock floor; a miss is NO READING.
- Arm S: a cross-cog COGATN round trip checks the shared-counter premise first; a 1-clock offset can pass, so d0/d1 carry ±1 clock.
- XORO32 (arm X): EF-101's logged values already fit xoroshiro32++ [13,5,10,9] (48/48) and not "+" (0/48) — F-651; the run settles it on new seeds. CORDIC read orders separate the one-held-result and independent-queue models — F-652.

## P-D (test-evidence-trust-pd-goertzel-a / -b) — READY (re-check 2026-11-11)
- ARBITER EDITS, NEED INDEPENDENT CHECK in the final cross-review: `bkc` BK_MOVED now also requires XM = 1; `v_class` leaves NO READING trials (B 0 / command not run) out of the merge and prints their count; header names P62/P63 as the debugger's; pd-design §9 adds P62. Both builds, 20,121 B.
- Two builds, identical except `DEBUG_COGS` (line 178): load a, then b (order free), each to RAM with DEBUG; under 1 s each; no power-cycle. Cogs 1 and 2 measure in both builds; the debugger sits in cog 2 (a) or cog 1 (b).
- Pin P3 only, driven by the measuring worker (one worker alive at a time). Nothing attached.
- Expected in the log: "CogN INIT" five times and "CogN  BRK" twice per build, for the debug cog.
- If the RIG FAIL line names XFI misses on a BRK trial in the debug cog, the debug interrupt lost the XFI flag: that is itself an EF-057-relevant observation — keep the log; the gate is global by design.
- A debug cog stopped mid-ISR leaves P63 reprogrammed (DBG:327, :357-359, :394-395): if the log stops or turns to noise, every verdict is NO READING — reload and re-run.
