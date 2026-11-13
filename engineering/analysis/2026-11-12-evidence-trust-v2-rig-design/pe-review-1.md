# P-E rig review 1 (fresh reviewer)

**Verdict: NOT READY.** There is one BLOCKING finding and two SHOULD FIX findings. Each fix is a few lines in cog 0's judging code. None of them touches the worker or the pins.

- **Rig:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pe-dac-adc-enable.spin2`. `S<n>` means line n of this file.
- **Design:** `pe-design.md`.
- **Question:** VO-J-080 (`VERIFICATION-OPPORTUNITIES.md:125`), screen ids E1 and E3.
- **Build check:** `pnut-ts -d -l` v1.55.12, run in `/tmp/claude-1000/pe-review-1/` (scratch). Exit 0. `.bin` is 18,650 bytes, sha256 `9a981bce14b1d5f4bb3251712a334f634c858b889dcf84daf349dd4d76c0d470`, the same as the design note. DEBUG data is 8 bytes.
- **Listing check:** I decoded every worker long `$000..$059` from the listing's hub dump (object `$0AC..$213`):
  - Every CALL, the DJNZ (−12 to `.round`) and every JMP land on the label the source names.
  - SETQ #5 + RDLONG fill `h_done..h_wy` (`$054..$059`).
  - WRPIN, WXPIN and WYPIN take D from `w_cfg` (`$04F`), `h_wx` (`$058`) and `h_wy` (`$059`), with S = `h_pin` (`$055`).
  - TESTB reads `w_snap`, with the bit taken from `h_obs` (`$053`).
  - REP is `#3` over `w_reads` (`$04D`).
  - The fill runs `$05A..$1EF` with 406 longs of `$FD80_0001`. `$1F0..$1F7` are zero.
  - The image is `$1F8` longs. Every check in the design's §3 listing table agrees with what I decoded.

## Findings

### B1 — BLOCKING: nothing tests that C1 and C3 (OUT low) are the ADC-off state, yet every control and reading uses them as that state

**Where:** S656-667 (`cls01`), S669-690 (`cls00`), S625-633 (`uok`), S713-716 (CTL). Header S101-135. Design §4, row "C1, C3"; design §5, alternatives (a)-(d).

**What depends on it:**
- POS (C2 sep C1) treats C1 as "ADC off".
- U (CU sep C3) and ERRATUM EXTENDS (C4 in C3) treat C3 as "ADC off".
- TABLE HOLDS (C4 sep C3) treats C3 as "ADC off".

The design says C1 and C3 are "measured and never assumed". They are measured, but no code tests that the measurement looks like an ADC that is off. The premise "OUT low = ADC off" is the published `%TT` table (SD:3800). The only measurement of it is EF-071, for `%00001` on P4/P5. For `%00010` and `%00011`, which are the open question, the rig gives it no in-run proof.

**The alternative nobody named** (§1.5.2 rule 1): in these modes the ADC may run at TT `%00` (or `%01`) whatever OUT is. Then C3 and C4 are both ADC streams of the floating pin. The code can then print a recognised reading that is false:
- **ERRATUM EXTENDS.** C4 falls in C3 because two similar streams overlap. U passes whenever the ADC-mode reading (CU) sits apart from the DAC-mode reading (C3); that happens if the two input networks read the floating pin differently. The printed text then says "a running ADC on the undriven pin would not [read as OUT low]". That text is false, because C3 is itself a running ADC.
- **TABLE HOLDS.** C3 is a stream at one level and C4 a stream at another. HOLDS prints "OUT high runs the ADC", but the ADC also runs with OUT low.
- **ENABLES** (TT `%01`). The same applies with C1 as an ADC stream.

**Fix:** pre-register that C1 and C3 are constant. A running ADC on a pin at or near mid-scale toggles, so a constant count is the in-run proof that it is off. Concretely:
- Every C1 sample and every C3 sample equals 0, which is EF-071's measured ADC-off state. (Or each condition is constant at 0 or at 4096.)
- This becomes a condition of ENABLES, TABLE HOLDS and ERRATUM EXTENDS, and of CTL.
- Otherwise the reading is OTHER, with the raw values as the finding.

Add the condition to the header's READINGS and to the legend (S284-286). Add a §6 hand-trace for "C3 non-constant", per rule 7. EF-071's record (C1 = C3 = 0 in every sample) still passes CTL.

### SF1 — SHOULD FIX: ENABLES, POS and CTL accept a constant C2 as "the ADC runs"

**Where:** S664 (`cls01`), S677 (`cls00`), S715 (CTL).

TABLE HOLDS requires C4 to be a stream, not a constant (`inner`, S680), and the design says a constant is "not an ADC stream" (OTHER). C2 gets no such test. A C2 of 4096 (or 0, if C1 were 4096) in every sample still gives:
- ENABLES ("OUT high changes the read state at TT = %01"),
- a passed POS, which lets the TT `%00` reading go ahead,
- and, on run 1, a passed CTL.

With a mid-scale DAC this is unlikely. But it is the same case the rig already sends to OTHER at TT `%00`, and the TT `%01` headline would then publish "ENABLES" for a read state that is not an ADC.

**Fix:** require `inner(r, C2)` in ENABLES, in POS and in CTL. A constant C2 then reads OTHER at TT `%01`, and NOT SEPARABLE (POS) at TT `%00`. Register this in the header. EF-071's C2 (1,958–2,093) passes.

### SF2 — SHOULD FIX: the header's list of printed-but-not-judged values leaves one out

**Where:** S144-145 against S818-825.

The code prints `C1 sep C3` on the INFO line (S822). The header lists only "C4 in CU, C4 sep C2". The design's §5 lists all three. Under rule 3, the header is what the program states before the run, so add `C1 sep C3` there. (If B1's constancy test is adopted, `C1 sep C3` becomes part of a judged condition rather than INFO.)

### Notes

- **N1 — the TABLE HOLDS name claims more than is measured.**
  - HOLDS shows only that OUT high runs the ADC at TT `%00`, which is SD:3800's line. It does not show that the output is off ("x0 = output disabled", SD:3796).
  - With Y = `$8080`, a pin the DAC still drives and a floating pin that the ADC pulls toward its centre can both read near mid-scale. C4 sep C2 is printed and could hint at which, but it is not judged.
  - The label follows the VO's discriminator, so the code is acceptable. The design's alternative (a), "the pin is undriven", and any KB text drawn from a HOLDS result must be limited to the ADC half.
- **N2 — the trap fill stops at `$1EF`.**
  - `$1F0..$1F7` are zero, which execute as NOPs and slide into `$1F8..$1FF`: PTRA's value runs as a `_RET_`-conditioned instruction, then the stale LUT.
  - No traced path reaches `$1F0`: every jump, call and return was checked in the listing, and nothing enables interrupts. So this is not a defect.
  - Putting TRAP_JMP in `$1F0..$1F7` too would be harmless, since they are unused interrupt vectors and PA/PB, and would close the gap.
- **N3 — hub phase (item 5): nothing to pair.** The counted window is the cog-RAM REP loop on INA (`$03F..$042`). The only hub accesses, the per-sample WRLONG and the final DONE, fall outside it. There is no hub-timed arm and no subtracted control.
- **N4 — run 1 is not an exact copy of EF-071's sequence.** It adds WXPIN 0 and WYPIN 0 for `%00001`. Per SD:3925, X only sets when IN rises, and Y is unused in noise mode, so CTL still tests EF-071's pattern. Risk 3 already records this.
- **N5 — two guards cannot fire in practice.**
  - ST_INC (S480-483) can fire only if the hub is corrupted: the worker always writes all 29 data longs, each 0..4096, before DONE.
  - TRAP has no in-run positive.
  - Both are guards, not controls, so this is acceptable.
- **N6 — the worker's guard allows more pins than cog 0 clears.** The guard (`AND %110`, S1102) allows P0/P1 and P6/P7, but `pinsoff` clears only P2..P5. Both reach the worker only from CON values that control W checks (S330-341), so this is not reachable.
- **N7 — the VO-J-080 discriminator has been made stricter.** The VO's two-way rule ("does not separate = E6 extends") is split into EXTENDS (C4 in C3 plus U), OTHER (mixed) and NOT SEPARABLE (U failed), with the `inner` test added. All of these are stricter than the VO. The VO row should name the refined rule when the result is written up.

## Item-by-item

**1. Reachability.**
- Every pre-registered reading can be reached: ENABLES; NOT SEPARABLE (POS); TABLE HOLDS; ERRATUM EXTENDS; NOT SEPARABLE (U); OTHER (constant, and mixed); RIG FAIL (K, TRAP, INC, NOCOG, W); HUNG; NO VERDICT; SAME / PAIR-DEPENDENT / NOT COMPARED; the three E3 forms.
- `RD_NONE` (which `rshort` would print as RIG FAIL) cannot reach a printer. `cls00` and `cls01` always replace it.
- A wrong rig mostly reads as a non-result:
  - wrong observer pin → K fails;
  - OUT never set, or the TT words swapped → POS fails → NOT SEPARABLE;
  - wrong words → W fails;
  - a saturated or dead U → NOT SEPARABLE.
- The exceptions are B1 and SF1: a physical outcome nobody named can print a recognised reading.
- Unregistered printed values: the `C1 sep C3` INFO line (SF2).

**2. Gate flags — each has both assignments:**

| Flag | TRUE | FALSE |
|---|---|---|
| `ok` in `consts_ok` | S312 | S314, S316, S318, S320, S322, S324, S326, S328, S332, S335, S338, S341, S345, S360, S363, S366, S369, S390 |
| `gConst` | from `ok`, S288 | from `ok`, S288 |
| `ok` in `check_word` | S434 | S436 |
| `rk[r]` | S566 | S563 |
| `gCtl` | S716 | S713 |
| `b` in `sep` / `inside` / `inner` | S592 / S606 / S619 | S596 / S610 / S623 |
| `b` in `uok` | S633 | S631 |
| `st` | ST_NOCOG S463 · ST_HUNG S466 · ST_DONE S470 · ST_TRAP S473 · ST_INC S483 | |

None is one-sided.

**3. Controls.**
- **K:** high and low, before and after. It proves the effect and its absence.
- **POS:** effect C2, absence C1. But C1 is not proven to be ADC-off (B1), and C2 is not proven to be a stream (SF1).
- **U:** effect CU, absence C3. It rests on C3 being ADC-off with no in-run proof (B1).
- **CTL:** EF-071's pattern (C2 = effect, C4 in C3 = absence). It inherits B1 and SF1.
- **W:** a deterministic self-check of the constants. Acceptable.

**4. State consumed early.** I traced every path:
- The C flag from TESTB is used by OUTC on the next instruction, before `w_samp`'s TESTB overwrites it.
- The OUT that C2 leaves stands for the clocks between C3's DIRL and its OUTC, 10,000+ clocks before the sample.
- CU follows C4 and starts with DIRL / WRPIN while DIR is low.
- `smin` and `smax` are computed (S711) before any `sep`, `inside` or CTL use. They are used only when `rst = ST_DONE`, which `nonres` also requires.
- The worker writes DONE last (S1140), and cog 0 copies the data after it reads DONE.
- Nothing is consumed before its reader.

**5. Hub phase.** Not applicable (N3).

**6. Like with like.**
- The layout checks (S358-369) subtract absolute hub addresses (`@`) from each other, and compare `long[@w_tjmp]` with the constant.
- The counts are compared only with counts.
- Nothing compares an absolute address with a listing offset.

**7. Image and executable cog RAM.**
- Executable at start: `$000` (JMP), `$001..$002` (trap), `$003..$045` (code). Every path ends in `JMP #$`.
- `$046` is the template, and it jumps to the trap.
- `$047..$059` are data, reachable only by a stray PC.
- `$05A..$1EF` jump to the trap.
- `$1F0..$1F7` are NOPs (N2).
- No hub execution. The LUT is never reached on a traced path.

**8. Pins.**
- Only P2..P5 are written. The routing targets are P5 → P4 and P3 → P2: the AAAA of `$7000_0000` is `%0111`, relative −1.
- On the pins under test, the guard clears AAAA, BBBB and FFF in the DAC words, and W_ADC has none. P0, P1, P6 and P7 are never written.
- What is driven:
  - P4 and P2: the fast DAC in C1 and C2, including the clocks with DIR low, because TT governs the output whatever DIR is (SD:3858); and a plain output in K.
  - The observers: DIR is low all run.
- Cog 0 never sets DIR or OUT on P2..P5. PINCLEAR sets DIR 0 and WRPIN 0, so the OR'd OUT that enables the ADC is the worker's alone.
- No DIR or OUT conflict.

**9. The builder's risks, ruled.**
1. **U is an addition.** Acceptable: it can only withhold EXTENDS. Its reference leg needs B1's test.
2. **The read state, not RDPIN.** Acceptable for VO-J-080 as written, which fixes the VO-J-014 observable. The served claim must say "read state". Whether to add an RQPIN read of the `%00010`/`%00011` accumulation (X = 256 gives a finished period every 256 clocks) is a scope question; see QUESTION in the hand-back.
3. **X / Y choices; a mid-scale DAC reading non-zero with the ADC off.** Acceptable: it fails toward NOT SEPARABLE. B1's constancy test turns it into an explicit OTHER, which is clearer.
4. **Floating history; the 1x window inferred from EF-024.** Acceptable, because a saturated or zero U fails toward NOT SEPARABLE. For `%00001`, the starting voltage is the noise DAC's level at the instant of switching, random each round, not mid-scale. That can cost the E3 reading but cannot make it wrong.
5. **Run 1 gates everything.** Acceptable: a rig that cannot reproduce the accepted result on the known pair is not trusted on the unknown ones (rule 4).
6. **TT `%01` reads only ENABLES or NOT SEPARABLE.** Acceptable, because the VO's discriminator is at TT `%00`. ENABLES needs SF1 (and B1 for C1).
7. **One stray sample turns the reading into OTHER.** Acceptable by design: OTHER prints the raw values and never counts toward a headline.

**10. Scope.**
- E1 is covered: `%00010` and `%00011`, both TT values, both OUT levels, five rounds, on both pairs.
- E3 is covered: P2/P3 `%00001`, a different four-pin group, plus the per-mode pair headline.
- E2 (TT `%1x`) is absent, as the screen requires.
- U and `inner` are stricter than the VO and add no question. With B1 and SF1 fixed, the rig answers VO-J-080 as written and at the scope it claims, for the pin read state.
