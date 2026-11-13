# Run sheet — evidence-trust bench, Visit 4 (re-runs), November 2026

Four loads: three on the **bare board**, then one with **two jumpers**. These re-run the Visit-2/3 items that
gave no result. Each rig was hardened against the defect that held it, and widened so the load gathers
everything it cheaply can; every line a program prints has a pre-registered reading. Every rig was reviewed
by a fresh reader to READY before this sheet was written.

**For the run**
1. USB serial connected (DEBUG on P62/P63). Board on its 20 MHz crystal; each program sets 200 MHz at load
   and none changes the clock after that.
2. **No power-cycle is needed** before or between these loads.
3. Build each with `pnut-ts -d` (**1.55.12**) and load it to RAM with DEBUG on, one download per load.
   Check that the `DOWNLOAD TO RAM` line names the binary with the size in the table.
4. **Save the whole console output** of each load into `tests/logs/`, as before.
5. Loads 1–3 run on the **bare board, nothing attached, no jumpers**. Then fit the jumpers for load 4.
6. A hang is: no `=== END ===` within the hang limit (loads 1, 2, 4), or **no new line for 10 seconds**
   (load 2 only — it is long and prints steadily). Power-cycle, save the log as it is, go on. That is a
   hang, not a result.

| # | Program (`tests/`) | `.bin` bytes | Board | Pins in use (keep clear) | Runs | Hang limit | Ends with |
|---|---|---|---|---|---|---|---|
| 1 | `test-evidence-trust-pm-smart-pin-modes.spin2` | 21,678 | bare | **P3–P6** | under 5 s | 60 s | `=== END ===` |
| 2 | `test-evidence-trust-pn-filter-lag-wrap-order.spin2` | 28,454 | bare | **P0–P7, P32–P47** (driven); reads the other pins as inputs only | **about 2½ minutes** | no new line for 10 s | `=== END ===` |
| 3 | `test-evidence-trust-pg-usb-status-start.spin2` | 30,978 | bare | **P0–P3** (P0/P1 driven, P2/P3 read) | under 5 s | 60 s | `=== END ===` |
| 4 | `test-evidence-trust-pg3-usb-d14.spin2` | 25,822 | **jumpers P0→P2, P1→P3** | **P0–P3** | under 5 s | 60 s | `=== END ===` |

**Load 4: fit the two jumpers first** — P0 to P2, P1 to P3, nothing else on P0–P7. The program checks them
first; if one is loose the log says `RIG FAIL` and nothing else runs: refit it and load again (no
power-cycle). **Remove the jumpers afterwards.**

**What each program asks**
- **P-M (load 1):** the level each ADC, USB and serial smart mode holds its pin at while the pin is in reset,
  with OUT high and low and TT `%00` and `%01`. The Visit-2 build set these cells up wrongly; this one checks
  every cell's set-up during the run and refuses a cell whose set-up is wrong.
- **P-N (load 2):** the streamer input filters' capture lag at the long taps 10, 14, 19 and 22, for all four
  filters, all four lengths and both edges, against a model written down before the run; taps 1–7 are re-run
  in the same load to fix the model's constant. Its log is large (about 1,950 lines, about 530 KB) and prints
  an `INTERIM` report before the tap-22 runs, then a `FINAL REPORT`.
- **P-G (loads 3 and 4):** the USB pair's bit time with WXPIN D[14] changed alone, read by two observers
  (routed pad monitors, then the jumpers); and whether the upper pin's IN rises after the first J written
  after DIRH, with a SOP-first start beside it.

**Expected in the logs, not faults**
- P-N: lines starting `INTERIM ` are superseded by the `FINAL REPORT` that follows.
- P-G: the two "rate" cells (W1 sampled at the low-speed cadence, W2 at the full-speed cadence) are expected
  to read `NO READING`; that is what the expected result predicts.

**Reading it.** These labels mean that arm is not a result: `RIG FAIL`, `NO READING`, `NOT SEPARABLE`,
`WITHHELD` and `HUNG`. `OTHER`, `MIXED` and `DISAGREE` are readings outside the expected ones, with their raw
values printed. Either way, send the log as it is.
