# Topic 5 — Spin2 methods, operators and constants: pair results

Task «#502», topic 5 only. k = 5 (silicon-doc, spin2-v55, p2-hardware-manual, pasm2-manual, rom-booter) →
10 pairs. Passages located with `python3 engineering/tools/validation/sweep-topic-matrix.py --formal-set
--sections show --show 5` and then read at each capture. Captures (all under `engineering/ingestion/sources/`):
SD = `silicon-doc/silicon-doc-text.txt`; V55 = `spin2-v55/spin2-v55-text-2026-11-27.txt`; HM =
`p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt`; PM = `pasm2-manual/pasm2-manual-text-2026-11-27.txt`;
ROM = `rom-booter/rom_booter_v33_01j.lst`. None of the five V55 tracked-insertion lines (`:3`, `:27`, `:2491`,
`:2496`, `:3538`) is cited. `^{n}` marks in PM and HM are read as footnotes, not as part of a value (PM `:3522-3537`).

**What the non-V55 hit lines are.** SD: `:271`, `:345`, `:471`, `:478`, `:489` are the LUT ("LOOKUP RAM",
"LOOKUP EXECUTION"), not the Spin2 LOOKUP; `:4457`, `:4489` are LOG2 in the SINC filter shift (topic 7);
`:4953`, `:4959` are base64 loader strings (topic 8); `:724` (the `@` operator) is the only Spin2-language hit.
HM: `:1378`, `:1422` (LOG2, topic 7), `:1632`, `:1717`, `:1723` (loader strings, topic 8) are not Spin2;
`:317` (clock symbols) and `:1784-1876` (the reserved-word appendix) are. ROM: `:1565` (SD-card SEND), `:1905`
(monitor comment), `:2807`, `:3261`, `:3266`, `:5028`, `:5417`, `:5526` (TAQOZ words and comments) — none is a
Spin2 statement; the listing's `#@` operands are code, which the keyword rules do not count as speech.

## Pair results

| Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|
| silicon-doc × spin2-v55 | CONFLICT | (a) `@` before a label gives its hub address — AGREE; (b) smart-pin constant fields `%AAAA`, `%BBBB`, `%FFF`, `%TT`, `%SSSSS` against the `P_` values — AGREE; (c) COGINIT D encodings against the COGINIT symbols — AGREE; (d) DEBUG's BRK under a condition — CONFLICT | (a) SD:724-734 · V55:1279-1281, :1291-1294, :1932-1943; (b) SD:3731-3767, :3774-3841, :3770 · V55:4634-5041; (c) SD:376-389 · V55:5368-5375; (d) SD:2491 · V55:400 | **E-063** (`CONFIRMED`, `SOURCE-ERRATA.md:1842`) | (a) AGREE with a note: V55 adds that in a Spin2 object a DAT `@label` is an offset from the object start, absolute only in PASM-only programs (`:1279-1281`); SD's example is PASM-only (`:728`). (b) Checked: the A/B polarity and selector rows, the eight `%FFF` rows, `P_OE`/`P_CHANNEL`/`P_BITDAC` against the `%TT` table, all 32 `%SSSSS` modes; V55's `:4789` "DIR enables output, OUT enables ADC" matches SD `:3784`, `:3790-3791`. The `M` sub-fields (logic/ADC/DAC/level, drive strengths) were not checked: topics 6a and 13b. SD `:3770` names V55's predefined labels as covering these fields. (d) The register's negative-control table places E-063 on topic 10; count it once. E-028 (SD vs V55, bare ORG limit) is topic 4, not counted here. |
| silicon-doc × p2-hardware-manual | SILENT | — | SD hits: :724 only (Spin2-language); HM: :317, :1784-1876 | — | No topic-5 fact in common: SD has no clock symbols and no reserved-word list; HM says nothing about `@`. Their shared hit words (LOG2, base64 strings) are topics 7 and 8. |
| silicon-doc × pasm2-manual | AGREE | COGINIT symbol values and what each D value does | SD:376-389 · PM:1913-1940 (Table 58), :716-722 | — | The only shared topic-5 fact. `%0_x_xxxx` load / `%1_x_xxxx` no load, `%x_1_xxx0` free cog, `%x_1_xxx1` free pair, `$000..$1F7` load range, `$F` on failure: all as PM's COGEXEC … HUBEXEC_NEW_PAIR rows. SD gives the cog-ID field as `%CCCC`, PM as `xVVV` with V = 0–7: different precision, same 8 cogs. PM has no `@` operator and no constant values for `P_`, `X_` or `EVENT_`. |
| silicon-doc × rom-booter | SILENT | — | SD:724 · ROM: no Spin2 statement | — | ROM's remaining hits are SD-card, monitor and TAQOZ lines. |
| spin2-v55 × p2-hardware-manual | CONFLICT | (a) clock-setting CON symbols and the compiled `clkfreq_`/`clkmode_` — AGREE; (b) the run-time CLKFREQ/CLKMODE after HUBSET or ASMCLK — CONFLICT; (c) symbol names (CLKFREQ, CLKMODE, CLKSET, COGEXEC…, DEBUG_ names, PR0..PR7, `P_`/`X_`/`EVENT_`) — AGREE | (a) HM:317 · V55:5570-5657; (b) HM:317 · V55:2429-2430, :5656, :5660-5677, :5694, :5740-5748; (c) HM:1784-1876 · V55:1515-1599, :3353-3373, :4634-5363 | **NEW-1** | (a) AGREE with a note: HM lists five symbols, V55 adds `_errfreq` (optional, default 1_000_000, `:5628`). (c) HM's list is the 2022 compiler's; V55 names symbols it lacks (DEBUG_PIN_TX/RX, DEBUG_MAIN, DEBUG_COGINIT, DEBUG_MASK, DEBUG_DISABLE, DOWNLOAD_BAUD, NEWTASK, THISTASK and the later keywords). Different editions, no statement denies the other: not a conflict. V55 itself names `DEBUG_PIN` in prose (`:3194`, `:3360`) and DEBUG_PIN_TX in its table (`:3360`). Also seen, not judged here: V55's DAC header `:4789` against HM's `%TT = 00` DAC_MODE row ("DIR enables DAC", HM:898), the HM side of the SD-vs-HM row that E-038 does not cover — topic 6a. |
| spin2-v55 × pasm2-manual | AGREE | (a) constant-expression operators; (b) TRUE, FALSE, POSX, NEGX, PI; (c) COGINIT symbols' values; (d) the counts of smart-pin, streamer and event symbols; (e) PR0..PR7 at `$1D8–$1DF`, shared with in-line and called PASM; (f) the special-register names and addresses `$1F0–$1FF` | (a) PM:730-767 · V55:1967-2356; (b) PM:710-715 · V55:5403-5409; (c) PM:1916-1940 · V55:5368-5375; (d) PM:724-729 · V55:4634-5041 (116 `P_`), :5046-5341 (78 `X_`), :5346-5363 (16 rows, 17 names); (e) PM:707, :3542-3546 · V55:1541-1550, :1571-1578, :2863, :2914; (f) PM:3520-3537 · V55:1552-1597 | — | Notes on precision: `*` "lower 32 bits (signed)" (PM:744) against "Signed multiply" (V55:2139); `#>`/`<#` "Limit minimum/maximum (signed)" (PM:749-750) against "Force x => y / x <= y, signed" (V55:2223, :2230); relations "Boolean" against "returns 0 or -1"; PI "~3.141593 ($40490FDB)" against "3.14159265" (`$4049_0FDB`); COGINIT values `%0_1_0001` against `%01_0001` (grouping only); COGEXEC_NEW_PAIR "with LUT RAM sharing" (PM:719) against "useful for LUT sharing" (V55:5374) — PM's own Table 58 says "useful for LUT RAM sharing" (PM:1931). PM's operator list is a subset of V55's (no ABS, ENCOD, SCA…, no precedence); PM's unary `+` (PM:734) has no V55 row — silence, not conflict. The `//` row: V55's term reads `x // 7` (E-018, `CONFIRMED`, `SOURCE-ERRATA.md:775`), a V55-internal erratum; PM gives no term form, so no pair conflict. Counts: `P_` and `X_` counted name by name in V55 (`grep -noE '\bP_[A-Z0-9_]{2,}\b'`, `'\bX_[A-Z0-9_]{2,}\b'` on V55); EVENT_INT and INT_OFF share one row (V55:5348). |
| spin2-v55 × rom-booter | SILENT | — | ROM: no Spin2 statement | — | — |
| p2-hardware-manual × pasm2-manual | AGREE | The reserved-word appendix "PROPELLER 2 RESERVED WORDS (SPIN2 + PASM2)" | HM:1784-1876 · PM:5805-7001 | — | Read section by section (`_`, A–B … X–Z): the same names in the same order in all 13 sections, including 116 `P_` (PM:6374-6494) and 78 `X_` (PM:6906-6987). HM tokens taken with a `grep -oP` lookahead for the ` / `, ` \| ` and end-of-line separators (command below the table); PM read as printed. |
| p2-hardware-manual × rom-booter | SILENT | — | ROM: no Spin2 statement | — | — |
| pasm2-manual × rom-booter | SILENT | — | ROM: no Spin2 statement | — | — |

**Counts:** pairs 10 · AGREE 3 · CONFLICT 2 · SILENT 5 · UNDECIDED 0.

HM reserved-word tokens:
`grep -oP "\b[A-Z_][A-Z0-9_]*(?= / | \| |$)" engineering/ingestion/sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt`
(the list's tokens run from `_C` to `ZSTR_`; the stray single letters are the section headings).

**Existing errata on this topic, linked and not re-filed.** E-063 (`CONFIRMED`, `:1842`) is the only
document-against-document entry reached by a topic-5 pair. The others are V55 against itself, the compiler or
the interpreter, and no other topic-5 document states their fact: E-018 (`CONFIRMED`, `:775`), E-019
(`CONFIRMED`, `:792`), E-020 (`CONFIRMED`, `:807`), E-021 (`CONFIRMED`, `:831`), E-022 (`CONFIRMED`, `:851`),
E-023 (`CONFIRMED`, `:871`), E-057 (`CONFIRMED`, `:1707`; V55 `:2431-2432` re-located). For E-057, SD:386 and
PM:1899 give `$F` with C set, but for the COGINIT **instruction**'s D. V55's −1 is the Spin2 method's return
value, so the two documents state different things and there is no pair conflict. E-028 (`CONFIRMED`, `:990`)
and E-031 (`CONFIRMED`, `:1081`) are topic 4.

## NEW-1 (placeholder ID) — the Hardware Manual says HUBSET or ASMCLK leaves the run-time CLKFREQ and CLKMODE reflecting the new clock; Spin2 v55 has only CLKSET update them · `CONFIRMED` (proposed)

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Hardware Manual**, Nov 1, 2022 release | Architecture, **System Clock** (Heading 2), second paragraph | *"If coded properly via the clock setting constants (_clkfreq, _xinfreq, _xtlfreq, _rcslow, or _rcfast) the compiled clock mode is reflected in clkfreq_ and clkmode_.  When set via the HUBSET or ASMCLK instructions, the run time CLKFREQ and CLKMODE values reflect the current System Clock speed."* | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:317` |
| Against | **Spin2 Documentation** v55 | Built-In Methods, Table 26 *Hub Methods*, the HUBSET and CLKSET rows | *"HUBSET(Value) \| Execute HUBSET instruction using Value."* · *"CLKSET(NewCLKMODE, NewCLKFREQ) \| Safely establish new clock settings and update CLKMODE and CLKFREQ."* | `sources/spin2-v55/spin2-v55-text-2026-11-27.txt:2429-2430` |
| Against (same document) | same | **Clock Setup**, the Spin2-variables table and the text after it | *"For Spin2 programs, two hub variables are maintained which reflect the current clock setup:"* · *"The current clock mode, located at LONG[$40]. Initialized with the 'clkmode_' value."* · *"Rather than write these variables directly, it's much safer to use: CLKSET(new_clkmode, new_clkfreq)"* | `spin2-v55-text-2026-11-27.txt:5660-5677` |
| Against (same document) | same | **Clock Setup**, the `clkfreq_` row, the ASMCLK paragraph and the *ASMCLK assembles to* table | *"For pure PASM programs, 'clkfreq_' may be referenced only as a constant."* · *"For PASM-only programs, there is a special instruction named ASMCLK which will set the clock mode specified by the clock setup symbols."* · ASMCLK assembles to *"HUBSET ##clkmode_ & !%11 … WAITX ##20_000_000/100 … HUBSET ##clkmode_"*, *"HUBSET #1"*, *"HUBSET #0"* (no hub write) | `spin2-v55-text-2026-11-27.txt:5656`, `:5694`, `:5740-5748` |
| Against (the code that runs) | **Spin2 interpreter** v55 | the HUBSET(val) and CLKSET handlers | `hubset_ hubset x` / `_ret_ popa x` (no hub write); CLKSET ends `setq #2-1 'update clkmode and clkfreq` / `_ret_ wrlong y,#@clkmode_hub` | `external-inputs/source-code/spin-interpreter/v55/Spin2_interpreter.spin2:1940-1943`, `:1946-1973` |

**OUR FINDING.** A HUBSET (the Spin2 method or the instruction) and an ASMCLK change the system clock without
writing the run-time CLKMODE and CLKFREQ hub longs (`$40`, `$44`). Only the program start, CLKSET or a direct
write updates them, and a PASM-only program has no run-time CLKFREQ, only the `clkfreq_` constant. The Hardware
Manual's first sentence (the CON symbols and `clkfreq_`/`clkmode_`) agrees with v55 and is not in question.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Saying "When set via CLKSET …", or that
HUBSET and ASMCLK do not update them, removes it. Erratum.

**Evidence tier:** the two documents read directly (kind (ii)). The v55 interpreter listing decides between them
(secondary kind (iii)). No bench run is cited. · **Reached our KB?** **Follows v55**:
`language/spin2/methods/hubset.yaml:33` ("HUBSET does not update the clkmode / clkfreq variables (use CLKSET for
that)"), `language/spin2/system-variables/clkfreq.yaml:71-72`, `language/spin2/methods/clkset.yaml:35`.
`language/pasm2/asmclk.yaml` says nothing about the variables. The same CLKFREQ page also contradicts itself on
this fact: F-NEW-1. Grepped 2026-11-27. Found by the formal-set conflict sweep, topic 5. The HM passage is also
a topic-3 passage (its keywords include `CLKFREQ`, `HUBSET`), so check the topic-3 result for the same row
before allocating.

## F-NEW-1 (placeholder ID) — the CLKFREQ page tells the reader to update CLKFREQ after CLKSET, which updates it, and says CLKFREQ "always reflects" the clock, which a raw HUBSET does not update — `CONFIRMED` (proposed; found 2026-11-27, NEW-1)

`language/spin2/system-variables/clkfreq.yaml:14-15` (*"When changing clock configuration at runtime via HUBSET
or CLKSET, update CLKFREQ to match the new frequency."*) and `:68` (*"Always reflects current operating frequency
in Hz"*) contradict the same page's `:71-72` (*"Must be updated manually if clock changed via raw HUBSET"*,
*"CLKSET method updates CLKFREQ automatically"*). They also contradict v55 `:2430` and `:5660-5677`, and
`clkset.yaml:35` and `hubset.yaml:33`, which agree with v55. **Proposed correction:** `:14-15` → after a raw
HUBSET, write CLKFREQ (and CLKMODE) to match, or use CLKSET, which updates both. `:68` → holds the frequency set
at start, by CLKSET or by a direct write. Same-class reading: `clkmode.yaml:13` (*"Reading CLKMODE shows the
current clock configuration"*) has the same gap after a raw HUBSET; its `:121-122` points to CLKSET. Fix it in
the same pass. Code-difference test: not met (the example at `clkfreq.yaml:62-65` is the raw-HUBSET case and
stays correct). The fix removes a wrong instruction to the reader, which is why it is filed.

## Observations outside topic 5 (for the arbiter; not judged, not chased)

- E-034's PASM2 side cites only the instruction-summary table (old capture `pasm2-manual-text.txt:5191`). The
  PASM2 Manual's own COGINIT page says *"The entire 32-bit Src value will be written into the target cog's PTRB
  register"* (PM:1904), which is the Silicon Doc's side. That is a side E-034 does not list (topic 1/11).
- The `%TT` DAC_MODE row `00` reads *"OUT enables ADC, M.[7..0] sets DAC level"* in the Silicon Doc (SD:3790)
  and *"DIR enables DAC, M[7:0] sets DAC level"* in the Hardware Manual (HM:898). E-038 covers the smart DAC
  rows only (SD:3799-3801, HM:906-907). This is topic 6a's to judge.
