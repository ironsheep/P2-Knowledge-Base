# Topic 3 — clock, HUBSET and PLL: pair results (task «#502», topic 3)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, k = 11, **55 pairs**.
Passages: `python3 engineering/tools/validation/sweep-topic-matrix.py --formal-set --sections show --show 3`.
Every capture below was read at its passages and around them; lower-case `hubset` code lines in the ROM
listing are not keyword hits (mnemonics are matched upper-case only) and were read as the ROM's own statements.

**Capture keys** (all under `engineering/ingestion/sources/`):

| Key | Document | Capture |
|---|---|---|
| SD | Propeller 2 Documentation v35 (Silicon Doc) | `silicon-doc/silicon-doc-text.txt` |
| V55 | Spin2 Documentation v55 | `spin2-v55/spin2-v55-text-2026-11-27.txt` |
| HM | P2 Hardware Manual, 2022-11-01 | `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` |
| DS | P2 Datasheet, 2022/11/01 | `p2-datasheet/p2-datasheet-text.txt` |
| SPEC | P2 Spec Sheet, 10/13/2021 | `p2-spec-sheet/p2-spec-sheet-text.txt` |
| PASM2 | PASM2 Manual, 2022-11-01 | `pasm2-manual/pasm2-manual-text-2026-11-27.txt` |
| CSV | P2 Instructions v35 Rev B/C | `p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` |
| ROM | ROM Booter v33_01j listing | `rom-booter/rom_booter_v33_01j.lst` |
| EVAL | #64000 Eval Board Rev C guide v2.0 | `p2-eval-board/p2-eval-board-text.txt` |
| EC | P2 Edge Module #P2-EC v3.0 (Rev D) | `edge-standard-module/edge-standard-module-text.txt` |
| EC32 | P2 Edge Module #P2-EC32MB v2.0 (Rev B) | `edge-32mb-module/edge-32mb-module-narrative.txt` |

Marginal cells read first: SPEC's one hit passage (`SPEC:34-37`) — the spec sheet also states the clock
ceiling at `SPEC:12` and `SPEC:39`, which carry no keyword and were read; the CSV's one line (`CSV:265`, the
HUBSET row).

## Fact table (what each document states on topic 3)

| Fact | SD | V55 | HM | DS | SPEC | PASM2 | CSV | ROM | EVAL | EC | EC32 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RCFAST | 20 MHz+, nominally 24 MHz (`:217`, `:2613`, `:2724`) | 20 MHz+ (`:5619`) | ~24 MHz (`:203`); 20 MHz+ (`:596`, fn `:599`) | 20/24/30 MHz (`:2197`); 20+ nominally ~24 (`:133`, `:834`) | ~24 MHz (`:34`) | — | — | `rc_max = 30_000_000` (`:154`); `23_000_000 ' RCFAST` commented (`:2389`) | — | — | — |
| RCSLOW | ~20 kHz, 130 µA (`:221`, `:2723`) | ~20 KHz (`:5616`) | ~20 kHz (`:203`, `:595`) | 12/20/30 kHz (`:2196`) | ~20 kHz, ~130 µA (`:34-35`) | — | — | `hubset #1 'set 20KHz oscillator` (`:763`) | — | — | — |
| Crystal range | 10-20 MHz crystals (`:2615`) | — | 10-20 MHz crystal (`:204`, `:564`) | 1-50 MHz (`:2199`) | — | — | — | — | 20 MHz crystal (board) | 20 MHz TCXO (board) | 20 MHz TCXO (board) |
| Load caps | 7.5/15 pF crystals (`:218`); 15/30 pF per pin (`:2710`, `:2715`) | 15/30 pF per XI/XO, 16 MHz threshold (`:5629`) | 15/30 pF per pin (`:585-586`) | 7.5/15 pF crystals (`:134`); 15/30 pF per pin (`:820-822`); Cin 15 pF ≥16 MHz, 30 pF <16 MHz (`:2204-2205`) | "internal loading caps" (`:36`) | — | — | — | **9 pF internal** (`:389`) | **9 pF internal** (`:163`) | **9 pF internal** (`:193`) |
| VCO range | 100-200 MHz (`:2643`, `:2730`) | — | **100-350** (`:575`, E-003); 100-200 (`:604`) | 100-200 (`:793`, `:850`) | — | — | — | — | — | — | — |
| PLL / clock top | **pushed to 350 MHz** VCO/1 (`:2682`); 390 MHz prototype at room temp (`:84`, history) | — | nominal 180 MHz @ 105 °C (`:205`) | PLL 3.33 / 180 / **320 MHz** (`:2200`, fn `:2209`) | 180 typical, **320 extended** (`:39`), "up to 320 MHz" (`:12`) | — | — | — | 180 recommended; >300; 390 unsupported experiments (`:22`, `:58-59`, `:419-420`) | 180; >300; 320 early users (`:53-54`, `:172-173`) | 180; >300; up to 320 (`:78-79`, `:212-213`) |
| Clock word | `%0000_xxxE_…` (`:2602`), `%0000_000E_…` (`:2621`), 25 bits (`:2619`) | `%CC_SS` per mode (`:5582-5626`) | `%0000_000E_…` (`:568`) | same (`:775`) | — | — | — | same (`:2759`); `zerox x,#24` keeps 25 bits (`:586`) | — | — | — |
| Switch sequence | RCFAST, enable, wait 10 ms, switch (`:2734-2741`) | `clkmode_ & !3`, wait 10 ms, `clkmode_` (`:5646-5648`, `:5740-5742`) | same as SD (`:610-620`) | same (`:858-875`) | — | — | — | Prop_Clk: `andn y,#%11`, hubset, 5 ms, full (`:586-595`) | — | — | — |
| Leaving the PLL | **keep %PPPP=%1111 and %CC**, SS → %00/%01 (`:2726`) | CLKSET "employing the prior values" (`:5677`) | **HUBSET #$F0 / #$F1** (`:600`) | **HUBSET #$F0 / #$F1** (`:837-839`) | — | — | — | — | — | — | — |
| Reboot form | `HUBSET ##$1000_0000` (`:2864`) | — | **`HUBSET #$1000_0000`** (`:310`) | `HUBSET ##$1000_0000` (`:1378-1379`) | — | — | `{#}D` in a 9-bit D field (`:265`) | `hubset ##$1000_0000` = AUGD + HUBSET (`:2154-2155`) | — | — | — |
| Other HUBSET words | WP/debug `%0010_…_xxLW_D16` (`:2604`, `:2747`); filter `%0100_…_xxxR_RLLT_TTTT` (`:2605`); "Seed Xoroshiro128**" (`:2606`) | — | PRNG Xoroshiro128** (`:519-526`) | — | "Xoroshiro128" (`:57`, outside T3 hits) | lists clock, write-protect, debug, filter, PRNG, reset (`:308`) | — | comment block: **`%001P_…`**, **`%01RR_…_0LLT_TTTT`**, **"Seed Xoroshiro128+"** (`:2758-2764`) | — | — | — |
| PRNG seed | SETB x,#31 (`:2856`, E-025) | — | SETB x,#31 (`:523`) | — | — | — | — | `bith y,#31 'seed via hubset` (`:178`) | — | — | — |
| CLKFREQ/CLKMODE update | — | CLKSET updates both; HUBSET(Value) only executes HUBSET (`:2429-2430`, `:5673-5677`) | **"When set via the HUBSET or ASMCLK instructions, the run time CLKFREQ and CLKMODE values reflect the current System Clock speed"** (`:317`) | — | — | reserved CLKFREQ/CLKMODE/CLKSET (`:5941-5943`) | — | — | — | — | — |
| HUBSET row | encoding `EEEE 1101011 00L DDDDDDDDD 000000000` (`:5233`) | `HUBSET(Value)` (`:2429`) | — | "Set hub configuration to D." 2...9 (`:1799`) | — | "Set hub configuration to D." 2...9 (`:5209-5211`) | same encoding and text, 2...9 / 2...17 (`:265`) | opcodes `fd640200`, `fd62ca00` decode to that encoding (`:763`, `:179`) | — | — | — |
| Edge clock source | — | — | Edge Rev C drives a crisp clock into XI (`:1883`) | — | — | — | — | — | — | TCXO (`:52`, `:78`, `:159`, `:447`) but "on-chip crystal oscillator … **drives the 20 MHz crystal**" (`:163-164`) | TCXO (`:77`, `:119`, `:190`) but same sentence (`:193-194`) |

## Pair results (55)

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | AGREE | RCFAST/RCSLOW; %CC/%SS codes; load caps; enable-wait-switch sequence; safe switching | SD:2613, 2696-2724, 2734-2741 · V55:5582-5629, 5646-5648, 5677 | — | V55 waits 10 ms also for crystal-only modes (V55:5741) where SD allows 5 ms (SD:2722): different precision. V55's CLKSET "employing the prior values" is consistent with SD's keep-the-settings rule (NEW-4 context). |
| 2 | SD–HM | CONFLICT | (a) VCO range; (b) leaving the PLL; (c) reboot operand form | (a) SD:2643, 2730 · HM:575 · (b) SD:2726 · HM:600 · (c) SD:2864 · HM:310 | E-003 (`RESOLVED`, SOURCE-ERRATA.md:298); NEW-4; NEW-5 | Agree on clock word, fields, %CC/%SS tables, PLL example, Prop_Clk steps, RCFAST, 10-20 MHz crystals. Both print SETB (E-025) — agree with each other there. |
| 3 | SD–DS | CONFLICT | (a) crystal range 10-20 vs 1-50 MHz; (b) PLL top 350 vs 320; (c) leaving the PLL | (a) SD:2615 · DS:2199 · (b) SD:2682 · DS:2200 · (c) SD:2726 · DS:837-839 | E-007 (`RESOLVED`, :419); NEW-1; NEW-4 | (a) is E-007's framing (recommended use vs limits) with SD on the HM side; E-007 names only HM and DS — propose adding SD as a Framing-A side, not a new row. Agree on VCO 100-200 (E-003's agreeing sides), the tables, the PLL example, RCFAST nominal 24, 130 µA, six clock modes. |
| 4 | SD–SPEC | CONFLICT | PLL / clock top | SD:2682 · SPEC:12, 39 | NEW-1 | Agree on ~24 MHz / ~20 kHz RC, ~130 µA, six clock modes, internal loading caps, 3-stage fractional PLL. |
| 5 | SD–PASM2 | AGREE | HUBSET's configuration functions | SD:2598-2606 · PASM2:308-309 | — | PASM2 lists clock, write-protect, debug, filter, PRNG, reset; SD's selector table has the same five words. |
| 6 | SD–CSV | AGREE | HUBSET encoding | SD:5233 · CSV:265 | — | Identical encoding. |
| 7 | SD–ROM | CONFLICT | (a) non-clock HUBSET layouts and PRNG name; (b) PRNG seed instruction | (a) SD:2604-2606, 2747 · ROM:2758-2764 · (b) SD:2856 · ROM:178 | NEW-6; E-025 (`CONFIRMED`, :918) | Agree on the clock word (ROM:2759), reboot `%0001` (ROM:2760), RCSLOW before shutdown, Prop_Clk steps (SD:4870-4875 · ROM:578-597), RCFAST ≤ 30 MHz. (b): the ROM's own seeding uses BITH; E-025's sides are the CSV and pnut-ts — propose the ROM line as a further Against side. |
| 8 | SD–EVAL | CONFLICT | on-chip load capacitance | SD:218, 2710, 2715 · EVAL:389 | NEW-2 | EVAL's 390 MHz "unsupported experiments" (EVAL:419-420) matches SD's 390 MHz prototype note (SD:84). 20 MHz crystal is inside SD's 10-20 MHz (board fact). "three multiply and divide registers" (EVAL:394) names SD's %D/%M/%P fields loosely: wording, not a value conflict. |
| 9 | SD–EC | CONFLICT | on-chip load capacitance | SD:218, 2710, 2715 · EC:163 | NEW-2 | EC's 320 MHz early-user note does not contradict SD's 350 (a report under the ceiling). |
| 10 | SD–EC32 | CONFLICT | on-chip load capacitance | SD:218, 2710, 2715 · EC32:193 | NEW-2 | As pair 9. |
| 11 | V55–HM | CONFLICT | whether HUBSET/ASMCLK update the run-time CLKFREQ/CLKMODE | V55:2429-2430, 5660-5677 · HM:317 | NEW-7 | Agree on RCFAST/RCSLOW, the clock-setting constants (HM:317 lists five; V55 adds `_errfreq`: different precision), %CC/%SS, reserved words (HM:1804). HM's #$F0 recipe and V55's "prior values" are not set against each other here: V55 gives no HUBSET word for CLKSET. |
| 12 | V55–DS | AGREE | load-cap threshold; RC frequencies; sequence | V55:5629 · DS:2204-2205 · V55:5616-5622 · DS:2196-2197, 834 · V55:5646-5648 · DS:865-868 | — | V55's 15 pF ≥ 16 MHz / 30 pF < 16 MHz is DS's Cin Mode 2 / Mode 3 exactly. V55 `_xinfreq = 100_000_000` (V55:5612) is inside DS's direct-drive DC-200 MHz. |
| 13 | V55–SPEC | AGREE | RC frequencies; clock top | V55:5616-5622, 5602 · SPEC:34, 39 | — | V55's 297.5 MHz example is under SPEC's 320 MHz. |
| 14 | V55–PASM2 | AGREE | CLKFREQ / CLKMODE / CLKSET / HUBSET names | V55:1517-1518, 2429-2430 · PASM2:5941-5943, 6122 | — | |
| 15 | V55–CSV | AGREE | HUBSET's role | V55:2429 · CSV:265 | — | Thin: "Execute HUBSET instruction using Value" / "Set hub configuration to D." |
| 16 | V55–ROM | AGREE | HUBSET #1 = RCSLOW; partial-then-full switch | V55:5745 · ROM:763, 2774 · V55:5740-5742 · ROM:586-595 | — | Same method; V55 waits 10 ms, the ROM's Prop_Clk 5 ms with the sender adding 10 ms (different contexts). |
| 17 | V55–EVAL | CONFLICT | on-chip load capacitance | V55:5629 · EVAL:389 | NEW-2 | V55's "assumes 20 MHz crystal" (V55:5587) and DEBUG default 20 MHz crystal mode (V55:5625) fit EVAL's 20 MHz crystal. |
| 18 | V55–EC | CONFLICT | on-chip load capacitance | V55:5629 · EC:163 | NEW-2 | |
| 19 | V55–EC32 | CONFLICT | on-chip load capacitance | V55:5629 · EC32:193 | NEW-2 | |
| 20 | HM–DS | CONFLICT | (a) VCO range; (b) clock limits framing; (c) reboot operand form | (a) HM:575 · DS:793, 850 · (b) HM:204 · DS:2198-2200 · (c) HM:310 · DS:1378-1379 | E-003 (`RESOLVED`, :298); E-007 (`RESOLVED`, :419); NEW-5 | Agree on the leaving-the-PLL recipe (both #$F0/#$F1), 180 MHz nominal, tables, PLL example, Prop_Clk. E-003/E-007 locators are the old capture's; in the current capture the 350 MHz note is HM:575 (E-003 cites :574), the PLL Example sentence HM:604 (cites :603), the Specifications rows HM:203-206 (E-007 cites :195). |
| 21 | HM–SPEC | CONFLICT | VCO/clock top | HM:575 · SPEC:12, 39 | E-003 (`RESOLVED`, :298) | HM's Table 10 note (VCO to 350, reaching 350 MHz at VCO/1) is E-003's outlier sentence; SPEC's 320 is a further side. Agree on ~24 MHz/~20 kHz, 180 MHz, six modes. NEW-1 bears on E-003's finding. |
| 22 | HM–PASM2 | AGREE | HUBSET functions; reserved words | HM:310, 526, 554, 566, 1804, 1818 · PASM2:308, 5941-5943, 6122 | — | |
| 23 | HM–CSV | CONFLICT | reboot operand form | HM:310 · CSV:265 | NEW-5 | CSV's `{#}D` is a 9-bit D field (`DDDDDDDDD`, header "#D = immediate (L=1)"); `#$1000_0000` cannot be encoded. Agree on HUBSET's role. |
| 24 | HM–ROM | CONFLICT | (a) reboot operand form; (b) PRNG name in the HUBSET seed word; (c) seed instruction | (a) HM:310 · ROM:2154-2155 · (b) HM:519, 525 · ROM:2763 · (c) HM:523 · ROM:178 | NEW-5; NEW-6; E-025 (`CONFIRMED`, :918) | Agree: shutdown to RCSLOW (HM:306 · ROM:762-764), Prop_Clk (HM:1640-1646 · ROM:578-597), clock word. (c): HM's SETB is not among E-025's sides — propose adding `HM:523`. |
| 25 | HM–EVAL | CONFLICT | on-chip load capacitance | HM:585-586 · EVAL:389 | NEW-2 | Agree on 180 MHz; 20 MHz crystal inside 10-20 MHz. |
| 26 | HM–EC | CONFLICT | (a) load capacitance; (b) the Edge module's clock source | (a) HM:585-586 · EC:163 · (b) HM:1883 · EC:163-164 | NEW-2; NEW-3 | (b): HM says the Edge Rev C drives XI from an external oscillator; EC's §4 says the on-chip oscillator drives a 20 MHz crystal (EC's own features say TCXO — agrees with HM). EC's P24-P31 note (EC:342-344) and HM's P28-P31 note (HM:1883): different precision, AGREE. |
| 27 | HM–EC32 | CONFLICT | on-chip load capacitance | HM:585-586 · EC32:193 | NEW-2 | HM:1883 names the P2-EC Rev C, not the EC32MB, so NEW-3 is not set against HM here (EC32 carries it against itself). |
| 28 | DS–SPEC | AGREE | RC frequencies; PLL 180 typ / 320 max; 130 µA; six modes; loading caps | DS:2196-2200, 137, 131, 134 · SPEC:34-39, 12 | — | DS "Max 320" and SPEC "320 MHz extended" / "up to 320 MHz": same figure, same precision. |
| 29 | DS–PASM2 | AGREE | HUBSET row | DS:1799 · PASM2:5209-5211 | — | Identical text and timing. |
| 30 | DS–CSV | AGREE | HUBSET row | DS:1799 · CSV:265 | — | CSV adds the 16-cog column (2...17): different precision. |
| 31 | DS–ROM | AGREE | RCFAST max 30 MHz; clock word; reboot `##` | DS:2197, 775, 1378-1379 · ROM:154, 2759, 2154 | — | DS names the PRNG Xoroshiro128** only at DS:96 (a features line outside T3); not set against ROM's comment here (see NEW-6 context). |
| 32 | DS–EVAL | CONFLICT | on-chip load capacitance | DS:134, 820-822, 2202-2205 · EVAL:389 | NEW-2 | EVAL's 390 MHz is stated as "unsupported experiments" (EVAL:419-420): framing, not set against DS's 320 Max. 180 MHz agrees. |
| 33 | DS–EC | CONFLICT | on-chip load capacitance | DS:134, 820-822, 2202-2205 · EC:163 | NEW-2 | 320 MHz and 180 MHz agree. |
| 34 | DS–EC32 | CONFLICT | on-chip load capacitance | DS:134, 820-822, 2202-2205 · EC32:193 | NEW-2 | EC32 points the reader to the datasheet for clock sources (EC32:204-206). |
| 35 | SPEC–PASM2 | SILENT | — | SPEC:34-39 · PASM2:308, 5209 | — | SPEC names no instruction; PASM2 states no frequency. |
| 36 | SPEC–CSV | SILENT | — | SPEC:34-39 · CSV:265 | — | |
| 37 | SPEC–ROM | AGREE | RC frequencies | SPEC:34 · ROM:154, 763 | — | ROM's 30 MHz RC maximum and SPEC's ~24 MHz: different precision. SPEC's "Xoroshiro128" (SPEC:57) has no suffix and so does not meet ROM's "128+". |
| 38 | SPEC–EVAL | AGREE | 180 MHz; overclocking | SPEC:39, 12 · EVAL:22, 58-59, 419-420 | — | EVAL's 390 MHz is "early unsupported experiments": framing against SPEC's 320 extended. SPEC gives no load-cap value, so NEW-2 does not reach this pair. |
| 39 | SPEC–EC | AGREE | 180 MHz; 320 MHz | SPEC:39 · EC:53-54, 172-173 | — | |
| 40 | SPEC–EC32 | AGREE | 180 MHz; 320 MHz | SPEC:39 · EC32:78-79, 212-213 | — | |
| 41 | PASM2–CSV | AGREE | HUBSET row | PASM2:5209-5211 · CSV:265 | — | |
| 42 | PASM2–ROM | AGREE | HUBSET's functions | PASM2:308 · ROM:2759-2763 | — | ROM's comment block lists no debug-enable word (PASM2 names "debug"): an omission, not a contradiction. |
| 43 | PASM2–EVAL | SILENT | — | PASM2:308 · EVAL:389 | — | |
| 44 | PASM2–EC | SILENT | — | | — | |
| 45 | PASM2–EC32 | SILENT | — | | — | |
| 46 | CSV–ROM | AGREE | HUBSET encoding | CSV:265 · ROM:179 (`fd62ca00`), 763 (`fd640200`), 2155 (`ad640000`) | — | Decoded: `1101011 00L … 000000000` with L = 0 (register) and L = 1 (immediate #1). |
| 47 | CSV–EVAL | SILENT | — | | — | |
| 48 | CSV–EC | SILENT | — | | — | |
| 49 | CSV–EC32 | SILENT | — | | — | |
| 50 | ROM–EVAL | SILENT | — | | — | The ROM's T3 lines are RC, Prop_Clk, HUBSET words and FPGA comments; EVAL states none of these. |
| 51 | ROM–EC | SILENT | — | | — | |
| 52 | ROM–EC32 | SILENT | — | | — | |
| 53 | EVAL–EC | AGREE | 9 pF; 180 MHz; >300 MHz; registers wording | EVAL:389, 58-59 · EC:163, 53-54 | — | Different board sources (crystal vs TCXO) are board facts, not a conflict. EVAL's 390 MHz experiments and EC's "many early users … 320 MHz" can both hold. They agree with each other on the 9 pF that NEW-2 files. |
| 54 | EVAL–EC32 | AGREE | as 53 | EVAL:389 · EC32:193 | — | As 53. |
| 55 | EC–EC32 | AGREE | TCXO; 9 pF; 180; 320 | EC:52, 78, 163, 172-173 · EC32:77, 119, 193, 212-213 | — | Same text, one wording difference ("at 320" / "at up to 320"). Both head §4 "TXCO Oscillator" (EC:157, EC32:189): a typo, not a conflict. |

**Count.** 55 rows = the matrix's 55. AGREE 23 · CONFLICT 21 · SILENT 11 · UNDECIDED 0.
CONFLICT rows: 2, 3, 4, 7, 8, 9, 10, 11, 17, 18, 19, 20, 21, 23, 24, 25, 26, 27, 32, 33, 34.
SILENT rows: 35, 36, 43, 44, 45, 47, 48, 49, 50, 51, 52.

**Existing E-rows linked** (re-located by grep 2026-11-27): E-003 (`RESOLVED`, SOURCE-ERRATA.md:298) on pairs 2,
20, 21; E-007 (`RESOLVED`, :419) on pairs 3, 20; E-025 (`CONFIRMED`, :918) on pairs 7, 24. **E-032** (named in
the dispatch) is the XZERO/SETXFRQ NCO fraction (:1105), a streamer fact: none of its passages is on topic 3,
and no topic-3 pair links it.

**Negative control.** E-007 (the register's kind-(ii) entry for topic 3) is found again on pair 20 (and on pair 3
with SD as a further side).

## Proposed entries (placeholder IDs; the arbiter allocates)

### NEW-1 — the top of the PLL range: the Datasheet's AC Characteristics give **320 MHz Max** and the Spec Sheet "320 MHz extended"; the Silicon Doc says the PLL "can be pushed to **350 MHz**" · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | HUB, *Configuring the Clock Generator*, Table 26, after the `%PPPP` row | *"For fastest overclocking, the PLL can be pushed to 350 MHz using the 'VCO / 1' mode (%PPPP = 15)."* | `sources/silicon-doc/silicon-doc-text.txt:2682` |
| Against | **P2 Datasheet**, 2022/11/01 | p.48, *AC Characteristics*, Oscillator Frequency | *"PLL (fed by direct drive or crystal) 3.33 180 320 MHz"* (Min / Typ / Max; the `2` after 180 is footnote 2: *"Nominal PLL frequency (system clock speed) is 180 MHz at up to 105 °C."*) | `sources/p2-datasheet/p2-datasheet-text.txt:2200`, `:2209` |
| Against | **P2 Spec Sheet**, 10/13/2021 | opening paragraph; *Selected Specifications* | *"a configurable clock up to 320 MHz (8x160 MIPs)"* · *"Frequency 180 MHz typical, 320 MHz extended"* | `sources/p2-spec-sheet/p2-spec-sheet-text.txt:12`, `:39` |
| Context | P2 Hardware Manual, 2022-11-01 | System Clock Configuration, Table 10 `%MMMMMMMMMM` row | *"The VCO frequency should be kept within 100 MHz to 350 MHz."* — E-003's outlier | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:575` |
| Context | #64000 Eval Board guide v2.0 · #P2-EC v3.0 · #P2-EC32MB v2.0 | Overclocking | 390 MHz *"early unsupported experiments"*; *"many early users … overclocked at 320 MHz"* / *"at up to 320 MHz"* | `p2-eval-board-text.txt:419-420`; `edge-standard-module-text.txt:172-173`; `edge-32mb-module-narrative.txt:212-213` |
| Context | Silicon Doc | revision table, 2019_08_01 | *"At room temperature, the silicon runs at 390MHz … with the PLL now being the speed limiter"* (prototype history) | `silicon-doc-text.txt:84` |

**OUR FINDING (proposed).** Two Parallax figures for the top of the PLL output: 320 MHz (the Datasheet's AC
Characteristics Max, repeated as the Spec Sheet's "extended" figure) and 350 MHz (the Silicon Doc's VCO/1
overclock statement). The 320 MHz sits in the AC Characteristics table, not in the Datasheet's Absolute Maximum
Ratings (`p2-datasheet-text.txt:2113-2136` lists no clock row). Not established: whether 320 is a rated limit
that 350 contradicts, or a characterised maximum that an overclock statement may exceed (E-007's framing
pattern). If framing, this row resolves like E-007 and the KB labels both; if not, one figure is wrong.
**This bears on E-003**, whose finding calls 350 MHz "the VCO/1 overclock ceiling" from the Silicon Doc alone;
the Datasheet and Spec Sheet were not sides there.

**Would it disappear if Parallax fixed the document tomorrow?** Yes, by one figure or a stated framing. Erratum.

**Evidence tier:** the documents read directly; no bench. · **Reached our KB?** Serves both, names the
difference without an E-row: see F-NEW-1.

### NEW-2 — the Eval Board and both Edge Module guides give the P2's on-chip crystal oscillator an internal load capacitance of **9 pF**; the chip documents give **15 pF or 30 pF per pin** (7.5 pF or 15 pF crystals) · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **#64000 Propeller 2 Eval Board Rev C guide**, v2.0 29/6/2020 | §8 *Crystal* | *"The Propeller 2's on-chip crystal oscillator with internal 9 pF load capacitance drives the 20 MHz crystal to provide a base clock frequency for the Propeller."* | `sources/p2-eval-board/p2-eval-board-text.txt:389-390` |
| The claim | **P2 Edge Module (#P2-EC)**, v3.0 6/3/2022 | §4 *TXCO Oscillator* | same sentence, *"…for the Propeller 2."* | `sources/edge-standard-module/edge-standard-module-text.txt:163-164` |
| The claim | **P2 Edge Module (#P2-EC32MB)**, v2.0 5/23/2022 | §4 *TXCO Oscillator* | same sentence | `sources/edge-32mb-module/edge-32mb-module-narrative.txt:193-194` |
| Against | **Propeller 2 Documentation**, v35 | Features (clock modes); HUB, Table 27 `%CC` | *"Crystal oscillator with internal loading caps for 7.5 pF/15 pF crystals"* · `%10 … 15pF per pin`, `%11 … 30pF per pin` | `silicon-doc-text.txt:218`, `:2706-2715` |
| Against | **P2 Hardware Manual**, 2022-11-01 | System Clock Configuration, Table 11 | `%10 | input | 600-ohm drive | 1M-ohm | 15pF per pin` · `%11 | … | 30pF per pin` | `p2-hardware-manual-text-2026-11-27.txt:585-586` |
| Against | **P2 Datasheet**, 2022/11/01 | p.3 Features; p.18 `%CC` table; p.48 *AC Characteristics*, Cin | *"…internal loading caps for 7.5 pF/15 pF crystals"* · `15pF per pin` / `30pF per pin` · *"Mode 2 : Crystal ≥ 16MHz 15 pF"*, *"Mode 3 : Crystal < 16MHz 30 pF"* | `p2-datasheet-text.txt:134`, `:820-822`, `:2204-2205` |
| Against | **Spin2 Documentation** v55 | Clock Setup, Table 109 footnote | *"If _xtlfreq >= 16_000_000 then x=0 for 15pF per XI/XO, else x=1 for 30pF per XI/XO."* | `spin2-v55-text-2026-11-27.txt:5629` |

**OUR FINDING (proposed).** The on-chip loading caps are selected by `%CC`: off, 15 pF per pin, or 30 pF per pin
(a 7.5 pF or 15 pF load on the crystal, the two pins in series). 9 pF is none of them. The guides state it as
the chip's own internal capacitance, so it is a chip fact, not a board fact. Not established: whether the
guides mean the effective load of the 15 pF setting with board strays; no source says so.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** five Parallax chip documents against three board guides, read directly. · **Reached our KB?**
**Follows the guides:** `hardware/p2-eval-board.yaml:55`, `hardware/edge-standard-module.yaml:53`,
`hardware/edge-32mb-module.yaml:68` serve "9 pF, internal to the P2's on-chip crystal oscillator": F-NEW-2.

### NEW-3 — both Edge Module guides say the on-chip oscillator "drives the 20 MHz crystal"; the same guides, and the Hardware Manual, give the module a TCXO driving XI · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Edge Module (#P2-EC)**, v3.0 | §4 *TXCO Oscillator* | *"The Propeller 2's on-chip crystal oscillator with internal 9 pF load capacitance drives the 20 MHz crystal…"*; overview *"…power filtering capacitors, crystal, flash memory…"* | `edge-standard-module-text.txt:163-164`, `:26` |
| The claim | **P2 Edge Module (#P2-EC32MB)**, v2.0 | §4 *TXCO Oscillator*; overview | same sentence; *"…power filtering capacitors, crystal, flash memory…"* | `edge-32mb-module-narrative.txt:193-194`, `:29` |
| Same guide | #P2-EC v3.0 | Features; Key Specifications; §4; Revision History v2.0 | *"High precision 20 MHz TCXO oscillator (+/-0.5PPM)"* · *"Oscillator: TCXO 20 MHz +/-0.5PPM"* · *"equipped with a high-precision 20 MHz temperature-compensated crystal oscillator"* · *"On-board clock source changed from low precision crystal to high precision oscillator"* | `edge-standard-module-text.txt:52`, `:78`, `:159-160`, `:447` |
| Same guide | #P2-EC32MB v2.0 | Features; Key Specifications; §4 | TCXO lines; *"includes a higher-precision oscillator"* | `edge-32mb-module-narrative.txt:77`, `:119`, `:190`, `:206` |
| Against | **P2 Hardware Manual**, 2022-11-01 | General Purpose I/O Pin Exceptions | *"…drive a crisp clock signal into XI (with an external clock oscillator). The P2 Edge Module Rev C employs the latter solution."* | `p2-hardware-manual-text-2026-11-27.txt:1883` |

**OUR FINDING (proposed).** The Edge modules carry a 20 MHz TCXO, an oscillator whose output drives XI; the
P2's crystal oscillator does not drive a crystal on these boards. The §4 sentence (shared word for word with the
Eval Board guide, which does carry a crystal) and the overview's "crystal" are carried over. Primary kind (i);
the Hardware Manual is the (ii) secondary for #P2-EC only (it names the P2-EC Rev C).

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** each guide against itself, and the Hardware Manual. · **Reached our KB?** The Edge pages
serve the TCXO (`edge-standard-module.yaml:52`, `edge-32mb-module.yaml:67`) next to the 9 pF line (F-NEW-2),
and an overview "crystal oscillator" (`edge-standard-module.yaml:34`, `edge-32mb-module.yaml:50`): F-NEW-2
covers them.

### NEW-4 — leaving the PLL: the Silicon Doc says switch to an RC source **while keeping %PPPP = %1111 and %CC**; the Hardware Manual and the Datasheet say **HUBSET #$F0 or #$F1**, which write %CC = %00 · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 | HUB, *Configuring the Clock Generator*, WARNING after Table 28 (`%SS`) | *"WARNING: Incorrectly switching away from the PLL setting (%SS = %11 and %CC <> %00) with %PPPP = %1111 can cause a clock glitch which will hang the P2 chip until a reset occurs. In order to safely switch away, always start by switching to an internal RC oscillator (%SS = %00 or %01), while maintaining the %PPPP = %1111 and %CC settings."* | `silicon-doc-text.txt:2726` |
| Against | **P2 Hardware Manual**, 2022-11-01 | System Clock Configuration, WARNING after Table 12 | *"WARNING: Incorrectly switching away from the PLL setting (%SS = %11) can cause a glitch which will hang the clock circuit. To safely switch, always start by switching to an internal oscillator using either HUBSET #$F0 (for RCFAST) or HUBSET #$F1 (for RCSLOW)."* | `p2-hardware-manual-text-2026-11-27.txt:600` |
| Against | **P2 Datasheet**, 2022/11/01 | p.18, System Clock, WARNING | same as the Hardware Manual (*"In order to safely switch…"*) | `p2-datasheet-text.txt:837-839` |
| Context (SD and HM) | Silicon Doc; Hardware Manual | serial loader, *Prop_Clk* note | *"…the uploaded image may need to issue a "HUBSET #$F0" before switching to the desired clock mode. See the warning in Configuring the Clock Generator…"* | `silicon-doc-text.txt:4879`; `p2-hardware-manual-text-2026-11-27.txt:1647` |
| Context | Spin2 v55 | Clock Setup, Table 111 | CLKSET: *"the clock mode transition is done safely, employing the prior values, in order to avoid a potential clock glitch."* | `spin2-v55-text-2026-11-27.txt:5677` |

**OUR FINDING (proposed).** `#$F0` is `%1111_00_00` and `#$F1` is `%1111_00_01`: they keep %PPPP = %1111 but write
%CC = %00, E = 0 and the divider and multiplier fields 0, so they are not the Silicon Doc's "maintaining the
%PPPP = %1111 and %CC settings". The two also differ in scope: the Silicon Doc limits the hazard to %PPPP =
%1111; the Hardware Manual and Datasheet state it for any PLL setting. Not established: which recipe is
required where they differ. The Silicon Doc carries both forms (its warning and its loader note, kind (i)
secondary). A decider is Parallax's word or a bench run; the hang is a glitch, so a clean run proves little.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** the documents read directly. · **Reached our KB?** **Serves both, names the conflict, no
E-row:** `architecture/clock_system.yaml:149-159` (`safe_switching_warning`, `cross_source_conflict`), `:229`,
`:317`, `:348`; `language/pasm2/hubset.yaml:138`; already noted as "another 'documents differ'"
in `P2KB-CORRECTION-FINDINGS.md:513`: F-NEW-3.

### NEW-5 — the Hardware Manual writes the reboot as **`HUBSET #$1000_0000`**; the Datasheet, the Silicon Doc and the ROM write **`##$1000_0000`** · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Hardware Manual**, 2022-11-01 | Operation, Boot Up, *Rebooting* (Heading 3) | *"…the Propeller 2 reboots if it receives a low pulse on the RESn pin or executes a HUBSET #$1000_0000 instruction."* (the .docx itself reads `HUBSET #$1000_0000`, single `#`, checked 2026-11-27) | `p2-hardware-manual-text-2026-11-27.txt:310`; `Propeller 2 Hardware Manual - 20221101.docx` `word/document.xml` |
| Against | **P2 Datasheet**, 2022/11/01 | *Rebooting* | *"…executes a HUBSET ##$1000_0000 instruction."* | `p2-datasheet-text.txt:1378-1379` |
| Against | **Propeller 2 Documentation**, v35 | HUB, *Rebooting the Chip* | `HUBSET  ##$1000_0000    'generate an internal reset pulse to reboot` | `silicon-doc-text.txt:2864` |
| Against (the code that runs) | **ROM Booter** v33_01j | Monitor `_Cmd_G` | `if_z hubset ##$1000_0000 ' y: reboot h/w`, assembled as two longs `af880000` (AUGD) + `ad640000` (HUBSET) | `rom_booter_v33_01j.lst:2154-2155` |
| Against (encoding) | **P2 Instructions v35** CSV | HUBSET row; header | `HUBSET {#}D` · `EEEE 1101011 00L DDDDDDDDD 000000000` — a 9-bit D field; *"#D = immediate (L=1)"* | `…Sheet1.csv:265`, header |

**OUR FINDING (proposed).** A single-`#` immediate fills the 9-bit D field (0..511); `$1000_0000` needs the `##`
form (AUGD + HUBSET), as the ROM assembles it. As written, the Hardware Manual's instruction does not assemble.
Not checked here: a pnut-ts run of the one-line form (the E-001 pattern) — see QUESTION.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum (the E-001 kind).

**Evidence tier:** three Parallax documents and the ROM listing against the manual. · **Reached our KB?**
**Never carried:** `language/pasm2/hubset.yaml:21`, `:36`, `:154` serve `##$1000_0000`; class search
`grep -rn -E "HUBSET +#\\\$1000" deliverables/ai/P2 --include=*.yaml` finds no single-`#` form.

### NEW-6 — the ROM listing's HUBSET comment block gives a write-protect word `%001P_…`, a filter word `%01RR_…_0LLT_TTTT` and "Xoroshiro128+"; the Silicon Doc gives `%0010_…_xxLW_DDDD…`, `%0100_…_xxxR_RLLT_TTTT` and Xoroshiro128** · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Parallax Propeller 2 ROM Booter** v33_01j | the TAQOZ section, a `{ … }` comment block before the `REBOOT` / `WE` / `WP` words | `%0001_0000_…  Hard reset, reboots chip` · `%001P_0000_0000_0000_0000_0000_0000_0000  Set write-protect of last 16KB RAM to P` · `%01RR_0000_0000_0000_0000_0000_0LLT_TTTT  Set filter R to length L and tap T` · `%1DDD_…  Seed Xoroshiro128+ PRNG with D` | `rom_booter_v33_01j.lst:2758-2764` |
| Against | **Propeller 2 Documentation**, v35 | HUB, *Configuration* | `%0010_xxxx_xxxx_xxLW_DDDD_DDDD_DDDD_DDDD  Set write-protect and debug enables` · `%0100_xxxx_xxxx_xxxx_xxxx_xxxR_RLLT_TTTT  Set filter R to length L and tap T` · `%1DDD_…  Seed Xoroshiro128** PRNG with D` | `silicon-doc-text.txt:2604-2606` |
| Against | same | *Write-Protecting the Last 16KB…*; *Configuring the Digital Filters*; revision table | W at bit 16, L at 17, D[15:0] debug enables (`HUBSET ##$2001_FFFF` …); `HUBSET ##$4000_0080 + Length<<5 + Tap 'set filt1`; *"Main PRNG upgraded to "Xoroshiro128**"."* | `silicon-doc-text.txt:2747-2772`, `:2784-2787`, `:70` |
| Against | **P2 Hardware Manual**, 2022-11-01 | Pseudo-Random Number Generator | *"…based on the Xoroshiro128** algorithm. Note that the "**" is part of the name…"* | `p2-hardware-manual-text-2026-11-27.txt:519`, `:525` |
| Context (code built on the comment) | ROM Booter v33_01j | TAQOZ words `REBOOT`, `WE`, `WP` | `w+1`, `w+2`, `w+3`, each shifted left 28 (`HUBSW word w+28,_SHL`) and passed to HUBSET: `$1000_0000`, `$2000_0000`, `$3000_0000` | `rom_booter_v33_01j.lst:2766-2770` |

**OUR FINDING (proposed).** The comment block's write-protect and filter layouts and its PRNG name are not the
Rev B/C ones the Silicon Doc gives (whose "upgraded to Xoroshiro128**" line dates the "+" name to the earlier
silicon). The clock and reset words in the same block agree. Not established: what Rev B/C silicon does with
TAQOZ's `WP` value `$3000_0000`, whose selector nibble `%0011` the Silicon Doc does not list and whose W bit
(bit 16) is 0. No document states it; a bench run would settle it.

**Would it disappear if Parallax fixed the document tomorrow?** Yes (the listing's comment). Erratum, primary
kind (ii); the TAQOZ words are the (iii) secondary.

**Evidence tier:** the listing and two documents read directly; no bench. · **Reached our KB?** **Never
carried:** `language/pasm2/hubset.yaml:38`, `:42`, `:47` serve the Silicon Doc's layouts and Xoroshiro128**;
class search `grep -rn -E "%001P|%01RR|0LLT|128\+[^*]" deliverables/ai/P2 --include=*.yaml` finds two
unrelated "128+ bytes" lines only.

### NEW-7 — the Hardware Manual says that after HUBSET or ASMCLK the run-time CLKFREQ and CLKMODE reflect the current clock; Spin2 v55 has CLKSET update them, and HUBSET only execute the instruction · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Hardware Manual**, 2022-11-01 | Operation, *System Clock* (Heading 2) | *"If coded properly via the clock setting constants (_clkfreq, _xinfreq, _xtlfreq, _rcslow, or _rcfast) the compiled clock mode is reflected in clkfreq_ and clkmode_.  When set via the HUBSET or ASMCLK instructions, the run time CLKFREQ and CLKMODE values reflect the current System Clock speed."* | `p2-hardware-manual-text-2026-11-27.txt:317` |
| Against | **Spin2 Documentation** v55 | built-in methods table | *"HUBSET(Value) \| Execute HUBSET instruction using Value."* · *"CLKSET(NewCLKMODE, NewCLKFREQ) \| Safely establish new clock settings and update CLKMODE and CLKFREQ."* | `spin2-v55-text-2026-11-27.txt:2429-2430` |
| Against | same | Clock Setup, Tables 110-111 | *"For Spin2 programs, two hub variables are maintained…"*, *"Initialized with the 'clkmode_' value"*; *"Rather than write these variables directly, it's much safer to use: CLKSET(new_clkmode, new_clkfreq)"*; *"For pure PASM programs, 'clkfreq_' may be referenced only as a constant."* | `:5660-5677`, `:5656` |

**OUR FINDING (proposed).** In v55 the run-time `clkmode`/`clkfreq` (LONG[$40]/LONG[$44]) are Spin2 hub
variables, set at start from `clkmode_`/`clkfreq_` and updated by CLKSET or by writing them; HUBSET(Value) is
described only as executing the instruction, and ASMCLK is for PASM-only programs, where the variables are not
described as maintained. The Hardware Manual's sentence would have a program that changes the clock with HUBSET
read a CLKFREQ that follows it. Not established by a bench run; v55's own words are the counter-side.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** two documents read directly. · **Reached our KB?** **Never carried:**
`language/spin2/methods/hubset.yaml:33` serves *"HUBSET does not update the clkmode / clkfreq variables (use
CLKSET for that)"*; class search `grep -rn -i -E "reflect the current System Clock|HUBSET or ASMCLK"
deliverables/ai/P2` finds nothing.

### Additions proposed to existing rows (no new ID)

- **E-003** — locators move to the current capture: HM `:575` (was `:574`), `:604` (was `:603`); the Silicon Doc
  side is `silicon-doc/silicon-doc-text.txt:2730` (and the Table 26 note `:2643`). The Spec Sheet (`:12`, `:39`)
  is a further side against 350 MHz. NEW-1 bears on its finding.
- **E-007** — the Silicon Doc's *"XO being a crystal-feedback output for 10MHz-20MHz crystals"*
  (`silicon-doc-text.txt:2615`) is a further Framing-A side; HM locator now `:203-206`. Its "absolute limits"
  wording describes the AC Characteristics table, which the Datasheet separates from its Absolute Maximum
  Ratings (`p2-datasheet-text.txt:2113-2136`).
- **E-025** — the Hardware Manual prints the same `SETB x,#31` (`p2-hardware-manual-text-2026-11-27.txt:523`);
  the ROM's own seeding uses `bith y,#31 'seed via hubset` (`rom_booter_v33_01j.lst:178`).

## Proposed corrections entries (placeholders; served YAML read only to compare)

### F-NEW-1 — the PLL top is served as both 320 MHz and 350 MHz with no E-row, and one page calls 320 an "absolute maximum" (NEW-1)
`architecture/clock_system.yaml:136` (`overclocking`) and `:286` (`pll_push_frequency`) serve the 350 MHz line
unqualified; `:279` serves 320 MHz Max; `:224` names both. `language/spin2/system-variables/clkmode.yaml:98`
and `language/spin2/constants/special-configuration-symbols.yaml:67` name both (the latter calls 350 "the
documented overclock ceiling"). `guides/spin2-getting-started.yaml:64` says *"the PLL absolute maximum as 320
MHz"* — the Datasheet's 320 is in AC Characteristics, not Absolute Maximum Ratings. 320-only lines
(`p2an001…:93,103`, `p2an004…:92`, `io_pin_timing.yaml:247`, `pasm2-getting-started.yaml:109,600`) quote the
Datasheet row correctly. Class search: `grep -rn -E "350 ?MHz|320 ?MHz|390 ?MHz" deliverables/ai/P2
--include=*.yaml`. **Proposed correction:** each two-figure line cites NEW-1's E-row; the unqualified 350 lines
gain "the Datasheet gives 320 MHz Max (E-NNN)"; "absolute maximum" becomes "AC Characteristics maximum".
Code-difference test: an agent choosing `_clkfreq = 340_000_000` is told it is above the Datasheet's Max.

### F-NEW-2 — three board pages serve the guides' 9 pF as the P2's internal load capacitance (NEW-2, NEW-3)
`hardware/p2-eval-board.yaml:55`, `hardware/edge-standard-module.yaml:53`, `hardware/edge-32mb-module.yaml:68`.
On the Edge pages the line sits beside the TCXO (`:52`, `:67`), so the crystal-oscillator load capacitance does
not apply to that board; the overview "crystal oscillator" (`edge-standard-module.yaml:34`,
`edge-32mb-module.yaml:50`) carries NEW-3. Class search: `grep -rn -E "9 ?pF" deliverables/ai/P2
--include=*.yaml` (3 hits, all above). **Proposed correction:** each page keeps the guide's sentence as a
quotation and states the chip's settings (off / 15 pF / 30 pF per pin by `%CC`), citing NEW-2; the Edge pages say
the TCXO drives XI (HM:1883) and cite NEW-3. Code-difference test: an agent clocking an Edge module picks the
XI-input mode for an oscillator rather than a crystal mode with loading caps.

### F-NEW-3 — the two leaving-the-PLL recipes are served and named, without the E-row (NEW-4)
`architecture/clock_system.yaml:149-159`, `:229`, `:317`, `:348`; `language/pasm2/hubset.yaml:138`.
Already noted, unfiled, at `P2KB-CORRECTION-FINDINGS.md:513`. **Proposed correction:** each "documents differ"
line cites NEW-4's E-row. Content unchanged. Code-difference test: not met on content (both recipes are already
served); the pointer is the change.

## Observed, not a pair result (for the arbiter; not filed here)

- **Silicon Doc against itself — the HDMI example's 5 ms PLL wait.** `waitx ##20_000_000 / 200 'allow
  crystal+PLL 5ms to stabilize` (`silicon-doc-text.txt:1772`) against its own `%SS` table, *"allow 10ms for
  crystal+PLL"* (`:2721`). The KB already notes the 5 ms form (`language/pasm2/hubset.yaml:130-131`). Kind (i);
  not in the register (`grep -n "20_000_000 / 200"` on SOURCE-ERRATA.md finds nothing).
- **The loader's own 5 ms before the PLL switch.** The Silicon Doc and Hardware Manual say Prop_Clk waits ~5 ms
  before enabling the mode (`silicon-doc-text.txt:4874`, HM:1644), as the ROM does (`rom_booter…lst:592`),
  while their tables ask 10 ms for crystal+PLL; their worked Prop_Clk example avoids it by sending the mode in
  two commands with a 10 ms sender wait (`:4887-4890`, HM:1653). Consistent across documents; noted only.
