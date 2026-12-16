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
