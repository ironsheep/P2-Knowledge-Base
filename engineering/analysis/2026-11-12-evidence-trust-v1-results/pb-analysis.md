# P-B E1 map: analysis of the 2026-11-12 run

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pb-e1-map.spin2`
Log: `.../tests/logs/debug_261112-134346.log` (570 lines; `L<n>` below is a log line number). Design: `engineering/analysis/2026-11-10-evidence-trust-v1-rig-design/pb-design.md`.
Run 2026-11-12 (Stephen), 60 cases x 3 fresh-cog runs = 180 RUN rows (L23-L515), RIG OK (L518), VERDICT/MAP lines L519-L564 (46 physical lines; the brief's "34" counted something narrower), END (L565).

Method statement (brief item 2): I read every one of the 180 RUN rows (all fields) and the region lines for one run of every family plus every unusual case (C_EF067, C_ALTS1, H_ALTR, H_ALTS, H_ALTSN, H_ALTGN, H_ALTSB, H_ALTSW, H_ALTI, S_ALTGN1, H_AMM, H_APP, H_AM, H_BPP, H_BP, H_BM, HK_WR, HK_Q2RD, HK_Q2WM, HA_AUG, HA_ABS, HA_FILL (L506/L508), HA_AUGD). I re-derived each reading by hand from the raw fields against the table in the source (`ctab`, L1797-L1856) and the classify/sside logic. I wrote no script (the brief's "by script" was optional; the tables are regular and every triple of repeats was read directly). Stability across the three repeats is also machine-confirmed: a differing repeat would have printed NO READING, and none did.

**My derivation agrees with every printed verdict.** No rig defect found. The one place the printed text can mislead is the group MAP lines (see "MIXED explained").

## 1. Summary table

| Question | Verdict (hand-derived = printed) | Status |
|---|---|---|
| Controls (C_SINGLE, C_BLK, C_ALTD1, C_EF067, C_PRB_D, C_PRB_S, C_ALTS1, all P_* / CK_* / CA_* controls) | all read their documented value in all 3 repeats; RIG OK L518 | accepted as gates |
| C_EF067 reproduces EF-067 | +4, n=4 at the ALTD target from long 16 (L50, L53, L56) | accepted (agrees EF-067) |
| ALTx set between SETQ #3 and rdlong ptra++: ALTR, ALTB, ALTSN, ALTSB, ALTSW, ALTI (D-side) | E1: +4, 4 longs at the intended region A, nothing at the literal D | accepted |
| ALTS, ALTGN, ALTGB, ALTGW (S-side, substitute ptrb++) | S SUBSTITUTED, E1: 4 longs from long 32, PTRB +4, PTRA 0 | accepted |
| ALTGN/ALTGB/ALTGW with no SETQ (3 single cases) | S SUBSTITUTED: one long from long 32, PTRB +4, PTRA 0 | accepted |
| N-field cases: any NOT AS RDLONG? | none; all six acted as the RDLONG's D/S alteration (N = 0) | accepted (N = 0 only) |
| ALTD x pointer forms (ptra--, ++ptra, --ptra, ptrb++, ptrb--, ++ptrb, --ptrb) | plain step (+-4) and 4 longs in all 7; post-modify forms read from PTRx (E1); pre-modify forms read from the plain pre-modified address (E1 PLAIN ADDRESS) | accepted |
| ALTD x transfer kinds (wrlong, wmlong, setq2 rdlong, setq2 wrlong, setq2 wmlong) | E1 in all 5: +4, 4 longs at the ALTD target | accepted |
| AUGS: setq #3, rdlong ptra++[##24] | E1: +24 (the plain index), 4 longs; the documented index override (+16) did not apply | accepted |
| AUGS: setq #3, rdlong ##H_ABS (no PTRx) | 4 longs transferred, pointer untouched (count survives AUGS) | accepted |
| AUGD (assembler's, consumed by the transfer): setq #3, wrlong ##FILL_V, ptra++ | E1: +4, 4 longs of FILL_V (vs +16 with the 9-bit filler) | accepted |
| lone AUGD: setq #3, augd, rdlong ptra++ | printed OTHER (spill 3). Pointer +4, 4 longs at A, AUGD still pending afterwards; 3 further non-SENT slots, location not printed | accepted for step/count/pending; **spill unexplained** (see section 3) |
| MAP lines | ALTx, ALTD-pointer, AUGS/AUGD print MIXED; ALTD-kind prints E1; ALTx-single prints S SUBSTITUTED, BLOCK STEP | see "MIXED explained" |
| RIG FAIL | 0 | none |
| NO READING | 0 | none |

## 2. Per-question hand-trace

Common clean fields in every run except HA_AUGD: spill 0, dmg 0, probeD $0000_00AA, probeS $0000_0055, before = loaded address ($0000_5264 read cases, $0000_52EC write cases; S-side cases also PTRB before $0000_52A4 = PTRA + 64 = long 32). Region fields are "where start n" = 1 (intended region), source-long index, longs in order.

### Controls (gates), all three repeats identical
- C_SINGLE L23/L26/L29: delta +4, n=1, start 16. C_BLK L32/L35/L38: +16, n=4, start 16.
- C_ALTD1 L41-L47: +4, n=1, where 1 (the ALTD target region A, not the literal D region B), start 16.
- C_EF067 L50-L56: delta +4, where 1, start 16, n=4; region A line L51: slots 2..5 = $A5A0_0010..13. This is EF-067's result, reproduced: ALTD cancels the block step (+4, not +16), the block still lands whole at the ALTD target.
- C_PRB_D L59-L61: probeD $1357_9AAA = ($1357_9A00 >> 9 << 9) | $AA (the encoded AUGD), probeS $55. C_PRB_S L62-L64: probeS $2468_AC55, probeD $AA. Both probes see a pending AUG, so the HA_AUGD probe reading is meaningful.
- C_ALTS1 L65-L71 (alts, rdlong ptra++, no SETQ): delta 0, ptrbDelta +4, where 1, start 32, n=1; PTRB $52A4 -> $52A8. A substitution is visible to the rig.
- Pointer controls: ptra-- -4/n1/16 (L191), -16/n4/16 (L200); ++ptra +4/n1/17 (L218), +16/n4/20 (L227); --ptra -4/n1/15 (L245), -16/n4/12 (L254); the six PTRB controls the same (L272-L368). Kind controls: CK_WR/CK_WM/CK_Q2WR/CK_Q2WM +16 n4 (L380, L392, L422, L434), CK_Q2RD +16 n4 start 16 (L404). AUG controls: CA_AUGPL +24 n1 (L446), CA_ABSREG 0 n4 (L464), CA_ABS1 0 n1 (L473), CA_FILL9 +16 n4 (L491), CA_FILL1 +4 n1 (L497).

### ALTx group: setq #3, ALTx, rdlong ptra++ (BLK 16, PL 4, N 4)
D-side (literal D = region B, target = region A):

| Case | RUN rows | delta | where / start / n | Derivation | Reading |
|---|---|---|---|---|---|
| H_ALTR | L74-L80 | +4 | 1 / 16 / 4 | where INT, delta == PL, n == 4, start == BS 16 | E1 |
| H_ALTB | L92-L98 | +4 | 1 / 16 / 4 | same | E1 |
| H_ALTSN | L101-L107 | +4 | 1 / 16 / 4 | same (region lines L102: A = $A5A0_0010..13, B all SENT) | E1 |
| H_ALTSB | L119-L125 | +4 | 1 / 16 / 4 | same | E1 |
| H_ALTSW | L137-L143 | +4 | 1 / 16 / 4 | same | E1 |
| H_ALTI | L155-L161 | +4 | 1 / 16 / 4 | same | E1 |

Every D-side ALTx redirected the destination (region B, the literal D, stayed all SENT) and the pointer took +4. Printed L519, L522, L523, L526, L529, L532: agree.

S-side (PTRA long 16, substitute ptrb++, PTRB long 32):

| Case | RUN rows | delta (PTRA) | ptrbDelta | where / start / n | Reading |
|---|---|---|---|---|---|
| H_ALTS | L83-L89 | 0 | +4 | 1 / 32 / 4 | S SUBSTITUTED, E1 |
| H_ALTGN | L110-L116 | 0 | +4 | 1 / 32 / 4 | S SUBSTITUTED, E1 |
| H_ALTGB | L128-L134 | 0 | +4 | 1 / 32 / 4 | S SUBSTITUTED, E1 |
| H_ALTGW | L146-L152 | 0 | +4 | 1 / 32 / 4 | S SUBSTITUTED, E1 |

Hand check on H_ALTS (L83/L84): region A slots 2..5 = $A5A0_0020..23 (long 32..35), PTRA $5264 -> $5264, PTRB $52A4 -> $52A8; start 32 == SUB_START, dA 0, dB 4 == PL, n 4 -> S SUBSTITUTED, E1. Printed L520-L521, L524-L525, L527-L528, L530-L531: agree. The count survives (4 longs) and PTRB steps the plain +4 (a SETQ block ptrb++ is +16, P_BPP_B L281).

ALTx single group (no SETQ; N 1; BLK = PL = 4): S_ALTGN1 L164-L170, S_ALTGB1 L173-L179, S_ALTGW1 L182-L188 all: delta 0, ptrbDelta +4, where 1, start 32, n 1 -> S SUBSTITUTED (printed L533-L535; MAP L555-L557: 3 SUB-BLOCK, "S SUBSTITUTED, BLOCK STEP" - for N=1 BLOCK and E1 coincide).

N-field cases (ALTSN, ALTGN, ALTSB, ALTGB, ALTSW, ALTGW, S_ALTGN1/GB1/GW1; N = 0): none gave NOT AS RDLONG; each source long landed, so each act as the RDLONG with D redirected (ALTS*) or S replaced (ALTG*). No "literal D landed" and no "literal S kept" occurred, so the N-field caveat lines never fired.

ALTD is the 11th ALTx: it is C_EF067 (above) and EF-067.

### Pointer group: ALTD between SETQ #3 and rdlong at each form (BLK +-16, PL +-4)

| Case | RUN rows | delta | where / start / n | block-form start | plain-address start | Reading |
|---|---|---|---|---|---|---|
| H_AMM ptra-- | L209-L215 | -4 | 1 / 16 / 4 | 16 (L200) | 16 | E1 |
| H_APP ++ptra | L236-L242 | +4 | 1 / 17 / 4 | 20 (L227) | 17 (L218) | E1 PLAIN ADDRESS |
| H_AM --ptra | L263-L269 | -4 | 1 / 15 / 4 | 12 (L254) | 15 (L245) | E1 PLAIN ADDRESS |
| H_BPP ptrb++ | L290-L296 | +4 | 1 / 16 / 4 | 16 | 16 | E1 |
| H_BMM ptrb-- | L317-L323 | -4 | 1 / 16 / 4 | 16 | 16 | E1 |
| H_BP ++ptrb | L344-L350 | +4 | 1 / 17 / 4 | 20 | 17 | E1 PLAIN ADDRESS |
| H_BM --ptrb | L371-L377 | -4 | 1 / 15 / 4 | 12 | 15 | E1 PLAIN ADDRESS |

Region lines: H_APP slots 2..5 = $A5A0_0011..14 (L237), H_AM = $A5A0_000F..12 (L264), H_BP = $11..14, H_BM = $0F..12. In H_APP the four longs are 17,18,19,20 (the block ++ptra would give 20,21,22,23); in H_AM they are 15,16,17,18 (the block --ptra would give 12..15). Printed L536-L542: agree. MAP L558: counts E1 3, E1PA 4.

### Kind group: ALTD between SETQ/SETQ2 and each transfer kind, ptra++ (BLK 16, PL 4)
HK_WR L386-L390, HK_WM L398-L402, HK_Q2RD L413-L419, HK_Q2WR L428-L432, HK_Q2WM L440-L444: all delta +4, where 1, n 4, spill 0; start 2 for the four write cases = the ALTD-redirected wsrc[2..5] (hub W slots 2..5 = $C1C2_C3D2..D5, L387; trap values $7E7D_7C7x absent), start 16 for HK_Q2RD with LUT A = $A5A0_0010..13 (L414), LUT B all SENT. -> E1 in all five. Printed L543-L547, MAP L560-L562: agree.

### AUG group
- HA_AUG (setq #3, rdlong ptra++[##24], assembler AUGS between), L455-L461: delta +24, where 1, start 16, n 4. BLK is 16 (the index overridden by the number of longs, SD:7220-7222) and PL is 24 (the plain index, CA_AUGPL +24, L446). +24 == PL != BLK -> E1. The AUGS cancelled the index override, so the plain index was used; the count survived. Printed L548: agrees.
- HA_ABS (setq #3, rdlong ##H_ABS, AUGS between, no PTRx), L482-L488: delta 0, where 1, start 16, n 4 (region A L483 = $A5A0_0010..13). BLK = PL = 0, so BLOCK STEP means 4 longs (SETQ lost would be 1). Printed L549 "BLOCK STEP, every long moved (this form has no PTRx)": agrees. It is not a test of E1 (no PTRx step).
- HA_FILL (setq #3, wrlong ##FILL_V, ptra++, AUGD between and consumed by the transfer), L503-L507: delta +4, n 4, hub W slots 2..5 = $9A8B_7C6D (L506, L508). CA_FILL9 (no AUGD, 9-bit filler) is +16 n 4 (L491). +4 == PL != BLK -> E1. Printed L550: agrees.
- HA_AUGD (setq #3, augd #AUGD_V, rdlong ptra++), L509-L517: delta +4, ptrbDelta 0, where 1, start 16, n 4, **spill 3**, dmg 0, probeD $1357_9AAA, probeS $55 in all 3 repeats. Region A = $A5A0_0010..13 (L510), region B all SENT (L511).
  - classify: thb true; probes: probeS == $55 OK, probeD == pend(...) accepted for this case; `tsp <> 0` -> R_OTHER (rig behaves as pre-registered; OTHER is in the registered set, so this is a reading, not a RIG FAIL). Printed L551 (OTHER) and L552 (PENDING): agree with my derivation.
  - What the raw values say: the block count survived (4 longs, intended region), the step is the plain +4 (BLK would be +16), the AUGD was not consumed by the RDLONG or the MOV (the later WRLONG #PROBE_D read $1357_9AAA). The pending AUGD agrees with the CSV text ("next #D occurrence", CSV:433) and with C_PRB_D (a pending AUGD survives a MOV).
  - What the raw values do not say: which 3 slots are non-SENT. See section 3.

### MIXED explained (brief point 9)
The group counters key on the printed reading, so a MIXED line can mean either "different behaviours" or "same behaviour, two labels".

1. **MAP "ALTx between SETQ and rdlong ptra++" (L553-L554): E1 x6, SUB-E1 x4 -> MIXED.** One behaviour, two labels. D-side ALTx redirect the destination and the pointer takes +4 (E1); S-side ALTx substitute the source expression and the substituted pointer (PTRB) takes +4 (S SUBSTITUTED, E1). In all ten the 4 longs transfer and the pointer that supplied the address steps by the plain expression's step. The split is by which operand the ALTx alters, not by whether the block step is cancelled.
2. **MAP "ALTD between SETQ and each pointer form" (L558-L559): E1 x3 (ptra--, ptrb++, ptrb--), E1 PLAIN ADDRESS x4 (++ptra, --ptra, ++ptrb, --ptrb) -> MIXED.** A real form-dependent difference, and it falls exactly on post-modify against pre-modify. In all 7 the step is the plain +-4 and 4 longs land. In the 3 post-modify forms the transfer address is PTRx either way, so the plain and block addresses coincide (start 16). In the 4 pre-modify forms the address is also the plain expression's: PTRx+-4 (long 17 / 15), not the block form's PTRx+-16 (long 20 / 12). The whole PTRx expression evaluates as it would without SETQ; only the long count survives. The first-hand E1 wording in the KB ("PTRx steps by the plain expression's own step") understates this for pre-modify forms.
3. **MAP "AUGS/AUGD between SETQ and the transfer" (L563-L564): BLOCK x1, E1 x2, OTHER x1 -> MIXED.** HA_ABS is BLOCK only because it has no PTRx (BLK = PL = 0; it measures "the count survives AUGS"). HA_AUG and HA_FILL are E1. HA_AUGD is OTHER because of the spill; its pointer and count are E1-like. Three different things are counted under one MIXED; the map is in the case lines.
4. MAP "ALTD between SETQ/SETQ2 and each transfer kind" (L560-L562): E1 x5, uniform. MAP "S-side ALTx with an N field, no SETQ" (L555-L557): SUB-BLOCK x3, uniform.

## 3. RIG FAIL diagnoses

None. 0 RIG FAIL, 0 NO READING, 0 hung runs (the run printed no "STEP HUNG").

Rig observation, not a defect (the OTHER reading is registered), raised because it hides a result: HA_AUGD classifies as OTHER from `tsp <> 0` (source L605-L606) before its step and count are looked at, and the log prints neither which slots are non-SENT nor the LUT regions for this case (`run()` prints cog A/B for KD_RD only, L480-L482). The probe design (source header: three guard longs after the probe-D long catch a surviving SETQ) makes the three guard slots rec[9..11] the natural candidates; spill == 3 is exactly the guard count; but that is inference. The classification gives no printed support.

Unexplained, recorded as such. **HA_AUGD spill = 3 (L509, L512, L515, identical in all three repeats).** No other case in the run had a non-zero spill, including C_PRB_D (a pending AUGD, no SETQ, L59-L61) and all 10 ALTx cases (SETQ + ALTx + RDLONG). What is different in HA_AUGD: SETQ, then AUGD, then a RDLONG that has no #D, then (still with AUGD pending) `wrlong #PROBE_D, c_pdp`. A reading consistent with the numbers: the SETQ's Q was not cleared by the RDLONG when an AUGD was pending, so the probe WRLONG ran as a 4-long block write of the augmented immediate over rec[8..11] (probeD at rec[8], guards rec[9..11]). I cannot confirm it from the log, and I do not know the mechanism, so I do not offer it as a finding. It is an observation for planning to assess.

Minimal change that would settle it (do not apply from here): in `run()` after `prun(c, rp)` (source line 478) add, for HA_AUGD only, the print of the probe record and the LUT regions, e.g.

    if c == HA_AUGD
      parr(string("rec 8..19"), @rec[R_PD])        ' probe D, 3 guards, start of cog A
      parr(string("LUT A"), @rec[R_LA])
      parr(string("LUT B"), @rec[R_LB])

(`parr` prints REGN = 12 longs, so `@rec[R_PD]` prints rec[8..19]; `REC_N` is 62, in range.) A follow-up case that places an independent hub-write probe after the RDLONG while the AUGD is pending, and one with a non-immediate-D probe, would separate "SETQ survives" from "AUGD makes the probe block-write".

Verdicts gated by this: only the HA_AUGD reading. All other cases are independent and stand.

## 4. Draft EF records

Applicability string used by all (the single program): Rev C P2 (silicon as in the campaign; board bare, nothing attached), 200 MHz (`_clkfreq 200_000_000` from the 20 MHz crystal), `pnut-ts` v1.55.10 `-d`, `.bin` 24109 bytes, SHA-256 `6349e1277df5dc3272aa195246d0680dbc4df706164ef75bb45883580d4b8dd0` (sha256sum of `tests/test-evidence-trust-pb-e1-map.bin` as it stands on disk, dated 2026-11-11; the brief states it matches a fresh compile; I did not recompile).
Support (all): single-run (one run on one board; 3 fresh-cog repeats of every case inside the run, identical in every recorded value, which show stability under one condition, not wider coverage).
How proven (all): `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pb-e1-map.spin2`; 60 cases x 3 fresh cogs, no pins; `tests/logs/debug_261112-134346.log`, run 2026-11-12.
Common controls (all passed, L518 "RIG OK"): C_SINGLE, C_BLK, C_ALTD1, C_EF067 (EF-067 reproduced), C_PRB_D, C_PRB_S, and, for S-side cases, C_ALTS1 plus the encoding check (the substitute is the encoded ptrb++, the transfer the encoded ptra++).

### A. ALTx set

### EF-NNN · With `SETQ #3` before any of `ALTR`, `ALTB`, `ALTSN`, `ALTSB`, `ALTSW`, `ALTI`, `ALTS`, `ALTGN`, `ALTGB`, `ALTGW` and a following `RDLONG …,ptra++`, all four longs transfer and the pointer that supplies the address steps by the plain expression's +4, not +16 — `CONFIRMED`
*KB:* `deliverables/ai/P2/architecture/silicon_errata.yaml` (E1); `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/setq.yaml`; `language/pasm2/alts.yaml`, `altr.yaml`, `altb.yaml`, `alti.yaml`, `altsn.yaml`, `altsb.yaml`, `altsw.yaml`, `altgn.yaml`, `altgb.yaml`, `altgw.yaml`; VO-J-075 in `VERIFICATION-OPPORTUNITIES.md`
*Kind:* erratum-reproduction · boundary-map
*Relation to the documents:* agrees. SD:197-200 ("Intervening ALTx/AUGS/AUGD instructions between SETQ/SETQ2 and RDLONG/WRLONG/WMLONG-PTRx instructions will cancel the special-case block-size PTRx deltas. The expected number of longs will transfer, but PTRx will only be modified according to normal PTRx expression behavior"); the SD example names ALTD only (SD:201-210). The served `silicon_errata.yaml:35-36` names "an ALTx, AUGS or AUGD". The ten ALTx are each measured here; ALTD was EF-067 and is reproduced by the control.
*Applicability:* see the common string.
*Coverage:* one ALTx between `setq #3` and `rdlong …, ptra++`, N field 0, one pointer form, 4-long block. D-side (ALTR, ALTB, ALTSN, ALTSB, ALTSW, ALTI) aimed at a cog region apart from the literal D. S-side (ALTS, ALTGN, ALTGB, ALTGW) substituted S = `ptrb++` into a transfer written `ptra++`, PTRA at long 16, PTRB at long 32. **not tested:** non-ALTD ALTx with other pointer forms or transfer kinds; an ALTx with an immediate `#S` under a pending AUGS; two instructions between SETQ and the transfer; an N field other than 0; blocks other than 4 longs; WC/WZ; hub execution; one board.
*Controls:* C_EF067 (setq #3, altd, rdlong ptra++) +4, 4 longs at the ALTD target; C_BLK +16; C_ALTS1 (alts, no SETQ) shows the rig sees an S substitution (data from long 32, PTRB +4, PTRA 0); all read their documented value in all 3 repeats.
*Support:* single-run (3 repeats inside it).
*Verdicts:* execution completed · observation: D-side: 4 longs at the intended region (literal-D region untouched), pointer +4; S-side: 4 longs from long 32, PTRB +4, PTRA +0; spill 0, dmg 0 · conformance: satisfies SD:197-200 for these ten ALTx
*Status:* accepted
*How proven:* see common string.
*Result:* D-side e.g. `H_ALTR … 4 0 1 16 4 0 0` (delta ptrbDelta where start n spill dmg), region A `$A5A0_0010 $A5A0_0011 $A5A0_0012 $A5A0_0013` (L74, L75); H_ALTSN `4 0 1 16 4 0 0` (L101); H_ALTI `4 0 1 16 4 0 0` (L155). S-side `H_ALTS … $0000_5264 $0000_5264 $0000_52A4 $0000_52A8 … 0 4 1 32 4 0 0`, region A `$A5A0_0020..23` (L83, L84); H_ALTGN/GB/GW `0 4 1 32 4 0 0` (L110, L128, L146). The six D-side rows all read `4 0 1 16 4 0 0`; the four S-side rows all read `0 4 1 32 4 0 0`.

### B. The N-field family acts on a RDLONG

### EF-NNN · `ALTSN`/`ALTSB`/`ALTSW` (N = 0) redirect the D of the next `RDLONG`, and `ALTGN`/`ALTGB`/`ALTGW` (N = 0) replace its S, with or without a preceding `SETQ` — `CONFIRMED`
*KB:* `language/pasm2/altsn.yaml`, `altsb.yaml`, `altsw.yaml`, `altgn.yaml`, `altgb.yaml`, `altgw.yaml`; VO-J-075
*Kind:* characterization
*Relation to the documents:* agrees with the served YAML and the PASM2 manual statement "alters the next instruction regardless of its kind" (`altgn.yaml:35`, `altsn.yaml:18`, `altgb.yaml:18`, `altgw.yaml:18`, `altsb.yaml:16`, `altsw.yaml:16`). The instruction table describes them for SETNIB/SETBYTE/SETWORD and GETNIB/ROLNIB/GETBYTE/ROLBYTE/GETWORD/ROLWORD only (CSV:126-137); SD:1101-1102 likewise. Whether the N field reaches a non-nibble/byte/word instruction is not documented. This entry measures N = 0 only.
*Applicability:* see the common string.
*Coverage:* the six instructions followed by `rdlong w_a+2, ptra++`; ALTG* each with and without `setq #3`; ALTS* only with `setq #3`. **not tested:** an N field other than 0 and what it does to a RDLONG (bits 21..19 are the opcode's last bit, C, Z); ALTS* without SETQ; instructions other than RDLONG; WC/WZ on the RDLONG.
*Controls:* C_ALTS1 (ALTS substitutes S, rig sees it); no NOT AS RDLONG outcome occurred.
*Support:* single-run (3 repeats).
*Verdicts:* execution completed · observation: ALTS* landed 4 longs at the aimed region (not the literal D); ALTG* took the data from the `ptrb++` substitute (long 32), PTRB +4, PTRA unchanged; no NOT AS RDLONG · conformance: satisfies "regardless of its kind"
*Status:* accepted
*How proven:* see common string.
*Result:* S_ALTGN1 `0 4 1 32 1 0 0` (L164), S_ALTGB1 (L173), S_ALTGW1 (L182), each `$0000_52A4 -> $0000_52A8` on PTRB, region A slot 2 = `$A5A0_0020`; H_ALTSN `4 0 1 16 4 0 0` (L101), H_ALTSB (L119), H_ALTSW (L137).

### C. Pointer forms

### EF-NNN · With `SETQ #3` then `ALTD` and a block `RDLONG` at `ptra--`, `++ptra`, `--ptra`, `ptrb++`, `ptrb--`, `++ptrb` or `--ptrb`, four longs transfer and the pointer takes the plain step (+-4); post-modify forms read from the pointer, pre-modify forms from the plain pre-modified address, not the block form's — `CONFIRMED`
*KB:* `deliverables/ai/P2/architecture/silicon_errata.yaml` (E1); `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/setq.yaml`; `language/pasm2/altd.yaml`; VO-J-075
*Kind:* erratum-reproduction · boundary-map
*Relation to the documents:* the step agrees with SD:197-200. The block addresses without ALTD are SD:7254-7257 (`++PTRA`: from PTRA+(x+1)*4) and SD:7263-7266 (`--PTRA`: from PTRA-(x+1)*4), mirrored in `setq_block_ops.yaml:134-135`. The documents are silent on the transfer address when an ALTx intervenes (searched SD:197-216, `silicon_errata.yaml`, `setq_block_ops.yaml:138`, `augd.yaml:48-61`): they speak of the step only. This entry measures the address: with ALTD between, the block starts at the plain expression's address.
*Applicability:* see the common string.
*Coverage:* ALTD between `setq #3` and RDLONG for the 7 forms; 4-long block; pointer at long 16 (PTRB the same for the PTRB forms). **not tested:** non-ALTD ALTx or AUGS/AUGD with the pre-modify forms; indexed pre-modify forms (`++ptra[n]`); blocks other than 4; WRLONG/WMLONG with the pre-modify forms.
*Controls:* each form's plain and block controls without ALTD read their documented values (block start 16 / 16 / 20 / 12 for post-increment/decrement, `++`, `--`); C_EF067 for `ptra++`.
*Support:* single-run (3 repeats).
*Verdicts:* execution completed · observation: delta +-4, n 4, intended region, spill 0, dmg 0 in all 7; start 16 (ptra--, ptrb++, ptrb--), 17 (++ptra, ++ptrb), 15 (--ptra, --ptrb) · conformance: satisfies SD:197-200 on the step; address behaviour not documented
*Status:* accepted
*How proven:* see common string.
*Result:* H_AMM `-4 0 1 16 4 0 0` (L209), H_APP `4 0 1 17 4 0 0` with A = `$A5A0_0011..14` (L236, L237), H_AM `-4 0 1 15 4 0 0` with A = `$A5A0_000F..12` (L263, L264), H_BPP `4 0 1 16 4 0 0` (L290), H_BMM `-4 0 1 16 4 0 0` (L317), H_BP `4 0 1 17 4 0 0` (L344), H_BM `-4 0 1 15 4 0 0` (L371). Controls: P_APP_B `16 0 1 20 4 0 0` (L227), P_AM_B `-16 0 1 12 4 0 0` (L254).

### D. Transfer kinds

### EF-NNN · With `SETQ`/`SETQ2 #3` then `ALTD` and a block `WRLONG`, `WMLONG` (cog), `RDLONG` (LUT), `WRLONG` or `WMLONG` (LUT) at `ptra++`, four longs land at the ALTD target and PTRA steps +4, not +16 — `CONFIRMED`
*KB:* `deliverables/ai/P2/architecture/silicon_errata.yaml` (E1); `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/setq.yaml`; `language/pasm2/setq2.yaml`; `language/pasm2/wmlong.yaml`; `language/pasm2/wrlong.yaml`; `language/pasm2/rdlong.yaml`; VO-J-075
*Kind:* erratum-reproduction · boundary-map
*Relation to the documents:* agrees (SD:197-200; CSV:172 WMLONG, CSV:178 RDLONG, CSV:247 WRLONG: "Prior SETQ/SETQ2 invokes cog/LUT block transfer"). EF-067 measured `wrlong` and `setq2 rdlong`; WMLONG and SETQ2 WRLONG/WMLONG are new here.
*Applicability:* see the common string.
*Coverage:* the five kinds with ALTD (to the `wsrc` source register or LUT 32+ source, a trap at `wtrp`/LUT 48+). **not tested:** WMLONG byte masking (every source byte is non-zero, so whole longs are written); other ALTx or AUGS/AUGD with these kinds; blocks other than 4.
*Controls:* CK_WR, CK_WM, CK_Q2RD, CK_Q2WR, CK_Q2WM (no ALTD): +16, 4 longs.
*Support:* single-run (3 repeats).
*Verdicts:* execution completed · observation: delta +4, where 1, n 4, spill 0, dmg 0; the trap sources `$7E7D_7C7x` never reached hub W · conformance: satisfies SD:197-200
*Status:* accepted
*How proven:* see common string.
*Result:* HK_WR `4 0 1 2 4 0 0`, hub W slots 2..5 `$C1C2_C3D2..D5` (L386, L387); HK_WM (L398); HK_Q2RD `4 0 1 16 4 0 0`, LUT A `$A5A0_0010..13` (L413, L414); HK_Q2WR (L428); HK_Q2WM `4 0 1 2 4 0 0` (L440).

### E. AUGS (index and absolute) and the assembler's AUGD (fill) between SETQ and the transfer

### EF-NNN · With `SETQ #3`, an AUGS or an assembler-inserted AUGD between SETQ and the block transfer leaves the four-long count intact: `rdlong …, ptra++[##24]` steps +24 (the plain index) and `wrlong ##FILL_V, ptra++` steps +4, not +16, and `rdlong …, ##H_ABS` transfers four longs — `CONFIRMED`
*KB:* `deliverables/ai/P2/architecture/silicon_errata.yaml` (E1); `language/pasm2/augs.yaml`; `language/pasm2/augd.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; VO-J-075
*Kind:* erratum-reproduction · boundary-map
*Relation to the documents:* agrees with SD:197-200 (the KNOWN BUGS entry names AUGS and AUGD) and with SD:7220-7222 read as the no-AUGS rule ("the index will be overridden with the number of longs": +16 here, not observed with AUGS between; the plain index 24 is used). The index-override half is documented; its cancellation by AUGS was not measured before. `augs.yaml:69` records "AUGS and AUGD not tested".
*Applicability:* see the common string.
*Coverage:* `rdlong w_a+2, ptra++[##24]`, `rdlong w_a+2, ##H_ABS`, `wrlong ##FILL_V, ptra++`, each directly after `setq #3` with the assembler's AUGS/AUGD between; 4-long block. **not tested:** an explicit `AUGS` instruction written by hand; other indices; `ptra++[##n]` at other n; AUGS with WRLONG/WMLONG-PTRx forms; `##` with pre-modify forms; a pending AUGS that survives (the probe read `$55` in every case).
*Controls:* CA_AUGPL (no SETQ, `[##24]`) +24 n1; CA_ABSREG (`setq #3` from a register) 4 longs, pointer untouched; CA_ABS1 (`##H_ABS`, no SETQ) 1 long; CA_FILL9 (`setq #3`, `wrlong #FILL9`) +16 n4; CA_FILL1 `##FILL_V` +4 n1.
*Support:* single-run (3 repeats).
*Verdicts:* execution completed · observation: HA_AUG +24, n 4, start 16; HA_ABS 0, n 4, start 16; HA_FILL +4, n 4 of FILL_V; spill 0, dmg 0, probes clean · conformance: satisfies SD:197-200
*Status:* accepted
*How proven:* see common string.
*Result:* HA_AUG `24 0 1 16 4 0 0` A = `$A5A0_0010..13`, PTRA `$5264 -> $527C` (L455, L456); HA_ABS `0 0 1 16 4 0 0` (L482, L483); HA_FILL `4 0 1 0 4 0 0` hub W `$9A8B_7C6D` x4 at slots 2..5, PTRA `$52EC -> $52F0` (L503, L506).

### F. A lone AUGD (open item attached)

### EF-NNN · With `SETQ #3`, `AUGD #n`, then `RDLONG …, ptra++` (the RDLONG has no #D), the four longs land and PTRA steps +4, not +16, and the AUGD is still pending after the transfer; three further slots outside the landed block were also written (location not printed) — `CONFIRMED`
*KB:* `language/pasm2/augd.yaml` (`silicon_errata.setq_ptrx_block_size_delta_cancelled`, whose `example_note` at line 58 says "no test covers AUGD", and whose source at line 61 says "AUGS and AUGD not tested"); `deliverables/ai/P2/architecture/silicon_errata.yaml` (E1); VO-J-075
*Kind:* erratum-reproduction
*Relation to the documents:* agrees on the step (SD:197-200 names AUGD; `augd.yaml:48-61`). The pending AUGD agrees with CSV:433 ("next #D occurrence") and `augd.yaml:36-37`. The spill is not covered by any document (searched `augd.yaml`, `setq_block_ops.yaml`, `silicon_errata.yaml`, SD:197-216).
*Applicability:* see the common string.
*Coverage:* one case: `setq #3` / `augd #$1357_9A00` / `rdlong w_a+2, ptra++` / `mov c_after, ptra` / `wrlong #$0AA, c_pdp`. **not tested:** AUGD with a transfer that has an immediate #D (covered for the fill in entry E); AUGD with WRLONG/WMLONG-PTRx when not the target; two AUGD in a row; the location and cause of the three extra slots.
*Controls:* C_BLK (+16, 4 longs); C_PRB_D (a pending AUGD with no SETQ augments the next #D to `$1357_9AAA`, spill 0).
*Support:* single-run (3 repeats).
*Verdicts:* execution completed · observation: delta +4, where 1, start 16, n 4; probeD `$1357_9AAA`, probeS `$0000_0055`; spill 3, dmg 0 (the rig prints OTHER because of the spill) · conformance: satisfies SD:197-200 on step and count; spill not covered
*Status:* accepted (step, count and pending AUGD only; the spill is open, see the finding candidates)
*How proven:* see common string.
*Result:* `RUN HA_AUGD rep 0 … $0000_5264 $0000_5268 … 4 0 1 16 4 3 0 … $1357_9AAA $0000_0055` (L509); cog A `$5E5E_5E5E $5E5E_5E5E $A5A0_0010 $A5A0_0011 $A5A0_0012 $A5A0_0013 …` (L510); reps 1 and 2 identical (L512, L515).

## 5. Finding candidates

(a) Served YAML that the results contradict: none contradicted. Served statements that are now incomplete or stale, each a candidate for the batch when the entries are accepted:
1. `deliverables/ai/P2/language/pasm2/augd.yaml:58` `example_note: "Parallax's known-bug entry lists AUGD with ALTx and AUGS as cancelling the delta and shows its example with ALTD; the AUGD sequence above follows that general statement, and no test covers AUGD."` and `augd.yaml:61` (`...; AUGS and AUGD not tested`). Now tested for AUGD (entry F: +4, 4 longs) and for AUGS (entry E).
2. `deliverables/ai/P2/language/pasm2/augs.yaml:69` (`AUGS and AUGD not tested`).
3. `deliverables/ai/P2/language/pasm2/concepts/setq_block_ops.yaml:33` and `:139` (`only ALTD tested as the intervening instruction`); `language/pasm2/setq.yaml:19-20`.
4. `deliverables/ai/P2/architecture/silicon_errata.yaml:36` (E1 `effect`: "PTRx steps by the plain expression's own step ... instead of past the whole block") and `setq_block_ops.yaml:138` say nothing of the transfer address. Entry C shows that for the pre-modify forms the block's address also reverts to the plain expression (long 17 / 15, not 20 / 12). A reader who uses `++ptra`/`--ptra` with an ALTx between would get the wrong source range if the YAML implied only the step changes.
5. The `[##n]` case: `setq_block_ops.yaml:129` states that with SETQ "the PTRx expression's index is overridden by the number of longs". With an AUGS between (which `[##n]` always inserts) that override does not happen (HA_AUG: +24). The document's own list of what cancels the block step (the KNOWN BUGS entry) covers it, but a `[##n]` plus SETQ block is an E1 case, not a documented one.

(b) New observations with no served statement:
6. UNEXPLAINED: HA_AUGD spill 3 (section 3). Record in the corrections register / punch list as unexplained, marked for planning; the fix to see it is in section 3.
7. ALTG* (without SETQ) substitute a RDLONG's S field, and ALTS*/ALTG* act on a RDLONG; the six N-field YAMLs say "regardless of its kind" already (agrees).

## 6. Supersession and agreement notes

- EF-067 (`P2-EMPIRICAL-FINDINGS.md:989-1012`): agreed and reproduced. C_EF067 `+4, n4 from 16` matches the table row 1; `ptrb++` (H_BPP), `wrlong ptra++` (HK_WR) and `setq2 rdlong` (HK_Q2RD) match EF-067 rows 4-6 (+4, whole block at the ALTD destination). EF-067 said (L1008-1009): "Only ALTD was tested as the intervening instruction; AUGS/AUGD and the other ALTx are named by the vendor, not tested here." Entries A-F extend that to ten more ALTx, the assembler's AUGS/AUGD cases and a lone AUGD. **No supersession**: EF-067's text stays true for what it measured. Not re-tested here: `ptra++[3]` +12 and `setq #7` +32 (EF-067 rows 2-3).
- EF-066 (`:970-987`): not contradicted. The pending-AUGD reading (HA_AUGD, C_PRB_D) is consistent with "an ALTx has no immediate-D form, so it cannot consume a pending AUGD" and extends it: a RDLONG with no #D, and a MOV, do not consume it either.
- EF-057 (DEBUG_COGS): honoured (cog 0 only).
- No existing entry (EF-001..EF-123) is contradicted or superseded by this run. EF-123 and EF-110 (VO-J-040/042, related rows of VO-J-075) were not searched for overlap with this program's cases beyond the VO row's reference.
