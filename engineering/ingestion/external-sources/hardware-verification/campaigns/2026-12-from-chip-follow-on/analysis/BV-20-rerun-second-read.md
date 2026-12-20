# BV-20 async-3 re-run: second read

Program `tests/test-bv-20-async-3.spin2`, log `CB/bench/logs/headless_261219-210554.log` (L = line in it), first sitting
`headless_261219-132623.log` (F-L). CB = campaigns/2026-12-from-chip-bench. Board: P2 Edge Rev C, 200 MHz, P4/P5, nothing attached.
Every verdict below was re-derived from the raw values printed in the log, not from the VERDICT lines. Arithmetic is by hand.

## Run integrity
- 2352 rows run, K0 yes (L73), K1 yes (L75), K2 yes, edge0 113, steps 1/0 (L76), K-STAMP held both lines (L77-78), closing "133 lines above"
  and END (L154-155). Source and header agree with the prediction block (L30-43). Capture-control gate and all legs held.

## Was the cause gone?
Cause (header :83-91): at 8 clocks a bit, the first row of the IDLE group read, before its WYPIN, the Z the row before had left
($D500_0000 after NEG_8 in run 1, $AA80_0000 in runs 2, 3), so the k 2 pre-read differed between runs and kZ0 was -1.
Now the pre-read Z is $AA80_0000 with no star (L136), the k 2 and k 4 Z are $AA80_0000 (L152), and kZ0 = 5 with the read before it (k 4)
not the word: bracketed (L117). The same cell at P 12 and P 16 (L113-116) never needed the fix (the group before them ended on a $55 word)
and read kZ0 = 5 in both sittings (F-L111-117): so P 8's new value is the same value two untouched groups gave in the first sitting.
The fix is one row that writes no class value; nothing it did can write a "5" into kZ0, it only removes the run-to-run difference
in a value that is printed and starred. Rival "the PREP row biases kZ0 to 5": it would have to move the first word-in-Z read to k 5
while the pre-read stays the old Z; the P 12 and P 16 groups give the same 5 with no PREP before them. Excluded by F-L116-117.
The twin step: kZ0 5 in IDLE and in TWIN (step 0, L117); first sitting step was 6 (F-L115: -1 against 5).

## Arm B (VO-J-095), from the raw values
| P | kClr (BASE/TWIN/REL) | f | stop end f+10P | E = f+10P-113-kClr |
|---|---|---|---|---|
| 8 | 85 / 86 / 85 (L94-96) | 114 / 115 / 114 | 194 | 114+80-113-85 = -4 |
| 12 | 125 / 126 / 125 (L97-99) | 114 | 234 | -4 |
| 16 | 165 / 166 / 165 (L100-102) | 114 | 274 | -4 |
dE(12) = 0, dE(16) = 0. Also kClr = 10P + 5 exactly at all three periods; POS_8 93 = BASE + 8 (one more bit period), NEG_8 85 = BASE_8 with
f 114 (L103-104). Straddle, one frame offset, every row and run alike, steps 1/0 at every period: yes (L109-111).
Period gate (L117-120): sIN 109 at all periods, twin 1; kZ0 5 and kB1 5, bracketed (k 4 reads busy 0 and the old Z, L113-116), twin 0;
kZ0 - (sIN - edge0) = 5 - (109 - 113) = 9 = kB1 - ... = 9 at all three; f - edge0 = 1 at all three; PAIR12, PAIR16, IDLE2 gapless at one
offset start 114 (L129). The gate holds by its own rules; the verdict BUSY-CLEAR-TRACKS-STOP-END follows, AGREES with the printed line.
Verdict: BUSY-CLEAR-TRACKS-STOP-END. Not void.

## Strongest rival and what excludes it
Rival 1: busy clears a fixed 10 bit periods after the WYPIN (a counter from the start), not against the pad's stop edge. Nothing in the
log excludes it. f - edge0 is 1 at every period (L117-119), so on a lone word the start edge is a fixed distance from the WYPIN and
"10P after the start edge" and "10P after the WYPIN" are the same number (kClr = 10P + 5). The stop bit's end is seen on the pad only
where a start follows (the pair rows, L129), and those rows are not the swept rows. The program names it so: the stop end of a lone word is
"not an edge on the pad" (header :331-333). What the data exclude is "tracks the stop bit's START" (that gives dE 4 and 8).
Rival 2: the RDPIN's sampling delay changing with the period at the busy-clear event. The gate measures it only at the start-of-word step
(constant 9 at all three). A second event can differ; not excluded (header "not excluded").
Rival 3: the K1/K2 path. K1 and K2 held (L75-76): the pad lane moves k samples for k clocks, no leftover.

## Widest claim, and what the data do not show
Supported: in the cog's issue frame, an RDPIN issued 85, 125, 165 clocks after the WYPIN (bit periods 8, 12, 16) is the first to read busy 0
(the one before reads 1; twin +1, release +0), and that moment is the same fixed distance, E = -4 issue clocks, from f + 10P, the pad's
start edge plus ten bit periods, at all three periods; one more data bit adds one period (POS); the data do not change it (NEG).
Not supported: any statement of when busy clears relative to the stop bit on the pad in absolute clocks. E = -4 means a plain DRVH issued
at the same clock as the first clear-reading RDPIN reaches the pad 4 clocks AFTER the stop bit's end (edge0 + the same capture path);
a pad action issued right after the clear, by the same frame, falls later still (at least 4 clocks after f + 10P in the DRVH frame). That is
a statement about a plain DRVH, which has its own output stage (Lo); the RDPIN's own delay to its sample (Lr) and the smart pin's stage (Ls)
are not measured (header :60-63, E(8) "an issue-frame figure, no class names a pad-time offset"). So: no claim that busy clears before,
at or after the stop bit in pad time; no claim about a smart-pin pad action (WYPIN, a DIR change) issued right after the clear; the header
forbids a pad-time offset in clocks. Not tested: periods other than 8, 12, 16, words other than 8 and 9 bits, fractional periods, RQPIN busy.
Z sub-reading (printed only): Z's first change at k 21, 29, 37 and ninth at 85, 125, 165 = kClr: Z9 coincides with the first clear-reading
RDPIN at every period (L123-127), WITH-BIT-END, D = 12, 16, 20 growing by 4: Z1 and Z9 follow the end of the bit, not its start.

## Arm V (VO-J-151), repeat, value by value against the first sitting
Every V value is identical to F-L80-83, including the stars (L82-85): V_ARM mid Z8 85 end Z8 51; V_POS 85 / 51; V_NEG 85 / 85; V_ACK end 51.
D2, legs, idle gate H/H, control: held (L86-91). Verdict OVERWRITES agrees. What it says: after two unread words the byte SD:4738 names (Z >> 24)
holds w2. The whole long keeps w1 in bits 23..16 in V_ARM end ($3355_4000*, L82), V_POS ($3355_5335, L83), V_ACK ($3355_5555*, L85) so
"OVERWRITES" is about the top byte only; w1 is moved down, not erased. Bits 15..0 differ between runs (starred): unread, not claimed.
V_ACK's mid Z8 0 is no read (RQPIN not executed: whole mid $0000_0000), not a value; its OVERWRITES-AFTER-ACK rests on the end read only.
Not shown: overrun at other gaps, a third word, a stop-bit check, other periods.

## Arm K (VO-J-189), repeat
IDLE busy 0 0 1.. (k 2, 4 then 1 from k 5), TWIN same, MID all 1, TP IN 0 0 1.., DRAIN and DRAIN TWIN all 1 (L136-141): identical to
F-L134-139. D2, twins, KPOS, KNEG held (L143-147). Only changes: IDLE pre-read Z no longer starred (L136); kZ0 5 = kIN 5, SAME-K
(L153; NOT-READ in the first sitting). Verdicts CLEAR-THEN-BUSY from k 5 (IDLE), BUSY-FROM-K2 (DRAIN), NO-CLEAR-READ (MID) agree.
Shown: busy reads 0 at k 2 and 4 and 1 at k 5 on an idle transmitter (bracketed between 4 and 5; k 3 not issuable), and Z shows the
word at k 5, the same k as TESTP's IN. DRAIN reads 1 from k 2. Not shown: k 1 and 3; why the DRAIN row reads busy at k 2 while IDLE reads 0
(printed, unexplained).

## Differences from the first sitting, all of them
Rows 2352 against 2351 (the PREP row); lines 133 against 131; IDLE pre-read Z star gone; P 8 kZ0 -1 -> 5, its twin step 6 -> 0; gate
DELAY NOT SHOWN -> HELD; arm B INCONCLUSIVE -> BUSY-CLEAR-TRACKS-STOP-END; kZ0 - kIN NOT-READ -> SAME-K. Nothing else differs.

## Compared with the first read
Read after my file was finished: `analysis/BV-20-rerun.md` (first read).
Agree: all three verdicts (B TRACKS-STOP-END, V OVERWRITES, K CLEAR-THEN-BUSY / BUSY-FROM-K2 / NO-CLEAR-READ); the cause (the $AA
sweep row's Z, L136, L152) is gone; E -4 at all periods (L109-111); busy set at k 5 and clear at k 5 + 10P; kZ0 = kIN = 5 (L153); no arm void;
what E = -4 says about a plain pad action (4 clocks after the stop end in the pad-action frame) and that the read delay is not measured.
Differ, in strength not verdict: (1) the first read's rival (stop end is no edge on a lone word, the pair rows "bound it") does not
name the equivalence I found: f - edge0 is 1 at every period (L117-119), so "a fixed distance from the pad's stop end" and "10P + 5 clocks after the
WYPIN" are one reading on a lone word; the pair rows (L129) show only that a following start sits at f + 10P. I think the claim must say
"tracks the frame's end as the period changes", not "is caused by the stop bit's pad edge". (2) The first read does not say that arm V's
"OVERWRITES" is about the top byte only (w1 survives in bits 23..16 of the end long, L82-85); its table gives only Z8. Both are correct as far as they go;
mine is the fuller. (3) The first read's phrase "a plain pad action reaches the pad 4 clocks after the stop bit's last clock" is within one
clock of mine ("after f + 10P, the stop bit's end"): the edge of f + 10P is the first sample after the last stop sample; no log line decides the one clock.
Nothing in the first read is contradicted by a log line.
