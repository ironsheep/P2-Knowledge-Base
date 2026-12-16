# BV-03 cogs-locks-cordic, re-run 3: second read

Second, independent reader. I did not open any `*-rerun3.md` file. Source `tests/test-bv-03-cogs-locks-cordic.spin2` at HEAD 61058d90 (unchanged in the working tree). Log `bench/logs/headless_261215-213755.log`. Every verdict below was re-derived from the raw printed values by `check03.py` (scratchpad, run with `python3 -I`); the printed class was never taken as given.

## 1. Log integrity

| Check | Result |
|---|---|
| `--- end of report: N` against my count (title line `=== BV-03` to the line before the end line) | 431 counted, 431 claimed: match |
| `=== END ===` present | yes |
| `[CUT]` | none |
| FAILED / NO VERDICT lines | 0 / 0 (125 lines end `-- held`) |
| VERDICT lines | 13 (one per sub-reading; arm C prints four) |
| Build size | `bench/build/test-bv-03-cogs-locks-cordic.bin` is 31,851 bytes; `run-summary.md:401` says 31,851 |
| Pins | none used (no pin at P32 or above) |

## 2. Errata and ledger check (timed instructions)

- QMUL, GETQX, GETCT, WAITX (arm H): EF-053 (hub access between a QMUL fill and its retrieval loses results). Engine H has no hub instruction between QMUL and GETQX (GETCT, QMUL, GETCT, WAITX, GETCT, GETQX, GETCT), so it is inside the clean shape. EF-117 (empty GETQX returns the last result, 2 clocks) is the stale-X control. E3 (GETCT WC stale upper long) is not engaged: no GETCT WC anywhere.
- Arm F: not inside EF-053's clean shape. The restart is a COGINIT (a hub instruction) between the QMUL and the GETQX. See F below.
- COGINIT, COGID, LOCKNEW, LOCKTRY, LOCKREL, LOCKRET: no erratum in the KB (E1 to E7, `p2kbArchSiliconErrata`) covers them. E7 needs a no-wait RDFAST; none is run in this program.
- Arm A uses CT1 targets and GETCT without WC: E3 does not apply (EF-081 says CT waits are exact).
- Silicon Doc `:3700`: LOCKREL WC "C ... whether the lock is currently taken ... register written with the cog ID of the current owner (if held) or last owner (if released)". That explains arm E's `D 1` on the second, own-cog LOCKREL (last owner = cog 1), so it is not a finding.

## 3. Arms

Normalization first: every figure is a count of CT clocks from GETCT stamps, so none depends on the true system clock (the sysclk figure only names them 200 MHz clocks).

### H, VO-J-097 (CORDIC latency)

Raw: 31 points, N_end 40..70, 10 runs each.

- N_end 40..55: stalled 10 of 10; at every one `N_end + GETQX clocks = 58` (18+40, 17+41, ..., 3+55). 
- N_end 56..70: stalled 0 of 10, GETQX 2 clocks. No mixed point.
- `N_issue - N_end = 8` in every sweep run; the + leg has 94 - 86 = 8, the - leg 10 - 4 = 6.
- My classes: N_end frame CLEAN-STEP, smallest 2-clock N_end 56, largest stalled 55. N_issue frame CLEAN-STEP, smallest 64, largest stalled 63. Same as printed.
- Normalized against: N_end = clocks from the end of the QMUL (tc - tb + 2) to the start of the GETQX; N_issue = clocks from the start of the QMUL (tc - ta); GETQX clocks = td - tc - 2 (its own GETCT removed).
- Ledger: the stalled total of 58 clocks from the QMUL's end to the GETQX's end equals EF-053's 58 and CSV:282's maximum. EF-117's 52 is not reproduced here (different frame or code path; not chased).
- Observation (not chased): the "ready" time is 58 after the QMUL's end both in the sweep (QMUL 8 clocks long) and in the - leg (QMUL 6 long), but 66 and 64 after its issue. The end frame is the invariant one across these two code paths. One observation per path, so it is only an indication.
- Limits: the QMUL's own length (8) never varied, so the hub phase of the hand-off was not swept ("for the QMUL hub phases these runs had" stands). Premise P1 (every GETCT stamps at the same point of its 2 clocks) is not tested.
- Cross-check between arms: the + leg of arm F (JMP) has its result ready at E = 10 + 48 - 2 = 56 after the QMUL's end, the same 56 that arm H finds as its first 2-clock N_end. Two different engines agree.

### F, g2-5 (QMUL in flight across a self-restart)

Raw, all three runs identical: + leg (JMP) first read 15, GETQX at E 10 took 48, X 42, QMT 0; - leg (restart, nothing in flight) E 37, 2 clocks, X 15, QMT 1; arm (restart) E 21, 2 clocks, X 15, QMT 1.

- Result ready at 56 (earliest + leg); the arm's GETQX began at E = 21 < 56 in all runs, so the command was in flight at the read. The control (registers kept, first read 15 written after the restart) held.
- My class: EMPTY-OLD, same as printed. Normalized against: E = clocks after the end of the QMUL; GETQX clocks as in H.
- What the log shows is: after a COGINIT self-restart, the first GETQX 21 clocks after the QMUL's end did not stall and returned the old 15 with QMT 1, exactly as the - leg does. It does not show that the restart "drops the command". Two things are open. (1) The + leg has no hub instruction between QMUL and GETQX, the arm has a COGINIT. EF-053 found hub access between a CORDIC issue and its retrieval loses results (there at FILL 2 and above; the single-QMUL case was clean). No arm runs a non-restarting hub instruction (an RDLONG, say) in that gap. (2) Nothing reads the CORDIC again later, so a result that arrives after the read and is held for a later GETQX would not be seen.
- Reading stands as the observation, not as the mechanism sentence in the VERDICT text.

### G, g2-6 (hub-exec start against address)

Raw (first launch of each case only): k = 0..7 at offset 0: 41 48 47 46 45 44 43 42 (8 distinct); aligned offsets 0, 28, ... 196: 41 40 39 38 37 36 35 34 (8 distinct); +1..+3: 41 41 41; 85..87: 38 38 38. Lead = t1 - t0 (launcher GETCT before COGINIT to the target's first GETCT), in CT clocks, at the launcher's WAITX k hub phase.

- My classes: ADDRESS-DEPENDENT; unaligned SAME-AS-LONG (the +1..+3 leads equal the long at 0 and the long at 84). Same as printed. + leg (eight distinct leads over k) and - leg (equal over repeats) held.
- Not reproducible: the per-case agreement of the three launches is printed only as the leg line; I see one lead per case.

### B, g5-13 (which free cog COGINIT new starts)

Raw: three runs, identical picks for eight busy sets: {0}->1, {0,1}->2, {0,1,4}->5, {0,2}->1, {0,1,6}->7, {0,4}->1, {0,1,2,4}->3, {0,1,4,6}->5. I recomputed both rules from the masks: every pick equals pair-fill; lowest-free fails on {0,1,4}, {0,1,6}, {0,1,4,6} (it gives 2). Legs held (cogs 0..6 busy -> 7; all busy -> `$8000_000F`, EF-120). Class PAIR-FILL, same as printed. Eight sets of 255 only; a rule that agrees on all eight is not excluded.

### C, g5-14 (COGINIT's D and C)

Raw, same in all three runs: mode 0 (new, WC) C 0, D 2, probe 2; mode 1 (all busy) C 1, D $F, none; mode 2 (new, no WC) D $0000_0010 = the D given; mode 3 (explicit cog 4, WC, D `$A5A5_5A04`) C 0, D $0000_0004, probe 4; mode 4 (explicit cog 3, cogs 2, 4, 6 busy, no free pair) C 1, D 3, probe 3; mode 5 (cog 3, nothing parked) C 0, D 3, probe 3.

- Classes as printed: no-WC D UNCHANGED; explicit D COG-ID (upper bits cleared too, D = 4); cog 3 STARTED with no free pair; odd C reads PAIR-SEARCH-C.
- Caveat on the label: modes 4 and 5 differ in two ways (no free pair anywhere; cog 2, cog 3's partner, busy). C = 1 in mode 4 fits "no free pair" and equally "the partner cog is busy". The reading that is shown is "C = 1 in mode 4, 0 in mode 5". Mode 4's start and C are measured side by side, as designed.

### D, g5-15 (COGID 8..15; LOCKNEW D on failure)

Raw (three runs equal): locks free before the arm `%0111111111111111` (lock 15 not free: the `-d` build's debugger, EF-218); COGID mask `%0000000000000011` (cog 0 and the engine's cog 1 busy only); 15 locks taken, last LOCKNEW C 1, D `$0000_000F`; first success D 0; false-condition D keeps `$5A5A_0B0B`.

- Classes: COGID 8..15 ZERO (an alias would copy bits 1:0 into 9:8). LOCKNEW D on failure WRITTEN, value `$0000_000F`. Same as printed.
- Caveat: the pool is exactly the 15 other locks and lock 15 is the debugger's. `$F` is both the failure value and the number of the held lock, so "D = 15 is a failure code" is not separated from "D names something about lock 15". Only the WC form is run (D after a failing LOCKNEW without WC is not).

### E, g5-16 (LOCKREL C on the holder's own release)

Raw (three runs equal): own cog 1 LOCKTRY C 1; own LOCKREL C 0, D 1; again C 0, D 1. Query by cog 2 while cog 1 holds: C 1, D 1. + leg, - leg and controls held.

- Class: the printed STATE-AFTER, restated as "own release with WC reads C = 0". The arm does not separate "C = lock taken after the release" from "C = another cog holds it": a query by a third cog on a freed lock (last owner cog 1) would. The Silicon Doc says "currently taken", which fits the first.

### A, g5-1 (LOCKTRY race), five cog pairs, two assignments

I parsed all 90 `offB` lines and 10 totals lines. For each pair and assignment: the per-offB sums of discriminating, earlier-e-won, earlier-s-won and equal-s trials equal the totals line; 16 trials per line; `anomalies 0`; the printed cog ids equal the assignment (A on the lower cog in assignment 0, on the higher in 1). My pair classes (separation needs at least 4 discriminating trials with the higher cog's e earlier and 4 with the lower's, in each assignment):

| Pair | Discriminating (higher cog's e earlier) | Earlier e won | Earlier s won | Lower cog won | Mine |
|---|---|---|---|---|---|
| 0 (1,2) | 36 (0) in both assignments | 36 | 0 | 36 | NOT SEPARATED (expected) |
| 1 (1,5), 2 (3,7) | 24 (12) | 24 | 0 | 12 | SLOT-ORDER |
| 3 (1,6), 4 (2,7) | 26 (20) | 26 | 0 | 6 | SLOT-ORDER |

- Equal-s trials: 16 per pair and assignment, later e won 0 of them, BOTH 0, NEITHER 0, earlier-in-both lost 0. All 60 + leg trials (B 2000 later, A 2000 later, 5 pairs x 2 assignments x 3 passes) took the earlier cog as winner and both second tries; the - leg (lock returned) C 0 C2 0 for both. Controls held.
- COG-PREFERENCE (lower id) is excluded on pairs 1 to 4: the lower cog won 12 of 24 and 6 of 26 discriminating trials. COG-PREFERENCE (higher id) excluded. START-ORDER excluded (earlier s won 0). Arm: 4 of 4 designed pairs separated and agree, so SLOT-ORDER, same as printed.
- The ten totals lines equal, count for count, the working model pre-registered in the header (36/0/36/2, 24/12/12/8, 26/20/6/10: disc, higher-e-earlier, lower-e-earlier, equal-s higher-e-earlier). That is a prediction met, not a fit.
- Normalization: s and e are GETCT stamps before and after the LOCKTRY, offsets are clocks from the shared CT1 target. Premise (not excluded by any leg): the order of e is the order of the hub accesses. "Earlier e wins" is close to a restatement of that premise; what the data adds is that earlier s and the cog id do not win.

## 4. Unexplained observations (recorded, not chased)

1. Arm H, `N_issue - N_end` is 8 in the sweep but 6 in the - leg: the QMUL's own length differs by 2 between the two engine paths.
2. Host stamps: the 100 ms `waitms(100)` between the end-of-report line and `=== END ===` reads 96 ms by the host's stamps here (and 96, 96, 95 ms in the other three logs). BV-08's 20,000,000-CT-clock DIAG wait reads 89 ms. A host/USB latency artefact is the likely reading, but nothing in these logs tells it from a clock difference. No figure in these arms uses wall time.

## 5. Results

| Arm | Verdict (mine) | VOID |
|---|---|---|
| H, VO-J-097 | CLEAN-STEP in both frames: smallest 2-clock GETQX at N_end 56 (largest stalled 55), N_issue 64 (largest stalled 63); QMUL hub phase not swept | no |
| F, g2-5 | EMPTY-OLD as an observation (GETQX at E 21 returns old 15, QMT 1, no stall); the restart-drops-the-command mechanism not isolated (COGINIT is a hub instruction in flight, EF-053; no later read) | no |
| G, g2-6 | ADDRESS-DEPENDENT; unaligned SAME-AS-LONG | no |
| B, g5-13 | PAIR-FILL (8 sets, 3 identical runs) | no |
| C, g5-14 | no-WC D UNCHANGED; explicit D COG-ID; explicit odd cog STARTED with no free pair; C = 1 in mode 4, 0 in mode 5 (label PAIR-SEARCH-C not separated from partner-busy) | no |
| D, g5-15 | COGID 8..15 ZERO; failing LOCKNEW WC writes `$0000_000F` (lock 15 held by the debugger, so not separated from a lock-number reading) | no |
| E, g5-16 | own LOCKREL WC reads C = 0 (STATE-AFTER, not separated from owner-differs) | no |
| A, g5-1 | SLOT-ORDER on pairs 1 to 4 (pair 0 not separated, as designed) | no |

## 6. VOID list

None. All eight arms ran with every leg and control held and the log whole.

## 7. Points I could not reproduce

- G: only the first of the three launches per case is printed, so the agreement of launches (`bRepK`, `bRepA`, `bRepU`) and the "every launch reported" control are the program's `held`, not mine.
- H: the two controls (X is the run's own product; N_end = n + 6) are printed only as `held`; I checked their consequences (N_end + GETQX = 58, N_issue - N_end constant), not the product values.
- A: the higher-cog-earlier count, the lower-cog-won count and the equal-s breakdown exist only in the totals lines (no per-trial values), so the pair separation (4 and 4 trials) rests on the printed totals. I checked what the per-offB lines can check (discriminating, earlier e, earlier s, equal-s sums).
- The ledger's EF-117 figure of 52 clocks is not reproduced by any printed number here.

## 8. Re-running my scripts

```
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/sr3/check03.py \
  /workspaces/P2-Knowledge-Base/engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-213755.log
```
