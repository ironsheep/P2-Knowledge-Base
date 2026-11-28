# Topic 4 — assembler directives: pair results (task «#502»)

Staging only; the arbiter merges and allocates every ID. Swept 2026-11-27.

**Documents (k = 4, pairs = 6)**, per the matrix at the head of
`engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` (T4 column non-zero) and
`python3 engineering/tools/validation/sweep-topic-matrix.py --formal-set --sections show --show 4`:

| Short | Document @ edition | Capture (under `engineering/ingestion/sources/`) |
|---|---|---|
| SD | Propeller 2 Documentation v35 (Rev B/C silicon), dated 2021-05-18 (`:5-6`) | `silicon-doc/silicon-doc-text.txt` |
| V | Parallax Spin2 Documentation v55 | `spin2-v55/spin2-v55-text-2026-11-27.txt` |
| H | Propeller 2 Hardware Manual, Nov 1, 2022 release (`:5`) | `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` |
| P | PASM2 Manual 2022-11-01 (`:1`) | `pasm2-manual/pasm2-manual-text-2026-11-27.txt` |

Captures are cited below by their short name and line. No `^{…}` mark occurs in any topic-4 passage of H or P.

## Pair results

| Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|
| SD–V | CONFLICT | (a) bare `ORG` default cog limit: SD `$200`, V `$1F8` | SD:5585-5587 · V:1298 | **E-028** (`CONFIRMED`, `SOURCE-ERRATA.md:990`; head `:54`) | E-028 cites V at the superseded capture `spin2-v55-text.txt:313`; in the current capture the line is V:1298 |
| | | (b) `ORG $100` default cog limit: SD's "Defaults to $000,$200" gives `$200`, V `$1F8` | SD:5587 · V:1299 | **E-031** (`CONFIRMED`, `SOURCE-ERRATA.md:1081`; head `:85`), whose table already carries SD:5587 "for comparison" | not re-filed; E-031 cites V at the superseded `spin2-v55-text.txt:313`, current V:1299 |
| | | (c) `ORGH` operand forms: SD syntax `ORGH {hub_address}` (one optional operand); V `ORGH $FC000,$FC800` "hub origin = $FC000, origin limit = $FC800" and a default limit `$100000` | SD:5580-5582 · V:1325-1327 | **NEW-1** | assembler takes V's side (probe P1, P2). The formal set does not date the limit operand; see QUESTION in the return |
| | | (d) ORGH fill: SD "optional address to fill to with $00 bytes"; V PASM-only "ORGH fills hub memory with zeros, up to the specified address" | SD:5582 · V:1352, 1355 | — | AGREE with note: V separates Spin2+PASM programs (ORGH sets the origin, default `$400`, V:1325, 1342-1345) from PASM-only programs (fill); SD states the PASM-only behaviour without the split. Probe P1 image is 4,112 bytes = fill to `$1000` + 16 |
| | | (e) `ORG $200` (LUT) default limit: SD "If $200..$3FF used for cog address, LUT range selected"; V "cog limit = $400 (LUT, default limit)" | SD:5588-5589 · V:1301 | — | AGREE with note (different precision): SD names the LUT range without the number. Assembler: probes P3/P4, 512 longs from `$200` assemble, 513 → m113 |
| | | (f) `ORG` generates no data | SD:5588-5589 · V:171 (v44 fix: ORG sections pad to the next long after FVAR/FVARS) | — | AGREE: V's line is a bug fix about FVAR data, not a claim that ORG emits data. Probes P7/P8: `byte`, `ORG`, `byte` gives a 2-byte image, same as without the ORG |
| | | (g) `ORGF`: fill to cog address with zeros | SD:5592-5594 · V:1304 | — | AGREE (V adds "no symbol allowed before ORGF") |
| | | (h) `RES`: reserve cog registers, no data | SD:5597-5599 · V:1307-1310 | — | AGREE |
| | | (i) `FIT` cog or hub address | SD:5602-5604 · V:1305, 1328 | — | AGREE |
| | | (j) `ALIGNW`/`ALIGNL` to next word/long in hub | SD:5607-5609 · V:1263-1264 | — | AGREE (V adds the zero-byte padding) |
| | | (k) `BYTE`/`WORD`/`LONG data{[count]}` | SD:5612-5616 · V:1215, 1251 | — | AGREE |
| | | (l) symbol under ORG returns the cog address, `@` the hub address; under ORGH the hub address | SD:724, 5551-5554 · V:1292-1295, 1322 | — | AGREE |
| | | (m) `DAT ORG` code starts at hub `$00000`, cog `$000` | SD:4912-4921 · V:800 | — | AGREE |
| | | (n) directives absent from SD's list "The following assembler directives exist:" — FILE, BYTEFIT, WORDFIT, DITTO; V has them | SD:5578-5616 · V:1261, 1256-1257, 366-373, 78-79, 657-659 | **UNDECIDED** (FILE only) | BYTEFIT/WORDFIT (v35s, 2022-02-05, V:72-79) and DITTO (v50, 2025-02-16, V:348, 655-659) postdate SD's 2021-05-18: edition gap, not a conflict. FILE is undated in the formal set and SD's list is not stated to be complete. Question: is an omission from an open list ("…exist:") a conflict? |
| | | (o) in-line PASM rules (ORG `$000`/`$120` defaults, ORGH in-line, banned directives) | V:2825-2879, 376-380 | — | SD says nothing about in-line PASM; not a shared fact |
| SD–P | AGREE | ALIGNW/ALIGNL to next word/long in hub; BYTE/WORD/LONG data; ORG cog, ORGH hub; ORGF fill cog RAM with zeros; FIT cog or hub; RES reserve registers | SD:5580-5616 · P:170-179, 954-1035 | — | P's one-line definitions state no defaults or limits, so SD's `$200` (E-028) has no P counterpart. Both omit FILE (see SD–V (n), V–P (a)) |
| SD–H | AGREE | (a) the `DAT ORG` serial-loader example assembled at `00000-` (identical program and bytes); (b) `RES 1` at the end of the SINC2/SINC3 ADC examples (identical); (c) every directive in SD's list is in H's reserved-word table | SD:4912-4921 · H:1672-1682 · SD:4454-4455, 4485-4487 · H:1374-1376, 1417-1421 · SD:5578-5616 · H:1797, 1811, 1839, 1855 | — | H's table also lacks BYTEFIT/WORDFIT; SD (2021-05-18) predates them, so no SD–H conflict |
| V–P | CONFLICT | (a) P claims "a list of all elements of the PASM2 language"; its Directives category has no FILE, BYTEFIT, WORDFIT; V names FILE a directive and gives BYTEFIT/WORDFIT as DAT data directives added in v35s (2022-02-05), before P's 2022-11-01 edition | P:166-179 · V:2879, 1261, 1256-1257, 2875, 72-79 | **NEW-2** | P's own reserved-word table lists FILE (P:6061): secondary (i). Assembler accepts all three (probe P6). DITTO (v50, 2025) postdates P: edition gap, not part of NEW-2 |
| | | (b) P's reserved-word table "Predefined symbols recognized by the compiler" has no BYTEFIT, WORDFIT | P:5805-5806 (BYTE rows `:5917-5923`; no `BYTEFIT`/`WORDFIT` anywhere in P) · V:78-79, 1256-1257 | **NEW-3** | the compiler refuses both as user symbols (probes P5a/P5b, control P5c) |
| | | (c) ALIGNW/ALIGNL not allowed in in-line PASM | P:966, 1007 · V:2879 | — | AGREE |
| | | (d) ALIGNL emits up to three `$00`, ALIGNW zero or one | P:961, 994, 1002, 1035 · V:1263-1264 | — | AGREE (V: "1 to 3 zero bytes, if necessary", "a zero byte, if necessary") |
| | | (e) ORG/ORGH/ORGF/FIT/RES/BYTE/WORD/LONG meanings | P:172-179 · V:1298-1328, 1215 | — | AGREE; P gives no defaults |
| V–H | CONFLICT | (a) H's reserved-word table (Nov 1, 2022) has no BYTEFIT, WORDFIT; V dates both to v35s, 2022-02-05 | H:1784-1785, 1797 (BYTE…BYTEMOVE, no BYTEFIT), WORD rows (grep: no `BYTEFIT`/`WORDFIT` in H) · V:78-79 | **NEW-3** | DITTO absent too: v50 postdates H, edition gap |
| | | (b) `DAT ORG` code at hub `$00000`, cog `$000` | H:1672-1682 · V:800 | — | AGREE |
| | | (c) FILE, FIT, ORG, ORGF, ORGH, RES, ALIGNL, ALIGNW, BYTE are reserved words / directives | H:1797, 1811, 1839, 1855 · V:2879, 1290-1328 | — | AGREE |
| P–H | AGREE | the two reserved-word tables (same heading, same 2022-11-01 edition); P's directive list ⊂ H's table; H's `DAT ORG` example and P's ORG "Set code for Cog RAM" | P:5805-5806, 170-179 · H:1784-1785, 1797, 1811, 1839, 1855, 1672 | — | both omit BYTEFIT/WORDFIT the same way (NEW-3 names both); they do not disagree with each other |

**Count:** 6 pairs recorded = the topic's 6. AGREE 3 (SD–P, SD–H, P–H) · CONFLICT 3 (SD–V, V–P, V–H) ·
SILENT 0 · UNDECIDED 0 at pair level (one UNDECIDED sub-fact, SD–V (n), inside a CONFLICT pair).
Existing E-rows linked: E-028, E-031. New proposed: NEW-1, NEW-2, NEW-3.

## Compiler probes (legality witness only)

All in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5457fdd6-e5e1-40db-9cb9-d218adcb4b8c/scratchpad/502-t4/`,
pnut-ts v1.55.12 (build 11/12/2026), one command each, `pnut-ts <file>` (`-l` on P7/P8):

| # | File | Content | Result |
|---|---|---|---|
| P1 | `orgh_limit_ok.spin2` | `ORGH $1000,$1010` + `long 0[4]` | exit 0, 4,112-byte image |
| P2 | `orgh_limit_over.spin2` | `ORGH $1000,$1010` + `long 0[5]` | exit 1, `:4:error:Hub address exceeds limit (m372)` |
| P3 | `org200_512.spin2` | `ORG $200` + `long 0[512]` | exit 0, 2,048-byte image |
| P4 | `org200_513.spin2` | `ORG $200` + `long 0[513]` | exit 1, `:4:error:Cog address exceeds limit (m113)` |
| P5a | `bytefit_symbol.spin2` | `CON BYTEFIT = 1` | exit 1, `:3:error:Expected a unique constant name, "#", or STRUCT (m211)` |
| P5b | `wordfit_symbol.spin2` | `CON WORDFIT = 1` | exit 1, same m211 at `:3` |
| P5c | `control_symbol.spin2` | `CON BYTEFOO = 1` (control) | exit 0, 4-byte image |
| P6 | `directives_ok.spin2` (+ `blob.dat`, 4 bytes) | `ORG`, `byte 1`, `bytefit -$80,$FF`, `wordfit -$8000,$FFFF`, `alignl`, `blob file "blob.dat"` | exit 0, 12-byte image |
| P7 | `org_pad.spin2` | `ORGH`, `byte 1`, `ORG`, `byte 2` | exit 0, 2-byte image |
| P8 | `org_nopad.spin2` | `ORGH`, `byte 1`, `byte 2` (control) | exit 0, 2-byte image |

E-028's own evidence (bare `ORG`, 504/505 longs) was not re-run here.

## Proposed entries (placeholder IDs; the arbiter allocates)

### NEW-1 — the Silicon Doc gives `ORGH` one optional operand; Spin2 v55 and the assembler take a second, the origin limit · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon; the Silicon Doc) | notes, *"The following assembler directives exist:"*, the `ORGH` entry | *"ORGH {hub_address}"* / *"Set hub mode and an optional address to fill to with $00 bytes."* (the `ORG` entry two lines below prints its limit as `{,cog_address_limit}`) | `sources/silicon-doc/silicon-doc-text.txt:5580-5582` (ORG `:5585`) |
| Against (other document) | **Parallax Spin2 Documentation**, v55 | DAT section, *DAT Hub-exec*, the ORGH examples | *"ORGH 'set hub-exec mode, hub origin = $00400, origin limit = $100000 (both defaults)"*; *"ORGH $FC000,$FC800 'set hub-exec mode, hub origin = $FC000, origin limit = $FC800"* | `sources/spin2-v55/spin2-v55-text-2026-11-27.txt:1325-1327` |
| Against (assembler) | **pnut-ts** v1.55.12 | `DAT ORGH $1000,$1010` then `long 0[4]`, and separately `long 0[5]` | 4 longs: exit 0, 4,112-byte image; 5 longs: `Hub address exceeds limit (m372)`, exit 1 | re-run 2026-11-27 in a scratch directory; no CP record cited |

**OUR FINDING.** `ORGH` takes an optional second operand, the origin limit (default `$100000`); code that
passes the limit is refused.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — printing the syntax as
`ORGH {hub_address {,hub_address_limit}}` removes it. Erratum, on the reading that the brace notation states
the accepted forms (the same list prints ORG's limit that way). The formal set does not say when the limit
operand was added; if it came after the Silicon Doc's 2021-05-18 edition this is an edition gap, and the
entry stands only if the register files edition gaps.

**Evidence tier:** two Parallax documents against each other, decided by the assembler's legality
(pnut-ts; PNut not run). · **Reached our KB?** **Follows v55 and the assembler** —
`language/pasm2/orgh.yaml:10` (`ORGH [address[, limit]]`), `:28`;
`language/spin2/assembly-directives/orgh.yaml:14`, `:27-31`; `guides/pasm2-getting-started.yaml:488`
(grepped 2026-11-27). No KB change is owed. Found by the formal-set conflict sweep, topic 4 («#502»).

### NEW-2 — the PASM2 Manual's "list of all elements" has no FILE, BYTEFIT or WORDFIT among its directives · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **PASM2 Manual**, 2022-11-01 | *Categorical Listing Of Propeller 2 Assembly Language*, *Directives* | *"The following is a list of all elements of the PASM2 language grouped by category…"*; the Directives category lists ALIGNW, ALIGNL, BYTE, WORD, LONG, ORG, ORGH, ORGF, FIT, RES and nothing else | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:166-179` |
| Against (same document) | same | *Propeller 2 Reserved Words (Spin2 + PASM2)* | `FILE` is a row of the table | `pasm2-manual-text-2026-11-27.txt:6061` (heading `:5805`) |
| Against (other document) | **Parallax Spin2 Documentation**, v55 | IN-LINE PASM CODE, the closing note; DAT *Symbols and Data*; version history v35s | *"Note: The directives ORG, ORGH, ALIGNW, ALIGNL, and FILE are not allowed within in-line PASM code."*; *"FileDat FILE "Filename" 'include binary file…"*; *"BYTEFIT -$80,$FF 'size-check data…"*, *"WORDFIT -$8000,$FFFF…"*; v35s (2022-02-05): *"Added BYTEFIT, which is like BYTE for use in DAT sections…"*, *"Added WORDFIT…"* | `sources/spin2-v55/spin2-v55-text-2026-11-27.txt:2879`, `:1261`, `:1256-1257`, `:72-79` |
| Against (assembler) | **pnut-ts** v1.55.12 | a PASM-only `DAT` block with `bytefit`, `wordfit`, `alignl` and `file "blob.dat"` | exit 0, 12-byte image | re-run 2026-11-27 in a scratch directory; no CP record cited |

**OUR FINDING.** FILE, BYTEFIT and WORDFIT are DAT-block directives of PASM2 (BYTEFIT and WORDFIT since
v35s, 2022-02-05, before the manual's edition); the manual's complete-list claim omits them. (DITTO, v50,
2025-02-16, postdates the edition and is not part of this row.)

**Would it disappear if Parallax fixed the document tomorrow?** Yes — adding the three to the Directives
category removes it. Erratum.

**Evidence tier:** the document against another Parallax document and its own reserved-word table, with the
assembler's legality (pnut-ts). · **Reached our KB?** **Never carried** — the KB serves all three
(`language/pasm2/bytefit.yaml`, `language/pasm2/wordfit.yaml`, `language/spin2/assembly-directives/file.yaml`;
grepped 2026-11-27). Found by the formal-set conflict sweep, topic 4 («#502»).

### NEW-3 — the 2022-11-01 reserved-word tables omit BYTEFIT and WORDFIT, which Spin2 dates to v35s and the compiler reserves · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **PASM2 Manual**, 2022-11-01 | *Propeller 2 Reserved Words (Spin2 + PASM2)* | *"Predefined symbols recognized by the compiler to have special meaning."*; the B rows run BYTE, BYTEFILL, BYTEMOVE, BYTES_1BIT…; no BYTEFIT or WORDFIT anywhere in the manual | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:5805-5806`, `:5917-5923` |
| The claim | **Propeller 2 Hardware Manual**, Nov 1, 2022 release | *Propeller 2 Reserved Words (Spin2 + PASM2)*, Table 40 *A - B* and the W table | same heading sentence; `… BOX / BRK / BYTE / BYTEFILL / BYTEMOVE | BYTES_1BIT …`; no BYTEFIT or WORDFIT anywhere in the manual | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:1784-1785`, `:1797` |
| Against (other document) | **Parallax Spin2 Documentation**, v55 | version history, v35s (2022-02-05) | *"Added BYTEFIT, which is like BYTE for use in DAT sections, but verifies byte data are -$80 to $FF."*; *"Added WORDFIT, … -$8000 to $FFFF."* | `sources/spin2-v55/spin2-v55-text-2026-11-27.txt:72-79` |
| Against (compiler) | **pnut-ts** v1.55.12 | `CON BYTEFIT = 1`; `CON WORDFIT = 1`; control `CON BYTEFOO = 1` | both refused, `Expected a unique constant name, "#", or STRUCT (m211)`, exit 1; the control compiles, exit 0 | re-run 2026-11-27 in a scratch directory; no CP record cited |

**OUR FINDING.** BYTEFIT and WORDFIT are reserved words (the compiler refuses them as symbols) and existed
from v35s, 2022-02-05; both 2022-11-01 tables omit them. (DITTO is absent too; it is v50, 2025-02-16, and
not part of this row.)

**Would it disappear if Parallax fixed the document tomorrow?** Yes — adding the two rows to each table
removes it. Erratum.

**Evidence tier:** two documents against a third, with the compiler's legality (pnut-ts; PNut not run). ·
**Reached our KB?** **Never carried** — the KB serves both as keywords
(`language/spin2/keywords/BYTEFIT.yaml`, `language/spin2/keywords/WORDFIT.yaml`); the only served
reserved-word list, `language/fundamentals/identifier-rules.yaml:89-110`, gives examples, not the table
(grepped 2026-11-27). Found by the formal-set conflict sweep, topic 4 («#502»). May overlap topic 5's
reserved-word reading; the arbiter de-duplicates.

## Served-YAML conflicts (proposed corrections entries)

None. For each conflict the served YAML already follows the right side:
E-028 and E-031 per their own entries (`language/pasm2/org.yaml`; also `guides/pasm2-getting-started.yaml:485`);
NEW-1 `language/pasm2/orgh.yaml:10`, `language/spin2/assembly-directives/orgh.yaml:14`;
NEW-2 and NEW-3 the served `bytefit.yaml`, `wordfit.yaml`, `file.yaml`, `keywords/BYTEFIT.yaml`,
`keywords/WORDFIT.yaml`, `keywords/FILE.yaml`. No F-NEW entry is proposed.
