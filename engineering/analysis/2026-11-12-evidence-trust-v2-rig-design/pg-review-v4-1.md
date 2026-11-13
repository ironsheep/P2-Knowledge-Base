# P-G Visit-4 rig review 1 (fresh reviewer, §V4 amendment)

**Routed-monitor program (`test-evidence-trust-pg-usb-status-start.spin2`): NOT READY.** It has four BLOCKING items (B1–B4):
- B1: an untested CT1 premise that every SOPF run, and the DOES NOT RISE world, rest on;
- B2: FIRST J's NOT OUTPUT cannot be reached;
- B3: the record-B DP IN level is printed with no reading again (the Q3 class);
- B4: two negative DP IN readings print before the rise-seen control is applied.

Each fix is small. B1 changes one immediate, so the instruction count and layout stay the same. B2–B4 are cog-0 judging only.

**Jumpered-pad program (`test-evidence-trust-pg3-usb-d14.spin2`): READY.** It has no blocking item. N1, N2 and N6 also touch it. N6's comment edits leave its hash unchanged.

The BIT TIME class rule, the RATE cells, OWN RECEIVER, SNIFFER DECODE, PLACE and the layout checks are all sound in both programs. So is the §5A every-word cross-check.

`S2:n` is line n of the routed-monitor source, and `S3:n` is line n of the jumpered-pad source, both as of this review. `PD` is `pg-design.md`.

## 0. Build and listing checks

| Check | Routed-monitor (S2) | Jumpered-pad (S3) |
|---|---|---|
| Build | `pnut-ts -d -l` v1.55.12 (build date 11/12/2026), exit 0, in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pg-rv4/` | same |
| Size, SHA-256 | **29,650 bytes, `683bdc88b6fc67a93088df86b3b531211b30f6d607f8496278d5d0078155952a`**, equal to PD §V4 and to the `.bin` beside the source | **25,714 bytes, `2913bbae9dd91c7d44bd59865cf8a52ab06f337f807d7220b0d361918ba0a686`**, equal to PD §V4 and to the `.bin` beside the source |
| DEBUG | 2 records of 255; 8 of 10,746 bytes of data | 2 records; 8 bytes |
| Runs | NCELL 11 × NREP 3 = 33 | CONT 3 + 14 cells × 3 = 45 |
| Visit-2/3 rebuild (control) | `435ce3c1` built here: 30,138 bytes | `435ce3c1` built here: 22,746 bytes |

**S3 images unchanged.** The feeder image starts at `.bin` offset 9,430 in the Visit-3 build and at 9,486 in the new one. Both offsets were found with `grep -obUaP` on the first 12 image bytes; each is listing offset (`$0CC` / `$104`) + 9,226. Running `cmp -i 9430:9486 -n 3968` over the two `.bin`s gives no difference. The feeder and sampler images are byte-identical, as PD V4.1 says.

**S2 `consts_ok()` (S2:539-561), evaluated from the listing.** Every term holds on the board:
- `R_BUF+NSAMP` = `$64+$200` = `$264` = REC_N.
- `R_FLATE+NFRES` = 12+19 = 31 = R_FTRAP.
- `R_KIND+NHDR` = 2+10 = 12.
- `R_M0+NMON` = 30 = R_SREL.
- `R_SREL+1` = 31.
- `R_FTRAP+2` = 33 = R_SLATE.
- `R_SLATE+3` = 36 = R_STRM.
- `@p_sb_−@p_kind_` = `$394−$370` = 36 = 9×4.
- `@m0_−@flate_` = `$3C0−$398` = 40 = 10×4.
- `@b_in_−@flate_` = `$3B4−$398` = 28.
- `@brise_−@flate_` = `$3BC−$398` = 36.
- `@srel_−@m0_` = 32.
- `@strm_−@srel_` = 4.
- `@st1_−@slate_` = `$9C0−$9B8` = 8.
- `R_BUF×4` = 400 < 512.
- 26 = 8+18.
- Image lengths: `$8C4−$104` = `$1084−$8C4` = `$7C0`.
- Both image starts are long-aligned.

Every term compares hub `@` against hub `@` or a constant, never a listing offset. The result-block order in the listing (flate_ … a_st_, a_in_, b_st_, b_in_, arise_, brise_, m0_ … srel_ at `$398`…`$3E0`) matches R_FLATE…R_SREL one for one.

**S3 `consts_ok()` (S3:460-480).** All terms hold with the same image (`@p_hold_−@p_kind_` = 32, `@m0_−@flate_` = 20, `@abort_−@flate_` = 16, and so on).

**Operators.** Greps of both sources were run for `* / //` on a line with `& | ^`, and for ` + `/` - ` on a line with `& | ^`. Every hit is a bracketed index or a fully parenthesised form (S2:1668, 1689, 2042, 2054; S3:1752, 1764). S3:469 `XW0 == $C000 | BAUD_FS` is correct because `|` binds tighter than `==`.

**Pins.** Only P0–P3 are touched. P0/P1 drive. P2/P3 are read only. In S2 they are WRPIN `$6000_0000` with DIR low. In S3 they are plain inputs, or the guarded TT %00 sniffer, and that image is unchanged.

**Run time.**
- S2: 33 runs at about 20 ms each (the Visit-2 rate, 183 runs in 3.6 s), about 0.7 s, plus judging.
- S3: 45 runs, about 0.8 s.
- Both are well inside the "under 3 s" (S2:299) and "under 5 s" (S3:240) headers.
- The feeder reaches SYNC about 29,000 clocks after start, well before T_GO (100,000).
- No verdict line exceeds about 450 of the 760-character buffer.

## 1. BIT TIME class rule: hand traces through `btcell` (S2:1787-1819; S3:1311-1343 identical)

- **167, 167, 165 at 3932** (xp = 655360/3932 = 166):
  - r1: |1|×100 = 100 ≤ 498, BF, so v = BF;
  - r2: BF;
  - r3: 100 ≤ 498, BF;
  - n = 3, giving `[167 s134 BF, 167 s134 BF, 165 s132 BF] 165..167/166 BAUD FIELD`.
- **167, 1334, 167**:
  - r1: BF;
  - r2: 116,800 > 498, MV ≠ BF, so v = CR_VARIES;
  - r3: BF ≠ −2, so v stays −2;
  - result: **NO READING (VARIES)**, printed after the per-repeat list.
- **1334, 1334, 1343 at 3932**:
  - all MV;
  - ratios 1,334,000/166 = 8,036 and 1,343,000/166 = 8,090;
  - (8,090−8,036)×100 = 5,400 ≤ 8,036×3 = 24,108;
  - result: **`1334..1343/166 MOVED ratio x1000 8036..8090`**.
- **Visit-2/3 values replayed** (`pg-second-read.md` A4):
  - W2 V2 1343/1332/1332: 900 and 200 ≤ 4,002, so BF;
  - all eight word-observer cells read BAUD FIELD.
- **Tolerance.** At 3932, BF holds for half-sample spans 130..136, with the true value at 133.3. That is ±1.5 samples, against the observed ±0.5.
- **§5A.** Both programs read all four words (S2:1666-1676, S3:1193-1209) and both rate cells (S2:1679-1693, S3:1211-1235). So every BIT TIME line can be cross-checked.

**RATE.** The cell xp is the other baud's value (S2:1681 via `cspeed`; S3:1509 via `rbaud`). The own-cadence class comes from the word's own baud (S2:1689; S3:1517).
- In the baud-field world:
  - W1 at the 491 cadence: if `sopspan` ever matched, bt10 ≈ 167, which is MV against 1334. It cannot print "AT THE OTHER BAUD'S BIT TIME".
  - W2 at the 3932 cadence: runs J, K only (nr 2), so STRUCT 0.
- In the D14 world, both rate cells fit their windows and read BF against the other bit time.

**The S3 W2R 70-clock SYNC bound (S3:1856-1858).** The try loop S3:1875-1897 has a period of about 88 clocks. Its three tries cover [0,70), [88,133.5)∪[0,24.5) and [42.5,112.5), which is every phase of a 133.5-clock bit. This holds both where try 1's J is taken after its timeout (try 2's take is then 115–133 clocks after its write, and try 3's is 27–46) and where it is still queued (it releases try 2). It matters only in the world whose expected reading is NO READING anyway. **Not a defect.**

## 2. New readings: reachability and gate order

| Reading | Reachable outcomes | Gate before verdict | Finding |
|---|---|---|---|
| A (S2:1346-1378) | STAYS LOW, HIGH, RISES, OTHER, NO READING: all reachable | MON only | STAYS LOW does not wait for the rise-seen control: **B4** |
| B (S2:1379-1412) | RISES, DOES NOT RISE, OTHER, NR, RIG FAIL | control, A = STAYS LOW | DOES NOT RISE rests on B1's premise; record-B level unjudged: **B1, B3** |
| B TIMING (S2:1413-1458) | WITHIN 4 BITS (≤ 68 / ≤ 547 clocks, checked), LATER, OTHER, NR | B = RISES | sound; floor about 12 clocks + ≤ 1 bit |
| FIRST J (S2:1459-1495) | OUTPUT, OTHER, NR; **NOT OUTPUT unreachable** | MON | **B2** |
| DP IN RULE (S2:1496-1510) | all five | control first | text over-reaches: **N4** |
| SOPF (S2:1512-1576) | WITHIN / LATER / DOES NOT RISE; OUTPUT / NOT OUTPUT / OTHER; DECODED / NOT / N.A. / NR | PRE0, SOPW, JC (rread); hok for receiver | DOES NOT RISE does not wait for the control (**B4**); confound text (**N3**); `first` field (**N5**); B-window wait (**B1**) |
| OWN RECEIVER (S2:1727-1773; S3:1401-1451) | FOLLOWS, FIXED, NOT SEPARABLE, OTHER, NR: traced as PD V4.6 | G5 CTL / PADKNOWN | sound |
| RATE | as §1 | G5 CTL / PADKNOWN | edge labels: **N2** |
| SNIFFER DECODE (S3:1453-1494) | ONLY WITH, EITHER, OTHER, NR; matched index `1 − wd14`, other `wd14` (cells ordered s1, s0), checked | SNIFFOK | sound |
| PLACE (S3:914-921) | premise | — | Hand-checked on Visit-3 rows. **SNIFF W1 s14=1 r1**: SE0 75..95, spb10 16, so m1 71 (driver `$0A`, %010), m2 85 (`$04`, %100), m3 109 (`$09`, %001), pass. **SNIFF W1 s14=0 r1**: 76..96, so 72 (`$0A`), 86 (`$04`), 110 (`$09`), pass. These are in addition to PD's W0 and W2 traces. |

## BLOCKING

### B1. Record B waits on a CT1 target that has already passed; every SOPF run and the DOES NOT RISE world depend on it (S2)

**Evidence.**
- S2:2149-2152 set the B window's WAITSE1 timeout at `t_ = tb_ + WIN_CLK`.
- S2:2155-2156 then run `addct1 t_, #0` / `waitct1` against **the same `t_`**.
- When no rise comes, WAITSE1 returns as CT passes `t_`. The two `IF_NC` instructions follow, so ADDCT1 runs about 4–6 clocks after its target has passed.

This happens:
- in **every SOPF run**, where nothing is written (the `IF_NZ WYPIN` at S2:2147 is not taken) and no rise is expected;
- in every HWP/G5 run of the "NOT RAISED BY A FIRST J" world.

The rig then depends on the CT-passed-CT1 flag being set for a target already behind CT:
- The PASM2 manual says so (`pasm2-manual-text.txt:3307`, "MSB of (CT - CTx is 0)").
- SD:2217/2228 say only "when passed".
- No ledger entry measures it. A grep of `P2-EMPIRICAL-FINDINGS.md` finds only future targets (EF-154: `ADDCT1` to D = 16..23 clocks after its `GETCT`).
- No Visit-2/3 cell reached a passed target. The longest stream ended at about 11,750 clocks, before every hold target of 3,472 / 13,712.
- PD V4.4's row `$030/$031` says "`fe_hold` has relied on the same since round 0". That is a statement that the code depends on it. It is not a measurement.

**If the premise fails:**
- All 6 SOPF runs hang until the 20 ms limit and print HUNG.
- `abread` drops them, so A reads NO READING, and B, B TIMING, DP IN RULE and both SOPF verdicts read NO READING.
- In the DOES NOT RISE world every HWP/G5 run is HUNG, so that alternative cannot be reached (§1.5.2 rule 3).

This is the class of the PLANNING GAP "three rigs built a control on the same untested reading of a documented flag". There, reviewers checked the rig against the document rather than against silicon.

**Fix (no change to the instruction count).**
- At S2:2155, change `addct1 t_, #0` to `addct1 t_, #64`. Record B is then taken at `tb_ + 4,064`, and ADDCT1 always runs at least about 56 clocks before its target. The timeout target stays at 4,000.
- Update S2:96-100 ("RECORD B … at 4,000 clocks after the write" → 4,064) and PD V4.4.
- Strike the "relied on since round 0" sentence.
- `consts_ok()` and the cog layout are unaffected.

**Hand trace.**
- Timeout at CT = t_+1.
- IF_NC ×2 brings CT to t_+5.
- ADDCT1 sets the target to t_+64, 59 clocks ahead.
- WAITCT1 releases at t_+64, then RQPIN/INA.
- With a rise at tb_+20, the target is still at t_+64, so the timing is the same.

### B2. FIRST J's NOT OUTPUT cannot be reached (S2)

**Evidence.**
- `cread(…, MD_FJ)` reads only `rread` runs (S2:1177-1180), so it needs `prm == 0`.
- An HWP run sets PB_PRE0 whenever sample 0 is not a J code (S2:974-975).
- Sample 0 is taken at T_GO, before the SYNC write at T_GO + LEAD. In the world where the first J is not on the pads, sample 0 therefore reads %00 as well.
- Both HWP cells are then unread, so `cnt[0]` is set and the line prints NO READING (S2:1487-1488).
- NOT OUTPUT (S2:1491) needs all six cells.

The pre-registered alternative (S2:230, PD V4.3) therefore cannot be printed. This breaks §1.5.2 rule 3 ("every one reachable") and rule 1 (the reading can only confirm).

**Fix.**
- Give MD_FJ its own run filter: read a run when `F_STAT` is `ST_OK` or `ST_SYNC`, ignoring `F_PRM`. `F_JC`, `F_AIN` and `F_BIN` are stored before the premise and status returns (S2:951-966).
- This excludes HUNG, NOCOG and TRAP (no result block), LATE-S (no trace), and ORDER and CAD (sample 0 is not assured to be pre-SYNC).
- HWP's PRE0/JC premises serve the packet decode, not the pads.

**Hand trace.**
- B pads %00, sample 0 %00, A pads %00 in 18 runs: every cell gives v = 0, `b == 0`, so cnt[2] = 6 and the line prints NOT OUTPUT.
- The Visit-2 values (A %00, B = sample 0 = J) still give OUTPUT.

### B3. The record-B DP IN level is printed again for six cells with no reading (S2)

**Evidence.**
- S2:1324-1325 print `B dp <0|1>` for every cell.
- For the six J cells (HWP, G5), B's per-run value is `F_BRISE ≠ 0` only (S2:1214-1215). `F_BIN` bit 1 is read only for the SOPF cells' A (S2:1212).
- This is the quantity `pg-second-read.md` B3 Q3 ruled unusable because it was printed and not judged ("DP IN high 4,000 clocks after the first J, 177/177"). Stephen's condition for this re-run excludes it.
- PD V4.2 lists `B dp` as data of readings that do not in fact use it.

**Fix.** Make B judge both observations. In MD_BR, a run's value is:
- **1** when `F_BRISE ≠ 0` and `F_BIN` bit 1 = 1. The DP IN rose and is still high at record B. Nothing acknowledges P1 in between: the sampler has not started, and RQPIN on P0 does not acknowledge (SD:3721).
- **0** when `F_BRISE = 0` and bit 1 = 0.
- **2** otherwise: the event and the level disagree.

B then reads:
- RISES when all six cells are 1;
- DOES NOT RISE when all six are 0;
- otherwise OTHER, with the raw values already on the CELL AB lines.

This also turns PD V4.10 risk 3's own signature ("B NONE with record B high") into a judged outcome rather than a DOES NOT RISE. Add the trace and the header text (S2:222-226).

**Hand trace.**
- Visit-2-like runs (rise 18..25, B dp 1) give 1, so the line prints RISES.
- A cell whose 3 repeats are rise none, B dp 1 gives 2 in that cell, so the line prints OTHER.

(The alternative, not printing `B dp` for the J cells, removes the violation but leaves risk 3 unjudged.)

### B4. A's STAYS LOW and SOPF's DOES NOT RISE print without the rise-seen positive control (S2)

**Evidence.**
- `CTL DP IN RISE SEEN` is computed at S2:1337-1345, before A.
- A's verdict (S2:1363-1377) never consults it. STAYS LOW ("no rise in the next 4,000") is a negative that holds only if the rig can see a rise.
- SOPF's "DOES NOT RISE (24 bits)" (S2:1554-1555) has the same dependence. `sopf_judge` cannot even see the control, because `ok` is a local of `ab_judge`.
- The DP IN RULE is gated (S2:1498) and B is gated (S2:1397), but these two verdict lines are not.
- This breaks §1.5.2 rule 4 ("A rig that cannot see the effect prints RIG FAIL, never a verdict") and is the P-N class in the PLANNING GAP list ("a model verdict before its control was judged").

**Fix.**
- Keep the control in a VAR (for example `riseok`).
- In A: when `not riseok` and the class would be STAYS LOW, print `RIG FAIL (CTL DP IN RISE SEEN)` and set `la0 := 0`. HIGH AT RECORD A is an INA level read and RISES is itself a rise seen, so both may stand.
- In SOPF: when `not riseok` and the cell value is RC_NONE, print `RIG FAIL (CTL DP IN RISE SEEN)` in place of DOES NOT RISE. The own-receiver part then reads NO READING.

**Hand trace.**
- No release anywhere (control FAIL), every AIN %0001, ARISE 0. A prints RIG FAIL, not STAYS LOW. B and the rule already print RIG FAIL.
- SOPF SYNC FAIL ×3 with control FAIL prints `DP IN after the SOP RIG FAIL`.
- With the control PASS, both lines are unchanged from PD V4.6.

## NON-BLOCKING

**N1. `fe_hold` also waits on passed targets (S2:2202-2205; S3:1901-1904).**
- This happens when the stream outlasts T_GO + hold:
  - G5R W2 / RATE W2 in the expected world (a 133.5-clock stream of about 7,100 clocks against a hold of 3,472);
  - the own-cadence W1 in the D14 world.
- Every such cell's expected reading is NO READING, so a hang there changes no verdict. It would, however, show as HUNG.
- Either guard the hold wait as the SYNC wait is guarded (S2:2162-2167: skip WAITCT1 when fewer than MIN_AHEAD clocks are left), or state the premise in both headers.
- The guard adds instructions, so the S3 image would no longer match Visit 3. Re-evaluate `consts_ok()`; its terms are all relative.

**N2. `lrate` labels two non-world combinations (S2:1840-1854; S3:1283-1297).**
- Rate cell BF with the own-cadence cell **MOVED** prints "D14 SETS THE RATE". That is two different bit times for one word, which is a rig fault, so it should print CONFLICT.
- Rate cell **MOVED** with the own-cadence cell not BF prints "NO READING" although a bit time was measured. A ×4 world gives a rate cell at about ratio 500. That should print OTHER (raw on the cell line), per §1.5.2 rule 3.
- Update both headers (S2:264-280, S3:193-208).

**N3. SOPF changes two things at once (S2:238-244, S2:1548-1550).**
- Relative to HWP, there is no J before the SOP, and the line is at host IDLE rather than at a driven J. EF-102's inference was that packets must start from a driven J.
- An OUTPUT/DECODED result answers served :45 directly, because HM:1501's recipe worked as the first write after DIRH. A non-OUTPUT, NOT DECODED or DOES NOT RISE result does not say which difference caused it.
- PD V4.10 risk 1 says this, but the program does not. Add it to the SOPF header and the verdict line: "reports what a SOP written first after DIRH from host IDLE does; a non-result does not separate the missing J from the IDLE line".

**N4. The DP IN RULE text reaches past the measurement (S2:1503, also S2:233-234).**
- "a wait for IN before the first write (SD:4595) would not end" should read "did not end within the 24,000 clocks after DIRH tested (28,000 in SOPF)" (§1.5.5).

**N5. The SOPF cell field `first` (`F_SKC`, S2:996-997, printed at S2:1538-1539) is used by no reading.**
- Either drop it, since RAWP keeps the runs, or print it only beside a pads OTHER as that result's raw value.

**N6. Source comments and strings carry history or ids, and some comments are stale (S3).**
- S3:1878 "(release time, N15)": a review-item id in a code comment.
- S3:6 "(Visit 3)" and S3:90 "as in the Visit-2 program": visit names.
- S3:235 "(cut, G4)": a screen id.
- S3:416, the banner, prints **"P-G Visit 3"** into the Visit-4 log.
- S3:316-321: the record-index comments are one low. The listing gives R_FTRAP = `$19` (25), not 24, and likewise through R_STRM = 30.
- The comment edits leave the hash unchanged. The banner needs a rebuild and a new hash. The log still identifies the build by its loader size line, so this is not blocking.
- S2 is clean on the same grep.

**N7. Verdict strings cite "served :45" (S2:1380, S2:1550).**
- That is a line number in `smart-pin-11011-usb-host-device.yaml`, and it will drift. Name the file, or drop the reference from the printed text.

**N8. `CTL DP IN RISE SEEN` also counts HWP/G5 SYNC releases (S2:1339-1342).**
- Those releases rest on the unmeasured premise S2:122-128: SETSE1 while IN is high registers no rise.
- If that premise failed, a spurious release would pass the control.
- B is unaffected, because its own SETSE1 is configured with IN low under the A = STAYS LOW gate.
- Optionally note it in the header next to the control, or count only SOPF releases and B rises toward it.

## Not checked

- On silicon: the CT1 passed-target behaviour (B1), the SETSE1-while-high premise, and the release latencies.
- PLACE on all 24 Visit-3 SNIFF runs. I hand-checked 2, and PD hand-checked 2 more.
- The feeder's instruction encodings beyond the listing's label addresses. I did not disassemble the hex.
- The run sheets. `RUN-SHEET-VISIT-4.md` does not exist yet (PD V4.10 risk 12).

---

## Round 2 (delta review of the PD V4.11 changes)

**Routed-monitor program: NOT READY.** It has one BLOCKING item, R2-B1.
- The B1–B4 and N1–N8 fixes are correct as written, except one interaction.
- N8 narrowed the rise-seen control. Every DP IN rule outcome other than STAYS LOW is now gated behind that control. As a result, the world where the DP IN is a level (A = HIGH AT RECORD A) can never pass the control, and the pre-registered **HIGH FROM DIRH** cannot be printed.
- The fix is two small changes in `ab_judge`.

**Jumpered-pad program: READY.** The N1 guard, N2 and N6 are correct. The feeder change is exactly the guard, decoded long by long below. The sampler image is unchanged.

Line numbers below are those of the round-2 sources. In-place files equal my scratch copies.

### R2.0 Builds, hashes and layout

| | Routed-monitor | Jumpered-pad |
|---|---|---|
| Build (`pnut-ts -d -l` v1.55.12, exit 0, scratch `…/pg-rv4/r2/`) | **30,806 bytes, `1cc0ce22af3d19b53bd59206f8c1468c58744be9204a165ca25321016f686bbb`** | **25,770 bytes, `5ee09868337ccb702b47a31105113e5715e3923a546a74955afbaaa8e0be16c3`** |
| In-place `.bin` | the same hash | the same hash |
| DEBUG | 2 records, 8 bytes | 2 records, 8 bytes |
| `consts_ok()` from the listing | `@p_sb_−@p_kind_` `$3A4−$380` = 36; `@m0_−@flate_` `$3D0−$3A8` = 40; `@b_in_` `$3C4` (28); `@brise_` `$3CC` (36); `@srel_−@m0_` `$3F0−$3D0` = 32; `@strm_−@srel_` = 4; `@st1_−@slate_` `$9C0−$9B8` = 8; images `$104`→`$8C4`→`$1084`, `$7C0` each; record constants unchanged (only `F_SKC` was removed, so TN stays 22). **All hold.** | `@p_hold_−@p_kind_` `$384−$364` = 32; `@m0_−@flate_` `$39C−$388` = 20; `@abort_` `$398` (16); `@srel_−@m0_` `$3BC−$39C` = 32; `@strm_` +4; `@st1_−@slate_` `$A18−$A10` = 8; images `$7C0` each; `long[@sncfg_]` hub `$304` = `$0000_0036` (dump line `00300-`). **All hold.** |
| Sampler image | — | `cmp -i 11414:11470 -n 1984` against the Visit-3 build: identical |
| Operators | the grep finds only parenthesised forms (S2:1731, 1752, 2107, 2119) | S3:1765, 1777 only |

### R2.1 New feeder longs, decoded from the listing hex

Hub address = `$104` + cog × 4. Fields: D = bits 17:9, S = bits 8:0. Register addresses are from the listing's DAT_LONG table.

**Routed-monitor:**

| Cog | Long | Decode | Check |
|---|---|---|---|
| `$030` | `$FA65_2E40` | ADDCT1 (1010011), I = 1, D `$097` = `t_`, S `#$40` | `addct1 t_,#64` |
| `$05B` | `$F605_5601` | MOV `sfail_` (`$0AB`), #1 | the long before `fe_hold` |
| `$05C` | `$FB95_7601` | TJZ (1011100 10I), D `$0BB` = `srel_`, S `#1` (relative), target `$05E` = `.ns` | |
| `$05D` | `$F181_76FC` | SUB `srel_`, `sy_` (`$0FC`) | |
| `$05E` | `$F601_2EA3` | MOV `t_`, `p_tgo_` (`$0A3`) | |
| `$05F` | `$F101_2EA5` | ADD `t_`, `p_hold_` (`$0A5`) | |
| `$060` | `$FD61_301A` | GETCT `n_` (`$098`) | |
| `$061` | `$F601_3297` | MOV `d_` (`$099`), `t_` | |
| `$062` | `$F181_3298` | SUB `d_`, `n_` | |
| `$063` | `$F255_3220` | CMPS (0010001), C = 1 (WC), I = 1, `d_`, `#32` | |
| `$064` | `$3A65_2E00` | cond `%0011` IF_NC, ADDCT1 `t_`, #0 | |
| `$065` | `$3D60_2224` | IF_NC WAITCT1 | |
| `$066` | `$FDB0_0064` | CALL relative +`$64` bytes = 25 longs from `$067`, so `$080` = `f_off` | `fe_fin` |
| `$067` | `$F601_2C94` | MOV `a_` (`$096`), `rp_` (`$094`) | |

**Jumpered-pad:**

| Cog | Long | Decode |
|---|---|---|
| `$053` | `$FB95_5C01` | TJZ `srel_` (`$0AE`), +1, so `$055` = `.ns` |
| `$054` | `$F181_5CEF` | SUB `srel_`, `sy_` (`$0EF`) |
| `$055`–`$056` | `$F601_1E9E`, `$F101_1EA0` | MOV `t_` (`$08F`), `p_tgo_` (`$09E`); ADD `t_`, `p_hold_` (`$0A0`) |
| `$057`–`$05A` | `$FD61_201A`, `$F601_228F`, `$F181_2290`, `$F255_2220` | GETCT `n_` (`$090`); MOV `d_` (`$091`), `t_`; SUB `d_`, `n_`; CMPS `d_`, #32 WC |
| `$05B`–`$05C` | `$3A65_1E00`, `$3D60_2224` | IF_NC ADDCT1 `t_`, #0; IF_NC WAITCT1 |
| `$05D` | `$FDB0_0068` | CALL +26 longs from `$05E`, so `$078` = `f_off` |

The shifted branch targets also check out. The SNIFF guard's two `IF_NZ JMP`s (cog `$017` `$5D90_0134`, cog `$019` `$5D90_012C`) both reach `$065` = `F_ABORT`. The PAD branch `$5D90_0024` at cog `$014` reaches `$01E` = `F_DRV`.

Every other reference to a moved label or register is a symbol the assembler resolves. No hand-written cog address remains: the trap fill is `JMP #\1` and `f_trap` is still at cog 1. The layout terms above cover the register blocks.

**Can the guard skip a hold that matters? No.**
- The hold target is T_GO + 512 × cadence + 400.
- The sampler's window ends at T_GO + 512 × cadence + 0..24, which CAD enforces.
- The guard skips only when CT ≥ target − 32. Pins therefore go off at least 344 clocks after the last sample, so no sample and no reading can change.
- A skip happens only where the stream outlasts the hold:
  - the W2 rate cell in the expected world (W2's 133.5-clock stream, about 7,100 clocks, against 3,472);
  - the own-cadence W1 in the D14 world.
- In both cases the result block is now written, instead of the run going HUNG. The readings are unchanged:
  - the rate cell reads STRUCT 0, so NO READING;
  - the own-cadence W1 reads STRUCT 0, so TRANSMIT OTHER and BIT TIME NO READING.
- One side effect in the D14 world, which is pre-existing (R2-N2): the IDLE sample of that W1 run is taken mid-stream.
- With B1 (`#64`), no CT1 wait in either program can target a time that has passed.
- Traced: a B-window timeout at t_+1, IF_NC ×2, then ADDCT1 at about t_+5 with its target at t_+64.

### R2.2 Hand traces of the changed judging

**B3: combined B** (`rval` MD_BR S2:1252-1260; `ab_judge` S2:1436-1469). Gates assumed: the control passes and A = STAYS LOW.
- **All 1.** Each J cell has 3 runs with rise 18..25 and B dp 1. Then a = TRUE, b = TRUE, y = 1, so `a` = 6 and the line prints **RISES (and still high at record B)**, with `lb0` = 1.
- **All 0.** Each run has rise 0 and B dp 0. Then y = 0, so `b` = 6 and the line prints **DOES NOT RISE … (and low at record B)**, with `lb0` = 2. ST_SYNC runs count, because B uses `abread`.
- **Disagreement.**
  - G5 W1's three repeats have rise none and B dp 1. That gives y = 2 ×3, so the cell value is 2 and the cell prints `DISAGREE (event vs level)`. Neither a nor b reaches 6, so the line prints **OTHER**, with `lb0` = 3, and the rule prints OTHER.
  - Repeats 1, 1, 2 give VARIES, so the line prints NO READING. That outcome is pre-registered.

**B4: RIG FAIL paths.** Constructed: no run anywhere has a rise with the event set while the DP IN was low. Every AIN is `%0001`, ARISE and BRISE are 0, and every SYNC fails.
- The control prints FAIL and `riseok` is FALSE.
- A has 8 cells LOW, so it prints **RIG FAIL** (S2:1416-1417) with `la0` = 0.
- B prints RIG FAIL (S2:1455-1456). The rule prints RIG FAIL (S2:1556-1557).
- SOPF: MD_SR gives RC_NONE ×3, so `rf` is TRUE and the line prints **RIG FAIL** (S2:1612-1614).
- SOPF's own receiver prints "NO READING (CTL HWP failed …)" when HWP failed, and otherwise "NO READING (the rise reading is RIG FAIL)" (S2:1627-1630).
- In this world HWP runs are SYNC FAIL, so `rread` voids them and `hok` is FALSE. The first branch prints, and it is still a non-result.

**N8: the narrowed control** (S2:1384-1392). It counts a run when:
- (a) BRISE > 0, ARISE = 0 and AIN DP low; or
- (b) SOK = 1, SREL > 0 and BIN DP low.

Results by world:

| World | (a) | (b) | Control |
|---|---|---|---|
| Expected (HM) | every HWP/G5 run: AIN `%0001`, ARISE 0, BRISE 18..25 | SOPF releases: BIN low, since nothing was written | **PASS** |
| NOT RAISED BY A FIRST J | — | SOPF release, or a SYNC-J release (BIN low) | **PASS**, as long as anything raises the DP IN |
| Nothing ever rises | — | — | **FAIL**, as traced above |
| Level: high from DIRH | AIN high in every run | BIN high in every run | **FAIL**, and that is the defect below |

**B2: FIRST J's NOT OUTPUT** (`cread` S2:1215-1216). HWP and G5 runs are read when their status is OK or SYNC FAIL, whatever their premise bits. `F_JC`, `F_AIN` and `F_BIN` are stored before the status return. Constructed world where the first J is not output: A pads %00, B pads %00, sample 0 %00 in every run.
- An HWP run gets PB_PRE0, but its F_STAT stays OK, so it is read.
- v = 0 in each of the 6 cells, so `b == 0` and cnt[2] = 6. The line prints **NOT OUTPUT** (S2:1549-1550).
- With the Visit-2 values (%00 / J / J) it prints OUTPUT.

**N2: `lrate`** (S2:1903-1919; S3:1294-1310, the same code):

| Rate cell | Own-cadence cell | Prints |
|---|---|---|
| BF | NO READING | D14 SETS THE RATE |
| BF | BF | CONFLICT |
| BF | MOVED | CONFLICT |
| NO READING | BF | THE BAUD FIELD SETS THE RATE |
| MOVED | BF | THE BAUD FIELD SETS THE RATE (one bit time, consistent with the header's condition) |
| MOVED | NO READING | OTHER |
| NO READING | MOVED | OTHER |
| MOVED | MOVED | OTHER |
| VARIES or NO READING | VARIES or NO READING | NO READING |

All of these match the amended headers (S2:295-308, S3:200-214).

**Printed fields.** Each one has a reading:
- `first` / `F_SKC` is gone.
- `B dp` is now B's level for the J cells and A's "nothing written" level for SOPF.
- The new per-cell `DISAGREE` and the control line are data of B.

No other field was added.

**Comments.** A case-insensitive grep of both sources for visit names, review and round ids, `N`/`B`/`SF`/`F-`/`G1-4` ids and "served :" finds only EF citations. Those are evidence references, not history.

### R2 BLOCKING

**R2-B1. The narrowed control makes HIGH FROM DIRH unreachable, and turns the rule's OTHER into RIG FAIL in the A-RISES world (S2).**

*Level world: HIGH FROM DIRH cannot print.* Constructed: the DP IN is high whenever the FIFO has room, so AIN is `%0011` in every run.
- (a) needs AIN low, and (b) needs BIN low. BIN is high in the J cells (room after the take) and in SOPF (nothing written). So `ok` is FALSE.
- A still prints **HIGH AT RECORD A** (S2:1421-1423). That reading is an INA level and correctly needs no event.
- The rule tests `not ok` first (S2:1556) and prints **RIG FAIL**. Its pre-registered **HIGH FROM DIRH** (S2:1558-1559; header S2:251-259; predictions S2:565) can never print. That is §1.5.2 rule 3, and it is a regression from round 1, where the SYNC releases passed the control in this world.

*A-RISES world: RIG FAIL instead of OTHER.* Every cell's A window rose (ARISE > 0, with AIN low at record A).
- The control ignores A-window rises, (a) requires ARISE = 0, and BIN is high after the rise. So the control fails.
- The rule then prints RIG FAIL instead of its pre-registered OTHER, although a rise with the event set while the DP IN was low was in fact seen.

**Fix (cog-0 only; the feeder and layout are unchanged):**
1. In the rule, test `la0 == 2` (HIGH FROM DIRH) **before** `not ok`, because HIGH is a level read through INA, as A already treats it.
2. In the control, also count `F_ARISE > 0 and bt(F_AIN, 1) == 0`, an A-window rise with the event set while the DP IN was low.
3. Reword A's RIG FAIL string (S2:1417): "no rise seen anywhere" should read "no rise with the event set while the DP IN was low was seen". Under N8, a rise can be seen and still not count.

Hand traces after the fix:
- **Level world:** A prints HIGH; B prints RIG FAIL, or NO READING if `la0 <> 1` is tested first (either is a non-result); the rule prints **HIGH FROM DIRH**.
- **A-RISES world:** the control passes through the new term, so A prints RISES, B prints NO READING, and the rule prints **OTHER**.
- **Expected world and nothing-rises world:** unchanged from R2.2.

### R2 NON-BLOCKING

**R2-N1. Stale "4,000 clocks" for record B.**
- S2:1548 (FIRST J OUTPUT, "on the pads 4,000 clocks later") and S2:1354 (section line "B: the first J, 4,000 clocks, record B") should say record B is 4,064 clocks after the write. The B window itself stays 4,000.

**R2-N2. IDLE is read in a run whose window ends before the EOP (both programs; pre-existing, now certain with the guard).**
- S2:1067 and S3:892 take `pcd(NSAMP-1)` in every read G5/PAD run.
- In the D14 world the own-cadence W1 window ends inside its K hold. IDLE then prints `W1=%01` (or `%10`) and **OTHER**, which says nothing about host IDLE.
- Before the guard, the same happened if a passed CT1 target fires, as documented, or the run was HUNG otherwise.
- The expected world is unaffected: the Visit-2/3 W1 runs ended in IDLE %00. In the D14 world the RATE line explains the OTHER.
- Suggested fix: per run, set IDLE to NONE unless an SE0 run (the automatic EOP) appears after the second J hold and before the last run. This test does not depend on STRT or SOPS, so the round-2 SF8 independence holds.

### R2 Not checked

- I did not compare the routed-monitor sampler image byte by byte. Its labels (`S_ENT` `$8C4`, `S_END` `$1084`, `SLATE_`/`ST1_`) are unchanged.
- I did not disassemble the routed feeder outside `$02F`–`$031` and `$05B`–`$067`.
- On silicon: everything listed in round 1's "Not checked" except the passed-target premise, which the fixes have removed.

---

## Round 3 (delta review of the R2-B1, R2-N1 and R2-N2 fixes)

**Routed-monitor program: READY.**
**Jumpered-pad program: READY.**
No blocking or non-blocking items remain from this round.

### R3.0 Builds and images

| | Routed-monitor | Jumpered-pad |
|---|---|---|
| `pnut-ts -d -l` v1.55.12, exit 0, scratch `…/pg-rv4/r3/` | **30,978 bytes, `1fd8b16902b3784a1c60f47001aa8aacc33da0ae43eed638d2ae5ee62a4dc781`** | **25,822 bytes, `ff9e31131f292d654d74e735c0335661e8b66e4cc848daca61ea9893f6047511`** |
| In-place `.bin` | the same hash | the same hash |
| Worker images | `cmp -i 9486:9490 -n 3968` against my round-2 build: identical | the same command: identical |

The feeder and sampler images are unchanged, so the round-2 decode (R2.1) still stands.
- The images moved from hub `$104` to `$108`, because of the new `eopseen` method's table entry.
- `S_ENT` is `$8C8` and `S_END` is `$1088`, so each image is still `$7C0`, and `$108` is long-aligned.
- Every `consts_ok()` term is a difference within the unchanged images or a CON value, so all still hold.

### R3.1 Every hunk (`diff` of `…/r2/` against `…/r3/`; matches PD V4.11 round-2 rows)

**Routed-monitor:**
1. Header text of the control (S2:172-180), header text of IDLE (S2:223-226), and the predictions string (S2:566).
2. The section line (S2:1373) and FIRST J OUTPUT (S2:1570) now say record B is 4,064 clocks after the write. That is the **R2-N1 fix**. Every other "4,000" in the source names a 4,000-clock window, which is correct.
3. A new control term (S2:1408-1409): `F_ARISE > 0 and bt(F_AIN,1) == 0`.
4. A's RIG FAIL string is reworded (S2:1439).
5. The rule now tests `la0 == 2` before `not ok` (S2:1578-1581).
6. A new `eopseen()`, which gates `F_5IDLE` (S2:1072-1086).

**Jumpered-pad:**
1. Header IDLE text (S3:121-124).
2. `eopseen()` gates `F_IDLE` (S3:895-896). The method is at S3:946-958 and is identical to the routed one.

### R3.2 The control and the DP IN rule across the worlds

| World (constructed) | Control terms that hold | A | B | Rule |
|---|---|---|---|---|
| Expected (HM): AIN `%0001`, ARISE 0, BRISE 18..25, B dp 1; SOPF releases | B-window term; SYNC term (SOPF, BIN low) → **PASS** | STAYS LOW | RISES | **RAISED BY THE FIRST TAKE** |
| Not raised by a first J: BRISE 0, B dp 0; SOPF or SYNC-J releases with BIN low | SYNC term → **PASS** | STAYS LOW | DOES NOT RISE | **NOT RAISED BY A FIRST J** |
| Level, high from DIRH: AIN and BIN DP high everywhere | none → **FAIL** | HIGH AT RECORD A (not the RIG FAIL branch, which needs all 8 LOW) | RIG FAIL | **HIGH FROM DIRH** (`la0 == 2` is tested first) |
| A-window rises: ARISE > 0 with AIN low, every cell | new A-window term → **PASS** | RISES WITH NOTHING WRITTEN (`la0` 3) | NO READING (A not STAYS LOW) | **OTHER** |
| Nothing rises: AIN low, ARISE = BRISE = 0, every SYNC fails | none → **FAIL** | RIG FAIL (`la0` 0) | RIG FAIL | **RIG FAIL**; SOPF also RIG FAIL, own receiver NO READING |

Every pre-registered outcome of the rule can now be reached. Every negative (STAYS LOW, DOES NOT RISE, NOT RAISED) still requires the control.

### R3.3 `eopseen()`: indices 4..nr−2, with `rc[i] == 0` meaning an SE0 run

**Expected world: it fires as intended.**
- The S5 trace runs as follows:
  - runs 0–3: J, K, SE0 (the written hold, run 2), J;
  - runs 4–18: SOP plus `$A5 $5A`, K/J codes only;
  - run 19: the EOP SE0;
  - run 20: the EOP J (5–6 samples routed, 7–16 jumpered in Visit 2/3; for example V2:L542 `0:5 2:5 0:245`);
  - run 21: the last run, IDLE.
- So i = 19 ≤ nr−2 = 20 gives TRUE, and IDLE reads `pcd(511)` exactly as before.
- Three things cannot make it misfire:
  - The written SE0 hold (run 2) is outside the loop.
  - The trailing IDLE %00 is the last run, which is excluded.
  - A one-sample %00 at a K/J switch inside the SOP is merged by `mkruns` before this test, because its neighbours are complementary. It therefore never forms its own SE0 run.

**Mid-stream window: it reads NO READING.**
- D14-world own-cadence W1: runs J, K, nr = 2 < 6, so FALSE. `F_5IDLE`/`F_IDLE` stays NONE. `cread` returns NONE, which is negative, so the IDLE line prints `W1=NR` and NO READING.
- A window ending in the written SE0 or the second J: nr ≤ 4, so FALSE.
- A window ending inside the SOP or data: runs ≥ 4 are K/J only, so FALSE.
- A window ending in the EOP SE0 itself: that SE0 is the last run, so FALSE.

**Over-strict case (non-result only).** If the EOP J were ever shorter than one sample, the EOP SE0 would merge into the trailing IDLE and IDLE would read NO READING. Visit 2/3 observed at least 5 samples, so this is not expected.

**Independence.** `eopseen` does not depend on STRT or SOPS. It is evaluated only in read runs (`prm == 0`).

### R3.4 Other checks

- **Printed fields:** none was added or left without a reading. The IDLE cell value prints `NR` when the reading is not available.
- **Comments:** they describe the code only. The new comments contain no ids or history.
- **Operators:** the new code contains no operator mixes.
