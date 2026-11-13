# P-E rig review 2 (fresh reviewer, round 2)

**Verdict: NOT READY.** Every round-1 finding is fixed. The new accumulation (Z) path has two BLOCKING findings and two SHOULD FIX findings. All four are in cog 0's Z judging code (`zcls00`, `zcheck`, `report`, `e3_line`). The worker, the pins and the image are sound.

- **Rig:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pe-dac-adc-enable.spin2`. `S<n>` means line n of this file, which is now 1,652 lines.
- **Design:** `pe-design.md`, §10.
- **Build check:** `pnut-ts -d -l` v1.55.12, run in `/tmp/claude-1000/pe-review-2/` (scratch). Exit 0. `.bin` is 21,618 bytes, sha256 `4456e5b50075b07705286d7c7e4862772a7cc223068eaa96a91ed1cea6d2404c`, the same as the design note. DEBUG data is 8 bytes.
- **Listing check:** I decoded every worker long from the hub dump (object `$0F0..$8CF` = cog `$000..$1F7`). Details are in item 7.

## Round-1 findings, re-checked against the code

| R1 | Status | Where |
|---|---|---|
| B1: C1 and C3 not tested as the ADC-off state | **Fixed, in a different way** (all samples must be 0; the review's "or 4096" option was not taken). I agree: no source gives 4096 as an off state. | `zero` S762-772; `cls01` S792; `pos` S781; `cls00` S812; CTL S996 |
| SF1: a constant C2 accepted | **Fixed** | `cls01` S795; `pos` S781 (gates `cls00` S810 and CTL S996) |
| SF2: an INFO value missing from the header | **Fixed** | header S202-204; legend S361; code S1135-1141, S1179-1181 |
| N1: the TABLE HOLDS label claims more than measured | **Fixed** (wording) | header S167-170; `rlong` S1291 |
| N2: the fill stops at `$1EF` | **Fixed.** The fill is `$07A..$1F7`, 382 longs of `$FD80_0001`; checked at S441 and S447-452, and in the listing | S1632 |
| N6: the pin guard is wider than PINCLEAR | **Fixed.** `CMP #2 WZ` / `if_nz CMP #4 WZ` / `if_nz JMP` to `$001` comes before any pin instruction (cog `$006..$008`) | S1497-1500 |
| N3, N4, N5, N7 | Acknowledged; the code agrees with each | — |

I hand-traced the round-1 read-state paths again on the design's §6 records. They give the outcomes §6 states.

## New findings (the Z path)

### ZB1 — BLOCKING: Z's ERRATUM EXTENDS may not lean on the read-state U alone

**Where:** `zcls00` S964-968. Header S189-191.

**The ruling asked for:** Z's EXTENDS may lean on U only when the same run's read state also reads ERRATUM EXTENDS. In every other case, Z "does not separate" must be NOT SEPARABLE, or OTHER when the two observables disagree.

**Why.** The EXTENDS text claims two things: "OUT high reads as OUT low" and "a running ADC on the undriven pin would not". For Z, the second half needs this chain:
1. A running ADC on this undriven pin produces a bit stream. U proves this for the read state.
2. The accumulator sums that same stream, so Z would be non-zero.

Link 2 is exactly the premise the arbiter added Z to test: that the read state and the RDPIN/RQPIN path can differ. U cannot carry it. CU has no smart pin, and it reads the read state.

**Two records the code turns into a false Z EXTENDS today**, with U passing in both:
- **(i) Read state TABLE HOLDS, Z(C3) = Z(C4) = 0.** The read state shows an ADC stream in C4. RQPIN returns 0 anyway. Z prints "ERRATUM EXTENDS … a running ADC on the undriven pin would not", while the same run shows the ADC running and Z still reading 0. The real finding is a third one: "the ADC runs, but the accumulator reads 0".
- **(ii) Read state OTHER (REF), meaning C3 is a stream, with Z(C3) = Z(C4) = 0.** The ADC runs with OUT low, yet Z reads 0. So Z = 0 does not mean the ADC is off here.

**Fix.** In `zcls00`, when `zinside(r, C4, C3)` holds:
- `cls00(r) == RD_EXTENDS` → Z ERRATUM EXTENDS. The read state shows no ADC stream in C4, U shows it would, and Z(C2) shows the Z path reports a running ADC. All three agree that the ADC is off.
- `cls00(r) == RD_HOLDS` → OTHER, with a new code such as "OTHER (Z 0 while the read state shows the ADC running)". The raw values are the finding.
- Anything else → NOT SEPARABLE.

Call `cls00(r)` inside `zcls00`, rather than reading `r00[]`, so the result does not depend on the order things are printed. Pre-register this in the header (S189-191) and the legend (S359). Add §6 hand-traces for (i), (ii) and the agreeing case.

**Coupling against a separate Z-only control:** a separate Z control U would need a second smart ADC (`%11000`, as EF-054 used) on the undriven pin. That proves a different accumulator in a different mode, so it is still a cross-mode inference. Coupling Z to the read state is cheaper, and it closes the gap.

### ZB2 — BLOCKING: ZCTL makes run 1's Z TT %00 outcome, which nobody has measured, a control

**Where:** `report` S1008-1011. Header S144-148. Design §4, row ZCTL.

ZCTL requires `zinside(0, C4, C3)` and `zsep(0, C4, C2)`, which assumes Z shows EF-071's pattern on P4/P5 `%00001`.

EF-071 is a read-state result. Nobody has measured Z at TT `%00` in any mode. The case the arbiter added Z to catch is: "RQPIN accumulates at TT `%00` with OUT high, although the read state stays 0". If that happens on run 1:
- Z(C4) separates from Z(C3), so ZCTL **FAILS**.
- The program prints "NO VERDICT (Z)" for all six runs and both TT values.

So the most user-relevant finding becomes a non-result. Under §1.5.3, a withheld verdict cannot be read off the raw lines; the test is fixed and re-run. The result is a lost bench visit.

A control must rest on a known result. For Z, the only known parts are the rig's own path: the effect and its absence.

**Fix.** ZCTL becomes:
- the run completed and K passed,
- no timeout,
- every Z ≤ `$FFFF`,
- Z(C1) all 0 (the absence),
- `zpos(0)`: Z(C2) sep Z(C1) and Z(C2) in 1..P−1 (the effect).

Remove Z(C3) all 0, Z(C4) in Z(C3) and Z(C4) sep Z(C2) from ZCTL. Run 1's Z TT `%00` then becomes a reading like the other five, and it feeds the Z `%00001` headline (P4/P5 against P2/P3). Update the header (S144-148), the CONTROL Z line text (S1016) and the §6 traces.

### ZSF1 — SHOULD FIX: the Z E3 line cites EF-071 for an observable EF-071 never measured

**Where:** `e3_line(TRUE, …)` S1047, S1258-1279.

The Z line prints "HEADLINE Z E3 EF-071 (%00001 TT=%00) on P2/P3: HOLDS …". E3 asks whether EF-071 holds on a second pair, and EF-071 is a read-state result. There is no EF-071 result for Z to hold or fail on P2/P3. A KB writer could cite "EF-071 holds by RDPIN on P2/P3" from this line, which the rig does not support.

The pair comparison for Z is already the Z `%00001` TT `%00` headline (SAME ON BOTH PAIRS / PAIR-DEPENDENT), which ZB2's fix makes reachable.

**Fix:** drop the Z E3 line (S1047). Failing that, relabel it so it names no EF-071 claim, and update the header (S199-201).

### ZSF2 — SHOULD FIX: a non-zero Z(C3) is reported as NOT SEPARABLE (REF), for both TT values

**Where:** `zcheck` S915-917, used by `zcls01` S937 and `zcls00` S955. Header S183-185.

- **It hides a finding.** Z(C3) ≠ 0, with Z(C1) = 0 and `zpos`, means "RQPIN accumulates at TT `%00` with OUT low". That is alternative (c) for Z, and it is a finding. The read state reports the same physical outcome as OTHER (REF), a finding with raw values. Z reports it as NOT SEPARABLE (REF), a non-result. So the two observables label one outcome differently.
- **It reaches the wrong reading.** Through `zcheck`, Z(C3) also turns the **TT `%01`** Z reading into NOT SEPARABLE. For the read state, `cls01` looks only at C1. A Z(C3) fault therefore suppresses a valid Z TT `%01` ENABLES.

**Fix, mirroring the read state:**
- Z(C1) not all 0 → TT `%01` reads OTHER (REF), and `zpos` fails.
- Z(C3) not all 0 → TT `%00` reads OTHER (REF), and TT `%01` is unaffected.
- Keep `zcheck` for the timeout and > `$FFFF` cases only.

Update the header and legend (S183-185, S359), and §6.

### Notes

- **ZN1 — a full-period Z for `%00001` may not fit in 16 bits.** P = 65,536 for `%00001` (X = 0). A whole period of ones is 65,536, which a 16-bit accumulation (SD:3927) cannot hold, and the documents do not say whether it wraps to 0 or saturates. So for `%00001`, Z = 0 cannot tell "off" from "saturated high". `zinner` (S884) already treats Z = 0 as not inner, but a saturated C4 or C3 reading as 0 would look like the off value. After ZB1, a Z EXTENDS needs the read state's C4 = 0, so a saturated C4 (read state 4096) cannot produce one. With ZB1 in place this is not a defect; record it in risk 2.
- **ZN2 — CU's floating history is now longer.** CU now follows two accumulations (C3 and C4): about 330,000 clocks (1.65 ms) of floating in `%00001` runs, and less in the others. Risk 4's argument still holds, because a drifted U fails toward NOT SEPARABLE. "CU is what C4 would read" is now a weaker approximation; it is printed, not judged.
- **ZN3 — one timeout anywhere voids both Z readings.** Any timeout in any condition of a run makes both Z readings NO READING (`zcheck` S906-909). That is conservative and pre-registered. Acceptable.
- **ZN4 — an unwritten Z would print as OTHER, not RIG FAIL.** A Z left at SENT would read OTHER (> `$FFFF`) rather than RIG FAIL (INC). This cannot happen: the worker writes each Z immediately before its flag (cog `$042`, `$044`), and the flags are range-checked (S558-561). Acceptable.
- **ZN5 — the timeout digits print run together.** `lzn` prints the five timeout flags with no separator (S1151-1152), as "00000". That is readable for 0/1, but it reads "nonenone…" for a run that did not finish. Cosmetic.

## Item-by-item, Z path (round-1 items unchanged except where noted)

**1. Reachability.**
- Z ENABLES, OTHER, NOT SEPARABLE (POS), TABLE HOLDS, ERRATUM EXTENDS, NOT SEPARABLE (U), NOT SEPARABLE (REF), NO READING, OTHER (> 16 bits), ZCTL PASS/FAIL, NO VERDICT (Z), and the Z headlines are all reachable.
- `RD_NONE` reaches a printer only through `rshort` on the Z TESTS line, printed as "ok", which the design intends.
- A wrong rig mostly reads as a non-result:
  - RQPIN or AKPIN on a dead path → Z(C2) is not inner → POS (Z) fails;
  - a stuck IN → timeout → NO READING.
- The exceptions are ZB1 (a false Z EXTENDS) and ZB2 (a real finding forced into NO VERDICT).

**2. Gate flags, new or changed** (round-1 flags unchanged):

| Flag | TRUE | FALSE / other |
|---|---|---|
| `gZc` | S1011 | S1008 |
| `b` in `pos` | S782 | S780 |
| `b` in `zpos` | S927 | S925 |
| `b` in `zero` / `zzero` / `zsep` / `zinside` / `zinner` | S769 / S894 / S853 / S867 / S881 | S772 / S897 / S857 / S871 / S885 |
| `c` in `zcheck` | RD_NONE S905 | RD_ZTO S909, RD_ZBIG S914, RD_NSEP_REF S917 |
| worker `w_tof` | 1 at S1585 (cog `$050`) | 0 at S1565 (cog `$03E`) |
| `ok` in `consts_ok` (new period check) | S386 | S422 |

None is one-sided.

**3. Controls, both ways.**
- **Z positive:** Z(C2) sep Z(C1) and inner. **Z negative:** Z(C1) = 0. Both are proper in-run controls.
- **ZCTL** goes further than the controls and tests the answer (ZB2).
- **Z's EXTENDS** rests on U (read state) with no proof of the link to Z (ZB1).
- The **IN-rise premise** (IN rises each period whether or not the ADC is on: SD:3925, SD:3940, SD:3957) is not assumed. A failure is a pre-registered NO READING.

**4. Consumed state, AKPIN and the IN-rise waits.**
- **IN.** IN has stayed high since the period that ended during the sample: it is never acknowledged then, and with X = 256 it rises every 256 clocks. The first AKPIN (cog `$047`) consumes that stale IN. That is intended: without it the first TESTP would return at once on an old event. After the 2-clock wait (`WAITX #2` = 4 clocks, SD:3847-3851), the first rise is the end of the period then running. The second AKPIN comes about 26 clocks after that rise (poll loop ≤ 14 clocks + RET + CALL + AKPIN), well inside P ≥ 256. So the second rise ends one whole period that began at the first, and RQPIN (cog `$041`) reads Z within about 20 clocks, before the next boundary.
- **AKPIN's other effect.** It acknowledges the smart pin. No read-state sample follows it within the same condition. The next condition starts with DIRL and WRPIN. CU starts with DIRL and WRPIN W_ADC.
- **The C flag.** It comes from TESTP and is used by the `if_c RET` on the next instruction. The next TESTB overwrites it.
- **`w_tof`** is cleared once per accumulation, and set by either rise's timeout.
- **`w_pz`** advances by 8 per accumulation. 40 longs from byte 140 end at byte 300 = REC_N × 4 (75 longs). It fits exactly.
- **The read-state sample comes first** in `w_cond` (cog `$03B`, then `$03C`), so Z does not touch it.
- Nothing is consumed before its reader.

**5. Hub phase.** No hub-timed arm. The IN poll and RQPIN run from cog RAM. The Z WRLONGs (cog `$042`, `$044`) fall outside every counted window. Not applicable.

**6. Like with like.**
- Z is compared only with Z, using unsigned comparisons (`+<`, `+>`, S840-885).
- `zinner` uses P for the run's own mode (`zper(r // NMODE)`, S880).
- `zcheck` compares Z with `Z16_MAX`.
- The layout checks still subtract absolute `@` addresses from each other (S435-444), and `long[@w_tomax]` is compared with `ZTO_CLK`.
- The run-time period check (S420) requires ZTO_CLK ≥ 3 P.
- Nothing compares an absolute address with a listing offset.

**7. Image.** Decoded from the listing:
- `$000` jumps to `$003`. `$001..$002` are the trap (WRLONG w_tv `$061`, PTRA; JMP #$).
- `$003..$05F` are the code:
  - every CALL target, the DJNZ (−12 to `.round` `$018`), the `.wait` loop (−6 to `$04A`) and the guard jump (−8 to `$001`) land as the source names;
  - RQPIN is `$FA80D475` (D = w_z `$06A`, S = h_pin `$075`);
  - AKPIN is `$FC080275` (D = #1, S = h_pin);
  - TESTP h_pin WC is `$FD70EA40`;
  - CMP w_t, w_tomax WC is `$F210DA68`.
- `$060` is the template `$FD80_0001`.
- `$061..$079` are data. w_tomax is `$00030D40` (200,000).
- `$07A..$1F7` is the fill, all `$FD80_0001`.
- The deepest call stack is 3 of 8 (main → `w_cond` → `w_acc` → `w_rise`).
- Every path ends in `JMP #$` or the trap. No hub execution. The LUT is never reached.

**8. Pins.**
- The Z path adds only AKPIN, TESTP and RQPIN on `h_pin` (P4 or P2). It writes no DIR or OUT, and routes to no new pin.
- TESTP reads the pin's own IN (smart-pin IN), not the observer.
- P0, P1, P6 and P7 stay untouched. The worker guard now traps any pin other than P2 or P4 (N6).

**9. The builder's risks** (round 2):
1. **U as an addition.** Still acceptable for the read state.
2. **The two observables.** The read-state part is acceptable.
   - IN rising with the ADC off, and Z = 0 with the ADC off, are acceptable: each becomes a pre-registered non-result.
   - Z read within a few clocks of the rise is acceptable (item 4).
   - **Z's EXTENDS leaning on U is not acceptable as built: ZB1.**
   - RDPIN not used is acceptable: RQPIN reads the same Z without acknowledging (SD:3720-3722), and the screen's user reads Z.
3. **X, Y and the changed sequence.** Acceptable. The wait-and-acknowledge between conditions changes the time between conditions, not the conditions themselves. Add ZN1.
4. **Floating history.** Acceptable. See ZN2.
5. **Run 1 gates everything.** Acceptable for the read state. For Z, it is acceptable once ZCTL tests only the path (ZB2).
6. **TT `%01` one-sided.** Acceptable.
7. **One stray sample → OTHER.** Acceptable. The strict OFF test is acceptable.

**10. Scope.**
- The read state answers VO-J-080 (E1, E3) as written and at the scope it claims. E2 is absent.
- Z is an arbiter addition beyond the VO's text, but within the question: SD:3944's own path, the one a user measuring loading reads.
- With ZB1 and ZB2 fixed, Z answers "does OUT high enable the ADC as RQPIN sees it" per mode and pair, without overriding the read state.
- With ZSF1 fixed, Z makes no claim about EF-071, which measured only the read state.
