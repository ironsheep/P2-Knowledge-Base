# BV-05 multi-cog-hub, re-run 2: first-reader analysis (2026-12-15)

First reader of the re-run. Verdicts re-derived from raw values against the pre-registered contract; printed VERDICT lines were in view. Nothing is filed.

- Log (`L<n>` = file line): `bench/logs/headless_261215-181048.log`, 293 lines.
- Program `tests/test-bv-05-multi-cog-hub.spin2`: clean in `git status`, last commit `f47e9e69` (17:50, before the 18:10 run): HEAD ran. Changed since the first run: printing only (the MIXED-read detail of arm A2, rig review rounds 7-8 in `rig-review/BV-05.md`); no gate, leg, class or timing changed.
- First run for replication: `headless_261215-160312.log` (`BV-05.md`, `BV-05-second-read.md`). Board P2-EC, Rev C, N = 1 (dispatch).
- Script: `/tmp/claude-1000/s/525132025012/scratchpad/r2c/check_r2.py` (integrity; arm T per-pair sums; the decode of the arm A2 RF reads against the two models in section 4); the timestamp-stripped diff of the two logs (shell).

## 0. Log integrity

| Check | Value |
|---|---|
| `--- end of report` | 1 (L287): `266 lines above` |
| Lines counted (title L21 to last VERDICT L286) | 266 = claimed (script) |
| `=== END ===` | present (L288), detected (L289) |
| `[CUT]` | 0 |
| Timestamps | 283 stamped lines, none out of order; the run took 21 s (L20 18:10:49 to L288 18:11:09) |
| Download | completed (L19) |

## 1. Summary

| Arm / case | Verdict (re-derived) | Printed agrees | First run | VOID | VO row |
|---|---|---|---|---|---|
| A, WRLONG at X + 1 / + 2 / + 3, all forms | NOT-SEEN-GAP-9+ each | yes | identical | no | VO-J-063 |
| A, WRWORD at X + 3, all forms | NOT-SEEN-GAP-9+ | yes | identical | no | VO-J-063 |
| A, per form (XL x 3, XW, RB x 4) | NOT-SEEN-GAP-9+ each (8 form verdicts) | yes | identical | no | VO-J-063 |
| A2 WF (loaded writer), WRLONG at X + 1 / + 2 / + 3 | SEEN-SPLIT each | yes | identical | no | VO-J-063 |
| A2 WF, WRWORD at X + 3 | SEEN-SPLIT | yes | identical | no | VO-J-063 |
| **A2 RF (loaded reader)**, RDLONG X + 1 / + 2 / + 3, RDWORD X + 3 | **NO VERDICT** (- leg failed, 4 of 4 cases) | yes | NO VERDICT (the first VOID) | **VOID, same cause** | VO-J-063 |
| W block-write visibility | STAGGERED (D = 8m) | yes | identical | no | VO-J-126 |
| R block-read mid-write | STAGGERED (D = -8m) | yes | identical | no | VO-J-128 |
| T two cogs, one long | SLOT-ORDER (224 of 224 discriminating, 112 of 112 equal-s) | yes | identical | no | VO-J-127 |

Replication: a stripped-timestamp diff against the first run shows only the header, the buffer addresses (X `$E500` against `$E180`; F `$E7A4` against `$E424`), the new detail lines of arm A2, and the logged values that carry F. Arms A, A2 WF, W, R and T are line-for-line the same raw.

VOID list for this log: A2 RF (all four cases), cause below (section 4); everything else not VOID.

## 2. Arm A, crossing writes, seven cog pairs (VO-J-063; L39-L91)

Contract: a crossing write by one cog (WRLONG at X + 1, 2, 3; WRWORD at X + 3) read by another cog at every offset -24..+24 and CT phase 0..7, in three read forms (XL crossing RDLONG, XW crossing RDWORD, RB `SETQ #1` RDLONG of L0 and L1), seven pairs, two runs. SEEN-SPLIT if any MIXED read; NOT-SEEN-GAP-G+ needs the reads to straddle the write (OLD at -24, NEW at +24, every pair, phase and run) and the same form to read the reference (two WRLONGs, L0 then L1) MIXED in every pair; G is the reference's measured spacing.
**Raw.**
- Every crossing case in every form: MIXED reads per pair, run 1: `0 0 0 0 0 0 0` (XL X+1, X+2, X+3: L41-L43; XW X+3: L53; RB X+1, X+2, X+3, WRWORD X+3: L59-L62), straddled in every pair and phase, runs agree.
- + leg (bytes one by one, 16 clocks apart): MIXED in every pair: XL 172..220, XW 171..192, RB 188..236 per pair (L44, L54, L63): held. - leg (aligned access): 0 MIXED per pair, OLD at -24 and NEW at +24: held (L46, L56, L65).
- Reference (two WRLONGs): 64 MIXED per pair in every pair for XL (three rows), XW, RB (L47-L51, L57, L66): the reference reads MIXED in every pair and phase. Reference spacing (L1 landing after L0): 9..9, "one constant of a full turn (9) or more: yes" (L69). 64 = 8 phases x 8 offsets, which is what a 9-clock gap read by two longs one clock apart gives (g - 1 = 8 offsets per phase): the arithmetic agrees with G = 9.
- Time lock: lateness writer 6..6, reader 6..6, dmeas less dcmd 0..0, trials outside 0..16: 0 (L68). Held (L70).
**Re-derived.** No MIXED read in any crossing case while the same read form read the reference MIXED in every pair: NOT-SEEN-GAP-9+ for each of the eight (form, case) rows and, by the all-forms rule (SEEN-SPLIT if any form's, else INCONCLUSIVE if a form's runs differ, else the stronger NOT-SEEN), NOT-SEEN-GAP-9+ for the four cases. Agrees (L74-L91).
**Alternatives and reference frame.** The verdict excludes a split whose two parts land 9 or more clocks apart for these reads; a split with parts on adjacent clocks is unobservable by every read form here (the program says so). Seven cog pairs, X at one alignment (mod 32 = 0), unloaded cogs. VO row VO-J-063.

## 3. Arm A2 WF, the writer under its own FIFO load (VO-J-063; L92-L186)

Contract: RDFAST (no wait) 2 clocks before the crossing write in the writing cog; RB read by another, unloaded cog; offsets -56..+56. SEEN-SPLIT only when the same write and read unloaded (arm A's RB case) never read MIXED, in both runs, and straddled the write.
**Raw (all four cases; pairs (1,2) logged).**
- MIXED reads per pair, run 1: `144 144 144 144 144 144 144` for each of WRLONG X+1, X+2, X+3, WRWORD X+3; OLD at -56 and NEW at +56 in every pair, phase and run: yes; runs agree (L94-L100). First MIXED read: pair (1,2), CT phase 4, dcmd 4, read `$C396_E100 $0000_0000` (X + 1), `$96E1_0000 $0000_0000` (X + 2), `$E100_0000 $0000_0000` (X + 3 and the word).
- + leg (bytes): 396..444 MIXED per pair: held. - legs (aligned long, aligned word after the same RDFAST): 0 MIXED per pair, OLD at -56, NEW at +56: held (L104-L105); MIXED at trial 0 of a run: 0; logged: 0 (L146-L151).
- Unloaded counterpart (arm A's RB read, same write): 0 MIXED (L59-L62; printed again as "unloaded (arm A ...): MIXED reads 0" at L131, L135, L139, L143): straddled (OLD at -24, NEW at +24, yes).
- Stretch (FIFO-loaded cog's e - s, crossing less aligned): 7..7 at six s mod 8 values and 0..0 at two; per pair: stretched by 9 or more in 0 s mod 8 values; greatest lo 7 (L130).
- MIXED-read detail: the logged reads (trials 60-67, dcmd 4..11) all have v0 = the whole new first long (`$C396_E100`, `$96E1_0000`, `$E100_0000`) and v1 = 0: the first part landed, the second had not; none carries `$E7A4` or a repeated long. Per CT phase (run 1, all pairs): 0 24 168 168 168 168 168 144.
**Re-derived.** MIXED exists in every pair, in both runs (runs agree), the + leg held, the - legs held (no MIXED, OLD to NEW), the unloaded counterpart never MIXED and straddled: **SEEN-SPLIT** for the four cases; the stretch (7 clocks, below one turn) plays no part in this class. Agrees with L132-L144.
**What it says.** Under its own FIFO load (an RDFAST two clocks before the access) a crossing write is read half-written by another cog: the first long new, the second old. In 24 consecutive offsets per phase and pair at phases 2..6 (168 / 7) the second part had not landed; the final state is whole NEW at +56. So the second part of the loaded writer's crossing write lands later than the first by a gap this sweep sees as about 25 clocks (my reading of the 24-offset window for a read pair one clock apart; not a gated number), against 0 MIXED with no load.
**Alternatives and reference frame.** The load is one RDFAST of 16 longs at F (mod 32 4, slice 1); other FIFO states or rates not run; reader is unloaded and uses `SETQ #1` RDLONG (the RB form only); the "no MIXED unloaded" reference is arm A's own run in the same program; a read-side contamination (section 4) is not present in these reads (v1 is 0, v0 the whole new long, no `F`), so it is a real split, not the RF effect. VO row VO-J-063.

## 4. Arm A2 RF, the reader under its own FIFO load: VOID, and what the new prints show (VO-J-063; L187-L251)

**The VOID.** - leg (an aligned RDLONG X and RDWORD X after the same RDFAST, never MIXED, OLD at -56, NEW at +56 in every pair, phase and run): FAILED in both rows (L189). The aligned rows read MIXED per pair `1 0 0 0 0 0 1` (pairs (1,2) and (2,1), run 1) and "OLD at -56 and NEW at +56: no" (L116, L118). The + leg held (L188). Per the contract this is a rig-level failure of a - leg: NO VERDICT, all four cases (L193-L205). Re-derived: agrees. The first run's VOID and this one have the same cause class.

**What the new prints give (every MIXED read is now logged, L206-L251).**
1. **The aligned reads that failed the - leg.** MIXED at trial 0 of a run, all pairs and runs: 4; per CT phase run 1: `2 0 0 0 0 0 0 0` (phase 0 only); logged: pair (1,2), run 1 and run 2, and pair (2,1), run 1 and run 2, all at trial 0, CT phase 0, dcmd -56, read `$0000_E7A4` (L207-L216). That is 4 of the 4 trial-0 reads on the cog pairs whose reader is cog 2 or cog 1; the other five pairs read zero at trial 0 (so OLD) and every later trial is OLD then NEW. At trial 0 and dcmd -56 the read is made 56 clocks before the writer's write; the right value is 0. The value read, `$E7A4`, is F, the RDFAST's hub address operand, printed in the header (L24, `FIFO F = $0000_E7A4`); in the first run F was `$E424` and the reads were `$E424`: the datum follows F, it is not a constant of the program.
2. **The crossing reads at trial 0.** The first MIXED read of each case is the same trial (pair (1,2), phase 0, dcmd -56): `$A400_00E7` (X+1), `$E7A4_0000` (X+2), `$00E7_A400` (X+3), `$0000_A400` (RDWORD X+3) (L107-L113). Script decode: if both longs read (the long at X and the long at X + 4) are `$0000_E7A4`, the four forms read exactly `$A400_00E7`, `$E7A4_0000`, `$00E7_A400`, `$0000_A400`: all four match. So at trial 0 the loaded reader's hub reads returned F in every part, not memory. The X+1 form and the + leg show trial-0 MIXED on all 14 pair-runs (14 of 14, not 4), so for that form the contamination reaches every pair; the other pairs' values are not logged at trial 0.
3. **Trial 1.** The first logged read beyond trial 0 for the + leg and X+1 case is pair (1,2), run 1, trial 1, phase 1, dcmd -55, read `$0000_00E7` = F >> 8 (L218, L225): the first part again F (in the form's byte shift), the second 0 (L1 not yet F). So the effect lasts at least into trial 1 for this form.
4. **A second effect, from about trial 58 on, in the cases.** The logged reads at trials 58-67 (dcmd 5..11, just after the write lands) are `$E100_0000`, `$E1A5_C396` (X+1), `$96E1_0000`, `$96E1_A5C3` (X+2), `$C396_E100`, `$C396_E1A5` (X+3), `$0000_E100`, `$0000_E1A5` (RDWORD X+3). The whole new values are `$1EA5_C396`, `$691E_A5C3`, `$3C69_1EA5`, `$0000_1EA5`. If the second part of the read returns the long at X again (not the long at X + 4), the four forms read `$E1A5_C396`, `$96E1_A5C3`, `$C396_E1A5`, `$0000_E1A5`: all four match the logged completed values exactly (script). The logged reads with a zero first part (`$E100_0000`, `$96E1_0000`, `$0000_E100`) fit the same model with the first access made before the write landed (old, zero) and the second made after it (the new long X). So: after the write, a loaded reader's crossing read returns the right first part and the first long again for the second part, at about every offset after the write lands (about 54 of 113 offsets per pair and phase: 431 / 8 = 54 MIXED per phase, L106-L113). The whole new value is never read, so "NEW at +56" fails, consistent with the - leg's failure above and the same rig-level NO VERDICT.
5. **Control.** The unloaded counterpart of the same read (no RDFAST): 0 MIXED per pair in every row, OLD to NEW (L120-L123). The + leg (bytes, 16 clocks apart) reads MIXED as constructed (436-484 per pair, L114).

**Is it explained?** Not by the prints. What the prints establish: (a) the contamination follows the RDFAST in the reading cog (unloaded counterpart clean, loaded writer WF clean); (b) the datum at trial 0 is the RDFAST's address, and it moves with F; (c) it is confined to trial 0 (and trial 1 for the X+1 form) in the aligned and the other crossing forms, and on pairs (1,2) and (2,1) for the aligned form; (d) later, the second access of a crossing read returns the first long. The documented behaviour (Silicon Doc :3005) is that random accesses after an RDFAST wait for the FIFO's slices and then read hub RAM normally, so (b) and (d) are not what the documentation predicts. Two readings fit the prints, neither shown: a rig defect (a register or address in the reader engine holding F where a result is expected) or a silicon behaviour of a hub read issued two clocks after a no-wait RDFAST. The program's source read found no plain defect (the round 7 note); the prints do not separate them. What would: the same reader after a blocking RDFAST (D[31] = 0), or after a longer gap than two clocks, or with F pointing at a buffer holding a pattern other than its own address; and one dummy trial before trial 0.

**VOID or not.** VOID (NO VERDICT) for all four RF cases: the - leg failed. The contamination also means every MIXED read in the RF rows is not a split, so no class can be read from them; the RF question stays open. VO row VO-J-063 (A2 RF part) stays open.

## 5. Arm W, block-write visibility (VO-J-126; L252-L261)

Raw (phase 0 edges, `dmeas` of the first NEW read): arm: 10 18 26 34 42 50 58 66, D = 0 8 16 24 32 40 48 56; + leg (WAITX 8m after the stamp): 2 10 18 .. 58, D = 8m; - leg: 2 x 8, D = 0; D the same at every phase: yes; edges missing 0. Time lock held; legs held.
Re-derived: D = edge(m) - edge(0) = 8m at every m (the arm), equal to the + leg's 8m and not the - leg's 0: STAGGERED: long k + 8 of a SETQ #63 WRLONG block became visible 8 clocks after long k, one clock per long. Agrees (L261). Alternatives: one block size (64), one slice of longs (k = 3 + 8m); only phase 0 printed (the other phases gated "same: yes"). VO row VO-J-126.

## 6. Arm R, block-read mid-write (VO-J-128; L262-L271)

Raw: arm edges -1 -9 -17 -25 -33 -41 -49 -57, D = 0 -8 .. -56; + leg 2 -6 .. -54, D = -8m; - leg 2 x 8, D = 0; same at every phase: yes; edges missing 0. Re-derived: D = -8m: long k + 8 of the block took the other cog's write 8 clocks after long k would: STAGGERED, one clock per long. Agrees (L271). VO row VO-J-128.

## 7. Arm T, two cogs write one long (VO-J-127; L272-L286)

Raw per pair, both runs (136 trials x 2): discriminating (s and e ordered oppositely): (1,2) 42, (1,3) 32, (1,4) 26, (1,5) 24, (1,6) 26, (1,7) 32, (2,1) 42: total 224 (script); later e stayed in all, later s stayed in none; equal s 16 per pair, 112 total, earlier e stayed 0; equal e 0; "later-in-both did not stay" 0; NEITHER value whole 0; runs agree. A + B stayed = 272 in every pair (script). + leg (writes 200 clocks apart: the later write stays) and - leg (B writes Y + 32: A's value stays) held; time lock held (L281-L284).
Re-derived: the value of the cog whose WRLONG ended later (e) stays in 224 of 224 discriminating trials and 112 of 112 equal-s trials, the later start in none: **SLOT-ORDER** (not START-ORDER). Agrees (L286).
Alternatives and reference frame: e's order as the hub order is a premise (the program says so). COG-PREFERENCE is not tested in this arm (BV-03's arm A tests it). The per-pair sums show A (cog 1) staying 184, 168, 152, 136, 120, 104 of 272 against partners 2..7, i.e. falling as the partner's id rises, and the mirror pair (2,1) gives cog 1 the 184 again: a fixed lower-id or higher-id priority would give one cog 272 of 272; both cogs stay in many trials in every pair. That excludes a fixed cog priority for these seven pairs, from counts printed (not an arm outcome). VO row VO-J-127.

## 8. EF candidates (one-line claims; none filed)

1. A: "Crossing writes (WRLONG at X + 1, 2, 3; WRWORD at X + 3) were never read MIXED by a crossing RDLONG, a crossing RDWORD or a `SETQ #1` RDLONG of both longs, on seven cog pairs, two runs, every offset -24..+24 and CT phase, while the same reads of two WRLONGs spaced 9 clocks read MIXED in every pair: a split with parts 9 or more clocks apart is excluded for the unloaded writer; adjacent-clock parts are unobservable by these reads."
2. A2 WF: "When the writing cog executes a no-wait RDFAST of 16 longs two clocks before a crossing write (WRLONG at X + 1, 2, 3, WRWORD at X + 3), another cog reading both longs with `SETQ #1` RDLONG sees the first long new and the second old (144 MIXED reads per pair, run 1, on all seven pairs, both runs agreeing; the final value is whole new); with no RDFAST none (0)."
3. W: "A `SETQ #63` WRLONG block is seen by another cog's single RDLONGs one clock per long: long k + 8 8 clocks after long k, at every m and phase."
4. R: "A `SETQ #63` RDLONG block takes another cog's single-long write one clock per long the other way: -8m, at every m and phase."
5. T: "Of two cogs writing one long on seven pairs, the value of the write that ended later stays in 224 of 224 discriminating and 112 of 112 equal-start trials; cog 1 stays 184 of 272 against cog 2 and 104 of 272 against cog 7."
6. A2 RF (an observation, not a claim of a rule; the cause is not isolated): "A hub read two clocks after a no-wait RDFAST in a freshly started cog returned the RDFAST's address `F` (`$E424` then `$E7A4`) instead of the long at X (0), at trial 0 on the pairs with reader cog 2 or cog 1 (4 of 4 aligned reads); after the write lands, a crossing RDLONG after the RDFAST returned the first long again for its second part." Not for filing until a blocking-RDFAST and longer-gap control is run.

## 9. Not checked, unsure

- Why `F` arrives (section 4): the prints do not separate a rig defect from a silicon behaviour; a re-run with the discriminating variants named there would.
- Arm A2 WF's gap estimate (about 25 clocks) is my reading of the window width; the program's own stretch figure (7) is a different quantity (the writer's own instruction time).
- Trial-0 values on the pairs other than (1,2) are not logged; the X+1 form's 14 of 14 trial-0 MIXED count is printed, its values are not.
- Binary hash; operator facts from the dispatch.
- Process: no gate run; this file and the scratchpad script only; nothing staged or committed.
