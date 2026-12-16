# BV-04b hub-exec: first-reader analysis (2026-12-15)

First reader. Method (AUTHORITATIVE-SOURCES §1.5.3, plan §6): the log's integrity first; then, per arm, the legs and controls from the raw values the program prints, the verdict re-derived from those raw values with the program's own rules, and only then compared with the printed VERDICT line. I read the whole log and the whole source (header, helpers, every verdict routine, every engine and template) before deriving. Every number below was produced by `bv04_rederive.py` or `integrity.py` (scratchpad `a2/`, named under CLAIMS in the report) or is a printed integer cited by line.

Log (cited `L<n>`): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-160307.log` (86 lines in the file).
Program (cited `S<n>`): `.../campaigns/2026-12-from-chip-bench/tests/test-bv-04b-hub-exec.spin2` (1,443 lines). Unchanged since `19258cef`: `git diff --stat 19258cef HEAD` over `tests/` lists only the BV-15 source; `git status --short` over `tests/` is empty.
Registers: VO-J-116 (arm G; BV-04c arm D also answers it), -123 (Q), -124 (S), all OPEN (`VERIFICATION-OPPORTUNITIES.md:169, :176, :177`). Hints are named only as registry rows; no hint's number is cited here, as agreement or otherwise.

## 0. Binary, board, run, log integrity

| Item | Value |
|---|---|
| Run | Group A, bare board, nothing attached, headless runner 2026-12-15 16:03:07 (L1, L8-L12); `pnut-term-ts` v1.1.4 (L2); `pnut-ts` v1.55.13 (`run-summary.md:144`); PropPlug `P6yh4spg` (L10) |
| Binary | `build/test-bv-04b-hub-exec.bin`, 20,631 bytes (`run-summary.md:164`). Container file `bench/build/test-bv-04b-hub-exec.bin`: 20,631 bytes, mtime 2026-12-15 16:02, SHA-256 `fd4d1ab48a850d9df4238a9ea6937bc5e76f9e5aad2bf6d8cbfe28b805c03aee`. The log carries no hash; the tie is name, size and mtime. I did not rebuild it. |
| Board | P2 Edge/Eval, Rev C silicon, N = 1, 200 MHz from the 20 MHz crystal: from the dispatch, not from the log |
| Download and end | download completed (L18); `=== END ===` at L82 (L83 the runner's detection); exit 0, END found, PASS (`run-summary.md:184`) |

### 0.1 Log integrity (S:73-S:76)

`integrity.py`: title line `=== BV-04b ...` L21; closing line `--- end of report: 60 lines above ---` L81, present and whole; `=== END ===` L82 directly after. Report lines L21 to L80 inclusive: 60. N = 60 equals the count. No blank or un-timestamped line inside the report; no timestamp decreases; no `[CUT]`; no `FAILED` and no `NO VERDICT -` line. **Not LOG TAIL LOST.** The program's estimate was "about 62 report lines" (S:233). Arm S printed run 1's one-line row and no M or X detail rows (there were none), so none of the "up to 102" lines.

## 1. Summary

| Arm | Verdict (re-derived) | Printed verdict agrees | VOID | VO / hint row |
|---|---|---|---|---|
| G1 | FIXED-OFFSET: GETPTR executed as hub code returns its own address + 4 (d = 4 in all 32 cells: 8 placements x 4 entries) | yes | no | VO-J-116 (hint g4 15) |
| G2 | HUB-LONGS-AT-C, i = 2 (v0, v1 = the hub longs at C + 8, C + 12 at all 8 placements) | yes | no | VO-J-116 |
| G sub-reading | EQUAL (cog GETPTR - B = 0 after RDFAST and 0 eight NOPs later) | yes (printed, not a gate) | no | VO-J-116 |
| Q, RDLONG | NO-OVERLAP (the return added 14 clocks at every k; P range 11..18) | yes | no | VO-J-123 (hint g2 1) |
| Q, WRLONG | NO-OVERLAP (12 at every k) | yes | no | VO-J-123 |
| S | STEP: old instruction for N <= 20, new from N = 21 (row OOOOOOOOOOOOOOOOOOOONNNNNNNNNNNNNNNNNNNN) | yes | no | VO-J-124 (hint g4 23) |

Every re-derived verdict equals the printed one. No arm is VOID, NO VERDICT or INCONCLUSIVE. Outside-class results: section 8.

## 2. Arm G, g4-15 (VO-J-116)

**Inputs read.** L32-L54; code S:677-S:903, templates S:1240-S:1264, engine S:1271-S:1329.

**Raw values** (`bv04_rederive.py`).
- Hub code buffer $0000_45C0; B at 17772 = $0000_456C (L32). Control "buffer at $400 or above": held (L33).
- + leg (cog RDFAST B, three RFLONGs, last run): GETPTR - B 12, raw $0000_4578 (L34); the program checks longs 0, 1, 2 and B + 12 every run. Held (L49).
- - leg (cog RDFAST B, two RFLONGs, last run): v0 $3C00_0000, v1 $3C00_0001 (L35); matched against the G2 template at placements 0..7 and found at none. Held (L50). This leg is true by construction (B's longs, $3C00_0000 + i, equal no template or tag long, S:109-S:112); it shows the reader sees B's longs as absent from the code, not more.
- Sub-reading (not a gate): GETPTR - B 0 after RDFAST, before any FIFO read, and 0 eight NOPs later, raw $0000_456C both, EQUAL in every run (L36).
- G1 (L37-L40), run 1, d = GETPTR - A at placements 0..7, per entry (0, 1, 2, 3 NOPs before the GETPTR): 4 4 4 4 4 4 4 4 in each of the four entries; cog GETPTR after the return - A: 16 in all 32 cells.
- G2 (L41-L48), run 1: at each placement 0..7, v0 $F544_6601, v1 $F544_6602, i 2; GETPTR - C before 8, after 16.
- Controls: G1 every run reached the MOV after its GETPTR; G2 every run ran the cog routine and returned through the RET at C + 4 (marker 0): held (L51, L52).

**Re-derivation.** G1: one value, 4, over the 32 cells: FIXED-OFFSET, d = 4. The program also requires every cell the same in runs 2 and 3 (bRep1), else INCONCLUSIVE (S:879); printed run 1. G2: v0, v1 are the two ORs at C + 8 and C + 12 of the template (S:1250-S:1251: "run only if the RET at C + 4 is passed"), i = 2 at all eight placements: HUB-LONGS-AT-C, i = 2. **Both agree with the printed verdicts** (L53, L54).

**Alternative paths.** G1's header caveat (a GETPTR in hub code that reads something unrelated to the fetch would print OTHER) is excluded by the constant 4 over placements and entries. G2's RFLONG ran in cog RAM, called from hub code, while the FIFO served the hub stream: whether that counts as "during hub execution" is what the arm asks (S:21-S:23); the barred list (SD:353-358) does not settle it, and the arm shows only that the RFLONG read the instruction stream. One RFLONG pair; one tag pattern; the cog's start phase is not varied (placements vary the slice).

**Observation outside the registered classes (derived from printed values).** The cog-side GETPTR after leaving hub code reads the address of the leaving branch + 8: G1's RET is the template's long 5, A + 8, and the cog GETPTR after it is A + 16; G2's cog-routine GETPTR is the CALL's address + 8 (8 past C). Not pre-registered; printed values only.

## 3. Arm Q, g2-1 (VO-J-123)

**Inputs read.** L56-L70; code S:908-S:1063, engine S:1335-S:1373, routine S:1255-S:1259.

**Raw values** (`bv04_rederive.py`).
- hq_e copied to $0000_4840, mod 32 = 0 (L57); control "at $400 or above and long-aligned": held (L58).
- + leg, `_RET_ WAITX w`, w = 0..7, last run: P(w) = t1 - a - 4 - w: 18 17 16 15 14 13 12 11, range over every run 11..18 (L59): eight distinct values, each of CSV:434's "+11...18" once. Held (L60).
- RDLONG, run 1, k = 0..7: R' = b - a 16 15 14 13 12 11 18 17; X_sep = t1 - b 22 x 8; add(k) 14 x 8 (L61). X_sep took 1 value over k (L62, sub-reading). - leg (X_sep - 2 in 13..20 at every k, every run): 20, held (L63). D2: R' took 8 values over k (L64).
- WRLONG, run 1: R' 10 9 8 7 6 5 12 11; X_sep 20 x 8; add(k) 12 x 8 (L66); 1 value (L67); - leg X_sep - 2 = 18, held (L68); D2 8 values (L69).

**Re-derivation.** OVERLAP would need add(k) below P's lowest, 11. RDLONG: lowest add 14, one value over k, 14 <= P's highest 18: NO-OVERLAP; WRLONG: 12, same: NO-OVERLAP. D2 holds in both (R' took 8 values, so the return began at different points of the access). **Both agree with the printed verdicts** (L65, L70). The program requires each cell's add(k) the same in runs 2 and 3, else INCONCLUSIVE.

**Alternative paths.**
- The printed Resolution (S:145-S:147): an overlap hidden in the wait for the first fetch's hub slice (up to 7 clocks) leaves add(k) unchanged and is not resolved. The log is consistent with this: add(k) is one value over k although R' takes 8.
- The arm's `_RET_` return adds 14 (RDLONG) and 12 (WRLONG) clocks; the same accesses followed by a separate `GETCT`+`RET` cost 20 and 18 (X_sep - 2). The 6-clock gap is inside P's own range (11..18, a function of the phase the return starts at), so the pre-registered rule reads it as no overlap; whether those 6 clocks are phase (the return starts at a different rotation point) or hidden overlap is outside the classes and not separated here.
- The - leg for RDLONG sits on the upper edge of its band (X_sep - 2 = 20, band 13..20): a value of 21 would have made the arm NO VERDICT. It held.
- P's range is measured at k = 0 only (S:173); one scratch long; hub-code routine at one address.

## 4. Arm S, g4-23 (VO-J-124)

**Inputs read.** L72-L80; code S:1068-S:1238, engine S:1392-S:1414.

**Raw values.** Hub code at $0000_4700, mod 4 = 0, mod 32 = 0 (L72); control "buffer at $400 or above": held (L73). + leg, N = 64, last trial's marker 2 (NEW) (L74); - leg, cog MOV patching the next instruction, marker 1 (OLD) (L75). Run 1, N = 1..40 over k (O all OLD, N all NEW at the 8 hub phases): `OOOOOOOOOOOOOOOOOOOONNNNNNNNNNNNNNNNNNNN` (L76); no M or X row, so no per-N detail line was printed.
- + leg (N = 64 NEW at every k, every run): held (L77). - leg (OLD in cog RAM, every run): held (L78). Control (every trial reported and the hub long N then held NEW: the patch landed, D2): held (L79).

**Re-derivation** (`bv04_rederive.py`): first row not O: N = 21; last row not N: N = 20; no M, no X: highOld 20 < lowNew 21: STEP, S1 = 21. Both ABOVE-RANGE (NEW at some N <= 40) and BELOW-RANGE (OLD at some N) are false. **Agrees with the printed verdict** (L80). The program also requires every cell the same in all three runs (bRep), else INCONCLUSIVE.

**Alternative paths** (S:196-S:199). One buffer address ($4700) and one alignment; NOP filler only; WRLONG the only write; the boundary is resolved to one long. The result is not a prediction of the FIFO depth: the Silicon Doc's depth is cogs + 11 = 19 stages (SD:3015) and the boundary here is 20 longs ahead (OLD still ran at N = 20); the document gives the FIFO's depth, not the cog's pipeline, so I record this and do not call it a contradiction.

## 5. VOID list

None. No leg or control failed in this log.

## 6. EF candidates (one line each, at their strength; not entries)

1. (G1) A `GETPTR` executed from hub RAM (6-long template at eight 28-byte placements, entered with 0..3 NOPs before it, 3 runs) returns its own address + 4; the cog's `GETPTR` after returning to cog code reads the returning `RET`'s address + 8.
2. (G2) Two `RFLONG` in a cog routine called from hub code (the `CALL` at C) return the hub longs at C + 8 and C + 12 (the instruction stream) at eight placements, 3 runs; `GETPTR` in the routine reads C + 8 before them and C + 16 after.
3. (G sub) `GETPTR` after a blocking `RDFAST`, before any read, equals the start address, unchanged eight NOPs later (cog execution, 3 runs).
4. (Q) A `_RET_ RDLONG` or `_RET_ WRLONG` in a cog routine called from hub code adds 14 or 12 clocks for the return into hub, one value at all eight hub phases, inside the 11..18 range of a `_RET_ WAITX` return at k = 0; no addition below 11 was seen, and an overlap hidden in the hub-slice wait is not resolved.
5. (S) With the CALLed hub code patching a long N ahead by `WRLONG`: the old instruction ran for N <= 20 and the new one from N = 21, at every hub phase k = 0..7, 3 runs, one code address ($4700), NOP filler.

## 7. Results matching no pre-registered outcome, or outside every class

- Arm G: GETPTR after leaving hub code = the leaving branch's address + 8 (section 2).
- Arm Q: the 6-clock gap between the `_RET_` return and a separate RET's cost (section 3).
- Arm S: the boundary 20 / 21 against the FIFO depth 19 (section 4).
Nothing in the log is a result no class can hold. No outcome is fitted.

## 8. Unsure

- Arm Q's reading of the 6-clock gap (phase versus hidden overlap) is not separated; the pre-registered rule says NO-OVERLAP and I re-derive that.
- The log prints run 1 for arms G, Q and S; the cross-run agreement (bRep1, bRep2, add(k), sRef) rests on the program's own checks, which I read and trust as code, not as a re-derived number.
- Binary hash is of the container copy, not of a rebuild.
