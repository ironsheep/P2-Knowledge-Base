# P-L review 1 (fresh task-survey reader, 2026-11-10) — NOT READY

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` (51,374 B; DEBUG data 230 B measured by the builder with `-l` — item 8 below is therefore already answered). Not read by the reviewer: overlay D and its `d_one`/`i_def`; arm F verdict code past `fsay`; hub S main path beyond shared logic.

**BLOCKING**
1. Arm S ISR leaves the wrong C/Z in variant A (lines 3244–3246): `cmp t_p1,#1 wz` / `if_nz modcz _set,_set wcz` / `if_z modcz _clr,_clr wcz` — in A the first modcz sets Z=1, so the second's `if_z` fires and both variants leave 0,0, not A's documented 1,1 (header 143–144). `SI_ACZ` (1926–1932) expects (1−v,1−v) → A's NOT RESTORED reads OTHER while B reads class 2 → MIXED for a uniform effect. Fix: reverse the order / put `if_z` first / use a register-held mask. Also: C is never separable (ISR leaves C equal to main's C). Have A leave C=0,Z=1 and B leave C=1,Z=0 (neither equals main's), and update SI_ACZ.

**SHOULD-FIX**
2. In-run rulers missing for cog ADD and for TRGINT1: I1's B subtracts `2 + 2k` (1285), I2's B `2 + 2n` (1368), I6 block ends 82/124/204 — all from CSV (TRGINT1=2 CSV:328, ADDCT1=2 CSV:169, cog ADD=2 CSV:34) with no in-run check; the I6 cog control `i_rcn` is NOP NOP but the real block is TRGINT1 NOP. Fix: a cog 32-ADD sled gated at 64; a TRGINT1 timing control (e.g. under STALLI/ALLOWI per EF-112); gate I1, I2, I6 on them.
3. I2 "SAME BRANCH AS TRGINT1 / OTHER" (1388–1391) not separable from event alignment (CT1 target falls mid-ADD). Report NOT SEPARABLE, or compare only when the alignment spread is zero; print L and n.
4. Hold-off cases omit SD:2354 (the cog must not be stalled in any WAITx); add it to the header and the WAITX verdict text; name SD:2353 (STALLI) as untested.
5. `OV_MAX = $1F8 − $80` (234) lets an overlay write $1F4–$1F7 (IJMP1, IRET1, PA, PB). Use `$1F0 − OV_ORG`. (COGINIT fills $1F0–$1F7 from the hub image after w_ent; safe today because each is set before use.)
6. `h_rep` (1165–1170): varying DJNZ difference with a stable REP difference falls to OTHER; header 71 says NO READING — print the DJNZ spread, say NOT SEPARABLE; "AS A TAKEN DJNZ" wording must say `dd` includes the DJNZ's own 2 clocks while J is the reload only.
7. Runaway hung worker not isolated: `guardEnd` (395) declared but never read; SKIPF-across-REP, REP #3,#0 and hub-patched cases can execute data longs; a stray WRLONG into `tres`/`tok` would corrupt later verdicts. Fix: canary longs around `tres`, `tok`, `rec`, `sres`; check after each hung run and after the final run.
8. (answered) DEBUG data 230 of 15,872 B.

**MINOR**
9. S stack drain stops after 5 pops (3177–3188): a two-entry push misaligns the engine's return → hang → NO READING (safe; loses the reading).
10. IJMP1 bits 31:30: CSV (5, 181) and SD say only "C=S[31], Z=S[30]", "PC = register S"; pre-register PC-masking as source silence.
11. F4 call forms overlap EF-109; F5 patterns overlap EF-122 — say so.
12. SD:780 ("Skipping only works outside of interrupt service routines") and SD:791 not pre-registered as a disagreement — pre-register; the S-skip outcomes map to exactly those two sentences.

**Verified by the reviewer:** control values (cog REP 18/34/66/130; REP block 82; WAITX 202; SKIP 26; SKIPF 26/14/20/12/14 per SD:876–881; CSV lines 25, 31, 34, 141, 169, 181, 247, 257, 284, 290, 309, 328, 337, 349, 426, 432); T/H/F interval membership; I1 hand-trace; COGATN poll bounds; IJMP1 ECZ readings; S skip mask; nested-REP models; engine ordering (prep() checks first, fresh cog per run, hang → NO READING, T gates first); no pins/clock change; END line; EF-106 (hub calld register form, hub calls absolute); no absolute hub writes; SD:775 vs SD:2352 pre-registered.

**Next:** fixes 1–7 and minors 9–12 in one pass by a fresh task-design builder (original builder's context is gone after /clear) with this file and `pl-design.md`; then a fresh re-check that also reads overlay D and arm F's verdict code past `fsay` (not read in review 1).
