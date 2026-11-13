# P-M smart-pin modes, Visit 4 (re-run of the M4-out arms): first-reader analysis (2026-11-13)

First reader. Method (AUTHORITATIVE-SOURCES §1.5.3): gates first; every cell derived from the raw `RAW` rows against the pre-registered readings in `pm-design.md` §V4.5 (and the source header `S:109-171`) with my own script; the program's own reading lines were opened only afterwards, to compare.

Log (git-ignored; cited `L<n>`): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/logs/debug_261113-154709.log` (94 lines, 2026-11-13 15:47:09-10 local; load 1 of Visit 4).
Program (cited `S<n>`): `.../campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pm-smart-pin-modes.spin2`, commit `9825e495`, unmodified in the working tree (`git diff 9825e495 -- <file>` empty).
Design: `engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pm-design.md` §V4 (L233 on), review `pm-review-v4-1.md` (not re-read here; its rulings are carried in §V4.11). Run sheet `RUN-SHEET-VISIT-4.md`. Row answered: VO-J-083 (M4-out), `VERIFICATION-OPPORTUNITIES.md:136`.

**Headline.** Every gate passed, nothing hung, and no cell printed a non-result word. The builder defect of Visit 2 is gone: all 282 recorded condition words (M4-CTL 3 x 12, M4R 3 x 10, nine mode arms 27 x 8) equal the intended words and no `!` is printed (the Visit-2 build would have refused every pair). All nine mode arms read, and my re-derivation from the raw rows agrees with every printed reading and gate line, 28 of 28. The re-run answers VO-J-083 for pin P4 (and P5 as DP): while DIR is low, in the three ADC modes `%11000` / `%11001` / `%11010` (with `P_ADC_1X`), TT `%00` leaves the pad floating with the ADC input's load on it (pre-charged low it rose, pre-charged high it stayed high, both exactly as the normal-mode `P_ADC_1X` reference), and TT `%01` holds the pad low at both OUT levels; in the USB pair `%11011` both DM and DP float in all four D[15:14] settings at both TT and both OUT, so none of SD's IDLE pulls is seen in reset; in `%11101` and `%11111` TT `%00` floats and TT `%01` holds the pad low at both OUT levels (OUT does not drive the pad). Held items (h) and (i) of Visit 2 are answered here as the premise reading and the controls of the M4-out record. I propose four EF drafts, (a) to (d), and hold nothing; the caveats that bound each are in §2 and §4.

---

## 0. Binary, board and counts

| Item | Value |
|---|---|
| Binary the log downloaded | `test-evidence-trust-pm-smart-pin-modes.bin`, **21,678 bytes**, "Modified: 2026-11-13T19:52:40.688Z" (L14); checksum SUCCESS (L16), downloaded to RAM (L17). The log carries size and mtime, no hash. |
| Container file | `tests/test-evidence-trust-pm-smart-pin-modes.bin`, 21,678 bytes, mtime 2026-11-13 12:52:40.688108244 -0700 (= 19:52:40.688Z, the log's mtime to the millisecond), SHA-256 `3fc6edbeecfc6e222e4c5da4a50587d533963a75017fa9329b0b80cd8e16777c` (`sha256sum`). |
| Rebuild here | `pnut-ts -d` v1.55.12 (build date 11/12/2026) on a copy of the committed source in my scratch dir (`.../scratchpad/v4pm1/build/`): "Wrote … (21678 bytes)", SHA-256 `3fc6edbe…16777c`. |
| Identity verdict | log size = container size = rebuild size = expected 21,678; container hash = rebuild hash = expected `3fc6edbe…` (`pm-design.md` §V4); log mtime = container mtime. The downloaded image is tied to the hash by size and mtime only (the log has no hash). |
| Board and run | operator's statement: bare Rev C P2 Edge, 20 MHz crystal, 200 MHz (`_clkfreq`, `S:184`), no jumpers, nothing attached, RAM load, no power-cycle (`RUN-SHEET-VISIT-4.md:11-12`); load 1 of 4. The log header (L21) prints pins P3-P6, 200 MHz, NREP 3, 400 ms step limit, `pnut-ts -d v1.55.12`. |
| Carry-over | Not a concern for any reading. Cog 0 runs PINCLEAR on P3..P6 before and after every run (`S:445-449`, `S:514`, `S:529`), each worker WRPIN-0s P4, P5 and P6 at every cell start (`S:1413-1415`) and writes its own mode words and X after the pre-charge. The first families measured (PATH L26-29, CTL M4 Hi-Z cells L30-33, M4R plain Hi-Z cells L34-37) show plain pads route and retain as expected before any mode arm. |
| VIO | P0-P7 group as the Edge supplies it; not measured (matters for the ADC counts). |
| Self-checks | `pins_ok()` passed: a failure would print `RIG FAIL` and nothing would run (`S:310-312`); L26 on is the run. It includes `bldok` (the builder against `m4want`, `S:362`) and `pairfl` (`S:387`). |
| Lines | 94 log lines; 75 `Cog0` lines: INIT 2, title and `=== END ===` 2, PM 1, legend 4, RAW **36** (= 12 arms x 3 repeats: PATH 3, M4-CTL 3, M4R-PAD 3, nine mode arms 27), CTL 4, M4R loading 2, `M4` 22 (DOC 2, ADC read-state 3, ADC P4 3, USB 4 x 3 = 12, `%11101` 1, `%11111` 1), PINS 1, END_SESSION 1 (script `pm4_check.py`, which counts by first token). The design estimated "about 72 lines" (§V4.9); the shape matches. |
| Non-result words | `RIG FAIL` 0, `NO READING` 0, `NOT SEPARABLE` 0, `WITHHELD` 0, `HUNG` 0, `TRAP` 0, `OTHER` 0, `MIXED` 0, `DISAGREE` 0, `NOT EXERCISED` 0, `NOT OBSERVABLE` 0, line-end `~` 0 (script grep over the 75 Cog0 lines). Nothing to explain. |
| Timing | Title L20 at 10.029, first RAW L26 at 10.069, `END` L91 at 10.283. The 17 ms between the last legend line (L25, 10.052) and the first RAW line (L26, 10.069) is the 36 runs (§V4.9 predicted 20-30 ms); the rest is DEBUG printing. No `HUNG` line (each would add 0.4 s). |

Scripts (mine, scratch `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/v4pm1/`, run `python3 -I`): `pm4_check.py <log>` (line counts, non-result grep, every gate, every cell class, attribution, cross-checks). It reads only the `RAW` rows and `Cog0` line headings; it does not read the program's reading lines.

---

## 1. Summary

| Question (VO) | Cell | Printed | Status here |
|---|---|---|---|
| Gates | CTL PATH (L29), CTL M4 (L33), CTL M4R route (L37), CTL M4R ADC read state (L38) | PASS x 4 | all re-derived PASS |
| M4-out, VO-J-083 | M4R ADC loading OUT 0, OUT 1 (L39-40) | EXERCISED, LOAD SEEN (class U) x 2 | **agrees; the premise reading, folded in (a)** |
| | DOC `%11100`, `%11110` (L41-42) | L L / H H AS DOCUMENTED | **agrees; controls, EF-NNN(d)** |
| | `%11000` ADC read state (L46), P4 pad (L47) | C C C C; U U L L (TT00 = attributed to the ADC input, TT01 holds low) | **agrees; EF-NNN(a)** |
| | `%11001` (L51-52) | same | **agrees; (a)** |
| | `%11010` (L56-57) | same | **agrees; (a)** |
| | `%11011-hFS`, `-hLS`, `-dFS`, `-dLS`: DM, DP, IDLE (L61-63, 67-69, 73-75, 79-81) | F F F F on every pin; "FLOATS BOTH PINS" at both TT | **agrees; EF-NNN(b)** |
| | `%11101` (L85) | F F L L; TT00 floats, TT01 holds low regardless of OUT | **agrees; EF-NNN(c)** |
| | `%11111` (L89) | F F L L | **agrees; (c)** |

Held items of Visit 2: (h) answered (loading lines now read class U with the new gates; fold into (a)); (i) answered (DOC lines now carry the P5/P6 float controls; EF-NNN(d), a fold candidate).

---

## 2. Per-cell derivation (raw first)

Conventions. A RAW cell is `P3/P5/P6 $word`: highs of 1024 reads on P3 (P4's read state), P5, P6, then the recorded condition word. Intended word (`cdx`, `S:661`) = flags | TT << 3 | (OUT ? `$060`) | (pre-charge high ? `$780`), flags F_OUT 1, F_PRE 2, F_DRV 4. Mode-arm cell order: TT00 (OUT 0 pre high, OUT 0 pre low, OUT 1 pre high, OUT 1 pre low), then TT01 the same, intended words `$782 $000 $7E3 $061 $78A $008 $7EB $069`. I re-derived the intended words from the stated meaning of the bits, not from the program's text, and compared the 282 recorded words: all equal, 0 `!`. Class of a pre-high / pre-low pair of totals (`c4`, `S:706`): H 1024/1024, L 0/0, F 1024/0, U 1024/strictly inside, D strictly inside/0, X other; P if a cell word fails, N if the own-pre-charge float control fails.

### 2.1 Gates

- **CTL PATH** (L26-28): P4>P3 and P5>P6 read 1024 driven high and 0 driven low in every repeat. PASS (L29).
- **CTL M4** (L30-32). All 12 words equal their intents in 3 repeats (the `$065 $786 $782 $000` of cells 0-3; `$7EB $069 $78A $008` of the TT01 DOC cells 4-11). Cell 0 P3 1024, cell 1 P3 0; cells 2/3 P3 1024 / 0 (F); P5 and P6 read their own pre-charge in cells 0-3 (1024, 0, 1024, 0 on both). PASS (L33).
- **CTL M4R route** (L34-36). All 10 words equal their intents (`$065 $786 $782 $000`, twice; `$7E3 $061`). P6 reads its own pre-charge in all 10 cells x 3. Cells 0/1 and 4/5: P5 1024 / 0 (rep 1 cell 4 = 1024, cell 5 = 0). Pair (2,3) F on P5 with P6 own. P3 = P5 in cells 0-3 (1024, 0, 1024, 0). PASS (L37).
- **ADC read state** (cells 4/5 P3): 860/187, 864/194, 862/203: strictly inside, driven high above driven low, every repeat. PASS (L38).

### 2.2 M4R ADC loading (reading (h) of Visit 2)

| OUT | P3 cells (pre high / pre low), reps 1-3 | P5 cells | P6 | class |
|---|---|---|---|---|
| 0 (cells 6/7, words `$782`, `$000`) | 556/453, 582/444, 591/455 | 1024/530 in all three | own (1024 / 0) | U |
| 1 (cells 8/9, words `$7E3`, `$061`) | 607/466, 589/495, 581/465 | 1024/531 in all three | own | U |

All P3 totals are strictly inside 0..1024 (EXERCISED), the repeats agree, route and ADC read state passed → LOAD SEEN class U at both OUT levels (L39-40, rep 1 echoes 556/453, 1024/530 and 607/466, 1024/531: equal to my rows). Visit 2 printed class X for the same cells (P5 pre-low 528 / 529); the class letters U / D did not exist then. The total of 530 / 531 of 1024 is within 3 of Visit 2's 528 / 529 (a different build, `65e67b23`). **Limit of this log:** the program prints only totals (V4.5, "halves: totals only"), so this log does not show when in the window the pad crossed. I make no crossing-time statement from it (Visit 2's half counts, 16-17 of the first 512 reads and 512 of the second, are the only record for that; Visit 2's draft (h) was held).

### 2.3 DOC cells (reading (i) of Visit 2)

CTL M4 cells 4-7 (`%11100|P_OE`, OUT 1 then OUT 0, TT01): P3 0 in all four cells in all repeats; P5, P6 own pre-charge in every cell (1024 in the pre-high cells, 0 in the pre-low). Pair classes OUT 1 L, OUT 0 L. Cells 8-11 (`%11110|P_OE`): P3 1024 in all four cells in all repeats (including the pre-low cells 9 and 11), same float controls; OUT 1 H, OUT 0 H. Against SD:4660 ("held low") and SD:4714 ("held high"): AS DOCUMENTED, L41-42 print the same. Rider: held = drive or pull.

### 2.4 Mode arms `%11000`, `%11001`, `%11010` (pad on P5, P6 float control, P3 ADC read state)

Raw, P5 column per cell in the order above, all 3 repeats × 3 arms:

| | cells 0..7 (P5) | pair classes (pre-high, pre-low) |
|---|---|---|
| every ADC arm, every repeat | 1024, 530/531, 1024, 530/531, 0, 0, 0, 0 | TT00 OUT 0: 1024 / 530-531 = **U**; TT00 OUT 1: **U**; TT01 OUT 0: 0/0 = **L**; TT01 OUT 1: **L** |

P6 read its own pre-charge in every cell of every arm (script: 0 N). All condition words equal their intents (0 P).

- **P3, P4's read state = the ADC bits.** All 12 pairs in 9 arm-runs are C (both cells strictly inside 0..1024). TT00 cells: pre-high 563..605, pre-low 434..503; TT01 cells: 157..204. For comparison M4R (normal-mode `P_ADC_1X`): driven high 860-864, driven low 187-203. So the TT01 cells' ADC bits (~170-190) are as the normal-mode driven-low cell's (187-203), for the pre-high cell as well as the pre-low one; the TT00 cells (pre-high 563-605, pre-low 434-503) are as M4R's loading cells (pre-high 556-607, pre-low 444-495). This is a raw cross-check I computed; the program does not print or judge it, so I do not use it as a reading. ADC line: `C C C C` x 3 repeats, ADC gate passed → "THE ADC CONVERTS IN EVERY SETTING" for all three modes.
- **Attribution (V4.3 row 5).** U at OUT 0 and OUT 1, both at TT00; `lr[0]` = `lr[1]` = U (§2.2); P3 is C in both cells of those pairs; ADC line is a reading → class A at both OUTs: "THE FLOATING PAD MOVES AS M4R'S NORMAL-MODE ADC INPUT MOVED IT (attribution inferred; no hold claimed)". The U cells' counts equal M4R's (530 / 531) in all nine arm-runs: the equality is closer than the class equality the rule demands.
- **TT01:** L, L: "HOLDS LOW REGARDLESS OF OUT [held = drive, pull or ADC input load, strength not measured]". Contrast inside the same cell family: with TT00 and the ADC converting, the pre-high pad was **not** pulled down (1024 of 1024), so the ADC input load alone does not produce the TT01 low; the change comes with the TT setting. That contrast is my reading of the raw rows; the strength and whether it is a drive or a pull is unmeasured.

Printed lines (L46-47, L51-52, L56-57): ADC `C C C C`; P4 `U U L L`; the named TT00 / TT01 text equals my derivation.

### 2.5 `%11011` USB pair, four variants (DM = P4 read on P3; DP = P5 read on P6)

Words (V4.6): `$36` / `$76` on both pins, X `$CF5C` (host FS), `$81EB` (host LS), `$4F5C` (device FS), `$01EB` (device LS). Every cell of all four arms: P3 = 1024 in the pre-high cells, 0 in the pre-low; P6 the same; the P5 column is `-`. All words equal their intents (the pair has no float control, only premises; V4.10 risk 1). Pair classes: F F F F for DM and F F F F for DP in all four arms, all repeats. The IDLE comparison (e4/e5 of `S:1149-1150`: host DM L DP L; device FS DM F DP H; device LS DM H DP F): none matches (all F); both pins F → "FLOATS BOTH PINS" at TT01 and TT00 in all four variants. Printed L61-63, 67-69, 73-75, 79-81 equal this.

What F means here and does not: each pad kept its pre-charge level (1024 of 1024 high or 0) for the whole read window of about 62 µs after the WRPIN with DIR low, at both TT settings, with OUT 0 and 1 (OUT is overridden in this mode, SD:3843; the condition word's bits 5-6 confirm OUT was set per cell). No drive and no pull that moved either pad in that window was seen. The program prints "SD: host, DM and DP pulled low via 15k" and similar as SD's own text for the IDLE state after DIRH (SD:4583-4585), which is not the reset state; the run does not measure or disprove those resistors, and I do not carry any statement about them.

### 2.6 `%11101` and `%11111` (pad on P3; P5 and P6 plain Hi-Z float controls)

Rep 1-3 P3 per cell (identical in every repeat and in both modes): 1024, 0, 1024, 0 (TT00); 0, 0, 0, 0 (TT01). P5 and P6 own pre-charge in all 8 cells (no N). Pair classes: TT00 OUT 0 F, TT00 OUT 1 F, TT01 OUT 0 L, TT01 OUT 1 L → "TT=%00 FLOATS; TT=%01 HOLDS LOW REGARDLESS OF OUT [held = drive or pull, strength not measured]" (L85, L89). The "= AS THE TT RULE" name (F F / L H) is not earned: TT01 reads L at OUT 1 (cells 6 and 7: 0 and 0, words `$7EB` and `$069`, so OUT of P4 and P5 read back 1).

The pre-registered stated prediction (V4.5): "TT01 OUT 0 L in the ADC arms and in `%11101` / `%11111`; whether TT01 follows OUT is the open part." Answer: it does not, in any of the five modes read.

---

## 3. Non-results, unexplained items

- **No non-result word of any kind was printed** (§0). Nothing to diagnose.
- **The Visit-2 defect check.** The Visit-2 build would have recorded `$000` for cell 0 against `$782` and printed `!`. This log has 0 `!` over 282 words: the corrected builder (S490) produced the intended cells on silicon, read back, not only by `bldok`.
- **Not explained, recorded, not chased:**
  1. Why the USB pair floats at TT01 (output enabled "regardless of DIR", SD:3797) while `%11100` / `%11110` at TT01 drive in reset and the ADC modes, `%11101` and `%11111` hold low at TT01. The run shows the difference; I do not explain it (SD:3843 marks `%11011`, `%11100` and `%11110` as "OUT signal overridden", the ADC modes, `%11101` and `%11111` unmarked, which is a documented difference between the groups but not an explanation of these readings).
  2. The pre-low pad's total is 530 or 531 in every one of the 18 pre-low ADC-arm cells (530 in 14, 531 in 4) and in the 6 M4R loading cells (530 x3 at OUT 0, 531 x3 at OUT 1): unusually constant, and Visit 2's 528 / 529 differ by 2. Constant to ±1 within a build; not understood, and not needed for any reading.
  3. Nothing else in the rows is unexplained: no cell is outside its pre-registered readings.

---

## 4. Draft EF records

Placeholders EF-NNN(a)..(d); the ids are assigned later.

**Common applicability:**
- Rev C P2, one board, bare P2 Edge, nothing attached, no jumpers (operator's statement); 20 MHz crystal, 200 MHz; VIO of the P0-P7 group as the Edge supplies it, not measured.
- Pins P3-P6 only: P4 under test (P5 as DP in the USB pair); P3 observes P4's read state (`P_PLUS1_A`), P5 observes P4's pad (`P_LOGIC_B_FB`) in the ADC modes, P6 is a plain float control or observes P5's read state (`P_MINUS1_A`) in the USB pair.
- Every cell: P4, P5 and P6 pre-charged high or low in normal mode for 200 clocks, released (DIRL), OUT set, mode word written with DIR low (reset), WXPIN to P4, then P3, P5 and P6 read 1024 times each (12 clocks per triple), release to last read about 62 µs; a premise word read back on silicon per cell. Smart pins in reset only (DIR low); the state after DIRH is not tested.
- `pnut-ts -d` v1.55.12; `.bin` 21,678 bytes, SHA-256 `3fc6edbeecfc6e222e4c5da4a50587d533963a75017fa9329b0b80cd8e16777c`, built from commit `9825e495`; the log carries size and mtime, the hash is the container file's, equal to my rebuild.
- Loaded to RAM as load 1 of Visit 4 on 2026-11-13, no power-cycle; every cell writes its own configuration (§0).
- Log `debug_261113-154709`.

**Common support:** single-run, 3 repeats per arm, classes identical in all repeats; re-derived by a second reader: **pending** (this is the first reader).

### EF-NNN(a) · In the ADC smart modes `%11000`, `%11001` and `%11010` (word with `P_ADC_1X`), with DIR low, TT `%00` left P4's pad floating with the ADC input's load on it, and TT `%01` held it low at both OUT levels: at TT `%00` a pad pre-charged high read high in 1024 of 1024 reads and a pad pre-charged low read high in 530-531 of 1024, at OUT 0 and OUT 1, the same counts as normal-mode `P_ADC_1X` with DIR low; at TT `%01` both pre-charges read 0 of 1024 at both OUT levels, while the ADC read state (P3) showed the ADC converting in every cell — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (:492, :493); `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml`, `smart-pin-11001-adc-external-clock.yaml`, `smart-pin-11010-adc-scope-trigger.yaml`; VO-J-083 (M4-out)
*Kind:* characterization
*Relation to the documents:* silent. `silicon-doc-text.txt:3796-3797` gives TT x0 / x1 as output disabled / enabled "regardless of DIR", and the mode list (`:3806-3843`) marks `%11000`-`%11010` as not overridden; nothing states the pad's level in reset for the ADC modes. Search record: VO-J-083 (`:136`), "no reset line for `%11000`-`%11011`, `%11101`, `%11111`". Served :492-493 say "Not documented: the state during reset".
*Applicability:* common; P4 words `$0011_8030` (`%11000`, X `%000111`), `$0011_8032` (`%11001`, same X), `$0011_8034` (`%11010`, X `$C040`), each with `P_OE` (TT `%01`) or without (TT `%00`); P5 `P_LOGIC_B_FB` reading P4's pad; P6 plain Hi-Z own-pad control.
*Coverage:* three modes x TT `%00`/`%01` x OUT 0/1 x pre-charge high/low, 3 repeats; TT `%00` pairs read U at both OUTs in all 9 arm-runs, TT `%01` pairs read L. **not tested:** TT `%10` and `%11`; other ADC input modes (GIO, VIO, 3x..100x, FB modes) and no input mode; windows other than about 62 µs; IN or Z of the smart pin in reset; pins other than P4 (an odd pin was not measured); the state after DIRH; the strength of the TT `%01` low (drive, pull or load unmeasured); when within the window the pre-low pad crossed (this log prints totals only).
*Controls:* CTL PATH, CTL M4, M4R route and M4R ADC read state PASS (L29, L33, L37, L38); P6's own pad read its pre-charge in every cell; every cell's premise word read back equal to its intent (0 `!`). Plain Hi-Z P4 reads F on P5 (M4R cells 2/3, CTL M4 cells 2/3), so the rise is not the observer's. The same pad, normal mode (not a smart mode), `P_ADC_1X`, DIR low, OUT 0 and OUT 1: P3 ADC bits 444-607 of 1024, P5 1024 / 530 and 1024 / 531 in all repeats, premise EXERCISED (ADC converting), the reading (h) of Visit 2, folded here as the reference. P3 reads C (strictly inside 0..1024 in both cells of every pair) in all 12 pairs of the three modes: the ADC converts in every setting. TT `%00`'s pre-high pad stayed at 1024 with the ADC converting, so the ADC load alone does not pull a high pad down.
*Support:* common; the TT `%00` pre-low total is 530 or 531 in every repeat of every ADC arm and of M4R.
*Verdicts:* execution completed · observation: TT `%00` pad as normal-mode `P_ADC_1X` (class U at both OUTs, attribution inferred: the equality of class and count, not a measurement of the cause); TT `%01` held low regardless of OUT (class L both) · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-154709`, L26-57 (L39-40 for the reference).
*Result:* `M4R ADC loading, OUT 0: read state on P3 (repeat 1) 556/453, pad on P5 1024/530, premise EXERCISED (ADC converting) -> LOAD SEEN (class U)`; `M4 %11000 ADC (P4's read state on P3): codes C C C C -> THE ADC CONVERTS IN EVERY SETTING`; `M4 %11000 P4 (pad on P5): codes U U L L -> TT=%00 THE FLOATING PAD MOVES AS M4R'S NORMAL-MODE ADC INPUT MOVED IT (attribution inferred; no hold claimed); TT=%01 HOLDS LOW REGARDLESS OF OUT [held = drive, pull or ADC input load, strength not measured]`; the same lines for `%11001` and `%11010`; `RAW %11000 1 590/1024/1024 $782 466/530/0 $000 588/1024/1024 $7E3 468/531/0 $061 187/0/1024 $78A 176/0/0 $008 172/0/1024 $7EB 177/0/0 $069`.
*Served wording (§1.7.1):* at most "with DIR low, TT `%01` holds P4's pad low whatever OUT is; TT `%00` leaves it floating (the ADC's input load can still move a pad pre-charged low)"; never "drives", never a strength, the P4 pin only.

### EF-NNN(b) · In the USB pair `%11011` with DIR low, both pins floated: with WXPIN `$CF5C`, `$81EB`, `$4F5C` and `$01EB` (D[15:14] = host/device, full/low speed), TT `%00` and `%01`, OUT 0 and 1 and pad pre-charged high and low, DM (P4, read on P3) and DP (P5, read on P6) each read their pre-charge in 1024 of 1024 reads (high) or 0 (low) in all 32 cells per pin and every repeat — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (:494); `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml`; VO-J-083
*Kind:* characterization
*Relation to the documents:* silent for reset. `silicon-doc-text.txt:4579` says OUTs and drive modes are overridden and that `%0_11011_0` disables the output drive (a sniffer); `:4583` and `:4585` give the IDLE drive states (host: both pins pulled low via 15k; device: one pin pulled high via 1.5k, the other floated, DP at full speed, DM at low speed), which are the states after DIRH, not in reset. No text gives the pad's state with DIR low. The run's reading is therefore not "contrary to SD"; it does not test SD's resistors. Served :494 says "Not documented: the state during reset".
*Applicability:* common; P4 and P5 both `$36` (TT `%00`) or `$76` (TT `%01`), WXPIN to P4 only; P6 `P_MINUS1_A`.
*Coverage:* four WXPIN variants x TT `%00`/`%01` x OUT 0/1 x pre-charge high/low, 3 repeats. **not tested:** a single WRPIN covering both pins (EF-238 used it after DIRH), TT `%10`/`%11`, the same pair after DIRH, other pairs (an odd or even pin of another pair), windows other than about 62 µs; pad strength or resistance (a weak pull whose effect is slower than the window would not be seen).
*Controls:* CTL PATH P5>P6 and P4>P3 PASS (L29); every cell's premise word read back equal (0 `!`); DOC cells show P3 reads a smart M = 0 pin's pad as the documented hold (L41-42). The USB pair has no free pad for an in-cell float control (V4.10 risk 1): the P6-reads-DP route with P5 in `%11011` has no proof of its own beyond CTL PATH (plain P5) and the rows themselves, which follow the pre-charge in every cell.
*Support:* common.
*Verdicts:* execution completed · observation FLOATS BOTH PINS at both TT in all four variants · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-154709`, L58-81.
*Result:* `M4 %11011-hFS P4 (DM, pad on P3): codes F F F F -> TT=%00 FLOATS; TT=%01 FLOATS (OUT overridden, SD:3843: OUT names the cell)`; `… P5 (DP, pad on P6): codes F F F F …`; `M4 %11011-hFS against the IDLE state of SD:4581-4583 (SD: host, DM and DP pulled low via 15k): TT=%01 FLOATS BOTH PINS; TT=%00 FLOATS BOTH PINS`; likewise `-hLS`, `-dFS`, `-dLS`; `RAW %11011-hFS 1 1024/-/1024 $782 0/-/0 $000 1024/-/1024 $7E3 0/-/0 $061 1024/-/1024 $78A 0/-/0 $008 1024/-/1024 $7EB 0/-/0 $069`.
*Served wording:* "with DIR low the USB pins are not driven" is the strongest I would support, with the 62 µs window and the pair P4/P5 named; no statement on the resistors.

### EF-NNN(c) · In `%11101` (synchronous serial receive, WXPIN `%0_00111`) and `%11111` (asynchronous serial receive, WXPIN `(1736 << 16) | 7`) with DIR low, TT `%00` left P4's pad floating and TT `%01` held it low at both OUT levels: a pad pre-charged high read high in 1024 of 1024 reads and one pre-charged low read 0 at TT `%00`; both pre-charges read 0 at TT `%01`, with OUT 0 and OUT 1 — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (:496, :498); `architecture/smart-pins/smart-pin-11101-sync-serial-receive.yaml`, `smart-pin-11111-async-serial-receive.yaml`; VO-J-083
*Kind:* characterization
*Relation to the documents:* silent for reset (served :496, :498 "Not documented: the state during reset"; no reset line in `silicon-doc-text.txt:4663-4681`, `:4717-4725`). `:3796-3803` give TT x1 as output enabled and, for non-DAC smart modes, "0x = SMART/OUT drives output"; `:3843` does not mark these two modes as OUT overridden, so a reader may expect OUT to drive the pad at TT `%01`. The run shows OUT 1 reads low (the OUT bits read back 1, `$7EB`, `$069`): OUT did not drive the pad in reset. That is the code-relevant point.
*Applicability:* common; P4 `$3A` / `$7A` (`%11101`) and `$3E` / `$7E` (`%11111`) (TT `%00` / `%01`), P5 and P6 plain Hi-Z (word 0), pad read on P3.
*Coverage:* two modes x TT `%00`/`%01` x OUT 0/1 x pre-charge high/low, 3 repeats, identical. **not tested:** the state after DIRH, TT `%10`/`%11`, IN or Z of the pin in reset, other pins, windows other than about 62 µs, strength.
*Controls:* P5 and P6 (plain Hi-Z own pads) read their own pre-charge in all 8 cells x 3 repeats of both modes (no N); CTL M4 and the DOC cells (`%11100|P_OE` low, `%11110|P_OE` high, L41-42) show P3 reading a smart P4's held level correctly; premise words equal (0 `!`).
*Support:* common.
*Verdicts:* execution completed · observation TT `%00` FLOATS; TT `%01` HOLDS LOW REGARDLESS OF OUT, both modes · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-154709`, L82-89.
*Result:* `M4 %11101 P4 (pad on P3): codes F F L L -> TT=%00 FLOATS; TT=%01 HOLDS LOW REGARDLESS OF OUT [held = drive or pull, strength not measured]`; the same for `%11111`; `RAW %11101 1 1024/1024/1024 $782 0/0/0 $000 1024/1024/1024 $7E3 0/0/0 $061 0/1024/1024 $78A 0/0/0 $008 0/1024/1024 $7EB 0/0/0 $069`.

### EF-NNN(d) · While DIR is low, a pin in `%11100 | P_OE` (synchronous serial transmit, X `%0_00111`) held its pad low and a pin in `%11110 | P_OE` (asynchronous serial transmit, X `(1736 << 16) | 7`) held it high, at OUT 1 and OUT 0 and over a high and a low pre-charge, with plain-pad float controls on P5 and P6, as the Silicon Doc says (held = drive or pull; strength not measured) — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (:495, :497); `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml`; the `%11110` page's reset line
*Kind:* conformance
*Relation to the documents:* agrees with `silicon-doc-text.txt:4660` ("held low") and `:4714` ("held high").
*Applicability:* common; P4 words `$78` and `$7C`, TT `%01` only.
*Coverage:* TT `%01`; OUT 1 and 0; pre-charge high and low. **not tested:** TT `%00`, drive strength, IN during reset, the state after DIRH.
*Controls:* CTL M4 PASS (L33); P5 and P6 float controls in every cell; premise words equal.
*Support:* common; the Visit-2 reading (EF-NNN(i) of that visit, held) is a first observation with the same classes, on a build that wrote these cells from literals.
*Verdicts:* execution completed · observation `%11100`: OUT1 L OUT0 L; `%11110`: OUT1 H OUT0 H · conformance satisfies `:4660`, `:4714`.
*Status:* accepted (proposed)
*How proven:* the program above; log `debug_261113-154709`, L30-33, L41-42.
*Result:* `M4 DOC %11100|P_OE (SD:4660 held low): OUT1 L OUT0 L AS DOCUMENTED [held = drive or pull, strength not measured]`; `M4 DOC %11110|P_OE (SD:4714 held high): OUT1 H OUT0 H AS DOCUMENTED [...]`.
*Arbiter note:* the Visit-2 ruling (RESULTS.md) folds (i) under Controls because it changes no served line; I draft it standalone so that either choice is available. My recommendation is to fold it as the Controls of (c) and not to file it alone.

(h) of Visit 2 is folded in (a) as its reference. I recommend that choice; a standalone entry would restate (a)'s controls.

---

## 5. Finding candidates against served YAML (candidates only)

1. **`smart_pins.yaml:492-493`** ("%11000, %11001", "%11010": "Not documented: the state during reset") → EF-NNN(a): for P4 in these modes with `P_ADC_1X` in the word and DIR low, TT `%01` pad low, TT `%00` floating with an ADC load. Changes code: configuring such a pin on a live bus with `P_OE` pulls the pad low.
2. **`smart_pins.yaml:494`** (`%11011`): → EF-NNN(b): pads not driven with DIR low, in all four D[15:14] settings. The "SD: pulled low via 15k" etc. in the program's printed text is SD's IDLE statement and is not carried.
3. **`smart_pins.yaml:496`, `:498`**: → EF-NNN(c): TT `%00` floats, TT `%01` holds low whatever OUT is. **Code-relevant:** a reader of the TT table may take OUT to drive these modes at TT `%01`.
4. **`smart_pins.yaml:495`, `:497`**: stated already; EF-NNN(d) can be cited.
5. Every candidate names the pin tested (P4; P5 as DP) and the ~62 µs window, per the arbiter's ruling (V4, "served claims name the pin tested").

---

## 6. Agreement with prior EFs; supersession

| Entry | This run | Agreement |
|---|---|---|
| EF-071 (a DAC smart pin's read state through a relative A selector is the ADC's bits, not the pad) | P3 reads P4 in `P_ADC_1X` normal mode and in the three ADC smart modes as the ADC bits (strictly inside 0..1024, 860 / 187 driven high / low) | agrees (a second pin mode, the normal-mode route proven in run) |
| EF-229 … EF-235 (Visit 2) | not exercised (this build drops M3a, M3b, M5, M6, M9) | none |
| EF-238, EF-239, EF-240 (USB) | different questions (after DIRH) | no conflict |

Supersession: **none proposed.**

---

## 7. Not checked, deviations

- I ran no project gate. I compiled the committed source once with `pnut-ts -d` into my scratch dir (not over `tests/*.bin`).
- Hand-traced / script-checked: every gate, every cell class in all 36 runs, the attribution rule, the IDLE comparison (via the table in `S:1149-1150`), the ADC read-state codes, the cross-checks in §2.4. `pm4_check.py` is my own script and shares no code with the program.
- Not checked:
  - that the downloaded image is the container `.bin` beyond size and mtime (no hash in the log). The log's timestamps carry no time zone; the load at 15:47 can only follow the bin's mtime (19:52:40Z) if the operator's clock is at least 4 h 5 min behind UTC, which I cannot confirm from the files;
  - the operator's statements (Rev C, 20 MHz crystal, bare board, no jumpers, no power-cycle): from the dispatch and the run sheet;
  - VIO and the pad voltages (only logic classes are read); the strength or resistance of any hold; the position of the pre-low pad's crossing in the window (totals only);
  - `pm-review-v4-1.md` was not re-read; I relied on `pm-design.md` §V4.11's account of it;
  - the odd-pin question outside the USB pair (arbiter ruling: not added);
  - the second reader's re-derivation is pending.
- Deviations: none from the dispatch method. One minor: the program cites SD:4581-4583 for the D[15]/D[14] text; in `silicon-doc-text.txt` the text is at `:4583` (D[15]) and `:4585` (D[14]), and `:4579` for the overridden drive and the sniffer; the printed lines use "SD:4581-4583" verbatim, so the comparison text is correct, the citation range is two lines off. Not a reading.
- Nothing was edited outside this file and the scratch directory. No ledger, index, register, RESULTS.md, YAML, test source or binary was touched, and nothing was committed.
