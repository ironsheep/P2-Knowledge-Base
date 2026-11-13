# P-N streamer pin capture: input-filter lag and wrap-around group order — design (VO-J-086; screen N1, N4)

Rig: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pn-filter-lag-wrap-order.spin2`
Build (after the round-2 changes, §13): `pnut-ts -d` v1.55.12, exit 0, 28,802 bytes, SHA-256 `49af4e0f770ee88c5447de2d45410e9023f1229b6572a7503d9301068163c269`; 2 DEBUG records, 8 of 10,746 bytes of DEBUG data; CLKMODE `$010009FB` (listing). Earlier builds: 25,814 bytes `1015df8b…c1f9` (read by review 1), 28,246 bytes `e8103929…2b94` (read by review 2).
Model rig: `campaigns/2026-10-p2kb-close-out/tests/test-vo-j-005r-streamer-capture-ceiling-and-skew.spin2` (EF-095): pins, 4-pin capture word, `$A5` sentinel, pad guard, bounded XFI wait and FIFO drain are kept; the stimulus for every new cell is replaced (§2).
Sources: SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; DBG = `engineering/ingestion/external-inputs/source-code/spin-debugger/v51/Spin2_debugger.spin2`; EF = `…/hardware-verification/P2-EMPIRICAL-FINDINGS.md`.

## 0. Questions

| Screen id | Question (VO-J-086) | Served line | Built |
|---|---|---|---|
| N1 | Capture lag of filt1–filt3, and of taps other than 0 (EF-095: filt0 tap 0, N flip-flops → N + 1 clocks; one tap-3 point, 37) | `architecture/smart_pins.yaml:235` | yes |
| N4 | Pin order inside the wrap-around groups `%101..%111` | `architecture/streamer/pin-selection.yaml:97-98` | yes |
| N2 | LUT read vs NCO advance order | — | CUT by the screen; not built |
| N3 | Streamer and smart-pin output on one pin | — | CUT by the screen; not built |

## 1. Sources (file:line)

- Filters: SD:2776-2792 (four global filters; length 2/3/5/8 by 0..3; tap = a low-32 bit of CT; "Each time the selected tap transitions, the current pin state is shifted into the flipflops and if the flipflops are all in agreement, the filter output goes to that state"; "reflected in the INA/INB bits if no smart pin mode is selected"; HUBSET words `$4000_0000 / _0080 / _0100 / _0180 + Length<<5 + Tap`); SD:2605 (`%0100_..._RRLL_TTTTT`); Table 30 SD:2797-2847 (filt0 tap 0 `%00`, filt1 tap 5 `%01`, filt2 tap 19 `%10`, filt3 tap 22 `%11`). No lag figure anywhere (VO-J-086 search record).
- WRPIN `%FFF`: SD:3757-3765 (`100..111` = A, B filtered with filt0..filt3).
- Streamer: SD:1288-1303 (NCO, `$8000_0000` = every clock); SD:1372, :1375, :1383 (1-pin `%1100 dddd wppp pppa`, 4-pin `%1110 dddd wppp p00a`, 32-pin `%1111 dddd wppp 0001`); SD:1443-1454 (groups, "The selection wraps around", `101 = 7..0, 63..40`, `110 = 15..0, 63..48`, `111 = 23..0, 63..56`; D[19:17] for < 8 pins); SD:2181 (XFI cleared on XINIT); SD:2134-2137, :2228 (ADDCT1 sets the CT1 target and clears the flag; the flag sets when CT passes it); encodings SD:5280 (POLLXFI), :5287 (WAITCT1), :5389-5390 (DRVL/DRVH).
- HUBSET commands: SD:2600-2606 (clock `%0000`, reset `%0001`, write-protect/debug `%0010`, filter `%0100`, PRNG `%1xxx`).
- Debugger pins: DBG:58, :63, :353, :358, :394 — every P62/P63 WRPIN word has `%FFF = 000`, so no filter change reaches DEBUG.
- Measured: EF-095 (filter lag at tap 0; 37 at tap 3; low nibble first; the capture path), EF-064 (1-pin field spans D[22:17]: `pin<<17`), EF-105 (4-pin bases 32/36/40/44 read the pins they name, so P40–P47 are drivable and readable on this bench; a stopped cog's OUT/DIR no longer reach a pin), EF-011 (WYPIN after DIRH in the trigger modes).

## 2. N1 construction

- **Pins (4-pin capture, base P32, group %100, EF-095's):** P32 SRC (lane 0, its own IN), P33 REF (A = relative −1 → P32, unfiltered; lane 1), P34 FX (A = relative −2 → P32, `%FFF` = filter under test or 000; lane 2), P35 NUL driven low (lane 3). The relative routing reaches P32 only.
- **Construction T (controls only):** EF-095's — SRC = TRANSITION | P_OE, X = 64, a 10-transition burst started by WYPIN after XINIT; 1024 samples at 1:1.
- **Construction P (every new cell):** SRC is a plain pin. Inline PASM computes the rise target R = (a multiple of P = 2^T) + φ, waits CT1 to R − xlead, XINITs, then DRVH at R, DRVL at R + H (and a second pulse at R + 2H, R + 3H for 1:1 cells). H = max((N+2)·P, 64), a multiple of P, so every edge of a capture is at CT phase φ. xlead = 64 samples. Taps 0–7: 1:1; taps 10, 14, 19, 22: one sample per K = 2^(T−7) clocks, one pulse. Window = 64 + (2·np − 1)·H/K + (N+1)·P/K + 128 samples (≤ 8,192; worst 5,184 at tap 7, 8 flip-flops).
- **Why construction P:** the TRANSITION burst's edges are at an uncontrolled CT phase, and the tap > 0 lag depends on that phase. Setting φ by CT target makes each cell one phase, so the phase dependence is measured instead of averaged over.
- **Lag** of edge k = (FX edge k sample − REF edge k sample) · K, computed by cog 0 from the raw edge positions.
- **Model under test** (the mechanism SD:2780 describes plus EF-095's tap-0 offset): lag = (N − 1)·2^T + D + 2, D = (e − φ) mod 2^T, one integer e for every cell. The rig does not assume e: each cell gives D = lag − (N−1)·2^T − 2 and, when 0 ≤ D < 2^T, an implied e_cell = (D + φ) mod 2^T. Alternatives the cells separate: every-clock sampling regardless of tap (lag N + 1 at every φ → OUT OF BAND); a full extra period (out of band high); no phase dependence (e VARIES); filt1–3 unlike filt0 (ID/T3 DIFFERS); a `%FFF` code reading another filter (SEL lag 9); as-found settings not Table 30's (AF DIFFERS).

### Cells (462 N1 runs, each a fresh worker cog, one capture)

| Group | Cells | Purpose |
|---|---|---|
| AF | filt0 L0 T0 ×2; filt1 L1 T5 × 11 φ; filt2 L2 T19 × 3 φ (K 4096); filt3 L3 T22 × 3 φ (K 32768) — **no HUBSET** | the filters as found at program start (19) |
| CTLT | construction T: unfiltered ×3; filt0 L0..L3 tap 0 ×3; filt0 L2 tap 3 ×3 | EF-095 control (18) |
| NIB | construction P, unfiltered, xlead + 0..3 clocks | premise: edge follows its CT target to the clock; low nibble first (4) |
| CTLP | construction P: unfiltered ×2; filt0 L0..L3 tap 0 ×2 | construction P reproduces EF-095 (10) |
| SEL | filter r = L0 T0, other three = L3 T0, FX `%FFF = %1rr`; r = 0..3 ×2 | premise: `%1rr` reads filter r; the filt1–3 HUBSET words land (8) |
| ID | filt1..3 × L0..L3, tap 0, ×2 | filters identical at tap 0 (24) |
| LAD | filt0 × taps 1..7 × L0..L3; φ = all for taps 1–4; 0 1 2 3 P/4 P/2 3P/4 P−4..P−1 for taps 5–7 | the model in length and tap (252) |
| T3 | filt1..3 × L0..L3 × φ 0..7, tap 3 | filters identical at tap 3, cell for cell (96) |
| LONG | filt0 taps 10, 14 × L0, L3 × φ P/4, P/2, 3P/4 | the model at coarse taps (12) |
| DEF | the AF cells after HUBSET of the four Table 30 words | the defaults set explicitly (19) |

AF runs first in time because it must precede every HUBSET; it is judged only after the controls (its verdict is gated by them).

## 3. N4 construction

- All 24 free pins (P0–P7, P32–P47) are driven as plain pins. Pin i (0..23) carries code i + 1; pattern j < 5 drives bit j of the code, pattern j ≥ 5 its complement (10 patterns, one worker run each).
- Per pattern: 32-pin `X_32P_4DAC8_WFLONG` captures at `%ppp` = 0..7 (16 samples at 1:16), and 1-pin `X_1P_1DAC1_WFBYTE` captures at `%000, %100, %101, %110, %111`, offsets 0..7 (64 samples). Buffers pre-filled alternately `$A5A5_A5A5 / $5A5A_5A5A`, so an unwritten capture reads UNSTABLE on every lane; the 16 longs after each capture are checked for over-run.
- Decode per lane: code + complement → that pin; anything else → none of the rig's codes (printed `-`; the decoder's internal CONST/MIXED split is never printed or judged); changed during a capture or late → UNSTABLE (`u`).
- **Arbiter ruling (round 1), stated in the header next to the passive-read rule:** a verdict may ask whether a P8–P31/P48–P63 lane carries one of the rig's own codes (`match`, N4CTL); that locates the rig's signal and draws no conclusion about what the board drives there. No verdict or reading line reports or judges any other value on those lanes. The N4 RAW lines still carry the whole captured words so the verdicts can be re-derived (§1.5.3); nothing is concluded from their other bits.
- A hypothesis is read as holding only if it gives at least one judged lane to a driven pin and that pin is there (`match` returns that lane count, `nexp`). One that gives every judged lane to an undriven pin can be excluded, never confirmed by absence.
- **Hypotheses** (both readings of SD:1450-1452): WRAP, lane n = P((8·ppp + n) mod 64) (the EF-064 `pin<<17` field continued past P40); LOW, the low-pin segment first.
- **Readable lane positions** (only lanes a hypothesis gives to a driven pin):
  - WRAP: `%101` lanes 0–7 = P40–P47 and lanes 24–31 = P0–P7; `%110` lanes 16–23 = P0–P7; `%111` lanes 8–15 = P0–P7.
  - LOW: `%101` lanes 0–7 = P0–P7 and lanes 8–15 = P40–P47; `%110` lanes 0–7 = P0–P7; `%111` lanes 0–7 = P0–P7.
  - 1-pin offsets 0–7 = lanes 0–7: under WRAP `%101` reads P40–P47 (decisive), `%110`/`%111` read P48–P63 (only "not a driven pin"); under LOW all three read P0–P7. So for 1-pin `%110`/`%111` the rig can confirm LOW or exclude it (`LOW EXCLUDED - NO DRIVEN PIN AT ANY OFFSET`), and can never print WRAP.
- **What a reading can establish:** for each wrap group, where P0–P7 land (and, for `%101`, P40–P47), and therefore which hypothesis the group follows at those lanes; whether 1-pin offset k equals 32-pin lane k.
- **What it cannot establish:** the order of the lanes holding P8–P31 or P48–P63 (those pins are not driven; their lanes can only read "not a driven pin"). A WRAP reading says the driven pins sit where base + offset mod 64 puts them; it does not show that, say, `%110` lane 3 is P51.

## 4. Gates (TRUE/FALSE assignments; line numbers in the program)

Line numbers are in the round-2 build (28,802 bytes).

| Flag | TRUE | FALSE | Effect when FALSE |
|---|---|---|---|
| `cfgOk` (CFG) | `check_words` :1142 | :1144, :1146, :1148, :1150, :1152 | RIG FAIL CFG, nothing runs |
| `certDone` | `launch` :645 (via :602) | :435, `launch` :638 | RIG FAIL CERT |
| CERT mask | `certMask == 0` (:439 test; set :434 to −1, from the CERT record :604) | mask ≠ 0 | STOP, pins named |
| CAR (`car_x` result) | :1334 | :1336, :1338, :1341, :1344, :1349, :1354, :1356, :1359, :1362, :1364 | that cell NO READING |
| `ctltOk` (CTLT) | `v_ctlt` :1481 | :1491, :1493 | every N1 reading WITHHELD |
| `nibOk` (NIB) | `v_nib` :1510 | :1513, :1515, :1519, :1521, :1525 | every construction-P reading WITHHELD |
| `ctlpOk` (CTLP) | `v_ctlp` :1541 | :1551, :1553 | every construction-P reading WITHHELD |
| `selOk[r]` (SEL) | `v_sel` :1616 | :1596 (initial) | filter r's readings WITHHELD; SEL filt0 also the LAD, MODEL, LONG lines and DEF taps > 0 |
| `ctlt3Ok` (CTLT3) | `v_ctlt3` :1795 | :1814, :1820, :1831, :1836, :1838, :1851, :1853 | every reading for taps > 0 WITHHELD (LAD and MODEL included); judged at :1245, before `v_ladder` |
| `lagSt[t]` | 0 :1731 | 1 :1722/:1725 · 2 :1728 · 3 :1719 (WITHHELD, `lad_ok` false) | per-tap reading |
| `modelOk` | `v_ladder` :1766 | :1745; cross-tap `ok` :1737 TRUE / :1740, :1744 FALSE | LONG and DEF (taps > 0) print NO PREDICTION |
| `premOk` (PREMISE) | `v_prem` :2221 | :2201 | taps 14, 19, 22 print NO PREDICTION |
| `n4ctlOk` (N4CTL) | `v_n4` :2624 | :2626, :2630, :2634 | every N4 reading WITHHELD |

`lad_ok()` (:1564) = `timed_ok() and ctlt3Ok and selOk[0]` gates every LAD line, the MODEL line, PREMISE, LONG, and DEF for taps above 0.

CTLT gate content: unfiltered every lag 0; filt0 2/3/5/8 flip-flops at tap 0 every lag 3/4/6/9; exactly 15 runs. CTLT3: each construction-T tap-3 run has one rise value in S_rise and one fall value in S_fall (the LAD tap-3 5-flip-flop lags by REF edge direction), and 37 ∈ S_rise ∪ S_fall (construction T's phase is not controlled, so its value need not be 37; EF-095's 37 must be one the phase scan produces). CAR: done; bytes = samples/2; no LATE; pad intact; NUL never 1; REF planned edge count, rise first, alternating, every interval exactly H/K samples; FX same count and directions; SRC own IN same count; the rise target's low T bits read back equal φ.

## 5. Pre-registered readings (anything else prints OTHER or the named catch-all with raw values)

- CTLT / CTLP REPRODUCED | RIG FAIL. NIB PASSED | RIG FAIL. CTLT3 REPRODUCED | RIG FAIL.
- SEL r: SELECTS FILT r | READS ANOTHER FILTER (lag 9) | OTHER | NO READING | WITHHELD. RIG FAIL PLAN is registered and unreachable with these constants (462 ≤ 470 runs; 5,184 ≤ 8,192 samples).
- ID r: IDENTICAL TO FILT0 AT TAP 0 | DIFFERS | NO READING | WITHHELD.
- LAD tap T: MODEL HOLDS, e = x mod 2^T | OUT OF BAND (n edges) | e VARIES (n edges) | NO READING | WITHHELD. BAND lines (per tap and length: lag range over the phases, and the model band) are printed, not judged.
- MODEL: MODEL HOLDS FOR TAPS 1..7, e = x mod 128 | INCONSISTENT ACROSS TAPS | FAILS | NO READING | WITHHELD.
- T3 r: SAME AS FILT0 AT TAP 3 | DIFFERS | NO READING | WITHHELD.
- PREMISE (e in −64..63, tested at tap 10, K = 8, candidates eStar + 128m, m = 0..7): HOLDS (e = eStar mod 1024 at tap 10; e in −64..63 is taken beyond that, never measured) | FAILS: only e = x mod 1024 fits, NOT eStar | SEVERAL e FIT (unreachable) | NOT ESTABLISHED (every candidate refuted by a cell with a reading) | NOT TESTED (no model) | NO READING (also: no candidate fits, but a cell without a reading leaves some unrefuted) | WITHHELD. Anything but HOLDS → taps 14, 19, 22 print NO PREDICTION.
- LONG tap 10: AGREES WITH THE MODEL WITHIN ONE SAMPLE (e = eStar) | AGREES AT e = x mod 1024, NOT eStar - the e premise fails | DIFFERS AT EVERY e = eAll mod 128 (only when all eight candidates are refuted by cells with a reading) | SEVERAL e FIT (unreachable: candidates 128 apart, K = 8) | NO PREDICTION | NO READING (also: no candidate fits, but k of 8 are refuted by no readable cell) | WITHHELD.
- LONG tap 14: AGREES … | DIFFERS FROM THE MODEL WITH e = eStar (e in −64..63 taken; e = eStar mod 1024 shown at tap 10) | NO PREDICTION | NO READING | WITHHELD.
- DEF r: AGREES WITH THE MODEL (exact at K = 1, within one sample at K > 1) | DIFFERS (filt0, filt1) | DIFFERS FROM THE MODEL WITH e = eStar (e in −64..63 taken; e = eStar mod 1024 shown at tap 10) (filt2, filt3) | NO PREDICTION | NO READING | WITHHELD. Each model cell line also prints lag − (N−1)·2^T − 2 per edge.
- AF r: AS FOUND = TABLE 30 DEFAULT (equal at K = 1, within 2K − 1 clocks, that is 0 or one sample, at K > 1) | AS FOUND DIFFERS | NO READING | WITHHELD (filt1–3 also gated on CTLT3).
- N4 per wrap group, 32-pin: WRAP | LOW SEGMENT FIRST | OTHER | NO READING | WITHHELD. 1-pin: WRAP (`%101` only) | LOW SEGMENT FIRST | LOW EXCLUDED - NO DRIVEN PIN AT ANY OFFSET (base + offset not testable: P48..P63 undriven) | OTHER | NO READING | WITHHELD; plus OFFSET k = 32-PIN LANE k (at the offsets carrying a driven pin on either side) | DIFFERS | NOT COMPARED (no driven pin at any offset). NOT SEPARABLE is coded but unreachable (WRAP and LOW put different driven pins, or a driven pin against none, in lanes 0–7 of every wrap group).
- Ordering rule: a group with any cell that differs prints the differing reading even if other cells are NO READING; NO READING cells never count toward HOLDS / SAME / AGREES / IDENTICAL.

## 6. HUBSET and other state

- Only `%0100` (filter) words are issued; the clock, reset, write-protect/debug and PRNG commands (SD:2600-2606) are never issued.
- A filter word changes that filter for every pin on the chip whose `%FFF` selects it, in every cog. In this program only FX (P34) selects one; the debugger's P62/P63 use `%FFF = 000` (DBG lines above), so DEBUG is not affected.
- Every run except AF sets all four filters itself before capturing (FM_LEG: the leg's word for its filter, Table 30 for the other three; FM_SEL: L0 T0 / L3 T0), so no reading depends on a setting another run left (Visit-1 lesson 2).
- At the end cog 0 re-issues DEF0..DEF3 (`$4000_0000, $4000_00A5, $4000_0153, $4000_01F6`). This restores Table 30, not necessarily the as-found state if AF reads DIFFERS.

## 7. Visit-1 lessons

1. No hub-phase subtraction anywhere: lags are two lanes of one capture.
2. Filter state is set per run; the CT1 flag is cleared by every ADDCT1 (SD:2228); XFI is cleared by XINIT (SD:2181).
3. Premises proven in-run: CT-targeted edges move one sample per clock (NIB) and their phase reads back (CAR); `%1rr` → filter r and the filt1–3 HUBSET layout (SEL); 32-pin and 1-pin lane mapping (N4CTL); low nibble first (EF-095 and NIB).
4. Table in §4.
5. The only run-time comparison of program values: the rise target's low T bits against φ (both the program's own).
6. The worker is a Spin2 cog; the measurement code is inline PASM copied to cog RAM by the interpreter, which holds the rest of cog/LUT RAM. The block's only branches are DJNZ to `.pulse` and JMPs to `.wait`/`.done` inside it (listing: the DJNZ 9-bit field is −8 instructions; the 20-bit JMPs are encoded in bytes, +8 and −28), and it ends with the interpreter's RET (`$FD64_002D`); there is no computed branch.
7. No two-cog arm. Cog 0 only polls the record in hub while a worker runs.
8. The brief's "P40–P63 are not usable" was checked, not obeyed: P40–P47 are in the free set (campaign README; EF-105 drove them). Only P48–P63 are off the bench.

## 8. Hand traces (constructed records)

- **CAR:** timed cell T3 L2 φ5, np 2, H 64, K 1: REF edges 129, 256, 385, 512 (sample 64 rise, 128 fall, 192 rise, 256 fall, stored `s<<1|lvl`), FX 207, 334, 463, 590, SRC 4 edges, tr low 3 bits 5 → TRUE, lags 39, 39, 39, 39. REF interval 65 at one edge → FALSE. tr & 7 = 4 → FALSE. FX 3 edges → FALSE (car), TRUE (`car_x(ri, FALSE)`).
- **CTLT:** 15 tap-0 runs, unfiltered lags all 0, filt0 L0..3 lags 3/4/6/9 → REPRODUCED. One L3 run with lag 8 → RIG FAIL. 14 runs (one missing) → RIG FAIL.
- **NIB:** xs 0 REF/FX samples 64, 128, 192, 256; xs 1 → 65..257; xs 2, 3 likewise → PASSED. High-nibble-first decode would give 65, 64, 67, 66 pattern → shift −1 at xs 1 → RIG FAIL.
- **SEL r = 2:** both runs all lags 3 → SELECTS FILT2; both all 9 → READS ANOTHER FILTER; one 3 one CAR-fail → NO READING; one 3 one 5 → OTHER.
- **LAD, model true with e = 2:** T3 L2 (N 5): φ 0 → D 2, lag 36, d 2, e_cell (2+0)&7 = 2; φ 5 → D 5, lag 39, e_cell (5+5)&7 = 2; all phases e 2 → MODEL HOLDS, e = 2 mod 8. Repeated-identical record (all φ lag 36) → φ 5: d 2, e_cell 7 ≠ 2 → e VARIES. Every-clock sampling (all lags 6) → d −28 → OUT OF BAND. Cross-tap: e_3 = 2, e_4 = 10 → 10 & 7 = 2 → consistent; e_4 = 11 → INCONSISTENT ACROSS TAPS.
- **CTLT3:** LAD T3 L2 lags {34..41} → S = 34..41, 37 ∈ S; construction-T runs 37, 37, 39 (each constant) → REPRODUCED; a run with lags 37, 38 → RIG FAIL; S = {35..42} without 37 → RIG FAIL.
- **ID r = 1:** 8 cells all N + 1 → IDENTICAL; one cell lag 5 at L0 → DIFFERS; one CAR fail, rest N + 1 → NO READING.
- **T3 r = 3:** each of 32 cells equals filt0's (L, φ) cell edge for edge → SAME AS FILT0; one edge off by 1 → DIFFERS.
- **LONG / DEF coarse:** eStar 2, T19 L2 (N 5, P 524,288), φ = P/2: pred = 4P + ((2 − P/2) mod P) + 2 = 4P + P/2 + 4 = 2,359,300; K 4096; measured 2,359,296 → |diff| 4 < 4096 → AGREES; measured 2,367,488 → 8,192 → DIFFERS. modelOk FALSE → NO PREDICTION.
- **AF r = 3:** K 32768, tol 65,535; AF 31,490,048 vs DEF 31,457,280 → 32,768 ≤ tol → equal; AF REF good, FX 0 edges → DIFFERS; AF REF late → NO READING.
- **N4 decode:** P40 = index 16, code 17 = %10001: patterns 0..4 give 1,0,0,0,1 (v = 17), complements 0,1,1,1,0 (14 = 17 ^ 31) → P40. Constant lane → v 0 / 1023 → CONST. Unwritten buffer → change mask `$FFFF_FFFF` → UNSTABLE.
- **N4 readings:** `%101` lane 0 = P40, lane 24 = P0, lanes 8–23 CONST → WRAP 0, LOW 1 → WRAP. Lane 0 = P0, lane 8 = P40 → LOW SEGMENT FIRST. Lane 0 = P7 → both 1 → OTHER. Lane 24 UNSTABLE, rest WRAP → WRAP 2, LOW 1 → NO READING. Control `%000` lane 3 = P4 → N4CTL FAILS → WITHHELD.

## 9. Hand-over facts for the run sheet

- Program: `test-evidence-trust-pn-filter-lag-wrap-order.spin2`; `.bin` 28,802 bytes, SHA-256 above (the round-2 build). Load to RAM with DEBUG; nothing written to flash; no power-cycle needed.
- Pins: N1 drives/configures P32–P35; N4 drives P0–P7 and P32–P47; CERT holds the 24 at 15 kΩ low first. The 32-pin capture reads (never drives or configures) P8–P31 and P48–P63. Nothing attached to P0–P7, P32–P47.
- Run time: about 15 s of measurement (estimate, not timed): about 430 one-sample-per-clock cells at roughly 10 ms each, six filt3 cells at about 0.9 s each (a 0.4 s settle plus a 0.43 s window), the rest small; then about 640 printed lines.
- Hang limits: per run, computed — 300 ms for taps 0–7 and construction T, about 460 ms for tap 19, about 2.1 s for tap 22, 100 ms CERT, 500 ms per N4 pattern. A hung run prints `HUNG` in its RAW line and counts as NO READING. Whole-run guard for the operator: no `=== END ===` within 120 s = a hang or lost session.
- End marker: `=== END ===`, then `DEBUG_END_SESSION`.

## 10. Deviations from the brief and the VO row

- **P40–P47 used in N4** (free pins; the brief's "P40–P63 not usable" holds only for P48–P63). This makes `%101` decisive at lanes 0–7 under WRAP and gives the 1-pin `%101` offsets a driven pin under either hypothesis. If the arbiter rules P40–P47 out, the P0–P7 part of every reading stands on its own; only the `%101` P40–P47 lanes lose their meaning.
- **N4 adds the 32-pin capture and P32–P47 as driven pins.** The VO row names 1-pin captures with P0–P7 driven; under WRAP those can only say "offset k is not P(k)" for `%110` and `%111`, because WRAP puts P0–P7 at lanes 8–31, which only a 32-pin capture reads. The 32-pin capture reads non-free pins as inputs only.
- **The tap-3 control is a set test, not "37 reproduced".** Construction T's CT phase is uncontrolled, so a different tap-3 value is not a rig failure; the gate needs 37 among the eight values the controlled-phase scan produces and every construction-T value in that set.
- **N1 stimulus for new cells is a CT-timed plain pin**, not the TRANSITION smart pin; construction T is kept for the EF-095 control and CTLP proves the two agree at tap 0.
- **Fresh worker per run is a Spin2 cog (COGSPIN)**, as in the EF-095 rig, with inline PASM for the capture, not a COGINIT PASM image as in the PP model.

## 11. Open risks for the reviewer

1. The model fixes the offset at 2 (EF-095, tap 0). If taps > 0 carry a different constant offset k, cells whose D is pushed outside [0, 2^T) read OUT OF BAND even though the lags follow a coherent shifted sawtooth. The BAND lines carry the measured min/max per tap and length, but by §1.5.3 a fix would mean re-running, not reinterpreting.
2. LONG and DEF predictions at taps ≥ 8 use eStar = e mod 128 mapped into −64..63. Since round 1 this premise is tested in-run at tap 10 (PREMISE line); taps 14, 19, 22 are predicted only when it HOLDS. Tap 10 itself cannot test e mod 2048 or higher, so the premise is "e mod 1024 = eStar", which is what taps 14–22 need only if e is small; the physical argument (a pipeline offset of a few clocks) carries the rest and is not sourced.
3. The 32-pin N4 capture reads P8–P31 and P48–P63. Input only, no configuration. Ruled by the arbiter (round 1): a verdict may ask only whether such a lane carries one of the rig's codes; nothing else on those lanes is reported or judged (§3, header).
4. AF reads the filters "as found at program start". The boot ROM or loader could set filters (no source says either way); AF DIFFERS would then be a loader fact, not a reset fact. The wording carries that limit.
5. The hang limits and the 15 s run time are computed, not timed on silicon.
6. Spin2 locals are initialised explicitly everywhere they are accumulated; analysis loops are guarded so that a zero count never runs a `repeat 0 to -1` (which counts down in Spin2). Worth a reviewer's second look at `v_ladder`, `v_model_cells`, `v_ctlt3`, which iterate edges only after CAR guarantees at least 2.
7. Rise and fall are judged by one model. If they differ by a constant, the tap reads e VARIES (pre-registered), and the per-edge lags on the RAW lines show the split.
8. Not measured (header NOT MEASURED): taps 8, 9, 11–13, 15–18, 20, 21, 23–31; other lengths at taps 10, 14; filt1–3 at taps other than 0, 3 and their Table 30 tap; B-input filtering; filters on a pin running a smart-pin mode; the lane order of the undriven pins.

## 12. Round-1 changes (review `pn-review-1.md`; arbiter ruling)

Each finding was checked against the code before it was changed. None is rejected. Line numbers are in the round-1 build (28,246 bytes); the inline PASM is unchanged, long for long (only moved in the hub image).

| Finding | Verified in code | Decision | Change |
|---|---|---|---|
| B1 LAD/MODEL print before CTLT3 and without SEL filt0 | yes: `report` called `v_ladder` before `v_ctlt3`; `v_ladder` checked only `timed_ok` | accepted | `ctlt3Ok := v_ctlt3()` moved before the ladder (:1238); new `lad_ok()` (:1557) = `timed_ok and ctlt3Ok and selOk[0]` gates every LAD line (:1712) and the MODEL line, so `modelOk` stays FALSE when a gate failed; PREMISE and LONG use `lad_ok` too. Every gate is now judged before any reading prints. |
| SF1 AF filt1–3 not gated by CTLT3 | yes: `v_af` checked `timed_ok` and `selOk[r]` only | accepted (the header is the binding statement) | `(r > 0 and not ctlt3Ok)` added to the AF gate. |
| SF2 CTLT3 fails a rise/fall difference | yes: one value for all edges of a construction-T run | accepted | S split into S_rise and S_fall by REF edge direction (`set_add`, `in_set`, `sSet[4]`); each run needs one rise value in S_rise and one fall value in S_fall; 37 in either. |
| SF3 e in −64..63 untested; DIFFERS under two hypotheses | yes: `eStar` used with no in-run check | accepted, option (b) plus the (a) label | `fit_count` tries the eight candidates eStar + 128m at tap 10 (K = 8); `v_prem` prints PREMISE HOLDS / FAILS (only e = x mod 1024 fits) / NOT ESTABLISHED / NOT TESTED / NO READING / WITHHELD; `premOk` gates taps 14, 19, 22 (NO PREDICTION otherwise); tap 10 prints AGREES (e = eStar) / AGREES AT e = x, NOT eStar / DIFFERS AT EVERY e = eAll mod 128; the tap-14/19/22 DIFFERS label names the premise; every model cell line prints lag − (N−1)·2^T − 2 per edge. The label says "e = eStar mod 1024 shown at tap 10", not "confirmed": tap 10 cannot see e mod 2048. |
| SF4 1-pin %110/%111 print WRAP on absence | yes: `match` passed an undriven lane on any non-code token; `st2` counted c vs x as equal | accepted | `match` also returns `nexp`, the judged lanes the hypothesis gives to a driven pin; `n4_reading` reads a hypothesis as holding only with `nexp > 0`; new reading LOW EXCLUDED - NO DRIVEN PIN AT ANY OFFSET (base + offset not testable: P48..P63 undriven); the 1-pin/32-pin comparison counts only offsets with a rig code on either side, else NOT COMPARED (no driven pin). |
| N1 passive read | — | arbiter ruling applied | Header (PINS) states it: a verdict may ask only whether a P8–P31/P48–P63 lane carries one of the rig's codes. The lane maps now print `-` for every non-code lane (the CONST/MIXED split is no longer printed). RAW lines keep the whole words for re-derivation. |
| N2 NOT SEPARABLE unreachable | yes | accepted | kept in code, marked unreachable in the header and §5. |
| N3 PLAN and SEL WITHHELD not listed | yes | accepted | added to the header lists and §5. |
| N4 DJNZ unit | yes: the 9-bit field is −8 instructions | accepted | header OPCODES and §7.6 corrected. |
| N8 served-claim scope | — | accepted | NOT MEASURED gains "filt1..filt3 at taps other than 0, 3 and their Table 30 tap". |
| N9 AF tolerance wording | yes: code allows 2K − 1 | accepted | header now says "within 2K − 1 clocks, that is 0 or one sample". |
| N5, N6, N7 | — | no change needed | — |

Additional, found while applying them: N4CTL now also requires `nexp > 0` for each control group (always true for %000..%100 and 1-pin %000/%100, so it changes nothing in a good run, but a control cannot pass on absence).

### Hand traces (round 1)

- **B1, ordering, CTLT3 fails.** CTLT, NIB, CTLP pass; SEL filt0 passes; a construction-T tap-3 run reads rise 45 (not in S_rise = 34..41). `v_ctlt3` sets FALSE (:1831) at :1238, and the log prints `RIG FAIL CTLT3` under N1 GATES, before `--- N1 TAP LADDER`. In `v_ladder`, `lad_ok()` is FALSE: every tap prints `LAD tap T: … WITHHELD (a gate over the tap ladder failed …)`, `lagSt = 3`, then `MODEL taps 1..7: WITHHELD`, and `modelOk` stays FALSE. Then PREMISE WITHHELD, LONG WITHHELD, T3 WITHHELD, DEF filt1–3 WITHHELD, AF filt1–3 WITHHELD; DEF filt0 and AF filt0 (tap 0) still read. The BAND lines still print (printed, not judged).
- **B1, SEL filt0 fails** (both SEL r = 0 runs read 9): `selOk[0]` FALSE, so `lad_ok()` FALSE; the same LAD/MODEL WITHHELD lines; T3 for filt1–3 WITHHELD (it checks `selOk[0]`).
- **B1, all gates pass:** `lad_ok()` TRUE; the LAD/MODEL readings print as in §8.
- **SF2.** S_rise = 34..41, S_fall = 35..42. Construction-T run rise 37, 37, 37, 37, 37; fall 38 ×5 → `vr` 37 ∈ S_rise, `vf` 38 ∈ S_fall → passes (the old code printed RIG FAIL). In the ladder the fall edges imply e one higher → `LAD tap 3: e VARIES` (pre-registered). A run with rises 37, 37, 38 → FALSE. 37 in neither set → FALSE.
- **SF3, true e = 130, eAll = 2.** eStar = 2. Tap 10, L0 (N 2, P 1024), φ 256: prediction at eStar = 1024 + ((2 − 256) mod 1024) + 2 = 1,796; the lag follows e = 130: 1024 + 898 + 2 = 1,924 (measured within 8). eStar is off by 128 > K = 8; candidate m = 1 (130) fits; the others are off by a multiple of 128 → `nPrime` 1, `st0` 1 → `PREMISE … FAILS: only e = 130 mod 1024 fits, NOT eStar`; `premOk` FALSE; LONG tap 10 `AGREES AT e = 130 mod 1024, NOT eStar - the e premise fails`; LONG tap 14 and DEF filt2/filt3 `NO PREDICTION (the e premise was not established at tap 10)`. With true e = 2: only m = 0 fits → HOLDS, and taps 14/19/22 are judged at eStar. With a lag of 1,500 at every φ: no candidate fits → NOT ESTABLISHED; tap 10 `DIFFERS AT EVERY e = eAll mod 128`.
- **SF4, the undriven case (1-pin %110, hardware WRAP).** Offsets 0–7 read P48–P55, which are undriven → `tok1` = "-" at all eight. `match(6, 3, H_WRAP, 8)`: every expected pin is non-free, no token is a rig code → (st 0, nexp 0). `match(6, 3, H_LOW, 8)`: expects P0–P7 at offsets 0–7, sees "-" → (1, 8). `n4_reading(0, 0, 1, 8)` → `LOW EXCLUDED - NO DRIVEN PIN AT ANY OFFSET (base + offset not testable: P48..P63 undriven)`. 32-pin lanes 0–7 of %110 are "-" too → `ncmp` 0 → `NOT COMPARED (no driven pin at any offset, in either capture)`. The old code printed `WRAP` and `OFFSET k = 32-PIN LANE k`. A different mapping that sends the offsets to P8–P15 (also undriven) prints exactly the same LOW EXCLUDED line: no claim about which undriven pin is there.
- **SF4, hardware LOW (1-pin %110).** Offsets read P0–P7 → WRAP sees a rig code where it expects an undriven pin → (1, 0); LOW (0, 8) → `LOW SEGMENT FIRST`; 32-pin lanes 0–7 also P0–P7 → `ncmp` 8, all equal → `OFFSET k = 32-PIN LANE k (at the 8 offsets carrying a driven pin)`.
- **SF4, 1-pin %101.** WRAP expects P40–P47 (nexp 8), LOW expects P0–P7 (nexp 8): either reading is positive, as before.
- **SF1.** AF filt2 with `ctlt3Ok` FALSE → `WITHHELD`; AF filt0 unaffected (tap 0).

## 13. Round-2 changes (review `pn-review-2.md`; arbiter on NC)

Checked against the code first. The worker, the inline PASM and the pins are unchanged (the `cap_timed` block sits at the same hub offsets as in the round-1 build: `$0730`, `$0790`, `$07A0` in the dump). Line numbers in §4 are regenerated for this build.

| Finding | Verified in code | Decision | Change |
|---|---|---|---|
| SF-A a cell without a reading makes "every e" readings false | yes: `cells_fit` returns 2 when a cell fails CAR and no readable cell differs; `fit_count` counted a candidate only on 0, so `nfit` 0 printed DIFFERS AT EVERY e / NOT ESTABLISHED | accepted | `fit_count` also returns `nref`, the candidates whose result is 1 (a cell with a reading refutes them). LONG tap 10 prints DIFFERS AT EVERY e only when `nref == 8`, else NO READING (naming how many of 8 are unrefuted). PREMISE prints NOT ESTABLISHED only when `nref == 8`, else NO READING; it also gains an explicit SEVERAL e FIT branch (unreachable). The PREMISE line now prints `nref`. |
| NB DEF filt1–3 gives the wrong reason when SEL filt0 failed | yes: the DEF gate used `ctlt3Ok`, not `selOk[0]` | accepted | the DEF gate for taps > 0 uses `lad_ok()`: DEF filt1–3 print WITHHELD. |
| NA PREMISE HOLDS overstates | yes: the line said "e in -64..63 … HOLDS (only e = eStar fits)" | accepted | HOLDS now reads "HOLDS (e = eStar mod 1024 at tap 10; e in -64..63 is taken beyond that)"; header and §5 say "never measured". |
| NC `u` on the lane maps | — | arbiter: within the ruling | header legend and the printed map legend say `u` means "the code question cannot be answered on that lane", never a property of a pin, and it can only move a verdict toward NO READING. |
| ND (`st2`: rig code against `u` counts as DIFFERS) | yes | not changed (not asked; rare, fails toward DIFFERS with the map printed) | — |

### Hand traces (round 2)

- **SF-A, the review's record.** True e = 130, eAll = 2, so eStar = 2. Tap 10 at 2 flip-flops (N 2, P 1024, K 8), cells φ = 256, 512, 768; the φ = 512 cell fails CAR.
  - Lags (true e): φ 256 → 1024 + ((130 − 256) mod 1024) + 2 = 1,924; φ 768 → 1024 + 386 + 2 = 1,412.
  - m = 0 (e = 2): predictions 1,796 and 1,284, both off by 128 ≥ 8 → `nd` 2, `nnr` 1 → st 1 (refuted).
  - m = 1 (e = 130): both readable cells agree, `nnr` 1 → st 2 (neither fits nor refuted).
  - m = 2..7: off by a multiple of 128 → st 1.
  - So `nfit` 0, `nref` 7. `v_long(10, 0)`: st at eStar is 1; `nfit` is not 1 or > 1; `nref` ≠ 8 → `NO READING (no candidate fits every cell, but 1 of 8 are refuted by no cell with a reading)`. Before the fix it printed `DIFFERS AT EVERY e = eAll mod 128`.
  - `v_prem` (both lengths; take the L3 cells all readable and following e = 130): `st0` 1, `nPrime` 0, `nref` 7 → `NO READING (no candidate fits every cell; a cell without a reading leaves some unrefuted)`; `premOk` FALSE → taps 14, 19, 22 print NO PREDICTION. Before: `NOT ESTABLISHED (no single e fits tap 10)`.
- **SF-A controls.** The same record with the φ = 512 cell readable: m = 1 st 0 → `nfit` 1 → LONG `AGREES AT e = 130 mod 1024, NOT eStar`, PREMISE `FAILS: only e = 130 mod 1024 fits`. A lag of 1,500 at every φ, every cell readable: all eight candidates st 1 → `nref` 8 → LONG `DIFFERS AT EVERY e = eAll mod 128`, PREMISE `NOT ESTABLISHED`. True e = 2, every cell readable: m = 0 st 0, the rest st 1 → `HOLDS (e = eStar mod 1024 at tap 10; …)`.
- **NB.** SEL filt0 fails (both runs lag 9), CTLT3 passes: `lad_ok()` FALSE → DEF filt1 (tap 5), filt2, filt3 print `WITHHELD`. Before: `NO PREDICTION (the model did not hold at taps 1..7)`. DEF filt0 (tap 0) still reads.
