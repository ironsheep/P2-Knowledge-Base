# P-N Visit 2 — second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `campaigns/2026-11-evidence-trust/tests/logs/debug_261113-102946.log` (git-ignored; L = line), program
`test-evidence-trust-pn-filter-lag-wrap-order.spin2` (S = line, commit 2f464885), design
`engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pn-design.md` (D§) with `pn-review-1.md` and
`pn-review-2.md`, VO-J-086, EF-095, EF-064 and EF-105. Second reader: I re-derived the result from the RAW lines, then
ruled on the first reader's draft `pn-analysis.md`.

**Order kept.** I wrote Part A from the program, the design and its reviews, the prior EFs and the raw log
before I opened `pn-analysis.md`. I wrote Part B after opening it.

**Scripts.** Both are in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pn2/`.
Run each as `python3 -I <script> <log>`. Neither imports anything from `pn1/` or reads the program's verdict lines.
- `n1.py` parses the 462 RAW lines and recomputes every lag and every CAR. It also recomputes every N1 gate, the
  ladder and the cross-tap test, ID, T3 and AF, and prints the coarse-tap cells raw.
- `n4.py` parses the 20 N4RAW lines and rebuilds the patterns, the lane tokens, the maps, N4CTL and the six
  wrap-group readings. On lanes of P8–P31 and P48–P63 it asks one question only: is a rig code there?

---

## Part A — re-derived from the raw log

### A0. Identity and gates

| Item | Check | Result |
|---|---|---|
| Binary | L14 `Size: 28802 bytes`; container `tests/…wrap-order.bin` 28,802 bytes, `sha256sum` `49af4e0f770ee88c5447de2d45410e9023f1229b6572a7503d9301068163c269` = D header; source last changed in 2f464885 | pass |
| CFG | L31 WORDS equal the header's decoded values (S:278-281) | pass |
| CERT | L32 | pass |
| Runs | L33: 462 N1, 0 HUNG; 10 N4, 0 HUNG; plan errors 0. `n1.py`: 462 RAW lines L35–L496, indices 0..461 contiguous; groups AF 19, CTLT 18, NIB 4, CTLP 10, SEL 8, ID 24, LAD 252, T3 96, LONG 12, DEF 19 = the plan (S:118-132) | pass |
| Printed vs recomputed | every printed lag = (FX − REF sample) · K; every printed `CAR ok` = my CAR (S:1321-1364 re-implemented); 0 CAR failures; in every construction-P run the SRC lane's first edges = the REF edges; `tr-tx` = 58 (+xs in NIB) at K = 1 and 64K − 6 at K = 8, 128, 4096, 32768 | pass |
| CTLT | 15 runs (L54–L68): unfiltered 0; filt0 2/3/5/8 flip-flops → 3/4/6/9 on all 10 edges | REPRODUCED (L498) |
| NIB | REF samples 71/135/199/263 at xs 0 move +1 per clock of lead, FX likewise (L72–L75) | PASSED (L499) |
| CTLP | 10 runs (L76–L85), the same values on 4 edges | REPRODUCED (L500) |
| SEL | r = 0..3, 2 runs each, all lags 3 (L86–L93) | SELECTS FILT r ×4 (L501–L504) |
| CTLT3 | S_rise = S_fall = {34..41} (LAD tap 3, 5 flip-flops, 8 phases); construction-T tap-3 runs #34–#36 (L69–L71) read 41 on all 10 edges, rise and fall; 37 ∈ S | REPRODUCED (L505–L510) |
| N4CTL | `n4.py` re-derives it (A4) | PASSED (L614) |

All gates print 1 (L624). **CTLT3 note:** construction T read 41, not EF-095's 37. Both are in S. Construction T's
CT phase is not controlled, so this is the case the design pre-registered (D§10, deviation 3; review 1, N5), not a
disagreement with EF-095: 37 and 41 are two of the eight phase-dependent values at tap 3, 5 flip-flops.

### A1. Filter-lag cells per filter, tap, edge and length

**Edges.** Every N1 cell has all its compared edges equal. That is 2 rises and 2 falls in each 1:1 cell, and 1
rise and 1 fall in each coarse cell. It holds in all 462 runs (`n1.py`: "cells whose 4 edges differ: 0" at every
tap and length). Rising and falling edges are delayed alike at every tap and length tested.

**Tap 0.** All four filters, 2/3/5/8 flip-flops → **3/4/6/9 clocks** (N + 1):
- filt0: CTLT (construction T), CTLP and SEL (construction P);
- filt1–filt3: ID, 8 cells each, every edge (L549–L551 re-derived).

**filt0, taps 1–7 (LAD, 252 cells, L35–L496), lag range over the phases tested:**

| Tap (period) | Phases | 2 ff | 3 ff | 5 ff | 8 ff | = model band (N−1)·2^T+2 … N·2^T+1 ? |
|---|---|---|---|---|---|---|
| 1 (2) | all 2 | 4..5 | 6..7 | 10..11 | 16..17 | exactly |
| 2 (4) | all 4 | 6..9 | 10..13 | 18..21 | 30..33 | exactly |
| 3 (8) | all 8 | 10..17 | 18..25 | 34..41 | 58..65 | exactly |
| 4 (16) | all 16 | 18..33 | 34..49 | 66..81 | 114..129 | exactly |
| 5 (32) | 11 | 37..64 | 69..96 | 133..160 | 229..256 | inside (band 34..65 etc.) |
| 6 (64) | 11 | 72..120 | 136..184 | 264..312 | 456..504 | inside |
| 7 (128) | 11 | 152..248 | 280..376 | 536..632 | 920..1016 | inside |

These agree with the BAND lines L512–L545.

**filt1–filt3, tap 3 (T3, 96 cells).** Each cell equals filt0's cell at the same length and phase, edge for edge,
32/32 per filter (L552–L554 re-derived).

**filt1 at its Table 30 setting (tap 5, 3 flip-flops), 11 phases.** Lags 69..96. AF equals DEF exactly in 11/11
cells (L37–L47 and their DEF rows). These lags also equal filt0's tap-5 fit (e_5 = 6) at every phase. That
comparison is mine and is **not registered**: the program judged DEF filt1 `NO PREDICTION` (L569).

**Coarse taps: raw lags, never judged.** Each cell has two edges and both are equal.

| Cells | Lag (clocks) per phase P/4, P/2, 3P/4 |
|---|---|
| filt0 tap 10 (K 8), 2 ff, #431–433 | 1272, 2040, 1784 |
| filt0 tap 10, 8 ff, #434–436 | 7416, 8184, 7928 |
| filt0 tap 14 (K 128), 2 ff, #437–439 | 20352, 32640, 28544 |
| filt0 tap 14, 8 ff, #440–442 | 118656, 130944, 126848 |
| filt2 tap 19 (K 4096), 5 ff, AF #13–15 = DEF #456–458 | 2224128, 2617344, 2486272 |
| filt3 tap 22 (K 32768), 8 ff, AF #16–18 = DEF #459–461 | 30375936, 33521664, 32473088 |

### A2. The per-tap model and the cross-tap test

The model D = lag − (N−1)·2^T − 2 is in [0, 2^T) on every edge of every LAD cell (0 edges out of band at every
tap). Within each tap every cell implies one e:

| Tap | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| e_T (mod 2^T) | 1 | 0 | 2 | 14 | 6 | 22 | 54 |
| e_(T+1) mod 2^T | 0 ≠ 1 | 2 ≠ 0 | 6 ≠ 2 | 6 ≠ 14 | 22 ≠ 6 | 54 ≠ 22 | — |

`n1.py` reproduces `LAD tap T: MODEL HOLDS, e = …` for T = 1..7 (L516–L546), with values equal to the log. No pair
of taps agrees mod the smaller period: I checked all 21 pairs, not only adjacent ones. **MODEL taps 1..7:
INCONSISTENT ACROSS TAPS** (L547) re-derives.

What the reading supports, and its limits:
- **At each tap 1..7,** for every length, lag = (N−1)·2^T + 2 + ((e_T − φ) mod 2^T). φ is the CT phase of the
  edge's DRVH target, in the rig's frame. **One e for all taps does not hold.**
- **Taps 1–4 scan every phase.** The lags fill the band exactly. A tap-dependent additive constant would push
  some phase out of band (review 1, N6), so at taps 1–4 the "+2" and the period 2^T are shown, and only the phase
  term moves with the tap.
- **Taps 5–7 use 11 phases.** D spans 3..30 at tap 5, 6..54 at tap 6 and 22..118 at tap 7 (2 ff), not the whole
  period. There a shifted constant fits the observed lags as well as a shifted e does. That does not change the
  lags; it limits how the e values may be described.
- **e_T is a phase in the rig's frame.** It is measured relative to the CT target of the rig's DRVH, so it includes
  the rig's pipeline. A user-facing fact is the band and its phase dependence, not the e numbers themselves.

**An unregistered regularity, seen by me and recorded as unexplained:** all seven values satisfy
e_T ≡ 2^(T−1) − 10 (mod 2^T). The raw coarse-tap lags (A1) also give D in band and an implied (D + φ) mod 2^T of
502 (tap 10), 8062 (14), 258046 (19) and 2064382 (22). Each is within one sample K of 2^(T−1) − 10. I fitted this
after the run. It was not pre-registered. It is no verdict, it supports no record, and no mechanism (such as which
CT bit or which transition the filter samples on) follows from it.

### A3. What the program did with INCONSISTENT

`modelOk` stays FALSE (S:1745, :1763-1764). By the pre-registered branches:
- PREMISE prints `NOT TESTED` (L555; S:2207-2208);
- all four LONG lines print `NO PREDICTION` (L556–L563; S:2151-2153);
- DEF filt1–filt3 print `NO PREDICTION` (L568–L573; S:2261-2263);
- DEF filt0 (tap 0, independent of e) reads `AGREES WITH THE MODEL` (L564–L567), re-derived: lag 3 on 8 of 8 edges.

These are designed outcomes. Review 1 N6 named "INCONSISTENT ACROSS TAPS" as the reading for a tap-dependent
offset, and S:176-194 make anything but HOLDS print NO PREDICTION. Consequences:
- No pre-registered model verdict exists at taps 10, 14, 19 or 22.
- None exists for filt1 at tap 5.
- The coarse-tap lags in A1 are raw values only.

**AF, independent of the model.** AF filt0–filt3 read `AS FOUND = TABLE 30 DEFAULT` (L574–L577), and this
re-derives. The AF lags equal the DEF lags exactly in 19 of 19 cells, not merely within the 2K − 1 tolerance. The
filters at program start after a RAM load behave as the four Table 30 words set explicitly do, at the phases tested.

### A4. N4 wrap-around groups

Raw lines L579–L598.
- **Patterns.** `vec` equals my `pat_vec(j)` for all ten patterns.
- **Captures.** All 80 32-pin captures have change mask 0, 16 longs written and flags 0. No 1-pin capture has
  `u`. Pad changed 0 and late 0 (L599). Every pattern run finished.
- **Maps.** `n4.py` rebuilds all eight 32-pin maps and five 1-pin maps identical to L601–L613.
- **N4CTL.** It re-derives as PASSED: groups `%000..%100` read lane n = P(8·ppp + n) at all 24 driven pins with no
  rig code elsewhere, and 1-pin `%000`/`%100` offset k = P(k)/P(32+k).

| Group | Driven pins seen | WRAP / LOW (judged lanes) | Reading (re-derived = log) |
|---|---|---|---|
| 32-pin `%101` | P40–P47 at lanes 0–7; P0–P7 at lanes 24–31 | 0 / 1 (16 / 16) | WRAP (L617) |
| 32-pin `%110` | P0–P7 at lanes 16–23 | 0 / 1 (8 / 8) | WRAP (L619) |
| 32-pin `%111` | P0–P7 at lanes 8–15 | 0 / 1 (8 / 8) | WRAP (L621) |
| 1-pin `%101` | offset k = P40+k | 0 / 1 (8 / 8) | WRAP; offset k = 32-pin lane k at 8 offsets (L618) |
| 1-pin `%110` | none | 0 / 1 (0 / 8) | LOW EXCLUDED - NO DRIVEN PIN AT ANY OFFSET; NOT COMPARED (L620) |
| 1-pin `%111` | none | 0 / 1 (0 / 8) | the same (L622) |

What each reading supports:
- **32-pin.** In all three groups the eight P0–P7 lanes sit where 8·ppp + n reaches 64 and beyond. The mod-64 wrap
  itself is therefore read at driven pins: `n4.py` lists those lanes. LOW's positions carry no rig code. Those are
  P0–P7 at lanes 0–7, and P40–P47 at `%101` lanes 8–15.
- **1-pin `%101`.** Offset k = P40+k involves no wrap: 40 + 7 < 64. It shows the 1-pin base is 40 for `%101`, the
  D[22:17] field EF-064 found, and excludes LOW. It does not exercise the wrap.
- **1-pin `%110`/`%111`.** These show only that no offset reads any of P0–P7 (or any other driven pin). WRAP's pins
  there are P48–P63, which are undriven, so WRAP is not tested. Which pin each offset reads is not established.
- **Not established by any reading.** The order of the lanes that hold P8–P31 or P48–P63 (S:235-238, L616).
- **Ruling compliance.** Of those lanes I asked only whether a rig code is there (`n4.py`). I draw nothing from their
  other bits in the RAW words, and I report nothing about them.

### A5. Printed readings compared

Every printed gate and reading line (L497–L624) equals the re-derivation above. I found no label defect, no
unreachable branch taken and no reading outside the registered set.

### A6. What Part A finds recordable (before reading the draft)

1. **All four filters at tap 0** (2/3/5/8 flip-flops → 3/4/6/9 clocks, rise and fall). **`%FFF = %1rr` reads
   filter r.** **filt1–filt3 at tap 3 = filt0, cell for cell.** These extend EF-095 to filt1–filt3.
2. **filt0 at taps 1–7, every length.**
   - The per-tap form holds with a per-tap phase, and one phase for all taps does not (INCONSISTENT).
   - Across the CT phase of the edge, the lag takes 2^T consecutive values from (N−1)·2^T + 2 to N·2^T + 1. This is
     filled exactly at taps 1–4 (every phase) and contained at taps 5–7 (11 phases).
   - Rise and fall are delayed alike.
   - The e values are rig-frame quantities.
3. **AF = Table 30**, at program start after a RAM load, at the phases tested (19 cells, exact).
4. **N4.**
   - 32-pin `%101`/`%110`/`%111`: lane n = P((8·ppp + n) mod 64) at every driven pin. The lane order of P8–P31 and
     P48–P63 is not established.
   - 1-pin `%101` offset k = P(40 + k).
   - 1-pin `%110`/`%111`: no offset reads P0–P7. Which pin they read is not established.
5. **Non-results.**
   - The model at taps 10, 14, 19 and 22, and DEF filt1 at tap 5: NO PREDICTION by design. Only the raw lags exist.
   - The e_T regularity: unregistered and unexplained.

---

## Part B — ruling on the first read (`pn-analysis.md`), written after Part A

### B0. Overall

**Every verdict agrees.** The first read's verdicts match Part A cell for cell:
- gates; LAD ×7 with the same e values; MODEL INCONSISTENT;
- ID ×3, T3 ×3, AF ×4, DEF filt0;
- the seven NO PREDICTION lines and NOT TESTED;
- the 13 map lines, N4CTL and the six N4 readings.

**Its arithmetic checks out.** I checked every hand-traced row it cites against the log:
- #83, #84, #91–#94, #107, #110, #112 (CAR count 408 samples / 204 bytes), #139, #154, #324, #329, #334;
- #388, #431, #460, #6 = #449, #17 = #460, #81/#82;
- D, implied e and K arithmetic are right in each.

**Its counts and identity check out.**
- 414 filtered construction-P cells at taps 0–7: CTLP 8 + SEL 8 + ID 24 + LAD 252 + T3 96 + AF/DEF filt0 4 + AF/DEF filt1 22.
- The 64K + xs − 6 rule for `tr − tx` holds.
- The binary identity holds (A0).

**Citations checked.**

| Source | Lines | Holds |
|---|---|---|
| SD | :2780 and :2792 (quoted correctly), :2784-2787, :2794-2847 (Table 30: filt1 tap 5 `%01`, filt2 tap 19 `%10`, filt3 tap 22 `%11`), :3757-3765, :1443-1454 | yes |
| `smart_pins.yaml` | :211-214, :221-224, :227-233, :234-236 (the :235 text is quoted exactly) | yes |
| `pin-capture.yaml` | :101, :172, :183-187 (exact), :191 | yes |
| `pin-selection.yaml` | :54-64, :95-98 (exact) | yes |
| Log rows of each record | — | one wrong range: B1(d) |

**What I change:**
- the wording of four records;
- folding the second record into the first;
- one wrong log range;
- three statements that leak an unregistered comparison into records or served-YAML fills;
- one served-YAML fill that would write a wrong statement (B4, candidate 3).

### B1. Rulings per draft record

Each record's *Support* line changes from "re-derived by a second reader: pending" to **"single-run; re-derived
(second reader, `pn-second-read.md`)"**. Read that change as part of every ruling below.

#### EF-NNN(a) — filt0 at taps 1–7: **ACCEPT WITH CHANGES**

The data support it (A1, A2). The changes:
1. **Claim.** Replace the heading text after "EF-NNN(a) · " with:
   > In streamer pin capture, filt0 at timing tap T = 1..7 with N = 2, 3, 5 or 8 flip-flops delays its lane against an unfiltered lane by (N − 1)·2^T + 2 + D clocks, D in 0..2^T − 1, where D depends on the CT phase at which the edge arrives: D = (e_T − φ) mod 2^T with one e_T per tap, the same for all four lengths and for rising and falling edges, and no single e for all seven taps; over the phases tested the delay filled the range (N − 1)·2^T + 2 .. N·2^T + 1 exactly at taps 1–4 and stayed inside it at taps 5–7 — `CONFIRMED` (characterisation)

   Reason: the draft's "the CT phase φ of the edge" reads as an absolute property of the pin edge. φ is the rig's
   target phase (A2). This change also absorbs EF-NNN(b), below.
2. **Coverage.** Replace the "e_T in this rig" bullet with:
   > φ is the phase, mod 2^T, of the CT target of the rig's DRVH/DRVL (WAITCT1); e_T is in that frame and includes the fixed path from that target to the pin. e_T = 1, 0, 2, 14, 6, 22, 54 for T = 1..7. Each e_(T+1) mod 2^T differs from e_T for every adjacent pair (and for every pair of taps), so the program read `INCONSISTENT ACROSS TAPS`. EF-095's 37 at tap 3 with 5 flip-flops is one of the eight values 34..41; this run's construction T read 41.
3. **Coverage, not tested.** Replace "filt1..filt3 at taps 1, 2, 4..7 (filt1 at tap 5 only through EF-NNN(d))" with:
   > filt1..filt3 at taps 1, 2 and 4..7 (filt1's lags at its Table 30 setting, tap 5, are recorded in EF-NNN(d) without a model verdict: DEF filt1 printed NO PREDICTION)

   Also add:
   > at taps 5–7, phases other than the eleven (with eleven phases a shifted additive constant cannot be told from a shifted e_T; the lags are the same)

   Reason: EF-NNN(d) shows only AF = DEF. It shows nothing about filt1 against filt0 at tap 5 (A1, A3).
4. **Relation to the documents.** Add:
   > The single-e model was the design's reading of SD:2780 (pn-design §2); the SD states no CT phase for the shift, so the cross-tap result answers a silence and is not a contradiction of the document.
5. **Verdicts.** Replace the observation clause with:
   > observation LAD MODEL HOLDS at each of taps 1..7 (e = 1 mod 2, 0 mod 4, 2 mod 8, 14 mod 16, 6 mod 32, 22 mod 64, 54 mod 128; 0 out-of-band edges, 0 edges implying another e, 0 CAR failures); MODEL taps 1..7 INCONSISTENT ACROSS TAPS

6. **How proven.** Add L547.
7. **Result.** Add `MODEL taps 1..7: INCONSISTENT ACROSS TAPS (the e values above disagree mod the smaller tap period)`.

Overstated? Not once these changes are made. Without change 1 it invites the reading that φ is a portable CT phase.

#### EF-NNN(b) — the cross-tap offset: **ACCEPT WITH CHANGES — fold into EF-NNN(a)**

The reading is right. It is the pre-registered `INCONSISTENT ACROSS TAPS` (A2), the designed outcome (A3).
As a standalone record it fails on four counts:
- **No independent ground.** It rests on the same 252 cells, controls and Applicability as (a), and it cites
  (a)'s e values, so it cannot stand alone.
- **The post-hoc formula is inside the record.** Its Coverage says: "The formula that does fit every cell
  (analysis §3.4, offset 2^(T−1) − 10) is post-hoc and is **not** part of this entry". That sentence puts the
  formula in a frozen record while disclaiming it.
- **Its `*KB:*` line is wrong.** It "feeds the re-run that would judge taps > 7 (analysis §3.2, §3.4)". A re-run
  is not a Feeds target (§1.5.4), and the pointer leads to the post-hoc formula.
- **Its claim asserts a mechanism.** "the CT-phase offset of an input filter's shift instants" states one. What
  was measured is that the model's e differs per tap.

Changes 1, 2, 5, 6 and 7 under (a) carry its whole content. If the arbiter keeps it separate, these are the minimum
changes:
- Delete the Coverage sentence about the formula.
- Change `*KB:*` to `architecture/smart_pins.yaml (lines 234-236)` only.
- Claim:
  > filt0's delay at taps 1..7 is not described by one phase offset e for all taps: the per-tap e_T (EF-NNN(a)) disagree mod the smaller period for every pair of taps

#### EF-NNN(c) — filt1–filt3 at taps 0 and 3, `%1rr`, HUBSET: **ACCEPT WITH CHANGES**

The data support it (A0 SEL, A1). The changes:
1. **Coverage, not tested.** Replace "filt1..3 at taps other than 0, 3 and their Table 30 tap (filt1 tap 5: EF-NNN(d))" with:
   > filt1..3 at every tap other than 0 and 3 (at their Table 30 taps 5, 19 and 22 the DEF cells were captured but printed NO PREDICTION, L568-L573; EF-NNN(d) records only that the as-found filters equal those settings)

   Reason: the header's NOT MEASURED list (S:261-262) was written expecting DEF to judge the Table 30 taps. It did
   not judge them.
2. Nothing else. The Kind (characterization · conformance) and the conformance verdict against SD:3757-3765 and
   SD:2784-2787 are right: SEL and T3 show the RR, length and tap fields land for filt1–3.

#### EF-NNN(d) — as found = Table 30: **ACCEPT WITH CHANGES**

The data support it (A3: exact equality in 19/19, stronger than the 2K − 1 tolerance). The changes:
1. **How proven.** "L443-L496 (DEF rows)" → **"L478-L496 (DEF rows #443-#461)"**. L443 is RAW #408, a T3 row.
2. **Verdicts, conformance.** Replace "satisfies SD:2794-2847" with:
   > consistent with SD:2794-2847 (defaults on reset); the reset is taken from the RAM-load path (`pn-review-1.md` N7), not shown by this run

   The draft's Relation line already states the reset-versus-loader limit. The verdict should not be stronger
   than that line.
3. **Controls.** Add:
   > The DEF cells for filt1-filt3 have no model verdict (NO PREDICTION, L569-L573); the AF = DEF comparison needs none. That the DEF words land is shown by SEL (the RR and length fields) and T3 (the tap field, filt1-3).

#### EF-NNN(e) — N4 wrap-around groups: **ACCEPT WITH CHANGES**

The data support it (A4). No lane verdict or record line breaks the arbiter's ruling. Every statement about a
P8–P31 or P48–P63 lane is "carries no rig code" or "not tested", the RAW words are quoted only for driven-pin lanes
(§2.6, P40 bit 0), and §0 states the ruling. The changes:
1. **Coverage.** Add:
   > The 1-pin `%101` offsets 0..7 reach P40..P47, all below 64, so no 1-pin capture here exercises the wrap; the 1-pin `%101` reading shows the offset counts from pin 40 = 8·%ppp and excludes LOW.

   Reason: the claim's "reads P(40 + offset)" is right, but a reader can take "WRAP" on the 1-pin line as a measured
   wrap. The wrap itself is measured only in the 32-pin captures (A4).
2. **Coverage, not tested.** Replace "so base + offset (P48 + k, P56 + k) is consistent with but not shown" with:
   > so which pin is there, including base + offset (P48 + k, P56 + k), is not tested: any pin other than the 24 driven ones reads the same

3. **Verdicts, conformance.** Replace "satisfies SD:1450-1452 read highest-lane-first" with:
   > satisfies SD:1450-1452 read highest-lane-first, at the lanes that hold a driven pin

4. **1-pin `%110`/`%111`.** The claim's "do not read P0..P7" is the correct reading. It excludes LOW only and
   confirms nothing about WRAP. I agree with the draft's §3.3.

#### Common Applicability and Support

Applicability is correct as stated:
- size from the log; hash from the container and the first reader's rebuild;
- the arbiter has confirmed the rebuild hash;
- the run conditions from the operator.

Support changes as stated above B1's first record.

### B2. The non-results

1. **INCONSISTENT is the program working as designed.**
   - It is a pre-registered MODEL reading (S:178).
   - Review 1 named it as the outcome of a tap-dependent offset: §5, "a tap-dependent offset → OUT OF BAND or
     INCONSISTENT ACROSS TAPS".
   - Its consequences (PREMISE NOT TESTED; LONG and DEF filt1–3 NO PREDICTION) are the registered branches
     (S:184-194, :2151-2153, :2207-2208, :2261-2263).
   - No gate failed, no CAR failed and no reading fell outside the set.

   The draft's §3.1 says the review's N6 prediction "did not apply". That is half right. N6's out-of-band case is for
   an additive constant at taps 1–4. The departure seen is a phase term, and review 1 §5 anticipated it as
   INCONSISTENT.
2. **Taps 10, 14, 19, 22 are a non-result for the model.** I agree with the draft (§3.2), with one correction:
   - The draft says "every reading at taps > 7 … has no verdict".
   - AF filt2 (tap 19) and AF filt3 (tap 22) do have a verdict, AS FOUND = TABLE 30 DEFAULT, which needs no model.
   - Write "every **model** reading at taps > 7".
   - The coarse lags are raw values only. By §1.5.3, a withheld or unpredicted verdict is not overridden from the raw
     lines.
3. **DEF filt1 at tap 5 is a non-result too.** The draft's §3.2 says "filt1's tap-5 behaviour is still covered by AF =
   DEF (§2.5), which needs no model", and §2.5 says "so filt1 at its default follows filt0's tap-5 behaviour too".
   Both overstate:
   - AF = DEF says the as-found filter equals the explicit Table 30 word.
   - That filt1's tap-5 lags equal filt0's tap-5 fit is an unregistered comparison. I made the same comparison in A1
     and it agrees, but it is not a verdict.

   Mark both sentences as unregistered observations. B1 changes (a)3 and (c)1 keep them out of the records.

### B3. The post-hoc formula

- **The arithmetic is right.** I checked the draft's §3.4 independently in A2:
  - e_T ≡ 2^(T−1) − 10 mod 2^T for T = 1..7;
  - c = −10 is unique in −64..63 (tap 7 fixes c mod 128);
  - tap 10 is exact;
  - at K = 128, 4096 and 32768 the formula sits K − 8 above the measured lag (e.g. tap 19 φ P/4: 2,228,216
    against 2,224,128).
- **The labelling is right.** §3.4 is headed post-hoc and not pre-registered. It names the mechanism as "my
  reading, not a measured fact" and says "not EF-able".
- **It does not yet stay out of the records.** The records violate the rule in one place, and two other places leak
  toward it:
  - EF-NNN(b) Coverage and `*KB:*`: removed by B1(b).
  - Finding candidate 1(iii): "Raw lags at taps 10, 14, 19, 22 fell inside the same band, but no verdict exists". This
    puts an unjudged observation into a served-YAML fill. Strike the sentence and keep only "Not documented".
  - §3.5: "Under the §3.4 formula, 41 is φ ≡ 3 mod 8 and 37 is φ ≡ 7 mod 8". This uses the formula on construction T,
    whose edge is driven by a smart pin, not the timed DRVH, so construction-P φ is not defined for it. Delete it, or
    keep it only as "41 and 37 are both in S".
- **It must not become a source-errata item.** §3.4's sentence that the fit "is not consistent with … 'every
  transition of CT bit T' (SD:2780)" interprets a post-hoc fit against the document. Any SOURCE-ERRATA or
  correction-register entry must keep it out (§1.5.1: the run does not explain what a document says).
- **The planning item (§7) is legitimate as planning.** It proposes a re-run that pre-registers the formula. It must
  stay planning.

### B4. Finding candidates (served lines checked under `deliverables/ai/P2/`)

| # | Served line | Quote exact? | Ruling |
|---|---|---|---|
| 1 | `architecture/smart_pins.yaml:235` | yes | (i) **agree**: "lags by 37 clocks" gives one uncontrolled-phase value as *the* lag; the measured lag at tap 3 / 5 flip-flops is 34..41 by phase. (ii) **agree with one rewording**: "the reset defaults behave as Table 30" → "the filters found at program start after a RAM load behave as the Table 30 words set explicitly". (iii) **change**: "for filt1..3 at taps other than 0, 3 and their Table 30 tap" → "for filt1..3 at taps other than 0 and 3"; strike the raw-lag sentence (B3). |
| 2 | `architecture/streamer/pin-capture.yaml:183-187` (and scope :172) | yes | **agree**: the same defect and fill as 1. |
| 3 | `architecture/streamer/pin-selection.yaml:97-98` (and :54-64, :96) | yes | **agree** on the `%101` fill and the lines 54–64 fill. **Disagree on line 96.** It says "Offsets are from the **lowest pin** of the groups %000..%100". The `%101` group (pins "7..0, 63..40", line 55) has P0 as its lowest pin, yet offset k reads P40 + k. Extending "the lowest pin" to `%101` would serve a wrong statement. The fill must say "offset k reads pin 8·%ppp + k" (measured for `%000`, `%100`, `%101`), not "from the lowest pin". Add that a 1-pin `%101` offset does not reach the wrap (B1(e)1). |
| 4 | `architecture/streamer/pin-capture.yaml:101` | yes | **agree, and add `:176`.** Line 176 ("lane N is pin base + N" inside `streamer_capture_into_hub_ram`) states the same 4/8/16-pin limit and needs the same fill: the 32-pin mode at 1:16, driven-pin lanes, mod 64 in the wrap groups. Line 191 is unaffected (agree). |
| 5 | `smart_pins.yaml:227-233`, `:211-214`, `:221-224` | — | **agree** (citation only; the arbiter judges). |
| 6 | `smart_pins.yaml:229-233` low-pass time | yes | **agree**: 600 ns = 96 clocks at 6.25 ns/clock against a measured delay band of 66..97 (69..96 seen); different quantities. |

**Ruling compliance.** No candidate draws anything from a P8–P31 or P48–P63 lane beyond "no rig code". The
`%110`/`%111` fill says only "not P0..P7" plus "base + offset untested", which is within the ruling.

### B5. Other items of the draft

- **§6, EF-095 index row.** The draft proposes that the index row "could note that the tap-3 value is
  phase-dependent". EF-095 is frozen (§1.5.6), and nothing in it is wrong: it reports 37 as an engagement-leg value
  and lists "one tap-3 point" as a limit. Carry the note in EF-NNN(a) Coverage (B1(a)2), not on EF-095.
- **§6, "EF-095's Limits … now covered".** EF-095's "32-pin capture not run" was about the sustained rate. EF-NNN(e)
  covers the 32-pin lane order at 1:16 only. Write "the 32-pin lane order is now covered by EF-NNN(e); its sustained
  rate is not" (as candidate 4 already says).
- **§6, EF-105 row.** "Each run's worker cog was stopped and the pins cleared without a stray edge in the next
  capture" is an inference from CAR, not a reading. That is harmless in an analysis. It must not be cited as
  extending EF-105.
- **§0, §1, §2.** I found no misread raw value.
- **Independence.** The draft discloses that it read the analysis functions before scripting. I did the same: I read
  the whole program before writing `n1.py`/`n4.py`. Like the first read, my derivation is independent of the
  program's arithmetic and printed values, not of its definitions.

---

## C. What I could not check

- **A recompile.** I used the container `.bin`'s size and hash. The arbiter has confirmed the rebuild.
- **The log against the container image beyond size.** The log carries no hash.
- **The operator's run conditions.** Board, crystal, no power-cycle and load 4 of 5 come from the dispatch.
- **That a RAM load passes through a reset.** That is review 1 N7. I did not check whether an earlier Visit-2 load
  changed any filter, which would make AF a stronger test of the reset.
- **The `.lst` OPCODES rows (S:276-294).** I did not build with `-l`, so I did not re-read them. The run-time
  checks (CFG, the φ read-back, NIB, the constant `tr − tx`) cover the timed block's behaviour.
- **The mechanism behind the e_T regularity.** Recorded as unexplained, not chased.

## D. Deviations from the dispatch's process rules

None:
- Every shell call was a single read-only command or scratch-folder work: `grep`, `wc`, `find`, `stat`,
  `sha256sum`, `git log`, `mkdir -p`, and `python3 -I` on my two scripts.
- Only this file and the two scripts in `pn2/` were written.
- Nothing in `pn1/` was read or run.
- Nothing was compiled or committed.
- The ledger, register, RESULTS.md and `deliverables/` were not touched.
