# BV-03 cogs-locks-cordic, re-run 3: first-reader analysis (2026-12-15)

First reader of the re-run. Verdicts re-derived from the raw printed values against the pre-registered contract (header, ARM TABLE and rig-review rounds 5-7); the printed VERDICT lines were read last. Nothing is filed, staged or committed.

- Log (`L<n>` = file line): `bench/logs/headless_261215-213755.log`, 457 lines.
- Program `tests/test-bv-03-cogs-locks-cordic.spin2`: not in `git status` (clean against HEAD `61058d90`). Build `bench/build/test-bv-03-cogs-locks-cordic.bin` is 31,851 bytes (`ls -l`), the figure in `bench/run-summary.md` (run of 21:37) and in rig-review round 6. The log carries no binary hash (not checked).
- Changed since re-run 2: arm A only (named cog pairs, VO-J-108). Arms H, F, G, B, C, D, E are untouched; they are compared line for line with `headless_261215-181043.log` (`BV-03-rerun2.md`).
- Board: one board, P2 Edge, Rev C, as in the earlier reads (N = 1; the log does not name it). Pins: none used by this program; no pin instruction in the file (rig-review round 5, section 5).
- Scripts, in the scratchpad (`python3 -I`): `/tmp/claude-1000/s/525132025012/scratchpad/r3/check_bv03.py <log>` (integrity; every arm re-derived from the printed values; arm A's 90 offB lines against a slot model; leg durations per cog) and `/tmp/claude-1000/s/525132025012/scratchpad/r3/cmp_logs.py <new> <old>` (section by section, timestamps stripped).

## 0. Log integrity

| Check | Value |
|---|---|
| `--- end of report` | 1 (L452): `431 lines above` |
| Lines counted (title L21 to last VERDICT L451) | 431 = claimed (script) |
| `=== END ===` | present (L453), detected (L454) |
| `[CUT]` | 0 |
| Timestamps | none out of order; 5.16 s from the first line (21:37:55.047) to END (21:38:00.205) |
| Download | completed (L18) |
| Build size | 31,851 bytes = run-summary and rig-review |

Replication, section by section against re-run 2 (`cmp_logs.py`): F, B, C, D, E are line for line the same (0 differing lines). G differs only in the base address and the leads that rotate with it (section 4). H differs only in `N_issue`, which is +2 against re-run 2 in every row (section 2). The whole run took 5.2 s against the estimate of about 5 s.

## 1. Summary

| Arm | Verdict (re-derived) | Printed agrees | Against re-run 2 | VOID | VO row |
|---|---|---|---|---|---|
| H CORDIC latency | CLEAN-STEP in both frames: smallest 2-clock GETQX at N_end 56 (largest stalled 55), N_issue 64 (largest stalled 63) | yes | N_end 56 identical; N_issue 62 then, 64 now | no | VO-J-097 |
| F QMUL at self-restart | EMPTY-OLD (3 of 3) | yes | identical | no | VO-J-113 |
| G hub-exec start, address | ADDRESS-DEPENDENT (eight leads at one k) | yes | same class, leads rotate with the base | no | VO-J-114 |
| G unaligned | SAME-AS-LONG | yes | same | no | VO-J-114 |
| B COGINIT new picks | PAIR-FILL | yes | identical | no | VO-J-109 |
| C no-WC D / explicit D / mode 4 start / odd C | UNCHANGED / COG-ID / STARTED / PAIR-SEARCH-C | yes | identical | no | VO-J-110 |
| D COGID 8..15 / LOCKNEW D on failure | ZERO / WRITTEN (`$0000_000F` every run) | yes | identical | no | VO-J-111 |
| E LOCKREL own release | STATE-AFTER (C = 0) | yes | identical | no | VO-J-112 |
| **A pair 0 (1,2)** | NOT SEPARATED (higher cog's e earlier in 0 of 36 discriminating trials per assignment) | yes | the run-2 counts, offB line for line | no | VO-J-108 |
| **A pairs 1 (1,5), 2 (3,7), 3 (1,6), 4 (2,7)** | SLOT-ORDER each | yes | new | no | VO-J-108 |
| **A, the arm** | **SLOT-ORDER** (4 of 4 pairs 1..4 separated and agree) | yes | INCONCLUSIVE in re-run 2 | **no** | VO-J-108 |

VOID list for this log: none. All controls and legs held; arm A's negative control fired on every pair and assignment (the discriminating count is 36, 24 or 26, never 0).

## 2. Arm H, CORDIC latency (VO-J-097; L38-L77)

Raw: 31 rows N_end 40..70, 10 runs each. Stalled rows (N_end 40..55): stalled 10 of 10, GETQX 18 down to 3 clocks, N_end + GETQX = 58 in every one of the 16 rows (script). Rows N_end 56..70: stalled 0 of 10, GETQX 2 clocks in every run. No row is partly stalled. + leg N_end 86: 2-clock GETQX in 10 of 10; - leg no WAITX: stalled 10 of 10 (GETQX 54 clocks last). Controls (X is the run's own product, N_end = n + 6, GETQX >= 2 clocks): held.
Re-derived: N_end frame: largest stalled 55 < smallest 2-clock 56, CLEAN-STEP. N_issue frame: largest stalled 63 < smallest 2-clock 64, CLEAN-STEP. Every row's N_issue range is one value (`a..a`): one hub phase for the whole load. Agrees with the VERDICT (L77).
Reference frame: N_end is measured from the end of the QMUL, N_issue from its issue; N_issue - N_end is the QMUL's own length, which was 7 clocks in run 1, 6 in re-run 2 and 8 now (every row of each load; the header says the hub phase is neither swept nor set). So N_end 56 is the figure that replicates across three loads; N_issue 62, 63 and 64 are one per load and carry the load's hub phase. Neither frame is derived from the other alone: the step is at 58 clocks after the QMUL's end in all three loads (N_end + GETQX = 58), which is the quantity that does not move. Premise P1 (each GETCT stamps at the same point of its own execution) is not excluded; a common stamp offset cancels in both frames.
Errata: QMUL, GETQX and GETCT (without WC): no KB erratum entry; E3 applies to GETCT WC and GETMS/GETSEC only, none used. EF-053 and EF-117 are the cited references (58 and 52 clocks for a GETQX straight after its QMUL); the step at 58 after the end agrees with EF-053. Not in a window.

## 3. Arm F, QMUL in flight at a self-restart (VO-J-113; L78-L97)

Raw (three identical runs): + leg JMP: GETQX at E 10 took 48 clocks, X 42, QMT 0 (E + clocks = 58). - leg empty restart: E 37, 2 clocks, X 15, QMT 1. Arm: E 21, 2 clocks, X 15, QMT 1. Result ready at E = 56 (script: min of E + clocks - 2 over the + legs); E 21 < 56, so the command was in flight. The control (the 15 read before the restart was written after it) held.
Re-derived: the arm read the old result with the empty flag, no stall: EMPTY-OLD in 3 of 3 runs; not NOT-REACHED. Agrees (L97). Line for line the same as re-run 2.
Alternatives: as re-run 2 (a later GETQX might still deliver 42; one restart mechanism, COGINIT of its own cog at a cog address). Reference: the clocks are GETCT-to-GETCT inside one cog; no cross-cog frame.

## 4. Arm G, hub-exec start against address (VO-J-114; L98-L107)

Raw: base `$0000_7280`; leads at offset 0, k = 0..7: 41 48 47 46 45 44 43 42; at k = 0, offsets 0, 28 .. 196: 41 40 39 38 37 36 35 34; unaligned offsets 1, 2, 3 and 85, 86, 87: 41 41 41 38 38 38. Legs and controls held.
Re-derived: eight aligned offsets give eight distinct leads, falling by 1 per 28 bytes (script): ADDRESS-DEPENDENT. The unaligned starts give the lead of the long at A (41 at offset 0, 38 at offset 84): SAME-AS-LONG. Agrees (L106-L107). The k = 0..7 row is 41 + ((8 - k) mod 8), the same shape as re-run 2 shifted by the base.
Replication: re-run 2 had base `$0000_69C0` and leads 47 .. 40; the class is the same, the numbers move with the base address (and so with the hub phase of the launch). EF-217's reference shape (a lead of 30 + ((4 - k) mod 8) after its ruler) is a different ruler; not compared.

## 5. Arm B, COGINIT new picks (VO-J-109; L108-L117)

Raw (identical x3): busy `%00010011` pick 5, `%01000011` pick 7, `%01010011` pick 5; the five other sets agree under both rules. + leg (cogs 0..6 busy: probe in cog 7) and - leg (all busy: `$8000_000F`) held.
Re-derived (script, rules coded from the header, not from the printed candidates): lowest-free fits 5 of 8 sets and fails the three separating sets (2, 2, 2 against 5, 7, 5); pair-fill fits all 8. The printed candidate pairs `(lowest/pair-fill)` equal mine for every set. PAIR-FILL. Agrees (L117). One board, eight busy sets.

## 6. Arm C, COGINIT D and C (VO-J-110; L118-L159)

Raw (identical x3): mode 0 C 0 D `$2` probe cog 2; mode 1 C 1 D `$F` no probe; mode 2 D after `$0000_0010` (the preset), probe cog 2; mode 3 (explicit cog 4) C 0 D `$4`; mode 4 (cog 3, cogs 2, 4, 6 busy) C 1 D `$3` probe cog 3; mode 5 (pairs free) C 0 D `$3` probe cog 3. + leg (mode 0) and - leg (mode 1) and controls held.
Re-derived: no-WC D equals the preset, UNCHANGED; explicit D = 4 against the sent `$A5A5_5A04`, COG-ID; mode 4 started in cog 3, STARTED; C = 1 in mode 4 and 0 in mode 5, PAIR-SEARCH-C. Agrees (L155-L158). As re-run 2 (identical). Alternative: D = 4 reads as D[3:0] or as the started cog (cog 4 either way).

## 7. Arm D, COGID 8..15 and LOCKNEW on failure (VO-J-111; L160-L180)

Raw (identical x3): locks free before the arm `%0111111111111111` (lock 15 held, the debugger's); COGID n WC mask for n = 15..0 `%0000000000000011`; 15 locks taken, the last LOCKNEW C 1 D `$0000_000F`, the first D 0; the failure-path register's preset `$5A5A_0B0B`. Legs and control held.
Re-derived: n = 8..15 all C = 0: ZERO. D on failure is `$F`, not the preset: WRITTEN, `$F` in every run. Agrees (L179-L180). Alternative as re-run 2: `$F` is also the held lock's number and COGINIT's failure value; a build without the debugger's lock would separate them.

## 8. Arm E, LOCKREL by the holder (VO-J-112; L181-L204)

Raw (identical x3): own release (cog 1 after its own LOCKTRY) C 0 D 1, again C 0 D 1; query by another cog (cog 2, lock held by cog 1) C 1 D 1; holder released by cog 0: C 0 D 0. Legs and controls held.
Re-derived: own release reads C = 0 with D = own id: STATE-AFTER. Agrees (L204). Alternative: C = 0 also fits "held by another cog"; the other-cog query reads C = 1, so the owner case separates them.

## 9. Arm A, LOCKTRY race on five cog pairs (the focus; VO-J-108; L205-L451)

**Contract (as run).** Two engines wait for one CT1 target, WAITX offA = 4 / offB = 0..8, T mod 8 = 0..7, two passes: 16 trials per offB, 144 per pair and assignment, 1,440 in all. Engines start by COGINIT in named cogs (A first). Assignment 0: A in the pair's lower cog; assignment 1: A in the higher. A trial discriminates when s and e order the cogs oppositely. A pair is separated when each assignment has at least 4 discriminating trials with the higher cog's e earlier and at least 4 with the lower cog's. Readings per pair: SLOT-ORDER, COG-PREFERENCE (lower or higher id), START-ORDER, MIXED. The arm reads the common reading when at least 2 of pairs 1..4 separated and all separated pairs agree.

**Cog ids and controls.** Every offB line carries `cogs A a B b`; they are the pair asked for in every one of the 90 lines (script). Totals lines: `cogs not assigned as the assignment says 0`, BOTH TAKEN 0, NEITHER TAKEN 0, earlier-in-both lost 0, equal e 0 in all 10 totals lines. - leg (lock returned): neither cog takes it (L446-L447). Control s_B - s_A = offB - offA within 8 clocks, every second LOCKTRY took the lock, engine A's cog as asked: held (L448-L450). No cog was found busy (a straggler would have ended the arm NO VERDICT).

**+ legs (60: 5 pairs x 2 assignments x 3 T phases x both orders, 2000 clocks apart).** All held (every `+ leg:` line says the earlier cog took the lock, the later did not, both second tries took it).

**Re-derived counts per pair and assignment (script, from the totals lines and the offB lines; every row `consistent=True`: earlier e won = discriminating, lower-won = discriminating - higher-earlier, the offB lines sum to the totals):**

| Pair | Asg | cogs (A,B) | discr. | higher cog's e earlier | lower cog's e earlier | earlier e won | earlier s won | equal s (higher e earlier) | later e won |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 / 1 | (1,2) / (2,1) | 36 / 36 | 0 / 0 | 36 / 36 | 36 / 36 | 0 / 0 | 16 (2) / 16 (2) | 0 |
| 1 | 0 / 1 | (1,5) / (5,1) | 24 / 24 | 12 / 12 | 12 / 12 | 24 / 24 | 0 / 0 | 16 (8) / 16 (8) | 0 |
| 2 | 0 / 1 | (3,7) / (7,3) | 24 / 24 | 12 / 12 | 12 / 12 | 24 / 24 | 0 / 0 | 16 (8) / 16 (8) | 0 |
| 3 | 0 / 1 | (1,6) / (6,1) | 26 / 26 | 20 / 20 | 6 / 6 | 26 / 26 | 0 / 0 | 16 (10) / 16 (10) | 0 |
| 4 | 0 / 1 | (2,7) / (7,2) | 26 / 26 | 20 / 20 | 6 / 6 | 26 / 26 | 0 / 0 | 16 (10) / 16 (10) | 0 |

**Separation (rule applied to those counts).** Pair 0: 0 trials with the higher cog earlier, NOT SEPARATED (by design). Pairs 1 and 2: 12 and 12 in each assignment, separated. Pairs 3 and 4: 20 and 6, separated. Each separated pair: the earlier e won every discriminating trial (24 of 24, 26 of 26) and every equal-s trial (later e won 0), no earlier-in-both loss, in both assignments: SLOT-ORDER. On pairs 3 and 4 the higher cog won 20 of 26 discriminating trials in each assignment and the lower cog 6 of 26: a lower-id preference would give 26 and a higher-id preference 0, so both are refuted on those pairs; START-ORDER (earlier s won 0 of 272 discriminating trials) is refuted on all pairs. Arm: 4 of 4 pairs 1..4 separated, all read SLOT-ORDER: **SLOT-ORDER**. Agrees with L451.

**Winner against the earlier completion, all trials.** Discriminating 272 (36 x 2 + 24 x 4 + 26 x 4), equal s 160, the remaining 1,008 trials have the earlier start also the earlier end and "earlier-in-both lost" is 0 in all ten totals lines: the cog whose e was earlier took the lock in 1,440 of 1,440 trials (equal e 0). The cog that started first lost every trial in which the orders disagree.

**A slot model, run as an independent check (script).** A LOCKTRY completes at the first slot of its own cog at or after s + L, cog n's slot at phase n + c (mod 8); T mod 8 swept over all 8 phases, two passes; the winner is the earlier completion. For L in {0, 3, 5} and c in 0..7 the model gives one answer, and that answer equals the log on all 90 offB lines (A won, discriminating, equal s: 90 of 90, 0 mismatches). The model's direction (the higher cog's slot follows the lower's by "ids apart" clocks) was fixed by run 2's pair 0; pairs 1..4, with two id sets at each of two distances, were not fitted: (1,5) and (3,7) give identical counts, as do (1,6) and (2,7), and each pair's two assignments give the counts the model gives (for 4 ids apart the two assignments' offB lines are identical; for 5 apart they differ, as the model says they must). So on these four pairs the counts depend on the id distance only, not on the particular ids.

**What the + legs add on the premise.** The premise that e's order is the hub-access order is not excluded by any leg, but the 60 leg rows measure the LOCKTRY's own duration (e - s) with the lock taken and with it refused: for each leg index (one T phase) every cog's duration is the same when its LOCKTRY wins and when it loses (script: 30 of 30 equal pairs), and the duration is (cog id + a constant for the T phase) mod 8: leg index 0: cogs 1, 2, 3, 5, 6, 7 take 7, 8, 9, 11, 12, 13 clocks (all (d - cog) mod 8 = 6); index 1: 6, 7, 8, 10, 11, 12 (5); index 2: 13, 6, 7, 9, 10, 11 (4). That is what completion at a per-cog slot gives, and it excludes "e follows the lock result" for these legs.

**Reference frame.** s and e are each cog's own GETCT before and after its LOCKTRY, on the one system counter, so the orders are compared in one frame. SLOT-ORDER says the winner is the cog whose LOCKTRY completes first; the program's e order alone could not give that verdict by construction because the leg durations are result-independent (above) and the discriminating trials are the ones where e and s disagree.

**Alternatives and limits.** Cog 0 (the debugger's) is not raced and cog 4 is in no pair. Five pairs, one board, one run. A rule that depends on both cog ids at once and still gives the same reading on all five pairs is not excluded (header "not excluded"). Whether the slot order is "cog id mod 8" or a per-cog slot offset that happens to follow the id is not separated; the model fits either.

## 10. Errata and pins

| Item | Reading |
|---|---|
| E1 (SETQ + block transfer with a pointer step) | arm A: result `SETQ` + `WRLONG` with nothing between and no pointer step; not in a window |
| E3 (GETCT upper long) | `GETCT` without WC only (grep: no `WC` on a GETCT, no GETMS/GETSEC) |
| E7 (no-wait RDFAST) | no RDFAST in the file |
| LOCKTRY, LOCKREL, LOCKNEW, COGID, COGINIT, COGSTOP | no erratum entry in the KB errata page or the ledger; EF-113, EF-145, EF-149, EF-218 describe state across a restart and are not relied on by a reading |
| Pins | none; the program has no pin instruction and no `P<n>` literal; nothing at P32 or above; P0-P2 untouched |

No arm runs inside a documented erratum window.

## 11. Unexplained observations (recorded, not chased)

1. Arm H: the QMUL's own length changed between loads (7, 6, 8 clocks) with no program change between re-run 2 and this run other than arm A; the header says the hub phase is neither swept nor set. Not explained here.
2. Arm A: nothing unexplained; the slot model accounts for all 90 offB lines.

## 12. Not checked

- The binary hash (none in the log). Operator facts from the dispatch.
- Arm A: other cog pairs (cog 0 and cog 4 are never raced); a rule depending on both ids at once; whether the per-cog slot phase is the id mod 8 or an offset that follows it.
- Arm D: whether `$F` on LOCKNEW failure depends on the debugger's lock 15.
- Arm E: the control "another cog's LOCKTRY takes the lock after the release" prints held only (no raw numbers).
- Process: no gate run; this file and the scratchpad scripts only.

## 13. Result table

| Arm | Re-derived verdict | VOID | Same as the printed verdict? |
|---|---|---|---|
| H, N_end frame | CLEAN-STEP at 56 (largest stalled 55) | no | yes |
| H, N_issue frame | CLEAN-STEP at 64 (largest stalled 63) | no | yes |
| F | EMPTY-OLD (3 of 3) | no | yes |
| G address | ADDRESS-DEPENDENT | no | yes |
| G unaligned | SAME-AS-LONG | no | yes |
| B | PAIR-FILL | no | yes |
| C no-WC D | UNCHANGED | no | yes |
| C explicit D | COG-ID | no | yes |
| C explicit odd cog, start | STARTED | no | yes |
| C explicit odd C | PAIR-SEARCH-C | no | yes |
| D COGID 8..15 | ZERO | no | yes |
| D LOCKNEW D on failure | WRITTEN (`$F`) | no | yes |
| E | STATE-AFTER | no | yes |
| A pair 0 (1,2) | NOT SEPARATED | no | yes |
| A pair 1 (1,5) | SLOT-ORDER | no | yes |
| A pair 2 (3,7) | SLOT-ORDER | no | yes |
| A pair 3 (1,6) | SLOT-ORDER | no | yes |
| A pair 4 (2,7) | SLOT-ORDER | no | yes |
| A, the arm | SLOT-ORDER | no | yes |

## 14. EF candidates (one-line claims; none filed)

Strength for every line: one board (P2 Edge, Rev C), one run of 2026-12-15 21:37, bare board, no pins, 200 MHz; counts are from that run.

1. **A (the claim this run adds).** "Two cogs' LOCKTRY on one lock, started a few clocks apart: on cog pairs (1,2), (1,5), (3,7), (1,6), (2,7), each in both role assignments (1,440 trials, 144 per pair and assignment), the cog whose LOCKTRY completed first (end stamp earlier) took the lock in 1,440 of 1,440 trials, BOTH and NEITHER 0; the cog that started first lost every one of the 272 trials where start and completion orders disagreed; on (1,6) and (2,7) the higher cog id won 20 of 26 such trials in each assignment, so neither a lower-id nor a higher-id preference holds; per-offset counts equal a model in which each cog's LOCKTRY completes at its own cog's hub slot (phase = cog id + constant, mod 8) in 90 of 90 lines, identical for (1,5) and (3,7) and for (1,6) and (2,7)." N = 1 board, 5 pairs, no pair with cog 0 or cog 4.
2. **A (leg support).** "The clocks a LOCKTRY takes (end stamp less start stamp) depend on the cog id and the CT phase, not on whether the lock was won: for 6 cogs (1, 2, 3, 5, 6, 7) at 3 phases each, the same cog took the same time as winner and as loser (30 of 30 pairs), and the time less the cog id is constant mod 8 across cogs at one phase." N = 1 board; leg rows only.
3. **H.** "After a QMUL, a GETQX started 56 clocks after the QMUL's end completes in 2 clocks and one started 55 clocks after stalls 3 clocks; the result is ready 58 clocks after the QMUL's end; step sharp in 10 of 10 runs at each of 31 points; from the QMUL's issue the step is at 62, 63 or 64 depending on the load's hub phase (the QMUL's own length 6, 7 or 8)." Three loads on one board (run 1, re-run 2, re-run 3); the end-frame figure identical in all three.
4. **F.** "A QMUL in flight when the cog restarts itself with COGINIT at a cog address (no load): the first GETQX 21 clocks after the QMUL's end returns the old result with QMT 1 in 2 clocks (no stall), 3 of 3 runs; the same sequence with JMP stalls 48 clocks and returns the new product." Three runs per load, three loads; one restart mechanism.
5. **G.** "A hub-exec cog's first-instruction GETCT lead depends on the start address: eight aligned starts 28 bytes apart give eight leads falling by 1 per step (41 to 34 at k = 0 in this load); a start at A+1..A+3 gives the lead of the long at A." Three loads; the numbers move with the load address.
6. **B, C, D, E.** As the first read `BV-03.md`; each is line for line the same in three loads, 3 runs each, one board.
