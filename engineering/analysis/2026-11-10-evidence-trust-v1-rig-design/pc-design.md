# P-C E7 map: design (VO-J-076)

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2` (+ `.bin`, 37,118 bytes, `pnut-ts -d` 1.55.10, exit 0; DEBUG 2 records, 24 bytes). Revised after `pc-review-1.md` (SF1-3, M1-M5) and the arbiter's two points (reset-load, line length); then after the re-check (d = 2 gated on the d16 control too, zero-cell NO READING guards, COGINIT M gating both verdicts, a seen follower release always reported, the untested Q-survival case stated).
Sources: SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; CSV = `engineering/ingestion/sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv`; SP = `engineering/ingestion/sources/spin2-v55/spin2-v55-text.txt`; DBG = `engineering/ingestion/external-inputs/source-code/spin-debugger/v51/Spin2_debugger.spin2`; EF = `P2-EMPIRICAL-FINDINGS.md`; LO = `engineering/document-production/manuals/p2-errata/audit/verification-tests/logs/debug_261001-000927.log` (the EF-084 run; the rows EF-084 cites).
Base rigs: `campaigns/2026-09-p2-errata-predictions/tests/test-o29b-rdfast-nowait-hub-op-scope.spin2` (EF-086), `test-o29c-setq-block-workaround.spin2` (EF-087), and the EF-084 construction they carry. VO rows: VO-J-076 (this), VO-J-012, -021, -023, -024, -025.
Served KB under test, never an oracle: `deliverables/ai/P2/architecture/silicon_errata.yaml:118-134` (E7).

## 0. Pins and safety
- Bare board. No pin driven or configured; no clock change; no smart pin; no streamer.
- Supervisor = cog 0 (Spin2, the only debug cog, `DEBUG_COGS = %0000_0001`). Worker = a fresh measuring cog per trial (COGINIT, one trial, COGSTOP); arm 0A alone keeps one cog per run (the EF-084 regime). Step limit 1 ms (a finished trial takes ~20 us); no DONE → COGSTOP, code H (no reading).
- Containment of a runaway measuring cog (all in the program header):
  1. one trial per cog, stopped at DONE or the step limit, so it cannot run into a later trial; the supervisor stops the cog before it reads the record;
  2. cog `$000-$003` = `tjnz c_once,#c_halt` (EF-087 saw `$000/$001` overwritten by a released block read); a re-entry at `$000` halts;
  3. every unused register `$0FF-$1F7` = `jmp #\c_halt` (`$FD80_0086`, listing);
  4. before any post-trial hub write the cog checks eight address registers against second copies and PTRA against its saved mailbox address; any mismatch → `c_halt`, nothing written;
  5. the WRFAST under test: waiting, block count 1 → wraps inside one 64-byte window (SD:3020, :3032-3033), between two 64-long guard bands; one WFLONG only;
  6. the COGINIT under test: D = `%0_1_0000` (a free cog, SD:376-386); its image writes a mark and stops itself. The COGSTOP under test: D = the victim the supervisor started; the cog refuses (writes `REFUSE_V`, runs nothing) if D is 0 or its own ID;
  7. canaries: 8 VAR canaries around mailbox, slot, trial codes, run maps, run info, tallies, output line; 10 hub canaries around the record and the four copy areas; plus a checksum of the program image (DAT + bytecode, `@chk_lo`..VAR). Checked after every trial that did not finish, after every arm, at the end → RIG FAIL for every verdict. The checksum must be steady over arm R's clean trials, else RIG FAIL (control of the check itself).
  8. read-only hub data (stream, table, block source, primer) compared after every trial: a change → code W (no reading), first change printed (address, value), data refilled. A WRFAST trial starts with every region refilled and is classified over **all** of them (window, guards, stream, table, block source, primer, write targets): any change outside the window's long 0 makes it E or X, never L, and the run's first such change prints.
  9. every output line ≤ 320 characters (`LINE_MAX`); a longer one is cut and counted, and any cut is RIG FAIL (raw values lost).
- Locks: DEBUG holds lock 15 (DBG:77-83). Start census `m0` (expected `$7FFF`, printed); after every lock trial every `m0` lock a new census lacks is returned (SD:3686); end census must equal `m0` → else RIG FAIL.
- Cogs: at start only cog 0 may run (else RIG FAIL); after every trial any cog 1..7 still running is stopped and counted (`cogchk`, SP:520) → any count is RIG FAIL.
- Hub layout `$4_0000..$4_9804`, checked against cog 0's stack (+16 KB) before anything is written.

## 1. Construction
- Trial code: a 16-long slot assembled by cog 0 per run from 27 template longs (DAT, assembled in the measuring cog's register space, never executed where they stand; listing offsets `$3E4..$44C`), loaded by the cog into `t_slot` (`$087`) at start. Slot of every run printed in hex.
  Template encodings (listing): prim `$FB01F898` (`rdlong $0FC,$098`), nop `0`, rdf `$FC71E6F9` (`rdfast c_mode $0F3, c_pf $0F9`), wxr `$FD61E81F` (`waitx c_wx`), shim `$FD64021F` (`waitx #1`), rd `$FB0194FA`, w200 `$FD65901F`, rfl `$FD619412`, wr `$FC613EFB`, rb `$FB0196FB`, setq `$FD640E28`, blk `$FB0174FA` (D `$0BA`), setq2 `$FD640E29`, lut `$FB0200FA` (D = LUT `$100`), wrf `$FC81389B`, wfl `$FD613E17`, lnew `$FD719404`, lret `$FD61EA05`, ltry `$FD71EA06`, lrel `$FD719407`, cini `$FCF194F8`, cstp `$FD61EA03`, frd `$FB019699`, wrc `$FD619A6C`, gct0/1 `$FD61941A`/`$FD61961A`, back `$FD80005B` (`jmp #\t_back`).
- Slot: primer `rdlong c_tmp,c_pa` ($A5A5_0001, slot bits 0) / [shim: `waitx #1` (arm P), `nop` (arm D comparators) or `setq #7` (SETQ-first block reads)] / head `rdfast c_mode,c_pf` or `nop` / filler (k NOPs, or one `waitx c_wx`) / body / `jmp #\t_back`. Nothing else between primer and body. All trials execute from the same cog addresses; no hub execution, so the hub-phase pairing rule has no pair to apply to.
- Per trial (cog): read mailbox; addresses `c_pf = $4_0000 + 4af`, `c_pr = table/block + 4ar`, `c_pw = $4_2000 + 4ar`; presets (dst = seed or `$10` or L; rb1, rb2 = seed; block = seed; LUT `$0F8-$10F` guards/seed); first trial of a fresh cog: cog-RAM and LUT copies (baseline); W shapes: `wrlong old` + settle (EF-084 W image); LOCKREL: `locktry L wc` → `c_pre`; settle; TESTB flag preset; slot; then settle, `rdlong rb2,c_pw`; WRFAST: `waitx #20` (SD:3120), waiting `rdfast #0` (SD:3041), settle, `rdlong c_x,window`; LUT copy into record; verify; record; copies after; DONE = trial number last.
- Start of every cog: waiting `rdfast #0,stream` + settle (FIFO full and idle, as o29c).
- Distances (gap = start of RDFAST → start of the hub instruction): RDFAST no-wait 2 (SD:3043, CSV:250), NOP 2 (CSV:25), `waitx c_wx` 2 + c_wx (CSV:290), SETQ/SETQ2 2 (CSV:337/338). gap = 2 + 2k (k NOPs) or 4 + c_wx; block d = gap + 2 = 4 or 6 + c_wx with the SETQ directly before the RDLONG. **SETQ first** (review SF1; SD:1181-1187: Q persists until XORO32, RDLUT, GETXACC, CRCNIB, or a COGINIT/QDIV/QFRAC/QROTATE without a SETQ — RDFAST and WAITX are not in the list): primer / `setq #7` / no-wait RDFAST / [`waitx c_wx`] / block RDLONG gives d = 2 (no filler), 4 (c_wx 0), 5 (c_wx 1). d = 3 is still not constructible (RDFAST 2 + a filler of at least 2). Whether a Q set before the RDFAST still makes the RDLONG a block read is not stated by any source (SD:3257 "preceding"), so it is measured first by its own controls.
- Cells: 64 (af, ar) for reads, writes and block reads; 8 (af) for the address-less followers (the follow-read in F1 at table slot 0).
- Run list (323 runs, ~29,700 trials, 8,192 of them one-cog):

| Arm | Runs | Reps × cells | Regime |
|---|---|---|---|
| R | 19 rulers | 1 × 8 | fresh |
| 0A | C1, PS, T1 k0, T1 k7, C3, C4, T3, T4 | 16 × 64 | one cog per run |
| 0B | C1, PS, C2, T1 k0..k8, C3, C4, T3, T4 | 4 × 64 | fresh |
| D | T1W g = 4..16 (`waitx c_wx`, c_wx = g − 4); then single reads with a NOP before the RDFAST at g = 2, 4, 5 (the SETQ-first comparators) | 4 × 64 | fresh |
| P | P1C (shim + NOP), P1R (shim T1 k0), P1W (shim T3) | 4 × 64 | fresh |
| W | W1 k0..8, W2 k0..8 | 4 × 64 | fresh |
| F | per follower × F1/F2 (WRFAST: one): NOP control, waiting, g = 2, 4..16 | 2 × 8 | fresh |
| B | NOP, waiting, 6 NOP (d16), d = 4, 6..16; then SETQ first: controls setq/nop/rdlong, setq/nop/waitx #1/rdlong, setq/rdfast/waitx #12/rdlong (d16); cells d = 2, 4, 5 | 2 × 64 | fresh |
| Q | NOP, waiting, d = 4, 6..16 (SETQ2 → LUT `$100`) | 2 × 64 | fresh |

## 2. Controls (run before what they gate; oracle)

| Control | Expected | Oracle | Gates |
|---|---|---|---|
| R: GETCT a / X / GETCT b, X = none; NOP; waitx c_wx 0..12; rdfast no-wait; SETQ #7; SETQ2 #7; waitx #1 | **GETCT-to-GETCT intervals** (b − a, the first GETCT's 2 clocks included): 2; 4; 4 + c_wx; 4; 4; 4; 5, every trial. The instruction's own cost is the interval less 2: 0; 2; 2 + c_wx; 2; 2; 2; 3 | GETCT 2 (EF-035, CSV:284); then the instruction: CSV:25; CSV:290; SD:3043, CSV:250; CSV:337; CSV:338; CSV:290 | every verdict |
| checksum over arm R | unchanged | (self) | every verdict |
| 0A/0B C1 | S every trial | LO:41-49 (EF-084 C1 1024/1024) | every verdict |
| 0A/0B PS | stream long `$1E1E_0000 + af` | EF-084 (LO:59) | every verdict |
| 0B C2 | S (waiting form, k0) | EF-084 C2 (LO:69-149) | every verdict |
| 0A/0B T1 k | every trial = EF-084 map at its cell (k0..8) | LO:151-238 | every verdict |
| 0A/0B C3, C4 | N | EF-084 (LO:249, 260) | every verdict |
| 0A/0B T3 | L where T1 k0 P, R where S | LO:263-270 (EF-086: "exactly T1's 43") | every verdict |
| 0A/0B T4 | D | LO:274-281 | every verdict |
| D g16 | S every trial | EF-088 (WAITX #12, 1024/1024) | arm D |
| P1C | S | EF-084 C1 + the shim only moves the RDFAST | arm P |
| B N / C / K6 | right block, 0 regs/LUT changed | EF-087 (NOP, waiting, 6 NOPs = 16 clk) | arm B |
| B d4 positive: af0/ar0, af0/ar4, af2/ar0, af1/ar3 | each P, D, X or H (Z, Q, W, M, ? and q do not count: review M2) | EF-087 (P, P, did not finish ×2) | arm B, and the SETQ-first cells |
| B SETQ-first controls: setq/nop/rdlong; setq/nop/waitx #1/rdlong; setq/rdfast/waitx #12/rdlong (d16) | each one of two pre-registered forms: BLOCK (right block, nothing changed, every cell) or Q DID NOT SURVIVE (q every cell); OTHER → RIG FAIL for the cells it gates. Every distance rests on its own control **and** the d16 control (the only one whose Q crosses a no-wait RDFAST): d2 on the first and third, d4/d5 on the second and third; the two must agree, else RIG FAIL | none: no source says whether Q set before the RDFAST reaches the RDLONG as a block (SD:1181-1187 says Q persists; SD:3257 "preceding") — so the control reads the form instead of being checked against one | SETQ-first d2 (first + third), d4 and d5 (second + third) |
| Q N | right block in LUT, guards and cog RAM unchanged | SD:3257, :3264-3266 | arm Q |
| F NOP control, each follower and variant | `.` = the documented result (below) | SD per follower | that follower |
| start/end pools | no other cog; locks end = start | DBG:77-83, SD:3686 | every verdict |

The waiting-form runs of the followers and of SETQ2 are **predictions**, not controls: no source or measurement covers those instructions after a waiting RDFAST (SD:3041 implies clean; EF-084/086/087 clean for the instructions they ran).

## 3. Readings (pre-registered; header and verdict text)

Discriminator: released vs escaped, by the value read or written — or, for LOCKRET/COGSTOP (no result), by the effect left; a lost cog is no reading.

| Item | Codes | Readings | Prediction / alternatives |
|---|---|---|---|
| D odd g (5..15) | R codes | AS g-1 / AS g+1 / MIDWAY (count = mean, nested; only where neighbours' sum even) / BETWEEN (nested, strictly between) / OTHER; NOT SEPARABLE if the filler premise fails | MIDWAY at 9, 11, 13, 15 (56, 40, 24, 8: EF-084's rows leave 2 per 2 clk from 8) |
| PREMISE FILLER | — | map(waitx, g) = map(NOP, k = (g−2)/2) at g = 4..16 even: holds / FAILS at g | holds |
| D boundary | — | SAFE FROM 16 / SAFE FROM g < 16 (count at 15 printed) | SAFE FROM 16 |
| P read / write | R / W1 codes | ROTATED BY 3 / SAME AS THE FIRST PHASE / ROTATED BY r / NOT SEPARABLE / NOT A ROTATION | ROTATED BY 3 (SD:2999 one slice per clock, SD:3001); alternatives: parity matters (not a rotation), reference not the egg-beater (same), opposite direction (5) |
| W1 k0..6 | L (old,old) R (primer,new) N O X | SAME CELLS / SUBSET / SUPERSET / DIFFERENT, L cells vs 0B T1 P cells at the same k | SAME at every k (EF-086 at k0) |
| W1 k7, k8 | | ALL LANDED / ALL LANDED among the cells with a reading / REFUTED (a cell with a reading, or a MIXED cell, not N); cells without a reading never refute (review M1) | ALL LANDED (EF-088: 16 clk) |
| W2 k0..8 | D (seed,new) l (seed,old) X | ALL LAND / ALL LAND among the cells with a reading / NOT ALL LAND (k count; H/Q/Z/W not counted) | ALL LAND (EF-084 k0); landed is NOT SEPARABLE from released-then-landed |
| WRFAST (waiting, 1 block) + WFLONG | . landed at window[0], nothing else changed anywhere / L nothing changed / E new somewhere else / X another change (review SF2: every region scanned) | as the followers below | no prediction (EF-074's twin, untested); waiting form: CLEAN |
| every follower headline | | RELEASED IN n OF m CELLS WITH A READING (gaps lo..hi) + RULE FAILS AT 16 / none at 16 (among the cells with a reading) / NONE RELEASED (at any gap, or "among the cells with a reading" with the count) / NO READING when more than 56 of 112 cells lack a reading or are MIXED **and none was released** — any release seen is always printed as RELEASED IN n of m with the unread count (review SF3, re-check minor a); at 16, NO READING when none of its 8 cells has a reading; a per-gap line gives released and no-reading counts | |
| LOCKNEW D WC | . (D lock no., C0, that lock allocated) P (D primer, 1 allocated) p (D primer, none) X | same | study's mechanism (O29, user-reported): released in g ≤ 14; none at 16 |
| LOCKRET L | . freed / K kept / X | same; F2 `.` NOT SEPARABLE | as above |
| LOCKTRY L WC (C preset 0) | . held C1 / c held C0 / n not held C1 / z not held C0 / X | same | as above |
| LOCKREL D WC (holder) | . D own ID, released / P D primer, released / p D primer, held / h D own, held / X / Q take failed | same; C printed only (SD:3700 silent before/after) | as above |
| COGINIT D WC (D = %0_1_0000) | . started, D = its ID, C0 / P started, D primer / p not started, D primer / n not started / X / M a non-zero mark that is not the image's (no reading; any M → RIG FAIL for the COGINIT verdicts, review M5) | same | as above |
| COGSTOP V | . stopped / R running / Q refused or no victim | same; F2 `.` NOT SEPARABLE | as above |
| SETQ / SETQ2 block d | . right / P long 0 primer + seed / D seed / q long 0 right + seed / X / H | the headline names its base: "over the n cells that finished (H, other cells without a reading, and q left out)", then AS THE SINGLE READ (SAME CELLS) / SUBSET / SUPERSET / DIFFERENT, with NONE RELEASED only when no cell lacks a reading (review M3); vs 0B T1 k1 at d4, arm D at g = d; d16 RULE HOLDS / RULE HOLDS among the cells that finished / RULE FAILS; counts and cog-reg/LUT changes on their own line | AS THE SINGLE READ (EF-087's 4 cells all single-released at 4 clk); d16 HOLDS; SETQ2: no prediction |
| SETQ-first block d = 2, 4, 5 | as the block, with q = one long read right (Q did not reach the RDLONG) | controls BLOCK → readings as the block, vs the NOP-shim single read at the same gap (arm D comparators: the NOP sits where the SETQ does, so the RDFAST starts at the same place against the primer); controls Q DID NOT SURVIVE → NOT A BLOCK READ (a P there would be a released *single* read); controls OTHER or disagreeing → RIG FAIL | AS THE SINGLE READ if the controls read BLOCK; which form the controls take is not predicted |
| NOP-shim single read g2 | R codes | rotation against 0B T1 k0, readings as arm P | ROTATED BY 2 (the NOP is 2 clocks) — a second, even-shift check of the rotation model |
| d3 | — | not constructible (RDFAST 2 + a filler of at least 2) | — |

Merge: cell code = the code its repetitions with a reading agree on; `?` (MIXED) only when two repetitions **with readings** differ; H/Q/Z/W/M left out (H when none has a reading). Comparisons exclude cells without a reading or MIXED and print how many. No headline counts a cell without a reading toward NONE RELEASED, ALL LANDED, ALL LAND, RULE HOLDS or a positive-control pass.

**Distinguishing a released block read from "Q did not survive".** P = long 0 the primer, longs 1-7 seed (EF-087's released block). q = long 0 the right long (`$5A5A_0100 + ar`), longs 1-7 seed: one long read and escaped. They differ in long 0. The case they cannot tell apart — a *single* read released (P) when Q did not survive — is why the SETQ-first cells rest on their controls: if the controls read Q DID NOT SURVIVE, the cells print NOT A BLOCK READ, never a block release. **Not tested** (stated in the header): the controls run only timings at which nothing is released, so whether Q survives a *released* no-wait RDFAST is not tested; if Q were lost only when the RDFAST releases, a P in a SETQ-first cell could not tell a released block read from a released single read.

**Zero-cell guard.** Every headline computed over cells with a reading prints NO READING when there are none: the block d16 rule, every block/single comparison (`blkcmp`, W1 k0-6), W1 k7/k8, W2 over all k (and the count of k values with no cell read), the follower NO READING at gap 16, and the arm D boundary (a walk down stopped by unread cells, none released, prints NO READING for the boundary).

## 4. Hand-traces (constructed records)
- **Ruler** waitx c_wx = 5: R_DST t, R_RB1 t + 9 → 9 = 4 + 5 → `.`; 8/8 → control pass. One trial 10 → X → `gR` FALSE → every verdict "NO VERDICT - RIG FAIL".
- **0B T1 k0**: cell 0 (af0 ar0) R_DST `$A5A5_0001` → P = orK[0] P; cell 3 R_DST `$5A5A_0002` → S = orK[3] S; 256 trials all match → pass. Cell 3 reads P in one rep → `all_or` FALSE → g0b FALSE.
- **0B T3**: cell 3 (rb1, rb2) = (`$A5A5_0001`, `$F0F0_0005`) → R = orT3[3] R; cell 0 (`$0F0F_0004`, `$0F0F_0004`) → L = orT3[0] L.
- **Merge**: [P,P,P,P] → P; [P,H,P,P] → P; [H,H] → H; [Q,H] → H; [P,S,P,P] → `?`, mixed + 1; [W,P] → P.
- **D g9**: g8 all 64 P, g10 rows 0,1,4-7 P (48); g9 rows 0,1,3-7 P (56): nested (g10 ⊆ g9 ⊆ g8), 64 + 48 even, 56 = 56 → MIDWAY. g9 = g8 map → AS g-1. g9 52 nested → BETWEEN. g9 with af2 P but af3 S and af4 S → not nested → OTHER. Filler premise failed → NOT SEPARABLE.
- **D boundary**: counts g15 8, g16 0 → loop from 15 quits at once → SAFE FROM 16; g15 0, g14 16 → SAFE FROM 15.
- **P read**: predicted map M'(af, ar) = K0((af−3)&7, (ar−3)&7): rows PPPPPPSS, SPPPPPSS, SSPPPPSS, SSSPPPSS, SSSSPPSS, PPPPPPPP, PPPPPPPP, PPPPPPSP (43). rotmask: only r = 3 fits (K0 is invariant under no rotation but 0: its all-P rows are af2, af3 only) → `$08` → ROTATED BY 3. Measured = K0 → `$01` → SAME AS THE FIRST PHASE. Measured = K0 rotated by 5 → `$20` → ROTATED BY 5. Any cell H → NO VERDICT (cell without a reading).
- **W1 k1**: L exactly at T1 k1's 54 P cells → aOnly 0 bOnly 0 → SAME CELLS (released 54). L at 50 of them → bOnly 4 → SUBSET. L also at a T1-S cell → aOnly 1 → SUPERSET/DIFFERENT.
- **W1 k7**: 64 N → ALL LANDED; one L → REFUTED; 63 N + 1 H → bad = 64 − 63 − 1 = 0, no-reading 1 → ALL LANDED among the cells with a reading; 63 N + 1 `?` (one rep N, one L) → nnr0 0, bad 1 → REFUTED.
- **W2**: every k 64 D → ALL LAND; k3 one l → NOT ALL LAND at k values: 1; k3 63 D + 1 W → ALL LAND among the cells with a reading (cells without a reading 1).
- **LOCKNEW**: v 0, C 0, census m0 `$7FFF`, now `$7FFE` → a = 1 = 1 << 0 → `.`; v `$A5A5_0001`, a 0 → p; v primer, a `$0001` → P; v 3, a 1 → X.
- **LOCKRET** L = 0: census has bit 0 → `.`; lacks it → K; also lacks bit 1 → X.
- **LOCKTRY**: lockchk `$8000_0001`, R_ID 1, C 1 → `.`; `$0000_0001`, C 1 → n; `$8000_0002`, R_ID 1 → X.
- **LOCKREL**: R_PRE 1, v 1 = R_ID, lockchk bit 31 0 → `.`; v primer, bit 31 1 → p; R_PRE 0 → Q.
- **COGINIT**: mark `$C1C1_0002`, cog 2 stops, v 2, C 0 → `.`; no mark in 1 ms, v primer → p; mark, cog still running after 1 ms → stopped, X; mark `$0000_1234` (non-zero, not `$C1C1_000n`) → M, gMark 1 → both COGINIT verdicts "NO VERDICT - RIG FAIL (… a COGINIT mark was not the image's)".
- **COGSTOP**: victim cog 1, after DONE cogchk(1) 0 → `.`; −1 → R; R_PRE = `$5EF0_5EF0` → Q.
- **WRFAST**: window[0] new, all else unchanged → `.`; window[0] `$3C3C_0000`, nothing else → L; stream long 3 = new → E; window[0] unchanged and table long 2 = new (`$0004_1008`) → wfOth 1, wfNew 1 → E (before SF2 this read L); window[0] new and primer = `$0000_0000` → wfOth 1, wfNew 0 → X; the run's first such trial prints "first WRFAST trial that changed hub data outside the window's long 0 … first at $0004_3000 now $0000_0000". The NOP control after arm W: the write targets hold new; the trial refills every region first → write targets OLDV → `.` (without the refill it would read X and fail its control).
- **Block**: [primer, seed ×7] → P; [seed ×8] → D; [`$5A5A_0100+ar`, seed ×7] → q; block `$5A5A_0100+ar+j` → `.`; [primer, seed ×6, `$1234`] → X. d4 positive (M2): cells 0, 4 P, 16, 11 H → 4 of 4 → RIG OK; cell 4 `.` → 3 of 4 → arm B RIG FAIL; cells 0, 4 P, 16 H, 11 Z (no cog) → 3 of 4 → RIG FAIL (before M2 this passed).
- **Block headline** (M3): d6, 60 cells finished, 4 H: "over the 60 cells that finished (H, other cells without a reading, and q left out): SAME CELLS (released 52, here only 0, there only 0) against the single read at the same gap"; next line "SETQ BLOCK d6 counts: . 8 P 40 D 0 q 0 X 12 H 4 other without a reading 0 ? 0 | …". No cell released, one H → no NONE RELEASED word, "SAME CELLS (released 0 …)" over 63 cells. d16 63 `.` + 1 H, no change → RULE HOLDS among the cells that finished … without a reading 1.
- **SETQ-first controls**: setq/nop/rdlong all 64 `.`, nothing changed → BLOCK; setq/nop/waitx #1/rdlong and d16 both all `.` → BLOCK, BLOCK → d2 gated on the first, d4/d5 on the other two (agree). d5 cell af2/ar0 [primer, seed ×7] → P = released block read; compared with the NOP-shim single read g5. All three controls all q → Q DID NOT SURVIVE → d2, d4, d5 print "NOT A BLOCK READ: Q set before the RDFAST did not reach the RDLONG …"; a P there is not called a block release. waitx #1 control BLOCK but d16 q → disagree → d4, d5 NO VERDICT - RIG FAIL (… its two controls disagreeing); d16 control with one `P` cell → OTHER → RIG FAIL for d4, d5. A d5 cell q while the controls read BLOCK → left out of the comparison, counted on the counts line.
- **SETQ-first d2 gating (re-check 1)**: f1 (setq/nop/rdlong) BLOCK, f3 (d16, Q across the RDFAST) Q DID NOT SURVIVE → f1 ≠ f3 → fs 0 → d2 "NO VERDICT - RIG FAIL (… its own control and the d16 control disagreeing)" (before: f1 alone → a block-read SAME CELLS). f1 = f3 = BLOCK → compared; f1 = f3 = q → NOT A BLOCK READ, as d4/d5.
- **Zero-cell guards (re-check 2)**: block d16 all 64 H → bad 0, nnr0 64 → NO READING (before: RULE HOLDS among the cells that finished … 64); blkcmp with s = 64 → NO READING (before: "over the 0 cells …: SAME CELLS"); W1 k7 64 H → NO READING (before: ALL LANDED among …); W2 all 576 cells without a reading → NO READING (before: ALL LAND among …); W2 with k5 all W and the rest D → ALL LAND among … ; k values where no cell has a reading 1. Arm D: g15 all H, g16 control clean → walk stops at 15 with nrel 0 → NO READING for the boundary (before: SAFE FROM 16).
- **COGINIT M (re-check 3)**: one M anywhere in a COGINIT run → gMark 1 → both COGINIT F1/F2 WAITING FORM lines and both headlines print NO VERDICT - RIG FAIL (before: the waiting-form lines printed a reading).
- **Follower seen release (minor a)**: 3 released, 70 without a reading → "RELEASED IN 3 of the 42 cells with a reading, gaps 2..4; … (cells without a reading or mixed 70)" (before: NO READING); 0 released, 70 without → NO READING (… none released).
- **NOP-shim phase**: g2 NOP-shim map = K0((af−2)&7, (ar−2)&7) → mask `$04` → ROTATED BY 2 (as predicted).
- **Follower headline** (SF3): 0 released, 10 cells without a reading → "NONE RELEASED among the cells with a reading at gaps 2..16 (without a reading or mixed 10)"; 60 without → NO READING (60 of 112 …); 43 released, 4 without → "RELEASED IN 43 of the 108 cells with a reading, gaps 2..10; none at 16 (as E7's rule)"; g16 has 1 H and no release → "; none at 16 among the cells with a reading".
- **Line cut**: a line reaches 320 characters → the 321st character increments gCut, the line prints cut at 320; GATE line "output lines cut at 320 characters 1 - RIG FAIL (raw values lost)", gAll FALSE.
- **Containment**: a hung B trial, then cvD ≠ CAN_V → rig_check prints RIG FAIL once, gCan FALSE → every verdict NO VERDICT; a W2 trial that changes stream long 5 → code W, "first trial that changed hub data … `$0004_0014` now …", data refilled.
- **Follower verdict**: NOP control all `.`; gaps 2 and 4..10 released at 3, 4, 8, 8, 8, 6, 4, 2 cells, none from 11 → RELEASED IN 43 of 112 cells, gaps 2..10; none at 16 (as E7's rule). NOP control one X → NO VERDICT - RIG FAIL (the NOP control …).

## 5. Run-sheet notes and hardware-only premises
- Run LAST in Visit 1 (after P-D). Reset-load to RAM with DEBUG (pnut-term-ts / PNut Ctrl-F10); nothing attached. No power-cycle is needed: no reading rests on a cog or lock state left from power-up (no never-used-cog baseline, unlike P-K); the rig checks its own start (no cog but cog 0 running, else RIG FAIL; the free-lock pool recorded) and requires the end pool to equal that start. Expected ~10-20 s; DEBUG output ~200 KB; ends with `DEBUG_END_SESSION`. (The header said "Power-cycle"; corrected.)
- Line length: longest line before this revision ≈ 429 characters (the template line: a 132-character label + 27 × 11), by hand count; after, ≤ ~252 (the SETQ-first block verdict at its widest), by hand count — every composed line is listed in the revision report. Longest line in a run log of the same tooling (`…/logs-archive/debug_261001-141100.log`, `wc -L`): 480 including the ~32-character timestamp/cog prefix, so ~448 characters of payload have printed. The program now caps lines at 320 and makes any cut RIG FAIL.
- Premises only hardware settles, each checked in-run where possible: `waitx c_wx` costs 2 + value (arm R); NOP and WAITX fillers equivalent (PREMISE FILLER, printed, governs NOT SEPARABLE); the fresh-cog regime reproduces EF-084 (0B gates); the WRFAST block count bounds a released WRFAST (SD:3020; the guards would show otherwise as E/X); a released block read writes no hub (read-only data check shows W otherwise; EF-087 did not check hub); the program image is static over the run (checksum steady over arm R); 1 ms covers every finishing trial; COGCHK reports a stopped cog at once (SP:520). 0A is one cog **per run**, not one cog for every run as EF-084.

## 6. Notes on VO-J-076 (not edited)
- "block-read distances 4–16 clocks including odd ones": with the SETQ directly before the RDLONG the set is 4, 6–16; with the SETQ before the RDFAST (SD:1181-1187) 2, 4 and 5 are added, valid only if that Q still makes a block read — which this rig measures first. 3 is not constructible. (The first revision called 5 not constructible; the review showed otherwise.)
- "a second start phase": undefined. Here it is the RDFAST started 3 clocks later against the primer (odd shift), with a pre-registered rotation prediction. The row should name the shift and the prediction.
- "the followers WRFAST, LOCK*, …": the form (waiting WRFAST), the gaps (2, 4..16), and what follows the follower (EF-084's write loss needs a hub read after it) are not stated; LOCKRET and COGSTOP return nothing, so "by the value read or written" does not cover them — it should read "by the value returned or the effect left (lock pool, lock holder, cog running)".
- "the EF-084 control cells reproduced first": EF-084 ran in one cog; the row does not say in which regime. The rig reproduces EF-084's full k = 0..8 maps both in one cog per run and with a fresh cog per trial.
- "released vs escaped" vs a lost cog: EF-087 counted "did not finish" as a release outcome; here it is NO READING except in the d4 positive control, where EF-087's own outcome is reproduced.
- Served KB (under test, `silicon_errata.yaml:121`): "a write is lost if another hub instruction follows" — EF-084/086 measured a following **read**; the F1 variants follow lock/cog ops with a read, but no run follows a WRLONG with a non-read hub instruction. A finding for the KB pass, not edited here.

## 7. Not measured
WRFAST no-wait as a follower (the documented FIFO-data hazard, not E7); RETA, interrupts in the window; hub execution (SD:353-357); WMLONG, SETQ block writes; a non-read hub instruction after a WRLONG; the second phase for block reads; SETQ-first SETQ2 reads; one part, 200 MHz.
