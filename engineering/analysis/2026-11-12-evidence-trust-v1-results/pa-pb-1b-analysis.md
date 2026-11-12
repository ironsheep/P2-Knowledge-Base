# P-A and P-B, Visit-1B re-run: first-reader analysis (2026-11-12)

Logs (git-ignored; `grep -a`), under `campaigns/2026-11-evidence-trust/tests/logs/`:
- P-A `debug_261112-153221.log` (383 lines): download line L14 `test-evidence-trust-pa-instruction-flow.bin`, 26468 bytes.
- P-B `debug_261112-153240.log` (586 lines): download line L14 `test-evidence-trust-pb-e1-map.bin`, 25024 bytes.

Binaries: `sha256sum` of the current `tests/*.bin` is P-A `6d295613785ccb5dda11e0abe274b603250a97815551c802e393878e3e6c4e38` and P-B `785136429a71d526043837487fa31fff69e7d8bdce26786f2d3f76e8821d7aa3`. Both begin with the hashes in the brief and in `rerun-reviews.md`. `wc -c` gives 26468 and 25024, equal to the download lines. I did not recompile, so "the run binary equals a fresh compile of the source" rests on the arbiter's word.

`LNN` = log line. `cost` = printed interval minus the GETCT base of 2 (P-A L88-90). The design, the held table and the earlier analyses were read first (`RESULTS.md` held table; `pa-design.md` "Re-run amendments 2026-11-12"; `pb-design.md` same; `pa-analysis.md`; `pb-analysis.md`; `pa-pb-second-read.md`; `rerun-reviews.md`).

## 1. Summary

| Item | Verdict | Where | Status |
|---|---|---|---|
| P-A hub `JMP D`, six cases (+1, +2, +3 at two slot phases) | NO ALIGNMENT COST in 6 of 6 | L338-351 | newly accepted (draft A) |
| P-A hub `CALLA D`, six cases | NO ALIGNMENT COST in 6 of 6 | L352-365 | newly accepted (draft A) |
| P-A hub `CALLB D`, six cases | NO ALIGNMENT COST in 6 of 6 | L366-379 | newly accepted (draft A) |
| P-A marker proof: execution began at the target's own byte | held in 72 of 72 raw lines, plus the run-time byte check | L205-276, L337 | decisive for A |
| P-A hub CALLA 23 vs CALLB 19 | consistent with placement (target-slice distance 6 vs 2); not proven | L325-328, L229-276 | draft B, narrow |
| P-B lone `AUGD` (`HA_AUGD`) spill location | the three spilled longs are rec 9..11, the guards after the probe-D long; each holds `$1357_9AAA`; no other region disturbed | L509-535 | newly accepted (draft C) |
| P-A arms A, B, C, D cog, D hub (old cases) | same as Visit 1 | section 4 | no regression |
| P-B every other case (60 cases x 3 repeats) | same as Visit 1 | section 5 | no regression |
| Hub timing values after the code moved | did not shift | section 4 | n/a |

Counts: P-A 0 `RIG FAIL`, 0 `HUNG`, 0 `NO READING` verdicts; P-B 0 `RIG FAIL`, `NO READING`, `HUNG`, `GATED`, `UNSTABLE` (`grep -a -c` on both logs, 0 on P-B, and on P-A only the three legend lines below).

## 2. The three "NO READING" lines in P-A

`grep -a -c "NO READING"` on the P-A log returns 3. They are L350, L364 and L378, one per form:

`D hub align: cases reading NO ALIGNMENT COST, ALIGNMENT COST, OTHER, NO READING (six per form) $0000_0006 $0000_0000 $0000_0000 $0000_0000`

`NO READING` there is the fourth counter's legend text; its value is `$0000_0000` in all three. The counters are 6, 0, 0, 0 for JMP D, CALLA D and CALLB D. No case read NO READING. The source's own count line (`d_align`, `p4(...)`, test-evidence-trust-pa-instruction-flow.spin2:1228) prints that label on every run, so the log would show three such lines whatever the readings. The only other pattern hit on `RIG FAIL|OTHER|HUNG` is L62, the legend of the A-interrupt class line (`1 INT ... 4 OTHER, 5 RIG, 6 HUNG`, values 1 1 1).

## 3. Re-run item 1: hub `JMP D` / `CALLA D` / `CALLB D` at byte offsets +1..+3, two slot phases

### 3.1 What the rig shows before any timing is read

- Layout, printed (L329-337). The eight targets n = 0..7 are at `$1E14`, `$1E35`, `$1E56`, `$1E77` (phase 0, long index 5 mod 8) and `$1E98`, `$1EB9`, `$1EDA`, `$1EFB` (phase 1, long index 6). The low two bits are 0, 1, 2, 3, 0, 1, 2, 3. These equal the design table's addresses (`pa-design.md` re-run amendments), and `layout right (1 yes)` is `$0000_0001` (L337). `nt_lay()` (source L1177-1194) checks at run time, for every target, the low two bits of the address, the +0 control's slice, phase 1 = phase 0 + 4 bytes mod 32, the code at `$400` or above, and that the bytes at the target's own address equal target 0's first three longs with only the marker constant differing. A failure would print `RIG FAIL` and no verdict. It did not.
- Marker, printed per pass. The first instruction at target n is `mov t_mk, #MK_BASE + n` (`$0B0 + n`). Each `T hub ... D phase P +O rep R` line prints the eight markers after the eight clocks. I counted: 72 of 72 such lines (3 forms x 8 targets x 3 repeats) match `marks X X X X X X X X` with all eight equal and X = `$0000_00B0 + 4P + O` for its own case (`grep -a -c -P` with a back-reference: 72; `grep -a -c "T hub .* D phase"`: 72). The worker clears the marker before each pass and writes it after, and only target n writes `MK_BASE + n`. So in every pass of every repeat the instruction that ran first at the target was the `mov` at the unaligned byte. That is the proof the first run lacked ("the byte at which the unaligned fetch began was never checked").

### 3.2 Per-case re-derivation from the raw lines

Per-pass sequences, all three repeats, every offset of the form/phase (I counted lines that match the sequence exactly; each count is 12 = 4 offsets x 3 repeats):

| Form | Phase | Raw clocks per pass (eight passes) | Lines | Count | lowest / highest cost |
|---|---|---|---|---|---|
| JMP D | 0 | 19 18 17 24 23 22 21 20 | L205-216 | 12 of 12 | 15 / 22 |
| JMP D | 1 | 20 19 18 17 24 23 22 21 | L217-228 | 12 of 12 | 15 / 22 |
| CALLA D | 0 | 32 31 30 29 28 27 26 25 | L229-240 | 12 of 12 | 23 / 30 |
| CALLA D | 1 | 33 32 31 30 29 28 27 26 | L241-252 | 12 of 12 | 24 / 31 |
| CALLB D | 0 | 28 27 26 25 24 23 22 21 | L253-264 | 12 of 12 | 19 / 26 |
| CALLB D | 1 | 29 28 27 26 25 24 23 22 | L265-276 | 12 of 12 | 20 / 27 |

So each case equals its +0 control pass for pass, not only at the lowest and highest, and `ptrx` equals the call's return address in every CALLA/CALLB line (`$0000_1DA0`, `$0000_1DB0`; CALLA at `$1D9C` returns to `$1DA0`, CALLB at `$1DAC` to `$1DB0`), so each call wrote at PTRx as the premise needs.

The printed verdicts, each re-derived as `dm = lowest(case) - lowest(control)`, `dx = highest(case) - highest(control)`:

| Form | Phase | +1 | +2 | +3 | Lines |
|---|---|---|---|---|---|
| JMP D | 0 | dm 0, dx 0 | 0, 0 | 0, 0 | L338-343 |
| JMP D | 1 | 0, 0 | 0, 0 | 0, 0 | L344-349 |
| CALLA D | 0 | 0, 0 | 0, 0 | 0, 0 | L352-357 |
| CALLA D | 1 | 0, 0 | 0, 0 | 0, 0 | L358-363 |
| CALLB D | 0 | 0, 0 | 0, 0 | 0, 0 | L366-371 |
| CALLB D | 1 | 0, 0 | 0, 0 | 0, 0 | L372-377 |

Form lines (L351, L365, L379): `NO ALIGNMENT COST` for all three, counters 6 0 0 0. I agree with each of the 18 case lines and the three form lines. None disagrees.

### 3.3 §1.5.5: what would make the absence transient, and what was checked

| Possible cause of a local absence | Checked by | Result |
|---|---|---|
| a single byte offset (the first run had +1 only) | offsets +1, +2, +3 | none shows a cost |
| a single slot phase (the first run had one placement) | phase 0 (long slice 5) and phase 1 (slice 6) | none shows a cost; the two phases are real: the sequences differ between them (section 3.4) |
| unaligned fetch never confirmed to begin at the byte | markers 72 of 72 and the run-time byte compare (section 3.1) | confirmed; the target's `mov` ran first in every pass |
| a phase coincidence of one pass | eight passes per case, each equal to the control's pass for pass | excluded for these two slices |
| the extra clock absorbed by a slot wait at some start phases only | all eight start phases are present in every sequence and every one equals the control | not seen; an absorbed +1 would have to be absorbed at all eight start phases at both slices |
| a rig fault that rounds the target down | marker value is the case's own `MK_BASE + n`, not target 0's | excluded |

What remains is scope, not a transient. Not tested: other target slices (two of eight), a first instruction other than `mov #imm,reg` (the whole stream `mov`, `getct`, `ret` is unaligned at +1..+3), relative `JMP #`, a cog-to-hub branch, hub `RET`, `RETA`, `RETB`, `DJNZ`/`TJZ` taken, `CALL`, a target whose four-byte instruction does not straddle (impossible at +1..+3), PTRx at offsets other than +0 (the PTRx slot is long-aligned in all 24 cases; the +1 PTRx cases are the older arm D hub, section 4).

Recommendation on the Outcome: the documented claim is a universal ("if the instruction being branched to is not long-aligned, one additional clock cycle is required", `silicon-doc-text.txt:351`; PASM2 manual p.57; CSV "* +1 if crosses hub long" for the hub column). Eighteen counter-examples across three forms with the byte-of-fetch proof remove the specific doubt that held the first record, so I draft `CONFIRMED-FALSE` of the claim, scoped in the title to the forms and offsets measured (precedent: EF-033, EF-010). `NOT-OBSERVED` is the alternative if the arbiter prefers it; I chose against it because `NOT-OBSERVED` is "could not be reproduced; not asserted", and here the contrary was measured under a proven set-up.

### 3.4 Hub CALLA 23 against CALLB 19: the placement lines

Printed placement (L325-328; hub addresses are the first run's `+$60`, as the design said):

| | CALLA | CALLB | JMP | aligned target `h_ta` |
|---|---|---|---|---|
| address | `$1D9C` | `$1DAC` | `$1D90` | `$1DB4` |
| long index mod 8 | 7 | 3 | 4 | 5 |
| target less the instruction (longs mod 8) | 6 | 2 | 1 | |
| return-address (PTRx) long index mod 8 | 0 | 4 | | |

PTRx slot less instruction slot is +1 (mod 8) for both calls (0 - 7 and 4 - 3), so the write leg has the same relation to the instruction in the two calls. The target leg differs: 6 slices after the instruction for CALLA, 2 for CALLB, four apart. Measured costs are 23 and 19, four apart. All four values reproduce the first run (23 and 19, `pa-analysis.md` section 2).

New data from the second slot phase moves the target one slice later with PTRx and the instruction unchanged: the lowest cost of CALLA rises 23 to 24 and the whole sequence rises by 1 (32..25 to 33..26), CALLB rises 19 to 20 (28..21 to 29..22). So each call costs one clock more per slice of target distance, measured once for each form (two points each). Extrapolated at that slope from CALLB's distance 2 to CALLA's distance 6 the prediction is 19 + 4 = 23, which equals CALLA's observed value, and the same for phase 1 (20 + 4 = 24). A model "cost = (start-phase wait) + (target slice minus PTRx slice, mod 8) + 18" fits all four lowest values: CALLB 19 = 0 + 1 + 18, 20 = 0 + 2 + 18; CALLA 23 = 0 + 5 + 18, 24 = 0 + 6 + 18. The JMP D sequence behaves differently at the same step, as a single slot wait would: it rotates by one pass (19 18 17 24 ... to 20 19 18 17 24 ...) and keeps 15 / 22.

Verdict: the placement lines are consistent with the 4 being the target-slice distance and this run supplies a within-run prediction that matches. It does not prove it: CALLA and CALLB were never run at the same relation, the slope is from one step each, and the constant 18 is not explained. A direct test would place CALLA at CALLB's relation (target 2 slices after, PTRA slot 4 after the call, or the mirror). Until that is run, the earlier caution stands: compare CALLA with CALLA and CALLB with CALLB only.

## 4. Re-run item 1, other P-A arms against EF-124..EF-130

Nothing disagrees. Hub timing values did not shift.

| Arm | 1B | Visit 1 (ledger) | Same? |
|---|---|---|---|
| A mask | 9 upper masks reach no cog, bits 0..7 exactly cog n, `VERDICT A mask: IGNORED` (L22-49) | EF-124 | yes |
| A interrupt | 3 repeats `0 1 1 1 1 0 1`, INTERRUPTS, flag same (L50-64) | EF-125 | yes |
| B PTRB / PTRA | FULL, FULL, FULL, ZERO (L84-87); S, Q and PTRB/PTRA values as before | EF-126, EF-127 | yes. Only the image addresses moved: load `$1ABC` (was `$1A94`), hub exec `$1AE4` (was `$1ABC`), +`$28` (L83); PTRB still equals S in 6 of 6 |
| C cog branch | all five taken forms raw 8 (cost 6); not taken 4; second NORMAL (L103-117, L284-297) | EF-128 | yes |
| C hub `JMP D` | raw 19 18 17 24 23 22 21 20, cost 15 / 22, MIN 13, WITHIN (L136-138, L298-300) | EF-129 | yes |
| D cog CALLA | +0 raw 16..9 (cost 7/14), +1..+3 raw 17..10 (8/15); `ptrx $0000_0059` (L145-156, L301-305) | EF-130 | yes; `ptrx` was `$54`, now `$59` |
| D cog CALLB | +0 7/14, +1 8/15; `ptrx $0000_005D` (L157-162, L306-308) | EF-130 | yes; `$58` now `$5D` |
| D cog RETA, RETB | +0 20 19 18 17 16 15 22 21 (13/20), +1.. 21 20 19 18 17 16 23 22 (14/21); `ptrx $0000_0066` (L163-180, L309-316) | EF-130 | yes; `$61` now `$66` |
| D over CALL | `$6 $7`, +1 OVER CALL (L317-318) | EF-130 | yes |
| D hub CALLA (old four cases) | raw 32 31 30 29 28 27 26 25 all four, cost 23, NEITHER (L181-192, L319-320) | draft held in `pa-analysis.md` | yes |
| D hub CALLB | raw 28 27 26 25 24 23 22 21 all four, cost 19, NEITHER (L193-204, L321-322) | same | yes |
| D hub JMP D | aligned and unaligned both 19 18 17 24 23 22 21 20, 15 / 15 (L136-141, L323-324) | same | yes |
| Controls | base 2; NOP NOP 4; WAITX 12 / 13; WRLONG sweep 8 distinct; hub controls pass (L88-135, L277-283) | | yes |

Why only addresses moved: the cog `ptrx` values (the return-address cells) are cog-register addresses; the worker gained five instructions and two registers (design amendment), so each is `+5`. The hub placement is `+$60` from the first run: aligned target `$1D54` to `$1DB4`, unaligned `$1D95` to `$1DF5`, CALLA's PTRA return `$1D40` to `$1DA0`, CALLB's `$1D50` to `$1DB0`, CALLA instruction `$1D3C` to `$1D9C`, CALLB `$1D4C` to `$1DAC`. `$60` is a multiple of 32, so each hub label keeps its long index mod 8 (7, 3, 5, as in the first run). That is the property the design relied on, and the timing is identical to the first run at every hub case, so the hub timing did not shift.

Consequence for the ledger: EF-126, EF-130's printed `ptrx` and the image addresses in their Coverage/Result lines are the first run's; the 1B values above are not a contradiction and need no change.

## 5. Re-run item 2: P-B lone `AUGD` (`HA_AUGD`), spill location

### 5.1 Raw lines

`HA_AUGD` is `setq #3`, `augd #AUGD_V`, `rdlong w_a+2, ptra++`, `mov c_after, ptra`, `wrlong #PROBE_D, c_pdp` (source L1833-1841). Three repeats, identical (L509-535):

- RUN: `before $0000_5368`, `after $0000_536C`, `delta 4`, `ptrbDelta 0`, `where 1`, `start 16`, `n 4`, `spill 3`, `dmg 0`, `probeD $1357_9AAA`, `probeS $0000_0055` (L509, L518, L527).
- Cog A slots 2..5 `$A5A0_0010 .. $A5A0_0013` (L510, L519, L528); cog B, LUT A, LUT B, hub W all `$5E5E_5E5E` throughout (L511-514, 520-523, 529-532). So the four longs landed at the intended region and nothing was written to any other region.
- `SPILL ... [probe D rec 8, guards rec 9..11 after the case]` `$1357_9AAA $1357_9AAA $1357_9AAA $1357_9AAA`; `[spill counted, outside the block in rec, of those in rec 9..11, in hub W]` `3 3 3 0` (L515, L524, L533). Spilled rec indices `9 10 11` (L516, L525, L534). Label `PROBE GUARDS ONLY, every spilled long is in rec 9..11, after the probe D long` (L517, L526, L535).

So the three "further slots" are the three guard longs after the probe-D long, and each holds the probe's value `$1357_9AAA`. Together with rec 8 that is four consecutive longs holding the augmented immediate. This is the signature of a four-long block write of an immediate: the control `CA_FILL9` (`setq #3`, `wrlong #FILL9`) and `HA_FILL` write four copies of the immediate (L491, L504). The count of 4 is the `setq #3` count plus one, and no other instruction in the sequence has a count.

### 5.2 Reading

Controls that bound it, same log: `C_PRB_D` (AUGD pending, no SETQ) wrote one long, probe `$1357_9AAA`, spill 0 (L59-61), so a pending AUGD alone does not widen the write. Every other case with a `setq #3` and an intervening ALTx or AUGS/AUGD that the transfer consumed has spill 0 (all other 59 cases, section 6), so the SETQ count normally does not outlive the transfer. In `HA_AUGD` alone the AUGD is not consumed by the transfer (the RDLONG has no #D) and the count was still in effect at the probe, after the RDLONG and a `mov`. That is a reading of the raw lines; I did not run anything to separate "the count outlives a transfer while an AUGD is pending" from a mechanism that depends on the AUGD alone together with an earlier SETQ, and I have no mechanism. The served `augd.yaml` says "SETQ / SETQ2 does not affect AUGD-- the Q value passes through to the next instruction" (L22): the observation is consistent with that sentence and shows the pass-through can last past a block RDLONG while the AUGD is pending.

This agrees with the first reader's hypothesis (`pb-analysis.md` section 3: "the probe WRLONG ran as a 4-long block write of the augmented immediate over rec[8..11]") and the second reader's request for the location (`pa-pb-second-read.md` record F). The rig's verdict stays `OTHER, the raw values are the finding` (L569) with `PENDING` (L570), which is the pre-registered reading set; the SPILL label is a print and not a reading (`pb-design.md` re-run amendments). My re-derivation agrees with both verdict lines.

Whether this is an erratum, an anti-pattern or documented behaviour is not mine to classify (`p2-errata/CLASSIFICATION-GUIDANCE.md`): "documented behaviour is not an erratum". The AUGD page documents the Q pass-through.

## 6. Re-run item 2, other P-B arms against EF-131..EF-135

All 60 case identifiers (180 RUN lines, `grep -a -c " RUN "` = 180, `rep 0` = 60) are present. I compared every rep 0 against the ledger fields, and every rep 1 and rep 2 against rep 0 (`grep -a -o` of the delta fields; each triple identical). The rig's own stability check agrees: the MAP lines count 0 `NOREADING` (L571-581). Differences from Visit 1: none in any reading. `RIG OK: every control read its documented value in every repeat` (L536).

| Ledger entry | 1B lines | 1B fields (delta ptrbDelta where start n spill dmg) | Same? |
|---|---|---|---|
| EF-131 D-side (ALTR, ALTB, ALTSN, ALTSB, ALTSW, ALTI) | L74, 92, 101, 119, 137, 155 | `4 0 1 16 4 0 0`; region A `$A5A0_0010..13` (L75) | yes |
| EF-131 S-side (ALTS, ALTGN, ALTGB, ALTGW) | L83, 110, 128, 146 | `0 4 1 32 4 0 0`; PTRB `$0000_53A8 -> $0000_53AC` (was `$52A4 -> $52A8`) | yes (address only) |
| EF-132 singles `S_ALTGN1`, `S_ALTGB1`, `S_ALTGW1` | L164, 173, 182 | `0 4 1 32 1 0 0` | yes |
| EF-133 `ptra--`, `++ptra`, `--ptra` | L209, 236, 263 | `-4 0 1 16`, `4 0 1 17`, `-4 0 1 15`, n 4, spill 0 | yes |
| EF-133 `ptrb++`, `ptrb--`, `++ptrb`, `--ptrb` | L290, 317, 344, 371 | `4 0 1 16`, `-4 0 1 16`, `4 0 1 17`, `-4 0 1 15` | yes |
| EF-133 block controls | `P_APP_B` L227 `16 0 1 20 4`; `P_AM_B` L254 `-16 0 1 12 4` | as ledger | yes |
| EF-134 `HK_WR`, `HK_WM`, `HK_Q2RD`, `HK_Q2WR`, `HK_Q2WM` | L386, 398, 413, 428, 440 | `4 0 1 2 4 0 0` (hub W slots 2..5 `$C1C2_C3D2..D5`, L387) and `4 0 1 16 4 0 0` (LUT A `$A5A0_0010..13`, L414) | yes |
| EF-135 `HA_AUG` | L455 | `24 0 1 16 4 0 0`, PTRA `$0000_5368 -> $0000_5380` (was `$5264 -> $527C`) | yes |
| EF-135 `HA_ABS` | L482 | `0 0 1 16 4 0 0` | yes |
| EF-135 `HA_FILL` | L503-508 | `4 0 1 0 4 0 0`; hub W `$9A8B_7C6D` x4 slots 2..5 | yes |
| MAP counts | L571-581 | 0 6 0 0 0 0 0 4 ...; 0..3 SUB-BLOCK; 0 3 4 ...; 0 5 ...; 1 2 ... 1 OTHER | yes |

The one difference between the logs is where the data sits: the `before`/`after` hub addresses are `+$104` from Visit 1 (read cases `$5264 -> $5368`, write cases `$52EC -> $53F0`, S-side PTRB `$52A4 -> $53A8`), because the program's data moved. Every delta, start, n, spill, dmg, probe value and region value is unchanged. Nothing in the cases depends on the absolute hub address (cog execution, no timing).

## 7. Draft EF records (only for newly accepted re-run items)

Next free id per the ledger header: `EF-193`. Placeholders EF-NNN, EF-NNN+1, EF-NNN+2 for the arbiter. `*KB:*` paths below were checked with `ls` (all exist): `language/pasm2/jmp.yaml`, `calla.yaml`, `callb.yaml`, `concepts/cog_hub_execution.yaml`, `concepts/execution_modes.yaml`, `concepts/branch_addressing.yaml`, `hubexec.yaml`, `augd.yaml`, `setq.yaml`, `rdlong.yaml`, `wrlong.yaml`, `concepts/setq_block_ops.yaml`, `architecture/cog.yaml`, `hub.yaml`, `fifo.yaml`, `silicon_errata.yaml`.

Common Applicability string, P-A: Rev C P2, one board, bare, 200 MHz (`_clkfreq 200_000_000` from the 20 MHz crystal); `pnut-ts` v1.55.10 `-d`; `.bin` 26,468 bytes, SHA-256 `6d295613785ccb5dda11e0abe274b603250a97815551c802e393878e3e6c4e38`; log `debug_261112-153221`, 2026-11-12. P-B: same board and tooling; `.bin` 25,024 bytes, SHA-256 `785136429a71d526043837487fa31fff69e7d8bdce26786f2d3f76e8821d7aa3`; log `debug_261112-153240`, 2026-11-12. (The Visit-1 ledger text says each run binary equalled a fresh compile; that is the arbiter's statement for these two, section above.)

### EF-NNN · In hub execution, `JMP D`, `CALLA D` and `CALLB D` to a target at byte offset +1, +2 or +3 past a long, at two slot phases, cost the same clocks, pass for pass, as to a long-aligned target: the documented +1 for a non-long-aligned hub target did not occur for these forms — `CONFIRMED-FALSE` (of the "+1 if not long-aligned" claim, for these cases)
*KB:* `language/pasm2/concepts/cog_hub_execution.yaml`; `language/pasm2/concepts/execution_modes.yaml`; `language/pasm2/concepts/branch_addressing.yaml`; `language/pasm2/hubexec.yaml`; `architecture/cog.yaml`; `architecture/hub.yaml`; `architecture/fifo.yaml`; `language/pasm2/jmp.yaml`; `language/pasm2/calla.yaml`; `language/pasm2/callb.yaml`; VO-J-074 (hub part)
*Kind:* conformance · characterization
*Relation to the documents:* contradicts, for the cases tested: "If the instruction being branched to is not long-aligned, one additional clock cycle is required" (`silicon-doc-text.txt:351`; `p2-hardware-manual-text.txt:458`; datasheet :657); the PASM2 manual p.57 footnote "+1 clock cycle if target address isn't long-aligned in Hub RAM" (`pasm2-manual-text.txt:1671`); the instruction table's hub column "* +1 if crosses hub long" (CSV rows 320, 322, 404, 405). Extends EF-129 (aligned target 15 / 22).
*Applicability:* (P-A common string)
*Coverage:* hub-exec `jmp t_p2`, `calla t_p2`, `callb t_p2` (D = register holding a hub address; PTRx at a long-aligned slot) to targets at byte offsets +0 (control), +1, +2, +3 in two slot phases (target long on hub slice 5 and on slice 6 mod 8); first instruction `mov t_mk, #MK_BASE + n`, then `getct`, `ret`, all unaligned; eight passes (eight hub phases) x 3 repeats per case, the case's sequence compared with its +0 control's pass for pass. **not tested:** the six other target slices; relative `JMP #`; a cog-to-hub branch; hub `RET`, `RETA`, `RETB`, `CALL`, `DJNZ`, `TJZ`; a first instruction other than `mov #imm`; PTRx at offsets other than +0 for the widened arm; branches with a pending interrupt or `REP`.
*Controls:* the +0 control of each phase and form (same marker routine at a long-aligned byte) read 15 / 22 (JMP D), 23 / 30 and 24 / 31 (CALLA D), 19 / 26 and 20 / 27 (CALLB D); hub controls (base 2, NOP NOP 4, WAITX 12 / 13) pass; the run-time layout check (each target at its byte, intact, on its control's slice, the second phase one slice on, code at `$400` or above) passed; the marker `$0B0 + n` was read back in 8 of 8 passes in all 72 case-lines, so the instruction at the target's own byte ran first; each call left its return address at PTRx (`$1DA0` for CALLA, `$1DB0` for CALLB). The cog-execution PTRx straddle +1 (EF-130) is measured in the same run, so the rig can see a +1.
*Support:* repeated (3 x 8, identical, 18 cases per run); re-derived by the first reader from the raw lines, second reader pending
*Verdicts:* execution completed · observation no case in 18 differs from its control at any of the eight start phases; counters 6 0 0 0 for each form · conformance violates the documented +1 for non-long-aligned hub targets, for the cases tested
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pa-instruction-flow.spin2` arm D hub widened (`arm_d_wide`, `nt_lay`, `d_align`); log `debug_261112-153221`.
*Result:* `T hub JMP D phase 0 +1 rep 0 clocks 19 18 17 24 23 22 21 20 ptrx $5E5E_5E5E marks $0000_00B1` x8 (and +2, +3, three repeats, L205-216); phase 1 `clocks 20 19 18 17 24 23 22 21 ... marks $0000_00B4..B7` (L217-228); `hub CALLA D phase 0 +1 ... clocks 32 31 30 29 28 27 26 25 ptrx $0000_1DA0` (L229-240), phase 1 `33 32 31 30 29 28 27 26` (L241-252); `hub CALLB D phase 0 ... 28 27 26 25 24 23 22 21 ptrx $0000_1DB0` (L253-264), phase 1 `29 28 27 26 25 24 23 22` (L265-276); `D hub align target: number, address, long index mod 8` n 0..7 `$1E14 5, $1E35 5, $1E56 5, $1E77 5, $1E98 6, $1EB9 6, $1EDA 6, $1EFB 6` (L329-336); `layout right (1 yes) $0000_0001` (L337); `D hub align: hub JMP D phase 0 +1 lowest, highest cost 15 22 control 15 22 differences 0 0` and the other five JMP D lines (L338-349), CALLA D `23 30 / 24 31` (L352-363), CALLB D `19 26 / 20 27` (L366-377); `cases reading NO ALIGNMENT COST, ALIGNMENT COST, OTHER, NO READING $0000_0006 $0000_0000 $0000_0000 $0000_0000` (L350, L364, L378); `VERDICT D hub align JMP D / CALLA D / CALLB D: NO ALIGNMENT COST, offsets +1, +2 and +3 at both slot phases cost the same as +0` (L351, L365, L379).
*Transient check (§1.5.5):* the first run's gaps (one offset, one slot phase, fetch start unverified) are closed (section 3.3 above); what remains is the untested list above, not a local cause.

### EF-NNN+1 · In hub execution, moving the target of `CALLA D` or `CALLB D` one hub slice later raises every pass by one clock, and rotates the `JMP D` sequence by one pass; hub `CALLA D` at a target 6 slices after the instruction costs 4 more than hub `CALLB D` at 2 slices, equal to four slices at that slope — `CONFIRMED` (characterisation; the cause of the CALLA / CALLB difference is not separated)
*KB:* `language/pasm2/concepts/cog_hub_execution.yaml`; `language/pasm2/calla.yaml`; `language/pasm2/callb.yaml`; `language/pasm2/jmp.yaml`; VO-J-074 (hub part)
*Kind:* characterization
*Relation to the documents:* silent. The instruction table gives CALLA/CALLB hub `14...32` and JMP `13...20`; none relates the cost to the target's hub slice.
*Applicability:* (P-A common string)
*Coverage:* hub `CALLA D` with the call at long index 7 mod 8, return-address long at index 0, target slices 5 and 6 (distances 6 and 7 from the call); hub `CALLB D` with the call at 3, PTRB long at 4, target slices 5 and 6 (distances 2 and 3); hub `JMP D` with the jump at 4, target slices 5 and 6 (distances 1 and 2). Targets are at +0 bytes of a long for the comparison (the +1..+3 cases read the same as +0, EF-NNN). **not tested:** CALLA and CALLB at the same relation, other distances, any other PTRx slot, a different write-slot relation, hub `RETA`/`RETB`.
*Controls:* the aligned (+0) case per phase; hub controls pass; return address verified at PTRx.
*Support:* repeated (3 x 8, identical); re-derived by the first reader, second reader pending
*Verdicts:* execution completed · observation lowest cost CALLA D 23 (distance 6) and 24 (distance 7); CALLB D 19 (distance 2) and 20 (distance 3); JMP D 15 and 15 (distance 1 and 2; its sequence 19 18 17 24 ... becomes 20 19 18 17 24 ...); the CALLA minus CALLB difference of 4 equals 4 slices of distance, with the same PTRx slot relation to the call · conformance not applicable
*Status:* accepted
*How proven:* arm D hub (L181-204, L229-276, L325-328) of the program above; log `debug_261112-153221`.
*Result:* `D hub placement: CALLA, CALLB, JMP instruction address, aligned target $0000_1D9C $0000_1DAC $0000_1D90 $0000_1DB4`; `the same, long index mod 8 $0000_0007 $0000_0003 $0000_0004 $0000_0005`; `aligned target less CALLA, less CALLB, less JMP (longs, mod 8); PTRx slot long index mod 8 $0000_0006 $0000_0002 $0000_0001 $0000_0000`; `CALLA, CALLB return address long index mod 8 $0000_0000 $0000_0004` (L325-328); the clock sequences in the table in section 3.2. **Published wording must not state the mechanism:** the slope is from one step per form and the constant (18) is unexplained.
*Note for the arbiter:* optional record. If filed, the earlier caution "compare CALLA with CALLA, CALLB with CALLB" can be narrowed to "the 4 follows the target distance"; I would keep the caution until the same-relation test is run.

### EF-NNN+2 · With `SETQ #3`, `AUGD #n`, then `RDLONG …, ptra++` (the RDLONG has no #D), the four longs land at the intended region and PTRA steps +4, not +16; the AUGD is still pending after the transfer; a later `WRLONG #imm, hub` writes four longs (the immediate augmented, to the target and the three longs after it) — `CONFIRMED`
*KB:* `language/pasm2/augd.yaml` (`silicon_errata.setq_ptrx_block_size_delta_cancelled`, `example_note` L58 "no test covers AUGD"; `usage_notes` "the Q value passes through to the next instruction"); `architecture/silicon_errata.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/setq.yaml`; `language/pasm2/rdlong.yaml`; `language/pasm2/wrlong.yaml`; VO-J-075
*Kind:* erratum-reproduction · characterization · boundary-map
*Relation to the documents:* agrees on the step (SD:197-200 names AUGD; `augd.yaml:48-61`) and on the pending AUGD (CSV:433 "next #D occurrence"). The block count surviving the RDLONG, so that a later `WRLONG #imm` writes four longs, is not stated by any document (searched `augd.yaml`, `setq_block_ops.yaml`, `silicon_errata.yaml`, SD:197-216); `augd.yaml:22` says only that Q passes through to the next instruction.
*Applicability:* (P-B common string)
*Coverage:* one sequence: `setq #3` / `augd #$1357_9A00` / `rdlong w_a+2, ptra++` / `mov c_after, ptra` / `wrlong #$0AA, c_pdp` (hub address of the record); a fresh cog per run, 3 runs. **not tested:** other instructions between the RDLONG and the probe; how far the count survives (the probe is the third instruction after the AUGD); AUGD with a transfer that has an immediate #D (EF-135 covers the fill: the AUGD is consumed and there is no spill); two AUGD in a row; SETQ2; blocks other than 4; hub execution.
*Controls:* `C_BLK` (+16, 4 longs); `C_PRB_D` (a pending AUGD, no SETQ: the probe augments to `$1357_9AAA`, one long written, spill 0); `CA_FILL9` / `HA_FILL` (`setq #3`, `wrlong #imm` writes four copies of the immediate); every other case with an intervening ALTx/AUGS/AUGD consumed by the transfer has spill 0 and writes one probe long.
*Support:* repeated (3 fresh cogs, identical records); re-derived by the first reader from the raw lines, second reader pending
*Verdicts:* execution completed · observation delta +4, where 1, start 16, n 4, dmg 0; probeD `$1357_9AAA` (AUGD pending after the transfer); spill 3, located at rec 9..11 (the guards after the probe-D long), each `$1357_9AAA`; cog B, both LUT regions and hub W untouched · conformance satisfies SD:197-200 for the step; the count behaviour at the probe is not documented
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pb-e1-map.spin2` case `HA_AUGD` (and the `SPILL` print); log `debug_261112-153240`.
*Result:* `RUN HA_AUGD rep 0 [before after ptrbBefore ptrbAfter] $0000_5368 $0000_536C $0000_0000 $0000_0000 [delta ptrbDelta where start n spill dmg] 4 0 1 16 4 3 0 [probeD probeS] $1357_9AAA $0000_0055` (L509), reps 1 and 2 identical (L518, L527); cog A `$5E5E_5E5E $5E5E_5E5E $A5A0_0010 $A5A0_0011 $A5A0_0012 $A5A0_0013 $5E5E_5E5E` ... (L510); cog B, LUT A, LUT B, hub W all `$5E5E_5E5E` (L511-514); `SPILL HA_AUGD rep 0 [probe D rec 8, guards rec 9..11 after the case] $1357_9AAA $1357_9AAA $1357_9AAA $1357_9AAA [spill counted, outside the block in rec, of those in rec 9..11, in hub W] 3 3 3 0` (L515); `[rec index of each spilled slot] 9 10 11` (L516); `PROBE GUARDS ONLY` (L517); `VERDICT HA_AUGD: OTHER, the raw values are the finding` (L569); `AUGD after the transfer: PENDING` (L570). **Reading, not a verdict:** the count of 4 can only come from the `setq #3`, so its count was still in effect at the probe; the rig does not show for how many instructions or by what mechanism, and a mechanism is not claimed.
*Note for the arbiter:* the first-reader draft F (`pb-analysis.md` section F, "location not printed") is replaced by this record; its Coverage text "the location and cause of the three extra slots" is now half answered (location yes, cause no).

## 8. Served YAML lines contradicted (class search)

Search: `grep -rn -i -E` over `deliverables/ai/P2/` for `long-aligned`, `not long-aligned`, `isn't long-aligned`, `one additional clock`, `one more if the (target|instruction)`, `+1 if (the )?target`, `crosses (a )?hub long`, `straddl`, `unaligned`, `misalign`, and the 13-clock minimum phrasing. A regex class search, not exhaustive: a paraphrase without those words would be missed. The measured scope is JMP D, CALLA D and CALLB D at +1..+3; hub `RET`, `CALL`, `DJNZ`, `TJZ` taken, relative `JMP #` and cog-to-hub branches were not measured, so those items name the class, not a measured contradiction. Nothing is deleted by this list; the Sacred Rule on cross-references and the KB-YAML carve-out (every understood wrong is fixed in the pass) apply when the arbiter sends it.

### 8.1 Stated as fact, the +1 for a branch to a non-long-aligned hub target (contradicted for the three forms)

| File | Lines |
|---|---|
| `language/pasm2/concepts/cog_hub_execution.yaml` | 33, 73, 78, 155, 156 (CALL), 157 (RET), 159 (DJNZ taken), 277, 296 (`misalignment_cost`), 328, 350 (`right:`) |
| `language/pasm2/concepts/execution_modes.yaml` | 53, 102, 107, 114, 142, 176 |
| `language/pasm2/concepts/branch_addressing.yaml` | 189 |
| `language/pasm2/concepts/skipf_branching.yaml` | 93 |
| `language/pasm2/hubexec.yaml` | 28 |
| `language/pasm2/alignl.yaml` | 27 ("a branch to a hub address that is not long-aligned takes one additional clock") |
| `architecture/cog.yaml` | 117, 223 |
| `architecture/hub.yaml` | 189, 212 |
| `architecture/fifo.yaml` | 38, 279 |
| `language/spin2/methods/coginit.yaml` | 71 |
| `language/spin2/constructs/inline_pasm.yaml` | 108, 133 |
| `language/spin2/integration/spin2-pasm2-integration.yaml` | 415 |
| `guides/pasm2-getting-started.yaml` | 590 |

Items on 155-159 and 33 (CALL, RET, DJNZ) name forms this run did not measure. The wording "documented, not observed in hub-exec `JMP D` / `CALLA D` / `CALLB D` to a target +1..+3 bytes past a long (EF-NNN); other forms not measured" fits all of them. The minimum of 13 itself is not contradicted: aligned and unaligned both cost 15 with a 2-clock NOP (EF-129 and EF-NNN).

### 8.2 Attributed to a document, not a false statement as worded (an addition to make)

`language/pasm2/calla.yaml` L22 and L37, `callb.yaml` L24 and L44 ("Parallax's documents also give +1 clock if the target address isn't long-aligned in Hub RAM"); the `source:` lines that quote the Silicon Doc sentence (`cog_hub_execution.yaml` 8, 298, 377; `hub.yaml` 190; `inline_pasm.yaml` 109; `spin2-pasm2-integration.yaml` 416). These quote the document and stay; the page text can add the measured non-observation.

### 8.3 Contradicted or unqualified for the hub half of CALLA/CALLB, not widened by this run

`calla.yaml` L22 and `callb.yaml` L24: "Each count is 1 clock more if it crosses a hub long" is stated for cog/LUT and hub-exec together. For hub exec the older arm D hub (L181-204, same in Visit 1) shows `CALLA`/`CALLB` with PTRx at +0 and +1 cost the same (raw 32..25 and 28..21 in all four cases). That is one offset (+1) and the two forms; this run repeats it and adds no coverage (§1.5.5). The Visit-1 held record 8 carried it; I did not draft it separately. `reta.yaml` L13 and `retb.yaml` L13 carry the same sentence; hub `RETA`/`RETB` were not measured.

No change to `rdlong.yaml`, `wrlong.yaml`, `wrword.yaml`, `rdword.yaml`, `pusha`, `pushb`, `popa`, `popb`, `wmlong` ("+1 if the long/word crosses a hub long"): those are data accesses, covered by EF-186, not by this run.

## 9. Regressions

None. Every P-A and P-B reading of Visit 1 reproduced (sections 4 and 6). Differences are addresses only: P-A cog `ptrx` `+5`, P-A hub placement `+$60` (a multiple of 32, long indices unchanged), P-A B-case image addresses `+$28`, P-B hub `before`/`after` `+$104`. Hub timing values did not shift.

## 10. Anything unexplained

1. The constant 18 in the section 3.4 model and the mechanism of the per-slice slope are not explained; the model is a fit to four numbers, with one prediction (CALLA from CALLB) that held.
2. P-B `HA_AUGD`: why the count outlives the RDLONG only while an AUGD is pending is not explained. Not chased.
3. The P-A rig printed `NO READING` as a label on three count lines (section 2); this is a legend, not a defect, but it makes a plain `grep "NO READING"` return 3 on a clean run. Printing the label as `none` or counting verdict lines only would avoid it. Not an entry.
4. Hub-exec `CALLA`/`CALLB` PTRx +1 null (section 8.3) is unchanged and still a negative measured at one offset.

## 11. Not checked

- No recompile; "the run binary equals a fresh compile" is not checked here.
- The first-run P-A and P-B logs were not reopened; the Visit-1 numbers are taken from the ledger and from `pa-analysis.md` / `pb-analysis.md` / `pa-pb-second-read.md`, whose line numbers match the 1B P-B log exactly for all cited lines (L74..L503).
- Source citations in the draft Relation lines (`silicon-doc-text.txt:351`, `p2-hardware-manual-text.txt:458`, datasheet :657, `pasm2-manual-text.txt:1671`, CSV rows 320, 322, 404, 405) are copied from `pa-analysis.md` and were not reopened.
- P-B regions for every case were read only for the cases in the table of section 6 and `HA_AUGD`; the others are covered by the rig's `dmg`/`spill` fields (0) and the `where`/`start`/`n` fields.
- No second reader has re-derived these verdicts.
