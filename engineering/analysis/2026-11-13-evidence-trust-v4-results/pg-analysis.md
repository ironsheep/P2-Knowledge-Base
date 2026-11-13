# P-G USB pair, Visit 4 (loads 3 and 4): first-reader analysis (2026-11-13)

First reader. Method: AUTHORITATIVE-SOURCES §1.5.3. Every cell was derived from the raw `RAWP` / `RAWS` / `RAWD` rows against the readings pre-registered in `pg-design.md` §V4 (V4.2 to V4.6) and the source headers. Gates were judged first. Only after that did I open the programs' `CELL` / `VERDICT` / `CTL` lines and compare. §8 discloses the places where this order was not pure.

**Logs** (git-ignored; read with Read / `grep -a`):
- Load 3, bare board, routed monitors: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/logs/debug_261113-155646.log`, 180 lines, 15:56:46. Cited `B:L<n>`.
- Load 4, jumpers P0→P2 and P1→P3: `.../tests/logs/debug_261113-155815.log`, 199 lines, 15:58:15. Cited `J:L<n>`.

**Programs** (commit `9825e495`; both files unmodified in the working tree, `git status --short` on `tests/` empty for them):
- `.../tests/test-evidence-trust-pg-usb-status-start.spin2`, cited `SB:<n>`.
- `.../tests/test-evidence-trust-pg3-usb-d14.spin2`, cited `SJ:<n>`.

**Design and review:** `engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pg-design.md` §V4 (cited V4.n), `pg-review-v4-1.md`. Run sheet: `campaigns/2026-11-evidence-trust/RUN-SHEET-VISIT-4.md`.

**Questions** (V4.1, run sheet): (1) the USB pair's bit time with WXPIN D[14] changed alone, read by two observers; (2) whether the upper pin's IN rises after the first J written after DIRH, with a SOP-first start beside it.

**Prior entries compared:** EF-102 (`P2-EMPIRICAL-FINDINGS.md:1845`), EF-236 to EF-240 (`:3755` to `:3946`), EF-020 (`:340`). Visit-2/3 analysis `engineering/analysis/2026-11-13-evidence-trust-v2-results/pg-analysis.md` (format followed).

**Scripts** (mine, in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/v4pg1/`, each run with `python3 -I`):
- `lib.py`: `load()` reads only lines whose second token is `RAWP`, `RAWS` or `RAWD`; plus the pre-registered measures (BIT TIME class rule, `sopspan`, `d10`, `nbits`).
- `derive_bare.py <load-3 log>`: gates, A, CTL DP IN RISE SEEN, B, B TIMING, FIRST J, HWP decode, SOPF, G5, BIT TIME, RATE, OWN RECEIVER.
- `derive_jump.py <load-4 log>`: CONT, PAD, RATE, SNIFF (K/SE0/J points, PLACE, decode), BIT TIME, RATE, OWN RECEIVER, RECEIVE, SNIFFER DECODE.
- `sopf_pattern.py`, `prem.py`, `trace.py`: the 15-run pad pattern on the SOPF runs; ORDER/CAD/tries ranges; hand-trace numbers.

---

## 0. Binary, board and counts

I rebuilt each `.bin` from the committed source with `pnut-ts -d` (v1.55.12) in `scratchpad/v4pg1/b1/` and `b2/`, and compared it with the container `.bin` and the log's DOWNLOAD line.

| Item | Load 3 (bare, routed monitors) | Load 4 (jumpers P0→P2, P1→P3) |
|---|---|---|
| Downloaded | `test-evidence-trust-pg-usb-status-start.bin`, **30,978 bytes**, Modified 2026-11-13T19:52:41.448Z (B:L14); checksum SUCCESS (B:L16) | `test-evidence-trust-pg3-usb-d14.bin`, **25,822 bytes**, Modified 2026-11-13T19:52:41.770Z (J:L14); checksum SUCCESS (J:L16) |
| Rebuild here | 30,978 bytes, SHA-256 `1fd8b16902b3784a1c60f47001aa8aacc33da0ae43eed638d2ae5ee62a4dc781` | 25,822 bytes, SHA-256 `ff9e31131f292d654d74e735c0335661e8b66e4cc848daca61ea9893f6047511` |
| Container `.bin` next to the source | same SHA-256 (`sha256sum`); mtime `stat` = 2026-11-13 19:52:41.448048266 UTC | same SHA-256; mtime 19:52:41.770020988 UTC |
| Expected (V4 header table, run sheet) | 30,978; `1fd8b169…` | 25,822; `ff9e3113…` |
| Tie of the downloaded image | size **and** mtime equal the container file and the rebuild's size and hash. The log carries no hash. | the same |
| Board, clock, wiring | Rev C P2 Edge, 20 MHz crystal, 200 MHz (`_clkfreq`, SB:344), RAM load, no power-cycle (operator). **Bare, nothing attached** (operator; MON cannot tell a fitted jumper apart, because P2/P3 are read by routing: SB:67-74). | same board, 1 min 29 s later, **jumpers P0→P2 and P1→P3** (operator; proved by CONT, below) |
| Run time | 15:56:47.289 to 15:56:48.042, 0.75 s (B:L20, L177) | 15:58:16.025 to 15:58:16.836, 0.81 s (J:L20, L196) |
| End | `=== END ===` B:L177, `<END_SESSION>` B:L178 | `=== END ===` J:L196, `<END_SESSION>` J:L197 |
| Runs (`RAWP`) | **33** = MON 3 + HWP 6 + SOPF 6 + G5 12 + G5R 6, as designed (V4.1) | **45** = CONT 3 + PAD 12 + SNIFF 24 + RATE 6 |
| Other raw rows | RAWS 30, RAWD 30 (MON has neither) | RAWS 42, RAWD 42 (CONT has neither) |
| Cell / verdict lines | CELL 18, VERDICT 14, control lines 5 (`CTL MON`, `FS CTL HWP`, `LS CTL HWP`, `CTL DP IN RISE SEEN`, `G5 CTL IDLE CHANGE`) | CELL 14, VERDICT 11, control / gate lines 3 (`CTL CONT`, `GATE PADKNOWN`, `GATE SNIFFOK`) |
| Run status | `st=OK prm=0` in 30 of 30 non-MON runs | `st=OK prm=0 abort=0` in 42 of 42 non-CONT runs |
| ORDER / CAD (`prem.py`) | `ord` = LEAD exactly (300 / 1600) in 30 of 30; `cadm` − 512·cadence = 8..10 | `ord` = LEAD in 42 of 42; `cadm` − 512·cadence = 12..14 (inside +0..24) |
| SYNC | `tries=1 sfail=0` in 30 of 30 | `tries=1 sfail=0` in 40 of 42; **`tries=2 sfail=0`** in RATE W2 r2 and r3 (J:L157, L160), explained in §2.9 |
| `glt` (merged switching-glitch samples) | 0 except **G5R W1 @491: 1 in 3 of 3** (B:L115, L118, L121) | 0 except **RATE W1 @491: 1 in 3 of 3** (J:L145, L148, L151) |
| `RIG FAIL` text | **legend only**: B:L26 (CTL DP IN RISE SEEN line) and B:L39 (the non-results line) | **legend only**: J:L32 (the non-results line) |

**Non-result words, counted over the whole log** (`grep -ao`, legend block = B:L1-L39 / J:L1-L32, rest = after it):

| Word | Load 3 legend | Load 3 rest | Load 4 legend | Load 4 rest | Explanation |
|---|---|---|---|---|---|
| `RIG FAIL` | 2 (L26, L39) | 0 | 1 (L32) | 0 | Pre-registration legend. I read each line: B:L26 "FAIL -> STAYS LOW, B, SOPF DOES NOT RISE, the rule print RIG FAIL (not HIGH FROM DIRH)"; B:L39 and J:L32 "non-results: RIG FAIL, NO READING, HUNG, NO VERDICT; anything outside prints OTHER with raw values". No result line carries the word. |
| `NO READING` | 6 | **2** | 4 | **2** | Legend, plus the two **rate-cell** words in `VERDICT G5-V2 RATE` (B:L172, W1 and W2) and `VERDICT G5 RATE` (J:L178). Expected by the run sheet; each is followed by a decision (§2.10). |
| `NOT DECODED` | 1 (L31) | **2** | 0 | **4** | Load 3: SOPF FS and LS own receiver (B:L159, L160), a pre-registered reading (§2.7). Load 4: the four mismatched-D[14] sniffer cells (J:L181, L182, L185, L186), the pre-registered per-cell reading (§2.12). |
| `HUNG`, `NO VERDICT`, `NOT SEPARABLE`, `VARIES`, `MIXED`, `OTHER`, `CONFLICT`, `DISAGREE`, `FAIL` (other than RIG FAIL), `NOT OUTPUT`, `DOES NOT RISE`, `LATER`, `NOT APPLICABLE` | 1, 1, 1, 1, 0, 11, 1, 2, 2 (`FAIL ->`, `SYNC FAIL`), 2, 3, 3, 1 | **0** | 1, 1, 1, 1, 0, 7, 1, 1, 0, 0, 0, 0, 0 | **0** | All in the legend (alternatives listed). None in a result line. `ABORT`, `TRAP`, `NOCOG`, `ORDER`, `CAD`: 0 in both logs. |

No `RIG FAIL`, `HUNG`, `NOT SEPARABLE`, `OTHER`, `MIXED`, `NO VERDICT` or `DISAGREE` occurs outside the legend. The only non-result lines are the two rate-cell `NO READING`s per log (expected) and the six `NOT DECODED` cells (readings).

**Gates and premises, re-derived from the raw rows:**

| Gate | Raw | Result |
|---|---|---|
| Load 4 CONT (jumper check, SJ:108-111, run first) | J:L33-35: `%0000 %0101 %1010 %1111 %1010 %0101 %1111 %0000` in r1-r3. For each pattern p of %00 %01 %10 %11 %10 %01 %11 %00, INA[3:2] = INA[1:0] = p. A crossed pair would read `%0110` / `%1001` at the %01 / %10 patterns. | **PASS** (J:L36). Re-derived: PASS. |
| Load 3 MON | B:L40-42: the same eight reads in r1-r3. | PASS (B:L134). Re-derived: PASS. |
| HWP decode, per speed (CTL HWP) | From the status trace by the design's rule (SOP-in rising opens, each toggle change is a byte, first EOP-in closes): FS bytes `$A5 $5A $3C $C3`, 3 of 3 (SOP-in at sample 79-80, EOP-in at 171); LS the same, 3 of 3 (SOP-in 107-108, EOP-in 277). | PASS both (B:L136, L139). Re-derived: PASS. |
| HWP PRE / JC | Sample 0 pad %10 (FS), %01 (LS), status bits 4 and 5 clear, all 6 runs; one J code per speed. | held 6 of 6. |
| G5 CTL IDLE CHANGE | W0 and W3: A pad %00 (AIN `%0001`), B pad %10 / %01 (BIN `%1011` / `%0111`), 6 of 6. | PASS (B:L168). |
| Load 4 PADKNOWN | W0 and W3: STRUCT 1, 3 of 3 each. | PASS (J:L168). |
| Load 4 SNIFFOK | Every SNIFF cell reads SE0 %100 with complementary J/K; some cell decodes `$A5 $5A` in all 3 repeats (W0 s14=1, W1 s14=0, W2 s14=1, W3 s14=0). | PASS (J:L188). |
| PLACE (SNIFF) | The driver's own [2:0] at the three read points is (%010 %100 %001): 24 of 24. | held 24 of 24. |
| CTL DP IN RISE SEEN | Counted per term over the 30 non-MON runs: term 1 (A-window rise with AIN low) 0; term 2 (B-window rise, ARISE 0, AIN low) **24** (the 6 B cells plus 6 rate-cell runs); term 3 (SYNC release with BIN low) **6** (the SOPF runs). | PASS (B:L150). Re-derived: PASS, through terms 2 and 3. |
| Not re-derivable | SOPF PRE0's DP-IN-low bit at sample 0 (bit 17 of the sample) is not in the raw rows, because `RAWS` prints status[15:0] only. The pad-code part (sample 0 = %00, status `$000C`) is re-derived. The DP-IN part rests on the program's own `prm=0`. | disclosed in §8 |

---

## 1. Summary

| Question | Reading | Re-derived | Status here |
|---|---|---|---|
| **A**: DP IN after DIRH, nothing written (8 USB cells, 24 runs) | **STAYS LOW**: AIN bit 1 = 0 at record A (20,000 clocks after DIRH) in 24 of 24, ARISE = 0 (no rise in the next 4,000 clocks) in 24 of 24; SOPF: also BRISE = 0 and BIN bit 1 = 0 (8,000 clocks) (B:L151) | equal | **accepted** (draft (a)) |
| **B**: DP IN after the first J written after DIRH (6 cells, 18 runs) | **RISES**, and still high at record B (4,064 clocks later) in 18 of 18 (B:L152) | equal | accepted (a) |
| **B TIMING** | **WITHIN 4 BITS OF THE WRITE**: baud 3932 12..18 clocks (0.7 to 1.1 bit), baud 491 22..106 clocks (0.2 to 0.8 bit) (B:L153) | equal | accepted (a) |
| **FIRST J ON THE PADS** | **OUTPUT**: A pads %00, B pads = the driven J, 18 of 18 (B:L154) | equal | accepted (a) |
| **DP IN RULE** | **RAISED BY THE FIRST TAKE**, with the tested-window wording (B:L155) | equal | accepted (a) |
| **SOPF** rise, per speed | **WITHIN 4 BITS** of the SOP: FS 14..17 clocks, LS 105..125 clocks (B:L159, L160) | equal | accepted (draft (b)); FS values sit near the instruction floor (§2.7) |
| **SOPF** pads | **OUTPUT**: IDLE, then the full 15-run SOP + `$A5 $5A` pattern, then the automatic EOP, 6 of 6 | equal, and wider than the program's check | accepted (b) |
| **SOPF** own receiver | **NOT DECODED**: 0 bytes, no SOP-in in any of 512 samples, 6 of 6 | equal | accepted narrowly (draft (c)); least robust item (§6) |
| **G5 BIT TIME**, routed monitors (load 3) | W0 165..167/166, W1 165..167/166, W2 1332..1343/1334, W3 1332..1343/1334: **BAUD FIELD** ×4 (B:L171) | equal | accepted (draft (d)) |
| **G5 BIT TIME**, jumpers (load 4) | W0 165..167/166, W1 165..167/166, W2 1332..1332/1334, W3 1332..1343/1334: **BAUD FIELD** ×4 (J:L171) | equal | accepted (d); **two observers AGREE** (§4) |
| **G5 RATE**, W1 and W2 (both loads) | rate cell NO READING (expected); own-cadence BAUD FIELD → **THE BAUD FIELD SETS THE RATE** (B:L172, J:L178) | equal | accepted (d), as the decision line only |
| G5 TRANSMIT 3932 / 491 | **EXCHANGED** in both loads (B:L169-170, J:L169-170) | equal | repeat of EF-239 |
| G5 IDLE, KNOWN WORDS | IDLE %00 for every word; SD:4585 AGREE, both loads | equal | repeat of EF-239 |
| **G5 OWN RECEIVER** | **FOLLOWS ITS OWN D14** in both loads (B:L175, J:L174) | equal | accepted (draft (e)); repeat, not a second observer |
| G5 RECEIVE (load 4) | sniffer D14 = 1 calls %10 J, D14 = 0 calls %01 J: **FOLLOWS D14** (J:L193) | equal | repeat of EF-240 |
| **G5 SNIFFER DECODE** (load 4) | **ONLY WITH THE DRIVER'S D14**: matched cell DECODED, other NOT, 4 of 4 words (J:L194) | equal | accepted (draft (f)); one observer |

**Every printed verdict equals my derivation.** No `VERDICT` line disagrees with the raw rows. No reading is outside the pre-registered set. No item is held on a derivation disagreement; the held and unexplained items are in §6.

---

## 2. Per-cell derivation

### 2.1 Gates

See §0. MON, CONT, CTL HWP (both speeds), PRE/JC, IDLE CHANGE, PADKNOWN, SNIFFOK and PLACE all pass on my derivation. Every non-MON, non-CONT run has status OK and no premise bit.

### 2.2 A: DP IN after DIRH with nothing written (B:L141-L151)

**Hand trace, FS HWP r1** (B:L43, L45): `A=$000C/%0001`. INA[3:0] = `%0001`, so bit 1 (P1's IN) is 0; bits 3:2 (pads) = %00, host IDLE. RAWD fields (7..) `0 18 1 11 25 1 …`: ARISE 0 (no rise in the A window), BRISE 18, AIN 1, BIN 11 (`%1011`), SREL 25, SOK 1.

**Script over all 8 USB cells** (`derive_bare.py`):

| Cell | AIN (3 runs) | ARISE | BRISE | BIN | A class |
|---|---|---|---|---|---|
| FS HWP | 1 1 1 | 0 0 0 | 18 16 15 | 11 11 11 | LOW ×3 |
| LS HWP | 1 1 1 | 0 0 0 | 106 96 86 | 7 7 7 | LOW ×3 |
| FS SOPF | 1 1 1 | 0 0 0 | 0 0 0 | 1 1 1 | LOW ×3 |
| LS SOPF | 1 1 1 | 0 0 0 | 0 0 0 | 1 1 1 | LOW ×3 |
| G5 W0 | 1 1 1 | 0 0 0 | 18 16 15 | 11 11 11 | LOW ×3 |
| G5 W1 | 1 1 1 | 0 0 0 | 13 12 12 | 7 7 7 | LOW ×3 |
| G5 W2 | 1 1 1 | 0 0 0 | 72 62 52 | 11 11 11 | LOW ×3 |
| G5 W3 | 1 1 1 | 0 0 0 | 42 32 22 | 7 7 7 | LOW ×3 |

All 8 cells LOW, and the CTL DP IN RISE SEEN passes (§0), so **STAYS LOW**: record A DP IN low 20,000 clocks after DIRH and no rise in the following 4,000 clocks; in SOPF also nothing in the B window (nothing written) and record B low: 8,000 clocks. Printed B:L151: `-> STAYS LOW`. Equal.

The G5R rate cells (not part of A by the design) read the same: AIN 1, ARISE 0, ×6.

### 2.3 B, B TIMING, FIRST J (B:L152-L154)

**Per run** (6 cells × 3 repeats): event = BRISE ≠ 0; level = BIN bit 1. Every run has both (BIN `%1011` or `%0111`: bit 1 set): MD_BR = 1 in 18 of 18.

**B TIMING.** d10 = clocks × baud × 10 / 65,536, TAKE when ≤ 40.
- Baud 3932 (FS HWP 18 16 15; G5 W0 18 16 15; G5 W1 13 12 12): d10 = 10 9 8, 10 9 8, 7 7 7.
- Baud 491 (LS HWP 106 96 86; G5 W2 72 62 52; G5 W3 42 32 22): d10 = 7 7 6, 5 4 3, 3 2 1.
- All 18 TAKE. Printed range "baud 3932 12..18, baud 491 22..106" equals my min..max.
- Rate cells, extra and not judged: G5R W1 BRISE 18 12 19 (TAKE), G5R W2 92 91 92 (TAKE).

**FIRST J.** Per run (A pad, B pad, sample-0 code) = (%00, %10, %10) for FS HWP, G5 W0, G5 W2; (%00, %01, %01) for LS HWP, G5 W1, G5 W3. All 18 runs: A pads %00 and B pads = the driven J: **OUTPUT**.

**Observation, not a reading:** the LS rises fall by exactly 10 clocks per consecutive run (HWP LS 106, 96, 86; W2 72, 62, 52; W3 42, 32, 22) and sweep up to 106 of a 133.5-clock bit. A fixed latency would not sweep. This fits a rise at a bit boundary after the write (HM:1501), but the pre-registered reading is only the class. The FS values (12..18) lie at or just above the listing's estimated floor (about 12 clocks plus 0..1 bit, V4.3), so FS alone cannot separate a boundary-timed rise from a fixed latency. The record-B level (high 4,064 clocks later, in every run) is independent of that.

### 2.4 DP IN RULE (B:L155)

A = STAYS LOW (§2.2), B = RISES (§2.3), B TIMING = WITHIN 4 BITS, `la0` ≠ 2, `ok` TRUE → **RAISED BY THE FIRST TAKE**. The line carries the tested-window wording: "with nothing written it did not rise in the 24,000 clocks after DIRH tested (SOPF 28,000)". Equal.

### 2.5 Pad code at a driven J, TRANSMIT, IDLE, KNOWN WORDS

Both loads, from the pad-code runs (§4 shows the rows): c0 W0 %10, W1 %01, W2 %10, W3 %01, in all 3 repeats of each word in both loads. STRUCT (J, K = c0 xor 3, SE0 %00, J) = 1 in 24 of 24 G5/PAD runs. TRANSMIT at 3932: c0(D14=1) %10, c0(D14=0) %01 → EXCHANGED; at 491: the same. IDLE (pad code at sample 511 after the automatic EOP): %00 for every word, both loads. KNOWN WORDS: c0(W0) %10, c0(W3) %01 → SD:4585 AGREE. HWP: FS J %10, LS J %01 → AGREE (B:L137, L140). All equal the printed lines (B:L169-170, L173-174; J:L169-170, L172-173).

### 2.6 The SYNC release premise (a control input, not a reading)

The feeder's SYNC (SB:127-133) rests on an unmeasured premise: a "rises" event configured while the DP IN is already high registers no rise. Where it matters:
- HWP and G5: IN is already high at the SYNC (record B high), and v0 is J or the SOP behind a J, so an early release is harmless (G5) or caught by CTL HWP (HWP). CTL DP IN RISE SEEN does not count those releases (term 3 needs BIN low): the control therefore rests on term 2 (the B-window rises, 24 runs) and term 3 (the 6 SOPF SYNC releases).
- SOPF: IN is low at the SYNC (SOPW, records A and B low; PRE0 for sample 0), so the premise does not arise.
- No reading uses the release clocks. They are printed raw (`RAWD` field 11 / `F_SREL`) and appear in §2.7 only as the SOPF rise measure, where the premise does not arise.

### 2.7 SOPF: a SOP written first after DIRH from host IDLE (B:L156-L160)

**Hand trace, FS SOPF r1** (B:L61-63):
- Pads `0:54 1:3 2:3 1:2 2:3 1:3 2:3 1:8 2:6 1:2 2:6 1:5 2:6 1:8 2:6 1:3 0:5 2:5 0:381`. jref FS = %10, so K = %01.
- Runs 1..7 alternate K J K J K J K with 3 3 2 3 3 3 8 samples = 18 18 12 18 18 18 48 clocks; nbits = (clk·3932 + 32768)/65536 = 1 1 1 1 1 1 and 3 (≥ 2). → **OUTPUT**.
- My wider check (`sopf_pattern.py`): all 15 runs after IDLE (run 1 to 15) divided by the span to run 16 (the SE0) give shares **1 1 1 1 1 1 3 2 1 2 2 2 3 2 1**, the pattern of SOP + `$A5 $5A`, in 6 of 6 runs. The following SE0 is 5 or 6 samples (30 or 36 clocks) at FS and 10 or 11 samples (260 or 286 clocks) at LS, then J, then IDLE.
- SREL 17 (RAWD field 11), SOK 1: d10 = 17 × 39,320 / 65,536 = 10 → TAKE.
- RAWS `0:$000C 56:$0002 58:$0001 …` (B:L62): status [2:0] follow the line (K, J, K, …, SE0 at 123, `$000C` at 153). Bits [7:4] are clear in every sample. Decode by the design's rule: SOP-in never rises, so 0 bytes. → NOT DECODED.

**All six runs:**

| Cell | Pads | Release clocks (d10) | Rise class | Own-receiver bytes | Any status bit 4/5/6/7 set |
|---|---|---|---|---|---|
| FS SOPF r1 r2 r3 | OUTPUT ×3, 15-run pattern ×3 | 17 (10), 15 (8), 14 (8) | TAKE ×3 | 0 ×3 | no ×3 |
| LS SOPF r1 r2 r3 | OUTPUT ×3, pattern ×3 | 125 (9), 115 (8), 105 (7) | TAKE ×3 | 0 ×3 | no ×3 |

SOPW (ARISE, BRISE, AIN bit 1, BIN bit 1 all zero): held 6 of 6. Sample 0: pad %00, status `$000C`, 6 of 6 (PB_PRE0's pad part). PB_JC: jref known from HWP.

**Readings (all equal the printed lines B:L159, L160):**
- DP IN after the SOP: WITHIN 4 BITS (both speeds).
- Pads: OUTPUT.
- Own receiver: NOT DECODED. The control that the receiver works is CTL HWP (6 of 6 packets decoded in the same load, which started with a J).

**What the SOPF reading does and does not separate.** SOPF differs from HWP in two ways at once: no J before the SOP, and the line at host IDLE (status `$000C` at sample 0) instead of a driven J (`$0009`). A non-decode cannot say which. This is pre-registered (B:L32). EF-102's note records the same: a packet from the host IDLE line did not arrive (`P2-EMPIRICAL-FINDINGS.md:1873-1875`).

**Release clocks, the floor and the sweep.** The SYNC release is the DP IN rise event, configured while IN was low (record B low; the program's PRE0 for sample 0; §2.6). At LS the releases (125, 115, 105) fall by 10 per run and lie far above the 14-clock floor, so the release waited for a real take. At FS (17, 15, 14) they sit at the floor, so FS alone cannot be told from an early release. For the FS claim I rely on the low-IN premise (SOPW, and PRE0 as the program reports it) and on the LS sweep showing the mechanism; the raw rows alone do not prove the FS rise was a take.

### 2.8 G5 hand traces (both loads)

**Load 3, G5 W0 r1** (B:L79-81):
- c0 = %10 (run 0). Runs 1-3: %01 (= c0 xor 3), %00, %10: STRUCT 1.
- Pad runs `2:92 1:33 0:33 2:34 1:2 2:3 …`: rs[4] = 192, rs[19] = 258. bnd(4) = 2·192 − 1 = 383, bnd(19) = 515, span s = 132 half-samples.
- Shares (each run's half-samples × 48 + s) / (2s): 1 1 1 1 1 1 3 2 1 2 2 2 3 2 1. SOPS pattern found.
- bt10 = 132 × 6 × 10 / 48 = **165**. Class: |165 − 166| × 100 = 100 ≤ 166 × 3 = 498 → BF.
- IDLE: last run `0:243` after an SE0 run (run 19) → %00.
- selfK index = rs[1] + rl[1]·5/6 = 92 + 27 = 119: status `113:$000A` → [2:0] = %010. selfJ index = rs[3] + rl[3]·5/6 = 158 + 28 = 186: status `180:$0009` → %001 (B:L80).

**Load 3, G5 W2 r2** (B:L100-102): rs[4] = 314, rs[19] = 438, bnd 627 and 875, s = 248, bt10 = 248 × 26 × 10 / 48 = **1343**. Class: |1343 − 1334| × 100 = 900 ≤ 1334 × 3 = 4002 → BF.

**Load 4, PAD W3 r1** (J:L64-66): rs[4] = 318, rs[19] = 442, s = 248, bt10 **1343** (the other observer's one-sample-longer repeat, on a different run of the same word).

**Load 4, SNIFF W0 s14=1 r1** (J:L73-75):
- spb10 = 655360 / 3932 / 10 = 16.
- Sniffer bit 2 set from sample 76 to 95 (`76:$04_0004` … `96:$01_0001`): k1 = 76, k2 = 96, 20 samples ≥ 12.8.
- m1 = 76 − 3·16/10 = 72: `68:$0A_000A` → sniffer [2:0] = %010 (K), driver %010.
- m2 = 86: `76:$04_0004` → %100 / %100.
- m3 = 96 + 9·16/10 = 110: `108:$09_0009` → %001 (J), driver %001. PLACE holds.
- Decode: sniffer SOP-in at 128 (`128:$12_0012`), bytes `$A5` (`141:$92_A592`) and `$5A` (`155:$12_5A12`), EOP-in at 156 (`156:$24_5A24`): 2 bytes → DECODED.
- With c0(W0) = %10: SK %010 / SJ %001 → the sniffer calls c0 = %10 J.

### 2.9 BIT TIME (V4.5 rule), both loads

Rule: a repeat is BF when |x − xp| × 100 ≤ xp × 3, with xp = 655360 / baud = 166 at 3932 and 1334 at 491 (integer division, as the rule states). The word reads when all 3 repeats read with one class.

| Word | Load 3 (routed): tenths (spans) | Load 3 reading | Load 4 (jumpers): tenths (spans) | Load 4 reading |
|---|---|---|---|---|
| W0 `$CF5C` D14 1, 3932 | 165 167 167 (132 134 134) | BF ×3 → **BAUD FIELD** | 165 167 167 (132 134 134) | BF ×3 → **BAUD FIELD** |
| W1 `$8F5C` D14 0, 3932 | 165 165 167 (132 132 134) | BF ×3 → BAUD FIELD | 165 167 167 (132 134 134) | BF ×3 → BAUD FIELD |
| W2 `$C1EB` D14 1, 491 | 1332 1343 1332 (246 248 246) | BF ×3 → BAUD FIELD | 1332 1332 1332 (246 ×3) | BF ×3 → BAUD FIELD |
| W3 `$81EB` D14 0, 491 | 1332 1343 1332 (246 248 246) | BF ×3 → BAUD FIELD | 1343 1343 1332 (248 248 246) | BF ×3 → BAUD FIELD |

- Worst deviation from the nominal bit time (166.67 at 3932, 1334.75 at 491): −1.0 % (165) and +0.6 % (1343). The pre-registered band is 3 %.
- One half-sample is 3 clocks at cadence 6 and 13 at cadence 26. Against a 400-clock and a 3,204-clock span that is ±0.75 % and ±0.4 %. The spread between repeats is that quantisation.
- All 24 runs are in the BF class, so no MOVED cell, no VARIES, no sopf, no strf. Visit 3's held cell is not held now: the same class rule reads all eight word-observer cells.
- Hand trace of the three V4.5 corner cases is the design's (V4.5); the real data never reaches MOVED or VARIES.

**Printed lines equal:** B:L171 and J:L171, including `165..167/166`, `1332..1343/1334` and `1332..1332/1334`.

### 2.10 RATE (rate cells and decision)

Rate cells: W1 (D14 = 0, baud field 3932) sampled at the 491 cadence, LEAD and window; W2 (D14 = 1, baud 491) sampled at the 3932 cadence.

**Load 3, G5R W1 @491** (B:L115-123): STRUCT 1 ×3 (runs `1:72 2:7 0:8 1:9 …`: J, K, SE0, J). The written K hold is 7-8 samples = 182-208 clocks, i.e. about 11 to 12.5 bits of 16.7 clocks (printed raw, not a reading). The SOP pattern is not found (13 to 17 pad runs, fewer than the 20 the pattern needs; `glt` = 1): sopf 1 ×3, no bit time. Reading: NO READING.

**Load 3, G5R W2 @3932** (B:L124-132): runs `2:364 1:148` (two runs only): STRUCT 0 ×3. The stream outlasts the 3,072-clock window: the K starts at sample 364 = 2,184 clocks. No bit time. Reading: NO READING.

**Load 4, RATE W1 @491** (J:L145-153): STRUCT 1 ×3, sopf 1 ×3 (13 to 17 pad runs), `glt` 1. **RATE W2 @3932** (J:L154-162): runs `2:345 1:167`, `2:362 1:150` ×2: STRUCT 0 ×3. The same as load 3.

**Decision rule (`lrate`, V4.5), my derivation:**
- Rate cell = NO READING in both words, both loads, so neither "rate cell BF" branch applies.
- Own-cadence cell = BF (§2.9: W1 BAUD FIELD, W2 BAUD FIELD) in both loads.
- → **THE BAUD FIELD SETS THE RATE** for W1 and W2 in both loads. The decision rests on the own-cadence BF, as the headers say; the rate-cell NO READING proves nothing by itself.

**What the reachability gives.** In the D[14]-sets-the-rate world, the W1 rate cell would see a 133.5-clock bit and read AT THE OTHER BAUD'S BIT TIME, and the own-cadence W1 cell would fail STRUCT. The own-cadence W1 and W2 cells instead read BAUD FIELD; the rate cells read what the baud-field world predicts (V4.6). That is the discriminating pair.

**Tries=2 in load 4 RATE W2 r2, r3.** The V3 SYNC bound for the W2 rate cell is 70 clocks against a 133.5-clock bit, with 3 tries (V4.1, V4.6 rate trace; `pg-review-v4-1.md` S3 70-clock bound). A second try is the designed path, `sfail=0`, status OK, premise 0. The streams still start inside the window (`ord` = LEAD exactly). Load 3's rate cells use the 540-clock bound and need one try.

### 2.11 OWN RECEIVER

selfK / selfJ per repeat (index rule as §2.8), both loads, all 4 words × 3 repeats: (%010, %001) in 24 of 24 runs; `strf` 0 in all. Per word class: "its J" (K %010 and J %001). The code each word's receiver calls J = its own c0: %10 %01 %10 %01. Every word "its J", c0 differs across words → **FOLLOWS ITS OWN D14**. Equal to B:L175 and J:L174.

### 2.12 SNIFF (load 4)

**Per cell, 3 repeats each, my derivation** (K / SE0 / J of the sniffer at the three read points; all 24 runs have PLACE held; all k1..k2 SE0 holds are 20 to 54 samples, ≥ 8 bits):

| Driver word | Sniffer D14 | K / SE0 / J (all 3 repeats) | Bytes decoded |
|---|---|---|---|
| W0 | 1 | %010 / %100 / %001 | `$A5 $5A` ×3 |
| W0 | 0 | %001 / %100 / %010 | 0 ×3 |
| W1 | 1 | %001 / %100 / %010 | 0 ×3 |
| W1 | 0 | %010 / %100 / %001 | `$A5 $5A` ×3 |
| W2 | 1 | %010 / %100 / %001 | `$A5 $5A` ×3 |
| W2 | 0 | %001 / %100 / %010 | 0 ×3 |
| W3 | 1 | %001 / %100 / %010 | 0 ×3 |
| W3 | 0 | %010 / %100 / %001 | `$A5 $5A` ×3 |

- **RECEIVE.** With c0 W0 %10 W1 %01 W2 %10 W3 %01: sniffer D14 = 1 calls %10 J for all four words; D14 = 0 calls %01 J for all four → FOLLOWS D14 (D14 = 1 calls DP-high J, D14 = 0 calls DM-high J).
- **SNIFFER DECODE.** The matched cell (sniffer D14 = driver D14: W0 s1, W1 s0, W2 s1, W3 s0) DECODED ×3 and the other NOT ×3, in all 4 words → **ONLY WITH THE DRIVER'S D14**.
- Cell-by-cell and word-by-word equal J:L180-194. The `RAWD` fields (sniffer K / SE0 / J, driver `F_DK`, `F_DS`, `F_DJ`, SE0 start and end, bytes) equal my values at all three read points in 24 of 24.

---

## 3. Non-result diagnoses

1. **Rate cells, `NO READING` ×2 per log** (B:L172, J:L178). Diagnosed in §2.10: STRUCT 0 (W2 at the 3932 cadence) and sopf 1 (W1 at the 491 cadence). Expected by the run sheet. Not a fault; the decision line is a reading.
2. **`NOT DECODED` ×2 (load 3 SOPF), ×4 (load 4 mismatched sniffer cells).** Readings, not faults. The cause of neither is established (§6).
3. **Legend `RIG FAIL`, `OTHER` and the rest.** §0.
4. **`tries=2`, `glt=1`.** §0 and §2.10. No reading uses either.

---

## 4. §5A cross-check (load 3 routed monitors against load 4 jumpers)

The two observers share the sampler timing (cadence 6 and 26 clocks), the feeder's stream loop, the clock, the board, and the program's measures (`sopspan`, class rule). They differ in the pad path: internal relative −2 routing against external jumpers, and, for the W2 rate cell only, in the SYNC bound (540 clocks against 70). So the check removes a routing or jumper artefact; it is not a fully independent instrument.

| Line | Load 3 | Load 4 | Cross-check |
|---|---|---|---|
| TRANSMIT 3932 | EXCHANGED %10 / %01 (B:L169) | EXCHANGED %10 / %01 (J:L169) | **AGREE** |
| TRANSMIT 491 | EXCHANGED (B:L170) | EXCHANGED (J:L170) | **AGREE** |
| c0 W0, W1, W2, W3 | %10 %01 %10 %01, each ×3 | %10 %01 %10 %01, each ×3 | **AGREE** ×4 |
| STRUCT W0..W3 | 1 ×3 each | 1 ×3 each | **AGREE** ×4 |
| BIT TIME W0 | 165 167 167, BAUD FIELD | 165 167 167, BAUD FIELD | **AGREE** (class) |
| BIT TIME W1 | 165 165 167, BAUD FIELD | 165 167 167, BAUD FIELD | **AGREE** |
| BIT TIME W2 | 1332 1343 1332, BAUD FIELD | 1332 1332 1332, BAUD FIELD | **AGREE** |
| BIT TIME W3 | 1332 1343 1332, BAUD FIELD | 1343 1343 1332, BAUD FIELD | **AGREE** |
| IDLE | %00, all 4 words ×3 | %00, all 4 words ×3 | **AGREE** |
| KNOWN WORDS | SD:4585 AGREE | SD:4585 AGREE | **AGREE** |
| OWN RECEIVER | FOLLOWS ITS OWN D14 (B:L175) | FOLLOWS ITS OWN D14 (J:L174) | **AGREE (repeat, not a second observer)**, as V4.7 says: the same receiver read in two runs |
| RATE W1, W2 (decision) | THE BAUD FIELD SETS THE RATE (B:L172) | THE BAUD FIELD SETS THE RATE (J:L178) | **AGREE** |
| RATE cell W1, W2 (own result) | NO READING (raw: W1 str 1 sopf 1; W2 str 0) | NO READING (raw: the same) | **NOT CROSS-CHECKED** (both non-results, as V4.7 predicts). The raw STRUCT and sopf flags are equal. |

Not cross-checked by design: A, B, B TIMING, FIRST J, DP IN RULE and SOPF (load 3 only; the DP IN is the pair's own IN, with no second observer); RECEIVE and SNIFFER DECODE (load 4 only); the post-EOP J length (excluded by V4.2).

**No DISAGREE.** The routed view and the jumpered pads give one answer for every compared line. The raw spans differ by up to one half-sample per repeat between the loads (e.g. W2: 246 248 246 against 246 246 246), which is the quantisation of §2.9.

---

## 5. Draft EF records

Placeholders EF-NNN(a) to (f). The ledger's next free id is EF-241 (`P2-EMPIRICAL-FINDINGS.md:21`); I do not allocate it.

**Applicability common to all:**
- Rev C P2, one board, P2 Edge, 200 MHz from the 20 MHz crystal (`_clkfreq`), host mode (D[15] = 1), pins P0 (DM) and P1 (DP) driven, P2 / P3 read only; digital pad reads.
- VIO: the Edge board's default pin supply, not measured.
- `pnut-ts` v1.55.12 `-d`. RAM loads with no power-cycle before or between the loads (operator).
- Load 3: `.bin` 30,978 bytes, SHA-256 `1fd8b16902b3784a1c60f47001aa8aacc33da0ae43eed638d2ae5ee62a4dc781`, commit `9825e495`, log `debug_261113-155646`, 2026-11-13 15:56:46; bare board, nothing attached.
- Load 4: `.bin` 25,822 bytes, SHA-256 `ff9e31131f292d654d74e735c0335661e8b66e4cc848daca61ea9893f6047511`, commit `9825e495`, log `debug_261113-155815`, 15:58:15; jumpers P0→P2 and P1→P3, nothing else.
- The logs carry size and Modified time; the hashes are the rebuilds', equal to the container `.bin` files.

**Support for all:** single-run (one load per program), 3 repeats per cell; re-derived from the raw rows by the first reader's scripts, equal. **Second reader: pending.**

### EF-NNN(a) · On a USB host pair, the upper pin's IN was low 20,000 clocks after DIRH and did not rise in the next 4,000 clocks with nothing written, and the first J written after DIRH, written without waiting for IN, was output and raised the upper pin's IN within 0.7 to 1.1 bit periods at baud 3932 and 0.2 to 0.8 bit periods at baud 491, still high 4,064 clocks later — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`upper_pin_in_after_dirh`, line 45; `send_sequence`, line 44; `packet_send`, line 68)
*Kind:* characterization; conformance (documents-conflict decided)
*Relation to the documents:* documents-conflict.
- `silicon-doc-text.txt:4589` ("This pin's IN goes high whenever the two-level FIFO output buffer … has room for another byte") read as a level: contradicted. The buffer was empty and IN was low.
- `silicon-doc-text.txt:4595` ("wait for the upper pin's IN to be high" before any write): a wait for IN before the first write after DIRH did not end within the tested window (24,000 clocks after DIRH).
- `p2-hardware-manual-text.txt:1490` ("raised whenever the output buffer empties") and `:1501` ("first do a 'WYPIN #$80'. Then, after each IN rise …"): agreed. IN rose at the first take.
- Served text `smart-pin-11011-usb-host-device.yaml:45` says it is not documented whether IN rises after a J written first; this entry answers it.
*Extends:* EF-102's printed observation (IN not risen within 10,000 clocks of a fresh DIRH in 70 of 75 arms, J written regardless, `P2-EMPIRICAL-FINDINGS.md:1864-1865`; that entry stays frozen) and EF-238's record A / record B fields (states, not times).
*Applicability:* common (load 3 only).
*Coverage:*
- A: 8 cells (HWP at W0 / W3, SOPF at W0 / W3, G5 W0..W3) × 3 repeats = 24 runs. Record A (RQPIN + INA) 20,000 clocks after DIRH: P1 IN low, 24 of 24; then a 4,000-clock wait for a rise with nothing written: no rise, 24 of 24; the SOP-first cells wait a further 4,000 clocks with nothing written (the B window, no write): no rise, record B low, 6 of 6. 
- B: 6 cells × 3 = 18 runs, 4 distinct words (the HWP cells use W0 and W3). The first write after DIRH is `WYPIN #3` (J), no IN test. The rise came 12..18 clocks (baud 3932) and 22..106 clocks (baud 491) later; record B, 4,064 clocks after the write, had IN high in 18 of 18 and the pads at the driven J (record A pads %00 → B pads %10 or %01 = sample 0), 18 of 18.
- Both D[14] values at both bauds (W0..W3). Rate cells G5R W1, W2: the same, extra (6 runs).
- **not tested:**
  - the first 20,000 clocks after DIRH (no read);
  - a rise later than 24,000 clocks with nothing written (SOPF: IN low at sample 0, about 100,000 clocks after DIRH, only by the program's `prm=0`, not re-derivable from the raw rows);
  - device mode; other bauds or clocks; a pair whose first start since power-up this is (every run is a fresh start of a pair already started many times);
  - IN after a write that is not the first;
  - whether IN rises "at the next bit boundary" as a mechanism: the FS values are near the instruction floor, the LS values sweep 22..106 clocks;
  - a J written while IN is already high.
*Controls:* positive: CTL DP IN RISE SEEN (the rig sees a rise with the event set while IN was low: 24 B-window runs and 6 SOPF SYNC releases); the A and B windows use one mechanism, so a rise in the B window shows A could have seen one. MON 3 of 3; CTL HWP 6 of 6 (the pair runs and a DP-IN-paced stream completes); G5 CTL IDLE CHANGE 6 of 6; no run with a non-clean premise.
*Support:* as common; single observer (the pair's own IN).
*Verdicts:* execution completed · observation A STAYS LOW; B RISES, WITHIN 4 BITS OF THE WRITE; FIRST J OUTPUT; DP IN RULE RAISED BY THE FIRST TAKE · conformance satisfies HM:1490 / :1501, violates SD:4589 read as a level; SD:4595's wait-first is not satisfiable before the first write.
*Status:* accepted (proposed)
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pg-usb-status-start.spin2`; log `debug_261113-155646`, rows B:L43-114 and L141-155.
*Result:*
- `VERDICT A … -> STAYS LOW: record A DP IN low 20,000 clocks after DIRH and no rise in the next 4,000 (SOPF 8,000), every cell` (B:L151).
- `VERDICT B … -> RISES (and still high at record B)` (B:L152); `VERDICT B TIMING (… baud 3932 12..18, baud 491 22..106) … -> WITHIN 4 BITS OF THE WRITE` (B:L153).
- `VERDICT FIRST J ON THE PADS … -> OUTPUT` (B:L154); `VERDICT DP IN RULE … RAISED BY THE FIRST TAKE …` (B:L155).
- Raw FS HWP r1: `A=$000C/%0001 B=$0009/%1011`, RAWD `0 18 1 11 25 1 …` (B:L43, L45).

### EF-NNN(b) · A SOP (`WYPIN #$80`) written as the first write after DIRH, with the upper pin's IN low and no J before it, was output: IN rose 14 to 17 clocks later at baud 3932 and 105 to 125 clocks later at baud 491 (0.8 to 1.0 bit period), and the pads carried IDLE, then the whole SOP + `$A5 $5A` pattern, then the automatic EOP, 3 of 3 per speed — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`upper_pin_in_after_dirh`, line 45; `packet_send`, line 68)
*Kind:* characterization; conformance (documents-conflict decided)
*Relation to the documents:* documents-conflict. `p2-hardware-manual-text.txt:1501` ("first do a 'WYPIN #$80' …") agrees: the first write after DIRH, a SOP, needs no IN rise before it. `silicon-doc-text.txt:4595`'s wait for IN is not needed for the SOP to go out and raise IN. Served line 45 names the question as not documented.
*Extends:* (a); EF-102's note that a rig whose packets started from the host IDLE line produced no arrival at the receiver (`:1873-1875`, an unrelated observation about the receiver, see (c)).
*Applicability:* common (load 3). Words W0 `$CF5C` (D14 1, baud 3932) and W3 `$81EB` (D14 0, 491) only.
*Coverage:*
- Sample 0 pad %00 and status `$000C` (host IDLE); the SOP is the SYNC write, bound 400 / 3,204 clocks (24 bits), one try; SOPW held (IN low and no rise in either window before the SOP).
- Release clocks FS 17 15 14, LS 125 115 105; SYNC released in 6 of 6.
- Pads: run 0 IDLE, runs 1..15 the 15-run pattern (1 1 1 1 1 1 3 2 1 2 2 2 3 2 1 bits, share-rounded), then SE0 (30 or 36 clocks FS, 260 or 286 clocks LS), then J, then IDLE, 6 of 6.
- **not tested:**
  - SOP first with W1 and W2;
  - a SOP written after a delay longer than the tested one;
  - whether the bytes `$A5 $5A` on the pads equal those values (the run-length pattern equals G5's `$80 $A5 $5A`; the NRZI decode is not done);
  - the FS release is near the 14-clock instruction floor: FS alone does not separate a take at the bit boundary from a fixed latency. The LS releases sweep 105..125 above the floor.
*Controls:* CTL DP IN RISE SEEN (also through these SYNC releases); MON; CTL HWP.
*Support:* as common; single observer.
*Verdicts:* execution completed · observation DP IN WITHIN 4 BITS; pads OUTPUT · conformance satisfies HM:1501; SD:4595's wait is not required for the first SOP.
*Status:* accepted (proposed)
*How proven:* the load-3 program; log `debug_261113-155646`, B:L61-78 and L156-160.
*Result:* `VERDICT SOPF FS … DP IN after the SOP WITHIN 4 BITS; pads OUTPUT (IDLE, then the sync K J K J K J KK); own receiver NOT DECODED` (B:L159), LS the same (B:L160). Raw FS r1 B:L61-63.

### EF-NNN(c) · A SOP written first after DIRH from host IDLE (draft (b)) did not set the pair's own receiver: no SOP-in, EOP-in, toggle or error bit in any of 512 samples, 0 bytes decoded, 6 of 6, while in the same load a packet that began with a J written first decoded `$A5 $5A $3C $C3` in 6 of 6 — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`upper_pin_in_after_dirh`, line 45)
*Kind:* characterization
*Relation to the documents:* silent. Neither document says what the receiver does when the first thing written after DIRH is a SOP. EF-102 (`:1873-1875`) records packets from the host IDLE line not arriving on a self-sensing pair; consistent, and not an accepted claim of its own.
*Applicability:* as (b).
*Coverage:* the receiver's status [3:0] followed the line state in these runs (K, J, SE0 as the pads moved), but [7:4] stayed clear. W0 at FS and W3 at LS, 3 repeats each.
- **not tested / not separated:**
  - the missing J before the SOP and the line at IDLE rather than a driven J are changed together: this entry says nothing about which one matters;
  - W1 and W2;
  - why;
  - a SOP after a J that was written earlier but not followed by an IN rise.
*Controls:* CTL HWP: the same receiver, the same pair, the same load, with a J first, decoded 6 of 6. A "receiver not yet running" cause would also hit HWP, whose SOP is written at the same time after DIRH (T_GO + LEAD, about 100,000 clocks by construction); HWP decoded. What remains open is a difference between a J-first and a SOP-first start.
*Support:* as common; single observer. **This is the least robust of the six drafts** (a negative with an unexplained cause; §6). It may be filed inside (b) instead.
*Verdicts:* execution completed · observation NOT DECODED, 6 of 6 · conformance not applicable.
*Status:* accepted (proposed); narrow scope as stated
*How proven:* the load-3 program; B:L61-78, L159-160.
*Result:* `own receiver NOT DECODED` (B:L159, L160); raw: no status word with bits [7:4] set in B:L62, L65, L68, L71, L74, L77.

### EF-NNN(d) · WXPIN D[14] alone does not change the bit time of a USB host pair's transmitter: the hardware-timed SOP + `$A5 $5A` (24 bits) ran at the baud field's bit time (165 to 167 tenths of a clock at baud 3932, 1332 to 1343 at baud 491; nominal 166.7 and 1334.7; all within 3 %) for D[14] = 1 and D[14] = 0 at both bauds, in both observers (routed pad monitors and jumpered pads) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`x_register.D_14` "1 = full-speed (12 Mbps), 0 = low-speed (1.5 Mbps)", line 55; `wxpin_data`, line 30; `wxpin_on_the_fly`, lines 40-41)
*Kind:* characterization
*Relation to the documents:* silent on D[14] alone with the baud fixed (VO-J-088's search, as EF-239). `silicon-doc-text.txt:4587` gives D[13:0] as the baud; `:4585` and `p2-hardware-manual-text.txt:1489` name D[14] "full-speed" / "low-speed" and state no rate. The served `D_14` wording "(12 Mbps)" / "(1.5 Mbps)" implies D[14] sets the rate; this entry measures that it does not, for the tested words.
*Extends:* EF-239, whose coverage lists "the bit time of the D[14]-alone words" as not tested. EF-239 stays frozen.
*Applicability:* common; load 3 and load 4 (two observers).
*Coverage:*
- Words W0 `$CF5C` (D14 1, 3932), W1 `$8F5C` (D14 0, 3932), W2 `$C1EB` (D14 1, 491), W3 `$81EB` (D14 0, 491). 3 repeats × 4 words × 2 observers = 24 runs.
- Bit time = (SOP + `$A5 $5A` span in half-samples) × cadence × 10 / 48, from the first SOP K to the automatic-EOP SE0; the 15-run pattern must be found (sopf 0). Class BF = within 3 % of 655360 / baud. Load 3: 165 167 167 / 165 165 167 / 1332 1343 1332 / 1332 1343 1332. Load 4: 165 167 167 / 165 167 167 / 1332 ×3 / 1343 1343 1332.
- Rate cells: W1 sampled at the 491 cadence, W2 at the 3932 cadence, in both observers. Neither read a bit time (W1 sopf 1, W2 STRUCT 0); the own-cadence cells read BAUD FIELD, so the decision is THE BAUD FIELD SETS THE RATE.
- **not tested:**
  - other bauds and clocks, device mode;
  - D[14] changed on a running pair;
  - a bit time between the cells' resolution (±0.75 % at 3932, ±0.4 % at 491) and 3 %;
  - the rate cells carry no bit-time reading of their own; they show only that the other-baud bit time (133.5 at W1, 16.7 at W2) was not found.
*Controls:* the TRANSMIT and STRUCT of the same cells (EXCHANGED, STRUCT 1) show the stream drives; the SOP span is found by a check that needs no baud (the 15-run shares); load 4 CONT; PADKNOWN; load 3 MON, IDLE CHANGE.
*Support:* single-run per observer; **two observers AGREE on every line** (§4: the observers share sampler timing and the measure); 3 repeats each; re-derived by the first reader's script; second reader pending.
*Verdicts:* execution completed (both) · observation BAUD FIELD ×8 word-observer cells; RATE: THE BAUD FIELD SETS THE RATE · conformance not applicable (documents silent on D[14] alone); the served `D_14` wording ("12 Mbps" / "1.5 Mbps") implies a rate that D[14] alone does not set in the tested words.
*Status:* accepted (proposed)
*How proven:* both programs; B:L79-132 and L168-172; J:L37-72, L145-162 and L168-178.
*Result:*
- `VERDICT G5-V2 BIT TIME … W0 [165 s132 BF, 167 s134 BF, 167 s134 BF] 165..167/166 BAUD FIELD; W1 … BAUD FIELD; W2 … 1332..1343/1334 BAUD FIELD; W3 … BAUD FIELD` (B:L171); the same form in J:L171.
- `VERDICT G5-V2 RATE … W1 @491 [none, none, none] NO READING -> THE BAUD FIELD SETS THE RATE (…); W2 @3932 … THE BAUD FIELD SETS THE RATE (…)` (B:L172); J:L178.

### EF-NNN(e) · A USB host pair's own receiver reads its own driven J as J ([2:0] = %001) and its driven K as K (%010) whatever its WXPIN D[14] and whichever pad code the J is on: the same in all four words, at baud 3932 and 491, in two loads — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`wxpin_on_the_fly`, lines 40-41; `caveat`, line 19)
*Kind:* characterization
*Relation to the documents:* silent. Explains EF-102's "D[14] is not observable on a self-sensing pair" (`:1876`).
*Extends:* EF-239, which printed this and did not judge it.
*Applicability:* common; load 3 and load 4.
*Coverage:* 4 words × 3 repeats × 2 loads = 24 runs; (selfK, selfJ) read 10 bits into the written K hold and 10 bits into the second 12-bit J hold, in the runs whose three holds are equal within 2 half-samples (strf 0, 24 of 24). c0 %10 %01 %10 %01 for W0..W3, so the pad code the receiver calls J is %10 for D14 1 and %01 for D14 0.
- **not tested:** a separate receiver (that is (f)); the receiver after an SOP-first start (that is (c)); device mode.
*Controls:* STRUCT 1 and complementary c0; the same read in both loads. This is one receiver read twice: **a repeat, not a second observer.**
*Support:* as common; the two loads agree (§4).
*Verdicts:* execution completed · observation FOLLOWS ITS OWN D14 · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* both programs; B:L162-165, L175; J:L164-167, L174.
*Result:* `VERDICT G5-V2 OWN RECEIVER … W0=%10 (its J) W1=%01 (its J) W2=%10 (its J) W3=%01 (its J) -> FOLLOWS ITS OWN D14` (B:L175); J:L174.

### EF-NNN(f) · A USB sniffer pair (`WRPIN %0_11011_0`, TT %00, host, the driver's baud) decoded the driver's `$A5 $5A` packet only when its own WXPIN D[14] equalled the driver's: the matched cell decoded 3 of 3 and the mismatched cell 0 of 3 for each of the four driver words, at baud 3932 and 491 — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`wrpin_data` sniffer sentence, line 21; `caveat`, line 19; as EF-240)
*Kind:* characterization
*Relation to the documents:* silent.
*Extends:* EF-240, which printed this and did not judge it; and in the same load repeats EF-240's reading (below).
*Applicability:* common; load 4 only. Jumpers P0→P2, P1→P3.
*Coverage:*
- 4 driver words × sniffer D[14] 1 / 0 × 3 repeats = 24 runs; the packet is the hardware SOP + `$A5 $5A` after the J / K / SE0 / J stream.
- Matched cells W0 s1, W1 s0, W2 s1, W3 s0: `$A5 $5A` ×3 each; mismatched: 0 bytes ×3 each.
- In the same 24 runs, the sniffer read the driver's SE0 as %100 and called %10 J when D[14] = 1 and %01 J when D[14] = 0, for all four words (J:L193): a second load of EF-240's RECEIVE reading, same result.
- **not tested:**
  - a sniffer at a baud other than the driver's;
  - why the mismatched sniffer does not decode (only the sniffer's [2:0] at three points and the decoded bytes are recorded);
  - whether TT %00 USB pins apply the host pull-downs;
  - device mode; D[14] changed on a running sniffer.
*Controls:* SNIFFOK; CONT 3 of 3; PLACE 24 of 24; each word's matched cell decoding is its own positive control (the packet was sent and is decodable).
*Support:* single-run, **one observer**, 3 repeats; re-derived by the first reader's script; second reader pending.
*Verdicts:* execution completed · observation ONLY WITH THE DRIVER'S D14 · conformance not applicable.
*Status:* accepted (proposed)
*How proven:* the load-4 program; J:L73-144, L179-194.
*Result:* `VERDICT G5 SNIFFER DECODE … W0=DEC/NOT W1=DEC/NOT W2=DEC/NOT W3=DEC/NOT -> ONLY WITH THE DRIVER'S D14 …` (J:L194). `VERDICT G5 RECEIVE: FOLLOWS D14 …` (J:L193).

**Repeats of accepted entries, no new entry proposed.** Load 3 and load 4 repeat EF-239 (TRANSMIT 3932 and 491 EXCHANGED, IDLE %00, KNOWN WORDS SD:4585 AGREE, c0 %10 %01 %10 %01) and EF-240 (RECEIVE FOLLOWS D14) with the same results in a second pair of loads, and EF-239's "pad routing and jumpered pads give the same reading" reappears. If the arbiter wants this on record, it is a support note on those entries, not a correction. The post-EOP J length and the release clocks are not proposed.

---

## 6. Held items, unexplained observations

**Held readings: none.** Every pre-registered reading is a result. Items that are not claimed:

1. **Rate-cell own results** (B:L172, J:L178): non-results, expected, not cross-checked (§4). The decision lines are carried by the own-cadence BAUD FIELD cells.
2. **The cause of the SOPF non-decode** (draft (c)): **unexplained.** The pads carry the full packet and the receiver's [3:0] follow the line, but SOP-in never sets. It is not known whether the missing J, the IDLE line, or both matter. A run with a J first and an unrelated write, or a SOP first from a driven J without a rise, would separate them. Not proposed here.
3. **SOPF FS rise and B-window FS rise near the instruction floor** (14..17 and 12..18 clocks): FS alone cannot say a boundary-timed take from a fixed latency. The accepted claims are the class (WITHIN 4 BITS) and the record-B level. The LS sweep of 10 clocks per run (B-window 106→22; SOPF 125→105) supports a bit-boundary mechanism. The sweep step of exactly 10 clocks per run is **unexplained** and unused (same family as Visit 2's per-run phase steps).
4. **`glt` = 1 in all 6 W1 rate-cell runs** (B:L115-123, J:L145-153; 0 elsewhere): **unexplained**, not chased. The program's merge rule absorbs one switching glitch sample at the 26-clock cadence, where a 16.7-clock bit is shorter than a sample. No reading uses the rate cell's runs beyond "no SOP pattern".
5. **SYNC release clocks** (raw, unused): range 14..143. The largest, 143 (J:L63) and 136 (B:L105), exceed one 133.5-clock bit; floor 14 + bit 133.5 = 147.5 covers them. No reading uses them.
6. **Post-EOP J length:** not read (V4.2 excluded it).
7. **SOPF PRE0's DP-IN-low part:** from the program's `prm=0` only. If the arbiter wants "IN low about 100,000 clocks after DIRH" in (a), a second reader needs a log field that is not printed; I kept (a)'s claim to 24,000 / 28,000 clocks, which the raw rows prove.
8. **The shared interpretation** of the measures is in §8.

---

## 7. Agreement with prior EF entries

| Entry | What it says | This run | Agreement |
|---|---|---|---|
| EF-102 | IN did not rise within 10,000 clocks after a fresh DIRH in 70 of 75 arms, a J written regardless (printed, not judged) | A: IN low at 20,000 and no rise in the next 4,000 clocks in 24 of 24 runs; first J output, IN rose within 1.1 bit | agrees; (a) judges what EF-102 printed |
| EF-102 | packets from the host IDLE line did not arrive at the receiver (rig defect note) | SOPF: the pair's own receiver did not decode a packet that started from host IDLE | consistent, (c); EF-102 not edited |
| EF-102 | "D[14] is not observable on a self-sensing pair" | OWN RECEIVER FOLLOWS ITS OWN D14: the receiver reads its own J as J whatever D[14] | agrees; (e) gives the reason |
| EF-239 | TRANSMIT EXCHANGED at 3932 and 491; IDLE %00; KNOWN WORDS AGREE; "bit time of the D[14]-alone words" not tested | same TRANSMIT / IDLE / KNOWN WORDS; bit time now read: BAUD FIELD | agrees; (d) fills the not-tested item |
| EF-240 | sniffer calls %10 J at D14 = 1 and %01 J at D14 = 0; decode printed, not judged | same; decode now judged | agrees; (f) |
| EF-236 | [6] set at SE0 of 4 bits, not 3 | not re-run (arms dropped, V4.1) | n/a |
| EF-237 | [2:0] follow the line within 2 bits; [3] steady state | the SNIFF K / SE0 / J points sit past 7 bits; the HWP / SOPF status words follow the line step for step | consistent, not a new measurement |
| EF-238 | WRPIN forms give the same start at FS; with the upper pin's WRPIN at 0, IN never rose, SYNC failed | not re-run | n/a; the SOPF cells here also use the BOTH form only |
| EF-020 | SETQ + WAITSE1 WC: C = 0 event first, C = 1 timeout first | premise use: 70 of 72 SYNC releases on the first try, 2 on the second try, none timed out for good | consistent (premise use) |

**Supersession: none proposed.**

---

## 8. Not checked, deviations

- **Order of reading (deviation from the pure method).**
  - Before the scripts I read the first 45 lines of the load-3 log, which include the pre-registered legend, the MON rows and the first HWP rows with their `RAWD` fields, to learn the row formats. I also read the program sources in full to learn the field definitions, because `RAWD` is described only as "fields 7.. as F_ in the source".
  - The `CELL` / `VERDICT` / `CTL` lines were opened only after both derivations had run. My rule choices for the SOPF pad check, the SNIFF read points and the BIT TIME rule come from the design (V4.3, V4.5) and the sources, so they are not blind to the program's logic (§1.5.5).
  - I also read the Visit-2/3 analysis, the ledger entries and the V4 design's hand traces before deriving. The expected readings were therefore known to me.
- **`RAWD` as a raw row.** `RAWD` fields 0..5 for load 3 (ARISE, BRISE, AIN, BIN, SREL, SOK) are the feeder's result block (clock counts and INA reads) and cannot be rebuilt from `RAWP` / `RAWS`. I used them as raw. AIN and BIN agree with the `A=` / `B=` fields of `RAWP` in all 30 runs (asserted in `derive_bare.py`). The G5 and PAD fields of `RAWD` (c0, span, bt10, selfK, …) are program-analysed values; I used them only to compare with my own derivation (0 mismatches in 18 + 18 G5/RATE runs, 0 in 24 SNIFF runs) and not as input.
- **Shared interpretation.** My scripts re-implement the program's measures (the share rule of `sopspan`, the boundary estimate `bnd`, the selfK / selfJ index, the SNIFF points and PLACE) from the design and source. An interpretation error shared with the program would not show. The hand traces in §2.8 are arithmetic on raw rows for 4 runs; they are not independent of the rule.
- **Binary tie.** The downloaded images are tied to the source by size and Modified time (equal to the container file) and by the rebuild's hash (equal to the container file's). The log carries no hash.
- **Operator statements, not in the logs:** board, crystal, no power-cycle, load 3 bare. MON cannot show a jumper's absence; the bare program's own comments say it does not matter (P2/P3 are never driven, SB:70-74).
- **Not calibrated:** pad-to-status latency (it moves no class here); analogue levels.
- **Not run:** no project gate, no listing build (`-l`). The rebuild was `pnut-ts -d` only, in `scratchpad/v4pg1/b1/` and `b2/`.
- **Not checked:** the design review `pg-review-v4-1.md` was searched, not read in full; the V4.6 hand traces of the new readings (A, B, rule, SOPF variants, CONFLICT, OTHER) were not re-traced, only the real records were derived. The unexercised outcomes (RIG FAIL branches, HIGH, RISES WITH NOTHING WRITTEN, MOVED, CONFLICT) are reached by no real run here.
- **Nothing else touched.** I edited no file but this one. No ledger, index, register, RESULTS.md, YAML, test source or binary was touched, and nothing was committed. Scratch files are under `scratchpad/v4pg1/`.
