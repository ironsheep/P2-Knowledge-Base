# P-M (Visit 2) — second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `debug_261113-102930.log` (git-ignored; L = line), program `test-evidence-trust-pm-smart-pin-modes.spin2`
(S = line, commit 65e67b23, clean in the working tree), design `pm-design.md` (D§ = section) and its two
reviews. Second reader: re-derived from the RAW rows, then ruled on the first reader's draft `pm-analysis.md`.

**Order kept.** Part A below was written from the program, the design and reviews, the VO rows
(VO-J-082…085), the prior EFs the design names and the raw log, before I opened `pm-analysis.md`.
Part B was written after.

Script (scratchpad, nothing reused from `pm1/`):
`/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pm2/rederive.py`,
run as `python3 -I rederive.py <log>`. It parses every RAW row and re-computes the PATH gate, the M4 CTL / M4R / DOC
classes, the S571 flag words under both precedences, every M4 mode cell under the nominal and the as-run
pairing, M5, M6 (with a Z carry-over check), M3a (model per arm from s1, loops, tend), M3b (means, gates,
input-mode classes, C flag), M9C and all 31 M9 cells against exact rational models. Every figure in Part A
comes from that script unless it is a single raw value quoted with its line.

Run conditions taken from the dispatch, not from the log: bare board, no jumpers, 200 MHz, `pnut-ts -d`
v1.55.12, no power-cycle, load 3 of 5 on 2026-11-13 after P-E and P-F (which used P2–P6).

---

## Part A — re-derived from the raw log

### A0. Gates (before any reading)

| Gate | Check | Result |
|---|---|---|
| Binary identity | L14 `Size: 33434 bytes`; the container `.bin` is 33,434 B; the rebuild hash `e961fb0e…` was confirmed by the arbiter (not re-done here) | pass |
| Program identity | `git log -1` on the `.spin2` = 65e67b23; `git status` shows it unmodified | pass |
| Constants | `pins_ok()` passed (no RIG FAIL line after the legend, L20-25). **It does not check the flag word of the cells `m4build` writes at run time (S562-572)**; see A1 | pass, with a blind spot |
| No hung / trapped run | `grep -c "HUNG\|TRAP\|~$\|RIG FAIL\|OTHER\|NO READING"` on the log = 0 | pass |
| CTL PATH | L26-28: five routes 1024/0 in each of 3 repeats; L29 PASS | pass |
| Carry-over from P-E / P-F | not visible in the log; every run starts with `pinclear` (S598) and a RAM download restarts the chip | not checked beyond that |

### A1. M4 — the S571 defect, what ran, and what survives

**What the builder wrote.** S571 `cells[n * CL + 4] := o * F_OUT | pr * F_PRE`. With `|` binding tighter
than `*` in Spin2 this is `o * (F_OUT | pr) * F_PRE` (the arbiter's CON check: K00 = 0, K01 = 0, K10 = 2,
K11 = 2). Loop order S563-565 is TT, then OUT, then pre-charge from 1 to 0. The worker reads bit 1 as the
pre-charge level (S2197-2200, `DRVC` on P4, P5, P6) and bit 0 as OUT (S2205-2207, `OUTC` on P4 and P5,
which overwrites the OUT that `DRVC` left), bit 2 as the normal-mode drive (S2211-2213).

| Cell | Nominal (what the classifier assumes) | Built flags | Ran as |
|---|---|---|---|
| 0 | TT00 OUT0 pre-high | `%000` | TT00, OUT 0, pre-**low** |
| 1 | TT00 OUT0 pre-low | `%000` | TT00, OUT 0, pre-low |
| 2 | TT00 OUT1 pre-high | `%010` | TT00, OUT **0**, pre-high |
| 3 | TT00 OUT1 pre-low | `%010` | TT00, OUT **0**, pre-**high** |
| 4-7 | TT01, as 0-3 | as 0-3 | TT01, as 0-3 |

No built word has bit 2, so no mode cell was driven by `DIRH` by mistake (every one took the `WXPIN` path).

**The silicon shows the same table independently.** In every non-pair mode arm P6 is a plain Hi-Z pad
pre-charged with P4 and read by its own `TESTP`; its column reads 0, 0, 1024, 1024, 0, 0, 1024, 1024 in all
15 raw rows (L42-52, L59-65). That is the as-run pre-charge of each cell, exactly the table above. In the
USB arm P5's pad (on P6) shows the same pattern.

**Consequences for the program's readings.**
- The classifier pairs cells (2j, 2j+1) as pre-high / pre-low (S740, `c4`). Every such pair had the
  *same* pre-charge, so a pad that follows its pre-charge classifies L or H, never F, and the P6 float
  control classifies L or H, never F.
- So the five lines `M4 %11000 / %11001 / %11010 / %11101 / %11111 … codes N N N N -> NOT SEPARABLE (in-cell
  float control failed)` (L45, L49, L53, L62, L66) are made by the defect. The float control did not fail;
  it was never formed.
- The two lines `M4 %11011 P4 / P5: codes L H L H -> HELD WITH TT=%00 [held = drive or pull …]` (L57, L58)
  are what a pad that **follows** its pre-charge prints under the defect. Read with the as-run conditions
  (below) the same rows show no hold at all. The printed reading is false and must not be quoted.
- Every pre-registered M4 code needs the OUT 1 positions (D§5 M4-out, S127-135). OUT 1 never ran in any
  mode cell. **No pre-registered M4-out reading exists for any of the six modes: all 48 mode cells × 3
  repeats are void as readings.** The test must be fixed and re-run (§1.5.3: a withheld verdict is never
  overridden from the raw lines).

**What the void rows show under the conditions that did run** (observation for the re-run's predictions,
not a reading, not for the ledger). Regrouped by TT at OUT 0: pre-high cells (2, 3 / 6, 7) against pre-low
cells (0, 1 / 4, 5); both regroupings agree, in every repeat:

| Mode (pad observer) | TT00, OUT 0 | TT01, OUT 0 | P6 own-pad control, regrouped |
|---|---|---|---|
| `%11000`, `%11001`, `%11010` (P4 pad on P5) | pre-high 1024, pre-low 522-530 (10-18 + 512): **X** | **L** (0 under both) | F, F |
| `%11011` (P4 pad on P3; P5 pad on P6) | **F** on both pads | **F** on both pads | none (pair arm) |
| `%11101`, `%11111` (P4 pad on P3) | **F** | **L** | F, F |

- For `%11101` / `%11111` and the three ADC modes, TT01 at OUT 0 held the pad low; whether TT01 follows
  OUT is not seen (OUT 1 never ran), so "AS THE TT RULE" and "TT=%01 HOLDS LOW REGARDLESS OF OUT" are
  not told apart.
- For the ADC modes at TT00 the pad behaves exactly as M4R's normal-mode loading cell (below): a pre-low
  pad reads high from inside the first half-window on. No pre-registered class covers this (X → `OTHER`
  in `lname4`, S812-813).
- For `%11011` both pads followed the pre-charge at TT00 and TT01 with OUT 0. An F cannot be produced by
  a hold, so with OUT 0 no drive and no pull (such as SD:4583's 15k host pull-downs) acted within the
  ~62 µs window. This is the opposite of the printed line.

**What survives: the cells from the DAT tables `m4ctl` (S2013-2024) and `m4rt` (S2028-2037).** Their flags
are written as constant expressions with no `*` (checked), and the silicon confirms them: in every pair
P6's own pad reads 1024 / 0 (F), so the two cells of each pair had opposite pre-charges.

| Line | Re-derived | Agrees with print |
|---|---|---|
| CTL M4 (L30-33) | cell 0 P3 1024 with P6 0 (pre-low), cell 1 P3 0 with P6 1024 (pre-high); cells 2/3 P3 F and P6 F; 3 of 3 | yes, PASS |
| CTL M4R route (L34-37) | P5 1024 / 0 for plain P4 driven (cells 0/1) and `P_ADC_1X` P4 driven (cells 4/5); plain Hi-Z (2/3) P5 F, P6 F; 3 of 3 | yes, PASS |
| M4R ADC loading, OUT 0 (L38) | cells 6/7 (normal mode, `P_ADC_1X`, DIR low, OUT 0): P3 590/516, 558/481, 610/456 (strictly inside 0..1024: EXERCISED); P5 1024 / 528 (512+512 / 16+512) in all 3 repeats: class **X**; P6 F | yes, LOAD SEEN (class X) |
| M4R ADC loading, OUT 1 (L39) | cells 8/9, OUT 1: P3 573/498, 582/483, 588/481; P5 1024 / 529, 529, 528 (17+512 or 16+512): **X**; P6 F | yes, LOAD SEEN (class X) |
| DOC `%11100\|P_OE` (L40) | cells 4-7 (X 7, no WYPIN): P3 0 under both pre-charges at OUT 1 and at OUT 0 → L, L; P6 F, F; 3 of 3 | yes, AS DOCUMENTED (SD:4660) |
| DOC `%11110\|P_OE` (L41) | cells 8-11: P3 1024 under both pre-charges, OUT 1 and 0 → H, H; P6 F, F; 3 of 3 | yes, AS DOCUMENTED (SD:4714) |

Two facts in the loading rows that the printed line does not carry:
- **The pre-low pad crosses, the pre-high pad is also moved.** P5 reads the pre-low pad high in only 16-17
  of the first 512 reads and in all 512 of the second (12 clocks per read, so the first half is ~31 µs). In
  the pre-high cell P5 stays 1024, but P3 (the ADC's bits, EF-071's route) reads 558-610 of 1024 against
  861-862 for the same pin *driven* high (cell 4) and 183-190 driven low (cell 5). By the ADC's own measure
  the floating pre-high pad sits well below the driven rail, and the pre-low pad well above the driven low
  rail, over the window. The logic observer only shows the crossing on the low side.
- **EXERCISED does not rest on a drifting pad.** Review 2's N15 notes that a pad drifting through the
  threshold could also give an intermediate P3. In the pre-high cell P5 never left high, so P3's 558-610
  there is the ADC's bits, not a pad crossing.

These cells ran in **normal** mode (`P_ADC_1X` alone, no smart mode, TT bits 0). They say nothing directly
about a smart ADC mode in reset (§11, review round 3).

**Nothing outside `m4build` is affected.** The arms of M5, M6, M3a, M3b and M9 take their words from the DAT
arm table, and S571 is the only line in the program that mixes `*` with `|` or `&` without parentheses (a
grep of the `.spin2` for `*` next to a bitwise operator finds S500, S566, S757, S782, S1941, S1953, all
parenthesised, and S571).

### A2. M5 (L67-86)

| Mode | fN / fA / fK (every repeat) | Overflow period N / A / K | Pad pN / pA / pK | IN reading | Pad reading |
|---|---|---|---|---|---|
| `%00111` duty | 1616 / 416 / 416 | 1582 / 1582 / 1582 | 1496 / 296 / 296 | S = 1200 ≥ 4B; \|fK−fA\| 0 ≤ B; \|fK−fN\| 1200 ≥ S−B → **KEPT** | S 1200 → **KEPT** |
| `%00110` freq | 1616 / 416 / 416 | 1582 / 1582 / 1582 | 704 / 8 / 8 | **KEPT** | S 696 → **KEPT** |

Gate: S ≥ 400, periods equal (difference 0 ≤ 20), no NONE, 3 of 3 repeats identical. Agrees with L76 and
L86 (READING KEPT, both modes). A ≈ 4B (416) and N ≈ 16B (1616) as D§5 expects.

What is established: in `%00111`, a phase `$C000` written into X[31:16] by `WXPIN` while DIR is low (50
clocks after entering reset by DIRL and 50 clocks before DIRH, S2257-2267) is in force after DIRH; the K
arm is indistinguishable from the arm whose phase is written after DIRH. The same holds for `%00110`, as
SD:4006 says ("even during reset"). For `%00110` the result also shows that Z[31:16] holds the written phase
at DIRH: it does not separate SD:4014 ("Z[15:0] is set to zero") from the HM's "Z is set to zero" for
Z[15:0], and it shows that whatever zeroing reset does, it does not undo a later `WXPIN` in reset. For
`%00111` SD:4031 also says "Z is set to zero" during reset; the result shows a `WXPIN` issued during reset
survives to DIRH.

Unexplained, not chased: in both modes IN rises about 112-120 clocks (about one base period) after the pad
shows the event (duty: pad 1496 vs IN 1616; A 296 vs 416; frequency N: Z[31] at 704 = 8 additions with the
first near t = 0). The readings are relative and do not depend on it.

### A3. M6 (L87-120)

- TX-K+ (L87-89): c_pre 0, first 1, 9 transitions, last 0, IN 1, 3 of 3. The 9 transitions and the final 0
  are exactly W1 `$A5` then W2 `$3C` LSB-first after a release at 1 (my count of the bit sequence), so this
  run repeats EF-090 arm A on a pad reading. TX-K− (L90-92): c_pre 0, first 1, 0 transitions, last 1, IN 0.
  CTL M6 TX PASS (L96) re-derived.
- TX-S (L93-95): c_pre 0, first 1, **1 transition, last 0**, IN 0, 3 of 3 → `txcls` 2 = **ONE SHIFT ON ITS
  OWN RELEASE RISE** (L97). Reading of the pre-registration: the pad rose at release (W1's LSB 1, as TX-K−
  shows with no clock), that rise reached B (the pin's own read state, `P_SYNC_TX|P_OE` has B selector
  `%000`), one shift put out b1 = 0, and nothing moved again in 2048 samples (~37k clocks). TX-K− differs
  from TX-S only in the B selector, so W2's write alone does not move the pad.
- RX-K+ (L98-100) IN 1, top byte `$A5`; RX-K− (L101-103) IN 0: CTL M6 RX PASS (L116).
- RX-a (L104-106): IN 0 in 3 of 3 → **NOT OBSERVABLE** (L117), as pre-registered; not a verdict.
- RX-b (L107-109): premise 8 / 0 (P3 read the own pad 1 after each OUT high and 0 after each low); IN 1,
  byte `$A5` → **WORD OF THE PATTERN** (L118).
- RX-c0 / RX-c1 (L110-115): premise 8 / 0; bytes `$00` / `$FF` → **ZEROS** / **ONES** (L119, L120).

Observation not pre-registered (unexplained mechanism, not chased): the `%11101` shift register Z carries
over between runs on P4. RX-K+ repeat 2's low 24 bits equal repeat 1's Z shifted right 8 (`$A5A5_0000`
after `$A500_0000`), and so on through RX-c1 (`$FF00_0000` after RX-c0's `$0000_00A5`); with no clock (RX-K−,
RX-a) Z is unchanged from the run before. Between runs the worker and cog 0 did DIRL, `WRPIN 0` and
`pinclear`, then a new `WRPIN`/`WXPIN` in reset and DIRH. So in this rig neither reset nor a mode write
cleared Z of `%11101`. The served receive page says the state during reset is not documented, and the
M4-in question (IN and Z while DIR is low) was cut by the screen; a user who right-justifies the word
(SD's `SHR D,#32-8`) discards the stale bits.

### A4. M3a (L121-160)

Per arm, every repeat identical in z (only E repeat 1's first event time differs, 1186 vs 1154, which is
the ~32-clock poll period):

| Arm | s1 / p | z1 z2 z3 z4 | Model of z1 (my computation) | Implied first rise (t1 − z1) |
|---|---|---|---|---|
| Y%00-E | 162 / 33 | 1024 1280 1280 1280 | s ∈ [125, 178] → W = 1024 both ends → **W** | 130 (reps 2, 3) |
| Y%00-L | 770 / 33 | 512 1280 1280 1280 | s ∈ [733, 786] → W = 512 → **W** | 738 |
| Y%00-LL | 3170 / 35 | 256 1280 1280 1280 | s_lo 3131 > X → z1 = T → **WB** (FIRST PERIOD ONLY) | 3138 |
| Y%01-E / -L | 162 / 770 | 640 ×4 / 256 640 640 640 | gap mode, characterization | — |
| Y%10-E / -L | | 1152 1280… / 512 1280… | | — |
| Y%11-E / -L | | 1152 ×4 / 384 1152… | | — |

- Control g_m3a: every Y=%00 arm 4 events, z4 = 1280 = 5T, 3 of 3 → PASS (L148). Premises: c_pre 0,
  ts present in the late arms (602, 3002), s1 present, c_post 128 of 256, n 4 — all hold.
- **M3a-late:** z1 < X (1100) in 3 of 3 Y=%00 arms; model W in E and L, WB in LL → "X COUNTS WALL CLOCKS
  FROM THE START, a late first period completes it" (L158) re-derived. W is separated from P by 256 (E),
  768 (L), 1024 (LL) against a tolerance of 4.
- Start of the X count: from the implied first rises (130, 738), E's z1 = 1024 needs the count to start
  within (−202, +54] clocks of DIRH and L's within (−106, +150]; together within about −106..+54 of DIRH. The
  count starts at the measurement's start, not at the first period's start (that would give 1280).
- LL: X elapsed with no period begun, and the measurement then completed after exactly one whole period
  (256), not empty (0).
- **M3a-restart** (L159): z2..z4 = 1280 ≥ X in 3 of 3; the first-event spacings 1262-1294 (poll ±32) show the
  later measurements back to back. A restart of the X count at the RDPIN (~30 clocks after the edge) would
  give 1024, so these rows are consistent with no restart on the RDPIN acknowledge in `%10101` (not a
  pre-registered reading; characterization only).
- **M3a-gap** (L160): Z < X in 4 of 6 (Y%01 E and L, Y%10 L, Y%11 L); Y%01 E gives 640 < X in every
  measurement, steady state included. Characterization, no model pre-registered.
- Relation: SD:4244 ("until X clock cycles elapse and then any period in progress completes") and the
  first mode accumulating "time within each period" (:4246) are consistent with W; no source states Z can
  be below X. The raw-log prediction from EF-097's log (D§2) is now measured; that log line is still not a
  registered result (arbiter's ruling) and grounds nothing here.

### A5. M3b (L161-205)

- Means (rep 1/2/3): C-DH 255, C-DL 0, R-GIO 45/45/45, R-VIO 214/215/215, R-1XH 215/215/214, R-1XL
  46/45/45, O-H 255, O-L 0, O-FH 255, O-FL 0. Spread of C-DH and C-DL 0. Agreement within ±8 of repeat 1:
  every arm.
- Gates: g_adc 45 + 64 ≤ 214, both in 8..247 → PASS; g_dig spread 0, 255 apart → PASS (L191-192).
- **Z above bit 7:** OR over every first, last and OR word of every arm and repeat, masked `$FFFF_FF00` = 0
  → BITS 31..8 ZERO (L193). Applies to PASM `RQPIN`/`RDPIN WC` of the whole Z.
- **Input mode:** high side |R-1XH − DH| = 40 ≥ 12, |R-1XH − R-VIO| = 1 ≤ 12 (premise holds), |O-H − DH| = 0
  → DIGITAL; low side |R-1XL − DL| = 46, |R-1XL − R-GIO| = 1, |O-L − DL| = 0 → DIGITAL → **NEEDED** (L194).
  Without an ADC input mode the scope samples are 255 / 0 for the own pad driven high / low, equal to the
  digital references; with `P_ADC_1X` they are 215 / 46, equal (±1) to the VIO / GIO references.
- C flag: 64 of 64 when mean < 64, 0 otherwise, in all 10 arms × 3 → AS THE ARMING TABLE (L195-204),
  characterization.
- O-F: 255 / 0, within 3 of DH / DL → FOLLOWS THE PRE-CHARGE (L205), characterization; read within ~44 µs
  of release, inside the 62 µs M4 CTL proves.

### A6. M9 (L206-343)

- M9C: half = 2, 37, 100, 5000 from dt / count; z = N·2·half exactly (|diff| 0) with IN, 3 of 3 → PASS
  (L218).
- Grid: all 31 cells × 3 repeats have IN and agree. **z2 equals M0 = N·X·2^32/Y to within 0.23 clock in
  every cell** (exact rational model; z2 = floor(M0) in each), against a tolerance of X + 6 and a separation
  to the nearest other model of 8,325 (X 1000) to 2,097,152 (X 1). Per-cell sets: `%1001` for the five X = 1
  cells (M0 = M3 there), `%1000` for the 26 others; AND `%1000` → **READING M0** (L343) re-derived.
- BACK-TO-BACK: wall2 − z2 in −12..+12 in every cell (characterization).
- Coverage: X 1, 2, 3, 10, 100, 1000; Y from `$0001_0000` to `$7FFF_FFFF` (7 values, the 31 cells of the
  arm table S2096-2126); periods 8 to 655,360 clocks; 200 MHz; output observed through `%10011` on the
  neighbour pin. Not tested: X[15:0] = 0, Y > `$7FFF_FFFF`, a nonzero phase, other clocks.
  *[Corrected after Part B: I first wrote "the 31 cells the grid rule keeps". The rule as written keeps 36;
  `checks.py` confirms the draft's 3.6: Y = `$2000_0000` was run at X = 1 only.]*

### A7. Printed lines compared with Part A

Every printed reading of M5, M6, M3a, M3b, M9, CTL PATH, CTL M4, CTL M4R, both M4R loading lines and both
DOC lines agrees with my re-derivation. The seven M4 mode-arm lines (L45, 49, 53, 57, 58, 62, 66) are
products of the S571 defect: five print NOT SEPARABLE for a control that was never formed, two print a HELD
reading that the as-run rows contradict.

### A8. Unexplained or unregistered, recorded not chased

1. `%11101` Z survives DIRL, `WRPIN 0` and a new mode write on the same pin (A3).
2. NCO IN about one base period after the pad shows the overflow, both modes (A2).
3. In normal mode with `P_ADC_1X` and DIR low, the ADC reads a floating pre-high pad well below the driven
   rail (A1); mechanism (input load toward mid-supply, EF-024's centred window) is a guess, not tested.
4. `%11011` with OUT 0 showed no pull at TT00 or TT01 (A1, void rows): if the re-run confirms it, SD:4583's
   pull-downs are not active in reset in host mode with this X.

---

## Part B — ruling on the first read (`pm-analysis.md`), written after Part A

Second script for this part: `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pm2/checks.py`
(`python3 -I checks.py`, no arguments). It computes the intended M4 flag order, how close 2^32/Y is to an
integer for the grid's Ys, the grid rule's cell count, and the M3a first-rise boundary.

### B0. Overall

The first read's readings agree with Part A for every family: the gates, M3a (late, restart, gap), M3b (Z,
input mode, C flag, O-F), M5, M6 (TX-S, RX-a non-result, RX-b, RX-c0/c1), M9, CTL M4, M4R route and loading,
the DOC cells. Its S571 diagnosis (3.1) matches A1: same as-run table, same reading of the P6 column, the
`%11011` printed line ruled false, the DAT tables unaffected. I found no raw value it misread. Where I differ
is wording of six headings, three wrong numbers, the scope of the two M4 side records, and the sufficiency
of the M4 fix.

Citations I checked against the files: S55:453-454 (`|` priority 6, `*` 7) ok; SD:4006, :4014, :4031, :4244,
:4246, :4546, :4644, :4660, :4671, :4673, :4714 ok; served `smart-pin-10101…:6, :12, :32, :41, :45`,
`smart-pin-11010…:54, :127, :134, :135`, `smart-pin-00111…:26`, `smart_pins.yaml:475, :476, :492-498`,
`wxpin.yaml:147`, `smart-pin-00110…:20, :45, :70-72, :164`, `smart-pin-11100…:26, :159`,
`smart-pin-11101…:26`, `spi-implementation-guide.yaml:18-24, :30-45` ok, each says what the draft quotes.
`calc_nco_value` (:70-72) is `(freq_hz * x_div) FRAC _clkfreq`, which is Y = f·X·2^32/clkfreq: the same
relation as M0.

### B1. Disagreements with the first reader

1. **Headline and 3.1, "the in-cell float control caught this".** It caught only the pre-charge half of the
   defect. Its N was itself produced by the defect: the P6 pad ran with the same pre-charge in both cells of
   each pair. OUT = 0 is invisible to it. "One-line fix" understates the re-run's needs (B3 Q1).
2. **3.1 fix, flag table.** The draft gives the expected built flags as `{1,0,3,2}` per TT. The loop order
   (o 0..1, pr 1..0) gives **`{2,0,3,1}`** (`checks.py`). A check written to the draft's table would fail
   on correct code. Also, `pins_ok()` runs before any `m4build` call (S393 vs S592), so it must call
   `m4build` itself.
3. **(a) heading, "so Z is less than X when that rise comes after DIRH".** That is false in general. Under the
   measured model Z < X only when the first rise is late enough (s ≥ 76 for X = 1100, T = 256; `checks.py`).
   A first rise at, say, 30 clocks would read 1280 ≥ X. That boundary was not run (the E arm's rise was at
   about 130).
4. **(c) heading, "samples the ADC only when the WRPIN word also sets an ADC input mode".** Only two M
   settings were compared: none, and 1x (GIO and VIO as references). "Only when" is a claim about every
   other M value. The heading also pairs "215 and 46" with "the GIO / VIO reference readings 45 and 214",
   which is in reverse order.
5. **(e) and finding candidate 4, "it does not transmit a word", and "the `default_example` … cannot send a
   word".** Tested: an 8-bit word `$A5`, continuous mode, ~37k clocks. A 1-bit word (X[4:0] = 0) completes
   on a single shift and was not run, and the served snippet sets no X at all. What is measured is
   narrower and still decides the served line. Primed with an 8-bit word, the configuration shifted one bit
   on its own release rise and stopped, and a clock on another pin cannot reach it (B is the pin's own read
   state, SD:3736). See B4 for the exact wording.
6. **(g) numbers.** "Every Y … has 2^32/Y within 4·10^-9 (relative) of an integer" is wrong for `$0123_4567`:
   2^32/Y = 225.0000063, relative **2.8·10^-8** (the others ≤ 1·10^-9; `checks.py`). The point stands
   (no fractional ratio was exercised). The heading's "output period is X·2^32/Y" must say **mean** period
   over N periods: single periods were not measured.
7. **(h) "crossed … after about 6,000 clocks (30 µs)".** The rig counts highs per half-window. 16 highs in
   the first 512 reads do not locate the crossing. It could equally be scattered reads near the threshold.
   Measured: high in 16-17 of the first 512 reads (~31 µs) and all 512 of the second. "About 8 clocks after
   release" (Applicability) is about 30: DIRL ×3, OUTC ×2, WRPIN ×3, TESTB, WXPIN, WAITX 8 (S2202-2214).
8. **(h) and (i) as standalone ledger entries.** Not justified (B3 Q2). Candidate 8 (cite (i) beside
   `smart_pins.yaml:495, :497`) would put a "held = drive or pull" measurement under the SD's "Output held
   low/high" wording, which reads as a drive. Drop it, or carry the rider.
9. **(b) heading.** It must say PASM2 `RQPIN`/`RDPIN`. The Spin2 methods put C in bit 31 (served :134; the
   house note on RDPIN), so "bits 31..8 read zero" is false for a Spin2 reader.
10. **3.4, "the need screen's M4-in cut (Z while DIR is low) covers it".** The carry-over is seen after DIRH
    in an ordinary read, not while DIR is low, so the cut does not cover it as stated. I agree it changes no
    reading and no code that right-justifies after IN. Keep it as an observation for planning, and correct the
    reason.

Points where Part A adds to the draft (no disagreement):
- **IN does not carry over between runs while Z does.** RX-K− and RX-a read IN 0 right after RX-K+ read IN 1.
  So (f)'s IN 1 is that run's, and its readings do not rest on stale state.
- **M4R EXERCISED is proven without the drift caveat.** Review 2's N15 notes a drifting pad could fake it.
  In the pre-high loading cell P5 never left high, so P3's 558-610 there is the ADC's bits.
- **M3a-restart.** Under W, a restart of the X count at the RDPIN acknowledge would give 1024, not the
  observed 1280. The rows are consistent with SD:4244's "a new measurement begins" at completion. This was
  not pre-registered, so it stays characterization; the draft's "not tested" can say so instead of "no arm
  separates a restart".

### B2. Rulings per draft record

| Record | Ruling | Changes |
|---|---|---|
| (a) `%10101` Z < X | **ACCEPT WITH CHANGES** | Heading, Coverage and Support (B4). Data, controls and model separation re-derived (A4). |
| (b) `%11010` Z above bit 7 | **ACCEPT WITH CHANGES** | Heading names PASM2 (B4). Relation `silent` is acceptable; add "consistent with SD:4546, which names only the 8-bit sample". |
| (c) `%11010` input mode | **ACCEPT WITH CHANGES** | Heading (B4): scope "only when" to the two M settings tested; fix the reference order; put the 44 µs window on the O-F clause. Coverage: add "M[12:10] values other than %000 and the ADC modes 1x / GIO / VIO". |
| (d) `%00111` phase in reset | **ACCEPT WITH CHANGES** | Coverage "not tested" add: a WXPIN issued before reset is entered (DIR high, WXPIN, DIRL, DIRH); write times other than 50 clocks into reset and 50 before DIRH. Relation, `%00111`: add "the phase written 50 clocks into reset survived to DIRH, so the zeroing SD:4031 describes did not overwrite it in this sequence". |
| (e) `%11100` own-pin B | **ACCEPT WITH CHANGES** | Heading scoped to the tested word (B4). Coverage add: 1-bit words (X[4:0] = 0); a window beyond ~37k clocks (2048 samples × ~18). Candidate 4 rewritten (B4). |
| (f) `%11101` own-pin B | **ACCEPT WITH CHANGES** | Heading (B4): the clock edge came from the pin's own output (`P_OE`); the undriven own pad, the case the guide's selector-less MISO reaches, is NOT OBSERVABLE and grounds nothing. Controls add the IN-freshness line (B1). |
| (g) `%00110` period | **ACCEPT WITH CHANGES** | Heading "mean period" (B4); fix 4·10^-9 → 2.8·10^-8 (B1 item 6); Coverage keeps the 36-vs-31 note. |
| (h) M4R ADC loading | **HOLD** | Not a standalone record. Carry it into the M4-out record after the re-run, as the premise reading §11 requires (EXERCISED; LOAD SEEN at OUT 0 and 1), with these rows as the first observation. Fix the crossing-time wording (B1 item 7) wherever it is used. |
| (i) DOC `%11100` / `%11110` | **HOLD** | Not a standalone record. Carry it into the M4-out record after the re-run, under Controls (documented holds read L / H on this rig), with the rider. Withdraw candidate 8. |

Common fields for (a)-(g): *Support* becomes "single run, 3 repeats per arm, identical except where stated;
re-derived by a second reader (`pm-second-read.md`), agrees". Applicability as drafted.

### B3. The arbiter's two questions

**Q1. The M4-out fix and re-run amendment: right, and sufficient?** Each of the four is right. Together they
are not sufficient.
- *Parenthesise S571* `(o * F_OUT) | (pr * F_PRE)`: necessary, right.
- *A `pins_ok` check on the built flag words*: right in intent. Two corrections: the expected order per TT is
  `{2,0,3,1}`, not the draft's `{1,0,3,2}`; and `pins_ok` must call `m4build` (any arm) before checking,
  because it runs before the first `run1`. Check the TT bit of each word too (`w | (tt * TT01)`, S566).
- *USB-pair pre-charge premise*: right. Do it for **every** M4 cell, not only the pair. Read P4's pad (P3),
  P5's pad and P6 once after the release and before the WRPINs (between S2204 and S2208), store the three
  bits in the record, and have the classifier refuse a pair whose two cells did not have opposite
  pre-charges (NOT SEPARABLE, pre-charge premise failed). This catches the defect class in the arm where
  P6 cannot, and it catches it on silicon, not only in CON.
- *Pre-register the X class at TT=%00 "~522-530"*: right that it must be pre-registered: under the current
  table an ADC arm's TT00 X prints OTHER (S796, S812-813). Do not pre-register a numeric band fitted to this
  run. Pre-register the shape: TT00 pre-high 1024 and pre-low strictly inside 0..1024, with P6 F, and M4R
  LOAD SEEN (class X) at the same OUT in the same run → "TT=%00: THE ADC INPUT MOVES THE FLOATING PAD (as
  M4R)". Otherwise X stays OTHER. Under §11 such a reading still claims no drive.
- *Also needed:*
  - (1) Print each cell's built flags (and the stored pre-charge bits) on its RAW line, so the second reader
    can re-derive the as-run conditions from the log. Raw values are always printed (§1.5.3), and the
    flags were the one input not printed.
  - (2) An OUT premise for the cells where the pad cannot show it (TT00 everywhere; `%11011`, whose OUT is
    overridden). The worker can store its own OUTA bit for P4/P5 after the OUTC (S2205-2207).
  - (3) A constructed trace of `m4build`'s output in the design (§1.5.2 rule 7 extended to run-time stimulus
    builders). The §7 traces started from records and never ran the builder, and both reviews read S571 as
    intended.
  - (4) A new build and hash, a design §12 entry, and a delta review of the changed pre-registrations
    (§1.5.2 rule 2).
  - (5) Keep §11's served-text constraints unchanged.
- *Sufficient with those additions.* The re-run repeats every other family. Their readings then carry
  Support "repeated (2)", which adds stability, not coverage (§1.5.5).

**Q2. Do (h) and (i) belong in the ledger, and does the need screen keep them?** Not as their own entries.
- The screen keeps "M4-out: what does the pin **drive** while DIR is low in `%11000`-`%11011`, `%11101`,
  `%11111`" (`need-screen.md:26`).
- It names `%11100` and `%11110` as already stated (SP:495, :497; SD:4660, :4714) and as "the rig's
  controls". §1.5.1: a question a source answers gets no run. The DOC cells answer no open question and
  change no served line (the draft's own *KB* fields add only a citation).
- M4R loading is a premise reading added by review rounds 1-2 (B1, SF6). Its record says *KB: none*. It
  serves the M4-out question by deciding how an ADC-mode HELD may be worded (§11: state EXERCISED; NO LOAD
  SEEN narrows only by inference).
- Both readings are valid: DAT cells, flags verified, P6 F in every pair (A1). Their home is the M4-out
  record written after the re-run: (h) as the premise reading, (i) under Controls, with these rows as the
  first observation. Hence HOLD, not REJECT.

### B4. Exact text changes

**(a) heading** →
"In `%10101` with Y = %00 (A and B on one pin), X counts clocks from the start of the measurement and Z holds
only the time inside periods, so a first measurement whose first period starts late is shorter than X: with
X = 1100 and a 256-clock source whose first rise came about 130, 738 and 3138 clocks after DIRH, Z read 1024,
512 and 256 (the pre-registered ceil((X − s)/T)·T for s < X; one whole period for s > X); the measurements
after the first read 1280 = ceil(X/T)·T — `CONFIRMED`".
*Coverage, not tested,* add: "a first rise before the boundary s = 76 (here Z would be ≥ X; not run)".
Replace "whether an RDPIN restarts the measurement (… no arm separates a restart)" with "a restart on the
RDPIN acknowledge was not pre-registered; measurements 2-4 (1280, back to back) are consistent with SD:4244's
new measurement beginning at completion". *Finding candidate 1:* "with gaps between periods (Y = %01..%11) Z
can be below X in every measurement" → "with Y = %01 Z was below X in every measurement (E arm: 640); with
%10 and %11 only in the late-start first measurement". Mark the Y%01-E mechanism sentence (2.1) as the
reader's inference.

**(b) heading** → "In `%11010` (ADC scope), PASM2 `RQPIN` and `RDPIN` returned Z with bits 31..8 zero in
every read of ten configurations (digital, GIO, VIO, 1x at both rails, no input mode, undriven): only the
8-bit sample (the Spin2 methods return C in bit 31) — `CONFIRMED`".

**(c) heading** → "In `%11010` (ADC scope) with no ADC input mode in the WRPIN word (M[12:10] = %000), the
samples follow the pin's logic level, not the ADC: a pad held high / low by the pin's own output read 255 /
0, as the digital references did; with `P_ADC_1X` the same pad levels read 215 / 46, within 1 of the VIO /
GIO references (214 / 45); an undriven pad read its pre-charge level (255 / 0) within about 44 µs of
release — `CONFIRMED`". Finding candidate 2's ":135 … it is needed" → "an ADC input mode is needed for the
ADC to be sampled (tested: none vs `P_ADC_1X`)".

**(e) heading** → "Synchronous serial transmit `%11100 | P_OE` with no B selector (B = the pin's own read
state), primed in reset with the 8-bit word `$A5` (continuous mode), shifted once and then stopped: the pad
went to bit 0 (1) at release, that rise on its own pad shifted out bit 1 (0), and nothing moved in the next
~37k clocks; no IN — `CONFIRMED`".
*Candidate 4* → "`spi-implementation-guide.yaml:30-34` `default_example`: this configuration, primed with an
8-bit word, sent one bit on its own release rise and stopped (EF-NNN(e)), and a clock on another pin does not
reach its B input. Candidate: keep the snippet as the contrast and say beside it that it does not take the
clock and sends no word; the selector example is the working form."

**(f) heading** → "Synchronous serial receive `%11101` with no B selector is clocked by the pin's own read
state when the pin's own output moves its pad: with `P_OE` and OUT pulsed 8 times it received the 8 bits on
its A input (`$A5` from P5) with IN; with A also its own pad it received `$00` sampling before the edge (X[5]
= 0) and `$FF` at the edge (X[5] = 1). With the own pad undriven (no `P_OE`) no B edge reached it and no
claim is made (NOT OBSERVABLE) — `CONFIRMED`". *Controls* add: "IN does not carry over between runs (RX-K−
and RX-a read IN 0 after RX-K+ read IN 1), while Z does (3.4)".

**(g) heading** → "The NCO frequency `%00110` mean output period is X·2^32/Y clocks: over N rise-to-rise
periods … equalled floor(N·X·2^32/Y) clocks …" (rest unchanged). Coverage: "within 4·10^-9" → "within
2.8·10^-8 (`$0123_4567`; the others within 1·10^-9)". Finding candidate 6: "measured period" → "measured
mean period".

**(d)**: Coverage and Relation additions as in B2.

### B5. The draft's unexplained items and other sections

- 3.4 (`%11101` Z carry): agree it is an observation, not chased. Reason corrected (B1 item 10). It is also
  my A8.1.
- 3.5 (M5 pad leads IN by about B + 20): agree, same as my A8.2. The pad times put the first addition near
  t = 0 after the Y write (frequency N: Z[31] at 704 = 8 additions), and IN about one base period after the
  event. Not established.
- 3.5 (overflow period 1582): the poll-granularity account is plausible and not verified. It is equal across
  N, A and K, which is all the gate needs.
- 3.2 (ADC bits converge to ~54 %): agree. Re-computed: cell 6 315/512 → 275/512 (61.5 % → 53.7 %), cell 7
  239/512 → 277/512 (46.7 % → 54.1 %). With my A1 point, the floating pad is moved under both pre-charges,
  and the logic observer sees only the low-side crossing.
- 3.6 (grid rule 36 vs table 31): agree (`checks.py`: the rule keeps 36; Y = `$2000_0000` at X = 1 only in
  the table).
- 5, candidate 7 (no M4-out candidate; the `%11011` line false under any wording): agree.
- 6 (prior EFs, no supersession): agree. EF-090's arm-A pattern is reproduced by TX-K+'s 9 transitions (my
  count matches the draft's).

### B6. Rig and planning findings from this read

1. S571: an unparenthesised `*`/`|` mix in a run-time stimulus builder, unchecked by `pins_ok`, unprinted in
   the RAW lines, untraced in the design, and read as intended by two reviews.
2. The `%11011` pair arm had no in-cell control, so the defect printed a false HELD instead of a refusal.
3. `pm-analysis.md` 3.1's suggested check table is in the wrong order (`{1,0,3,2}` vs `{2,0,3,1}`). Correct it
   before it enters the design.
4. The grid-rule text (S195-199) keeps 36 cells, and the table runs 31.

---

## C. What I could not check

- The rebuild hash (taken from the arbiter, and from the first read's rebuild, not repeated).
- The operator's board statements (Rev C, crystal, nothing attached, no power-cycle) and VIO.
- Whether a RAM download clears smart-pin X / Y / Z left by P-E / P-F. No reading depends on it: every arm
  writes its own configuration, and the CTL rows pass.
- That OUT was 0 in the `%11011` TT00 and TT01 cells. This rests on the worker code (S2205-2207) and the built
  flags. The pad cannot show OUT there (overridden), and no OUTA readback exists.
- The mechanisms of A8.1-A8.3.

## D. Deviations

- None from the dispatch's process. Part A was written before `pm-analysis.md` was opened. One Part A
  statement (A6's grid count) was corrected after Part B and is marked there.
- Shell use: one plain read-only command per call, with no pipes, redirects or `cd`, except where listed:
  `sed -n` with several ranges in one call to read source and served lines (read-only), and `mkdir -p` of the
  `pm2/` scratch directory.
- Nothing outside this file and `pm2/` was written. No ledger, register, `RESULTS.md`, YAML, test source or
  binary was touched, and nothing was compiled or committed.

## E. Ruling per draft EF

| Record | Ruling |
|---|---|
| (a) `%10101` Z < X | **ACCEPT WITH CHANGES** (B4) |
| (b) `%11010` Z bits 31..8 | **ACCEPT WITH CHANGES** (B4) |
| (c) `%11010` input mode | **ACCEPT WITH CHANGES** (B4) |
| (d) `%00111` / `%00110` phase in reset | **ACCEPT WITH CHANGES** (B2) |
| (e) `%11100` own-pin B | **ACCEPT WITH CHANGES** (B4) |
| (f) `%11101` own-pin B | **ACCEPT WITH CHANGES** (B4) |
| (g) `%00110` period | **ACCEPT WITH CHANGES** (B4) |
| (h) M4R ADC loading | **HOLD**: fold into the M4-out record after the re-run |
| (i) DOC `%11100` / `%11110` | **HOLD**: fold into the M4-out record after the re-run |
| M4-out mode arms (no draft record) | none: VOID (S571); re-run with the B3 Q1 amendments |
