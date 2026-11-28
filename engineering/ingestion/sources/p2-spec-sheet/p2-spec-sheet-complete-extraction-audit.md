# P2 Spec Sheet — Complete Extraction Audit (audit of record)

**Source:** *Propeller P2X8C4M64P (P2) Multicore Microcontroller Spec Sheet*, Parallax Inc., copyright
**10/13/2021**, one page.
**Primary file:** `P2X8C4M64P_Propeller-2-Spec-Sheet_20211013.pdf`, held in this folder (copied from
`engineering/ingestion/external-inputs/archive/`, where the original stays). `*.pdf` is git-ignored, so the copy is
untracked.
**Ingestion run:** 2026-11-27, PDF-only (there is no DOCX edition).
**Supersedes:** `spec-sheet-audit-report.md` (2025-08-14). That report is **retired as the record**, not
edited; §0 says what it got wrong. What happens to the file itself (archive or keep) is decided separately.
**Datasheet used for comparison:** `sources/p2-datasheet/p2-datasheet-text.txt` (P2 Datasheet, release
2022/11/01), cited below as `DS:<line>`. The datasheet folder carries no `SUPERSEDED-BY` note, and its own audit of
record (`p2-datasheet-complete-extraction-audit.md`) names this text as the PDF capture.

**Edition note.** The spec sheet (10/13/2021) is **older** than the datasheet it is compared with (2022/11/01) by
thirteen months. A difference between them can be an edition difference as well as an error; each finding
below says what was read in each document.

---

## 0. What the prior report got wrong

| Prior claim (`spec-sheet-audit-report.md`) | Measured 2026-11-27 |
|---|---|
| *"Text extraction: 100% complete"*, *"Overall Health Score: 99%"* | The folder held a 3,330-byte narrative and two analysis notes: **no raw text and no primary**. The percentages were computed over an artifact that was never kept. |
| *"Perfect alignment with datasheet"*, *"No contradictions"*, *"Marketing claims supported"* | No figure was ever compared. Compared now, one figure does not match (§4, row 32: the DAC line) and nine have no datasheet counterpart (§5). |
| Images: not mentioned | The PDF carries **2** embedded images, now extracted and catalogued. |
| *"Cross-Referenced With: Datasheet specifications, Silicon documentation, PASM2 specifications"* | No row-level cross-reference existed. This audit is datasheet-only by design; the other sources belong to the conflict sweep. |

---

## 1. Document facts (`pdfinfo`, `pdfimages -list`)

| | |
|---|---|
| Pages | **1** |
| Page size | 612 x 792 pt (letter) |
| Producer | Skia/PDF m96 Google Docs Renderer |
| Created / Modified | 2021-10-13 18:01 / 18:05 MDT |
| Bytes | 288,261 |
| Text layer | present; no OCR needed or used |
| Images | **2**: 904 x 152 and 1294 x 1292, both page 1 |

---

## 2. Pass 1 — content

| Metric | Value |
|---|---|
| Artifact | **`p2-spec-sheet-text.txt`**, 60 lines |
| Method | `pdftotext -layout <pdf> p2-spec-sheet-text.txt` (one plain command) |
| Layout | Two-column lower half: each text line carries a left-column bullet and, on most rows, a right-column bullet. Right-column bullets sometimes sit on a text line of their own, between two left-column lines: line 38 (`DAC: 64 x 16-bit, 3 ns 75 ohm`) is a right-column bullet that falls between the left bullets of lines 37 and 39. Read the page, not the line, when pairing a left and a right bullet. |
| Superscript | `I²C` (line 17) keeps its `²` glyph; it is a protocol name and the `²` is not a digit to the numeral regex used in §3. |

### Control on a rendered line (line-end rejoin)

`pdftotext` without `-layout` can join a numeral to the next line. The page was rendered
(`pdftoppm -png -r 130`) and read. A line read on the rendered page, compared with the text:

| Rendered page (left column, last bullet of Selected Specifications) | `p2-spec-sheet-text.txt:43` |
|---|---|
| `Max execution @ 180 MHz 720 MIPs (90 MIPs/cog)` | `●   Max execution @ 180 MHz 720 MIPs (90 MIPs/cog)` |

All three numerals (180, 720, 90) are intact and in order. A second line read the same way:
`Digital Video: HDMI 480p @60fps, 720p @24fps` (right column, last row but one) against
`p2-spec-sheet-text.txt:56`, which also carries `ECCN 3A991A2 (EU EAR99)` from the left column on the same row.
The four video numerals (480, 60, 720, 24) are intact.

### Digit-density gate (`ingest-source` §2a)

| Run | Result |
|---|---|
| `python3 engineering/tools/validation/audit-extraction-digit-density.py engineering/ingestion/sources/p2-spec-sheet` | **Run by the arbiter at the boundary; the measured density and corpus count are entered by the arbiter below the line.** The producing pass did not run it. |

*Arbiter's measurement (2026-11-27):* `CLEAN 2 artifact(s)` — `p2-spec-sheet-text.txt` 76.6 % (36 of 47
substantive lines), the 2025 narrative 72.1 %; `--all` CLEAN 74, up from 73 by this text. **Caveat the tool carries:** a smoke alarm, never a certificate; it
detects total numeral loss only, never partial loss.

---

## 3. The numeral inventory — how it was counted, and what it reconciles to

**Count.** Every numeral token in the text was listed with
`grep -noE "[0-9]+([.,/][0-9]+)*" p2-spec-sheet-text.txt`. Each output line is one token: a run of digits,
optionally joined by `.` `,` or `/` (so `2.0`, `8542.31.0001`, `10/13/2021`, `1/2/3` are one token each).
The regex returned **97 tokens**, line by line:

`L1:5 · L6:5 · L7:5 · L8:1 · L12:5 · L13:4 · L15:1 · L17:3 · L18:1 · L24:1 · L25:1 · L30:4 · L31:2 · L32:2 ·
L33:2 · L34:4 · L35:3 · L36:1 · L37:1 · L38:4 · L39:2 · L41:2 · L43:3 · L44:6 · L45:1 · L46:1 · L47:3 · L48:2 ·
L49:2 · L50:2 · L53:1 · L54:2 · L55:1 · L56:8 · L57:2 · L60:4` = **97**.

**Split.** A token is a **claim** when it states a quantity about the chip (a count, a rate, a voltage, a size, a
rating). It is an **identifier** when it is part of a name, part number, regulatory code, address, phone number,
URL or date. **61 tokens are claims (§4, rows 1-61); 36 are identifiers (§6).** 61 + 36 = 97.

**Verdicts.** Each claim row carries one of:
- **AGREE** — the datasheet states the same figure, directly or by an arithmetic the datasheet's own figures
  support (marked *derived*; the term differs is marked *term*).
- **ROUNDING** — the spec sheet restates a datasheet figure at a different width or precision, and the datasheet
  states the underlying figure.
- **CONFLICT** — the datasheet states a different figure for the same thing.
- **UNCOMPARED** — the datasheet states no figure to compare. A fourth class, added because forcing these nine
  into AGREE would claim a check that was not possible, and forcing them into CONFLICT would claim a
  contradiction that does not exist.

**Tally of the 61 claim rows: AGREE 50 · ROUNDING 1 · CONFLICT 1 · UNCOMPARED 9** (50 + 1 + 1 + 9 = 61). Of the
50 AGREE rows, 9 are *derived* (rows 3, 6, 11, 23, 27, 28, 35, 38, 39) and 3 differ in *term* only (rows 17, 46, 52).

---

## 4. The datasheet check — one row per claim token

`DS:` = `sources/p2-datasheet/p2-datasheet-text.txt`. `SS:` = `p2-spec-sheet-text.txt`.

| # | SS line | Token | Claim, as the spec sheet states it | Datasheet evidence | Verdict |
|---|---|---|---|---|---|
| 1 | 12 | 8 | 8 identical 32-bit processors | DS:20 "8 identical 32-bit processors"; DS:53 | AGREE |
| 2 | 12 | 32 | 8 identical **32**-bit processors | DS:20; DS:53 | AGREE |
| 3 | 12 | 4 | each with **4** KB of dual-port RAM | DS:56-57: 512 longs Register RAM + 512 longs Lookup RAM, both dual-port; DS:43,45 512 x 32 bits each; 1,024 longs x 4 bytes = 4 KB. The datasheet never writes "4 KB". | AGREE (derived) |
| 4 | 12 | 320 | configurable clock up to **320** MHz | DS:2200 PLL Max 320 MHz | AGREE |
| 5 | 13 | 8 | (**8**x160 MIPs): eight cogs | DS:20 | AGREE |
| 6 | 13 | 160 | (8x**160** MIPs) per cog at 320 MHz | DS:60 "2-clock execution for all math and logic instructions"; 320 MHz / 2 = 160 MIPS. The datasheet states no MIPS figure. | AGREE (derived) |
| 7 | 13 | 64 | **64** smart I/O pins | DS:22 "64 smart I/O pins"; DS:31, DS:107 | AGREE |
| 8 | 13 | 512 | hub with **512** KB of shared RAM | DS:21 "512 KB of shared RAM"; DS:31; DS:80 | AGREE |
| 9 | 15 | 64 | Each of the **64** smart I/Os | DS:22; DS:107 | AGREE |
| 10 | 30 | 32 | Eight **32**-bit cores | DS:20; DS:53 | AGREE |
| 11 | 30 | 4 | each with **4** KB dual-port RAM | as row 3 | AGREE (derived) |
| 12 | 30 | 64 | ADC: **64** x 14-bit (count) | DS:107 "64 Smart I/O pins, each with:" and DS:110 "Delta-sigma ADC" | AGREE |
| 13 | 30 | 14 | ADC: 64 x **14**-bit (width) | **No bit width for the ADC anywhere in the datasheet**: DS:110 gives "5 ranges, 2 sources, and VIO/GIO calibration" only; `14-bit` has no hit in `p2-datasheet-text.txt`. | UNCOMPARED |
| 14 | 31 | 512 | **512** KB shared RAM | DS:21; DS:80 | AGREE |
| 15 | 31 | 1/2/3 | ADC Modes: SINC**1/2/3** | DS:111 lists "automatic 2n SINC2, adjustable SINC2/SINC3, oscilloscope". SINC2 and SINC3 appear; **SINC1 does not**, and no other ADC-mode list exists in the datasheet (the only `SINC` hits are DS:111). One token, three numerals: two match, one has no datasheet counterpart. | UNCOMPARED |
| 16 | 32 | 64 | **64** identical Smart I/O pins | DS:22; DS:107 | AGREE |
| 17 | 32 | 16 | Atomic Locks: **16** locks | DS:94 "16 semaphore bits with atomic read-modify-write operations" | AGREE (term) |
| 18 | 33 | 1.8 | Power core @ **1.8** VDC | DS:142 "Core: 1.8 VDC"; DS:2159 Vdd typ 1.8 (min 1.7, max 1.9) | AGREE |
| 19 | 33 | 3.3 | I/O pins @ **3.3** VDC | DS:143 "Smart I/O pins: 3.3 VDC"; DS:2161 Vxxyy typ 3.3 (min 3.15, max 3.45) | AGREE |
| 20 | 34 | 24 | Internal ~**24** MHz RC oscillator | DS:133 "nominally ~24 MHz"; DS:2197 RCFAST typ 24 (min 20, max 30) | AGREE |
| 21 | 34 | 20 | Internal ~**20** kHz RC oscillator | DS:137 "~20 kHz RC oscillator"; DS:2196 RCSLOW typ 20 (min 12, max 30) | AGREE |
| 22 | 34 | 54 | CORDIC math solver: **54** stage | DS:908 "54-stage pipelined CORDIC solver" | AGREE |
| 23 | 34 | 8 | CORDIC math solver: **8** function | DS:85-92 list eight functions: multiply, divide, square root, rotate, polar-to-cartesian, cartesian-to-polar, unsigned-to-logarithm, logarithm-to-unsigned. The datasheet gives the list, not the count. | AGREE (derived) |
| 24 | 35 | 130 | Low-power operation mode @ ~**130** µA | DS:137 "Internal ~20 kHz RC oscillator for low-power operation (130 µA)" | AGREE |
| 25 | 35 | 28 | Counter Modes: **28** per cog | **No datasheet figure.** The datasheet names no count of counter modes; DS:95 carries only the 64-bit free-running counter. | UNCOMPARED |
| 26 | 35 | 64 | ... & **64**-bit hub global counter | DS:95 "64-bit free-running counter which increments every clock" | AGREE |
| 27 | 36 | 32 | Clock Modes: Six **32**-bit | DS:131 "Six clock modes"; DS:775 the HUBSET clock-mode operand `##%0000_000E_DDDD_DDMM_MMMM_MMMM_PPPP_CCSS` is 32 bits. | AGREE (derived) |
| 28 | 37 | 3 | Fractional PLL, **3** stage | DS:136 chain of three: crystal divider, VCO multiplier, optional post-divider. The datasheet does not write "3 stage". | AGREE (derived) |
| 29 | 38 | 64 | DAC: **64** x 16-bit (count) | DS:107, DS:109 | AGREE |
| 30 | 38 | 16 | DAC: 64 x **16**-bit (width) | DS:109 "**8-bit**, 120-ohm (3ns) and 1k-ohm DACs with **16-bit oversampling**". The datasheet's DAC is 8-bit; 16-bit is its oversampled output width. The spec sheet states the oversampled width as the DAC width. | ROUNDING |
| 31 | 38 | 3 | DAC: ... **3** ns ... | DS:109 "(3ns)", the only nanosecond figure in the datasheet; unlabelled there as here | AGREE |
| 32 | 38 | 75 | DAC: ... 3 ns **75** ohm | DS:109 puts the 3 ns on the **120-ohm** DAC. DS:1118 `DAC 123.75 Ω, 3.3 V` and DS:1119 `DAC 75 Ω, 2.0 V` are two separate pin modes; 75 Ω is a real datasheet figure, for the 2.0 V mode, and the datasheet attaches no time to it. The spec sheet pairs the datasheet's 3 ns with the datasheet's 75 Ω. | **CONFLICT** |
| 33 | 39 | 180 | Frequency **180** MHz typical | DS:2200 PLL Typ 180; DS:2209 "Nominal PLL frequency (system clock speed) is 180 MHz at up to 105 °C" | AGREE |
| 34 | 39 | 320 | **320** MHz extended | DS:2200 PLL Max 320 | AGREE |
| 35 | 41 | 720 | Hub access speed **720** MB/s/cog | DS:81 "32-bits-per-clock sequential read/write for all cogs, simultaneously"; DS:732 "up to one long per clock"; 4 bytes x 180 MHz = 720 MB/s. The datasheet states no MB/s figure; the rate is the sequential-streaming rate. | AGREE (derived) |
| 36 | 41 | 180 | ...@**180** MHz | DS:2200; DS:2209 | AGREE |
| 37 | 43 | 180 | Max execution @ **180** MHz | DS:2200; DS:2209 | AGREE |
| 38 | 43 | 720 | ... **720** MIPs | DS:60: 2 clocks per instruction, 180 MHz / 2 = 90 MIPS per cog, x 8 cogs (DS:20) = 720. | AGREE (derived) |
| 39 | 43 | 90 | (**90** MIPs/cog) | as row 38 | AGREE (derived) |
| 40 | 44 | 1.5 | Drive modes: **1.5**k | DS:117 "logic / 1.5 k / 15 k / 150 k / 1 mA / 100 µA / 10 µA / float"; DS:1140 1.5 kΩ | AGREE |
| 41 | 44 | 15 | **15**k | DS:117; DS:1141 | AGREE |
| 42 | 44 | 150 | **150**k | DS:117; DS:1142 | AGREE |
| 43 | 44 | 1 | **1**mA | DS:117; DS:1143 | AGREE |
| 44 | 44 | 100 | **100**µA | DS:117; DS:1145 | AGREE |
| 45 | 44 | 10 | **10**µA | DS:117; DS:1146 | AGREE |
| 46 | 45 | 16 | Event & timer modes: **16** per cog | DS:71 "16 unique event trackers that can be polled and waited upon". The datasheet counts event trackers, and says nothing of timer modes. | AGREE (term) |
| 47 | 46 | 4 | Goertzel analysis: **4** ADC bit streams per cog | **No datasheet figure for Goertzel input streams.** DS:55 gives "four fast ADC input channels" per cog, and Goertzel appears only in an instruction row (DS:2068); the datasheet never connects the two. | UNCOMPARED |
| 48 | 47 | 14 | Package: **14**x14 mm | DS:148 "Dimensions: 14 x 14 mm" | AGREE |
| 49 | 47 | 14 | Package: 14x**14** mm | DS:148 | AGREE |
| 50 | 47 | 100 | exposed-pad **100**-pin TQFP | DS:147 "Exposed-pad TQFP-100" | AGREE |
| 51 | 48 | 3 | Interrupts: **3** per cog | DS:72 "3 prioritized interrupts"; DS:558-563 INT1-INT3 | AGREE |
| 52 | 48 | 16 | Interrupts: ..., **16** event sources | DS:71 "16 unique event trackers"; SETINTn takes D[3:0] (DS:1954-1956). The datasheet words them "event trackers", not "event sources". | AGREE (term) |
| 53 | 49 | 40 | Operating temperature range: -**40** to +105 °C | DS:149 "-40 to +105 °C"; DS:2152 | AGREE |
| 54 | 49 | 105 | -40 to +**105** °C | DS:149; DS:2152 | AGREE |
| 55 | 50 | 3 | Moisture Sensitivity Level (MSL) **3** | DS:150 "(MSL) 3 (168 hours)" | AGREE |
| 56 | 50 | 168 | (**168** hours) | DS:150 | AGREE |
| 57 | 53 | 12 | USB **12** Mbps | **No datasheet rate.** DS:127 says "USB full-speed and low-speed (via odd/even pin pairs)" and `Mbps` has no hit in the datasheet. | UNCOMPARED |
| 58 | 56 | 480 | Digital Video: HDMI **480**p | **No datasheet resolution.** HDMI appears once, as "HDMI modulator" (DS:67). | UNCOMPARED |
| 59 | 56 | 60 | HDMI 480p @**60**fps | as row 58 | UNCOMPARED |
| 60 | 56 | 720 | HDMI **720**p @24fps | as row 58 | UNCOMPARED |
| 61 | 56 | 24 | HDMI 720p @**24**fps | as row 58 | UNCOMPARED |

Table check: 61 rows; per verdict, AGREE rows = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16-24, 26-29,
31, 33-46, 48-56 = 50; ROUNDING = 30; CONFLICT = 32; UNCOMPARED = 13, 15, 25, 47, 57, 58, 59, 60, 61 = 9.

---

## 5. The nine UNCOMPARED claims

These are the spec sheet's claims the datasheet is silent on. Silence is not a contradiction and is not a
confirmation. Other ingested documents may carry some of them; that is the conflict sweep's reading, not this one.
Leads found in passing, recorded as leads only: the 14-bit ADC phrase appears in the Hardware Manual
(`sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:1303`, "Practical measurements of 14-bit
resolution can be made every 8,192 clocks") and in the Silicon Doc (`sources/silicon-doc/silicon-doc-text.txt:4394`);
`SINC1` appears in the Silicon Doc's streamer Goertzel text (`silicon-doc-text.txt:56,1395,1606`), where it is a
streamer accumulation mode.

| Claim | SS line | Nearest datasheet text |
|---|---|---|
| ADC 14-bit | 30 | DS:110 (no width) |
| ADC Modes SINC1 | 31 | DS:111 (SINC2, SINC3 only) |
| 28 counter modes per cog | 35 | DS:95 (64-bit counter only) |
| Goertzel 4 ADC bit streams per cog | 46 | DS:55 (four ADC input channels), DS:2068 (a Goertzel instruction row) |
| USB 12 Mbps | 53 | DS:127 (full-speed, low-speed) |
| HDMI 480p @60fps, 720p @24fps | 56 | DS:67 (HDMI modulator named) |

---

## 6. The 36 identifier tokens — not claims, accounted for

| SS line(s) | Tokens | What they are |
|---|---|---|
| 1 | 5 | `www.parallax.com/P2` (1); `+1 888-512-1024` (4) |
| 6, 7 | 10 | `P2X8C4M64P` (4 tokens each) and `(P2)` (1 each), in the title and the lead sentence |
| 8 | 1 | `P2's` |
| 12 | 1 | `The P2 has` |
| 17 | 3 | protocol names `1-WIRE`, `HUB75`, `RS485` |
| 18 | 1 | protocol name `USB 2.0` |
| 24, 25 | 2 | `Propeller 2`; `www.parallax.com/p2` |
| 54 | 2 | `RoHS3`; `EU 2011/65/EU` |
| 55 | 1 | `EU EC 1907/2006` |
| 56 | 4 | `ECCN 3A991A2` (3 tokens), `EAR99` (1) |
| 57 | 2 | `HTSUS 8542.31.0001`; `Xoroshiro128` |
| 60 | 4 | `599 Menlo Drive Suite 100`, `95765`, date `10/13/2021` |

Sum: 5 + 10 + 1 + 1 + 3 + 1 + 2 + 2 + 1 + 4 + 2 + 4 = **36**.

Two of these decode against the datasheet and agree, recorded for the reader though not counted as claims:
`P2X8C4M64P` is the datasheet's part number, whose Part Number Legend reads 8 cogs / 4 Mbit hub RAM / 64 smart I/O
pins (DS:29-31); `Xoroshiro128` is the name the datasheet gives its PRNG (DS:96, "Xoroshiro128**"). The copyright
date `10/13/2021` is the edition, and is the reason for the edition note at the top.

---

## 7. Conflicts, roundings, and the registers

### 7.1 The one CONFLICT (row 32)

The spec sheet's DAC line is `DAC: 64 x 16-bit, 3 ns 75 ohm` (SS:38). The datasheet's feature line is
`8-bit, 120-ohm (3ns) and 1k-ohm DACs with 16-bit oversampling, noise, and high/low digital modes` (DS:109), and its
(M) Pin Mode table lists four DAC modes: `DAC 990 Ω, 3.3 V`, `DAC 600 Ω, 2.0 V`, `DAC 123.75 Ω, 3.3 V`,
`DAC 75 Ω, 2.0 V` (DS:1116-1119). So **75 Ω is a datasheet figure**, for the 2.0 V fast DAC mode; the spec sheet's
number is not invented. What does not agree is the pairing: the datasheet's 3 ns belongs to the DAC it calls
120-ohm, which its own table gives as 123.75 Ω. The datasheet never says what the 3 ns measures (its audit of record
records that it is the document's only nanosecond figure), so neither document says whether the 3 ns also applies to
the 75 Ω mode. Reading the documents alone, this is a **disagreement about which impedance the 3 ns goes with**, not
a proof that either is wrong. It is recorded as a CONFLICT because the datasheet states a different figure (120-ohm)
for the same thing; the arbiter decides at filing whether the evidence supports a confirmed erratum or an open one.

**Filed as E-045** (`CONFIRMED`, `SOURCE-ERRATA.md`, 2026-11-27): the conflict between the two documents
is confirmed; which pairing is right is not, and the entry says so. The test *would it
disappear if Parallax fixed the document tomorrow?*: yes, if either document were corrected to name one
impedance. **Reached our KB?** The spec sheet's pairing is **never carried**. The datasheet's wording is carried at
`deliverables/ai/P2/architecture/smart_pins.yaml:51` (`120-ohm (3ns) and 1k-ohm 8-bit DACs, with 16-bit
oversampling`); the four DAC modes appear as separate modes without a time at
`deliverables/ai/P2/hardware/addon-hd-audio.yaml:129-130` and
`deliverables/ai/P2/language/spin2/symbols/spin2-builtin-symbols-complete.yaml:1160,1173`. (Served YAML was read
only to make this comparison.)

### 7.2 The one ROUNDING (row 30)

`64 x 16-bit` against the datasheet's `8-bit ... DACs with 16-bit oversampling`. The 16 is the datasheet's own
oversampled output width, stated as the DAC width. Recorded as rounding, not conflict, because the datasheet states
the 16-bit figure and the spec sheet's figure is traceable to it. The effective resolution behind the "16-bit" is the
open question `KNOWLEDGE-GAPS.md` **G-002** (status `PARTIAL`, `KNOWLEDGE-GAPS.md:30`) and **Q-008**
(`KNOWLEDGE-GAPS.md:103`, status `open`); this source adds the claim and no ENOB.

### 7.3 Existing errata examined

- **E-007** (`RESOLVED`, `SOURCE-ERRATA.md:289`, a clock-limit framing note): the spec sheet's
  `Frequency 180 MHz typical, 320 MHz extended` takes the datasheet's `Typ` and `Max` for the PLL (rows 33, 34);
  it states no crystal or direct-drive limit, so the entry's two framings are not in play here.
- No `SOURCE-ERRATA.md` or `KNOWLEDGE-GAPS.md` entry names the spec sheet (searched for `spec-sheet`,
  `spec sheet`, `p2-spec`: no hits in either file).

---

## 8. Cross-source

The cross-source question for this source is carried by the conflict sweep and by the 2025 joint file
`central-analysis/marketing-docs-cross-source-qa.md` (its disposition is decided separately). This audit compares
the spec sheet with the datasheet only, in each document's own terms, and does not rewrite that file.

---

## 9. Images

2 of 2 embedded images extracted to `assets/images-p2-spec-sheet-2026-11-27/` (`img-000.png`, `img-001.png`),
catalogued in that folder's `image-catalog.md`: the PARALLAX wordmark and a top-marking drawing of the P2X8C4M64P
package. Neither carries a specification; the numerals on the second are the part number only. No consumer
references exist yet (searched `deliverables` and `engineering/document-production`).

## 10. Code examples

**None.** The spec sheet carries no code. Pass 2 does not apply; nothing was validated with `pnut-ts`.

---

## 11. Gap ledger, both halves

**Rows moved OPEN to ANSWERED:** none. No row in `KNOWLEDGE-GAPS.md` asks a question the spec sheet answers.

**Rows re-tested and deliberately left open:**

| Row | What was read | Why it fell short |
|---|---|---|
| **G-002** (`PARTIAL`, `KNOWLEDGE-GAPS.md:30`) | SS:38 `DAC: 64 x 16-bit` | States the "16-bit" claim and no effective resolution or dither figure. The question is the claim's real resolution; a marketing sheet is the claim itself. |
| **Q-008** (`open`, `KNOWLEDGE-GAPS.md:103`) | SS:38 | Same: no ENOB, no dither formula. |

**No gap row filed (2026-11-27).** The six datasheet-silent items in §5 (14-bit ADC, SINC1 in the ADC list,
28 counter modes, 4 Goertzel streams, USB 12 Mbps, HDMI 480p/720p modes) are silent in the Datasheet, not in
every source: §5 already names Hardware Manual and Silicon Doc passages for two of them. Comparing them
across all the formal sources is the conflict sweep's work, which reads this table; a gap is filed only if
that sweep finds no source states them.

**Errata half:** one erratum filed, E-045 (§7.1); no existing erratum row moved or re-tested beyond E-007's relevance
note above.

---

## 12. Completeness

| Dimension | State |
|---|---|
| Pages captured | **1 / 1** |
| Raw text | **created**, `p2-spec-sheet-text.txt`, `-layout`, rendered-line control passed |
| Numerals | 97 tokens listed; 61 claims (50 AGREE, 1 ROUNDING, 1 CONFLICT, 9 UNCOMPARED) and 36 identifiers; reconciled in §3, §4, §6 |
| Images | **2 / 2** extracted and catalogued; `image-tools-mcp` gate not run |
| Digit-density gate | CLEAN, 76.6 % on the new text (§2) |
| Cross-source | datasheet only (this audit); the rest is the conflict sweep's |
| Code examples | none in the source |

**Not checked, stated so the status is not read as more than it is:** the spec sheet's prose has no numeral that
is a claim beyond the 61 rows, but its **non-numeric** claims (the protocol list, "hundreds of ... functions",
"fastest time to market", "almost any protocol") were not tested against any source; they are marketing statements,
and the protocol list is the subject of the joint cross-source file. The datasheet text is itself a PDF
extraction; its numerals were read in the lines cited, not re-rendered, except where the datasheet's own audit of
record says it rendered them (the AC and DC tables, `p2-datasheet-complete-extraction-audit.md` §4-5).
