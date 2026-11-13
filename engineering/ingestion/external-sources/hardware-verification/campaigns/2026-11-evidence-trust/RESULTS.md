# Campaign 2026-11 evidence trust — Visit 1 and Visit 1B results (2026-11-12)

Bare Rev C board, 200 MHz from the 20 MHz crystal, `pnut-ts` v1.55.10 `-d`, run by Stephen on 2026-11-12. Each
accepted result is an entry in [`../../P2-EMPIRICAL-FINDINGS.md`](../../P2-EMPIRICAL-FINDINGS.md) under
"2026-11 evidence-trust campaign — Visit 1" or "— Visit 1B" and a row in [`../../EF-INDEX.md`](../../EF-INDEX.md). Every
entry was derived from the raw log by a first reader and re-derived by a second reader, and carries the
second reader's wording corrections. Raw logs are not versioned.

**Source versions.** The `.spin2` files of P-A, P-B, P-C, P-J and P-L in the working tree were changed after
the Visit-1 run (fixes for the held items below). The source and `.bin` that ran in Visit 1 are those of commit
`5a73787f`; the `.bin` size and SHA-256 in each Visit-1 entry are that run's. The Visit-1B runs used the sources of
commit `922c5b28`, with the `.bin` size and SHA-256 recorded in each Visit-1B entry.

## Entries recorded, per program

| Program | Log | EF ids | Facts |
|---|---|---|---|
| P-A instruction flow and cog | `debug_261112-134335` | EF-124 .. EF-130 | COGATN upper mask bits ignored; self-strobe attention interrupt; COGINIT S to PTRB 32 bits; SETQ to PTRA 32 bits; taken branch plus next instruction 6; hub `JMP D` 15..22; cog CALLA/CALLB/RETA/RETB +1 at an unaligned PTRx |
| P-B E1 map | `debug_261112-134346` | EF-131 .. EF-135 | ten ALTx between SETQ and a block RDLONG; N-field family; ALTD at seven pointer forms; ALTD at five transfer kinds; AUGS index and absolute, assembler AUGD fill |
| P-I S-branch `##Label` | `debug_261112-134407` | EF-136 .. EF-137 | 42 S-branch instructions other than DJNZ: cog lands at PC plus the field, hub lands on the label |
| P-J SETQ spans, block limits and timing | `debug_261112-134418` | EF-138 .. EF-144 | non-adjacent SETQ not applied by 44 span instructions; RDLONG after separated SETQ; count above 511 wraps; LUT `$1FC` wraps; ALTD `$204`; FIFO delays block writes; block rate and start-up |
| P-K cog lifecycle | `debug_261112-134124` | EF-145 .. EF-149 | COGINIT clears DIR/OUT/C/Z/STALLI/selectors; keeps PA/PB/Q/LUT/CT; stack entries; Goertzel totals kept at D[5] = 1; event flags INT/XRL/ATN/QMT cleared, SE/FBW/XFI/XRO kept |
| P-L interrupt and execution timing | `debug_261112-134433` | EF-150 .. EF-167 | hub 2 clocks per instruction; hub REP cost; hub JMP to cog; interrupt branch 4 / 13..20; CT1 latency 8..9; ATN flag not cleared; deferral; REP hold-off; WAITX; entry and save; skip resume; nested REP; REP edges; SKIP across REP; call forms under skip; SKIPF patterns; TRGINT1 under STALLI in hub |
| P-O bit-exact, LUT and CORDIC | `debug_261112-134447` | EF-168 .. EF-186 | XORO32 is xoroshiro32++; `??` width; SEUSS maps; RGBSQZ bit 31; ALTI; second AUGS/AUGD; RDLUT/WRLUT PTRx and register forms; SETLUTS boundary; LUT block sizes; CORDIC one held result per channel; empty reads; QSQRT GETQY; CORDIC across COGINIT; hub operations in CORDIC loops; over-range QDIV; QDIV/QFRAC exact; QVECTOR angle unit; crossing access +1 |
| P-D streamer and Goertzel | `debug_261112-134311`, `debug_261112-134323` | EF-187 .. EF-192 | debug-enabled cog without BRK reads the same; BRK delay; GETXACC residue across COGINIT; GETXACC clears nothing in seven non-Goertzel classes; SINC2 accumulation; a read inside a SINC2 burst |
| P-C E7 map | `debug_261112-134501` | none | the whole run is gated by a rig defect (see below); re-run in Visit 1B (EF-207 .. EF-213) |

## Visit 1B — re-run of the held items (2026-11-12, 15:31–15:34)

Entries EF-193 .. EF-218, in the ledger section "2026-11 evidence-trust campaign — Visit 1B". Sources of commit
`922c5b28` (P-K: `0550d36a`); each `.bin` equalled a fresh compile of its source when it was run; PNut-Term-TS v1.1.2.
The P-K entries are from a later load (21:37, P-K alone, board power-cycled), after the 15:31–15:34 loads.

| Program | Log | EF ids | Facts |
|---|---|---|---|
| P-P PAT and XMT event premises (new) | `debug_261112-153208` | EF-193 .. EF-197 | the PAT flag is set on a false-to-true transition of the SETPAT condition, not while it holds, and not again after a consume (EF-193, EF-194); the XMT flag is not set by an idle streamer, an empty buffer or a lone `XINIT` (EF-195); it was set after a queued `XCONT` took over, within 10 clocks of an NCO start, and after a lone `XCONT` or `XZERO` (EF-196); an `XCONT` into an empty buffer returns in 2 clocks, a third command waited 249 (EF-197) |
| P-A instruction flow and cog | `debug_261112-153221` | EF-198 | hub `JMP D`, `CALLA D`, `CALLB D` to a target +1..+3 bytes past a long at two slot phases cost the same as to a long-aligned target; the documented extra clock was not observed (`NOT-OBSERVED`) |
| P-B E1 map | `debug_261112-153240` | EF-199 | lone `AUGD`: the three further longs written are the guards after the probe long, record slots 9..11, each `$1357_9AAA`; no mechanism |
| P-I S-branch `##Label` | `debug_261112-153248` | EF-200 .. EF-201 | JPAT, JNPAT, JXMT, JNXMT: cog lands at PC plus the field, hub lands on the label; with them the 46 other S-branches are complete (cog 46 PC+FIELD, hub 46 LABEL) |
| P-J SETQ spans, block limits and timing | `debug_261112-153305` | EF-202 .. EF-203 | hub longs for cog `$1F8..$1FD` equal the values set in PTRA, PTRB, DIRA, DIRB, OUTA, OUTB; the longs for `$1FE` and `$1FF` hold `$0000_01F8` and `$4000_0200`, not INA or INB |
| P-L interrupt and execution timing | `debug_261112-153319` | EF-204 | COGATN to the attention flag is exactly 2 clocks; the ISR's first GETCT reads 8..9 clocks after the COGATN's start |
| P-O bit-exact, LUT and CORDIC | `debug_261112-153332` | EF-205 .. EF-206 | `WAITXMT WC/WZ/WCZ` without SETQ writes 0 to the named flag(s) and leaves the other; the CORDIC hub-operation arm read different costs in the 1B build than in the Visit-1 build (regression mismatch against EF-182) |
| P-C E7 map | `debug_261112-153348` | EF-207 .. EF-213 | write window k = 0..8; every single-read gap 2..16; second start phase; SETQ block read d = 4, 6..16; followers (`NOT-OBSERVED`); SETQ-first; SETQ2 block read |
| P-K cog lifecycle (P-K-only load, 21:37, commit `0550d36a`, `.bin` 27,917 bytes) | `debug_261112-213740` | EF-214 .. EF-218 | a pending AUGS / AUGD is not seen after a COGINIT of a running or stopped cog (self restart: none seen, cause not separable); Goertzel totals kept at D[5] = 0 (20 of 20 restart rows); PAT and XMT flags kept (12 of 12 restart rows each); COGINIT to the target's first GETCT 537 + ((4 - k) mod 8) loaded, 30 + ((4 - k) mod 8) hub start; a lock number stays allocated at the census taken at once after COGSTOP, COGINIT and a self stop, its hold released. EF-145 .. EF-149 reproduced cell for cell, no supersession; XFI / XRO read kept again by a new route (a second observation of EF-149) |

**Reproduced, not filed again.** The first readers found every other P-A, P-B, P-I, P-J, P-L and P-O reading of Visit 1 reproduced in
Visit 1B with no disagreement except EF-182 (EF-206); differences are addresses only (P-A cog `ptrx` +5, hub placement +`$60`; P-B
hub `before`/`after` +`$104`; P-L hub code +`$64`, one slice, with every hub reading unchanged). These regression comparisons were
made by the first readers; the second readers re-derived the new items and the EF-182 table, not the full regression tables of P-A, P-B, P-J and P-L.

**Not filed.** The P-O arm A sweep: seven cog pairings x four start lags read NO READING by design (no torn value in 28 crossing
phase-cases; both byte-by-byte controls tore in every phase); its text must not be turned into "never torn". P-K: its first 1B load ran
nothing (a layout check, fixed in `0550d36a`); the P-K-only re-run is filed (EF-214 .. EF-218). Not filed from that re-run: the F04 CT1, CT2
and CT3 flags (18 cells, NO READING by design) and the F21 no-load cog `$000` form (NO READING, foreign code in the cog).

## Register findings settled by these runs

| Finding | State | Entry |
|---|---|---|
| F-651 (XORO32 algorithm name) | settled for xoroshiro32++ | EF-168 |
| F-652 (CORDIC results held per channel) | settled for one held result per channel | EF-178 |
| F-653 (a write is lost if another hub instruction follows) | not settled: P-C ran in Visit 1B, but the write-follower arm covers only a RDLONG and a NOP as followers, and arm F follows the RDFAST, not a released write; no run follows a released WRLONG with a WRLONG, WRFAST, SETQ, lock op, COGINIT or COGSTOP (a W3 arm would be needed) | EF-207 (the read-back and NOP followers only) |

## Held, RIG FAIL and no reading — status after Visit 1B

| Program | Item | Cause | Status |
|---|---|---|---|
| P-A | hub `JMP D` / `CALLA D` / `CALLB D` alignment null (a +1 for a target one byte past a long was not seen) | a negative measured once at one offset and one slot phase; the byte at which the unaligned fetch began was never checked from the bytes | settled by EF-198 (`NOT-OBSERVED`: three forms, offsets +1..+3, two slot phases; the fetch began at the target's byte in 72 of 72 passes) |
| P-A | hub `CALLA` costs 4 clocks more than hub `CALLB` | unexplained | re-run: costs reproduced (23 and 19 at +0); not filed; see the unexplained list |
| P-B | lone `AUGD` case `HA_AUGD` (setq, augd, rdlong ptra++) | the rig prints OTHER: three further slots outside the landed block were written (spill 3), location not printed | settled by EF-199 (the location: record slots 9..11, each `$1357_9AAA`); the why is not explained |
| P-C | everything (arms D, W, F, S, Q and the write window) | the "canaries and image unchanged" flag was never set TRUE, so the gate printed RIG FAIL whatever the hub held | settled by EF-207 .. EF-213 (the fixed gate held on raw evidence; EF-211 `NOT-OBSERVED`) |
| P-I | JPAT, JNPAT | the PAT flag was not raised by `MODCZ` + `SETPAT #0,#0` + `WAITX #16`, cog and hub | settled by EF-200 (cog) and EF-201 (hub): the pin-transition PAT set-up raised the flag and the GETBRK gate held |
| P-I | JXMT, JNXMT | the XMT flag was not raised after `XINIT $4000_0004` + `WAITX #64`, cog and hub | settled by EF-200 (cog) and EF-201 (hub): `XINIT` plus a queued `XCONT` raised the flag and the GETBRK gate held (the XFI half of the gate passed on a leftover in some repeats) |
| P-J | `SETQ #511` then `WRLONG` of hub from cog `$000`, hub longs for `$1F8..$1FF` | eight hub longs were written with values the rig did not identify; the registers were not printed beside them | settled by EF-202 (`$1F8..$1FD`) and EF-203 (`$1FE`, `$1FF`; identity open) |
| P-K | pending AUGS and pending AUGD after COGINIT (12 lines) | oracle constant wrong: `augs #K` queues bits 31:9 of K | settled by EF-214 (P-K-only load, constants corrected: running and stopped cogs CLEARED in 8 of 8 cells; self restart, AUGS and AUGD alike: none seen, cause not separable) |
| P-K | Goertzel after COGINIT with D[5] = 0 (12 lines) | the first Goertzel burst of the program reads 63 terms (EF-070), failing the model premise | settled by EF-215 (the priming burst fixed the premise; KEPT in 20 of 20 restart rows) |
| P-K | F04 PAT and XMT (12 lines) | the control did not read the flag set after its own route | settled by EF-216 (the control read both set; KEPT in 12 of 12 restart rows each) |
| P-K | F04 CT1, CT2, CT3 (18 lines) | no reading: the level flag is set again by its sensor; no fix by design | not a result: NO READING again in all 18 cells, by design; no release was seen in any pass or restart (the pass-2 control reads the flags set); no EF |
| P-K | F21 (3 lines) | the GETCT / SETQ / GETCT ruler read 0, so no form was a measurement | load and hub forms settled by EF-217 (ruler 4, now a measurement); the no-load cog `$000` form is not a result: NO READING, foreign code ran in the cog (see the unexplained list); no EF |
| P-K | F22 (control run 1 and the step verdicts) | six locks (0..5) were allocated, and not returned, when F22 began; cause unexplained | settled by EF-218; the leak was F21's: the census was whole before and between the F22 runs and short by locks 0..5 only after F21 (`$9 / $7FC0` against `$F / $7FFF`) |
| P-L | record F: COGATN to the flag "EXACT 2" and COGATN to the ISR "8..9" | the sender's `GETCT` stamps were not printed | settled by EF-204 (sender offset 4 in 24 of 24 passes; EXACT 2 and RANGE 8..9) |
| P-O | arm W (WAITXMT), 6 cells | the premise P0 missed and the state-0 steps hung | settled by EF-205 (6 of 6 cells CLEARED) |
| P-O | record E20 (no torn value at a crossing access) | held: the relative slot phases that occurred were not logged, and the detector control is a wide-window tear | re-run: NO READING by design (phase sweep over seven cog pairings x four start lags, 0 torn in 28 crossing phase-cases); not filed |
| P-O | RETIn | not measured by design | none |

The ATN-flag-not-cleared and ATN-INT-set results of P-L stand and are in EF-155; the two latency figures
that were held are EF-204.

## Unexplained observations (recorded, not chased)

- P-L: a CT1 event arriving during `WAITX #200` branches one instruction later than a `TRGINT1` raised before it (h = 6 against h = 4). Not an entry. Reproduced in 1B.
- P-L: `SKIPF` before a `REP #2,#4` leaves counts 4, 3, 2 in cog, matching none of the three models. Not an entry. Reproduced in 1B.
- P-C: every WRFAST follower run prints `data changed 16` with all cells clean; the end-of-run `hub data changed 0` stands. The 1B reads mark it as a counter artefact: 16 appears in all 16 WRFAST runs (the NOP control and the waiting form included), 16 is the run's trial count, and every cell reads `.`. The candidate cause is a counter incremented on every trial if the Spin2 `and` evaluates both operands (`wfOth > 0 and info[...]++`); the Spin2 `and` rule was not verified.
- P-C: in arm Q the LUT is written outside the destination after the SETQ2 release (four longs, the first at LUT `$000` holding a block-source long); unexplained. The destination and the guard longs are not printed (the printed X record is the cog-register block); to explain it the rig must print `R_LUT` and every changed LUT address with its old and new value for the first X trial of a run.
- P-A: hub `CALLA` costs 4 clocks more than hub `CALLB` at +0 (23 and 19; 24 and 20 at the second slot phase). Moving the target one slice later raised every CALLA and CALLB pass by 1 and rotated the `JMP D` sequence by one pass. A fit with the target-slice distance exists (6 slices after the call for CALLA, 2 for CALLB) and has not been tested: CALLA and CALLB were never run at the same relation. Compare CALLA with CALLA and CALLB with CALLB only.
- P-D: the first SINC1 zero burst of a fresh cog gained -19 (B1 - B0) where the previous run in that cog ended with a SINC1 burst and -4,864 (= 256 C) where it ended with a SINC2 burst; consistent with the first stage also surviving COGSTOP/COGINIT. Not pre-registered.
- P-K: GETBRK D[0] = 1 after a restart with D[5] = 1 at S = 0, 0 after a load start. The second read says this is probably expected: D[5] = 1 is the HUBEXEC bit, and `getbrk.yaml` says D[0] = 1 if the cog started in hub-exec. Not a finding unless a bench question shows otherwise.
- P-O: QDIV over-range, post hoc: Q = (S - 1 - hi) mod 2^32 fits 10 of 13 new cases and both EF-116 controls and fails 3; not a pre-registered reading.
- P-O: the CORDIC hub-operation arm read different costs in the Visit-1B build than in the Visit-1 build (EF-206); the cause is not tested.
- P-I, P-K, P-O (Visit 1): the PAT and XMT flags were not raised by the rigs' set-ups. Visit 1B: the pin-transition PAT set-up and the `XINIT` plus queued `XCONT` XMT set-up raise them (P-I gates, P-P), and the flags are not level flags (EF-193 .. EF-196).
- P-P: in arm X-D (a third command waiting for the buffer) no XMT flag was present at the first sample, 271, ten clocks after the third `XCONT` returned at 261; the flag was first seen at 1307. Observed and unexplained (EF-196).
- P-P and P-I: the constant background in the GETBRK word differs between the rigs: P-P `g0` reads `$0000_000E` throughout, P-I `snap0` reads `$0070` (bits 4..6 stale); the cause of the difference is not established.
- P-I: bit 8 (PAT) and bit 10 (XMT) are clear at the start of each next run after a run whose last post-set-up word had them set, while bits 11 and 12 (XFI, XRO) persist; whether the jump, the cog restart or something else clears them is not separated.
- P-J: the hub longs for cog `$1FE` and `$1FF` hold `$0000_01F8` and `$4000_0200` (the same two values in Visit 1 on a different `.bin`); their identity is open (EF-203).
- P-J: the single-run `clocks` of the count arm for ops 0 and 1 are 2 higher than in Visit 1 (op 2 unchanged); consistent with the swept start-up range for the op, not explained per run.
- P-B: after `SETQ #3` / `AUGD` / `RDLONG ptra++` the probe `WRLONG #imm` value appears in the three longs after the probe long; why the SETQ count appears to outlive the RDLONG while an AUGD is pending is not explained (EF-199 gives the location only).
- P-K, F21 no-load cog `$000` form (`debug_261112-213740`, L641-644; `S:` is a line of `tests/test-evidence-trust-pk-cog-lifecycle.spin2`; UNEXPLAINED rig finding, not a KB correction): the cog ran code that is not the target's, and **how control reached `l_ent` at cog register 14 is not established**. Established: the pad longs `trec[8..10]` read `0, 0, $AD60_2607` (L635-636), which is `IF_Z LOCKREL 19` (CSV:271) and equals cog registers 19, 20, 21 written by the lock worker's `setq #2 / wrlong l_num, l_p` when `l_ent` runs in place at cog 14 (the load image puts `l_ent` 14 longs after `tt_ent`, L634); the one launch with mark `$0000_0001` (phase 2, launch 1) is the worker's `wrlong #1, ptra[LR_READY]`; of 32 launches 5 never reported, 20 read a constant first long (t1 - t0 about -5.05e8; the hub form's last first long is 505,579,831, `$1E22_8937`, L636, so |t1| is small, not a clock read), 6 carried the hub target's mark. The same mechanism accounts for Visit 1's ruler 0, `tout[0] = $AD60_2607` and the six leaked locks (EF-218 places the leak in F21). Not explained: why a start with D[5] = 1, S = 0 reaches registers 14 onward here, when the same start worked in all 56 no-load F03/F04 rows, and why phases 0, 1, 4, 6, 7 mostly give the constant first long while phases 2, 3, 5 give the hub mark or hang (four launches per phase do not separate a timing dependence). The two readers' suggested bisecting rig, not built: (a) fill registers 7..39 of the F21 image with a distinct no-op pattern so execution cannot reach `l_ent`, or (b) write a different mark from each of the first instructions of `tt_ent`, so the entry point is read, not inferred. Related rig defects: the F21 image's 504 longs carry executable copies of `th_ent` and `l_ent`; the hung test precedes the mark test (`S:1567-1570`), so a launch that hangs and answers with another cog's mark prints only NO READING, and the pad longs are printed raw but never judged. Hypothesis, not claimed: condition `0000` is `_RET_` (CSV:434), so a cog running on past `tt_ent` would execute `tt_t` (the cog id 6) as `_RET_ ROR 0,6`.
- P-K rig labelling defect (explained; a label, not a measurement): `cls()` rewrites CLEARED to NOT KEPT for `IT_AUGS` only (`S:1057`), and the header text (`S:139-140`) gives the inseparability reasoning for AUGS only, so the AUGD self cell prints CLEARED (L309, L452) where the AUGS self cell prints NOT KEPT (L306, L449) from an identical construction (`AUGx; SETQ; COGINIT`, `S:2257-2260`, `S:2275-2278`) and identical readings. EF-214 records both as one reading. Fix for planning: extend the rewrite to `IT_AUGD` and add the AUGD sentence to the header.
