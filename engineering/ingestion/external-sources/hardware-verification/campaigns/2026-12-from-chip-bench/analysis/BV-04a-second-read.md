# BV-04a second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160306.log` (L = log file line), program `tests/test-bv-04a-hub-fifo.spin2`
(S = program line). Group A, bare board, no wires, 2026-12-15, Rev C, N = 1 board. Second reader: every verdict
re-derived from the raw log lines with the program's own pre-registered classes (verdict code S:908-922 P,
S:1086-1099 U, S:1199-1217 T, S:1318-1345 R, S:1484-1510 K, S:1683-1706 L, S:1893-1929 M; engines S:1935-2310).

**Order kept.** Written without opening `CF/analysis/BV-03.md`, `BV-04a.md` or `BV-04b.md` (none existed in the
`analysis/` listing when I started; I read no other reader's script). The form came from `BV-15-second-read.md`.
Standards read: AUTHORITATIVE-SOURCES §1.5.2 to §1.5.5.

**Method.** Script `/tmp/claude-1000/s/525132025012/scratchpad/s2/s2_bv04a.py` (run with `python3 -I <script> <log>`)
parses the printed raw values and recomputes classes. A "label" means the program printed a leg as `held`
without printing the raw values behind it.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line (L142) | `--- end of report: 121 lines above ---`, whole, one line |
| Report lines from the `=== BV-04a` title (L21) to the line before L142 | L21..L141 = 121, contiguous, all `Cog0` (script) |
| N against count | 121 = 121: **matches** |
| `Cog0  ` lines in the log | 128 = 5 loader + 121 report + L142 + L143 (script) |
| Truncation | no `[CUT]`; longest report line 273 characters against LINE_MAX 400 |
| End marker | `=== END ===` L143, then the runner's shutdown lines |

LOG TAIL LOST does not apply.

---

## 1. Arm P, VO-J-094 (GETPTR after a block wrap)

**Raw lines:** L35 (B), L36 (- leg, last run), L37-41 (five arm runs), L42-44 (legs, control), L45.

B = `$0000_64C0`, 64-byte aligned (0x64C0 = 64 x 403).

**Controls and legs, from raw values (script).** Printed per run: GETPTR - B for k = 14..21, read 17's value,
FBW, GETPTR before any read, raw GETPTR after read 17.

| Run | GETPTR - B, k = 14..21 | read 17 | FBW | before any read | raw17 - B |
|---|---|---|---|---|---|
| - leg (D = 0), last run | 56 60 64 68 72 76 80 84 | `$3C00_0010` = long 16 | 0 | 0 | 68 |
| arm 1..5 (D = 1) | 56 60 64 68 72 76 80 84 (identical in all five) | `$3C00_0000` = long 0 | 1 | 0 | 68 |

- + leg (read 17 returns long 0, the wrap; FBW 1): read 17 = long 0 and FBW 1 in all five runs. The other
  reads 1..16 and 18..21 are **not printed** (label).
- - leg (read k returns long k - 1, GETPTR = B + 4k, FBW 0): read 17 = long 16 (k - 1 = 16, no wrap), GETPTR - B
  = 4k at k = 14..21, FBW 0. Reads 1..13 are not printed (label).
- Control (D = 1, GETPTR = B + 4k for k = 1..15): printed k = 14 and 15 give 56 and 60 = 4k. k = 1..13 are
  labels.

**Re-derivation.** For k = 16..21 the arm prints 64, 68, 72, 76, 80, 84 = 4k, all five runs. WRAPPED would be
B + 4(k mod 16) = 0, 4, 8, 12, 16, 20: not seen. LINEAR (B + 4k): every value matches. **Reproduced**
(L45).

**Cross-arm support.** Arm U's GETPTR after 80 byte reads with D = 1 is B + u + 80 (81, 82, 83 for u = 1..3; 80
at u = 0), also past the wrap, and equals the - leg's values (section 2). Two arms, two engines, same
counting reading. They share one mechanism, so this is consistency and not independent confirmation.

**Alternative paths.** The header names one: "a GETPTR that reads 4k past B for another reason than counting"
(no leg tells them apart). The data returned do wrap (read 17 = long 0) while GETPTR does not, so the pointer
is not the address of the next long read, and the served `getptr.yaml:20` wording ("address of the next long
read") is the claim that the log contradicts. Block count 1 only; no larger count.

Verdict: **LINEAR** (GETPTR = B + 4k after the wrap, k = 16..21, in all five runs). VOID: no.

---

## 2. Arm U, g4-4 rdfast-unaligned

**Raw lines:** L48 (+ leg), L49-51 (- leg, u = 1..3), L52-60 (nine arm runs), L61-63, L64.

**Controls and legs (script, own pattern functions).** Each printed row gives bytes at reads 0..3, 60..67 and
76..79.

- + leg D = 1 at B: reads 60..67 = `60 61 62 63 0 1 2 3`, 76..79 = `12 13 14 15`: bytes 0..63 then 0..15.
  Held; FBW 1; GETPTR - B = 80.
- - leg D = 0 at B + u: bytes u + j on all printed windows (e.g. u = 1: `1 2 3 4`, `61..68`, `77 78 79 80`),
  FBW 0, GETPTR - B = 81, 82, 83 = u + 80. Held.
- D2 line (every arm run reported after the 80th RFBYTE): printed only when no engine failed (S:1088-1091), so it
  follows from the verdict being printed.

**Re-derivation.** For each u = 1, 2, 3 and each of the three runs the printed windows fit exactly one of the
four named patterns, END-OF-BLOCK-TO-BASE, byte = (u + j) mod 64. At u = 1 read 63 = 0 and read 64 = 1 (a
64-BYTES-TO-START or -TO-BASE pattern would give 64 and then 1 or 0); at u = 2 and u = 3 the wrap sits at reads
62 and 61. The four patterns are distinct on these windows for each u (script), so the windows alone select the
class; the program's class used all 80 bytes (reads 4..59 and 68..75 are not printed). The three runs per u
print identical windows. GETPTR - B = u + 80 in every arm run (the pointer counts bytes, past the wrap).
**Reproduced** (L64).

**Alternative paths.** Header list stands (block count other than 1, base not 64-aligned, start phase not
varied). B is aligned, so the "base" alternative is closed by L35.

Verdict: **u 1, u 2, u 3: END-OF-BLOCK-TO-BASE.** VOID: no.

---

## 3. Arm T, g3-24 (an early read after a no-wait RDFAST)

**Raw lines:** L67-69, L70-71, L72, L73.

- + leg (blocking RDFAST, three reads): `$3C00_0000, 0001, 0002`, GETPTR - B = 12 (last run). Held.
- - leg (no-wait RDFAST, 42 clocks, two reads): v1 `$3C00_0000`, v2 `$3C00_0001`, GETPTR - B = 8. Held.
- Arm (RFLONG at once, then the same): v0 = 0, v1 `$3C00_0000`, v2 `$3C00_0001`, GETPTR - B = 8, identical to
  the - leg. D2: early read returned zero in **24 of 24** arm runs (3 runs x 8 phases).

**Re-derivation.** v1, v2 = longs 0, 1 and GETPTR 8 (two longs consumed, not three): the early RFLONG took no
long. Arm and - leg agree on everything but v0. **Reproduced** (L73). Only the last run's values are printed;
"same in every run and phase" is a label (kCls and bSame).

**Alternative paths.** The header's: one delay only (RFLONG immediately after the RDFAST), RFLONG only,
block count 0. The zero in v0 cannot by itself tell "the read returned zero" from "the read did not write
D" (the register starts at 0); the ISA writes D on every RFLONG, so I take it as a read of zero, as EF-073
reports, and not as a reading of my own.

Verdict: **TAKES-NOTHING.** VOID: no.

---

## 4. Arm R, g1 hub_fifo (one RDLONG while the FIFO fills)

**Raw lines:** L75-81 (run 1 rows), L82 (+ leg), L83 (- leg), L84.

**Re-derivation (script).**

- + leg: the block right after the RDFAST against the late block, k = 0..7: `25 24 31 30 29 28 27 26` against
  `25 24 31 30 29 28 27 26`. Difference 0 at all eight k. The leg needs a longer block at some k in every run;
  in run 1 there is none: **FAILED** (L82), reproduced.
- - leg: late singles `16 15 14 13 12 11 18 17` and no-RDFAST singles `14 13 12 11 18 17 16 15`: the same
  multiset. Held (L83), reproduced.
- Single right after the RDFAST less the late single at k mod 8, k = 0..25: all 26 zeros (L81), recomputed from
  the printed rows.

A failed + leg makes the arm NO VERDICT (S:1318-1321): **reproduced** (L84). The 26 zero differences would
read NOT-DELAYED, but the + leg shows the rig never caught the FIFO taking the cog's slice in run 1, so the
absence is not evidence (D2).

**Cause as I read it (not demonstrated by the log).** A blocking RDFAST returns only once the FIFO has data;
the block then runs at the same cost as when the FIFO is long idle. The FIFO's fill may be over before the
read begins at any k from 0, in which case no k sees it loading. The no-wait form would start the read
earlier, but EF-084, EF-086 and EF-208 say no hub instruction runs within 16 clocks of it. A redesign point
for the planner, not a finding.

Verdict: **NO VERDICT** (+ leg failed). VOID: **yes**.

---

## 5. Arm K, g2-2 unaligned-block-read

**Raw lines:** L87-93, L94-95, L96.

**Controls and legs (script).**

- + leg: one RDLONG at K + 1 against K, every k: `19 18 .. 12` against `18 17 .. 11`, +1 at all eight. Held.
- - leg: block at K + 4 against K, same multiset: `24 31 30 29 28 27 26 25` and `31 30 29 28 27 26 25 24`
  are the same eight values. Held.
- Data: "data as addressed in every run and phase" = 1 for K + 0..4.

**Re-derivation.** Blocks at K + 1, K + 2, K + 3 less the block at K, at k = 0..7: `1 1 1 1 1 1 1 1` for each
u: longer at every k (LONGER-EVERY-PHASE), by exactly one clock. Data as addressed for each u, so the D2
condition only matters for SAME and does not apply. **Reproduced** (L96). Run 1 only is printed; cross-run
agreement is a label.

**Alternative paths.** The 12-long block and the 32-byte K alignment only (header). The +1 equals the
single-read +1 of the + leg, so the block's extra clock matches one long-boundary crossing in the first long;
the log gives no per-long cost.

Verdict: **u 1, u 2, u 3: LONGER-EVERY-PHASE, +1 clock at every k, data AS-ADDRESSED.** VOID: no.

---

## 6. Arm L, g4-25 setq2-wrlong-lut-events

**Raw lines:** L98-108 (last run of each case), L109-112 (legs, controls), L113-119 (verdicts), L120-121
(sides).

**Controls and legs, from the printed (c0, c1, c2).**

- + legs: RDLUT $1FC and WRLUT $1FC each (c1, c2) = (1, 0). Held.
- - legs: RDLUT $100 and WRLUT $100 each (0, 0). Held.
- c0 = 0 in all eleven printed rows. Held (other runs: label).
- Blocks moved their longs: label (the LUT read-back is not printed).

**Re-derivation (script, class from (c1, c2)).** L0 (1,0) EVENT; L1 (1,0) EVENT; L2 (1,0) EVENT; L3 (1,0) EVENT;
L4 (0,1) LATE-EVENT; S1 (0,0) NO-EVENT; S2 (0,0) NO-EVENT. The printed classes agree in every row. Sides:
read side EVENT at L0, L1, L2 (3) with S1 NO-EVENT; write side EVENT at L3 (1; L4 is LATE and counts in
neither) with S2 NO-EVENT. **Reproduced** (L113-121). The class over three runs shows no "INCONCLUSIVE
(the runs differ)", so the printed last-run values stand for all three.

**Alternative paths.** L4 is the one case that differs in timing (the write of $1FF, the last long of the
block, shows at the second poll, not the first); the write-side "follows the address" sentence rests on L3
alone. Events other than SE1 and a block count other than 3 and 5 are not run (header).

Verdicts: L0, L1, L2, L3 **EVENT**; L4 **LATE-EVENT**; S1, S2 **NO-EVENT**; read side and write side "the event
follows the address" at the addresses tried. VOID: no.

---

## 7. Arm M, g5-18 rfbyte-after-wrfast

**Raw lines:** L124-133, L134-138 (legs, control), L139, L140, L141.

**Display note.** In the M1 + and - leg lines `RFLONG value 0 Z 0; GETPTR - W -26240` and in the M2 + leg
line `v1 0, v2 0; GETPTR - R -25792` are unwritten engine registers, not readings: -26240 = -`$6680` = -W and
-25792 = -`$64C0` = -B, the buffer bases (B matches arm P's). No verdict uses them.

**Controls and legs (from the printed values).**

- + leg M1 (WRFAST, WFLONG X, A1, A2): W[0..2] = `$1357_2460 2461 2462`. Held.
- - leg M1 (WRFAST, NOP, A1, A2): W[0..1] = `2461 2462`. Held.
- + leg M2 (WRFAST R, WFLONG A3): R[0] = `$1357_2463`, A3 found at R[0]. Held.
- - leg M2 (RDFAST R, NOP, two RFLONGs): v1, v2 = `$3C00_0000`, `$3C00_0001`; A3 in neither buffer. Held.
- Control (every arm run reported): the three M1 and three M2 arm lines print `reported 1`. Held.

**Re-derivation.**

- M1 arm (three runs): W[0..1] = A1, A2 (`$1357_2461 2462`), W[2..3] untouched. A1 at W[0], A2 at W[1] =
  TAKES-NOTHING. RFLONG value 0, Z 1 (consistent), GETPTR - W 0, same in all three. The - leg gives the same W
  contents, so the RFLONG after WRFAST changed nothing about where the next writes land. **Reproduced** (L139).
- M2 arm (three runs): R[0..2] = `$3C00_0000, 0001, 0002` untouched, A3 at neither R nor W (scan covers R's 96
  and W's 16 longs, and the + leg shows the same scan finds a landed write): NO-WRITE-SEEN. Reads v1, v2 = R[0],
  R[1], GETPTR - R 8: TAKES-NOTHING (the write took no long). **Reproduced** (L141).

**Alternative paths.** The header's: a write outside R and W. Not excluded and not named: timing. The + leg
for M2 ends with a RDFAST that waits for the WRFAST to finish; the arm has only `WAITX #40` before the results
are written and the cog stops. A write still pending in the FIFO when the cog stops would read as NO-WRITE-SEEN.
The M1 + leg also flushes through its final RDFAST. No leg runs a plain write with only the 40-clock settle.
This is an absence recorded once (D2), so it stays "not seen in the tested configuration".

Verdicts: M1 **TAKES-NOTHING**; M2 write **NO-WRITE-SEEN** (not excluded: a write outside R and W, or one not
yet landed), M2 reads **TAKES-NOTHING**. VOID: no, with the caveat named.

---

## 8. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| P VO-J-094 | LINEAR | yes | no |
| U g4-4, u 1 | END-OF-BLOCK-TO-BASE | yes | no |
| U g4-4, u 2 | END-OF-BLOCK-TO-BASE | yes | no |
| U g4-4, u 3 | END-OF-BLOCK-TO-BASE | yes | no |
| T g3-24 | TAKES-NOTHING | yes | no |
| R g1 hub_fifo | NO VERDICT (+ leg failed) | yes | **yes** |
| K g2-2, u 1 | LONGER-EVERY-PHASE (+1) | yes | no |
| K g2-2, u 2 | LONGER-EVERY-PHASE (+1) | yes | no |
| K g2-2, u 3 | LONGER-EVERY-PHASE (+1) | yes | no |
| L g4-25 L0 | EVENT | yes | no |
| L g4-25 L1 | EVENT | yes | no |
| L g4-25 L2 | EVENT | yes | no |
| L g4-25 L3 | EVENT | yes | no |
| L g4-25 L4 | LATE-EVENT | yes | no |
| L g4-25 S1 | NO-EVENT | yes | no |
| L g4-25 S2 | NO-EVENT | yes | no |
| M g5-18 M1 | TAKES-NOTHING | yes | no |
| M g5-18 M2 write | NO-WRITE-SEEN (landing timing not excluded) | yes | no |
| M g5-18 M2 reads | TAKES-NOTHING | yes | no |

**VOID list:** arm R. Cause: the + leg failed (the block right after the blocking RDFAST took exactly the late
block's clocks at every k = 0..7, `25 24 31 30 29 28 27 26` both), so the rig never saw the FIFO taking the cog's
hub access, and the 26 zero differences cannot be read as NOT-DELAYED.

**Points where I could not reproduce a printed value:** none. The printed values I could not re-derive because
only a label is printed: arm P's reads other than 14..21 (k = 1..13 of the control, reads 1..16 and 18..21 of
the + and - legs); arm U's bytes 4..59 and 68..75; arm T's runs other than the last; arm K's and arm R's runs 2
and 3; arm L's runs other than the last and its blocks' moved-longs control.

## 9. NOT CHECKED

- Recompile and the built binary's size and hash (not in the log). That the source at HEAD is the version built
  was taken from the task statement.
- That the log came from the intended build and load (operator statement).
- Whether a write in arm M2 would have landed after the cog stopped (section 7).
- Why arm R's + leg failed (section 4 gives a reading, not a test).
- The hub phase of each fresh cog (not printed or varied beyond the k sweeps).
- Any run beyond N = 1 board; repeated identical runs show stability, not coverage (§1.5.5).
