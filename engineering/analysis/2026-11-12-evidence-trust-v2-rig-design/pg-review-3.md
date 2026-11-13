# P-G rig review 3 (same reviewer): Visit 2 and Visit 3 after the round-2 changes

**Visit 2 (`test-evidence-trust-pg-usb-status-start.spin2`): READY.** There is no BLOCKING item. Two SHOULD FIX items (SF9, SF10) are both small, in cog 0's judging and printing, and are worth doing before the bench.
**Visit 3 (`test-evidence-trust-pg3-usb-d14.spin2`): READY.** There is no BLOCKING item and no SHOULD FIX item.

Every round-2 item is fixed: B4, B5, SF8, N14 and N15. B5 is fixed as asked, but it leaves the mirror-image case open (SF10). The record-tail renumbering passes every layout term in both programs. The B4 worst case fits every window, with less margin than the design note states (N17). The V3 jumper guard is intact, verified long by long.

- **Rigs:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/`. `V2 S<n>` and `V3 S<n>` mean lines of the round-2 sources.
- **Builder's answer:** `pg-design.md` §9.
- **Build check:** `pnut-ts -d -l` v1.55.12 on copies in `/tmp/claude-1000/pg-review-3/` (scratch), exit 0 for both.
  - V2 `.bin` 29,750 bytes, sha256 `d62d705e8c112712c4f4574ba2e5947a67ec08966bf160a142e50a84cdb4380a`.
  - V3 `.bin` 22,746 bytes, sha256 `eef10240264095d8f2fb91bcecf03d9b0f3969c7a38f2c23ede8ef67c0e5edb4`.
  - Both are byte-identical to the repo `.bin` files and match the coordinator's figures.
- **Source check:** I diffed the round-1 copies (`/tmp/claude-1000/pg-review-2/`) against the round-2 copies and read every changed hunk.

## Round-2 findings

| Item | Status | Checked |
|---|---|---|
| B4 SYNC timeout | **Fixed** | The wait bound is `sb_`: 540, replaced by 70 when `p_cad_` = 0 (baud 3932). V3 listing cog `$27`–`$2A`: `$FF00_0001`, `$F605_D81C` (= 540), `$FB9D_3201` (`TJNZ p_cad_` → cog `$2B`), `$F605_D846` (= 70); V2 at `$001C0–$001CF` likewise. The timeout target is `sy_ + sb_`, with `sy_` = the GETCT right after the SYNC WYPIN (V3 cog `$3E`). PACING lines count retries and SYNC FAILs separately from STREAM failures. Window arithmetic is below. |
| B5 G3 single-repeat DIFFERENT | **Fixed as asked; the mirror case is open** | `armval` (V2 S1884-1900) uses an arm's value only when all three repeats read and agree. DIFFERENT now needs agreeing repeats on both sides, and NO READING (VARIES) is printed when an EACH arm has no comparable field. But a field that agrees on BOTH and varies on an EACH arm is simply dropped, and SAME is printed over the rest: SF10. |
| SF8 STRT/SOPS too wide | **Fixed** | `PB_STRT`/`PB_SOPS` are gone from both programs. SOPS only sets `F_5SOPF`/`F_SOPF` and leaves BIT TIME NONE for that run. STRT sets `F_5STRF`/`F_STRF` and voids only selfK/selfJ (V2 S1114-1126; V3 analyse S782-794). The PACING counts take `rread` runs. TRANSMIT, IDLE, KNOWN WORDS, the V2 G5 gate, V3 PADKNOWN and RECEIVE no longer touch either check. BIT TIME with one SOPS miss among the repeats reads VARIES → NO READING (V2 `bt10 < 0`, V3 `< 0 or == NONE`). |
| N14 EF-020 wording | **Fixed** | Both headers, §3 and §8.1 now say EF-020 measured which way the wait releases, not the release latency. Both headers also name the unmeasured "rises while already high" premise and the checks that catch it. |
| N15 release time | **Adopted** | `GETCT srel_` after the v0 WYPIN (V3 cog `$45`, V2 `$00238`), and `TJZ srel_` / `SUB srel_,sy_` at `fe_hold` (V3 cog `$53`/`$54`). The record long `R_SREL` is V2 28 / V3 24. Field `F_SREL` (V2 24, TN 26; V3 16, TN 18) is printed min..max per speed or baud by `lsync`. See SF9 for where V2's line sits, and N18 for the figure. |

## Record tails and layout checks (the B1 class)

Every term of both `consts_ok()` is TRUE, evaluated from the listing values. CON values are from the `TYPE: CON_INT` lines; register addresses are hub offsets from the `DAT_LONG` lines.

| Term | V2 | V3 |
|---|---|---|
| `R_KIND + NHDR == R_FLATE` | 2 + 8 = 10 | 2 + 9 = 11 |
| `R_M0 + NMON == R_SREL` | 20 + 8 = 28 | 16 + 8 = 24 |
| `R_SREL + 1 == R_FLATE + NFRES` (= `R_FTRAP`) | 29 = 10 + 19 | 25 = 11 + 14 |
| `R_FTRAP + 2 == R_SLATE`, `R_SLATE + 3 == R_STRM` | 31, 34 | 27, 30 |
| `R_BUF + NSAMP == REC_N`; `R_BUF × 4 < 512` | `$62` + `$200` = `$262`; 392 | `$5E` + `$200` = `$25E`; 376 |
| `@p_hold_ − @p_kind_` | `$394` − `$378` = 28 = 7×4 | `$33C` − `$31C` = 32 = 8×4 |
| `@m0_ − @flate_` | `$3C0` − `$398` = 40 = 10×4 | `$354` − `$340` = 20 = 5×4 |
| `@c_in_ − @flate_` / `@abort_ − @flate_` | `$3BC` − `$398` = 36 = 9×4 | `$350` − `$340` = 16 = 4×4 |
| `@srel_ − @m0_`, `@strm_ − @srel_` | 32, 4 | 32, 4 |
| `@st1_ − @slate_` | `$9D4` − `$9CC` = 8 | `$9E0` − `$9D8` = 8 |
| images (`$1F0` × 4 = `$7C0`) | `$118→$8D8→$1098` | `$0CC→$88C→$104C` |
| `long[@sncfg_]` | — | `$002BC` holds `$36` |

The feeder's result block matches it: V2 `SETQ #$12` + `WRLONG flate_` (cog `$A0`, 19 longs through `srel_` `$B2`); V3 `SETQ #$0D` + `WRLONG flate_` (cog `$9D`, 14 longs through `srel_` `$AA`). The new `sy_`/`sb_` lie past `strm_` (V2 `$F3`/`$F4`, V3 `$EB`/`$EC`), inside the image and clear of the 64-long stream block. Every `#R_x*4` immediate is under 512.

## B4 window arithmetic, re-derived from the listing

**Per failed try (V3 cog `$3B`–`$51`):**
- From the GETCT `sy_` to the timeout is `sb_` clocks.
- Then come the WAITSE1 exit r (not measured; about 2), `IF_C JMP .rf` taken (4), `CMP` (2), `IF_C JMP .rs` taken (4), `ADD` (2), `SETSE1` (2), `WYPIN` (2), and the next `GETCT`.
- So the try-to-try period is about `sb_` + 16 + r: about 88 at 3932 and about 558 at 491. Two failed tries cost about 176 / 1,116 clocks. The builder's figures are 168 / 1,108 (+14 instead of about +18).

**Is 540 at 491 ≤ 4 bits?** No. 540 / 133.476 = **4.05 bits**, and 70 / 16.667 = 4.2 bits. The design and the V2 header say "4.05" and "4.2" honestly; the V3 header says "about 4 bits". That is immaterial: the bound has to exceed the latest genuine take and still fit the windows, and it does both.
- A genuine take lands at most 1 bit after the J reaches the transmitter, or 2 bits if L2 makes it miss a boundary. That is ≤ 267 clocks at 491 and ≤ 34 at 3932, plus L1 and the release, so both bounds leave ≥ 2 bits of slack.

**Worst case: the tightest windows are low-speed G5** (V3 PAD W2/W3, V2 G5 W2/W3, cadence 26, window 512 × 26 = 13,312).
- `tw0` ≈ T_GO + 1,600 + 2.
- The first `sy_` ≈ `tw0` + 16: five MOV/ALTS (10), then ADD, SETSE1, WYPIN.
- Two failed tries add about 1,116.
- On the third try the J is taken ≤ 1 bit after it arrives, v0 is written, and the first stream state starts one bit after that take. That is ≤ 2 bits (267) + L2.
- So the first state starts by about **T_GO + 3,001 + L2**.
- S5 is 48 written states, then SOP + `$A5 $5A` (24) and the automatic EOP (3) = 75 bits = 10,011 clocks. **The EOP J ends by about T_GO + 13,012 + L2.**
- The last sample's INA reflects about T_GO + 13,287 (st0 ≈ T_GO + 2, + 511 × 26, + 2 for SETBYTE, − 3 for INA age).
- **That leaves about 275 clocks (about 10 samples, 2 bits) of IDLE, or about 140 clocks (5 samples) if L2 also costs a boundary.** It fits. The 15k pull-down takes the jumpered or routed pads to %00 in tens of clocks.
- The builder's "≈ 12,850, IDLE has about 17 samples" leaves out the ~16 clocks before SYNC and the one bit between the J's take and the first stream state (N17).

**What else must fit in that run:**
- SOPS needs runs 4–19. The EOP SE0 (run 19) starts at bit 72, about T_GO + 12,612.
- **PADKNOWN** (V3) needs only STRUCT's runs 0–4 (J, K, SE0, J, the first SOP K), which are all in by about T_GO + 9,410. **PADKNOWN fits with a wide margin.**
- TRANSMIT and KNOWN WORDS read sample 0, so they do not move at all.

**Every other window:**
- **V3 SNIFF at 491** (window 15,360): SE0 ends about T_GO + 7,805, m3 is 9 bits later, and the decode is done by about T_GO + 12,600.
- **Low speed in V2:** G1 n8 (48 bits) ends by about T_GO + 9,408 and its final J is held to the window end. G2 and HWP (43 bits, about T_GO + 8,740) are shorter.
- **Full speed** (window 3,072): first state by about T_GO + 300 + 18 + 176 + 34 ≈ 528. G5 then ends by about 1,778, G1 n8 by about 1,328, HWP by about 1,245.
- **V3 SNIFF at 3932** (window 5,120): the same start, ending well inside the window.

**Every window holds the worst case.**

## V3 jumper guard, re-verified long by long

I decoded the feeder from `$000CC` through `$002BF` (cog `$000`–`$07C`).
- **Guard:** `MOV q_,sncfg_` (cog `$15`), then `TEST q_,#$C0 WZ` = `$F7CD_24C0` and `IF_NZ JMP` +73 → cog `$61` = `F_ABORT`. Then `CMP q_,#$36 WZ` = `$F20D_2436` and `IF_NZ JMP` +71 → `$61`.
- **Sniffer set-up:** `DIRL #$42`, `WRPIN q_,#$42`, `WXPIN p_sx_,#2`, then **`DIRH #$42` (`$FD64_8441`, cog `$1D`), the only DIRH of P2/P3.**
- **`F_ABORT`** (cog `$61`): `MOV abort_,#1`, then `JMP` → `fe_fin` (cog `$59`). Nothing touches P2/P3 on that path.
- **`f_off`** (cog `$74`): `DIRL #$42`, `WRPIN #0,#$42`, `DIRL #$40`, `WRPIN #0,#$40`, `OUTL #$40`, `WAITX #100`, `RET`.
- **No OUT-class op names P2/P3.** DRVC appears only on `#0`/`#1` (CONT), and FLTL/OUTL only on `#$40`.
- **The new SYNC words touch no pin.** SETSE1 `#$41` only reads pin 1's IN; GETCT, MOV, ADD, SETQ, WAITSE1 and TJZ/SUB are register-only.
- **The order is unchanged.** The sniffer is set up before P0/P1 are enabled, and every exit (abort, SYNC FAIL, HUNG stop) ends in `f_off` or COGSTOP, then cog 0's PINCLEAR.

**Pass.** V2 still has no DIRH of P2/P3.

## New findings

### SF9 — SHOULD FIX (V2): the per-speed PACING line, which carries N15's release clocks, is never printed when the HWP gate fails, and that is the case it exists for

**Where:** `speed_judge` V2 S1427-1431 returns on `not hok` before the PACING block, S1451-1480.

**Why:**
- The header (V2 S90-110) names HWP's failure as the loud catch for the unmeasured "rises while already high" premise (an early SYNC release that loses the `$80`). It also says the premise is "visible as release clocks of a constant few on the PACING lines".
- When HWP fails, that speed's PACING line (release clocks, retries, SYNC FAILs, STREAM count) is skipped, so the RIG FAIL arrives without its explanation.
- The raw `RAWD` lines still carry `F_SREL` and `F_TRIES`, so the cause can be re-derived by hand. The G3 and G5 PACING lines are correctly placed before their gates.

**Fix:** move the PACING block (S1451-1480) above the HWP verdict's `return`, or print it in both branches.

### SF10 — SHOULD FIX (V2): G3 prints SAME when an EACH arm fails to reproduce a field that BOTH reproduces

**Where:** V2 S1846-1879. If `armval(BOTH, f)` agrees but `armval(EACH-x, f)` is `AV_NC` because its three read repeats disagree, the field is listed under NOT COMPARABLE for that arm and left out. SAME is then printed over the remaining fields (§9.3's own trace: EACH-LU field 12 = 1, 0, 1 → **SAME**, "EACH-LU 14 … fields compared").

**Why:**
- When all three EACH runs read, BOTH gives a field 3 of 3, and EACH-LU gives it 2 of 3, the data do not show the two starts to be the same. If anything, they lean toward a difference. That evidence should decide the verdict, not be dropped from it.
- Round 2 fixed the case where one repeat produced a false DIFFERENT. This is the mirror case: one repeat now disappears into a SAME.
- With B4 fixed, a retry no longer moves G3's fields (the retried stream starts about 5 bits late, well inside the window, and `F_AEL` is excluded), so the transient that motivated B5 is mostly gone, and keeping the strict rule costs little.
- Severity: the NC line names the field and the count shows 14 against 15. But the verdict word itself is SAME.
- My round-2 fix text ("NOT COMPARABLE …; if every field is so, NO READING") did not cover this case, so the gap is partly mine.

**Fix:** when a field agrees on BOTH and every EACH run read, but the EACH arm's repeats disagree, print **NO READING (VARIES: EACH-x field f varies while BOTH reproduces it)** instead of SAME. Keep SAME only when every field that BOTH reproduces is reproduced and equal on both EACH arms. A field NC because a run did not read can stay "not compared". Pre-register this in the header and in §4.3, and change §9.3's trace.

### Notes

- **N17 (both; design note only): the worst-case figures are a little optimistic.** The real worst case is about T_GO + 13,012 (+ L2) and about 10 (or 5) IDLE samples, not 12,850 and 17 (see the arithmetic above). It still fits; only the stated figure should change.
- **N18 (both): the "constant few" figure is off.** §9.1 says a genuine release reads "about 6 + (0..1 bit)". By the instruction path (`MOV`, `ADD`, `SETQ`, WAITSE1, `IF_C JMP` not taken, WYPIN, then `GETCT srel_`), the floor is about 14 clocks plus L1 and the release. An early release would sit at the floor, so the telling statistic is the spread at 491 (genuine: floor + 0..134) rather than the min. Change the figure in the headers and §9.1.
- **N19 (design note): two places still describe the round-1 behaviour.** §7 risk 13 ("a stretched hold … voids PADKNOWN / the G5 gate's cell") is obsolete since SF8. §8.3's B2 traces still end in `PB_STRT` / `PB_SOPS` → unread. §9.3 updates only the stretch trace; mark the rest of §8.3 as superseded or bring it up to date.

## Not checked

- The L1, release and L2 latencies (bench only). The window margins above assume they are a few clocks, with one extra bit allowed for L2.
- A long-by-long decode of the V2 image. I located and decoded V2's `sb_` selection, SYNC block, `srel_`, `fe_hold` and result write (`$001C0–$002A3`). The sampler images are unchanged in source.

## Round 4 (fix check, Visit 2 only)

**Visit 2: READY.** SF9 and SF10 are fixed. There is no new BLOCKING or SHOULD FIX item. **Visit 3 is unchanged and stays READY.**

- **Build:** `pnut-ts -d -l` v1.55.12 on a copy in `/tmp/claude-1000/pg-review-4/`, exit 0. `.bin` 30,138 bytes, sha256 `400a8b7efc3d4c50e0beeb1f171a995a9d1a7d5a75250b7f0c3326767b98a1e0`, the same as the repo `.bin` and the coordinator's figure.
- **V3 untouched:** the repo `test-evidence-trust-pg3-usb-d14.bin` is still sha256 `eef10240264095d8f2fb91bcecf03d9b0f3969c7a38f2c23ede8ef67c0e5edb4`, and its source is byte-identical to my round-3 copy (`diff -q`, no output).
- **Diff against my round-3 copy:**
  - the header text (V2 S109-114, S270-277);
  - `speed_judge` (the PACING block moved);
  - `g3_judge` (`vr[]`, the verdict order);
  - the new `armvar`.
  - No other judging, analysis or PASM line changed.

### SF9 — fixed

`speed_judge` now runs, in order:
1. the HWP gate and `CTL HWP` line, then `hwp_line`;
2. the pad-code line;
3. **the PACING block** (V2 S1435-1465: STREAM failures, HUNG, record-B DP IN, and `lsync`'s retries / SYNC FAIL / release clocks);
4. then `if not hok` → `RIG FAIL (HWP)` → `return` (S1466-1470);
5. then the G2 controls (S1471 on).

The moved block re-initialises `n`, `v` and `x` itself, and the G2 block sets `x := 0` again, so moving it changes no value. A failed HWP now prints its release clocks.

### SF10 — fixed

- **`armvar(c, f)`** (S1929-1942) is TRUE only when all three repeats of the arm read and a value differs from repeat 1. It is FALSE as soon as any run did not read.
- **Where `vr` is set.** In the field loop (S1854-1871), when BOTH reproduces f (`armval` ≠ `AV_NC`) and an EACH arm is `AV_NC`, `armvar` decides it: a disagreement sets `vr[arm]`; an unread run only marks the field NOT COMPARABLE.
- **The verdict order** (S1879-1905):
  1. `dm` set → DIFFERENT, naming the varying fields alongside;
  2. else `vr` set → **NO READING (VARIES: EACH-x field f varies while BOTH reproduces it)**;
  3. else an EACH arm with no comparable field → NO READING;
  4. else SAME.
- **SAME is now strict.** SAME needs `dm` = `vr` = 0 and both `ncmp` > 0. An unread EACH run makes every field of that arm `AV_NC` (`armval` returns at the first unread repeat), so `ncmp` = 0 → NO READING. **So SAME can be printed only when every EACH run read and every field BOTH reproduces is reproduced and equal on both EACH arms.** That is stricter than the header's "not compared" wording, and in the safe direction.

**§10.3 trace, walked through the code.**
- EACH-LU F_HEOP (field 12) = 1, 0, 1; BOTH 1, 1, 1 → `v0` = 1.
- `armval(EACH-LU, 12)` = `AV_NC` → `nc[1]` bit 12. `armvar` = TRUE (all read, r2 ≠ r1) → `vr[0]` bit 12.
- Every other field agrees, so `dm` = 0.
- The verdict prints "NO READING (VARIES: EACH-LU field 12 varies while BOTH reproduces it)", via `lfields` → " 12". **This matches §10.3.** The HUNG and DIFFERENT-plus-varying variants also take the branches §10.3 states.

### Notes (no action needed)

- **N20 — DIFFERENT now comes first.** Before, an EACH arm with no comparable field (for example one EACH-LU run HUNG) printed NO READING ahead of everything. Now, if EACH-UL's three agreeing repeats differ from BOTH's, DIFFERENT (EACH-UL) prints instead, with EACH-LU's NOT COMPARABLE line beside it. Agreeing repeats on both sides support it, so I accept it.
- **N21 — the unread-run verdict is labelled "VARIES".** That NO READING branch reads "(VARIES: an EACH arm has no field whose three repeats read and agree)" even when the cause is an unread run. The wording dates from round 2. The NOT COMPARABLE lines and the CELL/RAWP status show the real cause, so this is cosmetic.
