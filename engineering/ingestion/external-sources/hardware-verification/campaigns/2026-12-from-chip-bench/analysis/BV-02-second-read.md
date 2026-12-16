# BV-02 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160219.log` (L = log file line), program `tests/test-bv-02-cog-core.spin2`
(S = program line). Bare board, no wires, 2026-12-15, Rev C, N = 1 board, ten arms (F, A, B, C, D, E, G, I, J, K
in run order). Second reader: every verdict re-derived from the raw log lines with each arm's pre-registered
rule (class and verdict code per arm: A S:723-804, B S:809-936, C S:941-1057, D S:1062-1135, E S:1140-1230,
F S:1235-1290 and S:402-429, G S:1295-1403, I S:1408-1464, J S:1469-1550, K S:1555-1682; engines S:1702-2521).

**Order kept.** The analysis folder held only the BV-15 files when I listed it at the start; I did not open
`BV-01.md`, `BV-02.md` or `BV-02b.md`. I read `BV-15-second-read.md` as the form only.

**Method.** Source first, then log, then
`/tmp/claude-1000/s/525132025012/scratchpad/s1/recompute-bv01-02-02b.py` (run as `python3 -I`): it parses each
arm's raw lines, re-applies the arm's class rule, and compares with the printed verdict. Its BV-02 section
printed PASS for every check and no DIFF. Cog addresses the engines' results are compared with were counted by
hand from the DAT listings (A: label and copy addresses; B: `bl_mark` = $47, `bl_cd1` = $15; D: the tight
loop after `getct` = $0F; E: `xb_pos2` = $15); each is noted where used and each agrees with a value the log
prints. Shell use: `grep`, `awk`, the script. Files written: the script and this file.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line (L212) | `--- end of report: 191 lines above ---`, whole, on one line |
| Report lines from the `=== BV-02` title (L21) to the line before L212 | L21..L211 = 191 lines, no gap, no foreign line between |
| N against count | 191 = 191: **matches** |
| `Cog0  ` lines in the whole log (`grep -c`) | 198 = 5 loader and boot lines (L13-15, L18, L20) + 191 + L212 + L213 |
| Truncated lines | `grep -c -F "[CUT]"` = 0; longest log line 255 characters against LINE_MAX 400 |
| End marker | `=== END ===` L213, then the runner's shutdown lines; 16:02:20.7 to 16:03:03.7 = 43 s inside the 120 s limit |
| Arm K timing | wrap 1 at L191 (16:02:42.078), wrap 2 at L201 (16:03:03.554): 21.476 s apart against 2^32 / 200 MHz = 21.475 s |

LOG TAIL LOST does not apply. (The header's "about 190 lines" is an estimate; the count is 191.)

---

## 1. Arm F, VO-J-102 (cog 0 at the program's first instruction against a never-used cog)

**Raw lines:** L36 (cog 0), L37 (never-used cog), L38-L41 (legs), L42 (verdict).

- Cog 0, `%0001110` read with bit 0 = CT1 on the right: CT1 = 0, CT2 = 1, CT3 = 1, SE1 = 1, SE2..4 = 0. The
  WAITCT1 bounded by a 0.5 s SETQ timeout ended as EVENT (bit 8 = 0) after 872,819 clocks (4.364 ms at 200 MHz).
- Never-used cog, `%0000111`: CT1, CT2, CT3 = 1, SE1..4 = 0. After the clears `%0000000`. After RDLUT $1FD
  `%1111`; polled again `%0000`.
- Legs, from raw: + CT (fresh CT1..3 = %111) yes; + SE (`%1111`) yes; - clears (`%0000000`) yes; - second poll
  (`%0000`) yes. All four held, reproduced.
- Comparison: `%0001110` against `%0000111` differ, in bit 0 (CT1: 0 in cog 0, 1 fresh) and bit 3 (SE1: 1 in
  cog 0, 0 fresh); CT2 and CT3 agree. -> **DIFFERS**, reproduced (L42).

Alternative paths and limits:

1. The arm reads cog 0 once (N = 1 load, one reading); a single sample cannot say whether SE1 = 1 and CT1 = 0
   repeat on another load. The header scopes it to this load path (serial RAM load, `-d` image).
2. "Never-used" rests on the arm being the program's first COGINIT (header S:438); the log does not print the
   engine's cog number. In arm G the restarted cog printed as cog 1 (L141), consistent with cog 1 being the
   lowest free cog, but that is a different arm.
3. CT2 and CT3 reading 1 in cog 0 equals the fresh cog's start value; the program does not claim they show
   residue, and neither do I. The CT1 target 4.4 ms ahead and SE1 set are the two differences; the log cannot say
   which of the boot ROM, the Spin2 interpreter or the debugger left them.
4. **An unjudged step.** L36 ends `POLLCT1 twice after it 1 1`: two POLLCT1 in a row after the wait both read 1.
   BV-01's header says a POLLCTn clears its flag (`test-bv-01-getbrk-ct.spin2` S:68-69, silicon-doc-text.txt:2138),
   which would make the second read 0. The program
   prints it and gates nothing on it (S:1253-1256). I cannot explain it from this log (a level-type CT flag, or a
   POLLCT1 that does not clear, would both give it). Raised as a finding, not chased; no verdict of this run
   reads it (arm F's own CT1 reading is the first, WAITCT1's, not a poll).

Verdict: **DIFFERS** (cog 0 `%0001110`, never-used `%0000111`; CT1 EVENT after 872,819 clocks), reproduced.
VOID: no.

---

## 2. Arm A, VO-J-090 (unit of a relative LOC field in cog)

**Raw lines:** L44-L45, L50-L51, L56-L57 (runs), L46-L49, L52-L55, L58-L61 (controls and legs), L62 (verdict).

Cog addresses, counted by hand from S:1702-1766: `va_m3` = 1, `va_c3` = 4, `va_c1` = 6, `va_p1` = 7, `va_c5` = 8,
`va_p5` = 13, `va_x3` = 40, `va_x5` = 52. The printed labels $01, $07 and $0D equal these.

- Assembled fields: printed -4, 0, +4 = label - (LOC + 1): 1 - 5 = -4; 7 - 7 = 0; 13 - 9 = +4. Control held,
  reproduced (CP-031's longs encoding in this build).
- Relative LOC landings: PA = $01, $07, $0D = the labels, in all three runs.
- Byte-copy: the program writes field = 4 x (label - (copy + 1)) = 4 x (1 - 41) = -160 and 4 x (13 - 53) = -160.
  Under a longs unit that lands at copy + 1 + (-160) = 41 - 160 = -119 -> $F_FF89 and 53 - 160 = -107 -> $F_FF95;
  under a bytes unit at 41 - 40 = 1 and 53 - 40 = 13. Printed byte-copy PA $000F_FF89 and $000F_FF95: the longs
  values, in all three runs. Neither bytes value appears.
- Sentinel control: byte-copy PA is not $A5A5_A5A5, so each patched copy ran and wrote PA. Held.
- + leg: abs -3 = $01, abs +5 = $0D (= labels), field-0 relative LOC lands on $07. - leg: abs +5+1 = $0E = label + 1.
  Held, reproduced.
- Class: LONGS in both cases, all runs; 6 of 6 -> **LONGS-UNIT**, reproduced (L62).

Alternative paths: a third unit would print neither landing, and none did. The two readings are discriminated by
exact predicted values on two independently patched words, so an accidental match is not plausible. Scope: LOC
in cog execution only; hub-exec LOC is not run (the verdict text names "in cog"). Three identical runs show
stability under one condition only.

Verdict: **LONGS-UNIT**, reproduced. VOID: no.

---

## 3. Arm B, g4-2 (ALTR before LOC, CALLD, CALLPA; ALTR before a SKIPF-skipped instruction)

**Raw lines:** L64, L68, L72 (runs), L65-L67, L69-L71, L73-L75 (legs and control), L76-L79 (verdicts).

Addresses counted by hand from S:1795-1867: `bl_mark` = 71 = $47, `bl_cd1` = 21 = $15; sentinels S1 = $5A5A_0001,
S2 = $5A5A_0002, ALT_PA = $5A, ALT_SB = $22.

| Sub-arm | Raw (every run, identical) | Rule | Class |
|---|---|---|---|
| LOC | tg $47, pa $5A5A_0002 | tg = $47 = bl_mark, PA still S2 | REDIRECTED |
| CALLD | tg $15, d $5A5A_0002 | tg low 20 bits $15 = bl_cd1, d still S2 | REDIRECTED |
| CALLPA | tg $5A, pa $5A5A_0002 | tg = ALT_PA, PA still S2 | REDIRECTED |
| SKIPF | tg $22, sa $5A5A_0002, sb $5A5A_0002 | tg = ALT_SB, both others untouched | CARRIES-ON |

Reading the SKIPF row: `skipf #%010` skips the second instruction after it, the `mov sa`; the ALTR, one instruction
after SKIPF, executes; the `mov sb,#$22` after the skipped one is the next executed instruction and its result
landed in `ba_tg` (= $22) while `ba_sb` kept S2. So the ALTR carried over the skipped instruction.
Printed verdicts reproduced (L76-L79).

Legs: the three legs and the SKIP control print only `held` (L65-L67, L69-L71, L73-L75). Their raw values
(`vb_ptg`, `vb_pdm`, `vb_ntg`...`vb_ssb`) are not in the log, so I cannot re-derive them; the four class rows
above, which are raw, show the same effect in the same engine. The SKIP control (USED-UP, EF-110) is what makes
CARRIES-ON a difference between SKIPF and SKIP rather than a general property of the rig; its raw is not
printed.

Alternative paths: every register is preset in the engine before each case (S:1796-1860), so a stale value would
read S1 or S2, not $47, $15, $5A or $22. Scope: three instructions plus one SKIPF placement, one pattern, in
cog execution.

Verdicts: LOC **REDIRECTED**, CALLD **REDIRECTED**, CALLPA **REDIRECTED**, SKIPF in cog **CARRIES-ON**. Reproduced.
VOID: no (legs held as printed; raw of the legs not in the log, see NOT CHECKED).

---

## 4. Arm C, g3-12 (WAITCT2 with a SETQ timeout, WCZ)

**Raw lines:** L81, L89, L97 (runs, one line per run with six cases), L82-L88 etc. (legs), L105-L107 (verdicts).
Printed per case: C, Z, end - target.

Every run is the same: timeout Z0 `1 1 3`, timeout Z1 `1 1 3`, event Z1 `0 0 4`, event Z0 `0 0 4`, event+1 Z0
`0 0 4`, no-SETQ event `0 0 4`; read back C 1, Z 1 after the preset, Z 0 after MODZ _clr.

- **Z class (cases 0-4).** Z after the wait: 1, 1, 0, 0, 0 against presets 0, 1, 1, 0, 0. Rule S:990-995: this is
  the Z-FOLLOWS-C pattern. Z moves to 1 from preset 0 (case 0) and to 0 from preset 1 (case 2), so Z was
  written by the wait, with both presets present. -> **Z-FOLLOWS-C**, reproduced.
- **No SETQ (case 5).** Z after the wait 0, C 0, with preset readback C 1 and Z 1 (the preset took) -> Z written
  to 0: **NO-SETQ-Z0**, reproduced. The header's own limit holds: Z = 0 cannot be told from Z = C here (both 0).
- **End clock.** Offsets are 3 on both timeouts and 4 on all three events, in all three runs. Rule S:1039-1046:
  kTo 3 < kEv 4 -> **TIMEOUT-EARLIER by 1** (kEv - kTo), reproduced (L107). The + leg "a target one clock later
  ends one clock later" is cases 4 and 3 reading the same offset (4 = 4).
- Legs from raw: C = 1 on both timeouts; C = 0 on all events; equal-target events 4 = 4; no-SETQ C read back 1
  then 0; Z capture + (1) and - (0). All seven held in every run, reproduced.

Alternative paths: the Z-capture legs show WRZ reads Z both ways, so Z = 1 on a timeout is not a WRZ artefact. The
two presets, 0 and 1, both appear on each side of the class, so a broken MODZ would read OTHER. The offset 3
against 4 is a one-clock difference in one measure (GETCT after the wait), steady across the three runs (6 timeout
and 9 event readings); it describes where GETCT lands relative to each target, as the verdict text says ("GETCT after the wait").
Scope: WAITCT2 only; WAITCT1 and WAITCT3 not run.

Verdicts: Z **Z-FOLLOWS-C**; Z with no SETQ **NO-SETQ-Z0**; end clock **TIMEOUT-EARLIER by 1**. Reproduced.
VOID: no.

---

## 5. Arm D, g3-13 (WAITINT with INT1 on CT-passed-CT1)

**Raw lines:** L109-L123 (nine run lines and six leg lines), L124 (verdict).

- + leg (all runs): ISRs 1, marker at entry 1, IRET1 $8000_0012 -> low 20 bits $12 = `loop+` $12. Held. IRET1's
  top bits $8 = C set and Z clear, which is what `cmp wi_mode,#1 wcz` leaves in mode 0 (0 < 1).
- - leg: ISRs 1, marker 0, IRET1 $4000_0014 -> $14 = `loop-` $14; top bits $4 = Z set (mode 1 = 1). Held.
- Arm (mode 2, all runs): ISRs 1, marker at entry 1, IRET1 $0000_000D = 13, `marker` $0C, `WAITINT` $0B, C 0;
  clock after marker - CT1 target = 22, - timeout target = -37,978.
- Rule S:1103-1119: count 1; C = 0 (not a timeout); 22 >= 0 (not returned early); marker 1 and IRET1 $0D lies
  in ($0C, `loop` $0F] -> class 0, **AFTER-RUNS-FIRST**, three runs the same. Reproduced (L124). The tight loop
  `vd_w2_` = $0F was counted by hand (S:2028-2062 order); `loop+` $12 and `loop-` $14 are printed and agree with
  the same count.
- Arithmetic: TG = t + 2,000 (the ADDCT1 delay, S:2073), TQ = t + 40,000 (S:2074), so TM - TQ = (TM - TG) - 38,000
  = 22 - 38,000 = -37,978. Reproduced.

Reading and limits:

- IRET1 = $0D is the `getct` itself, the instruction after the marker. The marker ran and the ISR was entered
  before the `getct`. If WAITINT had returned early, the marker, the `getct` and the `wrc` would all have run
  before the target and the interrupt would have been caught in the loop at $0F (IRET1 = $0F, clock < target);
  neither occurred.
- The printed 22 is **not** "the clock just after the marker": the `getct` ran after the ISR returned (IRET1 is the
  `getct` itself), so 22 is the target-to-`getct` distance including the ISR's five instructions and its entry and
  return. It is the "waited" proof only in the sense that it is not negative. It is not a measurement of how many
  clocks after the interrupt event the marker ran.
- Scope: WAITINT with a SETQ timeout 40,000 clocks away and CT1 2,000 away; one interrupt source; INT1.

Verdict: **AFTER-RUNS-FIRST**, reproduced. VOID: no.

---

## 6. Arm E, g2-11 (XBYTE running, TRGINT1 in bytecode routines)

**Raw lines:** L126, L130, L134 (runs), L127-L129 etc. (legs), L138-L139 (verdicts).

Every run: ISR entries 3, at the mark 1, abort 0; IRET1 + $15, P1 $0E, P2 $12; PA $3, $1, $2; next routine $0E,
P1 RET $0D, P2 RET $12. Addresses counted by hand from S:2099-2127: `xb_p1` $0C, `xb_p1r` $0D, `xb_n` $0E,
`xb_p2` $10, `xb_p2r` $12, `xb_pos2` $15.

- + leg: entry 0's IRET1 = $15 = `xb_pos2`, the second NOP after the TRGINT1 at $13, so one instruction ran first.
  Held, reproduced. - leg: the entry count stored at the mark is 1. Held. Control: 3 entries. Held.
- P1: IRET1 $0E = the next routine's first instruction -> NEXT-ROUTINE. P2: IRET1 $12 = its RET -> AT-RET. No
  entry at $1FF, no abort.
- Independent corroboration from the PA column: at P1's entry PA = 1, the bytecode of the next routine, so the next
  bytecode had already been fetched when the interrupt branch fell; at P2's entry PA = 2, its own bytecode, so the
  branch fell before that fetch. These agree with the two classes.
- Rule S:1210-1215: no `$1FF`, P1 NEXT-ROUTINE in every run -> **NEVER-AT-1FF**. Reproduced (L138; L139 prints
  P1 NEXT-ROUTINE, P2 AT-RET).

Limits (§1.5.5): this is a negative measured on one board in three identical runs at two placements in steady
XBYTE operation, with the legs run first; it supports "no branch at $1FF was observed in the tested
placements", not that none can occur. The header (S:187-190) already scopes out the first fetches after XBYTE's
start.

Verdict: **NEVER-AT-1FF**, reproduced. VOID: no.

---

## 7. Arm G, g4-21 (SETSE1 across a stop and restart)

**Raw lines:** L141-L158 (six cycles, legs), L159 (verdict).

- Cycle with SETSE1 $0000_0001 (this cog reads LUT $1FD), all three runs: esa fires on RDLUT $1FD 1, WRLUT $1FE 0,
  polled again 0 -> the `+/-` leg requires (1, 0, 0): **held**. The restarted cog's own SETSE1 then $1FD: 1:
  held.
- Cycle with SETSE1 $0000_0006 (this cog writes LUT $1FE), all three runs: esa fires on RDLUT $1FD **0**, WRLUT
  $1FE **0**, polled again **1**. The leg requires (0, 1, 0). **FAILED** (L145, L151, L157). The - leg for the
  restarted cog (RDLUT $1FD fires nothing: 0) held.
- Printed verdict: NO VERDICT (L159). Reproduced: a leg failed in every run, so the arm must withhold.

Why the leg failed, as far as the raw values say: the event was not seen by the POLLSE1 straight after the WRLUT
(`polled` 0, the P2 column) and was seen by the next POLLSE1 (the "polled again" column, 1). That
is a sampling-time defect in the rig for the write event (the flag set later than the immediate poll), not a
chip answer. The encoding is not the cause: SE_WR1FE %0_0110 is `%000_00_01AA` with AA = 10, "this cog writes LUT
address %1111111AA" = $1FE (silicon-doc-text.txt:2247), and the read form %0_0001 worked. The same immediate-poll
pattern is in `esb` (S:2293-2295, WRLUT $1FE then POLLSE1), so the restarted cog's "WRLUT $1FE" column (0 in both
cycles) carries the same defect and cannot show a surviving write setting. This is an explanation consistent with
the log, not proven by it.

Sub-reading, no verdict and no leg (a withheld verdict is never overridden from raw values): the restarted cog's
`$1FD` read fired in the first cycle (1) and did not in the second (0), `$1FC` never fired, and `flag left` was 0.
A fixed reset value would give the same pattern in both cycles; the pattern differs with what esa configured. I
state it only as the evidence a re-run (with the write event given time to set) would be designed to settle.

Verdict: **NO VERDICT** (rig defect in the write-event sample), reproduced. **VOID: yes.**

---

## 8. Arm I, g4-12 (PTRA++ and PTRB-- at a 20-bit edge)

**Raw lines:** L161-L169 (runs and legs), L170-L171 (verdicts).

Every run: $123F_FFFC `++` -> $1230_0000; $ABC0_0000 `--` -> $ABCF_FFFC; $1230_0100 `++` -> $1230_0104; no update ->
$1230_0100.

- Arithmetic: a 20-bit wrap of $123F_FFFC + 4 keeps bits 31..20 = $123 and wraps bits 19..0 ($F_FFFC + 4 = $10_0000
  -> $0_0000) = $1230_0000, the printed value; a 32-bit carry would give $1240_0000. $ABC0_0000 - 4 with bits 31..20
  kept = $ABCF_FFFC, the printed value; a 32-bit borrow would give $ABBF_FFFC. Both reproduced.
- + leg (PTRA steps by 4 inside a block) and - leg (no update leaves it): held, from raw.
- Class: WRAP-20 for `++` and for `--` in all three runs -> both **WRAP-20**, reproduced (L170, L171).

Alternative paths: the + leg shows the upper bits survive a `mov` of a 32-bit value and a normal update, so a
truncating move is not what produced $123x_xxxx. Scope: RDLONG with PTRA++ and PTRB-- only; the reads at the edge
are reads only (engine comment S:2320-2321).

Verdicts: PTRA++ **WRAP-20**; PTRB-- **WRAP-20**. Reproduced. VOID: no.

---

## 9. Arm J, g4-13 (SETQ2 before RDBYTE / RDWORD)

**Raw lines:** L173-L174, L178-L179, L183-L184 (runs), L175-L177 etc. (legs), L188-L189 (verdicts).

Every run: RDBYTE: D $5A5A_D00D, D+1 $5A5A_D11D, LUT $3C3C_C3C3 $3C3C_C3C3 (all = the sentinels); RDWORD: the same.
Plain RDBYTE D $0000_00F0; SETQ2 RDLONG LUT $C3B2_A1F0 $1122_3344; untouched D $5A5A_D00D, LUT $3C3C_C3C3 x 2.

- + legs: the plain RDBYTE wrote $F0 = the low byte of $C3B2_A1F0; SETQ2 #1 + RDLONG wrote both source longs into
  LUT[D], LUT[D+1]. Held. - leg: no read leaves D and both LUT cells at their sentinels. Held, reproduced.
- Class rule S:1479-1486: LUT cells unchanged, D and D+1 at their sentinels -> NO-WRITE, for RDBYTE and for RDWORD,
  three runs each. Reproduced (L188-L189).

What the verdict covers: the four monitored cells (D, D+1, LUT[D], LUT[D+1]) kept their sentinels. A write to any
other cell (another cog register, another LUT address, hub) is not monitored; "D and LUT keep their values" is
true of those four only. The instruction demonstrably ran in the same engine position as the plain RDBYTE of the
+ leg. This is a negative on one board in three identical runs (§1.5.5: "no write was observed", not "SETQ2 has no
effect").

Verdicts: RDBYTE **NO-WRITE**; RDWORD **NO-WRITE**. Reproduced. VOID: no.

---

## 10. Arm K, g4-8 (GETCT WC high long against the low long at a low-long wrap)

**Raw lines:** L191-L200 (wrap 1), L201-L210 (wrap 2), L211 (verdict).

Raw, both wraps:

| Engine | first low | last low | span | high H0 | step at read | low there | burst at once |
|---|---|---|---|---|---|---|---|
| even, wrap 1 | $FFFF_FFF8 | $0000_001A | 34 | 0 | 2 | -2 | highs differing 0, span 34 |
| odd, wrap 1 | $FFFF_FFF9 | $0000_001B | 34 | 0 | 2 | -1 | 0, span 34 |
| even, wrap 2 | $FFFF_FFF8 | $0000_001A | 34 | 1 | 2 | -2 | 0, span 34 |
| odd, wrap 2 | $FFFF_FFF9 | $0000_001B | 34 | 1 | 2 | -1 | 0, span 34 |

- Controls: last low - first low = $1A - (-8) = 34 and $1B - (-7) = 34 = K_SPAN; first low >= $FFFF_FF00 and last low
  <= $100: held. + leg (one +1 step, index > 0): step at read 2: held. - leg (no wrap in the burst: 0 highs
  differing, span 34): held. All reproduced.
- The "low there" arithmetic: first low + 2 x (index + 1) = -8 + 6 = -2 (even); -7 + 6 = -1 (odd). Reproduced.
- s: sE = -2, sO = -1; last unstepped read sits 2 clocks earlier: bE = -4, bO = -3. Largest low still old high =
  max(bE, bO) = -3; smallest low with new high = min(sE, sO) = -2; the bracket closes (-2 - (-3) = 1), so
  **s = -2**, on both wraps. -> LEADS by 2 clocks, reproduced (L200, L210, L211). H0 goes 0 -> 1 at wrap 1 and
  1 -> 2 at wrap 2 (the second wrap's H0 is 1), the +1 steps.
- The wraps are 21.476 s apart (section 0), as 2^32 clocks at 200 MHz require.

Limits: the 16 individual high reads are not printed; the step index and its position are, and the +1 step is
checked inside the program (`k_step` returns -1 unless there is exactly one +1 step). The result is for the
(GETCT, GETCT WC) pair as read here, on the premise stated in the header (S:240-244) that both sample at the same
point of their own execution; a constant offset in sampling cannot be told from a skew. Cog group 0-3 only. Two
wraps agree, which is repeat stability under one condition.

Verdict: **LEADS by 2 clocks**, reproduced. VOID: no.

---

## 11. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| Log integrity (N 191, END, no cut) | intact | yes | no |
| F g3-11 cog-0 residue | DIFFERS (cog 0 `%0001110`, never-used `%0000111`); CT1 EVENT after 872,819 clocks | yes | no |
| A VO-J-090 | LONGS-UNIT | yes | no |
| B g4-2 LOC | REDIRECTED | yes | no |
| B g4-2 CALLD | REDIRECTED | yes | no |
| B g4-2 CALLPA | REDIRECTED | yes | no |
| B g4-2 SKIPF in cog | CARRIES-ON | yes | no |
| C g3-12 Z | Z-FOLLOWS-C | yes | no |
| C g3-12 Z with no SETQ | NO-SETQ-Z0 | yes | no |
| C g3-12 end clock | TIMEOUT-EARLIER by 1 | yes | no |
| D g3-13 WAITINT | AFTER-RUNS-FIRST | yes | no |
| E g2-11 interrupt-xbyte | NEVER-AT-1FF (P1 NEXT-ROUTINE, P2 AT-RET) | yes | no |
| G g4-21 setse-restart | NO VERDICT (leg failed in 3 of 3 runs) | yes | **yes** |
| I g4-12 PTRA++ | WRAP-20 | yes | no |
| I g4-12 PTRB-- | WRAP-20 | yes | no |
| J g4-13 RDBYTE | NO-WRITE | yes | no |
| J g4-13 RDWORD | NO-WRITE | yes | no |
| K g4-8 GETCT WC skew | LEADS by 2 clocks | yes | no |

**VOID list:** arm G (g4-21). Cause: the `+/-` leg for the $1FE-write setting reads (esa fires on $1FD, on $1FE,
polled again) = (0, 0, 1) against the required (0, 1, 0) in all three runs: the write event was seen one poll too
late. The encoding is right (silicon-doc-text.txt:2247); the same immediate poll sits in `esb`, so the restarted
cog's write-event column cannot be read either. A re-run needs the write event given time to set before it is
sampled.

**Points where I could not reproduce a printed value:** none. Every printed class, offset, landing address,
arithmetic value (-37,978; s = -2; -119 and -107 as $F_FF89, $F_FF95; the 34-clock spans) recomputes.

**Findings I could not explain (raised, not chased):**
1. Arm F, L36: `POLLCT1 twice after it 1 1` (section 1, point 4). Unjudged by the program.
2. Arm D: the printed "clock after marker - CT1 target" (22) is read after the ISR returned, not after the marker
   (section 5), so the header's description of it as "the clock directly after the marker" does not hold for this
   result.

## 12. NOT CHECKED

- A recompile and the built binary's hash (no hash in the log).
- That the log came from the intended build and load.
- Arm B: raw values of the + leg, - leg and SKIP control (only `held` is printed).
- Arm F: the cog number the never-used engine ran in; why cog 0 differs.
- Arm K: the 16 raw high reads per burst (only the step index and the position are printed).
- Hand-counted cog addresses (A, B, D, E, listed in Method) were counted, not read from a listing file; each
  agrees with a printed value (A: the labels $01 $07 $0D and the landings; B: the printed tg values; D: `loop+`
  and `loop-`, `marker`, `WAITINT`; E: P1 RET $0D, next $0E, P2 RET $12).
- The Silicon Doc line numbers the program cites, except :2246-2247 (read for arm G).
- Whether any result holds on another board, revision, clock or load path.
