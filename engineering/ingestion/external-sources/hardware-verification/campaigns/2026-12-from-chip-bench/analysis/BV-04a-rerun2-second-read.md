# BV-04a re-run 2 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-181046.log` (L = log file line), program `tests/test-bv-04a-hub-fifo.spin2` at HEAD
f47e9e69, the version run (S = program line). One board, Rev C. No pin is driven; arm R now runs the streamer
with pins off (command `$B001_FFFF`, D[23] = 0). Changed since the Group A run: arm R only (rig-review/BV-04a.md
Round 4 and its independent review). Arms P, U, T, K, L, M re-run unchanged.
Second reader: every verdict re-derived from the raw log lines with the program's classifiers (S:797-938 arm P,
943-1115 arm U, 1120-1233 arm T, 1238-1363 arm R, 1368-1528 arm K, 1533-1724 arm L, 1729-1947 arm M) and the
engine images (S:1956-2330).

**Order kept.** Written without opening `CF/analysis/BV-04a-rerun2.md` or any script of the other reader's. The
only analysis-folder read was a directory listing (names).

**Method.** By hand from the printed values, plus the throwaway parser
`/tmp/claude-1000/s/525132025012/scratchpad/r2d/rerun2_check.py` (`python3 -I <that path> <CF>/bench/logs`;
read-only). Numbers not marked "by hand" come from it.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Title (L21) to the line before the closing line (L144) | L21..L143 = 123 lines, contiguous, all `Cog0` (`contiguous True`, `foreign 0`) |
| Closing line L144 | `--- end of report: 123 lines above ---`, whole; **N = 123 = counted: matches** |
| End marker | `=== END ===` L145, directly after |
| Truncation | `[CUT]` 0; longest report line 273 characters against LINE_MAX 400 |
| Order of the loader lines | L18 `Download completed` precedes L19 `.Cog0 INIT load` by 10 ms (other logs show the reverse); a loader-side print, before the title line; no effect on the count |

LOG TAIL LOST does not apply. Run time 1.3 s of a 30 s limit.

---

## 1. Arm R, g1 hub_fifo single RDLONG (L74-86), redesigned in this run

**Raw (run 1; the program prints run 1's cells; the legs and the class use all three runs, S:1299-1323).**
- no RDFAST, single, k = 0..7: `16 15 14 13 12 11 18 17` (L77)
- late single (no streamer, WAITX 200 + k): `18 17 16 15 14 13 12 11` (L78)
- late block (64 longs, no streamer): `79 78 77 76 83 82 81 80` (L79)
- block right after the RDFAST, streamer on: `143 142 141 140 147 146 145 144` (L80)
- single right after the RDFAST, streamer on, k = 0..25: `18 17 16 15 14 13 12 11 18 17 16 15 14 13 12 11 34 33 32 31 30 29 28 27 26 25` (L81)
- printed difference line (L82): `0 x16, then 16 x8, then 8 8`.

**Re-derived (script `[BV-04a R]`):**
- d(k) = S(k) - lateSingle(k mod 8): 0 for k = 0..15; 34-18, 33-17, ... = 16 for k = 16..23; 26-18 = 8, 25-17 = 8 for k = 24, 25.
  Identical to the printed line (`equal True`). nUp = 10, nDown = 0; the first delayed k is 16.
- + leg: block (streamer) less late block per k = 64 at all eight k (143-79, 142-78, ..., 147-83, 146-82, ...), so the
  condition `block > late block at one k at least` holds at 8 of 8 (the printed D2 line, L85: `k = 0 1 2 3 4 5 6 7`). The 64
  clocks equal the block length and sit in the 48..72 range EF-143 measured.
- - leg: sorted(late single) = sorted(no-RDFAST single) = {11, 12, 13, 14, 15, 16, 17, 18} (the sets match; they are
  the same eight phases in different order): held.
- The class: nDown 0, nUp 10 -> DELAYED; bRep (every compared cell read run 1's value in the other runs) must hold or
  the line would be INCONCLUSIVE (S:1355), and the printed line is not.

**Reproduced.** `DELAYED - ... at 10 of the 26 k (the differences above), in every run` (L86).

**Other routes.**
1. *Streamer rather than FIFO.* The comparison is a streamer-on cell against a streamer-off cell at the same hub phase, so
   the cause the arm names is the streamer's pull of the FIFO. No control runs the streamer with the FIFO unloaded (no
   RDFAST), so "streamer running" and "FIFO being pulled" are not separated by a leg here; the pre-registered text and the
   header say "the FIFO is pulled", and EF-143 is what ties the two.
2. *Only k >= 16 is delayed.* The single RDLONG is not delayed for k = 0..15 and is delayed by 16 (two rotations) at k = 16..23
   and by 8 at k = 24, 25. So the reading is "delayed at some k", as pre-registered (d > 0 somewhere, never < 0); it is not "at
   every k". The delays are multiples of the 8-clock rotation, as a missed hub slot would be.
3. *Stale cell.* rCur is filled by `r_sweep` and `rRef` is run 1's copy (S:1262, 1318); a run that fails to report ends the sweep
   with bOk FALSE and no verdict. Not applicable here.
4. *The first run's defect* (the late block took the same clocks as the arm block at every k) is fixed in value: 64 clocks of
   difference at all eight phases.
5. No pin or smart-pin instruction appears in the engine (S:2081-2113): the three streamer instructions (TEST, SETXFRQ,
   XINIT) and XSTOP are the only additions; the header says D[23] = 0 so no pin is driven; the log cannot show it (NOT CHECKED).
Verdict: **DELAYED** (10 of 26 k). VOID: no.

---

## 2. Arm P, VO-J-094 GETPTR after a block wrap (L34-45)

**Raw:** B = $6580 (64-byte aligned). - leg block count 0: `GETPTR - B after k = 14..21: 56 60 64 68 72 76 80 84; read 17
returned $3C00_0010; FBW 0`. Arm block count 1, runs 1..5 identical: `56 60 64 68 72 76 80 84; read 17 returned $3C00_0000;
FBW 1`; raw after read 17 `$0000_65C4`.

- 4k for k = 14..21 is 56, 60, ..., 84: **printed** (linear). A wrapped pointer would read 4 x (k mod 16) = 56, 60, 0, 4, 8, 12,
  16, 20 for k = 14..21; not what printed (script: `linear True`, `wrapped False`, five runs). $65C4 - $6580 = 68 = 4 x 17.
- Legs from raw: + leg: read 17 returned long 0 ($3C00_0000, the wrap of the data) and FBW 1; - leg: read 17 returned long 16 ($3C00_0010),
  FBW 0, GETPTR = B + 4k; control (k = 1..15 GETPTR = B + 4k) held.
**Reproduced.** **LINEAR** (data wraps, GETPTR does not). **Other routes.** The control (k <= 15) is the same under both readings
by design; five identical runs. VOID: no.

---

## 3. Arm U, g4-4 RDFAST unaligned (L46-64)

**Raw:** + leg block count 1 at B: reads 60..67 `60 61 62 63 0 1 2 3`, 76..79 `12 13 14 15`, FBW 1. - leg block count 0 at B + u
(u = 1..3): no wrap, 76..79 = u + 76.. (`77 78 79 80` for u 1). Arm block count 1, u = 1: `1 2 3 4; 61 62 63 0 1 2 3 4; 13 14 15 16`; u = 2:
`2 3 4 5; 62 63 0 1 2 3 4 5; 14 15 16 17`; u = 3: `3 4 5 6; 63 0 1 2 3 4 5 6; 15 16 17 18`; three runs each, identical; GETPTR - B
81, 82, 83.

- Expected byte at read j: END-OF-BLOCK-TO-BASE (u + j) mod 64; 64-BYTES-TO-START u + (j mod 64); 64-BYTES-TO-BASE u + j for j < 64 then j - 64;
  NO-WRAP u + j. For u = 1, reads 60..67: EOB 61 62 63 0 1 2 3 4 (**printed**); TO-START 61 62 63 64 1 2 3 4; TO-BASE 61 62 63 64 0 1 2 3.
  Script `[BV-04a U]`: only EOB matches the printed bytes at all of reads 0..3, 60..67, 76..79, for u = 1, 2, 3 in every run.
- + leg: `0..63 then 0..15 again` held; - leg: no wrap, bytes u..u+79, held.
**Reproduced.** u 1, u 2, u 3 each **END-OF-BLOCK-TO-BASE**. **Other routes.** The 80 bytes are read by RFBYTE into a record; only
reads 0..3, 60..67, 76..79 print, so the middle is judged by the program's byte comparison, not by me. VOID: no.

---

## 4. Arm T, g3-24 early RFLONG after a no-wait RDFAST (L65-73)

**Raw:** + leg blocking RDFAST, three RFLONGs: `$3C00_0000, 0001, 0002, GETPTR - B 12`. - leg no-wait RDFAST, WAITX #40, two RFLONGs (v0
not read): `v0 0, v1 $3C00_0000, v2 $3C00_0001, GETPTR 8`. Arm: `v0 $0000_0000, v1 $3C00_0000, v2 $3C00_0001, GETPTR 8`; D2
`the early read returned zero in 24 of 24 arm runs`.

- + leg: longs 0, 1, 2: held. - leg: longs 0, 1: held. Arm: the early read zero in 24 of 24 (3 runs x 8 phases); after it v1 = long 0 and v2 = long 1
  -> class TAKES-NOTHING; the same values in every run and phase (else INCONCLUSIVE). GETPTR 8 = two longs consumed, as the pointer says
  the early read took none.
**Reproduced.** **TAKES-NOTHING.** **Other routes.** The zero in v0 is the condition (EF-073); with 24 of 24 it arose in every run
(D2). Only an RFLONG at once is tried (header). VOID: no.

---

## 5. Arm K, g2-2 unaligned SETQ block read (L87-98)

**Raw (run 1):** block at K + 0 `31 30 29 28 27 26 25 24`; K + 1, K + 2, K + 3 each `32 31 30 29 28 27 26 25`; K + 4 `24 31 30 29 28 27 26 25`; data
as addressed 1 for each; single RDLONG K + 0 `18..11`, K + 1 `19..12`.

- K + u less K at k = 0..7 = 1 at every k for u = 1, 2, 3 (script) -> LONGER-EVERY-PHASE; data AS-ADDRESSED: matches the printed
  verdict (L98).
- + leg: K + 1 single longer than K at all eight k (19 > 18, ..., 12 > 11): held. - leg: K + 4 block takes the same *set* of clocks as K
  (both {24..31}): held (EF-144). Every cell the same in every run, else the u would print INCONCLUSIVE (S:1511).
**Reproduced.** u 1, 2, 3 **LONGER-EVERY-PHASE (+1), data AS-ADDRESSED**. **Other routes.** SAME needed the D2 AS-ADDRESSED check; it did not
apply. VOID: no.

---

## 6. Arm L, g4-25 SETQ2 blocks against SE1 LUT events (L99-123)

**Raw (last run; all three runs the same class, S:1688):**

| Case | c0 | (c1, c2) | class |
|---|---|---|---|
| L0 read $1FC, SETQ2 #3 WRLONG $1FC | 0 | (1,0) | EVENT |
| L1 read $1FF, SETQ2 #3 WRLONG $1FC | 0 | (1,0) | EVENT |
| L2 read $1FC, SETQ2 #5 WRLONG $1FA | 0 | (1,0) | EVENT |
| L3 write $1FC, SETQ2 #3 RDLONG $1FC | 0 | (1,0) | EVENT |
| L4 write $1FF, SETQ2 #3 RDLONG $1FC | 0 | (0,1) | LATE-EVENT |
| + leg read $1FC / RDLUT $1FC | 0 | (1,0) | EVENT |
| + leg write $1FC / WRLUT $1FC | 0 | (1,0) | EVENT |
| - leg read $1FC / RDLUT $100 | 0 | (0,0) | NO-EVENT |
| - leg write $1FC / WRLUT $100 | 0 | (0,0) | NO-EVENT |
| S1 read $1FC, SETQ2 #3 WRLONG $100 | 0 | (0,0) | NO-EVENT |
| S2 write $1FC, SETQ2 #3 RDLONG $100 | 0 | (0,0) | NO-EVENT |

- Legs: + legs (1,0), - legs (0,0), c0 = 0 in every row (flag clear before), blocks moved their longs (`control ... held`, L113-114): held.
- Side sub-readings: read side L0..L2 EVENT 3 against S1 NO-EVENT; write side counts EVENT 1 (L3), NO-EVENT 0 against S2 NO-EVENT -> "at these
  addresses the event follows the address" (L122-123). L4 is LATE-EVENT, which the side count does not tally as EVENT: the `EVENT 1, NO-EVENT 0` on
  the write side leaves L4 out of both. It does not change the sentence, which needs only an EVENT at a named-address block and NO-EVENT at the $100 block.
**Reproduced** all eleven classes and both side lines. **Other routes.** L4's lateness is consistent with arm G of BV-02 (a WRLUT's flag is seen two
instructions after the access): in this engine the access is followed by one JMP before the first POLLSE1 (S:2210-2230), so a single WRLUT shows at
(1,0) (the + leg), while a block whose last long ($1FF) is written at the end of the SETQ2 block shows (0,1). I read that as the written long being
the *last* of the block and the flag arriving after the first poll, not as a difference between $1FC and $1FF; it is my inference and the outcome class
is the pre-registered (c1, c2) reading. VOID: no.

---

## 7. Arm M, g5-18 RFLONG after WRFAST, WFLONG after RDFAST (L124-143)

**Raw:** M1 + leg `W[0..3] $1357_2460 $1357_2461 $1357_2462 $7E00_0003`; M1 - leg `$1357_2461 $1357_2462 $7E00_0002 $7E00_0003`; M1 arm runs 1..3
`reported 1: W[0..3] $1357_2461 $1357_2462 $7E00_0002 $7E00_0003; RFLONG value 0 Z 1; GETPTR - W 0`. M2 + leg `R[0..2] $1357_2463 ...; A3 at R[0]`;
M2 - leg `R[0..2] $3C00_0000..; A3 at R[-1] W[-1]; v1 $3C00_0000, v2 $3C00_0001`; M2 arm runs 1..3 the same as the - leg.

- M1: A1 at W[0] and A2 at W[1] (the same as the - leg, where no FIFO instruction precedes): idx 0 and W[1] = A2 -> TAKES-NOTHING; the RFLONG returned 0,
  Z 1, GETPTR - W 0 in all three runs ("the same in every run that reported"). + leg W[0..2] = X, A1, A2: held; - leg W[0..1] = A1, A2: held.
- M2: A3 found in neither R (96 longs) nor W (16): NO-WRITE-SEEN; the + leg (WRFAST, WFLONG A3) found A3 at R[0] by the same scan, and the - leg found none:
  held. Reads after it: v1 = R[0], v2 = R[1] and GETPTR - R 8 -> TAKES-NOTHING. D2: 3 reporting runs.
**Reproduced.** M1 **TAKES-NOTHING**; M2 write **NO-WRITE-SEEN** (not excluded: a write outside R and W), reads **TAKES-NOTHING**. VOID: no.

---

## 8. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| R g1 hub_fifo single RDLONG | DELAYED (10 of 26 k, d = 16 at k 16..23, 8 at k 24, 25; block +64 at all 8 k) | yes | no |
| P VO-J-094 | LINEAR | yes | no |
| U g4-4 u = 1 | END-OF-BLOCK-TO-BASE | yes | no |
| U g4-4 u = 2 | END-OF-BLOCK-TO-BASE | yes | no |
| U g4-4 u = 3 | END-OF-BLOCK-TO-BASE | yes | no |
| T g3-24 | TAKES-NOTHING (24 of 24 early zeros) | yes | no |
| K g2-2 u = 1 | LONGER-EVERY-PHASE (+1), AS-ADDRESSED | yes | no |
| K g2-2 u = 2 | LONGER-EVERY-PHASE (+1), AS-ADDRESSED | yes | no |
| K g2-2 u = 3 | LONGER-EVERY-PHASE (+1), AS-ADDRESSED | yes | no |
| L L0 / L1 / L2 / L3 | EVENT | yes | no |
| L L4 | LATE-EVENT | yes | no |
| L S1 / S2 sub-readings | NO-EVENT; side reading "the event follows the address" (both sides) | yes | no |
| M M1 | TAKES-NOTHING (RFLONG 0, Z 1, GETPTR - W 0) | yes | no |
| M M2 write | NO-WRITE-SEEN | yes | no |
| M M2 reads | TAKES-NOTHING | yes | no |

**VOID list:** none.

**Points where I could not reproduce a printed value:** none. The difference line (L82), every GETPTR value, every
unaligned-start byte pattern, every (c1, c2) class and the side counts recompute.

## 9. NOT CHECKED

- A recompile and the binary's hash; that the log came from the intended build and load.
- That the streamer drives no pin: the header and the command word (D[23] = 0) say so; a wire reading is outside this log (no meter in this program).
- A control with the streamer running and the FIFO not loaded (arm R cannot tell "streamer on" from "FIFO pulled" without it).
- Runs 2 and 3 of arm R's cells and of arms K and L: the program prints run 1's cells (or the last run's) and gates on the rest; I rely on the printed class not
  being INCONCLUSIVE.
- The middle of arm U's 80 bytes (only reads 0..3, 60..67, 76..79 print).
- FIFO phase: arm R starts the streamer at the phase WAITX k sets, not a controlled FIFO phase (header).
