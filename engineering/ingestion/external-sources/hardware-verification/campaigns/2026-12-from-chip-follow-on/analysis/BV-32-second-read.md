# BV-32 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-155911.log` (L = log file line), program `CF/tests/test-bv-32-hub.spin2`
(S = program line). Bare board, nothing attached, 200 MHz, N = 1 board, 2026-12-22. Second reader.

**Order kept.** Sections 0 to 5 were written before `CF/analysis/BV-32.md`, the retrospective or the first reader's
scripts were opened; the comparison is the last section.
**Method.** Script `/tmp/claude-1000/s/339677076628/scratchpad/second585/bv32.py` (`python3 -I`): line count; the
model fit of arm F refitted from the 24 printed tables; arm S's 71 rows parsed, windows recomputed, and L1 compared
with L0 pair by pair. "Label" = `held` / `yes` with no raw value behind it.
**Build.** `sha256sum CB/bench/build/test-bv-32-hub.bin` =
`f14af020a22117e15eeab2dcaa0c2b0a32d7ee2035907ea220118ed8f93494d8`.

## 0. Log integrity
L19 download completed; L182 `=== END ===`. Lines from the title (L21) to L180 = 160; L181 prints 160. Match.

## 1. Arm F: VO-J-206 (S:404-702)
**Pre-registered** (S:73-85): per cog ONE-PHASE / NO-PHASE / INCONCLUSIVE.
**Raw** (L30-L53, run 1 least). Script: each of the 24 tables fits exactly one f in all 64 cells.
| Op | least | f for cogs 0..7 |
|---|---|---|
| RDLONG | 9 | 4 5 6 7 0 1 2 3 |
| WRLONG | 3 | 4 5 6 7 0 1 2 3 |
| SETQ #0 RDLONG | 11 | 6 7 0 1 2 3 4 5 |
**Legs.** + EF-144's profile (11 at s - p = 7 mod 8, one more per step): cog 1's table, L47 (raw). - RDLUT: only
"best f 0 fits 8 of 64, least 3, stable yes" is printed (L54-L61); the table is not. The code's test (S:643-646) is
least 3, stable and no f above 8 cells; it does not itself check that all 64 cells read 3, though the printed leg
text says so (L65). **Labels:** run 2 and the greatest of 4 trials ("stable").
**Verdict** (S:674-678): **ONE-PHASE, all eight cogs**, matches L66-L73.
**Attack.** A fit from the rig: the same code gives a fixed time for RDLUT and a different f per cog for the hub ops;
cog 0 (debugger, plain call) falls in line with cogs 1..7.
**Shows:** the wait of an access by cog n to slice s after a `GETCT` that read phase p is
`least + ((s - p - (n + 4)) mod 8)` for RDLONG and WRLONG. **Does not show:** the clock inside the instruction on which
the cog holds the slice (S:84), so not "which slice a cog faces at CT = c" in absolute terms; only the offset between
cogs (one slice per cog number) is absolute.
**EFs.** EF-144 (profile reproduced; its cog is consistent with 1). EF-300, EF-301 (per-cog lock slot: a neighbour,
not re-tested).

## 2. Arm S: VO-J-063 with no FIFO load
**Pre-registered** (S:143-153): SPLIT-D / TOGETHER / L1-FIRST / NINE-OR-MORE / OFF-TURN / MATCHES-NONE / INCONCLUSIVE.
**Legs and controls.**
| Item | Log | Raw or label | Result |
|---|---|---|---|
| time lock | L150 writer 6..6, reader 6..6, offset 0..0 | ranges | holds |
| turn check | L153 reader/writer 7/1 in 14 pairs | raw | holds |
| - A0 = A1 | L78-L79, L129-L130: window (5,7) both sets; script per pair difference 0 | raw | holds |
| - long not written | L80-L81, L131-L132: no NEW | raw | holds |
| EF-319 bytes | L118-L119: MIXED 300..364 in 14 pairs | raw | holds |
| aligned never MIXED | 0 in the rows | raw | holds |
| + block write, block read ladders | L98-L106, L107-L115: each step 1 clock; 1..8 | raw windows | holds |
| + DU | L116-L117: windows (-4,-2) and (5,7): 9 | raw | holds |
| run 2 equals run 1 | no second-run row printed | by the program's own test (S:923) | label |

**Raw windows** (greatest x OLD, least x NEW), both sets alike:
- crossing writes X+1, X+2, X+3, WRWORD X+3: L0 (4,6), L1 (5,7); script: in each of 14 pairs, both edges of L1 are
  exactly one later than L0's (L82-L89, L133-L140).
- crossing reads RDLONG X+1, X+2, X+3, RDWORD X+3: from writes of L0 (6,8), of L1 (5,7); every pair, L0 one later
  (L90-L97, L141-L148).
- aligned: (5,7). So against the aligned write, a crossing write shows L1 where an aligned write ends and L0 one clock
  earlier relative to the instruction's end; the read mirrors it. The crossing access costs 1 clock more (S:1070-1097,
  printed 1..1).

**Verdict** (S:942-971, S:1099-1153): **SPLIT-1**, 16 lines (8 cases x 2 sets), matches L165-L180.

**What the reads alone give, and what SD:2999 adds.**
- Reads alone: for one writer timing, every reader sees L1 turn NEW exactly one clock of x later than L0. Each part's
  window is 2 wide: the reads sampled on 7 of 8 clocks and the eighth is the writer's own turn.
- From windows to landing clocks: taking L0 to land on that unsampled clock (the writer's turn), a read on the very
  clock of L1's landing could in principle return either value, leaving the split at 0, 1 or 2. The verdict lines say
  so ("the reads alone place it in 0..2", L165).
- SD:2999 ("32-bit-wide single-port RAMs ... multiplexed among all cogs") is what removes 0 and 2: no other cog can
  read a slice on the clock it is written, so the landing is the unsampled clock for L1 too. "1 clock" therefore rests
  on a document as well as on the reads. "Not together by 2 to 8, and not 9 or more" rests on the reads (given the turn).

**Attack.** *Offset from the instruction, not from the hub:* the writer's end stamp is common to both rows of a case,
and A0 = A1 shows reader and writer offsets equal for the two longs, so a fixed offset cancels; the block ladders show
the same method placing 1..8 clocks correctly. *Cog pair:* all 14 pairs agree individually. *The crossing write's end
moves:* it moves both parts' x alike. Not excluded: X in slices 1..6; cog 0 as writer or reader; a drawn FIFO (EF-389).

**HALF-DONE VISIBLE "no"** means only: no single-long read of L1 returned OLD at an x at or after one at which a
single-long read of L0 returned NEW (S:1151). With a 1-clock split that is what the arithmetic requires. It is not
"no code can observe a half-done write": a read of L1 before a read of L0 at different times can, as with any two
writes, and FIFO or streamer reads were not run. The program prints it for writes only.

**EFs.** EF-186 (+1 clock: reproduced). EF-319 (controls and 9-clock reference reproduced; its open band 1..8 is
narrowed to 1). EF-389 (drawn FIFO: not touched; its "not drawn: never seen split" is consistent, that rig's reader
walked with the write). Served `hub.yaml:102` calls a single operation on one resource atomic: a crossing write's two
parts land on consecutive clocks, not one.

## 3. Claim sentences
- F: "In cog n (0..7), a `RDLONG` or `WRLONG` of slice s issued after a `GETCT` that read phase p waits
  `(s - p - n - 4) mod 8` clocks beyond its least."
- S: "With no FIFO running, the two parts of a crossing `WRLONG` or `WRWORD` become visible to other cogs' single-long
  reads one clock apart, L0 first, and a crossing `RDLONG` or `RDWORD` samples L0 one clock before L1; on SD:2999's
  single-port slices the landing and sampling clocks are exactly one apart. X 32-byte aligned in slice 0 or 7."

## 4. Summary
| Arm | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| F VO-J-206 | ONE-PHASE, 8 cogs | yes | no |
| S VO-J-063 | SPLIT-1, 8 cases x 2 sets | yes | no |

## 5. NOT CHECKED
Recompile; the engines' clock counts against the CSV; the rig review; run 2's and the greatest tables (not printed);
EF-035, EF-298, EF-296 bodies.

## 6. Comparison with the first read (`CF/analysis/BV-32.md`, opened after sections 0 to 5)
| Arm | First read | Mine | |
|---|---|---|---|
| F VO-J-206 | ONE-PHASE, f = (cog + 4) mod 8 | same | AGREE on the verdict and formula; DISAGREE with one sentence |
| S VO-J-063 | SPLIT-1, 16 lines, L0 first | same | AGREE on the verdict; DISAGREE with two statements |

**Statements of theirs my derivation does not support.**
1. F draft: "each next cog meets a given slice one clock **later**". It is **earlier**. The wait is
   `(s - p - cog - 4) mod 8`, so the next cog waits one clock less: at s = 0, p = 0, cog 0 reads 13 clocks (L30) and
   cog 1 reads 12. Accept: "each next cog meets a given slice one clock earlier (at a given clock, cog n + 1 faces the
   slice one above cog n's)".
2. S draft: "the two longs ... land in separate clocks, L0 first ...: the reads bound the gap to 0..2". The first half
   is not from the reads, since their own bound includes 0; and a crossing `WRWORD` has no two longs. Accept: "... a
   crossing `WRLONG` or `WRWORD` becomes visible in two parts, L0 first; the reads, with each write's landing placed on
   the writer's turn, bound the gap to 0..2 clocks, and with SD:2999's single-port slice it is 1". My claim sentence S
   says the same.
3. "HALF-DONE VISIBLE: no follows from D = 1, so it rests on ground 2 too". The code computes it from the raw windows
   alone (S:1151: greatest OLD of L1 = 5 < least NEW of L0 = 6); SD:2999 does not enter. It is narrow (section 2), and a
   finding should say "no single-long read of L1 returned OLD at or after the x at which L0 read NEW".

"The reads alone ... 0..2. This is measured": it holds with the writer's-turn premise named.
