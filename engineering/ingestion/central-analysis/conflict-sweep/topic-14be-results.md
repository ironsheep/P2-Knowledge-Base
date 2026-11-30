# Topic 14b and 14e — Edge connector and pinout; board power, regulators and LEDs: pair results (task «#504», sub-topics 14b, 14e)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, Splits table: **14b k = 5, 10 pairs**;
**14e k = 6, 15 pairs**; 25 pair rows below.

**Passages.** The arbiter's hit files `hits-14b.txt` and `hits-14e.txt` (this folder) located the passages; every capture was
then read whole (the five Edge guides and the Eval Board guide; Eval Board lines 20-120, 222-604, 604-760, 840-910 and the
LED, power and reset sections). Figures: the Edge Breakout guide's p.10 *P2 Edge Socket Pinout (PCB Bottom View)* and the
Edge Module's p.12 pad strip were **viewed** (`engineering/ingestion/_staging/image-ops/496/eb64029-p10-10.png`,
`…/ecmod-p12-12.png`); the Edge Mini's p.9 pinout is read from its 2026-11-27 audit §7 (cell-for-cell identical to the
Breakout's, per that audit), not viewed by me.

**Capture keys** (all under `engineering/ingestion/sources/`):

| Key | Document | Capture |
|---|---|---|
| EVAL | #64000 Eval Board Rev C guide v2.0 29/6/2020 | `p2-eval-board/p2-eval-board-text.txt` |
| EC | P2 Edge Module Rev D #P2-EC v3.0 6/3/2022 | `edge-standard-module/edge-standard-module-text.txt` |
| EC32 | P2 Edge Module #P2-EC32MB v2.0 5/23/2022 | `edge-32mb-module/edge-32mb-module-narrative.txt` |
| EBB | P2 Edge Module Breadboard #64020 v1.2 01/07/2021 | `edge-module-breadboard/edge-module-breadboard-narrative.txt` |
| EBO | P2 Edge Breakout Board #64029 v1.0 03/01/2023 | `edge-breakout-board/edge-breakout-board-narrative.txt` |
| EMB | P2 Edge Mini Breakout Board #64019 v1.1 11/30/2020 | `edge-mini-breakout/edge-mini-breakout-text.txt` |

**Rules applied.** (1) A board's own fact is not another board's (the 8c rule): the Eval Board's regulator, USB power
and LED buffer are not compared with an Edge module's, nor a module's with a carrier's, unless one guide states the other
board's figure. (2) The Edge module routes power as 8 blocks of 8 pins (V00 … V56); the silicon has 16 groups of 4. Both
Edge module guides and the Eval Board guide state both (EC:135-145, EC32:174-182, EVAL:565-581): not a conflict. (3) A
list's absence of an item is silence (the carriers' P58-P61 rows list the flash only, the module's rows add the microSD).
(4) The carrier guides' own pad tables are headed by the module they describe: EBO:373 "(On board the #P2-EC Edge
Module)", and each says "requires P2 Edge Module / P2-EC" (EBB:66, EBO:57, EMB:45). The EC32's different pad set is the
EC32's own fact.

---

## 14b — Edge connector and Edge-module pinout

### Fact table (what each document states on 14b)

| Fact | EC | EC32 | EBB | EBO | EMB |
|---|---|---|---|---|---|
| Connector | 80-way, 0.05" (1.27 mm), double-sided, 40 pads per side (`:49`, `:83`, `:274-275`) | same (`:74`, `:124`, `:342-343`) | socket 80-way 0.05" vertical (`:81`) | same (`:154`) | same (`:120`) |
| Pins brought out | 64 (`:56`, `:79`); P0-P55 fully free, P56-P63 special (`:322`) | **46** accessible, 40 fully free; P40-P57 on the 32 MB RAM, P58-P63 special (`:83`, `:120`, `:417`) | table for the P2-EC: P0-P55 free, P56-P63 special (`:243`) | same (`:293`; "(On board the #P2-EC Edge Module)" `:373`) | same (`:249`) |
| Power pads | V00, V08, V16, V24, V32, V40, V48, V56, each LDO 300 mA shared with its group (`:333-356`) | V00-V32 and V56 (`:431-456`); no V40/V48 row | same eight (`:256-291`) | same (`:303-338`) | same (`:256-277`) |
| Alt functions P56-P63 | P56, P57 LED; P58-P61 flash SPI **and** microSD (DAT0/MISO, CMD/MOSI, DAT3/CS, CLK); P62, P63 Prop-Plug RX/TX (`:358-372`) | P38, P39 LED; P40-P57 PSRAM (`:459-465`, `:502-524`); P58-P61 flash and microSD; P62, P63 Prop-Plug (`:467-489`) | P56, P57 LED; P58-P61 flash SPI only; P62, P63 (`:294-324`) | same as EBB (`:341-371`) | same (`:279-293`) |
| RESn pad | pulled up 10K; reset 3 ms (`:381-384`) | same (`:530-535`) | same (`:336-341`) | 10K; reset on low (`:381`) | same (`:295`) |
| Supply pads | "5-16 VIN", "both edge connector pads", max 16 V (`:385-390`) | same (`:536-546`) | "5V" pads, "both 5V edge connector pads", max 5.5 V (`:342-343`) | same (`:387-388`) | same (`:296-297`) |
| GND pads | "all edge connector GND pads" (`:391-393`), no count | same (`:547-548`) | same, no count (`:353-354`) | "all **three** edge connector GND pads" (`:390-391`) | "all **four** edge connector GND pads" (`:299-301`) |
| NC pads | not connected, reserved (`:394-396`) | same (`:549-550`) | same (`:356-359`) | same (`:392`) | same (`:302`) |
| Socket pinout figure | strip of pad names, p.12 (not in text) | — | — | *P2 Edge Socket Pinout (PCB Bottom View)* p.10 (`:459`); read: 3 GND cells, 2 "5V", 2 NC | same figure (`:329`; audit §7: row 3 `5V GND RESn …`, row 4 `5V GND GND …`) |
| Header ranges | — | — | eight 2x6 headers, all 64 pins (`:26-28`, `:56`, `:192-194`); no 5V: P24-P31, P56-P63 (`:200-213`) | eight headers, all 64 (`:17-22`, `:39`, `:209-210`); no 5V: P24-P31, P56-P63 (`:232-238`) | five headers, **40** pins: P0-P31, P56-P63 (`:18-25`, `:35`, `:196-204`); but "each of the 64" (`:178-179`, E-048) |
| Orientation markers | orientation hole (`:50`) | same (`:75`) | marks P0 and P38 (`:86-88`) | circle / ring (`:73-75`, `:156-157`) | P0 and P38 labels (`:59-60`) |
| Fit | fits the Breadboard, Mini Breakout, 80-pin kit (`:33-35`) | same words (`:35-37`) | accepts #P2-EC (`:23`) | accepts #P2-EC (`:14`) | accepts #P2-EC (`:17`) |

### Pair results, 14b (10)

| # | Pair | Verdict | Fact compared | Passages | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | EC–EC32 | AGREE | connector; V-pad scheme; flash/microSD pins P58-P61; Prop-Plug P62/P63; RESn, VIN, GND, NC rows | EC:49, 83, 274-275, 333-356, 362-372, 381-396 · EC32:74, 124, 342-343, 431-456, 467-489, 530-550 | — | The differences (LED pads P56/P57 against P38/P39; P40-P57 on the RAM; 46 against 64 pads) are the two modules' own pad sets. Revision history EC:446-455 = EC32:621-628. |
| 2 | EC–EBB | AGREE | connector; V pads; P56-P63 roles; RESn; supply pad | EC:49, 321-372, 381-390 · EBB:81, 243-324, 336-345 | — | EBB lists flash only on P58-P61 (EC adds microSD): absence, silence. EBB's pad row "5V … MUST NOT exceed 5.5V" against EC's "5-16 VIN … 16V": the hand-off (1) case; carrier's own net, AGREE (see Observed O-1). EBB's P24-P31 row lacks EC's "avoid high-speed" note: absence. |
| 3 | EC–EBO | AGREE | as 2 | EC:49, 321-372, 381-396 · EBO:154, 293-392 | — | Same notes; EBO (2023) post-dates EC v3.0 and still lists flash only on P58-P61 (absence, not a value). |
| 4 | EC–EMB | AGREE | as 2 | EC:49, 321-372, 381-396 · EMB:120, 249-302 | — | EMB:178-179 ("each of the 64 … connect to an accessory header") is E-048 (`CONFIRMED`, SOURCE-ERRATA.md:1648), a statement against EMB's own 40; EC states nothing about headers, so it is not a side against EC. |
| 5 | EC32–EBB | AGREE | connector; V pads; supply, RESn, GND, NC rows; fit | EC32:35-37, 74, 417-456, 530-550 · EBB:23, 81, 243-359 | — | EBB's table is the P2-EC's; the EC32's P40-P57 are on its RAM and are not at the connector. See O-2 and GAP-NEW-1. |
| 6 | EC32–EBO | AGREE | as 5 | EC32:35-37, 417-456, 530-550 · EBO:14, 154, 293-392 | — | EBO:373 scopes its table to the #P2-EC. |
| 7 | EC32–EMB | AGREE | as 5 | EC32:35-37, 417-456, 530-550 · EMB:17, 120, 249-302 | — | As 6. |
| 8 | EBB–EBO | AGREE | eight headers, 64 pins; no-5V headers P24-P31 and P56-P63, white square beside V24, RES beside V56; pad tables word for word | EBB:26-28, 56, 200-216, 243-359 · EBO:17-22, 39, 232-244, 293-392 | — | EBB has no count of GND pads (EBB:353), EBO says three: no clash. Programming-header arrow order (EBB:104 against EBO:181) is topic 14d. |
| 9 | EBB–EMB | AGREE | no-5V headers; pad tables; header sets (eight on EBB, five on EMB: different boards) | EBB:200-216, 243-359 · EMB:196-211, 249-302 | — | EMB's "four" GND pads is set against EBO (pair 10), not EBB, which gives no count. |
| 10 | EBO–EMB | CONFLICT | number of GND pads on the Edge connector | EBO:390-391, 459 · EMB:299-301, 329 | NEW-1 | The two socket-pinout figures are cell for cell identical (EMB audit §7) and show three GND cells; EBO says "three", EMB says "four". Everything else in the two pad tables agrees. |

**Count, 14b.** 10 rows = the matrix's 10. AGREE 9 · CONFLICT 1 · SILENT 0 · UNDECIDED 0. CONFLICT row: 10.

---

## 14e — board power inputs, regulators and indicator LEDs

### Fact table (what each document states on 14e)

| Fact | EVAL | EC | EC32 | EBB | EBO | EMB |
|---|---|---|---|---|---|---|
| Supply input | USB 5 VDC, abs max 5.5 (`:82`); PC-USB 500 mA, AUX-USB 2000 mA, auto-selected (`:90-92`, `:313-315`); AUX pads 4.5-5.5 V, must not exceed 5.5 (`:438-440`) | 5-16 VDC, reverse-polarity protected, abs max 16 V (`:65`, `:70`, `:385-390`, `:414`); Rev C raised max 5.5 to 16 (`:446`) | same (`:93`, `:113`, `:536-545`, `:580-590`) | 2.1 mm barrel jack, 5 VDC only, abs max 5.5 (`:53`, `:61`, `:94-95`, `:408-416`) | same (`:35`, `:53`, `:164-170`, `:421-429`) | same (`:33`, `:41`, `:134-140`, `:322`) |
| Input current | — | min 100 mA, typical 500-1000, up to 3 A (`:71-74`, `:388`) | min 100, typical 500-1000, up to 3 A (`:114`, `:544`) | min 100, typical 1000 (`:62-65`) | min 100 (`:54-56`) | min 100 (`:42-44`) |
| Core (VDD) regulator | 1.8 V, 2 A, 1 MHz, locks off after a fault until power-cycled (`:64`, `:93`, `:326-343`) | 1.8 V, 3 A, 750 kHz; shuts down 20 ms, retries 2.5 ms (`:59`, `:81`, `:112-119`) | same (`:87`, `:122`, `:149-162`) | — | — | — |
| Brown-out | ~1.5 V, via the regulator's PG to RESn (`:108-110`, `:346-347`) | ~1.5 V (`:121-122`) | ~1.5 V (`:163-164`) | — | — | — |
| I/O (VIO) regulators | 3.3 V LDO per 8 pins, 300 mA, fed from the common 5 V rail; labelled `Vxxxx` (`:66`, `:94`, `:559-587`, `:848-869`) | eight 3.3 V LDOs, 300 mA, fed by a 3.8 V / 3 A switcher; labelled `Vxx` (`:61-64`, `:82`, `:124-145`) | same (`:89-93`, `:123`, `:165-182`) | one 3.3 V regulator per 8 pins, 300 mA, `Vxx`, "do not join Vxx pins" (`:66`, `:141-158`) | same (`:57`, `:256-273`) | same (`:45`, `:225-235`) |
| Accessory 5 V | ACC HDR jumper, shipped OFF (`:244-265`, `:482-496`) | — | — | ACC ON/OFF 3-position header (`:177-182`, `:192-204`) | "PWR ON" and "HDR 5V ON" jumpers on a 2x3 header (`:190-206`, `:208-215`) | 5 V "connected directly to the Power Jack" (`:176-185`) |
| Power switch and LED | — | — | — | 2-position switch, white power LED; Rev B discharges 5 V outputs via 10K when off (`:166-172`, `:463`) | none; power header jumper (`:190-197`) | none |
| Indicator LEDs | eight, P56-P63, octal buffer, lit when the line is **low** (`:63`, `:537-546`, `:731-747`); USB ON / ACT / fault LEDs (`:73`, `:288-302`, `:320`) | two, P56/P57, dual Schmitt buffer, lit when the line is **high**; enable switch "LED" (`:57-58`, `:190-193`, `:230-259`) | two, **P38/P39**, same buffer, same switch (`:85-86`, `:226-228`, `:305-330`) | alt-function rows P56/P57 "Buffered LED" (`:294-300`) | same (`:341-347`) | same (`:279-281`) |
| LED pin-state advice | "driven high or low, or have I/O pin pull-ups activated" (`:742-743`) | same words (`:242-243`) | same (`:313-314`) | — | — | — |
| Reset button | "Press and release to reset and execute the selected Propeller 2 boot sequence" (`:550-554`) | boot per the mode table "upon startup or after reset" (`:197-200`); 16 MB SPI flash (`:77`) | same (`:230-233`) | "…load and run the program in **EEPROM**" (`:173-176`) | same (`:185-188`) | same (`:160-164`) |

### Pair results, 14e (15)

| # | Pair | Verdict | Fact compared | Passages | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | EVAL–EC | AGREE | per-8-pin LDO 3.3 V 300 mA; brown-out ~1.5 V; LED pin-state advice | EVAL:94, 346-347, 559-587, 742-743 · EC:82, 121-122, 131-145, 242-243 | E-010 (`RESOLVED`, SOURCE-ERRATA.md:545), E-071 (`CONFIRMED`, :2175), E-072 (`CONFIRMED`, :2198) | The two agree on the sentence "have I/O pin pull-ups activated", which is E-010's (see Additions). VDD (2 A/1 MHz against 3 A/750 kHz), supply input (USB 5 V against 5-16 V) and LED polarity (low against high) are each board's own circuit, not compared. E-071/E-072's oscillator sentence (EVAL:389-390, EC:163-164) is outside this unit (topic 3). |
| 2 | EVAL–EC32 | AGREE | as 1 | EVAL:94, 346-347, 559-587, 742-743 · EC32:123, 163-164, 171-182, 313-314 | E-010 (`RESOLVED`, :545) | EC32's LEDs are on P38/P39, the Eval's on P56-P63: board facts. |
| 3 | EVAL–EBB | CONFLICT | what the reset button runs | EVAL:550-554 · EBB:173-176 | E-085 (`CONFIRMED`, SOURCE-ERRATA.md:2472) | Same precedent as topic 8c pair 33. Agree on 5 V accessory supply with a jumper (EVAL:244-265 · EBB:177-182), no-5V headers (EVAL:494-515 · EBB:200-213), 300 mA per group (EVAL:94 · EBB:157). EVAL's 5 V USB with abs max 5.5 and EBB's jack with abs max 5.5 are each board's own input. |
| 4 | EVAL–EBO | CONFLICT | as 3 | EVAL:550-554 · EBO:185-188 | E-085 (`CONFIRMED`, :2472) | Agree on the HDR 5 V jumper idea (EVAL:244-265 · EBO:190-206), no-5V headers. |
| 5 | EVAL–EMB | CONFLICT | as 3 | EVAL:550-554 · EMB:160-164 | E-085 (`CONFIRMED`, :2472) | |
| 6 | EC–EC32 | AGREE | supply 5-16 VDC; VDD 1.8 V 3 A 750 kHz; 3.8 V switcher into the LDOs; brown-out; LED buffer, switch, advice; revision text | EC:59-65, 81-82, 112-127, 190-259, 446-455 · EC32:87-93, 122-123, 149-168, 226-330, 621-628 | E-010 (`RESOLVED`, :545) | Same text except the LED pins (P56/P57, P38/P39), the module's own. EC32 prints "3.8, V" (EC32:89), a typo. |
| 7 | EC–EBB | CONFLICT | what a reset runs on the P2 Edge Module | EC:77, 197-200 · EBB:173-176 | E-085 (`CONFIRMED`, :2472) | Hand-off (1): EBB's 5 VDC jack, max 5.5 V (EBB:53, 61, 94-95) and EC's 5-16 VIN, max 16 V (EC:65, 385-390) are different boards' inputs; EBB states no figure for the module's input other than its own pad row (O-1). Agree on 300 mA per group, P56/P57 LED pads. |
| 8 | EC–EBO | CONFLICT | as 7 | EC:77, 197-200 · EBO:185-188 | E-085 (`CONFIRMED`, :2472) | As 7 on the input (EBO:53, 164-170). |
| 9 | EC–EMB | CONFLICT | as 7 | EC:77, 197-200 · EMB:160-164 | E-085 (`CONFIRMED`, :2472) | As 7 on the input (EMB:41, 134-140). |
| 10 | EC32–EBB | CONFLICT | as 7 | EC32:230-233 · EBB:173-176 | E-085 (`CONFIRMED`, :2472) | Same hand-off ruling. The carriers' "P56/P57 Buffered LED" rows are the P2-EC's (EBO:373); the EC32's LEDs are on P38/P39. |
| 11 | EC32–EBO | CONFLICT | as 7 | EC32:230-233 · EBO:185-188 | E-085 (`CONFIRMED`, :2472) | |
| 12 | EC32–EMB | CONFLICT | as 7 | EC32:230-233 · EMB:160-164 | E-085 (`CONFIRMED`, :2472) | |
| 13 | EBB–EBO | AGREE | barrel jack 5 VDC only, abs max 5.5; USB-to-DC cable #805-00019; 300 mA per group; 5 V accessory supply with a switch/jumper; reset sentence (the same wording) | EBB:53, 61, 94-100, 141-158, 177-182, 173-176 · EBO:35, 53, 164-170, 190-206, 256-273, 185-188 | — | EBB's 5V adapter is named "5V 18W USB Power Adapter" (EBB:99-100), EBO's "USB Mains Adapter" (EBO:167): the same part number #750-00001 (Observed O-4). The EBB power switch and LED have no EBO counterpart: silence. The shared reset sentence is E-085's claim, so the pair agrees with itself. |
| 14 | EBB–EMB | AGREE | as 13 | EBB:53, 61, 94-100, 141-158 · EMB:33, 41, 134-140, 225-235 | — | |
| 15 | EBO–EMB | AGREE | as 13 | EBO:35, 53, 164-170, 256-273 · EMB:33, 41, 134-140, 225-235 | — | EMB:136 names "the P2 Edge Breadboard" in its own power paragraph, a slip against its own title (EMB audit §9; O-5). |

**Count, 14e.** 15 rows = the matrix's 15. AGREE 6 · CONFLICT 9 · SILENT 0 · UNDECIDED 0.
CONFLICT rows: 3, 4, 5, 7, 8, 9, 10, 11, 12, all on E-085.

**Total.** 25 rows = 10 + 15. AGREE 15 · CONFLICT 10 · SILENT 0 · UNDECIDED 0.

---

## Existing E-rows linked (re-located in `SOURCE-ERRATA.md` by `grep -n "^## E-"`, 2026-11-30)

| Entry | Status, line | Pairs | Note |
|---|---|---|---|
| E-048 | `CONFIRMED`, :1648 | 14b pair 4 (and the header-range fact on EMB) | An internal clash of EMB's; not a side against any other guide (all others give the headers they have). The 2026-11-27 audit §6 settles five headers, 40 pins. |
| E-085 | `CONFIRMED`, :2472 | 14e pairs 3, 4, 5, 7-12 | Same sentence, same sides as topic 8c's rows. |
| E-010 | `RESOLVED`, :545 | 14e pairs 1, 2, 6 | Further side proposed below. |
| E-071 | `CONFIRMED`, :2175 | 14e pair 1 (context) | The 9 pF sentence lies outside this unit's facts. |
| E-072 | `CONFIRMED`, :2198 | 14e pair 1, 6 (context) | As E-071. |
| E-005 | `RESOLVED`, :410 | none | Covers the Eval's §18 "P58 - DI/CD" prose against its own table (EVAL:690-691 against :878-880); a microSD pin-role fact, outside 14b/14e. |
| E-009 | `RESOLVED`, :531 | none | The Eval's dimension line (EVAL:98) is not a 14e fact. |

---

## Proposed entries (placeholder IDs; the arbiter allocates)

### NEW-1 — the Edge Mini Breakout guide says "all four edge connector GND pads"; the Edge Breakout guide says "all three"; the P2 Edge Socket Pinout in both guides shows three · proposed `CONFIRMED` · kind (i) and (ii)

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Edge Mini Breakout Board (#64019)**, v1.1 11/30/2020 | Edge Connector Pin Assignments, *Other* pins, GND | *"Provides common signal and supply voltage ground. Connection of all four edge connector GND pads to a solid ground plane on an external layer recommended."* | `edge-mini-breakout/edge-mini-breakout-text.txt:299-301` |
| Against (same document) | same | p.9 *P2 Edge Socket Pinout (PCB Bottom View)* | rows 3 and 4: `5V GND RESn V08 …` and `5V GND GND V00 …`: three GND cells | `edge-mini-breakout-text.txt:329`; reading: `edge-mini-breakout-complete-extraction-audit-2026-11-27.md` §7 (line 100) |
| Against | **P2 Edge Breakout Board (#64029)**, v1.0 03/01/2023 | same section | *"Connection of all three edge connector GND pads to a solid ground plane on an external layer is recommended."* | `edge-breakout-board/edge-breakout-board-narrative.txt:390-391` |
| Against (the same figure) | same | p.10 *P2 Edge Socket Pinout (PCB Bottom View)* | row 3 `5V GND RESn …`, row 4 `5V GND GND V00 …`; viewed: three GND cells, two 5V, two NC | `edge-breakout-board-narrative.txt:459`; `_staging/image-ops/496/eb64029-p10-10.png` |
| Context | **P2 Edge Module Rev D (#P2-EC)**, v3.0; EBB v1.2 | GND row | *"Connection of all edge connector GND pads…"* (no count) | `edge-standard-module-text.txt:391-393`; `edge-module-breadboard-narrative.txt:353-354` |

**OUR FINDING (proposed).** The 80-pad connector has 64 I/O pads, 8 V pads, RESn and two NC (75), leaving 5; the guides'
"both" supply pads (EC:385, two "5V" cells in the figures) take two, so three are GND. That is the figure's count and the
Breakout guide's. The Mini guide's "four" is wrong against its own figure. The Module's own pad strip (EC p.12, viewed) does
not carry a countable GND bracket at the crop, so the module is not used as a witness. Not established: nothing further.

**Would it disappear if Parallax fixed the document tomorrow?** Yes (the Mini guide). Erratum.

**Evidence tier:** the Mini guide against its own pinout figure (as read in its audit) and against the Breakout guide's text
and viewed figure; arithmetic on the 80 pads is an indicator. No bench. · **Reached our KB?** **Never carried:**
`grep -rn -i "GND pad" deliverables/ai/P2/hardware --include=*.yaml` finds only `edge-standard-module.yaml:213` and
`edge-32mb-module.yaml:197` ("connect all edge connector GND pads"), no count, and nothing in `edge-mini-breakout.yaml`.
No F-NEW.

### Additions proposed to existing rows (no new ID)

- **E-010** (`RESOLVED`, :545) — a further claim side: the Eval Board guide §20 *LED Buffer*, *"In user code those pins
  could be driven high or low, or have I/O pin pull-ups activated, to control the LEDs without the high-impedance
  behaviour."* (`p2-eval-board-text.txt:742-743`), the same defective sentence as the two Edge guides' (EC:242-243,
  EC32:313-314). Reached our KB: `grep -n -i "pull-up" deliverables/ai/P2/hardware/p2-eval-board.yaml` finds nothing; never carried.
- **E-085** (`CONFIRMED`, :2472) — nothing new; 14e pairs 3-5, 7-12 are its pairs as 8c rows 33-35, 40-42, 46-48 record.

---

## Proposed corrections entries

None: NEW-1 is never carried; the E-010 addition changes no served line.

## Gaps (facts no document settles)

### GAP-NEW-1 — Which carrier-board header pins are live, and is it supported, when an EC32MB module (46 pads) sits in the Breadboard, Breakout or Mini Breakout?
The EC32 guide says its module "fits in the card edge socket" of the Breadboard and the Mini Breakout (EC32:35-37, the
sentence copied from the EC guide); the three carrier guides each name only the #P2-EC ("accepts", "requires",
EBB:23, 66, EBO:14, 57, 373, EMB:17, 45), publish headers for P40-P57 and LED rows for P56/P57, and none mentions the
EC32MB. Which headers are live follows from the EC32's own pad table (P40-P57 are not at its connector); whether Parallax
supports the pairing is stated nowhere. Bench route: none needed for the pad set; a statement from the carrier guides'
next edition would settle the support question. Partly derivable, so left to the arbiter's call whether a G-row is worth it.

---

## Observed, not a pair result (for the arbiter; not filed here)

- **O-1 (judgement, hand-off 1).** The three carriers' *Edge Connector Pin Assignments* "5V" row reads *"Power input pins
  for the Edge Module … The supply voltage MUST NOT exceed 5.5V!"* (EBB:342-343, EBO:387-388, EMB:296-297) against the Rev D
  module's *"5–16 VDC … MUST NOT exceed 16V!"* (EC:385-386) and its history *"VIN voltage maximum increased from 5.5V to 16V"*
  (EC:446). I ruled it the carrier's own net (a 5 V jack-fed rail that also feeds the accessory headers; the ratings
  tables give the jack as 5 / 5.5, EBB:408-416, EBO:421-429, EMB:322), so AGREE, as the hand-off directs. If the arbiter reads the
  row as the carrier stating the module's pad limit, EBO (2023, after EC v3.0) is the strongest case and pairs 14b 2-4 and
  14e 7-12 would carry a second CONFLICT.
- **O-2.** The carriers' P40-P55 headers and P56/P57 LED rows describe the #P2-EC (EBO:373); with an EC32MB those
  pads are not at the connector. See GAP-NEW-1.
- **O-3.** EC32's overview *"has 46 free I/O's available at the edge connector"* (`:31`) against its own *"46 accessible,
  40 fully free"* (`:120`) — loose wording of "free"; also the EC counts its LED pins (P56/P57) as not fully free
  (EC:79, 322) while the EC32 counts its LED pins (P38/P39) inside "P0-P39 are fully free" (EC32:417). A definition, no wrong
  value; not filed.
- **O-4.** Part #750-00001 is "Parallax 5V 18W USB Power Adapter" (EBB:99-100) and "Parallax USB Mains Adapter" (EBO:167,
  EMB:137): a name, not a value.
- **O-5.** EMB:136 says "power the P2 Edge Breadboard" (a different product, #64020); audit §9 records it among its typos.
- **O-6.** The Eval's LED buffer lights its LED when the line is low (EVAL:733-734), the Edge modules' when it is high
  (EC:233-234, EC32:307-308): two different circuits, each correct for its board; noted so a reader does not carry one to the other.
- **O-7.** EC32's PSRAM "typical burst speeds of 308 MB/s" (`:81-82`) and ">300 MB/s" (`:394`) beside 133 MHz SDR across
  16 bits (≈266 MB/s): not compared (no second document); a figure for a designer to check, not filed.
- **O-8.** The Eval Board's §18 "P58 - DI/CD … P59 - DO" against its own table (EVAL:690-691, 878-880) is covered by
  E-005 (`RESOLVED`, :410); not re-filed.
- **Routed:** programming-header arrow order and the `#34020S` part number (14d, as topic 8c); RESn 3.6 V rating (13a).
