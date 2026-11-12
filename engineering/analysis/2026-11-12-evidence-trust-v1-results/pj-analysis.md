# P-J analysis: SETQ spans (F02, VO-J-058) and SETQ block limits and timing (F14, VO-J-066)

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2`
Log: `.../campaigns/2026-11-evidence-trust/tests/logs/debug_261112-134418.log` (1342 lines; run 2026-11-12 13:44:19, Stephen). Line numbers below are log lines.
Build: `.bin` 26,897 bytes (the log's download line 14 says 26897 bytes, Modified 2026-11-11T21:20:16.704Z; the file's mtime is 2026-11-11 14:20:16.704 -0700 = the same instant; the source is 7 s older than the .bin). SHA-256 `05ef59aa763cf60a94dd9cf73bfc9ff01b098bef397368809918fdb814b3f02a` (sha256sum of the .bin in tests/; I did not recompile — the dispatch states it matches a fresh compile).
Design: `engineering/analysis/2026-11-10-evidence-trust-v1-rig-design/pj-design.md`; run-sheet-notes.md P-J section (EF-034 check non-gating; the PM text speaks of register forms, the rig tests immediate forms).

## 0. Headline findings of this analysis

1. **There is no RIG FAIL in this log.** The raw-triage "1 RIG FAIL line" is the legend line 21 (`... 10 RIG FAIL, 11 EF-108 gate ...`, the class table). `grep -a -n "RIG FAIL"` returns only line 21; `CONTROL FAILED`, `RULER`, `NO READING`, `HUNG` return nothing (the `HUNG`/`OTHER`/`NO READING` hits are the legend and the SUMMARY column names `[... OTHER NOREADING]`, and the PHASE legend `5 OTHER`). Every gate (probe, S0, NOSQ/FIELD, EF-108, EF-067, x = 511 controls, FIFO RDLONG control, rulers) passed. Nothing is gated.
2. **F02 reads one way, everywhere: NOT TAKEN.** A `SETQ #3` that is not the instruction immediately before the span instruction is not applied: separated by 1, 2 or 4 executed `ADD`s, by an `IF_C_AND_Z` cancelled `ADD`, or by a `SKIP`-skipped `ADD`, all 44 span instructions (immediate operand) cover one pin/bit. Reading A (PM "immediately precedes") holds for the immediate form; reading B (SD:1181-1187 "persists" taken to mean the span uses the persisting Q) is refuted for these 44. The Q register itself does keep 3 (MUXQ reads `$0000_0003` after every layout), so "persists" is true of the register, not of a pending override.
3. **F14:** block counts above 511 wrap (x = 512, 600; three ops); a SETQ2 block starting at LUT `$1FC` wraps to `$000`; ALTD with D = `$204` addresses LUT `$004`; the FIFO delays a 64-long block write as well as a read; block rate is 1 clock per long with a per-cell constant that depends only on (slice - phase) mod 8; EF-034's "setq8 = 2 clk/long" is not a rate (t of an 8-long block is 18..25 clocks, 1 clk/long).
4. **Unexplained / not interpretable by the rig (section 5):** the eight hub longs at `[$1F8..$1FF]` after a `SETQ #511 WRLONG` from cog `$000` were written (not left at the sentinel) with values the rig does not identify.

## 1. Summary table (question -> verdict -> status)

| Question | Verdict (hand-derived, = printed) | Status |
|---|---|---|
| F02 gate: probe RDLUT sets Q = 2 (45 instr x 3 repeats) | Q = 2, c_n = 0, every repeat (45 PROBE lines) | control passed |
| F02 gate: S0 adjacent SETQ reads TAKEN (45) | class 1 mask `$F` (`$F0` BITx) | control passed |
| F02 gate: NOSQ NOT TAKEN + FIELD TAKEN (44; RDLONG NOSQ only) | mode NORMAL, 45 of 45 | control passed |
| F02 gate: EF-108 on RDLONG (CANC, SKIP = 1 long) | reproduced (lines 41-48) | control passed |
| VO-J-058 S1 (1 ADD between), 44 spans | NOT TAKEN 44/44 (RDLONG 1/1) | accepted |
| VO-J-058 S2 (2 ADDs between), 44 spans | NOT TAKEN 44/44 (RDLONG 1/1) | accepted |
| VO-J-058 S4 (4 ADDs between), 44 spans | NOT TAKEN 44/44 (RDLONG 1/1) | accepted |
| VO-J-058 CANC (cancelled instr between), 44 spans | NOT TAKEN 44/44 | accepted |
| VO-J-058 SKIP (skipped instr between), 44 spans | NOT TAKEN 44/44 | accepted |
| VO-J-058 side result: Q after the span (MUXQ) | 3 after S0/S1/S2/S4/CANC/SKIP, 2 after NOSQ/FIELD; span does not change Q | accepted (printed, not a verdict) |
| VO-J-058 side result: RDLUT-set Q (=2) with no SETQ is not applied by a span (NOSQ = NOT TAKEN) | Reading "Q-ALWAYS/STALE" refuted | accepted |
| VO-J-066 count x = 511 control, ops 0/1/2 | FULL (512 longs) | control passed |
| VO-J-066 count x = 512, 600; SETQ2 RDLONG (LUT) | WRAP (x+1 longs, address wraps at 512) | accepted |
| VO-J-066 count x = 512, 600; SETQ2 WRLONG (LUT -> hub) | WRAP | accepted |
| VO-J-066 count x = 512, 600; SETQ WRLONG (cog -> hub) | WRAP | accepted |
| VO-J-066 cog `$1F8..$1FF` via SETQ+WRLONG (SD:3276) | eight hub longs written; values not identified | observed, **unexplained** (no rig verdict) |
| VO-J-066 SETQ2 #7 first `$100` control, read and write | FULL | control passed |
| VO-J-066 SETQ2 #7 first `$1FC`, read | WRAP (`$1FC..$1FF` then `$000..$003`) | accepted |
| VO-J-066 SETQ2 #7 first `$1FC`, write | WRAP | accepted |
| EF-067 control (plain +16; ALTD +4; block at `$040`) | FULL both | control passed |
| VO-J-066 ALTD D = `$204` | TRUNC9 (LUT `$004..$007`) | accepted |
| VO-J-066 FIFO control: SETQ RDLONG 64 delayed (SD:3257) | DELAYED, all 8 phases | control passed |
| VO-J-066 FIFO: SETQ WRLONG 64 | DELAYED | accepted |
| VO-J-066 FIFO: SETQ2 WRLONG 64 | DELAYED | accepted |
| VO-J-066 rate, ops 0-3: t(64)-t(16) = 48 r | r = 1 (one long per clock) for all four, all 64 (a,p) | accepted |
| VO-J-066 3..10 timing, ops 0-3 | LINEAR, 1 clk/long, c range 10..17 / 4..11 / 10..17 / 5..12 | accepted |
| VO-J-066 phase dependence, ops 0-3, all 11 N | class 1 = (a - p) mod 8 only (44 of 44 lines) | accepted |
| EF-034 check (non-gating) | CONSISTENT: t = 18..25, 48 of 64 cells inside 16..23; **rate is 1, not 2** | accepted as stated |
| F14 rulers (GETCT pair 2, 8 NOPs 16) | held in every run (line 1336) | control passed |
| NO READING cells | 0 | -- |
| RIG FAIL | 0 (legend line 21 only) | -- |

## 2. Per-question hand-trace

### 2.1 How the F02 verdicts were re-derived

The rig's class comes from the union/intersection masks over 32 trials in each of 3 fresh-cog repeats. I re-derived from the printed raw fields, not from a VERDICT/SUMMARY line.

**By script over the raw fields (grep counts on the log; every command is one `grep -a -c -E` over the log).** For each layout the CASE line carries `class C mask M` and, per repeat, `[class mask c_n Q-after]`. I counted lines whose class, mask and all three repeat tuples equal the expected tuple, so "the 3 repeats agree", "c_n = the layout's ADD count" (the premise) and "Q after" are all checked at once:

| Layout | Expected tuple per repeat `[class mask c_n Q-after]` | Lines matching (non-BITx + BITx) | Expected |
|---|---|---|---|
| CASE total | -- | 359 | 45 x 8 - 1 (RDLONG has no FIELD) |
| NOSQ | `2 $..01 0 2` (BITx mask `$..10`) | 37 + 8 | 45 |
| FIELD | `1 $..0F 0 2` (BITx `$F0`) | 36 + 8 | 44 |
| S0 | `1 $..0F 0 3` (BITx `$F0`) | 37 + 8 | 45 |
| S1 | `2 $..01 1 3` (BITx `$10`) | 37 + 8 | 45 |
| S2 | `2 $..01 2 3` | 37 + 8 | 45 |
| S4 | `2 $..01 4 3` | 37 + 8 | 45 |
| CANC + SKIP | `2 $..01 0 3` | 74 + 16 | 90 |
| VERDICT lines `NOT TAKEN: the span covered one; Q after $0000_0003` for S1,S2,S4,CANC,SKIP | -- | 223 | 44 x 5 + 3 (RDLONG S1,S2,S4) |
| VERDICT `CONTROLS: probe Q = 2, S0 TAKEN, NOSQ NOT TAKEN, FIELD TAKEN` | -- | 44 (+ RDLONG's own, line 47) | 45 |

(The BITx mask is `$..10`/`$F0` because BB_BASE = 4: bit k = base + k.) Every count equals the expected one, so there is no case outside the set above: no OTHER, no STALE, no NO READING, no UNSTABLE, no premise failure, in any of the 359 cases. The 297 VERDICT lines decompose as 223 span verdicts + 45 CONTROLS + 1 EF-108 line + 28 F14 verdict lines (9 count + 4 `$1FC` + 3 EF-067/ALTD + 3 FIFO + 9 sweep), which I also counted by hand from the log.

**By hand: the raw before/after of at least one case per family and every unusual one** (the first-trial lines after each CASE line carry `[DIRA OUTA DIRB OUTB reg INA INB] before ... after`):

- RDLONG (family reference): NOSQ lines 26-28: c_n 0, f_r0 changed only (`$0000_0000 $5E5E_5E5E x7`) -> 1 long, `Q-after $2`; S0 lines 29-31: f_r0..f_r3 changed -> mask `$F`, c_n 0; S1/S2/S4 lines 32-40: only f_r0 changed, c_n 1/2/4; CANC 41-43 and SKIP 44-46: only f_r0, c_n 0 (the ADD did not run). Q after = 3 in every SETQ layout.
- DIRL (L variant, all ones) lines 53-68: NOSQ DIRA `$FF -> $FE` (mask 1), FIELD `$FF -> $F0` (mask F), S0 `$F0`, S1 `$FE`, S2 `$FE`, S4 `$FE`, CANC `$FE`, SKIP `$FE`. DIRH lines 76-91: `$00 -> $01` (NOSQ,S1,S2,S4,CANC,SKIP), `$0F` (FIELD, S0).
- OUTNC (NC, C = 0 so writes 1) lines 304-322: OUTA `$0 -> $1` for NOSQ/S1/SKIP, `$F` for FIELD/S0.
- OUTRND (RND, mask from the union): NOSQ first trial OUTA `$0` (no change, the random bit was 0), FIELD `$3`, S0 `$7`, S1 `$0`, SKIP `$1`: the first trial alone shows nothing for S1, the union over 32 trials gives mask 1 (the rig prints mask `$..01`, intersection/first not required for RND). A union reading cannot miss an extra pin except with probability 2^-32 per pin; no run shows bit 1, 2 or 3 in the union for S1/S2/S4/CANC/SKIP.
- FLTC (DIR starts `$FF`, C = 1 so OUT = C = 1) lines 466-483: DIRA `$FF -> $FE`, OUTA `$0 -> $1` (NOSQ, S1, SKIP); FIELD/S0 DIRA `$F0`, OUTA `$F`. OUT agrees with DIR on every layout (the FLT/DRV OUT-must-agree check).
- DRVNZ (DIR low start; Z = 0 so NZ writes 1) lines 719-736: DIRA `$0 -> $1`, OUTA `$1` (NOSQ, S1, SKIP); FIELD/S0 both `$F`.
- BITL (base bit 4, all ones) lines 788-805: reg `$FFFF_FFFF -> $FFFF_FFEF` (bit 4 only: NOSQ, S1, SKIP); FIELD/S0 `$FFFF_FF0F` (bits 4-7).
- BITRND lines 926-943: NOSQ reg stays `$0` in the first trial; FIELD `$80`, S0 `$50`, S1 `$10`; union masks `$10`/`$F0` as printed.
- WRPIN (IN of P32..P39; start INB `$3FFF_FFFF`) lines 972-996: NOSQ/S1/S2/S4/CANC/SKIP INB `-> $3FFF_FFFE` (P32 IN 1 -> 0 only), FIELD and S0 `-> $3FFF_FFF0` (P32..P35).
- WXPIN (Z of P32..P39 by RQPIN, set-up `$5A00_0000+k`) lines 1003-1033: NOSQ/S1/S2/S4/CANC/SKIP after `$C3C3_0000 $5A00_0001 ..`: only P32's Z changed; FIELD/S0: `$C3C3_0000 x4 $5A00_0004 ..`: P32..P35.
- WYPIN lines 1034-1064 and AKPIN lines 1065-1095: INB `$3FFF_FFFF -> $3FFF_FFFE` (NOSQ, S1..SKIP), `-> $3FFF_FFF0` (FIELD, S0). Z unchanged (`$5A00_0000 + k`) as a WYPIN/AKPIN acknowledge should leave it.
- Unusual cases: none. RDLONG has no FIELD case (C_NA, so its CONTROLS line 47 prints Q-after FIELD as `$0000_0000`: cosmetic). RND first-trial no-change cases (OUTRND S1 etc.) are the only lines where the first-trial before/after does not show the mask; the union does.

Verdict of the hand derivation: **agrees with every printed class and mask**; no rig defect in F02.

### 2.2 What F02 reads (per pre-registered reading)

- NOSQ NOT TAKEN with FIELD TAKEN for every one of the 44 span instructions (mode NORMAL, 44 CONTROLS lines): the span ignores a `Q = 2` that is merely sitting in the register (set by RDLUT, probe Q = 2 in every repeat, lines 25, 52, ...); the field form with count 3 gives 4 pins/bits for all nine families.
- S0 TAKEN for every instruction: an adjacent `SETQ #3` gives Q+1 = 4.
- S1, S2, S4, CANC, SKIP NOT TAKEN for every instruction, every C/Z variant, all three repeats, all 32 trials (non-RND: first = union = intersection; RND: union).
- Reading A (PM:2115 "immediately precedes") is the observed behaviour for the immediate forms; reading B (SD persistence used by the span) did not occur at all: no TAKEN-QALWAYS (class 12) and no STALE (class 3) in the log.
- Q register: after S1..SKIP, MUXQ read `$0000_0003`: the register still holds SETQ's 3 after one, two or four executed instructions, after a cancelled instruction and after the span itself. After NOSQ/FIELD it reads 2 (RDLUT's). The span changes neither.
- Source limit stands: PM:2115 / :951 / :1523 speak of a register operand; every case here uses `#PA_BASE`, `#BB_BASE`, `#PS_BASE`. The result is for the immediate form; the register form is not tested.

### 2.3 F14 count limit (lines 1177-1198)

Hand-derived from the RAW fields (`hub`/`LUT` at [0 1 88 89 511 ...] and the not-SENT count; the pattern `$A500_0000|i` in hub, `$B600_0000|j` in LUT):

| Op | x | Raw | Derivation | Class |
|---|---|---|---|---|
| 0 SETQ2 RDLONG (hub -> LUT) | 511 | LUT `[0 1 88 89 511]` = `$A500_0000 $..0001 $..0058 $..0059 $..01FF`, 512 non-SENT (line 1179) | LUT[j] = hub[j], all 512 | FULL (control) |
| 0 | 512 | `$A500_0200 $..0001 $..0058 $..0059 $..01FF`, 512 non-SENT (1181) | LUT[0] = hub[512] (the 513th long wrapped onto LUT[0]); the rest unchanged | WRAP (not STOP: LUT[0] would be hub[0]; not MASK9: only 1 long would move) |
| 0 | 600 | `$A500_0200 $..0201 $..0258 $..0059 $..01FF` (1183) | LUT[0..88] = hub[512..600] (601 longs); LUT[89] = hub[89] | WRAP |
| 1 SETQ2 WRLONG (LUT -> hub) | 511 | hub[0..511] = `$B600_0000..`, hub[512] = SENT, 512 non-SENT (1185) | | FULL |
| 1 | 512 | hub[512] = `$B600_0000` (LUT[0] again), hub[513] = SENT, 513 non-SENT (1187) | 513 longs written, LUT address wrapped | WRAP |
| 1 | 600 | hub[512,513,x] = `$B600_0000 $..0001 $..0058`, hub[601] = SENT, 601 non-SENT (1189) | 601 longs | WRAP |
| 2 SETQ WRLONG (cog -> hub) | 511 | hub[0] = `$F602_11F8` = image long 0, hub[1] = `$FB06_1301` = image long 1, hub[512] = SENT (1191-1193) | | FULL |
| 2 | 512 | hub[512] = `$F602_11F8` (image long 0 again), hub[513] SENT (1195) | cog address wrapped $1FF -> $000 | WRAP |
| 2 | 600 | hub[512..514] = image longs 0, 1, 2 (`$F602_11F8 $FB06_1301 $FC63_F90C`), hub[601] SENT (1197) | | WRAP |

Independent timing check: the printed `clocks` for the three ops are (x+1)+12, (x+1)+8, (x+1)+4 for x = 511, 512, 600 (524/525/613; 520/521/609; 516/517/605), i.e. 1 clock per long with a constant per op, so the extra longs really moved at one per clock (513 and 601 longs, not 512).

Non-SENT counts: op 2 shows 511/512/600 non-SENT for 512/513/601 longs written, one fewer each time, i.e. exactly one of the cog image's longs equals the sentinel `$5E5E_5E5E`. That is inferred (no listing compiled); the FULL/WRAP classifications compare fixed positions and do not depend on it.

$1FC and `$100` (lines 1199-1207): op 3 first `$100`: LUT `[$100..$107]` = `$A500_0000..07`, 8 non-SENT -> FULL. First `$1FC`: LUT `[$1FC..$1FF]` = `$A500_0000..03` and LUT `[0..3]` = `$A500_0004..07`, 8 non-SENT -> WRAP (not STOP: LUT[0..3] would stay SENT). Op 4 first `$100`: hub[0..7] = `$B600_0100..07` -> FULL; first `$1FC`: hub[0..7] = `$B600_01FC..01FF $B600_0000..0003`, hub[8,9] SENT -> WRAP.

EF-067 control and ALTD (lines 1208-1214): op 5 plain `SETQ2 #3 / RDLONG $040,PTRA++`: LUT `[$040..$043]` = `$A500_0000..03`, 4 non-SENT, PTRA delta 16 (EF-067's control). Op 6 with `ALTD` (D = $040): same block at `$040`, delta 4 (EF-067's hazard column: +4). Gate held. Op 7 `ALTD k_ix` with k_ix = `$204`: LUT `[0..7]` = `$5E5E_5E5E x4  $A500_0000..03`, LUT `[$1FC..$1FF]` SENT, 4 non-SENT -> the 4-long block landed at `$004..$007`, PTRA delta 0 (plain `PTRA` form) -> TRUNC9. ALTD with a register D replaces the D field with D[8:0] (CSV:141), $204 & $1FF = $004.

### 2.4 F14 FIFO (lines 1215-1224)

Raw per FIFO phase f = 0..7: `[idle min, idle max, loaded min, loaded max]`.

- Op 0 (SETQ RDLONG, control; both printed repeats identical, lines 1216-1217): idle `81 81` in every phase (self-calibration holds: min = max); loaded `145 153, 145 153, 145 153, 145 153, 145 153, 129 145, 153 153, 145 153`. Every loaded minimum (129..153) exceeds the idle 81 -> DELAYED in every phase; control passes.
- Op 1 (SETQ WRLONG; lines 1219-1220): idle `75 75` in every phase; loaded `139 147, 139 147, 139 147, 139 147, 139 147, 123 139, 147 147, 139 147` -> DELAYED in every phase.
- Op 3 (SETQ2 WRLONG; lines 1222-1223): numerically identical to op 1 in both repeats -> DELAYED.
- The delay (loaded - idle) is 48..72 clocks for every op; op 1 and op 3 equal op 0 minus 6 in both the idle and the loaded figures.
- The rig runs 2 repeats here (`repeat r from 0 to 1`, line 1282 of the source), not the 3 the file header says for F02; both agree.
- Not controlled: the FIFO-to-op phase within a trial (loaded min <> loaded max in 7 of 8 phases); the figure is a per-phase min/max over 8 CT-aligned trials, so only "delayed in every trial" is established, not a delay formula.

### 2.5 F14 sweep (lines 1225-1335)

Premises per op (lines 1237, 1266, 1293, 1320): every cell filled 1, the two runs equal 1, cells with max <> min 0; clamped cells 0; rulers held (line 1336). Hence all four ops are readable.

Rate (hand): the profile at p = 0 for N = 16 and N = 64 (PHASE lines): op 0: 27 28 29 30 31 32 33 26 and 75 76 77 78 79 80 81 74 (+48 each); op 1: 21..27,20 and 69..75,68 (+48); op 2 = op 0; op 3: 21..28 and 69..76 (+48). Each PHASE class is 1, so each of the 64 (a,p) cells equals the profile entry at (a - p) mod 8, which I confirmed on the printed rows (e.g. op 0 N 16 row a = 0: 27 26 33 32 31 30 29 28 = profile[0, 7, 6, 5, 4, 3, 2, 1]). So t(64) - t(16) = 48 in all 64 cells for every op: r = 1 (SD:3257), not 2.

3..10 (hand): op 0 N = 3 profile 14 15 16 17 18 19 20 13 and N = 10 profile 21 22 ... 27 20: +7 for 7 longs in every cell -> r' = 1; c = t - N has range 10..17 (op 0, op 2), 4..11 (op 1), 5..12 (op 3) -- matches the printed `1 10 17`, `1 4 11`, `1 10 17`, `1 5 12`. N = 1 (profile 12..18,11 -> c 10..17 for op 0) and N = 16, 64 lie on the same line.

Phase: for every op and all 11 N, class 1 = depends only on (a - p) mod 8 (44 PHASE lines, all `... 1 profile`). With k = (a - p) mod 8: op 0 and op 2: c = 10 + ((k + 1) mod 8); op 1: c = 4 + ((k + 1) mod 8); op 3: c = 5 + k. So within one op the spread over (a,p) is 8 clocks (one egg-beater revolution) and ops 0/2 are identical in every cell; ops 1 and 3 are identical except at k = 7 (op 1: 4, op 3: 12).

EF-034 check (line 1253): least t 18 (min cells), greatest t 25 (max cells), 48 cells have both in 16..23. By hand from op 0 N = 8 (profile 19..25, 18): t in 16..23 for k in {7, 0, 1, 2, 3, 4} = 6 of 8 residues x 8 = 48. min = max in every cell (0 unstable), so 48 is also the count by either cell set. EF-034's `setq8 = 2 clk/long` is the integer (t - base)/8 for t in 16..23; this run shows it is not a rate: t = 18..25 for 8 longs (one clock per long plus 10..17).

## 3. RIG FAIL diagnoses

None. The single `RIG FAIL` string in the raw triage is the class legend (log line 21: `legend: class 1 TAKEN, ... 10 RIG FAIL, 11 EF-108 gate, ...`). No verdict is gated: the gates that could gate (RDLONG EF-108, all 44 probes, S0, NOSQ/FIELD, x = 511 for three ops, `$100`, EF-067, FIFO RDLONG control, rulers) all passed, and no NO READING exists.

Rig observations (not RIG FAIL, not outside the pre-registered set):
- O1. SD:3276 arm prints raw values only and has no verdict (source lines 1170-1172); read by hand in section 5.
- O2. `CONTROLS` line for RDLONG prints FIELD Q-after as `$0000_0000` because the RDLONG FIELD case is not run (C_NA, source line 802-805): cosmetic.
- O3. The FIFO arm runs 2 repeats (source line 1282) and the three count/limit arms run `NREPS` = 3 but print raw only for repeat 0; the file header's "3 repeats" is F02's. Suggested wording fix if wanted: the header NO READING list says "the 3 repeats disagreeing" under F02 only; F14 FIFO should say 2 (source line 114 area and 153). No effect on any verdict.
- O4. The "EF-034 CONSISTENT" verdict text is true (48 > 0) but reads like a reproduction of "2 clk/long"; it is a consistency of t with the integer figure only. No fix needed; the EF record below says so.

## 4. Draft EF records

Applicability string used in all: Rev C P2 (one board), 200 MHz (`_clkfreq` 200_000_000 from the 20 MHz crystal), `pnut-ts` v1.55.10 `-d`, `.bin` 26,897 bytes, SHA-256 `05ef59aa763cf60a94dd9cf73bfc9ff01b098bef397368809918fdb814b3f02a`. Bench: bare board, nothing attached; P0-P7 and P32-P47 only. Source: `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2`; log `debug_261112-134418`.

### EF-NNN · A `SETQ` that is not the instruction immediately before a `DIRx`/`OUTx`/`FLTx`/`DRVx`/`BITx`/`WRPIN`/`WXPIN`/`WYPIN`/`AKPIN` with an immediate operand is not applied: after one, two or four executed `ADD`s, after a cancelled instruction and after a `SKIP`-skipped instruction the span covers one pin/bit, while Q still reads 3 afterwards — `CONFIRMED`
*KB:* `language/pasm2/dirl.yaml`, `dirh.yaml`, `dirc.yaml`, `dirnc.yaml`, `dirz.yaml`, `dirnz.yaml`, `dirrnd.yaml`, `dirnot.yaml`, `outl.yaml` ... `outnot.yaml` (8), `fltl.yaml` ... `fltnot.yaml` (8), `drvl.yaml` ... `drvnot.yaml` (8), `bitl.yaml` ... `bitnot.yaml` (8), `wrpin.yaml`, `wxpin.yaml`, `wypin.yaml`, `akpin.yaml` (all under `deliverables/ai/P2/language/pasm2/`, all exist); `language/pasm2/concepts/special_registers.yaml` (q_register span_override, persistence); `language/pasm2/setq.yaml`. VO-J-058.
*Kind:* boundary-map
*Relation to the documents:* agrees with PM:2115 ("unless a SETQ instruction immediately precedes the DIRH / DIRL instruction", and the same sentence in the other families, PM:951, :1503-1579, :2094-2535, :3197-3271), read for the immediate form which the PM sentence does not name ("When Dest is a register"); consistent with CSV:373-404, :240-243, :66-73 ("Prior SETQ overrides D[10:6]", which does not say how far before). Does not support the reading of SD:1181-1187 ("The value written to the Q register by SETQ/SETQ2 will persist until ...") as "the span uses Q while Q persists": Q persists (MUXQ reads 3) but is not applied. The served pages say "a SETQ separated from X by other instructions is not documented" (e.g. `dirh.yaml:28-29`); this result documents it for the cases below.
*Applicability:* Rev C P2, 200 MHz; `pnut-ts` v1.55.10 -d; `.bin` 26,897 bytes, SHA-256 `05ef59aa763cf60a94dd9cf73bfc9ff01b098bef397368809918fdb814b3f02a`.
*Coverage:* 44 instructions (DIRL DIRH DIRC DIRNC DIRZ DIRNZ DIRRND DIRNOT, the same 8 for OUT, FLT, DRV, the same 8 for BIT, WRPIN, WXPIN, WYPIN, AKPIN), cog execution, immediate operand (`#0` pin base, BITx base bit 4, `#32` smart-pin base), `SETQ #3` (Q = 3), then 1, 2 or 4 `ADD f_n,#1`, or `IF_C_AND_Z ADD` (C and Z never both set), or `SKIP #%10` + SETQ + skipped `ADD`, then the span instruction; every C/Z variant as its set-up; 32 trials x 3 fresh-cog repeats per case. **not tested:** the register operand form; `ALTx`/`AUGS`/`AUGD` between SETQ and the span; `SETQ2` before a span; other intervening instruction kinds (only `ADD`, the cancelled `ADD`, the skipped `ADD`); other Q values; a separation of 3 or more than 4 other than 4; hub execution; span wrap past P31/P63; one board.
*Controls:* probe (RDLUT, MODCZ, MUXQ read, no span): Q = 2, c_n = 0, every repeat (45 PROBE lines, e.g. line 52); S0 (adjacent `SETQ #3`): TAKEN, 4 pins/bits, 45 of 45; NOSQ (Q = 2 from RDLUT, no SETQ): NOT TAKEN, 45 of 45; FIELD (count 3 in the span's own field): TAKEN, 44 of 44; EF-108 on RDLONG: CANC and SKIP read one long (lines 41-48); c_n = 1/2/4/0/0 in S1/S2/S4/CANC/SKIP (all 45, so the intervening instructions ran, or did not run, as laid out).
*Support:* single run; 3 fresh-cog repeats x 32 trials, all agreeing; 359 cases.
*Verdicts:* execution completed; observation NOT TAKEN in S1, S2, S4, CANC and SKIP for 44 of 44 span instructions (RDLONG: EF-NNN-b); conformance agrees with the PM wording as written for immediates; not applicable to SD persistence as an override.
*Status:* accepted
*How proven:* `test-evidence-trust-pj-setq-spans.spin2` F02 arm; slots composed in hub from compiler-assembled words, run from cog `$1D0`; mask read as DIRA/OUTA bits (DIRx/OUTx/FLTx/DRVx), the D register (BITx), IN of P32..P39 (WRPIN/WYPIN/AKPIN, mode-0/long-repository set-up) or Z of P32..P39 by RQPIN (WXPIN); log `debug_261112-134418`.
*Result:* e.g. `CASE DIRL S1 class 2 mask $0000_0001 ... per repeat $0000_0002 $0000_0001 $0000_0001 $0000_0003` (x3) with DIRA `$0000_00FF -> $0000_00FE` (line 59-60); `CASE DIRL S0 class 1 mask $0000_000F`, DIRA `-> $0000_00F0` (57-58); `CASE DIRL FIELD class 1 mask $0000_000F` (55); `CASE BITL S1 class 2 mask $0000_0010`, reg `$FFFF_FFFF -> $FFFF_FFEF` (BITL lines 788-805); `CASE WRPIN S1 ... INB $3FFF_FFFF -> $3FFF_FFFE` and S0 `-> $3FFF_FFF0` (982-983, 979-980); WXPIN S1 Z of P32 `$C3C3_0000`, P33..P39 `$5A00_000k` (1013-1015). All 44 spans: SUMMARY S1/S2/S4/CANC/SKIP `[TAKEN NOTTAKEN TAKEN-QALWAYS OTHER NOREADING] of 44: 0 44 0 0 0` (lines 1097, 1114, 1131, 1148, 1163). Q after the span (MUXQ) `$0000_0003` in S0/S1/S2/S4/CANC/SKIP, `$0000_0002` in NOSQ/FIELD.

### EF-NNN-b · `RDLONG` after a `SETQ #3` separated by one, two or four executed `ADD`s transfers one long, and Q still reads 3 afterwards — `CONFIRMED`
*KB:* `architecture/cog_state.yaml`; `language/pasm2/rdlong.yaml`; `language/pasm2/concepts/setq_block_ops.yaml` (all exist); VO-J-058 (extends EF-108).
*Kind:* boundary-map
*Relation to the documents:* silent for the executed-instruction case (the same search as EF-108: SD:1181-1187 says the SETQ value persists until the listed events, none of which is an executed `ADD`); agrees with EF-108 for CANC and SKIP.
*Applicability:* as EF-NNN above.
*Coverage:* `SETQ #3`, then 1, 2 or 4 `ADD f_n,#1`, then `RDLONG f_r0, f_hp` (hub pattern), plus CANC and SKIP as in EF-108; hub source, cog destination f_r0..f_r7 (SENT `$5E5E_5E5E`), cog execution, 32 trials x 3 repeats. **not tested:** WRLONG/WMLONG; SETQ2; the PTRx forms; registers beyond f_r0..f_r7 for a 4-long block's neighbours; ALTx between; one board.
*Controls:* adjacent `SETQ #3` + RDLONG: 4 registers (f_r0..f_r3 = hub pattern, f_r4..f_r7 SENT; line 31); plain RDLONG after RDLUT, no SETQ: 1 register; c_n = 1/2/4 in S1/S2/S4; EF-108 reproduced (CANC, SKIP: 1 register, lines 41-48).
*Support:* single run; 3 repeats x 32 trials agree.
*Verdicts:* execution completed; observation 1 long in S1, S2, S4, CANC, SKIP; conformance not applicable.
*Status:* accepted
*How proven:* as EF-NNN above, family RDLONG; log `debug_261112-134418` lines 25-51.
*Result:* `CASE RDLONG S1 class 2 mask $0000_0001 ... per repeat $0000_0002 $0000_0001 $0000_0001 $0000_0003` x3, f_r0..f_r7 after `$0000_0000 $5E5E_5E5E x7` (lines 32-34); S2 c_n 2, S4 c_n 4 (35-40); S0 `class 1 mask $0000_000F` (29). Q after every layout with a SETQ: `$0000_0003`. (Extends EF-108's "Q after was not read": it is 3.)

### EF-NNN-c · A block count above 511 does not stop or mask: `SETQ2`/`SETQ` with x = 512 and x = 600 before a LUT read, a LUT write and a cog write move x+1 longs and the LUT/cog address wraps from `$1FF` to `$000` — `CONFIRMED`
*KB:* `language/pasm2/concepts/setq_block_ops.yaml` (lines 39, 49, 184, 207 "Not documented: the maximum count"); `language/pasm2/setq.yaml`; `language/pasm2/setq2.yaml`; `architecture/hub.yaml` (line 131); `architecture/lookup_ram.yaml` (all exist); VO-J-066.
*Kind:* boundary-map
*Relation to the documents:* silent for x > 511 (SD:3261-3281 "x = number of longs, minus 1"; SD:153-154 512 longs); the served pages say the maximum is not documented. Agrees with SD for x = 511 (512 longs).
*Applicability:* as above.
*Coverage:* x = 511, 512, 600 in a register (SETQ2 x, RDLONG 0,hub; SETQ2 x, WRLONG 0,hub; SETQ x, WRLONG 0,hub from cog `$000`); hub pattern 1024 longs `$A500_0000|i`, LUT pattern `$B600_0000|j`, hub destination 1040 sentinel longs. **not tested:** x > 600; cog `RDLONG` (would write `$1F8..` registers); WMLONG; a hub source or destination near the top of hub RAM; a start address other than 0/`$000`; one board.
*Controls:* x = 511 reads FULL for all three ops (512 longs, hub[512] stays SENT / LUT[0..511] = hub[0..511]); GETCT pair = 2 and 8 NOPs = 16 held (line 1336); the whole-LUT dump is by scalar RDLUT/WRLONG, independent of the op.
*Support:* single run, 3 fresh-cog repeats per cell agreeing.
*Verdicts:* execution completed; observation WRAP x2 per op (6 of 6); conformance not applicable.
*Status:* accepted
*How proven:* `test-evidence-trust-pj-setq-spans.spin2` F14 count arm; the destination compared to 4 predictions (FULL, WRAP, STOP, MASK9); log lines 1178-1198.
*Result:* op 0 x 512: LUT `[0 1 88 89 511] = $A500_0200 $A500_0001 $A500_0058 $A500_0059 $A500_01FF`; x 600: `$A500_0200 $A500_0201 $A500_0258 $A500_0059 $A500_01FF` (1181, 1183). Op 1 x 512: hub `[511 512 513] = $B600_01FF $B600_0000 $5E5E_5E5E`, 513 not-SENT (1187); x 600: hub `[512 513 x x+1] = $B600_0000 $B600_0001 $B600_0058 $5E5E_5E5E`, 601 not-SENT (1189). Op 2 x 512: hub `[512 513] = $F602_11F8 $5E5E_5E5E` (image long 0) (1195); x 600: `[512 513 x x+1] = $F602_11F8 $FB06_1301 $FC63_F90C $5E5E_5E5E` (1197). clocks = (x+1) + 12 / 8 / 4 for ops 0 / 1 / 2.

### EF-NNN-d · A `SETQ2 #7` block whose first LUT address is `$1FC` wraps: the read puts hub longs 0..3 at LUT `$1FC..$1FF` and 4..7 at `$000..$003`, and the write takes LUT `$1FC..$1FF` then `$000..$003` — `CONFIRMED`
*KB:* `language/pasm2/concepts/setq_block_ops.yaml` (line 210 "Not documented: whether the first_lut address ... takes any value outside $000 to $1FF"; the end-of-LUT wrap is the part of this entry); `architecture/lookup_ram.yaml`; `language/pasm2/setq2.yaml`. VO-J-066.
*Kind:* boundary-map
*Relation to the documents:* silent (no source states the behaviour of a block that runs past `$1FF`; SD:153-154 gives 512 longs; EF-NNN-c is consistent: the same wrap).
*Applicability:* as above.
*Coverage:* `SETQ2 #7` with `RDLONG $1FC,hub` and `WRLONG $1FC,hub`; control first `$100`. **not tested:** other starts or counts; start addresses reached through a register or `PTRx`; one board.
*Controls:* first `$100` reads FULL for read and write (LUT `$100..$107` = `$A500_0000..07`; hub `[0..7] = $B600_0100..07`).
*Support:* single run, 3 repeats agree.
*Verdicts:* execution completed; observation WRAP read and write; conformance not applicable.
*Status:* accepted
*How proven:* F14 `$1FC` arm; log lines 1199-1207.
*Result:* read: `LUT[$1FC..$1FF] $A500_0000 $A500_0001 $A500_0002 $A500_0003 LUT[0..3] $A500_0004 $A500_0005 $A500_0006 $A500_0007`; write: `hub[0..9] $B600_01FC $B600_01FD $B600_01FE $B600_01FF $B600_0000 $B600_0001 $B600_0002 $B600_0003 $5E5E_5E5E $5E5E_5E5E`.

### EF-NNN-e · `ALTD` with a register holding `$204`, before a `SETQ2 #3` block `RDLONG 0,PTRA`, puts the block at LUT `$004..$007`: the D field is taken as D[8:0] — `CONFIRMED`
*KB:* `language/pasm2/altd.yaml`; `language/pasm2/concepts/setq_block_ops.yaml` (line 210); `language/pasm2/setq.yaml` (silicon_errata ALTx entry). VO-J-066.
*Kind:* characterization
*Relation to the documents:* agrees with CSV:141 ("Alter D field of next instruction to D[8:0]"); EF-067's block-moves-whole result extends to this value.
*Applicability:* as above.
*Coverage:* one value, D register = `$204`, `SETQ2 #3`, `ALTD k_ix`, `RDLONG 0,PTRA` (no ++); **not tested:** other values above `$1FF`; WRLONG; SETQ (cog); a ++ form; one board.
*Controls:* the EF-067 control reproduced: `SETQ2 #3` + `RDLONG $040,PTRA++` moves the block to LUT `$040` with PTRA +16; with `ALTD` (D = `$040`) the block is at `$040` with PTRA +4 (lines 1209-1212).
*Support:* single run, 3 repeats agree.
*Verdicts:* execution completed; observation TRUNC9; conformance satisfies CSV:141.
*Status:* accepted
*How proven:* F14 EF-067/ALTD arm; log lines 1208-1214.
*Result:* `RAW op 7 PTRA delta 0 LUT[0..7] $5E5E_5E5E $5E5E_5E5E $5E5E_5E5E $5E5E_5E5E $A500_0000 $A500_0001 $A500_0002 $A500_0003 LUT[$1FC..$1FF] $5E5E_5E5E x4 not-SENT 4`.

### EF-NNN-f · With the streamer pulling the FIFO (`RDFAST #0` + `RFLONG` at one long per 2 clocks), a 64-long `SETQ RDLONG`, `SETQ WRLONG` and `SETQ2 WRLONG` block takes 48..72 clocks longer than idle, at every FIFO start phase 0..7 — `CONFIRMED`
*KB:* `language/pasm2/concepts/setq_block_ops.yaml` (lines 84, 202 "Not documented: whether a FIFO access to the same RAM slice delays a block write"); `architecture/hub.yaml` (line 129); `language/pasm2/wrlong.yaml`. VO-J-066.
*Kind:* characterization
*Relation to the documents:* agrees with SD:3257 for the block read ("the FIFO gets priority access and the block move must wait"), which the served text limits to RDLONG ("rate and FIFO priority stated for RDLONG"); extends it to block writes, for which the documents are silent.
*Applicability:* as above.
*Coverage:* 64-long block, CT-aligned, 8 trials per phase; FIFO start `hub + 4f`, f = 0..7; streamer `$B001_FFFF` (RFLONG to 32 pins, no DAC), SETXFRQ `$4000_0000`; ops SETQ RDLONG (cog), SETQ WRLONG (cog), SETQ2 WRLONG (LUT); block times as GETCT-to-GETCT minus the GETCT pair. **not tested:** other FIFO rates; other block lengths; SETQ2 RDLONG; WMLONG; the op's phase relative to the FIFO (uncontrolled: loaded min differs from max); a formula for the delay; one board.
*Controls:* idle min = max in all 8 phases for every op (self-calibrated); the SETQ RDLONG block read is DELAYED (SD:3257); GETCT pair 2, 8 NOPs 16 (line 1336).
*Support:* repeated (2 runs per op, identical).
*Verdicts:* execution completed; observation DELAYED x3; conformance not applicable.
*Status:* accepted
*How proven:* F14 FIFO arm; log lines 1215-1224.
*Result:* per phase `[idle min max loaded min max]`: op 0 `81 81 145 153 | 81 81 145 153 | 81 81 145 153 | 81 81 145 153 | 81 81 145 153 | 81 81 129 145 | 81 81 153 153 | 81 81 145 153`; op 1 `75 75 139 147 ... 75 75 123 139 | 75 75 147 147 | 75 75 139 147`; op 3 identical to op 1 (lines 1216, 1219, 1222).

### EF-NNN-g · `SETQ`/`SETQ2` block `RDLONG`/`WRLONG` of N = 1, 3..10, 16 and 64 longs takes N + c clocks (GETCT pair removed, the SETQ included) with c in 10..17 (hub-to-cog and hub-to-LUT read), 4..11 (cog-to-hub write), 5..12 (LUT-to-hub write): one clock per long, c depends only on (first-long slice - CT phase) mod 8 — `CONFIRMED`
*KB:* `language/pasm2/concepts/setq_block_ops.yaml` (lines 65, 84, 202-208); `architecture/hub.yaml` (lines 129, 200-201); `language/pasm2/rdlong.yaml`; `language/pasm2/wrlong.yaml`. VO-J-066. Note on EF-034 below.
*Kind:* characterization
*Relation to the documents:* agrees with SD:3257 ("one long per clock") and the hardware manual cited in `setq_block_ops.yaml:89, :203`; fills "Not documented: ... the clocks a block transfer spends before its first long moves" (`setq_block_ops.yaml:208`). Contradicts a reading of EF-034's `setq8 = 2 clk/long` as a rate (EF-034 is the integer (t - base)/8 of one measurement; see the supersession note).
*Applicability:* as above; one part; the clock is the 200 MHz system clock.
*Coverage:* 4 ops (SETQ RDLONG cog `$180`, SETQ WRLONG cog `$180`, SETQ2 RDLONG LUT, SETQ2 WRLONG LUT), N = 1, 3, 4, 5, 6, 7, 8, 9, 10, 16, 64; first-long slice a = 0..7 (32-byte-aligned hub base + 4a); CT phase p = 0..7 at the GETCT before the op; 4 trials min and max per cell (equal in every cell), two runs per op equal. **not tested:** N above 64; hub addresses other than the aligned base + 4a; the op after other hub traffic; execution from hub; the register-count form's extra cost; other clock frequencies; one board.
*Controls:* GETCT pair = 2 and 8 NOPs = 16 in every run (`F14 rulers held in every run (1 yes) 1`, line 1336); every cell filled, no clamped cell, two runs equal (lines 1237-1238, 1266-1267, 1293-1294, 1320-1321).
*Support:* repeated (2 runs per op, all 704 cells equal).
*Verdicts:* execution completed; observation RATE r = 1 for t(64) - t(16) = 48 in all 64 (a,p) for each op; 3..10 LINEAR r' = 1; phase dependence class 1; conformance satisfies SD:3257.
*Status:* accepted
*How proven:* F14 sweep arm; log lines 1225-1335.
*Result:* `VERDICT F14 SWEEP op 0: RATE ... 1`; `3..10 LINEAR ... r', c min, c max 1 10 17` (op 0, op 2), `1 4 11` (op 1), `1 5 12` (op 3); `PHASE op 0 N 64 dependence ... 1 profile 75 76 77 78 79 80 81 74`; `PHASE op 1 N 64 ... 69 70 71 72 73 74 75 68`; `PHASE op 3 N 64 ... 69 70 71 72 73 74 75 76`. Per op and N the profile at p = 0 (a = 0..7) is `t(a, 0)`; t(a, p) = profile[(a - p) mod 8].

### EF-NNN-h · `SETQ #511` then `WRLONG 0,hub` from cog `$000` writes all 512 hub longs, including the eight whose cog source addresses are `$1F8..$1FF`; the eight hub longs were not left at the sentinel (values `$0000_4CE7 $0008_0000 $0000_0000 $0000_0000 $0000_0000 $0000_0000 $0000_01F8 $4000_0200`), and what they are is not identified — `CONFIRMED`
*KB:* `language/pasm2/concepts/setq_block_ops.yaml` (lines 16-17 and 229-230 "Registers $1F8..$1FF ... cannot be transferred to hub RAM via SETQ+WRLONG/WMLONG"); `architecture/cog_state.yaml`. VO-J-066.
*Kind:* characterization
*Relation to the documents:* SD:3276 ("RAM registers $1F8..$1FF are special-purpose registers which cannot be transferred to hub RAM via SETQ+WRLONG/WMLONG") — this run does not settle it: the transfer wrote eight hub longs for them, so "cannot be transferred" is not "nothing is written". Whether the written values are the registers' contents is not determined (INA/INB would be pin states; the rig printed none for this run). Treat as documents-conflict-or-ambiguity until explained.
*Applicability:* as above.
*Coverage:* one run per repeat of `SETQ #511`, `WRLONG 0,hd` from cog `$000` in the F14 worker; destination 1040 sentinel longs. **not tested:** identity of the written values; MOV-seeded values in `$1F8..$1FF`; WMLONG; a second cog; one board.
*Controls:* x = 511 FULL (hub[0] = image long 0 `$F602_11F8`, hub[1] = image long 1 `$FB06_1301`, hub[512] = SENT); sentinel fill before every run.
*Support:* single run, 3 repeats agree on class FULL (raw printed for repeat 0 only).
*Verdicts:* execution completed; observation eight not-SENT longs at `[$1F8..$1FF]`; conformance not determined.
*Status:* accepted (**propose holding until the values are explained**; see section 5)
*How proven:* F14 count arm op 2 x 511; log lines 1191-1194.
*Result:* `hub[$1F8..$1FF] after SETQ #511 WRLONG from cog $000 ... $0000_4CE7 $0008_0000 $0000_0000 $0000_0000 $0000_0000 $0000_0000 $0000_01F8 $4000_0200 not-SENT count 8`; `hub[511] = $4000_0200`; total not-SENT 511 (one image long equals the sentinel, inferred).

## 5. Finding candidates (served YAML under `deliverables/ai/P2/` a result contradicts, or leaves wrong/unsupported)

None of the served pages is directly contradicted by an observed value, except possibly (3). Candidates, in order of weight:

1. **`language/pasm2/dirh.yaml:28-29` and the same sentence in 43 sibling pages** (`dirl dirc dirnc dirz dirnz dirrnd dirnot`, `outc outnc outnz outnot ...`, `drv*`, `bitc bitnc bitnz bitnot bitl bith bitz`, `wrpin wxpin wypin akpin`; found by `grep -rn "keeps the override"`): "*a prior SETQ overrides Dest[10:6] with the low five bits of the SETQ value; an ALTx between the SETQ and DIRH keeps the override, and a SETQ separated from DIRH by other instructions is not documented.*" The last clause is now documented for executed `ADD`s (1, 2, 4), a cancelled instruction and a skipped instruction (immediate form): **the override is lost**. The ALTx sentence is not measured here (NOT MEASURED), and EF-067 shows ALTD passes a SETQ through to a block RDLONG; the pages therefore state a pass-through for ALTx and now a loss for ordinary instructions, which should be one stated rule. Fix: replace "is not documented" with the measured statement once EF-NNN is accepted.
2. **`language/pasm2/concepts/special_registers.yaml:56-58`** (`span_override` and `persistence`): the persistence list is correct for the Q register (MUXQ reads 3 after the span), but the page does not say the span override is applied only by the instruction immediately following the SETQ. A reader of `persistence` plus `span_override` can infer the span uses Q while Q persists; reading B was refuted.
3. **`language/pasm2/concepts/setq_block_ops.yaml:16-17, :229-230`** (and the `source:` at :230): "Cog registers $1F8..$1FF are special-purpose registers which cannot be transferred to hub RAM via SETQ+WRLONG/WMLONG" / "a save of the full register range does not include them". With SETQ #511 the eight hub positions were written (EF-NNN-h, unexplained values). Not a contradiction of what SD says; a finding that the page's consequence ("does not include them") is not what the hub shows. **Unexplained, record for planning; do not edit until the eight values are identified** (a bench follow-up: pre-seed `$1F8..$1FF`'s neighbours or read PTRA/PTRB/DIRA/DIRB/OUTA/OUTB/INA/INB into a known state and compare).
4. **Gaps now measurable (not contradictions):** `setq_block_ops.yaml:39, :49, :184, :207` "Not documented: the maximum count" (x = 512 and 600 wrap, EF-NNN-c); `:84, :202` and `hub.yaml:129` "Not documented: whether a FIFO access to the same slice delays a block write" (it does, EF-NNN-f); `:208` "Not documented: ... the clocks a block transfer spends before its first long moves" (EF-NNN-g); `:210` "first_lut address outside `$000..$1FF`" (the block past `$1FF` wraps; ALTD `$204` -> `$004`, EF-NNN-d, -e).
5. **No served page cites "2 clk/long" or EF-034 by id** (`grep -rn "setq8\|EF-034\|clk/long" deliverables/ai/P2` returns nothing), so the EF-034 problem below is in the ledger, not in the served text.

## 6. Supersession / agreement notes (ledger EF-001..EF-123)

- **EF-108 (agrees and extends).** Reproduced (RDLONG CANC and SKIP = 1 long, lines 41-48). Extends: (i) one, two or four *executed* instructions between SETQ and RDLONG also leave a single long (EF-NNN-b); (ii) EF-108's limit "The Q register's value after the cancelled instruction was not read" is answered: Q reads 3. No supersession; EF-108's frozen text stands, the extension is a new entry.
- **EF-064 (agrees and extends).** Its DIRx/DRVx field form works as documented; the FIELD control here shows the count-3 field form gives 4 pins/bits for all nine families (OUT, FLT, BIT, WRPIN, WXPIN, WYPIN, AKPIN as well).
- **EF-067 (agrees).** Control reproduced exactly: `SETQ2 #3` + plain `RDLONG ptra++` PTRA +16, with `ALTD` +4, block at `$040` in both (lines 1209-1212).
- **EF-035 (agrees).** GETCT pair = 2 and 8 NOPs = 16 in every run.
- **EF-034 (a line is wrong as a rate).** EF-034: "`setq8` = **2 clk/long**". This run measures a SETQ #7 `RDLONG` (8 longs) at t = 18..25 clocks over the 64 (a,p) cells (line 1253), with the clock cost of an N-long block N + c, c in 10..17: the marginal rate is 1 clk/long (t(64) - t(16) = 48). EF-034's figure is the integer (t - base)/8 of one measurement at an unrecorded phase (its source divides by 8), which is 2 for any t in 16..23: 48 of the 64 cells fall in that range, so the figure is consistent with this run, but "2 clk/long" cannot stand as a rate. Proposed: a new entry (EF-NNN-g) that supersedes EF-034's `setq8` line only (EF-034's `scalar1` = 15, `scalar8` = 16 and `fifo16` = 2 clk/long are outside this run); record in the EF-INDEX row for EF-034 that the `setq8` figure is corrected by EF-NNN-g (§1.5.6). The ledger entry's KB feeds are `architecture/hub.yaml` and `language/pasm2/concepts/setq_block_ops.yaml`; neither serves the "2 clk/long" figure today.
- **EF-111 (agrees).** MUXQ reading a Q set earlier works across the ADDs, the cancelled instruction and the span: every printed Q after reads 2 or 3 as expected, which is also what the probe relies on.
- **EF-105 / rig safety (agrees).** The clean-up worker finished at start and end (no `RIG FAIL: the clean-up worker did not finish`); no pin was left driven.
- **EF-053:** not applicable (no CORDIC use).
