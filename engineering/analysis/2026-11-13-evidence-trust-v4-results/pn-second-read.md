# P-N Visit 4 — second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `campaigns/2026-11-evidence-trust/tests/logs/debug_261113-154722.log` (git-ignored; 1,918 lines, 545,383 bytes; L = line),
program `test-evidence-trust-pn-filter-lag-wrap-order.spin2` (S = line, commit 9825e495), design
`engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pn-design.md` §V4 (D§) with `pn-v4-plan.py` and
`pn-review-v4-1.md`. Context only: accepted EF-225 … EF-228 and the Visit-2 `pn-second-read.md` (format model). Load 2 of
Visit 4.

**Order kept.** This is Part A only. I wrote it from the program, the design and its review, the prior EFs and the raw log.
I did not open `pn-analysis.md`. (I ran `ls` on this folder and saw only `pm-analysis.md`; `pn-analysis.md` was not there.)
Part B is not written; it is for a later round.

**Scripts.** All in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/v4pn2/`,
run as `python3 -I <script> <args>`. Nothing is imported from or read in another scratch folder, and none reads a printed
verdict line to get a result.
- `a1.py <log> runs.pkl` parses the 1,586 RAW lines; reads timestamps; rebuilds the plan from V4.3; re-implements CAR
  (S1280-1322) and CW (S1324-1365); recomputes every lag, the frame quantities, SRC VS REF, and the c fit from filt0 taps 1..7.
- `a2.py runs.pkl` judges every SWEEP and LONG set against the fitted model (the V4.5 FITS rule), computes for each set the
  set of constants c' = c + d that fit every edge, the wrap pair alone, LONG vs filt0, FT vs LAD, and the controls.
- `a3.py <log> runs.pkl` places the RAW and report lines, lists every non-result word, compares the interim lines with the
  final, and prints the cells that EF-225 and D§V4.7 quote.
- `a4.py runs.pkl` tests each set against the model lag *quantised* at one grid offset (an unregistered strengthening, A3).
- Build: `pnut-ts -d` on a copy in `…/v4pn2/build/` (`pn.spin2` → `pn.bin`).

---

## Part A — re-derived from the raw log

### A0. Identity, run count, gaps, words

| Item | Check | Result |
|---|---|---|
| Binary | `pnut-ts -d` v1.55.12 on a copy of the committed source (`git status` clean on it, last changed 9825e495): exit 0, **28,454 bytes**, sha256 `e586d0486f37ae38e1c296566952ab6667918b384030520a66e0d7e1bceec770`. The container `tests/…wrap-order.bin` has the same sha256. L14 `Size: 28454 bytes`, `Modified: 2026-11-13T19:52:41.079Z`; the container's mtime is 12:52:41.078 −0700 = 19:52:41.078Z (1 ms). The log carries no hash: the link is size + mtime | pass |
| Header | L20-L31: title, PINS, MODEL (L22 = D§V4.1), applicability (L24), gate list, vocabulary, WORDS, CERT passed | pass |
| Runs | `a1.py`: 1,586 RAW lines parsed, 0 unparsed, indices 0..1585 contiguous. Groups in order CTLT 18 (#0-17), NIB 4 (#18-21), CTLP 10 (#22-31), SEL 8 (#32-39), LAD 568 (#40-607), FT 228 (#608-835), SWEEP 110 (#836-945), LONG 640 (#946-1585) = V4.3 (18/4/10/8/568/228/110/640) | pass |
| Plan identity | My plan from V4.3 alone (taps, lengths, phases, K, xs, repetitions; wrap pair at x = c + δ = 10 from my own fit, A1) matches the cell identity (group, f, L, T, ph, i, K, xs, r) of **all 1,586** RAW lines: 0 mismatches. The wrap pair phases (P/2 − 10, P/2 − 9) are as planned | pass |
| Placement | RAW #0-#1425 are L33-L1459 with one other line between them: `WRAP PLAN … x = 10` at **L869**, after #835 (L868) and before the first SWEEP run #836 (L870). Interim report L1460-L1599; tap-22 RAW #1426-#1585 L1600-L1759 (160 lines, none other between); final report L1760-L1915; `END` L1915, `<END_SESSION>` L1916 | pass |
| Gaps | All 1,904 timestamped lines read (the other 14 are the logger's banner and blank lines). **No gap over 10 s.** Largest 0.958 s at L15→L16 (the download); inside the program 0.905 s (tap-22 runs, e.g. L1674→L1675). Interim report 6.8 s (L1461 15:48:08.502 → L1599 15:48:15.284); final report 9.2 s (L1760 15:49:50.380 → L1913 15:49:59.560) | pass |
| Time | Load OK 15:47:23.241; first RAW 15:47:23.302; RAW #1585 15:49:50.379; END 15:49:59.576. Tap-22 arm 15:48:15.284 → 15:49:50.379 = 95.1 s (D§V4.6: 94.6 s). Load to END 156.3 s (D§V4.6: about 150 s) | as expected |
| Size | 1,918 lines, 545 KB against D§V4.6's "about 1,950 lines and 530 KB" | as expected |
| HUNG / CAR / CW | 0 `HUNG` in any RAW line; 0 `CAR FAIL`; 0 `CW FAIL`. My CAR (every clause of S1280-1322, with `cnt` and H rebuilt from the plan) equals the printed CAR on all 1,586 runs, and passes on all 1,586. My CW (hw, fx, nco decoded per S1324-1365) equals the printed CW on all 1,586, and passes on all 1,586 | pass |
| Printed vs recomputed | every printed lag = ((FX >> 1) − (REF >> 1)) · K on every edge of every run (`a1.py`); `psi` = (ph + δ) mod 2^T on all 1,568 timed runs | pass |

**Every non-result word is explained.** `a3.py` lists every occurrence of the V4.5 non-result vocabulary and the program's
failure words in the non-RAW lines:
- `NO READING`, `WITHHELD`, `OTHER`, `DIFFERS`, `VARIES`, `FAIL`, `INCONSISTENT`, `OUT OF BAND`, `PART OF`, `OUTSIDE` occur
  **only** in the header's vocabulary lines L26-L28.
- `HUNG` occurs only as `0 HUNG` (L1461, L1761); `plan errors 0` (both).
- Counters that could carry a non-result are 0 in every line that prints them: `no reading` 0 (107 occurrences), `differ` 0
  (57), `CAR failed` 0 (66), `off` 0 (50), `out of band` 0 (14), `another c` 0 (14).
- No `NO PREDICTION`, no `NOT` verdict, no `READS ANOTHER FILTER` anywhere. No RAW line carries `HUNG`, `CAR FAIL` or `CW FAIL`.
So the log holds no non-result.

**Interim vs final.** Of the 140 interim lines (L1460-L1599), 132 are identical in text, after the `INTERIM ` prefix is
removed, to a line of the final report. The 8 that are not identical carry the run counts (1,426 / 1,408 instead of 1,586 /
1,568), the banner, the gates banner and the LONG header "taps 10, 14, 19 (tap 22 not yet run)". The only `INTERIM` text
is on L1460-L1599. The final report also has 21 lines with no identical interim line (its own banner, counts, tap 22, RESTORE, GATES, END). The session was not
lost, so the **FINAL REPORT is the record**; the interim agrees with it everywhere it overlaps.

### A1. The model constant, fitted from taps 1..7 only

For tap T, P = 2^T, N flip-flops, each edge of each filt0 LAD cell (L40-607 region; 568 cells, 4 edges each), I used
D = lag − (N − 1)·P − 2 and implied c_T = (P/2 − ψ − D) mod P, with ψ the printed `psi` (g mod P, and = (φ + δ) mod P, checked).

| Tap | cells | edges out of band | implied c mod 2^T (every edge) | lag range per N | = (N−1)·P + 2 … N·P + 1 ? |
|---|---|---|---|---|---|
| 1 | 8 | 0 | 0 (32 of 32 edges) | 4..5 / 6..7 / 10..11 / 16..17 | exactly, 2 of 2 phases |
| 2 | 16 | 0 | 0 mod 4 (64) | 6..9 / 10..13 / 18..21 / 30..33 | exactly, 4 of 4 |
| 3 | 32 | 0 | 4 mod 8 (128) | 10..17 / 18..25 / 34..41 / 58..65 | exactly, 8 of 8 |
| 4 | 64 | 0 | 4 mod 16 (256) | 18..33 / 34..49 / 66..81 / 114..129 | exactly, 16 of 16 |
| 5 | 64 | 0 | 4 mod 32 (256) | 34..65 (N 2), 226..257 (N 8) | exactly, 32 of 32 |
| 6 | 128 | 0 | 4 mod 64 (512) | 66..129, 450..513 | exactly, 64 of 64 |
| 7 | 256 | 0 | 4 mod 128 (1,024) | 130..257, 898..1025 | exactly, 128 of 128 |

Cell counts per tap equal `lad_nl(t)·2^t` (8, 16, 32, 64, 64, 128, 256). Every tap gives one c, and the seven values
agree mod the smaller period for all 21 pairs; the only c in −64..63 with c mod 128 = 4 is **c = 4**. With δ = g − target = 6
in all 1,568 timed runs, **c + δ = 10 in the target frame**, and the wrap pair's x = 10 (L869) equals it. The taps-1..7
band is filled exactly at every phase, so taps 5-7 now carry every phase at L0 and L3 (EF-225 had eleven).

This is the form pre-registered in D§V4.1, and it makes the per-tap constants e_T = (2^(T−1) − 10) mod 2^T = 1, 0, 2, 14, 6,
22, 54 for T = 1..7 (`a3.py`), which are EF-225's e_T value for value. The raw cells EF-225 quotes also reproduce:
RAW #139 / #154 (LAD L0 T4 ph0 / ph15) read 32 / 33 here, #324 / #329 (L3 T7 ph0 / ph64) 952 / 1016. This is an
**unregistered cross-visit comparison** (D§V4.1 registers none; it is recorded for the analysis, not as a verdict).

### A2. Cell verdicts at taps 8..22 against D§V4.5

c = 4 comes only from A1 (the LAD ladder). I judge each SWEEP and LONG set by the registered rule: every edge of every
cell within one sample K of the model, the wrap pair included, every cell with CAR. Each cell has 2 edges (one rise, one
fall) and the rise and the fall lags are equal in all 750 SWEEP / LONG runs (`a2.py`).

**SWEEP, filt0, 2 flip-flops, 10 cells each** (L1834-L1855 print the same):

| Tap | K | fit / off | largest \|lag − model\| | wrap pair lag − model (i8, i9) | verdict |
|---|---|---|---|---|---|
| 8 | 2 | 10 / 0 | 1 | 0, −1 | FITS |
| 9 | 4 | 10 / 0 | 2 | +2, −1 | FITS |
| 11 | 16 | 10 / 0 | 8 | −2, −1 | FITS |
| 12 | 32 | 10 / 0 | 24 | −2, −1 | FITS |
| 13 | 64 | 10 / 0 | 56 | −2, −1 | FITS |
| 15 | 256 | 10 / 0 | 248 | −2, −1 | FITS |
| 16 | 512 | 10 / 0 | 504 | −2, −1 | FITS |
| 17 | 1,024 | 10 / 0 | 1,016 | −2, −1 | FITS |
| 18 | 2,048 | 10 / 0 | 2,040 | −2, −1 | FITS |
| 20 | 8,192 | 10 / 0 | 8,184 | −2, −1 | FITS |
| 21 | 16,384 | 10 / 0 | 16,376 | −2, −1 | FITS |

**LONG, 40 cells each (L0..L3 × 10 phases), every filter** (16 sets, L1857-L1912 print the same):

| Tap | K | filt0 / filt1 / filt2 / filt3 fit / off | largest \|lag − model\| | wrap pair, all four lengths (i8, i9) | verdict |
|---|---|---|---|---|---|
| 10 | 8 | 40 / 0 each | 6 | +6, −1 | FITS ×4 |
| 14 | 128 | 40 / 0 each | 120 | −2, −1 | FITS ×4 |
| 19 | 4,096 | 40 / 0 each | 4,088 | −2, −1 | FITS ×4 |
| 22 | 32,768 | 40 / 0 each | 32,760 | −2, −1 | FITS ×4 |

- At the eight spread phases the offset from the model is one value per tap: 0 (tap 10), −120 (14), −4,088 (19), −32,760
  (22), the same for all four lengths and all four filters. That is the floor of the model to a multiple of K, so the model
  value is not repeated; the spread phases fix c only to within K.
- **c to the clock.** For each set I computed every shift d such that c' = c + d keeps every edge within one sample
  (`a2.py`). The sets of d: the 8 spread phases alone allow d from −7 to about +2K; the wrap pair alone allows **d = 0 only**
  at every tap 8..22 (index 8 alone allows d from about −K up to 0, index 9 alone from 0 up to about +K; the exact ends differ by the quantisation at each tap, and the intersection is {0}). So c = 4 holds
  at the clock at every tap 8..22, for filt0 and for filt1..filt3 at tap 10, 14, 19, 22. The c ± 128 alternative is
  excluded by the wrap pair at every tap; the program's c ± 128 sub-reading has no off cell to start from.
- **The P/2 term.** Dropping it fits only with c' = c − 2^(T−1) (printed by `a2.py`: −124 at tap 8 … −2,097,148 at tap 22),
  a different constant at every tap, so one c for all taps requires the P/2 term. In the sense of D§V4.2 the "no P/2 term"
  alternative reads OTHER, and the sets read FITS.
- **The prediction was prospective.** c was fixed from the ladder in this load, the wrap pair was placed at x = c + δ before
  any tap-≥8 run (L869), and 15 taps (8..22, all of them) were then judged without refitting. The Visit-2 post-hoc form is
  therefore confirmed, not merely refitted.

**Verdicts per V4.5 line (re-derived):** LAD tap T (T = 1..7) MODEL HOLDS, c = 4 mod 2^T; BAND at every tap and length
FILLS THE BAND (N = 2, 3, 5, 8 at taps 1-4; 2 and 8 at taps 5-7; ranges in A1); MODEL taps 1..7 HOLDS, c = 4; CFIX PASSED;
SWEEP taps 8, 9, 11, 12, 13, 15, 16, 17, 18, 20, 21 FITS THE MODEL; LONG taps 10, 14, 19, 22 filt0..filt3 FITS THE MODEL
(16 of 16).

### A3. Exact check (unregistered strengthening)

FITS only claims |lag − model| < K. Each lag is K · (j_FX − j_REF), so I also asked whether the model lag, quantised at one
grid offset ρ (REF edge ρ clocks after a sample instant, 0 ≤ ρ < K), reproduces **every edge of every cell in a set
exactly** (`a4.py`):
- Every one of the 11 SWEEP sets and 16 LONG sets has a ρ that does: ρ = 1 (tap 8), 3 (tap 9), 7 (tap 10), and 1..8 at taps
  ≥ 11. One value, ρ ≡ 7 (mod K), serves every tap and every set.
- Tap 22 filt0 (40 cells), with c' = c + d: d = ±1, ±2, ±128, +4,096 each reproduce 0 of the 32,768 ρ, and d = 0 reproduces 8.
So the model with c = 4 predicts every long-tap lag exactly once the sample grid is applied, and the 40-cell set separates c
by one clock. This is my own check and is not a registered reading; it supports the FITS verdicts and adds no verdict.

### A4. LONG vs filt0, and FT

- **LONG vs filt0** (same length and phase, within one sample K): filt1, filt2, filt3 at taps 10, 14, 19, 22, 40 cells each
  (12 sets) → differ 0, and the largest |lag(filt r) − lag(filt0)| is **0** in every set: the lags are identical, not merely
  within one sample. SAME AS FILT0 ×12.
- **FT** (filt r vs the LAD filt0 cell of the same length and phase, K = 1, exact): filt1, filt2, filt3 × taps 1, 2, 4, 5, 6,
  7 × L0, L3: 76 cells per filter (4 + 8 at taps 1, 2: every phase; 16 each at taps 4-7: eight phases j·P/8), 228 in all,
  4 edges each → differ 0 in all. SAME AS FILT0 ×18.
- Filt2 at L2/T19 and filt3 at L3/T22 (their Table 30 settings) are among the LONG cells, set by explicit HUBSET. Filt1 at its
  Table 30 setting (3 flip-flops, tap 5) was **not** run: FT has L0 and L3 only.
- **Controls re-derived.** CTLT: 15 runs, unfiltered 0, filt0 tap 0 with 2/3/5/8 ff → 3/4/6/9 on all 10 edges (L33-L53).
  CTLP: 10 runs → same on 4 edges. NIB: every REF and FX edge moves +1 sample per clock of lead (4 of 4). SEL: r = 0..3, 2
  runs each, all lags 3. CTLT3: S = {34..41} (LAD tap 3, 5 ff, 8 phases, rise and fall); construction T tap 3, 5 ff (#15-#17)
  reads **35** on all edges, in S; EF-095's 37 is in S. (Visit 2's construction T read 41, EF-095's 37: three loads, three
  values in S. The phase of construction T is not controlled, as D§10 registered.)

### A5. Frame readings (gate nothing; re-derived)

Over the 1,568 construction-P runs, all with CAR:
- **GPH.** g − (target of the last rise) = **6** in 1,568 of 1,568. The model's ψ is g mod 2^T and c + 6 is c in the target
  frame.
- **FALL FRAME.** g_f − (target of the last fall) = **6** in 1,568 of 1,568: a GETCT directly after DRVL reads the same
  frame as after DRVH. This is a statement about the two instruction pairs, measured; it is not a measurement of where the
  pin edge sits.
- **XINIT FRAME.** tr − tx − xlead = **−6** in 1,568 of 1,568, at every K and every xs.
- **SRC VS REF.** At K = 1, over every edge of every construction-P run (3,272 edges): SRC's own-IN sample − REF's sample
  (relative −1) = 0 on 3,272 of 3,272, direction differs on 0. The relative route adds no clock at one sample per clock.

### A6. Printed lines against the re-derivation

Every gate and reading line of the final report (L1762-L1915) equals the re-derivation: the gate counts (1,586 / 1,568 /
CTLT 15 / CTLP 10 / SEL 4 × 2), c = 4 (c mod 128 = 4; target frame 10), each LAD and BAND line (ranges in A1), the 18 FT
lines (4, 8, 16, 16, 16, 16 cells), the 11 SWEEP and 16 LONG fit lines (cells 10 / 40, `largest |lag − model|` as in A2),
the 12 vs-filt0 lines, the three frame lines and `GATES … SEL 1111 … CFIX 1`. I found no label defect, no unreachable
branch taken, and no reading outside the V4.5 set. The program's `RESTORE` line (L1913) is a program action, not a reading.

### A7. Verdicts per question

1. **Does the single-constant model hold at taps 8..22?** Yes. SWEEP taps 8, 9, 11-13, 15-18, 20, 21 (N = 2) and LONG taps
   10, 14, 19, 22 (N = 2, 3, 5, 8) FIT, with c = 4 from taps 1..7, fixed to the clock by the wrap pair at every tap.
2. **Taps 10, 14, 19, 22, every filter and length:** FITS THE MODEL in all 16 sets (640 cells), both edges; filt1..filt3 are
   identical to filt0 (differ 0, largest difference 0).
3. **Is the Visit-2 INCONSISTENT reading explained?** The single-e form fails and the form with the P/2 term holds (A1, A2):
   e_T = (2^(T−1) − 10) mod 2^T in the target frame, the same seven values EF-225 reported. The rig's c, once the frame is
   fixed, is one integer.
4. **FT beyond taps 0 and 3:** filt1..filt3 = filt0 cell for cell at taps 1, 2, 4-7 (L0, L3).
5. **Frame:** δ = 6, the fall frame is the rise's, tr − tx − xlead = −6, SRC and REF share a sample (A5).
6. **Gates and non-results:** every gate passes; no HUNG, no CAR or CW failure, no non-result word (A0).

### A8. Proposed EF claims, in scope terms

(Numbers are placeholders; the arbiter assigns them.)

**EF-NNN(a) — extends and partly supersedes EF-225 (characterisation).**
In streamer pin capture, a filt0 of N = 2, 3, 5 or 8 flip-flops at timing tap T delays its lane against an unfiltered lane
by (N − 1)·2^T + ((2^(T−1) − c − ψ) mod 2^T) + 2 clocks, with ψ = g mod 2^T, g the value of a GETCT executed from cog RAM as
the instruction right after the DRVH that makes the edge (`drvh #pin` / `getct x`), and c = 4 in that frame (g reads the
WAITCT1 target + 6, so c + 6 = 10 in the target frame). The delay is the same for the rising and the falling edge.
- *Tested:* taps 1..7 at every phase (N = 2, 3, 5, 8 at taps 1-4; 2 and 8 at taps 5-7); taps 8, 9, 11-13, 15-18, 20, 21 at
  N = 2 (the eight phases j·P/8 and the wrap pair), taps 10, 14, 19, 22 at N = 2, 3, 5, 8 (same ten phases). Every edge
  within one sample of the model (K = 2^(T−7) clocks above tap 7); the wrap pair fixes c to the clock; c is one value, the
  same at every tap 1..22. The same holds for filt1..filt3 at taps 10, 14, 19, 22 (EF-NNN(b)).
- *Relation to EF-225:* its per-tap e_T = 1, 0, 2, 14, 6, 22, 54 are reproduced as e_T = (2^(T−1) − 10) mod 2^T; its cross-tap
  statement "no single e for all seven taps" is **superseded** (the single-e form was the design's reading; the form with the
  P/2 term holds across taps, prospectively). Its "not tested: taps 8-31 with a model verdict" now holds for taps 23-31
  only; its "phases other than the eleven at taps 5-7" is filled at L0 and L3 (L1, L2 at taps 5-7 keep EF-225's eleven
  phases). Nothing in EF-225's observations is contradicted. EF-225 is not edited.
- *Applicability / not tested:* Rev C P2, one board, bare Edge, 200 MHz, `pnut-ts` v1.55.12 `-d`, `.bin` 28,454 B sha256
  `e586d048…`, RAM load. The formula applies to a clock-aligned source (an edge the cog makes with DRVH/DRVL at a CT it can
  read); ψ was measured with the GETCT executing from cog RAM as the very next instruction. Hub execution, Spin2
  `pinhigh()`/`getct()`, a GETCT that is not the next instruction, taps 23-31, lengths 3 and 5 at taps 5-7 (EF-225's eleven
  phases only), lengths 3, 5, 8 at the SWEEP taps, the B input, a smart-pin mode on the pin, other capture modes, edges that
  are not clock-aligned (only the band (N−1)·P + 2 .. N·P + 1 applies there), the absolute CT of the shift instant, other
  boards and clocks. c includes the path from the CT target to the pin and into the filter.
- *Not asserted:* a mechanism. The P/2 term is consistent with one shift event per 2^T clocks at a fixed CT phase; the run
  does not show which CT bit or transition, and the rig's frame includes the DRVH-to-pin path.

**EF-NNN(b) — extends EF-226 and EF-227's coverage (characterisation).**
filt1, filt2 and filt3 delay a streamer-captured lane exactly as filt0 does, edge for edge: at taps 1, 2, 4, 5, 6, 7 with 2 and
8 flip-flops (228 cells, K = 1, every phase at taps 1-2, eight phases at taps 4-7; differ 0), and at taps 10, 14, 19, 22 with
2, 3, 5 and 8 flip-flops at ten phases each (480 cells, both edges, largest difference 0 clocks), each also fitting the
model of EF-NNN(a).
- *Relation:* EF-226's "not tested: filt1..3 at every tap other than 0 and 3" is **partly superseded** (taps 1, 2, 4-7 at
  L0 and L3; 10, 14, 19, 22 at all lengths). EF-227's as-found = Table 30 stays as it is; the Table 30 settings for filt2
  (L2, tap 19) and filt3 (L3, tap 22) are among the LONG cells with explicit HUBSET, so this extends the *delay* at those
  settings, not the as-found state.
- *Not tested:* filt1 at its Table 30 setting (L1, tap 5); filt1..3 at taps 8-9, 11-13, 15-18, 20-21 and 23-31; all four
  filters on different pins at once (only P34 selected a filter); lengths other than the two (FT) or four (LONG) listed.

**EF-NNN(c) — new, low weight (characterisation, rig frame).** With the cog-RAM sequence WAITCT1 → DRVH / DRVL → GETCT, the
GETCT in the next slot reads the WAITCT1 target + 6 clocks after both the DRVH and the DRVL (1,568 of 1,568 construction-P
runs, taps 0-22), and the streamer's relative −1 A-lane of a neighbouring pin samples the same level at the same sample as
the source pin's own-IN lane on 3,272 of 3,272 edges (one sample per clock). The arbiter may fold the first half into
EF-NNN(a)'s Applicability and drop the second.

**Not EF-able:** the ρ exact-quantisation check (A3, mine, unregistered); the Visit-2 raw-lag reproduction (A1, an
unregistered cross-visit comparison); construction-T's 35 (a control observation inside the registered set); the time and
size figures (A0).

---

## Part B — ruling on the first read (`pn-analysis.md`), written after Part A

I opened `pn-analysis.md` only after Part A was final. I re-checked the draft's numbers with one more script
(`v4pn2/a5.py`, same scratch folder) and against `a1.py`–`a4.py`. Section references (§n) are the draft's.

### B0. Disclosure correction to Part A (mine)

Part A's section D lists what I read before scripting and omits one thing. Before I wrote `a1.py` I had read the
**final report, L1760-L1919** (in one chunk, while reading the log in parts), and L1-L45 and L1460-L1462. So I knew c = 4,
δ = 6 and that every set read FITS before I derived them. My scripts do not read any printed verdict (they parse RAW
lines only and recompute), and the derivation is mine, but the second read is blind to definitions only, not to the
printed outcome. The first read's disclosure (§7) is stricter than mine. Nothing in Part A depends on the omission, but
the reader should weigh it.

### B1. Overall

**Every verdict agrees.** Gates, the 11 SWEEP and 16 LONG fits, 12 LONG-vs-filt0, 18 FT, LAD ×7, BAND ×22, MODEL, the
three frame readings and the controls are the same in both reads, cell for cell (I compared the draft's §1, §2.1-§2.7, §3).
Checked numbers agree: plan and line placement (§0: SWEEP L870-L979, LONG tap 22 L1600-L1759, RAW #835 L868, WRAP PLAN L869);
the interim-against-final comparison (140 lines, the same 8 not identical); c = 4 and c + δ = 10; e_T = 1, 0, 2, 14, 6, 22,
54; the spread-phase windows (3 values at tap 8, 65,535 at tap 22 equal my (−1..1) and (−7..−1) ∪ (0..65,527)); the unique
c' = 4 at all 15 taps; the draft's alternative counts at tap 10 and tap 22 (c ± 1: 4 of 40, the wrap cell; c + 128: 40 / 4 of
40; c − 128: 40 / 36 of 40), which I recomputed in `a5.py` and which equal it; the largest |lag − model| per tap; and the
hand-traced rows (#69 L102, #544 L577, #948 L982, #1370 L1404, #1464 L1638, #1580 L1754).

### B2. Disagreements and changes

| # | Item | Ruling |
|---|---|---|
| 1 | §0 Timing and §7 unexplained 3: "tap 22 = 101.9 s, about 7 % over the estimate (94.6 s)" | **DISAGREE: the number is wrong, so the item is not an observation.** 101.9 s is L1459 → L1759 (15:48:08.486 → 15:49:50.379 is 101.893 s) and **includes the 6.8 s interim report** (L1460-L1599). The tap-22 runs alone are L1599 → L1759 = **95.1 s**, within 0.5 % of D§V4.6's 94.6 s. Remove the item and the "7 %" figure. I did not check the draft's other group times (LAD 13.4 s against 8.2 s, FT 4.5 s against 3.3 s, tap 10/14/19 3.2 / 3.5 / 14.7 s); they are estimate-versus-clock only and gate nothing. |
| 2 | EF-NNN(d), XINIT frame | **DISAGREE; drop it from the entry.** tr − tx − xlead = −6 is the rig's own arithmetic (the first rise target against a CT read after XINIT, less the planned lead). The claim "the streamer's first sample follows XINIT by … −6 clocks" restates it as a hardware fact, and the run does not show where the first sample is. D§V4.5 registers it as a determinism observation that gates nothing. Keep it in the analysis. |
| 3 | EF-NNN(b), "gives a verdict to its raw-only cells" (Relation) and "Reproduces 18 of 18 Visit-2 raw lags" (Support) | **DISAGREE with the wording, agree with the observation.** EF-225 withheld the model verdict at taps 10-22 and §1.5.3 does not give a verdict to Visit 2's rows afterward; this load's 640 + 110 cells are the verdict. The Visit-2 post-hoc form was fitted to those raw lags, so their reproduction shows the measurement repeats, not that the form is confirmed; the confirmation is the new cells (the wrap pair, ten phases, four lengths, three more filters, taps 8-22 not seen before). Move the reproduction to a Controls line labelled an unregistered cross-visit comparison, and delete "gives a verdict to". I checked 6 of the 18 lags (those quoted in EF-225 and D§V4.7: tap 10 φ256 1,272; tap 19 filt2 L2; tap 22 L3 three phases; tap 4 and tap 7 rows); the other 12 I did not. |
| 4 | Common Applicability: "an edge from outside the chip (for it only the band … applies, from the model's range)" | **DISAGREE in part.** The band for a non-clock-aligned edge is D§V4.1's header text, an inference from the model; no such edge was run. In an EF it goes under *not tested*: "an edge not made by a cog DRVH/DRVL at a CT target: not tested; the band is inferred, not measured". |
| 5 | EF-NNN(b), *not tested* bullet "rise-only and fall-only separation beyond one pulse" | **CHANGE.** It reads as a gap in what was measured. Both edges of every cell were judged and the rise lag equals the fall lag in all 750 SWEEP / LONG runs and all 796 LAD / FT runs (`a2.py`). State that as Coverage and drop the bullet. |
| 6 | EF-NNN(b), "c is fixed to the clock" | **ACCEPT with its premise stated.** It rests on D§V4.2's quantisation bound (|measured − true| < K) and on the model's form (one sawtooth, slope −1, period P); a one-clock shift moves the wrap cell by about P, which is what excludes it. Put "assuming that bound" in the scope. My exact-quantisation check (A3) supports it: c ± 1, ± 2, ± 128 and + 4,096 reproduce none of the 40 tap-22 cells at any grid offset, and c reproduces them. |
| 7 | §6 / EF-NNN(a) Relation: "arbiter decides whether its Status line points here (partial supersession of its cross-tap remark)" | **CHANGE.** It contradicts the draft's own "Supersession: none". Delete the parenthesis. See B4. |
| 8 | EF-NNN(a) claim, "ψ is the CT phase of the edge in the frame of a GETCT…" | **CHANGE.** Word it as the formula's own definition: ψ = g mod 2^T, g the value returned by the GETCT directly after the DRVH, executed from cog RAM. "CT phase of the edge" reads as an absolute property of the pin edge, which this run does not give (the Visit-2 second read made the same point). |
| 9 | §7 unexplained 1, "(a per-cell phase constant)" and "as Visit 2's analysis suggested" | **CHANGE.** Delete "a per-cell phase constant" (no such term is in the model). Keep the rest as an interpretation labelled not measured; it stays out of every EF and every served line. |
| 10 | EF-NNN(c) *not tested* | **ADD** "filt1 at its Table 30 setting (3 flip-flops, tap 5)": FT has L0 and L3 at tap 5 only. |

### B3. Rulings on each item

**Verdict lines.** AGREE on all (B1). One wording: §0's non-result table says "NO READING 0 … header legend L27", which
is right; no change.

**The proposed EFs, and their cut against mine.**

| Draft | Mine (A8) | Ruling |
|---|---|---|
| (a) taps 1..7: ladder, every phase, c = 4 | first half of my (a) | **ACCEPT** with changes 8 and the not-tested list as drafted (lengths 3 and 5 at taps 5-7 are EF-225's eleven phases; taps 0 and 23-31). It is a K = 1, exact-integer result with c fixed inside the entry, so it can stand alone |
| (b) taps 8..22, filt0, prospective, c to the clock | second half of my (a) | **ACCEPT with changes 3, 4, 5, 6.** |
| (c) filt1..3 = filt0 | my (b) | **ACCEPT with change 10.** The same cut. |
| (d) frames: δ = 6, fall frame, XINIT, SRC vs REF | my (c) | **ACCEPT as a separate entry without the XINIT clause (change 2).** I had proposed folding it into the model entry; the draft's separate entry is better because (a) and (b) both state c in that frame and need one citable place. Keep its "rig frame, not a filter property" paragraph. |

I would accept the draft's four-way cut over my three-way cut. Splitting (a) from (b) keeps the exact ladder (c fixed in
the run) apart from the quantised long-tap cells (c applied unrefit), which are different scopes and different controls.

**Scope caveats.** AGREE with the draft's Applicability (size, hash, rebuild equal to the container, RAM load, pins, ψ's
cog-RAM / next-instruction frame, hub and Spin2 not covered). Disagree only with #4. The *Common Support* line "second reader
pending" becomes "single-run; re-derived by a second reader (`pn-second-read.md`)" once the arbiter accepts.

**§5 served-YAML candidates.** AGREE: the 37 is one value of 34..41 (I re-derived ψ 5 → 37, 7 → 35, 3 → 39); the fill says
"tested taps" for filt1..3 and keeps "Not documented" for taps 23-31, edges not made by a cog at a CT target, the B input and
pulse rejection; the Table 30 low-pass time is a different quantity. The fill's formula must carry ψ's definition, as the draft
says.

**Unexplained items.**
1. P/2-term mechanism: **AGREE it is unexplained and not EF-able**, subject to change 9. This run did not read a CT bit.
2. Construction-T tap-3 lag 37 / 41 / 35: **AGREE.** All three are in S (my A4: S = 34..41; this load 35 on all 10 edges of 3
   runs). The phase of construction T is not controlled; nothing depends on it.
3. Tap-22 run time: **DISAGREE** (B2 #1).

**Independence disclosure (§7).** AGREE that it is a disclosure of definitions, not of values, and that the exposure to
L869 (x = 10) and L1500 does not touch a verdict, since their script recomputes both. Their claim that they did not read the
`v_*` judging functions or `fit_ladder` first is stricter than mine (B0), and their finding that every printed line agrees with
their derivation is therefore the more independent of the two. The draft's `v2cmp.py` types the 18 Visit-2 lags from the
Visit-2 analysis, so that comparison rests on the transcription (B2 #3).

### B4. Supersession ruling

**EF-225 is extended, not partly superseded. I withdraw the "partly supersedes" proposal in A8.**

The test is whether the new model contradicts a claim EF-225 made. I read each EF-225 claim against this run:
- **"D = (e_T − φ) mod 2^T with one e_T per tap, the same for all four lengths and for rising and falling edges":** reproduced
  (e_T = 1, 0, 2, 14, 6, 22, 54; four lengths; both edges). Not contradicted.
- **"no single e for all seven taps":** still true. The new model keeps a different e_T at every tap; it gives the rule that
  relates them, e_T = (2^(T−1) − 10) mod 2^T in the target frame. EF-225 asserted a negative about the single-e form; it did not
  assert that no cross-tap rule exists. The sentence "the single-e model was the design's reading of SD:2780" is EF-225 recording
  the design's form, not a claim about the silicon.
- **"filled the range exactly at taps 1-4 and stayed inside it at taps 5-7":** true, and now exact at taps 5-7 at L0 and L3.
  A refinement of what was tested, not a reversal.
- **The program's reading `MODEL taps 1..7 INCONSISTENT ACROSS TAPS`:** still the registered reading of the model *as
  registered then*; it is not a claim about the silicon beyond the single-e form.
- **Its *not tested* list ("taps 8-31 with a model verdict", "phases other than the eleven"):** shrinks.

Nothing EF-225 states is false after this run, so none of it is superseded. The new entries resolve what EF-225 left open.
So: EF-225 and EF-226 are not edited and carry no "superseded" mark; the new entries' *Relation to earlier entries* say
"extends EF-225 / EF-226", and the index row may note "extended by EF-NNN(a)(b)(c)", because a reader of EF-225 alone would
take "no single e" as the last word on the cross-tap structure. The same applies to EF-226, whose "not tested: filt1..3 at
every tap other than 0 and 3" shrinks. EF-227 and EF-228 are untouched. The draft's §6 "supersession: none proposed"
is right; its parenthesis in (a) (B2 #7) is the only inconsistency.

### B5. What I would hold

- **Nothing blocks acceptance** once changes 1-10 are made. Hold the following until they are:
  - the XINIT clause of (d) (B2 #2);
  - the "gives a verdict to" and "18 of 18" wording in (b) (B2 #3);
  - the "only the band applies" sentence (B2 #4);
  - the 101.9 s / 7 % figure and its unexplained item (B2 #1).
- **Not asserted by either read, and to stay out of every record:** the mechanism of the P/2 term; any c outside the rig's frame;
  taps 23-31; filt1 at its Table 30 setting; filt1..3 at the SWEEP taps; hub-executed or Spin2 ψ.

---

## C. What I could not check

- **The loaded image beyond size and mtime.** The log carries no hash.
- **The operator's run conditions** (bare Rev C Edge, load 2 of Visit 4, no power-cycle): from the dispatch and the header only.
- **The `.lst` rows.** I built with `-d` only, not `-l`, so the OPCODES rows of D§V4.8 and the DJNZ / JMP offsets are not
  re-read; the run-time checks (CAR, the constant tr − tx − xlead, the GETCT frames, the NIB and CTLP gates) cover the timed
  block's behaviour.
- **That pnut-term-ts flushes as it goes.** The log is complete, so it did here; I did not test it as a property.
- **The program's hang limits and the HUBSET guard** are not exercised, since nothing hung.
- **A mechanism** for the P/2 term (see A8): not chased.

## D. Deviations from the dispatch's process rules

None:
- Only this file and the scripts under `…/v4pn2/` were written; the build copy and its outputs are in `…/v4pn2/build/`.
- I read `car`, `cw_ok`, `raw_line`, `leg`, `plan_wrap`, `phv_long`, `psi_of`, `pred_c` before scripting, so my derivation is
  independent of the program's printed values and of its judging code, not of its definitions (as the Visit-2 second read).
- I opened the accepted EF-225 … EF-228 and the Visit-2 `pn-second-read.md` as the context and format model. I did not open
  `pn-analysis.md`, or any other scratch folder.
- Nothing was committed; the ledger, register, RESULTS.md and `deliverables/` were not touched.
