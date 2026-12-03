# Rig review: BV-04c (test-bv-04c-hub-fifo-ops.spin2)

BV-04c holds BV-04's FIFO instructions executed from hub RAM, which the Silicon Doc bars in hub execution (SD:353-358): arm R (g2 10, RFBYTE/RFWORD/RFLONG/RFVAR), arm D (the RDFAST part of g4 15) and arm W (g2 18, WFBYTE/WFWORD/WFLONG). The arms run lowest risk first (R reads, D redirects the FIFO, W may write). Containment: cog 0 copies the hub code to a 32-byte-aligned buffer E; the op sits at E+4, followed by trace longs (OR with no flag written) and cancelled longs (C = Z = 0, every top-byte condition false); INT1 on CT1 400 clocks after a stamp records IRET1 in a cog-RAM ISR; cog 0 stops a non-reporter at 100 ms; counted checkpoint lines precede arms D and W.

Design-time leg support (from the design report):

| Leg / control | Rests on | Why it does not depend on the arm's question |
|---|---|---|
| + JMP D to zone A trace 3: GAP (all arms) | CSV:341; SD:341 | a plain hub JMP in the op slot; no FIFO instruction from hub |
| + JMP D to trace 3 + 1 byte: NOT-LONG-ALIGNED (all arms) | SD:351; EF-198; SD:2359, CSV:181; extends EF-159 (disclosed) | a JMP, measured by EF-198 |
| + JMP D to S: MOVED-TO-S (arm D) | CSV:341 | a plain JMP |
| - NOP in the op slot: IN-ORDER (all arms) | CSV:25; SD:341; construction | no FIFO instruction runs |
| + cog RDFAST at E+40, each RF: AT-j, j = 36 (R) | SD:3041, :3055, CSV:274-277; EF-073 (RFVAR extended, disclosed) | cog RAM, which SD:3013 allows |
| - cog RDFAST at B, each RF: NOT-IN-REGION (R) | construction: no B byte in the buffer or templates (checked at run time) | byte values only |
| + cog WRFAST at E+44, op, RDFAST: WRITTEN-AT-j, j = 40 (W) | SD:3112-3118; SD:3041 | cog RAM |
| controls: E >= $400, aligned; VAR below E, canary after, stack past; no V/$5A/B byte in templates or buffer; a report or hub mark per op | run-time checks; SD:341 | layout and reach only |

## Round 1 (2026-12-02): NOT READY

A fresh, read-only reader read the whole program (1,542 lines), BV-04a.md, BV-04b.md and BV-02-b.md, the hint items and rows, SD :282-288, :338-358, :866-868, :2270-2302, :2340-2362, :3010-3125, the CSV rows 25, 181, 250, 274-281, 341, 440-478, and EF-057, 073, 149, 150, 153, 154, 157, 159, 160, 198, 217. It compiled a copy (clean; `.bin` 19,955 bytes; OBJ 10,736; VAR 6,000; `DEBUG records: 1 of 255`; `DEBUG data: 3 of 10748 bytes`) and decoded the template longs and trace encoding from the `.lst`. Nothing ran on silicon.

Checks, condensed:

1. **Pins: PASS.**
2. **Pre-registration, no hint value: PASS (n7).**
3. **Legs: FAIL (M1, M2).** The stream legs use JMP or NOP in the op slot, never a FIFO instruction. The R value legs' data bytes each occur once in the built buffer and collide with no trace byte; no B byte is present.
4. **D2: PASS (n3, n5).** GAP and NOT-LONG-ALIGNED are reachable only from IRET1 >= E+40 (earlier is EARLY, INCONCLUSIVE); UNCHANGED needs `nPast == RUNS`; NO-CHANGE needs `nMark == RUNS`.
5. **End path and containment: PASS for the bound (M2 for the end path; n3, n6, n8).** About 123 report lines; worst case about 6 s against 30 s. **Containment re-derived:** the OR trace is `$F5_46_(20|40)_(C0+k)`, no flag written; with C = Z = 0 conditions 2, 4, 6, 8, A, C, E are false (CSV:440-478); every non-long-aligned decode window has a cancelled top byte, across every boundary; V's bytes are also cancelled; so after the op no write, branch or flag change is possible. The PC advances at most 2 bytes a clock (SD:286, EF-150); INT1 is due 400 clocks after the stamp, about E+750; zone A is 1,284 bytes and zone L plus tail 1,328, margins 242 and 264 clocks. SD:2349-2354 block INT1 only for executing ALTx, SETQ, AUGx, REP, STALLI and WAITx, none of which can execute here; an RF or RDFAST stall writes nothing and cog 0 stops it. The WF bound is the FIFO's own address inside the buffer; any other address is honestly "not bounded". Arm order R, D, W is right; the checkpoints are counted and pre-registered.
6. **Failure cleanup: PASS.**
7. **Document claims: FAIL (n4).** All other SD, CSV and EF cites correct; no ledger entry measures RF, WF or RDFAST executed from hub.
8. **Header contract: PASS.** ARM TABLE lines all match.
9. **PASM2 and Spin2: PASS (n6).** Template longs decoded (all absolute cog registers, none position-dependent); `x_build`, the ISR (`setint1 #1`, `addct1`, IRET1 captured first), the safety nets, result layout and SETQ counts traced. The four `bOk := leg(...)` sites are each the first assignment to a fresh local.
10. **"Not excluded": PASS (n8).**

### Findings

- **M1 (MAJOR) arm W: the + leg gates on exact partial-long write behaviour no source states.** WC_AT needs exactly `width` changed bytes equal to V's low bytes (`w_read`, :718-746; gate `wCls == WC_AT and wJ == W_POS - 4`), so a byte or word tail must be flushed alone. SD:3118 and SD:3041 do not say a flushed partial long writes only the pending bytes; CSV:279-281 state lanes and widths but are not cited. A flush that also writes the rest of the long reads OTHER-CHANGE and arm W is NO VERDICT on a behaviour that is not its question. *Fix:* gate on V's low `width` bytes at E+44 in order with the canary intact; print the changed-byte count and first offset as a measured sub-reading; cite CSV:279-281.
- **M2 (MAJOR) arm W: a hub-run NO-CHANGE can be made by the rig's end path.** The + leg commits its write with the blocking `rdfast #0,vx_ent` at `x_wdone` (:1487, "waits for the WRFAST to finish", SD:3041), then `waitx`. The hub run reaches `x_isr`/`x_out` (:1490-1506), which only waits `X_SETTLE` and stops. SD:3120's `WAITX #20` covers a cog writing via WRFAST before COGSTOP, not a partial long left by a WF executed from hub. A WFBYTE or WFWORD whose partial long needs a following FIFO op to commit would read NO-CHANGE with D2 satisfied, and the KB would serve "WFxxxx from hub writes nothing". *Fix:* give the ISR path the same flush as the + leg before the report (it runs after the experiment), or add a + leg whose end path is the hub run's; say in the header what the end path commits.
- **n1** Arm D's FETCHED-FROM-S (:148-150, :621-625) has no leg of its own and its wording infers a mechanism. Say its two halves are each read by a leg, and print the zone A mask beside it.
- **n2** The NOT-LONG-ALIGNED + leg gates all three arms on the disclosed EF-159 extension; name it in the leg line (:1071) and consider scoping its failure to the stream class only.
- **n3** The W NO-CHANGE gate (:1341) counts only `nMark`; gate it with `nPast == RUNS` as :1317 does, so the op at E+4 provably ran.
- **n4** :202-203 says no document gives a CT1 latency; EF-154 (accepted) measured INT1 on CT-passed-CT1 reaching a cog ISR 8 or 9 clocks after its target with main in hub. Cite it in REGISTERS and RIG.
- **n5** NO-CHANGE's verdict text (:1344) should also print "a write that lands later than the report" (header :175).
- **n6** `bLost` is global, so legs that held print "not run" when a later engine fails; text only.
- **n7** NOT-LONG-ALIGNED and MOVED-TO-S are neutral names beside equals; acceptable.
- **n8** "Not excluded": the hub-run write path's end (if M2 is not fixed); runaway garbage can also start or stop cogs (including cog 0) and change DIRs and OUTs (BV-02-b); the NOP stream leg does not read the RF destination, so reading `vx_x == $5A5A_5A5A` there would give UNCHANGED a known-absent leg.

### Disposition (arbiter, 2026-12-02)

M2 confirmed by hand: `x_wdone` (:1487) flushes with a blocking RDFAST, while `x_isr` falls into `x_out` (:1490-1506) with only `waitx #X_SETTLE`. M1 confirmed: `w_read` classes WC_AT only when exactly `width` bytes changed. Both are the "leg requires a behaviour no source states" class, and M2 is worse: the + leg and the measured run end differently, so the leg cannot vouch for the run's NO-CHANGE. All findings are taken. For M2, fix (a) is chosen: the ISR path runs the same blocking flush as the + leg before it reports, for every arm (after the experiment, so it cannot change it), and the header says the end path commits any pending FIFO write that way. For n8 (iii) the NOP leg reads the RF destination. For n6, `bLost` is applied as in BV-04a (text only, reset per arm and per op, held legs printed before later engines run where the flow allows).

### Fix note

A design-level fix agent applied M1, M2 (fix (a)) and n1-n8 (n7 needed no change). Main changes:

- **One end path for every run** (`x_end`): write the record with kind + `KX_PEND`, blocking `rdfast #0,vx_ent`, `waitx #X_SETTLE`, write the record again with the plain kind, done flag last. Cog legs, the ISR, a landing at cog $000 and the stack trap all end this way, so the W + leg ends exactly as a hub run does. The RDFAST runs after IRET1, the traces and `vx_x` are fixed and only reads inside E; if it stalls, cog 0 stops the cog and the earlier record reads **FLUSH-STALL** (new, pre-registered), excluded from `nPast`, so it cannot satisfy a D2.
- **M1:** WRITTEN-AT-j now means V's low bytes of the op's width lie in order at exactly one offset; the + leg needs them at E+44 with the canary intact; the changed-byte count and first offset are a printed sub-reading; CSV:279-281 cited.
- **n2:** the NOT-LONG-ALIGNED leg sets `bUnalOk` outside `bOk`; its failure withholds only the R and W stream readings (arm D, which reads only the stream, still gates on it).
- **n3:** NO-CHANGE needs `nMark == RUNS` and `nPast == RUNS`. **n4:** EF-154 cited; 400 clocks is noted as beyond its 16..23-clock coverage. **n8:** the NOP leg also requires the RF destination still `$5A5A_5A5A`; RIG's unbounded list adds starting or stopping any cog and driving pins.
- **Deviation accepted by the arbiter:** the engine grew, moved two registers and gave the template longs bytes $A1 and $A6, which are data bytes (an RFBYTE could then read AMBIGUOUS). The engine's operand registers now sit at fixed cog $002..$008 behind `jmp #x_start`, so template bytes no longer depend on code size. Final templates: mark `$FC64_0705`, NOP 0, JMP `$FD60_0E2C`, RF `$FD60_0C10..13`, RDFAST `$FC78_0007`, WF `$FD60_1015..17`; none is a data, trace, pad, V, $5A or B byte, and a decode window after the op still has a cancelled top byte.

Updated leg support: the W + leg rests on SD:3112-3118, CSV:279-281 and SD:3041, ends on the hub run's own end path and is judged only on V's bytes; the NOP - leg additionally reads the RF destination (construction); the others as at design time.

Arbiter's check: 1,636 lines; `.bin` 21,271 bytes; `DEBUG records: 1 of 255`; `DEBUG data: 3 of 10748 bytes`; one `debug()`; ASCII; header (:1-271) within 118 columns; ARM TABLE lines printed and correct: stream legs 1129, 1131, 1134 (D), 1136; R 1187/1190; W 1226; controls 1072-1074, 1315.

## Round 2 (2026-12-02): READY

A fresh reader read the history and the whole program (1,636 lines), compiled a copy (clean; 21,271 bytes; `DEBUG records: 1 of 255`; `DEBUG data: 3 of 10748 bytes`) and decoded the new template longs from the `.lst` (mark `$FC64_0705` = WRLONG `vx_mk`, `ptra[5]`; JMP `$FD60_0E2C` D = `vx_jt`; RF `$FD60_0C10..13` D = `vx_x`; RDFAST `$FC78_0007`; WF `$FD60_1015..17` D = `vx_v`; traces `$F546_20C0`/`$F546_40C8` + (k<<9) + k), none colliding with a data, trace, pad, V, $5A or B byte. Nothing ran on silicon.

- **Round 1:** M1, M2, n1-n6 and n8 fixed; n7 needed no change.
- **Containment re-derived with the new templates:** windows at E+5..E+7 end on trace 0's $C0, $20, $46, all cancelled; after the op only traces and cancelled longs run; the end-path RDFAST cannot alter the recorded values (IRET1, `vx_x` and the traces are fixed on ISR entry; RDFAST writes no hub), every end-path write lands in `blk` (index <= 32 of 33), a stall reads FLUSH-STALL; INT1 margins 242 and 264 clocks.
- **Checks:** every outcome reachable (WRITTEN-AT-j, NO-CHANGE, OTHER-CHANGE, FLUSH-STALL, UNCHANGED, FETCHED-FROM-S, MOVED-TO-S, GAP, NOT-LONG-ALIGNED, IN-ORDER traced to code); FLUSH-STALL excluded from `nPast`; entry at $000 falls to `jmp #x_start` at $001 with `vx_arm` 0; `x_end`/`x_rec` sequencing and SETQ counts right; `w_read`/`w_vat` bounds inside the buffer; about 128 report lines; worst case under 4 s.
- **n9:** the NOT-LONG-ALIGNED + leg is one pass/fail over several failures; a nonzero trace mask there means an unaligned decode window executed, i.e. the containment failed, yet arms R and W would go on and print their readings as standing. Split the containment part into `bOk`.
- **n10:** for WFBYTE/WFWORD the W + leg also rests on the blocking RDFAST committing a part-filled long, which no source states; say so, and that its failure voids WFLONG's verdict too.
- **n11:** "the first long tests a flag" is a register (`vx_arm`); say what landings at $001 (restart, loop, NO-REPORT) and $002..$008 (data registers run as code) do.

### Disposition (arbiter, 2026-12-02)

READY accepted, and n9-n11 taken by hand. n9 changes the gating, so the delta goes to a short round-3 read before it stands.

- **n9:** `s_leg` now also returns `bMaskOk` (expected zone A and zone L masks in every run). After the NOT-LONG-ALIGNED leg, a new control `bOk &= leg(bMaskOk, "control: in the same runs no zone A or zone L trace ran from the unaligned target ...")` folds the containment into `bOk`; `bUnalOk` keeps only the class and IRET1 mod 4. POSSIBLE OUTCOMES says the exception holds only when that control held.
- **n10:** the W + legs header block and a printed line under the + leg say the part-filled-long assumption and that its failure voids all three ops' verdicts. (The leg's own `string()` would have passed pnut-ts's 254-byte limit, so the note is a separate `say()`.)
- **n11:** RIG names `vx_arm` and the landings at $001 and $002..$008.

After the edits: 1,648 lines; `.bin` 21,567 bytes; `DEBUG records: 1 of 255`; `DEBUG data: 3 of 10748 bytes`; one `debug()`; ASCII; header within 118 columns; report estimate about 132; ARM TABLE renumbered and every cited line printed: stream + 1139, 1141 (D also 1145), - 1147; R 1198/1201; W 1237; controls 1081-1083, 1142, 1327.

## Round 3, delta (2026-12-02): READY

A fresh reader read the history and every site of the n9-n11 edits (`s_leg`, `s_legs`, `x_ctl`, `leg`/`leg_end`, `s_verdict`, `arm_r`/`arm_d`/`arm_w`, the engine DAT, the header's NO VERDICT entry, arm W block and RIG landings), compiled a copy (clean; 21,567 bytes; one DEBUG record, 3 bytes) and ran nothing.

- **n9: PASS.** `bHeld := bMaskOk := TRUE` at every `s_leg` entry, folded per run, read straight after the NOT-LONG-ALIGNED leg; with no run made `leg()` prints "not run" and returns FALSE; a nonzero mask reaches each arm's NO VERDICT branch; a class or mod-4 failure alone sets only `bUnalOk`, and the R and W stream readings alone are withheld; arm D folds `bUnalOk` into `bOk`; the scoping is pre-registered.
- **n10, n11: PASS.** SD:3041 and SD:3120 are silent on a partial long; one `bPos` covers all three WF ops, so the "WFLONG included" text is true. `vx_arm` gates the $000 landing; $001 holds `jmp #x_start`, whose re-armed CT1 never fires within the restart loop, so NO-REPORT with the mark landed; $002..$008 are data registers.
- **Nothing else changed:** ARM TABLE lines all printed and correct; one `debug()`; ASCII; header within 118 columns; no `string()` over 254 bytes; about 132 report lines; worst case about 6 s against 30 s.
- **n12 (optional):** the printed summary of the exception (:1070) omits the no-trace control. **n13 (note):** a silicon surprise in the mask control reads as NO VERDICT, as intended.

### Disposition (arbiter, 2026-12-02)

READY accepted. n12 taken: the printed line now reads "with its no-trace control held". Text only; line count unchanged at 1,648; `.bin` 21,599 bytes; no ARM TABLE line moves. Hang limit 30 s.
