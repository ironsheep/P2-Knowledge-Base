# BV-05 re-run 2 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-181048.log` (L = log file line), program `tests/test-bv-05-multi-cog-hub.spin2` at HEAD
f47e9e69, the version run (S = program line). One board, Rev C, no pins, DEBUG on cog 0, seven cog pairs
(1,2) (1,3) (1,4) (1,5) (1,6) (1,7) (2,1), two runs each. Changed since the Group A run: printing only, arm A2
(`a_scan` logs MIXED reads, `a2_dump` prints them; no gate, leg, class or timing changed; rig-review/BV-05.md Rounds 7
and 8). Second reader: every verdict re-derived from the raw log lines with the program's classifiers (S:678-690
cls_of, 993-1110 a_run / a_scan, 1186-1273 a_form / a_summary, 1305-1353 a_gap, 1413-1650 arm A2, 1700-1934 arms W
and R, 1939-2132 arm T) and the engine images (S:2184-2460 region).

**Order kept.** Written without opening `CF/analysis/BV-05-rerun2.md` or any script of the other reader's. The only
analysis-folder read was a directory listing (names).

**Method.** By hand from the printed values, plus the throwaway parser
`/tmp/claude-1000/s/525132025012/scratchpad/r2d/rerun2_check.py` (`python3 -I <that path> <CF>/bench/logs`; read-only).
Numbers not marked "by hand" come from it.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Title (L21) to the line before the closing line (L287) | L21..L286 = 266 lines, contiguous, all `Cog0` (`contiguous True`, `foreign 0`) |
| Closing line L287 | `--- end of report: 266 lines above ---`, whole; **N = 266 = counted: matches** |
| End marker | `=== END ===` L288 directly after |
| Truncation | `[CUT]` 0; longest report line 312 characters against LINE_MAX 400 |
| Run time | 20 s of a 180 s limit; the prediction block (L26-38) lists A, A2, W, R, T and the A2 rules |
| Layout line | L23-25: X = $E500 (mod 32 0), crossing addresses +1..+3, G, Y, FIFO F = $E7A4 (mod 32 4), reads to $E7E3, pairs listed |

LOG TAIL LOST does not apply.

---

## 1. Arm A, VO-J-063 unloaded crossing access (L39-91)

**Time lock (L68, L70).** writer lateness 6..6, reader 6..6, dmeas less dcmd 0..0, 0 trials outside 0..16: held (S:1355-1362).
**Reference spacing (L69).** `9..9; one constant of a full turn (9) or more: yes` (aGap 9, A_TURN 9; S:1342-1343).

**Per row, MIXED reads per pair (run 1), straddle, runs agree (script `[BV-05 A]`):**

| Row | MIXED per pair (7 pairs) | OLD at -24, NEW at +24 everywhere | runs agree |
|---|---|---|---|
| XL crossing RDLONG, WRLONG X+1, X+2, X+3 | 0 0 0 0 0 0 0 each | yes | yes |
| XL + leg (bytes one by one) | 172 180 188 196 204 212 220 | n/a (not required) | yes |
| XL - leg (aligned X+0) | 0 x7 | yes | yes |
| XL reference (two WRLONGs, three whole values) | 64 x7 each | yes | yes |
| XW crossing RDWORD, WRWORD X+3 | 0 x7 | yes | yes |
| XW + leg | 171 177 182 186 189 191 192 | n/a | yes |
| XW - leg | 0 x7 | yes | yes |
| XW reference | 64 x7 | yes | yes |
| RB (SETQ #1 RDLONG of L0, L1), WRLONG X+1, X+2, X+3, WRWORD X+3 | 0 x7 each | yes | yes |
| RB + leg | 188 196 204 212 220 228 236 | n/a | yes |
| RB - leg | 0 x7 | yes | yes |
| RB reference | 64 x7 | yes | yes |

- + legs: MIXED > 0 in every pair (172..220, 171..192, 188..236) -> `read MIXED in every pair and run` held (all three forms).
  - legs: 0 MIXED, runs agree, straddle yes -> held (L73, L79, L83). The + leg's "straddle: no" is not required.
- Class per form and case (S:1224-1243): a_sum = 0 and aRep, aCross TRUE, aGap 9 > 0 and the form's reference MIXED in every pair (aEvery of the
  reference: 64 > 0 in all seven pairs, both runs) -> NOT-SEEN-GAP-9+. Printed for XL X+1, X+2, X+3 (L74-76), XW X+3 (L80), RB X+1, X+2, X+3, WRWORD X+3 (L84-87) and
  `all forms` for each case (L88-91): all NOT-SEEN-GAP-9+. **Reproduced** (12 verdict lines).
- Reference reading: the known two-part write (two plain WRLONGs) is read MIXED by every read form in every pair and run (64 per pair, the same in all seven pairs),
  and its landing spacing is one constant of 9; so a split of 9 or more clocks is excluded for this sweep and one with adjacent-clock parts is not (the header's own
  limit, stated in L74).

**Other routes.** (1) A split whose parts land on adjacent clocks is unobservable by every read form here: stated in the verdict text. (2) For XL and XW a
MIXED read could come from the write or the crossing read (not here: no MIXED). (3) Reference row's spacing is the writer's e - s difference and
assumes the same time from landing to end for one and two WRLONGs: a stated premise. (4) The - leg's "NEW at +24" and "OLD at -24" establish the sweep
straddles the write: yes for every row that carries a class.
Verdicts: XL X+1 / X+2 / X+3, XW X+3, RB X+1 / X+2 / X+3 / WRWORD X+3, and all four case summaries: **NOT-SEEN-GAP-9+**. VOID: no.

---

## 2. Arm A2, VO-J-063 under a FIFO load (L92-251)

Common control (L124-125): lateness 6..6 both, 0 outside 0..16, held. `the FIFO reads only the 16 longs from $E7A4 to $E7E3 (mod 32 4, slice 1)`.

### 2a. Variant WF (FIFO-loaded writer, RB read) (L94-149)

**Per row (script `[BV-05 A2]`):** the four cases (WRLONG X+1, X+2, X+3, WRWORD X+3): MIXED per pair 144 x7 each, straddle yes, runs agree yes. + leg
396..444 per pair (every pair > 0). - legs (aligned long and aligned word after the same RDFAST): 0 x7 each, straddle yes, runs agree yes.

- Legs: + leg held (L127); - leg held (L128): `a_sum(rIdx) == 0 and a_sum(cIdx) == 0 and aRep ... aCross` all true; lock held. So `bF` TRUE.
- Class (S:1609-1616): a_sum(cIdx) > 0 and aRep -> `SEEN-SPLIT`; attribution needs `bHave and nBase == 0`: the unloaded comparator for WF is arm A's RB
  rows for the same four writes (aBase rows 12..15): MIXED 0 per pair in both runs, runs agree, straddle yes (section 1 rows `RB ... WRLONG X+1..3, WRWORD X+3`).
  Hence the printed `unloaded (arm A, same write and read, offsets -24..+24): MIXED reads 0` (L131, 135, 139, 143) and the attribution sentence. **Reproduced for all
  four cases** (L132, 136, 140, 144).
- The first MIXED reads are real part-done states, by hand: WRLONG X+1 whole new = L0 $C396_E100, L1 $0000_00A5; observed `$C396_E100 $0000_0000` = the first part
  landed (L0 bytes 1..3), the second (L1 byte 0 = $A5) not; X+2: `$96E1_0000 $0000_0000` = L0 new, L1 old (whole `$96E1_0000 $0000_A5C3`); X+3 `$E100_0000
  $0000_0000` (whole `$E100_0000 $00A5_C396`); WRWORD X+3 `$E100_0000 $0000_0000` (whole `$E100_0000 $0000_0096`). Each is "one aligned long new or half-new, the other old": the
  crossing write seen in two parts. Phase 4 for the first in trial order in every case (L95-101); per CT phase `0 24 168 168 168 168 168 144`.
- Stretch (L130 etc.): the loaded writer's crossing less aligned e - s is 7..7 at s mod 8 = 0..5 and 0..0 at 6, 7; stretched by 9 or more in no pair
  (`0 0 0 0 0 0 0`), greatest lo 7. SEEN-SPLIT does not need a stretch (it reads any MIXED); the stretch matters only for NOT-SEEN-STRETCHED.

**Other routes.** (1) The unloaded comparator uses arm A's sweep (-24..+24, write at off 40) and the loaded rows use -56..+56 with the write at off 64: different sweeps, both
straddling; the claim "unloaded never, loaded does" is a comparison across the two, not of one sweep. (2) The MIXED reads sit on CT phases 1..7 (not 0) of the loaded
writer: they are phase-specific, as a part pushed behind the FIFO's burst would be. (3) The - legs with the same RDFAST read 0 MIXED, so the load alone does not mix an
aligned write. (4) Not attributed to the *writer's* part alone: the reader is the RB form on two aligned longs, unloaded.
Verdicts: WF X+1, X+2, X+3, WRWORD X+3: **SEEN-SPLIT** (attributed to the load). VOID: no.

### 2b. Variant RF (FIFO-loaded reader, SETQ #1 WRLONG writer) (L106-123, L187-251)

**Legs from raw (script `[BV-05 A2]`, `[BV-05 A2 RF decode]`):**
- + leg (L188): MIXED 436 444 452 460 468 476 484, > 0 in every pair: held.
- **- leg FAILED (L189).** The aligned long and aligned word access after the same RDFAST read MIXED once on pair (1,2) and once on pair (2,1), per row: `1 0 0 0 0 0 1`
  (both rows, L116, L118); `straddle: no` in both (L116, 118). Both failure conditions hold: a_sum(rIdx) = 2 > 0, and aCross FALSE (the phase-0 read at dcmd -56 is not
  OLD). The detail (L207-216): the MIXED reads are at trial 0 of a run (CT phase 0, dcmd -56) on pairs (1,2) and (2,1), runs 1 and 2: 4 reads, each `$0000_E7A4` = F, the FIFO's start
  address (L117, 119, 208-211, 213-216).
- Every case row therefore prints NO VERDICT (L193, 197, 201, 205), exactly as `a2_form` does when `bF == FALSE` (S:1607-1608).

**Reproduced:** **NO VERDICT** for RDLONG X+1, X+2, X+3 and RDWORD X+3.

**By-hand decode of the trial-0 and logged reads (not gated, not a finding).**
- The first printed MIXED read of each row (pair (1,2), phase 0, dcmd -56, L107-119) is what a read returns if **both longs read as F** ($0000_E7A4): X+0 `$0000_E7A4`; X+1
  `$A400_00E7`; X+2 `$E7A4_0000`; X+3 `$00E7_A400`; RDWORD X+3 `$0000_A400`. Decoded with L0 = L1 = $0000_E7A4 the five values come out exactly (script). X..X+7 is zeroed
  before every run (S:1000), and the writer's first write is at off 64 against this read at off 8, so the hub did not hold F: the read returned the RDFAST's address as data.
  The header (S:240-246) says the first run read `$0000_E424` there, also its F; I did not open that log.
- The case rows' logged MIXED reads beyond trial 1 (L218-251, trials 61..66, pair (1,2)) are **not a combination of the two longs' states.** The whole-new read of RDLONG X+1 is
  $1EA5_C396 (L0's bytes 1..3 then L1's low byte $1E); the logged reads are `$E1A5_C396`: L1's low byte is $E1 = **L0's** low byte, which L1 never holds
  (L1 is 0 or $5A3C_691E). Decoded against OLD/NEW states of (L0, L1) and against "L0 read twice", all 23 logged case reads from trial 61 on (5 + 6 + 6 + 6) match only "L0 read twice":
  `$E100_0000` and `$96E1_0000`, `$C396_E100`, `$0000_E100` = L0 old at the first part, L0 new at the second; `$E1A5_C396`, `$96E1_A5C3`, `$C396_E1A5`, `$0000_E1A5` = L0 new at
  both parts (L0 rotated by 8, 16, 24 bits, the width of the offset). So the loaded reader's crossing read does not read L1 for its second part in these reads. Trial 1 of the X+1 row
  `$0000_00E7` is neither (first part F, second part 0).
- Consequence: the RF rows' MIXED counts (431..480 per pair) cannot be read as "one part before and one after the write"; they are a read-path effect of the loaded reader. This is
  what the program's header (S:240-252) left open ("the cause is not known"); my decode does not establish the cause, it narrows the shape.
- Unloaded counterpart rows (L120-123): MIXED 0 per pair, straddle yes, in both runs: the same write and read with no RDFAST never read MIXED.
- Trial-0 counts (L206-251): - legs 4 (pairs (1,2), (2,1) x two runs); RDLONG X+1 and the + leg 14 (every pair and run); RDLONG X+2, X+3, RDWORD X+3 4. WF's are 0 in every row
  (L146-186): the writer-side FIFO does not show it.

**Other routes / unexplained.** The cause of the trial-0 `F` reads (only readers on cogs 1 and 2, only the first trial of a run) is not established by this log. Recorded as an
unexplained observation; I did not chase it. The rule applied is the program's: a failed - leg is NO VERDICT, not a reading.
Verdicts: RF RDLONG X+1, X+2, X+3, RDWORD X+3: **VOID (NO VERDICT: - leg failed)**.

---

## 3. Arm W, g4-17 block-write visibility (L252-261)

Raw: arm edges at phase 0, m = 0..7: `10 18 26 34 42 50 58 66`; D = `0 8 16 24 32 40 48 56`; + leg `2 10 18 26 34 42 50 58`, D the same; - leg `2 2 2 2 2 2 2 2`, D = 0; D the same at every phase: yes;
edges missing 0 (three rows).
- D recomputed = edge(m) - edge(0) = 8m for the arm and the + leg, 0 for the - leg (script). e_check(FAM_POS, +1) and e_check(FAM_NEG, 0) held; lock 6..6 held (L257-260).
- The arm: e_missing 0, eRep (the two runs' edges equal; the line is not INCONCLUSIVE), e_check(FAM_ARM, +1) true -> STAGGERED.
**Reproduced:** **STAGGERED** (long k + 8 visible 8 clocks after long k, one clock per long). **Other routes.** Same slice for the compared longs (k = 3 + 8m), so the 8 is
the slice rotation, and the + leg shows the same edges resolve a deliberate 8-clock delay. The arm's m = 0 edge (10) is 8 after the single write's (2), so the block's long
3 lands later than a single WRLONG of long 3; the comparison is D against m, which is exact. VOID: no.

## 4. Arm R, g4-19 block read mid-write (L262-271)

Raw: arm edges `-1 -9 -17 -25 -33 -41 -49 -57`, D `0 -8 -16 -24 -32 -40 -48 -56`; + leg `2 -6 -14 -22 -30 -38 -46 -54`, D the same; - leg `2 x8`, D 0; same at every phase; edges missing 0.
- D = -8m for the arm and + leg, 0 for the - leg (script): legs held; STAGGERED.
**Reproduced:** **STAGGERED** (long k + 8 sampled 8 clocks after long k). By hand the arm's m = 0 edge (-1) is 3 before the single read's (2): the block read reaches long 3 three clocks
after it starts, as one clock per long predicts. VOID: no.

## 5. Arm T, g4-18 two cogs write one long (L272-286)

Raw per pair (both runs): discriminating 42, 32, 26, 24, 26, 32, 42; equal s 16 each; later e stayed = discriminating; later s stayed 0; earlier e stayed (equal s) 0; equal e 0;
later-in-both did not stay 0; neither value whole 0.
- Script: sums over the seven pairs: A stayed 952 = B stayed 952; A + B = 272 per pair (136 trials x 2 runs); discriminating **224**, later e stayed **224**, later s stayed **0**; equal s **112**, earlier e
  stayed **0**; equal e 0; later-in-both lost 0; NEITHER 0 -> equal to the printed totals line (L285). Runs agree: yes.
- Legs (L282-284): writes 200 clocks apart (each order): the later write stayed in every trial on every pair; B writing Y + 32: A's value stayed at Y in every trial on every pair; lock 6..6: held.
- Chain (S:2121-2132): eRep TRUE, neither 0, discriminating > 0, `later e == disc and lost == 0 and eqearly == 0 and tie == 0` -> SLOT-ORDER.
**Reproduced.** **SLOT-ORDER** (the cog whose WRLONG ended later stays; START-ORDER excluded, later s stayed 0 of 224).
**Other routes.** (1) The premise that e's order is the hub order (the verdict line names it a premise). (2) The per-pair split (cog 1 stays 184 of 272 against cog 2 in pair (1,2), 168 against cog 3, ..., 104 against cog 7; the
mirror in (2,1): cog 1 again 184) follows the slot geometry; no printed count separates "the later e stays" from a fixed advantage of one cog id inside the discriminating trials (as in BV-03 arm A, the
program counts no cog-id class here), though no cog wins every trial (in every pair both values stay in some trials). (3) Equal-s trials (112): the later e stayed in all, so an equal start does not pick the cog. VOID: no.

---

## 6. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| A XL crossing RDLONG X+1 | NOT-SEEN-GAP-9+ | yes | no |
| A XL crossing RDLONG X+2 | NOT-SEEN-GAP-9+ | yes | no |
| A XL crossing RDLONG X+3 | NOT-SEEN-GAP-9+ | yes | no |
| A XW crossing RDWORD X+3 | NOT-SEEN-GAP-9+ | yes | no |
| A RB X+1 / X+2 / X+3 / WRWORD X+3 | NOT-SEEN-GAP-9+ each (4 lines) | yes | no |
| A all forms, WRLONG X+1 / X+2 / X+3, WRWORD X+3 | NOT-SEEN-GAP-9+ each (4 lines) | yes | no |
| A2 WF WRLONG X+1 | SEEN-SPLIT (attributed to the load) | yes | no |
| A2 WF WRLONG X+2 | SEEN-SPLIT (attributed to the load) | yes | no |
| A2 WF WRLONG X+3 | SEEN-SPLIT (attributed to the load) | yes | no |
| A2 WF WRWORD X+3 | SEEN-SPLIT (attributed to the load) | yes | no |
| A2 RF RDLONG X+1 | NO VERDICT (- leg failed) | yes | **yes** |
| A2 RF RDLONG X+2 | NO VERDICT (- leg failed) | yes | **yes** |
| A2 RF RDLONG X+3 | NO VERDICT (- leg failed) | yes | **yes** |
| A2 RF RDWORD X+3 | NO VERDICT (- leg failed) | yes | **yes** |
| W g4-17 | STAGGERED | yes | no |
| R g4-19 | STAGGERED | yes | no |
| T g4-18 | SLOT-ORDER | yes | no |

**VOID list:** A2 RF (all four cases). Cause the raw values point to: the RF - leg (aligned access after the same RDFAST) read MIXED at trial 0 of a run on pairs (1,2) and (2,1), the
value being the FIFO start address F in both longs (so the read returned F as data); and the case rows' logged MIXED reads decode as one long (L0) read twice, not as (L0, L1) states.
The cause is not established; the program names it open.

**Points where I could not reproduce a printed value:** none. Counts, classes, edges, totals and the five trial-0 first-MIXED values recompute from the raw lines.
**Not derivable from the log:** why the loaded reader returns F at trial 0 and L0 twice later (see 2b).

## 7. NOT CHECKED

- A recompile and the binary's hash; that the log came from the intended build and load.
- Per-phase edges beyond phase 0 for arms W and R (only phase 0 prints; `D the same at every phase: yes` is the program's), and the other 6 pairs' individual MIXED positions.
- WF's MIXED reads' second long: `a2_dump` prints the first long only, so the WF trial list (L147-186) shows L0 values; the L1-old half is shown only by each case's first-MIXED line.
- Whether the stretch (7) relates to the WF split; a SEEN-SPLIT does not depend on it.
- Pairs other than the seven, forms other than the three, offsets outside the sweeps.
