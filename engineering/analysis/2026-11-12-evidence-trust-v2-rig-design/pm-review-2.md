# P-M rig review 2 (fresh reviewer, round 2)

**Verdict: READY.** There is no BLOCKING finding. Round 1's B1 is fixed, and the fix's new control M4R is sound both ways for the route. Two SHOULD FIX items remain. Each is a few lines and should go in before hand-over:
- SF6: M4R's loading cell is not shown to have exercised the ADC.
- SF7: O-FH/O-FL rest on a pad holding its charge for 1 ms, but the run proves only 62 µs.

Neither can produce a wrong headline. Both touch printed readings.

- **Rig:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pm-smart-pin-modes.spin2` (2,698 lines). `S<n>` means line n of this version.
- **Design:** `pm-design.md` §10 (round-1 changes; §10 governs where it differs from §1-§9).
- **Build check:** `pnut-ts -d -l` v1.55.12, run in scratch (`/tmp/claude-1000/.../scratchpad/pm2/`). Exit 0. `.bin` is 32,818 bytes, sha256 `c8184d65037950014aa5eff3024f1d890071e2459cecc03579473cb5596f956d`, the same as the design note.
- **Listing check:**
  - `W_5B` = `$0004_0000` (M[10] = 1, the S55:1458 `P_LOGIC_B_FB` row). `W_A1N` = `$0011_8000`. ND = 36. CL = 5. NARM = 78. LB_N = 400.
  - Image A: `wa_trap` is at cog `$0FB`. The pad at hub `$14BC..$17CB` is `$FD80_00FB`.
  - Image B starts at hub `$17CC`. `wb_trap` is at `$0D1`, and the pad at `$1C00..$1FAB` is `$FD80_00D1`.
  - Both images are now `$1F8` longs, so COGINIT (`$000..$1F7`, SD:376) loads nothing foreign.

## Round-1 findings, checked

| Id | Status | Evidence |
|---|---|---|
| B1 | **Fixed** (route a) | The three ADC arms carry an `adc` flag (S1996-1998). Their cells write `W_5B` to P5 (S560). They are classified on the P5 column (S897). They print NOT SEPARABLE unless `g_m4r` holds (S911-912). P3 stays raw. The worker writes P5's word while P5's DIR is low (S2154-2160), so `P_LOGIC_B_FB`'s "output feedback" cannot drive. The old false path, a gated-off ADC read as L on P3, can no longer reach a classification. |
| SF1 | **Fixed** | The headline is z1 of the Y=%00 arms (S1329, S1382-1420). z2..z4 go to M3a-restart (S1330, S1421-1431). Y=%01..%11 go to M3a-gap (S1324, S1432-1442). Per-arm agreement uses the quantity each verdict reads (S1333-1339). Header S156-165. |
| SF2 | **Fixed** | A Q_OT arm sets `om`/`not1` (S1371-1373). The verdict prints "MIXED / OTHER (n arm(s) fit no model: …)" with the arm labels (S1396-1404). NS arms are counted and printed (S1417-1419). |
| SF3 | **Rejection accepted; the rename is honest** | See *SF3 ruling* below. Every H/L reading prints the rider (S805-806). No "DRIVES" text remains (`grep` finds none). Legend S381, header S112-130. |
| SF4 | **Fixed differently; it introduces SF7** | O-F is split into O-FH/O-FL with a pre-charge (S2039-2040, S2512-2517, S1599-1622). That removes the order dependence. But the read now comes 1 ms after release (SF7). |
| SF5 | **Fixed** | `imcls` takes the rail reference (S1633). High side uses R-VIO and low side R-GIO (S1538-1539). Both are printed (S1552-1563). Header S100-102, S167-170. |
| N1 | **Fixed** | The scrub writes phase 0 after DIRH (S2203-2208). Old X/Y are live for 4 clocks at most (DIRH, WXPIN at +2, WYPIN 0 at +4). The shortest base period earlier arms leave on P4 is 7 (`X_ARX`, the last M4 cell), so no addition falls in that window. |
| N2 | **Fixed** | `shi` = s1 + 16 (S1264); header S155. |
| N5 | **Fixed** | S1757, header S184-185. |
| N6 | **Fixed** | Verified in the hub dump (above). `pins_ok` checks `$1F8 * 4` (S437). |
| N7 | **Fixed** | Design §6 line numbers checked against the code by `grep` of every `ok/g_*/ag :=`. All agree, including M5's S941/S944/S946/S949/S951 and `g_m4r` S828/S832/S836/S838. |
| N9 | **Fixed** | Grid rule in the header, S188-192. |
| N10 | **Fixed** | `lc` writes `~` at position 398 and stops (S1880-1885). The longest line (M4-CTL raw, 12 cells × 3 columns) is about 300 characters. |

## Findings

### SF6 — SHOULD FIX: M4R's loading cells test ADC loading only if the ADC is running in them, and the rig records that but does not check it

**Where:** cells 6/7 at S1987-1988 (P4 normal mode, `P_ADC_1X`, DIR low, **OUT = 0**). Gate S837. PASS text S841. Characterization line S844-858.

The cells are meant to prove that "the ADC input on a floating pad" does not load the pad. That proof holds only if the ADC is converting during the cell. EF-071 found that in the DAC smart modes the ADC runs only with OUT high and TT bit 0 set. Nobody has measured whether ADC-mode pins (M[12:10] = `%100`) have a similar enable. Cells 6/7 run with OUT = 0 and the smart pin off. The smart cells they license run with OUT 0 and 1, TT `%00` and `%01`, and the smart pin on.

The rig already records the evidence: the P3 column of cells 6/7 is P4's read state, which is the ADC bitstream (B1's mechanism). A count strictly between 0 and 1,024 means the ADC ran. A count of exactly 0/1,024 means it did not, and then the loading premise was never exercised. The value is printed at S855-857 but used by nothing. So "CTL M4R: PASS … F floating, P4 plain and P4 with `P_ADC_1X`" can pass without the loading premise having been tested.

**Why it is not BLOCKING:** a smart ADC cell is classified from P4's pad read directly on P5 (route proven by M4R cells 0/1/4/5), so an F there is a direct observation. A loaded pad reads H, L or X. With the SF3 rider that prints "held (drive or pull)", which is a real effect, not a false one. The premise only decides the gate.

**Fix:**
- (a) In the M4R line, report "ADC loading premise: EXERCISED" only when P3 in cells 6 and 7 is strictly between 0 and 1,024 in every repeat. Otherwise report "NOT EXERCISED (ADC idle)". Pre-register both in the header.
- (b) Add the same two cells with OUT = 1 (`F_OUT | F_PRE`, `F_OUT`), so the premise covers both OUT levels the smart cells use. 10 cells × 3 longs = 30 ≤ ND = 36. Add the matching `celok` and the S427 check.
- (c) In the ADC arms, make the held rider read "drive, pull or ADC input load".

### SF7 — SHOULD FIX: the O-FH/O-FL labels rest on a pad holding its charge for 1 ms; the run proves 62 µs

**Where:** S2512-2523 (pre-charge, DIRL, WRPIN, DIRH, then `waitx wb_set` = 200,000 clocks), and S1599-1622 (the labels).

The pre-charged pad is read 1 ms + ~38 µs after release. The only in-run retention proof is M4's Hi-Z cells and the in-cell P6 control, over about 62 µs. If the pad leaks over 1 ms, both arms drift toward the same level. The code then prints **"INDEPENDENT OF THE PRE-CHARGE, DIGITAL LOW/HIGH"**, which is a named property of the mode, caused by leakage. This is the same class of defect as round-1 SF4, moved rather than removed. It is characterization, outside every headline.

**Fix:** give the O-F arms a short settle inside the proven window. The 68-tap filter settles in 68 clocks, so 1,000 clocks plus the 64-read window comes to about 44 µs. Alternatively, print O-F raw only.

## SF3 ruling

- **The rejection is accepted, as a scope decision.**
  - VO-J-083's discriminator is "all 0, all 1, or mixed". Drive strength is not in the question, and the rig cannot answer it on a bare board with the present read loop.
  - The builder's stated reason is overstated. Pad capacitance need not stay unknown: P4's own normal-mode `P_LOW_15K` / `P_HIGH_15K` drive (S55 drive-mode rows) is an in-run known resistor that would calibrate the decay.
  - The real limit is resolution. With an assumed pad of a few pF, 15k gives a τ of roughly 50-100 ns, against a 60 ns read triple (or 10 ns for a one-pin `REP` loop). That is marginal, and it is a new arm.
  - No change is needed now. The reason should be corrected in §10 if the design is revised.
- **The renamed reading is honest.** "HELD = drive or pull, strength not measured" matches what the pre-charge method shows. Note how wide it is: a level is "held" if it ignores the pre-charge for 62 µs, so anything stronger than tens of MΩ against a few pF reads as held, including an ADC input load (SF6 c).
- **Served claims it would feed must stay this weak.** `smart_pins.yaml:492-498` uses "Output held low / held high" for `%11100` / `%11110`, which is SD wording that implies a drive.
  - A measured HELD for `%11000`-`%11011`, `%11101` or `%11111` must not be written in that same wording. It should read like: "During reset with TT=%01 the pad is held at OUT (measured on a bare pin; drive strength not measured)".
  - The served line should keep "Not documented: drive strength during reset".
  - For `%11011` at TT `%00`, an L reading may be called *consistent with* SD:4583's 15k host pull-downs, not measured as them.
  - "AS THE TT RULE" must not be upgraded in the KB to "drives as the TT table says".

## M4R checked both ways

- **Can it pass with a wrong route?** I tried every plausible wrong source for P5's IN:
  - **P4's read state instead of its pad:** cells 4/5 drive the ADC-configured pad. The read state is the ADC bitstream there (density, not 1,024/0), or 0 with the ADC idle, so S835 fails.
  - **P5's own pad** (pre-charged with P4, floating): cells 0/1/4/5 drive opposite to the pre-charge, so P5 would read the pre-charge, and S835 fails.
  - **P4's OUT bit:** the Hi-Z cells have OUT = 0, so P5 would read L, not F, and S837 fails.
  - **P4's DIR, or nothing:** fails both.
- **So the route leg is two-sided.** Effect: the drive cells, plain and ADC-configured. Absence: the Hi-Z cells read F, not a level. The gate is TRUE at S828 (from `g_m4`) and FALSE at S832/S836/S838.
- **Does the ADC float cell test pad loading?** Only conditionally (SF6).

## New defects searched (P5/P6 as observers, state between arms)

- **Within an M4 cell (S2142-2186):**
  - P5 and P6 are pre-charged and released with P4. Their OUTs are left at F_OUT and the pre-charge level, with DIR low.
  - P5's `W_5B` and P6's word are written while DIR is low, and both are cleared (DIRL, WRPIN 0) before the next cell.
  - No pin is DIR-high except P4 in drive cells and the USB pair's TT `%01` output.
  - P6 never observes a pin that drives P6.
  - **No conflict.**
- **Across arms:**
  - Every run is a fresh cog. COGSTOP drops its DIR/OUT. PINCLEAR runs before and after.
  - M5 uses only P3/P4. M6 reconfigures P5 (TRN, or DRVL data) and P6 (DRVL clock) itself. M3a/M3b/M9 write every P5/P6 word they read.
  - The only charge M4 leaves is on floating P5/P6 pads. The next readers of those pads either drive them (RX, M3b C-D) or read only P4 (M5, TX).
  - **Nothing consumes M4's leftovers.**
- **M5 scrub:** see N1 above. Common to N, A and K, and now independent of the act K tests.
- **USB pair:** P6 stays `W_O6` on DP, with no in-cell control, as in round 1. Unchanged and acceptable.
- **`pins_ok`:** now covers P5's `W_5B` and P4's `W_A1N` (S423), all three words of every M4C/M4R cell (`celok`, S443-451), the M4R P5/P6 words (S427), the `$1F8` image spans (S437), and `3 * N_M4C <= ND` (S441). The cells built at run time use only `W_O6` on P6, `W_5B` on P5, or the arm words already checked.

### Notes

- **N11 — design §3, §4 and §5 still describe round-1 facts.** Examples: "P6 observer of P5's pad" (§3), "76 arms × 3 = 228" and the `$0F0`/`$0CB`/`$1EF` layout (§4), "41 µs" and P5 as the in-cell control (§5 M4). §10 says it governs, but the run sheet is built from these sections. Strike or update the stale lines.
- **N12 — the program header PINS paragraph has one over-long line** (S64), cosmetic.
- **N13 — risk (a) in §10 is right,** and SF6 is its concrete form. Risk (b), feedback with DIR low not driving, is covered in-run by M4R's Hi-Z cells. Risk (c), P6 as the control pin, is acceptable: the same window and a plain pad, not paired with P4 or P5.

## Scope and time

- **Scope:** unchanged from round 1, except that VO-J-083 M4-out is now answered for all six modes:
  - for the ADC modes, through the P5 pad route, conditional on M4R;
  - with every H/L reading worded as HELD;
  - VO-J-082, VO-J-084 and VO-J-085 as before.
- **Run time:** 234 runs.
  - M4 cells are about 12.3k clocks each. 68 cells × 3 is about 13 ms in total.
  - M9 is still about 4.8 s, and the total is about 5 s.
  - The hang limit of 400 ms remains adequate. The worst run is M9 at about 170 ms.

## Round 3 (fix check)

**Verdict: READY.** SF6 and SF7 are fixed in the code. Nothing else in the judging changed. Nothing is left open; three notes follow.

- **Build check:** `pnut-ts -d -l` v1.55.12, run in scratch (`/tmp/claude-1000/.../scratchpad/pm3/`). Exit 0. `.bin` is 33,434 bytes, sha256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458`, the same as design §11.
- **Listing check:** `N_M4R` = 10. `SETTLE_F` = 1,000 (`wb_setf` at cog `$0DF`).
- **Image A** (unchanged): `wa_trap` is at `$0FB`, with the pad from `$134`.
- **Image B:** `wb_trap` is at `$0D4`. The pad (`$111..$1F7`, hub `$1C3C..$1FD7`) is `$FD80_00D4` throughout, and ends on the `$1F7` boundary.

**Diff against my round-2 copy** (`diff` of the two scratch sources). The only changes are:
- header text: S64-66 rewrap, S80-90 M4R, S122-123 rider, S180-182 O-F;
- `N_M4R` 10 and `SETTLE_F`;
- `pins_ok` adds `3 * N_M4R <= ND`;
- `lname4(pat, adc)` with the widened rider;
- the new `m4load(k)`;
- the M4R gate reduced to the route (S894-898);
- the M4R PASS/FAIL text, with two `m4load` calls replacing the old characterization line;
- `lname4(q1, ap(a, 4))` at S966;
- M4R cells 8/9;
- the M3b settle select (S2571-2575) and `wb_setf`.

There is no other change to any judge, gate or worker path.

### SF6 — fixed

- **Gate (S888-899):**
  - The plain drive cells (0, 1) and the `P_ADC_1X` drive cells (4, 5) must read 1,024 / 0 on P5.
  - The plain Hi-Z pair (cells 2/3) must read F on P5 and P6.
  - TRUE at S888 (from `g_m4`), FALSE at S892, S896 and S898.
  - This is still two-sided for the route. P4's read state fails cells 4/5. P5's own pad fails the drive cells. P4's OUT bit fails the Hi-Z pair.
- **Loading lines (`m4load`):**
  - Pair 3 + k is cells 6 + 2k and 7 + 2k, so OUT = 0 uses cells 6/7 and OUT = 1 uses cells 8/9 (S2034-2037).
  - EXERCISED requires P3 to be neither 0 nor 1,024 in both cells of every repeat.
  - Then P5 F → NO LOAD SEEN, and any other P5 class → LOAD SEEN (class).
  - Also: a P6 control that is not F → NOT SEPARABLE; repeats that disagree → NO READING; route not proven → RIG FAIL.
- **Data and checks:** 10 cells × 3 longs = 30 ≤ ND = 36, which `pins_ok` checks. `celok` and the P5/P6 word check run to `N_M4R`, so they cover cells 8/9.
- **Rider:** the ADC arms print "[held = drive, pull or ADC input load, strength not measured]" (S815-818, S966).

**Ruling: loading no longer gates the ADC arms. Accepted.**
- A HELD on P5 caused by an ADC input load is **not** reported distinguishably from a real hold within the arm line. The rider names all three causes and claims none of them, which is honest.
- The distinguishing evidence is in the run: the two `m4load` lines, NO LOAD SEEN or LOAD SEEN per OUT level, printed just above the mode arms. §11's served-text constraint requires the writer to state whether the loading premise was EXERCISED.
- Gating would discard a direct pad observation over a premise it does not need. A smart cell's F on P5 is observed, not inferred, and a non-F there is a real effect on the pad.
- What the combination cannot give is proof that a smart-mode ADC in reset loads exactly as a normal-mode ADC does. NO LOAD SEEN therefore narrows a smart-cell HELD toward "drive or pull" by inference only, and the KB text must say "inferred".

### SF7 — fixed

- **Code:** the O-F arms (action ≥ 3) now take `SETTLE_F` = 1,000 clocks (S2571-2575). The other arms keep the 1 ms ADC settle.
- **Count, O-F path (S2566-2594), from the DIRL that releases P4 to the last read (the final RDPIN):**
  - DIRL: 2 clocks.
  - Eight 2-clock instructions: 16.
  - `WAITX kk2`: 1,002.
  - Seven MOVs: 14.
  - The first RQPIN: 2.
  - 63 loop passes at 122 clocks each (eight 2-clock instructions, `WAITX #100` = 102, DJNZ taken = 4), plus a last pass at 120.
  - RDPIN: 2.
  - **Total: about 8,844 clocks, 44.2 µs at 200 MHz.** The design's "about 8,800 clocks" agrees.
- **Count, M4 window (S2202-2219 and `wa_c2` at S2238-2248), from P4's DIRL to the last TESTP in the second `wa_c2`:**
  - Releases and configuration: about 40 clocks.
  - Two calls of `wa_c2`, each 512 × 12 = 6,144 clocks plus about 16 of overhead.
  - **Total: about 12,350 clocks, 61.7 µs.**
- **Margin:** about 3,500 clocks (17.5 µs, 28 %). The count supports it:
  - neither span contains a hub access or any other variable-latency instruction, so the counts are exact to a few clocks;
  - the proof and the use are on the same pin (P4) with the same logic input (M = 0; `W_SCF` sets no M bits);
  - a pad that decayed inside 62 µs would fail CTL M4's Hi-Z cells, loudly, in the same run.

### Notes

- **N14 — offer the combination in the line.** Each ADC-arm line could append the matching M4R loading result (per OUT) so the writer does not have to join two lines. Each smart cell's own P3 column (converting or idle) is also printed raw, as evidence for that cell. Optional.
- **N15 — EXERCISED is "the ADC's bits are toggling".** That rests on EF-071's read-state mechanism. A pad that drifts through the logic threshold could also give an intermediate P3 count, but in that case P5 would not read F, and the line says LOAD SEEN, which is true either way. No wrong reading follows.
- **N16 — header S66 is still an over-long line after the rewrap.** Cosmetic.
