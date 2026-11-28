# Topic 6 — smart-pin modes and their registers: pair results (task «#503», topic 6, sub-topics 6a and 6b)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, topic 6 split into
**6a** (k = 7, **21 pairs**) and **6b** (k = 16, **120 pairs**); **141 pair rows** below.
Passages: `python3 engineering/tools/validation/sweep-topic-matrix.py --formal-set --sections show --show 6`;
membership: `python3 engineering/tools/validation/sweep-topic-matrix.py --formal-set --sections splits`.
Each document's passages were read once, at and around the hit lines, into the fact tables; every pair was
compared from the tables. Line numbers are `grep -n` numbering of the current captures. `^{…}` marks and the
Datasheet's merged footnote digits (its mode table prints `001101` for `00110` + footnote 1, `111001` for
`11100` + footnote 1; `p2-datasheet-text.txt:1312-1371`, footnote `:1374-1375`) are footnotes, never values.

**Capture keys** (all under `engineering/ingestion/sources/`):

| Key | Document @ edition | Capture |
|---|---|---|
| SD | Propeller 2 Documentation v35 (Rev B/C silicon) | `silicon-doc/silicon-doc-text.txt` |
| V55 | Spin2 Documentation v55 | `spin2-v55/spin2-v55-text-2026-11-27.txt` |
| HM | P2 Hardware Manual, 2022-11-01 (the repaired capture) | `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` |
| DS | P2 Datasheet, 2022/11/01 | `p2-datasheet/p2-datasheet-text.txt` |
| SPEC | P2 Spec Sheet, 10/13/2021 | `p2-spec-sheet/p2-spec-sheet-text.txt` |
| PASM2 | PASM2 Manual, 2022-11-01 | `pasm2-manual/pasm2-manual-text-2026-11-27.txt` |
| CSV | P2 Instructions v35 Rev B/C | `p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` (physical lines) |
| ROM | ROM Booter v33_01j listing (incl. TAQOZ) | `rom-booter/rom_booter_v33_01j.lst` |
| EVAL | #64000 Eval Board Rev C guide v2.0 29/6/2020 | `p2-eval-board/p2-eval-board-text.txt` |
| EC | P2 Edge Module #P2-EC v3.0 6/3/2022 | `edge-standard-module/edge-standard-module-text.txt` |
| EC32 | P2 Edge Module #P2-EC32MB v2.0 | `edge-32mb-module/edge-32mb-module-narrative.txt` |
| BB | P2 Edge Module Breadboard #64020 v1.2 01/07/2021 | `edge-module-breadboard/edge-module-breadboard-narrative.txt` |
| ADDON | P2 Eval Add-on Boards #64006 series v2.0 1/12/2021 | `p2-eval-add-on-boards/p2-eval-add-on-boards-text.txt` |
| UMD | Universal Motor Driver #64010 v2.0 5/5/2022 | `p2-universal-motor-driver/p2-universal-motor-driver-text.txt` |
| RTC | P2 RTC Add-on #64013 v1.0 11/29/2022 | `P2-RTC-Add-on/P2-RTC-Add-on-text.txt` |
| HDA | P2 HD Audio Add-on Set #64014 v1.0 10/26/2022 | `P2-HD-Audio-Add-on/P2-HD-Audio-Add-on-text.txt` + `P2-HD-Audio-Add-on-complete-extraction-audit.md` (the #64014 Rev A schematic zone tables) |

**Marginal cells read first.** SPEC's three 6b hit lines (`SPEC:16`, `:51`, `:52`) and the rest of its
one page (`SPEC:12-57`, read whole). RTC's one line (`RTC:76`, with `:72-77`): *"…set the P2 Smartpin (or
equivalent) input mode to 150 k-ohm pull-up."* — the passage E-004 (`RESOLVED`, SOURCE-ERRATA.md:347) cites.

---

## 6a — mode encodings, registers and configuration (k = 7: SD, V55, HM, DS, PASM2, CSV, ROM)

### Fact table (6a)

| Fact | SD | V55 | HM | DS | PASM2 | CSV | ROM |
|---|---|---|---|---|---|---|---|
| WRPIN D layout | `%AAAA_BBBB_FFF_MMMMMMMMMMMMM_TT_SSSSS_0` (`:3731`) | table 99 values in the same layout (`:4640-5041`) | same (`:786`), A = "PIN", B = "ADJ" selector (`:787-788`) | same (`:1052-1058`) | — | — | `%AAAA_BBBB_FFF_PPPPPPPPPPPPP_TT_MMMMM_0` (`:2718`; letters differ, fields the same) |
| %AAAA/%BBBB selectors | 0xxx true / 1xxx inverted; x000 this pin, x001-x011 +1..+3, x100 OUT bit, x101-x111 −3..−1 (`:3733-3755`) | P_TRUE/INVERT, P_LOCAL, P_PLUS1..3, P_OUTBIT, P_MINUS3..1 at the same codes (`:4638-4705`) | same table (`:796-806`) | same (`:1062-1074`) | P_ names only (`:6374-6494`) | — | `mths` A = %0110 (−2), `mtne` %1111 (inverted −1), `mtpe` %0111 (−1) (`:438-440`), comments agree |
| %FFF logic/filter | 000…111, filt0..3 (`:3757-3767`) | P_PASS/AND/OR/XOR/FILT0..3_AB (`:4706-4731`) | same (`:812-824`) | same (`:1079-1088`) | names | — | — |
| %TT, smart pin off, non-DAC | DIR enables output; 0x OUT, 1x OTHER (`:3782-3788`) | P_TT_00..11 (`:4916-4929`) | same (`:892-896`) | same (`:1169-1173`) | names | — | — |
| %TT, smart pin off, DAC_MODE **00** | *"00 = OUT enables ADC, M.[7..0] sets DAC level"* (`:3790`) | DAC output modes header *"DIR enables output, OUT enables ADC"* (`:4788-4789`) | *"00 \| DIR enables DAC, M[7:0] sets DAC level"* (`:898`) | *"00 DIR enables DAC, M[7:0] sets DAC level"* (`:1175`) | — | — | — |
| %TT, DAC_MODE 01/10/11 | 01 OUT enables ADC, M[3:0] cog DAC channel; 10 OUT drives BIT_DAC; 11 OTHER (`:3791-3793`) | P_CHANNEL = %01 "Enable DAC channel in non-smart pin DAC mode", P_BITDAC = %10 (`:4933-4938`) | same (`:899-901`) | same (`:1176-1178`) | names | — | — |
| %TT, smart modes | x0 output disabled / x1 enabled, regardless of DIR (`:3795-3797`) | P_OE = %01 "Enable output in smart pin mode, regardless of DIR" (`:4930-4932`) | same (`:902-904`) | same (`:1179-1181`) | names | — | `_txmode` `%…_01_11110_0` "output enabled", `_rxmode` `_00_11111_0` (`:822-823`) |
| %TT, DAC smart modes `%00001..%00011` | **0x OUT enables ADC**, 1x OTHER enables ADC (`:3799-3801`) | — | **0x OUT enables DAC**, 1x OTHER enables DAC (`:905-907`) | **0x OUT enables DAC**, 1x OTHER enables DAC (`:1182-1184`) | — | — | — |
| Pin-mode table, DAC rows | (image only in the capture) | P_DAC_990R_3V … P_DAC_75R_2V, "ADC 1x → IN" (`:4790-4801`) | 10100..10111: DAC column `DIR`, ADC column `OUT`, footnote 3 "if OUT bit = 1" (`:835`, `:837`); legend OE/DAC "when DIR bit high", ADC "when OUT bit high", DAC-mode exceptions (`:868-873`) | same (`:1116-1119`, `:1129`, `:1134-1147`) | — | — | ADC GIO calibration `wrpin ##$00100000` (`:169`) = M `100000_…` (HM:834 "ADC, GND") |
| Smart mode list `%00000..%11111` | `:3807-3843` | P_NORMAL … P_ASYNC_RX, `%…_SSSSS_0` (`:4939-5041`) | `:1021-1061` | `:1295-1375` | 116 P_ names (`:724`, `:6374-6494`) | — | comment table `00 100*` … `01 001*` (`:2627-2639`); **TAQOZ `PWM` writes `$52`, `SAW` writes `$50`** (`:2670-2675`) |
| PWM triangle / sawtooth codes | 01000 triangle, 01001 sawtooth (`:3818-3819`) | P_PWM_TRIANGLE `_01000_`, P_PWM_SAWTOOTH `_01001_` (`:4968-4973`) | same (`:1035-1036`) | same (`:1320-1322`, footnote digit merged) | names | — | own table: `01 000* = PWM triangle`, `01 001* = PWM sawtooth` (`:2635-2636`); `$52` → %01001, `$50` → %01000 |
| Smart pin registers | mode/X/Y write-only, Z read-only (`:3708-3713`) | — | same (`:983-992`) | same (`:1242-1253`) | — | — | — |
| WRPIN…AKPIN one-liners | `:3717-3722` | methods `:2454-2461` (Spin2 layer) | `:996-1006` | `:1258-1263` | IN BRIEF `:437-443` | rows `:173-174`, `:240-243` | comment list `:5935-5940` |
| Pin ranges | S/# pin 0..63 (`:3715`); span +S[10:6], prior SETQ (`:62`) | PinField (`:2454-2459`) | pin 0..63 (`:994`) | "S[10:6]+S[5:0]..S[5:0]. Wraps within A/B pins. Prior SETQ overrides S[10:6]" (`:1694-1715`) | same text (`:5015-5039`); AKPIN Src[10:6] "(1–31)" beyond the first, wraps within 32-pin group (`:949-953`) | same text (`:240-243`); RDPIN/RQPIN S[5:0] (`:173-174`) | — |
| Encodings | RQPIN `C0I`, RDPIN `C1I` (`:5138-5139`), WRPIN/WXPIN/WYPIN (`:5206-5208`), `AKPIN = WRPIN #1` (`:5488`) | — | — | — | AKPIN `1100000 \| 01I \| 000000001` (`:947`) | same (`:173-174`, `:240-243`) | `fa8ed200` rdpin, `fa801618` rqpin, `fc0c7c3f` wrpin, `fc16d23f` wxpin, `fc26cc3e` wypin decode to the CSV fields; `_ret_ wrpin #1,pinreg` = `0c080218`, the akpin form (`:5976`, `:5998`) |
| RDPIN/RQPIN C | "flag into C"; "C will be either a mode-related flag or the MSB of the Z result" (`:3720-3727`) | RDPIN(): "Zval[31] = C flag" (Spin2 method, `:2460-2461`) | same as SD (`:1009`) | same (`:1281-1283`); "C = modal result" (`:1698-1701`) | "C = modal result" (`:5021-5024`) | "C = modal result" (`:173-174`) | — |
| Acknowledge / IN drop | WRPIN/WXPIN/WYPIN/RDPIN/AKPIN ack; two clocks for IN to drop (`:3845-3851`) | — | same (`:1010-1017`) | same (`:1285-1289`) | AKPIN lowers IN (`:942`, `:949`) | — | `waitx #1 'accommodate wypin -> rdpin latency` (`:784`) |
| Configure with DIR low | `:3854`, `:3856` | PINSTART: DIR=0, WRPIN, WXPIN, WYPIN, DIR=1 (`:2454`); PINCLEAR (`:2455`) | `:981`; sniffer exception `:1489` (E-055) | `:1234-1235` | — | — | `andn dira,#%11 'reset smart pins` (`:796`) |
| Repository mode | "When active (DIR=1), WXPIN updates the long and raises IN. During reset (DIR=0), WXPIN … ignored and IN is low." (`:3916-3918`) | `dirh #63 'must enable smart pin to update long repository` (`:3525`) | "Upon each WXPIN, IN is raised." (`:1069`) | — | — | — | — |
| USB `%11011` | `:4577-4637` (one WRPIN `:4579`, `:4593`; `WXPN` `:4587`; DP IN "goes high whenever … room", **AKPIN on the upper pin needed** `:4589`; WYPIN **bothpins** `:4595`, `:4608`; status bits `:4620-4629`) | P_USB_PAIR (`:5027-5029`) | `:1488-1523` (WRPIN each `:1489`, `:1494`; WXPIN `:1490`; DP IN "raised whenever the output buffer empties", **"No WXPIN / WYPIN instructions are used for this pin"** `:1491`; WYPIN **lowerpin** `:1494-1495`, `:1502`; status `:1505-1514`) | mode row only (`:1364-1365`) | P_USB_PAIR | — | — |
| SINC2/SINC3 settling | SINC2 "accurate starting on the **third sample**" (`:4394`); SINC3 "**fifth sample**" (`:4396`) | — | SINC2 "**second period**" (`:1303`); SINC3 "**third period**" (`:1304`) | — | — | — | — |

### Pair results (6a, 21)

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | AGREE | D layout; A/B selectors; %FFF; %TT codes (P_OE, P_CHANNEL, P_BITDAC); mode list; DIR-low start | SD:3731-3843, 3854 · V55:4638-5041, 2454 | — | V55's RDPIN()/RQPIN() put C in Zval[31] (V55:2460-2461): the Spin2 method's return, not the instruction's (SD:3720), so not set against it. V55's "count highs" labels for `%10100`/`%10110` (V55:5006-5014) against SD's "count states" (SD:3830, 3832): wording. V55's sysclock/1 async example is a 6b fact (NEW-4). |
| 2 | SD–HM | CONFLICT | (a) USB status bits; (b) DAC smart-mode %TT rows; (c) USB first write after DIRH; (d) live WRPIN to sniffer; (e) USB one WRPIN vs each pin; (f) `WXPN`; (g) acknowledging the USB upper pin; (h) SINC2/SINC3 settling | (a) SD:4623, 4626-4629 · HM:1508, 1511-1514 · (b) SD:3799-3801 · HM:905-907 · (c) SD:4589, 4595 · HM:1491, 1502 · (d) SD:3854, 3856 · HM:1489 · (e) SD:4579, 4593 · HM:1489, 1494 · (f) SD:4587 · HM:1490 · (g) SD:4589, 4595, 4608 · HM:1491, 1494-1495, 1502, 1010 · (h) SD:4394, 4396 · HM:1303, 1304 | E-037 (`CONFIRMED`, :1280); E-038 (`CONFIRMED`, :1305); E-053 (`CONFIRMED`, :1678); E-055 (`CONFIRMED`, :1723); E-062 (`CONFIRMED`, :1887); E-054 (`CONFIRMED`, :1702, kind (i), HM the agreeing side); NEW-1; NEW-3 | **The handed-in %TT = 00 row is AGREE, not a conflict** (ruling below). Agree on the D layout, selectors, %FFF, mode table, registers, one-liners, ack and IN-drop timing, SCOPE pipe, SETSCP. Repository: HM:1069 omits SD:3918's reset condition — precision (HM's own DIR-low rule HM:981 covers reset). NCO: HM:1120 omits "even during reset" (SD:4006), HM:1124 "Z" for SD:4014 "Z[15:0]" — precision. HM:1086/1096 "Y[15:0] values larger than $FF00 … clipped": HM only. E-037/E-038 locators move to this capture (see additions). The two byte-toggle examples (SD:4634-4637, HM:1517-1523) differ in code and were not compared for correctness. |
| 3 | SD–DS | CONFLICT | DAC smart-mode %TT rows | SD:3799-3801 · DS:1182-1184 | E-038 (`CONFIRMED`, :1305) — DS a further side with HM | DS is not among E-038's sides; it prints the Hardware Manual's "OUT enables DAC". Agree on D layout, selectors, %FFF, %TT=00 (as row 2), mode table, registers, one-liners, ack, the DIR-low rule (DS:1234). |
| 4 | SD–PASM2 | AGREE | instruction one-liners; spans; AKPIN | SD:3717-3722, 62, 5488 · PASM2:437-443, 938-953, 5014-5039 | — | PASM2's "SETDACS Set smart pin digital to analog converters" (PASM2:443) names the cog DAC channels loosely (SD:1414, 3791): wording. |
| 5 | SD–CSV | AGREE | encodings; AKPIN alias; spans | SD:5138-5139, 5206-5208, 5488, 62 · CSV:173-174, 240-243 | — | |
| 6 | SD–ROM | CONFLICT | PWM triangle/sawtooth mode codes in the TAQOZ `PWM`/`SAW` words | SD:3818-3819 · ROM:2635-2636, 2670-2675 | NEW-2 | Agree: selectors (ROM:438-440), async modes and %TT (ROM:512-514, 822-823), AKPIN = WRPIN #1 (SD:5488 · ROM:5976), encodings, comment one-liners (ROM:5935-5940), DIR-low reset (ROM:796). |
| 7 | V55–HM | AGREE | symbol values against HM's tables; DIR-low start | V55:4638-5041, 2454 · HM:786-910, 1021-1058, 981 | — | V55:3525 (repository needs DIR high) and HM:1069: precision. |
| 8 | V55–DS | AGREE | as row 7 | V55:4638-5041 · DS:1052-1187, 1295-1375 | — | |
| 9 | V55–PASM2 | AGREE | the 116 P_ symbols | V55:4631-5041 (116 unique names) · PASM2:724, 6374-6494 (116) | — | Count: `grep -oE "\bP_[A-Z0-9_]+"` over V55:4631-5041, unique, 116; PASM2 states 116; HM's reserved list carries the same 116 (HM:1848). |
| 10 | V55–CSV | AGREE | instruction semantics (ack / no ack) | V55:2456-2461 · CSV:173-174, 240-243 | — | Thin. |
| 11 | V55–ROM | CONFLICT | PWM triangle/sawtooth codes | V55:4968-4973 · ROM:2670-2675 | NEW-2 | Agree on the async tx/rx codes and %TT=01 (V55:5036-5041, 4930 · ROM:512-514). |
| 12 | HM–DS | AGREE | D layout; selectors; %FFF; pin-mode table; %TT table incl. the DAC rows; mode table; registers; one-liners | HM:786-910, 1021-1061 · DS:1052-1187, 1295-1375 | — | Same tables, word for word; they agree with each other on E-038's "OUT enables DAC". |
| 13 | HM–PASM2 | AGREE | one-liners; P_ names | HM:996-1006, 1848 · PASM2:437-443, 6374-6494 | — | |
| 14 | HM–CSV | AGREE | one-liners | HM:996-1006 · CSV:173-174, 240-243 | — | |
| 15 | HM–ROM | CONFLICT | PWM triangle/sawtooth codes | HM:1035-1036 · ROM:2670-2675 | NEW-2 | Agree: ADC GND calibration mode (HM:834 · ROM:169), float-high drive `HHH=111` (HM:862 · ROM:437), selectors. |
| 16 | DS–PASM2 | AGREE | instruction table rows | DS:1694-1715 · PASM2:5014-5039 | — | Same text. |
| 17 | DS–CSV | AGREE | instruction table rows | DS:1694-1715 · CSV:173-174, 240-243 | — | |
| 18 | DS–ROM | CONFLICT | PWM triangle/sawtooth codes | DS:1320-1322 · ROM:2670-2675 | NEW-2 | DS prints `010001` / `010011`: `01000` / `01001` plus footnote 1 (DS:1374-1375). |
| 19 | PASM2–CSV | AGREE | AKPIN encoding and range text | PASM2:947, 5015-5039 · CSV:240-243 | — | |
| 20 | PASM2–ROM | AGREE | AKPIN encoding | PASM2:947 · ROM:5976, 5998 | — | PASM2 gives no mode values, so NEW-2 does not reach this pair. |
| 21 | CSV–ROM | AGREE | encodings of RDPIN/RQPIN/WRPIN/WXPIN/WYPIN/AKPIN | CSV:173-174, 240-243 · ROM:378, 5970, 512, 395, 782, 5998 | — | Decoded by hand from the listed opcodes. |

**Count 6a.** 21 rows = the matrix's 21. AGREE 15 · CONFLICT 6 · SILENT 0 · UNDECIDED 0.
CONFLICT rows: 2, 3, 6, 11, 15, 18.

### Ruling on the handed-in `%TT = 00` DAC_MODE row (SD:3790 against HM:898)

**No conflict, and not E-038's slip.** The two rows name different signals enabling different circuits:
SD *"00 = OUT enables ADC, M.[7..0] sets DAC level"* (`silicon-doc-text.txt:3790`), HM *"00 | DIR enables DAC,
M[7:0] sets DAC level"* (`p2-hardware-manual-text-2026-11-27.txt:898`; the Datasheet the same,
`p2-datasheet-text.txt:1175`). Each is a half of one behaviour that every document's own pin-mode material states
whole: the DAC rows of the pin-mode table give the DAC column `DIR` and the ADC column `OUT` with footnote 3 *"if
OUT bit = 1"* (HM:835, :837; DS:1116-1119, :1129), the legends say *"DAC = … enable (when DIR bit high)"* and *"ADC
= … enable (fixed, or when OUT bit high)"* (HM:869-870; DS:1138-1140), SD heads the block *"DIR enables output"*
(SD:3784), and Spin2 v55 heads its DAC output modes *"DIR enables output, OUT enables ADC"* (V55:4789). E-038's
slip is the same enable (OUT) said to enable the ADC in one document and the DAC in the other, in the smart-mode
rows; here the enables differ and both readings hold by both documents' own tables. Recorded as AGREE with a note
on SD–HM (6a row 2) and SD–DS (row 3). Proposed: one context line on E-038 so the row is not re-filed (additions).

---

## 6b — smart-pin capabilities named in overviews and feature lists (k = 16)

Documents: SD, V55, HM, DS, PASM2, CSV, ROM (the 6a seven) plus SPEC, EVAL, EC, EC32, BB, ADDON, UMD, RTC, HDA.
A board's own wiring is not a chip fact: the UMD's PWM lines are its own inputs (`UMD:90` *"Communication
Interface: 3.3V TTL, PWM"*, `:348`, `:493-521`, `:579-646`), and the board LDO lines (`EVAL:561`, `EC:63`,
`:131`, `EC32:91`, `:171`, `BB:141`) are board power.

### Fact table (6b)

| Fact | Where stated (verbatim where it decides a pair) |
|---|---|
| Every pin a smart pin; 64 | SD:20 *"(8 cogs, 512KB hub, 64 smart pins)"*, SD:237 `P0-63 \| I/O \| 0 to 3.3 \| Smart pins`; HM:244; DS:107 *"64 Smart I/O pins, each with:"*, DS:294; SPEC:13, :15, :32; EVAL:84; EC:20-21, :76; EC32:24-25, :116; BB:243 (P0–P63 named). ROM:125 / :130 *"64 smart pins"* / *"12 smart pins"* are FPGA build comments (Prop123/BeMicro), not silicon: no pair set against them. |
| Capability list (feature lists) | SD:197-213 and DS:107-129, word for word: DACs *"8-bit, 120-ohm (3ns) and 1k-ohm"*, delta-sigma ADC, SINC2/SINC3, oscilloscope, logic/Schmitt/comparators, filtering, relative pins −3..+3, **drive modes "for high and low output: logic / 1.5 k / 15 k / 150 k / 1 mA / 100 µA / 10 µA / float"** (SD:206, DS:117), clock/transition/NCO, *"Triangle/sawtooth/SMPS PWM"*, quadrature, *"16 different 32-bit measurements"*, USB FS/LS, **sync serial "up to clock/2"**, **async serial "up to clock/3 baud rate"** (SD:213, DS:129); DS adds *"Externally powered in blocks of 4"* (DS:116). SPEC:30-53: ADC 64 x 14-bit; modes Delta-Sigma, SINC1/2/3, Scope; comparator; **`DAC: 64 x 16-bit, 3 ns 75 ohm`** (SPEC:38); digital input filter; **`Drive modes: 1.5k, 15k, 150k, 1mA, 100µA, 10µA`** (SPEC:44); `PWM: Triangle, Sawtooth, SMPS` (:51); Quadrature Decoder (:52); USB 12 Mbps (:53). Boards: *"ADC, DAC, PWM, USB, SERIAL, Waveform generation, SMPS, Comparator, SCHMITT and LOGIC modes"* (EVAL:834-836; EC:21-23, :324-325; EC32:25-27, :419-421; BB:244-246). ADDON:74 *"Use PWM for brightness control."* (and :76, :78, :80, :120, :128). |
| Named in symbol / instruction lists | V55 table 99 names every mode (V55:4939-5041), the DAC modes (`:4788-4801`), drive strengths (`:4858-4915`, e.g. `P_HIGH_150K` *"Drive high 150kΩ"* `:4872-4874`); PASM2 116 names (`:724`) and IN BRIEF (`:437-443`); HM mode TOC (`:98-135`) and table (`:1021-1058`); CSV SETDACS *"DAC3 = D[31:24] … DAC0 = D[7:0]"*, SETSCP *"four-channel oscilloscope … input pin base to D[5:2]"*, GETSCP (`CSV:287`, `:424-425`); ROM *"Serial Routines (uses SmartPins)"* (`:1736`), TAQOZ SMARTPIN NCO/PWM words (`:2627-2690`, `:6593-6614`). |
| Number of smart functions | HM:979, DS:1222 *"one of 34 different autonomous functions"* (34 = 3 repository + 3 DAC + 28 modes, SD:3807-3841 by count); SPEC:15-16 *"independently able to execute hundreds of autonomous analog and digital functions"*. |
| DAC output options | V55:4790-4801, HM:835, DS:1116-1119: 990 Ω 3.3 V, 600 Ω 2.0 V, 123.75 Ω 3.3 V, 75 Ω 2.0 V. HDA:112 *"Designed to leverage the Parallax P2 Microcontroller Smart Pin DAC modes"*, HDA:148-152 *"Each P2 SmartPin can output with these options: 990 ohms, 3.3V peak · 600 ohms, 2.0V peak · 123.75 ohms, 3.3V peak · 75 ohms, 2.0V peak"*; the #64014 sheet's impedance crop, modes 00..11 (`P2-HD-Audio-Add-on-complete-extraction-audit.md:188`, mode-bit labels UNCONFIRMED `:191`). SD:199 names two (120-ohm, 1k-ohm). SPEC:38 `3 ns 75 ohm`. |
| Async serial top rate | SD:213, DS:129 *"up to clock/3 baud rate"*; V55:3697 *"the P2 is generating 8-N-1 serial at 333 Mbaud using a smart pin"*, V55:3704 `_clkfreq = 333_333_333`, V55:3723-3724 `wrpin #%01_11110_0,#txpin 'set async tx mode for txpin` · `wxpin ##1<<16+8-1,#txpin 'set baud=sysclock/1 and size=8`. |
| Smart-pin "input mode … pull-up" | RTC:76-77 (E-004's claim). Against: V55:4873-4874 `P_HIGH_150K` *"Drive high 150kΩ"*; DS:1144 *"DIR = direction bit; 0: input (float), 1: output (drive)"* (E-004's sides); also SD:206 and DS:117 (drive modes *"for high and low output"*), HM:862 (`HHH / LLL \| Drive` … `150 kΩ`), HM:872 (the DIR legend), SPEC:44 (`Drive modes: … 150k …`). |
| Pin power groups | SD:235-236 `VIO_{x}_{y}` / `GIO_{x}_{y}` *"Power for smart pins {x} through {y}"*; HM:245, DS:296 *"Power for smart pins in groups of 4"*; EVAL:565 *"grouped such that each 4 I/O's have a dedicated voltage supply connection"*. Board LDOs per 8 pins (BB:141, EC:131) are the board layer, not set against the chip's 4-pin supply groups. |
| PRNG to every pin | SD:187, :2859; DS:96-97; HM:520 (Xoroshiro128**). |

### Pair results (6b, 120)

Order: 1 SD · 2 V55 · 3 HM · 4 DS · 5 SPEC · 6 PASM2 · 7 CSV · 8 ROM · 9 EVAL · 10 EC · 11 EC32 · 12 BB · 13 ADDON ·
14 UMD · 15 RTC · 16 HDA. "List" = the capability names in the fact table.

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | CONFLICT | async serial top rate | SD:213 · V55:3697, 3704, 3723-3724 | NEW-4 | Agree on every mode named (SD:197-212 · V55:4939-5041) and the DAC options (SD:199 names two of V55's four, precision). |
| 2 | SD–HM | AGREE | 64 smart pins; mode names; PRNG; power groups | SD:20, 237, 2859, 235 · HM:244, 1021-1058, 520, 245 | — | HM has no feature list; HM's 34 matches SD's table by count. SD's `VIO_{x}_{y}` and HM's "groups of 4": precision. |
| 3 | SD–DS | AGREE | feature lists | SD:197-213 · DS:107-129 | — | Word for word; DS adds "blocks of 4" (DS:116). |
| 4 | SD–SPEC | CONFLICT | the DAC's 3 ns impedance | SD:199 · SPEC:38 | E-045 (`CONFIRMED`, :1483) — SD a further side | SD:199 is DS:109's sentence (E-045's Against). Agree: 64 pins, PWM tri/saw/SMPS, quadrature, USB (SPEC 12 Mbps = SD's full speed, SD:4577; precision), comparators, filter, drive list. SPEC's "SINC1" names no mode the others name: noted, not filed (topic 7). |
| 5 | SD–PASM2 | AGREE | mode names | SD:197-213 · PASM2:437-443, 6374-6494 | — | |
| 6 | SD–CSV | AGREE | SETDACS four channels; SCOPE four-pin block | SD:1414, 4555-4557, 59 · CSV:287, 424-425 | — | |
| 7 | SD–ROM | AGREE | serial, NCO, PWM named | SD:207-213 · ROM:1736, 2627-2690 | — | NEW-2 (the TAQOZ codes) is a 6a fact; not counted again here. |
| 8 | SD–EVAL | AGREE | 64; list | SD:20, 197-213 · EVAL:84, 834-836 | — | |
| 9 | SD–EC | AGREE | 64; list | SD:20, 197-213 · EC:20-23, 76 | — | |
| 10 | SD–EC32 | AGREE | 64; list | SD:20, 197-213 · EC32:24-27, 116 | — | |
| 11 | SD–BB | AGREE | list | SD:197-213 · BB:243-246 | — | |
| 12 | SD–ADDON | AGREE | PWM | SD:208 · ADDON:74 | — | |
| 13 | SD–UMD | SILENT | — | — | — | UMD states only its own PWM inputs. |
| 14 | SD–RTC | CONFLICT | what the 150k setting is and when it acts | SD:206 · RTC:76-77 | E-004 (`RESOLVED`, :347) — SD a further side | E-004 is topic 13's entry (pull-ups); its RTC line is reached here by "Smartpin". |
| 15 | SD–HDA | AGREE | smart-pin DAC modes | SD:199 · HDA:112, 148-152 | — | SD's 120-ohm / 1k-ohm against HDA's 123.75 / 990 (with 600 and 75 at 2.0 V): precision. |
| 16 | V55–HM | AGREE | mode names; DAC options | V55:4939-5041, 4790-4801 · HM:1021-1058, 835 | — | |
| 17 | V55–DS | CONFLICT | async serial top rate | V55:3697, 3704, 3723-3724 · DS:129 | NEW-4 | Agree on the DAC options (DS:1116-1119) and every mode named. |
| 18 | V55–SPEC | AGREE | PWM, quadrature, USB, ADC scope, DAC 75 Ω, drive 150k | V55:4968-4979, 5025-5029, 4800-4801, 4872-4874 · SPEC:51-53, 31, 38, 44 | — | V55 gives no DAC time, so E-045 does not reach this pair. |
| 19 | V55–PASM2 | AGREE | mode names | V55:4939-5041 · PASM2:6374-6494 | — | |
| 20 | V55–CSV | AGREE | DAC and scope named | V55:4948-4955, 5025 · CSV:287, 424-425 | — | Thin. |
| 21 | V55–ROM | AGREE | async serial, NCO, PWM named | V55:4963-4973, 5037-5041 · ROM:1736, 2648-2675 | — | |
| 22 | V55–EVAL | AGREE | list | V55:4939-5041 · EVAL:834-836 | — | |
| 23 | V55–EC | AGREE | list | V55:4939-5041 · EC:21-23 | — | |
| 24 | V55–EC32 | AGREE | list | V55:4939-5041 · EC32:25-27 | — | |
| 25 | V55–BB | AGREE | list | V55:4939-5041 · BB:244-246 | — | |
| 26 | V55–ADDON | AGREE | PWM | V55:4968-4976 · ADDON:74 | — | |
| 27 | V55–UMD | SILENT | — | — | — | |
| 28 | V55–RTC | CONFLICT | the 150k setting | V55:4872-4874 · RTC:76-77 | E-004 (`RESOLVED`, :347) | E-004 cites the old capture's `spin2-v55-text.txt:1505`; current V55:4873-4874. |
| 29 | V55–HDA | AGREE | DAC options | V55:4790-4801 · HDA:148-152 | — | The same four impedance/voltage pairs. |
| 30 | HM–DS | AGREE | 64; 34 functions; groups of 4; DAC table | HM:244-245, 979, 835 · DS:294-296, 1222, 1116-1119 | — | |
| 31 | HM–SPEC | AGREE | 64; mode names; drive list | HM:244, 1021-1058, 862 · SPEC:13, 51-53, 44 | — | HM's "one of 34" (HM:979) against SPEC's "hundreds of autonomous … functions" (SPEC:15-16): different things counted (smart modes against mode × pin-mode combinations), framing; not filed. |
| 32 | HM–PASM2 | AGREE | names | HM:1848, 1021-1058 · PASM2:6374-6494 | — | |
| 33 | HM–CSV | AGREE | SETSCP four-pin block | HM:1463-1465 · CSV:424-425 | — | |
| 34 | HM–ROM | AGREE | serial, NCO, PWM named | HM:1033-1036, 1548-1573 · ROM:1736, 2627-2690 | — | |
| 35 | HM–EVAL | AGREE | 64; list; 4-pin supply groups | HM:244-245 · EVAL:84, 834-836, 565 | — | |
| 36 | HM–EC | AGREE | 64; list | HM:244 · EC:20-23 | — | |
| 37 | HM–EC32 | AGREE | 64; list | HM:244 · EC32:24-27 | — | |
| 38 | HM–BB | AGREE | list | HM:1021-1058 · BB:244-246 | — | BB:141's 8-pin regulators are the board layer. |
| 39 | HM–ADDON | AGREE | PWM | HM:1035-1037 · ADDON:74 | — | |
| 40 | HM–UMD | SILENT | — | — | — | |
| 41 | HM–RTC | CONFLICT | the 150k setting | HM:862, 872 · RTC:76-77 | E-004 (`RESOLVED`, :347) — HM a further side | HM's legend is DS:1144's, word for word. |
| 42 | HM–HDA | AGREE | DAC options | HM:835 · HDA:148-152 | — | |
| 43 | DS–SPEC | CONFLICT | the DAC's 3 ns impedance | DS:109 · SPEC:38 | E-045 (`CONFIRMED`, :1483) | Agree on the rest of the list. 34 against "hundreds": framing, as row 31. |
| 44 | DS–PASM2 | AGREE | names | DS:107-129 · PASM2:437-443, 6374-6494 | — | |
| 45 | DS–CSV | AGREE | DAC, scope | DS:109-111 · CSV:287, 424-425 | — | |
| 46 | DS–ROM | AGREE | serial, NCO, PWM named | DS:123-129 · ROM:1736, 2627-2690 | — | |
| 47 | DS–EVAL | AGREE | 64; list | DS:107-129 · EVAL:84, 834-836 | — | |
| 48 | DS–EC | AGREE | 64; list | DS:107-129 · EC:20-23, 76 | — | |
| 49 | DS–EC32 | AGREE | 64; list | DS:107-129 · EC32:24-27, 116 | — | |
| 50 | DS–BB | AGREE | list | DS:107-129 · BB:244-246 | — | |
| 51 | DS–ADDON | AGREE | PWM | DS:124 · ADDON:74 | — | |
| 52 | DS–UMD | SILENT | — | — | — | |
| 53 | DS–RTC | CONFLICT | the 150k setting | DS:117, 1144 · RTC:76-77 | E-004 (`RESOLVED`, :347) | |
| 54 | DS–HDA | AGREE | DAC options | DS:1116-1119 · HDA:148-152 | — | |
| 55 | SPEC–PASM2 | AGREE | names (PWM, quadrature, USB, ADC, scope) | SPEC:30-53 · PASM2:6374-6494 | — | |
| 56 | SPEC–CSV | AGREE | scope; DAC | SPEC:31, 38 · CSV:287, 424-425 | — | Thin. |
| 57 | SPEC–ROM | AGREE | PWM | SPEC:51 · ROM:2670-2675 | — | |
| 58 | SPEC–EVAL | AGREE | 64; ADC, DAC, PWM, USB, SMPS, comparator | SPEC:13, 30-53 · EVAL:84, 834-836 | — | |
| 59 | SPEC–EC | AGREE | as 58 | SPEC:13, 30-53 · EC:20-23, 76 | — | |
| 60 | SPEC–EC32 | AGREE | as 58 | SPEC:13, 30-53 · EC32:24-27, 116 | — | |
| 61 | SPEC–BB | AGREE | as 58 | SPEC:30-53 · BB:244-246 | — | |
| 62 | SPEC–ADDON | AGREE | PWM | SPEC:51 · ADDON:74 | — | |
| 63 | SPEC–UMD | SILENT | — | — | — | |
| 64 | SPEC–RTC | CONFLICT | the 150k setting | SPEC:44 · RTC:76-77 | E-004 (`RESOLVED`, :347) — SPEC a further side | SPEC names 150k a drive mode; it says nothing of DIR. |
| 65 | SPEC–HDA | AGREE | a 75 Ω DAC | SPEC:38 · HDA:152 | — | HDA gives no time, so E-045 does not reach this pair. |
| 66 | PASM2–CSV | AGREE | SETDACS, SETSCP in the smart-pin group | PASM2:443 · CSV:287, 424 | — | |
| 67 | PASM2–ROM | AGREE | serial, NCO, PWM named | PASM2:6386-6388, 6450-6451, 6468-6470 · ROM:1736, 2627-2690 | — | |
| 68 | PASM2–EVAL | AGREE | names | PASM2:6374-6494 · EVAL:834-836 | — | |
| 69 | PASM2–EC | AGREE | names | PASM2:6374-6494 · EC:21-23 | — | |
| 70 | PASM2–EC32 | AGREE | names | PASM2:6374-6494 · EC32:25-27 | — | |
| 71 | PASM2–BB | AGREE | names | PASM2:6374-6494 · BB:244-246 | — | |
| 72 | PASM2–ADDON | AGREE | PWM | PASM2:6468-6470 · ADDON:74 | — | |
| 73 | PASM2–UMD | SILENT | — | — | — | |
| 74 | PASM2–RTC | SILENT | — | — | — | PASM2 lists `P_HIGH_150K` as a name only (PASM2:6413). |
| 75 | PASM2–HDA | AGREE | DAC modes named | PASM2:6399-6405 · HDA:112 | — | |
| 76 | CSV–ROM | SILENT | — | — | — | No shared capability: CSV's are DAC channels and scope; ROM's serial/NCO/PWM. |
| 77 | CSV–EVAL | AGREE | DAC named | CSV:287 · EVAL:834-835 | — | Thin. |
| 78 | CSV–EC | AGREE | DAC named | CSV:287 · EC:22 | — | Thin. |
| 79 | CSV–EC32 | AGREE | DAC named | CSV:287 · EC32:26 | — | Thin. |
| 80 | CSV–BB | AGREE | DAC named | CSV:287 · BB:245 | — | Thin. |
| 81 | CSV–ADDON | SILENT | — | — | — | |
| 82 | CSV–UMD | SILENT | — | — | — | |
| 83 | CSV–RTC | SILENT | — | — | — | |
| 84 | CSV–HDA | AGREE | DAC | CSV:287 · HDA:112 | — | Thin. |
| 85 | ROM–EVAL | AGREE | serial, PWM | ROM:1736, 2670 · EVAL:834-835 | — | |
| 86 | ROM–EC | AGREE | serial, PWM | ROM:1736, 2670 · EC:22 | — | |
| 87 | ROM–EC32 | AGREE | serial, PWM | ROM:1736, 2670 · EC32:26 | — | |
| 88 | ROM–BB | AGREE | serial, PWM | ROM:1736, 2670 · BB:245 | — | |
| 89 | ROM–ADDON | AGREE | PWM | ROM:2670-2672 · ADDON:74 | — | |
| 90 | ROM–UMD | SILENT | — | — | — | |
| 91 | ROM–RTC | SILENT | — | — | — | |
| 92 | ROM–HDA | SILENT | — | — | — | |
| 93 | EVAL–EC | AGREE | 64; list | EVAL:84, 834-836 · EC:20-23, 76, 324-325 | — | Same list. |
| 94 | EVAL–EC32 | AGREE | 64; list | EVAL:84, 834-836 · EC32:24-27, 116 | — | |
| 95 | EVAL–BB | AGREE | list | EVAL:834-836 · BB:244-246 | — | |
| 96 | EVAL–ADDON | AGREE | PWM | EVAL:835 · ADDON:74 | — | |
| 97 | EVAL–UMD | SILENT | — | — | — | |
| 98 | EVAL–RTC | SILENT | — | — | — | |
| 99 | EVAL–HDA | AGREE | DAC | EVAL:834 · HDA:112 | — | |
| 100 | EC–EC32 | AGREE | 64; list | EC:20-23, 76 · EC32:24-27, 116 | — | |
| 101 | EC–BB | AGREE | list | EC:324-325 · BB:244-246 | — | |
| 102 | EC–ADDON | AGREE | PWM | EC:22 · ADDON:74 | — | |
| 103 | EC–UMD | SILENT | — | — | — | |
| 104 | EC–RTC | SILENT | — | — | — | EC's own "pull-ups" slip (E-010, topic 13) is outside its 6b passages. |
| 105 | EC–HDA | AGREE | DAC | EC:22 · HDA:112 | — | |
| 106 | EC32–BB | AGREE | list | EC32:419-421 · BB:244-246 | — | |
| 107 | EC32–ADDON | AGREE | PWM | EC32:26 · ADDON:74 | — | |
| 108 | EC32–UMD | SILENT | — | — | — | |
| 109 | EC32–RTC | SILENT | — | — | — | As 104. |
| 110 | EC32–HDA | AGREE | DAC | EC32:26 · HDA:112 | — | |
| 111 | BB–ADDON | AGREE | PWM | BB:245 · ADDON:74 | — | |
| 112 | BB–UMD | SILENT | — | — | — | |
| 113 | BB–RTC | SILENT | — | — | — | |
| 114 | BB–HDA | AGREE | DAC | BB:245 · HDA:112 | — | |
| 115 | ADDON–UMD | SILENT | — | — | — | |
| 116 | ADDON–RTC | SILENT | — | — | — | |
| 117 | ADDON–HDA | SILENT | — | — | — | |
| 118 | UMD–RTC | SILENT | — | — | — | |
| 119 | UMD–HDA | SILENT | — | — | — | |
| 120 | RTC–HDA | SILENT | — | — | — | HDA's "drive strengths" are DAC impedances (HDA:113), not the RTC's pull-up. |

**Count 6b.** 120 rows = the matrix's 120. AGREE 83 · CONFLICT 9 · SILENT 28 · UNDECIDED 0.
CONFLICT rows: 1, 4, 14, 17, 28, 41, 43, 53, 64.
SILENT rows: 13, 27, 40, 52, 63, 73, 74, 76, 81, 82, 83, 90, 91, 92, 97, 98, 103, 104, 108, 109, 112, 113, 115,
116, 117, 118, 119, 120.

**Topic 6 total.** 141 rows = 21 + 120. AGREE 98 · CONFLICT 15 · SILENT 28 · UNDECIDED 0.

**Existing E-rows linked** (re-located by `grep -n '^## E-'` on SOURCE-ERRATA.md, 2026-11-27): E-037 (`CONFIRMED`,
:1280) 6a/2; E-038 (`CONFIRMED`, :1305) 6a/2, 6a/3; E-053 (`CONFIRMED`, :1678) 6a/2; E-054 (`CONFIRMED`, :1702)
6a/2; E-055 (`CONFIRMED`, :1723) 6a/2; E-062 (`CONFIRMED`, :1887) 6a/2; E-045 (`CONFIRMED`, :1483) 6b/4, 6b/43;
E-004 (`RESOLVED`, :347) 6b/14, 28, 41, 53, 64.

**Negative control.** Every kind-(ii) entry the head maps to topic 6 is found again: E-037, E-038, E-053, E-055,
E-062 (all on 6a row 2; E-038 also on 6a row 3). E-045 (mapped to topic 7) and E-004 (topic 13) are found again
on 6b; E-054 (kind (i)) on 6a row 2.

---

## Proposed entries (placeholder IDs; the arbiter allocates)

### NEW-1 — sending on a USB pair: the Silicon Doc writes each byte to **both pins**, acknowledging the upper pin, and says an AKPIN on the upper pin is needed to lower its IN; the Hardware Manual writes to the **lower pin** only and says no WXPIN/WYPIN is used on the upper pin · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Hardware Manual**, 2022-11-01 | §**USB Host/Device (%11011)** (Heading 3) | *"The upper (odd) pin is the DP pin. This pin's IN is raised whenever the output buffer empties, signaling that a new output byte can be written via WYPIN to the lower (even) pin. No WXPIN / WYPIN instructions are used for this pin."* · *"…set output states and send packets via WYPIN, both on the lower pin."* · *"To affect the line states or send a packet, use WYPIN on the lower pin."* · *"To send a packet, first do a 'WYPIN #$80,lowerpin'. Then, after each IN rise on the upper pin, do a 'WYPIN byte,lowerpin' to buffer the next byte. … you should always verify that the upper pin's IN was raised after each WYPIN, before issuing another WYPIN…"* | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:1491`, `:1494`, `:1495`, `:1502` |
| Against | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**SMART PINS**, `%11011` | *"No WXPIN/WYPIN instructions are used by this pin, but if executed, they will acknowledge the pin, as if an AKPIN was executed. … You must do an AKPIN on the upper pin to return its IN pin to a low state, in order to detect the next FIFO-not-full signal."* · *"…use WYPIN 'bytevalue,bothpins' to write a byte value to the bottom pin and incidentally acknowledge the upper pin to lower its IN signal."* · *"To send a packet, first do a 'WYPIN #$80,bothpins'. Then, do a 'WYPIN byte,bothpins' to buffer each next byte."* | `sources/silicon-doc/silicon-doc-text.txt:4589`, `:4595`, `:4608` |
| Same document (HM) | P2 Hardware Manual | §**Smart Modes** | *"…can acknowledge a smart pin by executing a WRPIN, WXPIN, WYPIN, RDPIN, or AKPIN instruction for it. This acknowledgement causes the smart pin to lower its IN signal so that it can be raised again on the next event."* | `p2-hardware-manual-text-2026-11-27.txt:1010` |

**OUR FINDING (proposed).** By both documents' general rule a smart pin's IN is lowered only by an acknowledge
addressed to that pin (SD:3845, HM:1010). The Hardware Manual's send procedure addresses only the lower pin, so
nothing in it lowers the upper pin's IN, and its *"after each IN rise on the upper pin"* cannot be observed after
the first rise; the Silicon Doc's procedure acknowledges the upper pin on every write by addressing both pins.
Primary kind (ii); the Hardware Manual against its own acknowledge rule is the (i) secondary. Not established:
whether the chip lowers the upper pin's IN on a lower-pin-only WYPIN (GAP-NEW-1). **For the arbiter:** the
passages SD:4589/4595 and HM:1491/1502 are also E-053's (the first write after DIRH, a different question on the
same send procedure). Filed separately here as E-062 was filed separately from E-037 on the same pages; if the
one-passage ruling is read to cover a second fact on the same passage, this becomes a second finding inside E-053.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: one send procedure, with the upper pin's
acknowledge stated. Erratum.

**Evidence tier:** the two documents read directly; no bench. · **Reached our KB?** **Never carried:**
`architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:17`, `:44`, `:68`, `:88`, `:194` serve the Silicon
Doc's `bothpins` writes and the AKPIN on the upper pin; `grep -n -E "lowerpin|bothpins|AKPIN|acknowledg"` on that
page finds `lowerpin` only in the WXPIN baud lines (`:42`, `:57`) and the RDPIN status line (`:70`).

### NEW-2 — the ROM's TAQOZ words swap the PWM modes: `PWM`, under "TRIANGLE PWM MODE", writes `$52` (`%01001`, sawtooth); `SAW` writes `$50` (`%01000`, triangle); the listing's own mode table and comments, and every chip document, give `%01000` triangle and `%01001` sawtooth · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim (the code) | **ROM Booter** v33_01j (TAQOZ in ROM) | TAQOZ smart-pin words, after the SMARTPIN MODES comment | `'--- TRIANGLE PWM MODE` · `' PWM ( duty frame div -- )     @PIN LOW $50 WRPIN SWAP 16 << + WXPIN WYPIN ;` · `fd1b0     f852     PWM     word    w+$52` · `fd1b2     0153016a PWM1    word    L,_WRPIN,SWAP,_SHL16,_OR,_WXPIN,_WYPINX+ex` · `fd1c0     d1b3f850 SAW     word    w+$50,PWM1+ex` · `' SAW ( duty frame div -- )     @PIN LOW $50 WRPIN SWAP 16 << + WXPIN WYPIN ;` | `sources/rom-booter/rom_booter_v33_01j.lst:2670-2675` |
| Against (same listing) | same | SMARTPIN MODES comment block; the serial words' layout comment | `01 000*  = PWM triangle` · `01 001*  = PWM sawtooth` · `' D/# = %AAAA_BBBB_FFF_PPPPPPPPPPPPP_TT_MMMMM_0` with the worked `01 11100 0` = `SYNTX word w+$78` | `:2635-2636`, `:2716-2721` |
| Against | **Propeller 2 Documentation** v35 | §SMART PINS, `%SSSSS` | `01000*  = PWM triangle` · `01001*  = PWM sawtooth` | `sources/silicon-doc/silicon-doc-text.txt:3818-3819` |
| Against | **P2 Hardware Manual** 2022-11-01 · **P2 Datasheet** 2022/11/01 · **Spin2** v55 | Smart Pin Modes tables; built-in symbols | `01000^{1} \| PWM triangle` · `01001^{1} \| PWM sawtooth`; DS `010001`/`010011` (code + footnote 1); `P_PWM_TRIANGLE` `%…_00_01000_0`, `P_PWM_SAWTOOTH` `%…_00_01001_0` | `p2-hardware-manual-text-2026-11-27.txt:1035-1036`; `p2-datasheet-text.txt:1320-1322`; `spin2-v55-text-2026-11-27.txt:4968-4973` |

**OUR FINDING (proposed).** In the WRPIN D value bits [5:1] are the mode and [7:6] are %TT (the listing's own
layout line, `:2718`). `PWM1` passes its literal to `_WRPIN` unshifted (`:2673`; `_WRPIN` is `wrpin tos,pinreg`,
`:5947`), unlike the NCO words, which go through `WRFNC`'s `_SHL1` (`:2641`, `:2648-2654`). So `$52` =
`%01_01001_0` selects PWM sawtooth and `$50` = `%01_01000_0` PWM triangle: the word headed and commented as
triangle (`$50` in its own comment) emits sawtooth, and `SAW` emits triangle. The other TAQOZ mode literals decode
to the modes they are named for (`NCO` `%01_00110`, `DUTY` `%01_00111`, `PW` `%01_00101`, `HILO` `%01_00100`,
`SYNTX` `$78` sync tx, `TXD` `$7C` async tx, `RXD` `$3E` async rx). Primary kind (i), the listing's code against its
own comments and table; (ii) secondary, against the four chip documents. Not established by a run of the ROM's
TAQOZ (a bench run of `PWM` on a free pin would show the waveform shape).

**Would it disappear if Parallax fixed the document tomorrow?** The ROM is mask silicon; the code cannot change.
What would change is the listing's comment and TAQOZ's documentation of the two words, so the entry records what the
words do. Erratum (of the listing's description), with the code as the fact.

**Evidence tier:** the listing decoded by hand against its own layout line and four documents; no bench. ·
**Reached our KB?** **Never carried:** `architecture/boot-rom/taqoz-forth.yaml:264-265` lists `PWM` and `SAW` as
names only; `grep -rn -E "\\\$52|\bSAW\b|TRIANGLE PWM" deliverables/ai/P2 --include=*.yaml` finds only `:265`.

### NEW-3 — SINC filtering settling: the Silicon Doc says SINC2 is accurate from the **third sample** and SINC3 from the **fifth sample**; the Hardware Manual says the **second period** and the **third period** · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation** v35 | §SMART PIN MODES, `%11000`/`%11001`, *About SINC2 and SINC3 filtering* | *"After starting SINC2 filtering, the filter will become accurate starting on the third sample."* · *"After starting SINC3 filtering, the filter will become accurate starting on the fifth sample."* | `sources/silicon-doc/silicon-doc-text.txt:4394`, `:4396` |
| Against | **P2 Hardware Manual** 2022-11-01 | *About SINC2 and SINC3 filtering* (Heading 4) | *"After starting SINC2 filtering, the filter will become accurate starting on the second period."* · *"After starting SINC3 filtering, the filter will become accurate starting on the third period."* | `p2-hardware-manual-text-2026-11-27.txt:1303`, `:1304` |
| Context (both) | both | the mode text | *"Upon completion of each sample period, the measurement is placed in Z, IN is raised, and a new measurement begins."* — one sample per period | SD:4389; HM:1300 |

**OUR FINDING (proposed).** With one sample per period (both documents), the two give different first accurate
results: 3 against 2 for SINC2, 5 against 3 for SINC3. The differences (1 and 2) are not one counting offset, so
"sample" against "period" does not reconcile them. Not established: which count is right (GAP-NEW-2). Kind (ii).
The paragraphs are otherwise word for word, so one document's figures were changed. Topic 7 may reach the same
passages (ADC); one entry.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** the two documents read directly; no bench. · **Reached our KB?** **Serves both, names the
difference, no E-row:** `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml:220` (and its source
notes `:204-205`), `application-notes/p2an003-dac-analog-signal-generation.yaml:107`, `:130` (SINC2 only);
`smart-pin-11001-adc-external-clock.yaml:169` points to the 11000 page. A pointer to the E-row would be the only
change: not proposed as a correction (the arbiter's pointer-only ruling).

### NEW-4 — async serial top rate: the Silicon Doc and Datasheet give **"up to clock/3 baud rate"**; Spin2 v55's LOGIC example transmits at **sysclock/1** (333 Mbaud at 333 MHz) · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation** v35 | Features, *"Each smart I/O pin has the following functions:"* | *"Asynchronous serial transmit and receive, 1 to 32 bits, up to clock/3 baud rate"* | `sources/silicon-doc/silicon-doc-text.txt:213` |
| The claim | **P2 Datasheet** 2022/11/01 | p.3, *"64 Smart I/O pins, each with:"* | the same line | `sources/p2-datasheet/p2-datasheet-text.txt:129` |
| Against | **Spin2 Documentation** v55 | Graphical DEBUG Displays, LOGIC display, the capture example | *"In the example below, the P2 is generating 8-N-1 serial at 333 Mbaud using a smart pin."* · `CON _clkfreq = 333_333_333 'go really fast, 3ns clock period` · `wrpin #%01_11110_0,#txpin 'set async tx mode for txpin` · `wxpin ##1<<16+8-1,#txpin 'set baud=sysclock/1 and size=8` | `sources/spin2-v55/spin2-v55-text-2026-11-27.txt:3697`, `:3704`, `:3723-3724` |
| Context | Silicon Doc | `%11110` | *"X.[31..16] establishes the number of clocks in a bit period…"* — no minimum stated | `silicon-doc-text.txt:4692` |

**OUR FINDING (proposed).** A stated top rate of clock/3 for asynchronous transmit and receive, against a Parallax
example that transmits at one clock per bit, as Spin2 v55 presents it (the bit stream is captured by the streamer
through the neighbour pin, not received by a smart pin). Not established: whether clock/3 bounds the receiver
only, or the transmitter too; the documents do not separate them (GAP-NEW-3). Not an edition gap: a capability of
one silicon (all Rev C), not a language form. Kind (ii).

**Would it disappear if Parallax fixed the document tomorrow?** Yes: separate transmit and receive limits, or a
corrected figure. Erratum.

**Evidence tier:** three documents read directly; no bench. · **Reached our KB?** **Serves both, unnamed:**
F-NEW-1.

### Additions proposed to existing rows (no new ID)

- **E-038** — (a) the **P2 Datasheet** prints the Hardware Manual's side: *"for DAC smart pin modes (%SSSSS =
  %00001..%00011) · 0x OUT enables DAC in DAC_MODE, M[7:0] overridden · 1x OTHER enables DAC in DAC_MODE, M[7:0]
  overridden"* (`p2-datasheet-text.txt:1182-1184`), a further Against side. (b) Locators move to the current
  capture: HM `:905-907` (was `p2-hardware-manual-text.txt:904-906`), the mode sections `:1087`, `:1097` (was
  `:1086`, `:1096`). (c) Context line: the smart-pin-off DAC_MODE `00` row (SD:3790 "OUT enables ADC" / HM:898,
  DS:1175 "DIR enables DAC") differs in wording only; each row states one half of what both documents' pin-mode
  tables give (HM:835, :837, :869-870; DS:1116-1119, :1129, :1138-1140; V55:4789). Not part of this erratum.
- **E-037** — current-capture locators: HM `:1508`, `:1511-1514` (was `p2-hardware-manual-text.txt:1507`,
  `:1510-1513`).
- **E-055** — the Hardware Manual's own general rule *"To configure a smart pin, first set its DIR bit to low
  (holding it in reset) then use WRPIN, WXPIN, and WYPIN…"* (`p2-hardware-manual-text-2026-11-27.txt:981`) is a
  (i) secondary against its sniffer sentence (`:1489`); the Datasheet states the same rule as the Silicon Doc
  (`p2-datasheet-text.txt:1234-1235`), a further Against side.
- **E-045** — the Silicon Doc's features line is the Datasheet's word for word, *"8-bit, 120-ohm (3ns) and 1k-ohm
  DACs…"* (`silicon-doc-text.txt:199`): a further Against side.
- **E-004** — further Against sides on the drive-not-pull-up point: Silicon Doc *"Separate drive modes for high
  and low output: logic / 1.5 k / 15 k / 150 k …"* (`silicon-doc-text.txt:206`; DS:117 the same); Hardware Manual
  `HHH / LLL | Drive` with `150 kΩ` and the DIR legend (`:862`, `:872`); Spec Sheet `Drive modes: 1.5k, 15k, 150k,
  1mA, 100µA, 10µA` (`p2-spec-sheet-text.txt:44`). V55 locator now `spin2-v55-text-2026-11-27.txt:4873-4874` (the
  entry cites the old capture's `:1505`). Found here because the RTC line says "Smartpin"; its home is topic 13.

## Proposed corrections entries (placeholders; served YAML read only to compare)

### F-NEW-1 — the async serial top rate is served as "up to clock/3" on four pages and as a sysclock/1 example on a fifth, with nothing joining them (NEW-4)

`architecture/smart_pins.yaml:52` (`serial_max_baud_rate`), `architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml:215`
(`max_baud_rate.statement`) and `smart-pin-11111-async-serial-receive.yaml:237` serve *"Asynchronous serial
transmit and receive, 1 to 32 bits, up to clock/3 baud rate"*; `architecture/streamer/pin-capture.yaml:118-125`
(`serial_333mbaud_capture`) serves *"wxpin ##1<<16+8-1,#txpin sets baud = sysclock/1"* and
`language/spin2/debug-displays/logic.yaml:26` points to it. The sync lines
(`smart-pin-11100-sync-serial-transmit.yaml:162`, `smart-pin-11101-sync-serial-receive.yaml:192`, "up to clock/2")
are not in the conflict. Class search: `grep -rn -i -E "clock/3|clock/2 baud|sysclock/1|333 ?Mbaud"
deliverables/ai/P2 --include=*.yaml` (10 hit lines, every one opened). **Proposed correction:** each clock/3 line
adds *"Spin2 v55's LOGIC example transmits at one clock per bit (E-NNN); which of transmit and receive the clock/3
bounds is not documented"*; the 333 Mbaud page names the clock/3 statement and cites E-NNN. Code-difference test:
met. An agent sizing an async transmitter's bit period below 3 clocks is told it is outside the stated limit on one
page and shown it working on another; the cited conflict lets it choose knowingly, and points it to GAP-NEW-3.

*Not proposed:* NEW-3 (served, named, pointer only); NEW-1 and NEW-2 (never carried); the E-038 Datasheet side (the
served table follows the Silicon Doc's wording, already F-696/F-697).

## Gaps (no document settles the fact)

### GAP-NEW-1 — does a WYPIN addressed to the USB lower pin alone lower the upper pin's IN? (NEW-1)
Bench route (no jumper; the pair senses its own output, as EF-102's rig): a full-speed host pair on free pins
(P32/P33). After the documented start and a first J, write each further state with `WYPIN x,lowerpin` only; read the
upper pin's IN (TESTP) 4 clocks after each write and again one bit period later; control arm with
`WYPIN x,bothpins`. Pre-registered reading: upper pin's IN after the second write, **LOWERED / STAYS HIGH**.

### GAP-NEW-2 — which SINC2 / SINC3 filtering sample is the first accurate one? (NEW-3)
Bench route (no jumper; internal source): one free pin (P32) in `P_ADC_GIO` (then `P_ADC_VIO`), `%11000` with
`WXPIN #%01_0111` (SINC2 filtering, 128 clocks), DIRH, then RDPIN on each IN rise for the first 8 samples, 10
starts; repeat with `#%10_0111` (SINC3). Pre-registered reading: the index of the first sample within 1 LSB of the
median of samples 6..8, **2 or 3** for SINC2, **3 or 5** for SINC3.

### GAP-NEW-3 — what is the top bit rate of the async transmitter and of the async receiver? (NEW-4)
Bench route (no jumper): tx on P32 in `%11110` (TT = %01), the receiving smart pin P33 in `%11111` with
`P_MINUS1_A` (A = P32), bit periods of 1, 2, 3 and 4 clocks (`X = N<<16 + 7`), 64 bytes each; for transmit alone,
capture P32 with the streamer as in V55:3697-3733. Pre-registered readings per N: **transmitted stream correct
YES/NO**, **received byte equals sent YES/NO**.

## Observed, not a pair result (for the arbiter; not filed)

- **ROM relative-pin wrap.** `mths` and `mtne` select pin −2 / −1 *"(pin 63 in case of pin 1)"* / *"(pin 63 in case
  of pin 0)"* (`rom_booter_v33_01j.lst:438-439`): the ROM relies on the A/B selectors wrapping from P0/P1 to P63. No
  other formal document states the wrap (the CSV's "Wraps within A/B pins" is the S[10:6] range, `CSV:240-243`); a
  ROM-only fact, consistent with the ROM's working autobaud.
- **Spec Sheet "SINC1".** `ADC Modes: Delta-Sigma, SINC1/2/3, Scope` (`p2-spec-sheet-text.txt:31`); no other
  formal document names a SINC1 smart-pin mode (the Silicon Doc uses SINC1 for the streamer's Goertzel, `:56`).
  Topic 7 to judge; not a value conflict on topic 6.
