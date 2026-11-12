# Visit-1B second read: P-A, P-B, P-J, P-L new items (2026-11-12)

Second reader, AUTHORITATIVE-SOURCES §1.5.3. Order kept: section 1 was derived from the program headers and the raw lines before the first readers' reports (`pa-pb-1b-analysis.md`, `pj-pl-1b-analysis.md`) were opened. Section 2 rules on their draft records. `LNN` = line of the log named in the section. Logs under `campaigns/2026-11-evidence-trust/tests/logs/` (git-ignored, `grep -a`).

Arbiter rulings applied: P-A alignment record = `NOT-OBSERVED`; the CALLA-vs-CALLB slice explanation is not filed.

## 1. My own derivation (before reading the drafts)

### 1.1 P-A, widened arm D hub (log `debug_261112-153221.log`, 383 lines)

Header (program lines 112-141): eight targets n = 0..7, byte offset n&3, phase n>>2; marker `MK_BASE+n` written by the first instruction at the target; per-case reading compares lowest and highest cost with the phase's +0 control; RIG FAIL if layout, marker or bytes are wrong; hub-execution controls gate the arm.

- Gate: `VERDICT CD hub: hub-execution controls pass` (L283); `layout right (1 yes) $0000_0001` (L337). No `RIG FAIL` line in the log (grep `RIG FAIL|NO READING|HUNG`: the only `NO READING` hits are L350, L364, L378, the counter legend; value 0).
- Marker proof: `grep -a -c "T hub .* D phase"` = 72 (3 forms x 8 targets x 3 repeats). I read L205-276 in full: in every line the eight `marks` values are equal to each other and equal to `$0000_00B0 + n` for that line's own case (+0 lines `B0`/`B4`, +1 `B1`/`B5`, +2 `B2`/`B6`, +3 `B3`/`B7`). So the first instruction run at each target was the one at its own byte, in every pass. (My first attempt at a one-line `grep -P` back-reference count returned 0 because of my pattern, not the data; I did not use it. The proof is the reading of the 72 lines.)
- Per-pass clocks (L205-276): JMP D phase 0 `19 18 17 24 23 22 21 20`, phase 1 `20 19 18 17 24 23 22 21`; CALLA D phase 0 `32..25`, phase 1 `33..26`; CALLB D phase 0 `28..21`, phase 1 `29..22`. For each form and phase the +1, +2, +3 lines equal the +0 control's line, pass for pass, in all three repeats. `ptrx` = `$1DA0` (CALLA), `$1DB0` (CALLB) in every call line; the placement line (L328) gives the return-address long indexes 0 and 4 mod 8.
- Costs (printed interval less base 2, L338-377): JMP D 15/22 both phases; CALLA D 23/30 (phase 0), 24/31 (phase 1); CALLB D 19/26, 20/27; differences `0 0` in all 18 case lines. Counters `6 0 0 0` per form (L350, L364, L378). Form lines L351, L365, L379 read `NO ALIGNMENT COST`.
- My reading: in the tested configurations (3 forms, byte offsets +1..+3, 2 of 8 target slices, first instruction `mov #imm,reg`, PTRx long-aligned) no cost above the +0 control was observed. Per §1.5.5 this is an absence in the tested configurations and not a property of the P2; and there is no positive control for a fetch-alignment `+1` (the rig's `+1` controls, L305-318, are the cog-execution PTRx write straddle, a different mechanism). That argues `NOT-OBSERVED`, as the arbiter ruled.
- Phase step (L205-276): moving the target one slice on (phase 0 to 1) with the call site and PTRx unchanged raised CALLA's and CALLB's every pass by 1 and shifted JMP D's sequence by one pass (lowest 15 unchanged). That is an observation of two points per form. What it is caused by is not tested.

### 1.2 P-B, `HA_AUGD` spill location (log `debug_261112-153240.log`, 586 lines)

Header (program lines 160-170): H_AUGD is `setq #3`, `augd`, `rdlong ptra++`, with a SPILL print giving where changed slots lie; the label is not a reading.

- L509, L518, L527 (reps 0-2, identical): `delta 4`, `ptrbDelta 0`, `where 1`, `start 16`, `n 4`, `spill 3`, `dmg 0`, `probeD $1357_9AAA`, `probeS $0000_0055`.
- Cog A slots 2..5 = `$A5A0_0010..13` (L510); cog B, LUT A, LUT B, hub W all `$5E5E_5E5E` (L511-514 and the same in reps 1, 2).
- SPILL (L515-517, L524-526, L533-535): rec 8 (probe D) and rec 9..11 all `$1357_9AAA`; counts `3 3 3 0` (spilled, outside the block in rec, in rec 9..11, in hub W); spilled rec indexes `9 10 11`; label `PROBE GUARDS ONLY`.
- Control: `C_PRB_D` (L59-61) probe `$1357_9AAA`, spill 0; `RIG OK` L536.
- My reading: the three longs that changed outside the landed block are the three guard longs after the probe-D long, each holding the probe value, in 3 of 3 runs; no other region changed. The log shows where, not how.

### 1.3 P-J, REG lines (log `debug_261112-153305.log`, 1351 lines)

Header (program lines 146-169, 1241-1296): worker sets PTRA, PTRB, DIRA, DIRB, OUTA, OUTB, drives P0..P7 and P40..P47, reads the eight registers before and after, `SETQ x`, `WRLONG` from cog `$000`; the hub longs for cog `$1F8..$1FF` are compared with the registers; bits 0..5 exact, 6 and 7 on the driven pins only; RIG FAIL if a register or driven pin reads wrong; NO READING if hub[0..1] are not the image or the x = 511 control is not FULL. SD:3276 in `silicon-doc-text.txt` (the program's own definition, header lines 55-58) is "RAM registers $1F8..$1FF are special-purpose registers which cannot be transferred to hub RAM via SETQ+WRLONG/WMLONG." (I read that line.)

- Nine REG lines (L1193-1195, L1199-1201, L1205-1207; x = 511, 512, 600; 3 repeats): before = after = `$0001_2345 $0006_789A $0000_00FF $0000_FF00 $0000_00A5 $0000_5A00 $FFFF_FFA5 $3FFF_5AFF`. hub[`$1F8..$1FF`] = `$0001_2345 $0006_789A $0000_00FF $0000_FF00 $0000_00A5 $0000_5A00 $0000_01F8 $4000_0200`. `match mask $3F`, `SENT mask $0`, `class 32` (OTHER). The class 32 is the pre-registered reading for bits 0..5 matching and 6, 7 not; my re-derivation of the mask from the values agrees.
- Gates: control `VERDICT F14 op 2 x 511: CONTROL: FULL` (L1197); no RIG FAIL/NO READING verdict (the only hits are the class legend text, L21, and the label in L1196, L1202, L1208).
- Hub slots `$1F8..$1FD` equal the six registers read before and after the transfer (the registers did not change). The mask cannot tell whether the transfer returned the register or the RAM behind it.
- Hub slots `$1FE`, `$1FF`: `$0000_01F8`, `$4000_0200` in all nine; INA `$FFFF_FFA5` and INB `$3FFF_5AFF` before and after. Slot `$1FE` differs from INA in the driven byte (`$F8` against `$A5`); slot `$1FF` from INB in bits 15:8 (`$02` against `$5A`). SENT mask 0: all eight longs were overwritten. The values are constant across x and repeats; Visit 1 (`debug_261112-134418.log` L1192) printed the same two values after x = 511 (a different `.bin`, six first slots `$0000_4CE7 $0008_0000 0 0 0 0` unseeded). Nothing in the log says what the two values are.

### 1.4 P-L, I4 (log `debug_261112-153319.log`, 2185 lines)

Header (program lines 143-165): sender GETCT `ts`, `COGATN` 40 + pass clocks later; rulers GETCT pair = BASE and GETCT/COGATN #0/GETCT = pair + 2 (else RIG FAIL); poll form bounds `p(i-1)-s < lam <= p(i)-s`, s = ts + r1, intersected over 24 passes, EXACT / RANGE / OTHER / NO READING; ISR form g - s, same classes.

- Rulers (L1949, L1953, L1957, L1964, L1968, L1972): `2 4` in all six runs. Sender GETCT less target = 4 in every pass (L1952, L1956, L1960, L1967, L1971, L1975; L1961, L1976 `4 4`).
- Poll form, by hand from L352-355 and L1950 (rep 0): pass 0 r0 = 55_054_723, a = bit 20 so i = 11, s = 55_054_763 + 2; ub = 4, lb = 1. Pass 2 (r0 55_063_155, i = 11, s = 55_063_199): ub = 2. Pass 3 (r0 55_067_379, a = bit 19, i = 12, s = 55_067_424): lb = 2, ub = 5. So lb max 2 (poll starting 1 clock after the COGATN's start did not see it), ub min 2 (poll starting 2 clocks after did). Printed `2 2 0` (L1962) and `VERDICT I COGATN to flag: EXACT ... 2 4` (L1963). The sender targets step by 4217 or 4225 clocks, so the passes cover all four phases of the 4-clock poll pair; that is why the bounds meet.
- ISR form, by hand from L365, L368, L1965 (rep 0): pass 0 g = 50 + 56_550_629 - (56_550_669 + 2) = 8; pass 1 g = 52 + 56_554_829 - (56_554_870 + 2) = 9; pass 7 g = 9. Printed `8 9 24 24` (L1977), `VERDICT I COGATN to ISR: RANGE ... 8 9` (L1978). f5 = 8_195 (`$2003`) in all 24 passes (L369, L375, L381): attention flag 1, INT flag 1, and the `f5>>8 = 32` count check: `ATN flag: NOT CLEARED`, `ATN INT flag: SET` (L1979-1980). I re-derived three of the 24 ISR passes by hand; the rest rest on the program's printed min and max.
- My reading: in this configuration (two cogs, 8 pass offsets x 3 repeats) a POLLATN starting 2 clocks after the COGATN's start saw the flag and one starting 1 clock after did not; the ISR's first GETCT, taken against the same clock stamp, read 8 or 9 clocks after, alternating by pass.

## 2. Rulings on the first readers' draft records

Verified in both reports: log line citations in the Result lines match the logs for every line I opened (P-A L205-379, P-B L509-570, P-J L1191-1209, P-L L1949-1980). All `*KB:*` paths named in the three P-A/P-B records and the three P-J/P-L records exist (`ls`, `deliverables/ai/P2/...`). The `VO-J-074` / `VO-J-075` ids appear in `pa-design.md`, `pa-analysis.md`, `pb-analysis.md`; I did not check their text.

### 2.1 P-A hub alignment record (EF-NNN, JMP D / CALLA D / CALLB D at +1..+3)

- Observation (18 cases, markers 72 of 72, `ptrx` verified): AGREE.
- Outcome: DISAGREE. The draft says `CONFIRMED-FALSE`. §1.5.4 puts "could not be reproduced; not asserted" under `NOT-OBSERVED`; §1.5.5 says "no occurrence was observed in the tested configurations", and "a negative measured once is not a property". Two of eight target slices, one first-instruction type, three forms and no positive control for a fetch-alignment cost leave the claim untested elsewhere. The arbiter's ruling stands: `NOT-OBSERVED`.
- Consequential edits the ruling needs in the record: heading and *Verdicts* line ("conformance violates the documented +1" becomes "not reproduced in the tested configurations"); the *Relation* wording ("contradicts, for the cases tested" overstates for `NOT-OBSERVED`; the arbiter picks the field word, but the sentence must say the +1 was not observed); the Result quotes stay as they are.
- CLAIM TOO WIDE in the *Controls* line: "the cog-execution PTRx straddle +1 (EF-130) is measured in the same run, so the rig can see a +1". It shows the rig can see a write-straddle +1; it is not a control for a fetch-alignment +1. Reword to say no positive control for the fetch-alignment cost exists in this run (and say the *not tested* list includes it).
- WRONG CITATION in *Relation* and in `pa-pb-1b-analysis.md` section 8: "the instruction table's hub column '* +1 if crosses hub long' (CSV rows 320, 322, 404, 405)". (a) 320, 322, 404, 405 are the sheet's order numbers (column 1); the file lines under the project's `CSV:NNN` convention are `CSV:344`, `CSV:346`, `CSV:428`, `CSV:429` (confirmed by `grep -n`). (b) The star footnote (`CSV:14`, `CSV:20`) is "* +1 if crosses hub long" on the Hub Exec column header, attached to CALLA/CALLB's cog/LUT and hub counts alike (`5...12 *`, `14...32 *`); it speaks of crossing a hub long, the PTRx write language of EF-130, not of the target's alignment. JMP D (CSV:341, `13...20`, no star) carries no such footnote. So the table does not state the alignment claim these records test, and should not be listed as a contradicted document statement. The Silicon Doc line (`silicon-doc-text.txt:351`, also `p2-hardware-manual-text.txt:458`, `p2-datasheet-text.txt:657`, `pasm2-manual-text.txt:1671`) do state it; I opened all four and they match the quoted text.
- Support line: update to "re-derived by the second reader".

### 2.2 P-A CALLA-vs-CALLB record (EF-NNN+1)

CLAIM TOO WIDE, and NOT filed per the arbiter. Reasons, from the log: the title's second half ("a target 6 slices after the instruction costs 4 more than ... 2 slices, equal to four slices at that slope") is an explanation, resting on one step per form, and it cannot tell the call-site distance from the PTRx-slot distance (the draft itself uses distance 6/2 in the title and 5/1 in its section 3.4 model; both fit because the PTRx slot relation to the call is +1 for both). CALLA and CALLB were never run at the same relation. The first half (one slice later raises every CALLA/CALLB pass by 1; JMP D rotates one pass; L205-276) is a measured fact, and it is already in the NOT-OBSERVED record's Result and Controls (the per-phase +0 control costs). Nothing separate should be filed.

### 2.3 P-B `HA_AUGD` spill record (EF-NNN+2)

- Observation (delta 4, where 1, start 16, n 4, spill 3 at rec 9..11 each `$1357_9AAA`, other regions untouched, 3 of 3, AUGD pending): AGREE; every number matches L509-535, L569-570.
- CLAIM TOO WIDE in the heading and *Verdicts*: "a later `WRLONG #imm, hub` writes four longs" and the *Result* sentence "the count of 4 can only come from the `setq #3`, so its count was still in effect at the probe". The log shows four consecutive longs (rec 8..11) holding the probe value; it does not show they were written by one four-long write or that a count was in effect (not tested). That is the mechanism, the same kind of claim the arbiter excluded for P-A. Keep to: after `SETQ #3` / `AUGD` / `RDLONG ptra++`, the three longs after the probe-D long also hold the probe value; no other region changed.
- *Kind*: drop `erratum-reproduction`. The draft's own text says classification is not the reader's (`CLASSIFICATION-GUIDANCE`: documented behaviour is not an erratum).
- Outcome `CONFIRMED` (characterisation) after that narrowing: right per §1.5.4.
- *Relation*: the claim "not stated by any document" for the count surviving is a claim about a mechanism this record should not make; say silent on the extra longs. `augd.yaml:22` is real ("SETQ / SETQ2 does not affect AUGD-- the Q value passes through to the next instruction"); `augd.yaml:58` says "no test covers AUGD" and is now stale in the sense a test covers it (a note for the YAML pass, not a contradiction).
- SD citation: this program defines `SD` as `p2-documentation.txt` (SD:197-200 names AUGD there; I read it). The P-J program defines `SD` as `silicon-doc-text.txt`. Records must name the file with each `SD:` cite.

### 2.4 P-J register-block record, slots `$1F8..$1FD` (EF-NNN-a)

- Observation (six hub longs equal the six registers read before and after, 9 of 9): AGREE, L1193-1207.
- CLAIM TOO WIDE: "puts the *live* values ... into the hub longs". The log shows equality with the values the worker set and read back before and after; the registers did not change during the run, so the log cannot separate the register from the RAM behind it (the draft says so in its section 3 and not in the record). Title and *Verdicts*: "equal the values set and read before and after".
- Kind/Outcome: the record has Kind `characterization` but a Relation of `contradicts` and a conformance verdict of `violates`. Under §1.5.4 a result that checks a documented claim carries Kind `conformance`, and a claim that did not hold reads `CONFIRMED-FALSE`. Either keep Outcome `CONFIRMED` for the characterisation and say so (Relation `contradicts` is then about the document, the Outcome about the fact), or use `CONFIRMED-FALSE` of the SD:3276 statement for these six; the arbiter picks, but the present mix is a record defect. Scope in either case: WMLONG untested, and the statement is about SETQ+WRLONG/WMLONG.
- Doc cites real: `silicon-doc-text.txt:3276` is the quoted sentence.

### 2.5 P-J slots `$1FE` / `$1FF` record (EF-NNN-b)

- Observation: AGREE. Values `$0000_01F8` and `$4000_0200`, constant over x = 511/512/600 and 3 repeats (9 of 9); not equal to INA/INB as read before and after (mask bits 6, 7 clear); Visit 1 L1192 shows the same two values (x = 511, one line). The title and *Result* claim values and constancy only. They claim no identity. AGREE with that scope.
- CLAIM TOO WIDE, two sentences in *Relation*: (a) "SD:3276 is partly consistent for these two: what was written is not the pin input". The sentence says the registers cannot be transferred; the SENT mask 0 shows both longs were overwritten, so there is nothing consistent with it to cite, and "not the pin input" is a finding about the value, not about the documented statement. Use `silent` on the value, or `contradicts` in the same sense as EF-NNN-a, not "partly consistent". (b) "the first value equals that number [the initial IJMP0 `$1F8`], which this record does not claim as its identity". A numeric equality named in a ledger *Relation* reads as a lead and invites the identification the record says it does not make. Keep it in the analysis (section 3 of the first report), not in the record. The `*KB:*` entries `architecture/cog_state.yaml` and `architecture/debug_interrupt.yaml` steer the same way; drop them from the record or leave them as feeds only if the arbiter wants.
- Scope words needed: "in this pin state" (one INA/INB value per run) is in *Coverage*; also put it in the title ("neither is the INA or INB value read before and after, in this pin state").
- Outcome `CONFIRMED`: right for the observation as narrowed; Status wording "accepted (the observation; identity open)" is not in the closed legend of §1.5.4 (`accepted` only): put "identity open" in *Coverage*.

### 2.6 P-L COGATN record (EF-NNN-c)

- Observation: AGREE on the poll EXACT 2 (bounds 2 and 2 over 24 passes, none seen by the first poll; sender offset 4 in 24 of 24; rulers 2 and 4) and on the ISR RANGE 8..9 (24 of 24 with the attention flag). I re-derived three passes of each by hand and the printed minimum and maximum agree.
- CLAIM TOO WIDE (wording, small): "the first instruction of an ISR ... starts 8 or 9 clocks after". The measured quantity is the CT value read by the ISR's first GETCT against the sender's GETCT stamp plus its pair interval (the same currency on both sides), a range over the 24 passes that alternates by pass. Write: "the ISR's first GETCT reads 8 to 9 clocks after the COGATN's start" and "a POLLATN starting 2 clocks after sees the flag". "Sees the strobe" is "reads the attention flag".
- Scope: two cogs, one sender offset (4), one pin-free configuration. *Coverage* has it.
- Relation `silent`: checked; `cog_attention.yaml:64`, `:310`, `:315` and `cogatn.yaml:26` say "Not documented" for the latency and nothing states a different N.
- Outcome `CONFIRMED`: right.

## 3. Served lines (each opened)

### 3.1 P-A section 8 (the "+1 if not long-aligned" lines)

Opened by one recursive `grep -rn` over every file the report names; the line numbers in the report's section 8.1 all exist and say what the table says: `cog_hub_execution.yaml` 33, 73, 78, 155, 156, 157, 159, 277, 296, 328, 350 (and 8, 298, 377 as attributions); `execution_modes.yaml` 53, 102, 107, 114, 142, 176; `branch_addressing.yaml` 189; `skipf_branching.yaml` 93; `hubexec.yaml` 28; `alignl.yaml` 27; `cog.yaml` 117, 223; `hub.yaml` 189, 212 (190 source); `fifo.yaml` 38, 279; `coginit.yaml` 71; `inline_pasm.yaml` 108, 133 (109 source); `spin2-pasm2-integration.yaml` 415 (416 source); `pasm2-getting-started.yaml` 590. `calla.yaml` 22, 37 and `callb.yaml` 24, 44 are the attributed ones, as the report says.

Problems with the list:
1. Wrongly framed. Section 8.1 is headed "contradicted for the three forms". With the outcome `NOT-OBSERVED` no served line is contradicted; each is a statement the measurement did not reproduce in the tested configurations. The edit is to add the qualifier, not to correct a false statement. And these lines are general ("a branch to a hub address", JMP, CALL, RET, DJNZ taken): only JMP D, CALLA D and CALLB D at +1..+3 were tested. `cog_hub_execution.yaml` 156 (CALL), 157 (RET), 159 (DJNZ taken) name forms not run at all; the report notes this for them but leaves them in the same table; they belong in the "not measured" group.
2. Missed: `alignl.yaml` 13-15 ("the target of a hub branch, which costs one more clock when ... not long-aligned") is the same claim and is not listed (only line 27 is).
3. The CSV rows (see 2.1) are wrongly cited as a served contradiction.
4. Not wrongly listed: the other streamer/`pin-selection.yaml` hits of "unaligned" (`what_goes_wrong_at_an_unaligned_base`, a different claim) are correctly absent.

### 3.2 P-J section 8

All named lines exist and say what is quoted: `wrlong.yaml:20`, `:28`; `wmlong.yaml:20`, `:26`; `setq_block_ops.yaml:16-17`, `:229-230`; `hub-memory.yaml:92-93`; `debug_interrupt.yaml:350`; `cog_attention.yaml:64`, `:310`, `:315`; `cog_state.yaml:247-254`; `debug_interrupt.yaml:70-77`.

Problems:
1. Wrongly listed as contradicted: `wrlong.yaml:28`, `wmlong.yaml:26`, `setq_block_ops.yaml:230`. These are `documentation_source` / `source` lines that attribute "($1F8..$1FF cannot be block-written to hub)" to Parallax's document. They quote it; like the P-A 8.2 group they stay.
2. `wmlong.yaml:20` is listed under "Contradicted by EF-NNN-a". The report itself says WMLONG is untested; it belongs only in "unsupported / not run".
3. `setq_block_ops.yaml:229`: "a save of the full register range does not include them" is contradicted only for the first six; for INA/INB what the hub got is the two unidentified values, so say what was seen, not "includes them".
4. `debug_interrupt.yaml:350`: sentence is about the debug ROM routine's save of `$000..$00F`; the report flags that it may stay if reworded. Fine as listed.
5. Not listed, and should be checked in the YAML pass: `coginit.yaml:122`, `:137` and `cog_hub_execution.yaml:59-60` say the `$1F8-$1FF` registers are "not loaded" by COGINIT. That is a load statement, not a block-write statement; no result here bears on it. Correctly absent; I mention it so nobody adds it.

### 3.3 P-L and P-B

No served line is contradicted. P-L "left behind" lines are real and are "Not documented" statements that a measurement now answers; they remain true as statements about the documents. P-B: `augd.yaml:22` real; `augd.yaml:58` is the stale "no test covers AUGD" (2.3).

## 4. Not checked

- Did not recompile; link between log and file is the first readers' size/mtime/hash.
- P-A: I did not re-read the older arm D cog and the other (non-widened) arms, the arm A to C lines, or the regression tables in the first report's sections 4 and 9; P-B: only `HA_AUGD`, the `C_PRB_D`/`C_PRB_S`/`CA_FILL9` controls and the verdict lines (L569-570, L581-582) were read, not the 60-case regression table; P-J: only the REG lines and F14 control lines, not the 359 F02 cases or the sweep; P-L: only I4 (and the neighbouring flag lines). Their "no regression" claims are not second-read here.
- P-L ISR range: three of 24 passes re-derived by hand; the rest rest on the program's printed min and max (L1977).
- `VO-J-074` / `VO-J-075` text and `EF-NNN` placeholders not checked.
- The `silicon-doc-text.txt:351`, `p2-hardware-manual-text.txt:458`, `p2-datasheet-text.txt:657`, `pasm2-manual-text.txt:1671` cites were checked by `grep -n` and match; `silicon-doc-text.txt:3276` and `p2-documentation.txt:197-200` were opened.
