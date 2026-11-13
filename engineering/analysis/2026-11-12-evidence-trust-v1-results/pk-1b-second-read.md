# P-K Visit-1B — second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `debug_261112-213740.log` (L = line), program `test-evidence-trust-pk-cog-lifecycle.spin2`
(S = line, commit 0550d36a). Second reader: re-derived from the RAW rows, then ruled on the first
reader's draft `pk-1b-analysis.md`.

**Order kept.** Part A below was written from the program, the design, the Visit-1 records and the
raw log before I opened `pk-1b-analysis.md`. Part B was written after.

Scripts (all in the scratchpad `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/`,
run `python3 -I <script> <log>`): `sr_parse.py` (RAW parser, F04 event words and per-flag matrix),
`sr_ct.py` (CT window fields), `sr_aug.py` (AUGS/AUGD rows), `sr_gz.py` (Goertzel), `sr_f03.py`
(the PAS items, skip, REP), `sr_stk.py` (stack). The F21 and F22 rows were read by hand (few rows).

---

## Part A — re-derived from the raw log

### A0. Gates (before any reading)

| Gate | Check | Result |
|---|---|---|
| Binary identity | L14 `Size: 27917 bytes`; `tests/…lifecycle.bin` is 27,917 bytes and `sha256sum` = `557dc6a2…8bb693` | pass |
| Row count | `sr_parse.py`: 140 `RAW v` rows (2 modes x 70), every row 60 longs (21 stored + 39 captures); 4 `second pass` rows (V_EVT JMP, both modes, both reps); baselines 39 longs each | pass |
| No rig failure | `grep -c 'RIG FAIL'` = 6, all six are the legend text inside the `MAP F04` lines (L526, 544, 561, 579, 597, 614); no `RIG FAIL` verdict line | pass |
| Power-up baselines (S:163-168) | cogs 7 and 5 agree on DIR, OUT, DIRB, OUTB, C, Z, PA `$1A6E_00A1`, PB `$1A6E_00B1`, Q `$1F7`, PTRA `$5F08`, PTRB `$19B0`, STALLI 0, skip `$FF`, REP 1, event word `$0E` (`sr_f03.py`); LUT long differs (`$FD27_C4F9` / `$FD63_A81A`), neither is `$DA00_0071`; all eight pops 0; the stale-baseline line is absent | pass |
| EF-113 gate | L222 prints 1; I re-checked the load rows: DIR/OUT/C/Z 0, PA/PB the image longs, Q `$1F7`, LUT kept, CT fire +15..+39, skip `$FF`, REP 1, stack 1/2/1 added entries (`sr_f03.py`, `sr_stk.py`) | pass |
| Plain-jump controls (S:1011) | mode 0 and 1, both subs: DIR 3, OUT 5, DIRB 6, OUTB 3, C/Z 1/1 (sub 0), PA/PB/Q/LUT dirty, CT fire +7..+19, STALLI 1, selectors `$654`; skip pass < 255; REP `$0A`; AUGS control `$0B4B_4AFF`, AUGD control `$0787_86A5` (`sr_aug.py`) | pass |
| Hold premises | every restart row `ok`/`held` = TRUE; SKIP/REP/AUGS/AUGD RUN and STOP rows: beat b1 != b2 (e.g. `$520`/`$625`) so the loop ran at the restart; SELF rows have no beat by design | pass (SELF premise is by construction, not shown) |
| Event gates (S:1409) | V_EVT JMP pass 1 = `$FFFF` (all 16) in 4/4 runs; pass 2 = `$000E` (only CT1..3) in 4/4; V_NONE = `$0000` in 12/12 (S:1455); PAT pin word `%010` in 16/16 event runs; INT ISR count 1 in 16/16; GETBRK-WC `bkd` = `$0800_FFFF` in 16/16 (bit 8 PAT, bits 10 and 11 XMT/XFI set) | pass |
| Lock census | start census 15 free, mask `$7FFF` (L26); equal before F22 (L616) and between F22 and F21 (L632); `$7FFF` back at the end after the rig returned six (L649-657) | pass for F22; F21 leaked six (see A6) |

### A1. Held item 1 — pending AUGS / AUGD after COGINIT

`sr_aug.py`, 32 rows. Reader values: never-used cogs `skm=$FF`, `augd=$A5`.

| Cell | AUGS read | AUGD read | Reading |
|---|---|---|---|
| JMP control, mode 0 and 1 (4 rows each) | `$0B4B_4AFF` | `$0787_86A5` | the pending AUG survived the register-only loop and augmented the reader (control pass) |
| RUN (cog 0 restarts the running cog), load and no load, 2 reps each | `$FF` | `$A5` | **none seen** (= the never-used value) |
| STOP, load and no load | `$FF` | `$A5` | **none seen** |
| SELF, load and no load | `$FF` | `$A5` | **none seen after a self COGINIT; not told apart** (see below) |

For RUN and STOP the hold is shown (beats advancing, `$520`->`$625`), and the same loop in the JMP rows
carried the AUG to the reader, so the AUG was pending at the restart. Reading: **CLEARED (not kept)**
for RUN and STOP, 8 of 8 rows each form. For SELF the construction (S:2257-2260 for AUGS, :2275-2278
for AUGD) is `AUGx #K, SETQ reg, COGINIT reg,reg`, identical for both; no hold exists to show the AUG
at the COGINIT, so a cleared AUG cannot be told from a COGINIT (or the SETQ) that took it. The
reading for SELF is the same for both: **none seen, the cause not separable**. (Added while checking
sources in Part B: the PASM2 manual says SETQ/SETQ2 does not affect a pending AUGS or AUGD,
`pasm2-manual-text.txt:1446` and `:1473`, so the SETQ is documented transparent; the unseparated
alternatives are the start clearing the AUG, or the COGINIT instruction itself taking it.)
The printed labels differ: AUGS SELF prints `NOT KEPT` (S:1057), AUGD SELF prints `CLEARED`
(L309, L452) because S:1057 names `IT_AUGS` only. That is a labelling defect, not a data difference.

### A2. Held item 2 — Goertzel after COGINIT, D[5] = 0 (primed)

`sr_gz.py`, all 48 PAS rows, X and Y. Per row: the three dirtier reads c0, c1, c2 and the reader's own
GETXACC at its start.
- Model: c1 - c0 = c2 - c1 = `$800` (X) / `$400` (Y), non-zero, every row: **running totals**, a read does
  not clear (the same non-clearing as EF-069/EF-148, against CSV:289). `xto` = 0 (no timeouts) in 48/48.
- Priming (EF-070): c0 equals the priming read in every row (a second read with no new command returns the
  same total), so no row is one term short.
- Reader's reading = c2 + 2*(c2 - c1) (the unread third command, twice as long) in **48/48 rows, X and
  Y**. For the 40 restart rows (20 with D[5] = 0, 20 with D[5] = 1; RUN, STOP, SELF, STOP2, NSQ) this is
  the total kept across the COGINIT. First row example: c0x `$07E0` c1x `$0FE0` c2x `$17E0`, reader `$27E0`.
- Chain: the next run's priming read = the previous reader's total + `$800` (X) / `$400` (Y) in all 47
  transitions: one running total across the whole program in cog 6.
- Never-used cogs 7 and 5 read 0 (X and Y).

Reading: **KEPT, D[5] = 0, 20 of 20 restart rows (and D[5] = 1, 20 of 20)**. All commands ran in cog 6, so
"per-cog" is not separable from "kept across cogs" (as EF-148 says).

### A3. Held item 3 — F04 PAT and XMT with the new set-ups

`sr_parse.py` per-flag matrix. Gates for these two flags pass (A0): pass 1 set, pass 2 clear, V_NONE
clear in 12 of 12, pin word `%010`, `bkd` bits 8/10/11 set.

| Flag | Mode 0 RUN | STOP | SELF | Mode 1 RUN | STOP | SELF |
|---|---|---|---|---|---|---|
| PAT (bit 8) | set after restart, 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |
| XMT (bit 10) | set, 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |

Reading: **KEPT** for both, 12 of 12 cells x reps each (24 rows). Not "set by the start": the V_NONE
start with the same set-up code and nothing set reads clear (12/12). The PAT pin is low through the restart
(`%010` = low, high, low), so the match is gone when the flags are read.

### A4. Held item 4 — F04 CT1..CT3

The pre-registered reading is NO READING (S:201-206). Raw: the control's pass 2 reads `$000E` (CT1..3
set again) in 4/4; after every restart (RUN, STOP, SELF; both modes; 12 runs) the first poll already reads
CT1..3 set, and the 5 ms window sees the flag set again 6 clocks after the window starts (`sr_ct.py`:
`cf=1`, CT1 `t - ctst` = 6 clocks, CT2 14, CT3 22 in all 12). V_NONE reads CT1..3 clear in 12/12. **No release was seen first**
in any run: there is no poll that read the flag clear before it read set. Reading: NO READING for CT1,
CT2, CT3, all six scenario/mode groups. Not a result.

### A5. Held item 5 — F21 GETCT / SETQ / GETCT ruler and the three forms

Rulers (L633): GETCT pair 2, GETCT-SETQ-GETCT 4 = pair + 2. Pass. The launcher finished (`ok` 1).
Hub addresses (L634): tt (load image) `$25D8`, cog $000 form S 0, th (hub target) `$25F4`, lock worker
`$2610`. `$25F4 - $25D8` = 28 = 7 longs, `$2610 - $25F4` = 28 = 7 longs (S:2730-2746 count: tt = 5
instructions + 2 data longs, th = 7 longs including the AUGS/MOV pair of `##`).

| Form | Marks (32) | Per-phase equality | t1-t0, phases 0..7 (L637, L645) | Clocks after the preamble ruler | Reading |
|---|---|---|---|---|---|
| load | 32/32 `$7A6E_0001` (L638) | 4 equal in each of 8 phases | `$221 $220 $21F $21E $21D $224 $223 $222` | 541 540 539 538 537 544 543 542 (L639) | **RANGE 537..544** |
| hub | 32/32 `$7A6E_0002` (L646) | 4 equal in each phase | `$26 $25 $24 $23 $22 $29 $28 $27` | 34 33 32 31 30 37 36 35 (L647) | **RANGE 30..37** |
| cog $000 | marks mixed (see below) | not equal | garbage / `$FFFF_FFFF` (L641) | n/a | **NO READING** |

Both good forms follow one function of the WAITX k: 537 + ((4 - k) mod 8) for load and 30 + ((4 - k) mod 8)
for hub; the two differ by 507 clocks at every phase. The shape (decreasing by 1 per k, one wrap at k = 5,
eight consecutive values) is the 8-slot hub rotation, and it appears independently in two forms.

Cog $000 form, hand-trace of all 32 launches (L641-643, L635-636):
- 20 launches (idx 0, 2-7, 14-19, 23-28, 30) return a first long that is **the same constant** each time:
  within a run of consecutive launches t1-t0 falls by 176 or 185 clocks per launch (`E1E9_DBDD`, `DB2D`,
  `DA74`, `D9C4`, `D914`, `D864`), i.e. t0 advances by one launcher loop while t1 does not move; the mark
  is the load target's `$7A6E_0001`. A clock read by a GETCT cannot be constant. The constant is
  `t1 = tout + t0`; with the counter at zero about 41.32 s on the log clock (the first F03 row, whose CT1
  target minus `$61A80` is `$0149_FCA2` = 0.11 s at 41.434), t0 is 2.52 s later (L641 is stamped
  43.857), so t1 is a small number, not a clock read (inference; a value like the cog id 6 fits, and the
  log gives no better resolution than some ms).
- 7 launches (idx 8, 12, 13, 20, 21, 22 plus idx 29) return a small positive time (`2B 4A 42 2A 3E 3E 1E`
  = 43..74, 30) with mark `$7A6E_0002` for six of them: not equal to each other, not the load or hub value.
- 5 launches hang (idx 1, 9, 10, 11, 31). Idx 9's mark is exactly `$0000_0001`.
- Pad longs, trec[8..10] (L635, L636): `$0000_0000 $0000_0000 $AD60_2607`; the rig pre-registers that any other
  value than `$5E5E_5E5E` there is "code other than the target having run" (S:239-243). The F22 pool: six
  locks (0..5) left allocated by F21 (L649, L650-655), none by F22.
- Decode: `$AD60_2607` = cond `1010` (IF_Z, CSV:441) | opcode `1101011` | C 0 Z 0 L 0 | D `000010011` (=19) |
  S `000000111` (=7): `IF_Z LOCKREL 19`, matching CSV:271 (`EEEE 1101011 C0L DDDDDDDDD 000000111`).
  Counting S:2751-2770, l_ent is index 0, `if_z lockrel l_num` is index 7, and `l_num` is cog address 19.
- Layout: the image loaded from `$25D8` places tt at cog 0..6, th at 7..13 and l_ent at **cog 14** (the hub
  longs follow each other, S:2730-2751). The lock worker's `setq #2; wrlong l_num, l_p` writes cog
  registers 19, 20, 21 to PTRA + 8 = trec[8..10] (PTRA = the slot, trec + 24). If the worker's code runs in place at cog 14, cog 19 is
  l_code[5], which `locknew l_num` overwrites with the lock number 0; cog 20 is l_code[6], overwritten by
  `wrc l_cn` with C = 0; cog 21 is l_code[7], the untouched `IF_Z LOCKREL` word. That reproduces the pad
  `0, 0, $AD60_2607` exactly. Run from cog 0 as designed it would write C = 1 into the third long, not an
  instruction word. The worker's `wrlong #1, ptra[LR_READY]` writes 1 to ptra[1], the mark long: idx 9's
  mark `$0000_0001`. So code of the lock worker ran, at cog address 14, during form 1 (cog 6 is the only cog
  the launcher starts).
- How control reached cog 14 is **not** established by the log.
- Sharper bound on the constant (added after reading Part B's pointer to L636; arithmetic mine): the hub
  form's last first-long, `trec[6]` = `$1E22_8937` = 505,579,831 (L636). Form 1's last good launch (idx 30)
  has t0 = t1 + 505,372,978; idx 31 then hangs for the 200,000-clock timeout, and form 2's 32 launches
  follow. 505,579,831 - 505,372,978 = 206,853 = 200,000 + about 6,900 for idx 30's tail and form 2. So
  |t1| is below a few thousand clocks (a constant such as 0 or the cog id 6), not a clock read.

Verdicts: load RANGE 537..544, hub RANGE 30..37; cog $000 NO READING (and an executed-foreign-code finding).

### A6. Held item 6 — F22 locks with censuses

RAW F22 rows (L617-629), fields `op step cog lock newC tryC q0C q0own try0 n1 m1 q1C q1own try1 n2 m2`:
- Control (worker LOCKRETs): n1 = n2 = 15 (`$0F`), mask `$7FFF` back, both reps: the number returns when
  returned. Passes (L619).
- STOP, restart with an idle image (COGINIT of the running cog), self-stop: every row, both reps, the same:
  lock 0, newC 0 (got one), tryC 1, before the step `q0C 1 q0own 1` (taken, the worker is the owner),
  `try0 0` (cog 0 cannot take it), census 14 / `$7FFE` (lock 0 absent); after the step `q1C 0` (query: not
  held), `try1 1` (cog 0 CAN take it: still allocated), census 14 / `$7FFE`. Reading: **number KEPT
  allocated (n0 - 1), hold RELEASED**, 6 of 6 rows (2 x STOP, RESTART, SELF), no row disagrees.
- The census returns to 15 / `$7FFF` between F22 and F21 (L632); the F22 steps leaked nothing.
- The F21 pad worker of A5 took six locks (0..5) that nothing returned: this is the leak, not F22's.

### A7. Every other F03 / F04 cell against EF-145 … EF-149

`sr_f03.py`, `sr_stk.py` (PAS rows, both subs, both reps):
- DIR, OUT, DIRB, OUTB, C, Z (sub 0), STALLI, INT selectors: equal to the never-used cogs (0) in all
  RUN/STOP/SELF/STOP2/NSQ cells, load and no load. Agrees with EF-145 (including the STOP2 and NSQ cells).
- Skip pattern `$FF` and REP count 1 after RUN, STOP, SELF, load and no load (16 rows each). Agrees with EF-145.
- PA, PB: load = the image's `$1A6E_00A1`/`$1A6E_00B1`; no load = kept `$DA00_00A1`/`$DA00_00B1`. Q: load
  `$1F7` (also NSQ), no load `$DA00_0051` (SELF `$5F08` = the SETQ value, not separable); PTRA `$5F08`, 0 for
  NSQ; PTRB `$19B0` (load), 0 (no load). LUT `$DA00_0071` kept everywhere. CT1..3 fire +17..+39 (load) or
  +15..+39 (no load) clocks after their targets (all within the 200-clock tolerance). Agrees with EF-146.
- Stack: 1 / 2 / 3 / 1 / 1 added entries for RUN / STOP / STOP2 / SELF / NSQ, identical in both modes; the
  entry next to the pushes `$C000_00A9` (sub 0), `$0000_00AB` (sub 1), self `$C000_00B2` / `$0000_00B5`;
  the entries after it 0. Agrees with EF-147. (Stack counts are the same in D[5] = 0 and D[5] = 1.)
- Goertzel: A2; agrees with EF-148 for D[5] = 1 and extends it to D[5] = 0.
- F04: INT, XRL, ATN, QMT clear after RUN, STOP, SELF in both modes (24 of 24 rows) and SE1..4, FBW, XFI,
  XRO set (EF-149 reproduced); the four documented flags COUNT as a start for RUN and SELF; PAT, XMT: A3;
  CT1..3: A4.
- Nothing in this log disagrees with EF-145..149; no supersession is needed.

### A8. Printed VERDICT lines compared (last)

Everything printed matches A1..A7 except two label differences: (a) AUGD SELF is printed `CLEARED` where
AUGS SELF is printed `NOT KEPT` for the same construction (A1); (b) the F21 cog $000 form prints "NO
READING, a launch never reported" because the `hung` branch (S:1567) precedes the mark branch (S:1569), so
the pre-registered `RIG FAIL, a mark is not the target's` never prints; both the mark failure and the pad
write are visible only in the raw lines.

---

## Part B — ruling on the first read (`pk-1b-analysis.md`), written after Part A

### B0. Overall

The first read's readings agree with Part A cell for cell: AUGS/AUGD (A1), Goertzel (A2), PAT/XMT (A3),
CT1..3 (A4), F21 (A5), F22 (A6), and "EF-145..149 reproduced, no supersession" (A7). Its F21 diagnosis
(3.3) reproduces from the raw and from the DAT; it counts the same 20 / 7 / 5 split of the cog $000
launches and the same mark tally. I found no raw value it misread. What I change is the *wording* of
five records and the source citations, listed below. Findings of fact I add: PM:1446/1473 (SETQ is
documented transparent to a pending AUG), a number slip in 3.3, a CSV line-numbering mix, and that the
"24 of 24" counts include the plain-jump controls.

Citation checks I made against `engineering/ingestion/sources/`: SD:2129, :2195, :2202, :2209 ("Cleared on
cog start") ok; SD:2155-2162 (PAT) and :2172-2176 (XMT) ok, no cog-start statement; SD:3688 (LOCKTRY text,
which also says COGSTOP/COGINIT release a held lock) and :3698 (the NOTE) ok, :3674 and :3686 ok;
SD:123-133 ok; **SD:2350-2351 is the interrupt-branch precondition list ("AUGS must not be executing or
waiting"), not a treatment of an intervening ALTx/SETQ**; SD:366-418 and CSV:258 ok (no clock count for a
target's start; also none in the PASM2 manual COGINIT page, `:1883-1911`, nor in p2-datasheet,
chip-gracey-clarifications, p2docs-github-io by a COGINIT-near-"clocks" search); PM:5770, :5773 ok.
**Missed**: the PASM2 manual's AUGD and AUGS pages, `pasm2-manual-text.txt:1442-1446` and `:1469-1473`
("SETQ / SETQ2 does not affect AUGD/AUGS"; "augmentation occurs in the instruction pipeline only; code is
not altered, value does not persist"; the interrupt shield). All `*KB:*` paths in (a)-(e) exist under
`deliverables/ai/P2/` (16 of 16 checked with `ls`); their line anchors match (`cog_state.yaml` 130, 149,
196, 398 `coginit:`; `event_system.yaml` 77-79, 89/94/99 CT rows, 104..144 flag rows; `locks.yaml:64`;
`cogstop.yaml:75-76, 102, 107`; `coginit.yaml:24`; `methods/coginit.yaml:131`).

### B1. Rulings per draft record

| Record | Ruling | Fields to change |
|---|---|---|
| (a) AUGS / AUGD | **AGREE with two wording fixes, one citation fix.** The data (A1) support every statement. | *Relation to the documents*: still `silent` on COGSTOP and COGINIT, but the search list is incomplete: add `pasm2-manual-text.txt:1442-1446` and `:1469-1473` and drop the claim that SD:2350-2351 treats "an intervening ALTx and SETQ" (it is the interrupt-branch condition list). *Coverage / not tested* and the 2.1 text: "the self cell's SETQ and COGINIT are not shown to leave it pending" overstates; the SETQ is documented transparent (PM:1446, :1473, and the served `cog_state.yaml` `pending_augs.ended_by`). Write: "the COGINIT instruction taking it, or the start clearing it, are not separated". *Verdicts*: give the self reading once for both variants (do not carry the printed `CLEARED` for AUGD as a different observation). |
| (b) Goertzel D[5] = 0 | **CLAIM TOO WIDE (count only).** Reading KEPT is right. | *Claim* and *Coverage*: "(24 of 24 rows)" counts the four plain-jump rows, which restart nothing. The restart rows are **20 of 20** (5 scenarios x 2 subs x 2 reps) for D[5] = 0, 4 control rows beside them. Same wording slip exists in EF-148 ("24 of 24"; do not copy it). *Relation to the documents*: add that the served `cog_state.yaml` `goertzel_accumulators.coginit.free_cog` already records EF-056 (a fresh cog's first read equalled the previous cog's last across COGINIT), the nearest neighbour. The "ran on in one cog across every stop and start of the program" clause holds (47 of 47 chain pairs, A2) but is a program-wide observation in cog 6 only; keep it in Coverage, not in the Claim. |
| (c) PAT and XMT KEPT | **AGREE.** See Q1: one record. | *Coverage*: state each flag's own gate and route on separate lines (PAT: pin low / high / low, `SETPAT` mask = match = P0, `bkd` bit 8; XMT: `XINIT $4000_0100` + queued `XCONT`, `bkd` bits 10 and 11), 12 restart rows each. Everything else stands (citations, `not tested` including STOP2/NSQ, the SETPAT/NCO reset corner, which I share). |
| (d) F21 load and hub | **CLAIM TOO WIDE (mechanism wording) + a disclosure the record lacks.** The figures are right. | *Claim*: "follow the launcher's phase against the hub rotation" asserts a cause. What is measured: the eight values are 537 + ((4 - k) mod 8) and 30 + ((4 - k) mod 8) for WAITX k; the hub rotation is the likely cause, not tested. Reword as the measured function; keep "the load form is 507 clocks longer in every phase". *Controls*: add one sentence that in the same launcher run the cog $000 form executed code other than the target (pad longs written, six locks left allocated, NO READING) and that the 64 launches of the load and hub forms carry the target's own mark in 64 of 64 (see Q3). *Coverage*: the 504-long load includes whatever hub bytes follow the image; say so ("a load of the full $000..$1F7"). |
| (e) F22 locks | **CLAIM TOO WIDE (window).** Readings right (A6). | *Claim* / *Coverage*: the census after the step is taken at once (COGSTOP: straight after `cogstop`; COGINIT: after the idle image reports; self-stop: after `cogchk` drops), so "stays allocated" is a reading at those moments; the rig then returns the number itself. Add to `not tested`: a return of the number later (after milliseconds, after other cogs' activity); the served `cogstop.yaml` "permanently until reset" is beyond this test. (The six locks F21's stray worker left were still allocated when F21 ended, L649: an unplanned, longer window, not a reading; may be mentioned as corroboration only.) *`*KB:*`*: add `architecture/cog_state.yaml` (`held_lock`, lines 232-243, which states the hold part and is the cell this record grounds). |

### B2. Other items of the draft

* **Claim of "no supersession":** agreed. EF-145, EF-146, EF-147, EF-148, EF-149 are reproduced by A7
  (identical stack entries, PA/PB/Q/LUT/PTRA/PTRB, Goertzel; EF-149's twelve flags with the same
  controls). The CT fire offsets (+15..+39) differ in value from EF-146's 15..37 only inside its 200-clock
  tolerance. XFI and XRO are a second observation by a different route (`XINIT 256` + queued `XCONT`),
  not a supersession.
* **3.3 number slip:** it gives the hub target's last stamp as 505,514,295 (L636). `$1E22_8937` is
  **505,579,831**. The conclusion (t1 is a constant near 0) is unaffected and is in fact tighter: A5.
* **CSV citation:** 3.3 cites `CSV:247` for LOCKREL; 247 is the instruction's row id. The rig and the other
  records cite file lines, where LOCKREL is `CSV:271` (the same encoding line I checked:
  `EEEE 1101011 C0L DDDDDDDDD 000000111`). Use `CSV:271`.
* **Finding candidates (section 5):** 1 (AUG), 2 (event flags; I checked the line anchors 89, 94, 99, 104,
  109, 114, 119, 124, 129, 134, 139, 144), 3 (Goertzel), 4 (COGINIT start time), 5 (lock allocation),
  6 (SETQ-less COGINIT, still not exercised) and 7 (rig defects) are correctly stated. Candidate 1
  should add: the served cell for SETQ already says it does not affect a pending AUG, so the open item is
  the COGINIT itself. Candidate 5 should also say the served "permanently / sixteen leaks" go beyond the
  test (as the draft says).
* **Applicability:** correct as stated (size from the log, hash from the container file, "power-cycled" from
  the operator not the log). I did not re-compile; the draft's v1.55.12 identity is not re-checked here.
* **Planning gap to record (the first read already notes it):** the F21 target image of 504 longs contains
  executable hub bytes after the target (`th_ent`, `l_ent`), so any run-on from the target lands in foreign
  code. A distinct no-op fill, or a mark per early instruction, would read the entry point.

### B3. The three open questions

**Q1. PAT and XMT: one record or two.** One record, as EF-149 combined its twelve.
Reasons: (1) The 24 rows, the controls (pass 1 `$FFFF`, pass 2 `$000E`, V_NONE `$0000`), the scenarios, the
gates (`%010`, ISR 1, `bkd`), the Applicability and the *How proven* are shared; splitting yields two
records identical but for two words in each field. (2) Neither flag's reading is derived from the other's:
the two routes are separately gated (`bkd` bit 8 versus bits 10 and 11) and separately visible in the
MAP, so a reader can retract either line without the other. (3) The risk that sharpens one (the start
resetting the SETPAT or NCO configuration, which V_NONE excludes only for its own state) applies to both
equally and belongs in one `not tested`. Condition: Claim, Coverage and Result must name the two routes
and list the gates per flag (B1 (c)), so the combined record is a conjunction of two stated readings.
Against: a frozen record that later needs correcting for one flag must be superseded for both
(§1.5.6); I judge that cost smaller than the duplication, and the same cost EF-149 already carries.

**Q2. AUGD-self cell.** Accept both self cells as "none seen after a cog's own COGINIT, cause not
separable". The rig's labelling is a defect; it does not block the cell, because the readings do not
differ. Evidence: the two constructions are line for line the same (S:2257-2260 and S:2275-2278:
`wrlong #1,ptra[I_READY]`, `augx #K`, `setq i_rec2`, `coginit i_id,i_img`); the four AUGS-self rows and
the four AUGD-self rows (2 modes x 2 reps) have the same record shape (`b1 = b2 = $5E5E_5E5E`, `b3 = 1`, `ok`/`held`
default) and read the never-used value (`skm $FF` / `augd $A5`, `sr_aug.py`); S:1057 rewrites CLEARED to
NOT KEPT only for `IT_AUGS`, and the header (S:139-140) writes the reasoning only for AUGS. The cell
cannot show a hold at the COGINIT in either variant (the hold is by construction), so neither is stronger
than "none seen". Action: the record states one reading for both and quotes the printed AUGD line as
printed (L309, L452) with the note that the printed word is the label defect; file the S:1057 omission as
a rig finding (extend the rewrite to `IT_AUGD`, add the AUGD sentence to the header).

**Q3. F21 load and hub forms from a run whose cog $000 form executed foreign code.** Acceptable, with the
disclosure in B1 (d). Decided from the raw:
* *Marks.* Load: 32 of 32 launches wrote `$7A6E_0001`, the constant only `tt_ent` writes; hub: 32 of 32
  wrote `$7A6E_0002`, the constant only `th_ent` writes (L638, L646). The foreign signatures seen in the
  cog $000 form (mark `$0000_0001`, the hub mark from a form-1 launch, a constant first long, a hang)
  occur 0 times in these 64 launches. A foreign run in a launch replaces that launch's result; it cannot
  leave a correct mark and a correct time.
* *Stability.* Each form is 8 phases x 4 launches with zero spread inside a phase (L637, L645), positive,
  rulers 2 and 4. Both forms follow one function of WAITX k, 537 + ((4 - k) mod 8) and 30 + ((4 - k) mod 8),
  offset 507 at every phase. A disturbed form would not reproduce another form's phase shape.
* *Independence.* The forms are run in the order load, cog $000, hub (`t_m` 0, 1, 2, S:2643, :2687), so
  the cog $000 form cannot have affected the load form. Every load launch rewrites cog RAM $000..$1F7 from
  hub, so nothing from an earlier launch is in place when the target starts. The hub form executes at
  hub `$25F4` and uses only PA, PB and PTRA; it reads no cog-RAM word the cog $000 form could have
  changed. The quantity (COGINIT start to the target's first GETCT) is a hub and cog-start timing, set by the
  launcher's hub phase, not by the target cog's RAM.
* *Same values across visits.* The raw t1 - t0 of both forms equal Visit 1's, which came from a different
  binary and also had the cog $000 anomaly (`pk-analysis.md:106`, :149).
So the cog $000 cell is excluded and the other two stand on their own gates. What the foreign code does
*not* license: any statement about a cog $000 start (no figure), and any suggestion that the cause is
understood.

Decode and layout of the first read's 3.3, checked: `$AD60_2607` = `IF_Z LOCKREL 19`
(cond `1010` = IF_Z, CSV:441; opcode and S field per CSV:271); `l_num` is cog address 19 and `if_z lockrel`
is `l_code[7]` (S:2751-2770); the loaded image puts `l_ent` at hub `$2610` = tt + 14 longs = cog address 14
(tt 7 longs, th 7 longs, L634), so `l_code[7]` sits at cog 21. The pad `0, 0, $AD60_2607` is exactly cog
registers 19, 20, 21 written by `setq #2; wrlong l_num, l_p` when the worker runs in place at cog 14:
`locknew l_num` has overwritten cog 19 with lock 0, `wrc l_cn` cog 20 with C = 0, and cog 21 is still the
`IF_Z LOCKREL` word. Run at cog 0 as designed, the third long would be C = 1 (`locktry` succeeded), not an
instruction word. `wrlong #1, ptra[LR_READY]` writing the mark long accounts for idx 9's `$0000_0001`. I
agree with the first reader that this is the mechanism of Visit 1's ruler 0, `tout[0] = $AD60_2607` and
six leaked locks (it reproduces all three), and that it is only half explained: **how control reached cog
14, and why the cog $000 start sees a constant first long and sometimes the hub target's mark, is not
established**. A related observation, not claimed: cond `0000` is `_RET_` (CSV:434), so a cog running on
past `tt_ent` would execute `tt_t` (the cog id 6) as `_RET_ ROR 0,6`, and word 0 is the `GETCT`; I note it
as a hypothesis for the bisecting rig, not a finding.

### B4. Rig / planning findings from this read

1. `S:1057` rewrites CLEARED to NOT KEPT for `IT_AUGS` only (Q2); header S:139-140 likewise.
2. `S:1567-1570` orders `hung` before `mag`: a form that both hangs and answers with another cog's mark
   prints only NO READING. The pad longs are printed raw but never judged.
3. The F21 image's 504 loaded longs carry executable copies of the later hub code (`th_ent`, `l_ent`).
4. Unexplained, recorded not chased: why a COGINIT D[5] = 1, S = 0 start of the F21 target (and not of the
   F03 reader, 56 clean no-load rows) runs foreign code.
5. Both "24 of 24" counts (EF-148 and the draft (b)) include the plain-jump rows.

---

## C. What I could not check

* A recompile of the source (the draft's v1.55.12 identity; I used the container file's size and hash only).
* Whether the board was power-cycled before the load (dispatch statement; the log carries only the
  conditional RAW NOTE; consistent with it: baselines agree and are not stale, A0).
* Hub-phase layout values beyond the printed addresses (the program ran past `tables()`).
* The mechanism by which the F21 cog $000 start reaches foreign code (B3).
* EF-193..EF-197 and EF-056/069/070 were taken from the ledger, not re-derived.
* That the downloaded image is the container `.bin` beyond the size (the log has no hash).

## D. Deviations from the dispatch's process rules

* I used compound shell forms the profile asks to avoid: pipes (`| cut`, `| head`, `| paste`, `| tr`),
  `cd … &&`, a `cat > file <<'EOF'` heredoc and a `sed -i` to write and fix three throwaway scripts in the
  scratchpad, and one `python3 -I -c` for four lines of arithmetic. No file outside the scratchpad and this
  report was changed; nothing was committed or compiled.
* A stray `Edit` call with an `old_string` that did not exist failed harmlessly (no change).
