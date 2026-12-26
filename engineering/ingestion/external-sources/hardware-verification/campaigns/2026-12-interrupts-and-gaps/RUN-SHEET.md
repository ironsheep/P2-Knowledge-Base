# Run sheet — interrupts and open gaps, December 2026

Seven programs, seven loads, **no wire, one command line, no power-cycle**. About 2 to 4 minutes.

## What to do

1. **Take the P0–P2 wire off** the P2 Edge board (it is left from the last run), and leave **P4–P7** clear: nothing may be
   attached to them.
2. Connect the USB serial plug `P6yh4spg` to the board, as in the earlier runs.
3. In a Terminal inside the repository's folder
   `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/` (the same folder
   as the earlier runs), run this as one line:

   ```
   bash run-bench.sh manifest-interrupts-and-gaps.txt -p P6yh4spg
   ```

4. Leave it until it prints `Finished manifest-interrupts-and-gaps.txt` and `Read run-summary.md.`
5. **Read the revision printed on the Edge module** (the small board that plugs into the carrier), for example `Rev D`, and
   the part number beside it.
6. Say that the run has finished, and what the module says.

The results land in `bench/run-summary.md` and `bench/logs/`, so nothing needs sending back. There is nothing to judge.

If every program hit its hang limit it would take about 10 minutes.

## Pauses that are not hangs

- **`test-bv-42-lut-share-streamer`** prints a few lines, then goes quiet for a few seconds.
- **`test-bv-45-math`** prints about a thousand lines in one stream.
- Any of the others may be quiet for a few seconds before its report starts.

## If it stops or a line fails

- **A line fails or hangs:** the runner goes on by itself. Leave it.
- **It stops and prints a resume command:** fix what it names (usually replug the plug), then run the command it printed.

## The loads, in order

Built by the runner with `pnut-ts` 1.55.13. A different `.bin` size means a different source or compiler; the runner
records each size. Every program ends with `=== END ===`. Run times are estimates from the code.

| Manifest line | Program (`tests/`) | `.bin` bytes | Pins | Runs | Hang limit |
|---|---|---|---|---|---|
| 19 | `test-bv-40-nixint.spin2` | 23,959 | none | 1–5 s | 90 s |
| 20 | `test-bv-41-interrupt-return.spin2` | 20,095 | none | 2–6 s | 60 s |
| 21 | `test-bv-44-rep-and-branches.spin2` | 21,991 | none | about 3 s | 60 s |
| 22 | `test-bv-45-math.spin2` | 23,211 | none | 5–20 s | 90 s |
| 24 | `test-bv-42-lut-share-streamer.spin2` | 22,987 | P4–P7 | about 8 s | 40 s |
| 25 | `test-bv-43-operand-rules.spin2` | 23,875 | P4–P7 | about 5 s | 180 s |
| 26 | `test-bv-46-smart-pins.spin2` | 20,023 | P4–P7 | 2–10 s | 60 s |

Every program also uses P62 and P63 for its DEBUG output, as always.

## What each program asks

- **BV-40, `NIXINT`:** where it cancels a waiting interrupt; whether `STALLI` holds `TRGINT2` and `TRGINT3`.
- **BV-41, returning from an interrupt:** what happens when the event is still there at `RETIx`; how soon an interrupt is
  taken when its event comes during `WAITX`.
- **BV-44, `REP`:** what a skip pattern running into it does; whether `CALL`, `RET` and `DJNZ` end it; whether a hub branch to
  an address off a long boundary costs a clock.
- **BV-45, math:** what float operators return past the largest value; the `GETCRC` recipe; CORDIC lengths past `$7FFF_FFFF`.
- **BV-42, LUT sharing:** what the streamer outputs when the partner cog writes its LUT.
- **BV-43, operand rules:** two pin-direction changes in a row; how `ALTx` steps its index; where `JMPREL` lands; `ALTx`
  before a `##` value.
- **BV-46, smart pins:** the DAC modes with TT `%10`; the first good ADC report after a start; writing the lower pin of a USB pair.

The revision on the module answers one more question: whether `_clkfreq` alone is reliable on a module with an oscillator.
