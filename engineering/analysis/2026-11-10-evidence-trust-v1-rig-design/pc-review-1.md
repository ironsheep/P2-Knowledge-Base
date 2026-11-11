# P-C review 1 (fresh task-survey reader, 2026-11-11) — READY, three should-fix

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2` (32,710 B, md5 `e6169bd6…`; DEBUG 24 B). Line numbers into that file at review time. No BLOCKING finding; no uncaught corruption path found.

**SHOULD-FIX**
1. "d = 5 NOT CONSTRUCTIBLE" is wrong as stated (rig :81-82, :2539; `pc-design.md:30`, `:121`). SD:1181-1187: Q from SETQ persists until XORO32, RDLUT, GETXACC, CRCNIB, or a COGINIT/QDIV/QFRAC/QROTATE without a preceding SETQ — a no-wait RDFAST is not in the list. So `SETQ #7`, no-wait `RDFAST`, `WAITX #1` (3 clocks), block `RDLONG` starts the RDLONG 5 clocks after the RDFAST start (the same gives d = 2, 3). Self-checking: if Q does not survive, long 0 is right and longs 1-7 seed → `cls_blk` reads X. Fix: add a SETQ-first d = 5 run with the d = 16 right-block case as its control (or reword the reason).
2. A WRFAST write that escapes to the table, block source, primer or write-target regions reads "L" (`cls_wrf` :1459-1499; `trial` :1166 skips `region_damage(FALSE)` for SH_WRF). End-of-run `region_damage(TRUE)` only tallies it. Fix: fold `region_damage(FALSE)` (minus the stream) into `nOth`/`nNew` in `cls_wrf`.
3. The follower headline says "NONE RELEASED" even when hung cells hide the answer (`v_f` :2439-2440; `tot` released, `nr` no reading). Fix: "NONE RELEASED among the read cells (n without a reading)", NO READING when `nr` is large — as the waiting-form line and `v_b` already guard.

**MINOR**
- M1. W1 k = 7/8 "REFUTED" and W2 "NOT ALL LAND" (:2352-2355, :2373-2374) count H, Q, Z, W cells; one hung cell reads REFUTED. Report no-reading cells separately.
- M2. The d = 4 positive control (:2499-2503) counts Z, Q, W as "not the right block" — a failed cog start would look like a pass. Count only P, D, X, H.
- M3. Arms B and Q exclude H from set comparisons though EF-087 shows hanging is a release signature; counts are printed, but the headline SAME/SUBSET is over non-hung cells only — say so in the headline.
- M4. Ruler figures (NOP 4 etc.) are GETCT-to-GETCT intervals including the first GETCT's 2 clocks; `pc-design.md` row R places them beside the instruction citations — label them as intervals.
- M5. COGINIT (:1319-1340): non-zero mark with wrong magic falls to "p" (unreachable in practice).

**Verified:** EF-084 oracle maps `orK` (9) and `orT3` row for row against `engineering/document-production/manuals/p2-errata/audit/verification-tests/logs/debug_261001-000927.log` (cell counts 43/54/61/64/48/32/16/0/0), T4; rulers vs CSV:260, 25, 266, 250, 313, 314, SD:3043; EF-087's four d = 4 cells; EF-088 gap-16 gate; all 27 template longs decoded ($3E4..$44C); slot padded to 16 with `jmp #\t_back`, body ≤ 15; containment (verify-guarded writes, fresh cog, $000-$003 guards, `jmp #\c_halt` fill to $1F7, canaries + checksum, lock and cog pools, COGSTOP refuse, COGINIT free-cog start per SD:376-386); hub regions 32-byte aligned; rotation direction (SD:2999) and MIDWAY counts; no pins/clock change; Spin2 traps; md5 of a rebuild equals the repo `.bin`.

**Not read:** `test-o29b`/`test-o29c` source; EF-073/074/086/087/088 bodies; SD:3041, 3112-3118, 3686, 3700; hardware behaviour of a released COGINIT/COGSTOP operand; whether pnut-term-ts handles a ~600-character `zstr_` line.
