# Topic 14a — chip power pins and I/O pin groups: pair results (task «#504», sub-topic 14a)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, Splits row 14a, k = 23, **253 pairs**.
Passages: `engineering/ingestion/_staging/conflict-sweep/topic-14a/hits-14a.txt` (every hit read in place with its
neighbours; the hit file is the arbiter's `sweep-topic-matrix.py --formal-set --sections show --show 14a` output).
Three marginal cells were read first and whole: the Spec Sheet (`SPEC:33`, its one line on this unit), the Eval Add-on
Boards guide (`EAB:96-120`, `:213-264`, `:340-414`) and the WX Adapter (`WXA:58-72`). Outside the hits I also read
the pin-count statements (`V55:1785`, `PASM2:692-696`, `:950`) because the pin count is one of the unit's facts.

**Capture keys** (all under `engineering/ingestion/sources/`):

| Key | Document | Capture |
|---|---|---|
| SD | Propeller 2 Documentation v35 (Silicon Doc) | `silicon-doc/silicon-doc-text.txt` |
| V55 | Spin2 Documentation v55 | `spin2-v55/spin2-v55-text-2026-11-27.txt` |
| HM | P2 Hardware Manual, 2022-11-01 | `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` |
| DS | P2 Datasheet, 2022/11/01 | `p2-datasheet/p2-datasheet-text.txt` |
| SPEC | P2 Spec Sheet, 10/13/2021 | `p2-spec-sheet/p2-spec-sheet-text.txt` |
| PASM2 | PASM2 Manual, 2022-11-01 | `pasm2-manual/pasm2-manual-text-2026-11-27.txt` |
| EVAL | P2 Eval Board Rev C (#64000) v2.0 29/6/2020 | `p2-eval-board/p2-eval-board-text.txt` |
| EC | P2 Edge Module (#P2-EC) v3.0 6/3/2022 | `edge-standard-module/edge-standard-module-text.txt` |
| EC32 | P2 Edge Module 32MB (#P2-EC32MB) v2.0 5/23/2022 | `edge-32mb-module/edge-32mb-module-narrative.txt` |
| BB | P2 Edge Module Breadboard (#64020) v1.2 | `edge-module-breadboard/edge-module-breadboard-narrative.txt` |
| BRK | P2 Edge Breakout Board (#64029) v1.0 03/01/2023 | `edge-breakout-board/edge-breakout-board-narrative.txt` |
| MINI | P2 Edge Mini Breakout Board (#64019) v1.1 11/30/2020 | `edge-mini-breakout/edge-mini-breakout-text.txt` |
| EAB | P2 Eval Add-on Boards (#64006 series) v2.0 1/12/2021 | `p2-eval-add-on-boards/p2-eval-add-on-boards-text.txt` |
| HYP | HyperRAM and HyperFlash Add-on (#64004) | `hyperRam-n-hyperFlash/hyperram-hyperflash-text.txt` |
| CLK | P2 Click Adapter (#64008) | `p2-click-adapter/p2-click-adapter-netlist.md` (+ catalog page) |
| WXA | P2 WX Adapter (#64007) | `p2-wx-adapter/p2-wx-adapter-text.txt` |
| WXW | Parallax ESP8266 Wi-Fi Module (#32420) v1.0 05/12/2016 | `parallax-wx-wifi/parallax-wx-wifi-text.txt` |
| MOT | Universal Motor Driver P2 Add-on (#64010) v2.0 5/5/2022 | `p2-universal-motor-driver/p2-universal-motor-driver-text.txt` |
| SDA | P2 microSD Add-on (#64009) | `p2-microSD-addon/p2-microSD-addon-text.txt` |
| RTC | P2 RTC Add-on (#64013) v1.0 11/29/2022 | `P2-RTC-Add-on/P2-RTC-Add-on-text.txt` |
| HDA | P2 HD Audio Add-on Set (#64014) v1.0 10/2022 | `P2-HD-Audio-Add-on/P2-HD-Audio-Add-on-text.txt` + schematic zone tables `AUD:` = `P2-HD-Audio-Add-on-complete-extraction-audit.md:120-197` (cited sheet and zone) |
| PLUG | Prop Plug Rev E (#32201) v3.0 2/03/2021 | `propplug-rev-e/propplug-rev-e-text.txt` |
| H75 | P2 Eval HUB75 Adapter (#64032) | `p2-hub75-adapter/p2-hub75-adapter-netlist.md` + `-designer-statement-2026-10-10.md` (Stephen's own board: ground truth for it) |

**Records used, not re-run.** Topic 7 (`central-analysis/conflict-sweep/topic-07-results.md:48-54`, fact F2) already
compared the chip's four-pin supply groups with the boards' eight-pin LDO groups and filed no conflict; this record
follows that ruling (the two-layer trap) and links it. Topic 7 also holds the ADC VIO/GIO reference modes (F3) and the
DAC peak figures (F6); they are used here as the F9 and F10 rows without being re-filed. No topic-3 supply figure
bears on a pair here (E-071 and E-072 are crystal facts, topic 3's).

## How a pair is decided

A document **states** a fact class when its passages say it in words or a net/pin table. A pair is **AGREE** when both
state at least one common class and every shared class agrees (a different precision is AGREE with a note); **SILENT**
when they share none; **CONFLICT** when a shared class is stated two ways. Rulings applied: a board's own interface
fact is not a chip fact (the chip's 3.3 V I/O against a board's 5 V rail is not a conflict, they are different things);
a list's absence of an item is silence; the chip's groups of 4 against a board's blocks of 8 is AGREE with a note (the
two power layers); an add-on that draws no supply from a header pin and an add-on that does share the pin's meaning
and are AGREE, not a conflict. Pairs whose only shared class is "3.3 V on the I/O side" are AGREE and marked *thin*.

## Fact table (rows = facts; each cell lists the documents that state it, with `:line`; documents not listed are silent on that row)

| # | Fact | Statements |
|---|---|---|
| F1 | Core supply VDD = **1.8 V** | SD:233 (`VDD \| - \| 1.8 \| Core power`) · HM:202, :243 · DS:142, :292, :327 (all VDD pins to one 1.8 V supply), :2159 (Vdd 1.7 / 1.8 / 1.9) · SPEC:33 · EVAL:64, :89, :93, :327, :332 · EC:59, :81, :113, :116 · EC32:87, :122, :150, :159 · **DS:2172-2178 give the Vol/Voh conditions as "VDD=3.3V"** (NEW-2) |
| F2 | I/O supply / logic **3.3 V** (VIO, Vxxyy, VIO3V3, "3.3 V logic") | SD:235 (`VIO_{x}_{y} \| 3.3`), :3867, :3869 · HM:202, :245, :746, :783 · DS:143, :296, :328, :2161 (3.15 / 3.3 / 3.45) · SPEC:33 · EVAL:66, :88, :94, :560, :848 · EC:63, :80, :82, :131, :331 · EC32:91, :121, :123, :171, :430 · BB:57, :66, :141 · BRK:57-58 (BRK:58 "3.3 V logic level") · MINI:45, :225, :254 · EAB:360 (3.3 V LDO supply for audio) · HYP:39 · CLK:104 (`+3.3V` from `VIO_3V3_A`) · WXA:68 · WXW:27, :107, :111 · MOT:90, :206-208, :552 · SDA:76 · RTC:22, :42 · HDA:21, :62 · PLUG:41 · H75:63 (printed note "3.3v pins (both connectors) are not connected") |
| F3 | Chip supply groups: **four pins per VIO/Vxxyy pin** (Pxx..Pyy), for clean analog | HM:245 (`Power for smart pins in groups of 4`) · DS:116, :143, :296, :275-276, :328-330 (Vxxyy may share one supply or be split) · EVAL:565-568 (each 4 I/Os, labelled V0003, V0407...) · EC:135-137 · EC32:174-176 · SD:235-236, :3869 names `VIO_{x}_{y}` / `GIO_{x}_{y}` and "its local 3.3V supply pin" with **no count** (precision, not a conflict) |
| F4 | Board layer: **eight-pin LDO blocks**, labelled Vxx / Vxxxx (V00, V08 ... V56) | EVAL:87, :578-581, :848-869 · EC:79, :142-145, :331-356 · EC32:120, :179-182, :430-456 (six edge V pins listed, see O-4) · BB:141-147 · BRK:256-268 · MINI:225-230, :254-277 · each block 300 mA, 30 mA per pin: EVAL:94, EC:82, EC32:123, BB:66, BRK:57-58, :269-272, MINI:45, :232-235 (F8i) |
| F5 | The chip has **64 smart pins** (P0..P63; two 32-pin ports) | SD:20, :139 · V55:1621-1625, :1785 · HM:212, :225, :746 · DS:107 · SPEC:13, :15, :32 · PASM2:692-696, :950 · EVAL:62, :84, :87 · EC:56, :76 · EC32:116, :139 (46 brought out, :141) · BB:56 · BRK:209 · MINI:179 (the chip count; the board's own count is E-048) |
| F6 | Accessory-header power pins: **VIO3V3 (3.3 V) and 5V**, and what an add-on draws | EVAL:244-257, :482-491 (Vxxxx is an output; 5V via ACC HDR jumper, shipped OFF) · BB:192-199 · BRK:208-215 · MINI:176-185 · EAB:113-115, :218-221, :241 · HYP:57, :77 (5V not used) · CLK:64, :75, :81-84, :104, :117 (J100/J101 pin 11 `5V_x`, pin 12 `VIO_3V3_x`; the socket draws 3.3 V from `_A`) · WXA:68 (`VIO3V3` → WiFi 3.3 V) · MOT:206-212, :305-312 (two boost supplies fed from the two headers' `VIO3V3`; 5V pin not connected) · SDA:71-85 (`VIO3V3` = card supply; 5V N/C) · RTC:56 (`VIO3V3` supply) · HDA:82, :140 (ADC board draws `VIO3V3`; DAC board N/C); AUD sheet 2 J101 pin 12 `VIO_3V3`, pin 11 no-connect; sheet 3 J201 pins 11, 12 no-connect · H75 netlist:85-88, :101, :108 (J1/J2 pin 1 `VIO3V3` no-connect; `+5VA` from J2 pin 7 only) |
| F7 | 5 V compatibility / pin tolerance | DS:2130 (other pins ≤ Vxxyy + 0.3 V), :2140 (±10 mA diode) · BB:57 (5 V ports with series resistors for the 3.3 V P2 I/Os) · BRK:206, :229 ("not 5V tolerant") · MOT:378, :775-779 (3.9 kΩ series for 5 V sensors; pull-up to 3.3 V) · WXW:27, :173-177 (SIP logic follows VIN, 3.3 or 5 V) · PLUG:42 (RX buffer tolerant to 5.5 V; its UART drive is 3.3 V) |
| F8 | Limits: **v** voltage (SD, DS, EVAL); **i** current (DS, EVAL, boards) | SD:97, :101 (VDD/VIO stress +40 %, 4.62 V on VIO; latch-up from 4.3 V; a +25 % test = 4.125 V) · DS:2126 (VDD −0.3..+2.2 V), :2128 (Vxxyy −0.3..+4.0 V), :2136-2138 (120 mA per VDD / Vxxyy pin), :2142 (±30 mA per pin) · EVAL:354-355 (VDD at most 2.2 V) · F8i rows as in F4 |
| F9 | ADC reference sources "VIO / GIO" | SD:200 · V55:4764, :4767 (`P_ADC_GIO`, `P_ADC_VIO`) · HM:834 (`ADC, GND / ADC, Vxxyy`) · DS:110, :1108-1109 |
| F10 | DAC peak levels 3.3 V / 2.0 V | V55:4792-4801 · HM:835 · DS:1116-1119 · HDA:149-152; AUD sheet 3 impedance table (READ) |
| F11 | Memory supply 3.3 V | HYP:39 (3.3 V from the Eval I/O LDO; `:40` rates its 100 MHz figure at 3.0 Vcc) · EVAL:707-712 (common 3.3 V LDO powers microSD and flash) · EC:291, EC32:359 (microSD from the V5663 LDO) · SDA:71-76 · EC32's PSRAM supply is **not stated** (EC32:391-395) |

## Pair results (253)

Numbering is matrix order: SD, V55, HM, DS, SPEC, PASM2, EVAL, EC, EC32, BB, BRK, MINI, EAB, HYP, CLK, WXA, WXW, MOT,
SDA, RTC, HDA, PLUG, H75. "Thin" = the only shared class is 3.3 V on the I/O side or the pin count.

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | Link | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | AGREE | F5, F9 | SD:139, :200 · V55:1785, :4764, :4767 | — | V55's two ADC sources are the SD's "VIO/GIO calibration" (topic 7). |
| 2 | SD–HM | AGREE | F1, F2, F3, F5, F9 | SD:233, :235, :3869, :139, :200 · HM:243, :245, :746, :212, :834 | — | SD names the supplies `VIO_x_y`/`GIO_x_y` with no count; HM says groups of 4 (precision). SD lists separate GIO ground pins, HM one GND pad (O-1). |
| 3 | SD–DS | **CONFLICT** | F1 (core voltage as a test condition) | SD:233 · DS:2172-2178 (`VDD=3.3V`) against DS:2159, :2126 | **NEW-2** | DS against its own table; SD sides with DS's table. Agree: F2 (DS:143, :296), F3 (DS:143, :296), F9 (DS:110). SD:101's 4.125 V test peak and 4.3 V latch-up onset sit above DS:2128's 4.0 V rating: a production stress test is not a rating, framing, AGREE. |
| 4 | SD–SPEC | AGREE | F1, F2, F5 | SD:233, :235, :139 · SPEC:33, :15 | — | |
| 5 | SD–PASM2 | AGREE | F5 (thin) | SD:139 · PASM2:692-696, :950 | — | "pin group" keyword hits are not power groups: PASM2's 32-pin group is the DIRA/DIRB port, SD:1443's is the streamer's 8-pin increments. Three different groupings, no shared fact. |
| 6 | SD–EVAL | AGREE | F1, F2, F3, F5 | SD:233, :235, :3869, :139 · EVAL:89, :88, :565-568, :62 | — | EVAL adds the board layer of eight (F4); SD silent on it. |
| 7 | SD–EC | AGREE | F1, F2, F3, F5 | SD:233, :235, :3869, :139 · EC:81, :80, :135-137, :56 | — | |
| 8 | SD–EC32 | AGREE | F1, F2, F3, F5 | SD:233, :235 · EC32:122, :121, :174-176, :116 | — | |
| 9 | SD–BB | AGREE | F2, F5 (thin) | SD:235, :139 · BB:66, :56 | — | |
| 10 | SD–BRK | AGREE | F2, F5 (thin) | SD:235, :139 · BRK:58, :209 | — | |
| 11 | SD–MINI | AGREE | F2, F5 (thin) | SD:235, :139 · MINI:45, :179 | — | MINI:179's "64" is the chip count; the board's header count is E-048 (not this pair). |
| 12 | SD–EAB | AGREE | F2 (thin) | SD:235 · EAB:360 | — | |
| 13 | SD–HYP | AGREE | F2, F11 (thin) | SD:235 · HYP:39 | — | |
| 14 | SD–CLK | AGREE | F2 (thin) | SD:235 · CLK:104 | — | |
| 15 | SD–WXA | AGREE | F2 (thin) | SD:235 · WXA:68 | — | |
| 16 | SD–WXW | AGREE | F2 (thin) | SD:235 · WXW:107, :111 | — | The module's own supply/logic, compatible with 3.3 V I/O. |
| 17 | SD–MOT | AGREE | F2 (thin) | SD:235 · MOT:90, :552 | — | |
| 18 | SD–SDA | AGREE | F2, F11 (thin) | SD:235 · SDA:76 | — | |
| 19 | SD–RTC | AGREE | F2 (thin) | SD:235 · RTC:22, :42 | — | |
| 20 | SD–HDA | AGREE | F2 (thin) | SD:235 · HDA:21, :62; AUD sheet 2 J101 pin 12 `VIO_3V3` | — | |
| 21 | SD–PLUG | AGREE | F2 (thin) | SD:235 · PLUG:41 | — | |
| 22 | SD–H75 | AGREE | F2 (thin) | SD:235 · H75 netlist:63 | — | |
| 23 | V55–HM | AGREE | F5, F9, F10 | V55:1785, :4764, :4767, :4792, :4798 · HM:212, :834, :835 | — | Topic 7 compared F9/F10. |
| 24 | V55–DS | AGREE | F5, F9, F10 | V55:1785, :4764, :4767, :4792 · DS:107, :1108-1109, :1116-1118 | — | |
| 25 | V55–SPEC | AGREE | F5 (thin) | V55:1785 · SPEC:15 | — | |
| 26 | V55–PASM2 | AGREE | F5 (thin) | V55:1621-1625, :1785 · PASM2:692-696 | — | Both: two 32-pin ports, P63..P32 and P31..P0. |
| 27 | V55–EVAL | AGREE | F5 (thin) | V55:1785 · EVAL:62 | — | |
| 28 | V55–EC | AGREE | F5 (thin) | V55:1785 · EC:56 | — | |
| 29 | V55–EC32 | AGREE | F5 (thin) | V55:1785 · EC32:116, :141 | — | EC32 brings out 46 of the 64. |
| 30 | V55–BB | AGREE | F5 (thin) | V55:1785 · BB:56 | — | |
| 31 | V55–BRK | AGREE | F5 (thin) | V55:1785 · BRK:209 | — | |
| 32 | V55–MINI | AGREE | F5 (thin) | V55:1785 · MINI:179 | — | |
| 33 | V55–EAB | SILENT | — | V55:4762-4801, :1785 · EAB:113-115, :241 | — | V55 states no supply level or board header; EAB states no pin count or DAC level. |
| 34 | V55–HYP | SILENT | — | V55 · HYP:39, :57 | — | |
| 35 | V55–CLK | SILENT | — | V55 · CLK:64, :104 | — | |
| 36 | V55–WXA | SILENT | — | V55 · WXA:68 | — | |
| 37 | V55–WXW | SILENT | — | V55 · WXW:107, :173-177 | — | |
| 38 | V55–MOT | SILENT | — | V55 · MOT:90, :305-312 | — | |
| 39 | V55–SDA | SILENT | — | V55 · SDA:71-85 | — | |
| 40 | V55–RTC | SILENT | — | V55 · RTC:42, :56 | — | |
| 41 | V55–HDA | AGREE | F10 | V55:4792, :4798 · HDA:149-152; AUD sheet 3 impedance table | — | Topic 7 compared the same figures. |
| 42 | V55–PLUG | SILENT | — | V55 · PLUG:41-42 | — | |
| 43 | V55–H75 | SILENT | — | V55 · H75 netlist:85-88 | — | |
| 44 | HM–DS | **CONFLICT** | F1 (core voltage as a test condition) | HM:243, :202 · DS:2172-2178 (`VDD=3.3V`) against DS:2159, :2126 | **NEW-2** | DS against its own table. Agree: F2, F3 (HM:245 = DS:296 word for word), F5, F9, F10. |
| 45 | HM–SPEC | AGREE | F1, F2, F5 | HM:202, :212 · SPEC:33, :15 | — | HM:202 "1.8 V Core, 3.3 V I/O" = SPEC:33. |
| 46 | HM–PASM2 | AGREE | F5 (thin) | HM:212 · PASM2:692-696 | — | |
| 47 | HM–EVAL | AGREE | F1, F2, F3, F5 | HM:243, :245, :212 · EVAL:89, :565-568, :62 | — | The chip's groups of four against the board's eight-pin LDO groups: two layers (topic 7 F2), AGREE with a note. |
| 48 | HM–EC | AGREE | F1, F2, F3, F5 | HM:243, :245, :212 · EC:81, :135-137, :56 | — | Same two-layer note; EC:150-151 says the distributed scheme "is not a requirement of the P2", agreeing with DS:328. |
| 49 | HM–EC32 | AGREE | F1, F2, F3, F5 | HM:243, :245 · EC32:122, :174-176, :116 | — | |
| 50 | HM–BB | AGREE | F2, F5 | HM:245, :212 · BB:66, :56 | — | |
| 51 | HM–BRK | AGREE | F2, F5 | HM:245, :212 · BRK:58, :209 | — | |
| 52 | HM–MINI | AGREE | F2, F5 | HM:245, :212 · MINI:45, :179 | — | |
| 53 | HM–EAB | AGREE | F2 (thin) | HM:245 · EAB:360 | — | |
| 54 | HM–HYP | AGREE | F2, F11 (thin) | HM:245 · HYP:39 | — | |
| 55 | HM–CLK | AGREE | F2 (thin) | HM:245 · CLK:104 | — | |
| 56 | HM–WXA | AGREE | F2 (thin) | HM:245 · WXA:68 | — | |
| 57 | HM–WXW | AGREE | F2 (thin) | HM:245 · WXW:107 | — | |
| 58 | HM–MOT | AGREE | F2 (thin) | HM:245 · MOT:90 | — | |
| 59 | HM–SDA | AGREE | F2, F11 (thin) | HM:245 · SDA:76 | — | |
| 60 | HM–RTC | AGREE | F2 (thin) | HM:245 · RTC:42 | — | |
| 61 | HM–HDA | AGREE | F2, F10 | HM:245, :835 · HDA:62, :149-152 | — | |
| 62 | HM–PLUG | AGREE | F2 (thin) | HM:245 · PLUG:41 | — | |
| 63 | HM–H75 | AGREE | F2 (thin) | HM:245 · H75 netlist:63 | — | |
| 64 | DS–SPEC | **CONFLICT** | F1 (core voltage as a test condition) | DS:2172-2178 against DS:2159 · SPEC:33 | **NEW-2** | SPEC sides with DS's table. Agree: F2, F5. |
| 65 | DS–PASM2 | AGREE | F5 (thin) | DS:107 · PASM2:692-696 | — | |
| 66 | DS–EVAL | **CONFLICT** | F1 (core voltage as a test condition) | DS:2172-2178 · EVAL:89, :93, :327 (1.8 V) | **NEW-2** | Agree: F2, F3, F5; F8v (DS:2126 VDD 2.2 V = EVAL:354-355); F8i (EVAL:94 300 mA per eight pins = two Vxxyy pins at DS:2138's 120 mA each plus margin: our arithmetic, indicator only). |
| 67 | DS–EC | **CONFLICT** | F1 (core voltage as a test condition) | DS:2172-2178 · EC:59, :81, :113 | **NEW-2** | Agree: F2, F3, F5, F8i. |
| 68 | DS–EC32 | **CONFLICT** | F1 (core voltage as a test condition) | DS:2172-2178 · EC32:87, :122, :150 | **NEW-2** | Agree: F2, F3, F5, F8i. |
| 69 | DS–BB | AGREE | F2, F5, F7, F8i | DS:296, :107, :2130, :2142 · BB:66, :56, :57 | — | BB's 5 V ports use series resistors "for compatibility with the 3.3V P2 I/Os" (BB:57), consistent with DS:2140's diode limit; neither says the pin is 5 V tolerant. |
| 70 | DS–BRK | AGREE | F2, F5, F7, F8i | DS:296, :2130, :2142 · BRK:58, :229, :269-272 | — | BRK:229 "not 5V tolerant" = DS:2130 (≤ Vxxyy + 0.3 V). |
| 71 | DS–MINI | AGREE | F2, F5, F8i | DS:296, :2142 · MINI:45, :232-235 | — | |
| 72 | DS–EAB | AGREE | F2 (thin) | DS:296 · EAB:360 | — | |
| 73 | DS–HYP | AGREE | F2, F11 (thin) | DS:296 · HYP:39 | — | HYP:40 rates the memory's clock figure at 3.0 Vcc while supplying 3.3 V: a device rating, no wrong value (O-5). |
| 74 | DS–CLK | AGREE | F2 (thin) | DS:296 · CLK:104 | — | |
| 75 | DS–WXA | AGREE | F2 (thin) | DS:296 · WXA:68 | — | |
| 76 | DS–WXW | AGREE | F2, F7 | DS:296, :2130 · WXW:111, :173-177 | — | The SIP module's logic follows VIN (3.3 or 5 V); on a P2 the WX adapter feeds 3.3 V (WXA:68). A board's own interface fact, not a chip fact. |
| 77 | DS–MOT | AGREE | F2, F7 | DS:296, :2130, :2140 · MOT:90, :378, :775-779 | — | 5 V is a sensor rail behind 3.9 kΩ series resistors; different things from the 3.3 V pin level. |
| 78 | DS–SDA | AGREE | F2, F11 (thin) | DS:296 · SDA:76 | — | |
| 79 | DS–RTC | AGREE | F2 (thin) | DS:296 · RTC:42 | — | |
| 80 | DS–HDA | AGREE | F2, F10 | DS:296, :1116-1118 · HDA:62, :149-152 | — | |
| 81 | DS–PLUG | AGREE | F2, F7 | DS:296, :2130 · PLUG:41-42 | — | The plug's RX buffer tolerates 5.5 V; its drive is 3.3 V CMOS into the P2 pin. Its own interface. |
| 82 | DS–H75 | AGREE | F2 (thin) | DS:296 · H75 netlist:63 | — | |
| 83 | SPEC–PASM2 | AGREE | F5 (thin) | SPEC:15 · PASM2:692-696 | — | |
| 84 | SPEC–EVAL | AGREE | F1, F2, F5 | SPEC:33, :15 · EVAL:89, :88, :62 | — | |
| 85 | SPEC–EC | AGREE | F1, F2, F5 | SPEC:33, :15 · EC:81, :80, :56 | — | |
| 86 | SPEC–EC32 | AGREE | F1, F2, F5 | SPEC:33, :15 · EC32:122, :121, :116 | — | |
| 87 | SPEC–BB | AGREE | F2, F5 | SPEC:33, :15 · BB:66, :56 | — | |
| 88 | SPEC–BRK | AGREE | F2, F5 | SPEC:33, :15 · BRK:58, :209 | — | |
| 89 | SPEC–MINI | AGREE | F2, F5 | SPEC:33, :15 · MINI:45, :179 | — | |
| 90 | SPEC–EAB | AGREE | F2 (thin) | SPEC:33 · EAB:360 | — | |
| 91 | SPEC–HYP | AGREE | F2 (thin) | SPEC:33 · HYP:39 | — | |
| 92 | SPEC–CLK | AGREE | F2 (thin) | SPEC:33 · CLK:104 | — | |
| 93 | SPEC–WXA | AGREE | F2 (thin) | SPEC:33 · WXA:68 | — | |
| 94 | SPEC–WXW | AGREE | F2 (thin) | SPEC:33 · WXW:107 | — | |
| 95 | SPEC–MOT | AGREE | F2 (thin) | SPEC:33 · MOT:90 | — | |
| 96 | SPEC–SDA | AGREE | F2 (thin) | SPEC:33 · SDA:76 | — | |
| 97 | SPEC–RTC | AGREE | F2 (thin) | SPEC:33 · RTC:42 | — | |
| 98 | SPEC–HDA | AGREE | F2 (thin) | SPEC:33 · HDA:62 | — | |
| 99 | SPEC–PLUG | AGREE | F2 (thin) | SPEC:33 · PLUG:41 | — | |
| 100 | SPEC–H75 | AGREE | F2 (thin) | SPEC:33 · H75 netlist:63 | — | |
| 101 | PASM2–EVAL | AGREE | F5 (thin) | PASM2:692-696 · EVAL:62 | — | |
| 102 | PASM2–EC | AGREE | F5 (thin) | PASM2:692-696 · EC:56 | — | |
| 103 | PASM2–EC32 | AGREE | F5 (thin) | PASM2:692-696 · EC32:116 | — | |
| 104 | PASM2–BB | AGREE | F5 (thin) | PASM2:692-696 · BB:56 | — | |
| 105 | PASM2–BRK | AGREE | F5 (thin) | PASM2:692-696 · BRK:209 | — | |
| 106 | PASM2–MINI | AGREE | F5 (thin) | PASM2:692-696 · MINI:179 | — | |
| 107 | PASM2–EAB | SILENT | — | PASM2 · EAB | — | PASM2 states no supply or header fact. |
| 108 | PASM2–HYP | SILENT | — | PASM2 · HYP:39 | — | |
| 109 | PASM2–CLK | SILENT | — | PASM2 · CLK:104 | — | |
| 110 | PASM2–WXA | SILENT | — | PASM2 · WXA:68 | — | |
| 111 | PASM2–WXW | SILENT | — | PASM2 · WXW:107 | — | |
| 112 | PASM2–MOT | SILENT | — | PASM2 · MOT:90 | — | |
| 113 | PASM2–SDA | SILENT | — | PASM2 · SDA:76 | — | |
| 114 | PASM2–RTC | SILENT | — | PASM2 · RTC:42 | — | |
| 115 | PASM2–HDA | SILENT | — | PASM2 · HDA:62 | — | |
| 116 | PASM2–PLUG | SILENT | — | PASM2 · PLUG:41 | — | |
| 117 | PASM2–H75 | SILENT | — | PASM2 · H75 netlist:63 | — | |
| 118 | EVAL–EC | AGREE | F1, F2, F3, F4, F5, F8i, F11 | EVAL:89, :88, :565-568, :578-581, :62, :94, :707-712 · EC:81, :80, :135-137, :142-145, :56, :82, :291 | — | Different regulators (2 A vs 3 A VDD, 1 MHz vs 750 kHz) are board facts, not the same fact. microSD/flash supply: EVAL's common LDO vs EC's V5663 LDO, both 3.3 V. |
| 119 | EVAL–EC32 | AGREE | F1, F2, F3, F4, F5, F8i, F11 | EVAL:89, :88, :565-568, :578-581 · EC32:122, :121, :174-176, :179-182 | — | EC32 brings out 46 pins (EC32:141) against the chip's 64 (EVAL:62): different layers. |
| 120 | EVAL–BB | AGREE | F2, F4, F5, F6, F8i | EVAL:88, :578-581, :62, :482-491, :94 · BB:66, :141-147, :56, :192-199 | — | |
| 121 | EVAL–BRK | AGREE | F2, F4, F5, F6, F8i | EVAL:88, :578-581, :482-491, :506-527 · BRK:58, :256-268, :208-215, :231-244 | — | Both: two headers without 5 V (P24-P31, P56-P63). |
| 122 | EVAL–MINI | AGREE | F2, F4, F6, F8i | EVAL:578-581, :482-491 · MINI:225-230, :176-185, :194-200 | — | MINI has only five headers (E-048); the Vxx labelling is the same. |
| 123 | EVAL–EAB | AGREE | F6 | EVAL:244-257 · EAB:113-115, :241 | — | Shunt on the 5V pin only = 5 V off at the headers (EVAL:249-252); EAB's Serial Host needs it joined. E-033 (`CONFIRMED`, `SOURCE-ERRATA.md:1230`) is EAB against its own history, not this pair. |
| 124 | EVAL–HYP | AGREE | F2, F6, F11 | EVAL:88, :482-491, :707-712 · HYP:39, :57, :77 | — | HYP: 3.3 V from "the Eval Board I/O LDO", 5 V socket unused, ACC HDR may stay off. |
| 125 | EVAL–CLK | AGREE | F2, F6 | EVAL:88, :482-491 · CLK:64, :81-84, :104, :117 | — | Header pin 12 `VIO_3V3`, pin 11 `5V` read in the sheet's numbering; HUB75's photo reading (row 1 `VIO3V3 / 5V`) is the same pair of pins seen from the other end (see 225). |
| 126 | EVAL–WXA | AGREE | F2, F6 | EVAL:88, :521-527 · WXA:68, :52 | — | The RES-marked P56-P63 header is the WX adapter's. |
| 127 | EVAL–WXW | AGREE | F2 (thin) | EVAL:88 · WXW:107 | — | |
| 128 | EVAL–MOT | AGREE | F2, F6 | EVAL:88, :482-491 · MOT:90, :206-212 | — | |
| 129 | EVAL–SDA | AGREE | F2, F6, F11 | EVAL:88, :707-712 · SDA:71-85 | — | |
| 130 | EVAL–RTC | AGREE | F2, F6 | EVAL:88, :482-491 · RTC:42, :56 | — | |
| 131 | EVAL–HDA | AGREE | F2, F6 | EVAL:88, :482-491 · HDA:62, :82, :140 | — | |
| 132 | EVAL–PLUG | AGREE | F2 (thin) | EVAL:88 · PLUG:41 | — | |
| 133 | EVAL–H75 | AGREE | F2, F6 | EVAL:88, :244-257 · H75 netlist:63, :85-88, :101 | — | HUB75 takes its 5 V from the Eval header's 5V pin (J2 pin 7); EVAL ships that pin unrouted (ACC HDR jumper OFF, :249-252). A usage note, not a conflict. |
| 134 | EC–EC32 | AGREE | F1, F2, F3, F4, F5, F8i, F11 | EC:81, :80, :135-137, :142-145, :56, :82, :291 · EC32:122, :121, :174-176, :179-182, :116, :123, :359 | — | Same text. EC32:171 "the 8 LDO regulators" against six V pins on its edge connector: O-4, handed to 14b. |
| 135 | EC–BB | AGREE | F2, F4, F5, F8i | EC:80, :142-145, :56, :82 · BB:66, :141-147, :56 | — | |
| 136 | EC–BRK | AGREE | F2, F4, F5, F8i | EC:80, :142-145 · BRK:58, :256-268, :209 | — | |
| 137 | EC–MINI | AGREE | F2, F4, F8i | EC:80, :142-145 · MINI:45, :225-230 | — | |
| 138 | EC–EAB | AGREE | F2 (thin) | EC:80 · EAB:360 | — | |
| 139 | EC–HYP | AGREE | F2, F11 | EC:80, :291 · HYP:39 | — | |
| 140 | EC–CLK | AGREE | F2 (thin) | EC:80 · CLK:104 | — | |
| 141 | EC–WXA | AGREE | F2 (thin) | EC:80 · WXA:68 | — | |
| 142 | EC–WXW | AGREE | F2 (thin) | EC:80 · WXW:107 | — | |
| 143 | EC–MOT | AGREE | F2 (thin) | EC:80 · MOT:90 | — | |
| 144 | EC–SDA | AGREE | F2, F11 | EC:80, :291 · SDA:71-76 | — | microSD from the V5663 3.3 V LDO against the add-on's 3.3 V `VIO3V3`. |
| 145 | EC–RTC | AGREE | F2 (thin) | EC:80 · RTC:42 | — | |
| 146 | EC–HDA | AGREE | F2 (thin) | EC:80 · HDA:62 | — | |
| 147 | EC–PLUG | AGREE | F2 (thin) | EC:80 · PLUG:41 | — | |
| 148 | EC–H75 | AGREE | F2 (thin) | EC:80 · H75 netlist:63 | — | |
| 149 | EC32–BB | AGREE | F2, F4, F8i | EC32:121, :179-182, :123 · BB:66, :141-147 | — | |
| 150 | EC32–BRK | AGREE | F2, F4, F8i | EC32:121, :179-182 · BRK:58, :256-268 | — | |
| 151 | EC32–MINI | AGREE | F2, F4, F8i | EC32:121, :179-182 · MINI:45, :225-230 | — | |
| 152 | EC32–EAB | AGREE | F2 (thin) | EC32:121 · EAB:360 | — | |
| 153 | EC32–HYP | AGREE | F2, F11 | EC32:121, :359 · HYP:39 | — | EC32's PSRAM supply is not stated (F11), so no memory-supply fact is shared. |
| 154 | EC32–CLK | AGREE | F2 (thin) | EC32:121 · CLK:104 | — | |
| 155 | EC32–WXA | AGREE | F2 (thin) | EC32:121 · WXA:68 | — | |
| 156 | EC32–WXW | AGREE | F2 (thin) | EC32:121 · WXW:107 | — | |
| 157 | EC32–MOT | AGREE | F2 (thin) | EC32:121 · MOT:90 | — | |
| 158 | EC32–SDA | AGREE | F2, F11 | EC32:121, :359 · SDA:71-76 | — | |
| 159 | EC32–RTC | AGREE | F2 (thin) | EC32:121 · RTC:42 | — | |
| 160 | EC32–HDA | AGREE | F2 (thin) | EC32:121 · HDA:62 | — | |
| 161 | EC32–PLUG | AGREE | F2 (thin) | EC32:121 · PLUG:41 | — | |
| 162 | EC32–H75 | AGREE | F2 (thin) | EC32:121 · H75 netlist:63 | — | |
| 163 | BB–BRK | AGREE | F2, F4, F5, F6, F7, F8i | BB:66, :141-147, :56, :192-199, :57 · BRK:58, :256-268, :209, :208-215, :206, :229 | — | BB's 5 V ports have series resistors for the 3.3 V pins (BB:57); BRK says the I/O pins are not 5 V tolerant (BRK:229): complementary, not a conflict. |
| 164 | BB–MINI | AGREE | F2, F4, F6, F8i | BB:66, :141-147, :192-199 · MINI:45, :225-230, :176-185 | — | |
| 165 | BB–EAB | AGREE | F2, F6 | BB:192-199 · EAB:113-115 | — | |
| 166 | BB–HYP | AGREE | F2, F6 | BB:66, :192-199 · HYP:39, :57 | — | |
| 167 | BB–CLK | AGREE | F2, F6 | BB:66, :192-199 · CLK:81-84, :104 | — | |
| 168 | BB–WXA | AGREE | F2, F6 | BB:66, :192-199, :206-207 · WXA:68 | — | |
| 169 | BB–WXW | AGREE | F2, F7 | BB:66, :57 · WXW:111, :173-177 | — | |
| 170 | BB–MOT | AGREE | F2, F6, F7 | BB:57, :192-199 · MOT:775-779, :206-212 | — | Both put series resistors between 5 V devices and the 3.3 V pins. |
| 171 | BB–SDA | AGREE | F2, F6 | BB:66, :192-199 · SDA:71-85 | — | |
| 172 | BB–RTC | AGREE | F2, F6 | BB:66 · RTC:42, :56 | — | |
| 173 | BB–HDA | AGREE | F2, F6 | BB:66 · HDA:62, :82, :140 | — | |
| 174 | BB–PLUG | AGREE | F2, F7 | BB:66 · PLUG:41-42 | — | |
| 175 | BB–H75 | AGREE | F2, F6 | BB:192-199 · H75 netlist:85-88, :101, :108 | — | A named host board of H75 (designer statement (a)). |
| 176 | BRK–MINI | AGREE | F2, F4, F6, F8i | BRK:58, :256-268, :269-272 · MINI:45, :225-235 | — | Both: "DO NOT join the Vxx pins together". |
| 177 | BRK–EAB | AGREE | F2, F6 | BRK:208-215 · EAB:113-115 | — | |
| 178 | BRK–HYP | AGREE | F2, F6 | BRK:58, :269-272 · HYP:39, :57 | — | See GAP-NEW-1 (the dual-header rail question). |
| 179 | BRK–CLK | AGREE | F2, F6 | BRK:58, :269-272 · CLK:81-84, :164 | Q-010 (open, `KNOWLEDGE-GAPS.md:113`) | Whether the click adapter's `_A` and `_B` rails are commoned is not drawn (CLK:83-84); BRK:269-272 forbids joining Vxx pins. Undecidable from the documents: Q-010 already holds it. |
| 180 | BRK–WXA | AGREE | F2, F6 | BRK:58, :242-244 · WXA:68 | — | |
| 181 | BRK–WXW | AGREE | F2, F7 | BRK:58, :229 · WXW:111, :173-177 | — | |
| 182 | BRK–MOT | AGREE | F2, F6, F7 | BRK:229, :208-215 · MOT:775-779, :305-312 | — | MOT feeds its two boost supplies from the upper and lower header's own `VIO3V3` (MOT:305, :311), not joined. |
| 183 | BRK–SDA | AGREE | F2, F6 | BRK:58, :208-215 · SDA:71-85 | — | |
| 184 | BRK–RTC | AGREE | F2, F6 | BRK:58 · RTC:42, :56 | — | |
| 185 | BRK–HDA | AGREE | F2, F6 | BRK:58 · HDA:62, :82, :140 | — | |
| 186 | BRK–PLUG | AGREE | F2, F7 | BRK:58, :229 · PLUG:41-42 | — | |
| 187 | BRK–H75 | AGREE | F2, F6 | BRK:58, :208-215 · H75 netlist:85-88, :101 | — | BRK is not among H75's confirmed host boards (designer statement (a)); the pair is about the header pins only. |
| 188 | MINI–EAB | AGREE | F2, F6 | MINI:176-185 · EAB:113-115 | — | |
| 189 | MINI–HYP | AGREE | F2, F6 | MINI:45, :232-235 · HYP:39, :57 | — | See GAP-NEW-1. |
| 190 | MINI–CLK | AGREE | F2, F6 | MINI:45, :232-235 · CLK:81-84 | Q-010 (open, `KNOWLEDGE-GAPS.md:113`) | As pair 179. |
| 191 | MINI–WXA | AGREE | F2, F6 | MINI:45, :194-200 · WXA:68 | — | |
| 192 | MINI–WXW | AGREE | F2 (thin) | MINI:45 · WXW:107 | — | |
| 193 | MINI–MOT | AGREE | F2, F6 | MINI:176-185 · MOT:154-170, :305-312 | — | MOT names the Mini Breakout as its example host (MOT:154-157). |
| 194 | MINI–SDA | AGREE | F2, F6 | MINI:45, :176-185 · SDA:71-85 | — | |
| 195 | MINI–RTC | AGREE | F2, F6 | MINI:45 · RTC:42, :56 | — | |
| 196 | MINI–HDA | AGREE | F2, F6 | MINI:45 · HDA:62, :82, :140 | — | |
| 197 | MINI–PLUG | AGREE | F2 (thin) | MINI:45 · PLUG:41 | — | |
| 198 | MINI–H75 | AGREE | F2, F6 | MINI:176-185 · H75 netlist:85-88, :101 | — | A named host board of H75. |
| 199 | EAB–HYP | AGREE | F2, F6 | EAB:113-115, :218-221 · HYP:57, :77 | — | Both: 5 V comes from the host's ACC HDR/5V pin only when a board needs it; HYP does not. |
| 200 | EAB–CLK | AGREE | F2, F6 | EAB:241 · CLK:64, :104 | — | |
| 201 | EAB–WXA | AGREE | F2, F6 | EAB:241 · WXA:68 | — | |
| 202 | EAB–WXW | AGREE | F2 (thin) | EAB:360 · WXW:107 | — | |
| 203 | EAB–MOT | AGREE | F2, F6 | EAB:241 · MOT:206-212 | — | |
| 204 | EAB–SDA | AGREE | F2, F6 | EAB:241 · SDA:71-85 | — | |
| 205 | EAB–RTC | AGREE | F2, F6 | EAB:241 · RTC:56 | — | |
| 206 | EAB–HDA | AGREE | F2, F6 | EAB:241 · HDA:82, :140 | — | |
| 207 | EAB–PLUG | AGREE | F2 (thin) | EAB:360 · PLUG:41 | — | |
| 208 | EAB–H75 | AGREE | F2, F6 | EAB:218-221, :241 · H75 netlist:85-88, :101 | — | EAB's "ACC 5V" pad is the accessory socket's 5 V, the pin H75 uses. |
| 209 | HYP–CLK | AGREE | F2, F6 | HYP:39, :57 · CLK:81-84, :104 | Q-010 (open, `KNOWLEDGE-GAPS.md:113`) | Both dual-header boards; neither states whether the two headers' 3.3 V pins are joined. |
| 210 | HYP–WXA | AGREE | F2, F6 | HYP:39 · WXA:68 | — | |
| 211 | HYP–WXW | AGREE | F2 (thin) | HYP:39 · WXW:107 | — | |
| 212 | HYP–MOT | AGREE | F2, F6 | HYP:57 · MOT:206-212 | — | |
| 213 | HYP–SDA | AGREE | F2, F6, F11 | HYP:39, :57 · SDA:71-85 | — | Both: 3.3 V from `VIO3V3`/the I/O LDO, 5 V not used. |
| 214 | HYP–RTC | AGREE | F2, F6 | HYP:39 · RTC:42, :56 | — | |
| 215 | HYP–HDA | AGREE | F2, F6 | HYP:39, :57 · HDA:82, :140 | — | |
| 216 | HYP–PLUG | AGREE | F2 (thin) | HYP:39 · PLUG:41 | — | |
| 217 | HYP–H75 | AGREE | F2, F6 | HYP:57 · H75 netlist:88, :108 | — | |
| 218 | CLK–WXA | AGREE | F2, F6 | CLK:104 · WXA:68 | — | |
| 219 | CLK–WXW | AGREE | F2 (thin) | CLK:104 · WXW:107 | — | |
| 220 | CLK–MOT | AGREE | F2, F6 | CLK:64, :75, :117 · MOT:206-212 | — | Click uses both `5V_A` and `VIO_3V3_A` (CLK:81-84); MOT leaves the 5 V pin unconnected: different boards, same pin meaning. |
| 221 | CLK–SDA | AGREE | F2, F6 | CLK:104 · SDA:71-85 | — | |
| 222 | CLK–RTC | AGREE | F2, F6 | CLK:104 · RTC:56 | — | |
| 223 | CLK–HDA | AGREE | F2, F6 | CLK:64, :75 · HDA:82, :140; AUD sheet 2 J101 pins 11, 12 | — | Same pin numbering: pin 11 5 V, pin 12 `VIO_3V3` (CLK:64 = AUD J101 pin 12). |
| 224 | CLK–PLUG | AGREE | F2 (thin) | CLK:104 · PLUG:41 | — | |
| 225 | CLK–H75 | AGREE | F2, F6 | CLK:64, :75 · H75 netlist:101, :108 | — | Row 6 of the click sheet (pins 11, 12 = 5 V, `VIO_3V3`) is HUB75's row 1 (`VIO3V3 / 5V`) turned end for end; row 1 of the click sheet is GND (`Vss`), HUB75's row 6. Header geometry belongs to 14c. |
| 226 | WXA–WXW | AGREE | F2, F7 | WXA:68 · WXW:106-107, :291-292 | — | The adapter feeds 3.3 V; the module's VIN accepts 3.3 V or 5 V (SIP) and 3.3 V (DIP). |
| 227 | WXA–MOT | AGREE | F2, F6 | WXA:68 · MOT:206-212 | — | |
| 228 | WXA–SDA | AGREE | F2, F6 | WXA:68 · SDA:71-76 | — | |
| 229 | WXA–RTC | AGREE | F2, F6 | WXA:68 · RTC:56 | — | |
| 230 | WXA–HDA | AGREE | F2, F6 | WXA:68 · HDA:82 | — | |
| 231 | WXA–PLUG | AGREE | F2 (thin) | WXA:68 · PLUG:41 | — | |
| 232 | WXA–H75 | AGREE | F2, F6 | WXA:68 · H75 netlist:108 | — | |
| 233 | WXW–MOT | AGREE | F2, F7 | WXW:111, :173-177 · MOT:90, :775-779 | — | Both bridge a 3.3 V P2 pin to 5 V devices at their own boundary. |
| 234 | WXW–SDA | AGREE | F2 (thin) | WXW:107 · SDA:76 | — | |
| 235 | WXW–RTC | AGREE | F2 (thin) | WXW:107 · RTC:42 | — | |
| 236 | WXW–HDA | AGREE | F2 (thin) | WXW:107 · HDA:62 | — | |
| 237 | WXW–PLUG | AGREE | F2, F7 | WXW:111, :173-177 · PLUG:41-42 | — | Both: 3.3 V drive with 5 V-tolerant or selectable input (module VIN / plug RX buffer). |
| 238 | WXW–H75 | AGREE | F2 (thin) | WXW:107 · H75 netlist:63 | — | |
| 239 | MOT–SDA | AGREE | F2, F6 | MOT:206-212, :305-312 · SDA:71-85 | — | Both: 5 V pin not connected, `VIO3V3` drawn. |
| 240 | MOT–RTC | AGREE | F2, F6 | MOT:206-212 · RTC:56 | — | |
| 241 | MOT–HDA | AGREE | F2, F6 | MOT:206-212 · HDA:82, :140 | — | |
| 242 | MOT–PLUG | AGREE | F2, F7 | MOT:90, :775-779 · PLUG:41-42 | — | |
| 243 | MOT–H75 | AGREE | F2, F6 | MOT:206-212 · H75 netlist:85-88, :108 | — | MOT leaves the 5 V pin N/C and draws `VIO3V3`; H75 leaves `VIO3V3` N/C and draws 5 V: opposite choices of the same two pins, no conflict (5 V rail against 3.3 V logic). |
| 244 | SDA–RTC | AGREE | F2, F6 | SDA:71-85 · RTC:56 | — | |
| 245 | SDA–HDA | AGREE | F2, F6 | SDA:71-85 · HDA:82, :140 | — | |
| 246 | SDA–PLUG | AGREE | F2 (thin) | SDA:76 · PLUG:41 | — | |
| 247 | SDA–H75 | AGREE | F2, F6 | SDA:71-85 · H75 netlist:88, :108 | — | |
| 248 | RTC–HDA | AGREE | F2, F6 | RTC:42, :56 · HDA:62, :82 | — | Both guides say "3.3 V signal levels" (RTC:22, HDA:21). |
| 249 | RTC–PLUG | AGREE | F2 (thin) | RTC:42 · PLUG:41 | — | |
| 250 | RTC–H75 | AGREE | F2, F6 | RTC:56 · H75 netlist:108 | — | |
| 251 | HDA–PLUG | AGREE | F2 (thin) | HDA:62 · PLUG:41 | — | |
| 252 | HDA–H75 | AGREE | F2, F6 | HDA:82, :140; AUD sheet 2 J101 pin 12, sheet 3 J201 pins 11, 12 · H75 netlist:88, :108 | — | H75 reads two `VIO3V3` pins as no-connect, as the DAC board's J201 does (AUD sheet 3, READ). |
| 253 | PLUG–H75 | AGREE | F2 (thin) | PLUG:41 · H75 netlist:63 | — | |

**Count.** 253 rows = the matrix's 253. AGREE 226 · CONFLICT 6 · SILENT 21 · UNDECIDED 0.
CONFLICT rows: 3, 44, 64, 66, 67, 68 (all on NEW-2). SILENT rows: 33-40, 42, 43 (V55) and 107-117 (PASM2).
Every other row is AGREE (rows 3 and 44 and the rest of the DS conflicts also carry their agreeing facts in the note).

## Existing entries linked

- **E-048** (`CONFIRMED`, `SOURCE-ERRATA.md:1648`): the Edge Mini Breakout guide's "64 pins connect to an accessory header" against its own 40-pin statements. Not a pair conflict here (a board's own count, not the chip's 64, which MINI:179 states correctly); one further locator is proposed below.
- **E-033** (`CONFIRMED`, `SOURCE-ERRATA.md:1230`): the Rev B 5 V shunt note's board attribution, EAB against its own history. Noted at pair 123; not a pair conflict.
- **Q-010** (open, `KNOWLEDGE-GAPS.md:113`): whether the click adapter's `_B` rails are commoned with `_A`. Linked at pairs 179, 190, 209.
- Topic 7 (`topic-07-results.md:48-54`, F2): the per-group trap (four-pin chip groups, eight-pin board groups): followed, no conflict filed; E-071/E-072 are topic 3's (crystal), E-084 is topic 9's: none bears on a pair here.
- **Negative control.** The sweep head maps no kind-(ii) entry to topic 14, so there is no control row to find.

## Proposed entries (placeholder IDs; the arbiter allocates)

### NEW-2 — the Datasheet's Vol/Voh conditions say "VDD=3.3V"; the same Datasheet, the Silicon Doc, the Hardware Manual and the boards give VDD (the core) as 1.8 V and 2.2 V absolute maximum · proposed `CONFIRMED`

(Numbered NEW-2 because NEW-1 below was found first; the arbiter may renumber.)

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Datasheet**, 2022/11/01 | p.48, *DC Characteristics*, Vol and Voh rows | *"Vol Output Low Voltage VDD=3.3V, sinking 1mA 15 mV / VDD=3.3V, sinking 10mA 160 / VDD=3.3V, sinking 30mA 510"*; *"Voh Output High Voltage (relative to Vxxyy) VDD=3.3V, sourcing 1mA -6 mV / ... -170 / ... -580"* | `sources/p2-datasheet/p2-datasheet-text.txt:2172-2178` |
| Against (same document) | same | p.47, *DC Characteristics* | *"Vdd Core Supply Voltage 1.7 1.8 1.9 V"*; *"Vxxyy VIO Supply Voltage 3.15 3.3 3.45 V"* | `:2159`, `:2161` |
| Against (same document) | same | p.47, *Absolute Maximum Ratings* | *"Voltage on VDD with respect to GND -0.3 V to +2.2 V"* | `:2126` |
| Against (same document) | same | p.48, Iq rows | *"Vxxyy = 3.3V, VDD = 1.8V"* | `:2181`, `:2184` |
| Against | **Propeller 2 Documentation** v35 · **P2 Hardware Manual** 2022-11-01 | pin descriptions | *"VDD \| - \| 1.8 \| Core power"* | `silicon-doc-text.txt:233` · `p2-hardware-manual-text-2026-11-27.txt:243` |

**OUR FINDING (proposed).** The Vol/Voh conditions name the core supply where the I/O supply is meant: the Voh column
is itself "relative to Vxxyy", the Iq rows two lines below name `Vxxyy = 3.3V` correctly, and 3.3 V on VDD would be
1.1 V above the Datasheet's own VDD maximum. The Datasheet also calls the four-pin blocks a "clean analog Vdd
reference" (`DS:116`, "Externally powered in blocks of 4"): the same loose use of the core's name for the I/O supply,
folded in here as a secondary locator. Six pairs are CONFLICT on this (3, 44, 64, 66, 67, 68): each other document
states VDD as 1.8 V; DS's own table agrees with them.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: "Vxxyy=3.3V" in the conditions column. Erratum,
primary kind (i) (the document against itself, three statements against one label), secondary (ii).

**Evidence tier:** the documents read directly (four Parallax documents plus three board guides); no bench, none
needed. · **Reached our KB?** **Follows the document:** `architecture/io_pin_timing.yaml:222`, `:229` and
`architecture/system-registers/dira-dirb-registers.yaml:102` serve "VDD = 3.3 V" as the Vol/Voh condition (grepped
2026-11-30; read for comparison only). Related, outside this unit: the Iq conditions' "P0..P64" (`DS:2180`, `:2183`)
names a pin the chip does not have (O-3, handed to 13a).

### NEW-1 — the HD Audio guide's DAC board lists "Supply voltage: +3.3 VDC" while its own pin table, and the schematic, leave the DAC board's supply pin not connected · proposed `CONFIRMED` (judgement call, see below)

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 HD Audio Add-on Set (#64014)** v1.0 10/2022 | p.4, DAC *Key Specifications* | *"Supply voltage: +3.3 VDC"* | `sources/P2-HD-Audio-Add-on/P2-HD-Audio-Add-on-text.txt:123` |
| Against (same document) | same | p.5, DAC *Pin Connections* | *"VIO3V3 N/C Not Connected"* | `:140` |
| Against (the schematic, same set) | #64014 Rev A schematic, sheet 3 (64014D DAC board), zone J201 | pins 11, 12 | no-connect marks on both (reading `READ`, witnessed by crop `j201` and the guide's line 140) | `P2-HD-Audio-Add-on-complete-extraction-audit.md:187` |
| Same document, the ADC board | same guide | p.2, ADC *Pin Connections* | *"VIO3V3 3V3 Supply voltage - 3.3V voltage required to power the ADC board"* | `:82-83` |

**OUR FINDING (proposed).** The DAC board draws no supply from the accessory header (sheet 3's J201 pins 11 and 12
are both no-connect; the board carries a passive output network and the P2 smart pins drive it). The key-specification
line is the ADC board's, carried to the DAC table. The guide does not say what "Supply voltage" means for a board with
no supply pin; read as the logic level of the driving pins it is 3.3 V and true, read as a supply it contradicts the
pin table. **This is a judgement call:** if the arbiter reads "Supply voltage" there as the drive level, it is an
observation, not an erratum. No pair verdict depends on it (HDA's pairs are AGREE on the ADC board's 3.3 V supply).

**Would it disappear if Parallax fixed the document tomorrow?** Yes: remove the line or say "none; driven by the P2 pins". Erratum, kind (i).

**Evidence tier:** the guide against itself plus the schematic zone read (`READ`); no bench. · **Reached our KB?**
**Follows both unreconciled:** `hardware/addon-hd-audio.yaml:120` serves "N/C - Not Connected on the DAC board" while `:142` and `:152` serve "+3.3 VDC" and "+3.3 VDC (both boards)" (read for comparison only).

### F-NEW-1 — served YAML repeats "VDD = 3.3 V" as the Vol/Voh condition

`architecture/io_pin_timing.yaml:222`, `:229` and `architecture/system-registers/dira-dirb-registers.yaml:102` carry
the Datasheet's label; the correction wording follows NEW-2 once the arbiter files it (the core supply is 1.8 V
everywhere else in the served KB). The difference is a stated rail, not a code symbol; whether it counts as an F-entry
under the "code difference" rule is the arbiter's ruling.

### GAP-NEW-1 — do the dual-header add-on boards join the two headers' 3.3 V pins, against the Edge breakout guides' "DO NOT join the Vxx pins together"?

`BRK:269-272` and `MINI:232-235` warn against joining Vxx outputs. `HYP:39` says its 3.3 V is "supplied by P2-ES Eval
Board I/O LDO regulator" across two 2x6 headers (IO+0..IO+15, two different LDO groups on the Eval Board) and no
captured document says whether the board commons the two `VIO3V3` pins; the click adapter's sheet leaves the same
question open (Q-010). The Motor Driver feeds its two boost supplies from the two headers separately
(`MOT:305`, `:311`) and the HD Audio ADC/DAC boards draw or leave unconnected one pin each. Settled only by the
HyperRAM/HyperFlash schematic (linked from its guide, not in the corpus) or Parallax.

### Additions proposed to existing rows

- **E-048** (`CONFIRMED`, `SOURCE-ERRATA.md:1648`): one further locator on the same slip, in the text beside the figure: `edge-mini-breakout-text.txt:229-230` (*"The two digits after the V refer to the first of 8 I/O pins that the LDO provides power to. For example in the image, V48 would mean VIO voltage for I/O pins 48 to 55."*) names a Vxx header (P48-P55) the board does not have (`:25-26`, `:35`); the E-048 entry already records the figure of that header.

## Observations not filed

- **O-1** The Silicon Doc's pin table lists a ground (`VSS`) and per-group `GIO_{x}_{y}` pins (`SD:234-236`); the Hardware Manual and Datasheet list one GND exposed pad "for core and smart pins" (`HM:241`, `DS:271-272`, `:286-288`). Die-level names against the package; AGREE with a note (pairs 2, 3). No document says the TQFP-100 has separate GIO pins; the package documents say its grounds go to the pad.
- **O-3** `DS:2180`, `:2183` Iq conditions "P0..P64": the chip has P0..P63. Handed to 13a (DC/AC limits) with NEW-2, which that unit may reach by the same table.
- **O-4** `EC32:120`, `:171` (*"grouped in 8 sets of 8 I/Os"*, *"The 8 LDO regulators ... power the P2 I/O smart-pins"*) against its own 46 accessible pins and six `Vxx` pins listed on the edge connector (`:430-456`; P40-P57 go to the on-module RAM). Text carried from the standard module; no wrong value stated. Handed to 14b (the Edge guides).
- **O-5** `HYP:40` rates the memory's 100 MHz figure "at 3.0 Vcc" while `HYP:39` supplies 3.3 V: a device rating against a board supply, no wrong value.
- **O-6** `SD:101`'s +25 % stress test (4.125 V on VIO) is a proposal in the history entry ("we could lower ..."), not an adopted level, and a production test, not a rating; `DS:2128` gives 4.0 V absolute maximum. Left for 13a's limits comparison; no 14a pair turns on it.
- **O-7** `AUD` sheet 2, U102 "300mA, 3.0V" (the ADC board's AVDD regulator, `UNCONFIRMED`, `AUD:154-155`): a reading the audit marks unconfirmed, not a side; the guide states no AVDD.
- **O-8** The guides' header pin numbering differs between sheets (the click sheet numbers row-wise, the HUB75 sheet column-wise); the pin meanings agree (pair 225). Belongs to 14c.

## Questions

None. (No command was needed beyond Read and one-command grep/find calls.)
