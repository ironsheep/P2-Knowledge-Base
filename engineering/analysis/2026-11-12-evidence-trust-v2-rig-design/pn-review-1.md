# P-N rig review 1 (fresh reviewer)

**Verdict: NOT READY.** There is one BLOCKING finding and four SHOULD FIX findings. All of them are in cog 0's judging and printing code, or in the header text. None touches the worker, the inline PASM or the pins.

- **Rig:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pn-filter-lag-wrap-order.spin2`. `S<n>` means line n of this file.
- **Design:** `pn-design.md`.
- **Question:** VO-J-086 (`VERIFICATION-OPPORTUNITIES.md:131`), screen ids N1 and N4.
- **Build check:** `pnut-ts -d -l` v1.55.12, run in `/tmp/claude-1000/pn-review-1/` (scratch). Exit 0. `.bin` is 25,814 bytes, sha256 `1015df8b7be43b9c1e342b60f5ae25e31d8efba45a1f474ee2101d39d0fac1f9`, the same as the design note. DEBUG data is 8 of 10,746 bytes. CLKMODE is `$010009FB`. `REC_W` = 58.
- **Listing check:** I decoded every long of `cap_timed` from the hub dump (`$00728..$007BB`).
  - Registers: `$1E0..$1EF` = cmd xfrq xlead per phi hh np budget late tx tr addr t m n t1, as the header (S227-228) states.
  - Every operand lands on the register the source names. This includes SETXFRQ `$1E1`, WRFAST `$1EB`, ANDN t,m, XINIT `$1E0`,#0, DRVH/DRVL #32, and ADDCT1 t,hh.
  - The DJNZ (`$FB6F_DDF8`, idx 25) branches to `.pulse` (idx 18). Its 9-bit offset −8 counts instructions, not bytes (see NOTE N4).
  - The two `if_nc JMP`s (+8 and −28 bytes) land on `.done` (the AUGD of `WAITX ##10_000`, idx 33) and on `.wait` (idx 26).
  - The block ends with the interpreter's RET `$FD64_002D`.
  - `cap_trans` (WYPIN `$1E2`,#32 = `$FC27_C420`) and `cap_static` were spot-checked the same way. Every encoding in the header's OPCODES block agrees.
  - Between the first WAITCT1 and the last DRVL there are only GETCT, MOV, ADDCT1, WAITCT1, DRVH, DRVL, ADD and DJNZ. There is no hub instruction.

## Findings

### B1 — BLOCKING: the LAD and MODEL readings print their headline without waiting for two gates the header puts over them (CTLT3, and SEL for filt0)

**Where:**
- `report` S1185-1187: `v_ladder()` runs and prints before `ctlt3Ok := v_ctlt3()`.
- `v_ladder`'s only gate is `timed_ok()`, at S1651 (each LAD tap) and S1688 (MODEL).
- The header says CTLT3 failing means "every reading for taps > 0 WITHHELD" (S137-139), and SEL failing means "filter r's readings WITHHELD" (S146-147). The design's §4 table says the same.

**What happens:**
- If CTLT3 fails, the log prints `LAD tap 3: … MODEL HOLDS, e = …` and `MODEL HOLDS FOR TAPS 1..7, e = …` first. `RIG FAIL CTLT3 … every reading for taps above 0 is WITHHELD` comes after.
- If SEL filt0 fails (`%100` is not shown to read filter 0, or the filt0 HUBSET word is not shown to land), every LAD and MODEL line still prints its verdict. LAD is the filt0 ladder.
- Both cases break §1.5.2 rule 4: "A rig that cannot see the effect prints `RIG FAIL`, never a verdict." Both also leave the log contradicting itself on the main N1 reading.
- `modelOk` (S1699) can be TRUE with CTLT3 or SEL0 failed. Its consumers check those gates again (LONG S1993, DEF S2033), so the damage is limited to the LAD and MODEL lines themselves.

**Fix (cog 0 only):**
1. Call `v_ctlt3()` before `v_ladder()`. This is possible because S is built from the raw records through `car()` and `lagk()` only; it does not use any `v_ladder` output.
2. In `v_ladder`, gate each LAD line and the MODEL line on `timed_ok() and ctlt3Ok and selOk[0]`. When the gate fails, print WITHHELD and leave `modelOk` FALSE.
3. Add the "CTLT3 failed → LAD tap 3 WITHHELD" case to the design's §8 hand traces.

### SF1 — SHOULD FIX: AF for filt1–filt3 (taps 5, 19, 22) is not gated by CTLT3, though the header says every reading for taps > 0 is

**Where:** `v_af` S2108 checks `timed_ok() or selOk[r]` only. Compare `v_def` S2033, which adds `(t > 0 and not ctlt3Ok)`.

AF compares one construction-P cell with another, so its truth does not rest on CTLT3. The code and the header still disagree, and rule 3 makes the header the statement that binds.

**Fix:** add `(r > 0 and not ctlt3Ok)` to S2108. This is my recommendation: it is conservative and matches the design's §4. The alternative is to narrow the header to "every model reading for taps > 0".

### SF2 — SHOULD FIX: CTLT3 turns a rise/fall difference at tap 3 into RIG FAIL, though the design registers that outcome as "e VARIES"

**Where:** `v_ctlt3` S1749-1755 requires every edge of a construction-T run to have the same lag (`lagk(ri, k) <> v0` → FALSE). Construction T's edges alternate rise and fall.

The design's risk 7 says: "If they differ by a constant, the tap reads e VARIES (pre-registered), and the per-edge lags on the RAW lines show the split." With this code, a physical rise/fall difference at tap 3 instead prints `RIG FAIL CTLT3`. Once B1 is fixed, that withholds every tap > 0 reading. The rig can see this effect, so a RIG FAIL is the wrong outcome under rule 4. It fails toward a re-run rather than a wrong reading, so it is not blocking.

**Fix:**
- Build S_rise and S_fall from the LAD tap-3 5-flip-flop cells, by REF edge direction (`eref & 1`).
- Require each construction-T run's rise edges to be one value in S_rise, and its fall edges one value in S_fall.
- Keep "37 ∈ S" against the union of the two sets.

### SF3 — SHOULD FIX: LONG (taps 10, 14) and DEF filt2/filt3 (taps 19, 22) take e to lie in −64..63; DIFFERS prints the same under two hypotheses

**Where:** `eStar` S1704-1706; `pred` S1904; LONG DIFFERS S2005; DEF DIFFERS S2047.

LAD gives e mod 128. At tap T ≥ 8 the prediction needs e mod 2^T, and the code takes the representative in −64..63. Suppose the true e is eStar + 128m with m ≠ 0. The model then holds, but the prediction is off by 128m mod 2^T, which exceeds K (8 at tap 10). The cell prints DIFFERS, the same reading as "the model fails at coarse taps". That is the case §1.5.2 rule 1 names: "would print the same thing under two hypotheses."

The physical case for a small e is strong. e is the pipeline offset between a CT target and the filter's tap instant, and both are a few clocks. But no source states it (design risk 2), and nothing in the run tests it.

**Fix (pick one; (a) is the minimum):**
- (a) Register the premise in the reading: "DIFFERS FROM THE MODEL WITH e = eStar (e taken in −64..63)". Print, per cell, the measured lag minus `(N−1)·2^T + 2` so the offset is visible.
- (b) Test the premise in-run at tap 10, where K = 8 resolves candidates spaced 128 apart. If one e′ ≡ eAll (mod 128) fits every tap-10 cell within K and e′ ≠ eStar, print a pre-registered "AGREES AT e = e′, NOT eStar" reading for tap 10, and mark taps 14/19/22 NO PREDICTION.
  - Tap 14 cannot do this check itself: at K = 128 there is always some candidate within one sample.

### SF4 — SHOULD FIX: the 1-pin `%110` and `%111` readings print "WRAP", and "OFFSET k = 32-PIN LANE k", on absence alone

**Where:**
- `match` S2257-2263: a lane whose expected pin is not driven passes on any non-pin token.
- The 1-pin judgement, S2412-2414.
- The `st2` comparison, S2416-2419, which counts a difference only when one side is a driven pin.
- The readings, S2429-2434.

**What happens:**
- Under WRAP, 1-pin `%110` offsets 0–7 are P48–P55, and `%111` offsets are P56–P63. None is driven.
- So `match(…, H_WRAP, 8)` returns 0 whenever no offset shows a driven-pin code, and LOW returns 1. The program prints `WRAP (lane n = P((8*ppp + n) mod 64))`.
- Any other mapping that sends those offsets to an undriven pin prints the same. For example, offset k of `%110` reading P8+k.
- The same groups then print `OFFSET k = 32-PIN LANE k (every offset)` when both sides are `c`/`x`, even if one side reads `c` and the other `x`.
- The design (§3) knows this ("only 'not a driven pin'"), but the printed labels claim the positive mapping.
- A wrong rig is caught (N4CTL's 1-pin `%000`/`%100` controls). A different hardware mapping is not.

**Fix:**
- When a hypothesis puts no driven pin in any of the judged lanes, do not print it as that hypothesis. For 1-pin `%110`/`%111` under WRAP, print a new pre-registered reading: `LOW EXCLUDED - NO DRIVEN PIN AT ANY OFFSET (base + offset not testable: P48..P63 undriven)`.
- In `st2`, count only offsets where a driven pin appears on either side. If there are none, print `NOT COMPARED (no driven pin)`.
- Add both to the header (S200-203) and a hand trace to the design's §8; the 1-pin readings have none today (rule 7).
- The 32-pin readings are not affected: each WRAP or LOW verdict there rests on P0–P7 (and for `%101`, P40–P47) found at named lanes.

## Notes

- **N1: the arbiter's passive-read condition. My ruling: met in substance, not to the letter; I could not design a WRAP-vs-LOW test that meets the letter. The arbiter should confirm.**
  - **Configuring and driving: met.** I listed every pin-touching site (grep of PINCLEAR/WRPIN/WXPIN/WYPIN/PINLOW/PINWRITE/PINREAD/DRVH/DRVL/HUBSET).
    - Only `PA_LO addpins 7` (P0–P7), `PB_LO addpins 15` (P32–P47), `SRC addpins 3` and the single pins P32–P35 are configured or driven: S601-602, S634-643, S684-693, S704, S757, S760, S796, S919-922, S953-954.
    - The streamer words have `dddd = 0000` and are input modes (SD:1370-1383, "1 in" / "4 in" / "32 in"; `dddd = 0000` = no streamer DAC output). The `w` bit enables only WFxxx writes (SD:1441), so no capture drives a pin.
    - Nothing touches P8–P31 or P48–P63.
  - **"Lane values never interpreted": not met to the letter.** `match` S2262-2263 fails a hypothesis if a lane it gives to an undriven pin decodes to one of the rig's 24 codes. N4CTL (S2387-2391) uses the same test for "no driven pin elsewhere", for example `%000` lanes 8–31 = P8–P31. `st2` (S2418) does the same.
    - A TK_U on such a lane, where the other hypothesis expects a driven pin, also turns a verdict into NO READING.
  - **Why the letter cannot be met:** which lanes hold P8–P31/P48–P63 is the unknown being measured. Any WRAP-vs-LOW test must read lanes that, under the true hypothesis, belong to undriven pins. For example, LOW's "lane 0 = P0" is tested by reading what under WRAP is P48.
  - **What the code does conclude:** it asks one question of those lanes, "is this one of the rig's ten-bit codes and its complement". No level of an undriven pin, and no activity on it, can produce such a code unless that pin is coupled to the rig's drive. Activity on such a pin can only push a verdict toward NO READING.
- **N2 — NOT SEPARABLE (S2445-2446) cannot be reached.** In every wrap group, WRAP and LOW put different driven pins in lanes 0–7, and in 1-pin offsets 0–7. They cannot both fit. Rule 3 asks that every registered reading be reachable. Either drop it from the header (S137, S200-203) or mark it unreachable. This is harmless as it stands.
- **N3 — printed but not in the header's lists:**
  - `RIG FAIL PLAN` (S1174-1175). It is unreachable with these constants: 462 ≤ 470 runs, and the largest count is 5,184 ≤ 8,192.
  - `WITHHELD` for SEL (S1547). The header's SEL list (S153) omits it, though the design's §5 has it.
  - Both are trivial. Add them to the header.
- **N4 — the header's "−8 bytes" (S233) and the design's §7.6 have the wrong unit.**
  - The DJNZ's 9-bit relative offset is −8 instructions: from idx 26 back to idx 18.
  - The 20-bit JMPs in the same block are encoded in bytes: +8 and −28, that is +2 and −7 longs.
  - The branch lands correctly. Only the comment is wrong.
- **N5 — deviation 3 (the tap-3 set test in place of "37 reproduced") is accepted.**
  - EF-095's 37 came from an engagement leg. That leg's pass band was 16..63, and its CT phase was not controlled: see the EF-095 rig, S53-64 and S149-152. Under the model, 37 means D = 3, one of eight equally possible values for construction T.
  - Demanding 37 would make CTLT3 a coin toss with odds of 1 in 8.
  - "37 ∈ S" is close to automatic when LAD tap 3 holds (S = 34..41 for every e). The control's real content is that construction T, at whatever phase it lands, reads a value that construction P produced. Construction T's 64-clock spacing is a multiple of 8, so each run holds a single phase, and "one value per run" is the right test (subject to SF2).
  - It shows the effect and its absence: a construction-T value outside S, or a value that varies within a run, fails the gate.
- **N6 — the fixed +2 is sound.**
  - CTLT and CTLP fix it at tap 0 in-run: N + 1 = (N − 1) + 0 + 2.
  - At taps > 0 it is part of the model under test, not a premise. Suppose a tap-dependent constant k ≠ 0 appears:
    - at taps 1–4, the full phase scan pushes some phase out of band, giving OUT OF BAND;
    - at taps 5–7, either an edge phase falls out of band, or the cross-tap test reads INCONSISTENT (e_5 mod 16 ≠ e_4).
  - Sampling on one tap direction only (period 2P) and sampling every clock both land out of band.
  - No departure I could construct prints MODEL HOLDS.
- **N7 — AF depends on a chip reset before the load.**
  - Nothing before AF issues a `%0100` word. The Spin2 interpreter's HUBSETs are clock words (v55 S1942-1966). The debugger's are clock words plus `$2003_00FF`, the debug enable (DBG:70, :72, :121).
  - A RAM load goes through the ROM booter, so a reset precedes every run.
  - The restore (S604-611, S385-386) writes Table 30, not the as-found state. It clears the 24 free pins. Stopped workers' OUT and DIR no longer reach pins (EF-105).
  - So no filter or pin state carries from one run to the next. Within a program run, every non-AF run sets all four filters (S657-668), and the settle (S694) refills the flip-flops.
- **N8 — scope of a served claim.** filt1–filt3 are measured at tap 0 (ID), tap 3 (T3) and their Table 30 tap (DEF) only. A served line saying "filt1–3 follow the model at every tap" would be extrapolating from those three. Add "filt1..filt3 at taps other than 0, 3 and their Table 30 tap" to NOT MEASURED (S205-208).
- **N9 — the AF tolerance.** The header says "within 2K" (S169). The code allows |diff| ≤ 2K − 1 (S2087, S2091). Lags at K > 1 are multiples of K, so both mean "0 or ±1 sample". The sampling grid is fixed by XINIT's phase zeroing (SD:1282) and by φ being a multiple of K, so equal settings should read exactly equal. The slack hides no real difference: other settings move the lag by ≥ 2^T.

## Item-by-item

**1. Reachability.**
- Every registered N1 reading can be reached: CTLT/CTLP/NIB/CTLT3 pass and RIG FAIL; SEL SELECTS / READS ANOTHER / OTHER / NO READING; ID; LAD's five; MODEL's five; T3; LONG and DEF with NO PREDICTION; AF.
- N4: WRAP, LOW, OTHER and NO READING are reachable. NOT SEPARABLE is not (N2).
- A wrong rig mostly reads as a non-result:
  - a broken phase control → CAR (`tr & (P−1) ≠ φ`) or e VARIES;
  - a wrong nibble order → NIB;
  - `%FFF` ignored or the RR field wrong → SEL (traced for all four r);
  - a dead FX route → CAR;
  - a wrong 1-pin offset field → N4CTL.
- The exceptions are B1, where a gate fails but a reading still prints, and SF4, where a physical mapping nobody named prints WRAP.
- Readings printed but not registered: N3.

**2. Gate flags.** Each has both assignments. None is one-sided.

| Flag | TRUE | FALSE |
|---|---|---|
| `cfgOk` | S1084 | S1086, S1088, S1090, S1092, S1094 |
| `certDone` | `launch` S587 via S544 | S377; `launch` S580 |
| `certMask` | S546 (record) | S376 (−1) |
| `ok` in `car_x` | S1273 | S1275, S1277, S1280, S1283, S1288, S1293, S1295, S1298, S1301, S1303 |
| `ok` in `all_lags` | S1314 (from CAR) | S1317, S1321 |
| `ctltOk` | S1420 | S1430, S1432 |
| `nibOk` | S1449 | S1452, S1454, S1458, S1460, S1464 |
| `ctlpOk` | S1480 | S1490, S1492 |
| `selOk[r]` | S1549 | S1529 |
| `lagSt[t]` | 0 S1664 | 1 S1655/S1658 · 2 S1661 · 3 S1652 |
| cross-tap `ok` | S1670 | S1673, S1677 |
| `modelOk` | S1699 | S1678 |
| `ctlt3Ok` | S1724 | S1741, S1747, S1753, S1755, S1766, S1768 |
| `n4ctlOk` | S2384 | S2386, S2389, S2391 |
| `n4done[j]` | S565 (`ok`) | S378, S565 |
| `rec[R_PAD]` | S897 | S900 |
| `late` (PASM) | S735 / S790 / S822 (0) | S766 / S800 / S831 (1) |
| `mm` / `nr` in `match` | S2261, S2263 / S2259 | S2249 / S2250 |
| `u` in `tok32` / `tok1` | S2182-2186 / S2206-2212 | S2178 / S2202 |
| `bSame` (T3, AF) | S1862, S2088 | S1866, S2092 |

**3. Controls.**
- **CTLT:** effect (3/4/6/9) and absence (unfiltered 0), with an exact count of 15. Sound.
- **CTLP:** the same, for construction P. Count 10. Sound.
- **NIB:** xs = 0 against 1..3. A high-nibble-first decode fails it (traced: 65, 64, 67, 66). It proves the edge moves to the clock relative to XINIT. The CT phase relative to tap bit T is proved by CAR's read-back and by LAD's own consistency.
- **SEL:** across r = 0..3, each run has one filter at L0 and three at L3. This tells apart:
  - `%1rr` reading filter r;
  - `%FFF` ignored (r = 1..3 give 9);
  - an RR field ignored (the last word wins, so r = 0 gives 9).
  - It shows effect and absence.
- **CTLT3:** N5 and SF2.
- **CAR:** carrier checks only: count, direction, interval, pad, NUL, φ read-back.
- **N4CTL:**
  - The 32-pin groups `%000..%100` put driven pins in every lane octet: octet 0 by `%000`/`%100`, octet 1 by `%011`/`%100`, octet 2 by `%010`/`%011`, octet 3 by `%001`/`%010`.
  - The 1-pin `%000`/`%100` checks cover the offset field.
  - Absence is shown by the "no driven pin elsewhere" test (see N1).
- **CERT:** a 15 kΩ low read-back before anything drives hard.
- **Premises not proved in-run:**
  - e ∈ −64..63 at taps ≥ 8 (SF3).
  - That reset leaves the filters at Table 30. This is not a premise: AF measures it, worded "as found at program start".
  - The fixed +2 and deviation 3 are ruled acceptable (N6, N5).

**4. State consumed early.**
- AF (S407) is the first N1 group. Before it come only print, CFG, `pins_off` and CERT, and none issues a HUBSET.
- Before `main` there are only clock and debug-enable HUBSETs (N7).
- Every later run sets all four filters (FM_LEG/FM_SEL, S657-668) before its own settle and capture. No run reads a filter another run left.
- Per run:
  - CT1 is cleared by every ADDCT1 (SD:2228);
  - XFI is cleared by XINIT (SD:2181);
  - SETXFRQ is issued per capture in a fresh cog;
  - pins are PINCLEARed before and after every run (S579, S595) and inside the worker (S684, S704).
- In `report`, every flag is assigned before it is read, except `ctlt3Ok` in `v_ladder` (B1).
- The restore is complete for what the rig changes (N7).

**5. The LAD model.** It can be rejected. Each named alternative has a reading that is not HOLDS:
- every-clock sampling → OUT OF BAND, because (N−1)·2 + 2 > N + 1;
- a full extra period → OUT OF BAND high;
- no phase dependence → e VARIES (taps 1–4 scan every φ);
- rise and fall differing → e VARIES (subject to SF2);
- a tap-dependent offset → OUT OF BAND or INCONSISTENT ACROSS TAPS (N6).

OUT OF BAND counts edges, and the BAND lines print the measured range against the model band.

**6. Like with like.**
- Every lag is the difference of two lanes in one capture, scaled by the same K. There is no hub-phase subtraction and no hub-timed arm.
- T3 compares 1:1 with 1:1; AF with DEF at the same K and φ; LONG and DEF against a prediction in clocks.
- The only comparison of program values is `tr & (P−1)` against φ.
- CFG compares compile-time constants with literals.

**7. Workers.**
- The inline blocks run from cog RAM. Every branch target is inside its block (listing check above), and each block returns by the interpreter's RET.
- Worker cogs have no debug interrupt (`DEBUG_COGS = %0000_0001`). The interpreter uses no interrupts, so nothing can enter the timed section.
- The Spin2 interpreter's timing only decides which multiple of P the edge lands on. Only CT mod 2^T matters to the tap, so it cannot move φ.
- XINIT's target is at least 65 clocks after GETCT, and the first rise is at least 64 clocks after XINIT. Six instructions sit between them.

**8. Pins.**
- Configured or driven: only P0–P7 and P32–P47 (N1).
- N1 drives P32 (plain, or the TRANSITION smart pin with `P_OE`) and P35 low.
- P33 and P34 have WRPIN with DIR low: they read P32 through relative A routing and do not drive their pads.
- Cog 0 never sets DIR or OUT; it only PINCLEARs. Only one worker runs at a time. There is no DIR/OUT conflict.
- The debugger's P62/P63 words have `%FFF = 000` (DBG:58, :63, :353, :358, :394, all 8-bit immediates), so filter changes do not reach DEBUG.
- The passive-read condition: N1.

**9. N4.**
- WRAP vs LOW can be told apart from the readable lanes in all three wrap groups, in the 32-pin capture, by where P0–P7 land:
  - `%101`: lanes 24–31 vs 0–7, plus P40–P47 at 0–7 vs 8–15;
  - `%110`: lanes 16–23 vs 0–7;
  - `%111`: lanes 8–15 vs 0–7.
- `OTHER` prints the lane map, so a reversed or shifted order is visible.
- What N4 cannot establish:
  - the lane order of P8–P31 and P48–P63 (printed, S2397);
  - for 1-pin `%110`/`%111`, any positive mapping (SF4).
- 1-pin `%101` is decisive (P40–P47 against P0–P7).

**10. Run time and scope.**
- My own estimate (not timed) is about 10–15 s of measurement:
  - about 430 cells at 1:1, at 5–25 ms each, dominated by the Spin2 `scan` loops;
  - six filt3 cells at about 0.9 s, and six filt2 cells at about 0.08 s;
  - about 0.7 s of DEBUG output.
- This agrees with the design's ~15 s.
- The per-run limits are at least twice the computed run time (tap 22 is 2,102 ms; S531). The 120 s whole-run guard is generous.
- The plan is 462 N1 runs (19+18+4+10+8+24+252+96+12+19) ≤ `NRUN_MAX` 470, and the largest count is 5,184 ≤ 8,192.
- The rig answers VO-J-086 as written for N1:
  - filt1–3 at tap 0 and tap 3 at all four lengths, and at their Table 30 settings;
  - filt0 at taps 1–7 at all lengths, and at taps 10 and 14 at 2 and 8 flip-flops;
  - the tap-0 control first, plus the tap-3 control in its set form (N5).
- For N4, the 32-pin capture and P40–P47 are additions the arbiter has accepted. The VO's 1-pin captures are kept.
- N2 and N3 are absent, as the screen requires.
- With B1 fixed and SF1–SF4 applied, the rig answers at the scope it claims, subject to the served-claim limit in N8.
