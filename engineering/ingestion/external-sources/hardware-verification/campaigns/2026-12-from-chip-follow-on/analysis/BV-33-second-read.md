# BV-33 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-155951.log` (L = log file line), program
`CF/tests/test-bv-33-cordic-accuracy.spin2` (S = program line). Bare board, nothing attached, 200 MHz, N = 1 board,
2026-12-22. Second reader.

**Order kept.** Sections 0 to 5 were written before `CF/analysis/BV-33.md`, the retrospective or the first reader's
scripts (`cordic_raw.py` included) were opened; the comparison is the last section.
**Method.** Script `/tmp/claude-1000/s/339677076628/scratchpad/second585/bv33.py` (`python3 -I`, log and program as
arguments), integers only, 200-bit fixed point, no series and no floating-point function for any exact value: sine and
cosine by half-angle square roots and a product over the bits of the angle; `atan2` by bisection on those rotations;
length by `isqrt`; log2 by repeated squaring; 2^x by a product of repeated square roots of 2. It rebuilds every
argument from the header's rules, parses every result (case and raw lines) and recomputes every printed figure.
**Build.** `sha256sum CB/bench/build/test-bv-33-cordic-accuracy.bin` =
`03350495690740dd211eb5e35846bd839bb01373eeef7b110835873a79ffb95d`.

## 0. Log integrity
L19 download completed. From the title (L21) to the line before the closing one: 926 lines; L947 prints 926. 787 raw
lines, every line's sum correct. Points with a result: 4188, 4204, 4236, 4236 (cases included). Argument hashes of my
rebuilt arguments equal the logged ones for all four instructions.

## 1. Outcomes as pre-registered (S:68-81, S:1080-1090)
Per result: LARGEST-ERROR e | MATCHES-NONE (2^28 LSB or more) | INCONCLUSIVE (runs differ) | NO VERDICT (leg or
control failed); LOG TAIL LOST. Class rules in code: S:1033-1069 (NO VERDICT tested first, then INCONCLUSIVE, then
the larger of |greatest| and |least| over the table's points only, gross or not).

## 2. Legs and controls
| Item | Log | Raw or label | Result |
|---|---|---|---|
| + QROTATE, QVECTOR: EF-185's examples | case lines L28-L30, L72-L78 | raw results | returned exactly, 3 and 7 |
| + QLOG, QEXP: the unit | L117-L121, L148-L152 | raw | exact on all five each |
| - 3.2500 | L60, L64, L105, L109, L141, L172 | raw: 0.0000 -> -3.2500 | holds, 6 results |
| - 2^29 | L62, L66, L107, L111, L143, L174 | raw: points and errors named | holds, 6 results |
| runs differ | L56, L101, L137, L168: 0 | count made on the chip; run 2 not printed | label |
| empty reads 0, and the deliberate one seen | same lines; L58 etc. | 0 is a count; "seen" is a label | hold |
| arguments' hash | same lines | recomputed by me | equal |
| table's hash | L68, L113, L145, L176 | label; I compared all 992 entries instead | - |

The source's table against my values: **992 of 992 entries identical**.

## 3. Verdicts, re-derived
The 6 table maxima, their points, the 0.5/1/2 counts, every by-magnitude pair and every by-quadrant pair printed
(L45-L54, L90-L99, L133-L135, L164-L166) are reproduced from the raw results and my exact values.

| Result | Verdict (L69-L177), mine the same | Largest over grid + 4,096 random (mine) | greatest / least | |e| <= 0.5, 1, 2 of n |
|---|---|---|---|---|
| QROTATE X | LARGEST-ERROR +0.8660 | 0.8987 | +0.8987 / -0.8660 | 4093, 4176, 4176 of 4176 |
| QROTATE Y | LARGEST-ERROR +0.8660 | 1.0302 | +0.8660 / -1.0302 | 4093, 4175, 4176 of 4176 |
| QVECTOR length | LARGEST-ERROR -0.4978 | 0.6421 | +0.4992 / -0.6421 | 4147, 4192, 4192 of 4192 |
| QVECTOR angle | LARGEST-ERROR -1.0693 | 1.1497 | +0.4368 / -1.1497 (mean -0.342) | 2775, 4106, 4192 of 4192 |
| QLOG | LARGEST-ERROR -0.5028 | 0.6761 | +0.6761 / -0.6442 | 3941, 4224, 4224 of 4224 |
| QEXP | LARGEST-ERROR -2.3321 | 2.3796 | +1.3567 / -2.3796 | 4015, 4173, 4219 of 4224 |

QEXP by whole part of the exponent: 0..23 within 0.51 (greatest +0.4972, least -0.5061), 24..27 -0.5568/+0.5212,
28..29 -0.9189/+0.7325, 30..31 -2.3796/+1.3567.

**The printed verdict figures are not the largest errors in this log**: five of six are exceeded by the random
results, and the case lines (excluded from maxima by design) show QROTATE Y +1.1416 (case 4, `$7FFF_FFFF`,
a = `$FFFF_FFFF`, returns -2 for -3.1416), X -1.0000 (case 10) and QLOG -0.9549 (case 6). Over every result in the
log that has a representable exact value, leaving out x = `$8000_0000`: X 1.0000, Y 1.1416, length 0.64, angle 1.15,
log 0.96, number 2.38 LSB.

## 4. The four cases with x = `$8000_0000`
| Case | Arguments | Returned | Exact | Representable |
|---|---|---|---|---|
| QROTATE 5 (L33) | x = `$8000_0000`, y = 0, a = 0 | 0, 0 | -2^31, 0 | yes |
| QROTATE 6 (L34) | x = `$8000_0000`, y = 0, a = `$8000_0000` | 0, 0 | +2^31, 0 | X no |
| QVECTOR 9 (L81) | x = y = `$8000_0000` | 0, 0 | 3037000499.98, `$A000_0000` | yes (unsigned) |
| QVECTOR 10 (L82) | x = `$8000_0000`, y = 0 | 0, 0 | 2^31, `$8000_0000` | yes (unsigned) |

**Rig or chip.** *Arguments not what is printed:* the case lines print the argument buffer and the hash over it
matches. *Result never written:* the engine writes results in order with one pointer and cases 4, 7, 8 and 11 beside
them are non-zero. *Empty read:* 0 counted. *One run only:* run 2 agreed (label). So the zeros are what `GETQX` and
`GETQY` returned. No other point in the run has an operand `$8000_0000` in x or y (random vectors are shifted right
at least 1, grid values are smaller), so nothing else tests it. Not run: `$8000_0000` in y alone, x = `$8000_0001`,
other y or angle with x = `$8000_0000`. SD's text (:3372, "32-bit signed (X,Y)") states no excluded value. The log
does not say why.

## 5. Attack, what is not shown, EFs
**Attack on the figures.** *Wrong table:* excluded by an independent method, all 992 entries, and the random figures
never used the table. *Results shifted or stale:* one command at a time, empty reads 0, and 16,944 results all within
2.38 LSB of the exact value of their own argument (outside the four above and the cases that do not fit), which a
misaligned buffer could not give. *Corrupted print:* 787 line sums, 926-line count. *Run-to-run equality* rests on
the chip's own comparison.

**Not shown:** a bound; errors at arguments not run; another chip or clock; overlapped or hub-executed commands;
an interrupt between command and read. QLOG's and QEXP's + legs show the unit only.

**Claim sentence.** "Over 4,096 pseudo-random and a grid of arguments per instruction, at 200 MHz on one Rev C board,
the largest errors seen were: QROTATE X 0.90, Y 1.03 (1.14 at one end-of-range case); QVECTOR length 0.64, angle 1.15
(mean -0.34); QLOG 0.68 (0.96 at D = `$FFFF_FFFF`); QEXP 2.38, growing with the exponent (within 0.51 for whole parts
0..23). With x = `$8000_0000`, `QROTATE` (y = 0, two angles) and `QVECTOR` (y = 0 or `$8000_0000`) returned 0, 0."

**EFs.** EF-185: examples reproduced (3 `QROTATE`, 7 `QVECTOR` cases); its "not tested: accuracy, large magnitudes"
is what this measures. EF-104, EF-184 (`QSQRT`, `QDIV`, `QFRAC`): not touched.

## 6. NOT CHECKED
Recompile; the engine's `waitx #20` before `POLLQMT` against EF-117's body; EF-053, EF-057, EF-117, EF-178, EF-182,
EF-206, EF-217 bodies; the CSV lines; the rig review.

## 7. Comparison with the first read (`CF/analysis/BV-33.md`, opened after sections 0 to 6)
| Result | First read | Mine | |
|---|---|---|---|
| X, Y, length, angle, log, number | LARGEST-ERROR at the table's figures | same six | AGREE |

Their added figures, rechecked (`second585/bv33x.py`, same arguments as `bv33.py`): the random-only greatest and least
and within-1 counts of their §2; the 16 angle bins by length (§2.1); 3,271 below, 564 above, mean -0.34; 51 QEXP
points at 1 LSB or more with exact at least 2^30.25, 0.92 below 2^30, 1.66 and 2.38 for whole parts 30 and 31. All
reproduce. Their §2.3 on `$8000_0000` matches my section 4. The binary's size and md5 are as they state (24,123;
`4c5a69ab...`).

**Draft wording that claims more than the log shows.**
- "the largest errors seen were: `QROTATE` 1.03 ... `QVECTOR` length 0.64 and angle 1.15" (and the parenthesis naming
  1.14 and 0.96 as the only larger ones): the same log holds four cases with x = `$8000_0000` whose results are wrong
  by up to the full quantity. Accept: the claim sentence of section 5, or their draft with "leaving out operands of
  `$8000_0000`" and the sentence "with x = `$8000_0000`, `QROTATE` (y = 0, angles 0 and `$8000_0000`) and `QVECTOR`
  (y = 0 or `$8000_0000`) returned 0, 0".
