# Run sheet — from-Chip follow-on bench, December 2026

Twelve programs, fourteen loads, **one power-cycle and one command**. Bare P2 Edge board; the P0–P2 wire may stay
fitted, because no program touches P0–P3. Keep P4–P17 and P20–P23 clear.

## What to do

1. Connect the USB serial plug `P6yh4spg` to the board, as in the earlier runs.
2. **Power-cycle the board**: remove all its power for a few seconds, then put it back. The first program reads
   what its pins hold after a power-up, so load nothing else between the power-cycle and the command.
3. In a Terminal inside `campaigns/2026-12-from-chip-bench/bench/`, run:

   ```
   bash run-bench.sh manifest-follow-on.txt -p P6yh4spg
   ```

4. Leave it alone until it prints `Read run-summary.md.` It builds everything first, then runs for about 3 to 6
   minutes. If every program hit its hang limit it would take about 15 minutes.
5. Say that it has finished, and **whether the board was power-cycled just before the command**. The logs cannot show
   the power-cycle.

The results land in `bench/run-summary.md` and `bench/logs/`, so nothing needs sending back. There is nothing to read
or judge.

## If it stops or a line fails

- **A line fails or hangs:** the runner goes on by itself. Leave it.
- **It stops and prints a resume command, at line 33 or later:** fix what it names (usually replug the plug), then run
  the command it printed.
- **It stops at line 29, 30 or 31** (the three loads of the first program): do not resume. Power-cycle the board and run
  the whole command again.
- **Line 42 (`test-bv-26-0-nodebug-canary`) ends without END:** the terminal did not see plain serial text without its
  window. After the run has finished, load the next program once by hand with the window open, let it print for about 5
  seconds, and close it:

  ```
  pnut-term-ts -r build/test-bv-26-nodebug.bin -p P6yh4spg -b 2000000
  ```

## The loads, in order

Built by the runner with `pnut-ts` 1.55.13. A different `.bin` size means a different source or compiler; the runner
records each size. Every program ends with `=== END ===`.

| Line | Program (`tests/`) | Build | `.bin` bytes | Pins | Runs | Hang limit |
|---|---|---|---|---|---|---|
| 29, 30, 31 | `test-bv-25-adc-fresh.spin2`, three loads | `-d` | 36,771 | P20–P23 | about 11 s each | 60 s each |
| 33 | `test-bv-20-async-2.spin2` | `-d` | 36,119 | P4, P5 | 10–30 s | 120 s |
| 34 | `test-bv-21-output-timing-2.spin2` | `-d` | 31,467 | P7–P9 | 25–75 s | 120 s |
| 35 | `test-bv-22-ack-and-survival.spin2` | `-d` | 32,251 | P10, P11 | 5–15 s | 90 s |
| 36 | `test-bv-23-sync-io.spin2` | `-d` | 31,335 | P12–P15 | 10–20 s | 60 s |
| 37 | `test-bv-24-timeout.spin2` | `-d` | 23,315 | P16, P17 | under 10 s | 30 s |
| 39 | `test-bv-16-cog-core-2.spin2` | `-d` | 24,467 | none | about 35 s | 60 s |
| 40 | `test-bv-19-hub-loaded.spin2` | `-d` | 22,783 | none | 20–60 s | 180 s |
| 42 | `test-bv-26-0-nodebug-canary.spin2` | no `-d` | 6,408 | P62 only | about 1 s | 10 s |
| 43 | `test-bv-26-nodebug.spin2` | no `-d` | 13,460 | P62 only | about 2 s | 10 s |
| 45 | `test-bv-17-ret-push-pop.spin2` | `-d` | 17,139 | none | about 1 s | 10 s |
| 46 | `test-bv-18-lut-end-2.spin2` | `-d` | 21,011 | none | about 1 s | 10 s |

Every other program also uses P62 and P63 for its DEBUG output, as always.

## What each program asks

- **BV-25, the ADC modes:** what a pin's ADC counters hold at the first use after power-up, and whether dropping DIR,
  clearing the mode or a fresh cog clears them; what the ADC modes hold in reset; what happens when a period wraps; which
  bit the raw mode returns as C.
- **BV-20, async serial:** when the transmitter's busy flag clears against the stop bit on the pin; what RDPIN returns
  soon after a WYPIN; what a receive overrun keeps.
- **BV-21, output modes:** where a transition output starts counting when its mode is written with DIR high; whether
  acting on IN at once cuts the last edge; PWM with Y = 0, and with the output disabled; what pulse mode's Z holds.
- **BV-22, acknowledge and survival:** which results survive clearing the mode, stopping the cog and starting a new one;
  whether a WRPIN acknowledges a pin.
- **BV-23, `P_SYNC_IO`:** whether silicon shows the registers the documents draw on the pin's input and output, and
  what each costs in clocks, at 200 MHz and at 10 MHz.
- **BV-24, the time-out mode:** whether its period is X or X + 1, and where an acknowledge restarts it.
- **BV-16, cog core:** flags after polled events; COGINIT's C flag; ALTx before a skipped instruction; a LUT-write event
  at the last address.
- **BV-19, hub timing:** whether a busy FIFO changes the timing of a hub access that crosses a long boundary.
- **BV-26-0 and BV-26, no debugger:** whether plain serial text reaches the log; then what a failing LOCKNEW leaves in D
  when no debugger holds a lock.
- **BV-17, `_RET_` with PUSH and POP:** where execution lands, and what the stack holds after it.
- **BV-18, the end of LUT:** where execution goes after the last LUT instruction.

The last two can run wild by design, which is why they come last and have short limits.
