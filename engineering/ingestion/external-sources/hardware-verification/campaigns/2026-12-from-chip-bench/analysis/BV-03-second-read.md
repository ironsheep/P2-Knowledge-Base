# BV-03 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160304.log` (L = log file line), program
`tests/test-bv-03-cogs-locks-cordic.spin2` (S = program line). Group A, bare board, no wires, 2026-12-15,
Rev C, N = 1 board. Second reader: every verdict re-derived from the raw log lines with the program's own
pre-registered classes (verdict code S:851-863 H, S:933-941 F, S:1082-1100 G, S:1210-1222 B, S:1343-1367 C,
S:1489-1503 D, S:1585-1590 E, S:1781-1791 A; engines S:1797-2148).

**Order kept.** Written without opening `CF/analysis/BV-03.md`, `BV-04a.md` or `BV-04b.md`. At the start the
`analysis/` listing held no BV-03 or BV-04 file, and I did not read or run any other reader's script. The only
analysis file I read is `BV-15-second-read.md`, for its form. Standards read: AUTHORITATIVE-SOURCES §1.5.2 to
§1.5.5. I also read the P2KB entries for POLLQMT and LOCKREL and the Silicon Doc lines 184, 2210 and 3315 (to
read the QMT flag and the 55-clock statement).

**Method.** Script `/tmp/claude-1000/s/525132025012/scratchpad/s2/s2_bv03.py` parses the printed raw values and
recomputes classes (run with `python3 -I <script> <log>`). It reads only the log. Hand arithmetic is named where
used. A "label" below means the program printed a leg as `held` without printing the raw values behind it.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line (L229) | `--- end of report: 208 lines above ---`, whole, one line |
| Report lines counted from the `=== BV-03` title (L21) to the line before L229 | L21..L228 = 208, contiguous, all `Cog0`, no foreign line (script) |
| N against count | 208 = 208: **matches** |
| `Cog0  ` lines in the log | 215 = 5 loader (L13-15, L19-20) + 208 report + L229 + L230 (script) |
| Truncation | no `[CUT]`; longest report line 203 characters against LINE_MAX 400 |
| End marker | `=== END ===` L230, then the runner's shutdown lines |
| Clock | 20 MHz assumed in the program (`_clkfreq 200_000_000`); the log does not read the clock back |

LOG TAIL LOST does not apply. The header's "about 200 lines" was an estimate.

---

## 1. Arm H, VO-J-097 (CORDIC result latency, two frames)

**Raw lines:** L35-36 (+ and - legs), L39-69 (31 sweep points, N_end 40..70, 10 runs each), L70-71 (controls),
L72, L73.

**Controls and legs, from raw values**

- + leg (N_end 86 = WAITX 80 + 6, 2-clock GETQX in every run): L35 `10 of 10`, last N_issue 93. Held.
- - leg (no WAITX, stalls in every run): L36 `10 of 10`, last GETQX 54 clocks, N_end 4. Held.
- Control X is the run's own product (alternating operand pairs, so a stale X would fail): label only, the
  product is not printed. Control N_end = n + 6 and GETQX >= 2: label, but every point's N_issue range is a
  single value, so N_end was exact in all runs I can see.

**Re-derivation (script).** Every one of the 31 points prints a single N_issue (N_end + 7 at every point) and a
single GETQX clock count, and no point is mixed (0 < stalled < 10 never occurs). Stalled points are N_end
40..55 with GETQX 18, 17, .. 3 clocks; unstalled points are N_end 56..70 with 2 clocks. For every one of
the 160 stalled runs, N_end + GETQX clocks = **58**, exactly (printed as `58..58`, L72). So:

- smallest N_end with a 2-clock GETQX = 56, largest stalled N_end = 55: CLEAN-STEP;
- smallest N_issue = 63, largest stalled N_issue = 62: CLEAN-STEP.

**Reproduced** (L73), including both frames.

**The CORDIC clock answer as I read it.** A GETQX started 56 or more clocks after the end of its QMUL does not
stall (WAITX #50 between the stamps; N_end = n + 6); in the issue frame the figure is 63, because the QMUL here
took 7 clocks beyond its issue (N_issue - N_end = 7 at all 31 points). The result is ready 58 clocks after the
QMUL's end in every stalled run with zero spread, and a 2-clock GETQX that starts at 56 ends at 58. The
- leg gives the same 58 (N_end 4 + 54 clocks) while its N_issue is 9, so its QMUL took 5 clocks: in the
end frame the ready point does not move between a 7-clock and a 5-clock QMUL (58 in both), in the issue
frame it does (65 and 63). That is two QMUL lengths only, and the - leg prints its last run only. The Silicon
Doc says results are available 55 clocks after the hand-off (SD:3315, SD:184); the hand-off instant is not
observable from the cog, so I cannot say whether 58 after QMUL end agrees with 55 after hand-off. Neither of
the served figures (55 in prose, 52 in the doc's demo) is a measured quantity here. (WAITX #50 occupies 52
clocks, which may be what the demo's 52 counts; I did not read the demo and say nothing further.)

**Alternative paths the controls do not exclude**

1. One hub phase only. N_issue - N_end is 7 at every point, so every sweep run had the same QMUL length. The
   header says so ("phase neither swept nor set"); the verdict line carries "for the QMUL hub phases these
   runs had". A different cog or code position moves the QMUL length (the - leg shows 5).
2. Premise P1 (equal GETCT stamp points) is not excluded by any leg. A common offset cancels in both frames.
3. The control "X is the run's own product" cannot be re-derived: the product values are not printed.

Verdict: **CLEAN-STEP in both frames, N_end 56 and N_issue 63, at the one QMUL phase measured.** VOID: no.

---

## 2. Arm F, g2-5 cordic-restart

**Raw lines:** L75-90 (three runs of + leg, - leg, arm), L91-92, L93.

**Controls and legs, from raw values**

- + leg (JMP in place of the COGINIT): first read 15, GETQX at E 10 took 48 clocks, X 42, QMT 0, in all three
  runs (stall 48 > 2). Held.
- - leg (restart with nothing in flight): first read 15, E 37, 2 clocks, X 15, QMT 1, three runs. Held.
- Control registers kept: the first read printed is 15 in all nine lines (the 15 taken before the restart is
  written after it). Held.
- NOT-REACHED test: the + leg's result is ready at E + clocks - 2 = 10 + 48 - 2 = **56** (printed L91); the arm's
  restarted GETQX began at E = 21 in all three runs, 21 < 56, so a command in flight would still have been in
  flight. Reproduced.

**Re-derivation.** Arm: X 15, QMT 1, 2 clocks, three runs identical: EMPTY-OLD (not 42 with QMT 0, not another
pair). **Reproduced** (L93).

Why the reading is not a rig effect: POLLQMT returns the "read-but-empty" flag, which GETQX sets when it runs
"without any CORDIC results available or in progress" (P2KB POLLQMT; SD:2210, SD:3413). In the arm the GETQX
ran at 21 clocks after the QMUL's end, 35 clocks before the result would exist, and still read empty at 2
clocks. Two independent readings (the value 15, and QMT 1 with a 2-clock GETQX) agree that nothing was in
progress, and the + leg shows the same GETQX path stalls 48 clocks and reads QMT 0 when a command is in
flight.

**Alternative paths:** the restart could drop the command, or could clear the whole CORDIC channel of the cog;
the arm does not tell the two apart (the held 15 survives, so the held result is not cleared). One restart
point only (E = 21); a restart that lands later, nearer the delivery, is not run.

Verdict: **EMPTY-OLD.** VOID: no.

---

## 3. Arm G, g2-6 hubexec-start

**Raw lines:** L95-97 (leads), L98-101 (legs and controls), L102-103.

**Controls and legs**

- + leg (one address, k = 0..7, eight different leads): L95 `48 47 46 45 44 43 42 41`: eight distinct values.
  Held, reproduced.
- - leg (each k repeated gives the same lead every launch), control "every aligned launch reported", control
  "every aligned target stopped itself": **label only**. Only the first launch's lead per case is printed; the
  three launches per case and the stop flags are not, so I cannot re-derive them.

**Re-derivation (script).** Aligned offsets 0, 28, .. 196 at k = 0 (L96): `48 47 46 45 44 43 42 41`, not all
equal, so ADDRESS-DEPENDENT. The aligned row equals the k-sweep row cell for cell (difference 0 at all eight).
Unaligned (L97): `48 48 48 45 45 45` against the longs at offset 0 (48) and offset 84 (the fourth aligned
lead, 45): equal for all six, so SAME-AS-LONG. **Reproduced** (L102, L103).

**Alternative paths**

1. ADDRESS-DEPENDENT also needs "each aligned offset's launches agree" (S:1083), which is the label above.
   The printed ADDRESS-DEPENDENT line implies it held; the raw launches are not in the log.
2. The aligned-offset leads are identical to the k-sweep leads. Moving the address by 28 bytes and delaying the
   launch by one clock change the lead by the same amount: the start time depends on the hub slice of the
   address against the launcher's phase. This is the effect the arm names, not an artefact of it, but the log
   does not print the launcher's or the target's cog id, so "same launch phase in every aligned case" rests on
   the engine code being identical and cog 1 being taken each time (not printed).
3. SAME-AS-LONG is measured for u = 1, 2, 3 at two bases only. Whether the hub-exec start truncates the low two
   bits or fetches from the byte address is not separated by a lead.

Verdicts: address **ADDRESS-DEPENDENT**; unaligned **SAME-AS-LONG**. VOID: no (leg and control rest on labels,
see NOT CHECKED).

---

## 4. Arm B, g5-13 coginit-picks

**Raw lines:** L105-107 (+ and - legs), L108-110 (three runs of eight sets), L111, L112.

**Controls and legs.** + leg: cogs 0..6 busy, picked 7. - leg: all busy, COGINIT returned `$8000_000F`
(negative). Both held (L105-107). Control "every parker ran, every probe reported the id COGINIT returned":
label.

**Re-derivation (script, own implementation of the two rules).** Busy set -> pick, with lowest-free / pair-fill
as I recompute them (they agree with the printed pairs in all 24 cells):

| Busy set | Pick | Lowest-free | Pair-fill |
|---|---|---|---|
| {0} | 1 | 1 | 1 |
| {0,1} | 2 | 2 | 2 |
| {0,1,4} | **5** | 2 | 5 |
| {0,2} | 1 | 1 | 1 |
| {0,1,6} | **7** | 2 | 7 |
| {0,4} | 1 | 1 | 1 |
| {0,1,2,4} | 3 | 3 | 3 |
| {0,1,4,6} | **5** | 2 | 5 |

Picks are identical in runs 1, 2, 3. 24 of 24 picks equal pair-fill; 15 of 24 equal lowest-free. The three
discriminating sets all follow pair-fill. **Reproduced** (L112).

**Alternative paths.** "Cog after the highest busy" is excluded by {0,1,4,6} -> 5 (not 7). The requesting cog
is always cog 0, so a rule that depends on the requester is not tested. Two half-used pairs coexist only in
{0,1,4,6}, which chooses the lower one (5).

Verdict: **PAIR-FILL.** VOID: no.

---

## 5. Arm C, g5-14 coginit-d-wc

**Raw lines:** L114-152 (three runs of six modes), L150, L151-154.

**Controls and legs, from raw values (script)**

- + leg mode 0: C 0, D after $2 = probe cog 2 (>= 2), every run. Held.
- - leg mode 1: C 1, D $F, probe -1, every run. Held.
- Controls: mode 2 probe in cog 2; mode 3 probe in cog 4; mode 5 probe in cog 3, every run. Held. Parker control:
  label.

**Re-derivation.**

- New, no WC (mode 2): C 2 (no read), D after `$0000_0010` = the preset `C_NEW`, every run: UNCHANGED.
- Explicit D (mode 3): D after `$0000_0004` for preset `$A5A5_5A04`: COG-ID (the whole D is replaced, upper
  bits cleared, so a low-nibble-only write would not give 4).
- Mode 4 start (cog 3 with cogs 2, 4, 6 and the launcher in cog 1 busy: no pair has both cogs free): probe in
  cog 3, every run: STARTED.
- Odd C: mode 4 C 1, mode 5 C 0, every run: PAIR-SEARCH-C.

All four sub-verdicts **reproduced** (L151-154).

**Alternative paths.** Mode 4 and mode 5 differ only by the parkers, so C = 1 follows "no free pair", but a
free-pair test with a different pairing (the launcher's cog 1 sits in pair (0,1) in both modes) is not varied.
Mode 4 prints D after = $3 with C = 1: the start and the D write occur although C reports failure, which is the
reading, not a rig fault, because the probe reports from cog 3.

Verdicts: no-WC D **UNCHANGED**; explicit D **COG-ID**; mode-4 start **STARTED**; odd C **PAIR-SEARCH-C**.
VOID: no.

---

## 6. Arm D, g5-15 cogid-locknew

**Raw lines:** L156 (pool), L157-174 (three runs), L175-176.

**Controls and legs (script, every run).** COGID mask `%0000000000000011` (cogs 0 and 1 busy, engine cog 1):
+ leg (C = 1 for n = 0 and own id) holds; - leg (cogs 2..7 read 0) holds; first LOCKNEW D = $0 (<= 15) holds;
false-condition D = `$5A5A_0B0B` (preset kept, capture check) holds; last LOCKNEW C 1 with 15 locks taken
holds.

**Re-derivation.** COGID n WC, n = 8..15: bits 8..15 of the mask are 0 in all three runs; ALIAS would have set
bits 8 and 9 (cogs 0 and 1 are busy and the + leg shows the rig sees them): ZERO. LOCKNEW after the pool ran
out: D = `$0000_000F` against the preset `$5A5A_0B0B`, same in every run: WRITTEN, `$F`. **Reproduced**
(L175-176). 15 locks taken is consistent with the pool line (lock 15 not free before the arm, L156).

**Alternative paths.** The pool state at the failing LOCKNEW is the same in every run (15 locks held by the
engine, lock 15 held by something else, the debugger of the -d build per the header). D = 15 on failure is
therefore measured for one pool state: whether it is the number of the one lock held elsewhere or a fixed
failure value is not separable here. COGINIT all-busy also writes `$F` (arm C mode 1), a hint of a common
failure value but not a test of it.

Verdicts: COGID 8..15 **ZERO**; LOCKNEW D on failure **WRITTEN `$F`**. VOID: no.

---

## 7. Arm E, g5-16 lockrel-c

**Raw lines:** L178-199 (three runs), L200.

**Controls and legs (script).** Holder cog 1: LOCKTRY C 1. Query cog 2: LOCKREL C 1, D 1 = the holder's id
(+ leg), all runs. Own release (cog 1): LOCKTRY C 1, LOCKREL C 0, D 1 = its own id (control), again C 0
(- leg), all runs. Held.

**Display note.** The `holder` and `query` lines print fields their engine mode never writes: the holder's
`LOCKREL C 0 D 0 ; again C 0 D 0` and the query's `LOCKTRY C 0` and `again C 0 D 0` are the zero-initialised
block, not measurements. Only the query's `LOCKREL C 1 D 1`, the holder's `LOCKTRY C 1` and the `own` line are
readings. No verdict uses the zeros.

**Re-derivation.** Own release C = 0 in all three runs: STATE-AFTER. **Reproduced** (L200). It agrees with the
P2KB text "C = 1 if lock is currently taken": after the release the lock is not taken.

**Alternative paths.** The query by a non-holder returned C 1 and the holder's id without freeing the lock
(the holder's own release followed), which matches the P2KB statement that only the holder releases. One lock
(lock 0), one holder cog per run.

Verdict: **STATE-AFTER.** VOID: no.

---

## 8. Arm A, g5-1 locktry-race (negative control checked first)

**Raw lines:** L202-213 (six + legs), L214-222 (nine offB rows), L223-224 (- leg), L225 (totals), L226-227
(controls), L228.

**The negative control fired.** After `lockret` the lock is not allocated; both engines then ran
(`A s 0 e 11 C 0 C2 0 ; B s 0 e 12 C 0 C2 0`, L223): neither took it, first try or second. The program requires
all four C values 0 (S:1760) and printed `held` (L224). The rig can report "neither took the lock", and the
verdict's NEITHER branch (S:1782) is therefore live; it printed 0 (L225). The positive legs: in six trials 2000
clocks apart the earlier cog took the lock, the later did not, and both second tries took it (L202-213). So the
arm is not INCONCLUSIVE for a failed negative control.

**Re-derivation (script).** Per offB (16 trials each, A won + B won = 16 in every row), discriminating
trials 6, 8, 10, 12, 0, 0, 0, 0, 0 (sum **36**), all won by the earlier e (36), earlier s won 0; equal s 16, all
at offB 4, with A winning 14 and B winning 2 and **later e won 0** (so the winner had the earlier e in all 16);
earlier-in-both lost 0; BOTH 0; NEITHER 0; anomalies 0 in every row. Totals match L225 exactly. SLOT-ORDER's
condition (nSlot = nDisc, no lost, no late-e at equal s) holds. **Reproduced** (L228).

**Could the verdict be reached for another reason?**

1. A fixed preference for engine A (first started, so very probably the lower cog id; the ids are not printed)
   would also give 36 of 36 on the discriminating trials, because every discriminating trial is of one kind (A
   later in s, earlier in e). Against it: B won 30 trials where it was earlier in both s and e (offB 0..3: 10, 8,
   6, 4) and B won 2 of the 16 equal-s trials, in both of which its e was earlier. The two equal-s B wins are the
   only trials that separate "earlier e wins" from "A wins unless B is earlier in both s and e". Two trials, one
   board.
2. e is the stamp after LOCKTRY, and the premise "e's order is the hub-access order" is not tested by any leg.
   e - s runs 6..13 clocks (L202-213), the right size for a slot wait, but the winner could in principle be
   decided somewhere the stamp does not see.
3. The synchronisation control (s_B - s_A = offB - offA within 8) and the second-LOCKTRY control are labels;
   per-trial s and e are not printed, so I cannot re-derive nSync = 0, nC2 = 0 or any single trial.

Verdict: **SLOT-ORDER**, supported chiefly by 36 of 36 and 16 of 16 trials, with the equal-s B wins as the
discriminating evidence. VOID: no (negative control fired; see 2 and 3 above for what is not excluded).

---

## 9. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| H VO-J-097, N_end frame | CLEAN-STEP, N_end 56 (largest stalled 55) | yes | no |
| H VO-J-097, N_issue frame | CLEAN-STEP, N_issue 63 (largest stalled 62), one QMUL phase | yes | no |
| F g2-5 cordic-restart | EMPTY-OLD | yes | no |
| G g2-6 address | ADDRESS-DEPENDENT | yes (repeat flags are labels) | no |
| G g2-6 unaligned | SAME-AS-LONG | yes | no |
| B g5-13 coginit-picks | PAIR-FILL | yes | no |
| C g5-14 new, no WC | UNCHANGED | yes | no |
| C g5-14 explicit D | COG-ID | yes | no |
| C g5-14 mode-4 start | STARTED | yes | no |
| C g5-14 odd C | PAIR-SEARCH-C | yes | no |
| D g5-15 COGID 8..15 | ZERO | yes | no |
| D g5-15 LOCKNEW D on failure | WRITTEN `$F` (one pool state) | yes | no |
| E g5-16 lockrel-c | STATE-AFTER | yes | no |
| A g5-1 locktry-race | SLOT-ORDER (negative control fired) | yes | no |

**VOID list:** none.

**Points where I could not reproduce a printed value:** none. Every class, sum and total recomputes from the raw
lines. What I could not re-derive because the log prints only the label: arm G's repeat, report and stop flags;
arm A's sync and second-try controls and its per-trial values; arm H's operand-product control; arm B's parker
control; arm C's parker control; arm F's and H's per-run values beyond the printed aggregates.

## 10. NOT CHECKED

- Recompile and the built binary's size and hash (not in the log). The log names `build/test-bv-03-cogs-locks-cordic.bin`;
  that the source at HEAD is the version built was taken from the task statement.
- That the log came from the intended build and load (operator statement).
- Engine cog ids in arms A and G (not printed), so "A is the lower cog" is inferred from pair-fill (arm B), not read.
- Premise P1 (GETCT stamp points) and the QMUL hub phase (one phase observed; the - leg shows another).
- Any run beyond N = 1 board; repeated identical runs show stability, not coverage (§1.5.5).
- The Silicon Doc demo that gives 52: not read.
