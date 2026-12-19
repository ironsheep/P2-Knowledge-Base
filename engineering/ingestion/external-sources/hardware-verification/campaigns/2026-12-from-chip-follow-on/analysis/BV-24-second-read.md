# BV-24 second read: `%10010` timeout, does an acknowledge restart the period

Log: `campaigns/2026-12-from-chip-bench/bench/logs/headless_261219-132712.log` (135 lines, run 1 printed).
Source: `campaigns/2026-12-from-chip-follow-on/tests/test-bv-24-timeout.spin2` (1901 lines). Read in full except the print helpers, `words_ok`,
`print_predictions` and the engine (L1540-L1901), which I read only for the slot and DIRH timing in the header and `set_t`.
Order kept: source, log, my script, then SD, EF-350 and VO-J-193, then the first read (last section only).
Method: `/tmp/claude-1000/s/184978638686/scratchpad/second-d/bv24.py` (`python3 -I`): parses the NA, AH, PL and PR rows and recomputes r1, f, r2,
the window tests, the twin and release steps, RESTART and PERIOD per X. Cited as [bv24.py].
Build: `sha256sum` of `CB/bench/build/test-bv-24-timeout.bin` = `d7f1c1c653749e9f75fb435caecb322c493173c346195257aa59f3775cefa1ba`.

## 0 Log integrity
- Report L21 to L129 = 109; L130 prints 109; `=== END ===` L131; `* Hi! from FLASH *` L15 [bv24.py]. Prediction lines L27 and L29 end in [CUT]; no decision reads them.
- No `*` or `!` mark on any data line [bv24.py]. K (capture control) prints held (L37-L41).

## 1 Raw rows (A = P17 held low, `%10010`, Y[2]=1)
| X | NA r1 | twin / release | AH rise | r1 less 64 |
|---|---|---|---|---|
| 8 | 76 | 77 / 76 | 967 (twin 968, rel 967) | X+4 |
| 16 | 84 | 85 / 84 | 967 | X+4 |
| 32 | 100 | 101 / 100 | 967 | X+4 |
| 100 | 168 | 169 / 168 | 967 | X+4 |
NEG (A high) n 0 at every X. Every NA row has n 1 (the first rise), so a timeout with no acknowledge appears once and then IN stays high, as the program says [bv24.py].
PL rows (six AKPIN placements q per X, three rises each, n 3): r1 as above, fall f = target + 2 at every placement, next rise r2 = 85, 101, 133, 269.
r2 does not move while f moves 5 clocks (X 8: f 77 to 82), 10 (X 16: 86 to 96), 25 (X 32: 102 to 127) and 90 (X 100: 170 to 260) [bv24.py].
PR rows (two AKPINs, n 5): X 8 `76 80 85 88 94`; X 16 `84 90 101 106 118`; X 32 `100 110 133 142 166`; X 100 `168 195 269 295 370` (my script prints the line each came from; the NA rows are L49, L71, L93, L115).
All twins step +1 and release twins 0 on the NA, PL and PR rows [bv24.py].

## 2 Verdicts re-derived
- RESTART: r2 less r1 is 9, 17, 33, 101, constant over all six placements at each X, and not equal to r2 less f (which varies 3 to 99). Classes: AT-LAST-TIMEOUT
  (rise stays X+1 after the last timeout, not after the acknowledge). Agrees with L61, L83, L105, L127. Each acknowledge's fall is 2 after its target, so the acknowledges did land inside the windows (all placements counted, f inside r1 .. r1+X, r2 before AH).
- PERIOD: P1 = e3 less e1 and P2 = e5 less e3 are 9 and 9, 17 and 17, 33 and 33, 101 and 101; offset 1 from X in every row. Class PERIOD-OFFSET, offset 1 (L62, L84, L106, L128). The second acknowledge in PR has its target 1, 3, 7 and 24 clocks after r2 at X 8, 16, 32 and 100 (my script prints each) and fell 2 after its target again, so the second period too does not move with an acknowledge placed just after a rise.
- Rig attacks. (a) A rise that is the acknowledge itself re-raising IN: a level-based re-raise would put a rise just after each fall; none is seen, the rise stays on the r1 + (X+1) grid. (b) Numbers from two time frames: all edges come from one capture in one frame, r1 and r2 are in the same capture; AH at 967 bounds it. (c) A window too short: the capture runs to 967 and the largest X 100 needs 370. (d) A control that cannot fail: AH (a drive of A high) ends the capture and NEG (A high) shows no rise; the PL placement that is latest still saw f. (e) The first period after DIRH is X+4 from 64 (r1 less 64), printed only; it includes the report delay not separated from the period, so P1 is the right basis, not r1.
- VOID: no.
- A check I could not make from the log: the program counts a PL row only when f is inside the window and r2 before AH, which I recomputed as True for every row.
- Agreement with EF-350 X 32 (first knee, then a rise 33 after it): this arm has r2 less r1 = 33 at X 32. The program says EF-350's sub-reading is not a gate, and it is not used here.

## 3 Claim sentence
With `%10010` Y[2]=1 on P16 and A held low (P17), a smart pin raised IN every X+1 clocks at X 8, 16, 32 and 100 (intervals 9, 17, 33, 101), and an AKPIN at any of six placements inside the interval (X 100: from 0 to 90 clocks after the last rise) lowered IN for the part of the interval remaining but did not move the next rise, which stayed X+1 after the previous one; the second period after a second acknowledge was the same X+1.
Limits: Y[1:0] = %00 only; AKPIN only (not WRPIN, WXPIN, RDPIN); acknowledges inside the interval, not on a timeout's clock; unacknowledged timeouts are invisible (IN stays high), so the period is read only between acknowledged rises; X in {8, 16, 32, 100}; P16/P17 on one board; Z never read; one run printed.
Not tested: an acknowledge on the timeout's clock, other X, other Y[1:0], other acknowledge instructions, X 0 or 1.
Log support: raw edge lists of row, twin and release twin for every placement, f less target, the AH bound and the NEG row are printed; the class names have raw numbers beside them.

## Summary
| Arm | Printed | My derivation | Agree | VOID |
|---|---|---|---|---|
| NA / NEG / AH | r1 76, 84, 100, 168; NEG 0; AH 967 | same | yes | no |
| RESTART | AT-LAST-TIMEOUT, r2-r1 9, 17, 33, 101 | same | yes | no |
| PERIOD | PERIOD-OFFSET, X+1 | same, P1 = P2 | yes | no |

## Unexplained / NOT CHECKED
- Unexplained: why the period is X+1 and not X. The SD says a new period of X clocks begins (SD:4170-4200); the program accepts an offset and does not name a cause (a count of X+1 ticks, or a pipeline clock, are both consistent). Not chased.
- Not checked: second-run equality; recompilation; the engine and print helpers (L1540-L1901) in detail; EF-350 body beyond the Coverage lines read; SD figure panels.

## Compared with the first read
Opened only after sections 0 to 3 above were written. I changed no verdict because of it.
Agreements: every number (r1, f, r2, r3, P1, P2, the twin and release steps, AH 967, NEG 0, line count 109), RESTART AT-LAST-TIMEOUT and PERIOD-OFFSET with offset 1 at all four X, no VOID,
the K control, [CUT] only in the prediction lines, EF-350's X 32 figure (33) as the same quantity, the unexplained X+4 first interval being printed only.
Differences:
- The first read lists a contradiction with the served page `smart-pin-10010-time-x-a-events.yaml:34` ("a new timeout period of X clocks begins" against rises X+1 apart). I recorded the same
  X versus X+1 gap against the Silicon Doc text (SD:4170-4200) as "unexplained, not chased". It is a conformance difference of one clock to be put to the register, not a bench defect;
  whether the document's X counts the clock that raises IN is undecidable from this log, as they say.
- Their claim sentence reaches an AKPIN "from 1 clock before the first rise", which is true only for X 8 (q -1); at X 16, 32 and 100 the first placement is q 0. My claim keeps to the six placements per X that the log prints.
- Their count of how close an acknowledge came to the next rise (5, 7, 8, 11 clocks before it: r2 less f, plus 2) agrees with my table. I add that the second acknowledge in PR lands 1, 3, 7 and 24 clocks after r2 and did not move r3.
- I add the reading of the fall: f less target is 2 at every placement, which is what puts the acknowledge inside the interval.
Not supported by my derivation: none found. Not tested by me: their re-run suggestions (placements at r2 - 2, r2 - 1, r2 and an RDPIN placement). They close exactly the "acknowledge on the timeout's clock" limit I name.
