# Re-run 4 - first read of four rigs (2026-12-15 23:58 to 2026-12-16 00:01)

First reader. Sources at HEAD 1bc2715d. Run summary `bench/run-summary.md` (run 2026-12-15 23:58:28, manifest `manifest-rerun-4.txt`, terminal v1.1.4, `pnut-ts` v1.55.13 `-d`, PropPlug serial P6yh4spg, device log line `Prop_Ver G`, 200 MHz `_clkfreq`, RAM load, no wire listed). Logs in `bench/logs/`. Every number below was re-derived by the scripts in section 6 (`python3 -I`, scratchpad), not copied from a printed verdict line unless a sentence says so.

The operator states the run was the first command after a power-cycle. The logs cannot show it. What they show: before every download a flash image prints `* Hi! from FLASH *` (INIT `$0000_0EC0 $0000_14B0`), then the loader answers `Prop_Ver G`, then the download. So the first program in this run loaded after: power-cycle (stated), the flash image, a loader reset.

Class key: REPRODUCED | REPRODUCED-WITH-DIFFERENT-CONSTANT | CONTRADICTED | VOID | PARTIAL | NEW (no earlier entry).

## 0. Log integrity (script 1)

| Program | Report lines counted | `end of report: N` | END once | `[CUT]` | `.bin` on disk = run-summary | Abort path |
|---|---|---|---|---|---|---|
| pn (`test-evidence-trust-pn-filter-lag-wrap-order`) | 2,159 | 2,159 | yes | 0 | 32,118 = 32,118 | no (1,810 runs, 0 HUNG, all gates 1) |
| vo (`test-vo-j-005r-...-ceiling-and-skew`) | 112 | 112 | yes | 0 | 23,666 = 23,666 | no (`=== GATES: all passed ===`, no RIG FAIL line) |
| BV-11 | 104 | 104 | yes | 0 | 30,819 = 30,819 | no (655 rows, 1,965 engine runs, no RIG FAIL, no ENGINE HANG) |
| BV-12 | 186 | 186 | yes | 0 | 37,415 = 37,415 | no (no RIG FAIL, no ENGINE HANG) |

Counting starts after the `INIT $0000_0FA8 ... jump` line (the loader's INIT lines are outside N, as each header says). Every counted line is a `Cog0` line. SHA-256 of the four `.bin` files on disk: pn `5168d033...cddbd`, vo `613d918d...d07aa9`, BV-11 `03751068...b48c`, BV-12 `217a6801...50e`. I did not rebuild them (NOT CHECKED); the sizes equal the run-summary and the files' mtime (23:58) is the run's build.
Block-read evidence for BV-11 and BV-12 (the fix that made these runs mean something): the pointer register the engine saw equals the buffer address sent (BV-11 `$0000_6D60`, BV-12 `$0000_8700`); hub `$00..$7C` is the same in every DIAG dump of both logs (3 and 5 dumps); `clkfreq $0BEB_C200`, `clkmode $0100_09FB` in every DIAG header; 128 of 128 capture bytes differ from FILL in both. The defect of re-runs 2 and 3 is gone.

## 1. pn - `test-evidence-trust-pn-filter-lag-wrap-order` (32,118 B), log `headless_261215-235830`

Pins P4 SRC, P5 REF (A = rel -1), P6 FX (A = rel -2, `%FFF` under test), P7 NUL, CERT P4-P15, 4-pin capture base P4 (INA side). No pin above P31, none outside P4-P15 (header, PINS line, `CAP4 $E088_0000`). Run 168 s (first RAW 23:58:31, END 00:01:19); header estimate 175 s.

Reference frames (script 2). Lag = (FX edge sample - REF edge sample) x K clocks, from the streamer's own samples, both lanes read in one capture; K = 1 at taps 0..7, 2^(T-7) above. psi = g mod 2^T, g = the GETCT directly after the DRVH/DRVL that moves the source (frame fixed by EF-247: g = WAITCT1 target + 6, in 1,792 of 1,792 construction-P runs, rise and fall; XINIT frame tr - tx - xlead = -6 in all). Model: lag = (N-1)*2^T + ((2^(T-1) - c - psi) mod 2^T) + 2, c = 4.

Integrity of the 1,810 RAW lines: contiguous 0..1809; CAR ok and CW ok in all; done 1, late 0, pad 1, null 0 in all; the printed lag equals (fx - ref) x K recomputed from the raw edge words in all 1,810; every HUBSET word equals `$4000_0000 | f<<7 | L<<5 | T` for its cell label and every FX WRPIN word equals `$6000_0000 | (4+f)<<21`. Runs by kind: AF 19, CTLT 18, NIB 4, CTLP 10, SEL 8, ID 24, LAD 568, LADX 66, T3 96, FT 228, DEF 19, SWEEP 110, LONG 640 = 1,810.

### 1.1 The restored arms

**LADX (EF-225, N = 3 and 5 at taps 5..7, eleven phases).** 66 of 66 cells equal the model at c = 4 on every edge (6 tap/length sets x 11 phases x 4 edges, exact, K = 1). Every lag lies inside its model band; the band is not "filled" (11 phases only: lag 69..96 against band 66..97 at tap 5 N 3, and so on). Rise lag = fall lag, one value per cell, in 66 of 66. e_T = (D + phi) mod 2^T over the LADX cells: 6 (tap 5), 22 (tap 6), 54 (tap 7), one value per tap, the same for N = 3 and 5 as for N = 2 and 8 and the same as EF-225's 6, 22, 54. Rule used (the rig's, header MINOR 1): every edge against the model at the ladder's c = 4, not at a c of its own; the ladder (taps 1..7) held at c = 4 in 796 of 796 runs, so LADX was read, not withheld. File it with that rule; Visit 2 judged "same e for all four lengths", the same fact in another frame, and the e_T values above give that reading too.

**ID (EF-226, tap 0, four lengths).** filt1, filt2, filt3 at 2/3/5/8 flip-flops, 2 runs each: every edge N + 1 (3, 4, 6, 9) in 24 of 24 runs, 96 of 96 edges; same as filt0 at tap 0 (CTLT 15 and CTLP 10 runs: 3, 4, 6, 9, unfiltered 0). HUBSET words decode to filter, length, tap (`$4000_0080/_00A0/_00C0/_00E0`, `$..0100` series, `$..0180` series).

**T3 (EF-226, tap 3, four lengths, eight phases).** 96 of 96 cells (32 per filter): equal to the filt0 LAD tap-3 cell of the same length and target phase edge for edge in 96 of 96, and equal to the model (c = 4) exactly in 96 of 96; lag ranges per N: 10..17, 18..25, 34..41, 58..65 for filt1, filt2 and filt3 alike (the model band, filled over the eight phases).

**AF / DEF (EF-227).** AF cells run first, after CERT only (CERT is a worker with `pinclear`/`wrpin` on P4-P15 and no HUBSET; the only `hubset(` in the source is in `hub_filt`, reached from `set_filters`, which returns at once for the as-found mode, and from `restore_filters` at the end). 19 AF cells: filt0 L0 T0 x2, filt1 L1 T5 x11 phases, filt2 L2 T19 x3, filt3 L3 T22 x3. Against the DEF cells (same cell after HUBSET of the four Table 30 words): lag lists identical in 19 of 19 (largest |AF - DEF| = 0, program tolerance 0 at K = 1 and 2K - 1 above). Independent of DEF: filt0 reads 3 = N + 1 (2 flip-flops, tap 0); filt1 matches the model for 3 flip-flops at tap 5 exactly in 11 of 11 cells (largest |lag - model| 0); filt2 (5 flip-flops, tap 19) and filt3 (8, tap 22) fit within one sample in 3 of 3 each (K = 4,096 and 32,768; the resolution there fixes length and tap to a factor, not the phase). The DEF words equal Table 30 (SD:2794-2847: filt1 `$A5` = `$80 + 1<<5 + 5`, filt2 `$153` = `$100 + 2<<5 + 19`, filt3 `$1F6` = `$180 + 3<<5 + 22`). The printed caveat line is present (`NOT VERIFIABLE BY THIS PROGRAM`).
Validity of "as found": it holds as "as found after this load sequence". The power-cycle is the operator's word (the program cannot see it and prints so); the flash image ran before the load and what it did to the filters is not shown. That is the same separation EF-227 already declines to make (booter / reset / loader).

### 1.2 The arms that repeat re-run C (script 2)

All 1,586 RAW lines of re-run C have a counterpart here (same kind, filter, length, tap, phase, repetition). **1,583 of 1,586 lag lists are identical, psi identical in 1,586 of 1,586.** The three that differ are the CTLT3 control (construction T, tap 3, 5 flip-flops, phase not controlled): 35 on rise and fall in 3 of 3 runs here (re-run C 37, EF-244 35, EF-225 41); all inside S = {34..41}, the gate reads CTLT3 REPRODUCED. Everything else: model with c = 4 exactly equal at taps 1..7 (980 runs, filters 0..3, restored arms included, 0 clocks off) and within one sample at taps 8..22 with the largest |lag - model| at taps 8..22 = 1, 2, 6, 8, 24, 56, 120, 248, 504, 1,016, 2,040, 4,088, 8,184, 16,376, 32,760 (EF-245's list, number for number); e_T at taps 1..7 = 1, 0, 2, 14, 6, 22, 54 (EF-225/244); delta 6 (g - tr) in 1,792 of 1,792, fall frame 6, XINIT frame -6; SRC vs REF same sample on 4,120 of 4,120 edges, direction differs on 0; wrap pair separates as before (tap 8: lags 258 and 512, tap 22: 4,194,304 and 8,388,608). **Agrees with re-run C on every arm.**
Errata: `GETCT` without WC (E3 n/a), `WRFAST #0` waiting (E7 n/a), no SETQ/ALTx/AUGS (E1, E2 n/a), no Goertzel (E4, E5), digital capture (E6). KB entries WRFAST, XINIT, POLLXFI read for the forms used.

### 1.3 Table

| Arm | Re-derived verdict | VOID | Same as printed? |
|---|---|---|---|
| gates CFG CERT CW CTLT NIB CTLP SEL(4) CTLT3 GPH CFIX | all pass (CTLT 15/15, CTLP 10/10, SEL 2/2 each filter lag 3, NIB 4/4, GPH one value 6, CFIX c = 4) | no | yes |
| LADX tap 5, 6, 7 x N = 3, 5 | FITS THE MODEL EXACTLY (11 of 11 cells per set, c = 4), inside band, e_T 6 / 22 / 54 | no | yes (6 of 6 sets) |
| ID filt1, filt2, filt3 | IDENTICAL TO FILT0 AT TAP 0 (N + 1 at 2/3/5/8; 8 of 8 runs per filter) | no | yes |
| T3 filt1, filt2, filt3 | SAME AS FILT0 AT TAP 3 (32 of 32 cells per filter, and = model exactly) | no | yes |
| AF filt0 | AS FOUND = TABLE 30 DEFAULT (2 of 2, lag 3) | no (validity caveat 1.1) | yes |
| AF filt1 | AS FOUND = TABLE 30 DEFAULT (11 of 11, = DEF and = model exactly) | no (caveat) | yes |
| AF filt2 | AS FOUND = TABLE 30 DEFAULT (3 of 3, = DEF; model within K = 4,096) | no (caveat) | yes |
| AF filt3 | AS FOUND = TABLE 30 DEFAULT (3 of 3, = DEF; model within K = 32,768) | no (caveat) | yes |
| BAND taps 1..4 x 4 lengths; taps 5..7 N = 2, 8 | FILLS THE BAND | no | yes |
| LAD taps 1..7 / MODEL taps 1..7 | HOLDS, c = 4 (796 of 796 LAD + FT runs) | no | yes |
| FT filt1..3 taps 1, 2, 4..7 | SAME AS FILT0 (228 of 228) | no | yes |
| SWEEP taps 8, 9, 11..13, 15..18, 20, 21 | FITS THE MODEL (110 of 110) | no | yes |
| LONG taps 10, 14, 19, 22 x filt0..3 | FITS THE MODEL (640 of 640); filt1..3 = filt0 within one sample (480 of 480) | no | yes |
| XINIT FRAME / FALL FRAME / SRC VS REF | -6 in every run / same as rise (6) / same sample on 4,120 of 4,120 edges | no | yes |

### 1.4 EF candidates (claims, one line each, with strength)

- **EF-225 (add):** filt0 at taps 5, 6, 7 with 3 and 5 flip-flops, eleven phases each, lags equal the c = 4 model exactly (66 of 66 cells, 264 edges) with e_T = 6, 22, 54, equal to the 2- and 8-flip-flop values; single run, N = 1 board, INA side base P4, rule = every edge at the ladder's c.
- **EF-226 (add):** filt1, filt2, filt3 at tap 0 delay N + 1 clocks at all four lengths (24 of 24 runs) and at tap 3 equal filt0 cell for cell over four lengths and eight phases (96 of 96) and the model exactly; single run, same applicability.
- **EF-227 (add):** the four filters read as Table 30 defaults (filt0 2 FF tap 0, filt1 3 FF tap 5, filt2 5 FF tap 19, filt3 8 FF tap 22), 19 of 19 cells equal the explicitly set Table 30 cells, filt0 and filt1 also equal the model independently; after the load sequence in section 1; single run; "after a power-cycle" is the operator's statement.
- **EF-244..247:** reproduced a second time on the INA side (1,583 of 1,586 identical, the 3 are the phase-uncontrolled CTLT3 control); c = 4, delta = 6, e_T unchanged.
- **Control datum (EF-225 text):** CTLT3 construction T tap 3 5 FF read 35 here; the values seen are 41 (EF-225), 35 (EF-244), 37 (re-run C) and 35 (here), all in the set 34..41; it is not a constant.

### 1.5 Re-filing lines (draft, restored clauses)

Common applicability: *pn rig re-run, one load, 1,810 runs, 0 hung, pins P4 SRC, P5 REF A = rel -1, P6 FX A = rel -2, P7 low, CERT P4-P15, 4-pin capture base P4, 200 MHz, bench P2 (Prop_Ver G), pnut-ts v1.55.13 -d, `.bin` 32,118 bytes, SHA-256 5168d0331653eff14f78b122844334803714ffda5675d04e26059e44e66cddbd, log headless_261215-235830, 2026-12-15 23:58; the operator states the load was the first command after a power-cycle; the log shows a flash-image banner and a loader reset before the load.*

- **EF-225 (N = 3 and 5 at taps 5..7):** *filt0 at taps 5, 6 and 7 with 3 and 5 flip-flops, at the eleven phases 0, 1, 2, 3, P/4, P/2, 3P/4, P-4..P-1, delays its lane by exactly the model lag (N-1)*2^T + ((2^(T-1) - 4 - psi) mod 2^T) + 2 on every edge (66 of 66 cells), with D = (e_T - phi) mod 2^T, e_T = 6, 22, 54 for T = 5, 6, 7, the same as for 2 and 8 flip-flops, rising and falling alike; judged at c = 4 fixed by taps 1..7 in the same load, not at a c of its own. The eleven phases do not fill the band. Together with the re-run C reading (taps 1..4 all lengths and phases, taps 5..7 at 2 and 8 flip-flops) the "not re-measured" part of EF-225 is closed on the INA side.*
- **EF-226 (tap 0 and tap 3):** *filt1, filt2 and filt3 at tap 0 delay their lane N + 1 clocks on every edge for 2, 3, 5 and 8 flip-flops (3, 4, 6, 9; 2 runs per length per filter, 24 of 24 runs), as filt0 does; at tap 3 each of them equals the filt0 cell of the same length and phase edge for edge, over four lengths and eight phases (96 of 96 cells), and equals the c = 4 model exactly. `%FFF = %1rr` selecting filter r (2 of 2 runs per filter, lag 3) and the HUBSET words (gate CW, 1,810 of 1,810) were re-read in the same load.*
- **EF-227 (as found):** *at the start of this program, before any HUBSET it issues (only CERT ran first), filt0 (2 FF, tap 0), filt1 (3 FF, tap 5), filt2 (5 FF, tap 19) and filt3 (8 FF, tap 22) delayed the captured lane edge for edge as the same filters set explicitly to the Table 30 words did (19 of 19 cells; tolerance 0 at K = 1, 2K - 1 above; every difference 0); filt0 and filt1 also equal the c = 4 model independently. Valid as "as found after power-cycle, flash image, loader reset, RAM load" only; the power-cycle is the operator's statement.*

## 2. vo - `test-vo-j-005r-streamer-capture-ceiling-and-skew` (23,666 B), log `headless_261216-000120`

Pins P16-P31 only (BUS P16 TRANSITION, MON_R P17 A = rel -1, MON_F P18 A = rel -2 with `%FFF = 100`, NULL P19, P20-P31 held low at 15 k; base P16, group `%010`, INA side). Nothing above P31, nothing on P0-P15 (header, PINS line, `CAP_4P $E0A0_0400`). Run about 1.7 s after the load. Reference frame: capture samples at NCO `$8000_0000` = 1 sample per clock for the skew legs (a skew in samples is a skew in clocks); ceiling intervals in samples at 1:N; skew = MON_F edge - MON_R edge of the same bus pin, so it is the filter's delay against an unfiltered lane of the same signal; the control (both unfiltered) is 0.

**Gate O (script 3).** Printed: 2 captures at 1:16 with the sampler delayed 16 clocks per try. Try 0: first MON_R edge at sample 4 low-first and 4 high-first; try 1: 3 low-first, 2 high-first. Re-derived from those indices: try 0 has the edge on a byte boundary (an even sample), so a nibble swap changes nothing and both orders look exact; try 1 has an odd edge, a swap moves it from 3 to 2 and breaks the 4-sample spacing (simulated: intervals 1, 1, 2, 1), so only low-first can be exact. The deciding capture reads: **low nibble first**; the one-sample shift moved the first edge 4 -> 3 as the sampler-delay design predicts (the re-run C failure, 8 of 8 tries both orders exact, is explained by the WYPIN-delay design the rig has dropped). Independent of gate O: in every 4-pin 1:1 skew capture all 10 MON_R edges fall on odd samples (33, 97, ...), i.e. split a byte, and still read exactly 64 apart with 10 edges per lane; a wrong order would show extra edges. Gate A: six static patterns exact, bytes written = need, sample 0 = pattern, in 4P, 8P and 16P (18 of 18); lane N = P(16+N) for the four lanes the patterns drive. PAD 0 of 99 captures; CERT passed.

**C and D (printed arms, re-read).** C: BUS own IN changed 1 time, MON_R changed 40 times in 20 ms: the documented IN rule. D (4-pin 1:1): BUS lane 1 edge, highs 416 = 1,024 - first edge 608; MON_R 10 edges, highs 320 = 5 x 64; MON_F the same; NULL 0. MON_F's first edge is 3 samples after MON_R's (40 vs 37): filt0 as left by pn's restore (Table 30: 2 FF, tap 0) = N + 1 = 3.

**Arm E, ceiling (script 3).** All 15 rungs EXACT 4 of 4 (60 captures; only repetition 0 is printed, the other three are the printed count): 4P 1:16, 1:8, 1:4, 1:2, 1:1 intervals 4, 8, 16, 32, 64 (want 64/N), bytes 512/512, late 0, bad 0, NULL silent; 8P 1,024/1,024; 16P 2,048/2,048. **No ceiling reached in 4-, 8- and 16-pin modes**, one sample per clock. The 4-pin ladder now ran (it was void in re-run C). **8P and 16P agree with re-run C**: all ten rungs identical field for field (bytes, late, edges 255/127/64/32/16 and 256/128/64/32/16, interval, bad, null).

**Arm S, skew (script 3).** Control both unfiltered: rising 0, falling 0, 3 of 3 repetitions. Engagement filt0 5 FF tap 3: rising 41, falling 41, 3 of 3 (ENGAGED, inside 16..63). filt0 at tap 0: 2 FF 3, 3 FF 4, 5 FF 6, 8 FF 9 clocks, rising and falling, 3 of 3 repetitions each, n = 5 + 5 edges per repetition, direction mismatches 0, MON_R intervals not 64: 0, NULL highs 0, late 0. Re-derived from the printed edge words (repetition 0) equal to the printed per-repetition ranges. = **N + 1**. The rig's pre-registered classes were N, N-1 or 0, so it prints OTHER for each (a constant that is neither); the reading is the same as EF-095's. The 41 at tap 3 with 5 flip-flops is inside {34..41} (phase-dependent per EF-225); EF-095 (and the served pages) say 37.

Errata: `WRFAST #0` is the waiting form (E7 n/a; KB WRFAST read, executed from cog RAM as required), `POLLXFI WC` documented form, `GETCT` without WC (E3), no SETQ/ALTx/Goertzel. XINIT zeroes the NCO phase (KB XINIT), which is what the sampler-delay design relies on.

### 2.1 Table

| Arm | Re-derived verdict | VOID | Same as printed? |
|---|---|---|---|
| CERT, CFG, PAD, gates A (4P 8P 16P), O, C, D, E0, S0 | all pass; O decided LOW-first at try 1 | no | yes |
| O 4-pin nibble order | low nibble first (try 1; odd edge); independent check by odd-sample edges in S captures | no | yes |
| E 4P | NO CEILING REACHED (5 of 5 rungs 4 of 4 EXACT) | no | yes |
| E 8P | NO CEILING REACHED (= re-run C, identical) | no | yes |
| E 16P | NO CEILING REACHED (= re-run C, identical) | no | yes |
| S control | 0 / 0 (NO DELAY) | no | yes |
| S engagement (5 FF, tap 3) | ENGAGED, 41 / 41 | no | yes |
| S filt0 tap 0 x 2, 3, 5, 8 FF | skew N + 1 = 3, 4, 6, 9, rise = fall, 3 of 3 reps | no | values yes; printed class OTHER = "neither 0, N nor N - 1", which N + 1 is |

### 2.2 EF candidates

- **EF-095 clause 1 (ceiling), INA side:** 4-, 8- and 16-pin captures of 1,024 samples at NCO 1:16 .. 1:1 on P16-P31 (group `%010`) are exact in 4 of 4 repetitions at every rung; one sample per clock; strength single run, N = 1 board, one stimulus rate set, 4P rung data at repetition 0 printed, count 4 of 4 printed.
- **EF-095 clause 2 (nibble order):** 4-pin samples are packed low nibble first on group `%010` too; strength: decided capture (odd edge) plus 60 odd-sample MON_R edges (6 legs x 10, repetition 0) read at exact 64 spacing in the S captures.
- **EF-095 clause 3 (skew):** filt0 at tap 0 delays its lane N + 1 clocks (3, 4, 6, 9) on rising and falling edges, 3 of 3 repetitions, control 0; engagement 5 FF tap 3 = 41 (inside 34..41); strength single run; a second rig (pn, P4 base) gives the same four values in 25 runs.

### 2.3 Re-filing line, EF-095 (replacement wording, two clauses restored)

*`test-vo-j-005r` re-run on pins P16-P31, base P16, pin group %010 (INA side), one run (log headless_261216-000120, `.bin` 23,666 bytes, SHA-256 613d918dbcf8fbaa66ba48b15e8addd38344d92d035e67739bc5ff7b74d07aa9, 2026-12-16 00:01, pnut-ts v1.55.13 -d, 200 MHz, Prop_Ver G, no wire listed; run after the pn rig of the same session, filters at Table 30 as pn's restore left them). Stimulus P16 TRANSITION, one transition per 64 clocks; MON_R P17 (A = rel -1, unfiltered), MON_F P18 (A = rel -2, filt0), NULL P19, P20-P31 held low. All gates passed. 4-pin samples are packed low nibble first (gate O decided at the second capture, sampler delayed one 1:16 sample). Ceiling: 4-, 8- and 16-pin captures of 1,024 samples at NCO 1:16, 1:8, 1:4, 1:2 and 1:1 were EXACT in 4 of 4 repetitions at every rung (interval = 64/N samples, all bytes written, no LATE, NULL lane silent, 0 of 99 buffer over-runs): no ceiling reached, one sample per clock, in all three modes. Skew: both monitors unfiltered 0 clocks; filt0 at tap 0 with 2, 3, 5 and 8 flip-flops delays its lane 3, 4, 6 and 9 clocks (N + 1), rising and falling alike, 3 of 3 repetitions; engagement leg (5 flip-flops, tap 3) 41 clocks, inside the 34..41 set EF-225 maps (the 37 of the first run is one phase). Replaces the void P32-P47 (group %100) reading; the 32-pin rate stays open.*

## 3. BV-11 - `test-bv-11-async-serial` (30,819 B), log `headless_261216-000123`

Pins P4 (transmitter, or plain output in STEP rows) and P5 (A = rel -1 monitor or receiver) only. Replay of the corrected block read: every pin operand in the engine is the constant `#PIN_TX` (4) or `#PIN_RX` (5) (grep of every DIRx/DRVx/WRPIN/WXPIN/WYPIN/RDPIN/RQPIN/TESTP/PINCLEAR operand); the block supplies no pin number; the capture word is base P4, 2-pin. So nothing on P0-P3, nothing above P31 can be read, and no result is VOID by rule 4. The read is a register-pointer read (SD:3283); the pointer, hub and clock DIAG lines above show it landed. Run 2.6 s CT for all rows.
Stale Q: `SETQ #14` leaves Q = 14 after the read; KB AKPIN says a SETQ separated from the instruction is not documented, the ledger (EF-138, 20 of 20 and 40 of 40 in re-run C) says a separated override is not applied. Spans from P4 upward cannot reach P0-P3. Not read back (NOT CHECKED).
Reference frames: k = the RDPIN's issue offset in clocks from the base WYPIN's issue clock (cog issue frame); f = the start bit's first capture sample (sample 0 = XINIT at T0, one sample per clock); edge0 = the capture sample of a plain DRVH's pad edge issued on the WYPIN's clock; E in issue clocks, no pad time (the RDPIN-issue-to-sample delay Lr and the smart pin's output delay against a plain OUT are not measured).

**Controls (script 4).** K0 yes; K1 yes; K2 yes (pad edge 113 + k for k = 0..7, P4 lane the same, release twin 113); K-STAMP RDPIN stamp - target 6, WYPIN stamp - T_W 8 (TWIN +1), every row and run; all five sweeps: one C change, straddle, C and frame alike, frame at exactly one offset, idle H/H, whole pad alike.

**Arm B.** BASE kClr 85, f 114; TWIN 86 / 115 (step 1 / 1); REL 85 / 114 (0 / 0); edge0 113; stop end sample f + 10 x 8 = 194; cEnd = 194 - 113 = 81; **E = 81 - 85 = -4** -> BUSY-CLEAR-AFTER-STOP-END-ISSUE. + leg POS (9 bits) kClr 93 = BASE + 8 (one more 8-clock data bit); - leg NEG ($AA) kClr 85 = BASE's, f 114 = BASE's. kClr - (f - edge0) = 84 (frame 80). In the cog's issue frame the first RDPIN reading busy clear issues 4 clocks after the issue offset of a DRVH whose edge would end the stop bit. Not a pad time. Against SD:4705 (busy clears after the stop bit) it agrees in sign; against the hint of VO-J-095 (busy clears before the last bit ends) it gives no support, and cannot refute it, because Lr and the output-stage difference are unmeasured. The served "C = 0 means the transmission has completed" is consistent (busy clear comes at or after the stop's end in this frame).

**Arm Z (printed, no verdict).** For BASE ($55) and NEG ($AA), RDPIN Z at every k, identical in every run (printed "alike in every run yes"): Z = `$0000_0055` at k 20, then it changes at k = 21, 29, 37, ..., 85 (every 8 clocks, nine changes). Re-derived: the values equal a 32-bit register rotating right one place per change with the LSB re-entering at bit 31 for eight changes (`$55 -> $8000_002A -> $4000_0015 -> $A000_000A -> $5000_0005 -> $A800_0002 -> $5400_0001 -> $AA00_0000 -> $5500_0000`) and a 1 entering at the ninth (`-> $AA80_0000`; for $AA `-> $D500_0000`): the same model fits both words, 10 of 10 values each. The ninth change first reads at k = 85, the same k at which busy first reads clear (kClr 85) in both words. This is "Z is the shifter", read from run 1; the rig names no class.

**Arm U.** Re-derived from the printed offset counts: U_ARM (w1 $55, w2 $33, w3 $0F) holds w1 then w3 at exactly one offset (w1-w3 1, w1-w2 0, w1-w2-w3 0), start 114 = BASE f, idle before H and after w3's stop H; D2 shown (P4 IN 1 at X+22, busy 1 at X+48, IN 0 at X+52; w1's frame ends 80 - 58 = 22 clocks after w3's WYPIN); + leg U_POS holds w1,w2 at one offset; - leg U_NEG holds w1 alone, no second frame, H after; controls held; every long alike in every run. **REPLACED** (the WYPIN into the full buffer replaced the waiting word). Note: w1 alone matches at two offsets in U_ARM and U_POS (an alternating `$55` frame matches again two bit periods later against the next word's start and first bit; shown for `$55` + `$0F`: bit offsets 0 and 2); the rig reads the pair at one offset, which I accept; the pad lane itself is not in the log (only offset counts), so I re-derived the reading from the counts, not from the samples.

**Arm V.** V_POS (mid RDPIN): mid w1 ($55), end w2 ($33), every long alike in every run: + leg held. V_ARM (quiet RQPIN mid): mid >>24 $55, end >>24 $33 (would read OVERWRITES), but its longs differ between runs (`mid $5500_0000*`, `end $3355_4000*`). V_NEG (one word): mid $554C_D554 = end $554C_D554 in run 1, the longs differ between runs: the - leg (mid and end the same long in every run) **FAILED**; D2 "no". Arm V is **VOID (NO VERDICT)**, as printed. What the raw values show without being a reading: the end Z of both two-word rows holds w2 in bits 31..24 and w1 in bits 23..16 (`$3355_xxxx` in V_ARM and V_POS); the low 24 bits of the receiver's Z vary between runs and rows (V_ARM mid low 24 bits 0, V_POS and V_NEG `$4C_D554`; V_POS end `$3355_5335` where a plain 8-bit shift of its mid would give `$3355_4CD5`). See U-1.

### 3.1 Table

| Arm | Re-derived verdict | VOID | Same as printed? |
|---|---|---|---|
| K0, K1, K2, K-STAMP, K-FRAME, pointer, hub, clkfreq | held | no | yes |
| B VO-J-095 | BUSY-CLEAR-AFTER-STOP-END-ISSUE, E = -4 issue clocks (kClr 85, f 114, edge0 113, twins 1/0) | no | yes |
| B + leg (POS 93 = 85 + 8) / - leg (NEG 85, f 114) | held / held | no | yes |
| Z VO-J-149 (printed) | Z rotates right once per 8 clocks from k 21, LSB re-enters 8 times, a 1 at the ninth; ninth change at k = kClr = 85 (both words); no class | no | yes (no verdict printed) |
| U VO-J-150 | REPLACED (w1, w3 at one offset; D2 shown) | no | yes |
| U + leg / - leg / control | held / held / held | no | yes |
| V VO-J-151 | NO VERDICT (- leg V_NEG failed on runs differing; D2 not shown) | **yes** | yes |

### 3.2 EF candidates

- **VO-J-095 (B):** for an 8-bit word at 8 clocks per bit, RDPIN WC first reads busy clear 85 clocks after the WYPIN's issue (9 bits: 93; $AA: 85); in the cog issue frame that is 4 clocks after the issue offset of an edge ending the stop bit (frame start-to-stop-end 80 clocks, start 1 clock after a plain DRVH's pad edge); single run, 3 fresh-cog runs agree on every long, twins 1/0; **not a pad time**.
- **VO-J-149 (Z):** RDPIN Z on an async transmit pin is the shifter: the written word at first, then rotated right one place every 8 clocks (LSB back in at bit 31) for 8 changes and a 1 in at the ninth, which first reads at the clock busy first reads clear; $55 and $AA, 3 runs alike; strength single run, one bit period, one word length (8 bits).
- **VO-J-150 (U):** a WYPIN into an occupied transmit buffer replaces the waiting word (frames w1, w3 sent, w2 never); single run, D2 shown, + and - legs held, one word set, one bit period.
- **VO-J-151 (V):** no candidate (VOID). The Z contents beyond the newest word are recorded as U-1, not a claim.

## 4. BV-12 - `test-bv-12-adc-internal` (37,415 B), log `headless_261216-000127`

Pins P4, P5, P8, P10 and the span P4-P15 only. Replay of the corrected block reads: five engines read through a register pointer (rig-review round 8 enumerated every pin operand; my grep for numeric-literal pin operands finds only the `#0` value of the `wrpin #0, <register or #DSPAN>` lines, so the pins come from registers and CON constants); `row()` supplies `gPin` = 4 / 10 / 6 / 12 (probe), 4 (Y, F, L, C), 10 (CAP-T), 4 (D), 8 (S), 4 (SP). The log supports it: `cp_addr` = buffer address (BV-12-rerun3's failure value `$0000_0004` is gone); the probe's undriven engine read is 0 on all four pins (the old P0 read starred `1*`); arm SP's Z0/Z1/GIO/VIO read sensibly on all twelve of P4..P15 (a span narrowed by the stale Q = 10 to P4..P14 would have left P15 unconfigured); arms Y, F, L, D, S give structured results, not timeouts. Spans go upward from P4, so P0-P3 and P32+ cannot be reached; nothing is VOID by rule 4. Q = 10 stays after the read (rig-review N1; EF-138); no span widened: arm SP read exactly P4..P15, arm D's P5 timing is independent of P4's. Run about 1.8 s after the load.

Frames: Y periods in CT clocks between WAITSE1 releases (GETCT stamps); F in clocks from DIRH's start to TESTP's start (TESTP reads the pin state of 2 clocks earlier, KB TESTP); L in cog issue frames; D knees in capture samples (frame 0 = sample 64, one sample per clock); S reports in raw accumulator values and computed samples; SP counts of the 13-bit sample at 4,096 clocks, **read against the run's own rails**: Z0 = 0 and Z1 = 8,192 (constant-input conversions, exact on all 12 pins), and the same pin's own GIO and VIO.

**Probe.** P4, P10, P6, P12 each read driven high and low in cog 0 and in a fresh engine; arms Y, CAP-T, F run. (Undriven: cog 0 reads 1 on the floating pad, the engine, which runs after the pad was driven low, reads 0: the pre-charge behaviour of EF-231/EF-241.)

**Arm Y (script 5).** Periods between IN rises 2..7 (five periods, all equal, twins and release twins the same, no timeouts): control raw X only 32; + leg SINC3 Y 320 gives 320; raw: Y 0 -> 512, 32 -> 32, 100 -> 100, 511 -> 511, 512 -> 512, 600 -> 88, 2000 -> 464, 16383 -> 511; SINC2 sampling with WYPIN 100 -> 32 (WYPIN not used at %00). **Every raw value equals Y mod 512, with 0 -> 512** (8 of 8): a 9-bit period count, in agreement with the hint name `sinc_raw_mode_counter_9_bits`. AS-SD (period = Y) holds only for Y = 32, 100, 511, 512; Y = 600, 2000, 16383 read 88, 464, 511. This disagrees with the served rule "WYPIN replaces the period with Y[13:0]" for raw mode above 512 (section 5). SINC3 at 320 agrees with SD:4387's own example.

**CAP-T, F, L.** CAP-T: P10 plain pad 00000011111111111 over f = 2, 4..19: knee 9, monotone, twins equal: held. F (raw X %11_0101, 32 clocks): IN of P4 reads 0 for f = 2..36 (34 reads) and 1 from f = 37 (monotone over 73 reads): **KNEE-AT-F 37**, exact (f = 36 low); + leg f = 2000 high; - leg (SINC2 8,192, AKPIN at 200, TESTP 206) low; IN in reset 0 in every run. L (AKPIN at A = F-16..F+8, IN read at F+14): 1111111111111000000000000: first low at A = 34 = F - 3 -> **CLEARS-BEFORE-KNEE** (an acknowledge issued 3 clocks before the first TESTP that reads IN high still leaves it low; 4 or more clocks earlier leaves IN high); + leg (AKPIN F+12, read F+20) low; - leg (read F+14, then AKPIN F+16) high with twin and release twin; the WRPIN-with-DIR-high sub-sweep reads the same string. The first window ends 37 = 32 (X period) + 5 clocks after DIRH in the TESTP frame.

**Arm D.** CAP-S: C1 knees P4 73, P5 86; C2 P4 86, P5 73: 13 samples each way, twins +1, XFI 1, lane skew 0. APART (P4 WRPIN/WXPIN at 0/2, P5 at 13/15, one DIRH at 24): knees P4 157, P5 157, twin 158/158, release 157/157. TOGETHER (span, B): 157/157, B = 0. SHIFT (P5's instructions 13 clocks after P4's): 137 / 150 = B + 13. **STARTS-AT-DIRH.** In all three rows knee - (frame of the DIRH) = 69 = 64 + 5, the same period + 5 as arm F's 32 + 5 = 37 (two different frames, equal offset: recorded, not a claim). Sub-readings: IN in reset 0 on both pins in all runs; W (WRPIN VIO to P5 at 120 with DIR high, AKPIN P4 at 122): next knees (221, 221, 0) in 3 of 3 runs, i.e. the WRPIN did not move P5's window phase.

**Arm S.** Constant input (A = OUT high), 32 clocks. S3 (SINC3): first reports per run (start 1, start 2, start 3): run 1 `$0E46 $0162_1447 $064F_6FC7`, run 2 `$0506_06F7 $0556_5247 $024E_2B87`, run 3 `$0799_A80F $04E5_BC47 $012C_FCC7`; S2: run 1 `$0688_E873 $0013_E195 $0057_1D55`, run 2 `$0017_969D $0017_9B95 $0066_7C95`, run 3 `$001B_84C9 $001B_5595 $0075_DBD5`. Start 2's first report differs from start 1's in 3 of 3 runs in both modes; start 3 (after 1,000 clocks in reset) also differs from start 1's; start 1's first report itself differs between the three fresh-cog runs. The computed samples from the 5th (S3) / 3rd (S2) report on equal `$8000` = 32^3 and `$0400` = 1,024 in every start (spacing 32 in every start, first rise 42 clocks after the DIRH stamp in all). + leg (A low at start 2) differs from start 1 in every run; - leg held. **FIRST-REPORT-DIFFERS** for both. Observation, not chased: the one small first report (`$0E46`, S3 run 1 start 1) is also the first use of P8's ADC since the power-cycle in this session; every later start read a large value, which is what integrators that DIRL, `WRPIN #0` and a fresh cog do not clear would give; the rig itself lists the cause as not excluded (state carried against window phase).

**Arm SP (scripts 5).** Z0 0..0 and Z1 8,192..8,192 on all twelve pins (12 reads each). Bracket Z0 < GIO < (Z0+Z1)/2 < VIO < Z1 holds at every pin, every read, every run, in each four-pin group. GIO read 1,250..1,569 and VIO 6,724..6,981 across P4-P15, each pin's 12 reads within 0 to 3 counts of each other. In the run's own frame (mean VIO - GIO span 5,394 counts, per pin 5,314..5,478): GIO sits at 17.7% and VIO at 83.6% of the digital rails' span (EF-231, 8-bit scope with the same references: 45/255 = 17.6% and 214/255 = 83.9%: agree within one count of 255; EF-024's GIO 20.5k and VIO 108k of 131,072 = 15.6% and 82.4% lie inside this run's pin-to-pin range 15.3-19.2% and 82.1-85.2%). Pin-to-pin: GIO pin means range 325 counts = 6.0% of the span (sd 89 counts = 1.7%); VIO 255.5 counts = 4.7% (sd 75 = 1.4%). 66 of 132 ordered pin pairs have disjoint GIO ranges and 64 of 132 VIO. Largest gaps: GIO 323 counts (P12 max 1,253 against P9 min 1,576), VIO 254 counts (P4 max 6,725 against P9 min 6,979), as printed. Group structure: the widest within-group range of pin means is 252 (GIO) and 195.5 (VIO), the group means range 104 and 59.5: the pins differ more inside a group than the groups do. FLOAT mean less (GIO+VIO)/2: -3 to +28 counts, at most 0.51% of that pin's own span. **PINS-DIFFER for GIO and for VIO**; N = 1 chip. These are counts of the on-chip references against themselves; no voltage is implied (VO-X-002 stays open).

**Arm C (printed, no verdict).** C = 1 in 0 of 16 reads for RQPIN and for RDPIN in each of SINC2 sampling, SINC2 filtering and SINC3, GIO and VIO (6 rows, no starred value; those rows' Z[31] is 0 in all 16 reads, so "C = Z[31]" counts 16 only because Z[31] = 0). Raw bitstream: C = 1 in 0 reads in run 1 but the row is starred (runs differ), and Z[31] = 1 in 1 (GIO) and 12 (VIO) of 16 reads while C stays 0: C is not the MSB of Z there. Raw rows are single-run observations.

Errata: `WRFAST #0` waiting, `RDFAST #0` after XSTOP waiting (E7 n/a), `GETCT` without WC (E3), SETQ block read with a register pointer and nothing between (E1), no ALTx/AUGS (E2), no Goertzel (E4, E5), %11000 not DAC noise (E6). KB RDPIN/RQPIN/AKPIN/WAITSE1/TESTP/WRFAST/XINIT/POLLXFI read for the forms used.

### 4.1 Table

| Arm | Re-derived verdict | VOID | Same as printed? |
|---|---|---|---|
| probe P4, P10, P6, P12 | driven reads pass in cog 0 and engine; Y, CAP-T, F run | no | yes |
| Y + leg (SINC3 320) / control (raw 32) | 320 / 32, no timeouts, twins alike | no | yes |
| Y raw Y = 32, 100, 511, 512 | AS-SD (period = Y) | no | yes |
| Y raw Y = 600, 2000, 16383 | OTHER: 88, 464, 511 (= Y mod 512) | no | yes (class), mechanism added |
| Y raw Y = 0 (sub-reading), SINC2-sampling WYPIN 100 (sub-reading) | 512 (= 0 -> 512); 32 | no | yes |
| Y summary | NOT-AS-SD-AT 600 2000 16383 | no | yes |
| CAP-T | held, knee 9 | no | yes |
| F | KNEE-AT-F 37, exact | no | yes |
| L | CLEARS-BEFORE-KNEE, A* = F - 3 = 34 | no | yes |
| D | STARTS-AT-DIRH (B = 0, APART KD 0, SHIFT KD 13) | no | yes |
| S3 | FIRST-REPORT-DIFFERS (3 of 3 runs); samples `$8000` | no | yes |
| S2 | FIRST-REPORT-DIFFERS (3 of 3 runs); samples `$0400` | no | yes |
| SP GIO | PINS-DIFFER (largest gap 323 counts, 6.0% of span) | no | yes |
| SP VIO | PINS-DIFFER (largest gap 254 counts, 4.7% of span) | no | yes |
| C (printed) | C = 0 in all unstarred reads; raw rows run-1 only | no (raw rows unusable beyond run 1) | yes (no verdict) |

### 4.2 EF candidates

- **VO-J-092 (Y):** in raw bitstream mode (X %11_0101) a WYPIN period equals Y mod 512 with Y = 0 and Y = 512 both giving 512 (Y = 600, 2000, 16383 give 88, 464, 511); SINC3 at 320 gives 320; SINC2 sampling ignores WYPIN; strength single run, 8 Y values, 5 equal periods each, twins alike, P4 GIO input.
- **VO-J-155 (F, L):** with X = 32 raw, IN first reads high at f = 37 after DIRH (exact, one clock), and an AKPIN issued 3 clocks before that f (A = 34) already clears the first window's IN while one issued 4 clocks earlier does not; frame = cog issue / TESTP start; single run, twins and release twins agree.
- **VO-J-153 (D):** the period counter starts at DIRH, not at WRPIN or WXPIN: two SINC2-filtering (64) pins set up 13 clocks apart and started by one DIRH end their first windows on the same sample, knee = DIRH + 69 samples, SHIFT control +13; single run, twins +1 / release 0.
- **VO-J-154 (S):** the first report after DIRL then DIRH, and after a fresh cog's start, differs from the previous start's in SINC3 and SINC2-filtering with a constant input in 3 of 3 runs; computed samples are constant ($8000, $0400); strength single run; cause (carried integrator against window phase) not separated.
- **VO-J-152 (SP):** with the pin's own Z0/Z1 (0 / 8,192 on all 12 pins) and its own GIO/VIO as the frame, 12 pins P4-P15 differ in GIO by up to 6.0% and in VIO by up to 4.7% of the VIO - GIO span (disjoint 12-read sets on half the pin pairs), more within a four-pin group than between groups; strength single chip, one run, 12 reads per pin, counts only.
- **VO-J-156 (C):** C reads 0 in 16 of 16 reads of RDPIN and RQPIN for SINC2 sampling, SINC2 filtering and SINC3 at GIO and VIO (constant inputs); raw: not usable (runs differ).

## 5. Disagreements with served claims and with ledger entries

1. **`architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` :21-22 and :62** ("for X[5:4] > %00 a WYPIN after the WXPIN replaces [the period] with the value in Y[13:0]"; `bits_13_0` "arbitrary value in Y[13:0]"): in raw bitstream mode (X[5:4] = %11) the period read Y mod 512 (Y = 0 -> 512; 600 -> 88; 2000 -> 464; 16383 -> 511) at 8 values; the served rule holds only to 512 in that mode. SINC3 at 320 agrees. (VO-J-092 hint, now supported for raw mode.)
2. **`architecture/smart_pins.yaml` :235 and `architecture/streamer/pin-capture.yaml` :186-187** (filt0, 5 flip-flops at tap 3 "lags by 37 clocks"): this run read 35 (pn, construction T, 3 of 3) and 41 (vo engagement, 3 of 3); EF-225 already shows 34..41 by phase, with 37 one phase's value. The served number is not a constant. Same pages' "Not documented: the lag for filt1, filt2 and filt3, for any other tap" is now stale (EF-225, EF-226, EF-244..247 and this run).
3. **`application-notes/p2an001-single-pin-instrumentation-adc.yaml` :100** ("The pin-to-pin spread is unknown"): arm SP measured the on-chip references pin to pin (section 4), as counts of one chip, not volts; the served sentence is about an external-voltage spread (VO-X-002, open), so this is not a contradiction, but the served text should stop saying the spread of the references is unknown.
4. **`architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml` :36-37** ("Not documented: the Z register in this mode"): arm Z printed it (a rotating shifter); not a contradiction, a gap now filled (single run). :44 ("C = 0 means the transmission has completed"): consistent with arm B.
5. **`architecture/streamer/pin-capture.yaml` :172** (scope "base P32, group %100"): the same facts now also hold on base P16, group %010; no conflict.
6. Ledger: nothing contradicts. EF-095 and EF-225/226/227/244..247 reproduce (section 1, 2); EF-024's references fall inside arm SP's pin-to-pin range; EF-231's 8-bit GIO/VIO fractions match arm SP's 13-bit fractions within one count of 255.

## 6. Findings recorded, not chased (unexplained)

- **U-1 (BV-11 arm V).** The receiver's Z holds the newest word in bits 31..24; bits 23..0 carry earlier content that differs between runs and rows: V_ARM mid `$5500_0000*` and end `$3355_4000*`, V_POS mid `$554C_D554` and end `$3355_5335` (not the `$3355_4CD5` a plain 8-bit shift of the mid would give), V_NEG `$554C_D554*`. The whole-long agreement rule voids the arm because of these bits. Cause not established (shifter state left by an earlier row, or a phantom frame). Cost: arm V has no verdict; a rig that compares only Z >> 24 would have read V_ARM as OVERWRITES-by-top-byte, V_POS and V_NEG with legs.
- **U-2 (flash image).** `* Hi! from FLASH *` appears before every download in all five logs of this run; what that flash image does to the global filters (or any pin) is not in the repo. It bounds the AF reading (section 1.1).
- **U-3 (BV-12 arm S).** The first report of start 1 changes between fresh-cog runs, and the only small value is the first use of P8 since the power-cycle. Consistent with integrators not cleared by DIRL, `WRPIN #0` or a new cog, not separated from window phase.
- **U-4 (BV-12 probe).** An undriven pad reads 1 in cog 0 before any drive and 0 in the fresh engine after cog 0 drove it low: pre-charge retention (EF-231, EF-241), not examined.
- **U-5 (headers).** The version strings of pn and vo now read v1.55.13, as built; no discrepancy found. The pn header's DEBUG-data byte count (rig-review NIT 2) was not re-read.
- **U-6 (arm D and F).** Both first windows end at period + 5 clocks after DIRH (37 for 32; 69 for 64) in two different frames (TESTP issue frame; capture-sample frame). Not tested at another period.

## 7. Commands that re-run my scripts

All in `/tmp/claude-1000/s/525132025012/scratchpad/` (scratch, not in the repo). `LOGS` = `/workspaces/P2-Knowledge-Base/engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs`.
```
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/r4_1_integrity.py $LOGS   # section 0
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/r4_2_pn.py        $LOGS   # section 1 (also reads re-run C's pn log)
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/r4_3_vo.py        $LOGS   # section 2 (also reads re-run C's vo log)
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/r4_4_bv11.py      $LOGS   # section 3
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/r4_5_bv12.py      $LOGS   # section 4
```
(`r4_common.py` in the same folder is imported by all of them.)

## NOT CHECKED

- I did not rebuild the four programs (sizes and mtimes equal the run-summary; HEAD sources are committed before the run, so the check is by size, not by byte).
- No power-cycle evidence: the first-command-after-power-cycle statement is the operator's.
- vo and BV-11 print only repetition 0 raw values (vo ladder rungs, BV-11 U/V pad offsets are counts, not pad lanes); the other repetitions are the printed 4-of-4 and "alike in every run" counts. I re-derived readings from the counts.
- BV-11 and BV-12 stale Q (14 and 10): no pin outside P4/P5 (BV-11) or P4-P15 (BV-12) was read back; the EF-138 rule says a separated SETQ is not applied.
- The five engines of BV-12 and the BV-11 engine were not replayed instruction by instruction here; I rely on the pointer, hub and clock lines, the immediate-operand grep, and the structure of the results.
- The Silicon Doc lines cited by the rigs (SD:4684-4738, :4387) I read for the async modes and SD:4387; the others (SD:4264, :4394 and the like) I did not re-read.
- Whether a second reader agrees: this is the first read only.
