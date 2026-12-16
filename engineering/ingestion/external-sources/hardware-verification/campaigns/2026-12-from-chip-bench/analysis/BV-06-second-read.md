# BV-06 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160333.log` (L = log file line), program `tests/test-bv-06-streamer-events.spin2` (S = program line).
Bare board, nothing attached, 2026-12-15, Rev C, N = 1 board, 3 fresh-cog runs per row. Source at HEAD (`git status` on `tests/` is
clean) is the version run; the binary hash is not in the log. Second reader: every verdict re-derived from the raw log values with the
program's own rules (`tw_ok` S:779-792, `s_cls`/`arm_s` S:1061-1202, `arm_p` S:1263-1439, `arm_f` S:1490-1607, `x_variant` S:1652-1789,
`arm_z`/`z3_cls` S:1848-2071; engine S:2102-2448).

**Order kept.** Written without opening `CF/analysis/BV-04c.md`, `BV-05.md` or `BV-06.md`; no other reader's analysis or script was read.
`BV-15-second-read.md` was opened as the form only.

**Method.** `/tmp/claude-1000/s/525132025012/scratchpad/s3/recompute_bv06.py` (reads the log only): integrity counts; arm S dt and step cells; arm P dS, dN, dT,
dTN and steps; arm F's 33-point rows; arm X's sweep strings; Z1, Z2, Z3 rows; each verdict re-applied by the program's rule.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Title `=== BV-06` | L21 |
| Closing line | L165 `--- end of report: 144 lines above ---`, whole |
| Report lines L21..L164 | 144, contiguous; N = 144: **matches** |
| Truncation | `[CUT]` 0; longest report line 304 against LINE_MAX 400; no row carries a `*` (runs differ); the only `!` marks (timeout) are the two `19967!` cells of Z3 `$FFFF_FFFF` (L155, L157), expected there |
| Engine failures | no "(an engine cog did not report done ...)" line; no `not run` leg line (the one "not run" hit is the arm Z preamble text, L133) |
| End marker | `=== END ===` L166 (96 ms after the closing line); runner shutdown follows |
| Run time | 1.4 s (L13 to L166), inside "under 4 s"; the header's "about 145 lines" is an estimate, the count is 144 |
| Checkpoints | none in this program; the closing count is the tail check, and it holds |

LOG TAIL LOST does not apply.

## 1. Arm S, g1 idle start (XZERO and XCONT given to an idle streamer, against XINIT)

Raw (L41-L45), dt in clocks; steps = twin / release (twin = WAITX #1 for #0 before the command, release = WAITX #1 before the WAITXFI):

| Rate | n | dt XINIT / XZERO / XCONT | XZERO - XINIT | XCONT - XINIT | Steps XINIT, XZERO, XCONT |
|---|---|---|---|---|---|
| `$8000_0000` | 16 | 26 / 26 / 26 | 0 | 0 | 1/0, 1/0, 1/0 |
| `$4000_0000` | 8 | 26 / 26 / 26 | 0 | 0 | 1/0 x3 |
| `$2000_0000` | 8 | 42 / 42 / 42 | 0 | 0 | 1/0 x3 |
| `$1000_0000` | 8 | 74 / 74 / 74 | 0 | 0 | 1/0 x3 |

Controls and legs recomputed: XINIT of count 1 took 16 (L41); every XINIT row took more (26, 26, 42, 74), so each wait ended on the XFI (D2). The rows scale with rate as 10 + n / rate:
16 -> 26, 8 at 1/2 -> 26, 8 at 1/4 -> 42, 8 at 1/8 -> 74; count 16 less count 8 at `$8000_0000` = 26 - 18 = 8 (L41, L46; SD:1296 gives 8). - leg: XINIT 16 with data `$FFFF_FFFF` = 26 =
the same row without data: held (L48). + leg: the XINIT twin ends later (twin step 1 at every rate): held (L47). Control: every one-rollover XINIT ran out (L49). Resolution line (L51): all twelve cells yes.

By `s_cls` (S:1061-1086), equal dt with both rows resolving one clock = SAME-START at each rate for XZERO, and for XCONT at `$8000_0000` only (where every clock is a rollover whatever the
phase, S:1290). **Reproduced:** L52-L55 XZERO less XINIT SAME-START at all four rates; L56 XCONT less XINIT at `$8000_0000` SAME-START. The slower-rate XCONT cells (L57: 0, 0, 0) are a sub-reading
by the program's own wording.

Alternative paths: the equality is an equality of end clocks to one clock under a one-offset twin; starts that differ by 2 or more clocks and cancel, or a delay common to all three forms, are named
blind spots (S:132-137, 185-186). Rate, count and prior are as run; XSTOPped streamers are not covered.

## 2. Arm P, g1 idle NCO phase (XCONT after prior A against XZERO after A)

Raw dt for XZERO / XCONT (L62-L71):

| Gap WAITX | After A + SETXFRQ `$0800_0000` | After B | After A + SETXFRQ `$8000_0000` (start-clock dT) | Prior at `$8000_0000`, none (dTN) | Steps (six pairs) |
|---|---|---|---|---|---|
| 0, 1, 2, 3, 100 | 74 / 66 at each | 74 / 74 at each | 26 / 26 at each | 26 / 26 at each | all 1/0 at each gap |

So dS (XCONT - XZERO after A) = -8 at all five gaps; dT = 0; dTN = 0; XZERO after A = XZERO after B (74 = 74) at all five gaps; XCONT after B = XZERO after B at all gaps (L83: 0 0 0 0 0). dN (no SETXFRQ
while idle, gap 0, n 16) = 31 - 32 = -1, steps 1/0 (L73); the same with a SETXFRQ of the prior's own rate gives -1 too (L83). Buffered pair (L72): with SETQ `$0800_0000`, 154 / 146 (-8, differ);
D2 pair, no SETQ, 112 / 111 (-1, differ).

Legs and controls: + leg (buffered XCONT and XZERO end on different clocks): 154 against 146, held (L74). - leg (XZERO after A = after B at every gap): 74 = 74 five times, held (L75). Control (every prior ran out): held (L76).
Gates of a named reading: dT = dTN = 0 at every gap and every start-clock step 1/0 (L78-L79: yes); XZERO and XCONT after A, with SETXFRQ, steps 1/0 at every gap (L79: yes).

By the rule (S:1409): `nNeg` = 5 of 5 gaps and dN < 0, with the start-clock gates met: **KEEPS-PHASE**. Reproduced (L81). Sub-reading HELD (L82): XCONT after A has dt 66 at every gap, 0 to 100 clocks of idle: reproduced.

Reading beyond the rule: XCONT is sooner than XZERO only after the prior that leaves a phase (A), not after B; XZERO is the same after A and B; the start clocks are the same. That separates a carried phase from a start
difference or a rate effect. The observed -8 and -1 equal the model values the header derived for a kept `$4000_0000` (S:225-231); the header says no leg rests on them, and the log does not show which phase value is kept.

Alternative paths: a phase carried only through the SETXFRQ values given here; rates other than `$8000_0000` for dT/dTN; priors other than A and B (the program says so, S:257-269).

## 3. Arm F, g1 SETXFRQ takes effect mid-command (XINIT 8 at `$0400_0000`, SETXFRQ `$8000_0000` at w = 16..48)

Recomputed from L86-L108: reference dt = 266 at all 33 w (266 = 8 x 32 + 10); arm dt = 38 ... 70, rising 1 per w; arm ts = 26 ... 58; dA = arm - reference = -228 ... -196, all 33 negative; latest SETXFRQ stamp 58 < the reference's XFI at 266 (D2).
+ leg: SETXFRQ `$8000_0000` before the XINIT ends at 38 < 266 (L99), held. - leg: SETXFRQ `$0400_0000` before the XINIT ends at 266 = the reference (L100), held. Control: the reference ends on 266 at every w (L86), held.
Steps (L90-L93): reference twin 1 and release 0 at every w; arm twin 1 and release **1** at every w (so `bRes` is no, as printed in L105).

By the rule (S:1595): `nNeg` = 33 = `F_WN` and `tsMax` < the reference's XFI: **MID-COMMAND**. Reproduced (L106). The rule needs no step for a present difference (S:127).

The qualification line that the program prints and does not gate (L107-L108): a SETXFRQ of the unchanged rate `$0400_0000` mid-command, less the reference: 0 at all 33 w. The same SETXFRQ instruction mid-command, with no rate change, does not move the end:
the early end is therefore attributable to the new rate. That is the control that matters for this verdict; it held.

**What the raw values do not show.** The arm's release step is 1 at every w, which `tw_ok` reads as "the XFI was already set when the WAITXFI was entered"; arm dt less ts is a constant 12 (L98), which is the wait path, not the rest of the count. The values bound the end
of the command to no later than about ts + 10 for all w, with 0 or 1 rollover already done at 1/32. They do not tell whether the remaining rollovers ran at the new rate or the command was ended by the SETXFRQ; the verdict text says "the rate changed in the command", which is
the mechanism the program's other conditions fit, not a number the raw lines separate. A SETXFRQ to an intermediate rate (end = ts + remaining x 2, say) would separate them; none was run (the header lists "changes between other rates" as not excluded).
Also: dt less ts reads 12, which the program's own `(floor)` marker (S:1545, "11 or less", header "10 or 11") does not flag; I cannot reconcile 12 with that stated floor from the log, and nothing gates on it.

## 4. Arm X, g1 poll swept across its event (POLLXMT, JXMT, POLLXRO)

Sweep strings (L111, L118, L125), 32 offsets one clock apart, same in all three runs (no `*`):

| Variant | k range | Reading per k | K | C | L | T | Changes | K -> C | First K / last C |
|---|---|---|---|---|---|---|---|---|---|
| POLLXMT | 14..45 | K x14 then C x18 | 14 | 18 | 0 | 0 | 1 | 1, between k = 27 and 28 | 14 / 45 |
| JXMT | 14..45 | K x14 then C x18 | 14 | 18 | 0 | 0 | 1 | 1, same place | 14 / 45 |
| POLLXRO | 106..137 | K x17 then C x15 | 17 | 15 | 0 | 0 | 1 | 1, between k = 122 and 123 | 106 / 137 |

Control: the stamp before the first poll steps exactly 1 clock per k (22..53, 22..53, 114..145, all 32 differences = 1), and every row's commands ran out on XFI. + leg ("0,1" with the first poll well before the event) and - leg ("1,0" well after) held at all three variants
(L113-L114, L120-L121, L127-L128). D2: both a KEPT and a CONSUMED run, one change between neighbours, which is KEPT to CONSUMED (L116, L123, L130).

By the rule (S:1786-1789): `nKC` = 1, `nChg` = 1, no L or T anywhere: **NONE-LOST** at all three. Reproduced (L117, L124, L131). The K -> C boundaries sit at first-poll starts of 37/38 (XMT) and 132/133 (XRO) clocks after the first GETCT, inside the windows the header derived (XMT set within 34..48; XRO no earlier
than 130, S:314-323), as the straddle needs.

Alternative paths: the verdict is read over one event at one-clock steps of the first poll's position, with the second poll fixed 28 clocks later (64 for XRO); a different spacing, WAITXMT/WAITXRO, JNXMT and other rates and counts are not run (named, S:349-350).

## 5. Arm Z, g3-21

**Z1, XSTOP of a running command** (L134-L143). Rows `a0 x0 a1 x1 x2`: arm (XINIT 1000, XSTOP) 0 1 1 1 0; + leg (XINIT 64, no XSTOP) 0 1 1 1 0; - leg (XINIT 1000, no XSTOP) 0 1 0 1 1; idle XSTOP row 0 0 0 0 0.
+ leg a1 = 1 and - leg a1 = 0: held (L139-L140). Control: XINIT 64 alone reaches its XFI at 72, before the + leg's a1 stamp at 88; the - leg's XFI at 1008 is after its a1 stamp at 88: held (L138, L141).
The arm's a1 = 1 and the - leg's (same command, no XSTOP) a1 = 0 with a0 = 0 before the XSTOP: **RAISES-XFI**. Reproduced (L143). The arm's x2 = 0 against the - leg's 1: no further rollover after the XSTOP (the sub-reading reads NO-XRO-AFTER, with the - leg's x2 = 1 as its D2). XSTOP on the idle streamer reads a1 = 0 (sub-reading).

**Z2, an XINIT while a command is buffered** (L145-L154). Rows `m0 m1 dt`: arm 0 1 72; + leg 0 1 80; - leg 0 0 1040; lone XINIT 64 reference 0 0 72. + leg m1 = 1, - leg m0 = m1 = 0 and 1040 > 80 (control): held (L149-L151). D2: the arm's m0 = 0 (L152).
Arm m1 = 1: **RAISES-XMT**. Reproduced (L153). The lone XINIT of 64 from idle (reference) reads m1 = 0 and the same dt (72): the XMT is raised by the XINIT over a buffered command, not by an XINIT alone; the program prints the reference and does not gate on it. The arm's dt less the lone XINIT's is 0 (L154):
the buffered XCONT 64 did not run after the XINIT (a printed value, "not a reading of absence" by the program's own words).

**Z3, SETXFRQ above `$8000_0000`** (L155-L164). D = dt(32) - dt(16): `$8000_0000` 42 - 26 = 16; `$4000_0000` 74 - 42 = 32; `$8000_0001` 42 - 26 = 16; `$A000_0000` 52 - 31 = 21; `$C000_0000` 73 - 41 = 32; `$FFFF_FFFF` 19967! and 19967! (a wait at the limit).
Steps of both rows of every value that did not time out (`$8000_0000`, `$4000_0000`, `$8000_0001`, `$A000_0000`, `$C000_0000`): 1/0 (L157); the `$FFFF_FFFF` rows read `0!/0!`. + leg D(`$4000_0000`) = 32 > 16 (held, L158); - leg (data `$FFFF_FFFF` at `$8000_0000`) D = 16 = 16 (held, L159); control held (L160).
Classes by `z3_cls` (S:1848-1872): `$8000_0001` D = 16 with steps 1/0 for both value rows: SAME-RATE; `$A000_0000` 21 > 16: SLOWER; `$C000_0000` 32 > 16: SLOWER; `$FFFF_FFFF` timeout: NO-XFI-IN-WINDOW. Reproduced (L161-L164).

Alternative paths: Z1 reads XFI 26 clocks after the XSTOP (a raise later than the read is not excluded, S:414-416); Z2 reads XMT 44 clocks after the second XINIT; Z3 reads 16 rollovers over 32 only; other values are not run.

## 6. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| Log integrity | whole; N = 144 = count; no engine failure | yes | no |
| S XZERO less XINIT, `$8000_0000` | SAME-START | yes | no |
| S XZERO less XINIT, `$4000_0000` | SAME-START | yes | no |
| S XZERO less XINIT, `$2000_0000` | SAME-START | yes | no |
| S XZERO less XINIT, `$1000_0000` | SAME-START | yes | no |
| S XCONT less XINIT, `$8000_0000` | SAME-START | yes | no |
| P g1-idle-phase | KEEPS-PHASE (dS = -8 at gaps 0, 1, 2, 3, 100; dN = -1; dT = dTN = 0) | yes | no |
| F g1-setxfrq-mid | MID-COMMAND (class; mechanism not separated, section 3) | yes | no |
| X POLLXMT | NONE-LOST | yes | no |
| X JXMT | NONE-LOST | yes | no |
| X POLLXRO | NONE-LOST | yes | no |
| Z1 XSTOP of a running command | RAISES-XFI | yes | no |
| Z2 XINIT over a buffered command | RAISES-XMT | yes | no |
| Z3 `$8000_0001` | SAME-RATE | yes | no |
| Z3 `$A000_0000` | SLOWER (D = 21 against 16) | yes | no |
| Z3 `$C000_0000` | SLOWER (D = 32 against 16) | yes | no |
| Z3 `$FFFF_FFFF` | NO-XFI-IN-WINDOW | yes | no |

**VOID list:** none.

**Points where I could not reproduce a printed value:** none in any verdict, difference, step, count or boundary. Two observations the program does not predict, recorded and not gating: arm F's dt less ts = 12 against a stated floor of 10 or 11 (section 3); the model values -8 and -1 agree with
the header's model, which the header says no leg rests on.

## 7. NOT CHECKED

- That the built binary is the HEAD source: no hash in the log (`bench/build/test-bv-06-streamer-events.bin`, 36,959 bytes, built 16:02, before the run).
- Runs 2 and 3 of every row: only run 1's values are printed; "every run" rests on the program's own `*` marker (none printed) and `rowRep`.
- Arm F's mechanism (new rate for the remaining count versus an ended command); rates, counts, priors and gaps other than those run; the buffered-start part of the hint; XRL (the program names these as not run).
- Z1 and Z2 flags raised later than their reads (about 26 and 44 clocks after the XSTOP / second XINIT).
- Anything about a pin or DAC: no streamer command here drives one (mode `$4000_0000` + count, no pin output, no DAC).
- That the board was the Rev C board named in the dispatch (the log prints only `Prop_Ver G`).
