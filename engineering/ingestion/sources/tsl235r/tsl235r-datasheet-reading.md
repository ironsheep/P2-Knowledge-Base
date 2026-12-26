# TSL235R datasheet — reading of record (chip facts the KB uses)

**Source:** Texas Advanced Optoelectronic Solutions Inc. (TAOS) **TSL235R — Light-to-Frequency Converter**,
document number **TAOS038E**, dated **September 2007**, 10 pages. The sheet prints no "Rev." number: the edition
token is the document number `TAOS038E`. Held as `NO-COMMIT/TSL235R-LF.pdf` (git-ignored, not committed);
text layer extracted 2026-12-24 with `pdftotext -layout` into `tsl235r-datasheet-text.txt` (this folder).
Title, document number and date are printed at the head of page 1 (text file lines 1-4) and of the later pages.
Printed page numbers equal PDF page numbers.

**Admission:** `AUTHORITATIVE-SOURCES.md` admission route 3 (Stephen, 2026-10-10) — a chip maker's datasheet is
citable for facts about **its own chip only**. It is never a source for a claim about a Parallax board or about
the P2.

**Extraction caveat:** text layer clean for tables and prose; the graphs of pages 3-4 and the drawings of pages
6-8 do not read as text. Digit density 48.8% (`audit-extraction-digit-density.py`; a total-numeral-loss alarm
only, not a completeness certificate). This is a SHORT ingestion — it covers the facts the KB page uses, not all
10 pages.

| Fact the KB uses | Datasheet says | Datasheet page | Text-file lines |
|---|---|---|---|
| Identity and output | light-to-frequency converter; output is a square wave (50% duty cycle) with frequency directly proportional to irradiance | 1 | 28-30 |
| Supply voltage | recommended operating: 2.7 V min, 5 V nom, 5.5 V max | 2 | 89 |
| Absolute maximum supply | 6 V | 2 | 76 |
| High-level output voltage | 4 V min, 4.5 V typ at IOH = -4 mA (VDD = 5 V, TA = 25 C) | 2 | 93-95 |
| Output frequency, calibration point | 200 min, 250 typ, 300 max kHz at Ee = 430 uW/cm2, 635 nm (VDD = 5 V, TA = 25 C) | 2 | 105-108 |
| Dark output frequency | 0.4 Hz typical, 10 Hz maximum at Ee = 0 (VDD = 5 V, TA = 25 C) | 2 | 109 |
| Decoupling | power-supply lines must be decoupled by a 0.01 to 0.1 uF capacitor with short leads placed close to the part | 5 | 267-269 |

## Not stated by this datasheet (so not citable from it)
- The high-level output voltage at a supply other than 5 V.
- Anything about the P2, or about whether a P2 pin accepts the output.
