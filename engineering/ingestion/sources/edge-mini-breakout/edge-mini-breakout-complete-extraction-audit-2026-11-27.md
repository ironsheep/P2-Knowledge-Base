# P2 Edge Mini Breakout Board (#64019) — Extraction Audit of Record (2026-11-27)

**Source**: `64019-P2-Edge-MiniBreakoutBoardGuide-v1.1.pdf`, v1.1, 11/30/2020, 10 pages, 1,413,129 bytes (`pdfinfo`: 10 pages).
**Supersedes**: `edge-mini-breakout-complete-extraction-audit.md` (2025-08-24). See `SUPERSEDED-BY-2026-11-27-REEXTRACTION.md`.
The earlier audit's completeness claim is retired with it. This audit states only what was measured.
**Run date**: 2026-11-27.
**Status of the image readings**: second pass complete. Of the 13 image objects: **7 READ** (47, 2, 7, 14, 15, 36, 18), **4 unconfirmed in part** (25, 26, 29, 30),
**2 decorative** (48, 34), **0 NOT READ**; 7 + 4 + 2 + 0 = 13. The witness for each is in
`assets/images-edge-mini-breakout-2026-11-27/image-catalog.md` and in section 7 below. What stays unconfirmed is the p9 socket-pinout rows 1 and 2 and the p10 hole and header positions.

## 1. Outputs

| Output | Command | Result |
|---|---|---|
| Raw text | `pdftotext -layout <pdf> edge-mini-breakout-text.txt` | 345 lines, 15,021 bytes; the text layer is clean English (not ciphered); control: page footers `Page N of 10` at lines 39, 66, 111, 145, 193, 238, 247, 304, 334, 345 |
| Structured reference | `pdf2md --image-export-mode placeholder --output <scratchpad> <pdf>`, then `mv` to `complete-edge-mini-breakout-reference.md` | 390 lines, 17,120 bytes (`wc -lc`). The 16 picture positions are `<!-- image -->` placeholder lines (lines 1, 13, 48, 88, 96, 106, 132, 136, 158, 164, 168, 170, 176, 227, 231, 235); no picture is embedded. An earlier run with embedded pictures was 3,276,272 bytes with 16 base64 pictures; apart from the image lines the text is identical (a diff of the two with image lines removed: 0 lines). See section 4 for its defects; it is the tool's output, unedited |
| Ruled tables | `camelot lattice -p all -f csv -o edge-mini-tables.csv <pdf>` | `Found 2 tables`: `edge-mini-tables-page-8-table-1.csv` (37 lines, the Edge Connector Pin Assignments table) and `edge-mini-tables-page-9-table-1.csv` (4 lines, the ratings table) |
| Images | `pdfimages -png <pdf> assets/images-edge-mini-breakout-2026-11-27/img` | 21 files, `img-000.png` to `img-020.png` (17 images, 4 transparency masks) |
| Image catalog | `assets/images-edge-mini-breakout-2026-11-27/image-catalog.md` | 13 object entries |
| Page renders | `pdftoppm -r 200 -png <pdf> _staging/image-ops/496/page` | `page-01.png` to `page-10.png` (git-ignored working files) |

## 2. Image object count

`pdfimages -list <pdf>` was run as one command and its rows counted by the object column, smask rows excluded:
17 image rows, objects **47, 48, 2, 7, 34, 34, 36, 34, 14, 15, 36, 34, 18, 25, 26, 29, 30**, i.e. **13 distinct objects**
(2, 7, 14, 15, 18, 25, 26, 29, 30, 34, 36, 47, 48). Object 34 is used on four rows and object 36 on two. The 4 smask rows
(5, 7, 10, 15) all belong to object 34. There are 12 distinct pixel sizes, because objects 47 and 2 are both 1000 x 1000.
The catalog has 13 entries, and each of the 21 extracted files appears in it.

## 3. Page ledger

Every page has text. Pages 3 and 8 carry no image.

| Page | Raw text lines | Content | Tables | Images (objects) |
|---|---|---|---|---|
| 1 | 1-39 | Contact banner, title, product intro, five headers / 40 pins, Features | none | 47, 48 |
| 2 | 40-66 | Key Specifications, Orientation | none | 2 |
| 3 | 67-111 | Compatible Products (getting-started kit, wireless, Click, add-on boards) | none | none |
| 4 | 112-145 | Feature Descriptions diagram; 1 Edge Module Socket; 2 Power Jack; two CAUTION notes | none | 7, 34 x2 |
| 5 | 146-193 | 3 Prop Plug header; 4 Reset; 5 Protoboard Matrix; 6 Accessory Headers (with 5V) | none | 36, 34 |
| 6 | 194-238 | 7 Headers (without 5V); 8 Mounting Holes; VIO 3.3 V and GND access; Warning | none | 14, 15, 36, 34 |
| 7 | 239-247 | Propeller 2 Physical Pins (heading and intro; the pinout is a figure) | none | 18 |
| 8 | 248-304 | Edge Connector Pin Assignments | camelot 1 (matches the text, 8 groups + P56-P63 functions + RESn / 5V / GND / NC) | none |
| 9 | 305-334 | Programming Software, Resources, Ratings, Edge Socket Pinout heading | camelot 1 (ratings) | 25, 26 |
| 10 | 335-345 | Board Dimensions (two figures), Revision History | none | 29, 30 |

The ruled tables were read by two paths that agree: the `pdftotext -layout` text and the camelot CSV (page 8: the same 8 group rows, 8 pin-function rows and 4 "Other" rows; page 9: the same 3 ratings rows).

## 4. Defects of the structured reference (`complete-edge-mini-breakout-reference.md`)

The raw text is the reading text for this guide. The reference was checked line by line against it:

- `:38` joins words: "P2WXWiFi Adapter (#64007) andWX WiFi SIP module"; the text reads "P2 WX WiFi Adapter (#64007) and WX WiFi SIP module".
- `:124` joins "holematrices"; the text reads "hole matrices".
- Lines 98, 108 and 134 are a stray `A` where a warning icon was.
- Lines 237-390 are fragments of tesseract-style text recognised inside the two page 10 dimension figures (single numbers, `mm`, `mese`, `PNIS`, `PP`), in scrambled order. They carry no usable dimension. The dimensions are read from the figures themselves (catalog, objects 29 and 30).
- The page 9 pinout figure is an `<!-- image -->` placeholder (lines 227 and 231); its cell text is not in the reference.

The reference's tables on pp.8 and 9 match the camelot CSVs. Nothing in the reference is read as a value without the raw text or the figure beside it.

## 5. Dimension cross-check (p10, objects 29 and 30)

The inch drawing and the millimetre drawing print the same quantities. At 25.4 mm per inch, each pair agrees:

| Inch drawing | Millimetre drawing | inch x 25.4 |
|---|---|---|
| 3.15 in (length) | 80.01 mm | 80.01 |
| 1.4 in (width) | 35.56 mm | 35.56 |
| 1 in (first hole from board end) | 25.4 mm | 25.4 |
| 2 in (hole to hole) | 50.8 mm | 50.8 |
| 0.15 in | 3.81 mm | 3.81 |
| 0.2 in | 5.08 mm | 5.08 |
| 1 in (hole to hole across) | 25.4 mm | 25.4 |
| 0.1024 in | 2.6 mm | 2.60 |
| 0.1 in | 2.54 mm | 2.54 |

The lengths sum: 1 + 2 + 0.15 = 3.15 in and 25.4 + 50.8 + 3.81 = 80.01 mm. The widths sum: 0.2 + 1 + 0.2 = 1.4 in (5.08 + 25.4 + 5.08 = 35.56 mm).
The p2 text prints the overall size as "3.15 x 1.4 in (80 x 35.5 mm)", which agrees with the overall figures (35.56 rounds to 35.5 in the text, as printed).
The overall size (3.15 x 1.4 in, 80 x 35.5 mm) has a second statement in the guide's own text (p2), so the **overall size is READ**.
The hole and header positions have no statement outside the two drawings, and the inch/mm agreement is within one figure, so they are **unconfirmed**:
no other held document prints this board's dimensions.

## 6. What the guide says about headers, set against the 2025 audit

- p1: "Forty of the P2 Edge Smart I/O pins are available at five 0.1" pin header sockets". Four accessory headers take single or dual accessory boards;
  the fifth single header carries the programming pins (P56-P63). P0-P31 and P56-P63 are at headers; P32-P55 need jumper wires to the protoboard areas.
- p4 and p10 (objects 7, 29, 30): the five headers are P0-P7, P8-P15, P16-P23, P24-P31, P56-P63. The callouts mark P0-P7, P8-P15 and P16-P23 as the 5V-output headers (3), and P24-P31 and P56-P63 as the headers without 5V (2).
- p5 section 6 says "Each of the Propeller 2's 64 smart I/O pins connect to an accessory header". That conflicts with p1, p4, p10 and with the guide's own statement that P32-P55 are not at headers. The p5 and p6 figure (object 36) shows a P48-P55 header (`5V 54 52 50 48 GND / V48 55 53 51 49 GND`) that this board does not have.
  The guide's own p6 text calls it "the image", an example for the Vxx naming.
- The 2025 audit lists "Four 2x6 headers with 5V: P0-P7, P8-P15, P16-P23, P48-P55" (its line 61), six headers in all, and in the same file says P48-P55 has no header (its lines 38 and 47). Both cannot hold. The board figures (objects 7, 29, 30, 47) show three 5V headers and no P48-P55 header. The 2025 audit's line 61 is wrong against the document.
- The 2025 audit's pin-access table (its lines 119-125) marks the 32MB Edge Module's P32-P39 as "Used by PSRAM". The 32 MB module guide states "Smart I/O pins P0-P39 are fully free; P40-P57 are routed to on-module 32 MB RAM" (`sources/edge-32mb-module/edge-32mb-module-narrative.txt:417`). That table is wrong for P32-P39 against the module guide.
  The 2025 cross-source file is left to its own retirement.

## 7. Image readings and their state

Readings and witnesses are in the catalog. Summary of the pin and dimension figures (pages 7 to 10):

| Figure | Reading | Witness | State |
|---|---|---|---|
| p9 object 25, Edge Socket Pinout, rows 3 and 4 (40 cells) | Row 3 `5V GND RESn V08 P62 P60 ... V32 P38`; row 4 `5V GND GND V00 P63 P61 ... V40 P39` | The P2-EC Edge Module Rev D guide p.12 (Module Dimensions), pad silkscreen strip, rendered at 300 dpi, cropped and rotated: `_staging/image-ops/496/ecmod-p12-rot270cw-x580y1425w1420h100-up2.png` (OCR beside it as `.txt`; the crop viewed). It reads along the edge `RESn V00 V08 P63 P62 P61 P60 P59 P58 P57 P56 V56 V16 P55 P54 P53 P52 P51 P50 P49 P48 V48 V24 P47 P46 P45 P44 P43 P42 P41 P40 V40 V32 P39 P38`, then GND and 5-16 VIN. Read in pairs these are the Mini's row 4 / row 3 cells column by column (V00/V08, P63/P62, P61/P60, P59/P58, P57/P56, V56/V16, P55/P54, P53/P52, P51/P50, P49/P48, V48/V24, P47/P46, P45/P44, P43/P42, P41/P40, V40/V32, P39/P38; RESn at the end) | **READ**; independent witness (the module's own silkscreen) |
| p9 object 25, rows 1 and 2 (P0..P37, NC) | Row 1 `P1 P3 ... P37 NC`; row 2 `P0 P2 ... P36 NC` | The module guide p.12 strip shows only the row 3 / row 4 edge. The module guide's text (`sources/edge-standard-module/edge-standard-module-text.txt:321-372`, "Edge Connector Pin Assignments") lists the pins by group (P0-P7 ... P56-P63) and states no pad order; `:395` gives NC only as a pin description. The 64029 guide p.10 prints the same four rows (see next row) but is not the witness | **unconfirmed** |
| p9 object 25 against the 64029 guide p.10 ("P2 Edge Socket Pinout (PCB Bottom View)", `_staging/image-ops/496/eb64029-p10-10.png`, viewed) | Four rows | All four rows, 80 cells, identical to the Mini's p9 table, cell for cell (row 1 `P1 ... P37 NC`, row 2 `P0 ... P36 NC`, row 3 `5V GND RESn V08 ... V32 P38`, row 4 `5V GND GND V00 ... V40 P39`) | **Agrees.** Sibling guides may share the artwork; recorded as agreement, not as the witness |
| p9 object 26 | The same table, on a `64018 REV A` board drawing not visible on the printed page | Table cells identical to object 25 | Unconfirmed in rows 1 and 2 as for object 25; not 64019 content; phase-one viewing stands |
| p10 objects 29, 30, board drawings | Header labels; dimensions as in the catalog and section 5 | Header labels agree with objects 7, 47 and the p6 close-ups 14 and 15. Overall size: p2 text "3.15 x 1.4 in (80 x 35.5 mm)" | **Overall size READ.** Hole and header positions **unconfirmed**: no independent witness (the inch and mm figures are one source) |
| p7 object 18, chip pinout (100 labels) | `P2X8C4M64P`; left 1-25 `TEST VDD P0 P1 V0003 ... P14 P15`; bottom 26-50 `VDD P16 ... P31 XO`; right 51-75 `XI VDD P32 ... P47`; top 100-76 `RESN P63 P62 V6063 ... VDD` | The Hardware Manual `fig-01` transcription, `sources/p2-hardware-manual/p2-hardware-manual-complete-extraction-audit.md` section 8.3 (lines 525-536). Object 18 (`assets/images-edge-mini-breakout-2026-11-27/img-016.png`) viewed against it: **100 of 100 labels compared, all agree** (25 per edge; pin numbers 1-100 read in order; no difference). Another Parallax document's drawing: it witnesses label content, as that audit records for the Eval Board copy | **READ** |
| p6 objects 14, 15, 36 header close-ups | Read | 14 and 15 agree with obj 29 and the p6 text; 36 is an example header the board lacks | 14, 15 **READ**; 36 **READ** as an example, not a board fact |

The pin names read from the p9 and p10 figures agree with the text pin table on p8 (the 8 I/O groups with V00, V08, V16, V24, V32, V40, V48, V56 and the P56-P63 functions), apart from the P58-P61 functions, which the figures do not carry.

## 8. The 2025 audit's residuals

| Residual named in the 2025 audit | State here |
|---|---|
| Completeness claim, stated twice with no raw text, structured reference or image catalog behind it | **Retired.** Replaced by the measured outputs of sections 1 to 3 |
| "Four 2x6 headers with 5V ... P48-P55" | **Corrected** (section 6): three headers with 5V, two without, five in all |
| Header and 32MB pin-access table | **Corrected for P32-P39 on the 32MB module** (section 6) |
| Questions for Enhanced Coverage 1, power budget with all eight regulators at 300 mA | The document gives 300 mA per group and "up to 3A for heavy load and multi-cog use" for the module supply (text :298); it gives no total budget. **Re-stated, source silent** |
| 2, 3, 4, 5, 7, 8, 9, 10, 12 (thermal, signal integrity, rationale for P32-P55 and for the 5V choice, module clearance, accessory fit, forward compatibility, pin-assignment strategy, multi-board supply sharing) | A read of the whole raw text and a search of it for `thermal`, `impedance`, `crosstalk`, `clearance`, `height`, `rationale`, `multiple` returned no hit on any of these. **Re-stated, source silent.** The only related statement is the p6 warning not to join Vxx pins |
| 6, intended use of the 4 x 5 hole matrices | p5 section 5: "Use these to add components and access additional Smart I/O pins directly from the Edge connector"; p1: P32-P55 are reached by bottom-side jumper wires to them. **Answered by the document** |
| 11, can the Prop Plug debug a running program | p5 section 3: a dedicated 4-pin "programming and debugging header", with the Prop Plug LEDs showing "programming or debugging data". The document does not describe debugger behaviour beyond that. **Partly answered; the rest stays source-silent** |
| "Question coverage about 40%" | Retired with the old audit; not carried forward as a figure |

## 9. Findings for the registers (proposed; the register entry is written separately)

**Filed 2026-11-27:** the first candidate below is **E-048** (`CONFIRMED`, `SOURCE-ERRATA.md`; the served
page follows the right statements, 40 pins). The second, the dagger with no footnote, is **not filed**:
a dangling mark states no wrong value (the #64029 guide's ratings table carries the same unexplained
dagger, p.10). The other items are recorded here for the conflict sweep.

Each item below is a draft as written in the first pass, with placeholder IDs; none is a register entry.

- Source erratum candidate: p5 section 6 says all 64 smart I/O pins connect to an accessory header; the board has five headers carrying 40 pins (p1, p4, p10), and the figure beside it (object 36) shows a header the board lacks. Would disappear if Parallax corrected the page. Reached our KB: not compared (the served KB is read only in a comparing step).
- Source erratum candidate (minor): the ratings table on p9 marks "DC Barrel Jack Supply Voltage" with a dagger, and no footnote with a dagger appears anywhere in the guide (the text file has the dagger once, at :322).
- Source typos (not worth separate rows): p4 section 2 says "P2 Edge Breadboard" (a different product, #64020); p6 "P24-–P31"; p6 "the the".
- Possible conflict for the conflict sweep: the Mini guide's P58-P61 functions list flash SPI only, while the Rev C and later P2-EC guide adds microSD functions (`sources/edge-standard-module/edge-standard-module-text.txt:362-368`). The Mini guide (2020) predates the microSD socket; not asserted as an error.
- The Mini guide gives the input as 5 VDC, absolute maximum 5.5 VDC (the barrel jack), and the Rev D module guide gives 5-16 VIN, maximum 16 V (`edge-standard-module-text.txt:386`). Different boards; recorded for the conflict sweep, not asserted as a conflict.

## 10. Gap ledger, both halves

Rows examined against this extract: G-012 (accessory-header +N offset), G-019 (I/O pin AC timing), G-020 (thermal and layout), G-022 (mikroBUS), Q-012 (host boards for the HUB75 adapter).

Moved OPEN to ANSWERED: none.

Re-tested and left as they stand:
- G-012: already ANSWERED. This guide adds the printed header silkscreen of the three header orientations (objects 7, 29, 30: `GND 1 3 5 7 V00 / GND 0 2 4 6 5V` for P0-P7 and the same pattern for P8-P15; `5V 22 20 18 16 GND / V16 23 21 19 17 GND` for P16-P23). The guide does not use `+N`. Not a status change.
- G-019: the guide gives 3.3 V recommended, 3.6 V maximum on any I/O pin and 30 mA per pin (p8 and p9 tables); no switching characteristic. Stays open.
- G-020: the guide holds no thermal figure (search above). Stays as it stands.
- G-022: the guide mentions the Click adapter only as a product to buy (p3). Stays open.
- Q-012: the Mini guide lists the P2 Edge Mini Breakout among add-on hosts only in the sense of its own accessory headers (p3: "These boards fit directly on the 2x6 accessory headers"); it does not name the HUB75 adapter. No change.

## 11. Gates

The digit-density check, the row-artifact check and the register hygiene checks are run by the arbiter at the task boundary on `edge-mini-breakout-text.txt` and `complete-edge-mini-breakout-reference.md`; their results are recorded by the arbiter. None was run in this pass.
