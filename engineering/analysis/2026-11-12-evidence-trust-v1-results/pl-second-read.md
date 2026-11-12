# P-L second read: interrupt and execution timing (F05, F06, F16)

Program `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2`; log `.../tests/logs/debug_261112-134433.log` (2161 lines). Line numbers are the log's unless prefixed. Order followed: header and raw values first, derived blind; the first reader's `pl-analysis.md` opened only after.

## 1. Result in numbers

- 144 VERDICT lines in the log (`grep -c`): T 3, H 7, I 51, S 36, F 47.
- **142 reproduce from printed raw values alone and agree with the printed verdict.** 2 (I4 "COGATN to flag" EXACT 2, "COGATN to ISR" 8..9) reproduce only under an unprinted assumption: the arbiter's hold is **confirmed** (section 4).
- No printed verdict is contradicted by its raw values. The two printed OTHER (I6 CT1 in WAITX; F SKIPF across REP) derive as printed.
- Draft EF records A..S (19): **AGREE 12** (A, B, E, G, H, K, M, N, O, Q, R, S); **CLAIM TOO WIDE 5** (D, I, J, L, P); **DISAGREE 2** (C: relation line and citation, measurement stands; F: status, held).

## 2. How the verdicts were derived

Scripts (scratch only, read the log, nothing else): `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/de1cbd16-1d26-4d65-9835-752af3fc90c9/scratchpad/reps.py` and `.../scratchpad/derive.py`. Command: `python3 -I <script> <log path>`.

- `reps.py`: 609 (case, field) keys, three repeats each. Repeats are identical except fields that are absolute CT stamps (COGATN poll f2/f3, COGATN ISR f4, arm S entry field 0 G and f1, arm S skip f5); every interval, count, address and verdict-bearing field is identical across the three fresh workers.
- `derive.py` re-derived by script, from the raw fields and the header's definitions (not from printed VERDICT lines): T (all), H1, H2, H3, I rulers, I1 (4 placements, B and Bx per pass), I2 (L, n, B, flags), I3, I5 (landing slots against sled bases), I6 (h per pass, IRET1 against block addresses), S (every item, both variants, cog and hub, 3 repeats, both controls), S skip (landing slot, LOST prediction), F (nest, REP edges, SKIP/SKIPF in REP, five patterns, 21 call cells). Result: `FAILS: []`.
- By hand, one case per family plus every unusual case: T line 31; H1 100-111; H2 124-147 (per pass); H3 160; rulers 64-87; I1 236-240 with 164; I2 317-320; I3 307-315; I4 353-381; I5 383-402; I6 514-603; S 664-665, 691-692; S skip 839-843; F nest 994-998, 1009-1013, 1024-1028; F patterns 1198-1200; F calls 1654-1658; the two OTHER; the three NOT REACHABLE; the two NOT MEASURED.
- Label addresses (needed to read IRET1) come from the first reader's `pl.lst` recompile (`.../scratchpad/recompile/pl.lst`). `sha256sum` of the `.bin` in `tests/` equals the hash the first reader gave (`23e3183c...a44abfb`), and the log's size (60,526, line 14) matches. Three log values that need no listing check the hub offset (+$1888): `HI_RTG_A` listing `$23BC` + `$1888` = `$3C44`, printed at line 27. Cross-checks of log against listing: `I_TC_S` 137, IRET1 138 (k = 1); `I_XC_R` 173 = printed f3; `I_EC_S` 183, IRET1 191 = 183 + 8; `I_RTG_A` 268; `I_RCT_A` 332; `I_WTG_A` 374; `I_WCT_A` 348, IRET1 349; `S_SL` 149, IRET1 `$96`; `HS_SL` `$3C9C`, IRET1 `$3CA0`; `SK_SITE` 251 (landing slot 5 in both memories).

## 3. Canaries, rig gates, premise

- Canaries: all seven recomputed from the printed layout (log 25-26) and the source's size constants: cnR0 `$DFFC`, rec `$E000`, cnR1 `$E0EC` (59 longs), cnT1 `$236F0` (tres 152 x 3 x 48 x 4), cnK1 `$23E14`, cnS0 `$23F94`, cnS1 `$24478`, cnQ1 `$2B97C`. Each sits against its buffer. Verdicts print only when `gCan` holds after the last run; they printed. No "RUN HUNG", "RIG FAIL", "NO READING", "MIXED" anywhere in the log (grep).
- Hub-pair premise: distances ORed `$E0`, low five bits 0 (line 27).
- Controls: T/H/I ruler/I6/S/F gates all pass by my derivation (section 2).
- **Premise "TRGINT1 under ALLOWI costs what its STALLI ruler measured".** Rulers hold: dt 4, ISRs inside 0, after ALLOWI 1, 24 of 24, cog and hub. Three branch figures that do not share the premise agree: B(TRGINT1) = 4 (cog and hub main, cog ISR), explicit CALLD Bx = 4 (no TRGINT1 in it), CT1 event B = 4 (ADDCT1 ruler only). The REP hold-off is a 20-fold amplifier: h = B' + 20d for a TRGINT1 cost error d; printed h = 4 in 24 of 24, so d = 0 unless a branch after a REP costs 4 - 20d (24 for d = -1), which nothing suggests. Supported, not isolated; the program's own wording ("not measurable alone") stands. I agree with the first reader (their section 0).
- The IRET1 premise (IRET1[19:0] = address of ADD k+1) is checked in the program by label (`sb + kk * un`, lines 1507, 1602, 1739) and by me against the listing (section 2).

## 4. The holds

**COGATN to flag, EXACT 2; COGATN to ISR, 8..9: hold confirmed.** The sender's `GETCT ts` is written to `ats[]` (source 1002, 2870-2872), never printed. What the log gives: the receiver's CT2 target `tg` (poll f3) and its GETCT `r0` (f2), `r0 - tg = 4` in all 24 rows; the poll bit (f1); for the ISR form `g - t0` (f1) and `t0` (f4), but not `tg` (f3 is IRET1 there). The sender's target is `tg + 40 + pass` (code-verified, source 2862-2869). Everything then turns on one number, the sender's `GETCT` release offset `delta` from its target:

| delta | poll bounds (script) | ISR g - s |
|---|---|---|
| 3 | 3 .. 3 | 9 .. 10 |
| 4 | **2 .. 2** (printed) | **8 .. 9** (printed) |
| 5 | 1 .. 1 | 7 .. 8 |

Every delta gives a non-empty, single-valued intersection, so "the 24 passes agree" does not test delta. `delta = 4` is the receiver's observed offset applied to the sender's identical `addct2; waitct2; getct` sequence; plausible, not measured. The first reader's single-assumption statement is correct (only `delta_sender = delta_receiver` is needed, since the 4 cancels in `ts - t0`). Keep both HELD; do not enter EF-F until a re-run prints `n_ts` (source 2870) or `s` per pass (source 1703, 1742). "ATN flag NOT CLEARED" and "ATN INT flag SET" do not use `ts` (f5 = `$2003` in all 24 rows; the poll form's single set bit shows one strobe sets the flag once and a poll clears it) and stand.

**Other verdicts leaning on an unprinted value or unverified assumption** (none contradicted; wording limits only):
1. All I1 / hold-off "premise" lines, TRGINT1 under ALLOWI: printed, supported (above).
2. I1 hub-ISR "AS ITS CALLD" (2 verdicts): the program compares lowest and highest only. Per pass, B and Bx differ by a phase offset (cog main: -6, -6, +2 x 6; hub main: +3, -5, -5, -5, +3 x 4, script). Claim the range 13..20, not equality per phase.
3. I6 "CT1 in cog REP" HELD (1 verdict): with the CT1 flag level-sensitive (I3 NOT SEPARABLE) it cannot be told from lost-then-raised-again (the header says so, and prints the note). Only the TRGINT1 forms separate held from lost.
4. S "FIFO pointer SAME" and "CORDIC UNTOUCHED" (3 verdicts): the GETPTRs have no FIFO read between them; the ISR issues no CORDIC operation, so a QMUL surviving a branch is all that is shown. Both are valid readings under the header's definitions and weak as claims.
5. F pattern verdicts "cog SKIPF AGREES": the expected costs come from the first reader's and the header's reading of SD:876-881; I rederived them (26, 14, 20, 12, 14) independently and they match.

## 5. Unusual cases, derived independently

- **I6 CT1 in WAITX: OTHER, agree.** f1 212 (g - t0), control cost 204, h = 212 - 2 - 204 = 6 in 8 of 8; `ia` (f2) = 1 (one ADD ran before the ISR); IRET1 349 = `I_WCT_A` + 1; one ISR (f5 = 1). `hold1` accepts `[aA, aA + 1)` for the CT1 forms (source 1953), so IRET1 = aA + 1 falls outside. Branch taken one instruction after the block, not inside it, not lost. Recorded, not explained (arbiter ruling accepted). TRGINT1 before WAITX in the same overlay reads h = 4, IRET1 374 = `I_WTG_A`.
- **F SKIPF across REP: OTHER (4, 3, 2, 0), agree.** Identical in 24 passes; the SKIP form beside it (3, 2, 1) matches SD:883's arithmetic, so the rig reads SKIP right. C ran twice, which a skip-count model does not give. Recorded, not explained.
- **I3 CT1 flag NOT SEPARABLE, agree.** Control polls 1, 1 (lines 307-315).
- **I5 "NOT REACHABLE"** x3 are not readings; DEFERS x4 agree: slot landings NOP 8 9 9 10 10 11 11 12 (four even, four odd per repeat), shielded 8 10 10 10 10 12 12 12, the odd landings (9, 9, 11, 11) moved to the next pair start and the ISR starts 2 clocks later in exactly those passes (f1 8 11 10 9 8 11 10 9 against 8 9 8 9 ...). Bases 145, 182, 219, 256, 293 reproduce the same relative slot pass by pass (e.g. 190 - 182 = 153 - 145 = 8).
- **S hub FIFO and FIFO pointer NOT MEASURED** (2): by design.
- **I1 hub-ISR rows:** see section 4, item 2.

## 6. Draft EF records A..S

Checked per record: the claim against the cases measured; Result values against the log; cited document lines opened; *KB:* paths listed with `ls` (all files named in records A..S exist; checked with two `ls` batches, no path missing); VO ids exist in `VERIFICATION-OPPORTUNITIES.md` (VO-J-061, 064, 068, lines 106, 109, 113); line cites of SD, CSV and the served YAML lines checked by grep.

| Rec | Judgement | Reason |
|---|---|---|
| A hub 2 per instruction | AGREE | 66 / 194 flat, 24 of 24 per sled; stated for NOP and ADD only |
| B REP in hub, 14 / 16 hidden jump | AGREE | REP diff = DJNZ diff = 128 and 192 in every pass; per-iteration 16 / 24; stated for bodies 1 and 4 and counts 8, 16 only |
| C JMP hub to cog / LUT 4 | **DISAGREE (relation line, citation)** | Result 4 / 4 / 13..20 stands (script). But "agrees with CSV:402" is a wrong cite (402 is the instruction number; the file line is **CSV:426**), and "conformance satisfies" misreads the table: CSV:426 gives 13...20 in the hub column for `JMP #\A` with no target qualifier, and `execution_modes.yaml:110` says "13...20 clocks for a branch instruction executed from hub. Not documented: a separate figure for a branch whose target is in cog or LUT". The measurement answers that: hub to cog / LUT is 4. Record it as a refinement, add `language/pasm2/concepts/execution_modes.yaml:110` to *KB:* |
| D TRGINT1 branch 4 / 13..20 | **CLAIM TOO WIDE** (hub-ISR clause) | cog-ISR clause (4, per pass equal to the explicit CALLD, both mains) is exact. Hub-ISR: only the range 13..20 equals the CALLD's; per phase they differ (section 4, item 2). Say "the same range" and keep the premise line. Add the sharpening: an explicit `CALLD` from hub to a cog target is 4 (log 181-198), against `interrupts.yaml:476`, `event_interrupt_config.yaml:269` "CALLD takes 13...20 in hub execution" |
| E CT1 event 8 or 9, B = 4 | AGREE | L 8 9 8 9 ... against D = 16..23, B = 4 in 8 of 8, both mains; scope is ADD-aligned targets (header and record say so) |
| F COGATN 2 / 8..9 | **DISAGREE (status accepted)** | HELD; section 4. Status must not be accepted on this log |
| G ATN not cleared, POLLINT, CT1 control | AGREE | f5 `$2003` x24, 48 CT1 passes; scope the title to INT1 on the attention event, and the CT1 clause is the control's two reads, not a branch result |
| H deferral x4 | AGREE | 24 of 24 landings on pair starts, 12 / 12 control; scope CT1 source, cog |
| I REP hold-off | **CLAIM TOO WIDE** | "held, not lost" is shown only by the TRGINT1 forms (cog and hub: 20 triggers, one ISR, h = 4). The CT1-in-REP form cannot separate held from raised again (I3), so it supports "no ISR inside, one after", not "not lost". "In cog or in hub" holds for TRGINT1 only. Premise carried. Citation: the quoted SD:2352 text is a splice of SD:2347, 2352, 2357; cite the range |
| J WAITX | **CLAIM TOO WIDE** | Drop the CT1-in-WAITX clause (arbiter: unexplained). TRGINT1 before WAITX stands: h = 4, IRET1 = first ADD after, n = 1, I1's k = 1. State that k = 1 means the instruction after TRGINT1 always runs first, so this shows a 200-clock WAITX is not cut short, not that WAITX adds a hold-off beyond that |
| K C, Z, IRET1 layout | AGREE | all six sets, script; IJMP1 bit 30 or 31 set did not stop the branch |
| L saved state | **CLAIM TOO WIDE** | title "save and restore nothing but C, Z and PC" covers more than was tested; scope to the items listed (Q, PA, PB, PTRA, PTRB, one register, stack, FIFO, one QMUL, INT flag). Section 4, item 4 |
| M skip resumes | AGREE | mask `$CBF1` not `$FFF1`, markers `$F`, landing slot 5; hub SKIPF is SKIP (SD:793, EF-122) |
| N nested REP | AGREE | 9 of 9; the "(EF-121 in cog)" text on hub and LUT lines (lines 2056, 2064) is a print defect, as the first reader says |
| O REP edges | AGREE | 1 1; 7 1 0; 1 1 1 |
| P SKIP across REP | **CLAIM TOO WIDE** | SKIP clauses stand (3 2 1; 0 4 1). Drop the SKIPF 4 3 2 clause from the EF (arbiter: unexplained observation) |
| Q call forms | AGREE | 15 of 15 cells, script; extends EF-109, which does not conflict |
| R SKIPF patterns | AGREE | cites verified (CSV:350 ILLEGAL; SD:856, 876-881); costs match |
| S TRGINT1 under STALLI in hub | AGREE | evidence is the first possible boundary and the next two instructions; EF-112 had a 16-NOP window; state that limit |

Cited lines opened and real: SD:743, 755, 759, 773, 775, 780, 785, 791, 793, 856, 876-881, 883, 885, 2130, 2137, 2272, 2294, 2349-2354, 2357, 2359, 2563; CSV:25, 34, 141, 169, 181, 193, 257, 284, 290, 309, 328, 337, 350, 426, 432; `run-sheet-notes.md:34`; the served YAML lines quoted in the first reader's section 5 (rep.yaml 17-20, rep_instruction.yaml 11, 58, 66-67, 86, 199, cog_state.yaml 180, loop-control.yaml 76-77, interrupts.yaml 68, 75, 450, 475-476, 485-486, 497, event_system.yaml 54-55, 60, 527-532, cog_attention.yaml 310, 315, instruction_skipping.yaml 85, skipf_branching.yaml 74, skipf.yaml 20, hubexec.yaml 31). Wrong: only CSV:402 (should be 426).

## 7. Added to the finding candidates

- Served: `execution_modes.yaml:110` and `interrupts.yaml:476` / `event_interrupt_config.yaml:269`: a branch executed from hub to a cog or LUT target costs 4 for JMP and for CALLD (log 148-159 hub to cog / LUT JMP; 181-198 CALLD hub to cog); 13...20 only to a hub target. Missing from the first reader's section 5.
- Rig: the sender's `GETCT` stamps are not printed (as the first reader's 5c); one print line closes both holds.

## 8. Not checked

Nothing was run on a board. The listing is the first reader's compile; I checked its hash, size and ten label values against the log, not an independent compile. I did not open the served YAML beyond the quoted lines. SD:2591-2593 (GETBRK WZ) not opened; no verdict depends on it.
