# Topic 11 — hub, cog RAM, LUT and FIFO: pair results (task «#504», topic 11)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, k = 11, **55 pairs**.
Passages: `hits-11.txt` (1699 lines, this folder). Every hit group was read in place with its neighbours; most
hits are instruction rows and code, grouped here into facts. The spec sheet's marginal cell (hit lines `SPEC:13`,
`:31`) was read first, with its neighbours `SPEC:12`, `:30`, `:41`.

**Capture keys** (all under `engineering/ingestion/sources/`):

| Key | Document | Capture |
|---|---|---|
| SD | Propeller 2 Documentation v35 (Silicon Doc) | `silicon-doc/silicon-doc-text.txt` |
| V55 | Spin2 Documentation v55 | `spin2-v55/spin2-v55-text-2026-11-27.txt` |
| HM | P2 Hardware Manual, 2022-11-01 | `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` |
| DS | P2 Datasheet, 2022/11/01 | `p2-datasheet/p2-datasheet-text.txt` |
| SPEC | P2 Spec Sheet, 10/13/2021 | `p2-spec-sheet/p2-spec-sheet-text.txt` |
| PASM2 | PASM2 Manual, 2022-11-01 | `pasm2-manual/pasm2-manual-text-2026-11-27.txt` |
| CSV | P2 Instructions v35 Rev B/C | `p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` (physical lines) |
| ROM | ROM Booter v33_01j listing | `rom-booter/rom_booter_v33_01j.lst` |
| EVAL | P2 Eval Board guide | `p2-eval-board/p2-eval-board-text.txt` |
| EDGE-S | P2 Edge Module (#P2-EC) v3.0 | `edge-standard-module/edge-standard-module-text.txt` |
| EDGE-32 | P2 Edge Module 32MB (#P2-EC32MB) v2.0 | `edge-32mb-module/edge-32mb-module-narrative.txt` |

**Records used, not re-run:** topic 1 (`central-analysis/conflict-sweep/topic-01-results.md`) for operand lists and
encodings (E-012 RDLUT/WRLUT, E-034 COGINIT S); topic 2 (`topic-02-results.md`) for hub timing and the
execution-location key (E-070, E-058). A board's own memory (the Edge 32MB's 32 MB PSRAM, the 16 MB flash on the
Eval Board and both Edge modules) is not hub RAM and is not compared; the board pairs are recorded on what they
share, the "512 KB hub RAM" feature line. ROM encodings were decoded by hand against the CSV rows (stated per pair).

## Fact table (what each document states on topic 11)

`—` = silent. Lines are `KEY:line`.

| # | Fact | SD | V55 | HM | DS | SPEC | PASM2 | CSV | ROM | EVAL / EDGE-S / EDGE-32 |
|---|---|---|---|---|---|---|---|---|---|---|
| F1 | Hub RAM size on P2X8C4M64P: 512 KB (4 Mb), 8 cogs | `:20`, `:139`, `:147`, `:171`; Table 31 `:2980-2995` (P2X8C4M64PES 512KB, 8 slices) | implied: top 16 KB is `$7C000..$7FFFF` `:3184` | `:189`, `:210`, `:225`, `:230`; Table 7 524,288 `:328` | `:21`, `:31`, `:47`, `:80` | "512 KB of shared RAM" `:13`, `:31` | — | — | loader limit `max_size = (512-16)*1024` `:933` | EVAL `:84`, `:209`; EDGE-S `:76`, `:97`; EDGE-32 `:116`, `:139` |
| F2 | Cog RAM: 512 longs register + 512 longs lookup (LUT), both dual-port; with PC map `$000-$1FF` / `$200-$3FF` | `:153-154`, `:437`, `:472`; Table 5 `:266-275`; Table 7 `:339-340` | ORG limits: reg `$1F8`, LUT `$400` `:1298-1302` | `:209`, `:341`; Table 7 `:326-327` | `:43`, `:45`, `:56-57`, `:536` | "4 KB dual-port RAM" per core `:12`, `:30` | "≈1,000 instruction limit inside Cog RAM" `:1908` | — | cog code `512-16` longs `:936`; `fit $1F0` `:907` | — |
| F3 | `$000..$1EF` general purpose; `$1F0..$1F7` dual-purpose (IJMP3..IRET1, PA, PB); `$1F8..$1FF` special (PTRA..INB) | `:441-465` | `:1552-1597`, `:2863-2865` | `:351-373` (Tables 8, 9) | `:553-586` | — | `:3522-3538` | — | `fit $1F0` `:907`; "wordcode below `$1F0` are cog addresses" `:5341` | — |
| F4 | PC map: cog `$00000-$001FF`, LUT `$00200-$003FF`, hub from `$00400`; hub exec needs a branch | `:334-351`; Table 5 PC `$00400..$FFFFF` `:280`; 1 MB maximum, variants may have less `:281` | `$400` `:1355`; hub address `$00404` `:1322` | 20-bit PC, "upper bit is a 'don't care'", up to 512 KB `:448`; hub `$00400 to $7FFFF` `:457` | "bits 19 and beyond are 'don't care' on the P2X8C4M64P … up to 512 KB" `:624-626`; hub `$00400 to $7FFFF` `:651`; FIFO "when the PC is `$00400..$FFFFF`" `:747` | — | COGINIT to Hub needs Src "beyond $3FF" `:1911` | — | — | — |
| F5 | Hub exec uses the FIFO, so RDFAST/WRFAST/FBLOCK, RFxxxx, WFxxxx, XINIT/XZERO/XCONT are unusable there | `:353-358` | — | `:460-464` | `:658-665` | — | "FIFO IN USE" `:5212-5248` | "FIFO IN USE" rows `:250-255`, `:274-279`, `:352` | — | — |
| F6 | Branch to a hub address costs a minimum 13 clocks (+1 not long-aligned); no special cost to a cog address | `:344`, `:346`, `:351` | — | `:451`, `:454`, `:459` | prose `:644`, `:648`, `:656`; tables `:1722-1748` | — | tables keyed to where the branch executes `:810` | headers `:10-16`, JMP `:426` | — | — |
| F7 | Top 16 KB: ROM image cached there at start-up, also at `$FC000..$FFFFF`; write-protectable; debug uses it | `:190`, `:2870-2874`, `:2399`; Table 31 `:2879-2995` | debug image in top 16 KB remapped to `$FC000..$FFFFF`, `$7C000..$7FFFF` gone `:3184` | `:554` | `:83`, `:100`, `:705-714` | — | HUBSET "write-protect" `:308` | — | `$FC000..$FFFFF` `:5`, `:101`, `:163`, `:843`; write-protect word `:2761` | — |
| F8 | Hub RAM = 8 single-port slices (one per cog, every 8th long); each cog reaches the next slice each clock; 32 bits/clock sequential; up to #cogs-1 clocks to the first slice | `:2999-3001`, `:3003` | — | `:540-541` ("lower 3 bits of its address determines the slice ID"), `:546`, `:549-551` | `:717-726`, `:729-734` | "Hub access speed 720 MB/s/cog @180 MHz" `:41` | — | 16-cog clock columns `:16-22` | — | — |
| F9 | FIFO depth (#cogs+11) stages; fills below (#cogs+7), up to 5 more longs | `:3015` | — | — | `:756-758` | — | — | — | — | — |
| F10 | RDFAST/WRFAST/FBLOCK: D[31] = no wait; block count D[13:0] in 64-byte units (0 = max); S[19:0] start; RFxxxx/WFxxxx 2 clocks | `:3020-3055`, `:3118`, Table `:3032-3036` | — | — | `:1801-1819` | — | `:5212-5248` | `:250-255`, `:274-279`, `:352` | `rdfast #0,#0` `:276`; `wrfast #0,#0` `:271`; `rdfast #0,tos` `:5395` | — |
| F11 | Hub RDxxxx/WRxxxx/WMLONG; operand `S/#/PTRx` forms; PTRA++ = `101100001` | `:3125-3252`; list omits RDLUT/WRLUT `:3153` (E-012) | — | — | `:1826-1841` | — | `:367-377`; `:1478-1483` | `:172-179`, `:244-249` | `rdlong fx,PTRA++` `:2505`; `wrlong fx,PTRB++` `:2506` | — |
| F12 | Block moves: `SETQ #x` + RDLONG/WRLONG/WMLONG (x+1 longs, cog RAM); `SETQ2` = LUT | `:3255-3300`; `$1F8..$1FF` "cannot be transferred" `:3276` (E-051); ALTx cancels the PTRx delta `:123-127` | `SETQ #2-1 'read clkmode and clkfreq` `:5687-5691` | `:551` | `:1830`, `:1840`, `:2100-2103` | — | `:5795-5798`; ALTx "Q passes through" `:1074-1474` | `:337-338`, rows `:172-178`, `:247` | `setq #…-1` `:188`, `:199`; `setq2` `:192` | — |
| F13 | RDLUT/WRLUT address the LUT as `$000..$1FF` | `:486` | — | `:385` | `:608`, `:2061`, `:2065` | — | `:361-362` | `:175`, `:244` | `wrlut` `:415`; `rdlut` `:746` | — |
| F14 | LUT sharing between even/odd cog pair via SETLUTS (writes on the 2nd port; external write wins over a streamer read) | `:493-504`; "now glitch-free" `:67` | `COGEXEC_NEW_PAIR` / `HUBEXEC_NEW_PAIR` `:5374-5375` | `:388-389` | `:612-615`, `:2062-2064` | — | `:363`, `:719-722`, `:1931`, `:1954` | `:356` | — | — |
| F15 | COGINIT loads regs `$000..$1F7`; S → PTRB; SETQ → PTRA | `:376-418`; "32-bit value … into PTRB" `:395-398` | `:2432`, `:5371-5375` | `:470-475` | `:677-678`, `:1789` ("S[19:0] sets … PTRB") | — | page `:1898-1954` ("entire 32-bit Src … PTRB" `:1904`); summary row `:5192` ("S[19:0]") | `:258` | — | — |
| F16 | SKIPF in hub exec: reverts to SKIP (SD) / `ILLEGAL` (tables) | `:793`, `:856` | — | — | `:1770` | — | `:5152` | `:350` | — | — |
| F17 | Spin2 interpreter's footprint: avoid `$120..$1D7` and LUT `$010..$1FF`; LUT `$000..$00F` free | — | `:36`, `:2477`, `:2862-2870`, `:2916-2918` | — | — | — | — | — | — | — |
| F18 | XBYTE bytecode table in LUT (`$000`/`$100` bases), FIFO bytecode fetch | `:897-1176` | — | — | — | — | — | — | — | — |
| F19 | FBW and XRL event flags (hub FIFO block wrap, streamer reads LUT `$1FF`) | `:2048`, `:2052`, `:2167-2168`, `:2196` | `EVENT_FBW`, `EVENT_XRL` `:5357`, `:5361` | — | `:1918`, `:1927` | — | `:3323`, `:3436`, `:4271`, `:4379` | `:280`, `:284` | — | — |

## Pair results (55)

Numbering is matrix order: SD (1) with 2..11, V55 (2) with 3..11, and so on.

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | AGREE | F2 reg limit `$1F8`; F3 names and addresses; F7 top 16 KB; F12 SETQ count-1; F14/F15 pair constants | SD:376, :446-465, :2870-2872, :3257-3262, :413 · V55:1298, :1552-1597, :3184, :5687-5691, :5375 | — | V55's `$7C000..$7FFFF` gone under the debug image = SD Table 31's write-protected row (`$00000..$7BFFF` lower RAM). SD `%1_1_0001` = V55 `HUBEXEC_NEW_PAIR %11_0001`. |
| 2 | SD–HM | CONFLICT | (a) which address bits pick the hub slice | (a) SD:2999 · HM:541 | **NEW-1** | Agree: F1 (SD:139 = HM:225), F2, F3, F5 (SD:353-358 = HM:460-464), F6 (SD:351 = HM:459), F7 (SD:2870-2872 = HM:554), F14 (SD:493-500 = HM:388-389), F15. SD:334 "up to 1MB" against HM:448 "up to 512 KB": SD's Table 5 footnote (`:281`) says some variants have less, so scope, not a conflict; see GAP-NEW-1. HM:540 ("every 8th long") agrees with SD:2999; HM:541 is the sentence in question. |
| 3 | SD–DS | CONFLICT | (a) COGINIT S width into PTRB; (b) SKIPF in hub exec; (c) hub-branch cost, prose against DS tables | (a) SD:395-398 · DS:1789; (b) SD:856 · DS:1770; (c) SD:351 · DS:1722-1748 | **E-034** (`CONFIRMED`, `SOURCE-ERRATA.md:1251`); **E-058** (`CONFIRMED`, `:1893`); **E-070** (`CONFIRMED`, `:2148`) | Agree: F1 (SD:139 = DS:21), F2, F3, F5 (SD:353-358 = DS:658-665), F7 (SD:2870-2874 = DS:705-714), F8 (SD:3001 "#cogs-1" = DS:724 "7 clocks" on 8 cogs), F9 (SD:3015 = DS:756-758), F10, F12, F13, F14. SD:334 / DS:624 (1 MB against 512 KB): framing, as pair 2. DS is on both sides of E-070 (prose `:656`, tables `:1748`). |
| 4 | SD–SPEC | AGREE | F1 512 KB; F2 4 KB per cog; F8 hub rate | SD:139, :153-154, :2999 · SPEC:13, :12, :30, :41 | — | 2 × 512 longs × 4 bytes = 4 KB (SPEC "4 KB dual-port RAM"); 720 MB/s/cog at 180 MHz = 4 bytes per clock, SD:2999 "continuously-ascending … 32 bits per clock". |
| 5 | SD–PASM2 | CONFLICT | (a) COGINIT S width into PTRB; (b) SKIPF in hub exec; (c) hub-branch cost, prose against PASM2 tables | (a) SD:395-398 · PASM2:5192 (the page, `:1904`, agrees with SD); (b) SD:856 · PASM2:5152; (c) SD:351 · PASM2:810 | **E-034**; **E-058**; **E-070** | Agree: F3 (SD:441-465 = PASM2:3522-3538), F12 (SD:3257 = PASM2:5795-5798), F14, F15 load range (SD:376 `$000..$1F7` = PASM2:1901, :1924), F19 (SD:2168 = PASM2:3323; SD:2196 = PASM2:3436), F5 (SD:353 = PASM2 "FIFO IN USE"). PASM2 has no per-instruction page for the hub, FIFO or LUT access instructions (summary rows only). |
| 6 | SD–CSV | CONFLICT | (a) COGINIT S width into PTRB; (b) SKIPF in hub exec; (c) hub-branch cost | (a) SD:395-398 · CSV:258; (b) SD:856 · CSV:350; (c) SD:351 · CSV:10-16, :426 | **E-034**; **E-058**; **E-070** | Agree: F10 (D[31], D[13:0] in 64-byte units with 0 = max, S[19:0]: SD:3030-3043 = CSV:250-252), RFxxxx/WFxxxx 2 clocks (SD:3055, :3118 = CSV:274-279), F12 (SD:3257 = CSV:337-338), F13, F14 (SD:493-500 = CSV:356). RFVAR's C: SD:3057 "MSB of … variable-length data" against CSV:277 "C = 0" on zero-extended data: same value, wording differs (AGREE). E-012's omission is SD against itself (CSV:175 lists RDLUT `{#}S/P`). |
| 7 | SD–ROM | CONFLICT | (a) the HUBSET write-protect word for the last 16 KB | (a) SD:2753 · ROM:2761 | **E-075** (`CONFIRMED`, `:2260`) | Agree: ROM image at `$FC000..$FFFFF` (SD:190, :2870 = ROM:5, :163, :843); `$1F0` boundary (SD:441-444 = ROM:907, :5341); RDFAST/WRFAST/SETQ/SETQ2/RDLONG-PTRA++/WRLUT/RDLUT decode to SD's encodings (ROM:276 `fc7c0000`, :271 `fc8c0000`, :199 `fd647e28`, :192 `fd655229`, :2505 `fb041761` with `PTRA++` = `101100001` SD:3189, :415, :746; decoded by hand against SD:3026-3027, :5317-5318, :5140, :5209). |
| 8 | SD–EVAL | AGREE | F1 | SD:139, :2980-2995 · EVAL:84, :209 | — | EVAL:84 names P2X8C4M64PES, the part of SD's Table 31 last row. |
| 9 | SD–EDGE-S | AGREE | F1 | SD:139 · EDGE-S:76, :97 | — | — |
| 10 | SD–EDGE-32 | AGREE | F1 | SD:139 · EDGE-32:116, :139 | — | The PSRAM line (EDGE-32:118) is board memory, not compared. |
| 11 | V55–HM | AGREE | F3; F7; F14; F15 | V55:1552-1597, :3184, :5373-5375 · HM:358, :369, :554, :388, :470-475 | — | V55:3184 "`$7C000..$7FFFF` no longer available" = HM:554 "image at `$7C000–$7FFFF` is hidden". |
| 12 | V55–DS | AGREE | F3; F7; F15 | V55:1552-1597, :3184, :2432 · DS:558-586, :705-714, :677-678 | — | — |
| 13 | V55–SPEC | AGREE | F1 (implied end of hub); F2 | V55:3184, :1298-1302 · SPEC:13, :30 | — | Inference: V55 gives the hub's top 16 KB as `$7C000..$7FFFF`, i.e. a 512 KB hub; cog map reg `$000..$1FF` plus LUT to `$400` = 1,024 longs = SPEC's 4 KB. |
| 14 | V55–PASM2 | AGREE | F3; F14/F15 constants; F2 | V55:1552-1557, :5371-5375, :1298 · PASM2:3522-3527, :719-722, :1931-1940, :1901 | — | — |
| 15 | V55–CSV | AGREE | F12; F15 SETQ → PTRA | V55:5687-5691, :2432 · CSV:337-338, :258 | — | V55 gives no PTRB width, so E-034 does not reach this pair. |
| 16 | V55–ROM | AGREE | F7 | V55:3184 · ROM:5, :163, :843 | — | The ROM image and V55's debug image both occupy the top 16 KB (SD:2872 lets debug use it); no value differs. |
| 17 | V55–EVAL | AGREE | F1 (implied) | V55:3184 · EVAL:84, :209 | — | As pair 13. |
| 18 | V55–EDGE-S | AGREE | F1 (implied) | V55:3184 · EDGE-S:76 | — | As pair 13. |
| 19 | V55–EDGE-32 | AGREE | F1 (implied) | V55:3184 · EDGE-32:116 | — | As pair 13. |
| 20 | HM–DS | CONFLICT | (a) which address bits pick the hub slice; (b) hub-branch cost, HM prose against DS tables | (a) HM:541 · DS:717-719; (b) HM:459 · DS:1722-1748 | **NEW-1**; **E-070** | HM:540 = DS:718 "every 8th long"; HM:541 is the further sentence. Agree: F1, F2, F3, F5, F6 prose (HM:451-459 = DS:644-656), F7 (HM:554 = DS:705-714), F14, F15. HM:448 "upper bit … 512 KB" = DS:624 "bits 19 and beyond … 512 KB". |
| 21 | HM–SPEC | AGREE | F1; F2; F8 | HM:210, :341, :550 · SPEC:13, :12, :41 | — | HM:550 "one long (32-bits) per clock" = 720 MB/s at 180 MHz. |
| 22 | HM–PASM2 | CONFLICT | (a) hub-branch cost, HM prose against PASM2 tables | (a) HM:459 · PASM2:810 | **E-070** | Agree: F3 (HM:358, :369 = PASM2:3522-3537), F5, F12 (HM:551 = PASM2:5795-5798), F14, F15 (HM:470-475 = PASM2:1949-1954). |
| 23 | HM–CSV | CONFLICT | (a) hub-branch cost | (a) HM:459 · CSV:10-16, :426 | **E-070** | Agree: F5, F12 (HM:551 = CSV:337-338), F14. CSV's 16-cog columns against HM's 8 cogs: architecture against the part (topic 2). |
| 24 | HM–ROM | AGREE | F7; F3 | HM:554, :351 · ROM:5, :163, :2761, :907 | — | HM:554 "copied to the last 16 KB … write-protected using HUBSET" = ROM's `$FC000` image and its write-protect comment; HM gives no HUBSET word, so E-075 does not reach. |
| 25 | HM–EVAL | AGREE | F1 | HM:210, :225 · EVAL:84, :209 | — | — |
| 26 | HM–EDGE-S | AGREE | F1 | HM:210 · EDGE-S:76, :97 | — | — |
| 27 | HM–EDGE-32 | AGREE | F1 | HM:210 · EDGE-32:116, :139 | — | — |
| 28 | DS–SPEC | AGREE | F1; F2; F8 | DS:21, :56-57, :81, :719 · SPEC:13, :12, :41 | — | DS:21 and SPEC:13 use the same words, "512 KB of shared RAM". |
| 29 | DS–PASM2 | CONFLICT | (a) COGINIT S width into PTRB, DS table against PASM2's own page; (b) hub-branch cost, DS prose against PASM2 tables | (a) DS:1789 · PASM2:1904; (b) DS:656 · PASM2:810 | **E-034**; **E-070** | Agree: F3, F5, F10 (DS:1806-1811 = PASM2:5220-5224), F12, F14, F16 (both `ILLEGAL`: DS:1770, PASM2:5152). |
| 30 | DS–CSV | CONFLICT | (a) hub-branch cost, DS prose against the CSV's key | (a) DS:656 · CSV:10-16, :426 | **E-070** | DS's own tables carry the CSV's text on every row read here: RDFAST/WRFAST/FBLOCK/RFxxxx/WFxxxx (DS:1801-1819 = CSV:250-255, :274-279, :352), RDLONG/WRLONG (DS:1830-1841 = CSV:172-178, :247), SETQ/SETQ2 (DS:2100-2103 = CSV:337-338), SETLUTS (DS:2062-2064 = CSV:356), COGINIT (DS:1789 = CSV:258, so E-034 does not divide them). |
| 31 | DS–ROM | AGREE | F7; F3 | DS:100, :705-707, :83 · ROM:5, :163, :2761, :907 | — | — |
| 32 | DS–EVAL | AGREE | F1 | DS:21, :31 · EVAL:84, :209 | — | — |
| 33 | DS–EDGE-S | AGREE | F1 | DS:21 · EDGE-S:76, :97 | — | — |
| 34 | DS–EDGE-32 | AGREE | F1 | DS:21 · EDGE-32:116, :139 | — | — |
| 35 | SPEC–PASM2 | AGREE | F2 cog RAM size | SPEC:12, :30 · PASM2:1908 | — | "≈1,000 instruction limit inside Cog RAM" = 1,024 longs less the special registers. Thin. |
| 36 | SPEC–CSV | SILENT | — | SPEC:12-41 · CSV:10-16 | — | SPEC states sizes and a rate; the CSV states instruction rows and clock columns; no fact in common. |
| 37 | SPEC–ROM | AGREE | F1 | SPEC:13, :31 · ROM:933 | — | A code constant, not prose: the loader's maximum file is `(512-16)*1024` bytes, hub less the top 16 KB. Verdict rests on that reading. |
| 38 | SPEC–EVAL | AGREE | F1 | SPEC:13, :31 · EVAL:84, :209 | — | — |
| 39 | SPEC–EDGE-S | AGREE | F1 | SPEC:13 · EDGE-S:76, :97 | — | — |
| 40 | SPEC–EDGE-32 | AGREE | F1 | SPEC:13 · EDGE-32:116, :139 | — | — |
| 41 | PASM2–CSV | CONFLICT | (a) COGINIT S width into PTRB, PASM2's own page against the CSV | (a) PASM2:1904 · CSV:258 | **E-034** | Agree: every hub/FIFO/LUT summary row (PASM2:5212-5248, :5795-5798 = CSV:250-255, :274-279, :337-338, :352, :356), E-058's `ILLEGAL` (PASM2:5152 = CSV:350), E-070's key (PASM2:810 = CSV:10-16). The PASM2 summary row (`:5192`) carries the CSV sentence; its page does not. |
| 42 | PASM2–ROM | AGREE | F3 `$1F0` boundary; F10; F12 | PASM2:3538, :5220-5224, :5795-5798 · ROM:907, :276, :271, :188 | — | — |
| 43 | PASM2–EVAL | SILENT | — | PASM2:1908 · EVAL:84 | — | PASM2 states cog RAM, the guide hub size. |
| 44 | PASM2–EDGE-S | SILENT | — | PASM2:1908 · EDGE-S:76 | — | As pair 43. |
| 45 | PASM2–EDGE-32 | SILENT | — | PASM2:1908 · EDGE-32:116 | — | As pair 43. |
| 46 | CSV–ROM | AGREE | F10; F12; F13; F11 | CSV:226-227, :313-314, :151, :220, :178, :247 · ROM:276 (`fc7c0000` RDFAST `1100011 1LI`, L=I=1), :271 (`fc8c0000` WRFAST `1100100 0LI`), :199 (`fd647e28` SETQ, S field `000101000`), :192 (`fd655229` SETQ2, S `000101001`), :415 (`5c32d76c` WRLUT `1100001 1LI`), :746 (`faa2c96d` RDLUT `1010101`), :2505 (`fb041761` RDLONG `1011000`, S `101100001`), :2506 (`fc6417e1` WRLONG `1100011 0LI`, S `111100001`) | — | Decoded by hand: each word matches the CSV row's fixed fields. |
| 47 | CSV–EVAL | SILENT | — | CSV:10-22 · EVAL:84 | — | — |
| 48 | CSV–EDGE-S | SILENT | — | CSV:10-22 · EDGE-S:76 | — | — |
| 49 | CSV–EDGE-32 | SILENT | — | CSV:10-22 · EDGE-32:116 | — | — |
| 50 | ROM–EVAL | AGREE | F1 | ROM:933 · EVAL:84, :209 | — | As pair 37. |
| 51 | ROM–EDGE-S | AGREE | F1 | ROM:933 · EDGE-S:76 | — | As pair 37. |
| 52 | ROM–EDGE-32 | AGREE | F1 | ROM:933 · EDGE-32:116 | — | As pair 37. |
| 53 | EVAL–EDGE-S | AGREE | F1 | EVAL:84, :209 · EDGE-S:76, :97 | — | Both name 8 cogs and 512 KB hub RAM; EVAL's chip is the engineering sample (P2X8C4M64PES). |
| 54 | EVAL–EDGE-32 | AGREE | F1 | EVAL:84 · EDGE-32:116 | — | The 32 MB PSRAM is board memory. |
| 55 | EDGE-S–EDGE-32 | AGREE | F1 | EDGE-S:76 · EDGE-32:116 | — | Same words, "512 KB shared hub RAM". |

**Count.** 55 rows = the matrix's 55. AGREE 37 · CONFLICT 11 · SILENT 7 · UNDECIDED 0.
CONFLICT rows: 2, 3, 5, 6, 7, 20, 22, 23, 29, 30, 41.
SILENT rows: 36, 43, 44, 45, 47, 48, 49.
AGREE rows: 1, 4, 8-19, 21, 24-28, 31-35, 37-40, 42, 46, 50-55.

**Existing E-rows linked** (status and line read from the entry's heading, `SOURCE-ERRATA.md`): E-034 (`CONFIRMED`,
`:1251`) pairs 3, 5, 6, 29, 41; E-058 (`CONFIRMED`, `:1893`) pairs 3, 5, 6; E-070 (`CONFIRMED`, `:2148`) pairs 3, 5, 6, 20,
22, 23, 29, 30; E-075 (`CONFIRMED`, `:2260`) pair 7. Noted, no pair carries them: E-012 (`CONFIRMED`, `:676`, SD
against itself: the hub-address operand list omits RDLUT/WRLUT, which CSV:175 and DS:2061 list); E-015 (`CONFIRMED`,
`:752`, the RDFAST readiness hazards: CSV:250, DS:1806-1808 and PASM2:5220-5221 repeat "D[31] = no wait" with no
hazard, an absence, not a side); E-051 (`CONFIRMED`, `:1721`, SD:3276 only; no other document states the sentence).

**Negative control.** The head maps no kind-(ii) entry to topic 11; nothing to find again. E-034, E-058, E-070 and E-075
were each found again on this topic's passages.

## Proposed entries (placeholder IDs; the arbiter allocates)

### NEW-1 — the Hardware Manual says "the lower 3 bits of its address determines the slice ID"; the same paragraph, the Silicon Doc and the Datasheet say each slice holds every 8th long, so the slice is address bits [4:2] · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Hardware Manual**, 2022-11-01 | HUB, *Hub RAM* | *"For any target Hub RAM location, the lower 3 bits of its address determines the slice ID (0 through 7) that it resides within."* | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:541` |
| Against (same paragraph run) | same | same, the sentence before, and the address definition | *"Each RAM slice holds every 8th long of the composite Hub RAM."* · *"Hub addresses are always byte-oriented."* | `:540`, `:539` |
| Against | **Propeller 2 Documentation**, v35 | THE COG -to- HUB RAM INTERFACE | *"Each RAM slice holds every single/2nd/4th/8th/16th (depending on number of cogs) set of 4 bytes in the composite hub RAM."* | `sources/silicon-doc/silicon-doc-text.txt:2999` |
| Against | **P2 Datasheet**, 2022/11/01 | Cog-to-Hub RAM Interface | *"each RAM slice holds every 8th long in the composite Hub RAM."* | `sources/p2-datasheet/p2-datasheet-text.txt:718-719` |
| Bench (consistent with) | `EF-144` (`CONFIRMED`) | Coverage, Result | first-long slice a = 0..7 at hub base + 4a; "t(a, p) = profile[(a - p) mod 8]" | `external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md:2368`, `:2374` |

**OUR FINDING (proposed).** With byte addresses, address bits [2:0] choose a byte inside two adjacent longs and say
nothing about the slice; a slice holds every 8th *long*, so the slice is (byte address >> 2) & 7, bits [4:2]. The
Hardware Manual's sentence is right only if "address" means a long address, which the paragraph never says (HM:539
defines addresses as byte-oriented). EF-144's rig steps the first long by 4 bytes per slice and its clock count
follows the slice, which is the bits-[4:2] reading; it does not test bits [2:0] alone. The Silicon Doc states no
address-to-slice rule at all (its carriage walk records this, `silicon-doc/carriage-walk-2026-11-07/range-5.md:40`), so the
conflict is the Hardware Manual's sentence against its own, the Silicon Doc's and the Datasheet's structure.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: "address bits [4:2]" or "the lower 3 bits of its
long address". Erratum, primary kind (i) (the manual against itself), (ii) the Silicon Doc and Datasheet; the arbiter
may prefer to hold it as a wording-precision row.

**Evidence tier:** three Parallax documents read directly, EF-144's rig as consistent. · **Reached our KB?**
**Follows the structure and names the sentence:** `architecture/hub.yaml:81-88` state slice = (byte_address >> 2) & 7
and add that Parallax's "lower 3 bits of its address" "holds when the location is a long, and it does not mean
byte-address bits [2:0]". No correction proposed; the served page already resolves it.

## Additions proposed to existing rows (no new ID)

- **E-034** — further sides: the instruction CSV (`…Sheet1.csv:258`, `S[19:0]`) and the PASM2 summary row
  (`pasm2-manual-text-2026-11-27.txt:5192`) are on the `S[19:0]` side, the PASM2 page (`:1904`) on the 32-bit side, as
  the entry's "Further sides" paragraph already records; the current-capture locator for the summary row is `:5192`
  (the entry cites `pasm2-manual-text.txt:5191`).
- **E-058** — current locators: DS `:1770`, PASM2 `:5152`, CSV `:350`; the Silicon Doc's side is `silicon-doc-text.txt:856`
  (and `:793`, "SKIPF-initiated … skipping can only take place in cog/LUT memory").
- **E-070** — no addition: the Silicon Doc, Hardware Manual and Datasheet prose passages are the entry's sides
  (SD:351, HM:459, DS:656); this topic found the same passages and the same table side, nothing further.

## Proposed corrections entries

None. NEW-1's served page (`architecture/hub.yaml:81-88`) already carries the resolution; by the ruling a pointer-only
change is not an F-entry. The served pages that follow the Silicon Doc on E-051 (`wrlong.yaml:20`,
`concepts/setq_block_ops.yaml:229`) are filed as F-689.

## Gaps (facts no document settles)

### GAP-NEW-1 — on the 512 KB part, what does a cog fetch or read at hub addresses `$80000..$FBFFF`? (unexplained)
The Hardware Manual and the Datasheet say the program counter's bit 19 is a "don't care" on the P2X8C4M64P, "up to
512 KB" (`HM:448`; `DS:624-626`), which reads as an alias of `$00000..$7FFFF`. The Silicon Doc's Table 31 lists
`$80000..$FBFFF` as "Gap (reads $00)" for the P2X8C4M64PES (`silicon-doc-text.txt:2991`) and its Table 5 gives the
generic PC range `$00400..$FFFFF` (`:280`). The two describe different accesses (a PC fetch; a hub data read), so they
are not set against each other as a conflict, and no document says what a fetch or a read in the gap returns on the
silicon. `HM:554` and `DS:705` confirm only the `$FC000..$FFFFF` mirror. **Bench route** (bare board, no pins): put
a marker routine (it increments a counter, then returns) at `$00400`; run `JMP ##$80400` from hub code (the marker runs
if the PC aliases; a NOP slide or a hang if the gap fetches zero) and read `RDLONG x,##$80400` (aliased marker long, or
zero if the gap reads `$00`); control `RDLONG x,##$FC000` against `RDLONG y,##$7C000` (equal, the documented mirror).

## Observed, not filed

- **Hub-exec range wording.** SD:3009 and DS:747 write "Hub execution (when the PC is `$00400..$FFFFF`)"; DS:651
  writes `$00400 to $7FFFF`. With DS:624's "bits 19 and beyond are don't care" both are true; not a conflict.
- **RFVAR's C.** SD:3057 "MSB of the byte, word, long, or variable-length data" against CSV:277 and DS:1814 "C = 0"
  for the zero-extended RFVAR: the same value; recorded in pair 6, not filed.
- **Debug ROM overlay.** SD:2401-2420 puts an execute-only debug ROM at cog registers `$1F8..$1FF`, while SD:456-465
  and HM:365-373, DS:573-586 describe the same addresses as the special registers PTRA..INB. No other document states
  the overlay; it is the Silicon Doc's own description of the debug interrupt (topic 10), not a pair conflict.
- **Silicon Doc's XBYTE section** (SD:897-1176; LUT bytecode table, FIFO fetch) has no counterpart in any other formal
  document of this unit; the PASM2 Manual, Hardware Manual and Datasheet carry no XBYTE text.
- **PASM2 Manual coverage.** Its hub, FIFO and LUT instructions are summary rows only (`:361-390`, `:5212-5259`); there
  is no per-instruction page for RDLONG, RDFAST, SETQ or RDLUT, so pair verdicts on those rest on the summary rows.
- **Board memory.** The Edge 32MB's 32 MB PSRAM (EDGE-32:118) and the 16 MB flash on the Eval Board and both Edge
  modules (EVAL:85, EDGE-S:77, EDGE-32:117) are board memory and are not compared with hub RAM.
- **Spec Sheet.** "Counter Modes: 28 per cog" (SPEC:35) is topic 10's observation, not repeated.
