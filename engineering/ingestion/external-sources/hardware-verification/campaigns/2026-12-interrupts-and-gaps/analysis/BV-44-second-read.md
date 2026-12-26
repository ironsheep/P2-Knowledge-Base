# BV-44 second read (AUTHORITATIVE-SOURCES §1.5.3)

Rows VO-J-222 and VO-J-223. Log `campaigns/2026-12-from-chip-bench/bench/logs/headless_261226-112801.log` (L = log file
line), program `tests/test-bv-44-rep-and-branches.spin2` (S = program line). One board, 200 MHz, 2026-12-26. Second reader.

**Independence.** No other file in `analysis/` was opened. There is no comparison with a first read here.
**Method.** `/tmp/claude-1000/s/073422578145/scratchpad/second_read_bv44.py`: line count; the models simulated afresh from
the header's words; every order classed; every printed dt recomputed. The program was read whole.

## 0. Log integrity
Title L21, closing line L371 "350 lines above", counted 350 with no gap; `=== END ===` L372. The `.bin` in the bench's
`build/` and the one in `tests/` have the same md5, `b7c394571a5ad5119c387e43ea7dbf93`, the build the review names. The log
itself holds no hash. No `-- FAILED` and no `RIG CHECK FAILED`. The 40 printed predictions (L26-L35) equal my simulation.

## 1. Legs and controls, arms R and B
Held in all 3 runs, cog and hub (L46-L53, L73-L80, L100-L107, L127-L134, L154-L161, L181-L188): both plain-`REP` - legs, the
`SKIP $148` + leg, both `JMP` + legs, the `NOP` - leg, the way out. Layout and trial controls held (L41-L44, L207-L210).
The way out prints its letters: A and B only, "stopped by cog 0", 6 of 6. The other legs print no order when they hold.

## 2. Arm R, VO-J-222 (1)
Each of the 20 cases gave one order in all three runs. Run 1:

| Pattern | Cog, `REP #2,#4` | Cog, `REP #3,#4` | Hub, both |
|---|---|---|---|
| `$148` | L54 `AB AB AC AB` C..L: no registered model | L55 `ABD ACE ABC ABC` D..L: EXECUTED | L81, L82 ADDRESSES |
| `$2AA` | L56 `BD BD BC BC` D..L: **no model at all** | L57 `BDF BDE BCD BCD` E..L: **no model at all** | L83, L84 ADDRESSES |
| `$04C` | L58 `AD AC AB AB` C..L: EXECUTED | L59 `ADE ABC ABC ABC` D..L: no registered model | L85, L86 ADDRESSES |
| `$018` | L60 `AB AB AB AB` C..L: ENDS-AT-REP | L61 `ABE ABC ABC ABC` D..L: EXECUTED | L87, L88 ADDRESSES |
| `$0F0` | L62 `AB AF AB AB` C..L: EXECUTED | L63 `ABC ABC ABC ABC` D..L: ENDS-AT-REP | L89, L90 ADDRESSES |

Runs 2 and 3: cog L108-L117, L162-L171; hub L135-L144, L189-L198. The spaces are mine and mark the passes.
Cog trials fitted, of 30: EXECUTED 12, ADDRESSES 0, ENDS-AT-REP 6, the extra LOOP-TO-A 24.

**Matched outcome, cog: NONE-OF-THE-THREE** (printed L213, reproduced). The extra order LOOP-TO-A does not fit either.
**Matched outcome, hub: ADDRESSES**, 30 of 30 (printed L214, reproduced).
Reading, not gated: PTRB at a cancelled `WRLUT #letter,PTRB++` STAYS, cog and hub (L211, L212).

**After the result, not a registered outcome.** In every cog case a pass is N instructions that ran, and there are four
passes. One description fits all 30 cog trials: as LOOP-TO-A, but the loop goes back to the first slot that ran after the
`REP`, not always to A. I made it after seeing the orders. What sets it apart from LOOP-TO-A rests on one pattern only,
`$2AA`, the only one that skips A. It needs its own test, with other patterns that skip one, two and three slots after the
`REP`, before anyone states it as a rule. It does not replace the outcome above.

## 3. Arm B, VO-J-222 (2)
Identical in 3 of 3 runs and in cog and hub (cog L64-L71, L118-L125, L172-L179; hub L91-L98, L145-L152, L199-L206).

| Form | Order | Other raw values | Outcome |
|---|---|---|---|
| `CALL` | ADEF | word `$FDB0_0004` | ENDS |
| `RET` | ADEF | word `$FD64_002D` | ENDS |
| `CALL` and `RET` | AsBDEF | word `$FDB0_0018` | ENDS |
| `CALLA` | ADEF | PTRA +1 long | ENDS |
| `RETA` | ADEF | PTRA -1 long | ENDS |
| `CALLA` and `RETA` | AsBDEF | PTRA 0 | ENDS |
| `DJNZ` taken | ADEF | count 100 to 99: ran once | ENDS |
| `DJNZ` untaken | BDBDBDBDBDEF | count after 0 | CONTINUES |

B missing from the order proves each branch was taken. All 16 printed verdicts (L215-L230) reproduced. For the untaken `DJNZ`
the order does not tell how `REP` counts a pass.

## 4. Arm T, VO-J-223
**Legs**, all 18 form-runs (one line each, L238 to L364): 0 bad cases of 32, 0 cells without a reading, + leg 8 of 8 phases,
twin +1 in 256 of 256, - leg 0 in 256 of 256. From raw values I recomputed the + leg in run 1 for all six forms: 8 of 8.

**Raw.** Run 1 prints every dt of the settled set (L239-L242, L249-L252, L259-L262, L269-L272, L279-L282, L289-L292). For
each of the six forms, dt(offset) - dt(0) is 0 in 192 of 192 cells, and all 256 cells equal 19 + ((s - p) mod 8), s the
target's slice, p the start phase. The branch alone is 13 to 20 clocks. All 54 maps, three runs, are all 0.

**Matched outcome: NO-COST** for `JMP #`, `CALL #`, `RET`, `DJNZ` taken, `JMP D` and `JMP #` moved (printed L365-L370,
reproduced). "As the next slice" is 0. The EARLY set, printed only, also reads NO-COST, 192 of 192 in every run.

## 5. Scope
**Tested, arm R:** `SKIPF` with a register pattern directly before the `REP`, five patterns with bit 0 = 0, `REP #2,#4` and
`REP #3,#4`, twelve one-instruction slots, cog and hub.
**Not tested, arm R:** bit 0 = 1; other counts or lengths; `EXECF`; LUT execution; a call in the block under a pattern.
**Tested, arm B:** `REP #4,#5`, the branch as second of four instructions, landing forward on the block's last instruction,
or calling a routine after the block that returns into it (calls and `DJNZ` in their relative `#` form), cog and hub.
**Not tested, arm B:** a branch as first or last instruction, backward or out of the block for good; `_RET_`; `CALL D`,
`CALLB`, `RETB`, `CALLPA`, `CALLPB`, `CALLD`; LUT execution.
**Tested, arm T:** hub to hub, forward, 128 to 159 bytes past the source block, 8 slices x 4 offsets x 8 phases; the source
on slice 0 (`$5020`), at offset 0, or at the target's offset for `DJNZ` and `JMP #` moved; `MOV #` first at the target; at
least 40 clocks after the entry to hub code, or 0 to 7 in the EARLY set; one engine cog.
**Not tested, arm T:** a cog-to-hub branch; `JMP #\`, `CALL D`, `CALLA #`, `RETA`, `TJZ` and other conditional branches; a
source on another slice; backward branches; another first instruction; hub reads or a streamer at work beside the branch.
All arms: one board, 200 MHz, 3 runs in one load.

## 6. Ledger and documents
- `SKIPF` before `REP #2,#4` with `$148` in cog gives A 4, B 3, C 2 (L54): the same counts as the held, unexplained reading in
  `campaigns/2026-11-evidence-trust/RESULTS.md:218`.
- Hub `SKIPF`: agrees with EF-122, EF-166, SD:856, and the order with EF-164's rule for `SKIP`. The instruction table's
  ILLEGAL for hub `SKIPF`, quoted in EF-166, is again not what the chip did.
- SD:885 (`REP` is started with an instruction count): the cog orders agree, a pass being N instructions run.
- Arm B agrees with SD:775 ("Any branch ... will cancel REP activity") and EF-163, and fills its "not tested" `CALL`/`RET`.
- Arm T agrees with EF-198 and EF-129 (13 to 20) and EF-152. **It contradicts SD:351**, "If the instruction being branched to
  is not long-aligned, one additional clock cycle is required", for these forms. EF-198 had no positive control and two
  slices; this run has the control and all eight.
- No accepted entry is contradicted.

## 7. Anomalies
1. Cog arm R fits no registered model, nor the extra one (section 2). This is the finding, and it is unexplained.
2. Six of the ten cog cases fit a registered model (EXECUTED in four, ENDS-AT-REP in two), and no model fits all ten: no
   single case should be quoted as a rule.
3. The arm R and arm B legs print no order when they hold; only "held" is in the log.
4. Arm T, runs 2 and 3: raw dt is printed for slices 0 and 1 at offset 0 only. The rest rests on the maps, the lowest and
   highest cost, and the program's cell-by-cell comparison with run 1. The twin, rotation and EARLY sets are counts only.
5. Cosmetic: L1's time is 1 ms after L8's; boot messages of the program in flash precede the download (L13-L18).

## 8. NOT CHECKED
Recompile of the source against the `.bin`; whether the hardware stack moved (not measured); clock costs in arms R and B (not
measured).
