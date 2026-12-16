# BV-05 multi-cog-hub, re-run 3: first-reader analysis (2026-12-15)

First reader of the re-run. Verdicts re-derived from the raw printed values against the pre-registered contract (header, ARM TABLE, rig-review rounds 9-14); the printed VERDICT lines were read last. Nothing is filed, staged or committed.

- Log (`L<n>` = file line): `bench/logs/headless_261215-213802.log`, 606 lines.
- Program `tests/test-bv-05-multi-cog-hub.spin2`: not in `git status` (clean against HEAD `61058d90`). Build `bench/build/test-bv-05-multi-cog-hub.bin` is 34,491 bytes (`ls -l`), the figure in `bench/run-summary.md` and in rig-review round 14. No binary hash in the log (not checked).
- Changed since re-run 2: arm A2 only (variants RFB, RFG, RFP on the read side, WFB, WFG on the write side, the discriminator table, printed MIXED-read detail; rounds 9-14). Arms A, W, R, T are compared with `headless_261215-181048.log` (`BV-05-rerun2.md`): `cmp_logs.py` reports 0 differing lines for each of A, W, R and T.
- Board: one board, P2 Edge, Rev C, as in the earlier reads (N = 1). Pins: none (header: no pins, nothing attached; no pin instruction in the file).
- Scripts, in the scratchpad (`python3 -I`): `/tmp/claude-1000/s/525132025012/scratchpad/r3/check_bv05.py <log>` (integrity; arm A and every A2 variant re-derived from the printed MIXED counts, legs and stretch lines; the RF decode of the logged reads; arms W, R from their printed edges; arm T re-summed) and `/tmp/claude-1000/s/525132025012/scratchpad/r3/cmp_logs.py <new> <old>`.

## 0. Log integrity

| Check | Value |
|---|---|
| `--- end of report` | 1 (L601): `580 lines above` |
| Lines counted (title L21 to last VERDICT L600) | 580 = claimed (script) |
| `=== END ===` | present (L602), detected (L603) |
| `[CUT]` | 0 |
| Timestamps | none out of order; 41.3 s from the program load (21:38:02.566) to END (limit 180 s; the rig estimate was 35-120 s) |
| Download | completed (L18) |
| Build size | 34,491 bytes = run-summary and rig-review round 14 |

Replication: arms A, W, R and T are line for line the same as re-run 2 (and, for the arm A rows, the first run). The header addresses moved (X `$F4E0`, F `$F784`, F2 `$F804`); no gated value did.

## 1. Summary

| Arm / case | Verdict (re-derived) | Printed agrees | Against re-run 2 | VOID | VO row |
|---|---|---|---|---|---|
| A, WRLONG at X + 1 / + 2 / + 3, all forms | NOT-SEEN-GAP-9+ each | yes | identical | no | VO-J-063 |
| A, WRWORD at X + 3, all forms | NOT-SEEN-GAP-9+ | yes | identical | no | VO-J-063 |
| A2 WF (loaded writer, 2 clocks after a no-wait RDFAST), 4 cases | SEEN-SPLIT each; **inside the E7 window: erratum control, not a reading of VO-J-063** | yes | identical | no | VO-J-063 |
| **A2 WFB (blocking RDFAST), 4 cases** | **INCONCLUSIVE** each (no MIXED read; the crossing write was stretched by 1 clock, not 9) | yes | new | no | VO-J-063 |
| **A2 WFG (28 clocks after the RDFAST), 4 cases** | **INCONCLUSIVE** each (same) | yes | new | no | VO-J-063 |
| A2 RF (loaded reader, 2 clocks after), 4 cases | NO VERDICT (- leg failed: the aligned reads read MIXED at trial 0); erratum control | yes | NO VERDICT | **yes** (rig-level, by design now a control) | VO-J-063 |
| A2 RFP (RF with the FIFO reading F2), 4 cases | NO VERDICT (same) | yes | new | **yes** | VO-J-063 |
| **A2 RFB (blocking RDFAST), 4 cases** | **INCONCLUSIVE** each (no MIXED read, not stretched) | yes | new | no | VO-J-063 |
| **A2 RFG (28 clocks after the RDFAST), 4 cases** | **INCONCLUSIVE** each (same) | yes | new | no | VO-J-063 |
| W block-write visibility | STAGGERED (D = 8m) | yes | identical | no | VO-J-126 |
| R block-read mid-write | STAGGERED (D = -8m) | yes | identical | no | VO-J-128 |
| T two cogs, one long | SLOT-ORDER (224 of 224 discriminating, 112 of 112 equal-s) | yes | identical | no | VO-J-127 |

VOID list for this log: A2 RF and A2 RFP (all four cases each), by the contract (a failed - leg is NO VERDICT). Both are the erratum controls (the header and rounds 11-13 say so); the failure is the expected signature of the documented window, not a rig fault (section 4). Everything else is not VOID.

## 2. Arm A, crossing writes, seven cog pairs (VO-J-063; L50-L102)

Re-derived from the printed rows (script). Forms XL (crossing RDLONG), XW (crossing RDWORD), RB (`SETQ #1` RDLONG of L0 and L1); cases WRLONG at X + 1, + 2, + 3 and WRWORD at X + 3; offsets -24..+24 (the write at one place, the read swept), CT phases 0..7, seven pairs, two runs.

- Every crossing row, all three forms: MIXED reads per pair `0 0 0 0 0 0 0`, OLD at -24 and NEW at +24 in every pair, phase and run (straddled), runs agree: 8 form rows.
- Reference (two WRLONGs, L0 then L1): printed spacing of L1's landing after L0 `9..9`; MIXED per pair 64 in every pair for each of the four rows of each form. The arithmetic: a gap of G = 9 clocks read by two longs one clock apart is MIXED at G - 1 = 8 offsets per phase, 8 phases = 64: agrees with G = 9.
- + leg (bytes one by one, 16 clocks apart): MIXED in every pair (XL 172..220, XW 171..192, RB 188..236). - leg (aligned): 0 MIXED, straddled. Time lock: lateness 6..6, 0 trials outside 0..16.
- Re-derived: each form row NOT-SEEN-GAP-9+; by the all-forms rule (SEEN-SPLIT if any form's, else INCONCLUSIVE if a form's runs differ, else the stronger NOT-SEEN) NOT-SEEN-GAP-9+ for the four cases. Agrees (L99-L102).
- Reference frame: the verdict is relative to the reference's measured 9-clock spacing in the same form; it excludes a split whose parts land 9 or more clocks apart for these reads and says nothing of parts one to eight clocks apart (the program says so). Unloaded cogs, X at one alignment (mod 32 = 0), one write instruction at a time.

## 3. Arm A2 under a FIFO load (VO-J-063; L103-L565)

**What each variant is** (header and rounds 9-14). WF: the writing cog runs a no-wait RDFAST of 16 longs 2 clocks before its crossing write; another unloaded cog reads with `SETQ #1` RDLONG. RF: the reading cog runs the RDFAST 2 clocks before its crossing read; the writer is an unloaded `SETQ #1` WRLONG. RFP: RF with the FIFO reading a patterned buffer at F2. WFB, RFB: the RDFAST is the blocking form. WFG, RFG: no-wait RDFAST, `WAITX #24`, then the access (28 clocks after the RDFAST began; 30 after the stamp). The classes: SEEN-SPLIT only when the legs held, the unloaded comparator never read MIXED and straddled; INCONCLUSIVE when there is no MIXED read and the FIFO load never stretched the crossing access by one slice turn (9 clocks or more) (never "atomic", D2); NO VERDICT on a failed leg or control.

**Legs and counts per variant (script, from the printed rows).**

| Variant | + leg MIXED per pair | - legs (aligned long, word): MIXED per pair, OLD/NEW | Cases: MIXED per pair (X+1, X+2, X+3, word X+3) | Straddled | Stretch of the crossing access, e - s less aligned, s mod 8 = 0..7 | Printed class |
|---|---|---|---|---|---|---|
| WF | 396..444 | `0 0 0 0 0 0 0` both; OLD -56, NEW +56 | 144 x7 in each of the four cases | yes | `7 7 7 7 7 7 0 0`; stretched by 9 or more: 0 | SEEN-SPLIT x4 |
| WFB | 252..300 | `0 x7`; yes | `0 x7` | yes | `1` at all eight; 0 | INCONCLUSIVE x4 |
| WFG | 220..268 | `0 x7`; yes | `0 x7` | yes | `1` at all eight; 0 | INCONCLUSIVE x4 |
| RF | 436..484 | **`1 0 0 0 0 0 1`** both; OLD/NEW **no** | 432..480 (X+1), 431..479 (the others) | no | `1 1 1 1 1 0 0 1`; 0 | NO VERDICT x4 |
| RFB | 576 x7 | `0 x7`; yes | `0 x7` | yes | `1` at all eight; 0 | INCONCLUSIVE x4 |
| RFG | 576 x7 | `0 x7`; yes | `0 x7` | yes | `1` at all eight; 0 | INCONCLUSIVE x4 |
| RFP | 436..484 | **`1 0 0 0 0 0 1`** both; OLD/NEW no | as RF | no | `1 1 1 1 1 0 0 1`; 0 | NO VERDICT x4 |

The unloaded comparators (arm A's RB rows for WF, WFB, WFG; the `unloaded counterpart` rows for the four read variants): MIXED 0 per pair, straddled, runs agree.

**Re-derived classes.** WF: legs held, MIXED in every pair in both runs, unloaded 0 and straddled: SEEN-SPLIT, as printed. WFB and WFG: legs held, no MIXED read, stretch 0 of 8 s phases by 9 or more (the crossing write took 1 clock more than the aligned one, as an unloaded one does): INCONCLUSIVE, as printed. RFB and RFG: the same: INCONCLUSIVE. RF and RFP: the - leg failed (aligned reads MIXED once on pair (1,2) and once on pair (2,1), at trial 0 of both runs, and not OLD at -56): NO VERDICT, as printed.

**WF's split (inside the documented window).** The first MIXED read of each case is pair (1,2), CT phase 4, dcmd 4: `$C396_E100 $0000_0000` (X + 1), `$96E1_0000 $0000_0000`, `$E100_0000 $0000_0000` (X + 3 and the word): the first long new, the second old; the whole new value reads at +56. MIXED per CT phase (run 1, all pairs) `0 24 168 168 168 168 168 144`; no MIXED read at trial 0. The loaded writer's crossing write took 7 clocks longer than its aligned one at six of eight s phases (`7..7` for s mod 8 = 0..5, `0..0` for 6 and 7). This is the same as re-run 2 (144 per pair, per case). WF's write begins 2 clocks after a no-wait RDFAST: inside E7 and EF-084/086 (a write issued under 16 clocks after a no-wait RDFAST is released before it lands). Whether the split is the erratum or a FIFO-load effect is not separated by WF; WFB and WFG are the outside-window rows, and they show no MIXED read.

**RF's signature decoded (script, `A2 RF decode`).** The writer's longs from the log's own reference row: L0 `$A5C3_96E1`, L1 `$5A3C_691E`; F `$F784` and F2 `$F804` from the header.
- First MIXED read of each RF case (trial 0, dcmd -56, pair (1,2)): `$8400_00F7`, `$F784_0000`, `$00F7_8400`, `$0000_8400` for RDLONG X + 1, + 2, + 3 and RDWORD X + 3; each is exactly what a crossing read returns when both longs read as F (`$0000_F784`): 4 of 4. RFP: `$0400_00F8`, `$F804_0000`, `$00F8_0400`, `$0000_0400`, exactly both longs = F2 (`$0000_F804`): 4 of 4. The value follows the FIFO's start address.
- The aligned - leg's failing reads: `$0000_F784` (RF) and `$0000_F804` (RFP) at trial 0, CT phase 0, dcmd -56, on pairs (1,2) and (2,1), runs 1 and 2: 4 of 4 reads.
- Later logged reads: at trial 1 of the X + 1 case `$0000_00F7` (first part F, second part 0). From the trial where the write lands, every logged read (23 of 23: trials 61..66, dcmd 5..10) fits only a second part equal to the long at X: `$E1A5_C396`, `$96E1_A5C3`, `$C396_E1A5`, `$0000_E1A5` are (L0, L0) and the four at trial 61 (one per case), `$E100_0000`, `$96E1_0000`, `$C396_E100`, `$0000_E100`, are (0, L0), the first part old and the second part the new long at X; none fits the new long at X + 4 (L1). The same shape in re-run 2 (section 4 there).
- RFB and RFG: no F read at trial 0 (MIXED at trial 0: 0 of every run), aligned - legs clean (0/0), every case 0 MIXED, + leg 576 per pair. RF, RFP, RFB, RFG ran the same pairs and the same trial 0.

**What the discriminators say.** Pre-registered (header): H_doc, the documented erratum (a hub read started under 16 clocks after a no-wait RDFAST returns the previous hub read's long; at trial 0 the previous hub read is the parameter read whose last long is F, F2 for RFP); H_rig, a rig defect that returns F whatever the RDFAST timing. RFB and RFG both absent = H_doc. Both are absent here, and RF and RFP carry the F / F2 signature on the same pairs: H_rig, if it acts at every RDFAST timing, is excluded; H_doc fits. There is no release at RFG or WFG (28-30 clocks), so no new finding against EF-208 (reads) or EF-088 (writes). The RF half and the write half of VO-J-063 themselves are INCONCLUSIVE: with the load absent (the FIFO filled and idle by 28 clocks, or the waiting form) the crossing access is 1 clock longer than an unloaded one, never 9, so "no split" is not "atomic" under the program's own rule.

**Alternatives, limits, reference frame.**
- RFB, RFG, WFB, WFG run different engine ops than RF, RFP and WF (r_op7..r_op10 and w_op11..w_op16 against r_op5, r_op6 and w_op7..w_op9). A defect specific to the RF/WF ops is not excluded by the log; the source reads of rounds 9, 10 and 13 found none. RFP uses RF's own ops and moves with F2, which both hypotheses predict.
- The "L0 read twice" decode of the post-write reads is a fit; the mechanism is not derived (rig-review round 13: unproven). The (0, L0) reads at trial 61 (second part newer than the first) are not predicted by "returns the previous read's long" alone.
- The unloaded comparator for WF, WFB, WFG is arm A's sweep (-24..+24, write at one offset) against the loaded rows' -56..+56: both straddle the write, but the comparison is across two sweeps.
- A FIFO pulled continuously (BV-04a arm R shows a streamer pulling the FIFO delays hub reads and a 64-long block) is not what these variants run: WFB, RFB and a fill finished by 28 clocks leave the FIFO idle, so the loaded-FIFO half of VO-J-063 is still open.

## 4. Errata and pins

| Instruction (arm / variant) | Reading |
|---|---|
| `RDFAST` no-wait (D[31] = 1), 2 clocks before the access (WF, RF, RFP) | inside E7 and EF-084, EF-086, EF-208 (access under 16 clocks after it): a documented window; stated in the header and printed as "[erratum window: control, not VO-J-063]" |
| `RDFAST` blocking (WFB, RFB) | the waiting form: no release (EF-084); one RDFAST per trial, so EF-074's blocking-after-no-wait window does not arise |
| `RDFAST` no-wait + `WAITX #24` (WFG, RFG) | access 28 clocks after the RDFAST began: outside the 16-clock window (EF-208 none at 16 or 18; EF-088 write at 16 protected); 28 is beyond the tested gaps |
| `WRLONG`, `WRWORD`, `WRBYTE`, `RDLONG`, `RDWORD` | E7 scope (EF-086): a released read or write at under 16 clocks; the loaded-cog rows are the ones in that window |
| `SETQ #1` RDLONG / WRLONG, `SETQ #63` blocks | E1 needs ALTx/AUGx between or a pointer step: none; the SETQ is directly before the block |
| `GETCT` | without WC only |

Pins: none. P0-P2 wire not touched; nothing at P32 or above.

## 5. Arm W, block-write visibility (VO-J-126; L566-L575)

Raw (phase 0 edges of the first NEW read): arm `10 18 26 34 42 50 58 66`, D = edge(m) - edge(0) = `0 8 16 24 32 40 48 56` (script recomputes D from the edges: equal); + leg (WAITX 8m after the stamp) `2 10 .. 58`, D = 8m; - leg `2 x 8`, D = 0; D the same at every phase, edges missing 0; time lock held. Re-derived: D = 8m at every m in the arm, equal to the + leg and not the - leg: STAGGERED. Agrees (L575). The measurement is at longs k = 3 + 8m (one slice); "one clock per long" is the inference from D = 8 per 8 longs, not a measurement of the longs between.

## 6. Arm R, block-read mid-write (VO-J-128; L576-L585)

Raw: arm edges `-1 -9 -17 -25 -33 -41 -49 -57`, D = `0 -8 .. -56` (recomputed); + leg `2 -6 .. -54`, D = -8m; - leg `2 x 8`, D = 0; same at every phase, missing 0. Re-derived: STAGGERED, D = -8m. Agrees (L585).

## 7. Arm T, two cogs write one long (VO-J-127; L586-L600)

Raw per pair, both runs (136 trials x 2): discriminating `42 32 26 24 26 32 42` = 224; later e stayed in all 224, later s in none; equal s 16 per pair = 112, earlier e stayed 0; equal e 0; later-in-both did not stay 0; neither value whole 0; A + B stayed 272 in every pair (script). + leg (writes 200 clocks apart) and - leg (B writes Y + 32) held; time lock held.
Re-derived: the value of the cog whose WRLONG ended later stays in 224 of 224 discriminating and 112 of 112 equal-s trials, the later start in none: SLOT-ORDER. Agrees (L600). Cog 1 (A) stays `184 168 152 136 120 104` of 272 against partners 2..7 and 88 of 272 as cog 2's partner in pair (2,1): not a fixed lower-id or higher-id priority.
Reference frame: e's order as the hub order is a premise (the program says so); BV-03 arm A's leg durations (BV-03-rerun3) show a LOCKTRY's end stamp follows the cog's hub slot, not the lock result, which supports the premise for LOCKTRY; not shown for WRLONG here.

## 8. Unexplained observations (recorded, not chased)

1. Arm A2 RF: after the write lands the second part of a loaded crossing read returns the long at X, never the long at X + 4 (23 of 23 logged reads); four of them (trial 61, one per case) have the first part old and the second part new. The mechanism is not derived.
2. Arm A2 WF: the loaded writer's crossing write takes 7 clocks longer than aligned at six s phases and 0 at two; MIXED reads occur only at CT phases 1..7 (`0 24 168 168 168 168 168 144`). Not explained.
3. Arm A2 RF: the loaded reader's crossing less aligned e - s is 1 at s mod 8 = 0..4 and 7 and 0 at 5, 6 (a released read completes early); the same row for RFB, RFG is 1 at all eight.

## 9. Not checked

- Binary hash (none in the log). Operator facts from the dispatch.
- Whether the engine ops of RF/RFP and WF carry a defect that RFB, RFG, WFB, WFG (different ops) would not show.
- A FIFO that is pulled continuously during the access (the streamer); gaps between 16 and 28 clocks; the write side of EF-208 at 28 clocks (EF-088 is tested at 16 only).
- Only pair (1,2)'s first MIXED reads and the capped six reads per row are logged for the A2 variants; the trial-0 values on the other pairs are not printed.
- Process: no gate run; this file and the scratchpad scripts only.

## 10. Result table

| Arm | Re-derived verdict | VOID | Same as the printed verdict? |
|---|---|---|---|
| A, WRLONG X + 1 / X + 2 / X + 3, all forms | NOT-SEEN-GAP-9+ | no | yes |
| A, WRWORD X + 3, all forms | NOT-SEEN-GAP-9+ | no | yes |
| A2 WF, 4 cases | SEEN-SPLIT (erratum control, not VO-J-063) | no | yes |
| A2 WFB, 4 cases | INCONCLUSIVE (not stretched) | no | yes |
| A2 WFG, 4 cases | INCONCLUSIVE (not stretched) | no | yes |
| A2 RF, 4 cases | NO VERDICT (- leg failed; erratum control) | yes | yes |
| A2 RFP, 4 cases | NO VERDICT (- leg failed; erratum control) | yes | yes |
| A2 RFB, 4 cases | INCONCLUSIVE (not stretched) | no | yes |
| A2 RFG, 4 cases | INCONCLUSIVE (not stretched) | no | yes |
| W | STAGGERED | no | yes |
| R | STAGGERED | no | yes |
| T | SLOT-ORDER | no | yes |

## 11. EF candidates (one-line claims; none filed)

Strength for every line: one board (P2 Edge, Rev C), the run of 2026-12-15 21:38 (two runs inside the program, seven cog pairs unless stated), bare board, no pins, 200 MHz.

1. **A.** "Crossing writes (WRLONG at X + 1, 2, 3; WRWORD at X + 3) were never read MIXED by a crossing RDLONG, a crossing RDWORD or a `SETQ #1` RDLONG of both longs, on seven cog pairs, two runs, every offset -24..+24 and CT phase, while the same reads of two WRLONGs spaced 9 clocks read MIXED in every pair: a split with parts 9 or more clocks apart is excluded for the unloaded writer; adjacent-clock parts are unobservable by these reads." Third load with identical rows (first run, re-run 2, re-run 3).
2. **E7 reads (RF, RFP, RFB, RFG; consistent with the documented erratum, not a new rule).** "A crossing RDLONG or RDWORD issued 2 clocks after a no-wait RDFAST in a freshly started cog returned both longs as the RDFAST's address operand at trial 0 (F `$F784`: `$8400_00F7`, `$F784_0000`, `$00F7_8400`, `$0000_8400`; F2 `$F804` when the FIFO read from F2) on pairs (1,2) and (2,1), runs 1 and 2; the same read after a blocking RDFAST, or 30 clocks after a no-wait one, never did (no F read at trial 0 and 0 MIXED reads in every aligned and crossing row of RFB and RFG)." Agrees with E7, EF-084, EF-086, EF-208; no release at 28-30 clocks, so nothing against EF-208. The value at trial 0 is the parameter block's last long (the previous hub read's long).
3. **E7 writes (WF, WFB, WFG; consistent with the documented erratum window, with the cause not separated).** "When the writing cog executes a no-wait RDFAST of 16 longs 2 clocks before a crossing write (WRLONG at X + 1, 2, 3, WRWORD at X + 3), another cog reading both longs with `SETQ #1` RDLONG sees the first long new and the second old (144 MIXED reads per pair, all seven pairs, both runs; the final value whole new; 0 with no RDFAST); the same write after a blocking RDFAST or 28 clocks after a no-wait one read 0 MIXED, but there the crossing write was 1 clock longer than aligned, not 9." Whether the split is the erratum or the FIFO load is not separated.
4. **VO-J-063, loaded half: no claim.** WFB, WFG, RFB, RFG are INCONCLUSIVE (the load did not stretch the access); the question needs a FIFO pulled during the access.
5. **W.** "A `SETQ #63` WRLONG block is seen by another cog's single RDLONGs 8 clocks apart for longs 8 apart (long k + 8 8 clocks after long k, at m = 0..7 and every CT phase)."
6. **R.** "A `SETQ #63` RDLONG block takes another cog's single-long write 8 clocks apart for longs 8 apart (D = -8m, at m = 0..7 and every CT phase)."
7. **T.** "Of two cogs writing one long on seven pairs, two runs, the value of the write that ended later stays in 224 of 224 discriminating and 112 of 112 equal-start trials; cog 1 stays 184 of 272 against cog 2 and 104 of 272 against cog 7."
