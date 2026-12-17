# From-Chip bench (2026-12): filing plan

Planning document, 2026-12-16. A checklist for whoever files the campaign. **Nothing here is filed.** The ledger, the
VO table, EF-INDEX, the corrections register and the YAML are untouched. Execute in the order of the sections. Tick
each box as you file it.

Abbreviations:
- **H** = `engineering/ingestion/external-sources/hardware-verification`; **CF** = `H/campaigns/2026-12-from-chip-bench`.
- **A/** = `CF/analysis/`. `X.md §n` is the first reader; `X-second-read.md §n` is the second reader.
- **Logs** are `CF/bench/logs/headless_<stamp>.log`, cited by `<stamp>` and `L<n>`.
- **Board**: one P2 Edge, Rev C, 200 MHz, N = 1, `pnut-ts` v1.55.13 `-d`, RAM load.

The board breaks out P0–P31 only. Group A and re-runs 2–4 ran with no wire, except the BV-15 runs (P0–P2 wire by
design). Every BV-15 run is wired: Group B (run-summary.md:208-211), re-run B and re-run 2.

**Free IDs at the time of writing:**

| Kind | Next free | Source |
|---|---|---|
| EF | EF-261 | `H/P2-EMPIRICAL-FINDINGS.md:21` |
| F | F-742 | `engineering/operations/P2KB-CORRECTION-FINDINGS.md:28` |
| VO-J | VO-J-177 | `H/VERIFICATION-OPPORTUNITIES.md:11` |
| VO-X | VO-X-003 | `H/VERIFICATION-OPPORTUNITIES.md:11` |

**Filing state and renumbering (2026-12-16).** The non-ledger parts of this plan are filed: `H/EF-INDEX.md` (rows
EF-261..EF-382 and every status change in §2), `H/VERIFICATION-OPPORTUNITIES.md` (§3), the corrections register
(§4), the BV-14 header caution (6.8) and §5. The §1 EF entries (ledger text) are for the insertion step; the ☐ boxes
in the §1 tables stay open. **The body of this plan keeps its provisional (old) numbers; the files use the new ones.**
Read every EF number in §1 to §6 through this table:

| Plan (old) id | Filed id | Subject |
|---|---|---|
| EF-261 .. EF-271 | EF-261 .. EF-271 (unchanged) | pin-void replacements (re-run C, re-run 4), EF-267 .. EF-271 |
| EF-272 | **EF-382** | EF-227's replacement, filed in Form A (Q10 answered, below); the last id of the batch |
| EF-273 .. EF-276 | EF-272 .. EF-275 | the `pn` model reproduction, taps 8..22, filt1..3, rig frames |
| EF-277 .. EF-280 | EF-276 .. EF-279 | BV-15 re-run 2 (null, OB, OB (d), third load) |
| EF-281 .. EF-302 | EF-280 .. EF-301 | Group A cog and hub programs, BV-01 .. BV-03 |
| EF-303 .. EF-309 | EF-302 .. EF-308 | BV-04a |
| EF-310 .. EF-318 | EF-309 .. EF-317 | BV-04a (M), BV-04b, BV-04c arms R and D |
| EF-319 | EF-318 | BV-04c arm W |
| EF-320 .. EF-323 | EF-319 .. EF-322 | BV-05 |
| EF-324 .. EF-330 | EF-323 .. EF-329 | BV-06 |
| EF-331 .. EF-333 | EF-330 .. EF-332 | BV-07 |
| EF-334 .. EF-340 | EF-333 .. EF-339 | BV-08 |
| EF-341 .. EF-346 | EF-340 .. EF-345 | BV-09 |
| EF-347 .. EF-353 | EF-346 .. EF-352 | BV-10 |
| EF-354, EF-355 | EF-353, EF-354 | BV-11 |
| EF-356 .. EF-360 | EF-355 .. EF-359 | BV-12 |
| EF-361 .. EF-372 | EF-360 .. EF-371 | BV-13 |
| EF-373 .. EF-380 | EF-372 .. EF-379 | BV-14 (filed after the Q5 check, below) |
| EF-381 | EF-380 | BV-11 arm Z (Q4: filed, as a post-hoc reading of printed values) |
| EF-382 | EF-381 | BV-12 arm C (Q4: the non-raw clause only) |

VO-J and F ids do not change: the filing used VO-J-177 .. VO-J-179 and F-742 .. F-749; the next free ids are VO-J-180
and F-750. The F-entries' evidence EFs use the filed numbers.

**Filing marks.** In the tables of §2.3, §3 (3.1 .. 3.4), §4 (4.1, 4.2), §5 and in item 6.8, every row is filed as of
2026-12-16 unless the section's note says otherwise; the ☐ glyphs of those tables were not changed row by row.

The EF and F numbers below are provisional, in filing order. If an item is dropped or reordered, renumber everything
after it before filing.

**Rules this plan applies:**
- Accepted text is never edited. A replacement is a new entry. The old entry's EF-INDEX status becomes
  `superseded → EF-NNN`; a partial correction goes in the EF-INDEX Notes as `partly superseded → EF-NNN`.
- A VO row flips to `DONE → EF-NNN` in the same commit as its EF.
- Where the two readers word a claim differently, the narrower wording is used and the line says so.
- An arm that either reader voided is not filed; Section 1.6 lists those arms.

---

## 1. New EF entries

Columns:
- **Claim**: one sentence.
- **Strength**: runs, pins and conditions. The board is the one above unless the line says otherwise.
- **Rests on**: the analysis sections and the log.
- **VO**: the VO row the entry answers.
- **Ext / Rel**: *Extends* an existing EF, or names one it only relates to.

Ext/Rel marked **check** means a reader asked the filer to compare the entry against those EFs before filing. That
comparison was not done for this plan.

### 1.1 Replacements for pin-void entries (re-run C and re-run 4)

Sources: `A/RERUN-C.md`, `A/RERUN-C-second-read.md`, `A/RERUN-4.md`, `A/RERUN-4-second-read.md`. Each re-run
analysis gives a draft re-filing line; the "Draft" column below names it. Section 2.3 gives each replacement's
EF-INDEX action.

| ☐ | EF | Claim | Strength | Rests on | VO | Replaces |
|---|---|---|---|---|---|---|
| ☐ | EF-261 | With the universal init order on one plain pin P4, the old-versus-new counts were: pulse `%00100` 0 → 1 (PASS-REQUIRED), NCO `%00110` 200/200 (PASS-SAFE), async TX `%11110` 0 → 1 (PASS-REQUIRED), DAC-noise `%00001` 305/305 (PASS-SAFE). | 1 run per rig, P4, no wire | RERUN-C §1 (draft), second read "test60..63"; logs 214424/214425/214427/214428 | — | EF-011, test60..63 part only. The test4 transition arm stays void; see Q2. |
| ☐ | EF-262 | A running NCO pin counted 200 IN events in 100 ms. After `WRPIN #0` with no DIR cycle it counted 0. | batch1 RA-06, 1 run, P4 | RERUN-C §2 (draft); 214430 | — | EF-012 |
| ☐ | EF-263 | NCO with Y = 0 gave 0 IN events in 100 ms; the same pin with Y > 0 gave 200. | batch1 RA-12, 1 run, P4 | RERUN-C §2; 214430 | — | EF-013 |
| ☐ | EF-264 | DAC-noise `%00001` with X = 0: IN-flag period 65,542 clocks. The poll loop resolves 8 clocks; the earlier reading was 65,534. The value is about 65,536, as claimed. | batch1 RA-17, 1 run, P4 | RERUN-C §2 (draft) | — | EF-014. Narrower: "+8 = one poll pass" is consistent but not proven (second read). |
| ☐ | EF-265 | A timer on P4 reading neighbour P5 (NCO, Y = 42,950) took two successive 1,000-rise measurements without reconfiguration: Z1 = 99,949,008, Z2 = 99,999,239. The RDPIN acknowledge restarts the measurement. | test50, 1 run | RERUN-C §3 (draft); 214431 | — | EF-015. Narrower: note Z1 is 2 below the ledger's 99,949,010; the second reader classes it a different constant. |
| ☐ | EF-266 | (a) Two NCOs, 90° apart by WXPIN: T = 2,000, offset 1,580 ×4 (0.79 T, spread 0). (b) `%11100` continuous TX: steady gaps 1,600 / 1,600 / 1,608 / 1,616 (spread 16; earlier 1,584..1,600), gapless. | test72 on P4–P7, test73 on P4/P5, 1 run each | RERUN-C §4 (draft); 214434, 214435 | — | EF-019 (a, b). The F-554 scope note is carried unchanged. |
| ☐ | EF-267 | Streamer pin capture, INA side, base P16, group `%010`. Ceiling: 4-, 8- and 16-pin captures at NCO 1:16 to 1:1 were EXACT in 4 of 4 reps at every rung (one sample per clock). Nibble order: low nibble first. Skew: filt0 at tap 0 with 2/3/5/8 flip-flops delays its lane 3/4/6/9 clocks (N + 1), rise = fall. Engagement leg (5 FF, tap 3): 41 clocks. | vo-j-005r, re-run 4 (000120) for all three clauses, plus re-run C (214436) for 8P/16P; P16–P31 | RERUN-4 §2.2-2.3 (draft); RERUN-4-second-read "vo"; RERUN-C §5 | VO-J-005 | EF-095, restated for INA, base P16, group `%010` (rig-review RERUN-C NIT 4: a new measurement, not a reproduction). The 32-pin rate stays open. |
| ☐ | EF-268 | 2-pin and 4-pin capture bases read the pin their base names at every 4-pin base (16, 20, 24, 28) and every 2-pin base (16..30). The swapped-level tail decodes group 0 at base 20 and pair 0 at base 18. | f361, 1 run (214438), P16–P31 | RERUN-C §6 (draft) | VO-J-005 arm B | EF-105, capture clause only. The limit becomes "bases P16..P31 only". The plain-pin and smart-pin clauses stand; their P4–P6 re-run is corroboration, not re-filed. |
| ☐ | EF-269 | A `SETQ #3` separated by executed, cancelled or skipped `ADD`s is not applied to `WRPIN`/`WXPIN`/`WYPIN`/`AKPIN` with an immediate operand. 20 of 20 NOT TAKEN; Q reads 3 after. | pj, 1 run (214717), P16–P23 | RERUN-C §8; second read "pj" | — | EF-138, the four smart-pin arms (originally on P32–P39). The DIRx..BITx arms stand. |
| ☐ | EF-270 | filt0 at taps 1..7 delays a captured lane by the c = 4 model lag on every edge. This includes N = 3 and 5 at taps 5..7, eleven phases: 66 of 66 cells, e_T = 6/22/54. The band is filled at taps 1..4. | pn, re-run C (214440) + re-run 4 (235830), P4–P7, CERT P4–P15 | RERUN-4 §1.1, §1.4, §1.5 (draft); RERUN-C §7 | VO-J-086 | EF-225 |
| ☐ | EF-271 | filt1, filt2 and filt3 at tap 0 delay N + 1 (24 of 24 runs). At tap 3 they equal filt0 cell for cell over four lengths and eight phases (96 of 96), and equal the model. | pn, re-run 4 (+ re-run C FT) | RERUN-4 §1.1, §1.5 | VO-J-086 | EF-226 |
| ☐ | EF-272 | **PENDING**; both forms are in Section 2.4. The four filters as found equal the Table 30 words set explicitly: 19 of 19 cells. | pn, re-run 4 | RERUN-4 §1.1, §1.5 | VO-J-086 | EF-227 |
| ☐ | EF-273 | The cross-tap model (c = 4) reproduced a second and third time on the INA side. 1,583 of 1,586 lag lists are identical between re-run C and re-run 4; the 3 that differ are the phase-uncontrolled CTLT3 control. | pn ×2 | RERUN-4 §1.2, §1.4; RERUN-C §7 | VO-J-086 | EF-244 |
| ☐ | EF-274 | The same model fits filt0 at taps 8..22 to within one sample, matching EF-245's list number for number. | pn ×2 | RERUN-4 §1.2 | VO-J-086 | EF-245 |
| ☐ | EF-275 | filt1..3 equal filt0 at taps 1, 2, 4..7 and 10, 14, 19, 22 (FT 228/228; LONG 480/480 within one sample). | pn ×2 | RERUN-4 §1.2-1.3 | VO-J-086 | EF-246 |
| ☐ | EF-276 | Rig frames: δ = 6 in 1,792 of 1,792 runs. The fall frame equals the rise frame. SRC and REF fall on the same sample on 4,120 of 4,120 edges. | pn ×2 | RERUN-4 §1.2; RERUN-C §7 | VO-J-086 | EF-247 |

Add the CTLT3 datum to EF-270's text: the control read 41, 35, 37 and 35 across EF-225, EF-244, re-run C and re-run
4. All four are in 34..41, so the value is not a constant (RERUN-4 §1.4).

### 1.2 BV-15 (Group B and re-runs: wired P0–P2)

| ☐ | EF | Claim | Strength | Rests on | VO | Ext / Rel |
|---|---|---|---|---|---|---|
| ☐ | EF-277 | Each pin's ADC reading the other pin's 124 Ω DAC has a null near mid-code, where the null is the code at which the reading equals the pin's calibrated midspan (the mean of its GIO and VIO). P2: 127.50–127.56 code at all five gains (spread 0.0625). P0: 127.56–127.69 at 1x, rising to 128.38 at 31.6x/100x (spread 0.69–0.81). The 1.4–2 code rise in EF-255 came from crossing 32,768, which is 218–250 counts below the calibrated midspan. | re-run 2 (180925), 3 of 3 runs, P0/P2 wired | BV-15-rerun2 §2, §2.5 (draft), §8.1; second read §1.1-1.5 | VO-J-169 | **Supersedes EF-255**. Narrower (second read §1.5): "NULL-FIXED relative to the calibrated midspan; P0 moves 0.7–0.8 code, monotonic". Against the raw 32,768 both pins would read NULL-FITS-RECIPROCAL-GAIN, so the class depends on the reference. Use the second read's P0 offset range (+218..+238). |
| ☐ | EF-278 | On P1 and P3 the own-OUT A selector `%0100` read DIR AND OUT through an 11-step DIR/OUT sequence, in Pin Logic (float and fast), Pin Schmitt and via the B selector. It read 1 only at (DIR, OUT) = (1, 1), within 10 µs, and 0 at (0, 1). With P2 on float drive and P0 driving the pad opposite to OUT, it followed OUT, not the pad (control OBCP read the pad in 8 of 8). | re-run 2, 3 of 3 runs, P1/P2/P3 | BV-15-rerun2 §3.1-3.2, §3.4, §8.2-8.3; second read §7.1-7.2, §7.4 | VO-J-176 | none (VO-J-176 ledger check: no entry reads x100). Readers allow sequence and pad in one entry. Scope: "on this board". |
| ☐ | EF-279 | On P1, with cog 0 and one engine cog each setting their own DIR and OUT, the selector read 1 in states {3, 7, 11, 12, 13, 14, 15} of 16. None of the four pre-registered models gives this. It equals "each cog's DIR AND OUT, ORed over cogs", a model formed after the reading. | re-run 2, 3 of 3 runs | BV-15-rerun2 §3.3, §8.4; second read §7.3 | VO-J-176 | Lower confidence, post hoc. Separate entry; see Q6. |
| ☐ | EF-280 | A third load repeated every class of DO, DR, DF, AR, PS, PD, PC and ST. TH rows were identical to the sixteenth across three loads. Ranges widen: DR to −1.79 … +2.27 % (75R run 1, 76.70 Ω); DF 990R maximum 999,249 ppm, 600R maximum 609,764; AR at 1x, 3.16x, 31.6x. The R1→R2 shifts in DO d0, 600R full scale and AR 100x persisted. ST 10x ran at lent code 128, not 127 (a different condition); 100x stayed inside EF-257's ranges. | re-run 2, 3 runs | BV-15-rerun2 §4-§6, §8.5; second read §2-§6 | VO-J-170..174 | **Extends EF-252, EF-253, EF-254, EF-256, EF-257, EF-258, EF-259.** EF-260 already widened DR's low end. |

### 1.3 Group A and re-runs 2/3, cog and hub programs (no pins)

| ☐ | EF | Claim | Strength | Rests on | VO | Ext / Rel |
|---|---|---|---|---|---|---|
| ☐ | EF-281 | `GETBRK D WC` puts CT-passed-CT1 in D[01], CT2 in D[02] and CT3 in D[03] (the event-number order). | 10 of 10 runs, Group A (160218, L36-L102; verdict L102); identical to pilot 261202-002902 | BV-01 §2-§3, §8; second read | VO-J-089 | none (no EF reads a CT flag: VO-J-089 ledger check) |
| ☐ | EF-282 | In cog execution, `LOC PA,#label` applies its relative 20-bit field as longs (PC + 1 + field). 6 of 6 cases; a byte-unit patched copy landed at the longs address. | 3 fresh-cog runs × 2 loads (160219, 180959), PA only | BV-02 §3, §13.1; BV-02-rerun2 §4; second reads | VO-J-090 | none |
| ☐ | EF-283 | ALTR before LOC, CALLD or CALLPA redirects the result to the ALTR register; the instruction's own register is untouched. | 3 runs × 2 loads | BV-02 §4, §13.2; rerun2 §5 | VO-J-098 | Only the result register was read. |
| ☐ | EF-284 | ALTR before a SKIPF-skipped instruction in cog applies to the next executed instruction (CARRIES-ON); the SKIP form uses it up. | 3 runs × 2 loads, pattern `%010` | BV-02 §4, §13.2 | VO-J-098 | Rel EF-110 (the control) |
| ☐ | EF-285 | `WAITCT2 WCZ` with a SETQ timeout writes Z = C (1 on timeout, 0 on event). With no SETQ an event gave Z = 0. The timeout ends 1 clock earlier than the event (target + 3 vs + 4). | 3 runs × 2 loads, WAITCT2 only | BV-02 §5, §13.3 | VO-J-099 | "Z = timeout" and "Z = C" are not separated. |
| ☐ | EF-286 | With INT1 on CT1 and a SETQ-bounded WAITINT, the instruction after WAITINT runs once before the ISR is entered (IRET1 = the second instruction after WAITINT). | 3 runs × 2 loads | BV-02 §6, §13.4; second read §11.2 | VO-J-100 | Narrower: the "+22 waited" figure was read after the ISR returned; the waited check's slack is about the ISR's length. |
| ☐ | EF-287 | In two placements (TRGINT1 directly before RET; TRGINT1, NOP, RET), no INT1 branch fell between RET and its XBYTE fetch: entries at the next routine's first instruction and at RET, never IRET1 = `$1FF`. | 3 runs × 2 loads | BV-02 §7, §13.5 | VO-J-101 | An observation in these placements, not a safety property. |
| ☐ | EF-288 | At the first instruction of a `-d` image after a serial RAM load, cog 0 reads CT2, CT3 and SE1 set and CT1, SE2..4 clear (a never-used cog: CT1..3 set, SE clear). A WAITCT1 with no ADDCT1 ended on EVENT after 872,819 clocks (load 1) or 806,112 clocks (load 2). | 1 reading per load, 2 loads | BV-02 §2, §13.6; rerun2 §3 | VO-J-102 | Rel EF-146. This load path only (VO-J-175 holds the others). |
| ☐ | EF-289 | A cog's SETSE1 setting survives that cog stopping itself and cog 0 restarting it with an explicit COGINIT. The restarted program, with no SETSE1, sees SE1 fire on RDLUT $1FD after $01 and on WRLUT $1FE after $06, never on $1FC; the flag is clear on entry. | 3 of 3 runs, re-run 2 (180959 L140-L172), one cog (1) | BV-02-rerun2 §2, §12.1; rerun2 second read (SURVIVES, VOID no) | VO-J-103 | Group A arm G was VOID; this is re-run 2 only. Rel EF-149, EF-216. |
| ☐ | EF-290 | POLLSE1 first sees the SE1 flag of a RDLUT on the next instruction and of a WRLUT one instruction later (lag +1 vs +2), in both the first and the restarted program. | 3 runs, re-run 2 | BV-02-rerun2 §2, §12.2 | VO-J-103 | Corroborated by BV-04a arm L4 LATE-EVENT (BV-04a-rerun3 §12.6); fold that in as support. |
| ☐ | EF-291 | `RDLONG ... ptra++` / `ptrb--` wrap within bits 19..0 and leave bits 31..20 unchanged (`$123F_FFFC` → `$1230_0000`; `$ABC0_0000` → `$ABCF_FFFC`). | 3 runs × 2 loads | BV-02 §9, §13.7 | VO-J-104 | — |
| ☐ | EF-292 | After `SETQ2 #1`, `RDBYTE`/`RDWORD` left D, D+1, LUT[D] and LUT[D+1] at their sentinels (without SETQ2, RDBYTE writes D). Where the data went is not measured. | 3 runs × 2 loads | BV-02 §10, §13.8 | VO-J-105 | — |
| ☐ | EF-293 | In cog group 0–3, GETCT WC's high long reads H+1 from when GETCT's low long reads −2 (pair as read). Shown on two cogs of opposite sampling parity at two consecutive wraps. | 2 wraps × 2 loads | BV-02 §11, §13.9 | VO-J-106 | Rel EF-068 (its stale window is avoided). A constant offset is not separated from a skew. |
| ☐ | EF-294 | After a register-operand QMUL, a GETQX started ≥ 56 clocks after the QMUL's end takes 2 clocks; one started ≤ 55 clocks after stalls and ends 58 clocks after the QMUL's end. 10 of 10 runs at each of 31 points. From the QMUL's issue the step is at 62, 63 or 64, varying with the load's hub phase (QMUL length 6, 7 or 8). | 3 loads (160304, 181043, 213755) | BV-03 §10.1; BV-03-rerun3 §2, §14.3 | VO-J-097 (stays open; see 3.2) | **Extends EF-053** (58-clock stall). Rel EF-117. 52 vs 55 is not separated (E-099 stays a documents-conflict). |
| ☐ | EF-295 | A QMUL in flight when the cog restarts itself with COGINIT at a cog address: the first GETQX 21 clocks after the QMUL's end returns the old result with QMT 1 in 2 clocks. The JMP leg stalls 48 clocks and returns the new product. | 3 runs × 3 loads | BV-03 §10.3; rerun3 §3, §14.4 | VO-J-113 | One restart mechanism; no later read. |
| ☐ | EF-296 | A hub-exec cog's first-instruction GETCT lead depends on its start address: eight aligned starts 28 bytes apart give leads falling by 1 per step. A start at A+1..A+3 gives the lead of the long at A. | 3 loads; numbers move with the base | BV-03 §10.4; rerun3 §4, §14.5 | VO-J-114 | Rel EF-217 (a different ruler, not compared) |
| ☐ | EF-297 | `COGINIT` new over eight busy sets picks 1, 2, 5, 1, 7, 1, 3, 5: a free cog whose pair partner is busy is chosen first (PAIR-FILL). | 3 runs × 3 loads | BV-03 §10.5; rerun3 §5 | VO-J-109 | — |
| ☐ | EF-298 | COGINIT new without WC leaves D unchanged. Explicit cog 4 with WC gives C 0, D = 4. Explicit odd cog 3 starts the probe in cog 3, with C = 1 when cogs 2, 4, 6 run and C = 0 when none run. | 3 runs × 3 loads | BV-03 §10.6; rerun3 §6 | VO-J-110 | Which condition sets C is not separated. |
| ☐ | EF-299 | `COGID n WC` for n = 8..15 gives C = 0 (no alias to n − 8). A LOCKNEW that fails with 15 of 16 locks taken sets C = 1 and writes D = `$0000_000F`. | 3 runs × 3 loads | BV-03 §10.7; rerun3 §7 | VO-J-111 | `$F` is also the debugger's held lock number (not separated). |
| ☐ | EF-300 | The holder's own `LOCKREL D WC` reads C = 0 and D = own id. Another cog's LOCKREL while the lock is held reads C = 1 and D = the holder's id. | 3 runs × 3 loads | BV-03 §10.8; rerun3 §8 | VO-J-112 | — |
| ☐ | EF-301 | Two cogs race LOCKTRY on one lock over pairs (1,2), (1,5), (3,7), (1,6), (2,7), both role assignments, 1,440 trials. The cog whose LOCKTRY completed first took the lock in 1,440 of 1,440; the earlier starter lost all 272 trials where the orders disagree. Neither a lower-id nor a higher-id preference holds (20/26 vs 6/26 on (1,6), (2,7)). | re-run 3 (213755 L205-L451), 5 pairs | BV-03-rerun3 §9, §14.1; rerun3 second read | VO-J-108 | Group A's single-assignment SLOT-ORDER and re-run 2's INCONCLUSIVE are superseded by this design. Cog 0 and cog 4 were not raced. Premise (e-order = hub order) not excluded. |
| ☐ | EF-302 | A LOCKTRY's duration (end − start stamp) depends on the cog id and CT phase, not on whether it won: 30 of 30 winner/loser pairs are equal, and duration − id is constant mod 8 at one phase. | re-run 3, leg rows | BV-03-rerun3 §9, §14.2 | VO-J-108 | Support for EF-301 |
| ☐ | EF-303 | With a pins-off streamer pulling the FIFO (`XINIT $B001_FFFF`, EF-143's rate), one RDLONG issued k clocks after the XINIT takes +16 clocks at k mod 32 = 8..15, +8 at 16..23, and 0 at 0..7, 24..31. This holds in each 32-k period over k = 0..127; none is shorter. A 64-long block is +64 (k 0..3) and +80 (k 4..7). | re-run 3 (213800), run 1 printed, 3 runs gated | BV-04a-rerun3 §2, §12.1; second read §5 | VO-J-121 | Rel EF-143. Narrower: extent is "NOT-ENDED by the pre-registered order; the raw rows recur with period 32" (second read); the window position differs from re-run 2. |
| ☐ | EF-304 | With the streamer on an immediate (no-FIFO) command, no RDLONG at any k = 0..127 and no 64-long block at any of 8 phases is delayed: the delay needs the FIFO pulled. | re-run 3 | BV-04a-rerun3 §2, §12.2 | VO-J-121 | One immediate command, one rate |
| ☐ | EF-305 | After an RDFAST block-count-1 wrap, GETPTR keeps B + 4k (68 at k = 17) while the data wraps to long 0. | 5 of 5 runs × 3 loads | BV-04a §2, §10.1; rerun3 §3, §12.3 | VO-J-094 | Rel EF-160, XF-019. Disagrees with `getptr.yaml:20` (Section 4, F-745). |
| ☐ | EF-306 | RDFAST block count 1 at B + u (u = 1..3) reads to the end of the 64-byte block, then wraps to B. Read i returns byte (u + i) mod 64; GETPTR − B = 80 + u after 80 reads. | 3 runs per u × 3 loads; sampled positions | BV-04a §3, §10.2; rerun3 §4 | VO-J-115 | — |
| ☐ | EF-307 | A no-wait RDFAST then an immediate RFLONG returns zero (24 of 24) and takes no long: the next two RFLONGs return longs 0 and 1, GETPTR − B = 8. | 3 loads | BV-04a §4, §10.3; rerun3 §5 | VO-J-120 | Rel EF-073. Inside the no-wait window by design; v0 = 0 does not separate EF-073 from E7 (second read §5). |
| ☐ | EF-308 | A 12-long SETQ block RDLONG at K + u (u = 1..3, K 32-byte aligned) takes exactly 1 clock more than at K at all 8 hub phases and returns the longs as addressed. | 3 runs × 3 loads | BV-04a §5, §10.4; rerun3 §6 | VO-J-122 | Rel EF-186, EF-144 |
| ☐ | EF-309 | A SETQ2 block over LUT $1FC..$1FF raises SE1 at the first poll for a read of $1FC or $1FF and a write of $1FC, and at the second poll for a write of $1FF. A block at $100 raises none. The event follows the address. | last run printed × 3 loads | BV-04a §7, §10.5; rerun3 §7 | VO-J-125 | — |
| ☐ | EF-310 | (M1) After WRFAST, an RFLONG returns 0 (Z 1), takes nothing, and the next WFLONGs land at W[0], W[1]. (M2) After RDFAST, a WFLONG writes nothing found in R (96 longs) or W (16), and the next RFLONGs return R[0], R[1]. | 3 runs × 3 loads | BV-04a §8, §10.6; rerun3 §7 | VO-J-119 | Narrower: M1's zero is not separated from EF-073's early-read zero (rerun3 second read §3). M2: a write outside R and W is not excluded. |
| ☐ | EF-311 | GETPTR executed from hub RAM returns its own address + 4 (32 of 32 cells). After returning to cog, the cog's GETPTR reads the leaving RET's address + 8. | 3 runs, Group A (160307) | BV-04b §2, §6.1 | VO-J-116 | — |
| ☐ | EF-312 | Two RFLONGs in a cog routine called from hub code (CALL at C) return the hub longs at C + 8 and C + 12 (the instruction stream). GETPTR reads C + 8 before them and C + 16 after. | 8 placements, 3 runs | BV-04b §2, §6.2 | VO-J-116 | — |
| ☐ | EF-313 | GETPTR after a blocking RDFAST, before any read, equals the start address, and is unchanged 8 NOPs later (cog execution). | 3 runs | BV-04b §2, §6.3 | VO-J-116 | — |
| ☐ | EF-314 | A `_RET_ RDLONG` / `_RET_ WRLONG` in a cog routine called from hub adds 14 / 12 clocks for the return into hub, one value at all 8 hub phases, inside the 11..18 range of a `_RET_ WAITX` return. No addition below 11 was seen. | 3 runs | BV-04b §3, §6.4 | VO-J-123 | An overlap hidden in the hub-slice wait is not resolved. |
| ☐ | EF-315 | Hub code patching a long N ahead by WRLONG ran the old instruction for N ≤ 20 and the new one from N = 21, at every hub phase. | 3 runs, one code address ($4700), NOP filler | BV-04b §4, §6.5 | VO-J-124 | Not a FIFO-depth claim (SD:3015 gives 19 stages) |
| ☐ | EF-316 | RFBYTE, RFWORD, RFLONG and RFVAR executed from hub RAM returned the buffer's bytes starting 8 bytes past the op's own address, at the op's width. | 3 of 3 fresh-cog runs, Group A (160309), one entry address and phase | BV-04c §3, §7.1 | VO-J-117 | — |
| ☐ | EF-317 | In the same runs the instructions after the op did not all run: zone-A trace 0 only (RFBYTE, RFWORD, RFVAR), or all but trace 1 (RFLONG). | 3 runs | BV-04c §3, §7.2 | VO-J-117 | Mechanism not measured |
| ☐ | EF-318 | A blocking `RDFAST #0,S` executed from hub RAM, with S a second code zone: the eight longs at S ran after the op while the PC kept its linear course (interrupt PC inside zone A's pad, E+712). | 3 runs | BV-04c §4, §7.3 | VO-J-116 | — |
| ☐ | EF-319 | WFBYTE, WFWORD and WFLONG executed from hub RAM with no WRFAST active changed no byte of the buffer or canary, and the instructions after them ran in order. | 3 runs | BV-04c §5, §7.4 | VO-J-118 | Not separated from "WFxxxx writes nothing unless WRFAST" (BV-04c §6.1) |
| ☐ | EF-320 | Crossing writes (WRLONG at X+1, +2, +3; WRWORD at X+3) by an unloaded writer were never read MIXED by crossing RDLONG, RDWORD or `SETQ #1` RDLONG. This covers 7 pairs, 2 runs, offsets −24..+24 and all CT phases. A 9-clock-spaced reference read MIXED in every pair. A split with parts ≥ 9 clocks apart is excluded. | 3 loads (160312, 181048, 213802), identical rows | BV-05-rerun3 §2, §11.1; second read §5 | VO-J-063 (unloaded half only) | Rel EF-186. Narrower (second read): splits 1..8 clocks apart are not excluded. |
| ☐ | EF-321 | A `SETQ #63` WRLONG block is seen by another cog's single RDLONGs 8 clocks apart for longs 8 apart (D = 8m, m = 0..7, every CT phase). | 3 loads | BV-05-rerun3 §5, §11.5 | VO-J-126 | — |
| ☐ | EF-322 | A `SETQ #63` RDLONG block takes another cog's single-long write 8 clocks apart for longs 8 apart (D = −8m). | 3 loads | BV-05-rerun3 §6, §11.6 | VO-J-128 | — |
| ☐ | EF-323 | Two cogs write one long on 7 pairs: the value of the write that ended later stays in 224 of 224 discriminating and 112 of 112 equal-start trials; the later start wins none. | 2 runs × 3 loads | BV-05-rerun3 §7, §11.7 | VO-J-127 | Premise (e-order = hub order) not excluded for WRLONG |

### 1.4 Group A, streamer and smart-pin programs

| ☐ | EF | Claim | Strength | Rests on | VO | Ext / Rel |
|---|---|---|---|---|---|---|
| ☐ | EF-324 | An idle streamer started by XZERO at four rates, or by XCONT at $8000_0000, starts on the same clock as an XINIT of the same count. | 3 runs, Group A (160333), no pins | BV-06 §2, §9.1 | VO-J-129 | — |
| ☐ | EF-325 | An idle XCONT after a 61-rollover XINIT at $6000_0000 ended 8 clocks (SETXFRQ $0800_0000) or 1 clock sooner than an idle XZERO, at idle gaps 0, 1, 2, 3 and 100. After a prior command at $4000_0000 the two ended together. | 3 runs | BV-06 §3, §9.2 | VO-J-129 | The leftover's value is not read. |
| ☐ | EF-326 | SETXFRQ $8000_0000 given 16..48 clocks into an 8-rollover command at $0400_0000 ended it sooner than unchanged at every offset (38..70 vs 266 clocks, 33 of 33). Re-giving the unchanged rate had no effect. | 3 runs | BV-06 §4, §9.3 | VO-J-130 | When the XFI came is bounded, not measured |
| ☐ | EF-327 | POLLXMT, JXMT and POLLXRO swept one clock at a time across their event: at every offset exactly one of the two polls read it. | 3 runs | BV-06 §5, §9.4 | VO-J-131 | — |
| ☐ | EF-328 | XSTOP of a running 1000-rollover command left XFI set at a read 26 clocks later, with no XRO after it. XSTOP of an idle streamer read XFI clear. | 3 runs | BV-06 §6, §9.5 | VO-J-132 | — |
| ☐ | EF-329 | An XINIT 64 given while an XCONT 64 was buffered behind a running command left XMT set 44 clocks later. | 3 runs | BV-06 §6, §9.6 | VO-J-132 | The XCONT's fate was not read. |
| ☐ | EF-330 | 16 rollovers took 16 clocks at SETXFRQ $8000_0001 and at $8000_0000, 21 at $A000_0000 and 32 at $C000_0000. At $FFFF_FFFF no XFI came within 20,000 clocks. | 3 runs | BV-06 §6, §9.7 | VO-J-132 | — |
| ☐ | EF-331 | Pulse/cycle `%00100` with X = `$0002_0003` and Y = 8: each three-clock base period is high on its first clock (1-0-0), eight periods. | 10 of 10 runs, Group A (160335 L169-L180), P4/P5, one WYPIN phase | BV-07 §1-§2, §7.1; second read | VO-J-91 → VO-J-091 | none. Answers E-097 and G-051 for this X. |
| ☐ | EF-332 | With X = `$0000_0003` (compare 0), Y = 8 holds the pad high for 24 clocks and Y = 9 for 27: whole periods from a period boundary at this WYPIN phase. | 10 runs (K4/K7 controls) | BV-07 §7.2 | VO-J-091 | Low weight (a control by-product); may fold into EF-331. |
| ☐ | EF-333 | The pulse mode's IN flag rises 5 samples before the pad falls at the train's end (8 and 9 periods). A plain pin's IN and pad coincide. | 10 runs | BV-07 §7.3 | VO-J-091 | Low weight: this rig's flag-path vs pad-path delay, not a property of the mode |
| ☐ | EF-334 | A pulse/cycle or transition pin (X = 3, 4, 5, 7, 12; Y = 1) started by DIRH at rel 64 begins its train on the grid rel = 65 + nX. A WYPIN at 128 + o starts at the first grid point after it, 10 of 10 SYNCED. | re-run 3 (213844 L67-L103), 3 runs/row, P4–P7 | BV-08-rerun3 §4, §16.1; second read §5 | VO-J-096 | The WYPIN frame against DRVH's is unmeasured. VO-J-096's own base period of 100 was not run. |
| ☐ | EF-335 | An NCO frequency pin's first add comes 1 clock after DIRH at base periods 1, 2, 4, 16. A phase $8000 written in reset rises at the same clock as $7FFF plus one add. | re-run 3 (L105-L118) | BV-08-rerun3 §5, §16.2 | VO-J-133 | Narrower (second read §5): "waits for the add" is not separated from "registered one clock after DIRH". |
| ☐ | EF-336 | IN of a pulse/cycle, transition or sawtooth pin rises 5 clocks before the pad edge another pin reads; for NCO frequency, 1 clock before. With the filtered reader the lag is +3 more. | re-run 3 (L120-L136) | BV-08-rerun3 §6, §16.3 | VO-J-134 | Rel EF-267 (EF-095's +3). The flag path is not calibrated against the read path. |
| ☐ | EF-337 | A WXPIN to a running transition or pulse/cycle pin (X 8 → 2) lets the current base period finish on the old grid. A running NCO frequency pin (X 16 → 8) shows the same edge clock over 32 consecutive WXPIN clocks, with the new period in force at that edge. | re-run 3 (L138-L163) | BV-08-rerun3 §7, §16.4 | VO-J-135, VO-J-136 | Narrower (second read §5): for the NCO, the old period was not shown in force (0 of 96 rows), so reduced strength. |
| ☐ | EF-338 | DIRL on a running NCO frequency or duty pin (X 16, Y $8000_0000, phase 0) keeps Z[31:16]. 16 DIRL clocks read E = 300 and 16 read 316, in both modes; a fresh pin reads 316, a preset $8000 reads 300. | re-run 3 (L165-L178) | BV-08-rerun3 §8, §16.5 | VO-J-137 | Rel EF-232. Against SD:4031 for duty (F-743). |
| ☐ | EF-339 | RQPIN and RDPIN of a transition pin (X = 4) return `$0000_0001` with C = 0 after a Y = 3 train, after a Y = 4 train, and with no train. RQPIN leaves IN set; RDPIN clears it. | re-run 3 (L180-L190) | BV-08-rerun3 §9, §16.6 | VO-J-138 | — |
| ☐ | EF-340 | A sawtooth pin with frame count 0, Y = 0, base period 1 produced 3 highs (counted by a neighbouring totalizer) over 204,800 clocks, which span 3 frame ends. With frame 8 and Y = 0 it produced none. | re-run 3 (L192-L203) | BV-08-rerun3 §10, §16.7 | VO-J-093 | **Extends EF-100** (frame 0 = 65,536). Start-up bursts are not excluded. Against SD:4065 (F-744). |
| ☐ | EF-341 | On P8 in NCO frequency set in reset, a second WRPIN with D[0] = 1 (`$004F`, `$0041`) leaves the mode in force; `$004E` switches to NCO duty; AKPIN leaves it. | re-run 2 (181210), 3 runs, P8–P11 | BV-09-rerun2 §3, §7.1 | VO-J-141 | **check** EF-011, EF-097, EF-232, EF-012 |
| ☐ | EF-342 | After WRPIN of NCO frequency with X and Y in reset, then WRPIN #0: a WYPIN (or WXPIN) given at DIR low is not in force after the next WRPIN and the other parameter's rewrite. Without the WRPIN #0 the write is kept. | re-run 2, 3 runs | BV-09-rerun2 §3, §7.2 | VO-J-142 (NCO frequency only) | **check** as EF-341. Dropped-at-write vs overwritten-at-WRPIN is not separated. |
| ☐ | EF-343 | After AKPIN, RDPIN, WYPIN or WXPIN to a smart pin with IN high, a TESTP started 2 clocks after reads IN high and one started 4, 5 or 6 clocks after reads it low, in all 7 sets. | re-run 2, 3 runs | BV-09-rerun2 §3, §7.3 | VO-J-143 | **check** as EF-341 |
| ☐ | EF-344 | The streamer's first low sample of P8's IN follows the acknowledge's target by a constant for AKPIN, RDPIN, WYPIN and WXPIN in repository, pulse and NCO modes (UNIFORM-LAG). | re-run 2 | BV-09-rerun2 §3, §7.4 | VO-J-143 | The absolute offset is printed in the capture frame, not claimed |
| ☐ | EF-345 | A WRPIN of the pin's own word (same mode with A relative +1, or with filt0) to a running NCO frequency pin leaves its pad identical to an untouched P9's (0 of about 450 samples differ) and does not stop it. A phase write moves the pad by 16 clocks. | re-run 2 | BV-09-rerun2 §3, §7.5 | VO-J-140 | X 1 only |
| ☐ | EF-346 | NCO frequency, X 1, Y $0100_1234: RQPIN returned 256·Y mod 2^32 twice (16 clocks apart, 31..53 clocks after the IN rise), then 512·Y after the next rise, and the same value after DIRL: not the running accumulator. | re-run 2 | BV-09-rerun2 §3, §7.6 | VO-J-139 | Result-register survival is not filed here; it becomes new row VO-J-177. |
| ☐ | EF-347 | `%01111`, X 0, Y 0, A high from before DIRH: RDPIN reads 1 (the reset value) at f = 2, 4, 5 after DIRH, then f − 4 (900 at f 904). A low reads 0. | re-run 2 (181217), 3 runs, P12 (P13/P15 stimuli) | BV-10-rerun2 §3, §7.1 | VO-J-144 | **check** EF-097, EF-017, EF-138, EF-015 |
| ☐ | EF-348 | `%01110`: a P13 rise started r clocks after DIRH's start was not counted for r = −30..−7 and counted once for r = −6..15 and at 200 (exact). | re-run 2 | BV-10-rerun2 §3, §7.2 | VO-J-146 | Instruction-start frame; "not seen" vs "cleared at DIRH" not separated. |
| ☐ | EF-349 | `%01111` read at frame 408 counted 404 for r = −30..−6 and 398 − r from r = −5 (one fewer per clock of r). The plateau equals arm L's D(408). | re-run 2 | BV-10-rerun2 §3, §7.3 | VO-J-146 | Group A's C2 knee was VOID; this is re-run 2 only. |
| ☐ | EF-350 | TESTP of P12 in `%10000` first reads IN high 1 clock after the same TESTP reads P13's pad high. RQPIN in `%01110` first reads count 1 two clocks after. | re-run 2 | BV-10-rerun2 §3, §7.4 | VO-J-146 | This frame only |
| ☐ | EF-351 | `%10010` with Y[2] = 1 and X 0: IN is high at frame 1350 and reads high 4..11 clocks after AKPIN or RDPIN (X 900 reads low; X 5 low at 4..6, high from 7). | re-run 2 | BV-10-rerun2 §3, §7.5 | VO-J-145 | "Never lowered" vs "re-raised within 4 clocks" not separated |
| ☐ | EF-352 | `%01110` with Y[0] = 1 written once in reset still counted −2 (3 A, 5 B rises) after DIRL/DIRH, and after WRPIN #0 with the mode rewritten. It counted 3 after a long-repository mode ran between. The count restarts at each DIRH. | re-run 2 | BV-10-rerun2 §3, §7.6 | VO-J-147 | Which step clears Y is not separated |
| ☐ | EF-353 | RDPIN with ADDPINS 1 over P8..P9 (two long repositories, IN high) lowered both INs and returned P8's long with C = its MSB. RDPIN on P8 alone lowered P8 only. RQPIN over the span lowered neither. | re-run 2, P8/P9 | BV-10-rerun2 §3, §7.7 | VO-J-148 | First-pin, lowest-pin and named pin are not separable with two pins. Group A's P32/P33 result is void. |
| ☐ | EF-354 | Async TX, 8-bit word at 8 clocks/bit: RDPIN WC first reads busy clear 85 clocks after the WYPIN's issue (9 bits: 93). In the cog issue frame that is 4 clocks after the issue offset of an edge ending the stop bit. | re-run 4 (000123), 3 runs, P4/P5 | RERUN-4 §3, §3.2; second read "bv-11" | VO-J-095 (stays open; see 3.2) | Narrower (second read): an issue-frame statement only, **not a pad time** (R4-U1). |
| ☐ | EF-355 | A WYPIN into an occupied async-TX buffer replaces the waiting word: frames w1 and w3 were sent, w2 never. | re-run 4, D2 shown | RERUN-4 §3, §3.2 | VO-J-150 | One word set, one bit period |
| ☐ | EF-356 | In ADC raw-bitstream mode (X %11_0101) the WYPIN period equals Y mod 512, with Y = 0 and Y = 512 both giving 512 (600 → 88, 2000 → 464, 16383 → 511). SINC3 at 320 gives 320; SINC2 sampling ignores WYPIN. | re-run 4 (000127), 8 Y values, 5 periods each, P4 GIO input | RERUN-4 §4, §4.2; second read "bv-12" | VO-J-092 | none. Contradicts SD:4387 and the served pages (F-742). |
| ☐ | EF-357 | With X = 32 raw, IN first reads high at f = 37 after DIRH (exact). An AKPIN issued 3 clocks before that f already clears the first window's IN; one issued 4 clocks earlier does not. | re-run 4 | RERUN-4 §4, §4.2 | VO-J-155 | Frame: cog issue / TESTP start |
| ☐ | EF-358 | The ADC period counter starts at DIRH: two SINC2-filtering (64) pins set up 13 clocks apart and started by one DIRH end their first windows on the same sample (DIRH + 69). The SHIFT control gives +13. | re-run 4, P4/P5 | RERUN-4 §4, §4.2 | VO-J-153 | — |
| ☐ | EF-359 | With a constant input, the first report after DIRL then DIRH, or after a fresh cog's start, differs from the previous start's (SINC3 and SINC2 filtering, 3 of 3). Computed samples from the 5th/3rd report on are constant ($8000, $0400). | re-run 4, P8 | RERUN-4 §4, §4.2 | VO-J-154 | Cause not separated (R4 U-3) |
| ☐ | EF-360 | In each pin's own frame (Z0/Z1 = 0/8,192; own GIO/VIO), P4–P15 differ in GIO by up to 6.0 % and in VIO by up to 4.7 % of the VIO − GIO span, more within a four-pin group than between groups. | re-run 4, 12 reads per pin | RERUN-4 §4, §4.2; second read "bv-12" | VO-J-152 | Rel EF-024, EF-231. **Narrower (second read):** GIO pooled 1,250..1,586; all 66 GIO pin pairs and 64 of 66 VIO pairs disjoint; widest within-group VIO range 196. Drop "on half the pin pairs". Counts only; VO-X-002 stays open. |
| ☐ | EF-361 | P5's ADJ input in Adj Schmitt, reading P4's DAC pad swept 0→255→0, tripped up at code 161 and down at 86 (H = 75 codes). | re-run 2 (181450), 3 runs, P4–P11 | BV-13-rerun2 §3, §7.1 | VO-J-157 | **check** EF-221, EF-247, EF-054, EF-055, EF-105, EF-071. Group A TS was VOID. |
| ☐ | EF-362 | The same route in Adj > D tripped at the DAC code equal to D, up and down, at D = $40, $80, $C0 (spread 0). Adj Logic tripped at 121. | re-run 2 | BV-13-rerun2 §3, §7.2 | VO-J-157 | as EF-361. Group A TD was VOID. |
| ☐ | EF-363 | With P7 reading P6 through its ADJ input (Adj Logic), P_SYNC_IO on P7 did not move the first-high knee (f 9 both). Adj Schmitt gives f 9; Adj > $80 gives f 12. | re-run 2 | BV-13-rerun2 §3, §7.3 | VO-J-158 | as EF-361 |
| ☐ | EF-364 | After DRVH on P8, TESTP first reads high at f = 9 from DRVH's start and TESTB INA at f = 10. | re-run 2 | BV-13-rerun2 §3, §7.4 | VO-J-160 | as EF-361 |
| ☐ | EF-365 | P_SYNC_IO on a pin that drives and reads itself moved TESTP's knee from 9 to 10 and INA's from 10 to 11. | re-run 2 | BV-13-rerun2 §3, §7.5 | VO-J-159 | as EF-361 |
| ☐ | EF-366 | With P10 a plain pin with P_INVERT_OUTPUT, odd pin P11 with TT %10 read NOT of P10's OUT bit, not NOT of the inverted pad. | re-run 2 | BV-13-rerun2 §3, §7.6 | VO-J-161 | as EF-361 |
| ☐ | EF-367 | With P10 in transition mode, TT %01, P11 followed P10's smart output (or pad), not its OUT bit. | re-run 2 | BV-13-rerun2 §3, §7.7 | VO-J-161 | Output and pad not separated |
| ☐ | EF-368 | In DAC modes %00001, %00010, %00011 (TT %00, OUT low, ADC off), IN first reads high 5 clocks after the period's nominal end, at periods 16, 24, 40, 256, 512. | re-run 2 | BV-13-rerun2 §3, §7.8 | VO-J-162 | as EF-361 |
| ☐ | EF-369 | At %00010, TT %01, OUT high, X 256: RQPIN/RDPIN about 206 clocks after DIRL equalled the value before DIRL (127, 126, 128). | re-run 2, 3 runs | BV-13-rerun2 §3, §7.9 | VO-J-162 | Below the ledger's 129..133 (unexplained, 5.x) |
| ☐ | EF-370 | P10 read high during a pin-enabled streamer command and low during the following buffered no-pin command. | re-run 2 | BV-13-rerun2 §3, §7.10 | VO-J-163 | — |
| ☐ | EF-371 | XSTOP returned the DAC0 channel to the SETDACS level both ways. | re-run 2 | BV-13-rerun2 §3, §7.11 | VO-J-163 | — |
| ☐ | EF-372 | After the cog that wrote SETDACS $FF stopped, the pad of a DAC pin (TT %01, that cog's id) read low, in 3 runs and again 50 ms later. | re-run 2 | BV-13-rerun2 §3, §7.12 | VO-J-163 | An undriven pad is not excluded; no level is claimed. |

### 1.5 BV-14 (Group A, P0–P7): confirm the wire state first (Q5)

The first reader warned that BV-14 drives P0 high and P2 low, which fights if the P0–P2 wire is fitted (BV-14.md
§1). Group A's manifest lists no wire (`run-summary.md:146-147`). Group B's wire list appears after Group A finished
(`:208-211`), and the second reader states "no wires" (BV-14-second-read.md:4). File these only once the operator
confirms the wire was not fitted at 16:04:25.

| ☐ | EF | Claim | Strength | Rests on | VO | Ext / Rel |
|---|---|---|---|---|---|---|
| ☐ | EF-373 | Capturing 8 pins at one sample per clock, a P0 DRVH issued 7 clocks before XINIT's start read high in sample 0, and one issued 6 clocks before first showed in sample 1. The grid is e = max(0, d + 7) on 22 rows. | 3 runs, Group A (160425) | BV-14 §3, §11.1 | VO-J-164 | — |
| ☐ | EF-374 | A streamer `imm x 1 → P0` command first read P0 high to a TESTP 11 clocks after XINIT's start, 2 later than a DRVH's pad knee. | 3 runs | BV-14 §4, §11.2 | VO-J-164 | A TESTP difference, not a pad time |
| ☐ | EF-375 | At one sample per 128 clocks each of 12 bytes was in hub 64 clocks after its sample; GETPTR read m + 1 at read m. | 3 rows | BV-14 §5, §11.3 | VO-J-165 | One rate, one width |
| ☐ | EF-376 | XINIT `#0,#0` and `$4000_0000` (count 0) on an idle streamer raised no XFI within about 2,000 clocks; the count-1 forms raised it by 200. | 3 runs | BV-14 §6, §11.4 | VO-J-167 | — |
| ☐ | EF-377 | A capture XINIT after RDFAST wrote none of 16 bytes. An RFBYTE output XINIT after WRFAST put only zeros on P0..P7 (the RDFAST form put $A5). | 3 runs | BV-14 §6, §11.5 | VO-J-167 | — |
| ☐ | EF-378 | After `SETSCP #$44`, GETSCP read block 1 from a read 4 clocks after and block 0 from one 2 clocks after; f 3 was not built. | 3 runs | BV-14 §7, §11.6 | VO-J-166 | Not exact |
| ☐ | EF-379 | SETSCP with D[6] = 0 left GETSCP returning the previous bytes for 2,000 clocks; D[6] = 1 tracked the change. | 3 runs | BV-14 §7, §11.7 | VO-J-166 | — |
| ☐ | EF-380 | A SINC2 Goertzel command after a SINC1 command ran its first clock in SINC2 with its own term, at N2 = 4 and 7, X and Y (4 of 4 cells). | 3 runs | BV-14 §8, §11.8 | VO-J-168 | — |

### 1.6 Printed-only arms (file only if the arbiter accepts a printed, unclassed reading; Q4)

| ☐ | EF | Claim | Strength | Rests on | VO | Note |
|---|---|---|---|---|---|---|
| ☐ | EF-381 | RDPIN Z on an async-TX pin is the shifter. It holds the written word, then rotates right one place every 8 clocks (the LSB re-entering at bit 31) for 8 changes, and a 1 enters at the ninth change. The ninth change first reads at the clock busy first reads clear. Shown for $55 and $AA. | re-run 4, 3 runs alike, run 1 printed | RERUN-4 §3 arm Z, §3.2 | VO-J-149 | The rig names no class. Grounds F-748 if filed. |
| ☐ | EF-382 | C reads 0 in 16 of 16 RDPIN and RQPIN reads in SINC2 sampling, SINC2 filtering and SINC3 at GIO and VIO. In raw mode Z[31] = 1 in some reads while C = 0. | re-run 4 | RERUN-4 §4 arm C, §4.2; second read (PRINTED only, R4-U8) | VO-J-156 | Raw rows differ between runs (run 1 only usable). Grounds F-749 if filed. |

### 1.7 Not filed, and why

Arms voided by either reader:
- BV-02 G, Group A: the write-event leg failed (BV-02 §8; second read). Replaced by EF-289/290.
- BV-04a R, Group A: the + leg failed (BV-04a §6, §9). Replaced by EF-303/304.
- BV-05 A2 RF and RFP: the − leg failed. These are erratum controls (BV-05-rerun2 §3; rerun3 §1, §10).
- BV-05 A2 WF: the second reader voids it for VO-J-063 because it sits inside the E7 window (rerun3 second read §6). So
  rerun3 §11 candidate 3 (E7 writes) and candidate 2 (E7 reads, which rests on RF/RFP) are **not filed**. If wanted,
  route them to E7 as controls, not as EFs.
- BV-10 C2 knee, Group A (BV-10-second-read §VOID). Replaced by EF-349.
- BV-11 V: VOID (RERUN-4 §3; second read). BV-11 Group A, re-run 2 and re-run 3: no data.
- BV-12 Group A, re-run 2, re-run 3: no data. BV-08 Group A and re-run 2: no data.
- BV-13 TS and TD, Group A: VOID. Replaced by EF-361/362.
- BV-15 TH PS, PD, PC, Group B: VOID; already re-filed as EF-258/259.

Not candidates at the registered strength:
- BV-02b H: INCONCLUSIVE (BV-02b §7; the first reader leaves a narrower claim to the arbiter, see Q7).
- BV-05 A2 WFB, WFG, RFB, RFG: INCONCLUSIVE. VO-J-063's loaded half has no claim (rerun3 §11.4).
- BV-09 E result-register survival: printed, outside every class. It goes to VO-J-177 (Section 3.3).

---

## 2. Supersessions and narrowings

### 2.1 Supersession
- [x] **EF-255 → `superseded → EF-277`** in EF-INDEX (filed 2026-12-16 as `superseded → EF-276`). Repoint VO-J-169's `DONE → EF-255` to EF-277 (done: EF-276). Source:
  BV-15-rerun2 §2.5, §8.1, and the second read §1.

### 2.2 Narrowings of EF-252, EF-253 and EF-257 ("REF audit notes")

**Source problem, see Q1.** The named "REF audit notes" and "the reference audit" are not in the repo. The only
traces are:
- the BV-15 program header (`tests/test-bv-15-pad-analog-jumpered.spin2:118-130`);
- `rig-review/BV-15.md:1191`;
- `/tmp/claude-1000/s/525132025012/scratchpad/ref/other_arms.py` and `sn_cal.py` (scratch, not durable).

The three lines below were reconstructed from `other_arms.py`'s output on log 160516 and from BV-15-rerun2 §5.
**Label each as reconstructed** until the arbiter confirms the source. Each goes in the EF-INDEX Notes as
`partly superseded → EF-280`, or as a narrowing note if the arbiter prefers.

- [x] **EF-253 (Ro deviation).** (Filed 2026-12-16 as the EF-INDEX note on EF-253, using the ruling Q1 / `BV-15-REF-AUDIT.md` figures: −1.47 to +2.56 % under the ZERO reading, a sensitivity; the ±25 % class is unaffected. The reconstruction below is replaced by it.) The Ro deviations are in the pad-path frame, with zero at GIO. They are not an
  accuracy figure. Re-referenced to the DAC's own zero, the down-pull figures move:
  - 990R: −1.1 % → −0.3 %;
  - 600R: −0.2..−0.4 % → +0.6..+0.7 %;
  - 124R: +0.8..+1.0 % → +1.2..+1.4 %;
  - 75R: → +1.5..+2.6 %.

  Up-pull figures are unchanged. Re-referencing both ends gives nonsense for the 2 V modes, so "deviation from
  nominal" holds only in the frame stated. The third load widens the pooled high end to +2.27 % (EF-280).
- [x] **EF-257 (ST lent codes).** (Filed 2026-12-16 as the EF-INDEX note on EF-257, using the audit's figures: ODN 0.60 to 0.605 at 100x; the calibrated 10x null 127.500 is 0.520 above 127 and 0.480 below 128, a tie.) "P2's null code (127/128)" means the rounded raw-32,768 nulls. Against the
  calibrated null (EF-277), 127 is 0.52 code below and 128 is 0.48 code above (BV-15-rerun2-second-read §6: lent 128
  sits 0.5 code above 127.5). "Null's density" means the bitstream density at the lent code (ODN 0.49 at 10x, 0.60 at
  100x). Third load: 10x ran at 128, a different condition (BV-15-rerun2 §5.4).
- [ ] **EF-252 (DO). RULING WITHDRAWN 2026-12-16 for lack of support: not filed.** The reference audit (`BV-15-REF-AUDIT.md`) found no script that computes a DO figure and no printed resolution of about 1,000 ppm, so the ruled narrowing of EF-252 has no source. EF-252 carries only "extended by EF-279" in EF-INDEX. d0 and d2 are each in their own pin's GIO..VIO frame (P0 G 11,346 / V 54,615; P2 11,697 /
  54,322). **The source for this narrowing was not found**: these figures come only from the scratch script. Hold it
  until Q1 is answered. The third load (DO d0 393,096–393,368) stays inside EF-252's class (§5.2).

### 2.3 Pin-void entries (results taken on P32+, pins this board does not break out)

Each void entry becomes `superseded → EF-NNN` in EF-INDEX. Each partly void entry gets an EF-INDEX Note
`partly superseded → EF-NNN`, or `narrowed:` where there is no replacement. Then repoint every VO row that cites it
(grep VERIFICATION-OPPORTUNITIES.md for each ID) and every register F-entry (Section 4.2).

| ☐ | Entry (ledger line) | Was | Action | New pins / constants |
|---|---|---|---|---|
| ☐ | EF-012 (:265) | void | superseded → EF-262 | P4; 200 / 0 identical |
| ☐ | EF-013 (:270) | void | superseded → EF-263 | P4; 0 / 200 identical |
| ☐ | EF-014 (:275) | void | superseded → EF-264 | P4; **65,542** (was 65,534) |
| ☐ | EF-015 (:280) | void | superseded → EF-265 | P4/P5; Z1 **99,949,008** (was …010), Z2 identical |
| ☐ | EF-019 (:323) | void | superseded → EF-266 | (a) P4–P7, 1,580 ×4, T 2,000 identical; (b) P4/P5, gaps **+16**: 1,600 / 1,600 / 1,608 / 1,616 |
| ☐ | EF-095 (:1730) | void | superseded → EF-267 | **restated for INA, base P16, group %010**; all three clauses (4P/8P/16P ceiling, nibble order, N + 1 skew); engagement 41 |
| ☐ | EF-225 (:3546) | void | superseded → EF-270 | P4–P7, INA, base P4 |
| ☐ | EF-226 (:3585) | void | superseded → EF-271 | same |
| ☐ | EF-227 (:3606) | void | superseded → EF-272 **PENDING** (2.4) | same |
| ☐ | EF-244 (:4021) | void | superseded → EF-273 | same |
| ☐ | EF-245 (:4048) | void | superseded → EF-274 | same |
| ☐ | EF-246 (:4073) | void | superseded → EF-275 | same |
| ☐ | EF-011 (:253) | partly | partly superseded → EF-261 | test60..63 on P4, identical. **test4 (transition) stays void, no re-run** (RERUN-C §1; Q2) |
| ☐ | EF-105 (:1924) | partly | partly superseded → EF-268 | capture clause on P16..P31 (groups %010/%011); "Bases P32..P47 only" → "P16..P31 only"; plain/smart clauses stand |
| ☐ | EF-138 (:2285) | partly | partly superseded → EF-269 | WRPIN/WXPIN/WYPIN/AKPIN arms on P16–P23 (20/20); DIRx..BITx arms (P0–P7) stand |
| ☐ | EF-247 (:4097) | partly | partly superseded → EF-276 | P4–P7 frames; δ 6 in 1,792 of 1,792; SRC = REF on 4,120 of 4,120 |
| ☐ | EF-193 (:3004) | partly | **narrowed, no re-run** | Stands for the INA arms on P0/P1. The INB arms (PA7, PA8, PA10 on P32) are **not bench-verified**; the upper port is trusted hardware. |
| ☐ | EF-203 (:3134) | partly | **narrowed, no re-run** | The two constants `$0000_01F8`, `$4000_0200` and "not INA" stand. "Not the INB value" is **not bench-verified** (the INB state came from undriven or driven P32+ pins). See Q3 for EF-202. |
| ☐ | EF-228 (:3625) | partly | **narrowed, no re-run** | Stands for the P0..P7 lanes: `%101` lanes 24..31, `%110` lanes 16..23, `%111` lanes 8..15. Not bench-verified: `%101` P40..P47 in lanes 0..7, and the 1-pin `%101` P(40 + offset) clause. The `%110`/`%111` 1-pin negatives (offsets 0..7 not P0..P7) stand. |

Also check: EF-202 (:3121). Its applicability says P0–P7 and P40–P47 were driven. It is not on the arbiter's
list, and rig-review RERUN-C:85 says EF-202/203 "stand"; Q3.

### 2.4 EF-227 / EF-272: both forms (operator's power-cycle answer pending)
- [x] **Form A (FILED 2026-12-16 as EF-382: the operator confirmed the board was power-cycled; EF-227 is `superseded → EF-382`) (the operator confirms re-run 4's pn load was the first command after a power-cycle):** "At the
  start of the program after a power-cycle, the flash image's run, a loader reset and a RAM load, the four filters
  equal the Table 30 words set explicitly: 19 of 19 cells; filt0 and filt1 also equal the model independently."
  Keep RERUN-4 U-2: the flash image's effect on the filters is not shown.
- [-] **Form B (no confirmation) — not used, Form A was filed:** "At the start of this program, after the load sequence in the log (a flash-image
  banner, a loader reset, a RAM load; preceded in the session by re-run C's pn, whose RESTORE wrote the Table 30
  words), the four filters equal the Table 30 words: 19 of 19 cells. Whether this is the power-up state is not
  shown."
- Source: RERUN-4 §1.1 ("Validity of 'as found'") and §1.5; RERUN-4-second-read "pn".

---

## 3. VO table

### 3.1 Flip to DONE (same commit as the EF)

| ☐ | Row | → | Note for the cell |
|---|---|---|---|
| ☐ | VO-J-089 | EF-281 | event-number order |
| ☐ | VO-J-090 | EF-282 | longs; CP-031 agrees |
| ☐ | VO-J-091 | EF-331 (EF-332, EF-333) | design ran Y = 8 and 10 fresh-cog runs with a flag anchor, not Y = 1,000 (BV-07 §6) |
| ☐ | VO-J-092 | EF-356 | raw mode Y mod 512 |
| ☐ | VO-J-093 | EF-340 | frame 0, Y 0: 3 highs |
| ☐ | VO-J-094 | EF-305 | LINEAR |
| ☐ | VO-J-096 | EF-334 | grid rel 65 + nX; base period 100 not run |
| ☐ | VO-J-098 | EF-283, EF-284 | — |
| ☐ | VO-J-099 | EF-285 | — |
| ☐ | VO-J-100 | EF-286 | — |
| ☐ | VO-J-101 | EF-287 | — |
| ☐ | VO-J-102 | EF-288 | — |
| ☐ | VO-J-103 | EF-289, EF-290 | re-run 2 |
| ☐ | VO-J-104 | EF-291 | — |
| ☐ | VO-J-105 | EF-292 | — |
| ☐ | VO-J-106 | EF-293 | — |
| ☐ | VO-J-108 | EF-301, EF-302 | re-run 3, five pairs |
| ☐ | VO-J-109 … VO-J-114 | EF-297, 298, 299, 300, 295, 296 (in row order 109, 110, 111, 112, 113, 114) | — |
| ☐ | VO-J-115 | EF-306 | — |
| ☐ | VO-J-116 | EF-311, 312, 313, 318 | — |
| ☐ | VO-J-117 | EF-316, 317 | — |
| ☐ | VO-J-118 | EF-319 | — |
| ☐ | VO-J-119 | EF-310 | — |
| ☐ | VO-J-120 | EF-307 | — |
| ☐ | VO-J-121 | EF-303, 304 | re-run 3 |
| ☐ | VO-J-122 | EF-308 | — |
| ☐ | VO-J-123 | EF-314 | — |
| ☐ | VO-J-124 | EF-315 | — |
| ☐ | VO-J-125 | EF-309 | — |
| ☐ | VO-J-126, 127, 128 | EF-321, 323, 322 | — |
| ☐ | VO-J-129 | EF-324, 325 | — |
| ☐ | VO-J-130 | EF-326 | — |
| ☐ | VO-J-131 | EF-327 | — |
| ☐ | VO-J-132 | EF-328, 329, 330 | — |
| ☐ | VO-J-133 … VO-J-138 | EF-335, 336, 337 (135 and 136), 338, 339 | — |
| ☐ | VO-J-139 | EF-346 | survival → VO-J-177 |
| ☐ | VO-J-140 | EF-345 | — |
| ☐ | VO-J-141 | EF-341 | — |
| ☐ | VO-J-142 | EF-342 | NCO frequency only (BV-09-rerun2 §6) |
| ☐ | VO-J-143 | EF-343, 344 | — |
| ☐ | VO-J-144 … VO-J-148 | EF-347, 351, 348/349/350, 352, 353 (rows 144, 145, 146, 147, 148) | — |
| ☐ | VO-J-150 | EF-355 | — |
| ☐ | VO-J-152 | EF-360 | VO-X-002 stays open |
| ☐ | VO-J-153 | EF-358 | — |
| ☐ | VO-J-154 | EF-359 | — |
| ☐ | VO-J-155 | EF-357 | — |
| ☐ | VO-J-157 … VO-J-163 | EF-361/362, 363, 365, 364, 366/367, 368/369, 370/371/372 (rows 157, 158, 159, 160, 161, 162, 163) | — |
| ☐ | VO-J-164 … VO-J-168 | EF-373/374, 375, 378/379, 376/377, 380 | **after Q5** |
| ☐ | VO-J-176 | EF-278, EF-279 | — |
| ☐ | VO-J-169 | repoint EF-255 → EF-277 | (2.1) |
| ☐ | VO-J-005 | repoint EF-095 → EF-267, arm B EF-105 → EF-268 | restate pins (3.4) |
| ☐ | VO-J-086 | repoint EF-225..227, 244..247 → EF-270..276; EF-228 narrowed | restate pins (3.4) |
| ☐ | VO-J-149, VO-J-156 | EF-381, EF-382 | **only if Q4 is yes** |

### 3.2 Stays open (with reason)

| ☐ | Row | Reason | Source |
|---|---|---|---|
| ☐ | VO-J-063 | The loaded half has no claim: WFB, WFG, RFB, RFG are INCONCLUSIVE (the load never stretched the access), and WF, RF, RFP sit in the E7 window or are VOID. Unloaded half: partial, EF-320. Status "RUN, PARTIAL → EF-320 (unloaded, parts ≥ 9 clocks apart excluded); loaded half needs a FIFO pulled during the access." | BV-05-rerun3 §3, §11.4; second read §6 |
| ☐ | VO-J-095 | The arm answers in the cog issue frame, not on the pin (Lr and the output stage are unmeasured). The hint is neither supported nor refuted. Note EF-354 in the cell. | RERUN-4 §3 arm B; second read (R4-U1) |
| ☐ | VO-J-097 | The hand-off is not observable, so 52 vs 55 is not separated; E-099 and F-740 stay. Note EF-294 (58 after the QMUL's end). Arbiter may instead flip it with that note (Q8). | BV-03 §10.1, §12 |
| ☐ | VO-J-107 | BV-02b H is INCONCLUSIVE (kind 5 TRAP). | BV-02b §3, §7 |
| ☐ | VO-J-151 | BV-11 arm V is VOID. | RERUN-4 §3 arm V |
| ☐ | VO-J-175 | Other load paths; BV-02 F speaks for serial RAM `-d` only. | BV-02 §2 |
| ☐ | VO-X-002 | External-voltage pin spread; EF-360 is on-chip counts. | RERUN-4 §4 SP |
| ☐ | VO-J-149, VO-J-156 | Open unless Q4 is yes (printed only). | — |
| ☐ | VO-J-164 … VO-J-168 | Open until Q5. | — |

### 3.3 New rows

| ☐ | Row | Question | Origin |
|---|---|---|---|
| ☐ | VO-J-177 | Does a smart pin's result register survive DIRL, WRPIN #0, a cog stop and a new cog's start, and does a value written by WXPIN with DIR high in repository mode survive DIRL and a mode change until an event? Seen in 4 of 4 rows with four distinct values. PINCLEAR, a power cycle, a long pause, other modes and other pins were not tested. Bare board, P8; design so the predecessor's final value is read on every row and every run is printed. | BV-09-rerun2 §3 (E survival), §5.1, §7.7 |
| ☐ | VO-J-178 | Does POLLCTn (and GETBRK WC) clear the CT event flag it reads? POLLCT1 read 1 twice after a WAITCT1 event (BV-02 F, 2 loads). A second GETBRK equalled the first in all 50 phases (BV-01). | BV-02 §12.2; BV-02-rerun2 §3; BV-01 §7 |
| ☐ | VO-J-179 | Are an ADC filter's integrators cleared by DIRL, WRPIN #0 or a fresh cog? The first report after a restart differs from the previous start's; the only small one is the first use of P8 after a power-cycle. | RERUN-4 §4 arm S, U-3 |

Candidates to the punch list rather than rows (the arbiter decides):
- the period + 5 first-window offset (RERUN-4 U-6);
- BV-04a R's 32-k period and window shift (BV-04a-rerun3 §9).

### 3.4 Stale cells to correct (cell text, not status)

| ☐ | Row (line) | Cell says | Should say | Source |
|---|---|---|---|---|
| ☐ | VO-J-148 (:201) | "Pins P32 and P33 on the bench" | P8 and P9 (re-run 2; P12 under test, P13/P15 stimuli) | BV-10-rerun2 §6 |
| ☐ | VO-J-152 (:205) | "P0 to P15 and P32 to P47" | P4–P15 (arm SP) | RERUN-4 §4 |
| ☐ | VO-J-153 (:206) | P32–P39 | P4/P5 (arm D) | RERUN-4 §4 |
| ☐ | VO-J-154 (:207) | P36 | P8 (arm S). The design's A = OUT constant input is gated by DIR (EF-278); the cell should say so. | RERUN-4 §4; BV-15-rerun2 §3.4 |
| ☐ | VO-J-155 (:208) | P32–P39 | F/L on P4; CAP-T on P10 | RERUN-4 §4 |
| ☐ | VO-J-156 (:209) | P32–P39 | arm C pins as run (P4–P15 range; check the program) | RERUN-4 §4 |
| ☐ | VO-J-157 … VO-J-163 (:210-216) | "P40 to P47", "P42 and P43", "P44", "P46 and P47"; VO-J-160 "TESTB INB" | P4–P11 with P15 read; VO-J-160 TESTB **INA** | BV-13-rerun2 §6 |
| ☐ | VO-J-164 … VO-J-168 (:217-221) | **check**: may name a P0–P7 capture differently from what ran | BV-14 ran P0..P7 | BV-14 §1 |
| ☐ | VO-J-139 (:192) | "RDPIN read at steps through a period" | the program reads at fixed distances from the poll's IN rise | BV-09-rerun2 §6 |
| ☐ | VO-J-095 (:148) | design "poll RDPIN WC every clock in a REP loop … 10 bytes" | as run: a sweep of the RDPIN issue offset k against the WYPIN, one word ($55, $AA, 9-bit), 3 runs | RERUN-4 §3 |
| ☐ | VO-J-005 (:51) "pin lists" | "the rig above uses P8–P15, outside the bench's free pins"; "runs on P32–P47"; "Arm B DONE → EF-105 (… on P32..P47)" | P8–P15 are now free pins; the reduced rig ran on **P16–P31, group %010**; arm B on bases P16..P30 (EF-268). See Q9. | RERUN-4 §2.3; RERUN-C §6 |
| ☐ | VO-J-086 (:139) | "Pins P0–P7 and P32–P47 only" | N1 re-runs on P4–P7 (CERT P4–P15); N4 (EF-228) P0..P7 lanes only | RERUN-4 §1 |
| ☐ | VO-J-176 (:229) | "BV-12's A = OUT rows reading 0 on all 32 pins with OUT high (`headless_261215-160419` L120-L121; the DIR state of those rows was not read for this row)" | "BV-12 (Group A): no data (its block-read defect gave every arm pin 0)" | arbiter's list |

---

## 4. Corrections register (F-entries)

Next free: **F-742**. Existing entries touched: F-736, F-737, F-738, F-740 (VO-driven); F-664, F-685, F-689, F-701,
F-702, F-703 (pin-void). F-739 and F-741 are untouched. The batch is held (v1.26.1), so every entry is decided into
the held batch.

### 4.1 New F-entries

| ☐ | F | Served file:line (verified read-only 2026-12-16) | Evidence | One-line fix |
|---|---|---|---|---|
| ☐ | F-742 | `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml:21-22`, `:62` ("replaces it with the value in Y[13:0]"); `architecture/smart_pins.yaml:561`, `:645`; `language/pasm2/wypin.yaml:44-45`. Not measured, list as inference: `smart-pin-11001-adc-external-clock.yaml:17`, `:31`, `:168`. Attributed quote, stays: `application-notes/p2an001-single-pin-instrumentation-adc.yaml:105`. Unaffected (filtering mode): `p2an003…:131`. | EF-356 (against SD:4387) | Add: "in raw bitstream mode (X[5:4] = %11) the period is Y mod 512 (Y = 0 and 512 both give 512), measured at 8 values to 16,383; SINC3 at 320 as stated". |
| ☐ | F-743 | `architecture/smart-pins/smart-pin-00111-nco-duty.yaml:26` ("During reset (DIR=0), Z is set to zero"); `architecture/smart_pins.yaml:476` ("Z set to zero") | EF-338 (against SD:4031) | Add: "DIRL on a running pin kept Z[31:16] (one X, Y, phase); Parallax's documents say Z is set to zero". Cross-ref F-707. Also raise a SOURCE-ERRATA candidate for SD:4031. |
| ☐ | F-744 | `architecture/smart-pins/smart-pin-01001-pwm-sawtooth.yaml:77` ("Y=0 produces constant low output") | EF-340 (against SD:4065) | Scope note: "with a frame count of 0, Y = 0 still gave 3 highs in 3 frames; with frame 8 none". Triangle `:78` was not tested and stays. |
| ☐ | F-745 | `language/pasm2/getptr.yaml:20`, `language/pasm2/rfvar.yaml:37`, `language/pasm2/rfvars.yaml:35` ("next unread byte") | EF-305, EF-306 | Add: "after a block wrap GETPTR keeps counting linearly (B + bytes read), not the wrapped address". |
| ☐ | F-746 | `language/spin2/symbols/spin2-builtin-symbols-complete.yaml:200-211` (`P_OUTBIT_A`, "Select OUT bit for A input") and `:920-931` (`P_OUTBIT_B`); `language/pasm2/wrpin.yaml:58-60`, `:68`; `architecture/smart_pins.yaml:197`, `:277`, `:329`; `architecture/io_pin_timing.yaml:118-119`, `:126`; `architecture/streamer/pin-capture.yaml:82`; `application-notes/p2an004…yaml:108`. Lines `:277`, `pin-capture:82` and `p2an004:108` come from VO-J-176's list and were not reopened. | EF-278, EF-279 | Add the DIR condition: "the selector reads this pin's OUT AND DIR (per cog, ORed over cogs; P1–P3, Pin Logic/Schmitt, one board), not OUT alone". |
| ☐ | F-747 | `application-notes/p2an001-single-pin-instrumentation-adc.yaml:100` ("The pin-to-pin spread is unknown") | EF-360 | Scope: "the on-chip GIO/VIO references differ pin to pin by up to 6.0 % / 4.7 % of span (counts); the external-voltage spread is unknown (VO-X-002)". |
| ☐ | F-748 *(only if EF-381)* | `architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml:36-37` ("Not documented: the Z register in this mode") | EF-381 | Fill: "Z is the shifter" (one bit period, 8-bit word). `:44` "C = 0 means the transmission has completed" is consistent with EF-354 (issue frame); no change. |
| ☐ | F-749 *(only if EF-382)* | `architecture/smart_pins.yaml:463` ("Not documented: which of the two C is in most other modes") | EF-382 | Fill for `%11000` sampling and filtering: C read 0. Raw mode: C is not Z[31]. |

### 4.2 Updates to existing F-entries (rewrite in place)

| ☐ | F | Served file:line | Evidence | Update |
|---|---|---|---|---|
| ☐ | F-736 | `language/pasm2/getbrk.yaml:46-47` (D[03] = CT1, D[01] = CT3), verified | EF-281 | "Mark unknown until VO-J-089" → the bench answers G-050 for the event-number half. Fix: D[01] = CT1, D[02] = CT2, D[03] = CT3. |
| ☐ | F-737 | `architecture/smart-pins/smart-pin-00100-pulse-cycle-output.yaml:27`, `:84`, `:90` ("0-0-1"), verified | EF-331 | Fix: "1-0-0" at X = `$0002_0003` (this X; the rule SD:3972/3974 holds, the example SD:3980 does not). |
| ☐ | F-738 | `language/pasm2/loc.yaml:14-15` ("A counts longs in cog"), verified; `concepts/branch_addressing.yaml:82-86` | EF-282 | The served unit is confirmed on silicon. Fix: cite EF-282 beside CP-031; no wording change. |
| ☐ | F-740 | 72 lines, canonically `architecture/cordic.yaml:22`, `:27` | EF-294 | Not resolved: the bench gives 58 clocks after the QMUL's end (= EF-053), not the hand-off. Record EF-294; the entry stays held. |
| ☐ | F-702 | `architecture/smart_pins.yaml:235` ("37 clocks", "Not documented: the lag for filt1..3, for any other tap") and `architecture/streamer/pin-capture.yaml:186-187`, both verified; `:172` (scope) | EF-270 … EF-276, EF-267 (replacing void EF-225..227, 244..247, 095) | Re-ground the proposed correction on the new IDs. Widen `pin-capture.yaml:172` to "also base P16, group %010" (RERUN-4 §5.5). Add the re-run values 35/37/41 to the 34..41 band. |
| ☐ | F-703 | `architecture/streamer/pin-selection.yaml:54-64`, `:96-98`; `pin-capture.yaml:101`, `:176` | EF-228 narrowed (2.3) | Proposed correction keeps the P0..P7 lanes only. Drop the `%101` lanes 0..7 and the 1-pin `%101` P(40 + offset) clause, or mark them "not bench-verified (upper port)". |
| ☐ | F-685 | `setpat.yaml:16-17`, `pollpat.yaml:10-13`, `waitpat.yaml:26-30`, `event_system.yaml:283-286`, `event_interrupt_config.yaml:127` | EF-193 narrowed | Proposed correction says "INA" (measured); INB rests on the Silicon Doc, not the bench. |
| ☐ | F-689 | `wrlong.yaml:20`, `concepts/setq_block_ops.yaml:16-17`, `:229`, `idioms/hub-memory.yaml:92-93`, `debug_interrupt.yaml:350` | EF-202, EF-203 (narrowed) | **Already covers wrlong/setq_block_ops against EF-202; no new F.** Drop "not INB" from the EF-203 clause. If Q3 makes EF-202 partly void, drop the DIRB/OUTB pair from the "six registers" too. |
| ☐ | F-664 | 44 span pages (88 lines) | EF-138 → EF-269 | Re-ground the WRPIN/WXPIN/WYPIN/AKPIN part on EF-269 (P16–P23); no wording change. |
| ☐ | F-701 | `pinclear.yaml:18`, `:31`, `smart_pins.yaml:37-38` … | EF-012 → EF-262 | Re-cite EF-262 (P4); no wording change. |

Not an F-entry: async-TX `:44` (consistent), BV-11 arm B. Served-line class searches were done only for the items
above. The other ~100 new EFs have no class search yet (Section NOT CHECKED of the report).

---

## 5. Unexplained findings (for the findings list or the punch list; not chased)

| ☐ | # | Finding | Source |
|---|---|---|---|
| ☐ | U1 | A second `GETBRK D WC` read equals the first in all 50 phases: the read did not clear the CT bits. | BV-01 §7 |
| ☐ | U2 | POLLCT1 reads 1, 1 twice after a WAITCT1 event (not cleared), 2 loads. | BV-02 §12.2; second read §11.1; rerun2 §3 |
| ☐ | U3 | Cog 0's CT1 EVENT count: 872,819 then 806,112 clocks between loads. | BV-02-rerun2 §3, §13 |
| ☐ | U4 | WAITINT's "waited" figure (22) is read after the ISR returned, so the header's description does not hold. | BV-02 §6, §12.4; second read §11.2 |
| ☐ | U5 | Where SETQ2 + RDBYTE/RDWORD data went. | BV-02 §10 |
| ☐ | U6 | After LUT $3FF the path reached a stack return (kind 5 TRAP) within about 66 clocks, not via $000 or $200. | BV-02b §3, §6 |
| ☐ | U7 | The QMUL's own length is 7 / 6 / 8 clocks across three loads. | BV-03-rerun3 §11.1 |
| ☐ | U8 | Explicit cog 3 started with C = 1. LOCKNEW's failure D = $F, the same as COGINIT's failure. Unwritten zeros in the holder/query rows. | BV-03 §11 |
| ☐ | U9 | BV-04a R: the delay window moved by 8 k between loads, the period is 32 k, and k 0..7 are not delayed though the FIFO is filling. The block excess is 80 at phases 4..7, above EF-143's 48..72. | BV-04a-rerun3 §9; second read §4 |
| ☐ | U10 | GETPTR after leaving hub code = the leaving branch + 8; Q's 6-clock gap; S boundary 20 against FIFO depth 19. | BV-04b §7 |
| ☐ | U11 | BV-05 A2 RF: after the write, the second part reads the long at X, never X + 4 (23 of 23). WF: stretch 7 at six phases, MIXED only at CT phases 1..7. RF e − s is 0 at s mod 8 = 5, 6. W/R m = 0 edges are offset +8 / −3 from a single access. The RF + leg read MIXED at trial 1. | BV-05-rerun3 §8; second read §4 |
| ☐ | U12 | BV-06 F: the flat 12 (arm dt − ts) over w = 16..48. Z3 `$C000_0000` gives the same D as `$4000_0000`. | BV-06 §8 |
| ☐ | U13 | BV-08: NCO G shows the old period 0 of 96. Sawtooth S01 counts 7 highs on 3 frames. waitms(1) = 200,144 CT. The I lags 5, 5, 1, 5 differ by mode. | BV-08-rerun3 §13; second read §4 |
| ☐ | U14 | BV-09: a −5 acknowledge-fall constant in arms C and D; the 537 "no fall" sentinel; pulse Z = 0 after its event. | BV-09-rerun2 §5 |
| ☐ | U15 | BV-10: z1 prints 1348 at frame 1350. X 32's period is 33. | BV-10-rerun2 §5 |
| ☐ | U16 | BV-11 V: the receiver's Z bits 23..0 vary between runs and rows. | RERUN-4 §6 U-1; second read |
| ☐ | U17 | The "Hi! from FLASH" image runs before every download; its effect on filters and pins is unknown. **Operator.** | RERUN-4 §6 U-2 |
| ☐ | U18 | ADC integrators carried across restart (→ VO-J-179). | RERUN-4 §6 U-3 |
| ☐ | U19 | Undriven pad reads 1 in cog 0 and 0 in the engine after a drive low (pre-charge). | RERUN-4 §6 U-4; second read R4-U5 |
| ☐ | U20 | First windows end at period + 5 after DIRH in two frames (37 for 32, 69 for 64). | RERUN-4 §6 U-6 |
| ☐ | U21 | BV-11 pad-to-Z delay 4 or 12. A WRPIN does not move P5's knee. In raw mode C = 0 while Z[31] = 1. | RERUN-4-second-read R4-U1, R4-U6, R4-U8 |
| ☐ | U22 | test73 gaps +16 against the ledger. INA reads all ones. test73 IN = 0 after prime. test72 offset 1,580 vs 1,500 (Spin2 call-gap hypothesis). Poll timing. | RERUN-C §10 U-2, U-3; RERUN-C-second-read U2–U5 |
| ☐ | U23 | BV-13: P15 (never driven) reads 1. D2 126..128 is below the ledger's 129..133. The Adj > $80 knee is 3 after Adj Logic. O2's undriven P10 reads 0. | BV-13-rerun2 §5 |
| ☐ | U24 | BV-15: the R1→R2 shifts (DO d0, 600R full scale, AR 100x Rx) persist in the third load. | BV-15-rerun2 §5.1-5.3 |
| ☐ | U25 | BV-12 arm C raw mode: the rows differ between runs (run 1 only usable), and Z[31] = 1 in some reads while C = 0 (Q4). | RERUN-4 §4 arm C, R4-U8 |

Closed, do not list: RERUN-C U-1 (gate O undetermined) is closed by re-run 4 (RERUN-4-second-read R4-U9).

Rig or host, punch list only:
- host stamps of 89–97 ms for a 100 ms CT wait (BV-08-rerun3 §13.3; several second reads);
- the BV-08/11/12 hub overwrite (resolved as the read form: BV-12-rerun3).

### 5.1 Decisions (2026-12-16, «#542»)

Each U is decided here; this list supersedes the ☐ column above. The facts behind each decision (source line, served
dependency, coverage) were gathered by a read-only survey and checked against the ledger and the VO register. A U goes
to a VO row when a served line or code depends on it; it is dropped when the ledger already records it with its
conditions and nothing served rests on it; rig, program-text and operator matters go where those live.

| U | Decision | Reason |
|---|---|---|
| U1 | **VO-J-178** (open) | Same question, its GETBRK half. |
| U2 | **VO-J-178** (open) | Same question; the served `pollct1.yaml:13` says POLLCT1 clears the flag. |
| U3 | Dropped | Both counts are in EF-287's heading. The CT1 target is a load residue (EF-287 cannot say who set it), so the wait length follows when the load ended; nothing served states a figure. The residue's source is VO-J-175. |
| U4 | §6 (6.12) | Program-header text. EF-285's Coverage already carries the second reader's narrower wording; the chip reading does not depend on it. |
| U5 | Dropped | EF-291 records that the block form writes nothing to the LUT and that the destination was not measured; no served line or idiom uses SETQ2 with RDBYTE/RDWORD. |
| U6 | **VO-J-107** (open) | Same question; the Q7 ruling dropped the narrower claim. |
| U7 | Dropped | 6, 7 and 8 lie in the documented 2…9 (`qmul.yaml:8`) and move with the load's hub phase, as EF-293 records. |
| U8 | **VO-J-183**, **VO-J-184**; (c) dropped | (a) and (b) are those rows' questions (F-750, F-751). (c) is a log-reading hazard, recorded in EF-299. |
| U9 | Dropped | Not a disagreement (the source's own word): EF-143's start is uncontrolled against the FIFO, EF-302's is 32 + k after the XINIT, and each entry states its condition. Neither figure is served; the window move between loads followed an engine change. |
| U10 | Dropped | EF-310, EF-313 and EF-314 record all three; nothing in the ledger conflicts, and the served FIFO lines are not contradicted. |
| U11 | **VO-J-063** (open, its loaded half) | All five are readings of the loaded rig the row's status already calls inconclusive; they go with that half's next design. |
| U12 | Dropped | EF-325 and EF-329 record both as printed, not explained; the served SETXFRQ domain ends at `$8000_0000`. |
| U13 | (i) dropped; (ii) **VO-J-188**; (iii) dropped; (iv) **VO-J-186** | (i) EF-336 records the NCO case at reduced strength. (iii) The host stamps are a host matter (punch list above); the 200,144-clock `waitms(1)` is the Spin2 call's own overhead and nothing served gives a figure. |
| U14 | −5 and 537 dropped; pulse Z → **VO-J-194** | −5 is EF-343's printed lane constant; 537 is the rig's no-fall sentinel. The pulse page says its Z is not documented (`smart-pin-00100-pulse-cycle-output.yaml:36`) and only a printed `$0000_0000` exists. |
| U15 | X 32 period → **VO-J-193**; z1 dropped | The served timeout rule says a new period of X clocks begins (`smart-pin-10010-time-x-a-events.yaml:34`); EF-350's printed sub-reading puts the next rise 33 after the first (cause not separated). The z1 print is undefined in its source. |
| U16 | **VO-J-151** (open) | Same question; the second reader asks for a redesigned − leg (compare Z >> 24) before any chip reading. |
| U17 | **Operator precondition for «#558»** — **resolved 2026-12-16 by the operator's statement** | The flash image's source is not in the repository (EF-382 records it). The follow-on bench either erases or replaces the flash image, or records what it does, before any filter or pin reading. *Resolved:* Stephen states the image is a Spin2 program that prints one DEBUG line ("hi" from flash) in a loop forever, with no pin I/O other than DEBUG; it is kept there on purpose, so that a crashed RAM program shows the flash boot, and its banner before each download shows both the flash boot and the RAM download working. It stays; EF-382's Relation line records the statement; the follow-on records each load's banner (follow-on plan §3). |
| U18 | **VO-J-179** (open) | Same question. |
| U19 | Dropped | An undriven pad's level is not defined behaviour; pre-charge is recorded (EF-231, EF-241). The two readers describe the engine's condition differently, which is a reason not to file it. |
| U20 | Dropped | EF-356, EF-357 and EF-367 each record period + 5 in their frames; nothing served states a first-window time. |
| U21 | R4-U1 → **VO-J-095** (open); R4-U6 dropped; R4-U8 → **VO-J-195** | R4-U1 is that row's question. R4-U6 is EF-357's printed sub-reading. R4-U8 is U25. |
| U22 | +16 and 1,580 dropped; INA ones dropped; IN-after-prime → §6 (6.13) | EF-266 records the +16 with the source's byte-code hypothesis and the 1,580; both are the rig's Spin2 poll timing, not served. INA all ones is undriven pins (as U19). The prime comment is program text. |
| U23 | Dropped | D2's counts: EF-368 records them below EF-221's, unexplained; neither count is served. The Adj knee: EF-362 records both knees. P15 and P10 are undriven (as U19). |
| U24 | Dropped | EF-260 and EF-279 record the R1-to-R2 shifts and their persistence; analog figures in nominal units on one wire, not served. |
| U25 | **VO-J-195** | The served C line for the ADC (`smart-pin-11000-adc-internal-clock.yaml:212`, `smart_pins.yaml:463`) stays not documented for raw mode (F-749 says nothing for it); the raw rows differ between runs, so a repeatable reading is owed. |

---

## 6. Stale program text

**Recommendation: no fix to a program whose log is filed.**
- The readers tied each log to its source by `git status` at the run's HEAD. A later edit breaks that tie.
- Any edit to a DEBUG string changes the binary, so the log no longer matches it.
- Instead, record the staleness in the EF's *How proven* line (for example "ARM TABLE line numbers stale; cite by
  function name").
- Fix the text only in the next version, if the program is run again.
- One exception: BV-14 (item 6.8).

| ☐ | # | Program | Stale text | Source | Fix now? |
|---|---|---|---|---|---|
| ☐ | 6.1 | BV-15 | ARM TABLE line numbers (the whole table) | rig-review/BV-15.md:1269 (n3) | No; note in EF-277..280 How proven |
| ☐ | 6.2 | BV-12 | FLUSH line (log L23, source L602) and the header's FLUSH item: true but stale as a diagnostic | BV-12-rerun3.md:56 | No; drop in the next version |
| ☐ | 6.3 | BV-08 | ARM TABLE stale (M4) | rig-review/BV-08.md:648, :714 | No; check at HEAD whether M4 was fixed before re-run 3 |
| ☐ | 6.4 | BV-11 | ARM TABLE stale (M4) | rig-review/BV-11.md:629, :693 (renumbered at :752) | Probably fixed; check |
| ☐ | 6.5 | BV-12 | ARM TABLE stale (M5) | rig-review/BV-12.md:504, :575 | No; check |
| ☐ | 6.6 | pj (setq-spans) | Header says masks are relative; DIRx..DRVx print absolute bits (TAKEN `$0000_0F00`) | rig-review/RERUN-C.md:143 (MINOR 1) | No; say "read the class, not the mask" in EF-269 |
| ☐ | 6.7 | vo-j-005r | The RIG FAIL message names gate A wrongly (re-run C). The header version string was fixed by re-run 4. | RERUN-C-second-read U6; RERUN-C §5; RERUN-4 U-5 | No |
| ☐ | 6.8 | BV-14 | No warning that the program drives P0 high and P2 low, which fights the fitted P0–P2 wire | BV-14 §1, §12.1 | **Yes, recommended**: a header caution, because the bench keeps the wire and a re-run would contend. It changes no DEBUG string. |
| ☐ | 6.9 | pn | Header DEBUG-data byte count not re-read | RERUN-4 U-5 (rig-review NIT 2) | No |
| ☐ | 6.10 | BV-09 | Header :289-291 "every row writes X and Y before its mode reads them" (Y is written after DIRH in C-NCO and E) | rig-review/BV-09.md:135 (n5) | No; check whether n5 was applied |
| ☐ | 6.11 | f361 | Arm names "P0 no worker", "P1 alive", "P2 stopped" read like pins | RERUN-C §6 (NIT 3) | No; note in EF-268 |
| ☐ | 6.12 | BV-02 | Header's "about 2 clocks" slack for WAITINT's waited figure: the GETCT ran after the ISR returned (U4) | BV-02 §6, §12.4; second read §11.2 | No; EF-285's Coverage carries it |
| ☐ | 6.13 | test73 | Source comment expects IN = 1 after the prime; the log reads 0 (U22) | RERUN-C-second-read U2–U5 | No; EF-266's Controls carry the reading |

---

## Operator and arbiter questions this plan depends on

1. **Q1:** Where are the "REF audit notes" / "the reference audit"? Only scratch scripts exist. Confirm the 2.2
   narrowings or supply the source; EF-252's narrowing is held until then.
2. **Q2:** EF-011 test4 (transition, P0/P1): is it void (readers: stays void until moved) or does it stand?
3. **Q3:** EF-202: partly void like EF-203 (DIRB/OUTB drove P40–P47), or standing (rig-review RERUN-C:85)?
4. **Q4:** File printed-only arms BV-11 Z (EF-381) and BV-12 C (EF-382)?
5. **Q5:** Was the P0–P2 wire off during Group A (BV-14, 16:04:25)?
6. **Q6:** OB (d) as its own post-hoc entry (EF-279), or folded into EF-278?
7. **Q7:** BV-02b H's narrow absence claim: drop, or file?
8. **Q8:** VO-J-097: stay open, or DONE → EF-294 with the "hand-off not observable" note?
9. **Q9:** "VO-J-095 pin lists": read as VO-J-005's pin lists (EF-095's row), or VO-J-095's design cell? Both are in
   3.4.
10. **Q10:** EF-227/EF-272 power-cycle statement (2.4).

## Arbiter rulings (2026-12-16)

- **Q1.** The source is the reference audit run on 2026-12-15, against the Group B log `headless_261215-160516`
  (scripts `sn_cal.py`, `other_arms.py`). Its record is written to `BV-15-REF-AUDIT.md` in this folder. Its
  narrowings are narrower than the reconstruction in 2.2, so they replace it:
  - **EF-253:** the range "−1.5..+2.0 %" depends on the zero reference. It reads −1.5..+2.6 % under the ZERO
    reading. That is a sensitivity, not a correction, and the ±25 % class is unaffected.
  - **EF-257:** "at the null's density" overstates. At 100x the density was 0.60, and the target is the rounded
    code; at 10x the lent code 127 against 128 is a tie.
  - **EF-252:** |d0 − d2| of 267–524 ppm is stated finer than the arm's ~1,000 ppm resolution.
  - The audit's other lines:
    - AR's nominal drives disagree by 5 %, and Rx agrees to 0.9 %.
    - TH is unaffected.
- **Q2.** The EF-011 `test4` clause **stands**. It is a historic run with the P0→P2 and P1→P3 jumpers documented as
  fitted, so the pins' attachment is known (pin survey, arm level). The readers' "stays void" means only that it
  was not re-run. The EF-261 note says so.
- **Q3.** EF-202 **stands**. Its claim reads registers and hub, not pins. Narrow only its INB control clause (INB
  bits 15:8 `$5A`, read on P40–P47, whose attachment is unknown) to "not bench-verified". The before/after
  register control carries the claim alone.
- **Q4.**
  - **EF-381 (BV-11 Z):** file it, with its strength stated as "post-hoc reading of printed values, no
    pre-registered class", as for OB (d). F-748 follows it.
  - **EF-382 (BV-12 C):** file the non-raw clause only (C = 0 in 16 of 16 reads). The raw-mode rows differ between
    runs and go to §5 as unexplained. F-749 is narrowed to match.
- **Q5.** Not an operator question, because attachment is decided from the record:
  - the Group A run sheet's step 4 says "No wires are fitted";
  - the runner printed the wire list at Group A's end (16:04:28);
  - Group B started at 16:05:15.

  **Then a check from the log, which decides:** BV-14 drives P0 high with P2 low (§1 caution). If the wire had been
  fitted, P2's lane would follow P0, or the two would contend. If any capture or TESTP shows P2 following P0
  where they were driven differently, every BV-14 arm that touches P0 or P2 is void. If none does, EF-373..380
  are filed and the check is cited in each one's Controls.
- **Q6.** OB (d) is filed as its own entry (EF-279), at lower confidence, as ruled in re-run 2.
- **Q7.** Dropped. The pre-registered rule read the arm as INCONCLUSIVE, and a narrower claim chosen after the
  result would override it.
- **Q8.** DONE → EF-294, with the note "the hand-off is not observable from software; latency is measured from
  the end of QMUL". Software cannot answer the row any further.
- **Q9.** Both are corrected.
- **Q10.** This is the operator's question and is still open. File everything else now. Do **not** file EF-272:
  the replacement for EF-227 takes the **last** number of the batch and is filed in its own commit once the
  answer comes. EF-227's status and its VO row stay unchanged until then.
- **6.8.** Apply BV-14's header caution as a comment only. Confirm the build is byte-identical before and after.

## Filing record (2026-12-16)

- **Q1, EF-252: ruling withdrawn for lack of support.** The reference audit (`BV-15-REF-AUDIT.md`, re-run 2026-12-16)
  found that neither `sn_cal.py` nor `other_arms.py` computes any DO figure, and that no printed resolution of about
  1,000 ppm exists (the only 1,000-ppm figures are the program's class limits). EF-252 is not narrowed. The EF-253 and
  EF-257 narrowings are supported and filed with the audit's figures.
- **Q4, EF-381 (old EF-382):** filed for the non-raw clause only. The raw-mode rows are recorded in §5 as U25.
- **Q5, BV-14 wire check, done:** in `headless_261215-160425` the K edge rows (L44) and the F-IN edge rows (L49) read INA
  `$01` after the edge (P0 high, P2 low) in 16 of 16 K rows and 44 of 44 F-IN rows. P2 did not follow P0, so the P0–P2
  wire was not fitted, no BV-14 arm is void, and EF-372 .. EF-379 (old EF-373 .. EF-380) are filed, each citing the check
  in its Controls cell. (The first draft of the check named L43 for the K rows; L43 is the stamps line, the K raw line
  is L44.)
- **Q10: Answered 2026-12-16: power-cycled; EF-382 filed in Form A.** EF-227 is `superseded → EF-382` and VO-J-086 names
  EF-382. The replacement took the last number of the batch, as ruled.
- **6.8:** the BV-14 header caution is in `tests/test-bv-14-streamer-pins.spin2` (a comment only). `pnut-ts -d` builds
  before and after are byte-identical (`cmp`, 34,691 bytes); no `.lst` or `.bin` was left in the repository.
- **§5 (unexplained findings):** no existing campaign list or punch list takes them. The per-analysis "unexplained"
  sections hold them per program, `DRAFTS/PNUT-TS-PUNCH-LIST.md` is the PNut-TS tool list, and the ledger's "Open /
  pending empirical questions" is not edited here. **This plan's §5 is therefore the record.** Added under Q4:
  - **U25.** BV-12 arm C raw mode (X %11_0101): the RDPIN and RQPIN rows differ between runs (only run 1 is usable) and
    Z[31] = 1 in some reads while C = 0 (RERUN-4 §4 arm C, R4-U8). The non-raw reads (EF-381) also read Z[31] = 0, so
    "C as a mode flag" is not separated from "C as the MSB of Z".
  - Candidates for the punch list, undecided by the arbiter: the period + 5 first-window offset (U20, RERUN-4 U-6) and
    BV-04a R's 32-k period and window shift (U9, BV-04a-rerun3 §9).
