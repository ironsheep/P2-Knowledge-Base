# Rig review: BV-04b (test-bv-04b-hub-exec.spin2)

BV-04b holds BV-04's hub-execution arms: G (g4 15 getptr-hub-code), Q (g2 1 ret-slow-into-hub) and S (g4 23 self-modifying-hub). The FIFO instructions SD:353-358 forbid in hub execution are not run here (BV-04c holds those, contained). See BV-04a.md for the split.

## Round 1 (2026-12-02): NOT READY

A fresh, read-only reader read the whole program (1,312 lines) and BV-04a.md, compiled a copy (clean; `.bin` 18,923 bytes; `DEBUG records: 1 of 255`; `DEBUG data: 3 of 10748 bytes`; OBJ 9,704; VAR 2,600) and ran nothing on silicon. It decoded the hub-resident code from the `.lst`: `gx_t` (NOP x3, GETPTR, MOV, RET), `gy_t` (`CALL #\$22` to cog `gc_rd`, RET, OR x4, RET), `hq_e` (RDLONG, WAITX, CALL, GETCT, RET) and `st_wr`..`st_ret` (WRLONG, OR, OR, RET). No hub-resident instruction is a FIFO instruction; the RFLONGs of arm G run from cog RAM.

Checks, condensed:

1. **Pins: PASS.**
2. **Pre-registered outcomes, no hint value: PASS, with n4.** `print_predictions()` (:577-586) runs before every arm; the hints' 13..20, 19, 20/24 and 1..30 appear nowhere.
3. **Legs: FAIL (M1, M2).** Arm S passes (+ leg N = 64 past the FIFO depth, SD:3015; - leg a cog MOV, SD:669-673).
4. **D2: PASS, with n6, n8.**
5. **End path and runaway: PASS, with n5.** One `finish()`; one `debug()` caller; about 57 report lines plus up to 40 in arm S; worst case about 0.6 s against 30 s; hub-code addresses checked >= $400 before each arm. No hardware bounds a hub-exec runaway; construction does (every routine ends in RET, balanced stacks, entries inside templates, S writes at `sbuf + 4N` with N <= 64 inside 68 longs, results inside `blk`).
6. **Failure cleanup: PASS.** Only `cogstop(engCog)` (:345).
7. **Document claims: PASS, with n7.** CSV:352 marks GETPTR's hub columns "FIFO IN USE"; SD:353-358 do not list GETPTR; CSV:284, :290, :434 and SD:341, :348, :2999, :3015, :669-673 as quoted.
8. **Header contract: PASS, with n7.** ARM TABLE G 755/756/668, 757, 758; Q 930/854/907, 858; S 1067/1068/1021, 1069, each printed and correct.
9. **PASM2: PASS, with n2, n3.** Entries and returns, block layout, SETQ counts, RES initialisation, arm S arithmetic and arm Q's `_ret_` forms checked.
10. **"Not excluded": FAIL (n9).**

### Findings

- **M1 (MAJOR) arm G: both legs rest on citations that are not about them.** The - leg ("GETPTR, eight NOPs, GETPTR: the two equal, EF-160") cites an INT1/RETI1 state-save entry whose own coverage calls that reading weak ("the FIFO pointer reads the same because no FIFO read lay between"); no document says GETPTR is stable while the FIFO only prefetches. The + leg (GETPTR = B + 12 after three RFLONGs, CSV:352, XF-019) extends XF-019's RFVAR measurement to RFLONG without saying so (BV-04a n2, n12). A chip whose GETPTR moves with prefetch, or counts differently, gives NO VERDICT with a false pedigree. *Fix:* state the + leg as an extension of XF-019; make the - leg's pair a printed measured sub-reading, not a gate, or prove the pointer semantics first.
- **M2 (MAJOR) arm Q: the - leg requires a timing no source states.** X_sep(k) must be one value over k = 0..7 for plain RDLONG and WRLONG (:851-855, header :115-117), on EF-144, which measured the SETQ block form. A single access ending on a fixed slice phase is derived, not documented. A chip whose access end moves by a clock gives NO VERDICT and discards valid raw values. *Fix (reader's):* gate on X_sep(k) - 2 lying inside the + leg's range at every k; print constancy as a sub-reading.
- **n1** Failure paths print "-- held" for legs that never ran (G :755-758, Q :851-854 and :930, S :1067-1069): the BV-04a n13/n14 class. Add `bLost`, set in `start_wait()` on both failure paths.
- **n2** G2's index `i` is ambiguous in the zero tail past C + 24 (`g2_index` returns the first (0, 0) pair). Fill the tail with distinct non-code patterns, or drop `i` when the match falls in the tail.
- **n3** `sbuf` is not aligned though `gbuf` is (:952); a misaligned buffer adds "+1 if crosses hub long" to every fetch and makes the patch an unaligned write. Align `sBase` as `gBase`, and print the address mod 4.
- **n4** G2's class `HUB-CODE` is the hint's reading by name. Use a neutral name such as `HUB-LONGS-AT-C`, with OTHER split if distinguishable.
- **n5** RIG (:157-158) should state the construction bound from check 5; arm Q's WRLONG runs in cog routines called from hub, not from hub code.
- **n6** Header BELOW-RANGE (:131-132, NEW at N = 1 at every k) differs from the code (:1087-1088, `highOld == 0`). Align the header with the code.
- **n7** :39-40 lists EF-150 for arm S, which cites it nowhere; the CSV:250-251 list (:33) omits FBLOCK (CSV:252); :18-19 omits SD:358's XINIT/XZERO/XCONT line.
- **n8** NO-OVERLAP (:885-889) says more than the legs show: a partial overlap smaller than the slice step does not change add(k). Say "no overlap large enough to cross a slice" and name the resolution.
- **n9** "Not excluded" lines: G (start phase not varied, zero tail, one B, one RFLONG pair); Q (FIFO traffic after the hub-to-cog CALL, one scratch address, P range at k = 0 only); S (alignment, one N-step granularity).
- **n10** Q's + leg cites EF-152 and EF-153, which measure `JMP #\` and interrupt/CALLD branches to hub, not `_RET_`; only CSV:434's range supports it. Say so at :112-114 and :930.

### Disposition (arbiter, 2026-12-02)

M1 and M2 confirmed by hand. EF-160's coverage (ledger :2576) is a state-save entry, and the arm Q - leg (:833, :851-855) gates on `n_distinct(@qX, PHASES) == 1` with the header's support being EF-144's block-form slice dependence. Both are the "+ or - leg requires a behaviour no source states" defect class BV-04a round 2 found. All findings are taken. For M2 the reader's suggested gate is one option, not the instruction: the fix must give arm Q a - leg whose expected result rests on a stated source or on construction, and it must not borrow its pass band from the + leg's measured data unless the fix argues why that is not the effect under measurement. Each leg's support goes into the fix report as a table (leg, source, why that source does not depend on the arm's own question).

### Fix note

A design-level fix agent applied M1, M2 and n1-n10 and reported each leg's support:

| Arm | Leg | Rests on | Why it does not depend on the arm's question |
|---|---|---|---|
| G | + | SD:3041; EF-073; CSV:352; SD:1174; XF-019 extended to RFLONG (said so) | cog execution only; no hub code runs |
| G | - | SD:3041, EF-073 for B[0], B[1] after a re-issued RDFAST; construction: B's `$3C00_00xx` matches no template long and no `$F204_xxxx` filler tag, so the G2 matcher finds it at no placement | cog execution; the absence follows from where the data provably came from |
| G | sub-reading | measured: two GETPTRs with no read between, EQUAL / DIFFERENT | not a gate (was the EF-160 - leg) |
| Q | + | CSV:434 `_RET_` hub "+11...18"; EF-152, EF-153 phase dependence extended to `_RET_` (said so) | `_RET_ WAITX`, no access, so no overlap measured |
| Q | - | SD:351 (13 to an aligned hub target); CSV:343 (RET hub 13...20); EF-153 (CALLD to hub 13..20) extended to RET; EF-035 (a GETCT pair adds 2): X_sep(k) - 2 within 13..20 at every k | the sep routine's RET follows GETCT b, after the access, so no overlap can occur; the band comes from documents, not from P |
| S | + / - | SD:3015 / SD:669-673 | unchanged from round 1 |

The constancy of X_sep over k is now a printed sub-reading. 13..20 also appears in the arm Q hint; here it is the - leg's band from SD:351, CSV:343 and EF-153, never an outcome class. Other changes: `bLost` as in BV-04a (cleared per arm and per access in Q); arm G's buffer filled with distinct `CMP j,#j` tags; `sBase` 32-byte aligned and printed with mod 4 and mod 32; G2 classes renamed HUB-LONGS-AT-C | AT-C-BY-PLACEMENT | OTHER; RIG states the construction bound; BELOW-RANGE, register list, NO-OVERLAP wording and "not excluded" lines as the findings asked.

The agent asked two questions, answered by the arbiter: (1) arm G's - leg covers G2's absence reading only, since G1's classes are all values with OTHER as the catch-all and no absence class: accepted, and round 2 judges it. (2) arm Q's + leg stays a gate on the disclosed EF-152/153 extension to `_RET_`: accepted, the BV-04a XF-019 precedent.

**Arbiter's own fix.** The new arm Q control required `@hq_e` to be long-aligned (SD:351's 13 clocks assume an aligned target), but `hq_e` ran in place in the object's DAT, which a `-d` image does not long-align (the round-1 reader decoded it at an unaligned address). The control would have failed every run and arm Q would always be NO VERDICT. `hq_e` (five longs, no relative branch: RDLONG, WAITX, CALL D, GETCT, RET) is now copied once by cog 0 to a 32-byte-aligned start in a new `qbuf`; the engine is handed `qBase`; the address and its mod 32 are printed; the control and the header (arm Q block, controls, RIG construction bound, DAT comment) say so.

After all edits: 1,436 lines; `.bin` 20,631 bytes; `DEBUG records: 1 of 255`; `DEBUG data: 3 of 10748 bytes`; one `debug()`; ASCII; header within 118 columns; ARM TABLE renumbered and every cited line printed: G 864/865/757, 866, 867; Q 1049/971/1026, 996; S 1186/1187/1140, 1188.

## Round 2 (2026-12-02): READY

A fresh reader read the history and the whole program (1,436 lines), compiled a copy (clean; 20,631 bytes; `DEBUG records: 1 of 255`; `DEBUG data: 3 of 10748 bytes`; OBJ 11,412; VAR 2,696) and decoded the hub-resident code by hand: `hq_e` is exactly five longs ($C8..$DB) with no relative branch, so the `qbuf` copy runs the same; `gt_tag` is `$F204_0000`, CMP D,#S with no flag written, distinct for every j <= 71. Nothing ran on silicon.

- **Round 1:** M1, M2 and n1-n10 all fixed.
- **Leg support re-checked row by row against the sources.** Arm Q's - band 13..20 is sourced (SD:351 at least 13 to an aligned target; CSV:343 RET hub column 13...20; EF-153 CALLD 13..20, extended to RET) and used only as a leg band; X_sep = GETCT b (2, EF-035) + RET cost, the same accounting EF-153 uses. Arm G's single - leg is adequate: G1's classes are all values with no absence reading, G2 holds the only absence reading and the - leg covers it.
- **Checks:** pins none; pre-registration with no hint value; no leg is the measured effect and every named outcome is reachable; D2 for each absence; one end path; `qbuf` bound (13 longs, 5 used from the aligned start); cleanup only `cogstop(engCog)`; document claims as quoted; header contract and ARM TABLE correct; engine layouts, call balance and `_ret_` forms traced.
- **n1 (wording):** :17-22 says the program runs no instruction barred in hub execution; G2 runs RFLONG from cog RAM while the FIFO serves hub code, which is G2's own question and not settled by SD:353-358. Say "executed from hub RAM", and name it in G's "not excluded".
- **n2 (wording):** :35-37 omits SD:5336, the encoding list, where GETPTR also appears without description.

### Disposition (arbiter, 2026-12-02)

READY accepted. n1 and n2 taken by hand as written; for n1 the "not excluded" line says a cog that hangs there is stopped at 100 ms and the arm is then NO VERDICT. After them: 1,441 lines; `.bin` 20,631 bytes; one `debug()`; ASCII; header within 118 columns; ARM TABLE renumbered (+5) and every cited line printed: G 869/870/762, 871, 872; Q 1054/976/1031, 1001; S 1191/1192/1145, 1193. Hang limit 30 s (worst case about 1.7 s).
