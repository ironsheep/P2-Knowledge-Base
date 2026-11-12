# P-I design: backward `##label` on the 47 S-branch instructions, cog and hub

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pi-sbranch-aug.spin2`

Sources used: CSV = `engineering/ingestion/sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv`;
SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; EF-099, EF-107, EF-112 (ledger); CP-056 (COMPILE-PROOFS).

## 1. Construction (common to every class)

- **Forms per instruction**, each compiler-assembled:
  - far: `instr ##label`, label 303 longs back of the next address (label, 300, AUGS, instr). This is EF-107's and CP-056's distance.
  - near: `instr #label`, label 9 longs back.
  - after each form: `JMP #\c_nt`, which reports NOT TAKEN.
- **Cog execution.** The image fills `$0B0..$1EE` with `CALL #\c_csled` and puts `$1EF = JMP #\c_nt`; the label is `$0C0`.
  - Templates are assembled by ORG at their run address: far pair at `$1ED`, near form and its JMP at `$0C8`.
  - The worker loads the far pair (T runs) or the near form (P and N runs) and enters by `JMP D`.
  - The next address after the far pair is `$1EF`, which is 3 mod 4, so the EF-107 landing, `$1EF + $3FED1 = $400C0`, is long-aligned.
- **Hub execution.** There are 47 in-place blocks, each holding the compiler's own hub words.
  - The 18-long near block is 8 sled, the label, 7 sled, the near form, then JMP.
  - The 320-long far block is 16 sled, the label, 300 sled, AUGS and the instruction, then JMP.
  - The sled word is `SLED_W = $FDA4_FDA4 = CALL #\$4FDA4` (CSV:427). It reads the same at a 2-byte offset. `HANDLER = $4FDA4` holds `JMP #\c_hsled`.
- **Catch areas.** The LUT is filled with `CALL #\c_lsled`, and hub `$3F000..$43FFF` is SLED_W, which covers `$400C0`.
- **Landing identity** comes from the return address the CALL pushed (CSV:427: `{C,Z,10'b0,PC[19:0]}`). The reporter masks it to 20 bits.
  - cog sled or LUT: landing = ret − 1
  - hub: landing = ret − 4
  - Markers are told apart by address, not by distinct words. EF-107's own sleds work the same way.
- **Word check, before any reading.** Every check is computed from the words the run used:
  - AUGS = `$FF00_01FF` (CSV:432).
  - Instruction condition = `%1111`; bits 27..19 = the CSV opcode; I = 1; D = c_x, or the event number for the event jumps.
  - Field `((AUGS&$7FFFFF)<<9)|S` = (label − next) as an 18-bit count (CP-056).
  - Near form: same bits above S, with S = `$1F7` (−9). Its fall-through word equals the `$1EF` JMP.
- **The listing confirms the words** (grep of the `-l` dump, 94 hits each):
  - Every far pair is `FF 01 00 FF D1 xx xx FB` (field `$3FED1`).
  - The 47 hub pairs equal the 47 cog pairs word for word.
  - Every near form is `F7 xx xx FB` with the same upper bits.
  - CALLPA is `$FB44_CED1` and CALLPB is `$FB54_CED1`, the same in cog and hub. That is CSV:190-191 with L = 0, so there is no EF-106-style mis-encoding.

## 2. Condition setups per class (taken / not taken)

A setup runs in cog, CALLed from the snippet slot `$0A0`, just before the entry `JMP D`. `TESTB c_cv,#0 WC` (CSV:58) is the last instruction before the entry and sets C. `GETBRK WC` before and after the setup records the event flags (SD:2557-2584); these are printed only.

### 2.1 Register tests (D = c_x)

| Instr | taken D | not-taken D | Source |
|---|---|---|---|
| DJZ | 1 | 2 | CSV:192 |
| DJNZ | 2 | 1 | CSV:193 |
| DJF | 0 | 1 | CSV:194 |
| DJNF | 1 | 0 | CSV:195 |
| IJZ | $FFFF_FFFF | 0 | CSV:196 |
| IJNZ | 0 | $FFFF_FFFF | CSV:197 |
| TJZ | 0 | 1 | CSV:198 |
| TJNZ | 1 | 0 | CSV:199 |
| TJF | $FFFF_FFFF | 0 | CSV:200 |
| TJNF | 0 | $FFFF_FFFF | CSV:201 |
| TJS | $8000_0000 | 0 | CSV:202 |
| TJNS | 0 | $8000_0000 | CSV:203 |
| TJV | $8000_0000, C=0 | $8000_0000, C=1 | CSV:204 (D[31] != C) |

- Alternatives considered: TJV with D = 0 and C = 1. Not used, because it is the same test and the chosen values change only C.
- Reachability: all of them are deterministic, so both states are reachable in both executions.

### 2.2 CALLPA, CALLPB

- They are unconditional (CSV:190-191). D = $5A, so PA or PB reads $5A after the call (printed).
- There is no not-taken control: no branch condition exists. An `IF_C` cancelled form was rejected because it changes the word.
- The fall-through path is shown by the other 45 negative controls.

### 2.3 Event jumps (Jxxx taken when the flag is set; JNxxx when it is clear; SD:2104)

| Event | SET setup (source) | CLEAR setup (source) |
|---|---|---|
| INT | SETINT1 #0, TRGINT1, ISR RETI1 (SD:2130; EF-112 control: the ISR ran) | fresh cog (SD:2129) |
| CT1..3 | GETCT, ADDCTn #16, WAITX #64 (CSV:169-171, SD:2137) | GETCT, ADDCTn $4000_0000 (SD:2136; not reached within 50 ms) |
| SE1..4 | SETSEn #3, i.e. "this cog reads LUT $1FF" (CSV:291-294, SD:2246), then RDLUT of reg=$1FF (SD:2240) | SETSEn #3 alone (SD:2242) |
| PAT | C=0, Z=1, SETPAT #0,#0: (INA&0)==0 always (CSV:239, SD:2159) | C=0, Z=0, SETPAT #0,#0: !=0 never (SD:2157-2158) |
| FBW | RDFAST #1 (one 64-byte block, CSV:250) plus 17 RFLONG, so it wraps (SD:2168) | RDFAST #0 (SD:2167, SD:3020) |
| XMT/XFI/XRO | XINIT $4000_0004,#0 (SD:1327, dddd=0 SD:1421, e=0 SD:1439, NCO default SD:1296); sets XMT (SD:2175), XRO (SD:2189), XFI (SD:2182) | XFI/XRO: SETXFRQ #0, then XINIT $4000_FFFF perpetual (SD:1403, SD:2181, SD:2188). XMT: the same plus XCONT $4000_FFFF to fill the buffer (SD:1311, SD:2174) |
| XRL | XINIT $300F_0004, $1F1F_1F1F: 4x8 through LUT base $1E0, value $1F, so it reads $1FF (SD:1323, SD:1464, SD:2196) | fresh cog (SD:2195) |
| ATN | COGATN of own bit (EF-099) | fresh cog (SD:2202) |
| QMT | GETQX with no command (SD:2210, SD:3413) | fresh cog (SD:2209) |

- No pins are used: e = 0 and dddd = 0 in every streamer command, and the PAT mask is 0.
- Alternatives considered and rejected:
  - POLLxxx to clear: not needed. "Fresh cog" or the configuring instruction clears each flag as the SD states.
  - SE through a hub lock: it would touch Spin2's locks.
  - SE through a pin, or PAT through a self-driven free pin: the setup should use no pins.
  - The NOT-variant-only plan in the brief: not needed, because both states have a documented setup. Each one is still shown by its near controls.
- Reachability: both states are taken from the SD. They are **not assumed**: the P control (near form, taken setup) and the N control (near form, not-taken setup) must read LABEL and NOT TAKEN in all 3 repeats, or the case is RIG FAIL with the near class printed.
- Undocumented points the controls decide:
  - Hub FBW: the SD says the entry into hub execution uses the FIFO (SD:348, SD:353-355). It does not say what that does to FBW.
  - The streamer flags at cog start (SD gives no "cleared on cog start" for XMT/XFI/XRO). The CLEAR setups do not depend on that state.
  - Whether XCONT stalls the cog when the first command is perpetual. SD:1311 says it does not. If it did stall, the XMT-clear runs hang: JNXMT gets no reading, and JXMT's N control fails.
  - Whether the flag state survives the JMP into hub. The hub near controls show it.

## 3. Readings, per form and per case

- **Run class**, from `classify()`:
  - cog execution:
    - cog sled at `$0C0`: LABEL
    - cog sled elsewhere in `$0B0..$1EE`: OFF k = landing − `$0C0` (longs)
    - hub sled at gPred (T runs only): PRED
    - JMP reporter: NOT TAKEN
    - anything else: OTHER (value = landing)
  - hub execution:
    - hub sled at the block's label: LABEL
    - inside the block's sled range: OFF k (bytes)
    - JMP: NOT TAKEN
    - else: OTHER
  - not done: HUNG
- **gPred** = (`$1EF` + measured field) & `$FFFFF`. It is computed from the words, not a constant; it must be a long inside the hub sled, else RIG FAIL.
- **Form over its 3 repeats** (`tres`): any repeat hung gives HUNG; class, value, reporter and D-after must all agree, else UNSTABLE; otherwise the first repeat's class.
- **Case gates**, in this order; the first failure decides, and the far run is not read:
  1. word check
  2. words unchanged
  3. handler intact
  4. gPred in the sled (cog)
  5. P = LABEL
  6. N = NOT TAKEN (except CALLPx)
  7. DJNZ gate (for every instruction except DJNZ)
- **The reading** is then the T class.

### Hand-trace (§1.5.2 rule 7), per T reading, with the gates passed

- **T = LABEL.** In cog, CS reporter, ret = `$0C1`, landing `$0C0` = CLAB. In hub, HS reporter, ret = label+4. This gives L_LABEL, and the verdict prints "LANDS ON LABEL". For DJNZ in hub this sets dj[hub] = TRUE ("reproduces EF-107"). For DJNZ in cog it is RIG FAIL (EF-107 says cog misses), so dj[cog] stays FALSE and the 46 cog cases print "NO READING, DJNZ did not reproduce".
- **T = PRED (cog only).** HS reporter with ret = `$400C4`, landing `$400C0` = gPred. This gives L_PRED, printed as "PC PLUS FIELD … at $000400C0". For DJNZ in cog it sets dj[cog]. In hub this class cannot occur: classify checks PRED only when m = cog.
- **T = OFF k.** Example: cog CS with ret = `$0C4`, landing `$0C3`, which is in `$0B0..$1EE` but not `$0C0`, gives k = +3 and prints "OFF BY k longs, k = 3". In hub, landing label+2 gives k = +2 bytes. For DJNZ this gives RIG FAIL in both executions.
- **T = NOT TAKEN.** The NT reporter fired, which prints "NOT TAKEN … while its near form under the same setup branched". That statement is true by gate 5, not by assumption. For DJNZ: RIG FAIL.
- **T = OTHER.** For example a cog landing in LUT (LS reporter), a hub-sled landing not at gPred, or a cog-sled landing in hub execution. It prints "OTHER … the landing is <hex>". For DJNZ: RIG FAIL.
- **T = HUNG or UNSTABLE.** Prints "NO READING …". For DJNZ: RIG FAIL.
- **P fails.** Example: P = NOT TAKEN because the setup did not raise the flag. The case prints "RIG FAIL, the near form under the taken setup did not land… near class 4" and crd = V_RIG, which counts as NO READING in the summary. No claim is made about the far form.
- **N fails.** Example: N = LABEL because the flag stays set, so the clear setup did not hold. The case prints "RIG FAIL … not-taken setup did not fall through". The same applies to the partner instruction, whose P uses that setup.

### Summary trace (per execution, over the 46 that are not DJNZ)

- V_RIG, V_GATE, HUNG and UNSTABLE all count as NO READING.
- 46 NO READING gives "NO READING".
- No recognised reading, no NO READING, and every OTHER with the same reporter and the same (landing − own label) gives "OTHER … offset" (the value printed).
- No recognised reading in any other combination gives "OTHER, no case gave a recognised reading".
- Two different recognised classes, or OFF with two different k, give MIXED.
- One recognised class:
  - "in every case" when there is no OTHER and no NO READING.
  - "…the others NO READING" when there is no OTHER.
  - otherwise "…at least one OTHER".
- A MAP line prints all 47 classes in CP-056 order.

## 4. Controls and their sources

- **P (positive).** The near form under the taken setup must land on its label. It shows the condition, the sled and the label arithmetic; it is self-calibrating against each setup.
- **N (negative).** The near form under the not-taken setup must fall through. The expected values cite the CSV rows (§2.1) or the SD flag lines (§2.3).
- **DJNZ / EF-107.** cog = PRED and hub = LABEL (EF-107 ledger lines 1950-1953). Per execution, if DJNZ fails, nothing else is read in that execution.
- **Handler intact**, and **case words unchanged** across the runs.
- **tables()** checks the layout: block stride, offsets, the template stride, the cog sled words = CSW, `$1EF` = the JMP, the snippet slot at `$0A0`, and hub code at `$400` or above.

## 5. Limits (what the rig cannot see)

- **Odd-byte hub landings.** SLED_W is periodic only at 2 bytes. An odd landing decodes as `IF_Z` + another opcode and slides on, likely reading HUNG or OTHER, never OFF k.
- **No far not-taken run.** The far form with a false condition is not run.
- **One distance only** (303); no forward `##`, no register S.
- **Why the result happens** (the hub arithmetic) is not shown, as in EF-107.
- **The GETBRK snapshots are not gated.** If a flag differs between the P run and the T run, the snapshots show it but no verdict uses them.
- **N = 1 part.**

## Re-run amendments 2026-11-12

Source: `engineering/analysis/2026-11-12-evidence-trust-v1-results/event-premise-design.md` §4.1, §4.2, §4.3. The v1 run could not raise PAT or XMT, because the set-ups made the condition true at the SETPAT and ended on a lone `XINIT` (log-PI:314-316, 346-348). Sections 2.3 (PAT, XMT/XFI/XRO rows), 4 and 5 above are superseded for JPAT, JNPAT, JXMT and JNXMT only. The other 43 instructions' set-ups and cases are unchanged. `.bin` 84,996 bytes, sha256 `f407f9812cef3fce4bc8a7ba8d0861d390d8adb4b62380cb8a08da18d3fca2a4`; DEBUG data 726 of 15,872 bytes (`pnut-ts -d -l`, listing outside the repo).

- **Pin.** P0 is now used, by the PAT set only (`PAT_PIN = 0`, INA bit 0, C = 0). The worker releases it with `FLTL` before it reports, and a stopped worker releases it too. Nothing may be attached to P0. No clock change.
- **PAT set** (`s_pats`, 10 longs, fits `SN_N = 12`): `DRVL P0`, `WAITX #32`, `MODCZ _clr,_set WCZ` (C=0, Z=1), `SETPAT #1,#1` (mask = match = P0: false now), `WAITX #16`, `DRVH P0` (true), `WAITX #32`, `DRVL P0` (false again), `WAITX #32`. The worker's existing `GETBRK c_snap WC` then reads the flag.
- **PAT clear** is unchanged (`s_patc`: C=0 Z=0, `SETPAT #0,#0`, no pin).
- **XMT set** is the new `s_xms` (`ST_XMS`, 6 longs): `SETXFRQ $8000_0000` (`c_xfq`), `XINIT $4000_0100,#0` (`c_xm`, 256 rollovers), `XCONT $4000_0004,#0` (`c_xs`), `WAITX #400`. It sits in the e = 10 position of the SET list. JXFI and JNXFI, JXRO and JNXRO keep `s_xs`. **XMT clear** is unchanged (`s_xmc`).
- **Control, per run.** `sbad()` tests the worker's existing post-setup `GETBRK WC` word (`snap`): under `ST_PATS` bit 8 must be 1, under `ST_PATC` bit 8 must be 0, under `ST_XMS` bits 10 and 11 must both be 1, under `ST_XMC` bit 10 must be 0. So the "not taken" set-ups are checked as well as the "taken" ones. `run_case` counts runs checked and runs failing, prints them (`flag control after the setup, runs checked n, not as intended k`), and a case with k > 0 prints `RIG FAIL, the setup did not leave the event flag as intended ...` for that case only, ahead of the near-form gates, so a failed flag and a failed branch read differently. A hung run is not checked here (it already fails the near-form gates).
- **Other edits.** The `sname` and `snp` tables gain the `ST_XMS` entry; the `ST_XS` name now reads "XFI XRO set". `c_report` gains `FLTL #PAT_PIN`.
- **Hub-phase pairing.** The hub blocks and the far/near forms of each instruction are unchanged (stride, offsets and the `tables()` checks as before); every P, N and T run of one instruction still runs in the same in-place block. The set-ups run in cog; no hub timing is read.
- **Readings.** Unchanged for the branch itself: LANDS ON LABEL, PC PLUS FIELD, OFF BY k, NOT TAKEN, OTHER, NO READING. New: RIG FAIL for JPAT, JNPAT, JXMT or JNXMT when a set-up did not leave its flag as intended (for example under H-P6, a PAT that nothing raises).
- **Not checked.** Nothing was run. The `.bin` and listing were compiled (`pnut-ts -d`, exit 0); the new set-up words were read back from the image as hex (the WAITX #32, #400 and RET words match their encodings; the others were not decoded by hand).
