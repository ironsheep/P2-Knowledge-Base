# P2 Instructions v35 (Rev B/C silicon) — row-level reconciliation, audit of record

**Source:** `P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` (this folder; 515 physical lines,
**492 records**: one header record and **491 instruction rows**). Trust: a trusted source (its own
dashboard row; ruling 2026-11-25). Earlier audit: `pasm2-spreadsheet-audit.md` (2025-08-14) checked
counts and categories only; this audit checks every row's encoding, operand forms and flag effects.

**Method, in one command** (re-runnable whenever any of the three sources is revised):

```
python3 engineering/tools/validation/reconcile-instruction-csv.py --out <report.md> --served-yaml
```

The tool's docstring states its question, its inputs, its normalisation and its control. It reads
three captures and writes nothing but the `--out` report. `--served-yaml` reads `deliverables/ai/P2/`
only to find whether a disagreeing encoding reached served YAML.

| Role | File read | Part read |
|---|---|---|
| Subject | this folder's CSV | all 491 records, parsed with the `csv` module; the CSV line quoted is the line a record starts on |
| Witness (a) | `sources/silicon-doc/silicon-doc-text.txt` (the 2026-08-26 DOCX capture) | every line starting `EEEE <7> <3> <9> <9>` (406 lines: the main list `:5004-5428`, the branch overview `:681-718`, the FIFO and hub overview `:3026-3145`), the alias list `:5435-5496`, the MODCZ constants `:5503-5534`, Table 6 `:291-331`, the branch sentence `:711` |
| Witness (b) | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt` (banner form; the file `SUPERSEDED-BY-2026-11-27-REEXTRACTION.md` names as current) | 173 opcode tables of the master table (`:811-4458`), the Conditions table `:1981-2033`, the Modifier Symbols table `:2856-2889`, IN BRIEF `:4460-5802`, the R legend `:781` |

Not read, by instruction: `p2-documentation.txt`, `instruction-encodings-for-verification.md` (the
superseded PDF-era capture and a file built from it), the old PASM2 text and the other files that
note lists as carrying fused footnote digits. The Silicon Doc is not compared with the PASM2 Manual:
each is compared with the CSV, in its own terms.

## Result

| | |
|---|---|
| CSV instruction rows parsed (header excluded) | **491** (instruction rows 409, instruction-prefix rows 50, MODCZ operand rows 32); no non-numeric record |
| **Matched** | **370** |
| **Unmatched** | **121** (reason below) |
| matched + unmatched | **491**, equal to the parsed count |
| Rows with the Alias column = `alias` | 99 (instruction 49, instruction-prefix 34, MODCZ operand 16) |
| Instruction alias rows reproduced by a Silicon Doc alias line | 48 of 49 (the 49th, `GETRND WC/WZ/WCZ`, is carried by the main row `GETRND {D} {WC/WZ/WCZ}`, `:5257`) |
| Alias rows reported as a conflict | 0 (a prefix or MODCZ alias row shares its primary's encoding in the CSV itself: 0 exceptions) |
| CSV-only rows (no counterpart in either document) | 0 |
| Disagreements | encoding 4, operand/flag form 2, key-table legend 1 (E-026) |

A row is **matched** when every document expected to carry its class has a counterpart: instruction
rows, the Silicon Doc (row or alias line) and the PASM2 opcode tables; prefix rows, the PASM2
Conditions table (the Silicon Doc's Table 6 defers to the spreadsheet itself, `:295`); MODCZ operand
rows, the Silicon Doc constants and the PASM2 Modifier table. A matched row can still carry a
disagreement; the disagreements below are the whole list. All 50 prefix rows and all 32 MODCZ rows
match, and all 82 agree on their 4-bit values.

**Unmatched: all 121 are missing from the PASM2 Manual's opcode tables, none from the Silicon Doc.**
The manual's master table has pages for 240 mnemonics; 117 CSV instruction mnemonics (119 rows) have
no page, only a row in the IN BRIEF tables (at the line shown by the tool's report), and two unnamed
rows (CSV rows 213 and 214, `<empty> {#}D,{#}S`, lines 237-238) are in no table of the manual at
all; the Silicon Doc lists both (`:5201`, `:5202`). By class:

| Class | CSV rows (order number) |
|---|---|
| Math and Logic | CRCBIT 131, CRCNIB 132, MOVBYTS 136, SPLITB 381, MERGEB 382, SPLITW 383, MERGEW 384, SEUSSF 385, SEUSSR 386, RGBSQZ 387, RGBEXP 388, XORO32 389, LOC 407 |
| Pixel Mixer / colour | MULPIX 142, BLNPIX 143, MIXPIX 144, SETPIV 338, SETPIX 339, SETCY 333, SETCI 334, SETCQ 335, SETCFRQ 336, SETCMOD 337 |
| Hub RAM | WMLONG 148, RDBYTE 152, RDWORD 153, RDLONG 154, POPA 155, POPB 156, WRBYTE 221, WRWORD 222, WRLONG 223, PUSHA 224, PUSHB 225 |
| Hub FIFO | RDFAST 226, WRFAST 227, FBLOCK 228, RFBYTE 250, RFWORD 251, RFLONG 252, RFVAR 253, RFVARS 254, WFBYTE 255, WFWORD 256, WFLONG 257, GETPTR 328 |
| Smart pins | RQPIN 149, RDPIN 150, WRPIN 217, WXPIN 218, WYPIN 219, SETDACS 263, SETSCP 400, GETSCP 401 |
| Lookup RAM | RDLUT 151, WRLUT 220, SETLUTS 332 |
| Branch | RESI3..RESI0 158-161, RETI3..RETI0 162-165, REP 233, JMP D 317, RET 319, RETA 321, RETB 323, JMPREL 324, SKIP 325, SKIPF 326, EXECF 327, JMP #A 402 |
| Streamer | XINIT 229, XSTOP 230, XZERO 231, XCONT 232, SETXFRQ 264, GETXACC 265 |
| CORDIC | QMUL 235, QDIV 236, QFRAC 237, QSQRT 238, QROTATE 239, QVECTOR 240, QLOG 248, QEXP 249, GETQX 258, GETQY 259 |
| Hub control | HUBSET 241, LOCKNEW 244, LOCKRET 245, LOCKTRY 246, LOCKREL 247 |
| Events / interrupts | SETPAT 215, SETSE1..SETSE4 267-270, TRGINT1..3 304-306, NIXINT1..3 307-309, SETINT1..3 310-312, GETBRK 329 |
| Miscellaneous | GETCT 260, GETRND 261 and 262, WAITX 266, SETQ 313, SETQ2 314, PUSH 315, POP 316 |
| Unnamed | `<empty>` 213 and 214 (not in the PASM2 Manual at all) |

The 370 matched rows are listed, with the Silicon Doc and PASM2 lines each matched to, in the tool's
report (the `Matched rows` table); that report is the per-row record, regenerated by the command above.

## Control

The errata register already holds two disagreements with the CSV as a witness. The run lists both:

| Entry | Reproduced as | Where |
|---|---|---|
| E-027 (CONFIRMED, `SOURCE-ERRATA.md:828`) | encoding disagreement, CSV `1101011 C0L DDDDDDDDD 000000111` (CSV row 247, line 271) against the Silicon Doc's `00L` | `silicon-doc-text.txt:5239`, the only Silicon Doc LOCKREL row (found by scanning the Silicon Doc, not through the join) |
| E-026 (CONFIRMED, `SOURCE-ERRATA.md:800`) | legend disagreement, CSV row 402 (line 426) "If R = 1 …" = relative against Table 6's `0: … relative` | `silicon-doc-text.txt:314`; the same document's branch sentence `:711` (R=1 relative) and the PASM2 legend `:781` (`1 = address is relative`) agree with the CSV, as E-026 says |

E-026 and E-027 are linked, not re-filed. The CSV line numbers the tool derives match E-026's
(`…csv:426-431`) and E-027's (`…csv:271`), which confirms the record-to-line mapping.

**The control can fail.** Run with a deliberately wrong join key, the tool exits 1 with `CONTROL FAIL`:
`--break-join mnemonic` (no instruction row joins: matched 50, unmatched 441, no disagreement, neither
entry reproduced) and `--break-join shift` (each row joins its neighbour's mnemonic: matched 338, unmatched 153, 631
spurious encoding disagreements, 78 form and 15 clocks; E-027 not reproduced, so the control fails,
though E-026's legend check, which does not depend on the mnemonic join of every row, still shows). The prefix rows join on their own symbol table, so 50
rows still match under the first; only the instruction-row join and the MODCZ constants are broken.

## Disagreements and proposed SOURCE-ERRATA entries

Filed 2026-11-27 in `SOURCE-ERRATA.md`, each with its sides, finding and *Reached our KB?*:

| Filed | Disagreement |
|---|---|
| E-041 (`CONFIRMED`) | the PASM2 Manual's JNCT3 opcode row repeats JNCT1's Dest `000010001` (Silicon Doc and CSV: `000010011`) |
| E-042 (`CONFIRMED`) | the PASM2 Manual prints DIRZ / DIRNZ with FX `CZI` (every other source and DIRx row: `CZL`) |
| E-043 (`CONFIRMED`) | the PASM2 Manual's IN BRIEF gives ALTB's two-operand syntax twice and omits `ALTB D` |
| E-044 (`CONFIRMED`) | the PASM2 Manual's Conditions table: `IF_NOT_00` (`%1110`) described as "C clear and Z clear"; `IF_NC_OR_NZ`'s parenthesis reads "C = 1"; found in passing, outside the compared columns (the CSV's prefix rows carry the right descriptions, `…Sheet1.csv:482`, `:456`) |


### Recorded as a property of the draft (omission, not a value conflict) — the master table's opening claim

`pasm2-manual-text-2026-11-27.txt:812` says *"All elements (symbols) of the PASM2 language are listed
below either in alphabetical order or grouped within a category …"*. 117 instruction mnemonics have no
page (the Unmatched table above); IN BRIEF and the reserved-word list (`:6099` and following) do name
them. The document's status is PRELIMINARY draft (`SUPERSEDED-BY-2026-11-27-REEXTRACTION.md:12-14`),
so it is recorded here as a property of the draft, not filed (2026-11-27): it is an incompleteness of a
preliminary document, not a value it states wrongly. A reader looking for one of the 117 in the manual
reads IN BRIEF or the CSV.

### Not errata: notation differences between the documents

| Where | Difference | Why not an erratum |
|---|---|---|
| PASM2 `:1440`, `:1467` (AUGD, AUGS) | the opcode rows spell the augment bits `11111DD DDD DDDDDDDDD DDDDDDDDD` and `11110SS SSS SSSSSSSSS SSSSSSSSS`; the CSV and Silicon Doc spell them `n` / `N` | the same 23 free bits; the five fixed bits agree |
| Silicon Doc `:5257` | `GETRND {D} {WC/WZ/WCZ}` in one line; the CSV has two rows (`GETRND D {WC/WZ/WCZ}`, and the alias `GETRND WC/WZ/WCZ` with L = 1 and D = 0) | the line carries both forms with L as `L`; the CSV makes the flag required in the no-D form and the Silicon Doc does not say |
| Silicon Doc `:5424`, `:5425` | `CALLD register,#{\}A`, `LOC register,#{\}A` | the overview rows `:717`, `:718` spell the operand `PA/PB/PTRA/PTRB`; same bits |
| all three | `Dest`/`D`, `Src`/`S`, `{#}S`/`S/#`/`S/#rel9`, `{#}S/P`/`S/#/PTRx`, `\|` and `/` | normalised before the forms are compared (listed in the tool's docstring) |

Encodings shared by rows **not** marked alias are a design fact, not a conflict: TESTB/TESTBN and
BITL..BITNOT (eight encodings), TESTP/TESTPN and DIRL..DIRNOT (eight); the tool lists them.

### Footnote marks (the PASM2 capture)

104 opcode-table rows carry a `^{…}` mark; 103 are matched to a CSV row and all 103 agree on encoding
and clocks once the mark is removed (the 104th is the JNCT3 row above). Four rows carry the mark in
the Clocks cell (CALLA and CALLB, `:1667-1670`, `5–12^{2} / 14–32^{2}`), and all four agree with the CSV's
`5...12 *` / `14...32 *`. The tool refuses a capture that is not in banner form.

### Secondary comparisons

- **Clocks** (8-cog columns, Cog/LUT and Hub, `same` resolved, footnote marks removed): the opcode
  tables and IN BRIEF agree with the CSV on every matched row; no clocks disagreement.
- **IN BRIEF descriptions:** 402 of 406 rows read word-for-word as the CSV's description; the four that
  differ are ALTB (E-043), GETQX and GETQY (the footnote marker, `*` in the CSV, `^{1}` in the
  manual) and COGATN (the CSV's *"corresponging"* against the manual's *"corresponding"*). **The IN
  BRIEF tables are a copy of the CSV, so they are not an independent witness for wording.**
- **Flag meaning** (the CSV's `C =` / `Z =` clauses against the opcode tables' C Flag / Z Flag columns)
  was tried and **not used**: the two documents word the same facts differently (279 of 283
  comparable rows differ as strings, for example `borrow of (D - S)` against `Unsigned (D < S)`), so a
  string comparison separates nothing. The C, Z, L, I bits, the `{WC/WZ/WCZ}` effect sets and the
  required/optional braces were compared on all rows.

## Existing register entries touched

| Entry | Relation |
|---|---|
| E-026 (CONFIRMED, `SOURCE-ERRATA.md:800`) | reproduced by the control; linked |
| E-027 (CONFIRMED, `SOURCE-ERRATA.md:828`) | reproduced by the control; linked |
| E-036 (CONFIRMED, `SOURCE-ERRATA.md:1060`) | cites `pasm2-manual-text.txt:1671` and `:5174`; in the current capture the same sentences are `pasm2-manual-text-2026-11-27.txt:1672` (*"+1 clock cycle if target address isn't long-aligned in Hub RAM."*) and `:5175` (*"+1 if crosses hub long"*). The CSV carries the second wording (its `*` footnote, header cell). Not re-filed; its locators want re-pointing |
| E-025 (CONFIRMED, `SOURCE-ERRATA.md:782`) | the CSV, as witness, still has no SETB row; unchanged |

## Gap ledger — both halves (`KNOWLEDGE-GAPS.md`) and errata (`SOURCE-ERRATA.md`)

**Rows moved OPEN → ANSWERED by this pass: none.** No open gap row concerns an instruction's encoding,
operand form or flag effect.

**Rows re-tested and deliberately left as they stand** (what was read, and why it fell short):

| Row | Read | Result |
|---|---|---|
| G-024 (ANSWERED 2026-10-09; SETS/SETD/SETR pipeline delay) | CSV rows 124-126 (SETR, SETD, SETS), description and clocks | no statement of the delay or of a hazard; searched the CSV for `pipeline`, `hazard`: one hit, TJV's description (line 204), unrelated. Row unchanged |
| G-028 (ANSWERED 2026-10-10, EF-094; 9th hardware-stack push) | CSV Stack R/W column (`Push`/`Pop`, for example rows 315, 316, 318, 319, 410) and the `8-level`/`eight`/`overflow` search | the column names the action, not the depth or the overflow behaviour. Row unchanged |
| G-016, G-017 (RELOCATED → E-001, E-002) | CSV rows 94-95 (ROLBYTE) | the CSV carries only `ROLBYTE D,{#}S,#N` and `ROLBYTE D`, as E-002 states; confirms, nothing to add |
| G-025 (ANSWERED 2026-10-09) | CSV row 44 (BITC) | already cites the CSV; unchanged |

OPEN rows G-030 to G-042 (boot timing, USB, streamer pads, Spin2 literals, DEBUG packed data and the
rest) concern subjects the instruction CSV does not state; none was moved.

**Errata** filed from this pass: E-041, E-042, E-043, E-044;
linked, not re-filed: E-026, E-027 (and E-036's locators noted above). **Corrections register:** none
owed: every disagreement that reached served YAML is already flagged there as a source variant, with
the CSV and Silicon Doc value as the served one.

## Served YAML (read-only comparison)

| Disagreement | Served YAML | Verdict |
|---|---|---|
| E-027 LOCKREL | `language/pasm2/lockrel.yaml:4` `C0L`; `architecture/locks.yaml:119`, `:170` `C0L`; `locks.yaml:124`, `:177` give the Silicon Doc's `00L` as `encoding_conflict` text ("Parallax's documents also give …") | served value follows the CSV; the variant is labelled; no correction |
| JNCT3 | `jnct3.yaml:35` `000010011`; the manual's variant labelled `:42`, `:60` | follows the CSV; no correction |
| DIRZ / DIRNZ | `dirz.yaml:4`, `dirnz.yaml` `CZL`; variant labelled | follows the CSV; no correction |
| ALTB | `altb.yaml:14-15` both syntaxes | not carried |
| IF_NOT_00, IF_NC_OR_NZ | `instruction_encoding_key.yaml:107`, `conditional_execution.yaml:120` | not carried |

## Digit-density gate

`audit-extraction-digit-density.py` on the CSV, named by path (a folder run does not collect a `.csv`),
2026-11-27: `CLEAN 1 artifact(s)` — 501 of 506 substantive lines carry a digit, 99.0 %. The gate is a smoke alarm for total numeral loss, never a
certificate of completeness; this audit's own completeness claim rests on the row counts above (491
parsed = 370 + 121) and the control, not on the gate.

## Limits of this audit

- The Silicon Doc and PASM2 captures are text extractions; the PASM2 Manual's superscripts are the
  `^{…}` marks described above. No rendered page was read for any row; a disagreement is a difference
  between two text captures, and each one listed here was read in all three files.
- Columns not compared: Register Write, Hub R/W, Stack R/W, "Next Inst Shielded from Interrupt", the
  16-cog clock columns (the PASM2 Manual gives one set of clocks), and the free-text description
  except as above.
- The `AUGS`/`AUGD` rows are compared on their five fixed bits.
