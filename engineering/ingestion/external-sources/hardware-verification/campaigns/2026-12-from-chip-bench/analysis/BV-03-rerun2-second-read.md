# BV-03 re-run 2 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-181043.log` (L = log file line), program
`tests/test-bv-03-cogs-locks-cordic.spin2` at HEAD f47e9e69, the version run (S = program line). One board,
Rev C, no pins, DEBUG on cog 0. Changed since the Group A run: arm A only (lock race: cog ids printed, role
swap, loud failure) per rig-review/BV-03.md Rounds 3 and 4. Arms H, F, G, B, C, D, E re-run unchanged.
Second reader: every verdict re-derived from the raw log lines with the program's classifiers (S:773-896 arm H,
901-963 arm F, 1004-1122 arm G, 1127-1244 arm B, 1249-1389 arm C, 1436-1525 arm D, 1546-1612 arm E, 1617-1872
arm A) and the engine images (S:1882-2217).

**Order kept.** Written without opening `CF/analysis/BV-03-rerun2.md` or any script of the other reader's. The
only analysis-folder read was a directory listing (names).

**Method.** By hand from the printed values, plus the throwaway parser
`/tmp/claude-1000/s/525132025012/scratchpad/r2d/rerun2_check.py` (run as `python3 -I <that path> <CF>/bench/logs`;
read-only). Numbers not marked "by hand" come from it.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Title (L21) to the line before the closing line (L256) | L21..L255 = 235 lines, contiguous, all `Cog0` (`contiguous True`, `foreign 0`) |
| Closing line L256 | `--- end of report: 235 lines above ---`, whole; **N = 235 = counted: matches** |
| End marker | `=== END ===` L257 directly after; shutdown lines follow |
| Truncation | `[CUT]` 0; longest report line 236 characters against LINE_MAX 400 |
| Prediction block | L24-35 lists arms H F G B C D E A, the cog-assignment wording and the INCONCLUSIVE-on-failed-control line (L34) |

LOG TAIL LOST does not apply. Run time 2.2 s of a 30 s limit.

---

## 1. Arm H, VO-J-097 CORDIC latency (L36-75)

**Raw:** + leg `N_end 86: 2-clock GETQX in 10 of 10 (last N_issue 92)`; - leg `no WAITX, N_end 4: stalled in 10
of 10 (last GETQX clocks 54, N_issue 8)`; sweep N_end 40..70, 10 runs each (L41-71).

- Stalled 10 of 10 for N_end 40..55 and 0 of 10 for 56..70 (script: no partial points). So the smallest N_end
  with a 2-clock GETQX is **56**, the largest stalled **55**: hiStall < lo2 -> CLEAN-STEP. N_issue: 2-clock from
  **62**, largest stalled **61** -> CLEAN-STEP. N_issue - N_end = 6 at every point (script).
- GETQX clocks fall by one per N_end (18 at 40 to 3 at 55, 2 from 56): N_end + GETQX clocks = 58 for every stalled
  run (printed `stalled runs ... 58..58`, L74; script `[58]`), the step is one point wide.
- Legs: + leg 10 of 10 (86 is past the step), - leg 10 of 10 stalled; controls `X is the run's own product`
  (the two operand pairs alternate; a stale X fails) and `N_end = WAITX n + 6 and GETQX >= 2` held (L72-73).

**Reproduced.** `smallest N with a 2-clock GETQX: N_end 56 (CLEAN-STEP; largest stalled 55), N_issue 62 (CLEAN-STEP;
largest stalled 61) -- for the QMUL hub phases these runs had`.

**Other routes.**
1. *Phase.* The sweep and the + leg run with a QMUL 6 clocks long (N_issue - N_end = 6 at every sweep row, L41-71;
   + leg 92 - 86 = 6, L37). The - leg ran with 4 (L38: 8 - 4); my reading of the code is that its path takes the
   `tjnz` branch (S:1887, 1896), so its QMUL meets the hub slot at another phase. By hand: N_issue - N_end = tb - ta
   - 2 = the QMUL's own length. Yet N_end + GETQX = 58 at both phases (the - leg: 4 + 54 = 58). The result is ready 56
   clocks after the QMUL ends at both phases the log shows; the N_issue figure (62) would be 60 at the 4-clock phase.
   So 56 in the N_end frame held across the two phases that occurred and 62 in the N_issue frame belongs to the
   6-clock one; the verdict text says "for the QMUL hub phases these runs had". Only two phases occurred and the
   sweep's was one.
2. *Stale X.* The product of the other pair, the alternate, is the only stale value the engine could return; the
   control reads each run's own product.
3. *GETCT stamping premise P1* (header): a common stamp offset cancels in both frames; the absolute 56 carries it.
Verdict: VO-J-097 **CLEAN-STEP in both frames: N_end 56, N_issue 62**. VOID: no.

---

## 2. Arm F, g2-5 CORDIC across a restart (L76-95)

**Raw (3 identical runs):** + leg JMP `first read 15 ; GETQX at E 10 took 48 clocks, X 42, QMT 0`; - leg empty `E 37 took
2 clocks, X 15, QMT 1`; arm restart `E 21 took 2 clocks, X 15, QMT 1`; `+ leg result ready at E = 56`; condition: every
arm read began before that.

- + leg: X = 42 (F_NEW), QMT 0, GETQX took 48 > 2, first read 15: held. - leg: X 15, QMT 1, 2 clocks: held. Control:
  the 15 read before the restart was written after it in all three restarted programs: held.
- ready E = E + GETQX clocks - 2 = 10 + 48 - 2 = **56** (agrees with arm H's N_end 56). Arm E = 21 < 56 in every
  run: the command was in flight at the read.
- Arm class: X = 15 and QMT = 1 -> class 1 EMPTY-OLD, all three runs.

**Reproduced.** **EMPTY-OLD** (restart drops the command in flight). **Other routes.** X = 15 is the last result
read, not the register's start value (the register starts 0). The arm's restarted read took 2 clocks, like the
empty read of the - leg, and unlike the 48-clock stall of the + leg, so a delivered result is excluded. A restart
that reset the CORDIC *and* something else is not told apart (header: the restart path). VOID: no.

---

## 3. Arm G, g2-6 hub-exec start against address (L96-105)

**Raw:** k = 0..7 at offset 0: `47 46 45 44 43 42 41 48`; aligned offsets 0, 28, ..., 196 at k = 0: `47 46 45 44 43 42
41 40`; unaligned (1, 2, 3 and 85, 86, 87): `47 47 47 44 44 44`.

- + leg: eight leads all different (script `all distinct True`): held. - leg: each k repeated gives the same
  lead every launch (the verdict would be INCONCLUSIVE otherwise, S:1105): held. Controls held.
- The eight aligned leads are not all equal -> **ADDRESS-DEPENDENT**. Unaligned: offset 1..3 -> 47 = the long at
  offset 0 (47); 85..87 -> 44 = the long at offset 84 (index 3: 44): `[True x6]` -> **SAME-AS-LONG**.

**Reproduced** both verdicts. **Other routes.** t0 and t1 are GETCTs in two cogs (low long, same counter): no
frame problem for a 47-clock interval. The k sweep's 48 at k = 7 is the rotation wrapping (47 - 7 = 40 + 8),
consistent with an 8-clock slot rotation. VOID: no.

---

## 4. Arm B, g5-13 COGINIT new picks (L106-114)

**Raw:** `cogs 0..6 busy: picked 7 ; all busy: COGINIT returned $8000_000F`; three runs of eight sets, identical:
`%00000001->1 (1/1) %00000011->2 (2/2) %00010011->5 (2/5) %00000101->1 (1/1) %01000011->7 (2/7) %00010001->1 (1/1)
%00010111->3 (3/3) %01010011->5 (2/5)`.

- Each pick against (lowest free / pair-fill): lowest-free matches 5 of 8 (misses on {0,1,4}: 5 vs 2, {0,1,6}: 7
  vs 2, {0,1,4,6}: 5 vs 2); pair-fill matches **8 of 8** (script). Runs 2 and 3 equal run 1 (nDiffer 0).
- + leg (7 picked), - leg (negative return $8000_000F), probe-id control held.

**Reproduced.** **PAIR-FILL.** **Other routes.** Only the three sets {0,1,4}, {0,1,6}, {0,1,4,6} separate the rules
and all three went to pair-fill; a third rule that agrees with pair-fill on these eight would not be told apart
(header). VOID: no.

---

## 5. Arm C, g5-14 COGINIT D and C (L115-156)

**Raw (3 identical runs):** mode 0 `C 0 D after $2 probe in cog 2`; mode 1 `C 1 D after $F probe in cog -1`; mode 2 `C 2 (not
read) D after $10 probe in cog 2`; mode 3 `C 0 D after $4 probe in cog 4`; mode 4 `C 1 D after $3 probe in cog 3`; mode 5
`C 0 D after $3 probe in cog 3`.

- + leg: C 0, D = started cog 2 = probe: held. - leg: C 1, D $F, no probe: held. Controls: mode 2 starts (probe 2),
  mode 3 starts cog 4, mode 5 starts cog 3: held.
- Mode 2 D = $10 = C_NEW (D untouched) -> **UNCHANGED**. Mode 3 D = $4 = D[3:0] -> **COG-ID**. Mode 4 probe in cog 3 -> start
  **STARTED** with cogs 2, 4, 6 busy. C mode 4 = 1, mode 5 = 0 -> **PAIR-SEARCH-C**.

**Reproduced** all four. **Other routes.** Mode 4's busy set is cogs 2, 4, 6 plus the launcher in cog 1 and cog 0:
no pair is free ((0,1) full, (2,3), (4,5), (6,7) half-used), as the header says. The probe id comes from the probe's own
COGID (S:2028), not from COGINIT's D. VOID: no.

---

## 6. Arm D, g5-15 COGID n WC and LOCKNEW D (L157-178)

**Raw (3 identical runs):** `engine cog 1 ; COGID n WC, n = 15..0: %0000000000000011 ; locks taken 15, last LOCKNEW C 1 D
$0000_000F ; first D $0 ; false-condition D $5A5A_0B0B`; locks free before the arm `%0111111111111111`.

- Busy bits only at n = 0 and n = 1 (cog 0 and the engine cog 1): bits 8..15 all 0 -> ZERO. + leg (COGID 0 and own id
  read C 1) held; - leg (cogs 2..7 read 0) held; first D = 0 (a lock number); false-condition D = the preset (capture check);
  15 locks taken (lock 15 is the debugger's) and the last LOCKNEW C 1: held.
- LOCKNEW on failure: D = $F in every run, not the preset $5A5A_0B0B -> WRITTEN, same value all runs.

**Reproduced.** COGID 8..15 **ZERO**; LOCKNEW D on failure **WRITTEN ($0000_000F in every run)**. **Other routes.**
D is preset to the sentinel immediately before each LOCKNEW (S:2084), so $F is not left over from a successful one.
VOID: no.

---

## 7. Arm E, g5-16 LOCKREL own release C (L179-202)

**Raw (3 identical runs):** holder `cog 1 LOCKTRY C 1`; query `cog 2 LOCKREL C 1 D 1` (D = holder's id); own `cog 1 LOCKTRY C 1 ;
LOCKREL C 0 D 1 ; again C 0 D 1`.

- + leg: query while another cog holds: C 1, D = holder 1: held. Controls: after release another cog's LOCKTRY takes the
  lock; own release's D = own id 1: held. - leg: query after release C 0: held. Own LOCKREL C = 0 -> class 0.
**Reproduced.** **STATE-AFTER.** **Other routes.** The holder's own `LOCKREL C 0` is read after its LOCKTRY C 1 in the
same engine; a stale C would be the LOCKTRY's 1, which it is not. VOID: no.

---

## 8. Arm A, g5-1 LOCKTRY race, two cog assignments (L203-255)

The arm the re-run changed. Assignment 0: engine A (offA 4) on cog 1, B on cog 2 (printed `cogs A 1 B 2`).
Assignment 1: B started first on cog 1, A on cog 2 (`cogs A 2 B 1`). Each assignment is 144 trials: offB 0..8, 16 trials
per offB (8 phases x 2 passes).

**Legs and controls, from raw.**
- + legs: 12 lines (3 passes x 2 orders x 2 assignments), each `A s 0 e n C . C2 1 ; B s +/-2000 ...`: the earlier cog
  C 1 and the later C 0, both second tries C2 1 in every line. Script: 12 of 12 held. (L205-216, L228-239.)
- - leg (lock returned): `A C 0 C2 0 ; B C 0 C2 0` (L250): held.
- Controls: s_B - s_A = offB - offA within 8; second tries took the lock; **assignment control** (A the lower cog in
  every trial of assignment 0, the higher in assignment 1): held (L252-254). `cogs not assigned as the assignment says
  0` in both totals lines (L226, L249).

**Counts re-derived from the per-offB lines (script).**

| | A won | B won | discriminating | earlier e won | earlier s won | equal s |
|---|---|---|---|---|---|---|
| assignment 0 (A cog 1, B cog 2) | 114 | 30 | 36 (6+8+10+12) | 36 | 0 | 16 |
| assignment 1 (A cog 2, B cog 1) | 30 | 114 | 36 (12+10+8+6) | 36 | 0 | 16 |

- The printed totals lines match (L226, L249): discriminating 36, earlier e 36, earlier s 0, lower cog won 36, equal s
  16 (later e won 0), equal e 0, BOTH 0, NEITHER 0, earlier-in-both lost 0. Per offB `anomalies 0` everywhere; A + B
  = 16 at every row.
- Predicates (S:1839-1855), from those counts: bFire (both assignments have a discriminating trial) **TRUE: the
  negative control fired** (36 and 36). bSlotAll (earlier e won every discriminating and equal-s trial, nothing lost)
  TRUE. bStartAll (earlier s) FALSE. bPrefLow (lower-id cog won every discriminating trial in both) TRUE.
- Decision chain: BOTH/NEITHER 0 -> not; bFire TRUE -> not "did not fire"; `bSlotAll and bPref` TRUE -> the printed
  `INCONCLUSIVE - the earlier completion and one cog id win together in every discriminating trial of both assignments:
  SLOT-ORDER and COG-PREFERENCE are not separated` (L255). **Reproduced exactly.**

**What the raw values say beyond the pre-registered reading (not a verdict).**
- START-ORDER is excluded by value: earlier s won 0 of 72 discriminating trials.
- The higher cog won 60 of 288 trials (30 in each assignment), never in a discriminating trial: 56 were trials where
  it was earlier in both s and e (assignment 0 offB 0..3: B won 10+8+6+4 = 28; assignment 1 offB 5..8: A won 4+6+8+10 =
  28) and 4 were equal-s trials (offB 4: B won 2 of 16, A won 2 of 16), where `later e won 0`, so the higher cog had the
  earlier e. A strict "the lower cog always wins" is therefore contradicted by those 60 trials. The pre-registered
  COG-PREFERENCE reads only discriminating trials, and the program counts equal-s apart, so it still prints
  not-separated; I do not override it.
- Why no discriminating trial separates the two: by hand, a discriminating trial needs one cog to start later but
  complete earlier; every one of the 72 is the lower-id cog starting later (offB 0..3 in assignment 0, offB 5..8 in
  assignment 1) and completing earlier. Not one discriminating trial has the *higher* cog completing earlier despite a
  later start, so the discriminating set cannot tell "earlier hub access wins" from "lower cog wins" for this cog
  pair. My inference (not checked on silicon): with cogs 1 and 2 adjacent in a one-slice-per-clock rotation (SD:2999), the
  lower cog's slot always comes just before the higher cog's, so the higher cog can complete earlier only when it starts
  earlier or at the same clock. The header's "not excluded: one cog pair" covers it; a pair with a larger id gap would
  test it, which is the arbiter's call.

**Other routes.** Premise: e's order is the hub order (header S:196). Stale cog ids: gCogA / gCogB are set in the same
call as the trial and the assignment control counted every trial (`nBad` 0), so the printed `cogs A 1 B 2` / `A 2 B 1` is
for every trial. A fixed per-cog offset in `e - s` would look like a cog-id preference; the data do not separate it from
the slot effect for this pair.

Verdict: **INCONCLUSIVE (SLOT-ORDER and COG-PREFERENCE not separated; START-ORDER excluded)**; legs, controls and the
negative control all held, so this is the arm's pre-registered open reading, not a failed rig. VOID: no (question
stays open, not a finding).

---

## 9. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| H VO-J-097 | CLEAN-STEP, N_end 56 (largest stalled 55), N_issue 62 (61); same phase caveat | yes | no |
| F g2-5 | EMPTY-OLD (E 21 < ready 56) | yes | no |
| G g2-6 address | ADDRESS-DEPENDENT | yes | no |
| G g2-6 unaligned | SAME-AS-LONG | yes | no |
| B g5-13 | PAIR-FILL (8 of 8; lowest-free 5 of 8) | yes | no |
| C no-WC D | UNCHANGED | yes | no |
| C explicit D | COG-ID | yes | no |
| C explicit odd cog start | STARTED | yes | no |
| C explicit odd C | PAIR-SEARCH-C | yes | no |
| D COGID 8..15 | ZERO | yes | no |
| D LOCKNEW D on failure | WRITTEN ($0000_000F) | yes | no |
| E g5-16 | STATE-AFTER | yes | no |
| A g5-1 locktry race | INCONCLUSIVE: SLOT-ORDER and COG-PREFERENCE not separated (negative control fired, 36 + 36; legs held) | yes | no |

**VOID list:** none. Arm A is not VOID: every leg and control held; it is INCONCLUSIVE by its own rule and gives no
finding (SLOT-ORDER is not established; START-ORDER is excluded by value).

**Points where I could not reproduce a printed value:** none. All 24 pick cells, the arm A counts and the decision
chain, the arm H step in both frames, and the arm G lead sets recompute.

## 10. NOT CHECKED

- A recompile and the binary's hash (none in the log); that the log came from the intended build and load.
- Per-trial values of arm A (only per-offB sums print): "the higher cog never completed earlier in a discriminating
  trial" is derived from the sums and from the printed `lower cog won` count, not from individual trials.
- Why the higher cog's win counts follow the offsets (my slot-rotation account of it is an inference).
- Arm H at a QMUL hub phase other than the 6-clock one (only that phase and, once, a 4-clock one occurred).
- Arm B's busy sets beyond the eight, arm C beyond the six modes, and any cog pair other than (1,2) in arm A.
