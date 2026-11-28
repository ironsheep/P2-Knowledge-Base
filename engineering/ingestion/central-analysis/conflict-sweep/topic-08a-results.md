# Topic 8a — boot sequence and boot-pin selection: pair results (task «#503», topic 8a)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, Splits table, 8a: k = 15,
**105 pairs**. Passages: `python3 engineering/tools/validation/sweep-topic-matrix.py --formal-set --sections show --show 8`
(the tool takes whole topics only; `--show 8a` exits with `ValueError`), read against 8a's keyword set
(`engineering/tools/validation/sweep-topics/formal-set-topics.yaml`, topic 8 `subtopics: a`). Each document's
passages were read once, at the hit lines and around them, into the fact table; every pair is compared from it.
The ROM listing was read through its audit of record (`sources/rom-booter/rom-booter-complete-extraction-audit.md`,
key **AUD**, claims B01-B53 and cross-source rows X01-X32) and then at the listing lines quoted here.

**Capture keys** (all under `engineering/ingestion/sources/`):

| Key | Document @ edition | Capture |
|---|---|---|
| SD | Propeller 2 Documentation v35 (Rev B/C; the Silicon Doc) | `silicon-doc/silicon-doc-text.txt` |
| V55 | Spin2 Documentation v55 | `spin2-v55/spin2-v55-text-2026-11-27.txt` |
| HM | P2 Hardware Manual, 2022-11-01 | `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` |
| DS | P2 Datasheet, 2022/11/01 | `p2-datasheet/p2-datasheet-text.txt` |
| SPEC | P2 Spec Sheet, 10/13/2021 | `p2-spec-sheet/p2-spec-sheet-text.txt` |
| ROM | ROM Booter v33_01j listing (the silicon ROM) | `rom-booter/rom_booter_v33_01j.lst` |
| EVAL | #64000 Eval Board Rev C guide v2.0, 29/6/2020 | `p2-eval-board/p2-eval-board-text.txt` |
| EC | P2 Edge Module #P2-EC (Rev D) v3.0, 6/3/2022 | `edge-standard-module/edge-standard-module-text.txt` |
| EC32 | P2 Edge Module #P2-EC32MB (Rev B) v2.0, 5/23/2022 | `edge-32mb-module/edge-32mb-module-narrative.txt` |
| BB | P2 Edge Module Breadboard #64020 v1.2, 01/07/2021 | `edge-module-breadboard/edge-module-breadboard-narrative.txt` |
| BO | P2 Edge Breakout Board #64029 v1.0, 03/01/2023 | `edge-breakout-board/edge-breakout-board-narrative.txt` |
| MINI | P2 Edge Mini Breakout #64019 v1.1, 11/30/2020 | `edge-mini-breakout/edge-mini-breakout-text.txt` |
| WX | P2 WX Adapter #64007 v1.0 | `p2-wx-adapter/p2-wx-adapter-text.txt` |
| PWX | Parallax WX ESP8266 Wi-Fi Module #32420 v1.0, 05/12/2016 | `parallax-wx-wifi/parallax-wx-wifi-text.txt` |
| USD | P2 microSD Add-on #64009 v1.0, 22/02/2021 | `p2-microSD-addon/p2-microSD-addon-text.txt` |

Board-header offsets (WX, USD) are read on the P56-P63 header the two guides name (offset `+n` = P(56+n)).
The DS boot circuits are figures; the text capture carries no P58-P61 labels (`grep -n -i "MISO\|MOSI\|P58"`
on DS finds only `:294`), so DS verdicts rest on its text; the p.10 figure was viewed
(`p2-datasheet/assets/images-20260706/Propeller2-P2X8C4M64P-Datasheet_page10_render.png`) only to confirm that the
dual-boot circuit puts the flash chip-select with its 10 kΩ pull-up on P61 and the microSD CD/DAT3/CS on P60.

## Fact table — chip documents

| Fact | SD | V55 | HM | DS | SPEC | ROM |
|---|---|---|---|---|---|---|
| A. ROM size, contents, mapping | *"16KB boot ROM"*, *"Loads into last 16 KB of hub RAM on boot-up"* (`:189-190`); Monitor, TAQOZ (`:194-195`); `$FC000..$FFFFF` (`:2870`) | — | *"ROM \| 16 KB (Bootloader, P2 Monitor debug interface, and TAQOZ (Forth) command interface)"* (`:211`); copied to last 16 KB, `$7C000–$7FFFF` and `$FC000–$FFFFF` (`:554`) | `:99-105`; `:705-707` | — | `orgh $FC000` (`:163`); Monitor, TAQOZ in the image (AUD B50-B52) |
| B. Start of boot | restarts 3 ms after RESn (`:240`); *"After a hardware reset, cog 0 loads and executes a booter program from an internal ROM."* (`:4799`) | — | *"delays for 3 ms, engages the fast clock, then loads up Cog 0 with the ROM-resident Bootloader within 2 ms."* (`:264`) | *"1. Within 5 ms, the Propeller 2 loads its Bootloader into cog 0."* (`:436`) | — | cog 0 runs the image (`:163-164`); timing not in the listing (AUD X18) |
| C. Boot clock | RCFAST *"used on boot-up"* (`:2724`) | — | `:596`, fn `:599` | `:834` | — | windows counted against `rc_max = 30_000_000` (`:154`; G-040) |
| D. Boot pins | *"P58-P63 \| Boot source(s)."* (`:243`) | — | P58-P63 *"serve in the boot process"* (`:244`); pattern on P59-P61 (`:265`); `:1882` | `:294`; pattern on P59-P61 (`:437`) | — | equates `:133-138` |
| E. Pattern rows | Table 36 (`:4745-4784`) | — | Table 5 (`:273-279`, fn `:282-283`) | by circuit (`:376-378`, `:396-398`, `:419-426`) | — | tests `:218-238`, `:286-291`, `:318-334` |
| F. Fast-boot selector | **prose: P60 pull-up** (`:4805-4806`, `:4827`); own Table 36: P61 pull-up, P59 pull-down (`:4763-4768`) | — | `⇧ \| ⨯ \| ⇩` (`:277`); `:1596` no P60 | no fast-boot circuit | — | P59 pull-down → `serial_done` (`:329-332`, `:758-760`) |
| G. Flash fails, P60 pulled up | Table 36 P60 *"ignored"* (`:4757-4768`) | — | `⨯` (`:276-277`) | dual boot, switch on: *"If SPI flash boot fails, a further serial window of 60 seconds will be followed by shutdown."* (`:420-423`) | — | **P60 pull-up → SD boot** (`:286-291`) |
| H. SD path in the procedure | booter steps: none (`:4799-4816`); Table 36 rows 6-7 (`:4769-4784`); `:191` | — | `:278-279`, fn `:283` | `:396-401`, `:424-426` | *"External Flash or a removable SD card memory can be used to boot"* (`:21`) | `:230-233`, `:1008-1014` |
| I. P58-P61 roles | Table 38 (`:4793-4796`) | — | Table 6 (`:288-291`) | (figures only) | — | `:135-138`; SD data P59 out, P58 in (AUD B29) |
| J. P62 / P63 | Table 37: P63 (input) RX, P62 (output) TX (`:4789-4790`) | P62 transmit (`:3191`); P63 receive (`:3211`, `:3502`) | `:288-289` | *"serially over pins P62 and P63"* (`:450-451`) | — | `rx_pin = 63`, `tx_pin = 62` (`:133-134`) |
| K. Flash image | first 1024 bytes; sum *"Prop" ($706F7250)* (`:4801-4803`) | *"Must be programmed into the flash, starting at $000000, to boot on power-up."* (`:327`) | — | *"Each Propeller 2 firmware image requires up to 512 KB."* (`:379`) | — | read from address 0, `$400` bytes (`:267-274`); `csum byte "Prop"` (`:451`) |
| L. SD file | — | — | — | FAT32; root; *"_BOOT_P2.BIX, or as second alternative _BOOT_P2.BIY"* (`:399-401`) | — | names `:922-925`; FAT32 `$0C`/`$0B` (`:1221-1223`); `max_size = (512-16)*1024` (`:933`) |
| M. Windows, shutdown | 60 s / 100 ms (Table 36); *"Slow clock to 20kHz and stop cog 0."* (`:4816`) | — | 60 s / 100 ms (`:274-279`); RCSLOW, terminate cog 0 (`:306`) | 100 ms; 60 s *"followed by shutdown"* (`:376-378`, `:396-398`) | — | `:434-435`, `:750-752`; `hubset #1 'set 20KHz oscillator`, `cogstop` (`:762-765`) |
| N. PRNG seeded at boot | 50 seeds of 31 bits from P63 in ADC calibration mode (`:2854`) | *"seeded on boot with thermal noise from ADC"* (`:2490`) | same as SD (`:521`) | *"true-random seeded at start-up"* (`:96`) | *"Xoroshiro128 (PRNG, noise-seeded)"* (`:57`) | `:167-183` |
| O. Monitor / TAQOZ entry | `"> "` then CTRL+D / ESC (`:194-195`) | — | `:1746` | `:459-460` | — | ESC → TAQOZ, Ctrl-D → Monitor (`:541-545`) |
| P. What reset loads | by pattern (Table 36) | from flash (`:327`) | by pattern (`:265-268`) | by pattern (`:437-438`) | flash or SD (`:21`) | by pattern (`:218-238`) |

## Fact table — board and accessory documents

| Fact | EVAL | EC | EC32 | BB | BO | MINI | WX | PWX | USD |
|---|---|---|---|---|---|---|---|---|---|
| E. Switch table | FLASH / P59 A / P59 V (`:619-657`); default *"(When SD card is NOT inserted)"* (`:638`) | FLASH / △ / ▽ (`:195-224`), △▽ = P59 up/down (`:203-205`), `:211` | same (`:229-303`, tip `:241-243`) | — | — | — | — | — | — |
| F. Fast boot | FLASH ON, P59 V ON (`:649-650`) | ON, ▽ ON (`:218-219`) | (`:273-274`) | — | — | — | — | — | — |
| G. Flash fails | *"If SPI flash fails then serial window of 60 seconds."* / *"…then shutdown."* (`:645-650`) | `:215-219` | `:264-274` | — | — | — | — | — | — |
| H. SD boot | SD rows (`:653-657`); §18 (`:680-682`) | `:221-224`; §12 (`:285-286`) | `:282-291`; §12 | — | — | — | — | — | *"…would also allow booting from a firmware image stored on the microSD card."* (`:23-24`, `:43-44`) |
| I. P58-P61 roles | **§18: *"P58 - DI/CD (data in and card detect)"*, *"P59 - DO (data out)"*** (`:690-691`); table: P58 MISO / Flash DO, P59 MOSI / Flash DI, P60 SD CS / Flash CLK, P61 SD CLK / Flash CS (`:878-884`) | §12 `:294-297`; table `:362-368` | `:467-481` | Flash SPI only: DO (MISO), DI (MOSI), CLK, CS (`:302-314`) | same (`:349-361`) | same (`:283-289`) | — | — | +5 CLK, +4 CS *"(CD/DAT3/CS)"*, +3 MOSI, +2 MISO via 240R *"provided for P2 boot compatibility"* (`:93-116`) |
| J. P62 / P63 | P62 *"PC-USB RXD (P2 TXD)"*, P63 *"PC-USB TXD (P2 RXD)"* (`:886`, `:892`) | `:370-372` | `:483-489` | table `:318-322`; header *"P2 Serial programming TX pin, connected to the P2 IO pin P62"*, RX P63 (`:373-378`) | `:365-369` | `:291-293` | offset 6 DI *"WiFi module RXD"*, 7 DO *"WiFi module TXD"* (`:65-66`) | ESP pins only | +6, +7 N/C (`:87`) |
| P. What reset does | *"Press and release to reset and execute the selected Propeller 2 boot sequence"* (`:553-554`) | *"always proceed according to the boot mode selection table"* (`:197`) | `:230` | **"load and run the program in EEPROM"** (`:175-176`) | **same** (`:187-188`) | **same** (`:163-164`) | — | — | — |
| Q. Programming header | P56-P63 header for WX (`:121`) | — | — | P56-P63 for P2 WX Adapter (`:213-219`) | `:19-21`, `:242-244` | `:209` | *"For wireless programming, look for the P56-P63 header marked with the 'RES' logo."* (`:11`) | — | *"special P2 programming header (IO pins 56-63)"* (`:23-24`) |
| Non-P2 boot | — | — | — | — | — | — | — | the ESP8266's own: *"16 Mbits of SPI flash"* (`:130`); */PGM … ESP8266 boots into a mode ready for serial firmware load"* (`:293-296`) | — |

PWX's two 8a hit lines (`:130`, `:295`) are the ESP8266's own flash and boot mode, not the P2's; the guide
(2016, Propeller Activity Board WX era, `:28-30`, `:260-261`) states no P2 boot fact, so it is SILENT with every
document on 8a.

## Pair results (105)

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | AGREE | N; J | SD:2854, 4789-4790 · V55:2490, 3191, 3211 | — | V55 names the same pins for DEBUG; same roles. |
| 2 | SD–HM | CONFLICT | (a) fast-boot selector; (b) SD path in the booter procedure | (a) SD:4805-4806, 4827 · HM:277, 1596 · (b) SD:4799-4816 · HM:278-279 | E-029 (`CONFIRMED`, SOURCE-ERRATA.md:1051); E-014 (`CONFIRMED`, :682) | Agree on A-E, G (both mark P60 ignored: E-040's two claim sides), I, J, M, N, O. HM:264 (3 ms + 2 ms) and SD:240 (3 ms): different precision. |
| 3 | SD–DS | CONFLICT | SD path in the booter procedure | SD:4799-4816 · DS:396-398 | E-014 (`CONFIRMED`, :682) — DS proposed as a further Against side | DS's microSD circuit (no P61 pull-up, card pull-up on P60) boots the card; SD's prose sends that wiring to serial. Agree on A, C, D, G (same slip), M, N, O; SD:191 = DS:101 word for word. |
| 4 | SD–SPEC | AGREE | H (sources); N | SD:191, 2854 · SPEC:21, 57 | — | SPEC names no serial boot: list incompleteness, no wrong value. |
| 5 | SD–ROM | CONFLICT | (a) fast-boot selector; (b) SD path; (c) flash-fail outcome with P60 pulled up | (a) SD:4805-4806, 4827 · ROM:218-238, 318-334, 758-760 · (b) SD:4799-4816 · ROM:230-233, 1008-1014 · (c) SD:4757-4768 · ROM:286-291 | E-029; E-014; E-040 (`CONFIRMED`, :1364) | The prose also has no first P59 pull-up test (ROM:218-221): with P59 and P61 both pulled up the ROM goes to serial and never loads SPI; E-029's finding already states it. Agree: checksum "Prop" (SD:4803 · ROM:451), 100 ms / 60 s, shutdown to 20 kHz (SD:4816 · ROM:762-765), PRNG, pins (SD:4789-4796 · ROM:133-138). |
| 6 | SD–EVAL | CONFLICT | (a) fast-boot selector; (b) SD path; (c) P58/P59 roles | (a) SD:4805-4806 · EVAL:649-650 · (b) SD:4799-4816 · EVAL:653-657 · (c) SD:4794-4796 · EVAL:690-691 | E-029 (EVAL a further Against side); E-014 (further side); E-005 (`RESOLVED`, :377) | SD Table 36 and the EVAL table read the same row for row; both share E-040's slip, so G is not set against each other. |
| 7 | SD–EC | CONFLICT | (a) fast-boot selector; (b) SD path | (a) SD:4805-4806 · EC:218-219 · (b) SD:4799-4816 · EC:221-224 | E-029; E-014 (further sides) | Pins agree (SD:4793-4796 · EC:362-372). |
| 8 | SD–EC32 | CONFLICT | as 7 | (a) SD:4805-4806 · EC32:273-274 · (b) SD:4799-4816 · EC32:282-291 | E-029; E-014 (further sides) | Pins agree (EC32:467-489). |
| 9 | SD–BB | CONFLICT | what reset loads (boot memory) | SD:191, 4745-4784 · BB:175-176 | NEW-1 | BB's flash roles agree with Table 38 (BB:302-314). |
| 10 | SD–BO | CONFLICT | as 9 | SD:191 · BO:187-188 | NEW-1 | as 9 (BO:349-361). |
| 11 | SD–MINI | CONFLICT | as 9 | SD:191 · MINI:163-164 | NEW-1 | as 9 (MINI:283-289). |
| 12 | SD–WX | AGREE | J (P62 → WiFi RXD, P63 ← WiFi TXD) | SD:4789-4790 · WX:11, 65-66 | — | |
| 13 | SD–PWX | SILENT | — | — | — | PWX states no P2 boot fact. |
| 14 | SD–USD | AGREE | H; I (SD roles) | SD:191, 4796 · USD:23-24, 93-116 | — | USD states no selection procedure ("would also allow booting"), so E-014 is not set here. |
| 15 | V55–HM | AGREE | N; J | V55:2490, 3191, 3211 · HM:521, 288-289 | — | |
| 16 | V55–DS | AGREE | N; J | V55:2490, 3191 · DS:96, 450-451 | — | DS "true-random seeded at start-up" against V55's ADC thermal noise: different precision. |
| 17 | V55–SPEC | AGREE | N; P (flash boot) | V55:2490, 327 · SPEC:57, 21 | — | |
| 18 | V55–ROM | AGREE | N; J; K (flash image at address 0) | V55:2490, 3191, 327 · ROM:167-183, 133-134, 267-274 | — | |
| 19 | V55–EVAL | AGREE | J | V55:3191, 3211 · EVAL:886, 892 | — | |
| 20 | V55–EC | AGREE | J | V55:3191 · EC:370-372 | — | V55:92 ("early P2 Edge modules which don't have serial pull-ups") meets no EC statement. |
| 21 | V55–EC32 | AGREE | J | V55:3191 · EC32:483-489 | — | |
| 22 | V55–BB | CONFLICT | boot memory | V55:327 · BB:175-176 | NEW-1 | J agrees (BB:373-378). |
| 23 | V55–BO | CONFLICT | as 22 | V55:327 · BO:187-188 | NEW-1 | |
| 24 | V55–MINI | CONFLICT | as 22 | V55:327 · MINI:163-164 | NEW-1 | |
| 25 | V55–WX | AGREE | J | V55:3191, 3211 · WX:65-66 | — | |
| 26 | V55–PWX | SILENT | — | — | — | |
| 27 | V55–USD | SILENT | — | — | — | V55 states no SD-boot or SD-pin fact. |
| 28 | HM–DS | AGREE | A-E, G, H, J, M, N, O | HM:211, 264-279, 306, 521, 1746 · DS:99-105, 376-378, 396-398, 420-426, 436-438, 96, 459-460 | — | Boot start 3 ms + 2 ms against "within 5 ms": different precision. DS adds "followed by shutdown" after the 60 s window (ROM:750-765 agrees). Both carry E-040's slip (HM:276-277, DS:420-423): not set against each other. DS:445 points to the HM section. |
| 29 | HM–SPEC | AGREE | H; N | HM:267-268, 521 · SPEC:21, 57 | — | |
| 30 | HM–ROM | CONFLICT | flash-fail outcome with P60 pulled up | HM:276-277 · ROM:286-291 | E-040 | Agree on every other row: the ROM audit's X01-X12 (AUD:269-280). HM's reboot (HM:310, E-074) and inverted serial (HM:1593, E-030) lie in 8c/8b passages, not linked here. |
| 31 | HM–EVAL | CONFLICT | P58/P59 roles | HM:288-291 · EVAL:690-691 | E-005 | HM fn 1 (HM:282) describes the board tables ("P61 as FLASH, P60 omitted, P59 as △ and ▽"); EVAL's rows match HM's. |
| 32 | HM–EC | AGREE | E, F, H, I, J | HM:273-291 · EC:195-224, 362-372 | — | Both share E-040's slip. |
| 33 | HM–EC32 | AGREE | as 32 | HM:273-291 · EC32:229-303, 467-489 | — | |
| 34 | HM–BB | CONFLICT | what reset loads | HM:265-268 · BB:175-176 | NEW-1 | HM:254 names the Mini Breakout among pre-built boards. |
| 35 | HM–BO | CONFLICT | as 34 | HM:265-268 · BO:187-188 | NEW-1 | |
| 36 | HM–MINI | CONFLICT | as 34 | HM:265-268 · MINI:163-164 | NEW-1 | |
| 37 | HM–WX | AGREE | J | HM:288-289 · WX:65-66 | — | |
| 38 | HM–PWX | SILENT | — | — | — | |
| 39 | HM–USD | AGREE | H; I | HM:278-279, 291 · USD:23-24, 93-116 | — | |
| 40 | DS–SPEC | AGREE | H; N | DS:101, 96 · SPEC:21, 57 | — | |
| 41 | DS–ROM | CONFLICT | flash-fail outcome with the dual-boot circuit's card on P60 | DS:420-423 · ROM:286-291 | E-040 — DS proposed as a further claim side | DS:377 (flash circuit alone, no P60 pull-up) agrees with the ROM. Agree: file names (DS:400-401 · ROM:922-925), FAT32 (ROM:1221-1223), 60 s then shutdown (ROM:750-765). DS:379 "requires up to 512 KB" is a storage sizing; the ROM caps an SD file at 507,904 bytes (ROM:933): not set against. |
| 42 | DS–EVAL | AGREE | E (flash 100 ms / 60 s; SD; dual-boot switch); P | DS:376-378, 396-398, 419-426 · EVAL:645-657, 553-554 | — | Both carry E-040's slip. DS's P58/P59 labels are figures only; the viewed p.10 figure (P58/MISO, P59/MOSI) would also stand against EVAL §18 (E-005). |
| 43 | DS–EC | AGREE | as 42 | DS:376-378, 396-398, 419-426 · EC:195-224 | — | |
| 44 | DS–EC32 | AGREE | as 42 | DS:376-426 · EC32:229-303 | — | |
| 45 | DS–BB | CONFLICT | what reset loads | DS:101, 437-438 · BB:175-176 | NEW-1 | |
| 46 | DS–BO | CONFLICT | as 45 | DS:101, 437-438 · BO:187-188 | NEW-1 | |
| 47 | DS–MINI | CONFLICT | as 45 | DS:101, 437-438 · MINI:163-164 | NEW-1 | |
| 48 | DS–WX | AGREE | J (pins named) | DS:450-451 · WX:65-66 | — | |
| 49 | DS–PWX | SILENT | — | — | — | |
| 50 | DS–USD | AGREE | H | DS:396-401 · USD:23-24, 43-44 | — | DS's 240 Ω on DAT0 is in its figure only; USD:115-116 gives the same resistor. |
| 51 | SPEC–ROM | AGREE | H; N | SPEC:21, 57 · ROM:224-233, 167-183 | — | |
| 52 | SPEC–EVAL | AGREE | H | SPEC:21 · EVAL:621-624 | — | |
| 53 | SPEC–EC | AGREE | H | SPEC:21 · EC:197-200 | — | |
| 54 | SPEC–EC32 | AGREE | H | SPEC:21 · EC32:230-233 | — | |
| 55 | SPEC–BB | CONFLICT | boot memory | SPEC:21 · BB:175-176 | NEW-1 | |
| 56 | SPEC–BO | CONFLICT | as 55 | SPEC:21 · BO:187-188 | NEW-1 | |
| 57 | SPEC–MINI | CONFLICT | as 55 | SPEC:21 · MINI:163-164 | NEW-1 | |
| 58 | SPEC–WX | SILENT | — | — | — | SPEC names no pin. |
| 59 | SPEC–PWX | SILENT | — | — | — | |
| 60 | SPEC–USD | AGREE | H | SPEC:21 · USD:23-24 | — | |
| 61 | ROM–EVAL | CONFLICT | (a) P58/P59 roles; (b) flash-fail outcome with a card in the socket | (a) ROM:137-138, 825-828 (AUD B29) · EVAL:690-691 · (b) ROM:286-291 · EVAL:645-650 | E-005; E-040 — EVAL proposed as a further claim side | EVAL's own pin table (EVAL:878-892) agrees with the ROM. Fast boot, SD rows and the 60 s default agree. |
| 62 | ROM–EC | CONFLICT | flash-fail outcome | ROM:286-291 · EC:215-219 | E-040 — further claim side | Pins agree (ROM:133-138 · EC:362-372). |
| 63 | ROM–EC32 | CONFLICT | as 62 | ROM:286-291 · EC32:264-274 | E-040 — further claim side | |
| 64 | ROM–BB | CONFLICT | what reset does | ROM:218-238, 318-334 · BB:175-176 | NEW-1 | Flash pins agree (BB:302-314). |
| 65 | ROM–BO | CONFLICT | as 64 | ROM:218-238 · BO:187-188 | NEW-1 | |
| 66 | ROM–MINI | CONFLICT | as 64 | ROM:218-238 · MINI:163-164 | NEW-1 | |
| 67 | ROM–WX | AGREE | J | ROM:133-134 · WX:65-66 | — | |
| 68 | ROM–PWX | SILENT | — | — | — | |
| 69 | ROM–USD | AGREE | I (SD pins); H | ROM:135-138, 230-233 · USD:93-116 | — | |
| 70 | EVAL–EC | CONFLICT | P58/P59 roles | EVAL:690-691 · EC:294-295, 362-364 | E-005 | Switch tables identical; both carry E-040's slip. |
| 71 | EVAL–EC32 | CONFLICT | as 70 | EVAL:690-691 · EC32:467-473 | E-005 | |
| 72 | EVAL–BB | CONFLICT | (a) P58/P59 roles; (b) what reset does | (a) EVAL:690-691 · BB:302-306 · (b) EVAL:553-554 · BB:175-176 | E-005; NEW-1 | |
| 73 | EVAL–BO | CONFLICT | as 72 | EVAL:690-691, 553-554 · BO:349-353, 187-188 | E-005; NEW-1 | |
| 74 | EVAL–MINI | CONFLICT | as 72 | EVAL:690-691, 553-554 · MINI:283-285, 163-164 | E-005; NEW-1 | |
| 75 | EVAL–WX | AGREE | J; Q | EVAL:121, 886, 892 · WX:11, 65-66 | — | |
| 76 | EVAL–PWX | SILENT | — | — | — | EVAL:75-76 names the #32420S for WiFi programming; PWX states no P2 programming fact. |
| 77 | EVAL–USD | CONFLICT | P58/P59 roles | EVAL:690-691 · USD:105-116 | E-005 | EVAL §18 also puts card detect on P58; USD puts CD/DAT3 on P60 (`+4`, USD:103) and a separate DET on `+1` (USD:118-120): proposed as part of E-005's passage. |
| 78 | EC–EC32 | AGREE | E-J | EC:195-224, 362-372 · EC32:229-303, 467-489 | — | Same text. |
| 79 | EC–BB | CONFLICT | what reset does; boot memory | EC:176-179, 197, 188 · BB:175-176 | NEW-1 | BB lists only the flash roles of P58-P61 (BB:302-314); EC adds microSD: list incompleteness, no wrong value (the Edge Mini ruling below). |
| 80 | EC–BO | CONFLICT | as 79 | EC:176-179, 197 · BO:187-188 | NEW-1 | as 79 (BO:349-361). |
| 81 | EC–MINI | CONFLICT | as 79 | EC:176-179, 197 · MINI:163-164 | NEW-1 | **The Edge Mini P58-P61 item:** MINI:283-289 flash roles only, against EC:362-368 flash + microSD — AGREE on that fact with a note, not filed. |
| 82 | EC–WX | AGREE | J | EC:370-372 · WX:65-66 | — | |
| 83 | EC–PWX | SILENT | — | — | — | |
| 84 | EC–USD | AGREE | I (SD roles); H | EC:294-297 · USD:93-116 | — | Same CD/DAT3/CS naming. |
| 85 | EC32–BB | CONFLICT | as 79 | EC32:216-218, 230 · BB:175-176 | NEW-1 | as 79. |
| 86 | EC32–BO | CONFLICT | as 79 | EC32:216-218, 230 · BO:187-188 | NEW-1 | |
| 87 | EC32–MINI | CONFLICT | as 79 | EC32:216-218, 230 · MINI:163-164 | NEW-1 | Edge Mini P58-P61 item as 81. |
| 88 | EC32–WX | AGREE | J | EC32:483-489 · WX:65-66 | — | |
| 89 | EC32–PWX | SILENT | — | — | — | |
| 90 | EC32–USD | AGREE | I; H | EC32:467-481 · USD:93-116 | — | |
| 91 | BB–BO | AGREE | I; J; P | BB:302-322, 175-176 · BO:349-369, 187-188 | — | Same sentence (NEW-1's two claim sides agree with each other). |
| 92 | BB–MINI | AGREE | as 91 | BB · MINI:283-293, 163-164 | — | |
| 93 | BB–WX | AGREE | J; Q | BB:213-219, 373-378 · WX:11, 65-66 | — | |
| 94 | BB–PWX | SILENT | — | — | — | |
| 95 | BB–USD | AGREE | I (P58 MISO, P59 MOSI) | BB:302-306 · USD:105-116 | — | |
| 96 | BO–MINI | AGREE | as 91 | BO · MINI | — | |
| 97 | BO–WX | AGREE | J; Q | BO:242-244, 365-369 · WX:11, 65-66 | — | |
| 98 | BO–PWX | SILENT | — | — | — | |
| 99 | BO–USD | AGREE | I | BO:349-353 · USD:105-116 | — | |
| 100 | MINI–WX | AGREE | J; Q | MINI:209, 291-293 · WX:11, 65-66 | — | |
| 101 | MINI–PWX | SILENT | — | — | — | |
| 102 | MINI–USD | AGREE | I | MINI:283-285 · USD:105-116 | — | |
| 103 | WX–PWX | SILENT | — | WX:62-67 · PWX:288-320 | — | The two agree on the ESP module's own pins (PGM = IO0, DI = RXD, DO = TXD), an off-topic (14d) fact; no P2 boot fact is shared. |
| 104 | WX–USD | AGREE | Q (the P56-P63 header is the programming / boot header) | WX:11 · USD:23-24, 43-44 | — | |
| 105 | PWX–USD | SILENT | — | — | — | |

**Count.** 105 rows = the matrix's 105 (8a). AGREE 47 · CONFLICT 42 · SILENT 16 · UNDECIDED 0.
CONFLICT rows: 2, 3, 5, 6, 7, 8, 9, 10, 11, 22, 23, 24, 30, 31, 34, 35, 36, 41, 45, 46, 47, 55, 56, 57, 61, 62,
63, 64, 65, 66, 70, 71, 72, 73, 74, 77, 79, 80, 81, 85, 86, 87.
SILENT rows: 13, 26, 27, 38, 49, 58, 59, 68, 76, 83, 89, 94, 98, 101, 103, 105.
By link: E-029 on 2, 5, 6, 7, 8; E-014 on 2, 3, 5, 6, 7, 8; E-040 on 5, 30, 41, 61, 62, 63; E-005 on 6, 31, 61, 70,
71, 72, 73, 74, 77; NEW-1 on 9, 10, 11, 22, 23, 24, 34, 35, 36, 45, 46, 47, 55, 56, 57, 64, 65, 66, 72, 73, 74, 79,
80, 81, 85, 86, 87.

**Existing E-rows linked** (re-located by `grep -n "^## E-"` on SOURCE-ERRATA.md, 2026-11-27): **E-029**
(`CONFIRMED`, :1051) on pairs 2, 5, 6, 7, 8; E-014 (`CONFIRMED`, :682); E-040 (`CONFIRMED`, :1364); E-005
(`RESOLVED`, :377). **Negative control:** E-014, the register head's kind-(ii) entry for topic 8, is found again
on pair 2 (and 3, 5-8). E-029 is found from its own passages: SD:4805-4806 and SD:4827 (claim), SD:4763-4768,
HM:277 and HM:1596 (Against, current-capture locators of its `:276`, `:1595`), ROM:218-238, 318-334, 758-760,
286-291, 434, 750-752 (Against, the code that runs).

Not linked here (outside 8a's passages): E-074 (HM:310, reboot form; an 8c keyword line), E-030 (HM:1593, the
serial frame; 8b), E-075 (the ROM's TAQOZ HUBSET comment; topic 3).

## Proposed entry (placeholder ID; the arbiter allocates)

### NEW-1 — three Edge carrier-board guides say reset will "load and run the program in EEPROM"; the P2 Edge Module carries an SPI flash, and after reset the P2 follows its boot pattern · kind **(ii)**, secondary **(i)** · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Edge Module Breadboard (#64020)** guide v1.2, 01/07/2021 | §9 *Reset Button* | *"Use this button to restart the Propeller 2 microcontroller's program running on the P2 Edge Module. Press and hold to keep the microcontroller in reset. Press and release to reset, load and run the program in EEPROM."* | `sources/edge-module-breadboard/edge-module-breadboard-narrative.txt:173-176` |
| The claim | **P2 Edge Breakout Board (#64029)** guide v1.0, 03/01/2023 | §4 *Reset Button* | same sentence | `sources/edge-breakout-board/edge-breakout-board-narrative.txt:185-188` |
| The claim | **P2 Edge Mini Breakout Board (#64019)** guide v1.1, 11/30/2020 | §4 *Reset Button* | same sentence | `sources/edge-mini-breakout/edge-mini-breakout-text.txt:160-164` |
| Same guides | the three guides | *Edge Connector Pin Assignments*, alternative functions for P56-P63 | *"P58 Flash SPI DO (MISO)"* · *"P59 Flash SPI DI (MOSI)"* · *"P60 Flash SPI CLK"* · *"P61 Flash SPI CS"* | BB `:302-314`; BO `:349-361`; MINI `:283-289` |
| Against | **P2 Edge Module (#P2-EC)** guide v3.0, 6/3/2022 (the module these boards carry) | Key Specifications; §5 *Flash Memory*; §6 *Mode Selection Switch Bank* | *"Non-volatile Memory: 16 MB (128 Mb) SPI Flash"* · *"The flash memory can be used to store user code or data, and is selectable as the prefered Boot device"* · *"the four switches will all usually be set to the OFF position"* · *"Upon startup or after reset, the Propeller 2 will always proceed according to the boot mode selection table"* · *"Serial window of 60 seconds, default. (When SD card is NOT inserted)"* | `sources/edge-standard-module/edge-standard-module-text.txt:77`, `:176-179`, `:186-188`, `:197`, `:210-211` |
| Against | **#64000 Eval Board Rev C guide** v2.0 | §13 *Reset Button* | *"Press and release to reset and execute the selected Propeller 2 boot sequence; see the Boot Mode Selection for the necessary switch settings."* | `sources/p2-eval-board/p2-eval-board-text.txt:550-554` |
| Against | **Propeller 2 Documentation** v35; **P2 Hardware Manual** 2022-11-01; **P2 Datasheet** 2022/11/01 | Features; Boot Up; Operation | *"SPI loader for automatic startup from 8-pin flash or SD card"* · *"The Bootloader executes, checks the Boot Pattern on pins P59-P61, and performs the prescribed boot process"* · *"…either communicates with a host over serial, or loads (boots) an application from a connected flash chip or SD card."* | `silicon-doc-text.txt:191`; `p2-hardware-manual-text-2026-11-27.txt:265-268`; `p2-datasheet-text.txt:101`, `:437-438` |
| Against (the code that runs) | **ROM Booter** v33_01j | the pin tests; `try_serial` | `If pull-up on spi_di then try serial` · `If pull-up on spi_cs then try to load from SPI memory` · `If pull-up on spi_ck (also sd_cs) then try to load from SD card` · `jmp #try_serial` | `rom_booter_v33_01j.lst:218-238`, `:318-334` |

**OUR FINDING (proposed).** The P2 Edge Module's boot memory is its 16 MB SPI flash on P58-P61 (the carrier guides'
own pin tables say so), and no Parallax P2 document names an EEPROM as a boot source. After reset the P2 follows
the boot pattern: it loads and runs a stored program only in the flash or microSD modes; at the switch bank's
usual all-OFF setting with no card it opens the 60 s serial window and loads nothing. Not established: why the
sentence names an EEPROM; no source says.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: "…to reset and run the selected boot
sequence (see the Edge Module's Boot Mode Selection)". Erratum.

**Evidence tier:** the guides against themselves and against the Edge Module guide, the Eval guide and three chip
documents, read directly; the ROM listing. · **Reached our KB?** **Never carried:**
`grep -rn -i "eeprom" deliverables/ai/P2/hardware` finds nothing; the carrier pages
(`hardware/edge-breadboard-carrier.yaml`, `hardware/edge-standard-breakout.yaml`, `hardware/edge-mini-breakout.yaml:55`)
serve only "on-board reset button". The three other `eeprom` hits in `deliverables/ai/P2` are application patterns
and an OBEX object using an external EEPROM, not boot. Code-difference test: not met on served content (nothing
to correct); no F-NEW.

**For the arbiter:** these three lines are topic-8c keyword hits ("reset button"); the 8b+8c executor may report
the same passage. One passage, one entry.

## Additions proposed to existing rows (no new ID)

- **E-029** (`CONFIRMED`, :1051) — further Against sides: the board switch tables make fast boot FLASH ON with
  P59 down and have no P60 setting: `p2-eval-board-text.txt:649-650`, `edge-standard-module-text.txt:218-219`,
  `edge-32mb-module-narrative.txt:273-274`. Hardware Manual locators move to the current capture: `:277` (was
  `:276`), `:1596` (was `:1595`).
- **E-014** (`CONFIRMED`, :682) — further Against sides stating the SD-boot outcome the booter prose lacks:
  `p2-datasheet-text.txt:396-398` (the microSD circuit), `p2-eval-board-text.txt:653-657`,
  `edge-standard-module-text.txt:221-224`, `edge-32mb-module-narrative.txt:282-291`. Its listing row should cite
  `rom_booter_v33_01j.lst:230-233`, `:286-291`, `:1008-1014` in place of the narrative lead
  (`rom-booter-narrative.txt:23,29`); the Hardware Manual row moves to `:273-279` (AUD §7 already says so).
- **E-040** (`CONFIRMED`, :1364) — further claim sides with the same slip, each on a board or circuit that puts a
  microSD socket on P58-P61, whose card supplies the P60 pull-up (HM:283 *"Built into microSD card"*; SD:4775):
  `p2-datasheet-text.txt:420-423` (Dual Boot, switch closed: *"If SPI flash boot fails, a further serial window of
  60 seconds will be followed by shutdown."*), `p2-eval-board-text.txt:645-650`,
  `edge-standard-module-text.txt:215-219`, `edge-32mb-module-narrative.txt:264-274`. The Datasheet's flash-only
  circuit (`:376-378`) has no P60 pull-up and is right.
- **E-005** (`RESOLVED`, :377) — its claim row has no locator: `p2-eval-board-text.txt:680-693` (§18). The same
  §18 line *"P58 - DI/CD (data in and card detect)"* also puts card detect on P58, where the Edge guides and the
  microSD Add-on put CD/DAT3 on P60 (`edge-standard-module-text.txt:296`, `p2-microSD-addon-text.txt:99-103`).
  The guide's own pin table agrees with the ROM (`p2-eval-board-text.txt:878-884`): a kind-(i) secondary. The
  Silicon Doc row's locator moves to `silicon-doc-text.txt:4793-4796` (AUD §7 already says so). The Datasheet's
  boot figures (p.8-10, P58/MISO, P59/MOSI; viewed, not in the text capture) are a further Against side.

## Proposed corrections entries (served YAML read only to compare)

No F-NEW. One addition to an existing corrections row:

- **F-721** (`CONFIRMED`, `P2KB-CORRECTION-FINDINGS.md:208`, the served side of E-040) — two further sites its
  class search (`'flash fails\|p60: any'`) could not reach, because they write `P60=any` and "If fails":
  `architecture/serial_loader.yaml:21` (*"As the 60 s fallback window after a failed flash boot (P61=pull-up,
  P59=float)…"*) and `architecture/boot-rom/_index.yaml:166` (*"P61=up P60=any P59=f -- … If fails, program from
  serial within 60 s window. And P61=up P60=any P59=down -- … If it fails, shutdown."*; also `:161`, *"the 60 s
  fallback window after a failed flash or microSD boot"*). Class search used:
  `grep -rn -i "pull-up.\{0,30\}P60\|P60.\{0,30\}fast boot\|DI/CD\|P58.\{0,20\}data in" deliverables/ai/P2 --include=*.yaml`
  and `grep -rn -i "flash fails\|if spi flash\|If flash fails\|further serial window" deliverables/ai/P2`. Proposed
  correction: F-721's own (the P60 condition on the flash-failure fallback). Code-difference test: F-721's.
  `architecture/boot-rom/spi-flash-boot.yaml:50`, `:112` already state the P60 path.

## Gaps

No GAP-NEW. **G-040** (`OPEN`, `KNOWLEDGE-GAPS.md:68`) is the one open question on 8a's facts: the wall-clock
length of the 100 ms and 60 s windows, which every document states and the ROM counts against `rc_max =
30_000_000` (ROM:154, 434-435).

Observed, not a gap: one pin pattern appears in no document's table — P59 pulled down with no pull-up on P61 or
P60. The ROM settles it: `try_serial` finds the pull-down and `serial_done` shuts the chip down with no SPI
program (ROM:236-238, 321-332, 758-765). No document states a value for it, so nothing conflicts.

## Rulings applied

- **Edge Mini P58-P61, flash against microSD (the audit's recorded item,
  `edge-mini-breakout-complete-extraction-audit-2026-11-27.md:135`):** AGREE with a note, **not filed**. MINI:283-289
  names only the flash roles; EC:362-368 and EC32:467-481 add the microSD roles. Every role MINI names is right
  (ROM:135-138), so it is a list's incompleteness with no wrong value. The Breadboard (BB:302-314) and the
  Breakout (BO:349-361, dated 03/01/2023, after the module's Rev C) carry the same short list; same ruling. Whether
  the Mini's case is also an edition gap cannot be settled: the formal set gives no date for Edge Rev C.
- **Different precision is AGREE with a note:** boot start (HM:264 3 ms + 2 ms; DS:436 "within 5 ms"); PRNG seeding
  (DS:96, SPEC:57 against SD:2854); P62/P63 named without direction (DS:450-451).
- **List incompleteness:** SPEC:21 names no serial boot; USD and SPEC state SD boot without a selection
  procedure, so E-014 is not set against them (pairs 4, 14, 60).
- **A second document with the same slip is a further side:** E-040's board and Datasheet sides; documents sharing a
  slip are not set against each other (pairs 2, 6, 28, 32, 42, 70, 91).
