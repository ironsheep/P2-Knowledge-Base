# P2 ROM Booter — Complete Extraction Audit (audit of record)

**Source:** `rom_booter_v33_01j.lst` — the assembly listing of the Propeller 2 **silicon** boot ROM
(`ver = "G"`, *Prop2 Silicon v2*, listing line 131), hub `$FC000..$FFFFF`. 7,356 lines.
**Lineage only:** `ROM_Booter.lst` — the 2018 **FPGA** build of the same source (`ver = "A"`,
*Prop123-A9 / BeMicro-A9*, 7,296 lines). F-421 (RESOLVED, `engineering/operations/correction-sweeps/2026-10-11-mcp-validation-P2KB-CORRECTION-FINDINGS-archive.md:818`)
is the finding that separated the two; its 2026-10-07 correction is the ruling used here: the FPGA
listing is an earlier revision and an FPGA target, never evidence of what the silicon does.
**Ingestion:** first audit of record for this source. Prior status on the dashboard: files on disk,
no audit, no cross-source pass.
**Audit date:** 2026-11-27.

**Line-number convention.** `v33_01j:NNN` is a line of `rom_booter_v33_01j.lst`; `fpga:NNN` is a line
of `ROM_Booter.lst`. A line number read from the source-column copies equals the same line of the
`.lst` (the column cut keeps lines). Every row in §3, §4 and §6 that states a boot behaviour carries a
`v33_01j:` reference. A claim whose only reference is `fpga:` is not a fact about the chip; §10 checks
that none exists.

---

## 0. What this source is, and the trust it carries

- The listing *is* the ROM source as assembled for silicon: addresses, opcodes and source text side
  by side. It is Parallax's running boot code (authoritative-source tier per `AUTHORITATIVE-SOURCES.md`
  for *what the ROM does*). It is not a bench result: no EF is cited in this audit, and behaviour read
  from code is stated as read from code.
- `rom-booter-narrative.txt` is a **lead, not a source**. It is our own generated summary (commit
  `9fcf7d849`, "Complete narrative text generation for all P2 sources"; F-403 records it as such). §5
  tests each facility it names against the listing.
- `rom-facility-map.md`, `rom-monitor-command-grammar.md`, `taqoz-rom-dictionary.md` and
  `romdict-data.json` (2026-09-10) are our derivations from `v33_01j`. They are not re-derived here;
  §11 lists the anchors that were re-read.
- The listing opens (lines 1-112) with a "Load new ROM" routine assembled at hub `$00000` (`org`, line
  99). Its own comment (lines 4-8) describes it as an FPGA-board facility. It is outside the
  `$FC000` ROM image (`orgh $FC000`, line 163) and is not treated as a boot path.

## 1. Artifact inventory

| File | Lines (`wc -l`) | Role |
|---|---|---|
| `rom_booter_v33_01j.lst` | 7,356 | silicon ROM listing; the subject |
| `ROM_Booter.lst` | 7,296 | FPGA build, lineage only |
| `rom-booter-narrative.txt` | 85 | generated narrative; lead |
| `rom-facility-map.md`, `rom-monitor-command-grammar.md`, `taqoz-rom-dictionary.md`, `romdict-data.json` | — | derived 2026-09-10 |

Passes: content (the listing is the artifact; there is no text capture to make), code examples
(none extracted: the listing is the code, and no example block was compiled), images (none), validation
(§3-§5), cross-source and conflicts (§6, §7), registration (§8, §9; the dashboard, lineage and register
edits are the maintainer's).

## 2. Method

- The boot paths in §3 were read line by line from `v33_01j` with the Read tool, in the order the code
  runs: cog init (`:163-306`), cog code (`:314-369`), autobaud and receive ISRs (`:378-423`), LUT code
  (`:498-802`), SD code (`:996-1657`), Monitor entry and dispatch (`:1706-2336`), TAQOZ entry
  (`:2489-2529`).
- FPGA-versus-silicon: both listings had CR stripped and columns 1-19 (address and opcode) cut, so a
  hunk is a change of source text, not of addresses that shift with it. The command run was
  `diff -w <FPGA copy> <silicon copy>` (whitespace-insensitive). Because the cut removes opcodes, a change
  that exists only in an encoded value (for example a constant that is computed from an equate) is
  seen in this audit by reading the `.lst` opcode column at the cited line, not from the diff.
- Searches for absence (§5) are one `grep` per term group on `v33_01j`, each with a control that finds
  a known instance.

## 3. Boot path of `rom_booter_v33_01j` — claims, each with its line

Pin names follow the listing: `spi_cs` = P61 (also `sd_ck`), `spi_ck` = P60 (also `sd_cs`), `spi_di` =
P59 (also `sd_di`), `spi_do` = P58 (also `sd_do`), `rx_pin` = P63, `tx_pin` = P62
(`v33_01j:133-138`, `:825-828`). "Pull-up" means the result of the ROM's own test (B09).

| ID | Claim | v33_01j lines |
|---|---|---|
| B01 | The ROM image starts at hub `$FC000` (`orgh $FC000`, then cog `org`); cog 0 runs it first. | v33_01j:163-164 |
| B02 | The booter seeds the PRNG 50 times, each time with 31 bits sampled from P63 in ADC calibration mode (`wrpin ##$00100000,#rx_pin`), each seed applied by `hubset` with bit 31 set; P63 is returned to normal mode (`wrpin #0,#rx_pin`) afterwards. | v33_01j:169-183 |
| B03 | Cog code is moved from the ROM into cog `$100` and LUT code into LUT `$010`. | v33_01j:143, 148, 188-194 |
| B04 | A 256-byte base64 table is built at hub `$00000` (filled `$FF`, then `A-Z` -> `$00..$19`, `a-z` -> `$1A..$33`, `0-9` -> `$34..$3D`, `+` -> `$3E`, `/` -> `$3F`) and loaded into cog `$180`. | v33_01j:144, 199-215, 296-304 |
| B05 | First test: pull-up on P59 -> go to the serial loader (`reset_serial`); no SPI or SD attempt. | v33_01j:218-221 |
| B06 | Second test: pull-up on P61 -> `try_spi`. | v33_01j:224-227 |
| B07 | Third test: pull-up on P60 -> SD boot (`_start_sdcard`, hub `$FC560`). | v33_01j:230-233, 1008 |
| B08 | None of the three: `try_serial`. | v33_01j:236-238 |
| B09 | The pull-up test is: drive the pin low, wait >1 us (30 clocks), float it, wait >5 us (150 clocks), sample (C = 1 if it read high). The pull-down test is the same routine entered after the pin was driven high. | v33_01j:339-343, 329-330 |
| B10 | SPI flash preamble: CS high, CK low, command bits all 1s; "exit-quad" (2 and 8 clocks) and "exit-dual" (16 clocks) sequences; reset-enable `$66`, reset `$99`, a 50 us wait (`rc_max/20_000`), write-disable `$04`, then read-status `$05` repeatedly. | v33_01j:243-260 |
| B11 | If the status shows WEL set the ROM concludes there is no SPI memory (fail); if BUSY is set it waits. | v33_01j:261-265 |
| B12 | The SPI read is one 32-bit command: `$03` followed by a 24-bit address of 0 (`mov pa,#32`, `callpb #$03`); it reads `$400` bytes (1,024) into hub from `$00000`. Single-bit SPI throughout. | v33_01j:267-274, 363-369 |
| B13 | The SPI image is accepted when the 32-bit sum of its first `$100` longs equals "Prop" (`$706F7250`); acceptance sets the `spi_ok` flag. | v33_01j:276-282, 451 |
| B14 | If SPI fails: pull-up on P60 -> SD boot; otherwise `try_serial`. | v33_01j:286-291 |
| B15 | `try_serial`: with no SPI program P61 and P60 are floated; with an SPI program the first 256 longs are moved to cog `$000..$0FF`. | v33_01j:321-327 |
| B16 | `try_serial` then drives P59 high and tests for a pull-down: pull-down -> `serial_done` (run the SPI program if `spi_ok`, else shut down); no pull-down -> serial loader. | v33_01j:329-334 |
| B17 | `serial_done` resets the loader's smart pins; if `spi_ok` it jumps to cog `$000` (`jmp #0`); otherwise `shut_down`: `cogid`, `hubset #1` (the listing's comment: "set 20KHz oscillator"), `cogstop`. | v33_01j:758-765 |
| B18 | Serial loader set-up: smart pins P0 and P1 are configured to time P63 (`rx_ths = 1`, `rx_tne = 0`); P63 is an asynchronous receiver (always input), P62 an asynchronous transmitter; the autobaud ISR is installed on interrupt 1. | v33_01j:139-140, 438-440, 504-529 |
| B19 | Autobaud: the ISR measures a `$3E` (">") as fall-to-fall 7 bit times and high 5 bit times (within a tolerance), computes the bit period, sets the word size to 8 bits and writes both P63 and P62 baud registers, then switches to the receive ISR; the receive ISR re-calibrates on every ">" and queues all other bytes in a LUT circular buffer, so ">" is never passed to the command parser. | v33_01j:372-423, 426-429 |
| B20 | Windows: one serial timeout is `timeout_per = rc_max/10` (100 ms at the listing's `rc_max` of 30 MHz); the budget is `timeout_cnt = 600` of them (60 s). `timeout_cnt` is set once and decremented only at the timeout handler; no line reloads it. | v33_01j:154, 434-435, 742-752 |
| B21 | With an SPI program present and no command begun (`cmd_on` clear) the first 100 ms timeout falls to `serial_done`, so the SPI program runs; once a command keyword has matched, the full 60 s budget applies. With no SPI program the loader waits the full budget, then `serial_done` shuts the chip down. | v33_01j:672, 750-752, 758-765 |
| B22 | Loader commands: ESC (`$1B`) -> TAQOZ; Ctrl-D (`$04`) -> Monitor; the keywords "Prop" + `_Txt`, `_Hex`, `_Clk`, `_Chk`. | v33_01j:541-563 |
| B23 | `Prop_Chk` answers CR LF "Prop_Ver " + `ver` + CR LF, with `ver = "G"`. | v33_01j:131, 448, 568-573 |
| B24 | Every command takes INA/INB mask and data pairs and is ignored when `(INA & mask) <> data` or likewise for INB; a non-zero mask makes P62 float on high (open-drain style). | v33_01j:437, 672-693 |
| B25 | `Prop_Clk`: acknowledges with ".", clears the non-clock bits, applies the setting with the low two (mode) bits cleared (RCFAST mode), waits `rc_max/200` clocks (5 ms at 30 MHz), applies the full setting, and restarts the serial loader. | v33_01j:578-597 |
| B26 | `Prop_Txt` (base64) and `Prop_Hex` load bytes into hub from `$00000` and add each into a checksum. Whitespace is TAB, LF, CR, SPACE and "=". | v33_01j:462-463, 602-644, 693 |
| B27 | After the data, "~" runs the program with no check; "?" tests the checksum against "Prop", answers "." (ok) or "!" (error) and, on error, waits for another command; running is `coginit #0,#$00000` after the smart pins are reset. Any other terminator returns to waiting for a command. | v33_01j:649-667 |
| B28 | SD boot entry `_Start_SDcard` (hub `$FC560`): `skiprun = 0`; `_SDcard_Init0`; read the directory; read and run the file; on any failure `_releaseDO` then `jmp #try_serial`. | v33_01j:1008-1014 |
| B29 | SD pins: clock P61, chip select P60, card input P59 (output from P2), card output P58 (input to P2). | v33_01j:825-828, 1637-1642 |
| B30 | SD wake-up: CS high, CK low, DI high, then 192 half-periods of 5 us (96 clocks at 100 kHz at 20 MHz, against the listing's ">74 clocks" note). | v33_01j:1043, 1054-1062 |
| B31 | CMD0 (CRC `$95`), up to 10 tries; the response timer starts at 10 ms, and is extended by 1 s once CMD0 answers. | v33_01j:1066-1085 |
| B32 | CMD8 (arg `$1AA`, CRC `$87`): R7 low 12 bits must equal `$1AA` (SDV2); reply `$05` (illegal command) selects SDV1; any other reply fails. | v33_01j:1093-1111 |
| B33 | CMD55 + ACMD41 (argument `$40000000` for SDV2, `0` for SDV1) repeats while the card answers idle (`$01`); there is no counter on that loop, and the response timer is consulted only while waiting for a non-`$FF` byte. | v33_01j:1116-1134, 1599-1607 |
| B34 | SDV2 reads OCR (CMD58): CCS (bit 30) set selects block addressing (`blocksh = 0`), clear selects byte addressing (`blocksh = 9`); SDV1 is byte addressing. | v33_01j:1136-1152 |
| B35 | CMD16 sets a 512-byte block; the command repeats while the card answers idle, with no counter. | v33_01j:1159-1166 |
| B36 | CMD9 (CSD) and CMD10 (CID) are read into hub `$00000`. | v33_01j:1168-1183 |
| B37 | MBR (sector 0) is read, then: when `skiprun = 0` the sector is tested for the loader signature (B44) before the partition table is validated. | v33_01j:1201-1204 |
| B38 | MBR validation: partition-0 state `$00` or `$80`; partition type `$0C` or `$0B` (FAT32; exFAT `$07` is commented "Do not allow!!!"); signature word `$AA55` as read (`$55AA` on disk). | v33_01j:1214-1230, 1223 |
| B39 | Volume start (`vol_begin`) and partition size are taken from partition 0 at `+$08` and `+$0C`; the volume sector is read; with `skiprun = 0` it too is tested for the loader signature. | v33_01j:1238-1254 |
| B40 | Volume validation: 512 bytes per sector, sectors per cluster (kept as a shift), reserved sectors, exactly 2 FATs, sectors per FAT, FSI sector, signature `$AA55`; `fat_begin` and `dir_begin` are computed (`dir_begin = fat_begin + 2 x sectors per FAT`). | v33_01j:1269-1302 |
| B41 | FSI validation: "RRaA" at `+0`, "rrAa" at `+$1E4`, signature at `+$1FE`; the FAT sector is read with nothing validated. | v33_01j:1308-1339 |
| B42 | The SD boot file is `_BOOT_P2.BIX`; if absent, `_BOOT_P2.BIY` (8.3 names, entered as three 4-character longs). | v33_01j:922-925, 1360-1372 |
| B43 | Directory search covers the first cluster of the root directory only (`decod _sectors,clustersh`); a zero first long ends the scan; an entry matches on the 11-character name and on the attribute mask `$D8` (bits 7,6,4,3 must be clear). | v33_01j:1386-1426 |
| B44 | Loader signature: the long at sector offset `$17C` equal to "Prop" -> load 128 longs (the sector) into cog `$000` and run at `$020`; equal to "ProP" -> take the start sector from `+$174` and the length from `+$178` and load that as a file. | v33_01j:1452-1465, 1496-1503 |
| B45 | File load: the size is capped at `max_size = (512-16) x 1024` bytes (507,904) and rounded up to sectors; sectors are read from `dat_begin`; no checksum or CRC is applied to a file. | v33_01j:933, 1480-1492, 1558 |
| B46 | Launch (`_success80`): `_releaseDO` first; a file (NZ) copies `cog_len` = 496 longs to cog `$000` and jumps to `$000`; a signature hit (Z) copies 128 longs and jumps to `$020`. | v33_01j:936-937, 1496-1503 |
| B47 | `_releaseDO`: CS high, one `$FF` byte (8 clocks), then DIRB bits for P58-P61 cleared (`andn dirb,##($F<<26)`), the four pins tristated; flags are restored by `ret wcz`. | v33_01j:1651-1655 |
| B48 | Sector read (CMD17): the sector number is shifted left by `blocksh`; the ROM waits for the `$FE` token, reads 512 bytes, then reads two CRC16 bytes and **does not check them** (the listing's note: "CRC16 not checked"); a non-zero R1 or a token other than `$FE` returns NZ. | v33_01j:1521-1561 |
| B49 | All 13 SD failure exits (`_fail_pullup`, `_fail00`, `_fail98`, `_fail08`, `_fail55`, `_fail41`, `_fail58`, `_fail16`, `_fail09`, `_fail10`, `_fail_mbr`, `_fail_vol`, `_fail_fsi`) are labels on one instruction at hub `$FC7F8`, which returns with C = 1 and Z = 0. | v33_01j:1341-1354 |
| B50 | The Monitor is entered from the loader on Ctrl-D (`_Start_Monitor`, hub `$FCA88`); its banner is "P2-MONITOR V1.3". | v33_01j:544-545, 1719, 2366 |
| B51 | Monitor dispatch: `<cr>` repeats the last list, ESC enters TAQOZ, `L`/`R` load/run an SD file, `Q` returns, `-` lists, `:` downloads, `G` calls an address (a call to `$FC000` first waits 1 ms and issues `hubset ##$1000_0000`, a reboot). | v33_01j:2077-2102, 2148-2157 |
| B52 | TAQOZ is entered from the loader on ESC or from the Monitor: it copies the ROM (`$1000` longs from `_HUBROM` = `$FC000`) to hub `$C000`, then `coginit #0,##@RESET`; TAQOZ Ctrl-D returns to the Monitor. | v33_01j:541-542, 843, 2088-2089, 2495-2521, 3616-3617, 4610-4611 |
| B53 | The Prop_Chk response letter, the 60 s and 100 ms windows, the pin tests and the SD/SPI/serial order above hold for the ROM only at the listing's timing assumptions: windows are counts of clocks derived from `rc_max = 30_000_000`, the SD clock uses a 20 MHz constant, and the pull-up test uses 30-clocks-per-microsecond. The two assumptions are not reconciled in the listing. | v33_01j:154, 434-435, 818, 1059, 339-342 |

## 4. FPGA versus silicon — the comparison, re-run

### 4.1 Measurements

| Measurement | Command | Result |
|---|---|---|
| hunks | `diff -w` on the two source-column copies, with a group format printing one line per hunk | **126** |
| lines removed from the FPGA listing | the same run, summed | **188** |
| lines added in the silicon listing | the same run, summed | **248** |
| net | 7,356 - 7,296 | 60 (= 248 - 188) |
| region split | hunk positions | booter and SD code, hunks 1-47 (fpga up to `:1629`): 84 removed, 113 added; Monitor, hunks 48-52: 6 removed, 4 added; TAQOZ, hunks 53-126 (fpga from `:2355`): 98 removed, 131 added |

The first hunk is `86a87,93`: lines 1-86, which hold the 2018 changelog (`v33_01j:11-86`), are identical in
both builds. F-421's figure of 835 hunks was measured on whole lines (addresses and opcodes
included, after CRLF normalisation, per its own text); the two numbers are not comparable and the
835 is not reproduced here.

### 4.2 The expected changes, each confirmed or corrected from the re-run

| ID | Expected change | Verdict | Evidence |
|---|---|---|---|
| C01 | SD pull-up test done by drive / float / test | **Confirmed, narrowed.** In silicon the test is inline (`drvl #sd_cs`, `waitx #30*1`, `fltl`, `waitx #30*5`, `testp`) and sits only in `_SDcard_Init1`, used by `_Run_SDfile` and `_Load_SDfile`. `_Start_SDcard` enters at `_SDcard_Init0` and has no pull-up test (the ROM already tested P60 before jumping, B07/B14). The FPGA `_SDcard_Init` ran the test for every entry (`call #@check_pullup` between `push pa` and `pop pa`). | v33_01j:1008-1009, 1045-1053; fpga:997, 1037-1042 |
| C02 | `_SDcard_Init0` and `_SDcard_Init1` | **Confirmed.** `Init1` sets `skiprun = 1`, tests, and falls into `Init0`, which runs CMD0 to CMD10 and falls through into the MBR/VOL/FSI/FAT read; the FPGA `_SDcard_Init` ended after CSD/CID and was followed by separate `_readMBR` and `_readMBR1` entries. The changelog says so: "combine _SDcard_Init & _readMBR". | v33_01j:89, 1045-1053, 1185-1201; fpga:1037, 1192-1193 |
| C03 | `_releaseDO` | **Confirmed, new.** Absent from the FPGA listing; silicon has the body and three call sites (after an SD failure before `try_serial`, after `_readFILE` in `_Run_SDfile`, and at launch). | v33_01j:1013, 1021, 1497, 1651-1655 |
| C04 | The timeout fix | **Confirmed.** `cmp replyR1,timeout wc` (c if below) with a `jmp #@_fail '90` is replaced by `cmpm timeout,replyR1 wc` (comment: "c if timeout < replyR1") and an inline `_RET_ MODCZ _set,_clr wcz`. CMPM sets C to the MSB of the difference (`p2-instructions-csv` row for CMPM), a wrap-safe compare; the listing's changelog says only "fix timeout bug" (line 92), so the wrap-around reason is our reading of the two instructions, not the listing's statement. | v33_01j:92, 1604-1607; fpga:1584-1587 |
| C05 | Named fail exits | **Confirmed, with a correction.** The names are labels only: 13 labels stacked on one return instruction, the same behaviour as the FPGA's single `_fail`. The FPGA had 18 `jmp #@_fail` sites tagged by comment (`'00`, `'98`, ...); silicon has 17 `jmp #@_fail*` sites: two new exits (`_fail09`, `_fail10`, after CSD and CID) and three FPGA sites (`'17`, `'97`, `'90`) turned into plain returns (`if_nz RET` at the two read-block checks, the inline return in the timeout path). | v33_01j:1176, 1183, 1341-1354, 1546, 1550, 1607; fpga:1525, 1529, 1586, 1628 (counted with `grep -c "jmp +#@_fail"`: 17 against 18) |
| C06 | Monitor V1.0 -> V1.3 | **Confirmed** for the banner string. | v33_01j:2366; fpga:2338 |
| C07 | Monitor: download `-` becomes `:`; list `addr - [addr] [L]` | **Corrected.** The change is to the command-summary **comment** only. The dispatch code is the same in both builds: `"-"` -> `_Cmd_List`, `":"` -> `_Download` (the FPGA already dispatched on `":"`, `fpga:2069-2071`); no hunk touches the dispatch. The FPGA's comment was stale. A third comment edit adds "(case sensitive)" to the `R` line. | v33_01j:1674-1678, 2097-2100; fpga:1645-1649, 2069-2071 |
| C08 | TAQOZ edits | **Confirmed**, 74 hunks; see the accounting in §4.3 (version `1_0` -> `1_1`, build stamp `180530_0135` -> `190219_1900`, name `"142 "` -> `"v33h"`; smart-pin words; serial receive ISR; SPI words; and others). | v33_01j:2527-2529; fpga:2498-2500 |
| C09 | The 20 MHz constants | **Confirmed, with scope.** TAQOZ `sys_clk` goes from 80,000,000 to 20,000,000 (the active line still carries the comment "FPGA"; the RCFAST line `23_000_000` is commented out), which changes the assembled values of the TAQOZ constants: `CLKHZ` `$04C4B400` -> `$01312D00`, `CLKKHZ` `$00013880` -> `$00004E20`, `CLKMHZ` `$00000050` -> `$00000014`, the `ms` constant `$00013880` -> `$00004E20`, `pinticks` `$00000050` -> `$00000014` (read from the opcode columns; the diff cannot show them). In the booter, `delay5us` becomes the literal `(20_000_000 / 100_000 / 2) - 2` = 98 and the three CON equates `_clockmax`, `_clockfreq`, `_clockfpga` are commented out; those equates were defined and never referenced in the FPGA listing (only their definitions match a search, `fpga:801-803`). | v33_01j:809-811, 818, 2390, 2739-2743, 3294, 5279; fpga:801-803, 808, 2361, 2704-2708, 3259, 5240 |

### 4.3 Accounting for all 126 hunks

Hunks are named by the normal-diff header (`fpga-range` letter `silicon-range`; `a` add, `d` delete, `c` change).

| Group | Hunks | Change |
|---|---|---|
| Header and changelog | `86a87,93`, `118c125`, `123a131` | seven 2019 changelog lines (v33_01a to 01j); `ver = "A"` commented out; `ver = "G"` added (v33_01j:87-93, 125, 131) |
| Booter CON block | `801,803c809,811`, `804a813,814`, `808c818,819` | clock equates commented; `_1us` added; `delay5us` literal (v33_01j:809-819) |
| Cog variable | `853c864` | reserved `spare` becomes `_AA55` (v33_01j:864) |
| SD entry points | `997,999c1008,1009`, `1002a1013`, `1005,1007c1016`, `1009,1010c1018,1021`, `1013,1015c1024`, `1017,1019c1026,1027` | `_Start_SDcard`, `_Run_SDfile`, `_Load_SDfile` rewritten to call `Init0`/`Init1`, a shared `_Loadit`, `_releaseDO` calls (v33_01j:1008-1027) |
| SD initialisation | `1037,1042c1045,1051`, `1043a1053`, `1048,1053c1058,1062`, `1074,1075c1083`, `1077c1085` | pull-up test inline in `Init1`; `Init0` label; 192-toggle loop becomes a `rep` block; `waitx #delay5us`; `_fail00` (v33_01j:1045-1085) |
| Named exits in the command path | `1097c1105`, `1101c1109`, `1113c1121`, `1126c1134`, `1141c1149`, `1158c1166` | `_fail98`, `_fail08`, `_fail55`, `_fail41`, `_fail58`, `_fail16` |
| New exits, section seam | `1167a1176`, `1173a1183`, `1175,1176c1185`, `1178c1187`, `1192,1193c1201` | `_fail09`, `_fail10`; the early `_RET_` after CID becomes "fall thru"; heading "VBR" -> "VOL"; `_readMBR1` entry removed, `._readMBR` local label (v33_01j:1176, 1183, 1185-1201) |
| MBR, VOL, FSI validation | `1209,1211c1217,1218`, `1215,1217c1222,1224`, `1220c1227`, `1222c1229,1230`, `1267c1275`, `1280c1288`, `1293,1295c1301,1302`, `1305c1312`, `1319,1321c1326,1327` | `and ... #$7F wz` merged with the compare; type comments ("FAT32(CHS)", "exFAT/NTFS"); the `$AA55` constant held in `_AA55`; `_fail_mbr`, `_fail_vol`, `_fail_fsi`; FSI comment "RRaR" -> "RRaA" (v33_01j:1217-1327) |
| Fail block | `1334a1341,1355` | 13 stacked labels and one return (v33_01j:1341-1354) |
| Directory scan | `1387,1388c1408` | `rdlong ... wz` replaces `rdlong` + `cmp #0 wz` (v33_01j:1408) |
| Launch and returns | `1475,1483c1495,1503`, `1486a1507`, `1508c1529`, `1525c1546`, `1529c1550` | one `_success80` replaces two launch routines (NZ 496 longs to `$000`, Z 128 longs to `$020`); returns carry NZ (v33_01j:1495-1503, 1529, 1546, 1550) |
| Timeout and exit | `1584,1587c1605,1608`, `1627,1629c1648,1658` | CMPM timeout; `_fail` body replaced by `_releaseDO` and a `spare long 0` (v33_01j:1605-1607, 1648-1657) |
| Monitor | `1645,1646c1674,1675`, `1649c1678`, `1798d1826`, `2338c2366`, `2342d2369` | command-summary comments, banner "V1.3", one comment and one blank removed (v33_01j:1674-1678, 1826, 2366) |
| TAQOZ constants and version | `2355a2383`, `2361,2362c2389,2391`, `2498,2500c2527,2529` | commented `lastkey`; `sys_clk` 20 MHz; version, stamp, name (v33_01j:2383, 2389-2391, 2527-2529) |
| TAQOZ smart-pin words | `2599d2627`, `2601,2607d2628`, `2615a2637,2638`, `2618c2641`, `2620,2621c2643,2646`, `2626c2651`, `2633,2635c2658,2664`, `2639a2669`, `2642,2644c2672,2674`, `2648c2678,2681`, `2651c2684,2685`, `2652a2687`, `2655c2690` | `WRFNC` added, `MUTE`/`SETNCO`/`PW`/`HILO` rebuilt on it; `NCOCNT` rewritten around `CLKHZ` with `UMDIV`; `PWM` and `SAW` swap their mode bytes (`$52`/`$50`); `ns` redefined; a garbled field comment (fpga:2601-2607) removed (v33_01j:2641-2690) |
| TAQOZ literals | `2700,2701c2735,2736`, `3256c3291`, `4010c4043`, `4014c4047`, `4018c4051` | the `W1000` constant commented out, uses become `w+1000` (v33_01j:2735, 3291, 4043, 4047, 4051) |
| TAQOZ console and kernel text | `3542c3577`, `3594,3595c3629,3630`, `3658c3693`, `3660c3695`, `3662c3697`, `3726,3729c3761`, `3737,3738c3769`, `3742,3743c3773`, `3745c3775`, `3795,3796c3825,3827`, `3834c3865,3866`, `3839,3840c3871,3873`, `3842c3875`, `4291c4324` | dash rule 64 -> 79; cold-start key `^Z` -> `^K`; idle delay removed; `UNTIL` offset `+11` -> `+09`; start-up banner word order; prompt, name display, `KEY` -> `WKEY`; `SDRDBK` gains a `DROP` (v33_01j:3577-3875, 4324) |
| TAQOZ serial receive | `4528c4561`, `4542a4576`, `4544,4546c4578,4580`, `4549c4583,4585`, `4550a4587,4588`, `4553c4591,4592`, `4558,4559c4597` | scratch register `fz` -> `rxz`; four-ESC sequence now `coginit #0,#0`; new four-`^Z` sequence reboots the chip with `hubset` of `$1000_0000` (`decod rxz,#28`); each received byte also written to `lastkey` (v33_01j:4561-4597) |
| TAQOZ block comments and variables | `4900c4938`, `4910d4947`, `4926a4964,4965`, `5234d5272`, `5236a5275`, `5248c5287`, `5264d5302`, `5266c5304`, `5267a5306` | a code block placed inside `{ }`; `depth` moved; `fz` -> `rxz`; `limit1`/`limit2` reordered (v33_01j:4938-5306) |
| TAQOZ pin wait and SPI words | `5938a5978`, `5943a5984,5989`, `6014,6015c6060,6061`, `6019a6066`, `6020a6068`, `6021a6070`, `6023,6024c6072`, `6027a6076,6077`, `6032c6082,6083`, `6033a6085`, `6034a6087`, `6039,6040c6092,6094`, `6041a6096`, `6043,6050c6098,6102`, `6053,6060c6105,6106`, `6070,6072c6116,6120`, `6074a6123`, `6076c6125,6135`, `6078c6137,6138` | `WAITPIN` added; `SPI>BUF`, `SPIRD`, `SPITX`, `SPIWR`, `SPICE` rewritten (extra `nop`s, `SPITX8` subroutine, `drvl sck`, `ret` instead of a jump to `DROP`, `SPICE` drives `ss` and `sck`); word order moved (v33_01j:5978-6138) |
| Closing | `7094d7153`, `7097a7157`, `7277a7338`, `7296d7356` | a closing brace moved; a comment added; one trailing blank (v33_01j:7157, 7338) |

Row hunk counts: header 3, CON 3, cog variable 1, SD entry points 6, SD initialisation 5, named exits 6, new
exits and seam 5, validation 9, fail block 1, directory scan 1, launch 5, timeout 2, Monitor 5, TAQOZ
constants 3, smart-pin words 13, literals 5, console and kernel 14, serial receive 7, block comments and
variables 9, pin wait and SPI 19, closing 4 = 126.

### 4.4 Text handed over for the lineage record

> **rom-booter — two listings, two build targets.** `rom_booter_v33_01j.lst` (7,356 lines; `ver = "G"`,
> *Prop2 Silicon v2*; changelog to v33_01j, February 2019) is the silicon boot ROM and the only listing
> the audit of record covers. `ROM_Booter.lst` (7,296 lines; `ver = "A"`, *Prop123-A9 / BeMicro-A9*, an
> FPGA board; changelog ends v141, 2018-05-27) is the earlier FPGA build of the same source and is
> lineage only. Lines 1-86 (the 2018 changelog) are identical; the silicon file appends the seven 2019
> v33_01a-01j entries. A whitespace-insensitive diff of the source columns (CR stripped, address and
> opcode columns cut) gives 126 hunks, 188 lines removed and 248 added (booter and SD code 84/113,
> Monitor 6/4, TAQOZ 98/131). In the booter: `_SDcard_Init` is split into `_SDcard_Init1` (adds a
> drive/float/test pull-up check; used by the Monitor's `R` and `L`) and `_SDcard_Init0` (no check; used
> by the boot path) and now runs on through the MBR/VOL/FSI/FAT read; `_releaseDO` tristates P58-P61
> after SD use and before launch; the response-timeout compare becomes `cmpm`; 13 named failure labels
> share one return; the SD clock wait is the literal 98 (20 MHz). The Monitor banner moves V1.0 ->
> V1.3 and its command-summary comment is corrected (the dispatch code is unchanged). TAQOZ moves
> v1.0 -> v1.1 (`"142 "` -> `"v33h"`, stamp 190219_1900), its clock constants move from 80 MHz to 20 MHz,
> and its smart-pin, serial-receive and SPI words are rewritten. F-421's earlier count of 835 hunks used a
> different method and is not comparable.

## 5. The narrative as a lead — each facility it names

`rom-booter-narrative.txt` has 52 bullet lines (`grep -c "^- "`). Twenty-five name a ROM facility, in five
sections: Boot Sequence Implementation (5), Boot Source Support (4), Key Features (6), Protocol
Implementation (5), Boot ROM Components (5). The other 27 describe the file (2 files present, 6 listing
contents, 3 version claims, 6 "critical for understanding" topics, 5 uses, 5 listing columns) and are not
facilities. Each facility is below with its finding in `v33_01j`.

| ID | Facility named | Finding | v33_01j lines / search |
|---|---|---|---|
| N01 | Initial chip configuration and setup | FOUND: PRNG seed, base64 table, cog and LUT code placement | v33_01j:169-215 |
| N02 | Clock configuration and PLL initialization | PARTIAL: no PLL or clock-mode set-up at boot (the ROM runs on the clock it starts with); the clock changes only on a sender's `Prop_Clk`, and `hubset #1` runs before shutdown. The only `pll` hit is a comment | v33_01j:578-597, 763, 815 |
| N03 | Memory initialization | PARTIAL: only the 256-byte base64 table at hub `$00000`; no general clearing of hub RAM | v33_01j:199-201 |
| N04 | Boot source detection and prioritization | FOUND: P59, P61, P60 tests in that order | v33_01j:218-238, 286-291 |
| N05 | Loading user code from various sources | FOUND: serial, SPI flash, SD | v33_01j:267-282, 602-667, 1008-1503 |
| N06 | Serial boot (via P63/P62) | FOUND | v33_01j:133-134, 504-515 |
| N07 | SPI flash boot (various protocols) | PARTIAL: one read protocol (`$03`, 24-bit address, single-bit SPI) behind exit-quad/exit-dual and reset preambles | v33_01j:243-274 |
| N08 | SD card boot (FAT32 support) | FOUND: FAT32 partition types `$0C`/`$0B`; exFAT refused | v33_01j:1008-1503, 1221-1223 |
| N09 | Boot source selection based on pin states | FOUND (same code as N04) | v33_01j:218-238 |
| N10 | Autobaud detection for serial boot | FOUND | v33_01j:372-423 |
| N11 | Multiple SPI flash protocols supported | ABSENT as stated. Search for `quad`, `dual`, `qspi` finds only the preamble lines 247-250 and a comment; no quad or dual read command exists. Control: the same search form finds `spi_cmd` (lines 248-250, 253-268) | search, see N07 |
| N12 | SD card file system navigation | PARTIAL: root directory, first cluster only, 8.3 names, two fixed file names; no sub-directories | v33_01j:1360-1426 |
| N13 | Checksum verification of loaded code | PARTIAL: SPI sum and serial `?` checksum are verified; the SD signature is a compare, a file load has no check, CRC16 of SD data is not checked | v33_01j:276-282, 657, 1454-1457, 1558 |
| N14 | Fallback boot options | FOUND: SPI -> SD -> serial; SD -> serial; flash-only -> shutdown | v33_01j:286-291, 1013-1014, 332-334 |
| N15 | Recovery mode support | ABSENT as a named facility. A search of the listing for `recover`, `rescue`, `failsafe`, `fail-safe`, `fallback`, `fall back`, `safe mode` returns 0 lines (control: `TAQOZ` in the same file returns 48; `retry` or `again` returns 16 lines). The serial window after a failed SPI/SD boot is the nearest behaviour | search, see N14 |
| N16 | Serial communication protocols | FOUND: four `Prop_` commands | v33_01j:550-667 |
| N17 | SPI flash communication | FOUND | v33_01j:243-282, 348-369 |
| N18 | SD card SPI mode interface | FOUND | v33_01j:1008-1657 |
| N19 | Data integrity checking | PARTIAL (see N13) | v33_01j:276-282, 657, 1558 |
| N20 | Timeout and retry mechanisms | FOUND: serial 100 ms and 60 s; SD CMD0 retries, response timers; ACMD41 and CMD16 repeats | v33_01j:434-435, 750-752, 1068-1085, 1133, 1165, 1541-1543, 1599-1607 |
| N21 | Monitor/debugger code | FOUND | v33_01j:1664-2367 |
| N22 | TAQOZ Forth interpreter | FOUND | v33_01j:2370-2529, 6174-7335 |
| N23 | Utility routines | PARTIAL: ordinary subroutines (`_HubTx`, `_HubHex`, `_HubTxString`) exist; the listing names no "utility" facility (F-403 reclassified this entry the same way) | v33_01j:1783, 1830, 1879 |
| N24 | Character font data | ABSENT. A search for `font`, `glyph` returns 0 lines (control: `TAQOZ` returns 48 in the same file) | search |
| N25 | Math tables (sin/cos/log) | ABSENT. A search for `sine`, `cosine`, `sin_`, whole-word `sin`, `cos`, `log`, and `log2`, `logarithm`, `antilog` returns 0 lines (same control) | search |

Totals: 14 found, 7 partial, 4 absent = 25. F-403 (RESOLVED,
`engineering/operations/correction-sweeps/2026-10-05-register-reconciliation-P2KB-CORRECTION-FINDINGS-archive.md:1258`)
reserved one point and it stands: absence of a symbol name in a listing is not proof that no
unlabelled data exists. What this audit adds: the listing prints each assembled byte from
`$FC000` to `enddict` at `$FFFB0` (`v33_01j:7335`), and the five section starts (`$FC000` booter,
`$FC560` SD, `$FCA78` Monitor, `$FD028` TAQOZ, `$FF466` dictionary) span `$3FB0` (16,304) bytes, so a font or
table would appear as data in the listing; the last 80 bytes (`$FFFB0..$FFFFF`) are not in the listing
(`v33_01j:7338`). Contiguity of every address between the section starts was not machine-checked.

Narrative statements that are not facilities: "ROM_Booter.lst: Primary ROM bootloader listing" is wrong
(FPGA build; F-421); the version section ("mature, production", "01j indicates minor updates", "optimized for
size to fit in ROM") is consistent with the changelog and its space comments (`v33_01j:58, 64, 88`, `87-93`).

## 6. Cross-source pass against the Silicon Doc and the Hardware Manual

Sources read (current captures only): the Silicon Doc `sources/silicon-doc/silicon-doc-text.txt`
(DOCX capture, 2026-08-26; `p2-documentation.txt` is the superseded PDF-era capture and was not read) and the
Hardware Manual `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` (named by
`SUPERSEDED-BY-2026-11-27-REEXTRACTION.md`; the boot header that the old capture had at `:272` is `:273`
here, and a footnote mark is written `^{1}`, not part of the value). SD = Silicon Doc, HM = Hardware Manual.

| ID | Statement in the documents | Listing | Result |
|---|---|---|---|
| X01 | HM:265, :273-279 — the ROM checks the boot pattern on P59-P61. | v33_01j:218-238 | agrees |
| X02 | HM:274 / SD:4749-4752 — no pull-ups: serial window 60 s. | v33_01j:236-238, 321-334, 435 | agrees |
| X03 | HM:275 / SD:4753-4756 — P59 pull-up: serial only, no flash or SD boot. | v33_01j:218-221 | agrees |
| X04 | HM:276 / SD:4758-4762 — P61 pull-up, P59 floating: serial 100 ms, then flash; on failure serial 60 s. The P60 cell is "don't care" / "ignored". | v33_01j:224-227, 332-334, 434, 750-752, 286-291 | agrees except the P60 cell: with P60 also pulled up and flash failing the ROM tries SD before serial (v33_01j:288-289). Filed as E-040 (§9.4) |
| X05 | HM:277 / SD:4763-4768 — P61 pull-up, P59 pull-down: fast boot, no serial; failure -> shutdown. | v33_01j:329-332, 758-765 | agrees, same P60 exception as X04 |
| X06 | HM:278 / SD:4769-4776 — SD, P59 floating: serial 60 s on failure. | v33_01j:230-233, 1008-1014, 321-334 | agrees |
| X07 | HM:279 / SD:4777-4784 — SD, P59 pull-down: shutdown on failure. | v33_01j:1013-1014, 329-332, 758-765 | agrees |
| X08 | HM:283 — "Built into microSD card" (the P60 pull-up). | v33_01j:230-233 | agrees: the SD choice is the P60 pull-up test |
| X09 | HM:288-291 / SD:4788-4796 — P58-P63 roles; P61/P60 swap between flash and SD. | v33_01j:133-138, 825-828 | agrees (E-005) |
| X10 | HM:306 / SD:4816 — before shutdown the ROM switches to RCSLOW (~20 kHz) and stops cog 0. | v33_01j:762-765 | agrees; "20KHz" is the listing's comment on `hubset #1` |
| X11 | HM:521 / SD:2854 — fifty PRNG seeds of 31 bits from P63 in ADC calibration mode. | v33_01j:169-183 | agrees |
| X12 | SD:4799-4812 — SPI: first 1,024 bytes (256 longs), 32-bit sum equal "Prop" (`$706F7250`), copy to cog `$000..$0FF`; 100 ms with no command -> run; 60 s serial load -> `COGINIT #0,#0`. | v33_01j:267-282, 326-327, 750-760, 667 | agrees |
| X13 | SD:4805-4806, :4827 — run the SPI program on a P60 pull-up. | v33_01j:329-334 | conflict, already filed as E-029 (§7) |
| X14 | SD:4799-4816 omits SD boot. | v33_01j:230-233, 1008-1014 | conflict, already filed as E-014 (§7) |
| X15 | HM:1593 — "The signal should be inverted ... data bits are high for 0". | v33_01j:374-375, 512 | conflict, already filed as E-030 |
| X16 | HM:1594 / SD:4823 — autobaud from every ">" (`$3E`); the first command needs "> "; ">" is not passed to the parser. | v33_01j:372-423, 414-417 | agrees |
| X17 | HM:1595 / SD:4825 — P62 driven continuously, open-drain when an INA/INB mask is non-zero. | v33_01j:437, 675 | agrees |
| X18 | HM:1596 / SD:4827 — serial loader active within 15 ms of reset. | not in the listing | not checkable from the listing |
| X19 | HM:1601 / SD:4831-4835 — whitespace set TAB, LF, CR, SPACE, "=". | v33_01j:462-463 | agrees (bits 9, 10, 13 and 0, 29 of the two masks) |
| X20 | HM:1605-1618 / SD:4838-4856 — four commands `Prop_Chk`, `Prop_Clk`, `Prop_Hex`, `Prop_Txt`; each ends `?` or `~`. | v33_01j:550-563, 649-667 | agrees |
| X21 | HM:1624 / SD:4859 — P0 and P1 are smart pins monitoring P63 for autobaud, so INA[1:0] cannot carry an ID. | v33_01j:139-140, 438-440, 517-523 | agrees |
| X22 | HM:1627 / SD:4859 — keywords contain "_", which is not base64. | v33_01j:203-212, 550-563 | agrees (the table fills only letters, digits, `+`, `/`) |
| X23 | HM:1628 / SD:4861 — an unexpected character aborts the command and the loader waits. | v33_01j:580-581, 654-655, 677, 683 | agrees |
| X24 | HM:1632-1635 / SD:4863-4868 — `Prop_Chk` answers CR LF "Prop_Ver G" CR LF on Rev B/C silicon. | v33_01j:131, 448 | agrees |
| X25 | HM:1641-1646 / SD:4870-4881 — `Prop_Clk`: ".", RCFAST first, set config, ~5 ms, enable the mode. | v33_01j:578-597 | agrees; 5 ms is `rc_max/200` clocks (v33_01j:592) |
| X26 | HM:1667-1668 / SD:4902-4906 — `?` verifies and answers ./!, `~` skips; run is `COGINIT #0,#0`. | v33_01j:649-667 | agrees |
| X27 | HM:1749, 1773 / SD:194-195 — Monitor on "> " then Ctrl-D; TAQOZ on "> " then ESC. | v33_01j:541-545 | agrees |
| X28 | HM:1750-1760 — the Monitor example `000-010L` lists cog `$000..$00F` as `FF800800 FC0C003F F606C832 FCDC041F / FD747E40 F0A6CA01 F426CA1F FD62CA00 / FB6EC9FA FC0C003F FD64C428 FF0007E0 / FB06012C FD655229 FF0007E1 FB0420B8`. | v33_01j:169-194 (the first sixteen opcodes) | agrees, all 16 longs equal the listing's opcodes: the dump is the booter's own cog init code, the listing is the silicon ROM |
| X29 | HM:1761-1765 — the first hub bytes read `FFFFFFFF` ... | v33_01j:199-201 | agrees (hub `$00000..` is the base64 table, `$FF` at control-character indexes) |
| X30 | HM:1768, 1780 — ESC then Enter leaves the Monitor for TAQOZ; Ctrl-D in TAQOZ returns to the Monitor. | v33_01j:2088-2089, 3616-3617, 4610-4611 | agrees |
| X31 | HM:310 / SD:2860-2864 — `HUBSET #$1000_0000` reboots. | v33_01j:2150-2154, 4587-4588 | agrees (the ROM uses it itself) |
| X32 | HM:596-599 / SD:2613, 2724 — RCFAST is "20 MHz+", designed to run at least 20 MHz worst case. | v33_01j:154, 434-435, 592, 1059 | no conflict; a gap (§9, G-new-2): the listing derives its windows from `rc_max = 30_000_000` |

Not in the two documents and read only from the listing: the SD boot file names, the MBR/VOL loader
signature at `$17C` and its "ProP" file-descriptor form, the root-directory-only search, the
ACMD41/CMD16 loops without a counter, the missing CRC16 check, and the SD and SPI path detail below
the pin table (B28-B49).

## 7. Re-check of the entries that already use this listing as evidence

Each entry was re-located by its ID and its status read there on 2026-11-27.

| Entry | Status and line | Result against this audit |
|---|---|---|
| E-005 | RESOLVED, `SOURCE-ERRATA.md:215` | Holds. The pin equates are at `v33_01j:135-138` (P61 `spi_cs` also `sd_ck`, P60 `spi_ck` also `sd_cs`, P59 `spi_di` also `sd_di`, P58 `spi_do` also `sd_do`); the SD data lines are P59 out and P58 in (`v33_01j:1638, 1642`). The entry's third row names `silicon-doc/p2-documentation.txt:9281-9302` (the superseded capture); the current capture holds the same table at `silicon-doc-text.txt:4788-4796` |
| E-014 | CONFIRMED, `SOURCE-ERRATA.md:514` | Holds. The Silicon Doc steps `silicon-doc-text.txt:4799-4816` carry no SD path; the listing's SD path is `v33_01j:230-233, 288-289, 1008-1014`. Two locators move: the Hardware Manual row `:272-274` is now `p2-hardware-manual-text-2026-11-27.txt:273-275`; the row naming the listing's "feature summary" cites `rom-booter-narrative.txt:23,29`, which is the generated narrative (a lead), where the listing lines above are the evidence |
| E-029 | CONFIRMED, `SOURCE-ERRATA.md:877` | Holds. Re-read: `v33_01j:218-238`, `:135-137`, `:318-334`, `:758-760`, `:286-291`, `:434`, `:750-752` all carry what the entry quotes. Hardware Manual locators `:276` and `:1595` are now `:277` and `:1596` in the 2026-11-27 capture. E-029's own text (`:891-893`) states that P60 is read after a failed SPI attempt; it files no row against the "P60 ignored" cells of Table 36 and the Hardware Manual table, which is what E-new-1 proposes |
| G-026 | ANSWERED 2026-08-26, `KNOWLEDGE-GAPS.md:54` | Stands for its correction of reviewer comment [25] (P59, not a pull-down on P60). Its headline "The mechanism is P59, not P60" is incomplete against the listing: the pin test that **selects** SD boot is the P60 pull-up (the card's built-in one, HM:283) (`v33_01j:230-233, 288-289`); P59 decides what else is allowed around it (pull-up: serial only, `v33_01j:218-221`; pull-down: shutdown instead of the serial fallback, `v33_01j:329-332`). The row's `rom-booter-narrative.txt:23` and `p2-hardware-manual-text.txt:272-274` locators are a lead and an old-capture line (now `:273-275`) |
| E-030 | CONFIRMED, `SOURCE-ERRATA.md:916` | Examined as a consumer of this listing; its evidence is unchanged: `v33_01j:512` (`wrpin #%00_11111_0,#rx_pin`) and `v33_01j:374-375` (the `$3E` pattern with data bits high for 1) |

## 8. Digit-density measurement

The listing is source text with no extraction layer; the tool recognises `*-text.txt`,
`*-narrative.txt`, `*-ocr-text.txt` and `complete-*-reference.md` by name, and the narrative of this
folder is on its exemption list. A folder-level run therefore measures nothing here. The listing is
measured by naming the file, which the tool accepts (`collect()` yields a file path directly):

```
python3 engineering/tools/validation/audit-extraction-digit-density.py engineering/ingestion/sources/rom-booter/rom_booter_v33_01j.lst
```

Result of that run (2026-11-27): **`CLEAN 1 artifact(s)`, exit 0** — 5,688 substantive lines, 4,453
carrying a digit, **78.3 %**. The tool's own caveat applies: it detects total numeral loss only
and is never a completeness certificate. A listing carries addresses and opcodes on nearly every
line, so a high figure says only that the file was not stripped of digits.

## 9. Gap ledger, both halves, and proposed entries

### 9.1 Rows moved OPEN -> ANSWERED by this pass

None. No row in `KNOWLEDGE-GAPS.md` was open on a question this listing answers.

### 9.2 Rows re-tested and left as they stand

| Row | Status at the entry | What was read | Why it stays |
|---|---|---|---|
| G-026 (`KNOWLEDGE-GAPS.md:54`) | ANSWERED 2026-08-26 | the listing's three pin tests and SD entry (`v33_01j:218-238, 286-291, 1008-1014`); HM:273-283 | stays ANSWERED; the answer text is amended as §7 states |
| G-015 (`KNOWLEDGE-GAPS.md:43`) | PARTIAL | `v33_01j:1008-1657` (the ROM's own SD driver) and the boot sections of both documents | the row is about the add-on guides' microSD example and driver archive (not held); the ROM's SD code is boot code and does not close it |

A search of `KNOWLEDGE-GAPS.md` for `boot|taqoz|monitor|serial loader|ROM|autobaud|Prop_` returns only G-015 and G-026
(control: both are found).

### 9.3 Source errata examined

E-005, E-014, E-029, E-030 (see §7). A search of `SOURCE-ERRATA.md` for `rom_booter|ROM_Booter|booter|v33_01j`
returns these and no other entry.

### 9.4 Proposed new entries, and what was filed

| Proposed | Disposition (2026-11-27) |
|---|---|
| E-new-1 | filed as **E-040** (`CONFIRMED`, `SOURCE-ERRATA.md`); its served side, the boot-pattern page's flash rows, is **F-721** (`CONFIRMED`, `P2KB-CORRECTION-FINDINGS.md`) |
| G-new-1 | **not a gap:** the Datasheet states the file names — *"the microSD card with the special filename: _BOOT_P2.BIX, or as second alternative _BOOT_P2.BIY if the .BIX file is not found"* (`sources/p2-datasheet/p2-datasheet-text.txt:400-401`), which agrees with B42. The loader signature and the size limit remain stated only by the listing (B-rows cited there). |
| G-new-2 | filed as **G-040** (`OPEN`, `KNOWLEDGE-GAPS.md`) |
| G-new-3 | not filed: an observation about the listing's code with no document claim against it; it stays here |
| G-new-4 | not filed: unexplained observations, recorded here for whoever documents TAQOZ's smart-pin words |
| G-new-5 | not filed: off the boot path; it stays here |

G-026's answer text carries a dated refinement (P60 is the ROM's microSD test; P59 the fallback), as §7
proposes.

The proposals as written:

**E-new-1** (the boot-pattern tables mark P60 "ignored" on the flash rows; the ROM reads P60 when the
flash boot fails, claim B14): the entry is E-040 in `SOURCE-ERRATA.md`, which carries the sides and
the finding.

**G-new-1 — The SD boot file name and the MBR/VOL loader signature are specified by no document read here.** The two
captures read (Silicon Doc, Hardware Manual) give no `_BOOT_P2.BIX` / `.BIY` name, no "Prop"/"ProP" signature
at sector offset `$17C`, and no limits (root directory only, 507,904 bytes). Source of the facts:
`v33_01j:922-925, 1360-1372, 1452-1465, 933`. A search of the ingestion tree for the file name finds hits in
`sources/p2-datasheet/p2-datasheet-text.txt` and in the TAQOZ Bit-Bashers guide capture (neither read in this
pass). Closable: read those captures.

**G-new-2 — What is the actual wall-clock length of the 100 ms, 60 s and 5 ms windows?** The ROM counts clocks
(`timeout_per = rc_max/10` = 3,000,000 clocks, 600 times; `Prop_Clk` waits `rc_max/200` = 150,000 clocks) from
`rc_max = 30_000_000` (`v33_01j:154, 434-435, 592`). The documents give "100 ms", "60 s", "~5 ms" and an RCFAST of
"20 MHz+, designed to run at least 20 MHz" (HM:599, SD:2613). The windows scale with the real RCFAST
frequency (at 20 MHz the same counts are 150 ms, 90 s, 7.5 ms). Closable by a bench measurement.

**G-new-3 — Does the ACMD41 or CMD16 loop in the SD boot ever end for a card that stays idle?** Reading the
code, both loops repeat while R1 is `$01` with no counter, and the response timer is consulted only
while waiting for a non-`$FF` byte (`v33_01j:1133, 1165, 1599-1607`). Whether silicon hangs, or the card
never does this, is not known from any source. Closable by a bench run.

**G-new-4 — Observations in the TAQOZ part of the silicon listing that the listing does not explain**:
(a) `sys_clk = 20_000_000` is commented "FPGA" while the other line, `23_000_000` "RCFAST", is commented out
(`v33_01j:2389-2390`); (b) the `PWM` word takes mode byte `$52` and `SAW` `$50` (`v33_01j:2672-2674`), against the
listing's own table that gives `01 000*` as PWM triangle and `01 001*` as PWM sawtooth (`v33_01j:2635-2636`)
and a section heading "TRIANGLE PWM MODE" (`v33_01j:2670`). Neither affects the boot path; both are recorded for
whoever documents TAQOZ's smart-pin words.

**G-new-5 — The "Load new ROM" routine at the head of the listing** (`v33_01j:4-8, 99-112`) uses a `hubset`
ROM-write command (`$30000000`). The comment describes FPGA use. Whether that command exists on silicon is
read from no source. Not on the boot path.

## 10. Checks on this audit

Each command was run on this file after it was written (`F` = this file).

| Check | Command | Result |
|---|---|---|
| Boot-path claim rows | `grep -c -E '^\| B[0-9]+ \|' F` | 53 |
| Boot-path claim rows with no `v33_01j:` line reference | `grep -c -P '^\| B\d+ \|(?!.*v33_01j:\d)' F` | **0** |
| Control: the same lookahead on the facility rows finds the rows that carry no line | `grep -n -P '^\| N\d+ \|(?!.*v33_01j:\d)' F` | 4 rows: N11, N15, N24, N25 (the four ABSENT facilities) |
| Control: the same lookahead on headings | `grep -c -P '^#{1,3} (?!.*v33_01j:\d)' F` | 21 |
| Facility rows | `grep -c -E '^\| N[0-9]+ \|' F` | 25 |
| Facility bullets in the narrative (full read), and all bullets | read of `rom-booter-narrative.txt`; `grep -c "^- "` | 25 facilities; 52 bullets (27 are not facilities) |
| Claim rows whose only reference is the FPGA listing | `grep -c -P '^\| [BCNX]\d+ \|(?=.*fpga:\d)(?!.*v33_01j:\d)' F` | **0** |

## 11. Not checked

- The derived 2026-09-10 files were not re-derived. Anchors re-read: `rom-facility-map.md` lines for the
  banner at `v33_01j:996` (the banner text sits at `:994`; `:996` is the `orgh`), `orgh` at `:1706`, `:2491`,
  the dictionary banner at `:6171`; the taqoz-name anchor in that file ("lines 2527, 2532") should read `:2527-2529`
  (`:2532` is a later `orgh`). `rom-monitor-command-grammar.md` anchors `:2079-2101`, `:2205`, `:837` hold.
- The 126 hunks were read for their source text. Opcode-level differences that follow from a source change
  (relocated addresses, re-encoded immediates) were not compared.
- Whether every address between `$FC000` and `$FFFB0` is covered by a listing line was not machine-checked
  (§5).
- The baud-rate range of the serial loader (9,600 to 2,000,000, HM:1593, SD:4821), the 15 ms start time (X18)
  and the 3 ms and 2 ms start-up delays (HM:264) are not in the listing.
- No bench result is cited or re-run; the listing is read as the ROM's code, and no behaviour in §3 is
  confirmed on a chip.
- The `ROM_Booter.lst` listing was read only where the diff and the cited fpga lines point.
