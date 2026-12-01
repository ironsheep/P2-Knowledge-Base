# Extraction Audit — P2 HD Audio Add-on Set (#64014)

**Mode:** new / greenfield · **Passes run:** 1–5 (stage-only; no pass 6/7, no canonical writes, no ID allocation)
**Wave:** addon-wave-2026-06 · **Date:** 2026-06-27
**Two-input structure:** PRIMARY board guide (🏆) + AK5704 codec datasheet (🟡 cross-check).

## Inputs
| Input | Pages | Text layer | Role | Tier (proposed) |
|---|---|---|---|---|
| `64014-P2-HD-Audio-Add-on-Set-Guide.pdf` | 6 | clean (no cipher) | PRIMARY board guide | 🏆 primary |
| `ak5704en-en-datasheet.pdf` (AKM AK5704) | 109 | clean (no cipher) | cross-check companion (component datasheet) | 🟡 cross-check |

Text-layer sanity: `pdftotext -f 1 -l 1` on both PDFs returned clean readable English (not ciphered) → **no OCR forced**; `pdftotext -layout` used for content/tables.

## Pass 1 — Content (board guide PRIMARY)
- **Method:** `pdf2md` (docling) for structure/tables + `pdftotext -layout` for the authoritative clean text (`P2-HD-Audio-Add-on-text.txt`, 191 lines). docling cleanly recovered the ADC pin table; the **DAC pin table column-bled** in docling → reconstructed from the layout extract (lines 135–169).
- **Captured:** product overview, ADC features + key specs (10 specs) + 11-row pin table, DAC features + key specs (7 specs) + pin table + drive-strength design notes, board dimensions, resources, revision history (v1.0).
- **Paragraphs:** ~24 prose blocks · **Tables:** 2 (ADC pin map, DAC pin map) both captured · curated → `complete-P2-HD-Audio-Add-on-reference.md`.

## Pass 1 — Content (AK5704 cross-check)
- **Method:** `pdftotext -layout` (`ak5704-crosscheck-text.txt`, full 109-pg extract). **Non-exhaustive by design** — pulled only corroborating fields.
- **Captured for cross-check:** part identity/ordering, 28-pin QFN pinout (28 pins), audio interface format + register 0EH bitfields, register-map index (00H–34H+), I²C control, MIC-amp gain registers, VAD registers, clock/PLL registers → curated `ak5704-crosscheck-reference.md`.
- **Tables:** pinout + register map captured at index granularity (not every bit).

## Pass 2 — Code examples
- **Board guide contains NO embedded code** (it points to example code on the product page only). DAC "example" (31-ohm headphone Ohm's-law calc) is prose arithmetic, not a code listing.
- **Extracted: 0 · validated: 0 · failed: 0.** `pnut_ts` not invoked (nothing to compile). `assets/code-2026-06-27/` left empty.

## Pass 3 — Images (board guide)
- **Method:** `pdfimages -png` + `image-tools-mcp` quality gate.
- **Extracted: 7 · unique: 6 · quality-passed: 7/7 · OCR'd: 2** (board-004 ADC photo → silkscreen labels legible & matched pin table; board-005 dimension drawing → OCR-risk, rotated dimension text).
- Catalog: `assets/images-P2-HD-Audio-Add-on-2026-06-27/image-catalog.md`. Duplicate: board-001 == board-003 (md5).
- **AK5704 datasheet images:** NOT extracted (cross-check tier; register/timing diagrams not needed as images — bitfield facts captured as text).

## Pass 4 — Post-processing / relationships
- **Codec identity:** AKM AK5704EN (28-pin QFN), ADC board only. DAC board = pure P2 Smart Pin DACs (no codec IC).
- **I²S/TDM wiring (ADC):** MCKI / BCLK / LRCK / SDTO1 (MIC) / SDTO2 (Line); I²C control SDA/SCL @ 400 kHz; PDN power-down; WINTN interrupt (unpopulated). Header-pin → signal map captured in both refs.
- **DAC wiring:** 4 paralleled Smart-Pin outputs per channel — DAC_L = header +7..+4, DAC_R = header +3..+0; drive impedance set by # of channels combined (18.75–990 Ω, 16 steps; 2 V/3 V Vpp).
- **Header-signal ↔ codec-pin map** built (primary board signal names ↔ AK5704 pin names) — see audit §Cross-source below.

## Pass 5 — Validation / completeness
- Board guide is fully extracted (6/6 pages accounted; every section + both tables captured). **Board-guide completeness ≈ 100%** of textual content; the only non-text gaps are mechanical-drawing dimension callouts (corroborated by the spec table) and off-doc example code (lives on product page).
- AK5704 cross-check completeness: **intentionally partial** (~corroboration subset of a 109-pg datasheet) — sufficient to corroborate every board-guide codec claim.

---

## Cross-source corroboration matrix (board guide 🏆 vs AK5704 datasheet 🟡)
| Fact | Board guide says | AK5704 datasheet says | Verdict |
|---|---|---|---|
| Codec part | "AK5704EN 32-bit 4ch ADC w/ MIC pre-amp" | AK5704EN, 28-pin QFN, 4-ch 32-bit ADC + MIC amp | ✅ MATCH |
| Sampling freq | 8 k–192 kHz | 8 kHz–192 kHz | ✅ MATCH |
| Max S/N | 105 dB | 105 dB dynamic range | ✅ MATCH |
| Control I/F | I²C 400 kHz | I²C-bus 400 kHz | ✅ MATCH |
| MIC amp gain | +30..0 dB, 3 dB step | MG[3:0] gain regs 05H/06H (programmable) | ✅ consistent |
| VAD | "VAD reduces power" | VAD Setting regs 1BH–24H | ✅ MATCH |
| Ultrasonic | "supports ultrasonic recording" | up to 192 kHz fs (ultrasonic-capable) | ✅ consistent |
| Audio I/F signals | MCKI/BCLK/LRCK/SDTO1/SDTO2 | pins 5–10 + reg 0EH I²S/TDM | ✅ MATCH (1:1 pin names) |
| I²C signals | SDA(+7)/SCL(+6) | pins 2–3 SCL/SDA | ✅ MATCH |
| Power-down | PDN (+0) "L=down,H=up" | pin 14 PDN "L:Power-down,H:Power-Up" | ✅ MATCH (verbatim) |
| Interrupt | WINTN (unpopulated) | pin 4 WINTN Interrupt Output | ✅ MATCH |
| Temp range | −40..+85 °C | AK5704EN −40..+85 °C | ✅ MATCH |

**Conflicts: NONE.** Every codec-level claim in the board guide is corroborated by the datasheet. Adjudication authority where it mattered: the AK5704 datasheet is the authority for codec-internal facts; the board guide is authority for the P2 accessory-header mapping. They agree on the overlap.

> Reminder: AK5704 facts are cross-check tier — they corroborate the primary; they are NOT promoted as P2 knowledge.

## 2026-11-27 — Schematic read (64014 Rev A, 3 sheets): step 1, renders and first reading

Source: `NO-COMMIT/P2-HD-Audio-Add-on-Set-Downloads-26001/64014-RevA-P2-HD-Audio-Add-on-Set-Schematic-20220822.pdf`
(Parallax, 'Last Update: 22 Aug 2022 (MM)'; each title block carries "Copyright 2022 Parallax Incorporated. All
Rights Reserved."). The renders are therefore kept in `NO-COMMIT/` only (git-ignored) and are never committed;
every fact below is cited by sheet and drawing block. The sheets carry no grid-zone ticks on the border, so the
named block (for example "Edge expansion socket", "Pullups/Downs") is the zone.

**Renders** (pdftoppm, one command each): `NO-COMMIT/64014-revA-200dpi-{1,2,3}.png` (2339 x 1654) and
`NO-COMMIT/64014-revA-600dpi-{1,2,3}.png`. Sheets: 1 = 64014 set (bill of materials only, no nets), 2 = 64014A
ADC board, 3 = 64014D DAC board.

**Text-layer negative control.** `pdftotext -layout` on the PDF returns only the three title blocks (sheet names,
part numbers 64014 / 64014A / 64014D, Revision A, address block, copyright, update line). No net name, ref-des,
CAD, AK5704 or SDA text is in the layer. The drawing's text is curves, so every net reading below is from the image.

**Whole-image tesseract** (600-dpi renders, `--psm 11`): reads titles, section headings, ref-des labels, part
values and the impedance table in part; it garbles the small net labels and the connector pin rows (for example
"Wicir_tent", "l0+0<2410 of 4041"), and misreads digits (`$0603` as `2603`, `3.3 V` as `53.5 V`, `330` as `530`).
OCR confidence is not evidence; no net below rests on tesseract alone.

**First reading, from Read of the 200-dpi renders** (indicators until a second witness is recorded in the zone tables):
- Sheet 2, "Edge expansion socket" J101 (2x6): pin 1 VSS2, 2 VSS1, 3 IO+0, 4 IO+1, 5 IO+2, 6 IO+3, 7 IO+4, 8 IO+5,
  9 IO+6, 10 IO+7, 11 no-connect mark, 12 VIO_3V3. Chip U101 (AK5704EN) top pins: SCL IO+6, SDA IO+7, PDN IO+0,
  MCKI IO+1, LRCK IO+3, BCLK IO+2, SDTO2 IO+5, SDTO1 IO+4. These agree with the board guide's pin table
  (P2-HD-Audio-Add-on-text.txt, 'Pin Connections' page 3 of 6).
- Sheet 2, CAD: the CAD pin's wire runs to the VSS2 symbol (low); read from one render, to be confirmed by crops.
  By the datasheet reading (ak5704-datasheet-reading.md, pp.75-76) CAD = 0 gives I2C address $10.
- Sheet 2, "Pullups/Downs": R111 2.2K TVDD to IO+6 (SCL), R113 2.2K TVDD to IO+7 (SDA) labelled "I2C Pullups";
  R105 100K VSS2 to IO+0 labelled "PDN Pulldown"; R106 / R112 empty 0603 option pads (LineIn to MPWR1 / MPWR2).
  The BOM (sheet 1) lists R101, R102, R111, R113 as 2.2K 0603, R105 100k 0402, R106 / R112 unpopulated.
- Sheet 2, J102 (1x1 header, unpopulated) on WINTN; J101 pin 11 carries a no-connect mark.
- Sheet 3, "Edge expansion socket" J201 (2x6): pins 1-2 GND, 3-6 DAC_R, 7-10 DAC_L, 11-12 no-connect marks. The
  guide's DAC table: +0..+3 DAC_R, +4..+7 DAC_L, VIO3V3 N/C. Agree on first reading.
- SDTO2/TDMIN: the schematic symbol labels the chip pin SDTO2 only (no TDMIN label) and routes it to IO+5 (J101
  pin 8); the guide lists +5 as SDTO2. Datasheet reading: pin 6 is TDMIN by default and SDTO2 when SDTO2E = 1.

### Zone reading tables (2026-11-27)

**Method.** Each zone was cropped from the 600-dpi render, upscaled 2x, and viewed (Read) as an image; tesseract
(`--psm 11`) sits beside each crop as a check only and no reading rests on it. Crops are in
`engineering/ingestion/_staging/image-ops/520/` (git-ignored; never committed), named
`64014-revA-600dpi-<sheet>-crop-x..y..w..h..-up2-<tag>`; the tag alone names the crop below. Sheet 2 tags:
`cad`, `u101-right`, `u101-top`, `j101`, `pullups`, `options`, `regulator`; sheet 3: `j201`, `j202-j203`,
`outcaps`, `impedance`; sheet 1: `bom`.

**Status rule.** READ = a second witness agrees: the board guide (`P2-HD-Audio-Add-on-text.txt`, cited by line), the
AK5704 datasheet reading (`ak5704-datasheet-reading.md`, by line), or a second crop of the same zone that is legible
on its own (net names are joined by label, so a crop of the net's other end counts as a witness of the net).
UNCONFIRMED = one crop only. NOT READ = not legible in, or outside, the crops made (what was tried is stated).
The guide's pin table gives header offsets (+n) and signals, not physical J101 / J201 pin numbers, so physical pin
numbers rest on the `j101` / `j201` crop alone; the net at each pin is what carries the guide witness.

#### Sheet 1 - bill of materials (part values; no nets)

The `bom` crop is a slice of the table (rows J102 to U101); the row after U101 is clipped at the bottom and the rows
above J102 are outside the crop.

| Block | Fact | Reading | Method | Witness | Status |
|---|---|---|---|---|---|
| BOM | J102 | 1 off, 1x1 header, unpopulated | crop read | `bom`; guide line 95 ("unpopulated header" for WINTN) | READ |
| BOM | J202 jack | 3.5 mm stereo jack, CUI SJ-3523-SMT-TR (one of J103/J104/J202, qty 3, P/N 452-10018) | crop read | `bom`; `j202-j203` ("Jack Socket 3.5mm TRS") | READ |
| BOM | J103, J104 jacks | same 3.5 mm jack part | crop read | `bom` only | UNCONFIRMED |
| BOM | J105, J106, J203 | 1x3 header, unpopulated, qty 3 | crop read | `bom`; `options` (J105/J106 3-pin symbols); `j202-j203` ("Unpopulated - Customer Option") | READ |
| BOM | R111, R113 | 2.2K 5% 0603 (172-02220, Panasonic ERJ-3GEYJ222V) | crop read | `bom`; `pullups` (2.2K) | READ |
| BOM | R101, R102 | 2.2K 5% 0603 (same line as R111/R113) | crop read | `bom` only; their nets are outside every crop | UNCONFIRMED |
| BOM | R105 | 100k, 0402 (150-11052, Yageo RC0402JR-07100KL) | crop read | `bom`; `pullups` (100K) | READ |
| BOM | R106, R112 | 0603 footprint, unpopulated | crop read | `bom`; `options` ("Empty 0603") | READ |
| BOM | R107 | 3 ohm 5% 0.3W 0603 (150-00300, ROhm SDR03EZPJ3R0) | crop read | `bom`; `regulator` ("3 Ohm") | READ |
| BOM | R108 | 3 ohm, same line as R107 | crop read | `bom` only; location not in any crop | UNCONFIRMED |
| BOM | U101 | AK5704EN, IC ADC 32-bit 4-ch audio 28QFN (604-10031) | crop read | `bom`; `u101-right` (symbol label AK5704EN) | READ |
| BOM | PCB | 300-64014 raw PCB "P2-HD Audio Addon Set" | crop read | `bom` only | UNCONFIRMED |
| BOM | Rows outside the slice (capacitors, J101/J201, U102 and later) | not read | tried: the `bom` crop only; next row clipped | none | NOT READ |

Sheet 1: 8 READ, 4 unconfirmed, 1 NOT READ.

#### Sheet 2 - 64014A ADC board

| Block | Fact | Reading | Method | Witness | Status |
|---|---|---|---|---|---|
| U101 right side, CAD | **Level of the CAD pin** | The CAD wire joins the VSS2 pin's wire at a junction, continues to C104's and C105's low sides and ends at a VSS2 ground symbol: CAD is tied to VSS2 (low). | two crops, viewed | `u101-right` (all labels legible); `cad` (second crop of the zone: wire geometry, junctions and the VSS2 ground symbol legible on its own; its pin labels are clipped to "S2" / "AD" / "KO", so the pin's full name is read only in `u101-right`) | READ |
| U101 right side, CAD | **I2C address** | CAD = 0 gives %0010000 = $10 (write $20, read $21); the board answers at $10. Not $11. | rule from datasheet, level from the row above | `ak5704-datasheet-reading.md:24` (pp.75-76); row above | READ |
| U101 right side | C104 | 2.2uF, VDD12 pin to the CAD/VSS2 net | two crops | `u101-right`; `cad` ("2.2uF", vertical drop to the junction on the CAD wire) | READ |
| U101 right side | C105 value and low side | 0.1uF 16V, low side on the CAD/VSS2 net | two crops | `u101-right`; `cad` ("C1.." / "0.1uF", junction, VSS2 symbol) | READ |
| U101 right side | C105 high side | on the TVDD wire at a junction | crop read | `u101-right` only (the top is outside `cad`) | UNCONFIRMED |
| U101 right side | MCKO | no-connect mark | two crops | `u101-right`; `cad` | READ |
| U101 right side | Source of the TVDD net | the wire leaves the crop to the right; not followed | tried: `u101-right` only; no crop covers its far end | none | NOT READ |
| U101 / U102 | AVDD | U102 OUT feeds AVDD (LDO label "300mA, 3.0V"); U101's AVDD pin wires to the AVDD symbol | two crops | `regulator`; `u101-right` | READ |
| U102 | Input and support | IN from VIO_3V3 through R107 (3 ohm); EN tied to IN; GND and GND-P to VSS1; C116 and C117 1uF X7R | crop read | `regulator` only | UNCONFIRMED |
| U101 top, J101 | PDN | chip pin PDN to IO+0, J101 pin 3 | two crops | `u101-top`; `j101`; guide line 92 (+0 PDN) | READ |
| U101 top, J101 | MCKI | IO+1, J101 pin 4 | two crops | `u101-top`; `j101`; guide line 90 | READ |
| U101 top, J101 | BCLK | IO+2, J101 pin 5 | two crops | `u101-top`; `j101`; guide line 89 | READ |
| U101 top, J101 | LRCK | IO+3, J101 pin 6 | two crops | `u101-top`; `j101`; guide line 88 | READ |
| U101 top, J101 | SDTO1 | IO+4, J101 pin 7 | two crops | `u101-top`; `j101`; guide line 87 | READ |
| U101 top, J101 | **SDTO2 / TDMIN** | The chip pin is labelled SDTO2 (no TDMIN label on the symbol) and goes to IO+5, J101 pin 8; no series part. | two crops | `u101-top`; `j101`; guide line 86 (+5 SDTO2) | READ |
| U101 top, J101 | SCL | IO+6, J101 pin 9 | two crops | `u101-top`; `j101`; guide line 85 | READ |
| U101 top, J101 | SDA | IO+7, J101 pin 10 | two crops | `u101-top`; `j101`; guide line 84 | READ |
| J101 | Pins 1, 2 | VSS2, VSS1 (the guide lists one GND, line 94) | crop read | `j101`; guide line 94 | READ |
| J101 | Pin 12 | VIO_3V3 (guide: VIO3V3, line 82) | crop read | `j101`; guide line 82 | READ |
| J101 | Pin 11 | no-connect mark (guide: N/C, line 95) | crop read | `j101`; guide line 95 | READ |
| Pullups/Downs | **I2C pull-up on SCL** | R111 2.2K from TVDD to IO+6 (SCL), block labelled "I2C Pullups" | two crops plus BOM | `pullups`; `u101-top` (IO+6 = SCL); `bom` (2.2K) | READ |
| Pullups/Downs | **I2C pull-up on SDA** | R113 2.2K from TVDD to IO+7 (SDA) | two crops plus BOM | `pullups`; `u101-top` (IO+7 = SDA); `bom` | READ |
| Pullups/Downs | PDN pull-down | R105 100K from VSS2 to IO+0 (PDN), labelled "PDN Pulldown" | two crops plus BOM | `pullups`; `u101-top` (IO+0 = PDN); `bom` | READ |
| Options | R106, R112 | empty 0603 pads: LineIn_Left to MPWR1 (R106), LineIn_Right to MPWR2 (R112) | crop plus BOM | `options`; `bom` | READ |
| Options | Purpose of R106, R112 | heading reads "...using Line Inputs with ElecMic"; its left part is outside the crop | crop read | `options` only | UNCONFIRMED |
| Options | J105 / J106 pins | J105: 1 LineIn_Left, 2 VSS1, 3 LineIn_Right; J106: 1 MicIn_Left, 2 VSS1, 3 MicIn_Right | crop read | `options` only | UNCONFIRMED |
| J102 | WINTN net | J102 on the WINTN net | first reading only (200 dpi) | no crop made of it | UNCONFIRMED |
| U101 | Default state of pin 6 (TDMIN or SDTO2) | not a schematic fact: SDTO2E is register 00H bit D6 (reset 0, pin = TDMIN) | tried: the symbol and wire carry no register information | `ak5704-datasheet-reading.md:27` | NOT READ |
| U101 | Chip pin numbers | no pin number is legible on the symbol in any crop | tried: `u101-right`, `u101-top`, `cad` | none | NOT READ |
| VSS1 / VSS2 | Whether the two grounds are tied on the board | not shown in the crops (separate ground symbols and pins) | tried: `regulator`, `u101-right`, `j101`, `options` | none | NOT READ |
| Rest of sheet | MIC and line input networks, AIN and MPWR pin wiring, VDD12 source, other decoupling | not cropped | no crop | none | NOT READ |

Sheet 2: 21 READ, 5 unconfirmed, 5 NOT READ.

#### Sheet 3 - 64014D DAC board

| Block | Fact | Reading | Method | Witness | Status |
|---|---|---|---|---|---|
| J201 | Pins 1, 2 | GND, GND | crop read | `j201`; guide line 169 | READ |
| J201 | Pins 3-6 and 7-10 | pins 3, 4, 5, 6 DAC_R; pins 7, 8, 9, 10 DAC_L. By the J101 pin order (3-4 = +0/+1 ... 9-10 = +6/+7) this is +0..+3 DAC_R and +4..+7 DAC_L. The sheet prints no IO+n on J201; the offset mapping is that inference. | crop read | `j201`; guide lines 143-166 (+7..+4 DAC_L, +3..+0 DAC_R) | READ |
| J201 | Pins 11, 12 | no-connect marks on both (guide: VIO3V3 N/C, line 140) | crop read | `j201`; guide line 140 | READ |
| Impedance table | Base column (1 pin) | modes 00, 01, 10, 11: 990 ohm / 3.3 V, 600 / 2.0 V, 123.75 / 3.3 V, 75 / 2.0 V | crop read | `impedance`; guide lines 149-152 | READ |
| Impedance table | The other twelve values | 2, 3, 4 pins: 495, 330, 247.5; 300, 200, 150; 61.88, 41.25, 30.94; 37.5, 25, 18.75, each equal to the base divided by the column number | crop read, arithmetic check | `impedance`; guide lines 144-146, 154-159 (parallel rule, 123.75 / 4 = 30.94) | READ |
| Impedance table | Column heads 1..4 mean paralleled channels | the crop prints the numbers only; the meaning is by the guide's rule and the arithmetic | crop read | `impedance`; guide lines 144-146 | READ |
| Impedance table | Smartpin Mode bit labels 00..11 | printed on the sheet; the guide does not name mode bits | crop read | `impedance` only | UNCONFIRMED |
| Output caps | C201, C202 and C203, C204 | each channel: 1uF 40V PET 2220 (C201 left, C202 right) in parallel with 470uF 25V 15 mohm (C203 left, C204 right), between DAC_x and OUT_x | crop read | `outcaps` only (the `bom` slice has no capacitor rows) | UNCONFIRMED |
| J202 | Jack nets | OUT_L, OUT_R and a ground return on the three contacts | crop read | `j202-j203` only (part confirmed by `bom`) | UNCONFIRMED |
| J203 | Option header | 1x3 unpopulated "Customer Option": pin 1 OUT_L, pin 2 ground, pin 3 OUT_R | crop read plus BOM | `j202-j203`; `bom` | READ |
| Rest of sheet | R108 location, any decoupling or supply nets, other blocks | not cropped | no crop | none | NOT READ |

Sheet 3: 7 READ, 3 unconfirmed, 1 NOT READ.

#### The four required facts

1. **CAD pin net and level:** VSS2, low; I2C address $10 (write $20, read $21). READ; witnesses `u101-right` and `cad`
   (pin name complete only in `u101-right`), rule at `ak5704-datasheet-reading.md:24`.
2. **SDTO2 / TDMIN to the header:** chip pin symbol labelled SDTO2, wired to IO+5, J101 pin 8, no series part. READ;
   `u101-top`, `j101`, guide line 86. Which function the pin has at reset (TDMIN until SDTO2E = 1,
   `ak5704-datasheet-reading.md:27`) is not on the schematic: NOT READ.
3. **I2C pull-ups on the ADC board:** present. R111 and R113, 2.2K 0603, from TVDD to SCL (IO+6) and SDA (IO+7). READ;
   `pullups`, `u101-top`, `bom`. The rail is TVDD; where TVDD is fed from is NOT READ.
4. **Header pin maps against the guide:** ADC J101 (3..10 = IO+0..IO+7, 12 = VIO_3V3, 11 no-connect, 1/2 = VSS2/VSS1)
   and DAC J201 (1/2 GND, 3-6 DAC_R, 7-10 DAC_L, 11/12 no-connect) both agree with the guide's pin tables (lines
   77-95 and 135-169). No contradiction. Two points of form, not conflict: the guide lists one GND where the ADC
   header has VSS2 and VSS1; the DAC header carries no IO+n text, so its offsets follow the J101 pin order.

#### Comparison with the served YAML (`deliverables/ai/P2/hardware/addon-hd-audio.yaml`, read only)

Agreements: ADC `signal_map` offsets 0-7 (lines 46-53) match the eight signal rows above; DAC `signal_map`
(lines 111-118) matches J201; WINTN not on the 2x6 (line 55) matches J101 pin 11; DAC VIO3V3 N/C (line 120) matches
J201 pin 12; jacks and unpopulated 3-way pads (lines 64, 109) match the BOM; the four drive options (lines 127-130)
match the table's base column and the 16 steps (line 144) are the 4 x 4 table; the SDTO2E note (line 51) is
consistent with the wiring.

Contradictions with a read fact: none states a wrong value. Two statements are stale unknowns the schematic now
answers; filed as F-723 (`CONFIRMED`, held batch v1.26.1, `P2KB-CORRECTION-FINDINGS.md`, 2026-11-27), not edited:
- `addon-hd-audio.yaml:60-63` (`unknown_on_this_board`: CAD level unknown, pull-ups unknown) and `:159` (address
  unknown): the sheet reads CAD low ($10) and two 2.2K pull-ups to TVDD.
- Not in the YAML and read from the sheet: R105 100K pulls PDN (IO+0) low, so the codec is powered down until the P2
  drives PDN high.

#### Evidence for G-014 / G-039 / Q-006 (handed over; the ledger is not edited here)

*Note 2026-12-01: the statuses and line numbers below are as they stood on 2026-11-27. The gap and question research
then worked all three rows; read each one's current status in `KNOWLEDGE-GAPS.md` by its ID. This reading added no
capture artifact (the renders stay uncommitted), so no digit-density run applies to it.*

- **G-014** (`engineering/ingestion/KNOWLEDGE-GAPS.md:42`, PARTIAL, board strap re-opened 2026-10-10): the board half
  (CAD level, pull-ups) is answered by the READ rows: CAD = VSS2 low, address $10; R111/R113 2.2K to TVDD on SCL/SDA.
  Its other half ("only 4 of 16 DAC drive-impedance steps") is answered by the `impedance` crop: the sheet prints
  all 16 values (4 modes x 1-4 pins), each base / pin count.
- **G-039** (`KNOWLEDGE-GAPS.md:67`, OPEN, not on our rig): the HD-Audio half (CAD strap level) is answered by the
  schematic; the row's own rig-need names the schematic as the alternative to the bench. Served lines it cites:
  `addon-hd-audio.yaml:60-61` and `:159`. The RTC half (#64013) is untouched by this sheet.
- **Q-006** (`KNOWLEDGE-GAPS.md:101`, open again 2026-10-10): first half (CAD strap to address) answered, $10. Second
  half: the sheet shows the chip's SDTO2 pin wired to header +5 (READ); it cannot show the SDTO2E default, which is
  register state, not wiring (chip default is TDMIN, `ak5704-datasheet-reading.md:27`).
- Observation for the conflict sweep, unexplained: the guide's DAC key specification says "Vpp output: 2 V or 3 V"
  (line 124) while its table and the sheet's table state 3.3 V and 2.0 V peak.

## OCR-risk flags
- board-005 mechanical dimension drawing: dimension callouts not machine-readable (rotated text). Mitigated — numeric dims corroborated by the spec table. No fact at risk.

## Notes for pass 6/7 (NOT performed here — proposals only, see HANDBACK.md)
- Candidate dashboard row, AUTHORITATIVE-SOURCES tiers (🏆 board / 🟡 AK5704), DOCUMENT-LINEAGE entry, and any gap/expert-Q proposals are in `HANDBACK.md`. No F-/G-/Q- IDs allocated.
- *Note 2026-12-01: `HANDBACK.md` was never committed and is not in this folder. The proposals it carried were applied:
  the dashboard row (`engineering/ingestion/README.md`, P2-HD-Audio-Add-on), the tiers in `AUTHORITATIVE-SOURCES.md`
  and the lineage edge in `DOCUMENT-LINEAGE.md`.*
