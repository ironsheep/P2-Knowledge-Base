# APS6404L-3SQR datasheet — reading of record (chip facts the KB uses)

**Source:** AP Memory **APS6404L-3SQR QSPI PSRAM** (the running title on every page; page 1 also heads it
*SPI/QPI PSRAM*), **Rev. 2.3 — Apr 30, 2020**, 24 pages. Held as `NO-COMMIT/APS6404L_3SQR-rev2.3.pdf`
(git-ignored, not committed); text layer extracted 2026-12-24 with `pdftotext -layout` into
`aps6404l-datasheet-text.txt` (this folder). The revision and date are printed in every page footer
(`APM SPI 3V PSRAM Datasheet.pdf - Rev. 2.3 Apr 30, 2020   N of 24`). Printed page numbers equal PDF page
numbers.

**Admission:** `AUTHORITATIVE-SOURCES.md` admission route 3 (Stephen, 2026-10-10) — a chip maker's datasheet is
citable for facts about **its own chip only**. It is never a source for a claim about the Parallax #P2-EC32MB
module or about the P2. How many chips the module carries, which pins they sit on and what supply they get are
board facts: the module guide or unknown.

**Extraction caveat:** text layer clean for tables and prose; timing diagrams do not read as text. Digit density
79.8% (`audit-extraction-digit-density.py`; a total-numeral-loss alarm only, not a completeness certificate).
This is a SHORT ingestion — it covers the facts the KB page uses, not all 24 pages.

| Fact the KB uses | Datasheet says | Datasheet page | Text-file lines |
|---|---|---|---|
| Organization | 64 Mb, 8M x 8 bits; SPI/QPI interface, SDR | 1 | 13, 20 |
| Supply voltage | VDD = 2.7 to 3.6 V | 1 | 12 |
| Clock limits | 133 MHz for 32-byte wrapped burst at VDD = 3.0 V +/-10%; 109 MHz for 32-byte wrapped burst at VDD = 3.3 V +/-10%; 84 MHz for linear burst | 1, 7 (Table 1 note), 23 (Table 10) | 14-19, 158-160, 954-956 |
| Default burst mode | linear burst; only linear burst crosses a page boundary | 11, 23 | 344, 954 |
| Part APS6404L-3SQR-ZR | USON-8, Tc = -25 C to +85 C, 133 MHz (with the note above) | 7 (Table 1) | 155 |
| -ZR is standard grade | Operating Temperature (standard) -40(-25*) to 85 C, *USON package ZR | 21 (Table 8) | 879 |
| Maximum CE# low time (tCEM) | 8 us standard grade, 4 us extended grade | 23 (Table 10) | 935-936 |

## Not stated by this datasheet (so not citable from it)
- The supply voltage the #P2-EC32MB module gives the chips, so which of the two wrapped-burst limits applies there.
- Any transfer rate of the module, or anything about a P2 driver.
