# Run sheet — from-Chip bench, last visit

Two programs, two loads, **no wire, no power-cycle**. Under a minute.

1. Connect the USB serial plug `P6yh4spg` to the board. A wire left on from last time does no harm.
2. In a Terminal inside `campaigns/2026-12-from-chip-bench/bench/`, run:

   ```
   bash run-bench.sh manifest-last-rerun.txt -p P6yh4spg
   ```

3. Say that it has finished. Nothing needs sending back.

**A hang on the second program can be a real answer.** Its last test names a cog number the chip does not have. If the
chip then restarts cog 0, the program stops there and the runner waits 30 seconds and reports a hang. Leave it, and do
not run it again.

| Program (`tests/`) | `.bin` bytes | Runs | Hang limit | What it asks |
|---|---|---|---|---|
| `test-bv-31-e7-followers-2.spin2` | 21,207 | about 5 s | 60 s | what two back-to-back writes leave in hub after a no-wait `RDFAST` |
| `test-bv-39-named-cog.spin2` | 12,919 | about 3 s | 30 s | what happens, and what comes back, when you start a cog that is already running, or number 8 to 15 |
