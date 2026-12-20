# BV-27 adc-reset-z: second read

Program `tests/test-bv-27-adc-reset-z.spin2` (VO-J-192, the Z part), log `CB/bench/logs/headless_261219-210622.log` (L = line).
CB = campaigns/2026-12-from-chip-bench. Board P2 Edge Rev C, 200 MHz; U = P25 (group 0) and P29 (group 1), A = U+1, B = U-1 driven
by the cog (the %11001 B pin an NCO clock pin); nothing attached. The first sitting for this question is BV-25 (EF-405: IN only, Z not claimed).
Scripts (re-derive all 180 runs): `/tmp/claude-1000/s/184978638686/scratchpad/second572/bv27.py` (classes, legs, controls, per cell) and
`bv27_f.py` (R1, F1, F2 against Z0). Run: `python3 -I bv27.py <log>`. Output: 60 rows, 180 runs parsed, 10 cells, 0 gate failures.

## Run integrity
Load exit 0, END (run-summary L621-626), 126 lines "above" and END at the end of the log. All 5 gates (IN, CLOCK, OWN, + leg, - leg) held in
every cell by my own re-derivation (not only the printed "held" lines): IN 7 reads per run equal the level the row says (the lv byte
$3D/$3F H rows, $42/$40 L rows, my want_lv); OWN Z1 = Z0 and Zp not Z0 in all 180 runs; CLOCK: %11001 flag highs 684/684 per stretch (2 or more
needed), the other settings 0/0; + leg UPDATED and - leg R1 to R4 all = Z0 in all runs; Z0 not 0 in every main (H) RESET row run.

## Re-derived per setting (class rule: cls() at source :474-487, applied to Z0, R2, R3, R4 of each run)
| Setting | main row (input high first) | mirror (low first) | cell verdict |
|---|---|---|---|
| %11000 SINC2 sampling | Z0 $100, R1..R4 $100: HELD | Z0 0, R1..R4 0: SAME-ZERO | HELD, both groups |
| %11000 SINC2 filtering | Z0 = R1..R4 (e.g. $07996000, run-dependent): HELD | HELD (e.g. $02B90000) | HELD, both groups |
| %11000 SINC3 filtering | HELD (e.g. $0057C000) | HELD | HELD, both groups |
| %11001 SINC2 sampling | Z0 $40, R1..R4 $40: HELD | 0 throughout: SAME-ZERO | HELD, both groups |
| %11010 scope | Z0 $FF, R1 (24 clocks after DIRL) 0, R2..R4 0: CLEARED | Z0 0, all 0: SAME-ZERO | CLEARED, both groups |
All three runs of every row alike in class, both groups alike. My re-derivation agrees with all five printed VERDICT lines (L102, L113, L124,
L135, L146). Not VOID. Readings: rows 0-5 are L31-L36 onward (row 0 L31, row 36 L67, row 48 L79).

## Does it answer what the first run left open? The cause it was fixed for
The BV-25 rows could not tell hold from clear because the input was constant, the clock stopped, or the input fell with DIR (header :16-23).
Here the input and clock live on other pins that stay driven and the input is changed while U is in reset. Two things must both hold for
HELD to be read: R3 (input flipped, in reset) equals Z0, and the same flip with DIR high (+ leg) moves Z: in every held cell R3 = Z0 in the
RESET row while the + leg's R3 is 0 (H) or the high value (L), e.g. %11000 sampling $100 against 0 (row 0 L31 against row 1 L32). So the
pass is for the reason the row was built for, not another: Z does not follow the input in reset, in either direction (mirror rows read 0
with the input high at R3: SAME-ZERO, and scope main reads 0 at R2 and R4 with the input HIGH). Not a pass for another reason.

## Per setting: what happens to Z in reset and at the next start
| Setting | in reset | first read after IN rises at the next start (F1) | F2 after T |
|---|---|---|---|
| sampling %11000 | unchanged at 24 clocks (r1 =Z0) and ~1,000, through both input flips | neither Z0 nor 0: $2343 $5766 $0B89 (H), $656F $4B94 $31B9 (L), same values in both groups | = Z0 ($100 / 0) |
| SINC2 filtering | unchanged | neither (e.g. $02D32AF7 against Z0 $07996000) | neither Z0 nor 0 (e.g. $00AAE000, $01BAE000, $02CAE000 for the three H runs) |
| SINC3 filtering | unchanged | neither (e.g. $04794914) | neither |
| %11001 | unchanged, clock running throughout (684 flag highs) | neither: $5FAE $1B5E $570D (H), $41B4 $37A2 $2D91 (L) | = Z0 ($40 / 0) |
| scope %11010 | 0 already at the first read (24 clocks), stays 0 with input high (R2, R4 of main) and with input flipped | main: $F1 (below Z0 $FF) in all 6 runs; mirror: the IN wait timed out (t 1) and F1 = 0 | main $FF; mirror 0 |
Caveat on "a first read after DIRH": the program takes no read directly after DIRH. F1 is the first read after IN rises (or after the
time-out), so it is a first new report, not the register at DIRH. What it shows: that first report is not the held value in the held
modes, and not 0; it is not explained here (the header's EF-403 premise, carried integrators, would fit; not tested). Printed only;
no class rests on it. I do not claim what RQPIN returns in the clocks between DIRH and the first report.

## Strongest rival and what excludes it
Rival A (held): RQPIN in reset returns a stale copy while the register behind it is cleared or restarted; held and cleared differ inside.
Nothing in the log excludes it: the header says so (:117-118); F1 not equal Z0 fits either. Widest claim: the value RQPIN returns is
unchanged, not that a register stands still.
Rival B (held): R3 and R4 read the old value because the input never reaches U in reset (a gated input), so Z "holds" only because nothing
can update it. That is part of the meaning of "holds in reset"; the program cannot separate it from a frozen register, and does not need to.
Rival C: the held value is a leftover from a prior row (EF-399). Excluded by OWN: Zp (preamble, the opposite input level, DIR high) differs
from Z0 in all 180 runs and Z0 moved with this row's input (Zp 0 to Z0 $100); the HELD Z0 is this row's.
Rival D (scope cleared): Z reads 0 because the scope Z is only ever a live sample register, absent in reset, i.e. a gated read. Not excluded;
same meaning as clear for a reader of RQPIN.
Rival E: two groups are one copy. The filter Z values and F1 values are identical between group 0 and 1 per run (e.g. rows 12 and 18). That
is a deterministic rig with equal history, not a shared pin, because pins and rows differ; but it means the two groups are not independent
evidence of chip variation: their agreement is of one sequence repeated on two pins. Say so.

## Widest claim, and what the data do not show
Per setting (this chip, 200 MHz, two pin groups, nothing attached, digital neighbour as input): DIR low leaves what RQPIN reads in Z unchanged
for %11000 (SINC2 sampling, SINC2 filtering, SINC3 filtering) and %11001 for about 1,000 clocks after DIRL (R2) and through R3 and R4 (up to about
2T + 1,000 clocks: about 9,000 clocks in the sampling modes, about 330,000 in filtering), whatever the input does, and reads 0 in %11010 from the
first read 24 clocks after DIRL, whatever the input does. At the next start the first new report is not the held value. Not shown: a longer
reset; IN (EF-405); ADC input rather than a digital neighbour; other X, pins, VIO; a chip reset or power-up; why F1 differs (unexplained);
RQPIN between DIRH and the first report; whether the held register is frozen or only its read is; %11001's clock rate (only that it runs);
%11001 held value $40 against sampling $100 differ by the mode's own scale, not a result about reset.

## Compared with the first read
Read after my file was finished: `analysis/BV-27.md` (first read).
Agree: all five verdicts and both groups (HELD x4 settings, CLEARED scope), no failing leg or control in 180 runs (my script is a separate
parse), the Z0 values, scope R1 = 0, the 684 clock flag highs, F1 differing from Z0 and between runs, F2 = Z0 in sampling and
differing in filtering, the not-tested list, the claim "RQPIN goes on returning the last report, whatever the input does; scope returns 0".
Differ: (1) The first read says SAME-ZERO rows "say nothing in the sampling and scope settings" and the verdict rests on the high-first rows. For
held against cleared that is right. For updated against not updated it is not: the mirror row's R3 is read with the input high and is 0 (sampling
and scope), where the + leg of the same cell reads $100 / $FF, so a Z still following the input is excluded in that direction too. (2) The first
read's "Scope: F1 $F1, F2 $FF" holds for the high-first row only. In the low-first scope rows, in both groups and all three runs, the wait for
IN to rise timed out (t 1) and F1 = F2 = 0 (rows 51 and 57, L82 and L88); it is printed, unexplained, and no class reads it. (3) The first
read puts the F1 difference down to carried integrators (EF-403) as "agrees with EF-356 to EF-358"; I did not check those entries and call it
unexplained; F1 is also not a read directly after DIRH, it is the first read after IN rises. (4) I add that the two groups give identical F1 and
filter Z values per run, so they are one repeated sequence on two pins and not independent chip variation. Nothing in the first read is
contradicted by a log line; (1) and (2) are additions, in my reading corrections of emphasis.
