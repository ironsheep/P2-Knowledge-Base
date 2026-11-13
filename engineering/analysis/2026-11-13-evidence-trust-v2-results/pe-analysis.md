# P-E DAC-mode ADC enable, Visit 2: first-reader analysis (2026-11-13)

First reader. Method (AUTHORITATIVE-SOURCES §1.5.3): gates first; then every cell derived from the raw value rows (K, C1..C4, CU, Z C1..C4 and the timeout flags) with the pre-registered readings of the source header (`S:118-236`) and the design (`pe-design.md` §4-§5, round-3 rules in §11-§12), by a script that parses only the value rows and never the program's `TESTS`, `CONTROL`, `READING` or `HEADLINE` lines; the program's own lines were then compared.

Log (git-ignored; cited `L<n>`): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/logs/debug_261113-102905.log` (182 lines, 2026-11-13 10:29:05-06 local).
Program (cited `S<n>`): `.../campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pe-dac-adc-enable.spin2`, commit `afb8d9a5` (unmodified in the working tree).
Design and reviews: `engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pe-design.md`, `pe-review-1.md` .. `pe-review-3.md` (review 3 includes the round-4 fix check, READY); need screen `need-screen.md` (E1, E3 kept; E2 cut).
Question: VO-J-080 (`VERIFICATION-OPPORTUNITIES.md:125`). Prior ledger entries compared: EF-071 (`P2-EMPIRICAL-FINDINGS.md:1084-1103`), EF-054 (`:724-738`), EF-024 (`:3419`).
Arbiter ruling applied: Z may read ERRATUM EXTENDS only where the same run's read state reads EXTENDS (`S:210-219`, `zcls00` `S:1003-1033`).

## 0. Binary, board and counts

| Item | Value |
|---|---|
| Binary the log downloaded | `test-evidence-trust-pe-dac-adc-enable.bin`, **22,238 bytes**, "Modified: 2026-11-13T06:37:38.829Z" (L14); checksum SUCCESS (L17). The log carries no hash. |
| Container file | `tests/test-evidence-trust-pe-dac-adc-enable.bin`, 22,238 bytes, mtime `2026-11-12 23:37:38.828913973 -0700` (= 06:37:38.829Z, **equal to L14's stamp to the millisecond**), SHA-256 `9e69d041c0e08df9a923752ec140906044b2b787e5ba19d1f3d14ceb1d70575a` |
| Rebuild here | `pnut-ts -d` v1.55.12 on a copy of the source in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pe1/pe.spin2`: 22,238 bytes, SHA-256 `9e69d041...70575a`, **equal to the container file and to the design's expected build** (`pe-design.md:4-5`, §12). |
| Tie of the downloaded image to the hash | by name, size and mtime (L14); the hash itself is not in the log. |
| Board, run | Rev C P2 Edge, bare, nothing attached, no jumpers; 20 MHz crystal, 200 MHz set once (`S:261`); loaded to RAM, load 1 of the five Visit-2 loads; no power-cycle before it (operator; `RUN-SHEET-VISIT-2.md:14`). From the operator and the run sheet, not from the log. |
| End | `PINS: P2..P5 cleared` (L178), `=== END ===` (L179), `<END_SESSION>` (L180). |
| Lines (script `pe1_counts.py`) | 182. LEGEND 13 (L22-34), W 10 (L35-44), RUN 6, K 6, read-state condition lines 30, TESTS 6, INFO 6, Z condition lines 24, Z TESTS 6, Z INFO 6, CONTROL 2 (L136-137), READING 24 (L139-150 read state, L152-163 Z), HEADLINE 13 (L165-177). READING labels: ENABLES 12, ERRATUM EXTENDS 12. |
| Non-result text | **None outside the legend.** `RIG FAIL` does not occur anywhere in the log. `OTHER`, `NOT SEPARABLE`, `NO READING`, `DISAGREE`, `WRAP`, `HUNG`, `TRAP` occur only in the LEGEND lines L26-32 and in the W image line L44 (`TRAP_JMP`, the fill word's name). No `NO VERDICT`, no `NOT REPRODUCED`, no `FAIL`. |
| Rows (script `pe1_derive.py`) | 6 runs, all `status DONE`; 150 read-state samples (6 runs x 5 conditions x 5 rounds); 120 Z values and 120 timeout flags (6 x 4 x 5); 24 K values. Every count in 0..4096, every flag 0: record complete (the `ST_INC` test, `S:591-599`). |

Scripts (mine, scratch dir `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pe1/`, run `python3 -I <script> <log>`): `pe1_derive.py` (parses the value rows only; re-implements `sep`, `inside`, `inner`, `zero`, `pos`, `uok`, `cls01`, `cls00`, `zcheck`, `zref`, `zpos`, `zcls01`, `zcls00`, CTL, ZCTL and the headline rules from `S:702-1033`, `S:1057-1074`, `S:1255-1339`, and prints every TESTS / INFO / Z TESTS cell, every reading and headline, and the C2 duty of both observables); `pe1_counts.py` (line classes, non-result scan, reading labels).

### 0.1 Gates

| Gate | Raw | Result |
|---|---|---|
| W words (`S:417-502`) | 8 words decode to AAAA/BBBB/FFF/M/TT/SSSSS/b0 and equal their symbol compositions (L35-42). Hand check: `$0014_0002` -> M `(w>>8)&$1FFF` = `$1400` = `%1_0100_0000_0000`, M[12:10] `%101`, TT `%00`, SSSSS `%00001`; `$..42` TT `%01`; `$..04`/`$..44` SSSSS `%00010`; `$..06`/`$..46` `%00011`; `$7000_0000` AAAA `%0111`; `$0011_8000` M `$1180`, M[12:10] `%100` | pass |
| W X/Y (L43) | `%00001` X 0 Y 0; `%00010`/`%00011` X 256 (X[7:0] = 0) Y `$8080` | pass |
| W image (L44) | code and data `$000..$079`, fill `$07A..$1F7` = 382 longs (`$1F8 - $7A` = 382) of `TRAP_JMP $FD80_0001`, 0 not as intended | pass |
| T | status DONE in 6 of 6 runs (L46, 61, 76, 91, 106, 121); no TRAP; record complete; timeout flags 0 in 120 of 120 | pass |
| K (each run) | high 4096 / low 0 before and after in 6 of 6 runs (L47, 62, 77, 92, 107, 122) | pass, all runs |
| OFF (each run) | C1 = 0 x 5 and C3 = 0 x 5 in 6 of 6 runs | pass, all runs |
| POS (each run) | C1 all 0; C2 apart from [0,0] and every C2 in 1..4095 (lowest 2,062 L124, highest 2,216 L64) | pass, all runs |
| U (each run) | CU in 1..4095 (2,051 L97 .. 2,219 L97) and apart from C3 [0,0] | pass, all runs |
| CTL (run 1) | C1, C3 all 0; POS; C4 [0,0] in C3 [0,0]; C4 apart from C2 [2,129..2,158] | REPRODUCED (derived = L136) |
| ZCTL (run 1) | no timeout; max Z 33,776 <= `$FFFF`; Z(C1) all 0 and read-state C1 max 0 (not 4096, so no WRAP); Z(C2) 33,618..33,776 apart from [0,0] and in 1..65,535 | PASS (derived = L137) |

---

## 1. Summary

| Question | Cell | Printed | Derived here | Status |
|---|---|---|---|---|
| E1 `%00010` TT `%00` | P4/P5 (L142), P2/P3 (L148) | ERRATUM EXTENDS | ERRATUM EXTENDS | **agree; accepted (proposed)** |
| E1 `%00010` TT `%01` | P4/P5 (L141), P2/P3 (L147) | ENABLES | ENABLES | agree |
| E1 `%00011` TT `%00` | P4/P5 (L144), P2/P3 (L150) | ERRATUM EXTENDS | ERRATUM EXTENDS | **agree; accepted (proposed)** |
| E1 `%00011` TT `%01` | P4/P5 (L143), P2/P3 (L149) | ENABLES | ENABLES | agree |
| E3 / control `%00001` TT `%00` | P4/P5 (L140, the EF-071 control), P2/P3 (L146) | ERRATUM EXTENDS | ERRATUM EXTENDS | agree |
| E3 / control `%00001` TT `%01` | P4/P5 (L139), P2/P3 (L145) | ENABLES | ENABLES | agree |
| E3 line | L171 | HOLDS | HOLDS | **agree** |
| Z, all 12 cells | L152-163 | TT `%01` ENABLES x 6, TT `%00` ERRATUM EXTENDS x 6 | the same; every Z EXTENDS has read-state EXTENDS in the same run (the arbiter's rule) | agree |
| Headlines | L165-170 (read state), L172-177 (Z) | TT `%00` SAME ON BOTH PAIRS x 3 per observable; TT `%01` ENABLES on both pairs | the same | agree |

Every derived cell equals the printed one: per run, 22 test cells (TESTS 9, INFO 3, Z TESTS 9 counting P, Z INFO 1) and 9 printed ranges, x 6 runs; plus 24 readings, 13 headlines and 2 controls. There is no disagreement to explain, and no reading outside the pre-registered set. The record is the design's first pre-registered trace, "EF-071 shape" (`pe-design.md:191-194`), for the read state in all six runs, and the "Agreeing case" (`:247-251`) for Z.

In plain terms: in all three DAC smart-pin modes and on both pairs, raising OUT with TT = `%00` produced nothing on either observable (read state 0 in 30 of 30 samples, RQPIN 0 in 30 of 30 periods), while a running ADC on the same undriven pin read about half scale (CU) and OUT high with TT = `%01` ran the ADC on both observables.

---

## 2. Per-item hand-trace

### 2.1 Raw values (derived by `pe1_derive.py`, checked by eye against L46-135)

| Run | Pair, mode | C1 | C2 | C3 | C4 | CU | Z(C1) | Z(C2) | Z(C3) | Z(C4) | P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 (L46-60) | P4/P5 `%00001` | 0 x5 | 2,129..2,158 | 0 x5 | 0 x5 | 2,141..2,186 | 0 x5 | 33,618..33,776 | 0 x5 | 0 x5 | 65,536 |
| 2 (L61-75) | P4/P5 `%00010` | 0 x5 | 2,104..2,216 | 0 x5 | 0 x5 | 2,112..2,158 | 0 x5 | 131..133 | 0 x5 | 0 x5 | 256 |
| 3 (L76-90) | P4/P5 `%00011` | 0 x5 | 2,117..2,178 | 0 x5 | 0 x5 | 2,143..2,195 | 0 x5 | 131..133 | 0 x5 | 0 x5 | 256 |
| 4 (L91-105) | P2/P3 `%00001` | 0 x5 | 2,091..2,113 | 0 x5 | 0 x5 | 2,051..2,219 | 0 x5 | 33,048..33,177 | 0 x5 | 0 x5 | 65,536 |
| 5 (L106-120) | P2/P3 `%00010` | 0 x5 | 2,070..2,205 | 0 x5 | 0 x5 | 2,083..2,197 | 0 x5 | 129..131 | 0 x5 | 0 x5 | 256 |
| 6 (L121-135) | P2/P3 `%00011` | 0 x5 | 2,062..2,115 | 0 x5 | 0 x5 | 2,054..2,150 | 0 x5 | 129..131 | 0 x5 | 0 x5 | 256 |

Timeout flags: 0 in all 120 accumulations. K: 4096 / 0 / 4096 / 0 in all six runs.

### 2.2 Read state, rule by rule (the same in every run)

Rules: `S:159-178`, `cls01` `S:822-838`, `cls00` `S:840-863`, `uok` `S:769-777`.

- **TT `%01`.** `zero(C1)` YES (0 x 5), so it is not OTHER (REF). C2 sep C1: every C2 (>= 2,062) lies outside [0,0], so YES. `inner(C2)`: every C2 lies in 1..4095 (max 2,216), so YES. The reading is **ENABLES**.
- **TT `%00`.**
  - `pos` YES (above).
  - `zero(C3)` YES, so it is not OTHER (REF).
  - C4 sep C3: C4 = 0 lies in [0,0], so NO.
  - C4 in C3: every C4 = 0 lies in [0,0], so YES.
  - `uok`: `inner(CU)` YES (2,051..2,219), and CU sep C3 YES (no CU in [0,0]).
  - The reading is **ERRATUM EXTENDS**.
- **INFO, printed and not judged.**
  - C4 sep C2 YES (0 against >= 2,062).
  - C4 in CU NO (0 < 2,051).
  - C1 sep C3 NO (both [0,0]).

  All six INFO lines (L54 .. L129) equal these.

**Why the EXTENDS reading is strong here, and not only label-correct.** CU follows C4 in each round (`S:1591`, design §4 "Why CU sits after C4"), with only `DIRL`, `WRPIN W_ADC` and `OUTL` between them. In CU the ADC runs on the same, now undriven, pin from C4's floating history, and it reads 2,051..2,219, well inside the ADC window. So in C4 the pin sat where a running ADC toggles about half the time. C4 read exactly 0 in 30 of 30 samples. The margin is the whole scale: 0 against more than 2,000. Alternative (d), the ADC running but reading like the off state, is excluded by U. Alternative (c), the ADC running whatever OUT is, is excluded by OFF.

### 2.3 Accumulation Z, rule by rule

Rules: `S:179-224`; `zcheck` `S:937-952`, `zref` `S:954-971`, `zpos` `S:973-981`, `zcls01` `S:983-1001`, `zcls00` `S:1003-1033`.

- **`zcheck`.** No timeout flag is 1, and the largest Z is 33,776 <= `$FFFF`, so the result is ok.
- **`zref(C1)`, `zref(C3)`.** Z all 0.
  - For `%00001` (P = 65,536 > `$FFFF`), the WRAP test needs a read-state Cn sample at 4096. The read-state C1 and C3 maximum is 0, so `zref` returns ok: the off reference stands.
  - For P = 256, Z = 0 is unambiguous.
- **`zpos` and Z TT `%01`.**
  - Z(C2) lies outside [0,0] and inside 1..P-1: 33,048..33,776 against 65,535, and 129..133 against 255.
  - So ZPOS holds, and Z TT `%01` reads **ENABLES**.
- **Z TT `%00`.**
  - Z(C4) sep Z(C3) is NO; Z(C4) in Z(C3) is YES.
  - `cls00` for the same run is ERRATUM EXTENDS (2.2), so Z reads **ERRATUM EXTENDS**.
  - The disagreement branches, OTHER (DISAGREE) and NOT SEPARABLE (X), are not reached.
- **Z INFO.** Z(C4) sep Z(C2) is YES in all six runs (L60 .. L135).
- **Cross-check of the period (not a pre-registered test).**
  - For `%00001` with X = 0, Z(C2) reaches 33,776. That needs at least 33,776 clocks of accumulation, so the period is not 256. Z(C2)/65,536 = 0.504..0.515, against the read-state C2 duty 0.511..0.527.
  - For X = 256, Z(C2)/256 = 0.504..0.520, against 0.503..0.541.
  - The two observables agree on a running ADC near half scale. This is consistent with P = 65,536 for X = 0 (SD:3925) and P = 256 for X = 256 (SD:3936, SD:3953).

### 2.4 Controls and headlines

- **CTL** (`S:1057-1060`): every term holds on run 1, so it reads REPRODUCED (L136).
- **ZCTL** (`S:1071-1074`): PASS (L137).
- **Headlines** (`S:1255-1319`).
  - Both pairs give ERRATUM EXTENDS for each mode, and both are recognised and equal, so each reads SAME ON BOTH PAIRS (L165, 167, 169, 172, 174, 176).
  - TT `%01` is ENABLES on both pairs (L166, 168, 170, 173, 175, 177).
- **E3** (`S:1321-1339`): `r00[3]` is EXTENDS, so the line reads HOLDS (L171).

---

## 3. Non-result diagnoses

**None.** No cell of this log is RIG FAIL, HUNG, NO READING, NO VERDICT, NOT SEPARABLE, OTHER, OTHER (REF), OTHER (DISAGREE) or MIXED.

- The only occurrences of these words are the legend lines L26-32. These print unconditionally (`S:385-399`).
- The `TRAP_JMP` in L44 is the fill word's name.
- There is no `RIG FAIL` text at all. The dispatch asked me to check any RIG FAIL text: none exists.

Observations outside the pre-registered set. These are recorded, not chased, and none is a non-result or touches a reading:

1. **The read-state duty is slightly above Z's duty in all six runs.** The mean C2 read-state fraction minus the mean Z(C2)/P is +0.0087, +0.0127, +0.0064, +0.0072, +0.0103 and +0.0028 for runs 1-6 (`pe1_derive.py`, "C2 duty"). The two observables sample different stretches of time: the read state comes first, after a 10,000-clock settle, then two IN rises follow (`S:1615-1648`). The sign is the same in 6 of 6 runs. **Unexplained.** Five samples per condition do not separate it from window-to-window variation, and no reading depends on it.
2. **This run's P4/P5 `%00001` C2 sits about 100 counts above EF-071's.** It reads 2,129..2,158 here, against EF-071's 1,963..2,093 and 1,958..2,017 (`P2-EMPIRICAL-FINDINGS.md:1093-1095`).
   - The construction differs in X and Y. They are written here (0, 0) but were never written in EF-071. Y is unused in `%00001` (SD:3921-3929).
   - The sequence also differs: here each condition waits on two IN rises and an AKPIN (design risk 3).
   - It is a different day and a different binary.
   - POS only needs 1..4095, so this is not a gate and not a disagreement with EF-071's claim. **Unexplained.**
3. **The host timestamps cannot time the runs.** L44 (06.384) to L45 (06.421) is 37 ms, against the design's estimate of about 50 ms (`pe-design.md:313-315`).
   - The banner block L20-L44 took 46 ms of host time for about 3.6 kB, which needs about 18 ms at 2 Mbaud. So host receive times bunch, and the 37 ms gap is not a measure of run time.
   - The Z values carry the timing evidence instead: Z(C2) up to 33,776 shows that the `%00001` period exceeds 256 clocks (2.3).

---

## 4. Draft EF records

The placeholders are EF-NNN(a) .. (c). The next free id is EF-219 (ledger header, `P2-EMPIRICAL-FINDINGS.md:21`); it is not allocated here.

**Common applicability:**
- Rev C P2, one board, bare P2 Edge, nothing attached, no jumpers, 200 MHz (20 MHz crystal).
- DAC words with `P_DAC_990R_3V` (M = `%1_0100_0000_0000`); control U `P_ADC_1X`. VIO of P0..P7 is what the Edge board supplies; it was not measured.
- `pnut-ts` v1.55.12 `-d`. The `.bin` is 22,238 bytes, SHA-256 `9e69d041c0e08df9a923752ec140906044b2b787e5ba19d1f3d14ceb1d70575a`, built from commit `afb8d9a5`. The log carries the size and mtime only; the hash is the container file's, equal to a fresh rebuild.
- Loaded to RAM as load 1 of 5 in Visit 2, with no power-cycle before it (operator; run sheet step 2).
- Log `debug_261113-102905`, 2026-11-13 10:29.
- Pins P2..P5 only: P4 and P2 under test, P5 and P3 the observers (`P_MINUS1_A | P_LOGIC_A`, DIR low).

**Common support:** single-run (one load), 5 rounds per condition. Re-derived by a second reader: **pending** (this is the first reader; the first-reader derivation agrees with the program in every cell). Repeated identical runs would add no coverage (§1.5.5).

### EF-NNN(a) · In the DAC smart-pin modes `%00010` (pseudo-random dither) and `%00011` (PWM dither), raising `OUT` with `TT` = `%00` starts no ADC: the pin's read state stays 0 and `RQPIN` returns 0 for every completed sample period, exactly as with `OUT` low; with `TT` = `%01` raising `OUT` runs the ADC on both observables; the same on P4 and on P2 — `CONFIRMED` (contradicts the published `%TT` table and the mode texts)
*KB:* `architecture/silicon_errata.yaml` (E6, lines 103-116); `architecture/smart_pins.yaml` (lines 26, 377, 413-416); `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml` (lines 45-47, 58, 101, 175, 185); `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml` (lines 48-50, 61, 109, 200); `language/spin2/methods/wrpin.yaml` (lines 61-66, 146-151)
*Kind:* erratum-reproduction (E6 extended from `%00001` to `%00010` and `%00011`) · conformance
*Relation to the documents:* contradicts, at `TT` = `%00`:
- `silicon-doc-text.txt:3799-3800`: "for DAC smart pin modes (%SSSSS = %00001..%00011): 0x = OUT enables ADC in DAC_MODE". `TT` = `%00` is a `0x` form.
- `silicon-doc-text.txt:3944`, `:3961` and `p2-hardware-manual-text.txt:1086`, `:1096`: "If OUT is high, the ADC will be enabled and RDPIN/RQPIN can be used to retrieve the 16-bit ADC accumulation from the last sample period".

It agrees at `TT` = `%01`. The documents also conflict with each other: `p2-hardware-manual-text.txt:904-906` gives the same row as "0x | OUT enables DAC in DAC_MODE" (DAC, not ADC). This run reads the ADC only and does not settle the DAC half. Search record: VO-J-080 (`VERIFICATION-OPPORTUNITIES.md:125`).
*Applicability:* common, above; X = 256 (P = 256 clocks), Y = `$8080`.
*Coverage:*
- Per run, for 5 rounds, each condition is set from reset: `DIRL`, `WRPIN`, `WXPIN`, `WYPIN`, `DIRH`, `OUTC`. The conditions are C1 TT `%01` OUT low, C2 TT `%01` OUT high, C3 TT `%00` OUT low, C4 TT `%00` OUT high, then CU (plain ADC 1x, DIR low).
- Read state: 4,096 `INA` reads (6 clocks each) after a 10,000-clock settle.
- Z: `RQPIN` after the second IN rise, with each rise following an `AKPIN` (`S:1627-1648`). Z is one whole period after the sample.
- Modes `%00010` and `%00011` on P4 (P4..P7 group) and on P2 (P0..P3 group): 4 runs, 20 samples and 20 Z values per condition.

**not tested:**
- `TT` = `%1x` (OTHER as the enable; cut by the need screen, E2).
- Other DAC drive settings (the served examples use `P_DAC_124R_3V`; 600R and 75R were not tested); other X, Y; Y near the rails.
- `OUT` set before or together with `DIR` (the served Spin2 example uses `PINWRITE`, which raises both; the rig raises `OUT` two clocks after `DIRH`).
- Whether the DAC drives the pin at `TT` = `%01`. With Y at mid-scale, a driven pin and the floating pin both read about half scale (C2 2,062..2,216 against CU 2,051..2,219), so drive is not separable here; EF-071's "the fast DAC drives the pin" rests on the table and EF-054, not on this run.
- Whether the output is off at `TT` = `%00` (design N1); HM's "OUT enables DAC".
- `RDPIN` (the acknowledging read).
- A load on the pin (the documented purpose).
- Odd-numbered DAC pins; pins outside P2..P5; other boards and clocks.

*Controls:*
- W: 8 of 8 words decode and equal their symbols (L35-42); 382 of 382 fill longs as intended (L44).
- K: 4,096 / 0 before and after in each run (L62, 77, 107, 122).
- OFF: C1 and C3 are 0 x 5 in each run, the negative.
- POS: C2 is apart from C1 and inside 1..4095 in each run, the positive.
- U: CU is in 1..4095 (2,054..2,197) and apart from C3 in each run, so a running ADC on the undriven pin, from C4's history, reads about half scale.
- ZPOS: Z(C2) 129..133 is apart from Z(C1) = 0.
- On run 1, the EF-071 control and the Z-path control both passed (L136-137).
- No timeout in 80 of 80 accumulations of these four runs.

*Support:* common, above.
*Verdicts:* execution completed · observation ERRATUM EXTENDS at `TT` = `%00` on the read state and on Z, and ENABLES at `TT` = `%01` on both, in 4 of 4 runs (2 modes x 2 pairs) · conformance violates SD:3800, SD:3944, SD:3961, HM:1086 and HM:1096 at `TT` = `%00`; satisfies the `0x` row at `TT` = `%01`
*Status:* accepted (proposed)
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pe-dac-adc-enable.spin2`; log `debug_261113-102905`, L61-90, L106-135 (raw), L141-144, L147-150 (read state), L154-157, L160-163 (Z), L167-170, L174-177 (headlines).
*Result:* `READING P4/P5 %00010 TT=%00: ERRATUM EXTENDS (OUT high reads as OUT low, the off value; a running ADC on the undriven pin would not)` (and `%00011`, and P2/P3 both modes); `READING P4/P5 %00010 Z TT=%00: ERRATUM EXTENDS ...`; `HEADLINE %00010 TT=%00: P4/P5 ERRATUM EXTENDS; P2/P3 ERRATUM EXTENDS -> SAME ON BOTH PAIRS`; raw run 2 (L63-73): C1 `0 0 0 0 0`, C2 `2174 2216 2104 2153 2173`, C3 `0 0 0 0 0`, C4 `0 0 0 0 0`, CU `2141 2153 2158 2112 2144`, Z C2 `133 132 132 132 131`, Z C4 `0 0 0 0 0`.

### EF-NNN(b) · EF-071 holds on a second pin pair: in DAC-noise mode `%00001`, on P2 (observer P3, the P0..P3 group) as on P4 (observer P5), raising `OUT` with `TT` = `%00` reads exactly as `OUT` low (0 in every sample; `RQPIN` 0 over every 65,536-clock period), and with `TT` = `%01` `OUT` runs the ADC on both observables — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml` (E6, lines 104-106); `architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml` (lines 34, 150); `architecture/smart_pins.yaml` (lines 377, 415)
*Kind:* erratum-reproduction (E6 on a second pin pair and a second four-pin group; EF-071 reproduced on P4/P5 by a different binary and construction)
*Relation to the documents:*
- Contradicts `silicon-doc-text.txt:3799-3800` at `TT` = `%00`, as EF-071 records.
- `silicon-doc-text.txt:3927` ("RDPIN/RQPIN can be used to retrieve the 16-bit ADC accumulation from the last sample period") names no enable condition for `%00001`. The `%TT` table supplies `OUT` as the enable.

*Applicability:* common, above; X = 0 (P = 65,536 clocks, SD:3925), Y = 0. EF-071 wrote neither X nor Y.
*Coverage:*
- Runs 1 (P4/P5, the control) and 4 (P2/P3), with the same construction as (a): 10 samples and 10 Z values per condition.
- Z = 0 cannot be a wrapped full count at P = 65,536, because the same conditions' read state never reached 4,096 (maximum 0 in C1, C3 and C4). The residual window gap is stated in `pe-design.md:330` and ruled acceptable in review 3 (round 4).

**not tested:** `TT` = `%1x`; four-pin groups other than P0..P3 and P4..P7; odd DAC pins; other drive settings; whether the DAC drives at `TT` = `%01` (as in (a)); `RDPIN`; a load on the pin; other boards.
*Controls:* as (a), runs 1 and 4. CTL REPRODUCED (L136): C1 and C3 all 0, C2 apart and inside 1..4095, C4 in C3, C4 apart from C2. ZCTL PASS (L137). U: CU 2,141..2,186 (run 1) and 2,051..2,219 (run 4).
*Support:* common, above. EF-071's two runs (2026-09-25) and this run agree; this run used a different binary and construction.
*Verdicts:* execution completed · observation ERRATUM EXTENDS (read state and Z) at `TT` = `%00` and ENABLES at `TT` = `%01` on both pairs; E3 HOLDS · conformance violates SD:3800 at `TT` = `%00`
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-102905`, L46-60, L91-105 (raw), L136-137 (controls), L139-140, L145-146, L152-153, L158-159 (readings), L165-166, L171-173 (headlines).
*Result:* `HEADLINE E3 EF-071 (%00001 TT=%00) on P2/P3: HOLDS (OUT high reads as OUT low; a running ADC on the undriven pin would not)`; `HEADLINE %00001 TT=%00: P4/P5 ERRATUM EXTENDS; P2/P3 ERRATUM EXTENDS -> SAME ON BOTH PAIRS`; `HEADLINE Z %00001 TT=%00: ... -> SAME ON BOTH PAIRS`; raw run 4 (L93-103): C2 `2113 2091 2100 2091 2094`, C4 `0 0 0 0 0`, CU `2219 2102 2150 2150 2051`, Z C2 `33048 33177 33084 33077 33073`, Z C4 `0 0 0 0 0`.

### EF-NNN(c) · In the DAC smart-pin modes `%00001`, `%00010` and `%00011`, while the ADC is not running (`OUT` low at `TT` = `%00` or `%01`, or `OUT` high at `TT` = `%00`), the sample period still completes and raises IN, and `RQPIN` returns 0 for the completed period; with the ADC running at mid-scale it returns about half the period (129..133 of 256; 33,048..33,776 of 65,536) — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml` (E6 `effect`, line 106); `language/spin2/methods/wrpin.yaml` (line 149); `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml` (`z_register`, `in_flag`, lines 44-52); `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml` (lines 47-55)
*Kind:* characterization
*Relation to the documents:*
- IN: agrees with `silicon-doc-text.txt:3925`, `:3940`, `:3957` (IN is raised at each period completion, with no `OUT` condition).
- `RQPIN` with the ADC not running: silent. SD:3927, :3944 and :3961 describe the accumulation only with the ADC enabled. Searched: the same VO-J-080 search terms; no source states the value.

This is what a program reading `RDPIN` under E6 sees: a clean 0 each period, and no hang on IN.
*Applicability:* common, above; X = 0 (`%00001`) and 256 (`%00010`, `%00011`).
*Coverage:*
- The ADC-off conditions C1, C3 and C4: 90 accumulations (3 conditions x 5 rounds x 6 runs). Each is two `AKPIN` + IN waits (timeout 200,000 clocks) and then `RQPIN` (`S:1627-1648`).
- Both IN rises arrived within the wait in 90 of 90, and Z = 0 in 90 of 90.
- The ADC-on condition C2: 30 of 30 Z in 1..P-1.

**not tested:**
- `RDPIN` (whether acknowledging changes the value); IN timing within the period (only arrival within 200,000 clocks is tested).
- Whether Z is complete at the IN rise (Z is read a few clocks after it; the duty agrees with the read state to within 1.3 %, which does not resolve a one-clock difference at P = 256).
- Accumulations above half scale. The 16-bit width at P = 65,536 is not exercised (largest Z 33,776).
- `TT` = `%1x`; other X and Y; other drive settings.

*Controls:* K, OFF, POS and U in each run; ZCTL PASS (L137); read state 0 in each ADC-off condition (no wrap possible at P = 65,536); W and T gates.
*Support:* common, above.
*Verdicts:* execution completed · observation IN completes in 90 of 90 ADC-off accumulations with Z = 0 in 90 of 90; ADC-on Z/P 0.504..0.520 · conformance satisfies SD:3925, :3940, :3957 (IN); the Z = 0 value is undocumented
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-102905`, the `Z C1` .. `Z C4` lines of each run (L55-58, 70-73, 85-88, 100-103, 115-118, 130-133).
*Result:* `Z C1 TT=%01 OUT low : 0 0 0 0 0  timeouts 0 0 0 0 0  range 0..0` (all 18 `Z C1` / `Z C3` / `Z C4` rows of the six runs read `0 0 0 0 0` with timeouts `0 0 0 0 0`); `Z C2 TT=%01 OUT high: 33618 33775 33660 33776 33727  timeouts 0 0 0 0 0` (L56); `Z C2 ... 131 133 132 132 133` (L86).

*Merge option for the arbiter:* (c) can fold into (a) and (b) as their Z coverage. I drafted it separately because the E6 `effect` text a user reads (`silicon_errata.yaml:106`) describes only the read state. What an `RDPIN` user sees is a different, code-relevant fact.

No EF is drafted for the INFO comparisons (printed, not judged) or for the two unexplained observations in section 3.

---

## 5. Finding candidates against served YAML (candidates only)

1. **`deliverables/ai/P2/architecture/silicon_errata.yaml:104-106, :115-116`.**
   - Served text:
     - title "In the DAC-Noise Smart-Pin Mode, OUT Needs TT Bit 0 to Run the ADC";
     - affects "... The other DAC smart-pin modes (%00010 and %00011) were not tested: Parallax's documents give them the same OUT-enables-ADC rule, and whether they behave as %00001 does is not documented.";
     - effect "Raising OUT does not start the ADC; the pin reads exactly as with OUT low.";
     - source "... the published rule the bench contradicts for %00001".
   - Candidate:
     - E6 now measured in all three DAC smart modes and on two pin pairs (EF-NNN(a), (b));
     - the effect can add that `RDPIN`/`RQPIN` returns 0 each period while IN still rises (EF-NNN(c));
     - the title string is mirrored at `deliverables/ai/P2/architecture/smart_pins.yaml:26`.
   - **E6's scope widening is an erratum matter (§1.6) and E6 is on the errata publication path.** The classification and the wording are Stephen's call, not a mechanical edit.
2. **`deliverables/ai/P2/language/spin2/methods/wrpin.yaml:148`.**
   - Served text: "condition: A pin in a DAC smart-pin mode (%SSSSS = %00001 to %00011) configured with TT = %00 ...". Also `:61-66` "smart pin ON, DAC modes (%00001..%00011) ... ON SILICON, OUT runs the ADC only while TT bit 0 is set (TT = %00: OUT high runs nothing)". Source `:151` "EF-071".
   - Before this run, these lines claimed three modes on a one-mode measurement, and `silicon_errata.yaml:105` said the opposite (not tested). That is an internal inconsistency in the served tree.
   - Candidate: the claim is now supported for `%00001..%00011` at `TT` `%00`/`%01` (cite EF-NNN(a), (b)), and the two files should be made to agree.
3. **`deliverables/ai/P2/architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml:47` and `:185`, and `smart-pin-00011-dac-16bit-pwm-dither.yaml:50` and `:200`.**
   - Served text: "Not documented: the behavior of this mode with TT = %00." and "the other DAC smart pin modes are not documented".
   - Candidate: measured (EF-NNN(a)).
   - Also in the same files, unconditional statements that lead an agent to write a `TT` = `%00` load-measurement set-up that reads 0:
     - 00010 `:45` "ADC accumulation (if OUT=1)", `:58` "OUT=1 enables ADC for load measurement", `:101` "(requires OUT=1)", `:175` "OUT=1 enables ADC";
     - 00011 `:48` "ADC accumulation (if OUT=1)", `:109` "(requires OUT=1)", and `:61` (Parallax's sentence, quoted and sourced; keep the quote, add the silicon qualification).
   - Candidate: say "OUT high **with TT bit 0 set (`P_OE`)**".
   - The served example code already sets `P_OE` (00010 `:78`, `:91`, `:112`; 00011 `:83`, `:101`, `:121`), so the examples are on the working side. Note the scope: those examples use `P_DAC_124R_3V` and this run used `P_DAC_990R_3V` (not tested: drive setting).
4. **`deliverables/ai/P2/architecture/smart_pins.yaml:377`** ("On silicon, in DAC-noise mode (%00001) with TT = %00, raising OUT runs nothing; OUT runs the ADC with TT = %01 (see silicon_errata; the other DAC smart pin modes are not documented)") and **`:415`** ("Not documented: the behavior in modes %00010 and %00011, and for the other forms (TT = %1x)").
   - Candidate: the modes are now measured.
   - The `TT` = `%1x` half was cut by the need screen (`need-screen.md:41`); Phase 2's sweep removes that line, not this result.
   - `:415`'s "the fast DAC drives the pin while it runs" is not tested by this run (section 4 (a), not tested).
5. **`deliverables/ai/P2/architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml:34`, `:150`.**
   - Served text: the E6 statement for `%00001`, sourced EF-071.
   - Candidate: add EF-NNN(b) (second pair). No wording change is needed for the read state. The `RDPIN` = 0 fact (EF-NNN(c)) could join `adc_enable`.
6. **Not a YAML finding: the VO register row VO-J-080** (`VERIFICATION-OPPORTUNITIES.md:125`) is PLANNED. On acceptance it becomes DONE -> the new EFs. Review 1 N7 asks that the row name the refined rule (OFF, POS, U, mixed -> OTHER) and the arbiter's Z rule (`pe-design.md:367`).

## 6. Agreement with prior EF entries; supersession

| Entry | This run | Agreement |
|---|---|---|
| EF-071 (`%00001`, P4/P5, read state; TT `%00` OUT high = OUT low = 0; TT `%01` runs the ADC) | Run 1 (P4/P5): C1 = C3 = C4 = 0 x 5, C2 2,129..2,158; CTL REPRODUCED. Run 4 (P2/P3): the same pattern. | **Agrees.** C2's level sits about 100 counts above EF-071's ranges (section 3, item 2); not part of EF-071's claim. EF-071 measured the read state only; Z is new here and is never compared with EF-071 (`S:234-236`). |
| EF-071 "*Workaround proven:* set TT bit 0" | TT `%01` ENABLES on both observables, all three modes, both pairs | Agrees, and extends the workaround to the `RQPIN` path in all three modes. The workaround's second half, "the fast DAC drives the pin", is not tested here (drive not separable at mid-scale Y). |
| EF-054 (TT `%01` drives a cog DAC; `P_OE` = `P_TT_01` = `P_CHANNEL`) | `P_TT_01` composed with `|` (`S:285-290`); W confirms `$40` (TT `%01`) | Consistent; EF-054's drive result is not re-tested (smart-pin-off context there). |
| EF-024 (ADC window centred near VIO/2) | CU on a floating pin and C2 on a mid-scale DAC both about 0.50-0.54 of full scale | Consistent; not re-derived. |

**Supersession: none proposed.** EF-071 stays frozen. Index notes only:
- EF-071's scope ("`%00001`, P4/P5") is extended by EF-NNN(a) (modes) and EF-NNN(b) (second pair).
- Its Support line could add "reproduced 2026-11-13, binary 22,238 B, log `debug_261113-102905`".

`RESULTS.md` (not edited here) would read:
- VO-J-080 E1 -> EF-NNN(a);
- E3 -> EF-NNN(b);
- the Z observable -> EF-NNN(a)-(c);
- no non-result cells.

## 7. Not checked, deviations

- **Order of reading.** The log is 182 lines, and I read it whole on first open, so the program's TESTS, READING and HEADLINE lines were in view before my derivation. This is not blind reading.
  - The independence is mechanical: `pe1_derive.py` parses only the value rows and re-implements every rule from the source, and its output was compared with the printed lines afterwards.
  - Note that the program interleaves its TESTS lines with the RAW block (`S:1177-1245`). A reader therefore cannot see the raw values without them.
- **Not checked:**
  - That the downloaded image is the container `.bin` beyond name, size and millisecond mtime (the log carries no hash).
  - The operator's statements: board, bare, no jumpers, no power-cycle, load order.
  - VIO.
  - The worker's cog listing. I did not run `-l` or re-check the image map. Review 3 (round 4) did, and the image is byte-identical to round 2 there; my rebuild hash equals the reviewed build.
  - The second reader's items (claim width, record wording) are pending.
- **Not explained** (section 3): the consistent +0.3..+1.3 % read-state-over-Z duty offset; C2's level about 100 counts above EF-071's.
- **Process:**
  - I ran no project gate.
  - I built once with `pnut-ts -d` into the scratch dir (not over `tests/*.bin`).
  - I used `stat`, `sha256sum` and `git log` / `git status` read-only.
  - Scripts were written only into the scratch dir and run with `python3 -I`.
  - Nothing was edited outside this file and the scratch dir: no ledger, register, VO row, RESULTS.md, YAML, test source, binary or log was touched, and nothing was committed.
