# Topic 2 — instruction timing: pair results (task «#502», topic 2)

**Documents (k = 7, 21 pairs):** silicon-doc (SD), spin2-v55 (v55), p2-hardware-manual (HM),
p2-datasheet (DS), pasm2-manual (PM), p2-instructions-csv (CSV), rom-booter (ROM).

**Captures read** (paths under `engineering/ingestion/sources/`):
SD `silicon-doc/silicon-doc-text.txt`; v55 `spin2-v55/spin2-v55-text-2026-11-27.txt`;
HM `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt`; DS `p2-datasheet/p2-datasheet-text.txt`;
PM `pasm2-manual/pasm2-manual-text-2026-11-27.txt`; CSV `p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv`;
ROM `rom-booter/rom_booter_v33_01j.lst`. `^{…}` marks in HM and PM are footnote marks, never part of a value.

**Passage list:** `python3 engineering/tools/validation/sweep-topic-matrix.py --formal-set --sections show --show 2`
(hit lines only; every hit line was read in place, with its neighbouring lines).

**Records used, not re-run:**
- CSV ↔ PM clocks: `sources/p2-instructions-csv/p2-instructions-csv-complete-extraction-audit.md:137-138`
  (opcode tables and IN BRIEF agree with the CSV on every row compared; no clocks disagreement) and `:130-133`
  (footnote marks 103/103). The tool compares IN BRIEF clocks for every CSV row that has an IN BRIEF row,
  matched or not (`reconcile-instruction-csv.py:707-718`).
- DS clocks column: `sources/p2-datasheet/p2-datasheet-complete-extraction-audit.md` §11.2 (`:372-421`): 407
  rows against our derived table; the three disagreements are F-722 capture defects in our table, settled by the
  page and the CSV.

**Keyword noise (read, out of this topic):** the "clock cycles" hits in the smart-pin and ADC mode text
(SD `:3925-4499`, `:4644-4723`; HM `:1076-1430`, `:1527-1576` apart from `:1562-1566`) are mode parameters,
topics 6 and 7; the streamer lines SD `:1407-1409` are topic 12 (E-061 there); SD `:1200`, `:1705`, `:1861`,
`:1869`, `:2633`, `:4928`, ROM `:1043`, v55 `:1071`, `:1122`, `:1214`, PM `:961-963`, `:1073-1475` (ALTx
"pipeline only"), `:3763-3831` are not timing statements. v55 `:400` (BRK handled early in the pipeline) is
E-063, topic 10, and is not counted here.

## Fact table (each fact read at its passage)

| # | Fact | Passages |
|---|---|---|
| T1 | Pipelined instructions effectively take 2 clocks; five stages | SD:286; HM:393-394, :400; DS:618-619, :60; PM:447, :3122, :3128; CSV every 2-clock row (Math and Logic all `2,same,2,same`); ROM:174 (`rep #2,#31` = 31×4 clocks); SD:764, :3850; HM:1015 |
| T2 | First instruction after a taken branch: "at least four" (SD) / "at least five" (HM, DS prose); tables give a taken branch 4 in cog/LUT | SD:286; HM:395, :439; DS:622; CSV:426 (`JMP #{\}A` 4), :193 (DJNZ `2 or 4`); DS:1743, :1748; PM:796-797, :810 (`# or #` = not branching / branching), :2188-2206; ROM:774-775 (`+2 gets 4 clocks/djnz`, `djnz y,#$`); SD:874 (2+3+4 = 9, `_RET_` routine 4, loop 13) |
| T3 | Conditionally cancelled instruction takes 2 clocks | SD:286 ("taking two clock cycles"), :881; HM:396 ("two clocks (or at least five clocks, if following a branch)"); DS:620-621 (no count); PM:1979 |
| T4 | Branch to a hub address: minimum 13 clocks, +1 if the target is not long-aligned | SD:351; HM:459, :395, :439 ("13 or 14"); DS:656-657; PM:1672 (CALLA/CALLB page); CSV/DS/PM hub column `13...20` |
| T5 | Extra clock on CALLA/CALLB: "target isn't long-aligned" (PM page) / "+1 if crosses hub long" (tables) | PM:1667-1672; PM:5175; DS:1728-1734, :1779-1780; CSV:14 (hub-exec header cell), :344, :346, :428-429 |
| T6 | SKIPF in hub exec: `ILLEGAL` (tables) / "revert to SKIP behavior" (SD) | CSV:350 (SKIPF row); DS:1770; PM:5152; SD:856 |
| T7 | Hub RAM random access: wait up to #cogs−1 clocks; RDxxxx 9…16, WRxxxx 3…10 (8 cogs) | SD:3001; DS:724, :729; HM:541, :546 ("as many as 16 clock cycles"); CSV:176-178, :245-248; DS:1827-1841 |
| T8 | FIFO / block transfers: one long per clock; RFxxxx/WFxxxx 2 clocks; RDFAST/WRFAST no-wait 2; FBLOCK 2 | SD:2999-3001, :3043, :3045, :3055, :3118; HM:550-551; DS:719-722, :732; CSV:250-252, :274-281; DS:1804 |
| T9 | CORDIC: issue on the hub slot (every #cogs clocks), results 55 clocks later; pipeline 54 clocks; GETQX 2…58, 2 when none in progress | SD:184, :3315, :3413; HM:656, :532; DS:93, :920-923; PM:447 ("54 clock cycles each"); CSV:259-260, :282-283; DS:2011-2019 |
| T10 | Bytecode executor overhead 6 clocks | SD:897, :1073, :874; DS:66 |
| T11 | WAITX = 2 + D; WYPIN → busy poll three clocks later (`WAITX #1`) | CSV:290; DS:2104, :867; PM:5800-5802; SD:4707-4710; HM:1562-1566; ROM:784; v55:3520 |
| T12 | Single-instruction counts: COGATN 2, DRVNOT 2, BRK 2, GETCT 2, smart-pin instructions 2, IN drops two clocks after ack | SD:2017, :764, :3847; HM:994, :1010; DS:1289, :1611, :1854, :1939, :2085; CSV:173-174, :241-244, :284, :355, :364, :404; PM:5525-5527, :5776-5778; v55:3545 |
| T13 | System counter increments every clock | SD:186; HM:497; CSV:284; v55:837 |
| T14 | Instruction-to-pin timing: OUT/DIR +3 clocks, INx 3 clocks old, TESTP 2 | SD:1987, :1997, :2005; HM:968, :971, :974; DS:1014, :1026, :1032-1033 |
| T15 | Waits and interrupts: no interrupt branch while stalled in WAITx; REP holds interrupts | SD:2352, :2354, :775; PM:4232 (and the nine like lines to :4395); ROM:775 ("djnz allows interrupts, unlike waitx"); v55:3511 ("use REP to stall all interrupts (including debug)"); v55:2876, :2922; CSV:257 (REP shielded `✔+code`) |

## Pair table (21 pairs)

| Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|
| SD–v55 | CONFLICT | T15 REP and interrupts; T13 | SD:775 "Interrupts will be ignored during REP looping" against v55:3511 "use REP to stall all interrupts"; SD:2352 agrees with v55. T13: SD:186 / v55:837 agree | **E-052** (`CONFIRMED`, `SOURCE-ERRATA.md:1589`) | E-052 is kind (i), SD against itself; v55:3511 is a second-document witness on the `:2352` side (held, not lost). Proposed: add v55:3511 as a context row to E-052, not a new entry. v55's "(including debug)" is beyond EF-157's coverage (E-052 names the debug interrupt as untested) |
| SD–HM | CONFLICT | T2; T3; also T1, T4, T7, T8, T9, T11, T12, T13, T14 agree | SD:286 "at least four clock cycles" against HM:395, :439 "at least five"; T3: SD:286 "taking two clock cycles" against HM:396 "(or at least five clocks, if following a branch)" (the same disagreement on the post-branch case) | **E-035** (`CONFIRMED`, `SOURCE-ERRATA.md:1172`) | E-035 cites HM `p2-hardware-manual-text.txt:394`, `:438`; in the current capture these are `p2-hardware-manual-text-2026-11-27.txt:395`, `:439` (re-point). Precision notes (AGREE): T4 HM "13 or 14" (:395) and "minimum of 13 … one additional" (:459) against SD:351; T7 HM "as many as 16 clock cycles" (:546) against SD "#cogs-1" (:3001); T9 HM "once every eight clocks" (:532, :656) against SD "1/2/4/8/16 (#cogs)" (:184). Q1 (fact-level) also applies |
| SD–DS | CONFLICT | T2; T6; T1, T3, T4, T7, T8, T9, T10, T11, T12, T14 agree | T2: SD:286 "four" against DS:622 "five"; T6: SD:856 against DS:1770 `2 / ILLEGAL` | **E-035**; **E-058** (`CONFIRMED`, `SOURCE-ERRATA.md:1728`) | T3 precision: DS:620-621 gives no clock count, SD:286 gives two. T7: DS "up to 7 clocks" (:724) = SD "#cogs-1" for 8 cogs. T9: DS "every 8 clocks" (:93) against SD "every 1/2/4/8/16 (#cogs)". T10: DS "6-clock custom-bytecode executor" (:66) = SD "overhead of only 6 clocks" (:897). Q1 also applies |
| SD–PM | CONFLICT | T6; T1, T2, T3, T4, T9, T11, T12 agree | SD:856 against PM:5152 `2 / ILLEGAL` | **E-058** | T2 agrees: PM's taken-branch 4 (:796, :2188) fits SD "at least four" and SD:874's arithmetic. T5: PM page :1672 states SD's general rule (:351); PM's table footnote :5175 is E-036's other side, carried in E-036 as context only for SD. T9: PM:447 "54 clock cycles" = SD:3413 "the pipeline is 54 clocks long" (SD:3315 "Fifty-five clocks later" is a different interval) — AGREE with note. Q1 also applies |
| SD–CSV | CONFLICT | T6; T1, T2, T7, T8, T9, T11, T12, T13 agree | SD:856 against CSV SKIPF row `2,ILLEGAL,2,ILLEGAL` (E-058 locator `…csv:350`) | **E-058** | T2 agrees (CSV taken branch 4, :426; EF-INDEX.md:169 records "the measured 6 agrees with CSV + SD:286"). T7: CSV 16-cog column 9…24 = SD "#cogs-1". T8: SD:3043, :3045, :3055, :3118 = CSV RDFAST "2 or …", FBLOCK 2, RFxxxx/WFxxxx 2. T5: CSV's "+1 if crosses hub long" (:14) is E-036's table side; SD:351 is E-036 context, not a side. Q1 also applies |
| SD–ROM | AGREE | T1, T2, T11, T15 | SD:286, :755, :764 / ROM:174 (REP body of two 2-clock instructions = 4 clocks per pass, no loop overhead); SD:286 "at least four" / ROM:774 "4 clocks/djnz"; SD:4707-4710 / ROM:784 (`waitx #1` for WYPIN→RDPIN latency); SD:2354 / ROM:775 (interrupts not taken in WAITx) | — | ROM comments are Parallax's running code's own counts |
| v55–HM | AGREE | T11, T13 | v55:3520 `waitx ##20_000_000/100 'allow 10ms'` / HM:1566 (WAITX 2+D); v55:837 / HM:497 | — | — |
| v55–DS | AGREE | T11, T12, T13 | v55:3520 / DS:867 (same clock-switch wait), DS:2104 `2+D`; v55:3545 "BRK … taking two clocks" / DS:1939 `2`; v55:837 / DS:2085 | — | — |
| v55–PM | AGREE | T11, T12 | v55:3520 / PM:5802 `2 + D`; v55:3545 / PM:5527 `2`; v55:837 / PM:5778 | — | PM has no REP page (IN BRIEF only, `:5113` `2 / 2`), so T15 is not shared |
| v55–CSV | AGREE | T11, T12, T13, T15 | v55:3520 / CSV:290 `2 + D`; v55:3545 / CSV:355 BRK `2`; v55:837 / CSV:284 "CT++ on every clock"; v55:3511 / CSV:257 REP "Next Inst Shielded from Interrupt" `✔+code` | — | — |
| v55–ROM | SILENT | — | v55 hits :400, :837, :2876, :2922, :3511, :3548; ROM hits :174, :774, :1043 | — | No fact in common: v55 speaks to REP holding interrupts, BRK and WAITX at 10 ms; the ROM to REP-body timing, the DJNZ loop and WAITX for pin latency |
| HM–DS | AGREE | T1, T2, T3, T4, T7, T8, T9, T14 | HM:394 / DS:619; HM:395, :439 / DS:622 (both "five"); HM:396 / DS:620-621; HM:459 / DS:656-657; HM:546 / DS:724; HM:550 / DS:732; HM:656 / DS:920-923; HM:968-974 / DS:1014-1033 | — | T3 precision: HM gives the count (two, five after a branch), DS gives none. T7: HM "as many as 16" for a whole RDxxxx = DS "up to 7" wait + the 9-clock base (CSV 9…16). Both sit on E-035's "five" side together; they do not disagree with each other |
| HM–PM | CONFLICT | T2; T1, T3, T4, T7, T9, T12 agree | HM:395, :439 "at least five" against PM:796-797 `4 / 13–20` and PM:2188 `2 or 4 / …` read by PM:810's own key ("if branching"): a taken `DJNZ`/`JMP` back to itself is the instruction after a taken branch, 4 clocks by PM, at least 5 by HM | **E-035** (proposed witness row) | E-035's sides are SD against HM and DS; PM's table is a further witness on SD's side (EF-INDEX.md:169). Proposed: add PM's tables as a row to E-035, not a new entry. T9: PM:447 "54" against HM:656 "55 clocks later" — AGREE with note (see SD–PM). T5: HM:459 = PM:1672; PM:5175 is E-036's table side, HM is context only. Q1 also applies |
| HM–CSV | CONFLICT | T2; T1, T7, T8, T9, T11, T12, T13 agree | HM:395, :439 against CSV:426 `JMP #{\}A` `4`, CSV:193 DJNZ `2 or 4` | **E-035** (proposed witness row) | As HM–PM. EF-INDEX.md:169 already reads the CSV with SD:286. T7: HM:546 "as many as 16" = CSV RDxxxx 9…16. Q1 also applies |
| HM–ROM | CONFLICT | T2; T1, T11 agree | HM:395, :439 "at least five" against ROM:774-775 `'+2 gets 4 clocks/djnz` on `djnz y,#$` | **E-035** (proposed witness row) | T11: HM:1562-1566 / ROM:784 agree. The ROM's count is the code's own timing comment; it is on SD's side of E-035 |
| DS–PM | CONFLICT | T2; T5; T1, T4, T6, T7, T9, T11, T12 agree | T2: DS:622 "five" against PM:796, :2188 (taken branch 4); T5: DS:1779-1780 "+1 if crosses hub long" on CALLA/CALLB (:1728-1734) against PM:1672 "+1 clock cycle if target address isn't long-aligned" | **E-035**; **E-036** (`CONFIRMED`, `SOURCE-ERRATA.md:1196`) | DS's own table gives the same taken-branch 4 (:1743, :1748), so on T2 DS is also against itself (E-035's secondary kind (i)). T6 agrees (both `ILLEGAL`, E-058's same side). Tables: DS and PM are not compared row by row by any record; the rows read here agree (see NOT CHECKED). E-036 cites PM `pasm2-manual-text.txt:1671`, `:5174`; current capture `:1672`, `:5175` (as the CSV audit `:155` already notes) |
| DS–CSV | CONFLICT | T2; T1, T4, T5, T6, T7, T8, T9, T11, T12 agree | DS:622 "at least five" against CSV:426 `4`, :193 `2 or 4` | **E-035** (proposed witness row) | DS's own table agrees with the CSV on every row read: :1725-1777, :1788-1799, :1804, :1827-1841, :1854, :1860, :1890, :1919, :1939, :2011-2026, :2046, :2061, :2072, :2085, :2091, :2104 against CSV :25-430 rows. Footnote placement agrees (DS "1" on the starred CSV rows; RDBYTE/WRBYTE unmarked in both). Q1 also applies |
| DS–ROM | CONFLICT | T2; T1, T11 agree | DS:622 "five" against ROM:774-775 4 clocks per taken DJNZ | **E-035** (proposed witness row) | DS's own DJNZ row (:1743 `2 or 4`) agrees with the ROM |
| PM–CSV | CONFLICT | T5; T1, T2, T4, T6, T8, T9, T11, T12 agree | PM:1667-1672 `5–12^{2} / 14–32^{2}`, `^{2}` "+1 clock cycle if target address isn't long-aligned in Hub RAM" against CSV:344, :346, :428-429 `5...12 *` / `14...32 *` with CSV:14 "* +1 if crosses hub long" | **E-036** (proposed witness row) | E-036's sides are the PM page against the DS table and the PM summary; the CSV carries the table wording (CSV audit `:155`). Proposed: add the CSV as an "Against" row to E-036. All clocks agree otherwise (CSV audit `:137-138`, footnotes 103/103 `:130-133`) |
| PM–ROM | AGREE | T1, T2, T11, T15 | PM:2188 `2 or 4` / ROM:774 4 per taken DJNZ; PM:5802 `2 + D` / ROM:784; PM:4232 "no interrupts are processed … until the wait condition ends" / ROM:775 "djnz allows interrupts, unlike waitx"; PM:447 / ROM:174 | — | — |
| CSV–ROM | AGREE | T1, T2, T11 | CSV:365 TESTP `2`, RCL (Math and Logic) `2` / ROM:174-176; CSV:193 DJNZ `2 or 4` / ROM:774-775; CSV:290 `2 + D`, :243 WYPIN `2` / ROM:782-784 | — | — |

**Counts:** 21 pairs = AGREE 8 · CONFLICT 12 · SILENT 1 · UNDECIDED 0 (one fact-level open question, Q1,
inside pairs that are CONFLICT on other facts; it changes no pair verdict).

**Existing E-rows linked:** E-035 (8 pairs: SD–HM, SD–DS, HM–PM, HM–CSV, HM–ROM, DS–PM, DS–CSV, DS–ROM; the
T3 post-branch case sits inside SD–HM), E-036 (2 pairs: DS–PM, PM–CSV), E-052 (1 pair: SD–v55), E-058 (3 pairs:
SD–DS, SD–PM, SD–CSV; DS, PM and the CSV agree with each other on its table side). The negative control's
topic-2 entries (E-035, E-036, E-058) are all found again. Seen on this topic's passages
with no document pair: **E-059** (`CONFIRMED`, `SOURCE-ERRATA.md:1751`; PM:2193 … :4216 against EF-136, kind
(iv)); **E-061** (`:1799`, SD:1407, topic 12); **E-063** (`:1842`, v55:400, topic 10).

**NEW-n:** none filed as a conflict. NEW-1 below is drafted only for Q1 and is not counted.

## Proposed additions to existing entries (not re-files; the arbiter decides)

1. **E-035** — add witness rows on the "four"/table side: the instruction CSV (`…Sheet1.csv:426` `JMP #{\}A`
   `4`, `:193` DJNZ `2 or 4`); the PASM2 Manual's opcode tables read with its own key (`:810`, `:796-797`,
   `:2188`); the Datasheet's own table (`p2-datasheet-text.txt:1743`, `:1748`, so the Datasheet also disagrees
   with itself); the ROM booter's comment (`rom_booter_v33_01j.lst:774-775`); and the Silicon Doc's own loop
   arithmetic (`silicon-doc-text.txt:874`). Re-point the HM locators to `p2-hardware-manual-text-2026-11-27.txt:395`,
   `:439`, and add HM `:396` (the cancelled-instruction "at least five clocks, if following a branch").
2. **E-036** — add the CSV as an "Against" row (`…Sheet1.csv:14` header footnote; CALLA/CALLB rows `:344`, `:346`,
   `:428`, `:429`); re-point PM `:1671` → `:1672`, `:5174` → `:5175`.
3. **E-052** — add Spin2 v55 `spin2-v55-text-2026-11-27.txt:3511` as a context row on the `:2352` side.

## Q1 (fact-level, undecided) and the draft it would need

**Q1.** The tables split branch clocks by where the branch **executes** — PM:810 *"the number of clock cycles if the
instruction is executing from Reg or LUT RAM (left of the slash) and … if executing from Hub RAM (right of the
slash)"*; the CSV's headers `- Cog Exec Mode - LUT Exec Mode -` / `- Hub Exec Mode -` (CSV:10-16) — and give
`JMP` 4 / 13…20 (PM:796, CSV:426, DS:1748). SD, HM and DS tie the 13-clock cost to the **target**: *"Branching to a
hub address takes a minimum of 13 clock cycles"* (SD:351, HM:459, DS:656) and *"There is no special consideration
when taking branches to a cog register address"* (SD:344, :346; HM:451, :454; DS:644, :648). Read literally, a
cog-executed `JMP` to a hub target is 4 by the tables and at least 13 by the prose, and a hub-executed `JMP` to a
cog target is 13…20 by the tables and unremarkable by the prose. EF-152 (`CONFIRMED`, `EF-INDEX.md:193`; ledger
`P2-EMPIRICAL-FINDINGS.md:2467`, relation `:2470`) measured hub→cog 4 and hub→hub 13..20, and its relation line
judges this *"a refinement of the table's reading, not a contradiction"* — but it read the CSV, which has no
explicit key; it did not weigh PM:810's explicit definition. HM attributes the 13/14 to the instruction after the
branch (`:395`, `:439`), which reconciles HM with a cog-executed 4. **Is the tables' execution-location key against
the prose's target rule a document-against-document conflict (file NEW-1), or the refinement EF-152 records (file
nothing)?** Every pair it touches (SD–PM, SD–CSV, SD–DS, HM–PM, HM–CSV, DS–PM, DS–CSV) is already CONFLICT on
another fact, so no pair count moves. The served side is already **F-658** (`CONFIRMED`,
`P2KB-CORRECTION-FINDINGS.md:523`): no new F-entry is owed either way.

**Draft NEW-1 (only if Q1 is ruled a conflict):**

## E-NEW-1 — the instruction tables key branch clocks to where the branch executes; the Silicon Doc, Hardware Manual and Datasheet key the 13-clock cost to a hub target · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **PASM2 Manual**, 2022-11-01 | *Opcode Tables*, the Clocks column key; the CALL example table | *"Two values or ranges separated by a slash "/" … is the number of clock cycles if the instruction is executing from Reg or LUT RAM (left of the slash) and the number of clock cycles if executing from Hub RAM (right of the slash)."*; `4 / 13–20` | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:810`, `:796-797` |
| Same | **P2 Instructions v35 – Rev B/C Silicon** | the clock-column headers; `JMP #{\}A` | `Clock Cycles (8 cogs) - Cog Exec Mode - LUT Exec Mode -` / `… - Hub Exec Mode -`; `4,13...20` | `sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:10-16`, `:426` |
| Same | **P2 Datasheet**, 2022/11/01 | p.40, Branch Instructions, `Clocks Cog & LUT / Hub` | `JMP #{\}A … 4 / 13...20` | `sources/p2-datasheet/p2-datasheet-text.txt:1722-1724`, `:1748` |
| Against | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §REGISTER EXECUTION, §LOOKUP EXECUTION, §HUB EXECUTION | *"There is no special consideration when taking branches to a cog register address."* · *"Branching to a hub address takes a minimum of 13 clock cycles."* | `sources/silicon-doc/silicon-doc-text.txt:344`, `:346`, `:351` |
| Against | **P2 Hardware Manual**, 2022-11-01 | §Execution, Register / Lookup / Hub Execution | *"There are no special considerations when branching to a cog register address."* · *"Branching to a hub address takes a minimum of 13 clock cycles."* | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:451`, `:454`, `:459` |
| Against | **P2 Datasheet**, 2022/11/01 | p.15, Register / Lookup / Hub Execution | as the Hardware Manual | `p2-datasheet-text.txt:644`, `:648`, `:656` |

**OUR FINDING.** The tables say what a branch costs by where it executes; the prose says what a branch costs by
where it lands. For a branch whose source and target are in different memories the two readings give different
figures. **What the chip does is a bench result:** `EF-152` (`CONFIRMED`, `EF-INDEX.md:193`; ledger `:2467`,
relation `:2470`) found hub→cog and hub→LUT `JMP #\` 4 and hub→hub 13..20, and `EF-153` (`:2480`) the same for an
explicit `CALLD`; the target decides. A cog→hub branch is not measured in either entry. This row does not restate
them.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: key the hub column to the target, in the
tables' legend. Erratum.

**Evidence tier:** the documents read directly, plus `EF-152`, `EF-153`. · **Reached our KB?** **Follows the
tables:** the served conflict is F-658 (`P2KB-CORRECTION-FINDINGS.md:523`; 16 locations, including
`language/pasm2/concepts/execution_modes.yaml:110` "Not documented: a separate figure for a branch whose target is
in cog or LUT" and `language/pasm2/jmp.yaml:17`). Found by the formal-set conflict sweep, topic 2.

## Served-YAML conflicts proposed for P2KB-CORRECTION-FINDINGS.md

None new. Every conflict above links an E-row whose *Reached our KB?* already records the served state (E-035:
serves "at least four", names the five; E-036: `calla.yaml:22`, `callb.yaml:24`; E-052: F-661; E-058:
`skipf.yaml:18-19` serves the measured behaviour). Q1's served side is F-658. The CORDIC 54/55 note (T9) is
served as two facts already: `language/spin2/concepts/cordic_solver.yaml:113`, `architecture/cordic.yaml:23`
(read only to compare).

## NOT CHECKED

- DS clocks against the CSV row by row: no record compares them directly (DS audit §11.2 compares DS with our
  derived table; the CSV tool does not take the DS as a witness). The DS rows named in the DS–CSV pair row were
  read against the CSV here (not counted by a script) and all agree; every other DS row rests on §11.2
  transitively, through a derived table whose own provenance against the CSV was not checked.
- DS clocks against PM tables: compared only through the rows read above.
- The CSV's 16-cog columns: read for T7 only.
- No rendered page was read; every passage is a text capture.
