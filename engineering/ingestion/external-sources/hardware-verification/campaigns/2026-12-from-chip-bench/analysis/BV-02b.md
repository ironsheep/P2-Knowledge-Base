# BV-02-b lut-end (VO-J-107): first-reader analysis (2026-12-15)

First reader. Method (AUTHORITATIVE-SOURCES §1.5.3, plan §6): log integrity first (this program ran last because the arm may run into hub execution), then every leg and control from the raw values, then the verdict re-derived with the program's rule (S:477-509, S:569-583) and compared with the printed VERDICT line. The VERDICT line was in view when I read the log, so independence is in the arithmetic, not in order of reading.

Log (cited `L<n>`): `.../campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-160426.log` (78 lines).
Program (cited `S<n>`): `.../tests/test-bv-02b-lut-end.spin2` (706 lines). Last commit touching it `19258cef2`; `git status` on `tests/` is clean, so HEAD is the version run.
Script: `/tmp/claude-1000/s/525132025012/scratchpad/a1/rederive.py` (line count only). The rest is hand arithmetic from printed integers.

## 0. Run, binary, log integrity

| Item | Value |
|---|---|
| Run | Group A, 2026-12-15 16:04:26, headless runner (10 s limit, L5), PropPlug `P6yh4spg`, `pnut-term-ts` v1.1.4, `pnut-ts` v1.55.13; bare board, Rev C, N = 1 (dispatch, not the log) |
| Binary | `build/test-bv-02b-lut-end.bin`, 12,959 bytes (`run-summary.md:176`); no hash in the log; not rebuilt |
| Download, end | download completed (L18); `=== END ===` L74, runner detection L75; exit 0, END found (`run-summary.md:205`); the 10 s hang limit was not reached |

**Log integrity (checked with particular care: the arm can disturb hub or cog 0).** Report from the title line L21 to the VERDICT line L72: 72 - 21 + 1 = **52 lines**. Closing line L73 `--- end of report: 52 lines above ---`: present, whole, N = 52 (script: 52 against 52). END present at L74, after the closing line, 0.1 s later (L73 16:04:27.898, L74 .994). The header's expected "52 report lines" equals the printed count; no run added a "cog 0 stopped it" line (every engine reported). Timestamps rise without repeats. **Not LOG TAIL LOST.** No sign of hub or cog-0 disturbance in the 21 engine runs: every line of the report is intact and the run ended by its own `finish()`.

## 1. Legs and control, from the raw rows (runs 1-3 identical)

Row format: `reported / kind / IRET1 / reach / PB / mark`. Kind numbers are the program's `KH_*` constants (S:173): 1 LAND000, 2 LAND200, 3 NORMAL, 4 ISR, 5 TRAP.

| Row | Raw (L30-L43, same in runs 2 and 3) | Leg requires | Held |
|---|---|---|---|
| + JMP $000 | 1 / 1 / `$0` / 1 / PB `$1` / 1 | path reach 1, mark, kind LAND000, PB `$001` | yes |
| + JMP $200 | 1 / 2 / `$0` / 1 / PB `$201` / 1 | kind LAND200, PB `$201` | yes |
| + JMP $ (the fill's self-jump at $3FF) | 1 / 4 / `$3FF` / 1 / 0 / 1 | kind ISR, IRET1 `$3FF` | yes |
| + JMP cog-loop | 1 / 4 / `$32` / 1 / 0 / 1 | kind ISR, IRET1 = `vh_cloop`'s cog address | yes |
| + JMP hub-loop | 1 / 4 / `$18EC` / 1 / 0 / 1 | kind ISR, IRET1 >= `$400` | yes |
| - JMP cog routine, INT1 off | 1 / 3 / `$0` / 1 / PB `$0` / 1 | kind NORMAL, PB 0 | yes |
| control (arm run) | reported 1 (mark 1) | reported or mark | yes |

All six legs and the control held in all three runs (18 leg lines and 3 control lines "held", L31-L71; no FAILED). The rig saw each landing kind it can see: a cog `$000` entry, a LUT `$200` entry, a caught LUT loop, a caught cog loop, a caught hub-exec loop, and a plain cog routine with no entry trace.

## 2. The arm, re-derived

**Raw (runs 1-3 identical):** `reported 1 kind 5 IRET1 $0000_0000 reach 3 PB $0000_0000 mark 1` (L42, L56, L70).
- `reach 3`: the arm's `$3FF` MOV ran, and `mark 1`: the `$3FE` hub write landed. So the cog executed the whole LUT path up to and including `$3FF`.
- `kind 5` = KH_TRAP: the engine's `vh_trap` routine ran (S:659-661). The 8-level stack was filled with `vh_trap` (S:640-641), so a RET, or a long whose top nibble is 0 (a `_RET_` condition, which returns by popping the stack, CSV:434), executed without a CALL lands there.
- `IRET1 0`: the ISR never recorded (INT1 on CT1 was armed 100 clocks after the stamp); `PB 0`: neither the cog `$000` CALLD nor the LUT `$200` CALLD executed.

**Class by the program's rule (S:490-509).** The engine reported, reach is 3, the mark landed; kind is not LAND000 (1), not LAND200 (2), not ISR (4): the final `else` gives **OTHER** (class 6) in every run. S:572-580: not all runs "mixed", class 6 prints `OTHER - INCONCLUSIVE (raw above)`. **Re-derived: OTHER = INCONCLUSIVE. Printed (L72): `OTHER - INCONCLUSIVE (raw above)`. Agrees.** Not VOID (every leg and the control held).

## 3. What the result is, and is not

- It **matches the pre-registered catch-all OTHER** (header: "any other report reads OTHER"; "not excluded ... a landing ... reads OTHER when it reaches vh_trap or a report routine without its CALLD trace"). It matches none of the named outcomes (WRAP-TO-000, TO-LUT-200, IN-LUT, IN-COG, PAST-3FF, NO-REPORT). **Recorded as such, not fitted.** The header's explanation of OTHER names landings in the engine's own cog longs or the cog RAM past its image (EF-217); it does not name a hub-execution route that returns through the stack. The log cannot say which route was taken, so I do not say it was the named one.
- What the raw does show, 3 of 3 runs: after `$3FF` the next executed long(s) returned through the hardware stack within the 100-clock catcher (so within about 66 clocks of `$3FF`, S:113-115; a longer path would have been caught by INT1 as IN-COG, IN-LUT or PAST-3FF); and the path did **not** go through cog `$000` or LUT `$200` (PB stayed 0, while the legs' same CALLDs set PB to `$1` and `$201`), and did not stay in a loop the ISR could catch. Whether it fetched from cog, LUT or hub is not determined.
- The program's own risk did not appear: no hub write damage to cog 0's report path, no lost tail, no hang, in three runs.
- The question VO-J-107 asks (wrap, hub at `$400`, or something else) stays **open**: the arm's disposition is INCONCLUSIVE, not a reading.

## 4. Alternative paths the legs do not exclude (for any redesign)

1. The TRAP can be reached from cog RAM past the engine's image (EF-217 fills it with hub bytes that follow the image), from LUT longs the fill or the `$200`..`$3FF` writes left, or from hub execution at `$400` and on; the legs excluded only the `$000` and `$200` routes by PB.
2. A `_RET_` is any long with EEEE = 0000 other than the all-zero long, which is `NOP` (`silicon-doc-text.txt:5435`, "NOP = $00000000"; instruction CSV row 25), as this program's own legs show: the `NOP` at LUT `$3FD` ran and the `$3FE` mark still landed. A zero-filled area on the path does not produce this class; any other EEEE = 0000 long there would. *(Corrected 2026-12-16: this item said a zero long executes as `_RET_`.)*
3. INT1 was armed; an ISR held off by garbage (STALLI, REP, a wait) would also not record, but here the cog reached `vh_trap` and reported, so a blocked ISR is not what prevented the record (the TRAP was reached before the CT1 target, or with the ISR still pending behind `vh_trap`'s STALLI; the log does not say which).

## 5. Summary table

| Arm | Verdict (re-derived) | Printed agrees | VOID | VO / hint row |
|---|---|---|---|---|
| H lut-end | OTHER - INCONCLUSIVE (kind 5 TRAP in 3 of 3 runs; reach 3, mark 1, PB 0, IRET1 0) | yes | no | VO-J-107 (g4 9) |

## 6. Results that match no pre-registered outcome

The arm's result is the catch-all OTHER (section 3). Its raw content (kind 5, a stack return, no `$000` or `$200` entry) is not any named outcome and is not fitted to one. The printed row shows only the number 5; its name (TRAP) comes from the source constants, S:173.

## 7. EF candidates

None at the registered strength: the pre-registered disposition is INCONCLUSIVE and VO-J-107 stays open. A narrower claim exists in principle ("3 of 3 runs, execution after a LUT `$3FF` MOV reached a stack return within about 66 clocks without passing through cog `$000` or LUT `$200`"), but it is mostly an absence measured in one configuration (§1.5.5: a negative measured once is not a property) and does not say what executed; I recommend the arbiter decide that, not take it as a candidate by default.

## 8. Not checked, unsure

- Hub, cog and LUT contents on the path were not examined. I looked at the container's copy of the binary read-only (`bench/build/test-bv-02b-lut-end.bin`; the tie to the run is its name only): its first long at hub `$400` is `$FD9F_FFB0` (a relative JMP, not a stack-return long). That does not explain kind 5 and I traced nothing further; I make no claim from it.
- The binary hash (none in the log; no rebuild). Operator facts (board, Rev C, bare) are from the dispatch.
- Whether INT1 was pending behind `vh_trap`'s STALLI at the report (section 4.3) is not in the log.
- Process: no project gate run, nothing built; this file written (plus the scratchpad script); no register, ledger, YAML, source, log or binary touched; nothing staged or committed.
