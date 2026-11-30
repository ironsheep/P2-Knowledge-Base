# Topic 13c — pin electrical: pull-ups and pull-downs: pair results (task «#504», sub-topic 13c)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, Splits table: **13c k = 14, 91 pairs**.
Hits: `engineering/ingestion/_staging/conflict-sweep/topic-13c/hits-13c.txt` (65 lines). Every hit was read in place with its
neighbours; passages read beyond the hits are named as such. No register, YAML, manual or capture was edited.

**Capture keys** (all under `engineering/ingestion/sources/`; matrix order = pair order):

| # | Key | Document | Capture |
|---|---|---|---|
| 1 | SD | Propeller 2 Documentation v35 (Silicon Doc) | `silicon-doc/silicon-doc-text.txt` |
| 2 | V55 | Spin2 Documentation v55 | `spin2-v55/spin2-v55-text-2026-11-27.txt` |
| 3 | HM | P2 Hardware Manual, 2022-11-01 | `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` |
| 4 | DS | P2 Datasheet, 2022/11/01 | `p2-datasheet/p2-datasheet-text.txt` |
| 5 | ROM | ROM Booter v33_01j listing (silicon) | `rom-booter/rom_booter_v33_01j.lst` |
| 6 | EVAL | #64000 Eval Board Rev C guide v2.0 29/6/2020 | `p2-eval-board/p2-eval-board-text.txt` |
| 7 | EC | P2 Edge Module #P2-EC v3.0 6/3/2022 | `edge-standard-module/edge-standard-module-text.txt` |
| 8 | EC32 | P2 Edge Module #P2-EC32MB v2.0 5/23/2022 | `edge-32mb-module/edge-32mb-module-narrative.txt` |
| 9 | HYP | HyperRAM / HyperFlash add-on (#64004-ES) | `hyperRam-n-hyperFlash/hyperram-hyperflash-text.txt` |
| 10 | CLICK | P2 Click adapter | `p2-click-adapter/p2-click-adapter-netlist.md` |
| 11 | MOT | Universal Motor Driver #64010 v2.0 5/5/2022 | `p2-universal-motor-driver/p2-universal-motor-driver-text.txt` |
| 12 | MSD | microSD Add-on #64009 v1.0 3/08/2021 | `p2-microSD-addon/p2-microSD-addon-text.txt` |
| 13 | RTC | P2 RTC Add-on #64013 v1.0 11/29/2022 | `P2-RTC-Add-on/P2-RTC-Add-on-text.txt` |
| 14 | HD | P2 HD Audio Add-on #64014 | `P2-HD-Audio-Add-on/P2-HD-Audio-Add-on-text.txt` + `…-complete-extraction-audit.md` (schematic zone tables) |

Read beyond the hits and used below: HM Table 5/6 and its footnotes (`:270-291`), HM drive legend (`:858-873`), DS drive legend
(`:1131-1147`), DS boot text (`:372-461`), V55 `P_HIGH_*` rows (`:4864-4886`), the Eval Board / Edge boot switch tables and pin
lists, ROM `:214-343`, `:1009-1056`, and every ROM `wrpin` (grep). Those drive-ladder passages are topic 13b's keyword
lines; they are the Against sides of E-004 and E-010 and are read here only to rule the pairs that carry those entries.

## Fact table (what each document states on 13c)

Facts: **A** boot-pin pulls (P59/P60/P61; topic 8a's, linked not re-filed) · **B** USB-mode idle resistors on the chip ·
**C** RESn pull-up · **D** the chip's own pull-up capability — what the I/O pin offers (E-004, E-010) · **E** the drive ladder
(the chip documents' own answer to D) · **F** P62 pull-up (hand-off) · **G** board-fitted resistors, each board's own.

| Fact | SD | V55 | HM | DS | ROM | EVAL | EC | EC32 |
|---|---|---|---|---|---|---|---|---|
| A | Table 36: P59 pull-up = serial overrides; P61 pull-up = SPI; P61 pull-up + P59 pull-down = fast boot; "no pull-up" on P61 and "pull-up (built into SD card)" on P60 = SD (`:4745-4784`). Prose: "external pull-up resistor … sensed" P61/P60 (`:4800-4806`), loader preempted "with a pull-up resistor on P60" (`:4827`) — E-029 | — | Boot Pattern table, key "floating ƒ, pull-up ⇧, pull-down ⇩" (`:272-279`); P60 "⨯" on flash rows, "⇧²" (fn 2 "Built into microSD card", `:283`) on SD rows; the 15 ms sentence has no P60 clause (`:1596`) | boot pattern on P59-P61 named, no pull wording in its text (`:437`, `:450`); circuits are figures | probes by code: `check_pullup` = drive low, float, wait, `testp` (`:339-343`); pull-up on P59 → serial (`:218-221`), P61 → SPI (`:226-227`), P60 (also sd_cs) → SD (`:232-233`, `:286-289`); `check_pulldn` on P59 after `drvh` (`:329-332`); `_SDcard_Init1` tests sd_cs pull-up (`:1046-1051`) for the monitor's Run/Load file commands only — the boot path calls `_SDcard_Init0` (`:1009`), consistent with the history line "remove SD_CS pull-up check for Start_SDcard" (`:91`) | switch table: FLASH / ▽ ON = fast boot; no P60 setting (`:637-658`); "Common LDO … common pull-up voltage for boot mode features" (`:709-712`) | "△ and ▽ … P59; one with a pull-up resistor to 3.3V, and the other with a pull-down resistor to GND" (`:203-205`); same switch table (`:209-225`) | same Tip (`:241-243`) and table |
| B | USB smart-pin IDLE: host = two 15k pull-downs, device = 1.5k pull-up and a float (`:4583`, `:4599`); the FPGA has none (`:4579`) | — | — | — | — | — | — | — |
| C | — | — | RESN "Connect to a resistor to pull up to 3.3 V" (`:248`) | same (`:310`); "must always have a pullup resistor to 3.3 V (typically 10 KΩ)" (`:335`, `:365`) | — | RESn "MUST be pulled up, typically with 10K" (`:904`) | RESn "Internally pulled up to 3.3V with 10K" (`:381`) | same (`:530`) |
| D / E | "Separate drive modes for high and low output: logic / 1.5 k / 15 k / 150 k / 1 mA / 100 µA / 10 µA / float" (`:206`); no pull selector | `P_HIGH_1K5`/`_15K`/`_150K` "Drive high …" (`:4864-4874`); `P_HIGH_FLOAT` `%111<<11` "Float high" (`:4884-4886`) | HHH/LLL "Drive" ladder (`:862`); "DIR … 0: input (float), 1: output (drive)" (`:872`) | ladder (`:117`, `:1139-1147`); same DIR legend (`:1144`) | `mtxf = %111<<11+%01_11110_0` "float on high" (`:437`, `:679`) = HHH %111, the ladder's Float; **no WRPIN in the listing selects a pull** (every `wrpin` is serial/ADC-calibration/timing, grep) | "pin pull-ups activated" (`:742`) — E-010 claim | "pull-ups activated" (`:242-243`) — E-010 claim | same (`:313-314`) — E-010 claim |
| F | P62 "normally driven continuously", open-drain when a mask is non-0 (`:4825`); no pull statement | v35v (2022-09-11): P62 "now held high before DEBUG, in case no pull-up resistor is present on P62 … early P2 Edge modules which don't have serial pull-ups" (`:90-92`) | — | — | `tx_pin` floats on high when a mask is non-0 (`:437`, `:679`); probes pulls on P59-P61 only | pin list P62/P63 USB roles only (`:886`, `:892`) | P62/P63 Prop-Plug roles only (`:370-372`) | same (`:483-489`) |
| G | — | — | — | — | — | external pull-ups optional at the P56-P63 header (`:742-747`) | LED buffer: not impacted by "external pull-up resistors" (`:236-240`) | same (`:309-313`) |

| Fact | HYP | CLICK | MOT | MSD | RTC | HD |
|---|---|---|---|---|---|---|
| G (board) | 10 kΩ pull-up CS# to 3.3 V on each HyperBUS device (`:123`); RSTO# open-drain, "external pull-up resistance will pull RSTO# High" (`:102-103`) | "No passives appear on the sheet" — a reading of the netlist (`:167`) | H and L PWM pins have pull-downs, default low, MOSFETs off if unconnected (`:619-622`); U/V/W Hall inputs: series 3.9 kΩ and a 3.9 kΩ pull-up to 3.3 V (`:690-693`, `:775-779`) | DET card detect: "Internal 470K pull-up to 3V3, active low when card inserted" (`:123`); MISO series 240R "for P2 boot compatibility" (`:115-116`) | no board resistor stated (E-004's gap, G-039 :67 OPEN, G-013 :41) | schematic #64014 Rev A, sheet 2 (64014A ADC board), zone *Pullups/Downs* (crops `pullups`, `u101-top`, `bom`; audit `:167-169`): R111 2.2K TVDD → IO+6 (SCL), R113 2.2K TVDD → IO+7 (SDA), R105 100K VSS2 → IO+0 (PDN, "PDN Pulldown"), all READ; BOM `:131`, `:133`. Guide `:55`: MIC inputs have a "configurable voltage pull-up" for analog microphones — the AK5704's mic bias, not a P2 pin |
| D | — | — | — | — | Code Tip: "set the I2C output mode to use 3.3 k-ohm pull-up" and "set the P2 Smartpin … input mode to 150 k-ohm pull-up" (`:74-77`) — E-004 claim | — |

## Pair results (91)

Verdict rule: a pair is judged on the facts both documents state. A chip document against a board guide on D is the
E-004 / E-010 comparison (their Against rows are the chip documents' ladder passages, E). Two documents carrying the same
wrong sentence agree with each other (as E-040's shared slip was ruled in 8a). Boards' own resistors are board facts and
are not set against another board.

| # | Pair | Verdict | Fact compared | Passages | E-row link | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | AGREE | E (drive ladder, no pull selector) | SD:206 · V55:4864-4874 | — | |
| 2 | SD–HM | CONFLICT | A (the P60 pull-up clause) | SD:4805-4806, 4827 · HM:277, 1596 | E-029 (CONFIRMED, SOURCE-ERRATA.md:1108) | E and the Table 36/HM table rows otherwise agree. |
| 3 | SD–DS | AGREE | E | SD:206 · DS:117, 1139-1147 | — | DS states no pull in its boot text (`:437`, `:450`); SD's boot facts have no DS counterpart. |
| 4 | SD–ROM | CONFLICT | A | SD:4805-4806, 4827, 4757-4768 · ROM:218-238, 286-291, 318-334 | E-029 (CONFIRMED, :1108); E-040 (CONFIRMED, :1445) | 8a pair 5. Probe mechanism and P59/P61 selection agree (SD Table 36 = ROM:218-233, 329-332). |
| 5 | SD–EVAL | CONFLICT | (a) A; (b) D | (a) SD:4805-4806 · EVAL:649-650 · (b) SD:206 · EVAL:742 | E-029 (further side, already listed); E-010 (RESOLVED, SOURCE-ERRATA.md:545) — SD a further Against side | EVAL's "common pull-up voltage" (`:710`) is compatible with Table 36. |
| 6 | SD–EC | CONFLICT | (a) A; (b) D | (a) SD:4805-4806 · EC:218-219 · (b) SD:206 · EC:242-243 | E-029 (already listed); E-010 (RESOLVED, :545) | The Tip (`:203-205`, P59 pull-up / pull-down) is what Table 36 and the ROM read. |
| 7 | SD–EC32 | CONFLICT | as 6 | SD:4805-4806 · EC32:273-274 · SD:206 · EC32:313-314 | E-029; E-010 | |
| 8 | SD–HYP | SILENT | — | — | — | HYP's CS# pull-up is a board resistor on a HyperBUS line; SD states no such fact. |
| 9 | SD–CLICK | SILENT | — | — | — | |
| 10 | SD–MOT | SILENT | — | — | — | |
| 11 | SD–MSD | SILENT | — | SD:4774-4782 · MSD:123 | — | SD's "pull-up (built into SD card)" is the card's own on P60; MSD's DET pull-up is a different line; MSD states nothing of the card's. |
| 12 | SD–RTC | CONFLICT | D | SD:206 · RTC:74-77 | E-004 (RESOLVED, :373) — SD a further Against side (already in E-004's 6b addition) | |
| 13 | SD–HD | SILENT | — | — | — | SD's B (USB-mode resistors) and HD's board resistors share no object. |
| 14 | V55–HM | AGREE | E; F | V55:4864-4874, 90-92 · HM:862, 872 | — | HM states nothing on P62 pulls. |
| 15 | V55–DS | AGREE | E | V55:4864-4886 · DS:1139-1147 | — | |
| 16 | V55–ROM | AGREE | E (HHH %111 = float) | V55:4884-4886 · ROM:437, 679 | — | The ROM's `%111<<11` is V55's `P_HIGH_FLOAT` pattern, decoded from the bit layout (V55 `:4864-4886` rows). V55:92 (P62 held high in case no pull-up) says nothing the ROM contradicts: the ROM states no P62 pull-up. |
| 17 | V55–EVAL | CONFLICT | D | V55:4871 · EVAL:742 | E-010 (RESOLVED, :545) | V55's `P_HIGH_15K` row is E-010's own Against row (old `:1504`, now `:4870-4871`). |
| 18 | V55–EC | CONFLICT | D | V55:4871 · EC:242-243 | E-010 | F: EC states nothing on P62/P63 pulls — see the hand-off ruling. |
| 19 | V55–EC32 | CONFLICT | D | V55:4871 · EC32:313-314 | E-010 | |
| 20 | V55–HYP | SILENT | — | — | — | |
| 21 | V55–CLICK | SILENT | — | — | — | |
| 22 | V55–MOT | SILENT | — | — | — | |
| 23 | V55–MSD | SILENT | — | — | — | |
| 24 | V55–RTC | CONFLICT | D | V55:4873-4874 · RTC:76-77 | E-004 (RESOLVED, :373) | E-004's Against row, current capture `:4873-4874`. |
| 25 | V55–HD | SILENT | — | — | — | |
| 26 | HM–DS | AGREE | C; E | HM:248, 862, 872 · DS:310, 335, 1139-1147, 1144 | — | The DIR legends are word for word. |
| 27 | HM–ROM | CONFLICT | A (flash fail with P60 pulled up) | HM:276-277 · ROM:286-291 | E-040 (CONFIRMED, :1445) | 8a pair 30. Fast-boot and P59/P61 selection agree (HM:274-277 · ROM:218-233, 329-332). |
| 28 | HM–EVAL | CONFLICT | D | HM:862, 872 · EVAL:742 | E-010 (RESOLVED, :545) — HM a further Against side | A agrees (HM table and EVAL switch table read the same; both share E-040's slip). C agrees (HM:248 · EVAL:904). |
| 29 | HM–EC | CONFLICT | D | HM:862, 872 · EC:242-243 | E-010 | A, C agree (EC:203-205 · HM:273-279; HM:248 · EC:381). |
| 30 | HM–EC32 | CONFLICT | D | HM:862, 872 · EC32:313-314 | E-010 | |
| 31 | HM–HYP | SILENT | — | — | — | |
| 32 | HM–CLICK | SILENT | — | — | — | |
| 33 | HM–MOT | SILENT | — | — | — | |
| 34 | HM–MSD | SILENT | — | HM:283 · MSD:123 | — | HM's "built into microSD card" is the card's CS pull-up; MSD's pull-up is on DET. |
| 35 | HM–RTC | CONFLICT | D | HM:862, 872 · RTC:76-77 | E-004 (RESOLVED, :373) — HM further side (already in E-004's 6b addition) | |
| 36 | HM–HD | SILENT | — | — | — | |
| 37 | DS–ROM | AGREE | E (HHH %111 = float) | DS:1147 · ROM:437, 679 | — | DS states no boot pull in its text; 8a pair 41 (DS:420-423 · ROM:286-291, E-040) rests on passages outside this unit's hits and is not repeated. |
| 38 | DS–EVAL | CONFLICT | D | DS:1144, 1131-1147 · EVAL:742 | E-010 (RESOLVED, :545) | DS's legend is E-010's own Against row. C agrees (DS:335 · EVAL:904, both "10K"). |
| 39 | DS–EC | CONFLICT | D | DS:1144 · EC:242-243 | E-010 | C agrees (DS:335 · EC:381). |
| 40 | DS–EC32 | CONFLICT | D | DS:1144 · EC32:313-314 | E-010 | C agrees (DS:335 · EC32:530). |
| 41 | DS–HYP | SILENT | — | — | — | |
| 42 | DS–CLICK | SILENT | — | — | — | |
| 43 | DS–MOT | SILENT | — | — | — | |
| 44 | DS–MSD | SILENT | — | — | — | |
| 45 | DS–RTC | CONFLICT | D | DS:1144, 117 · RTC:76-77 | E-004 (RESOLVED, :373) | E-004's Against row (old `:1144`; current `:1144`). |
| 46 | DS–HD | SILENT | — | — | — | |
| 47 | ROM–EVAL | CONFLICT | A (flash fail with P60 pulled up) | ROM:286-291 · EVAL:645-650 | E-040 (CONFIRMED, :1445) — EVAL a further claim side (8a pair 61) | |
| 48 | ROM–EC | CONFLICT | as 47 | ROM:286-291 · EC:215-219 | E-040 | 8a pair 62. P59 Tip agrees with ROM:218-221, 329-332. |
| 49 | ROM–EC32 | CONFLICT | as 47 | ROM:286-291 · EC32:264-274 | E-040 | 8a pair 63. |
| 50 | ROM–HYP | SILENT | — | — | — | HYP's CS# is a HyperBUS line, not the boot SPI_CS the ROM probes. |
| 51 | ROM–CLICK | SILENT | — | — | — | |
| 52 | ROM–MOT | SILENT | — | — | — | |
| 53 | ROM–MSD | SILENT | — | ROM:230-233, 1046-1051 · MSD:123 | — | ROM tests the card's pull-up on sd_cs (P60); MSD fits a pull-up on DET, a different line, and states none for CS. |
| 54 | ROM–RTC | SILENT | — | — | — | |
| 55 | ROM–HD | SILENT | — | — | — | |
| 56 | EVAL–EC | AGREE | A; C; D; G | EVAL:637-658, 904, 742, 745-746 · EC:209-225, 381, 242-243, 236-239 | — | Same switch tables; both carry E-040's and E-010's wording, so neither is set against the other. |
| 57 | EVAL–EC32 | AGREE | as 56 | EVAL:637-658, 904, 742 · EC32:241-243, 530, 313-314 | — | EC32's LEDs are P38/P39 (`:307`), EVAL's P56-P63: board facts, topic 14. |
| 58 | EVAL–HYP | SILENT | — | — | — | |
| 59 | EVAL–CLICK | SILENT | — | — | — | EVAL suggests a breakout board add header pull-ups (`:744`); CLICK has none drawn (`:167`) — compatible. |
| 60 | EVAL–MOT | SILENT | — | — | — | |
| 61 | EVAL–MSD | SILENT | — | — | — | |
| 62 | EVAL–RTC | AGREE | D | EVAL:742 · RTC:74-77 | — | Both assert a P2-side pull-up capability (the same defect class, E-010 "Same defect class as E-004"); neither is set against the other. |
| 63 | EVAL–HD | SILENT | — | — | — | |
| 64 | EC–EC32 | AGREE | A; C; D | EC:203-205, 381, 242-243 · EC32:241-243, 530, 313-314 | — | Same text. |
| 65 | EC–HYP | SILENT | — | — | — | |
| 66 | EC–CLICK | SILENT | — | — | — | |
| 67 | EC–MOT | SILENT | — | — | — | |
| 68 | EC–MSD | SILENT | — | — | — | |
| 69 | EC–RTC | AGREE | D | EC:242-243 · RTC:74-77 | — | As pair 62. |
| 70 | EC–HD | SILENT | — | — | — | |
| 71 | EC32–HYP | SILENT | — | — | — | |
| 72 | EC32–CLICK | SILENT | — | — | — | |
| 73 | EC32–MOT | SILENT | — | — | — | |
| 74 | EC32–MSD | SILENT | — | — | — | |
| 75 | EC32–RTC | AGREE | D | EC32:313-314 · RTC:74-77 | — | As pair 62. |
| 76 | EC32–HD | SILENT | — | — | — | |
| 77 | HYP–CLICK | SILENT | — | — | — | |
| 78 | HYP–MOT | SILENT | — | — | — | |
| 79 | HYP–MSD | SILENT | — | — | — | |
| 80 | HYP–RTC | SILENT | — | — | — | |
| 81 | HYP–HD | SILENT | — | — | — | |
| 82 | CLICK–MOT | SILENT | — | — | — | |
| 83 | CLICK–MSD | SILENT | — | — | — | |
| 84 | CLICK–RTC | SILENT | — | — | — | |
| 85 | CLICK–HD | SILENT | — | — | — | CLICK's "no passives" is its own netlist; HD's resistors are HD's. |
| 86 | MOT–MSD | SILENT | — | — | — | |
| 87 | MOT–RTC | SILENT | — | — | — | |
| 88 | MOT–HD | SILENT | — | — | — | |
| 89 | MSD–RTC | SILENT | — | — | — | |
| 90 | MSD–HD | SILENT | — | — | — | |
| 91 | RTC–HD | SILENT | — | RTC:74-77 · HD audit :167-168 | — | Both are I2C add-ons. RTC states no board resistor (the open question in G-039, OPEN, KNOWLEDGE-GAPS.md:67, and G-013's board-level remainder, :41); HD's schematic states R111/R113 2.2K on SCL/SDA. A board's own resistors are not another board's fact. HD's external I2C pull-ups are consistent with there being no P2-side pull to select; they are not a statement about it. |

**Count, 13c.** 91 rows = the matrix's 91. By the verdict column: **CONFLICT 22** (rows 2, 4, 5, 6, 7, 12, 17, 18, 19, 24, 27,
28, 29, 30, 35, 38, 39, 40, 45, 47, 48, 49) · **AGREE 13** (1, 3, 14, 15, 16, 26, 37, 56, 57, 62, 64, 69, 75) · **SILENT 56** ·
UNDECIDED 0. (22 + 13 + 56 = 91.)

## Proposals

**NEW-n, F-NEW-n, GAP-NEW-n: none.** Every disagreement found is an existing entry's passage.

### Existing entries linked (status and line read at the entry, 2026-11-30)

| Entry | Status, line | Pairs |
|---|---|---|
| E-004 | RESOLVED, SOURCE-ERRATA.md:373 | 12, 24, 35, 45 |
| E-010 | RESOLVED, SOURCE-ERRATA.md:545 | 5, 6, 7, 17, 18, 19, 28, 29, 30, 38, 39, 40 |
| E-029 | CONFIRMED, SOURCE-ERRATA.md:1108 | 2, 4, 5, 6, 7 (topic 8a's entry; its own passages SD:4805-4806, :4827) |
| E-040 | CONFIRMED, SOURCE-ERRATA.md:1445 | 4, 27, 47, 48, 49 (topic 8a's; linked, not re-filed) |
| G-039 | OPEN, KNOWLEDGE-GAPS.md:67 | 91 (the RTC board's SDA/SCL pull-ups) |
| G-013 | ANSWERED 2026-06-29, board-level remainder open, KNOWLEDGE-GAPS.md:41 | 91 |

### Additions proposed to existing rows

1. **E-010 — a third claim side: the Eval Board guide.** *#64000 P2 Eval Board Rev C Guide v2.0 29/6/2020*, §20 LED Buffer:
   *"In user code those pins could be driven high or low, or have I/O pin pull-ups activated, to control the LEDs without the
   high-impedance behaviour."* `sources/p2-eval-board/p2-eval-board-text.txt:742-743` (the sentence after it, `:743-744`,
   *"Another option is for the user application or breakout board to add pull-up resistors at the relevant edge header pins"*,
   is the correct external form, as E-010's own note says of the Edge guides). The entry's heading and its first sentence
   say "both Edge Module guides"; the same sentence is in a third Parallax guide. Same kind (ii), same OUR FINDING. **Reached
   our KB?** never carried: `deliverables/ai/P2/hardware/p2-eval-board.yaml` has no pull-up wording (grep, 2026-11-30).
2. **E-010 — current-capture locators and further Against sides.** Claim rows now read EC `edge-standard-module-text.txt:242-243`
   and EC32 `edge-32mb-module-narrative.txt:313-314`; the V55 `P_HIGH_15K` row is `spin2-v55-text-2026-11-27.txt:4870-4871`.
   Further Against sides on the drive-not-pull point, as E-004 already lists for itself: SD `:206`, HM `:862`, `:872`.
3. **E-004 — current-capture locator**: V55 `P_HIGH_150K` row `:4873-4874` (already in its 6b addition); RTC `:74-77` is
   unchanged in the current capture.

## Negative control (kind-(ii) entries mapped to topic 13)

- **E-004 (RESOLVED, SOURCE-ERRATA.md:373) — found again**, on pairs **12 SD–RTC, 24 V55–RTC, 35 HM–RTC, 45 DS–RTC**. The
  claim passage RTC:74-77 (hit lines `:74`, `:77` of `hits-13c.txt`) is in this unit's hits; its Against passages are *not*:
  V55 `Drive high 150kΩ` (`:4874`) and DS `0: input (float), 1: output (drive)` (`:1144`) are topic 13b's drive-ladder
  lines, so the two Against sides were read beyond the hits (the unit note's "passage outside your hits"), and they sit in
  documents that are in this k. The entry is two documents' disagreement, not an internal one.
- **E-010 (RESOLVED, :545) — found again**, on pairs **18 V55–EC, 19 V55–EC32, 39 DS–EC, 40 DS–EC32** (its own two claim and
  two Against documents), and on 17, 38, 5, 6, 7, 28, 29, 30 with the chip documents as further Against sides. The claim
  passages EC:242-243, EC32:313-314 are in the hits (`:239`, `:242`, `:312-313` of `hits-13c.txt`); the Against rows
  (DS legend `:1131-1147`, V55 `:4871`) are 13b lines read beyond the hits. Found, with the Eval Board a third claim side
  (Additions, item 1).

## The hand-off: Spin2 v55:92 against the Edge and Eval guides on P62/P63

**Ruled: no conflict; SILENT on the fact, an edition and board-history remark.** V55's release note is under v35v, dated
2022-09-11 (`:90-92`): the loader-side DEBUG now holds P62 high "in case no pull-up resistor is present on P62", and names
"early P2 Edge modules which don't have serial pull-ups". The documents it would be compared with say, on P62/P63: EC `:370-372`
and EC32 `:483-489` (Prop-Plug RX/TX roles), EVAL `:886`, `:892` (PC-USB roles, LED-buffered), and nothing about a pull-up on
either pin; EVAL's LED-buffer paragraph says the P56-P63 pins are high-impedance by default and that header pull-ups are
the user's option (`:737-747`), and the Edge guides say the same of their LED pins. No guide states that P62/P63 have, or lack,
a pull-up, so no side exists to disagree with V55:92, and "early" modules are by V55's own wording a revision the guides'
2022 editions (EC v3.0 6/3/2022, EC32 v2.0 5/23/2022) do not describe. A version-history remark about older hardware is not
set against a later guide that does not mention it. It is consistent with the chip documents: SD:4825 and ROM:437, 679 have
P62 floating on a non-0 mask, which is the case a pull-up serves. (Pairs 14, 16, 18, 19 carry it as a note.)

## Decoding the ROM's pull-up usage (as asked)

The listing never selects a pull through a pin mode. Its pull-up and pull-down tests are by drive, float and sample:
`check_pullup` (`:339-343`) is `drvl pa`, `waitx #30*1` ("wait >1us"), `fltl pa`, `waitx #30*5` (">5us"), `testp pa wc` — C = 1 means
the pin recovered to high, so an external pull-up exists; `check_pulldn` (`:340-343`) is entered after `drvh #spi_di` (`:329`), so
C = 0 means the pin stayed low (an external pull-down on P59). Where the listing does float a pin by mode, it is `mtxf =
%111<<11+%01_11110_0` (`:437`, used at `:679`), HHH = %111, the ladder's Float, matching V55's `P_HIGH_FLOAT`
`%0000_0000_000_0000000111000_00_00000_0` (`:4884`) and HM `:862`. This agrees with the chip documents' "external pull-up
resistor … sensed" (SD:4800, 4805) and with their having no pull selector.

## Observations not filed

1. **O-1 (USB-mode idle resistors; handed to the arbiter, no filing).** SD:4583 and `:4599` state that the ASIC smart pins have
   built-in 15k pull-downs (USB host IDLE) and a 1.5k pull-up (device IDLE), and that the FPGA lacks them (`:4579`). HM and DS
   state nothing of it, so no document disagrees. But E-004's and E-010's OUR FINDING, and the served YAML wording they
   produced ("the P2 has NO pull-up resistor to enable", `hardware/edge-standard-module.yaml:196`, `edge-32mb-module.yaml:180`,
   `addon-rtc.yaml:91`), are true of the ordinary pin modes the guides mean; read absolutely they omit the USB-mode idle
   resistors. Whether Rev C silicon has them is a Parallax statement (SD) with no bench result in the ledger that this unit
   found. No served code differs, so no F-entry; offered for a one-clause qualification the next time those entries are
   touched.
2. **O-2 (a different slip, outside this k).** The Edge Breakout, Breadboard and Mini Breakout guides say RESn is "Internally
   pulled up to 3.3V with 10K resistor" (`edge-breakout-board-narrative.txt:381`, `edge-module-breadboard-narrative.txt:336`,
   `:385`, `edge-mini-breakout-text.txt:295`) — those documents are not in 13c's k (found by a plain `grep pull`, not by `hits-13c.txt`); the statement agrees with
   EC:381 and DS:335. For the topic-14 executors.
3. **O-3.** HD guide `:55` ("MIC input channels have configurable voltage pull-up") is the AK5704's microphone bias, a codec feature;
   it is not a P2 pin pull-up and states no value to compare. The AK5704 datasheet is topic 7's companion.
4. **O-4.** The HD schematic's resistors R111/R113 return to the `TVDD` net, whose source is NOT READ in the audit (`:153`); this
   unit does not say they pull to 3.3 V.
5. **O-5 (edition/board history, same as the hand-off).** ROM `:83`, `:91` are history lines ("fix SD timeout for dead/missing SD
   card w pullup"; "remove SD_CS pull-up check for Start_SDcard"): the boot path no longer checks the card's pull-up, the monitor's
   Run/Load commands still do (`:1009` against `:1016`, `:1024`, `:1046-1051`). 8a's E-029/E-040 rows already cover the boot
   side; no document says otherwise.

## Questions

None.
