# BV-02 cog-core, re-run 2: first-reader analysis (2026-12-15)

First reader of the re-run. Every verdict below is re-derived from the raw values printed in the log against the program's pre-registered contract; the printed VERDICT lines were in view, so independence is in the arithmetic, not in reading order. Nothing is filed (no EF, no register, no ledger, no VO row edited).

- Log (cited `L<n>` = file line): `bench/logs/headless_261215-180959.log`, 230 lines.
- Program (`tests/test-bv-02-cog-core.spin2`): `git status` on `tests/` is clean and `git log -1` for it is `f47e9e69` (committed 17:50, before the 18:09 run), so HEAD is the version that ran. The printed image start `$0000_7030` differs from the first run's `$0000_69C4` because arm G grew; the image is the redesigned one (30,951 bytes by the rig review).
- First run for replication: `headless_261215-160219.log` (analysis `BV-02.md`, `BV-02-second-read.md`). Board: P2-EC, Rev C, N = 1 (dispatch).
- Scripts: `/tmp/claude-1000/s/525132025012/scratchpad/r2c/check_r2.py` (integrity, arm G class and lag from the V/R masks, arm K arithmetic is by hand below); a line-for-line diff of the two logs with timestamps stripped (`sed` + `diff`, shell, no file kept beyond the scratchpad).

## 0. Log integrity

| Check | Value |
|---|---|
| `--- end of report` lines | 1 (L225): `204 lines above` |
| Lines counted (title L21 to last VERDICT L224) | 204 = claimed (script) |
| `=== END ===` | present (L226), runner detected it (L227) |
| `[CUT]` | 0 |
| Timestamps | non-decreasing across all 221 stamped lines (script); arm K's wraps at 18:10:21.944 and 18:10:43.419, 21.15 s after the arm header and 21.475 s apart (2^32 clocks at 200 MHz = 21.475 s) |
| Download | completed (L19) |

Not LOG TAIL LOST.

## 1. Summary

| Arm | Verdict (re-derived) | Printed agrees | First run (replication) | VOID | VO row |
|---|---|---|---|---|---|
| F cog-0 residue | DIFFERS: `%0001110` against never-used `%0000111`; CT1 EVENT after 806,112 clocks | yes | same class and flags; clocks 872,819 then, 806,112 now (class held, number differs) | no | VO-J-102 |
| A LOC relative in cog | LONGS-UNIT (3 of 3 runs, both cases) | yes | identical raw | no | VO-J-090 |
| B LOC / CALLD / CALLPA under ALTR | REDIRECTED x 3 | yes | identical | no | VO-J-098 |
| B SKIPF in cog | CARRIES-ON | yes | identical | no | VO-J-098 |
| C Z with SETQ | Z-FOLLOWS-C | yes | identical | no | VO-J-099 |
| C Z, no SETQ | NO-SETQ-Z0 | yes | identical | no | VO-J-099 |
| C end clock | TIMEOUT-EARLIER by 1 (timeout +3, event +4) | yes | identical | no | VO-J-099 |
| D WAITINT | AFTER-RUNS-FIRST | yes | identical | no | VO-J-100 |
| E XBYTE + INT1 | NEVER-AT-1FF (P1 NEXT-ROUTINE, P2 AT-RET) | yes | identical | no | VO-J-101 |
| **G SETSE1 across restart** | **SURVIVES** (both cycles, 3 of 3 runs, every leg held) | yes | NO VERDICT (VOID) in the first run | **no longer** | VO-J-103 |
| I PTRA++ / PTRB-- | WRAP-20 both | yes | identical | no | VO-J-104 |
| J RDBYTE / RDWORD after SETQ2 | NO-WRITE both | yes | identical | no | VO-J-105 |
| K GETCT WC skew | LEADS by 2 clocks (s = -2, both wraps, both parities) | yes | identical | no | VO-J-106 |

Replication: a stripped-timestamp diff of the two logs shows only arm F's clock count, the image start address, the header, and arm G's lines differ. Arms A to E and I to K are line-for-line identical (every raw integer).

VOID list for this log: none.

## 2. Arm G (redesigned; the focus), VO-J-103, L140-L172

**What the program measures.** Each action is run as four trials n = 0..3: action, n NOPs, POLLSE1 (V bit n), a 42-clock wait, POLLSE1 again (R bit n). FIRES = V | R = %1111 and V & R = 0; SILENT = V = R = 0; MIXED otherwise. The lag is the lowest n with V set, plus 1 (5 when none). Source read: `g_cls`, `g_lag` (S:1351-1375), `arm_g` (S:1464-1535), esa and esb engines (S:2391-2550). The cog id of esa is gated (`rv(LGB_ID) == cogA`, S:1347), not printed; esb's is printed as cog 1.

**Raw (runs 1-3 identical).**

| Cycle | Cog, action | V | R | class | lag |
|---|---|---|---|---|---|
| SETSE1 $01 | esa RDLUT $1FD | %1111 | %0000 | FIRES | +1 |
| | esa WRLUT $1FE | %0000 | %0000 | SILENT | |
| | esb (restarted, cog 1) flag left | 0 | | | |
| | esb RDLUT $1FD | %1111 | %0000 | FIRES | +1 |
| | esb RDLUT $1FC | %0000 | %0000 | SILENT | |
| | esb WRLUT $1FE | %0000 | %0000 | SILENT | |
| | esb own SETSE1 then $1FD | %1111 | %0000 | FIRES | +1 |
| SETSE1 $06 | esa RDLUT $1FD | %0000 | %0000 | SILENT | |
| | esa WRLUT $1FE | %1110 | %0001 | FIRES | +2 |
| | esb flag left | 0 | | | |
| | esb RDLUT $1FD | %0000 | %0000 | SILENT | |
| | esb RDLUT $1FC | %0000 | %0000 | SILENT | |
| | esb WRLUT $1FE | %1110 | %0001 | FIRES | +2 |
| | esb own SETSE1 then $1FD | %1111 | %0000 | FIRES | +1 |

The script re-derives class and lag from the printed masks for all 36 printed actions (3 runs x 12): every one agrees (`check_r2.py`, section "BV-02 G").

**Legs and controls (all held, all six cycles).**
- Cycle $01: + esa's $1FD read FIRES (V | R = %1111, V & R = 0: each of four trials saw the flag exactly once, at the first poll); - esa's $1FE write SILENT; + esb's own SETSE1 then RDLUT $1FD FIRES.
- Cycle $06: + esa's $1FE write FIRES (V %1110 R %0001: trial n = 0 saw the flag only at the second poll, trials 1-3 at the first); - esa's $1FD read SILENT; - esb's $1FD SILENT.
- The first run's failing leg (immediate poll after WRLUT read 0, next poll read 1) is now reachable and holds: the $06 WRLUT row is the same observation (V bit 0 clear, R bit 0 set) classed FIRES at lag +2.

**Class re-derived.** esb pattern (RDLUT $1FD, RDLUT $1FC, WRLUT $1FE as bits 2..0): cycle $01 = %100, cycle $06 = %001. The table: SURVIVES (%100, %001); RESET-TO-ZERO (%010, %010); CLEARED-OFF (0, 0). Observed (%100, %001) = **SURVIVES**, 3 of 3 runs; no esb action MIXED. Agrees with L172. The reading line (L171): LUT read +1, LUT write +2: re-derived from the masks, agrees; it is measured, gated by no leg.

**VOID or not.** Not VOID. The first run's cause (the write event is seen one instruction later than the read event, 3 of 3) is now measured instead of assumed: the lag is +1 for reads and +2 for writes in esa and in esb, every run.

**Alternative paths and reference frame.**
- Leftover flag from esa: excluded for this reading: esb's first POLLSE1 reads 0 in all six cycles ("flag left 0"), so the events esb sees are its own actions' events.
- esb carrying a SETSE1 of its own: excluded by source: esb's first instructions are POLLSE1, WRC, then the reads (S:2475-2480); its own SETSE1 appears only in the last (positive-leg) action.
- A reset-to-default setting would show as $1FC firing (RESET-TO-ZERO): $1FC is SILENT in both cycles, so the setting is not the default 0; "nothing fires" (CLEARED-OFF) is excluded because the specific read or write event fires.
- Reference frame: "restart" here is the cog stopping itself (COGSTOP of its own id) and cog 0 re-starting that same cog with an explicit COGINIT of the cog id, `coginit(cogA, @esb, @blk)` (S:1342); esb ran in esa's cog (gated control). It does not speak for COGINIT new, a stop by another cog, a chip reset, or any cog other than the one used (cog 1 for esb). A fresh cog's SETSE1 default is not printed as a separate reading; "not the default" rests on the $1FC-SILENT rows.
- A flag later than 42 clocks would read SILENT: the + legs (FIRES in every trial) show the flags do come inside the window; the - legs are SILENT by absence inside 42 clocks only.
- Only SETSE1 was tried (SETSE2..4 not run); two configurations ($01, $06).

**VO row.** VO-J-103: answer SURVIVES; the arm can now be closed from this log if the arbiter accepts it.

## 3. Arm F, cog 0 at main's first instruction (VO-J-102; L35-L42)

Raw: cog 0 `%0001110` (bit 0 = CT1: CT1 0, CT2 1, CT3 1, SE1 1, SE2..4 0); WAITCT1 (0.5 s timeout) ended on the EVENT after 806,112 clocks from the first GETCT; two POLLCT1 after it read 1, 1. Never-used cog `%0000111`; after the clears `%0000000`; SE1..4 after RDLUT $1FD `%1111`, `%0000` on a second poll. Legs: + never-used cog reads CT1..3 set; + SE1..4 set by RDLUT $1FD; - all seven 0 after ADDCT1..3 far and SETSE1..4; - SE1..4 0 on a second poll: all four held (L38-L41). Re-derived: `0001110 != 0000111`: DIFFERS; wait read C = 0 = EVENT. Agrees with L42.
Replication: same flags and class as run 1. The EVENT clock count differs by 66,707 (872,819 then, 806,112 now, 7.6 %): not gated, not explained; the arm's contract names n as printed, not as a reading to repeat. The count is of the order of 4.0 ms at 200 MHz (806,112 / 200 MHz = 4.03 ms).
Alternative paths: the residue may come from the boot ROM, the interpreter start-up or the debugger, as the header says; one load path (serial RAM, `-d` image). The twice-1 POLLCT1 reading (not cleared by the poll) is unexplained and unchanged from the first run.
VO row: VO-J-102.

## 4. Arm A, relative LOC in cog (VO-J-090; L43-L62)

Raw (runs 1-3 identical): -3 case: label `$1`, relative PA `$1`, field -4, byte-copy PA `$000F_FF89`. +5: label `$D`, PA `$D`, field +4, byte-copy PA `$000F_FF95`. +1: label `$7`, PA `$7`, field 0. Absolute: `$1`, `$D`, label+1 `$E`. Controls and legs held (field = label - (LOC + 1); absolute LOC on the label; absolute to label+1 is not the label; patched copies ran and wrote PA).
Re-derived: the byte-unit field of a patched copy at cog 40 (and 52) is 4 x the long distance = -160; read as longs the copy lands at 40 + 1 - 160 = -119 = `$F_FF89` and 52 + 1 - 160 = -107 = `$F_FF95`: both equal the printed byte-copy PAs, so the chip applies the field in longs: LONGS-UNIT (6 of 6 cases). A bytes reading would land on `$1` and `$D`; not printed. Agrees with L62.
Alternatives: cog execution only, PA only, relative `#label` only; the copy addresses 40 and 52 are my count from the source, the PAs confirm them. VO row: VO-J-090 (F-738 holds on silicon in cog; CP-031 agrees).

## 5. Arm B, ALTR before LOC, CALLD, CALLPA, SKIPF (VO-J-098; L63-L79)

Raw (identical x3): LOC target `$47`, PA keeps `$5A5A_0002`; CALLD `$15`, D keeps sentinel; CALLPA `$5A`, PA keeps sentinel; SKIPF `$22`, both skipped and executed registers keep sentinel. Legs: + ALTR before MOV redirects; - the three with no ALTR write their own register; control: the SKIP form reads USED-UP (EF-110). All held.
Re-derived: for the three, ALTR's register holds the result and the instruction's own register keeps the sentinel: REDIRECTED x 3; for SKIPF the ALTR register holds the next executed instruction's value: CARRIES-ON. Agrees (L76-L79).
Alternatives: only the result-register redirection is read (jump and flag effects of CALLD/CALLPA not judged); one ALTR form and one SKIPF pattern. VO row VO-J-098.

## 6. Arm C, WAITCT2 with SETQ and WCZ (VO-J-099; L80-L107)

Raw (identical x3), per case "C Z end-target": timeout Z0 `1 1 3`; timeout Z1 `1 1 3`; event Z1 `0 0 4`; event Z0 `0 0 4`; event+1 Z0 `0 0 4`; no-SETQ event `0 0 4` (C and Z preset 1, read back 1 and 1, Z 0 after MODZ _clr). All seven legs held.
Re-derived: Z = 1 on both timeouts (presets 0 and 1) and 0 on all three events (presets 1, 0, 0): Z-FOLLOWS-C. No SETQ: Z = 0 from preset 1: NO-SETQ-Z0. End clock timeout +3 against event +4, steady in every case: TIMEOUT-EARLIER by 1. All agree (L105-L107).
Alternatives: Z = C in every SETQ case, so "Z = timeout flag" and "Z = C" cannot be told apart; WAITCT2 only; the 1-clock difference is as seen at the GETCT after the wait. VO row VO-J-099.

## 7. Arm D, WAITINT (VO-J-100; L108-L124)

Raw (identical x3): ISRs 1; marker at entry 1; IRET1 `$D`; WAITINT at `$B`, marker at `$C`; C 0; clock after marker - CT1 target 22; - timeout target -37,978. + leg: marker 1, IRET1 `$8000_0012`; - leg: marker 0, IRET1 `$4000_0014`. Held.
Re-derived: one ISR entry, C = 0, waited (22 >= 0), marker already written at entry and `$C < $D <= $F`: AFTER-RUNS-FIRST. Agrees with L124.
Alternatives (carried): IRET1 = `$D` means the GETCT ran after the ISR returned, so the 22 clocks include the ISR's own length; the "waited" check cannot catch an end earlier than the target by about the ISR length. One WAITINT placement, INT1 only. VO row VO-J-100.

## 8. Arm E, XBYTE with TRGINT1 (VO-J-101; L125-L139)

Raw (identical x3): entries 3 (1 at the mark), abort 0; IRET1 + leg `$15`, P1 `$E`, P2 `$12`; next routine `$E`, P1 RET `$D`, P2 RET `$12`; P1 NEXT-ROUTINE, P2 AT-RET. Legs and control held. Re-derived: P1's IRET1 equals the next routine's first instruction (checked before AT-RET), P2's equals its RET; no entry at `$1FF`, abort 0 every run: NEVER-AT-1FF. Agrees (L138). Alternatives: two placements only, after six bytecodes with the FIFO already reading. VO row VO-J-101.

## 9. Arm I, PTRA++ / PTRB-- (VO-J-104; L173-L184)

Raw (identical x3): `$123F_FFFC` ++ -> `$1230_0000`; `$ABC0_0000` -- -> `$ABCF_FFFC`; `$1230_0100` ++ -> `$1230_0104`; no update unchanged. Re-derived by hand: a carry would give `$1240_0000`, a borrow `$ABBF_FFFC`; the observed values are the 20-bit wrap: WRAP-20 both. Agrees. Alternatives: RDLONG with ++ and -- only. VO row VO-J-104.

## 10. Arm J, SETQ2 + RDBYTE / RDWORD (VO-J-105; L185-L202)

Raw (identical x3): D `$5A5A_D00D`, D+1 `$5A5A_D11D`, LUT sentinels `$3C3C_C3C3` (all unchanged) for both; plain RDBYTE D `$F0`; SETQ2 RDLONG LUT `$C3B2_A1F0`, `$1122_3344`. Legs held. Re-derived: all four cells keep sentinels: NO-WRITE both. Agrees. Where the data went is not measured. VO row VO-J-105.

## 11. Arm K, GETCT WC skew (VO-J-106; L203-L224)

Raw (both wraps): even target first low `$FFFF_FFF8`, last `$0000_001A`, step at read 2 (low -2); odd target `$FFFF_FFF9`, last `$0000_001B`, step at read 2 (low -1); span 34 clocks each; no-wrap bursts 0 differing highs; high H = 0 (wrap 1), 1 (wrap 2). Controls and legs held.
Re-derived: high read i is at low_first + 2(i + 1): even reads -6, -4, -2; odd -5, -3, -1. Step at read 2: even reads -4 (old) and -2 (new); odd -3 (old) and -1 (new). Largest low still old: -3; smallest low new: -2; opposite parities pin it: s = -2 exactly, both wraps. LEADS by 2. Agrees (L224).
Alternatives (carried): constant offset cannot be told from skew; cog group 0-3 only (engine cog ids not printed).
VO row VO-J-106.

## 12. EF candidates (one-line claims; not drafted, not filed)

1. G: "On the P2-EC Rev C, a cog's SETSE1 setting survives that cog stopping itself and cog 0 restarting it with an explicit COGINIT: a restarted program that never executes SETSE1 sees SE1 fire on RDLUT $1FD after a $01 setting and on WRLUT $1FE after a $06 setting, not on $1FC, and finds the flag clear on entry, 3 of 3 runs, one cog (1)."
2. G: "POLLSE1 first sees the SE1 flag of a RDLUT on the next instruction and of a WRLUT only on the instruction after that (lag +1 and +2), 3 of 3 runs, in the first and in the restarted program."
3. A, B, C, D, E, F, I, J, K: as the first-read file `BV-02.md` section 13, each now replicated by a second sitting (identical raw), except F's clock count (806,112 now against 872,819).

## 13. Not checked, unsure

- Binary hash (none in the log); not rebuilt. Operator facts from the dispatch.
- Arm F's EVENT clock count changed between sittings; cause not examined.
- Arm G: esa's cog id is gated but not printed; "esb ran in esa's cog" rests on the printed control line absence of the "(esb ran in another cog)" message.
- Process: no gate run; this file and the scratchpad scripts only; nothing staged or committed.
