# Run sheet — from-Chip last bench, December 2026

Eleven programs, eleven loads, **one wire, one command line, no power-cycle**. About 3 to 5 minutes.

## What to do

1. **Fit one bare wire from P0 to P2** on the P2 Edge board, and leave it on until the end. It is the only wire, and
   only the first program uses it. Keep P1, P3 and **P4–P7** clear: nothing may be attached to them.
2. Connect the USB serial plug `P6yh4spg` to the board, as in the earlier runs.
3. In a Terminal inside `campaigns/2026-12-from-chip-bench/bench/`, run this as one line:

   ```
   bash run-bench.sh manifest-final-wired.txt -p P6yh4spg && bash run-bench.sh manifest-final.txt -p P6yh4spg
   ```

4. **Watch the first few seconds.** The first program checks the wire. If the wire is good, the second part starts by
   itself, and you can leave it until it prints `Finished manifest-final.txt` and `Read run-summary.md.`
5. Say that it has finished.

The results land in `bench/run-summary.md` and `bench/logs/`, so nothing needs sending back. There is nothing to read
or judge.

If every program hit its hang limit it would take about 15 minutes.

## Pauses that are not hangs

- **`test-bv-28-cog-start`** prints nothing for up to about 20 seconds at a time, three times. It is testing a 15-second
  wait.
- **`test-bv-31-e7-followers`** may print nothing until it is nearly done, 5 to 20 seconds.
- **`test-bv-32-hub`** takes about 40 to 80 seconds.
- **`test-bv-38-capture-32`** and **`test-bv-30-sync-io-clocks`** go quiet for a few seconds at a time.

## If it stops or a line fails

- **It stops with "wire gate not passed":** refit the P0–P2 wire and run the same line again. If it stops there a second
  time, run the second half alone, and say so:

  ```
  bash run-bench.sh manifest-final.txt -p P6yh4spg
  ```

- **A line fails or hangs:** the runner goes on by itself. Leave it.
- **It stops and prints a resume command:** fix what it names (usually replug the plug), then run the command it
  printed. If that was in the first part, run the second half too.

## The loads, in order

Built by the runner with `pnut-ts` 1.55.13. A different `.bin` size means a different source or compiler; the runner
records each size. Every program ends with `=== END ===`. Run times are estimates from the code.

| Manifest, line | Program (`tests/`) | `.bin` bytes | Pins | Runs | Hang limit |
|---|---|---|---|---|---|
| wired, 20 | `test-bv-35-streamer.spin2` | 19,035 | P0, P2 (the wire) | under 1 s | 30 s |
| 21 | `test-bv-28-cog-start.spin2` | 24,127 | none | about 17 or 62 s | 150 s |
| 22 | `test-bv-31-e7-followers.spin2` | 19,255 | none | about 5 s | 60 s |
| 23 | `test-bv-32-hub.spin2` | 20,339 | none | 40–80 s | 240 s |
| 24 | `test-bv-33-cordic-accuracy.spin2` | 24,123 | none | 5–20 s | 90 s |
| 26 | `test-bv-34-wait-release.spin2` | 18,167 | P4 | 5–15 s | 60 s |
| 27 | `test-bv-29-async-4.spin2` | 22,711 | P4, P5; reads P6, P7 | 5–15 s | 60 s |
| 28 | `test-bv-36-counter-rate.spin2` | 16,899 | P4, P5 | 11–15 s | 60 s |
| 29 | `test-bv-37-rdpin-c.spin2` | 18,131 | P4–P7 | 2–10 s | 60 s |
| 30 | `test-bv-38-capture-32.spin2` | 16,791 | P4–P7; reads P0–P31 | about 6 s | 30 s |
| 32 | `test-bv-30-sync-io-clocks.spin2` | 24,687 | P4–P7 | 15–20 s | 90 s |

Every program also uses P62 and P63 for its DEBUG output, as always.

## What each program asks

- **BV-35, the streamer:** which bits each repeated-letter DAC mode puts on the pin; whether `XZERO` waits for a command
  that is still running.
- **BV-28, starting cogs:** what Spin2's `COGINIT` and `COGSPIN` return for a named cog; what the C flag says; whether a
  FIFO pointer or a pending ALT survives a restart; whether `WAITMS` works past its documented bound.
- **BV-31, after a no-wait `RDFAST`:** which following instructions lose the write before them.
- **BV-32, hub timing:** when each half of a crossing write lands; how the wait for a hub slice depends on the cog.
- **BV-33, CORDIC accuracy:** the largest error of `QROTATE`, `QVECTOR`, `QLOG` and `QEXP`.
- **BV-34, waits:** how many clocks each kind of wait takes to let go after its event.
- **BV-29, async serial:** whether clearing the pin at the end of a word cuts its stop bit; how few clocks a bit can take.
- **BV-36, counters:** the fastest input the period counters count without loss.
- **BV-37, `RDPIN` and C:** whether C equals bit 31 of the result in each mode.
- **BV-38, 32-pin capture:** the fastest rate that loses no sample.
- **BV-30, `P_SYNC_IO`:** how many clocks it adds to a pin read at 10, 20, 50, 100, 150 and 200 MHz.
