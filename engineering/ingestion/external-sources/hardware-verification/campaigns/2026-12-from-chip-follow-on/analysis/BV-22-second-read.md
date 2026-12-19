# BV-22 second read: acknowledge by WRPIN, and result-register survival

Log: `campaigns/2026-12-from-chip-bench/bench/logs/headless_261219-132651.log` (204 lines, run 1 printed).
Source: `campaigns/2026-12-from-chip-follow-on/tests/test-bv-22-ack-and-survival.spin2` (3152 lines), read whole.
Order kept: source, log, my script, then the Silicon Doc (SD) and EF lines, then the first read (last section only).
Method: my own scripts in `/tmp/claude-1000/s/184978638686/scratchpad/second-d/`, run with `python3 -I`:
`bv22.py` (W classes, S classes, RN arithmetic) and `bv22_chain.py` (chain tokens). Outputs cited as [bv22.py], [chain.py].
Build: `sha256sum` of `CB/bench/build/test-bv-22-ack-and-survival.bin` = `38d976a91941c8f6ece43ff557402f16faacbfa8baa51fc67fa5e53299f58d87`.

## 0 Log integrity
- Report lines L21 to L198 = 178; L199 prints 178; `=== END ===` L200; `* Hi! from FLASH *` L15 [bv22.py].
- Prediction lines L34 and L36 end in [CUT]; no decision reads cut text (the full registration is in the source).
- No `*` mark (runs differ) on any data line. Only run 1 is printed, so run-to-run equality is the program's own mark, not mine.

## 1 Arm W (VO-J-191): TESTP after a WRPIN of the pin's own word, D[0]=0
Printed per mode (repository `$0000_0002`, pulse/cycle `$48`, NCO `$4C`), WR set, gaps 2 3 4 5 6: `1 1 0 0 0`.
Twins `1 1 0 0 0`, H3R 1, helper H2/H4 `1 0`; D = `19 19 19 19 20`, steps 1/0 (L66, L83, L100). The AK reference set is identical in all
three modes (L67, L84, L101) [bv22.py].
- Re-derived class from the levels: gap 2 HIGH, gap 3 HIGH, gaps 4, 5, 6 LOW, so LOW-AT-DOCUMENTED-POLL, first LOW gap 4, in all three modes.
  Agrees with the printed lines L78, L95, L112. Sub-readings SAME-AS-AKPIN, SAME-FALL, SAME-AS-EF-342 recomputed true.
- Rig attacks. (a) Value left by an earlier row: each row starts a fresh cog and the pin is rewritten; the AK twin (same fall, D 19) shows the
  fall is tied to the acknowledge instruction. (b) Window: the fall is 19 clocks after the marker and holds to gap 6 and T4. (c) Control that
  cannot fail: the + leg reads 0 at f 450, the - leg reads 1 at f 1024, so both can fail. (d) Gap 3 is read by a helper cog on a CT1
  target and is gated by ALIGNMENT (L59-L64): sweep `1/1` four times then `0/0` four times, last HIGH k 3/3, twin 4/4, release twin 3/3: held.
  (e) The class rule uses only the WR set; HIGH-based classes (which need AK) do not apply.
- VOID: no. Not void in part either.
- Source slip: header `:184` calls SD:3851's TESTP "gap 2". By the program's own gap definition (clocks from acknowledge issue to probe issue)
  the documented ack, NOP, TESTP is gap 4. The class names, EF-342's result line and the rule use gap 4, so the verdict stands; the header wording is wrong.
- D = 19 subtracts a flag lane (the smart pin's IN) from a pad lane (marker); EF-343 carries the same caveat. Only uniformity across rows is claimed.
- Claim sentence: On a P2 Edge (Rev C), with DIR high, a WRPIN of a smart pin's own word with D[0]=0 lowered the pin's IN, in repository, pulse/cycle and NCO
  frequency modes, with TESTP reading HIGH at gaps 2 and 3 and LOW at gaps 4, 5 and 6 after it, the same as AKPIN, with the fall at the same
  clock (D 19, steps 1/0).
- Limits: the same word only, DIR high (SD:3856 calls WRPIN with DIR high unpredictable); IN falling is read as "acknowledge"; no state other than IN
  is read, so "does nothing else" is not claimed (EF-344 saw the NCO pad unchanged for X 1 only); P10/P11, one board, three passes; the absolute 19 mixes lane types.
- Not tested: other gaps, other words, other modes, DIR low, the pad.
- Log support: raw levels, D, f, r, m and steps are all printed; the K-STAMP and "control held" lines are labels (stamps G2 456, G4 458, H3 454/457 printed).

## 2 Arm S (VO-J-177): result-register survival
Transitions X1 to X6 (L117-L122), each 3 of 3 passes KEPT: reader found == writer last, gaps 10000 to 10231 CT clocks, every pass [bv22.py].
W0R, W0N, DL (L123-L125) and RN (L126) KEPT in 3 of 3. RP is `NDIST` (last 0) as printed: it cannot show survival (a zero last proves nothing) [bv22.py].
Chain (L192-L197): 437 runs; 150 transitions have a nonzero predecessor last and all 150 find exactly it (K 0, alignment 0, W 90, S 60) [chain.py].
- Gates: SEQUENCING, DIRL-in-NCO control (EF-345), + leg (r2 = v), - leg (r3 = r2) all print held (L139-L142).
- FIRST-FOUND `$0000_0000` (L159) is the value after a chip reset, so it is a weak start only.
- Rig attacks. A found value could come from the reader writing it: the reader's first instruction is RQPIN "found", before any write.
  A value left by the previous row: each unit's values differ by pass (`$C0DE_0001/0101/0201`), so a stale value would mismatch. A short
  window: 50 us, a limit not a flaw. A class saying more than its rule: see RN.
- Claim sentence: A value held in a smart pin's result register by one cog survived DIRL, WRPIN #0, that cog's stop and the start of the same or another cog;
  the new cog's first RQPIN, about 10,000 clocks later, returned it, 3 of 3 passes for each of 6 transitions.
- Limits: writers ended with DIR low (Z with DIR high at the stop not tested); P10 only; windows about 50 us (DL 2 ms in-cog); RQPIN readout, not the
  accumulator; NCO `$0024_6800` identical in X3 and X4, told apart only by predecessor.
- Not tested: DIR high at the stop, other pins, other values or modes, windows over 2 ms, a power cycle.

## 3 Unit RN: what `$0065_CDB8` is (the asked question)
Log L137, every pass: r1 `$C0DE_0009`, r2 to r7 the old repository value (`$C0DE_000A`, `$C0DE_010A`, `$C0DE_020A`), r8 `$0065_CDB8`; flags i1 0, i2 1, i3 0.
- RN wrote X = `$5A5A_0001` (base period 1, phase `$5A5A`) with DIR low, and Y = `$0100_1234` after DIRH.
- SD:4006: "Upon WXPIN, X.[31..16] is written to Z.[31..16] ... even during reset"; SD:4014: Z[15:0] set to zero in reset. So Z starts at `$5A5A_0000`.
- Adding Y each clock overflows first after 166 adds, leaving Z = `$0065_CDB8` [bv22.py]. The same arithmetic gives `$0012_3400` for the phase-0
  unit X3 after 256 adds, which is what X3 printed (L129, EF-345).
- Uniqueness: of all phases P with Z0 = P << 16, only `$5A5A` gives `$0065_CDB8` [bv22.py]. (A free low half also solves it, but SD:4014 fixes the low half to zero.)
- So `$0065_CDB8` is Z at the first overflow, and it proves the written phase was in the accumulator after DIRH. This agrees with SD:4006 and EF-232.
- It bears on what Z is in that mode. RQPIN and RDPIN return a result register loaded at the overflow (EF-345), not the live Z. So r6 and r7, read before
  any overflow, show the old repository value. The class PHASE-WRITTEN (`$5A5A_0000` at r6/r7) could not fire by construction. KEPT-THROUGH-MODE-CHANGE is true
  of the RQPIN readout only; it does not say the accumulator was kept. EVENT-WROTE and the sub-reading "DIR-low WXPIN IGNORED" (r5 == r4) are true as printed.
- VOID: no. Wording that fits the data: "RQPIN returned the old repository value until the first overflow of the new mode; that overflow value is
  the one the written phase predicts." The class name says more than its rule.

## Summary
| Arm | Printed | My derivation | Agree | VOID |
|---|---|---|---|---|
| W, three modes | LOW-AT-DOCUMENTED-POLL | same, first LOW gap 4 | yes | no |
| S, X1 to X6, W0R, W0N, DL | KEPT 3/3 | same | yes | no |
| RN, RP | KEPT-THROUGH-MODE-CHANGE, EVENT-WROTE | true for the readout; RP's zero proves nothing | yes, with wording limit | no |

## Unexplained / NOT CHECKED
- Unexplained: why a WRPIN of the own word (D[0]=0) acts as an acknowledge here (SD:3856 calls it unpredictable). Not chased.
- Not checked: second-run equality; recompilation; EF-337 and EF-368 bodies; the SD figure panels (page renders).
- Header gap-2 versus gap-4 wording (`:184`) should be corrected in the source before any ledger citation.

## Compared with the first read
Opened only after sections 0 to 3 above were written. I changed no verdict because of it.
Agreements: every verdict, W in three modes (LOW-AT-DOCUMENTED-POLL, first LOW gap 4, D 19, steps 1/0), S 10 of 11 units KEPT 3 of 3, RP not distinct (writer last 0),
no VOID, the gates held, the binary hash, the line count 178, [CUT] only on L34 and L36, the gap-4 reading of SD:3847-3851 (their section 2, last paragraph).
Differences:
- RN `$0065_CDB8`. The first read leaves it as "a finding, I did not establish why the pin reports that" and notes only that it equals `$5A5A_0000` plus 166 steps. I derive it as
  Z at the first overflow, from the phase the program wrote after DIRH, unique among phases (section 3), and I state what it says about the readout. Their arithmetic and mine agree.
- Their claim sentence says a smart pin's "result register Z kept the last written value ... across a mode change from repository to NCO and to pulse/cycle". My derivation
  supports that for the RQPIN readout only, and for RP only in-cog (r6, r7 = v before any event); RP's cog-stop leg is not distinct, as they say. Their phrase "PHASE-WRITTEN was not seen in Z" is
  looser than the data: the readout cannot show Z before an overflow (EF-345), so the class could not fire.
- I flag the header wording at source `:184` (gap 2 for SD:3851's TESTP); the first read does not.
Statements of theirs my derivation does not support or did not test: "alignment measured on the plain marker pad P11, not on the smart flag" and "EF-342 ran another pin" (I did not check either);
"Result registers in the engine are DAT longs zeroed by every COGINIT" (not checked by me); "never zeroed in 436 transitions" is right only as a count of transitions, 150 of which had a nonzero predecessor (my [chain.py]).
Where we differ in emphasis only: their re-run advice (give RP's writer a nonzero event value) is sensible and I have no objection.
