# BV-04a hub-fifo: first-reader analysis (2026-12-15)

First reader. Method (AUTHORITATIVE-SOURCES §1.5.3, plan §6): the log's integrity first; then, per arm, the legs and controls from the raw values the program prints, the verdict re-derived from those raw values with the program's own rules, and only then compared with the printed VERDICT line. I read the whole log and the whole source (header, helpers, every verdict routine, every engine) before deriving. Every number below was produced by `bv04_rederive.py` or `integrity.py` (scratchpad `a2/`, named under CLAIMS in the report) or is a printed integer cited by line.

Log (cited `L<n>`): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-160306.log` (147 lines in the file).
Program (cited `S<n>`): `.../campaigns/2026-12-from-chip-bench/tests/test-bv-04a-hub-fifo.spin2` (2,329 lines). Unchanged since `19258cef`: `git diff --stat 19258cef HEAD` over `tests/` lists only the BV-15 source; `git status --short` over `tests/` is empty.
Registers: VO-J-094 (arm P) and VO-J-115 (U), -119 (M), -120 (T), -121 (R), -122 (K), -125 (L), all OPEN (`VERIFICATION-OPPORTUNITIES.md:147, :168, :172-:175, :178`). Hints are named only as registry rows; no hint's number is cited here, as agreement or otherwise.

## 0. Binary, board, run, log integrity

| Item | Value |
|---|---|
| Run | Group A, bare board, nothing attached, headless runner 2026-12-15 16:03:06 (L1, L8-L12); `pnut-term-ts` v1.1.4 (L2); `pnut-ts` v1.55.13 (`run-summary.md:144`); PropPlug `P6yh4spg` (L10) |
| Binary | `build/test-bv-04a-hub-fifo.bin`, 28,471 bytes (`run-summary.md:163`). Container file `bench/build/test-bv-04a-hub-fifo.bin`: 28,471 bytes, mtime 2026-12-15 16:02, SHA-256 `235cd464fa122559dc4f7b36f10935d412b21ae1f260012b1535fdff5924a6e0`. The log carries no hash; the tie is name, size and mtime. I did not rebuild it. |
| Board | P2 Edge/Eval, Rev C silicon, N = 1, 200 MHz from the 20 MHz crystal: from the dispatch, not from the log |
| Download and end | download completed (L19); `=== END ===` at L143 (L144 the runner's detection); exit 0, END found, PASS (`run-summary.md:183`) |

### 0.1 Log integrity (S:71-S:74)

`integrity.py`: title line `=== BV-04a ...` L21; closing line `--- end of report: 121 lines above ---` L142, present and whole; `=== END ===` L143 directly after. Report lines L21 to L141 inclusive: 121. N = 121 equals the count. No blank or un-timestamped line inside the report; no timestamp decreases; no `[CUT]`. The only `FAILED` line is L82 (arm R's + leg) and the only `NO VERDICT -` line is L84 (arm R). **Not LOG TAIL LOST.** The program's estimate was "about 122 lines" (S:270).

## 1. Summary

| Arm | Verdict (re-derived) | Printed verdict agrees | VOID | VO / hint row |
|---|---|---|---|---|
| P | LINEAR: GETPTR - B = 4k for k = 14..21 in 5 of 5 runs (56 60 64 68 72 76 80 84) | yes | no | VO-J-094 |
| U, u = 1 | END-OF-BLOCK-TO-BASE (3 of 3 runs) | yes | no | VO-J-115 (hint g4 4) |
| U, u = 2 | END-OF-BLOCK-TO-BASE (3 of 3) | yes | no | VO-J-115 |
| U, u = 3 | END-OF-BLOCK-TO-BASE (3 of 3) | yes | no | VO-J-115 |
| T | TAKES-NOTHING (early read zero in 24 of 24; next two reads longs 0 and 1) | yes | no | VO-J-120 (hint g3 24) |
| R | NO VERDICT (+ leg FAILED) | yes (NO VERDICT) | **yes** | VO-J-121 (hint g1 hub_fifo) |
| K, u = 1 | LONGER-EVERY-PHASE (+1 clock at all 8 k), data AS-ADDRESSED | yes | no | VO-J-122 (hint g2 2) |
| K, u = 2 | LONGER-EVERY-PHASE (+1 at all 8 k), AS-ADDRESSED | yes | no | VO-J-122 |
| K, u = 3 | LONGER-EVERY-PHASE (+1 at all 8 k), AS-ADDRESSED | yes | no | VO-J-122 |
| L, L0 (read $1FC, block LUT to hub) | EVENT (c1, c2) = (1, 0) | yes | no | VO-J-125 (hint g4 25) |
| L, L1 (read $1FF, same block) | EVENT | yes | no | VO-J-125 |
| L, L2 (read $1FC, 6-long block $1FA..$1FF) | EVENT | yes | no | VO-J-125 |
| L, L3 (write $1FC, block hub to LUT) | EVENT | yes | no | VO-J-125 |
| L, L4 (write $1FF, same block) | LATE-EVENT (0, 1) | yes | no | VO-J-125 |
| L, S1 and S2 (blocks at $100, sub-readings) | NO-EVENT, NO-EVENT | yes | no | VO-J-125 |
| M1 | TAKES-NOTHING (RFLONG returned 0, Z 1, GETPTR - W 0; next writes landed at W[0], W[1]) | yes | no | VO-J-119 (hint g5 18) |
| M2 | write NO-WRITE-SEEN; reads TAKES-NOTHING | yes | no | VO-J-119 |

Every re-derived verdict equals the printed one. One arm is VOID (R); its raw rows are printed and must not be read as NOT-DELAYED (section 6). Outside-class results: section 11.

## 2. Arm P, VO-J-094

**Inputs read.** B L35; - leg L36; arm runs L37-L41; legs L42-L44; verdict L45. Code S:822-S:922, engine S:1938-S:1976.

**Raw values** (`bv04_rederive.py`): B = $0000_64C0, 64-byte aligned. Arm runs 1..5 all print GETPTR - B after k = 14..21 reads: 56 60 64 68 72 76 80 84; read 17 returned $3C00_0000 (long 0: the data wrapped); FBW 1; before any read 0; raw after read 17 $0000_6504 = B + 68. The - leg (block count 0, last run): the same eight GETPTR - B values; read 17 returned $3C00_0010 (long 16); FBW 0.
- + leg (read k returns long (k - 1) mod 16 for k = 1..21, FBW set, every run): held (L42). The log prints read 17 only; the program checks all 21 reads.
- - leg (block count 0: read k returns long k - 1, GETPTR = B + 4k for k = 1..21, FBW clear): held (L43).
- Control (block count 1, GETPTR = B + 4k for k = 1..15): held (L44). The log prints k = 14, 15 only.

**Re-derivation.** For k = 16..21 the printed GETPTR - B is 64 68 72 76 80 84 = 4k. The WRAPPED reading would be 4 (k mod 16) = 0 4 8 12 16 20. Every run reads the same values (5 of 5 identical). LINEAR. **Agrees with the printed verdict** (L45).

**Alternative paths** (S:100-S:102, plus mine). No leg tells "GETPTR counts bytes read" from "GETPTR reads 4k past B for another reason": the control's pre-wrap agreement cannot. The - leg extends XF-019 (RFVAR/RFVARS) to RFLONG: it held. The + leg is what shows the data did wrap (read 17 = long 0, FBW set) while GETPTR did not: the stream wrapped and the pointer did not. Block count 1 only (64 bytes), one start (B), fresh cog, RFLONG only.

## 3. Arm U, g4-4 (VO-J-115)

**Inputs read.** L47-L64; code S:927-S:1099, engine S:1981-S:2007.

**Raw values** (`bv04_rederive.py` tests every printed window against the four named patterns). + leg (block count 1 at B, last run): bytes 0 1 2 3; reads 60..67: 60 61 62 63 0 1 2 3; 76..79: 12 13 14 15; FBW 1; GETPTR - B 80 (L48). - legs (block count 0 at B + u, last run), u = 1..3: bytes u..u+79 in order, e.g. u 1: 1 2 3 4 / 61 .. 68 / 77 .. 80 (L49-L51). Arm runs (L52-L60), u = 1, 2, 3, three runs each, identical:

| u | reads 0..3 | reads 60..67 | reads 76..79 | FBW | GETPTR - B |
|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 61 62 63 0 1 2 3 4 | 13 14 15 16 | 1 | 81 |
| 2 | 2 3 4 5 | 62 63 0 1 2 3 4 5 | 14 15 16 17 | 1 | 82 |
| 3 | 3 4 5 6 | 63 0 1 2 3 4 5 6 | 15 16 17 18 | 1 | 83 |

- + leg (bytes 0..63, then 0..15): held (L61). - leg (bytes u..u+79 in order): held (L62). D2 line: every arm run reported after its 80th RFBYTE (L63).

**Re-derivation.** For each u the sixteen printed reads (0..3, 60..67, 76..79) equal (u + j) mod 64: END-OF-BLOCK-TO-BASE; each of the other three patterns (u..u+63 then u.. ; u..u+63 then 0.. ; no wrap) differs from it inside the printed windows, and the four patterns are pairwise distinct there for u = 1, 2, 3 (checked). The program classifies all 80 reads; the log shows 16 per run. **Agrees with the printed verdict** (L64).

**Observation outside the classes (printed, not classified by the program):** GETPTR - B after the 80 RFBYTEs is u + 80 for the wrapped runs (81, 82, 83) as for the unwrapped ones: again the start plus the bytes read (arm P's reading), here for byte reads and an unaligned start.

**Alternative paths** (S:115-S:118). A block count other than 1; a base not 64-byte aligned; the start phase in the hub rotation (not varied); RDFAST only (not WRFAST); RFBYTE only. The wrap lands at the aligned base B, and the first block ends at the aligned 64-byte boundary, not 64 bytes after the start.

## 4. Arm T, g3-24 remainder (VO-J-120)

**Inputs read.** L66-L73; code S:1104-S:1217, engine S:2014-S:2042.

**Raw values.** + leg (blocking RDFAST, three RFLONGs, last run): v0 $3C00_0000, v1 $3C00_0001, v2 $3C00_0002, GETPTR - B 12 (L67). - leg (no-wait RDFAST, WAITX #40, two RFLONGs): v1 $3C00_0000, v2 $3C00_0001, GETPTR - B 8 (L68). Arm (no-wait RDFAST, RFLONG at once, WAITX #40, RFLONG, RFLONG), last run: v0 $0000_0000, v1 $3C00_0000, v2 $3C00_0001, GETPTR - B 8 (L69). D2: the early read returned zero in 24 of 24 arm runs (3 runs x 8 hub phases; L72).
- + leg held (L70, every run and phase); - leg held (L71).

**Re-derivation.** After the early zero read the next two reads return longs 0 and 1, not 1 and 2, and GETPTR is B + 8 after two reads, as in the - leg that made no early read. The early read (zero in 24 of 24, so it came before the first long, S:128-S:131) took nothing: TAKES-NOTHING. The program asserts the same v1, v2 in all 24 arm runs; the log prints the last. **Agrees with the printed verdict** (L73).

**Alternative paths** (S:134-S:135). One early-read delay (an RFLONG with no instruction between), RFLONG only (not RFBYTE or RFWORD), block count 0, one buffer.

## 5. Arm K, g2-2 (VO-J-122)

**Inputs read.** L86-L96; code S:1350-S:1510, engine S:2105-S:2126.

**Raw values** (`bv04_rederive.py`). Run 1, clocks by k = 0..7: block at K+0: 31 30 29 28 27 26 25 24; K+1, K+2, K+3: 32 31 30 29 28 27 26 25 (each); K+4: 24 31 30 29 28 27 26 25 (L87-L91); data as addressed 1 for every u (L87-L91). One RDLONG: at K: 18 17 16 15 14 13 12 11; at K+1: 19 18 17 16 15 14 13 12 (L92-L93).
- + leg (the single at K+1 takes more clocks than at K at every k): +1 at all 8 k. Held (L94).
- - leg (the block at K+4 takes the same set of clocks as at K): sorted K+4 = sorted K = 24..31. Held (L95).

**Re-derivation.** K+u less K at k = 0..7 is 1 1 1 1 1 1 1 1 for u = 1, 2, 3; no shorter cell; data AS-ADDRESSED: LONGER-EVERY-PHASE x 3. Program checks every run's cells agree with run 1 and every long matches, so the printed run 1 stands for all three runs by its own check. **Agrees with the printed verdict** (L96).

**Alternative paths** (S:167-S:168). 12-long block only; K 32-byte aligned only; the extra clock is one per block, the same +1 as the single read's (EF-186), not one per long.

## 6. Arm R, g1 hub_fifo remainder (VO-J-121): VOID

**Inputs read.** L75-L84; code S:1222-S:1345, engine S:2059-S:2087.

**Raw values** (`bv04_rederive.py`, run 1; clocks GETCT to GETCT):

| Row | k = 0..7 |
|---|---|
| no RDFAST, single | 14 13 12 11 18 17 16 15 |
| late single (FIFO full, idle) | 16 15 14 13 12 11 18 17 |
| late block | 25 24 31 30 29 28 27 26 |
| block right after the RDFAST | 25 24 31 30 29 28 27 26 |

Single right after the RDFAST, k = 0..25: 16 15 14 13 12 11 18 17 repeated; minus the late single at k mod 8: 0 for all 26 (L76-L81).

**Legs.**
- **+ leg FAILED** (L82): the block right after the RDFAST must take longer than the late block at one k in 0..7 at least; it took exactly as long at all eight (differences 0 0 0 0 0 0 0 0). The arm cannot see the effect it is built to see.
- - leg held (L83): the late singles take the same set of clocks as no RDFAST (both {11..18}, the sequence rotated by two).

**Verdict.** The program withholds: NO VERDICT (L84), as its rule that a failed leg gives NO VERDICT requires (S:1318-S:1322). **I re-derive NO VERDICT and do not override it.** The zero differences for the single RDLONG right after the RDFAST (L81) are not a NOT-DELAYED reading: the D2 proof that the FIFO was contending (the + leg) is absent, so the zeros could mean "not delayed" or "the FIFO was no longer loading".

**VOID, likely rig cause (a hypothesis; the log does not show where the FIFO fill ended).** The + leg's premise is EF-143's effect, measured with the streamer pulling the FIFO at one long per 2 clocks, so the FIFO was never idle. Here the FIFO is read nowhere after the blocking RDFAST: it fills (cogs + 11 = 19 stages, `silicon-doc-text.txt:3015`) and stops, and RDFAST's blocking wait, WAITX k, GETCT and SETQ occupy about the same clocks as the fill, so by the time the block starts the FIFO may already be full and idle at every k = 0..7. A re-run would need a FIFO that is still loading when the access starts (for example a first-read-after-RDFAST at a delay that is itself measured, or a continuously pulled FIFO as in EF-143).

## 7. Arm L, g4-25 (VO-J-125)

**Inputs read.** L98-L121; code S:1515-S:1706, engine S:2143-S:2217.

**Raw values** (last run; (c0, c1, c2), c0 = SE1 before the action):

| Case | (c0, c1, c2) | Class |
|---|---|---|
| L0 SE1 on read of $1FC, SETQ2 #3 WRLONG $1FC (LUT to hub) | (0, 1, 0) | EVENT |
| L1 SE1 on read of $1FF, same block | (0, 1, 0) | EVENT |
| L2 SE1 on read of $1FC, SETQ2 #5 WRLONG $1FA | (0, 1, 0) | EVENT |
| L3 SE1 on write of $1FC, SETQ2 #3 RDLONG $1FC (hub to LUT) | (0, 1, 0) | EVENT |
| L4 SE1 on write of $1FF, same block | (0, 0, 1) | LATE-EVENT |
| + leg, one RDLUT $1FC | (0, 1, 0) | EVENT |
| + leg, one WRLUT $1FC | (0, 1, 0) | EVENT |
| - leg, one RDLUT $100 | (0, 0, 0) | NO-EVENT |
| - leg, one WRLUT $100 | (0, 0, 0) | NO-EVENT |
| S1 sub-reading, SETQ2 WRLONG $100 (LUT to hub) | (0, 0, 0) | NO-EVENT |
| S2 sub-reading, SETQ2 RDLONG $100 (hub to LUT) | (0, 0, 0) | NO-EVENT |

Re-derived classes equal the printed ones in all eleven cases (`bv04_rederive.py`); c0 = 0 in all. Legs, controls (c0 clear; every block of L0..L4 moved its longs, D2) all held (L109-L112). Verdict lines L113-L119; sides L120-L121 ("at these addresses the event follows the address", read and write side).

**Alternative paths** (S:206-S:208, plus mine). SE1 only. The one late class (L4) is for a write of **$1FF** by a block; the + leg's single write is at $1FC, no single access at $1FF was run, so a late event at $1FF may belong to the address, to a write at the last long of a block, or to a write at $1FF in general: not separated. The polling instant (c1 is the poll one instruction after the block) is fixed, so "late" means only "not set by then, set one poll later". Block counts 3 and 5 only. The LUT was this cog's own, no companion cog.

## 8. Arm M, g5-18 (VO-J-119)

**Inputs read.** L123-L141; code S:1785-S:1929, engine S:2240-S:2295.

**M1 raw values.** Three arm runs (L126-L128) identical: W[0..3] $1357_2461 $1357_2462 $7E00_0002 $7E00_0003; RFLONG value $0000_0000, Z 1; GETPTR - W 0. A1 ($1357_2461) lands at W[0], A2 at W[1]: TAKES-NOTHING. + leg (WRFAST, WFLONG X, A1, A2: W[0..2] = X, A1, A2) and - leg (WRFAST, NOP, WFLONG A1, A2: W[0..1] = A1, A2) held (L134, L135; values L124, L125).
**M2 raw values.** Three arm runs (L131-L133) identical: R[0..2] $3C00_0000 $3C00_0001 $3C00_0002; A3 at R[-1] W[-1] (found in neither); v1 $3C00_0000, v2 $3C00_0001; GETPTR - R 8. + leg (WRFAST R, WFLONG A3: A3 at R[0]) held (L136; L129 shows R[0] = $1357_2463); - leg (RDFAST, NOP, two RFLONGs: R[0], R[1], A3 nowhere) held (L137; L130). Control (every arm run reported) held (L138). D2: M2 runs that reported after their WFLONG: 3; the scan covered R's 96 longs and W's 16 and found the + leg's write (L140).

**Re-derivation.** M1: idx(A1) = 0 and W[1] = A2 in 3 of 3: TAKES-NOTHING; the RFLONG's value, Z and GETPTR agree across the three. M2: write class NO-WRITE-SEEN in 3 of 3; reads v1, v2 = longs 0, 1 in 3 of 3: TAKES-NOTHING. **Both agree with the printed verdicts** (L139, L141).

**Alternative paths.** NO-WRITE-SEEN reads only R's 96 longs and W's 16 (the printed verdict says "not excluded: a write outside R and W"); the + leg proves the scan sees a write that lands. **Log-reading hazard:** the M1 + leg and - leg lines (L124, L125) and the M2 + leg line (L129) print `RFLONG value`, `Z`, `GETPTR - W` or `v1`, `v2`, `GETPTR - R` fields of engines that never ran those instructions: `Z 0`, `GETPTR - W -26240` (L124, L125), `v1 $0000_0000, v2 $0000_0000`, `GETPTR - R -25792` (L129) are unwritten zeros, not readings.

## 9. VOID list

| Arm | Cause |
|---|---|
| R (VO-J-121) | + leg FAILED: the block right after the blocking RDFAST took exactly the late block's clocks at all 8 phases (differences all 0), so the rig did not show the FIFO contending. Likely rig cause: the FIFO, never read after RDFAST, had finished loading by the time the access began (hypothesis, section 6); a re-run needs a contending FIFO. |

## 10. EF candidates (one line each, at their strength; not entries)

1. (P) After `RDFAST` block count 1 at a 64-byte-aligned B, with `RFLONG` k times and `GETPTR` after each: GETPTR = B + 4k for k up to 21 (past the wrap: read 17 returned long 0 and FBW set), the same with block count 0; 5 runs, GETPTR is not the next unread long's address after a wrap. Disagrees with the served `getptr.yaml:20` wording after a wrap; silent Silicon Doc.
2. (U) `RDFAST` block count 1 at B + u (u = 1..3) then 80 `RFBYTE`: byte j reads offset (u + j) mod 64 from the aligned base B, in the 16 reads printed per run (the program checks all 80), 3 runs per u; GETPTR - B = u + 80 afterwards; FBW set.
3. (T) A no-wait `RDFAST` then `RFLONG` at once returns zero (24 of 24, 8 hub phases) and takes no long: two `RFLONG` after a 42-clock wait return longs 0 and 1 and GETPTR - B is 8; `RFLONG` only, block count 0.
4. (K) A 12-long `SETQ` block `RDLONG` at K + u (u = 1..3, K 32-byte aligned) takes exactly 1 clock more than at K at each of the eight hub phases, and returns the unaligned longs as addressed; 3 runs.
5. (L) A `SETQ2` block over LUT $1FC..$1FF (and a 6-long block over $1FA..$1FF) raises SE1 at the first poll when the event is a read of $1FC or $1FF (LUT to hub) or a write of $1FC (hub to LUT); raised at the second poll for a write of $1FF; a block over $100..$103 raises none (read and write side); single `RDLUT`/`WRLUT` of $1FC raise it at the first poll; 3 runs.
6. (M1) After `WRFAST #0,W`: `RFLONG` returns 0 at once (Z 1), GETPTR - W stays 0, and the next two `WFLONG` land at W[0], W[1]; 3 runs. (M2) After `RDFAST #0,R`: a `WFLONG` writes nothing found in R's 96 longs or W's 16; the next two `RFLONG` return R[0], R[1] and GETPTR - R is 8; 3 runs.

No candidate from arm R.

## 11. Results matching no pre-registered outcome, or outside every class

- Arm P and arm U: GETPTR counts the bytes read past the wrap (sections 2, 3). Arm U's is printed without a class.
- Arm L: L4's late event could belong to the $1FF address, not the block (section 7).
- Arm M: unwritten zeros printed in the leg lines (section 8).
- Arm R: raw rows with no class (section 6).
Nothing in the log is a result no class can hold. No outcome is fitted.

## 12. Unsure

- Arm R's rig cause is a hypothesis; the log does not show when the FIFO finished loading.
- The first reader sees printed windows, not every read (arm U's 16 of 80 reads, arm P's k = 14..21, arm K's run 1); the programs' own cross-run checks stand for the rest.
- Binary hash is of the container copy, not of a rebuild.
