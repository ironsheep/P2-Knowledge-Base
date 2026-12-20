# BV-20 async-3 (the re-run): first-reader analysis (2026-12-19)

First reader. `L<n>` is a line of `CB/bench/logs/headless_261219-210554.log`; `S<n>` a line of `CF/tests/test-bv-20-async-3.spin2` (commit `9cedb626`); "first sitting" is `headless_261219-132623.log`, read in `BV-20.md`. Rows: VO-J-095 (open, the reason for the re-run), VO-J-151 and VO-J-189 (accepted as EF-391 and EF-392; repeated here).

## 0. Run

| Item | Value |
|---|---|
| Binary | `test-bv-20-async-3.bin`, 36,515 bytes, SHA-256 `64f5e4f4…0c46`; rebuilt here from the committed source, identical (`cmp`) |
| Board | P2 Edge, Rev C, N = 1, 200 MHz (`clkfreq $0BEB_C200`, L24), PropPlug `P6yh4spg`, pnut-term-ts v1.1.4; nothing attached |
| Run | flash banner L15; 2,352 rows, all done (L67, L73); 133 report lines = N (L154); `=== END ===`; no `[CUT]`, no RIG FAIL |

## 1. Verdicts

| Arm | Re-derived | Printed |
|---|---|---|
| B VO-J-095 | BUSY-CLEAR-TRACKS-STOP-END | the same (L133) |
| V VO-J-151 | OVERWRITES | the same (L92) |
| K VO-J-189 | IDLE CLEAR-THEN-BUSY; DRAIN BUSY-FROM-K2; MID NO-CLEAR-READ | the same (L148-L150) |

No arm is void.

## 2. The cause that stopped arm B, and whether it is gone

In the first sitting the P 8 start-of-word group followed a `$AA` sweep row, so run 1 of its first row read that row's Z (`$D500_0000*`) and the gate term kZ0 could not be read. A `$55` preparation row now runs just before the group (L79). The pre-read and the k 2 value are `$AA80_0000` in every run (L136, L152, no `*`), as the P 12 and P 16 groups always read (L113-L116). kZ0 at P 8 reads 5, bracketed, twin step 0 (L117). The repaired term is the one that failed; every other printed value of arm B is the same as in the first sitting (diff of the two reports). The preparation row cannot produce the verdict: dE comes from the sweeps, which run before it and did not change.

## 3. Arm B, VO-J-095

| Period P | kClr base / twin / release | f | stop end f + 10P | E = f + 10P − edge0 − kClr |
|---|---|---|---|---|
| 8 | 85 / 86 / 85 | 114 | 194 | −4 |
| 12 | 125 / 126 / 125 | 114 | 234 | −4 |
| 16 | 165 / 166 / 165 | 114 | 274 | −4 |

- Sweeps L94-L102, edge0 113 (L76). dE(12) = dE(16) = 0. The stop-start class needs 4 and 8. Legs: nine data bits clear at 93 (L103), `$AA` at 85 (L104), P 16 later than P 8. Period gate HELD (L117-L120).
- Busy as `RDPIN WC` shows it: first read set at k 5 (L113-L117, all periods), first read clear at k 5 + 10P. The set time is 10P clocks: one start bit, eight data bits and one stop bit.
- **What E = −4 means.** By its definition (S270-S273) E is the issue offset of a `DRVH` whose pad edge would fall at the stop bit's end, less kClr. The pad edge of a plain `DRVH` issued k clocks after the `WYPIN`'s clock was measured at sample 113 + k on the same pin (L74, L76). So a plain pad action issued on the same clock as the first `RDPIN` that reads clear would reach the pad 4 clocks after the stop bit's last clock, and anything issued after that `RDPIN` later still. This is arithmetic on two measured quantities, not a run: no row acts on the pin after the clear.
- **Not claimed** (S298-S299, S330-S336): the clock at which the pin's busy flag itself changes. The read delay of `RDPIN` is not measured separately.
- Limits: 200 MHz, whole-clock periods 8, 12, 16; 8 and 9 data bits; one word with nothing buffered behind it; the stop bit's end is one period after its start (SD:4704), and is an edge on the pad only in the pair rows (PAIR12, PAIR16, IDLE2, gapless, L129).
- Rival: the stop bit's end is not an edge for a lone word, so f + 10P rests on the period. The pair rows show the next start bit exactly there at all three periods, which bounds it.
- Added after the second read: f − edge0 is 1 at every period, so on a lone word "a fixed distance from the stop bit's end" and "10P + 5 clocks after the `WYPIN`" are the same reading. The claim is that the clear follows the frame's end as the period changes, not that the pad edge causes it.
- Bearing on the row's hint ("busy clears before the last bit ends"): the first read that shows clear is issued after the stop bit's end in the pad-action frame at all three periods.

## 4. Arms V and K, second sitting

Every class value equals the first sitting's: V end Z8 `$33` with one `RQPIN` between the words, `$55` with one word (L81-L92; the top byte only, the first word is still seen in bits 23..16); K IDLE busy 0 0 1 1 … at k 2, 4, 5, 6 …, DRAIN and MID 1 throughout (L136-L141). New: the IDLE Z row is now one value per k and gives kZ0 = kIN = 5 (L152-L153): Z, IN and busy all show the new word from the same k. Only Z[23:0] of the receiver was allowed to differ, and here even its printed run 1 values repeat.

## 5. Second read

`BV-20-rerun-second-read.md`: every verdict agrees. Its two additions (the equivalence in §3, the top byte in §4) are taken in above.

## 6. Registers

VO-J-095: DONE (EF-408). The second sitting of EF-391 and EF-392 is recorded in the re-run section's note. `smart-pin-11110…:44` ("C = 0 means the transmission has completed") is supported for the cases run.
