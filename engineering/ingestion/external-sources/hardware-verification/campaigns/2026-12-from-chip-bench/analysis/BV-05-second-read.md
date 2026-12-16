# BV-05 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160312.log` (L = log file line), program `tests/test-bv-05-multi-cog-hub.spin2` (S = program line).
Bare board, nothing attached, 2026-12-15, Rev C, N = 1 board, two cogs locked to one CT target (cog pairs (1,2) (1,3) (1,4) (1,5) (1,6)
(1,7) (2,1) in arms A, A2, T; (1,2) in W, R). Source at HEAD (`git status` on `tests/` is clean) is the version run; the binary hash is
not in the log. Second reader: every verdict re-derived from the raw log values with the program's own rules (`cls_of` S:657-669,
`a_scan` S:990-1054, `a_form` S:1150-1207, `a_gap` S:1269-1317, `a2_form` S:1456-1529, `e_scan`/`e_check`/`arm_e` S:1602-1836,
`t_race`/`arm_t` S:1888-2034; engines S:2086-2312, combination tables S:2036-2077).

**Order kept.** Written without opening `CF/analysis/BV-04c.md`, `BV-05.md` or `BV-06.md`; no other reader's analysis or script was
read. `BV-15-second-read.md` was opened as the form only.

**Method.** `/tmp/claude-1000/s/525132025012/scratchpad/s3/recompute_bv05.py` (reads the log only): integrity counts; parses all 37 arm A and
A2 rows and re-applies the leg, control, attribution and verdict rules; recomputes D from the printed edges in arms W and R; recomputes arm T
counts from its seven pair lines. No hand arithmetic beyond what the script prints.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Title `=== BV-05` | L21 |
| Closing line | L199 `--- end of report: 178 lines above ---`, whole |
| Report lines L21..L198 | 178, contiguous; N = 178: **matches** |
| Truncation | `[CUT]` 0; longest report line 312 against LINE_MAX 400 |
| Engine failures | none (`did not report` appears only in the four A2-RF NO VERDICT boilerplate lines L151, L155, L159, L163; no `(an engine ... did not report done ...)` line, no `already running`, no `no free cog`) |
| End marker | `=== END ===` L200 (96 ms after the closing line); last report line before the closing line is a `VERDICT` line |
| Run time | 19.5 s (L19 to L200), inside the header's 20-75 s; hang limit 180 s |
| Checkpoints | this program has none; the closing count is the only tail check (S:106-109), and it holds |

LOG TAIL LOST does not apply.

## 1. The time lock (a control of every arm)

Printed once per arm (L68, L124, L169, L179, L193): lateness `s - T_i - off` 6..6 for both cogs, `dmeas less dcmd 0..0`, trials outside 0..16:
0. Every control line reads `held` (L70, L125, L172, L182, L196). Both cogs met the target at a constant lateness in every trial of every
run (one value, as EF-247's WAITCT1 reading; here for WAITX too). Reproduced.

## 2. Arm A, VO-J-063 (a crossing write read by another cog, offsets -24..+24, 8 CT phases, 7 pairs, 2 runs)

**Reference spacing** (L69): `9..9`, one constant of one turn or more. `a_gap` sets G = 9 only when the least and greatest differences are
equal and >= 9 (S:1305-1307). Reproduced: 9 = 9 >= 9. Independent consistency check from the raw MIXED counts: a reference whose
second part lands 9 clocks after the first is seen split by a reader that takes L0 and L1 on adjacent clocks only for starts that put its
L0 read in the 8-clock window between them, so 8 starts per phase: 8 phases x 8 = 64. The printed reference count is 64 in every pair
(L47, L49, L51, L57, L66). The figure G = 9 therefore fits the reads, not only the writer's e - s.

**Controls and legs, from the raw MIXED counts** (run 1; "runs agree: yes" on every row, so run 2 has the same counts):

| Form | + leg MIXED per pair (needs > 0 in all seven) | - leg MIXED (needs 0; OLD at -24, NEW at +24) | Reference MIXED per pair (needs > 0 in all seven) |
|---|---|---|---|
| XL crossing RDLONG | 172 180 188 196 204 212 220 (L44) | 0 x7, straddle yes (L46) | 64 x7 for each of the three cases (L47, L49, L51) |
| XW crossing RDWORD | 171 177 182 186 189 191 192 (L54) | 0 x7, straddle yes (L56) | 64 x7 (L57) |
| RB SETQ #1 RDLONG of L0, L1 | 188 196 204 212 220 228 236 (L63) | 0 x7, straddle yes (L65) | 64 x7 (L66) |

All three forms' legs held (L72-L73, L78-L79, L82-L83); I reproduce each from the table. The `+ leg` rows print `OLD at -24 and NEW at 24: no`;
that flag is not part of the + leg (S:1170 reads only `aEvery`), and byte-by-byte writes span longer than the sweep, so `no` is expected.

**Cases** (L41-L43, L53, L59-L62): for every case MIXED = 0 in every pair, runs agree, straddle yes (OLD at -24 and NEW at +24 in every pair, phase and
run); `aGap` = 9 and the form's reference read MIXED in every pair: class **NOT-SEEN-GAP-9+** by `a_form` (S:1197-1204). I applied the rule to all
eight form-and-case rows and to the four all-forms lines (L88-L91); all printed verdicts match (script: "all reproduced: True").

What the verdict says: no MIXED read at any of the 392 starts x 7 pairs x 2 runs; a split with its parts 9 or more clocks apart would have
read MIXED (the reference proves this form can). What it does not say: a split whose parts land on adjacent clocks is unobservable to every form
here (the program says so, S:60-62, L29, L74); "atomic" is not concluded.

**Alternative paths the controls do not exclude.**
- G is derived from the writer's `e - s` for two WRLONGs less one (S:160-165), which equals L1's landing after L0's only if the time from landing to
  the end of a WRLONG is the same for both writes (the program's stated premise). The 64 = 8 x 8 fit above supports it for the reference; it does not
  show the premise for a single crossing instruction.
- XL and XW: a MIXED read could not be told apart between "the write" and "the crossing read" (S:186); irrelevant here (zero MIXED).
- One pair's relative slice phase per run; the seven pairs give each relative cog number once (the residue inference, S:134-138, is the program's).

Verdicts: A, per case XL X+1, X+2, X+3; XW X+3; RB X+1, X+2, X+3, WRWORD X+3; all forms X+1, X+2, X+3, WRWORD X+3: **NOT-SEEN-GAP-9+**. Reproduced.

## 3. Arm A2, VO-J-063 under a FIFO load (RDFAST no-wait 2 clocks before the crossing access; offsets -56..+56, 904 trials per pair per run)

Lock held (L124-L125).

### 3a. Variant WF (the writer's own FIFO loaded; reader unloaded RB)

- + leg (L102): MIXED 396 404 412 420 428 436 444, every pair > 0. Held (L127).
- - leg (L104, L105): aligned WRLONG and WRWORD after the same RDFAST: MIXED 0 in all seven pairs, runs agree, OLD at -56 and NEW at +56 in every pair, phase and
  run: yes. Held (L128). Both rows needed (S:1482).
- Cases (L94, L96, L98, L100): MIXED 144 in every pair, runs agree, straddle yes. `a_sum > 0 and aRep` = SEEN-SPLIT by rule (S:1512).
- Attribution to the load (S:1513-1515): the same write and read unloaded is arm A's RB row for the case (aTab rows 12..15, S:406, S:2052-2055): L59-L62 MIXED
  0 in every pair, runs agree, straddled; the lines print "unloaded ... MIXED reads 0" (L131, L135, L139, L143). So the verdict reads SEEN-SPLIT attributed to the load.
- First MIXED read printed per case (L95, L97, L99, L101): `$C396_E100 $0000_0000` (X+1), `$96E1_0000 $0000_0000` (X+2), `$E100_0000 $0000_0000` (X+3 long), `$E100_0000
  $0000_0000` (X+3 word). Each is the new value's low part in L0 with L1 still zero: a real half-written long, not stale or junk data. Only the first MIXED read of each case is printed.

**Reproduced:** WF WRLONG at X+1, X+2, X+3 and WRWORD at X+3: **SEEN-SPLIT, attributed to the load**; not an absence, so no D2 needed.

**Not derivable from the raw lines, recorded as sub-readings:**
- MIXED 144 = 8 phases x 18 starts, identical in all seven pairs. By the model that fits the reference (a window of g - 1 starts per phase for a gap g), 18 starts per phase
  is a gap of about 19 clocks between the write's two parts, which is more than the writer's own `e - s` stretch (7 clocks, L130, L134, L138, L142). That is consistent with
  the instruction ending before its second part lands; the equal count in all seven pairs is also what a window of one full turn or more gives (a shorter window would
  give pair-dependent counts, 0 or 8 per phase). I derived the 19; the program prints and predicts no such number.
- The stretch lines print lo..hi 7..7 for six s mod 8 values and 0..0 for two, "stretched by 9 or more per pair: 0 x7, greatest lo 7": had no MIXED read occurred, the pre-registered class would have been
  INCONCLUSIVE (stretched below one turn, S:1526-1527), never NOT-SEEN-STRETCHED; SEEN-SPLIT does not depend on the stretch.

### 3b. Variant RF (the reader's own FIFO loaded; writer SETQ #1 WRLONG, unloaded)

- + leg (L114): MIXED 436 444 452 460 468 476 484, every pair > 0. Held (L146).
- **- leg (L116, L118): MIXED 1 0 0 0 0 0 1 on both aligned rows, "OLD at -56 and NEW at 56 ...: no". The program needs 0 in every pair and straddle yes: FAILED (L147). Reproduced.**
- The program's rule then gives NO VERDICT for the four RF cases (S:1510-1511): L151, L155, L159, L163. Reproduced.
- Per the §1.5.3 rule the withheld verdict is not rescued from the raw lines. The raw lines are nonetheless a finding of the rig, recorded here:
  - the first MIXED read of both - leg rows is `$0000_E424` at pair (1,2), CT phase 0, dcmd -56 (L117, L119), the reader's first trial, 56 clocks before the write;
    `$0000_E424` is the printed FIFO address F (L24). It is not zero, so the OLD reading was not reached there. One MIXED read is counted in pair 1 and one in pair 7; where pair (2,1)'s is, is not printed;
  - the four crossing rows read MIXED 431 to 484 of 904 trials in every pair (L106-L112), rising by 8 per pair, and the first MIXED read of each is the same F value seen through the crossing: `$2400_00E4`
    (bytes `E4 00 00 24`, i.e. memory `$0000_E424` at X and at X+4), `$E424_0000`, `$00E4_2400`, `$0000_2400` (L107, L109, L111, L113). The same reads with no RDFAST (the "unloaded counterpart" rows, L120-L123)
    are clean: MIXED 0 in all seven pairs, straddle yes. The `+ leg` of this variant (L114-L115) shows the same F-valued first read.
  - I cannot explain from the log or the source why a read issued right after RDFAST returns the FIFO's start address in its pre-write window. Candidates (not tested): the read lands in the FIFO
    path; the engine's `r_faddr` register (S:2335) is returned instead of the data; an effect of the instruction pair on silicon. It is not an A2 finding about a split; it is why the variant has no verdict.

**RF: NO VERDICT (VOID).** WF is unaffected by this: its - leg rows are clean (3a) and its engine path (a write, not a read, after RDFAST) is a different code path (S:2167-2181).

## 4. Arm W, g4-17 block-write-visibility (SETQ #63 WRLONG block, one RDLONG of long k = 3 + 8m by another cog)

Edges at phase 0 for m = 0..7, with D = edge(m) - edge(0) recomputed:

| Family | Edges (L) | D from edges | Needed |
|---|---|---|---|
| arm | 10 18 26 34 42 50 58 66 (L166) | 0 8 16 24 32 40 48 56 | 8m (STAGGERED) or 0 (TOGETHER) |
| + leg, WAITX 8m after the stamp | 2 10 18 26 34 42 50 58 (L167) | 0 8 16 24 32 40 48 56 | 8m (held, L170) |
| - leg, no added wait | 2 2 2 2 2 2 2 2 (L168) | 0 x8 | 0 (held, L171) |

"D the same at every phase: yes" and "edges missing 0" for all three; lock held. By `arm_e` (S:1825-1829) the arm family is `e_check(FAM_ARM, 1)`: **STAGGERED**. Reproduced.
The + leg shows an 8-clock landing difference is resolved; TOGETHER (an absence) would have read D = 0, which the - leg shows is readable. The first-NEW edge is 8 clocks
later in the arm than in the + leg at m = 0 (10 against 2): a start cost of the block write, constant, outside D.

Not excluded (program): other block lengths, SETQ2 blocks, other slices, other pairs.

## 5. Arm R, g4-19 block-read-mid-write (SETQ #63 RDLONG block while another cog writes one long)

| Family | Edges (L) | D | Needed |
|---|---|---|---|
| arm | -1 -9 -17 -25 -33 -41 -49 -57 (L176) | 0 -8 -16 -24 -32 -40 -48 -56 | -8m or 0 |
| + leg, WAITX 8m | 2 -6 -14 -22 -30 -38 -46 -54 (L177) | 0 -8 ... -56 | -8m (held, L180) |
| - leg | 2 x8 (L178) | 0 x8 | 0 (held, L181) |

Same checks: same at every phase yes, missing 0, lock held. **STAGGERED** (long k + 8 sampled 8 clocks after long k). Reproduced.

## 6. Arm T, g4-18 two-cogs-one-long (B - A = -8..+8, 8 phases, 136 trials x 2 runs per pair)

Per pair, recomputed from L186-L192: A + B stayed = 272 = 136 x 2 in every pair; discriminating 42 32 26 24 26 32 42 with later e stayed in every one and later s stayed 0; equal s 16 per pair
with the earlier e stayed 0; equal e 0; later-in-both did not stay 0; neither value whole 0. Totals: discriminating 224, later e 224, later s 0, equal s 112 (earlier e 0), later-in-both 0, none
whole 0, 1904 trials (L197): matches my sums. + leg held (L194), - leg held (L195), lock held (L193, L196), runs agree: yes.

By the rule (S:2029): `SLOT-ORDER` needs later-e = all discriminating, `TC_LOST` = 0, `TC_EQEARLY` = 0, `TC_TIE` = 0: all true. START-ORDER is excluded by its own count (later s stayed 0 of 224).
**SLOT-ORDER.** Reproduced. The whole-value count (neither whole 0) rules out torn longs in these 1904 trials.

The race arm was exercised on both sides: A stayed 952 and B stayed 952 across the pairs, so the rig does produce both outcomes (the "must fire" rule of the two-cog race lesson).
Premise, stated by the program and not excluded by any leg: e's order is the order the writes reached the hub.

## 7. BV-05's negative control (the two-cog race rule, `lessons-learned/two-cog-race-rigs-must-be-structural.md`)

The lesson asks that the arm that must show the effect fires, else the experiment did not run. Here, per arm:

| Arm | Control that must fire | Fired? | Control that must not fire | Held? |
|---|---|---|---|---|
| A | byte-by-byte write (+ leg) MIXED > 0 in all 7 pairs; reference two-WRLONG MIXED 64 in all 7 pairs | yes (171..236; 64) | aligned write never MIXED, OLD -> NEW | yes, all three forms |
| A2 WF | byte write after the same RDFAST MIXED > 0 | yes (396..444) | aligned long and word after the same RDFAST never MIXED | yes (0 x7 both rows) |
| A2 RF | byte write read by the crossing read after the same RDFAST MIXED > 0 | yes (436..484) | aligned long and word after the same RDFAST never MIXED | **no** (1 0 0 0 0 0 1; straddle no) |
| W | + leg D = 8m | yes | - leg D = 0 | yes |
| R | + leg D = -8m | yes | - leg D = 0 | yes |
| T | + leg later write stays; race produces both A and B staying (952 each) | yes | - leg A stays at Y when B writes Y+32 | yes |

So the "negative control did not fire" condition (a rig that read nothing) does not occur anywhere. The control that failed is the absence control of A2 RF, and the program
already turns that into NO VERDICT. No arm that reads an absence (arm A's NOT-SEEN-GAP-9+) lacks a firing control for its own form: each form's reference read MIXED in all seven pairs.

## 8. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| Time lock, every arm | held (lateness 6..6, dmeas-dcmd 0..0, 0 outside) | yes | no |
| A XL RDLONG, WRLONG at X+1 | NOT-SEEN-GAP-9+ | yes | no |
| A XL RDLONG, WRLONG at X+2 | NOT-SEEN-GAP-9+ | yes | no |
| A XL RDLONG, WRLONG at X+3 | NOT-SEEN-GAP-9+ | yes | no |
| A XW RDWORD, WRWORD at X+3 | NOT-SEEN-GAP-9+ | yes | no |
| A RB SETQ #1 RDLONG, WRLONG X+1 / X+2 / X+3, WRWORD X+3 | NOT-SEEN-GAP-9+ (four rows) | yes | no |
| A all forms, WRLONG X+1 / X+2 / X+3, WRWORD X+3 | NOT-SEEN-GAP-9+ (four rows) | yes | no |
| A2 WF, WRLONG X+1 / X+2 / X+3, WRWORD X+3 | SEEN-SPLIT, attributed to the load (four rows) | yes | no |
| A2 RF, RDLONG X+1 / X+2 / X+3, RDWORD X+3 | NO VERDICT (- leg FAILED) (four rows) | yes | **yes** |
| W g4-17 | STAGGERED | yes | no |
| R g4-19 | STAGGERED | yes | no |
| T g4-18 | SLOT-ORDER | yes | no |

**VOID list:** A2 RF, all four case rows. Cause the raw lines point to: the aligned-access absence control read MIXED once in pairs 1 and 7 (first read `$0000_E424` = the FIFO address F at
dcmd -56, the reader's first trial) and its OLD -> NEW straddle failed; the four crossing rows read MIXED in 431..484 of 904 trials per pair with the same F-valued bytes in their first read. A rig
or silicon effect of a read issued right after RDFAST, not a split reading; unexplained.

**Points where I could not reproduce or predict a printed or derived value:**
- The count 144 (WF, every pair) and, in RF, the counts 431..484 and the +8 per pair step: printed, never predicted by the program; section 3.
- Where pair (2,1)'s one MIXED read of the RF - leg lies: not printed.
- Why an RDLONG after RDFAST returns `$0000_E424`: section 3b.
- Everything else (every spacing, count, edge, D, verdict, the arm T sums and rule) recomputes from the raw lines; the 4 `did not report` hits in the integrity check are the RF verdict boilerplate.

## 9. NOT CHECKED

- That the built binary is the HEAD source: no hash in the log (`bench/build/test-bv-05-multi-cog-hub.bin`, 29,539 bytes, built 16:02, before the run).
- Run 2 of each A and A2 row and the CT phases other than 0 for W and R edges: only run-1 counts and phase-0 edges are printed; "runs agree" and "D the same at every phase" are the program's own flags.
- Every MIXED read other than the first of each case: not printed. The WF SEEN-SPLIT class rests on the count being non-zero and the first read being a clean half-write.
- The premise that e's order is the hub order (arm T), and that landing-to-end time is equal for the reference and the aligned write (arm A's G).
- Other pairs, other slices than 3, block lengths other than 64, a crossing write landing L1 before L0, FIFO starts in slices other than 1 (all named by the program as not excluded).
- Whether RDFAST's effect on a following read has a documented cause (SD:3005 is cited by the program for a FIFO priority, not for returning an address).
