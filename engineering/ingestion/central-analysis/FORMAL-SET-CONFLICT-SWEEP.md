# Formal-set conflict sweep: topic matrix and pair count

The sweep compares every pair of formal Parallax documents that speak to the same topic and records each
disagreement in `engineering/ingestion/SOURCE-ERRATA.md` (or links it to the entry that already holds it).
This head is its sizing: which documents speak to which topic, and how many pairs each topic holds.

Measured 2026-11-27 by `engineering/tools/validation/sweep-topic-matrix.py --formal-set`. The keyword lists,
the capture manifest, the sub-topic splits, the controls and the reach checks are all in
`engineering/tools/validation/sweep-topics/formal-set-topics.yaml`; they are not repeated here. Re-running the
tool on the same captures reproduces every number below.

**Keyword rules.** Superscript marks `^{…}` are removed before matching; mnemonics and Spin2 names are matched
upper-case only; one hit line or more means the document speaks to the topic; hit lines within 3 lines of each
other count as one passage. A count is an indicator of where to read, never a finding: a pair can turn out
silent once its passages are read.

## Captures (25 formal documents)

| Document | Capture (under `engineering/ingestion/sources/`) | Why this one |
|---|---|---|
| silicon-doc | `silicon-doc/silicon-doc-text.txt` | SUPERSEDED-BY-2026-08-26-DOCX |
| spin2-v55 | `spin2-v55/spin2-v55-text-2026-11-27.txt` | SUPERSEDED-BY-2026-11-27 |
| p2-hardware-manual | `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` | SUPERSEDED-BY-2026-11-27 |
| p2-datasheet | `p2-datasheet/p2-datasheet-text.txt` | its audit of record; the narrative is the prior capture |
| p2-spec-sheet | `p2-spec-sheet/p2-spec-sheet-text.txt` | captured 2026-11-27 |
| pasm2-manual | `pasm2-manual/pasm2-manual-text-2026-11-27.txt` | SUPERSEDED-BY-2026-11-27 |
| p2-instructions-csv | `p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` | the `.csv` itself |
| rom-booter | `rom-booter/rom_booter_v33_01j.lst` | the silicon ROM |
| p2-eval-board | `p2-eval-board/p2-eval-board-text.txt` | the only current capture |
| edge-standard-module | `edge-standard-module/edge-standard-module-text.txt` | its audit: "(new)"; the narrative is "(prior)" |
| edge-32mb-module | `edge-32mb-module/edge-32mb-module-narrative.txt` | the only text capture |
| edge-module-breadboard | `edge-module-breadboard/edge-module-breadboard-narrative.txt` | the only text capture |
| edge-breakout-board | `edge-breakout-board/edge-breakout-board-narrative.txt` | the only text capture |
| edge-mini-breakout | `edge-mini-breakout/edge-mini-breakout-text.txt` | SUPERSEDED-BY-2026-11-27 |
| p2-eval-add-on-boards | `p2-eval-add-on-boards/p2-eval-add-on-boards-text.txt` | the current edition (the 2020 OCR is the older edition) |
| hyperRam-n-hyperFlash | `hyperRam-n-hyperFlash/hyperram-hyperflash-text.txt` | the only capture |
| p2-click-adapter | `p2-click-adapter/p2-click-adapter-netlist.md` + `p2-click-adapter-catalog-page.txt` | the schematic's text layer is its title block only; the netlist is the reading of record; the catalog page is named as an input by the folder's audit of record (it adds one topic-14 line and changes no k) |
| p2-wx-adapter | `p2-wx-adapter/p2-wx-adapter-text.txt` | the narrative is archived |
| parallax-wx-wifi | `parallax-wx-wifi/parallax-wx-wifi-text.txt` | the narrative is archived |
| p2-universal-motor-driver | `p2-universal-motor-driver/p2-universal-motor-driver-text.txt` | the old text is archived |
| p2-microSD-addon | `p2-microSD-addon/p2-microSD-addon-text.txt` | the only text capture |
| P2-RTC-Add-on | `P2-RTC-Add-on/P2-RTC-Add-on-text.txt` | the only capture |
| P2-HD-Audio-Add-on | `P2-HD-Audio-Add-on/P2-HD-Audio-Add-on-text.txt` + `P2-HD-Audio-Add-on-complete-extraction-audit.md` (the 2026-11-27 #64014 Rev A schematic zone tables) | the schematic has no text capture |
| propplug-rev-e | `propplug-rev-e/propplug-rev-e-text.txt` | the PDF-era text is archived |
| p2-hub75-adapter | `p2-hub75-adapter/p2-hub75-adapter-netlist.md` + `p2-hub75-adapter-designer-statement-2026-10-10.md` | its audit: the OCR text is not the reading of record |

Companion datasheets (their own chip's facts only; not counted among the 25):
`P2-HD-Audio-Add-on/ak5704-datasheet-text.txt` on topics 7 and 14; `P2-RTC-Add-on/pcf8523-datasheet-text.txt`
on topic 14 — 3 companion pairs.

## Matrix: passages per document and topic

Topics: 1 instruction encodings and flags · 2 instruction timing · 3 clock, HUBSET and PLL · 4 assembler
directives · 5 Spin2 methods, operators and constants · 6 smart-pin modes and registers · 7 ADC, DAC and analog
figures · 8 boot and loader behaviour · 9 CORDIC · 10 counters, events and interrupts · 11 hub, cog RAM, LUT and
FIFO · 12 streamer · 13 pin electrical · 14 board pin maps, headers and power. (Hit-line counts: `--sections
matrix`.)

| Document | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 | T11 | T12 | T13 | T14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| silicon-doc | 139 | 91 | 34 | 14 | 10 | 140 | 86 | 40 | 36 | 73 | 165 | 52 | 17 | 17 |
| spin2-v55 | 20 | 9 | 30 | 31 | 195 | 26 | 21 | 15 | 9 | 35 | 74 | 75 | 15 | 7 |
| p2-hardware-manual | 25 | 53 | 27 | 4 | 17 | 67 | 36 | 31 | 19 | 35 | 52 | 13 | 10 | 19 |
| p2-datasheet | 33 | 19 | 24 | 0 | 0 | 24 | 27 | 26 | 22 | 22 | 69 | 16 | 20 | 22 |
| p2-spec-sheet | 0 | 0 | 1 | 0 | 0 | 2 | 6 | 1 | 2 | 2 | 2 | 1 | 1 | 1 |
| pasm2-manual | 415 | 64 | 6 | 14 | 37 | 27 | 1 | 0 | 27 | 99 | 194 | 40 | 4 | 19 |
| p2-instructions-csv | 2 | 4 | 1 | 0 | 0 | 5 | 0 | 0 | 7 | 8 | 14 | 7 | 0 | 0 |
| rom-booter | 21 | 3 | 8 | 0 | 8 | 32 | 1 | 51 | 0 | 14 | 60 | 0 | 14 | 0 |
| p2-eval-board | 0 | 0 | 11 | 0 | 0 | 3 | 2 | 29 | 0 | 0 | 2 | 0 | 12 | 64 |
| edge-standard-module | 0 | 0 | 7 | 0 | 0 | 6 | 4 | 15 | 1 | 0 | 2 | 0 | 12 | 27 |
| edge-32mb-module | 0 | 0 | 7 | 0 | 0 | 6 | 4 | 27 | 1 | 0 | 2 | 0 | 14 | 29 |
| edge-module-breadboard | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 19 | 0 | 0 | 0 | 0 | 13 | 33 |
| edge-breakout-board | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 0 | 0 | 0 | 0 | 15 | 31 |
| edge-mini-breakout | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 0 | 0 | 0 | 5 | 27 |
| p2-eval-add-on-boards | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 24 |
| hyperRam-n-hyperFlash | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 9 |
| p2-click-adapter | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 14 |
| p2-wx-adapter | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 5 |
| parallax-wx-wifi | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 11 |
| p2-universal-motor-driver | 0 | 0 | 0 | 0 | 0 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 34 |
| p2-microSD-addon | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 1 | 13 |
| P2-RTC-Add-on | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 11 |
| P2-HD-Audio-Add-on | 0 | 0 | 0 | 0 | 0 | 4 | 19 | 0 | 0 | 0 | 0 | 0 | 5 | 19 |
| propplug-rev-e | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 1 | 6 |
| p2-hub75-adapter | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 17 |

Every one of the 25 documents speaks to at least one topic.

## k and pairs per topic

| Topic | k | Pairs |
|---|---:|---:|
| 1 instruction encodings and flags | 7 | 21 |
| 2 instruction timing | 7 | 21 |
| 3 clock, HUBSET and PLL | 11 | 55 |
| 4 assembler directives | 4 | 6 |
| 5 Spin2 methods, operators and constants | 5 | 10 |
| 6 smart-pin modes and registers | 16 | 120 |
| 7 ADC, DAC and analog figures | 12 | 66 |
| 8 boot and loader behaviour | 16 | 120 |
| 9 CORDIC | 9 | 36 |
| 10 counters, events and interrupts | 8 | 28 |
| 11 hub, cog RAM, LUT and FIFO | 11 | 55 |
| 12 streamer | 7 | 21 |
| 13 pin electrical | 21 | 210 |
| 14 board pin maps, headers and power | 23 | 253 |
| **Total** | | **1022** (+ 3 companion pairs) |

## Splits (topics over 100 pairs; no topic member dropped)

Each sub-topic is worked as one fact table: each speaking document's passages are read once and every pair is
compared from that table, so the larger pair count does not mean more reading.

| Sub-topic | k | Pairs |
|---|---:|---:|
| 6a mode encodings, registers and configuration | 7 | 21 |
| 6b capabilities named in overviews and feature lists | 16 | 120 |
| 8a boot sequence and boot-pin selection | 15 | 105 |
| 8b serial loader protocol | 9 | 36 |
| 8c reset and download hardware | 12 | 66 |
| 13a DC/AC characteristics and limits | 14 | 91 |
| 13b drive modes and strengths | 18 | 153 |
| 13c pull-ups and pull-downs | 14 | 91 |
| 14a chip power pins and pin groups | 23 | 253 |
| 14b Edge connector (the 5 Edge guides) | 5 | 10 |
| 14c accessory headers and add-on pin maps (13 boards) | 13 | 78 |
| 14d Prop Plug / programming header and WX module (7) | 7 | 21 |
| 14e board power, regulators and LEDs (6) | 6 | 15 |

Total with the splits applied: **1379**.

## The negative control: known document-against-document conflicts → topic

The register's kind-(ii) entries (its head summary) must each be found again on their topic; every document
of each entry is present on that topic, and every one of their 54 passages is reached by the topic's keywords
(the tool's reach checks, 54 PASS).

| Topic | Entries |
|---|---|
| 1 | E-034, E-041, E-042, E-043 |
| 2 | E-035, E-036, E-058 |
| 3 | E-007 |
| 4 | E-028 |
| 6 | E-037, E-038 (also 7), E-053, E-055, E-062 |
| 7 | E-045 |
| 8 | E-014 |
| 10 | E-056, E-063 |
| 13 | E-004, E-010 |

## Checks

- **Controls** (the tool's own, run 2026-11-27): topic 8 positive — `silicon-doc-text.txt` 87 hit lines (want
  > 0), PASS; topic 9 negative — `p2-eval-board-text.txt` 0 (want 0), PASS; topic 12 negative —
  `propplug-rev-e-text.txt` 0 (want 0), PASS. A missing capture is named, the document is left out of every k,
  and the tool exits 3.
- **Topic 8 against the 2026-11-25 prototype** (2-6 passages per document): the matrix has 15-51 per chip
  document, because the prototype asked only which pins select boot, while topic 8 here also covers the serial
  loader protocol, reset hardware and the ROM listing's comments. On the prototype's own question,
  `grep -c '\bP(59|60|61)\b'` gives silicon-doc 8, Hardware Manual 6, Datasheet 2, Eval Board 9, Edge module 8
  (the ROM listing names these pins symbolically, 0).
- **Marginal cells** (one line decides membership; read first when the topic is worked): the spec sheet on
  T3, T6, T8-T12, T14 (feature-list lines); rom-booter T2 and T7 (code comments); PASM2 Manual T7 (SETDACS); the
  CSV T3 (the HUBSET row); RTC T6; microSD and Prop Plug T13.

## Sizing of the three sweep tasks

By cells (document × topic) and passages (`--groups`); the fan-out unit is one topic.

| Topics | Cells | Passages | Pairs, unsplit / split |
|---|---:|---:|---:|
| 1-5 | 34 | 1384 | 113 / 113 |
| 6-10 | 61 | 1279 | 370 / 478 |
| 11-14 | 62 | 1477 | 539 / 788 |

On topic 1, about 556 of its 655 passages are the instruction-table rows that
`engineering/tools/validation/reconcile-instruction-csv.py` already compares (encodings, operand forms, flags,
clocks) across the CSV, the Silicon Doc and the PASM2 Manual; the Datasheet's instruction table is not among its
witnesses.

---

*(The sweep's results are recorded below this head, topic by topic.)*
