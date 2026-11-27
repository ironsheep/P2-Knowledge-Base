# Spin2 v55 Documentation — Complete Extraction Audit

**Source:** Parallax Spin2 Language Documentation **v55** (dated 2026-05-07)
**Files:** `Parallax Spin2 Documentation v55.docx` (6.7 MB, primary) · `…- Google Docs.pdf` (58 pp, reference)
**Authority:** 🏆 AUTHORITATIVE — and the **matched-compiler edition** (pnut-ts `v1.55.0` is ratified against PNut v55, so this spec text matches our ground-truth compiler).
**Ingested:** 2026-06-10 via the `ingest-source` skill (first run).
**Type:** **Delta / update ingestion** over the prior baseline **v51a** (the doc's v51, 2025-04-02). Delta = editions **v52 → v55**.

---

## Extraction results

| Pass | Result |
|------|--------|
| **1 — Content** | `spin2-v55-text.txt` — 204,468 chars / 1,740 lines, tables preserved as pipe-delimited rows (DOCX literal-char stream; no column-bleed). |
| **2 — Code examples** | `assets/code-20260610/` — 952 monospace blocks; **169 substantial (≥3-line)** written; **29 compile clean** under pnut-ts v1.55.0; remainder are illustrative *fragments* (partial DAT/VAR/PUB needing object context, version-gated struct snippets missing directives) + a few prose blocks mis-swept by font detection. **Whitespace fidelity confirmed faithful from DOCX.** |
| **3 — Images** | `assets/images-spin2-v55-20260610/` (24 PNG/GIF) + `image-catalog.md` — lossless from DOCX `word/media/`; **0 black/failed extractions**; each mapped to its doc heading/caption. Figures are DEBUG-display screenshots + FIELD-POINTERS diagrams. |
| **6 — Cross-source conflict audit** | 7 delta features boundary-probed vs pnut-ts v1.55.0. See below. |

## Code-fidelity note — `...` line-continuation (verified, no loss)

`...` (three ASCII periods) is a Spin2 **line-continuation** marker (added v37: "ignore rest of line, continue parsing on the next"). Word/Docs auto-correct can fold a literal `...` into `…` (U+2026), which the compiler rejects (`Unrecognized character $2026`). **Checked for v55:** all real `...` continuations survived intact as ASCII (15×); all 11 `…` (U+2026) are genuine **prose elision** (none at a code line-end) → **no code example was missed or broken.** Rule now encoded in the `ingest-source` skill (normalize auto-correct substitutions; validate-then-filter prose noise).

## Conflict-audit outcome (delta = the whole value — features were already in the KB → no gap-fill)

| Feature | Edition | Verified gate | Verdict |
|---------|---------|---------------|---------|
| `ENDIANL(long)` | v52 | `{Spin2_v52}` (enforced) | ✅ correct in `endianl.yaml` |
| `ENDIANW(word)` | v52 | `{Spin2_v52}` (enforced) | ✅ correct in `endianw.yaml` |
| `OFFSETOF(struct.member)` | v53 | `{Spin2_v53}` (enforced) | ✅ correct in `offsetof.yaml` |
| struct bitfields | v54 | `{Spin2_v45}` enforced (`v54` = intent) | ✅ correct in `struct-bitfields.yaml` |
| `MOVBYTS(long, pattern)` | v52 | **none** (NOT enforced) | ⚠️ **F-100** — gating field ambiguous |
| `DEBUG_END_SESSION` | v52 | `{Spin2_v52}` | ❌ **F-099** — fabricated runtime behavior |
| `NEXT`/`QUIT` level | v52 | **none** (NOT enforced) | ❌ **F-098** — `NEXTN`/`QUITN` fabricated; range 1-16→**1-15**; semantics inverted (5 files) |

**Key lesson:** "introduced in edition vNN" ≠ "enforced `{Spin2_vNN}` gate." Three features (MOVBYTS, NEXT/QUIT level, struct-bitfields-v54) carry an edition-of-introduction label that is **not** a compiler-enforced gate — the boundary-probe must distinguish the two. Findings routed to `engineering/operations/P2KB-CORRECTION-FINDINGS.md` (F-098..F-100) for the YAML head.

## Completeness / gates

- ✅ Content extracted (text + tables)
- ✅ Code extracted + compiler-validated (continuation hazard cleared)
- ✅ Images extracted + cataloged (0 failures)
- ✅ Delta conflict audit complete; gates compiler-verified; conflicts routed
- ⬜ Gap-fill: **none required** (all v52–v55 features already present in KB)
- ➡️ Supersession: v55 becomes the authoritative Spin2-language edition over v51a (see `DOCUMENT-LINEAGE.md`).

**Completeness: 100% for the delta scope** (the prior v51a full extraction stands; this pass adds the v52–v55 reconciliation + the matched-compiler authority).

## Cross-Source Q&A ledger (pass 6 — all three legs)

Per the corpus-accumulation model: each ingested source *answers* some prior open questions and *opens* new ones. v55's effect on the corpus-wide knowledge state:

### Questions ANSWERED (prior holes v55 closes)
- **"Complete operator precedence table (16 levels)"** (`gaps-consolidated.md #7`) → **CLOSED.** v55 carries the full structured precedence spec — Var-Prefix/Var-Postfix/Address/Unary/Binary/Ternary/Assign sub-tables with Term-Priority & Assign-Priority columns (`spin2-v55-text.txt:409-494`).
- **"All floating-point operators"** (`#7`) → **CLOSED.** Full ladder present (`POW LOG2 EXP2 LOG10 EXP10 FSQRT FABS ROUND TRUNC`) with a dedicated Floating-Point-Operator column. (`gaps-consolidated.md` annotated; Spin2-language coverage 70%→85%.)
- **Field pointers** (`^@variable` / `FIELD[ptr]`) — v55 has a dedicated section (`:871-875`) + the `^@` precedence-table row (`:422`); strong material to confirm KB coverage against.

### Questions RAISED (new holes v55 opens)
1. **Does `pnut-term` (the DEBUG host) implement the `DEBUG_END_SESSION` runtime?** The compiler is verified (recognizes/gates/value-27); the side-effects (close DEBUG.LOG, close PNut `-rd`, P2 continues) live in the terminal host — unverified, and the AI-dev loop depends on them.
2. **KB-wide edition-vs-enforced-gate sweep.** The v55 audit found 3 entries treating an "introduced-in-vNN" label as an enforced gate (F-098/F-100 + the MOVBYTS class). How many *other* KB YAMLs carry `minimum_version`/`introduced_in` labels that need a boundary-probe to confirm whether the gate is actually enforced?
3. **Is the AI-assisted-development DEBUG workflow captured?** v55 documents a whole loop (`DEBUG_END_SESSION` + DEBUG.LOG + `PNut -rd`) — a new usage-pattern coverage area for the KB/manuals.

### Conflicts (leg 1 — done in the delta audit)
3 routed to the corrections register (F-098/099/100); 4 features confirmed correct. See above.

---

## Extraction defect — a table cell split across Word runs (found 2026-08-27, «#326»)

**`spin2-v55-text.txt:1713` and `:1738` render the XI-input-plus-PLL clock mode's `%CC_SS` value as
`01_1 1`. The true value is `%01_11`.** The space is ours, not Parallax's.

**Evidence, from `word/document.xml` of `Parallax Spin2 Documentation v55.docx`:**

| Check | Result |
|---|---|
| `01_11` as a whole run | **0 occurrences** |
| `01_1` immediately followed by a separate `1` run | **2 occurrences** — the two places the table appears |
| every other `%CC_SS` value (`10_11`, `1x_11`, `1x_10`, `01_10`, `00_01`, `00_00`, `10_10`) as a whole run | present, 1–3 occurrences each |
| the literal string `01_1 1` anywhere in the DOCX | **0 occurrences** |

So this is one cell split across two Word runs, it is the **only** one of the nine so split, and our
extractor joined the runs with a space. **Not a SOURCE-ERRATA item** — the source document is
correct; the defect is in our capture.

**Consequence, and why this is recorded rather than left.** The shipped KB deliberately carries the
correct `%01_11` (`deliverables/ai/P2/guides/pasm2-getting-started.yaml`,
`file_structure.clock_setup.declaration_combinations`), which means the KB and this extraction
**disagree on purpose**. Without this note a later reconciliation pass would "fix" the KB to match
the text and introduce a bit pattern that does not exist. See F-378 — it is no longer in
`engineering/operations/P2KB-CORRECTION-FINDINGS.md`; its current home is given under
*Re-extraction 2026-11-27*, item 4, below.

**Owed to the ingestion head:** the run-joining rule in the DOCX walker inserts a separator at run
boundaries inside a cell. Whether other tables in this or other sources are affected has **not**
been measured — this was found by reading one value, not by a sweep. *(For this source the sweep is
below.)*

---

## Re-extraction 2026-11-27 — the run-join sweep and the new capture

**Why.** The 2026-06-10 capture joined the runs of a paragraph or cell with a separator. The
defect above was found by reading one value; this section measures the whole class in this
document and replaces the capture.

### 1. The tool — `engineering/tools/validation/audit-docx-run-join.py`

**Question.** At every run boundary inside a paragraph or cell, does the capture show a separator
where the DOCX holds none (or none where the DOCX holds one)?

**Method.** It parses `word/document.xml` itself and does not import the walker. Every `w:p`
(`root.iter`, so body, table cells, nested tables and text boxes) has the printed text of its runs
joined and whitespace collapsed; between each two visible characters is a *gap*, which holds
whitespace or not and holds a run boundary or not. The paragraph is then searched for in the capture
(whitespace collapsed; `--decode-entities` for the old capture, which carries `&amp;`, `&lt;`, `&gt;`,
`&quot;`), moving forward from the previous match, with the pattern being the paragraph's own text and
a free optional space at each gap that holds a boundary. The match shows, per such gap, whether the
capture has a space. A separator the DOCX does not hold is a hit; so is a join of a space the DOCX does
hold. A paragraph that cannot be found fails the run: it has not been checked. `--tokens` also writes
the capture as a one-token-per-line stream (entities decoded when asked, table pipes dropped,
whitespace collapsed; `--strip-markers` also removes the walker's structure markers).

**Coverage, reconciled.** The tool counts `w:p` elements itself (`root.iter`) and a second count, by
a different program, is the start tags of the unzipped `word/document.xml`
(`awk 'BEGIN{RS="<w:p[ >]"} END{print NR-1}'`; the file is one line, so `grep -c` cannot count them):

| | Count |
|---|---:|
| `w:p` elements, the tool | 6,200 |
| `<w:p>` / `<w:p ` start tags, the second count | 6,200 |
| paragraphs examined | 6,200 (equal) |
| &nbsp;&nbsp;no visible text | 1,145 |
| &nbsp;&nbsp;visible text, no run boundary between visible characters | 4,603 |
| &nbsp;&nbsp;with a boundary, found in the capture, in order | 452 |
| &nbsp;&nbsp;with a boundary, found out of order / not found | 0 / 0 |
| `w:r` elements | 7,357 |
| run boundaries between printed runs | 821, in 768 gaps between visible characters |

The same classes and counts are printed for both captures, since the DOCX is the one input.

**Control, first.** On the 2026-06-10 capture (`--decode-entities`) the tool exits 1 and lists
`01_1 1` (the DOCX reads `01_11`) at `spin2-v55-text.txt:1713` (table 109 r4 c3 p1, `w:p` 6066) and
`:1738` (table 112 r2 c2 p8, `w:p` 6179): both known places re-opened and found. Total **172 tokens,
231 gaps**, all of them a separator the DOCX does not hold; **0** joins of a DOCX space. The join
direction has no known instance and is not demonstrated by a control.

**The new capture.** `spin2-v55-text-2026-11-27.txt`, 5,748 lines, made with

```
python3 engineering/tools/extraction/docx_walk.py \
    "engineering/ingestion/sources/spin2-v55/Parallax Spin2 Documentation v55.docx" \
    --mark-superscript --text-form banner \
    --text-out engineering/ingestion/sources/spin2-v55/spin2-v55-text-2026-11-27.txt
```

On it the tool exits 0: **0 hits**, 6,200 of 6,200 paragraphs examined, 0 not found. The DOCX holds no
superscript run (`audit-docx-superscript-fusion.py`), so `--mark-superscript` marks nothing.
`docx_walk.py` was not changed for this run.

**Form.** Before the real run the DOCX was rendered unmarked in each form and compared with the old
capture (marker counts, `grep -c`). The tagged form adds 114 `### [Style]` lines, 247 `[[...]]` lines
and writes ` / ` between a cell's paragraphs (1,618 standalone `/` tokens against the old capture's
116), which no marker rule can strip because a real ` / ` is content. The banner form adds only
line-anchored markers (2,039 lines of `=== TABLE ===`, `--- table ---` and `[tN rRcC]`), writes a
cell's paragraphs on separate lines (the same tokens as the old capture's space), and is strippable
without touching content. The banner form was chosen; the old file's own form is a third form (tab-led
rows, entities) that neither renders.

### 2. Hits on the old capture

172 tokens, 231 gaps; each reads `joined` in the DOCX and `separated` in the old capture. Every one is
listed by `python3 engineering/tools/validation/audit-docx-run-join.py "<docx>" spin2-v55-text.txt
--decode-entities` with its capture line, location, both readings and the text before and after it.
By what the split falls in:

- **A bit pattern, number or address range (6):** `01_11` as `01_1 1` (`:1713`, `:1738`); `$120..$1D7`
  as `$1 20..$1D7` (`:806`); `$000..$11F` as `$000.. $1 1F` (`:829`); `$120..$1D7` as `$120 ..$1D7`
  (`:556`); `~10,000` as `~ 10,000` (`:921`).
- **A method or constant name (5):** `LONGSWAP` as `LONG SWAP` (`:36`, `:146`, `:581`), `TASKCHK` as
  `TASK CHK` (`:39`), `TASKHALT()` as `TASK HALT()` (`:1675`).
- **A word in prose or a version-history row:** `Initializes`, `Switches`, `Returns`, `define`,
  `can`, `nested`, `Immediate`, `post-increment` … `post-set` (7 rows, `:414-420`), `v55` as `v 55`
  (`:4`) and the others in the list.
- **A space before or inside punctuation** (`PINLOW (` for `PINLOW(`, `END .` for `END.`, `ENCOD =`,
  `<filename_path> : <line_number> :error: <error_message>` ×9): the large remainder.

### 3. Served values

Each value-bearing wrong token was searched over `deliverables/ai/P2/` (a comparison, no edit;
`grep -rnF`): `01_1 1`, `$1 20`, `$1 1F`, `$000.. $`, `$120 ..`, `LONG SWAP`, `TASK CHK`,
`TASK HALT`, `BYTE SWAP`, `WORD SWAP`, `~ 10,000` and the word splits `I nitializes`, `S witches`,
`R eturns`, `p ost-`, `neste d`, `d efine`, `I mmediate`: **no hit**. The control in the same command
form finds the correct `hubset_cc_ss: "%01_11"` at `guides/pasm2-getting-started.yaml:79`. No
hit reached the served KB, so none is filed to the corrections register.

### 4. The pointer for the `%01_11` decision

The note above says *"See F-378 in `P2KB-CORRECTION-FINDINGS.md`"*. F-378 is no longer in that
register; it is in `engineering/operations/correction-sweeps/2026-10-05-register-reconciliation-P2KB-CORRECTION-FINDINGS-archive.md`,
heading at `:2045`, status `RESOLVED` (applied 2026-08-29, `:2079`). That entry is about the
`_CLKFREQ` range. The `%01_11` decision is not an entry of its own: it is that entry's paragraph
*"Related, and it must not be silently "corrected" back"*, `:2071-2077`, which says the shipped KB
deliberately carries `%01_11` where this extraction read `01_1 1`. A search of the register, its
archives and `SOURCE-ERRATA.md` / `KNOWLEDGE-GAPS.md` for `01_11` finds no other record of the decision
(`grep -rn -F 01_11` over `engineering/operations/` and the two ingestion registers).

### 5. A second witness for the two `01_11` cells, and for the DOCX's text the PDF lacks

The PDF (`pdftotext -layout`, one command) prints `01_11` in both places: the Clock Setup table
row (XI-input-plus-PLL, `_xinfreq = 32_000_000`) and the ASMCLK table row, each written with its
value as one string.

The DOCX holds **tracked changes** the PDF does not show: 5 insertions with printed text and 2
deletions (`w:ins` / `w:del`, dated 2025-10-23 to 2026-06-08; the document's own date is 2026-05-07).
The walker takes inserted text and ignores deleted text, so both
captures carry the inserted text and the PDF does not:

| New capture line | Reads | Inserted by, date | In the PDF |
|---|---|---|---|
| `:3` | `Spin2 Language Documentationw` | Ross Higson, 2026-05-28 | no (`Documentation`) |
| `:27` | `v35f—----------` | Anonymous, 2026-05-23 | no (`v35f`) |
| `:2491` | `… return true (-1) or false (0).lstring` | Anonymous, 2026-03-13 | no |
| `:2496` | `… longs at HubAddr.=??` | Anonymous, 2026-06-08 | no |
| `:3538` | `that a bytecode is needed to read the variable 'i', and then three obligatory bytecodes make up the actual DEBUG() command.` | Glen Wilson, 2025-10-23 | no |

These are not run-join defects (the new capture reads what the DOCX holds). None of the four
stray strings is in the served KB (`grep -rnF` over `deliverables/ai/P2/`).

**How they are read (2026-11-27).** They are reviewers' tracked insertions, not accepted into the
document Parallax published: the PDF does not carry them. They are therefore neither an erratum (the
published document holds no such text, so there is nothing for Parallax to fix) nor a gap. **Do not read
the five lines above as Parallax's text;** where they matter, the PDF is the witness. The old capture
also carried the text of the two tracked **deletions** (`w:delText`), which the new capture rightly
drops (§6).

### 6. Parity

Token streams, both made by the tool: old `spin2-v55-text.txt` with `--decode-entities`, new
`spin2-v55-text-2026-11-27.txt` with `--strip-markers`: **29,725** tokens and **29,472**. The difference
that the 231 repaired gaps account for is 231; the remaining 22 are not explained by the hit list and are
read from the diff of the two streams.
**Parity result (arbiter, 2026-11-27).** `diff` of the two streams: 171 hunks. Each hunk was tested by
joining its old tokens and its new tokens: **164 rejoin to the same text** (a separator removed, the
run-join repairs above). The other 7, each read at the DOCX (`word/document.xml`):

| Hunk | Old stream | New stream | Read at the DOCX | Verdict |
|---|---|---|---|---|
| 3 deletions + 1 insertion, 124 tokens | three code tables (`symbol1 DITTO …`, `PUB go() … ORGH …`, `IF_C DEBUG …`) inside the cells of the version-history table | the same 124 tokens after that table | they are **nested tables** in body table 6; the banner form writes a nested table after its parent, the old capture inside its cell | form, not loss: same tokens, nested-after-parent order |
| `{ ALIGNW ALIGNL }` / `{ALIGNW\|ALIGNL}` | separators around `\|` (the stream drops a standalone pipe) | joined | hit 48 of the run-join list (`:288`) | listed repair |
| 21 tokens, *"that a bytecode is needed to read the variable 'i', and then three obligatory bytecodes make up the actual DEBUG() command."* | present twice | present once (new `:3538`) | one copy is `w:delText` (a tracked deletion), the other a tracked insertion | the old capture carried deleted text; the new is right |
| `133351 333375` (old `:1067`) | present | absent | `wp:posOffset` values of a drawing anchor, not text | the old capture leaked layout numbers; the new is right |

**No difference is a loss in the new capture.** Nested tables in the banner form carry no in-cell
pointer; a reader of a version-history row finds its code table directly after the table.

### 7. Gates

- **Digit density** (`audit-extraction-digit-density.py engineering/ingestion/sources/spin2-v55`,
  2026-11-27, the first result recorded for this source): `CLEAN 2 artifact(s)` — old
  `spin2-v55-text.txt` 61.8 % (983 of 1,590 substantive lines), new `spin2-v55-text-2026-11-27.txt`
  77.2 % (3,285 of 4,257; the banner form writes one cell per line, so more lines are substantive).
  `--all`: CLEAN 73, up from 72 by the new capture. The tool's caveat applies: it detects total
  numeral loss only.
- **Hygiene / row-artifacts / kb-pending:** unchanged by this pass (no register entry, no served
  value).

### 8. Supersession

`SUPERSEDED-BY-2026-11-27-REEXTRACTION.md` in this folder names `spin2-v55-text-2026-11-27.txt` as the
current file and marks `spin2-v55-text.txt` *do not read*; the old file is not moved (92 files under
`engineering/` name it) and not edited. Its table maps each line the registers cite to the new file.

### 9. Gap ledger and errata, this source

- **Moved OPEN→ANSWERED:** none. Re-extraction changes separators only.
- **Re-tested and left open:** no `KNOWLEDGE-GAPS.md` row cites `spin2-v55-text`; none re-tested.
- **Locators re-anchored, status unaffected:** the entries of `SOURCE-ERRATA.md` that cite the old capture
  keep their status; their lines move as the SUPERSEDED-BY table gives: E-004 / E-010 (the drive-high
  rows), E-011 (`:1144`), E-018 (`:459`, `:457-460`), E-019 (`:783`, `:92-100`, `:116`), E-020 (`:166`),
  E-021 (`:418`, `:413`), E-022 (`:59`), E-023 (`:913`, `:1006`), E-028 and E-031 (`:313`).
- **New errata or gaps:** none. The tracked insertions of §5 are unaccepted reviewer edits absent from
  the published PDF, so the register test files them nowhere; §5 records how to read them. No run-join
  hit changes a served value (the served KB carries `%01_11`).
