# P-G rig review 1 (fresh reviewer): Visit 2 and Visit 3 USB %11011

**Visit 2 (`test-evidence-trust-pg-usb-status-start.spin2`): NOT READY.** Two BLOCKING items (B2, B3), five SHOULD FIX.
**Visit 3 (`test-evidence-trust-pg3-usb-d14.spin2`): NOT READY.** Two BLOCKING items (B1, B2), four SHOULD FIX. B1 alone stops the program before its first run.

- **Rigs:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/`. In this note `V2 S<n>` and `V3 S<n>` mean line n of the V2 and V3 sources.
- **Design:** `pg-design.md`. **Questions:** VO-J-087 (`VERIFICATION-OPPORTUNITIES.md:132`), VO-J-088 (`:133`). **Screen:** `need-screen.md` (G1–G3 V2, G5 V3, G4 SE1 cut).
- **Build check:** `pnut-ts -d -l` v1.55.12 on copies in `/tmp/claude-1000/pg-review-1/` (scratch), exit 0 for both. V2 `.bin` 27,534 bytes, sha256 `468ff2c6…84957bc5`. V3 `.bin` 21,382 bytes, sha256 `3853bd34…220f7a0d`. Both match the design note §0 table and the `.bin` files in the repo.
- **Listing check:** I decoded the V3 feeder image long by long from the hub dump (`$000B8..$00277`: every instruction from cog `$000` through cog `$06F`, and the data longs `cfg_drv_ $76` and `sncfg_ $36`). For V2 I decoded the start-variant block, the records, the stream loop, `f_mon` and `f_off` (`$0013C..$002CB`), and the sampler bodies of both programs.
  - **RQPIN:** every one is the C0I form, bit 19 = 0. V2 `$FA85_3200`, `$FA84_7400`; V3 `$FA84_9C02`, `$FA84_9E00`. The samplers contain no RDPIN, AKPIN or WxPIN.
  - **V3 sniffer guard:** `TEST q_,#$C0 WZ` = `$F7CD_0EC0`, then `IF_NZ JMP` to cog `$56` = `F_ABORT`. `CMP q_,#$36 WZ`, then `IF_NZ JMP` to `$56`. Then `DIRL #$42`, `WRPIN q_,#$42`, `WXPIN p_sx_,#2`, `DIRH #$42` (`$FD64_8441`, cog `$1D`).
  - **V3 `f_off`** (cog `$69`): `DIRL #$42`, `WRPIN #0,#$42`, `DIRL #$40`, `WRPIN #0,#$40`, `OUTL #$40`, `WAITX #100`, `RET`.
  - **Pin ops on P2/P3:** a search of both hex dumps for pin-op words with D = 2, 3 or `$42` finds only those three V3 words and V2's single `DIRL #$42` (in `f_off`, `$002BC`). The only DIRH of P2/P3 in either image is V3 cog `$1D`. No OUT-class op (OUTx, DRVx, FLTx) names P2/P3. `DRVC` appears only on `#0` and `#1`, `FLTL` and `OUTL` only on `#$40`.
  - **V2 start variants:** the four variants are the same 13 instructions, all conditional WRPINs (`$00150..$00177`), so the timing is identical, as the design claims.
  - **Stream loop:** V2 cog `$43..$49`, V3 cog `$40..$46`. TESTP 2 + IF_NC JMP 2/4 + WYPIN 2 + ALTS 2 + MOV 2 + DJNZ 4.
  - **Fill:** `$FD80_0001` = JMP, R = 0, A = 1, so it jumps to cog `$001` (`f_trap` / `s_trap`). Every image is `$7C0` bytes = `$1F0` longs (V2 `$0FC→$8BC`, `$8BC→$107C`; V3 `$0B8→$878`, `$878→$1038`).

## Findings

### B1 — BLOCKING (V3): `consts_ok()` is false at run time, so V3 prints RIG FAIL and runs nothing

**Where:** V3 S368: `R_FLATE + NFRES == R_FTRAP`. The CON values are V3 S224 `R_FLATE = 11`, S230 `NFRES = 13`, S231 `R_FTRAP = 29` (listing: `0000000B`, `0000000D`, `0000001D`).

**What happens:** 11 + 13 = 24, which is not 29. `main` (V3 S321-323) prints "RIG FAIL: a pin, word, guard, layout or image constant is outside the rig's set; nothing runs" and then "NO VERDICT". CONT never runs. The whole visit is lost.
- The layout itself is harmless. The feeder's 13-long block lands on `rec[11..23]`, and `rec[24..28]` is unused.
- Only the check is wrong, and it is evaluated at run time, so the build cannot catch it.
- V2's matching check holds: 10 + 18 = 28 = `R_FTRAP` (V2 S503).
- I re-evaluated every other term of V3 `consts_ok()` by hand (pins, words, the BAUD `frac` values 3932 and 491, `R_BUF*4` = 392, image sizes, alignment, `sncfg_`). Each one holds.

**Fix:** renumber V3's tail so the blocks are contiguous: `R_FTRAP 24`, `R_STRAP 25`, `R_SLATE 26`, `R_ST0 27`, `R_ST1 28`, `R_STRM 29` (`R_BUF` and `REC_N` follow). Keep the exact-equality check. Every `#R_x*4` immediate stays under 512. Then rebuild and update the design note's hash. The design's claim that "`consts_ok()` checks …" was never executed. A hand evaluation of `consts_ok()` should become part of the builder's hand traces (design §5.3), because it is the one gate that decides whether anything runs.

### B2 — BLOCKING (V2 and V3): the G5 BIT TIME reading at baud 3932 can read MOVED from a pacing stretch, with no gate to catch it

**Where:**
- V2: S993 (`F_5BT` from `rl[1]+rl[2]+rl[3]`), verdict S1772-1790.
- V3: S682, verdict S904-922.
- The pacing loop: V2 S2057-2062, V3 S1338-1343.

**What happens:**
- **How the bit time is measured.** It comes from the K×12, SE0×12, J×12 runs. Software writes those states one per bit, each after a DP IN rise (see B3 for the margin).
- **What a late write does.** It makes the previous state last one more bit (SD:4610: "Otherwise, the last-set state will remain").
- **What catches it elsewhere.** In G1/G2, the STREAM gate (`cmpruns`) catches a stretch. G5 has no such gate. STRUCT checks only the order of the codes (V2 S991, V3 S680).
- **One stretch is enough.** At 3932, 36 bits is 100 samples. One stretched bit makes it 102 or 103 samples, which is `bt10` 170 or 171 against `xp10` 166. 171 fails the 3 % test (|5|×100 = 500 > 498). So **a single stretch can print `MOVED ratio x1000 1030`**, and two always do.
- **Why it looks like a finding.** That is a clean-looking reading that "D14 moved the bit time", caused by the rig. W1 (D14 = 0) is the word whose transmitter behaviour is unknown, and it is the most likely to differ.
- **Why the cross-check cannot catch it.** V2 and V3 share the same loop, so the design's §5A cross-check would print V2 AND V3 AGREE on the artefact.

**Fix:**
- **Measure the bit time from the hardware-timed part of S5 instead.** Use the span from the first SOP K run (`rs[4]`) to the start of the automatic-EOP SE0 run: 8 sync + 16 data bits = 24 bits. `$A5` and `$5A` need no stuffing. The packet engine times these bits from the NCO, and the FIFO holds whole bytes with 8 bits of slack (EF-093's measured byte pacing).
- Keep the state-run figure printed as characterisation.
- As a stretch detector, require `|rl[1] − rl[2]|` and `|rl[2] − rl[3]|` ≤ 1 sample. A failure is a premise failure (new PB bit), so the run is unread. This check does not assume the nominal baud, so a truly moved baud is still readable.
- Add a hand trace: one stretched K → premise failure, not MOVED.

### B3 — BLOCKING (V2; also bears on V3 through B2): the full-speed write margin is not ~10 clocks and is not shown; if it is short, every FS G1/G2 cell reads NO READING, and FS is the configuration VO-J-087 names

**Where:** V2 S2050-2062 (SYNC and STREAM). The claims are in design §3 ("within about 10 clocks after the DP IN is seen high") and §7 risk 1.

**Ruling on the margin:**
- **What the deadline is.** HM:1501 says the output buffer "empties" at the next bit period after each state. SD:3845 says IN is raised again only "on the next event". So the take at boundary B_k raises DP IN, and the next state must land before B_(k+1). The NCO at 3932 gives bits of 16 or 17 clocks.
- **What the path is.** The ~10 clocks is counted from "seen". It leaves out the poll granularity and the TESTP data age: TESTP reads the pin as it was 2 clocks before the instruction (`p2kbArchIoPinTiming`), and the poll period is 6 clocks.
- **The worst case.** A TESTP that just misses the rise is followed by the next TESTP 6 clocks later. Then come JMP not taken (2) and WYPIN (2). That is **14 clocks from the rise to the end of WYPIN, plus L1** (smart pin → IN) **plus L2** (WYPIN bus → transmitter). Both are undocumented.
- **The arithmetic.** Stepping the loop through the 16/17-clock boundaries gives a write-to-boundary δ of 10.7–14 clocks (+ L2) with L1 = 1. The margin is therefore about 0–3 clocks against latencies nobody has measured.
- **What it does to readings.** In G1/G2 a shortfall is caught (STREAM), so it is never a false reading, but FS G1/G2 would then be NO READING. VO-J-087's row specifies "Host mode, full speed". LS is the builder's addition and would be the only answer. In G5 the shortfall is the false-reading path of B2.

**Ruling on "DP IN rises once per state write":**
- No separate measurement is needed.
- EF-093's packet routine gated its SOP write on DP IN after a WYPIN J and a settle, and sent 5 of 5. So a state take raises DP IN, which is measured support.
- In-run, a missing rise stalls the loop → HUNG. A lost or extra state → STREAM failure.
- Record B's INA bit 1 (DP IN after the J take) is in every RAWP line, which is a direct observation (see N10).
- The premise is guarded in G1/G2, and not in G5 (B2).

**Fix:**
1. Shorten the path from the rise to WYPIN. Either:
   - replace the `TESTP / IF_NC JMP` poll with `JNP #PIN_DP,#$` (a 4-clock loop that falls straight into the WYPIN, about 10 + L1 + L2 worst case); or
   - use a selectable event on the DP IN rise with `WAITSE1`, which gives a fixed wake latency.
   Do the same in SYNC (V2 S2052-2055) and in V3 S1333-1340. Keep the next-value fetch after the write, as now.
2. Print one line per speed: STREAM failures k of N synthetic runs. A pacing shortfall is then named as such, and not read as scattered `prm 2` cells.
3. Correct design §3 and §7 risk 1 to the worst-case figure above.

### SF1 — SHOULD FIX (V2): G1 requires n1 to read CLEAR, though neither document predicts a 1-bit SE0

**Where:** V2 S1470-1471 `agree(e[0], 0)` in both `sd` and `hm`. The pre-registration is at V2 S190-191.

**Why:** A 1-bit SE0 after `$A5` is not an EOP under the usual SE0-SE0-J form. If the receiver stays in the packet, the J×12 that follows is twelve NRZI 1s, which is a bit-unstuff error. Then [6] is SET at n1 under **both** documents (SD:4623 and HM:1507 both list bit-unstuff). The verdict would then print OTHER even when n2/n3/n4 separate SD from HM cleanly. n1 is not a discriminator (the VO row's discriminator is n3 vs n4).

**Fix:** drop n1 from the `sd`/`hm` agreement and print it as characterisation, or pre-register "n1 SET (unstuff after a non-EOP SE0)" as compatible with both. Update design §4.3 to match.

### SF2 — SHOULD FIX (V2 and V3): KNOWN WORDS prints `SD:4585 DISAGREE` for a cell that VARIES or did not read

**Where:** V2 S1803-1807; V3 S936-940.

**Why:** The gate before it requires every W0/W3 repeat to read, but c0 may still differ across repeats. In V3, PADKNOWN checks only STRUCT = 1, so c0 can still vary. `cread` then returns `CR_VARIES`. The line then prints "c0(W0) VAR … -> SD:4585 DISAGREE": a non-result printed as a reading.

**Fix:** print NO READING (VARIES) when either cread is negative.

### SF3 — SHOULD FIX (V2 and V3): IDLE prints OTHER when a word did not read

**Where:** V2 S1791-1802; V3 S924-935. `if v <> 0 → ok := FALSE` treats `CR_NOREAD`/`CR_VARIES` as a non-%00 code.

**Fix:** a negative v gives "NO READING (Wn)". OTHER is only for a read code ≠ %00.

### SF4 — SHOULD FIX (V3): RECEIVE prints OTHER when a word did not read; the per-D14 line conflates the two as "OTHER / NO READING"

**Where:** V3 S967-971, S979-989; `rconv` S991-1005 and `sconv` S1007-1022 return −1/−4 alike for "not read" and "inconsistent".

**Fix:** return distinct codes (−1 not read, −4 inconsistent) and print NO READING or OTHER separately. Pre-register both.

### SF5 — SHOULD FIX (V3): SNIFFOK presupposes that the receive convention follows the transmit convention, so two of the four plausible outcomes print NO READING

**Where:** V3 S946, `sniff_ok` S1024-1033: (W0, s1) and (W3, s0) must read the driver's J as `%001`.

**Why:**
- **Transmit EXCHANGED, receive IGNORES D14.** W3's J is DM-high. A D14-blind (FS-convention) sniffer calls that K, so SNIFFOK fails and RECEIVE prints NO READING, although the data answer IGNORES.
- **Transmit UNCHANGED, receive FOLLOWS D14.** The same happens.
- **Result.** IGNORES is reachable only if transmit is UNCHANGED, and FOLLOWS only if it is EXCHANGED (§1.5.2 rules 1 and 3).
- **Scope.** This is the builder's added sniffer matrix, so it is not core VO-J-088. Hence SHOULD FIX.

**Fix:** make the gate D14-agnostic. Example: "for W0 and for W3, at least one sniffer setting decodes `$A5 $5A` and reads SE0 = `%100` with J/K complementary (`%001`/`%010` or swapped)". Then derive the convention.

### SF6 — SHOULD FIX (V2): G3 DIFFERENT does not name the field, though design §4.3 pre-registers "DIFFERENT (field named)"

**Where:** V2 S1678-1682 set `same := FALSE` without recording f or c; S1695 prints only "see the G3 field lines".

**Fix:** collect the differing field numbers, and the arm (LU/UL), and print them on the verdict line.

### SF7 — SHOULD FIX (V2): the G2 bit [3] HM reading is labelled "HM (SE1 IN)", but SE1 is cut and never driven

**Where:** V2 S485, S1627.

**Why:** "Never set on J, K or SE0" shows only that [3] is not a steady-state bit. It cannot show that [3] *is* SE1-in. The ledger text would over-claim.

**Fix:** label it "HM-CONSISTENT (not steady state; SE1 not driven, SE1-in not shown)", in the program and in design §4.3.

### NOTES

- **N1 (V2, V3): TRAP is unreachable as a status.**
  - A worker that lands in the fill writes `TRAPMARK` and stops without writing DONE. `run1` therefore records HUNG (V2 S712-719), and TRAP is checked only when `st == ST_OK` (V2 S936-938, V3 S643-645).
  - `R_FTRAP`/`R_STRAP` are not printed in RAWP, so the log cannot tell a trap from a hang. Either way the run is unread, so no reading is affected.
  - Cog `$001` is a safe halt: TJZ guard, WRLONG, COGID/COGSTOP, and nothing writes registers 1–4.
- **N2 (V2):** G3-POS checks bytes 0 and 3 only (S1638). The HWP gate checks all four (S1277).
- **N3 (V2): G3 LOWER is a coarse sensitivity control.** An unconfigured upper pin makes the DP IN the pad level, so sync fails and `F_SOK`/`F_NB` differ. SENSITIVITY SHOWN does not show sensitivity to order or timing. SAME therefore means "no difference in the printed fields", which is what the program says (S213-215).
- **N4 (V2): MON cannot tell relative −2 routing from Visit-3 jumpers left fitted.** The pad readings are still pad levels either way, so no wrong reading results. But §5A's "jumper-free second observer" then rests on the run sheet. A cheap absence leg would close it: repeat MON with P2/P3 at A = own (`WRPIN 0`, DIR low); their floating pads must not follow all 8 patterns. It needs no drive.
- **N5 (V3):** CONT runs only first. A closing CONT (3 more runs) would bound a jumper lost mid-run. PADKNOWN and STRUCT catch most of these.
- **N6 (V3): the comments overstate the SNIFF read points.** The comments (S105-111, S718-720) say 9..10 bits. Integer `spb10` (16 at 3932, 44 at 491) puts m3 at 8.4 / 8.8 bits into the J hold and m1 at 9.6 / 9.1 bits into the K hold. That is still past HM's 7 bits (margin ≥ 1.4 bits). Correct the comments.
- **N7 (V2):** `any` and `n1` in `g2_bit_verdict` (S1517, S1542-1545) are dead locals.
- **N8 (V3):** the sniffer is enabled while P0/P1 still float, so it sees an undriven line first. This is the right order for the fight guard: P2/P3 are never set up while P0/P1 drive. The decode relies on the reset toggle being 0; a fresh DIRL reset does that.
- **N9 (both): G4 is absent, and the %11 patterns are not SE1 arms.**
  - Every WYPIN value is 0–3, `$80` or a data byte. WYPIN has no code that produces SE1.
  - The MON/CONT %11 pattern drives both lines high as plain pins (`WRPIN #0,#$40` first), with no USB receiver active.
  - The G3 LOWER line holds DP low, so it cannot form SE1.
- **N10 (V2): a free in-run observation is available.** Record B's INA bit 1 (DP IN after the J take, nothing acknowledged) is in every HWP/G3/G5 RAWP line and in the G3 fields. A one-line count would put the "state take raises DP IN" observation in the log.
- **N11 (V2): pad/status latency is uncalibrated** (builder's risk 6). The AT7 upper bound (8.5 bits) leaves about 1–1.5 bits for receiver latency on [3] and on HM's [0]/[1]. The raw dS/d3h/d3p are printed, so an OTH is diagnosable.
- **N12 (V2): the J-code reference is self-calibrated from one run.** `jref` comes from the first valid run of each speed (S983-986), which is the FS HWP r1, the program's first USB start. If that one run were an outlier, every later run of the speed would be voided (PB_JC), and the "pad code at a driven J" line would rest on that one run. The risk is low: the pad level is physical, and EF-102's first-start oddity was in the status word. Taking `jref` from the HWP cell's three repeats agreeing would remove it.
- **N13 (V2):** the `fe_hold` comment "a target already passed fires at once" (S2070) is right. SD:2137: the flag is set while the MSB of CT − CT1 is 0.

## The ten checks

1. **Readings reachable; a clean reading from a wrong rig; unregistered prints.**
   - V2 G1/G2/G3/G5 and V3 TRANSMIT/IDLE/KNOWN are all reachable.
   - V3 RECEIVE is reachable only in two of four worlds (SF5).
   - The clean-but-wrong paths are G5 BIT TIME at 3932 (B2), and KNOWN WORDS / IDLE / RECEIVE printing a reading for a non-result (SF2–SF4).
   - Every other printed item is a registered reading or registered characterisation (eLast, HWP auto-EOP, selfK/selfJ, SOPA, DECODED, SELF J/K).
2. **Gate flags, TRUE and FALSE.** I checked every flag in design §4.4 and §5.1 against the code, in both programs. Each has both a TRUE and a FALSE assignment. None is one-sided.
3. **Controls.**
   - MON (effect + swap) passes, with N4.
   - HWP (`$A5 $5A $3C $C3` cannot arise from a deaf receiver) passes.
   - STREAM (count, codes and inner lengths) passes for G1/G2; G5 lacks it (B2).
   - UNSTUFF (positive) with n2 (negative) passes.
   - CTL G2 n = 12 (held bit alone, then the following state alone) passes.
   - G3 LOWER passes, with N3.
   - G5 CTL IDLE CHANGE (%00 then complementary) passes.
   - V3 CONT (first, stops on fail) passes, but is unreachable until B1 is fixed.
   - PADKNOWN passes. SNIFFOK presupposes an answer (SF5).
   - The two premises are ruled in B3.
4. **State consumed before a control reads it.**
   - Samplers and records use RQPIN only (verified encodings).
   - DP IN is consumed only by SYNC's own WYPIN, 4 clocks before the first poll (≥ 2, SD:3847). In the stream, every TESTP follows its WYPIN by 8 clocks.
   - P0's IN is never used.
   - Between runs, the worker's own `f_off`, its stop, and cog 0's two PINCLEARs (DIR 0, WRPIN 0) put every pin in reset. Sample 0's premises (J code, bits 4/5 clear) re-prove the start state.
   - Pass.
5. **Two-cog arms.**
   - Both cogs wait on absolute CT targets from one counter.
   - LATE (MIN_AHEAD), ORDER (|tw0 − st0 − LEAD| ≤ 64), CAD, PRE (sample 0 a settled J) and STREAM each fail a run loudly, as an unread run with its status printed.
   - G5 has no STREAM (B2).
6. **JUMPER FIGHT (V3).** Verified in the listing (above):
   - The only DIRH of P2/P3 comes after both run-time checks. A failed check branches to `F_ABORT` before any DIRL/WRPIN/DIRH of P2/P3.
   - Every `f_off` does `DIRL #$42` before `WRPIN #0,#$42`.
   - Nothing writes OUT on P2/P3.
   - The sniffer is set up while P0/P1 are released, so even a WRPIN slower than DIRH could only drive against an undriven line.
   - On HUNG, COGSTOP drops all of the feeder's DIR bits at once. P2/P3 are then smart `$36` (TT %00, SD:3796: output disabled regardless of DIR) or plain with DIR low, so whatever P0/P1 do, P2/P3 do not drive.
   - Defence in depth: no WYPIN is ever sent to P2, so even a failed TT guard would leave the sniffer in IDLE (15k at most).
   - V2 never raises P2/P3's DIR, so V2 is safe with the jumpers on.
   - Pass.
7. **Like-with-like; images.**
   - tw0/st0/st1 are CT against CT.
   - `consts_ok()` compares hub addresses with hub addresses, and `long[@sncfg_]` with its constant. V3's `consts_ok()` is wrong (B1).
   - Each image is exactly `$1F0` longs: code, `long 0` registers, then the JMP #\1 fill. COGINIT loads only that.
   - Cog `$001` is a safe halt (N1).
8. **Pins.** Only P0–P3 are touched. The selectors are named: V2 `CFG_MON` A = %0110, relative −2 (SD:3742), P2→P0 and P3→P1. V3 uses own-pin read states only. PINCLEAR covers `0 addpins 3`. Pass.
9. **Added coverage.** Every addition is inside VO-J-087/088 scope, and none reaches SE1 (N9).
   - **LS in G1/G2:** SD:4623 and HM:1507/1510-1513 carry no speed qualifier, so LS is a second instance of the same claims. The row's answer as written is the FS line.
   - **G1 n = 8, G2 n = 12** are an extension and the control.
   - **G3 reverse order:** HM's "each" names no order. **G3 LOWER** is a control.
   - **V3 baud 491 and the sniffer D14 matrix:** "D14 with the baud fixed", and what D14 does on the receive side.
   - **G5 in V2:** the arbiter's decision.
10. **Size and time; does each answer its row.**
    - V2: about 183 × 3–4 + 120 ≈ 700–850 lines, under Visit 1's 1,351. Run time is plausibly 5–10 s (DEBUG output about 1.5 s, Spin2 analysis about 15 ms per run).
    - V3: about 150 lines once B1 is fixed; today it prints about 12 lines and stops.
    - V2 answers VO-J-087 G1/G2/G3 as written, provided the FS pacing holds (B3). G3's "upper pin's IN" is in the `F_AIN/F_BIN/F_CIN` and `F_SOK` fields.
    - V3 answers VO-J-088's J/K/IDLE levels and bit time once B1 and B2 are fixed.

## Not checked

- The full V2 hand traces of design §4.6, re-derived from the code. I spot-checked the G5/PAD `bt10` arithmetic (100 × 6 × 10 / 36 = 166).
- Every long of the V2 feeder outside `$0013C..$002CB`, and the Spin2 bytecode.
- Silicon behaviour that only the bench can show: whether L1 + L2 fit the margin (B3), the receiver's treatment of a 1-bit SE0 (SF1), and whether a TT %00 USB pin applies pull-downs (design risk 9).
