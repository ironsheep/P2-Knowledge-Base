# P-N rig review 2 (fresh reviewer, round 2)

**Verdict: NOT READY, on one SHOULD FIX that the round-1 changes introduced.** There is no BLOCKING finding.

The new problem is in the tap-10 e-premise code (SF3's fix). A tap-10 cell with no reading can make the rig print "DIFFERS AT EVERY e" even though one candidate e fits every cell that has a reading. The fix is a few lines in cog 0's `fit_count` and its two readers. It does not touch the worker, the PASM or the pins.

All five round-1 findings are fixed as the design's §12 describes. The PASM-identity claim holds, and the arbiter's ruling is stated in the header.

- **Rig:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pn-filter-lag-wrap-order.spin2`. `S<n>` means line n of the round-2 source (2,801 lines).
- **Design:** `pn-design.md`, §12 "Round-1 changes". **Round 1:** `pn-review-1.md`.
- **Build check:** `pnut-ts -d -l` v1.55.12, run in `/tmp/claude-1000/pn-review-2/` (scratch). Exit 0. `.bin` is 28,246 bytes, sha256 `e8103929e22ac8a5022eab7da59b9cfdb46df356946a9e0b8e6ba6d1cd6b2b94`, the same as the design's line 4. DEBUG data is 8 of 10,746 bytes. CLKMODE is `$010009FB`.
- **PASM identity:** confirmed, long for long. I compared the three inline blocks in my round-1 listing (build `1015df8b…c1f9`) with the round-2 listing, each block including its 4-byte inline header:

  | Block | Round-1 hub address | Round-2 hub address | Longs | Differing longs |
  |---|---|---|---|---|
  | `cap_timed` | `$00724` | `$00738` | 38 | 0 |
  | `cap_trans` | `$007C8` | `$007DC` | 17 | 0 |
  | `cap_static` | `$00818` | `$0082C` | 16 | 0 |

  - Each block moved by `$14` and nothing else changed.
  - A source diff against my round-1 copy shows no change in `worker`, `n1_run`, `cap_*`, `scan`, `n4_run` or the run plan. Every change is in the header, VAR, `report`, the judging routines and the printing routines.

## Round-1 findings

| Id | Status | Evidence in the code |
|---|---|---|
| **B1** | **Fixed** | `ctlt3Ok := v_ctlt3()` now runs at S1238, after CTLT, NIB, CTLP and SEL (S1233-1237) and before `v_ladder` (S1240). `lad_ok()` (S1557-1561) = `timed_ok() and ctlt3Ok and selOk[0]`. It gates each LAD line (S1711-1713, `lagSt = 3`), the MODEL line (S1748), PREMISE (S2185) and LONG (S2134). `modelOk` is set FALSE at S1738 and becomes TRUE only inside the gated branch (S1759). Every gate is computed before the first reading line prints. |
| **SF1** | **Fixed** | `v_af` S2313 adds `(r > 0 and not ctlt3Ok)`. |
| **SF2** | **Fixed** | `set_add` and `in_set` (S1852-1868) keep S_fall and S_rise apart, filed by REF edge direction (S1793). Each construction-T run needs one rise value in S_rise and one fall value in S_fall (S1815-1830). A direction that never appeared reads −1, and `in_set` (`v >= 0`) rejects it. 37 must be in S_rise ∪ S_fall (S1806). A real rise/fall difference now passes CTLT3 and reads `e VARIES` in the ladder, which still judges one e over both directions (S1716-1719). |
| **SF3** | **Fixed, with a new defect** | `fit_count` (S2006-2030) tries the eight candidates eStar + 128m. `v_prem` (S2172-2208) prints PREMISE, and `premOk` gates taps 14, 19 and 22 (S2158, S2238). The tap-14/19/22 DIFFERS labels now name the premise (S2167, S2250). Each cell line prints `lag − (N−1)·2^T − 2` (S2093-2096). The PREMISE can reject: e′ ≠ eStar fitting gives FAILS, and no candidate fitting gives NOT ESTABLISHED. The candidates' predictions differ by at least 128 > K = 8 at every φ, so at most one can fit, and SEVERAL e FIT is unreachable, as registered. The new defect is SF-A below. |
| **SF4** | **Fixed** | `match` now also returns `nexp` (S2460, S2468). `n4_reading` (S2668-2691) reads a hypothesis as holding only when `nexp > 0`, and prints the new `LOW EXCLUDED - NO DRIVEN PIN AT ANY OFFSET …` (S2686-2687). The 1-pin/32-pin comparison counts only offsets where either side shows a rig code (S2639-2641), and prints `NOT COMPARED` when there are none (S2658-2659). I traced 1-pin `%110` under hardware WRAP: offsets read `-`, so WRAP is (0, 0) and LOW is (1, 8), giving LOW EXCLUDED, and with `ncmp` 0, NOT COMPARED. Under hardware LOW, WRAP is (1, 0) and LOW is (0, 8), giving LOW SEGMENT FIRST. `%101` is unchanged. In 32-pin `%101..%111`, `wn` and `ln` are always > 0, so those readings are as before. |
| N1 (ruling) | **Applied** | See "Arbiter ruling" below. |
| N2 | Done | NOT SEPARABLE is kept in code, guarded by `wn > 0 and ln > 0` (S2680), and marked unreachable in the header (S248-250). |
| N3 | Done | PLAN (S162-164) and SEL WITHHELD (S170-171) are registered. |
| N4 | Done | Header S282-283: the DJNZ field is −8 instructions, and the JMPs are encoded in bytes. |
| N8 | Done | NOT MEASURED (S254-257) gains filt1–filt3 at other taps. |
| N9 | Done | Header S205-207: "within 2K − 1 clocks, that is 0 or one sample". |
| N4CTL addition | Correct | S2601-2608 require `wn > 0` for each 32-pin control group `%000..%100` and for 1-pin `%000`/`%100`. For these groups `wn` is 8–32, so a good run is unaffected. |

## New finding

### SF-A — SHOULD FIX: a tap-10 cell with no reading can make the rig print "DIFFERS AT EVERY e" or "no single e fits" when one e fits every cell that has a reading

**Where:**
- `cells_fit` S2102-2107: a cell that fails CAR makes a candidate's result 2 (no reading), unless some other cell differs.
- `fit_count` S2024-2029 counts a candidate as fitting only when its result is 0.
- LONG tap 10, S2152-2153: `nfit == 0` → `DIFFERS AT EVERY e = eAll mod 128`.
- PREMISE, S2205-2206: the else branch prints `NOT ESTABLISHED (no single e fits tap 10)`.

**The failing case (constructed record):**
- The true e is 130, eAll is 2, so eStar is 2. Take tap 10 at 2 flip-flops, cells φ = 256, 512, 768, and let the φ = 512 cell fail CAR.
- At eStar, the two cells that have a reading are off by 128 > K, so `st0` = 1.
- At m = 1 (e = 130), both of those cells agree and one has no reading, so `st` = 2 and it is not counted. Every other m differs.
- So `nfit` = 0, and LONG tap 10 prints **`DIFFERS AT EVERY e = eAll mod 128`**. That is false: e = 130 fits every cell that has a reading.
- PREMISE prints `NOT ESTABLISHED (no single e fits tap 10)`. The consequence there is safe (NO PREDICTION at taps 14, 19, 22), but the text is false.
- The LONG tap-10 line is a pre-registered reading that refutes the model at tap 10 on a record where the model holds. The design's ordering rule ("a group with any cell that differs prints the differing reading") is right for one fixed e. It does not carry over to "at every e", which needs each candidate to be refuted by a cell that has a reading.
- The case needs a CAR failure plus e ≠ eStar mod 1024, so it is rare. It is still reachable.

**Fix:**
1. Have `fit_count` also return `nref`, the number of candidates whose result is 1 (some cell with a reading differs).
2. LONG tap 10: print `DIFFERS AT EVERY e` only when `nref == 8`. When `nfit == 0` and `nref < 8`, print `NO READING`.
3. PREMISE: print `NOT ESTABLISHED` only when `nref == 8`. Otherwise print `NO READING`.
4. Add this record to the design's §12 hand traces.

## Notes

- **NA — PREMISE "HOLDS" proves e ≡ eStar mod 1024, not e ∈ −64..63.** The line reads `PREMISE e in -64..63 (…): … HOLDS (only e = eStar fits)` (S2186, S2200). The bracket is exact, and the header (S182-189) and design §11.2 state the reach. The DIFFERS labels at taps 14/19/22 already say "e = eStar mod 1024 shown at tap 10". No reading can be wrong because of this: an AGREES at tap 14, 19 or 22 confirms e at that tap within one sample on its own (1024k > K there). Wording `HOLDS (e = eStar mod 1024; e in -64..63 taken beyond)` would stop a served claim from quoting "e in −64..63" as measured.
- **NB — DEF filt1–filt3 prints the wrong reason when only SEL filt0 failed.**
  - The `v_def` gate (S2232: `timed_ok`, `selOk[r]`, `ctlt3Ok` for t > 0) does not include `selOk[0]`.
  - With SEL filt0 failed, `modelOk` is FALSE through `lad_ok`, so DEF prints `NO PREDICTION (the model did not hold at taps 1..7)` when the ladder was in fact WITHHELD.
  - No verdict prints, so this is only a wording problem.
  - Fix: use `lad_ok()` in place of `ctlt3Ok` in the t > 0 branch, so DEF prints WITHHELD.
- **NC — `u` on lane maps.**
  - The maps print `u` for a lane that was unstable or has no record (S2492-2493), including lanes that, under the true mapping, belong to P8–P31/P48–P63.
  - A `u` on a lane a hypothesis gives to a driven pin also turns that judgement into NO READING (`match`, unchanged).
  - I read `u` as "the code question cannot be answered here", which is within the ruling: it is never reported as a property of the pin and never moves a verdict toward a reading. If the arbiter reads it otherwise, the alternative is to print `-`/`u` only for lanes some hypothesis gives to a driven pin.
- **ND — carried from round 1.** In `st2`, a rig code on one side against `u` on the other still counts as DIFFERS (S2641) rather than NO READING. It is rare and fails toward DIFFERS with the map printed.

## Arbiter ruling (header)

The ruling is stated:
- PINS block S66-75: "A verdict may ask whether a P8..P31 or P48..P63 lane carries one of the rig's own codes … No verdict or reading line reports or judges any other value on those lanes; the lane maps print such a lane as "-" … or "u" … The N4 RAW lines carry the whole captured words, so the verdicts can be re-derived (standard 1.5.3); nothing is concluded from their other bits."
- The printed header line S1191.

In the code:
- The CONST/MIXED split is gone from every printed reading. `ltok` (S2482-2495) prints `P<n>`, `u` or `-`. TK_C and TK_X appear only in `decode` (S2354-2369). No verdict separates them: `match` tests `tk < 64` and `TK_U`, and `st2` tests `< 64`.
- The RAW lines `N4RAW32` and `N4RAW1` still print the whole words and change masks, unmasked, as the ruling requires.

## Defects the changes could have introduced — checked

- **New readings reachable and registered:**
  - Registered and reachable: PREMISE HOLDS / FAILS / NOT ESTABLISHED / NOT TESTED / NO READING / WITHHELD; LONG tap 10 AGREES (e = eStar) / AGREES AT e = x / DIFFERS AT EVERY e / NO READING; LOW EXCLUDED; NOT COMPARED; OFFSET k = 32-PIN LANE k (n offsets).
  - Registered as unreachable: SEVERAL e FIT and NOT SEPARABLE.
  - Every one is in the header (S182-207, S242-250) and the printed header (S1187-1191).
- **Gates before verdicts:** every gate flag is assigned at S1233-1238, before `--- N1 TAP LADDER`. `premOk` is assigned in `v_prem` (S1246) before its readers `v_long` (S1247-1249) and `v_def` (S1250-1251). `n4ctlOk` is assigned before the N4 readings. No verdict is printed before its gates.
- **Gate flags, both assignments:**
  - `premOk` FALSE at S2181, TRUE at S2199.
  - `lagSt` 3 at S1712.
  - `n4ctlOk` FALSE at S2600, S2604 and S2608, TRUE at S2598.
  - The other flags are as in round 1, at the design's new line numbers. I spot-checked S1135, S1327, S1474, S1503, S1534, S1730, S1738, S1759, S1788 and S2598, and all match.
- **PREMISE can reject:** yes. See SF3 above. The only gap is SF-A.
- **Spin2 loop guards in new code:**
  - `v_ctlt3`'s second loop runs only after `car`, so there are at least 8 edges.
  - `repeat d from 1 to 0` and `repeat m from 0 to 7` have fixed bounds.
  - `cells_fit` iterates edges only after `car`.
  - No new `repeat 0 to -1` case.

## Round 3 (fix check)

**Verdict: READY.** SF-A is fixed, and the round-2 record now reads NO READING. NA, NB and NC are applied, and ND is unchanged as intended. Nothing else in judging changed. The PASM is identical. No BLOCKING or SHOULD FIX item is open.

`S<n>` in this section means line n of the round-3 source.

- **Build:**
  - `pnut-ts -d -l` v1.55.12 in `/tmp/claude-1000/pn-review-3/` (scratch) exits 0.
  - The `.bin` is 28,802 bytes, sha256 `49af4e0f770ee88c5447de2d45410e9023f1229b6572a7503d9301068163c269`, the same as `pn-design.md` line 4.
- **PASM identity:**
  - `cap_timed`, `cap_trans` and `cap_static` sit at `$00738`, `$007DC` and `$0082C`, the same addresses as the round-2 build (the build after the round-1 changes).
  - Compared with my round-1 listing, header long included: 38, 17 and 16 longs, 0 differing.
- **Judging changes:** `diff` against my round-2 source copy shows changes only in:
  - the header text (S73-75, S188-200);
  - `fit_count`, which gains the `nref` return (S2013-2043);
  - `v_long`'s tap-10 branch (S2155-2173);
  - `v_prem` (S2190-2232);
  - the `v_def` gate (S2258);
  - the lane-map legend string (S2598).

  Nothing else changed: no gate, no other reading, no worker code, no run plan.

| Item | Status | Evidence |
|---|---|---|
| **SF-A** | **Fixed** | `fit_count` counts `nref` (a candidate whose result is 1, i.e. refuted by a cell with a reading) beside `nfit`. A candidate that meets only a cell without a reading counts as neither. LONG tap 10 now runs: `st == 2` NO READING → `st == 0` AGREES (e = eStar) → `nfit == 1` AGREES AT e = x → `nfit > 1` SEVERAL → `nref == 8` DIFFERS AT EVERY e → else NO READING, naming the number not refuted (S2158-2173). PREMISE runs in the same order (S2218-2232), with NOT ESTABLISHED only at `nref == 8`. |
| SF-A record re-traced | **NO READING** | Setup: true e = 130, eAll = 2, tap 10 at 2 flip-flops, φ 256/512/768, with the φ 512 cell failing CAR. At eStar the readable cells are off by 128, so `st` = 1. Candidate m = 1 meets two agreeing cells and one cell without a reading, so its result is 2 and it is neither counted as fitting nor as refuted. The other seven candidates are refuted, so `nfit` 0 and `nref` 7. LONG prints `NO READING (no candidate fits every cell, but 1 of 8 are refuted by no cell with a reading)`. PREMISE (both lengths, the L3 cells fitting e = 130) prints `NO READING (…)`, and `premOk` stays FALSE. With every cell readable, the same record reads `AGREES AT e = 130 mod 1024, NOT eStar` and `FAILS: only e = 130 mod 1024 fits`, as before. |
| SEVERAL e FIT | **Unreachable, and registered** | At tap 10 the candidates' `(ec − φ) & 1023` values differ by a nonzero multiple of 128, so their predictions are at least 128 apart. With a tolerance of under K = 8, one readable edge can fit at most one candidate. `nfit ≥ 2` would need every cell to fit two candidates. If no cell has a reading, every candidate scores 2 and `nfit` = 0, so `nfit ≥ 2` cannot happen. The branch exists in both readers (S2166-2167, S2227-2228), and the header registers it as unreachable (S190, S198-199). |
| **NB** | **Fixed** | The `v_def` gate is now `(t > 0 and not lad_ok())` (S2258). DEF filt1–3 prints WITHHELD when SEL filt0, CTLT3 or a construction-P gate failed. `lad_ok()` includes `ctlt3Ok`, so nothing was lost from round 2. |
| **NA** | **Fixed** | Both places that state HOLDS now give its reach, "e = eStar mod 1024 at tap 10; e in −64..63 is taken beyond that". In the header (S188-189) "never measured" is added. The printed line (S2222) omits those two words. |
| **NC** | **Applied** | The header (S73-75) and the lane-map legend (S2598) define `u` as "the code question cannot be answered on that lane", which can only move a verdict toward NO READING. The code is unchanged, as the arbiter's NC ruling allows. |
| ND | Unchanged | It stays a note: rare, and it fails toward DIFFERS with the map printed. |

Nothing is left for the builder. The run-sheet facts (design §9) carry the new size and hash on line 4 of the design note.
