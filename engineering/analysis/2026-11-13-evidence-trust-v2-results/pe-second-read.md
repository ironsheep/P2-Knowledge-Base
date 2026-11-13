# P-E Visit-2 — second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `debug_261113-102905.log` (L = line; git-ignored), program
`test-evidence-trust-pe-dac-adc-enable.spin2` (S = line, commit afb8d9a5). Second reader: re-derived
from the RAW rows, then ruled on the first reader's draft `pe-analysis.md`.

**Order kept.** Part A below was written from the program, the design (`pe-design.md`), EF-071,
EF-054, EF-024, VO-J-080 and the raw log, before I opened `pe-analysis.md`. Part B was written after.
I did not read or run the first reader's scripts in `pe1/`.

Scripts (all in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pe2/`,
run `python3 -I <script> <log>`):
- `pe2_judge.py`: RAW parser, and every test, control and reading re-implemented from the header's
  pre-registered rules (S:118-240), not copied from the Spin2.
- `pe2_duty.py`: the running ADC's duty by each observable, CU against C2, %00001 C2 against EF-071.
- `pe2_trace.py` (no argument): `pe2_judge.py`'s classifiers proven on 12 constructed records (EF-071
  shape, repeated identical, varying HOLDS, U fails, mixed, constant high, C1 not 0, ZB1(i), WRAP,
  timeout, K fail, the pre-round-1 "C3 7x5" record); 12 of 12 as expected.

Run conditions (from the dispatch, not the log): bare P2 Edge, no jumpers, 200 MHz, `pnut-ts -d`
v1.55.12, no power-cycle, load 1 of 5 on 2026-11-13.

---

## Part A — re-derived from the raw log

### A0. Gates (before any reading)

| Gate | Check | Result |
|---|---|---|
| Binary identity | L14 `Size: 22238 bytes`; `tests/…enable.bin` is 22,238 bytes, `sha256sum` = `9e69d041…d70575a`, the round-3 hash in `pe-design.md:5` (the arbiter also confirmed the rebuild) | pass |
| Load | L16 `Cog0 INIT … load`, L17 checksum SUCCESS, L19 `INIT … jump`; one program start, L20-L180 one session, L179 `=== END ===` | pass |
| Control W (S:417-502) | L35-L42: all eight words decode to the expected AAAA/BBBB/FFF/M/TT/SSSSS and equal their symbol compositions (`ok`); L43 X/Y `0/0` and `256/$8080`; L44 code `$000..$079`, fill `$07A..$1F7` = 382 longs, 0 not as intended (matches `pe-design.md:89`) | pass |
| T (status) | `pe2_judge.py`: 6 of 6 runs `DONE` (L46, 61, 76, 91, 106, 121); no `HUNG`, `TRAP`, `RIG FAIL` line; every count in 0..4096, every timeout flag 0 | pass |
| K (S:702-710) | `pe2_judge.py`: 4096 / 0 / 4096 / 0 in 6 of 6 runs (L47, 62, 77, 92, 107, 122) | pass |
| Row count | `pe2_judge.py`: per run 25 read-state samples (5 conditions x 5 rounds) and 20 accumulations with 20 timeout flags; 150 samples and 120 accumulations in all | pass |
| CTL (S:1057-1060) | run 1: K pass, C1 0x5, C3 0x5, C2 2129..2158 sep C1 and inner, C4 0x5 in C3, C4 sep C2 → REPRODUCED (my derivation = L136) | pass |
| ZCTL (S:1071-1074) | run 1: no timeout, every Z ≤ `$FFFF`, Z(C1) 0x5 and the read state C1 never 4096 (so not WRAP), Z(C2) 33,618..33,776 sep Z(C1) and in 1..65,535 → PASS (= L137) | pass |
| Arbiter ruling (Z EXTENDS only where the same run's read state says EXTENDS) | `zcls00` (S:1024-1031) reaches EXTENDS only through `cls00` = EXTENDS; in the data, all 6 Z TT=%00 EXTENDS sit beside a read-state TT=%00 EXTENDS of the same run | pass |

### A1. The cells

`pe2_judge.py`, every sample and every Z:

| Run | Pair, mode | C1 | C2 | C3 | C4 | CU | Z(C1) | Z(C2) | Z(C3) | Z(C4) | P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 (L46-60) | P4/P5 %00001 | 0x5 | 2129..2158 | 0x5 | 0x5 | 2141..2186 | 0x5 | 33,618..33,776 | 0x5 | 0x5 | 65,536 |
| 2 (L61-75) | P4/P5 %00010 | 0x5 | 2104..2216 | 0x5 | 0x5 | 2112..2158 | 0x5 | 131..133 | 0x5 | 0x5 | 256 |
| 3 (L76-90) | P4/P5 %00011 | 0x5 | 2117..2178 | 0x5 | 0x5 | 2143..2195 | 0x5 | 131..133 | 0x5 | 0x5 | 256 |
| 4 (L91-105) | P2/P3 %00001 | 0x5 | 2091..2113 | 0x5 | 0x5 | 2051..2219 | 0x5 | 33,048..33,177 | 0x5 | 0x5 | 65,536 |
| 5 (L106-120) | P2/P3 %00010 | 0x5 | 2070..2205 | 0x5 | 0x5 | 2083..2197 | 0x5 | 129..131 | 0x5 | 0x5 | 256 |
| 6 (L121-135) | P2/P3 %00011 | 0x5 | 2062..2115 | 0x5 | 0x5 | 2054..2150 | 0x5 | 129..131 | 0x5 | 0x5 | 256 |

Totals: C1, C3, C4 = 0 in 90 of 90 samples; C2 and CU in 1..4095 in 30 of 30 each; Z(C1), Z(C3),
Z(C4) = 0 in 90 of 90 accumulations; Z(C2) in 1..P-1 in 30 of 30; timeouts 0 of 120.

Tests per run (identical in all six; `pe2_judge.py` equals every TESTS / Z TESTS / INFO line, L53-54,
59-60, 68-69, 74-75, 83-84, 89-90, 98-99, 104-105, 113-114, 119-120, 128-129, 134-135):
C1 all 0 YES · C3 all 0 YES · C2 sep C1 YES · C2 in 1..4095 YES · C4 sep C3 NO · C4 in C3 YES ·
C4 in 1..4095 NO · CU in 1..4095 YES · CU sep C3 YES · Z check ok · Z(C1) ref ok · Z(C3) ref ok ·
Z(C2) sep Z(C1) YES · Z(C2) in 1..P-1 YES · Z(C4) sep Z(C3) NO · Z(C4) in Z(C3) YES.
INFO (not judged): C4 sep C2 YES, C4 in CU NO, C1 sep C3 NO (both 0), Z(C4) sep Z(C2) YES.

### A2. Readings (my derivation, then compared with the printed lines)

| Run | Read state TT=%01 | Read state TT=%00 | Z TT=%01 | Z TT=%00 |
|---|---|---|---|---|
| 1-6, each | ENABLES | ERRATUM EXTENDS | ENABLES | ERRATUM EXTENDS |

Headlines: for each of %00001, %00010, %00011, TT=%00 "P4/P5 ERRATUM EXTENDS; P2/P3 ERRATUM EXTENDS →
SAME ON BOTH PAIRS" and TT=%01 "ENABLES; ENABLES", for both observables. E3: P2/P3 %00001 TT=%00 =
ERRATUM EXTENDS → "EF-071 HOLDS ON P2/P3". All 24 READING lines (L139-150, L152-163) and all 13
HEADLINE lines (L165-177) agree with my derivation. No printed verdict disagrees with the raw rows.

### A3. What the readings mean, and what they do not

1. **TT=%00, OUT high reads as OUT low, on both observables, in all three DAC modes, on both pairs.**
   Read state 0 in 5 of 5 rounds (30 of 30 C4 samples); Z = 0 over a whole completed period in 5 of 5
   (30 of 30 Z(C4)). U shows that the ADC running on the undriven pin reads 2051..2219 (about 52%), so
   the zeros are not what a running ADC reads on a floating pin. This is the pre-registered EXTENDS
   pattern, read for each mode, not inferred from %00001.
2. **TT=%01, OUT high starts an ADC stream** apart from OUT low, in all three modes on both pairs, on
   both observables (C2 2,062..2,216 of 4,096 reads, 50.3-54.1%; Z(C2)/P 50.4-52.0%).
3. **The run does not show that the DAC drives the pin at TT=%01.** C2 (the ADC with the DAC at
   TT=%01) and CU (the ADC on the floating, undriven pin) overlap in every run (`pe2_duty.py`: e.g.
   run 1 C2 2129..2158, CU 2141..2186; CU sep C2 NO in 6 of 6). With Y = `$8080` (near mid-scale) and
   DAC noise (mean mid-scale), a driven pin and a floating pin near VIO/2 read alike. The DAC driving
   the pin at TT=%01 rests on the table's "x1 = output enabled" (SD:3797), not on this run. The same
   holds for EF-071 (its C2 was likewise about 50%); EF-054's drive measurement is the non-smart
   cog-DAC mode, not these smart modes.
4. **The run does not show the output is off at TT=%00** (no measurement of the pin's voltage; the
   header says so, S:170-171).
5. **"The ADC is off" is the inference, not the observation.** Observed: the read state and Z both sit
   at the OUT-low value (0), and a running ADC on a floating pin reads about 52%. Not excluded by an
   in-run control: an ADC running on a pin held near ground (U covers a floating pin only, and the
   1x window's reading at 0 V is inferred from EF-024, not measured; `pe-design.md:338`). I regard
   this as remote (it needs TT=%00 to drive the pin low, against SD:3796), but the record should
   keep observation and inference separate.
6. **New, measured:** with the ADC off (C1, C3, and C4 at TT=%00) the sample-period machinery still
   ran: IN rose twice within the 200,000-clock wait in 90 of 90 off accumulations, and RQPIN read 0.
   (Design risk 2's first two open points, answered.) Not measured: whether IN rose at each period
   boundary (only that it rose within the wait).
7. **Period cross-check.** Z(C2)/P agrees with the read-state duty within 1.3 points in every run
   (A4 item 1) with P = 65,536 for X = 0 (as SD:3925 states, "set X.[15..0] to zero (65,536
   clocks)") and P = 256 for X = 256: the X written with DIR low took effect in %00010 and %00011
   (with X ignored, P would be 65,536 and Z(C2) about 33,000, not about 131).

### A4. Unexplained (recorded, not chased)

1. **Read-state duty above Z/P.** `pe2_duty.py`: per-run mean read state (C2 count/4096) minus mean
   Z(C2)/P = +0.87, +1.27, +0.64, +0.72, +1.03, +0.28 percentage points (runs 1-6); always positive.
   In the two %00001 runs every read-state sample lies above every Z/P (min RS − max Z/P = +0.44 and
   +0.43 points); in the P = 256 runs the ranges overlap (Z/P resolution 1/256 = 0.39 points). The
   read state also spreads more (run 2: 2104..2216, 2.7 points) than Z (131..133, 0.8 points).
   Possible causes, none tested and none claimed: the read is a 6-clock-stride sample of a bitstream
   with short-period structure (aliasing); the two observables cover different windows (read state
   the first 24,576 clocks after the 10,000-clock settle, Z a full period one to two periods later);
   the two paths count different things. CU (no smart pin, no Z) reads about 52% too.
2. **P4/P5 %00001 C2 above EF-071's range.** This run 2129..2158 (mean 2142.4) against EF-071 run 1
   1,963..2,093 and run 2 1,958..2,017 (`P2-EMPIRICAL-FINDINGS.md:1094-1095`): the lowest sample is 36
   above EF-071's highest, and the mean is 114 / 155 above the midpoints of EF-071's two ranges
   (`pe2_duty.py`). P2/P3 %00001 (2091..2113) overlaps EF-071 run 1's top (2093). EF-071's own two
   runs differ by 76 at the top. Differences between the rigs, none separated: this rig writes X = 0
   and Y = 0 (EF-071 wrote neither, `pe-design.md:332`), waits for two IN rises and acknowledges
   between conditions (`pe-design.md:336`), has a different binary and compiler (1.55.8 → 1.55.12),
   date and history. The readings do not depend on the value (C2 must only separate from C1 and lie in
   1..4095), so this is a value difference, not a reading mismatch; EF-071 published no value
   baseline to regress against.

### A5. Rig and design notes from this read (none affects a reading)

1. `pe-design.md` §6's first block of hand-traces predates round 1: "Repeated identical" (C3 7x5),
   "Varying, holds" (C3 0,1,0,2,0) and "Boundary" (C3 0..3) would now read OTHER (REF), not EXTENDS
   or HOLDS (`pe2_trace.py`, "C3 7x5"). The round-1 traces supersede them (`pe-design.md:13`), but
   the repeated-identical and varying traces that rule 7 asks for are not restated under the OFF
   rule. Documentation only; this run's C3 and C4 are all 0.
2. Every condition's OUT is set two instructions after `DIRH` (S:1619-1621), so for about 4 clocks the
   smart pin runs with the previous condition's OUT (C3 starts with C2's OUT high). 10,000 clocks
   settle before the sample, and the condition is then held for two more IN rises; no effect is
   visible (C3 0 in 30 of 30). Recorded because the record should not imply OUT was set before the
   pin started.

---

## Part B — ruling on the first read (`pe-analysis.md`), written after Part A

### B0. Overall

The first read agrees with Part A cell for cell: the raw table (its 2.1 = my A1), every TESTS / INFO /
Z TESTS cell, the 24 readings, the 13 headlines and both controls. I found no raw value it misread.
Its own rebuild hash equals mine and the design's. It already lists the point the dispatch asks
about, that the run cannot show the DAC drives the pin at TT=%01 ((a) *not tested*, §6). What I change
is wording in three records, two statements in its "unexplained" section, one citation, and the scope
notes of two finding candidates.

Citation checks: SD:3796-3800, :3925, :3927, :3940, :3944, :3957, :3961 ok; **HM:904-906 ok** ("0x | OUT
enables DAC in DAC_MODE", the document conflict is real); ledger `:21` next free `EF-219` ok;
`RUN-SHEET-VISIT-2.md:14` ok ("No power-cycle is needed"); `pe-review-3.md:116-121` has the round-4 fix
check (the design calls the same build "round 3", `pe-design.md:4`, §12: a naming difference between
the two documents, same hash). Served anchors checked with `grep -n`: `silicon_errata.yaml:104-107,
:115-116`; `wrpin.yaml:61-66, :148-151`; `smart_pins.yaml:26, :377, :413, :415-416`;
`smart-pin-00010…yaml:45, :47, :58, :78, :91, :101, :112, :175, :185`; `smart-pin-00011…yaml:48, :50,
:83, :101, :109, :121, :154, :200`; `smart-pin-00001…yaml:34, :150`. All match the draft's quotes except
the scope note in candidate 3 (B3).

### B1. The summary (draft §1) and the analysis text

- **Summary table and "In plain terms": agree.**
- **§2.2 "Why the EXTENDS reading is strong"** states an inference as a fact: "So in C4 the pin sat
  where a running ADC toggles about half the time." CU is sampled 10,000 clocks after C4 ends, with the
  pin re-configured (`DIRL`, `WRPIN W_ADC`, `OUTL`, S:1651-1653); C4's own pin voltage is not measured.
  Replace with: "CU shows where the undriven pin sat 10,000 clocks after C4 ended, and there a running
  ADC toggles about half the time; C4's own pin voltage is not measured." And "Alternative (d) … is
  excluded by U" → "is excluded by U for a floating pin" (U does not cover an ADC running on a pin held
  near ground; A3.5).
- **§2.3 period cross-check: agree** (my A3.7 reaches the same, and adds that it shows the X written
  with DIR low took effect).

### B2. Rulings per draft record

**EF-NNN(a) (`%00010`, `%00011`, both pairs) — ACCEPT WITH CHANGES.** The data support every reading
in it (A1, A2). Overstated: the heading's "starts no ADC" is the inference; what both observables show
is "reads as OUT low", against U's floating pin. The drive caveat is right, but its attribution to
EF-054 is wrong. Exact changes:
1. Heading: replace "raising `OUT` with `TT` = `%00` starts no ADC: the pin's read state stays 0 and
   `RQPIN` returns 0 for every completed sample period, exactly as with `OUT` low;" with "raising `OUT`
   with `TT` = `%00` shows no ADC on either observable: the pin's read state is 0 in every sample and
   `RQPIN` returns 0 for each completed sample period read, exactly as with `OUT` low, while the ADC on
   the same pin left undriven reads about half scale;".
2. *Kind:* "erratum-reproduction · boundary-map (E6's region widened from `%00001` to `%00010` and
   `%00011`, in two four-pin groups) · conformance".
3. *Relation to the documents:* open with "contradicts, at `TT` = `%00` (below) · documents-conflict:
   `silicon-doc-text.txt:3800` "OUT enables ADC" against `p2-hardware-manual-text.txt:905` "OUT enables
   DAC" (this run reads the ADC half only)". The draft states the conflict in prose; §1.5.4 asks for
   the label.
4. *Coverage*, third bullet: replace "Z is one whole period after the sample." with "Z is the whole
   period that ends at the second IN rise; it begins at the first rise, 0 to P clocks after the
   read-state sample ends."
5. *not tested*, the drive-setting bullet: replace with "Other DAC drive settings (only
   `P_DAC_990R_3V` was run; the served examples use `P_DAC_124R_3V`, and the `%00011` file also
   `P_DAC_600R_2V` at `:101` and `:154`); other X and Y; Y near the rails."
6. *not tested*, the `OUT`/`DIR` bullet: replace "the rig raises `OUT` two clocks after `DIRH`" with
   "the rig raises `OUT` two instructions (about 4 clocks) after `DIRH`, so for those clocks the smart
   pin runs with the previous condition's `OUT`".
7. *not tested*, the drive bullet: replace "EF-071's "the fast DAC drives the pin" rests on the table
   and EF-054, not on this run." with "The served "the DAC drives the pin while the ADC runs" rests on
   the `%TT` table (`silicon-doc-text.txt:3797` "x1 = output enabled"; `p2-hardware-manual-text.txt:903`,
   `:905`), not on EF-071's data or this run's; EF-054 measured drive only in the smart-pin-off cog-DAC
   mode."
8. *not tested*, add: "The pin's voltage in any condition; an ADC running on a pin held near ground (U
   covers the floating pin only; the 1x reading at 0 V is inferred from EF-024, not measured)."
9. *Support* (common): "Re-derived by a second reader 2026-11-13 (`pe-second-read.md`)."

**EF-NNN(b) (EF-071 on P2/P3) — ACCEPT WITH CHANGES.** Readings right (A1, A2). Two words too strong,
one citation not supported, and the run-1 regression role is missing. Exact changes:
1. Heading: replace "`RQPIN` 0 over every 65,536-clock period" with "`RQPIN` 0 over each 65,536-clock
   period read, 5 per condition per pair".
2. *Kind:* append "· regression (run 1 against EF-071: the reading matches; the C2 level does not, see
   *Support*)".
3. *Coverage*, second bullet: replace "Z = 0 cannot be a wrapped full count at P = 65,536, because" with
   "Z = 0 is not taken as a wrapped full count at P = 65,536, because", and replace "The residual window
   gap is stated in `pe-design.md:330` and ruled acceptable in review 3 (round 4)." with "The residual
   window gap (the read state and Z cover different spans of time) is stated in `pe-design.md:330`; the
   reviews did not address it further." (`pe-review-3.md` has no mention of the windows; its round-4
   check covers R3-SF1 only.)
4. *Support:* add "On P4/P5 the C2 level (2,129..2,158) lies above both EF-071 ranges: 36 above run 1's
   highest (2,093) and 112 above run 2's (2,017); P2/P3 (2,091..2,113) meets run 1's top. Not part of
   EF-071's claim; unexplained (the rigs differ in X and Y written, the IN waits and `AKPIN` between
   conditions, the binary and the date). Re-derived by a second reader 2026-11-13."

**EF-NNN(c) (IN and `RQPIN` with the ADC off) — ACCEPT WITH CHANGES; keep it separate** (the
draft's own recommendation; it is a different, code-relevant fact, and it rests on the judged Z TESTS
`check ok` and `Z(Cn) ref ok` lines, so the pre-registered and re-derived results agree, §1.5.3).
Overstated: "while the ADC is not running" is the C4 inference again; "the sample period still
completes" is not shown (only that IN rose within the wait); "the ADC running at mid-scale" mislabels
the condition. Exact changes:
1. Heading: replace "while the ADC is not running (`OUT` low at `TT` = `%00` or `%01`, or `OUT` high at
   `TT` = `%00`), the sample period still completes and raises IN, and `RQPIN` returns 0 for the
   completed period; with the ADC running at mid-scale it returns about half the period (129..133 of
   256; 33,048..33,776 of 65,536)" with "in the conditions read as ADC-off (`OUT` low at `TT` = `%00` or
   `%01`, and `OUT` high at `TT` = `%00`), IN still rises (two rises after an `AKPIN`, each within the
   200,000-clock wait, in 90 of 90 accumulations) and `RQPIN` then returns 0; with `OUT` high at `TT` =
   `%01` it returns 50.4 to 52.0 % of the period (129..133 of 256; 33,048..33,776 of 65,536)".
2. *Relation to the documents*, IN bullet: append "as far as tested: the rises arrived; their timing
   against the period was not measured."
3. *not tested*, second bullet: "to within 1.3 %" → "to within 1.3 percentage points".
4. *Support:* "Re-derived by a second reader 2026-11-13."

### B3. The draft's unexplained items and finding candidates

**Unexplained 1 (read-state duty above Z/P) — agree it is unexplained; two corrections.**
- The draft says "Five samples per condition do not separate it from window-to-window variation." In the
  two `%00001` runs they do: every read-state sample lies above every Z/P (min read state − max Z/P =
  +0.44 and +0.43 points, `pe2_duty.py`). By the program's own `sep` rule the two observables separate
  there. In the P = 256 runs they overlap. Replace with: "In runs 1 and 4 (P = 65,536) every read-state
  sample lies above every Z/P; in the P = 256 runs the ranges overlap."
- Units: the draft's "+0.3..+1.3 %" (§7) are percentage points (fractions +0.0028..+0.0127).
- I add, as hypotheses only (A4.1): a 6-clock-stride read aliasing against the bitstream; the different
  windows (the draft's); the read state also spreads 2-3x wider than Z/P.
- No reading depends on it (agree).

**Unexplained 2 (P4/P5 `%00001` C2 against EF-071) — agree it is unexplained; the size is overstated.**
"About 100 counts above EF-071's ranges" (§3, §6) → "36 above EF-071 run 1's highest (2,093) and 112
above run 2's (2,017); the mean is 114 and 155 above the two ranges' midpoints; P2/P3 meets run 1's
top" (`pe2_duty.py`). Also "Y is unused in `%00001` (SD:3921-3929)" → "Y is not named for `%00001` in
SD:3921-3929" (silence, not a statement). It is not a regression mismatch: EF-071 published no value
baseline, and the reading needs only 1..4095.

**Unexplained 3 (host timestamps) — agree.** Not evidence for or against anything.

**Candidate 1, E6 (`silicon_errata.yaml:104-106`) — what the evidence supports.** I checked the served
lines (B0). Stephen decides the wording; this is what the data carry:
- **`:105` "The other DAC smart-pin modes (%00010 and %00011) were not tested" is now stale**, once
  (a) is accepted. In both modes the E6 effect as `:106` words it ("Raising OUT does not start the ADC;
  the pin reads exactly as with OUT low") was observed: read state 0, `RQPIN` 0, 20 of 20 each per mode,
  on P4 (P4..P7 group) and P2 (P0..P3 group). `%00001` reproduced on the second pair ((b)).
- **The tested region** for a widened E6: TT `%00` against `%01` only (`%1x` not tested); `P_DAC_990R_3V`
  only; X = 256, Y = `$8080` for the dither modes, X = 0 for noise; two pins (P2, P4); one board; 200 MHz;
  one run; nothing attached (no load on the pin, which is the mode's documented purpose).
- **The effect line can say more**: `RDPIN`/`RQPIN` (here `RQPIN`) returns 0 each period while IN still
  rises ((c)). That is what a load-measuring program reads.
- **The workaround (`:107`)**: the ADC half (TT bit 0 set, `OUT` high runs the ADC) is shown in all
  three modes on both observables and both pairs. "The DAC then drives the pin while the ADC runs" is
  **not shown by this run and was not shown by EF-071** (C2 cannot be told from a floating pin at a
  mid-scale DAC value, A3.3; EF-071 had no floating-pin control at all). Both `%TT` tables support it as
  a documented statement (SD:3797 x1 = output enabled; HM:903 and :905), so it can stand on Parallax's
  table, but its served source is EF-071.
- **Title** (`:104`, mirrored at `smart_pins.yaml:26`) names the DAC-noise mode only.
- **Classification (not mine to decide, §1.6.1):** across the three modes the data show one trigger
  (TT bit 0 clear, `OUT` high, in a DAC smart mode) and one workaround (TT bit 0 set). That fits "one
  trigger, one window, one workaround", which is the test for one erratum rather than three. It is a
  fit, not a ruling.

**Candidate 2, `wrpin.yaml:148` — confirmed as stated, and one more line.** `:148` says "%SSSSS =
%00001 to %00011", sourced (`:151`) to EF-071 alone, and `:61-66` says the same for all three modes.
Before this run that was a three-mode claim on a one-mode measurement, and `silicon_errata.yaml:105`
said "not tested" for two of the three. The served tree contradicted itself. A likely origin, not
established: EF-071's own heading is worded for "a DAC smart-pin mode" though it tested `%00001` only.
After (a) is accepted, the three-mode condition at TT `%00`/`%01` is supported, `:151` needs the new EF,
and the two files must say the same thing. Also `:150` ("The DAC then drives the pin while the ADC
runs") carries the same EF-071 attribution as `silicon_errata.yaml:107`.

**Candidate 3 (`smart-pin-00010` / `00011`) — agree, one scope correction.** "Those examples use
`P_DAC_124R_3V`" is not right for the `%00011` file: `:101` and `:154` use `P_DAC_600R_2V`. Neither drive
setting was tested here (990R only).

**Candidate 4 (`smart_pins.yaml:377`, `:415`) — agree; widen the drive point.** The "the DAC drives the
pin while the ADC runs" sentence sourced to EF-071 is in six served places, not one:
`silicon_errata.yaml:107`, `wrpin.yaml:150`, `smart_pins.yaml:415`, `smart-pin-00001…yaml:34` and
`:150`, `smart-pin-00010…yaml:47`, `smart-pin-00011…yaml:50`. Each should be sourced to the `%TT` table,
or say it was not measured. This is a KB YAML item for the YAML pass (the carve-out in CLAUDE.md), not
a bench result.

**Candidates 5 and 6 — agree.**

### B4. Disagreements with the first reader, in one list

1. §2.2: "in C4 the pin sat where a running ADC toggles" is an inference; U excludes (d) for a floating
   pin only (B1).
2. (a) heading "starts no ADC" → observation wording (B2 (a) 1).
3. (a) *not tested*: the drive claim does not rest on EF-054, which is the smart-pin-off mode (B2 (a) 7).
4. (a) Kind needs `boundary-map`; Relation needs the `documents-conflict` label.
5. (b) "every 65,536-clock period" and "cannot be a wrapped full count" too strong; "ruled acceptable in
   review 3 (round 4)" not supported by `pe-review-3.md` (B2 (b)).
6. (b) Kind needs `regression` for run 1.
7. (c) heading: "while the ADC is not running", "the sample period still completes", "the ADC running
   at mid-scale" (B2 (c)).
8. Unexplained 1: the two observables do separate in the `%00001` runs; units are percentage points.
9. Unexplained 2: "about 100 counts above EF-071's ranges" overstates against run 1 (36).
10. Candidate 3: the `%00011` examples also use `P_DAC_600R_2V`.
11. Candidate 4: the EF-071 drive attribution is in six served places.

### B5. Rulings

| Record | Ruling |
|---|---|
| EF-NNN(a) `%00010` / `%00011` at TT `%00` and `%01`, both pairs | **ACCEPT WITH CHANGES** (B2 (a) 1-9) |
| EF-NNN(b) EF-071 on P2/P3 (and reproduced on P4/P5) | **ACCEPT WITH CHANGES** (B2 (b) 1-4) |
| EF-NNN(c) IN rises and `RQPIN` = 0 in the ADC-off conditions | **ACCEPT WITH CHANGES** (B2 (c) 1-4); keep it a separate record |

The program's pre-registered verdicts and my re-derivation agree in every cell, so §1.5.3's condition
for writing the EFs is met. No supersession (agree with draft §6): EF-071 stays frozen; it is reproduced
on its own pair by a different binary and construction.

---

## C. What I could not check

* A recompile (I hashed the container `.bin`; the arbiter and the first reader rebuilt it).
* That the downloaded image is that file beyond its name, size and mtime (the log has no hash).
* The operator's statements: bare board, no jumpers, no power-cycle, load 1 of 5.
* VIO, and the pin voltage in any condition (not measured by the rig).
* The worker's cog listing (relied on review 3's round-4 check, `pe-review-3.md:120-121`).
* EF-054 and EF-024 were taken from the ledger, not re-derived.

## D. Deviations from the dispatch's process rules

* None that I know of. Shell use was read-only (`grep`, `find`, `ls`, `sha256sum`) plus one `mkdir -p`
  for the scratch folder. The three scripts were written with the Write tool into `pe2/` and one was
  corrected with Edit (two expected values in `pe2_trace.py` that I had set wrong before running it;
  the classifier code was not changed). Nothing outside `pe2/` and this report was changed; nothing
  was compiled or committed.
