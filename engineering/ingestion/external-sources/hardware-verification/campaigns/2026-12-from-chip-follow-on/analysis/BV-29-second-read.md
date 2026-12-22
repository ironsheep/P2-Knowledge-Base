# BV-29 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-160003.log` (L = log file line), program `CF/tests/test-bv-29-async-4.spin2`
(S = program line). One board, 200 MHz, 2026-12-22. Second reader.

**Order kept.** Blind verdicts were recorded in the second reader's scratch before `CF/analysis/BV-29.md`, the
retrospective or the first reader's scripts were opened. The comparison is the last section.
**Method.** `/tmp/claude-1000/s/339677076628/scratchpad/sr586/bv29.py`: line count; run-1 raw pad samples re-decoded;
received words of run 1 re-decoded. Runs 2 to 8 (and 2 to 3 in arm A) are the program's counts and labels.

## 0. Log integrity
Printed 166 report lines, counted 166; `=== END ===` present.

## 1. Arm A, VO-J-198
**Legs** (L90-L92): held. First busy clear at 10P+5 (L88), as EF-408.
**Raw.** Run-1, place-0 rows at P = 8, 12, 16 re-decoded: the `$55` frame is right. After the act: none, a second frame
(probe 1) at stop end +72; `DRVH`, a fall at +135 (probe 2); `DIRL`, no fall; `WRPIN #0` OUT low, a fall at +6 (the
act); OUT high, a fall at +71 (probe 1).
**Printed rows** (L61-L75): each of the 15 cells FULL 24 (8 poll places x 3 runs); act at X+10P+7..14.
**Fixed rows** (L76-L87): `WRPIN #0` OUT low cuts the stop bit in earlier rows (the + leg).
**Verdict: STOP-BIT-FULL for `DRVH`, `DIRL`, `WRPIN #0` OUT low and OUT high at P = 8, 12, 16.**

## 2. Arm B, VO-J-210
**Controls** (arm C): 1-clock control held in 8 of 8 runs on both lanes; changed bit found at word 33.
**Raw.** Transmit: run-1 pad samples hold all 64 words at N = 8, 4, 3, 2, 1 (back to back) and at N = 1 spaced.
Receive, run 1: 64 of 64 at N = 8, 4, 3 (streamer, back to back, spaced); N = 2 back to back and streamer, 48 words
seen and 2 in place; N = 2 spaced 64 of 64; N = 1, no word.
**Verdict: transmit CORRECT at N = 4, 3, 2, 1; receive CORRECT at 4 and 3, CORRECT-ONLY-SPACED at 2, WRONG at 1.**

**Attack and limits.** Only one spacing (10N+8) was run, so no minimum gap is known. The transmit pad is not seen in
the receiver runs. Sender and receiver share one clock. N = 1 and 2 are beyond SD:213's "up to clock/3".

## 3. Summary
| Arm | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| A VO-J-198 | STOP-BIT-FULL, four acts, P 8, 12, 16 | yes | no |
| B VO-J-210 | TX 4, 3, 2, 1 right; RX 4, 3 right, 2 spaced only, 1 wrong | yes | no |

## 4. NOT CHECKED
Recompile and the `.bin` hash; the engine code against the header; raw pads of runs after run 1.

## 5. Comparison with the first read
| Arm | First read | |
|---|---|---|
| A | STOP-BIT-FULL | AGREE on the verdict; three statements to correct |
| B | as mine | AGREE |

1. Draft, "(run-1 rows 24 per cell)": wrong. The 24 are 8 poll places x 3 runs. Accept "24 of 24 rows per cell
   (8 poll places x 3 runs)".
2. §2, "Pad fall minus act issue: none +64, `DRVH` +127, ... `WRPIN` low -2, high +63": these are not latencies of the
   act. In the none, `DRVH` and OUT-high rows the fall is made by a later probe (S:66-71), and a -2 is a difference
   between the pad-sample frame and the issue frame, not a pad moving before the act. Delete the figures, or quote the
   log's "stop end + n" and name the probe.
3. §"Disagreements", "Never cut the stop bit": the retrospective as read says "did not cut". No change is needed there.
4. Minor: "`WRPIN #0` OUT low cut the stop bit (7, 11, 15 rows)" counts partial cuts; in the P+1 rows before them the
   stop bit was not on the pad at all (L78, L82, L86).

**Draft sentence, replacement:** "On one board at 200 MHz, with `$55` at 8, 12 and 16 clocks a bit, `DRVH`, `DIRL` or
`WRPIN #0` (OUT low or high) issued 2 clocks after the first `RDPIN WC` that read busy clear left the stop bit whole in
24 of 24 rows each. Issued earlier, `DIRL` and `WRPIN #0` with OUT high cut the last data bit, and `WRPIN #0` with OUT
low cut or removed the stop bit." The arm B draft is accepted, with "8 idle clocks, the only gap tried".

**EFs.** EF-408 (10P+5): agrees. EF-353: agrees. EF-354, EF-391, EF-392, EF-261, EF-380: context, no conflict seen.
