# Topic 8b and 8c — serial loader protocol; reset and download hardware: pair results (task «#503», sub-topics 8b, 8c)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, Splits table: **8b k = 9, 36 pairs**;
**8c k = 12, 66 pairs**; 102 pair rows below.

**Passages.** `sweep-topic-matrix.py --show` takes a topic number only (`--show 8b` exits 1, `int('8b')`), so the
sub-topic hit lines were taken with the sub-topic keyword sets of
`engineering/tools/validation/sweep-topics/formal-set-topics.yaml` (topic 8, subtopics b and c), one `grep -nP` per
capture:

- 8b: `grep -nP "\bProp_(Chk|Clk|Txt|Hex|Ver)\b|(?i:\bloaders?\b|\bserial (load|loading|download|boot|loader|window)\b|\bautobaud|\bdownload(ing|ed)? (a |the )?(program|code|binary|image)s?\b)" <capture>`
- 8c: `grep -nP "\b(RESn|DTR)\b|(?i:\b(P2|Propeller( 2)?|microcontroller|controller|target|chip) reset\b|\breset (button|switch)e?s?\b)" <capture>`

Every capture was then read at its passages and around them. Lines read beyond the hits, and used below, are named as
such in the fact tables (for example the Hardware Manual's Table 6 at `:288-289`, the Silicon Doc's reboot line
`:2864`, Spin2 v55's `DOWNLOAD_BAUD` row `:3355`). The ROM listing was read whole over the loader (`:125-160`,
`:370-470`, `:500-770`), against its audit of record
(`engineering/ingestion/sources/rom-booter/rom-booter-complete-extraction-audit.md`, §3 B18-B27, §6 X15-X26).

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
| WXA | P2 WX Adapter #64007 v1.0 | `p2-wx-adapter/p2-wx-adapter-text.txt` |
| WXW | ESP8266 Wi-Fi Module #32420 v1.0 05/12/2016 | `parallax-wx-wifi/parallax-wx-wifi-text.txt` |
| PP | Prop Plug #32201 Rev E v3.0 2/03/2021 | `propplug-rev-e/propplug-rev-e-text.txt` |
| CSV | P2 Instructions v35 Rev B/C (cited for CMPR only) | `p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` |

**Checks run on the documents' own worked examples** (scratch script, not kept): the five little-endian longs of the
Prop_Hex example sum to `$E6CE9A2C`; `"Prop"` read little-endian is `$706F7250`; `$706F7250 - $E6CE9A2C = $89A0D824`,
appended as `24 D8 A0 89`; the six longs then sum to `$706F7250`; standard Base64 of the 20 bytes is
`+/cj9v37I/YlJoD/H4Bm/fD/n/0` and of the 24 bytes `+/cj9v37I/YlJoD/H4Bm/fD/n/0k2KCJ`; hex-plus-space against Base64 is
3 : 4/3 = 2.25. All equal SD:4921-4959 and HM:1682-1723. `$19D28F8` and `$19D28FB` differ only in `%SS` (00, 11);
with a 20 MHz source they give 148.5 MHz (HM:1649).

---

## 8b — serial loader protocol

### Fact table (what each document states on 8b)

| Fact | SD | V55 | HM | DS | ROM | EVAL | EC | EC32 | WXA |
|---|---|---|---|---|---|---|---|---|---|
| Line format | 8-N-1 into P63, START low, STOP high (`:4821`); a plain terminal works, "no special serial signalling" (`:4968`) | — | 8-N-1 into P63, but **"should be inverted … data bits are high for 0"** (`:1593`, E-030); its own interactive mode: a serial terminal at 8-N-1 (`:1742-1744`) | terminal at 8 data, 1 stop, no parity (`:455-457`) | `wrpin #%00_11111_0,#rx_pin` async receive, A input not inverted (`:512`); `$3E` pattern idle-high, data high = 1 (`:374-375`) | — | — | — | — |
| Baud range | 9,600-2,000,000 (`:4821`); RCFAST "at least 20MHz … to accommodate 2M baud serial loading" (`:2613`) | `DOWNLOAD_BAUD` default `2_000_000` (`:3355`, read beyond the hits); "default 2 Mbaud download" (`:49`) | 9,600-2,000,000 (`:1593`); "9600 baud to 2 Mbaud (recommended)" (`:1744`); fn "2 MBaud serial loading during boot" (`:599`) | "9600 Baud to 2 MBaud (recommended)" (`:457`) | no stated range; autobaud rejects a `>` longer than `limit = $58E4` clocks (`:381-388`, `:426`) — NEW-2 | "USB programming and serial data speed: User selectable up to 3 Mbps" (`:96`, read beyond the hits; see Observed) | "Programming: Serial up to 2 MBaud" (`:84`) | "Programming: serial up to 2 Mbaud" (`:125`) | — |
| Autobaud | every `>` ($3E); send "> " first; `>` not passed to the parser (`:4823`) | — | same (`:1594`) | type "> " (`:459`) | autobaud ISR on `$3E` (`:372-401`); receive ISR re-calibrates on `>` and does not queue it (`:405-423`) | — | — | — | — |
| Loader pins, response | P63 RX, P62 TX (Table 37 `:4789-4790`); reply on P62 at sender's baud; open-drain on a non-0 mask (`:4825`) | P62 "serial transmit pin" (`:92`), DEBUG out on P62 (`:3191`), P63 "serial receive pin" (`:3502`) | Table 6 Host Serial: P63 (in) ← host TX, P62 (out) → host RX (`:288-289`, read beyond the hits); reply on P62 (`:1595`) | host talks "over pins P62 and P63" (`:450-451`) | `rx_pin = 63`, `tx_pin = 62` (`:133-134`); same baud to both (`:395-396`); `if_nz wrpin mtxf,#tx_pin` float on high (`:437`, `:679`) | P62 "PC-USB RXD (P2 TXD)", P63 "PC-USB TXD (P2 RXD)" (`:886`, `:892`) | P62 "Prop-Plug RX (P2 TX)", P63 "Prop-Plug TX (P2 RX)" (`:370-372`) | same (`:483-489`) | header pins 6, 7 of the P56-P63 header → WiFi DI (RXD), DO (TXD) (`:36`, `:65-66`) |
| Active after reset | "Unless preempted by … a pull-up resistor on P60 (SPI_CK) … within 15ms" (`:4827`, E-029) | — | "Unless forbidden by the Boot Pattern or preempted by a program in an SPI memory chip … within 15ms" (`:1596`) | — | not in the listing (audit X18) | — | — | — | — |
| Whitespace | TAB LF CR SP "=" (`:4829-4835`) | — | same (`:1597-1604`) | — | masks: bits 9, 10, 13 and 0, 29 (`:462-463`) | — | — | — | — |
| Commands | four, four 32-bit hex ID values, `?`/`~` (`:4838-4859`) | — | same (`:1605-1621`) | — | "Prop" + `_Txt`/`_Hex`/`_Clk`/`_Chk` (`:550-563`); `~` run, `?` check, else wait (`:649-667`) | — | — | — | — |
| ID, `_`, abort | INA[1:0] unusable (autobaud smart pins); keywords contain `_`; abort on unexpected char (`:4859-4861`) | — | same (`:1624-1628`) | — | P0/P1 time P63 (`:139-140`, `:517-523`); base64 table has no `_` (`:203-212`); `if_nc jmp #get_command` (`:581`, `:677`, `:683`) | — | — | — | — |
| Prop_Chk | CR LF "Prop_Ver" SP VerChr CR LF; Rev B/C "G" (`:4863-4868`) | — | same (`:1632-1635`) | — | `text_ver byte 13,10,"Prop_Ver ",ver,13,10` (`:448`), `ver = "G"` (`:131`) | — | — | — | — |
| Prop_Clk | "." then internal 20 MHz source, config except mode, ~5 ms, mode; sender waits ~10 ms, sends "> " (`:4870-4877`); 148.5 MHz example; `F0` boot clock (`:4882-4900`) | — | same; "≈5 ms", "an additional 10ms" (`:1640-1661`) | — | `zerox x,#24`; `andn y,#%11` + `hubset y`; `waitx ##rc_max/200`; `hubset x`; `jmp #reset_serial` (`:578-597`) | — | — | — | — |
| Load, run | Prop_Hex/Prop_Txt load at `$00000`; low 8 bits; `~` → `COGINIT #0,#0`; `?` → "." or "!" (`:4902-4906`, `:4937`) | — | same (`:1666-1668`, `:1704`) | — | `wfbyte` from `$00000` (`:693`); `coginit #0,#$00000` (`:667`) | — | — | — | — |
| Checksum | LE longs sum to "Prop" `$706F7250`; example `$89A0D824` (`:4928-4933`) | — | same (`:1689-1700`) | — | `csum byte "Prop"` (`:451`); bytes added into long positions (`:626`, `:642`); `xor checksum,csum wz` (`:657`) | — | — | — | — |
| Base64 | alphabet, 2.25x, examples (`:4937-4960`) | — | same (`:1704-1735`) | — | table built `A-Z`, `a-z`, `0-9`, `+`, `/` (`:199-215`) | — | — | — | — |
| Serial windows | 60 s, 100 ms (`:4749-4778`, `:4808-4815`) | — | 60 s, 100 ms (`:274-279`) | 100 ms, 60 s (`:376-378`, `:396-398`, `:420-426`) | `timeout_per = rc_max/10` "100ms", `timeout_cnt = 600` "60s" (`:434-435`, `:750-752`) | same rows (`:637-657`) | same (`:210-224`) | same (`:264-303`) | — |
| Download tooling | — | PNut `-b` "download .bin file and run it" (`:282-284`); flash image "Contains the loader and application code" (`:326`) | — | — | — | — | — | — | drag/drop P2 loader "will accept a P2 program binary file" (`:12`, `:16`, `:50-56`) |

### Pair results, 8b (36)

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | AGREE | P62 TX / P63 RX; 2 Mbaud download inside 9,600-2,000,000 | SD:4789-4790, 4821, 4825 · V55:92, 3191, 3355, 3502 | — | V55's pin lines are DEBUG statements on the same host link; `DOWNLOAD_BAUD` (V55:3355) is read beyond the hits. |
| 2 | SD–HM | CONFLICT | (a) data-bit polarity; (b) the P60 clause in the 15 ms sentence | (a) SD:4821, 4968 · HM:1593 · (b) SD:4827 · HM:1596 | E-030 (`CONFIRMED`, SOURCE-ERRATA.md:1090); E-029 (`CONFIRMED`, :1051) | Agree on every other protocol fact (whitespace, commands, ID, Prop_Chk, Prop_Clk steps and examples, load, checksum, Base64, windows, pins). (b) is E-029's own row (it cites HM `:1595`, the old capture; now `:1596`). HM:1701 says "start each **Base64** data line" inside its Prop_Hex section where SD:4935 says "hex data line": wording, same advice (Observed). |
| 3 | SD–DS | AGREE | windows; baud range; P62/P63; "> " | SD:4749-4778, 4821 · DS:376-378, 396-398, 420-426, 450-451, 457, 459 | — | DS's "9600 Baud to 2 MBaud (recommended)" is for a terminal in interactive mode: same range, different purpose. |
| 4 | SD–ROM | CONFLICT | (a) the P60 clause; (b) the baud floor after Prop_Clk | (a) SD:4827 · ROM:318-334 · (b) SD:4821, 4877, 4882-4891 · ROM:381-388, 426, 597, 525 | E-029 (`CONFIRMED`, :1051); NEW-2 | Agree on all the rest (audit X16-X26 re-read): `>` handling (ROM:405-423), open-drain (ROM:679), whitespace masks (ROM:462-463), commands (ROM:550-563), Prop_Chk "G" (ROM:131, 448), Prop_Clk steps (ROM:578-597; 5 ms = `rc_max/200`), checksum (ROM:451, 657), `COGINIT #0,#0` (ROM:667), 100 ms / 60 s (ROM:434-435). SD's "If 100ms elapsed and no command begun" (SD:4808) is `cmd_on`, set when a keyword matches (ROM:672, 750-752). |
| 5 | SD–EVAL | AGREE | windows; P62/P63 | SD:4749-4778, 4789-4790 · EVAL:637-657, 886, 892 | — | EVAL's 3 Mbps (EVAL:96) is its USB interface's rate; see Observed. |
| 6 | SD–EC | AGREE | windows; P62/P63; 2 MBaud | SD:4749-4778, 4789-4790, 4821 · EC:84, 210-224, 370-372 | — | |
| 7 | SD–EC32 | AGREE | as 6 | SD:4749-4778, 4821 · EC32:125, 264-303, 483-489 | — | |
| 8 | SD–WXA | AGREE | P62/P63 | SD:4789-4790 · WXA:36, 65-66 | — | Thin: WXA's wiring puts P62 on the WiFi RXD and P63 on its TXD. |
| 9 | V55–HM | AGREE | P62/P63; 2 Mbaud inside 9,600-2,000,000 | V55:92, 3191, 3355 · HM:288-289, 1593, 1595 | — | |
| 10 | V55–DS | AGREE | P62/P63; 2 Mbaud | V55:3191, 3355 · DS:450-451, 457 | — | |
| 11 | V55–ROM | AGREE | P62/P63 | V55:92, 3502 · ROM:133-134 | — | The ROM states no baud ceiling, so V55's 2 Mbaud default meets nothing. |
| 12 | V55–EVAL | AGREE | P62/P63 | V55:92, 3502 · EVAL:886, 892 | — | |
| 13 | V55–EC | AGREE | P62/P63; 2 Mbaud | V55:3355 · EC:84, 370-372 | — | V55:92's "early P2 Edge modules which don't have serial pull-ups" is board history EC v3.0 does not state; not compared. |
| 14 | V55–EC32 | AGREE | P62/P63; 2 Mbaud | V55:3355 · EC32:125, 483-489 | — | |
| 15 | V55–WXA | AGREE | P62/P63; a compiled P2 binary is the download unit | V55:92, 282-284 · WXA:12, 16, 65-66 | — | Thin. |
| 16 | HM–DS | CONFLICT | data-bit polarity | HM:1593 · DS:455-457 | E-030 (`CONFIRMED`, :1090) | DS tells the reader to use an ordinary serial terminal at 8-N-1 to reach the loader, which sends non-inverted data; the same kind of side as E-030's SD:4968 row. Proposed as a further Against side, with HM's own `:1742-1744` (Additions). Agree on windows, baud range (HM:1744 = DS:457), P62/P63, "> ". |
| 17 | HM–ROM | CONFLICT | (a) data-bit polarity; (b) the baud floor after Prop_Clk | (a) HM:1593 · ROM:512, 374-375 · (b) HM:1593, 1646, 1649-1653 · ROM:381-388, 426, 597 | E-030 (`CONFIRMED`, :1090); NEW-2 | Agree on all the rest (as pair 4). HM:1596 has no P60 clause and agrees with the ROM there. |
| 18 | HM–EVAL | AGREE | windows; P62/P63 | HM:274-279, 288-289 · EVAL:637-657, 886, 892 | — | |
| 19 | HM–EC | AGREE | windows; P62/P63; 2 MBaud | HM:274-279, 288-289, 1593 · EC:84, 210-224, 370-372 | — | |
| 20 | HM–EC32 | AGREE | as 19 | HM:274-279, 288-289, 1593 · EC32:125, 264-303, 483-489 | — | |
| 21 | HM–WXA | AGREE | P62/P63 | HM:288-289 · WXA:65-66 | — | |
| 22 | DS–ROM | AGREE | 100 ms then flash, 60 s; P62/P63; "> " | DS:376-378, 450-451, 459 · ROM:434-435, 750-752, 133-134, 372-401 | — | DS's 9,600 floor is for the RC clock at reset (interactive mode), where the ROM's floor is 9,228 baud at `rc_max` (NEW-2): no conflict there. |
| 23 | DS–EVAL | AGREE | windows; P62/P63 | DS:376-378, 450-451 · EVAL:637-657, 886, 892 | — | |
| 24 | DS–EC | AGREE | windows; P62/P63; 2 MBaud | DS:376-378, 451, 457 · EC:84, 210-224, 370-372 | — | |
| 25 | DS–EC32 | AGREE | as 24 | DS:376-378, 451, 457 · EC32:125, 264-303, 483-489 | — | |
| 26 | DS–WXA | AGREE | P62/P63 | DS:450-451 · WXA:65-66 | — | Thin. |
| 27 | ROM–EVAL | AGREE | 100 ms, 60 s; P62/P63 | ROM:133-134, 434-435 · EVAL:637-657, 886, 892 | — | The windows are lengths at `rc_max` (G-040). |
| 28 | ROM–EC | AGREE | as 27 | ROM:133-134, 434-435 · EC:210-224, 370-372 | — | |
| 29 | ROM–EC32 | AGREE | as 27 | ROM:133-134, 434-435 · EC32:264-303, 483-489 | — | |
| 30 | ROM–WXA | AGREE | P62/P63 | ROM:133-134 · WXA:65-66 | — | |
| 31 | EVAL–EC | AGREE | window rows (same text); P62/P63 | EVAL:637-657, 886, 892 · EC:210-224, 370-372 | — | EVAL's 3 Mbps (its on-board FTDI) and EC's 2 MBaud (via a Prop Plug) describe different interfaces. |
| 32 | EVAL–EC32 | AGREE | as 31 | EVAL:637-657, 886, 892 · EC32:264-303, 483-489 | — | |
| 33 | EVAL–WXA | AGREE | P62/P63; P56-P63 header for WX programming | EVAL:121-122, 524-527, 886, 892 · WXA:11, 36, 65-66 | — | |
| 34 | EC–EC32 | AGREE | windows; P62/P63; 2 MBaud | EC:84, 210-224, 370-372 · EC32:125, 264-303, 483-489 | — | |
| 35 | EC–WXA | AGREE | P62/P63 | EC:370-372 · WXA:65-66 | — | |
| 36 | EC32–WXA | AGREE | P62/P63 | EC32:483-489 · WXA:65-66 | — | |

**Count, 8b.** 36 rows = the matrix's 36. AGREE 32 · CONFLICT 4 · SILENT 0 · UNDECIDED 0.
CONFLICT rows: 2, 4, 16, 17.

---

## 8c — reset and download hardware on boards

**Shared-fact rule used here.** Two documents share a fact when both state something about the same object: the
P2's RESn and what a reset does (chip behaviour), the P62/P63 download lines, the P2's programming rate, the Prop
Plug, the WX adapter, the WX module, or one board's own circuit. Two different boards' circuits (the Eval Board's
brown-out against an Edge module's) are different objects and are not compared; two different adapters' reset
signals (the Prop Plug's DTR against the WX adapter's CTS) likewise.

### Fact table (what each document states on 8c)

| Fact | SD | HM | DS | EVAL | EC | EC32 | EBB | EBO | EMB | WXA | WXW | PP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RESn polarity and effect | active low; low: cogs disabled, pins floating (`:240`) | same (`:248`); powered shutdown while low (`:300-301`) | same (`:308-309`); held low: "dormant, low-power state" (`:362-363`) | RES "active low … Momentarily set this pin low to reset" (`:522-523`); "P2 will reset wnen RESn driven low" (`:904`) | same as SD (`:383`); "Reset input, active low" (`:416`) | same (`:534`, `:602`) | same (`:214-216`, `:340`, `:434`) | (`:239-241`, `:381`, `:451`) | (`:205-207`, `:295`, `:324`) | RES ↔ "Target board reset signal for Propeller microprocessor" (`:67`) | — | — |
| Restart after release | 3 ms (`:240`) | 3 ms; then cog 0 loaded within 2 ms (`:248`, `:264`); boot again on low-to-high (`:305`) | 3 ms (`:309`); "Within 5 ms … Bootloader into cog 0" (`:436`) | — | 3 ms (`:384`) | 3 ms (`:535`) | 3 ms (`:341`) | — | — | — | — | — |
| RESn pull-up | — | "Connect to a resistor to pull up to 3.3 V" (`:248`) | same (`:310`); "typically 10 KΩ" (`:335`); "must always be pulled high" (`:365`) | "MUST be pulled up, typically with 10K" (`:904`) | "Internally pulled up to 3.3V with 10K" (`:381`) | same (`:530`) | same (`:336`, `:385`) | same (`:381`) | same (`:295`) | — | — | — |
| Reset button / switch | — | "Press and release the … Reset button" (`:1745`) | drives RESN to ground; optional (`:319`, `:358-366`); press and release (`:458`) | hold: in reset; release: reset and run (`:550-554`) | — | — | hold: in reset; release (`:173-176`) | same (`:185-188`) | same (`:160-164`) | — | — | — |
| What a reset runs | SPI loader for flash or SD; serial loader (`:191-192`) | boot pattern: serial, SPI flash, SD (`:263-268`) | flash, microSD, serial (`:319-320`, `:376-378`, `:434-438`) | "execute the selected Propeller 2 boot sequence" (`:553-554`, `:621-624`) | "will always proceed according to the boot mode selection table" (`:197-200`); 16 MB SPI flash boot device (`:55`, `:77`, `:176-179`) | same (`:230-232`) | **"load and run the program in EEPROM"** (`:175-176`) — NEW-1 | **same** (`:187-188`) | **same** (`:163-164`) | — | — | — |
| Reboot paths | `HUBSET ##$1000_0000` "internal reset pulse" (`:2862-2864`, read beyond the hits) | RESn low pulse or **`HUBSET #$1000_0000`**; internal reset not visible on RESn (`:310`, E-074) | RESn low pulse or `HUBSET ##$1000_0000`; same (`:1378-1380`) | — | — | — | — | — | — | — | — | — |
| Host reset line | — | — | — | USB "DTR" to RESn through the USB RES switch; toggling DTR resets (`:111-112`, `:605-614`) | — | — | Prop Plug pulses RES low "approx. 20uS" (`:386-387`) | — | — | reset dropdown "CTS" ("might be DTR by default") (`:49`); RES ↔ CTS, ESP IO13 (`:67`) | /CTS IO13 "User configurable" (`:306`); DTR IO12, DIP pin 18 only, "Toggle's microcontroller reset line in WX carrier board" (`:326-327`) | pulse on DTR low-to-high, 15-25 µs (`:28-29`); ~20 µs (`:45`); DTR default, RTS or none optional (`:69-80`) |
| RES on the P56-P63 header (WX) | — | — | — | (`:115-116`, `:521-532`); switch off USB RES for wireless (`:530-532`) | — | — | (`:213-219`); unplug the Prop Plug for WX (`:117-118`) | (`:19-22`, `:238-244`) | (`:21-23`, `:204-211`) | plug into the header with the RES logo (`:11`, `:15`, `:28`, `:36`, `:52`) | — | — |
| Prop Plug as the programmer | — | — | "serial interface, such as the Parallax PropPlug #32201" (`:336`) | — | "Compatible with the Parallax Prop-Plug #32201" (`:66`) | (`:94`) | header △ ▽ RES VSS (`:58`, `:101-110`, `:361-387`) | ▽ △ RES VSS (`:40`, `:178-184`) | ▽ △ RES VSS (`:36`, `:146-156`) | — | "GND, RES, DI, DO … compatible with the Parallax Prop Plug" (`:182-183`) | USB-serial adapter for in-system programming; RES output on the four-way header (`:14-15`, `:24-26`, `:70`) |
| Download lines P62/P63 | Table 37 (`:4789-4790`, read beyond the hits) | Table 6 (`:288-289`, read beyond the hits) | (`:450-451`) | (`:886`, `:892`) | (`:370-372`) | (`:483-489`) | (`:318-324`, `:371-379`) | (`:365-371`) | (`:291-293`) | header pins 6, 7 (`:65-66`) | — | — |
| Programming rate | 9,600-2,000,000 (`:4821`) | same (`:1593`) | terminal 9600-2 MBaud (`:457`) | "up to 3 Mbps" (`:96`) | "up to 2 MBaud" (`:84`) | (`:125`) | (`:67`) | USB and wireless up to 2 MBaud (`:59-60`) | same (`:46-49`) | — | — | adapter: "up to 3 M baud", "300 baud to 3 Mbps" (`:21-22`, `:44`) |
| WX module's own reset | — | — | — | — | — | — | — | — | — | header pin 0 → WiFi RES (`:62`) | /RES, EN, active low (`:317`) | — |

Board-only facts read and not compared (each is one board's circuit): EVAL's brown-out on RESn via the 1.8 V
regulator's PG (`:65`, `:108-110`) and its reset button power-cycling flash and microSD (`:74`, `:551-552`); EC's and
EC32's brown-out "keep the P2 in reset while VDD is below approximately 1.5V" (EC:121-122, EC32:163).

### Pair results, 8c (66)

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–HM | CONFLICT | reboot instruction's operand form | SD:2864 · HM:310 | E-074 (`CONFIRMED`, SOURCE-ERRATA.md:2142) | Agree on RESn polarity, effect and 3 ms (SD:240 · HM:248, 264), on what a reset runs (SD:191-192 · HM:263-268), on P62/P63 (SD:4789-4790 · HM:288-289, chip-side and host-side views of one wiring). |
| 2 | SD–DS | AGREE | RESn; 3 ms; reboot `##`; what a reset runs; P62/P63 | SD:240, 2864, 191-192 · DS:308-309, 1378-1380, 319-320, 450-451 | — | DS adds the 10 kΩ pull-up (DS:335): SD silent. |
| 3 | SD–EVAL | AGREE | RESn; what a reset runs; P62/P63 | SD:240, 191-192, 4789-4790 · EVAL:522-523, 904, 553-554, 886, 892 | — | |
| 4 | SD–EC | AGREE | RESn (same sentence); 3 ms; what a reset runs; P62/P63; 2 MBaud | SD:240, 191-192, 4821 · EC:383-384, 197-200, 370-372, 84 | — | |
| 5 | SD–EC32 | AGREE | as 4 | SD:240, 191-192, 4821 · EC32:534-535, 230-232, 483-489, 125 | — | |
| 6 | SD–EBB | CONFLICT | what a reset runs | SD:191-192 · EBB:175-176 | NEW-1 | Agree on RESn and 3 ms (EBB:340-341, SD:240 near word for word), P62/P63, 2 MBaud. |
| 7 | SD–EBO | CONFLICT | what a reset runs | SD:191-192 · EBO:187-188 | NEW-1 | Agree on RESn, P62/P63, 2 MBaud. |
| 8 | SD–EMB | CONFLICT | what a reset runs | SD:191-192 · EMB:163-164 | NEW-1 | Agree on RESn, P62/P63, 2 MBaud. |
| 9 | SD–WXA | AGREE | P62/P63 | SD:4789-4790 · WXA:65-66 | — | WXA:67 names the Propeller reset without a polarity: nothing to compare. |
| 10 | SD–WXW | SILENT | — | SD:240 · WXW:306, 317, 326 | — | WXW states the module's pins and a P1-era carrier board's reset line; nothing about the P2 (G-011). |
| 11 | SD–PP | SILENT | — | SD:240 · PP:28-29, 45 | — | PP states its own pulse and baud (for "the Propeller 1 and BASIC Stamp", PP:21-22); no P2 fact. |
| 12 | HM–DS | CONFLICT | reboot instruction's operand form | HM:310 · DS:1378-1379 | E-074 (`CONFIRMED`, :2142) | Agree on RESn (HM:248 = DS:308-310), the reset button (HM:1745 = DS:458), what a reset runs, P62/P63, the terminal rate (HM:1744 = DS:457). DS's "Within 5 ms … Bootloader into cog 0" (DS:436) and HM's 3 ms + 2 ms (HM:264): different precision, AGREE. |
| 13 | HM–EVAL | AGREE | RESn and pull-up; reset button; what a reset runs; P62/P63 | HM:248, 1745, 263-268, 288-289 · EVAL:904, 550-554, 621-624, 886, 892 | — | |
| 14 | HM–EC | AGREE | RESn, 3 ms, pull-up; what a reset runs; P62/P63; 2 MBaud | HM:248, 263-268, 288-289, 1593 · EC:381-384, 197-200, 370-372, 84 | — | |
| 15 | HM–EC32 | AGREE | as 14 | HM:248, 263-268, 288-289, 1593 · EC32:530-535, 230-232, 483-489, 125 | — | |
| 16 | HM–EBB | CONFLICT | what a reset runs | HM:263-268 · EBB:175-176 | NEW-1 | Agree on RESn and 3 ms, the button (hold = in reset), P62/P63. |
| 17 | HM–EBO | CONFLICT | what a reset runs | HM:263-268 · EBO:187-188 | NEW-1 | |
| 18 | HM–EMB | CONFLICT | what a reset runs | HM:263-268 · EMB:163-164 | NEW-1 | |
| 19 | HM–WXA | AGREE | P62/P63 | HM:288-289 · WXA:65-66 | — | |
| 20 | HM–WXW | SILENT | — | | — | As 10. |
| 21 | HM–PP | SILENT | — | | — | HM never names the Prop Plug or a host reset line. |
| 22 | DS–EVAL | AGREE | RESn, 10 kΩ pull-up; reset switch (held low = stays in reset); what a reset runs; P62/P63 | DS:308-310, 335, 358-366, 434-438, 450-451 · EVAL:904, 550-554, 621-624, 886, 892 | — | DS's terminal 9600-2 MBaud and EVAL's 3 Mbps: see Observed. |
| 23 | DS–EC | AGREE | RESn, 10 kΩ; Prop Plug as the programmer; what a reset runs; P62/P63; 2 MBaud | DS:308-310, 335, 336, 451, 457 · EC:381-384, 66, 197-200, 370-372, 84 | — | DS's external 10 kΩ and EC's on-module 10K: the same value, EC states where it sits. |
| 24 | DS–EC32 | AGREE | as 23 | DS:308-310, 335, 336, 451, 457 · EC32:530-535, 94, 230-232, 483-489, 125 | — | |
| 25 | DS–EBB | CONFLICT | what a reset runs | DS:319-320, 376-378, 434-438 · EBB:175-176 | NEW-1 | Agree on RESn, 10 kΩ, the button, the Prop Plug, P62/P63. |
| 26 | DS–EBO | CONFLICT | what a reset runs | DS:319-320, 376-378, 434-438 · EBO:187-188 | NEW-1 | |
| 27 | DS–EMB | CONFLICT | what a reset runs | DS:319-320, 376-378, 434-438 · EMB:163-164 | NEW-1 | |
| 28 | DS–WXA | AGREE | P62/P63 | DS:450-451 · WXA:65-66 | — | |
| 29 | DS–WXW | SILENT | — | | — | WXW's "compatible with the Parallax Prop Plug" is about the module's own header, not the P2's programming interface. |
| 30 | DS–PP | AGREE | the Prop Plug is the P2's programming interface | DS:336 · PP:14-15, 24-26 | — | |
| 31 | EVAL–EC | AGREE | RESn pull-up 10K; what a reset runs (same sentence); P62/P63 | EVAL:904, 621-624, 886, 892 · EC:381, 197-200, 370-372 | — | EVAL "MUST be pulled up, typically with 10K" and EC "Internally pulled up … 10K": same value. Brown-out lines are each board's own (not compared). |
| 32 | EVAL–EC32 | AGREE | as 31 | EVAL:904, 621-624, 886, 892 · EC32:530, 230-232, 483-489 | — | |
| 33 | EVAL–EBB | CONFLICT | what a reset runs | EVAL:553-554 · EBB:175-176 | NEW-1 | The two buttons are described in the same words up to the last clause: EVAL "Press and release to reset and execute the selected Propeller 2 boot sequence", EBB "Press and release to reset, load and run the program in EEPROM". Agree on hold = in reset, the RES pin on the P56-P63 header (EVAL:521-527 · EBB:213-219), P62/P63. |
| 34 | EVAL–EBO | CONFLICT | what a reset runs | EVAL:553-554 · EBO:187-188 | NEW-1 | As 33. |
| 35 | EVAL–EMB | CONFLICT | what a reset runs | EVAL:553-554 · EMB:163-164 | NEW-1 | As 33. |
| 36 | EVAL–WXA | AGREE | RES on the P56-P63 header for WX programming; P62/P63 | EVAL:115-116, 521-532, 886, 892 · WXA:11, 28, 36, 65-67 | — | EVAL's tip to switch off USB RES for wireless (EVAL:530-532) fits WXA driving RES. |
| 37 | EVAL–WXW | SILENT | — | EVAL:75 · WXW:306, 326 | — | EVAL names the SIP module (#32420S) but no SIP pin; WXW gives no P2 fact. |
| 38 | EVAL–PP | SILENT | — | EVAL:606-608 · PP:28-29 | — | Both use a DTR-driven reset, on different devices (EVAL's on-board FTDI; the Prop Plug): different objects under the rule above. |
| 39 | EC–EC32 | AGREE | RESn, 3 ms, 10K; what a reset runs; Prop Plug; P62/P63; 2 MBaud | EC:381-384, 197-200, 66, 370-372, 84 · EC32:530-535, 230-232, 94, 483-489, 125 | — | Same text. |
| 40 | EC–EBB | CONFLICT | what a reset runs on the P2 Edge Module | EC:55, 77, 176-179, 197-200 · EBB:175-176 | NEW-1 | EC is the guide of the module EBB's button resets (EBB:174, "running on the P2 Edge Module"); its memory is SPI flash. Agree on RESn (EBB:336-341 = EC:381-384), Prop Plug, P62/P63, 2 MBaud. |
| 41 | EC–EBO | CONFLICT | as 40 | EC:55, 77, 176-179, 197-200 · EBO:187-188 | NEW-1 | |
| 42 | EC–EMB | CONFLICT | as 40 | EC:55, 77, 176-179, 197-200 · EMB:163-164 | NEW-1 | |
| 43 | EC–WXA | AGREE | P62/P63 | EC:370-372 · WXA:65-66 | — | |
| 44 | EC–WXW | SILENT | — | | — | |
| 45 | EC–PP | AGREE | the Prop Plug programs the module; its RX takes P2 TX | EC:66, 370-372 · PP:14-15, 42-43 | — | Thin. |
| 46 | EC32–EBB | CONFLICT | what a reset runs | EC32:230-232 · EBB:175-176 | NEW-1 | EBB names #P2-EC as the module it takes (EBB:66); EC32's boot statement is a chip behaviour and stands against EBB's. |
| 47 | EC32–EBO | CONFLICT | what a reset runs | EC32:230-232 · EBO:187-188 | NEW-1 | |
| 48 | EC32–EMB | CONFLICT | what a reset runs | EC32:230-232 · EMB:163-164 | NEW-1 | |
| 49 | EC32–WXA | AGREE | P62/P63 | EC32:483-489 · WXA:65-66 | — | |
| 50 | EC32–WXW | SILENT | — | | — | |
| 51 | EC32–PP | AGREE | as 45 | EC32:94, 483-489 · PP:14-15, 42-43 | — | Thin. |
| 52 | EBB–EBO | AGREE | RESn; button; what a reset runs (the same EEPROM sentence); Prop Plug header RES; RES on P56-P63; P62/P63; 2 MBaud | EBB:173-176, 213-219, 336-341, 318-324, 67 · EBO:185-188, 238-244, 381, 365-371, 59-60 | — | They agree with each other on the sentence NEW-1 files. The header markings differ (EBB "△ ▽ RES VSS", EBB:104, 363; EBO "▽ △ RES VSS", EBO:181): a header pin-order fact, topic 14d, not compared here (Observed). |
| 53 | EBB–EMB | AGREE | as 52 | EBB:173-176, 213-219, 336-341, 318-324, 67 · EMB:160-164, 204-211, 295, 291-293, 46-49 | — | Same header-marking note (EMB:150). |
| 54 | EBB–WXA | AGREE | RES on P56-P63 for WX; P62/P63 | EBB:117-118, 213-219, 373-379 · WXA:11, 28, 36, 65-67 | — | |
| 55 | EBB–WXW | SILENT | — | | — | EBB:118 names the WX module "#34020S" (EBB:219 "#32420S"): a part-number slip, routed (Observed). |
| 56 | EBB–PP | AGREE | the Prop Plug's reset pulse | EBB:386-387 · PP:28-29, 45 | — | "approx. 20uS" against "typically 15–25 µs" / "~20 µs": same figure. EBB's "and enter programming mode" is loose: a reset re-runs the boot ROM, whose serial window depends on the boot pattern (Observed). |
| 57 | EBO–EMB | AGREE | as 52 | EBO:185-188, 238-244, 381, 365-371, 59-60 · EMB:160-164, 204-211, 295, 291-293, 46-49 | — | Same header markings (EBO:181 = EMB:150). |
| 58 | EBO–WXA | AGREE | RES on P56-P63 for WX; P62/P63 | EBO:19-22, 238-244, 365-371 · WXA:11, 28, 36, 65-67 | — | |
| 59 | EBO–WXW | SILENT | — | | — | |
| 60 | EBO–PP | AGREE | Prop Plug header with RES | EBO:178-184 · PP:24-26, 43, 70 | — | EBO's "up to 2 MBaud; requires Prop Plug" and PP's "up to 3 M baud": the board's P2 programming rate against the adapter's own capability, not one fact. |
| 61 | EMB–WXA | AGREE | RES on P56-P63 for WX; P62/P63 | EMB:21-23, 204-211, 291-293 · WXA:11, 28, 36, 65-67 | — | |
| 62 | EMB–WXW | SILENT | — | | — | |
| 63 | EMB–PP | AGREE | as 60 | EMB:146-156 · PP:24-26, 43, 70 | — | |
| 64 | WXA–WXW | AGREE | the SIP pin that resets the target; the module's own reset | WXA:49, 62, 67 · WXW:306, 317, 326-327 | — | WXA's target reset is CTS (ESP IO13), WXW's /CTS is IO13 "User configurable"; WXW's DTR (IO12) exists on the DIP only (no SIP pin), which fits WXA's "might be DTR by default" needing a change to CTS. G-011 (RESOLVED) holds the same reading. |
| 65 | WXA–PP | SILENT | — | | — | Different adapters' reset signals (rule above). |
| 66 | WXW–PP | AGREE | the WX module's four-pin header matches the Prop Plug's | WXW:182-183 · PP:24-26, 70 | — | Thin. |

**Count, 8c.** 66 rows = the matrix's 66. AGREE 33 · CONFLICT 20 · SILENT 13 · UNDECIDED 0.
CONFLICT rows: 1, 6, 7, 8, 12, 16, 17, 18, 25, 26, 27, 33, 34, 35, 40, 41, 42, 46, 47, 48.
SILENT rows: 10, 11, 20, 21, 29, 37, 38, 44, 50, 55, 59, 62, 65.

**Total.** 102 rows = 36 + 66. AGREE 65 · CONFLICT 24 · SILENT 13 · UNDECIDED 0.

---

## Existing E-rows linked (re-located by `grep -n "^## E-"` on SOURCE-ERRATA.md, 2026-11-27)

| Entry | Status, line | Pairs | Note |
|---|---|---|---|
| E-029 | `CONFIRMED`, :1051 | 8b pairs 2, 4 | Its `:4827` row (the P60 clause) is in 8b's passages; its HM row cites `p2-hardware-manual-text.txt:1595`, now `:1596` in the 2026-11-27 capture (the ROM audit's §7 records the same move). The dispatch's ":877" is the sprint-start line. |
| E-030 | `CONFIRMED`, :1090 | 8b pairs 2, 16, 17 | Further sides proposed below. |
| E-074 | `CONFIRMED`, :2142 | 8c pairs 1, 12 | HM:310 is the RESn passage itself; SD:2864 and DS:1378-1379 are its Against rows. |

Context only, not set against any pair: E-073 (`CONFIRMED`, :2121), whose `HUBSET #$F0` loader note appears
identically at SD:4879 and HM:1647 (SD and HM agree with each other there); E-040 and E-014 (8a's: the boot-pattern
cells, which the window rows here share but which this record compares only for their 100 ms / 60 s).

---

## Proposed entries (placeholder IDs; the arbiter allocates)

### NEW-1 — three Edge carrier-board guides say that pressing and releasing the reset button will "load and run the program in EEPROM"; the P2 boots from SPI flash, a microSD card or serial, and no P2 document names an EEPROM · proposed `CONFIRMED` · kind (ii)

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Edge Module Breadboard (#64020)**, v1.2 01/07/2021 | §9 *Reset Button* | *"Use this button to restart the Propeller 2 microcontroller's program running on the P2 Edge Module. Press and hold to keep the microcontroller in reset. Press and release to reset, load and run the program in EEPROM."* | `sources/edge-module-breadboard/edge-module-breadboard-narrative.txt:173-176` |
| The claim | **P2 Edge Breakout Board (#64029)**, v1.0 03/01/2023 | §4 *Reset Button* | same sentence, *"…load and run the program in EEPROM."* | `sources/edge-breakout-board/edge-breakout-board-narrative.txt:185-188` |
| The claim | **P2 Edge Mini Breakout Board (#64019)**, v1.1 11/30/2020 | §4 *Reset Button* | same sentence | `sources/edge-mini-breakout/edge-mini-breakout-text.txt:160-164` |
| Against | **Propeller 2 Hardware Manual**, 2022-11-01 | Operation, *Boot Up* | *"Upon any power-up, reset (RESn) pin low-to-high, or software reset event: … The Bootloader executes, checks the Boot Pattern on pins P59-P61, and performs the prescribed boot process which may include: interacting with, or receiving a Propeller application from, a host (ex: PC) over serial, fast booting from a connected SPI-based flash chip, or booting from a connected SD card."* | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:263-268` |
| Against | **P2 Datasheet**, 2022/11/01 | *Minimal Connections*; *SPI Flash Boot Memory*; *Operation* | *"…may optionally include an external crystal, reset switch, SPI Flash and/or microSD memory."* · *"When the Propeller 2 starts up (or is reset) with this circuit, there will be a serial programming window of 100 ms, then automatic boot from SPI flash."* · *"…loads (boots) an application from a connected flash chip or SD card."* | `sources/p2-datasheet/p2-datasheet-text.txt:319-320`, `:376-378`, `:437-438` |
| Against | **Propeller 2 Documentation**, v35 | Features, boot ROM | *"SPI loader for automatic startup from 8-pin flash or SD card"* · *"Serial loader for startup from host"* | `sources/silicon-doc/silicon-doc-text.txt:191-192` |
| Against (the module the button resets) | **P2 Edge Module (#P2-EC)**, v3.0 6/3/2022 | Features; Key Specifications; §5 *Flash Memory*; Boot Mode Selection | *"16 MB SPI Flash memory and microSD card socket"* · *"Non-volatile Memory: 16 MB (128 Mb) SPI Flash"* · *"The flash memory can be used to store user code or data, and is selectable as the prefered Boot device"* · *"Upon startup or after reset, the Propeller 2 will always proceed according to the boot mode selection table"* | `sources/edge-standard-module/edge-standard-module-text.txt:55`, `:77`, `:178-179`, `:197` |
| Against (the code that runs) | **ROM Booter** v33_01j | the SPI load | the SPI read `$03` with address 0, `$400` bytes into hub (audit B12) | `sources/rom-booter/rom_booter_v33_01j.lst:267-274` |
| Context (same wording, other board) | **#64000 Eval Board Rev C guide**, v2.0 | §13 *Reset Button* | *"Press and hold to keep the microcontroller in reset. Press and release to reset and execute the selected Propeller 2 boot sequence"* | `sources/p2-eval-board/p2-eval-board-text.txt:552-554` |

**OUR FINDING (proposed).** After a reset the P2 runs its ROM booter, which follows the boot pattern: serial window,
SPI flash, or microSD card. The P2 Edge Module, which all three carriers hold, carries SPI flash. "The program in
EEPROM" names a boot memory the P2 does not use; the Eval Board guide's button sentence, otherwise word for word the
same, ends with "execute the selected Propeller 2 boot sequence". A control grep of the twelve 8c captures for
`EEPROM` (case-insensitive) finds exactly these three lines and nothing in any chip document or other board guide.
Not established: nothing further; the sentence is wrong as written.

**Would it disappear if Parallax fixed the document tomorrow?** Yes, in each of the three guides. Erratum.

**Evidence tier:** three board guides against three chip documents, the module's own guide and the ROM listing, read
directly; no bench. · **Reached our KB?** **Never carried:** `grep -rln -i "EEPROM" deliverables/ai/P2 --include=*.yaml`
finds three unrelated files (two Spin2 application patterns, one OBEX object); the carrier pages serve only
`reset: "on-board reset button"` (`hardware/edge-standard-breakout.yaml:49`, `hardware/edge-mini-breakout.yaml:55`).
No F-NEW.

### NEW-2 — the Silicon Doc and the Hardware Manual give the serial loader's range as 9,600 to 2,000,000 baud and tell the sender to re-autobaud after `Prop_Clk`; the ROM's autobaud rejects a `>` longer than `$58E4` clocks, so at a faster clock set by `Prop_Clk` the slowest usable rate rises (about 45,700 baud at the documents' own 148.5 MHz example) · proposed `CONFIRMED` (from the listing) · kind (iii)

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 | SERIAL LOADING PROTOCOL, first paragraph | *"The built-in serial loader allows Propeller 2 chips to be loaded via 8-N-1 asynchronous serial into P63, where START=low and STOP=high, at any rate the sender uses, between 9,600 baud and 2,000,000 baud."* | `sources/silicon-doc/silicon-doc-text.txt:4821` |
| The claim | same | *Prop_Clk*, note; *PLL Example* | *"NOTE: After the command is sent, the sender should wait an ~10ms, then send "> " ($3E, $20) auto-baud sequence to adjust for the new clock configuration."* · `Sender: "> Prop_Clk 0 0 0 0 19D28FB"+CR` | `silicon-doc-text.txt:4877`, `:4882-4891` |
| The claim | **Propeller 2 Hardware Manual**, 2022-11-01 | *Download Propeller Application*; *Prop_Clk* | *"…8 data bits, no parity, 1 stop bit,  9,600 to 2,000,000 baud."* · *"NOTE: After issuing the command, the sender should wait an additional 10ms, then send the "> " ($3E, $20) auto-baud sequence to adjust for the new clock configuration."* · *"Example: Set PLL to 148.5 MHz"* | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:1593`, `:1646`, `:1649-1653` |
| Against (the code that runs) | **ROM Booter** v33_01j | autobaud ISR and its constants | `rdpin a0,#rx_tne '2 get fall-to-fall time (7x if $3E)` · `cmpr a0,limit wc '2 make sure both measurements are within limit` · `if_nc cmpr a1,limit wc` · … · `if_c reti1 '2/4 if not $3E, exit` · `limit long $58E4 'count limit ($58E4 = 1.3889, keeps SCAS within $7FFF w/norm1)` | `sources/rom-booter/rom_booter_v33_01j.lst:378-388`, `:426` |
| Against (the code that runs) | same | `Prop_Clk`, then the loader's restart | `hubset x 'switch to full setting` · `jmp #reset_serial 'restart serial at new setting, get next command`; `reset_serial` re-installs the autobaud ISR: `mov ijmp1,#autobaud_isr` | `rom_booter_v33_01j.lst:595-597`, `:525` |
| Against (what the measurement counts) | **Propeller 2 Documentation**, v35 | SMART PINS, `%10011` (the mode `mtne` selects, `rom…lst:439`) | *"%10011 = For X periods, count time"* · *"Clock cycles or A-input trigger states are counted from each A-input rise/edge to each B-input rise/edge for X periods."* | `silicon-doc-text.txt:4208`, `:4222` |
| Against (the flag) | **P2 Instructions v35** CSV | CMPR row | *"Compare S to D (reverse). C = borrow of (S - D)."* — C is set when `limit` < the measurement | `…Sheet1.csv:46` |

**OUR FINDING (proposed).** The autobaud ISR exits without calibrating when the `>`'s fall-to-fall time (seven bit
times) exceeds `$58E4` = 22,756 system clocks. The slowest measurable rate is therefore 7 × f / 22,756: 9,228 baud
at the listing's `rc_max` of 30 MHz (so the documents' 9,600 floor holds while the clock is at most 31.2 MHz), but
45,680 baud at 148.5 MHz, 55,370 at 180 MHz and 92,283 at 300 MHz. `Prop_Clk` restarts the loader with the
autobaud ISR, and the documents tell the sender to send "> " at the new clock; a sender below that floor gets no
calibration, the receiver is not enabled (`dirh #rx_pin` runs only after a calibration, `:399`), and the loader
waits until its timeout budget ends. Not established: the upper end at a fast clock (the `norm` and SCAS
arithmetic was not analysed); no bench run.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: a sentence on the range after `Prop_Clk` (or a
range stated at the RC clock). Erratum.

**Evidence tier:** the listing (Parallax's running code), the Silicon Doc's definition of the timing mode, and the
CSV's CMPR flag; arithmetic in a scratch script. A bench run would confirm it without wiring (host serial only):
`Prop_Clk` to `$19D28FB`, then `Prop_Chk` at 38,400 baud (expect no reply) and at 57,600 (expect `Prop_Ver G`). ·
**Reached our KB?** **Follows the documents:** `architecture/serial_loader.yaml:43-45` (`supported_rates`, minimum
"9600 baud") and `:64` (re-autobaud after `Prop_Clk`): F-NEW-1.

### Additions proposed to existing rows (no new ID)

- **E-030** — two further Against sides of the same kind as its SD `:4968` row (an ordinary terminal reaches the
  loader): the Hardware Manual's own *Interactive Mode* (*"Run serial terminal software … Set to any baud rate from
  9600 baud to 2 Mbaud (recommended), 8 data bits, 1 stop bit, no parity"*,
  `p2-hardware-manual-text-2026-11-27.txt:1742-1746`; a kind (i) secondary) and the Datasheet's *Host Communication*
  (*"Configure for 9600 Baud to 2 MBaud (recommended), 8 data bits, 1 stop bit, no parity"*,
  `p2-datasheet-text.txt:455-460`). Its HM claim locator moves from `p2-hardware-manual-text.txt:1592` to
  `p2-hardware-manual-text-2026-11-27.txt:1593` (heading `:1592`).
- **E-029** — the HM row `p2-hardware-manual-text.txt:1595` is `p2-hardware-manual-text-2026-11-27.txt:1596` (as the
  ROM audit's §7 records).
- **G-040** (`OPEN`, KNOWLEDGE-GAPS.md:68) — the windows are counts of the **current** system clock, not only of
  RCFAST: `timeout_cnt` is loaded once (`rom…lst:435`) and is not reloaded when `Prop_Clk` restarts the loader
  (`:597` → `reset_serial`, `:504-529`; `get_command` re-arms only the 100 ms timer, `:534-535`). After `Prop_Clk` to
  148.5 MHz each timeout is 3,000,000 clocks = 20.2 ms, so the remaining 60 s budget runs about five times faster
  (600 timeouts = 12.1 s). The same bench run that times the windows would show it.

---

## Proposed corrections entries (placeholders; served YAML read only to compare)

### F-NEW-1 — the serial-loader page serves a 9,600-baud minimum with no clock condition, and tells the sender to re-autobaud after `Prop_Clk` (NEW-2)
`architecture/serial_loader.yaml:7-8` ("auto-baud detection supporting 9600 to 2 Mbaud"), `:27` (`line_format`),
`:43-45` (`supported_rates`), `:64` (`prop_clk.response`: "…then send '> ' to adjust the baud rate to the new clock
configuration"). Class search: `grep -rn -i -E "9,?600" deliverables/ai/P2 --include=*.yaml` — the loader lines are
the four above; `architecture/boot-rom/p2-monitor.yaml:22` gives the range for interactive mode after a reset (RC
clock, inside the floor: no change); the others are application baud constants. **Proposed correction:** the
`supported_rates` block states that 9,600 is the floor at the RC clock, and `prop_clk` adds that the next "> " must
be sent at no less than about 7 × f / 22,756 baud at the new clock f (about 45,700 baud at 148.5 MHz), citing
NEW-2's E-row. Code-difference test: met — a host loader that sends `Prop_Clk` and then continues at 9,600-38,400
baud gets no answer at a PLL clock; it must raise its rate first (or skip `Prop_Clk`).

No other F-NEW: NEW-1 is never carried, and the E-030 and G-040 additions change no served line (E-030's served
side was corrected in «#459», `serial_loader.yaml:27`).

---

## Gaps (facts no document settles)

### GAP-NEW-1 — What is the shortest low pulse on RESn that resets the P2?
The chip documents give RESn's polarity, effect and the 3 ms restart (SD:240, HM:248, DS:308-309) and speak of "a low
pulse on the RESn pin" (HM:310, DS:1378), but no width; the Datasheet's AC and DC tables carry no RESn timing row (the
only RESn lines there are the quiescent-current conditions, DS:2180, 2183). Parallax's own programmers use about 20
µs (PP:28-29, 45 "typically 15–25 µs", "~20 µs"; EBB:386-387 "approx. 20uS"), which shows 15-25 µs works on its
boards, not where the limit lies. A designer driving RESn from another device (a supervisor, a second MCU, an
RC-coupled DTR) needs it. Served pages carry only the Prop Plug's width
(`hardware/programming-prop-plug.yaml:59`). **Bench route:** drive RESn from a spare pin of a second board through a
series resistor with pulses of decreasing width, and detect a reboot by the booter's serial window (`Prop_Chk`
answered within 100 ms of the pulse). External wiring on RESn: catalogue, not run here; G-032 (`OPEN`,
KNOWLEDGE-GAPS.md:60) records that our rig does not drive RESn.

---

## Observed, not a pair result (for the arbiter; not filed here)

- **The Eval Board's "up to 3 Mbps".** *"USB programming and serial data speed: User selectable up to 3 Mbps"*
  (`p2-eval-board-text.txt:96`) against the loader's 2,000,000-baud ceiling (SD:4821, HM:1593) and the Edge guides'
  *"Programming: Serial up to 2 MBaud"* (EC:84). Read here as the on-board FTDI interface's selectable rate (the Prop
  Plug's FTDI gives the same 3 Mbaud for itself, PP:21, 44), a board fact, so the pairs are AGREE. If the arbiter
  reads it as a statement of the P2's programming rate, 8b pairs 5, 31, 32 and 8c pairs 3, 22, 31, 32 become CONFLICT
  on a new row. Served: `hardware/p2-eval-board.yaml:82`, `hardware/p2-hardware-feature-comparison.yaml:77`, `:265`
  (framed as the FTDI's rate).
- **Hardware Manual wording.** In its *Prop_Hex* section HM:1701 recommends starting "each Base64 data line" with
  `>`; the Silicon Doc's Prop_Hex section says "each hex data line" (SD:4935). Same advice; wording only.
- **Edge Module Breadboard part number** (route to topic 14d). *"…Parallax ESP8266 WX WiFi Module SIP (#34020S)"*
  (`edge-module-breadboard-narrative.txt:117-118`) against its own *"…ESP8266 SIP WiFi module (#32420S)"* (`:218-219`)
  and WXW's *"ESP8266 Wi-Fi Module (#32420)"* (`parallax-wx-wifi-text.txt:269`). A document against itself, kind (i);
  a part number, outside 8c's facts.
- **Programming-header markings** (route to topic 14d). EBB *"△ ▽ RES VSS"* (`:104`, `:363`) against EBO and EMB
  *"▽ △ RES VSS"* (EBO:181, EMB:150), each saying they match the Prop Plug's labels. Pin order is 14d's fact.
- **EBB's "enter programming mode"** (`:386-387`). A reset re-runs the boot ROM; whether a serial window opens depends
  on the boot pattern (HM:274-279). Loose wording, not a value.
- **RESn ratings on the Edge guides** (route to topic 13a). *"RESn Reset input, active low 3.3 3.6 V"* (EC:416,
  EC32:600-606, EBB:426-434, EBO:449-453, EMB:324) — a maximum-rating figure for 13a to compare with DS:2130.
- **Spin2 v55 on early Edge modules** (route to 14d or 13c). *"…early P2 Edge modules which don't have serial
  pull-ups"* (V55:92): board history no Edge guide here states.
