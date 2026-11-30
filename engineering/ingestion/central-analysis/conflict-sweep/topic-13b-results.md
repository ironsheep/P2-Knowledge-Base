# Topic 13b — pin electrical: drive modes and strengths: pair results (task «#504», sub-topic 13b)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, Splits table: **13b k = 18, 153 pairs**;
153 pair rows below, numbered in matrix order (silicon-doc, spin2-v55, p2-hardware-manual, p2-datasheet, p2-spec-sheet,
pasm2-manual, p2-eval-board, edge-standard-module, edge-32mb-module, edge-module-breadboard, edge-breakout-board,
edge-mini-breakout, p2-eval-add-on-boards, hyperRam-n-hyperFlash, p2-click-adapter, p2-universal-motor-driver,
P2-RTC-Add-on, P2-HD-Audio-Add-on).

**Passages.** Hit lines are the arbiter's `hits-13b.txt`. Every capture was read at each hit and around it, and searched
for the unit's other words (HHH, LLL, float, high-impedance, open-drain, 30 mA, pull-up); lines read beyond the hits and
used below are named in the table. The marginal cells were read first: the Spec Sheet (one line, `:44`, plus its DAC
line `:38`) and the add-on boards with one hit line (Eval Add-on Boards `:63`, whose neighbouring Charlieplexing
passage `:145-197` also speaks to a pin's tri-state; RTC `:48`; HD-Audio `:113`; Click Adapter `:167`).

**Capture keys** (all under `engineering/ingestion/sources/`):

| Key | Document @ edition | Capture |
|---|---|---|
| SD | Propeller 2 Documentation v35 (Silicon Doc) | `silicon-doc/silicon-doc-text.txt` |
| V55 | Spin2 Documentation v55 | `spin2-v55/spin2-v55-text-2026-11-27.txt` |
| HM | P2 Hardware Manual, 2022-11-01 | `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` |
| DS | P2 Datasheet, 2022/11/01 | `p2-datasheet/p2-datasheet-text.txt` |
| SPEC | P2 Spec Sheet, 10/13/2021 | `p2-spec-sheet/p2-spec-sheet-text.txt` |
| PASM2 | PASM2 Manual, 2022-11-01 | `pasm2-manual/pasm2-manual-text-2026-11-27.txt` |
| EVAL | #64000 Eval Board Rev C guide v2.0 29/6/2020 | `p2-eval-board/p2-eval-board-text.txt` |
| EC | P2 Edge Module #P2-EC v3.0 6/3/2022 | `edge-standard-module/edge-standard-module-text.txt` |
| EC32 | P2 Edge Module #P2-EC32MB v2.0 5/23/2022 | `edge-32mb-module/edge-32mb-module-narrative.txt` |
| EBB | P2 Edge Module Breadboard #64020 v1.2 01/07/2021 | `edge-module-breadboard/edge-module-breadboard-narrative.txt` |
| EBO | P2 Edge Breakout Board #64029 v1.0 03/01/2023 | `edge-breakout-board/edge-breakout-board-narrative.txt` |
| EMB | P2 Edge Mini Breakout Board #64019 v1.1 11/30/2020 | `edge-mini-breakout/edge-mini-breakout-text.txt` |
| ADDON | P2 Eval Add-on Boards #64006 series v2.0 1/12/2021 | `p2-eval-add-on-boards/p2-eval-add-on-boards-text.txt` |
| HYP | HyperRAM / HyperFlash add-on | `hyperRam-n-hyperFlash/hyperram-hyperflash-text.txt` |
| CLICK | P2 Click Adapter (schematic reading of record) | `p2-click-adapter/p2-click-adapter-netlist.md` |
| MOTOR | Universal Motor Driver #64010 v2.0 | `p2-universal-motor-driver/p2-universal-motor-driver-text.txt` |
| RTC | P2 RTC Add-on #64013 v1.0 11/29/2022 | `P2-RTC-Add-on/P2-RTC-Add-on-text.txt` |
| HDA | P2 HD Audio Add-on Set #64014 v1.0 10/26/2022 | `P2-HD-Audio-Add-on/P2-HD-Audio-Add-on-text.txt` + `…-complete-extraction-audit.md` (Sheet 3 zones) |

**Registers consulted** (status and line read from the entry itself, 2026-11-30):
E-004 (`RESOLVED`, SOURCE-ERRATA.md:373) · E-010 (`RESOLVED`, SOURCE-ERRATA.md:545) · E-006 (`RESOLVED`, SOURCE-ERRATA.md:444) ·
E-045 (`CONFIRMED`, SOURCE-ERRATA.md:1572). G-014, G-019, Q-007 and G-039 were read in `KNOWLEDGE-GAPS.md`
(G-014 `PARTIAL`, :42; G-019 `OPEN`, :47; Q-007 open, :110). Topic 6 (`topic-06-results.md`, 6a/6b) already compared the
USB-mode text, the 150k "pull-up" point and the Spec Sheet's drive list; it is linked, not re-filed. `rom-booter` is not in this
unit's k (the matrix gives it no 13b line); topic 6 pair 15 compared its `HHH = 111` float rung.

---

## Fact table (what each document states on 13b)

`—` = silent on the fact once the passages are read. Every cell is the document's statement in brief, with `:line`.

**The drive ladder and its field**

| Fact | SD | V55 | HM | DS | SPEC | PASM2 |
|---|---|---|---|---|---|---|
| F1 Ladder: eight rungs for HHH and for LLL | feature list "Separate drive modes for high and low output: logic / 1.5 k / 15 k / 150 k / 1 mA / 100 µA / 10 µA / float" (:206); no %M decode table (:3769-3770 points to the Spin2 documentation) | 16 symbols `P_HIGH_*` / `P_LOW_*` = FAST (default), 1K5, 15K, 150K, 1MA, 100UA, 10UA, FLOAT; HHH values `%001`…`%111` at M[5:3], LLL at M[2:0] (:4858-4915) | legend `HHH / LLL`: `000…111` = Fast / 1.5 kΩ / 15 kΩ / 150 kΩ / 1 mA / 100 µA / 10 µA / Float (:861-862) | feature list as SD (:117); legend `000…111` = Fast … Float (:1134-1147) | "Drive modes: 1.5k, 15k, 150k, 1mA, 100µA, 10µA" (:44); six rungs, no Fast/logic, no float | the 16 symbol names only, no values (:6411-6419, :6435-6443) |
| F2 Field: `O HHH LLL` = WRPIN D[14:8] (M[6:0]); Fast is the default | `%100010_OHHHLLL` (:115); USB "%HHH_LLL drive modes" (:4579); worked WRPIN `%100100_00_00000_0` "set 1mA drive" = HHH = LLL = `%100` at D[13:8] (:1783) | `%xxxx_xxxx_xxx_xxxxxxOHHHLLL_xx_xxxxx_x` "O = output polarity, HHH/LLL = high/low drive" (:4786-4787); selector rows (:4861-4862, :4890-4891) | WRPIN D[20:8] `CIOHHHLLL` / `OHHHLLL` (:832-834) | `CIOHHHLLL` / `OHHHLLL` rows (:1100-1115) | — | "drive level bits in an I/O pin configuration value" (:39) |
| F3 Fast = 30 mA; per-pin source/sink limit | — | "Drive high fast (30mA)", "Drive low fast (30mA)" (:4865, :4894) | "Max current per I/O ±30mA" (:213) | abs. max "±30 mA" per I/O (:2142); Vol / Voh at 1, 10, 30 mA (:2172-2178) | — | — |
| F4 Float / high-impedance | RESn low: "I/O pins floating" (:240); "DIR enables output" (:3784, :3796); float rung (:206) | float rungs (:4885, :4915); `PINF`/`PINFLOAT` "Float PinField pin(s)" (:2452) | RESn low: "I/O pins floating" (:248); powered shutdown: "all I/O pins become high-impedance inputs" (:300); "DIR … 0: input (float), 1: output (drive)" (:872) | RESn low: "pins floating" (:309); "DIR = … 0: input (float), 1: output (drive)" (:1144); Float rung (:1147) | — | `DRVH`/`DRVL` set output direction and level (:2235); `FLTH`/`FLTL` set input direction (:2469) |
| F5 Pull-up claim (E-004, E-010) | drive modes, no pull-up (:206) | rows are drive strengths (:4870-4874) | HHH/LLL are drive (:862, :872) | HHH/LLL are drive (:1131-1147, :1144) | drive modes (:44) | names only | 
| F6 USB pair: drive modes and resistors | OUTs **and** `%HHH_LLL` overridden; FPGA lacks the 1.5k/15k resistors the ASIC has (:4579); host IDLE two 15k pull-downs, device IDLE a 1.5k pull-up and a float (:4583, :4599) | `P_USB_PAIR` name only (:5028) | OUTs overridden (:1489); IDLE "float pins, except possible resistor(s) to 3.3V or GND" (:1496) | mode row only (:1365) | — | — |
| F7 P62 open-drain in the loader | "go into open-drain mode when either the INA or INB mask of a command is non-0" (:4825) | — | same, "(for multiprogramming)" (:1595) | — | — | — |
| F9 DAC output impedance (HD-Audio's "drive strengths") | "990-ohm DACs" (:3422, :3428); "120-ohm (3ns) and 1k-ohm DACs" (:199) | `P_DAC_990R_3V`, `600R_2V`, `124R_3V` "123.75Ω", `75R_2V` (:4790-4801) | DAC 990 / 600 / 123.75 / 75 Ω rows (:835) | same rows (:1116-1119); "120-ohm (3ns) and 1k-ohm" (:109) | "DAC: 64 x 16-bit, 3 ns 75 ohm" (:38) | — |
| F10 Level-comparison modes drive 1.5 kΩ | "DIR enables output (1.5kΩ drive)" (:4805) | — | `OUT, 1.5 kΩ` rows `C00001001` / `C01001001` = HHH = LLL = `001` (:836) | same rows (:1120-1123) | — | — |

**Boards and add-ons**

| Fact | EVAL | EC | EC32 | EBB | EBO | EMB |
|---|---|---|---|---|---|---|
| F3 per-pin current | "source or sink 30 mA per I/O pin" on each of P0-P63 groups (:848-868) | same (:331-354) | same (:430-455) | "30 mA per pin, 300 mA total" per group of 8 (:156); same row text (:255-290) | "source or sink 30 mA per I/O pin" (:58, :302-337); "Maximum 30mA per pin, 300 mA total" (:271); ratings row "Source or sink current per I/O pin … 30 … mA" (:441-447; the Recommended/Maximum column of the 30 is not recoverable from the capture) | "Maximum 30mA per pin, 300 mA total" (:234); same row text (:254-275) |
| F4 float / high-Z | "All 1/O signals … are high impedance by default" (:737); LED buffer has high-impedance connections to P56-P63 (:732) | "All I/O signals … are high impedance by default" (:236); buffer on P56, P57 (:232) | same (:309); buffer on P38, P39 (:306) | RESn low: "I/O pins floating" (:340) | — | — |
| F5 "pull-ups activated" (E-010) | "driven high or low, or have I/O pin pull-ups activated, to control the LEDs without the high-impedance behaviour" (:742-743) | "driven high or low, or have I/O pin pull-ups activated, to control the LEDs without the high-impedance behavior" (:242-243) | same (:313-314) | — | — | — |
| Board circuit (not compared across boards) | octal line driver, LED on when the line is **low** (:732-734) | dual Schmitt-trigger buffer, LED on when **high** (:232-234) | same, P38/P39 (:306-308) | — | — | — |

| Fact | ADDON | HYP | CLICK | MOTOR | RTC | HDA |
|---|---|---|---|---|---|---|
| F4 float / tri-state | Charlieplexing "takes advantage of … the tri-state properties of the Propeller 2 I/O pins … Set both IO pins to INPUT mode to turn the LED off" (:145-154) | — | — | its own PWM pull-downs "keep the signal default state low … if the PWM signal is unconnected or floating" (:619-622): the board's circuit | — | — |
| F5 pull-up claim (E-004) | — | — | — | — | "set the I2C output mode to use 3.3 k-ohm pull-up"; "set the P2 Smartpin … input mode to 150 k-ohm pull-up" (:74-77) | — |
| F8 open-drain device outputs | — | INT#, RSTO# "Output (open-drain)"; "the external pull-up resistance will pull RSTO# High" (:101-103, :170) | "No passives appear on the sheet … Any current limit, pull-up, or termination" (:167): a statement of what the sheet does not establish | channel inputs have "a 3.9 kΩ pull-up to 3.3 V for compatibility with active-low open-drain sensors" (:693, :779) | "Interface: Open-drain interrupt or clock output pins" (:48) | — |
| F11 pin driven against a series resistor | "470 Ω series resistor to allow the I/O pin to be driven low while the button is asserted" (:60-64): a permission (E-006) | — | — | — | — | — |
| F9 DAC "drive strengths" | — | — | — | — | — | "Configurable with a range of drive strengths, from 18 to 990 ohms" (:113); "Drive impedance: 18.75 ohms to 990 ohms, configurable in 16 steps" (:125); base modes 990 / 600 / 123.75 / 75 Ω, paralleled over up to four pins, 123.75 / 4 = 30.94 (:143-159; Sheet 3 impedance zone, audit :188-190) |

**Observations from building the table** (each AGREE-with-note below rests on one):
- SD:206's "logic" and the other documents' "Fast" name the same `000` rung (V55 default `P_HIGH_FAST`, HM:862, DS:1139). The Silicon Doc's worked WRPIN (`:1783`, `%100100`) and V55's `P_HIGH_1MA` + `P_LOW_1MA` (M = `0000000100100`) set the same bits.
- V55's eight HIGH and eight LOW rows decode to the same `001…111` values as HM:862 and DS:1139-1147 (checked row by row against the `%0000_0000_000_<13-bit M>_00_00000_0` patterns).
- SPEC:44 lists six rungs and omits Fast and float: a list's incompleteness, no wrong value.
- `P_HIGH_TICKS` in V55:4996, PASM2:6420 and HM:1848 is a smart-pin counting mode (`P_STATE_TICKS` family), not a drive rung; the keyword matched its name only.

---

## Pair results, 13b (153)

Verdict key: AGREE · CONFLICT · SILENT. "F" numbers are the fact-table rows. Shared fact for the E-010 and E-004 pairs is F5.

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | AGREE | F1, F2, F4, F9 | SD:206, 115, 1783, 3422 · V55:4863-4915, 4786-4787, 4885, 4792 | — | SD:1783's `%100100` is `P_HIGH_1MA` + `P_LOW_1MA`. SD "logic" = V55 `FAST`. |
| 2 | SD–HM | AGREE | F1, F2, F4, F6, F7, F9 | SD:206, 115, 240, 4579-4599, 4825, 3422 · HM:861-862, 832-834, 248, 300, 1489, 1496, 1595, 835 | topic 6 pair 2 (USB: E-037, E-053, E-055, E-062, E-079) not re-filed | HM:1489 says "OUTs will be overridden" where SD:4579 says "OUTs and %HHH_LLL drive modes", and HM:1496 IDLE "float pins, except possible resistor(s)" where SD:4599 names the 15k / 1.5k resistors: omission and precision, no contradiction. |
| 3 | SD–DS | AGREE | F1, F2, F4, F9 | SD:206 · DS:117 (word for word); SD:240 · DS:309; SD:115 · DS:1110 | — | Both also carry the 120-ohm / 1k-ohm DAC line (SD:199, DS:109). |
| 4 | SD–SPEC | CONFLICT | F9 (DAC impedance); F1 agrees | SD:199 · SPEC:38; F1: SD:206 · SPEC:44 | E-045 (`CONFIRMED`, SOURCE-ERRATA.md:1572), SD already a further side | Linked because HDA's "drive strengths" puts DAC impedance in this unit. The ladder itself AGREES (SPEC lists six of the eight rungs). |
| 5 | SD–PASM2 | AGREE | F2, F4 | SD:4579, 115, 3784 · PASM2:39, 2235, 2469 | — | PASM2:39 = HM:169, the underscore convention naming "drive level bits". |
| 6 | SD–EVAL | CONFLICT | F5 | SD:206 · EVAL:742-743 | E-010 (`RESOLVED`, :545) — EVAL is a further side (Addition A-1) | F4 agrees (SD:240 · EVAL:737). |
| 7 | SD–EC | CONFLICT | F5 | SD:206 · EC:242-243 | E-010 (`RESOLVED`, :545) | F4 agrees (SD:240 · EC:236). |
| 8 | SD–EC32 | CONFLICT | F5 | SD:206 · EC32:313-314 | E-010 (`RESOLVED`, :545) | F4 agrees (EC32:309). |
| 9 | SD–EBB | AGREE | F4 | SD:240 · EBB:340 | — | Same RESn sentence. |
| 10 | SD–EBO | SILENT | — | — | — | SD gives no per-pin mA figure; EBO gives no float statement (its RESn line, EBO:381, says only "reset when RESn is driven low"). |
| 11 | SD–EMB | SILENT | — | — | — | As 10 (EMB:295, :234). |
| 12 | SD–ADDON | AGREE | F4 | SD:3784, 3796 · ADDON:149-154 | — | ADDON:63 is E-006's sentence (`RESOLVED`, :444), a permission, no clash. |
| 13 | SD–HYP | SILENT | — | SD:4825 · HYP:101-103 | — | SD's open-drain is the P2's P62 in the loader; HYP's are the HyperFlash device's own outputs: different objects. |
| 14 | SD–CLICK | SILENT | — | CLICK:167 | — | The sheet states what it does not establish. |
| 15 | SD–MOTOR | SILENT | — | MOTOR:619-622 | — | The board's own pull-down circuit, not a chip statement. |
| 16 | SD–RTC | CONFLICT | F5 | SD:206 · RTC:74-77 | E-004 (`RESOLVED`, SOURCE-ERRATA.md:373), SD:206 already a further side | |
| 17 | SD–HDA | AGREE | F9 | SD:3422, 3428, 199 · HDA:113, 125, 149-152, audit :188 | — | 990 against "1k-ohm" and 123.75 against "120-ohm" are rounding. |
| 18 | V55–HM | AGREE | F1, F2, F3, F4, F9, F10 | V55:4863-4915, 4786-4787, 4865, 4894, 4885, 4792-4801, 4805 · HM:861-862, 832-834, 213, 872, 835, 836 | — | V55 "Fast (30mA)" against HM ±30 mA: the rung and the per-pin maximum are consistent. |
| 19 | V55–DS | AGREE | F1, F2, F3, F4, F9, F10 | as 18 · DS:1134-1147, 1100-1115, 2142, 2172-2178, 1144, 1116-1119, 1120-1123 | — | |
| 20 | V55–SPEC | AGREE | F1, F9 | V55:4863-4915, 4800-4801 · SPEC:44, 38 | — | V55 gives no DAC time, so E-045 does not reach the pair. |
| 21 | V55–PASM2 | AGREE | F1, F4 | V55:4864-4915, 2452 · PASM2:6411-6443, 2469 | — | Same 16 symbol names; PASM2 gives names only. |
| 22 | V55–EVAL | CONFLICT | F5 | V55:4870-4871 · EVAL:742-743 | E-010 (`RESOLVED`, :545) — current V55 locator for E-010's Against row, EVAL a further side | F3 agrees (V55:4865 · EVAL:848-868). |
| 23 | V55–EC | CONFLICT | F5 | V55:4870-4871 · EC:242-243 | E-010 (`RESOLVED`, :545) | F3 agrees (EC:331-354). |
| 24 | V55–EC32 | CONFLICT | F5 | V55:4870-4871 · EC32:313-314 | E-010 (`RESOLVED`, :545) | F3 agrees (EC32:430-455). |
| 25 | V55–EBB | AGREE | F3 | V55:4865, 4894 · EBB:156, 255-290 | — | |
| 26 | V55–EBO | AGREE | F3 | V55:4865, 4894 · EBO:58, 271, 302-337 | — | |
| 27 | V55–EMB | AGREE | F3 | V55:4865, 4894 · EMB:234, 254-275 | — | |
| 28 | V55–ADDON | AGREE | F4 | V55:2452, 4885 · ADDON:149-154 | — | |
| 29 | V55–HYP | SILENT | — | — | — | |
| 30 | V55–CLICK | SILENT | — | — | — | |
| 31 | V55–MOTOR | SILENT | — | — | — | |
| 32 | V55–RTC | CONFLICT | F5 | V55:4873-4874 · RTC:74-77 | E-004 (`RESOLVED`, :373); V55:4873-4874 already its Against row (current locator) | |
| 33 | V55–HDA | AGREE | F9 | V55:4790-4801 · HDA:149-152 | — | Same four base modes. |
| 34 | HM–DS | AGREE | F1, F2, F3, F4, F9, F10 | HM:861-862, 832-836, 213, 872 · DS:1134-1147, 1100-1123, 2142, 1144 | — | HM's two tables and DS's carry the same rows. |
| 35 | HM–SPEC | AGREE | F1, F9 | HM:861-862, 835 · SPEC:44, 38 | — | HM gives no DAC time. |
| 36 | HM–PASM2 | AGREE | F1, F2, F4 | HM:169, 861-862, 872 · PASM2:39, 6411-6443, 2235, 2469 | — | HM:169 and PASM2:39 are the same sentence. |
| 37 | HM–EVAL | CONFLICT | F5 | HM:861-862, 872 · EVAL:742-743 | E-010 (`RESOLVED`, :545) | |
| 38 | HM–EC | CONFLICT | F5 | HM:861-862, 872 · EC:242-243 | E-010 (`RESOLVED`, :545) | |
| 39 | HM–EC32 | CONFLICT | F5 | HM:861-862, 872 · EC32:313-314 | E-010 (`RESOLVED`, :545) | |
| 40 | HM–EBB | AGREE | F3, F4 | HM:213, 248 · EBB:156, 340 | — | |
| 41 | HM–EBO | AGREE | F3 | HM:213 · EBO:58, 271, 441-447 | — | |
| 42 | HM–EMB | AGREE | F3 | HM:213 · EMB:234, 254-275 | — | |
| 43 | HM–ADDON | AGREE | F4 | HM:300, 872 · ADDON:149-154 | — | |
| 44 | HM–HYP | SILENT | — | HM:1595 · HYP:101-103 | — | As 13: the P2's P62 against the device's pins. |
| 45 | HM–CLICK | SILENT | — | — | — | |
| 46 | HM–MOTOR | SILENT | — | — | — | |
| 47 | HM–RTC | CONFLICT | F5 | HM:862, 872 · RTC:74-77 | E-004 (`RESOLVED`, :373), HM:862 and :872 already further sides | |
| 48 | HM–HDA | AGREE | F9 | HM:835 · HDA:149-152 | — | |
| 49 | DS–SPEC | CONFLICT | F9 (DAC impedance); F1 agrees | DS:109, 1118-1119 · SPEC:38; F1: DS:117 · SPEC:44 | E-045 (`CONFIRMED`, :1572) | E-045's own two sides. |
| 50 | DS–PASM2 | AGREE | F1, F2, F4 | DS:1134-1147, 1100-1115, 1144 · PASM2:6411-6443, 39, 2235, 2469 | — | |
| 51 | DS–EVAL | CONFLICT | F5 | DS:1131-1147, 1144 · EVAL:742-743 | E-010 (`RESOLVED`, :545), DS rows already its Against sides | |
| 52 | DS–EC | CONFLICT | F5 | DS:1131-1147, 1144 · EC:242-243 | E-010 (`RESOLVED`, :545) | |
| 53 | DS–EC32 | CONFLICT | F5 | DS:1131-1147, 1144 · EC32:313-314 | E-010 (`RESOLVED`, :545) | |
| 54 | DS–EBB | AGREE | F3, F4 | DS:2142, 309 · EBB:156, 340 | — | |
| 55 | DS–EBO | AGREE | F3 | DS:2142, 2172-2178 · EBO:58, 271, 441-447 | — | |
| 56 | DS–EMB | AGREE | F3 | DS:2142 · EMB:234, 254-275 | — | |
| 57 | DS–ADDON | AGREE | F4 | DS:1144 · ADDON:149-154 | — | |
| 58 | DS–HYP | SILENT | — | — | — | |
| 59 | DS–CLICK | SILENT | — | — | — | |
| 60 | DS–MOTOR | SILENT | — | — | — | |
| 61 | DS–RTC | CONFLICT | F5 | DS:1144 · RTC:74-77 | E-004 (`RESOLVED`, :373), DS:1144 already its Against side | |
| 62 | DS–HDA | AGREE | F9 | DS:1116-1119 · HDA:149-152 | — | |
| 63 | SPEC–PASM2 | AGREE | F1 | SPEC:44 · PASM2:6411-6443 | — | The six rungs SPEC lists are all PASM2 names. |
| 64 | SPEC–EVAL | CONFLICT | F5 | SPEC:44 · EVAL:742-743 | E-010 (`RESOLVED`, :545), SPEC a further side | Marginal: SPEC names the drive modes and says nothing of pull-ups; the same weak side topic 6 pair 64 gave E-004. |
| 65 | SPEC–EC | CONFLICT | F5 | SPEC:44 · EC:242-243 | E-010 (`RESOLVED`, :545) | As 64. |
| 66 | SPEC–EC32 | CONFLICT | F5 | SPEC:44 · EC32:313-314 | E-010 (`RESOLVED`, :545) | As 64. |
| 67 | SPEC–EBB | SILENT | — | — | — | SPEC has no float or mA statement. |
| 68 | SPEC–EBO | SILENT | — | — | — | |
| 69 | SPEC–EMB | SILENT | — | — | — | |
| 70 | SPEC–ADDON | SILENT | — | — | — | |
| 71 | SPEC–HYP | SILENT | — | — | — | |
| 72 | SPEC–CLICK | SILENT | — | — | — | |
| 73 | SPEC–MOTOR | SILENT | — | — | — | |
| 74 | SPEC–RTC | CONFLICT | F5 | SPEC:44 · RTC:74-77 | E-004 (`RESOLVED`, :373) | Topic 6 pair 64's row, linked. |
| 75 | SPEC–HDA | AGREE | F9 | SPEC:38 · HDA:152, audit :188 | — | The 75-ohm base mode; SPEC gives no impedance range. |
| 76 | PASM2–EVAL | AGREE | F4 | PASM2:2235, 2469 · EVAL:737, 742 | — | EVAL's "driven high or low" is `DRVH`/`DRVL`; its pull-up clause is E-010's. PASM2 names `P_HIGH_150K` etc. and says nothing of pull-ups, so it is no side. |
| 77 | PASM2–EC | AGREE | F4 | PASM2:2235, 2469 · EC:236, 242 | — | As 76. |
| 78 | PASM2–EC32 | AGREE | F4 | PASM2:2235, 2469 · EC32:309, 313 | — | As 76. |
| 79 | PASM2–EBB | SILENT | — | EBB:340 | — | A reset-state sentence against an instruction page. |
| 80 | PASM2–EBO | SILENT | — | — | — | |
| 81 | PASM2–EMB | SILENT | — | — | — | |
| 82 | PASM2–ADDON | AGREE | F4 | PASM2:2235, 2469 · ADDON:153-154 | — | "3 HIGH 0 LOW" / "INPUT mode" are `DRVH`/`DRVL` and `FLT`. |
| 83 | PASM2–HYP | SILENT | — | — | — | |
| 84 | PASM2–CLICK | SILENT | — | — | — | |
| 85 | PASM2–MOTOR | SILENT | — | — | — | |
| 86 | PASM2–RTC | SILENT | — | PASM2:6413 · RTC:74-77 | — | PASM2 lists the `P_HIGH_150K` name with no description; it states nothing for RTC's pull-up claim to differ from. |
| 87 | PASM2–HDA | SILENT | — | — | — | PASM2 names the DAC symbols and gives no impedance. |
| 88 | EVAL–EC | AGREE | F3, F4, F5 | EVAL:848-868, 737, 742-743 · EC:331-354, 236, 242-243 | — | Same sentence, same slip (E-010's, shared). The LED buffers differ (octal, on when low / dual Schmitt, on when high): two boards' circuits, not compared. |
| 89 | EVAL–EC32 | AGREE | F3, F4, F5 | EVAL:848-868, 737, 742-743 · EC32:430-455, 309, 313-314 | — | As 88. |
| 90 | EVAL–EBB | AGREE | F3, F4 | EVAL:848-868, 737 · EBB:156, 340 | — | |
| 91 | EVAL–EBO | AGREE | F3 | EVAL:848-868 · EBO:58, 302-337 | — | |
| 92 | EVAL–EMB | AGREE | F3 | EVAL:848-868 · EMB:254-275 | — | |
| 93 | EVAL–ADDON | AGREE | F4 | EVAL:737, 742 · ADDON:149-154 | — | |
| 94 | EVAL–HYP | SILENT | — | — | — | |
| 95 | EVAL–CLICK | SILENT | — | — | — | |
| 96 | EVAL–MOTOR | SILENT | — | — | — | |
| 97 | EVAL–RTC | AGREE | F5 | EVAL:742-743 · RTC:74-77 | E-010 / E-004 (their shared slip) | The two guides agree with each other that the pin can have pull-ups; both are Against the chip documents (pairs 6, 16 and neighbours), which is where the entries sit. |
| 98 | EVAL–HDA | SILENT | — | — | — | |
| 99 | EC–EC32 | AGREE | F3, F4, F5 | EC:331-354, 236, 242-243 · EC32:430-455, 309, 313-314 | — | E-010's two claim sides. |
| 100 | EC–EBB | AGREE | F3, F4 | EC:331-354, 236 · EBB:156, 340 | — | |
| 101 | EC–EBO | AGREE | F3 | EC:331-354 · EBO:58, 302-337 | — | |
| 102 | EC–EMB | AGREE | F3 | EC:331-354 · EMB:254-275 | — | |
| 103 | EC–ADDON | AGREE | F4 | EC:236 · ADDON:149-154 | — | |
| 104 | EC–HYP | SILENT | — | — | — | |
| 105 | EC–CLICK | SILENT | — | — | — | |
| 106 | EC–MOTOR | SILENT | — | — | — | |
| 107 | EC–RTC | AGREE | F5 | EC:242-243 · RTC:74-77 | E-010 / E-004 (shared slip) | As 97. |
| 108 | EC–HDA | SILENT | — | — | — | |
| 109 | EC32–EBB | AGREE | F3, F4 | EC32:430-455, 309 · EBB:156, 340 | — | |
| 110 | EC32–EBO | AGREE | F3 | EC32:430-455 · EBO:58, 302-337 | — | |
| 111 | EC32–EMB | AGREE | F3 | EC32:430-455 · EMB:254-275 | — | |
| 112 | EC32–ADDON | AGREE | F4 | EC32:309 · ADDON:149-154 | — | |
| 113 | EC32–HYP | SILENT | — | — | — | |
| 114 | EC32–CLICK | SILENT | — | — | — | |
| 115 | EC32–MOTOR | SILENT | — | — | — | |
| 116 | EC32–RTC | AGREE | F5 | EC32:313-314 · RTC:74-77 | E-010 / E-004 (shared slip) | As 97. |
| 117 | EC32–HDA | SILENT | — | — | — | |
| 118 | EBB–EBO | AGREE | F3 | EBB:156 · EBO:271 | — | Same warning, same "30 mA per pin, 300 mA total". |
| 119 | EBB–EMB | AGREE | F3 | EBB:156 · EMB:234 | — | |
| 120 | EBB–ADDON | AGREE | F4 | EBB:340 · ADDON:149-154 | — | Thin: a reset-state sentence and a tri-state sentence, consistent. |
| 121 | EBB–HYP | SILENT | — | — | — | |
| 122 | EBB–CLICK | SILENT | — | — | — | |
| 123 | EBB–MOTOR | SILENT | — | — | — | |
| 124 | EBB–RTC | SILENT | — | — | — | |
| 125 | EBB–HDA | SILENT | — | — | — | |
| 126 | EBO–EMB | AGREE | F3 | EBO:271 · EMB:234 | — | |
| 127 | EBO–ADDON | SILENT | — | — | — | |
| 128 | EBO–HYP | SILENT | — | — | — | |
| 129 | EBO–CLICK | SILENT | — | — | — | |
| 130 | EBO–MOTOR | SILENT | — | — | — | |
| 131 | EBO–RTC | SILENT | — | — | — | |
| 132 | EBO–HDA | SILENT | — | — | — | |
| 133 | EMB–ADDON | SILENT | — | — | — | |
| 134 | EMB–HYP | SILENT | — | — | — | |
| 135 | EMB–CLICK | SILENT | — | — | — | |
| 136 | EMB–MOTOR | SILENT | — | — | — | |
| 137 | EMB–RTC | SILENT | — | — | — | |
| 138 | EMB–HDA | SILENT | — | — | — | |
| 139 | ADDON–HYP | SILENT | — | — | — | |
| 140 | ADDON–CLICK | SILENT | — | — | — | |
| 141 | ADDON–MOTOR | SILENT | — | ADDON:60-64 · MOTOR:690-693 | — | Both put a series resistor in front of a P2 pin, on different boards for different purposes (a button against 5 V sensors): no shared fact. |
| 142 | ADDON–RTC | SILENT | — | — | — | |
| 143 | ADDON–HDA | SILENT | — | — | — | |
| 144 | HYP–CLICK | SILENT | — | — | — | |
| 145 | HYP–MOTOR | AGREE | F8 | HYP:102 · MOTOR:693, 779 | — | Both: an open-drain output is brought high by an external pull-up resistor. |
| 146 | HYP–RTC | SILENT | — | HYP:101-103 · RTC:48 | — | Both name open-drain outputs of a peripheral; RTC:48 gives no pull-up, and its P2-side pull-up claim (RTC:74-77) is E-004's, against the chip documents. |
| 147 | HYP–HDA | SILENT | — | — | — | |
| 148 | CLICK–MOTOR | SILENT | — | — | — | |
| 149 | CLICK–RTC | SILENT | — | — | — | |
| 150 | CLICK–HDA | SILENT | — | — | — | |
| 151 | MOTOR–RTC | SILENT | — | MOTOR:693 · RTC:48, 74-77 | — | MOTOR's pull-up is on the board; RTC's text names none on its board (G-039, `OPEN`, the RTC board's SDA/SCL pull-ups: 13c's). |
| 152 | MOTOR–HDA | SILENT | — | — | — | |
| 153 | RTC–HDA | SILENT | — | — | — | HDA's 2.2K I2C pull-ups (audit, Sheet 2) belong to 13c. |

**Count, 13b.** 153 rows = the matrix's 153. AGREE 59 · CONFLICT 22 · SILENT 72 · UNDECIDED 0.
CONFLICT rows: 4, 6, 7, 8, 16, 22, 23, 24, 32, 37, 38, 39, 47, 49, 51, 52, 53, 61, 64, 65, 66, 74.
By entry: E-010 (pairs 6, 7, 8, 22, 23, 24, 37, 38, 39, 51, 52, 53, 64, 65, 66 — 15), E-004 (16, 32, 47, 61, 74 — 5), E-045 (4, 49 — 2).

---

## Proposals

**NEW-n, F-NEW-n, GAP-NEW-n: none.** Every difference found sits in an existing row. No pair states a drive-ladder value differently
from another: the eight rungs, their `000…111` order, the `O HHH LLL` field and `P_HIGH_*` / `P_LOW_*` values agree across the Silicon Doc,
Spin2 v55, the Hardware Manual and the Datasheet.

### Additions proposed to existing rows

**A-1 — E-010 (`RESOLVED`, SOURCE-ERRATA.md:545): a third guide carries the same sentence.**

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim (again) | **#64000 P2 Eval Board Rev C Guide**, v2.0 29/6/2020 | §**20. LED Buffer** | *"In user code those pins could be driven high or low, or have I/O pin pull-ups activated, to control the LEDs without the high-impedance behaviour."* | `sources/p2-eval-board/p2-eval-board-text.txt:742-743` |

OUR FINDING: the same slip as E-010's two Edge guides (the P2 has no pull-up to activate; the working form is a weak drive with DIR high);
the substance, hold a pin with a weak drive, is fine. Would it disappear if Parallax fixed the document tomorrow? Yes: erratum, as E-010.
Kind and evidence tier as E-010 (documentary, against the Datasheet and Spin2 v55). **Reached our KB?** Never carried:
`deliverables/ai/P2/hardware/p2-eval-board.yaml:116-130` states the octal buffer, its polarity and the high-impedance default and omits the
pull-up alternative (grepped 2026-11-30; never as evidence). The two Edge YAMLs carry the sentence only as `do_not_copy_the_guides_wording`
(`edge-standard-module.yaml:192-200`; the 32 MB file the same), which matches E-010's "fixed".

**A-2 — E-010: current-capture locators and further Against sides.** The claim rows now sit at `edge-standard-module-text.txt:242-243`
(the entry cites `-narrative.txt:266-267`) and `edge-32mb-module-narrative.txt:313-314` (as cited). Its Spin2 v55 Against row is now
`spin2-v55-text-2026-11-27.txt:4870-4871` (the entry cites `spin2-v55-text.txt:1504`). Further Against sides stating HHH/LLL as drive:
Silicon Doc `silicon-doc-text.txt:206`; Hardware Manual `p2-hardware-manual-text-2026-11-27.txt:861-862` and `:872`; Spec Sheet
`p2-spec-sheet-text.txt:44` (the same sides topic 6b added to E-004).

**A-3 — E-004: no new side.** The PASM2 Manual lists `P_HIGH_150K` by name only (`:6413`) and describes nothing, so it is not a side.

### Observed, not filed

- **G-019 (`OPEN`, KNOWLEDGE-GAPS.md:47) reads "no per-drive-mode current in mA anywhere in the corpus".** Spin2 v55 labels the Fast rung
  "(30mA)" in both rows (`spin2-v55-text-2026-11-27.txt:4865`, `:4894`), and the Datasheet gives Vol/Voh at 1, 10 and 30 mA (`:2172-2178`).
  Whether "30mA" is the Fast rung's current or the per-pin limit (HM:213, DS:2142 "±30 mA") no document says; the gap's wording
  is the arbiter's to reread. Not a document conflict (V55 and the ratings agree), so no erratum.
- **E-004's and E-010's finding "the P2 has no pull-up or pull-down resistors" against the Silicon Doc's USB passage.** SD:4579 says the ASIC
  smart pins have built-in 1.5k and 15k resistors (absent on the FPGA), and SD:4583, :4599 give host IDLE as two 15k pull-downs and device
  IDLE as a 1.5k pull-up with a float. Those resistors belong to the USB pair mode only; the entries' point (no pull-up selectable on an
  ordinary pin) may stand, but their sentence reads broader than SD:4579. **Handed to 13c** (pull-ups and pull-downs).
- **The Edge guides' LED buffers differ from the Eval Board's** (dual Schmitt, on when high, 2 LEDs; octal driver, on when low, 8 LEDs): two boards'
  circuits, not compared. The served Eval Board YAML already states the opposite polarity (`p2-eval-board.yaml:121-125`).
- **E-006 (`RESOLVED`, SOURCE-ERRATA.md:444)**'s sentence is at ADDON:60-64 in the current edition (the entry cites the 2020 OCR `:45`); a permission, no
  clash with any chip statement.
- **EBO:441-447** ("Source or sink current per I/O pin … 30 … mA" in the Recommended/Maximum table): the capture does not show which column holds the 30.
  It matches the Datasheet's ±30 mA either way; the column is 13a's.
- **HM:1489 omits SD:4579's "%HHH_LLL drive modes will be overridden"** and the FPGA no-resistor note: omission, not a contradiction; topic 6 pair 2
  compared the same USB passages.
- **`P_HIGH_TICKS`** (V55:4996, PASM2:6420, HM:1848) matched the `P_HIGH_*` keyword; it is a counting mode, not a drive rung. The keyword set could exclude `_TICKS`.

### Handed to other units
- 13c: the E-004 and E-010 entries themselves (their pull-up facts, linked here from pairs 6-8, 16, 22-24, 32, 37-39, 47, 51-53, 61, 64-66, 74); the
  USB-mode resistors above; G-039 (the RTC board's SDA/SCL pull-ups) and the HD-Audio schematic's 2.2K pull-ups.
- 13a: the Edge guides' per-pin 30 mA (agreed here with the Datasheet's ±30 mA), the EBO ratings table's column.

## QUESTIONS

None.
