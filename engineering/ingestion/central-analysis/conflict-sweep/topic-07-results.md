# Topic 7 — ADC, DAC and analog figures: pair results (task «#503», topic 7)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, k = 12, **66 pairs**, plus one
companion pair (the AK5704 datasheet against the HD-Audio guide, on the AK5704's own facts).
Passages: `python3 engineering/tools/validation/sweep-topic-matrix.py --formal-set --sections show --show 7`.
Every capture was read at its hit passages and around them. Lines that carry no keyword but sit in a passage's
section (the SETDACS row in the Datasheet, the ROM's `rx_pin` equate, the HD-Audio guide's DAC key specification)
were read as the document's own statements and are cited where used.

**Capture keys** (all under `engineering/ingestion/sources/`):

| Key | Document | Capture |
|---|---|---|
| SD | Propeller 2 Documentation v35 (Silicon Doc) | `silicon-doc/silicon-doc-text.txt` |
| V55 | Spin2 Documentation v55 | `spin2-v55/spin2-v55-text-2026-11-27.txt` |
| HM | P2 Hardware Manual, 2022-11-01 | `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` (the «#519» repaired capture) |
| DS | P2 Datasheet, 2022/11/01 | `p2-datasheet/p2-datasheet-text.txt` |
| SPEC | P2 Spec Sheet, 10/13/2021 | `p2-spec-sheet/p2-spec-sheet-text.txt` |
| PASM2 | PASM2 Manual, 2022-11-01 | `pasm2-manual/pasm2-manual-text-2026-11-27.txt` |
| ROM | ROM Booter v33_01j listing | `rom-booter/rom_booter_v33_01j.lst` |
| EVAL | #64000 Eval Board Rev C guide v2.0 | `p2-eval-board/p2-eval-board-text.txt` |
| EC | P2 Edge Module #P2-EC v3.0 | `edge-standard-module/edge-standard-module-text.txt` |
| EC32 | P2 Edge Module #P2-EC32MB v2.0 | `edge-32mb-module/edge-32mb-module-narrative.txt` |
| BB | P2 Edge Module Breadboard guide | `edge-module-breadboard/edge-module-breadboard-narrative.txt` |
| HDA | #64014 P2 HD Audio Add-on Set guide v1.0 + the 2026-11-27 #64014 Rev A zone tables | `P2-HD-Audio-Add-on/P2-HD-Audio-Add-on-text.txt` + `P2-HD-Audio-Add-on/P2-HD-Audio-Add-on-complete-extraction-audit.md` (`AUD:`) |
| AK | AKM AK5704 datasheet (companion; its own chip's facts only) | `P2-HD-Audio-Add-on/ak5704-datasheet-text.txt` |

**Marginal cells, read first.**
- **ROM** — one passage (`ROM:167-179`): *"' Seed xoroshiro 128** using delta-sigma ADC bits from calibration mode"*
  (`:167`); `wrpin ##$00100000,#rx_pin 'put rx pin in adc gio calibration mode` (`:169`); `mov x,#50 'ready to
  seed 50 times with 31 bits` (`:172`); `rep #2,#31 'get 31 bits` (`:174`); `bith y,#31 'seed via hubset` (`:178`).
  `rx_pin = 63` (`:133`). `$00100000` sets D[20] alone, i.e. M[12:0] = `%1_0000_0000_0000` = `100000_OHHHLLL`,
  the "ADC, GND" (GIO) pin mode.
- **PASM2** — the T7 hit is the instruction-group line `SETDACS Set smart pin digital to analog converters (DACs)`
  (`PASM2:443`); read with it: `SETSCP`/`GETSCP` (`:444-445`), the IN BRIEF rows `SETDACS {#}D` *"DAC3 =
  D[31:24], DAC2 = D[23:16], DAC1 = D[15:8], DAC0 = D[7:0]."* (`:5026-5027`), `GETSCP D` *"D =
  {ch3[7:0],ch2[7:0],ch1[7:0],ch0[7:0]}"* (`:5017-5018`), `SETSCP {#}D` *"Set four-channel oscilloscope enable to
  D[6] and set input pin base to D[5:2]."* (`:5029-5030`), and the constant-name list `P_ADC..P_DAC_NOISE`
  (`:724`, `:6374-6405`, names only, no values).
- **SPEC** — six lines: `ADC: 64 x 14-bit` (`:30`), `ADC Modes: Delta-Sigma, SINC1/2/3, Scope` (`:31`),
  `Comparator modes with feedback` (`:33`), `DAC: 64 x 16-bit, 3 ns 75 ohm` (`:38`), `Goertzel analysis: 4 ADC bit
  streams per cog` (`:46`), `Analog Video: VGA/HDTV/NTSC/PAL` (`:55`, a streamer/video fact, left to topic 12).

**Verdict rule used.** A pair shares a fact when both documents state the same property (a value, an encoding,
or that a capability exists). "Thin" in a note means the only shared fact is a capability statement (for
example, that every smart pin has DAC modes); such a pair is AGREE, not SILENT, because both documents say it.

**The per-group trap.** Every document that states the chip's I/O power grouping says four pins per supply pin:
`HM:245` *"Vxxyy | - | 3.3 | Power for smart pins in groups of 4: Pxx through Pyy"*; `DS:296` (same row), `DS:116`
*"Externally powered in blocks of 4 for clean analog Vdd reference"*; `EVAL:565-568`, `EC:135-137`, `EC32:174`
*"the Propeller 2 Smart I/O pins are grouped such that each 4 I/O's have a dedicated voltage supply connection"*.
The Silicon Doc names the supply `VIO_{x}_{y}` / `GIO_{x}_{y}` without a count (`SD:235-236`). The boards' groups of
eight (`EVAL:578-581`, `EC:142-145`, `EC32:179`, `BB:141`) are board LDO groups, stated by the same guides as a board
layer over the chip's groups of four. No conflict is filed between them.

## Fact table (what each document states on topic 7)

| Fact | SD | V55 | HM | DS | SPEC | PASM2 | ROM | EVAL / EC / EC32 | BB | HDA |
|---|---|---|---|---|---|---|---|---|---|---|
| F1 Every smart pin has ADC, DAC, comparator modes | `:152`, `:199-202` | mode tables `:4761-4801`, `:4804-4814` | `:212`, `:743`, Table 18 `:832-836` | `:55`, `:109-112` | `:30`, `:33`, `:38` (64 ×) | "Set smart pin … DACs" `:443` | — | `EVAL:834-835`; `EC:20-23`, `:324-325`; `EC32:24-26`, `:419-421` | `:245-246` | "leverage the … Smart Pin DAC modes" `:112`; "Each P2 SmartPin can output" `:148` |
| F2 Chip supply grouping / clean analog reference | `VIO_{x}_{y}`, `GIO_{x}_{y}` (no count) `:235-236`; "local 3.3V supply pin" `:3869` | — | **groups of 4** `:245`; local Vxxyy `:746` | **groups of 4** `:296`, `:116`; analog/digital supplies `:275-276`, `:328-330` | — | — | — | **each 4 I/O's** (chip) and quiet local regulation: `EVAL:565-568`, `:574-575`; `EC:135-140`; `EC32:174-177`; boards bring out **8** | board groups of 8 only (`:141`, T14) | — |
| F3 ADC input modes | "5 ranges, 2 sources, and VIO/GIO calibration" `:200`; Rev C `%100010` floats the input `:115` | `P_ADC_GIO`, `_VIO`, `_FLOAT`, `_1X`, `_3X` (3.16x), `_10X`, `_30X` (31.6x), `_100X` `:4762-4785` | GND / Vxxyy / float / Pin 1x / 3.16x / 10x / 31.6x / 100x `:834` | same `:1108-1115`; same feature line `:110` | Delta-Sigma `:31` | names only `:6374-6384` | `$00100000` = ADC GIO calibration `:169` | — | — | — |
| F4 ADC enable in the DAC pin modes | `%TT` smart off, DAC_MODE: heading "DIR enables output" `:3784`; `00 = OUT enables ADC, M.[7..0] sets DAC level` `:3790`; `01 = OUT enables ADC, M.[3..0] selects cog DAC channel` `:3791` | "DAC Output Modes · DIR enables output, OUT enables ADC" `:4788-4789`; "ADC 1x → IN" `:4792-4801` | Table 18: DAC = DIR, ADC = OUT, fn 3 "if OUT bit = 1" `:835`, `:837`; legend `:869-870`; Table 23 `00 DIR enables DAC, M[7:0] sets DAC level` `:898`, `01 OUT enables ADC` `:899` | same as HM `:1116-1119`, `:1129`, `:1138-1140`, `:1175-1176` | — | — | — | — | — | — |
| F5 `%TT` rows for the DAC smart-pin modes (E-038) | **"OUT enables ADC in DAC_MODE"** `:3799-3801` | — | **"OUT enables DAC in DAC_MODE"** `:905-907`; mode sections "If OUT is high, the ADC will be enabled" `:1087`, `:1097` | **"OUT enables DAC in DAC_MODE"** `:1182-1184` | — | — | — | — | — | — |
| F6 DAC impedance / voltage per mode | "8-bit, 120-ohm (3ns) and 1k-ohm DACs" `:199`; `%10100` = "990-ohm DAC" `:3428` | 990 Ω 3.3 V peak · 600 Ω 2.0 V peak · 123.75 Ω 3.3 V peak · 75 Ω 2.0 V peak `:4792-4801` | `DAC 990 Ω, 3.3 V / DAC 600 Ω, 2.0 V / DAC 123.75 Ω, 3.3 V / DAC 75 Ω, 2.0 V` `:835` | same four `:1116-1119`; "120-ohm (3ns) and 1k-ohm" `:109` | "3 ns 75 ohm" `:38` (E-045) | names `P_DAC_124R_3V` … `:6399-6402` | — | — | — | same four, "peak" `:149-152`; sheet base column modes 00..11 (`AUD:188`, READ; bit labels UNCONFIRMED `AUD:191`) |
| F7 DAC resolution | 8-bit DAC, 16-bit by dither `:199`, `:3942` | "8-bit DAC value" `:4803`; 16-bit dither modes `:4952-4955` | 8-bit DAC `:1075`, `:1081`; 16-bit averaged `:1085` | `:109`; mode rows `:1308-1310` | **"DAC: 64 x 16-bit"** `:38` | — | — | — | — | **"2-channel 16-bit … Audio DAC"** `:15` |
| F8 DAC 3 ns | "120-ohm (3ns)" `:199` | — | — | "120-ohm (3ns)" `:109` | **"3 ns 75 ohm"** `:38` | — | — | — | — | — |
| F9 DAC smart modes (noise, dither) | `:3811-3813`, `:3921-3963` | `:4948-4955` | `:1028-1030`, `:1074-1098` (adds the `$FF00` clip `:1086`, `:1096`) | `:1306-1310` | — | — | — | — | — | — |
| F10 ADC smart modes, SINC table | `%11000/%11001/%11010` `:3834-3836`, `:4257-4262`; Table 34 `:4267-4385` | `P_ADC`, `P_ADC_EXT`, `P_ADC_SCOPE` `:5019-5026` | `:1051-1053`, `:1269-1274`; Table 26 `:1276-1298` (identical values) | `:1358-1362`; "automatic 2n SINC2, adjustable SINC2/SINC3, oscilloscope" `:111` | "SINC1/2/3, Scope" `:31` | — | — | — | — | — |
| F11 ADC resolution | "Practical measurements of 14-bit resolution can be made every 8,192 clocks using SINC2 filtering" `:4394`; SINC3 to 18 ENOB at 512 clocks `:4347` | — | same sentence `:1303`; Table 26 `:1289`, `:1293` | — | **"ADC: 64 x 14-bit"** `:30` | — | — | — | — | — |
| F12 SINC filter settling | **SINC2 "accurate starting on the third sample"** `:4394`; **SINC3 "fifth sample"** `:4396` | — | **SINC2 "second period"** `:1303`; **SINC3 "third period"** `:1304` | — | — | — | — | — | — | — |
| F13 Scope mode and SCOPE pipe | 8-bit sample, ~5-6 bit DC range `:4511-4513`; filters 68/45/28 taps `:4542-4544`; SETSCP D[6] / D.[5..2] `:4557`; GETSCP `:4561` | `P_ADC_SCOPE` `:5025-5026` | same `:1439-1440`, `:1455-1457`, `:1465` | GETSCP / SETSCP rows `:1696`, `:1706` | "Scope" `:31` | GETSCP `:5017-5018`; SETSCP D[6], D[5:2] `:5029-5030`; "four-channel oscilloscope" `:444-445` | — | — | — | — |
| F14 SETDACS and the cog DAC channels | four 8-bit channels, DACn to pins `%XXXXnn` `:1260-1265`; "Write bytes 3/2/1/0 of D/# to DAC3/DAC2/DAC1/DAC0" `:1270`; streamer override table `:1414-1436` | `P_CHANNEL` (TT = 01) `:4933-4935`; `X_DACS_*` table `:5282-5317` | `01 OUT enables ADC, M[3:0] selects cog DAC channel` `:899`; cog "DAC Channels" `:334` | SETDACS row `:1704` | — | SETDACS row `:5026-5027` | — | — | — | — |
| F15 Streamer ADC / Goertzel modes | ADC8 modes `:1385-1391`; DDS/Goertzel SINC1/SINC2 `:1395-1396`; four-pin block `:1563` | `X_1ADC8_…` … `X_4ADC8_…` `:5251-5271`; `X_DDS_GOERTZEL_SINC1/2` `:5274-5280` | names only `:1876` | streamer ADC usage `:748` | "Goertzel analysis: 4 ADC bit streams per cog" `:46` | — | — | — | — | — |
| F16 PRNG seeded from ADC thermal noise | pin 63, ADC calibration mode, fifty times, 31 bits `:2854` | "seeded on boot with thermal noise from ADC" `:2490` | same as SD `:521` | — | — | — | pin 63 (`:133`), GIO calibration mode, 50 × 31 bits `:167-179` | — | — | — |
| F17 Comparator modes | pin-to-pin and 8-bit-level comparator `:202`; feedback `:205` | Logic/Schmitt/Comparator `:4734-4758`; Level-Comparison `:4804-4814` | Table 18 `Pin > Adj`, `Pin > D` `:833`, `:836` | `:112`; Table `:1106-1107`, `:1120-1123` | "Comparator modes with feedback" `:33` | — | — | capability list | capability list | — |
| F18 HD-Audio DAC board figures | — | — | — | — | — | — | — | — | — | "16-bit 18-990 ohm" `:15`; "18 to 990 ohms" `:113`; **"Vpp output: 2 V or 3 V configurable"** `:124`; "18.75 ohms to 990 ohms, configurable in 16 steps" `:125`; 31 Ω example `:154-159`; sheet's 16 values `AUD:189` |

## Pair results (66)

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | AGREE | F1, F3, F4, F6, F7, F9, F10, F14, F15, F16, F17 | SD:199-202, 3784-3791, 3811-3813, 3834-3836, 1395-1396, 1421-1436, 2854 · V55:4762-4801, 4948-4955, 5019-5026, 5274-5280, 5302-5317, 2490 | — | SD's "120-ohm" and "1k-ohm" (`:199`) are V55's 123.75 Ω and 990 Ω at lower precision; SD names two of the four DAC modes (a list, no wrong value). The 16 `%dddd` streamer DAC rows (SD:1421-1436) map one-to-one onto V55's `X_DACS_*` names (V55:5302-5317). V55's "DIR enables output, OUT enables ADC" (`:4789`) is SD's smart-off DAC_MODE reading. |
| 2 | SD–HM | CONFLICT | (a) F5 `%TT` rows for the DAC smart modes; (b) F12 SINC filter settling | (a) SD:3799-3801 · HM:905-907 · (b) SD:4394, 4396 · HM:1303, 1304 | E-038 (`CONFIRMED`, SOURCE-ERRATA.md:1305); NEW-1 | Agree on Table 34 / Table 26 value for value (every row), 27-bit accumulators and the 512 / 11,585-clock limits (SD:4387 · HM:1299), the shift rules, scope filters, SETSCP/GETSCP, DAC smart-mode prose, PRNG seeding, F3, F6 (precision). HM adds the `$FF00` Y clip (HM:1086, 1096), which SD does not state: a list, not filed. HM:1095 "two transitions" against SD:3959 "two adjacent 8-bit DAC levels": compatible wording. The `%TT = 00` DAC_MODE row (SD:3790 · HM:898), routed to topic 6a by the topics 1-5 merge, is read here as compatible (see *Routed* below). HM against itself: NEW-2. |
| 3 | SD–DS | CONFLICT | F5 `%TT` rows for the DAC smart modes | SD:3799-3801 · DS:1182-1184 | E-038 (`CONFIRMED`, :1305) — DS is a further Against side | Agree on the feature lines word for word (SD:152, 159-160, 199-203 · DS:55, 67-68, 109-113), F3, F6, F10 rows, F14 (SD:1270 · DS:1704), SETSCP/GETSCP. E-038 names SD and HM only; DS:1182-1184 prints HM's wording. The `%TT = 00` row (SD:3790 · DS:1175): as pair 2. |
| 4 | SD–SPEC | CONFLICT | F8 the DAC 3 ns | SD:199 · SPEC:38 | E-045 (`CONFIRMED`, :1483) — SD is a further Against side | E-045 names SPEC and DS only; SD:199 is DS:109's line. Agree: F1 (64 pins), F7 ("64 x 16-bit" is SD's 16-bit dither, SD:3942, different precision), F10/F11 (SPEC's "14-bit" is SD's "practical 14-bit … SINC2 filtering", SD:4394; SD's SINC3 18 ENOB at 512 clocks is a different mode and condition), F15 (SD:1555 · SPEC:46), F17 (feedback, SD:205). SPEC's "SINC1" is SD's streamer Goertzel SINC1 (SD:1395, 1606-1610). |
| 5 | SD–PASM2 | AGREE | F13, F14 | SD:1270, 4557, 4561 · PASM2:5017-5018, 5026-5027, 5029-5030 | — | Byte order of SETDACS and GETSCP, SETSCP D[6] enable and D[5:2] base: the same. |
| 6 | SD–ROM | AGREE | F16 | SD:2854 · ROM:133, 167-179 | — | Pin 63, fifty seeds of 31 bits, ADC calibration mode. The ROM names the GIO calibration mode (`$00100000`); SD says "ADC calibration mode": different precision. |
| 7 | SD–EVAL | AGREE | F1, F2 | SD:199-202, 3869 · EVAL:565-568, 574-575, 834-835 | — | SD gives no group size; EVAL's four is not set against it. EVAL's groups of eight are the board layer (trap note above). |
| 8 | SD–EC | AGREE | F1, F2 | SD:199-202, 3869 · EC:20-23, 135-140, 324-325 | — | As 7. |
| 9 | SD–EC32 | AGREE | F1, F2 | SD:199-202, 3869 · EC32:24-26, 174-177, 419-421 | — | As 7. |
| 10 | SD–BB | AGREE | F1 | SD:199-202 · BB:245-246 | — | Thin. |
| 11 | SD–HDA | AGREE | F1, F6, F7 | SD:199, 3428, 3942 · HDA:15, 112, 148-152 | — | HDA's 123.75 Ω and 990 Ω are SD's "120-ohm" and "1k-ohm" at higher precision; its "16-bit" DAC is SD's dithered 16-bit. Vpp item: see the ruling below. |
| 12 | V55–HM | AGREE | F1, F3, F4, F6, F7, F9, F10, F13, F14, F16, F17 | V55:4762-4803, 4935, 4948-4955, 5019-5026, 2490 · HM:834-837, 869-870, 899, 1028-1030, 1051-1053, 521 | — | Same encodings, same four DAC rows ("peak" in V55, bare volts in HM). V55 gives no `%TT` row for the DAC smart modes, so E-038 does not reach this pair. |
| 13 | V55–DS | AGREE | as 12 | V55:4762-4803, 4935, 4948-4955, 5019-5026 · DS:1108-1119, 1129, 1138-1140, 1176, 1306-1310, 1358-1362 | — | As 12. |
| 14 | V55–SPEC | AGREE | F1, F6, F7, F10, F15, F17 | V55:4792-4801, 4952-4955, 5019-5026, 5274-5280, 4804-4814 · SPEC:30-33, 38, 46 | — | V55 gives the 75 Ω mode no time, so E-045 does not reach this pair. |
| 15 | V55–PASM2 | AGREE | F3 constant names | V55:4763-4800, 4948-4954 · PASM2:6374-6405 | — | Thin: the `P_ADC_*` / `P_DAC_*` names match; PASM2 gives no values. |
| 16 | V55–ROM | AGREE | F16; F3 the GIO encoding | V55:2490, 4762-4764 · ROM:167-169 | — | `P_ADC_GIO` = `%…_1000000000000_…` puts D[20] alone, the ROM's `##$00100000`. |
| 17 | V55–EVAL | AGREE | F1 | V55:4761-4814 · EVAL:834-835 | — | Thin. |
| 18 | V55–EC | AGREE | F1 | V55:4761-4814 · EC:20-23 | — | Thin. |
| 19 | V55–EC32 | AGREE | F1 | V55:4761-4814 · EC32:24-26 | — | Thin. |
| 20 | V55–BB | AGREE | F1 | V55:4761-4814 · BB:245-246 | — | Thin. |
| 21 | V55–HDA | AGREE | F6 | V55:4792-4801 · HDA:149-152 | — | Identical four pairs, both "peak". Vpp item: ruling below. |
| 22 | HM–DS | AGREE | F2, F3, F4, F5, F6, F9, F10, F17 | HM:245, 834-837, 869-873, 898-907, 1028-1030, 1051-1053 · DS:296, 116, 1108-1147, 1175-1184, 1306-1310, 1358-1362 | — | Same tables. They agree with each other on E-038's "OUT enables DAC". HM's 2022 Spec table and DS's 3 ns line: HM states no DAC time (no conflict). |
| 23 | HM–SPEC | AGREE | F1, F6, F7, F10, F11 | HM:835, 1085, 1276-1298, 1303 · SPEC:30-31, 38 | — | HM gives no DAC time, so E-045 does not reach it; its 75 Ω mode exists (HM:835). |
| 24 | HM–PASM2 | AGREE | F13 | HM:1462-1465 · PASM2:5017-5018, 5029-5030 | — | HM lists SETDACS only as a reserved word (HM:1862). |
| 25 | HM–ROM | AGREE | F16; F3 the GIO/GND mode | HM:521, 834 · ROM:133, 167-179 | — | `$00100000` = HM's `100000_OHHHLLL` "ADC, GND". |
| 26 | HM–EVAL | AGREE | F1, F2 | HM:245, 743 · EVAL:565-568, 834-835 | — | Four per supply pin on both; EVAL's eight is the board layer. |
| 27 | HM–EC | AGREE | F1, F2 | HM:245 · EC:135-145 | — | As 26. |
| 28 | HM–EC32 | AGREE | F1, F2 | HM:245 · EC32:174-179 | — | As 26. |
| 29 | HM–BB | AGREE | F1 | HM:743 · BB:245-246 | — | Thin. BB's groups of eight (BB:141) are a board fact; BB states no chip grouping. |
| 30 | HM–HDA | AGREE | F6 | HM:835 · HDA:149-152; AUD:188-189 | — | Identical four pairs; the sheet's sixteen values are each base ÷ 1-4 (AUD:189), the 18.75 Ω minimum is 75 Ω ÷ 4. Vpp item: ruling below. |
| 31 | DS–SPEC | CONFLICT | F8 the DAC 3 ns | DS:109 · SPEC:38 | E-045 (`CONFIRMED`, :1483) | E-045's own sides. Agree: F1, F10 modes (DS:111 · SPEC:31), F17. DS states no ADC bit count. |
| 32 | DS–PASM2 | AGREE | F13, F14 | DS:1696, 1704, 1706 · PASM2:5017-5018, 5026-5027, 5029-5030 | — | Identical rows. |
| 33 | DS–ROM | AGREE | F3 the GIO/GND mode | DS:1108 · ROM:169 | — | DS's "true-random seeded at start-up" (DS:96, outside T7) names no ADC; not used. |
| 34 | DS–EVAL | AGREE | F1, F2 | DS:116, 296, 328-330 · EVAL:565-568, 574-575 | — | Four per supply pin; quiet supply for analog pins on both. |
| 35 | DS–EC | AGREE | F1, F2 | DS:116, 296 · EC:135-140 | — | As 34. |
| 36 | DS–EC32 | AGREE | F1, F2 | DS:116, 296 · EC32:174-177 | — | As 34. |
| 37 | DS–BB | AGREE | F1 | DS:109-112 · BB:245-246 | — | Thin. |
| 38 | DS–HDA | AGREE | F6 | DS:1116-1119 · HDA:149-152 | — | DS:109's "120-ohm" is the 123.75 Ω mode at lower precision. Vpp item: ruling below. |
| 39 | SPEC–PASM2 | AGREE | F1, F13 | SPEC:31, 38 · PASM2:443-445 | — | Thin: both state pin DACs and a scope facility. |
| 40 | SPEC–ROM | SILENT | — | SPEC:30-46 · ROM:167-179 | — | SPEC's "noise-seeded" PRNG (SPEC:57) is outside T7 and names no ADC. |
| 41 | SPEC–EVAL | AGREE | F1 | SPEC:30, 33, 38 · EVAL:834-835 | — | |
| 42 | SPEC–EC | AGREE | F1 | SPEC:30, 33, 38 · EC:20-23 | — | |
| 43 | SPEC–EC32 | AGREE | F1 | SPEC:30, 33, 38 · EC32:24-26 | — | |
| 44 | SPEC–BB | AGREE | F1 | SPEC:30, 33, 38 · BB:245-246 | — | |
| 45 | SPEC–HDA | AGREE | F6, F7 | SPEC:38 · HDA:15, 152 | — | Both give a 75 Ω option and a 16-bit DAC; HDA pairs 75 Ω with no time. |
| 46 | PASM2–ROM | SILENT | — | PASM2:443-445, 5026-5030 · ROM:167-179 | — | PASM2 gives no constant value and no seeding statement. |
| 47 | PASM2–EVAL | AGREE | F1 | PASM2:443 · EVAL:834-835 | — | Thin. |
| 48 | PASM2–EC | AGREE | F1 | PASM2:443 · EC:20-23 | — | Thin. |
| 49 | PASM2–EC32 | AGREE | F1 | PASM2:443 · EC32:24-26 | — | Thin. |
| 50 | PASM2–BB | AGREE | F1 | PASM2:443 · BB:245-246 | — | Thin. |
| 51 | PASM2–HDA | AGREE | F1 | PASM2:443 · HDA:112 | — | Thin. |
| 52 | ROM–EVAL | SILENT | — | | — | |
| 53 | ROM–EC | SILENT | — | | — | |
| 54 | ROM–EC32 | SILENT | — | | — | |
| 55 | ROM–BB | SILENT | — | | — | |
| 56 | ROM–HDA | SILENT | — | | — | |
| 57 | EVAL–EC | AGREE | F1, F2 | EVAL:565-568, 574-575, 834-835 · EC:135-140, 324-325 | — | Same text. |
| 58 | EVAL–EC32 | AGREE | F1, F2 | EVAL:565-568, 834-835 · EC32:174-177, 419-421 | — | Same text. |
| 59 | EVAL–BB | AGREE | F1 | EVAL:834-835 · BB:245-246 | — | Same sentence. |
| 60 | EVAL–HDA | AGREE | F1 | EVAL:834-835 · HDA:112, 148 | — | Thin. |
| 61 | EC–EC32 | AGREE | F1, F2 | EC:20-23, 135-145 · EC32:24-26, 174-179 | — | Same text. |
| 62 | EC–BB | AGREE | F1 | EC:324-325 · BB:245-246 | — | Same sentence. |
| 63 | EC–HDA | AGREE | F1 | EC:20-23 · HDA:112, 148 | — | Thin. |
| 64 | EC32–BB | AGREE | F1 | EC32:419-421 · BB:245-246 | — | Same sentence. |
| 65 | EC32–HDA | AGREE | F1 | EC32:24-26 · HDA:112, 148 | — | Thin. |
| 66 | BB–HDA | AGREE | F1 | BB:245-246 · HDA:112, 148 | — | Thin. |

**Count.** 66 rows = the matrix's 66. AGREE 55 · CONFLICT 4 · SILENT 7 · UNDECIDED 0.
CONFLICT rows: 2, 3, 4, 31. SILENT rows: 40, 46, 52, 53, 54, 55, 56.

**Companion pair (not among the 66): AK–HDA, on the AK5704's own facts — AGREE.**

| Fact | HDA | AK | Note |
|---|---|---|---|
| 4-ch 32-bit ADC with MIC amp | `:14`, `:47`, `:64` | `:7`, `:10`, `:18` | |
| Sampling frequency 8 k to 192 kHz | `:53`, `:65` | `:39-41` | HDA's "typical 48 kHz" is the board's statement |
| S/N 105 dB | "Max S/N: 105 dB" `:66` | "S/N, DR: 105 dB, THD+N: 90 dB, (Gain = 0 dB)" `:24` | AK's condition is gain 0 dB (96 dB at +18 dB, `:25`); "Max" fits |
| MIC gain | "+30 dB to 0 dB, 3 dB step" `:67` | same `:21` | |
| I2C 400 kHz | `:63` | `:47` | |
| VAD | `:51` | `:14`, `:32` | |
| Temperature | -40 to +85 °C `:70` | −40 ~ +85 °C `:6547`, `:819` | AK `:48` reads "Ta = 40 to 85°C": the capture lost the minus; the table rows carry it |
| MIC pull-up / power | `:55` | 2.8 / 2.5 / 1.8 V / direct `:22` | |
| PDN | "L: Power-down, H: Power-Up" `:92-93` | `:447-448`, `:771` | |
| SDTO2 on header +5 | `:86` | TDMIN by default, SDTO2 when SDTO2E = 1 `:320-325`, `:4751-4753` | HDA is silent on SDTO2E (Q-006's matter); incompleteness, not a wrong value |
| "Supports ultrasonic recording" | `:52` | no "ultrasonic" in the capture; 192 kHz fs | the guide's inference from fs; not a conflict |

**Existing E-rows linked** (re-located by `grep -n '^## E-'` 2026-11-27): E-038 (`CONFIRMED`, SOURCE-ERRATA.md:1305)
on pairs 2, 3; E-045 (`CONFIRMED`, :1483) on pairs 4, 31.

**Negative control.** The head maps E-038 (also 7) and E-045 to topic 7; both are found again: E-038 on pair 2 (its
own sides) and pair 3 (DS as a further side); E-045 on pair 31 (its own sides) and pair 4 (SD as a further side).

## Ruling on the HD-Audio Vpp item (the «#493»/«#520» observation, AUD:240-241)

`HDA:124` *"Vpp output: 2 V or 3 V configurable"* against `HDA:149-152` (the same guide) *"990 ohms, 3.3V peak /
600 ohms, 2.0V peak / 123.75 ohms, 3.3V peak / 75 ohms, 2.0V peak"*, the sheet's table (AUD:188, READ), HM:835,
DS:1116-1119 and V55:4792-4801.

**AGREE with a note; not filed.** The key-specification line gives the two output levels to one figure, "2 V or 3
V", where the table gives 2.0 V and 3.3 V; both members of the line are at the same one-figure precision, and 3.3 V
to one figure is 3 V. "Vpp" against "peak" is not a second disagreement: each DAC mode is stated as a level from
ground up to its peak (V55 "3.3V peak", HM/DS "3.3 V"), so the widest unloaded swing is the peak value. The board
is AC-coupled (C201-C204 in series with each channel, AUD:192, UNCONFIRMED), which changes the DC level and not the
swing. **Not established, and not claimed:** the swing into a load (the guide's 31 Ω headphone example, HDA:154-159,
divides it); no document states a loaded Vpp. **Counter-reading for the arbiter:** if "3 V" is taken as a value
rather than a rounding, it is a kind (i) entry (the guide against its own p.5 table), with HM/DS/V55 as (ii)
secondaries; no served code changes either way (the KB serves both lines, `hardware/addon-hd-audio.yaml:127-130`,
`:143`, and an agent chooses a DAC mode, not a voltage). Same treatment, inside the guide: "18-990 ohm" (`:15`)
and "18 to 990 ohms" (`:113`) against "18.75 ohms" (`:125`) — 75 Ω ÷ 4 truncated, different precision.

## Proposed entries (placeholder IDs; the arbiter allocates)

### NEW-1 — the SINC filters' settling: the Silicon Doc says SINC2 filtering becomes accurate "starting on the **third sample**" and SINC3 "on the **fifth sample**"; the Hardware Manual says "the **second period**" and "the **third period**" · proposed `CONFIRMED` · kind (ii)

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | SMART PIN MODES, `%11000 / %11001 = ADC sample/filter/capture`, *About SINC2 and SINC3 filtering* | *"SINC2 filtering is best for DC measurements, where precision is important. Practical measurements of 14-bit resolution can be made every 8,192 clocks using SINC2 filtering. After starting SINC2 filtering, the filter will become accurate starting on the third sample."* · *"After starting SINC3 filtering, the filter will become accurate starting on the fifth sample."* | `sources/silicon-doc/silicon-doc-text.txt:4394`, `:4396` |
| Against | **P2 Hardware Manual**, 2022-11-01 | Smart Modes, *ADC Sample/Filter/Capture*, *About SINC2 and SINC3 filtering* (Heading 4) | *"…Practical measurements of 14-bit resolution can be made every 8,192 clocks using SINC2 filtering. After starting SINC2 filtering, the filter will become accurate starting on the second period."* · *"After starting SINC3 filtering, the filter will become accurate starting on the third period."* | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:1303`, `:1304` |
| Context | both | the SINC2 / SINC3 filtering loops | the sample is `RDPIN` minus the previous accumulator (`SUB x,diff` / `ADD diff,x`; SINC3 twice) | `silicon-doc-text.txt:4445-4452`, `:4474-4483`; HM `:1356-1370`, `:1395-1413` |

**OUR FINDING (proposed).** The two paragraphs are otherwise word for word the same, and they give different
counts for the first accurate result after the filter starts: SINC2 third against second, SINC3 fifth against
third. Not established: whether "sample" (Silicon Doc) and "period" (Hardware Manual) count from the same origin
(for example, whether the first period yields a sample); if they do not, the two could describe the same chip.
Which count is right is a bench result: GAP-NEW-1. The Silicon Doc's DOCX carries edits to 2024-12-16 (`:1704`),
later than the manual, but which wording is the later one for this sentence is not known.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: one count in one document, or the counting
origin stated. Erratum.

**Evidence tier:** the two documents read directly; no bench. · **Reached our KB?** **Serves both, names the
difference, no E-row:** `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml:220` (and its source lines
`:204-205`), `smart-pin-11001-adc-external-clock.yaml:169`, `application-notes/p2an003-dac-analog-signal-generation.yaml:107`,
`:130` — each leads with the Silicon Doc's count and adds *"Parallax's documents also give the second period"*.
Class search: `grep -rn -i -E "third sample|second period|fifth sample|third period|accurate starting"
deliverables/ai/P2 --include=*.yaml`. No served correction proposed: adding the E-row is a pointer, and an agent
already discards the larger count.

### NEW-2 — the Hardware Manual's PWM-dither section says the mode "Overrides **MP[7:0]**"; every sibling line, its own Table 23 and the Silicon Doc say **M[7:0]** · proposed `CONFIRMED` · kind (i)

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Hardware Manual**, 2022-11-01 | Smart Modes, *DAC 16-Bit With PWM dither (%00011 and DAC_MODE)* (Heading 3) | *"Overrides MP[7:0] to feed the pin's 8-bit DAC with PWM-dithered data on every clock. M[12:10] must be set to %101 to configure the low-level pin for DAC output."* | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:1091` (also the earlier capture `p2-hardware-manual-text.txt:1090`) |
| Against (same document) | same | *DAC Noise* and *DAC 16-Bit With Noise Dither*; Table 23 | *"Overrides M[7:0] to feed the pin's 8-bit DAC…"* (twice) · *"OUT enables DAC in DAC_MODE, M[7:0] overridden"* | `:1075`, `:1081`; `:906` |
| Against | **Propeller 2 Documentation**, v35 | SMART PIN MODES, `%00011 and DAC_MODE` | *"This mode overrides M.[7..0] to feed the pin's 8-bit DAC with PWM-dithered data on every clock."* | `sources/silicon-doc/silicon-doc-text.txt:3951` |

**OUR FINDING (proposed).** There is no `MP` field in the WRPIN word (`%AAAA_BBBB_FFF_MMMMMMMMMMMMM_TT_SSSSS_0`,
HM:786); the mode overrides M[7:0], the DAC level, as the sibling modes say. A slip of one letter.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** the document against itself, and the Silicon Doc. · **Reached our KB?** **Never carried**
(`grep -rn -F "MP[7:0]" deliverables/ai/P2` finds nothing). Not checked against the .docx itself; both HM captures
carry it.

### Additions proposed to existing rows (no new ID)

- **E-038** — the P2 Datasheet, 2022/11/01, p.25 *(T) Pin DIR/OUT Control*, is a further Against side with the
  Hardware Manual's wording: *"for DAC smart pin modes (%SSSSS = %00001..%00011) · 0x OUT enables DAC in DAC_MODE,
  M[7:0] overridden · 1x OTHER enables DAC in DAC_MODE, M[7:0] overridden"* (`p2-datasheet/p2-datasheet-text.txt:1182-1184`).
  Locators move to the current capture: HM Table 23 `p2-hardware-manual-text-2026-11-27.txt:905-907` (E-038 cites
  `p2-hardware-manual-text.txt:904-906`), the mode sections `:1087`, `:1097` (cites `:1086`, `:1096`).
- **E-045** — the Silicon Doc carries the Datasheet's line word for word, a further Against side:
  *"8-bit, 120-ohm (3ns) and 1k-ohm DACs with 16-bit oversampling, noise, and high/low digital modes"*
  (`silicon-doc/silicon-doc-text.txt:199`, OVERVIEW, *Each smart I/O pin has the following functions*).

### Routed (not a topic-7 entry)

The `%TT = 00` DAC_MODE row, routed to topic 6a by the topics 1-5 merge: SD:3790 *"00 = OUT enables ADC, M.[7..0]
sets DAC level"* against HM:898 and DS:1175 *"00 DIR enables DAC, M[7:0] sets DAC level"*. Read on topic 7 as
**compatible**: SD's row sits under the heading *"DIR enables output"* (SD:3784), so it states both enables; HM and DS
state the DAC one in the row and the ADC one in their own pin-mode table (DAC = DIR, ADC = OUT, footnote 3 *"if OUT
bit = 1"*, HM:835, 837, 869-870; DS:1116-1119, 1129, 1138-1140), as V55 does (*"DIR enables output, OUT enables
ADC"*, V55:4789). The rows omit different halves; no value is wrong. Pairs 2, 3 and 22 do not carry it. If topic 6a
files it, the arbiter adds it to those pairs.

## Proposed corrections entries

None. NEW-1 is served with both counts (pointer only); NEW-2 never reached the KB; the E-038 and E-045 additions add
sides, not served content; the Vpp item is not filed and the KB serves the guide's own lines.

## Gaps (no document settles the fact)

### GAP-NEW-1 — after starting SINC2 or SINC3 filtering, which result is the first accurate one?

**Question.** NEW-1: SINC2 third sample or second period; SINC3 fifth sample or third period. **Bench route** (free
pins P0-P7, no jumper): one pin in `P_ADC_GIO | P_ADC`, a second arm in `P_ADC_VIO | P_ADC` (fixed internal inputs);
`WXPIN #%01_0111` (SINC2 filtering, 128 clocks) and, separately, `#%10_0111` (SINC3); `DIRH`, then record the first
eight computed samples (the documents' own difference loops, SD:4445-4452, 4474-4483) over 20 restarts each. The
first sample index that lands within ±1 LSB of the settled value, every restart, is the answer; a control arm reads
the same input after 20 periods. Record whether the first `RDPIN` after `DIRH` already holds a period's sum.

### GAP-NEW-2 — the ADC's input span at each gain (1x, 3.16x, 10x, 31.6x, 100x)

**Question.** The documents name five gains (SD:200 "5 ranges"; HM:834; DS:1111-1115; V55:4773-4785) and one
example of the 1x range (*"a function generator drives a 0-3.3V … sine wave into the ADC input pin"*, SD:1696,
with `%100011` = 1x, SD:1681); none states the input span or its centre at the other gains. `grep -n -i -E
"ADC.{0,40}(range|gain|input span|full.scale)" engineering/ingestion/KNOWLEDGE-GAPS.md` finds no row. **Bench
route** (jumper P0→P1): P0 a DAC pin (`P_DAC_990R_3V`, 8-bit levels stepped $00..$FF), P1 at each gain in `P_ADC`
SINC2 sampling at 14 bits; the span is where the reading stops changing at each end. Note that P1's input loads
the 990 Ω source; a control run at 1x against SD:1696 bounds that.

## Observed, not a pair result (for the arbiter; not filed, unexplained)

- **"5 ranges, 2 sources" against Rev C.** SD:200 and DS:110 give the ADC *"5 ranges, 2 sources, and VIO/GIO
  calibration"*; SD's 2020-02-24 note says Rev C's `%100010_OHHHLLL` *"no longer connects the ADC to the adjacent
  pin, but floats the ADC input"* (SD:115), and the current pin-mode tables have one pin source (HM:834, DS:1108-1115,
  V55:4762-4785). If the second source was the adjacent pin, the feature line predates Rev C; no document says what
  the two sources are. Served as a quotation (`architecture/smart_pins.yaml:50`, `:542`;
  `pin-power-domains.yaml:39-40`; `concepts/streamer_smartpin_control.yaml:237`); no code depends on it.
- **The Hardware Manual's `$FF00` clip.** HM:1086 and :1096 *"Y[15:0] values larger than $FF00 are invalid and will
  be clipped down to $FF00"*; the Silicon Doc's two dither sections (SD:3932-3963) and the Datasheet do not state
  it. One document adding a limit is not a conflict; recorded so topic 6a sees it.
