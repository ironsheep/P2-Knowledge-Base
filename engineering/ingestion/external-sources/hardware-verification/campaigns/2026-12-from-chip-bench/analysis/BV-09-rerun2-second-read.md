# BV-09 re-run 2 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-181210.log` (L = log file line), program
`tests/test-bv-09-smart-pin-writes.spin2` at HEAD f47e9e69 (S = program line; `git status` on `tests/` is clean and the
file's last commit, 17:50, is before the run, 18:12). Nothing attached, P8..P11, N = 1 board, Rev C.
Second reader: every verdict re-derived from the raw log lines with the program's own pre-registered classes and
gates (class table S:1448-1467; arm K S:1545-1603; A S:1624-1693; B S:1815-1933; C S:1947-2234; D S:2239-2445;
E S:2450-2790; header S:119-419).

**Order kept.** Written without opening any `CF/analysis/BV-*-rerun2.md` (none existed when I listed the folder), and I
read none of the older `BV-09*.md` analysis files. Script: `/tmp/claude-1000/s/525132025012/scratchpad/r2f/bv09.py` (parses
the log, re-applies the class table and gates, prints every comparison; log integrity from `integrity.py` in the same folder).

**What the log carries.** The streamer capture itself is not printed, only each row's reduced longs (ones, edges, first
rises, falls, counts). A re-derivation therefore starts from those reduced values; the capture-to-long reduction
(S:1057-1143) is read, not re-run.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line (L167) | `--- end of report: 146 lines above ---`, whole, on one line |
| Report lines from the `=== BV-09` title (L21) to the line before L167 | L21..L166 = 146, all `Cog0`, no foreign line between |
| N against count | 146 = 146, matches |
| `[CUT]` | 0; longest report line 301 characters against LINE_MAX |
| End marker | `=== END ===` L168, then the runner's shutdown lines; timestamps monotone, no non-ASCII |
| Binary named | `build/test-bv-09-smart-pin-writes.bin` (L12, L19) |
| `*` marks (runs differ) | 5, all on the E survival "found at the row's start" values (by design: each run finds what the previous run left); none on any gated long |
| Words | L41-42 printed; the program's `words_ok` prints RIG FAIL only on a mismatch, none printed |

LOG TAIL LOST does not apply. VOID: no.

---

## 1. Arm K, capture-first control (gates every arm; single gates C)

L45-52. Re-derived: every lane of k = 0..3 first reads 1 at p0 + k (431..434, all four lanes each), four edges each
(one per lane), p0 = 431, c0 = 431 - 424 = 7, inside -8..16. Single (DRVH of P9 alone): lanes 1 and 3 rise at 431, lanes
0 and 2 stay at 1024 (= CAP_SAMPLES, never rise), edges 2, c0s = 7, p0s - p0 = 0. Both controls reproduced. K held.
The `-- held` is printed and, for the single, the extra gates (`LN_FSU` and `LN_PSU` first = CAP_SAMPLES, S:1600-1602)
agree with the printed lane values.

---

## 2. Arm A, g5-25 (WRPIN with D[0] = 1)

Raw L55-60 (six rows). Classes re-derived by `sig_cls` (128 samples): 64 ones / 63 edges = PERIOD-4 (ones = 64,
edges 63..64); 32 ones / 63 edges = QUARTER-DUTY. All six rows' printed class equals my class from ones and edges.

- Control (second write A): P8 PERIOD-4, P8 pad 0 before the enable, P9 PERIOD-4 in the control, + leg, - leg and both arm rows. Held.
- + leg (second write B, $004E): P8 32 ones / 63 edges = QUARTER-DUTY. Held (a mode written on this path is seen).
- - leg (AKPIN): P8 64/63 = PERIOD-4. Held.
- D2: arm rows `$004F` and `$0041` read P8 pad ones before the enable 0, every run (no `*`). Shown.
- Arm rows: `$004F` PERIOD-4 (64, 63), `$0041` PERIOD-4 (64, 63). Both = A's signature, so MODE-NOT-WRITTEN needs
  `cA == F4 and cO == F4` and D2 (S:1679-1681). **MODE-NOT-WRITTEN reproduced** (L65). Sub-reading (L66): P8 PERIOD-4.

Alternative routes: (1) A stale or wrong capture would show the same class in every row, but the + leg reads a
different class (QUARTER-DUTY) from the same engine, so the capture can change class. (2) D2's "pad 0 before the enable"
reads 0 for a configured NCO pin driving low and would also read 0 for a floating-low pad (nothing attached), so by
itself it does not prove the writes reached a configured pin; the + leg (WRPIN B seen) is what shows a second write on
this path takes effect. (3) The verdict covers the two words run; the header's "not excluded" list stands.

Verdict: **MODE-NOT-WRITTEN**, reproduced. VOID: no.

---

## 3. Arm B, g3-18 (WYPIN / WXPIN to a pin that is off), both variants, with the new BR_TW row

Raw L69-81 (13 rows), L82 (D2), L83-88 (sub-readings), L89-96. Every row's class re-derived from ones and edges
(my script asserts printed class = class from ones, edges for all 13 rows).

| Row | Y variant (prelude PERIOD-16) | X variant (prelude PERIOD-8) |
|---|---|---|
| arm (prelude, #0, write, A, other) | P8 PERIOD-16 (64, 15) | P8 PERIOD-8 (64, 32) |
| + leg (prelude, write) | PERIOD-4 | PERIOD-4 |
| - leg (...then both prelude values) | PERIOD-16 | PERIOD-8 |
| WRPIN A condition | PERIOD-4 | PERIOD-4 |
| off-step condition | PERIOD-16 | PERIOD-8 |
| **trailing-write (BR_TW, new)** | **PERIOD-4** (64, 63) | **PERIOD-4** (64, 63) |

- Control (S:1893): P9 = the prelude's class and P8 pad 0 before the enable in all six rows of each variant including the
  new TW row (`BR_ARM..BR_TW`): Y P9 PERIOD-16 x6, X P9 PERIOD-8 x6, all pads 0. Held.
- D2 row (`R_BD2`): P8 FLAT-1 (128 ones, 0 edges) and own IN ones 128 (S:1881). Shown.
- Gate for WRITE-NOT-IN-FORCE: `bD2 and bWa and bOff and bTw`. bWa (A row PERIOD-4) yes; bOff (off row = prelude class) yes;
  **bTw (TW row PERIOD-4) yes**, both variants. Arm class = prelude's class, not PERIOD-4, so the branch at S:1928 gives
  WRITE-NOT-IN-FORCE for Y and for X. **Both reproduced** (L92, L96).
- What bTw adds, from the raw rows: the TW row differs from the arm row only by the missing WRPIN #0 and keeps the
  write, so the arm row's loss needs the off step; a write followed by WRPIN A and the other parameter's write (no #0) survives.

Alternative routes: (1) Sentinel / stale: the six rows of a variant read three different classes (PERIOD-4, prelude,
prelude) from one engine, so a stale capture cannot give them. (2) The header's residual stands: a value written while the
pin is off cannot be told from one WRPIN A clears; the verdict text claims only "did not survive WRPIN #0, the write and
WRPIN A" and matches. (3) The conditions rows also show the other parameter's write cannot be what restores the prelude
(TW reads PERIOD-4 with it present).

Verdicts: B-Y and B-X **WRITE-NOT-IN-FORCE**, reproduced. VOID: no.

---

## 4. Arm C, g3-25 (acknowledge to IN)

Raw L99-115. All eight sets print D = f - m in G2 G4 G5 G6 TW = 19 19 19 19 20; f 450, m 431 (so D = 450 - 431 = 19,
checked on the G4 row of each set), r (IN rise) 99 / 99 / 103 / 103 / 103 / 355 / 355 / 99, always before m (control needs r < m).

- Steps (twin less row, release twin less row) = 20 - 19 = 1 and 19 - 19 = 0 in every set: `c_res` holds for sets 0..6.
- UNIFORM-LAG needs D equal in sets 0..6 (all 19), all steps 1/0, all G4 rows good (no `*`): yes. D - 24 = -5 (printed -5). **Reproduced** (L112).
- Poll: probes at gaps 2 4 5 6 = 1 0 0 0 in all seven sets, so t4 = t5 = t6 = 0 in each: DOC for 7 of 7 =
  LOW-AT-DOCUMENTED-POLL. **Reproduced** (L113). Gap 2 reads 1 in all seven (HIGH-RIGHT-AFTER, L114: reproduced).
- + leg (repository AKPIN, gap 24): probe 0, f 450 > m 431 and < 1024: held. - leg (RQPIN, gap 4): probe 1, f = 1024 = CAP_SAMPLES (never falls): held.
- Control: K single held (section 1) and the printed `-- held`. The G4 row's m = 431 = p0s in every set. The m values of the
  G2 / G5 / G6 / TW rows are not printed (only D), so for those rows the control is the program's `held`, not a value I can
  recompute; D = 19 on G2/G5/G6 means f - m is the same as on G4 and that is all the print shows.
- Sub-reading set 7 (WRPIN $0003): D = 19, steps 1/0, same as set 0: ACKS-AS-AKPIN (L115) reproduced.

Alternative routes: (1) The frame: f is lane 0's IN fall, m is lane 3's pad rise from a DRVH, so D mixes a flag lane and
a pad lane (header says so); `-5` is that frame's offset, a printed number, not a measured acknowledge latency in its own right.
(2) Uniformity across modes cannot come from a stale value: r differs per mode (99 / 103 / 355) while f and m do not move.
(3) 450 = 448 + 2: the fall sample is at the documented two clocks after the acknowledge's CT1 target in the capture
frame; consistent, not independent.

Verdicts: lag **UNIFORM-LAG (D 19, -5)**; poll **LOW-AT-DOCUMENTED-POLL**; sub-readings as printed. Reproduced. VOID: no.

---

## 5. Arm D, g5-3 (WRPIN of the running mode)

Raw L118-140. Printed "fall less the command's sample" = F0 - (480 + c0) with c0 = 7; a no-fall row prints 1024 - 487 = 537
(control and - leg both print 537: reproduced as "never falls").

| Row | fall | IN high before (of 32) | lanes / pads differ before | pads differ after | P8 edges after | s | probe |
|---|---|---|---|---|---|---|---|
| control NOP | 537 (none) | 32 | 0 / 0 | 0 | 14 | 0 | 1 |
| - leg RQPIN | 537 (none) | 32 | 0 / 0 | 0 | 14 | 0 | 1 |
| + leg WXPIN $C000_0001 | -5 | 32 | 0 / 0 | **247** | 14 | **-17** | 0 |
| + leg twin | -4 | 32 | 0 / 0 | **233** | 14 | **-16** | 0 |
| rows 1, 2, 3: row / twin / release twin | -5 / -4 / -5 | 32 each | 0 / 0 each | 0 each | 14 each | 0 each | 0 |

- Control (S:2385-2391): NOP row in step before and after, edges 14 >= 8; every D row's `d_before` (32 ones, no lane or pad
  difference before): yes for all 13 rows. Held. + leg: pads differ after (247 > 0), edges 14 >= 8: held. - leg: no fall (537), pads equal after, edges 14: held.
- Resolution (`bRes`): + leg twin's s less + leg's = -16 - (-17) = 1, P8 differing in both, s not the 999 sentinel: shown (L137).
- Each arm row: D2 (in step, IN high before, fall at -5 so the write reached the pin and IN fell), twin fall - row fall = -4 - (-5) = 1,
  release twin = row (0), pads equal after (0 differences), edges 14 >= 8 (not STOPPED), resolution shown -> NO-PHASE-CHANGE
  for rows 1, 2 and 3 (L138-140). All three, so **SAME-MODE-WRPIN-NO-RESTART** (L141) reproduced.

Alternative routes: (1) A zero compared by clock time is protected by the twin and release-twin steps, which are exactly 1 / 0.
(2) The + leg shows a phase change of 48/64 is seen as 247 differing samples and a shift of -17 clocks, so the compare can
show a change; "equal pads" in the arm rows is not an artefact of the compare. (3) A restart that leaves Z and the base
counter as they were is invisible (header "not excluded"). (4) s = 0 in rows 1-3 is a measured shift of zero, not the sentinel.

Verdict: **SAME-MODE-WRPIN-NO-RESTART**, reproduced. VOID: no.

---

## 6. Arm E, g2-22 (RQPIN in the output modes), with the new result-register preset

Raw L143-166. My parse of the five E rows (hex values, flags, comparisons) is in `bv09.py`.

| Row | r1 r2 r3 r4 r5 | C1..C5 | i2 | i3 / NR bits | r1=r2, r2=r3 | edges to r3 |
|---|---|---|---|---|---|---|
| NCO freq (main) | $0012_3400 $0012_3400 $0024_6800 x3 | 00000 | 0 | 1 | 1, 0 | 4 |
| repository (+ leg) | $1234_5678 $1234_5678 $9ABC_DEF0 x3 | 00111 | 0 | 1 | 1, 0 | 0 |
| NCO - leg (Y 0) | $C0DE_0005 x5 | 11111 | 0 | 0 | 1, 1 | 1 |
| PWM saw (printed) | $0040_0040 x5 | 00000 | 0 | 1 | 1, 1 | 4 |
| pulse (printed) | $C0DE_0003 $C0DE_0003 0 0 0 | 11000 | 0 | 1 | 1, 0 | 2 |

- The C flags equal bit 31 of the value read in all 25 reads (my script asserts it), so C1..C5 carry no information beyond r1..r5.
- + leg (instrument): r1 = r2 = REPO_V1 ($1234_5678), r3 = REPO_V2 ($9ABC_DEF0), r3 <> r2, the poll saw the rise (NR bit 0): held (S:2747-2750).
- - leg (NCO, Y 0): r1 = r2 = 1: held (S:2751). It now reads r1 = r2 = the preset $C0DE_0005, a value no other row produces, so the
  equality is no longer vacuous (the first run read the stale $9ABC_DEF0).
- Control NCO: poll saw the rise, i3 = 1, edges to r3 4 >= 2, r1 ($0012_3400) differs from PSV_NCO ($C0DE_0001): held (S:2753-2755).
- D2: i2 = 0, shown. r1 = r2 and r2 <> r3 in every run (no `*`), so S:2773-2776 gives
  **HELD-BETWEEN-RISES** (L155), reproduced.
- Arithmetic cross-checks: r1 = $0012_3400 = 256 x Y mod 2^32 with Y = $0100_1234 and r3 = $0024_6800 = 512 x Y mod 2^32
  (my script), i.e. the register holds Z as it was at each overflow; r2 - r1 = 0 against 16 x Y = 268,510,016 (printed 268510016, correct).

**The preset change, read from the raw values.**
- Every row's preset was taken: `read back = preset`, `taken yes` for all five (L162-166, no `*` on the read-back, so every run).
  The M1 fix (write with DIR high) therefore works on this chip.
- Found at start (starred = differs by run, as it should): NCO $0; PWM $C0DE_0005, pulse $0040_0040, repository $0024_6800,
  NCO - leg $9ABC_DEF0, which are the previous row's r5 in the run order NCO, repository, NCO - leg, PWM, pulse. Consistent with a
  register that survives the cog stop, DIRL and WRPIN #0.
- The register is **not** a live Z in NCO mode: the NCO - leg row (Y 0, phase written twice) reads the preset in all five reads, and
  its "RQPIN followed a phase write" sub-reading prints `no` (L157): correct, r1 and r3 are the preset, not $ABCD_0000 / $1234_0000.
- Pulse (L147, L160, L164): r1 = r2 = the **preset** ($C0DE_0003), r3 onward 0. The printed sub-reading "r1 = r2 in every run" for pulse
  is therefore two reads of an unwritten register (nothing in the row wrote it before r2), not two reads of pulse's Z. It is
  printed-only and gates nothing, but it must not be quoted as "pulse holds between reads". PWM r1..r5 all $0040_0040, preset overwritten:
  its r1 = r2 = r3 reflects a written value.

Alternative routes for HELD-BETWEEN-RISES: (1) stale register: excluded for the NCO row, because the preset was written and read back
in every run and r1 differs from it. (2) Race / frame: r1 and r2 are placed 16 clocks apart from the IN rise the row's own poll saw, after
an AKPIN that lowers IN (i2 = 0, no event between), r3 250 later after a new rise (i3 = 1); two different values at r2 and r3 show the
read can change. (3) What it says is "RQPIN returns the Z captured at the last overflow event"; it does not say what a live Z is (not claimed).

Verdict: E NCO **HELD-BETWEEN-RISES**, reproduced; PWM and pulse printed only, no verdict; sub-readings reproduced (r4 = r3
KEPT-THROUGH-RESET, r5 SAME for all three; L156, L159, L161). VOID: no.

---

## 7. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| K capture first (+ single) | held | yes | no |
| A g5-25 | MODE-NOT-WRITTEN | yes | no |
| B g3-18 Y | WRITE-NOT-IN-FORCE (all four gates incl. the new trailing-write row) | yes | no |
| B g3-18 X | WRITE-NOT-IN-FORCE (same) | yes | no |
| C g3-25 lag | UNIFORM-LAG, D 19 (-5) | yes | no |
| C g3-25 poll | LOW-AT-DOCUMENTED-POLL | yes | no |
| C sub-reading g5-25 (set 7) | ACKS-AS-AKPIN | yes | no |
| D g5-3 | SAME-MODE-WRPIN-NO-RESTART | yes | no |
| E g2-22 NCO | HELD-BETWEEN-RISES | yes | no |
| E PWM / pulse | printed only (pulse r1 = r2 is the preset) | n/a | no |

**VOID list:** none.

**Points where I could not reproduce a printed value:** none numerically. Every class, step, D, count, hex value and
arithmetic check (D - 24, 16 x Y, flag = bit 31, Z at overflow) recomputes from the printed raw values.

## 8. NOT CHECKED

- The capture longs behind each reduced value (the streamer capture is not printed); the reduction code was read, not re-run.
- The m (marker) values of arm C's G2 / G5 / G6 / TW rows, and the per-row control values for C rows other than G4 (only D and
  the printed `held` are in the log).
- That the run-to-run agreement of rows with no `*` holds for longs the log does not print (the `*` marks are the program's own).
- The built binary's hash, and that the log came from the intended build and board (the log names the bin and port only).
- Whether the E preset's DIRH touched P8's pad (SD:3796 reading; no pad capture of that moment).
