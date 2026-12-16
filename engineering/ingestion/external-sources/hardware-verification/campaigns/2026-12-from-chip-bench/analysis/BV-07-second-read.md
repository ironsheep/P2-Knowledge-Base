# BV-07 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160335.log` (L = log line), program `tests/test-bv-07-pulse-order.spin2`
(S = program line). Bare board, P4 and P5 only, nothing attached, Rev C, N = 1 board, 10 runs x 12 captures.
Written without opening any first-analysis file (`BV-07.md` did not exist when I started). Scripts:
`/tmp/claude-1000/s/525132025012/scratchpad/s4/bv07.py` (decodes the raw ARM longs and recomputes every
class quantity) and `bv07b.py` (repeat check of the printed windows, REF/REF9/NCO). Sources at HEAD.

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line L181 | `--- end of report: 160 lines above ---`, whole, one line |
| Report lines from the `=== BV-07` title (L21) to L180 | 160, all `Cog0`, no gap, no foreign line. N matches |
| End marker | `=== END ===` L182, then runner shutdown lines |
| Truncated lines | none visible; the longest line is a STEP record, well under LINE_MAX 400 |
| WORDS L42 against S:235-238 | `$7000_0000`, `$0000_0048`, `$0000_004C`, `$D088_0100`, X arm `$0002_0003`, X ref `$0000_0003`: equal. $48 = SSSSS %00100 << 1 + TT %01 << 6; $4C likewise for %00110 |
| Raw against printed windows | the ARM raw longs of all 10 runs decode (sample s = long s>>4, bits 2(s&15)+lane, S:640) to exactly the printed 96-sample pad and flag windows (bv07.py "window match True" x 10) |
| Runs identical | after removing the run number, the STEP, NCO, REF, REF9 and ARM lines are each one distinct string over the 10 runs (bv07b.py) |

LOG TAIL LOST does not apply.

## 1. Controls, from raw values

- K0: XFI `111111111111` in every run (12 of 12 captures ran out). The buffer fill $A5 does not appear: the
  raw ARM longs are `$0` / `$5555_5555` / `$8208_0000` / `$7582_0820`, no $A5A5 bytes. Held.
- K1: STEP edges pad/flag `1/1` for k = 0..7, direct before `00`, after `11`, every run. Held.
- K2: pad edge 103 104 .. 110 and flag edge 103 .. 110 in every run: edge(k) = edge(0) + k on both lanes, edge(0)
  = 103 the same in 10 of 10. Held. (Both lanes edge on the same sample in plain mode, so the pad path and the P4
  IN path have equal delay when P4 is plain.)
- K3: NCO first pad 1 at 103; from there 64 samples alternate 1,0,1,0 (bv07b.py: True; 65 samples remain in the
  window). Held.
- K4: REF pad rise 105, fall 129, 24 ones, 2 pad edges, one flag rise (124), direct after pad 0 flag 1 (`01`).
  Held.
- K5: L = 124 - 129 = -5 and fall 129 in every run. Held.
- K6: pad 0 in samples 0..87 and flag 0 in 64..87 (windows start at 72, ARM raw decoded: flag ones in 0..63 = 0);
  direct before `00`. Held.
- K7: REF9 pad rise 105, fall 132 = 129 + 3, 27 ones, flag 127, L = 127 - 132 = -5 = REF's L. Held.
- K8: ARM flag rise 124; end = 124 - (-5) = 129 = REF fall 129 in every run. Held. Note K8 reduces to "ARM's
  flag rise equals REF's flag rise (124 = 124)": it is not an independent timing, it says the flag does not move
  with X[31..16].
- K9: ARM pad ones from sample 105 on: 8 (decoded raw, `ones 8`, before-frame 0, after-end 0). Held.
- The program's own `failed controls: 0` (L166) is reproduced.

## 2. Class and verdict, re-derived

From the decoded ARM raw (bv07.py): pad ones at 105, 108, 111, 114, 117, 120, 123, 126 (8 ones, 16 edges). last 1 =
126. L = -5. D = flag rise - last 1 - L = 124 - 126 + 5 = **3** (RULE needs 3, EXAMPLE 1). End = 124 + 5 = 129,
frame 105..128. Base periods read `100` x 8. No pad 1 from 129 on, none before 105. Class RULE in all 10 runs:
RULE 10, EXAMPLE 0, NEITHER 0. **Reproduced (L169-L180).** The printed VERDICT READING-RULE follows.

## 3. The pulse-mode answer as I read it

With X = $0002_0003 (base period 3, compare 2) and Y = 8, each 3-clock base period is high on its FIRST clock and
low on the other two (1-0-0). The train begins high: the first pad 1 is at sample 105, the same sample as the
first 1 of the always-high REF train (X = $0000_0003, which is high every clock while Y > 0), so the ARM train
begins with a high clock at the same instant as REF. The train ends low: its last high is 3 samples before the
train's end (126 against end 129, D = 3), followed by two low clocks. So: start high, end low, high on the
first clock of each period. This agrees with the counting rule (silicon-doc-text.txt:3972, :3974) and not with
the worked example (:3980).

## 4. Alternative paths the controls do not exclude

1. The inference rests on the ARM train starting at the same clock as REF (a WYPIN at the same CT target in both).
   Under EXAMPLE with that same start the first pad 1 would be at 107, last 128 and D = 1; the log has 105,
   126, 3. The header names the one escape: a flag marking the last pad fall AND an ARM train started two clocks
   later than REF. The first alone would put RULE's end two early and fail K8 (K8 held), the second alone would
   put ARM's first 1 at 107 (it is at 105). Both at once, not evidenced; agreed.
2. The start sample 105 of both REF and ARM is two samples after the STEP edge (103) for the same stimulus clock
   (DRVH versus WYPIN). That is an observed latency, not a check on which clock of the period is high; K2
   shows only that a later stimulus moves a plain edge one-for-one.
3. L = -5 means the flag lane leads the pad lane for a smart pin by 5 samples, while for a plain pin both lanes
   edge on the same sample. A flag path unrelated to the counter end is excluded only by K7 (flag moves +3 with
   Y + 1) and K8; neither tells the flag is exactly at E, only that it is fixed relative to the pad fall of a
   REF train with the same Y. D is measured against that anchor, so the answer is "relative to the REF train's
   end" and is not an absolute statement about the flag.
4. Sentinels: `find_level` returns 256 when no level is found; no printed index is 256. `last_one` returns -1 when
   none; printed 126. No sentinel read as data.

Verdict: **READING-RULE**, printed verdict reproduced. VOID: no.

## 5. Summary

| Arm | My verdict | Printed reproduced | VOID | Reference-frame concern |
|---|---|---|---|---|
| Log integrity | whole, N = 160 = 160 | yes | no | no |
| Controls K0..K9 | all held, 0 failed | yes | no | no |
| VO-J-091 class per run (10) | RULE x 10 | yes | no | no (D and the frame use REF's own L from the same run; the dependence on REF and ARM starting together is named in section 4) |
| VERDICT | READING-RULE | yes | no | no |

Points I could not reproduce: none.

## NOT CHECKED

- The built binary's hash and that the log came from the intended build (not in the log).
- The decoding of the streamer word `$D088_0100` against the manual (taken from the program's `words_ok` and the
  K1/K3 lane behaviour; the lane mapping is evidenced by K1 and K3 rather than re-derived from the manual).
- That the smart pin's flag lead of 5 samples (L) is not a property of the REF train alone.
