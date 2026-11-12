# Campaign 2026-11 evidence trust — Visit 1 results (2026-11-12)

Bare Rev C board, 200 MHz from the 20 MHz crystal, `pnut-ts` v1.55.10 `-d`, run by Stephen on 2026-11-12. Each
accepted result is an entry in [`../../P2-EMPIRICAL-FINDINGS.md`](../../P2-EMPIRICAL-FINDINGS.md) under
"2026-11 evidence-trust campaign — Visit 1" and a row in [`../../EF-INDEX.md`](../../EF-INDEX.md). Every
entry was derived from the raw log by a first reader and re-derived by a second reader, and carries the
second reader's wording corrections. Raw logs are not versioned.

**Source versions.** The `.spin2` files of P-A, P-B, P-C, P-J and P-L in the working tree were changed after
the run (fixes for the held items below). The source and `.bin` that ran are those of commit `5a73787f`; the
`.bin` size and SHA-256 in each entry are the run's. The `.bin` files of P-A, P-B and P-J in `tests/` have been
rebuilt since and no longer carry those hashes.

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
| P-C E7 map | `debug_261112-134501` | none | the whole run is gated by a rig defect (see below) |

## Register findings settled by this run

| Finding | State | Entry |
|---|---|---|
| F-651 (XORO32 algorithm name) | settled for xoroshiro32++ | EF-168 |
| F-652 (CORDIC results held per channel) | settled for one held result per channel | EF-178 |
| F-653 (a write is lost if another hub instruction follows) | not settled by this run: P-C is held, and even after its fix the write-follower arm covers only a RDLONG and a NOP as followers | none |

## Held, RIG FAIL and no reading — re-run

| Program | Item | Cause | Fix status |
|---|---|---|---|
| P-A | hub `JMP D` / `CALLA D` / `CALLB D` alignment null (a +1 for a target one byte past a long was not seen) | a negative measured once at one offset and one slot phase; the byte at which the unaligned fetch began was never checked from the bytes; hub CALLA and CALLB differ by 4 clocks unexplained | fix built, awaiting re-run |
| P-B | lone `AUGD` case `HA_AUGD` (setq, augd, rdlong ptra++) | the rig prints OTHER: three further slots outside the landed block were written (spill 3), location not printed | fix built, awaiting re-run |
| P-C | everything (arms D, W, F, S, Q and the write window) | the "canaries and image unchanged" flag was never set TRUE, so the gate printed RIG FAIL whatever the hub held; every raw row above it is internally consistent but gated | fix built, awaiting re-run |
| P-I | JPAT, JNPAT | the PAT flag was not raised by `MODCZ` + `SETPAT #0,#0` + `WAITX #16` (the taken-side control of JPAT and the not-taken-side control of JNPAT failed), cog and hub | fix built (pin-transition PAT set-up gated by GETBRK), awaiting re-run |
| P-I | JXMT, JNXMT | the XMT flag was not raised after `XINIT $4000_0004` + `WAITX #64`, cog and hub | fix built (XINIT plus a queued XCONT, gated by GETBRK), awaiting re-run |
| P-J | `SETQ #511` then `WRLONG` of hub from cog `$000`, hub longs for `$1F8..$1FF` | eight hub longs were written, not left at the sentinel, with values the rig does not identify (`$0000_4CE7 $0008_0000 $0000_0000 $0000_0000 $0000_0000 $0000_0000 $0000_01F8 $4000_0200`); PTRA, PTRB, DIRA, DIRB, OUTA, OUTB, INA, INB were not printed beside them; printed for repeat 0 only | fix built, awaiting re-run |
| P-K | pending AUGS and pending AUGD after COGINIT (12 lines) | oracle constant wrong: `augs #K` queues bits 31:9 of K, so the expected value was computed as if K were already the 23-bit field; the control read the augmented value | fix built (constants `$B4B_4A00`, `$787_8600`), awaiting re-run |
| P-K | Goertzel after COGINIT with D[5] = 0 (12 lines) | the first Goertzel burst of the program reads 63 terms (EF-070, a burst with no predecessor), failing the model premise | fix built (a priming burst before the measured ones, printed raw), awaiting re-run |
| P-K | F04 PAT and XMT (12 lines) | the control did not read the flag set after its own route (pin match for PAT, `XINIT` for XMT) | fix built (the P-I set-ups, gated by GETBRK per flag), awaiting re-run |
| P-K | F04 CT1, CT2, CT3 (18 lines) | no reading: the level flag is set again by its sensor | no fix by design; a different probe if wanted |
| P-K | F21 (3 lines) | the GETCT / SETQ / GETCT ruler read 0 (a real sequence cannot), so no form was a measurement; the no-load cog `$000` form shows other code answering | fix built (rulers moved off `trec[8..10]`, which the F22 worker's block write reaches when run under F21's PTRA; per-launch words and the whole record printed; F22 runs first), awaiting re-run |
| P-K | F22 (control run 1 and the step verdicts) | six locks (0..5) were allocated, and not returned, when F22 began; cause unexplained | fix built (lock census before F22, between F22 and F21, and after F21; F22 runs first), awaiting re-run |
| P-L | record F: COGATN to the flag "EXACT 2" and COGATN to the ISR "8..9" | the sender's `GETCT` stamps are not printed; the two figures turn on one unprinted offset (the sender's GETCT release delta, assumed to equal the receiver's 4); every delta gives a non-empty single-valued answer | fix built, awaiting re-run |
| P-O | arm W (WAITXMT), 6 cells | the premise P0 missed and the state-0 steps hung; the XMT flag is the same event as the P-I XMT set-up | fix built (XINIT plus a queued XCONT, GETBRK before every wait), awaiting re-run |
| P-O | record E20 (no torn value at a crossing access) | held: the reader and writer loops are deterministic, the relative slot phases that occurred were not logged, and the detector control is a wide-window tear; transient-ness unchecked | fix built (a phase sweep over seven cog pairings and four start lags, printed per phase); no control can show a one-clock tear is detectable, so a clean sweep reads NO READING, not NOT OBSERVED; awaiting re-run |
| P-O | RETIn | not measured by design | none |

The ATN-flag-not-cleared and ATN-INT-set results of P-L stand and are in EF-155; only the two latency
figures are held.

## Unexplained observations (recorded, not chased)

- P-L: a CT1 event arriving during `WAITX #200` branches one instruction later than a `TRGINT1` raised before it (h = 6 against h = 4). Not an entry.
- P-L: `SKIPF` before a `REP #2,#4` leaves counts 4, 3, 2 in cog, matching none of the three models. Not an entry.
- P-C: every WRFAST follower run prints `data changed 16` with all cells clean; the end-of-run `hub data changed 0` stands. A printing or counting question.
- P-C: in arm Q the LUT is written outside the destination (four longs at LUT addresses printed from `integ`) after the SETQ2 release; unexplained.
- P-A: hub `CALLA` costs 4 clocks more than hub `CALLB` at identical alignment cases; hypothesis (not tested): the two calls sit at different hub slot phases. Compare CALLA with CALLA and CALLB with CALLB only.
- P-D: the first SINC1 zero burst of a fresh cog gained -19 (B1 - B0) where the previous run in that cog ended with a SINC1 burst and -4,864 (= 256 C) where it ended with a SINC2 burst; consistent with the first stage also surviving COGSTOP/COGINIT. Not pre-registered.
- P-K: GETBRK D[0] = 1 after a restart with D[5] = 1 at S = 0, 0 after a load start. The second read says this is probably expected: D[5] = 1 is the HUBEXEC bit, and `getbrk.yaml` says D[0] = 1 if the cog started in hub-exec. Not a finding unless a bench question shows otherwise.
- P-O: QDIV over-range, post hoc: Q = (S - 1 - hi) mod 2^32 fits 10 of 13 new cases and both EF-116 controls and fails 3; not a pre-registered reading.
- P-I, P-K, P-O: the PAT and XMT flags were not raised by the rigs' set-ups (P-I `SETPAT #0,#0` with C = 0, Z = 1 and a lone `XINIT $4000_0004`; P-K a pin match and the same `XINIT`; P-O the XMT set-up of arm W), by two or three independent constructions. Cause under design: either the flags are raised by a form the rigs do not use, or the premise behind SD:2155-2162 and :2172-2176 is wrong.
