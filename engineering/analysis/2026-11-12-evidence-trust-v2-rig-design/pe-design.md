# P-E design: OUT as the ADC enable in the DAC smart-pin modes, and a second pin pair

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pe-dac-adc-enable.spin2`
**Build (round 3):** `pnut-ts -d` v1.55.12, exit 0. The `.bin` is 22,238 bytes, sha256
`9e69d041c0e08df9a923752ec140906044b2b787e5ba19d1f3d14ceb1d70575a`. DEBUG data is 8 of 10,746 bytes, in 2 DEBUG
records (`-l` listing, kept outside the repo).

Earlier builds:
- **First build:** 18,650 bytes, sha256 `9a981bce…c0d470`. Review 1 read it.
- **Round 1:** 21,618 bytes, sha256 `4456e5b5…d2404c`. Review 2 read it.
- **Round 2:** 22,238 bytes, sha256 `32dfe634…2d483c`. Review 3 read it.

§10, §11 and §12 list what changed. Where a section disagrees with them, the later round wins.

## 1. Questions

- **VO-J-080** (`…/hardware-verification/VERIFICATION-OPPORTUNITIES.md:125`). It extends VO-J-014, which became EF-071.
  - **E1.** Does `OUT` high enable the ADC in the DAC modes `%00010` and `%00011`, at `TT` = `%00` and `%01`?
  - **E3.** Does the EF-071 result hold on a second pin pair?
- **Screen.** `need-screen.md:21-22` keeps E1 and E3. **E2 (`TT` = `%1x`) is cut** (`need-screen.md:41`), so this rig has no `%1x` condition.
- **What the rig cannot answer.** At `TT` = `%01` it can confirm that `OUT` enables the ADC, but it cannot assert that it does not (§4). The VO's discriminator is stated at `TT` = `%00` only, and there the rig reads both ways.
- **Second observable (arbiter addition, round 1).** Every condition C1..C4 is also read through RQPIN: the accumulation Z of one completed sample period (SD:3927, SD:3944, SD:3961). Z is judged separately, with its own readings and its own control (§10). This is how a user measuring DAC loading reads the ADC.

## 2. Sources

SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; HM = `…/p2-hardware-manual/p2-hardware-manual-text.txt`;
V55 = `…/spin2-v55/spin2-v55-text.txt`; CSV = `…/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv`.

| Fact | Source |
|---|---|
| WRPIN D layout `%AAAA_BBBB_FFF_M13_TT_SSSSS_0` | SD:3731 |
| A selector `x111` = relative −1 pin's read state; FFF `%000` = A, B; "the resultant A will drive the IN signal in non-smart-pin modes" | SD:3743, SD:3758, SD:3767 |
| DAC_MODE when M[12:10] = `%101` | SD:3779 |
| Smart modes: `x0` = output disabled, `x1` = output enabled, regardless of DIR | SD:3795-3797 |
| **Under test:** DAC smart modes, "0x = OUT enables ADC in DAC_MODE" | SD:3799-3800 |
| `%00001` DAC noise; X = 0 means no sample period | SD:3921-3929 (X: SD:3925) |
| `%00010` / `%00011`: X = sample period, Y[15:0] = DAC value, Y captured during reset; "If OUT is high, the ADC will be enabled … measure loading on the DAC pin" | SD:3932-3946, SD:3949-3963 (SD:3944, SD:3961; HM:1086, HM:1096) |
| `%00011` needs X[7:0] = 0 | SD:3953 |
| Configure with DIR low, then raise DIR | SD:3854 |
| Spin2 symbols | V55:1432 P_MINUS1_A, :1456 P_LOGIC_A, :1469 P_ADC_1X, :1476 P_DAC_990R_3V, :1521-1522 P_TT_00/01, :1529 P_NORMAL, :1531-1533 the three DAC modes |
| COGINIT loads `$000..$1F7` | SD:376-377 |
| JMP `#\A`, R = 0 absolute; OUTC; ZEROX | CSV:426 (row 402), CSV:383, CSV:99 |
| Accepted results it rests on | EF-071 (P2-EMPIRICAL-FINDINGS.md:1084-1103), EF-054 (:724-738, an ADC reading an undriven pin returns a non-zero count), EF-024 (:3419, the ADC window is centred near VIO/2) |

## 3. Construction

- **Board and debugger.** Bare P2 Edge at 200 MHz from the 20 MHz crystal, set once. `DEBUG_COGS = %0000_0001`.
- **Runs.** Each run is a fresh worker (`COGINIT COGEXEC_NEW`), stopped by cog 0 after its DONE or after 200 ms (HUNG).
- **Order.** Six runs, controls first:
  1. P4/P5 `%00001`, the EF-071 control
  2. P4/P5 `%00010`
  3. P4/P5 `%00011`
  4. P2/P3 `%00001`, the E3 reading
  5. P2/P3 `%00010`
  6. P2/P3 `%00011`
- **Pins.** The pin under test is P4, or P2 for E3, which puts it in the P0..P3 group rather than P4..P7.
  - The observer is pin + 1. It gets `W_OBS = $7000_0000` (P_MINUS1_A | P_LOGIC_A, smart off) and keeps DIR low for the whole run.
  - The observer's A input, which is its IN and so INA bit (pin + 1), is therefore the read state of the pin under test.
  - Each selector reaches exactly one pin, observer − 1, which is the pin under test.
  - Nothing else is touched. P0, P1, P6 and P7 are never written.
- **Words.** Each is decoded in-run and compared with its symbol composition (control W).
  - DAC words: `$0014_0002/42` (`%00001`), `$0014_0004/44` (`%00010`), `$0014_0006/46` (`%00011`). The low byte is TT `%00`/`%01`.
  - Control U: `W_ADC = $0011_8000` (P_ADC_1X, smart off).
- **X and Y.**
  - `%00001`: X = 0, Y = 0 (SD:3925).
  - `%00010` and `%00011`: X = 256 (X[7:0] = 0, SD:3953) and Y = `$8080`, near mid-scale. The fraction `$80` keeps the dither running.
- **Worker sequence.**
  1. Observer set-up.
  2. K before.
  3. Five rounds of C1, C2, C3, C4, then CU.
  4. K after.
  5. Release both pins, then write DONE.
- **One condition** (`w_cond`): `DIRL`, `WRPIN w`, `WXPIN X`, `WYPIN Y`, `DIRH`, `OUTC level`, `WAITX 10,000`, a sample, then one accumulation (`w_acc`).
  - C1 is TT `%01` with OUT low, C2 TT `%01` OUT high, C3 TT `%00` OUT low, C4 TT `%00` OUT high. This is EF-071's order.
  - CU (`w_u`): `DIRL`, `WRPIN W_ADC`, `OUTL`, with DIR left low; then `WAITX` and a sample. CU has no smart pin and no accumulation.
- **Sample.** 4096 reads of INA in `REP #3` (6 clocks a read), counting the observer's bit.
- **Accumulation** (`w_acc`, round 1).
  1. `w_rise` twice. Each call is `AKPIN`, `WAITX #2` (SD:3847-3851), then polls `TESTP` for IN high, with a timeout of 200,000 clocks.
  2. `RQPIN w_z` (no acknowledge, SD:3721).
  3. Write Z and the timeout flag.

  The first rise ends whichever period was running. The second ends a whole period that began after the first. The sample is taken first, so the read-state record is not changed by the accumulation.
- **Image (lesson 6).** These are the only executable longs in cog RAM at start (round-1 build):
  - `$000`: `JMP` to the code.
  - `$001..$002`: the trap (`WRLONG TRAP_V` to the record, then `JMP #$`).
  - `$003..$05F`: the code. Every path ends in `JMP #$` or the trap.
  - `$060`: the `JMP #\w_trap` template, never reached.
  - `$061..$079`: data and registers.
  - `$07A..$1F7`: fill, 382 longs, all `TRAP_JMP = $FD80_0001`. This includes the unused interrupt vectors and PA/PB (review N2).
- **Image checks.** Cog 0 checks the layout before any run, comparing hub offsets with hub offsets, and reads every fill long. The LUT is never executed and there is no hub execution.
- **Listing check** (`pnut-ts -d -l`, scratch only, round-1 build). The following words were checked by hand against their operand addresses:
  - SETQ #5 + RDLONG h_done ($074), PTRA
  - AND h_pin, #6
  - the guard: CMP h_pin,#2 WZ, then `if_nz` CMP #4 WZ, then `if_nz` JMP back to `$001`
  - MOV / ADD w_pz ($069), PTRA, #140
  - REP D = #3, S = w_reads ($067)
  - MOV w_snap ($072), INA
  - TESTB w_snap, h_obs ($073) WC
  - WRPIN w_cfg ($06F) / w_adcw ($064) / w_obsw ($063)
  - WXPIN h_wx ($078), WYPIN h_wy ($079)
  - OUTC h_pin ($075)
  - CALL w_samp then CALL w_acc, then CALL w_rise twice
  - RQPIN w_z ($06A), h_pin
  - WRLONG w_z / w_tof ($06B) through w_pz
  - AKPIN h_pin (WRPIN-form, D = #1)
  - WAITX #2
  - TESTP h_pin WC, then `if_c` RET
  - CMP w_t, w_tomax ($068) WC, then `if_c` JMP −6 to `.wait`
  - DJNZ w_rnd ($06E) −12 to `.round`
  - DONE (WRLONG w_dn ($062), PTRA) last
  - the trap's WRLONG w_tv ($061), PTRA
  - the template at hub `$270` = `$FD80_0001`
  - w_tomax = `$00030D40`

  Every CON word in the symbol table equals its symbol composition.
- **Run-time guards in the worker.**
  - The pin is ANDed with `%110`. A pin other than P2 or P4 goes to the trap before any pin is touched (review N6). The observer is computed as pin + 1.
  - The DAC words are ANDed with `$001F_FFFE`, which clears AAAA, BBBB and FFF.
  - X and Y are ZEROXed above bit 15.
  - The observer and U words are taken from the image, not from the record.
- **Cog 0.** It runs PINCLEAR on P2..P5 before and after every run and never sets OUT on them.

## 4. Arms, controls, gates

| Arm / control | What it shows | Fails → |
|---|---|---|
| W | the words, pins, X/Y, record and image layout, and the fill | RIG FAIL; nothing runs |
| K (each run, before and after) | the pin under test, made a plain pin, driven high reads 4096 and driven low reads 0. This proves the observer path and the counter | that run is RIG FAIL |
| T | DONE within 200 ms; no TRAP; every count in 0..4096 and every timeout flag 0 or 1 (no sentinel left) | HUNG / RIG FAIL |
| OFF (each run, round 1) | every C1 and C3 sample = 0: the in-run proof that OUT low leaves the ADC off. A running ADC anywhere in its window toggles; EF-071 measured 0 | C1 not 0: TT `%01` reads OTHER (REF) and POS fails. C3 not 0: TT `%00` reads OTHER (REF) |
| POS (each run) | C1 all 0, C2 sep C1 and every C2 in 1..4095: the reading sees an ADC stream in this mode at TT `%01` (the positive) | the TT `%00` reading is NOT SEPARABLE |
| U (each run) | every CU sample in 1..4095 **and** CU sep C3: a running ADC on the undriven pin reads unlike the OUT-low state. This is the in-run proof of the premise that "does not separate" means the ADC is off (lesson 3) | a TT `%00` "does not separate" reads as NOT SEPARABLE |
| CTL (run 1) | EF-071's pattern on P4/P5 `%00001`: run complete, K passed, C1 all 0, C3 all 0, POS, C4 in C3, C4 sep C2 | NO VERDICT for every run and both observables; the raw lines are printed |
| ZCTL (run 1; round 2: the path only) | P4/P5 `%00001`: run complete, K passed, no timeout, Z ≤ `$FFFF`, and ZPOS. ZPOS means Z(C1) is the off reference, Z(C2) sep Z(C1), and Z(C2) in 1..P−1. No Z result at TT `%00` has been measured, so none is a gate. Run 1's Z at TT `%00` is an ordinary reading | NO VERDICT (Z); the read-state verdicts stand |
| C1, C3 | OUT low: the ADC-off read state, measured and now tested by OFF (the negative) | — |

- **Why CU sits after C4.** CU shares C4's floating history: in round 1 the pin floats from the voltage C2's DAC drive left. So CU is what C4 would read if the ADC ran.
- **Gate flags (lesson 4)**, each with both assignments:
  - `ok` in `consts_ok`: TRUE at entry, FALSE on each failed check. It becomes `gConst`, read in `main`.
  - `ok` in `check_word`: TRUE before the comparison, FALSE on a mismatch.
  - `rk[r]` in `judge_k`: FALSE at entry, TRUE when all four K values match.
  - `gCtl` in `report`: FALSE, then TRUE on the EF-071 pattern.
  - `gZc` in `report`: FALSE, then TRUE on the Z pattern.
  - `b` in `uok`, `pos` and `zpos`: FALSE, then TRUE.
  - `b` in `sep`, `inside`, `inner`, `zero`, `zsep`, `zinside`, `zinner` and `zzero`: TRUE, then FALSE on the first sample that breaks the rule.
  - `c` in `zcheck`: RD_NONE, then RD_ZTO or RD_ZBIG.
  - `c` in `zref` (round 2): RD_OREF, RD_NSEP_WRAP or RD_NONE, one per branch.
  - `st` in `run1`: ST_NOCOG, then ST_HUNG once the cog starts, then ST_DONE or ST_TRAP, then ST_INC when the data range check fails.
  - Reading codes are assigned fresh on every path through `nonres`, `cls01` and `cls00`.

## 5. Pre-registered readings and discriminators

*X sep Y* means every X sample lies outside [min Y, max Y]. *X in Y* means every X sample lies inside it. The bounds are inclusive.

- **TT `%01`** (round 1):
  - **OTHER (REF)**: C1 not all 0.
  - **ENABLES**: C2 sep C1 and every C2 in 1..4095.
  - **OTHER**: C2 sep C1 with a C2 sample at 0 or 4096.
  - **NOT SEPARABLE**: otherwise.
- **TT `%00`** (needs POS, else NOT SEPARABLE):
  - **OTHER (REF)**: C3 not all 0.
  - **TABLE HOLDS**: C4 sep C3 and every C4 sample in 1..4095. `OUT` high runs the ADC at TT `%00`, which is the ADC half of SD:3800 only. It does not show that the output is off (review N1).
  - **ERRATUM EXTENDS**: C4 in C3 and U passed. `OUT` high reads as `OUT` low, which is the off value 0, and a running ADC on the undriven pin would not. E6 extends to this mode on this pair.
  - **NOT SEPARABLE**: C4 in C3 and U failed.
  - **OTHER**: C4 sep C3 with a sample at 4096, or C4 neither sep C3 nor in C3 (mixed). The raw values are the finding.
- **Alternatives the readings separate:**
  - (a) the published table: the ADC runs at TT `%00`, and C4 is an ADC stream apart from C3.
  - (b) EF-071 extended: nothing runs, so C4 equals C3.
  - (c) **the ADC runs whatever OUT is** (review B1). C1 or C3 is then a stream, not 0. OFF catches this as OTHER (REF), or POS fails.
  - (d) the ADC runs but reads like the ADC-off state. U excludes this or downgrades the reading to NOT SEPARABLE.
  - (e) `OUT` changes the read state without an ADC stream. A constant C2 or C4 shows as OTHER via the 1..4095 tests (review SF1).
- **Accumulation Z** (as of round 2; the header carries the full table). Full scale is P: 65,536 for `%00001`, 256 otherwise. Any timeout gives NO READING, and any Z > `$FFFF` gives OTHER, for both TT values.
  - **Off reference** (`zref`, round 3). Every Z(Cn) = 0. For `%00001`, Z = 0 where a read-state Cn sample reaches 4096 gives NOT SEPARABLE (WRAP), because a full count could have wrapped to 0. A read state that toggles cannot sum to a full count, so the reference stands, as for P = 256.
  - **TT `%01`** uses Z(C1) only: OTHER (REF) / WRAP / ENABLES / OTHER / NOT SEPARABLE, as the read state does.
  - **TT `%00`** needs ZPOS and uses Z(C3) as its reference: OTHER (REF) / WRAP / TABLE HOLDS. When Z(C4) falls in Z(C3), the same run's read-state reading decides:
    - read state EXTENDS gives EXTENDS;
    - read state HOLDS gives OTHER (DISAGREE);
    - anything else gives NOT SEPARABLE.
  - **Headlines.** Z headlines print only when ZCTL passed. There is no Z E3 line.
- **Headlines, per mode.**
  - **TT `%00`:** each pair's reading, a recognised one (HOLDS / EXTENDS) printed first. Both recognised and equal gives **SAME ON BOTH PAIRS**; both recognised and different gives **PAIR-DEPENDENT**; anything else gives **NOT COMPARED**.
  - **TT `%01`:** each pair's reading.
  - **E3 line:** P2/P3 `%00001` EXTENDS gives **EF-071 HOLDS ON P2/P3**; HOLDS gives **DOES NOT HOLD**; anything else prints that pair's reading and "no E3 reading".
- **Non-results.** RIG FAIL, HUNG, NOT SEPARABLE, NO READING and NO VERDICT are non-results and never count toward a headline. OTHER is a finding, but not a recognised reading.
- **Printed, not judged:** C4 sep C2, C4 in CU, C1 sep C3, and Z(C4) sep Z(C2). All four are in the header and the legend (review SF2).

## 6. Hand-trace of the analysis (§1.5.2 rule 7)

Constructed records, five samples per condition; K = 4096/0/4096/0 unless stated.

- **EF-071 shape** (run 1). C1 0,0,0,0,0 · C2 1958,2017,1990,2093,1963 · C3 0×5 · C4 0×5 · CU 640,655,700,612,690.
  - C2 sep C1: YES. C4 in C3: YES. C4 sep C2: YES. So CTL is REPRODUCED.
  - TT01 is ENABLES.
  - TT00: C4 sep C3 is NO, C4 in C3 is YES, and U is YES (CU in 1..4095, CU sep [0,0]). The reading is ERRATUM EXTENDS.
- **Repeated identical.** C1 0×5 · C2 2048×5 · C3 7×5 · C4 7×5 · CU 650×5.
  - The ranges are points. C4 = 7 lies in [7,7], so C4 in C3. CU = 650 lies outside [7,7], so U passes. The reading is EXTENDS.
- **Varying, holds.** C3 0,1,0,2,0 · C4 640,720,655,690,701.
  - Every C4 sample is outside [0,2] and in 1..4095. The reading is TABLE HOLDS.
- **Boundary.** C3 0..3 and C4 0,1,2,3,3.
  - The bounds are inclusive, so C4 in C3. With U passing, the reading is EXTENDS.
  - With one C4 sample at 4 instead, C4 is neither sep C3 nor in C3. The reading is OTHER.
- **Constant high.** C4 4096×5 with C3 0×5.
  - C4 sep C3, but `inner` fails. The reading is OTHER.
- **Mixed.** C4 0,0,0,0,1200 with C3 0×5.
  - C4 is not sep C3 (0 lies inside) and not in C3 (1200 lies outside). The reading is OTHER.
- **U fails.** C4 0×5 with CU 0×5.
  - C4 in C3, but `inner(CU)` fails. The reading is NOT SEPARABLE (U).
  - The same reading results with CU 0,0,1,0,0 and C3 [0,0], because CU's 0s fall inside C3.
- **Positive fails.** C2 0×5 with C1 0×5.
  - TT01 is NOT SEPARABLE and TT00 is NOT SEPARABLE (POS), whatever C4 shows.
- **K fails.** K before high = 4095.
  - `rk` = FALSE, so the run reads RIG FAIL (path control K). If this is run 1, `nonres(0)` ≠ NONE, so CTL is NOT REPRODUCED and the program prints NO VERDICT.
- **HUNG.** No DONE in 200 ms.
  - The run prints a HUNG line at once, its samples print "none", and its readings are HUNG. In run 1 this gives NO VERDICT.
- **TRAP or INC.**
  - A DONE field of `TRAP_V` gives RIG FAIL (TRAP).
  - DONE with a sentinel left in the data gives RIG FAIL (record incomplete).
- **CTL not reproduced.** Run 1 has C4 = 640..720.
  - C4 in C3 is NO, so CTL is NOT REPRODUCED, the program prints NO VERDICT, and the raw lines stand as the record.
- **Headlines.**
  - A EXTENDS with B EXTENDS gives "P4/P5 ERRATUM EXTENDS; P2/P3 ERRATUM EXTENDS -> SAME ON BOTH PAIRS".
  - A EXTENDS with B HOLDS gives PAIR-DEPENDENT.
  - A HUNG with B HOLDS gives "P2/P3 TABLE HOLDS; P4/P5 HUNG -> NOT COMPARED". The seen effect prints first.
  - E3 with B1 EXTENDS gives "HOLDS"; with B1 NOT SEPARABLE it gives "NOT SEPARABLE (no E3 reading)".

### Round-1 hand-traces (B1, SF1, the accumulation)

For the read state, five samples per condition; K passes. Unstated conditions are as in the EF-071 shape above.

- **C3 non-constant (B1).** C1 0×5 · C2 1958..2093 · C3 600,640,700,655,612 · C4 620,690,650,630,660 · CU 300..350.
  - POS passes: C1 is all 0, and C2 is separate and inner.
  - `zero(C3)` fails, so TT `%00` reads OTHER (REF).
  - Before round 1, this record read EXTENDS: C4 in C3, and CU separate from C3. That is the false reading B1 names.
  - TT `%01` still reads ENABLES.
- **C1 non-constant (B1).** C1 0,0,0,0,2.
  - TT `%01` reads OTHER (REF).
  - POS fails, so TT `%00` reads NOT SEPARABLE (POS).
  - On run 1, CTL is NOT REPRODUCED, so the program prints NO VERDICT for both observables.
- **Constant C2 (SF1).** C1 0×5 and C2 4096×5.
  - C2 sep C1 is YES, but `inner(C2)` is NO, so TT `%01` reads OTHER.
  - POS fails, so TT `%00` reads NOT SEPARABLE (POS).
  - On run 1, CTL is NOT REPRODUCED.
- **EF-071's own record** (C1 = C3 = C4 = 0, C2 1958..2093) still passes CTL and still reads EXTENDS.

For the accumulation Z (round 2 rules), five accumulations per condition C1..C4; K passes; no timeouts unless stated. "RS" is the same run's read-state reading.

- **Agreeing case: Z and RS both off at TT `%00`** (run 1, `%00001`, P = 65,536). Read state is EF-071's record, so RS = EXTENDS. Z(C1) 0×5 · Z(C2) 31,200..33,900 · Z(C3) 0×5 · Z(C4) 0×5.
  - `zref(C1)`: Z(C1) is all 0, P > `$FFFF`, and the read state C1 is all 0, so the reference is confirmed.
  - ZCTL PASSES on the path alone (no timeout, Z ≤ `$FFFF`, ZPOS).
  - Z TT `%01` reads ENABLES.
  - Z TT `%00`: `zref(C3)` is confirmed the same way, and Z(C4) falls in Z(C3). `cls00` = EXTENDS, so Z reads **ERRATUM EXTENDS**.
- **ZB1 record (i): RS TABLE HOLDS, Z(C3) = Z(C4) = 0** (`%00010`, P = 256). Read state: C1 0 · C2 1900..2100 · C3 0 · C4 600..700 · U passes, so RS = HOLDS. Z(C1) 0 · Z(C2) 120..136 · Z(C3) 0 · Z(C4) 0.
  - ZPOS passes. `zref(C3)` = ok (P = 256, so no confirmation is needed). Z(C4) is not sep Z(C3) but is in it.
  - `cls00` = HOLDS, so Z reads **OTHER (DISAGREE)**.
  - Before round 2 this read ERRATUM EXTENDS through `uok` alone.
- **ZB1 record (ii): RS OTHER (REF), meaning C3 is a stream, with Z(C3) = Z(C4) = 0** (`%00010`). Read state: C1 0 · C2 1900..2100 · C3 600..700 · C4 610..690, so RS = OTHER (REF). Z as in (i).
  - Z(C4) is in Z(C3), and `cls00` is OTHER (REF), which is neither EXTENDS nor HOLDS. So Z reads **NOT SEPARABLE** (the read state does not confirm the ADC is off).
  - Before round 2 this read ERRATUM EXTENDS.
- **ZB1 record (ii) on `%00001`** (round 3). The same record with P = 65,536.
  - `zref(C3)`: Z(C3) is all 0, and the read state C3 is a stream with max 700 ≠ 4096. No wrap is possible, so the reference stands.
  - Z(C4) falls in Z(C3), and `cls00` = OTHER (REF), so Z reads **NOT SEPARABLE** (RD_NSEP_X), the same as with P = 256.
  - In round 2 this read NOT SEPARABLE (WRAP), a cause the data excludes (review 3, R3-SF1).
- **WRAP, the case it is for** (round 3, `%00001`). Read state C3 4096×5, an ADC saturated high · Z(C3) 0×5.
  - `zref(C3)`: Z(C3) is all 0, P > `$FFFF`, and `smax` of C3 = 4096, so Z TT `%00` reads **NOT SEPARABLE (WRAP)**. The read state reads OTHER (REF).
  - The same with only one read-state C3 sample at 4096 (for example 4000, 4096, 4050, 4090, 4080) also gives WRAP.
  - The same on C1 gives Z TT `%01` WRAP, and ZPOS fails.
- **ZB2: an RQPIN-only effect on run 1.** Read state: EF-071's record (RS = EXTENDS). Z(C3) 0 · Z(C4) 30,000..34,000.
  - ZCTL tests only the path, so it PASSES.
  - Z TT `%00`: Z(C4) sep Z(C3) and is inner, so Z reads **TABLE HOLDS**. The read state reads EXTENDS on the same run. Both print, and the disagreement is the finding.
  - Before round 2, ZCTL FAILED here and printed NO VERDICT (Z) for every run.
- **ZSF2: Z(C3) not 0 with Z(C1) 0.** Z(C3) 0,4,0,0,0 · Z(C2) separate and inner.
  - Z TT `%01` reads **ENABLES**. Z(C3) has no part in it.
  - Z TT `%00` reads **OTHER (REF)**.
  - Before round 2, both read NOT SEPARABLE (REF).
- **Z(C1) not 0.** Z(C1) 3,0,0,0,0.
  - Z TT `%01` reads OTHER (REF). ZPOS fails, so Z TT `%00` reads NOT SEPARABLE (POS).
  - On run 1, ZCTL FAILS, and the program prints NO VERDICT (Z) while the read-state readings still print.
- **Z holds, independent of the read state** (`%00010`). Z(C2) 120..136 · Z(C3) 0 · Z(C4) 118,140,125,131,122. The result is TABLE HOLDS, whatever RS is.
- **Z full scale.** Z(C4) 256×5 with P = 256: `zinner` fails, so the reading is OTHER.
- **Z mixed.** Z(C4) 0,0,0,0,9 is neither in Z(C3) nor separate from it, so it reads OTHER.
- **Z timeout.** Any flag = 1: both Z readings are NO READING. On run 1, ZCTL FAILS.
- **Z above 16 bits.** Any Z = `$0001_0005`: both Z readings are OTHER. On run 1, ZCTL FAILS.
- **Z headlines.** The per-mode headlines print only when ZCTL passed, tagged `Z`. The Z `%00001` TT `%00` headline compares P4/P5 with P2/P3. There is no Z E3 line.

## 7. Visit-1 lessons applied

1. **Hub phase.** No hub timing is read; every sample is a cog-RAM REP loop on INA, so the lesson has no pair to apply to.
2. **Traced state.** Each condition starts from a smart-pin reset (DIRL) with WRPIN, X, Y and OUT all written explicitly.
   - The OUT left by C2 is overwritten by OUTC two clocks after DIRH in C3 (EF-071's order), 10,000 clocks before the sample.
   - CU starts with DIRL and OUTL.
   - K starts with DIRL and WRPIN #0.
   - The observer is written once per run, by the worker, after cog 0's PINCLEAR.
3. **Premises proven in-run.**
   - The observer path is proven by K.
   - The ADC-off read state is measured (C1, C3).
   - That a running ADC on the undriven pin is distinguishable is proven by U.
   - That the rig sees this mode's ADC at all is proven by POS.
   - That the rig reproduces EF-071 is proven by CTL.
4. **Gate flags.** All are listed in §4.
5. **Like with like.** The layout checks compare hub offsets with hub offsets, and the counts are compared only with counts.
6. **Image.** The fill and the executable map are in §3.
7. **Two-cog arms.** There are none. Cog 0 only polls a hub long.
8. **Review text.** No review text exists yet.

## 8. Hand-over facts for the run sheet

- **Pins.** P2, P3, P4 and P5, with nothing attached to P0–P7.
  - P2 and P4 are driven: by the fast DAC when TT bit 0 is set, and as plain outputs in K.
  - P3 and P5 keep DIR low throughout.
  - P0, P1, P6 and P7 are untouched.
- **Binary.** 22,238 bytes, sha256 `9e69d041…70575a` (round 3). Load to RAM with DEBUG.
- **Run time.**
  - A `%00001` run takes about 14.7 ms. Each of its 20 DAC conditions takes about 131,000 clocks, because it waits for two completions of a 65,536-clock period. The 4 K samples and 5 CU samples take about 34,600 clocks each.
  - Each `%00010` or `%00011` run takes about 5.1 ms.
  - The test takes about 50 ms in all, then prints about 160 DEBUG lines.
- **Hang limit.** 200 ms per run. The worst case with every IN wait timing out is about 45 ms.
- **End marker.** `=== END ===` then `DEBUG_END_SESSION`.

## 9. Open risks for the reviewer

1. **Control U is not in VO-J-080's text.** The VO lists the `%00001` control and the plain-pin path. U is added under lesson 3 because the VO's "does not separate = erratum extends" rests on an unmeasured premise. If U fails, "does not separate" is reported as NOT SEPARABLE rather than EXTENDS.
2. **Two observables now** (round 1). The read state follows the VO-J-014 construction; the RQPIN accumulation Z is the path SD:3944 names. Open points on Z, each measured rather than assumed:
   - Whether IN keeps rising each period while the ADC is off. If it does not, the run reads NO READING after a 200,000-clock wait.
   - Whether Z is 0 with the ADC off. If it is not, the run reads OTHER (REF) at the TT value whose reference it is (round 2).
   - Whether a period's accumulation is complete when IN rises. Z is read within a few clocks of the second rise.
   - **Z for a running ADC on the undriven pin is not measured:** CU has no smart pin. Round 2 closes this gap by the arbiter's ruling. Z's ERRATUM EXTENDS now needs the same run's read state to read EXTENDS. Read-state HOLDS gives OTHER (DISAGREE), and anything else gives NOT SEPARABLE. Z never leans on U alone.
   - **For `%00001` (P = 65,536), Z = 0 cannot tell off from a wrapped full count** (review 2, ZN1).
     - Z = 0 is not taken as the off reference where the read state there reaches 4096 (round 3).
     - A Z(C4) of 0 gives EXTENDS only with the read-state C4 all 0, which a saturated ADC would show as 4096.
     - Residual: the read state and Z sample different windows: 24,576 clocks against the next 65,536-clock period. An ADC saturated through the whole Z period but not at any instant of the read-state sample is not caught. The two windows run under the same, unchanged condition.
   - RDPIN (the acknowledging read) is not used, so whether acknowledging changes Z is not measured.
3. **X = 256 and Y = `$8080` for `%00010`/`%00011` are this rig's choices.** For `%00001`, X = 0 and Y = 0 are written explicitly, where EF-071's rig wrote neither.
   - X = 0 keeps run 1 close to EF-071. The cost is a 65,536-clock accumulation period, so each `%00001` run takes about 15 ms.
   - Y only feeds the TT `%01` positive.
   - If a DAC near mid-scale with the ADC off does not read 0, OFF fails, and the mode reads OTHER (REF) with the raw values.
   - Between the read-state samples the worker now also waits on IN and acknowledges the pin. That changes EF-071's sequence only in the time between conditions.
4. **The floating-pin voltage in CU and C4 depends on history.**
   - At 1x gain the ADC window is wider than 0..3.3 V. This is inferred from EF-024; 1x itself was not measured.
   - A saturated U fails conservatively.
5. **Run 1 gates everything.** If EF-071 does not reproduce on P4/P5, E3 on P2/P3 also gets no verdict.
6. **TT `%01` is one-sided.** Its recognised reading is ENABLES only. The other readings are OTHER or NOT SEPARABLE.
7. **Five samples per condition.** The separation rule uses inclusive bounds over five samples, so one stray sample turns EXTENDS into OTHER, by design. OFF is stricter still: a single count of 1 in any C1 or C3 sample gives OTHER (REF).
8. **Review state.** Review 1 read the first build, review 2 the round-1 build, and review 3 the round-2 build (READY, one SHOULD FIX). The round-3 change in §12 has not been reviewed, and nothing has been run.

## 10. Round-1 changes (review `pe-review-1.md`, and the arbiter's addition)

Each finding was checked against the code before any change.

- **B1 (BLOCKING): accepted.** Verified: `cls00` and `uok` used C3 as the ADC-off reference, and `cls01` used C1 that way, with no test that either one was off. Under "the ADC runs whatever OUT is", a record such as the §6 trace "C3 non-constant" printed ERRATUM EXTENDS.
  - **Change:** `zero(r, c)` requires every sample to be 0, which is EF-071's measured off value.
    - C1 not all 0 gives TT `%01` OTHER (REF), and POS fails.
    - C3 not all 0 gives TT `%00` OTHER (REF).
    - CTL now requires C1 and C3 all 0.
  - The alternative is named as (c) in the header and in §5. The legend carries OFF, and §6 has the hand-traces.
  - **Not adopted:** the review's alternative, "constant at 0 or at 4096". Reason: no source or EF gives 4096 as an ADC-off read state. Accepting 4096 would turn a reading we cannot explain into a reference. It now prints OTHER (REF) with its raw values.
- **SF1: accepted.** Verified: `cls01` and CTL tested only `sep(C2, C1)`.
  - **Change:** `pos()` = C1 all 0, C2 sep C1 and `inner(C2)`. It gates TT `%00`, and CTL uses it.
  - In `cls01`, C2 sep C1 without `inner(C2)` is OTHER.
  - EF-071's C2 (1,958–2,093) passes.
- **SF2: accepted.** Verified: the header listed two of the three INFO values. All three are now in the header and the legend, along with the new Z INFO value.
- **N1: accepted as wording.** The TABLE HOLDS label stays, because it follows the VO's discriminator. The header and §5 now say that it shows the ADC half of SD:3800 only, not that the output is off.
- **N2: accepted.** The fill now runs to `$1F7`, with `$1F0..$1F7` as TRAP_JMP instead of zero, and cog 0 checks every fill long.
- **N3: agreed.** No hub-timed arm. The new hub writes in `w_acc` fall outside the counted window, as the per-sample WRLONG does.
- **N4: agreed.** Risk 3 records it. Run 1 now also differs from EF-071 in the wait-and-acknowledge between conditions.
- **N5: agreed.** ST_INC and TRAP remain guards, not controls. ST_INC now also covers the timeout flags. TRAP now also covers the pin guard.
- **N6: accepted.** The worker now sends any pin other than P2 or P4 to the trap before touching a pin. So the guard and cog 0's PINCLEAR range now agree.
- **N7: agreed.** The VO row should name the refined rule (OFF, POS, U, mixed → OTHER) when the result is written up. The VO file is not edited here.
- **Arbiter addition: built.** In every run, each condition C1..C4 now takes an RQPIN reading of one completed period's accumulation (§3).
  - Z is judged as a separate observable, with its own readings (§5) and its own control ZCTL on run 1. A ZCTL failure withholds only the Z verdicts. The read-state verdicts are unchanged by Z.
  - **Why all six runs, not only `%00010`/`%00011` and the control:** run 4 (P2/P3 `%00001`) must stay the same sequence as run 1, so that E3 compares like with like on the read state. Its Z is judged by the same rules rather than taken unjudged (rule 6).
  - **Can it be read unambiguously?** The construction reads one whole, settled period by RQPIN, within a few clocks of IN's rise (SD:3927, SD:3940, SD:3944, SD:3957). The premises the documents leave open are each turned into a pre-registered non-result rather than forced:
    - IN rising with the ADC off gives NO READING if it does not.
    - Z = 0 with the ADC off gives NOT SEPARABLE (REF) if it is not.
    - A 16-bit Z gives OTHER if it is not.

    The one link not proven in-run is in risk 2.
  - **Cost:** ND grows from 29 to 69 longs; each `%00001` run grows to about 15 ms; the step limit is 200 ms; about 160 output lines.
- **Build.** 21,618 bytes, sha256 `4456e5b50075b07705286d7c7e4862772a7cc223068eaa96a91ed1cea6d2404c`. The repo build and the scratch `-l` build are identical. DEBUG data is 8 bytes. The source is ASCII-only.
  - Two compile errors were fixed on the way: Spin2 rejects `string("")`, so the tag is now a boolean (`ltag`); and the CON `ZMAX` collided with the VAR `zmax` (Spin2 names are case-insensitive), so it is now `Z16_MAX`.

## 11. Round-2 changes (review `pe-review-2.md`, and the arbiter's ruling)

Each finding was checked against the round-1 code before any change. All changes are in cog 0's Z judging, the header and the legend. The worker image is unchanged: the same cog addresses, `w_acc $03E`, `w_rise $047`, and the fill `$07A..$1F7`. Its hub offset moved by 4 because cog 0's code grew.

- **ZB1 (BLOCKING): accepted, and implemented as the arbiter ruled.**
  - **Verified:** `zcls00` reached ERRATUM EXTENDS through `uok(r)` alone. Records (i) and (ii) both printed it, and §6 traces both.
  - **Change:** when Z(C4) falls in Z(C3), `zcls00` calls `cls00(r)` directly, so the result does not depend on print order.
    - read-state EXTENDS gives Z EXTENDS;
    - read-state HOLDS gives OTHER (DISAGREE), the new RD_ZDIS;
    - anything else gives NOT SEPARABLE, the new RD_NSEP_X.
  - Z no longer uses U anywhere. The header and the legend carry the rule.
- **ZB2 (BLOCKING): accepted.**
  - **Verified:** ZCTL required `zinside(0,C4,C3)` and `zsep(0,C4,C2)`, which is an unmeasured TT `%00` outcome used as a gate.
  - **Change:** ZCTL is now the path only: run complete, K, no timeout, Z ≤ `$FFFF`, ZPOS (Z(C1) the off reference, Z(C2) separate and inner).
  - Run 1's Z TT `%00` is an ordinary reading and feeds the Z `%00001` headline.
  - The CONTROL line now reads "CONTROL Z PATH". §6 traces the RQPIN-only effect on run 1 reading TABLE HOLDS where it used to print NO VERDICT (Z).
- **ZSF1: accepted. The Z E3 line is dropped.**
  - **Verified:** `e3_line(TRUE, …)` printed "Z E3 EF-071 … HOLDS" for an observable EF-071 never measured.
  - `e3_line` is read-state only again. The header says Z on P2/P3 is compared with Z on P4/P5, through the Z `%00001` headline, and never with EF-071.
- **ZSF2: accepted.**
  - **Verified:** `zcheck` folded Z(C3) into both TT readings, so a Z(C3) fault suppressed a valid Z TT `%01` ENABLES.
  - **Change:** `zcheck` now keeps only the timeout and > `$FFFF` cases. The new `zref(r, cr)` gives the off reference per condition:
    - Z(C1) feeds TT `%01` and ZPOS;
    - Z(C3) feeds TT `%00` only.
  - A non-zero reference reads OTHER (REF), as the read state does. RD_NSEP_REF is removed.
- **ZN1 (Z = 0 for `%00001`, off or saturated): acted on, beyond what the review asked.**
  - The ruling covers ERRATUM EXTENDS: a Z(C4) of 0 gives EXTENDS only with the read-state C4 all 0, which a saturated ADC would read as 4096.
  - The ruling does not cover two other paths, where Z(C1) = 0 or Z(C3) = 0 is the off reference for ENABLES or HOLDS. A wrapped full count there would let a false reference through.
  - So `zref` accepts Z = 0 as off, when P > `$FFFF`, only where the same condition's read state is also all 0. Otherwise it gives NOT SEPARABLE (WRAP), a non-result.
  - P = 256 modes are unaffected.
  - The header says how both mechanisms keep a wrapped Z from a false reading. Risk 2 records it.
- **ZN2: agreed.** CU's floating history is longer now. The comparison is printed, not judged, and a drifted U fails toward NOT SEPARABLE (risk 4).
- **ZN3: agreed.** One timeout voids both Z readings. This is pre-registered and conservative.
- **ZN4: agreed.** It is unreachable, for the reason the review gives.
- **ZN5: accepted.** The timeout flags now print with a space between them.
- **Build.** 22,238 bytes, sha256 `32dfe634c556026ef8248d4f2bb40cd9312cfd55550f1bf2d16b37f3b52d483c`. The repo build and the scratch `-l` build are identical. DEBUG data is 8 bytes. The source is ASCII-only.

## 12. Round-3 change (review `pe-review-3.md`, READY with one SHOULD FIX)

- **R3-SF1: accepted.**
  - **Verified:** `zref` fired WRAP whenever the read state Cn was not all 0. But a wrapped Z = 0 needs every bit of the 65,536-clock period at 1, which is an ADC saturated high. The read state shows that as 4096. A read state toggling in 1..4095 excludes a wrap. Round 2's §6 trace "record (ii) on `%00001`" was the case: it was withheld under a cause its own data refutes.
  - **Change** (one condition in `zref`): WRAP now needs `smax[r * NC + cr] == NREAD`, meaning a read-state Cn sample at 4096. Otherwise Z = 0 stands as the reference, exactly as for P = 256.
  - **Downstream:** the disagreement is reported by the rules already registered.
    - The read state's own line reads OTHER (REF).
    - At TT `%00`, a Z(C4) inside Z(C3) reads NOT SEPARABLE (RD_NSEP_X, "the read state does not confirm the ADC is off").
    - A Z(C4) apart from Z(C3) is Z's own TABLE HOLDS.
  - I took the reading the review names, not OTHER (DISAGREE). That keeps `%00001` and the P = 256 modes on one rule for the same record. OTHER (DISAGREE) stays reserved for the registered case: read-state HOLDS with Z showing no accumulation.
  - `smax` is valid there, because `zref` is reached only for ST_DONE runs, after `ranges`.
  - The header, the legend and `rlong` (WRAP: "where the read state reaches 4096") are updated. §6 has record (ii) on `%00001` now expecting RD_NSEP_X, plus the new WRAP trace (read-state C3 4096×5, Z(C3) 0 → WRAP). Risk 2 notes the remaining gap: the read-state and Z windows are different spans of time.
- **Worker image: byte-identical to round 2.** `cmp -i 9470:9470 -n 2016` of the round-2 and round-3 `.bin` exits 0. Byte 9,470 holds `08 00 90 FD`, the `$000` JMP. Every byte that differs lies outside the image: cog 0's method table before it, and its bytecode and strings after it.
- **Build.** 22,238 bytes, sha256 `9e69d041c0e08df9a923752ec140906044b2b787e5ba19d1f3d14ceb1d70575a`. The repo build and the scratch `-l` build are identical. DEBUG data is 8 bytes.
