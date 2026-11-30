# Topic 14c — accessory headers and add-on pin maps: pair results (task «#504», sub-topic 14c)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, Splits table: **14c k = 13, 78 pairs**.
Passages: `engineering/ingestion/_staging/conflict-sweep/topic-14c/hits-14c.txt`, each read in place with its neighbours.
Companion pairs (2 of the sweep's 3; the third is topic 7's) are in their own table, not counted in the 78.

**Capture keys** (all under `engineering/ingestion/sources/`):

| # | Key | Document | Capture |
|---|---|---|---|
| 1 | EVAL | #64000 Eval Board Rev C guide v2.0 29/6/2020 | `p2-eval-board/p2-eval-board-text.txt` |
| 2 | EBB | P2 Edge Module Breadboard #64020 v1.2 01/07/2021 | `edge-module-breadboard/edge-module-breadboard-narrative.txt` |
| 3 | EBO | P2 Edge Breakout Board #64029 v1.0 03/01/2023 | `edge-breakout-board/edge-breakout-board-narrative.txt` |
| 4 | EMB | P2 Edge Mini Breakout #64019 v1.1 11/30/2020 | `edge-mini-breakout/edge-mini-breakout-text.txt` |
| 5 | ADD | P2 Eval Add-on Boards #64006 series v2.0 1/12/2021 | `p2-eval-add-on-boards/p2-eval-add-on-boards-text.txt` |
| 6 | HYP | HyperRAM & HyperFlash Add-on #64004-ES v1.0 | `hyperRam-n-hyperFlash/hyperram-hyperflash-text.txt` |
| 7 | CLK | P2 to mikroBUS Click Adapter #64008 Rev A (netlist of record) + catalog page | `p2-click-adapter/p2-click-adapter-netlist.md`, `…-catalog-page.txt` |
| 8 | WXA | P2 WX Adapter #64007 v1.0 | `p2-wx-adapter/p2-wx-adapter-text.txt` |
| 9 | MOT | Universal Motor Driver Add-on #64010 v2.0 5/5/2022 | `p2-universal-motor-driver/p2-universal-motor-driver-text.txt` |
| 10 | SD | P2 microSD Add-on #64009 v1.0 | `p2-microSD-addon/p2-microSD-addon-text.txt` |
| 11 | RTC | P2 RTC Add-on #64013 v1.0 11/29/2022 | `P2-RTC-Add-on/P2-RTC-Add-on-text.txt` |
| 12 | HDA | P2 HD Audio Add-on Set #64014 v1.0 10/26/2022 (+ Rev A schematic zone tables) | `P2-HD-Audio-Add-on/P2-HD-Audio-Add-on-text.txt`; `…-complete-extraction-audit.md:120-197` |
| 13 | H75 | P2 Eval HUB75 Adapter #64032 H/W Rev 1.4 (netlist; designer statement; Stephen's own board) | `p2-hub75-adapter/p2-hub75-adapter-netlist.md`, `…-designer-statement-2026-10-10.md` |

Companions: AK5704 datasheet `P2-HD-Audio-Add-on/ak5704-datasheet-text.txt`; PCF8523 datasheet `P2-RTC-Add-on/pcf8523-datasheet-text.txt`.

**What the unit compares.** The text captures carry **no header pin diagram**: the Eval guide's header silkscreen is an image
(`p2-eval-board-text.txt:921-1010` is OCR noise), so header positions come from three schematic readings of record (CLK netlist,
HDA zone tables, H75 netlist) and the Motor Driver's header drawing (`:206-300`). The documents state the header as: 8 I/O
(offsets 0-7), two GND, one VIO3V3/Vxx pin, one 5V pin (or unconnected / RES on two headers). A real conflict would be one
add-on's signal at two offsets, or the power/ground pins at two positions.

---

## Fact table

Cells give the document's statement with `:line`; `—` = silent after reading the passage.

### Carriers (the headers)

| Fact | EVAL | EBB | EBO | EMB |
|---|---|---|---|---|
| Header content | 8 I/O + two GND + `Vxxxx` + optional 5V (ACC HDR) (`:483-491`) | same, `Vxx`, 5V via ACC ON/OFF header (`:192-199`) | same, `Vxx`, 5V via Power Header (`:208-215`) | same, `Vxx`, 5V direct to Power Jack (`:176-185`) |
| Headers / pins | eight, 64 pins, 58 free (`:31`, `:62`, `:87`) | eight, 64 pins (`:26-28`, `:56`) | eight, 64 pins (`:17`, `:39`) | **five, 40 pins** (P0-P31, P56-P63) (`:18-25`, `:35`); §6 says 64 on headers (`:178-180`) = **E-048** |
| No-5V headers | P24-P31 (unlabelled pin by `Vxxxx`), P56-P63 (RES by `V5663`) (`:512-524`) | same, "RES … beside the V56 pin" (`:209-217`) | same (`:231-244`) | same (`:196-211`) |
| P56-P63 header uses | wireless programming; WX module (`:121-122`, `:524-527`) | P2 WX Adapter #64007 (`:217-219`) | WX Adapter #64007; "programming and memory pins (58-63)" (`:19-22`, `:242-244`) | WX Adapter; fifth header "breaks out the programming pins" (`:21-23`, `:209-211`) |
| Group power | `V0007` … `V5663`, 300 mA per group (`:849-869`) | 300 mA per 8 pins (`:155-158`) | same (`:256`) | same (`:232-235`) |
| Offsets 0-7 = P(base)+n; P56-P63 pin roles | P58 microSD MISO, P59 MOSI, P60 CS (Flash CLK), P61 CLK (Flash CS), P62 P2 TXD, P63 P2 RXD (`:878-892`); P57 LDO enable, not connected by default (`:875-876`) | — | — | — |
| Add-on list | eight add-ons on eight headers (`:31-33`) | "mikroE Click adapter" (`:28-30`) | ES set #64006-ES, HyperRAM #64004-ES, Protoboard #64005-ES, microSD #64009, Motor #64010, RTC #64013, HD Audio #64014, HUB75 #64032 (`:121-139`) | ES set, HyperRAM, Protoboard (`:101-106`); Click #64008 (`:91-95`) |
| 5V jumper | ACC HDR shipped OFF (`:249-252`); needed for 64006-ES(b) (`:255-257`) | ACC ON/OFF header (`:177-182`) | "HDR 5V ON" jumper (`:190-206`) | — |

### Add-ons (offsets and power pins)

| Fact | ADD | HYP | CLK | WXA | MOT |
|---|---|---|---|---|---|
| Footprint | one 2x6 pass-through socket each (`:25-26`) | dual 2x6 over a header pair, IO+0..IO+15 (`:24`, `:31`, `:45`, `:163-171`) | two adjacent 2x6 (`:7` catalog; netlist `:51-77`) | one 2x6 (`:10`, `:23`) | dual 2x6 (`:74`, `:193-198`) |
| Offsets | per board 0-7 (`:72-88`, `:118-134`, `:211-213`, `:268-284`, `:300-316`, `:340-364`) | 0-7 DQ; 8/9 CK A/B; 10/11 RWDS A/B; 12/13 CS# A/B; 14 INT# B; 15 RESET# (`:163-171`; `:124-125`) | A: 0 SDA, 1 SCL, 2 TX, 3 RX, 4 INT, 5 PWM, 6 AN, 7 RST; B: 8 CS, 9 SCK, 10 MISO, 11 MOSI; 12-15 no connect (netlist `:126-140`) | 0 RES, 1 PGM, 2-5 n/c, 6 DI, 7 DO (`:59-67`) | 15 XH · 14 XL · 13 WH · 12 WL · 11 VH · 10 VL · 9 **UH** · 8 UL (drawing `:206-244`); the p.10 table prints 9 `PWM_XH`, 8 `PWM_XL` (`:637-646`) = **E-008**; 7 HALL_W · 6 V · 5 U · 4 SENSE_COMMON · 3 SENSE_X · 2 W · 1 V · 0 U (`:262-292`, `:664-754`) |
| VIO3V3 / 3V3 | LED-matrix etc. none; Mini-Proto "5V, VIO" (`:241`) | 3.3 V from the Eval's LDO (`:39`) | `VIO_3V3_A` feeds the socket; `_B` not drawn to it (`:81-84`); pin 12 | VIO3V3 → module 3.3 V (`:68`) | VIO3V3 on upper header powers 12 V boost; on lower header the 5 V boost (`:305-312`) |
| 5V | DVO "ACC 5V" pad (`:218-221`); Serial Host needs 5V (`:113-115`) | "5V connection is not used" (`:77`); ACC HDR may stay off (`:57`) | `5V_A` feeds the socket (`:81-82`); pin 11 | — | "5V Not Connected" (`:210-212`, `:258-260`) |
| GND | mounting hole to GND (`:39-40`) | — | pins 1, 2 `Vss` (`:57-59`) | GND (`:61`) | four GND (`:246-252`, `:294-300`) |
| Host boards | Eval #64000, EBB, EMB (`:28-29`) | P2-ES Eval #64000-ES only (`:22`, `:52`) | Eval Rev C #64000, EBB, EMB (catalog `:5`) | "any" 2x6 header (`:10-11`, `:17`) | Eval #64000, EMB, EBB (`:19-21`, `:109-111`) |
| Pin-table convention | `I/O Pin 0..7` | `IO+n` | `IO+n`; pins 3-10 = IO+0..7 in pairs (3,4 = +0,+1), 11 = 5V, 12 = 3V3, 1,2 = Vss | header pin `0..7`, `RES`, `VIO3V3`, `GND` | `Pin Offset 0..15` |

| Fact | SD | RTC | HDA | H75 |
|---|---|---|---|---|
| Footprint | one 2x6 (`:21-22`, `:55`) | **single** "standard single accessory socket" (`:20-22`, `:37`) against **"dual 2x6-pin"** (`:49`) = NEW-1 | **single** (`:18-21`, `:56-57`, `:117-118`) against **"dual"** (`:68`, `:126`) = NEW-1 | two 2x6 (J1, J2; "P2 Eval Edge Expansion Socket (dual)") (netlist `:62`, `:75-76`); host-side headers female pass-through (statement `:44`) |
| Offsets | +5 CLK · +4 CS · +3 MOSI · +2 MISO · +1 DET; +7, +6, +0 n/c (`:87-123`) | +1 SDA · +0 SCL/INT/CLKOUT; +2..+7 n/c (`:57-64`) | ADC: +7 SDA · +6 SCL · +5 SDTO2 · +4 SDTO1 · +3 LRCK · +2 BCLK · +1 MCKI · +0 PDN (`:84-92`); DAC: +7..+4 DAC_L, +3..+0 DAC_R (`:143-166`); schematic: J101 pins 3-10 = IO+0..IO+7 (audit `:156-163`); J201 pins 3-6 DAC_R, 7-10 DAC_L (`:186`) | 0 CLK · 1 OEb · 2 LATCH · 3 A · 4 B · 5 C · 6 D · 7 E · 8 R1 · 9 G1 · 10 B1 · 11 R2 · 12 G2 · 13 B2 · 14, 15 spare (netlist `:121-123`) |
| VIO3V3 / 3V3 | powers the card (`:71-78`) | powers board, trickle-charges battery (`:56`) | ADC: powers it (`:82`); DAC: N/C (`:140`); schematic ADC pin 12 VIO_3V3, DAC pins 11, 12 no-connect (audit `:165`, `:187`) | J1 pin 1 and J2 pin 1 (VIO3V3) no-connect (netlist `:88`) |
| 5V | N/C, "not labelled" (`:80-85`) | — | schematic: ADC pin 11 no-connect (audit `:166`) | +5VA from J2 pin 7 only; J1 pin 7 no-connect (netlist `:85-87`) |
| GND | GND (`:125-129`) | GND (`:68`) | ADC pins 1, 2 VSS2/VSS1; DAC pins 1, 2 GND (audit `:164`, `:185`) | J1, J2 pins 6, 12 (`:89`) |
| P56-P63 header | "special P2 programming header (IO pins 56-63)" boots from the card (`:23-25`, `:43-44`) | — | — | — |
| Host boards | "any" 2x6 header (`:21-22`) | "most P2 development boards" (`:20-21`) | "any … single" (`:18-19`) | Eval, EBB + P2-EC, EMB + P2-EC (statement `:42`) |

**Orientation, read once for the pairs below.** Header pin numbers are a property of each schematic symbol, not of the
header. H75 numbers its header 1-6 down one column and 7-12 down the other, with the Eval silkscreen row 1 `VIO3V3 / 5V`,
rows 2-5 I/O `7/6 5/4 3/2 1/0`, row 6 `GND / GND` (netlist `:98-119`). CLK and HDA number it row by row: pins 1, 2
ground; 3-10 = IO+0..IO+7; 11 = 5V (CLK) or no-connect (HDA); 12 = VIO3V3 (CLK netlist `:57-64`; HDA audit `:156-166`).
The two agree after a 180-degree turn (ground row at one end, power row at the other; IO+0 beside the ground end; 5V in
the same column as the odd pins): the same reading the closed gap states (G-012, ANSWERED 2026-10-09,
`KNOWLEDGE-GAPS.md:40`: the Eval silkscreen "rotated 180 degrees is exactly the add-on's printed layout"). The Motor
Driver's drawing is drawn in the Eval's orientation (`VIO3V3 | 5V` first, `GND` last, `15/14 … 9/8`; `:206-300`) and
agrees with H75's photo reading. No document places power or ground at a different position.

---

## Pair results (78)

Pairs are numbered in matrix order. "Header grid" = the header content and offsets above. A thin AGREE rests on the grid
alone and is marked so; a SILENT pair shares no value that could differ.

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | EVAL–EBB | AGREE | header content; the two no-5V headers; RES beside the V pin; 300 mA per group | EVAL:483-491, 508-527, 849-869 · EBB:155-158, 192-217 | — | Labels `Vxxxx`/`V5663` (EVAL:488, :521) against `Vxx`/`V56` (EBB:195, :213) are each board's own silkscreen. |
| 2 | EVAL–EBO | AGREE | as 1 | EVAL:483-527 · EBO:208-244, 256 | — | |
| 3 | EVAL–EMB | AGREE | as 1 | EVAL:483-527 · EMB:176-211, 232-235 | E-048 (CONFIRMED, SOURCE-ERRATA.md:1648) falls here (EMB:178-180) | EMB's "64 pins connect to an accessory header" sentence is E-048's own slip against EMB's five headers; EVAL's eight headers do carry 64, so no difference between the two documents. |
| 4 | EVAL–ADD | AGREE | eight add-ons on eight headers; the Rev B ACC HDR / 5V shunt for the Serial Host board | EVAL:31-33, 245-257 · ADD:24-32, 113-115 | E-033 (CONFIRMED, SOURCE-ERRATA.md:1230): further side proposed | EVAL:256-257 names accessory "64006-ES(b)" as the one needing 5V; (b) is the Serial Host, matching ADD's body (ADD:113-115) and not its v1.1 history line (ADD:405-407). See Additions. |
| 5 | EVAL–HYP | AGREE | HyperRAM stacks on Eval edge headers; trace-matched P0-P15; ACC HDR left off; 5V not used | EVAL:106-107, 249-252 · HYP:22-24, 52, 57, 77, 163-171 | — | HYP's four-per-board rule (`:24`) = four sides of eight headers (EVAL:31). |
| 6 | EVAL–CLK | AGREE | header supplies Vxxxx and optional 5V; CLK takes 3V3 and 5V from header A | EVAL:487-491 · CLK netlist:57-64, 81-84; catalog:5 | — | Thin. CLK's 5V needs the ACC HDR jumper on (EVAL:255); CLK states no jumper. |
| 7 | EVAL–WXA | AGREE | P56-P63 header with RES; P62 = P2 TXD → module RXD (DI), P63 → TXD (DO) | EVAL:121-122, 521-527, 886, 892 · WXA:11, 28, 36, 59-67 | — | Same as topic 8b pair 33. |
| 8 | EVAL–MOT | AGREE | header grid: VIO3V3 / 5V top, GND bottom; MOT hosted on Eval | EVAL:483-491 · MOT:19-21, 193-198, 206-300 | — | MOT's 5V pin is "Not Connected" (`:210-212`), so ACC HDR is not needed. |
| 9 | EVAL–SD | AGREE | offsets on the P56 header: +2 MISO = P58, +3 MOSI = P59, +4 CS = P60, +5 CLK = P61 | EVAL:878-884 · SD:23-25, 93-116 | — | Specific. EVAL P57 "LDO enable, not connected by default" (`:875-876`) against SD +1 = DET: a board option, no collision. |
| 10 | EVAL–RTC | AGREE | "standard single accessory socket on most development boards"; VIO3V3, GND | EVAL:31, 483-491 · RTC:20-22, 56, 68 | NEW-1 (RTC `:49`) falls on RTC's side only | Thin. |
| 11 | EVAL–HDA | AGREE | header supply pins; 5V pin unused by both boards | EVAL:487-491 · HDA:18-21, 82, 140; audit:164-166, 185-187 | NEW-1 falls on HDA's side only | |
| 12 | EVAL–H75 | AGREE | header grid; H75 takes 5V from the header's 5V pin, VIO3V3 pins unconnected | EVAL:487-491, 245-257 · H75 netlist:85-89, 98-119 | — | H75 states no ACC HDR jumper; no conflict. Eval silkscreen read through H75's photo only. |
| 13 | EBB–EBO | AGREE | header content; no-5V headers; RES beside the V pin; WX adapter header | EBB:192-219 · EBO:208-244 | — | ACC ON/OFF header against the Power Header: each board's own switch. |
| 14 | EBB–EMB | AGREE | as 13 | EBB:192-219 · EMB:176-211 | — | EBB's 64 pins on eight headers against EMB's 40 on five: different boards (E-048 is EMB against itself). |
| 15 | EBB–ADD | AGREE | EBB named a compatible host; "single and dual header" accessories | EBB:26-30 · ADD:28-29 | — | |
| 16 | EBB–HYP | SILENT | — | EBB:28-30 · HYP:22, 31 | — | HYP is stated for the Eval Board only; EBB lists no add-on but the Click adapter. |
| 17 | EBB–CLK | AGREE | Click adapter on EBB | EBB:28-30 · CLK catalog:5 | — | |
| 18 | EBB–WXA | AGREE | P56-P63 header with RES for the WX adapter #64007 | EBB:213-219 · WXA:11, 28, 36 | — | EBB:118 "#34020S" against :219 and WXA:21 "#32420S" is a part-number slip routed to topic 14d (8bc results). |
| 19 | EBB–MOT | AGREE | MOT lists EBB as a host | EBB:28-30, 192-199 · MOT:19-21, 109-111 | — | |
| 20 | EBB–SD | AGREE | P56-P63 header; SD boots from it | EBB:213-217 · SD:23-25, 43-44 | — | SD calls P56-P63 the "P2 programming header"; EBB uses "programming header" for the 4-pin Prop Plug header (`:101-110`). Same words, different object; SD gives the IO range, so no fact differs. |
| 21 | EBB–RTC | AGREE | single standard accessory socket; VIO3V3, GND | EBB:26-30, 137-147 · RTC:20-22, 56, 68 | — | Thin. |
| 22 | EBB–HDA | AGREE | single socket; header supply pins | EBB:26-30 · HDA:18-21, 82 | — | Thin. |
| 23 | EBB–H75 | AGREE | H75's statement lists EBB with a P2-EC as a host | EBB:26-30 · H75 statement:42 | — | |
| 24 | EBO–EMB | AGREE | header content; no-5V headers; programming/RES header | EBO:19-22, 208-244 · EMB:21-23, 176-211 | E-048 falls on EMB:178-180 (as 3) | EBO's list (`:121-139`) contains EMB's three entries. |
| 25 | EBO–ADD | AGREE | the eight-board set #64006-ES | EBO:131-132 · ADD:9-19 | — | EBO's "pushbuttons, serial host, LED matrix, HDMI output, prototyping, serial device, Goertzel HID, A/V breakout" = ADD's eight boards. ADD's host list (`:28-29`) omits EBO: a 2021 edition against a 2023 board, an edition gap. |
| 26 | EBO–HYP | AGREE | #64004-ES is listed as fitting the 2x6 headers | EBO:133 · HYP:22, 31, 45 | — | HYP "designed specifically for … Eval Board" (`:22`) is design intent; it does not say it does not fit. |
| 27 | EBO–CLK | AGREE | Click adapter #64008 plugs into the headers | EBO:113-118 · CLK catalog:7 | — | CLK's catalog host list (`:5`) omits EBO: edition gap. |
| 28 | EBO–WXA | AGREE | P56-P63 header; adapter #64007; module #32420S | EBO:238-244 · WXA:11, 21, 28, 36 | — | |
| 29 | EBO–MOT | AGREE | MOT #64010 listed | EBO:136 · MOT:17, 19-21 | — | MOT's host list (`:19-21`) omits EBO: edition gap. |
| 30 | EBO–SD | AGREE | microSD #64009 listed; P56 header, "programming and memory pins (58-63)" | EBO:20, 135 · SD:23-25, 93-116 | — | SD's +2..+5 are P58..P61. |
| 31 | EBO–RTC | AGREE | RTC #64013 listed | EBO:137 · RTC:13 | — | |
| 32 | EBO–HDA | AGREE | HD Audio #64014 listed | EBO:138 · HDA:9 | — | |
| 33 | EBO–H75 | AGREE | HUB75 #64032 listed | EBO:139 · H75 netlist:75-81, statement:42 | — | |
| 34 | EMB–ADD | AGREE | ES set #64006-ES; EMB named a host | EMB:103-104 · ADD:28-29 | — | |
| 35 | EMB–HYP | AGREE | HyperRAM listed; IO+0..15 fits two of EMB's four dual-capable headers | EMB:19-21, 105 · HYP:163-171 | — | |
| 36 | EMB–CLK | AGREE | Click #64008 listed and CLK names EMB | EMB:91-95 · CLK catalog:5 | — | |
| 37 | EMB–WXA | AGREE | P56-P63 header, WX adapter | EMB:209-211 · WXA:11, 28 | — | |
| 38 | EMB–MOT | AGREE | MOT on EMB; a second MOT "on the unused headers" | EMB:19-21 · MOT:19-21, 155-157 | E-048 falls on EMB:178-180 | EMB's four dual-capable headers (P0-P31) take two dual boards. EMB's list (`:101-106`) omits MOT: edition gap. |
| 39 | EMB–SD | AGREE | P56-P63 header | EMB:204-211 · SD:23-25 | — | |
| 40 | EMB–RTC | AGREE | single standard accessory socket | EMB:19-21 · RTC:20-22 | — | Thin. |
| 41 | EMB–HDA | AGREE | single socket; supply pins | EMB:19-21 · HDA:18-21 | — | Thin. |
| 42 | EMB–H75 | AGREE | EMB with a P2-EC is a stated host; H75 spans offsets 0-15 | EMB:19-21 · H75 statement:42; netlist:75-76 | — | |
| 43 | ADD–HYP | AGREE | both seat on the Eval's edge headers; advice to use the auxiliary supply | ADD:31-36, 45-46 · HYP:24, 52-53 | — | ADD "P2-USB socket" (`:35`) against HYP "AUX USB port" (`:53`) and EVAL "AUX USB" (EVAL:92, :457): a port-name slip, handed to topic 14e (Observed). |
| 44 | ADD–CLK | AGREE | host list: Eval, EBB, EMB | ADD:28-29 · CLK catalog:5 | — | |
| 45 | ADD–WXA | AGREE | "any … 2x6 accessory header" | ADD:25-26 · WXA:10, 17, 23 | — | |
| 46 | ADD–MOT | AGREE | host list: Eval, EBB, EMB | ADD:28-29 · MOT:19-21 | — | ADD single sockets, MOT dual: each board's own. |
| 47 | ADD–SD | AGREE | "any … 2x6 accessory header" | ADD:25-26 · SD:21-22, 55 | — | |
| 48 | ADD–RTC | AGREE | single standard 2x6 socket | ADD:25-26 · RTC:20-22, 37 | NEW-1 on RTC:49 only | |
| 49 | ADD–HDA | AGREE | single standard 2x6 socket; Digital Video Out "ACC 5V" pad against HDA's unused 5V | ADD:25-26, 218-221 · HDA:18-21; audit:166 | NEW-1 on HDA:68, :126 only | |
| 50 | ADD–H75 | AGREE | the same three hosts | ADD:28-29 · H75 statement:42 | — | |
| 51 | HYP–CLK | AGREE | dual spans 16 offsets: lower header +0..+7, upper +8..+15 | HYP:163-171 · CLK netlist:55-75, 126-140 | G-012 (ANSWERED, KNOWLEDGE-GAPS.md:40) states the rule | Specific. |
| 52 | HYP–WXA | SILENT | — | HYP:45, 163-171 · WXA:59-67 | — | HYP is a dual Eval board; WXA a single board; no shared value. |
| 53 | HYP–MOT | AGREE | dual spans offsets 0-15; lower/upper header | HYP:163-171 · MOT:564, 653 | — | Specific. |
| 54 | HYP–SD | AGREE | 5V pin unused by both | HYP:57, 77 · SD:80-85 | — | Thin. |
| 55 | HYP–RTC | SILENT | — | HYP:45 · RTC:20-22 | NEW-1 falls on RTC:49 | HYP's "dual" is true (it uses IO+0..15); RTC's identical wording is the slip. A different board's fact, so no pair difference. |
| 56 | HYP–HDA | AGREE | 5V pin unused (HDA schematic: ADC pin 11 no-connect); two-header span for a side-by-side pair | HYP:57, 77 · HDA:18-21; audit:166, 185-187 | NEW-1 on HDA:68, :126 only | |
| 57 | HYP–H75 | AGREE | dual spans offsets 0-15; lower 0-7, upper 8-15 | HYP:163-171 · H75 netlist:75-76, 98-123 | — | Specific. |
| 58 | CLK–WXA | SILENT | — | CLK netlist:55-75 · WXA:59-67 | — | Different boards, no shared value. |
| 59 | CLK–MOT | AGREE | dual header pair: A/lower = 0-7, B/upper = 8-15; power row and ground row | CLK netlist:57-75, 126-142 · MOT:206-300, 564, 653 | — | Specific, after the orientation reading above. |
| 60 | CLK–SD | AGREE | 5V pin: used by CLK, N/C on SD; VIO3V3 powers both | CLK netlist:57-64, 81-84 · SD:71-85 | — | Thin. |
| 61 | CLK–RTC | SILENT | — | CLK netlist:55-75 · RTC:57-64 | NEW-1 falls on RTC:49 | RTC single, CLK dual: different boards. |
| 62 | CLK–HDA | AGREE | the identical symbol: pins 1-2 ground, 3-10 = IO+0..IO+7, 12 = VIO3V3, 11 = 5V (CLK) or no-connect (HDA) | CLK netlist:57-64 · HDA audit:156-166 | — | Specific; two schematic readings of record. |
| 63 | CLK–H75 | AGREE | power/ground and IO order, after the 180-degree turn (orientation reading above) | CLK netlist:57-75, 126-140 · H75 netlist:98-123 | — | Specific. A comparison of raw pin numbers would show a difference; both symbols number the same header differently. |
| 64 | WXA–MOT | SILENT | — | WXA:59-67 · MOT:564-756 | — | |
| 65 | WXA–SD | AGREE | both seat on the P56-P63 header | WXA:11, 36 · SD:23-25 | — | WXA +0 RES / +1 PGM against SD +1 DET: each on its own board. |
| 66 | WXA–RTC | AGREE | standard single 2x6 accessory socket | WXA:10, 23 · RTC:20-22, 37 | — | |
| 67 | WXA–HDA | AGREE | standard single 2x6 accessory socket | WXA:10, 23 · HDA:18-21 | — | |
| 68 | WXA–H75 | SILENT | — | WXA:59-67 · H75 netlist:121-123 | — | |
| 69 | MOT–SD | AGREE | 5V pin not connected on both; VIO3V3 used | MOT:210-212, 305-312 · SD:71-85 | — | Thin. |
| 70 | MOT–RTC | SILENT | — | MOT:206-300 · RTC:57-64 | NEW-1 falls on RTC:49 | |
| 71 | MOT–HDA | AGREE | 5V no-connect; VIO3V3 / GND rows; DAC board's VIO3V3 N/C | MOT:206-300 · HDA:140; audit:164-166, 187 | — | |
| 72 | MOT–H75 | AGREE | dual 0-15; 5V and VIO3V3 positions in the Eval orientation | MOT:206-300 · H75 netlist:85-89, 98-119 | — | Specific. |
| 73 | SD–RTC | AGREE | single standard 2x6 accessory socket; VIO3V3, GND | SD:21-22, 55, 71 · RTC:20-22, 56, 68 | — | |
| 74 | SD–HDA | AGREE | single socket; 5V no-connect; VIO3V3, GND | SD:21-22, 80-85 · HDA:18-21; audit:164-166 | — | |
| 75 | SD–H75 | AGREE | 5V unconnected on SD, J1 pin 7 unconnected on H75; VIO3V3 | SD:80-85 · H75 netlist:85-88 | — | Thin. |
| 76 | RTC–HDA | AGREE | "standard single … accessory socket"; the same form-factor wording | RTC:20-22, 37, 49 · HDA:18-21, 56-57, 68 | NEW-1 (both sides) | The two guides share the same slip; they agree with each other. |
| 77 | RTC–H75 | SILENT | — | RTC:57-64 · H75 netlist:121-123 | — | |
| 78 | HDA–H75 | AGREE | 5V and VIO3V3 pins unconnected in the same corner after the turn; IO order | HDA audit:156-166, 185-187 · H75 netlist:85-88, 98-119 | — | Specific. |

**Count, 14c.** 78 rows = the matrix's 78. AGREE 69 · CONFLICT 0 · SILENT 9 · UNDECIDED 0.
SILENT rows: 16, 52, 55, 58, 61, 64, 68, 70, 77.

---

## Companion pairs (not counted in the 78)

A companion datasheet speaks only for its own chip.

| # | Pair | Verdict | Fact compared | Passages | Link | Note |
|---|---|---|---|---|---|---|
| C1 | AK5704 datasheet–HDA guide | AGREE | the codec's own pins: PDN ("L" power-down, "H" power-up), MCKI, BCLK, LRCK (frame sync), SDTO1, SCL, SDA, WINTN (interrupt output); I2C at 400 kHz | AK5704 `:305-347` (pin table), `:4432-4433` · HDA:84-95 (pin table), 63 | — | The I2C slave address (`%001000C`, `:4439-4441`, `:4485-4486`) and the CAD pin are not in the guide: silent, not a side (G-014, PARTIAL 2026-10-10, KNOWLEDGE-GAPS.md:42). The guide's +5 `SDTO2` (HDA:86) is the datasheet's pin 6, which is TDMIN until the SDTO2E bit is set (AK5704 `:319-325`): the guide names the function the pin has once enabled and says nothing of the default; no wrong value (open as Q-006, KNOWLEDGE-GAPS.md:109). The schematic reading (CAD tied low, address $10; audit `:147-148`) follows the datasheet's rule, and is F-723's ground (F-723, CONFIRMED, P2KB-CORRECTION-FINDINGS.md:195). |
| C2 | PCF8523 datasheet–RTC guide | AGREE | SCL input; SDA input/output; INT and CLKOUT outputs on one combined pin (INT1/CLKOUT, "either"); open-drain; backup-battery switch-over; I2C to 1000 kbit/s; backup current 150 nA | PCF8523 `:11`, `:13-14`, `:24-25`, `:31`, `:265-272`, `:280` · RTC:31-36, 47-48, 63-67 | — | The I2C address (read `D1h`, write `D0h`, `:25`) is not in the guide: silent (G-013, ANSWERED 2026-06-29, KNOWLEDGE-GAPS.md:41). "SCL/INT/CLKOUT share one IO pin" (RTC:64, :73) is the board's wiring, which the datasheet cannot state. The code-tip pull-up wording (RTC:74-77) is E-004's (RESOLVED, SOURCE-ERRATA.md:373), not compared here. |

---

## Proposals

### NEW-1 — the RTC and HD Audio guides' "dual 2x6-pin" form factor against their own single-socket statements (kind (i))

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **#64013 P2 RTC Add-on Guide** v1.0 11/29/2022 | p.2 Key Specifications | "Form factor: dual 2x6-pin female passthrough headers with 0.1" spacing" | `sources/P2-RTC-Add-on/P2-RTC-Add-on-text.txt:49` |
| Against (same document) | same | p.1 overview and features | "compatible with any standard single Parallax P2 accessory socket … The connector is a standard 2x6-way 0.1" pitch socket"; "2x6-pin female socket … compatible with the standard Parallax P2 single Accessory sockets" | `…-text.txt:20-22`, `:37` |
| Against (same document) | same | p.2 Pin Connections | one group only: VIO3V3, +0..+7, GND (a dual header would carry +8..+15) | `…-text.txt:54-68` |
| Further side | **#64014 P2 HD Audio Add-on Set Guide** v1.0 10/26/2022 | p.2 (ADC) and p.4 (DAC) Key Specifications | "Form factor: dual 2x6-pin female passthrough headers with 0.1" spacing"; "dual 2x6-pin female pass-through headers" | `sources/P2-HD-Audio-Add-on/P2-HD-Audio-Add-on-text.txt:68`, `:126` |
| Against (same document) | same | p.1 overview and p.2, p.4 features | "compatible with any standard single Parallax P2 accessory socket … designed to fit side-by-side if installed at a dual port"; "2x6 female socket … compatible with the standard Parallax P2 Accessory sockets" | `…-text.txt:18-21`, `:56-57`, `:117-118` |
| Against (same document, schematic) | #64014 Rev A schematic, zone tables | sheet 2, J101; sheet 3, J201 | J101 and J201 each a 12-pin header (pins 1-12); each board uses +0..+7 only. J102/J105/J106/J203 are 1x1 or 1x3 options | `…-complete-extraction-audit.md:156-166`, `:185-187` (the rest of each sheet is NOT READ, lines 177, 195) |

**OUR FINDING.** Each guide states both "single socket" and "dual 2x6 headers" for a board whose pin table is one group of
eight offsets. The HyperRAM and Motor Driver guides use "dual" truly (each spans IO+0..IO+15). The "dual" line in the
RTC and HD Audio Key Specifications reads as copied from those. Which wording is right is not shown by the guides
themselves (E-037's ruling applies); the pin tables and the schematic readings point to the single socket.
**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum, kind (i). Evidence tier: each document
against itself, with the HDA schematic readings (`READ`) as context. The arbiter may file RTC and HD Audio as two
entries.
**Reached our KB?** Follows. `hardware/addon-rtc.yaml:170` ("dual 2x6-pin female passthrough"),
`hardware/addon-hd-audio.yaml:145`, `:153` carry the guides' "dual"; the same files state the single socket
(`addon-rtc.yaml:25`; `addon-hd-audio.yaml:28-29`, `:39`, `:104`).

### F-NEW-1 — the same lines in served YAML (lean: not filed)

`hardware/addon-rtc.yaml:170` and `hardware/addon-hd-audio.yaml:145`, `:153` serve "dual" for boards the same files
describe as a single 8-pin group. No code reads a form-factor string, so this is a **pointer-only** difference by the
sweep's ruling; recorded for the arbiter's decision, not proposed as a filing.

### Additions proposed to existing rows

- **E-033** (CONFIRMED, SOURCE-ERRATA.md:1230), a further document naming the board: the Eval Board guide says "Certain
  accessory boards require a 5V supply, such as the USB accessory part-number 64006-ES(b)" (`sources/p2-eval-board/p2-eval-board-text.txt:255-257`).
  (b) is the Serial Host, so the Eval guide agrees with the Add-on guide's body (`p2-eval-add-on-boards-text.txt:113-115`)
  and not with its v1.1 history line (`:405-407`). It is Rev C against a Rev B note, so it does not close G-031
  (OPEN, KNOWLEDGE-GAPS.md:59); it is a witness to add.
- **E-008** (RESOLVED, SOURCE-ERRATA.md:506): its passages (MOT `:637-646` against `:238-244`, now `:206-244`'s drawing)
  fall on no other document's fact in this unit; no pair is affected and no addition is proposed. The header drawing
  `:206-244` still reads `PWM_UH | 9 | 8 | PWM_UL`.
- **E-048** (CONFIRMED, SOURCE-ERRATA.md:1648), owned by topic 14b: its passage (EMB `:176-180`) falls in pairs 3, 24 and 38
  here; recorded as a link on each, no verdict depends on it.

### GAP-NEW

None. The base-pin rule (a header's base pin is a multiple of 8) is stated by no document in this unit: the carriers give
groups of eight (`EVAL:578-581`, `EBB:146-147`), the add-ons give offsets, and the rule that joins them is G-012's (ANSWERED).

---

## Observed, not filed

- **ADD:34-35 "P2-USB socket"** against EVAL's "AUX USB port" (`EVAL:92`, `:285`, `:457-466`) and HYP:53 "AUX USB port": the
  Eval has a PC-USB and an AUX-USB port, no "P2-USB". Likely a name slip; a board-power fact, **handed to topic 14e**.
- **EBB:118 "#34020S"** against EBB:219, WXA:21 "#32420S": already routed to topic 14d (8bc results).
- **HYP internal:** the optional INT pad is listed as device A (`:101`) and IO+14 INT# as device B (`:170`). The pad and the
  header pin are different signals, so no conflict is read; recorded only so a later pass does not re-derive it.
- **HYP:22 "#64000-ES"** against EVAL's "Rev C (64000)" and ADD:28 "#64000" / ADD:42 "#64000-ES": product-number
  usage of the limited-edition board; not a header fact, no side taken.
- **CLK:81-84, Q-010 (OPEN, KNOWLEDGE-GAPS.md:113):** whether `5V_B` / `VIO_3V3_B` are commoned with `_A` is not drawn; no other
  document speaks.
- **The Eval header silkscreen is not in the text capture** (`EVAL:921-1010` is OCR noise); G-012's closed rule quotes it from
  the derived reference. Any later comparison of Eval positions against CLK/HDA/H75 rests on that image and on H75's photo reading.

## Handed to other units

- 14e: the "P2-USB socket" naming (above).
- 14d: EBB's "#34020S" (already routed).
- 14b: E-048 passages fall in pairs 3, 24, 38 only as a link.

## QUESTIONS

None.
