# Image catalog — HUB75E Adapter for P2 Eval (#64032), H/W Rev 1.4 schematic, 1 p.

Source: `sources/p2-hub75-adapter/hub75-adaptor-v1.4-schematic.pdf` (KiCad, H/W Rev 1.4, 2020-11-25; the board's
designer is Stephen, Iron Sheep Productions: golden by admission route 2).
The PDF has no text layer. `pdfimages -list` gives 2 rasters (the two `embedded-*` files below); the other seven files
are `pdftoppm` renders of the page (one at 200 dpi, six region crops at 400 dpi). All nine were made and read on
2026-10-10 in the ingestion recorded by the audit of record, `p2-hub75-adapter-complete-extraction-audit.md`
(Passes row 3 at `:37`; coverage table at `:51-62`).

This catalog was written 2026-12-01 as an index of that record. Pixel sizes were measured for it (`file`); the
readings were **not** re-made for it. "What it shows" and the status are the audit's, cited by line. The reading of
record for every value is `p2-hub75-adapter-netlist.md`; each value there was read on the 200 dpi sheet and again on the
400 dpi crop (audit `:64-67`).

Totals over 9 files: **9 READ** (per the audit), 0 unconfirmed, 0 decorative, 0 NOT READ.

| File | px | Class | What it shows (audit line) | Status |
|---|---|---|---|---|
| `schematic-page1-200dpi.png` | 2200 x 1700 | page render | The whole sheet and the title block, verbatim (`:55`) | READ; OCR lines 57-62 of `p2-hub75-adapter-text.txt` agree |
| `crop-400dpi-hdr.png` | 900 x 1000 | crop | J1, J2 and the 3.3 V note (`:56`) | READ |
| `crop-400dpi-u1.png` | 1000 x 700 | crop | U1 and C1, all 20 pins (`:57`) | READ |
| `crop-400dpi-u2.png` | 1000 x 960 | crop | U2 and C2, all 20 pins (`:58`) | READ |
| `crop-400dpi-conn.png` | 1450 x 580 | crop | J3 and J7, all 16 pins each (`:59`) | READ |
| `crop-400dpi-idc.png` | 900 x 500 | crop | The DATA-IN connector picture and the note "GND here is Really E" (`:60`) | READ |
| `crop-400dpi-spare.png` | 760 x 980 | crop | J4, J5, J6 and the through-hole note (`:61`) | READ |
| `embedded-hub75-data-in-connector.png` | 546 x 684 | embedded raster | The HUB75 DATA-IN connector picture (`:25`, `:60`) | READ |
| `embedded-p2-eval-header-photo.png` | 205 x 804 | embedded raster (photo) | The P2 Eval header pair silkscreen (`:25`, `:62`); with J1's own net labels it is the second signal for the header-pin to offset mapping (`:65-67`) | READ |

Consumer: `p2-hub75-adapter-netlist.md` (the reading of record) and, through it, the served `hardware/hub75_adapter.yaml`.
No file name in this folder is referenced from `deliverables/`.
