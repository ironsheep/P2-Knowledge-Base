# BV-20 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261219-132623.log` (L = log line), program `CF/tests/test-bv-20-async-2.spin2` (S = source
line). Bare board, P4/P5, nothing attached, Rev C, N = 1, 2026-12-19. Second reader. **Order kept:** sections 0-6 were
final before I opened `CF/analysis/BV-20.md` or `first-a/`; the comparison is section 7.
**Method.** Script `/tmp/claude-1000/s/184978638686/scratchpad/second-c/bv20.py` (`python3 -I`, parses the log lines
above, recomputes the V legs, E(P), dE, the period gate, the K strings). Rules read in S:119-409 (outcomes, legs, gate
basis), V S:2111-2194, B S:2382-2694, K S:2761-2954, engine S:2969-3201.
**Build.** `sha256sum CB/bench/build/test-bv-20-async-2.bin` = `b63d6f9a60b3cb1f68637afb2701888fe57fbde28c8381ce81934298832e8572`.

## 0. Log integrity
`* Hi! from FLASH *` L15; download L18; report title L21, closing L152 prints 131, lines L21..L151 = 131 (script);
`=== END ===` L153. **One line is cut:** L77 (the K-STAMP line) ends `start-of-word [CUT]` at the 400-character limit, so the
yes/no of K-STAMP for the start-of-word rows and arm K's own rows is not printed; it stands only as the decided
`-- held` labels L106 (B control) and L140 (K control), which print only when the booleans were true (S:2601, 2876).

## 1. Arm V, VO-J-151 (receive, two words, no acknowledge between)
Printed L80-L83: V_ARM mid Z8 $55, end Z8 $33; V_POS $55/$33; V_NEG $55/$55; V_ACK mid not read, end $33 (script
recomputes the top bytes from the whole longs: equal). Legs L87-L88, control L89, D2 L84, idle gate L86, capture
control L85, verdict L90: **OVERWRITES** (S:2176). Agrees by the rule. **VOID: no.**
*Break attempts.* Stale Z: the receiver's Z survives from the row before, so a repeated top byte could be stale
(V_POS end $33 follows V_ARM end $33). It is not: V_POS mid reads $55 first (changed from the stale $33), so $33 at the
end is a new capture; V_NEG end $55 follows V_POS $33, so it is fresh; V_ARM mid $55 differs from boot 0 and from the
$33 left by its own earlier runs. A rig that cannot fail: the - leg (V_NEG, one word) keeps $55, so $33 needs w2.
A window too short: IN raised at 191 and 271 (L83) = two captures 80 apart; the mid read falls between (D2).
*What the label says more than the rule.* OVERWRITES is decided on the top byte only (`Z >> 24`, S:1158). Z is a
32-bit register: run 1's end longs hold w1 one byte below w2 (byte 2 = $55 in L80, L81, L83), so w1 is moved down, not
lost. Whether that holds in every run is not printed (V_ARM and V_ACK end longs are starred, bits not shown). Low bits
are unexplained: V_POS end low 16 bits `$5335` is not mid>>8 (`$4CD5`; script), V_ARM end has bit 14 set (`$3355_4000`).
**Claim:** "With two 8-bit words received 8 clocks a bit, gapless, and no RDPIN or AKPIN between them, a read taken
after both returned the second word in Z's top byte (Z>>24 = $33 in 3 of 3 runs, against $55 at the mid read); one
word alone left $55; an acknowledge between the words gave the same $33." **Limits:** one rate, one gap, 8-bit words;
`unread` means not acknowledged (V_ARM does a quiet RQPIN at X+118); no row has w1 untouched by any read or ack; no
stop-bit check. **Not tested:** other gaps, a read at another point, 9..32-bit words. **Log prints enough:** the Z8
labels have raw cells (L80-L83); the survival of w1 does not (one run, starred).

## 2. Arm B, VO-J-095 (busy clear against the stop bit on the pad, P 8, 12, 16)
Raw (script, L92-L110): kClr 85/125/165 (BASE), twin +1, release 0 at every period, f 114 (twin 115, release 114),
edge0 113, E = f+10P-edge0-kClr = -4 at all three (kClr-(f-edge0) = 84/124/164 = 10P+4), dE 0 and 0, POS-BASE8 = 8,
NEG = BASE_8 in kClr and f; legs L128-L130 held; P 8 equals EF-353 (85, -4; L120). Printed verdict L131:
**INCONCLUSIVE (DELAY NOT SHOWN)**. Agrees: `bShown` (S:2509-2522) needs kz >= 0 at every period and L115 has
kZ0 = -1 at P 8. **VOID: no** (legs and controls held, so not NO VERDICT); the cell is a rig defect, below.
*Cause found in the source.* `kz_pre` (S:2447) returns -1 at once when the group's **pre-read Z** differs between
runs. P 8's IDLE group does: pre-read Z `$D500_0000*` (L134), k 2 Z `$D500_0000*` (L150). The transmitter's Z keeps
the last shifter state of the word before it (EF-380: `$AA` word ends `$D500_0000`, `$55` ends `$AA80_0000`). Run 1 of
that group follows the last sweep row, NEG_8 (`$AA`); runs 2-3 follow run 1 (`$55`). TWIN (`$AA80_0000`, L135) agrees.
Pre-read Z `$9980_0000*` (L137, after `$33` rows) is the same effect. So P 8 kZ0 is "not read", and the label
`kZ0 -1 at the floor` (L115) is wrong: -1 is unread, not a floor read. This also blanks the kZ0/kIN sub-reading (L151).
*What the printed numbers do and do not show.* kB1 is read and bracketed at 3 of 3 periods, kB1-(sIN-edge0) = 9/9/9
(L115-L117), f-edge0 = 1/1/1, PAIR12 and PAIR16 gapless at one offset (L127), kZ0 = 5 bracketed at P 12 and 16 (9, 9).
The program's gate needs kZ0 at all three or none; it is not met, so **no TRACKS-STOP-END or -START may be stated**;
dE 0/0 (L110) is printed, not classed. The sub-reading E(P) AFTER-STOP-END-ISSUE (L120) is a printed reading only.
**Claim an accepted entry could state:** "At bit periods 8, 12 and 16, the first RDPIN reading busy clear issued 85,
125 and 165 clocks after the WYPIN (twin +1, release 0 at each), which is 10P+4 after the start bit's first pad sample
less the DRVH edge offset; the period gate did not hold (P 8's Z start-of-word cell not read), so the arm is
INCONCLUSIVE and does not separate the stop bit's end from its start." **Limits:** one word ($55), P4/P5, issue frame;
a lone word's stop end is not an edge on the pad (pairs only); no absolute Lr/Ls/Lo. **Not tested:** RDPIN delay at the
busy-clear event versus period (S:305-313); other word sizes; fractional periods.
**Smallest rig change:** run one unprinted `$55` row (3 runs, any sweep point) between the last sweep row and the
IDLE P 8 group (row table S:575-588), so run 1 sees the same Z history as runs 2-3. It adds rows only; no arm reads
that row; K-STAMP, K0 and the legs never read the IDLE pre-read Z. (Alternative: a per-row "Z equals the word" long in
`collect`; it changes a gate definition, so it needs a new pre-registration.)

## 3. Arm K, VO-J-189 (busy at k = 2, 4..24 after a WYPIN)
Strings L134-L139 (script: 22 values each, zeros then ones). Controls L140 held, + leg L141-L142, - leg L143-L144,
D2 L145 yes (IDLE pre-read 0, MID 1, DRAIN last poll 0, twins equal). Verdicts L146-L148, all agree.
- **IDLE: CLEAR-THEN-BUSY** (0 at k 2 and 4; 1 from k 5 to 24); TWIN and TP (P4's IN) identical. VOID: no.
- **DRAIN: BUSY-FROM-K2** (1 at every k; pre-read 0, IN 1; DRAIN TWIN identical). VOID: no.
- **MID: NO-CLEAR-READ-IN-K-2..24** (busy 1 at every k, pre-read 1). VOID: no. It shows only that no 0 was read; busy
  was already 1 before the WYPIN (D2), so it says nothing of when a WYPIN sets busy.
*Break attempts.* Stamps fix the issue offsets (L77/L140). The register `c_` is rewritten each run; every fresh cog
starts at 0, so a missing read would print 0, but IDLE prints 1s from k 5 and `kIN`'s TP string rises at k 5 (L137).
IDLE and DRAIN differ at k 2 and 4 on the same instruction pair; **unexplained**: the differences between the two
groups are an earlier word, IN already 1 and a warm state (L138), and the log cannot separate them. The IDLE claim
therefore carries "the first word since DIRH, IN low".
**Claims:** IDLE: "On an idle transmitter at 8 clocks a bit, the first word since DIRH, RDPIN WC issued 2 and 4 clocks
after the WYPIN read busy 0, and from 5 clocks (the served 'three clocks after' example) to 24 it read busy 1, in 3
of 3 runs." DRAIN: "After a first word's busy was polled clear, a WYPIN's busy read 1 from the first RDPIN this
engine can issue (2 clocks)." **Not tested:** k 1 and 3 (S:315-322); other rates, words, a WYPIN at another frame point.
**Log prints enough:** yes (22 raw values, pre-reads, stamps as `held`).

## 4. Summary
| Arm | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| V VO-J-151 | OVERWRITES (top byte w2; w1 one byte lower in run 1) | yes | no |
| B VO-J-095 | INCONCLUSIVE (DELAY NOT SHOWN); cause: P 8 Z cell stale-history | yes | no (one cell is a rig defect) |
| K IDLE / DRAIN / MID | CLEAR-THEN-BUSY (k 5) / BUSY-FROM-K2 / NO-CLEAR-READ | yes | no |
Unexplained: V low bits; why DRAIN reads busy at k 2 and IDLE does not. NOT CHECKED: recompile (arbiter did); EF-353,
EF-380 text beyond the lines quoted; the served pages.

## 7. Compared with the first read (`BV-20.md`, opened only after sections 0-6 were final)
| Cell | First read | Mine | Agree? |
|---|---|---|---|
| V | OVERWRITES, not void | same | agree |
| B | INCONCLUSIVE (DELAY NOT SHOWN); P 8 kZ0 term a rig defect; no class awarded | same | agree |
| K IDLE, DRAIN, MID | CLEAR-THEN-BUSY (k 5), BUSY-FROM-K2, NO-CLEAR-READ | same | agree |

No verdict differs and none of mine changed. Agreements worth naming, each derived by me before reading: the B cause
(`kz_pre` S:2447, P 8 pre-read Z `$D500_0000*` after the `$AA` sweep row, EF-380's end states), the cut line L77
and its `held` stand-ins L106/L140, the same smallest fix (one `$55` row before KG_I8), the refusal to adopt the
"gate would have held, so TRACKS-STOP-END" arithmetic (they print it as arithmetic only; I do the same), IDLE versus
DRAIN unexplained, and the V limit that Z[23:0] is not claimed.
Differences, all of emphasis or addition, none a conflict:
- I name the printed label `kZ0 -1 at the floor` (L115) as wrong (-1 is "not read"); they do not.
- I record that "OVERWRITES" is decided on the top byte only and that run 1's whole longs hold w1 one byte below
  (L80, L81, L83) while V_POS's low 16 bits (`$5335` against mid>>8 `$4CD5`) and V_ARM's bit 14 stay unexplained; they say
  only that Z[23:0] is not claimed. They write "the printed `$55` in bits 23..16 is run 1's"; I read the same.
- I check the stale-Z hazard for V (a repeated top byte could be the previous row's) and clear it row by row; they do not.
- I say V_ARM's quiet RQPIN is a read, so "unread" means "not acknowledged" and no row leaves w1 wholly untouched.
Statements of theirs my derivation does not support: none in BV-20. Not checked by me: their sections 5-6 (EF-353 and
EF-380 reproduction at three periods, the served-page lines). The cut line count: they say 400 characters, I first
wrote 401 (a leading space in my script's strip); corrected above.
