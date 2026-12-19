# Run sheet — from-Chip follow-on re-run, December 2026

Three programs, three loads, **one command, no power-cycle**. Bare P2 Edge board; the P0–P2 wire may stay fitted,
because no program touches P0–P3. Keep P4–P9, P24–P26 and P28–P30 clear.

## What to do

1. Connect the USB serial plug `P6yh4spg` to the board, as in the earlier runs.
2. In a Terminal inside `campaigns/2026-12-from-chip-bench/bench/`, run:

   ```
   bash run-bench.sh manifest-follow-on-rerun.txt -p P6yh4spg
   ```

3. Leave it alone until it prints `Read run-summary.md.` It builds everything first, then runs for about one minute. If
   every program hit its hang limit it would take about 4 and a half minutes.
4. Say that it has finished.

The results land in `bench/run-summary.md` and `bench/logs/`, so nothing needs sending back. There is nothing to read
or judge.

## If it stops or a line fails

- **A line fails or hangs:** the runner goes on by itself. Leave it.
- **It stops and prints a resume command:** fix what it names (usually replug the plug), then run the command it
  printed.

## The loads, in order

Built by the runner with `pnut-ts` 1.55.13. A different `.bin` size means a different source or compiler; the runner
records each size. Every program ends with `=== END ===`.

| Line | Program (`tests/`) | Build | `.bin` bytes | Pins | Runs | Hang limit |
|---|---|---|---|---|---|---|
| 18 | `test-bv-20-async-3.spin2` | `-d` | 36,515 | P4, P5 | about 10 s | 120 s |
| 20 | `test-bv-21-output-timing-3.spin2` | `-d` | 34,983 | P7–P9 | about 16 s | 120 s |
| 22 | `test-bv-27-adc-reset-z.spin2` | `-d` | 16,147 | P24–P26, P28–P30 | about 1 s | 20 s |

Every program also uses P62 and P63 for its DEBUG output, as always.

## What each program asks, and why it runs again

- **BV-20, async serial:** when the transmitter's busy flag clears against the stop bit on the pin. In the first run a
  value left by the row before spoiled one check, so this question got no answer. One row added ahead of it removes the
  leftover.
- **BV-21, output modes:** what pulse mode's result register holds. In the first run one of four pulse shapes read a
  value left by a control row. The order is changed, and new rows load a known value first, to show whether the mode
  itself writes the 0 that the other shapes read.
- **BV-27, the ADC in reset (new):** whether reset clears an ADC pin's result, holds it, or leaves it updating. The
  first run's inputs stopped or fell together with the pin, so it could not tell.
