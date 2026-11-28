# P2 Datasheet — Complete Extraction Audit (audit of record)

**Source:** *Parallax Propeller 2 (P2X8C4M64P) Datasheet*, Parallax Inc., **Release November 1, 2022**
**File:** `engineering/ingestion/external-inputs/archive/Propeller2-P2X8C4M64P-Datasheet-20221101.pdf`
**Ingestion:** PDF-primary, **2026-08-24** — targeted completion of the ten structurally-lost tables
identified in `identified-broken-tables.md`, plus the raw-text and table artifacts the source never had.
**Prior audit:** `datasheet-audit-report.md` (2025-08-14) — retained, corrected, and demoted to a
historical record; §0 below says why.

---

## 0. Why this audit exists, and what the prior one got wrong

`identified-broken-tables.md` (2025-09-05) listed **ten** tables whose column structure the 2025
extraction had destroyed, and it ended with an unanswered question to a human — *"Would it help if I
showed you specific line numbers…?"* — so nothing was ever recovered. Meanwhile
`datasheet-audit-report.md` scored the source **94% overall**, *"Tables preserved: 85%"*, *"Technical
accuracy: 100%"*, *"Zero contradictions found"*, and the ingestion dashboard row read **94%**.

Both statements described the same source. Both cannot be true.

**Three concrete corrections to the prior record, each measured:**

| Prior claim | Measured 2026-08-24 |
|---|---|
| *"Tables preserved: 85%"* | Ten named tables were structurally lost; no table artifact existed at all. There were **no** extracted tables in the repository to preserve — only `p2-datasheet-narrative.txt`, in which every multi-column table is linearized to one value per line. |
| *"Zero contradictions found"* / *"Cross-Referenced With: Silicon Documentation"* | A cross-check against the DOCX-derived P2 Hardware Manual found **one real conflict** — the VCO recommended-range sentence, now filed as **F-330**. It sits in a table the prior pass never extracted, which is why it could not be seen. |
| *"39 successfully extracted images · Success rate 100% (39/39)"* | The PDF carries **40** image XObjects. **One was never captured** — page 22's first I/O-pin-timing figure. The old folder's own filenames skip `page22_img01`. |

This is the sprint's recurring failure mode in its third form: not a mangled extraction (F-250), not a
status line with no artifact underneath it (`p2-hardware-manual`), but a **percentage computed over
work that was never done**. A completeness score is not a measurement unless something was measured.

---

## 1. There is no DOCX edition of this datasheet

Checked at ingestion: every `.docx` in `engineering/ingestion/` is accounted for and the datasheet is
not among them. Unlike `p2-hardware-manual`, there is **no structured-source escape hatch** — PDF
extraction is the only path, which is why this ingestion runs four independent paths and reconciles
them rather than trusting one.

**Document facts, from `pdfinfo`:**

| | |
|---|---|
| Pages | **50** |
| Page size | 612 x 792 pt (letter) |
| Producer | Skia/PDF m109 Google Docs Renderer |
| Created / Modified | 2022-11-03 21:34 / 21:43 UTC |
| Bytes | 2,822,684 |
| Text layer | present and complete — **no OCR needed or used** |

---

## 2. Pass 1 — content

| Metric | Value |
|---|---|
| Artifact | **`p2-datasheet-text.txt`** — CREATED 2026-08-24 (2,272 lines, 173,061 bytes) |
| Pages captured | **50 of 50**, each delimited `=== PAGE n / 50 ===` |
| Method | `pdf-layout` (`pdftotext -layout`) — x-position-preserving |
| Prior artifact | `p2-datasheet-narrative.txt` — **kept, not replaced**. It is the 2025 column-linearized capture; it remains the provenance record and the target of `table-reconstruction-notes.md`. Where the two disagree on tabular material, the new artifacts win. |

The datasheet's printed page numbers equal the physical page index (p.47's footer reads "Page 47"),
so every page citation in this folder is unambiguous.

### Digit-density gate (`ingest-source` §2a) — MANDATORY, run, and passed

```
python3 engineering/tools/validation/audit-extraction-digit-density.py engineering/ingestion/sources/p2-datasheet
```

| Artifact | Substantive lines | With a digit | Density |
|---|---|---|---|
| `p2-datasheet-text.txt` | 1,572 | 1,128 | **71.8%** |
| `complete-tables-reference.md` | 383 | 274 | **71.5%** |
| `p2-datasheet-narrative.txt` (prior) | 1,624 | 925 | 57.0% |

Corpus-wide (`--all`): **CLEAN at 57 artifacts, exit 0** — up from the 55-artifact baseline, the
growth being this ingestion's two new artifacts. **This is a smoke alarm, not a completeness
certificate**: it detects total numeral loss only, never partial, and passing it says nothing about
whether a table came out with its columns intact. That is what §3 is for.

---

## 3. Pass 1b — tables: four paths, reconciled

**Artifact: `complete-tables-reference.md` — CREATED 2026-08-24.**

| Path | Tool | Result |
|---|---|---|
| A | `camelot lattice -p all -f csv` | **45 ruled tables** found |
| B | `pdf-layout` → `p2-datasheet-text.txt` | correct vertical alignment; separates superscripts |
| C | `pdftoppm` page render, read visually | tie-breaker of record |
| D | `pdf2md` (docling) | 4th path; also recovers the document's **own Table of Contents** |

**Eight cell-level disagreements were found and resolved** (R1–R8, tabulated in
`complete-tables-reference.md`). The consequential one:

> **R1 — path A alone would have shipped ten wrong smart-pin mode numbers.** `camelot` fused each
> `%SSSSS` value to its superscript footnote marker, emitting six-digit values (`001001`, `110111`,
> `111001`, …) for a **five-bit** field. Paths B, C and D each independently show `00100¹`,
> `11011¹`, `11100¹` … with footnote 1 = *"OUT signal overridden"*. The rendered pages were read to
> settle it.

**This is the task's central lesson in one artifact:** a single extraction path, however good its
exit status, is not evidence. `camelot lattice` is the best structural tool available here and it
was wrong about ten values in one table.

### Tooling note — the documented `camelot` invocation does not run

`CLAUDE.md` and `/opt/pdf-tools/README.md` both give the command as:

```
camelot --pages all --format csv lattice <file.pdf>      # ← fails
```

The installed camelot rejects it: `Error: No such option '--pages'`. In this build the options
belong to the **subcommand**, not the group:

```
camelot lattice -p all -f csv -o <out.csv> <file.pdf>    # ← works
```

`-o` is a template — each table is written as `<stem>-page-<P>-table-<T>.csv`. Recorded here because
the wrong form fails with a usage message and **exit status 2** (arbiter-measured 2026-08-24;
an earlier draft of this section said exit 0 — it does not, and the distinction matters: exit 2
is a loud failure a script WILL catch), so a script that does not read the
output would report success having extracted nothing. That is the same shape as the failure this
whole ingestion exists to catch.

### `camelot stream` — run, and what it showed

Run over the 24 pages `lattice` found no table on (`-p 2-5,7-12,16,17,19,20,22,26-32,49`). It
reported 33 "tables", **all of them false positives** — bullet lists, prose blocks, page footers.
No real table was hiding on those pages. Recorded because the negative result is what licenses the
"not in this document" verdicts in §4.

---

## 4. The ten structurally-lost tables — per-table disposition

Numbering follows `identified-broken-tables.md`. **All ten are closed: eight recovered, two
determined not to be tables in this document.**

| # | Table | Where it actually is | Disposition |
|---|---|---|---|
| 1 | Memory Configuration | **p.1** | **RECOVERED** — path A, 5 x 5, clean first pass. Cross-checks cell-for-cell against Hardware Manual Table 3 / RAM config. |
| 2 | Pin Descriptions | **p.6** (the *section* starts p.5 — both prior page claims are right about different things) | **RECOVERED** — path A, 10 x 4. Identical to Hardware Manual Table 4. |
| 3 | Smart Pin Mode Configuration ("~line 1736") | **p.24** — it is the **(M) Pin Mode** table | **RECOVERED** — path A structure + path B values, then machine-verified: all 204 non-empty cells (of 24 x 9) found verbatim in path B's independent text, with a negative control. |
| 4 | **DC Characteristics** | **pp.47-48** (not p.34) | **RECOVERED** — all four paths agree. 4 rows on p.47 + 4 continuation rows on p.48. |
| 5 | **AC Characteristics** | **p.48** (not p.35) | **RECOVERED** — all four paths agree. **Exactly two symbols: `Freq` and `Cin`.** See §5. |
| 6 | I/O Pin Equivalent Circuit | **pp.26-32** | **NOT A TABLE** — 1 circuit diagram + 24 equivalent schematics, four to a page. Both table paths correctly find nothing; the pages' text layer is heading + footer only. Already captured as 25 images in `assets/images-20250906/`. The on-figure drive legend was **read off the rendered image** and is transcribed in `complete-tables-reference.md`. |
| 7 | Smart Pin Mode Summary | **pp.34-35** — the **(S) Smart Pin Modes** table | **RECOVERED**, 35 rows — after the R1 reconciliation above. |
| 8 | Clock Mode Settings | **p.18** | **RECOVERED** — three tables (`%E`/`%DDDDDD`/`%MMMMMMMMMM`/`%PPPP`, `%CC`, `%SS`). `%PPPP`'s 16 value/effect pairs were rebuilt from path B after path A linearized them. |
| 9 | Boot Source Selection | **NOT IN THIS DOCUMENT** | **DETERMINED, not gapped.** The datasheet's entire boot treatment is p.11 prose — *"The Bootloader checks the boot pattern (configuration) on pins P59-P61"* — closing *"See Propeller 2 Hardware Manual's Boot Up procedure section for more information."* Boot-mode selection appears on p.10 as a **switch in a schematic** plus two bullets, read off the rendered page. `lattice` finds no table on pp.8-11; `stream` returns only the bullet prose. The 9-row **Boot Pattern** table exists in the Hardware Manual (its Table 5) — exactly where the datasheet points. |
| 10 | HUBSET Bit Fields | **p.18** | **RECOVERED** — the format line `HUBSET ##%0000_000E_DDDD_DDMM_MMMM_MMMM_PPPP_CCSS` plus the three field tables of #8. They are the same content; the prior note filed them twice. |

**Zero tables remain unrecoverable. No stop-1 escalation is owed.**

---

## 5. The AC Characteristics table — measured, not inferred

This is the table the sprint most needed settled, because `deliverables/ai/P2/architecture/io_pin_timing.yaml`
carries ~20 nanosecond quantities citing the datasheet's electrical specifications.

**The AC Characteristics table contains exactly two symbols and nine data lines:**

- `Freq` — Oscillator Frequency: RCSLOW 12/20/30 kHz · RCFAST 20/24/30 MHz · Direct drive DC/-/200 MHz ·
  Crystal 1/-/50 MHz · PLL 3.33/180²/320 MHz
- `Cin` — XI and XO pin Capacitance: modes 0-3 at 2 / 2 / 15 / 30 pF

**There is no propagation-delay row, no rise-time row, no input-timing row, and no nanosecond
quantity anywhere in it.** The table ends at `Cin` mode 3; the remainder of page 48 is white space
and two footnotes.

**How that was established — the distinction this ingestion exists to make.** A mangled table looks
exactly like a number that was never there, so the absence was not inferred from an extractor's
silence. Page 48 was **rendered and read**, and all four extraction paths were compared. They agree
on every cell. The source is silent; the extractor is not failing.

**Corroborating evidence from three other places in the same document:**

1. **p.22's three I/O-pin-timing figures are numbered in CLOCK EDGES with no time axis** — read off
   the images (see `assets/images-20260824/`). One of the three had never been extracted at all.
2. **p.22's body text says why**, verbatim: *"the duration until complete depends on clock frequency
   and circuit load. The I/O pads are asynchronous (not tied strictly to the clock)…"* The datasheet
   explicitly declines to specify a fixed transition time.
3. **The whole document contains exactly ONE nanosecond quantity, and it is not a pin-timing
   number.** Measured with `grep -nEo '[0-9]+(\.[0-9]+)? ?n[sS]([^a-zA-Z]|$)'` over
   `p2-datasheet-text.txt`: a single hit, **line 109, page 3, in the FEATURES bullet list** —
   *"8-bit, 120-ohm (**3ns**) and 1k-ohm DACs with 16-bit oversampling, noise, and high/low digital
   modes"*. The datasheet **does not say what that `3ns` measures** — it is an unlabelled parenthetical
   attached to the fast DAC (the p.24 (M) Pin Mode table gives that DAC's impedance as `123.75 Ω`,
   which the bullet rounds to "120-ohm"). What can be stated is what it is *not*: it is not a
   propagation delay, not a rise time, and not an I/O-pin timing specification — it is attached to a
   DAC in a features list. The identical bullet appears in Propeller 2 Documentation v35 Rev B/C
   (`sources/silicon-doc/p2-documentation.txt:451`), also unexplained. The word "nanosecond" appears
   **zero** times. The document's unit vocabulary is otherwise
   `V · mV · µA · mA · A · W · kV · pF · Ω · kHz · MHz · ms · °C`.

   **Recorded deliberately, because a careless grep for `ns` will find it.** A future agent looking
   to source `io_pin_timing.yaml`'s `2.5 / 3.5 / 5.0 ns` propagation delays must not mistake this
   DAC figure for one of them. It is the only `ns` in the document and it belongs to a DAC.

**Consequence for F-329:** its Path-B claim — *"the datasheet's AC Characteristics table contains
exactly two symbols, `Freq` and `Cin`"* — was recorded as the weaker half because it rested on the
known-broken narrative extract. **The `camelot lattice` pass plan §8 owed is now run, and it
confirms the claim rather than overturning it.** F-329's page numbers (DC p.47, AC p.48) are also
confirmed; see §6.

**Consequence for the corroborated half of that file:** `io_pin_timing.yaml`'s
`instruction_to_pin_timing:` block (3 clocks output latency, 3 clocks `INx` staleness, 2 clocks
`TESTP`) is now corroborated by the **datasheet** as well as the Hardware Manual, at p.22, in the
document's own words and figures. It needs a citation, not deletion — and there are now two
independent documentary sources to cite.

---

## 6. The page-number dispute — settled by the document itself

Three incompatible page claims were in play. The datasheet's **own Table of Contents** (recovered by
path D) settles it:

```
| SYSTEM CHARACTERISTICS               | 47 |
| Absolute Maximum Electrical Ratings  | 47 |
| DC Characteristics                   | 47 |
| AC Characteristics                   | 48 |
| PACKAGING                            | 49 |
| CHANGE LOG                           | 50 |
```

| Claim | Source | Verdict |
|---|---|---|
| DC p.47 · AC p.48 | finding **F-329** | ✅ **CONFIRMED** — by the TOC, by the printed page footers, and by reading both rendered pages. |
| DC p.34 · AC p.35 | `identified-broken-tables.md` | ❌ **REFUTED.** Pages 34-35 are the *(S) Smart Pin Modes* table. |
| "pages 42-45, 76-78" | `deliverables/ai/P2/architecture/io_pin_timing.yaml` line 3 | ❌ **REFUTED, both halves.** The document is **50 pages**, so **76-78 cannot exist**; and pp.42-45 are the PASM2 instruction listing (Hub RAM / branch / CORDIC groups), not electrical specifications. The header also claims *"Layer 1: Direct extraction from … P2 Datasheet"* for content the datasheet does not contain. |

That YAML file is **not touched by this ingestion** — repair belongs to the purge/repopulate tasks.
Recorded here so the ambiguity that let the numbers ship cannot recur.

---

## 7. Cross-source corroboration — against the Hardware Manual

The P2 Hardware Manual (same 2022/11/01 edition) was re-ingested DOCX-primary on 2026-08-24; its 53
tables carry real structure, making it the strongest available corroborator.

| Subject | Datasheet | Hardware Manual | Result |
|---|---|---|---|
| Part Number Legend | p.1 | Table 3 | identical |
| Pin Descriptions | p.6 | Table 4 | identical on name/direction/V(typ) |
| Special-purpose registers `$1F8..$1FF` | p.14 | Table 9 | identical — **including the same `INA1`/`INB2` superscript fusion**, so the footnote reading (R8) applies to both |
| PLL `%E`/`%DDDDDD`/`%MMMMMMMMMM`/`%PPPP` | p.18 | Table 10 | identical **except** the VCO range — see below |
| `%CC` crystal config | p.18 | Table 11 | identical |
| `%SS` clock source | p.18 | Table 12 | identical (datasheet adds "nominally ~24 MHz" to the RCFAST note) |
| (M) Pin Mode, all 24 rows | p.24 | Table 18 | **identical, cell for cell** — an independent confirmation of the R7 rebuild |
| Pin Mode Legend | p.24 | Tables 20/21/22 (nested-in-cell) | identical |
| Pin drive ladder | p.24 legend **and** the pp.27-32 figures | Table 21 + figs 10-33 | **identical and resistive**: `000 Fast/Digital · 001 1.5 kΩ · 010 15 kΩ · 011 150 kΩ · 100 1 mA · 101 100 µA · 110 10 µA · 111 Float` |
| Max current per I/O pin | p.47, **±30 mA** | Table 2, `+/- 30mA` | agrees |
| Boot Pattern | absent — defers to the manual | Table 5 | a deliberate cross-reference, not a conflict |
| DC / AC Characteristics | pp.47-48 | **absent** — the manual has no electrical-characteristics section | datasheet is the sole documentary authority |

**The drive-ladder row is a fifth independent confirmation of F-329's core claim.** The datasheet
states the ladder twice within itself (the p.24 legend and the on-figure legend of every
equivalent schematic), and both are **resistive**. The KB's `1.5 mA / 15 mA / 150 mA` reuse the
numerals of the **kΩ** rungs with the unit changed.

### One conflict, filed — F-330

| Source | Same sentence, different number |
|---|---|
| Datasheet p.18 and p.19; Propeller 2 Documentation v35 Rev B/C (twice) | VCO *"should be kept within 100 MHz to **200 MHz**"* |
| Hardware Manual Table 10 (verified in the raw `word/document.xml`) | VCO *"should be kept within 100 MHz to **350 MHz**"* |

The vocabulary key was checked first, per standing practice: **350 MHz is real, but it is the
overclock ceiling**, which the Silicon Doc states in the next row of the same table (*"For fastest
overclocking, the PLL can be pushed to 350 MHz using the 'VCO / 1' mode (%PPPP = 15)"*) and which
Spin2 v51 carries as the compiler's upper bound. The Hardware Manual substituted the ceiling into
the recommendation sentence. That does not dissolve the conflict — both sentences make the same
claim with different numbers — so it is filed as **F-330**, `CONFIRMED`. **No KB edit is owed:**
`architecture/clock_system.yaml` already draws the distinction correctly. The finding exists so a
future agent does not "correct" it in the wrong direction.

---

## 8. Images — one gap found and closed

| Metric | Value |
|---|---|
| Image XObjects in the PDF | **40**, across 17 pages (`pdfimages -list`: 68 rows = 40 images + 28 soft masks) |
| Captured 2025-09-06 | 39 (`assets/images-20250906/`) — that catalog claims "100% (39/39)" |
| **Missing** | **1** — page 22 `img01`, the `DRVH #0` output-latency timing diagram. The old folder's filenames skip from `img02` to `img03` with no `img01`. |
| Recovered 2026-08-24 | `assets/images-20260824/` — all three page-22 figures, `pdfimages` lossless XObject extraction, with a catalog naming what each shows |
| Also present | `assets/images-20260706/` — 16 whole-page renders of the image-bearing pages |

The 2025 folder is a dated capture and was **not** modified.

---

## 9. What is still owed (recorded gaps, not silent omissions)

| Gap | Detail |
|---|---|
| **Code-example pass (`ingest-source` pass 2) not run** | The datasheet's code content is small and non-compilable as-is: a **4-line** `HUBSET`/`WAITX` clock-switch sequence (p.19), P2-Monitor terminal transcripts (p.11), and two TAQOZ Forth one-liners (p.12). None is a standalone Spin2/PASM2 program, so none can be `pnut-ts`-validated without authoring a wrapper — which would make the artifact ours, not the source's. **Out of scope for this task and not claimed as done.** |
| **PASM2 instruction listing (pp.36-46) not re-derived** | Already carried by `pasm2-complete-instruction-tables.md` (407 instruction rows). `camelot lattice` recovered 20 tables across those pages independently; they are in the scratch capture but were not merged, to avoid producing a second, competing instruction reference. **Worth a future reconciliation pass**: the existing artifact renders the fixed-2-clock groups as 2-column tables with the clock count stated in prose, while `camelot` recovers the clocks column for every group. |
| **Page 49 (PACKAGING) is an image-only page** | The package outline drawing is captured as `page49_img01.png`; its dimensions are not transcribed. |

---

## 10. Completeness

| Dimension | State |
|---|---|
| Pages captured | **50 / 50** |
| Structurally-lost tables closed | **10 / 10** (8 recovered, 2 determined not to be tables) |
| Table artifact | **created** — `complete-tables-reference.md`, 4 paths reconciled, 8 cell-level repairs named |
| Raw-text artifact | **created** — `p2-datasheet-text.txt`, page-delimited |
| Digit-density gate | run; **71.8% / 71.5%**; corpus CLEAN at 57 artifacts |
| Images | 40 / 40 accounted; the one prior miss recovered |
| Cross-source | run against `p2-hardware-manual`; 11 subjects compared, **1 conflict filed (F-330)** |
| Code examples | **not run — recorded gap (§9)** |
| **Dashboard row** | **94% → 98%**, with the residual being the code pass and the PASM2 reconciliation of §9 |

**What "98%" means here, stated so it cannot be misread as the prior 94% was:** every page is
captured, every named table is closed, and every number in this audit was measured with a command
that can be re-run. The 2% is the two recorded gaps in §9 — not rounding, and not optimism.

---

## 11. The three §9 residuals, re-measured (2026-11-27)

Source PDF: `Propeller2-P2X8C4M64P-Datasheet-20221101.pdf` (2,822,684 B). Each residual below is closed,
or re-stated with the measured reason it stays open.

### 11.1 Code pass — CLOSED

Code items in the datasheet text (`p2-datasheet-text.txt`), classed:

| Item | Where | Class |
|---|---|---|
| `HUBSET ##%0000_000E_DDDD_DDMM_MMMM_MMMM_PPPP_CCSS` | p.18, `:775` | **non-compilable** — a field-layout template (letters stand for bit fields) |
| Four-line clock-switch sequence (`HUBSET #$F0` … `HUBSET ##…_11`) | p.19, `:865-868` | **compilable inside the wrapper** — wrapper result below |
| `LOCKNEW`/`LOCKRET`/`LOCKTRY`/`LOCKREL` operand list | p.20, `:886-889` | **non-compilable** — a syntax list with `{ }` optional markers |
| P2 Monitor terminal transcripts (`*000-010L`, `*0000-0010L`) | p.11, `:470-479` | **non-compilable** — terminal sessions, not source |
| TAQOZ one-liners (`56 blink`, `begin 56 high 250 ms 56 low 250 ms key until`) | p.12, `:499`, `:503` | **non-compilable** — Forth typed at a terminal, not Spin2/PASM2 |

§9 counted "a 4-line sequence, monitor transcripts, two TAQOZ one-liners"; the p.18 template and the p.20
syntax list are two further code-formatted blocks found on re-reading, classed here so none is unclassed.

**Wrapper result.** The clock-switch wrapper is a single-use scratchpad file, not committed; it adds only
`DAT` and `org` around the four lines as printed. Full text:

```
DAT
          org

          HUBSET    #$F0                                         'set 20 MHz+ (RCFAST) mode
          HUBSET    ##%1_100111_0100101000_1111_10_00            'enable crystal+PLL, stay in RCFAST mode
          WAITX     ##20_000_000/100                             'wait ~10ms for crystal+PLL to stabilize
          HUBSET    ##%1_100111_0100101000_1111_10_11            'now switch to PLL running at 148.5 MHz
```

Command: `pnut-ts -l <scratchpad>/493/clockswitch.spin2`. Output: `Version 1.55.12, Build date: 11/12/2026`,
`Wrote … clockswitch.lst`, `Wrote … clockswitch.bin (28 bytes)`, `Done`; no error line; exit status 0 (arbiter re-run,
2026-11-27). Listing: 28 bytes (seven longs: `HUBSET #imm` one long, each `##` form an `AUGS`
plus its instruction). pnut-ts proves legality only; the wrapper is ours, not the source's.

### 11.2 pp.36-46 against `pasm2-complete-instruction-tables.md` — CLOSED, with capture defects named

Method: `camelot lattice -p 36-46 -f csv -o <scratchpad>/493/clocks.csv <the PDF>` (20 tables); each
camelot row compared with the artifact's row for the same instruction, in order, on mnemonic and clocks
cell. Cells camelot fused were resolved on page renders (`pdftoppm -r 110`, pp.40-42 and 44). No second
instruction reference is produced.

| Count | Rows |
|---|---|
| Camelot rows read (15 groups) | 407 |
| Instruction-table rows (artifact) | 407 |
| Matched on mnemonic and clocks | 387 |
| Resolved by the page render (footnote marker fused into the clocks cell, or into the description cell) | 17 |
| Disagreements | 3 |
| Total | 407 (387 + 17 + 3) |

Groups (camelot = artifact): Math and Logic 137 · Pin and Smart Pin 49 · Branch 41 · Hub Control 8 ·
Hub FIFO 12 · Hub RAM 11 · Event 72 · Interrupt 14 · Register Indirection 22 · CORDIC 10 · Color Space
Converter 5 · Pixel Mixer 6 · Lookup Table 3 · Streamer 6 · Miscellaneous 11. Order is identical in
every group.

**Resolved by render (17).** The datasheet marks footnote 1, "+1 if crosses hub long" (printed under the
Branch table on p.41 and under Hub RAM on p.42), as a superscript in the clocks cell; camelot reads it as
a trailing `1`. Branch: CALLA ×2, CALLB ×2, RETA, RETB (6). Hub RAM: POPA, POPB, RDLONG, RDWORD, PUSHA,
PUSHB, WMLONG, WRLONG, WRWORD (9). `RDBYTE` and `WRBYTE` carry no marker on the page. CORDIC: the same
superscript sits in the description cell of GETQX and GETQY (p.44) (2). In all 17 the clock numbers agree
with the artifact; the artifact drops the per-row marker (see *Capture defects*).

**Disagreements (3).** Settled by the page render (p.40) and the instruction CSV
(`P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv`, `:181`, `:351`, `:430`):

| Instruction | Artifact (`pasm2-complete-instruction-tables.md`) | Page 40 render | CSV (cog / hub) |
|---|---|---|---|
| `CALLD D,{#}S {WC/WZ/WCZ}` | `4 / 4` (`:237`) | `4 / 13...20` | `4` / `13...20` |
| `CALLD PA/PB/PTRA/PTRB,#{\}A` | `4 / 4` (`:238`) | `4 / 13...20` | `4` / `13...20` |
| `EXECF {#}D` | `4 / ILLEGAL` (`:245`) | `4 / 4` | `4` / `same` |

Page, camelot and CSV agree with each other in all three; the artifact is the outlier. By the register
test these are **not source errata** (a corrected Parallax document would not change them): they are
defects in our capture, owed an `ingest-source` repair of the artifact.

**Capture defects (not source errata), owed a repair pass** — filed 2026-11-27 as F-722 (`CONFIRMED`,
not KB: the served pages carry the right clocks).
1. The three clocks cells above.
2. Footnote 1 is not carried on the Branch table, and on Hub RAM it is stated once for the whole table
   (*"Additional +1 clock if instruction crosses hub long boundary"*), which implies it covers `RDBYTE` and
   `WRBYTE`; on the page it does not. The CORDIC footnote (Z = result == 0) is likewise a table-level note.
3. Observed, not measured: the artifact's description column omits trailing clauses that camelot reads
   whole (for example MUXNIBS, MUXNITS, RGBEXP, RGBSQZ, ROL, ROR, SAL, SAR, CRCNIB). Descriptions were
   outside this clocks reconciliation and were not compared row by row.

**Source defect seen on the way (page 44).** The first `ALTB` row prints the syntax `ALTB D,{#}S` with the
one-operand description (*"… to D[13:5]."*); the second row prints the same syntax with the two-operand
description. This is the same defect the register holds for the PASM2 Manual (E-043, CONFIRMED,
SOURCE-ERRATA.md:1249), in a different document; the datasheet's own ALTD, ALTGB … ALTSW pairs show the
expected `D` then `D,{#}S` pattern. Not filed separately (one erratum per conflict): added to E-043 as
a row for this document, 2026-11-27.

### 11.3 Page 49 (PACKAGING) — CLOSED

**Method.** The page was rendered at 300 dpi (`engineering/ingestion/_staging/image-ops/493/p49-49.png`,
2550×3300). Crops were cut and upscaled with PIL from `/opt/pdf-tools/venv` (image-tools-mcp has no batch
operation), written under the same directory with the crop box and scale in each file name, and
`tesseract --psm 6` was run beside each as a `.txt` check. Each crop was then viewed and read cell by cell;
the OCR text is noisy and was used only as a check. The same was done to the Silicon Doc's own copy of the
TQFP100 sheet (`sources/silicon-doc/assets/images-silicon-doc-2026-08-26/silicon-034.png`, 1350×2048),
read from the image itself and not from any prose describing it. A value is READ when the two images agree.
Crops: p.49 dimension table (`x1790 y715 w310 h440 ×3`), notes (`x1145 y695 w645 h460 ×3`), footprint
(`x1200 y1550 w800 h660 ×2`), Detail A (`x1225 y1160 w730 h390 ×2`); silicon-034 dimension table
(`x990 y515 w190 h290 ×4`), notes (`x600 y508 w395 h295 ×4`), footprint (`x640 y1075 w465 h420 ×3`).

**Dimension table** (millimetres; `---` = no value printed). Both images read the same in every cell.

| DIM | MIN | NOM | MAX | p.49 = silicon-034 |
|---|---|---|---|---|
| A | --- | --- | 1.20 | READ |
| A1 | 0.05 | --- | 0.15 | READ |
| A2 | 0.95 | 1.00 | 1.05 | READ |
| b | 0.17 | 0.22 | 0.27 | READ |
| c | 0.20 REF (spans the three columns) | | | READ |
| D | 15.80 | 16.00 | 16.20 | READ |
| D1 | 13.80 | 14.00 | 14.20 | READ |
| D2 | 9.50 REF (spans) | | | READ |
| E | 15.80 | 16.00 | 16.20 | READ |
| E1 | 13.80 | 14.00 | 14.20 | READ |
| E2 | 9.50 REF (spans) | | | READ |
| e | 0.50 BSC (spans) | | | READ |
| L | 0.45 | 0.60 | 0.75 | READ |
| L1 | 1.00 REF (spans) | | | READ |
| M | 0° | --- | 7° | READ |

The heading reads MILLIMETERS over MIN. / NOM. / MAX. on both. 35 cells.

**Recommended mounting footprint.** Both images read: overall 16.83 (horizontal, and again vertical);
inner pad-field 9.60 (horizontal, and again vertical); `100X 1.49` (pad length); `100X 0.28` (pad width);
`0.50 PITCH`; pin-1 marker `1` at the lower left of the bottom row; caption `RECOMMENDED MOUNTING
FOOTPRINT`. 5 values READ.

**Notes** (both images read the same text; wording as printed, capitals folded). 11 notes READ:
1. Dimensioning and tolerancing per ASME Y14.5M, 1994.
2. Controlling dimension: millimeters.
3. Dimension b does not include dambar protrusion. Dambar protrusion shall be 0.08 max. at MMC. Dambar
   cannot be located on the lower radius of the foot.
4. Dimensions D1 and E1 do not include mold flash, protrusions, or gate burrs. Mold flash, protrusions, or
   gate burrs shall not exceed 0.25 per side. Dimensions D1 and E1 are maximum plastic body size including
   mold mismatch.
5. The top package body size is smaller than the bottom package size and top package will not overhang the
   bottom.
6. Datum plane H is located at the bottom mold parting line coincident with where the lead exits the body.
7. Dimensions D1 and E1 to be determined at datum plane H.
8. Datums A-B and D are determined at datum plane H.
9. A1 is defined as the vertical distance from the seating plane to the lowest point on the package body.
10. Dimensions D and E to be determined at datum plane C.
11. Exposed pad size is affected by mold flash and mold flash is controlled by FVI (final visual inspection)
    spec.

**Detail A and the title block** (p.49 crops; silicon-034.png viewed whole at its native 1350×2048, where
both are legible without a crop):
- Detail A labels: `0.25 GAGE PLANE`, datum `H`, angle `M°`, `L`, `L1` (left view); `A2`, `A1`, `C`
  (right view); both views titled `DETAIL A`. The same on both images.
- Title block: TQFP100 14x14, 0.5P · CASE 932BR · ISSUE O · DATE 03 JUL 2018 · DOCUMENT NUMBER
  98AON94348G · PAGE 1 OF 1. The same on both images.

**Counts.** READ (the two images agree): 51 (35 table cells, 5 footprint values, 11 notes) plus the
Detail A labels (8) and the title block (6 fields) = 65. Differing between the images: 0 (nothing for the
conflict sweep). NOT READ: none.

**Closing line.** Residual (3) is closed: every value on the drawing is read on the Datasheet's p.49 and
on the Silicon Doc's copy of the same sheet, and none differs.
