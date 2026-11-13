# P-M Visit-4 rig review 1 (fresh reviewer, M4-only amendment)

**Verdict: NOT READY. One BLOCKING item (B1), with two printed strings.** The logic is sound:
- the builder fix and its in-run checks;
- the per-cell condition word;
- the gate order;
- the U/D shape classes;
- the layout.

Every requirement of `pm-second-read.md` B3 Q1 is met. B1 is about wording only. Two pre-registered reading names print more than the rig measures, against §11 and the design's own V4.10:
- (a) the ADC attribution line lacks "inferred";
- (b) the USB IDLE line prints "MATCHES" with no held rider.

These are the two lines the V4.5 predictions make most likely to print. Each fix is a string edit, a rebuild and a hash. A delta review of the two strings is enough. Seven NON-BLOCKING items follow. Five of them are comment or design-text only and leave the binary unchanged.

- **Rig:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pm-smart-pin-modes.spin2` (1,519 lines). `S<n>` is line n of this file.
- **Design:** `pm-design.md` §V4 (governs), §11 served-text constraints.
- **Compared with:** `git show 65e67b23:<rig>` (Visit 2). The worker loop is unchanged except for the condition-word block (S1407-1425) and its `wrlong` (S1447).
- **Build check:** copied to `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pm-rv4/` and built with `pnut-ts -d -l` (v1.55.12, build date 11/12/2026). Exit 0. **21,422 bytes, SHA-256 `8f86a0317510383bf5f6745821cc6e3daf9eb2cac2439102ac100eb8908debfb`**, the same as the design (§V4 Build row).
- **Listing check:**
  - DEBUG records 2 of 255; **DEBUG data 8 of 10,746 bytes**, far under the 5.8 KB proven.
  - `WA_ENT` hub `$484`, `XA_M4` cog `$024`, `WA_C2` `$069`, `WA_FIN` `$074`, `WA_TRAP` cog `$07E` (hub `$67C`: `wrlong wa_tv, ptra`), `HA_DONE` `$086`, `CA_W4` `$090`, `WA_END` = `WA_PAD` cog `$0A2` (hub `$70C`), `WA_PEND` cog `$1F8` (hub `$C64`).
  - Pad hex `7E 00 80 FD` (`$FD80_007E`, JMP #\`$07E`) runs from hub `$70C` to the last long at `$C60` (cog `$1F7`).
  - One image only: nothing else in cog RAM is executable at start except data longs that fall through to the pad.
  - The runtime layout checks compare like with like (hub `@` differences, not listing offsets):
    - S344: `@wa_pend - @wa_ent` = `$C64 - $484` = `$7E0` = `$1F8 * 4`, and `@wa_end - @wa_ent` = `$288` < `$7E0`;
    - S345: `$6C0 - $69C` = 36 = `(R_D - 1) * 4`;
    - S346: `$6D4 - $6C4` = 16 = `(CL - 1) * 4`.

    All pass on the board.
  - The condition-word `TESTB outa, #4` encodes D = `$1FC` (OUTA); `BITC` targets `ca_cd` = cog `$097` (listing `$580-$58C`).

## B3 Q1 fix requirements, checked

| # | Requirement | Status | Evidence |
|---|---|---|---|
| 1 | Builder parenthesised | **Met** | S477 `(o * F_OUT) \| (pr * F_PRE)`; S472 `w \| (tt * TT01)`. The precedence grep (below) finds no other mix. |
| 2 | Flag words {2,0,3,1} per TT built **and** checked in-run; `pins_ok` calls the builder itself; TT bit checked | **Met** | `pins_ok` S342-343 → `bldok` S349-372 → `m4build` S360, on the board before any run. Per cell, `bldok` checks:<ul><li>the TT field = `n >> 2` (S363);</li><li>the word without TT = the arm word (S363);</li><li>the flags = `m4want(n)` (S364), a `lookupz` of {`F_PRE`, 0, `F_OUT \| F_PRE`, `F_OUT`} = {2,0,3,1} (S391) that shares no arithmetic with the builder;</li><li>X (S364), the P5/P6 words of the arm's kind (S365-371), and the selectors (S372).</li></ul>The arm word carries no TT bits (S359). The bare Visit-2 form gives 0 ≠ `m4want(0)` = 2 at n = 0, so it prints RIG FAIL and nothing runs. |
| 3 | Pre-charge premise on every cell, refusing pairs that did not have opposite pre-charges | **Met** | The worker reads the pads after DIRL and OUTC, before any WRPIN (S1418-1425): P4 via P3, then P4, P5 and P6 by their own TESTP, all at WRPIN 0 except P3. `cdx` (S648-660) sets all four bits for a high pre-charge and none for a low one. `prem` (S662-671) needs equality. `cpair` gives P for either failing cell (S726-727). `pairfl` (S374-382) proves at start that every classified pair's intents are pre-high then pre-low with the other flags equal (S332-338). |
| 4 | Flags printed; OUT readback | **Met** | Condition word bits 0-2 hold the flags as read, 3-4 the TT, 5/6 the OUTA bits of P4/P5 (S1407-1417). `m4raw` prints it as `$xxx` and `!` on mismatch (S809-812). Note that the OUT readback echoes the OUTC of the same flag bit (S1404-1406), so it can fail only on a worker-code error, not on silicon. That is what B3 (2) asked for. |
| 5 | ADC TT=%00 class pre-registered by shape and tied to same-run M4R LOAD SEEN | **Met in logic; wording is B1(a)** | `c4` has new classes U (1024 / strictly inside) and D (strictly inside / 0) (S706-709). Attribution needs all of these (S1090):<ul><li>the class is U or D;</li><li>it equals `lr[OUT]`;</li><li>`lr` was set only after the route, ADC read-state, EXERCISED and repeat-agreement tests (S925-940);</li><li>the arm's P3 read state is C for that pair;</li><li>the arm's ADC line is a reading (`zv`).</li></ul>The class comes from no numeric band. |
| 6 | Builder worked trace in the design; new build and hash; design entry; delta review | **Met** | V4.6 trace checked by hand: cells 0-7 intended words `$782 $000 $7E3 $061 $78A $008 $7EB $069`; CTL `$065 $786 $782 $000`, DOC `$7EB $069 $78A $008`. Build and hash as above. This file is the delta review. |
| (h),(i) | Loading and DOC fold in as premise and controls | **Met** | `m4load` S895-941; `m4doc` S943-975 with P5/P6 float controls and the rider. |

## Hand traces (my own, through the code)

**ADC cell pair, `%11000`, pair 0 (cells 0/1, TT00 OUT 0), Visit-2-like values.**
- Builder: n = 1 is tt 0, o 0, pr 0. P4 `$0011_8030`, P5 `W_5B` `$0004_0000`, P6 0, X 7, flags 0.
- Worker: C = 0 (S1396), so DRVC drives P4, P5 and P6 low. DIRL, then OUTC with C = 0. The condition word is `$000`, and `cdx` = `m4want(1)` = 0 | 0 << 3 = `$000`, so `prem` holds.
- Cell 0 records `592/1024/1024 $782`, cell 1 `491/530/0 $000`.
- `cpair(…,0,O_P5,K_P6)`: P6 is owned (1024 for `F_PRE`, 0 for none), so `c4(1024, 530)` = U.
- `zpat` pair 0: 592 and 491 are both inside, so C.
- With `lr[0]` = U and every pair C, U becomes A. Pairs 2/3 read L / H (TT01 OUT 0 / OUT 1 on P5), and pair 1 is U with `lr[1]` = U.
- m = `$8812` prints "TT=%00 THE ADC INPUT MOVES THE FLOATING PAD (as M4R); TT=%01 HOLDS THE PAD AT OUT [held = drive, pull or ADC input load, …]". That is the expected headline, and the wording of B1(a).

**USB-pair cell pair, `%11011-hFS`, pair 3 (cells 6/7, TT01 OUT 1).**
- Builder: P4 = P5 = `$76`, P6 `$7000_0000`, X `$CF5C`, flags 3 / 1.
- Cell 6 condition word: 1 << 3 | 3 | `$060` | `$780` = `$7EB` = `cdx`. Cell 7: `$069`.
- `k` = 0 (S1029), so there is no float control and the premise readbacks stand in. DM is `c4` on P3 and DP is `c4` on P6.
- `usbidle`: vt = `$CF5C >> 14 & 3` = 3, so e4 = e5 = `$11` (S1131-1132).
- TT01 is `q & $FF` and TT00 is `(q >> 8) & $FF`, the right nibbles (S1143-1145).
- Device FS (vt 1) expects DM `$00`, DP `$22`. Device LS (vt 0) expects DM `$22`, DP `$00`. Both agree with SD:4583-4585. FLOATS BOTH (`$00`/`$00`) is disjoint from every expected IDLE pattern.

**Serial cell pair, `%11101`, pairs 0-3.**
- P4 `$3A` / `$7A`, P5 0, P6 0, X 7. Pair 0 condition words are `$782` / `$000`.
- TT00 output is disabled (SD:3796). P3 reads 1024 / 0, and P5 and P6 own their pre-charge, so the pair is F. Pair 1 (OUT 1) is also F.
- TT01 (SD:3797, :3804; `%11101` is not overridden): pair 2 is 0/0 = L and pair 3 is 1024/1024 = H.
- q = `$0012` prints "TT=%00 FLOATS; TT=%01 HOLDS THE PAD AT OUT = AS THE TT RULE [held = drive or pull, …]".
- Repeat 2 with pair 3 P3 1000/1024 gives X, so `m4pat` differs and the line reads NO READING (S1038-1040, S1054-1055): classes are compared, not raw counts.

**A cell whose condition word is wrong.**
- `%11000` cell 1, P5's pad reads back 1 after a low pre-charge. The word is `$200` against `$000`.
- The RAW line shows `…/0 $200!` (S811-812).
- `cpair` pair 0 gives P. In every repeat that is codes `P …`, so "NOT SEPARABLE (cell premise failed …)" (S1081-1082). In one repeat only, the codes differ, so NO READING.
- `zpat` also gives Z_P, so the ADC line reads NOT SEPARABLE or NO READING, and `zv` stays FALSE.
- The arm refuses. It does not misread.
- In CTL M4, any cell's `!` sets `g_m4` FALSE (S841-843). Every M4 line then prints RIG FAIL (S957-958, S998-999, S1050-1051), and M4R fails through `ok := g_m4` (S861).

**Controls can fail.**

| Control | Fails when |
|---|---|
| CTL PATH | any count other than 1024 / 0 (S577) |
| CTL M4 | any premise, P3 ≠ 1024 / 0 in cells 0/1, pair (2,3) not F, P5/P6 not their own pre-charge (S841-850) |
| M4R route | P5 not 1024 / 0 in cells 0/1/4/5, pair (2,3) not F, P3 ≠ P5 in 0-3, P6 (S867-877) |
| ADC read state | P3 at a rail, or high not above low (S884-888) |
| In-cell | `owned` exact own pre-charge (S683) |
| Premise | the condition word (S671) |

Every gate flag has a TRUE path (`ok := TRUE` S562; `g_m4 := g_path`; `g_m4r := g_m4`; `g_adcb := g_m4r`).

**Every pre-registered reading is reachable:** all nine `lpart` names (index `(x0 * 3) + x1` over F 0 / L 1 / H 2, S1117-1119), A A, OTHER; the four loading outcomes; DOC AS / NOT AS; ADC CCCC / IIII / ONLY WHERE C / OTHER (M) / NOT SEPARABLE (P); the three IDLE outcomes.

## Mechanical checks

- **Gate order.** `main` runs `path_judge` and then `m4_judge` (S305-306). `m4_judge` runs `m4ctlj`, `m4rj`, `m4load` ×2, `m4doc` ×2 and then the arms (S822-829). No verdict prints before its gate is computed; `lr[]` is set before `m4arm` reads it. The run-time HUNG/TRAP lines (S519-524) are execution status.
- **Precedence.** `grep -nE "(\*|//|[^/]/[^/]).*[&|^]|[&|^].*(\*|//|[^/]/[^/])"` finds S428, 472, 477, 642, 644, 742, 951, 952, 955 and 1258, all parenthesised. Spin2 also ranks `<< >>` (3) above `+ -` (8) (S55:443-466). `grep -nE "(<<|>>)[^()]*[+-]|[+-][^()]*(<<|>>)"` finds only comments (S738, 763, 774). `STEP_CLK = _clkfreq / 1000 * 400` (S266) is one priority level, left to right: 80,000,000.
- **Every printed field has a reading:**
  - PATH counts;
  - CTL cells 0-3 (P3/P5/P6) and 4-11 (P3 DOC, P5/P6 DOC controls);
  - M4R 0-3 (P3 = P5, P5 route, P6), 4/5 (P3 ADC gate, P5 route, P6), 6-9 (P3 EXERCISED, P5 loading, P6);
  - mode arms: ADC P3 (`zpat`) / P5 / P6; USB P3 / `-` / P6; M = 0 P3 / P5 / P6;
  - every condition word;
  - the loading line's repeat-1 echo (V4.5).

  I found **no unjudged field**. The 512-read halves are not printed (ruling).
- **Repeat rules compare classes, never raw counts:** `m4pat`, `zpat`, `m4load` `ag`, `m4doc` `ag`. M4R's `P3 = P5` (S876) is an exact count equality in the plain cells. It adds no fragility beyond pair (2,3) = F, which already needs exact 1024 / 0.
- **Line lengths.** The longest normal line is a CTL raw line: 13 + 12 × 21 ≈ 265 characters. A hung CTL raw line (SENT totals 48,316, cd `E5E!`) is about 305, under `LB_N` 400. Visit 2's longest logged line was 260 including the timestamp (`debug_261113-102930.log` L30), so lines of this length have already passed through the terminal. The output is 72 lines, as V4.9 counts.
- **Pins.** P3-P6 only, by immediates `#PN_*` or registers loaded from them (S1356-1362). `selok` covers every word against its pin (S327, S401). `PINCLEAR(P3 addpins 3)` before and after every run and at the end. These are bench-free pins.
- **Source comments.** No task ids, sprint names, visits, rounds or test results (grep of `visit|round|review|sprint|task|F-NNN|defect|fixed|previous|…`). EF-071 is cited as a source; see N5 for its wording.

## Known defect classes (`feedback_skill_evolution_candidates.md`, last PLANNING GAP entries)

| Class | Status here |
|---|---|
| Hub-phase pairing (P-L) | n/a: no hub-timed case; every timed loop runs from cog RAM. |
| Flag with no TRUE assignment (P-C) | Clear (above). |
| Control that cannot fail / consumed flag (P-K, P-D) | Clear: every observer is a plain-mode TESTP of an A or B low-level input; no smart IN is read. |
| Runtime layout check vs listing offsets (P-K) | Clear: differences of `@` hub addresses, evaluated above. |
| Foreign executable code in the image (P-K F21) | Clear: one image, trap pad to `$1F7`. |
| Reference not checked in-run (P-E) | Clear: `lr[]` is gated by the route, the ADC read state, EXERCISED and repeat agreement. The IDLE expectations are SD text, not a measured reference. |
| Verdict before gate (P-N) | Clear. |
| Exact equality of a quantised magnitude across repeats (P-G) | Clear: classes. |
| Header rule vs table (P-M grid) | Clear: 9 mode arms in the header, `NM4` = 9, and 9 `F_M4` rows; 12 / 10 / 8 cells. |
| Spin2 precedence; condition word printed and checked; in-cell control per condition (P-M S571) | Clear (above). The USB pair's in-cell control is the premise readbacks. P5's retention is in CTL M4 cells 0-3 (accepted, V4.10 risk 1). |

## Findings

### B1 — BLOCKING: two printed reading names claim more than the rig measures (§11 last item; V4.10)

The brief asks that wording the readings print obey §11: the HELD rider, never "drives", and "inferred". "Drives" appears only for normal-mode DIRH controls, and the pin lines and DOC lines carry the rider. Two strings break the constraints.

**(a) The ADC attribution has no "inferred".** S1113 prints `THE ADC INPUT MOVES THE FLOATING PAD (as M4R)`; header S134-137 pre-registers the same name.
- The reading attributes a smart-mode-in-reset U/D to the ADC input because its class equals M4R's normal-mode class (S1090).
- The rig cannot separate "the ADC input moves the pad" from "something else in the smart ADC mode in reset moves it the same way". The smart mode in reset is not the state M4R measured (§11 round 3; V4.10 risk 4).
- §11's last item requires *inferred* where M4R is used to explain a smart-mode result. V4.10 says "any served use says the attribution is inferred".
- This is the expected headline of all three ADC arms (V4.5 prediction; Visit-2 rows `%11000`-`%11010` at TT00 read 1024 / 522-530, the same shape as M4R). The program's own verdict would then be a sentence the record cannot carry as printed. §1.5.3 does not allow the reader to reword a withheld or over-wide program verdict from the raw lines.
- **Fix:** S1113 → `string("THE FLOATING PAD MOVES AS M4R'S NORMAL-MODE ADC INPUT MOVED IT (attribution inferred; no hold claimed)")`, and the same name in header S134-137 and design V4.5 / V4.7. The line stays under 400 characters: the ADC pin line is about 230 characters with it.

**(b) The USB IDLE line prints "MATCHES THE IDLE STATE" beside the SD's "pulled low / pulled high", with no held rider.**
- S1135-1137 prints `(host: DM and DP pulled low)`, and S1157 prints `MATCHES THE IDLE STATE`.
- A match is a class match (L/H/F). The rig does not measure the 15k / 1.5k resistors (§10 SF3; §11 "consistent with SD:4583's 15k host pull-downs, not 'measured as' them").
- V4.10 says: "An H or L there stays 'held (drive or pull)'. A served line may say … consistent with SD's IDLE state."
- The pin lines above carry the rider, but this line, the one a reader would quote for SD:4583, does not.
- **Fix:**
  - S1157 → `string("CONSISTENT WITH THE IDLE STATE [held = drive or pull, strength not measured]")`.
  - Prefix the S1136-1137 parentheticals with `SD: ` (for example `string("SD: host, DM and DP pulled low via 15k")`), so the resistor text reads as the source's statement.
  - Update header S149-152 and the design V4.5 row.

After (a) and (b): rebuild, record the new size and hash in §V4, and send a delta review of these strings only.

### N1 — NON-BLOCKING: the loading line asserts the premise state under a failed gate

S924 prints `premise EXERCISED (ADC converting)` or `NOT EXERCISED (ADC idle)` before the gate tests at S925-932. So a line can read "… premise EXERCISED (ADC converting) -> RIG FAIL (P3 ADC read state not proven)":
- EXERCISED rests on P3 being the ADC's bits, which `g_adcb` just failed to show;
- in a hung run, "ADC idle" comes from SENT totals.

**Fix:** print the EXERCISED / NOT EXERCISED clause only when `g_m4r and g_adcb and ag` hold. Otherwise print the raw echo and the non-result.

### N2 — NON-BLOCKING: the IDLE line labels a rig failure "NO READING"

When `g_m4` or the ADC route fails, `v4`/`v5` stay FALSE (S1049-1053). `usbidle` then prints "NO READING (a pin line above is not a reading)" (S1139-1140), but the cause is RIG FAIL.

**Fix:** pass `g_m4` in, or test it in `usbidle`, and print `RIG FAIL` when it is FALSE.

### N3 — NON-BLOCKING: OUT-named readings print on `%11011` lines without the override note

`%11011` overrides OUT (SD:3843). Header S139-140 says that there "the OUT names describe the cells only". The printed pin lines still use "HOLDS THE PAD AT OUT" and can append "= AS THE TT RULE" (S1097-1098). For an overridden mode, SD:3804's rule is SMART, not OUT, drives. So an F F L H on the pair would print "AS THE TT RULE" for a pattern that is, if anything, *not* the documented rule for a `*` mode.

**Fix:** in `lname4`, suppress " = AS THE TT RULE" when the arm is the pair. On pair pin lines, append " (OUT overridden, SD:3843: OUT names the cell)". Pass `ap(a, 2)` in.

### N4 — NON-BLOCKING: the TT00 USB oracle omits SD:4579

SD:4579 says D data `%0_11011_0` (TT00, `P_USB_PAIR` alone) "will disable the output drive and effectively create a USB 'sniffer'". So at TT00 the documented expectation is no drive, whatever SD:4583 says about IDLE. The IDLE line's TT00 half is still a valid characterization (FLOATS BOTH / CONSISTENT / DIFFERS). But:
- the header (S149-152) and V4.5 cite only SD:4581-4583;
- V4.5's stated prediction ("would make SD:4583's host pull-downs not active in reset with this X") applies to TT01 only. At TT00, FLOATS agrees with SD:4579.

**Fix (comment and design only, binary unchanged):** add SD:4579 to header S149-152 and V4.5. Scope the prediction to TT01.

### N5 — NON-BLOCKING: the header widens EF-071

S45-47: "a pin in an ADC or DAC mode, read through a neighbour's relative A selector, gives the ADC's bits". EF-071 (ledger :1084-1096) measured a **DAC smart mode** (`test-so9-dac-mode-adc-enable`, `$0014_0002` / `$0014_0042`). The ADC-mode case is what M4R cells 4/5 prove in-run, in normal mode. The smart ADC modes are assumed (V4.10 risk 8).

**Fix (comment only):** "EF-071: a pin in a DAC smart mode … gives the ADC's bits; the rig proves the same for `P_ADC_1X` in normal mode in-run (M4R cells 4/5)".

### N6 — NON-BLOCKING: the design's S-line references are one low

The pairs (design → actual):
- builder S476 → S477;
- `bldok` S348 → S349;
- `pairfl` S373 → S374;
- `cdx` S647 → S648;
- `prem` S661 → S662;
- `owned` S672 → S673;
- `cpair` S712 → S713.

The worker range in V4.3 row 3 is cited as S1389-1449. The cell loop is S1390-1454.

**Fix:** correct the references in V4.3 / V4.4 when §V4 is updated for B1's new hash.

### N7 — NON-BLOCKING: name the in-run evidence for the read-state routes under a smart M = 0 word

The M = 0 arms and the USB pair read P4 through P3 (and P5 through P6) while the observed pin is in a smart mode. The DOC cells are in-run evidence for the P3 side:
- they put `%11100|P_OE` and `%11110|P_OE` (M = 0) on P4;
- Visit 2 read them on P3 as documented, L L / H H.

The P6-under-smart-P5 side (USB DP) has no in-run proof. It rests on the same mechanism.

**Fix (design text):** add both sentences to V4.10 risk 1.

## Not checked

- The analysis code was traced by hand, not executed; there is no emulator.
- The listing hex was decoded only for the pad, the trap, `jmprel` and the condition-word `TESTB`/`BITC` (`$580-$58C`). The rest of the worker matches Visit 2 by source diff, not by hex.
- SD:376 (COGINIT loads `$000-$1F7`) and the `jmp #$` encoding were taken from the earlier reviews and the Visit-2 run, not re-derived.
- The `flagcheck.lst` scratch build was not re-run. The order {2,0,3,1} was verified from S391, S469-477 and the Spin2 repeat semantics.

---

## Round 2 (delta review of `pm-design.md` §V4.11)

**Verdict: READY.** B1(a), B1(b) and N1-N7 are resolved, and the changes bring no new defect. One cosmetic note (N8) does not need a rebuild. `S<n>` below is line n of the **new** file (1,539 lines).

- **Build check:** the new source was copied to `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pm-rv4/r2.spin2` and built with `pnut-ts -d -l` (v1.55.12). Exit 0. **21,678 bytes, SHA-256 `3fc6edbeecfc6e222e4c5da4a50587d533963a75017fa9329b0b80cd8e16777c`**, the same as §V4's Build row. DEBUG: 2 records, 8 of 10,746 bytes.
- **What changed:** a `diff` of the round-1 and round-2 sources shows these changes and nothing else:
  - header comments S45-48, S137-140, S142-145, S155-165;
  - `m4load` S937-939;
  - the `lname4` signature and call (S1075, S1086, S1091, S1113-1117);
  - the `lpart` string S1131;
  - `usbidle` S1153-1159;
  - the `usbpart` string S1177.
- **The worker image is unchanged, byte for byte.**
  - The listing gives the same `WA_ENT` hub `$484`, `XA_M4` `$024`, `WA_TRAP` `$07E`, `WA_END` `$0A2` and `WA_PEND` `$1F8` / hub `$C64`.
  - In both `.bin` files the worker starts at byte 10,382, and `cmp -i 10382:10382 -n 2016` finds no difference.
  - Across the object's hub `$000-$483`, `cmp -l` finds differences only at bytes 149-218. Those are method-pointer entries, which moved because `lname4` and `usbidle` grew. The DAT tables (`clet`, `m4ctl`, `m4rt`, `arms`) are identical.

### Round-1 items, checked

| Id | Status | Evidence |
|---|---|---|
| B1(a) | **Fixed** | S1131 prints `THE FLOATING PAD MOVES AS M4R'S NORMAL-MODE ADC INPUT MOVED IT (attribution inferred; no hold claimed)`. The header pre-registration S137-140 has the same name and adds "M4R measured normal mode, not a smart mode in reset". V4.3 row 5 matches. No "THE ADC INPUT MOVES" text remains in the program or the design (grep), apart from the V4.11 change log. |
| B1(b) | **Fixed** | S1177 prints `CONSISTENT WITH THE IDLE STATE [held = drive or pull, strength not measured]`. The S1153 prefix and the S1154-1155 parentheticals read as SD's statement (`SD: host, DM and DP pulled low via 15k`, and so on). The rider is right on every CONSISTENT line, because every expected IDLE pattern has an H or an L: host L L, device FS DP H, device LS DM H. Header S155-163 and V4.5 match. |
| N1 | **Fixed** | S937-938: the premise clause prints only under `g_m4r and g_adcb and ag`, all booleans. Traced below. |
| N2 | **Fixed** | S1157-1158: `RIG FAIL` comes before the NO READING branch. Traced below. |
| N3 | **Fixed** | `lname4` takes `pair` (S1086), passed `pair` = `ap(a, 2)` at S1075. S1113-1116: on a pair line the override note prints and the TT-rule suffix cannot. The rider test (S1117-1122) is unchanged. Traced below. |
| N4 | **Fixed** | Header S161-163 cites SD:4579 (sniffer). V4.5's IDLE row and stated prediction limit the pull-down inference to TT01. |
| N5 | **Fixed** | Header S45-48 says "DAC smart mode", plus the in-run normal-mode proof (M4R cells 4/5). |
| N6 | **Fixed** | Every V4.3 and V4.11 S-line checked by grep against the new file: builder S490, `bldok` S362, `pairfl` S387, `cdx` S661, `prem` S675, `owned` S686, `cpair` S726, `.cell` S1410, condition block S1427-1445, `wrlong ca_cd` S1467, `djnz` S1474. All agree. |
| N7 | **Fixed** | V4.10 risk 1 names the DOC cells as the P3-side evidence and states that the P6 side has no proof of its own. |

### Traces of the changed branches

**N1, `m4load`.**
- **Gates pass, repeats agree, P3 inside:** "…, pad on P5 1024/528, premise EXERCISED (ADC converting) -> LOAD SEEN (class U): the ADC input moves a floating pad", and `lr[k]` = U.
- **Gates pass, repeats agree, P3 at a rail in some repeat:** "… premise NOT EXERCISED (ADC idle) -> NOT SEPARABLE". `lr[k]` stays −1.
- **`g_adcb` FALSE:** the clause is skipped: "…, pad on P5 1024/528 -> RIG FAIL (P3 ADC read state not proven)". The same holds for `g_m4r` FALSE ("RIG FAIL (route not proven)").
- **A hung repeat (`ag` FALSE):** the clause is skipped: "… -> NO READING (repeats disagree or a run hung)". No "ADC idle" is printed from SENT totals.
- The S939 ` -> ` prints in every case, so the line's form is fixed. The branch chain S940-955 is unchanged.

**N2, `usbidle`.**
- **`g_m4` FALSE:** "M4 %11011-hFS against the IDLE state of SD:4581-4583 (SD: host, DM and DP pulled low via 15k): RIG FAIL".
- **`g_m4` TRUE, a pin line not a reading** (P, N, or repeats disagree): "… NO READING (a pin line above is not a reading)". That label is now right, because the only remaining causes are non-results of the pin lines.
- **Both readings:** the TT01 and TT00 comparisons, unchanged.
- The USB arms carry no ADC flag, so `g_m4r` and `g_adcb` are rightly not tested here.

**N3, `lname4(pair)`.**
- **USB pair (`%11011-hFS` DM, `pair` = 1):**
  - Codes F F L H: m = `$0012`. The output is "TT=%00 FLOATS; TT=%01 HOLDS THE PAD AT OUT (OUT overridden, SD:3843: OUT names the cell) [held = drive or pull, strength not measured]". No "= AS THE TT RULE".
  - Codes F F F F: "TT=%00 FLOATS; TT=%01 FLOATS (OUT overridden, SD:3843: OUT names the cell)", with no rider.
  - `adc` = 0, so attribution cannot arise.
- **Non-pair (`%11101`, `pair` = 0):**
  - Codes F F L H: "TT=%00 FLOATS; TT=%01 HOLDS THE PAD AT OUT = AS THE TT RULE [held = drive or pull, strength not measured]", as in round 1.
  - An ADC arm (`pair` = 0, `adc` = 1) with m = `$8812`: "TT=%00 THE FLOATING PAD MOVES AS M4R'S NORMAL-MODE ADC INPUT MOVED IT (attribution inferred; no hold claimed); TT=%01 HOLDS THE PAD AT OUT [held = drive, pull or ADC input load, strength not measured]". m ≠ `$0012`, so there is no TT-rule suffix.

### Line lengths

`lc` (S1259-1270, unchanged; marker S1268) stores up to position 397 and writes `~` at 398 (`LB_N` 400). Worst cases, counted by hand:

| Line | Worst case | Length (chars) |
|---|---|---|
| USB IDLE line | device FS label (58), "CONSISTENT …" (76) at both TTs | ≈ 283 |
| ADC pin line | the attribution string (102) at both TTs, no rider (no L/H) | ≈ 263 |
| ADC pin line | attribution at TT00, a 36-character name and the 62-character ADC rider at TT01 | ≈ 259 |
| USB pin line | 36-character names at both TTs, the 47-character override note, the 46-character rider | ≈ 232 |
| CTL raw line (unchanged) | normal / hung | ≈ 265 / ≈ 305 |

All fit with more than 90 characters to spare. The builder's "about 330" is an over-estimate, on the safe side.

### N8 — NON-BLOCKING (cosmetic): `held :=hasn(…)` at S1117

The space after `:=` was lost in the edit. It compiles to the same code; the round-1 line read `held := hasn(…)`. Restore the space at the next edit of the file. A whitespace fix inside an expression should give byte-identical output, but rebuild and confirm the hash if it is made before the run.

### Not checked (round 2)

- The traces are by hand, as in round 1.
- Line lengths were counted by hand from the string literals, not measured from a run.
