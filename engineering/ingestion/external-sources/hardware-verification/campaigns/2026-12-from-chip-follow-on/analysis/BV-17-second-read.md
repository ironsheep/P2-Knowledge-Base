# BV-17 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261219-132816.log` (L = log file line), program `CF/tests/test-bv-17-ret-push-pop.spin2`
(S = program line), .bin sha256 `bacc5ddf8db18de9...e384a` (17,139 bytes). Group A bare board, no pins, 2026-12-19,
Rev C, N = 1 board. Second reader: every class re-derived from the raw hex on the run lines with the program's own
pre-registered classes (classes S:120-152 and :173-185, class code S:755-849, engine S:1078-1243).

**Order kept.** Written before opening any first-read file in `CF/analysis/`. The form came from
`CB/analysis/BV-04b-second-read.md`. Method: `/tmp/claude-1000/s/184978638686/scratchpad/second-a/s2_bv17.py`
(`python3 -I <script> <log>`) parses the 27 run lines (L43..L101), rebuilds each stack from P1..P8 = `$144..$160`,
A `$164`, B `$168`, M `$16C`, and recomputes each class. A "label" is a leg printed as `held` without its values; here
every run line prints raw `lpc`, `land`, `D`, `nrt`, `pass`, `mark` and all 8 pops, so each leg and arm has its raw
values; only the `+ leg ... -- held` and `control ... -- held` lines are labels (the control's "engine cog behaved"
has no printed value).

---

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line L104 | `--- end of report: 83 lines above ---`, whole |
| Lines from the `=== BV-17` title (L21) to L103 | 83, contiguous, all `Cog0`: matches N |
| End marker | `=== END ===` L105; flash banner `* Hi! from FLASH *` L15 |
| Truncation | longest log line 394 characters including a 33-character stamp, under LINE_MAX 480 |
| RIG FAIL / "did not report" / "no free cog" lines | none; 27 of 27 engine runs reported (`rep 1`), `nrt 1 pass 1 mark 1` in every one |

LOG TAIL LOST does not apply. All three runs of every row are printed (no run is a label). The script finds one
distinct raw tuple per (arm, leg) over the three runs: the readings are identical, run to run.

## 1. Is the stack read-out free of an extra or missing move? (attack on the measurement)

Trace, from the engine source. Cog RAM past the image is filled with `calld e_lpc,e_lreg` pads; P1..P8 are pushed
(S:1097-1104, 8 pushes fill the stack); `modcz` sets C = 1, Z = 0; `call #r_*` pushes Rv = `$8000_0000 | R` and drops
P1 (EF-094); the routine adds to `nrt`, writes the hub mark, runs its last instruction; the landing pad
(`calld e_lpc`) jumps to `e_land`, which `pop`s 8 times (S:1201-1208) into the report. Between the last instruction
and the pops nothing moves the stack except the pad's CALLD, which the table's stack column leaves empty (S:106).

What would expose an off-by-one: an extra pop in the read-out drops the first printed value, a missing one shifts it
up. The legs fix the read-out because their expected stack is worked from EF-094 alone: the `+ leg` (`push #M`, `ret`)
prints `$8000_002F $160 $15C $158 $154 $150 $14C $14C` (L43) = Rv P8 P7 P6 P5 P4 P3 P3 (the repeated bottom), and the
`- leg` (`ret` alone) prints `$160 .. $148 $148` (L45) = P8 ... P2 P2. Both first pops are exactly where a correct
read-out puts them, in cog (P, Q) and in hub (H, L85, L87); a shifted read-out would fail both legs and give
NO VERDICT. The arm's runs use the same `e_land`, so the same read-out. What the legs cannot expose: an error that
exists only when the `_RET_`-prefixed instruction is the last before the pad; no leg runs `_RET_` on PUSH or POP
(S:207), so nothing but the arm itself reads that case. The landing address is `lpc - 1`; the legs land on the exact
pad (`land $16C = M`, `$39 = R`), so the same rule applies to the arm.

## 2. Arm P, `_RET_ PUSH #M` in cog execution

Rows L43-L60 (three runs). Legs: + L43 `land $16C` (= M), stack `Rv P8..P3 P3` = TWO-MOVES; - L45 `land $39` (= R),
stack `P8..P2 P2` = PUSH-LOST. Held in all three runs. Control (`mark 1`, reported, engine stopped): held.

Arm row (L47, same in L53 and L59): `lpc $8000_0043`, `land $42` = R (`R $42`), `nrt 1 pass 1 mark 1`, stack
`$016C $8000_0042 $0160 $015C $0158 $0154 $0150 $014C` = **M, Rv, P8, P7, P6, P5, P4, P3**.

Against the registered classes (script): ONE-MOVE needs M P8 P7 P6 P5 P4 P3 P2 (the second pop would be P8, not Rv):
no. TWO-MOVES lands at M: no (land is R). PUSH-LOST needs P8..P2 P2: no. NO-RETURN needs landing at FT `$47`: no
(land `$42`, not `$47`). So the run is clean (`kind 1`, one pad register, pass 1, nrt 1, mark 1) and **matches no
registered class: OTHER**, three runs identical. The program's printed line `OTHER - INCONCLUSIVE (raw above)` (L61)
is the program's label for a clean OTHER, not a disagreement between runs. Recorded as unregistered, never fitted.

What the raw values show: the landing is the one of ONE-MOVE and PUSH-LOST (R); the stack is the one of NO-RETURN
(M on top of Rv, Rv still there, P2 dropped by the push): one push happened, no pop, and the return target was Rv, the
value that was on top before the instruction. Rv's bits 31..20 `$800` (C = 1, Z = 0) and low bits `$42` = R confirm
which value was read.

## 3. Arm Q, `_RET_ POP D`

Legs: + L63 `land $168` (= B), `D $8000_004D` (= Rv), stack `A P8..P4 P4 P4` = TWO-MOVES; - L65 `land $59` (= R),
`D $5A5A_0D0D` (sentinel), stack `B A P8..P4 P4` = POP-LOST. Held, three runs. Arm (L67, L73, L79): `land $64` = R,
`D $8000_0064` = Rv, stack `$168 $164 $160 $15C $158 $154 $150 $150` = B A P8 P7 P6 P5 P4 P4. Script: ONE-MOVE, the
other four classes rejected on landing or D. **ONE-MOVE**, three runs. It reproduces L81. Not a fit: every field of
the registered ONE-MOVE (landing R, D = Rv, one level gone, repeated bottom) is a printed value.

## 4. Arm H, `_RET_ PUSH #M` in hub execution

Control: `hc_pos $1928`, mod 4 = **0** (L83), at or above `$400`. Legs: + L85 caught at cog pad M (`lpc $8000_016D`,
no hub register written), top pop `$8000_192C`, rest `P8..P3 P3` = TWO-MOVES; - L87 `hR $8000_1954` alone written, stack
`P8..P2 P2` = PUSH-LOST. Arm (L89, L95, L101): `hR $8000_1974` alone written (hR4, hFT, hFT4 zero, `lpc 0`), `R $1970`,
stack `M, $8000_1970, P8, P7, P6, P5, P4, P3`: the same as arm P, with R and Rv in hub addresses. **OTHER**, no
registered class, for the same reason as P; the sub-readings printed (saved = X + 4, pushed = X + 4, L89) are not
gates and are not cited as agreement. A note: the header says the hub code is not long-aligned as built (S:162-166:
offsets 3 mod 4); the log prints mod 4 = 0 at run, so the unaligned hub pieces (S:166-170) were not run here. The
cause of the difference between the header and the printed address is not decidable from the log.

## 5. One rule? What can and cannot be claimed

From the rows (P, Q, H, one M, one depth, C = 1, Z = 0): the return takes the stack top as it was **before** the
instruction (P: Rv, landing R; Q: Rv, landing R; D = Rv); the stack then moves **once**, by the instruction's own move
(P: +1, Q: -1), and the return adds no pop of its own. P and Q agree under this summary; the program's class names do
not (P's observed push is not its ONE-MOVE replace). It is a two-instruction summary, one stack depth (8 entries
before the instruction in P, Q and H), one M. It names no mechanism (read-then-suppress vs a merged push/pop). It does not
reach other `_RET_` instructions, `PUSH D`, `POP` with `WC`, a call from elsewhere, or other flag states.

## 6. Summary

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| P cog `_RET_ PUSH #M` | OTHER: land R, stack M Rv P8..P3, 3 of 3 | yes (OTHER) | no |
| Q cog `_RET_ POP D` | ONE-MOVE (land R, D = Rv) | yes | no |
| H hub `_RET_ PUSH #M` | OTHER: caught by hub R pad, stack M Rv P8..P3, 3 of 3 | yes (OTHER) | no |

Claim sentences (limits travel with them). **P**: on Rev C silicon, N = 1, a full stack and C = 1, Z = 0, cog
`_RET_ PUSH #M` returned to the instruction after the CALL and left M above the CALL's value (M Rv P8..P3); registered
class: none. **Q**: `_RET_ POP D` returned to the instruction after the CALL with D = the CALL's value and the stack one
level lower (ONE-MOVE); no mechanism. **H**: as P in long-aligned hub code. Not claimed: other M, depths, instructions,
unaligned hub code.

## 7. NOT CHECKED

- That the long-aligned hub code is the only alignment the build produces (header vs L83).
- Other stack depths, other values of M, other flags at the CALL, `PUSH D`, any other `_RET_` instruction.
- The mechanism (one replace vs a pop-then-push cancelled); the arm cannot decide it.
- Any run beyond N = 1 board; identical repeats show stability, not coverage (§1.5.5).

## 8. Compared with the first read

Opened only after sections 0 to 7 were final (`CF/analysis/BV-17.md`). My verdicts were not changed.

- **Per arm: agree.** P OTHER (3 of 3), Q ONE-MOVE (3 of 3), H OTHER (3 of 3); no arm VOID; the same legs held; the same
  "no registered class" reading of P and H, the same landing (R) and stack (M, Rv, P8..P3), and the same note that
  "INCONCLUSIVE" on L61 and L103 is the program's text for a clean OTHER (its section 2 and mine).
- Their section 5 rule (landing = the value on top before the instruction; one move, the instruction's own) is the
  one I derive in 5. It agrees and carries the same limit (not registered for P or H; mechanism undecided).
- **Statements of theirs my derivation does not support or did not check:**
  - "Rebuild equality: the arbiter's, not redone here" and the exit codes (`run-summary.md:587`): not rechecked by me
    either (listed in NOT CHECKED); neither of us derived them.
  - Section 7: "`conditional_execution.yaml:194-200` ... predicts landing at M (P, H) and at B (Q)" and "`cog_state.yaml:93`
    reads as a return that always pops, which the P and H rows do not show": I did not open these pages, so I neither
    support nor contradict them. The rows agree with the second remark (no extra pop in P or H is visible), by 2.
  - Section 3's last bullet ("the arm's landing equals the - leg's rule (R)") is true of the printed values (R in both)
    but it is a likeness of two rows, not a derivation of the class; I do not use it.
- What I add that the first read does not state: the read-out trace of 1 (an off-by-one in the pops would fail both
  legs, in cog and hub) and the observation that no leg runs `_RET_` on PUSH or POP, so the read-out of the `_RET_`
  case itself is checked only through the identical pad and `e_land` path.
- **Was I wrong anywhere?** No difference of verdict, count or value found.
