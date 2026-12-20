# BV-21 output-timing-3 re-run: second read

Program `tests/test-bv-21-output-timing-3.spin2`, log `CB/bench/logs/headless_261219-210606.log` (L = line). First sitting
`headless_261219-132635.log` (F-L). CB = campaigns/2026-12-from-chip-bench. P2 Edge Rev C, 200 MHz, P6-P9, nothing attached.
Scripts: none needed beyond a text diff of the two logs with time stamps cut (`/tmp/claude-1000/s/184978638686/scratchpad/c21_3/a.txt`,
`b.txt`, `v1.txt`, `v2.txt`; `diff a.txt b.txt`, after `sed 's/before:/p0:/'` on a.txt for the relabelled column).

## Integrity
K capture control held (L36: lane 0 / lane 1 edge k samples for k, release twin 71/71, KN7/KN9 0 edges, KI inverts). Every leg and control
line of arm Z and ZS is "held" (L257-259, L289); PREP rows read Z $0 before the shapes, after ZC, after ZCD, after ZS (L255). 316 lines.

## Repeat arms G, I, F, P against the first sitting, value by value
Diff of the two logs (times cut): every line of arms G, I, F, P and K is byte identical; the only differences are the title (output timing 3),
the byte counts, the header lines of the prediction block, and added lines: 54 set C edge lines for arm G (print only), the PREP line, arm Z's
rewritten rows and the ZS block. So the verdicts repeat exactly: G VARIES at all eight cells (set F shifted by 2, 3, VARIES, 11 / VARIES; set C
OTHER; L90-162), I LAST-EDGE-COMPLETE at X 8 and pulse/cycle, LAST-EDGE-CUT at transition X 16 (L178-251), F ONE-PER-UPDATE sawtooth frame 0,
OTHER triangle frame 0 (highs 1..2, rise to rise 131071..131072), NONE at frame 8 (L307-325), P NO-DRIVE-AT-TT00 twice (L331, L336).
I did not re-derive these arms' decision code (they are a repeat of accepted entries EF-393, -394, -396, -397; "agree" rests on identity of
every raw line with the first sitting). I did not analyse the new set C edge lines (33 to 36 edges from sample 72 at every offset,
printed only);
they are not part of the repeat.

## Arm Z, shape X $0002_0003 Y 1 (VO-J-194): was the cause gone?
The cause (header :73-90): ZC rows ran before the shapes and left $5A5A_A5A5 in Z, so p 0 read the seed and p 1 differed between runs;
the control "Z, C alike" failed. Now ZC and ZCD run after the shapes (their line L254 is printed first), a PREP row before the first shape leaves
$0 (L255), the control holds (L259), p 0 reads 0/0 (L260 text: "p0:0/0Z"), and p 6..27 and 400 all 0/0 for RQPIN and RDPIN (L260-263): the
shape reads ZERO like the other three (identical to the first sitting's three shapes after the relabel "before" to "p0"). The fix removes
the leftover from the shape's first row; it cannot produce a zero by itself in the later points: those rows were already 0 in the voided log
from d 7 on. What the fix does not do: it does not make the zeros mean "the mode writes 0" (see below). Verdict ZERO, agrees, not void.

## Arm Z with ZS: raw values (RQPIN, three seeded readings per cell, all alike; seed = $5A5A_A5A5)
| shape | p0 | p1 | p2 | p3 | p5 | p23 (d 400) | pE (DIRH, no WYPIN, d 400) |
|---|---|---|---|---|---|---|---|
| X $0002_0003 Y 1 (L290) | seed | seed | seed | seed | 0 | 0 | seed |
| X $0002_0003 Y 3 (L292) | seed | seed | seed | seed | seed | 0 | seed |
| X $0000_0008 Y 1 (L294) | seed | seed | seed | seed | 0 | 0 | seed |
| X $0000_0008 Y 3 (L296) | seed | seed | seed | seed | seed | 0 | seed |
Read points in pad samples (L291-297): X $0002_0003 p1 93, +1 each (p3 95, p5 97), p23 487; X $0000_0008 p1 93, +2 each (p3 97, p5 101);
WYPIN at 87. Train on lane 1 (the P8 pad, p 23 row): X2 Y1 rise 90 fall 91; X2 Y3 three pulses, last fall 97; X8 Y1 rise 88 fall 96;
X8 Y3 one high 88 to 112. Every verdict CLEARED with + leg held (p 0 read the seed) and - leg held (all 84 seed runs read the seed back,
L289): agree with the printed lines.

What follows from them:
1. Before the train and into it, Z of a pulse/cycle pin is not written by the mode: the seed survives DIRH, the WYPIN and the train's first
   clocks (p1..p3 in all four shapes; p5 also for both Y 3 shapes, i.e. 10 and 14 clocks after the WYPIN; the X2 Y3 read at sample 97 is the train's last fall, the X8 Y3 read at 101 is 11 samples
   before its fall at 112). DIRH alone does not clear it: pE reads the seed 400 clocks after DIRH with no train.
2. After the train Z is 0: p23 is 0 in all four, a value no other row wrote, so the 0 is written (or the register cleared) by the train.
3. The clearing is not a fixed time after the WYPIN. At the same read time (p5: d 10 for X2, d 14 for X8) Y 1 reads 0 and Y 3 reads the seed.
   It follows the train's length. Rival "the WYPIN's Y data itself clears" cannot be split from "the train's end": the same variable.
4. Bounds. Y 1: the change falls after the p3 read and by the p5 read: X2 in (95, 97] (p 4, sample 96, is not read), X8 in (97, 101]. Against
   the train's last pad fall (91, 96): 4 to 6 samples after for X2, 1 to 5 for X8: both fit one delay of 4 to 5 clocks after the last pad
   fall, which is not shown, only compatible. So the seeded points tie the change to the end of the train (the Y 1 pulse's completion),
   within 2 to 4 clocks of resolution. For Y 3 only a lower bound exists (after p5: 97 / 101) and an upper bound at 487; the Y 3 X8 read at 101
   falls inside the high (88 to 112), so Z still held the leftover with the train 11 clocks from its end.
   Nothing bounds the change between p5 and p23 for Y 3, nor reads p4, p6..p22 for any shape.

## What the zeros in the unseeded rows mean (here and EF-395)
Unseeded rows chain: each of a row's three runs, and each row, follows a row that ended with a train, and a train's end leaves Z 0 (point 2;
PREP lines L255). So a 0 at a point where the leftover is already 0 is a leftover, not the mode's reading. The voided log fits exactly:
its p 1 (d 6) read the seed in run 1 and not in others, and d 7 on was 0 because the row before it had ended a train (F-L, header :91-94);
ZS reads the seed at d 7 and d 8 (p2, p3) when the row follows a seed. Consequences for EF-395's claim "Z = 0 at every point 6 to 48 and
at 400, during and after the train": the zeros at 400 clocks stand as a train-written 0; the zeros before the clear (d 6..8 or 10 at least)
are leftovers, so those points show that the mode does not put a count or Y-remaining in Z there only by the seeded rows (the seed stayed),
not by the 0s. The unseeded zeros at p6..p22 are mode-written for Y 1 (cleared by p5) and undetermined for Y 3. At no read point
(unseeded p0..p23, seeded p0, 1, 2, 3, 5, 23, E) did Z hold Y, a count or a remaining count: that holds. C was 0 in all unseeded rows.
Not shown: RDPIN seeded (ZS reads RQPIN only), other X, Y, TT; whether DIRL or a cog stop clears (EF-399 premise); p4, p6..p22.

## Strongest rival to "train end clears Z"
A time-based clear that depends on Y only through train length in time is the same claim. A rival of a clear at a fixed time after the
WYPIN is excluded by the Y 1 / Y 3 twin above. A rival "RQPIN directly after the seed run cannot see a clear because of read timing"
is excluded by p23 and Y 1's p5. Nothing excludes that the clear is tied to the IN/flag event, which EF-332/EF-335 put about 5 clocks
before the pad edge, rather than the pad: the read-point mapping to pad samples is the program's (t + kOff), not measured here.

## Differences from the first sitting, all of them
Shape X2 Y1: NO VERDICT -> ZERO (both reads); p0 label and meaning (not a reset state; p0 reads the leftover); ZS block new; set C edge
lines added; PREP line added; lines 248 -> 316. Nothing else differs.

## Compared with the first read
Read after my file was finished: `analysis/BV-21-rerun.md` (first read).
Agree: every verdict (Z ZERO all four shapes and both reads, ZS CLEARED x4, p E "not cleared without a WYPIN", G, I, F, P as in the first
sitting); the void is gone (L255, L259-L263); both tables of seeded values and pad samples are the same as mine, including the 4-6 and 1-5
clock windows after the last fall for Y 1; the Y 1 / Y 3 twin at p5 (d 10, d 14) that ties the change to the train and not to the WYPIN
or DIRH; that EF-395's zeros during the train are leftovers; no change in G, I, F, P or the three sound Z shapes (my normalised diff
agrees); set C counts 33 + j and 17-18 (my grep of the printed lines gives the same counts).
Differ: (1) the headline "sets it to 0 when the train is over" is shown for Y 1 only (the change lies within a few clocks after the last
fall). For Y 3 the last seed read is at sample 97 (X $0002_0003, the last fall) or 101 (X $0000_0008, 11 samples before the fall at 112), and the next
read is at 487: a clear inside the train after 101 is not excluded. The first read's own third bullet says as much; the headline is wider than the data.
(2) The first read says the unseeded 0 "during the train" is the row before's value; for Y 1 the zeros at p6..p22 are after the train and after
the clear, so they are the mode's own 0 (and also the leftover); only p1..p3 (p1..p5 for Y 3) are certain leftovers. (3) I add that the voided
log fits the same mechanism: p1 seed in run 1 then 0 in later runs, because each run follows a train that ended and left 0; the first read does not use it.
(4) The first read states the set C toggling as "the pin toggles on its own from the WRPIN until the WYPIN" from counts; it notes that only six edges
are printed. I did not test that; counts agree, the reading is an inference by both of us.
