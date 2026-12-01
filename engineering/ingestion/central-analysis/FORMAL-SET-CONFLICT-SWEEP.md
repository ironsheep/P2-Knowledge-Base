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

## Results, topics 1-5 (2026-11-27)

One executor per topic compared every pair of its documents; each pair table, with the passages cited by
capture and line, is kept beside this file as `conflict-sweep/topic-0N-results.md`. Those files are the
executors' records as returned: their `NEW-n` and `F-NEW-n` are placeholders, mapped below to what the
arbiter filed; scratchpad paths in them name throwaway files that were not kept. The register line numbers and
statuses they cite are as of the executor's return (later filings move lines, and the gap research changed G-014
and Q-006); read the current entry by its ID.

| Topic | k | Pairs (matrix) | Pairs recorded | AGREE | CONFLICT | SILENT | UNDECIDED |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 Instruction encodings and flags | 7 | 21 | 21 | 10 | 11 | 0 | 0 |
| 2 Instruction timing | 7 | 21 | 21 | 8 | 12 | 1 | 0 |
| 3 Clock, HUBSET and PLL | 11 | 55 | 55 | 24 | 20 | 11 | 0 |
| 4 Assembler directives | 4 | 6 | 6 | 3 | 3 | 0 | 0 |
| 5 Spin2 methods, operators, constants | 5 | 10 | 10 | 3 | 2 | 5 | 0 |
| **1-5** | | **113** | **113** | **48** | **48** | **17** | **0** |

Counted from each file's pair table (`grep -cE` on its verdict column), equal to the matrix's pairs. Two
verdicts were changed at the merge: topic 3 pair 4 (Silicon Doc × Spec Sheet), CONFLICT on NEW-1 alone, is
**AGREE** with a note (the ruling below); topic 4's V–P pair, recorded on NEW-2, is CONFLICT on E-077 (the
reserved-word tables), the fact topic 4's V–H pair carries.

**Negative control (this range).** Every kind-(ii) entry the head maps to topics 1-5 was found again: T1
E-034, E-041, E-042, E-043; T2 E-035, E-036, E-058; T3 E-007; T4 E-028; T5 E-063 (also linked from T1).

### Placeholders → what was filed

| Topic · placeholder | Filed as | Note |
|---|---|---|
| T1 NEW-1 | **E-069** | TESTB/TESTBN opcode-table C/Z |
| T1 SCA/SCAS Z (undecided fact) | **G-043** | not decidable from the documents; bench route in the gap |
| T1 amendments | E-034, E-047 further sides | CSV `:258` and PASM2 `:1904` (E-034, with T5's observation); the Hardware Manual's eight CORDIC lines (E-047) |
| T2 NEW-1 (Q1) | **E-070** | the tables' execution-location key (PASM2 `:810`) against the prose's target rule; EF-152's own relation line read only the CSV |
| T2 additions | E-035, E-036, E-052 further sides | witness rows and current-capture locators |
| T3 NEW-1 | **not filed** | 320 MHz (AC Characteristics Max) against 350 MHz (an overclock remark) is framing, as E-007; noted in E-003 |
| T3 NEW-2 · NEW-3 · NEW-4 · NEW-5 · NEW-6 | **E-071 · E-072 · E-073 · E-074 · E-075** | NEW-5's compile proof run by the arbiter: `hubset #$1000_0000` refused (m130), `##` assembles |
| T3 NEW-7 = T5 NEW-1 | **E-076** | one passage (HM `:317`), found by two topics |
| T3 observation, HDMI 5 ms | **E-078** | the Silicon Doc against its own 10 ms row |
| T3 observation, the loader's 5 ms | not filed | a description of what the ROM does (`rom_booter…lst:592`), not an instruction |
| T3 additions | E-003, E-007, E-025 further sides | |
| T3 F-NEW-1 | not filed | follows the framing ruling; `guides/spin2-getting-started.yaml:64` "absolute maximum" mislabels the AC Max but the value is right — no code difference |
| T3 F-NEW-2 | **F-727** | the 9 pF board lines (E-071, E-072) |
| T3 F-NEW-3 | not filed | both recipes are already served and named; a pointer only, no code difference |
| T4 NEW-1 | **not filed — edition gap** | ORGH's limit operand: no formal document dates it before the Silicon Doc's 2021-05-18 edition |
| T4 NEW-2 | **not filed** | a list's incompleteness with no wrong value (the PASM2 Manual's "all elements" lacks FILE, BYTEFIT, WORDFIT), the draft property `«#514»` recorded |
| T4 NEW-3 | **E-077** | dated v35s, before both tables' 2022-11-01 edition |
| T5 F-NEW-1 | **F-726** | the CLKFREQ page against itself, v55 and the interpreter |

**Edition gaps (recorded, not errata).** A form or keyword the formal set dates after a document's edition, or
does not date at all, is not an error in that edition: DITTO and in-line ORGH (v50, 2025) against the 2022
manuals; ORGH's second operand against the Silicon Doc. A later edition of the document would be compared
afresh.

**Routed to later topics.** The `%TT = 00` DAC_MODE row (Silicon Doc `:3790` "OUT enables ADC" against
Hardware Manual `:898` "DIR enables DAC"), which E-038 does not cover, goes to topic 6a («#503»).

## Results, topics 6-10 (2026-11-27)

One executor per topic or sub-topic group (6a+6b, 7, 8a, 8b+8c, 9, 10) compared every pair of its documents from
one fact table per sub-topic; the records are kept beside this file as `conflict-sweep/topic-06-results.md`,
`topic-07-…`, `topic-08a-…`, `topic-08bc-…`, `topic-09-…` and `topic-10-…`, as returned, with their placeholders
mapped below. The split topics are counted per sub-topic, as the Splits table sizes them.

| Topic | k | Pairs (matrix) | Pairs recorded | AGREE | CONFLICT | SILENT | UNDECIDED |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6a Mode encodings, registers and configuration | 7 | 21 | 21 | 15 | 6 | 0 | 0 |
| 6b Capabilities in overviews and feature lists | 16 | 120 | 120 | 83 | 9 | 28 | 0 |
| 7 ADC, DAC and analog figures | 12 | 66 | 66 | 55 | 4 | 7 | 0 |
| 8a Boot sequence and boot-pin selection | 15 | 105 | 105 | 47 | 42 | 16 | 0 |
| 8b Serial loader protocol | 9 | 36 | 36 | 32 | 4 | 0 | 0 |
| 8c Reset and download hardware | 12 | 66 | 66 | 33 | 20 | 13 | 0 |
| 9 CORDIC | 9 | 36 | 36 | 21 | 12 | 3 | 0 |
| 10 Counters, events and interrupts | 8 | 28 | 28 | 12 | 15 | 1 | 0 |
| **6-10** | | **478** | **478** | **298** | **112** | **68** | **0** |

Counted from each file's pair table (`grep -cE` on its verdict column, split by the sub-topic headings), equal to
the matrix's split pairs. The companion pair (the AK5704 datasheet against the HD-Audio guide, topic 7) is recorded
in its file and not counted. One verdict was changed at the merge: topic 9 pair 2 (Silicon Doc × Hardware Manual),
CONFLICT on E-024 alone, is **AGREE** — a reserved-word list or instruction table with no WAITQMT row is silence,
not a side of E-024 (the incompleteness ruling, as topic 1 applied it); the same links come off topic 9 pairs 3, 18
and topic 10 pairs 3, 6, 20, 26, whose verdicts stand on their other conflicts.

**Negative control (this range).** Every kind-(ii) entry the head maps to topics 6-10 was found again: 6 E-037,
E-038, E-053, E-055, E-062; 7 E-045 (and E-038); 8 E-014; 10 E-056, E-063. **E-029** (the task's named
attention entry) is linked from 8a pairs 2, 5, 6, 7, 8 and 8b pairs 2, 4.

**Rulings at the merge** (in addition to those of topics 1-5):
- A list's absence of an item is silence, not a side (above).
- An existing entry is linked wherever its passages fall, also on a topic that is not its home (E-045, E-004 on 6b).
- A board's own interface fact is not a chip fact: the Eval Board's "up to 3 Mbps" USB rate (`p2-eval-board-text.txt:96`)
  against the loader's 2,000,000 baud is AGREE.
- "Vpp 2 V or 3 V" (the HD-Audio guide) against the 3.3 V / 2.0 V DAC peaks is rounding, AGREE with a note.
- Two documents describing the same field at the width an 8-cog part needs against its full width are filed, as
  E-017 already is (E-089); no gap is opened for what the unused bit does, which no code needs.
- The `%TT = 00` row handed in from topics 1-5 is not an erratum: each document's row states one half of what both
  pin-mode tables give (recorded in E-038 as "not this entry").

### Placeholders → what was filed

| Topic · placeholder | Filed as | Note |
|---|---|---|
| T6 NEW-1 | **E-079** | USB send procedure; separate from E-053 (a different fact on the same pages, as E-062 beside E-037) |
| T6 NEW-2 | **E-080** | the ROM's TAQOZ `PWM`/`SAW` literals, decoded against the listing's own layout line |
| T6 NEW-3 = T7 NEW-1 | **E-081** | one passage, two topics |
| T6 NEW-4 | **E-082** | |
| T6 F-NEW-1 | **F-729** | |
| T6 GAP-NEW-1 · GAP-NEW-2 = T7 GAP-NEW-1 · GAP-NEW-3 | **G-044 · G-045 · G-047** | |
| T7 NEW-2 | **E-083** | |
| T7 GAP-NEW-2 | **G-046** | |
| T8a NEW-1 = T8bc NEW-1 | **E-085** | one passage, two sub-topics |
| T8a F-721 addition | F-721 further sites | plus `spi-flash-boot.yaml:27-30`, found by the arbiter's widened class search |
| T8bc NEW-2 | **E-086** | the autobaud limit and the `Prop_Clk` restart read by the arbiter at `lst:381-388`, `:426`, `:525`, `:595-597` |
| T8bc F-NEW-1 | **F-728** | |
| T8bc GAP-NEW-1 | **G-048** | |
| T8bc G-040 addition | G-040 | the windows count the current clock after `Prop_Clk` |
| T9 NEW-1 | **E-084** | |
| T10 NEW-1 · NEW-2 · NEW-3 | **E-087 · E-088 · E-089** | NEW-2 kept apart from NEW-1: its fix is a figure, not a condition |
| T10 GAP-NEW-1 · GAP-NEW-2 · GAP-NEW-3 | not filed | the Silicon Doc states the GETBRK layout and the MSB rule (EF-155 confirms the level reading); D[3] on the 8-cog part has no code need · *2026-12-01:* the layout's CT1/CT3 flag bits against the document's own event numbers is filed as **E-096** (with G-050, F-736), from the from-Chip register sprint |
| Additions | E-001, E-004, E-005, E-014, E-017, E-024, E-029, E-030, E-037, E-038, E-040, E-045, E-055 | further sides and current-capture locators |

**Observed, not filed** (each recorded in its topic file): the "5 ranges, 2 sources" ADC feature line against Rev C's
floating `%100010` (T7); the Hardware Manual's `$FF00` Y clip (T7); the PASM2 Manual's "54 clock cycles" (T9 O-1, AGREE
with a note); the Silicon Doc's CORDIC demo "ready at 54" (T9 O-3, undecided whether a slip); the Spec Sheet's
"SINC1" and "Counter Modes: 28 per cog" (T6, T10); the ROM's relative-pin wrap (T6). **For topics 13-14 («#504»):**
the Edge Breadboard's `#34020S` against its own `#32420S` and the programming-header arrow order (14d); the Edge
guides' RESn 3.6 V rating (13a); Spin2 v55's "early P2 Edge modules which don't have serial pull-ups" (14d or 13c).

## Results, topics 11-14 (2026-11-30)

One executor per topic or sub-topic (11, 12, 13a, 13b, 13c, 14a, 14b+14e, 14c, 14d) compared every pair of its
documents from one fact table per sub-topic; the records are kept beside this file as `conflict-sweep/topic-11-results.md`,
`topic-12-…`, `topic-13a-…`, `topic-13b-…`, `topic-13c-…`, `topic-14a-…`, `topic-14be-…`, `topic-14c-…` and
`topic-14d-…`, as returned, with their placeholders mapped below.

**Keywords widened before the comparison (2026-11-30).** The tool's new `--self-test` checks that each hand-off
passage is reached by its sub-topic's listing. It showed that 13a did not reach the Edge guides' ratings-table rows (the
narrative captures print one cell per line, so the "Absolute Maximum Ratings" title sits 20+ lines from the RESn row),
and that 14d did not reach the WX part-number and wireless-programming lines. 13a gained the ratings tables' row labels
(`any I/O pin`, `reset input`, `per I/O pin`) and 14d gained `WX`, `wireless`, `Wi-Fi`. Both sub-topics' documents were
already members, so every k, every pair count and the 1379 total above are unchanged; the self-test's control (the
keywords before the change) fails on exactly those four passages.

| Topic | k | Pairs (matrix) | Pairs recorded | AGREE | CONFLICT | SILENT | UNDECIDED |
|---|---:|---:|---:|---:|---:|---:|---:|
| 11 Hub, cog RAM, LUT and FIFO | 11 | 55 | 55 | 37 | 11 | 7 | 0 |
| 12 Streamer | 7 | 21 | 21 | 16 | 4 | 1 | 0 |
| 13a DC/AC characteristics and limits | 14 | 91 | 91 | 66 | 0 | 25 | 0 |
| 13b Drive modes and strengths | 18 | 153 | 153 | 59 | 22 | 72 | 0 |
| 13c Pull-ups and pull-downs | 14 | 91 | 91 | 13 | 22 | 56 | 0 |
| 14a Chip power pins and I/O pin groups | 23 | 253 | 253 | 226 | 6 | 21 | 0 |
| 14b Edge connector and pinout | 5 | 10 | 10 | 9 | 1 | 0 | 0 |
| 14c Accessory headers and add-on pin maps | 13 | 78 | 78 | 69 | 0 | 9 | 0 |
| 14d Prop Plug / programming header and WX | 7 | 21 | 21 | 14 | 5 | 2 | 0 |
| 14e Board power, regulators and LEDs | 6 | 15 | 15 | 6 | 9 | 0 | 0 |
| **11-14** | | **788** | **788** | **515** | **80** | **193** | **0** |

Counted from each file's pair table (`grep -cE` on its verdict column; 14b and 14e from their own tables in one file),
equal to the matrix's split pairs. Many 14a AGREE rows share only "3.3 V on the I/O side"; each is marked thin in its
record. The companion pairs (AK5704 against the HD Audio guide, PCF8523 against the RTC guide, topic 14) are recorded in
`topic-14c-results.md`, both AGREE, and not counted.

### The whole sweep

| Range | Pairs | AGREE | CONFLICT | SILENT | UNDECIDED |
|---|---:|---:|---:|---:|---:|
| Topics 1-5 | 113 | 48 | 48 | 17 | 0 |
| Topics 6-10 | 478 | 298 | 112 | 68 | 0 |
| Topics 11-14 | 788 | 515 | 80 | 193 | 0 |
| **All 14 topics** | **1379** | **861** | **240** | **278** | **0** |

Every one of the 25 formal documents appears in the results of at least one topic (the matrix's "Documents that speak
to no topic: none", and each document is a member of a recorded pair table). A CONFLICT pair links one or more entries
of `engineering/ingestion/SOURCE-ERRATA.md`; many pairs share one entry, so the CONFLICT count is not an entry count.

### Placeholders → what was filed

| Topic · placeholder | Filed as | Note |
|---|---|---|
| T11 NEW-1 | **E-090** | the Hardware Manual's slice sentence; the served page already resolves it |
| T11 GAP-NEW-1 | not filed | what a read at `$80000..$FBFFF` returns on the 512 KB part: no code needs it (the topics 6-10 need ruling) |
| T14a NEW-2 | **E-091** | the Datasheet's Vol/Voh "VDD=3.3V" |
| T14a observation O-3 | **E-092** | the Datasheet's Iq "P0..P64", filed by the arbiter as its own entry (one erratum per conflict) |
| T14a NEW-1 | not filed | the HD Audio DAC board's "Supply voltage: +3.3 VDC": the board takes no supply from the header and is driven by the P2's own pin DACs, so the line reads as signal level; an observation |
| T14a F-NEW-1 | not filed | the served "VDD = 3.3 V" condition: the values are served right, the label is the Datasheet's (E-091 records it); a label, not a value |
| T14a GAP-NEW-1 | **G-049** | whether the HyperRAM/HyperFlash add-on joins its two headers' 3.3 V pins; the Click adapter's same question is Q-010 |
| T14b NEW-1 | **E-093** | the Edge Mini's "all four" GND pads |
| T14e GAP-NEW-1 | not filed | which carrier header pins are live with the EC32MB: the EC32 guide's pad table and each carrier's header table state both halves; joining them is a derivation, not an unknown fact |
| T14c NEW-1 | **E-094** | RTC and HD Audio "dual 2x6-pin", one entry, two guides |
| T14c F-NEW-1 | **F-730** | filed by the arbiter (the executor leaned against): the served header count itself is wrong, which is a value, not a label |
| T14d NEW-1 | **E-095** | `#34020S` |
| Additions | E-004, E-010 (a third claim side: the Eval Board guide), E-011, E-033, E-034, E-039, E-048, E-058, E-061 | further sides, witnesses and current-capture locators |
| Register text | E-004, E-010; G-019 | E-004/E-010's "no pull-up resistors" scoped to the pin-mode field (USB pair mode has built-in resistors, Silicon Doc `:4579`, `:4583`, `:4599`); G-019 records Spin2 v55's "Drive high fast (30mA)" label, which settles nothing |

### Rulings at the merge (in addition to those of topics 1-10)

- **A carrier states the limit of every module it accepts.** The Edge carrier guides' *"Power input pins for the Edge
  Module … MUST NOT exceed 5.5V"* against the Rev D module guide's 5-16 VDC is AGREE: the module guide's own revision
  history says Rev C raised *"VIN voltage maximum … from 5.5V to 16V"* (`edge-standard-module-text.txt:446`), so 5.5 V is
  the Rev A/B module's limit and the lowest a carrier can promise.
- **A label wrong, the values right, is recorded in the erratum and not filed as a correction** (E-091, E-092, as topic
  3's F-NEW-1); **a served value wrong is filed** (F-730).
- **A slip on the same fact in several documents of one kind is one entry** (E-094: the RTC and HD Audio guides).
- **Two boards fitting a dual port side by side are not a dual header** (E-094).
- **The Hardware Manual's figure 26/27 legends against its own Table 18** (handed on from the Hardware Manual's audit
  §8.3): the binary codes agree; `VIO` against `Vxxyy` names the same supply and `3.2x`, `124 ohm` round `3.16x`,
  `123.75 Ω`. Not filed (naming and rounding, topic 7's ground).
- **The 13a hand-off:** the Edge guides' "P0 - P63 … 3.3 / 3.6 V" and "RESn … 3.3 / 3.6 V" equal the Datasheet's
  "all other pins … -0.3 V to (Vxxyy + 0.3 V)" at Vxxyy = 3.3 V (`p2-datasheet-text.txt:2130`): AGREE.
- **The 13c/14d hand-off:** Spin2 v55:92's "early P2 Edge modules which don't have serial pull-ups" is a remark about
  older hardware that no board guide states or contradicts (the Eval Board guide says P56-P63 carry no external pull-ups
  by default, `p2-eval-board-text.txt:737-747`): silence, not a conflict.
- **The 14d arrow-order hand-off:** the Breadboard's `△ ▽ RES VSS` and the Breakout's and Mini's `▽ △ RES VSS` are the
  same pin order (the plug's RX, TX, RES, VSS) drawn on boards oriented differently: AGREE. The Breakout's header silk
  was not viewed; its reading rests on the Mini's identical text.

**Observed, not filed** (each recorded in its topic file): the Silicon Doc's execute-only debug ROM at `$1F8..$1FF` and
its XBYTE, stated by no other document (T11); the Hardware Manual's hub-exec range `$7FFFF` against the Silicon Doc's
`$FFFFF`, which both hold under the "don't care" PC bit (T11, T12); the spec sheet's HDMI 60 fps and 720p@24 fps, stated by
no other formal document and needed by no code (T12); the EC32 guide's "46 free I/O's" against "46 accessible, 40 fully
free" (14e); the EC32's PSRAM burst figure 308 MB/s beside 133 MHz × 16 bits (14e); the Add-on boards guide's
"P2-USB socket" naming (14c); the Breakout and Mini's "up to 2 MBaud" wireless rate, against a firmware guide outside the
formal set (14d, G-010).

### Negative control (all 14 topics)

The kind-(ii) entries mapped to topics at the head of this file, written before the sweep, were each found again on their
topic. 0 misses, so no topic was re-run.

| Topic | Entries | Found in |
|---|---|---|
| 1 | E-034, E-041, E-042, E-043 | topics 1-5 results |
| 2 | E-035, E-036, E-058 | topics 1-5 results |
| 3 | E-007 | topics 1-5 results |
| 4 | E-028 | topics 1-5 results |
| 6 | E-037, E-038, E-053, E-055, E-062 | topics 6-10 results |
| 7 | E-045 (and E-038) | topics 6-10 results |
| 8 | E-014 | topics 6-10 results |
| 10 | E-056, E-063 | topics 6-10 results |
| 13 | E-004, E-010 | 13c: E-004 on pairs 12, 24, 35, 45 (the RTC guide against the Silicon Doc, Spin2 v55, the Hardware Manual and the Datasheet); E-010 on pairs 18, 19, 39, 40 (the Edge guides against Spin2 v55 and the Datasheet); 13b links both again |

**The 2025 cross-source documents are superseded by this sweep** and were retired on 2026-12-01, each with its banner:
`central-analysis/archived/cross-source-qa/conflicts-and-trust-zones.md` (its "NO CONFLICTS FOUND") and
`engineering/ingestion/archived/CROSS-SOURCE-CONNECTION-SUMMARY.md`. Twelve of the thirteen 2025 per-source
cross-source files left with them (each source folder's `RETIRED-2026-12-01-LEGACY-ANALYSES.md` records its move);
`sources/smart-pins-titus/cross-source-qa.md` stays as that non-formal source's pass-6 record. The errata summary at the head of `SOURCE-ERRATA.md` carries every entry filed by
the sweep (`audit-errata-summary-lines.py`: CLEAN, 95 entries).
