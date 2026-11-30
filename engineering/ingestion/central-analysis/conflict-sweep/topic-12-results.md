# Topic 12 — streamer: pair results (task «#504», topic 12)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, k = 7, **21 pairs**.
Passages: `engineering/ingestion/_staging/conflict-sweep/topic-12/hits-12.txt` (620 hit lines). Every hit line was read in
place with its neighbours in the capture the sweep head names; the Spec Sheet's marginal cell was read first and whole
(61 lines; its hits are `SPEC:46` and, outside the keyword hits, `SPEC:17`, `:55`, `:56`). The Datasheet and Hardware
Manual were also searched whole for `goertzel|hdmi|dvi|NCO|digital video|480p|720p|video`, and the five prose captures
for `720p|480p|1080p|fps|frame rate` (0 hits), because the streamer's capability claims can sit outside the keyword
lines.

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

**Records used, not re-run:** topic 10 (`central-analysis/conflict-sweep/topic-10-results.md`) for the four streamer
event flags (XMT, XFI, XRO, XRL) and their instruction rows, whose passages fall here too; topic 7
(`topic-07-results.md`, F14/F15) for SETDACS, the streamer DAC-override table and the Goertzel/ADC modes; topic 1 for
the encodings; topic 2 for the clock columns (its note that `SD:1407-1409` belong here, E-061). None is re-filed.

## Fact table (what each document states on topic 12)

| # | Fact | SD | V55 | HM | DS | SPEC | PASM2 | CSV |
|---|---|---|---|---|---|---|---|---|
| F1 | Each cog has a streamer: timed output to pins/DACs/HDMI, capture of pins/ADCs to hub | `:1277`; "stream hub RAM and/or lookup RAM to DACs and pins or HDMI modulator", "stream pins and/or ADCs to hub RAM" `:159-160`; HDMI mode added `:57` | "streamer 'imm-->LUT' usage … 1/2/4-bit video" `:36` | cog component list `:334`; applications use "streamers" `:192` | same two feature lines `:67-68` | "Digital Video: HDMI …" `:56`; "Analog Video: VGA/HDTV/NTSC/PAL" `:55` | "Instructions to manipulate the cog's streamer" `:392` | group "Streamer" `:253-256`, `:288-289` |
| F2 | Instructions and operands: SETXFRQ, XINIT, XZERO, XCONT, XSTOP, GETXACC | `:1281-1285`; XSTOP = XINIT #0,#0 `:1405`, `:5493` | usage `xinit ##xmode,#0` `:3728`, `waitxfi` `:3732` | — | rows `:2067-2075` | — | list `:393-398`; table `:5750-5767` | rows `:253-256`, `:288-289` |
| F3 | XZERO/XCONT: "Issue … on final NCO rollover (waits)" / "They wait for the prior command's last clock cycle" **or** "Buffer new streamer command" | "(waits)" `:1283-1284`; "They wait" `:1407`; single-level command buffer `:1311` (E-061) | — | — | "**Buffer** new streamer command to be issued on final NCO rollover" `:2072`, `:2075` | — | "Buffer new streamer command; issued on final NCO rollover" `:396-397`, `:5758`, `:5767` | "Buffer new streamer command …" `:255-256` |
| F4 | Command word: D[31:16] command, D[15:0] count ($FFFF = perpetual); 56 modes in 8 groups; %dddd DAC override, %e/%w, %ppp pin group | `:1313-1391`, `:1401-1403`, `:1414-1456` ("In every mode" `:1443`, E-013) | table of the same 56 modes as values `%mmmm_DDDD_EPPP_xxxx << 16` `:5049-5280`; sub-fields `:5281-5341` | — | — | — | — | — |
| F5 | Named mode constants: 78 (56 modes + 16 `X_DACS_*` + 2 pins + 2 write + 2 alt) | modes described, not named | table 100 `:5043-5341`, 78 names | reserved-word list `:1876`, 78 `X_` names | — | — | "78 streamer mode constants" `:726-727`; index list `:6906-6987`, 78 names | — |
| F6 | NCO: phase = (phase & $7FFF_FFFF) + frequency; SETXFRQ is 0..1 × $8000_0000, default $8000_0000; SETQ before XINIT changes it | `:1288-1307` | — | — | "Set streamer NCO frequency to D" `:2071` | — | `:393`, `:5755` | `:288` |
| F7 | DDS/Goertzel: runs every clock; four-pin ADC input block; SINC1/SINC2 by D[23]; GETXACC returns X (cos) into D, Y (sin) into next S | `:1553-1705`; "up to four ADC bit streams summed together" `:1555`; four-pin block `:1563` | modes `X_DDS_GOERTZEL_SINC1/2` `:5272-5280` | names only `:1876` | GETXACC row `:2068-2070` | "Goertzel analysis: 4 ADC bit streams per cog" `:46` | `:398`, `:5752`; names `:6943-6944` | `:289` |
| F8 | Digital video: SETCMOD CMOD[8:7] = %10/%11 DVI fwd/rev; P2 clock = 10× pixel rate; NCO $0CCCCCCC+1; 640x480 at 25 MHz from 250 MHz | `:1707-1753`; worked HDMI program `:1755-1845` | — | — | "HDMI modulator" `:67` | "Digital Video: HDMI 480p @60fps, 720p @24fps" `:56` | — | — |
| F9 | Colorspace converter and analog video: SETCY/CI/CQ/CFRQ = D[31:0], SETCMOD = D[8:0]; output modes VGA/HDTV, NTSC/PAL composite + S-video, composite | `:1849-1959`; modes `:1918`, `:1932`, `:1946`; instruction list `:1855-1859` | — | "Colorspace Converter" named `:334` | `:69`; rows `:2034-2043` | "Analog Video: VGA/HDTV/NTSC/PAL" `:55` | glosses `:673-678`; rows `:5694-5708` | rows `:357-361` |
| F10 | FIFO use: one of hub-exec / streamer / software; RDFAST/WRFAST first; (cogs+11) stages; XINIT/XZERO/XCONT barred in hub exec "when the streamer mode engages the FIFO" | `:358`, `:3010-3022`, `:3047`, `:3112`, `:1458-1460` | "Hub-exec limitations apply (no RDFAST, XINIT, etc)" `:2829`; ORG blocks may use FIFO and streamer `:2869`, `:2919` | `:464` | `:665`, `:748-757` | — | — | hub-exec column `same` on the four rows `:253-256`; `FIFO IN USE` on RF/WF rows `:274-281` |
| F11 | Streamer reads lookup RAM; LUT 2nd port shared with the streamer in DDS/LUT modes; external write wins | `:474`, `:487-488` ("to be completed"), `:500` | LUT $000..$00F "ideal for streamer modes which use the LUT" `:2866`, `:2870`, `:2881` | `:378`, `:389` | `:57`, `:597`, `:615` | — | — | — |
| F12 | SCOPE data pipe: streamer records up to four time-aligned 8-bit ADC samples per clock; ADCs/Pins modes | `:1537-1551`, `:4511`, `:4553` | modes `X_nADC8_…` `:5251-5271` | `:1439`, `:1462` | — | — | — | — |
| F13 | Streamer events (event 10-13; POLL/WAIT/J rows) | `:2049-2052`, `:2172-2197`, `:2286-2289`, `:2571-2574` | `:5358-5361` | — | rows `:1873-1928` | — | `:531-582`, `:3390-3451`, `:4329-4396` | `:215-234`, `:305-324` |
| F14 | Encodings of the streamer instruction rows | `:5177-5197`, `:5219-5221`, `:5259-5261`, `:5279-5299`, `:5342-5346` | — | — | — | — | POLL `:3399`, `:3415`, `:3430`, `:3446`; J `:2780-2828`; WAIT `:4338-4389` | `:215-234`, `:253-256`, `:287-289`, `:305-324`, `:357-361` |
| F15 | SETDACS: bytes 3/2/1/0 of D to DAC3..DAC0, shown under "smart pins" | `:1268-1272` | — | — | `:1704` | — | `:443` ("smart pin … DACs"), `:5026-5027` | `:287` (group "Smart Pins") |
| F16 | LOGIC capture example: streamer records a smart pin's IN and its output state, 2 pins, 2-bit samples; a write mode | "WFBYTE … each time 8 bits of pin data accrue" `:1535`; mode `1101 … pp0a` `:1373` | "does an **RFBYTE** to save them" `:3697`; `xmode = $D0800000 + rxpin << 17 + samps` `:3709`; `wrfast` `:3727` (E-011) | — | — | — | — | — |

## Spec Sheet hand-off (the Datasheet-audit claims it could not compare, plus the topic-7 hand-off)

Source of the list: `sources/p2-spec-sheet/p2-spec-sheet-complete-extraction-audit.md` §5 rows 47 and 58-61 (the audit
marks them UNCOMPARED against the Datasheet), and `topic-07-results.md:42` (`SPEC:55`, "left to topic 12").

| Spec Sheet claim | Formal documents that state the fact | Verdict | Remarks |
|---|---|---|---|
| "Goertzel analysis: 4 ADC bit streams per cog" (`SPEC:46`; audit row 47) | SD:1555 "simultaneous Goertzel analysis on up to four ADC bit streams summed together"; SD:1563 "four-pin input block … one to four of these pins should be configured for ADC mode". DS:2068, PASM2:398/`:5752`, CSV:289 name the Goertzel accumulators but give no count; V55:5272-5280 and HM:1876 name the modes only | **AGREE** (with the Silicon Doc; no other document gives the count — silence) | The Silicon Doc sums the (up to) four streams into **one** sine/cosine accumulator pair (`:1563`, `:1602`); the Spec Sheet's phrase does not say whether it means four separate analyses. Read as "up to four streams per analysis" it agrees. Not a conflict on the words. |
| "Digital Video: HDMI **480p** @60fps, **720p** @24fps" (`SPEC:56`; audit rows 58-61) | 480p: SD:1751 "standard-compliant 640x480 digital video, which has a pixel rate of 25MHz, the P2 chip should be clocked at 250MHz", with a 640x480 program `:1755-1845`. HDMI exists: SD:57, DS:67 ("HDMI modulator"). **60 fps and 720p@24fps: no formal document states either** (5 prose captures searched for `720p|480p|1080p|fps|frame rate`: 0 hits) | **480p AGREE** (resolution only); **60 fps and 720p@24fps: silence**, not a conflict | The Silicon Doc's example does total 525 lines of 800 clocks at 25 MHz (`:1791-1816`, `:1826-1829`), i.e. about 59.5 Hz, but that is arithmetic on an example, not a statement. See "Gaps" for why this is not a GAP-NEW. |
| "Analog Video: VGA/HDTV/NTSC/PAL" (`SPEC:55`; topic-7 hand-off) | SD:1918 "VGA (R-G-B) / HDTV (Y-Pb-Pr)", `:1932` "NTSC/PAL Composite + S-Video", `:1946` "NTSC/PAL Composite" (colorspace-converter output modes, CMOD[6:5]); the other six documents name the converter but no video standard | **AGREE** (with the Silicon Doc; the rest silent) | |
| Protocol list: "Each Smart Pin can support almost any protocol, with a growing list of objects including … DVI, HDMI, HDTV … VGA" (`SPEC:15-18`) | SD:1707-1845: HDMI is the **streamer** driving 8 plain pins (a smart-pin drive mode is set on them, `:1783`) | Framing, not a conflict | The line lists objects (software) the P2 can run, not the hardware block that produces them. Topic 6b owns the list. |

## Pair results (21)

Numbering is matrix order: 1 SD, 2 V55, 3 HM, 4 DS, 5 SPEC, 6 PASM2, 7 CSV.

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | CONFLICT | F16 which FIFO operation saves captured pin data | SD:1535 (WFBYTE) · V55:3697 (RFBYTE) | **E-011** (`RESOLVED`, `SOURCE-ERRATA.md:835`) further side: current locators below | Same paragraph's own code is `wrfast` + `xinit ##xmode` (V55:3727-3728); `$D0800000` decodes to `1101 0000 w=1`, ppp = %011 (pins 55..24), D[17] = 0 = the "pp0a" 2-pin mode, so the example's "even pin" comment (V55:3705) is exactly SD's D[17] = 0 condition: AGREE on the mode. Agree: F4/F5 (every V55 value of table 100 matches the SD row's bit pattern, e.g. `X_IMM_16X2_1DAC2` = `0101 … PP1A` = SD:1329; the 16 `X_DACS_*` names map one-to-one onto SD:1421-1436, as topic 7 found), F11 (V55:2866 "LUT $000..$00F … streamer" = SD's `%bbbb00000` base with `%bbbb` = 0 for a 16-entry table), F7 (`X_DDS_GOERTZEL_SINC1/2` = SD:1395-1396, with SINC2 = D[23] = 1). V55:2829 "no RDFAST, XINIT, etc" is a shorthand for SD:358 (see Observed). |
| 2 | SD–HM | AGREE | F11, F12, F10, F1 | SD:500 · HM:389; SD:4511, :4553 · HM:1439, :1462; SD:358 · HM:464; SD:150-165, :1277 · HM:334 | — | HM repeats SD word for word on all four (LUT 2nd port, "external write gets priority", SCOPE data pipe "up to four time-aligned 8-bit ADC samples per clock", the hub-exec list with its "when the streamer mode engages the FIFO"). HM:1876's 78 `X_` names = the 78 SD modes and sub-fields (SD names none). |
| 3 | SD–DS | CONFLICT | F3 XZERO/XCONT wait or buffer | SD:1283-1284, :1407 · DS:2072, :2075 | **E-061** (`CONFIRMED`, `:1964`) further sides | DS states the buffered reading the bench (EF-197, per E-061) supports; SD's list words "(waits)" and its paragraph "They wait" read as the instruction stalling. Agree: F1 (SD:154, :159-161 = DS:57, :67-69), F2 rows (SD:1281-1285 = DS:2067-2075), F7 GETXACC (E-039, same side: below), F9 (SD:1855-1859 = DS:2039-2043 "D[31:0]", "D[8:0]"), F10 (SD:3010-3015 = DS:748-757; SD:358 = DS:665), F11 (SD:500 = DS:615, at lower precision: DS omits "external write gets priority"), F15 (SD:1270 = DS:1704). |
| 4 | SD–SPEC | AGREE | F7 Goertzel streams; F9 analog video; F8 HDMI 480p | SD:1555, :1563 · SPEC:46; SD:1918, :1932, :1946 · SPEC:55; SD:1751 · SPEC:56 | — | See the hand-off table. `SPEC:56`'s 60 fps and 720p@24fps have no counterpart in SD (silence). The Spec Sheet's "Counter Modes" etc. are other topics. |
| 5 | SD–PASM2 | CONFLICT | F3 XZERO/XCONT wait or buffer | SD:1283-1284, :1407 · PASM2:396-397, :5758, :5767 | **E-061** (`:1964`) further sides | Same reading as pair 3. Agree: F2 rows; F5 (PASM2:727 "78 streamer mode constants" = SD's 56 modes + 22 sub-fields, counted from V55's table and PASM2:6906-6987); F7 GETXACC wording (E-039 same side); F9 (PASM2:5696-5708 = SD:1855-1859; the glosses at PASM2:674-678, "luma (Y) value" etc., name what SD calls the CY/CI/CQ parameters at lower precision); F13 events (SD:2172-2197 = PASM2:3390-3451, :4329-4396 flag by flag; E-050 and E-049 put both on the same side against the bench, topic 10's ruling: noted, not a pair conflict); F14 (SD:5177-5180, :5194-5197, :5279-5282, :5296-5299 = PASM2:2780-2828, :3399-3446, :4338-4389 bit for bit); F15 (SD:1270 = PASM2:5027; PASM2:443's "smart pin … DACs" is SD:1262-1265's DACn-to-pin mapping at lower precision). |
| 6 | SD–CSV | CONFLICT | F3 XZERO/XCONT wait or buffer | SD:1283-1284, :1407 · CSV:255-256 | **E-061** (`:1964`) further sides | Agree: F14 (SD:5219-5221, :5259-5261, :5342-5346, :5177-5197, :5279-5299 = CSV:253-256, :287-289, :357-361, :215-234, :305-324; XSTOP `1100101 011 000…` = `XINIT #0,#0`, SD:5493), F9 (CSV:357-361 = SD:1855-1859), F7 (CSV:289, E-039 same side), F15 (SD:1270 = CSV:287). E-046's `ZCONT`/`SETXFREQ` (SD:2286-2287, :1705) are SD against itself: the CSV spells both correctly. |
| 7 | V55–HM | AGREE | F5 the 78 `X_` names; F11; F10 | V55:5043-5341 · HM:1876; V55:2866, :2881 · HM:378; V55:2829 · HM:464 | — | The two lists hold the same 78 names (V55 table 100: 56 modes, 16 `X_DACS_*`, 2 `X_PINS_*`, 2 `X_WRITE_*`, 2 `X_ALT_*`; HM:1876 adds `XCONT`/`XINIT`, which are instructions, not constants). |
| 8 | V55–DS | AGREE | F1/F11 streamer lookup; F10 hub-exec limits | V55:36, :2866 · DS:57, :597; V55:2829 · DS:665 | — | Thin. The streamer's LUT use agrees; V55:2829 is the shorthand noted below. |
| 9 | V55–SPEC | AGREE | F7 Goertzel exists; F1 video | V55:5272-5280, :36 · SPEC:46, :55-56 | — | Thin: V55 names the two Goertzel modes and says the LUT freeing supports "1/2/4-bit video"; the Spec Sheet's figures (4 streams, resolutions) are not in V55. |
| 10 | V55–PASM2 | AGREE | F5 the 78 constants; F7 modes; F13 | V55:5043-5341 · PASM2:726-727, :6906-6987; V55:5358-5361 · PASM2:531-534 | — | PASM2:6906-6987 is the same 78 names (counted: 82 list lines less four table markers). Topic 10 already compared the events (E-050 same side). |
| 11 | V55–CSV | AGREE | F2 operand forms | V55:3728, :3732 · CSV:253, :322 | — | Thin: `xinit ##xmode,#0` and `waitxfi` use the CSV's `{#}D,{#}S` and no-operand forms; no other shared fact. |
| 12 | HM–DS | AGREE | F11, F10, F1 | HM:378, :389 · DS:597, :615; HM:464 · DS:665; HM:334 · DS:69 | — | HM:389 gives "the external write gets priority"; DS:615 gives only "not intended to be used simultaneously": different precision. |
| 13 | HM–SPEC | SILENT | — | HM:334, :1439, :1462, :1876 · SPEC:46, :55-56 | — | HM states the streamer's parts, the SCOPE pipe and reserved-word names; SPEC states Goertzel stream count and video standards. HM's `X_DDS_GOERTZEL_*` names (`:1876`) are a reserved-word list, not a statement of the capability. No fact in common once read. |
| 14 | HM–PASM2 | AGREE | F5 the 78 constants; F1 | HM:1876 · PASM2:6906-6987, :727; HM:334 · PASM2:673-678 | — | Same 78 names; HM:334's "Colorspace Converter" and PASM2:673's group heading name the same block. |
| 15 | HM–CSV | AGREE | F10 hub-exec use of XINIT/XZERO/XCONT | HM:464 · CSV:253-256 | — | Different precision, no wrong value: HM bars them "when the streamer mode engages the FIFO"; the CSV's hub-exec column reads `same` (clocks 2 and 2+) on the four rows and marks only RDFAST/WRFAST/FBLOCK/RF*/WF* `FIFO IN USE` (`:250-252`, `:274-281`). The CSV's column is a timing column and does not claim every mode runs there; the missing qualifier is an incompleteness, not filed (ruling: incompleteness with no wrong value). Noted for topic 11, which reads the same column. |
| 16 | DS–SPEC | AGREE | F8 HDMI exists; F7 Goertzel exists | DS:67, :2068 · SPEC:56, :46 | — | Thin, and the audit's point stands: DS gives no Goertzel stream count and no video resolution (`DS:55` "four fast ADC input channels" is the ADC count, not Goertzel's). Silence on the figures. |
| 17 | DS–PASM2 | AGREE | F2, F7, F9, F13 | DS:2067-2075, :2039-2043, :1873-1928 · PASM2:5750-5767, :5694-5708, :2780-2828, :3390-4396 | — | Row for row the same text (PASM2's table 204 is DS's table); both put the buffered wording on XZERO/XCONT (E-061's right side), both carry E-039's capture-and-clear wording (same side). |
| 18 | DS–CSV | AGREE | F2, F9, F13, F15 | DS:2067-2075, :2039-2043, :1873-1928, :1704 · CSV:253-256, :288-289, :357-361, :215-234, :305-324, :287 | — | Word for word, clocks included (XINIT/XSTOP/SETXFRQ/GETXACC 2; XZERO/XCONT 2+). |
| 19 | SPEC–PASM2 | AGREE | F7 Goertzel exists | SPEC:46 · PASM2:398, :5752 | — | Thin: PASM2 states the Goertzel accumulators; no stream count, no video fact. |
| 20 | SPEC–CSV | AGREE | F7 Goertzel exists | SPEC:46 · CSV:289 | — | Thin, as pair 19. |
| 21 | PASM2–CSV | AGREE | F2, F9, F13, F14, F15 | PASM2:5750-5767, :5694-5708, :2780-2828, :3399-3446, :4338-4389, :5027 · CSV:253-256, :288-289, :357-361, :215-234, :305-324, :287 | — | PASM2's table 204 and the CSV rows are the same text; every POLL/WAIT/J XMT-XFI-XRO-XRL opcode word is bit-identical (PASM2:3399 `000001011`, :3415 `000001010`, :3430 `000001101`, :3446 `000001100`; J :2780/:2796/:2811/:2827; WAIT :4338/:4355/:4372/:4389). E-061 and E-039: same side. |

**Count.** 21 rows = the matrix's 21. AGREE 16 · CONFLICT 4 · SILENT 1 · UNDECIDED 0.
CONFLICT rows: 1, 3, 5, 6. SILENT row: 13. AGREE rows: 2, 4, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21.

**Existing E-rows linked** (each re-located by reading the entry at its line on 2026-11-30):
E-011 (`RESOLVED`, `SOURCE-ERRATA.md:835`) pair 1; E-061 (`CONFIRMED`, `:1964`) pairs 3, 5, 6.
Noted, not pair conflicts: E-013 (`CONFIRMED`, `:699`, SD against itself: "In every mode" `SD:1443` against the four-pin
block `SD:1563`; no other document states the claim); E-032 (`CONFIRMED`, `:1210`, SD:1409 against SD:1298; no other
document gives the 1/3 value); E-039 (`CONFIRMED`, `:1416`, the capture-and-clear wording is on the same side in SD,
DS, PASM2 and CSV: pairs 3, 5, 6, 17, 18, 21); E-046 (`CONFIRMED`, `:1603`, SD against itself; none of the other six
captures carries `ZCONT` or `SETXFREQ`: `grep -c` 0 each); E-049 (`CONFIRMED`, `:1672`) and E-050 (`CONFIRMED`,
`:1698`) (SD and PASM2 on the same side against the bench; topic 10's ruling); E-078 (`CONFIRMED`, `:2326`, SD against
itself: the HDMI program's 5 ms against its clock table); E-015 (`CONFIRMED`, `:752`; the streamer's own rule
"it is necessary to do a RDFAST sometime beforehand", SD:1458, and DS:751 fall here, but E-015 is an omission in the
KNOWN SILICON BUGS section and no second document speaks: topic 11's).
Gaps touched, unchanged: G-037 (`OPEN — not on our rig`, `KNOWLEDGE-GAPS.md:65`; the streamer/SCK pad), G-038 (`OPEN —
not on our rig (the remainder)`, `:66`; lanes of the wrap-around groups, whose rule is SD:1443-1452), Q-009 (`:112`),
Q-011 (`:114`; the "LUT as a smart-pin data source" lists, SD:476 / DS:599 / HM:379, a different mechanism from
SD:1318, :1340).

**Negative control.** The sweep head maps no kind-(ii) entry to topic 12. The streamer entries the head's register
holds were each found again from these passages: E-061 on pairs 3, 5, 6; E-011 on pair 1; E-013, E-032, E-039, E-046,
E-050, E-078 as in-document or same-side notes. The tool's own topic-12 control (the Prop Plug capture, 0 hit lines) is
the arbiter's.

## Proposed entries (placeholder IDs; the arbiter allocates)

**None.** Every conflict this topic carries is already filed. No NEW-n, F-NEW-n or GAP-NEW-n is proposed.

### Additions proposed to existing rows (no new ID)

- **E-011** — current locators (the entry cites the old captures `spin2-v55-text.txt:1144` and
  `silicon-doc/p2-documentation.txt:3961-3966`, `:3604-3605`): the claim is `spin2-v55-text-2026-11-27.txt:3697`
  (*"it does an RFBYTE to save them to hub RAM"*), the code is `:3709` (`xmode = $D0800000 + rxpin << 17 + samps`),
  `:3727` (`wrfast #0,buffaddr`), `:3728` (`xinit ##xmode,#0`); the Silicon Doc's accrual rule is
  `silicon-doc-text.txt:1535` (*"a WFBYTE will be done each time 8 bits of pin data accrue"*) and its WRFAST rule
  `:1460`. Decoded here: `$D0800000` = `1101 0000 1000 0000 …`, mode `1101 dddd wppp pp0a` (SD:1373), w = 1, pin group
  %011, D[17] = 0.
- **E-061** — further sides on the buffered reading (the bench-supported side): DS `p2-datasheet-text.txt:2072`
  (XCONT) and `:2075` (XZERO), *"Buffer new streamer command to be issued on final NCO rollover of current command"*;
  CSV `…Sheet1.csv:255` (XZERO), `:256` (XCONT), same sentence; PASM2 `pasm2-manual-text-2026-11-27.txt:396-397`,
  `:5758`, `:5767`. They say the command is buffered; the Silicon Doc's `:1283-1284` and `:1407` are the "waits"
  wording the entry records.
- **E-039** — further "Also" rows (the entry lists SD:1285, :1604, :1608, PASM2:398 and CSV:289): the Datasheet's
  *"Get the streamer's Goertzel X accumulator into D and the Y accumulator into the next instruction's S, clear
  accumulators."* (`p2-datasheet-text.txt:2068-2070`) and the PASM2 Manual's instruction-table row with the same words
  (`pasm2-manual-text-2026-11-27.txt:5752`).

## Proposed corrections entries

None. No code difference in served YAML follows from anything recorded here (the served hub-exec wording already
carries SD's qualifier: `language/pasm2/hubexec.yaml:30`, `architecture/fifo.yaml:24` — read as a comparison, not as
evidence).

## Gaps (facts no document settles)

**None proposed.** The Spec Sheet's three capability claims were each put to the need test of the topic-10 ruling
(a gap is opened where code or a served page needs the fact; "no gap is opened for what … no code needs"):

- *Goertzel, 4 ADC bit streams per cog*: stated by SD:1555, :1563 and agreed. Nothing missing.
- *HDMI 480p*: SD:1751 states 640x480 at a 25 MHz pixel rate (250 MHz clock). Agreed.
- *HDMI 60 fps and 720p @24fps*: no formal document states either. The Spec Sheet is the only Parallax statement and
  no formal document can contradict it. A GAP-NEW is **not** proposed: nothing in our KB or our code needs it
  (`grep -rn -i -E "720p|480p" deliverables/ai/P2 --include=*.yaml` finds nothing, run as a comparison only); whether
  a 720p mode fits is a matter of the blanking an object chooses against the SD:1751 rule (P2 clock = 10 × pixel rate)
  and the clock limit, which no document computes. Left as recorded silence; the audit's UNCOMPARED rows 58-61 become
  "480p agrees with SD:1751; 60 fps and 720p@24 silent in all six other formal documents".

## Observed, not filed (for the arbiter)

- **V55:2829** — *"Hub-exec limitations apply (no RDFAST, XINIT, etc)"* is a shorthand for the three-document rule
  (SD:358 = HM:464 = DS:665, "XINIT / XZERO / XCONT - when the streamer mode engages the FIFO"); it drops the
  qualifier but names no wrong value. Recorded AGREE with a note (pairs 1, 7, 8). No bench result covers XINIT in hub
  execution (`EF-INDEX.md` searched for `hub-exec` with streamer: none). Not filed.
- **CSV:253-256** — the hub-exec clock cell reads `same` for XINIT/XSTOP/XZERO/XCONT, where the FIFO instructions read
  `FIFO IN USE`: see pair 15. For topic 11's executor, who reads the same column.
- **Handed to topic 11 (not a streamer fact):** the hub-execution address range reads `$00400..$FFFFF` in SD:3009 and
  DS:747 but **`$00400 to $7FFFF`** in HM:457 (the next paragraph of the same HM section, HM:460-464, is a pair 2 hit).
  Searched `SOURCE-ERRATA.md` for `7FFFF|FFFFF`: no entry. Possibly a 512 KB hub against the 1 MB address map
  (SD:3020 "the entire 1MB hub map"); topic 11 owns it.
- **SD:480-485** — the capture carries a reviewer's remark in the body text of LOOKUP RAM (*"So please tell me which
  instructions can use Lookup RAM. I do not want to dig throught he docs to find it."*) and SD:487-490 are empty
  headings ("STREAMER ACCESS (to be completed.)"). Neither is a statement of the document; the second means the Silicon
  Doc's one dedicated "streamer access" section is a placeholder, so the streamer's use of the LUT is stated only in
  the mode table and paragraphs at SD:1318-1345 and :1462-1472.
- **Streamer default NCO value** (`$8000_0000`, one rollover per clock, SD:1296) is stated only by the Silicon Doc;
  V55's LOGIC example relies on it ("On every clock", V55:3697) without stating it. Silence, not a conflict.
- **PASM2:674-678** glosses ("Set colorspace luma (Y) value", "… chrominance in-phase (I) value", …) name the CY/CI/CQ
  parameters by their output role; SD:1865-1867 shows each is a coefficient set plus an offset (`CY[31:24]`,
  `[23:16]`, `[15:8]`, `[7:0]`), and DS/CSV/PASM2's tables say "parameter to D[31:0]". Lower precision, no value
  contradicted; not filed.
- **PASM2:443** — SETDACS "Set smart pin digital to analog converters (DACs)" and the CSV's group "Smart Pins": the
  cog's four DAC channels drive the DACs of the smart pins numbered `%XXXXnn` (SD:1260-1265); one mechanism at two
  precisions. Topic 7 compared SETDACS (F14) with the same result.
- **Self-consistency checks run on the worked examples (all agree, nothing filed):** the HDMI program's masks decode
  against SD's table (`$70810000` = `0111 0000 e=1 ppp=000 0001` = imm 1x32 → 32-pin + 4-DAC8, `hdmi_base<<17` = pins
  47..16; `$B0850000` = `1011 … 0101` = RFWORD → RGB16; counts 16 + 96 + 48 + 640 = 800 clocks per line);
  `rdfast ##640*350*2/64` = 7000 blocks fits D[13:0]; `setcmod #$100` = CMOD[8:7] = %10 (DVI fwd); the Goertzel
  program's `freq` = 1/256 of the clock = `$0080_0000` against `_clkfreq = 256_000_000`, and its `dds_d`/`dds_s`
  fields against SD:1563-1597; CFRQ 3.579545 MHz at 80 MHz = `$0B74_5CFE` (checked by arithmetic: 192,175,358).
- **Naming only:** PASM2 calls XRL the "streamer-LUT-RAM-rollover" flag (`:534`, `:3436`) and defines it as SD does
  (`$1FF` read); already noted in topic 10.

## Questions

None.
