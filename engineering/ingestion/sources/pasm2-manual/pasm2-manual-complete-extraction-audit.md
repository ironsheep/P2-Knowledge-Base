# PASM2 Manual — Extraction Audit (DOCX re-extraction)

**Source:** `Propeller 2 Assembly Language (PASM2) Manual - 20221101.docx` — Parallax Inc.,
Nov 1 2022 release, 2,049,128 bytes. **PRELIMINARY draft.**
**Mode:** re-extraction, DOCX-primary. **Extraction date:** 2026-08-26.
**Tooling:** `engineering/tools/extraction/docx_walk.py` · `pnut-ts v1.55.3 -d` ·
`audit-extraction-digit-density.py`

**Re-extracted 2026-11-27 (superscript marking):** `pasm2-manual-text.txt` and
`complete-pasm2-manual-reference.md` are superseded by `pasm2-manual-text-2026-11-27.txt` and
`complete-pasm2-manual-reference-2026-11-27.md`; see the 2026-11-27 section below and
`SUPERSEDED-BY-2026-11-27-REEXTRACTION.md`.

> **Predecessor.** The 2025-08-15 audit of the same name recorded a `.docx` extraction, but **no
> DOCX was ever in the source folder** — only the PDF. The DOCX was found in
> `engineering/ingestion/external-inputs/p2/` during this pass and is now staged alongside the PDF.
> That folder turning out to hold un-staged originals is **F-367**.

## The dashboard's "64%" was measuring the wrong thing

The row read **64%** in a column that means *extraction completeness*. Its source is the 2025
audit's line **"Instructions Documented: 315 of 491 (64.2%)"** — a property of **the document**
(a preliminary draft covering 315 of the P2's 491 instructions), not of our capture of it.

**These are different quantities and must not share a cell.** Our extraction of this document is
now essentially complete; the document's own coverage of PASM2 is 64% and cannot be improved by
any amount of ingestion. Corrected in the dashboard row.

## Pre-flight

Text layer probed with `pdftotext -f 1 -l 1` on the PDF: clean English **with digits intact**
(`+1 888-512-1024`, `2022/11/01`) — no F-250-class invisible numeral loss. DOCX used regardless,
being the better source for tables and whitespace.

| | |
|---|---|
| `<w:p>` paragraphs | 10,867 |
| `<w:tbl>` tables | **219** |
| `word/media` | 2 |
| `word/comments.xml` | **present — 2 comments** |

## Digit-density gate (§2a)

| artifact | lines | w/digit | density |
|---|---|---|---|
| `pasm2-manual-text.txt` (DOCX, new) | 5,529 | 3,388 | **61.3%** |
| `complete-pasm2-manual-reference.md` (new) | 5,310 | 2,947 | 55.5% |
| `pasm2-manual-narrative.txt` (prior, PDF-derived) | 6,023 | 3,035 | 50.4% |

**Exit 0.** The tool's own caveat travels with the number: this detects **total** numeral loss
only, is **blind to partial loss**, and is **never a completeness certificate**.

**The DOCX capture carries more words in fewer characters** than the PDF-derived narrative —
77,248 words / 424,536 chars against 72,228 / 552,998 — i.e. more content with less layout padding.

## Coverage

219/219 tables, 259 headings, document order preserved, intra-cell newlines preserved (26 tables
have multi-line cells and are rendered as fenced blocks rather than squeezed into table rows).

## Pass 2 — code

30 blocks extracted (25 paragraph-hosted, **5 cell-hosted**), **10 compile clean** under a harness.
All 20 non-compiling blocks were inspected and none is an extraction defect — 4 instruction summary
tables, 2 alphabetical mnemonic indexes, 5 mixed prose+code, 9 harness limits. Detail in
`assets/code-2026-08-26/README.md`.

## Pass 3 — images

2/2 media extracted. This is a text-and-table manual; it carries almost no figures.

## Pass 6 — findings

**2 reviewer comments, both by Wuerfel21, both substantive — a 100% signal rate.**

- **[0]** → **E-016**. Anchored to the ADDS explanation: *"Incorrect, is WC is result sign bit"*.
  Verified — the manual's prose says C is **signed overflow** while its own Table 8 says
  **`sign of (D + S)`**, a dozen lines apart. Our KB already had this right and explicitly rebuts
  the prose; what was missing was the **record** of a deliberate divergence.
- **[1]** → strengthens **E-001**. Anchored to the `%` in `COGATN #%00100010`. The PASM2 Manual
  prints this **correctly**, where the Hardware Manual drops the `%` and does not assemble. Two
  Parallax documents, same construct, one right and one wrong — which settles E-001 as a typo
  rather than an alternative notation.

**Gap ledger, both halves.** Opened: none unique to this source. Closed: none — this is a
preliminary draft superseded as the PASM2 reference by our own Assembly manual, so it is a
corroboration source rather than a gap-filler. Stated explicitly rather than omitted.

## Trust

**🏆 with a standing qualification.** Official Parallax, but **PRELIMINARY** and superseded as the
PASM2 reference by our Assembly manual. It does not automatically win against `pnut-ts` or the
Silicon Doc, and E-016 is a worked example of it being wrong against its own table.

---

## 2026-11-27 — re-extraction with superscript runs marked

**Why.** The 2026-08-26 captures join every superscript run onto the text before it: F-719
(`CONFIRMED`, `engineering/operations/P2KB-CORRECTION-FINDINGS.md:84`). The run below measures the
class in this document: **230 superscript runs in 229 tokens** (the one two-run token is ALTI's
`substitution^{1, 2}`), every one a footnote or table-note number from `1` to `4`; none is an
exponent (no token holds anything but digits, a comma, a space or a tab).

**New artifacts** (beside the old ones, which are not edited; mapping, line-number rules and every
other file in this folder that carries a fused value in `SUPERSEDED-BY-2026-11-27-REEXTRACTION.md`):

| New file | Mode | Mirrors |
|---|---|---|
| `pasm2-manual-text-2026-11-27.txt` | `--text-out --text-form banner`, 7,031 lines | `pasm2-manual-text.txt` (7,030 lines) |
| `complete-pasm2-manual-reference-2026-11-27.md` | `--md-out`, 13,603 lines | `complete-pasm2-manual-reference.md` (13,605 lines) |

```
python3 engineering/tools/extraction/docx_walk.py \
    "engineering/ingestion/sources/pasm2-manual/Propeller 2 Assembly Language (PASM2) Manual - 20221101.docx" \
    --mark-superscript --text-form banner \
    --text-out engineering/ingestion/sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt \
    --md-out engineering/ingestion/sources/pasm2-manual/complete-pasm2-manual-reference-2026-11-27.md
```

Neither new file carries a hand-written block.

### The fusion audit — `engineering/tools/validation/audit-docx-superscript-fusion.py`

**Method** as recorded for the Hardware Manual
(`sources/p2-hardware-manual/p2-hardware-manual-complete-extraction-audit.md` §7.1): the tool
parses `word/document.xml` itself, takes a 14-character window of each token's own paragraph on each
side, and looks for it in the captures as `^{…}` (marked) and as bare text (fused).

| Captures | `w:r` | superscript runs | marked | fused occurrences | exit |
|---|---:|---:|---:|---:|---:|
| old text + old reference (the control) | 25,163 | 230 | **0 of 230** | 448 | **1** |
| old reference alone | 25,163 | 230 | 0 of 230 | 224 | 1 |
| new text + new reference | 25,163 | 230 | **230 of 230** | **0** | **0** |
| new text alone | 25,163 | 230 | 230 of 230 | 0 | 0 |
| new reference alone | 25,163 | 230 | 230 of 230 | 0 | 0 |
| new text + old reference (mixed control) | 25,163 | 230 | 230 of 230 | 224, all in the old reference | 1 |
| new reference + old text (mixed control) | 25,163 | 230 | 230 of 230 | 224, all in the old text | 1 |

**The control's list contains the known instance:** the CALLA / CALLB table (DOCX table 44, rows
2–5), Write `Hub1 and PC` and Clocks `5–122 / 14–322` (old reference `:3870-3873`, old text
`:1666-1669`). Beyond it the list holds `D1` (the ALTx tables, CMPSUB, SETBYTE / SETNIB / SETWORD),
`PC1` (the branch-on-event and test-and-jump tables), `D and PC1` (DJF / DJZ / IJZ), `K1 and PC`,
`K1, PA and PC`, `K1, PB and PC`, `Pxxx1 and PC`, `D1 and PC`, `DIRx1 + OUTx` (DRVx, FLTx),
`Code/Cond.1`, `x substitution1, 2` (ALTI), `Condition1` / `Encoding2` (Conditions),
`Modifier1` / `Encoding2` (MODC / MODZ / MODCZ symbols), `Last bit out1`, `Access2` with
`$1F01` … `$1F71`, `$1FE3`, `$1FF4` (special-purpose registers), the PASM2 IN BRIEF clock cells
(`5...12 1 / 14...32 1`, `11...18 1 / 20...40 1`, `9...16 1 / 9...26 1`, `3...10 1 / 3...20 1`),
`C = X[31]. 1` / `C = Y[31]. 1`, and the leading number of each footnote paragraph (69 lines in
the new text begin with a token).

### The walker — `engineering/tools/extraction/docx_walk.py`

The PASM2 captures are in a different form from the Hardware Manual's, so this pass added one text
form and re-modelled the Markdown form on the whole of `complete-pasm2-manual-reference.md`:

- `--text-form banner` (`--text-form tagged`, the Hardware Manual's form, stays the default): no
  style markers; `=== TABLE n ===` after a blank line; a row's cells joined ` | `, its real cells
  first and empty cells after them up to the table's grid width; a table holding any multi-line
  cell written cell by cell, `[tn rRcC] text` or `--- table n rRcC ---` and the cell's lines.
- `--md-out`: blank paragraphs dropped; a monospace paragraph fenced and right-stripped, any other
  paragraph stripped; an empty pipe-table cell written as one space; a cell-by-cell table as
  `*rRcC:* text`, a multi-line cell fenced, followed by one blank line more than a pipe table.
- The padding a merged cell leaves in `walk_full()`'s rows is now `None`, so the banner forms can
  place it at the row's end; the tagged and tables forms still write it as an empty cell right after
  the merged one.

**The `walk()` items are unchanged** (`--digest`, a sha256 over the `repr` of each item), each
equal to the value recorded in the Hardware Manual's audit §7.2 for the committed walker:

| DOCX | `walk()` sha256 after this pass | equal |
|---|---|---|
| Hardware Manual | `ad83a745…b1cf6565` | yes |
| PASM2 Manual | `b5bdff2d…15f4cadf` | yes |
| Silicon Doc v35 | `21c00bf9…c44b6278` | yes |
| Spin2 v55 | `098e425a…a66192f3` | yes |
| Hardware Manual with `--mark-superscript` (control) | `5ba28c35…6303ad2f` | **differs**, as it must |

**The two forms reproduce the old captures exactly.** Rendered with `--mark-superscript` off,
`--text-out --text-form banner` differs from `pasm2-manual-text.txt` by its one header line only,
and `--md-out` differs from `complete-pasm2-manual-reference.md` by its header only (old lines 1
and 3–5, new lines 1 and 3; `diff`, 0 other lines). The Hardware Manual's forms were re-checked
after the change: unmarked, its text and tables renders still differ from the 2026-08-24 captures
by the header line and the title line only, and marked they are byte-identical to
`p2-hardware-manual-text-2026-11-27.txt` and to `complete-tables-reference-2026-11-27.md` apart
from that file's hand-written Table 25 reading.

### Second witness — footnote heuristics over the old capture

A single-use script (session scratchpad, not kept) read every table of the old text capture in both
of its forms, blind to the DOCX formatting, and applied: **A** a pure-digit or `$hex` value one
digit wider than its column's most common width, and **A2** one digit wider than the column's
narrowest width where those differ; **B** a pin above P63; **C1** a token whose trailing digit
follows a non-digit and is one of the table's footnote numbers; **C2** a cell part ending in
` d`, d a footnote number; **C3** a range `a–b` whose last digit is a footnote number and whose `b`
without it is still ≥ `a`. **219 tables read, 201 candidates; nothing beyond the fusion audit's
list.** The special-purpose register addresses were found only by A2: the fused four-digit values
are the majority of their column, so the most common width is the wrong one. The candidates not in
the list are genuine names or values (no superscript run there; the new text shows none on those
lines): `IF_X1` (old text `:2022`), the register names `IJMP1`–`IRET3` beside their marked
addresses (`:3521-3526`), `RESI1`, `RESI2`, `RETI1`, `RETI2` (`:5116`, `:5119`, `:5137`, `:5140`),
`CALLD $1F0,$1F1` and `$1FF,$1F1` (`:5123`, `:5144`), `+2 if result` (`:5189`, `:5192`, `:5201`,
`:5207`), `SETQ2` (`:5259`, `:5271`, `:5277`, `:5796`), and `ADDCT2` … `WAITSE2` with `CT2` / `SE2`
(`:5297-5490`). Test A found no value wider than its column's usual width, so nothing six digits wide
was at risk of being taken for a fused one.

### Parity and the digit-density gate

**Parity.** Each whole `^{…}` token was removed from the new file (Python `re.sub(r'\^\{[^}]*\}', '', text)`)
and the old file diffed against the result; then each changed line was rebuilt from the new file
with `^{x}` written back as a bare `x` and compared with the old line.

| Pair | old-only lines | new-only lines | changed lines rebuilt equal to old | other differences |
|---|---:|---:|---:|---|
| `pasm2-manual-text.txt` → `-2026-11-27.txt` | 204 | 205 | 204 of 204 | the one header line |
| `complete-pasm2-manual-reference.md` → `-2026-11-27.md` | 208 | 206 | 204 of 204 content lines | the title line and the header (five lines → three) |

No content line differs except by its superscript marks. **The old header's status line is not in
the new file's header:** *"PRELIMINARY draft — documentary but not final. Where it disagrees with
`pnut-ts` or the Silicon Doc it does NOT automatically win."* It still holds for the new file
(the trust tier is the source's, `AUTHORITATIVE-SOURCES.md`), and the SUPERSEDED-BY note carries it.

**The walker after the PASM2 form changes.** `--digest` on all four formal DOCX equals the committed
walker's values (Hardware Manual section 7.2 of its audit); the Hardware Manual's two new files
re-render byte-identically, apart from the hand-written Table 25 reading; the PASM2 production files
re-render byte-identically (`cmp`).

**Digit density.** `audit-extraction-digit-density.py --all`: `CLEAN 72 artifact(s)`, up from 70 by
exactly these two files (new text 61.3 %, new reference 55.5 %).

### Fused values elsewhere

Every fused string in the fusion audit's list was searched (`grep -rF`, and for the en dash also
the JSON escape form, matched as `5.u2013122`) over this folder, over
`sources/p2-hardware-manual/` and over the served KB `deliverables/ai/P2/` (a comparison, no edit):

- **Served KB:** no hit, for the strings above, for the bare `D1`, `PC1`, `OE2`, `INA1`, `INB2` as
  words, and for `write:` fields ending in a fused token. Controls in the same command forms find
  the correct values (`Hub and PC`, `$1F0`, `14–32`: 18 files; `write: PC` / `write: D and PC`:
  49 PASM2 files). The one near-hit, `%010001` in
  `language/spin2/patterns/implementation/spin2_cog_management.yaml:21`, is a COGINIT mode value,
  the unrelated value F-332 already names.
- **This folder:** besides the two old captures, `pasm2-manual-narrative.txt`,
  `extracted-instruction-tables.json`, `ENCODING-UPDATE-SUMMARY.md`, fifteen `updated-yamls/` files
  and `updated-yamls.zip` carry fused values; each is listed in the SUPERSEDED-BY note as "do not
  read". The JSON stores the en dash in the CALLA / CALLB clocks as a six-character escape (a
  backslash, then `u2013`), which a search for the printed `5–122` does not match; `grep -nE
  '5.u2013122'` does (8 lines, `:886`-`:930`).

### The fusion audit on the other formal DOCX

| DOCX | capture | `w:r` | superscript runs | marked | fused | exit |
|---|---|---:|---:|---:|---:|---:|
| Silicon Doc v35 | `sources/silicon-doc/silicon-doc-text.txt` | 7,603 | 1 (the exponent `n`, *"automatic 2ⁿ SINC2"*) | 0 of 1 | 1 (`:201`, `automatic 2n SINC2`) | 1 |
| Spin2 v55 | `sources/spin2-v55/spin2-v55-text.txt` | 7,357 | 0 | — | 0 | 0 |

The Silicon Doc is not re-extracted here; its capture is recorded as it stands. A marked render of it
writes the exponent `2^{n}` (1 of 1 marked): the walker marks a superscript and does not decide what
it means. No served page carries `2n SINC2`.

### Gap ledger and errata, this source

- **Moved OPEN→ANSWERED:** none. The re-extraction changes only how the 230 marks are written; it
  adds no text.
- **Re-tested and left open:** G-029 (`STILL-UNKNOWN`, `KNOWLEDGE-GAPS.md:57`) — no mark falls in a
  Lookup RAM or smart-pin data-source passage; the 229 tokens' contexts were read. G-032 (`OPEN — not
  on our rig`, `:60`) — the only DIR-related marks are the DRVx / FLTx note 1 (*"New DIRx state is
  not data-forwarded; the next pipelined instruction sees the old state"*, new text `:2224` and the
  nine like it), a pipeline rule, not the state after reset.
- **Re-tested, status unaffected, locators re-anchored** (old text line N is new text line N+1):
  G-028 (`ANSWERED`, `:56`) — old `:776`, `:1636`, `:1647`, `:5788-5791` carry no mark; new `:777`,
  `:1637`, `:1648`, `:5789-5792`; CALL's `K^{1} and PC` and its note are new `:1644-1646`. E-001
  (`RESOLVED`, `SOURCE-ERRATA.md:128`) old `:1854` → new `:1855`. E-016 (`CONFIRMED`, `:391`) — none
  of its cited lines carries a mark; each is +1. E-024 (`CONFIRMED`, `:758`) old `:3367` → new
  `:3368`. E-034 (`CONFIRMED`, `:1009`) old `:5191` → new `:5192`. E-039 (`CONFIRMED`, `:1140`) old
  `:397` → new `:398`. E-036 (`CONFIRMED`, `:1059`) cites two footnote paragraphs whose leading number
  was fused (old `:1671`, `:5174`); its quotes leave the number out, so they stand; new `:1672`
  (`^{2} +1 clock cycle if target address isn't long-aligned in Hub RAM.`) and `:5175`
  (`^{1} +1 if crosses hub long`), and the marked rows show note 2 on both clock counts of all four
  CALLA / CALLB rows (new `:1667-1670`).
- **New errata or gaps:** none. Each of the 229 marks reads as a note of its own table or paragraph.

**What this section does not certify.** That nothing else in the old captures is wrong. The
fusion audit and the heuristics cover superscript runs and values that look like fused footnotes;
the form check covers the form, not each value.
