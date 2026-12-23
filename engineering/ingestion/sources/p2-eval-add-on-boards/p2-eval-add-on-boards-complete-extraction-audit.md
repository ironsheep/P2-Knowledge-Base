# P2 Eval Add-on Boards (#64006) — Complete Extraction Audit

**Sources:** `64006-P2-Eval-Add-on-Boards-Product-Guide.pdf` (v2.0, 1/12/2021, 12pp — **authoritative**) +
`64006-ES P2-ES Eval Board Accessory Set Guide-OLD.pdf` (2020 set edition, 13pp — **cross-check**)
**Re-ingested:** 2026-06-22 · **Skill:** `ingest-source` (cross-edition) · **Auth:** 🏆 (Parallax primary)
**Supersedes:** the fabricated Aug-2025 extraction (see "Fabrication rescue" below).

## ⚠️ Fabrication rescue (the reason for this redo)
The prior Aug-2025 extraction **invented the entire board lineup** — LED Array / Switch Array /
Potentiometer / Servo Header / Sensor / Prototyping / Digital I/O / Analog I/O. **None of those appear in
the actual Product Guide.** The real lineup (verified against both editions' PDFs):

| # | Real board | Fabricated claim (removed) |
|---|-----------|----------------------------|
| A | Control | LED Array |
| B | Serial Host | Switch Array |
| C | LED Matrix | Potentiometer |
| D | Digital Video Out | Servo Header |
| E | Mini Prototyping | Sensor |
| F | Serial Device | Prototyping |
| G | Goertzel | Digital I/O |
| H | A/V Breakout | Analog I/O |

The fabrications leaked into published YAML (`hardware/addon-*.yaml`) — routed to the YAML head via
**F-121** (the spurious `addon-digital-io-board` / `addon-servo-header` entries trace directly here).

## Pass-by-pass
| # | Pass | Result |
|---|------|--------|
| 1 | **Content** | ✅ 2025: `pdf2md` / `pdftotext -layout` (clean text layer). 2020: **forced OCR** (`docling --force-ocr` — Quartz export had a corrupt text layer; 2nd case of the ladder refinement). Texts: `p2-eval-add-on-boards-text.txt`, `…-2020-edition-ocr-text.txt`. |
| 2 | **Code** | ✅ none in source (the guide has no Spin2/PASM2 listings — pin tables + Charlieplex lookup only). |
| 3 | **Images** | ✅ 17 figures (`pdfimages` + `image-tools-mcp` quality gate, all pass). Board photos carry silk labels + pin numbers (**corroborate pin maps** — e.g. Control img-004); A/V mic/headphone wiring diagrams + 3 PCB-dimension drawings are fact-bearing. Catalog: `assets/images-p2-eval-add-on-boards-2026-06-22/image-catalog.md`; referenced per board in `boards/`. |
| 4 | **Post-processing** | ✅ per-board pin maps → 8 per-board source docs (`boards/addon-*.md`) + overview/index. |
| 5 | **Validation** | ✅ all 8 board sections + overview captured; pin maps cross-edition-validated. |
| 6 | **Cross-source / conflict** | ✅ see below. |
| 7 | **Registration** | ✅ dashboard, AUTHORITATIVE-SOURCES (🏆 + part-number aliases), DOCUMENT-LINEAGE; F-121 updated. |

## Per-board source documents (the requested structure)
One source doc per discrete board, each with its pin map + specs + cross-edition note:
`boards/addon-control-64006a.md` · `addon-serial-host-64006b.md` · `addon-led-matrix-64006c.md` ·
`addon-digital-video-out-64006d.md` · `addon-mini-prototyping-64006e.md` · `addon-serial-device-64006f.md` ·
`addon-goertzel-64006g.md` · `addon-av-breakout-64006h.md`. Shared facts → `complete-p2-eval-add-on-boards-reference.md`.

## Pass-6 — cross-edition reconciliation (F-121)
- **Both editions agree** on the 8-board lineup and on **every pin map except the Goertzel's** — high
  confidence (v2.0 clean text ∩ older-edition forced OCR). _Corrected 2026-11-10: this line said "every
  pin map"; the older Goertzel map differs at I/O 4–6 (scope probe posts X/Y, a green LED) — see the
  re-read below and F-644._
- **Deltas:** 2020 `#64006-ES` = set-only, for the limited-edition `#64000-ES` Eval Board; 2025 `#64006` =
  individual + set, for the production `#64000` + Edge modules. **Goertzel** changed probe-posts (2020) →
  touch-pads (2025 Rev B). Recorded per board.
- **F-121 action for the YAML head:** replace the fabricated `hardware/addon-*.yaml` board set with the
  8 real boards from `boards/`; the 4 part-number-less orphans (`7_segment_display`, `buttons_board`,
  `switches_and_leds`, `switches_board`) are **not** #64006 boards — remove or re-home.

## Re-read 2026-11-10 — Control section re-extraction and a same-class sweep (F-344; evidence-trust plan Q6)
- **Control (#64006A):** re-extracted. The 2026-06-22 board doc paraphrased *"to allow the I/O pin to be
  driven low while the button is asserted"* as *"so the I/O pin is driven low…"*; it now quotes the guide.
  Read: v2.0 text layer (`:57-86`) and rendered p.2; older edition forced OCR (`:43-59`) and rendered
  pp.2–3; `img-004.png`. **No source states the released-state level** (no pull-down, pull-up or float
  statement; no schematic). Prior capture → `archive/` (git-ignored) + git history.
- **Sweep of the other seven board docs** (every statement against both texts; findings hand-checked
  at the cited lines before acting): Serial Host, LED Matrix, Mini Prototyping clean. Fixed in place:
  Digital Video Out (an added "TMDS clock + 3 data lanes as differential pairs" the guide never says;
  the ACC 5V pad paragraph is v2.0-only), Serial Device (Rev B 5V note merged as "the Serial boards" →
  now both placements recorded; **E-033**, **G-031**), Goertzel (I/O 4–6 differ across editions →
  served YAML **F-644**). One reported finding rejected: the A/V board's 3.2×1.3 in is what the v2.0
  dimension drawing (`img-015.png`) shows; the older edition's text says large modules are
  *"3.2" x 1.2""* (`…-2020-edition-ocr-text.txt:36`) — an edition difference, recorded here only.
- **Digit-density gate** (`audit-extraction-digit-density.py` on this folder, 2026-11-10): CLEAN — v2.0
  text 70.9%, older-edition OCR 66.2% of substantive lines carry a digit (floor 20%). The tool detects
  total numeral loss only, never partial, and is not a completeness certificate.
- **Unexplained, recorded for planning (not chased):** this folder labels the editions "2020" and
  "2025". The v2.0 guide's own footer and PDF creation date are **1/12/2021**; "2025" matches only the
  file's mtime. The older PDF was exported 2020-08-19, but its page footers read as v1.x with **2019**
  dates at the resolution checked (cover v1.0, pp.2–3 v1.1 11/07/2019 — not confirmed at full
  resolution). The labels recur in this folder, in E-006, and in `hardware/addon-goertzel-touch.yaml`
  ("the 2020 #64006-ES edition"). Re-labelling waits on a full-resolution footer read.

## Third source, 2026-12-22 — the Accessory Set schematic (Rev A), Control sheet read
- **File:** `P2 EVAL AccessorySet Rev A Schematic 20190125 - [64006A-ES P2X8C4M64P Propeller 2].pdf` (local; PDFs are
  git-ignored; SHA-256 `b0734cf4aba8542a00c1509bfbb05176d9b639b0446cb170a7f77abdaec5be1d`). Parallax Inc., title block
  "Parallax P2X8C4M64P-ES Accessory Set", part 64006-ES, Revision A, "ENGINEERING SAMPLE / PRE-PRODUCTION EVALUATION",
  last update 18 Dec 2018 (MM). 8 sheets: Digital Video Output, Serial Host, Serial Device, A/V, Goertzel, Control, LED
  Matrix, ProtoMini.
- **Read: sheet 6, Control, only** (rendered page; the text layer holds the title block alone). LEDs: IO+0..IO+3, each
  through one 470R element of RN601, a blue LED, then ground. Buttons: IO+4..IO+7, each through one 470R element of RN602
  to one side of a 6 mm tactile switch (S601..S604) whose other side is VIO_3V3. No pull-down, pull-up or other part is
  on a button pin: **a released button leaves the pin undriven.** This answers what the 2026-11-10 re-read above could not
  (F-645).
- **Scope:** the Rev A engineering-sample set. The guide's text and pin map for the Control board are the same in both
  editions; no schematic of the individually sold #64006A is held.
- **Not read:** the other seven sheets.

## Completeness: **98%** — gates
**C** ✅ (both editions) · **K** — n/a · **I** ✅ (17 figures cataloged + per-board) · **A** ✅ · **X** ✅ (cross-edition).
Effectively complete for this source; remaining work is downstream (F-121 YAML rebuild by the YAML head).
