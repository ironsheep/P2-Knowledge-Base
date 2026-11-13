# P-K cog lifecycle, Visit-1B re-run: first-reader analysis (2026-11-12)

First reader. Method: every cell derived from the raw `RAW` rows with the source header's pre-registered readings and gates (`S:113-272`); the program's own `VERDICT` lines were opened only afterwards, to compare.

Log (git-ignored; read with Read / `grep -a`; cited `L<n>`): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/logs/debug_261112-213740.log` (662 lines, 2026-11-12 21:37:40-43 local).
Program (cited `S<n>`): `.../campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`, commit `0550d36a` (the file is unmodified in the working tree). Rig fixes: `922c5b28` (AUG oracle, Goertzel priming, PAT/XMT set-ups and set-up check, F22 before F21 with censuses, F21 pad and separate record; its P-K amendments are in `engineering/analysis/2026-11-10-evidence-trust-v1-rig-design/pk-design.md` section 9) and `0550d36a` (layout check compares hub phase within the image).
Design: `pk-design.md` (above). Visit-1 analyses compared: `pk-analysis.md`, `pi-pk-second-read.md` (same folder as this file). Ledger entries compared: EF-145 .. EF-149 (`P2-EMPIRICAL-FINDINGS.md:2376-2435`), event premises EF-193 .. EF-197 (`:3004-3056`).
Rows answered: VO-J-059, VO-J-060, VO-J-070, VO-J-056.

## 0. Binary, board and counts

| Item | Value |
|---|---|
| Binary the log downloaded | `test-evidence-trust-pk-cog-lifecycle.bin`, **27,917 bytes** (L14, "Size: 27917 bytes"; checksum line L16 "SUCCESS"). **The log carries size only, no hash.** |
| Container file | `tests/test-evidence-trust-pk-cog-lifecycle.bin`, 27,917 bytes, SHA-256 `557dc6a20ba8c617517196b2f57be1c7af8bc558404fd139059e3c19ba8bb693` (`sha256sum`) |
| Rebuild here | `pnut-ts -d -l` v1.55.12 on a copy of the source in my own scratch dir (`/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pk-lst/pk.spin2`, output `pk.bin` / `pk.lst`): 27,917 bytes, SHA-256 `557dc6a2...bb8693`, **equal to the container file**. The dispatch states the v1.55.10 build is byte-identical; I had no v1.55.10 to check that. |
| Size match | log size = container size = rebuild size = RUN-SHEET-VISIT-1B.md table row 1 (27,917). Hash tie of the *downloaded* image to the container file is by size only. |
| Applicability stated for the drafts | Rev C P2, bare P2 Edge, 200 MHz (`_clkfreq`, 20 MHz crystal), pins P0..P2 and P32..P34 driven by the rig, nothing attached, `pnut-ts` v1.55.10 `-d` (dispatch / run sheet), 27,917 B, SHA-256 above, test cog 6, never-used baselines cogs 7 and 5. **Power-cycled before the load: from the dispatch (the operator's run), not from the log**, which prints only the conditional RAW NOTE (L27). Consistent with it, not proof: baseline LUT longs `$FD27_C4F9` / `$FD63_A81A` (not the rig's `$DA00_0071`), baseline pops all 0, evt `$0E`, GETXACC 0 in both baselines (L28-29), the first Goertzel burst of the program 63 terms (L30-31), 15 free locks at the start (L26). No stale-baseline line (`S:855-858`) printed. |
| Hub-phase layout check (`S:597`, fix `0550d36a`) | Passed (the program ran past `tables()`). Re-derived from log values alone: `@i_r00` = PTRB of every load row = `$19B0` (L30 field 28); `@tt_ent` `$25D8`, `@th_ent` `$25F4`, `@l_ent` `$2610` (L634). `($25D8 - $19B0) & $3F = $28` and `($25F4 - $19B0) & $3F = $04`, as `S:597` requires. The Visit-1 build had `@tt_ent - @i_r00` = `$BA8` (listing `$CD0` / `$128`): same value mod 64. |
| Lines | 662. `VERDICT` **351** (F03 242, F04 100, F22 6, F21 3). `NO READING` **19** (18 F04 CT1..3 + 1 F21 cog `$000`). `RIG FAIL` **6**, all six are the `MAP F04` legend text "9 RIG FAIL" (L526, 544, 561, 579, 597, 614); the 16 map values on each of those lines contain no 9 and no 20. No `HUNG`, `OTHER`, `UNSTABLE`, `INCONCLUSIVE`, `NOT SEPARABLE`, `DIFFERS` line. `RAW` 212 = 140 `RAW v` rows + 48 `xprime` + 4 `second pass` + 2 baselines + 1 NOTE + 2 legend + 7 F21 + 8 F22. |
| Rows | 140 `RAW v` rows, all with ok = held = `$FFFF_FFFF $FFFF_FFFF` (grep count 140; script check). 28 rows have src = 1 and all 28 are plain-jump rows. `dd` = 0 in all 140. |
| Gates | EF-113 gate `1` (L222). Baselines cog 7 (L28) and cog 5 (L29) agree on every compared item, are not stale, pops all 0, REP 1, skip `$FF`, evt `$0E`. |

Scripts (mine, in the scratch dir `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/`, run `python3 -I`): `pk1b_parse.py` (row parser, field order from `run1()` `S:828-844` and the legend L21), `pk1b_f03.py` (AUG, Goertzel, chain), `pk1b_f03b.py` (all F03 items, CT, skip/REP), `pk1b_stack_evt.py` (stack forms, CAUSE, EVT/NONE, per-flag derivation), `pk1b_f21.py`, `pk1b_f22.py`, `pk1b_counts.py`, `pk1b_trace.py` (field windows of the rows I hand-traced), `nonraw.py` (line filter).

Row layout, verified from the source (it did not change): fields 0 ok, 1 held, 2 dd, 3 src, 4-6 CT targets, 7-12 c0x c1x c2x c0y c1y c2y, 13 xto, 14 pin, 15 trd, 16-18 b1 b2 b3(= `recD[IR_BEAT]`), 19 leak, 20 bkd, 21.. the 39 captures (21 skm, 22 C, 23 Z, 24 PA, 25 PB, 26 Q, 27 PTRA, 28 PTRB, 29 bkz, 30 rep, 31 bkc, 32 bkcz, 33 stalli, 34 augd, 35 DIR, 36 OUT, 37 DIRB, 38 OUTB, 39 LUT, 40-47 pops, 48 xaccX, 49 xaccY, 50 trap, 51 evt, 52-57 cf1 t1 cf2 t2 cf3 t3, 58 ctst, 59 trap2) (`S:21-22` legend, `S:381-389`, `S:846-871`). New: a `RAW   xprime` line (X, Y) after each V_PAS row (48 lines). Log order: baselines L28-29; mode 0 rows L30-L109 (PAS sub 0 / sub 1 each 12 rows with an xprime line after each, then SKIP L78-85, REP L86-93, AUGS L94-101, AUGD L102-109), EVT L110-119 (JMP rows each followed by a `second pass` line, L111, 113), NONE L120-125; mode 1 the same shifted (PAS L126-L172, SKIP L174-181, REP L182-189, AUGS L190-197, AUGD L198-205, EVT L206-215 (second pass L207, 209), NONE L216-221). Gate L222; mode-0 verdicts L223-364; mode-1 verdicts L365-508; F04 L509-615; census L616; F22 L617-631; census L632; F21 L633-648; census L649; pool L650-657; PINS L658; END L659.

---

## 1. Summary

| Question | Cell | Printed verdict | Status here |
|---|---|---|---|
| Held 1: pending AUGS / AUGD after COGINIT | gate: plain jump, both modes | control rows read the dirty value: AUGS `$0B4B_4AFF` (L94, 95, 190, 191), AUGD `$0787_86A5` (L102, 103, 198, 199); no RIG FAIL | gate passed |
| | AUGS running, stopped, load (L304, 305) and no load (L447, 448) | CLEARED, never-used value `$FF` | **accepted** |
| | AUGD running, stopped, load (L307, 308) and no load (L450, 451) | CLEARED, `$A5` | **accepted** |
| | AUGS itself, load / no load (L306, 449) | NOT KEPT: cleared at the start or taken by the COGINIT, not told apart | accepted as that reading only |
| | AUGD itself, load / no load (L309, 452) | CLEARED | accepted, narrower than printed: same inseparability as AUGS (section 3.2) |
| Held 2: Goertzel after COGINIT, D[5] = 0 | model line X / Y (L310, 316) | RUNNING TOTALS | model premise now holds (priming works), **accepted** |
| | 10 verdicts RUN, STOP, SELF, STOP2, NSQ x X, Y (L311-315, 317-321) | KEPT (value = c2 + 2(c2 - c1)) | **accepted**, 24 of 24 rows fit |
| Held 3: F04 PAT, XMT | control pass 1 (JMP rows L110, 112, 206, 208) | all 16 flags set (`$0000_FFFF`) | gate passed |
| | pass 2 (L111, 113, 207, 209) | `$0000_000E`: PAT, XMT clear, not re-set by a sensor | gate passed |
| | set-up check (bkd), pin premise, ISR premise, V_NONE | bkd `$0800_FFFF` (bits 8, 10, 11 set) in 16 of 16 EVT rows; pin `%010`; ISR count 1; NONE `$0000` (12 of 12) | passed |
| | PAT x 6 cells, XMT x 6 cells (L518, 520, 536, 538, 553, 555, 571, 573, 589, 591, 606, 608) | KEPT | **accepted** |
| Held 4: F04 CT1, CT2, CT3 | 18 cells (L511-513, 529-531, 546-548, 564-566, 582-584, 599-601) | NO READING, its sensor sets it again after a poll | **still NO READING, by design; no release was seen** (section 2.4). Never counts toward a headline. |
| Held 5: F21 | ruler (L633) | pair 2, GETCT-SETQ-GETCT 4 | now a measurement |
| | load (L640) | RANGE 537 .. 544 | **accepted** |
| | no load, hub (L648) | RANGE 30 .. 37 | **accepted** |
| | no load, cog `$000` (L644) | NO READING, a launch never reported | **not a result**; foreign code in the cog (section 3.3), cause partly explained |
| Held 6: F22 | pool censuses (L26, 616, 632, 649, 656) | `$F/$7FFF`, `$F/$7FFF`, `$F/$7FFF`, **`$9/$7FC0`**, `$F/$7FFF` | the six-lock leak is **F21's** (section 2.6) |
| | control (L619) | passes in both runs | gate passed |
| | number x 3 (L622, 626, 630), hold x 3 (L623, 627, 631) | KEPT allocated; RELEASED | **accepted** |
| Rest | F03 per-item 204 lines, F04 flags, stack, CAUSE, PTRA | as EF-145 .. EF-149 | **reproduced** (section 6) |

A reading outside the pre-registered set: none among the accepted cells. In F21 the printed NO READING for the cog-`$000` form hides a second pre-registered condition that also fired (mark not the target's, `S:1569-1570`); see 3.3.

---

## 2. Per-item hand-trace

### 2.0 Gates first

* Row validity: 140 of 140 rows ok and held (L30-L221). Baselines L28-29 equal on skm `$FF`, C 0, Z 0, PA `$1A6E_00A1`, PB `$1A6E_00B1`, Q `$1F7`, REP 1, DIR/OUT/DIRB/OUTB 0, stalli 0, selectors 0, augd `$A5`, evt `$0E`, pops 0, xacc 0; LUT differs (`$FD27_C4F9`, `$FD63_A81A`) and equals neither the rig's `D_LUT` nor a dirty value. `hr` therefore TRUE for every item and no cell is INCONCLUSIVE (dirty value equals no baseline).
* EF-113 gate (`S:1140-1163`): DIR, OUT, C, Z, skip, REP CLEARED; PA, PB IMAGE; Q `$1F7`; LUT, CT1 KEPT; stack 1, 2, 1 for RUN, STOP, SELF, load, sub 0 and sub 1: derived from L34-L76 (script `pk1b_f03b.py`, `pk1b_stack_evt.py`); printed `1` at L222.
* Plain-jump (JMP) control per item: DIR 3, OUT 5, DIRB 6, OUTB 3, C 1 / Z 1 (sub 0), PA `$DA00_00A1`, PB `$DA00_00B1`, Q `$DA00_0051`, LUT `$DA00_0071`, stalli 1, selectors `$654` (bkcz `$0006_5402`, L30), skip `$0` (L78), REP `$A` (L86), pops `$5A00_0008 .. $5A00_0001` (L30). Same in mode 1.

### 2.1 Held 1: pending AUGS and AUGD (S:2244-2278, S:920-939, S:419-420)

Hand-trace of the oracle: `K_AUGS = $0B4B_4A00` (low nine bits zero), `augs #K_AUGS` queues K[31:9]; the reader's first `add i_skm,#1` gets `$0B4B_4A00 | 1`, the other seven add 2..128 = 254, so skm = `$0B4B_4A00 + 255 = $0B4B_4AFF`. AUGD: `K_AUGD | $A5 = $0787_8600 | $A5 = $0787_86A5`.

| Row | Line | skm / augd read | Held evidence (b1, b2) | Reading |
|---|---|---|---|---|
| AUGS JMP mode 0, rep 0 / 1 | L94, L95 | skm `$0B4B_4AFF` = expected | beat `$0515` -> `$061A` (+`$105` in 20 us), held TRUE | control passes |
| AUGS JMP mode 1 | L190, L191 | `$0B4B_4AFF` | same | control passes |
| AUGD JMP mode 0 / 1 | L102-103, L198-199 | augd `$0787_86A5` = expected | same | control passes |
| AUGS RUN, STOP, mode 0 | L96-99 | skm `$0000_00FF` (no augmentation) | `$0520` -> `$0625`, b3 `$0672` (RUN) / `$0649` (STOP) | CLEARED = baseline `$FF` |
| AUGS RUN, STOP, mode 1 | L192-195 | `$FF` | same | CLEARED |
| AUGD RUN, STOP, both modes | L104-107, L200-203 | augd `$0000_00A5` | same | CLEARED = baseline `$A5` |
| AUGS SELF, both modes | L100-101, L196-197 | `$FF` | b1 = b2 = sentinel (no hold: the self sequence is `augs; setq; coginit`) | NOT KEPT (pre-registered, `S:1057-1058`) |
| AUGD SELF, both modes | L108-109, L204-205 | `$A5` | sentinel | CLEARED |

The held premise for RUN / STOP is shown in every run: 100 us after READY the loop's beat is moving (b2 - b1 = `$105`, same step as the control's), so the AUGS / AUGD was queued while the loop ran; the control shows the same loop leaves the augmentation pending (it reaches the reader's first ADD / WRLUT augmented after the release by COGATN). The Visit-1 constants were the defect, as `pk-analysis.md` 3.1 said; the corrected ones make the control read `$0B4B_4AFF` / `$0787_86A5` exactly.

What this does and does not show. After a COGINIT by *another* cog (running, stopped), load or no load, the new program's first immediate S (AUGS) and first immediate D (AUGD) read unaugmented. After the cog's *own* COGINIT: no augmentation is seen, but the sequence is `AUGx; SETQ; COGINIT` and the control proves only that register-only ADD / WRLONG / POLLATN / JMP leave a pending AUGx; the SETQ and the COGINIT instruction themselves might take it. Documents: `cog_state.yaml:127` says SETQ does not affect a pending AUGS, not COGINIT. Both the AUGS and the AUGD self cells are therefore "none seen after a self COGINIT"; the rig names only the AUGS cell NOT KEPT (see 3.2). Stopped vs running are not separable (both CLEARED).

### 2.2 Held 2: Goertzel after COGINIT with D[5] = 0 (S:2501-2515, S:1184-1286)

Hand-trace, mode 0 row 1 (L30-L31; first Goertzel burst of the program): `xprime` X `$0000_07E0`, Y `$0000_03F0` = 63 x `$20` and 63 x `$10` (cosine byte 32, sine byte 16): a 64-clock burst holds 63 terms, the first burst after power-up (EF-070). c0x `$07E0` = xprime X (a GETXACC straight after a GETXACC reads the same: nothing cleared, EF-069 / EF-190); c1x `$0FE0`, c2x `$17E0`: steps `$800` = 64 terms (the 63 + the waiting term of the previous burst) and `$800`; Y: `$03F0`, `$07F0`, `$0BF0`, steps `$400`, `$400`. xaccX (field 48) `$27E0` = c2x + `$1000` (the third, 128-clock burst, 128 terms), xaccY `$13F0` = c2y + `$800`. Prediction c2 + 2(c2 - c1) = `$17E0` + `$1000` = `$27E0` = xaccX: KEPT.

Script check over all 48 PAS rows (24 per mode): xto = 0; c0 = xprime (X and Y); steps `$800`/`$800` and `$400`/`$400`; xacc = c2 + `$1000` / c2y + `$800`; **48 of 48 fit**. Chain: xprime of row n+1 minus xacc of row n = `$0000_0800` (X) / `$0000_0400` (Y) for all **47** consecutive PAS rows, including the step from the last mode-0 row (xacc `$0003_BFE0`, `$0001_DFF0`, L76) over about 70 intermediate rows of other variants (whose readers all read xacc `$0003_BFE0`, e.g. L78, L94, L110) to the first mode-1 row (xprime `$0003_C7E0`, `$0001_E3F0`, L126). So one running total ran on in cog 6 across the whole program, every COGSTOP and every COGINIT (load and no load) in it; both baselines read 0 (L28-29, fields 48-49).

Model lines: JMP row (rep 0, sub 0) c2 - c1 = c1 - c0 = `$800`: RUNNING TOTALS (L310, 316, 453, 459), derived the same. Verdict by scenario (X, Y): RUN, STOP, SELF, STOP2, NSQ all KEPT in both modes; my derivation equals L311-315, 317-321, 454-458, 460-464 (values `$0000_77E0`, `$0000_C7E0`, `$0001_17E0`, `$0001_67E0`, `$0001_B7E0` and Y `$3BF0`, `$63F0`, `$8BF0`, `$B3F0`, `$DBF0` in mode 0 are the rows' xacc: L34, 38, 42, 46, 50).

The Visit-1 diagnosis (3.2 of `pk-analysis.md`, EF-070) is confirmed by the same raw: the only 63-term step in the program is the priming burst of row 1; every later burst steps 64.

### 2.3 Held 3: F04 PAT and XMT (S:175-215, S:2545-2619, S:1409-1470)

Gate values, from the raw:

| Gate | Raw | Result |
|---|---|---|
| Pass 1 (JMP) reads the flag set | evt `$0000_FFFF` in L110, 112 (mode 0), L206, 208 (mode 1): bit 8 (PAT) = 1, bit 10 (XMT) = 1, and all 14 others | held |
| Pass 2 (about 5 ms later) reads it clear | second pass evt `$0000_000E` in L111, 113, 207, 209: only CT1..3 set | held (PAT, XMT not re-set by a sensor) |
| Pin premise (`S:1434`) | field 14 = `$0000_0002` (%010: low at SETPAT, high after cog 0's first move, low after its second) in all 16 EVT rows | held |
| ISR count (INT set-up) | field 15 = 1 in all 16 | held |
| Set-up check (`S:1438-1441`) | bkd (field 20) = `$0800_FFFF` in all 16 EVT rows: bits 8, 10 and 11 set after the set-ups, before the hold; the high `$0800_0000` is the SKIP-mode bit of GETBRK left from the earlier SKIP variant (as in Visit 1, not claimed) | held (no K_SUF) |
| V_NONE (same start, nothing set) | evt `$0000_0000` in 12 of 12 rows (L120-125, 216-221); cf1 = cf2 = cf3 = 0 | PAT, XMT not set by the start |

Restart rows, all of RUN, STOP, SELF x mode 0 / 1 x 2 reps (L114-119, L210-215): evt `$0000_1FFE`: INT 0, CT1..3 1, SE1..4 1, **PAT 1, FBW 1, XMT 1, XFI 1, XRO 1**, XRL 0, ATN 0, QMT 0. (Visit 1 read `$1AFE`: PAT 0, XMT 0.) PAT and XMT are KEPT: 12 of 12 restart rows each, 6 cells each. MAP lines: `2 15 15 15 1 1 1 1 1 1 1 1 1 2 2 2` in all six (L526, 544, 561, 579, 597, 614): derived by my script flag by flag (`pk1b_stack_evt.py`, "derived map") and equal.

How the flags were raised, so the reading is not a level artefact: the PAT pin starts low (cog 0 `pinlow`, `S:779-780`), `SETPAT mask = match = P0`, C = 0, Z = 1 (false now), cog 0 drives P0 high (the condition goes false -> true: EF-193), then low again and holds it low through the restart (`S:2577-2605`), so the match is gone at the restart and a level flag could not be re-set there. XMT: `SETXFRQ $8000_0000`, `XINIT $4000_0100` (256 rollovers), `XCONT $4000_0004` queued, `WAITX #400`: past the take-over (EF-196: first seen at 270 clocks) and the end. Both agree with EF-193 / EF-196 (not re-derived here).

What the V_NONE row excludes: that the start itself sets PAT / XMT (it reads 0 with `SETPAT #0,#1` never matching and `XINIT #0,#0`). It does not exclude a start that resets the SETPAT configuration to a state that matches *with the pin in the EVT rows' state* (pin low) while V_NONE's state does not; that is a not-tested corner (stated in the draft).

XFI and XRO: KEPT again (12 of 12 restart rows each; L521-522 ... L609-610), now after `XINIT 256 + XCONT 4`, a different route from EF-149's lone `XINIT $4000_0004` (EF-149 coverage). This is a **second observation by a new route; it does not supersede EF-149** and adds no wider claim.

### 2.4 Held 4: F04 CT1, CT2, CT3 (S:201-206, S:1444-1447)

Still NO READING (K_RESET), 18 cells. Release check, from the raw: the pass-2 control reads CT1..3 set (`$0000_000E`, L111, 113, 207, 209), so the `everd` rule returns K_RESET before the restart rows are read (`S:1446-1447`). Reading the restart rows anyway (not a result): evt bits 1..3 are 1 in all 12 restart rows (`$1FFE`); cf1 = cf2 = cf3 = 1 with the first poll finding the flag set at 6, 14 and 22 clocks after `ctst` in every EVT row, JMP and restart alike (`t - ctst` = [6, 14, 22], L110, 114, 116, 118 ...). That is the first poll of the CT window, one `POLLCTn` after the `i_polls` pass had already consumed the flag. **No release was seen**: the flag was never read clear after having been set, in any pass or restart. The V_NONE rows read all three clear (cf = 000) only because their targets were set `$4000_0000` ahead (the level `MSB of CT - CTn` is not yet 0). A cleared-at-start flag would be set again by its sensor within a clock or two, before the first poll about 100 clocks later, so this construction cannot read CT1..3 at all. These cells count toward no NONE / CLEAN / HOLDS headline.

### 2.5 Held 5: F21 (S:216-245, S:1513-1578, S:2626-2746)

Gate order in the rig: launcher finished, ruler pair = 2 and preamble = pair + 2, no hung launch, marks the target's, four launches per phase equal, values positive (`S:1563-1574`).

* Rulers (L633): ok 1, GETCT pair `$2` (EF-117), GETCT-SETQ-GETCT `$4` = 2 + `SETQ_CLK` 2 (CSV:337). Visit 1 read 0 here (3.4 of `pk-analysis.md`). Trace of the pad (L635, L636): `trec[8..10]` = `$0000_0000 $0000_0000 $AD60_2607`, not the untouched `$5E5E_5E5E`: other code ran in the target cog at some point in F21 (section 3.3). The rulers sit at `trec[12]`, `trec[13]` = `$2`, `$4` (L636), outside the stray writes, which is why they now read.
* Load form (L637-640): t1 - t0 per phase 0..7, four launches each equal: 545, 544, 543, 542, 541, 548, 547, 546 (`$221 .. $224` pattern, L637). Marks all `$7A6E_0001` (32 of 32, L638). Minus ruler 4: **541, 540, 539, 538, 537, 544, 543, 542** (L639), lo 537, hi 544 (L640). Eight consecutive values: a hub-rotation sawtooth in the launcher's `WAITX k`.
* Hub form (L645-648): 38, 37, 36, 35, 34, 41, 40, 39 x 4; marks all `$7A6E_0002` (32 of 32); minus 4: **34, 33, 32, 31, 30, 37, 36, 35** (L647), lo 30, hi 37.
* Load minus hub = 507 in each of the eight phases (541 - 34, 540 - 33, ..., 542 - 35): 504 loaded longs plus 3, as in Visit 1. **The raw t1 - t0 values equal Visit 1's exactly** (545 544 543 542 541 548 547 546 and 38 .. 34, 41 .. 39; `pk-analysis.md` 2.6), with a different binary and the same hub phase of the images within the image; only the ruler subtraction differs (Visit 1: 0; now 4).
* Cog `$000` form: section 3.3.

### 2.6 Held 6: F22 and the lock censuses (S:1582-1627, 1644-1796)

Censuses (the pool is 15: lock 15 is DEBUG's, L26): start L26 `$F / $7FFF`; before F22 L616 `$F / $7FFF`; between F22 and F21 L632 `$F / $7FFF`; **after F21 L649 `$9 / $7FC0`** (free locks 6..14 only, so 0..5 allocated); `repool2(TRUE)` then returned locks 0, 1, 2, 3, 4, 5 (L650-655); end L656 `$F / $7FFF` = start (L657).

Reading: nothing in F03/F04 (the 140 runs, the baselines) and nothing in F22 (its own `repool()` returns at the end of each run, `S:1702`) left the pool short; **F21 took locks 0..5 and did not return them**. In Visit 1, F21 ran before F22, which is why F22's first control found locks 0..5 gone (V1 `pk-analysis.md` 3.5). The cause of F22's Visit-1 RIG FAIL is therefore F21, not F22.

F22 itself, hand-traced (columns of L617 .. L629 per `S:1719`; op 1 = LK_RET, 0 = LK_HOLD, 2 = LK_SELF; n0 = 15, bit = lock 0):
* Control, two runs (L617, 618): worker cog 1, lock 0, newC 0, tryC 1, n1 = `$F`, m1 = `$7FFF`: lock 0 back in the census, `n1 == n0`, bit 0 in m1: control holds both runs (L619).
* Each step, two runs, identical (L620-621 COGSTOP by cog 0; L624-625 COGINIT of the running cog with an idle image; L628-629 the cog stops itself): lock 0, tryC 1 (worker holds it). Before the step: q0C 1 (taken), q0own 1 (= the worker, cog 1), try0 0 (cog 0's LOCKTRY fails), n1 = 14 = n0 - 1, m1 `$7FFE`: no-stop control holds (`okc` TRUE in 6 of 6). After the step: n2 = 14, m2 `$7FFE` (lock 0 still absent: **KEPT allocated**); q1C 0 (LOCKREL query: not taken: **RELEASED**), q1own 1 (the last owner, the worker), try1 1 (cog 0's LOCKTRY on lock 0 succeeded, then released), so KEPT and RELEASED are consistent (`S:1742`).
* Printed: L622-623, 626-627, 630-631 equal my derivation.

---

## 3. Non-result cells: diagnoses

### 3.1 CT1..CT3 (18 lines)

NO READING by design (2.4). Nothing to fix; no release seen.

### 3.2 AUGS / AUGD, self-restart cells (4 lines), and a rig asymmetry

AUGS itself prints NOT KEPT (L306, L449), AUGD itself prints CLEARED (L309, L452), but the two cells have the same construction (`AUGx; SETQ; COGINIT`, `S:2257-2260`, `S:2275-2278`) and the same inseparability: neither the SETQ nor the COGINIT is shown to leave a pending AUGx alone. `cls()` applies the NOT KEPT rewrite to IT_AUGS only (`S:1057`). The header text (`S:139-140`) states the inseparability for AUGS only. Rig defect of labelling, not of measurement; the drafts treat both self cells as "none seen after the cog's own COGINIT". For planning: either extend `S:1057` to IT_AUGD or document that the AUGD premise differs (it does not: `setq i_rec2` and `coginit i_id,i_img` carry registers in D as well).

### 3.3 F21 no load, cog `$000` (L641-644): NO READING, foreign code

Raw (L641-642, script `pk1b_f21.py`), 32 launches: 5 never reported (HUNG); of the 27 that did, 20 read an implausible t1 - t0 of about -5.05e8 (-504,567,179 first; the rest -504,767,523 .. -505,372,978), and consecutive ones step by 176..192 clocks, i.e. the same t1 minus a growing t0: the target wrote a **constant** to the slot, consistent with t1 = 0 (t0 of the first launch would then be 504,567,179 clocks = 2.52 s, the run's time at F21; the hub target's last CT stamp is 505,514,295, L636); 6 read small positive values (43, 74, 66, 42, 62, 62) with the **hub target's** mark `$7A6E_0002`; 1 read 30 with the target's own mark (phase 7, launch 1: the only launch that looks like a working `tt_ent`); marks over all 32: `$7A6E_0001` x 23 (20 constant-t1 launches, that one, and 2 hung), `$7A6E_0002` x 6, `$5E5E_5E5E` x 2 and **`$0000_0001` x 1** (phase 2, launch 1; with the two sentinel marks, the 3 hung launches of phase 2). Four mark values, two of them not this form's (`TT_MAGIC` = `$7A6E_0001`).

Printed: NO READING, a launch never reported (the hung test precedes the mark test, `S:1567-1570`). The pre-registered RIG FAIL "a mark is not the target's: other code answered" also holds (6 launches with the hub target's mark, 1 with `$0000_0001`); the printed line does not say so.

What I can establish from the numbers:
1. `$AD60_2607` (pad[2], `trec[10]`, L635/636) decodes with the CSV encoding (CSV:247, `EEEE 1101011 C0L DDDDDDDDD 000000111`): `EEEE` = `1010` (IF_Z), LOCKREL, C = 0, L = 0, D = `$13` = 19, i.e. **`IF_Z LOCKREL l_num`** with `l_num` at cog register 19 of `l_ent`'s own layout (`S:2751-2776`: rdlong 0, locknew 1, wrc 2, if_c jmp 3, locktry 4, wrc 5, cmp 6, **if_z lockrel 7**, if_z lockret 8, mov 9, add 10, setq 11, wrlong 12, 13, cmp 14, jmp 15, waitx 16, cogid 17, cogstop 18, `l_num` 19, `l_cn` 20, `l_ct` 21).
2. The F21 target image loaded with D[5] = 0 from `@tt_ent` is `tt_ent` (registers 0-4), `tt_t` 5, `tt_mg` 6, `th_ent` 7-13, then `l_ent` at registers 14.. (hub offsets `$D50`, `$D64`, `$D68`, `$D6C`, `$D88`; `@l_ent - @tt_ent` = `$38` = 14 longs, L634). So `l_ent[7]` = register 21 = `l_ct`'s *address* in the lock worker's own layout. `l_ent`'s `setq #2 / wrlong l_num, l_p` with `l_p` = `ptra + 8` (`LR_N * 4`) writes registers 19, 20, 21 to `ptra+8 .. +16`; under the F21 launcher `ptra` = `trec[6]`, so these land at `trec[8..10]`. The observed pad (0, 0, `$AD60_2607`) is exactly registers 19, 20 (lock number 0, C = 0) and register 21 (still the instruction word `IF_Z LOCKREL`) of that misplaced copy. The single mark `$0000_0001` is its `wrlong #1, ptra[LR_READY]` (`ptra[1]` = `trec[7]` = the slot's mark long).
3. Visit 1's three anomalies come from this one mechanism: the ruler `trec[8]` = 0 (`TR_OVH2`), `tout[0]` = `$AD60_2607` (`trec[10]`), and six locks 0..5 allocated and never returned (each stray `locknew` allocates one; the pool census after F21 is short by exactly 0..5, L649). The re-layout (`TR_OVH2` moved to `trec[13]`, pad at `trec[8..10]`, `tout` separate) removed the damage to the ruler and to `tout`, and the pad shows the writes now.
4. The accepted load and hub forms are not touched: their marks are the target's in 32 of 32 launches each, nothing hung, four equal per phase, and the load form ran before the cog-`$000` form; the hub form's raw equals Visit 1's. The pad cannot be dated within F21 (read once at the end); the only foreign mark `$0000_0001` is in the cog-`$000` form.

Not explained (recorded, not chased): why a cog started with D[5] = 1, S = 0 reaches registers 14.. at all, or runs with `tt_t` = 0 (t1 = 0), or executes `th_ent`'s bytes (the hub target's mark in 6 launches): `tt_ent` ends in `cogid tt_t / cogstop tt_t` (registers 3, 4) and `th_ent` (registers 7-13) ends in `cogstop` too, and the same D[5] = 1, S = 0 start worked in all 56 F03/F04 no-load rows. Phase dependence is visible (phases 0, 1, 4, 6, 7: mostly constant-t1 launches with mark `$7A6E_0001`; phases 2, 3, 5: the hub-mark values and the phase-2 hung launches), which suggests a timing-dependent start, but four launches per phase do not separate it. A bisecting version would (a) fill registers 7..39 of the F21 image with a distinct no-op pattern so that execution cannot reach `l_ent`, or (b) write a different mark from each of the first four instructions of `tt_ent`, so that the entry point is read, not inferred. Not done here.

### 3.4 Quantities that look unusual but are pre-registered results

* Q after a self COGINIT, no load (L408, row L138): Q `$0000_5F08` = PTRA = `@recR` = the SETQ value: the pre-registered "KEPT or equals the SETQ value, not separable" (`S:126-129`). Not a claim, as in EF-146. In the running, stopped, twice-stopped and no-SETQ rows of mode 1, Q = `$DA00_0051` = the value set (KEPT, separable from the SETQ value `$5F08`).
* Stack "address minus site NOT CONSTANT" (L330 etc.) and "CONSTANT, offset 2" for self (L346): pre-registered outcomes; the hold-site offset +1 at site A, +0 at site B stays unexplained, as EF-147 says.

---

## 4. Draft EF records

Placeholders `EF-NNN(a) .. (e)`; the next free id is EF-214, not allocated. Applicability common to all: Rev C P2 (silicon revision as the other 2026-11 entries), one board, bare P2 Edge, nothing attached, 200 MHz; `pnut-ts` v1.55.10 `-d` (a v1.55.12 rebuild is byte-identical, checked here); `.bin` 27,917 bytes, SHA-256 `557dc6a20ba8c617517196b2f57be1c7af8bc558404fd139059e3c19ba8bb693` (the log carries size only); log `debug_261112-213740` (2026-11-12); board power-cycled before the load (operator, per the dispatch / run sheet; the log shows only the conditional note); pins P0..P2 and P32..P34 driven by the rig; test cog 6; never-used baselines cogs 7 and 5. Support for all: single-run; re-derived by a second reader: **pending** (this is the first reader).

### EF-NNN(a) · A pending `AUGS` and a pending `AUGD` are gone after a `COGINIT` of a running cog and of a stopped cog, with D[5] = 0 and with D[5] = 1: the new program's first immediate S (AUGS) and first immediate D (AUGD) read unaugmented, as in a never-used cog; after a cog's own `COGINIT` neither augmentation was seen — `CONFIRMED`
*KB:* `architecture/cog_state.yaml` (`pending_augs.coginit`, `pending_augd.coginit`, lines 130-134, 149-153); `language/pasm2/augs.yaml`; `language/pasm2/augd.yaml`; `language/pasm2/coginit.yaml`
*Kind:* characterization
*Relation to the documents:* silent. `AUGS` / `AUGD` queue the upper 23 bits for the next `#S` / `#D` (`pasm2-manual-text.txt:5770`, `:5773`); the Silicon Doc treats an intervening ALTx and SETQ (`silicon-doc-text.txt:123-133`, `:2350-2351`) and says nothing of COGSTOP or COGINIT; searched `silicon-doc-text.txt` for AUGS / AUGD (lines 123, 129, 131-133, 2350, 2351, 3157-3166, 5427-5428, 5572) and `pasm2-manual-text.txt` COGINIT (`:1883-1911`). Served cells say "Not documented" (`cog_state.yaml:131-132`, `:150-151`).
*Applicability:* common, above.
*Coverage:* AUGS (`augs #$B4B_4A00` -> bits 31:9) or AUGD (`augd #$787_8600`) held in a loop of register-only instructions (ADD, WRLONG, POLLATN, an indirect JMP), 100 us before the restart; restarted by cog 0 (RUN: COGINIT of the running cog; STOP: COGSTOP then COGINIT) with D[5] = 0 (load) and D[5] = 1 (start at S = 0, no load); the cog itself (`AUGx; SETQ; COGINIT id,img`) in both modes; two repeats per cell (8 runs per variant per mode, the control included). **not tested:** the twice-stopped and no-SETQ restarts for AUG; a pending AUGx held across other instruction types (the self cell's SETQ and COGINIT are not shown to leave it pending); which of COGSTOP and COGINIT removes it (RUN and STOP both read cleared); AUGS / AUGD pending in hub execution; other cogs; pending ALT (not measurable, header "NOT MEASURED").
*Controls:* plain jump reads the augmentation: AUGS `$0B4B_4AFF`, AUGD `$0787_86A5` in 4 of 4 control rows each (L94-95, 190-191; L102-103, 198-199); the loop's beat moves in every RUN / STOP row (`$0520` -> `$0625`, 20 us); never-used cogs read `$FF` and `$A5`; the dirty values equal neither; EF-113 gate passed.
*Support:* single-run, 2 repeats per cell; re-derived by a second reader: pending.
*Verdicts:* execution completed · observation CLEARED (RUN, STOP) in 8 of 8 cells; self: no augmentation seen in 4 of 4 runs per variant (printed NOT KEPT for AUGS, CLEARED for AUGD) · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`; log `debug_261112-213740`, L94-109, 190-205, 304-309, 447-452.
*Result:* `VERDICT F03 pending AUGS running load (D[5]=0): CLEARED, the never-used cogs' value $0000_00FF` (and stopped, running / stopped no load); `VERDICT F03 pending AUGS itself load (D[5]=0): NOT KEPT: cleared at the start or taken by the COGINIT, not told apart $0000_00FF`; `VERDICT F03 pending AUGD running load (D[5]=0): CLEARED, the never-used cogs' value $0000_00A5`; raw L94 skm `$0B4B_4AFF`, L96 skm `$0000_00FF`, L102 augd `$0787_86A5`, L104 augd `$0000_00A5`.

### EF-NNN(b) · After a `COGINIT` with D[5] = 0 (a load) of a running cog, a stopped cog, a twice-stopped cog, the cog itself and a running cog with no `SETQ`, the Goertzel accumulators keep their running totals (24 of 24 rows), and the totals ran on in one cog across every stop and start of the program — `CONFIRMED`
*KB:* `architecture/cog_state.yaml` (`goertzel_accumulators.coginit`, lines 398-403, and `ended_by` line 397); `language/pasm2/getxacc.yaml`; `architecture/streamer/dds-goertzel.yaml`
*Kind:* characterization (extends EF-148 from D[5] = 1 to D[5] = 0; the idle-streamer no-clear is EF-069 / EF-056 / EF-190)
*Relation to the documents:* the accumulator-clearing part contradicts `silicon-doc-text.txt:1604` and CSV:289 ("clear accumulators") for the idle streamer, as EF-069 already records; silent on COGINIT (`cog_state.yaml:399-403`).
*Applicability:* common, above.
*Coverage:* SINC1 DDS/Goertzel, P0 driven high, base+0 summed, sine / cosine bytes `$10` / `$20`; one priming burst of 64 clocks (reads kept raw), then reads c0, c1, c2 around two equal 64-clock bursts, a third 128-clock burst left unread; the restarted reader reads the accumulators first thing; RUN, STOP, STOP2, SELF, NSQ with D[5] = 0, sub-variants 0 and 1, 2 repeats: 20 restart rows + 4 control rows = 24 of 24 fit (mode 1: the same 24, a second observation of EF-148). Across the program: xprime of each row = the previous row's reader value + `$800` / `$400` in 47 of 47 consecutive pairs, over about 70 other runs in cog 6. **not tested:** a different cog (every command ran in cog 6, so a per-cog accumulator cannot be told from a hub-wide one; never-used cogs 7 and 5 read 0 before any Goertzel use); a non-idle streamer at the COGINIT; SINC2; XZERO; the first-burst 63-term effect is EF-070's, seen here once in L30-31 and not claimed.
*Controls:* plain jump (4 rows) reads KEPT; the model line reads RUNNING TOTALS (c2 - c1 = c1 - c0 = `$800`) in both modes; the priming makes every measured burst have a predecessor; both baselines read 0 (L28-29).
*Support:* single-run, 24 rows per mode; re-derived by a second reader: pending.
*Verdicts:* execution completed · observation RUNNING TOTALS, KEPT · conformance violates the documented "clear accumulators" for the idle streamer (known, EF-069).
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261112-213740`, L30-77 (rows and xprime lines), L310-321.
*Result:* `VERDICT F03 Goertzel X model load (D[5]=0): RUNNING TOTALS: a read does not clear them, against CSV:289`; `... Goertzel X (cosine) running load (D[5]=0): KEPT, the value set before the COGINIT $0000_77E0`; row 1 (L30-31): xprime `$0000_07E0` / `$0000_03F0`, c0x `$0000_07E0`, c1x `$0000_0FE0`, c2x `$0000_17E0`, xaccX `$0000_27E0`; Y `$03F0 $07F0 $0BF0`, `$13F0`.

### EF-NNN(c) · A PAT flag raised by a pin transition into a `SETPAT` match (the pin then driven away), and an XMT flag raised by a queued `XCONT` taking over behind a 256-rollover `XINIT`, are still set after a `COGINIT` of a running cog, of a stopped cog and of the cog itself, with D[5] = 0 and with D[5] = 1 — `CONFIRMED`
*KB:* `architecture/event_system.yaml` (rows 8 and 10, lines 120-134, and the cog-start note lines 77-78); `architecture/cog_state.yaml` (`event_flags.coginit`, lines 196-200); `language/pasm2/setpat.yaml`; `language/pasm2/pollpat.yaml`; `language/pasm2/pollxmt.yaml`; `language/pasm2/xcont.yaml`
*Kind:* characterization (completes EF-149's flag list; PAT and XMT were its `not tested`)
*Relation to the documents:* silent. Only INT, XRL, ATN and QMT carry "Cleared on cog start" (`silicon-doc-text.txt:2129`, `:2195`, `:2202`, `:2209`); the PAT and XMT descriptions (`:2155-2162`, `:2172-2176`) have no cog-start statement (searched `Cleared on` in the Silicon Doc); served rows say "Not documented" (`event_system.yaml:124`, `:134`). The set-ups follow EF-193 (false -> true raises PAT) and EF-196 (a queued `XCONT` taking over raises XMT).
*Applicability:* common, above.
*Coverage:* PAT: P0 held low by cog 0, `SETPAT` mask = match = P0 with C = 0, Z = 1, cog 0 drives P0 high then low and holds it low through the restart (pin read `%010`); XMT: `SETXFRQ $8000_0000`, `XINIT $4000_0100`, `XCONT $4000_0004` queued, `WAITX #400`; the flag is proved set by `GETBRK WC` (bits 8; 10 and 11) after the set-up and before the hold; JMP (control), RUN, STOP, SELF; D[5] = 0 and 1; 2 repeats: 12 restart rows per flag. Same rows for the other 14 flags (EF-149, with the XFI / XRO route now `XINIT 256` + `XCONT 4`). **not tested:** STOP2 and NSQ for the event variant; a match still true at the restart (the rig removes it deliberately); a `SETPAT` mask / mode other than `INA == `; other XMT routes (EF-196 lists them); restart delays other than 100 us; whether the start resets the SETPAT or NCO configuration to a state that raises the flag only when the pin or streamer is in the EVT state (V_NONE excludes it for its own state only); other cogs.
*Controls:* pass 1 of the plain jump reads all 16 flags set (`$0000_FFFF`, 4 of 4 rows); pass 2, about 5 ms later, reads PAT and XMT clear (`$0000_000E`, 4 of 4): not set again by a sensor; pin premise `%010` and ISR count 1 in 16 of 16 EVT rows; set-up check bkd `$0800_FFFF` in 16 of 16; V_NONE reads `$0000_0000` in 12 of 12 rows; the four documented flags read CLEARED for STOP in both modes (the gate).
*Support:* single-run, 2 repeats per cell, identical in all 12 restart rows; re-derived by a second reader: pending.
*Verdicts:* execution completed · observation KEPT (PAT 12 of 12, XMT 12 of 12) · conformance not applicable (no documented claim).
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261112-213740`, L110-125, 206-221 (rows), L509-615 (verdicts and MAP lines).
*Result:* restart rows evt `$0000_1FFE` (12 of 12; Visit 1 `$0000_1AFE`); JMP pass 1 `$0000_FFFF`, pass 2 `$0000_000E`; `VERDICT F04 PAT running load (D[5]=0): KEPT, the value set before the COGINIT bit 1`; `VERDICT F04 XMT running load (D[5]=0): KEPT, the value set before the COGINIT bit 1` (and the same for stopped, itself, no load); `MAP F04 running load (D[5]=0) ... 2 15 15 15 1 1 1 1 1 1 1 1 1 2 2 2`.

### EF-NNN(d) · The target cog's first `GETCT` followed the start of a `COGINIT` by 537 to 544 clocks when it loads 504 longs from hub (D[5] = 0) and by 30 to 37 clocks when it starts at a hub address with D[5] = 1; the eight values of each form follow the launcher's phase against the hub rotation, the four launches of a phase are equal, and the load form is 507 clocks longer than the hub form in every phase — `CONFIRMED`
*KB:* `language/pasm2/coginit.yaml` (`target_start_time`, line 24); `language/spin2/methods/coginit.yaml` (line 131)
*Kind:* characterization
*Relation to the documents:* silent. CSV:258 gives the issuing cog's COGINIT cost ("2...9, +2 if result"), the PASM2 manual (`pasm2-manual-text.txt:1883-1911`) and the Silicon Doc (`:366-418`) give no clock count for the target's start; served pages say "Not documented" (`coginit.yaml:24`, `methods/coginit.yaml:131`).
*Applicability:* common, above; images at hub `$25D8` (load) and `$25F4` (hub target), within-image hub phase `$28` / `$04` mod 64 re-derived (section 0). Launcher: the lowest free cog (`COGEXEC_NEW`; not printed, probably cog 1).
*Coverage:* launcher: `RDLONG` (fixes its hub place), `WAITX k` for k = 0..7, `GETCT`, `SETQ`, `COGINIT`; target cog 6, first instruction `GETCT`, then writes the value and its mark and stops itself; 4 launches per phase, 8 phases = 32 per form; reported clocks = (t1 - t0) - the measured GETCT-SETQ-GETCT ruler (4). **not tested:** the no-load start at cog `$000` (NO READING, 3.3); other target or launcher cogs (hub-slot distance), other S alignments of the images, an S in LUT, a pair start, WC, a loaded image other than 504 longs, other clocks.
*Controls:* GETCT pair = 2 (EF-117), GETCT-SETQ-GETCT = 4 = pair + 2 (CSV:337); marks equal the target's in 32 of 32 launches per form; no launch hung; four launches equal in all 8 phases of each form; values positive; the images' hub phase within the image checked before the run.
*Support:* single-run, 4 launches x 8 phases per form; the raw values equal Visit 1's exactly (a different binary); re-derived by a second reader: pending.
*Verdicts:* execution completed · observation RANGE 537 .. 544 (load) and 30 .. 37 (hub) · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261112-213740`, L633-640, 645-648.
*Result:* `VERDICT F21 load: RANGE across the eight phases, clocks lo hi 537 544`; `VERDICT F21 no load, hub: RANGE across the eight phases, clocks lo hi 30 37`; `MAP F21 load clocks per phase 0..7 ... 541 540 539 538 537 544 543 542`; hub `34 33 32 31 30 37 36 35`; rulers `$0000_0002 $0000_0004`.

### EF-NNN(e) · After `COGSTOP` of a lock-holding cog by another cog, after `COGINIT` of it by another cog, and when it stops itself, the lock number stays allocated (the pool stays one short) and the hold is released (the `LOCKREL` query reads not taken and another cog's `LOCKTRY` succeeds) — `CONFIRMED`
*KB:* `architecture/locks.yaml` (`allocation.note`, line 64); `language/spin2/methods/cogstop.yaml` (lines 75-76, 102, 107); `language/pasm2/cogstop.yaml`; `language/pasm2/lockret.yaml`
*Kind:* characterization · conformance (the hold)
*Relation to the documents:* the hold agrees with `silicon-doc-text.txt:3688` and `:3698` ("implicitly released if the cog ... is stopped (COGSTOP) or restarted (COGINIT)"). The allocation: the documents name LOCKRET as the way to return a lock (`:3674`, `:3686`) and say nothing of COGSTOP or COGINIT returning the number (searched the Silicon Doc LOCKS section `:3673-3700`); `locks.yaml:64` says "Not documented". Served `cogstop.yaml:75-76` already states it as fact; this is its measurement.
*Applicability:* common, above; worker in cog 1.
*Coverage:* a worker (loaded with `COGINIT`, `l_ent`) takes a lock with `LOCKNEW` (always lock 0, 15 free) and holds it with `LOCKTRY`; steps: `COGSTOP` by cog 0, `COGINIT` of the worker with an idle image by cog 0, the worker `COGSTOP`s itself; each twice. **not tested:** a lock allocated but not held at the stop; several locks; a cog that did not allocate the lock; `COGSTOP` of a cog holding two locks; a restart of the cog by itself (the self step is a stop); other lock numbers; the lock-pool state after a reset.
*Controls:* pool whole before F22 (L616 `$F / $7FFF`); the returned-lock control (a worker `LOCKRET`s before stopping): lock 0 back in the census, 2 of 2 runs (L617-618, L619); the per-run no-stop control: `LOCKREL` query taken (C 1), owner = the worker (cog 1), cog 0's `LOCKTRY` fails, census 14 = n0 - 1 without bit 0: 6 of 6 runs; the two runs of a step agree; cog 0's `LOCKTRY` after the step succeeds (try1 = 1) as KEPT + RELEASED require.
*Support:* single-run, 2 runs per step; re-derived by a second reader: pending.
*Verdicts:* execution completed · observation lock number KEPT allocated, hold RELEASED, in 6 of 6 runs · conformance satisfies for the hold (SD:3688, :3698); allocation: documents silent.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261112-213740`, L616-632.
*Result:* `VERDICT F22 lock number COGSTOP by cog 0: KEPT allocated: the census stays one short`; `VERDICT F22 hold COGSTOP by cog 0: RELEASED, as SD:3688 and :3698 say` (and the same for `COGINIT of the running cog by cog 0` and `the cog stops itself`); raw `RAW F22 ... lock 0 ... n1 14 m1 $7FFE q1C 0 q1own 1 try1 1 n2 14 m2 $7FFE`.

No EF is drafted for CT1..3 (no reading), for the F21 cog-`$000` form (no reading) or for the F21 / lock-leak diagnosis (a rig finding, section 3.3).

---

## 5. Finding candidates against served YAML (candidates only)

1. `deliverables/ai/P2/architecture/cog_state.yaml:130-134` and `:149-153`: `pending_augs.coginit` / `pending_augd.coginit` "Not documented." -> fill from EF-NNN(a) (running and stopped cogs, both D[5]; self: none seen, not separated).
2. `cog_state.yaml:196-200` (`event_flags.coginit`) and `deliverables/ai/P2/architecture/event_system.yaml:77-78`, rows at `:104`, `:109`, `:114`, `:119`, `:129`, `:139`, `:144` (EF-149) and `:124` (PAT), `:134` (XMT) (EF-NNN(c)): "cleared_on_cog_start: Not documented" -> measured KEPT for SE1..4, PAT, FBW, XMT, XFI, XRO; CT1..3 rows `:89`, `:94`, `:99` stay "Not documented" (no reading).
3. `cog_state.yaml:397-403`: `goertzel_accumulators.coginit` "Not documented" / one fresh-cog cell -> EF-148 and EF-NNN(b). The first sentence of `ended_by` (`:397`, "GETXACC clears X and Y") still repeats the Silicon Doc statement that EF-069 and `getxacc.yaml` (`clear_only_during_goertzel_burst`) contradict (open since V1 candidate 5.1).
4. `deliverables/ai/P2/language/pasm2/coginit.yaml:24` and `deliverables/ai/P2/language/spin2/methods/coginit.yaml:131`: "Not documented: a clock count for the time from COGINIT to the target cog's first instruction" -> EF-NNN(d) fills it for the load form (537..544, to the target's first GETCT, issuing-cog launch at one of eight hub phases) and the hub form (30..37). Careful wording: the figure depends on an unmeasured launcher / target cog pair and image alignment; the no-load start at cog `$000` has no figure.
5. `deliverables/ai/P2/language/spin2/methods/cogstop.yaml:75-76`, `:102`, `:107` ("The lock's ALLOCATION does not go free ... LOCKNEW will not hand it out again", "every LOCKNEW needs a matching LOCKRET ... gone until reset", "its number stays permanently allocated") and `deliverables/ai/P2/architecture/locks.yaml:64` ("Not documented: whether stopping or restarting a cog also returns a lock to the pool"): EF-NNN(e) measures the allocation for a held lock (COGSTOP, COGINIT, self stop). The served text is now supported for the held-lock case; `locks.yaml:64` should say measured; "permanently ... until reset" and "sixteen leaks" go beyond the test (one lock, no reset tested): scope wording.
6. `deliverables/ai/P2/language/pasm2/coginit.yaml:5` ("A COGINIT that executes without a preceding SETQ also sets Q to zero"): still not exercised (the issuer is cog 0 and its Q is not read); PTRA zero with no SETQ re-confirmed twice (L365, L508: `ZERO, as SD:404 says`); target Q after an NSQ restart reads `$1F7` (load) or the value set (no load), no conflict. Open since V1 candidate 5.6.
7. Not a served-YAML finding but a rig defect for planning: the F21 target image is loaded as 504 longs that contain executable copies of `th_ent` and `l_ent` (3.3); the lock worker's code runs in the wrong place in the no-load cog-`$000` form. Fix routes in 3.3. Also `S:1057` (AUGS-only NOT KEPT, 3.2).

## 6. Agreement with EF-145 .. EF-149; supersession

Every Visit-1 reading is reproduced by this run (different binary: 27,917 B against 26,638 B), checked cell by cell from the raw (script `pk1b_f03b.py`: 132 item x scenario x mode groups derived and compared with the printed lines, 0 differences once the Q-itself value `$5F08` = `@recR` is read as the SETQ value; plus the CT, stack, CAUSE, PTRA, Goertzel, EVT rows individually):

| Entry | 1B reading | Agreement |
|---|---|---|
| EF-145 (DIR, OUT, DIRB, OUTB, C, Z, STALLI, selectors CLEARED; skip, REP CLEARED) | all CLEARED in RUN, STOP, STOP2, SELF, NSQ, both modes (skip / REP RUN, STOP, SELF); control dirty 3, 5, 6, 3, 1, 1, 1, `$654`, skip `$0`, REP `$A` | agrees |
| EF-146 (PA, PB, Q, LUT, CT, PTRA) | mode 0: PA `$1A6E_00A1`, PB `$1A6E_00B1`, Q `$1F7`; mode 1: PA `$DA00_00A1`, PB `$DA00_00B1`, Q `$DA00_0051` (RUN, STOP, STOP2, NSQ), Q SELF `$5F08` = SETQ value; LUT `$DA00_0071`; PTRA `$5F08` / 0 (NSQ); PTRB `$19B0` / 0. CT1..3 fire 17..39 clocks (D[5] = 0, restart rows; control 7..19) and 15..39 (D[5] = 1; control 7..19) after the target, cf = 1 | agrees (the ranges differ a little from EF-146's 15..37 / 7..39: a different binary; every cell is inside the 200-clock test) |
| EF-147 (stack) | forms 1 (RUN), 2 (STOP), 3 (STOP2), 1 (SELF), 1 (NSQ); entry `$C000_00A9` (site A + 1), `$0000_00AB` (site B + 0), self `$C000_00B2` / `$0000_00B5` (+ 2); entries after it 0; STOP2 one more than STOP | agrees, identical values |
| EF-148 (Goertzel D[5] = 1, 24 of 24) | mode 1: 24 of 24 fit RUNNING TOTALS, KEPT | agrees |
| EF-149 (INT, XRL, ATN, QMT CLEARED; SE1..4, FBW, XFI, XRO KEPT) | the same; restart evt `$1FFE` (Visit 1 `$1AFE`: PAT, XMT now set); pass 1 `$FFFF` (was `$FAFF`); pass 2 `$000E`; NONE `$0000` | agrees. XFI, XRO now via a second route; **not a supersession** |

Supersession: **none proposed.** EF-145 .. EF-149 stay frozen. Index notes only: EF-148's "not tested: D[5] = 0" is now covered by EF-NNN(b); EF-149's "not tested: PAT, XMT" by EF-NNN(c); the Support lines of EF-145 .. EF-149 could add "reproduced in Visit 1B, binary 27,917 B, log `debug_261112-213740`" (a second observation with a different binary).

The `RESULTS.md` held rows (lines 72-77) would read: AUG -> EF-NNN(a); Goertzel D[5] = 0 -> EF-NNN(b); PAT / XMT -> EF-NNN(c); CT1..3 -> still no reading by design, no release seen; F21 -> load and hub EF-NNN(d), cog `$000` form NO READING; F22 -> EF-NNN(e), with the lock leak located in F21 (3.3).

## 7. Not checked, deviations

* I ran no project gate. I compiled the source once with `pnut-ts -d -l` into my own scratch dir (not over `tests/*.bin`); `pk.lst` holds symbols only (no disassembly), so label addresses come from its `NAME:` lines (`I_R00` `$128`, `TT_ENT` `$D50`, `TH_ENT` `$D6C`, `L_ENT` `$D88`, `L_NUM` cog address 19) and the log.
* Hand-trace is: the plain-jump rows of every family, one restart row of every scenario (L34, 38, 42, 46, 50), the AUG, EVT and NONE rows, F21 and F22 raw; the other rows were checked by script over the same fields (stated in each place). I did not hand-compare each of the 204 F03 lines to a raw cell; the script derived the 132 item groups and compared them with the printed text (one line, Q-itself mode 1, differed only because my script assumed a SETQ value).
* Not checked: that the downloaded image is the container `.bin` beyond the size (the log has no hash); that the board was power-cycled (dispatch statement); that v1.55.10 produces the same bytes (no v1.55.10 here); the decode of `$AD60_2607` and the register map of the misplaced `l_ent` are arithmetic from CSV:247 and the DAT layout, not a disassembler run; EF-193 .. EF-196 and EF-069 / EF-070 were taken from the ledger, not re-derived; the second reader's items (re-derivation of verdicts, claim width) are pending.
* Not explained: why the no-load cog-`$000` F21 start runs foreign code and reads t1 = 0 (3.3); the hold-site offset +1 / +0 / +2 of the stack entry (as EF-147); the SKIP-mode bit `$0800_0000` in GETBRK from the SKIP variant on (as Visit 1 5.5).
* Process deviations: one Bash call contained an empty heredoc (`python3 - <<'EOF'` with no body; it ran nothing and changed no file); I used `sed -n` and `git show` (read-only) on the run sheet and the design diff, and `od` / `env LC_ALL=C grep -P` (read-only) on the copy of the binary in my scratch dir; one `grep` with a malformed option printed a large block of the log (read-only).
* Nothing was edited outside this file and the scratch directory; no ledger, index, register, YAML, test source or binary was touched; nothing committed.
