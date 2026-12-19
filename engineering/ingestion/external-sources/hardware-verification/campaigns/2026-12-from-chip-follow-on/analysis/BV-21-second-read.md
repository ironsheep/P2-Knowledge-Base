# BV-21 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261219-132635.log` (L = log line), program `CF/tests/test-bv-21-output-timing-2.spin2`
(S = source line). Bare board, P7/P8/P9, nothing attached, Rev C, N = 1, 2026-12-19. Second reader. **Order kept:**
sections 0-6 were final before I opened `CF/analysis/BV-21.md` or `first-a/`; the comparison is section 7.
**Method.** Script `/tmp/claude-1000/s/184978638686/scratchpad/second-c/bv21.py` (`python3 -I`): recomputes G's set F
readings from the printed edges, I's classes, Z's points, F's rises, P's gaps. Rules read: S:120-428, G S:1319-1593,
I S:1650-1892, Z S:1966-2175, F S:2243-2507, P S:2548-2652, engine S:2894-3050.
**Build.** `sha256sum CB/bench/build/test-bv-21-output-timing-2.bin` = `697337f8d6df5717c250828bd98f5da92852dcc6da8f83766007afac4ed59030`.

## 0. Log integrity and the capture control
`* Hi! from FLASH *` L15; report L21..L268 = 248 lines (script), closing L269 prints 248; `=== END ===` L270; no `[CUT]`
line (grep 0). K control L33-L40 HELD: first edges 71/71..78/78 (k steps 1), release twin 71, KN7/KN9 0/0, KI levels 0/1
(twin 72, release 71), stamps 6 6 6. All arms read through it.

## 1. Arm G, VO-J-182 (WRPIN with DIR already high; X 3, 4, 8, 12; Y 1)
Printed: eight `VARIES` (L84, L87, L90, L93, L96, L99, L102, L105). From the printed first edges (script): set F S1:
SHIFTED n = X-1 at X 3, 4, 12 (L82, L85, L91), VARIES at X 8 (e mod X 3 3 3 3 7 7 7 7, L88); S2: n = 2 at X 3 (L94),
VARIES at X 4, 8, 12 (j 0 starred, L97, L100, L103). Set C: first edge **72 in every S1 and S2 row** (L83, L86, L89, L92,
L95, L98, L101, L104), one sample after the WRPIN's pad sample 71 (slot E T0+64, kOff 7) and 31 before the earliest
WYPIN's (103). OTHER follows only if some row's lane-1 edge count is not one; **the log prints first edges only**, so
the cause of OTHER is inferred (the transition's own second edge is likely), not shown; nor are twin rows printed.
Agrees by the rule (S:1579-1582). **VOID: no** (S0 legs and controls held L51-L81; S0 in set C = set F, L106; the S1/S2
rows' control is read in `g_eval`, S:1503, so it held wherever the verdict is not NO VERDICT).
*Break attempts.* Lanes low at sample 8 is a decided control, so the pad rose at the WRPIN; the edge cannot be the
WYPIN's. Set F is not history-free: it leaves the earlier transition rows before S1, and the starred S2 j 0 cells are the
first row after another X (run 1 sees that history, runs 2-3 run 1's). VARIES has two causes: set C disagrees at every X;
set F alone is not repeatable at S1 X 8 and S2 X 4, 8, 12. S1 X 8 and X 12 edges are 107 and 119 (12 apart, L88, L91):
not a grid of 8; unexplained.
**Claim:** "A WRPIN issued with DIR already high on a transition pin (X 3, 4, 8, 12, Y 1) did not give a repeatable start
(VARIES in all 8 cells): after an NCO run and scrub the pad's first edge was at the WRPIN itself (sample 72), before any
WYPIN, at every X and offset; after a clean engine start the S1 edges at X 8 and the S2 edges at X 4, 8, 12 differed
between offsets or runs." **Limits:** Y 1, P8, one board; set F's n = X-1 values are printed values inside VARIES cells,
**not** part of the claim. **Not tested:** other modes, other DIR histories, set C's edge counts. **Log prints enough?**
F values yes; set C's count no. **Smallest print change:** add `RF_L1N` and `RF_F0+1` to `g_print` (S:1527-1543).

## 2. Arm I, VO-J-186 (act on IN: A = DIRL, B = WRPIN #0)
Printed classes L121-L194 reproduce (script): transition X 8 COMPLETE, X 16 CUT; pulse all COMPLETE; legs, controls held.
**VOID: no.** Raw (L116, L126, L136, L146): every transition row has C's edges and one more, the act's fall, 8..14 after
the last edge (A 12, 14, 12, 10; B 10, 12, 10, 8). The X 8 and X 16 Y 1 rows are **identical** (`C n 1 at 104 | A n 2 at 104
116 | B n 2 at 104 114`, L116, L136).
*A class name that says more than its rule.* Transition CUT/COMPLETE compares the act's own fall (fixed by the poll path,
`act GETCT` T0+114..162, L122 etc.) with X: 12 >= 8 COMPLETE, 12 < 16 CUT, same pad data. No scheduled edge is missing in
any transition row; SD:3995 says the pin stays in its output state after the last transition and no source gives that
level a length X. **LAST-EDGE-CUT for transition X 16 is the threshold, not a chip result.**
*What the rig reaches.* IN leads the pad edge by 5 (99/104, L122; 107/112, L162; EF-335 agrees). The act's pad effect
lands 13 to 19 clocks after IN's rise (99 -> 116/114, L116; 131 -> 146/144, L146; a cross-lane figure, L39 lane offset 0) and
8 to 14 after the last transition edge; in pulse rows the fall is already on the pad (112) when the act issues (T0+120,
L162). The act never precedes the edge it could cut: COMPLETE means "an act 8+ clocks later leaves it", not "acting on
IN is safe". **Claim:** "On a transition or pulse/cycle pin (Y 1, 3; X 8, 16), code that polled P8's IN (TESTP, 6 clocks a
pass) then issued DIRL or WRPIN #0 left every scheduled pad edge in place; the pulse's high had C's length in all 8 act
rows." **Limits:** act 13-19 after IN; no Spin2-speed poll; the transition CUT/COMPLETE words are not claims. **Not tested:**
an act inside the 5-clock lead. **Smallest rig change:** replace the poll by a sweep of the act's issue offset from the
WYPIN (as arm K does), reading where an edge first goes missing; new rows only, no other arm touched.

## 3. Arm Z, VO-J-194 (RQPIN, RDPIN on a pulse/cycle pin)
ZC and ZCD `$5A5A_A5A5` held (L197). X `$0002_0003` Y 3 and X 8 Y 1, Y 3: all 23 points Z 0, C 0, 3 of 3 runs, both reads
(L210-L229; script: none starred, none non-zero) -> **ZERO**, six verdicts agree. X `$0002_0003` Y 1: **NO VERDICT**
(L203, L205), control FAILED (L201), agrees by the rule.
*Cause found.* RQPIN p 0 reads `$5A5A_A5A5` in all runs and p 1 (d 6) `$5A5A_A5A5*` (L202): the ZC rows run just before this
group (S:1981-1992) and Z survives the DIR-low scrub and a new WRPIN/WXPIN, so the group control "Z alike" (S:2012) fails.
The RDPIN rows are alike and all 0 (L204) but follow RQPIN rows that cleared Z, and the verdict is group-level. **Rig
defect; that group void**, not a chip repeatability result. For the six ZERO groups their "before DIRH: ZERO" (L211 etc.)
is a 0 left by earlier pulse rows, not a reset state; the reads from d 6 to 400 stand. Reads inside the train: X 2/3 Y 3
p 1-4 (samples 93-96, train 90-97, L206); X 8 Y 3 about 10 (93..111, train 88-112, L222); X 8 Y 1 two (L214); X 2/3 Y 1 none.
**Claim:** "On a pulse/cycle pin (X `$0002_0003` Y 3; X 8 Y 1, 3) RQPIN and RDPIN returned Z 0 and C 0 at every read from 6
clocks after the WYPIN to 400, during and after the train; the same read path returns a written long (ZC)." Observation, one
group: "a repository value stayed in Z through DIR-low scrubs until a pulse train ran." **Not tested:** Y > 3, reads before 6
clocks, Z after a long idle. **Smallest rig change:** run the ZC rows after the groups (S:1981-1985); `bZc` is read after all
rows (S:1996), so no class changes, and F reads no Z.

## 4. Arm F, VO-J-188 (sawtooth, triangle, Y = 0, base 1)
Frame 0 rows alike in 3 runs, twin +1, release 0; SEAM held (L232, L245); L-row D2 held (L234, L247).
- **Sawtooth: ONE-PER-UPDATE** (L239): rises 65607, 131143, 196679 = pD + F_L, 2F_L, 3F_L (script), each high one clock.
- **Triangle: OTHER** (L252): 72 73 (a one-clock high at pD+1), 131143 131145, 262215 262217 (two-clock highs), gaps
  131071..131072, highs 1..2; the rule needs one high length and one d (S:2468). The 4th high is not printed (n 8, six kept).
- **Frame 8, both: NONE** (L244, L257): R n 0 in 1,016 samples; D2 holds (H edges to 1020, L240, L253).
**Claim (sawtooth):** "With frame 0, Y 0, base 1, a sawtooth pin put a one-clock high on the pad at each of three frame ends,
65536 clocks apart, and none in 1,016 samples at frame 8." Triangle: one high per update after a start-up high at pD+1,
lengths 1 and 2; not ONE-PER-UPDATE. Agrees by the rule; VOID: no. Limits: base 1; read through P9. Not tested: other Y,
bases; more than 3 updates.

## 5. Arm P, VO-J-196 (TT %00 versus %01, frame 8, Y 4)
Both modes **NO-DRIVE-AT-TT00** (L263, L268): R0 n 0, level 0 (L259, L264); U1 119 (triangle) and 238 (sawtooth) edges, last 1020;
UN 0; PC and PCA 71 87 103 (gaps 16 16, script). Agrees; legs, control held; **VOID: no.** **Claim:** "With TT %00 (no P_OE),
DIR high, base 1, frame 8, Y 4, neither mode put an edge on the pad in 1,016 samples, 3 of 3 runs, with twin and release
twin; TT %01 gave 119 and 238." **Limit:** a constant low is what a floating pad and a pad driven low by OUT both read; the
arm shows "no PWM edge", **not** "the pad is not driven". **Not tested:** OUT high before the mode (would separate them).

## 6. Summary
| Arm | Verdict | Printed reproduced | VOID |
|---|---|---|---|
| G, 8 cells | VARIES (set F partly SHIFTED; set C edge at the WRPIN) | yes | no |
| I, 16 act rows | transition X 8 COMPLETE, X 16 CUT (threshold only); pulse COMPLETE | yes by rule | no |
| Z, 4 groups x 2 reads | ZERO in 6 cells; X 2/3 Y 1 NO VERDICT in 2 | yes | that group: yes (stale Z) |
| F | sawtooth ONE-PER-UPDATE; triangle OTHER; frame 8 NONE | yes | no |
| P | NO-DRIVE-AT-TT00 both | yes | no |
Unexplained: set C's edge count; S1 X 8 spacing 12; why a repository value stays in Z; the triangle start-up high.
NOT CHECKED: recompile (arbiter did); EF-333/335/339/100 bodies; served pages; the From-Chip hint (a lead, not cited).

## 7. Compared with the first read (`BV-21.md`, opened only after sections 0-6 were final)
All five arms agree in verdict, VOID status, cause and fix (G VARIES, I threshold-only CUT, Z stale Z with ZC run later,
F, P). None of my verdicts changed. Differences:
- **Z claim wording.** Their claim says reads "before DIRH" returned Z 0 (their section 4). Not supported as a chip result:
  the first shape's "before" read is `$5A5A_A5A5` (L202), so a "before" 0 elsewhere is what earlier pulse rows left; their
  section 5 shows the cause. Cut "before DIRH" from the claim.
- **Arm I timing.** Their "13 to 17 clocks after IN" subtracts a T0-relative GETCT stamp from a sample index (kOff 7 apart),
  not a same-frame figure. My 13-19 and 8-14 are cross-lane readings the program labels "not compared" (L122). Both of us
  conclude the act cannot precede the edge.
- **Arm F documents.** They state the contradiction with SD:4048, SD:4065 ("a zero will always output a low") at frame 0;
  I did not. I agree: Y 0 sawtooth puts one-clock highs on the pad. EF-339 extension: I did not check its body.
- **Arm G.** They add that 72 is a multiple of every X run (a first base-period boundary after the WRPIN would also give
  72) and that twin rows are not printed, so whether 72 steps with slot E is not shown; I had not said either. Their
  "no n as a result" is right: **my first claim sentence put set F's n = X-1 into the claim, my own error against the rule
  not to narrow after the result; I removed it (section 1).** The verdicts are unchanged.
- I add: set F is not history-free (starred S2 j 0), S1 X 8 spacing 12, the Z "before" caveat for six groups, and P read as
  "no PWM edge" with the OUT-high row as the separating test.
Statements of theirs my derivation does not support: the "before DIRH" clause; "13 to 17 clocks" as a clean number. Not
checked by me: their section 9 (served YAMLs, EF-333 reproduction, EF-100) and the LED-run note.
