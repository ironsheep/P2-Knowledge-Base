# P-M rig review 1 (fresh reviewer)

**Verdict: NOT READY.** There is one BLOCKING finding, in M4-out's three ADC-mode arms, and five SHOULD FIX findings. M3a, M3b and M5 each need a few lines of judging code. The M4 fix changes how P4's pad is observed in three of the six mode arms. M5, M6 and M9 are sound as built.

- **Rig:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pm-smart-pin-modes.spin2`. `S<n>` means line n of this file.
- **Design:** `pm-design.md`. **Questions:** VO-J-082 to VO-J-085 (`VERIFICATION-OPPORTUNITIES.md:127-130`). **Screen:** `need-screen.md` (KEEP rows M3a, M3b, M4-out, M5, M6, M9).
- **Build check:** `pnut-ts -d -l` v1.55.12, run in scratch (`/tmp/claude-1000/.../scratchpad/pm/`). Exit 0. `.bin` is 30,046 bytes, sha256 `8a89fab8e32fd843c3085e71a34abafb34a9d10c0da21c0b4cda13a7e9072171`, the same as the design note.
- **Listing check:**
  - Every mode word decodes to the field the source names: `W_M3` `$1100_002A` = `%10101` with A +1 and B +1; `W_PTK` `$7700_0026` = `%10011` with A −1 and B −1; `W_ADC1` `$0011_8030` = `%11000` with M = `%100_011` (ADC 1x); `W_SC1O` `$0011_8074`; `W_RXK` `$1200_003A`; `W_TXK` `$0100_0078`; `X_SCO` `$C040` (B 48, A 16, 68-tap); `X_USB` `$CF5C`; `STEP_CLK` 80,000,000.
  - Image A: `wa_trap` is at cog `$0F0`, and the pad at hub `$1354..$167B` is `$FD80_00F0`.
  - Image B: `wb_trap` is at cog `$0CB`, and the pad at hub `$1A98..$1E3B` is `$FD80_00CB`.
  - Both agree with design §4.

## Findings

### B1 — BLOCKING: in `%11000`, `%11001` and `%11010`, P3 does not see P4's pad; it sees P4's ADC bitstream

**Where:**
- S189-191 (`W_ADC1`, `W_ADCX1`, `W_SCO1`, each with `P_ADC_1X`) and S1776-1778 (the arms).
- S181 (`W_O3` = `P_PLUS1_A`) and S1963 (`testp #PN_O3`).
- S634-641 (`c4`), S723-724 ("DRIVES WITH TT=%00").
- The CTL cells are S1758-1761, all in normal mode (M = 0).

**Why the observation fails.** P3's A selector reads "relative +1 pin's read state" (SD:3737). With M[12:10] = `%100` that read state is the ADC's output, not the pad's logic level:
- S55:1469 gives "ADC 1x → IN".
- SD:1563: "configured for ADC mode, so that their IN signals are raw delta-sigma bit streams".
- SD:4506: `%11000` captures "the A-input without regard to pin configuration".
- This is measured on our own bench. EF-071 read P4's read state through P5's `P_MINUS1_A`, exactly as P3 does here. With the ADC running it saw "the ADC's decisions toggling" (1,958–2,093 of 4,096). With the ADC off it saw 0 in every sample.

**What the code then prints.** The cell classes need exactly 1,024/1,024, 0/0 or 1,024/0 (S634-641). So in these three arms:
- **If the ADC runs:** every cell reads at the ADC's density, which is about 16 %–82 % of the scale (EF-024). The class is X, and the arm prints "OTHER". That is unreadable, and the arm is lost.
- **If the ADC is gated off in some cells** (EF-071 found exactly that gating in the DAC smart modes, keyed on TT bit 0 and OUT): those cells read 0/0, which is class L, whatever the pad does. A pattern such as `L L L L` or `L L L X` passes `not bad and (c0 <> C_F or c1 <> C_F)` (S723) and prints **"DRIVES WITH TT=%00"**. That is a recognised reading, and it is false: it describes the ADC, not the pad.

**Why no control catches it:**
- CTL M4 (cells 0-3) and the in-cell P5 control use normal-mode pads (M = 0). Neither tests the observer against an ADC-configured pin.
- The F class also rests on a premise that is unproven for these pins: that a floating pad holds its pre-charge while the ADC input is attached to it. CTL cells 2/3 prove charge holding only for M = 0.

**Fix (the builder's choice; each option needs its own in-run control):**
- **(a) Observe the pad itself from P5.** P4/P5 are a pin pair, and a pin's low-level input can take the adjacent pin's pad: S55 `P_LOGIC_B_FB` "Logic level B → IN", `P_COMPARE_AB`. Then read P5's IN directly, and add two controls on that route:
  - P4 driven high and low in normal mode must read on P5 as 1,024/0;
  - P4 in normal mode with `P_ADC_1X`, DIR low, pre-charged high and then low, must read F there. This is the ADC-loading premise; if it fails, the arm prints NOT SEPARABLE.
  P5 then cannot also be the in-cell float control for these arms. A pin in normal mode can be read by its own TESTP, so the float control can move to P6.
- **(b) Treat the ADC as the instrument.** Compare P4's density in each cell against R-GIO/R-VIO-style rail references measured in the same run, with the same loading premise as a control.
- **Either way:** pre-register, in the header and the legend, that a constant-0 read state in an ADC-mode cell is NOT SEPARABLE, never L. Add a §7 hand-trace for "ADC gated off" and one for "ADC running".

The other three mode arms (`%11011`, `%11101`, `%11111`) and the DOC cells use M = 0. They are not affected.

### SF1 — SHOULD FIX: the M3a headline counts Z < X from mechanisms other than the late first period the served line asks about

**Where:** S1120-1130 (`m3lt` scans every recorded z), S1198, S1214-1216, S1236-1243.

The served line (`sp/…10101…:41`) is "whether Z can be less than X **when the first period starts after the measurement begins**". The headline "Z CAN BE LESS THAN X (seen in n of m arms)" counts an arm if **any** of z1..z4 is below X, in **any** Y. That mixes three things:
- **Y = `%01` and `%10` arms.** Rise-to-edge and edge-to-rise on one pin leave gaps between periods. EF-097's raw log (design §2: X = 2600, Z = 126 rise→edge) already shows Z far below X from gaps. These arms carry Z < X by construction, so the headline cannot come out "Z ≥ X".
- **z2..z4.** These can fall below X only through a restart on the RDPIN acknowledge (risk 3, EF-015). That is a different mechanism.
- **z1 of the Y = `%00` late arms (L and LL) against E.** This is the case the served line asks about.

**Fix:** report the three separately. The headline should be z1 of the Y = `%00` arms (E, L, LL). Add a line "Z < X in z2..z4 (Y=%00)" and a characterization line "Z < X, Y=%01..%11 (gap modes)". Pre-register all three in the header (S128-136).

### SF2 — SHOULD FIX: the Y = `%00` model verdict ignores an arm that reads OTHER

**Where:** S1199, S1222-1228, S1244-1255.

`n00` counts only the arms that read W, P, WA or WB. An arm whose z1 fits **neither** model (Q_OT, a real result against both) is dropped silently. Example: E reads W, LL reads WA, and L reads OTHER. The verdict prints "X COUNTS WALL CLOCKS FROM THE START, an empty measurement completes". **Fix:** any read Y = `%00` arm in OTHER should turn the verdict into "MIXED / OTHER, see arms" and name the arm. (NOT SEPARABLE arms may stay excluded, since they are non-results.)

### SF3 — SHOULD FIX: M4 prints "DRIVES" for a level the rig cannot tell from a pull

**Where:** S99-100, S105-108, S335 (legend), S714-724, S775.

Classes H and L mean "the pad ignores the pre-charge". A 15 kΩ pull reads the same as a strong drive (risk 1; header S157 "drive strength (a 15k pull reads as driven)"). `%11011` in host mode documents "two 15k pull-downs" at IDLE (SD:4583, :4599). Its TT `%00` "sniffer" cells (SD:4579 "disable the output drive") can therefore read L and print **"DRIVES WITH TT=%00"** for a pull. The KB would then say that USB drives the pins in reset. The VO's stated concern is glitching a live bus, and a pull is not a drive. **Fix:** name the classes "HELD HIGH / HELD LOW (drive or pull; strength not measured)", and the patterns to match ("TT=%01 HOLDS LOW REGARDLESS OF OUT", "HELD WITH TT=%00"). Text only.

### SF4 — SHOULD FIX: the O-F label reads the charge left on the pad by the arm before it

**Where:** S1408-1419, arm S1819 (after O-L, S1818, which drives P4's pad low).

O-F leaves P4 undriven. The arm before it (O-L) drove P4's pad low, and PINCLEAR then floats the pad at 0 V, so O-F will most likely print "DIGITAL LOW". That is a recognised label for an order artefact. O-F is in no VO discriminator. **Fix:** either print O-F raw only (no label), or pre-charge it both ways as M4 does and label only on agreement.

### SF5 — SHOULD FIX: the input-mode reading never checks that the R-1X references sit at the rails

**Where:** S1348-1353, S1422-1437.

R-1XH/R-1XL are the "input mode set, pad at a known rail" references. Nothing checks that the pad really was at the rail; the only guard is `|R-1XH − DH| < 12` → NOT SEPARABLE. The run already measures the in-run truth: the 1x reading of a rail-driven pad should equal R-VIO (high) and R-GIO (low) within the ADC's spread. **Fix:** add the premise `|R-1XH − R-VIO| ≤ 12` and `|R-1XL − R-GIO| ≤ 12`, else that side reads NOT SEPARABLE. Register it in the header (S138-140). (A failed premise today ends in OTHER rather than a wrong NEEDED / NOT NEEDED, so this is not BLOCKING. But the reference should be proven, not assumed.)

### Notes

- **N1 — M5 scrub (S1971-1977).**
  - The scrub writes phase 0 with WXPIN **in reset**, which is the very act K tests.
  - It is still safe here. Every run stops within one base period of an overflow IN (fin2). With Y = 2^28 and a phase of 12·2^28, Z there is exactly 0. And N, A and K all go through the same scrub, so any leftover is common to them.
  - Writing the scrub's phase-0 WXPIN **after** DIRH, the act A proves in-run, would make the scrub independent of the question. This is optional.
- **N2 — M3a s band (S1141-1143; worker S2222-2235).**
  - `tb` is taken about 10 clocks before the TESTP that sees the rise, and there are 2-3 clocks of input pipeline. The true rise therefore sits about 7 clocks later than `[s1 − p − 4, s1 + 4]` assumes.
  - The E and L boundaries are 60+ clocks away (risk 4), so no reading changes. Widening `shi` to `s1 + 16` would make the NOT SEPARABLE rule honest.
- **N3 — the M3a control (S1175-1180) is model-free over W and P only.**
  - A "Z includes the lead time before the first rise, with a restart on RDPIN" behaviour would fail it and void M3a.
  - That fails loud, not wrong, and the behaviour is contrary to SD:4246 ("accumulates time within each period").
- **N4 — the M3b C-flag line (S1386-1407) and M9's BACK-TO-BACK/GAP (S1545) are characterization outside the VO discriminators.**
  - They are registered in the header. Neither reaches a cut question: the scope-mode C is documented (SD:4546), and M1 cut the undocumented C lines of other modes.
  - Keep them out of any headline.
- **N5 — the M9 verdict wording (S1553-1554).**
  - "NO MODEL MATCHES every read cell" also prints when a single cell fails and 30 match M0. It is literally true, and `nnm` is printed.
  - Consider "NO SINGLE MODEL FITS EVERY READ CELL (cells with no model: n)".
- **N6 — image tails.**
  - COGINIT loads `$000..$1F7` (SD:376), but the images are `$1F0` longs.
  - Image A's `$1F0..$1F7` are image B's first 8 longs (hub `$167C..`), and image B's are whatever follows `wb_pend`. No traced path reaches `$1F0`: `$1EF` jumps to the trap and no interrupt is enabled. So this is not a defect.
  - Padding to `$1F8` would close it (same as P-E N2).
  - The data registers (A `$0F2..$125`, B `$0CD..$106`) sit before the pad and are reachable only by a stray PC.
- **N7 — design §6 is incomplete for M5's `ok`.** It omits the FALSE assignments at S829 (N − A < 4B) and S831 (period mismatch). The code is two-sided; fix the table.
- **N8 — TX-S "ONE SHIFT" (S1036) cannot tell "shifted on its release rise" from "released at 0".**
  - TX-K− (S956, last = 1, the same sequence apart from the B selector) is the in-run proof that W1's LSB appears at release, so the reading stands.
  - `first` (raw) shows whether the 1 was caught. Any KB text should name TX-K− as the grounds.
- **N9 — the M9 cell-selection rule** (every model period ≥ 4 clocks, P0 ≤ 2^20) is stated only in design §5. It is applied in the static table S1826-1856, which I checked cell by cell: the 31 kept cells are exactly those the rule admits. Put the rule in the program header (S145-154) so the pre-registration is in the file.
- **N10 — the line buffer (S1675) truncates silently at 299 characters.** The longest line I could construct (the M4-CTL raw line) is about 205, so no line is at risk. A truncation marker would make any future overflow visible.

## Item-by-item

**1. Reachability.**
- Every pre-registered reading can be reached:
  - CTL PATH PASS/FAIL; the M4 classes and named patterns, NOT SEPARABLE, NO READING, and AS / NOT AS DOCUMENTED;
  - M5 KEPT, LOST, OTHER and NOT SEPARABLE;
  - TX-S, all five classes; RX, all nine;
  - M3a W, P, WA, WB, NS, OTHER and the verdict forms;
  - M3b ZERO, CONSTANT, VARY; NEEDED, NOT NEEDED, NOT SEPARABLE, OTHER;
  - M9 READING Mk, NO MODEL, UNRESOLVED.
- A wrong rig mostly reads as a non-result: a broken route fails CTL PATH; a dead source fails the M3a control; a broken B path fails TX-K+, RX-K+ or M9C.
- The exceptions:
  - B1: the ADC-mode M4 arms can print "DRIVES WITH TT=%00" from the read state of a gated-off ADC.
  - SF3: a pull prints as "DRIVES".
  - SF4: O-F's label reflects the previous arm.
  - SF1: the M3a headline is set by gap modes.
- Printed outside the VO discriminators: the C-flag lines, BACK-TO-BACK/GAP, and O-F (N4, SF4).

**2. Gate flags — each has both assignments (verified in the code):**

| Flag | TRUE | FALSE |
|---|---|---|
| `g_path` | S594 | S606, S610 |
| `g_m4` | S732 (`and g_path` S744) | S736, S739, S741, S743 |
| DOC `ag` / `cl` | S755 / S756 | S759 / S761 |
| M4 mode `ag` | S784 | S787 |
| M5 `ok` / `ag` | S817 / S818 | S821, S824, S826, S829, S831 / S833 |
| `g_tx` | S938 | S955, S957 |
| TX-S `ag`, RX `ag` | S964, S1005 | S967, S1008 |
| `g_rx` | S992 | S995, S997 |
| `g_m3a` | S1171 | S1178, S1180 |
| M3a arm `ag` | S1194 (AG_OK) | S1197 (AG_PREM), S1202 (AG_REP) |
| `g_adc` | S1298 | S1301, S1303 |
| `g_dig` | S1305 | S1308, S1310, S1312 |
| M3b `ag` | S1316 | S1320 |
| `g_m9` | S1472 | S1492 |
| M9 cell `ag` | S1522 | S1525 |

None is one-sided. Design §6 is short two M5 lines (N7).

**3. Controls.**
- **CTL-PATH:** five routes, each driven high and low, every repeat. It proves the effect and its absence for every A path the rig uses. The B paths are proven elsewhere: +1 by TX-K+ (and the M3a control), +2 by RX-K+, −1 by M9C.
- **M4 CTL:** the drive cells (0, 1) prove a drive overrides the opposite pre-charge. The Hi-Z cells (2, 3) and the in-cell P5 control prove, in the same run, that a released normal-mode pad holds its charge for the 41 µs window. So the "holds charge" premise **is** proven in-run, for M = 0 pads only. It is unproven for ADC-configured pads (B1).
- **M5:** N − A ≥ 4B proves that the after-DIRH phase write has an effect (A), against no phase (N). The overflow-period equality proves the three arms run alike. It is model-free.
- **M6:** TX-K+ (effect) / TX-K− (absence, and the W1 LSB at release); RX-K+ (effect) / RX-K− (absence). RX-b and RX-c add an in-run premise: the own pad follows OUT, 8/0 (S1056).
- **M3a:** model-free control (accepted, item 9). The premise c_pre = 0 proves the source is absent before a late start.
- **M3b:** `g_adc` (GIO/VIO separate, in range) and `g_dig` (constant, 128+ apart) prove the effect and the separation. The R-1X rail premise is missing (SF5).
- **M9C:** the expected value comes from the run's own GETCT toggle rate (like with like), over 4 to 10,000-clock periods. It proves the effect. There is no absence leg, and none is needed for numeric matching.

**4. State consumed early.**
- Cog 0 runs PINCLEAR before and after every run, and every worker clears its own pins in `wa_fin`/`wb_fin`.
- X and Y are rewritten by every run that uses them: M3a writes Y in reset (EF-097); M9 and M9C write WYPIN 0 / Y.
- RX's leftover Z (`$A5` from RX-K+) can be read only with IN high, and IN needs a complete new word.
- M5's leftover Z is 0 by construction (N1).
- RDPIN acknowledges are placed only where intended. M9C uses RQPIN. Every poll after an acknowledge waits more than 2 clocks.
- Pad charge: M4 sets it explicitly in every cell. TX-S's c_pre comes from a pad held low in reset. O-F inherits O-L's charge (SF4). RX-a's floating pad has unknown history, but no reading depends on its level.

**5. Model discrimination.**
- **M4:** float versus drive is decided by the pre-charge pair, and is sound for M = 0 pins. ADC pins: B1.
- **M5:** S = 1,200 clocks against a tolerance of B = 100. The pad reading separates for both modes: `%00110` N 800 versus A ≈ 0; `%00111` 1,600 versus 400.
- **M9:** for every one of the 31 cells, the four models are separated by far more than 2 × (X + 6), except M0 = M3 at X = 1, which the AND resolves. The tightest case is X = 1000, where M0 and M1 are 8,388 apart against 1,006. The cell-drop rule is applied in the static table and is not post hoc (N9).

**6. M6 additions.**
- RX-a is the VO's construction, and NOT OBSERVABLE is pre-registered as the VO states.
- RX-b keeps B = the own read state, with no B selector and A from P5. It supplies the B edge the VO's arm cannot get, so it stays inside VO-J-084.
- RX-c is the single-line case: A = B = the own pad, which is what a user gets by omitting the selectors on a MISO pin, with the own OUT standing in for the slave.
- Neither reaches M7 (no WXPIN mid-transfer) or M8 (one cog only).
- RX-b has no second driver on any pad: P4 is driven only by its own OUT, P5 and P6 by their own DRV, and P3 is an input.

**7. Like with like and images.**
- M5 N, A and K have the same instruction count (the `if_z wxpin` is skipped in N and K).
- M9C is self-calibrated.
- No hub access falls in any timed loop, so there is no hub-phase pairing to do.
- Executable at start: `wa_ent` / `wb_ent` only. JMPREL is bounds-checked against NKA / NKB and traps.
- Pads verified in the hub dump. Image tails: N6.

**8. Pins.**
- Only P3..P6 are written, all by immediates.
- `selok` (S421-433) decodes AAAA and BBBB correctly, with `x100` = the OUT bit and offset 0. It is applied to every arm word, every M4 control word and every worker constant.
- Every selector stays inside P3..P6: P3+1, P4+1, P4+2, P5−1, P6−1.
- TT `1x` (OTHER) is never used, so the pairs P2/P3 and P6/P7 are never coupled. USB uses only the P4/P5 pair.
- Observers P3 and P6 are DIR 0 whenever they observe. P6 is driven only in CTL-PATH route 5 and in RX, when nothing observes it.
- No DIR or OUT conflict.

**9. Deviations and risks, ruled.**

*Deviations:*
- **P3 as P4's observer:** accepted. One route serves every family, and CTL-PATH proves it. But it reads P4's read state, which is B1's cause for the ADC modes.
- **The model-free M3a control:** accepted. The VO's "Z ≥ X with an early source" rests on the hypothesis, since W predicts z1 = 1,024 < X for E.
- **M9 via `%10011`:** accepted. It gives an exact N-period count, and M9C proves the chain.
- **M3b self-driven `P_ADC_1X` pad:** accepted. 1x measures the pad (S55:1469). The rail premise is needed (SF5).
- **RX-b and RX-c:** accepted (item 6).
- **`%11100` / `%11110` as conformance cells, not gates:** accepted. The plain cells prove visibility, and SD:4660 / :4714 have no EF behind them.

*The 12 open risks:*
1. **Float retention:** proven in-run for M = 0 pads. Not proven for ADC-configured pads (B1). Drive strength: SF3.
2. **Host-only USB:** accepted.
3. **RDPIN restart:** the control is accepted. The headline must not mix the mechanisms (SF1).
4. **s1 resolution:** accepted (N2).
5. **Y = `%01..%11`:** accepted as characterization, out of the headline (SF1).
6. **Digital reference:** accepted. It fails loud.
7. **One hung M3b run voids M3b:** accepted.
8. **M5 A restart:** accepted. It stays within the tolerance of B.
9. **TX-S ambiguity:** accepted (N8).
10. **M9 quantization:** accepted. The tolerance of X + 6 is justified.
11. **Hand-traced analysis:** I re-traced the data indices of every family against the worker's write order, and all agree. SF1, SF2, SF4 and SF5 are judging-logic gaps that tracing alone did not catch.
12. **Arm count:** accepted. `pins_ok` checks it.

**10. Time and scope.**
- **Run time:** about 5-6 s.
  - M9 is about 93 runs × 2-3 measurements of 2^22 clocks (2^23 at X = 1000), close to the design's 4.8 s. Under M1 the X = 1 cells double, adding about 0.7 s.
  - The other families total under 0.2 s.
- **Hang limit:** 400 ms is adequate.
  - M9's worst case is two windows of `m9to` ≈ 34 M clocks (170 ms). A timeout reads `ok` 0 → NO READING, not HUNG.
  - Every other run is under 0.1 M clocks, except M3b at about 0.21 M.
- **Scope:**
  - VO-J-082: covered, with SF1, SF2 and SF5.
  - VO-J-083 M5: covered.
  - VO-J-083 M4-out: covered for `%11011`, `%11101` and `%11111` (with SF3). **Not answered for `%11000`, `%11001` and `%11010` (B1).**
  - VO-J-084: covered.
  - VO-J-085: covered.
  - The claim is one board, P3..P6, and the VO's optional second pair (P32–P47) is not built, so the KB text must state that scope.
