# P-A analysis: instruction flow and cog (test-evidence-trust-pa-instruction-flow)

Log: `campaigns/2026-11-evidence-trust/tests/logs/debug_261112-134335.log` (258 lines; run 2026-11-12 13:43, PNut-Term-TS v1.1.1, download of `test-evidence-trust-pa-instruction-flow.bin`, 23,423 bytes, log line 14).
Source: `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pa-instruction-flow.spin2` (read in full). Design: `pa-design.md`, `run-sheet-notes.md`.
Log line numbers below are file lines of the log. `cost` = printed interval minus the GETCT base (2).
`.bin` SHA-256 (sha256sum of the file in `tests/`): `467273d99b4a15d06adcb8b193e918a82b9c1bce69759f855c7aae70797d7ea1`; file size 23,423 bytes = the size the download line reports. I did not recompile (no `pnut-ts`; not asked), so "matches a fresh compile" is stated by the arbiter, not checked here.

Triage re-counted: 27 VERDICT lines (49, 63, 64, 84-87, 210, 211, 218-225, 227, 228, 233, 236, 241, 244, 246, 248, 250, 252), 0 RIG FAIL, 0 NO READING. Every printed verdict re-derived by hand below; **none disagrees**; no rig defect found.

Log tail: lines 254-256 are a terminal "ROUTING ERROR: Binary data in COG message" (9 bytes `Cog0  ` 1B 0D 0A) after `=== END ===`; it is the DEBUG_END_SESSION escape, after every result, not a reading.

## 1. Summary table

| Question | Printed verdict | My re-derivation | Status |
|---|---|---|---|
| A mask: COGATN D[15:8] on the 8-cog part | IGNORED (l.49) | IGNORED, 9 of 9 upper cases reach no cog | accepted |
| A interrupt: self strobe raises INT1 attention interrupt | INTERRUPTS (l.63), flag same as other cog (l.64) | INTERRUPTS, 3 of 3 workers | accepted |
| B PTRB, load form | FULL (l.84) | FULL, 4 of 4 | accepted |
| B PTRB, hub-exec form | FULL (l.85) | FULL, 2 of 2 | accepted |
| B PTRA after SETQ | FULL (l.86) | FULL, 5 of 5 (+ control k8) | accepted |
| B PTRA without SETQ | ZERO (l.87) | ZERO, 3 of 3 | accepted |
| CD cog controls / hub controls | pass (l.210, 211) | pass | gates held |
| C first instruction after taken branch (5 forms + arm) | FOUR = 6 clocks (l.218-223) | all five forms cost 6, flat | accepted (split 4+2 vs 2+4 not decidable) |
| C not taken | 4 (l.224) | 4 | accepted |
| C second | NORMAL (l.225) | 8 - 6 = 2 | accepted |
| C hub JMP D | MIN 13 (l.227), WITHIN (l.228) | lowest 15, highest 22 | accepted |
| D cog CALLA / CALLB / RETA / RETB | STRADDLE +1 (l.233, 236, 241, 244) | +1 at lowest and highest for every offset | accepted |
| D over CALL | +1 OVER CALL (l.246) | 7 - 6 = 1 | accepted |
| D hub CALLA | NEITHER (l.248) | (s,a,b) = (0,0,0) | accepted (a null; see caveats) |
| D hub CALLB | NEITHER (l.250) | (0,0,0) | accepted (a null) |
| D hub JMP | NO ALIGNMENT COST (l.252) | 15 and 15 | accepted (a null) |

## 2. Per-question hand-trace

### Controls shared by arms C and D (l.88-141, 205-211)
- Base: 2 in all three repeats, every pass (l.88-90). EF-035's 2 agrees.
- NOP NOP raw 6 (l.91-93) -> 4. WAITX #10 raw 14 -> 12 (l.94-96). WAITX #11 raw 15 -> 13 (l.97-99). All flat; one-clock resolution shown. Printed l.205: 2, 4, 12, 13.
- WRLONG sweep raw 12 11 10 9 8 7 6 5 in every repeat (l.100-102) -> cost 10..3, eight distinct, identical to the CSV row 223 range `3...10*`; l.206-207: 3, 10; distinct 8, 8, 8. Phase sweep reaches eight hub phases.
- Hub controls: hub base raw 2 (= cog base), hub NOP NOP 6 -> 4, hub WAITX 14/15 -> 12/13, flat (l.124-135, 208). Layout: `@h_ta` = $1D54 (long-aligned), `@h_tu` = $1D95 (one byte past a long), difference minus 1 = $40 = 16 longs (same bank, same slot phase), `@hx_base` = $1CD8 >= $400 (l.209, layout = 1).
- I checked the hub label arithmetic independently from the source's instruction counts: hx_base $1CD8, hx_nop2 $1CE8, hx_wx10 $1D00, hx_wx11 $1D14, h_jmp $1D28, h_calla $1D34, h_calla_r $1D40, h_callb $1D44, h_callb_r $1D50, h_ta $1D54. This agrees with the printed `ptrx` $1D40 (CALLA) and $1D50 (CALLB). Cog side: c_calla_r = $54, c_callb_r = $58, t_tg = $61, all equal to the printed `ptrx` values (l.145-162 CALLA/CALLB $54/$58; RETA/RETB $61, l.163-180). So each call wrote its return address at its PTRx (the rig's premise), including the unaligned offsets.

### A mask (l.21-49)
- Eight cogs running: supervisor 0, `have` = $FF (l.21).
- Negative control: mask 0 -> cogs that saw attention = 0 (l.22).
- Positive controls: mask 1<<n, n = 0..7 -> exactly 1<<n (l.23-30: $01->$01, $02->$02, $04->$04, $08->$08, $10->$10, $20->$20, $40->$40, $80->$80). n = 0 is cog 0's own self strobe (EF-099 reproduced).
- Cases: masks $100, $200, $400, $800, $1000, $2000, $4000, $8000, $FF00 -> 0 in every case (l.31-39). Class lines (l.40-48) all 1 (IGNORED) for b = 8..16. `ctl` TRUE, nI = 9 -> IGNORED. Agrees with print (l.49).
- Reading is the attention flag read ~100 us after the strobe, handshake-structured (clear, ack, strobe, read). Spin2 `COGATN(mask)` hands the whole 32-bit value to `cogatn x` (interpreter `Spin2_interpreter.spin2:1109`, `bc_cogatn` :930), so the upper bits did reach the instruction.

### A interrupt (l.50-64)
Three fresh workers (all on cog 1), each (n0, c1, f1, c2, f2, c3, f3):
- repeat 0: (0, 1, 1, 1, 1, 0, 1) l.50-53; repeat 1: same l.54-57; repeat 2: same l.58-61.
- Gates: n0 = 0 (negative), c2 = 1 >= 1 (positive: another cog's strobe does interrupt), c3 = 0 and f3 = 1 (INT1 off: no ISR, self strobe sets flag, EF-099 reproduced). Not RIG.
- c1 = 1 = c2 -> INT for all three (l.62: 1 1 1). Flags f1 = f2 = 1 in every repeat -> "same" (l.64). Agrees with print.
- Also observed: the flag is still set after the ISR (f1 = 1, f2 = 1): servicing the interrupt does not clear the attention flag, for self and for other-cog strobe alike.

### B (l.65-87)
Cases (S, Q, PTRB, PTRA), all cases reported (reported = 1, l.66...82):
| k | form | S | Q | PTRB | PTRA |
|---|---|---|---|---|---|
| 0 | load, control | $1A94 | none | $1A94 | 0 |
| 1 | load | $A5A0_1A94 | $C3C3_C3C3 | $A5A0_1A94 | $C3C3_C3C3 |
| 2 | load | $5A50_1A94 | none | $5A50_1A94 | 0 |
| 3 | load | $0010_1A94 | $0018_0000 | $0010_1A94 | $0018_0000 |
| 4 | load | $8000_1A94 | $8000_1234 | $8000_1A94 | $8000_1234 |
| 5 | hub, control | $1ABC | $3C3C_3C3C | $1ABC | $3C3C_3C3C |
| 6 | hub | $A5A0_1ABC | $C3C3_C3C3 | $A5A0_1ABC | $C3C3_C3C3 |
| 7 | hub | $8000_1ABC | none | $8000_1ABC | 0 |
| 8 | load, SETQ control | $1A94 | $0001_2340 | $1A94 | $0001_2340 |
- Gates: every test S differs from S[19:0] (except control k5, excluded) and every test Q from Q[19:0]; k8's S and Q below bit 20; @p_hent = $1ABC >= $400 (l.83). Controls k0, k5, k8 reported, PTRB = S, k8 PTRA = Q. No RIG FAIL.
- PTRB: b_cls = FULL for k1-4 and k6-7 (value equals S, differs from S[19:0]). PTRA after SETQ: k1, 3, 4, 5, 6 each = Q (nF = 5 of nQ = 5). PTRA without SETQ: k0, k2, k7 = 0 (nZ = 3 = nN).
- The no-SETQ cases k2 and k7 immediately follow SETQ cases k1 and k6 with distinct Q values, so a stale Q would have shown; it did not (the stale-Q caveat of the header is discriminated, not merely avoided).
- Every started cog ran its image from the low-20-bit address ($1A94 load, $1ABC hub exec) although S bits 31..20 were non-zero (it reported), so S[19:0] is the start address and PTRB takes all 32 bits. That second half is an inference from the cogs having started and run the intended code; the rig did not read the start address separately.

### C (l.88-141, 212-225)
- Per-form cost (raw 8, minus base 2 = 6, flat in all 3 repeats x 8 passes): JMP #rel (l.103-105), JMP #\abs (106-108), JMP D (109-111), TJZ taken (112-114), JMP to cancelled (115-117). Printed l.212-216: cost 6, highest 6 each. All five -> 6 -> C_FOUR; same; arm FOUR (l.223).
- TJZ not taken + NOP: raw 6 -> 4 (l.118-120, l.217 first value) < every taken form (6) so the gate passes; "4" (l.224).
- JMP to NOP NOP: raw 10 -> 8; 8 - 6 = 2 -> NORMAL (l.121-123, l.217, l.225).
- A cancelled instruction that had run would have written t0 = 0 and given a huge interval; it read 6, so it was cancelled as designed.
- Hub JMP D aligned: raw 19 18 17 24 23 22 21 20 (l.136-138), lowest 17 -> cost 15, highest 24 -> 22. hm = 15 -> MIN 13; hx = 22 <= 22 -> WITHIN (l.226-228). The eight values are consecutive, i.e. all eight phases are reached.

### D cog (l.142-180, 229-246)
Raw lowest / highest per case (every repeat identical, all eight passes a consistent sweep):
| case | lowest raw (cost) | highest raw (cost) |
|---|---|---|
| CALLA +0 | 9 (7) | 16 (14) |
| CALLA +1, +2, +3 | 10 (8) | 17 (15) |
| CALLB +0 | 9 (7) | 16 (14) |
| CALLB +1 | 10 (8) | 17 (15) |
| RETA +0 | 15 (13) | 22 (20) |
| RETA +1, +2, +3 | 16 (14) | 23 (21) |
| RETB +0 | 15 (13) | 22 (20) |
| RETB +1 | 16 (14) | 23 (21) |
| CALL #\abs | 8 (6) flat | 8 |
- Differences from offset 0: +1 in both lowest and highest for every offset of every form (printed l.229-244). Return addresses present (see shared controls). STRADDLE +1 for all four forms.
- CALLA +0 (7) - CALL (6) = 1 -> +1 OVER CALL (l.245-246). This difference does not depend on how the 6 splits.
- The numbers match the CSV exactly if the NOP at the target is 2 clocks: CALLA/CALLB 5...12 (+2 = 7...14 observed), RETA/RETB 11...18 (+2 = 13...20 observed), each "+1 if crosses hub long" (observed +1 at every non-aligned offset).

### D hub (l.136-141, 181-204, 247-252)
- CALLA hub, all four cases (aligned/unaligned target, PTRA +0/+1): raw 32 31 30 29 28 27 26 25 in every pass of every repeat, ptrx $1D40 (l.181-192). Lowest cost 25 - 2 = 23 (0x17). s = a = b = 0 -> NEITHER (l.247-248).
- CALLB hub, all four cases: raw 28 27 26 25 24 23 22 21 identically, ptrx $1D50 (l.193-204). Lowest 19 (0x13). (0, 0, 0) -> NEITHER (l.249-250).
- JMP D hub aligned and unaligned: both rows 19 18 17 24 23 22 21 20 (l.136-141); lowest 15 and 15 -> NO ALIGNMENT COST (l.251-252).
- Note CALLA (23) and CALLB (19) differ by four clocks at identical alignment cases: the two call instructions sit at different hub slot phases (the CALLA at $1D3C, long index mod 8 = 7; the CALLB at $1D4C, mod 8 = 3). I suggest the 4 is that placement; I have not tested it. Compare CALLA with CALLA and CALLB with CALLB only.

## 3. RIG FAIL diagnoses

None. 0 RIG FAIL in the log, and my derivation found no case where a gate should have fired and did not (all controls pass by hand: base 2, NOP NOP 4, WAITX 12 and 13, 8 distinct WRLONG costs, hub controls, TJZ-not-taken below every taken form, layout 1, premises ptrx = return address, k0/k5/k8 B controls, n0 = 0, c2 >= 1, c3 = 0 and f3 = 1). No reading outside the pre-registered set. One cosmetic point: the arm C per-form verdict lines print `VERDICT T JMP #rel:` (the case name carries the T prefix); not a defect.

## 4. Draft EF records

Eight records, one Outcome each. The two hub-alignment/straddle nulls (7b, 8) are drafted `NOT-OBSERVED` under §1.5.5 ("a negative measured once is not a property"); the arbiter may prefer to hold them rather than file. Common Applicability string used below: **Rev C P2, one board, 200 MHz (`_clkfreq 200_000_000` from the 20 MHz crystal), `pnut-ts` v1.55.10 `-d`, `.bin` 23,423 bytes, SHA-256 `467273d99b4a15d06adcb8b193e918a82b9c1bce69759f855c7aae70797d7ea1`, no pins, run by Stephen 2026-11-12, log `debug_261112-134335`**.

### EF-NNN · On the 8-cog part, a `COGATN` with any single bit 8..15 set, or with $FF00, raises no cog's attention flag; bits 0..7 reach exactly cogs 0..7 — `CONFIRMED` (documentary silence decided)
*KB:* `language/pasm2/cogatn.yaml`; `language/spin2/methods/cogatn.yaml`; `architecture/cog_attention.yaml`; VO-J-071 (first part)
*Kind:* characterization
*Relation to the documents:* silent for bits 8..15 on the 8-cog part. The documents give the operand as 16 bits ("bits 0..15 represent cogs 0..15", `silicon-doc-text.txt:2020`; CSV row 340 "D[15:0]") and as 8 bits ("lower 8 bits", `p2-datasheet-text.txt` Cog Attention; PASM2 manual p.63 "Dest bit positions 7:0"); none says what a bit for an absent cog does. Served wording "bit N selects cog N" (`cog_attention.yaml:24-27`) is true only for N <= 7 here.
*Applicability:* (common string)
*Coverage:* masks 0, 1<<0..1<<7, 1<<8..1<<15, $FF00, all eight cogs running and polling their own flag (cog 0 by the self strobe), flag read 100 us after the strobe; **not tested:** bits 16..31, the immediate (`#`) form, an upper bit combined with lower bits, attention latency, COGATN issued from a cog other than cog 0.
*Controls:* mask 0 -> no cog (negative); mask 1<<n, n = 0..7 -> exactly cog n (positive, per lane; n = 0 the self strobe of EF-099); eight cogs running = $FF.
*Support:* single-run (one case per mask, handshake-structured: clear, ack, strobe, read)
*Verdicts:* execution completed · observation no cog saw attention for any of the nine upper cases · conformance not applicable (documents silent)
*Status:* accepted
*How proven:* `…/tests/test-evidence-trust-pa-instruction-flow.spin2` arm A mask; log `debug_261112-134335`.
*Result:* `A mask: mask, cogs that saw attention` $0000_0000 → $0000_0000; $0000_0001 → $0000_0001 … $0000_0080 → $0000_0080; $0000_0100 … $0000_8000 → $0000_0000 each; $0000_FF00 → $0000_0000 (l.22-39); `VERDICT A mask: IGNORED` (l.49).
*Transient check (§1.5.5):* the positive lanes (bits 0..7) delivered in the same run with the same 100 us wait and the same flag readout, so a slow or lost read does not explain the upper-bit null; a delayed strobe longer than 100 us is not excluded.

### EF-NNN · A cog that strobes itself with `COGATN` while its INT1 is armed on event 14 takes the attention interrupt exactly as it does for another cog's strobe, and the attention flag stays set after the interrupt — `CONFIRMED` (characterisation)
*KB:* `language/pasm2/cogatn.yaml` (`self_attention`); `architecture/cog_attention.yaml` (`self_signal`); `architecture/interrupts.yaml`; `language/pasm2/setint1.yaml`; VO-J-071 (open part); extends EF-099
*Kind:* characterization
*Relation to the documents:* silent on the self case. Event 14 is "requested by another cog or other cogs" (`silicon-doc-text.txt:2053`) and "Attention requested by other cog(s)" (:2290), against the strobe causing "an 'attention' event for POLLATN/WAITATN and interrupt use" (:2020); the "other cog" wording could be read to exclude self; measured: it does not.
*Applicability:* (common string)
*Coverage:* INT1 on event 14 (`SETINT1 #14`) in a fresh cog 1 worker, ISR increments a counter and `RETI1`; 1,000-pass interruptible `DJNZ` windows; self strobe by `COGATN` of the worker's own bit in PASM; **not tested:** INT2/INT3, the Spin2 `COGATN()` self strobe with an interrupt, a self strobe while the cog sits in a WAIT instruction (not interruptible), more than one strobe per window, the ISR count with the flag left uncleared before a second strobe.
*Controls:* no strobe -> count 0 (negative); another cog's strobe with INT1 armed -> count 1 (positive); self strobe with INT1 off -> count 0 and flag 1 (EF-099 premise reproduced).
*Support:* repeated (3 fresh workers, identical records)
*Verdicts:* execution completed · observation INTERRUPTS: self-strobe ISR count 1 = other-cog count 1 in all three; flag after = 1 in both · conformance not applicable (documents silent)
*Status:* accepted
*How proven:* `…/tests/test-evidence-trust-pa-instruction-flow.spin2` arm A interrupt; log `debug_261112-134335`.
*Result:* per repeat `no strobe` ISR count $0000_0000; `self strobe, INT1 armed: ISR count, flag after` $0000_0001 $0000_0001; `other cog's strobe, INT1 armed` $0000_0001 $0000_0001; `self strobe, INT1 off` $0000_0000 $0000_0001 (l.50-61); classes 1 1 1 (l.62); `VERDICT A interrupt: INTERRUPTS` (l.63); flag same (l.64).

### EF-NNN · `COGINIT` writes all 32 bits of S into the new cog's `PTRB` in both the load and the hub-exec forms; the start address is taken from S[19:0] — `CONFIRMED`
*KB:* `language/pasm2/coginit.yaml`; `language/spin2/methods/coginit.yaml`; VO-J-072 (PTRB part)
*Kind:* conformance · characterization
*Relation to the documents:* documents-conflict, resolved. Silicon Doc "This 32-bit value will be written into the target cog's PTRB register" (`silicon-doc-text.txt:395-398`) agrees; CSV row 234 and the datasheet "S[19:0] sets hub startup address and PTRB of cog" contradicts if read as PTRB = S[19:0] (also served at `coginit.yaml:5,12-13,31` as "Parallax's documents differ").
*Applicability:* (common string)
*Coverage:* load form (D = COGEXEC_NEW) with S bits 31..20 = $A5A, $5A5, bit 20 only, bit 31 only; hub-exec form (D = HUBEXEC_NEW) with $A5A and bit 31; image addresses $1A94 (load) and $1ABC (hub exec, >= $400); inline PASM `COGINIT D,S WC`; **not tested:** S with bit 19 set, COGINIT of a named cog or a pair, Spin2 `coginit`, S above $FFFFF in LUT-exec form.
*Controls:* S with bits 31..20 clear in each form (k0, k5): PTRB = S; S differs from S[19:0] in every test case so FULL and LOW20 cannot coincide; distinct S per case so a stale PTRB would read OTHER; every started cog reported.
*Support:* single-run (one case per pattern; 6 test cases + 2 controls)
*Verdicts:* execution completed · observation FULL, 6 of 6 · conformance satisfies the Silicon Doc, contradicts the CSV/datasheet wording
*Status:* accepted
*How proven:* `…/tests/test-evidence-trust-pa-instruction-flow.spin2` arm B; log `debug_261112-134335`.
*Result:* `B case: S, SETQ, PTRB, PTRA` $A5A0_1A94 $C3C3_C3C3 $A5A0_1A94 $C3C3_C3C3; $5A50_1A94 $0 $5A50_1A94 $0; $0010_1A94 $0018_0000 $0010_1A94 $0018_0000; $8000_1A94 $8000_1234 $8000_1A94 $8000_1234; hub: $A5A0_1ABC $C3C3_C3C3 $A5A0_1ABC $C3C3_C3C3; $8000_1ABC $0 $8000_1ABC $0 (l.67-80); `VERDICT B PTRB load form: FULL`, `hub-exec form: FULL` (l.84-85). The start address half is read from the cogs having started and run the code at the low-20-bit address.

### EF-NNN · A `SETQ` before `COGINIT` writes all 32 bits of its value into the new cog's `PTRA`; with no `SETQ` the new cog's `PTRA` is 0 — `CONFIRMED`
*KB:* `language/pasm2/coginit.yaml`; `language/pasm2/setq.yaml`; `language/spin2/methods/coginit.yaml`; VO-J-072 (PTRA part)
*Kind:* conformance
*Relation to the documents:* agrees: "If COGINIT is preceded by SETQ, the SETQ value will be written into the target cog's PTRA register … If no SETQ is used, the target cog's PTRA register will be cleared to zero" (`silicon-doc-text.txt:404`; CSV row 234 "Prior SETQ sets PTRA of cog"). The documents do not state the width; measured 32.
*Applicability:* (common string)
*Coverage:* SETQ Q = $C3C3_C3C3 (load and hub exec), $0018_0000, $8000_1234, $3C3C_3C3C (hub exec) with PTRA = Q in all five; no-SETQ in load (k0, k2) and hub-exec (k7); **not tested:** SETQ2, SETQ with a stack-pointer-style value, a SETQ separated from the COGINIT by other instructions, COGINIT preceded by an unrelated earlier SETQ other than via cases 1->2 and 6->7.
*Controls:* SETQ control k8 (Q = $0001_2340, below bit 20, where FULL and LOW20 coincide) PTRA = Q before any width is read; the two no-SETQ cases right after SETQ cases (k2 after k1, k7 after k6) read 0, so a stale Q is not carried.
*Support:* single-run
*Verdicts:* execution completed · observation FULL 5 of 5, ZERO 3 of 3 · conformance satisfies
*Status:* accepted
*How proven:* arm B of the same program; log `debug_261112-134335`.
*Result:* PTRA $C3C3_C3C3, $0018_0000, $8000_1234, $3C3C_3C3C, $C3C3_C3C3 (cases 1, 3, 4, 5, 6); $0000_0000 for cases 0, 2, 7; control $0001_2340 (l.65-82); `VERDICT B PTRA after SETQ: FULL`, `PTRA without SETQ: ZERO` (l.86-87).

### EF-NNN · In cog execution a taken branch and the instruction after it take 6 clocks together (JMP #rel, JMP #\abs, JMP D, taken TJZ, and a JMP into a cancelled instruction); the 6 does not show whether the branch is 4 and the next instruction 2, or the reverse — `CONFIRMED` (characterisation)
*KB:* `architecture/cog.yaml` (`post_branch_first_instruction`, :15-18, :167-168, :219); `language/pasm2/concepts/cog_hub_execution.yaml` (:62, :378); `language/pasm2/jmp.yaml`; `language/pasm2/tjz.yaml`; VO-J-073
*Kind:* conformance · characterization
*Relation to the documents:* documents-conflict on the first instruction after a branch: "at least four" (`silicon-doc-text.txt:286`) against "at least five" (`p2-hardware-manual-text.txt:394, 438`; `p2-datasheet-text.txt:622`); CSV rows 317/402 give JMP 4, row 174 TJZ "2 or 4", row 1 NOP 2. Measured 6 = 4 + 2 agrees with CSV + SD:286 (as the CSV's 4-clock JMP plus a normal 2-clock NOP). Arithmetic: a 7 or higher total would be needed for a first instruction of at least 5 clocks after a branch of at least 2 clocks; 7, 8 and 9 were not seen. HM:395 "(at least five clocks, if following a branch)" for a cancelled instruction likewise is not what a 6-clock total allows, since the cancelled form also read 6.
*Applicability:* (common string)
*Coverage:* GETCT-bracketed branch to a NOP then GETCT, eight hub-phase passes (K = 0..7) x 3 fresh-cog repeats per form, flat in all; NOT-taken TJZ + NOP; JMP to NOP NOP; **not tested:** branches in LUT or hub-to-cog, a first instruction other than NOP/cancelled, relative JMP out of range, the split of the 6 (GETCT intervals do not show it), DJNZ/other conditional branches, the "at least five" claim measured by any means other than this total.
*Controls:* base 2, NOP NOP 4, WAITX #10/#11 12/13 each flat; WRLONG sweep 8 distinct in 3 repeats; not-taken TJZ + NOP (4) below every taken form (6) as a nearby control; JMP to NOP NOP 8 = 6 + 2.
*Support:* repeated (3 repeats x 8 passes, identical)
*Verdicts:* execution completed · observation FOUR (6) for all five forms · conformance satisfies the CSV/SD:286 reading; not consistent with a per-instruction "at least five" added to a branch of 2 or more
*Status:* accepted
*How proven:* arm C of the same program; log `debug_261112-134335`.
*Result:* `T JMP #rel rep 0 clocks 8 8 8 8 8 8 8 8` (and #\abs, JMP D, TJZ taken, JMP to cancelled, all three repeats) (l.103-117); `C TJZ not taken, JMP to NOP NOP: case costs` $4 $8 $6 (l.217); `VERDICT C: FOUR` (l.223), `C not taken: 4` (l.224), `C second: NORMAL` (l.225). **Published wording must not claim the 4+2 / 2+4 split.**

### EF-NNN · In hub execution, a `JMP D` to a long-aligned hub NOP followed by `GETCT` costs 15 clocks at best and 22 at worst across the eight hub phases — `CONFIRMED`
*KB:* `language/pasm2/concepts/cog_hub_execution.yaml` (:33, :73, :78, :155); `architecture/cog.yaml` (:117, :223); `language/pasm2/jmp.yaml` (`range: 4 / 13...20`); VO-J-073 (hub part)
*Kind:* conformance
*Relation to the documents:* agrees: minimum 13 clocks (`silicon-doc-text.txt:351`; CSV row 317 hub `13...20`) plus the 2-clock NOP = 15...22 observed. The HM "13 or 14" (:394, :438) reading MIN 14 (= 16) was not observed.
*Applicability:* (common string)
*Coverage:* hub-exec `JMP D` (D = register holding a hub address) from hub exec to the long-aligned target, eight passes x 3 repeats, lowest and highest each stable; **not tested:** hub `JMP #rel`, cog-to-hub branches, a first instruction other than NOP.
*Controls:* hub base = cog base (2), hub NOP NOP 4, hub WAITX 12/13, each flat; layout premise (aligned target `$1D54`).
*Support:* repeated (3 x 8, identical)
*Verdicts:* execution completed · observation MIN 13 (15 observed), highest 22 · conformance satisfies
*Status:* accepted
*How proven:* arm C hub of the same program; log `debug_261112-134335`.
*Result:* `T hub JMP D aligned rep 0 clocks 19 18 17 24 23 22 21 20` (l.136-138); `C hub JMP D aligned: lowest, highest cost` $0000_000F $0000_0016 (l.226); `VERDICT C hub: MIN 13`, `C hub highest: WITHIN` (l.227-228).

### EF-NNN · In cog execution `CALLA`, `CALLB`, `RETA` and `RETB` each cost one more clock when `PTRA`/`PTRB` is not long-aligned (offsets +1, +2, +3 for A; +1 for B), at the lowest and the highest cost; `CALLA` costs one more than `CALL` — `CONFIRMED`
*KB:* `language/pasm2/calla.yaml`; `language/pasm2/callb.yaml`; `language/pasm2/reta.yaml`; `language/pasm2/retb.yaml`; `language/pasm2/call.yaml`; VO-J-074 (cog part)
*Kind:* conformance
*Relation to the documents:* agrees: CSV rows 320-323 and 404-405 give CALLA/CALLB `5...12 *`, RETA/RETB `11...18 *`, header "* +1 if crosses hub long" (served `calla.yaml:22`, `reta.yaml:13`); CALL 4 (CSV row 403). Observed cost with a 2-clock NOP target: CALLA/CALLB 7...14, RETA/RETB 13...20, each 8...15 and 14...21 at a crossing offset; CALL 6; CALLA +0 7.
*Applicability:* (common string)
*Coverage:* CALLA `#\abs` with PTRA at slot + 0, 1, 2, 3; CALLB with PTRB at slot + 0, 1; RETA/RETB reading a long placed at the same offsets; target in cog RAM; **not tested:** hub RETA/RETB, LUT execution, PTRB offsets 2 and 3, `CALLPA`/`CALLPB`, CALLA with register D.
*Controls:* each call left its return address at its PTRx (cog address $54 for CALLA, $58 for CALLB, read back at the unaligned address); `CALL #\abs` flat at 6; cog controls pass; eight passes cover eight hub phases.
*Support:* repeated (3 x 8, identical)
*Verdicts:* execution completed · observation STRADDLE +1 (lowest and highest) for all four forms; +1 over CALL · conformance satisfies
*Status:* accepted
*How proven:* arm D cog of the same program; log `debug_261112-134335`.
*Result:* `T CALLA +0 rep 0 clocks 16 15 14 13 12 11 10 9 ptrx $0000_0054`; `T CALLA +1/+2/+3 … 17 16 15 14 13 12 11 10`; `CALLB +0 … 16…9 ptrx $…58`, `+1 … 17…10`; `RETA +0 … 20 19 18 17 16 15 22 21`, `+1/+2/+3 … 21 20 19 18 17 16 23 22`; `RETB` the same (l.145-180); `D CALL #\abs cost, CALLA +0 lowest cost` $6 $7 (l.245); `VERDICT D cog CALLA/CALLB/RETA/RETB: STRADDLE +1`, `D over CALL: +1 OVER CALL` (l.233, 236, 241, 244, 246). The cause is the PTRx crossing; the cog target is a cog address, so the target's alignment cannot apply here.

### EF-NNN · From hub execution, `CALLA D`, `CALLB D` and `JMP D` cost the same clocks, pass for pass, to a target one byte past a long as to a long-aligned target, and `CALLA`/`CALLB` cost the same with PTRx at +0 and +1: the documented +1 for a non-long-aligned hub target and the +1 PTRx straddle were not observed in hub execution — `NOT-OBSERVED`
*KB:* `language/pasm2/concepts/cog_hub_execution.yaml` (:33, :155-159, :296, :327-328); `architecture/cog.yaml` (:117, :223); `language/pasm2/calla.yaml`; `language/pasm2/callb.yaml`; `language/pasm2/jmp.yaml`; VO-J-074 (hub part)
*Kind:* characterization · conformance
*Relation to the documents:* contradicts, for the cases tested: "If the instruction being branched to is not long-aligned, one additional clock cycle is required" (`silicon-doc-text.txt:351`; `p2-hardware-manual-text.txt:458`; datasheet :657), PASM2 manual p.57 footnote "+1 clock cycle if target address isn't long-aligned in Hub RAM" (`pasm2-manual-text.txt:1671`), and CSV "* +1 if crosses hub long" for the hub column (rows 320, 322, 404, 405).
*Applicability:* (common string)
*Coverage:* hub-exec callers `calla t_p2`, `callb t_p2`, `jmp t_p2`; targets: aligned `$1D54` and unaligned `$1D95` (one byte past a long, 16 longs = same slot phase and bank); CALLA/CALLB at PTRx = slot + 0 and slot + 1 for both targets (four cases per form); eight passes x 3 repeats; the return address verified at PTRx for every case; **not tested:** unaligned byte offsets +2 and +3, a different slot phase for the unaligned target, relative `JMP #`, a cog-to-hub branch to an unaligned target, hub RETA/RETB, other PTRx offsets, instructions longer in the stream than the three used.
*Controls:* hub base 2, hub NOP NOP 4, hub WAITX 12/13, each flat; the cog-execution straddle +1 of the previous record in the same run (so a +1 at a PTRx crossing is detectable by this program, in cog execution); layout premise 1; return address at PTRx in every case.
*Support:* repeated (3 x 8, identical)
*Verdicts:* execution completed · observation NEITHER (CALLA), NEITHER (CALLB), NO ALIGNMENT COST (JMP) · conformance violates the documented +1 for non-long-aligned hub targets, for the cases tested
*Status:* accepted
*How proven:* arm D hub of the same program; log `debug_261112-134335`.
*Result:* hub CALLA, all four cases, every repeat: `clocks 32 31 30 29 28 27 26 25 ptrx $0000_1D40` (l.181-192); hub CALLB all four: `clocks 28 27 26 25 24 23 22 21 ptrx $0000_1D50` (l.193-204); hub JMP D aligned and unaligned both `clocks 19 18 17 24 23 22 21 20` (l.136-141); `D hub: aligned +0 lowest cost, straddle, alignment, both` $0000_0017 $0 $0 $0 and $0000_0013 $0 $0 $0 (l.247, 249); `D hub JMP D: aligned, unaligned lowest cost` $0000_000F $0000_000F (l.251).
*Transient check (§1.5.5):* the identity holds at every one of eight hub phases and three repeats, so a phase coincidence of one case is excluded; what could still make the absence local is the one-byte offset and the same-slot-phase placement of the unaligned target. The run shows the unaligned code executing as intended (DONE reached with a sane interval), so the target was not silently rounded down to a long; I did not independently check the byte at which fetch began.

## 5. Finding candidates

(a) Served statements a result contradicts or leaves unqualified:
1. **Hub alignment +1 (contradicted for JMP D / CALLA D / CALLB D from hub exec to a target +1 byte):**
   - `deliverables/ai/P2/language/pasm2/concepts/cog_hub_execution.yaml:328` "A branch to a hub address that is not long-aligned takes one additional clock"; `:296` `misalignment_cost: "+1 clock if target instruction is not long-aligned"`; `:33`, `:73`, `:78`, `:155-159` (JMP/CALL/RET/DJNZ "minimum 13 clocks (hub, +1 if target not long-aligned)"); `:350` right: "… one more if the target is not long-aligned".
   - `deliverables/ai/P2/architecture/cog.yaml:117` and `:223` `"Minimum 13 clocks (+1 if not long-aligned)"`.
   - `calla.yaml:22` / `callb.yaml:24` word it as "Parallax's documents also give +1 clock if the target address isn't long-aligned" (attributed, so not a false statement; the measured non-observation is an addition to make).
   These state the penalty as fact (the first two files) and are contradicted for the tested cases; wording needs "documented, not observed in hub-exec JMP D / CALLA D / CALLB D to a +1-byte target" unless a wider test finds the cost.
2. **`cog.yaml:18,219`, `cog_hub_execution.yaml:62`**: "the first instruction following the branch takes at least four clock cycles; Parallax's documents also give at least five". A 6-clock total for branch + NOP excludes the "five" as a per-instruction cost added to a 2-or-more-clock branch; the wording can now say the measured total and that the split is not shown.
3. **`coginit.yaml:5,12-13,31`** "Parallax's documents differ on whether all 32 bits or Src[19:0] are written": measured, all 32 bits; the datasheet/CSV "S[19:0] sets hub startup address and PTRB" is correct for the startup address and wrong for PTRB width if read as PTRB.
4. **`cogatn.yaml:26` and `cog_attention.yaml:49`** "Not documented: whether a self strobe also triggers an attention interrupt": now measured: it does (INT1 on event 14; INT2/INT3 not tested).
5. **`cog_attention.yaml:24-27`, `cogatn.yaml:7-9`** "bit N selects cog N / bits 0..15 represent cogs 0..15": on the 8-cog part bits 8..15 select no cog and no cog aliases them; add this.

(b) Unexplained, recorded, not chased:
- Hub-exec CALLA lowest cost 23 vs CALLB 19 at identical alignment cases (4 clocks apart); hypothesis, untested: the two call instructions sit at different hub slot phases. Do not compare CALLA with CALLB in hub exec.
- The cog-execution PTRx straddle (+1 at every pass) does not appear in hub execution (identical rows). The rig shows it, the rig does not explain it; hypothesis untested: in hub exec the cost is set by an absolute hub slot and FIFO refill that absorbs the extra clock.
- Hub CALLA/CALLB lowest observed (23/19 including the 2-clock NOP) is not the CSV's minimum 14; the sweep covers eight values only, so this is not a contradiction.

## 6. Supersession / agreement notes

Ledger scan: entries `EF-001..EF-123` (next id EF-124); no entry measures COGATN upper bits, the attention interrupt, COGINIT PTRB/PTRA width, taken-branch cost, hub alignment or CALLA/CALLB/RETA/RETB clocks, so **nothing is superseded**.
- **EF-099** (`COGATN` self strobe raises the flag; interrupt path "not tested"): **agrees**, reproduced inside this run (c3/f3 control: flag 1 with INT1 off; mask 1 line l.23). The A-interrupt record **extends** it to the interrupt path; EF-099 stays valid; its *Limits* line "the attention interrupt path not tested" is closed by the new record (EF-INDEX row for EF-099 "RI (draft): interrupt path not tested" should point at it).
- **EF-035** (back-to-back GETCT = 2): **agrees** (base 2, l.88-90, 124-126).
- **EF-113** (COGINIT: PA and PB take the image's values; Q reads $1F7): not contradicted; the PTRA/PTRB hand-over here is a different register pair (PTRA/PTRB, not PA/PB).
- **EF-120** (COGINIT return value with all cogs busy): unrelated to this run.
- **EF-122** (`SKIPF` from hub, 22 clocks): no overlap.
- **EF-109** (`CALLA`/`RETA`, `CALLB`/`RETB` do not suspend skip patterns): no overlap; costs here do not involve skip.
