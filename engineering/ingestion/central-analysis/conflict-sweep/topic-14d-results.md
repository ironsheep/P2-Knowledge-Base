# Topic 14d — Prop Plug / programming header and WX module: pair results (task «#504», sub-topic 14d)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, Splits table: **14d k = 7, 21 pairs**.
Documents in matrix order: p2-eval-board, edge-module-breadboard, edge-breakout-board, edge-mini-breakout,
p2-wx-adapter, parallax-wx-wifi, propplug-rev-e.

**Passages.** Every hit line of `hits-14d.txt` was read in place with its neighbours, in the capture the sweep head
names. Lines beyond the hits that are used below are named as such (the EVAL LED-buffer paragraph `:731-747`, the
WXW pin table `:286-327`, the WXW SIP part numbers `:10`, `:27`). Two facts live only in figures and were read from
the images: the Prop Plug's header order (`propplug-rev-e/assets/images-propplug-rev-e-2026-06-29/page-3.png`, read
this pass; its catalog row says the same) and the Edge Mini's header silkscreen
(`edge-mini-breakout/assets/images-edge-mini-breakout-2026-11-27/img-000.png`, read this pass). The three Edge
guides carry no figure caption for the programming header: the passages are the body text and, for the Breadboard,
its *Programming Header Pin Assignments* table.

**Capture keys** (all under `engineering/ingestion/sources/`):

| Key | Document | Capture |
|---|---|---|
| EVAL | #64000 Eval Board Rev C guide v2.0 29/6/2020 | `p2-eval-board/p2-eval-board-text.txt` |
| EBB | P2 Edge Module Breadboard #64020 v1.2 01/07/2021 | `edge-module-breadboard/edge-module-breadboard-narrative.txt` |
| EBO | P2 Edge Breakout Board #64029 v1.0 03/01/2023 | `edge-breakout-board/edge-breakout-board-narrative.txt` |
| EMB | P2 Edge Mini Breakout Board #64019 v1.1 11/30/2020 | `edge-mini-breakout/edge-mini-breakout-text.txt` |
| WXA | P2 WX Adapter #64007 v1.0 | `p2-wx-adapter/p2-wx-adapter-text.txt` |
| WXW | ESP8266 Wi-Fi Module #32420 v1.0 05/12/2016 | `parallax-wx-wifi/parallax-wx-wifi-text.txt` |
| PP | Prop Plug #32201 Rev E v3.0 2/03/2021 | `propplug-rev-e/propplug-rev-e-text.txt` |

---

## Fact table (what each document states on 14d)

| Fact | EVAL | EBB | EBO | EMB | WXA | WXW | PP |
|---|---|---|---|---|---|---|---|
| WX SIP module part number | "WX WiFi SIP Module (#32420S - not included)" (`:75-76`); URL `product/32420s` (`:525-526`) | **"ESP8266 WX WiFi Module SIP (#34020S)"** (`:117-118`); **"ESP8266 SIP WiFi module (#32420S)"** (`:218-219`) | #32420S (`:22`, `:61`, `:111`, `:243`) | #32420S (`:23`, `:49`, `:85`, `:211`) | #32420S (`:21`); "#32420s" (`:29`, `:35`) | title "ESP8266 Wi-Fi Module (#32420)"; "DIP (#32420D), or SIP (#32420S)" (`:10`); "32420S (right) - … SIP package" (`:27`); "32420S and 32420D product pages" (`:240`) | — |
| WX SIP form and pinout | — | — | — | — | "10-pin SIP socket with 0.1" spacing" (`:21`); module pins RES, PGM, DI, DO, CTS, 3.3V, GND (`:59-68`); 8 unpopulated pads PGM, DBG, ASC, CTS, RTS, DO, DI, RES (`:22`) | SIP: 0.1" row of 10 right-angle pins (`:114`); pins 1 VIN, 2 /PGM (IO0), 3 DBG, 4 ASC, 5 /CTS (IO13), 6 /RTS, 7 DO (TXD), 8 DI (RXD), 9 /RES (EN), 10 GND (`:287-319`); "four pins starting GND, RES, DI, DO" match the Prop Plug (`:182-183`) | — |
| WX adapter pin mapping to P2 | header RES pin beside V5663, "ideal for connecting to a WiFi module" (`:521-527`) | RES beside V56, "ideal for … P2 WX Adapter (#64007)" (`:213-219`) | same (`:238-244`); last header carries "58-63 and RES" (`:20-22`) | same (`:204-211`); fifth header "breaks out the programming pins" (`:21-23`) | accessory header pin 0 → module RES, 1 → PGM (IO0), 2-5 NC, 6 → DI (module RXD), 7 → DO (module TXD), header RES → CTS "Target board reset signal" (ESP IO13), VIO3V3 → 3.3V (`:59-68`); header "must also connect to P2 I/O pins P56-P63" (`:36`) | — | — |
| P62 / P63 direction | P62 "PC-USB RXD (P2 TXD)", P63 "PC-USB TXD (P2 RXD)" (`:886`, `:892`) | P62 "Prop-Plug RX (P2 TX)", P63 "Prop-Plug TX (P2 RX)" (`:318-324`); header △ = "P2 Serial programming TX pin … P62 … connect to the Prop Plug RX pin", ▽ = "RX pin … P63 … connect to the Prop Plug TX pin" (`:371-379`) | P62 "Prop-Plug RXD (P2 TXD)", P63 "Prop-Plug TXD (P2 RXD)" (`:365-371`) | same (`:291-293`) | P62 side = header pin 6 → module DI (RXD); P63 side = pin 7 → DO (TXD) (`:65-66`) | DO "Transmits serial data to microcontroller host"; DI "Receives serial data from microcontroller host" (`:311-315`) | figure `page-3.png`: header RX ◄ "Propeller TX", TX ► "Propeller RX" (P1 target, P30/P31) |
| Prop Plug header order / arrows | — | "marked △ ▽ RES VSS", corresponding to the Prop Plug's labelling (`:104-105`, `:362-363`); arrows "indicate the direction of data flow … correspond to the arrows on the Prop Plug … the arrow directions will match" (`:364-366`) | "marked ▽ △ RES VSS, … correspond to the pin labeling on the Prop Plug adapter" (`:180-181`); no per-pin table | "marked ▽ △ RES VSS … pin labelling on the Prop Plug adapter" (`:150-151`); photo `img-000.png` silk reads VSS RES ▲ ▼ left to right | — | — | figure order RX, TX, RES, VSS; RX arrow points into the plug, TX arrow out (`page-3.png`); "4-pin, 0.1" spaced male header" (`:24-26`); "pin labelling to both sides" (`:17`) |
| Header size, plug orientation | EVAL: external programmer or WiFi module "connected to the top-left (P62/P63) edge header" (`:611-614`) | "4-way 0.1" … components facing upward … RX and TX activity LEDs" (`:103-109`) | "4-pin … components facing upward … RX and TX activity LEDs" (`:179-184`) | same (`:148-156`) | — | — | 4-pin female SIP, 0.1"; TX and RX activity LEDs visible from either side (`:43`, `:46`) |
| Reset signal on the Prop Plug header | USB "DTR" to RESn via the USB RES switch (`:111-112`, `:605-608`): the on-board FTDI | RES to RESn; "pulse the RES pin low for approx. 20uS" (`:380-387`) | — | — | — | — | pulse "when the USB DTR signal is toggled from low to high … typically 15–25 µs" (`:28-29`); "~20 µs (typical)" (`:45`); DTR default, RTS or none (`:67-80`) |
| Levels | 3.3 V logic (`:868`) | 3.3 V logic (`:290`); not 5 V tolerant | 3.3 V; "NOT 5V TOLERANT" (`:227-229`) | 3.3 V (`:272-277`) | VIO3V3 → module 3.3V (`:68`) | SIP output high set by Vin (3.3 or 5 V), input high > Vin/2 (`:109-110`) | "True 3.3V CMOS drive output and TTL input"; buffered RX 3.3/5 V compatible, 5.5 V tolerant (`:41-42`) |
| Programming / wireless rate | "USB programming and serial data speed: User selectable up to 3 Mbps" (`:96`) | "Programming: Serial up to 2 MBaud; requires … Prop-Plug" (`:67`) | USB "Serial up to 2 MBaud"; wireless "(up to 2 MBaud)" (`:59-61`) | same (`:46-49`) | no rate | no rate (`grep baud` finds none) | "300 baud to 3 Mbps" (`:44`); "up to 3 M baud" (`:21`) |
| Prop Plug / WX switch-over | "switch off the USB Reset 'USB RES' … when using wireless programming" (`:530-532`); USB RES OFF for an external programmer or WiFi module (`:611-614`) | "Unplug the Prop Plug if you are using the P2 WX Adapter" (`:117-118`) | — | — | reset dropdown must be 'CTS' ("might be DTR by default") (`:49`) | /CTS IO13 "User configurable"; DTR IO12 on the DIP only (`:306`, `:326`) | — |
| Pull-up on P62/P63 (for the v55:92 note) | P56-P63 "high impedance by default", "not impacted by the presence of the LEDs or external pull-up resistors by default" (`:737-747`); the user "or breakout board" may add pull-ups at the header (`:742-744`) | none stated for P62/P63 (`:318-324`); RESn only, "pulled up to 3.3V with 10K" (`:336`, `:385`) | none for P62/P63 (`:365-371`); RESn only (`:381`) | none for P62/P63 (`:291-293`); RESn only (`:295`) | — | — (`grep pull`: only the /PGM line, `:296`) | — (figure: no pull-ups on P30/P31) |

---

## Pair results, 14d (21)

Pairs are numbered in matrix order: 1 = EVAL, 2 = EBB, 3 = EBO, 4 = EMB, 5 = WXA, 6 = WXW, 7 = PP.

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | EVAL–EBB | CONFLICT | WX SIP part number | EVAL:75-76, 526 · EBB:117-118 (and 218-219) | NEW-1 | Agree on RES beside V56/V5663 for WX (EVAL:521-527 · EBB:213-219) and P62/P63 direction (EVAL:886, 892 · EBB:318-324). Reset-button wording is E-085 (`CONFIRMED`, SOURCE-ERRATA.md:2472), 8c's, not re-filed. |
| 2 | EVAL–EBO | AGREE | WX SIP #32420S; RES on the P56-P63 header; P62/P63 | EVAL:75-76, 521-527, 886, 892 · EBO:22, 238-244, 365-371 | — | "PC-USB RXD (P2 TXD)" and "Prop-Plug RXD (P2 TXD)": same direction, different host device. |
| 3 | EVAL–EMB | AGREE | as 2 | EVAL:75-76, 521-527, 886, 892 · EMB:23, 204-211, 291-293 | — | |
| 4 | EVAL–WXA | AGREE | #32420S; RES on the header; P62/P63 | EVAL:75-76, 521-527, 886, 892 · WXA:11, 21, 36, 65-67 | — | EVAL's tip to switch USB RES off for wireless (EVAL:530-532) fits WXA driving the header RES. |
| 5 | EVAL–WXW | AGREE | part number | EVAL:75-76, 526 · WXW:10, 27 | — | "#32420S" is WXW's SIP form; WXW's title "#32420" is the family. No pin fact in EVAL to compare (as 8c pair 37). |
| 6 | EVAL–PP | SILENT | — | EVAL:886, 892, 605-614 · PP:28-29, 45 | — | EVAL's reset line is its own FTDI's DTR; it never names the Prop Plug. P62/P63 naming matches the plug's RX/TX convention but is a different device (8c pair 38). |
| 7 | EBB–EBO | CONFLICT | WX SIP part number | EBB:117-118 · EBO:22, 61, 111, 243 | NEW-1 | Programming header agrees (EBB:103-110, 362-387 · EBO:178-184): 4 pins, VSS, RES, then the P62/P63 pair, LEDs, upward orientation. The glyph order differs on the page (`△ ▽` against `▽ △`); see Observed O-1. |
| 8 | EBB–EMB | CONFLICT | WX SIP part number | EBB:117-118 · EMB:23, 49, 85, 211 | NEW-1 | Header agrees as 7 (EMB:146-156); O-1. |
| 9 | EBB–WXA | CONFLICT | WX SIP part number | EBB:117-118 · WXA:21, 29, 35 | NEW-1 | "#32420s" (WXA:29, 35) differs from "#32420S" in case only. EBB:373-379 and WXA:65-66 agree: P62 → the receiving side's RX. |
| 10 | EBB–WXW | CONFLICT | WX SIP part number | EBB:117-118 · WXW:10, 27 | NEW-1 | WXW's own text names the SIP "#32420S" (:10, :27). |
| 11 | EBB–PP | AGREE | header pin order and the reset pulse | EBB:104-105, 364-366, 371-387 · PP:`page-3.png`, 28-29, 45 | — | Pin by pin: EBB's first pin (△, P62 = P2 TX) connects to the plug's RX; the plug's first pin is RX ◄ "Propeller TX". Second: ▽ P63 (P2 RX) to plug TX. Then RES, VSS. Pulse: "approx. 20uS" low (EBB:386) against "~20 µs" / "typically 15–25 µs" (PP:45, 29): same figure (as 8c pair 56). |
| 12 | EBO–EMB | AGREE | same header passage, same WX text | EBO:178-184, 238-244, 365-371 · EMB:146-156, 204-211, 291-293 | — | Word for word apart from spelling (labeling / labelling) and the P2 `TXD` naming. |
| 13 | EBO–WXA | AGREE | #32420S; RES on the P56-P63 header; P62/P63 | EBO:20-22, 238-244, 365-371 · WXA:11, 21, 36, 65-67 | — | |
| 14 | EBO–WXW | AGREE | #32420S = the SIP form; SIP 0.1" | EBO:22, 61, 111 · WXW:10, 27, 114 | — | |
| 15 | EBO–PP | AGREE | Prop Plug header, RES, rate | EBO:59, 178-184 · PP:21, 24-26, 44 | — | "Serial up to 2 MBaud" is the board's programming rate; "300 baud to 3 Mbps" is the adapter's own capability: not one fact (as 8c pair 60). |
| 16 | EMB–WXA | AGREE | as 13 | EMB:21-23, 204-211, 291-293 · WXA:11, 21, 36, 65-67 | — | |
| 17 | EMB–WXW | AGREE | as 14 | EMB:23, 49, 85 · WXW:10, 27, 114 | — | |
| 18 | EMB–PP | AGREE | as 15 | EMB:46-49, 146-156 · PP:21, 24-26, 44 | — | |
| 19 | WXA–WXW | AGREE | the SIP's pins and their roles | WXA:21-22, 59-68 · WXW:114, 287-319 | — | Pin by pin: RES = /RES (EN) ; PGM = /PGM (ESP IO0, WXA:63 · WXW:294); DI = module RXD, DO = module TXD (WXA:65-66 · WXW:311-314); CTS = ESP IO13 (WXA:67 · WXW:306); 3.3V = VIN (WXW allows 3.3 or 5 V); GND. WXA's eight unpopulated pads (WXA:22) are exactly the SIP's pins 2-9 (WXW:294-317). "10-pin socket" = 10 SIP pins. CTS against DTR: as 8c pair 64 (G-011, `RESOLVED`, KNOWLEDGE-GAPS.md:39). |
| 20 | WXA–PP | SILENT | — | WXA:49, 67 · PP:28-29, 67-80 | — | Two different adapters' reset signals (CTS from the WiFi module; DTR from the plug): different objects (as 8c pair 65). |
| 21 | WXW–PP | AGREE | the SIP's "GND, RES, DI, DO" against the plug's header | WXW:182-183, 287-317 · PP:`page-3.png`, 24-26 | — | Pin by pin: SIP pins 10, 9, 8, 7 read GND, RES, DI, DO (WXW table). The plug's pins read in reverse are VSS, RES, TX, RX; the module's DI (RXD) takes the plug's TX and DO (TXD) feeds the plug's RX. Same order, same directions. |

**Count, 14d.** 21 rows = the matrix's 21. AGREE 14 · CONFLICT 5 · SILENT 2 · UNDECIDED 0.
CONFLICT rows: 1, 7, 8, 9, 10 (all NEW-1). SILENT rows: 6, 20. A control: the one conflict this unit holds
names one passage (EBB:118) against every other document that names the SIP, and each other pair of those
documents (EVAL, EBO, EMB, WXA, WXW) agrees, as it must.

---

## Existing entries linked (re-located in `errata-index.txt`, then read at the line)

| Entry | Status, line | Where it touches 14d |
|---|---|---|
| E-085 | `CONFIRMED`, SOURCE-ERRATA.md:2472 | EBB:173-176, EBO:185-188, EMB:160-164 "load and run the program in EEPROM" sits beside the header passages of pairs 1, 7, 8, 12; not re-filed, not a 14d fact. |
| G-011 | `RESOLVED 2026-06-29`, KNOWLEDGE-GAPS.md:39 | pair 19's CTS/DTR reading (as 8c). |

No erratum, gap or F-entry in the three register indexes concerns "34020", the Prop Plug header's glyphs, or the WX
module's pins.

---

## Proposed entries (placeholder IDs; the arbiter allocates)

### NEW-1 — the Edge Module Breadboard guide gives the WX SIP module as "#34020S" once and as "#32420S" once; every other Parallax document that names it says #32420S · proposed `CONFIRMED` · kinds (i) and (ii)

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Edge Module Breadboard (#64020)**, v1.2 01/07/2021 | §3 *Prop Plug Programming Header*, the note after it | *"NOTE: Unplug the Prop Plug If you are using the P2 WX Adapter (#64007) and Parallax ESP8266 WX WiFi Module SIP (#34020S) for wireless programming."* | `sources/edge-module-breadboard/edge-module-breadboard-narrative.txt:117-118` |
| Against (same guide) | same | §13 *I/O Pin Breakout Edge Headers (without 5V output)* | *"…the Parallax P2 WX Adapter (#64007) with the Parallax ESP8266 SIP WiFi module (#32420S) in order to program the Propeller 2 wirelessly."* | `edge-module-breadboard-narrative.txt:217-219` |
| Against | **ESP8266 Wi-Fi Module (#32420)**, v1.0 05/12/2016 | Features | *"DIP (#32420D), or SIP (#32420S)"* · *"32420S (right) - A breadboard-friendly, 5 and 3.3 V compatible 0.1 inch SIP package"* | `sources/parallax-wx-wifi/parallax-wx-wifi-text.txt:10`, `:27` |
| Against | **P2 WX Adapter (#64007)**, v1.0 | Specifications | *"10-pin SIP socket with 0.1" spacing for the Parallax WX WiFi ESP8266 SIP Module (#32420S)"* | `sources/p2-wx-adapter/p2-wx-adapter-text.txt:21` |
| Against | **P2 Edge Breakout Board (#64029)**, v1.0 03/01/2023 | overview, Key Specifications, Add Wireless Programming | *"Parallax WX ESP8266 SIP module (#32420S)"* · *"Parallax WX ESP8266 WiFi Module - SIP (#32420S)"* | `sources/edge-breakout-board/edge-breakout-board-narrative.txt:22`, `:61`, `:111`, `:243` |
| Against | **P2 Edge Mini Breakout Board (#64019)**, v1.1 11/30/2020 | overview, Key Specifications, Add Wireless Programming | *"Parallax WX ESP8266 WiFi Module - SIP (#32420S)"* | `sources/edge-mini-breakout/edge-mini-breakout-text.txt:23`, `:49`, `:85`, `:211` |
| Against | **#64000 Eval Board Rev C guide**, v2.0 29/6/2020 | Features; *Edge header P56-P63* | *"WX WiFi SIP Module (#32420S - not included)"* · product link `…/product/32420s` | `sources/p2-eval-board/p2-eval-board-text.txt:75-76`, `:525-526` |

**OUR FINDING (proposed).** "#34020S" appears once in the formal set (a control grep of the seven captures and of the
three Edge guides finds it only at EBB:118). The same guide writes #32420S three lines of text later (EBB:219), the
module's own guide gives #32420S as the SIP form (WXW:10, :27), and five other documents agree. A transposed digit pair
in a part number is a slip; no document supports #34020S. A reader following EBB:117-118 would look for a part
number that no Parallax document names. Not established: nothing further; the digit order is wrong as written.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: one token in one guide. Erratum.

**Evidence tier:** seven documents read directly (six agree), no bench. · **Reached our KB?** **Never carried:**
`grep -rn -E "34020" deliverables/ai/P2 --include=*.yaml` finds nothing; the served carrier pages give #32420S
(`hardware/edge-breadboard-carrier.yaml:51`, `:148`). No F-NEW.

### F-NEW and GAP-NEW

None. The Breadboard's `△ ▽` against the Breakout/Mini `▽ △` (O-1) resolves from the figures and the body text; it
changes no served line (a grep for the glyphs and for "arrow" in `deliverables/ai/P2/hardware` finds nothing on
these boards).

---

## Observed, not a pair result (for the arbiter; not filed here)

- **O-1 — the programming-header markings.** EBB: `△ ▽ RES VSS` (:104, :363); EBO (:181) and EMB (:150):
  `▽ △ RES VSS`. Each says the marks correspond to the Prop Plug's labelling. Read pin by pin: the Prop Plug's
  figure orders the pins RX, TX, RES, VSS, with RX's arrow pointing into the plug and TX's out. EBB defines its marks
  (△ = P2 TX, P62, to the plug's RX; ▽ = P2 RX, P63, to the plug's TX; EBB:371-379), so its first pin is the plug's
  RX pin, as the plug's first pin is. EBO and EMB define no per-pin meaning. The Mini's photo (`img-000.png`) shows the
  silk, left to right, `VSS RES ▲ ▼`, which read from the far end is `▼ ▲ RES VSS`, EMB's string; its first pin
  (▼, the arrow pointing down toward the plug outline drawn beneath the header) matches the plug's first pin RX with
  the arrow into the plug. A triangle's direction on each board is relative to that board's layout, so the two glyph
  orders are the same pin order drawn on boards oriented differently. I did not read an image of the Breakout's
  header (its `page05_img01.png` shows the power header, not the programming header); EBO's pin meaning is therefore
  read from the identical text of EMB, not seen. Read as AGREE; no entry. If the arbiter wants EBO's silk witnessed,
  the operation is a crop of the Breakout's board-photo or drawing region at the programming header
  (an image operation, arbiter's `image-tools-mcp`).
- **O-2 — the 2 MBaud wireless figure.** EBO:60 and EMB:48-49 state "Wireless programming: (up to 2 MBaud)". No
  document in this unit gives a rate for the WX module or adapter (WXA and WXW carry none). G-010 (KNOWLEDGE-GAPS.md:38,
  `ANSWERED`) records the module's valid serial rates from the 32420 Firmware/API Guide, which is not among the 25
  formal captures and is not read here; if that list tops out below 2 MBaud, the Breakout and Mini's wireless figure is a
  candidate for a later comparison against that guide. Not a pair result.
- **O-3 — for the arbiter on Spin2 v55:92 ("early P2 Edge modules which don't have serial pull-ups").** What each
  board guide in this unit says about a pull-up on P62/P63, with lines: **EVAL** states that P56-P63 are high
  impedance by default and carry no external pull-up resistors by default, and that the user or a breakout board may
  add them (`:737-747`); **EBB** (`:318-324`, `:336`, `:385`), **EBO** (`:365-371`, `:381`) and **EMB**
  (`:291-293`, `:295`) state a pull-up on RESn only and none on P62/P63; **WXA, WXW, PP** state none (the plug's figure
  shows none on P30/P31). So no guide in this unit says a P2 board has, or lacks, serial pull-ups; EVAL says the
  P56-P63 group has none by default. v55's remark is board history none of these guides states.
- **O-4 — EBB's "unplug the Prop Plug" for WX** (EBB:117-118) has no counterpart in EBO or EMB (silent, not a
  side) and EVAL's different instruction (switch off USB RES, EVAL:530-532) is a different board's circuit.
- **O-5 — the "#32420s" / "#32420S" case** in WXA:29, 35 against :21: capitalisation only, not a slip.
