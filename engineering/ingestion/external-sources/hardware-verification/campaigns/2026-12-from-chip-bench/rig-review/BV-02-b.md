# Rig review: BV-02-b (test-bv-02b-lut-end.spin2)

Split from BV-02 on 2026-12-02 so that a runaway past LUT `$3FF` can cost only this arm (plan §2, BV-02-b row).

## Round 1 (2026-12-02): NOT READY

I read the program in full (551 lines) and BV-01.md, then read the BV-02 and BV-03 reviews for depth. I read silicon-doc-text.txt :335-362 and :2290-2359. I also read the instructions CSV rows 118/119 (ALTS), 175 (TJNZ), 220 (WRLUT) and 310 (SETINT1). I read the hint item `running_off_the_end_of_the_lut` (p2kb-findings-2026-11-complete.yaml:1158-1165) and row 9 of part4-group4.md (:19).

I compiled a copy with `pnut-ts -d -l` in the scratchpad (`rr-bv02b/t.spin2`). It compiled clean: `.bin` 11,931 bytes, `DEBUG records: 1 of 255`, `DEBUG data: 3 of 10748 bytes`. Nothing was run on silicon.

### Checks

**1. Pins: PASS.** No pin instruction appears anywhere. The header states "Pins: NONE" (:90).

**2. Outcomes pre-registered, not hint-derived: PASS.**
- `print_predictions()` (:376-382) prints the six classes before the runs. Header :60-62 matches.
- The hint says running off the LUT "neither wraps cleanly to $000 nor runs hub $400". The classes WRAP-TO-000 and PAST-3FF are the two possibilities it denies, listed as equals beside IN-LUT, IN-COG, TO-LUT-200 and NO-REPORT.
- No constant is a hint number. $400 in `h_cls` is the silicon-doc boundary (:341). The hint's claim is not made an expectation.

**3. Both legs: FAIL (see M1, M5).**
- **+ legs, mode 0** (:441): requires `LH_KIND == KH_LAND000` and `reach == 2`. The `$3FF` JMP makes this known by construction.
- **+ legs, modes 1 and 2** (:443, :445): the same pattern. The ISR leg at `$3FF` can fail.
- **- leg, mode 3** (:447): `KH_NORMAL` is required. A stray ISR or wrap would show as another kind and fail it.
- **Failure handling:** any leg failure gives `no_verdict` (:455-457). The ARM TABLE lines 441/443/445/447 match the code.
- **Gaps:** the legs are not the effect measured, but no leg exists for the PAST-3FF capture (M5). The arm's classes do not require proof that `$3FF` was reached (M1).

**4. End path and sentinel: PASS for the program, with M2 and M3 for the runaway.**
- `main` goes straight to `finish()` (:143). The end-of-report line is built from `lineCount`, and `waitms(100)` then `=== END ===` follow before the empty `repeat` (:155-160).
- Line count: `ln_out()` is the only `debug()` caller (:332). The count is about 34 report lines, and the end line is not counted in N. This matches the header's "about 34".
- `DEBUG_COGS = %0001`, and the engine has no `debug()`. Every engine path ends with a self-`cogstop` after the done write, or cog 0 stops it on timeout (:206-208).

*Runaway landing trace.*
- `$3FF → $400` does not start hub execution (silicon doc :351). It does not say what runs.
- Landing at cog `$000` reaches `tjnz vh_armed` and goes to `vh_land0`, giving WRAP-TO-000.
- Landing at LUT `$200` runs `jmp #\vh_l200`, giving TO-LUT-200.
- Landing at LUT `$201+`, or at cog `$001+`, runs stale or engine code. In-cog code runs the init again and jumps back to `$3FC`. Each pass re-runs `getct/addct1`, so CT1 keeps moving out and the 600-clock ISR can never fire. The result is NO-REPORT, which is bounded, because cog 0 stops the cog after 100 ms.
- Hub `$400` is the Spin2 interpreter/debugger image, since the object is only 2,712 of the 11,931 bytes. It would run as garbage PASM2 in the engine cog with its registers.
- The ISR (INT1 at 600 clocks) normally catches the cog within about 3 µs and records PAST-3FF. It cannot if the garbage blocks interrupts. Then cog 0's `cogstop` ends it after 100 ms.
- A runaway cog can in principle write hub, including cog 0's variables, `lineBuf`, the debugger image and the program image, and can COGINIT or COGSTOP other cogs. No code prevents that. The ISR also writes through `PTRA`, which the garbage may have changed (M3).
- The header's "took cog 0 or the hub with it" and the 10 s hang limit cover the hang case. The worst case in a healthy run is 3 × 0.1 s, far under 10 s.

**5. Arm-specific classification: PARTLY (M1, M4).**
- `kCls`/`kRet` are set only when `runIdx == 0` (:450-452). Runs 2 and 3 are compared (:453), and any class or address disagreement sets `kCls := 9`, which prints INCONCLUSIVE. Only runIdx 0 sets them, so this part is correct.
- `LAND000` is set only by `vh_land0`, and `vh_land0` is reached only by the `tjnz` at `$000`, `$000` being the only entry. The code after `vh_isr` ends in `jmp #\$3FC`, so execution does not fall into `vh_land0` sequentially.
- A landing at the data longs `vh_i3fc`..`vh_tab` ($039-$03D in cog) would execute the table, `jmp #\$000`, and then read WRAP-TO-000 by accident. A landing in the unspecified hub bytes after the image (EF-217) is the same kind of accident. Neither is excluded, so reach proof (M1) is the guard.

**6. No shared state: PASS.**
- Hub shared with nothing but its own `blk`, and no locks.
- Engine cogs are stopped before `finish()`, except when a hub runaway starts other cogs (M3).
- The engine cog's LUT keeps content from earlier programs, apart from the five longs it writes. Only the IN-LUT address could be affected (M6).

**7. DEBUG data: PASS.** 3 bytes in 1 record (5.8 KB limit). The one `debug()` is at :332.

**8. PASM versus the documents: PASS with the findings below.**
- `alts vh_mode, #vh_tab` followed by `mov vh_t, 0-0` matches CSV row 118: S becomes (D+S)&$1FF. The immediate has S[17:9] = 0, so D is unchanged.
- `wrlut D, vh_aXXX` uses the LUT index in S[8:0], so `$1FC` is LUT `$3FC`. `wrlut vh_i200, #0` is LUT `$200`.
- `setint1 #1` selects INT1 on CT-passed-CT1.
- `mov ijmp1, #vh_isr` and `iret1` are `$1F4` and `$1F5` (silicon doc :2300-2301). IRET1 holds C/Z and the return PC, so `& M20` is right. The PC is held at the interrupted instruction (:2359).
- `cmp ... wz` followed by `if_nz setint1` has the right sense.
- `setq #LH_N-1` (LH_N = 3) with `wrlong vh_kind, vh_t` writes exactly `vh_kind, vh_iret, vh_reach`, which are consecutive.
- Done is written last. `vh_mode`, `vh_t` and `vh_ct` (`res`) are written before they are read. `vh_armed` is an initialised long.
- The CSV has two lines matching "3FF" or "roll", and I did not open them (see "Not checked").

**9. Spin2: PASS.**
- `wait_done` is bounded (10,000 polls × 10 µs).
- The `lookupz` order in :433 matches MH_ 0..4. The class list in :462-465 matches classes 0..6.
- `bOk &= leg(...)` is correct with -1/0 booleans. The precedence in :445 and :453 is correct (parenthesised).
- The verdict prints only when all three runs agree, and any leg failure gives NO VERDICT.

**10. Plausible behaviours outside the named outcomes: FAIL (M1).**
- In-cog landing at `$001+` loops with the ISR never firing (see 4) and reads NO-REPORT. Code does not tell it apart from a hub crash, or from an engine that never reached `$3FF`.
- No code proves the PC reached the last long (D2). Details under M1.

**11. Header contract: PASS with minors (M7, M8).**
- MIT licence text matches BV-01's (the line I compared is the same).
- WHY, REGISTERS, POSSIBLE OUTCOMES (with INCONCLUSIVE, NO VERDICT and LOG TAIL LOST), LEGS and the ARM TABLE are present.
- Header lines are within 118 columns (lines 1-91). The only over-length lines are code, 140 and later. `grep -P '[^\x00-\x7F]'` is clean.
- silicon-doc-text.txt:351 is correct and says what the header says (rolling from `$3FF` to `$400` does not initiate hub execution; silent on what runs). Row 9 of part4-group4.md exists and reads as cited, including "NONE" for EF coverage.

### Findings

- **M1 (MAJOR, D2).** No class checks that execution reached `$3FF`.
  - `h_cls` (:387-411) accepts WRAP-TO-000, TO-LUT-200 and the ISR classes without testing `rv(LH_REACH) == 3`. NO-REPORT is judged purely from the missing done flag, with no evidence that the PC ever reached `$3FF`.
  - So an early ISR at `$3FD`, a failed LUT write or an engine that never got to `$3FC` can read as a verdict resting on an absence.
  - **Fix.** Make the progress marker a hub write that exists even if the cog dies:
    - Replace the mode 4 long at `$3FF` (:519) with a hub store, e.g. `wrlong #3, ptra[BK_R0 + LH_REACH]`.
    - In `h_cls`, require `rv(LH_REACH) == 3` for classes 0-4, else class 6 (OTHER).
    - Class 5 (NO-REPORT) only when `bRan == FALSE and rv(LH_REACH) == 3`. If reach is 0-2 with no report, return `NO VERDICT`, because the rig failed.
    - Update the header and `print_predictions` to name that split.
  - Note: a hub store at `$3FF` runs from LUT as a hub op and costs hub-window clocks. It stays inside the 600-clock budget. A single hub op in the last LUT long is the cleanest way to prove the PC got there.

- **M2 (MINOR).** NO-REPORT conflates three behaviours: a hub crash, an in-cog loop that keeps pushing CT1 out, and an ISR blocked by garbage. The pre-registered meaning is "the cog never reported". Add one sentence to the header saying NO-REPORT stands for any of these. It does not distinguish the in-cog loop from a hub crash, so it does not claim a hub landing.

- **M3 (MINOR, accepted risk).** The ISR writes the results through `PTRA` (:504). Hub garbage may change it, so the report could land in the wrong hub place, and the runaway can also write other hub locations. Reduce the exposure and say so in the header.
  - Shorten `vh_dly` from 600 to about 120 clocks. The path from `addct1` to the last LUT long is about 25 clocks, so the margin stays wide. Reach proof (M1) turns an early catch into OTHER, not a wrong verdict.
  - Keep a second copy of the block address in a cog register that the ISR uses instead of `PTRA`.
  - State in the header that hub-exec garbage can write the hub and that only the 10 s hang limit bounds it.

- **M4 (MINOR).** A landing at the engine's own data longs (`vh_i3fc..vh_tab`) executes the table and `jmp #\$000`, giving a false WRAP-TO-000. M1's reach test mostly masks this. Placing the data longs after the `res` registers would remove it. Say in the header that landings in the unspecified bytes after the image (EF-217) are not classified.

- **M5 (MINOR).** No positive leg shows that `iret1` reads as `>= $400` when the PC is in hub, so PAST-3FF has none. Add a mode-5 leg whose `$3FF` jumps through a register to an `orgh` loop in the engine image, so the ISR catches a hub PC and the leg requires `retVal >= $400`. Likewise a cog-RAM landing has no leg for IN-COG (a `jmp` to a short self-loop in cog would do).

- **M6 (MINOR).** The engine cog's LUT `$201..$3FB` keeps earlier content, and IN-LUT readings depend on it. Fill `$201..$3FB` with a known landing long, e.g. `jmp #\vh_lutfill` with its own kind, using SETQ2 + WRLONG at the start, so IN-LUT readings are identical on every cog. Without it, differing cogs give INCONCLUSIVE for a stable chip behaviour.

- **M7 (MINOR).** Header :84: "up to 0.3 s more per run in which cog 0 has to stop the engine". `ENG_WAIT_MS = 100` makes it 0.1 s per such run, 0.3 s over the three arm runs. Fix the wording.

- **M8 (MINOR).** REGISTERS names only silicon-doc :351. The program also relies on the interrupt/STALLI rules (silicon doc :2294-2359), CSV rows 118/220/310 and EF-217 (504 longs, `res` registers). Name them where they bear.

- **M9 (MINOR).** The leg strings print a literal backslash (`JMP #\$000`). Cosmetic. Drop the backslash from the text.

### Verdict

**Rig review verdict: NOT READY**

M1 must be fixed (D2: reach proof, and a NO-REPORT verdict that rests on reach written to hub). M3, M5 and M6 are strongly advised, and the rest are quick wording fixes. After M1 is fixed, the arm needs a round 2.

Not checked: nothing run on silicon. I did not disassemble the hub image at `$400` (the interpreter/debugger), so what a runaway cog does there is unknown. I did not open the two CSV lines matching "3FF" or "roll". I did not read EF-217 or EF-174 in full. I did not diff the MIT block against BV-01 beyond its LICENSE line. I did not verify that mode-2's IRET1 reads exactly `$3FF` on silicon.

Compile: `.bin` 11,931 bytes; DEBUG records 1 of 255; DEBUG data 3 of 10,748 bytes.

---

*Returned by a separate read-only agent on 2026-12-02 and saved verbatim by the arbiter. Arbiter hand-check of M1 the same day: confirmed. `h_cls` (:395-411) tests only `bRan`, `LH_KIND` and IRET1, never `LH_REACH`, and NO-REPORT rests only on the missing done flag. Disposition: all nine findings go to a design agent. M1 is taken differently from the reviewer's fix. A hub store at `$3FF` would be overwritten by the results SETQ block's `vh_reach`, and it would replace the arm's measured last instruction. Instead `$3FE` becomes a hub write of a marker into a block slot of its own, which proves `$3FE` ran even if the cog never reports, and `$3FF` stays `mov vh_reach,#3`. Reported classes need reach 3. NO-REPORT needs the marker, and no report with no marker is a rig failure, giving NO VERDICT. This also covers M4: a landing in the data longs sets reach to 1 or 2 and reads OTHER. M5: + legs for a hub-PC capture and a cog-PC capture. M6: fill LUT `$201..$3FB` with a relative self-jump, so any LUT landing loops in place and IRET1 gives its exact address. Round 2 follows.*

*Fixes, 2026-12-02. A design agent made them; the arbiter re-checked the result. It compiles clean at 12,959 bytes and 703 lines, with one `debug()` (:402) and 3 bytes of DEBUG data. It is ASCII-only, and the header stays within 118 columns. The ARM TABLE cites + legs 542, 545, 548, 551 and 554, - leg 557 and control 560; each line was printed and matches.*

*M1:*
- *A new block slot, `BK_MARK` = 4, sits outside the results block, which now starts at `BK_R0` = 5.*
- *LUT `$3FE` is `wrlong vh_mk, ptra[BK_MARK]`. The arm's `$3FF` stays `mov vh_reach,#3`.*
- *Classes 0-4 need reach 3 and the mark. NO-REPORT needs no report and the mark.*
- *The control at :560 fails, giving NO VERDICT, when the run neither reported nor marked.*
- *Every leg needs reach 1 and the mark.*

*M2:* NO-REPORT's three causes are named in the header, which says it does not tell them apart and claims no hub landing.

*M3:*
- *`vh_blk` copies PTRA at start, and `vh_out` writes through the copy.*
- *`H_DLY` = 100 clocks. The longest leg path counts 36 clocks to its STALLI, with WRLONG at its worst case of 10, giving a 2.7x margin.*
- *The header says hub-exec garbage can write hub RAM and that only the hang limit bounds it.*

*M4 went further than asked, because the agent found it was false as stated: a landing exactly on `vh_tab[0]` would have given reach 3 as well.*
- *The LUT images now sit in hub before `elut`, so COGINIT never loads them into cog RAM.*
- *Cog `$000` and LUT `$200` are now `calld pb,...` traces. WRAP-TO-000 needs PB `$001`, and TO-LUT-200 needs `$201`.*
- *`rep #1,#8 / push #vh_trap` sends a stray RET or `_RET_` to `KH_TRAP`, which reads OTHER.*
- *The header (:114-118) names what still is not excluded: a path from any landing into `$000` or `$200` that reaches STALLI within `H_DLY`, and garbage overwriting cog registers.*

*M5:*
- *`MH_COG` is a new + leg: `$3FF` jumps to a cog self-loop, and IRET1 must equal its address.*
- *`MH_HUB` is a new + leg: `$3FF` is `jmp vh_hx` to an `orgh` self-loop, and IRET1 must be at least `$400`.*
- *The `MH_ISR` leg now puts the fill long at `$3FF`, which proves on silicon that it loops in LUT.*

*M6:* a WRLUT/DJNZ loop fills `$201..$3FB` with `jmp #$`, then writes `$200` and `$3FC..$3FF`. The listing shows the long as `$FD9F_FFFC` at every placement, so it does not depend on where it sits.

*M7:* the worst case is 21 engine runs × 0.3 s, under 8 s, against a 10 s hang limit. The run prints 52 report lines.

*M8:* REGISTERS cites each source by line. ALTS is no longer used.

*M9:* the backslashes are dropped from printed text.

*The agent's open point on hub alignment was checked by the arbiter. In the binary, the code sits at a file offset of 3 mod 4. Every `-d` build of every program carries the same 0xB83-byte debugger prefix, and a non-debug build of this program places the same long at an offset of 0 mod 4. BV-01 has this layout, uses COGINIT for its PASM engine, and passed on silicon in pilot attempt 4. So the offset is common to every program and is not a property of BV-02-b.*

## Round 2 (2026-12-02): READY

I read the program in full (703 lines) and compiled a copy (`rr-bv02b2/`). I did my own review first and only then read round 1 and the fix note. Sources read:
- silicon-doc :335-379, :705-725, :864-868, :2274-2302, :2341-2360 and :3169-3187;
- every CSV row the header cites, and the CSV column header;
- AUTHORITATIVE-SOURCES.md :150-185 and :490-501;
- the hint item (yaml :1158-1165), part4-group4.md row 9, EF-217, and BV-03's INCONCLUSIVE form.

I hex-dumped the `.bin`. `hx_loop` is at file offset 9319, `h_img` at 9323, `h_tab` at 9343 and `elut` at 9371.

**1. Pins: PASS.** None used (:148).

**2. Pre-registration, no hint number: PASS.**
- All six classes print before any run (:446-455).
- WRAP-TO-000 and PAST-3FF, which the hint denies, are listed as equals beside the other four classes.
- `$400` and `$200` come from the doc (:341, :340), and H_DLY comes from the timing count.

**3. Both legs: PASS (m4).**
- **Mode 0 (:542) and mode 1 (:545):** PB `$001` and `$201` rest on CALLD writing the PC after the CALLD (CSV:430, doc :452). No document line says "next instruction" outright, so a wrong assumption fails the leg and gives NO VERDICT. The leg is fail-safe.
- **Mode 2 (:548):** IRET1 = `$3FF`, from :2359.
- **Mode 3 (:551):** the self-jump sits at cog (9571-9371)/4 = 50, and `jmp #\vh_cloop` encodes `$FD80_0032`.
- **Mode 4 (:554):** `jmp vh_hx` encodes `$FD60_8A2C` (D = 69, CSV:341). The entry into hub is by branch (:351).
- **Negative leg (:557):** MH_NEG = 5 and `cmp vh_mode,#5 wz`/`if_nz setint1` keep INT1 off. It is the negative for the WRAP and TO-LUT-200 classes, not for the ISR classes (m4).
- **Control (:560):** the `$3FE` mark is not the effect. It is a hub write completed before `$3FF` and cleared by `set_blk` (:255), and its value is `$FD9F_FFFC`, never 0. No leg or control needs the arm's answer.

**4. End path, lineCount, runaway trace: PASS.**
- **End path and count:** `main` reaches `finish()` by one path, the only `debug()` is at :402, and `DEBUG_COGS = %0001`. lineCount by hand is 2 + 6 + 1 + 42 + 1 = 52, matching :140.
- **Landing at cog `$000`:** CALLD sets PB `$001`, then TJNZ is taken to `vh_land0`. Class 0.
- **Landing at cog `$001`:** PB 0, so OTHER.
- **Landing at cog `$002..$22`:** this re-runs the start. The earlier INT1 is still on with CT1 expired, so the ISR fires inside the init and reads IN-COG at an init address, likely INCONCLUSIVE (m2).
- **Landing at cog 62 (`vh_armed`):** IN-COG.
- **Landing past the image (EF-217):** unknown code, named as not excluded.
- **Landing at LUT `$200`:** PB `$201`. Class 1.
- **Landing at LUT `$201..$3FB`:** the fill loops in place, and the exact address reads IN-LUT.
- **Landing at LUT `$3FC..$3FE`:** a four-long loop (m5).
- **Landing at hub `$400`:** garbage, caught as PAST-3FF, or NO-REPORT if interrupts are blocked.
- **Cog 0:** hub garbage can write hub RAM. The header says so honestly (:27-31, :118-119).

**5. Classification: PASS.**
- `h_path` and `h_cls` are correct. A report needs reach 3 and the mark, NO-REPORT needs the mark, and the order matches `lookupz` (:574-578).
- `calld pb,#\vh_ent` encodes `$FE20_0001` and `calld pb,#\vh_l200` encodes `$FE20_0029`. H_VIA000/H_VIA200 are masked `& M20`, and `mov pb,#0` clears the first-pass trace.
- The stack trap `rep #1,#8 / push #vh_trap` encodes `$FCDC_0208` and `$FD64_5E2A`, the doc's idiom at :866-867. A stray RET or `_RET_` (CSV:434) pops to KH_TRAP and reads OTHER. Legitimate paths use no stack.
- kCls/kRet are captured on run 1, and classes 2-4 also compare the address.

**6. LUT fill: PASS.**
- `$FD9F_FFFC` appears at all four placements (9319, 9323, 9351, 9571).
- The loop writes `$3FB` down to `$201`, then `$200`, then `$3FC..$3FF`.
- `h_tab` = `h_img` + 20, and its seven entries are in mode order.

**7. Timing: PASS (m3).**
- Instruction costs: GETCT 2, ADDCT1 2, SETINT1 2, JMP 4, MOV 2, NOP 2, WRLONG at most 10 (CSV:247), CALLD 4 and TJNZ taken 4.
- Path lengths: the longest leg path is 36 clocks (mode 0) and mode 1 is 32. The arm passes `$3FF` at 26. The loops are reached by 24 (LUT), 28 (cog) and 45 (hub).
- Margin: H_DLY = 100 is 2.7× the longest path, and no early catch is possible.

**8. PASM versus documents: PASS.**
- Every cited line is correct.
- `iret1` is `$1F5` and `ijmp1` is `$1F4` (:2300-2301). `ptra[4]` is in range (:3171, :3186).
- `setq #LH_N-1` writes registers 63-66 (kind, iret, reach, via).
- The `res` registers 67-73 are written before they are read.
- The done flag is written last, through `vh_blk`. The `$3FE` mark correctly uses live PTRA.

**9. Spin2: PASS.**
- `wait_done` is bounded.
- `(@vh_cloop - @elut) >> 2` = 50.
- The `lookupz` orders match, every `&` is parenthesised, and a verdict prints only when every leg held and every run agrees.

**10. Outside the named outcomes: PASS (m2, m5).** Every case lands in INCONCLUSIVE, OTHER or NO VERDICT. NO-REPORT needs the `$3FE` mark. The `$3FE`→`$3FF` step is inferred, and the header says so.

**11. Header contract: PASS (m1).**
- The MIT licence matches BV-01, checked with `diff`. The ARM TABLE lines match.
- Every cited silicon-doc, CSV, EF-217 and AUTHORITATIVE-SOURCES line says what the header says.
- The document negatives are true.
- Hang limit: 10 s against a worst case under 8 s.
- The header is ≤ 118 columns, and the file is ASCII-only.

**Round-1 findings:**

| Finding | Status | Notes |
|---|---|---|
| M1 | FIXED | :593, :163, :601, :493, :489-490, :560. Reach 3 is not proven for NO-REPORT, and the header says so. |
| M2 | FIXED BUT INTRODUCED a wrong mechanism sentence | See m2. |
| M3 | FIXED | :612, :665, :669, :175, :27-31. The "58" figure is not derived (m3). |
| M4 | FIXED | :587-601, :114-119. |
| M5 | FIXED | :551, :554, :598-599. |
| M6 | FIXED | — |
| M7 | FIXED | :140-146. |
| M8 | FIXED | :53. |
| M9 | FIXED | :543, :546. |

**Findings (no MAJOR):**
- **m1 (form).** The INCONCLUSIVE entry (:61-62) lacks the D2 clause that BV-03 has. Add it, and say NO-REPORT's "`$3FF` ran" is inferred from the mark.
- **m2 (accuracy).** :93-95, "an in-cog loop ... re-arming CT1 each pass, so INT1 never fires", is wrong for a landing before ADDCT1. Such a landing reads IN-COG at an init address. Only a landing at GETCT..SETINT1 (cog `$022..$025`) re-arms each pass. Reword.
- **m3.** "More than about 58 clocks" (:112-113) should be about 66 (100 - 34). Derive it.
- **m4 (wording).** The negative leg's "no ISR invented" (:105) cannot be shown with INT1 off. Call it the negative for the WRAP and TO-LUT-200 classes, and say the `$000`/`$200` + legs show that STALLI keeps the ISR out.
- **m5.** A landing at LUT `$3FC..$3FE` runs the four-long loop, so the catch address and reach vary. Name it under "not excluded".

Notes: IRET1 = interrupted PC, and PB = next PC, are each measured by a leg that can fail. Relative-jump units are consistent with CSV:1.

**Rig review verdict: READY**

Not checked:
- nothing run on silicon;
- unaligned hub execution at `hx_loop` (left to the arbiter's layout judgement);
- IRET1 and PB semantics, which rest on the doc and the legs;
- what hub `$400` and the following Spin2 data do as code;
- whether the runner loads it;
- whether every instruction word decodes (the key ones were decoded).

Compile (`pnut-ts -d -l`, v1.55.12): `.bin` 12,959 bytes; DEBUG records 1 of 255; DEBUG data 3 of 10,748 bytes.

---

*Returned by a separate read-only agent on 2026-12-02. The arbiter saved it with its prose condensed and every finding and line number kept. Disposition: the arbiter fixed m1–m5 in the header, and the line count is unchanged (703):*
- *m1: INCONCLUSIVE now carries the D2 clause ("the condition never arose (D2: $3FE ran and the report path lived)").*
- *m2: NO-REPORT's causes now read "a loop at the start's GETCT..SETINT1 re-arming CT1 each pass (an earlier start landing reads IN-COG)", and "inferred from the mark".*
- *m3: "about 66 clocks (100 - 34)".*
- *m4: the - leg reads "no CALLD trace without a landing", and the timing block adds "The $000 and $200 legs (INT1 on, a LAND kind) show STALLI keeps it out".*
- *m5: the LUT `$3FC..$3FE` loop is named under "not excluded".*

*The recompile is clean at 12,959 bytes. The header is ≤ 118 columns and ASCII-only, and the ARM TABLE lines are unchanged. BV-02-b is READY.*
