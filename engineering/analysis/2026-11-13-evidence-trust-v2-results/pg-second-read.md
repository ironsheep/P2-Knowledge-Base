# P-G Visits 2 and 3 (USB %11011) — second read (AUTHORITATIVE-SOURCES §1.5.3)

Logs `tests/logs/debug_261113-103048.log` (V2:L = line; bare board) and `tests/logs/debug_261113-103309.log`
(V3:L; jumpers P0→P2, P1→P3). Programs `tests/test-evidence-trust-pg-usb-status-start.spin2` (S2: = line) and
`tests/test-evidence-trust-pg3-usb-d14.spin2` (S3:), commit 435ce3c1. Design
`engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pg-design.md` (PD §). Sources: SD =
`silicon-doc-text.txt`, HM = `p2-hardware-manual-text.txt`. Run conditions (dispatch): 200 MHz, pnut-ts -d
v1.55.12, no power-cycle, 2026-11-13.

**Order kept.** Part A was written from the programs, the design, the prior EF entries (EF-020, EF-093,
EF-102) and the two raw logs, before I opened the first reader's draft `pg-analysis.md`. Part B was written
after.

Scripts (my own; scratchpad `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pg2/`;
nothing from `pg1/` used):
- `python3 -I sr2_v2.py <V2 log> [gates pre recb g1 g2 g3 g5]` — parses RAWP (pad runs, records A/B/C) and
  RAWS (status at every change) into 512-sample traces and recomputes every quantity. It takes only the
  SYNC release clocks from the RAWD row.
- `python3 -I sr2_v3.py <V3 log>` — CONT, PAD (RAWP runs + driver RAWS), SNIFF (RAWS `$dd_wwww`).

Every number below names the script section that produced it, or is a log line read by hand.

---

## Part A — re-derived from the raw logs

### A0. Gates (before any reading)

| Gate | Check | Result |
|---|---|---|
| Binary identity | V2:L14 `Size: 30138 bytes`, V3:L14 `22746 bytes`; container `.bin` files 30,138 / 22,746 bytes, `sha256sum` `400a8b7e…7b98a1e0` / `eef10240…c0e5edb4` = the design's (PD §0) | pass |
| Load | V2:L16-19, V3:L16-19: checksum SUCCESS, `Cog0 INIT … jump`; banners V2:L20, V3:L20; both reach `=== END ===` (V2:L690, V3:L170) | pass |
| V2 MON (routing) | V2:L35-37 read `%0000 %0101 %1010 %1111 %1010 %0101 %1111 %0000` three times: INA[3:2] = INA[1:0] = each pattern (`sr2_v2 gates`); V2:L579 PASS | pass |
| **V3 CONT (jumper continuity)** | V3:L30-32 read the same eight words three times: P3:P2 equals P1:P0 at every pattern, both polarities of each pin (P0 high alone `%0101`, P1 high alone `%1010`), so a crossed pair (`%0110`/`%1001`) or an open jumper (a pin stuck at one level) is excluded (`sr2_v3`); V3:L33 PASS | pass |
| Run status | V2: 183 runs = 3 MON + 180, every one `st=OK prm=0`; V3: 39 = 3 CONT + 36, every one `st=OK prm=0 abort=0` (`sr2_v2 gates`, `sr2_v3`) | pass |
| ORDER / CAD | V2 `ord` = LEAD exactly (300 / 1600) in all 180; `cadm` 3080 (FS, 512×6 + 8) / 13322 (LS, +10); V3 PAD 3086 / 13324, SNIFF 5132 / 15374 (+12/+14). All inside 0..24 slack | pass |
| SYNC | `tries=1 sfail=0` in 177 V2 runs and all 36 V3 runs; `tries=3 sfail=1` only in the three G3-LOWER runs (expected, PD §7 risk 8). Release clocks: V2 FS block 14..28, LS block 59..133, G3 14..27, G5 at 3932 14..23, G5 at 491 34..39; V3 3932 14..28, 491 14..140 (`sr2_v2 gates`, `sr2_v3`). The spread at 491 (most of one 133-clock bit) is the sign the design names against an early release (S2:110-114) | pass |
| Glitch merges | `glt=0` in every V2 run and every V3 PAD run | — |
| PRE / JC | FS-block sample 0 pad `%10` in 78/78, LS-block `%01` in 78/78, status bits 5:4 = 0 in all (`sr2_v2 pre`) | pass |
| STREAM | my own intended-run comparison (codes, rounded bit counts, last run ≥ count) passes for all 75 synthetic runs per speed (`sr2_v2 g1`, `g2`); V2:L585, L624 `0 of 75` | pass |
| HWP | `$A5 $5A $3C $C3` decoded from the status toggle in 3/3 FS and 3/3 LS (my decoder, `sr2_v2 g3` path; V2:L580, L619) | pass |
| G1-SOP | every G1 run: SOP-in rises before the SE0, first byte `$A5`, [6] = 0 at the sample before the SE0; UNSTUFF: SOP-in before the SE0 (`sr2_v2 g1`) | pass |
| G1-VIS | UNSTUFF SET 3/3 at both speeds | pass |
| G2-BIT0 / CTL G2 | the cell's bit 0 two samples before the hold in 108/108; n = 12 CTL true in 18/18 (`sr2_v2 g2`) | pass |
| G3-POS | G3-BOTH decodes 4 bytes 3/3 | pass |
| G5 CTL IDLE CHANGE (V2) | all 12 G5 runs: record A pads `%00`, record B `%10` (W0, W2) or `%01` (W1, W3) (`sr2_v2 g5`) | pass |
| PADKNOWN, SNIFFOK, SE0FOUND (V3) | W0, W3 STRUCT 3/3; W0 s14=1 and W3 s14=0 read SE0 `%100` with complementary J/K 3/3 and decode `$A5 $5A`; every SNIFF run finds a sniffer SE0-in run of 11.9–12.1 bits (`sr2_v3`) | pass |

No gate failed in either program.

### A1. G1 — error bit [6] by EOP SE0 length (VO-J-087; SD:4623 "> 2 bit periods" vs HM:1507 "> 3 bits")

`sr2_v2 g1`, 42 runs. Pad SE0 length measured on the routed monitors (sample quantum 6 / 26 clocks).

| n (written) | FS SE0 on the pad, bits | FS [6] | LS SE0, bits | LS [6] |
|---|---|---|---|---|
| UNSTUFF | 1.80–2.16 | SET 3/3 (first seen 2.2–2.5 bits *before* the SE0) | 1.95 | SET 3/3 (2.53 before) |
| 1 | 0.72–1.08 | CLEAR 3/3 | 0.97 | CLEAR 3/3 |
| 2 | 1.80–2.16 | CLEAR 3/3 | 1.95 | CLEAR 3/3 |
| 3 | 2.88–3.24 | **CLEAR 3/3** | 2.92 | **CLEAR 3/3** |
| 4 | 3.96 | **SET 3/3** | 3.90 | **SET 3/3** |
| 5 | 5.04 | SET 3/3 | 4.87 | SET 3/3 |
| 8 | 7.92–8.28 | SET 3/3 | 7.99–8.18 | SET 3/3 |

Pre-registered rule (S2:1642-1643): n2 CLEAR, n3 CLEAR, n4 SET, n5/n8 agree → **HM (> 3 BIT PERIODS)** at both
speeds. Re-derivation agrees with V2:L612-613 and L651-652. SD's "> 2" predicts n3 SET; n3 was CLEAR in 6 of 6
runs. n1 (characterisation): CLEAR at both speeds (V2:L614, L653).

Printed, not judged (observations only): every SET run has [6] still set at the window end after ≥ 12 bits of
J (eLast 1, 18/18 G1 and 6/6 UNSTUFF); [6] is first seen 3.31–3.96 bits after the SE0 starts on the pad
(FS 60–66 clocks, LS 442–468); UNSTUFF never shows EOP-in (6/6).

Scope: integral SE0 lengths only, so the boundary is located between a 3-bit and a 4-bit SE0 as written, not
inside that interval; host mode; one baud per speed; an EOP after a synthetic SOP and one byte.

### A2. G2 — status bits [3]..[0] (VO-J-087; SD:4626-4629 vs HM:1510-1513)

`sr2_v2 g2`, 108 runs. Delay classes as pre-registered (bits = clocks × baud / 65536).

| Bit | FS first-set delay after the pad change | LS | Class, every n (1, 2, 6, 7, 8, 12) | Reading |
|---|---|---|---|---|
| [1] K cells | 6–12 clocks (0.36–0.72 bit) | 52–78 (0.39–0.58) | IMM 18/18 cells | **SD (FOLLOWS LINE)**; HM's "7+ bits" refuted (n1, n2, n6 set) |
| [0] J cells | 6–12 | 52–78 | IMM | **SD (FOLLOWS LINE)** |
| [2] SE0 cells | 6–12 | 52–78 | IMM, n1 read | **SET WITHIN 2 BITS** (both documents) |
| [3] all 18 cells per speed | s3 = 1 before every hold; d3p 126–132 clocks (7.56–7.92 bits) FS, 988–1014 (7.40–7.60) LS; d3h AT7 for n ≥ 8, NEV for n ≤ 7 | — | SD-like 18/18 per speed | **SD (STEADY STATE)** |

Matches V2:L615-618 and L654-657. The [2] raw delays (0.39–0.72 bit) are below one bit at both speeds, but the
pre-registered IMM class (≤ 2 bits) does not separate "at once" from "after 1 bit" (PD §7 risk 5), and the
pad-to-status latency is uncalibrated (risk 6). So nothing beyond SET WITHIN 2 BITS is read for [2]. HM's [3]
"SE1 in" is not tested (SE1 never driven); the reading says only that [3] behaves as a steady-state bit on J,
K and SE0.

### A3. G3 — one WRPIN on both pins vs one per pin (VO-J-087; SD:4579, :4593 vs HM:1488, :1493)

`sr2_v2 g3`: 12 runs. For BOTH, EACH-LU and EACH-UL the 3 repeats are identical in every compared field: 4 bytes
`$A5 $5A $3C $C3`, EOP-in, [6] 0 at the J after the automatic EOP and at the end, record A `$000C`/`%0001`, B
`$0009`/`%1011`, C `$C32C`/`%0011`, sync 1. The automatic-EOP SE0 length (30 / 36 clocks) varies within every
arm, BOTH included; it is printed only (S2:1855). **SAME** (V2:L676). LOWER (upper pin WRPIN 0, plain, driven
low): no bytes, no EOP, B and C `$000C`/`%0000`, sync failed 3/3, so the observables see the upper pin's
configuration: **SENSITIVITY SHOWN**.

Reading: the documented single-WRPIN start and the documented one-WRPIN-per-pin start gave the same result in
every observable. Both documents' instructions work: this is the "both true" outcome of §1.5.1, not a
contradiction. Coverage limits, from S2:2341-2353: the two per-pin WRPINs are back to back (no gap), with DIR
low, identical D on both pins, and WXPIN on the lower pin only. HM:1488 "identical D data" is not tested with
unequal D. Full speed only.

### A4. G5 — D[14] with the baud fixed (VO-J-088), V3 (jumpers) and V2 (routed monitors)

`sr2_v3` (PAD and SNIFF) and `sr2_v2 g5`. Per word, every repeat:

| Word | D14, baud | c0 (driven J, %DP_DM) V3 / V2 | STRUCT J, K = c0^3, SE0, J | IDLE (last sample) V3 / V2 | Own receiver at K / J | Record A / B pads (V2) |
|---|---|---|---|---|---|---|
| W0 `$CF5C` | 1, 3932 | `%10` / `%10` | 3/3, 3/3 | `%00` / `%00` | `%010` / `%001` | `%00` / `%10` |
| W1 `$8F5C` | 0, 3932 | `%01` / `%01` | 3/3, 3/3 | `%00` / `%00` | `%010` / `%001` | `%00` / `%01` |
| W2 `$C1EB` | 1, 491 | `%10` / `%10` | 3/3, 3/3 | `%00` / `%00` | `%010` / `%001` | `%00` / `%10` |
| W3 `$81EB` | 0, 491 | `%01` / `%01` | 3/3, 3/3 | `%00` / `%00` | `%010` / `%001` | `%00` / `%01` |

- **TRANSMIT:** c0(D14 0) = c0(D14 1) xor `%11` at both bauds, in both programs: **EXCHANGED** (V3:L149-150,
  V2:L684-685). With the baud field fixed, D[14] alone puts the driven J on DP-high (`%10`) for 1 and on DM-high
  (`%01`) for 0; K is the complement (STRUCT). Agrees with SD:4585.
- **IDLE:** `%00` for every word, both programs (V3:L152, V2:L687). This shows that both pads read low at the
  window end. It does not show *how* (the 15k pull-downs of SD:4583 are not measured; see A6 item 6).
- **KNOWN WORDS:** c0(W0) `%10`, c0(W3) `%01` → SD:4585 AGREE in both (V3:L153, V2:L688; also V2:L584, L623).
- **RECEIVE (V3 only):** the sniffer with D14 = 1 calls `%10` J for all four driver words, and with D14 = 0 calls
  `%01` J for all four, 3/3 each → **FOLLOWS D14** (V3:L164-168; `sr2_v3`). Printed per cell: the sniffer decodes
  `$A5 $5A` in 12/12 runs where its D14 equals the driver's, and in 0/12 where it differs (V3:L155-162).
- **Own receiver:** the driver pair's own [2:0] reads K `%010` and J `%001` for all four words (24 V2/V3 PAD/G5
  runs, and the driver at its J in all 24 SNIFF runs). The pair's receiver follows its own D14, so a
  self-sensing pair cannot see D14. That agrees with EF-102's limit and does not conflict with it.
- **BIT TIME** (the hardware-timed SOP + `$A5 $5A` span, 24 bits):

| Word | expected ×10 | V3 per repeat (span, samples) | V3 printed | V2 per repeat | V2 printed |
|---|---|---|---|---|---|
| W0 | 166 | 167 167 167 (67 67 67) | **167/166 BAUD FIELD** | 167 167 165 (67 67 66) | NO READING |
| W1 | 166 | 167 167 165 (67 67 66) | NO READING | 167 167 165 (67 67 66) | NO READING |
| W2 | 1334 | 1332 1332 1332 (123 ×3) | **1332/1334 BAUD FIELD** | 1343 1332 1332 (124 123 123) | NO READING |
| W3 | 1334 | 1332 1343 1332 (123 124 123) | NO READING | 1332 1332 1332 (123 ×3) | **1332/1334 BAUD FIELD** |

  Every one of the 24 per-repeat spans is within −1.00 %..+0.64 % of 65536/baud (`sr2_v2 g5`, `sr2_v3`). The
  five withheld cells are withheld by the REP rule (S2:1367-1388, S3:857-878: all three repeats must be *equal*),
  because repeats differ by **one sample** (66 vs 67 at FS; 123 vs 124 at LS). The true span is 66.7 and 123.2
  samples, so a one-sample difference between repeats is expected sampling quantisation (my arithmetic). I do not
  override them (§1.5.3). Read verdicts: V3 W0, V3 W2, V2 W3, each **BAUD FIELD**.
- Pacing: 0 stretched holds and 0 missing SOP patterns of 12 in each program (V3:L147, V2:L682).

### A5. §5A cross-check (V2 vs V3), re-derived

| Line | V2 | V3 | Cross-check |
|---|---|---|---|
| TRANSMIT 3932 | EXCHANGED (V2:L684) | EXCHANGED (V3:L149) | **AGREE** |
| TRANSMIT 491 | EXCHANGED (L685) | EXCHANGED (L150) | **AGREE** |
| c0 W0 / W1 / W2 / W3 | `%10 %01 %10 %01` (L678-681) | the same (L143-146) | **AGREE** ×4 |
| BIT TIME W0 | NO READING | BAUD FIELD | NOT CROSS-CHECKED |
| BIT TIME W1 | NO READING | NO READING | NOT CROSS-CHECKED |
| BIT TIME W2 | NO READING | BAUD FIELD | NOT CROSS-CHECKED |
| BIT TIME W3 | BAUD FIELD | NO READING | NOT CROSS-CHECKED |
| IDLE | `%00` every word (L687) | `%00` every word (L152) | **AGREE** |
| KNOWN WORDS | SD:4585 AGREE (L688) | AGREE (L153) | **AGREE** |

No DISAGREE. No BIT TIME line is cross-checked: for no word do both programs give a reading. D14 = 0 at baud 3932
(W1) has no bit-time reading in either program.

### A6. Printed, not judged — observations and anything unexplained

1. **Record B DP IN:** high in 177 of 180 non-MON V2 runs. Those are 78 FS, 78 LS, 9 G3 (BOTH, EACH), 12 G5. It
   was low in the 3 LOWER runs, where nothing drives a J (`sr2_v2 recb`). The PACING lines print 78/78 per speed
   (V2:L585, L624, S2:1454-1463). No rule judges it.
2. **Record A DP IN:** low in 180/180 non-MON V2 runs after DIRH + 20,000 clocks. Status is `$000C` and the pads
   `%00` (`sr2_v2 recb`). This agrees with EF-102's printed-only "did not rise within 10,000 clocks after a fresh
   DIRH (70 of 75)". It is a level reading against SD:4589's "goes high whenever the … buffer has room" and fits
   HM:1490's "raised whenever the output buffer empties". Not judged, and no reading is made of it.
3. **[6] after the error:** still set after ≥ 12 bits of J in 24/24 SET runs (A1). Both documents say only SOP
   clears it (SD:4623, HM:1507). Printed only.
4. **Automatic EOP SE0:** 30–36 clocks at FS (1.8–2.2 bits), 260 at LS (1.95 bits), per SD:4603 "SE0, SE0, J".
   Printed only.
5. **The J after the automatic EOP is longer on the jumpered observer.** V2 routed monitors: 5–6 samples at both
   speeds (FS about 30 clocks, LS about 130). V3 jumpered pads: 14–16 samples at FS (84–96 clocks) and 7–8 at LS
   (182–208 clocks) (`sr2_v2 g5`, `sr2_v3`; e.g. V2:L542 `0:5 2:5 0:245` vs V3:L34 `0:5 2:14 0:236`). A slower
   fall of an undriven line through the extra jumper and pin capacitance would fit, but that is an inference.
   **Unexplained, recorded, not chased.** It changes no pre-registered reading: IDLE is read at the last sample,
   and the bit-time span ends at the EOP SE0, before this J.
6. **IDLE's mechanism is not shown.** The fall to `%00` after the EOP J shows the line is pulled low, but the 15k
   value and the pull-down itself are not measured.
7. **V2 G5 at 491: release clocks 34..39** over 6 runs, against 59..133 in the 78 LS-block runs. With 6 values
   this is not a finding. No early release is indicated: the floor is 14 clocks, and 34 sits above it.
8. **Rig text slips (no data effect):** S2:290 and S3:170 (printed V3:L25) say "within 3 % of 65536/baud". The
   code compares tenths against 655360/baud (S2:2046, S3:1038), and the verdict lines say so (V2:L686, V3:L151).
   The V3 header's "a constant few" release clocks (S3:96) is the round-2 wording that PD §10.1 N18 corrected
   for V2 only.

### A7. Prior EFs — any conflict?

- **EF-102** (frozen): no conflict. Its limit "D[14] is not observable on a self-sensing pair" is borne out:
  the pair's own receiver reads J as J for both D14 values (A4). V2 and V3 observe D14 through a second
  observer, which EF-102 did not have. Its "IDLE with nothing attached reads SE0" agrees with record A `$000C`.
  Its printed-only DP IN after DIRH agrees with A6.2. `$CF5C` and `$81EB` give GOOD packets (HWP 3/3 each).
- **EF-093:** FS driven J `%001`, K `%010`, packet `$A5 $5A $3C $C3` — reproduced (HWP, selfJ/selfK).
- **EF-020:** used only as the rig's WAITSE1 release direction. No SYNC FAIL outside LOWER, so nothing here
  bears on it.

---

## Part B — ruling on the first read (`pg-analysis.md`), written after Part A

### B0. Overall

The first read's readings agree with Part A cell for cell: G1 HM at both speeds (A1), G2 SD / SET WITHIN 2 BITS /
SD (A2), G3 SAME with SENSITIVITY SHOWN (A3), G5 EXCHANGED / IDLE %00 / KNOWN WORDS AGREE / FOLLOWS D14 (A4),
the five BIT TIME non-results and their cause (A4), the §5A cross-check (A5), and "no conflict with EF-102, no
supersession" (A7). I found no raw value it misread. I checked every raw string it quotes in records (a)–(e) and
§2 against the log: V2:L74-75, L84, L147, L318, L371-372, L452-453 and the k0 / tin / tout arithmetic all
reproduce. Its gate table matches A0.

What I change: the wording of five records, where a claim reaches past the pre-registered reading or a premise
is not disclosed; my ruling on (f), which is HOLD; one count slip; and three of the finding candidates.

### B1. Rulings per draft record

| Record | Ruling | Exact changes |
|---|---|---|
| **(a)** G1 [6] | **ACCEPT WITH CHANGES** | *Claim:* delete ", during the SE0". The time [6] is first seen (eFirst) is printed, not a pre-registered reading. Measured on the pads it is also not "during" in every run: FS n4 r3 has eFirst 66 = its SE0 length 66, so [6] was first seen at the first J sample (`sr2_v2 g1`, V2:L591). Heading becomes: "… and an SE0 of 4, 5 or 8 bit periods set it, at baud 3932 (WXPIN `$CF5C`) and at baud 491 (`$81EB`) — `CONFIRMED`". *Coverage:* replace "[6] first seen 3.3-4.0 bit periods after the SE0 began on the pads (FS 60-66 clocks, LS 442-468). Still set at the window end after ≥ 12 bits of J (eLast 1)." with "Printed, not judged: [6] first seen 3.3–4.0 bit periods after the SE0 began on the pads (FS 60–66 clocks, LS 442–468), while the pads still read SE0 in 17 of 18 SET runs and at the first J sample in one (FS n4 r3); [6] still set at the window end after ≥ 12 bits of J in 18 of 18 SET runs." Everything else stands. |
| **(b)** G2 [3]..[0] | **ACCEPT WITH CHANGES** | *Claim:* replace "each was set within 2 bit periods of its state reaching the pads (measured 0.36 to 0.72 bit periods) for holds of 1, 2, 6, 7, 8 and 12 bit periods, and cleared when the state ended;" with "each was set within 2 bit periods of its state reaching the pads, for holds of 1, 2, 6, 7, 8 and 12 bit periods;". The clear time (dC) is printed only, and no reading judges it. Replace "set 7.4 to 7.9 bit periods after the last line change" with "set 7.4 to 7.9 bit periods after the last line change reached the pads". *Coverage:* add "Printed, not judged: the bit cleared 6–12 clocks (FS) and 52–78 clocks (LS) after its state left the pads." Keep "dS … 0.36-0.72 bit" here, with the existing pad-to-status-latency caveat. *Verdicts:* "satisfies HM:1511" → "consistent with HM:1511 at the pre-registered resolution (set within 2 bits; 'at once' and 'after 1 bit' are not separated)"; "violates HM:1510" → "violates HM:1510 as a description of [3] on J, K and SE0 lines (SE1 not tested)". |
| **(c)** G3 start | **ACCEPT WITH CHANGES** | *Claim:* "with the upper pin's `WRPIN` left at 0 the pair sent nothing" → "with the upper pin's `WRPIN` left at 0 the upper pin's IN never rose, the rig's SYNC failed in 3 of 3 and no packet was written or received". The rig sends nothing after a SYNC FAIL (S2:2405), so "sent nothing" describes the rig, not the pair. *Coverage, not tested:* add "the two per-pin WRPINs with any gap or other instruction between them (they are consecutive instructions, S2:2344-2349)". |
| **(d)** G5 transmit, IDLE | **ACCEPT WITH CHANGES** | *Relation:* "Agrees with silicon-doc-text.txt:4585 for EF-102's words: full-speed J is 'DM low and DP high', low-speed J is 'DP low and DM high'" → "Agrees with silicon-doc-text.txt:4585 (full-speed IDLE state 'DM is low and DP is high', low-speed 'DP is low and DM is high') read with :4602 (J = 'like IDLE, but driven') for EF-102's words". SD:4585 states the IDLE state, not J. "Agrees with `:4583` / `:4599`: host IDLE is 'two 15k pull-downs', read %00 with nothing attached" → "Consistent with `:4583` / `:4599` (host IDLE: two 15k pull-downs): both pads read %00 at the window end; the pull-downs themselves are not measured". *Coverage:* "and at record B (after the J + 4,000) equal to c0 in 12 / 12" → "and at record B equal to c0 in 12 / 12 (gated for W0 and W3; W1 and W2 printed, not gated, design §5A)". *Not tested:* add "how the host IDLE level is produced (pull-down presence or value)". |
| **(e)** G5 receive | **ACCEPT WITH CHANGES** | *Coverage:* add the premise the reading rests on: "The line's pad code in the SNIFF runs is not read in those runs, because P2/P3 are in sniffer mode. It is the PAD arm's c0 for the same driver word, from separate runs of the same feeder code (pre-registered, design §5.2). The driver's own receiver reading J (%001) at the sniffer's J read point in 24 of 24 SNIFF runs supports that the driver held its J there." *Claim:* "it reads the DP-high pad code (%10) as J" → "it reads as J the line state whose pad code is DP high (%10, read in the PAD runs)", and likewise for D[14] = 0. Everything else stands. |
| **(f)** G5 bit time | **HOLD** | See B3 Q1. If the arbiter accepts it now instead, the exact text: heading "With WXPIN D[14] = 1 and the baud field 491 (`$C1EB`), a USB host pair's hardware-timed SOP + `$A5 $5A` ran at the bit time of the baud field (133.2 clocks per bit against 133.5); EF-102's words `$CF5C` and `$81EB` also ran at their baud fields; with D[14] = 0 at baud 3932 (`$8F5C`) the bit time was not read — `CONFIRMED`". *Support:* "single-run, one observer per word (W0, W2: V3; W3: V2), not cross-checked (design §5A); re-derived by the second reader". *Coverage:* add "W0 and W3 restate EF-102's words; W2 is the only D[14]-alone reading". The KB change it grounds stops short of "the rate is D[13:0]" (B2, candidate 5). |

### B2. Other items of the draft

* **§3.1 diagnosis of the five BIT TIME non-results:** agreed. It matches A4 and my span counts (66/67, 123/124
  samples), and the cause is the REP rule's exact equality on a sampled magnitude.
* **§3.3 item 1 (release-clock drift): one count slip, conclusion agreed.** The LS block has **78** values. They
  fall 133 → 59, by −1 per run, with **three** zero steps at 123, 98 **and 73** (`sr2_v2 … srel`). The draft
  says "75 consecutive runs … one repeat of 123 and 98". The FS block cycles 14..28. G5 at 491 continues the same
  −1 drift (39 → 34), which explains my A6.7: it is part of the sweep. Agreed that a phase-tracking release
  supports the early-release premise better than its absence would refute it. The support comes from the sweep,
  not the minimum: V3 reaches the 14-clock floor once at 491, as a sweep should. This is an observation only.
* **§3.3 item 2 (post-EOP J):** the same as my A6.5. Agreed: unexplained, it touches no reading, and it is the
  only V2/V3 raw difference.
* **§0 and §7:** agreed. The EF-020 row's counts (213 first-try releases; LOWER's 9 timed-out tries) check out:
  177 V2 + 36 V3; 3 × 3.
* **§8 order deviation** (verdict lines in view before the derivation): disclosed. My Part A was blind to the
  draft, but not to the programs' verdict lines either, since they sit in the same logs. My derivation reads only
  RAWP and RAWS (plus F_SREL), and it is a separate implementation (it does not reuse `bnd`/`sopspan`; spans are
  run-start differences in samples). A shared interpretation error is still possible where both readers follow
  the same design rules (§1.5.5).

**Finding candidates (§6).** I checked every served line quoted, in
`deliverables/ai/P2/architecture/smart-pins/smart-pin-11011-usb-host-device.yaml`: :13, :19, :21, :32, :40-41,
:43, :45, :55, :70, :77, :80-84, :193 all read as quoted. I checked `architecture/smart_pins.yaml` :97, :463,
:494, :568: USB mentions only, as the draft says. A wider search
(`grep -rn -E "EOP SE0|7\+ bits of|D\[14\]|D_14|SE1 in"` over `deliverables/ai/P2`) finds only non-USB D[14]
bits elsewhere (`getbrk.yaml:41`, `mergew.yaml:12`). It finds one more line in the same file, **:195** "Full-speed
and low-speed signalling are selected by WXPIN D[14]", which (d) supports and which needs no change.

| # | Ruling |
|---|---|
| 1 (:77) | Agreed. Settled fact (§1.7.1, documents contradict each other, settled): [6] set by an EOP SE0 > 3 bit periods; 3 does not set it. |
| 2 (:84) | **Change the remedy.** "Mark them contradicted by EF-NNN(b)" is not a served form: conflicts and provenance stay in the repo (§1.7.1). Serve the settled facts in :77–:83, where [3] is "set on 7 bit periods of no change on J, K or SE0", which stops code using [3] as an SE1 detector. Remove `status_word_variant` (:84) whole: its agreeing clauses duplicate :78-81, and its contradicted ones are wrong. That [3] *also* flags SE1 is not tested; whether that needs serving is the code-difference test's call. |
| 3 (:80-83) | Agreed. |
| 4 (:43, :193) | **Partly.** Both forms work, so code is right either way. By the code-difference test (§1.8 B), the remedy is to remove ":43 Parallax's documents also give the configuration as a WRPIN on each pin", rather than serve a new "both work" sentence. :193 already states the one-WRPIN form and needs no change. Arbiter's call. |
| 5 (:40-41, :55, :32) | :40-41 filled from (d) and (e): agreed. **:55:** the "the rate is D[13:0]" rewording rests on (f), which I HOLD, and needs W1 (D[14] = 0 at 3932), which is unread in both programs. From (d) alone, :55 can say "1 = full-speed signalling (J = DP high, DM low), 0 = low-speed signalling (J = DM high, DP low)". The rate clause waits for the fixed re-run. :32: agreed, wording only. The "sniffer decoded only with the driver's D[14]" clause is printed per cell, a pre-registered characterisation, not a verdict, and should not be served as a rule. |
| 6 (:45) | **Not from this run** (B3 Q3). **New finding:** :45's first sentence ("In every fresh start tried, the upper pin's IN was not high in the 10,000 clocks …; after a packet it was high within 8 clocks") and the parenthesis at :13 already serve EF-102's *Observed, printed, not judged* clause. That is the same class of evidence Q3 asks about. If the rule holds for this run, it reaches those served words too: a §1.8 B item for the arbiter, not edited here. |
| 7 (:13) | Agreed. |

### B3. The three questions

**Q1. Bit-time draft (f): ledger as single-observer readings, or hold?**

*The rule, confirmed.* §1.5.3: "An EF entry is written only when the program's pre-registered verdict and that
re-derivation agree. A withheld verdict is never overridden from the raw lines: the test is fixed and re-run."
So V2 W0, W1, W2 and V3 W1, W3 cannot be recorded as BAUD FIELD. My per-repeat values (all 24 within
−1.00 %..+0.64 %) are raw values for the repo, not readings. §1.5.2 rule 3 does not open a way round this. Its
"raw values as the finding" applies to a result *outside* the pre-registered outcomes, and VARIES → NO READING
is a pre-registered non-result.

*What §1.5 and the design allow.* The three printed verdicts (V3 W0, V3 W2, V2 W3 BAUD FIELD) each meet §1.5.3:
the program's verdict and my re-derivation agree. The design's §5A cross-check is "analysis only, not a gate".
It blocks an entry only on a DISAGREE. NOT CROSS-CHECKED does not bar a single program's reading. So §1.5 and the
pre-registration **permit** those three words as single-observer readings, labelled NOT CROSS-CHECKED.

*My ruling: HOLD.* Permitted is not the same as worth freezing now:
- (i) W0 `$CF5C` and W3 `$81EB` are EF-102's words, whose baud EF-102 already measured (packet durations 398–416
  and 3,206 clocks against 400 and 3,203).
- (ii) The D[14]-alone question, "does the bit time move?", is half answered: W2 reads, and W1 (D[14] = 0 at
  3932) is unread in both programs.
- (iii) The rig defect (Q2) has a small fix. A re-run of both programs (under 10 s and 5 s) would read all eight
  word-observer cells and give the two-observer record the arbiter's §5A decision was built for.
- A frozen partial record (§1.5.6) would be superseded within the campaign.

If the arbiter prefers to record now, B1 (f) gives the narrowed text.

**Q2. Is the BIT TIME withholding a rig defect?**

**Yes.** The judging rule is too strict for the quantity it judges:
- BIT TIME takes a cell value with `cread(…, F_5BT, 0)` / `cread(…, F_BT10)`, which require the three repeats to
  be *equal* (S2:1367-1388, :2045; S3:857-878, :1037).
- The measured span is a whole number of samples, but the true span is 66.7 samples at 3932 and 123.2 at 491. So
  each repeat lands on 66 or 67 (123 or 124) by the sampler's phase. The two outcomes differ by 1.5 % (0.8 %),
  inside the 3 % band the reading itself uses.
- If the phase is uniform, all three repeats agree with a chance of about a third at 3932 and about a half at 491
  (my arithmetic). Three of eight cells read.
- The class, the only thing the reading is about, cannot change between 66 and 67.
- The design's §7 risk 13 named only a SOPS miss as a route to VARIES. The §8.3 hand trace computed 134
  half-samples for a 133.3 true span without asking what the next run would give. G2 avoids the same trap by
  comparing classes (`mode 1`, S2:1402-1403).

*Fix*, in both programs:
- Apply the REP rule to the per-repeat class, not the raw tenths: each repeat classifies BAUD FIELD (within 3 %)
  or MOVED (with its ratio).
- The cell reads only when all three repeats read and give the same class (for MOVED, ratios within 3 % of each
  other). Otherwise NO READING (VARIES), with the per-repeat values printed first.
- Print the per-repeat spans and their min..max on the verdict line.
- Pre-register this in both headers, and fix the header's "65536/baud" to "655360/baud tenths" (S2:290, S3:170).
- Hand-trace constructed records (§1.5.2 rule 7):
  - 167, 167, 165 at 3932 → BAUD FIELD;
  - 167, 1334, 167 → NO READING (VARIES);
  - 1334, 1334, 1343 at 3932 → MOVED, ratio about 8.0.
- Then re-run V2 (bare) and V3 (jumpers).
- The same pass could pre-register the record-B DP IN reading (Q3) at no extra run cost.
- The BIT TIME, TRANSMIT, IDLE and KNOWN WORDS paths do not otherwise change.

**Q3. Can the printed, non-judged record-B count (DP IN high 4,000 clocks after the first J, 177/177) ground
served text?**

**No.**
- §1.5.2 rule 3 requires each outcome and its meaning to be written into the program before the run. Rule 6:
  "Every step the test runs is judged by its own verdict logic. A step the test cannot interpret produces an
  observation nobody can use."
- §1.5.3 writes an EF entry only from a pre-registered verdict that a re-derivation agrees with.
- §1.7.1 serves a measured fact "once the run is accepted".
- The record-B count was added as a PACING diagnostic (design §8.1 N10: "Adopted on the PACING line"). It has no
  pre-registered reading, no verdict line and no control assigned to it. So it is not an accepted result and
  grounds no served line.

What it can do:
- It stays in the repo: in this analysis, and in `VERIFICATION-OPPORTUNITIES.md` as the evidence behind a bench
  question.
- It supports the rig's own pacing premise.

The bench question is cheap, and the V2 rig already has the parts:
- Pre-register "DP IN after the first J written after DIRH: RISES / DOES NOT RISE".
- Record A (no write, 180/180 low) is a ready negative control in the same run.
- Add one timing point, such as the clocks from the J write to the rise.
- Add one alternative: a SOP written first.

Raw, for the record: 177/177 high (78 FS, 78 LS, 9 G3, 12 G5), 0/3 in LOWER. Record A low 180/180 (`sr2_v2 recb`).

Consistency note (B2 candidate 6): the same rule already reaches the served :45 / :13 text that rests on
EF-102's printed-not-judged DP-IN observation.

### B4. Disagreements with the first reader (summary)

1. (a) "during the SE0" in the Claim: it is not pre-registered, and on the pads it is not true for FS n4 r3.
2. (a) The eLast persistence is not marked printed-not-judged.
3. (b) "cleared when the state ended": dC is printed only. "satisfies HM:1511" should be "consistent at class
   resolution".
4. (c) "the pair sent nothing": the rig sent nothing after SYNC FAIL. The back-to-back WRPIN limit is missing
   from not tested.
5. (d) The 15k pull-downs are claimed as agreement but not measured. SD:4585 is quoted as stating J levels, but
   it states the IDLE state (with :4602). Record B for W1/W2 is not gated.
6. (e) The c0-from-PAD premise is not disclosed.
7. (f) I rule HOLD, where the draft asks for conditional acceptance.
8. §3.3: the LS release sweep has 78 values and three zero steps (123, 98, 73), not 75 runs and two.
9. Candidate 2: "mark contradicted by EF" is not a served form; remove :84.
10. Candidate 4: remove the :43 "also give" clause rather than add "both work".
11. Candidate 5: the :55 rate clause waits on (f) and W1.
12. Candidate 6: I add that :45 / :13 already serve EF-102's not-judged observation.

### B5. Unexplained (recorded, not chased)

- The J after the automatic EOP lasts longer on the jumpered pads than on the routed monitors (A6.5; draft §3.3
  item 2).
- The per-run phase step of the release clocks: −1 per run in V2's LS block, about −9.7 mod 16.67 at FS, −22 and
  −52 in V3 (draft §3.3, my `srel` section for V2). No reading depends on either.

---

## C. What I could not check

- A recompile: the arbiter confirmed both rebuild hashes. I hashed the container `.bin` files only (A0).
- That the downloaded images are those files beyond their size: the logs carry no hash.
- Operator statements: board Rev C, the 200 MHz crystal setting (`_clkfreq`, S2:313), no power-cycle, V2 run with
  no jumpers fitted. MON cannot show a fitted jumper; V3 CONT shows the V3 jumpers.
- V3's per-run release-clock sequence (I took min..max only); the draft's −22 / −52 steps are not re-derived.
- `pg-review-1..3.md`: not read. The design's §8–§10 dispositions were my source for the review rounds.
- The pad-to-status latency and the analogue line levels: not measurable from these logs.

## D. Deviations from the dispatch's process rules

- I printed nine log lines with one `awk 'NR==…'` command, and four `smart_pins.yaml` lines likewise, rather
  than with Read. Both were read-only, with no pipes.
- Two `Edit`s added sections to my own scratch script (`pre`, `srel`) after the first runs.
- Nothing outside the scratchpad and this report was changed. Nothing was compiled or committed, and no gate
  was run.
