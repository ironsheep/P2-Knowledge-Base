# Topic 1 — instruction encodings and flags: pair results (task «#502», topic 1)

Staging only (git-ignored). The arbiter merges into `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md`
and allocates every E-ID and F-ID; `NEW-n` and `F-NEW-n` below are placeholders.

## Members and count

The matrix row T1 (head of the sweep file): silicon-doc 139, spin2-v55 20, p2-hardware-manual 25, p2-datasheet 33,
pasm2-manual 415, p2-instructions-csv 2, rom-booter 21; every other document 0. **k = 7, pairs = 7·6/2 = 21**, equal to
the matrix's 21. Pair results recorded below: **21**.

Short names used: **SD** Silicon Doc (`silicon-doc/silicon-doc-text.txt`), **v55** (`spin2-v55/spin2-v55-text-2026-11-27.txt`),
**HM** (`p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt`), **DS** (`p2-datasheet/p2-datasheet-text.txt`),
**PASM2** (`pasm2-manual/pasm2-manual-text-2026-11-27.txt`), **CSV** (`p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv`),
**ROM** (`rom-booter/rom_booter_v33_01j.lst`); all under `engineering/ingestion/sources/`.

## Scope of the facts compared

Topic 1's facts: encoding bits; operand forms; flag-effect sets (`WC/WZ/WCZ`, `ANDC/ANDZ`…, braces = optional); the
C/Z flag meanings; condition (`IF_x`, `_RET_`) and MODCZ codes; alias definitions; the encoding-key legend; the
instruction names. Operand bit fields that describe a subsystem's configuration word (streamer `D[31:16]`, smart-pin
`WRPIN D`, XBYTE `SETQ D`, GETBRK status bits, DDS/Goertzel `S[19:0]`) hit the topic-1 keywords but are each
topic's own facts (6, 10, 11, 12); they were read where they sit in a topic-1 passage and are not re-filed here.

## How each pair was compared

- **CSV × SD and CSV × PASM2:** `reconcile-instruction-csv.py` (re-run, report in the scratchpad): 491 rows parsed,
  370 matched + 121 unmatched = 491; disagreements: encoding 4 (E-027, E-041, E-042×2), form 2 (E-043; GETRND
  notation), legend 1 (E-026); control E-026/E-027 PASS. Prefix and MODCZ rows: all 82 agree on their 4-bit values.
- **SD × PASM2:** not compared by the tool; derived row by row from the two CSV joins (both joined on the same CSV row,
  mnemonic + form), so they differ exactly where one of them differs from the CSV (E-026, E-041, E-042, E-043), plus the
  prose facts read by hand (E-024, E-034, E-047).
- **DS × CSV:** the datasheet-table comparison script (method below). 407 Datasheet syntax lines; 407 of 407 match a
  CSV row on mnemonic + operand form + effect set; 406 of 407 CSV instruction rows (prefix, MODCZ-operand and the two
  unnamed rows excluded — the Datasheet table has none) have a Datasheet line of the same form; the one without is
  `ALTB D` (E-043, which already names the Datasheet). 406 of 407 CSV descriptions — which carry every C/Z clause —
  appear verbatim (whitespace collapsed) in the Datasheet table text; the one that does not is COGATN, the CSV's
  misspelling *"corresponging"* against the Datasheet's *"corresponding"* (no value differs). The Datasheet table has
  **no encoding column**: on encoding it is silent.
- **PASM2 opcode-table C Flag / Z Flag columns × CSV (and so DS):** the reconcile tool tried a string comparison and
  set it aside (audit `:143-147`). Read here by hand: every opcode-table row (`grep -n "^EEEE |\|^0000 |\|^1111 |"`,
  291 rows by `grep -c`) against the CSV description's C/Z clause, by meaning. All agree (e.g. `Unsigned (D < S)` = `borrow of
  (D - S)`; `Result is odd` = `LSB of result`; `limit enforced` = the FGE/FLE `C = 1` clause) except **TESTB / TESTBN
  (NEW-1)** and **SCA / SCAS's Z (an undecided fact; QUESTION 1)**.
- **ROM × the others:** twelve assembled words of the listing decoded by hand against the CSV, SD and PASM2
  encodings (the eleven `_RET_` lines the matrix lists, plus `:5345`): `:1339`/`:1561` `0d6c1e6f` MODZ `_set` wz;
  `:1354`/`:1607` `0d7de06f` MODCZ `_set,_clr` wcz; `:1410` `0d6c006f` MODZ `_clr` wz; `:1426` `0b6fb1ec` and
  `:2363` `0b6fc9f7` DJNZ (`1011011 01I`); `:1446` `0b03b1da` RDLONG (`1011000 000`); `:1620` `02978c01` CMPR wc
  (`0010100 101`, S = `$01`); `:1645` `0d647a48` OUTL # (`1101011 001 … 001001000`); `:1714` `0c0c0000` WRPIN #,#
  (`1100000 011`); `:5345` `f210640b` CMP wc (`1111 0010000 100`). Every word's condition field (`0000` = `_RET_`,
  `1111` = always), opcode, C/Z/I/L bits, D/S fields and MODCZ `cccc`/`zzzz` agree with the CSV rows (and the SD rows;
  the PASM2 opcode tables where it prints one: MODZ/MODCZ `:2846-2848`, DJNZ `:2206`, CMPR `:1764`, OUTL `:3213`,
  CMP `:1730`). The listing's smart-pin comment block (`:5929-5974`) reproduces the SD/HM/DS syntax lines.
- **Every other pair:** read at the passage, both sides, listed in the table.

### The datasheet-table comparison script (single use, scratchpad, never committed)

`/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5457fdd6-e5e1-40db-9cb9-d218adcb4b8c/scratchpad/502-t1/ds_table_compare.py`.
Method: the CSV is parsed with the `csv` module; each syntax cell is split into mnemonic, operand token, effect token.
The Datasheet table runs from the `PROPELLER 2 ASSEMBLY LANGUAGE (PASM2) IN BRIEF` heading that is followed by *Math and
Logic Instructions* (`:1387`; the contents-page entry is skipped) to `SYSTEM CHARACTERISTICS` (`:2111`). A column-0
upper-case line is a syntax line (mnemonic, operand token made only of operand symbols, effect token, then description
and, after 3+ spaces, the clocks cell); an indented line (indent 10-50) is description text; page furniture, headers and
footnote lines are skipped. Description fragments are joined in reading order (wrapped rows print part above and part
below the syntax line, so the joined stream reunites them). Join key: (mnemonic, operand, effects), exact. A CSV
description is *found* when it is a substring of the stream (the CSV's `*` mark also tried as the Datasheet's ` 1`).
Clocks are not compared (topic 2). **Control:** E-043's Datasheet row is reproduced (CSV `ALTB D` unmatched; DS
`ALTB D,{#}S` printed twice, `:1969`, `:1970`). **Limit:** the description test is a substring test, so a CSV
description that occurs under a different Datasheet row would also count as found; the form join is exact and is the
check of record.

## The 121 unmatched rows «#514» left

All 121 are rows with no PASM2 opcode table (119) or in no PASM2 table at all (the two unnamed rows, CSV rows 213-214,
`:237-238`). For them: **SD** — every one has an SD row or alias line and agrees on encoding and form (the tool compares
unmatched rows too), except LOCKREL (E-027, linked) and the GETRND notation (`:5257` `GETRND {D} {WC/WZ/WCZ}`, one line
for two CSV rows; the audit's *not errata* table; AGREE with a note: different precision). **PASM2** — prints no encoding
for any of them (silent on encoding); its IN BRIEF row has the CSV's form and clocks for all 119 named rows and the CSV's
description word for word except GETQX/GETQY (footnote mark `^{1}` for `*`); the unnamed rows: silent. **DS** — all 119
named rows have a Datasheet line of the same form with the CSV's description; the unnamed rows: silent. **ROM** — of the
121, the decoded words include RDLONG, WRPIN (agree). **No new conflict among the 121.**

## Pair table

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or "NEW-n" | Note |
|---|---|---|---|---|---|---|
| 1 | SD × v55 | CONFLICT | (a) a condition on the BRK used by DEBUG; (b) `_RET_` returns after the instruction; (c) RDPIN delivers a C flag | (a) v55:400 *"a condition has no effect, though an _RET_ will execute normally"* × SD:2491 *"The execution condition only gates the writing of the 8-bit code"*; (b) v55:2847, :2855, :2877 × SD:858-861, :897; (c) v55:2460-2461 × SD:3720-3721 | **E-063** (`CONFIRMED`, `SOURCE-ERRATA.md:1842`) | (b), (c) agree; v55's `Zval[31] = C flag` is the Spin2 method's packing, not a different PASM fact. E-063's primary topic is 10 (negative control); linked, not re-filed |
| 2 | SD × HM | CONFLICT | (a) LOCK syntax and C meanings; (b) CORDIC operand forms; (c) pin and smart-pin instruction lists; (d) RDPIN/RQPIN C = armed; (e) SETSCP D fields; (f) the USB-example mnemonic | (a) SD:3677-3680, :3684, :3688, :3700 × HM:626-629, :632; (b) SD:3321-3404 × HM:661-738; (c) SD:1977-1985, :3717-3722 × HM:771-776, :996-1006; (d) SD:4546 × HM:1458; (e) SD:4557 × HM:1465; (f) SD:4587 `WXPN` × HM:1490 `WXPIN` | **E-054** (`CONFIRMED`, `SOURCE-ERRATA.md:1635`) | (a)-(e) agree; (b) agree with each other — both print `D/#,S,#` on the same eight lines, the slip of E-047, which conflicts with the CSV/DS/PASM2 (pairs 12-14) |
| 3 | SD × DS | CONFLICT | (a) operand forms and effect sets of every instruction; (b) COGINIT S to PTRB; (c) COGATN D width; (d) the R bit; (e) CORDIC prose forms; (f) LOCK/COGID/SETPAT flag meanings; (g) instruction names | (a) SD:5004-5428 × DS:1392-2104 (both = CSV forms; transitive through the two CSV joins); (b) SD:395-398 × DS:1789; (c) SD:2020 (16-bit) × DS:682-692 (8 bits; its own table `:1854` D[15:0]); (d) SD:314-315 × DS:1725, :1748 (*"If R = 1 then PC += A"*); (e) SD:3333-3381 × DS:2013-2028; (f) SD:431, :3684, :3700, :2158-2161 × DS:1788, :1791-1797, :1909; (g) SD:2286-2287, :1705, :4587, :2856 × DS table | **E-034** (`:1146`), **E-017** (`:718`), **E-026** (`:936`), **E-047** (`:1475`); all `CONFIRMED` | (f) agree; SETPAT: DS *"Z selects =/!="* gives no 0/1 mapping, SD gives Z=0 `!=`, Z=1 `==` — different precision, AGREE with a note (read positionally, `=/!=` would be the opposite order; the DS does not say it is positional). (g) SD's ZCONT, SETXFREQ, WXPN, SETB are not in the DS table: E-046, E-054, E-025 (kind (i)/(iii)), linked in note only |
| 4 | SD × PASM2 | CONFLICT | (a) encodings; (b) the R legend; (c) ALTB forms; (d) COGINIT S; (e) CORDIC forms; (f) WAITQMT; (g) the other key-table letters; (h) the BRK debug-condition word | (a) SD:5187 × PASM2:2670 (JNCT3); SD:5366-5367 × PASM2:2168-2169 (DIRZ/DIRNZ); (b) SD:314-315 × PASM2:781; (c) SD:5469 × PASM2:5574-5578; (d) SD:395-398 × PASM2:5191-5192 (IN BRIEF COGINIT row); (e) SD:3333-3381 × PASM2 IN BRIEF :5658-5679; (f) SD:2102 (*"There's no 'WAITQMT'"*) × PASM2:3367; (g) SD:294-331 × PASM2:772-785; (h) SD:2498-2512 × PASM2:1617-1631 | **E-041** (`:1340`), **E-042** (`:1362`), **E-026** (`:936`), **E-043** (`:1383`), **E-034** (`:1146`), **E-047** (`:1475`), **E-024** (`:895`); all `CONFIRMED` | E-034's PASM2 locator (`pasm2-manual-text.txt:5191`, the old capture) is `:5191-5192` in the current one. (g) agree apart from R; (h) agree — same 32 bits, letters run B..M from the MSB in PASM2 and L..A in SD, same meanings bit for bit |
| 5 | SD × CSV | CONFLICT | (a) encodings, forms, effects of all 491 rows; (b) R legend; (c) COGINIT S; (d) CORDIC prose forms; (e) instruction names in prose | (a) reconcile report: SD:5239 × CSV:271 (LOCKREL `00L`/`C0L`); SD:5257 × CSV:285-286 (GETRND, notation); (b) SD:314-315 × CSV:426-431; (c) SD:395-398 × CSV:258 (*"S[19:0] sets hub startup address and PTRB of cog"*); (d) SD:3333-3381 × CSV:259-264; (e) SD:2211 WAITQMT, :2856 SETB, :2286-2287 ZCONT, :1705 SETXFREQ, :4587 WXPN × the CSV's instruction list (no such rows) | **E-027** (`:964`), **E-026** (`:936`), **E-034** (`:1146`), **E-047** (`:1475`), **E-024** (`:895`), **E-025** (`:918`), **E-046** (`:1454`), **E-054** (`:1635`); all `CONFIRMED` | E-034 does not list the CSV among its sides; the CSV carries the Datasheet's sentence at `…Sheet1.csv:258` — proposed as an added "Against" row of E-034, not a new entry. GETRND: different precision, AGREE with a note |
| 6 | SD × ROM | AGREE | encodings of the twelve decoded words; smart-pin syntax comments | SD:5004-5428 rows for MODZ, MODCZ, DJNZ, RDLONG, CMPR, OUTL, WRPIN, CMP × ROM:1339, :1354, :1410, :1426, :1446, :1561, :1607, :1620, :1645, :1714, :2363, :5345; SD:3717-3722 × ROM:5929-5974 | — | WRPIN D layout: SD:3731 `%AAAA_BBBB_FFF_MMMMMMMMMMMMM_TT_SSSSS_0` × ROM:2718 `%AAAA_BBBB_FFF_PPPPPPPPPPPPP_TT_MMMMM_0` — same field boundaries, different letters (a topic-6 fact; noted) |
| 7 | v55 × HM | AGREE | RDPIN/RQPIN give a C flag; `_RET_` and IF_ names exist as reserved words | v55:2460-2461 × HM:1002-1004, :1458; v55:546, :550, :2847 × HM:1790, :1825 | — | |
| 8 | v55 × DS | AGREE | RDPIN C; BRK trigger and its condition | v55:2460-2461 × DS:1261-1262, :1698; v55:400 × DS:1938-1940 (*"unconditionally trigger BRK interrupt, if enabled"*) | — | DS is silent on the code gating (E-063's point); on the break itself they agree. Different precision |
| 9 | v55 × PASM2 | AGREE | RDPIN C; `_RET_` returns; IF_ prefixes | v55:2460-2461 × PASM2 IN BRIEF :5020-5023; v55:2847-2923 × PASM2 Conditions table `:1981-2033`; v55:546, :550 × same | — | PASM2's BRK page (`:1602-1631`) does not speak to a condition: silent on E-063's fact |
| 10 | v55 × CSV | AGREE | RDPIN C; BRK unconditional trigger; `_RET_` | v55:2460-2461 × CSV:173-174; v55:400 × CSV:355 (*"unconditionally trigger BRK interrupt, if enabled"*); v55:2847-2923 × CSV:434 | — | different precision as in pair 8 |
| 11 | v55 × ROM | AGREE | `_RET_` returns after its instruction; RDPIN delivers C | v55:2855, :2877 × ROM:1410, :1426, :1446 (comments *"return …"*); v55:2460 × ROM:5938-5939 | — | thin: two shared facts, both general |
| 12 | HM × DS | CONFLICT | (a) CORDIC operand forms; (b) LOCK syntax and LOCKNEW C; (c) pin-instruction summary; (d) smart-pin syntax lines | (a) HM:671, :676, :679, :684, :694, :703, :712, :721 `D/#,S,#` × DS:2013-2028 `{#}D,{#}S`; (b) HM:626-629, :632 × DS:886-889, :1791; (c) HM:771-776 × DS:995-1000; (d) HM:996-1006 × DS:1258-1263 | **E-047** (`:1475`), proposed amendment (HM row) | (b)-(d) agree (HM and DS summaries are word for word). The HM carries E-047's slip on the same eight lines; E-047 names only the SD. Proposed: add the HM as "the same slip (another document)" (the E-043 precedent, `:1391`), not a new entry |
| 13 | HM × PASM2 | CONFLICT | CORDIC operand forms; LOCK, pin, smart-pin syntax; condition and MODCZ names | HM:671-721 × PASM2 IN BRIEF :5658-5679; HM:626-629, :771-776, :996-1006 × PASM2 IN BRIEF; HM:1790, :1825 × PASM2:1981-2033, :2856-2889 | **E-047** (`:1475`), amendment as pair 12 | HM's reserved-word list adds `IF_0000`…`IF_1111`, `IF_ALWAYS`, which no table row names — a superset of names, not a conflict |
| 14 | HM × CSV | CONFLICT | CORDIC operand forms; LOCK/pin/smart-pin syntax; the 50 condition names and 32 MODCZ names | HM:671-721 × CSV:259-264; HM:626-629 × CSV:268-271; HM:1825 × CSV:434-483; HM:1790 × CSV:484-515 | **E-047** (`:1475`), amendment as pair 12 | all 48 CSV `IF_` names and `_RET_` are in HM:1825/1790; the 32 MODCZ names are the same set. HM DIRx lines omit `{WCZ}` (different precision, AGREE with a note) |
| 15 | HM × ROM | AGREE | smart-pin syntax lines; RDPIN C | HM:996-1006 × ROM:5929-5974 | — | |
| 16 | DS × PASM2 | CONFLICT | (a) TESTB/TESTBN C/Z; (b) ADDS/SUBS/ADDSX/SUBSX C meaning; (c) WAITQMT; (d) ALTB rows; (e) forms, effects, descriptions; (f) SCA/SCAS Z | (a) DS:1543-1550 `C/Z = D[S[4:0]]` × PASM2:4084-4091 `IN[D[4:0]]`; (b) DS:1395-1396, :1532-1534 *"correct sign"* × PASM2:899 (ADDS *"signed overflow (signed carry)"*), :917 (ADDSX *"Result[31] = 1"*), :3970 (SUBS), :3988 (SUBSX); (c) DS:1914-1928 (no WAITQMT) × PASM2:3367; (d) DS:1969-1970 × PASM2:5574-5578 (the same slip in both: agree); (e) DS table × PASM2 IN BRIEF (both = CSV); (f) DS:1512-1513 `*` × PASM2:3700, :3704, :3718, :3722 | **NEW-1**, **E-016** (`:526`), **E-024** (`:895`) | (f) UNDECIDED fact, not filed — QUESTION 1. (d) the two agree with each other (E-043 lists both against the CSV/SD) |
| 17 | DS × CSV | CONFLICT | forms, effect sets, descriptions (C/Z clauses) of the 407 instruction rows | script report; DS:1969-1970 × CSV:144-145 | **E-043** (`CONFIRMED`, `:1383`) | 407/407 forms, 406/407 rows, 406/407 descriptions; COGATN spelling only. The DS's E-017 prose (`:682-692`) also sits against the CSV's `D[15:0]` (`:364`); E-017 is (i) — noted |
| 18 | DS × ROM | AGREE | smart-pin syntax; LOCK/pin forms used | DS:1258-1263 × ROM:5929-5974; DS:1709 WRPIN form × ROM:1714 | — | |
| 19 | PASM2 × CSV | CONFLICT | (a) encodings, forms, flags; (b) conditions; (c) TESTB/TESTBN C/Z; (d) signed-add C prose; (e) WAITQMT; (f) SCA/SCAS Z | (a) reconcile report: PASM2:2670 × CSV:224; PASM2:2168-2169 × CSV:377-378; PASM2:5574-5578 × CSV:144-145; (b) PASM2:2026, :2007 × CSV:482, :456; (c) PASM2:4084-4091 × CSV:58-65; (d) PASM2:899, :917, :3970, :3988 × CSV:37, :41 and the ADDS/SUBS rows (*"correct sign"*; E-016 cites `…Sheet1.csv:37, :41`); (e) PASM2:3367 × CSV event rows; (f) PASM2:3700, :3704, :3718, :3722 × CSV:163-164 | **NEW-1**, **E-041** (`:1340`), **E-042** (`:1362`), **E-043** (`:1383`), **E-044** (`:1405`), **E-016** (`:526`), **E-024** (`:895`) | (f) UNDECIDED fact — QUESTION 1. The other 281 of the 291 opcode-table rows' flag columns agree with the CSV by meaning (the 10 are TESTB/TESTBN ×8, SCA, SCAS) |
| 20 | PASM2 × ROM | AGREE | encodings of decoded words; smart-pin syntax | PASM2:2846-2848, :2206, :1764, :3213, :1730 × ROM words above; PASM2 IN BRIEF :5020-5038 × ROM:5929-5974 | — | RDLONG, WRPIN: PASM2 prints no encoding (silent) |
| 21 | CSV × ROM | AGREE | encodings of the twelve decoded words; smart-pin syntax | CSV rows (MODZ/MODCZ, DJNZ, RDLONG, CMPR, OUTL, WRPIN, CMP; `_RET_` `:434`) × ROM words above | — | |

**Counts:** pairs recorded **21** (= matrix 21). AGREE **10** (6, 7, 8, 9, 10, 11, 15, 18, 20, 21) · CONFLICT **11**
(1, 2, 3, 4, 5, 12, 13, 14, 16, 17, 19) · SILENT **0** · UNDECIDED **0** (one undecided *fact*, SCA/SCAS Z, inside
pairs 16 and 19, which are CONFLICT on other facts).

**Every CONFLICT row links an existing E-row or carries a NEW-n:** 1 E-063 · 2 E-054 · 3 E-017, E-026, E-034, E-047 ·
4 E-024, E-026, E-034, E-041, E-042, E-043, E-047 · 5 E-024, E-025, E-026, E-027, E-034, E-046, E-047, E-054 · 12-14
E-047 (+ amendment) · 16 NEW-1, E-016, E-024 · 17 E-043 · 19 NEW-1, E-016, E-024, E-041, E-042, E-043, E-044.

**Existing E-rows on topic 1 not reached by any pair:** E-012 (`:604`) — the SD's prose list against its own table; no
other document states that list (DS/PASM2/CSV give RDLUT/WRLUT `{#}S/P`, agreeing with the SD's table). Kind (i) only.
E-056 (TRGINT), E-058 (SKIPF hub), E-060 (XORO32), E-039 (GETXACC) touch instruction descriptions but their conflicts
are interrupt, timing, PRNG and streamer facts (topics 10, 2, 11/12); not linked here.

**Single-writer note for the merge:** E-063, E-017, E-024, E-046, E-054 are likely to be named by topic 10, 12 or 6
too; each is linked here, never re-filed.

---

## NEW-1 — the PASM2 Manual's TESTB / TESTBN opcode table gives C and Z as `IN[D[4:0]]`, a pin input; the instruction tests bit `S[4:0]` of D · `CONFIRMED` (proposed)

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **PASM2 Manual**, 2022-11-01 | TESTB / TESTBN, opcode table (extraction Table 174), C Flag and Z Flag columns, all eight rows | `EEEE \| 0100000 \| CZI \| DDDDDDDDD \| SSSSSSSSS \| — \| IN[D[4:0]] \| IN[D[4:0]] \| 2` … `EEEE \| 0100111 \| CZI \| … \| C XOR !IN[D[4:0]] \| Z XOR !IN[D[4:0]] \| 2` | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:4084-4091` |
| Against (same page) | same | TESTB / TESTBN, *Result* line and *Explanation* | *"Result: The state of Dest's bit Src is read, possibly inverted, and either stored as-is, or bitwise ANDed, ORed, or XORed into C or Z."*; *"Src[4:0] indicates the bit number (0–31) to test."* | `:4077`, `:4094-4095` |
| Against (same manual) | same | IN BRIEF, the TESTB and TESTBN rows | *"Test bit S[4:0] of D, write to C/Z. C/Z = D[S[4:0]]."*; *"Test bit S[4:0] of !D, write to C/Z. C/Z = !D[S[4:0]]."* | `:4834`, `:4846` |
| Against | **P2 Instructions v35 – Rev B/C Silicon** (the instruction CSV) | the eight TESTB / TESTBN rows | *"Test bit S[4:0] of  D, write to C/Z. C/Z =          D[S[4:0]]."* … *"C/Z = C/Z XOR !D[S[4:0]]."* | `sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:58-65` |
| Against | **P2X8C4M64P Datasheet**, 2022/11/01 | p.38, Math and Logic instruction table, the TESTB / TESTBN rows | *"Test bit S[4:0] of D, write to C/Z. C/Z = D[S[4:0]]."* (and the AND/OR/XOR rows) | `sources/p2-datasheet/p2-datasheet-text.txt:1543-1550` |
| Context (same manual) | PASM2 Manual | TESTP / TESTPN opcode table | `IN[D[5:0]]` … `C XOR !IN[D[5:0]]` — the pin-test form | `:4134-4141` |

**OUR FINDING.** TESTB writes (or ANDs, ORs, XORs into) C or Z the state of bit `S[4:0]` of D, and TESTBN its
inverse: `D[S[4:0]]` / `!D[S[4:0]]`. The table's `IN[D[4:0]]` names the pin input register indexed by D, the TESTP
form with a 5-bit index; it is not what TESTB reads. The page's own Result line, its Explanation and the manual's IN
BRIEF say so, as do the CSV and the Datasheet.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — `D[S[4:0]]` in the eight cells. Erratum.

**Evidence tier:** three Parallax documents, and the manual against its own text on the same page; no bench run.
Kind (ii), secondary (i). · **Reached our KB?** **Never carried** — `language/pasm2/testb.yaml:6-22` and its
`flags_affected` (`:42-43`) serve `D[S[4:0]]`; `grep -rn "IN\[D\[4:0\]\]"` over `deliverables/ai/P2/`, `SOURCE-ERRATA.md`
and `P2KB-CORRECTION-FINDINGS.md` finds nothing (2026-11-27). No corrections entry owed. Found by the topic-1
conflict sweep (opcode-table flag columns against the CSV, by meaning).

---

## Proposed amendment to E-047 (not a new entry)

Add to E-047's sides table, as E-043 did for the Datasheet (`SOURCE-ERRATA.md:1391`):

| The same slip (another document) | **P2 Hardware Manual**, Nov 1, 2022 release | Hub, *CORDIC Solver*, the Divide, Square Root, Rotation, Cartesian to Polar and Polar to Cartesian instruction lines; its own Multiply line gives `D/#,S/#` | `QDIV    D/#,S,#		- Divide {$00000000:D} by S` (and QDIV ×2, QFRAC ×2, QSQRT, QROTATE ×2, QVECTOR); `QMUL    D/#,S/#		- Multiply D by S` | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:671`, `:676`, `:679`, `:684`, `:694`, `:703`, `:712`, `:721`; QMUL `:661` |

and *"The Hardware Manual's CORDIC section carries the same eight lines."* to OUR FINDING. Against: CSV `:259-264`
(`{#}D,{#}S`), DS `:2013-2028`, PASM2 IN BRIEF `:5658-5679`. Reached our KB: never carried (`grep -rlF 'D/#,S,#'
deliverables/ai/P2/`, empty, 2026-11-27).

## Proposed amendment to E-034 (not a new entry)

Add an "Against" row: **P2 Instructions v35 – Rev B/C Silicon**, Hub Control - Cogs, the COGINIT row, *"Start cog
selected by D. S[19:0] sets hub startup address and PTRB of cog. Prior SETQ sets PTRA of cog."*,
`…Sheet1.csv:258`. The CSV is the source both other sides copy (the PASM2 IN BRIEF is a copy of the CSV,
reconcile audit `:139-142`).

---

## Served-YAML conflicts (proposed corrections entries)

None proposed. NEW-1 and the E-047 / E-034 amendments: the served YAML follows the right side or never carried the
wording (above). The one served-YAML observation is tied to the undecided fact and goes with QUESTION 1:
`language/pasm2/scas.yaml:7` `z: Result == 0` against the same file's `:16` and `:26` (*"the product (before scaling
down) is zero"*); `sca.yaml:21`, `:31` serve the PASM2 Manual's "before scaling". If the SCA/SCAS Z question is decided
either way, `scas.yaml:7` either already agrees (Result = product) or contradicts its own `:16`/`:26`; that is for the
arbiter to file once the reading is settled.

## Undecided fact (raised as QUESTION 1; not a pair verdict)

**SCA / SCAS Z.** PASM2 `:3700`, `:3718` `Product = 0`, and `:3704`, `:3722` *"the Z flag is set (1) if the product
(before scaling down) is zero"*; CSV `:163-164` and DS `:1512-1513` give the description *"Next instruction's S value
= unsigned (D[15:0] * S[15:0]) >> 16. \*"* with the header footnote *"\* Z = (result == 0)."* (`…Sheet1.csv:4`). If the
CSV's "result" is the instruction's result (the scaled value, the value that becomes the next S), the documents differ
whenever 0 < product < 2^16 (SCA) or < 2^14 (SCAS); if it is the product, they agree. The CSV does not say which, and
no EF entry tests it (`P2-EMPIRICAL-FINDINGS.md:2524` lists SCA/SCAS as *not tested*). A bench run decides it without
external hardware: `SCA` with D = 1, S = 1, `WZ` (product 1, scaled value 0) — Z = 0 under the PASM2 reading, Z = 1
under the scaled-result reading.
