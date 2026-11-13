# P-M smart-pin modes, Visit 2: first-reader analysis (2026-11-13)

First reader. Method (AUTHORITATIVE-SOURCES §1.5.3): gates first; every cell derived from the raw `RAW` rows against the pre-registered readings in `pm-design.md` (§5, §10, §11) and the source header (`S:69-199`); the program's own reading and `VERDICT` lines were opened only afterwards, to compare.

Log (git-ignored; cited `L<n>`): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/logs/debug_261113-102930.log` (348 lines, 2026-11-13 10:29:30-36 local; load 3 of the five Visit-2 loads).
Program (cited `S<n>`): `.../campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pm-smart-pin-modes.spin2`, commit `65e67b23`, unmodified in the working tree.
Design and reviews: `engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pm-design.md`, `pm-review-1.md`, `pm-review-2.md`; need screen `need-screen.md` (same folder). Rows answered: VO-J-082, VO-J-083, VO-J-084, VO-J-085.

**Headline.** Every control passed and nothing hung. M3a, M3b, M5, M6 and M9 agree with my re-derivation from the raw rows, and I propose them. **The M4-out mode arms (arms 3-8) are not results.** A Spin2 precedence defect in the stimulus builder (`S:571`) ran every mode cell with OUT = 0, and with the pre-charge following the nominal OUT bit instead of the nominal pre-charge bit (section 3.1). For five arms the in-cell float control caught this and printed NOT SEPARABLE. The `%11011` USB pair has no in-cell control, so its printed reading "HELD WITH TT=%00" (L57-58) is **wrong**: the raw rows show both pads following the pre-charge, so they were not held. That line must feed nothing. M4-out needs the one-line fix and a re-run.

---

## 0. Binary, board and counts

| Item | Value |
|---|---|
| Binary the log downloaded | `test-evidence-trust-pm-smart-pin-modes.bin`, **33,434 bytes**, "Modified: 2026-11-13T07:02:25.358Z" (L14); checksum SUCCESS, downloaded to RAM (L16-17). The log carries size and mtime, no hash. |
| Container file | `tests/test-evidence-trust-pm-smart-pin-modes.bin`, 33,434 bytes, mtime 2026-11-13 00:02:25.357 -0700 (= 07:02:25.357Z, the log's mtime), SHA-256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458` (`sha256sum`). |
| Rebuild here | `pnut-ts -d` v1.55.12 on a copy of the source in my scratch dir (`/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pm1/test-evidence-trust-pm-smart-pin-modes.spin2`): "Wrote … (33434 bytes)", SHA-256 `e961fb0e…d5ea458`, **equal to the container file and to the design's build** (`pm-design.md:4`, §8, §11). |
| Identity verdict | log size = container size = rebuild size = expected 33,434; container hash = rebuild hash = expected `e961fb0e…`; log mtime = container mtime to the millisecond. The downloaded image is tied to the hash by size and mtime only (the log has no hash). |
| Board and run | operator: Rev C P2 Edge, 20 MHz crystal, 200 MHz (`_clkfreq`, `S:216`), bare board, nothing attached, no jumpers; `pnut-ts -d` v1.55.12; RAM load; no power-cycle (RUN-SHEET-VISIT-2.md:14 "No power-cycle is needed"); load 3 after P-E and P-F (run sheet row 3, `:27`). The log header line (L21) prints the same pins, clock, NREP and tool version. |
| Carry-over from P-E / P-F (they used P2-P6) | A RAM load runs through the ROM booter, which runs after a hardware reset (`silicon-doc-text.txt:4799`), and RESn "resets the Propeller chip: all cogs disabled and I/O pins floating" (`:240`). The Silicon Doc does not say whether RESn clears a smart pin's X / Y / Z, and this run shows that a smart pin's Z can outlive WRPIN 0 and DIR 0 inside one load (3.4). No P-M reading depends on that, though. Every arm writes its own mode, X and Y before DIRH. Cog 0 runs PINCLEAR on P3..P6 before and after every run (`S:598`, `S:616`), and every worker clears them before DONE (`S:2387-2394`, `S:2676-2683`). The first families measured on these pins prove plain pads route and float as expected: CTL PATH (L26-29), CTL M4 Hi-Z cells (L30-33), M4R plain Hi-Z cells (L34-37). **No reading can carry state from P-E or P-F.** |
| VIO | P0-P7 group as the Edge board supplies it; not measured (matters for the M3b ADC means and M4R). |
| Self-checks | `pins_ok()` passed (no RIG FAIL line; the program ran, `S:393-394`). It checks selectors, image constants, layout and arm families. It does **not** check the run-time M4 cell flags (3.1). |
| Lines | 348 log lines; 329 `Cog0` lines: RAW **234** (= 78 arms x 3 repeats: PATH 3, M4C 3, M4R 3, M4 18, M5 18, TX 9, RX 18, M3a 27, M3b 30, M9C 12, M9 93); CTL 9 (all PASS); VERDICT 4; M4 9; M4R 2; M5 2; M6 5; M3a 9 + restart 1 + gap 1; M3b 11; M9 31; legend 4; PINS 1; END 1 (script `pm1_check.py`). The design estimated about 425 output lines (`pm-design.md` §8); the shape matches §8 line for line, and the count was an estimate. |
| Non-result words | `NOT SEPARABLE` 5 lines (L45, 49, 53, 62, 66), `NOT OBSERVABLE` 1 (L117). None of `HUNG`, `TRAP`, `RIG FAIL`, `NO READING`, `OTHER`, `MIXED`, `NOT EXERCISED`; no line ends in `~` (overflow marker). |
| End | `PINS: P3 P4 P5 P6 cleared` (L344), `=== END ===` (L345), `<END_SESSION>` (L346). Test time 10:29:31.605 to 10:29:36.231 (about 4.6 s), as §8 expects. |

Scripts (mine, in the scratch dir, run with `python3 -I`): `pm1/pm1_check.py` (line counts, M4 re-derivation under the intended and the actual cell conditions, M4R totals, M9 model sets and the grid rule). Scratch compile: `pm1/prec/prec.spin2` (`pnut-ts -l`), the precedence check in 3.1.

---

## 1. Summary

| Question (VO) | Cell | Printed | Status here |
|---|---|---|---|
| Gates | CTL PATH (L29), CTL M4 (L33), CTL M4R route (L37), CTL M6 TX (L96), CTL M6 RX (L116), CTL M3a (L148), CTL M3b ADC (L191), CTL M3b DIGITAL (L192), CTL M9 (L218) | PASS x 9 | all re-derived PASS |
| M3a, VO-J-082 | VERDICT M3a-late (L158) | Z CAN BE LESS THAN X (3 of 3); X COUNTS WALL CLOCKS FROM THE START, a late first period completes it | **agrees; proposed EF-NNN(a)** |
| | M3a-restart (L159), M3a-gap (L160) | Z >= X 0 of 3; Z < X SEEN in 4 of 6 | agrees (characterization, folded into (a)) |
| M3b, VO-J-082 | VERDICT M3b-Z (L193) | BITS 31..8 ZERO IN EVERY READ | **agrees; EF-NNN(b)** |
| | VERDICT M3b-input (L194) | NEEDED | **agrees; EF-NNN(c)** |
| | C flag (L195-204), O-F (L205) | AS THE ARMING TABLE x 10; FOLLOWS THE PRE-CHARGE | agrees (characterization, in (b)/(c)) |
| M5, VO-J-083 | `%00111` (L76), `%00110` (L86) | READING KEPT, READING KEPT | **agrees; EF-NNN(d)** |
| M4-out, VO-J-083 | M4 CTL (L33), M4R route (L37) | PASS, PASS | agree (DAT tables, not affected by 3.1) |
| | M4R ADC loading OUT 0 / OUT 1 (L38-39) | EXERCISED, LOAD SEEN (class X) | **agrees; EF-NNN(h)** |
| | DOC `%11100`, `%11110` (L40-41) | L L / H H AS DOCUMENTED | **agrees; EF-NNN(i)** |
| | `%11000`, `%11001`, `%11010`, `%11101`, `%11111` (L45, 49, 53, 62, 66) | NOT SEPARABLE (in-cell float control failed) | **non-result: rig defect `S:571`** (3.1) |
| | `%11011` P4, P5 (L57-58) | codes L H L H, HELD WITH TT=%00 | **WRONG reading: rig defect `S:571`; raw rows show the pads were not held** (3.1). Not a result. |
| M6, VO-J-084 | TX-S (L97) | ONE SHIFT ON ITS OWN RELEASE RISE | **agrees; EF-NNN(e)** |
| | RX-a (L117) | NOT OBSERVABLE | agrees; non-result as pre-registered (3.3) |
| | RX-b, RX-c0, RX-c1 (L118-120) | WORD OF THE PATTERN; ZEROS; ONES | **agree; EF-NNN(f)** |
| M9, VO-J-085 | VERDICT M9 (L343) | READING M0 X*2^32/Y, 31 of 31 cells | **agrees; EF-NNN(g)** |

---

## 2. Per-item hand-trace (raw first)

### 2.0 Gates

- **CTL PATH** (`S:667-692`; L26-28): 5 routes x 3 repeats, every route 1024/0. PASS (L29).
- **CTL M4** (`S:873-883`; L30-32; cells from the DAT table `S:2013-2024`, flags as literals). Cell order: 0 drive high over a low pre-charge, 1 drive low over a high pre-charge, 2/3 Hi-Z pre-high / pre-low. Cell 0 P3 512+512 = 1024; cell 1 P3 0; cells 2/3 P3 1024/0 (F), P6 1024/0 (F). All three repeats. PASS (L33).
- **CTL M4R route** (`S:889-899`; L34-36; DAT table `S:2028-2037`). Cells 0/1 (plain P4 driven): P5 1024 / 0. Cells 4/5 (`P_ADC_1X` P4 driven): P5 1024 / 0. Pair 1 (cells 2/3, plain Hi-Z): P5 1024/0 F, P6 1024/0 F. All three repeats. PASS (L37). The P3 column in cells 4/5 reads 861 / 190 (rep 1), the ADC's bits at the rails (EF-071's route): 84 % and 19 % of reads high.
- **CTL M6 TX** (`S:1120-1125`): TX-K+ c_pre 0, 9 transitions, IN 1 (L87-89); TX-K− c_pre 0, 0 transitions, last 1 (L90-92). PASS (L96).
- **CTL M6 RX** (`S:1160-1165`): RX-K+ IN 1, Z>>24 = `$A5`, x 3 (L98-100); RX-K− IN 0, x 3 (L101-103). PASS (L116).
- **CTL M3a** (`S:1343-1352`): Y=%00 arms E, L, LL, x 3: n = 4, 4th z = 1280; (1280 + 4) mod 256 = 4 ≤ 8 and 1280 ≥ 252 (L121-129). PASS (L148).
- **CTL M3b ADC** (`S:1531-1537`): R-GIO means 45, 45, 45 (sum 2941, 2921, 2933 / 64; L167-169); R-VIO 214, 215, 215 (L170-172); 45 + 64 = 109 ≤ 214, 45 ≥ 8, 215 ≤ 247. PASS (L191). **DIGITAL** (`S:1538-1546`): C-DH min = max = 255, C-DL min = max = 0, 255 apart (L161-166). PASS (L192).
- **CTL M9** (`S:1722-1743`; L206-217), half = dt / count: knone 12426/6208 = 2, expected 1024·2·2 = 4096 = z; k33 59212/1600 = 37 → 256·2·37 = 18944 = z; k96 44812/448 = 100 → 64·2·100 = 12800 = z; k4996 320012/64 = 5000 → 8·2·5000 = 80000 = z. IN 1, all repeats. Every z is exact (±0). PASS (L218). Half-periods agree with the instruction counts: DRVNOT in REP = 2; WAITX 33 + 2 + DRVNOT 2 = 37; 98 + 2 = 100; 4998 + 2 = 5000.

### 2.1 M3a, `%10101`, X = 1100, T = 256 (`S:1300-1489`, worker `S:2476-2548`)

Raw (L121-147), identical in every repeat except E rep 1's first event time (1186 against 1154, one poll period):

| Arm | ts | s1 | z1..z4 | t1..t4 | loops / tend | p = tend//loops + 1 | s range [s1−p−4, s1+16] | W prediction | z1 | Model |
|---|---|---|---|---|---|---|---|---|---|---|
| Y%00-E | none | 162 | 1024 1280 1280 1280 | 1154 2448 3742 5004 | 156 / 5004 | 33 | [125, 178] | ceil(975/256)·256 = ceil(922/256)·256 = 1024 | 1024 | **W** |
| Y%00-L | 602 | 770 | 512 1280 1280 1280 | 1250 2544 3806 5100 | 155 / 5100 | 33 | [733, 786] | ceil(367/256) = ceil(314/256) = 2 → 512 | 512 | **W** |
| Y%00-LL | 3002 | 3170 | 256 1280 1280 1280 | 3394 4688 5950 7244 | 207 / 7244 | 35 | [3131, 3186] > X | LL branch | 256 = T | **WB (FIRST PERIOD ONLY)** |

- Premises (`S:1275-1285`): n = 4 ≥ 2; c_post 128 in 64..192; s1 present; late arms c_pre 0 and ts present. All hold in all 27 runs.
- The event times give the true first rise: t1 − z1 = 130 (E, reps 2-3), 738 (L), 3138 (LL). Each lies inside its s range, so the W cells are separable (w1 = w2 ≠ PM = 1280).
- **M3a-late**: z1 < X in 3 of 3 arms read; W 2, WB 1, P 0, OTHER 0 → "X COUNTS WALL CLOCKS FROM THE START, a late first period completes it". This matches L149-151 and L158.
- **M3a-restart**: z2..z4 = 1280 ≥ X in every Y=%00 arm, 0 of 3 (L159). Successive events are 1294, 1294, 1262 clocks apart (poll granularity about 33): back-to-back measurements of ceil(X/T)·T. I make no restart claim; the mode is not EF-015's.
- **M3a-gap** (characterization, Y = %01..%11, A = B = P5): Y%01-E z 640 x 4 (< X); Y%01-L 256 then 640 (< X); Y%10-E 1152, 1280 x 3 (≥ X); Y%10-L 512 then 1280 (< X); Y%11-E 1152 x 4 (≥ X); Y%11-L 384 then 1152 (< X): **4 of 6** (L152-157, L160). No model is pre-registered for these arms.
- Mechanism read from the raw, for the record only. With Y = %00 a measurement starts its X count at DIRH (or at the previous completion) and Z counts time from the first rise. With Y = %01 (rise to fall, 128-clock periods), Y%01-E's z = 640 = 5 x 128 and its first event at 1282 = the end of the fifth period. X elapsed at 1100, in a gap (1026..1154), and the measurement ended with the next complete period, as in LL.
- The design's stated prediction from EF-097's raw log (`pm-design.md` §2) is met. That log observation stays unregistered (arbiter ruling).

### 2.2 M3b, `%11010`, X = `$C040` (`S:1502-1669`, worker `S:2557-2605`)

- **Z above bit 7.** OR over every arm and repeat of the OR column (64 RQPIN), first (RQPIN) and last (RDPIN): the largest values are `$0000_00FF` (C-DH, O-H, O-FH), `$0000_00DF`, `$0000_003F`. Masked `$FFFF_FF00` → **0**. Arm agreement: means within ±1 of repeat 1 (R-GIO 45/45/45, R-VIO 214/215/215, R-1XH 215/215/214, R-1XL 46/45/45), others constant; no hung run. → BITS 31..8 ZERO (L193).
- **Input mode** (`imcls`, `S:1671-1687`):
  - High side: O-H 255, R-1XH 215, DH 255, R-VIO 214. |215 − 255| = 40 ≥ 12 and |215 − 214| = 1 ≤ 12 (rail premise holds); |255 − 255| = 0 ≤ 3 → DIGITAL.
  - Low side: O-L 0, R-1XL 46, DL 0, R-GIO 45. |46 − 0| = 46 ≥ 12, |46 − 45| = 1; |0 − 0| = 0 → DIGITAL.
  - Both DIGITAL → **NEEDED** (L194).
- **C flag** (characterization; Table 35 `silicon-doc-text.txt:4528-4533`, A = 16 ≤ B = 48: arm when sample[7:2] < 16, i.e. sample < 64). Means < 64 (C-DL 0, R-GIO 45, R-1XL 46, O-L 0, O-FL 0): C 64 of 64. Means ≥ 64: C 0 of 64. None in 56..72. AS THE ARMING TABLE x 10 (L195-204). `Clast` (the RDPIN's C) agrees in every row.
- **O-F**: O-FH 255, O-FL 0 (L185-190), within 3 of DH / DL → FOLLOWS THE PRE-CHARGE (L205), read within about 44 µs of release (§11 SF7).

### 2.3 M5 (`S:971-1041`, worker `S:2251-2299`), B = 100, Y = 2^28, phase `$C000`

| Mode | fN / fA / fK | S = fN − fA | K vs A, vs N | pad pN / pA / pK | pad reading | periods fin2 − fin (N, A, K) |
|---|---|---|---|---|---|---|
| `%00111` duty (L67-75) | 1616 / 416 / 416 | 1200 ≥ 400 | 0 ≤ 100; 1200 ≥ 1100 → KEPT | 1496 / 296 / 296 | S 1200; KEPT | 1582, 1582, 1582 |
| `%00110` freq (L77-85) | 1616 / 416 / 416 | 1200 | KEPT | 704 / 8 / 8 | S 696 ≥ 400; 0 ≤ 100, 696 ≥ 596 → KEPT | 1582 x 3 |

Gate: no hang; every value present; fN − fA ≥ 4B; periods equal (±0). Repeats identical. → READING KEPT for both (L76, L86). fN − fA = 1200 = 12 base periods, exactly what `$C000_0000` saves against 2^32 at Y = 2^28 (16 − 4).

### 2.4 M6 (`S:1101-1240`, workers `S:2302-2385`)

- **TX-K+** (L87-89): first 1, 9 transitions, last 0, IN 1. Hand-trace with 16 positive clock edges: the output is `$A5` bit 0 = 1 at release, then `$A5` b1..b7 = 0 1 0 0 1 0 1, then `$3C` b0..b7 = 0 0 1 1 1 1 0 0. That is 9 changes, ending at 0, as measured. W1 then W2 were sent (EF-090).
- **TX-K−** (L90-92): first 1, 0 transitions, last 1: the pad sits at W1's LSB after release with no B edge, and neither the release nor the W2 write moved it.
- **TX-S** (L93-95): c_pre 0, first 1, transitions 1, last 0, IN 0 in all three repeats → class 2 (last 0, ≤ 2) → ONE SHIFT ON ITS OWN RELEASE RISE (L97). The only B event available with no B selector is the own pad's rise at release. TX-K− rules out the release itself or the W2 write as the cause.
- **RX-a** (L104-106): IN 0 x 3 → NOT OBSERVABLE (pre-registered non-result). Its printed "byte `$A5`" is stale Z from RX-K+ (3.4).
- **RX-b** (L107-109): premise 8 / 0 (own pad high after each of 8 OUT highs, low after each low); IN 1; Z `$A5A5_A5A5`, byte `$A5` → WORD OF THE PATTERN (L118). The low byte moved from `$00` (Z before, L106) to `$A5`, so 8 bits shifted in.
- **RX-c0** (L110-112): premise 8/0; IN 1; byte `$00` → ZEROS. **RX-c1** (L113-115): byte `$FF` → ONES (L119-120). This agrees with SD:4671 (X[5] = 0 samples just before the B edge, when the own pad is still low) and SD:4673 (X[5] = 1 samples at the registered edge, when the pad is high).

### 2.5 M9 (`S:1691-1817`, worker `S:2637-2674`)

Script `pm1_check.py`, all 31 cells x 3 repeats:
- N equals the program's (2^22 or 2^23 over P0, at least 8) in every cell.
- **z2 − floor(N·X·2^32/Y) = 0 in all 93 runs.** M1 is off by N·P0/X or more (8,325 clocks at X = 1000, against a tolerance of 1,006). M2 is off by half. M3 equals M0 only at X = 1.
- Sets: `%1001` for the 5 X = 1 cells, `%1000` for the 26 others, as printed. AND = `%1000` → READING M0 (L343).
- z1 = z2 in every run except X1-Y`$0123_4567` rep 1 (4194226 against 4194225).
- wall2 − z2 is −12..+12 in every run → BACK-TO-BACK (characterization: a `%10011` measurement follows the previous one with no gap across the RDPIN).

---

## 3. Non-result diagnoses

### 3.1 M4-out mode arms (arms 3-8): stimulus built wrong by operator precedence, `S:571`

`m4build` (`S:549-572`) builds the eight cells of a mode arm as TT 00/01 × OUT 0/1 × pre-charge high then low. Their flags are:

```spin2
        cells[n * CL + 4] := o * F_OUT | pr * F_PRE
```

In Spin2, `|` (priority 6) binds tighter than `*` (priority 7) (`spin2-v55-text.txt:453-454`; served `p2kbSpin2OpPrecedence`). So the line computes `o * (F_OUT | pr) * F_PRE` = `o * (1 | pr) * 2`: **0 when o = 0 and 2 (F_PRE alone) when o = 1, whatever pr is.**

Proof that the compiler does this: a scratch build with `pnut-ts -l` (`pm1/prec/prec.spin2`) gives `K00 = 0 * F_OUT | 0 * F_PRE` = 0, `K01 = 0 * F_OUT | 1 * F_PRE` = **0**, `K10 = 1 * F_OUT | 0 * F_PRE` = **2**, `K11` = 2 (listing lines 3-6). The same expression in a method compiles to the bytecode `E0 A2 E1 91 96 A3 96`: push o, push 1, push pr, OR, then multiply, push 2, multiply. That ordering is consistent with the CON result. I have not decoded these opcodes against a table.

What each cell actually ran with (worker `S:2197-2210`: bit 1 = pre-charge level of P4, P5, P6; bit 0 = OUT of P4 and P5):

| Cell | intended | actual |
|---|---|---|
| 0, 1 | TT00, OUT 0, pre high / low | TT00, **OUT 0, pre low / pre low** |
| 2, 3 | TT00, OUT 1, pre high / low | TT00, **OUT 0, pre high / pre high** |
| 4, 5 | TT01, OUT 0, pre high / low | TT01, OUT 0, pre low / pre low |
| 6, 7 | TT01, OUT 1, pre high / low | TT01, OUT 0, pre high / pre high |

So no cell had OUT = 1, and no pair (2i, 2i+1) differed in pre-charge. Every raw row in L42-65 fits this table and no other.

- **P6 (the in-cell float control, plain Hi-Z, its OUT never set by `outc`)** reads 0, 0, 1024, 1024, 0, 0, 1024, 1024 in every non-pair arm and repeat (L42-52, L59-65). That is its own pre-charge per the actual table: low in cells 0, 1, 4, 5 and high in 2, 3, 6, 7. Classified in the intended pairs, it gives L, H, L, H, never F. So `m4pat` (`S:772-773`) wrote N in every position, and the program printed NOT SEPARABLE for `%11000`, `%11001`, `%11010`, `%11101` and `%11111` (L45, 49, 53, 62, 66). **The control did its job: it refused a verdict.**
- **`%11011` USB pair has no in-cell control** (`S:940-942`, `ctl := FALSE` for the pair). Its P3 (P4's pad) and P6 (P5's pad) read 0, 0, 1024, 1024, 0, 0, 1024, 1024 (L54-56). In the intended pairs that is L H L H, so `lname4` printed **"HELD WITH TT=%00 [held = drive or pull, strength not measured]" for P4 and P5 (L57-58)**. In the actual conditions, each pad read 0 after a low pre-charge and 1024 after a high one, at TT = %00 and at TT = %01, with OUT = 0. The pads **followed the pre-charge: not held**. **The printed reading is false and must not feed SP:494 or any served line, including "consistent with SD:4583's 15k pull-downs".**
- Nothing else in P-M uses `m4build`. CTL M4, M4R and the DOC cells use the DAT tables `S:2013-2037`, which write the flags as literals (`F_DRV | F_OUT`, `F_OUT | F_PRE`), so their readings stand. Every other mixed-operator expression in the program is parenthesised (scan of `S:500, 566, 702, 755-757, 774, 782, 792-795, 1941, 1953, 1972`).
- Why no check caught it: `pins_ok()` / `celok()` check the selectors of the cell words but not the flags. The design's §7 and §10-11 hand traces start from constructed raw records, so they never run the builder. The reviews read the code as intended (`pm-review-2.md:88`, "Their OUTs are left at F_OUT and the pre-charge level").
- **Fix for the re-run** (not made; the program is not mine to change):
  - parenthesise `S:571` as `(o * F_OUT) | (pr * F_PRE)`;
  - have `pins_ok()` check that the eight built flag words are `{1,0,3,2}` in order per TT (or print them);
  - give the USB pair a premise check on the pre-charge, for example by reading each pad once after release and before its WRPIN.

**What the raw rows show under the actual conditions** (OUT = 0 only; NOT registered, for planning the re-run):

| Mode | TT = %00, OUT 0 | TT = %01, OUT 0 | P6 control |
|---|---|---|---|
| `%11000`, `%11001`, `%11010` (pad on P5) | pre-high 1024; pre-low **522-530** (10-18 highs in the first half, 512 in the second): rises past the logic threshold within the window, as M4R cell 7 | 0 / 0 (held low) | F |
| `%11011` P4 and P5 | F (0 / 1024) | F (0 / 1024) | none |
| `%11101`, `%11111` | F | 0 / 0 (held low) | F |

For the re-run's pre-registration: the ADC arms at TT = %00 will likely read class X. Under the current code table, X in a TT00 position makes the line OTHER (`S:796`, `S:812-813`). Pre-registering how an X consistent with M4R's LOAD SEEN is read is the designer's decision.

### 3.2 M4R ADC loading: EXERCISED, LOAD SEEN (not a non-result; note against the run sheet)

The run sheet warned the lines might read NOT EXERCISED (`RUN-SHEET-VISIT-2.md:49`). They read EXERCISED. P3 in cells 6-9 is 456..610 of 1024 in every repeat (L34-36), strictly between 0 and 1024 in all twelve cells. The P5 class is X in every repeat for both OUT levels (cell 6 / 8 pre-high 1024; cell 7 / 9 pre-low 528 / 529 / 528 = 16-17 + 512). P6 is F in both pairs. So the line reads LOAD SEEN (class X) (L38-39), as printed.

What the raw rows add (not classified by the program): the ADC's own bits (P3) converge from both sides to about 54 % in the second half of the window (pre-high 62 % → 54 %, pre-low 47 % → 54 %). That suggests the floating pad drifts toward a level near mid-scale, and the pre-low pad crosses the B input's logic threshold after about 496 reads (about 6,000 clocks, 30 µs). The mechanism (input load, bias, charge injection) is not measured. Section 4 (h) states only the classified reading and the crossing time.

### 3.3 RX-a: NOT OBSERVABLE (pre-registered non-result)

With no B selector and TT = %00, P4's own pad is undriven, so its read state has no edge. The P6 clock is not on the B path, so no word is possible, and IN stayed 0 x 3 (L104-106). VO-J-084 pre-registers this as NOT OBSERVABLE. RX-b answers the question the arm cannot: the own read state does clock the receiver when the own pad moves.

### 3.4 Unplanned observation: the `%11101` shift register keeps its bits across runs (recorded, unexplained in scope, not chased)

Z across the RX arms, in run order (L98-115): RX-K+ `$A500_0000`, `$A5A5_0000`, `$A5A5_A500`; RX-K− and RX-a stay `$A5A5_A500` (no clock, no shift); RX-b `$A5A5_A5A5`; RX-c0 `$00A5_A5A5`, `$0000_A5A5`, `$0000_00A5`; RX-c1 `$FF00_0000`, `$FFFF_0000`, `$FFFF_FF00`.

Each word shifts in at the top, and the previous run's bits move down by 8. That happens across every step between runs: cog 0's PINCLEAR (`S:598`, `S:616`), the worker's WRPIN 0 / DIRL (`S:2387-2394`), a fresh worker cog, a new WRPIN `P_SYNC_RX`, WXPIN, and a reset period (DIR low) before DIRH (`S:2349-2352`). The Silicon Doc's `%11101` text gives no reset condition (`silicon-doc-text.txt:4663-4681`; served SP:496 "Not documented: the state during reset").

This does not change any reading: every reading uses the top byte after a full 8-bit word, or IN. It does make the "byte" printed on the no-IN lines (RX-K−, RX-a) stale. For the KB, the need screen's M4-in cut (Z while DIR is low) covers it. Code that reads `Z >> 24` after IN gets fresh bits. I file it as an observation for planning, not a finding.

### 3.5 Small unexplained offsets that do not touch a reading

- **M5 pad leads IN by about B + 20.** fpad is 120 clocks before fin in N and A of both modes (duty 1496 / 1616, 296 / 416; frequency N 704 against the design's ≈ 8B = 800). Both are sampled in the same loop iteration (`S:2276-2279`), so this is not poll lag. The offset is the same in N, A and K, so the readings are unaffected. Cause not established.
- **M5 overflow period 1582, not 1600.** This fits poll granularity: fin comes from a loop of about 24 clocks and fin2 from one of about 14 (`S:2274-2293`), so fin2 − fin can lie in 1576..1614. It is equal across N, A and K, as the gate requires.

### 3.6 M9 grid: the header rule and the table differ (coverage note, not a defect of the reading)

The grid rule as written (`S:195-199`, `pm-design.md` §5: every model period ≥ 4 clocks, P0 ≤ 2^20) keeps **36** cells (script). The arm table (`S:2096-2126`) has **31**: Y = `$2000_0000` appears only at X = 1. The table and the count "31" were fixed before the run, so the result covers the 31 cells run. The rule text is imprecise and should say so.

Separately, every Y in the grid has 2^32/Y within 4·10^-9 (relative) of an integer: 2, 4, 8, 12, 64, 225, 65536. So no cell tested a Y whose single periods would alternate between two lengths. Coverage in (g) says so.

---

## 4. Draft EF records

Placeholders EF-NNN(a)..(i); the ledger's next id is EF-219 (`P2-EMPIRICAL-FINDINGS.md:21`), not allocated here.

**Common applicability:**
- Rev C P2, one board, bare P2 Edge, nothing attached, no jumpers; 20 MHz crystal, 200 MHz; VIO of the P0-P7 group as the Edge supplies it, not measured.
- Pins P3-P6 configured or driven by the rig.
- `pnut-ts` v1.55.12 `-d`; `.bin` 33,434 bytes, SHA-256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458`, built from commit `65e67b23` (the log carries size and mtime; the hash is the container file's, equal to a rebuild).
- Loaded to RAM as load 3 of five on 2026-11-13, after P-E and P-F, with no power-cycle; every arm writes its own configuration (section 0).
- Log `debug_261113-102930`.

**Common support:** single-run, 3 repeats per arm, identical except where stated; re-derived by a second reader: **pending** (this is the first reader).

### EF-NNN(a) · In `%10101` with Y = %00, the first measurement after DIRH holds only the time from the input's first rise after DIRH, so Z is less than X when that rise comes after DIRH: with X = 1100 and a 256-clock source, Z = 1024, 512 and 256 for a first rise about 130, 738 and 3138 clocks after DIRH, equal to ceil((X − s)/T)·T while s < X and to one full period when s > X; the measurements that follow read 1280 = ceil(X/T)·T — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-10101-count-ticks-in-x-clocks.yaml` (:41 z_register, :45 in_flag, :6, :12, :24, :32); VO-J-082 (M3a)
*Kind:* characterization
*Relation to the documents:* silent. `silicon-doc-text.txt:4233` gives X as "the minimum number of clock cycles to track periods for". `:4244` says "until X clock cycles elapse and then any period in progress completes". Neither says whether X counts from the start or within periods, nor what happens when no period is in progress. Search record: VO-J-082. Served :41 says "Not documented".
*Applicability:* common; measuring pin P4 `P_COUNTER_TICKS | P_PLUS1_A | P_PLUS1_B` (`$1100_002A`), A = B = P5; P5 `P_NCO_FREQ | P_OE`, X = 1, Y = `$0100_0000` (T = 256 clocks, 50 % duty); Y of P4 written while DIR low (EF-097).
*Coverage:* Y = %00 with the source started 2000 clocks before DIRH (E), at 600 clocks after (L) and at 3000 after (LL, beyond X); four measurements each, read with RDPIN at IN; Y = %01, %10, %11 with the source early and at 600 (characterization: Z below X in 4 of 6 arms; Y%01 reads 640 in every measurement; Y%11-E 1152 in every measurement). **not tested:** other X or T (only X = 1100, T = 256); a source with a duty other than 50 %; A and B on different pins with Y ≠ %00; X near or below T; Z near the `$80000000` limit; modes `%10110` and `%10111`; whether an RDPIN restarts the measurement (measurements 2-4 are consistent with back-to-back measurement, but no arm separates a restart); first-rise times other than the three listed.
*Controls:* CTL M3a (model-free): every Y = %00 arm gave four measurements, the fourth 1280 (k·T, k = 5) in every repeat (L148). Premises in all 27 runs: c_pre 0, ts present (late arms), s1 present, c_post 128 (the source ran: 128 of 256 reads high). Each W cell is separable: the prediction is constant over the s range [s1 − p − 4, s1 + 16] and differs from PM = 1280. The P model (Z = 1280) is excluded by all three arms.
*Support:* common; E rep 1's first event time differs by one poll period (1186 against 1154), with z identical.
*Verdicts:* execution completed · observation z1 < X in 3 of 3 Y = %00 arms (W, W, first-period-only); z2..z4 ≥ X; gap modes Z < X in 4 of 6 · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pm-smart-pin-modes.spin2`; log `debug_261113-102930`, L121-160.
*Result:* `VERDICT M3a-late (VO-J-082, the served case: z1 of Y=%00 E, L, LL): Z CAN BE LESS THAN X (z1 < X in 3 of 3 arms read); model: X COUNTS WALL CLOCKS FROM THE START, a late first period completes it`; raw `RAW M3a-Y%00-E 2 c_pre 0 ts none s1 162 n 4 z 1024 1280 1280 1280 t 1154 2448 3742 5004 loops 156 tend 5004 c_post 128`; `RAW M3a-Y%00-L 1 … ts 602 s1 770 n 4 z 512 1280 1280 1280 t 1250 …`; `RAW M3a-Y%00-LL 1 … ts 3002 s1 3170 n 4 z 256 1280 1280 1280 t 3394 …`.

### EF-NNN(b) · In `%11010` (ADC scope), Z bits 31..8 read zero: every RQPIN and RDPIN of ten configurations (digital, GIO, VIO, 1x at both rails, no input mode, undriven) returned only the 8-bit sample — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11010-adc-scope-trigger.yaml` (:134); VO-J-082 (M3b)
*Kind:* characterization
*Relation to the documents:* silent on the upper bits. `silicon-doc-text.txt:4546` says "RDPIN/RQPIN always returns the 8-bit sample, along with the 'armed' state in the C flag". Served :134 says "Not documented: the contents of Z bits above the 8-bit sample".
*Applicability:* common; P4 in `%11010`, X = `$C040` (B 48, A 16, 68-tap); 1 ms ADC settle after DIRH (1,000 clocks for O-FH / O-FL).
*Coverage:* 10 configurations x 3 repeats x (one RQPIN, 64 RQPIN WC 102 clocks apart, one RDPIN WC). Samples span 0..255 (means 0, 45, 46, 214, 215, 255). PASM `RQPIN` / `RDPIN` give Z itself; the Spin2 methods put C in bit 31 (`spin2` v55). **not tested:** a triggered state (no arm triggered: constant inputs); the 45- and 28-tap filters; GETSCP and the scope data pipe; other X trigger values; Z read while the sample changes quickly.
*Controls:* CTL M3b ADC (R-GIO 45 + 64 ≤ R-VIO 214, both in 8..247) and DIGITAL (C-DH 255 constant, C-DL 0 constant) PASS (L191-192). The C flag agrees with Table 35 in 10 of 10 arms (64 of 64 when the mean < 64, else 0; L195-204): characterization only. The need screen cut per-mode C (M1), so it is not for serving.
*Support:* common.
*Verdicts:* execution completed · observation bits 31..8 zero in every read · conformance not applicable (no documented claim).
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-102930`, L161-204.
*Result:* `VERDICT M3b-Z (VO-J-082): BITS 31..8 ZERO IN EVERY READ (RQPIN and RDPIN, every arm)`; `RAW C-DH 1 first $0000_00FF last $0000_00FF … OR $0000_00FF`; `RAW R-VIO 1 first $0000_00D7 … OR $0000_00DF AND $0000_00D0 min 213 max 217 sum 13752 mean 214 C1 0`.

### EF-NNN(c) · `%11010` (ADC scope) samples the ADC only when the WRPIN word also sets an ADC input mode: without one (M = 0) it filters the pin's logic level (a pad held high by its own output read 255 and a low pad 0, as with a digital reference; an undriven pad read its pre-charge level); with `P_ADC_1X` the same pad levels read 215 and 46, the GIO / VIO reference readings 45 and 214 — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11010-adc-scope-trigger.yaml` (:135, :127, :54); VO-J-082 (M3b)
*Kind:* characterization
*Relation to the documents:* silent. The `%11010` text (`silicon-doc-text.txt:4509-4548`) speaks of "the incoming ADC bit" and states no input-mode requirement. Search record: VO-J-082. Served :135 says "Not documented: whether the scope mode needs the ADC input mode set separately".
*Applicability:* common; P4 X = `$C040`; pad levels set by P4's own output with `P_OE` (OUT 1 / 0), or by P5 through `P_PLUS1_A` for the digital references.
*Coverage:* `P_ADC_SCOPE | P_ADC_1X | P_OE` OUT 1 / 0 (R-1XH 215, R-1XL 46); `P_ADC_SCOPE | P_OE` OUT 1 / 0 (O-H 255, O-L 0); `P_ADC_SCOPE | P_ADC_GIO` (45) and `| P_ADC_VIO` (214); `P_ADC_SCOPE | P_PLUS1_A` with P5 high / low (C-DH 255, C-DL 0); `P_ADC_SCOPE` alone, undriven, P4 pre-charged high / low (O-FH 255, O-FL 0, read within about 44 µs of release: characterization). **not tested:** ADC input modes other than 1x, GIO and VIO (3x..100x, FB modes); an external analogue level between the rails; an undriven pad held longer than 44 µs; other filters; other pins or groups.
*Controls:* CTL M3b ADC and DIGITAL PASS (L191-192). Rail premise per side: |R-1XH − R-VIO| = 1, |R-1XL − R-GIO| = 1, both ≤ 12; R-1XH separates from DH (40 ≥ 12). Repeats within ±1.
*Support:* common.
*Verdicts:* execution completed · observation DIGITAL both sides → NEEDED; O-F FOLLOWS THE PRE-CHARGE · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-102930`, L161-194, L205.
*Result:* `VERDICT M3b-input (VO-J-082): high O-H 255 R-1XH 215 DH 255 R-VIO 214 DIGITAL; low O-L 0 R-1XL 46 DL 0 R-GIO 45 DIGITAL -> NEEDED (without it the scope filters the pin's logic state)`; `M3b O-F (…): means 255/0 -> FOLLOWS THE PRE-CHARGE (the floating pad's logic level is filtered)`.

### EF-NNN(d) · In NCO duty `%00111`, as in NCO frequency `%00110`, a phase written with WXPIN in X[31:16] while DIR is low is in force after DIRH: with base period 100, Y = 2^28 and phase `$C000`, the first IN came 416 clocks after the Y write whether the phase was written in reset or after DIRH, against 1616 with no phase, and the pad agreed — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00111-nco-duty.yaml` (:26); `architecture/smart_pins.yaml` (:476, and :475 for `%00110`); `language/spin2/methods/wxpin.yaml` (:147); VO-J-083 (M5)
*Kind:* characterization (`%00111`) · conformance (`%00110`)
*Relation to the documents:*
- `%00111`: silent. `silicon-doc-text.txt:4023` gives the phase write without "even during reset", and `:4031` says "Z is set to zero" during reset; served :26, SP:476 and wxpin :147 say "Not documented".
- `%00110`: agrees with `:4006` ("even during reset").
- Neither mode separates the documents' "Z[15:0] set to zero" (`:4014`) from the hardware manual's "Z set to zero" (SP:475) during reset. The test shows only that the phase is in force after release, not Z's internal value while DIR is low.
*Applicability:* common; P4 `P_NCO_DUTY | P_OE` / `P_NCO_FREQ | P_OE`, pad read on P3 (`P_PLUS1_A`).
*Coverage:* per mode, arms N (no phase), A (phase written after DIRH, the positive control), K (phase written in reset); each run starts from a scrub: run, phase 0 after DIRH, Y = 0, back to reset (`S:2252-2258`). IN timed from the Y write; pad first high; second IN after AKPIN. **not tested:** other phases, base periods or Y; a phase written in reset and then WXPIN again in reset; a phase written before the WRPIN; a WRPIN while DIR is high; two pins phased against each other (EF-019).
*Controls:* gate per mode: fN − fA = 1200 ≥ 4B; overflow period 1582 equal in N, A, K; IN in every run (L76, L86). The scrub rules out a phase left by an earlier arm (N reads 1616).
*Support:* common, identical in every repeat.
*Verdicts:* execution completed · observation KEPT on IN and on the pad, both modes · conformance `%00110` satisfies SD:4006; `%00111` not applicable.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-102930`, L67-86.
*Result:* `M5 %00111: IN fN 1616 fA 416 fK 416 -> KEPT; pad pN 1496 pA 296 pK 296 -> KEPT; READING KEPT`; `M5 %00110: IN fN 1616 fA 416 fK 416 -> KEPT; pad pN 704 pA 8 pK 8 -> KEPT; READING KEPT`.

### EF-NNN(e) · Synchronous serial transmit `%11100` with no B selector (B = the pin's own read state) shifts once and stops: with `$A5` written in reset, the pad went to bit 0 (1) at release, that rise of its own pad shifted out bit 1 (0), and nothing moved after; no IN — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml` (:26); `architecture/smart-pins/spi-implementation-guide.yaml` (:23-24, :30-34 `default_example`, :42-43); VO-J-084 (M6)
*Kind:* characterization
*Relation to the documents:* silent. `silicon-doc-text.txt:4644` says each bit goes out "two internal clock cycles after registering a positive edge on the B input". The B selector default is "this pin's read state" (`:3736`, `:3748`). Nothing describes the own-pin case. Search record: VO-J-084.
*Applicability:* common; P4 `P_SYNC_TX | P_OE` (`$78`), X = `%0_00111` (continuous, 8 bits), W1 `$A5` written in reset, W2 `$3C` after DIRH; pad sampled on P3 2048 times (about 18 clocks apart).
*Coverage:* one word pattern (`$A5`: b0 = 1, b1 = 0). **not tested:** words with b0 = 0 or b1 = 1; start-stop mode (X[5] = 1); `P_INVERT_B` (negative edge) with the own pin; other word lengths; TT other than %01.
*Controls:* the CTL M6 TX gate. TX-K+ (`P_PLUS1_B`, 16 rising clock edges on P5) gives 9 pad transitions ending at 0 with IN: exactly the change count of `$A5` then `$3C`, so W1 and W2 were sent (EF-090). TX-K− (B = P5, no clock) holds the pad at W1's LSB with 0 transitions. So neither the release nor the W2 write shifts by itself, and the only B edge in TX-S is its own pad's rise. Premise: c_pre 0, the pad low in reset (SD:4660).
*Support:* common.
*Verdicts:* execution completed · observation ONE SHIFT ON ITS OWN RELEASE RISE (first 1, 1 transition, last 0, IN 0, x 3) · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-102930`, L87-97.
*Result:* `M6 TX-S (no B selector): ONE SHIFT ON ITS OWN RELEASE RISE, IN 0`; `RAW TX-S 1 c_pre 0 first 1 transitions 1 last 0 IN 0`; `RAW TX-K- 1 c_pre 0 first 1 transitions 0 last 1 IN 0`; `RAW TX-K+ 1 c_pre 0 first 1 transitions 9 last 0 IN 1`.

### EF-NNN(f) · Synchronous serial receive `%11101` with no B selector is clocked by the pin's own read state: when the pin's own OUT (TT = %01) pulsed its pad 8 times, it received the 8 bits on its A input (`$A5` from P5) with IN; with A also its own pad it received `$00` sampling before the edge (X[5] = 0) and `$FF` at the edge (X[5] = 1) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11101-sync-serial-receive.yaml` (:26); `architecture/smart-pins/spi-implementation-guide.yaml` (:23-24, :42-43); VO-J-084 (M6)
*Kind:* characterization (own-pin B) · conformance (X[5] sample position, SD:4671, :4673)
*Relation to the documents:* silent on the own-pin case (as (e)). The X[5] readings agree with `silicon-doc-text.txt:4671` ("the A input sample just before the B input edge was registered") and `:4673` ("coincident with the B edge being registered").
*Applicability:* common; P4 `P_SYNC_RX | P_PLUS1_A | P_OE` (`$1000_007A`, RX-b) and `P_SYNC_RX | P_OE` (`$7A`, RX-c0 / RX-c1), X = `%0_00111` / `%1_00111`; data on P5 (RX-b); own pad pulsed by `OUTH` / `OUTL`, 20 clocks per phase.
*Coverage:* 8-bit words; one data pattern (`$A5`); A = P5 or A = own pad. **not tested:** an undriven own pad (RX-a: no B edge, NOT OBSERVABLE); other word lengths or patterns; `P_INVERT_B`; faster own-pad clocking.
*Controls:* CTL M6 RX: RX-K+ (B = P6, A = P5) received `$A5` with IN in every repeat; RX-K− (no clock) raised no IN (L116). Premise (lesson 3): the own pad read 1 after each of 8 OUT highs and 0 after each low, in every run of RX-b / c (L107-115). Z's low byte changed from `$00` to `$A5` in RX-b, so 8 bits shifted in.
*Support:* common.
*Verdicts:* execution completed · observation WORD OF THE PATTERN; ZEROS; ONES · conformance satisfies SD:4671 / :4673 for the sample position.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-102930`, L98-120.
*Result:* `M6 RX-b: WORD OF THE PATTERN, byte $A5`; `M6 RX-c0: ZEROS, byte $00`; `M6 RX-c1: ONES, byte $FF`; `RAW RX-b 1 IN 1 Z $A5A5_A5A5 byte $A5 pad-hi-after-high 8 pad-hi-after-low 0`.

### EF-NNN(g) · The NCO frequency `%00110` output period is X·2^32/Y clocks: over N rise-to-rise periods, measured by `%10011` on the neighbouring pin, the time equalled floor(N·X·2^32/Y) clocks exactly in 31 of 31 cells (X 1, 2, 3, 10, 100, 1000; Y `$0001_0000` to `$7FFF_FFFF`; periods 8 to 655,360 clocks); the X + 1 and doubled-Y models fit no cell with X ≥ 2 — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml` (:20, :164; the example's `calc_nco_value` :70-72, Y = freq·X FRAC clkfreq, is the same relation); VO-J-085 (M9)
*Kind:* characterization
*Relation to the documents:* silent. `silicon-doc-text.txt:4004-4012` gives the mechanism (X[15:0] base period, Y added into Z each base period, output = Z[31]) and no formula. Search record: VO-J-085. Served :20 / :164 say "Not documented: a stated output-frequency formula".
*Applicability:* common; source P4 `P_NCO_FREQ | P_OE` (`$4C`), X written with phase 0, Y after DIRH; meter P5 `P_PERIODS_TICKS | P_MINUS1_A | P_MINUS1_B` (`$7700_0026`), Y = %00, X = N periods; the second of two measurements read.
*Coverage:* 31 cells (`S:2096-2126`; the header's rule would keep 36: Y = `$2000_0000` was run only at X = 1, section 3.6), 3 repeats each. **not tested:**
- a Y whose 2^32/Y is far from an integer: every Y run has 2^32/Y within 4·10^-9 of 2, 4, 8, 12, 64, 225 or 65536, so the period-to-period variation of a fractional ratio was not exercised;
- single-period lengths (only totals over N);
- Y above `$7FFF_FFFF`;
- periods below 8 clocks;
- X = 0 or X[15:0] above 1000;
- a nonzero phase.
*Controls:* CTL M9: P4 toggled by the cog at half-periods 2, 37, 100 and 5000 clocks was measured as N·2·half exactly with IN, every repeat (L206-218). So the `%10011` chain is exact from 4-clock periods up.
*Support:* common; z1 = z2 in 92 of 93 runs (one differs by 1 clock).
*Verdicts:* execution completed · observation set `%1000` (X ≥ 2) and `%1001` (X = 1, where M0 = M3) in every cell; AND `%1000` → M0; back-to-back in every cell (characterization) · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-102930`, L206-343.
*Result:* `VERDICT M9 (VO-J-085): READING M0 X*2^32/Y (consistent %1000 of M0 M1 M2 M3; cells read 31 of 31; cells with no model 0)`; `RAW M9-X1000-Y$4000_0000 1 N 2097 z1 8388000 z2 8388000 … set %1000`; `RAW M9-X3-Y$0123_4567 1 N 6213 z1 4193775 z2 4193775 … set %1000`.

### EF-NNN(h) · A pin in normal mode with `P_ADC_1X` and DIR low (OUT 0 or 1) moves its floating pad: pre-charged low, the pad crossed the partner pin's logic threshold after about 6,000 clocks (30 µs at 200 MHz) and stayed high; pre-charged high, it stayed above the threshold for the 62 µs window; a plain Hi-Z pad held either level over the same window — `CONFIRMED`
*KB:* none proposed by itself (normal mode, not the smart ADC modes' reset state, `pm-design.md` §11); input to the M4-out re-run's pre-registration; VO-J-083 (M4R premise)
*Kind:* characterization
*Relation to the documents:* silent: no Parallax text describes the load an ADC input mode puts on an undriven pad (searched with VO-J-083's terms; S55:1466-1469 name the modes only).
*Applicability:* common; P4 `P_ADC_1X` (`$0011_8000`, normal mode: the R-1XH word `$0011_8074` less `P_ADC_SCOPE | P_OE`), the pad read by P5 `P_LOGIC_B_FB` (`$0004_0000`, B = pair partner P4), 1024 reads (12 clocks per triple) from about 8 clocks after release.
*Coverage:* OUT 0 and OUT 1, pre-charge high and low, 3 repeats. **not tested:** other ADC input modes (GIO, VIO, 3x..100x); the smart ADC modes (`%11000`-`%11010`) in reset: their M4 cells ran under the 3.1 defect, but their raw TT = %00 pre-low cells read the same 522-530 as here; windows longer than 62 µs; the pad's voltage (only a logic class); other pins.
*Controls:* the M4R route gate PASS (plain and `P_ADC_1X` P4 driven read 1024 / 0 on P5; plain Hi-Z reads F on P5 and P6) (L37). Premise EXERCISED: the ADC converted (P3 456..610 of 1024 in all 12 loading cells). P6's own Hi-Z pad F in both pairs. The plain Hi-Z cells (M4R cells 2/3, CTL M4 cells 2/3) show the effect is not the observer's.
*Support:* common; P5 counts 528 / 529 / 528 (pre-low) in every repeat.
*Verdicts:* execution completed · observation LOAD SEEN (class X) at OUT 0 and OUT 1 · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-102930`, L34-39.
*Result:* `M4R ADC loading, OUT 0: read state on P3 (repeat 1) 590/516, pad on P5 1024/528, premise EXERCISED (ADC converting) -> LOAD SEEN (class X): the ADC input moves a floating pad`; the OUT 1 line `573/498, … 1024/529 …`.

### EF-NNN(i) · While DIR is low, a pin in `%11100 | P_OE` held its pad low and a pin in `%11110 | P_OE` held it high, with OUT 1 and OUT 0 and over a high and a low pre-charge, as the Silicon Doc says (held = drive or pull; strength not measured) — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (:495, :497); `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml` (:159); the `%11110` page's reset line
*Kind:* conformance
*Relation to the documents:* agrees with `silicon-doc-text.txt:4660` ("During reset (DIR=0) the output is held low") and `:4714` ("held high").
*Applicability:* common; X `%0_00111` (`%11100`) and (1736 << 16) | 7 (`%11110`); pad read on P3 for 1024 reads.
*Coverage:* TT = %01 only; OUT 1 and 0; pre-charge high and low; about 62 µs after the WRPIN. **not tested:** TT = %00 (header NOT MEASURED); drive strength; IN during reset (cut by the need screen); a word written in reset (TX-K− shows the pad leaves low only at release, L90-92).
*Controls:* CTL M4 PASS (L33). P6's own Hi-Z pad F in each documented pair (in-cell control). The cells come from the DAT table `S:2017-2024` (literal flags, not affected by 3.1).
*Support:* common.
*Verdicts:* execution completed · observation `%11100`: OUT1 L, OUT0 L; `%11110`: OUT1 H, OUT0 H · conformance satisfies SD:4660, :4714.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-102930`, L30-33, L40-41.
*Result:* `M4 DOC %11100|P_OE (SD:4660 held low): OUT1 L OUT0 L AS DOCUMENTED`; `M4 DOC %11110|P_OE (SD:4714 held high): OUT1 H OUT0 H AS DOCUMENTED`.

**No EF** is drafted for the six M4-out mode arms (3.1; the `%11011` line is false), for RX-a (NOT OBSERVABLE), for the `%11101` Z carry (3.4, unplanned, raw only), or for the M5 pad lead (3.5).

---

## 5. Finding candidates against served YAML (candidates only)

1. **`deliverables/ai/P2/architecture/smart-pins/smart-pin-10101-count-ticks-in-x-clocks.yaml:41`**: "Not documented: whether Z can be less than X when the first period starts after the measurement begins".
   - → EF-NNN(a): yes. X counts clock cycles from the start of the measurement (DIRH, or the previous completion), and Z counts only time inside periods. The first measurement after DIRH reads ceil((X − s)/T)·T when the first rise s comes after DIRH; later back-to-back measurements read ≥ X for Y = %00; with gaps between periods (Y = %01..%11) Z can be below X in every measurement.
   - Also **:45** ("Raised when the measurement completes (X clocks elapsed and the period in progress completed)") and **:12/:32**: when no period is in progress as X elapses (first rise after X, or X falling in a gap), the measurement ends with the next complete period (LL: 256 = T; Y%01-E: the fifth period). Scope wording, not a contradiction.
   - Changes code: a ratio or frequency from Z and X needs Z ≥ X not assumed; discard the first measurement after DIRH.
2. **`smart-pin-11010-adc-scope-trigger.yaml:134`**: "Not documented: the contents of Z bits above the 8-bit sample" → measured zero (EF-NNN(b)). The served `& $FF` mask stays right (Spin2 bit 31 = C). **:135**: "Not documented: whether the scope mode needs the ADC input mode set separately" → it is needed: without one the mode filters the pin's logic level (EF-NNN(c)). **:127** (`required_pin_config: "P_ADC_1X …"`) is then supported by measurement for 1x.
3. **`smart-pin-00111-nco-duty.yaml:26`**, **`smart_pins.yaml:476`**, **`language/spin2/methods/wxpin.yaml:147`**: "Not documented: whether a phase written with WXPIN during reset is kept" → kept (EF-NNN(d)). `smart_pins.yaml:475` and `smart-pin-00110-nco-frequency.yaml:45` (the documents' Z-in-reset conflict) stay as served: not separated by this run.
4. **`smart-pin-11100-sync-serial-transmit.yaml:26`**, **`spi-implementation-guide.yaml:23-24`, :42-43**: "Not documented: transmit behavior when the B input is this pin's own read state" → one shift at the release rise, then stopped; it does not transmit a word (EF-NNN(e)).
   - **`spi-implementation-guide.yaml:30-34`** (`default_example`, `mode := P_SYNC_TX | P_OE` under "B input is the pin's own read state") shows, as an example, a configuration that cannot send a word. That changes code an agent writes. Candidate: mark it as the configuration that does not clock, or drop it.
5. **`smart-pin-11101-sync-serial-receive.yaml:26`** (and the SPI guide lines above): the own read state clocks the receiver when the pin's own output moves its pad (EF-NNN(f)). The undriven case (RX-a) is not a result, so nothing is served for it. The need screen kept M6 because of the SPI guide's TX example; the RX half changes less code.
6. **`smart-pin-00110-nco-frequency.yaml:20`, :164**: "Not documented: a stated output-frequency formula" → measured period X·2^32/Y clocks, frequency = clkfreq·Y/(X·2^32), within the coverage of EF-NNN(g) (integer-ratio Ys only). The example's `calc_nco_value` (:70-72) already uses this relation; the page can cite the measurement and say Parallax's documents state no formula.
7. **`smart_pins.yaml:492-494`, :496, :498** (M4-out): **no candidate**. Keep "Not documented: the state during reset" until the re-run. The printed `%11011` "HELD WITH TT=%00" (L57-58) is false (3.1) and must not be used under any wording.
8. `smart_pins.yaml:495`, :497 and `smart-pin-11100-sync-serial-transmit.yaml:159`: already state the reset output; EF-NNN(i) can be cited as their measurement (TT = %01 only).

Phase-2 constraints (`pm-design.md` §11): candidates 1-6 and 8 touch no M4-out line. EF-NNN(h) narrows no smart-mode HELD (it is LOAD SEEN, not NO LOAD SEEN); if any served text ever uses it, it is a normal-mode `P_ADC_1X` fact.

---

## 6. Agreement with prior EFs; supersession

| Entry | This run | Agreement |
|---|---|---|
| EF-097 (Y written in reset in force for `%10101`, `%10011`) | M3a writes Y in reset; Y = %01..%11 arms read differently from Y = %00 (640, 1152 against 1024/1280), as they would with Y in force | agrees (consistent use, not a re-test) |
| EF-097's raw-log `%10101` Z < X observation | the design's prediction from it (§2) is met by M3a-late | **not registered** (arbiter ruling); EF-NNN(a) stands on this run alone |
| EF-090 (`%11100` W1 in reset is sent) | TX-K+ 9 transitions ending 0 = `$A5` then `$3C`; TX-K− pad at W1's LSB after release | agrees (second observation, different rig: pad read on P3, no receiver) |
| EF-019 (NCO phase pair) | `%00110` phase written in reset or after DIRH gives the same first IN | agrees |
| EF-071 (ADC / DAC pin's read state through a relative A selector is the ADC's bits) | M4R cells 4/5: P3 reads 861 / 190 of 1024 for a `P_ADC_1X` pad driven high / low; loading cells 456..610 | agrees (P_PLUS1_A route) |
| EF-024 (ADC window centred on mid-supply) | 1x at the rails reads 214-215 / 45-46 of 255 (84 % / 18 %), equal to the VIO / GIO references; the design's expectation from EF-024 was about 211 / 40 | agrees |
| EF-015 (RDPIN restarts `%10010`) | `%10101` measurements 2-4 are back-to-back at ceil(X/T)·T; `%10011` back-to-back in M9 | no conflict (different modes; no restart claim made) |
| EF-098, EF-013 (Y = 0) | not exercised | none |
| EF-011 (TX modes losing reset-time Y) | not exercised | none |

Supersession: **none proposed.** No accepted entry is contradicted. EF-090's Support could note a second observation by a different read route.

`RESULTS.md` rows for P-M would read: M3a → EF-NNN(a); M3b → (b), (c); M5 → (d); M6 TX-S → (e), RX → (f), RX-a not observable; M9 → (g); M4R loading → (h); DOC cells → (i); **M4-out mode arms: NO RESULT, rig defect `S:571`, re-run needed** (and the `%11011` printed line flagged false).

---

## 7. Not checked, deviations

- I ran no project gate. I compiled the source once with `pnut-ts -d` into my scratch dir (not over `tests/*.bin`), and compiled a ten-line precedence check there with `pnut-ts -l`. The runtime bytecode reading in 3.1 (`E0 A2 E1 91 96 A3 96`) is consistent with the CON result, but I did not decode it against an opcode table. The CON listing and the raw rows are the evidence.
- Hand-traced: all controls, every M3a arm, the M3b input-mode and Z-above lines, both M5 modes, every M6 arm, the M4 CTL / M4R / DOC cells, two M4 mode arms by hand (`%11000`, `%11101`). The rest of M4 and all 93 M9 runs were checked by `pm1_check.py` (printed per cell). I did not hand-compare the ten M3b C-flag lines beyond the rule (mean < 64 → 64, else 0, all ten).
- Not checked:
  - that the downloaded image is the container `.bin` beyond size and mtime (no hash in the log);
  - the operator's board statements (Rev C, 20 MHz crystal, nothing attached, no power-cycle): from the dispatch and the run sheet, not from the log;
  - whether RESn clears smart-pin X / Y / Z (not documented; not needed, section 0);
  - VIO;
  - the reviews were read only for the flag code path (`pm-review-2.md:50`, `:88`), not in full;
  - the second reader's re-derivation is pending.
- Not explained, recorded, not chased:
  - the M5 pad leading IN by about B + 20 clocks (3.5);
  - the floating pad's convergence near mid-scale under `P_ADC_1X` (3.2, mechanism);
  - the `%11101` Z surviving WRPIN 0, DIR 0, a new cog and a reset period (3.4).
- Unplanned discoveries the arbiter may want in planning:
  - (1) the `S:571` precedence defect and why no check or review caught it (3.1): a run-time-built stimulus table had no self-check and no constructed-record trace;
  - (2) the `%11011` arm had no in-cell control, so the defect produced a false printed reading instead of NOT SEPARABLE;
  - (3) the grid-rule text against the table (3.6);
  - (4) the `%11101` Z carry (3.4).
- Deviations: none from the dispatch method. One scratch file of mine is a `.spin2` (the precedence check), outside the repo.
- Nothing was edited outside this file and the scratch directory. No ledger, index, register, RESULTS.md, YAML, test source or binary was touched, and nothing was committed.
