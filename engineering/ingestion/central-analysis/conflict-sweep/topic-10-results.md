# Topic 10 — counters, events and interrupts: pair results (task «#503», topic 10)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, k = 8, **28 pairs**.
Passages: `python3 engineering/tools/validation/sweep-topic-matrix.py --formal-set --sections show --show 10`.
Every hit line was read in place with its neighbours. Lower-case code lines in the ROM listing (`setint1`,
`setse1`, `resi1`, `reti1`, `addct1`, `jct1`) are not keyword hits (mnemonics match upper-case only) and were read
as the ROM's own statements; the ROM's opcode words were decoded against the CSV encodings. The spec sheet's
marginal cell was read first: its three hit lines (`SPEC:40`, `:45`, `:48`) and, outside the hits, `SPEC:35`.

**Capture keys** (all under `engineering/ingestion/sources/`):

| Key | Document | Capture |
|---|---|---|
| SD | Propeller 2 Documentation v35 (Silicon Doc) | `silicon-doc/silicon-doc-text.txt` |
| V55 | Spin2 Documentation v55 | `spin2-v55/spin2-v55-text-2026-11-27.txt` |
| HM | P2 Hardware Manual, 2022-11-01 | `p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt` |
| DS | P2 Datasheet, 2022/11/01 | `p2-datasheet/p2-datasheet-text.txt` |
| SPEC | P2 Spec Sheet, 10/13/2021 | `p2-spec-sheet/p2-spec-sheet-text.txt` |
| PASM2 | PASM2 Manual, 2022-11-01 | `pasm2-manual/pasm2-manual-text-2026-11-27.txt` |
| CSV | P2 Instructions v35 Rev B/C | `p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` (physical lines) |
| ROM | ROM Booter v33_01j listing | `rom-booter/rom_booter_v33_01j.lst` |

**Records used, not re-run:** topic 1 (`central-analysis/conflict-sweep/topic-01-results.md`) for the encodings,
operand forms and flag columns of these instructions (E-041, E-024, E-063 already linked there); topic 2
(`topic-02-results.md`) for their clocks and for the WAITx/REP interrupt hold (T12, T15; E-052 linked there).
Neither is re-filed here; where a pair carries the same fact it links the same E-row.

## Fact table (what each document states on topic 10)

| # | Fact | SD | V55 | HM | DS | SPEC | PASM2 | CSV | ROM |
|---|---|---|---|---|---|---|---|---|---|
| F1 | Events: 16, numbered 0..15 (INT, CT1-3, SE1-4, PAT, FBW, XMT, XFI, XRO, XRL, ATN, QMT) | list `:2037-2054`; "16 unique event trackers" `:163`; interrupt sources `:2274-2291` | Table 101, values 0..15, `0 \| EVENT_INT / INT_OFF` `:5343-5363` | "Event Tracker" `:334`; EVENT_ATN… reserved `:1811` | "16 unique event trackers" `:71` | "Event & timer modes: 16 per cog" `:45`; "16 event sources" `:48` | 16 POLLxxx flags `:519-534`; "EVENT_ATN..INT_OFF 17 event/interrupt mode constants" `:729` | 16 POLLxxx rows `:295-310` | `setint1 #4 'set int1 to trigger on se1` `:527`; `setint1 #0 'disable int1` `:506` |
| F2 | Three interrupts, INT1 > INT2 > INT3 | `:2264-2270`; "3 prioritized interrupts" `:164` | "interrupts 2 and 3 are still unused" `:2955` | — | "3 prioritized interrupts" `:72` | "Interrupts: 3 per cog" `:48` | INT1-3 instructions `:585-595`; no priority stated | SETINT1-3 `:334-336` | INT1 only |
| F3 | Interrupt source selector, 4 bits, 0 = off | "SETINT1 D/# Set INT1 event to 0..15" `:2322`; `0 <off>, default on cog start` `:2276` | `INT_OFF` = 0 `:5348` | — | "Set INT1 source to D[3:0]." `:1954` | — | IN BRIEF "Set INT1 source to D[3:0]." (`[t200 r10c2]`, `:5543-5544`) | `:334` same | `fd640825` decodes to SETINT1 D=4 `:527` |
| F4 | Vectors IJMP3/IRET3/IJMP2/IRET2/IJMP1/IRET1 = $1F0..$1F5; RETIx = CALLD INB,IRETx WCZ; RESIx = CALLD IJMPx,IRETx WCZ | `:446-451`, `:2296-2317`, `:5478-5486` | names in order `:1552-1557`; `:2865` | Table 8 `:358` | `:558-563`; RESI1 `:1759`, RETI1 `:1766` | — | Table 141 `:3521-3527`; `:701-706` | RESI1 `:184` `(CALLD $1F4,$1F5 WCZ)`; RETI1 `:188` `(CALLD $1FF,$1F5 WCZ)` | `resi1` = `fb3be9f5` (D $1F4, S $1F5) `:390`; `reti1` = `cb3bfff5` (D $1FF) `:388` |
| F5 | STALLI/ALLOWI; TRGINT "regardless of STALLI mode"; NIXINT | STALLI "hold off … indefinitely" `:2272`; `:2343-2344`; NIXINT `:2334-2338` | — | — | `:1937`, `:1945`, `:1957`, `:1958-1960` "regardless of STALLI mode" | — | ALLOWI `:1040` "Any stalled and future interrupts are allowed."; STALLI `:3911` "All future interrupts are disallowed."; TRGINT `:587-589`, `:5556` "regardless of STALLI mode" | `:326-331` "regardless of STALLI mode" | — |
| F6 | Branch hold-off (WAITx, REP, SETQ, AUGx, ALTxx, GETCT WC…) | `:2349-2357`; REP "ignored" `:775` (E-052); REP "shielded" `:1196` | "use REP to stall all interrupts (including debug)" `:3511`; DEBUG skew `:3548` | — | — | — | "no interrupts are processed … until the wait ends" `:4232` | shield column ✔ `:126-147`, `:156`, `:163-164`, `:257`, `:284` ("✔ if WC"), `:289`, `:337-338`, `:413`, `:432-433` | `'djnz allows interrupts, unlike waitx` `:775` |
| F7 | Flag rules: POLL/WAIT/J clear "unless … set again"; cleared on cog start (INT, XRL, ATN, QMT); ADDCTx/SETSEx/SETPAT/XINIT… clear | `:2061`, `:2082`, `:2104`, `:2127-2211`; WAITQMT listed `:2211` and denied `:2102` (E-024); ZCONT `:2286-2287` (E-046) | — | — | POLL/WAIT rows `:1893-1928` (no WAITQMT) | — | `:3287-3451`, `:4229-4396`; WAITQMT `:3368` (E-024) | `:295-325` (no WAITQMT) | — |
| F8 | **CT event condition** | "Set whenever CT passes the result of the ADDCT1 (MSB of CT minus CT1 is 0)." `:2137` | POLLCT "gone past 'Tick'" `:2467`; "$8000_0000 clock cycles in which to be recognized" `:3548` | comment `'wait for CT to pass CT1 target` `:514` | "Set CT1 event to trigger on CT = D + S." `:1851-1853` | — | **"The event triggers when System Counter (CT) = original Dest + Src."** `:857`; and "set whenever … passes … MSB of (CT - CTx is 0)" `:3308`, `:4254` | "Set CT1 event to trigger on CT = D + S." `:169-171` | `addct1`/`jct1` 100 ms timeout `:535`, `:742`, `timeout_per` `:434` |
| F9 | **CT target span** | (from `:2137`: a target more than $8000_0000 ahead reads as passed) | WAITUS/WAITMS "duration must not exceed $8000_0000 clocks" `:2469-2470` | **"CT1, CT2, and CT3 … short timeframe monitoring (< 23.9s @ 180 MHz)"** `:507` | — | — | (as SD, `:3308`) | — | 60 s window built as 600 × 100 ms `:434-435`, `:752` (context) |
| F10 | System counter: 64-bit, +1 per clock, cleared on reset; GETCT WC = upper; full read | `:55`, `:186` | GETCT "32-bit" `:2466`; GETSEC/GETMS "64-bit system counter" `:2471-2472` | `:497-506` (upper first, then lower) | `:95`; GETCT row `:2084-2085` | "Counter Modes: 28 per cog & 64-bit hub global" `:35` | GETCT "lower/upper 32-bits" `:504`; IN BRIEF `:5777` | `:284` "CT=0 on reset, CT++ on every clock" | `getct x` `:534`, `:738` |
| F11 | SETQ before WAITxxx = timeout at a future CT target; C (and Z) = timeout | `:2084` | — | "a 32-bit timeout is created" `:516` | "Prior SETQ sets optional CT timeout value. C/Z = timeout." `:1914-1928` | — | "a SETQ (with a future System Counter target value)" `:4230`, `:4251`…; C and/or Z `:4231` | `:311-325` same as DS | — |
| F12 | SETSEx: D[8:0]; `%001_P` rise, `%010_P` fall, `%011_P` change, `%10x_P` low, `%11x_P` high; LUT and lock forms | `:2244-2260` | — | `SETSE1  #%001<<6 + adcpin` 'SE1 triggers on pin high' after "IN going high" `:1350-1356`, `:1389-1395` | "Set SE1 event configuration to D[8:0]." `:1910-1913` | — | IN BRIEF D[8:0] `:5454-5465` | `:291-294` | `setse1 #%110<<6+rx_tne 'set se1 to trigger on rx_tne high` `:523`; `:401`; `:4566` |
| F13 | COGATN width; example literal; ATN instructions | "16-bit value … bits 0..15 represent cogs 0..15" `:2020`; `COGATN  #%0000_0000_1111_0000` `:2022`; `:2024-2030` | "16-bit CogMask" `:2441`; POLLATN -1/0, WAITATN `:2442-2443` | **"lower 8 bits"**, "8 strobes" `:483`, `:485`; `COGATN   #00001100` `:484` (E-001); `:487-493` | prose "lower 8 bits" / "8 strobes" `:682-692`; table "D[15:0]" `:1854` (E-017) | — | "(lower 8-bit pattern)" `:1847`; "Dest bit positions 7:0" `:1854`; `COGATN   #%00100010` `:1855` | "D[15:0]" `:364` | — |
| F14 | Debug interrupt: INA/INB = IJMP0/IRET0; BRK condition; COGBRK cog field; GETBRK layout | `:467-468`, `:2395-2584`; BRK "execution condition only gates … the 8-bit code" `:2491`; COGBRK "%CCCC" `:2524`; GETBRK WC D[03]=CT1, D[02]=CT2, D[01]=CT3 `:2581-2583` | BRK "a condition has no effect" `:400` (E-063); DEBUG_COGS `:3356`; BRK two clocks `:3545` | `:345`, `:372-373` | `:542`, `:588-590`; BRK "unconditionally trigger" `:1938-1940`; COGBRK "cog D[3:0]" `:1941` | "Debug interrupt: single-stepping & breakpoint" `:40` | BRK page `:1602-1631`; COGBRK **"(lower 3-bits)"**, **"Dest[2:0]"** `:1862`, `:1868`; IN BRIEF "cog D[3:0]" `:5529` | BRK `:355`; COGBRK "cog D[3:0]" `:354`; GETBRK `:353` | — |
| F15 | Spin2 timing and attention methods | — | `:2441-2443`, `:2466-2472`; REGEXEC CT1 ISR example `:2973-2980` | — | — | — | — | — | — |
| F16 | Interrupt latency (event to ISR) | none stated | qualitative only `:3548` | none | none | none | none | none | none |

## Pair results (28)

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | CONFLICT | (a) a condition on the DEBUG BRK; (b) REP and interrupts | (a) SD:2491 × V55:400; (b) SD:775 × V55:3511 | **E-063** (`CONFIRMED`, `SOURCE-ERRATA.md:1909`); **E-052** (`CONFIRMED`, `:1651`) | Both already linked by topics 1 and 2; same passages, one entry each. Agree: F1 numbering (SD:2037-2054 = V55:5348-5363 value for value, V55 merging event 0 and source 0 as `EVENT_INT / INT_OFF`), F4 names, F8 (V55:2467 "gone past", :3548 = SD:2137), F9 (V55:2469-2470 $8000_0000 fits SD's MSB rule), F13 16-bit (SD:2020 = V55:2441), the CT1 ISR example (SD:2372-2388 = V55:2973-2980). V55's DEBUG_COGS "Bits 7..0" (:3356) is a Spin2 symbol, not SD's HUBSET debug-enable field: not compared. |
| 2 | SD–HM | CONFLICT | (a) COGATN width; (b) CT target span; (c) the COGATN example literal | (a) SD:2020 × HM:483, :485; (b) SD:2137 × HM:507; (c) SD:2022 × HM:484 | **E-017** (`CONFIRMED`, `:751`) further side; **NEW-2**; **E-001** (`RESOLVED`, `:283`) further side | Agree: F4 (SD:446-451 = HM:358), debug INA/INB (SD:467-468 = HM:372-373), F10 (SD:186 = HM:497; HM's upper-then-lower read order :506 is more precise than SD:55), F11 (HM:516 "a 32-bit timeout" against SD:2084 "a future CT target value": different precision, AGREE with a note — HM does not say the value is a target rather than a duration), F12 (HM:1350-1356 = SD:4441-4445 verbatim; "%001" is SD's "rises", HM's comment "on pin high" read with its own "IN going high"). |
| 3 | SD–DS | CONFLICT | (a) COGATN width; (b) TRGINT and STALLI; (c) CT event condition; (d) WAITQMT | (a) SD:2020 × DS:682-692; (b) SD:2272 × DS:1958-1960; (c) SD:2137 × DS:1851-1853; (d) SD:2211 × DS:1914-1928 (no WAITQMT row) | **E-017** (`:751`); **E-056** (`CONFIRMED`, `:1747`); **NEW-1**; **E-024** (`CONFIRMED`, `:928`) | E-056 is topic 10's negative-control entry, found here. (a): DS's own table (:1854) is SD's side (E-017 is DS against itself). Agree: F1, F2 ("3 prioritized interrupts" DS:72 = SD:164), F4 (DS:558-563, :1759, :1766), F10 (DS:95 = SD:186), F11, F12, F14 (BRK DS:1938-1940 "unconditionally trigger" = SD:2491's trigger; DS is silent on the code gating), COGBRK D[3:0] = SD %CCCC. |
| 4 | SD–SPEC | AGREE | F1 count; F2 count; F10 64-bit; debug interrupt | SD:163-165, :186, :2274 · SPEC:35, :40, :45, :48 | — | SPEC's "single-stepping & breakpoint" (:40) is SD's "single-stepping, breakpoint, and polling" (:165) at lower precision. SPEC's "Counter Modes: 28 per cog" (:35) has no counterpart in any formal document; nothing to set against it. |
| 5 | SD–PASM2 | CONFLICT | (a) COGATN width; (b) TRGINT and STALLI; (c) WAITQMT; (d) CT event condition; (e) COGBRK cog field | (a) SD:2020 × PASM2:1847, :1854; (b) SD:2272 × PASM2:587-589, :5556; (c) SD:2102 × PASM2:3368; (d) SD:2137 × PASM2:857; (e) SD:2524 × PASM2:1862, :1868 | **E-017** further side; **E-056**; **E-024**; **NEW-1**; **NEW-3** | (d): PASM2's own POLLCTx/WAITCTx pages (:3308, :4254) state SD's rule word for word. Agree: F4 (PASM2 Table 141 :3521-3527 adds "and C/Z flags" to IRETx: more precise), F7 flag rules (PASM2:3287-3451 = SD:2127-2211, including E-049's PAT and E-050's XMT wording, which put both on the same side against the bench: noted, not a pair conflict), F11, F12, BRK bits (topic 1: same 32 bits, letters reversed). E-041 (JNCT3 Dest) is topic 1's, linked there. STALLI "disallowed" (PASM2:3911) against SD's "hold off" (:2272): PASM2's ALLOWI page (:1040) "Any stalled and future interrupts are allowed" reads them as held — different precision, AGREE with a note. |
| 6 | SD–CSV | CONFLICT | (a) TRGINT and STALLI; (b) WAITQMT; (c) CT event condition | (a) SD:2272 × CSV:328-330; (b) SD:2211 × CSV:295-325 (no WAITQMT); (c) SD:2137 × CSV:169-171 | **E-056**; **E-024**; **NEW-1** | Agree: F3 (D[3:0] = 0..15), F4 (CSV:184, :188 = SD:5480, :5485), F6 (CSV shield marks = SD:2349-2351's list; XBYTE is a mode, not a row, and STALLI carries no ✔: a list's incompleteness, no wrong value), F10 (CSV:284 = SD:55, :186), F11, F12, F13 16-bit (CSV:364 = SD:2020), COGBRK D[3:0] = %CCCC. E-046's ZCONT (SD:2286-2287) is SD against itself; the CSV's XINIT/XZERO/XCONT clear lists match SD's correct spelling: noted only. |
| 7 | SD–ROM | AGREE | F1 numbering; F3 off = 0; F4 RESI1/RETI1 forms; F12 `%110` = high; F6 WAITx | SD:2276, :2280, :2306, :2315, :2260, :2354 · ROM:506, :527, :388, :390, :523, :775 | — | Decoded: `fb3be9f5` = CALLD D $1F4, S $1F5, WCZ (SD's RESI1); `cb3bfff5` = if_c CALLD $1FF, $1F5 (SD's RETI1 with INB = $1FF); `fd640825` = SETINT1 #4 (SE1, SD:2280); `fd670020` D = `%110_000000` + pin. The ROM's 60 s serial window is 600 CT1 timeouts of 100 ms (ROM:434-435, :752): fits SD's half-range rule, but proves nothing about it. |
| 8 | V55–HM | CONFLICT | (a) COGATN width; (b) CT target span | (a) V55:2441 × HM:483, :485; (b) V55:2469-2470, :3548 × HM:507 | **E-017** further side; **NEW-2** | Agree: F4 names (V55:1552-1557 = HM:358), GETCT lower 32 bits (V55:2466 = HM:500). |
| 9 | V55–DS | CONFLICT | (a) COGATN width; (b) CT event condition | (a) V55:2441 × DS:682-692; (b) V55:3548, :2467 × DS:1851-1853 | **E-017**; **NEW-1** | (a): V55 agrees with DS's own table (:1854). BRK trigger agrees (topic 1 pair 8, AGREE; DS silent on the code). F1/F2/F10 agree. |
| 10 | V55–SPEC | AGREE | F1 count; F10 64-bit | V55:5348-5363, :2471-2472 · SPEC:48, :35 | — | V55's 16 symbol values = SPEC's "16 event sources". |
| 11 | V55–PASM2 | CONFLICT | (a) COGATN width; (b) CT event condition | (a) V55:2441 × PASM2:1847, :1854; (b) V55:3548 × PASM2:857 | **E-017** further side; **NEW-1** | (b): PASM2:3308 agrees with V55. Agree: F4 names (V55:1552-1557 = PASM2:701-706), "17 event/interrupt mode constants" (PASM2:729) = V55's 16 values with two names on 0. |
| 12 | V55–CSV | CONFLICT | CT event condition | V55:3548, :2467 × CSV:169-171 | **NEW-1** | Agree: COGATN 16-bit (V55:2441 = CSV:364), F3 (SETINT D[3:0] = Table 101's 0..15), BRK trigger (topic 1 pair 10). |
| 13 | V55–ROM | AGREE | F1 values (0 = off, 4 = SE1); F4 (IJMP1, RETI1) | V55:5348, :5352, :2973, :2980 · ROM:506, :527, :525, :388 | — | — |
| 14 | HM–DS | CONFLICT | COGATN width | HM:483, :485 × DS:1854 | **E-017** further side | HM's sentence is DS's prose (DS:682-692) word for word, so HM and DS agree on the prose; the conflict is HM against DS's own table, E-017's (i). Agree: F4 (HM:358 = DS:558-563), debug INA/INB (HM:345 = DS:542). NEW-2 does not reach this pair: DS's "trigger on CT = D + S" fits HM's 23.9 s span (see NEW-2). |
| 15 | HM–SPEC | AGREE | F10 64-bit counter; debug interrupt exists | HM:497, :345 · SPEC:35, :40 | — | Thin: two shared facts, both at different precision. |
| 16 | HM–PASM2 | CONFLICT | (a) the COGATN example literal; (b) CT target span | (a) HM:484 × PASM2:1855; (b) HM:507 × PASM2:3308, :4254 | **E-001** (`RESOLVED`, `:283`); **NEW-2** | (a) is E-001's recorded (ii) secondary. COGATN width agrees (both 8 bits: HM:483, PASM2:1847), on E-017's 8-bit side together. PASM2 points the reader to "the Hardware Manual's System Counter section" (PASM2:2673); that section carries NEW-2's figure. |
| 17 | HM–CSV | CONFLICT | COGATN width | HM:483, :485 × CSV:364 | **E-017** further side | Agree: GETCT (HM:500-506 = CSV:284, the CSV marks `GETCT WC` shielded, the mechanism HM:506 describes; EF-156 measured it). NEW-2 does not reach this pair (the CSV's equality wording fits HM's span). |
| 18 | HM–ROM | AGREE | F4 vectors; F12 SETSE layout | HM:358 · ROM:390 (`fb3be9f5`: D $1F4 = IJMP1, S $1F5 = IRET1); HM:1352 · ROM:523 | — | Both write SETSE1 as `%mmm<<6 + pin`, as SD:2244-2260 lays out. |
| 19 | DS–SPEC | AGREE | F1, F2 counts; debug interrupt; F10 | DS:71-74, :95 · SPEC:35, :40, :45, :48 | — | — |
| 20 | DS–PASM2 | CONFLICT | (a) COGATN width; (b) WAITQMT; (c) CT event condition; (d) COGBRK cog field | (a) DS:1854 × PASM2:1847, :1854; (b) DS:1914-1928 × PASM2:3368; (c) DS:1851 × PASM2:3308; (d) DS:1941 × PASM2:1862, :1868 | **E-017**; **E-024**; **NEW-1**; **NEW-3** | (a): DS's prose agrees with PASM2; DS's table does not. (c): PASM2's ADDCT Result line (:857) agrees with DS; its POLLCT page does not. TRGINT agrees (both on E-056's "regardless" side). Topic 1 pair 16 linked E-024 for the same rows. |
| 21 | DS–CSV | CONFLICT | COGATN width | DS:682-692 × CSV:364 | **E-017** | DS's own table (:1854) is the CSV's text. Every other topic-10 row agrees word for word (ADDCT, POLL/WAIT/J, SETSE, SETINT, TRGINT, NIXINT, BRK, COGBRK, GETBRK, GETCT, RESI/RETI): DS:1759-1766, :1851-1960, :2084-2085 × CSV:169-171, :184-188, :205-236, :284, :291-336, :353-355. |
| 22 | DS–ROM | AGREE | F3, F4, F12 | DS:1954, :1759, :1766, :1910 · ROM:527, :390, :388, :523 | — | — |
| 23 | SPEC–PASM2 | AGREE | F2 count; F10 64-bit; debug single-step and breakpoint | SPEC:48, :35, :40 · PASM2:593-595, :504, :1618-1630 | — | Thin. |
| 24 | SPEC–CSV | AGREE | F2 count; F3 (16 sources); F10 64-bit | SPEC:48, :35 · CSV:334-336, :284 | — | Thin. |
| 25 | SPEC–ROM | SILENT | — | SPEC:35-48 · ROM:388-527 | — | SPEC states counts; the ROM states event numbers and encodings. No fact in common. |
| 26 | PASM2–CSV | CONFLICT | (a) CT event condition; (b) COGBRK cog field; (c) COGATN width; (d) WAITQMT | (a) PASM2:3308 × CSV:169; (b) PASM2:1862, :1868 × CSV:354; (c) PASM2:1847, :1854 × CSV:364; (d) PASM2:3368 × CSV:295-325 | **NEW-1**; **NEW-3**; **E-017** further side; **E-024** | (a) and (b): PASM2's own Result line (:857) and IN BRIEF row (:5529) carry the CSV's text. E-041 is topic 1's (PASM2:2670 × CSV:224). TRGINT agrees (both E-056's "regardless" side). |
| 27 | PASM2–ROM | AGREE | F3, F4, F6 | PASM2:5543-5544, :3526-3527, :4232 · ROM:527, :390, :775 | — | — |
| 28 | CSV–ROM | AGREE | encodings of SETINT1, SETSE1, RESI1, RETI1, GETCT, ADDCT1 | CSV:334, :291, :184, :188, :284, :169 · ROM:527 (`fd640825`), :523 (`fd670020`), :390 (`fb3be9f5`), :388 (`cb3bfff5`), :534 (`fd62c81a`), :535 (`fa62c941`) | — | Each word decodes to the CSV row's fixed fields. |

**Count.** 28 rows = the matrix's 28. AGREE 12 · CONFLICT 15 · SILENT 1 · UNDECIDED 0.
CONFLICT rows: 1, 2, 3, 5, 6, 8, 9, 11, 12, 14, 16, 17, 20, 21, 26.
AGREE rows: 4, 7, 10, 13, 15, 18, 19, 22, 23, 24, 27, 28. SILENT row: 25.

**Existing E-rows linked** (re-located 2026-11-27 by `grep -n '^## E-'` on `SOURCE-ERRATA.md`): E-001 (`RESOLVED`,
`:283`) pairs 2, 16; E-017 (`CONFIRMED`, `:751`) pairs 2, 3, 5, 8, 9, 11, 14, 17, 20, 21, 26; E-024 (`CONFIRMED`,
`:928`) pairs 3, 5, 6, 20, 26; E-052 (`CONFIRMED`, `:1651`) pair 1; E-056 (`CONFIRMED`, `:1747`) pairs 3, 5, 6;
E-063 (`CONFIRMED`, `:1909`) pair 1. Noted, not pair conflicts: E-041 (`:1396`, topic 1), E-046 (`:1510`, SD
against itself), E-049 (`:1579`) and E-050 (`:1605`) (SD and PASM2 on the same side against the bench).

**Negative control.** The head maps E-056 and E-063 to topic 10: E-056 found on pairs 3, 5, 6; E-063 on pair 1.

## Proposed entries (placeholder IDs; the arbiter allocates)

### NEW-1 — the CT event: the instruction tables say ADDCTx sets it "to trigger on CT = D + S"; the Silicon Doc, Spin2 v55 and the PASM2 Manual's own POLLCTx page say it is set whenever CT has **passed** the target (MSB of CT − CTx is 0) · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Instructions v35 – Rev B/C Silicon** (the instruction CSV) | ADDCT1..3, *Description* | *"Set CT1 event to trigger on CT = D + S. Adds S into D."* (CT2, CT3 likewise) | `sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:169-171` |
| Same sentence | **P2 Datasheet**, 2022/11/01 | *Event Instructions* table, ADDCT1..3 | *"Set CT1 event to trigger on CT = D + S. Adds S into D."* | `sources/p2-datasheet/p2-datasheet-text.txt:1851-1853` |
| Same claim | **PASM2 Manual**, 2022-11-01 | ADDCT1/2/3, *Result* | *"The Src value is added into Dest and the result is also stored in the hidden CT1, CT2, or CT3 event trigger register.  The event triggers when System Counter (CT) = original Dest + Src."* | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:857` |
| Against | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**EVENTS**, *POLLCT1/WAITCT1 event flag* | *"Cleared on ADDCT1."* · *"Set whenever CT passes the result of the ADDCT1 (MSB of CT minus CT1 is 0)."* · *"Also cleared on POLLCT1/WAITCT1/JCT1/JNCT1."* (CT2, CT3 likewise) | `sources/silicon-doc/silicon-doc-text.txt:2136-2152` |
| Against (same document as the claim) | PASM2 Manual | POLLCT1/2/3 and WAITCT1/2/3, *Explanation* | *"The counter 1, 2, or 3 event flag is set whenever the System Counter (CT) passes the value in the CT1, CT2, or CT3 event trigger register, respectively; i.e. MSB of (CT - CTx is 0)."* | `pasm2-manual-text-2026-11-27.txt:3308`, `:4254` |
| Against | **Spin2 Documentation** v55 | *DEBUG and interrupts*; Timing Methods | *"CT interrupts are not prone to this problem, though, since they have $8000_0000 clock cycles in which to be recognized."* · *"POLLCT(Tick) : Past \| Check if system counter has gone past 'Tick', returns -1 if past or 0 if not past."* | `spin2-v55-text-2026-11-27.txt:3548`, `:2467` |
| Bench (decides) | `EF-155` (`CONFIRMED`) | ledger heading and *Controls* | *"… and `POLLCT1` read twice with CT past CT1 and INT1 off reads 1 both times"* · *"CT1: first poll 1, second 1."* | `external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md:2506`, `:2512`; `EF-INDEX.md:196` |

**OUR FINDING (proposed).** For a target still in the future the two descriptions agree: the event happens when CT
reaches the target. They part for a target CT has already passed. Read as equality, the flag is raised once, at
CT = target, and a POLLCT1 clears it for good; read as the Silicon Doc's comparison, the flag is a level that stays
set while CT is less than $8000_0000 past the target, so a cleared flag is set again at once and a late ADDCT1
target fires immediately. EF-155 read the flag 1 on two polls in a row with CT past CT1: the comparison reading.
The PASM2 Manual states both, one on the ADDCT page and one on the POLLCT and WAITCT pages (secondary kind (i)).

**Would it disappear if Parallax fixed the document tomorrow?** Yes: "set when CT passes D + S" in the three table
rows and the PASM2 Result line. Erratum, primary kind (ii); secondary (i) the PASM2 Manual against its own pages;
(iv) EF-155 decides.

**Evidence tier:** six Parallax documents read directly, plus EF-155. · **Reached our KB?** **Serves both, leads
with the comparison:** `language/pasm2/addct1.yaml:12`, `addct2.yaml:12`, `addct3.yaml:5`, `:35` state the MSB rule
and add *"Parallax's documents also give the event as triggering when System Counter (CT) = original Dest + Src"*;
`pollct1.yaml:18`, `waitct1.yaml:14`, `architecture/event_system.yaml:87`, `:92`, `:97` serve the MSB rule. Class
search: `grep -rn -F "CT = D + S" deliverables/ai/P2 --include=*.yaml` (one source-citation line,
`addct3.yaml:29`). No correction proposed: the operative rule is served first; adding the E-row is a pointer only.

### NEW-2 — the Hardware Manual gives CT1-CT3 a span of "< 23.9s @ 180 MHz" (2^32 clocks); the Silicon Doc's passing rule, the PASM2 Manual and Spin2 v55 give **$8000_0000 clocks** (11.9 s at 180 MHz) · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Hardware Manual**, 2022-11-01 | Operation, *System Counter* (Heading 2) | *"For event handling, there are three hidden registers (CT1, CT2, and CT3) dedicated to short timeframe monitoring (< 23.9s @ 180 MHz).  These represent a target moment in time (future 32-bit value; CT), settable via the ADDCTx instructions and used internally by many event instructions."* | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:507` |
| Context (same paragraph) | same | the note before | *"This 64-bit value is handy for calculation of long time frame events (>23.8s @ 180 MHz)."* (2^32 / 180 MHz = 23.86 s; 23.8 and 23.9 round it two ways) | `:506` |
| Against | **Propeller 2 Documentation**, v35 | §EVENTS, *POLLCT1/WAITCT1 event flag* | *"Set whenever CT passes the result of the ADDCT1 (MSB of CT minus CT1 is 0)."* | `sources/silicon-doc/silicon-doc-text.txt:2137` |
| Against | **PASM2 Manual**, 2022-11-01 | POLLCTx / WAITCTx, *Explanation* | *"… i.e. MSB of (CT - CTx is 0)."* | `pasm2-manual-text-2026-11-27.txt:3308`, `:4254` |
| Against | **Spin2 Documentation** v55 | Timing Methods; *DEBUG and interrupts* | *"WAITUS(Microseconds) \| Wait Microseconds, uses CLKFREQ, duration must not exceed $8000_0000 clocks."* (WAITMS likewise) · *"… they have $8000_0000 clock cycles in which to be recognized."* | `spin2-v55-text-2026-11-27.txt:2469-2470`, `:3548` |
| Context (the code that runs) | ROM Booter v33_01j | serial timeouts | `timeout_per long rc_max/10 '100ms timeout for serial receive` · `timeout_cnt long 600 '60s timeout for serial completion` — the 60 s window is 600 CT1 targets of 100 ms | `sources/rom-booter/rom_booter_v33_01j.lst:434-435`, `:752` |

**OUR FINDING (proposed).** Under the passing rule a target more than $8000_0000 clocks ahead already reads as
passed (the MSB of CT − CTx is 0), so the flag is set at once; the usable span of a CT1-CT3 target is under
$8000_0000 clocks, 11.93 s at 180 MHz, half the Hardware Manual's 23.9 s. The Hardware Manual's figure is the
32-bit counter's wrap period, which only the equality reading of NEW-1 would let a CT target use. Not established
on the bench: no EF result arms a target beyond $8000_0000 (GAP-NEW-2). The arbiter may fold this into NEW-1 as a
further claim side; it is kept apart because the fix differs (a figure, not a condition).

**Would it disappear if Parallax fixed the document tomorrow?** Yes: "< 11.9 s @ 180 MHz ($8000_0000 clocks)".
Erratum, kind (ii).

**Evidence tier:** four Parallax documents read directly; arithmetic from the stated rule; no bench. · **Reached
our KB?** **Never carried:** `grep -rn -E "23\.[89] ?s|11\.9 ?s|23\.86|11\.93" deliverables/ai/P2 --include=*.yaml`
finds nothing; the Spin2 limit is served (`language/spin2/methods/waitus.yaml`, `waitms.yaml`,
`concepts/timing_operations.yaml`); no PASM2 page states a CT-target span.

### NEW-3 — COGBRK's cog field: the PASM2 Manual's COGBRK page says **"lower 3-bits" / Dest[2:0]**; its own IN BRIEF row, the instruction CSV and the Datasheet say **D[3:0]**, the Silicon Doc **%CCCC** · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **PASM2 Manual**, 2022-11-01 | COGBRK, operand line and *Explanation* | *"Dest is the register or 9-bit literal whose value (lower 3-bits) indicates which cog to trigger."* · *"Dest[2:0] indicates the ID of the desired cog."* | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:1862`, `:1868` |
| Against (same document) | same | Instructions IN BRIEF, Interrupts group | *"If in debug ISR, trigger asynchronous breakpoint in cog D[3:0]. Cog D[3:0] must have asynchronous breakpoint enabled."* | `:5529` |
| Against | **P2 Instructions v35 – Rev B/C Silicon** | COGBRK row | same sentence | `…Sheet1.csv:354` |
| Against | **P2 Datasheet**, 2022/11/01 | *Interrupt Instructions* table | same sentence | `sources/p2-datasheet/p2-datasheet-text.txt:1941-1943` |
| Against | **Propeller 2 Documentation**, v35 | §DEBUG INTERRUPT, `COGBRK D/#` | *"D/# = %CCCC: the cog in which to trigger an asynchronous breakpoint"* | `sources/silicon-doc/silicon-doc-text.txt:2524` |
| Context (the same pattern, other instructions) | PASM2 Manual | COGID, COGSTOP pages against their IN BRIEF rows | *"(lower 3-bits)"*, *"Dest[2:0]"* against *"check status of cog D[3:0]"*, *"Stop cog D[3:0]."* | `:1874`, `:1882-1883`, `:1973` against `:5189`, `:5195` |

**OUR FINDING (proposed).** The PASM2 Manual's pages write the cog field as the 3 bits an 8-cog part needs; its
summary, the CSV, the Datasheet and the Silicon Doc write 4 bits. The same split is E-017's for COGATN (8 against 16
bits), and the same open question follows: what a set D[3] does on the 8-cog part (ignored, or aliased onto cogs
0..7). For COGATN the bench answered it (EF-124: bits 8..15 reach no cog); for COGBRK, COGID and COGSTOP no EF entry
does (GAP-NEW-3). COGID and COGSTOP are outside topic 10 and are named here for the arbiter, not filed.

**Would it disappear if Parallax fixed the document tomorrow?** Yes, by one width. Erratum, primary kind (i); (ii)
the CSV, Datasheet and Silicon Doc.

**Evidence tier:** five Parallax passages read directly; no bench. · **Reached our KB?** **Serves all three, names
them:** `language/pasm2/cogbrk.yaml:5` ("cog IDs are 0-7: Parallax's documents also give the cog field as
Dest[2:0], Dest[3:0] and %CCCC"), `architecture/debug_interrupt.yaml:149`, `:189-193`. No correction proposed.

### Additions proposed to existing rows (no new ID)

- **E-017** — further sides on the 8-bit claim: the Hardware Manual repeats the Datasheet's prose word for word
  (`p2-hardware-manual-text-2026-11-27.txt:483`, `:485`), and the PASM2 Manual's COGATN page says *"(lower 8-bit
  pattern)"* and *"Dest bit positions 7:0 represent cogs 7 through 0"* (`pasm2-manual-text-2026-11-27.txt:1847`,
  `:1854`). Further sides on the 16-bit side: Spin2 v55 *"according to 16-bit CogMask"*
  (`spin2-v55-text-2026-11-27.txt:2441`) and the CSV *"D[15:0]"* (`…Sheet1.csv:364`). Its open question is now
  answered on the bench: `EF-124` (`CONFIRMED`, `EF-INDEX.md:165`; ledger `P2-EMPIRICAL-FINDINGS.md:2103`) — on the
  8-cog part bits 8..15 and `$FF00` reach no cog, bits 0..7 reach exactly cogs 0..7. The entry still says the
  question "belongs on the empirical ledger rather than in a guess here".
- **E-001** — current locator `p2-hardware-manual-text-2026-11-27.txt:484` (cites `p2-hardware-manual-text.txt:481`);
  the Silicon Doc's example prints the `%` too (`silicon-doc-text.txt:2022`, `COGATN  #%0000_0000_1111_0000`).
- **E-024** — the PASM2 locator is `pasm2-manual-text-2026-11-27.txt:3368` in the current capture (cites
  `pasm2-manual-text.txt:3367`).

## Proposed corrections entries

None. Each served conflict this topic touches already serves the operative rule and names the other wording
(NEW-1: `addct1.yaml:12` and siblings; NEW-3: `cogbrk.yaml:5`), or was never carried (NEW-2). By the ruling,
pointer-only fixes are not proposed. The one served page whose content may be wrong is `getbrk.yaml:46-47`; that is
a gap, not a documented conflict (GAP-NEW-1).

## Gaps (facts no document settles)

### GAP-NEW-1 — GETBRK WC's CT bits: is CT1 at D[03] and CT3 at D[01], as printed, or at D[01] and D[03]? (unexplained)
Only the Silicon Doc lays the word out (`silicon-doc-text.txt:2568-2584`); the tables say "See documentation"
(`…Sheet1.csv:353`, `p2-datasheet-text.txt:1944`). In that layout thirteen of the sixteen event-trap bits sit at
their event number (D[15] = QMT … D[04] = SE1, D[00] = INT), and the CT bits run the other way: *"D[03] =
CT-passed-CT1 / D[02] = CT-passed-CT2 / D[01] = CT-passed-CT3"* against events 1, 2, 3 = CT1, CT2, CT3
(`:2040-2042`). Nothing states that bit n is event n, so this is not filed as a conflict. Served as printed in
`language/pasm2/getbrk.yaml:46-47`. **Bench route** (bare board, no pins): with CT1 and CT3 idle, `GETCT x`,
`ADDCT1 x,#20`, `WAITX #40`, `GETBRK d WC`; read D[3:1]; repeat with ADDCT3. Bit 3 set for CT1 confirms the print.

### GAP-NEW-2 — does a CT target more than $8000_0000 clocks ahead fire at once? (settles NEW-2's chip side)
**Bench route:** `GETCT x`, `ADDCT1 x,##$9000_0000`, `POLLCT1 WC` at once: C = 1 under the passing rule (NEW-1);
control `ADDCT1 x,##$7000_0000`, C = 0. No pins.

### GAP-NEW-3 — on the 8-cog part, what does D[3] = 1 do in COGBRK, COGID and COGSTOP? (NEW-3)
**Bench route:** `COGID ##8 WC` with cog 0 running and cogs 1-7 stopped: C = 1 means D[3] is ignored (alias onto
cog 0), C = 0 means no cog 8. COGID first: COGSTOP #8 could stop cog 0 under the 3-bit reading.

## Observed, not a pair result (for the arbiter; not filed)

- **Interrupt latency.** No formal document states a figure (F16); v55's DEBUG note is qualitative (`:3548`). The
  bench has them: EF-154 (CT1 event to ISR 8..9 clocks, branch 4), EF-204 (COGATN to ISR 8..9).
- **Self-attention.** PASM2 says the attention flag is set "whenever another cog issues an attention request"
  (`:3289`), SD "by another cog or other cogs" (`:2053`); EF-099 and EF-125 found a cog's own COGATN bit raises its
  flag. The EF entries judge the documents silent ("does not exclude the issuing cog"); not filed.
- **The XRL name.** PASM2 calls XRL the "streamer-LUT-RAM-rollover" flag (`:534`, `:3421-3436`) while defining it as
  SD does, "location $1FF of the Lookup RAM is read by the streamer" (`:3436` = SD `:2196`): a name, not a value.
- **The spec sheet's "Counter Modes: 28 per cog"** (`SPEC:35`) matches no count in any formal document.
