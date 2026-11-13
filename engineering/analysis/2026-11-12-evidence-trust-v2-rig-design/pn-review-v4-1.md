# P-N Visit-4 rig review 1 (fresh reviewer)

**Verdict: NOT READY. There are three BLOCKING items, and all three are small.** None of them touches the timed edges of a capture, the model arithmetic, or the gates that fix c.

1. **B1.** Three printed RAW fields carry no pre-registered reading: `tr-tx`, the SRC edge positions, and the SRC count on construction-T runs.
2. **B2.** The printed model defines ψ for a falling edge as "the GETCT right after the DRVL", but the rig executes no such GETCT. The design gives "no free register" as the reason, and that reason is wrong: six registers in the block are dead before the first DRVL.
3. **B3.** The WRAP line prints the ladder's c, and a CFIX outcome, about two minutes before any gate is judged. This is the recorded P-N defect class, "a model verdict printed before its control was judged".

The worker, the PASM timing, the frame, the CFIX logic, the wrap-pair discrimination, the run time and the pin set all hold. Details are below.

- **Rig:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pn-filter-lag-wrap-order.spin2`. `S<n>` means line n of this build (2,365 lines).
- **Design:** `pn-design.md` §V4 (lines 224–479).
- **Build check:** I ran `pnut-ts -d -l` v1.55.12 on a copy in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pn-rv4/`. It exited 0.
  - `.bin` is **25,778 bytes**, sha256 **`4d1ec240fa2c634542f091b416ecd82f6eab2a6b7e3a3a6ee80635c8b0cf7795`**. That matches the design (V4 line 231).
  - The listing gives: DEBUG records 2 of 255; DEBUG data 8 of 10,746 bytes; OBJ 16,552; VAR 390,900; CLKMODE `$010009FB`.
  - The silent-load class (compiled DEBUG data) does not apply.

## The inline block, read from the listing

`cap_timed` sits at listing rows 691–700 (hub `$009A8`–`$00A3F`). I decoded it long by long:

| Hub | Long | Instruction |
|---|---|---|
| `$009A8` | `$FD63_C21D` | `setxfrq xfrq` |
| `$009AC` | `$FC88_01EC` | `wrfast #0, addr` |
| `$009B0` / `$009B4` | `$F603_DFE3` / `$F187_DE01` | `mov t1, per` / `sub t1, #1` |
| `$009B8`…`$009D4` | `$FD63_DA1A` … `$F183_DBE2` | getct t, add xlead, add #$40, andn t1, add per, add phi, mov tr, sub xlead |
| `$009D8` / `$009DC` | `$FA67_DA00` / `$FD60_2224` | `addct1 t,#0` / `waitct1` |
| `$009E0` / `$009E4` | `$FCA7_C000` / `$FD63_D21A` | `xinit cmd,#0` / `getct tx` |
| `$009F0` | `$FA67_DA00` | `.pulse addct1 t,#0` |
| `$009F4` / `$009F8` / `$009FC` | `$FD60_2224` / `$FD64_4059` / `$FD63_D61A` | `waitct1` / **`drvh #32`** / **`getct gr`** |
| `$00A00`…`$00A08` | `$FA63_DBE5` / `$FD60_2224` / `$FD64_4058` | `addct1 t,hh` / `waitct1` / **`drvl #32`** |
| `$00A0C` / `$00A10` | `$F103_DBE5` / `$FB6F_DDF7` | `add t,hh` / `djnz n,#.pulse` |
| `$00A14`… | | `.wait` loop, `pollxfi`, `waitx ##10_000`, `xstop` |

- The register map is `$1E0..$1EF` = cmd xfrq xlead per phi hh np budget | late tx tr gr | addr t n t1, exactly as the header says (S244–S245).
- The pre-DRVH sequence is long-for-long the Visit-2 sequence, with one exception: `m` became `t1` (Visit-2 source lines 797–818 against S756–S778). The new `getct gr` follows the DRVH, so the edge timing is unchanged.
- There is no hub instruction between the first WAITCT1 and the last DRVL.
- The header's OPCODES rows are correct.

## BLOCKING

### B1. Three printed fields have no pre-registered reading

Stephen's condition for this re-run was that "every printed field carries a pre-registered reading or is not printed" (candidates file, the DOCTRINE entry dated 2026-11-13). The design breaks it on purpose: V4.5 says "`tr-tx` is printed so the sample grid can be re-derived and enters no reading".

- **`tr-tx`.** Printed at S1369–S1370. `R_TX` is written at S721 and is read nowhere else (grep `R_TX`: S342, S721, S1370 only).
- **SRC edge positions.** Printed at S1341–S1348. No judging routine reads `R_ESRC`. `car` checks only the count, and only for construction P (S1208).
- **SRC count on construction-T runs.** Printed at S1342 and never judged: `car`'s K_TRANS branch (S1202–S1206) does not read `R_NSRC`. On those runs P32 is a TRANSITION smart pin, and this rig does not establish what the streamer's own-IN lane reads for a pin in smart mode.

`tr-tx` can carry a reading cheaply. Visit 2's analysis already used it as a determinism check: "`tr − tx` = 64·K + xs − 6 in every construction-P row" (`pn-analysis.md`:23).

**Fix.**
- **(a)** Add a reading that withholds nothing, printed with the gates after GPH: `XINIT FRAME: tr − tx − xlead = v in every construction-P run with CAR | VARIES (min..max)`. It is not a premise of any model reading, because V4.2's quantisation bound holds for any grid offset, so it should not gate anything.
- **(b)** For SRC, choose one:
  - Pre-register `SRC (own IN) − REF (relative −1) = 0 samples on every edge of every construction-P run at K = 1 | one other value v | VARIES`. This is a cheap fact: does relative routing add a clock?
  - Or print only the count, which CAR already judges.
- **(c)** Do not print `src` on construction-T RAW lines.
- After any of these, re-read every RAW field against the readings list. The other fields are already judged:
  - `hw`, `fx` and `nco` by CW;
  - `done`, `bytes`, `late`, `pad`, `null`, `tr&(P-1)`, `ref`, `fx` edges and the counts by CAR;
  - `g-tr` by GPH;
  - `psi` and `lag` by the readings.

### B2. ψ for a falling edge is defined but not measured, and the reason given for not measuring it is wrong

- The model text defines ψ as `g mod P`, where g is "the GETCT right after the DRVH (or DRVL)" (S77–S79). The printed header says "the DRVH/DRVL that moves the source" (S1043).
- The block executes `drvl #SRC` (S778) with no GETCT after it.
- Design V4.9 #2 says: "No GETCT is executed after the DRVL: there is no free register, because the inline block already maps 16 longs." That is not so:
  - `xfrq` is dead after S754, `addr` after S755, `per` and `phi` after S762–S763, `xlead` after S765, and `cmd` after S768.
  - None of them is read again in the block (S770–S789).
  - `inline_pasm.yaml`:163 and :304 say the 16 longs `$1E0..$1EF` are copied back to the method's variables at END. So `cap_timed` can read a value left in `phi` after `end`.

**What CAR and the ladder do cover (the arbiter's Q4).** In the rig's own frame the falling edge is covered:
- At K = 1, CAR requires every REF interval to be exactly H/K samples (S1221). That puts the fall's pin edge exactly H after the rise's.
- H is a multiple of P, so the fall has the rise's ψ.
- `fit_ladder` judges all four edges of every LAD cell with that ψ (S1787–S1799). The long-tap cells judge both edges against the model (S2094–S2098).

So the claim "the falling edge's lag follows the model with ψ taken from its cell's rise" is measured. The claim that is not measured is the one an agent would use: that `drvl #pin / getct x` gives x in the same frame as `drvh #pin / getct x`. That claim rests only on the timing symmetry of DRVH and DRVL. It is printed as part of the model, it would reach the EF, and measuring it costs one instruction.

**Fix (recommended).**
- Add `getct phi` directly after `drvl #SRC` (S778). After `end`, store `phi` in a new record long `R_GF`.
  - Declare `R_GF` before `R_ESRC`, so `R_EREF` and `R_EFX` stay derived.
  - That makes `REC_W` 61, and VAR grows by 6,400 bytes. That is still far below the debugger.
  - Pin timing: the instruction runs after the DRVL, so nothing the pins see moves. At taps 0..7 the slack to the next `addct1` is at least H − about 10 clocks, which is 54 clocks or more.
- Print `gf-tf` = gf − (tr + 2H(np − 1) + H) on the RAW line.
- Add a reading that withholds nothing: `FALL FRAME: g after the DRVL − fall target = delta (the rise's) in every construction-P run with CAR → SAME FRAME AS THE RISE | DIFFERS (min..max)`.
- Re-read the listing rows. The DJNZ offset changes. The two JMP byte offsets do not, because `.wait` and `.done` move together.

**Fix (minimum).** Delete "(or DRVL)" from S78 and "/DRVL" from S1043. State instead that a fall's ψ is taken from its cell's rise (the edges are H apart and H is a multiple of P), and add "a GETCT after a DRVL" to NOT MEASURED (S218).

### B3. The WRAP line prints a model value and a gate outcome before any gate is judged

`plan_wrap` (S488–S498) prints `x = c + delta from the LAD records (c <cStar>, delta <dl>)`. On failure it prints `(the LAD records gave no single c; CFIX will fail)`.

- That c is the value the MODEL reading prints (S1955–S1956). It comes from the ungated ladder: `plan_wrap` calls `fit_ladder` with no gate (S465, S473).
- The line prints before the SWEEP and LONG runs, so about 120 s before CW, CTLT, NIB, CTLP, SEL, CTLT3, GPH and CFIX are judged (S1073–S1082).
- "CFIX will fail" states a gate verdict in advance.
- The header's own rule is "Every gate is judged before any reading line prints" (S182).
- If the session dies during the 95 s tap-22 arm, this log holds an ungated c and no gates. The candidates file already records this exact class for this rig: "P-N printed a model verdict before its control was judged".

**Fix (wording only, no logic).** Print only the plan parameter, labelled as a plan:
- `WRAP PLAN: taps 8..22 phase index 8 = (P/2 − x) mod P, index 9 = index 8 + 1 (target frame), x = <cwTr> (a planning value from the LAD records, not a reading; gate CFIX judges it after the last run)`.
- Else: `x = 0 (the LAD records gave no planning value)`.
- CFIX already prints c, delta and c + delta once the gates are known (S1842–S1848).

## NON-BLOCKING

- **N1. Silent RAW-line truncation.** `lc` drops characters past `LB_N − 1` = 479 (S2296), with no mark.
  - A CAR-failing long-tap run with 12 REF and 12 FX edges can reach about 590 characters: about 150 for 12 nine-digit lags, about 80 for each edge list, and 70 for the `tr` fields. The tail lost would be the lags and `CAR FAIL CW FAIL`.
  - Readings are unaffected, because they read the records, and a passing run is about 290 characters.
  - Fix: `LB_N = 640`, or have `lo()` mark a truncated line with `~`.
- **N2. A session lost in the tap-22 arm costs every verdict.** The tap-22 arm is 94.6 s of the 130 s (V4.6).
  - RAW streaming protects the raw data, provided the host flushes its log as it goes; I cannot verify that for pnut-term-ts.
  - It does not protect the verdicts, which print only after the last run. Under §1.5.3 a re-derivation from the raw lines alone does not make an EF.
  - Option: an interim gates-and-readings pass before the tap-22 runs, then the full report. Either one would protect everything below tap 22.
  - Trade-off: more judging code, and the candidates file records that cog 0's judging code is where these rigs' defects sit. This is the arbiter's call. At minimum, the run sheet should say what a lost session costs.
- **N3. The 240 s operator stop can cut off a session that is still working.**
  - A per-run limit is at most 2,102 ms (S571; 300 ms at taps 0..7). So "no new line for 10 s" is a sound hang test.
  - A session with hung runs still finishes: if every tap-22 run hit its limit, those 160 runs alone would take about 240 s. An operator obeying "no END within 240 s" would then stop a live session and lose every reading.
  - Fix: make "no new line for 10 s" the only stop rule, and give 240 s as the expected end, not a stop.
- **N4. One row of design V4.2's table is wrong.** It says "c + 128 → both off" at tap 22.
  - At index 9, a true c + 128 gives lag − model = −128 plus quantisation, which is below K = 32,768. Only index 8 is off, by P − 128. The same holds at every tap ≥ 15, where K ≥ 256.
  - The reading is still OTHER, so only the text is wrong.
  - The builder's own script models exactly this case (`plan_and_traces.py`:178–185).
- **N5. CFIX's third branch is unreachable** (S1854–S1860, "planned at x ≠ c + delta").
  - With GPH passed, every δ is equal, so `plan_wrap`'s `dl` (S480) equals `deltaV`.
  - `modelSt` = 0 at report time means the same LAD records also gave 0 at plan time, so `cwSrc` was set (S484).
  - It is a code-consistency check, not a silicon outcome. Say so in V4.4.
- **N6. `plan_and_traces.py` is in session scratch only**, at `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pn-v4/plan_and_traces.py`. The design cites it for its plan count, times and trace numbers (V4.3, V4.6, V4.7). Version it next to the design, or the citations point at nothing.
- **N7. Memory arithmetic.** V4 line 234 adds OBJ + VAR = 407,452. The loaded image is 25,778 bytes, interpreter included, so the headroom below `$7C000` is at most about 91 KB, not "roughly 100 KB". It is still ample: the worker stack is in VAR, and cog 0 does not recurse.
- **N8. Applicability of the frame.** ψ was measured in cog execution, with GETCT as the very next instruction. Hub execution and Spin2 `pinhigh()`/`getct()` are not covered. Carry that into the EF's Applicability and the header's NOT MEASURED (S218–S224).
- **N9. The HUBSET guard is by construction only.** `set_filters` (S677–S683) issues `rec[R_HW]` without checking that its top nibble is `%0100`. Today the construction guarantees it (S559–S560: the word is set only when r < R_NONE, and is issued only when q == r ≤ 3). An `if (w >> 28) == %0100` guard would make "Only %0100 words are issued" (S65) a property of the code; HUBSET 0 would reconfigure the clock.
- **N10. The c window −64..63 is an assumption** (S1829–S1832).
  - If the true c were in 64..127 (mod 128), every tap 8..22 would read OTHER, with index 8 off by P − 128. That is identifiable from the off-cell lines but not pre-registered.
  - The expected c is about 6 (design V4.1). Either pre-register it, or leave it and say so.
- **N11. LAD has no cell-count check.** `lagSt` (S1800–S1805) does not compare `lagCells[t]` with the planned count, so a missing LAD cell would not read NO READING. This is unreachable while PLAN cannot fail (1,586 ≤ 1,600 runs; at most 5,184 ≤ 8,192 samples, which I re-derived at T7 N8: 64 + 3·1280 + 9·128 + 128).

## Hand traces through the judging code

All three use the builder's constructed frame: δ = 4, c = 6 in the GETCT frame, so x = cwTr = 10.

**1. A long-tap cell: LONG T19 filt2 L2, index 2** (N 5, P 524,288, K 4,096).
- Plan: φ = 2·65,536 = 131,072 (`phv_long` S984).
- CAR: `tr & (P−1)` = φ (S1213). REF interval = H/K = 7P/4,096 = 896 samples exactly, which always holds at K > 1 because H is a multiple of K (S1221).
- ψ = (131,072 + 4) & (P−1) = 131,076 (S1165).
- Model (S1180): 4P + ((262,144 − 6 − 131,076) & (P−1)) + 2 = 2,097,152 + 131,062 + 2 = **2,228,216** = 543·4,096 + 4,088.
- Measured, with REF 1 to 8 clocks after a sample instant: 543 samples, which is 2,224,128 (`lagk` S1147). lag − model = −4,088, and |−4,088| < 4,096, so the cell fits (S2095–S2098).
- This is the same value as the builder's LONG-vs-filt0 trace.

**2. The wrap pair at T19.**
- Index 8: φ = (262,144 − 10) & (P−1) = 262,134 (S986). ψ = 262,138 = P/2 − 6, so D = 0 and the model is 2,097,154. Measured 512 samples = 2,097,152, which is −2: fits.
- Index 9: φ = 262,135, ψ = 262,139, so D = P − 1 and the model is 2,621,441. Measured 640 samples = 2,621,440, which is −1: fits.
- **c wrong by one in either direction:**
  - True c = 5: index 9's true D is 0, so lag ≈ 2,097,152 and lag − model = −524,289. That gives `noff` (S2102), an `off cell #… i9` line (S2103–S2123), and OTHER (S2136).
  - True c = 7: index 8's true D is P − 1, so lag − model ≈ +524,286, and the result is OTHER again.
- **General result.** With true c' = c + d:
  - index 8 fits only if d mod P is in {0, −1, …, −(2K−1)};
  - index 9 fits only if d mod P is in {0, 1, …, 2K−1};
  - this allows for quantisation of up to one sample on either side;
  - with 4K < P = 128K, both fit only when d ≡ 0 (mod 2^T).
- So **c cannot be wrong and still FIT** at any tap 8..22, given the model's form. A cell with no reading turns FITS into NO READING (S2137), never into FITS.

**3. Two CFIX failures.**
- **(a) c varies within a tap.**
  - A LAD tap-6 edge implies ck ≠ `lagC[6]`, so `lagMix[6]` = 1 (S1798–S1799), `lagSt[6]` = 1 (S1801), and `modelSt` = 2 (S1822).
  - At plan time: `cwTr` = 0, `cwSrc` FALSE (S486–S487), and the pair sits at P/2 and P/2 + 1.
  - At report time: `lad_ok` TRUE, so `v_cfix` takes the S1852 branch, "did not give one c".
  - The LAD 6 line reads `c VARIES` (S1931). MODEL reads FAILS (S1949). Every SWEEP and LONG fit line reads WITHHELD (S2077–S2079). FT and LONG vs filt0 still read (`cmp_ok`).
- **(b) GPH fails.**
  - One tap-22 run gives δ = 5, so `v_gph` prints `4..5 - RIG FAIL GPH` (S1730–S1733).
  - `lad_ok` is FALSE (S1519), so `v_cfix` takes the S1850 branch.
  - BAND, LAD and MODEL read WITHHELD. FT and LONG vs filt0 still read.
- Both match the header (S175–S181).

## Answers to the arbiter's questions

- **Frame (Q1/item 2).** ψ = g mod P, with g from the GETCT that is the instruction after the DRVH, is a frame an agent's PASM can reproduce. The DRVH-to-GETCT relation is fixed whatever precedes the DRVH. CFIX genuinely fixes c before any long-tap reading can say FITS:
  - `v_fit` requires `cfixOk` (S2077);
  - `cfixOk` requires the ladder to hold under `lad_ok` with `modelSt` = 0 (S1840);
  - that requires every LAD edge at every phase of taps 1..7 to give one c mod 2^T, and the taps to agree mod the smaller period (S1795–S1799, S1818–S1820).
  
  The builder's wrap-pair argument is correct (trace 2), except for N4's text slip.
- **Q2 (planning from the ladder).** Not circular.
  - The ladder data only choose where the long-tap cells sample. The long-tap cells are new measurements, and `pred_c` judges each one with its own measured ψ (S1180, S1165), not with the planned phase.
  - The premise is checked twice over: CFIX requires x = cStar + deltaV (S1840), and CAR requires every cell's rise target to carry its planned φ (S1213).
  - A ladder that fails leaves the pair at P/2 and withholds the fits. It cannot produce a FITS.
  - B3 is the one defect here: the line that reports the plan.
- **Q3 (log volume).** No link risk.
  - 460 KB over about 130 s is about 3.5 KB/s on average. The LAD-phase peak is about 300 bytes every 10–15 ms, roughly 25 KB/s, about an eighth of 2 Mbaud.
  - The debugger blocks only cog 0, and cog 0 prints only between runs, after the worker has stopped. So printing cannot disturb a capture.
  - The silent-load memory is about compiled DEBUG data (8 bytes here), not runtime volume.
  - The per-run RAW printing protects the raw data, if pnut-term-ts flushes as it goes (unverified). It does not protect the verdicts (N2).
- **Q4 (falling edge).** Covered in the rig's frame by CAR's exact interval at K = 1 and by the ladder judging every edge. The agent-portable fall frame is unsupported, and a measurement is cheap (B2).
- **Item 5.**
  - **Readings:** every reading is reachable. The exception is CFIX's third branch (N5).
  - **Controls:** every control can fail (CFG, CERT, CW, CAR, CTLT, NIB, CTLP, SEL, CTLT3, GPH, CFIX), and every gate flag has a TRUE assignment.
  - **Precedence:** every code line that mixes `& | ^` with arithmetic is parenthesised (S541, S661, S856–S873, S986, S1165, S1180, S1213–S1223, S1247–S1264, S1680, S1689, S1795, S1819, S2311).
  - **Pins:** driven pins are P32 and P35, plus the CERT 15 kΩ lows on P0..P7 and P32..P47. P33 and P34 get WRPIN only, with DIR low. No other pin is touched.
  - **HUBSET:** only `%0100` words are issued (see N9).
  - **Source comments:** they describe the code; the EF and SD citations are source references, not history.
  - **Printed fields:** B1 and B3.
- **Item 6 (run time).** Plausible. A tap-22 cell is settle 2(N+2)P, plus a wait of about P, plus capture (2N+3)P + 192K. That averages about 28P ≈ 0.59 s, and 160 cells come to about 94 s, which matches V4.6's 94.6 s. The longest single run is about 0.95 s against its 2,102 ms limit. The longest silence is under 1 s (`plan_wrap`'s ladder fit, or one tap-22 run), so the 10 s line rule is sound. N3 covers the 240 s rule.

---

## Round 2 (delta review of the build in design §V4.10)

**Verdict: NOT READY, on one BLOCKING item, and it is a one-line fix.** The SRC edge positions are still printed on the 750 runs at K > 1 (SWEEP and LONG), and nothing judges them there. This is the residue of B1. Everything else in §V4.10 is in the code and correct:
- B2 is measured, and the edge timing is unchanged.
- B3's line now carries x only.
- The new readings, the c ± 128 branch, the LAD count check and the interim report all trace correctly.

Once R2-B1 is fixed the rig is READY. The fix is Spin2 only, in `raw_line`, so no PASM row changes. The arbiter can confirm it from the diff and a recompile; another full round is not needed.

- **Build check:** I ran `pnut-ts -d -l` v1.55.12 on a copy (`/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pn-rv4/r2.spin2`). It exited 0.
  - `.bin` is **28,246 bytes**, sha256 **`398bd27aa0837ecec90ed75c79c4068c8ae0afb43452eca27d7425d43dcc31e5`**, the same as the arbiter's build.
  - Listing: OBJ 19,020; VAR 397,464; DEBUG records 2; DEBUG data 8 of 10,746 bytes; CLKMODE `$010009FB`. These match the header (S283–S284).
  - Memory: 28,246 + 397,464 = 425,710 bytes, leaving about 82 KB below `$7C000`.
- **S-lines** below are those of the new file (2,639 lines).

### The inline block (listing rows 736–745, hub `$009D6`–`$00A6F`)

- **The long before the DRVL is unchanged.** Every long from `setxfrq` through `drvl #32` is identical to round 1: `$FD63_C21D` … `$FD64_4059` `$FD63_D61A` `$FA63_DBE5` `$FD60_2224` `$FD64_4058`. The block only moved from `$009A8` to `$009D6`. No instruction before the last DRVL changed, so no edge moved. The RAW `ref`/`fx` edges and CAR's interval check (S1311, unchanged) see the same targets.
- **New: `getct phi` = `$FD63_C81A`, directly after `drvl #32`.** Its D field decodes to `$1E4`, which is `phi` in the map (cmd `$1E0` … phi `$1E4`). `phi` is last read by `add t, phi` (S818), which comes before the timed loop. S847 stores it to `R_GF` after `end`. Per `inline_pasm.yaml`:304, the register is copied back at END.
- **`djnz n,#.pulse` = `$FB6F_DDF6`**: the 9-bit field is −10, which lands on the ADDCT1 at `.pulse`. The JMPs are `$3D90_0008` (+8) and `$3D9F_FFE4` (−28), unchanged.
- **Slack after the DRVL.** At taps 0..7 the second pulse follows: `getct`, `add`, `djnz`, `addct1` take about 10 clocks before the next WAITCT1, against H ≥ 64. The new instruction cannot delay the second rise.
- **Hub access.** The timed section (first WAITCT1 to last DRVL) still holds no hub instruction. The new GETCT comes after the last DRVL in any case. The header's OPCODES rows (S283–S299) match the listing.

### BLOCKING

**R2-B1. The SRC edge positions are printed at K > 1 with no reading.**
- `raw_line` prints `src n: e…` for every construction-P run (S1431–S1439, gated only on `K_TIMED`).
- SRC VS REF judges only runs with `R_KLOG == 0` (S1935).
- So the 750 SWEEP and LONG RAW lines each print two SRC edge positions that no reading uses. CAR judges only their count (S1298).
- The header's field map (S244–S245) says "src edges (SRC VS REF …)", which is not true for those lines.

**Fix (choose one):**
- **(a), recommended.** At S1431 print the positions only when `fv(ri, R_KLOG) == 0`. At K > 1 print the count only (`src n`), which CAR judges. Amend S244–S245 to say that src edges are printed at one sample per clock only.
- **(b)** Extend SRC VS REF to K > 1 with the one-sample class rule, |SRC − REF| ≤ 1 sample. That is a weaker fact and adds code to cog 0's judging routines.

### Hand traces of the new judging code

- **`v_srcref` (S1914–S1969).**
  - Take a LAD T3 L0 φ5 run with REF edges 143, 270, 399, 526 (71↑, 135↓, 199↑, 263↓) and SRC edges at the same samples. Each `v` = 0 and the direction is the same (S1939–S1945), so `cnt` = 4, `vmin` = `vmax` = 0, and the reading is **SAME SAMPLE ON EVERY EDGE**.
  - SRC edges 141, 268, 397, 524 give −1 on every edge: **ONE OTHER VALUE −1**.
  - One SRC edge with the wrong level gives `ndir` = 1: **OTHER** (S1953). That is reachable, because CAR checks only SRC's count.
  - **`nedge <# 4`.** At K = 1, CAR requires NREF = NFX = 2·NP = 4 and NSRC = NREF (S1298). So `n` is 4 and all four stored SRC edges (`ns < 4`, S919) are compared. No run with CAR can have an SRC edge beyond `R_ESRC + 3`.
  - The scope covers NIB, CTLP, SEL, LAD and FT, all at K = 1. They are unfiltered on the SRC and REF lanes, so they are valid inputs.
- **`v_fall` (S1871–S1912).**
  - LONG T22: np 1, so `dlf_of` = gf − (tr + H) (S1242). With gf = tr + H + 4 this gives 4 = `deltaV`: **SAME FRAME AS THE RISE**.
  - LAD (np 2): the last fall target is tr + 2H + H = tr + 3H, which is correct.
  - One run reading 5 gives **DIFFERS FROM THE RISE (4..5)**.
  - All runs at 5 with `deltaV` 4 also give DIFFERS, because S1902 requires `vmin == deltaV`.
  - A failed GPH gives WITHHELD (S1898).
  - K_TRANS runs, whose `R_GF` stays 0, are excluded (S1887).
- **`v_xinit` (S1829–S1869).**
  - Visit 2's `tr − tx` = 64K + xs − 6 (`pn-analysis.md`:23) and `R_XLEAD` = 64K + xs (S609) give −6 at every K and every xs: **ONE VALUE −6**.
  - Any other run gives VARIES (min..max). It is gated only by `timed_ok`, and it gates nothing, which is correct: the quantisation bound holds for any grid offset.
- **The c ± 128 branch of `v_fit` (S2391–S2406).**
  - It is tried only when `noff > 0 and nnr == 0 and cells == want` (S2393). So `cell_fits`' "CAR holds" premise is met, because `nnr == 0` means every cell passed `car`.
  - Trace: LONG T19 with true c = cStar + 128.
    - At c = cStar, index 8 is off by P − 128, about 524,160, so `noff` ≥ 1.
    - At cStar + 128, every cell, the wrap pair included, is within one sample, so `offP` = 0 and the reading is **OTHER - FITS THE MODEL AT c + 128 INSTEAD**.
    - `offM` is not 0, since the index-9 cell is off by about P − 128.
  - At tap 8, c + 128 ≡ c − 128 (mod 256), so the `+` branch prints first, as S235 says.
  - With a cell lacking a reading, the branch is skipped and the reading is plain OTHER, following the ordering rule.
- **`fit_ladder`'s count check (S2037).** `lad_nl(t) << t` gives 4·2^t at taps 1..4 and 2·2^t at taps 5..7, which equals the plan (S483–S487). Take one tap-5 cell away: 63 ≠ 64, so `lagSt` = 2, `modelSt` = 3, MODEL reads NO READING, and CFIX fails (S2087). `v_ladder` prints LAD NO READING (S2167). `lagNob` and `lagMix` still take precedence (S2035).
- **Interim `report(FALSE)` (S503, S1112–S1196).**
  - It runs once, at `t == T_LAST`, before the first tap-22 `leg`.
  - Every gate is computed (S1139–S1148) before the first reading line (S1149). The timing-frame readings also come after CFIX. So no verdict precedes its gates.
  - At that point every group a gate reads (CTLT 15, CTLP 10, NIB 4, SEL 8, LAD 568) is complete. The interim gates are judged over full inputs.
  - Tap 22 is skipped in both `v_fit` and `v_vs0` (S1169).
  - It writes only gate flags and the ladder arrays. It does not write `cwTr` or `cwSrc`, the only state the remaining runs read (`phv_long` S1043), so the tap-22 phases are as planned. `fit_ladder` recomputes the same values from the same LAD records.
  - The final `report(TRUE)` recomputes every gate over all runs and prints `=== FINAL REPORT (… supersedes …)`. The banners (S1126/S1128) and gate lines (`=== INTERIM GATES` / `=== GATES`) separate the two reports. RESTORE prints only in the final.
- **Every printed field now has a reading, except R2-B1.**
  - `tr-tx-xl` is judged by XINIT FRAME, `gf-tf` by FALL FRAME, and `g-tr` by GPH.
  - `src` is judged by SRC VS REF at K = 1, by CAR (count only) at K > 1, and is absent on construction T (S1431).
  - The others are as in round 1.
  - `psi` is g mod P, with g judged by GPH; it enters the LAD, SWEEP and LONG readings and is a derived value elsewhere.
  - The WRAP PLAN line carries x only, judged by CFIX (S536–S542).
- **Precedence.** The new lines that mix arithmetic and bitwise operators are parenthesised: S685, S1236, S1242, S1249, S2037, S2283. `lc` (S2568–S2572) marks a full line by writing `~` at `LB_N − 2`, and the terminator at `LB_N − 1` stays intact.
- **Pins and HUBSET.** `hub_filt` (S679–S686) issues a word only when D[31:28] = `%0100`. `set_filters` and `restore_filters` use only `hub_filt`; `grep hubset(` finds only S686. Pins are unchanged.

### Plan script

`python3 -I engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pn-v4-plan.py` prints:
- PLAN runs 1,586;
- TIME total 130.4 s, of which LONG T22 is 94.6 s;
- LONGEST run 0.885 s; LIMIT tap 22 L3 2,102 ms, tap 7 L3 300 ms;
- WORST samples 5,184;
- the trace numbers as quoted in V4.7.

Its c + 128 row (index 9 at −32,769, just past K) agrees with the amended N4 text. **The script prints no line count and no report time.**

### NON-BLOCKING (round 2)

- **R2-N1. "FITS AT c ± 128" does not fix c to the clock.** The wrap pair was placed for cStar, so under c′ = cStar ± 128 it sits 128 clocks away from c′'s discontinuity. That branch fixes c′ only to the spread phases' one-sample resolution. At taps ≥ 15, K ≥ 256, so c′ + d with |d| up to about K would also fit. Add one clause at S231–S237: the c ± 128 sub-reading does not fix c to the clock.
- **R2-N2. Line count.** My estimate, by hand from the report routines and not from a script: 1,586 RAW lines + about 175 final-report lines + about 160 interim lines + about 20 header and banner lines ≈ **1,950 lines**. At about 270 bytes per line (the design's 460 KB / 1,700) that is about 530 KB. The header's "about 150 s" end time is plausible with two reports of about 5–10 s each. Put the line and size estimate in the run sheet; the operator's only stop rule (no line for 10 s, S269) is unaffected.
- **R2-N3. The two reports print identical reading text.** Interim and final reading lines share the same wording, and only the banners and gate lines separate them. A second reader must split the log at `=== FINAL REPORT`. Either say so in the run sheet and analysis brief, or prefix each interim reading line with `INTERIM`.
