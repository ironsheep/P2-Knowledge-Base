# Image catalog — Propeller P2X8C4M64P (P2) Multicore Microcontroller Spec Sheet

**Source:** `P2X8C4M64P_Propeller-2-Spec-Sheet_20211013.pdf` (Parallax Inc., copyright 10/13/2021, 1 page)
**Extracted:** 2026-11-27, `pdfimages -png <pdf> assets/images-p2-spec-sheet-2026-11-27/img` (lossless
embedded-image extraction)
**Inventory:** `pdfimages -list` reports **2** images, both on page 1. Two files exist in this folder.
Both were opened and viewed with the image reader.

| File | Page | Size (px) | Colour / bit depth | Effective resolution on page | File size |
|---|---|---|---|---|---|
| `img-000.png` | 1 | 904 x 152 | RGB, 8 bpc | 178 x 174 ppi | 49,106 bytes |
| `img-001.png` | 1 | 1294 x 1292 | RGB, 8 bpc | 894 x 892 ppi | 154,886 bytes |

Quality check by sight: neither file is blank, black or a full-page capture; each is a discrete graphic with
the shape and aspect the page render shows. `image-tools-mcp` was not available to the extracting pass, so
no dominant-colour or region measurement was taken (see *Not run*).

---

## img-000.png — the PARALLAX wordmark

- **What it is:** the company wordmark in the page letterhead: the letters PARALLAX in dark navy, the X drawn
  with a blue diagonal pair of node-ended strokes. No numerals.
- **Content read (viewed):** `PARALLAX`.
- **Illustrates:** nothing technical; it is branding. The contact line under it (web, sales, support, phone)
  is live text on the page, not part of the image.
- **Referenced by:** none. `grep -rlF -e img-000.png -e img-001.png deliverables engineering/document-production`
  returned no file (expected: these are new files).

## img-001.png — the P2 package top-marking illustration

- **What it is:** a top-down drawing of a 100-pin TQFP package, pins on all four sides, black body with grey
  lettering, a filled pin-1 dot at upper left of the body.
- **Content read (viewed):** `P2X8C4M64P` (beside the pin-1 dot), a large `P2`, the PARALLAX logo with a small
  mark to its right, then two lines of template lettering, `AWLYYWW` and `CCCCC`. The spec sheet does not say
  what `AWLYYWW` and `CCCCC` encode, and this catalog does not guess; they are printed as shown.
- **Illustrates:** the top marking of the P2X8C4M64P part; the part-number string is the same one the page
  title carries (the datasheet's Part Number Legend decodes it: 8 cogs, 4 Mbit hub RAM, 64 smart I/O pins,
  `sources/p2-datasheet/p2-datasheet-text.txt:29-31`). The pin count on the drawing was not counted; the
  100-pin figure is the page text's claim (`p2-spec-sheet-text.txt:47`), not something this image was used to
  confirm.
- **Numerals in the image:** `P2X8C4M64P` only (plus the `2` of `P2`). They sit outside the text layer and are
  not part of the numeral inventory in the audit of record.
- **Referenced by:** none (same search as above).

---

## Not run

- `image-tools-mcp` quality gate and OCR (dominant colours, rectangle/line/text-region detection). The
  readings above are by eye from the viewed files; the second witness for the part-number string is the page
  text, which carries the identical `P2X8C4M64P`.
- No image enhancement was needed or done.
