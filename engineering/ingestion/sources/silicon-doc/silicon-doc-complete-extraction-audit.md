# silicon-doc — Extraction Audit (DOCX re-extraction)

**Source:** `Parallax Propeller 2 Documentation v35 - Rev B_C Silicon.docx` — Parallax Inc.,
v35 (Rev B/C silicon), 4,814,991 bytes.
**Mode:** re-extraction. The prior capture is PDF-derived and carries zero tables. This
re-extraction was scheduled 2026-06-22 and had not been run.
**Extraction date:** 2026-08-26
**Tooling:** `engineering/tools/extraction/docx_walk.py` (document-order walk, recurses into

> **Predecessor.** This file replaced the 2025-08-15 audit of the PDF-era capture
> (*"P2 Silicon Documentation v35 — Complete Extraction & Audit"*, 8,116 bytes). That audit is
> **preserved verbatim** at `archive/silicon-doc-complete-extraction-audit-2025-08-15.md`.
> 21 references to this filename exist elsewhere in the repo (`engineering/history/`,
> `ingestion-metadata/`, `CLEANUP-NEEDED.md`, …); most describe the 2025 state, so they are
> pointed at the archived copy rather than silently re-aimed at this one.

table cells) · `pnut-ts v1.55.3 -d` · `tesseract` · `audit-extraction-digit-density.py`

## Pre-flight

DOCX, so no text-layer cipher risk and no OCR needed for body content. Structural survey:

| | |
|---|---|
| `<w:p>` paragraphs (total, incl. in-cell) | 5,719 |
| body-level paragraphs | 3,351 |
| monospace paragraphs | 1,105 |
| `<w:tbl>` tables | **48** (1 nested inside a table cell) |
| `word/media` assets | **34** (31 png, 2 jpg, 1 gif) |
| `word/comments.xml` | **present** — reviewer notes to harvest in pass 6 |

## Digit-density gate (§2a) — MANDATORY, run on the pass-1 artifacts

```
python3 engineering/tools/validation/audit-extraction-digit-density.py \
        engineering/ingestion/sources/silicon-doc
```

| artifact | lines | w/digit | density |
|---|---|---|---|
| `silicon-doc-text.txt` | 3,648 | 2,838 | **77.8%** |
| `complete-silicon-doc-reference.md` | 3,480 | 2,607 | **74.9%** |

Floor is 20% of substantive lines. **Exit 0.** Carrying the tool's own caveat rather than
paraphrasing it: this detects **total** numeral loss only, is **blind to partial loss**, and is
**never a completeness certificate**.

## A defect this audit found in its own extraction — and fixed

**The first pass was wrong, and the gates did not say so.** `docx_walk.py` collapsed whitespace
inside table cells. The Silicon Doc keeps large listings *in* cells — the worst holds **636
newlines / 32,199 characters** — so that cell became a single 24,645-character line. **31 of the
48 tables have multi-line cells**, so this was the common case, not an edge case.

Every gate stayed green through it: 48/48 tables counted (true), digit density 71.3% (true),
`validate-dod-release` exit 0 (true). **A correct count over mangled content.** Fixed by
preserving intra-cell newlines; the artifact went from a 24,645-char longest line to 950, from
3,667 lines to 5,625, and digit density *rose* to 77.8% because the flattening had been diluting
it. The PASM2 instruction encoding table is now **406 individually addressable `EEEE` lines**
instead of one blob.

## Section-by-section coverage

| Area | Captured | Notes |
|---|---|---|
| Version/revision history, chip identity | YES | |
| Instruction encoding master table | YES | 406 `EEEE`-prefixed lines, line-addressable |
| Condition/effect field legend (C, Z, I, L, R, WW, D, S, A, N) | YES | `silicon-doc-text.txt:180-190` |
| COG/LUT RAM map, dual- and special-purpose registers | YES | **disagreement found → F-363** |
| Instruction timing pipeline diagram | YES | ASCII, preserved |
| Smart pin modes (per-mode narrative + tables) | YES | plus 23 per-mode figures |
| Streamer, CORDIC, boot, interrupts, events, locks | YES | |
| MODCZ constants, instruction aliases, assembler directives | YES | |
| Worked examples (XBYTE, Goertzel, VGA/HDMI) | YES | **initially missed — see below** |

## Pass 2 — code

180 monospace blocks → 61 prose (dropped, not failures), 13 encoding tables, 106 PASM2
fragments. Fragments reference symbols the narrative defines, so each was harnessed
(`CON`/`DAT`/`org 0`, parent label) with undefined symbols declared: **67/106 compile clean**.
All 39 remaining were inspected and trace to the block not being code, or to a limit of the
auto-declarer — **never to an extraction defect**.

**Then the cell-collapse fix exposed a second miss:** pass 2 read paragraphs only, and this
document keeps its worked examples in table cells. Six cell-hosted listings, 121 code lines,
recovered — the XBYTE demo, the bytecode executor, Goertzel, and a 252-line VGA 640×480 HDMI
program. **4 of the 6 compile clean with no harness and no declared symbols.** One is a
deliberate mid-program fragment; one fails only on `DAT file not found [birds_16bpp.bmp]`, an
external asset the document does not ship.

## Pass 3 — images

34/34 extracted losslessly from `word/media`. **The standard black-dominant quality test is
disarmed here:** `image_dominant_colors` reports `#000000` at 100% for a figure `tesseract` then
read text off, because 30 of 31 PNGs are RGBA/colormap. The control that works is OCR yield —
**33 of 34** assets returned substantive text. Second corpus to show this inversion.

## Reconciliation against the prior PDF-era artifacts

| Prior artifact | Verdict |
|---|---|
| `COG-RAM-REGISTER-MAP.md` | **DISAGREES** on `$1F6`/`$1F7` → **F-363** (triple-corroborated against the new extraction, the Hardware Manual and the Datasheet) |
| `WW-FIELD-ENCODING.md` | ~~agrees~~ **DISAGREES (amended 2026-12-01)**: its WW table agrees (`:316-317`; the `:185` given here was the first emission's line, moved by the cell-collapse re-emit `a981c492`), but `:57-62` says CALLPA/CALLPB "always saves return to PA/PB" and gives CALLPB's encoding `1LI` for both. The documents make PA/PB the call's *parameter* (`:452-453`) and encode CALLPA `0LI` (`:692-693`) |
| `INSTRUCTION-TIMING-AND-ENCODING.md` | agrees with the PDF rendering. Its "5+ clocks" after a branch is that rendering's "at least five" (`p2-documentation.txt:632`); the DOCX says four (`:286`). The two renderings differ: E-035's further side (2026-12-01) |
| `KNOWN-BUGS-CRITICAL.md` | agrees (`:121-133`); its "Verification Test Cases" and "Impact" sections are agent-written and were never run |
| `instruction-encodings-for-verification.md` | ~~agrees~~ **DISAGREES (amended 2026-12-01)**: 16 rows (`:169-184`) give SCA, SCAS, ADDPIX, MULPIX, BLNPIX, MIXPIX, ADDCT1-3 and WMLONG the wrong opcode fields (`:5123-5136`; the instruction CSV agrees with the capture); "169 unique instruction encodings" (`:379`) is false; RDLONG, RDBYTE, RDPIN and CALLD rows are missing |
| `silicon-doc-v35-facts-only.md` | ~~agrees~~ **DISAGREES (amended 2026-12-01)**: the boot order is inverted (`:741-745` makes a P61 pull-up mean serial boot; `:4800-4807`, `:4827` make it SPI, with serial the fallback); "FAT32 boot files" (`:750`), Prop_Chk answering "Prop_Ver Au" (`:771`; the document says "G", `:4863-4868`) and "169 unique instruction encodings" (`:804`) are in neither rendering. Its "Egg Beater" and "5+ clock" follow the PDF rendering (`p2-documentation.txt:298`, `:632`) |

*Amendment 2026-12-01.* The 2026-08-26 "agrees" verdicts on these six recorded no method; re-read against the capture
on 2026-12-01, three disagree. None of the wrong statements reached the served KB: greps over `deliverables/ai/P2` for
the wrong opcode fields, a CALLPA/CALLPB return in PA/PB, a P61-serial boot, "FAT32 boot", "Prop_Ver Au" and
"5+ clocks" find nothing. All six were retired the same day (`RETIRED-2026-12-01-LEGACY-ANALYSES.md`, second table).
| `silicon-doc-v35-walkthrough-audit.md` (this folder, tracked, 128,125 B, 4,145 lines) | **DISAGREES in 27 claims; 0 re-extraction findings.** 302 heading units checked: 161 found, 23 carry a refuted claim (27 claims, ledger W1–W27), 88 commentary, 13 question lists, 16 process, 1 provenance. See *Reconciliation of the five remaining legacy files* |
| `silicon-doc-v35-comparative-analysis.md` (this folder, tracked, 15,804 B) | **DISAGREES in 2 claims; 0 re-extraction findings.** 66 units: 62 vendor and market commentary, 2 carry a refuted claim (C1–C2), 2 process |
| `silicon-doc-v35-critical-findings.md` (this folder, tracked, 5,991 B) | **DISAGREES in 5 claims; 0 re-extraction findings.** 96 units: 31 found, 5 refuted (K1–K5), 13 commentary, 8 questions, 3 other-source, 36 process |
| `SILICON-DOC-V35-INTEGRATION-SUMMARY.md` (this folder, tracked, 11,304 B) | **DISAGREES in 7 claims; 0 re-extraction findings.** 39 units: 12 carry a refuted claim (S1–S7), 7 commentary, 20 process; two figures from other sources left unchecked |
| `silicon-extraction-audit.md` (this folder, tracked, 5,790 B) | **DISAGREES in 23 claims; 0 re-extraction findings.** 113 units: 33 found, 23 refuted (X1–X23: statements that something is missing, or free of conflict, which the capture holds or contradicts), 14 other-source, 43 process |

## Obsolescence handling

**Mark-in-place, no move** — `SUPERSEDED-BY-2026-08-26-DOCX.md`. 293 references to
`p2-documentation.txt` exist outside this folder (24 in the shipped KB, 23 of them with `:line`
locators). Moving the file would strand every one. Re-anchoring tracked as **F-365**.

## Trust

**GREEN** — Tier-1 Parallax authority, DOCX-primary, structure preserved, and the one substantive
disagreement with prior artifacts resolved *against* our shipped KB by three independent sources.
The audit's own extraction defect was found, fixed, and recorded rather than shipped.

## Reconciliation of the five remaining legacy files (2026-11-27)

The table above covered six legacy files. Five more were built from the PDF-era capture and had
never been read against `silicon-doc-text.txt`. All five sat in this folder until their retirement on 2026-12-01 (below) and are tracked
(`git ls-files`); each has history in commits `6092627c2` and/or `3709c5189`, so each has a restore
path. None was edited.

| File | Bytes | Lines | Referenced from, outside itself |
|---|---|---|---|
| `silicon-doc-v35-walkthrough-audit.md` | 128,125 | 4,145 | `INGESTION-PERSPECTIVES-STUDY.md`, `methodology/central-repository-build-methodology.md`, the critical-findings file, two `correction-sweeps/` archives, seven files under the assembly manual's `audit/full-audit-2026-06-10/` |
| `silicon-doc-v35-comparative-analysis.md` | 15,804 | 502 | the sprint plan only |
| `silicon-doc-v35-critical-findings.md` | 5,991 | 152 | `methodology/central-repository-build-methodology.md`, one `correction-sweeps/` archive |
| `SILICON-DOC-V35-INTEGRATION-SUMMARY.md` | 11,304 | 208 | the sprint plan, `operations/migration/mapping.csv`, four manual `audit/full-audit-2026-06-10/` files |
| `silicon-extraction-audit.md` | 5,790 | 209 | `CLEANUP-NEEDED.md`, `README.md` (the dashboard's silicon-doc row), `SUPERSEDED-BY-2026-08-26-DOCX.md`, the sprint plan, `operations/migration/` (three files), `history/work-session-summary-20250814.md` |

**Method.** Each file was read whole against `silicon-doc-text.txt`, read whole. A *unit* is a
heading section (walkthrough, comparative, integration summary) or a bullet or table row
(critical findings, extraction audit). Classes: **found** (the capture states it; line cited, and
a whole section is classed in bulk only where it restates the capture, with its lines located),
**refuted** (the capture says otherwise, or states nothing of it; what was read is cited),
**commentary** (vendor comparison, market view, teaching framing; no statement of what the
document says), **question** (an open-question list), **process** (the legacy author's own dates,
scores, task notes, next steps), **other-source** (a figure about the instruction CSV or about PDF
pagination, which a text capture cannot settle). A *mixed* unit holds found claims and at least
one refuted claim; its refuted claims are ledgered below. Where a legacy claim looked absent from
the capture, the DOCX was rendered once (`docx_walk.py --text-out`, unmarked) and searched too, so
a capture that lost text would show up as a claim found in the render and missing from the
capture. No searched claim did. Terms absent from both: `FAT32`, `512-byte`, `egg beater`, `DJNS`, `YUV`,
`DMA`, `$50`, `1080`, `patent`.

| File | Units | Found | Mixed | Refuted claims | Commentary | Question | Process | Other-source |
|---|---|---|---|---|---|---|---|---|
| walkthrough audit | 302 | 161 | 23 | 27 | 88 | 13 | 16 | 1 |
| comparative analysis | 66 | 0 | 2 | 2 | 62 | 0 | 2 | 0 |
| critical findings | 96 | 31 | 0 | 5 | 13 | 8 | 36 | 3 |
| integration summary | 39 | 0 | 12 | 7 | 7 | 0 | 20 | 0 |
| extraction audit | 113 | 33 | 0 | 23 | 0 | 0 | 43 | 14 |

For the walkthrough, comparative and integration-summary rows the units sum to the Units column
(found + mixed + commentary + question + process + other-source); for the other two the refuted
claims are themselves units. Refuted claims in a mixed unit are counted in the Refuted column
only. Samples of the bulk-found sections, three each: boot serial protocol (legacy `:3670-3850`)
— auto-baud range `:4821`, `Prop_Chk` reply `G` `:4863-4868`, checksum `$89A0D824` `:4928`;
smart-pin modes (`:3218-3435`) — `%00110` NCO frequency `:4000-4015`, `%10000` time states
`:4154-4162`, `%11100` sync transmit `:4640-4660`; hub configuration (`:2378-2668`) — `%SS` table
`:2720-2724`, filter defaults `:2797-2847`, PRNG seeding `:2852-2859`.

### Refuted-claim ledger

Walkthrough audit (legacy line → capture line read):

| # | Legacy | Claim | Read |
|---|---|---|---|
| W1 | `:91` | branches cost a "5+ clock penalty" | `:286` "at least four clock cycles"; the other documents say five (E-035, CONFIRMED, `SOURCE-ERRATA.md:1041`) |
| W2 | `:1162` | `SETXFRQ ##$0CCC_CCCD` gives 44.1 kHz at 80 MHz | `:1294-1305` the operand is a fraction of the clock times `$8000_0000`; `$0CCC_CCCC+1` is 1/10 (`:1753`, `:1777`); `$0CCC_CCCD` is 214,748,365, where 44.1 kHz at 80 MHz on that scale is about 1.18 million |
| W3 | `:1204` | `(2^32 * 44100) / 80000000 = $0CCC_CCCD` | the quotient is about 2.37 million; on the capture's scale about 1.18 million |
| W4 | `:1199` | `NCO_freq = (2^32 * f) / clock` | `:1294` the scale is `$8000_0000`, which is 2^31 |
| W5 | `:1307`, `:1313`, `:1359` | the Goertzel example runs at 250 MHz with `asmclk` | `:1634`, `:1684` 256 MHz, no `asmclk`; `:1704-1705` the dated note that moved it from 250 to 256 MHz |
| W6 | `:1549` | colorspace output mode "02" is S-Video | `:1931` mode `10` |
| W7 | `:2253` | debug save is "single-cycle" | `:3257` block moves run one long per clock; 16 longs |
| W8 | `:2281` | `BRK #%…0001_0010_0011_0000_0100_0000_0000` sets a breakpoint at `$123` | `:2498-2500` the address is the 20-bit field D[31:12]; the value written encodes `$01230` |
| W9 | `:2372` | "Bits 1-3: Timer events (CT1/2/3)" | `:2581-2583` D[3]=CT1, D[2]=CT2, D[1]=CT3 |
| W10 | `:2509-2512` | L = lock bit (write-protect); W = write enable for debug | `:2749-2757` L locks the W and D settings; W write-protects the last 16 KB |
| W11 | `:2519-2521` | filter fields R 3 bits, T 4 bits | `:2605` `R_RLLT_TTTT`: R 2 bits, L 2, T 5; `:2792` tap 0..31 |
| W12 | `:2569-2570` | example comment CC=`%11`; VCO 500 MHz | the literal's CC bits are `%01` (`:2701-2715`); `:2643`, `:2730` keep the VCO at 100-200 MHz |
| W13 | `:2753-2756` | FIFO has three modes: RDFAST, WRFAST, yielding | `:3007-3011` hub execution, streamer, software |
| W14 | `:2849` | block count is D[31:14] | `:3032-3033` D[13:0] |
| W15 | `:2907` | WMLONG sets new PTRA/PTRB | `:3151` it skips `$00` bytes of D (sprite overlay) |
| W16 | `:2954` | SETQ2 `RDLONG $200,addr` | `:486` LUT D/S addresses run `$000..$1FF`; `:1079-1080` uses `$100` |
| W17 | `:3402` | `%11111` async receive has auto-baud | `:4717-4738` programmable baud only; auto-baud is the boot loader's (`:4821-4823`) |
| W18 | `:3441` | SINC2 accurate from the second period | `:4394` third sample |
| W19 | `:3447-3448` | SINC3 accurate from the third period | `:4396` fifth sample |
| W20 | `:3503` | USB status bit 3 is SE1 | `:4626` steady state (E-037, CONFIRMED, `SOURCE-ERRATA.md:1091`: the Hardware Manual says SE1, as the legacy does) |
| W21 | `:3657-3660` | SD boot: similar checksum, 512-byte sector reads, FAT32 | `:4799-4816` give only the SPI and serial steps; the sequence is in the ROM booter audit (B35, B38, B40), not in this document |
| W22 | `:4044` | four-stage pipeline | `:286` five-stage |
| W23 | `:3903`, `:4123` | 169 instructions; 119 mnemonics | `:5004-5429` about 340 mnemonics by hand count, `:156` "~350 unique instructions", 406 `EEEE` rows; the legacy's own list (`assets/silicon-doc-instruction-mnemonics.txt`) has 336 names under a header that says 119; its category counts total 190 |
| W24 | `:3967` | `DJNS` | `:5151-5154` DJZ, DJNZ, DJF, DJNF |
| W25 | `:4040` | `$1F0-$1FF` are special-purpose | `:443-456` `$1F0-$1F7` dual-purpose, `$1F8-$1FF` special-purpose |
| W26 | `:4051` | most operations take one clock | `:157`, `:286` two clocks |
| W27 | `:2729-2738` | slice-rotation diagram, cog by cog | `:2999-3001` each cog reaches the "next" slice each clock; no per-cog numbering; the name "Egg Beater" is not in the capture or the DOCX |

Comparative analysis: **C1** `:291` the W2 value again; **C2** `:350` "direct HDMI up to 1080p
possible" — `:1751` needs a clock of 10x the pixel rate and `:2682` pushes the PLL to 350 MHz at
most; the document gives 640x480 at 250 MHz only.

Critical findings: **K1** `:33` "8-clock cycle overhead" — `:897` the overhead is 6 clocks, the
loop 8; **K2** `:50` "no separate colorspace converter" — `:1849-1861` each cog has one,
distinct from the streamer's RGB modes (`:1478-1531`); **K3** `:57` 119 mnemonics (W23); **K4**
`:60` the same 119 (its "490 in the CSV" half is the CSV's count and was not checked); **K5**
`:101` "establish PDF as source of truth" — the DOCX capture carries the dated note (`:1704`) and
the 256 MHz example (`:1634`), and `p2-documentation.txt` holds neither.

Integration summary: **S1** `:6`, `:11-12`, `:188` supersedes all sources, all conflicts resolved
in its favour — the document's own markers (`:11`, `:488-490`, `:4741`) and its registered errata
(E-024 `:764`, E-025 `:787`, E-026 `:805`, E-027 `:833`, E-028 `:859`, E-029 `:883`, all
CONFIRMED in `SOURCE-ERRATA.md`); **S2** 119 mnemonics (`:13`, `:34`, `:65`, `:105`, `:187`;
W23); **S3** `:14`, `:113`, `:173`, `:187` "100% silicon-verified" — `:4971-4973` defers per-
instruction semantics to an external sheet, and the errata above; **S4** `:50` "16 fixed events +
selectable SE1-SE4" — `:2037-2046` the selectable ones are events 4-7 of the 16; **S5** `:52`
"complete loader specification" for boot — `:11`, `:4741` "needs more editing"; **S6** `:64`
"the PDF supersedes the DOCX" (K5); **S7** `:40-41` product paths — the tracking file is not in the
tree (deleted in commit `b5ca2e2f7`) and the mnemonic list is at `assets/`. Left unchecked: the
"490 variants" (`:36`, the CSV's count) and the "114 pages" (`:36`, `:205`; the critical-findings
file says 121, and the DOCX has no page count).

Extraction audit (legacy line → capture line read): **X1-X4** `:46-49` boot flow, device priority,
protocol specification and failure recovery are "missing" — `:4799-4816`, Table 36 `:4744-4785`
(its fallback rows `:4759`, `:4765`, `:4771`, `:4779`), `:4819-4968`; **X5** `:62` alias
relationships — `:5431-5496`; **X6-X8** `:69-71` voltage/current, power and clock figures —
`:231-240` and `:206`, `:53` `:82` `:221-222`, `:217-221` and `:2613-2617`; **X9-X11** `:75-77`
USB — `:4577-4637`; **X12-X13** `:81-82` signal relationships and critical timing paths —
`:1987-2011`, `:4984-4997`; **X14** `:112` USB "mode exists but not documented" — `:4577-4637`;
**X15-X18** `:115`, `:116`, `:117`, `:119` boot selection, errata, bytecode mapping and cog count
are "unanswered" — `:4744-4785`, `:121-133`, `:895-1177`, `:137-139`; **X19** `:122` "no
conflicts" — E-025, E-026, E-027 above (conflicts with the instruction CSV) and E-024 (the
document against itself, `:2102` against `:2211`); **X20-X21** `:136-137` "no contradictions",
"consistent terminology" — E-024, and the reviewer note at `:484-485` on its own LUT naming;
**X22** `:173` "technical specifications exact" — `p2-documentation.txt:205-210` tears code lines;
**X23** `:180` "no conflicts with spreadsheet" — E-026, E-027. Absence claims the capture
confirms (found): configuration fuses, temperature ranges, per-instruction semantics (deferred at
`:4971-4973`), USB endpoint configuration.

### Re-extraction findings: none

A re-extraction finding is a legacy claim that is right and that the capture lacks. Every
candidate was traced to the DOCX render. The SD-card boot steps (W21), the "Egg Beater" name,
`$50`, `1080p`, `DJNS`, `YUV`, the legacy debug entry and exit cycle counts, and a smart-pin
auto-baud are all absent from the DOCX too, so the capture is faithful and the claims came from
elsewhere, are wrong, or are not stated by Parallax. The six boot-pattern rows (Table 36) match
between the capture (`:4749-4784`) and the render. No earlier reading of `silicon-doc-text.txt`
needs re-opening on this account. One known capture defect stays as filed (F-720, CONFIRMED,
`P2KB-CORRECTION-FINDINGS.md:113`, the `2n` exponent at `:201`).

None of the strings `DJNS`, `D/#,S,#`, `XZERO/ZCONT`, `SETXFREQ`, `0CCC_CCCD`, `119 mnemonics`
or `169 instructions` occurs under `deliverables/ai/P2/` (searched 2026-11-27; a string search,
not a proof that no meaning was carried).

### Defects in the document itself, found in this pass

Three typographical slips, all in the DOCX render as well as the capture, so the document's own:
`ZCONT` for `XCONT` in two rows of the interrupt-source list (`:2286-2287`; the same document
spells it `XCONT` at `:1284`, `:2288` and `:5221`); `SETXFREQ` for `SETXFRQ` in the Goertzel
note (`:1705`; `:1281`, `:1643`, `:5260`); and the operand `D/#,S,#` for `D/#,S/#` on eight lines: QDIV (twice),
QFRAC (twice), QSQRT, QROTATE (twice) and QVECTOR (`:3333-3381`; `QMUL D/#,S/#` at `:3321`
and the encoding table at `:5226-5231` have it right). They have not been carried into the KB. Filed
2026-11-27 as **E-046** (the two misspelled names) and **E-047** (the operand form), both `CONFIRMED`.

### Residuals this audit named, re-stated

| Residual | State read 2026-11-27 |
|---|---|
| F-363, the `$1F6`/`$1F7` wording | `RESOLVED`, archived (`correction-sweeps/2026-10-05-register-reconciliation-P2KB-CORRECTION-FINDINGS-archive.md:2486`) |
| F-365, re-anchoring the shipped KB's citations | `RESOLVED`, archived (same file `:2444`); `grep -rl "p2-documentation.txt"` finds 0 files under `deliverables/ai/P2/` |
| F-372 and G-027, the `%11011` WRPIN sentence | G-027 ANSWERED 2026-10-10 by the bench, EF-093 (`KNOWLEDGE-GAPS.md:55`); F-372 closed 2026-11-07 (`P2KB-CORRECTION-FINDINGS.md:53`) |
| Physical move of `p2-documentation.txt` | **Cannot close.** The same grep lists 170 files: 8 in this folder, 1 under `deliverables/documents/`, 0 under `deliverables/ai/P2/`, 161 under `engineering/` (hand-counted); it stays mark-in-place |
| The cell-hosted listing that needs `birds_16bpp.bmp` | **Cannot close.** The capture names the file (`:1845`); it is not in the DOCX and `find -iname "birds_16bpp*"` finds nothing in the tree |
| The 39 PASM2 fragments that do not compile, the 33-of-34 OCR yield, the 21 references pointed at the archived 2025 audit | not re-run in this pass |

### Retirement proposed for the five (to be decided and carried out with the other legacy files)

*Carried out 2026-12-01, as proposed below: the walkthrough and its critical findings to `archived/` (tracked), the
integration summary and `silicon-extraction-audit.md` to `archive/` (git-ignored), the comparative analysis deleted.
The move record is `RETIRED-2026-12-01-LEGACY-ANALYSES.md` in this folder; every pre-move line this audit cites in the
five files resolves with `git show 48b6def9:<path>`.*

All five are tracked, so each has a restore path in git; none holds content the capture lacks, so
nothing needs merging first.

| File | Proposal | Reason | References to redirect first |
|---|---|---|---|
| `silicon-doc-v35-walkthrough-audit.md` | archive, tracked `archived/` | 27 refuted claims make it unsafe to read; its 140-question record has look-back value | `INGESTION-PERSPECTIVES-STUDY.md`, `central-repository-build-methodology.md` (historical correction archives and manual-audit JSONs stay as they are) |
| `silicon-doc-v35-critical-findings.md` | archive, tracked `archived/`, with the walkthrough | the walkthrough's summary | `central-repository-build-methodology.md` |
| `silicon-doc-v35-comparative-analysis.md` | delete | 62 of 66 units are vendor and market opinion; nothing to carry | the sprint plan only |
| `SILICON-DOC-V35-INTEGRATION-SUMMARY.md` | archive, git-ignored `archive/` | a status report whose headline authority claim is false | the sprint plan |
| `silicon-extraction-audit.md` (2025-08-14) | archive, git-ignored `archive/` | superseded; 23 of its claims are wrong | `CLEANUP-NEEDED.md`, the dashboard's silicon-doc row (`engineering/ingestion/README.md:25`, whose "2% withheld" clause names these files), the SUPERSEDED-BY note |

### Gap ledger

Moved OPEN to ANSWERED by this pass: none. Re-tested and left open: **G-029** (STILL-UNKNOWN,
`KNOWLEDGE-GAPS.md:57`) — the walkthrough's "smart pin data source" (`:133`) restates `:476`, and
`:487-490` still read "(to be completed.)", so no mechanism is stated. **G-026** (ANSWERED 2026-08-
26, `:54`) — the walkthrough's SD-boot steps (W21) are not in this document; the ROM audit holds
them. Not moved. Debug-interrupt entry and exit clock counts: none stated at `:2393-2594`; the
legacy's figures (`:2310-2325`) have no source here. Not filed as a gap: no document states them,
and the debug ISR's own timing does not change the code an agent writes (the need test).
