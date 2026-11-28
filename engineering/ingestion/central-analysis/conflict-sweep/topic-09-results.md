# Topic 9 — CORDIC: pair results (task «#503», topic 9)

Matrix: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` head, k = 9, **36 pairs**.
Passages: `python3 engineering/tools/validation/sweep-topic-matrix.py --formal-set --sections show --show 9`.
Each capture was read at its passages and around them. Marginal cells read first: the Spec Sheet (`SPEC:13`,
`:34`; its *Hardware Function Highlights* line `SPEC:50` carries no keyword and was read), and the one line each
of the two Edge guides (`EC:19-20`, `EC32:23-24`).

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
| EC | P2 Edge Module #P2-EC v3.0 6/3/2022 (Rev D) | `edge-standard-module/edge-standard-module-text.txt` |
| EC32 | P2 Edge Module #P2-EC32MB v2.0 5/23/2022 (Rev B) | `edge-32mb-module/edge-32mb-module-narrative.txt` |

## Fact table (what each document states on topic 9)

| Fact | SD | V55 | HM | DS | SPEC | PASM2 | CSV | EC | EC32 |
|---|---|---|---|---|---|---|---|---|---|
| A CORDIC solver in the hub | "a CORDIC math solver" (`:137`); "In the hub, there is a 54-stage pipelined CORDIC solver" (`:3304`) | never names the CORDIC (`grep -n -i cordic` = 0) | "a CORDIC math solver" (`:189`, `:194`, `:335`); exclusive resource (`:313`) | "a CORDIC math solver" (`:21`); "pipelined calculator for math functions" (`:522`) | "a common hub with 512 KB of shared RAM and a CORDIC math solver" (`:13`) | "CORDIC Solver math instructions" (`:447`) | group "CORDIC Solver" (`:259-283`) | "64 -bit CORDIC math solver" (`:19-20`) | "64-bit CORDIC math solver" (`:24`) |
| Width label | **"32-bit, pipelined CORDIC solver with scale-factor correction"** (`:175`) | — | — (per-function widths only, `:648-655`) | **"32-bit, pipelined CORDIC solver with scale-factor correction"** (`:84`) | — | — | — | **"64-bit"** (`:19-20`) | **"64-bit"** (`:24`) |
| Stages / pipeline | 54-stage (`:3304`); "the pipeline is 54 clocks long" (`:3413`) | — | 54-stage (`:647`) | 54-stage (`:908`) | "54 stage" (`:34`) | "perform more complicated math operations in 54 clock cycles each" (`:447`) | — | — | — |
| Functions (8) | 8 listed (`:176-183`, `:3306-3313`) | ROTXY, POLXY, XYPOL, QSIN, QCOS, MULDIV64 (`:2484-2489`); QLOG, QEXP operators (`:2037-2048`); not tied to the CORDIC | 8 listed (`:648-655`) | 8 listed (`:85-92`, `:911-918`) | "8 function" (`:34`); "Math: SIN, LOG, TAN, ARC" (`:50`) | 8 start instructions + GETQX/GETQY (`:491-501`) | 8 begin rows + GETQX/GETQY (`:259-264`, `:272-273`, `:282-283`) | — | — |
| Issue cadence | "every 1/2/4/8/16 (#cogs) clocks" (`:184`); hub slot "zero to (cogs-1) clocks away" (`:3315`); "8 clocks for the current P2X8C4M64P" (`:3413`) | — | "once every eight clocks" (`:656`, `:194`) | "every 8 clocks" (`:93`, `:920`) | — | Q-instructions 2...9 (`:5658-5681`); `QMUL ##8192, #4 '2+2..9 cycles` (`:1452`) | 2...9 (8 cogs), 2...17 (16 cogs) (`:259-273`) | — | — |
| Result latency | "get results 55 clocks later" (`:184`); "Fifty-five clocks later" after the hand-off (`:3315`); demo comment "result 00 is ready at 54!!!" (`:3466`) | — | "retrieve the result 55 clocks later" (`:656`) | "55 clocks later" (`:93`, `:921`) | — | "54 clock cycles each" (`:447`) | — | — | — |
| GETQX/GETQY wait; clocks | wait for results (`:3315`, `:3323`); empty read "will only take two clocks" (`:3413`) | — | wait for results (`:659`, `:662`, `:669` …) | "Waits, in case result not ready", 2...58 (`:2011-2012`) | — | same, 2...58 (`:5652-5657`) | same, 2...58 for 8 and 16 cogs (`:282-283`) | — | — |
| Throughput; overwrite | overlap commands; interrupts off during a "juggle" or results "could be overwritten" (`:3413`) | — | "up to one CORDIC result every eight clocks"; results "overwritten by the following result, if any"; results deposited in hidden X/Y (`:656`) | same two sentences (`:921-926`) | — | — | — | — | — |
| Operand forms | QMUL `D/#,S/#` (`:3321`); `D/#,S,#` on eight lines (`:3333-3381`, **E-047**) | — | QMUL `D/#,S/#` (`:661`); `D/#,S,#` on the same eight lines (`:671-721`, E-047 further side) | `{#}D,{#}S` (`:2013-2028`) | — | `{#}D,{#}S` (`:5658-5680`) | `{#}D,{#}S` (`:259-264`) | — | — |
| Operand meaning; SETQ | {Q:D}/S, {D:Q}/S, √{S:D}, rotate (D,Q) by S, (X=D,Y=S) (`:3333-3381`); "COGINIT/QDIV/QFRAC/QROTATE executes without a preceding SETQ instruction - Q is set to zero." (`:1187`) | — | same lines (`:671-721`) | "{SETQ value or 32'b0, D} / S" etc. (`:2013-2028`); SETQ "Also used before MUXQ/COGINIT/QDIV/QFRAC/QROTATE/WAITxxx." (`:2100-2102`) | — | same rows (`:5658-5680`), SETQ (`:5795`); GETQX/GETQY result names (`:500-501`) | same rows (`:259-273`), SETQ (`:337`) | — | — |
| Angle unit | "$00000000..$FFFFFFFF = 0..359.9999999 degrees" (`:3362`) | `angle32bit` (`:2484-2486`); QSIN/QCOS "Use 0 for stepsInCircle = $1_0000_0000" (`:2487-2488`) | same as SD (`:699`, `:719`) | "unsigned 32-bit angle" (`:942-943`) | — | "by angle S" (`:5674`) | "by angle S" (`:263`) | — | — |
| Log format | "32 → 5.27" (`:182-183`); 5:27, "top 5 bits hold the whole part of the power-of-2 exponent and the bottom 27 bits hold the fractional part" (`:3312-3313`, `:3391`) | QLOG "Unsigned value to logarithm {5'whole, 27'fraction}" (`:2042`) | 5:27, "(5-bit exponent and 27-bit mantissa)" (`:654-655`, `:729`) | 5.27 (`:91-92`); 5:27 "(5-bit exponent and 27-bit mantissa)" (`:917-918`, `:960-961`); "{5'whole_exponent, 27'fractional_exponent}" (`:2016-2018`) | — | "{5'whole_exponent, 27'fractional_exponent}" (`:5668`) | same (`:272`) | — | — |
| QMT event and its instructions | event 15 (`:2054`, `:2291`, `:2569`); POLLQMT, JQMT/JNQMT (`:2079`, `:2121`); **"There's no 'WAITQMT'"** (`:2102`) but **"Also cleared on POLLQMT/WAITQMT/JQMT/JNQMT."** (`:2211`, **E-024**) | "15 \| EVENT_QMT \| GETQX/GETQY-on-empty event" (`:5363`) | reserved words JNQMT, POLLQMT, no WAITQMT (`:1825`, `:1848`) | JNQMT, JQMT, POLLQMT rows, no WAITQMT (`:1868`, `:1878`, `:1900`) | — | POLLQMT, JQMT, JNQMT (`:526`, `:573-574`, `:2725-2740`, `:3354-3367`); **"…POLLQMT, WAITQMT, JQMT, or JNQMT"** under the pin-pattern flag's name (`:3368`, **E-024**) | JQMT, JNQMT, POLLQMT rows, no WAITQMT (`:220`, `:236`, `:310`) | — | — |
| Spin2 names on the solver | — | methods `:2484-2489`; operators `:2037-2048` | reserved MULDIV64, POLXY, QCOS, QEXP, QLOG, QSIN, ROTXY, XYPOL (`:1832`, `:1848`, `:1855`, `:1876`) | — | — | reserved MULDIV64, POLXY, QCOS, QSIN, ROTXY, XYPOL (`:6305`, `:6535`, `:6563`, `:6571`, `:6635`, `:6996`) | — | — | — |

## Pair results (36)

| # | Pair | Verdict | Fact compared | Passages (capture:line each side) | E-row link or NEW-n | Note |
|---|---|---|---|---|---|---|
| 1 | SD–V55 | AGREE | log format; rotate/polar/vector functions; event 15; full-circle angle | SD:182-183, 3312-3313, 3391 · V55:2042 · SD:3309-3311 · V55:2484-2486 · SD:2054, 2291 · V55:5363 · SD:3362 · V55:2487-2488 | — | V55 never names the CORDIC; its `{5'whole, 27'fraction}` is SD's 5:27. V55's "0 for stepsInCircle = $1_0000_0000" fits SD's 2^32 steps = 360°: different precision. |
| 2 | SD–HM | CONFLICT | (a) WAITQMT; agree on the rest | (a) SD:2211 · HM:1825, 1848 | **E-024** (`CONFIRMED`, `SOURCE-ERRATA.md:928`) | Agree (HM adds a label to each function line) on 54 stages, the 8 functions, 55 clocks, the angle unit, the overwrite rule (SD:3304-3315, 3362, 3413 · HM:647-656, 699, 719). Both print E-047's `D/#,S,#` lines: agree with each other there. Issue cadence: SD 1/2/4/8/16 (#cogs), HM eight clocks: different precision. Log: SD "whole part … fractional part", HM "5-bit exponent and 27-bit mantissa": same layout, wording note. (a) rests on HM's reserved-word list having no WAITQMT — see QUESTION 1. |
| 3 | SD–DS | CONFLICT | (a) operand forms; (b) WAITQMT | (a) SD:3333-3381 · DS:2013-2028 · (b) SD:2211 · DS:1868, 1878, 1900 | **E-047** (`CONFIRMED`, :1531); **E-024** (:928) | Agree: "32-bit, pipelined CORDIC solver with scale-factor correction" and the 8-function list word for word (SD:175-184 · DS:84-93), 54 stages, 55 clocks. SD 1/2/4/8/16 against DS "every 8 clocks": different precision. (a) is topic 1 pair 3 (e); linked, not re-filed. |
| 4 | SD–SPEC | AGREE | hub solver; 54 stages; 8 functions | SD:137, 3304, 3306-3313 · SPEC:13, 34 | — | SPEC:50 "Math: SIN, LOG, TAN, ARC" is not set against SD's function list here: see Observation O-2. |
| 5 | SD–PASM2 | CONFLICT | (a) operand forms; (b) WAITQMT | (a) SD:3333-3381 · PASM2:5658-5680 · (b) SD:2102 · PASM2:3368 | **E-047** (:1531); **E-024** (:928) | Topic 1 pair 4 (e), (f). Agree on the operand meanings, GETQX/GETQY result names (SD:3325-3408 · PASM2:500-501), the log layout, event 15. PASM2's "54 clock cycles each" (PASM2:447) is SD's "the pipeline is 54 clocks long" (SD:3413), not SD's 55-clock hand-off-to-result figure: AGREE on this fact with a note (O-1). |
| 6 | SD–CSV | CONFLICT | (a) operand forms; (b) WAITQMT | (a) SD:3333-3381 · CSV:259-264 · (b) SD:2211 · CSV:220, 236, 310 | **E-047** (:1531); **E-024** (:928) | Topic 1 pair 5 (d), (e). CSV's 2...9 (8 cogs) / 2...17 (16 cogs) is SD's hub-slot wait of 0 to cogs-1 clocks (SD:3315); GETQX/GETQY 2...58 against SD's empty read "two clocks" (SD:3413): consistent minimum. Encodings (SD:5226-5254 · CSV) are topic 1's. |
| 7 | SD–EC | CONFLICT | width label | SD:175 · EC:19-20 | **NEW-1** | |
| 8 | SD–EC32 | CONFLICT | width label | SD:175 · EC32:24 | **NEW-1** | |
| 9 | V55–HM | AGREE | log format; functions; Spin2 names | V55:2042 · HM:654, 729 · V55:2484-2486 · HM:651-653 · V55:2037-2048, 2484-2489 · HM:1832, 1848, 1855, 1876 | — | HM's reserved words carry every V55 CORDIC method and operator name. |
| 10 | V55–DS | AGREE | log format; functions | V55:2042 · DS:917, 960-961, 2016-2018 · V55:2484-2486 · DS:914-916 | — | |
| 11 | V55–SPEC | SILENT | — | V55:2484-2489, 2037-2048 · SPEC:13, 34, 50 | — | SPEC speaks of the hardware solver; V55 never ties its QSIN/QLOG to it. |
| 12 | V55–PASM2 | AGREE | log format; Spin2 names | V55:2042 · PASM2:5668 · V55:2484-2489 · PASM2:6305, 6535, 6563, 6571, 6635, 6996 | — | |
| 13 | V55–CSV | AGREE | log format | V55:2042 · CSV:272 | — | Thin: one fact. |
| 14 | V55–EC | SILENT | — | | — | V55 names no CORDIC and no width. |
| 15 | V55–EC32 | SILENT | — | | — | |
| 16 | HM–DS | CONFLICT | operand forms | HM:671, 676, 679, 684, 694, 703, 712, 721 · DS:2013-2028 | **E-047** (:1531; HM already a further side) | Topic 1 pair 12. HM:647-655 and DS:908-918, HM:656 and DS:920-926, HM:659-736 and DS:929-965: the same text, HM adding the angle unit (HM:699, 719) and the hidden-X/Y sentence (HM:656; its revision row "Clarified CORDIC Solver result availability", HM:1896): different precision. |
| 17 | HM–SPEC | AGREE | hub solver; 54 stages; 8 functions | HM:189, 647-655 · SPEC:13, 34 | — | |
| 18 | HM–PASM2 | CONFLICT | (a) operand forms; (b) WAITQMT | (a) HM:671-721 · PASM2:5658-5680 · (b) HM:1825, 1848 · PASM2:3368 | **E-047** (:1531); **E-024** (:928) | (a) topic 1 pair 13. (b) see QUESTION 1. Latency: HM 55 against PASM2 "54 clock cycles each": AGREE with a note (O-1). Reserved words agree on the CORDIC names. |
| 19 | HM–CSV | CONFLICT | operand forms | HM:671-721 · CSV:259-264 | **E-047** (:1531) | Topic 1 pair 14. HM "once every eight clocks" against CSV's 16-cog column: different precision. |
| 20 | HM–EC | AGREE | a CORDIC math solver | HM:189 · EC:19-20 | — | HM gives no width label (its functions take 32-bit operands with a 64-bit product, numerator and radicand, HM:648-655), so NEW-1 is not set against HM. |
| 21 | HM–EC32 | AGREE | a CORDIC math solver | HM:189 · EC32:24 | — | As 20. |
| 22 | DS–SPEC | AGREE | hub solver; 54 stages; 8 functions | DS:21, 908-918 · SPEC:13, 34 | — | |
| 23 | DS–PASM2 | CONFLICT | WAITQMT | DS:1868, 1878, 1900 · PASM2:3368 | **E-024** (:928) | Topic 1 pair 16 (c). The CORDIC tables are identical in forms, text and clocks (DS:2011-2028 · PASM2:5652-5681). DS 55 against PASM2 54: O-1. |
| 24 | DS–CSV | AGREE | CORDIC rows; clocks; QMT rows; SETQ row | DS:2011-2028, 1868-1900, 2100-2102 · CSV:259-283, 220, 236, 310, 337 | — | Identical text; CSV adds the 16-cog columns (2...17; GETQX 2...58 unchanged): different precision. |
| 25 | DS–EC | CONFLICT | width label | DS:84 · EC:19-20 | **NEW-1** | |
| 26 | DS–EC32 | CONFLICT | width label | DS:84 · EC32:24 | **NEW-1** | |
| 27 | SPEC–PASM2 | AGREE | 54; 8 instructions | SPEC:34 · PASM2:447, 491-499 | — | PASM2's 54 clock cycles meets SPEC's 54 stages. |
| 28 | SPEC–CSV | AGREE | 8 functions | SPEC:34 · CSV:259-264, 272-273 | — | Thin: the CSV's eight begin rows. |
| 29 | SPEC–EC | AGREE | a CORDIC math solver | SPEC:13, 34 · EC:19-20 | — | SPEC gives no width, so NEW-1 does not reach this pair. |
| 30 | SPEC–EC32 | AGREE | a CORDIC math solver | SPEC:13, 34 · EC32:24 | — | As 29. |
| 31 | PASM2–CSV | CONFLICT | WAITQMT | PASM2:3368 · CSV:220, 236, 310 | **E-024** (:928) | Topic 1 pair 19 (e). CORDIC rows identical (PASM2:5652-5681 · CSV:259-283). |
| 32 | PASM2–EC | AGREE | a CORDIC solver | PASM2:447 · EC:19-20 | — | No width in PASM2; as 20. |
| 33 | PASM2–EC32 | AGREE | a CORDIC solver | PASM2:447 · EC32:24 | — | As 32. |
| 34 | CSV–EC | AGREE | a CORDIC solver | CSV:259 · EC:19-20 | — | Thin: the CSV's "CORDIC Solver" group; no width. |
| 35 | CSV–EC32 | AGREE | a CORDIC solver | CSV:259 · EC32:24 | — | As 34. |
| 36 | EC–EC32 | AGREE | "64-bit CORDIC math solver" | EC:19-20 · EC32:24 | — | The same sentence; they agree with each other on the figure NEW-1 files. |

**Count.** 36 rows = the matrix's 36. AGREE 20 · CONFLICT 13 · SILENT 3 · UNDECIDED 0.
CONFLICT rows: 2, 3, 5, 6, 7, 8, 16, 18, 19, 23, 25, 26, 31.
SILENT rows: 11, 14, 15.

**Every CONFLICT row links an existing E-row or carries a NEW-n:** 2 E-024 · 3 E-047, E-024 · 5 E-047, E-024 ·
6 E-047, E-024 · 7 NEW-1 · 8 NEW-1 · 16 E-047 · 18 E-047, E-024 · 19 E-047 · 23 E-024 · 25 NEW-1 · 26 NEW-1 · 31 E-024.

**Existing E-rows linked** (re-located by `grep -n '^## E-'` on `SOURCE-ERRATA.md`, 2026-11-27): **E-047**
(`CONFIRMED`, `:1531`) on pairs 3, 5, 6, 16, 18, 19 — the operand-form slip topic 1 already filed and extended
with the HM (its further sides, `:1547-1551`); **E-024** (`CONFIRMED`, `:928`) on pairs 2, 3, 5, 6, 18, 23, 31.
Topic 1 linked E-024 on its pairs SD×PASM2, SD×CSV, DS×PASM2 and PASM2×CSV only; pairs 2, 3 and 18 here add
the HM's reserved-word list and the DS's instruction table as Against sides (QUESTION 1). Topic 1's locators
E-047 `:1475` and E-024 `:895` are the register's older line numbers.

### Additions proposed to existing rows (no new ID)

- **E-024** — the PASM2 side's locator moves to the current capture: `pasm2-manual/pasm2-manual-text-2026-11-27.txt:3368`
  (was `pasm2-manual-text.txt:3367`). Further Against sides, each naming the QMT instructions with no WAITQMT:
  the Datasheet's instruction table (`p2-datasheet/p2-datasheet-text.txt:1868`, `:1878`, `:1900`), the
  instruction CSV (`…Sheet1.csv:220`, `:236`, `:310`), the Hardware Manual's reserved words
  (`p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:1825`, `:1848`), and the PASM2 Manual's own
  reserved-word list (`PROPELLER 2 RESERVED WORDS (SPIN2 + PASM2)`, `:5805` on; `grep -c WAITQMT` on the capture
  = 1, the `:3368` line).
- **E-047** — none: topic 1's further sides already cover every topic-9 passage.

## Proposed entries (placeholder IDs; the arbiter allocates)

### NEW-1 — both Edge Module guides call the P2's solver a **"64-bit CORDIC math solver"**; the Silicon Doc and the Datasheet call it a **"32-bit, pipelined CORDIC solver"** · proposed `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Edge Module (#P2-EC)**, v3.0 6/3/2022 (Rev D) | p.1, overview | *"The P2 is an 8-core 32 bit CPU with 32-bit timers, 64 -bit CORDIC math solver, and custom analog pad rings with Smart-pin functionality at all 64 I/O pins."* (the capture breaks the line between `64` and `-bit`) | `sources/edge-standard-module/edge-standard-module-text.txt:19-20` |
| The claim | **P2 Edge Module with 32MB RAM (#P2-EC32MB)**, v2.0 5/23/2022 (Rev B) | p.1, overview | *"The P2 is an 8-core 32 bit CPU with 32-bit timers, 64-bit CORDIC math solver, and custom analog pad rings with Smart-pin functionality at all 64 I/O pins."* | `sources/edge-32mb-module/edge-32mb-module-narrative.txt:23-25` |
| Against | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | OVERVIEW, *The hub provides the cogs with:* | *"32-bit, pipelined CORDIC solver with scale-factor correction"* · *"32-bit x 32-bit unsigned multiply with 64-bit result"* · *"64-bit / 32-bit unsigned divide with 32-bit quotient and 32-bit remainder"* · *"64-bit → 32-bit square root"* | `sources/silicon-doc/silicon-doc-text.txt:175-178` |
| Against | **P2 Datasheet**, 2022/11/01 | p.2, FEATURES, *Central hub serving the processors with:* | the same four lines | `sources/p2-datasheet/p2-datasheet-text.txt:84-87` |
| Context | **P2 Hardware Manual**, 2022-11-01 | Hub, *CORDIC Solver* | *"Multiply: 32 x 32 unsigned multiply with 64-bit product"* … *"Rotation: 32-bit signed (X, Y) rotation around (0, 0) by a 32-bit angle with 32-bit signed (X, Y) results"* … (no width label) | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:647-655` |
| Context | **P2 Spec Sheet**, 10/13/2021 | *Hardware Function Highlights* | *"CORDIC math solver: 54 stage, 8 function"* (no width) | `sources/p2-spec-sheet/p2-spec-sheet-text.txt:34` |

**OUR FINDING (proposed).** The solver takes 32-bit operands and gives 32-bit results; 64 bits occur only as the
multiply's product, the divide's numerator and the square root's input, each two 32-bit longs (SETQ in, GETQY
out). The two chip documents that give the solver a width give 32 bits; "64-bit" matches none of their
descriptions. Not established: what the guides' figure was meant to name; no source says.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum, kind **(ii)**.

**Evidence tier:** two board guides against two chip documents, read directly; no bench. · **Reached our KB?**
**Never carried:** `grep -rn -i -E "64.?bit CORDIC|CORDIC.{0,40}64.?bit" deliverables/ai/P2 --include=*.yaml`
finds only `language/pasm2/qdiv.yaml:19` and `language/pasm2/qfrac.yaml:19` ("divides a 64-bit numerator",
right); the hardware pages give the CORDIC no width (`grep -rn -i cordic deliverables/ai/P2/hardware`:
`p2-hardware-feature-comparison.yaml:256`, `:312`).

## Proposed corrections entries

None. NEW-1 never reached the served YAML. E-047 was never carried (its own entry) and E-024's served pages
follow the Silicon Doc's "no WAITQMT" (its own entry). The PASM2 Manual's "54 clock cycles each" (O-1) is not
served: the KB states 55 clocks hand-off to result and the 54-stage pipeline as separate facts
(`language/spin2/concepts/cordic_solver.yaml:113`; `architecture/cordic.yaml:22-23`), so no code an agent writes
would change.

## Gaps

None new. Every topic-9 fact compared is stated by at least one formal document. (A divide by zero, which no
formal document states, is already settled by `EF-089` and served.)

## Observations (not pair results; not filed here)

- **O-1 — 54 against 55 clocks.** The PASM2 Manual: *"The CORDIC (COordinate Rotation DIgital Computer)
  instructions perform more complicated math operations in 54 clock cycles each."* (`PASM2:447`). SD, HM and DS
  give results 55 clocks after the hand-off (`SD:184`, `:3315`; `HM:656`; `DS:93`, `:921`), and SD also says
  *"the pipeline is 54 clocks long"* (`SD:3413`). Read as the time an operation spends in the pipeline, PASM2's
  54 is SD's own 54, so it is recorded as AGREE with a note on pairs 5, 18, 23 and 27. A reader who takes it as
  the wait before GETQX would plan one clock short; it changes no served text (see above).
- **O-2 — the Spec Sheet's "Math: SIN, LOG, TAN, ARC"** (`SPEC:50`, a highlights line with no keyword). No formal
  document lists a tangent among the solver's functions (SD:3306-3313's eight). Tangent can be reached with
  QROTATE then a divide, and "TAN, ARC" may name the arctangent QVECTOR returns; no document says. Recommended
  not to file: it names math the chip supports, not the solver's function list.
- **O-3 — the Silicon Doc's demo comment.** In the *CORDIC overlapping command demo*, the first QROTATE's
  comment reads `'?w+2 2!` and the eighth's `'4w+2 58! result 00 is ready at 54!!!` (`SD:3445`, `:3466`); by its
  own clock column that is 52 clocks after the first command's tick, against the section's *"Fifty-five clocks
  later"* (`SD:3315`). The column's origin ("?" wait) is not defined, so whether this is a slip cannot be read
  from the text. **UNDECIDED** (Silicon Doc against itself, kind (i) if it is one): is the "54" a clock count from
  the first command's hand-off? Bench route: sweep a `WAITX` between a hub-slot-aligned `QMUL` and a `GETCT`-timed
  `GETQX`; the smallest wait at which `GETQX` takes 2 clocks gives the latency in the demo's terms.
- **O-4 — the Silicon Doc's QMT wording at three precisions:** *"without any CORDIC results available"*
  (`SD:2054`), *"…available or in progress"* (`SD:2210`, `:2291`), *"without prior CORDIC command"* (`SD:2569`).
  The same event; different precision.
- **O-5 — the 5-stage CORDIC rotator** of the colourspace/IQ modulator (`SD:1869`) is a separate rotator, not
  the hub solver; no other formal document speaks of it.
- **O-6 — HM:669** reads *"(f$or quotient and remainder, respectively)"*; a stray `$` in the capture or the
  manual; not checked against the .docx; no value is affected.
