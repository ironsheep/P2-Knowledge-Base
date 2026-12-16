# BV-03 cogs-locks-cordic, re-run 2: first-reader analysis (2026-12-15)

First reader of the re-run. Verdicts re-derived from raw values against the pre-registered contract; printed VERDICT lines were in view. Nothing is filed.

- Log (`L<n>` = file line): `bench/logs/headless_261215-181043.log`, 262 lines.
- Program `tests/test-bv-03-cogs-locks-cordic.spin2`: clean in `git status`, last commit `f47e9e69` (17:50, before the 18:10 run): HEAD ran. Changed since the first run: arm A only (cog ids printed, role-swapped second assignment, readings SLOT-ORDER / COG-PREFERENCE / START-ORDER / INCONCLUSIVE, loud negative control); rig review rounds 3-4 in `rig-review/BV-03.md`.
- First run for replication: `headless_261215-160304.log` (`BV-03.md`, `BV-03-second-read.md`). Board P2-EC, Rev C, N = 1 (dispatch).
- Script: `/tmp/claude-1000/s/525132025012/scratchpad/r2c/check_r2.py` (integrity, per-assignment arm A totals re-summed from the offB lines, winner-by-cog-id counts); the timestamp-stripped diff of the two logs (shell).

## 0. Log integrity

| Check | Value |
|---|---|
| `--- end of report` | 1 (L256): `235 lines above` |
| Lines counted (title L21 to last VERDICT L255) | 235 = claimed (script) |
| `=== END ===` | present (L257), detected (L258) |
| `[CUT]` | 0 |
| Timestamps | 252 stamped lines, none out of order; whole run 1.4 s (L1 to L261) |
| Download | completed (L19) |

## 1. Summary

| Arm | Verdict (re-derived) | Printed agrees | First run | VOID | VO row |
|---|---|---|---|---|---|
| H CORDIC latency | CLEAN-STEP in both frames: smallest 2-clock GETQX at N_end 56 (largest stalled 55), N_issue 62 (largest stalled 61) | yes | N_end 56 identical; N_issue 63 then, 62 now | no | VO-J-097 |
| F QMUL at self-restart | EMPTY-OLD (3 of 3) | yes | identical | no | VO-J-113 |
| G hub-exec start, address | ADDRESS-DEPENDENT (eight different leads at one address) | yes | same class; the lead pattern differs with the base address | no | VO-J-114 |
| G unaligned | SAME-AS-LONG | yes | same class | no | VO-J-114 |
| B COGINIT new picks | PAIR-FILL | yes | identical | no | VO-J-109 |
| C no-WC D | UNCHANGED | yes | identical | no | VO-J-110 |
| C explicit D | COG-ID | yes | identical | no | VO-J-110 |
| C explicit odd cog, no free pair, start | STARTED | yes | identical | no | VO-J-110 |
| C explicit odd C | PAIR-SEARCH-C | yes | identical | no | VO-J-110 |
| D COGID 8..15 | ZERO | yes | identical | no | VO-J-111 |
| D LOCKNEW D on failure | WRITTEN: `$0000_000F` every run | yes | identical | no | VO-J-111 |
| E LOCKREL own release | STATE-AFTER (C = 0) | yes | identical | no | VO-J-112 |
| **A LOCKTRY race** | **INCONCLUSIVE**: the earlier completion (e) and the lower cog id win together in every discriminating trial of both assignments; START-ORDER refuted in the discriminating trials | yes | SLOT-ORDER then (one cog assignment); now INCONCLUSIVE, correctly | **no** (negative control fired, all controls held) | VO-J-108 |

VOID list for this log: none. Arm A's INCONCLUSIVE is a result of the redesign (the two readings are not separated), not a rig failure: sections 9-10.

## 2. Arm H, CORDIC latency (VO-J-097; L36-L75)

Raw: + leg N_end 86: a 2-clock GETQX in 10 of 10 (last N_issue 92); - leg no WAITX, N_end 4: stalled 10 of 10 (GETQX 54 clocks, N_issue 8). Rows N_end 40..55: stalled 10 of 10, GETQX clocks 18 down to 3; N_end 56..70: stalled 0 of 10, GETQX 2. N_issue is N_end + 6 in every row (46..46 ... 76..76). Stalled runs: end of QMUL to end of GETQX 58..58. Controls: X is the run's own product (the pairs alternate, a stale X fails); N_end = WAITX n + 6 and GETQX >= 2 clocks in every run: held.
Re-derived: the stall shrinks one clock per N_end (18 at 40 ... 3 at 55) and N_end + GETQX clocks = 58 in every stalled row (40 + 18 = 58 ... 55 + 3 = 58): the result is ready 58 clocks after the QMUL's end; the first N with a 2-clock GETQX is 56 (56 + 2 = 58). Largest stalled 55 < smallest 2-clock 56, so no overlap: CLEAN-STEP in the N_end frame. In the N_issue frame the same rows give 62 and 61: CLEAN-STEP. Agrees with L75.
Replication: N_end 56 and the 58 clocks are unchanged. N_issue moved from 63 to 62 (and the - leg's N_issue 9 to 8): the QMUL's own length (tb - ta) read 7 clocks in the first run and 6 now, the same in all 10 runs of every row each time. The header says the hub phase of the QMUL is neither swept nor set on purpose and the printed range shows only the phases that occurred: this load had one phase different from the first. So the stable answer is N_end 56; N_issue 62 is for this load's phase and was 63 for the other.
Alternatives and reference frame: premise P1 (each GETCT stamps at the same point of its own execution) is not excluded; a stamp offset common to every GETCT cancels in both frames. N_end is measured from the QMUL's end, N_issue from its issue; the 56 is the frame-independent number only within one hub phase. One cog phase per load; N_end 40..70 only.
VO row: VO-J-097 (the row's N = 100 replaced by 86 for the + leg; the step is at N_end 56).

## 3. Arm F, QMUL in flight at a self-restart (VO-J-113; L76-L95)

Raw (identical x3): + leg (JMP): first read 15, GETQX at E 10 took 48 clocks, X 42, QMT 0. - leg (restart with nothing in flight): first read 15; GETQX at E 37 took 2 clocks, X 15, QMT 1. Arm (restart): first read 15; GETQX at E 21 took 2 clocks, X 15, QMT 1. Control: every restarted program kept its registers (the 15 read before the restart was written after it). Result ready at E = 56 clocks after the QMUL's end; every arm read began before that (E 21 < 56).
Re-derived: the + leg shows a command in flight makes GETQX stall and deliver 42 (48 clocks, E + clocks = 58). In the arm the GETQX at E 21 returned in 2 clocks with the old 15 and QMT 1 (empty): no stall, no new product: EMPTY-OLD, 3 of 3 runs. Not NOT-REACHED (21 < 56). Agrees with L95.
Alternatives: a delivery after the read (a later GETQX would show 42) is not read; the arm cannot say the product is destroyed, only that GETQX saw nothing in flight at E = 21; one restart mechanism (COGINIT of its own cog at a cog address, no load, SETQ keeps PTRA). VO row VO-J-113.

## 4. Arm G, hub-exec start versus address (VO-J-114; L96-L105)

Raw: base `$0000_69C0`; leads at offset 0, k = 0..7: 47 46 45 44 43 42 41 48; offsets 0, 28, ..196 (k = 0): 47 46 45 44 43 42 41 40; offsets 1, 2, 3 and 85, 86, 87: 47 47 47 44 44 44. Legs: + one address, k = 0..7: eight different leads (held); - offset 0, each k repeated: the same lead every launch (held). Controls held.
Re-derived: eight aligned offsets at k = 0 give eight different leads (47 down to 40): ADDRESS-DEPENDENT. Unaligned: 47 47 47 equals the lead of the long at offset 0 (47), and 44 44 44 equals the long at offset 84 (28 x 3: 44): SAME-AS-LONG. Agrees (L104-L105).
Replication: the first run's base was `$0000_6120` with leads 48..41 descending; this load's base differs and the pattern rotates (the k = 7 lead is 48), the class does not change.
Alternatives: the leads depend on hub phase (k) and address; the program's EF-217 reference; aligned offsets 0..196 only; 4-byte-aligned start offsets. VO row VO-J-114.

## 5. Arm B, COGINIT new picks (VO-J-109; L106-L114)

Raw (identical x3, lowest-free / pair-fill candidates in brackets): busy `%00000001` pick 1 (1/1); `%00000011` 2 (2/2); `%00010011` 5 (2/5); `%00000101` 1 (1/1); `%01000011` 7 (2/7); `%00010001` 1 (1/1); `%00010111` 3 (3/3); `%01010011` 5 (2/5). + leg: cogs 0..6 busy: probe in cog 7; - leg: all busy: COGINIT returns `$8000_000F`: held.
Re-derived: the three sets that tell the rules apart (`%00010011`, `%01000011`, `%01010011`) picked 5, 7, 5, which is the pair-fill candidate and not the lowest-free one (2); the five others agree under both. PAIR-FILL. Agrees (L114). Alternatives: eight busy sets, one board. VO row VO-J-109.

## 6. Arm C, COGINIT D and C (VO-J-110; L115-L156)

Raw (identical x3): mode 0 new WC: C 0, D `$2`, probe cog 2; mode 1 all busy: C 1, D `$F`, no probe; mode 2 new no WC: D after `$0000_0010` (the preset; probe in cog 2); mode 3 cog 4 WC: C 0, D `$4`, probe cog 4; mode 4 cog 3, no free pair: C 1, D `$3`, probe cog 3; mode 5 cog 3, pairs free: C 0, D `$3`, probe cog 3. + and - legs and controls held.
Re-derived: no-WC D equals the preset: UNCHANGED. Explicit D = 4 = D[3:0]: COG-ID. Mode 4 started in cog 3: STARTED. C = 1 in mode 4 and 0 in mode 5: PAIR-SEARCH-C. All agree (L153-L156). Alternatives: D = 4 reads as "D[3:0]" or "started cog" (same cog 4, cannot be told apart); one explicit odd cog. VO row VO-J-110.

## 7. Arm D, COGID 8..15 and LOCKNEW failure (VO-J-111; L157-L178)

Raw (identical x3): locks free before the arm `%0111111111111111` (lock 15 held, as a `-d` build's debugger does); engine cog 1; COGID n WC mask `%0000000000000011` (n = 0 and n = 1 own cog set; n = 2..15 clear); locks taken 15, last LOCKNEW C 1 D `$0000_000F`, first D 0, false-condition D `$5A5A_0B0B`. Legs and control held.
Re-derived: n = 8..15 read C = 0: ZERO. The failing LOCKNEW overwrote its preset (`qd_sent` = `$5A5A_0B0B`, reloaded before every LOCKNEW, S:2084-2085) with `$F`: WRITTEN, `$F` in every run. Agrees. Alternative: `$F` is also the number of the lock the debugger holds and the failure value COGINIT returns; the arm cannot tell a constant `$F` from "the held lock's number"; a build without the debugger's lock would. VO row VO-J-111.

## 8. Arm E, LOCKREL by the holder (VO-J-112; L179-L202)

Raw (identical x3): lock 0 by cog 0. Holder row: cog 1 LOCKTRY C 1; after release (by cog 0) LOCKREL C 0 D 0; again C 0 D 0. Query row: cog 2 LOCKTRY C 0; LOCKREL (query) C 1 D 1 (holder cog 1); again C 0 D 0. Own row: cog 1 LOCKTRY C 1; own LOCKREL C 0 D 1; again C 0 D 1. + leg (a query while held: C 1, D = holder), - leg (a query after release: C 0), controls (own LOCKREL's D = own id; after release another cog's LOCKTRY takes it): held; the last control's raw is not printed.
Re-derived: own release LOCKREL WC reads C = 0 with D = own id: STATE-AFTER. Agrees (L202). Alternative: C = 0 on the own release also fits "C = held by another cog"; the query cog (not the owner) reads C = 1, so the owner case is the only separation. VO row VO-J-112.

## 9. Arm A, LOCKTRY race, two cog assignments (the focus; VO-J-108; L203-L255)

**Program contract (as run).** Two engines, one CT1 target; offA = 4, offB = 0..8, T mod 8 = 0..7, two passes, 16 trials per offB, 144 per assignment. Assignment 0: engine A started first, takes the lower cog; assignment 1: engine B first, A takes the higher cog. A trial is discriminating when s and e order the cogs oppositely. Pre-registered readings (S:193-221): SLOT-ORDER (earlier e wins every discriminating and every equal-s trial, both assignments, no earlier-in-both lost); COG-PREFERENCE (the same cog id wins every discriminating trial in both); START-ORDER (earlier s wins every discriminating trial in both); INCONCLUSIVE (any control failed, BOTH or NEITHER taken, negative control did not fire, or SLOT with COG-PREFERENCE, or START with COG-PREFERENCE not separated).

**Cog ids.** Assignment 0: A cog 1, B cog 2 (every offB line); assignment 1: A cog 2, B cog 1. Control "A's cog lower in every trial of assignment 0, higher in every trial of assignment 1": held (L254, count of trials not as said = 0 in both totals lines).

**+ legs (6 per assignment: 3 passes x both orders, 2000 clocks apart).** Each order, each assignment: the earlier cog takes the lock and the later does not, both second tries succeed: all 12 held (L205-L216 and L228-L239). The leg rows show a LOCKTRY lasting 6..13 clocks (engine A's e: 7, 7, 6, 6, 13, 13 in assignment 0), so the race window is a few clocks, far inside the 2000-clock leg spacing.

**Race, from the offB lines (script re-summed, 9 offB x 16 trials = 144 per assignment).**

| offB | A won / B won | discriminating | earlier e won / earlier s won | equal s | anomalies |
|---|---|---|---|---|---|
| Assignment 0 (A cog 1, B cog 2) | | | | | |
| 0 | 6 / 10 | 6 | 6 / 0 | 0 | 0 |
| 1 | 8 / 8 | 8 | 8 / 0 | 0 | 0 |
| 2 | 10 / 6 | 10 | 10 / 0 | 0 | 0 |
| 3 | 12 / 4 | 12 | 12 / 0 | 0 | 0 |
| 4 | 14 / 2 | 0 | 0 / 0 | 16 | 0 |
| 5..8 | 16 / 0 each | 0 | 0 / 0 | 0 | 0 |
| totals (L226) | | 36 | 36 / 0 | 16 (later e won 0) | 0 |
| Assignment 1 (A cog 2, B cog 1) | | | | | |
| 0..3 | 0 / 16 each | 0 | | | 0 |
| 4 | 2 / 14 | 0 | | 16 | 0 |
| 5 | 4 / 12 | 12 | 12 / 0 | 0 | 0 |
| 6 | 6 / 10 | 10 | 10 / 0 | 0 | 0 |
| 7 | 8 / 8 | 8 | 8 / 0 | 0 | 0 |
| 8 | 10 / 6 | 6 | 6 / 0 | 0 | 0 |
| totals (L249) | | 36 | 36 / 0 | 16 (later e won 0) | 0 |

Totals: BOTH TAKEN 0, NEITHER TAKEN 0, earlier-in-both lost 0, equal e 0, cogs not as assigned 0, in both assignments. "The lower cog won" in the discriminating trials: 36 of 36 and 36 of 36.
- - leg (lock returned): A e 11 C 0 C2 0; B e 12 C 0 C2 0: neither cog takes a returned lock: held (L250-L251).
- Controls: s_B - s_A = offB - offA within 8 clocks in every trial; every second LOCKTRY took the lock; assignment control: all held (L252-L254).

**Negative control did not fire?** It fired: 36 discriminating trials in each assignment (the program's `bFire` is true). The race is structural (the 4000-clock hold is longer than the other cog's whole attempt).

**Verdict re-derived by the program's chain.** BOTH/NEITHER 0; bFire true; bSlotAll true (36 of 36 earlier e in each assignment, no earlier-in-both loss, no later-e win on equal s); bPref true (the lower id won 36 of 36 in each assignment, i.e. the same cog id won whichever role); so SLOT and COG together: **INCONCLUSIVE**, "SLOT-ORDER and COG-PREFERENCE are not separated". START-ORDER is not met: the earlier s won 0 of 72 discriminating trials. Agrees with L255.
Replication: assignment 0's counts are identical, offB line for line, to the first run (A won 6, 8, 10, 12, 14, 16, 16, 16, 16; discriminating 36; equal s 16); the first run's SLOT-ORDER came from that single assignment, where the lower cog and the earlier e coincided.

**What the discriminating trials cannot separate, and what the other lines can.** In every discriminating trial the cog with the earlier e is the lower-id cog (cog 1), in both role assignments. Two readings give that: the hub slot order (cog 1's LOCKTRY completes first at that CT phase) or a fixed lower-id priority. I re-derive the following from the printed counts; it is not the program's verdict and the program's rule does not use it:
- The higher-id cog (cog 2) won 30 of 144 trials in assignment 0 and 30 of 144 in assignment 1 (B won 10 + 8 + 6 + 4 + 2 in assignment 0; A won 2 + 4 + 6 + 8 + 10 in assignment 1; script). A fixed lower-id priority is therefore not a rule that holds in every race trial: 60 of 288 trials were won by cog 2. In 56 of them the cog 2 engine also started earlier (s) and finished earlier (e); in 4 (the two equal-s rows, 2 of 16 each) the starts were equal and cog 2 won with the earlier e (later e won 0 of 32 equal-s trials).
- So the earlier e predicts the winner in 288 of 288 trials, and lower-id priority predicts 228 of 288 (the 4 equal-s losses and 56 earlier-start losses are the misses). The discriminating trials alone, which are all the pre-registered COG-PREFERENCE rule looks at, do not separate them; the equal-s rows are where the two predictions differ, and 4 of 32 there favour the earlier e. I read this as support for SLOT-ORDER over a fixed lower-id priority, on the premise that e's order is the hub-access order, but I do not upgrade the printed verdict: the rule was pre-registered on discriminating trials, and 4 trials from one phase of one cog pair are a small basis.
- 2 of 16 equal-s trials won by cog 2 in each assignment is what a slot rotation would give if cog 2's slot comes first in 1 of the 8 CT phases (1/8 x 16 = 2); the per-mVal split is not printed, so this is an inference.

**Alternative paths and reference frame.**
- One cog pair only: cogs 1 and 2 in both assignments (the pair is printed). COG-PREFERENCE as a preference for a specific cog pair, or SLOT-ORDER as a rotation that favours cog 1 in 7 of 8 phases, cannot be told from the assignments' mirror alone; a pair with a different slot distance (e.g. cogs 1 and 5) would separate them; not run.
- Premise: e's order is the hub-access order (not excluded by any leg). If the winner's LOCKTRY simply completes earlier because it won, e would follow the result; the + leg rows show the loser's attempt can be longer or shorter (leg rows: winner e 7, loser e 8; winner e 13, loser e 6), so the lock result does not fix the duration; the premise remains a premise.
- START-ORDER: refuted for these trials: 0 of 72 discriminating trials won by the earlier s.
- Equal-s tie-breaking: later e won 0 of 32.
- s and e are the program's own GETCT stamps around the LOCKTRY (the same instruction in both engines).
**VO row.** VO-J-108: INCONCLUSIVE on the pre-registered rule; the new rig measured cog ids and swapped roles as designed; START-ORDER excluded; the decision between SLOT-ORDER and a lower-id preference needs a second cog pair (rig change, not a re-run).

## 10. EF candidates (one-line claims; none filed)

1. H: "After a QMUL, a GETQX started 56 clocks after the QMUL's end (N_end = WAITX 50 + 6) completes in 2 clocks and one started 55 clocks after stalls 3 clocks; the result is ready 58 clocks after the QMUL's end; step sharp in 10 of 10 runs per point, one hub phase per load (N_issue 62 or 63 by load)."
2. F: "A QMUL in flight when the cog restarts itself with COGINIT at a cog address (no load): the first GETQX 21 clocks after the QMUL's end returns the old result, QMT 1, in 2 clocks (no stall), 3 of 3 runs; the same sequence with JMP stalls 48 clocks and returns the new product."
3. G: "A hub-exec cog's first-instruction GETCT lead depends on the start address: eight aligned offsets 28 bytes apart give eight leads (47 to 40 clocks at k = 0 in this load), a start at A+1..A+3 gives the lead of the long at A."
4. B, C, D, E: as the first-read `BV-03.md`, each replicated line for line.
5. A: "In 288 LOCKTRY race trials between cogs 1 and 2 in two role assignments, one cog took the lock in every trial (BOTH 0, NEITHER 0), the winner was the cog whose LOCKTRY completed first in 288 of 288 trials and the cog that started first lost 72 of 72 trials where start and completion orders disagreed; the lower cog id won all 72 of those trials, so completion order and lower cog id are not separated by them (the higher cog id won 60 of 288 trials, always with the earlier completion)." Cog pair (1,2) only.

## 11. Not checked, unsure

- Binary hash (none in the log). Operator facts from the dispatch.
- Arm A: the premise that e's order is the hub order; per-mVal winners (not printed); other cog pairs.
- Arm D: whether `$F` on LOCKNEW failure depends on lock 15 being held.
- Arm E: the "another cog's LOCKTRY takes the lock after release" control's raw numbers are not printed (only held).
- Arm H: why the QMUL's own length changed by one clock between loads (hub phase; the header says it is not set on purpose).
- Process: no gate run; this file and the scratchpad script only; nothing staged or committed.
