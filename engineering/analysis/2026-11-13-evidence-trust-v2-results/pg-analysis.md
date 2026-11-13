# P-G USB pair, Visit 2 and Visit 3: first-reader analysis (2026-11-13)

First reader. Method: AUTHORITATIVE-SOURCES §1.5.3. Every cell was derived from the raw `RAWP` / `RAWS` rows against the readings pre-registered in `pg-design.md` §4.3, §5.2, §5A and the source headers (S2:241-297, S3:164-188). The derivation script reads only `RAWP` and `RAWS` lines, never `RAWD`, `CELL` or `VERDICT`. Its output was then compared with the programs' `VERDICT` lines. Section 8 discloses one deviation from that order.

**Logs** (git-ignored; read with Read / `grep -a`):
- V2: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/logs/debug_261113-103048.log`, 693 lines, 2026-11-13 10:30:48-52. Cited `V2:L<n>`.
- V3: `.../tests/logs/debug_261113-103309.log`, 173 lines, 10:33:09-11. Cited `V3:L<n>`.

**Programs** (commit `435ce3c1`; both files are unmodified in the working tree, per `git status`):
- `.../tests/test-evidence-trust-pg-usb-status-start.spin2`, cited `S2:<n>`.
- `.../tests/test-evidence-trust-pg3-usb-d14.spin2`, cited `S3:<n>`.

**Design and screen:** `engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pg-design.md` (cited §n), `pg-review-1..3.md`, `need-screen.md`.

**Questions:** VO-J-087 (G1, G2, G3) and VO-J-088 (G5), `VERIFICATION-OPPORTUNITIES.md:132-133`.

**Prior entries compared:**
- EF-020 (`P2-EMPIRICAL-FINDINGS.md:340`)
- EF-093 (`:1694`)
- EF-102 (`:1845-1878`)

**Arbiter rulings applied:**
- The G5 arm in V2 is a second observer of V3's PAD arm.
- EF-102 stays frozen: no amendment is proposed, and a conflict with it would be reported as a conflict.
- A full-speed `NO READING` with a `PACING` count was an allowed path. It did not occur.

**Scripts:** mine, in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pg1/`, each run with `python3 -I`:
- `derive.py <v2.log> <v3.log>`: rebuilds the 512-sample pad and status traces from `RAWP` runs and `RAWS` change lists, then applies the gates and readings.
- `srel.py <logs>`: lists the per-run SYNC release clocks. These are the last numeric `RAWD` field, `F_SREL`, a raw record value.

---

## 0. Binary, board and counts

| Item | V2 | V3 |
|---|---|---|
| Downloaded | `test-evidence-trust-pg-usb-status-start.bin`, **30,138 bytes** (V2:L14), checksum SUCCESS (V2:L17) | `test-evidence-trust-pg3-usb-d14.bin`, **22,746 bytes** (V3:L14), checksum SUCCESS (V3:L16) |
| Rebuild here | `pnut-ts -d` v1.55.12 on a copy in `scratchpad/pg1/`: 30,138 bytes, SHA-256 `400a8b7efc3d4c50e0beeb1f171a995a9d1a7d5a75250b7f0c3326767b98a1e0` | 22,746 bytes, SHA-256 `eef10240264095d8f2fb91bcecf03d9b0f3969c7a38f2c23ede8ef67c0e5edb4` |
| Container `.bin` next to the source | same SHA-256 (`sha256sum`) | same SHA-256 |
| Design / run sheet | 30,138, `400a8b7e…7b98a1e0` (pg-design §0, RUN-SHEET-VISIT-2 row 5) | 22,746, `eef10240…c0e5edb4` (RUN-SHEET-VISIT-3 row 1) |
| Tie of the downloaded image | size only: the log carries no hash | size only |
| Board, clock, wiring | Rev C P2 Edge, 20 MHz crystal, 200 MHz (`_clkfreq`, S2:313), RAM load, no power-cycle (operator; load 5 of Visit 2); **bare board, no jumpers** (operator; MON cannot tell a fitted jumper apart, design §8.1 N4) | the same board, 2 min 21 s later, **jumpers P0→P2 and P1→P3** (operator; proved by CONT, below) |
| Run time | 10:30:49.38 to 10:30:52.95, 3.6 s (V2:L19, L690) | 10:33:10.74 to 10:33:11.45, 0.7 s (V3:L18, L170) |
| End | `=== END ===` (V2:L690), `<END_SESSION>` | `=== END ===` (V3:L170) |
| Runs (`RAWP`) | **183** = MON 3 + 2 speeds × (HWP 3 + UNSTUFF 3 + G1 18 + G2 54) + G3 12 + G5 12, as designed (§4) | **39** = CONT 3 + PAD 12 + SNIFF 24 (§5) |
| Run status | `st=OK prm=0` in 183 of 183 | `st=OK prm=0 abort=0` in 39 of 39 |
| ORDER / CAD | `ord` = 300 (FS, G3, G5 baud 3932) or 1600 (LS, G5 baud 491) in every run (LEAD ± 0). `cadm` = 3080 (512 × 6 + 8) or 13,322 (512 × 26 + 10) | `ord` 300 / 1600. PAD `cadm` 3086 / 13,324; SNIFF 5132 (512 × 10 + 12) / 15,374 (512 × 30 + 14). All inside +0..24 |
| SYNC | `tries=1 sfail=0` in 180 of 180 USB runs except G3-LOWER: `tries=3 sfail=1` × 3 (expected, §7 risk 8) | `tries=1 sfail=0` in 36 of 36 |
| `glt` (merged glitch samples) | 0 in every run | 0 in every PAD run |
| `VERDICT` lines | 16: FS and LS × (G1 + G2 [1] [2] [0] [3]), G3, G5-V2 × 5 | 8: TRANSMIT × 2, BIT TIME, IDLE, KNOWN WORDS, RECEIVE × 3 |
| `RIG FAIL` text | **legend only**, V2:L34. Searched `RIG FAIL\|NO READING\|NOT SEPARABLE\|HUNG\|OTHER\|MIXED\|NO VERDICT\|VARIES\|FAIL`. Other hits: V2:L27, L32-33 (legend), L585 / L624 (`HUNG 0`, `SYNC FAIL 0`), L670 (`SYNC FAIL 3`, LOWER), L682 (`SYNC FAIL 0`), L686 (BIT TIME `NO READING`) | **legend only**, V3:L29. Other hits: L24-27 (legend), L147 (`SYNC FAIL 0`), L151 (BIT TIME `NO READING`) |

**Gates and premises, re-derived from the raw rows** (`derive.py`):

| Gate | Raw | Result |
|---|---|---|
| V2 MON (S2:147-150) | V2:L35-37: `%0000 %0101 %1010 %1111 %1010 %0101 %1111 %0000` in r1-r3. For each pattern p of %00 %01 %10 %11 %10 %01 %11 %00, INA[3:2] = INA[1:0] = p. | PASS (V2:L579) |
| V3 CONT (S3:105-108) | V3:L30-32: same eight reads in r1-r3. Crossed jumpers would read `%0110` / `%1001` at the %01 / %10 patterns. | PASS (V3:L33) |
| V2 PRE / JC | Sample 0 has pad code %10 (FS) or %01 (LS), with status `$0009` (bits 4 and 5 clear), in every G1, G2, UNSTUFF and HWP run. jref FS = %10, LS = %01. | held 156 / 156 |
| V2 STREAM (one bit per written state, SD:4610) | Measured runs equal the intended runs (count, codes, inner runs to their bit counts) in 150 / 150 synthetic runs. | held. `STREAM failures 0 of 75` per speed (V2:L585, L624) |
| V2 HWP | 4 bytes `$A5 $5A $3C $C3` decoded from the status trace, 3 / 3 per speed (e.g. V2:L39 toggles at 101, 123, 145, 168; EOP-in rising at 170) | PASS (V2:L580, L619) |
| V2 G1-SOP | SOP-in before the SE0, first byte `$A5`, [6] = 0 at the sample before the SE0: 36 / 36 G1 runs. UNSTUFF: [6] = 0 at some sample after SOP-in, 6 / 6. | held |
| V2 G1-VIS | UNSTUFF SET at both speeds; n4, n5, n8 SET | held |
| V2 G2-BIT0 | The cell's bit is 0 two samples before `tin`: 108 / 108 | held |
| V2 CTL G2 (n = 12) | [2:0] = the held bit alone at `tout − 1`, and the next state's bit alone at sample 511: 9 / 9 per speed | PASS (V2:L586, L625) |
| V2 G3-POS | BOTH decodes 4 bytes, 3 / 3 (V2:L507, 510, 513) | PASS (V2:L671) |
| V2 G5 CTL IDLE CHANGE | W0 and W3: A pad %00 and B pad %10 / %01, 6 / 6 (A = `$000C/%0001`, B `%1011` / `%0111`) | PASS (V2:L683) |
| V3 PADKNOWN | W0, W3 STRUCT = 1, 3 / 3 each | PASS (V3:L148) |
| V3 SNIFFOK | W0 and W3: SE0 %100 with complementary J/K under both sniffer settings; DECODED cells exist (W0 s1, W1 s0, W2 s1, W3 s0) | PASS (V3:L163) |
| V3 SE0FOUND | Sniffer SE0-in run ≥ 8 bits, read points inside the window: 24 / 24 | held |
| PACING | V2 FS: STREAM 0 / 75, HUNG 0, record-B DP IN high 78 / 78, release 14..28 (V2:L585). V2 LS: 0 / 75, 0, 78 / 78, release 59..133 (V2:L624). G3: release 14..27, LOWER SYNC FAIL 3 (V2:L670). G5: stretch 0 / 12, SOP pattern missing 0 / 12, release 14..23 (3932) and 34..39 (491) (V2:L682). V3 PAD: stretch 0 / 12, SOP missing 0 / 12, release 14..28 (3932) and 14..140 (491) (V3:L147) | the full-speed write margin held. No stated non-result path was taken. |

---

## 1. Summary

| Question | Reading (both speeds unless named) | Re-derived | Status here |
|---|---|---|---|
| G1: [6] at an EOP SE0 of > 2 or > 3 bit periods (SD:4623 vs HM:1507) | n1 n2 n3 CLEAR; n4 n5 n8 SET; UNSTUFF SET. **HM (> 3 BIT PERIODS)** (V2:L613, L652) | equal | **accepted** (draft (a)) |
| G1 n1 (characterisation) | CLEAR (V2:L614, L653) | equal | characterisation, in (a) |
| G2 [1] K cells / [0] J cells (SD:4628-4629 vs HM:1512-1513) | IMM at n = 1, 2, 6, 7, 8, 12: **SD (FOLLOWS LINE)** (V2:L615, 617, 654, 656) | equal | **accepted** (b) |
| G2 [2] SE0 cells (both agree) | IMM everywhere, n1 read: **SET WITHIN 2 BITS** (V2:L616, L655) | equal | **accepted** (b) |
| G2 [3] (SD:4626 vs HM:1510) | SD-like 18 of 18: **SD (STEADY STATE)** (V2:L618, L657) | equal | **accepted** (b) |
| G3: one WRPIN on both pins vs one per pin (SD:4579/4593 vs HM:1488/1493) | **SAME** (EACH-LU 15, EACH-UL 15 fields compared); **LOWER: SENSITIVITY SHOWN** (V2:L676) | equal | **accepted** (c) |
| Pad code at a driven J (characterisation) | FS %10, LS %01, SD:4585 AGREE (V2:L584, L623) | equal | in (d) |
| G5 TRANSMIT 3932 / 491 | **EXCHANGED** in V2 (V2:L684-685) and V3 (V3:L149-150) | equal | **accepted**, two observers agree (d) |
| G5 IDLE | %00 for every word, V2 (V2:L687) and V3 (V3:L152) | equal | accepted (d) |
| G5 KNOWN WORDS | SD:4585 AGREE, V2 (V2:L688) and V3 (V3:L153) | equal | accepted (d) |
| G5 RECEIVE (V3 only) | sniffer D14 = 1 calls %10 J, D14 = 0 calls %01 J: **FOLLOWS D14** (V3:L164-168) | equal | **accepted**, one observer (e) |
| G5 BIT TIME | V2: W0, W1, W2 **NO READING**, W3 1332/1334 BAUD FIELD (V2:L686). V3: W0 167/166 BAUD FIELD, W1 **NO READING**, W2 1332/1334 BAUD FIELD, W3 **NO READING** (V3:L151) | equal | read words: one observer each, not cross-checked (f, conditional on QUESTION 1). Non-results: §3.1 |

**Every printed verdict equals my derivation**, and no `VERDICT` line disagrees with the raw rows. Outside the pre-registered set there is no reading. The only non-results are 5 BIT TIME words; §3 explains them.

---

## 2. Per-item hand-trace

These rows were traced by hand from the raw lines. All other rows were checked by `derive.py` over the same fields.

### 2.1 G1 (V2)

**FS n3 r1** (V2:L74-75):
- Runs `2:92 1:3 2:2 1:3 2:3 1:3 2:3 1:8 2:5 1:3 2:6 1:5 0:9 2:367`.
- The SE0 starts at k0 = 92+3+2+3+3+3+3+8+5+3+6+5 = 136. It lasts 9 samples × 6 = 54 clocks = 3.24 bits nominal; the stream wrote 3 bits.
- Status: SOP-in at 113 (`$0012`); the first byte toggles at 135 (`$A592`: byte `$A5`, bit 6 = 0, so G1-SOP holds); SE0 + EOP-in at 138 (`$A5A4`); J at 146 (`$A5A1`); steady at 166 (`$A589`).
- No status word up to sample 511 has bit 6 (`$40`) set, so eSet = 0 (CLEAR).
- r2 and r3 hold 8-sample SE0s (48 clocks): CLEAR.

**FS n4 r1** (V2:L83-84):
- k0 = 135. SE0 of 11 samples = 66 clocks = 3.96 bits.
- `136:$A5A4`, then `145:$A5E4` ($E4 = [7] [6] [5] [2]): [6] is first set 10 samples = 60 clocks = 3.60 bits after the SE0 starts on the pads, while the SE0 is still held.
- `147:$A5E1`, `167:$A5C9`: [6] stays set to the end (eLast 1). SET.

**LS n3 r1** (V2:L308-309):
- k0 = 134+5+5+5+5+5+6+15+10+5+11+10 = 216. SE0 of 15 samples × 26 = 390 clocks = 2.92 bits.
- `218:$A5A4`, `234:$A5A1`, `270:$A589`: [6] never set. CLEAR.

**LS n4 r1** (V2:L317-318):
- k0 = 216. SE0 of 20 samples = 520 clocks = 3.90 bits.
- `234:$A5E4`: [6] at (234 − 216) × 26 = 468 clocks = 3.51 bits. SET.

**Cells** (all three repeats identical in every cell):

| Speed | n1 | n2 | n3 | n4 | n5 | n8 | UNSTUFF |
|---|---|---|---|---|---|---|---|
| FS | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| LS | 0 | 0 | 0 | 1 | 1 | 1 | 1 |

- Pre-registered SD needs n3 SET. HM needs n2 and n3 CLEAR and n4, n5, n8 SET. **HM** at both speeds.
- [6] is first seen 60-66 clocks (3.6-4.0 bits) into the SE0 at FS, and 442-468 clocks (3.3-3.5 bits) at LS: during the SE0, after more than 3 bit periods. Pad-to-status latency is not calibrated (§7 risk 6).
- Printed, not judged: EOP-in [5] is set at the SE0 for every n, including n1. In UNSTUFF, [6] is set before the SE0 (eFirst −36 / −42 FS, −338 LS: the unstuff error during the K×8). There EOP-in is not set, and SOP-in clears when [3] sets (V2:L48 `130:$004A`).

### 2.2 G2 (V2)

**FS K n8 r1** (V2:L146-147):
- Runs `2:91 1:23 2:398`: `tin` 91, `tout` 114, hold 138 clocks.
- Status `0:$0009` (J, [3]), so s3 at 90 = 1. Sample 89 = `$0009` has bit 1 = 0, so BIT0 holds.
- `93:$0002`: dS = 2 × 6 = 12 clocks = 0.72 bit, IMM. [3] cleared.
- `112:$000A`: d3h = 21 × 6 = 126 clocks = 7.56 bits, AT7.
- `115:$0001`: dC = 6.
- `135:$0009`: d3p = 126 clocks, AT7. SD-like.

**LS K n7 r1** (V2:L371-372):
- Runs `1:133 2:36 1:343`: hold 936 clocks = 7.01 bits.
- `135:$0002`: dS 52 clocks = 0.39 bit, IMM.
- [3] is not set inside the hold, so d3h is NEV, which n = 7 allows either way.
- `207:$0009`: d3p = (207 − 169) × 26 = 988 clocks = 7.40 bits, AT7.

**LS J n1 r1** (V2:L452-453):
- Runs `1:70 2:62 1:5 2:375`: J hold `tin` 132, `tout` 137, 130 clocks.
- `109:$000A` (K steady), so s3 = 1.
- `134:$0001`: dS 52 clocks, IMM.
- `140:$0002`: dC 78.
- `175:$000A`: d3p 988, AT7.

**FS SE0 n1 r1** (V2:L164-165): runs `2:90 0:3 2:419`. `92:$0004`: dS 12, IMM.

**Script results over all 108 G2 runs:**
- Every dS is 6-12 clocks (0.36-0.72 bit) at FS and 52-78 clocks (0.39-0.58 bit) at LS: IMM in all 36 cells.
- [3]: s3 = 1 in every run.
- d3h is NEV for n ≤ 7, and AT7 for n = 8 and 12: FS 126-132 clocks (7.6-7.9 bits), LS 988-1014 (7.4-7.6).
- d3p is AT7 in every run.
- That gives 18 of 18 SD-like per speed, and no HM-like or other cell.

### 2.3 G3 (V2)

BOTH r1 (V2:L506-507):
- SOP-in rises at 77.
- Toggle changes at 99 (`$A5`), 122 (`$5A`), 144 (`$3C`) and 166 (`$C3`).
- EOP-in rises at 169: 4 bytes, EOP 1.
- The auto-EOP SE0 is a 6-sample run = 36 clocks. [6] reads 0 at the middle of the J after it and at sample 511.
- A `$000C/%0001`, B `$0009/%1011`, C `$C32C/%0011`, sync 1.

Fields 7-12 and 14-22 (the legend is V2:L1880; field 13, the auto-EOP clocks, is printed only, S2:1855) are identical across the 9 BOTH and EACH runs. Field 13 reads 30 or 36 in every arm: BOTH 36 36 30, LU 30 36 36, UL 30 36 30.

LOWER, 3 of 3 (V2:L533-541):
- Runs `0:512`, status `$000C` throughout, B `$000C/%0000`, C `$000C/%0000`, 0 bytes, sync failed after 3 tries.
- It differs from BOTH in fields 7-12, 14 and 18-22: SENSITIVITY SHOWN.

The script finds no differing or varying field for EACH-LU or EACH-UL: **SAME**.

### 2.4 G5 (V2, routed monitors) and PAD (V3, jumpers)

**V2 W1 r1** (V2:L551-552):
- Runs `1:91 2:33 0:34 1:33 | 2:3 1:2 2:3 1:3 2:3 1:3 2:8 1:5 2:3 1:6 2:5 1:6 2:8 1:6 2:3 | 0:5 1:6 0:243`.
- c0 = %01. Runs 1-3 are %10 (= c0 xor 3), %00, %01, so STRUCT = 1.
- Span: rs[4] = 191 and rs[19] = 258, so s = (2·258 − 1) − (2·191 − 1) = 134 half-samples. bt10 = 134 × 6 × 10 / 48 = 167.
- Each of the 15 runs' shares rounds to 1 1 1 1 1 1 3 2 1 2 2 2 3 2 1. For example, run 10 has 8 samples: (16·48 + 134) / 268 = 3.
- IDLE = code at sample 511 = %00.
- A pad (`%0001` >> 2) = %00; B pad (`%0111` >> 2) = %01.

**V2 W0 r1** (V2:L542): c0 = %10. So c0(W1) = c0(W0) xor 3: EXCHANGED.

**V3 PAD W1 r3** (V3:L49): rs[4] = 190 and rs[19] = 256, so s = 132 and bt10 = 165. r1 (V3:L43) has s = 134, so bt10 = 167. One sample's difference in the span: 66 vs 67 samples, 396 vs 402 clocks, against 24 × 16.67 = 400.

**Script, per word, 3 repeats each:**

| Word | V2 c0 | V3 c0 | STRUCT | IDLE | V2 A / B pad | V2 bt10 (span) | V3 bt10 (span) |
|---|---|---|---|---|---|---|---|
| W0 `$CF5C` D14 1, 3932 | %10 ×3 | %10 ×3 | 1 ×6 | %00 ×6 | %00 / %10 ×3 | 167 167 165 (134 134 132) | 167 ×3 (134) |
| W1 `$8F5C` D14 0, 3932 | %01 ×3 | %01 ×3 | 1 ×6 | %00 ×6 | %00 / %01 ×3 | 167 167 165 | 167 167 165 |
| W2 `$C1EB` D14 1, 491 | %10 ×3 | %10 ×3 | 1 ×6 | %00 ×6 | %00 / %10 ×3 | 1343 1332 1332 (248 246 246) | 1332 ×3 (246) |
| W3 `$81EB` D14 0, 491 | %01 ×3 | %01 ×3 | 1 ×6 | %00 ×6 | %00 / %01 ×3 | 1332 ×3 (246) | 1332 1343 1332 |

Readings:
- TRANSMIT 3932: %10 and %01, EXCHANGED.
- TRANSMIT 491: %10 and %01, EXCHANGED.
- IDLE: %00 for every word.
- KNOWN WORDS: c0(W0) = %10 and c0(W3) = %01, AGREE.
- Expected bt10 values: 655360 / 3932 = 166 and 655360 / 491 = 1334.

Own receiver, printed, not judged: selfK = %010 and selfJ = %001 for all four words in both programs (V2:L678-681, V3:L143-146). The pair calls its own driven J "J" whatever its D14.

### 2.5 SNIFF (V3)

**W0 s14 = 0 r1** (V3:L80):
- spb10 = 655360 // 3932 // 10 = 16.
- The sniffer's SE0-in (low 16 bits) runs from 75 to 95, 20 samples ≥ 12.8.
- m1 = 75 − 4 = 71. In the `66:$0A_0009` segment the driver reads K (`$0A`) and the sniffer reads `$0009`, so SK = %001.
- m2 = 85: `$04_0004`, so SS = %100.
- m3 = 95 + 14 = 109. In the `106:$09_000A` segment the driver reads J and the sniffer reads `$000A`, so SJ = %010.
- With c0(W0) = %10, SJ %010 and SK %001 give J = c0 xor 3 = %01: this sniffer calls %01 J. No byte decoded.

**Script over 24 runs:**
- Every s14 = 1 cell: SK %010, SS %100, SJ %001 for W0 and W2. For W1 and W3 the reverse (their c0 is %01). So s14 = 1 calls %10 J for all four words.
- Every s14 = 0 cell: calls %01 J for all four.
- That gives FOLLOWS D14.
- DECODED (`$A5 $5A`) 3 / 3 exactly where the sniffer's D14 equals the driver's (W0 s1, W1 s0, W2 s1, W3 s0), and 0 / 3 elsewhere. Printed, not judged.
- The driver's own [2:0] at the J point = %001 in 24 / 24.

---

## 3. Non-result diagnoses

### 3.1 G5 BIT TIME: V2 W0, W1, W2 and V3 W1, W3 read NO READING

**Cause: the REP rule's exact equality, applied to a sampled magnitude.**

- BIT TIME takes the cell reading with `cread(…, F_5BT, 0)` (S2:2045) or `cread(…, F_BT10)` (S3:1037). Every repeat must give the identical number (S2:1367-1388, S3:857-878), else the cell is `CR_VARIES` and prints `NO READING` (S2:2047-2048, S3:1039-1040).
- The span is measured from sample boundaries. One sample is 6 clocks (0.36 bit) at 3932 and 26 clocks (0.19 bit) at 491.
- The bit-boundary phase relative to the sampler differs from run to run (§3.3). So the 24-bit span lands on one of two neighbouring sample counts: 132 or 134 half-samples at 3932, 246 or 248 at 491. That gives bt10 = 165 / 167 or 1332 / 1343.
- 2 of the 4 words in each program happened to get the same count three times.
- No other cause applies: STRUCT = 1, SOPS pattern found (`SOP pattern missing 0 of 12`, V2:L682, V3:L147), no stretch, no SYNC retry.

**Every individual run is inside the pre-registered 3 % band:**
- worst low: 165 vs 166, −1.0 % from 166.67;
- worst high: 1343 vs 1334, +0.6 % from 1334.75.

That is an observation, not a reading. §1.5.3 says a withheld verdict is not overridden from the raw lines.

**The design did not foresee this.**
- §7 risk 13 names a SOPS miss as the only route to a BIT TIME VARIES.
- The G2 cells avoid it by comparing classes, not raw clocks (mode 1, S2:1402-1403).
- A rig fix would compare the per-repeat class (BAUD FIELD / MOVED) instead of the raw tenths, as G2 does. That is a rig change and a re-run, raised as QUESTION 2 in the reply, not done here.

### 3.2 G3-LOWER: SYNC FAIL × 3 (V2:L533-541, L670)

Pre-registered and expected (§7 risk 8; header "LOWER's SYNC FAILs are expected", V2:L670). P1 is a plain pin, so its IN never rises and the SYNC times out 3 times. G3 records sync as a field (F_SOK), not a void run (S2:1086-1087). Not a non-result of any verdict.

### 3.3 Observations, not non-results

**1. SYNC release clocks follow a deterministic per-run drift** (`srel.py`). This is relevant to the unmeasured early-release premise (S2:104-114, review-3 N18).
- V2 LS block: 133, 132, 131, … down to 59 over 75 consecutive runs, one clock less per run (one repeat of 123 and 98).
- V2 G5 at 491: 39, 38, 37, 36, 35, 34.
- V3 at 491: steps of −22 (PAD: 104, 82, 60; 38, 16, **128**) and −52 (SNIFF: 28, **110**, 58; 140, 88, 36; 118, 66, 14; 95, 44, 125), wrapping at about 134 clocks, one bit at 491.
- FS: steps of about −9.7 modulo 16.67.

An early release would sit at the instruction floor, about 14 clocks, in every run whatever the bit phase. These values sweep the whole bit and wrap at its length, so the release waited for a real take at a bit boundary. The premise is supported, not just unrefuted.

Not explained (recorded, not chased): why the phase step per run is 1, 22 or 52 clocks in the different blocks. It depends on cog 0's per-run timing against the fractional bit, which is not printed. No reading depends on it.

**2. The J after the automatic EOP lasts longer on the jumpered pads than on the routed ones.**

| | Baud 3932 | Baud 491 |
|---|---|---|
| V3 (jumpered pads) | 14-16 samples = 84-96 clocks (V3:L34-51) | 7-8 samples = 182-208 clocks (V3:L52-69) |
| V2 (routed monitors) | 5-6 samples = 30-36 clocks (V2:L542-559) | 5-6 samples = 130-156 clocks (V2:L560-577) |

- Before it reads %00, the pad goes from driven J to IDLE, which is two 15k pull-downs and not driven. That is an RC decay. The jumper and the second pad add capacitance, which would lengthen it.
- That is a plausible cause, not tested.
- It touches no reading: IDLE is read at sample 511, 235+ samples later at 3932 and 52+ at 491, and both observers read %00.
- It is the one place where V2 and V3 differ, and it is outside every cross-check line.

**3. Record A and record B, printed raw, not judged** (V2, 180 USB runs).
- Record A, after DIRH + 20,000 clocks with nothing written, reads `$000C/%0001` in 180 / 180: status SE0 + steady, DP IN (P1, bit 1) = 0.
- Record B, after the first WYPIN J + 4,000 clocks, has the DP IN bit set in 177 / 177 runs other than LOWER (`$0009/%1011` FS, `$0009/%0111` LS).
- See §6 candidate 6 and §7 for EF-102.

No `RIG FAIL`, `HUNG`, `NOT SEPARABLE`, `OTHER`, `MIXED` or `NO VERDICT` occurred in either log.

---

## 4. §5A cross-check (V2 G5-V2 against V3 G5)

| Line | V2 (routed monitors) | V3 (jumpered pads) | Cross-check |
|---|---|---|---|
| TRANSMIT 3932 | EXCHANGED, c0 %10 / %01 (V2:L684) | EXCHANGED, %10 / %01 (V3:L149) | **V2 AND V3 AGREE** |
| TRANSMIT 491 | EXCHANGED, %10 / %01 (V2:L685) | EXCHANGED, %10 / %01 (V3:L150) | **AGREE** |
| c0 W0 | %10 ×3 (V2:L678) | %10 ×3 (V3:L143) | **AGREE** |
| c0 W1 | %01 ×3 (V2:L679) | %01 ×3 (V3:L144) | **AGREE** |
| c0 W2 | %10 ×3 (V2:L680) | %10 ×3 (V3:L145) | **AGREE** |
| c0 W3 | %01 ×3 (V2:L681) | %01 ×3 (V3:L146) | **AGREE** |
| BIT TIME W0 | NO READING (V2:L686) | 167/166 BAUD FIELD (V3:L151) | **NOT CROSS-CHECKED** |
| BIT TIME W1 | NO READING | NO READING | **NOT CROSS-CHECKED** |
| BIT TIME W2 | NO READING | 1332/1334 BAUD FIELD | **NOT CROSS-CHECKED** |
| BIT TIME W3 | 1332/1334 BAUD FIELD | NO READING | **NOT CROSS-CHECKED** |
| IDLE | %00 every word (V2:L687) | %00 every word (V3:L152) | **AGREE** |
| KNOWN WORDS | SD:4585 AGREE (V2:L688) | SD:4585 AGREE (V3:L153) | **AGREE** |

**No DISAGREE.**
- The internal relative −2 routing and the external jumpers give one answer for the transmit levels, the IDLE level and the known words.
- So the routed view in USB mode does not invert, swap or hide a pad (design §7 risk 11).
- BIT TIME has no line with both sides read.
- The only V2/V3 difference seen in raw rows is the post-EOP decay length (§3.3 item 2), which no line reads.

---

## 5. Draft EF records

Placeholders are EF-NNN(a) .. (f). The ledger's next free id is EF-219 (`P2-EMPIRICAL-FINDINGS.md:21`); it is not allocated here, and other Visit-2 analyses may draft against it too.

**Applicability common to all six records:**
- Rev C P2, one board, P2 Edge, 200 MHz from the 20 MHz crystal (`_clkfreq`), host mode (D[15] = 1), pins P0 (DM) and P1 (DP) driven and P2 / P3 read only.
- VIO: the Edge board's default pin supply, not measured. Readings are digital pad reads.
- `pnut-ts` v1.55.12 `-d`. RAM load, with no power-cycle before or between the loads (operator).
- V2: `.bin` 30,138 bytes, SHA-256 `400a8b7efc3d4c50e0beeb1f171a995a9d1a7d5a75250b7f0c3326767b98a1e0`, commit `435ce3c1`; log `debug_261113-103048`, 2026-11-13 10:30:48, load 5 of Visit 2; bare board, nothing attached.
- V3: `.bin` 22,746 bytes, SHA-256 `eef10240264095d8f2fb91bcecf03d9b0f3969c7a38f2c23ede8ef67c0e5edb4`, commit `435ce3c1`; log `debug_261113-103309`, 10:33:09; jumpers P0→P2 and P1→P3, nothing else.
- Both logs carry the size only; the hash is the rebuild's, equal to the container `.bin`.

**Support for all:** single-run (one load each), 3 repeats per cell. Re-derived from the raw rows by the first reader's script, equal. **Second reader: pending.**

### EF-NNN(a) · On a USB host pair's own receiver, error bit [6] was set by an end-of-packet SE0 of 4 bit periods and not by one of 3: after a state-written SOP and byte `$A5`, an SE0 of 1, 2 or 3 bit periods followed by J left [6] clear, and an SE0 of 4, 5 or 8 bit periods set it, during the SE0, at baud 3932 (WXPIN `$CF5C`) and at baud 491 (`$81EB`) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`z_register.bits` [6], line 77; `status_word_variant`, line 84)
*Kind:* conformance (documents-conflict decided)
*Relation to the documents:* documents-conflict.
- `silicon-doc-text.txt:4623`: "[6] error - cleared on SOP, set on bit-unstuff error or EOP SE0 > 2 bit periods or SE1".
- `p2-hardware-manual-text.txt:1507`: "set on bit-unstuff error, EOP SE0 > 3 bits, or SE1".
- The chip matched HM:1507 and contradicted SD:4623's "> 2 bit periods", in the tested domain.
*Applicability:* common (V2).
*Coverage:*
- P0/P1 own receiver (the pair senses its own output, SD:4614), nothing attached.
- Stream J×12, sync K J K J K J K K, `$A5` in NRZI, SE0 × n, J×12, each state written by WYPIN, paced by the DP IN, one bit per state (STREAM premise).
- n = 1, 2, 3, 4, 5, 8; 3 repeats per cell; both bauds: 36 runs.
- SE0 measured on the pads:
  - FS 12-18, 30-36, 48-54, 66, 84, 132-138 clocks;
  - LS 130, 260, 390, 520, 650, 1066-1092 clocks.
- [6] first seen 3.3-4.0 bit periods after the SE0 began on the pads (FS 60-66 clocks, LS 442-468). Still set at the window end after ≥ 12 bits of J (eLast 1). n1 CLEAR at both speeds (characterisation; both documents allow either).
- Printed, not judged: EOP-in [5] is set at the SE0 for every n, n1 included.
- **not tested:**
  - an SE0 between 3 and 4 bit periods (states are whole bits);
  - the transmitter's own EOP made longer than its 2 bits;
  - device mode; other bauds and system clocks; the words `$8F5C` and `$C1EB`;
  - a line driven by another device;
  - the SE1 cause of [6];
  - what clears [6] (one SOP per run, every run a fresh start);
  - the pad-to-status latency (not calibrated, design §7 risk 6).
*Controls:*
- UNSTUFF (K×8, an unstuffed `$FF`: a bit-unstuff error under both documents) reads [6] SET, 3 / 3 per speed.
- The hardware packet decodes `$A5 $5A $3C $C3`, 3 / 3 per speed. Its automatic-EOP SE0 (FS 30-36 clocks, LS 260, about 2 bits) leaves [6] 0 at the J after it and at the end.
- G1-SOP (SOP-in before the SE0, first byte `$A5`, [6] 0 just before the SE0) held 36 / 36.
- STREAM held 150 / 150; MON 3 / 3; J pad code self-calibrated (%10 FS, %01 LS) in every run.
- PACING: no STREAM failure, HUNG or SYNC retry.
*Support:* as common.
*Verdicts:* execution completed · observation n1, n2, n3 CLEAR; n4, n5, n8 SET; UNSTUFF SET; at both bauds · conformance satisfies HM:1507, violates SD:4623.
*Status:* accepted (proposed)
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pg-usb-status-start.spin2`; log `debug_261113-103048`, L47-109 (FS), L281-343 (LS), L587-593, L612-614, L626-632, L651-653.
*Result:*
- `FS VERDICT G1 (VO-J-087; SD:4623 vs HM:1507): HM (> 3 BIT PERIODS): [6] set at an EOP SE0 of 4 bits, not 3` (L613), and the same at LS (L652).
- Raw FS n3 r1 `138:$A5A4 146:$A5A1 166:$A589` (L75).
- Raw FS n4 r1 `136:$A5A4 145:$A5E4 147:$A5E1 167:$A5C9` (L84).
- Raw LS n4 r1 `218:$A5A4 234:$A5E4 239:$A5E1 275:$A5C9` (L318).

### EF-NNN(b) · On a USB host pair's own receiver, status bits [2], [1] and [0] (SE0, K, J) follow the line: each was set within 2 bit periods of its state reaching the pads (measured 0.36 to 0.72 bit periods) for holds of 1, 2, 6, 7, 8 and 12 bit periods, and cleared when the state ended; bit [3] is a steady-state bit, set 7.4 to 7.9 bit periods after the last line change on J, K and SE0 alike, with no SE1 driven, and cleared at the next change — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (lines 80-83; `status_word_variant`, line 84; `packet_complete`, line 70)
*Kind:* conformance (documents-conflict decided)
*Relation to the documents:* documents-conflict.
- `silicon-doc-text.txt:4626-4629` ("[3] steady state - cleared on DP/DM state change, set on 7 bit periods of no change", "[2] SE0 in - high when DP/DM state is SE0", "[1] K in - high when … K", "[0] J in - high when … J") against `p2-hardware-manual-text.txt:1510-1513` ("[3] SE1 in (illegal) - cleared on !SE1, set on 1+ bits of SE1", "[2] … set on 1+ bits of SE0", "[1] … set on 7+ bits of K", "[0] … set on 7+ bits of J").
- Agrees with SD for all four bits, and with HM:1511 for [2].
- Contradicts HM:1512-1513's 7+ bits.
- Contradicts HM:1510 as a description of what sets [3] on a J, K or SE0 line. HM's SE1 clause itself is not tested: SE1 is cut (need screen G4).
*Applicability:* common (V2).
*Coverage:*
- Holds J×12, X×n, J×12 for X = K and SE0, and K×12, J×n, K×12; n = 1, 2, 6, 7, 8, 12.
- Both bauds, 3 repeats: 108 runs. Classes in bits = clocks × baud / 65536.
- dS: FS 6-12 clocks, LS 52-78 clocks (0.36-0.72 bit). All IMM.
- [3]:
  - s3 = 1 before every hold;
  - set again inside holds of 8 and 12 bits (d3h FS 126-132 clocks, LS 988-1014: 7.4-7.9 bits);
  - not inside holds of 1-7 bits;
  - set 7.4-7.9 bits after every hold ends (d3p).
- **not tested:**
  - SE1;
  - holds of 3-5 and 9-11 bits;
  - device mode; other bauds;
  - a line driven by another device;
  - whether a bit sets "at once" or "after 1 bit" (the IMM class, ≤ 2.0 bits, does not separate them);
  - the pad-to-status latency.
*Controls:*
- CTL G2 at n = 12 (where both documents agree): [2:0] = the held bit alone at the hold end, and the next state's bit alone at the window end, 9 / 9 per speed.
- G2-BIT0 premise 108 / 108; STREAM 108 / 108; MON; HWP.
*Support:* as common.
*Verdicts:* execution completed · observation [1] and [0] FOLLOWS LINE, [2] SET WITHIN 2 BITS, [3] STEADY STATE (18 of 18 cells), at both bauds · conformance satisfies SD:4626-4629; violates HM:1510, :1512, :1513; satisfies HM:1511.
*Status:* accepted (proposed)
*How proven:* the V2 program; log `debug_261113-103048`, L110-271, L344-505 (rows), L586, L594-611, L615-618, L625, L633-650, L654-657.
*Result:*
- `FS VERDICT G2 bit [1] …: n1=IMM n2=IMM n6=IMM n7=IMM n8=IMM n12=IMM -> SD (FOLLOWS LINE): set within 2 bits at every n` (L615).
- `… bit [2] …: SET WITHIN 2 BITS (SD and HM agree)` (L616).
- `… bit [3] …: SD-like 18, HM-like 0, other 0, not read 0 of 18 -> SD (STEADY STATE): set 7 bits after the last change` (L618). LS the same (L654-657).
- Raw FS K n8 r1 `0:$0009 93:$0002 112:$000A 115:$0001 135:$0009` (L147).

### EF-NNN(c) · Starting a full-speed USB host pair with one `WRPIN #%1_11011_0` whose pin operand covers both pins, or with one `WRPIN` per pin in either order, gave the same start in all 15 compared fields, 3 of 3 repeats per arm: receiver status and pin INs after DIRH + 20,000 clocks and after a J + 4,000 clocks, the hardware packet's decode (`$A5 $5A $3C $C3`, EOP-in, [6] clear) and the end state; with the upper pin's `WRPIN` left at 0 the pair sent nothing — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`start_sequence`, line 43; `notes`, line 193; `wrpin_data`, line 21)
*Kind:* conformance (documents-conflict decided: both procedures hold)
*Relation to the documents:* documents-conflict.
- `silicon-doc-text.txt:4579` ("They can both be configured via a single WRPIN with D data of %1_11011_0") and `:4593` ("configure them both using 'WRPIN #%1_11011_0,bothpins'").
- `p2-hardware-manual-text.txt:1488` ("configured via WRPIN with identical D data") and `:1493` ("configure them each via WRPIN").
- Both procedures gave the same observed start.
*Applicability:* common (V2); full speed (`$CF5C`) only.
*Coverage:*
- Arms BOTH (one WRPIN, pin operand P0 + 1 pin), EACH-LU (P0 then P1), EACH-UL (P1 then P0), each followed by WXPIN, DIRH, 20,000 clocks, record A, WYPIN J, 4,000 clocks, record B, a hardware packet, record C.
- The three arms run the same instructions (a conditional WRPIN not taken still costs 2 clocks, design §4).
- Compared fields: 7 byte count, 8-11 bytes, 12 EOP-in, 14 [6] at the J after the EOP, 15 [6] at the end, 16-21 records A, B, C (status and INA[3:0]), 22 sync. Field 13 (automatic-EOP SE0 clocks) is printed only and reads 30 or 36 in every arm.
- **not tested:**
  - low speed; other pairs; device mode;
  - a WRPIN per pin with different D data;
  - the WRPIN placed after the WXPIN;
  - a WRPIN on a running pair (EF-093);
  - any timing inside the start (the fields are states, not times);
  - a start that is the pair's first since power-up (G3 ran after 150+ starts of the same pair, design §7 risk 7).
*Controls:*
- G3-POS: BOTH decodes 4 bytes, 3 / 3.
- LOWER (P0 alone in USB mode, P1 a plain pin driven low) differs from BOTH in fields 7-12, 14 and 18-22 in agreeing repeats: SENSITIVITY SHOWN. It has 0 bytes, status `$000C` throughout, B `$000C/%0000`, and the sync fails.
- This control shows the fields see a pair whose upper pin is not in USB mode. It does not show they would see a subtler difference.
*Support:* as common.
*Verdicts:* execution completed · observation SAME (EACH-LU 15, EACH-UL 15 fields compared, no field NOT COMPARABLE); LOWER SENSITIVITY SHOWN · conformance satisfies both SD:4593 and HM:1493.
*Status:* accepted (proposed)
*How proven:* the V2 program; log `debug_261113-103048`, L506-541, L658-676.
*Result:*
- `VERDICT G3 (VO-J-087; SD:4593 vs HM:1493): SAME: one WRPIN covering both pins and one WRPIN per pin (either order) gave identical agreeing fields (EACH-LU 15, EACH-UL 15 fields compared); LOWER: SENSITIVITY SHOWN` (L676).
- `G3 G3-BOTH r1: st=OK fields 4 165 90 60 195 1 36 0 0 12 1 9 11 49964 3 1` (L658).
- `G3 G3-LOWER r1: st=OK fields 0 none none none none 0 none none 0 12 1 12 0 12 0 0` (L667).

### EF-NNN(d) · With the baud field fixed, WXPIN D[14] alone exchanges the DP and DM levels of a driven J and K on a USB host pair: at baud 3932 and at baud 491 a driven J reads DP high, DM low (%10) with D[14] = 1 and DP low, DM high (%01) with D[14] = 0, a driven K the opposite and SE0 %00 in both; the host IDLE after the automatic EOP reads %00 with either D[14]; internal pad routing and jumpered pads give the same reading — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`wxpin_on_the_fly` "Not documented: the effect of D[14] alone", lines 40-41; `speed_idle_levels`, line 32; `x_register.D_14`, line 55; `caveat`, line 19; `detailed_description.sources`, line 13)
*Kind:* characterization; conformance for the known words (SD:4585)
*Relation to the documents:*
- Silent on D[14] alone with the baud fixed. VO-J-088's search: terms `D\.\[14\]`, `D\[14\]`, `full-speed`, `low-speed` in `silicon-doc-text.txt` and `p2-hardware-manual-text.txt`; control hit SD:4585.
- Agrees with `silicon-doc-text.txt:4585` for EF-102's words: full-speed J is "DM low and DP high", low-speed J is "DP low and DM high". It agrees with :4585's "The DP/DM electrical designations can actually be switched by swapping 'low-speed' and 'full-speed' modes".
- Agrees with `:4583` / `:4599`: host IDLE is "two 15k pull-downs", read %00 with nothing attached.
*Applicability:* common. Observer 1 is V2: P2/P3 with A = relative −2 read state (`CFG_MON $6000_0000`), never driven. Observer 2 is V3: P2/P3 as plain inputs through the jumpers.
*Coverage:*
- Words W0 `$CF5C` (D14 1, baud 3932), W1 `$8F5C` (D14 0, 3932), W2 `$C1EB` (D14 1, 491), W3 `$81EB` (D14 0, 491).
- Stream J×12, K×12, SE0×12, J×12, then SOP `$A5 $5A` with automatic EOP.
- 3 repeats per word per observer: 24 runs.
- c0 = pad code at sample 0 (the driven J). STRUCT (J, K = c0 xor 3, SE0 %00, J) in 24 / 24. IDLE = pad code at the last sample.
- V2 also: pads at record A (after DIRH + 20,000, before any WYPIN) %00 in 12 / 12, and at record B (after the J + 4,000) equal to c0 in 12 / 12.
- Printed, not judged: the pair's own receiver read %010 in the K hold and %001 in the J hold for all four words in both programs. It calls its own driven J "J" whatever D[14], which is why D[14] cannot be seen from the status of a self-sensing pair (EF-102).
- **not tested:**
  - device mode (D[14]'s pull-up choice, SD:4583);
  - a device's view of the line;
  - bauds other than 3932 and 491, and other system clocks;
  - D[14] changed on a running pair (every run is a fresh start);
  - analogue levels (digital pad reads only);
  - the bit time (EF-NNN(f));
  - a separate receiver's classification (EF-NNN(e)).
*Controls:*
- V2: MON 3 / 3; G5 CTL IDLE CHANGE on W0 and W3 (A %00, then a complementary B) 6 / 6.
- V3: CONT 3 / 3, both polarities on both jumpers (a crossed jumper would read `%0110` / `%1001`); PADKNOWN.
- No stretched hold, no missing SOP pattern and no SYNC retry in either program.
- The two observers agree on TRANSMIT 3932, TRANSMIT 491, c0 of every word, IDLE and KNOWN WORDS (§4).
*Support:* single-run per program; **two observers in two programs, AGREE on every line** (§4); 3 repeats each; re-derived by the first reader's script; second reader pending.
*Verdicts:* execution completed (both) · observation EXCHANGED at 3932 and at 491; IDLE %00 for every word; KNOWN WORDS SD:4585 AGREE · conformance satisfies SD:4585 for W0 and W3; not applicable for D[14] alone (documents silent).
*Status:* accepted (proposed)
*How proven:*
- V2 program: log `debug_261113-103048`, L542-577, L677-688.
- `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pg3-usb-d14.spin2`: log `debug_261113-103309`, L30-69, L142-153.
*Result:*
- `VERDICT G5-V2 TRANSMIT baud 3932 (VO-J-088; SD:4585): c0(D14=1) %10, c0(D14=0) %01 -> EXCHANGED: D14 alone swaps the DP/DM levels of a driven J and K` (V2:L684), and baud 491 (V2:L685).
- `VERDICT G5 TRANSMIT baud 3932 …: … -> EXCHANGED …` (V3:L149), and 491 (V3:L150).
- `VERDICT G5-V2 IDLE …: W0=%00 W1=%00 W2=%00 W3=%00 -> IDLE %00 for every word` (V2:L687; V3:L152).
- `VERDICT G5 KNOWN WORDS: c0(W0 $CF5C) %10, c0(W3 $81EB) %01 -> SD:4585 AGREE` (V2:L688; V3:L153).
- Raw V2 W1 r1 `runs 1:91 2:33 0:34 1:33 …`, A `$000C/%0001`, B `$0009/%0111` (V2:L551).

### EF-NNN(e) · A USB sniffer pair (`WRPIN %0_11011_0`, TT %00, host, the driver's baud) classifies J and K by its own WXPIN D[14]: with D[14] = 1 it reads the DP-high pad code (%10) as J and with D[14] = 0 the DM-high code (%01), for every driver word (D[14] 1 or 0) at baud 3932 and 491, and reads SE0 as %100 in both — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`wrpin_data` sniffer sentence, line 21; `caveat`, line 19; `wxpin_on_the_fly` lines 40-41)
*Kind:* characterization
*Relation to the documents:*
- Silent on the receiver. SD:4585 / HM:1492 state only that the designations "can be switched by swapping" the modes. VO-J-088 search as in (d).
- Consistent with SD:4585's sentence; the documents state no receive rule to test against.
*Applicability:* common (V3 only).
*Coverage:*
- 4 driver words × sniffer D[14] 1 / 0 × 3 repeats = 24 runs.
- The sniffer's [2:0] is read 3 bits before its own SE0-in (≥ 9.6 / 9.1 bits into the driver's K hold), at mid-SE0, and 9 bits after (≥ 8.4 / 8.8 bits into the J hold). Past 7 bits, both documents have the J/K bit set.
- Printed, not judged:
  - the sniffer decoded `$A5 $5A` only when its D[14] equalled the driver's (3 / 3 in each of W0 s1, W1 s0, W2 s1, W3 s0; 0 / 3 in each mismatched cell);
  - the driver's own receiver read %001 at its J in 24 / 24.
- **not tested:**
  - a sniffer at a baud other than the driver's;
  - whether TT %00 USB pins apply the host pull-downs (design §7 risk 9);
  - device mode;
  - D[14] changed on a running sniffer;
  - why a mismatched sniffer does not decode (only DECODED / NOT is printed).
*Controls:*
- CONT 3 / 3; PADKNOWN.
- SNIFFOK (D14-agnostic: W0 and W3 each read SE0 %100 with complementary J/K under some sniffer setting, and some cell decodes): PASS.
- The sniffer guard did not abort (abort = 0, 24 / 24).
- The read points sit past 7 bits, where both documents agree, so G2's open question could not move the reading. EF-NNN(b) then measured J/K following the line within 2 bits anyway.
*Support:* single-run, one observer (V3), 3 repeats; re-derived by the first reader's script; second reader pending.
*Verdicts:* execution completed · observation FOLLOWS D14 (D14 = 1 calls %10 J, D14 = 0 calls %01 J, all four words, both bauds) · conformance not applicable (documents silent).
*Status:* accepted (proposed)
*How proven:* the V3 program; log `debug_261113-103309`, L70-141, L154-168.
*Result:*
- `VERDICT G5 RECEIVE sniffer D14=1 (VO-J-088): code called J per driver word: W0=%10 W1=%10 W2=%10 W3=%10` (L164).
- `… D14=0 …: W0=%01 W1=%01 W2=%01 W3=%01` (L166).
- `VERDICT G5 RECEIVE: FOLLOWS D14 (D14=1 calls DP-high J, D14=0 calls DM-high J; SD:4585)` (L168).
- `CELL SNIFF W0 $CF5C s14=0: [K %001 SE0 %100 J %010 self %001 n 0 dec 0] …-> NOT DECODED; SELF J` (L156).

### EF-NNN(f) · (conditional on QUESTION 1) With WXPIN D[14] = 1, a USB host pair's hardware-timed SOP + `$A5 $5A` (24 bits) ran at the bit time set by the baud field, both at baud 3932 (16.7 clocks per bit) and at the low-speed baud 491 (133.2 clocks per bit), and with D[14] = 0 at baud 491; with D[14] = 0 at baud 3932 the bit time was not read — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`x_register.D_14` "1 = full-speed (12 Mbps), 0 = low-speed (1.5 Mbps)", line 55; lines 40-41)
*Kind:* characterization
*Relation to the documents:* silent on D[14] alone (as (d)). SD:4587 gives D[13:0] as the baud. SD:4585 and HM:1489 name D[14] "full-speed" / "low-speed" and state no rate.
*Applicability:* common.
*Coverage:*
- BIT TIME = the SOP + `$A5 $5A` span (24 bits, from the first SOP K to the automatic-EOP SE0, half-sample boundaries) × cadence / 48. Pre-registered: within 3 % of 655360 / baud.
- Read words, **one observer each**:
  - W0 (D14 1, 3932) in V3: 167 vs 166.
  - W2 (D14 1, 491) in V3: 1332 vs 1334.
  - W3 (D14 0, 491) in V2: 1332 vs 1334.
- **not read:** W1 (D14 0, 3932) in either program; W0 and W2 in V2; W3 in V3 (§3.1: VARIES from one-sample quantisation). In every unread cell each single run lay within 3 %, but that is not claimed (§1.5.3).
- **Not cross-checked** (§4): no word has a BIT TIME read by both observers.
- **not tested:** other bauds and clocks; D[14] = 0 at the full-speed baud; device mode.
*Controls:* as (d). SOPS pattern found in 24 / 24; no stretch.
*Support:* single-run, one observer per word, not cross-checked; second reader pending.
*Verdicts:* execution completed · observation BAUD FIELD for W0, W2 (V3) and W3 (V2); NO READING for W1 · conformance not applicable.
*Status:* accepted (proposed), **only if the arbiter accepts single-observer BIT TIME readings (QUESTION 1)**
*How proven:* both programs; V3:L151, V2:L686, the PAD and G5 rows above.
*Result:*
- `VERDICT G5 BIT TIME (x10 clocks, measured vs 655360/baud): W0=167/166 BAUD FIELD W1=NO READING W2=1332/1334 BAUD FIELD W3=NO READING` (V3:L151).
- `VERDICT G5-V2 BIT TIME …: W0=NO READING W1=NO READING W2=NO READING W3=1332/1334 BAUD FIELD` (V2:L686).

No EF is drafted for these observations: the record-B DP IN count (printed, not judged, §6 candidate 6), the release-clock drift (§3.3), or the post-EOP decay (§3.3).

---

## 6. Finding candidates against served YAML (candidates only)

All in `deliverables/ai/P2/architecture/smart-pins/smart-pin-11011-usb-host-device.yaml`. I searched the served tree for `EOP SE0`, `SE0 > `, `steady state`, `7+ bits`, `D[14]`, `D_14`, `full-speed (12`, `SE1 in`, `P_USB_PAIR`, `%11011`. No other served file states these claims: `architecture/smart_pins.yaml:97, :463, :494, :568` mention USB but not these facts, and `:494` is P-M's reset-state question.

1. **:77** `"[6] error — cleared on SOP, set on bit-unstuff error or EOP SE0 > 2 bit periods or SE1"`
   - This is SD:4623's threshold, and EF-NNN(a) contradicts it: an EOP SE0 of 3 bits does not set [6], one of 4 does.
   - The wrong threshold changes the code: it decides whether a host treats a 3-bit SE0 as an error.
   - Candidate: serve the measured rule (EF-NNN(a), scope: own receiver, host, both bauds).
2. **:84** `status_word_variant` (`"… [3] SE1 in (illegal), cleared on !SE1, set on 1+ bits of SE1; … [1] K in (RESUME), cleared on !K, set on 7+ bits of K; [0] J in (IDLE), cleared on !J, set on 7+ bits of J."`)
   - EF-NNN(b) contradicts the [3], [1] and [0] clauses: J/K are set within 2 bits, and [3] is set on a steady J, K or SE0 with no SE1.
   - The [2] clause and the [6] "> 3 bits" clause agree with the measurements.
   - Candidate: remove the contradicted clauses, or mark them contradicted by EF-NNN(b), and keep the agreeing ones with the EF. The SE1 part of [3] is not tested.
3. **:80-83** (SD's [3]..[0]) agree with EF-NNN(b). No change; the source can cite it.
   - Optional: [3] "set on 7 bit periods of no change" measured 7.4-7.9 bit periods on the pads.
4. **:43** `start_sequence` (`"… configure them both using WRPIN #%1_11011_0,bothpins (one WRPIN covering both pins). … Parallax's documents also give the configuration as a WRPIN on each pin."`) and **:193**.
   - Per EF-NNN(c), both forms gave the same start at full speed.
   - Candidate: say both work (measured; scope: full speed, host, one pair) instead of serving the two as unreconciled.
5. **:40-41** (`"Not documented: the effect of D[14] alone. Tested in host mode, one pair, nothing attached; the words changed D[14] and the baud together."`), **:55** (`D_14: "1 = full-speed (12 Mbps), 0 = low-speed (1.5 Mbps)"`) and **:32** (`speed_idle_levels`).
   - Candidate: fill :40-41 from EF-NNN(d) and (e):
     - D[14] alone exchanges the driven J/K levels at both bauds;
     - the host IDLE stays %00;
     - a receiver's J/K classification follows its own D[14];
     - a sniffer decoded only with the driver's D[14] (printed, not judged).
   - :55 implies D[14] sets the rate. EF-NNN(f), if accepted, has D[14] = 1 running at the low-speed baud's bit time. Candidate: "1 = full-speed signalling (J = DP high), 0 = low-speed signalling (J = DM high); the rate is D[13:0]". Scope: D14 = 0 at 3932 not read.
   - :32 calls the J level the "IDLE state". The host IDLE output (WYPIN 0, nothing attached) read %00 for both D[14]. This is wording only: the J level reading agrees.
6. **:45** `upper_pin_in_after_dirh` (`"Not documented: whether the upper pin's IN rises after a J written first after DIRH …"`).
   - Observed in V2, **printed and not judged**: the DP IN was high 4,000 clocks after the first J written after DIRH in 177 / 177 runs (both bauds, both D[14]), and low at 20,000 clocks after DIRH in 180 / 180.
   - This is raw INA, but it is a printed count, not a pre-registered verdict.
   - Whether it may ground served text is the arbiter's call. It would change code: an agent may wait on IN for the first J.
7. **:13** (EF-102's source note `"D[14] not observable on the rig"`) stays true for EF-102's rig. No change. A new source line would cite EF-NNN(d)/(e).

---

## 7. Agreement with prior EF entries

| Entry | What it says | This run | Agreement |
|---|---|---|---|
| EF-102 | `$CF5C` and `$81EB` packets GOOD on a self-sensing P0/P1 pair | HWP decodes `$A5 $5A $3C $C3` 3 / 3 at each speed (V2:L580, L619) | agrees |
| EF-102 | IDLE with nothing attached reads SE0; packets must start from a driven J | record A status `$000C` (SE0 + steady) and pads %00 in 180 / 180; every stream starts from a driven J | agrees |
| EF-102 | the DP IN did not rise after a fresh DIRH (70 of 75, within 10,000 clocks from 20,000) | record A DP IN = 0 at 20,000 clocks in 180 / 180 (one read) | agrees |
| EF-102 | "D[14] is not observable on a self-sensing pair"; "FS/LS mode changed" not claimed | the own receiver called its driven J "J" with either D[14] (selfJ %001, selfK %010 for all four words, both programs), so the status cannot show D[14]; D[14] was seen only through pad observers | **agrees; no conflict.** The new entries extend it to observers EF-102 did not have. EF-102 stays frozen; no amendment proposed. |
| EF-093 | FS driven J reads %001, K %010; packet decodes | FS (D14 1): J `$0009`, K `$0002` (e.g. V2:L111, L147); packets decode | agrees |
| EF-020 | SETQ + WAITSE1 WC: C = 0 event first, C = 1 timeout first | used as a premise: 213 USB runs released on the first try (C = 0); LOWER's 9 tries timed out (C = 1) and the run ended SYNC FAIL | consistent (premise use, not a new measurement) |

**Supersession: none proposed.**

RESULTS.md (not edited) would read:
- VO-J-087: G1 → EF-NNN(a); G2 → (b); G3 → (c).
- VO-J-088: transmit, IDLE, known words → (d); receive → (e); bit time → (f) or open, per QUESTION 1.

---

## 8. Not checked, deviations

- **Order of reading (deviation from method step 2).**
  - I read both logs top to bottom with Read before writing the derivation, so the `CELL` and `VERDICT` lines were in view first.
  - The derivation itself (`derive.py`) reads only `RAWP` / `RAWS` lines and applies the design's rules, and its output was compared with the verdicts afterwards. But my rule choices were not made blind to the printed results.
- **Shared interpretation.**
  - `derive.py` re-implements the program's measures (search windows, `bnd`, `sopspan`, the read points) from the design and source, so an interpretation error shared with the program would not show (§1.5.5).
  - The hand traces in §2 are independent arithmetic on the raw rows for 15 runs.
- **Binary tie.** The downloaded images are tied to the source by size only (the logs carry no hash).
- **Operator statements, not in the logs:**
  - board, crystal, no power-cycle;
  - V2 bare with no jumpers. MON cannot show this; V3 CONT shows the jumpers were fitted for V3.
- **Not calibrated:**
  - the pad-to-status latency (it affects only the exact bit fractions quoted, not a class);
  - the analogue line levels.
- **Unexplained, not chased:**
  - the size of the per-run phase step in the release clocks (§3.3);
  - the cause of the longer post-EOP decay on the jumpered pads (an RC decay is plausible, not tested, §3.3).
- **Design gap for planning:**
  - BIT TIME's exact-equality REP rule on a sampled magnitude (§3.1). The design's §7 risk 13 named only a SOPS miss as a route to VARIES. This is a planning-gap paragraph for `feedback_skill_evolution_candidates.md`.
  - I did not write it: this run may change only this file.
- **Reviews.** `pg-review-1..3.md` were read by search, for items addressed to the analysis (bit time, VARIES, N17/N18 release clocks), not in full.
- **Not run:** no project gate and no listing build (`-l`). The rebuild was `pnut-ts -d` only, on copies in `scratchpad/pg1/`.
- **Nothing else touched.** Nothing was edited outside this file and the scratch directory: no ledger, index, register, RESULTS.md, YAML, test source or binary was touched, and nothing was committed.
