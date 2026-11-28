# P2 Hardware Manual — Complete Extraction Audit (audit of record)

**Source:** *Propeller 2 (P2X8C4M64P) Hardware Manual*, Parallax Inc., **2022/11/01**
**Ingestion:** DOCX-primary, 7-pass `ingest-source`, **2026-08-24**
**Supersedes:** the 2025-08-15 audit of the same name (prior text preserved in git and in
`.backups/`). It is replaced rather than amended because its headline numbers were not
measurements of anything in this repository — see *§0 What the prior audit claimed*.
**Re-extracted 2026-11-27 (superscript marking):** the pass-1 artifacts named in §2 are superseded
by `p2-hardware-manual-text-2026-11-27.txt` and `complete-tables-reference-2026-11-27.md` — see
*§7* and `SUPERSEDED-BY-2026-11-27-REEXTRACTION.md`.

---

## 0. What the prior audit claimed, and why it is replaced

The 2025-08-15 audit reported **"Extraction Complete ✅ 100%"**, **"Tables Preserved ✅ 100%"** and
**"Overall Extraction Health: 100%"**, and the dashboard row read **~65%**.

**No extracted text existed in the repository.** The source folder held four markdown
*analysis summaries* (6–7 KB each) describing what the document contains. There was no raw text
artifact, no table extract, no code catalog, and no image catalog — nothing a later task could read
a number out of. The three figures the prior audit quoted (3,026 paragraphs / 53 tables /
2,144 sections) came from a 2025 extraction run whose **output was never committed**.

This is the failure mode the sprint exists to catch, in its second form: not a mangled extraction
(F-250), but a **status line with no artifact underneath it**. Both read identically from the
dashboard.

*One prior number is confirmed:* **53 tables**. The other two are not reproducible from anything
here and are not carried forward.

---

## 1. Which DOCX is canonical — determined, not assumed

Two files bear the same name and edition, and the ingestion dashboard's scheduled-work row called
the second "an older export … reconcile which is canonical at ingestion."

| | `sources/p2-hardware-manual/` | `external-inputs/p2/` |
|---|---|---|
| bytes | **6,751,607** | **6,697,923** |
| md5 | `00ff14d35b3cfad2f0bf7bba1573d2ee` | `0773c0e31c3f04f3485cf6a0b638083d` |
| zip entry timestamps | 2026-06-22 | 2025-08-14 |

**Verdict: they are the SAME EDITION exported twice. The content is identical.**

Evidence — every one of these was measured, not inferred:

| Test | Result |
|---|---|
| Full document text, whitespace-exact, including the TOC/`w:sdt` content | **byte-identical**: 148,053 chars, **0 diff lines** |
| Digits in that text | **5,209 in both** |
| `w:p` / `w:tbl` / `w:tr` / `w:tc` / drawings | **3,198 / 53 / 280 / 907 / 37 — identical** |
| Embedded media | **39 files in both; the md5 SETS are identical** — only the `imageNN` numbering differs |
| Tracked changes (`w:ins` / `w:del`) | **10 / 3 in both**, same authors, same ids, same timestamps (latest: Bill Gertz, 2024-12-30) |
| Printed footer date | `2022/11/01` in both |

The 53,684-byte size difference is **export mechanics only**: the `sources/` copy carries
`w:embedTrueTypeFonts` plus 458 `w:bCs` / 68 `w:iCs` complex-script attributes the other lacks, and
the two embed different font subsets. No content bit differs.

**Canonical: `engineering/ingestion/sources/p2-hardware-manual/Propeller 2 Hardware Manual - 20221101.docx`** —
it is the copy in the canonical source folder and the later export. Because the content is identical
the choice carries no fidelity consequence, which is itself the finding.

**Two corrections to the record follow, and both are the "status line is not evidence" failure:**

1. The dashboard's *"`external-inputs/p2/` holds an older export"* is **wrong as stated**. It is an
   *earlier export* (2025-08-14) of the **same** content, not an older edition. Nothing was gained
   by preferring one, and nothing would have been lost by preferring the other.
2. The tasking recorded the `external-inputs/p2/` copy as **6,993,299 bytes**. It is
   **6,697,923**. 6,993,299 is the size of `Parallax Spin2 Documentation v51.docx`, which sits in
   the same directory. A sighting was transposed between neighbouring rows.

---

## 2. Pass 1 — content

| Metric | Value |
|---|---|
| Artifact | `p2-hardware-manual-text.txt` (159,098 chars, 1,908 lines) |
| Tables | **53** — 49 top-level + **4 nested inside another table's cell** |
| Table artifact | `complete-tables-reference.md` (all 53, rendered as markdown) |
| Paragraphs walked | **3,198 of 3,198** |
| Headings | 12 H1 · 38 H2 · 70 H3 · 17 H4 · 4 H6 |
| Figure references in text | 37 |

**Losslessness is proven, not asserted.** Every paragraph's text was re-extracted from
`word/document.xml` independently and searched for verbatim in the output:
**2,659 paragraph segments checked, 0 missing.** The table artifact was checked the same way
against table-cell content only: **1,670 cell segments, 0 missing.**

**The four nested tables are why that check earns its place.** A straightforward DOCX walk emits
tables at body level and renders a cell's contents as text, which silently drops a table nested
*inside a cell*. The first extraction here did exactly that, and the containment check caught it as
21 missing segments. What was being dropped was **the pin drive-strength ladder**
(`000 Fast · 001 1.5 kΩ · 010 15 kΩ · 011 150 kΩ · 100 1 mA · 101 100 µA · 110 10 µA · 111 Float`)
and the pin-mode legend — the single most sprint-relevant table in the document. The extractor was
fixed to emit nested tables inline; the check now reports 0.

### Digit-density gate (`ingest-source` §2a) — MANDATORY, run, and passed

```
python3 engineering/tools/validation/audit-extraction-digit-density.py \
        engineering/ingestion/sources/p2-hardware-manual
```

| Artifact | Substantive lines | Lines with a digit | Density |
|---|---:|---:|---:|
| `p2-hardware-manual-text.txt` | 1,402 | 1,060 | **75.6%** |
| `complete-tables-reference.md` | 363 | 258 | **71.1%** |

**Exit 0**, floor 20%. **Carrying the tool's own caveat, unparaphrased:** *"NOT a completeness
certificate — this catches TOTAL numeral loss only, never partial."* It is a smoke alarm. It says
the numbers are not all gone; it does not say they are all right, and it says nothing about any
other source.

For scale: the corpus sweep that established the floor measured `p2-hardware-manual` at **29%** —
that figure was taken on the thin 2025 summary artifacts, which is the only text that existed.

### Completeness check — the document's own table of contents

The manual carries a 117-entry TOC. Every entry was matched against the extracted heading set:
**117 of 117 present. 0 unmatched.** This is a real check on section coverage because the TOC is
the document's own claim about what it contains.

---

## 3. Pass 2 — code examples

Catalog: `assets/code-20260824/CODE-EXTRACTION.md`. Compiler: **`pnut-ts v1.55.3`**.

**This document contains no complete programs** — its code is inline illustrative fragments. Code is
marked out by **font, not by style name**: the `Title` paragraph style resolves to
`Roboto Mono Medium` in `word/styles.xml`, and reading style names alone misses ~128 code
paragraphs. Because monospace is also used for whole prose paragraphs here, each monospace line was
then classified against the 358-mnemonic PASM2 set.

| Class | Blocks | Disposition |
|---|---:|---|
| `code` — compiles in the harness | **24** | staged as `blkNNN.spin2` |
| `code` — does not compile | **2** | source errata → `KNOWLEDGE-GAPS.md` G-016, G-017 |
| `illustrative-fragment` | 1 | deliberately incomplete (bare `WRPIN`) |
| `syntax-notation` | 14 | `D/#,S/#` / `{WC}` templates — not code |
| `bitfield-template` | 1 | binary literal with letter placeholders |
| `prose-in-monospace` | 9 | dropped per §2 "validate, then filter" |
| **Total monospace blocks** | **51** | |

**24 of 24 staged fragments compile from their committed location** (re-verified after staging, not
inherited from the run that produced them).

**`pnut-ts -d`:** the `-d` path is wired but **was never exercised — no fragment in this document
contains `debug()`.** Recorded as a fact about the source, not as a step performed.

**Both non-compiling blocks were confirmed verbatim in `word/document.xml` before being called
errata**, and neither appears anywhere in `deliverables/ai/P2/`:

- `COGATN #00001100` — decimal 1,100, outside the 0..511 immediate range; the comment
  ("cogs 2 and 3") requires `%00001100`. A `%` is missing.
- `ROLBYTE y,x` ×4 — a 2-operand form that does not exist; only `ROLBYTE D,{#}S,#N` and the
  `ALTGB`-alias `ROLBYTE D` do. Intended form `ROLBYTE y,x,#0`.

**A note on method, because it nearly produced two false findings.** The first validation run
reported 20 failures. Most were defects in the harness, not the document: undefined-symbol
collection missed mixed-case operands; `#adcpin` was being eaten by a hex-literal regex (`adc` are
hex digits); `X` and `x` were declared twice because PASM2 symbols are case-insensitive; and a
block carrying its own `DAT ORG` was double-wrapped. **A compiler's FAIL is a claim about the
harness as much as about the source.** Only after those were fixed did the residue — 2 real errata
— stand up.

---

## 4. Pass 3 — images / visual catalog

Catalog: `assets/images-p2-hardware-manual-20260824/image-catalog.md`.
**This catalog did not exist before this run** — the dashboard row read `no images` and the source
had no `assets/` tree at all.

| | Count |
|---|---:|
| `word/media/*` in the DOCX | **39** |
| Placed as body figures, in document order (`fig-01`..`fig-37`) | **37** |
| Page-header branding (referenced only from `header1.xml.rels`) | 2 |

Figures are numbered in **reading order** by walking `word/document.xml` and resolving each
`a:blip/@r:embed` through the relationship map — deliberately not by the DOCX's internal `imageNN`
numbering, which §1 shows is arbitrary and differs between exports of the same document.

**The quality gate had to be re-derived for this source, and that is a methodology finding.**
The standing gate treats a `#000000`-dominant reading as the signature of a failed extraction.
**34 of the 37 figures are RGBA PNGs with a transparent background**, and `image_dominant_colors`
reports transparent pixels as black: `fig-34` reads `#000000` at **91.4%** while being a clean line
drawing. Applied naively the gate would have condemned the whole set. The gate was run instead as
PNG colour-type from the file header + dimensions + **rendering the image and looking at it**.
**No figure is a black frame or a full-page mis-capture.**

**OCR splits sharply, and the split decides what may be cited.** Prose labels read at 0.90–0.97
confidence — all 24 schematic titles are trustworthy. **Binary literals do not**: leading `0` reads
as `8`/`4`, trailing `0` as `@` (`%00110`→`%80110`, `%01000`→`%8100@`). The raw OCR strings are
recorded verbatim and flagged OCR-RISK in the catalog; **the authoritative M[12:0] patterns are
Table 18 of the text extract, never the OCR.**

**What the figures carry that exists nowhere else in the document:**

- **`fig-10`..`fig-33` (24 figures)** — the *Equivalent Schematics for Each Unique I/O Pin
  Configuration* section **has no body text at all**; it is entirely figures. Each repeats the
  H/L→DRIVE legend, and `fig-10` shows the DRIVE block wired **`H2 H1 H0` ← `M5 M4 M3`** and
  **`L2 L1 L0` ← `M2 M1 M0`**, with `M6`/`M7` as the OUT/IN invert bits. That independently places
  the drive field at **M[5:3] and M[2:0]** and agrees with Table 18's `CIOHHHLLL` layout.
- **`fig-34`..`fig-36`** — the three I/O pin timing diagrams, clock-numbered `0..6`.
  **None carries a nanosecond value.** Directly load-bearing for F-329.
- **`fig-01`** — TQFP-100 pinout. Rotated pin labels return OCR noise; **pin order is not
  recovered** and is logged as image-enhancement debt.

---

## 5. Passes 4–6 — cross-source corroboration and conflicts

The sprint plan §8 names this source as the **cross-check partner** for the datasheet's electrical
tables. Corroborated against `p2-datasheet` (`p2-datasheet-narrative.txt`, DC Characteristics p.47 /
AC Characteristics p.48):

| Fact | Hardware Manual | Datasheet | Verdict |
|---|---|---|---|
| Nominal system clock | `180 MHz @ 105 ℃` | *"Nominal PLL frequency … is 180 MHz at up to 105 °C"* | **exact agreement** |
| Core / I/O supply | `1.8 V Core, 3.3 V I/O`; `VDD 1.8`, `Vxxyy 3.3` | `Vdd` 1.7/1.8/1.9 V; `Vxxyy` 3.15/3.3/3.45 V | **agree** (manual states typ; datasheet adds min/max) |
| Max current per I/O | `+/- 30mA` | `Vol`/`Voh` characterised at sinking/sourcing 1 mA, 10 mA, **30 mA** | **agree** |
| Internal oscillators | `~24 MHz or ~20 kHz` | RCFAST typ 24 MHz; RCSLOW typ 20 kHz | **agree** |
| XI/XO capacitance | `%10 … 15pF per pin`, `%11 … 30pF per pin` | Mode 2 (Crystal ≥16 MHz) 15 pF; Mode 3 (Crystal <16 MHz) 30 pF | **agree — plus a vocabulary key** (see below) |
| External clock limits | crystal `10 - 20 MHz`; oscillator `0 to 180 MHz (nominal)` | Crystal 1–50 MHz; direct drive DC–200 MHz; PLL 3.33–320 MHz | **different framings** → gap **G-018** |
| I/O pin timing | **clock cycles only** (3 / 3 / 2) | **absent** — the AC table has only `Freq` and `Cin` | **neither source states ns** → **F-329** |

**A vocabulary key, not a disagreement.** The manual labels the crystal capacitance modes `%10` and
`%11`; the datasheet calls the same things "Mode 2" and "Mode 3". The values match once the
naming is aligned — the same shape as the microSD `DI/DO ≡ MOSI/MISO` resolution on «#306». It is
recorded here so a later reader does not file it as a conflict.

**Internal corroboration worth recording:** Table 18 gives DAC output impedances
`990 Ω, 3.3 V / 600 Ω, 2.0 V / 123.75 Ω, 3.3 V / 75 Ω, 2.0 V`, and the reserved-word table in the
same document lists `P_DAC_990R_3V`, `P_DAC_600R_2V`, **`P_DAC_124R_3V`**, `P_DAC_75R_2V`. So
**123.75 Ω is the precise value and `124R` is the rounded symbol name** — two independent places in
one document, which settles a naming question without needing a second source.

**This ingestion repairs several of the datasheet's structurally-lost tables.** Of the ten in
`sources/p2-datasheet/identified-broken-tables.md`, this DOCX carries clean, structured equivalents
for **#2 Pin Descriptions** (Table 4), **#3 Smart Pin Mode Configuration** — the one the datasheet
extract reduced to the bare fragment `OUT / CIOHHHLLL / DIR` (Table 18 + nested Tables 19–22),
**#6 I/O Pin Equivalent Circuit** (the 24 figures), and **#8 Clock Mode Settings**
(`HUBSET ##%0000_000E_DDDD_DDMM_MMMM_MMMM_PPPP_CCSS` + its field tables). This is the DOCX-carries-
table-structure win the re-ingestion was queued for, and it is what converts «#297» from an
extraction fight into a corroboration.

**Routed out of this run:**

- **`P2KB-CORRECTION-FINDINGS.md` F-329** (`CONFIRMED`) — three blocks of
  `architecture/io_pin_timing.yaml` that F-327's location line does not cover, carrying two further
  copies of the fabricated mA drive ladder and ~20 ns quantities neither extraction path supports,
  plus a datasheet page citation (`pages 76-78`) that cannot exist in a **50-page** document
  (`pdfinfo`). The finding also records what must **survive** the purge:
  `instruction_to_pin_timing:` is exactly corroborated here and needs a citation, not deletion.
- **`KNOWLEDGE-GAPS.md` G-016, G-017** — the two source errata (§3), upstream-report items with
  nothing to fix in our tree.
- **`KNOWLEDGE-GAPS.md` G-018** — the external-clock framing difference.

**Prior gaps answered:** none. G-001..G-015 are Smart-Pins-detail and add-on-board questions this
document does not address; it is a hardware overview, not a smart-pin reference.

---

## 6. Completeness

**Assessed: 95%.** Stated as a measurement with its basis, and deliberately not 100%:

| Pass | State | Basis |
|---|---|---|
| 1 Content | ✅ | 3,198/3,198 paragraphs; 53/53 tables; 0 missing segments on two independent containment checks; 117/117 TOC entries; digit gate exit 0 at 75.6% |
| 2 Code | ✅ | 51 blocks classified; 24/24 compile; 2 errata identified and confirmed against the raw XML |
| 3 Images | ✅ | 39/39 media accounted for; 37 figures catalogued with OCR + quality gate |
| 4 Post-processing | ✅ | cross-source corroboration matrix (§5); datasheet broken-table repair map |
| 5 Validation | ✅ | this document |
| 6 Cross-source | ✅ | F-329 + G-016/017/018 routed |
| 7 Registration | ✅ | dashboard, `AUTHORITATIVE-SOURCES`, `DOCUMENT-LINEAGE` |

**The residual 5%, named rather than rounded away:**

- **`fig-01`'s pin map is not machine-readable.** Rotated labels defeat OCR; the TQFP-100 pin
  *order* exists only as pixels. Anyone needing it must read the image.
- **Mode-bit prefixes on `fig-21`..`fig-33`** were not read reliably; Table 18 carries them, so this
  is debt only against the figures being self-describing.
- **Five figures** (`fig-03`, `fig-05`..`fig-08`) are flow/animation art that was not OCR'd; the
  body text describes them.

**No section of this document was unrecoverable. No extraction path was exhausted without success,
so nothing here escalates under `SOURCE-REPAIR-ORDER.md` §4.**

**What this audit does NOT certify.** That every number in the document is correct, or that the KB
agrees with it. The digit gate catches total numeral loss only; the corroboration in §5 covers the
facts actually checked, not the document as a whole. Coverage of names is not coverage of meaning.

---

## 7. 2026-11-27 — re-extraction with superscript runs marked

**Why.** The 2026-08-24 captures join every superscript run onto the text before it. Recorded
first for Table 25 as F-332 (`CONFIRMED`, `engineering/operations/P2KB-CORRECTION-FINDINGS.md:1198`).
The run below measures the whole class in this document: **49 superscript runs** in 44 tokens
(adjacent runs form one), every one a footnote or table-note mark (`1`, `2` or `3`; seven tokens
end in a superscript space); none is an exponent.

**New artifacts** (beside the old ones, which are not edited; mapping and line-number rules in
`SUPERSEDED-BY-2026-11-27-REEXTRACTION.md`):

| New file | Mode | Mirrors |
|---|---|---|
| `p2-hardware-manual-text-2026-11-27.txt` | `--text-out`, 1,908 lines | `p2-hardware-manual-text.txt` (1,907 lines) |
| `complete-tables-reference-2026-11-27.md` | `--tables-out`, 506 lines, 53 tables | `complete-tables-reference.md` (496 lines) |

```
python3 engineering/tools/extraction/docx_walk.py \
    "engineering/ingestion/sources/p2-hardware-manual/Propeller 2 Hardware Manual - 20221101.docx" \
    --mark-superscript \
    --text-out engineering/ingestion/sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt \
    --tables-out engineering/ingestion/sources/p2-hardware-manual/complete-tables-reference-2026-11-27.md
```

The tables file carries one block written by hand: the reading of Table 25 (`:317-324`),
reconciliation R1/R2 of `sources/p2-datasheet/complete-tables-reference.md:49-50`, with the
table's own footnote 1 (*"OUT signal overridden"*, new text `:1061`) as the reading.

### 7.1 The fusion audit — `engineering/tools/validation/audit-docx-superscript-fusion.py`

**Method.** It parses `word/document.xml` itself (it does not import the walker). A superscript
run is a `w:r` whose own `w:rPr` sets `w:vertAlign w:val="superscript"`; adjacent ones form one
token. For each token it takes up to 14 characters of the token's own paragraph on each side and
looks for that window in the captures, whitespace collapsed, as `^{…}` (marked) and as bare text
(fused); a window that reaches its paragraph's edge must meet a non-alphanumeric character there.

| Captures | `w:r` | superscript runs | marked | fused occurrences | exit |
|---|---:|---:|---:|---:|---:|
| old text + old tables (the control) | 5,637 | 49 | **0 of 49** | 77 | **1** |
| old text alone | 5,637 | 49 | 0 of 49 | 44, one per token | 1 |
| new text + new tables | 5,637 | 49 | **49 of 49** | **0** | **0** |
| new text alone | 5,637 | 49 | 49 of 49 | 0 | 0 |
| new text + old tables (mixed control) | 5,637 | 49 | 49 of 49 | 33, all in the old tables file | 1 |

**The control's list contains every known instance:** `P611 | P601 | P591` (old text `:272`,
old tables `:63`); `INA1`, `INB2` (`:368`, tables `:99`); `Pin Output1`, `OE2` (`:831`, tables
`:192`); `ADC, Pin 1x 3` ×4 (`:834`, tables `:195`); and F-332's ten values `001001` `001011`
`001101` `001111` `010001` `010011` `010101` `110111` `111001` `111101` (old text `:1030-1036`,
`:1053`, `:1054`, `:1056`; old tables `:287-293`, `:310`, `:311`, `:313`). Beyond those it lists
`⇧2` ×2 (Table 5, `:277-278`), Table 5's footnotes (`:281-282`), `PC Increment 1` and its note
(`:324`, `:330`), Table 9's notes (`:371-372`), `20 MHz+1` and its note (`:595`, `:598`), Table 18's
three in-table notes (`:836`), `Live 1` / `Clocked 2` (`:849`) and their notes (`:876`, `:878`),
Table 25's note (`:1060`), `Post-diff ENOB1` ×2 (`:1278`) and its note (`:1297`), and
`($3D)1` (`:1600`) with its note (`:1603`).

### 7.2 The walker — `engineering/tools/extraction/docx_walk.py`

New: `--digest`, `--mark-superscript`, `--text-out`, `--md-out`, `--tables-out`. The capture modes
read the XML through `walk_full()`; `walk()` gained only a `mark_superscript` argument, off by
default. **The `walk()` items are unchanged with the new flags off**, by digest (`--digest`, a
sha256 over the `repr` of each item). The "before" column was taken with `--digest` as the only
change to the file; the "after" column with every new flag present in the code and off on the
command line.

| DOCX | before | after (flags off) | equal |
|---|---|---|---|
| `p2-hardware-manual/Propeller 2 Hardware Manual - 20221101.docx` | `ad83a745…b1cf6565` | `ad83a745…b1cf6565` | yes |
| `pasm2-manual/Propeller 2 Assembly Language (PASM2) Manual - 20221101.docx` | `b5bdff2d…15f4cadf` | `b5bdff2d…15f4cadf` | yes |
| `silicon-doc/Parallax Propeller 2 Documentation v35 - Rev B_C Silicon.docx` | `21c00bf9…c44b6278` | `21c00bf9…c44b6278` | yes |
| `spin2-v55/Parallax Spin2 Documentation v55.docx` | `098e425a…a66192f3` | `098e425a…a66192f3` | yes |
| Hardware Manual with `--mark-superscript` (control) | — | `5ba28c35…6303ad2f` | **differs**, as it must |

Full digests: Hardware Manual `ad83a74501cf1a9d7c3ceaf0af7bd00be6e0abce6cfe38c9beda7d55b1cf6565`;
PASM2 Manual `b5bdff2d74de69f53a39b09c6de9a023fa8dc9e47c8a6352e27497ee15f4cadf`; Silicon Doc
`21c00bf993e5a15795db64c2d776eee2a9901856f9e3b4e1ddb690c2e44b6278`; Spin2 v55
`098e425ae94bc781ad18a5e1040ef26c0f2616a218382c1f7f5eea4ba66192f3`; Hardware Manual marked
`5ba28c35854e61567dd7999727a5f90e3f99df1d820bac04495dfe136303ad2f`.

**The two capture forms reproduce the old captures exactly.** Rendered with `--mark-superscript`
off, `--text-out` differs from `p2-hardware-manual-text.txt` by its one header line only, and
`--tables-out` differs from `complete-tables-reference.md` by its title line only (`diff`, 0 other
lines). The form rules this fixed, all read from the old files: a styled paragraph is
`### [Style] text` with its text right-stripped; a cell's non-blank lines (paragraphs, and lines
broken inside one) are joined ` / ` and the joined cell is stripped at its ends only, so aligned
spacing inside it is kept; a merged cell is padded with empty cells to its span.

### 7.3 Second witness — footnote heuristics over the old capture

A single-use script (session scratchpad, not kept) applied three tests to the old captures,
blind to the DOCX formatting: **A** a pure-digit value one digit wider than its column's usual
width; **B** a pin above P63; **C** a token whose trailing digit, or a cell whose last word, is a
footnote number printed below (or inside) its table. **38 candidates in the old text, 3 in the
old tables file; nothing beyond the fusion audit's list.** The candidates not in that list are
genuine values, read at the DOCX (no superscript run there): Table 10's `%PPPP` values `10`..`15`
(old text `:575`, decimal 0..15 of a 4-bit field) and the filter names `SINC2` / `SINC3`
(`:1277`). Six-digit values that really are six digits are untouched, e.g. Table 38's
`Code (6-bit) Binary` row `111110` … `100011` (old tables `:415`) and Table 18's `100000_OHHHLLL`,
6 + 7 characters of the 13-bit `M[12:0]` field (old tables `:194`).

### 7.4 Parity and the digit-density gate

**Parity.** Each whole `^{…}` token was removed from the new file (Python `re.sub(r'\^\{[^}]*\}', '', text)`)
and the old file diffed against the result.

| Pair | old-only lines | new-only lines | every difference is |
|---|---:|---:|---|
| `p2-hardware-manual-text.txt` → `-2026-11-27.txt` | 33 | 34 | a fused superscript digit present only in the old file (each one in §7.1's list), plus the one header line |
| `complete-tables-reference.md` → `-2026-11-27.md` | 23 | 33 | the same, plus the title line, one header line and the 9-line Table 25 reading |

No other line differs: the re-extraction changed nothing but the 49 marks.

**The old walker's `walk()` items, recomputed independently.** The committed walker (`git show
HEAD:engineering/tools/extraction/docx_walk.py`, before this change) was imported from a scratch
copy and the same sha256 taken over its `walk()` items on all four DOCX; each equals the "after"
column of §7.2.

**Digit density.** `audit-extraction-digit-density.py --all`: `CLEAN 70 artifact(s)`, up from 68 by
exactly the two new files (new text 75.6 %, new tables 71.2 %). The tool's artifact test now
ignores a trailing `-YYYY-MM-DD` run date before the extension; before that it did not collect
re-extractions named `<old-stem>-<run date>.<ext>`, and the count stayed at 68.

### 7.5 Gap ledger and errata, this source

- **Moved OPEN→ANSWERED:** none. The re-extraction changes only how the 49 marks are written; it
  adds no text.
- **Re-tested and left open:** G-002 (`PARTIAL`, `KNOWLEDGE-GAPS.md:30`) — its cited lines (old
  `:1080`, `:1084`, `:1091`, `:1094`) carry no superscript; the only ENOB mark in the document is
  the ADC table's (`Post-diff ENOB^{1}`, note *"ENOB = Effective…"*, new text `:1279`, `:1298`),
  not a DAC-dither figure. G-029 (`STILL-UNKNOWN`, `:57`) — old `:379` and `:383-388` carry no
  superscript; the nearest marks are Table 9's debug-interrupt notes, not a Lookup RAM mechanism.
- **Re-tested, status unaffected, locator re-anchored:** G-026 (`ANSWERED`, `:54`) and E-014
  (`CONFIRMED`, `SOURCE-ERRATA.md:514`) cite the boot table at old `:272-274`, whose header row is
  a fused line; both entries already name the columns `P61 / P60 / P59`; new text `:273-275`.
  E-029 (`CONFIRMED`, `SOURCE-ERRATA.md:877`) cites old `:276` and `:1595`, neither fused; new
  `:277` and `:1596`.
- **New errata or gaps:** none. Each of the 49 marks reads as a footnote of its own table or
  paragraph.

### 7.6 Fused values elsewhere

Each fused string in §7.1's list was searched (`grep -rF`; the ten Table 25 values also as words,
`grep -rwE`) over this folder, over `sources/pasm2-manual/` and over the served KB
`deliverables/ai/P2/` (a comparison, no edit). Strings: `P611`, `P601`, `P591`, `⇧2`, `INA1`,
`INB2`, `PC Increment 1`, `20 MHz+1`, `Pin Output1`, `| OE2 |` (and `OE2` as a word),
`ADC, Pin 1x 3`, `Live 1 / Clocked 2`, `Post-diff ENOB1`, `($3D)1`, each Table 25 value with its
mode name (`001001 | pulse` … `111101 | async`) and the leading number of each note (`1 OUT signal
ov`, `1 ENOB = Effect`, `1 The equal sig`, `1 Development b`, `2 Built into mi`, `1 PC is the Pro`,
`1 Also debug int`, `2 Also debug int`, `1 Designed to r`, `1 OUT means outp`, `2 OE is digital`,
`3 if OUT bit = 1`, `1 used for feedb`, `2 signal updates`).

- **This folder:** only the two 2026-08-24 captures carry them; this audit and the SUPERSEDED-BY
  note quote them to name the defect. `hardware-manual-2022-extraction.md`, the two
  `hardware-manual-audit-*.md` files and `assets/` carry none.
- **Served KB:** no hit. The one near-hit is `%010001` in
  `language/spin2/patterns/implementation/spin2_cog_management.yaml:21`, a COGINIT mode value, as
  F-332 records. A control in the same command form finds the correct forms `%00100` and `P61` in
  10 served files under `architecture/` (among them
  `smart-pins/smart-pin-00100-pulse-cycle-output.yaml` and `boot-rom/boot-pattern-selection.yaml`).

**What this section does not certify.** That nothing else in the old captures is wrong. The
fusion audit and the heuristics cover superscript runs and values that look like fused
footnotes; the form check covers the form, not each value.

---

## 8. 2026-11-27 — the three residual figure groups, read by eye and by tool (first pass)

The §6 residual named three groups: `fig-01` (rotated pin labels), `fig-21`..`fig-33` (mode-bit
prefixes) and `fig-03`, `fig-05`..`fig-08` (flow art). The folder listing holds `fig-01`..`fig-37`
(`fig-08` is a GIF); the groups are 1 + 13 + 5 = **19 figures**. Each figure was viewed with the
image reader at the DOCX-native size, and run through whole-image `tesseract --psm 11`
(outputs kept in the session scratchpad, not versioned). **Status of this section: closed in a
second pass.** The crop, rotate, upscale and GIF-split operations of the second pass, with their
results, are in 8.4; the final status of every figure is in 8.2 and the count in 8.4.

### 8.1 What the whole-image OCR returned

- `fig-21`..`fig-33`: the title word strings read cleanly (*Schmitt with Adjacent-Pin Feedback,
  Clocked*, *Level Comparator with Separate Feedback* …). **The binary prefix is wrong in 7 of 13**
  (`fig-22` `%0110@`, `fig-24` `%0111@`, `fig-26` `%10@`, `fig-28` `%41100@`, `fig-30` `%1101@`,
  `fig-31` `%411011`, `fig-32` `%111M@`; the other six came out right); the previously catalogued
  failure (leading `0`→`8`/`4`, trailing `0`→`@`) reproduces. **OCR output is therefore never the
  reading of a prefix**; every prefix below is read off the image and set against Table 18.
- `fig-01`: noise on both rotated sides (`ite}`, `Qo)`, `isp)` …); on the two upright sides the
  tesseract text carries `TEST`, `VDD`, `P47`, `V4447`, `V4043`, `V3639`, `V3235`, `V0003`, `V0407`,
  `V0811` and misses most of the rest.
- `fig-03`: partial (`$1F0`..`$1FD`, `Register RAM`, `Lookup RAM`, `(512 x 32 bit)`, `$000`,
  `$200`, `$3FF`); `fig-05`, `fig-06`, `fig-07`: fragments only; `fig-08`: the title, subtitle,
  `System Clock: 0`, `Address LSBs`, `Hub RAMs`, `16K x 32 each`.

### 8.2 The figure lines (19)

Witness lines are `file:line` in `sources/p2-hardware-manual/` unless a path is given: **T** =
`complete-tables-reference-2026-11-27.md`, **X** = `p2-hardware-manual-text-2026-11-27.txt`.
The 13 mode figures: each title's 13-bit prefix is the Table 18 mode field (4 bits, T:194-197) plus
the `C` bit (T:211: `0` live, `1` clocked), and the figure's `M6`/`M7` XOR inputs and `M5..M0`
drive inputs agree with `CIOHHHLLL` (`C`=M8, `I`=M7, `O`=M6, `HHH`=M5..M3, `LLL`=M2..M0; T:193,
T:213-217).

| Figure | Reading (from the image) | Status | Second witness |
|---|---|---|---|
| `fig-21` | `%01011MMMMMMMM` Schmitt with Adjacent-Pin Feedback, Clocked | READ | T:194 mode `0101` (Adj Schmitt, Input) + `C`=1 (T:211) |
| `fig-22` | `%01100MMMMMMMM` Comparator | READ | T:194 mode `0110` (Pin > Adj, OUT) + `C`=0 |
| `fig-23` | `%01101MMMMMMMM` Comparator, Clocked | READ | T:194 mode `0110` + `C`=1 |
| `fig-24` | `%01110MMMMMMMM` Comparator with Feedback | READ | T:194 mode `0111` (Pin > Adj, Input) + `C`=0 |
| `fig-25` | `%01111MMMMMMMM` Comparator with Feedback, Clocked | READ | T:194 mode `0111` + `C`=1 |
| `fig-26` | `%100MMMMMMMMMM` ADC with Optional Drive; `SSS` = M9..M7 legend `000 GND, 001 VIO, 010 Float, 011 1x, 100 3.2x, 101 10x, 110 32x, 111 100x` | READ for the prefix and bit roles; **legend wording differs from Table 18** (see 8.3) | T:195 `100SSS_OHHHLLL`, ADC mode `000`..`111` |
| `fig-27` | `%101MMMMMMMMMM` DAC with Optional ADC; `ZZ` = M9..M8: `00` 990 ohm 3.3V, `01` 600 ohm 2.0V, `10` 124 ohm 3.3V, `11` 75 ohm 2.0V; D7..D0 = M7..M0 | READ | T:196 `101ZZ_DDDDDDDD`: 990 Ω 3.3 V, 600 Ω 2.0 V, 123.75 Ω 3.3 V, 75 Ω 2.0 V (the figure rounds 123.75 to 124) |
| `fig-28` | `%11000MMMMMMMM` Level Comparator with 1.5k Output | READ | T:197 mode `1100` (Pin > D, OUT, 1.5 kΩ) + `C`=0 |
| `fig-29` | `%11001MMMMMMMM` Level Comparator with 1.5k Output, Clocked | READ | T:197 mode `1100` + `C`=1 |
| `fig-30` | `%11010MMMMMMMM` Level Comparator with Local Feedback | READ | T:197 mode `1101` (Pin > D, !Input, 1.5 kΩ) + `C`=0 |
| `fig-31` | `%11011MMMMMMMM` Level Comparator with Local Feedback, Clocked | READ | T:197 mode `1101` + `C`=1 |
| `fig-32` | `%111M0MMMMMMMM` Level Comparator with Separate Feedback (`M9` XOR, shown as a free bit) | READ | T:197 modes `1110` (Input) / `1111` (!Input) differ in M9 = the figure's XOR input; `C`=0 |
| `fig-33` | `%111M1MMMMMMMM` Level Comparator with Separate Feedback, Clocked | READ | as `fig-32`, `C`=1 |
| `fig-03` | Cog RAM map: `$000` Register RAM (512 x 32 bit); `$1F0`..`$1F7` dual-purpose `RAM / IJMP3, IRET3, IJMP2, IRET2, IJMP1, IRET1, PA, PB`; `$1F8`..`$1FF` special-purpose `PTRA, PTRB, DIRA, DIRB, OUTA, OUTB, INA, INB`; `$200`..`$3FF` Lookup RAM (512 x 32 bit) | READ | X:326-327 (Register `$000..$1FF`, Lookup `$200..$3FF`, 512 x 32), X:351-358 (`$1F0`..`$1F7` names), X:365-369 (`$1F8`..`$1FF` names) |
| `fig-05` | Pipeline flow, clocks 0..6: instructions y, z, a, b, c, d; stage text `Read RAM I`, `Read RAM D / S`, `Latch D / S / I`, `ALU`, `MUX`, `Write RAM R`; effective stage row `Wait / Execute y, Fetch z, Wait / Execute z, Fetch a, Wait / Execute a, Fetch b, Wait / Execute b` | READ | X:407 (stage actions), X:415 (seven-cycle slice, six contiguous instructions, Fetch and Execute / Wait), X:420 (a is read in the first cycle as y and z write and latch) |
| `fig-06` | Pipeline stall, clocks 2..8: `a` waits two cycles (`+1`, `+2`, shaded, clocks 4 and 5), `Execute a` at 6, b, c, d shifted by hollow arrows | READ | X:425 (a waits 2 extra cycles, stretch from cycle 4), X:430-431 (two Wait cycles, delayed Write, b, c, d delayed; hollow arrows = 2-clock shift) |
| `fig-07` | Pipeline flush, clocks 2..8: `Execute a` at 4, red crosses on b, c, d, e; `Refill` at 5, 6, 7; `Fetch b'` at 8; refill instructions `b'` and `c'` | READ | X:440 (four following instructions flushed, red X), X:445 (PC changes at the end of cycle 4; b through e cancelled, replaced by b' and c') |
| `fig-08` | *P2 Hub RAM Interface — Every cog can read/write 32 bits per clock*, `System Clock: N`, Cog 0..7 around a hub labelled *Address LSBs, 8 Hub RAMs, 16K x 32 each*, slice numbers 0..7. Frame 0: `System Clock: 0`, slice `n` facing Cog `n`. Across the 71 frames the counter runs 0..7 and the eight slice discs rotate one position per counter step, so that at `System Clock: c` Cog `n` faces slice `(n + c) mod 8`; the animation loops (frame 70 is the end of the 7 to 0 step). Detail in 8.4 | READ (frame 0 and the whole animation; the rotation sense, counter-clockwise on screen, is read from the frames only — no document states it) | X:540 (eight RAM slices, every 8th long; upon every clock each cog can access the *next* RAM slice; the slices rotate, each facing a new cog every clock), X:541 (slice ID = the lower 3 bits of the address, the figure's *Address LSBs*). `16K x 32` = 512 KB / 8 slices, from X:326 (524,288 bytes). *Every cog can read/write 32 bits per clock*: X:539 (long elements, 32 bits) with X:540 (every cog has access to some slice every clock) |
| `fig-01` | TQFP-100 pinout, below | READ (by eye in pass 1; reproduced on the crops in pass 2, 8.4) | see 8.3 and 8.4 |

### 8.3 `fig-01` and the two disagreements the readings surfaced

Pin order read off the image, counter-clockwise from the pin-1 corner:

- **Left, 1..25 (top to bottom):** TEST, VDD, P0, P1, V0003, P2, P3, VDD, P4, P5, V0407, P6, P7, VDD,
  P8, P9, V0811, P10, P11, VDD, P12, P13, V1215, P14, P15.
- **Bottom, 26..50 (left to right, labels rotated):** VDD, P16, P17, V1619, P18, P19, VDD, P20, P21,
  V2023, P22, P23, VDD, P24, P25, V2427, P26, P27, VDD, P28, P29, V2831, P30, P31, XO.
- **Right, 51..75 (bottom to top):** 51 XI, 52 VDD, 53 P32, 54 P33, 55 V3235, 56 P34, 57 P35, 58 VDD, 59 P36, 60 P37,
  61 V3639, 62 P38, 63 P39, 64 VDD, 65 P40, 66 P41, 67 V4043, 68 P42, 69 P43, 70 VDD, 71 P44, 72 P45,
  73 V4447, 74 P46, 75 P47.
- **Top, 76..100 (right to left, labels rotated):** 76 VDD, 77 P48, 78 P49, 79 V4851, 80 P50, 81 P51,
  82 VDD, 83 P52, 84 P53, 85 V5255, 86 P54, 87 P55, 88 VDD, 89 P56, 90 P57, 91 V5659, 92 P58, 93 P59,
  94 VDD, 95 P60, 96 P61, 97 V6063, 98 P62, 99 P63, 100 RESN. Part marking `P2X8C4M64P`.

Structure check: P0..P63 each appear once, in order; 16 VDD pins at 2, 8, 14, 20, 26, 32, 38, 44, 52,
58, 64, 70, 76, 82, 88, 94; 16 `Vxxyy` names V0003 .. V6063, each preceding its four I/O pins.

Second witnesses:

- **The Eval Board Rev C guide, p.14, "Propeller 2 Physical Pins"** (`sources/p2-eval-board/assets/images-20250829/64000 Propeller 2 Eval Board Rev C Guide_page14_img01.png`):
  the same drawing, viewed side by side; all 100 labels agree edge by edge, including the
  rotated top and bottom. Its text layer (`sources/p2-eval-board/p2-eval-board-text.txt:770-814`)
  independently carries the left and right edges as text (1..25 and 51..75 with `V0003`, `V0407`,
  `V0811`, `V1215`, `V3235`, `V3639`, `V4043`, `V4447`); that layer is itself OCR-grade (it reads
  `PO`, `voD`, `Ps`, `vos811`, `Xl`), so it witnesses the names and their order, and a character
  there is never taken over alone. It is the same artwork, in another Parallax
  document, so it witnesses the content of the labels, not an independent measurement of the chip.
- **Datasheet** (`sources/p2-datasheet/p2-datasheet-text.txt:296`): `Vxxyy` powers smart pins "in
  groups of 4: Pxx through Pyy"; the 16 names follow from it (the name list is in our own
  `sources/p2-datasheet/table-reconstruction-notes.md:22-37`, not a Parallax text).
- **Silicon Doc package drawing** (`sources/silicon-doc/assets/images-silicon-doc-2026-08-26/silicon-034.png`,
  the sheet `KNOWLEDGE-GAPS.md:49` (G-021, ANSWERED) records): the top-view corner numbers `1`,
  `25`, `26`, `50`, `51`, `75`, `76`, `100` and the pin-1 indicator. They give the same
  counter-clockwise numbering (the drawing is rotated a quarter turn from `fig-01`: pins 1..25 on its
  bottom edge, 26..50 right, 51..75 top, 76..100 left). **It carries no pin names**, so it
  witnesses the order and the corner numbers only.

Disagreements between a tool-read figure and a document, for the conflict sweep; neither is a
reading:

1. `fig-26`'s ADC legend names `001` as `VIO`, `100` as `3.2x`, `110` as `32x`; Table 18 (T:195)
   names them `Vxxyy`, `3.16x`, `31.6x`. The binary codes agree; the labels differ in name and
   rounding.
2. `fig-27` writes `124 ohm`; Table 18 (T:196) writes `123.75 Ω`. Rounding only.

### 8.4 The second-pass operations, their results, and what stays open

**Method.** The operations were made with PIL (from `/opt/pdf-tools/venv`: crop, rotate, upscale,
GIF frame split — the image tool has no rotate or frame operation) and read with `tesseract --psm 6`
beside each crop as a `.txt` (`--psm 11` for the frames). Outputs, in
`engineering/ingestion/_staging/image-ops/495/` (a staging folder, not a source): for `fig-01`,
`fig-01-rot90cw-x325y40w1000h120-top-labels`, `fig-01-rot90cw-x330y160w990h85-top-numbers`,
`fig-01-rot270cw-x325y1485w1000h110-bottom-labels`, `fig-01-rot270cw-x330y1395w990h80-bottom-numbers`,
`fig-01-up2-x40y315w125h1000-left`, `fig-01-up2-x1490y315w160h1000-right` (each `.png` + `.txt`);
for `fig-08`, `fig-08-frame00-full` .. `fig-08-frame70-full` (`.png` + `.txt`). **OCR is not the
witness.** Each crop was viewed with the image reader and every label compared with 8.3; OCR text
is the reproducible by-tool record.

**`fig-01`, per side** (25 labels each; 25 pin numbers on the top and bottom crops). *Agree* = OCR
string identical to the 8.3 label; *crop-confirmed* = OCR string is not a pin name on this chip
(`PS`, `vbDD`, `895`, …) or is absent, and the crop shows the 8.3 label; *disagree* = OCR is a
well-formed different label (checked on the crop). Agree + crop-confirmed + disagree = 25 on every row.

| Side (pins) | Agree | Crop-confirmed | Disagree | The OCR strings that were not the label |
|---|---|---|---|---|
| Left labels (1..25) | 17 | 8 | 0 | `PO` (P0), `vooo3` (V0003), `v0407` (V0407), `VoD` (VDD, pin 14), `PS` (P9), `vos811` (V0811), `vbDD` (VDD, pin 20), `v1215` (V1215) |
| Right labels (51..75) | 24 | 1 | 0 | `Xl` (XI, pin 51; lower-case L for I) |
| Top labels (100..76) | 23 | 2 | 0 | `P6O` (P60), `P4g` (P49) |
| Top numbers (100..76) | 21 | 4 | 0 | `=F` (97), `895` (85), `B11` (81), `7/` (77) |
| Bottom labels (50..26) | 0 | 25 | 0 | the OCR text is noise throughout |
| Bottom numbers (50..26) | 0 | 25 | 0 | the OCR text is noise throughout |

The left and right crops carry labels only (the number boxes lie outside them), so the numbers of
those two sides stay with the witnesses in 8.3 and are not re-read by tool. **The bottom OCR failed
on orientation, not on resolution:** the `rot270cw` crops come out upside down (text rotated 180°; it
reads upright after a further half turn, and the strips run 50 at the top to 26 at the bottom). Read
on the crop in that orientation, the 25 labels run `XO, P31, P30, V2831, P29, P28, VDD, P27, P26,
V2427, P25, P24, VDD, P23, P22, V2023, P21, P20, VDD, P19, P18, V1619, P17, P16, VDD` and the numbers
`50`..`26`, which is 8.3's bottom edge reversed. **No disagreement: 8.3 stands unchanged.**
The OCR's `P6O`, `PO`, `Xl`, `vooo3` and similar are the letter-for-digit and case confusions of the
figure's typeface. **The bottom edge re-cut the right way up** (`fig-01-rot90cw-x325y1485w1000h110-bottom-labels`,
`fig-01-rot90cw-x330y1395w990h80-bottom-numbers`, rotated 90° clockwise, ×3, tesseract `--psm 6`):
the labels OCR as `VDD P16 P17 V1619 P18 P19 VDD P20 P21 V2023 P22 P23 VDD P24 P25 V2427 P26 P27 VDD
P28 P29 V2831 P30 P31 XO`, 25 of 25 identical to 8.3's bottom edge in order; the number boxes OCR
`26` … `50` with the typeface's digit confusions (`3e`, `3O`, `3/`), in the same order. The bottom edge
is now reproduced by tool like the other three.

**`fig-08`, from the 71 frames.** The OCR of `System Clock:` was legible in all 71 (it reads `0` as `@`
in frames 0..7): counter 0 in frames 0..7, then 1 in 8..16, 2 in 17..25, 3 in 26..34, 4 in 35..43,
5 in 44..52, 6 in 53..61, 7 in 62..70 — eight steps, the first 8 frames and the rest 9, 71 in all.
Frames viewed: 0, 5, 7, 8, 13, 17, 26, 35, 40, 53, 62, 70. The arrangement is settled (discs on the
cog spokes) at 0, 8, 17, 26, 35, 62 (and 53); in between (5, 7, 13, 40, 70) the discs are caught
between spokes. Settled readings: counter 0 — slice `n` at Cog `n`; counter 1 (frame 8) — Cog 0 faces
slice 1, slice 0 sits at Cog 7; counter 2 (17) — Cog 0 faces 2; 3 (26) — Cog 0 faces 3; 4 (35) —
Cog 0 faces 4; 6 (53) — Cog 0 faces 6; 7 (62) — Cog 0 faces 7, Cog 1 faces 0, Cog 7 faces 6. So at
counter `c`, Cog `n` faces slice `(n + c) mod 8`: **the slices step one position per clock and each
cog faces the next slice each clock.** The label changes when a step completes (frame 7, still
`0`, shows the discs almost on the counter-1 spokes; frame 8 shows `1`, settled). The step is a
rotation of the whole ring of slices, counter-clockwise on screen (slice 0 goes from Cog 0 to Cog 7);
frame 70 shows the ring nearly back at the counter-0 position, so the 71 frames loop. Frames 9..16,
18..25, 27..34, 36..52 (other than 40), 54..61 and 63..69 were not viewed: their counter labels come
from the OCR, their arrangement is taken to lie between the settled frames given above.
Second witness: X:540 (each cog can access the *next* RAM slice on every clock; the slices rotate,
each facing a new cog every clock) and X:541 (slice ID from the lower 3 address bits). They agree
with the mapping and the one-step-per-clock rotation; **no document states the rotation sense**, so
that one point rests on the frames alone.

**Final status.** `fig-01` READ; `fig-08` READ; the other 17 READ as in 8.2.

**The §6 residuals, re-stated.**

- *`fig-01`'s pin map is not machine-readable* — **closes as to "only as pixels"**: 8.3 is the
  transcribed text of all 100 labels, compared label by label with crops of every side, all four reproduced by OCR (the bottom
  edge from the re-cut crops, above).
- *Mode-bit prefixes on `fig-21`..`fig-33`* — **closes**: all 13 read off the images and set against
  Table 18 (8.2); the two label differences are routed in 8.3.
- *Five figures not OCR'd* (`fig-03`, `fig-05`..`fig-08`) — **closes**: all five READ with the body
  text as witness; `fig-08` read frame by frame.

**Gap ledger for this pass.** Rows moved: none. Rows opened: none. `KNOWLEDGE-GAPS.md` G-021
(ANSWERED) was used as a witness for the corner numbers (`silicon-034.png`) and its status is
unchanged.

**Count of the 19 figures:** READ 19 · unconfirmed 0 · NOT READ 0.

### 8.5 NOT READ

**None.** No figure of the three groups is NOT READ, so nothing from this section goes to Stephen
for a reading. One thing is left, not a figure reading: `fig-08` frames not viewed (listed in 8.4)
and the rotation sense, which only the frames show.
