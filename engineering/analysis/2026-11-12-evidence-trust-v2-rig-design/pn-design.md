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

## §V4 — Visit-4 long-tap amendment

**Goal (Stephen, 2026-11-13).** Re-run the filter-lag capture so taps 10, 14, 19, 22 get a verdict, and collect every combination the run can cheaply reach. Every printed observable has a pre-registered reading.

**Why a re-run.** Visit 2 printed `MODEL taps 1..7: INCONSISTENT ACROSS TAPS` (EF-225). That pre-registered branch switched every model reading above tap 7 to NO PREDICTION (`pn-analysis.md` §3.2, `pn-second-read.md` A3). Both readers then fitted the same cross-tap form after the run (`pn-analysis.md` §3.4, `pn-second-read.md` A2, RESULTS.md *Unexplained observations*). This build pre-registers that form. Its one constant c is fixed in the same load by filt0 at taps 1..7.

**Build.** Same file, edited in place: `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pn-filter-lag-wrap-order.spin2`.
- `pnut-ts -d` v1.55.12, exit 0, **28,454 bytes**, SHA-256 `e586d0486f37ae38e1c296566952ab6667918b384030520a66e0d7e1bceec770`. The in-place build and a `-d -l` build of a scratch copy are byte-identical. This is the build after review round 2 (V4.11).
- Superseded builds:
  - 25,774 bytes, `446ee250…0b8e`: half the Visit-2 settle.
  - 25,778 bytes, `4d1ec240…7795`: the settle restored; reviewed in round 1.
  - 28,246 bytes, `398bd27a…31e5`: after round 1; reviewed in round 2.
- Listing: OBJ 19,228 bytes, VAR 397,468 bytes (1,600 records × 61 longs, plus the rest).
  - The loaded image (28,454 bytes, interpreter included) plus VAR is 425,922 bytes.
  - That leaves about 82 KB below the debugger's `$7C000` (507,904) for cog 0's stack.
  - The worker stack is in VAR, and cog 0 does not recurse.
- 2 DEBUG records, 8 of 10,746 bytes of DEBUG data. CLKMODE `$010009FB`.
- Plan, run-time and trace script: `engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pn-v4-plan.py` (`python3 -I`).
- The file name keeps "wrap-order" (Sacred Rule 5: no renaming). The N4 arm is no longer in the program.

### V4.1 The model, and the frame of the phase

For tap T ≥ 1, P = 2^T and N = 2, 3, 5 or 8 flip-flops:

  **lag = (N − 1)·P + ((P/2 − c − ψ) mod P) + 2**

| Term | Definition (as coded) |
|---|---|
| lag | (FX edge sample − REF edge sample) · K in one capture (`lagk`). K = 1 at taps 0..7 and 2^(T−7) above, so P/K = 128 |
| ψ | g mod P (`psi_of`). g is the value of a GETCT executed from cog RAM as the instruction right after the DRVH (`getct gr`, `$FD63_D61A`, directly after `DRVH #32`). The worker records g for the last rise of each capture. All edges of a cell share ψ: they are H apart, H is a multiple of P, and CAR checks every REF interval = H/K. The model takes ψ from the rise for both edges |
| gf | the GETCT right after the DRVL (`getct phi`, `$FD63_C81A`, directly after `DRVL #32`). `phi` is dead after `add t, phi`, and its register comes back to the method at END (`inline_pasm.yaml`:163, :303). `cap_timed` stores it in `R_GF`. FALL FRAME judges gf − (fall target) against δ, so the agent-facing claim that `drvl #pin / getct x` is in the rise's frame is measured, not assumed |
| c | one integer for every tap, length, filter and edge direction. filt0 at taps 1..7, every phase at one sample per clock, gives c mod 2^T per tap; the taps must agree, which fixes c mod 128; c is taken in −64..63 (`fit_ladder`, gate CFIX) |
| δ | g − (CT target of the WAITCT1 before that DRVH) (`dlt_of`); one value in every timed run (gate GPH). φ = target mod P is the rig's schedule, and c + δ is c in that target frame |

- **Why ψ, not φ or "the CT at which OUT changed".** No instruction can read the CT at which OUT changes. A GETCT in the next instruction slot can be read, and an agent can write the same two instructions (`drvh #pin` / `getct x`) and apply the formula to x. φ is the rig's internal WAITCT1 target; it includes the WAITCT1 release and the DRVH, so it is not portable.
- **Expected values (not a verdict reference).**
  - Visit 2's fit was c = −10 in the analysis's sign convention (`+ c`), which is **c = +10** in this sign convention (`− c`), in the target frame.
  - The timed code before the DRVH is unchanged. The GETCT comes after the DRVH, so it moves nothing the pin sees.
  - So the expected values are c + δ = 10 and c = 10 − δ.
  - No reading compares against 10. A comparison with Visit 2 is left to the analysis.
- **Applicability (header).** The model applies to a clock-aligned source: an edge the cog makes with DRVH/DRVL at a CT it can read. For any other edge, only the band (N−1)·P + 2 .. N·P + 1 applies.
  - ψ was measured with the DRVH/DRVL and the GETCT executing from cog RAM, the GETCT as the very next instruction.
  - Hub execution, Spin2 `pinhigh()`/`getct()`, and a GETCT that is not the next instruction are not covered. They are in the header's NOT MEASURED list and carry into the EF's Applicability.
- **Tap 0** is N + 1 (EF-095), held by CTLT and CTLP. The formula is stated for T ≥ 1.

### V4.2 What the cells separate

- **Quantisation bound.** The measured lag is K·(j_FX − j_REF). Each j is the index of the first sample at or after the edge. For any alignment of the sample grid, |measured − true lag| < K. FITS therefore uses |lag − model| < K, which is exact at K = 1. `pn-v4-plan.py` checks this with quantised values at grid offsets 0 to 7.
- **The wrap pair.** Phase index 8 sits at φ = (P/2 − x) mod P and index 9 one clock later. Here x = c + δ, taken from the LAD records before the first tap-8 run (`plan_wrap`). With c fixed, ψ is P/2 − c at index 8 (model D = 0, the least lag) and P/2 − c + 1 at index 9 (D = P − 1, the greatest).
  - Suppose the true constant at tap T is c + d, with d in (−P/2, P/2).
  - For d > 0, index 8 moves by about P − d, and index 9 by about −d.
  - For d < 0, index 9 moves by about −(P − |d|), and index 8 by about |d|.
  - The large move is at least P/2 = 64K, far beyond one sample. The small move is within one sample when |d| < K, up to the one sample of quantisation (V4.2's bound). So the small one may or may not be off; the large one always is.
  - So FITS fixes c to the clock at every tap ≥ 8, and that includes c ± 128 (review round 1, trace 2: index 8 fits only if d mod P is in {0, −1, …, −(2K−1)}, index 9 only if it is in {0, …, 2K−1}).
  - This replaces Visit 2's PREMISE test, which could only see e mod 1024 at tap 10.
- **The c window.** c is taken in −64..63 from c mod 128. The two other values that share c mod 128 and lie within ±128, c + 128 and c − 128, are pre-registered (N10).
  - When a set reads OTHER and every cell has a reading, `v_fit` re-judges every cell at c + 128 and at c − 128 (`cell_fits`).
  - If either fits every cell, it prints `OTHER - FITS THE MODEL AT c ± 128 INSTEAD (c lies outside -64..63 …)`.
  - At tap 8 the two are one value mod 256, so c + 128 is the one named.

| Alternative | What the run shows | Reading |
|---|---|---|
| No P/2 term: one offset for all taps, the reading of SD:2780 that EF-225 found does not hold at taps 1..7 | every cell at taps ≥ 8 is off by about P/2 (tap 22, 8 ff: +2,064,392 or −2,129,912 at the spread phases; `pn-v4-plan.py`) | OTHER |
| c at tap T is c + d, d ≠ 0 (c ± 1, c ± 128 …) | the wrap pair, at tap 22 (`pn-v4-plan.py` at grid offset 3): c + 1 → index 8 off by +4,194,302, index 9 −1 (fits); c − 1 → index 9 off by −4,194,305, index 8 −2 (fits); c + 128 → index 8 off by +4,161,534, while index 9 is −128 plus up to one sample of quantisation (−32,769 at offset 3, so just past K; at other offsets it can be inside K, and at taps ≥ 15, K ≥ 256 > 128); c − 128 → index 9 off by −4,194,305 | OTHER, or OTHER - FITS AT c ± 128 |
| Period other than P, or no phase dependence | the eight spread phases j·P/8 | OTHER |
| Length term other than (N − 1)·P | all four lengths at taps 10, 14, 19, 22 | OTHER |
| filt1..filt3 unlike filt0 | FT exact at taps 1, 2, 4..7; LONG filt r against the model and against filt0's cell | DIFFERS / OTHER |
| Filter not settled before the capture (settle 2·(N+2)·P, as Visit 2; V4.6) | an extra FX edge | CAR → NO READING, never a reading |
| Set-up slip in a condition word (the P-M class) | HUBSET / WRPIN / NCO word decoded against the cell | RIG FAIL CW |

### V4.3 Cells (1586 runs; `pn-v4-plan.py` rebuilds the count from the same loops)

| Group | Cells | Purpose |
|---|---|---|
| CTLT | construction T: unfiltered ×3; filt0 L0..L3 tap 0 ×3; filt0 L2 tap 3 ×3 (18) | EF-095 control, CTLT3 |
| NIB | construction P unfiltered, xlead + 0..3 (4) | edge follows its CT target; low nibble first |
| CTLP | construction P: unfiltered ×2; filt0 L0..L3 tap 0 ×2 (10) | construction P reproduces EF-095 |
| SEL | filter r at L0 T0, the others L3 T0, `%1rr`, ×2 (8) | `%1rr` reads filter r; HUBSET RR/LL land |
| LAD | filt0, **every phase**: taps 1..4 at L0..L3 (120), taps 5..7 at L0 and L3 (448) (568) | fixes c (CFIX); BAND at every phase, which fills EF-225's "taps 5–7, phases other than the eleven" |
| FT | filt1..filt3 × taps 1, 2, 4, 5, 6, 7 × L0, L3; every phase at taps 1, 2, eight phases j·P/8 at taps 4..7 (228) | EF-226 extended beyond taps 0 and 3, cell for cell against LAD |
| SWEEP | filt0 L0, taps 8, 9, 11, 12, 13, 15, 16, 17, 18, 20, 21 × 10 phases (110) | the model at every tap 8..22 not in LONG |
| LONG | filt0..filt3 × L0..L3 × taps 10, 14, 19, 22 × 10 phases (640) | the target: every filter, length and edge at the long taps; filt2 L2 T19 and filt3 L3 T22 are their Table 30 settings |

- Every cell has both edge directions: 2 rises and 2 falls at taps 0..7, 1 rise and 1 fall above.
- **Order:** controls → LAD → FT → `plan_wrap` (prints the WRAP PLAN line) → SWEEP → LONG taps 10, 14, 19 → **INTERIM REPORT** → LONG tap 22 → **FINAL REPORT**.
- **RAW lines stream.** Each RAW line prints as its run ends, so a session lost at tap 22 still keeps everything before it.
- **The interim report** protects the verdicts as well (N2). `report(FALSE)`, called from `run_n1` before the first tap-22 run:
  - judges every gate, then every reading, over the runs made so far;
  - skips only tap 22's two LONG lines;
  - is gated exactly as the final report.
  - The final report (`report(TRUE)`) repeats everything over all 1,586 runs and supersedes it.
  - The interim report is the record only when a session is lost during the tap-22 runs.

**Kept, and why.**
- CFG and CERT (pins).
- CTLT, NIB, CTLP: construction P and the 4-pin decode, which every cell uses.
- SEL: every filt1..3 reading needs `%1rr` → filter r.
- CTLT3: ties construction P to EF-095's construction above tap 0, which every tap > 0 reading needs.

**Dropped, and why.** All accepted, and none is a control for the long-tap arm:
- N4 (EF-228).
- AF and DEF (EF-227). AF must precede every HUBSET, and the Table 30 settings at taps 19 and 22 are still measured inside LONG with explicit HUBSET.
- ID and T3 (EF-226; SEL stays as the selection control).
- PREMISE, replaced by the wrap pair.
- LAD L1 and L2 at taps 5..7. EF-225 has them at eleven phases, and the length term is tested at all four lengths at the long taps.

### V4.4 Gates (TRUE/FALSE assignments, line numbers in this build)

| Flag | TRUE | FALSE | Effect when FALSE |
|---|---|---|---|
| `cfgOk` (CFG) | `check_words` :1058 | :1060, :1062, :1064, :1066, :1068, :1070 | RIG FAIL CFG, nothing runs |
| `certDone` | `launch` :658 (via `run_cert` :634) | :427, `launch` :651 | RIG FAIL CERT, nothing else runs |
| CAR (`car`, per run) | :1292 | :1294, :1296, :1299, :1302, :1307, :1312, :1314, :1317, :1320, :1322 | that cell NO READING |
| CW (`cw_ok` per run; `cwOk`) | :1339; `v_cw` :1510 | :1346, :1348, :1351, :1353, :1359, :1363, :1365; :1510 | every reading WITHHELD (`timed_ok`) |
| `ctltOk` (CTLT) | `v_ctlt` :1534 | :1544, :1546 | every reading WITHHELD |
| `nibOk` (NIB) | `v_nib` :1563 | :1566, :1568, :1572, :1574, :1578 | every construction-P reading WITHHELD |
| `ctlpOk` (CTLP) | `v_ctlp` :1594 | :1604, :1606 | every construction-P reading WITHHELD |
| `selOk[r]` (SEL) | `v_sel` :1675 | :1655 | filter r's readings WITHHELD; SEL filt0 also LAD, BAND, MODEL, CFIX, FT and every comparison with filt0 |
| `ctlt3Ok` (CTLT3) | `v_ctlt3` :1711 | :1730, :1736, :1747, :1752, :1754, :1767, :1769 | every reading for taps > 0 WITHHELD |
| `gphOk` (GPH) | `v_gph` :1816 | :1816 | every model reading WITHHELD (`lad_ok`); FALL FRAME WITHHELD |
| `cwSrc` (wrap plan) | `plan_wrap` :537 | :429, :540 | CFIX fails |
| `lagSt[t]` | 0 :2049 | 1 :2045 (out of band or c varies) · 2 :2047 (CAR failed, or `lagCells[t]` ≠ the planned `lad_nl(t)·2^t`, N11) | MODEL FAILS / NO READING |
| `modelSt` | 0 :2072 | 1 :2070 · 2 :2066 · 3 :2068 | CFIX fails unless 0 |
| `cfixOk` (CFIX) | `v_cfix` :2084 | :2084 | every SWEEP/LONG model reading WITHHELD |
| `bInterim` (line prefix) | `report` :1131 (interim pass) | :430, `report` :1204 | — (every line of the interim pass starts `INTERIM `) |

- **Composite gates:**
  - `timed_ok` (:1615) = CFG ∧ CW ∧ CTLT ∧ NIB ∧ CTLP. It also gates XINIT FRAME and SRC VS REF.
  - `lad_ok` (:1621) = `timed_ok` ∧ CTLT3 ∧ SEL filt0 ∧ GPH. It gates BAND, LAD, MODEL and CFIX.
  - `cmp_ok(r)` (:1627) = `timed_ok` ∧ CTLT3 ∧ SEL filt0 ∧ SEL r. It gates FT and LONG vs filt0; neither needs c.
  - `v_fit` gates on `lad_ok` ∧ CFIX ∧ SEL r. FALL FRAME gates on `timed_ok` ∧ GPH.
- **Order in `report`.** CW, CTLT, NIB, CTLP, SEL ×4, CTLT3, GPH, `fit_ladder`, CFIX (:1146–:1155), and only then the first reading (XINIT FRAME, FALL FRAME, SRC VS REF, then the ladder). The order is the same in the interim and the final report.
- **What CFIX checks.**
  - The ladder holds under its gates.
  - The wrap pair was planned at x = c + δ.
  - `plan_wrap` runs `fit_ladder` on the same LAD records without gates. CFIX re-checks that its x equals `cStar + deltaV`, so the plan's reference is checked in-run.
  - The third branch ("planned at x ≠ c + δ") is a code-consistency check, not a silicon outcome, and it is unreachable when the other two conditions hold (N5). With GPH passed, every δ is equal, so `plan_wrap`'s `dl` = `deltaV`; with `modelSt` = 0 at report time, the same LAD records gave 0 at plan time. The source comment says so.

### V4.5 Pre-registered readings

NO READING always means that a cell of the set has no usable capture (CAR failed, the run hung, or the cell is missing from the plan) and no readable cell decides the reading. It says nothing about the model there. WITHHELD always means that a gate the reading depends on failed. Anything else prints OTHER or DIFFERS with the raw values.

| Line | Readings |
|---|---|
| CW / GPH / CFIX | PASSED \| RIG FAIL |
| CTLT, CTLP, CTLT3 / NIB | REPRODUCED / PASSED \| RIG FAIL (as Visit 2) |
| XINIT FRAME (`v_xinit`; tr − tx − xlead over every construction-P run with CAR; gates nothing) | ONE VALUE v CLOCKS IN EVERY RUN \| VARIES (min..max) \| NO READING \| WITHHELD. Visit 2's analysis found `tr − tx` = 64·K + xs − 6 in every row (`pn-analysis.md`:23), so v = −6 is the expected value |
| FALL FRAME (`v_fall`; gf − (tr + 2H(np−1) + H) against GPH's δ; gates nothing) | SAME FRAME AS THE RISE (one value, = δ) \| DIFFERS FROM THE RISE (min..max) \| NO READING \| WITHHELD |
| SRC VS REF (`v_srcref`; SRC own-IN sample − REF sample on every edge of every K = 1 construction-P run with CAR; gates nothing) | SAME SAMPLE ON EVERY EDGE (relative routing adds no clock) \| ONE OTHER VALUE v SAMPLES ON EVERY EDGE \| VARIES (min..max) \| OTHER (new levels differ on n edges) \| NO READING \| WITHHELD. Visit-2 RAW rows show SRC = REF edge for edge (e.g. #2: 143 462 783 1102 on both) |
| SEL r | SELECTS FILT r \| READS ANOTHER FILTER (lag 9) \| OTHER \| NO READING \| WITHHELD |
| BAND T N (every LAD tap and length; all 2^T phases) | FILLS THE BAND (least (N−1)·2^T + 2, greatest N·2^T + 1) \| PART OF THE BAND \| OUTSIDE THE BAND \| NO READING \| WITHHELD. This is the Visit-2 "printed, not judged" line, now judged. |
| LAD T | MODEL HOLDS, c = x mod 2^T \| OUT OF BAND (n edges) \| c VARIES (n edges) \| NO READING \| WITHHELD |
| MODEL taps 1..7 | HOLDS FOR TAPS 1..7, c = x (c mod 128, −64..63, both frames printed) \| INCONSISTENT ACROSS TAPS \| FAILS \| NO READING \| WITHHELD |
| FT r T | SAME AS FILT0 AT TAP T (every cell, edge for edge) \| DIFFERS (n cells) \| NO READING \| WITHHELD |
| SWEEP T; LONG T filt r | **FITS THE MODEL** (every edge of every cell within one sample, the wrap pair included; largest \|lag − model\| printed) \| **OTHER - FITS THE MODEL AT c + 128 INSTEAD** \| **OTHER - FITS THE MODEL AT c − 128 INSTEAD** (c lies outside −64..63; tried only when cells are off and every cell has a reading) \| **OTHER** (each off cell printed with L, φ, index, ψ, lag, model, lag − model) \| NO READING \| WITHHELD |
| LONG T filt r vs filt0 | SAME AS FILT0 WITHIN ONE SAMPLE (\|lag r − lag filt0\| ≤ K on every edge) \| DIFFERS (each cell printed) \| NO READING \| WITHHELD |

- **Ordering.** A set with any off or differing cell prints OTHER or DIFFERS even when other cells have no reading. A NO READING cell never counts toward FITS, SAME or HOLDS.
- **Repeat-class rule.** Two quantised lags of one cell type are compared by class: within one sample, ≤ K. FT and the K = 1 ladder compare exactly, because at one sample per clock the lag is an exact integer with no quantisation: NIB and CTLP prove that every edge lands on its clock.
- **Every RAW field and what judges it** (B1):

  | RAW field | Judged by |
  |---|---|
  | cell identity: group, f, L, T, ph, i, K, xs, r | the plan; CW and CAR read them |
  | `hw`, `fx`, `nco` | CW |
  | `done`, `bytes`, `late`, `pad`, `null`, `tr&(P-1)`, the ref and fx edges and counts | CAR |
  | `src` count (construction P) and edges (construction P at K = 1 only) | CAR (the count) and SRC VS REF (the edges). At K > 1 the line prints the count alone (R2-B1). Construction-T lines print no `src`: P32 is a smart pin there, and its own-IN lane is not judged |
  | `tr-tx-xl` | XINIT FRAME |
  | `g-tr` | GPH |
  | `gf-tf` | FALL FRAME |
  | `psi`, `lag` | the model readings |
  | `CAR ok/FAIL`, `CW ok/FAIL` | the gates |

  Under V4.2's bound the grid offset cannot change a reading, so XINIT FRAME is a determinism observation and gates nothing.
- **Interim and final.** Every gate and reading line prints in both reports (tap 22's LONG lines only in the final). Every interim line starts with `INTERIM ` (R2-N3), so the two can never be confused. The final supersedes the interim. The interim one is the record only for a session lost during the tap-22 runs, and a reader who uses it says so.
- **c ± 128 sub-reading** (R2-N1). It fixes c ± 128 only to one sample, not to the clock, because the wrap pair sits at the ladder's c. The reading text says so.
- **Truncated lines** (N1). `LB_N` is 640; a line that would be longer ends in `~` (`lc`). The readings read the records, never the printed lines.
- **What a FITS at tap T ≥ 8 establishes:**
  - the lag at the eight spread phases within K clocks;
  - c at tap T equals the taps-1..7 c to the clock;
  - both edge directions;
  - for LONG, all four lengths and that filter.

### V4.6 Run time, hang limits, trims

**Estimate.** `pn-v4-plan.py` estimates run time, not silicon timing. A short run costs 14.5 ms: Visit-2's measured rate of about 10.6 ms per short run, plus about 3.9 ms for the streamed RAW line (Visit-2 log timestamps). A long run adds 2·(N + 2)·P of settle (Visit 2's setting, restored by the arbiter's ruling), about P of wait to the XINIT target, and (2N + 3)·P + 192K of capture.

| Arm | s |
|---|---|
| CTLT + NIB + CTLP + SEL | 0.6 |
| LAD | 8.2 |
| FT | 3.3 |
| SWEEP | 4.8 |
| LONG tap 10 / 14 / 19 / 22 | 2.3 / 2.7 / 13.9 / **94.6** |
| **Runs total** | **130** |

- **Reports.** Two passes, each roughly 5–10 s (estimate; the comparisons with filt0 use `find`, which scans up to the matched run):
  - the interim report before tap 22, about 115 lines;
  - the final report, about 125 lines.
  - `pn-v4-plan.py` does not model them.
- **Expected end:** about 150 s after the load.
- **Session size, for the run sheet.** About **1,950 lines and 530 KB** of log (review round 2, by hand from the report routines): 1,586 RAW + about 160 interim + about 175 final + about 20 header and banner lines, at about 270 bytes a line. That is against Visit 2's 628 lines and 133 KB. The largest log of this campaign so far is 266 KB. Review round 1 (Q3) found no link risk: about 25 KB/s at peak, against 2 Mbaud.
- **Hang limits:**
  - Per run (computed in `leg`): 300 ms + 2·(settle + 2P + xlead + capture). That is 300 ms at taps 0..7 and 2,102 ms for tap 22, 8 flip-flops; the longest run is about 0.9 s (`pn-v4-plan.py`, LONGEST and LIMIT lines).
  - A run over its limit is stopped, prints `HUNG`, reads NO READING, and the session continues.
  - **Operator: the only stop rule is no new line for 10 s** (N3). The longest silence is about 1 s: `plan_wrap`'s ladder fit, one tap-22 run, or the slowest report step.
  - Elapsed time is not a stop rule. A session in which every tap-22 run hit its limit would still finish, at about 160 × 2.1 s for that arm, and must not be cut off.

**What was trimmed, and why:**

| Trim | Saving | Why |
|---|---|---|
| SWEEP at 2 flip-flops only | about 3× SWEEP | the length term is tested at four lengths on the four long taps |
| FT at L0 and L3, eight phases at taps 4..7 | about 400 runs | the extremes of length, and the comparison is cell for cell |
| One pulse (2 edges) at taps ≥ 8 | about 2× long time | as Visit 2; both directions are present |
| Taps 23..31 not run | — | tap 23 costs about 0.5 s per 2-flip-flop cell, and tap 31 is 10.7 s per period |
| N4, AF, DEF, ID, T3, PREMISE, LAD L1/L2 at taps 5..7 | about 160 runs | accepted or replaced (V4.3) |

Nothing at taps 10, 14, 19, 22 was trimmed. All 4 filters × 4 lengths × 10 phases × 2 edges are kept.

**Not trimmed: the settle.** The first build halved the settle to (N + 2)·P, which saved about 22 s at tap 22. The arbiter ruled it back to Visit 2's 2·(N + 2)·P on 2026-11-13. The run is meant to be robust first, and 22 s of bench time costs little against losing the tap-22 arm to unsettled filters. `leg` :619 sets `R_SETTLE = 100 + (2·(N + 2)·2^T)/200` µs, the Visit-2 expression.

### V4.7 Hand traces (judging code; constructed δ = 4, so c = 10 − 4 = 6 in the GETCT frame)

`pn-v4-plan.py` reproduces every number here with the program's formulas (`pred_c`, the implied c of `fit_ladder`, the FITS rule).

**c-fixing cell (LAD).** Visit-2 RAW #112: LAD f0 L0 T3 φ5, lag 15 on 4 edges; N 2, P 8, K 1.
- CAR as Visit 2 (#112).
- `psi_of`: g = tr_last + 4 with tr ≡ 5 mod 8, so ψ = (5 + 4) & 7 = 1.
- `fit_ladder`: d = 15 − 8 − 2 = 5, in 0..7. ck = ((4 − 1) − 5) & 7 = 6. `lagC[3]` = 6.
- The other seven phases come from the formula (Visit 2 logged 12 / 17 / 15 at φ0 / φ3 / φ5, #107 / #110 / #112): lags 12, 11, 10, 17, 16, 15, 14, 13 give ck = 6 at every phase, so `lagMix` = 0.
- With all 32 tap-3 cells in band and CAR ok: `LAD tap 3: … MODEL HOLDS, c = 6 mod 8`. BAND tap 3, 2 flip-flops: lag 10..17 = model band 10..17 over 8 phases → FILLS THE BAND.
- Tap 7, L3 (Visit-2 #324 / #329 / #334, φ 0 / 64 / 127, lags 952 / 1016 / 953): ψ = 4 / 68 / 3, and ck = 6 at each.
- Across taps: `lagC[7]` & 7 = 6 = `lagC[3]` (and likewise every adjacent pair), so `modelSt` 0, `cMod` 6, `cStar` 6.
- `MODEL taps 1..7: HOLDS FOR TAPS 1..7, c = 6 (c mod 128 = 6 …; target frame c + delta = 10)`.
- `v_cfix`: `lad_ok` TRUE; `modelSt` 0; `plan_wrap` saw the same records, so `cwSrc` is TRUE and `cwTr` = 6 + 4 = 10 = `cStar + deltaV` → CFIX PASSED.
- **Repeated-identical record.** Lag 15 at all eight phases. At φ0, ψ = 4 and d = 5, so ck = (4 − 4 − 5) & 7 = 3 ≠ 6 → `lagMix` > 0 → `LAD tap 3: c VARIES` → `modelSt` 2 → MODEL FAILS → RIG FAIL CFIX → every SWEEP/LONG fit line prints `reading: WITHHELD`. FT and LONG vs filt0 still read.
- **Varying-across-taps record.** Tap 4 gives c = 13 mod 16; 13 & 7 = 5 ≠ 6 → INCONSISTENT ACROSS TAPS → RIG FAIL CFIX.
- **Out of band.** A lag of 9 at tap 3, 2 flip-flops: d = −1 → `lagNob` → OUT OF BAND.

**Long-tap cells (LONG T22 filt0 L3, N 8, P 4,194,304, K 32,768).**
- **φ = P/2 (index 4).** Visit-2 raw lag 33,521,664 (AF/DEF #17 / #460, the same setting). ψ = 2,097,156. Model = 7P + ((P/2 − 6 − ψ) & (P − 1)) + 2 = 7P + (P − 10) + 2 = 33,554,424. lag − model = −32,760, and |−32,760| < 32,768 → this cell fits.
  - φ = P/4 gives model 30,408,696 against Visit-2's 30,375,936, and 3P/4 gives 32,505,848 against 32,473,088. Both are −32,760 → fit.
- **Wrap pair.** Index 8: φ = (P/2 − 10) & (P − 1) = 2,097,142, ψ = 2,097,146 = P/2 − 6, D = 0, model 29,360,130.
  - With the REF edge 1 to 7 clocks after a sample instant, the measured value is 29,360,128, so lag − model = −2 → fit.
  - Index 9: φ 2,097,143, model 33,554,433, measured 33,554,432, lag − model = −1 → fit.
- **Reading.** All 40 cells fit → `reading: cells 40, fit 40, off 0, no reading 0, largest |lag - model| 32760 clocks: FITS THE MODEL`.
- **Alternatives:**
  - True c = 7: index 8 lag − model = +4,194,302 → `off cell #… i8 …` line → OTHER.
  - True c = 5: index 9 is off by −4,194,305 → OTHER.
  - No P/2 term: every spread cell is off by +2,064,392 or −2,129,912 → OTHER (`pn-v4-plan.py`).
- **NO READING.** One tap-22 cell HUNG (done ≠ DONE_V) fails CAR → `nnr` 1, `noff` 0 → NO READING. The same set with one other cell off → OTHER (the ordering rule).

**Tap-10 cell.** LONG T10 L0 φ256 (index 2), N 2, K 8: ψ 260, model 1024 + ((512 − 6 − 260) & 1023) + 2 = 1,272. That equals Visit-2's raw 1,272 exactly → fit.

**SWEEP tap 8 (K 2).**
- Wrap pair φ 118 / 119, ψ 122 / 123: models 258 / 513.
- At grid offsets 0 and 1, index 9 measures 514 or 512, so lag − model = ±1 < 2 → fit.
- c = 7 would put index 8 at 258 + 255 → OTHER.

**LONG vs filt0.**
- filt2 tap 19 L2 φ P/4, K 4,096: filt2 2,224,128 against filt0 2,224,128 → same.
- 2,228,224 (one sample, 4,096) → still within one sample.
- 2,232,320 (two samples) → `differ cell` line → DIFFERS.

**FT.**
- filt1 T5 L3 φ8 equal to the filt0 LAD T5 L3 φ8 cell on all 4 edges → counts equal.
- One edge one clock different → DIFFERS (exact compare at K 1).
- filt0's cell CAR FAIL → `nnr` → NO READING if nothing differs.

**CW.**
- LONG f2 L2 T19: hw `$4000_0153`. (hw >> 9) = `$20_0000` = FILT_BASE >> 9; (hw >> 7) & 3 = 2 = r; (hw >> 5) & 3 = 2 = L; hw & 31 = 19 = T.
- fx `$60C0_0000`: >> 28 = `%0110`; (>> 21) & 7 = 6 = 4 + r; & `$0F1F_FFFF` = 0.
- nco `$0008_0000`: klog 12; << 12 = `$8000_0000`; >> 19 = 1.
- hh = 7·2^19 is a multiple of P, ≥ (5 + 2)·P; np 1 → ok.
- A slip that built the word as `FILT_BASE | r << 7 + l << 5 | t`, a precedence error, gives a different RR/LL. The decode mismatches → `CW FAIL` on the RAW line → RIG FAIL CW → every reading WITHHELD.

**GPH.**
- Every timed run with CAR gives g − tr_last = 4 → PASSED, deltaV 4.
- One run reading 6 → `4..6 - RIG FAIL GPH` → every model reading WITHHELD.
- FT and LONG vs filt0 still read: they use `cmp_ok`, not GPH.

**XINIT FRAME (`v_xinit`, `xin_of`).** Visit-2 RAW #112: `tr-tx` 58, K 1, xs 0, so xlead = 64 and tr − tx − xlead = −6.
- At tap 22, `tr-tx` 2,097,146 with xlead 64·32,768 = 2,097,152 also gives −6. NIB xs 3: tr − tx 61, xlead 67 → −6.
- So every run reads −6 → `ONE VALUE -6 CLOCKS IN EVERY RUN`.
- One run at −5 → `VARIES (-6..-5)`. Nothing is withheld either way.
- CW fails → `timed_ok` FALSE → WITHHELD.

**FALL FRAME (`v_fall`, `dlf_of`).** Constructed: LAD T3 L0 φ5, tr = 8m + 5, H 64, np 2. The last fall's target is tr + 2·64·1 + 64 = tr + 192.
- With the DRVL path timed like the DRVH path, gf = tr + 192 + 4, so gf − tf = 4 = δ.
- Every run 4, with GPH passed at δ 4 → `SAME FRAME AS THE RISE (4 clocks in every run)`.
- A fall path one clock slower in every run → 5 everywhere → `DIFFERS FROM THE RISE (5..5)`.
- GPH failed → WITHHELD.
- The pin edge timing is unchanged: the GETCT follows the DRVL.
  - At taps 0..7 the next rise's ADDCT1 still comes about 8 clocks after the DRVL, against H ≥ 64.
  - CAR's REF-interval check (H/K exactly) is untouched, because the targets did not move.

**SRC VS REF (`v_srcref`).** Visit-2 RAW #2 (`L1 T5 ph0`): src 143 462 783 1102, ref 143 462 783 1102.
- Per edge: (143 >> 1) − (143 >> 1) = 0, and so on, with the same new levels (bit 0).
- Every K = 1 construction-P run alike → `SAME SAMPLE ON EVERY EDGE (relative routing adds no clock)`.
- REF one sample later everywhere → `ONE OTHER VALUE -1 SAMPLES ON EVERY EDGE`.
- A level mismatch on one edge → `OTHER (… direction differs on 1 …)`.
- K > 1 runs are not counted (quantised).

**c window (`cell_fits`, N10).** Tap 22, true c = cStar + 128 at grid offset 3 (`pn-v4-plan.py`, ALT c + 128):
- Index 8 is off by +4,161,534 and index 9 by −32,769, so `noff` 2.
- Every cell has a reading, so `offP` is computed: at c + 128 every cell fits → `OTHER - FITS THE MODEL AT c + 128 INSTEAD`.
- With one tap-22 cell HUNG, `nnr` 1, so nothing is tried (`offP` −1) → `OTHER (the off cells above)`.

**Interim report.** The runs before tap 22 are 18 + 4 + 10 + 8 + 568 + 228 + 110 + 480 = 1,426, so the tap-22 runs are #1426–#1585. `run_n1` calls `report(FALSE)` when `t` first equals `T_LAST` (22), before run #1426.
- It prints `=== INTERIM REPORT …`, the gates and readings over runs #0–#1425, the LONG header `taps 10, 14, 19 (tap 22 not yet run)`, and `=== INTERIM GATES: …`. It prints no RESTORE line.
- If the session is lost at run #1,500, this block holds every verdict below tap 22.
- If it is not lost, `=== FINAL REPORT …` repeats everything over runs #0–#1,585 and adds tap 22.

**HUBSET guard (`hub_filt`, N9).** `DEF2` `$4000_0153` >> 28 = `%0100` → issued. A word of 0 (a missing `R_HW`) >> 28 = 0 → not issued. CW then fails the run, because `hw` does not decode to its cell.

### V4.8 Verification done here

- Builds: `pnut-ts -d` in place, and `pnut-ts -d -l` on a scratch copy. Same SHA-256.
- The listing rows in the header OPCODES block were re-read from that `.lst` (`cap_timed` at hub `$009DC`–`$00A77`, SETXFRQ to the interpreter's RET; round 2 moved it 6 bytes and changed no long):
  - registers `$1E0..$1EF` = cmd xfrq xlead per phi hh np budget | late tx tr gr | addr t n t1;
  - `DRVH #32 $FD64_4059` is followed by `GETCT gr $FD63_D61A`;
  - `DRVL #32 $FD64_4058` is followed by `GETCT phi $FD63_C81A` (D field `$1E4` = phi);
  - DJNZ `$FB6F_DDF6` (−10 instructions, back to `.pulse`);
  - the JMP byte offsets are +8 and −28, unchanged;
  - every other long is as before; there is no hub instruction between the first WAITCT1 and the last DRVL.
- The CW decode constants are themselves checked by CFG: `CFG_FXN >> 28 = FX_A_REL2` and `CFG_FXN & FX_OTHER_MASK = 0`, both at :1069.
- The precedence grep found every mix of `* / //` or `+ -` with `& | ^` in code fully parenthesised. The hits are :590, :719, :925, :929, :933, :1048, :1263, :1278, :1311, :1321, :1347, :1362, :1468, :1782, :1791, :1948, :2039, :2063 and :2596; the other hits are header text and strings.
- `pn-v4-plan.py` rebuilds the 1,586-run plan, the run-time table, the per-run limits and every trace number in V4.2 and V4.7.

### V4.9 Open risks for the reviewer

1. **Settle.** This risk is closed by the arbiter's ruling: the settle is Visit 2's proven 2·(N+2)·P (V4.6). It was CAR-clean at taps 19 and 22 in Visit 2. An unsettled filter would still read NO READING through CAR, never a wrong reading.
2. **The GETCT frame.** δ is assumed one value because the timed section is deterministic. GPH checks it. The fall's frame is now measured: GETCT after the DRVL, read as FALL FRAME. The earlier "no free register" was wrong: `phi` and five other registers are dead before the first DRVL.
3. **Adaptive wrap placement.** `plan_wrap` uses the ladder before any gate is judged. The WRAP PLAN line prints x only, as a planning value: no c and no CFIX outcome are printed before the gates (B3). If the ladder gives no single c, the pair sits at P/2 and P/2 + 1, and CFIX fails, so every model reading at taps ≥ 8 is WITHHELD while the raw values are kept. CFIX requires the plan's x = c + δ.
4. **The one-clock claim of the wrap pair** assumes the filter's shift instant is deterministic to the clock. Visit 2 showed this at taps 1..4, every phase. A ±1-clock jitter at a long tap would print OTHER with lag − model ≈ ±P at one wrap cell; the off-cell line would show it.
5. **Memory and output.**
   - VAR 397,464 B (1,600 records × 61 longs) plus the 28,246-byte image leaves about 82 KB of stack below the debugger.
   - The log will be about 500 KB, larger than any earlier log in this campaign. The debugger output path is unchanged (`zstr_` of a hub buffer, 8 bytes of DEBUG data).
   - That pnut-term-ts flushes its log as it goes is not verified. The interim report protects the verdicts if it does.
6. **Run time** (130 s plus readings) is computed, not timed. The per-run limits are computed too.
7. **Report-time scans** are O(runs²) at worst (`find` inside FT and LONG vs filt0, about 0.7 M record reads). That is estimated at a few seconds.
8. **No reading compares c with Visit 2's fitted value.** A comparison against a post-hoc value in a source comment would carry history, so it is left to the analysis. Both frames are printed for it.
9. **Not measured** (header): taps 23..31; lengths 3/5/8 and filt1..3 at the SWEEP taps; lengths 3, 5 at taps 5..7; the B input; a smart-pin mode on the pin; capture modes other than 4-pin; edges that are not clock-aligned; ψ from hub execution, from Spin2 `pinhigh()`/`getct()`, or with a GETCT that is not the next instruction; the own-IN lane of a pin in a smart mode; the absolute CT of the shift instant (c includes the OUT → pin → IN path); one board.
10. **More judging code.** The interim report, three frame readings and the c-window sub-reading add judging code in cog 0, which is where this campaign's rig defects have sat. Each is hand-traced in V4.7. A delta review should trace `v_srcref`'s edge loop (`nedge <# 4`) and the `offP`/`offM` gating in `v_fit`.

### V4.10 Review round 1 (`pn-review-v4-1.md`, NOT READY on B1–B3)

Each item was checked against the code before it was acted on. All were accepted. Arbiter rulings 2026-11-13: B1 as below; B2 measure, do not strike; B3 a plan value only; N2, N3, N4 and N6 as specified; every other N item accepted unless shown wrong (none was). Line numbers in this table are those of the round-1 build (28,246 bytes, `398bd27a…31e5`). Round 2 shifted them by up to 11 lines (V4.11); V4.4 and V4.8 carry the current numbers.

| Id | Ruling | Change |
|---|---|---|
| **B1(a)** | Accepted | New reading XINIT FRAME (`v_xinit` :1829, `xin_of` :1244): tr − tx − xlead, ONE VALUE / VARIES / NO READING / WITHHELD; gates nothing. The RAW field is now `tr-tx-xl`, the judged quantity |
| **B1(b)** | Accepted, the reading option (it gives a usable fact: does relative-A routing add a clock against the pin's own IN) | New reading SRC VS REF (`v_srcref` :1914): SAME SAMPLE / ONE OTHER VALUE / VARIES / OTHER (direction) / NO READING / WITHHELD, over every edge of K = 1 construction-P runs |
| **B1(c)** | Accepted | `raw_line` prints `src` only on construction-P runs; a construction-T line has no `src` field. The header's RAW-field list maps every field to its judge |
| **B2** | Accepted, measured (arbiter) | `getct phi` right after `drvl #SRC` (:834); `rec[R_GF] := phi` after `end` (:847); new record long `R_GF` before `R_ESRC` (REC_W 61); `gf-tf` on the RAW line; new reading FALL FRAME (`v_fall` :1871, `dlf_of` :1238): SAME FRAME AS THE RISE / DIFFERS FROM THE RISE / NO READING / WITHHELD. Listing re-read: DJNZ −10, JMPs +8 / −28, the edge timing unchanged; CAR's interval check is untouched (the targets did not move). The "(or DRVL)" model text now names a measured frame |
| **B3** | Accepted | `plan_wrap` prints `WRAP PLAN: … x = <x> (a planning value from the LAD records, not a reading; gate CFIX judges it after the last run)`, or `(the LAD records gave no planning value)`. No c, delta or CFIX text before the gates |
| N1 | Accepted | `LB_N` 640; `lc` marks a full line with `~` in its last character |
| N2 | Accepted (arbiter) | Interim report: `report(FALSE)` before the first tap-22 run (`run_n1` :503), every gate then every reading over the runs so far, tap 22 skipped, the same gating; `report(TRUE)` at the end supersedes it. Header and V4.3, V4.5 say when the interim one is the record |
| N3 | Accepted (arbiter) | The only stop rule is "no new line for 10 s" (header HOW TO RUN, V4.6); the 240 s rule is gone; about 150 s is given as the expected end, not a stop |
| N4 | Accepted | V4.2 text and table: c + 128 puts index 8 off by P − 128; index 9 is −128 plus up to one sample of quantisation, inside or just past K; at taps ≥ 15 the index-9 part is within K. The header's alternatives paragraph says the same |
| N5 | Accepted | V4.4 and a source comment at CFIX's third branch: a code-consistency check, unreachable when GPH passes and the ladder holds |
| N6 | Accepted (arbiter) | The script is versioned at `engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pn-v4-plan.py`; every citation names that path |
| N7 | Accepted | Memory: image 28,246 + VAR 397,464, so about 82 KB below `$7C000` (Build line, risk 5) |
| N8 | Accepted | Header APPLICABILITY and NOT MEASURED: ψ measured from cog RAM with the GETCT as the next instruction; hub execution and Spin2 `pinhigh()`/`getct()` not covered (V4.1, risk 9) |
| N9 | Accepted | `hub_filt` (:679): a HUBSET is issued only when D[31:28] = `%0100`; `set_filters` and `restore_filters` use it. The header's HUBSET paragraph says so |
| N10 | Accepted, pre-registered | `cell_fits` (:2269) and the `offP`/`offM` branch of `v_fit`: OTHER - FITS THE MODEL AT c ± 128 INSTEAD, tried only when cells are off and every cell has a reading (V4.2, V4.5, V4.7) |
| N11 | Accepted | `fit_ladder` :2038: `lagSt` 2 (NO READING) when `lagCells[t]` ≠ `lad_nl(t) << t`, so a missing LAD cell cannot count toward HOLDS (unreachable while PLAN cannot fail) |

### V4.11 Review round 2 (`pn-review-v4-1.md` "Round 2", NOT READY on R2-B1)

Arbiter rulings 2026-11-13: R2-B1 option (a); R2-N1, R2-N2 and R2-N3 as below. No PASM change: the `cap_timed` block is long for long the same, and moved 6 bytes to hub `$009DC`. Line numbers are those of this build.

| Id | Ruling | Change |
|---|---|---|
| **R2-B1** | Accepted, option (a) | `raw_line` (:1442–:1448) prints the SRC edge positions only when `R_KLOG` = 0, where SRC VS REF judges them. At K > 1 (the 750 SWEEP and LONG runs) it prints `src n`, the count alone, which CAR judges. The header's RAW-field map (:246–:248) says so |
| R2-N1 | Accepted | The c ± 128 reading text (:2413, :2415) now adds "c ± 128 is fixed only to one sample, not to the clock: the wrap pair sits at c". The header's pre-registered text (:235–:237) says the same. Reason: the wrap pair was placed for the ladder's c, so under c ± 128 it sits 128 clocks from that value's discontinuity |
| R2-N2 | Accepted | Run-sheet estimate (the reviewer's, by hand): 1,586 RAW + about 175 final-report + about 160 interim-report + about 20 header and banner lines ≈ **1,950 lines, about 530 KB**. V4.6 carries it. The stop rule is unchanged |
| R2-N3 | Accepted, prefix (arbiter) | Every line the interim pass prints starts with `INTERIM `. `report` sets `bInterim` (:1131) at its first line and clears it after its last (:1204); `ls` (:2556) prepends the prefix. Every printed line starts with `ls`, through `p0` or directly, so no interim line can lack it, and no RAW or final line can carry it. The final report's lines carry no prefix |

**Diff of this round (Spin2 only).** Header text at :235–:237 and :246–:248; OBJ/VAR row (:287); VAR `bInterim` (:409); `bInterim := FALSE` in `main` (:430); `report` :1121–:1122, :1131 and :1204; `raw_line` :1439–:1448; `v_fit` :2413, :2415; `ls` :2556–:2557.

**Build:** `pnut-ts -d` v1.55.12, exit 0, **28,454 bytes**, SHA-256 `e586d0486f37ae38e1c296566952ab6667918b384030520a66e0d7e1bceec770`. A scratch `-d -l` build is byte-identical. Listing: OBJ 19,228, VAR 397,468, DEBUG 2 records / 8 bytes, CLKMODE `$010009FB`. Headroom below `$7C000`: 507,904 − 28,454 − 397,468 = 81,982 bytes.

**Hand traces:**
- **R2-B1.** A LONG T22 run with NSRC 2 prints `| src 2 | ref 2: …`. A LAD T3 run prints `| src 4: 143 270 399 526 | ref 4: …`, as before.
- **R2-N3.**
  - Interim: `report(FALSE)` sets `bInterim` TRUE, so the first line prints `INTERIM === INTERIM REPORT …` and, for example, `INTERIM CW PASSED: …` and `INTERIM LONG tap 19 filt3 vs filt0 …`. The last line is `INTERIM === INTERIM GATES: …`. Then `bInterim` is FALSE, and the next tap-22 RAW line prints `RAW #1426 …` with no prefix.
  - Final: `report(TRUE)` sets `bInterim` FALSE, so no prefix appears.
  - `report` has no early return, so the flag is always cleared.
