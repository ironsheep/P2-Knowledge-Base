# P-D streamer / Goertzel: results analysis (2026-11-12 bench run)

Program: `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pd-goertzel-a.spin2` / `-b.spin2` (differ only in line 178, `DEBUG_COGS`).
Logs (git-ignored, under `campaigns/2026-11-evidence-trust/tests/logs/`): **A** = `debug_261112-134311.log` (build a, `DEBUG_COGS` 5, debug cog = 2, other = 1); **B** = `debug_261112-134323.log` (build b, `DEBUG_COGS` 3, debug cog = 1, other = 2). All line numbers below are log lines. VO rows VO-J-077..079. Rev C P2, 200 MHz, debug baud 2,000,000 (A:6, B:6).

Triage re-checked: 16 `VERDICT` lines per build (A:172,181,190,191-197,198-201,203,204; B:172,181,190,191-197,198-201,203,204), no `RIG FAIL`, no `NO READING`, no `RUN HUNG`, no canary line. Every trial header carries LUTF = PINF = PINL = XFIF = XFIL = BZ = 0 and BASE = 2 (field 4 of each `RAW tN hdr`), and cog/kind equal the plan (A:27,34,39,46,51,... ; B:29,34,41,46,52,...). `CONTROL SINC1 ... 1 1 1` in both (A:171, B:171).

Debug-cog line counts: **A** `Cog2  INIT` at A:30,42,66,101,136 = 5; `Cog2  BRK` at A:31,43 = 2. **B** `Cog1  INIT` at B:25,37,49,84,119 = 5; `Cog1  BRK` at B:26,38 = 2. No INIT/BRK line from the non-debug measuring cog in either log. Both match the run-sheet expectation. (The trailing `ROUTING ERROR: Binary data` at A:206 / B:206 is the terminal's handling of the session-end bytes after `=== END ===`, not a rig event.)

## 1. Summary table

| Question | Build a (debug cog 2) | Build b (debug cog 1) | Status |
|---|---|---|---|
| BRK control (gates EF-057) | t0 cog1 NOT INTERRUPTED, t1 cog2 MOVED, t2 NOT INT., t3 MOVED (A:163-170) | t0 cog1 MOVED, t1 NOT INT., t2 MOVED, t3 NOT INT. (B:163-170) | accepted, both builds, as expected both ways |
| EF-057: debugger in measuring cog, no BRK | NOT PERTURBED (A:172) | NOT PERTURBED (B:172) | accepted, hand-derived equal |
| EF-057 residue, debug cog | CARRIED (A:181, cog 2) | CARRIED (B:181, cog 1) | accepted |
| EF-057 residue, other cog | CARRIED (A:190, cog 1) | CARRIED (B:190, cog 2) | accepted |
| GETXACC class imm->pins `$4000` (control) | UNCHANGED | UNCHANGED | accepted |
| class imm->LUT `$0000` | UNCHANGED | UNCHANGED | accepted |
| class RDFAST->LUT `$7002` | UNCHANGED | UNCHANGED | accepted |
| class RDFAST->pins `$8000` | UNCHANGED | UNCHANGED | accepted |
| class RDFAST->RGB `$B006` | UNCHANGED | UNCHANGED | accepted |
| class pins->DACs/WRFAST `$C000` | UNCHANGED | UNCHANGED | accepted |
| class ADC->DACs/WRFAST `$F002` | UNCHANGED | UNCHANGED | accepted |
| SINC2 burst from J = 0 | LAG, d1 = C N(N-1)/2 | LAG | accepted |
| SINC2 idle read after a burst | HOLDS | HOLDS | accepted |
| SINC2 zero burst in SINC2 mode | NOT FLUSHED (4 N C each) | NOT FLUSHED | accepted |
| SINC1 zero burst after the SINC2 ones | FLUSHES THE FIRST STAGE (N C once, then 0) | same | accepted |
| SINC2 read inside a burst | PARTITIONS (12 of 12 landed) | PARTITIONS (12 of 12 landed) | accepted |
| SINC2 idle read after a read inside | HOLDS | HOLDS | accepted |

RIG FAIL: none. NO READING: none. Hand-derivation agrees with every printed verdict in both builds (no rig defect found).

## 2. Per-question hand-trace

Record layout (from the source): hdr = B0X B0Y T1 BASE COG KIND B1X B1Y LASTX LASTY LUTF PINF PINL XFIF XFIL BZ; cal = P R (low) then P R (high), each X Y; run1/run2 = run A (PX PY RAX RAY) then two run B blocks (PX PY R1X R1Y RUL XM R2X R2Y R2bX R2bY); cls = BX BY G1 G2 G2L G3 (each X Y) XMID XEND; seq = B0s B R1 R1b R2 R3 R4 R5 (each X Y). C = -19 (X), -37 (Y).

### 2.1 In-run controls (every trial)
- BASE = 2 in all 10 trials of both logs (EF-035).
- CAL, A:29 (t0): low R-P = -1,216 / -2,368 = 64 C; high R-P = 0-(-1,216) = +1,216 / +2,368. t2 (A:40): -5,415-(-4,199) = -1,216; -10,545-(-8,177) = -2,368; high -4,199-(-5,415) = +1,216. Same shape in t4..t9 and B.
- SINC1 run A (A:29, t0): RA-P = -4,997-(-152) = -4,845 = 255 C; Y -9,731-(-296) = -9,435 = 255 x -37. SINC1 run B (A:29, t0, dly 30): R1-P = -5,833-(-5,168) = -665 = 35 C (Y -1,295 = 35 x -37), RUL 4, XM 0, dd = -665 + (-4,180) + 4,845 = 0, R2b = R2. dly 94 (A:53, t4): R1-P = -6,232-(-4,351) = -1,881 = 99 C, Y -3,663 = 99 x -37, RUL 4, XM 0, dd = -1,881 + (-2,964) + 4,845 = 0. Landing k = dly + 5 in both: the 64-clock dly difference gives 64 more terms.
- SINC1 sequences (A:61-62, t4): N64 B0s = B = -4,047; R1 = -5,244, d1 = -1,197 = 63 C; R1b = R1; R2 = -5,263, d2 = -19 = C; R3 = R4 = R5 = R2 (d3 = d4 = d5 = 0); B - B0s = 0. N65: B -5,263, R1 -6,479, d1 = -1,216 = 64 C; R2 -6,498, d2 = -19; then 0. Y: -10,212+7,881 = -2,331 = 63 x -37; d2 = -37. Printed `CONTROL SINC1 ... 1 1 1` (A:171) agrees.

### 2.2 BRK control (A:163-170, B:163-170)
Computed from the raw blocks, not the CONTROL line.
- Non-debug cog, A t0 (A:29): NOP run block `-4,351 -8,473 -5,016 -9,768 4 0 ...`: RUL 4, XM 0, R1-P = -665 (= its NOP twin's -665, the first run B block on the same line). NOT INTERRUPTED. A t2 (A:41) same. B t1 (B:36), B t3 (B:48): same values.
- Debug cog, A t1 (A:36): BRK run block `-4,351 -8,473 -9,196 -17,908 13,331 1 -9,196 -17,908 -9,196 -17,908`: R1-P = -9,196+4,351 = -4,845 = RA-P exactly (Y -17,908+8,473 = -9,435 = RA-P), RUL 13,331 >= 272, XM 1. MOVED. A t3 (A:48) identical. B t0 (B:31) and t2 (B:43): RUL 13,323, XM 1, R1-P -4,845: MOVED.
- Reading: a debug interrupt inside a read window moved the read after the end of the burst by about 13,3xx clocks; the accumulator itself was not altered (R1 equals the whole-burst value; R2 = R1, an idle read). A 2-clock BRK in the non-debug cog behaves as its NOP twin. XM = 1 in the BRK run: the XFI flag set by the burst's end stood across the debug ISR, and XFIF = 0 in every trial of both logs, so no XFI miss on any BRK trial (nothing EF-057-relevant to flag from run-sheet-notes P-D line 52).
- Cog-dependent difference: the debug cog's BRK run RUL is 13,331 in cog 2 (A) and 13,323 in cog 1 (B), 8 clocks apart. The COGINIT-to-first-GETCT latency (PRINT-ONLY) is 42,333 (cog 2, debug) / 42,326 (cog 1, debug) against 707 (cog 1) / 706 (cog 2) without the debugger. The 7-8 clock cog difference is the only cross-build difference in any debug-cog value besides absolute counters; it is not a perturbation of a Goertzel read. Whether the ~13,3xx and ~41,6xx clocks are mostly the debugger's message transmission at 2,000,000 baud (~1,000 clocks per byte at 200 MHz: 11 bytes for the BRK message, 39 for the INIT message, plus ~2,3xx-2,6xx of ISR work) was not measured; it is arithmetic only. Treat the ~13,3xx figure as true at 2,000,000 baud with that message, not as a constant.

### 2.3 EF-057 verdict: debugger in the measuring cog, no BRK (A:172, B:172)
The program compares, per plain trial pair (debug cog vs the other cog, same trial index), 166 values (each a read less its own baseline, or a ruler/flag); per BRK-trial pair the run A and the NOP run, 10 values. Build a: pairs t5/t4, t7/t6, t9/t8 (plain) and t1/t0, t3/t2 (BRK): 3 x 166 + 2 x 10 = 518 compared values. Build b: pairs t4/t5, t6/t7, t8/t9 and t0/t1, t2/t3: 518.
Hand check:
- Class, sequence and run2 lines are printed with identical absolute values in all six plain trials of each log: `grep -a -c -F` of the seven class lines and of the four sequence lines plus the run2 line, each with its exact printed values, returns 42 (= 7 x 6) and 30 (= 5 x 6) in A and in B. So every class, sequence and SINC2 cell of the debug cog equals the other cog's, in both builds, and A equals B.
- CAL: same deltas (all pairs; e.g. A:40 vs A:47, A:52 vs A:70).
- SINC1 run1 (A:53 t4 other cog vs A:71 t5 debug cog): RA-P -4,845 both; R1-P -665 both (dly 30), -1,881 both (dly 94); R2 -4,180 / -2,964 both; RUL 4, XM 0 both. Same for t6/t7 (A:88 vs A:106: -535,971+531,126 = -4,845, etc.) and t8/t9. Build b: B:54 (t4 debug) vs B:71 (t5): same.
- BRK-trial NOP runs: A t0 (non-debug) NOP run -665, R2 -4,180 equal A t1 (debug) NOP run -665, R2 -4,180 (A:29 vs A:36); A t2 vs A t3 (A:41 vs A:48): the NOP runs equal (R1-P -665, R2 -4,180, RUL 4, XM 0). Build b: B:31/B:36, B:43/B:48 likewise. Note the BRK trials' run A, RA-P = -4,845 in all four.
- The other cog's own trials repeat (the gate): non-debug cog, A t4, t6, t8 (cog 1): CAL, run1 deltas and every class/sequence/run2 line equal. NOT PERTURBED stands, n = 0 in both builds.
- Crossover, cell by cell: debug and non-debug values are equal within each build and the same cells are equal across builds although the debugger sits in cog 2 (A) and cog 1 (B). Cogs 1 and 2 therefore stream identically in every compared cell. Cells that differ across builds or cogs are only: hdr T1 (absolute counter), PRINT-ONLY latency, and the BRK-trial run's RUL (13,331 vs 13,323) and its follow-on absolutes (history).
- Width: the debug cog executes no BRK/DEBUG statement in these trials; its only debug interrupt is the INIT at each COGINIT (5 per build). NOT PERTURBED therefore covers: debug-enable plus that INIT interrupt, both cog positions, one Goertzel configuration (N 8/64/65/256, S = `$8000`, P3 low except CAL), reads taken as differences from baselines.

### 2.4 EF-057 residue (A:173-190, B:173-190)
First read of trial t (B0, the fresh cog's first instruction) against the last read of trial t-2 in the same cog.
- A, cog 2 (debug): t3 B0 = -9,196/-17,908 (A:46), t1 LAST = -9,196/-17,908 (A:34): equal. t5 B0 -9,196/-17,908 (A:69) vs t3 LAST -9,196/-17,908 (A:46). t7 B0 -526,110/-1,024,530 (A:104) vs t5 LAST -526,110/-1,024,530 (A:69). t9 (A:139) vs t7 (A:104): equal. CARRIED, 4 of 4.
- A, cog 1: t2 B0 -4,180/-8,140 (A:39) vs t0 LAST -4,180/-8,140 (A:27); t4 (A:51) vs t2 (A:39); t6 B0 -526,110 (A:86) vs t4 LAST -526,110 (A:51); t8 (A:121) vs t6 (A:86). CARRIED, 4 of 4.
- B: same, cog 1 (debug) t2 (B:41) vs t0 (B:29) -9,196; t4, t6, t8 equal; cog 2 t3, t5, t7, t9 equal. CARRIED: 4 of 4 pairs per cog, 8 of 8 per build, no pair zero or other.
- Every pair is X and Y.
- PRINT-ONLY (not pre-registered): B1 - B0, the first SINC1 zero burst's gain (A:174..189): -19 (X) where the previous trial in that cog ended in a SINC1 256-clock burst (t2..t5), -4,864 where it ended in a SINC2 256-clock burst (t6..t9). -19 = C; -4,864 = 256 C = the first stage J the previous trial's SINC2 burst left. The one-term gain is what EF-070's model says a SINC1 zero burst adds when J = C. Consistent with the first stage J also surviving COGSTOP/COGINIT, in both cogs and in the debug cog. Not a pre-registered reading: kept as an observation, see finding candidates.

### 2.5 GETXACC classes (A:191-197, B:191-197)
A reading, per class, per trial (non-debug cog: three trials per build; the debug cog's three trials print the same lines).
Class block, e.g. imm->pins (A:54, t4): `-3,135 -6,105` (B) then G1, G2, G2L, G3 each `-3,135 -6,105`, XMID 0, XEND 1. Per class B is non-zero and decreases by 152 = 8 C per class (-3,135, -3,287, -3,439, -3,591, -3,743, -3,895, -4,047, the preamble's 8-term charge burst), and G1 = G2 = G2L = G3 = B for every class, X and Y, in all six plain trials of each build (the 42-of-42 `grep -c` in 2.3). XMID 0 means the command was still running at G2L (about 100 clocks in) and XEND 1 that it had finished after the 4,000-clock wait, so each class command ran its $400 count; G2 is the read in the instruction after XINIT. So per class: UNCHANGED, not CLEARED BY THE COMMAND (G2 would read 0), not CLEARED BY A READ IN THE CLASS (G2L would be 0), not CLEARED BY THE COMMAND'S END (G3 would be 0). Printed verdicts agree; the `$4000` control reads UNCHANGED (A:191, B:191) as EF-069.
Caveat that bounds the claim: "command ran as constructed" is evidenced by the XFI flags only. The rig does not observe a pin, a DAC or a hub write by the streamer (all enables are cleared at run time), so it shows that a command with that mode word and count ran its duration and that GETXACC around it cleared nothing, not that the class's data path did what its name says.

### 2.6 SINC2 sequences (A:63-64 t4; same in every plain trial of both logs)
SINC2 N64 (A:63): B0s = B = -6,498/-12,654 (J = 0 start, B - B0s = 0). R1 -44,802: d1 = -38,304 = -19 x 64 x 63/2 (-19 x 2,016) = LAG; Y -87,246+12,654 = -74,592 = -37 x 2,016. R1b = R1 (HOLDS). R2 -49,666: d2 = -4,864 = 4 x 64 x -19; R3 -54,530: d3 = -4,864; NOT FLUSHED (Y: -9,472 = 4 x 64 x -37 twice). R4 -55,746: d4 = -1,216 = N C; R5 = R4: d5 = 0; FLUSHES THE FIRST STAGE once. 
SINC2 N65 (A:64): B -55,746; R1 -95,266: d1 = -39,520 = -19 x 65 x 64/2 (-19 x 2,080) LAG; R1b = R1; R2 -100,206 d2 = -4,940 = 4 x 65 x -19; R3 -105,146 d3 = -4,940; R4 -106,381 d4 = -1,235 = 65 C; R5 = R4. Y: d1 -76,960 = -37 x 2,080; d2 = d3 = -9,620; d4 = -2,405. Predictions (A:158-162) equal the derived values.
Reading across the whole sequence: after a SINC2 burst of N clocks the second stage A holds C N(N-1)/2 (the SINC1 one-clock lag, compounded), the first stage holds J = N C; an idle read clears nothing; a SINC2-mode zero-term burst of 4 clocks adds J on every clock (4 N C, repeatably: not delivered, not flushed); the first SINC1-mode zero-term burst after it adds J once (N C) and zeroes it (J := 0, 0 after). All of this is the documented accumulation table (SD:1608-1617: SINC1 `SIN_MUL = ...`, SINC2 `SIN_MUL += ...`, `SIN_ACC += SIN_MUL`) on silicon.

### 2.7 SINC2 read inside a burst (A:65 t4; identical in A t4..t9 and B t4..t9)
run2 block (A:65): run A P = -106,533, RA = -726,693: RA-P = -620,160 = -19 x 256 x 255/2 (the prediction at A:156); Y -1,415,139+207,459 = -1,207,680. 
- Run B dly 30: R1-P = -743,679+731,709 = -11,970 = -19 x 630, 630 = i(i-1)/2 for i = 36; Y -1,448,217+1,424,907 = -23,310 = -37 x 630: same i = 36 both channels. RUL 4, XM 0 (landed). dd = R1-P + R2 - (RA-P) = -11,970 + (-608,190) + 620,160 = 0; Y -23,310 + (-1,184,370) + 1,207,680 = 0. PARTITIONS. R2b = R2 (-608,190): HOLDS.
- Run B dly 94: R1-P = -707,256+613,206 = -94,050 = -19 x 4,950, 4,950 = 100 x 99/2: i = 100; Y -183,150 = -37 x 4,950. RUL 4, XM 0. dd = -94,050 + (-526,110) + 620,160 = 0; Y -183,150 + (-1,024,530) + 1,207,680 = 0. R2b = R2. HOLDS.
- Landing i = dly + 6 in SINC2 (36, 100), against k = dly + 5 terms in SINC1: SINC2's i counts active clocks including the first, which adds J_0 = 0; 35 and 99 non-zero additions. Consistent; same read timing as SINC1.
- 12 of 12 run B readings landed (A:202, B:202: "0 12"), 3 non-debug trials x 2 runs x 2 channels per build. A "first stage also cleared" outcome would have given dd = -C i (N - i) = +150,480 at i = 36 (X; pd-design.md hand trace); dd = 0 excludes it. Measured: a GETXACC inside a running SINC2 burst zeroes the second-stage accumulator and leaves the first stage running.

## 3. RIG FAIL diagnoses

None. No `RIG FAIL`, `NO READING` or `RUN HUNG` line in either log and none of my derivations disagrees with a printed verdict. Controls: BASE 2 x 10 trials; CAL +-64 C; BRK control as expected in both builds; SINC1 run B, `$4000` class and SINC1 sequences held (1 1 1); no XFI or LUT or pin-level misses.

Observations on rig behaviour that are not defects:
- The verdict "SINC2 burst ... J holds N*C" (A:198, B:198) includes the model's J = N C. The measured quantity for J = N C is d4 (first SINC1 zero burst adds N C, A:63-64), not d1; the d1 value itself fixes only the lag. Stands: both measurements agree.
- The `EF-057` verdict compares deltas and flags; the absolute reads (BRK trials, history after a MOVED read) differ, by design.

## 4. Draft EF records

Ids are placeholders. Applicability common to all: Rev C P2, 200 MHz (`_clkfreq 200_000_000` from the 20 MHz crystal), `pnut-ts` v1.55.10 `-d`, debug serial 2,000,000 baud, pin P3 only (driven by the measuring cog; nothing attached), RAM download; builds `test-evidence-trust-pd-goertzel-a.bin` 20,121 bytes SHA-256 `9eaac145fd5a519e6247c862111a559474e54b8207a5dc49f0ffe735c0b2ebc2`, `test-evidence-trust-pd-goertzel-b.bin` 20,121 bytes SHA-256 `bdaacbf65b06f7abc920fcc617c293dc58b5b3d4217f667e027e2a5de92a7769` (`sha256sum` of the files in `tests/`; the size matches the download lines A:14, B:14; the arbiter confirms they match a fresh compile). Run 2026-11-12 by Stephen. Every record is re-derived by this analysis from the raw RAW lines.

### EF-NNN · A debug-enabled measuring cog that executes no `BRK` reads the same Goertzel values as a cog without the debugger: all 518 compared values per build were equal in both cog positions — `CONFIRMED`
*KB:* `architecture/debug_interrupt.yaml` (`streamer_interaction`); `architecture/streamer/overview.yaml` (`debug_interaction`); `language/spin2/debug-commands/debug-strategy-guide.yaml` (`measuring_with_debug_on`); VO-J-077.
*Kind:* characterization; regression (narrows EF-057's mechanism).
*Relation to the documents:* agrees — Silicon Doc (`silicon-doc-text.txt`, cited SD:2397) has a debug-enabled cog take a debug interrupt at each COGINIT and leave only by BRK/COGBRK (SD:2498-2517), and nothing in the served YAML says that interrupt alters a read; `debug_interrupt.yaml:396` and `overview.yaml:186-192` state the EF-057 effect (1,000,000-7,000,000) without a mechanism ("Not documented: the mechanism"). Silent on whether the INIT interrupt itself perturbs a streamer.
*Applicability:* as above.
*Coverage:* two builds, the debugger in cog 2 (build a) or cog 1 (build b), the other measuring cog without; per build 3 plain trials per cog and 2 BRK trials per cog (NOP runs compared); SINC1 and SINC2 Goertzel reads, 7 non-Goertzel classes, CAL, S = `$8000`, C = -19/-37. **not tested:** a debug interrupt inside the measurement (other than the BRK control below); COGBRK; DEBUG()/BRK statements executed in the measuring cog outside the control; `DEBUG_COGS` bits for cogs other than 0, 1, 2; cogs 3-7 as the measuring cog; other serial rates; XCONT loops; a measurement running while cog 0's debug messages are in flight.
*Controls:* BRK control (see next record): debug cog read moved past the burst, XM 1; non-debug cog BRK a 2-clock no-op; SINC1 run B, `$4000` class and SINC1 sequences reproduce EF-069/EF-070 (1 1 1); the non-debug cog's own three trials repeat in every compared cell; CAL +-64 C; BASE 2; LUT 512 of 512; P3 level and XFI at every check.
*Support:* single-run per build (builds a and b, crossover); three repeats of each plain trial per cog inside a build; re-derived by this analysis.
*Verdicts:* execution completed · observation NOT PERTURBED (count 0, A:172, B:172) · conformance not applicable.
*Status:* accepted
*How proven:* `tests/test-evidence-trust-pd-goertzel-a.spin2` and `-b.spin2`; logs `debug_261112-134311.log` (build a) and `debug_261112-134323.log` (build b); 5 `CogN INIT` lines and 2 `CogN  BRK` lines for the debug cog per build (A:30,31,42,43,66,101,136; B:25,26,37,38,49,84,119).
*Result:* `VERDICT EF-057 the debugger in the measuring cog, no BRK: NOT PERTURBED: every compared value of the debug cog equals the other cog's; debug cog 2` (A:172) and `... debug cog 1` (B:172). Same values in the debug and the other cog: class lines e.g. `cls imm-pins -3_135 -6_105 ... 0 1`, seq `SINC2 N64 -6_498 -12_654 -6_498 -12_654 -44_802 -87_246 ...`, run2 `-106_533 -207_459 -726_693 -1_415_139 ...`; per-trial deltas RA-P -4,845/-9,435 (SINC1), -620,160/-1,207,680 (SINC2).

### EF-NNN · A `BRK` executed inside a Goertzel read window in a debug-enabled cog delays the read past the end of the burst (RUL 13,331 / 13,323 clocks) without changing the accumulator; the same `BRK` in a cog without the debugger is a 2-clock no-op — `CONFIRMED`
*KB:* `language/pasm2/brk.yaml`; `architecture/debug_interrupt.yaml`; VO-J-077.
*Kind:* characterization; conformance.
*Relation to the documents:* agrees — `brk.yaml:49` requires debug interrupts enabled; SD:2491 says BRK in a normal program needs the interrupt enabled from a prior debug ISR (the measured non-debug no-op and the measured interrupt in the debug cog both fit); `debug_interrupt.yaml:379`/`:381` "Not documented: a clock count for the debug interrupt branch" — this adds a whole-ISR measurement (message transmission included). Silent on a streamer's state across the ISR.
*Applicability:* as above; debug serial 2,000,000 baud (the ISR contains the message's serial transmission).
*Coverage:* the BRK word of a PASM `debug("BRK")` copied into a 4-clock GETCT-bracketed site, SINC1 256-clock burst, read 30 clocks into the burst; 2 trials per cog per build. **not tested:** other baud rates (the delay is not claimed constant); BRK codes other than the one `debug("BRK")` emits; a BRK before the burst begins; hub-exec; whether the ISR's length depends on the message; other burst lengths.
*Controls:* the same site holding a NOP in the same trial (NOP twin; RUL 4, XM 0, R1-P -665); RA-P -4,845 unread run A in the same trial.
*Support:* single-run per build; 2 BRK trials per cog; crossover.
*Verdicts:* execution completed · observation debug cog: RUL 13,331 (cog 2, A:36,48) and 13,323 (cog 1, B:31,43), XM 1, R1-P = RA-P = -4,845 (Y -9,435), R2 = R1; non-debug cog: RUL 4, XM 0, R1-P = -665 as its NOP twin (A:29,41; B:36,48) · conformance not applicable.
*Status:* accepted
*How proven:* as the previous record; `CONTROL BRK` lines A:163-170 and B:163-170 (readings 1/2/1/2 in A and 2/1/2/1 in B).
*Result:* `CONTROL BRK t, ... 1 1 2` (A:165) `NOP run RUL, BRK run RUL, BRK run XM 4 13_331 1` (A:166); `... 0 1 2` (B:163) `4 13_323 1` (B:164); non-debug: `0 0 1` (A:163) `4 4 0` (A:164). Also print-only, not pre-registered: COGINIT to the worker's first GETCT 42,333 / 42,326 clocks in the debug cog against 707 / 706 without it.

### EF-NNN · A fresh cog's first `GETXACC` returns the last value the previous run in that cog read, in a debug-enabled cog as well as in one without, 8 of 8 pairs per build — `CONFIRMED`
*KB:* `language/pasm2/getxacc.yaml` (`reading_protocol`); `architecture/streamer/dds-goertzel.yaml`; VO-J-077.
*Kind:* characterization.
*Relation to the documents:* silent (the search: `getxacc.yaml`, `dds-goertzel.yaml`, SD GETXACC passages at SD:1285, SD:1604, SD:1608: nothing on state across COGSTOP/COGINIT); extends EF-056 (a fresh cog's first read equalled the previous cog's last read, five times).
*Applicability:* as above.
*Coverage:* per build, 4 pairs per cog (t2..t9 against t0..t7), both channels, last reads from runs ending in a SINC1 or a SINC2 256-clock burst, one fresh COGINIT each. **not tested:** a different cog between runs (the pair is same-cog only), a power-cycle or chip reset between, long idle between runs, cogs 3-7; a run whose last read was 0 (not scored).
*Controls:* the debug cog and the other cog; BRK trials (the debug cog's last read was the whole-burst value -9,196; carried).
*Support:* single-run per build; 4 of 4 pairs per cog, 8 of 8 per build.
*Verdicts:* execution completed · observation CARRIED, both cogs, both builds (A:181,190; B:181,190) · conformance not applicable.
*Status:* accepted
*How proven:* as the first record; `RESIDUE` lines A:173-189 and B:173-189.
*Result:* e.g. `RESIDUE t, first read X, last read of the trial before in this cog X, Y 3 -9_196 -9_196 -17_908` (A:173); `7 -526_110 -526_110 -1_024_530` (A:177); `2 -4_180 -4_180 -8_140` (A:182). Print-only: B1-B0 = -19 (after SINC1-ended runs) and -4,864 = 256 C (after SINC2-ended runs), consistent with the first stage J also surviving (A:174..189) — see the finding candidate; it is not part of the claim.

### EF-NNN · `GETXACC` clears nothing in any of the seven non-Goertzel streamer command classes — read idle, in the instruction after `XINIT`, about 100 clocks in, and after the command — `CONFIRMED`
*KB:* `language/pasm2/getxacc.yaml` (`silicon_errata.clear_only_during_goertzel_burst`, `notes`); `architecture/streamer/dds-goertzel.yaml`; VO-J-078.
*Kind:* conformance; characterization (boundary-map of EF-069).
*Relation to the documents:* contradicts — SD:1604 "captured into holding registers and cleared using the GETXACC instruction ... Subsequent GETXACC instructions will return the same values until a new streamer command executes" and SD:1285 / CSV:289 "clear X and Y"; agrees with EF-069 and with `getxacc.yaml:26`. Extends EF-069 from one non-Goertzel mode (`$4000`) to the seven classes of SD:1316-1391.
*Applicability:* as above.
*Coverage:* one command per class, count `$400`, S = 0, D[27:23] cleared at run time: imm->LUT `$0000_0400`, imm->pins `$4000_0400`, RDFAST->LUT `$7002_0400`, RDFAST->pins `$8000_0400`, RDFAST->RGB `$B006_0400`, pins->DACs/WRFAST `$C000_0400`, ADC->DACs/WRFAST `$F002_0400`; B non-zero per class (-3,135 .. -4,047); reads G1 idle, G2 next instruction, G2L at 100 clocks, G3 after; both channels; 3 trials per build in the cog without the debugger (the debug cog's three trials print the same). **not tested:** other mode words in a class (DAC, pin-output or hub-write enables are cleared by the rig), non-zero S, other counts, whether each class's data path produced its output (not observed: only the XFI-flagged duration), `XCONT`/`XZERO` forms, GETXACC in the same cycle as a command boundary.
*Controls:* `$4000` UNCHANGED as EF-069; XMID 0 and XEND 1 each class, each trial (the command ran its count); B non-zero so a clear would show; SINC1 control held.
*Support:* single-run per build; three repeats per build per cog; two builds; re-derived.
*Verdicts:* execution completed · observation UNCHANGED, 7 of 7 classes (A:191-197, B:191-197): G1 = G2 = G2L = G3 = B, X and Y · conformance violates SD:1604 / CSV:289 for the non-Goertzel classes.
*Status:* accepted
*How proven:* as the first record; `RAW tN cls ...` lines (A:54-60, B:55-61 and the later trials).
*Result:* `cls imm-pins -3_135 -6_105 -3_135 -6_105 -3_135 -6_105 -3_135 -6_105 -3_135 -6_105 0 1`; `cls imm-LUT -3_287 -6_401 x5 0 1`; `cls RDFAST-LUT -3_439 -6_697 ...`; `cls RDFAST-pins -3_591 -6_993`; `cls RDFAST-RGB -3_743 -7_289`; `cls pins-DAC -3_895 -7_585`; `cls ADC-DAC -4_047 -7_881` (each followed by XMID 0 XEND 1).

### EF-NNN · After a SINC2 Goertzel burst of N clocks the second stage holds C N(N-1)/2, an idle read keeps it, and a SINC2-mode zero-term burst adds the first stage N C on every clock; the next SINC1-mode zero burst adds it once and zeroes it — `CONFIRMED`
*KB:* `language/pasm2/getxacc.yaml` (`silicon_errata.last_term_lands_in_next_burst`, `goertzel_usage.sinc2_constraint`, `workaround`); `architecture/streamer/dds-goertzel.yaml`; VO-J-079.
*Kind:* characterization; boundary-map (scopes EF-070's zero-burst workaround to SINC1).
*Relation to the documents:* agrees with the accumulation table, SD:1608-1617 (SINC2 `SIN_MUL += ...`, `SIN_ACC += SIN_MUL`); agrees with EF-072's carry model and resolves its scope note ("in SINC2 the E5 zero-burst workaround does not flush the first stage", untested); contradicts the unscoped "A short zero-term burst (same mode ...) after the burst delivers it: the reading then holds all N terms" if applied to SINC2 (`getxacc.yaml:29`; see finding candidates).
*Applicability:* as above.
*Coverage:* N = 64 and 65; sequence: SINC1 zero burst, SINC1 zero burst, SINC2 burst N, 1,000 clocks, idle read, two SINC2 zero bursts (4 clocks, S[15:12] = 0), two SINC1 zero bursts; P3 low, C = -19 (X), -37 (Y); fixed LUT, NCO `$8000_0000`; 3 trials per build in the cog without the debugger (and identical in the debug cog). **not tested:** other N; P3 high; a non-zero first stage at burst start in this rig (EF-072 covers it in streams); XCONT streams; zero bursts of another length; SINC2 with a non-constant term.
*Controls:* the SINC1 sequences reproduce EF-070 (d1 = (N-1)C, R1b = R1, d2 = C, d3 = d4 = d5 = 0, B = B0s) (`CONTROL ... 1 1 1`); CAL +-64 C.
*Support:* single-run per build; three repeats per build; two builds; re-derived.
*Verdicts:* execution completed · observation LAG (d1 -38,304 / -39,520; Y -74,592 / -76,960), HOLDS (R1b = R1), NOT FLUSHED (d2 = d3 = -4,864 / -4,940, = 4 N C; Y -9,472 / -9,620), SINC1 flush once (d4 = -1,216 / -1,235 = N C, d5 = 0) (A:198-201, B:198-201) · conformance agrees (accumulation table).
*Status:* accepted
*How proven:* as the first record; `seq SINC2 N64` / `seq SINC2 N65` lines (A:63-64, B:64-65 and the later trials).
*Result:* `seq SINC2 N64 -6_498 -12_654 -6_498 -12_654 -44_802 -87_246 -44_802 -87_246 -49_666 -96_718 -54_530 -106_190 -55_746 -108_558 -55_746 -108_558`; `seq SINC2 N65 -55_746 -108_558 -55_746 -108_558 -95_266 -185_518 -95_266 -185_518 -100_206 -195_138 -105_146 -204_758 -106_381 -207_163 -106_381 -207_163`.

### EF-NNN · A `GETXACC` inside a running SINC2 Goertzel burst zeroes the second stage and leaves the first stage running: the read plus the next read equal one unread burst — `CONFIRMED`
*KB:* `language/pasm2/getxacc.yaml` (`silicon_errata.clear_only_during_goertzel_burst`, `sinc2_constraint`); VO-J-079.
*Kind:* characterization; regression (extends EF-069 half B to SINC2).
*Relation to the documents:* agrees with `getxacc.yaml:26` (a read inside a Goertzel burst clears and partitions, shown for SINC1) and supplies the premise of `sinc2_constraint` ("SINC2's first stage is a running integral GETXACC does not clear") by direct measurement; SD:1608 says ACC is read and cleared, silent on the first stage.
*Applicability:* as above.
*Coverage:* SINC2 burst N = 256, reads 36 and 100 active clocks in (dly 30, 94), both channels, 3 trials per build in the cog without the debugger; idle read afterwards. **not tested:** other N or landing points (36 and 100 only; 2..255 allowed), P3 high, the debug cog's SINC2 run B as a verdict (its values are equal), XCONT streams.
*Controls:* unread SINC2 run A in the same trial: RA-P = -620,160 / -1,207,680 (= C N(N-1)/2); SINC1 run B reproduces EF-069 (landing 35 / 99, dd = 0, R2b = R2); a not-landed filter (none dropped: 12 of 12 landed).
*Support:* single-run per build; 3 trials x 2 reads x 2 channels = 12 per build; two builds; re-derived.
*Verdicts:* execution completed · observation PARTITIONS (dd = 0 in 12 of 12 per build, A:203, B:203), idle after a read inside HOLDS (R2b = R2, A:204, B:204) · conformance not applicable (silent).
*Status:* accepted
*How proven:* as the first record; `RAW tN run2` lines (A:65, B:66 and the later trials).
*Result:* `run2 -106_533 -207_459 -726_693 -1_415_139 | -731_709 -1_424_907 -743_679 -1_448_217 4 0 -608_190 -1_184_370 -608_190 -1_184_370 | -613_206 -1_194_138 -707_256 -1_377_288 4 0 -526_110 -1_024_530 -526_110 -1_024_530`: R1-P = -11,970 (i = 36) and -94,050 (i = 100); dd = 0 and 0.

## 5. Finding candidates

(a) Served YAML statements the results contradict or leave unsupported.
1. `deliverables/ai/P2/language/pasm2/getxacc.yaml:29`, `last_term_lands_in_next_burst.effect`: "A short zero-term burst (same mode, input enables S[15:12] clear) after the burst delivers it: the reading then holds all N terms and nothing spills into the next burst." Contradicted for SINC2 by this run: after a SINC2 burst of 64 the reading is C N(N-1)/2 (d1 = -38,304, not N terms), a same-mode (SINC2) 4-clock zero burst adds 4 N C (-4,864) and again -4,864, and only a SINC1-mode zero burst adds N C once. The statement is measured for SINC1 only (EF-070 source line at :31 says SINC1; the helper at :32 is "for SINC1"). Candidate wording fix: say SINC1 for the workaround and add that in SINC2 a same-mode zero burst adds the first stage on every clock, so it is not a delivery. (The `:30` note "SINC2's iteration-count corruption is a separate behaviour" does not cover this.)
2. `getxacc.yaml:82` (`notes`): "an idle read returns and keeps the running total" - agrees, and now covers SINC2 too (idle read after a SINC2 burst held 1,000 clocks later; after a read inside a SINC2 burst). `getxacc.yaml:14-16` capture/clear text agrees with EF-069 and is extended to the seven classes.
3. `deliverables/ai/P2/language/spin2/debug-commands/debug-strategy-guide.yaml:130` and `architecture/streamer/overview.yaml:192`, `pin-capture.yaml:162`, `architecture/debug_interrupt.yaml:396`: "Leaving the default corrupted streamer accumulators by 1,000,000-7,000,000" and the framing at `overview.yaml:186-188` ("compiling with -d puts the debug interrupt ... inside the cog running the streamer") present the live debug interrupt in the measuring cog as the cause. This run does not contradict the 2026-08-14 observation but it does not reproduce it: a debug-enabled measuring cog (its INIT interrupt at COGINIT, nothing else) reads exactly what a cog without the debugger reads; a BRK inside the read does not alter the accumulators either, it moves the read in time. What produced 1,000,000-7,000,000 is not established here. Candidate: a classification decision for the "keep the debugger out of the measuring cog" advice (VO-J-077's question): the rule is justified against a debug interrupt inside a measurement (BRK/DEBUG() in the measuring cog: read moved ~13,3xx clocks past a 256-clock burst at 2 Mbaud), not against debug-enable by itself. Whether to narrow the served wording is the arbiter's call after weighing EF-057's original conditions (not recorded: no test named).
4. `getxacc.yaml:26`/`dds-goertzel.yaml` do not state per class; the seven classes can now be named (`silicon_errata.clear_only_during_goertzel_burst`: add "in each of the seven non-Goertzel classes of the Silicon Doc streamer list" only if the arbiter wants the per-class width served).

(b) Unplanned observation, not pre-registered (for planning to assess): the first-stage accumulator J also carries across COGSTOP/COGINIT. B1 - B0, the gain of the first SINC1 zero burst of a fresh cog, was -19 where the previous run in that cog ended with a SINC1 burst and -4,864 (= 256 C) where it ended with a SINC2 burst, in both cogs, both builds, debug cog included (A:174..189, B:174..189). It would extend EF-056/the EF-070 carry; not an EF candidate until a reading for it is registered.

(c) `engineering/ingestion/external-sources/hardware-verification/EF-INDEX.md` row EF-057 carries "NMW: residue vs debugger perturbation not separated" and row EF-069 "NMW: one non-Goertzel mode": this run separates the first (residue CARRIED in the cog with and without the debugger; perturbation NOT OBSERVED) and closes the second (seven classes).

## 6. Supersession / agreement notes

- **EF-057** (`P2-EMPIRICAL-FINDINGS.md:774`): extends, does not supersede. It agrees that the debug interrupt in the launched cog disturbs timing-dependent reads (the BRK control, a read moved ~13,3xx clocks) and that reading from a cog without the debugger is clean. It does not reproduce, and cannot attribute, the "1,000,000-7,000,000 of pure corruption": with `DEBUG_COGS` enabling the measuring cog but no BRK, nothing differs. A later entry that scopes EF-057's mechanism (debug interrupt inside the measurement vs debug-enable as such) would be consistent with the records above; a superseding entry is only needed if the arbiter wants EF-057's heading ("the debug interrupt corrupts streamer measurements") narrowed; per the ledger rule an accepted entry is changed only by a new one. The residue alternative the EF-INDEX row says was not separated: not the cause of a perturbation here (residue is CARRIED in both cogs; deltas are baseline-subtracted), but the original run's reads were absolute ones; that remains the unreproduced explanation.
- **EF-056** (`:754`): agrees and extends: "a fresh cog's first read equalled the previous cog's last read" holds in 16 of 16 pairs per build, in a debug cog and a non-debug cog, so the cog lifecycle is not what clears the accumulators.
- **EF-069** (`:1033`): agrees; extends the idle/non-Goertzel no-clear from `$4000` to the seven classes, and the read-inside partition from SINC1 to SINC2 (second stage zeroed, first stage not).
- **EF-070** (`:1054`): agrees for SINC1 (reproduced: A:61-62 d1 = (N-1)C, R1b = R1, d2 = C, d3 = d4 = d5 = 0); its zero-burst workaround is shown not to extend to a same-mode SINC2 zero burst.
- **EF-072** (`:1105`): agrees; its untested scope note (SINC2 zero burst does not flush the first stage) is now measured and holds (NOT FLUSHED); its premise that GETXACC does not clear J is now measured directly inside a burst (dd = 0).
- **EF-035** (BASE = 2): agrees (10 of 10 trials per build).
