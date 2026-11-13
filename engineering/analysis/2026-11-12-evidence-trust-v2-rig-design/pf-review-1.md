# P-F rig review 1 (fresh reviewer)

**Verdict: NOT READY.** There is one BLOCKING finding and three SHOULD FIX findings. All of them are in
cog 0's judging code and the header text. The worker, the pins and the arm table are sound as built.

- **Rig:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pf-sync-tx-first-word.spin2`. `S<n>` means line n of this file.
- **Design:** `pf-design.md`. **Question:** VO-J-081 (`VERIFICATION-OPPORTUNITIES.md:126`), screen ids F2–F4 (`need-screen.md:23`). F1 is cut (`need-screen.md:42`) and is not built.
- **Build check:** `pnut-ts -d -l` v1.55.12, run on a copy in
  `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pf/`. Exit 0. The `.bin` is
  22,370 bytes, sha256 `51d7f6b87430ac731edec74c8781dba1652257d1075c229ac1ee827877e5890d`, the same as the design note.
- **Listing check:** I decoded every worker long from the hub dump (object `$5CC..$DAB`, cog `$000..$1F7`):
  - `TJNZ w_once,#w_halt` at `$000` has a relative offset of `$7E`, which lands on `$07F`.
  - `SETQ #11` + `RDLONG h_done,PTRA` fill `$0A6..$0B1`. `CMP h_self,PTRA wz` and `CMP h_seq,#12 wc` guard the entry.
  - The `CMP h_pre,w_none wz` / `if_z JMP` pair lands on `w_np` (`$012`).
  - `JMPREL h_seq` is at `$01B`. Its twelve table JMPs land on `e_c` … `e_r` (`$028`, `$02B`, `$02F`, `$033`, `$038`, `$03D`, `$042`, `$047`,
    `$04C`, `$051`, `$055`, `$05A`). With D = 0 the jump goes to the next instruction (`p2kbPasm2Jmprel`: "PC += D").
  - Every sequence ends with a JMP to `w_run` (`$05C`). BN's middle long is `$0000_0000` (NOP).
  - The WAITX operands are `h_gap` (`$0AC`). The WYPIN operands are `h_w1`/`h_w2` (`$0AD`/`$0AE`) and `h_tr` (`$0AF`). The WXPIN operands are `h_n` and `h_xtx`.
  - `RDPIN w_w,#6` is `$FA8D_4206`, so C = 0 and it does not write C. SHR, SUB and the GETCTs carry no flag bits. `CMP h_exp,#2` has Z only.
  - The second `call #w_word` and the three `if_c_and_z` lines are as described.
  - `SETQ #6` + `WRLONG o_n,w_dp` write the data, and then `WRLONG w_donev,PTRA` writes DONE.
  - `$0B9..$1F7` are 319 longs of `$FD80_007F` (JMP #\\$07F). The image ends at `$1F8`.

## Findings

### B1 — BLOCKING: the pre-load premise is one-sided, so ORDER, GAP and RATE can be read on pins with no loss to explain, and VERDICT then prints a clean answer the arms did not earn

**Where:** gPre S666-677 (AS K only), the factor gate S712-714, the ladder "all kept" branch S915-917, VERDICT S803-809,
NOTE S826-827. Header S130-134 and S166-170. Design §8.

gPre proves only that a pre-loaded pin can **keep** W1 (AS reads K). Nothing proves that a pre-loaded pin still **loses**
W1 in the B order, which is what EF-090's B0 does. BS (B order, pre `$C6`) is the base arm of the ladder, of BD and of the
rate cells, but it is a reading only and never a premise. So §1.5.2 rule 4 (a control shows the effect *and* its
absence) is met at N = 100 for un-pre-loaded pins (A K, B0 L3C) but not for the pre-loaded pins that every factor arm
uses.

**A reachable outcome prints a false clean verdict.** `VERDICT: NONE …` (S805) can be reached in only one way:
- ORDER = does not decide needs BP kept and BN not lost (if BN were lost, S727 gives NOT SEPARABLE).
- GAP = does not decide with BN not lost needs the ladder all kept (S915), so **BS is kept**.
- HISTORY = does not decide needs **B lost** (S860).

So NONE prints only when B (pre `$3C`) loses W1 and BS (pre `$C6`) keeps it. Those two arms differ in one thing only, the
pre-load word, and they flip. The rig has seen a factor decide, yet the VERDICT line says that nothing flips the first word.
No NOTE prints in this branch (S826 needs `hist <> F_NOT`). The ladder line's own aside, "B's loss followed its
pre-load" (S917), and W1'S PLACE "KEPT WITH PRE $C6" (S1015) both say the opposite of the VERDICT. Neither is a
registered factor.

**The same gap in the HISTORY branch.** Suppose B is kept and B0 is lost, which is HISTORY DECIDES. If BS is also kept, every
factor arm keeps W1. ORDER, GAP and RATE then read "does not decide" on pins where there is no loss to decompose, and
S807-809 prints `DECIDES: HISTORY (the others do not, in the tested range)`. On EF-090's own pin state, A against B0
shows that order and gap together *do* decide. The arms simply never separated them in that state.

**Fix (cog 0 only):**
- Pre-register a base premise: **BS reads lost** (LM, L3C or L00). Gate BS like AS (gRate + gEf, S559), so that it does
  not rest on itself.
- If BS is not lost, ORDER, GAP and RATE print NO READING ("the pre-loaded B order keeps W1; no loss to decompose").
  HISTORY, W1'S PLACE and RESET-ONLY still print. VERDICT is INCOMPLETE.
- Add a registered **PRE-LOAD WORD** reading, B against BS. It differs when one is kept and the other lost. VERDICT names
  it as deciding, and never prints NONE while that flip is seen.
- Add the hypothesis ("the earlier word decides") to design §7. Hand-trace the branch in §9.

### S1 — SHOULD FIX: ORDER reads from BP alone when BN is unread or OTHER

**Where:** S727-741. If BN is MIX, HUNG or OTHER, `vn < 0`. The NOT SEPARABLE test is then skipped, and BP alone yields
DECIDES or DOES NOT DECIDE (S730-735). BN is the only check that the second DIRH in BP is inert. A BN whose rounds
disagree also suggests that interval 4 is near a threshold, and that weakens BP against AS. **Fix:** ORDER reads only
when BN is read too. Otherwise it is NO READING, with the line saying "BN check not read". Update the header (S139-141).

### S2 — SHOULD FIX: the VERDICT line does not scope its "do not decide" claims to pre-loaded pins

**Where:** S807-809, S826-827. Even after B1, a HISTORY DECIDES run (B kept, BS lost) prints
`DECIDES: HISTORY … (the others do not, in the tested range)`. ORDER, GAP and RATE were measured only on pins pre-loaded
with `$C6`, and the NOTE is a separate line after it. **Fix:** when `hist <> F_NOT`, the VERDICT line itself says "ORDER,
GAP, RATE on pre-loaded pins". It should not leave that to a following NOTE.

### S3 — SHOULD FIX: INCOMPLETE files OTHER and NOT SEPARABLE results under "not read"

**Where:** S816-824. `ord = F_NS` and `g`/`rt` = `F_OTH` are all `< 0`, so they print under "not read: …". NOT SEPARABLE ("a
DIRH with DIR already high acted") and an OTHER ladder are findings, not absences (§1.5.2 rule 3: a result outside the
labels is the finding). **Fix:** print each factor's own value in the INCOMPLETE line, or split it into "not read" and
"OTHER / NOT SEPARABLE".

## The ten checks

**1. Readings reachable, false clean readings, unregistered prints.**
- Every registered reading is reachable on a constructed record. I traced stale, W2-first, H-GAP T ≤ 4, H-GAP 4 < T ≤ 34,
  the gate failures, MIX and HUNG through `rclass`/`arm`/`kl`/`factors`, and they agree with design §9.
- K cannot be produced by a rig fault. `$A5` first can come only from the TX, and C1/C2 prove that word identity and framing
  are right at every N.
- The false clean reading is the NONE / HISTORY branch (B1).
- Prints that the header does not register:
  - W1'S PLACE prints "NO READING" when BS is unread, or when BS is LM and R is unread (S1001-1009). The header (S154-157) says "R
    otherwise -> OTHER". This is a NOTE: align the header.
  - The INCOMPLETE "not read" labels (S3).

**2. Gate flags (TRUE / FALSE assignments).**

| Flag | TRUE | FALSE |
|---|---|---|
| gPins | S294 | S292 |
| gRate[k] | S637 | S639 |
| gEf | S654 | S631, S656 |
| gPre | S668 | S632, S670 |

- Every flag has both. gRate is complete for all k (S633-650) before the first read through `agate` (S651).
- The other flags also have both: `ok` (S452/S458), `same` (S574/S582), `h`/`rg` (S572-573/S578-580), `mono` (S904/S909), `o_cd` (S1543/S1545), and `o_ex` (WRC, S1550).

**3. Controls.**
- C1/C2 (gRate) prove reception and word identity at each N, positively. Two distinct words make a wrong word visible.
- A (K) and B0 (L3C) (gEf) show both outcomes at N = 100.
- AS (gPre) is positive only. This is B1.
- R is the in-run proof of the pre-load's effect, and W1'S PLACE reads STALE only with R's agreement. This is sound.
- **Ruling on the TIME window (derived, not measured): acceptable. NOTE.**
  - Under the SD model, t1 = d0 + 14N + latency. Here d0 ≤ N + ~3 (SD:3993) and the latency is ~10-30 clocks (input
    registration plus the 14-clock poll loop). That gives t1 ∈ [14N, 15N + ~33] inside [13N, 16N+64] at every N from 10 to 1000.
  - It still passes if the first transition came a whole base period later (≤ 16N + ~36), or if the first edge were falling.
  - Every way the derivation can be wrong moves t1 outside the window, which is a loud RIG FAIL, or leaves it inside, where no class depends on its exact value.
  - For two-word arms, t2 − t1 is a true in-run measure of 16N (d0 cancels), so the rate *is* measured in the run.
  - The premise "no clock edge before the clock WYPIN" is proven indirectly. An early edge would misframe C1/C2.

**4. State consumed before a control reads it.**
- **P6:**
  - It is cleared every run, by cog 0's PINCLEAR (S451, S463) and by `w_reset` (S1430).
  - The WRPIN and WXPIN in reset acknowledge it (S1444-1445, SD:3845).
  - No B edge comes before S1520, because P5 is held low in reset and with Y = 0 (SD:3997, :3993).
  - Each RDPIN acknowledges, and the next poll comes ≥ 20 clocks later (SD:3847). The extra-word test comes after WAITX 4N.
  - An early IN would land in TIME or RX.
- **`$C6`:**
  - It is written in reset (S1437). Between there and the arm only WRPIN, WXPIN and `w_reset` touch TX, and they acknowledge IN only.
  - Whether `WRPIN #0` clears the word is exactly what R measures. In A, AS, AGP, AGQ, AA and AAG, W1 in reset is meant to replace it (SD:4656).
- **B0:**
  - Its history is A's fifth round. The run order is S299-301, and the adjacency is checked at S348.
  - Rounds 2-5 follow B0 itself, as in EF-090 (the `test-f526` engine, `reset_pins` only between rounds).
  - A HUNG A round would change B0's round-1 history. It would show as MIX or HUNG, then gEf FALSE, which is loud.

**5. Factor separation.**
- **ORDER:** BP against AS is one factor (where the release falls relative to W1), at interval 4 with a 2-clock DIR
  instruction between the writes. Moving the DIRH also changes DIRH→W2 and DIRH→clock, but AGQ covers that. BN covers the
  inert-DIRH premise (S1 for when it is unread).
- **GAP ladder:** each cell differs from BS only in the W1→W2 WAITX. W1→first edge co-varies with it, because W2→clock
  is fixed. With a single-stage buffer (SD:4656), W1 can survive only by leaving the buffer before W2 arrives, so W1→W2
  is the operative interval. NOTE.
  - BD against BS differs only in DIRH→W1.
  - AGP and AGQ differ from AS only in W1→DIRH and DIRH→W2 respectively.
- **RATE:** only the clock pin's WXPIN changes. `_clkfreq` is fixed and there is no CLKSET. The confound is inherent to the
  factor and is a NOTE: d0 and W2→first edge scale with N.
- **Base-period phase:** in every arm the phase is fixed by the cog-clock count from the CLK DIRH (S1443) to its WYPIN (S1520), so d0 differs slightly between arms but not between rounds. NOTE: it is visible in raw t1.

**6. Hub phase.** No hub instruction runs between the first pin write and the last read. The only hub instructions are at `$002`/`$003` and
`$07D`/`$07E`. No case is subtracted. TIME compares each t against one GETCT taken 2 clocks before the clock WYPIN, in
every arm.

**7. Image.**
- `$000..$1F7` all come from the image, as verified above.
- The `$1F0..$1F7` interrupt vectors, PA and PB hold the trap. This is harmless: there is no SETINT, and the cog is outside DEBUG_COGS (S187).
- `$1F8..$1FF` are special registers and are never executed. The LUT is not loaded and never branched to.
- Design §4 says "no … address is computed for a branch". `JMPREL h_seq` is computed but bounded (S1426-1427). NOTE: correct the design note.

**8. Pins.**
- P4 TX: `$0100_0078`, mode `%11100`, TT `%01`, B = +1 = P5.
- P5 CLK: `$0000_004A`, mode `%00101`, TT `%01`, own-pin selectors, which the mode does not read.
- P6 RX: `$6700_003A`, mode `%11101`, A = −2 = P4, B = −1 = P5, TT `%00`. Its output is disabled regardless of DIR (SD:3796), so nothing drives P6.
- Cog 0 never raises DIR or OUT on P4-P6. Only one worker runs at a time.
- NOTE: during the pre-load, TX's B (P5) is undriven, because CLK is still `WRPIN #0`. TX is in reset then, and R reads the
  result. Configuring CLK before the pre-load would remove the floating input at no cost.

**9. Deviations and open risks: rulings.**
- **Pre-load `$C6`:** accepted. It separates "stale first" from "W2 first", which EF-090 cannot do. It needs B1's two-sided premise.
- **HISTORY as a reading, not a gate:** accepted, with S2.
- **R, BN, B0:** accepted. B0 is the literal EF-090 reproduction the VO asks for.
- **No clock during gaps:** accepted. It is the one-factor change from EF-090, whose gap had no clock. The VO's "longer than one word
  time" is honoured as a duration. The KB claim must say "no clock between the writes".
- Risk 1 (TIME): ruled in check 3.
- Risk 2 (B0 order): accepted, because the order is checked and a disturbance is loud.
- Risk 3 (pre-load inferred): accepted, because R measures it.
- Risk 4 (rate against AS/BS): accepted, with S2's scoping.
- Risks 5-6: accepted.
- Risk 7 (analysis not executed): rule 7 asks for a hand-trace, and design §9 does it. I re-traced the branches above. B1's branch was not in §9.

**10. Answers VO-J-081?** Yes, once B1 is fixed, at the scope the header states:
- one board, 200 MHz;
- 8-bit LSB-first words;
- N 10-1000 by the clock pin only;
- no clock between the writes;
- the factor arms on pre-loaded pins, with HISTORY tying them to EF-090's state.

The VO's arms are all present: AGP/AGQ, AA/AAG, BG2/BG3, the rates, and A/B0 first as the RIG FAIL controls. Nothing the screen cut is measured.
