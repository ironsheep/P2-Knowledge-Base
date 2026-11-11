# P-L review 2 (fresh task-survey reader, 2026-11-11) — NOT READY

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` after the review-1 fixes (56,730 B; DEBUG data 230 B; repo `.bin` md5 = reviewer's scratch build). Line numbers are into that file at review time.

**BLOCKING**
1. Hub TRGINT1-in-REP (I6): case `hi_rtg` (4149) and control `hi_rhn` (4162) sit at hub $22CC / $2300 (long index mod 8 = 3 / 0); REP bodies at $22DC / $2310 (7 / 4 mod 8). Preambles `i_alw` (3018) and `i_stl` (3010) are equal length, so the return into hub lands at different alignments. `hold1` (1921–1924) takes `h = x1 − control dt` pass by pass, which assumes the 20 hidden REP jumps cost the same in both — the very unknown H2 measures (hub branch "2 or 13…20", CSV:193). A control block longer than the real one by more than the branch latency turns a HELD ISR into `h < 0` → BREAKS IN (or the reverse). `stab(I_RHN)` (1877) checks repeat stability only. Fix: same address mod 8 (pad before `hi_rhn`), or one hub routine with the STALLI/ALLOWI preamble chosen by a register.

**SHOULD-FIX**
- S1. `d_one` reports "LEAKS INTO THE ISR" when no ISR ran (3333–3336, 1796/1839): `d_out` sets bit 21 when `t_g == SENT`, also true with no ISR; the verdict (1839–1840) then reads "ISR's first GETCT wrote elsewhere" for SETQ/AUGS/GETCT WC and outranks `bad` and DEFERS. Fix: bit 21 only when `t_ir <> SENT` and `t_g == SENT`, only for kind 3; a pass with no ISR reads NO READING.
- S2. In-flight SETQ "LOST" is not separable from "Q not saved by the branch" (1810–1815, 1854): EF-108 says Q persists and the ISR's `setq #ISR_Q` overwrites it; `$1A5` is exactly arm S's Q reading. Fix: NOT SEPARABLE from arm S Q, or drop the reading.
- S3. CT1-in-WAITX "HELD TO THE END" (1941) lacks the held-vs-re-raised caveat (CT1 is level, I3); `i_hold` prints it only for the cog REP case (1874). Fix: same note, or a TRGINT1-before-WAITX case as the real discriminator.
- S4. Controls do not all run before the cases they gate: `S_CN` (67) after `S_CA`/`S_CB`; likewise `S_KSN`, `S_KFN`, `S_HSN`, `S_HFN` (72/74/76/78); `F_SRK`/`F_SRH`/`CF_SRF`/`F_SIK`/`F_SIH` (102–106) before the F5 SKIP controls at `F_SK0` (128+); `CI_EFL` after `I_ECC`/`I_EHC`. Verdicts unaffected (all runs finish before any verdict), but the rule is broken. Fix: renumber, controls first.

**MINOR**
- M1. The STALLI-vs-ALLOWI TRGINT1 cost premise (99–100) is stated, nothing gates on it silently, but the I1 B lines and I6 verdicts do not carry it; the header's "regardless of STALLI mode" (CSV:328) is about registering the trigger (EF-112), not clock cost.
- M2. Arm S control N covers only A's flags (C1, Z0); B's `if_z modcz` path (3410, 4189) is never checked without an interrupt — a broken B setup reads OTHER/MIXED, not RIG FAIL.
- M3. "(P-A's)" at 58 and 277 is a part id in a comment; name the sibling file.
- M4. "TRGINT1 TO ISR" verdict (1486) does not name the k ADDs in its interval.
- M5. `d_one` prints TAKEN/LEAKS as uniform when only some passes show it, and lumps "MIXED or OTHER" (1858).

**Verified by the reviewer:** review-1 items 1–7 and 9–12 fixed in code (arm S C/Z traced in both variants against SI_ECZ/SI_ACZ/SI_ICZ; OV_MAX $170, largest overlay ends $18C; `h_rep` wording and arithmetic; canaries adjacent, checked in `prep`, after every hung run and at the end); rulers 64 / 2 / 2 / 82 / 124 / 204 time exactly the claimed instructions, can fail, and gate I1/I2/I6; overlay D (AUGS pair arithmetic, `alts` indexing, ALTD via `d_ap`/`d_at`, `d_safe`, parity, NOP-sled premise); arm F packed models past `fsay` and SKIPF costs from SD:876–881; operator precedence; SD and CSV citations; hard rules (no pins/clock, 50 ms step limit, `cogstop` on every path, print-only values never gate, NOT SEPARABLE / MIXED usage); comments clean except M3.

**Not read:** `.lst` encodings; numeric re-derivation of I1/I2 traces and I4 bounds; DBG lines 121, 172, 201–242; EF bodies beyond index rows; LUT-image REP semantics against hardware.

**Next:** B1, S1–S4 and M1–M5 in one pass by a fresh builder; then a fresh re-check focused on the changed regions and the case renumbering.
