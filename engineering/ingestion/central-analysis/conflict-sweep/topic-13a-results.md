# Topic 13a — pin electrical: DC/AC characteristics and limits: pair results (task «#504», sub-topic 13a)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, Splits table: **13a k = 14, 91 pairs**;
91 pair rows below (13+12+11+10+9+8+7+6+5+4+3+2+1).

**Passages.** The arbiter's hit lines (`hits-13a.txt`, 145 lines) were taken as where to read. Every capture was read at its hits and
around them; lines read beyond the hits and used below are named in the fact table. Three captures needed more than the hit:
the Datasheet's Absolute Maximum / DC / AC pages (`DS:2111-2210`), the Silicon Doc's news entry on latch-up and ESD
(`SD:92-105`), and the Edge Breakout Board's ratings table, whose narrative capture prints cells out of column order
(`EBO:449-457`: "3.6 / V / 3.3"). The last was checked against the PDF with `pdftotext -layout -f 10 -l 10` on
`sources/edge-breakout-board/64029-P2-Edge-Breakout-Board-Guide-20230301.pdf`: the RESn row reads Recommended 3.3, Maximum 3.6,
as the other four guides do, and the PDF carries a fourth row "P0 - P63 Source or sink current per I/O pin · Maximum 30 mA"
(capture `:441-447`). The three Edge guides whose tables print one cell per line (EC32, EBB, EBO) read the same way.

**Capture keys** (all under `engineering/ingestion/sources/`):

| Key | Document | Capture |
|---|---|---|
| SD | Propeller 2 Documentation v35 (Silicon Doc) | `silicon-doc/silicon-doc-text.txt` |
| V55 | Spin2 Documentation v55 | `spin2-v55/spin2-v55-text-2026-11-27.txt` |
| HM | P2 Hardware Manual, 2022-11-01 | `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` |
| DS | P2 Datasheet, 2022/11/01 | `p2-datasheet/p2-datasheet-text.txt` |
| ROM | ROM Booter v33_01j listing (silicon) | `rom-booter/rom_booter_v33_01j.lst` |
| EVAL | #64000 Eval Board Rev C guide v2.0 29/6/2020 | `p2-eval-board/p2-eval-board-text.txt` |
| EC | P2 Edge Module #P2-EC v3.0 6/3/2022 | `edge-standard-module/edge-standard-module-text.txt` |
| EC32 | P2 Edge Module #P2-EC32MB v2.0 5/23/2022 | `edge-32mb-module/edge-32mb-module-narrative.txt` |
| EBB | P2 Edge Module Breadboard #64020 v1.2 01/07/2021 | `edge-module-breadboard/edge-module-breadboard-narrative.txt` |
| EBO | P2 Edge Breakout Board #64029 v1.0 03/01/2023 | `edge-breakout-board/edge-breakout-board-narrative.txt` |
| EMB | P2 Edge Mini Breakout Board #64019 v1.1 11/30/2020 | `edge-mini-breakout/edge-mini-breakout-text.txt` |
| MD | Universal Motor Driver P2 Add-on #64010 | `p2-universal-motor-driver/p2-universal-motor-driver-text.txt` |
| HD | P2 HD Audio Add-on | `P2-HD-Audio-Add-on/P2-HD-Audio-Add-on-text.txt` |
| PP | Prop Plug #32201 Rev E v3.0 2/03/2021 | `propplug-rev-e/propplug-rev-e-text.txt` |

**Shared-fact rule used here** (the two layers of the unit notes). The chip's own limits and characteristics are chip facts, stated
by SD, HM, DS and, where they restate them, by the board guides. A board guide's rating for its own connector, its own
supply or its own component input (the Edge "Recommend and Absolute Maximum Ratings" row for the 5 V barrel jack, the Motor
Driver's gate-driver input thresholds, the Prop Plug's buffered receive input, the Eval Board's USB 5.5 V) is a board fact: it is
compared with a chip document only where it restates the chip's limit. Board power lines ("input current requirements",
"input voltage range 5-16 VDC", `EC:71`, `:126`, `EC32:114`, `:167`, `EBB:61-62`, `EBO:53-54`, `EMB:41-42`, `EVAL:82`, `:90`, `MD:71`)
are sub-topic 14e's and appear only as a note. The reset function and reset hardware is topic 8c's (`topic-08bc-results.md`); the
clock and power figures (the AC `Freq`/`Cin` rows, VDD/Vxxyy supply ranges) are topic 3's, whose E-007 ruling is that an AC maximum
against an overclock remark is framing.

---

## 13a — pin electrical: DC/AC characteristics and limits

### Fact table (what each document states on 13a)

| Fact | SD | V55 | HM | DS | ROM | EVAL | EC | EC32 | EBB | EBO | EMB | MD | HD | PP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A. I/O logic level / pin supply | each pin circuit "3.3V", powered from its local 3.3V supply pin (`:3867`, `:3869`) | — | "1.8 V Core, 3.3 V I/O" (`:202`); P0-63 "0 to 3.3" (`:244`); pin circuit on its local 3.3 V supply (`:746`, `:783`) | Vxxyy 3.15 / 3.3 / 3.45 V (`:2161`) | — | smart pin supply 3.3 V (`:88`); "3.3 V logic level" (`:848-868`) | "3.3 V logic level" (`:331-354`) | same (`:430-455`) | same (`:255-290`) | same (`:58`, `:302-337`) | same (`:254-275`) | IO+[0…15] logic voltage 3.3 V (`:483-489`) | — | UART "True 3.3V CMOS drive output and TTL input" (`:41`) |
| B. Per-pin source/sink current | — (read whole: no mA limit in SD) | — | "Max current per I/O +/- 30mA" (`:213`) | Absolute Maximum: "Max. allowable current per I/O pin ±30 mA" (`:2142`); Vol/Voh at 1/10/30 mA (`:2172-2178`) | — | "source or sink 30 mA per I/O pin" ×8 groups (`:848-868`) | same ×8 (`:331-354`) | same (`:430-455`) | same (`:255-290`) | `:58`, `:302-337`; ratings row "30 mA" Maximum (`:441-447`; PDF p.10) | same ×8 (`:254-275`) | — | — | — |
| C. Pin voltage limit; 5 V tolerance | news entry: latch-up on VIO "as early as 4.3V"; 4.62 V stress triggered it; stress test lowered to +25%, peak 4.125 V (`:92-101`) | — | — | Absolute Maximum: Vxxyy −0.3 to +4.0 V; "all other pins" −0.3 to (Vxxyy + 0.3 V); footnote: pin voltages may be exceeded if the protection-diode forward current (±10 mA) is not (`:2128-2149`) | — | — (its "absolute maximum" lines are the 5 V USB input `:82` and VDD `:354-355`) | Ratings table: "P0 - P63 Any I/O Pin" 3.3 recommended / 3.6 maximum V; "RESn Reset input, active low" 3.3 / 3.6 V (`:414-416`) | same (`:580-608`) | same, barrel jack 5 / 5.5 V (`:408-434`); eight 5 V servo/sensor ports "with series resistors for compatibility with the 3.3V P2 I/Os" (`:57`), 1K series resistor per pin (`:127-129`) | same, barrel jack 5 / 5.5 V (`:421-455`); "ALL I/O PINS OPERATE AT 3.3V LOGIC LEVEL AND ARE NOT 5V TOLERANT !" (`:227-229`) | same (`:322-324`) | Absolute Maximum Ratings: IO+[0…15] logic voltage 3.3 V (`:531-560`) | — | its own buffered RX input "compatible with 3.3V and 5V signals, tolerant to 5.5V" (`:42`) |
| D. ESD | "4kV human body model and 2kV machine model" (`:105`) | — | — | HBM (JS-001) 4 kV; CDM (JS-002) 1 kV (`:2144-2146`) | — | — | — | — | — | — | — | — | — | — |
| E. Leakage | clock stopped "100 µA, due to leakage" (`:222`) | — | — | same line (`:138`); Iil input leakage ±0.1 typ / ±10 µA max, Vin = GND or Vio (`:2165`); Iq Vdd 40 µA, Iq Vxxyy 0.5 µA at RESn = 0 (`:2180-2184`) | — | — | — | — | — | — | — | — | — | — |
| F. Schmitt input mode | "Logic, Schmitt, pin-to-pin-comparator … input modes" (`:202`) | `P_SCHMITT_A`, `_A_FB`, `_B_FB` (`:4745-4752`) | Pin Schmitt / Adj Schmitt rows (`:833`) | same rows (`:1103-1105`); feature line (`:112`) | — | "SCHMITT and LOGIC modes" (`:835`) | same (`:22`, `:325`); the on-board LED buffer is a "dual Schmitt-trigger buffer" (`:232`), a board IC | same (`:26`, `:421`; `:306`) | same (`:246`) | — | — | — | — | — |
| G. Input thresholds | — (no Vih/Vil) | — | — | "Vih Input Logic Threshold" Vxxyy×0.3 min / ×0.5 typ / ×0.7 max (`:2163`) | — | — | — | — | — | — | — | the gate drivers' PWM inputs: low-level input ≤ 0.8 V, high-level ≥ 2.2 V (`:493-513`) | — | — |
| H. Per-group / per-supply-pin current | — | — | — | Absolute Maximum: 120 mA per Vxxyy pin, 120 mA per VDD pin (`:2136-2138`) | — | "3.3V up to 300 mA per 8 I/O pins" (`:94`); LDO 300 mA per group (`:848-869`) | LDO "300 mA total" per group (`:331-355`) | same (`:430-456`) | same (`:255-291`; `:66`) | same (`:302-338`) | same (`:254-276`) | — | — | — |
| I. DAC output impedance | "120-ohm (3ns) and 1k-ohm DACs" (`:199`) | 990 / 600 / 123.75 / 75 Ω (`:4797-4798`, read beyond the hits) | same four (`:835`) | same four (`:1116-1119`, read beyond the hits) | — | — | — | — | — | — | — | — | 123.75 Ω ÷ 4 channels = 30.9375 Ω (`:149-156`) | — |
| J. VDD absolute maximum | — | — | — | VDD −0.3 to +2.2 V (`:2126`) | — | "the absolute maximum voltage you should set or connect to P2 VDD is 2.2V" (`:354-355`) | — | — | — | — | — | — | — | — |
| K. AC characteristics | — | — | — | the table has two symbols, Freq and Cin (`:2192-2205`; G-019) | — | — | — | — | — | — | — | — | — | — |

Read and not compared (outside 13a): the ROM listing's two "rise/fall time" hits (`ROM:378`, `:410`) are the autobaud ISR's `rx_tne` measurement comments, a
software timing of the serial line; the ROM states no pin-electrical figure (read: header, `_Cmd` tables and `rdpin`/`wrpin` lines carry smart-pin
configuration, not limits). The Motor Driver's "7.2ns rise, 5.5ns fall" (`MD:334`) is the MOSFET, not a P2 pin (G-019's own note). Spin2 v55's two
"hysteresis" hits (`V55:3642`, `:3739`) are the SCOPE debug window's trigger. SD:4090 / HM:1164 "output voltage" is the SMPS mode's regulated
output, topic 7.

### Pair results, 13a (91)

Order: SD 1, V55 2, HM 3, DS 4, ROM 5, EVAL 6, EC 7, EC32 8, EBB 9, EBO 10, EMB 11, MD 12, HD 13, PP 14. Fact letters refer to the table above.

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | AGREE | F, I | SD:202, 199 · V55:4745-4752, 4797-4798 | — | SD's "120-ohm"/"1k-ohm" is V55's 123.75/990 Ω at lower precision (topic 7, F6). |
| 2 | SD–HM | AGREE | A, F, I | SD:3867-3869, 202, 199 · HM:202, 244, 746, 833, 835 | — | HM:244 "0 to 3.3" is a typical pin-voltage column, not a limit. |
| 3 | SD–DS | AGREE | C, D, E, F, I | SD:92-105, 222, 202, 199 · DS:2128-2149, 2144-2146, 138, 112 | — | ESD: both give 4 kV HBM; SD adds a 2 kV machine model, DS a 1 kV CDM, different tests, no shared second figure. SD's latch-up onset (4.3 V on VIO) and its 4.125 V stress peak lie above DS's 4.0 V Vxxyy absolute maximum, so the two are consistent (a test margin beyond a rating); the news entry dates from 2019, before the Rev B/C parts the DS describes. Leakage 100 µA is the same line (SD:222 = DS:138). |
| 4 | SD–ROM | SILENT | — | — | — | ROM states no pin-electrical figure. |
| 5 | SD–EVAL | AGREE | A, F | SD:3867-3869, 202 · EVAL:88, 848-868, 835 | — | |
| 6 | SD–EC | AGREE | A, F | SD:3867-3869, 202 · EC:331-354, 22, 325 | — | EC's LED-buffer "Schmitt-trigger" (`:232`) is an on-board IC, not the pin mode. |
| 7 | SD–EC32 | AGREE | A, F | SD:3867-3869, 202 · EC32:430-455, 26, 421 | — | |
| 8 | SD–EBB | AGREE | A, F | SD:3867-3869, 202 · EBB:255-290, 246 | — | |
| 9 | SD–EBO | AGREE | A, C | SD:3867-3869, 92-101 · EBO:58, 227-229, 431-439 | — | EBO's "NOT 5V TOLERANT" and 3.6 V I/O rating are consistent with SD's latch-up onset at 4.3 V on VIO. |
| 10 | SD–EMB | AGREE | A | SD:3867-3869 · EMB:254-275, 323 | — | |
| 11 | SD–MD | AGREE | A | SD:3867-3869 · MD:483-489, 556-560 | — | Thin: MD's IO+ header is the P2's 3.3 V pin level. |
| 12 | SD–HD | AGREE | I | SD:199 · HD:149-156 | — | As topic 7 pair 11. |
| 13 | SD–PP | AGREE | A | SD:3867-3869 · PP:41 | — | Thin: the plug's UART is "3.3V CMOS" against SD's 3.3 V pin circuit. PP's 5.5 V-tolerant receive buffer is the plug's own input. |
| 14 | V55–HM | AGREE | F, I | V55:4745-4752, 4797-4798 · HM:833, 835 | — | |
| 15 | V55–DS | AGREE | F, I | V55:4745-4752, 4797-4798 · DS:1103-1105, 1116-1119 | — | |
| 16 | V55–ROM | SILENT | — | — | — | |
| 17 | V55–EVAL | AGREE | F | V55:4745-4752 · EVAL:835 | — | Thin: both list Schmitt as a smart-pin mode. |
| 18 | V55–EC | AGREE | F | V55:4745-4752 · EC:22, 325 | — | Thin. |
| 19 | V55–EC32 | AGREE | F | V55:4745-4752 · EC32:26, 421 | — | Thin. |
| 20 | V55–EBB | AGREE | F | V55:4745-4752 · EBB:246 | — | Thin. |
| 21 | V55–EBO | SILENT | — | — | — | EBO has no Schmitt mention (grep count 0); V55 states no electrical figure. |
| 22 | V55–EMB | SILENT | — | — | — | As 21 (count 0). |
| 23 | V55–MD | SILENT | — | — | — | |
| 24 | V55–HD | AGREE | I | V55:4797-4798 · HD:149-152 | — | Four modes value for value (topic 7 F6/F18). |
| 25 | V55–PP | SILENT | — | — | — | |
| 26 | HM–DS | AGREE | A, B, F, I | HM:202, 213, 833, 835 · DS:2161, 2142, 1103-1105, 1116-1119 | — | ±30 mA equal. HM has no electrical-characteristics section (G-019's note), so no other figure meets DS's DC table. |
| 27 | HM–ROM | SILENT | — | — | — | |
| 28 | HM–EVAL | AGREE | A, B, F | HM:202, 213, 833 · EVAL:88, 848-868, 835 | — | |
| 29 | HM–EC | AGREE | A, B | HM:202, 213 · EC:331-354 | — | |
| 30 | HM–EC32 | AGREE | A, B | HM:202, 213 · EC32:430-455 | — | |
| 31 | HM–EBB | AGREE | A, B | HM:202, 213 · EBB:255-290 | — | |
| 32 | HM–EBO | AGREE | A, B | HM:202, 213 · EBO:58, 302-337, 441-447 | — | |
| 33 | HM–EMB | AGREE | A, B | HM:202, 213 · EMB:254-275 | — | |
| 34 | HM–MD | AGREE | A | HM:202, 244 · MD:483-489 | — | Thin. |
| 35 | HM–HD | AGREE | I | HM:835 · HD:149-156 | — | |
| 36 | HM–PP | AGREE | A | HM:202 · PP:41 | — | Thin. |
| 37 | DS–ROM | SILENT | — | — | — | |
| 38 | DS–EVAL | AGREE | A, B, H, J | DS:2161, 2142, 2136-2138, 2126 · EVAL:88, 848-868, 94, 354-355 | — | Two layers, no conflict: DS's 120 mA per Vxxyy pin is the chip's; EVAL's 300 mA per 8 pins is its LDO's. Eight pins at the 30 mA limit are 240 mA, inside both. VDD 2.2 V is the same figure on both sides. |
| 39 | DS–EC | AGREE | A, B, C, H | DS:2161, 2142, 2128-2149 · EC:331-354, 414-416 | — | The hand-off pair. EC's I/O row (3.3 recommended / 3.6 maximum V) is DS's "Vxxyy + 0.3 V" read at Vxxyy = 3.3 V, DS's own recommended supply (`:2161`). DS's Vxxyy limit is 4.0 V and its pin limit may be exceeded if the protection-diode current (±10 mA) is not, so DS's chip limit is wider than EC's board figure; EC does not state the chip's limit differently, it gives its own rating for its connector (a board fact). The RESn row (3.3 / 3.6 V) falls under DS's "all other pins" (the Datasheet does not name RESn; see Observed). Not E-007's framing (that is an AC maximum against an overclock remark). |
| 40 | DS–EC32 | AGREE | A, B, C, H | as 39 · EC32:430-455, 580-608 | — | As 39. |
| 41 | DS–EBB | AGREE | A, B, C, H | as 39 · EBB:255-290, 418-434 | — | As 39; the barrel-jack 5 / 5.5 V row is board power (14e). |
| 42 | DS–EBO | AGREE | A, B, C, H | as 39 · EBO:58, 227-229, 302-337, 431-455 | — | As 39. EBO's "NOT 5V TOLERANT" and its 30 mA row match DS's absolute maximum (Vxxyy + 0.3 V) and ±30 mA. |
| 43 | DS–EMB | AGREE | A, B, C, H | as 39 · EMB:254-275, 323-324 | — | As 39. |
| 44 | DS–MD | AGREE | A, C, G | DS:2161, 2163, 2128-2130 · MD:483-513, 531-560 | — | MD's IO+ "Logic Voltage 3.3 V" maximum is a stricter board rating than DS's Vxxyy + 0.3 V; MD does not restate the chip limit. MD's gate-driver input thresholds (0.8 V / 2.2 V) are the driver's, not the P2's Vih (DS: Vxxyy × 0.3-0.7). |
| 45 | DS–HD | AGREE | I | DS:1116-1119 · HD:149-156 | — | As topic 7 pair 38. |
| 46 | DS–PP | AGREE | A | DS:2161 · PP:41 | — | Thin. |
| 47 | ROM–EVAL | SILENT | — | — | — | |
| 48 | ROM–EC | SILENT | — | — | — | |
| 49 | ROM–EC32 | SILENT | — | — | — | |
| 50 | ROM–EBB | SILENT | — | — | — | |
| 51 | ROM–EBO | SILENT | — | — | — | |
| 52 | ROM–EMB | SILENT | — | — | — | |
| 53 | ROM–MD | SILENT | — | — | — | |
| 54 | ROM–HD | SILENT | — | — | — | |
| 55 | ROM–PP | SILENT | — | — | — | |
| 56 | EVAL–EC | AGREE | A, B, H, F | EVAL:88, 848-869, 94, 835 · EC:331-355, 22, 325 | — | The 300 mA per group is the same text on both. EC's ratings table has the 3.6 V row EVAL does not (a list, not a side). |
| 57 | EVAL–EC32 | AGREE | A, B, H, F | EVAL:848-869 · EC32:430-456, 26, 421 | — | |
| 58 | EVAL–EBB | AGREE | A, B, H, F | EVAL:848-869 · EBB:255-291, 246 | — | |
| 59 | EVAL–EBO | AGREE | A, B, H | EVAL:848-869 · EBO:58, 302-338 | — | |
| 60 | EVAL–EMB | AGREE | A, B, H | EVAL:848-869 · EMB:254-276 | — | |
| 61 | EVAL–MD | AGREE | A | EVAL:88 · MD:483-489 | — | Thin. |
| 62 | EVAL–HD | SILENT | — | — | — | HD states no pin limit or level. |
| 63 | EVAL–PP | AGREE | A | EVAL:88 · PP:41 | — | Thin. |
| 64 | EC–EC32 | AGREE | A, B, C, H, F | EC:331-355, 414-416 · EC32:430-456, 580-608 | — | Same ratings and group text. |
| 65 | EC–EBB | AGREE | A, B, C, H, F | EC:414-416 · EBB:418-434 | — | Same I/O and RESn rows. |
| 66 | EC–EBO | AGREE | A, B, C, H | EC:414-416 · EBO:431-455 | — | Same rows. EBO adds the 30 mA row and the "not 5V tolerant" caution, which EC's table lacks (a list, not a side). |
| 67 | EC–EMB | AGREE | A, B, C, H | EC:414-416 · EMB:323-324 | — | |
| 68 | EC–MD | AGREE | A, C | EC:331, 415 · MD:483-489, 556-560 | — | EC's 3.6 V I/O maximum and MD's 3.3 V logic-voltage maximum rate different connectors; MD does not state EC's chip limit. |
| 69 | EC–HD | SILENT | — | — | — | |
| 70 | EC–PP | AGREE | A | EC:331 · PP:41 | — | Thin. |
| 71 | EC32–EBB | AGREE | A, B, C, H, F | EC32:580-608 · EBB:418-434 | — | |
| 72 | EC32–EBO | AGREE | A, B, C, H | EC32:580-608 · EBO:431-455 | — | |
| 73 | EC32–EMB | AGREE | A, B, C, H | EC32:580-608 · EMB:323-324 | — | |
| 74 | EC32–MD | AGREE | A, C | EC32:430, 584-596 · MD:483-489, 556-560 | — | As 68. |
| 75 | EC32–HD | SILENT | — | — | — | |
| 76 | EC32–PP | AGREE | A | EC32:430 · PP:41 | — | Thin. |
| 77 | EBB–EBO | AGREE | A, B, C, H | EBB:255-290, 418-434 · EBO:302-337, 431-455 | — | EBB's eight 5 V ports use series resistors "for compatibility with the 3.3V P2 I/Os" (`:57`, `:127-129`); EBO's caution is not to connect 5 V directly to a pin. Compatible. |
| 78 | EBB–EMB | AGREE | A, B, C, H | EBB:418-434 · EMB:323-324 | — | |
| 79 | EBB–MD | AGREE | A, C | EBB:255, 418-422 · MD:483-489, 556-560 | — | As 68. |
| 80 | EBB–HD | SILENT | — | — | — | |
| 81 | EBB–PP | AGREE | A | EBB:255 · PP:41 | — | Thin. The EBB's programming header takes the Prop Plug. |
| 82 | EBO–EMB | AGREE | A, B, C, H | EBO:431-455 · EMB:323-324 | — | |
| 83 | EBO–MD | AGREE | A, C | EBO:58, 227-229, 431-439 · MD:483-489, 556-560 | — | As 68. |
| 84 | EBO–HD | SILENT | — | — | — | |
| 85 | EBO–PP | AGREE | A | EBO:58 · PP:41 | — | Thin. |
| 86 | EMB–MD | AGREE | A, C | EMB:254, 323 · MD:483-489, 556-560 | — | As 68. |
| 87 | EMB–HD | SILENT | — | — | — | |
| 88 | EMB–PP | AGREE | A | EMB:254 · PP:41 | — | Thin. |
| 89 | MD–HD | SILENT | — | — | — | MD gives logic-voltage and driver thresholds; HD gives only DAC figures. |
| 90 | MD–PP | AGREE | A | MD:483-489 · PP:41 | — | Thin: both 3.3 V. |
| 91 | HD–PP | SILENT | — | — | — | |

**Count, 13a.** 91 rows = the matrix's 91. AGREE 66 · CONFLICT 0 · SILENT 25 · UNDECIDED 0.
SILENT rows: 4, 16, 21, 22, 23, 25, 27, 37, 47-55, 62, 69, 75, 80, 84, 87, 89, 91.

---

## Proposals

**NEW-n (errata): none. F-NEW-n: none. GAP-NEW-n: none.**

**Existing rows linked.** None of the register's entries concerns a 13a fact. The pull-up entries E-004 (`RESOLVED`, SOURCE-ERRATA.md:373) and E-010
(`RESOLVED`, SOURCE-ERRATA.md:545) are 13c's. **G-019** (`OPEN`, KNOWLEDGE-GAPS.md:47, no P2 source states I/O-pin AC switching
characteristics) is the standing statement of the AC half: this pass re-read the Datasheet's AC table (`DS:2192-2205`: Freq and Cin only) and the
three chip documents and found no I/O-pin timing figure, so the gap stands; the Motor Driver's rise/fall (`MD:334`) is the MOSFET, as the gap says.
E-007 (`RESOLVED`, SOURCE-ERRATA.md:485) is the framing precedent, not applied (no AC maximum is set against a limit here).

## Observed, not filed

- **RESn's own limit.** The Edge guides' RESn row (3.3 / 3.6 V) and the Datasheet's "Voltage on all other pins … (Vxxyy + 0.3 V)" do not name the same
  object: the Datasheet does not say which Vxxyy RESn is referenced to, nor name RESn in the Absolute Maximum table. Read as the "all other pins" row, they agree
  at Vxxyy = 3.3 V. No document settles RESn's reference rail, and no code needs it; recorded here, not opened as a gap. (Hand-off from topics 6-10 closed: not a conflict.)
- **Datasheet against itself, power-down figures.** "Clock can be stopped for lowest power until reset (100 µA, due to leakage)" (`DS:138`) and the DC table's quiescent currents
  at RESn = 0 (Iq Vdd 40 µA, Iq Vxxyy 0.5 µA, `DS:2180-2184`) are different states (clock stopped, core powered, against held in reset), so the figures are not a conflict.
- **Silicon Doc's ESD sentence is a dated news entry** (2019-09-13, `SD:97-105`): "4kV human body model and 2kV machine model" for the then-new silicon. The Datasheet's table is
  the current statement (HBM 4 kV, CDM 1 kV). Different tests, so AGREE on HBM; not an edition gap.
- **Schmitt thresholds.** No formal document gives a numeric Schmitt-trigger threshold or hysteresis for the P2's pin (SD, V55, HM, DS list the mode only; the Datasheet's Vih is a single
  logic threshold, Vxxyy × 0.3-0.7). Nothing is compared; the keyword list's "Schmitt" and "hysteresis" hits are mode names and the SCOPE trigger.
- **Mini Breakout and Edge Module Breadboard ratings rows** carry only the 5 VDC barrel jack, I/O and RESn rows; the Breakout Board adds the 30 mA row. Absent rows are silence (the list ruling).
- **Capture artifact, EBO:449-457.** The narrative prints the RESn row's Maximum before its Recommended ("3.6 / V / 3.3"); the PDF (page 10) reads 3.3 / 3.6. Not a document slip.

## Handed to other units

- 14e (board power): the barrel-jack and USB ratings (`EBB:61`, `EBO:53`, `EMB:41`, `EVAL:82`, "5-16 VIN" row `EC:414`), and EVAL's brown-out / VDD 2.2 V remark as a board circuit.
- 13c (pull-ups): RESn's "internally pulled up to 3.3V with 10K" lines; the Edge guides' "activate pull-ups" (E-004, E-010).
- 14d / 13c: Spin2 v55's "early P2 Edge modules which don't have serial pull-ups" (from topics 6-10), not touched here.
- 7: DAC impedance rows (pairs 1, 12, 24, 35, 45 above) are topic 7's F6/F18.

## QUESTIONS

None.
