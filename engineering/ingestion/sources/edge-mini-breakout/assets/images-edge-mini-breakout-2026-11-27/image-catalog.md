# Image catalog — P2 Edge Mini Breakout Board Guide (#64019) v1.1 (11/30/2020), 10 pp

Source: `sources/edge-mini-breakout/64019-P2-Edge-MiniBreakoutBoardGuide-v1.1.pdf`.
Extracted 2026-11-27 with `pdfimages -png` into this folder (21 files, `img-000.png` to `img-020.png`).

## Count

`pdfimages -list` returns 21 rows: 17 `image` rows and 4 `smask` rows (rows 5, 7, 10, 15).
The 17 image rows carry **13 distinct PDF objects**, counted by the object column with smask rows excluded:

| Object | 47 | 48 | 2 | 7 | 34 | 36 | 14 | 15 | 18 | 25 | 26 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rows using it | 1 | 1 | 1 | 1 | 4 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

(4 + 2 + 11 single-use rows = 17.) The 13 objects have 12 distinct pixel sizes: objects 47 and 2 are both 1000 x 1000.
The 4 smask rows are the transparency masks of object 34 (the warning icon); they are not images and are not catalogued as objects.
This catalog has 13 object entries.

Consumer = what the image illustrates and where its file name is referenced downstream. The file names in this folder are new;
`grep -rlF "images-edge-mini-breakout" deliverables engineering/document-production` returned no file, so no image has a downstream reference yet.

Reading status: **R** = read with the Read tool on the extracted file or the 200 dpi page render; **T** = whole-image `tesseract --psm 11`.
A reading from R or T is the extractor's own reading and is not a witness. "Witness" names an independent source or states that none is held.
State: **READ** (reading plus a named witness), **unconfirmed** (no independent witness held, reason stated), **decorative**.

Totals over the 13 objects: **7 READ** (47, 2, 7, 14, 15, 36, 18), **4 unconfirmed in part** (25, 26: rows 1 and 2 of the socket table; 29, 30: hole and header positions), **2 decorative** (48, 34), **0 NOT READ**. 7 + 4 + 2 + 0 = 13.

| Obj | Files (page) | px | Class | What it shows | Reading (first pass) | Witness / status |
|---|---|---|---|---|---|---|
| 47 | `img-000.png` (p1) | 1000 x 1000 | photo | Product photo of the 64019 board, top view, with header silkscreen legible | R from the p1 render: header labels `GND 56 58 60 62 / GND 57 59 61 63 V56` (left), `V24 31 29 27 25 GND / 30 28 26 24 GND` (top), `5V 22 20 18 16 GND` (top right), `GND 1 3 5 7 V00` / `GND 0 2 4 6 5V` and `GND 9 11 13 15 V08` / `GND 8 10 12 14 5V` (bottom), `P0`, `P38`, `5VDC`, `PropPlug` | **READ.** Header ranges and Vxx labels are witnessed by the guide's text (p1 five headers, 40 pins; p8 pin table V00 to V56, P56-P63 functions) and agree with obj 7, 29, 30 and the p6 close-ups 14 and 15 |
| 48 | `img-001.png` (p1) | 904 x 152 | decorative | Parallax wordmark in the page header | R: the word PARALLAX | decorative, no reading needed |
| 2 | `img-002.png` (p2) | 1000 x 1000 | photo | P2 Edge Module seated in the breakout socket, shown as the correct orientation; module top reads `P2`, LEDs `P56` `P57`, component side toward the RESET button | R from the p2 render; the board edge labels `-P0`, `GND 16 18 20 22 5V`, `GND 24 26 28 30` are visible at photo scale | **READ** for the orientation: the p2 and p4 text states the same (P0 and P38 labels either side of the socket; component side toward RESET). The edge-pad labels on the module are not claimed as a reading |
| 7 | `img-003.png` (p4) | 954 x 423 | annotated diagram | Rendered board, top view, with cyan callouts 1 to 8 (1 socket, 2 power jack, 3 Prop Plug header, 4 reset, 5 protoboard x2, 6 headers with 5V x3, 7 headers without 5V x2, 8 mounting hole) | R: callout 6 sits on the P0-P7, P8-P15 and P16-P23 headers; callout 7 on the P24-P31 and P56-P63 headers. Header labels as in obj 47 | **READ.** Matches the p5 and p6 body text (three headers with 5V output, two without) and obj 29. Five headers in all; no P48-P55 header is drawn |
| 34 | `img-004.png` + mask `img-005.png` (p4), `img-006.png` + `img-007.png` (p4), `img-009.png` + `img-010.png` (p5), `img-014.png` + `img-015.png` (p6) | 300 x 289 | decorative | Yellow warning triangle with an exclamation mark, the CAUTION / Warning icon | R: a triangle icon, no text | decorative; 4 placements, 1 object |
| 36 | `img-008.png` (p5), `img-013.png` (p6) | 318 x 175 | figure | A 2x6 header close-up: top row `5V 54 52 50 48 GND`, bottom row `V48 55 53 51 49 GND` | R. Used as the p6 "for example in the image, V48 would mean VIO voltage for I/O pins 48 to 55" figure | **READ** as an example of the header pattern, not as a board fact: the p6 text calls it "the image" for the Vxx naming, and the board has no P48-P55 header (obj 7, 29, 30, p1 text); see the audit, finding on the header count. Same pixel size and the same row text as the header close-up in the sibling 64020 guide (a re-used picture, not a witness) |
| 14 | `img-011.png` (p6) | 261 x 163 | figure | P24-P31 header close-up: `GND 25 27 29 31 V24` over `GND 24 26 28 30 [white square]` | R | **READ.** Matches obj 29 and obj 47 rotated 180 degrees (the white square beside V24 is the unlabelled unconnected pin the p6 text describes) |
| 15 | `img-012.png` (p6) | 322 x 188 | figure | P56-P63 header close-up: `RES 62 60 58 56 GND` over `V56 63 61 59 57 GND` | R | **READ.** Matches obj 29 and the p6 text (RES label beside V56) |
| 18 | `img-016.png` (p7) | 1527 x 1513 | diagram | 100-pin chip pinout, package marked `P2X8C4M64P`, pin numbers 1 to 100 with names | R from the p7 render: pins 1 `TEST`, 2 `VDD`, 3 `P0`, 4 `P1`, 5 `V0003`, 97 `V6063`, 91 `V5659`, 100 `RESN`, 75 `P47`, 51 `XI`, 50 `XO`; the OCR (T) reproduced only part of the table and garbled others | **READ.** The image (`img-016.png`) was viewed against the 100-label transcription of the Hardware Manual `fig-01` (`sources/p2-hardware-manual/p2-hardware-manual-complete-extraction-audit.md` section 8.3, lines 525-536): 100 of 100 labels compared (left 1-25, bottom 26-50, right 51-75, top 76-100), all agree, no difference; part marking `P2X8C4M64P` agrees. Another Parallax document's drawing: it witnesses label content, not an independent measurement of the chip. The same-size 1527 x 1513 image is in the 64020 guide |
| 25 | `img-017.png` (p9) | 1600 x 801 | diagram | `P2 Edge Socket Pinout (PCB Bottom View)`: the 64019 bottom-side PCB (silkscreen `64019 REV A`, `parallax.com`, `P2 EDGE MINI BREAKOUT`) above a four-row pin table titled `Edge Socket Pinout - Bottom View` | R and T agree. Row 1: `P1 P3 P5 ... P37 NC` (odd pins P1 to P37, 19 cells, then NC). Row 2: `P0 P2 ... P36 NC`. Row 3: `5V GND RESn V08 P62 P60 P58 P56 V16 P54 P52 P50 P48 V24 P46 P44 P42 P40 V32 P38`. Row 4: `5V GND GND V00 P63 P61 P59 P57 V56 P55 P53 P51 P49 V48 P47 P45 P43 P41 V40 P39`. Each row is 20 cells; 80 in all = 64 I/O + 8 Vxx + 2 x 5V + 3 GND + RESn + 2 NC | The 80-cell count checks (64 + 8 + 2 + 3 + 1 + 2 = 80). **Rows 3 and 4: READ.** Witness: P2-EC Edge Module Rev D guide p.12 pad silkscreen strip at 300 dpi, `engineering/ingestion/_staging/image-ops/496/ecmod-p12-rot270cw-x580y1425w1420h100-up2.png` (OCR beside it as `.txt`; the crop viewed): `RESn V00 V08 P63 P62 ... V40 V32 P39 P38`, which in pairs is the Mini's row 4 / row 3 cells column by column, RESn at the end. **Rows 1 and 2: unconfirmed**: the module guide's p.12 strip shows only that edge, and its text (`edge-standard-module-text.txt:321-372`) lists pins by group without pad order. The 64029 guide p.10 (`_staging/image-ops/496/eb64029-p10-10.png`) prints all four rows identically to this table; recorded as agreement, not as the witness (sibling guides may share the artwork) |
| 26 | `img-018.png` (p9) | 1600 x 584 | diagram, not visible on the page | A bottom-side PCB marked `64018 REV A` with routed traces, above the same four-row pinout table | R and T. The table cells read identically to obj 25. The page render (200 dpi) shows only obj 25; obj 26 lies under or beside it and is not seen on the printed page | The table agrees with obj 25 cell for cell, so rows 3 and 4 carry obj 25's witness and rows 1 and 2 are **unconfirmed** as for obj 25. The `64018` board is not the 64019; recorded as a hidden duplicate from an earlier or sibling board, not as 64019 content; the phase-one viewing stands |
| 29 | `img-019.png` (p10) | 1600 x 812 | dimensioned drawing | Board dimensions in inches, top view | R: overall `3.15 in` x `1.4 in`; mounting-hole spacing `1 in`, `2 in`, `0.15 in` along the length; `0.2 in` and `1 in` along the width; `0.1024 in` first hole to the socket-side reference; `0.1 in` pin pitch. T returned only the board labels (garbled), no dimensions | **Overall size READ** (3.15 x 1.4 in; second statement in the p2 text "3.15 x 1.4 in (80 x 35.5 mm)"). Hole and header positions **unconfirmed**: no independent witness, the inch/mm agreement is within one figure (audit section 5) |
| 30 | `img-020.png` (p10) | 1600 x 829 | dimensioned drawing | The same drawing in millimetres | R: `80.01 mm` x `35.56 mm`; `25.4`, `50.8`, `3.81` mm along the length; `5.08` and `25.4` mm along the width; `2.6 mm`, `2.54 mm` | As obj 29: overall size 80.01 x 35.56 mm **READ** (p2 text 80 x 35.5 mm); hole and header positions **unconfirmed** |

## Page coverage of the images

| Page | Objects on the page |
|---|---|
| 1 | 47, 48 |
| 2 | 2 |
| 3 | none (text page) |
| 4 | 7, 34 (twice) |
| 5 | 36, 34 |
| 6 | 14, 15, 36, 34 |
| 7 | 18 |
| 8 | none (text and one ruled table) |
| 9 | 25 (visible), 26 (not visible on the render) |
| 10 | 29, 30 |

Page renders at 200 dpi are in `engineering/ingestion/_staging/image-ops/496/` (git-ignored working files).
