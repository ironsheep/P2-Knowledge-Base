# BV-19 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261219-132750.log` (L = log file line), program `CF/tests/test-bv-19-hub-loaded.spin2`
(S = program line). Bare board, nothing attached, Rev C, N = 1 board, 2026-12-19. Second reader: every verdict
re-derived from the printed values with the program's pre-registered classes (class code S:608-620, verdicts
S:1685-1744, stage 1 S:1027-1206, engine S:1819-1951).

**Order kept.** Written before opening `CF/analysis/BV-19.md`; the comparison is the last section.
**Method.** Script `/tmp/claude-1000/s/184978638686/scratchpad/second-b/bv19.py` (`python3 -I`) parses the log,
recomputes the stage-1 selection, the verdict conditions and the s mod 8 of the first MIXED reads. "Label" = the
program printed `held` / `yes` without the raw values behind it.
**Build.** `sha256sum CB/bench/build/test-bv-19-hub-loaded.bin` = `e3c10677d9641e433d0eb77b3ee5f8a5a86e71f8108df19f25d9f7e126b3eb80`.

## 0. Log integrity
- `* Hi! from FLASH *` L15 (plan §3 met); download completed L19; `=== END ===` L161.
- Report lines from the `=== BV-19` title (L21) to L159 = 139 (script); closing line L160 prints 139. Match.

## 1. Stage 1 (both sides; the loaded cog alone)
Printed per f: block PULL less IMM greatest 80, cells 9+ 264/264; block IMM less NONE greatest 0; aligned
single PULL less IMM greatest 16; stretch cells per k; greatest stretch 17 (L38-L45, L100-L107). Raw numbers.
Script: + leg (>= 9 at one cell or more) and - leg (< 9) hold at all 8 f, both sides. Selection rule recomputed
(most counted cells, then greatest, then smaller f, then smaller k): f 0, k 8, PRE_X 32, 4 of 32 cells, stretch 17:
equals L48 and L110. **Labels only:** the lock control (lateness range 6..6 is printed, L46, L108) and the XRO
control (L50, L112). GETPTR ADVANCED under PULL, STILL otherwise (L47, L109): the FIFO was drawn.

## 2. How the detector and the reader sample (S:608-620, S:1819-1951)
`cls_of(v0, v1)`: OLD = both zero, NEW = both equal the whole-new pair, anything else MIXED. The reader's
values are copied into cog registers at the access (S:1925, S:1917) and written to the record at T_i + 500, after
the race; nothing re-samples. WS reader: `setq #1 / rdlong v0, L0` (S:1924-1925), one block read, L0 and L1 on
consecutive clocks (L0 slice 0, L1 slice 1: X is 32-byte aligned, L48). RS reader: one `rdlong` (S:1917). RS
writer: `setq #1 / wrlong` L0, L1 (S:1903-1904), consecutive clocks.
**Could the detector print MIXED for one operation?**
- Two reads at different times: yes by construction (the reference rows, two instructions 9 clocks apart, read
  MIXED 64 per pair, L71, L133). That is why every pulled case has an IMM twin on the same reader, writer and
  instruction path.
- The aligned rows alone do not exclude a split reader. An aligned write changes one long (L0), so v1 is
  always 0 and the pair can only read OLD or NEW whatever the reader does. They exclude tearing within one long
  or word (L68-L69, L130-L131: 0 MIXED, OLD at -56, NEW at +56). The exclusion of a reader that is itself split
  comes from the **IMM crossing twin**: same crossing write (two longs changed), same reader code, only the
  command differs, 0 MIXED in 7 pairs x 2 runs x 904 trials, with OLD to NEW straddled (L62-L65, L124-L127).
  A reader whose two longs were sampled far apart would catch the writer's parts there too.
- A delayed reader: on WS the reader is the unloaded partner (SM_OFF, S:1873-1874), with no FIFO. On RS the
  reader is the loaded cog: its delay is the thing measured, not an artefact.
**Sensitivity.** A split with parts 1 apart on both sides is not visible (S:164-165); the reference at 9 is. The
printed counts fit that window: reference 64 = 8 offsets x 8 phases; the pulled crossing 16 = (17 - 1) offsets in
ONE phase, and stage 1 shows exactly one s mod 8 cell stretched 17 (WS cell 0, RS cell 7; L80, L142; script).

## 3. Side WS (loaded cog writes the crossing access; partner reads L0, L1)
MIXED per pair, run 1: 16 16 16 16 16 16 16 for WRLONG X+1, X+2, X+3 and WRWORD X+3 (L54-L60); IMM twins
0 x 7 (L62-L65); runs agree yes. **Raw:** counts per pair, first MIXED read. **Label:** the OLD/NEW grid ("yes"),
runs 2.
First MIXED reads (L55 etc.): `$C396_E100 $0000_0000` (whole new `$C396_E100 $0000_00A5`): L0 new, L1 old.
The writer writes L0 first, so the reader sampled L0 after the writer's L0 part and L1 before its L1 part. With
the reader's longs 1 clock apart, the writer's parts were at least 2 clocks apart in time, only under the pull.
Script: the first MIXED read's CT phase 2 puts the loaded cog at s mod 8 = 0 (offset 64, lateness 6) which is the
one counted cell (L80: `17/16 1/16 1/16 1/0 ...`); the program does not tie each of the 16 MIXED trials to that cell.
Legs: + leg (bytes 16 apart) 412..460 MIXED per pair; reference MIXED in every pair, spacing 9..9 (L74); - legs 0.
Verdict WS, four cases: **SEEN-SPLIT-PULLED** (L83, L88, L93, L97). Agrees. VOID: no.

## 4. Side RS (loaded cog reads the crossing access; partner writes L0, L1)
MIXED per pair 16 x 7 for RDLONG X+1, X+2, X+3 and RDWORD X+3 (L116-L122); IMM twins 0 (L124-L127); runs agree.
First MIXED read `$1E00_0000` (whole new `$1EA5_C396`; L117): bytes 1-3 are L0's, old (zero); byte 0 of L1 new.
The partner's L0 and L1 writes are consecutive clocks and the same under IMM (0 MIXED), so the loaded cog's L0
part was sampled before the partner's L0 write and its L1 part after the partner's L1 write: its two halves were
sampled at least 2 clocks apart. The first MIXED read's s mod 8 is 7 (phase 5, offset 52, lateness 6), the one counted cell (L142).
**Which claim.** "The access as seen by the loaded cog is split" and "the memory changed between its halves" are the
same observation here; the rig cannot separate them, and does not need to. What follows is about the loaded
cog's own read: its halves are not one snapshot. It is NOT evidence that another cog saw an operation of the loaded
cog in two parts: a read changes no memory. Where the delay lies (before the first half or between the halves)
is not told (S:163-165). Verdict RS, four cases: **SEEN-SPLIT-PULLED** (L145-L159); the word "another cog saw" in the
printed text fits WS only. Agrees by rule. VOID: no.

## 5. Claim sentence per side and the limits that travel with it
- **WS:** "With the loaded cog's FIFO drawn by an RFLONG streamer at FIFO start slice 0 and PRE_X 32, a crossing
  WRLONG at X+1..X+3 or WRWORD at X+3 was seen by another cog's two-long block read as L0 new and L1 old in 16
  trials per pair per run, in 7 pairs and 2 runs; the same writes under the immediate command were never seen
  that way, so their parts were written at different times." Limits: one (f, PRE_X); one s mod 8 cell; a gap of
  1..8 clocks is not seen (the reader's longs are 1 apart); where the delay lies unknown; the MIXED trials are not
  tied individually to the counted cell; X 32-aligned; one board.
- **RS:** "Under the same pull, a crossing RDLONG at X+1..X+3 or RDWORD at X+3 by the loaded cog returned L0 bytes
  from before and the L1 byte from after a partner's two consecutive writes in 16 trials per pair per run; the
  immediate command never did." Limits: as above, and the finding is about the loaded cog's read, not what a second
  cog sees of it; whether the loaded cog's read is split or only delayed between halves is one fact the rig cannot separate.

## 6. Summary
| Side, cases | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| WS, WRLONG X+1, X+2, X+3, WRWORD X+3 | SEEN-SPLIT-PULLED | yes | no |
| RS, RDLONG X+1, X+2, X+3, RDWORD X+3 | SEEN-SPLIT-PULLED (the loaded cog's own read) | yes | no |

Unexplained: why the pull stretches only one s mod 8 phase, by 16 or 17 clocks (L38-L45); the log shows where,
not why.
NOT CHECKED: the recompile (arbiter did it); runs 2 of MIXED counts (stated equal by the program, not printed);
the OLD/NEW grid, the XRO control and the lock per trial (labels); other (f, PRE_X); hub execution as the load.
EF-143, EF-302, EF-319 values and the served pages were not read by me.

## 7. Compared with the first read (`BV-19.md`, opened only after sections 0-6 were final)

| Side | First read | Mine | Agree? |
|---|---|---|---|
| WS, four cases | SEEN-SPLIT-PULLED, each | same | agree |
| RS, four cases | SEEN-SPLIT-PULLED, each | same class, claim worded differently (below) | agree on the class, differ on the claim |

Their phase arithmetic (s mod 8 = 0 on WS, 7 on RS, the counted cell) is the same as my script's, and their first-MIXED
part assignment (WS first long new, second old; RS first long old, second new) matches mine. No verdict differs,
no VOID. My verdicts were not changed after reading it; the comparison shows no error of mine.
Statements of theirs my derivation does not support:
- Section 6: "Another cog read a half-old, half-new long for all four crossing writes and all four crossing
  reads, in every one of 7 pairs". On the four crossing reads (RS) nobody else read anything: the loaded cog itself
  read the half-old, half-new value (`$1E00_0000`, L117) while the partner wrote. Only the four WS cases are "another cog read".
- Section 6: "The loaded cog's own result is not affected: only what another cog sees." Contradicted by RS: the
  loaded cog's own RDLONG/RDWORD result is the MIXED value in 16 trials per pair per run.
- Section 9 (`hub.yaml:102` note): "the rows show another cog saw two parts while the FIFO was drawn" holds for WS only.
- Section 5, first bullet: the aligned rows are listed as part of what excludes a split reader. They cannot: an
  aligned access changes one long only, so L1 stays 0 and no MIXED can arise whatever the reader does (S:608-620;
  `s2_expect` S:1244-1285 sets expN1 = 0 for a single write). They exclude tearing within one long or word; the IMM
  crossing twin carries the exclusion of a split reader.
Differences that are only emphasis: I read the RS finding as the loaded cog's own read being split between halves
(same observation as "memory changed between its halves"); they take it as a split "seen by another cog".
Not checked by me: their EF-143 (48..72 against 80), EF-302 and EF-186 comparisons and the served-page greps.
