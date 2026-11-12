# Second read: P-D (Goertzel / debugger) and P-J (SETQ spans, block limits) — 2026-11-12 bench run

Reader: independent second reader (AUTHORITATIVE-SOURCES §1.5). Order followed: (1) source headers and raw log values read first, every verdict re-derived; (2) only then the first reader's `pd-analysis.md` and `pj-analysis.md` opened. No hardware, no edits outside this file. Scratch scripts (read-only over the logs): `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/de1cbd16-1d26-4d65-9835-752af3fc90c9/scratchpad/pd_check.py`, `pj_f02.py`, `pj_sweep.py`, `pj_snap.py`. Line numbers are log lines (A = `debug_261112-134311.log`, B = `debug_261112-134323.log`, J = `debug_261112-134418.log`) unless marked SD / CSV / PM / EF.

## 0. Result in numbers

| | agreed | disagreed | claim too wide | held |
|---|---|---|---|---|
| Printed verdicts re-derived: P-D, 16 per build x 2 | 32 | 0 | - | - |
| Printed verdicts re-derived: P-J, 297 VERDICT lines (359 CASE lines) | 297 | 0 | - | - |
| First reader's draft EF records: P-D (6) | 5 | 0 | 1 (record 1) | - |
| First reader's draft EF records: P-J (8) | 6 (b c d e f g) | 0 | 1 (record a) | 1 (record h) |
| Other proposals / sentences | - | 2 small slips (section 3.3) | 1 (EF-034 supersession) | - |

No RIG FAIL, NO READING, RUN HUNG or canary line in A, B or J (`grep -a -c` over the three logs: 0 in A and B; in J the only `RIG FAIL` text is legend line 21).

## 1. P-D: re-derivation from raw values (before opening the first reader's report)

Build facts: `DEBUG_COGS` 5 in A (debug cog 2, A:21-22), 3 in B (debug cog 1, B:21-22). The two sources differ only on line 178 (`diff`). Hashes of the three `.bin` files equal the ones the first reader quotes (`sha256sum`). Debug cog prints `CogN INIT` five times and `CogN  BRK` twice per build, none from the other measuring cog (A:30,42,66,101,136 / 31,43; B:25,37,49,84,119 / 26,38).

**In-run controls, every trial (script `pd_check.py` over the `RAW tN hdr`/`cal` lines).** BASE = 2, cog/kind as planned, LUTF = PINF = XFIF = 0, CAL = -64 C low and +64 C high on X and Y (C = -19 / -37): 10 of 10 trials in each build.

**BRK control (EF-057's gate).** From `run1` block: RUL (NOP run, BRK run), XM, R1-P (NOP run, BRK run), RA-P:
- non-debug cog: RUL 4 / 4, XM 0, R1-P = -665 (Y -1,295) in both runs = BASE + 2, NOT INTERRUPTED. A t0 (A:29), A t2 (A:41), B t1 (B:36), B t3 (B:48).
- debug cog: RUL 4 / 13,331 (A t1 A:36, A t3 A:48) and 13,323 (B t0 B:31, B t2 B:43), XM 1, BRK-run R1-P = -4,845 (Y -9,435) = RA-P exactly. INTERRUPTED, READ MOVED PAST THE BURST.
- Both expected outcomes in both cog positions: gate held in both builds. Printed `CONTROL BRK` lines (A:163-170, B:163-170) agree.

**EF-057 comparison.** Re-implemented the program's own compare (`cmpt`) outside the rig: for each plain pair (debug trial vs the other cog's) 166 fields (reads less baseline, RUL, XM, flags), 3 pairs per build; for the BRK trials the run A and the NOP run, 10 fields, 2 pairs per build: 0 differences in both builds (518 compared values per build, matches `166*3 + 10*2`). The other cog's own repeat trials: 0 differences (A t6, t8 vs t4; B t7, t9 vs t5). So NOT PERTURBED (A:172, B:172) is right as a statement about what the program compares.

What the debug cog actually took in those trials (the width of the claim): its only debug interrupt before and during the plain trials is the one at COGINIT (SD:2397). COGINIT-to-first-GETCT is 42,333 / 42,326 clocks in the debug cog vs 707 / 706 without (A:33, B:28 and neighbours): the INIT interrupt, with its message at 2,000,000 baud, finishes before the worker's first GETCT. The worker executes no BRK in a plain trial. The supervisor prints only after the worker has finished or been stopped, so no debug message from cog 0 was in flight during any read. The BRK trials' NOP runs precede that trial's BRK run.

**Residue (fresh cog's first read vs the last read of the previous trial in the same cog).** All 8 same-cog pairs per build, X and Y: first read equals previous last read (A: cog 1 t2/t4/t6/t8, cog 2 t3/t5/t7/t9; B same). CARRIED in both cogs in both builds (A:181,190, B:181,190). The first run in each cog reads 0 (A:27,34; B:29,34) and is unscored (no earlier trial).

**GETXACC classes.** Non-debug cog, 3 trials per build: B non-zero for all 7 classes (-3,135 down to -4,047), G1 = G2 = G2L = G3 = B on X and Y, XMID 0 and XEND 1 (command still running at G2L, finished at the end) = UNCHANGED, 7 of 7 classes, 21 of 21 class-trials per build; `$4000` control reads UNCHANGED. Printed verdicts agree. Note on the evidence for "clears nothing": B for class k+1 equals G3 of class k plus the 8-term preamble (-152 = 8 C per class, -3,135 -> -3,287 -> ... -> -4,047), so the accumulator was carried through each class's command and three reads, not cleared. This ladder, not the G equalities alone, is what separates "not cleared" from SD:1604's own "subsequent GETXACC instructions will return the same values" (see section 3.1, record 4).

**SINC2 sequences (N = 64, 65; every plain trial of the non-debug cog; X and Y).** d1 = -38,304 / -39,520 = C N(N-1)/2 (2,016 / 2,080 C), not C N(N+1)/2: LAG; R1b - R1 = 0: HOLDS; d2 = d3 = -4,864 / -4,940 = 4 N C: NOT FLUSHED; d4 = -1,216 / -1,235 = N C, d5 = 0: the SINC1 zero burst flushes the first stage once. B - B0s = 0, SINC1 control sequences d1 = (N-1)C, d2 = C, d3 = d4 = d5 = 0. All 16 sequence-channel cells per build as printed (A:198-201, B:198-201).

**SINC2 read inside a burst.** RA - P = -620,160 / -1,207,680 = C 256*255/2 (A:156 prediction). Run B dly 30: R1-P = -11,970 = 630 C (i(i-1)/2 with i = 36), dly 94: -94,050 = 4,950 C (i = 100), both channels, RUL 4, XM 0 (landed, 12 of 12). dd = R1-P + R2 - (RA-P) = 0 in all 12; the "first stage also cleared" outcome would give -C i (N-i), not 0. R2b = R2 in all 12. PARTITIONS and HOLDS (A:203-204, B:203-204) agree. SINC1 run B reproduces EF-069: landings 35 / 99 (i - 1 for i = 36 / 100), dd = 0.

Verdict: every one of the 16 printed verdict lines per build re-derives; no rig defect found.

## 2. P-J: re-derivation from raw values

Which parts by script and which by hand:

- **F02, by script over all 359 CASE lines (`pj_f02.py`).** Parsed every `CASE` line: 45 instructions x 8 layouts, minus RDLONG's missing FIELD = 359; 45 PROBE lines all Q = 2 in every repeat; for every case the 3 repeats carry the same [class mask c_n Q-after], c_n equals the layout (S1 1, S2 2, S4 4, NOSQ/FIELD/S0/CANC/SKIP 0), class re-derived from the mask (`$F` TAKEN, `$1` NOT TAKEN, `$7` STALE; BITx masks shifted by base bit 4: `$F0` / `$10`) equals the printed class. Result: 0 of 359 flagged. Layout tally: NOSQ 45 x NOT TAKEN Q-after 2; FIELD 44 x TAKEN Q-after 2; S0 45 x TAKEN Q-after 3; S1, S2, S4, CANC, SKIP each 45 x NOT TAKEN Q-after 3. The 223 span verdict lines (44 x 5 + RDLONG S1 S2 S4) all read "NOT TAKEN: the span covered one"; 45 CONTROLS lines; EF-108 line (J:48). Total VERDICT lines 297 (`grep -a -c`), CASE lines 359.
- **F02 masks from the raw before/after, by script (`pj_snap.py`).** For every non-RND, non-RDLONG case (312) the mask recomputed from the first trial's printed `before ... after` (DIRA, OUTA, FLT/DRV DIRA and OUTA agreeing, the BIT register, INB for WRPIN/WYPIN/AKPIN, the Z lines for WXPIN) equals the printed mask: 312 of 312.
- **F02, by hand, one or more cases per family and every unusual case.** RDLONG (J:26-46: f_r0 only changed in NOSQ/S1/S2/S4/CANC/SKIP, f_r0..f_r3 in S0, c_n 1/2/4/0/0); DIRL (J:53-68: DIRA `$FF` to `$FE` / `$F0`); OUTH (J:260-275); FLTC (J:467-482, DIRA and OUTA agree); DRVNOT (J:766-781); DRVNZ and OUTNC (J:720-727, 306-313); BITH (J:812-827: reg `$10`, FIELD `$F0`); WRPIN (J:973-995: INB `...FFFE` / `...FFF0`); WXPIN (J:1004-1027: Z of P32 `$C3C3_0000`, FIELD P32..P35); WYPIN and AKPIN (J:1035-1088). Unusual: the two RND families, whose first trial can show no change (OUTRND NOSQ 0, FIELD 3, S0 7, S1 0, SKIP 1; BITRND FIELD `$80`, S0 `$50`, S1 `$10`: J:375-390, 927-942) — those are union masks over 32 trials, read as printed, not re-derived from first-trial snapshots (47 cases not snapshot-checked: 40 RND, 7 RDLONG).
- **F14, by hand and by script (`pj_sweep.py`).** All of it re-derived:
  - Count limit: op 0 x 512 `LUT[0] = $A500_0200` (J:1181), x 600 `LUT[88] = $A500_0258` and `LUT[89]` untouched (J:1183); op 1 hub[512] = `$B600_0000` (J:1187), x 600 hub[x] = `$B600_0058`, hub[x+1] = SENT (J:1189); op 2 hub[512] = image long 0 (J:1195), x 600 hub[512..514] = image 0..2 (J:1197). WRAP, x+1 longs, all three ops; `clocks` = (x+1) + 12 / 8 / 4. The op 2 not-SENT counts 511 / 512 / 600 for 512 / 513 / 601 longs are one short each time because the worker image holds one long equal to SENT (`k_sent long SENT`, source line 2092), not a short transfer.
  - `$1FC` and `$100` (J:1200-1207): FULL / WRAP as printed. EF-067 control (J:1209-1212): block at `$040`, PTRA +16 plain, +4 with ALTD. ALTD `$204` (J:1213): block at LUT `$004..$007`, `$1FC..` untouched: TRUNC9.
  - FIFO (J:1216-1224): idle min = max in every phase (81 for op 0, 75 for ops 1 and 3), loaded 129..153 / 123..147, so loaded > idle in all 8 phases, both repeats identical: DELAYED x3; delay 48..72 clocks.
  - Sweep (script over 4 ops x 11 N x 64 cells = 2,816 cells): t(64) - t(16) = 48 in every (a,p) for all 4 ops; t(N) - t(3) = N - 3 in every cell for N = 3..10; N = 1 lies on the same line; c = t - N ranges 10..17 (op 0, 2), 4..11 (op 1), 5..12 (op 3); each op's cells depend only on (a - p) mod 8 for every N (profile rebuilt from the cells equals the printed PHASE profile, 44 of 44); N = 8, op 0: t = 18..25, 48 of 64 cells in 16..23, floor(t/8) = 2 in 48 cells and 3 in 16.
  - `F14 rulers held` (J:1336), premises lines (J:1237, 1266, 1293, 1320).

Verdict: all 297 printed verdict lines re-derive; no printed value disagrees with the raw fields.

## 3. The first reader's draft EF records

### 3.1 P-D (`pd-analysis.md`)

Checked in every record: Result values verbatim from the log (spot-checked each quoted value against A/B), cited document lines open at the stated place, `*KB:*` paths exist. Paths checked and present under `deliverables/ai/P2/`: `architecture/debug_interrupt.yaml`, `architecture/streamer/overview.yaml`, `architecture/streamer/pin-capture.yaml`, `architecture/streamer/dds-goertzel.yaml`, `language/spin2/debug-commands/debug-strategy-guide.yaml`, `language/pasm2/brk.yaml`, `language/pasm2/getxacc.yaml`. Lines checked: `debug_interrupt.yaml:379, :381, :395-396`; `overview.yaml:184, :192`; `pin-capture.yaml:162`; `debug-strategy-guide.yaml:130`; `brk.yaml:49`; `getxacc.yaml:14-16, :26, :29-32, :82`; SD:1285-1604-1608..1618, SD:2397, SD:2491, SD:2498-2517; CSV:25 (NOP), CSV:289 (GETXACC "clear accumulators"), CSV:355 (BRK); ledger EF-034 :216, EF-056 :754, EF-057 :774, EF-069 :1033, EF-070 :1054, EF-072 :1105. All real. The 166-values-per-pair count is right. The hashes and the debug-line counts are right.

| Record | Reading | Verdict | Reason |
|---|---|---|---|
| 1. no-BRK debug cog reads the same | NOT PERTURBED | **CLAIM TOO WIDE (wording; data AGREE)** | See below. |
| 2. BRK delays the read ~13.3k clocks, accumulator unchanged | MOVED / 2-clock no-op | AGREE | Re-derived (section 1); "accumulator unchanged" rests on R1-P = RA-P and R2 = R1 in the same trial, which holds. 13,331 / 13,323 are tied to 2,000,000 baud by the record itself; keep that. |
| 3. fresh cog's first GETXACC = previous last read | CARRIED 8/8 per build | AGREE | 8 pairs per build, X and Y; same-cog only is stated. |
| 4. GETXACC clears nothing in 7 non-Goertzel classes | UNCHANGED 7/7 | AGREE, with an addition | The data hold. "Contradicts SD:1604" needs the cross-class ladder (B falls by 8 C per class, so the accumulator is carried from class to class) as its evidence: SD:1604 itself says "Subsequent GETXACC instructions will return the same values until a new streamer command executes", which G1 = G2 = G2L = G3 = B alone does not contradict (a holding-register reread would look the same). CSV:289 ("clear accumulators") is the plainer contradiction. The record already says the data path of each class was not observed; keep that. |
| 5. SINC2: LAG, HOLDS, NOT FLUSHED, SINC1 flush once | AGREE | AGREE | Finding candidate 1: the data refute "nothing spills into the next burst" for SINC2 (the held first stage persists across the SINC2 zero bursts); "the reading then holds all N terms" has no defined SINC2 meaning, so say "does not hold for SINC2", not "N terms contradicted". |
| 6. read inside a SINC2 burst partitions | dd = 0, 12/12 | AGREE | Only i = 36 and 100, N = 256, both listed as not tested beyond. |

**Record 1 (EF-057), the width.** Measured and re-derived: in two builds (debugger in cog 2, then cog 1), a measuring cog with the debugger enabled that executes no BRK reads exactly what the other cog reads, in 518 of 518 compared values per build, SINC1 and SINC2, N = 8/64/65/256, S = `$8000`, no message from cog 0 in flight during any read. What the debug cog did take: one INIT debug interrupt at COGINIT, finished before the first GETCT (about 41,600 clocks longer than the other cog), and, as the control, a BRK that moved a read 13.3k clocks later. The title, the "Kind: ... narrows EF-057's mechanism" line and finding candidate (a)3's closing sentence go wider than that: "the rule is justified against a debug interrupt inside a measurement ... not against debug-enable by itself" and "narrows EF-057's mechanism" assert a mechanism this run does not identify. EF-057 (ledger :774) had the launched cog live under the default mask with a probe that "crashed into the single-step debugger's memory dump" and an unrecorded program; this run neither reproduces nor explains its 1,000,000-7,000,000. Absolute reads in these very logs reach -526,110 and -1,415,139 with no debugger involvement (history carried across bursts and cogs), which is a candidate explanation the first reader already keeps as unreproduced. Required wording: "In these two builds a cog with the debugger enabled whose only debug interrupt was the INIT one at COGINIT, and which executed no BRK during a measurement, read the same Goertzel values as a cog without it; a BRK inside the read moved it past the burst. EF-057's 1,000,000-7,000,000 is not reproduced and its cause is not established." Drop "narrows the mechanism" and the "not against debug-enable by itself" sentence; the not-tested list (message traffic during a read; DEBUG()/BRK statements in the measuring cog; other cogs; other rates) must stay in the record, not only in the analysis.

### 3.2 P-J (`pj-analysis.md`)

KB paths exist (all under `deliverables/ai/P2/`): the 44 span pages present for the sample checked (`dirl`, `dirnot`, `outl`, `outnot`, `fltl`, `fltnot`, `drvl`, `drvnot`, `bitl`, `bitnot`, `wrpin`, `wxpin`, `wypin`, `akpin`), `setq`, `setq2`, `altd`, `rdlong`, `wrlong`, `concepts/special_registers.yaml`, `concepts/setq_block_ops.yaml`, `architecture/hub.yaml`, `lookup_ram.yaml`, `cog_state.yaml`. Lines checked: `setq_block_ops.yaml:16, :39, :49, :84, :184, :202, :207, :208, :210, :229-230`; `special_registers.yaml:56-58`; `dirh.yaml:28-29, :42`; SD:1181-1187, SD:3257, SD:3261-3281, SD:3276; PM:2115, :951, :1503-1579, :2094-2535, :3197-3271 (every one reads "When Dest/Src is a register ... unless a SETQ immediately precedes"); CSV:141 (ALTD), CSV:373 and the other "Prior SETQ overrides" rows (44 rows contain it), CSV:240-243, CSV:66-73. `grep -rn "setq8|EF-034|clk/long" deliverables/ai/P2` returns nothing, as stated. 297 VERDICT lines and 359 CASE lines confirmed.

| Record | Verdict | Reason |
|---|---|---|
| a. span after a non-adjacent SETQ is not applied | **CLAIM TOO WIDE (title lead and conformance line; data AGREE)** | See below. |
| b. RDLONG after 1/2/4 ADDs moves one long, Q reads 3 | AGREE | J:26-46 re-derived; EF-108's "Q was not read" gap is answered (Q = 3). |
| c. count above 511 wraps, x = 512 / 600, three ops | AGREE | Whole-array predictions for ops 0 and 1, fixed-position check for op 2, 3 fresh-cog repeats must agree (`agree3`, source 1101-1112). Op 2's not-SENT count shortfall is the image's own SENT long, not a short block. |
| d. SETQ2 #7 from `$1FC` wraps | AGREE | J:1200-1207. |
| e. ALTD `$204` gives `$004..$007` | AGREE | J:1213, one value only (stated). |
| f. FIFO delays a 64-long block write | AGREE | J:1216-1224; delay 48..72; SETQ2 RDLONG not tested (stated). |
| g. block time = N + c | AGREE | Everything in section 2 reproduces. Two wording points: "all 704 cells equal" is 704 per op (11 N x 64), 2,816 over the four ops; and the "supersedes EF-034" proposal below. |
| h. SETQ #511 WRLONG, hub `$1F8..$1FF` | **HELD, correctly (section 4)** | Title says "writes all 512 hub longs" and status `accepted`/`CONFIRMED`; neither is what was measured. |

**Record a, the width.** The title opens with the general rule "A SETQ that is not the instruction immediately before ... is not applied". Measured: only `ADD f_n,#1` executed 1, 2 or 4 times, one cancelled `ADD` and one `SKIP`-skipped `ADD`, immediate operand, cog execution, one value of Q. Two things stand against the general clause: (1) EF-067 (ledger :989) already records that an intervening `ALTD` does not consume a SETQ for a block RDLONG, and `dirh.yaml:28` plus its 43 siblings state (sourced to PM pp.38-39) that an ALTx between SETQ and the span keeps the override; ALTx between SETQ and a span is listed in the rig's NOT MEASURED. (2) "Conformance agrees with the PM wording as written for immediates": PM:2115 and its siblings are written only for a register operand ("When Dest is a register"), which the first reader's own Relation line says; the Verdicts line should read "consistent with PM:2115 extended from the register form to the immediate form (not written there); CSV silent on distance". Required wording for the title: "... is not applied when the instructions between are one, two or four executed `ADD`s, a cancelled `ADD`, or a `SKIP`-skipped `ADD`: the span covers one pin/bit (44 of 44 span instructions, immediate operand); Q still reads 3 afterwards". Drop the general "not the instruction immediately before" clause. Reading B (SD persistence applied by the span) is refuted for those cases, as stated.

**EF-034 and the proposed supersession: a different measure, not a refutation.** EF-034's source (`campaigns/2026-07-debug-conflict-tests/conflict-testH-eggbeater-timing.spin2:72-76, :92`) times one `SETQ #7` + `RDLONG` between two GETCTs and prints `(setq8 - base) / 8` with integer division (at 100 MHz, one unrecorded hub phase). J:1253 and my script: t(8 longs, op 0) = 18..25 clocks over the 64 (a,p) cells; floor(t/8) = 2 in 48 cells and 3 in the other 16, so EF-034's "2" is reproduced by this run for most phases. What J adds is the decomposition: t(N) = N + c, c = 10..17, marginal rate 1 clock per long (t(64) - t(16) = 48 in all 64 cells). So "setq8 = 2 clk/long" is the 8-long block's average cost including start-up, a true number for that block at most phases, and not a streaming rate; EF-INDEX row EF-034 already carries "NMW (study register 22; draft): streaming rate folds start-up". The first reader's proposal is "supersedes EF-034's `setq8` line only ... `2 clk/long` cannot stand as a rate" and §6's heading "a line is wrong as a rate". Too wide: say EF-NNN-g reproduces EF-034's figure as the 8-long block average, decomposes it (rate 1, start-up 10..17, phase-dependent), and closes the EF-INDEX NMW; EF-034's headline "streaming ~2 clk/long" is a rate claim that EF-NNN-g corrects, its `scalar1`, `scalar8`, `fifo16` figures are untouched. Whether the ledger calls that "supersedes" or "scoped by" is the arbiter's vocabulary; "refuted" or "wrong" is not supported. Also note the EF-034 rig ran at 100 MHz and this one at 200 MHz; both count system clocks, so the comparison stands.

### 3.3 Small slips in the first reader's text (not records)

- `pd-analysis.md` §6, EF-056 bullet: "holds in 16 of 16 pairs per build" — the run has 8 same-cog pairs per build (4 per cog), 16 only if X and Y are counted separately. The records themselves say 8 of 8. Correct to 8 of 8.
- `pj-analysis.md` EF-NNN-g Support: "all 704 cells equal" — 704 per op (see above).
- `pj-analysis.md` §2.1 line ranges for OUTNC (304-322) and DRVNZ (719-736) are 2 and 1 lines early in J (the CASE lines are 306 and 720); immaterial.

## 4. P-J's SETQ #511 WRLONG `hub[$1F8..$1FF]` record is held for a real reason

J:1191-1194. The eight hub longs written for cog `$1F8..$1FF` are `$0000_4CE7 $0008_0000 $0000_0000 $0000_0000 $0000_0000 $0000_0000 $0000_01F8 $4000_0200`, all not SENT (count 8). Reasons to hold, confirmed:

1. **The values are not identified.** The rig prints no register readout beside them: PTRA, PTRB, DIRA, DIRB, OUTA, OUTB, INA, INB were not captured in the same run, so "the registers' contents" and "something else in the cog RAM beneath the registers" are indistinguishable from this log. The first four-of-eight zeros are compatible with undriven DIRA/DIRB/OUTA/OUTB but equally with anything else. (A guess, not evidence: INB `$4000_0200` has bit 30 set, which is P62, the debug serial TX line idle high, and INA `$0000_01F8` would be P3..P8 high; if that were right these are live INA/INB reads. Nothing in the log confirms or refutes it, and F02's INB reads `$3FFF_FFFF` in the same session, so it is not an identification.)
2. **SD:3276 says the registers "cannot be transferred".** What was observed (eight non-sentinel longs) neither confirms nor refutes that sentence until the values are known: "not transferred" could mean "not their contents" or "nothing written"; this run excludes only "nothing written".
3. **The raw values were printed for repeat 0 only** (source line 1170-1172 prints inside the repeat-0 raw call); the record's "3 repeats agree" is true of the FULL class, not shown for these eight values.
4. **The record's own title overreaches**: "writes all 512 hub longs" is inferred (the FULL check compares hub[0], hub[1] and hub[512]; the 511 not-SENT total is explained by one SENT long in the image, inferred without a listing). What is measured is only "eight hub longs at the `$1F8..$1FF` offsets were not left at the sentinel".
5. **The F14 verdict for op 2 does not depend on it**: x = 511 FULL (J:1194) compares fixed positions; nothing else in P-J is held up by the hold.

Recommendation: hold; if recorded later, record only the eight observed values with "contents not identified", status not `CONFIRMED`; the bench follow-up the first reader names (seed `$1F8..$1FF` neighbours or print PTRA..INB in the same run) is the right one.

## 5. NOT CHECKED

- Hand-derivation of RND-family masks from first-trial snapshots (40 cases; only the union masks as printed, plus the first-trial lines for OUTRND and BITRND read above). 47 cases (40 RND, 7 RDLONG) were not snapshot-checked by script.
- Whether the 32 trials per F02 case each agree for non-RND families beyond the printed class (the rig's class comes from union/intersection masks; the first trial was checked).
- Alignment of EF-034's rig hub buffer to the 32-byte slice (unrecorded in EF-034).
- Whether `.bin` files equal a fresh compile (only `sha256sum` equality with the first reader's quoted values was checked).
- Any statement about how the log timestamps relate to the file mtimes; the pj-analysis build-time paragraph was not re-derived.
