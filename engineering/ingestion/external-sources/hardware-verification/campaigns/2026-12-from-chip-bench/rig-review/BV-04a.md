# Rig review: BV-04a (test-bv-04a-hub-fifo.spin2)

BV-04 was split at design time into three programs. **-a** holds the FIFO arms run from cog RAM: P (VO-J-094), U (g4 4), T (g3 24), R (g1 hub_fifo), K (g2 2), L (g4 25) and M (g5 18). **-b** holds the hub-execution arms G, Q and S. **-c** holds the FIFO instructions executed from hub RAM, g2 10, g2 18 and the RDFAST-in-hub part of g4 15. Those can redirect the fetch or write hub RAM at an address the rig does not choose, so they are contained in a program of their own, as BV-02-b was.

## Round 1 (2026-12-02): NOT READY

A fresh, read-only reader read the whole program (2,186 lines), compiled a copy (clean; `.bin` 26,647 bytes; `DEBUG records: 1 of 255`; `DEBUG data: 3 of 10748 bytes`) and ran nothing on silicon. The reader's checks, condensed:

1. **Pins: PASS.** No pin instruction in code; the only I/O is `debug()` in `ln_out()` (:644).
2. **Pre-registered outcomes, no hint value: PASS.** `print_predictions()` (:703-716) runs before arm P. No class carries a number. The hint's "10..17", "15..22 vs 9..16", "19 longs" and "6" appear nowhere. Arm U's four patterns differ pairwise within 80 reads for u = 1..3.
3. **Both legs, none the measured effect: FAIL (M1).** Every arm folds its legs into `bOk`, and a false `bOk` reaches `no_verdict()` first. Arm L's two - legs gate on the arm's own question.
4. **D2: PASS.** T counts zero reads; R prints where the + leg's block waited; K's SAME needs AS-ADDRESSED; L's NO-EVENT needs `bMoved`; M1 counts only reporting runs; M2 states its D2 and the "write outside R and W" caveat.
5. **End path and runaway: PASS, with n5.** One end path (:382-396); one `debug()` caller; `DEBUG_COGS = %0000_0001`; about 116 report lines; worst case about 2.4 s against a 30 s limit. Arm M's single WFLONG lands inside `fbuf` (R + about 21 longs, 97 available) or `wbuf` (W + 2..3, 33 available); FIFO pointers only climb, so `blk`, `lineBuf`, `lineCount` and the debugger image are out of reach.
6. **Failure cleanup: PASS.** Only `cogstop(engCog)` of the cog COGINIT returned (:449); no lock is taken.
7. **Document negatives: PASS, with n1.** Every SD, CSV, EF and XF cite checked and correct.
8. **Header contract: PASS, with n3, n4.** All sections present; header within 118 columns; ASCII only.
9. **PASM2: PASS.** Result layouts, SETQ counts, RES initialisation, ALTD use, flag handling, buffer bounds and SETSE1 encodings checked engine by engine.
10. **"Not excluded" lines: FAIL (n3).** Only P, R and M carry one.

### Findings

- **M1 (MAJOR) arm L: the two - legs gate on the behaviour the arm measures.** Cases 7 and 8 (`SETQ2 #3 WRLONG $100` and `SETQ2 #3 RDLONG $100`, SE1 on $1FC) are folded into `bOk` (:1563). Only single accesses have support (SD:2246-2247, EF-149); whether a SETQ2 block's LUT access raises the event per long, or at all, is the arm's own question. A chip that raises SE1 on any block would read NO VERDICT where L0-L4 read EVENT, and would never show whether the event is address-specific. *Fix:* - legs become one RDLUT of $100 and one WRLUT of $100 with SE1 on $1FC; the two blocks at $100 stay as pre-registered measured sub-readings beside L0-L4, out of the gate.
- **n1** WHY (:30-31) says the documents say nothing for every arm; SD:3020 speaks to arm U (wrap needs a long-aligned start) and SD:3005 to arm R (random accesses yield to the FIFO). Cite both and say what stays open.
- **n2** Arm P's - leg (GETPTR = B + 4k after RFLONG) rests on XF-019, an RFVAR measurement; say "extended to RFLONG".
- **n3** Add "not excluded" lines for U (one block count, base alignment, start phase), T (the early read at 2 clocks only; RFBYTE/RFWORD untested), K (one block size, one K alignment; data match at one phase) and L (SE1 only; own LUT; blocks ending at $1FF; no companion-cog events).
- **n4** ARM TABLE K cites 1412 for D2; the judgement is at :1430-1431.
- **n5** RIG (:207-208) should state arm M's write bound from check 5 and that FIFO pointers only climb.
- **n6** Arm L's c2 control fails the whole arm if SE1 sets a clock or two late (c1 = 0, c2 = 1), which is inside the arm's measured domain. Print (c1, c2) as the measured pair and gate only c0.
- **n7** FBW and SE1 survive a restart (EF-149); every engine here clears them first; one RIG line should say a later program must clear them too.
- **n8** Arm K's `kData` is set at run 1, k = 0 only (:1384-1385); evaluate at every run and phase, or say it is a one-phase check.

### Disposition (arbiter, 2026-12-02)

M1 confirmed by hand: :1562-1563 fold cases 7 and 8 into `bOk`, and the header (:158-159) calls them "known absent by construction", which no document or EF supports for a block. This is the plan §2 rule *no leg or control may be the effect its arm measures* (BV-02 case 5, BV-03 C mode 4) a third time. The reader's fix is taken as written. n6 is taken with it: a late event is the arm's own domain, so c2 becomes a printed measurement and only c0 gates. n1-n5, n7 and n8 are taken; n8 is resolved by checking the data at every run and phase.

### Fix note

A fix agent applied every finding; the arbiter re-ran the checks (2,301 lines; `.bin` 28,215 bytes; one `debug()`; ASCII; header within 118 columns; every ARM TABLE line printed and correct). Arm L: the - legs are one RDLUT and one WRLUT of $100 (actions `LA_RDLUT100`, `LA_WRLUT100`, register `le_r100` because `#$100` exceeds an immediate S); the blocks at $100 are sub-readings S1 and S2; the class is taken from (c1, c2) as EVENT, NO-EVENT, LATE-EVENT or EVENT-TWICE; only c0 gates; `l_side()` says per side whether the event follows the address.

## Round 2 (2026-12-02): NOT READY

A fresh reader read the whole program again (2,301 lines), compiled a copy (clean; 28,215 bytes; `DEBUG records: 1 of 255`; `DEBUG data: 3 of 10748 bytes`) and checked each round-1 finding: M1 fixed in structure, n1-n8 fixed. Checks 1, 2, 4-10 PASS (with n9-n11); check 3 FAIL (M1). Arm M's write bound was re-derived (R + 19..24 longs inside `fbuf`, W + 2..3 inside `wbuf`); every SD line cited was re-read; arm L's new enum, dispatch, `lCfg`/`lAct` (11 entries) and `l_moved` offsets were traced and are consistent.

- **M1 (MAJOR) arm L's + legs required (c1, c2) = (1, 0).** SD:2240 says only that SEn is set when the event occurs; SD:2246-2247 name the address; EF-149 read SE1..SE4 after a 100 µs restart gap, not two clocks after the RDLUT; for WRLUT no EF exists. A chip that shows a single access one poll late reads (0, 1) on both + legs, arm L goes NO VERDICT, and LATE-EVENT is in effect unreachable. This is the same assumption round 1's n6 removed from the control. *Fix:* the + legs gate on "set exactly once", (1, 0) or (0, 1); the - legs stay (0, 0); the singles' pair is printed beside the blocks'.
- **n9** Arm K's data reading (AS-ADDRESSED | OTHER) is not in `print_predictions()`.
- **n10** Header :59-61 says a sub-reading never makes the arm NO VERDICT, but c0 of S1 and S2 is folded into `bCtl`.
- **n11** The report-line estimate (127) is stale; the reader counts about 122.
- **n12** Arm P's "not excluded" should say the - leg's RFLONG GETPTR advance extends XF-019, is unmeasured, and its failure is not an answer about the wrap.
- **n13** When an engine fails mid-arm, legs whose booleans start TRUE print "-- held" though they never ran (P, U, T, R, K). No wrong verdict follows, but the log misleads.

### Disposition (arbiter, 2026-12-02)

M1 confirmed by hand: :1654 required `LC_EVENT` for cases 5 and 6, and no cited support says on which poll a single access shows. I made all the edits myself, since each was small and fully specified:

- **M1:** `bPos` accepts `LC_EVENT` or `LC_LATE` for each single; the leg text and header say "exactly once, (1, 0) or (0, 1), the same every run", and the header adds that a block's LATE-EVENT reads like the singles' only when the singles also read late. The singles' (c0, c1, c2) are already printed on their own case lines beside the blocks'.
- **n10:** c0 of S1 and S2 now joins `bSubMoved`, so a set flag before a sub-case withholds only that sub-reading; `bCtl` covers L0..L4 and the leg cases. The header and the withheld-reading text say so.
- **n9, n11, n12:** taken as written.
- **n13:** a `bLost` flag is set by `start_wait()` when it stops a non-reporter and cleared at the head of each arm; `leg()` then prints "-- not run (an engine of this arm did not report)" and returns FALSE. Arm M reads a stall as its own outcome and its legs already require their own runs to report, so `bLost` is cleared before arm M's legs.

After the edits: 2,321 lines; `.bin` 28,467 bytes; one `debug()`; ASCII; header (:1-271) within 118 columns; ARM TABLE renumbered and every cited line printed: P 900/901/902, U 1078/1079/1083, T 1191/1192/1196, R 1310/1311/1315, K 1476/1477/1487, L 1675/1676/1677, 1678, M 1885, 1887/1886, 1888/1889, 1905.

## Round 3 (2026-12-02): READY

A fresh reader read the history and the whole program (2,321 lines), compiled a copy (clean; 28,467 bytes; `DEBUG records: 1 of 255`; `DEBUG data: 3 of 10748 bytes`) and ran nothing on silicon.

- **Round 2 status:** M1 fixed (`bPos` accepts `LC_EVENT` or `LC_LATE`, the class the same every run; - legs stay (0, 0); only c0 gates L0..L4 and the leg cases); n9-n12 fixed; n13 fixed but for the no-free-cog path (n14).
- **`bLost` traced through every arm:** it is set only where `bOk` is already FALSE, so it changes the printed text and never a verdict; arm M clears it before its legs, which require their own runs; no pre-run `if leg(...) == FALSE` exists.
- **Checks:** pre-registered outcomes carry no hint value; no leg or control is the measured effect and every named outcome stays reachable; D2 for each absence; ARM TABLE lines all match; one `debug()` call; ASCII; header within 118 columns; one end path; cleanup only the cog COGINIT returned; arm M's write bound holds; every SD, CSV, EF and XF cite re-read and the silence claims true; result layouts and arm L dispatch re-traced.
- **n14 (minor):** `start_wait()` returns FALSE on "no free cog" without setting `bLost`, so legs could print "held" on that path. Set it there.
- **n15 (minor):** header :59-61 should except an engine that fails to report from "a sub-reading never makes an arm NO VERDICT".

### Disposition (arbiter, 2026-12-02)

READY accepted. n14 and n15 taken by hand as written: each is one line and changes no outcome, leg or control. After them: 2,323 lines; `.bin` 28,471 bytes; one `debug()`; ASCII; header within 118 columns; ARM TABLE renumbered (+2) and every cited line printed: P 902/903/904, U 1080/1081/1085, T 1193/1194/1198, R 1312/1313/1317, K 1478/1479/1489, L 1677/1678/1679, 1680, M 1887, 1889/1888, 1890/1891, 1907. Hang limit 30 s (worst case about 3 s).

**Post-READY note (arbiter, 2026-12-02).** Header line 19 named the third program `test-bv-04c-hub-misuse.spin2`; BV-04c was written as `test-bv-04c-hub-fifo-ops.spin2`, so the name was corrected. Comment text only, same line count (no ARM TABLE line moves), line 112 columns, `.bin` unchanged at 28,471 bytes.

## Round 4 (2026-12-15): arm R redesigned after a VOID run -- pending independent review

**Status: pending independent review.** Written by the fix agent; no reader has seen it, and nothing has run on silicon.

**Why.** The Group A run of 2026-12-15 (`bench/logs/headless_261215-160306.log`) voided arm R (VO-J-121): the + leg failed at L82 (the block right after the blocking RDFAST took exactly the late block's clocks at all 8 phases, `25 24 31 30 29 28 27 26` both). Both readers (`analysis/BV-04a.md` section 6, `analysis/BV-04a-second-read.md` section 4) gave the same likely cause: the FIFO is never read after the RDFAST, so it had filled before the access began; EF-143's delay was measured with the streamer pulling the FIFO continuously.

**What changed (arm R only).**
- New mode bit `MR_STR` (%1000). With it, engine erd runs `TEST rd_m,#MR_STR WZ`, `SETXFRQ rd_xf` and `XINIT rd_xm,#0` right after the RDFAST, with `R_XFRQ = $4000_0000` and `R_XMODE = $B001_FFFF`, EF-143's two values (RFLONG, count $FFFF: it pulls the FIFO until the cog stops). `XSTOP` runs at `rd_out`, before the result write. The three instructions take 2 clocks run or skipped, so every mode keeps the same clocks before its WAITX and the k phase of each cell matches the late cells'.
- Arm cells: block right after the RDFAST now `MR_STR | MR_BLK` (R_B0); single right after the RDFAST now `MR_STR` (R_S0, k = 0..25). The late cells (no streamer) and the no-RDFAST cells are unchanged, so d(k) = arm(k) - late single(k mod 8), the outcomes DELAYED / NOT-DELAYED / OTHER, the - leg and the D2 line are as before; the + leg reads the streamer-on block against the late block.
- The block is 64 longs (`R_BLK` 12 -> 64, `SETQ #63`), EF-143's size, where it measured 48..72 clocks more than idle at every phase; a 12-long block might have waited too little to show. The block's hub source is still outside B (it reads the 64 longs from `rTgt` on; reads only).
- Header: WHY line, arm R block (first-run history, MR_STR, the pin-off command, + leg text, a new "not excluded": EF-143's rate only, no controlled FIFO phase), RIG paragraph (no pin driven, touched pins none), ARM TABLE renumbered (every arm moved with the header; R + leg 1335-1336, - leg 1337, D2 1341), report-line estimate 122 -> 123. Printed texts of arm R and the pre-registered line name the streamer.

**Pins.** None touched. The streamer command `$B001_FFFF` has D[23] = 0 (X_PINS_OFF) and D[27:24] = 0 (no DAC), the same as the command of EF-143; no DIRA, DIRB, OUTA, OUTB, WRPIN, WXPIN or WYPIN appears in the file (grep). Operator rule of 2026-12-15 (P0-P3 wired, P16-P31 not cleared, P32 and up not broken out) is met: nothing is driven or read. The reader should still confirm that a pins-off streamer with all DIR clear leaves the wire P0-P2 alone (EF-143 ran it bare); BV-05's header excluded the streamer under its no-pins rule, which this arm now relaxes to "streamer, pins off".

**Build.** `pnut-ts -d`: clean; `.bin` 28,695 bytes (was 28,471); `DEBUG records: 1 of 255`; `DEBUG data: 3 of 10748 bytes`. Header (1-290) within 118 columns; ASCII only. Hang limit 30 s (manifest-group-a.txt); expected run time about 1 s as before (arm R runs the same 58 engines per run), worst case unchanged at about 3 s.

**For the reader to check.** (1) The + leg may still not fire if the 64-long block ends before the streamer's FIFO refills bite at these phases; EF-143 measured the effect at every phase with the streamer already running, here it starts one RDFAST later at the phase WAITX k sets, so a second NO VERDICT is possible and would then say the FIFO is not contended by this rig, not by the chip. (2) The single RDLONG with the streamer on is a different condition from the first run's "FIFO filling after RDFAST"; the arm's header says so. (3) The RDFAST block count 0 keeps the FIFO pointer climbing; the streamer runs for a few hundred clocks per engine and reads only. (4) `rd_buf res 64` fits the cog (engine about 110 longs).

## Round 4 independent review (2026-12-15)

Independent reader; read the whole diff, engine R, `arm_r`, `r_sweep`, the header, EF-143 and the Silicon Doc streamer table (`silicon-doc-text.txt` lines 1313-1445). Verdict: **BV-04a is READY.** No BLOCKER, no MAJOR.

**Checked and held.**
- Streamer command: `$B001_FFFF` decodes as D[31:28] = %1011, D[27:24] = %0000 (no DAC override), D[23] = e = 0 (pin output off, "e in D[23] must be 1 to enable pin output", line 1439), D[22:20] = %000, D[19:16] = %0001, which is the table row "1011 dddd eppp 0001 RFLONG -> 32-pin + 4-DAC8", count D[15:0] = $FFFF (runs perpetually, line 1403). No DIR is set anywhere (grep of every DIR, OUT, DRV, WRPIN, WXPIN, WYPIN and PIN form finds only the three streamer instructions and comments). With e = 0 the streamer drives no pin whatever DIR says; P0 to P3 are untouched. S = #0 is ignored in this mode.
- EF-143: same command `$B001_FFFF`, same `SETXFRQ $4000_0000`, 64-long block, RDFAST #0 then RFLONG at one long per 2 clocks; it measured 48..72 clocks more than idle at every FIFO start phase. Here the streamer starts after the blocking RDFAST at the phase WAITX k sets (not controlled in EF-143 either).
- + leg: the late block is the same 64-long read with the FIFO full and idle and no streamer; the arm block runs with the streamer draining the FIFO at half a long per clock. The 64-long block lasts well past the FIFO's first refill, so a delay at one or more of the eight phases is what EF-143 measured; nothing in the program makes the leg true by construction (`rCur[R_B0 + k] > rCur[R_LB0 + k]` on measured clocks, every run).
- Clocks: `TEST ... WZ`, `SETXFRQ` and `XINIT` are each 2 clocks fixed (p2kb `p2kbPasm2Xinit`: 2 clocks), a skipped conditional instruction is 2 clocks, so every mode has the same clocks before `WAITX`. The no-RDFAST cells skip the RDFAST as before. `XSTOP` runs after the second GETCT, outside the timed span, and is harmless when the streamer never ran.
- Block source and destination: 64 longs read from `rTgt` upward (reads only, same address in the late and arm cells, so the same hub phase); `rd_buf res 64` fits the cog; the streamer's FIFO reads run up from B for a few hundred clocks (reads only). The - leg, the D2 line and the late and no-RDFAST cells are unchanged.
- ARM TABLE: every cited line checked (P 924 / 925 / 926, U 1102 / 1103 / 1107, T 1215 / 1216 / 1220, R 1335 / 1337 / 1341, K 1502 / 1503 / 1513, L 1701 .. 1704, M 1911 .. 1915 and 1931). Run time about 1 s against the 30 s hang limit. Build: clean, 28,695 bytes; header within 118 columns.

**Fixed in place (NIT, backup in `.backups/`).**
- n1: the R row of the ARM TABLE had one space too many before the - leg column; aligned.
- n2: the `r_run` parameter comment omitted MR_STR; added. No line count change, no cited line moves.

After the edits: recompiled clean at 28,695 bytes.

**Residual, not a defect.** If the + leg still does not fire the arm reports NO VERDICT, which says the rig's FIFO was not contended, not that the chip is silent; the header's "not excluded" lines name the rate and the uncontrolled phase. BV-05's header excludes the streamer under its own no-pins rule; this arm relaxes that only to "streamer, pins off".

## Round 5 (2026-12-15, re-run 3): arm R extended, a control streamer added -- pending independent review

**Status: pending independent review.** Written by the agent that made the changes; no reader has seen it, and nothing has run on silicon. Source: `tests/test-bv-04a-hub-fifo.spin2` edited in place; backup in `.backups/` by `engineering/tools/backup-file.sh`. Arm R only; arms P, U, T, K, L, M are untouched (their ARM TABLE lines moved by +178).

**Why.** Run 2 (`bench/logs/headless_261215-181046.log`, `analysis/BV-04a-rerun2.md`, `analysis/BV-04a-rerun2-second-read.md`): arm R read DELAYED at 10 of 26 k (0 at k = 0..15, +16 at k = 16..23, +8 at k = 24 and 25; the 64-long block +64 at all 8 phases). Both readers: the sweep stopped at k = 25 so where the delay ends was not shown, and no leg separated "the streamer is running" from "the streamer pulls the FIFO" (NOT CHECKED in both).

**What changed.**
1. **Extent.** `R_SPAN` 26 -> 128 (k = 0..127, 16 hub rotations, 102 past run 2's end). Rows print 32 k to a line (`r_rows`). A second VERDICT, `g1-hub_fifo extent`, classes the pulling streamer's differences: WINDOW (the delayed k are one unbroken run and none of the last `R_TAIL` = 32 k is delayed) / RECURRING (several runs, none in the last 32) / NOT-ENDED (a delayed k within the last 32: the sweep is too short, and it says so rather than naming an end). First, last, count and largest delay print.
2. **Control streamer.** New mode bit `MR_IMM` (%1_0000): after the same blocking RDFAST, the same `SETXFRQ $4000_0000`, an `XINIT` of `R_XIMM = $7001_FFFF`. Against EF-143's `$B001_FFFF` only D[31:28] differs, %0111 for %1011: the table row "0111 dddd eppp 0001 imm 1 x 32 -> 32-pin + 4-DAC8" (SD:1338, S = 0) in place of "1011 ... 0001 RFLONG -> 32-pin + 4-DAC8" (SD:1360). Count $FFFF runs it for as long as the cog does (SD:1403), at the same NCO rate, taking its data from S, never from the FIFO, which stays loaded and idle. Cells: the single at k = 0..127 (`R_I0`) and the 64-long block at k = 0..7 (`R_IB0`). A third VERDICT, `g1-hub_fifo source`: FIFO-PULL (the imm streamer delays no single at any k and no block at any phase) / STREAMER-RUN (its single and block clocks equal the pulling streamer's at every k and phase) / MIXED / OTHER (shorter than late anywhere). Both new verdicts read "not asked" when the pulling streamer's single was not delayed.
3. **Streamer-ran control.** `POLLXRO WC` before the XINIT (clears a flag an earlier cog left; XINIT clears it too, SD:2188) and after the access, `WRC rd_xro` as a third result long (`RR_XRO`, `RR_N` 3). `r_run` counts runs where the flag disagrees with the mode (`rXroBad`): a streamer mode must read 1, the others 0. A failure is NO VERDICT (the rig). The poll before the XINIT and the command select add four unconditional 2-clock instructions to every mode, so the k phase of every cell still matches the late cells'; absolute clocks differ from run 2's by the poll and select, not by the access.
4. `bRep` now covers every cell from `R_B0` on (the blocks, the imm cells and the singles).

**Pins.** None touched, `P0..P3` included, and nothing from `P32` up. `$7001_FFFF` has D[27:24] = 0 (no DAC) and D[23] = e = 0 (no pin output, SD:1439); no DIR, OUT or smart-pin instruction was added (the new instructions are `MOV`, `TEST`, `POLLXRO`, `WRC`). The reader should confirm that the immediate mode with e = 0 drives nothing, as the table row and SD:1439 say.

**Build.** `pnut-ts -d -l` 1.55.13 in a scratch copy: clean; `.bin` 31,707 bytes (was 28,695); `DEBUG records: 1 of 255`; `DEBUG data: 3 of 10748 bytes`. Header (1-316) within 118 columns; ASCII only; ARM TABLE renumbered (every cited line checked against `grep -n "leg("`). Expected about 143 report lines (was 123: +19 in arm R, +1 prediction line); about 1.5 s (888 engine runs in arm R against 174), worst case unchanged at about 3 s; hang limit 30 s.

**For the reader to check, not assumed.**
- (a) The classes are pre-registered in the header and the prediction lines; the three verdict lines each have a "not asked" path, so a NOT-DELAYED arm cannot print an attribution.
- (b) Whether the imm runs' FIFO, still filling from the RDFAST in the first clocks, can read as a delay at small k that the late cells (FIFO full) lack: the header's "not excluded" says so; run 2's pulling streamer showed 0 at k = 0..15, which bounds the fill's own cost for a single read.
- (c) `POLLXRO` as a streamer-ran proof: SD:2186-2190 say the flag is set whenever the NCO rolls over and cleared by XINIT. If the flag never sets the arm is NO VERDICT, which would say the rig's proof is wrong, not the chip.
- (d) The `r_extent` tail rule (32 k) and the `RECURRING` class: a periodic steady state would print RECURRING with the delayed k in the rows.
- (e) 128 k at three runs: `rCur`/`rRef` are 296 longs each; `lineBuf` rows are about 240 characters against `LINE_MAX` 400.

## Round 5 independent review (2026-12-15, re-run 3): READY, no BLOCKER, no MAJOR

*Independent reviewer, read-only: nothing was edited in the program, nothing was run on silicon, nothing staged or committed. Round 5 above was read after the analysis files.*

**What was read and run.** `analysis/BV-04a-rerun2.md` and `-second-read.md`; the diff of the program; engine R (`erd`), `r_run`, `r_sweep`, `r_rows`, `r_diffs`, `r_extent`, `arm_r` in full; the header, ARM TABLE, RIG and HOW TO RUN; `silicon-doc-text.txt` 1300-1470 (streamer mode table, D[31:16] fields, e/d bits), 2160-2200 (event flags); KB `p2kbPasm2Xinit`, `p2kbPasm2Rdfast`, `p2kbPasm2Pollxro`, `p2kbArchNcoTiming`, `p2kbArchSiliconErrata`; ledger EF-084, EF-086, EF-143, EF-149, EF-208, EF-211. Build: `pnut-ts -d -o /tmp/claude-1000/s/525132025012/scratchpad/rev/b4/t4` = **31,707 bytes** (equals the author's figure); nothing left in the repo.

**1. The control streamer `$7001_FFFF` (held).**
- Decode: D[31:28] = %0111, D[27:24] = %0000, D[23] = 0, D[22:20] = %000, D[19:16] = %0001, D[15:0] = `$FFFF`. That is the table row "0111 dddd eppp 0001 <long> imm 1 x 32 -> 32-pin + 4-DAC8" (SD:1338); the pulling command `$B001_FFFF` is row "1011 dddd eppp 0001 RFLONG -> 32-pin + 4-DAC8" (SD:1360); only D[31:28] differs, as the author says.
- No FIFO data: the immediate rows' S/# "supplies 32 bits of data" shifted out one value per NCO rollover (SD:1466-1468); only the "RDFAST" rows read the FIFO, and the engine passes S = #0. The FIFO is loaded by the blocking RDFAST and then stays idle.
- No pin, no DAC: "dddd" = 0 is "no streamer DAC output" (SD:1421); "for these modes %e in D[23] must be 1 to enable pin output" (SD:1439) and e = 0. DIR is never written (grep for every DIR, OUT, DRV, FLT, WRPIN, WXPIN, WYPIN, pin-method form is empty) and `COGINIT` resets DIR and OUT (EF-113, EF-145), so P0..P3 and every other pin stay as the loader left them; no pin P32 or higher is named anywhere (D[22:20] = %000 selects pins 31..0 and, with e = 0, outputs none). The same holds for the pulling command already used in EF-143.
- Runs for the whole measured window: count `$FFFF` "will run perpetually" (SD:1403; `p2kbPasm2Xinit` note), the NCO runs "on every clock while the streamer is active" (`p2kbArchNcoTiming`), and `XSTOP` follows the second GETCT and the POLLXRO, outside the timed span. Same `SETXFRQ $4000_0000` (a rollover every second clock, as EF-143's one long per 2 clocks). Timing parity: the four added instructions are unconditional or skip at 2 clocks, so every mode has the same clocks before `WAITX`, and late cells use `WAITX 200 + k` (200 is a multiple of 8).

**2. The POLLXRO streamer-ran control (held, one premise noted).** SD:2186-2190: the flag is cleared by XINIT and by POLLXRO and set whenever the streamer NCO rolls over; EF-149: it survives a cog restart (the engine's first `POLLXRO WC` clears a stale one, which is exactly why it is there). With the streamer running at a rollover every second clock the flag is certain to be set at the end poll; `WRC rd_xro` stores it; `r_run` flags a mismatch with the mode (`rXroBad`) only for engines that reported, and the arm is NO VERDICT on any (the rig, not the chip). The converse half (no streamer, flag 0) rests on the NCO adding "only while the streamer is active" and its frequency starting at the default on a cog start (`p2kbArchNcoTiming`); if the silicon differs the control fails loudly and costs a run, it cannot fake a pass.

**3. The k sweep and the classes (held).** `R_SPAN = 128`, `R_CELLS = 296` (= 40 + 128 + 128), `rCur`, `rRef` 296 longs, `rDiff`, `rDiffI` 128; 888 engines (296 x 3). The streamer's FIFO reads at k = 127 run up from B for a few hundred clocks, reads only, harmless as in round 4. `r_extent`: NONE if no delayed k; NOT-ENDED if `127 - rLast < 32`; WINDOW if the delayed k are one unbroken run; else RECURRING; with the 32-k tail the last delayed k allowed for WINDOW is 95. `arm_r` source classes: OTHER on any imm single or block shorter than late; FIFO-PULL only when the imm streamer delays no single and its block equals the late block at all eight phases; STREAMER-RUN only when `dI = d` at all 128 k and the imm block equals the pulling block at all eight phases; else MIXED. All three verdicts print "not asked" when the pulling single was not delayed or was shorter anywhere; an INCONCLUSIVE comes first when `bRep` fails.
- **Could the FIFO's initial fill fake FIFO-PULL? No.** FIFO-PULL requires the imm cells to equal the late cells everywhere; a fill still running when the imm cell is measured can only add clocks to the imm cell, which moves the result away from FIFO-PULL (towards MIXED or STREAMER-RUN), never into it. Run 2's pulling streamer, which has the same initial fill plus the drain, read exactly the late clocks for the single at k = 0..15, so the fill costs a single read nothing there. STREAMER-RUN needs the imm block to equal the pulling block (+64), which a fill cannot produce. The fill can wrongly produce MIXED, see m2.

**4. Errata and documented behaviour (new standing check).**
- RDFAST: E7 / EF-084 / EF-086 / EF-208 concern the no-wait form (D[31] = 1); arm R's `rdfast #0, rd_b` has D[31] = 0, the waiting form, and no hub instruction is issued between a no-wait RDFAST and anything in the arm. The MR_NOF cells skip the RDFAST altogether. Not in a window. (Arm T uses the no-wait form on purpose; it is unchanged and measures that window.)
- SETQ + RDLONG block (E1): SETQ sits directly before the RDLONG, the destination is a register, no PTRx step, no ALT/AUG between. E3: `GETCT` without WC only; no GETMS/GETSEC. E4/E5 (GETXACC): not used. XINIT, SETXFRQ, XSTOP, POLLXRO: no erratum entry in the KB or the ledger; EF-143 is the cited reference for the pulling command, EF-149 (XRO flag survives a restart) is handled by the clearing poll.
- No arm R instruction runs inside a documented erratum window.

**5. Mechanics.** ARM TABLE checked against `grep -n "leg("`: P 962-964, U 1140/1141/1145, T 1253/1254/1258, R 1455/1457/1458/1462, K 1682/1683/1693, L 1881-1884, M 2091-2095/2111: all correct. ASCII only. Header lines 1-316 are within 118 columns (the first longer line is 381, in CON). Run time: 888 arm R engines at tens of microseconds each, about 1.5 s in all; hang limit 30 s. Row lines of `r_rows` are about 220 characters against `LINE_MAX` 400.

### Findings

- **m1 (MINOR):** `bRep` (S:1439-1442) checks the late single (R_LS0..+7) and every cell from `R_B0` on, but not the late block (`R_LB0`..+7, cells 16..23) or the no-RDFAST cells. The new SOURCE verdict compares the imm block with the late block from run 1 only (`bBlkNone`, `bBlkLess`), so a late block that differed in run 2 or 3 would not be caught for that verdict. The + leg uses `rCur` every run and the - leg checks the no-RDFAST cells every run (`ms_equal`), so the old verdicts are covered; round 5's "now covers every cell from R_B0 on" is correct but the late block was left out. Suggest looping `cIdx` from `R_LB0`.
- **m2 (MINOR):** FIFO-PULL needs the imm block to equal the late block exactly at all eight phases (`bBlkNone`). The imm block at k = 0..7 starts a few tens of clocks after the RDFAST, while the FIFO may still be loading, and the late block's FIFO is full; one clock of difference reads MIXED, whose text says "neither cause alone". Run 2 bounds the fill's cost for a single read (zero at k = 0..15) but not for a 64-long block. The program cannot read FIFO-PULL falsely (section 3), but it can read MIXED where the truth is FIFO-PULL; the counts and rows print, so the cause is readable, and the header already names the fill under "not excluded". Suggest also printing the imm-minus-late block difference per phase in the SOURCE line so a small, fill-sized difference is visible as such.
- **n1 (NIT):** a single gap inside one delayed window (for example a dip at one k) reads RECURRING, which suggests periodic recurrence; the rows show it. The strings "128 k" and "k = 127" and "32" are literals, equal to `R_SPAN` and `R_TAIL` today.
- **n2 (NIT):** the imm streamer differs from the pulling one in the command row, not only in the FIFO data; the header says "one immediate command" under "not excluded", so FIFO-PULL means "no delay with this non-FIFO command", as pre-registered.

No arm R instruction runs inside a documented erratum window; the pins check passes (nothing driven, P0..P3 and P32 and up untouched); the control streamer decodes to the table row, takes no FIFO data, drives no pin or DAC and runs for the whole window.

**Verdict: READY** (build 31,707 bytes). No edit was made to the program.

## Round 6 (2026-12-15): Round 5 review findings fixed -- pending independent confirmation

**Status: pending independent confirmation.** Written by the agent that made the edits; nothing has run on silicon. Backup in `.backups/` (`...20261215-190321`).

- **m1 fixed.** `bRep` now loops from `R_LB0` (the late block) to the last cell; the late single (`R_LS0`) was already checked.
- **m2 fixed, by waiting, not by a tolerance.** New mode bit `MR_FILL` (%10_0000) and `R_FILL` = 32. The pulling block (`R_B0`) and the imm block (`R_IB0`) both start 32 + k clocks after the XINIT (`TEST`, `ADD rd_w, rd_fill` in the engine, 2 clocks run or skipped in every mode). The FIFO's 19 stages (SD:3015) fill in under 32 clocks, so the fill is over in both streamer blocks, they compare with each other and with the late block (200 + k) at the same hub phase (32 and 200 are multiples of 8), and the exact-equality FIFO-PULL test is kept. Why not a tolerance: a hub-slot miss costs a whole rotation of 8 clocks, so no small figure bounds a fill-sized difference physically; a tolerance would be arbitrary. The single reads keep k from 0 (run 2: the pulling streamer's single at k = 0..15 read the late clocks, fill included). The + leg is now judged on the block 32 + k after the XINIT; EF-143 measured the block delay with the streamer already running, so it should still fire; if not the arm is NO VERDICT (rig). Labels, the + leg text and the header say 32 + k.
- **n1 fixed.** Rule, pre-registered in the header and `R_GAP` = 2: WINDOW when no gap of 2 or more non-delayed k lies between the first and last delayed k (a one-k dip is allowed and printed as a count); RECURRING when one does (the longest gap prints); NOT-ENDED unchanged (a delayed k in the last 32). The literals 128, 127 and 32 in the verdict texts now print `R_SPAN`, `R_SPAN - 1` and `R_TAIL`.
- **n2.** Nothing to do.

**Build.** `pnut-ts -d -l` in a scratch copy: clean, **31,871 bytes** (was 31,707); `DEBUG records: 1 of 255`, `DEBUG data: 3 of 10748 bytes`. Header (1-324) within 118 columns, ASCII; ARM TABLE renumbered (P 974-976, U 1152/1153/1157, T 1265/1266/1270, R 1476/1478/1479/1483, K 1712/1713/1723, L 1911-1914, M 2121-2125, 2141), every cited line checked. Report lines still about 143.

**For the confirmer.** (a) Run 2's block cells at k = 0..7 are not comparable to the new ones (32 later); the + leg is the check that the pulling streamer still delays the 64-long block there. (b) `r_extent`: `nGap` counts consecutive non-delayed k after the first delayed k; a gap of 1 is a dip, `rGapMax` >= `R_GAP` is RECURRING; the tail test (NOT-ENDED) comes first.

## Round 7 (2026-12-15): independent confirmation of Round 6: READY

*Independent confirmer, read-only; no program edit, nothing run on silicon, nothing staged or committed. Build: `pnut-ts -d -o /tmp/claude-1000/s/525132025012/scratchpad/rev/b4/t4b` = 31,871 bytes (equals the author's figure); nothing left in the repo.*

- **m1 confirmed fixed.** `bRep` loops from `R_LB0` to `R_CELLS - 1` (late block, both streamer blocks, singles), after the `R_LS0` loop.
- **m2, the fill wait, confirmed.**
  - *Hub phase:* the engine adds `rd_fill` (32) to `rd_w` for `MR_FILL` blocks and `rd_late` (200) for the late block; 32 and 200 are both multiples of 8, so a block at 32 + k and the late block at 200 + k share a hub phase. The new `test ... wz` and `if_nz add` cost 2 clocks run or skipped in every mode, so the clocks before the `WAITX` are still equal in all modes.
  - *Enough for the fill:* the FIFO has cogs + 11 = 19 stages and loads continuously (SD:3015), at up to one long per clock after the first slice (up to 7 clocks of alignment), so about 26 clocks from the RDFAST's start; the blocking RDFAST has already used 10-17 of them, and the `pollxro`, `test` and `setxfrq` run before the `XINIT`, so at least 32 more clocks after the XINIT is past the fill with margin. The imm block therefore no longer races the fill, and FIFO-PULL (exact equality) is not exposed to it. The single-read cells keep k from 0 and no `MR_FILL` (run 2 bounds their fill cost at zero).
  - *+ leg:* the pulling block at 32 + k is a 64-long block with the streamer in steady state, which is EF-143's condition (48..72 clocks more, streamer already running, every phase); run 2's singles were still delayed at k = 16..25, so the streamer's draw is present at 32 + k. It can still fail to fire; then `bPos` is false and the arm is NO VERDICT (the rig), not a wrong reading. Accepted, as the round 6 note says.
  - *Nothing else in engine R moved:* the engine listing is Round 5's plus those two lines (`test rd_m, #MR_FILL wz`, `if_nz add rd_w, rd_fill`) and the `rd_fill long R_FILL` datum; the `mov rd_xc` line differs only in whitespace. Z is set by the next `test` before every conditional use, so the added `test` disturbs none. Cells `R_B0` and `R_IB0` use `MR_FILL`; the late block, the late single, the no-RDFAST single and the singles do not.
- **n1 confirmed fixed.** `r_extent`: `nGap` counts consecutive non-delayed k after the first delayed k; a delayed k records `rGapMax` and counts a dip when `nGap == 1`; the trailing gap is not recorded (it is the tail); classes in order NONE, NOT-ENDED (last delayed k within `R_TAIL` of the end), WINDOW (`rGapMax < R_GAP`, i.e. dips of one allowed), RECURRING. The verdict texts print `R_TAIL`, `R_SPAN - 1`, `R_SPAN`, the dip count and the gap; no literal 128, 127 or 32 is left in a verdict string (the remaining 128 and 127 are in header text and `U_FILL`/CON).
- **ARM TABLE and mechanics.** All cited lines match `grep -n "leg("` and the D2 lines (P 974-976, U 1152/1153/1157, T 1265/1266/1270, R 1476/1478/1479/1483, K 1712/1713/1723, L 1911-1914, M 2121-2125/2141). Header (lines 1-324) is within 118 columns (first longer lines are 386 and 387, in CON); ASCII only. Run time: still 888 arm R engines, about 1.5 s; hang limit 30 s. Pins: no pin instruction was added (greps unchanged: none); errata: still the waiting RDFAST, SETQ adjacent to the block RDLONG, GETCT without WC; no window.

No MAJOR, MINOR or open NIT remains. **Verdict: READY** (31,871 bytes).
