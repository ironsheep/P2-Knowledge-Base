# P-M smart-pin modes: design (Visit 2, bare board, relative routing)

Rig: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pm-smart-pin-modes.spin2` (one program, two cog images).
Build (after round 2, §11): `pnut-ts -d` v1.55.12, exit 0, **33,434 bytes**, SHA-256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458`; DEBUG 2 records, 8 of 10,746 bytes (listing). Superseded: the first build (30,046 B, `8a89fab8…072171`) and the round-1 build (32,818 B, `c8184d65…6f956d`). Listing and map only in the builder's scratch dir. §3-§5 and §8 are updated to round 2; **where any earlier text differs from §10 or §11, the later section governs.**
Sources: SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; S55 = `engineering/ingestion/sources/spin2-v55/spin2-v55-text.txt`; SP = `deliverables/ai/P2/architecture/smart_pins.yaml`; sp/ = `deliverables/ai/P2/architecture/smart-pins/`. Ledger = `.../hardware-verification/P2-EMPIRICAL-FINDINGS.md`.

## 1. Questions (only these; screen `need-screen.md` KEEP rows)

| Screen | VO | Question | Served line |
|---|---|---|---|
| M3a | VO-J-082 | Can Z be less than X in `%10101`? | sp/…10101…:41 |
| M3b | VO-J-082 | Scope `%11010`: Z above the 8-bit sample; must the ADC input mode be set separately? | sp/…11010…:134, :135 |
| M4-out | VO-J-083 | What the pin drives while DIR is low in `%11000`–`%11011`, `%11101`, `%11111` (`%11100`, `%11110` documented) | SP:492-494, :496, :498 |
| M5 | VO-J-083 | Is a WXPIN phase written in reset kept after DIRH in `%00111`? | sp/…00111…:26, SP:476 |
| M6 | VO-J-084 | `%11100` / `%11101` with B = own read state | sp/…11100…:26, sp/…11101…:26, spi-implementation-guide.yaml:23-24, :42-43 |
| M9 | VO-J-085 | Measured relation X, Y, clock → `%00110` output period | sp/…00110…:20, :164 |

Not built (cut by the screen): M1, M2, M3c, M4-in, M7, M8.

## 2. Sources the arms rest on

- Selectors SD:3731-3755 (A/B `x000` own read state :3736/:3748; `x100` OUT bit); "the resultant A drives IN in non-smart modes" SD:3767.
- TT SD:3774-3805: smart modes `x0` output disabled / `x1` enabled regardless of DIR (:3795-3797); non-DAC `0x` SMART/OUT drives (:3803-3805); "* OUT signal overridden" SD:3843 (`%11011`, `%11100`, `%11110` carry `*`; `%11000`-`%11010`, `%11101`, `%11111` do not); TT governs output enable regardless of DIR SD:3858.
- `%00110` SD:4000-4014 (phase "even during reset" :4006; reset Z[15:0] = 0 :4014); `%00111` SD:4017-4031 (:4023 no "even during reset"; reset Z = 0 :4031). SP:475 records that Parallax's documents also give all of Z zeroed in reset for `%00110` (SD vs HM).
- `%10011` SD:4208-4226; `%10101` SD:4229-4254 (X "minimum number of clock cycles", :4233; "until X clock cycles elapse and then any period in progress completes", :4244); A = B single pin :4242.
- `%11000/%11001` SD:4257-4264 ("A-input … should be a pin configured for ADC operation (M.[12..10] = %100)", :4262); `%11010` SD:4509-4548 (:4546 "RDPIN/RQPIN always returns the 8-bit sample, along with the 'armed' state in the C flag"; arming table :4528-4533; X fields :4538-4544).
- `%11011` SD:4577-4593 (WRPIN `%1_11011_0` drives, `%0_11011_0` sniffer :4579; host/full speed X :4583-4587).
- `%11100` SD:4640-4660 (positive B edge :4644; reset "held low", release = LSB of the reset word :4660); `%11101` SD:4663-4677; `%11110` reset "held high" SD:4714; `%11111` SD:4717-4725.
- Symbols S55:1426-1561; ADC input modes S55:1466-1469 ("ADC GIO/VIO/1x → IN, output OUT").
- Ledger: **EF-097** (Y written in reset is in force for `%10011`, `%10101` and the other counter modes — used for M3a's Y and M9's measuring pin); **EF-098** (`%00111` IN with Y > 0); **EF-090** (`%11100` W1 in reset is sent, P_PLUS1_B clock rig — M6 TX-K+); **EF-019** (NCO phase pair); **EF-024** (GIO ≈ 16 %, VIO ≈ 82 % of the ADC scale — M3b expectations); **EF-015** (an RDPIN acknowledge restarts `%10010` — why the M3a control is model-free); EF-013.
- **Stated prediction, from a raw log (not an accepted result):** EF-097's raw log `campaigns/2026-10-p2kb-close-out/tests/logs/debug_261009-123933.log` lines 119-122 show `%10101` with X = 2600 reading Z = 462 (rise→rise) and 126 (rise→edge), with clocks-to-IN of 2670-2684. EF-097's accepted entry does not state this, so it grounds nothing and is not registered (coordinator, 2026-11-12). It is the basis of a prediction this run can confirm: the wall-clock model W, under which **M3a-late** reads z1 < X (E about 1024, L about 512, LL 0 or 256) and **M3a-gap** reads Z < X. The served change rests on the M3a-late result, with its controls, once accepted.

## 3. Pins and safety

- **P3** observer of P4's read state (plain, `P_PLUS1_A` = `$1000_0000`): that is P4's pad only while P4's low-level mode is logic (M = 0). **P4** pin under test. **P5** source / USB partner / measuring pin, and in M4 (ADC arms, M4R) the observer of P4's **pad** (`P_LOGIC_B_FB` = `$0004_0000`, B = the pair partner). **P6** observer of P5's read state (plain, `P_MINUS1_A` = `$7000_0000`) and the RX-K clock; in M4 outside the USB pair, a plain Hi-Z pad read by its own TESTP (the in-cell float control). Nothing else.
- Every relative reach the rig writes: P3+1, P4+1, P4+2, P5-1, P6-1, and P5's B input = P4 (the P4/P5 pair). All inside P3..P6. `selok()` checks every mode word against the pin it is written to (arm table, M4 control cells, worker constants) and `pins_ok()` checks the worker images' constant words equal CON; any failure prints RIG FAIL and nothing runs.
- Worker pin operands are immediates `#PN_O3..#PN_O6` only (CTL-PATH uses registers loaded from those immediates).
- Cog 0 `PINCLEAR(P3 addpins 3)` before and after every run and at the end; every worker's `wa_fin`/`wb_fin` does DIRL and WRPIN 0 on P3..P6 before DONE.
- Deviation from the VO rows: P4's observer is **P3**, not P5 (VO-J-083 named P5 `P_MINUS1_A`). P5 is the USB DP partner, the M6 clock/data pin and the M5/M9 partner, so one observer route serves every family.

## 4. Structure

- Cog 0 supervises; `DEBUG_COGS = %0000_0001`. 78 arms × 3 repeats = 234 runs; each run is a fresh `COGINIT COGEXEC_NEW` from image A (`wa_ent`) or B (`wb_ent`) with PTRA = the record. Worker writes data with `wrlong …, ptrb++` from `R_D`, DONE (`$0D0E_0D0E`) last. Cog 0 waits up to `STEP_CLK` = 80,000,000 clocks (400 ms), then COGSTOP → HUNG. A TRAP record (`$7AA9_7AA9`) → TRAP. Both are non-results.
- Two images in one program because one image of every routine would not fit 496 longs; each is padded, not split into two programs (no load-size or interference reason for two programs).
- **Lesson 6 (what is executable at start; round-2 build).** COGINIT loads `$000..$1F7` (SD:376). Image A: code cog `$000-$0FC` (`wa_ent`..`wa_trap`'s `jmp #$`), data registers `$0FD-$133`, pad `$134-$1F7` = `$FD80_00FB` (= `jmp #\wa_trap`, cog `$0FB`). Image B: code `$000-$0D5`, data from `$0D6` to `$110`, pad `$111-$1F7` = `$FD80_00D4` (`jmp #\wb_trap`, `$0D4`). The encoding form was checked by assembling explicit `jmp #\label` forms in a scratch build (identical longs), and the round-2 pads were read from the listing hex. `pins_ok()` requires `@wa_pend - @wa_ent = @wb_pend - @wb_ent = $1F8 * 4` (hub offsets `$1018`→`$17F8`, `$17F8`→`$1FD8`).
- **Lesson 1:** no hub-executed case and no hub-timed comparison; every timed section runs from cog RAM (hub RDLONGs of M4 cells are outside the timed reads).
- **Lesson 7:** no two-cog arm.

## 5. Arms, controls, readings

### CTL-PATH (arm 0, gates every family)
Routes P4>P3, P5>P6, P5>P4 (`P_PLUS1_A` on P4), P4>P5 (`P_MINUS1_A` on P5), P6>P4 (`P_PLUS2_A` on P4): source DRVH, WAITX 200, 1024 reads; DRVL, 1024 reads. PASS = 1024/0 on every route, every repeat (as EF-097's K control). These are the A paths of every smart-pin selector the rig uses (B selectors +1/+2 use the same relative pins; TX-K+ and RX-K+ prove the B paths).

### M4-out (arms 1-8: CTL, M4R, six modes)
- **Held vs float.** Each cell pre-charges P4, P5 and P6 in normal mode (`DRVC`, 200 clocks), releases them (DIRL; the pads hold the charge), sets OUT and writes the three words (P4's smart word with DIR low: reset), WXPIN, then counts P3, P5 and P6 highs in two halves of 512 reads (12 clocks per read triple; release to last read about 62 µs). Each (TT, OUT) setting is run with a HIGH and a LOW pre-charge. Class per pad: **H** 1024/1024 (held high), **L** 0/0 (held low), **F** 1024/0 (follows the pre-charge: not held), **X** other. "Held" = drive, pull or (ADC arms) ADC input load: strength is not measured.
- **Controls (arm 1, gate `g_m4`):** cell 0, P4 driven high in normal mode after a LOW pre-charge → 1024 on P3; cell 1, driven low after a HIGH pre-charge → 0; cells 2/3, P4 and P6 Hi-Z (WRPIN 0, DIR 0) after high/low pre-charge → F on P3 and on P6. These rest on no unmeasured premise (lesson 3).
- **M4R (arm 2):** the P5-B pad route and the ADC-loading reading. See §10 and §11.
- **In-cell float control:** in every non-pair cell P6's own Hi-Z pad, pre-charged the same way, must read F, else that setting reads **N** (NOT SEPARABLE). ADC arms classify the pad on P5; the M = 0 arms and the USB pair classify on P3 (and P5's DP on P6).
- **Documented cells** (arm 1, cells 4-11): `%11100|P_OE` (`$78`) OUT 1 and 0 must read L L (SD:4660) and `%11110|P_OE` (`$7C`) H H (SD:4714) → AS DOCUMENTED / NOT AS DOCUMENTED. Deviation: the VO row calls them controls; they are judged as conformance cells, not gates, because the drive/float visibility is proven by the plain-pin cells, and SD:4660/:4714 have no EF behind them.
- **Mode arms 3-8** (word without TT, X "as a program would"): `%11000` `P_ADC|P_ADC_1X` `$0011_8030`, X `%00_0111`; `%11001` `$0011_8032`, X 7; `%11010` `P_ADC_SCOPE|P_ADC_1X` `$0011_8034`, X `$C040`; `%11011` `P_USB_PAIR` `$36` on P4 **and** P5, X `$CF5C` (host, full speed, 12 Mbps at 200 MHz) on P4, P5 observed on P6; `%11101` `$3A`, X 7; `%11111` `$3E`, X `$06C8_0007`. Eight cells each: TT `%00`/`%01` (bit 6 = `P_OE`) × OUT 0/1 × pre high/low.
- **Pre-registered per-pin codes** (TT00 OUT0, TT00 OUT1, TT01 OUT0, TT01 OUT1): `F F L H` AS THE TT RULE; `F F F F` FLOATS AT TT=%00 AND %01; `F F L L` TT=%01 HOLDS LOW REGARDLESS OF OUT; `F F H H` … HIGH …; `F F H L` TT=%01 HOLDS AT NOT OUT; L/H in a TT00 position (no X/N) HELD WITH TT=%00; any N NOT SEPARABLE; ADC arm with the M4R route failed NOT SEPARABLE; else OTHER. Every H/L reading carries the rider. Repeats must give identical codes, else NO READING. For `%11011` the TT-rule pattern is descriptive only (OUT is overridden).
- **Discriminator:** driven (level independent of pre-charge) vs float (level = pre-charge), and for driven, OUT-following vs fixed vs inverted.

### M5 (arms 9-14; `%00111` N, A, K, then `%00110` N, A, K)
B = 100 clocks, Y = `$1000_0000` (2^28), phase `$C000` in X[31:16]. Scrub every run: WRPIN, WXPIN B, DIRH, WYPIN 0, DIRL (Z zeroed in reset, Y = 0). Then: **N** WXPIN B in reset, DIRH, WYPIN Y; **A** WXPIN B in reset, DIRH, WXPIN (phase|B), WYPIN Y (positive control, SD:4023); **K** WXPIN (phase|B) in reset, DIRH, WYPIN Y. A's after-DIRH WXPIN is the same `if_z wxpin` instruction skipped in N and K (2 clocks either way). Recorded from the Y write: `fin` first smart IN (TESTP P4), `fpad` first pad high (P3), `fin2` next IN after AKPIN.
- **Gate (per mode):** no HUNG, every value present, fN − fA ≥ 4B, overflow period (fin2 − fin) of A and K within 20 of N's, every repeat. Model-free (does not assume the M9 answer). Repeats agree ±20.
- **Readings:** K KEPT if |fK − fA| ≤ B and |fK − fN| ≥ S − B (S = fN − fA); LOST symmetrically; else OTHER. Same on fpad when it separates (≥ 4B); fpad and fin disagreeing → NOT SEPARABLE; fpad not separating → the fin reading stands.
- **Expected:** A ≈ 4B (fin), N ≈ 16B (fin); fpad N ≈ 8B for `%00110` (Z[31] rises at 2^31), ≈ 16B for `%00111` (overflow pulse); A/K-kept fpad ≈ 0 for `%00110`. The `%00110` K cell also reads the SD:4014 / HM "all of Z zeroed" conflict SP:475 records.

### M6 (arms 15-23)
- **TX-K+** `P_SYNC_TX|P_OE|P_PLUS1_B` (`$0100_0078`), X 7 continuous, W1 `$A5` in reset, DIRH, W2 `$3C`, P5 `P_TRANSITION|P_OE` 100-clock base, 32 transitions (EF-090 arm A, except the pad is read on P3 instead of a receiver). Positive: c_pre 0, ≥ 6 pad transitions, IN.
- **TX-K−** same, P5 configured, 0 transitions. Negative: c_pre 0, ≤ 1 transition, last 1 (= W1's LSB, SD:4660, proven in-run).
- **TX-S** `P_SYNC_TX|P_OE` (`$78`), no B selector (the guide's example, spi-implementation-guide.yaml:33). Readings: premise c_pre = 0 (else NOT SEPARABLE); last 1 and ≤ 1 transition NO SHIFT; last 0 and ≤ 2 ONE SHIFT ON ITS OWN RELEASE RISE (positive-edge only: `$A5` = b0 1, b1 0, so one shift stalls at 0); ≥ 3 SELF-CLOCKED; else OTHER. Sample loop 2048 × ~18 clocks.
- **RX-K+** `P_SYNC_RX|P_PLUS1_A|P_PLUS2_B` (`$1200_003A`), X 7 (sample before edge), data on P5, clock on P6, 8 software bits of `$A5` LSB first, 20 clocks per phase. Positive: IN and Z>>24 = `$A5`. **RX-K−** no clock: no IN. Gate `g_rx`.
- **RX-a** (the VO row's construction) `P_SYNC_RX|P_PLUS1_A` (`$1000_003A`), TT 00, B = own undriven pad: no IN → NOT OBSERVABLE (as VO-J-084 pre-registers); IN → WORD WITHOUT A DRIVEN B (raw).
- **RX-b** `P_SYNC_RX|P_PLUS1_A|P_OE` (`$1000_007A`): the own pad driven by its own OUT (RX does not override OUT, SD:3843) is the B clock; data on P5. `$A5` WORD OF THE PATTERN / no IN NO WORD / else GARBAGE. Premise (lesson 3): P3 read the own pad 1 after each of 8 OUT highs and 0 after each low.
- **RX-c0 / RX-c1** `P_SYNC_RX|P_OE` (`$7A`), A = B = own pad (the single-line case a user reaches by omitting the selector on a data line), X `%0_00111` / `%1_00111`: `$00` ZEROS, `$FF` ONES, no IN NO WORD, else OTHER; same premise.
- Deviation: RX-b and RX-c are added because RX-a cannot give a B edge, and a B edge on the own pin needs the pin's own OUT to drive it.

### M3a (arms 24-32)
P4 `P_COUNTER_TICKS|P_PLUS1_A|P_PLUS1_B` (`$1100_002A`), X = 1100, Y per arm written in reset (EF-097); P5 `P_NCO_FREQ|P_OE` base 1, Y `$0100_0000` → T = 256; P6 reads P5's pad. Arms: Y=%00 E (source started 2000 clocks before DIRH of P4), L (started at D = 600 after DIRH), LL (D = 3000 > X); Y=%01, %10, %11 each E and L. Loop: start the source at D (late), record P5's first rise s1 on P6 (2-bit history), and up to 4 IN events (RDPIN Z, time), window 20,000; c_pre (P6 before), c_post (P6 after), loop count and end time (loop period p).
- **Control `g_m3a` (model-free):** every Y=%00 arm, every repeat: 4 events, the 4th Z a nonzero whole multiple of T (±4). Deviation: not "Z at or above X with the source early" (VO-J-082) — the wall-clock model predicts Z < X for an early start too, so that control would rest on the hypothesis; and not "4th = 1280", which assumes no restart on the RDPIN acknowledge (EF-015 found one in `%10010`).
- **Premises per run:** n ≥ 2, c_post in 64..192, s1 present; late arms c_pre = 0 and ts present.
- **Readings:** every arm Z BELOW X SEEN / Z ≥ X IN EVERY MEASUREMENT. Y=%00 arms, z1 against models with s ∈ [s1 − p − 4, s1 + 4]: **W** (X counts wall clocks from the start) z1 = ceil((X − s)/T)·T; **P** (X counts clocks inside periods) z1 = PM = 1280; LL (s > X): z1 = 0 EMPTY MEASUREMENT COMPLETES, z1 = T FIRST PERIOD ONLY, z1 = PM P. A W value that changes across the s range, equals PM, or s straddling X → NOT SEPARABLE. Expected W: E 1024, L 512.
- **Verdict:** Z CAN BE LESS THAN X (n of m arms) / Z ≥ X IN EVERY READ ARM; Y=%00 model: X COUNTS CLOCKS INSIDE PERIODS / X COUNTS WALL CLOCKS FROM THE START (+ empty / late-first-period notes) / MIXED. Y=%01..%11 single-pin arms are Z<X characterization only (no exact model is pre-registered for them).

### M3b (arms 33-42)
X = `$C040` (B 48, A 16, 68-tap: the served example's). Settle 200,000 clocks after DIRH; 64 × `RQPIN WC` 102 clocks apart (OR, AND, min, max, sum of the low byte, C count), first RQPIN and a final `RDPIN WC` kept whole. PASM `RQPIN`/`RDPIN` give Z itself (Spin2 `RDPIN()` would put C in bit 31).
- **C-DH / C-DL** `P_ADC_SCOPE|P_PLUS1_A` (`$1000_0034`), P5 driven high / low: the digital references. **R-GIO** `$0010_0034`, **R-VIO** `$0010_8034`: internal references. **R-1XH / R-1XL** `P_ADC_SCOPE|P_ADC_1X|P_OE` (`$0011_8074`) with OUT 1 / 0: the input mode set, own pad driven to a known rail. **O-H / O-L** `P_ADC_SCOPE|P_OE` (`$74`), OUT 1 / 0: input mode omitted, same pad levels. **O-FH / O-FL** `P_ADC_SCOPE` (`$34`), undriven, P4 pre-charged high / low first, settle 1,000 clocks (§11): characterization.
- **Gates:** `g_adc` mean(R-GIO) + 64 ≤ mean(R-VIO), both in 8..247 (EF-024: ≈ 40 and ≈ 211); `g_dig` C-DH and C-DL each max − min ≤ 2 and 128+ apart. Arm agreement ±8 of repeat 1 (one hung M3b run voids all M3b readings).
- **Z above bit 7** (gated on `g_adc`): OR/AND of every read of every arm masked `$FFFF_FF00`: ZERO / CONSTANT $v / VARY.
- **Input mode** (gated on both): high side |R-1XH − DH| < 12 NOT SEPARABLE, |O-H − DH| ≤ 3 DIGITAL, |O-H − R-1XH| ≤ 12 ADC, else OTHER; low side the same. Both DIGITAL → NEEDED; both ADC → NOT NEEDED. Deviation: VO-J-082 names `P_ADC_1X` among "known internal-reference inputs"; 1x measures the pad (S55:1469), so it is used with the pad driven to a known rail, paired with the omitted arm at the same rail.
- **C flag** (characterization): 64 of 64 when mean < 64 (armed per SD:4532, A = 16, never triggered at B = 48), 0 otherwise; mean 56..72 NEAR THRESHOLD.

### M9 (arms 43-77)
- Measuring pin P5 `P_PERIODS_TICKS|P_MINUS1_A|P_MINUS1_B` (`$7700_0026`), X = N periods, Y = %00: Z = clocks of N rise-to-rise periods (EF-097 R3 measured this path exactly: 8 × 128 = 1024). Deviation: `%10011` instead of the VO's `%10101`: one pin, an exact period count, and no second-pin alignment premise.
- **M9C controls (`g_m9`):** P4 toggled by the worker, `REP #1 DRVNOT` (half 2) or `REP #2 DRVNOT; WAITX k` (k 33, 96, 4996), counts 6N+64 / 6N+16; the run's own GETCT pair gives half = dt / count (loop overhead < count, so the floor is exact); Z must equal N × 2 × half ± 2 with IN, every repeat (periods 4, 74, 200, 10,000 clocks; N 1024, 256, 64, 8). Like with like (lesson 5): the expected value is computed from the run's own measured toggle rate.
- **Grid (31 cells):** X 1, 2, 3, 10, 100, 1000 × Y from `$7FFF_FFFF`, `$4000_0000`, `$2000_0000`, `$1555_5555`, `$0400_0000`, `$0123_4567`, `$0001_0000`, keeping cells with every model period ≥ 4 clocks (the chain is proven at 4) and P0 ≤ 2^20. P4 `P_NCO_FREQ|P_OE` (`$4C`), WXPIN X, DIRH, WYPIN Y; P5 DIRH; two completions with RDPIN; z2 is the reading. N = 2^22 / P0 (2^23 at X = 1000), at least 8; wait limit per completion 2N(P0+1) + 4P0 + 20,000.
- **Models (pre-registered):** total clocks for N periods M0 = N·X·2^32/Y, M1 = N·(X+1)·2^32/Y, M2 = N·X·2^31/Y (doubled Y), M3 = N·(X+1)·2^31/Y; match |z2 − Mk| ≤ X + 6 (edges fall on base-period boundaries: one base period of quantization). M0/M1 separate by N·P0/X ≥ 8,388 clocks at X = 1000 against a tolerance of 1,006. M0 and M3 coincide at X = 1 (resolved by the AND over cells).
- **Verdict:** AND of the read cells' sets → READING Mk / NO MODEL MATCHES / UNRESOLVED; each cell prints period × 1000 and P0; BACK-TO-BACK / GAP (wall time between completions − z2 ≤ 64) is characterization (shows whether an RDPIN restarts `%10011`).

## 6. Gate flags: TRUE and FALSE assignments (lesson 4; program line numbers)

Line numbers are of the round-2 file.

| Flag | TRUE (initial) | FALSE | Final |
|---|---|---|---|
| `g_path` | :671 `ok := TRUE` | :683 (hung), :687 (a route ≠ 1024/0) | :688 |
| `g_m4` | :873 | :877, :880, :882 | :883 (`and g_path`) |
| `g_m4r` (route) | :888 (`g_m4`) | :892 (hung), :896 (a drive cell ≠ 1024/0 on P5, plain or ADC), :898 (plain Hi-Z pair not F on P5 or P6) | :899 |
| `m4load` `ex` (premise exercised) | :828 | :836 (P3 = 0 or 1024 in a loading cell) | read at the reading line |
| `m4load` `ag` / `cl6` | :829 (`not anyhg`) / :830 | :838 (P5 class differs between repeats) / :840 (P6 not F) | read at the reading line |
| `g_tx` | :1105 (`g_path`) | :1122 (TX-K+), :1124 (TX-K−) | :1125 |
| `g_rx` | :1159 (`g_path`) | :1162 (RX-K+), :1164 (RX-K−) | :1165 |
| `g_m3a` | :1342 (`g_path`) | :1349 (hung / n ≠ 4), :1351 (4th not k·T) | :1352 |
| `g_adc` | :1531 (`g_path`) | :1534, :1536 | :1537 |
| `g_dig` | :1538 (`g_path`) | :1541, :1543, :1545 | :1546 |
| `g_m9` | :1722 (`g_path`) | :1742 | :1743 |
| M5 per-mode `ok` | :984 (`g_path`) | :988 (hung), :991 (no IN), :993 (no second IN), :996 (N − A < 4B), :998 (overflow period differs) | used at :1004 |
| M3a arm `ag` | :1372 `AG_OK` | :1375 `AG_PREM`, :1384 / :1386 `AG_REP` | (codes 0/1/2, not booleans: Spin2 TRUE = −1) |

**Lesson 2 (consumable flags traced):** every IN a control reads is acknowledged only where intended — M5: the after-DIRH WXPIN (A) and the WYPIN precede t0; AKPIN only between fin and fin2. M9C reads P5 with RQPIN (no acknowledge) and TESTP. M9/M3a acknowledge with RDPIN and wait for the next IN. M6 TX: WYPIN W2 acknowledges any IN raised at release; IN is then raised again only by a word advance, which needs a B edge (TX-K− has none). RX: only WRPIN/WXPIN in reset acknowledge before the word.

## 7. Hand traces (constructed records)

- **PATH:** every route 1024/0 in 3 repeats → PASS. One route 1023 → FAIL → every family's gate starts FALSE → all verdicts RIG FAIL.
- **M4 mode arm:** pre-H/pre-L P3 totals: TT00 OUT0 1024/0 (F), TT00 OUT1 1024/0 (F), TT01 OUT0 0/0 (L), TT01 OUT1 1024/1024 (H); P6 1024/0 in each → `$0012` → AS THE TT RULE. Same but TT01 OUT1 0/0 → `$0011` → HOLDS LOW REGARDLESS (+ rider). P6 1024/1024 in one setting → that code N → NOT SEPARABLE. Repeat 2 TT01 OUT1 P3 1000/1024 → X → code differs → NO READING. USB pair: P5 codes from P6, no in-cell control.
- **M4 CTL:** cell 0 P3 512+512 / P6 512+512, cell 1 0+0 / 0+0, cells 2/3 F/F → PASS. Cell 0 P3 = 1000 → FAIL → every M4 line RIG FAIL. DOC `%11100`: OUT1 pair 0/0, OUT0 pair 0/0, P6 F → "OUT1 L OUT0 L AS DOCUMENTED"; OUT1 1024/0 → "OUT1 F … NOT AS DOCUMENTED".
- **M5:** fN 1604, fA 404, fK 406, periods 1600 → S 1200 ≥ 400; |fK − fA| 2 ≤ 100, |fK − fN| 1198 ≥ 1100 → KEPT; duty pads 1604/404/406 → KEPT → READING KEPT. fK 1602 → LOST. fK 1000 → OTHER. Freq: fin KEPT but pads pN 802, pA 6, pK 806 → pad LOST → NOT SEPARABLE (IN and pad disagree). Period of K 1616 vs N 1600 → gate FALSE → RIG FAIL.
- **M6:** TX-S c_pre 0, last 0, 1 transition → ONE SHIFT; last 1, 0 transitions → NO SHIFT; 40 transitions → SELF-CLOCKED; c_pre 64 → NOT SEPARABLE. RX-b IN 1, Z `$A500_0000`, 8/0 → WORD OF THE PATTERN; 0/0 → NOT SEPARABLE; IN 0 → NO WORD. RX-c0 IN 1, Z 0 → ZEROS.
- **M3a:** L arm s1 740, loops 200, tend 6000 → p 31, s ∈ [705, 744] → W ∈ {ceil(395/256), ceil(356/256)}·256 = 512, 512 → W 512; z1 516 → W; z1 1280 → P; z1 900 → OTHER. E arm s1 140 → s ∈ [105, 144] → W 1024; z1 1024 → W. LL s1 3140 > X → z1 0 → EMPTY MEASUREMENT COMPLETES; 256 → FIRST PERIOD ONLY. Control: 4th z 1280 → (1284 // 256) = 4 ≤ 8, ≥ 252 → pass; 1100 → 80 → FAIL. Repeat-identical: all three repeats z1 516 → READING; varying: repeat 2 z1 1280 → model differs → NO READING (repeats disagree). Verdict: E W, L W, LL W-a → "X COUNTS WALL CLOCKS FROM THE START, an empty measurement completes".
- **M3b:** R-GIO 40, R-VIO 211 → ADC PASS; DH 255 (min = max), DL 0 → DIGITAL PASS. O-H 255, R-1XH 212 → |212 − 255| = 43 ≥ 12, |255 − 255| ≤ 3 → DIGITAL; O-L 0, R-1XL 41 → DIGITAL → NEEDED. O-H 210, O-L 42 → ADC, ADC → NOT NEEDED. R-1XH 250 → NOT SEPARABLE. OR of all reads `$0000_00FF` → masked 0 → ZERO.
- **M9:** X 1000, Y `$4000_0000`: P0 4000, N 2097; M0 8,388,000, M1 8,396,388, M2 4,194,000, M3 4,198,194; z2 8,388,000 → `%1000`; 8,396,390 → `%0100`; 5,000,000 → `%0000` NO MODEL MATCHES. X 1, Y `$2000_0000`: P0 8, N 524,288; M0 = M3 = 4,194,304 → z2 4,194,304 → `%1001`. AND over cells `%1000` → READING M0. M9C half 2: dt 12,420, count 6,208 → half 2 → expected 4,096.

## 8. Hand-over facts for the run sheet

| Item | Value |
|---|---|
| File | `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pm-smart-pin-modes.spin2` (+ `.bin`) |
| Build | `pnut-ts -d` v1.55.12, 33,434 bytes, SHA-256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458` (round 2) |
| Board | bare P2 Edge, nothing attached, no wiring; 200 MHz from the 20 MHz crystal, no clock change |
| Pins in use | P3, P4, P5, P6 driven or configured by the program; keep P0-P7 clear; DEBUG P62/P63 |
| Load | RAM with DEBUG (pnut-term-ts, or PNut Run with DEBUG); no power-cycle needed; order within Visit 2 free |
| Run time | about 5 s of test (M9 ≈ 4.8 s), then about 425 lines of output |
| Hang limit | 400 ms per run (234 runs: 78 arms × 3); each hung run adds 0.4 s and prints `HUNG <arm> <repeat>` |
| End marker | `=== END ===` then DEBUG_END_SESSION |
| Expected log shape | legend; CTL PATH; M4 raw / CTL M4 / CTL M4R route / two M4R ADC-loading lines / DOC / modes; M5; M6; M3a (with M3a-late, M3a-restart, M3a-gap); M3b (with O-F line); M9; VERDICT lines for M3a-late, M3b-Z, M3b-input, M9; PINS line; END |

## 9. Open risks for the reviewer

1. **M4 float retention.** The F class needs the released pad to hold its charge for about 62 µs (round 2). If it does not, CTL M4 fails (loud) and M4 is lost; nothing is misread. A weak pull (USB host 15 kΩ in idle, if active in reset) reads as HELD, with the drive-or-pull rider: the rig does not measure drive strength.
2. **M4 USB:** host mode only; device mode not tested. P4/P5 both configured; if `%11011` needs DIR high to drive at all, it reads F, which is the answer for reset.
3. **M3a RDPIN restart:** unknown for `%10101`; it can change measurements 2-4 under W, which is why only z1 is model-judged and the control is model-free. Z < X in measurements 2-4 is still counted (a user reading with RDPIN sees it).
4. **M3a s1 resolution** is the poll loop period (~30-40 clocks); a W prediction near a T boundary reads NOT SEPARABLE. The E arm's phase is not chosen exactly (≈ 140 expected; the boundary is at 76).
5. **M3a Y=%01..%11** with A = B on one pin have no exact model; reported as Z<X characterization.
6. **M3b digital reference:** the scope sample for an all-ones stream is unknown (255, or a wrap). If DH and DL do not separate, `g_dig` fails → input-mode RIG FAIL (Z-above still reads).
7. **M3b one hung run** voids every M3b reading (global agreement flag); a deliberate simplification.
8. **M5 A arm:** if the after-DIRH WXPIN restarts the base-period counter, A shifts by < B (within tolerance).
9. **M6 TX-S NO SHIFT** cannot separate "own state cannot clock the transmitter" from "the release transition is not registered as an edge"; TX has no other way to move its own pad (OUT is overridden). RX-b answers whether the own read state can clock at all.
10. **M9 edge quantization** assumed at base-period boundaries (tolerance X + 6); a different quantization would read NO MODEL MATCHES with the measured period printed. The chain is proven at periods 4-10,000 clocks; grid cells go to 655,360 (P0) and are covered only by the same `%10011` path.
11. **Analysis code** is hand-traced (section 7), not executed on constructed records; no emulator exists here.
12. **Arm count** is fixed at 76 (78 after round 1); `pins_ok()` checks the families sit in their index ranges.

## 10. Round-1 changes (review `pm-review-1.md`, 2026-11-12)

Each finding was checked against the code and the sources before it was acted on. Backups: `.backups/…/test-evidence-trust-pm-smart-pin-modes.spin2.20261112-234320`, `.backups/…/pm-design.md.20261112-234321` (`engineering/tools/backup-file.sh`).

| Id | Ruling | Why, and what changed |
|---|---|---|
| **B1** | **Accepted** | Verified. EF-071 (ledger :1084-1103) read a DAC/ADC-mode pin's read state through `P_MINUS1_A` and saw the ADC's decisions, or 0 with the ADC off. P3's `P_PLUS1_A` is the same route (SD:3737), and the three ADC arms carry `P_ADC_1X` (S55:1469 "ADC 1x → IN"). So the old P3 reading of those arms was the ADC, not the pad. **Fix (route a):** for `%11000`, `%11001`, `%11010` the pad is read on **P5 = `P_LOGIC_B_FB`** (`$0004_0000`, M[12:9] = `%0010`, S55:1458 "Logic level B → IN"), DIR low. B is the pair partner's pad: SD:3869 says each pin circuit "connects to its own pin, as well as its odd/even adjacent pin", and P4/P5 are a pair. That reading is a premise, so a new arm **M4R** (arm 2, 8 cells, `m4rt`) proves it in-run before any ADC cell is read. P4 plain, driven high and low over the opposite pre-charge → P5 must read 1024 / 0. P4 plain Hi-Z → F. **P4 in normal mode with `P_ADC_1X`**, driven (DIR high, OUT) → 1024 / 0. The same P4 with DIR low (the ADC input attached to a floating pad: the loading premise) → F. P6's own Hi-Z pad must read F in both Hi-Z pairs. Gate `g_m4r`; when it fails, the three ADC arms print **NOT SEPARABLE** and the M = 0 arms are untouched. P3 is still recorded in every cell; for the ADC arms it is raw only, never classified, and M4R prints the ADC pin's P3 read as characterization (B1's mechanism, seen in-run). Knock-on changes: the in-cell float control moves from P5 to **P6's own Hi-Z pad**, pre-charged with P4 and read by its own TESTP (normal mode, A = own pin); the USB pair keeps P6 = `P_MINUS1_A` for DP. The M4 normal-mode drive now drives P4 only. Cells are 5 longs (P4, P5, P6 words, X, flags) and three columns are counted (P3, P5, P6): 12 clocks per read triple, so the read window grows from about 41 to about 62 µs, and the M4 CTL Hi-Z cells and the in-cell control use the same window. |
| **SF1** | **Accepted** | Verified: `m3lt` scanned every z of every Y. Now three verdicts. **M3a-late** (the headline, the served case): z1 of the Y=%00 arms E, L, LL. **M3a-restart**: z2..z4 of the Y=%00 arms. **M3a-gap**: Y=%01..%11. Per-arm agreement is checked on the quantity each verdict uses. The header pre-registers all three. |
| **SF2** | **Accepted** | Verified: Q_OT arms were dropped from `n00`. Now any read Y=%00 arm in OTHER makes the model verdict "MIXED / OTHER (n arm(s) fit no model: <names>)" (mask `om`, read arms only). NOT SEPARABLE arms are counted and printed, not used. |
| **SF3** | **Accepted as a rename; the discriminating step is rejected** | *(Reason corrected in round 2, after the reviewer's ruling.)* The limit is not an unknowable pad capacitance. P4's own normal-mode `P_LOW_15K` / `P_HIGH_15K` drive (S55:1504, :1515) is an in-run known resistor that could, in principle, calibrate a decay. The real limits are two. (1) **Time resolution:** with a pad of a few pF, a 15 kΩ pull gives τ ≈ 50-100 ns, against a 60 ns read triple (10 ns at best for a one-pin `REP` loop), so the measurement would be marginal and would need a new arm. (2) **Scope:** drive strength is outside VO-J-083's discriminator ("all 0, all 1, or mixed"). No second driver can reach P4's pad without wiring either. **Renamed:** H/L = "held high/low (drive or pull; strength not measured)". The patterns are now "TT=%01 HOLDS LOW / HIGH REGARDLESS OF OUT", "TT=%01 HOLDS AT NOT OUT" and "HELD WITH TT=%00", and every reading with an H or L prints the rider "[held = drive or pull, strength not measured]". The legend and header say so. |
| **SF4** | **Accepted** | Verified: O-F followed O-L, which drove the pad low. O-F is split into **O-FH / O-FL** (arms 41, 42; action 3 / 4 pre-charges P4 high / low in normal mode, releases, then configures). Readings: FOLLOWS THE PRE-CHARGE / INDEPENDENT OF THE PRE-CHARGE + class / OTHER, as characterization. |
| **SF5** | **Accepted** | Rail premise added to `imcls`: \|R-1XH − R-VIO\| ≤ 12 (high side), \|R-1XL − R-GIO\| ≤ 12 (low side), else that side is NOT SEPARABLE. Both reference means are printed on the verdict line. |
| N1 | Accepted | The scrub now writes its phase-0 WXPIN **after** DIRH (the act arm A proves), so it no longer uses the act K tests. Old X/Y are live for 2 clocks after DIRH; the shortest base period any earlier arm leaves on P4 is 7 clocks (`X_ARX`), so no addition happens in that window. |
| N2 | Accepted | `shi` = s1 + 16. |
| N3 | No change | It fails loud (RIG FAIL), and that behaviour is contrary to SD:4246. |
| N4 | Already so | C-flag, BACK-TO-BACK/GAP, O-FH/O-FL and the two M3a characterization lines are in no headline. |
| N5 | Accepted | "NO SINGLE MODEL FITS EVERY READ CELL (… cells with no model n)". |
| N6 | Accepted | Verified SD:376: COGINIT loads `$000..$1F7`. Both pads now run to `$1F7`: image A `$134..$1F7` = `$FD80_00FB` (`wa_trap` `$0FB`), image B `$10D..$1F7` = `$FD80_00D1` (`wb_trap` `$0D1`), read from the listing hex. `pins_ok()` checks a `$1F8 * 4` span. |
| N7 | Accepted | §6 table redone, with every FALSE line of M5's `ok`. |
| N8 | Noted | Any KB text from TX-S "ONE SHIFT" names TX-K− as the grounds for the LSB at release. |
| N9 | Accepted | The grid rule is in the program header (M9 readings). |
| N10 | Accepted | `LB_N` = 400; an overflowing line ends in "~" (marker, header HOW TO RUN). The longest line (M4-CTL raw, 12 × 3 columns, at most 512 per half) is about 300 characters. |

**Hand traces (round 1).**
- **M4R passes.** Repeat 1-3 P5 totals in cells 0..7: 1024, 0, 1024, 0, 1024, 0, 1024, 0 (pairs (2,3), (6,7) → F); P6 1024/0 in both Hi-Z pairs (F) → `g_m4r` TRUE. `%11000` cells: P5 TT00 1024/0, 1024/0 (F F), TT01 OUT0 0/0 (L), OUT1 1024/1024 (H), P6 F in each → "M4 %11000 P4: (pad on P5) codes F F L H -> AS THE TT RULE … [held = drive or pull …]". The P3 column (for example 410/395 in cells 4/5) is printed and not classified.
- **M4R fails on loading.** Cells 6/7 P5 0/0 (the ADC input pulls the floating pad low) → pair 3 class L → `g_m4r` FALSE → the three ADC lines print "NOT SEPARABLE (the pad route of an ADC-configured pin was not proven in-run)"; `%11011`/`%11101`/`%11111` read as before.
- **M4R fails on the route.** Cell 0 P5 0 (B is not the partner pad) → FALSE → the same NOT SEPARABLE.
- **The review's false reading, now.** ADC gated off with TT=%00: the old P3 0/0 would have read L ("DRIVES WITH TT=%00"). Now the pad on P5 floats → F, whatever the ADC does.
- **SF3, drive versus pull.** USB TT00 cells P3 0/0 under both pre-charges (15k host pull-downs) → L L → "HELD WITH TT=%00 [held = drive or pull, strength not measured]". The reading no longer claims a drive.
- **SF1.** E z1 1024, L 512, LL 0; z2..z4 1280 each; Y=%01 E z 512 → "M3a-late: Z CAN BE LESS THAN X (z1 < X in 3 of 3 arms read); model: X COUNTS WALL CLOCKS FROM THE START, an empty measurement completes"; "M3a-restart: Z >= X in every read arm, 0 of 3"; "M3a-gap: Z < X SEEN in 1 of 6". With P (z1 1280 ×3): "Z1 >= X IN EVERY READ ARM (3 arms read); model: X COUNTS CLOCKS INSIDE PERIODS", whatever the gap line says.
- **SF2.** E W, L z1 900 (OTHER), LL WA → "model: MIXED / OTHER (1 arm(s) fit no model: M3a-Y%00-L)".
- **SF4.** O-FH 255, O-FL 0, DH 255, DL 0 → FOLLOWS THE PRE-CHARGE; O-FH 3, O-FL 2 → INDEPENDENT OF THE PRE-CHARGE, DIGITAL LOW.
- **SF5.** R-1XH 212, R-VIO 211 → premise holds; R-1XH 180 → \|180 − 211\| = 31 > 12 → high side NOT SEPARABLE → verdict NOT SEPARABLE.

**Run time.** M4 cells take about 12.3k clocks instead of 8.2k; 68 M4 cells × 3 repeats add about 4 ms. M4R (8 cells) and O-FL add about 5 ms. The total stays about 5 s (M9 ≈ 4.8 s); 234 runs; output about 420 lines.

**Open risks added.** (a) M4R proves the P5-B route and the ADC-loading premise for `P_ADC_1X` in **normal** mode. The smart ADC cells use the same M field, but whether a smart ADC mode in reset loads the pad differently is not separately proven; a load there reads as HELD (a real effect on a live bus, reported under the drive-or-pull rider). (b) `P_LOGIC_B_FB` is "output feedback"; with DIR low in normal mode P5 does not drive (DIR enables output), and M4R's Hi-Z cells would show any disturbance of P4's pad. (c) The in-cell float control is now P6's pad, not P5's: the same window, a different pin.

## 11. Round-2 changes (review `pm-review-2.md`, READY with two SHOULD FIX, 2026-11-13)

Backups: `.backups/…/test-evidence-trust-pm-smart-pin-modes.spin2.20261113-000013`, `.backups/…/pm-design.md.20261113-000014`. Build: 33,434 B, SHA-256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458`.

| Id | Ruling | Verified, and what changed |
|---|---|---|
| **SF6** | **Accepted** | Verified: M4R cells 6/7 ran with OUT = 0, and the round-1 gate did not consult P3, the ADC's own output. (a) A new method `m4load(k)` prints one ADC-loading line per OUT level. The premise is **EXERCISED** only when P3 (P4's read state, which is the ADC's bits per EF-071) is strictly between 0 and 1024 in both loading cells of every repeat; otherwise **NOT EXERCISED (ADC idle)** and the loading reading is **NOT SEPARABLE**. Exercised: P5 F → NO LOAD SEEN; L/H/X → LOAD SEEN (class); P6 not F → NOT SEPARABLE; repeats differ → NO READING. (b) Cells 8/9 add OUT = 1 (`F_OUT | F_PRE`, `F_OUT`): `N_M4R` = 10, 30 data longs ≤ ND 36, and `pins_ok` checks `3 * N_M4R <= ND` while `celok` covers the new cells (the table loop runs to `N_M4R`). The route gate `g_m4r` is now the route only: plain drive, plain Hi-Z, ADC-configured drive. Loading does not gate the ADC arms, because a smart ADC cell's pad is observed directly on P5 (the reviewer's reasoning, which I checked), and a load there reads HELD, a real effect. (c) The ADC arms' rider reads "[held = drive, pull or ADC input load, strength not measured]" (`lname4` takes an `adc` flag). Header CONTROLS and READINGS updated. |
| **SF7** | **Accepted (short settle)** | Verified: O-FH/O-FL waited `wb_set` = 200,000 clocks (1 ms) after release; M4 proves charge holding only over its ~62 µs window. The settle is now `SETTLE_F` = 1,000 clocks for actions 3/4 (`cmp hb_p3, #3 wc` / `if_nc mov kk2, wb_setf`). The 68-tap filter settles in 68 clocks. Release to the last of the 64 reads: 1,000 + 64 × ~122 ≈ 8,800 clocks ≈ 44 µs < 62 µs, so the FOLLOWS / INDEPENDENT readings stay. The other M3b arms keep the 1 ms ADC settle. |
| SF3 ruling | **Recorded** | The §10 SF3 reason is corrected: the real limits are time resolution and scope, and `P_LOW_15K` / `P_HIGH_15K` could calibrate in principle. The constraint on the served text is below. |
| N11 | Accepted | §3, §4, §5, §6, §8 and §9 risk 1 now carry the round-2 facts: arm numbers, P5/P6 roles, the pad layout `$134..$1F7` / `$111..$1F7`, the 62 µs window, 234 runs, HELD wording, the build. |
| N12 | Accepted | The over-long header PINS line is rewrapped. |
| N13 | Noted | Risk (a) of §10 is now concrete in SF6's EXERCISED / NOT EXERCISED line. |

**Constraint on the served text (Phase 2, from the reviewer's SF3 ruling).** Any served line written from M4-out:
- keeps the rider and the line "Not documented: drive strength during reset";
- never reuses the Silicon Doc's "Output held low / held high" wording (`smart_pins.yaml:495, :497`, SD:4660, :4714 imply a drive) for `%11000`-`%11011`, `%11101` or `%11111`. A form such as "During reset with TT=%01 the pad is held at OUT (measured on a bare pin; drive strength not measured)" is acceptable;
- for `%11011` at TT `%00`, may call an L reading *consistent with* SD:4583's 15k host pull-downs, not "measured as" them;
- never upgrades "AS THE TT RULE" to "drives as the TT table says";
- for the ADC modes, keeps "drive, pull or ADC input load", and states whether the M4R loading premise was EXERCISED (NOT EXERCISED: no claim about ADC loading);
- where NO LOAD SEEN is used to narrow a smart-mode HELD, says the narrowing is *inferred*: M4R measures the ADC in normal mode, and a smart mode in reset is not the same state (review round 3).

**Hand traces (round 2).**
- **SF6, premise exercised, no load.** Repeats 1-3, P3 in cells 6/7/8/9 = 840/165/838/166 (the ADC converting at the rails); P5 1024/0 in both pairs; P6 F → "M4R ADC loading, OUT 0: read state on P3 (repeat 1) 840/165, pad on P5 1024/0, premise EXERCISED (ADC converting) -> NO LOAD SEEN …", and the same for OUT 1.
- **SF6, premise exercised, load.** P3 840/165, P5 0/0 → "… EXERCISED … -> LOAD SEEN (class L): the ADC input moves a floating pad". `g_m4r` is unaffected, and the `%11000` TT00 cells then read L on P5 → "HELD WITH TT=%00 [held = drive, pull or ADC input load, …]".
- **SF6, premise not exercised.** P3 0/0 in cells 6/7 (ADC idle at OUT 0, the EF-071-like gating), P5 1024/0 → "… premise NOT EXERCISED (ADC idle) -> NOT SEPARABLE". With P3 840/165 in cells 8/9, the OUT 1 line still reads EXERCISED. One repeat with P3 = 1024 in cell 8 → OUT 1 NOT EXERCISED. The route gate is unchanged, so with the route passing the ADC arms are read.
- **SF6, route fails.** Cell 4 P5 = 0 → `g_m4r` FALSE → both loading lines "RIG FAIL (route not proven)", and the ADC arms NOT SEPARABLE.
- **SF7.** O-FH 255, O-FL 0 (DH 255, DL 0) → FOLLOWS THE PRE-CHARGE, read within 44 µs of release. A pad that decayed before 62 µs would also fail CTL M4's Hi-Z cells (loud), so a leak-made INDEPENDENT reading cannot pass with M4 passing over the same window.

**Run time.** Two M4R cells (≈ 25k clocks × 3) add about 0.4 ms. O-FH/O-FL drop 199,000 clocks of settle each × 3, which saves about 6 ms. Net about −5 ms: still about 5 s (M9 ≈ 4.8 s). Still 234 runs; output about 425 lines (two loading lines replace one characterization line).
