# BV-11 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160349.log` (L = log line), program `tests/test-bv-11-async-serial.spin2`
(S = program line). Bare board, P4 and P5, nothing attached, Rev C, N = 1. Written without opening any
first-analysis file (`BV-11.md` did not exist when I started).

## 0. Log integrity

| Check | Result |
|---|---|
| Report lines in the log | L21 (title) to L44 (the last pre-registered line): 24 `Cog0` lines |
| Closing line `--- end of report: N lines above ---` | **absent**; no `=== END ===` |
| Runner | `[SYSTEM] Timeout expired` L45 at 16:04:19.485, 28.9 s after the last line (L44, 16:03:50.548); runner exit 124 as stated |
| LOG TAIL LOST? | the program's rule (S:92) is that a missing closing line voids the report. Here it is missing because the program never reached `finish()`, not (as far as the log shows) because text was cut: there is nothing between L44 and the timeout line, and no `[CUT]` |
| `WORDS` L23 | by hand: TX `$7C` = SSSSS %11110 (async transmit) << 1 with TT %01; RX `$3E` = SSSSS %11111 (async receive), TT %00; monitor `$7000_0000` = A %0111; X 8 bits `$0008_0007` = 8 clocks a bit, 8 - 1; X 9 bits `$0008_0008`. All as expected; the program proceeded past `words_ok()` (it printed the predictions and went on to `run_all`), so it judged them equal. I did not independently decode `$D088_0200` |

So the log holds no measurement: the header and the pre-registered outcomes only.

## 1. Where the hang was

Order in `main()` (S:516-547): the title lines (L21-L22), `words_ok()` (L23), `print_predictions()` (S:1287-1311, L24-L44),
then `run_all()` (S:569-582, 655 rows x 3 runs), then `check_controls()`, `scan_sweeps()`, the four arms.

- L44 is the last `say` in `print_predictions()` (S:1311, "a stretch at both levels can make a leg not read ..."): the predictions
  completed.
- The first print after `run_all()` is in `check_controls()` (the `K0 WORDS AND CAPTURES` line, S:1326). Nothing in `run_all()`
  prints on success; on a failed row it prints `RIG FAIL: an engine cog did not report done in row N` (S:579).
- Neither line is in the log, and `(an engine cog did not report done within its limit; cog 0 stopped it)` (S:602) is not either.
  So cog 0 was **inside `run_all()`**, in the row loop (S:577), and no row had exhausted its 100 ms engine limit (that would have
  printed and returned).

**The wait.** In cog 0, the only waits inside `run_all()` are `start_wait()` -> `wait_done()` (S:604-618): a poll of `blk[BK_DONE]` with
`waitus(POLL_US)` between polls, bounded at `ENG_WAIT_MS * (1000 / POLL_US)` = 10,000 polls. I found no unbounded loop in cog 0's row path:
`set_row`, `bytefill`, `collect` (`seq_hits`, `span_same`, `pad_same`, `decode`: all `repeat ... from ... to ...` loops or `repeat while`
with increments) are bounded, and every engine wait is a WAITX or a WAITCT1 on a target the engine set (S:327-329). So by reading, the
hang is not reproducible as a code path: the most likely single place is `waitus` inside `wait_done` (S:617) in one of the 1,965
engine starts, or the 655-row loop simply running far longer than the header's "under 10 s" (S:338-343).

Which of the two I cannot say from this log. The facts to weigh:

1. Elapsed time. The header expects 1,965 engine runs at about 60 us each plus decode (S:338-340): well under 10 s. The runner allows
   30 s. The log shows the program silent for 28.9 s after L44.
2. **Time-base anomaly in this same batch.** In BV-08's log (`headless_261215-160338.log`) the program's `finish()` `waitms(100)` took
   16 ms between L204 and L205 (40.101 to 40.117); in BV-07, BV-09 and BV-10 the same gap is 96 ms (38.121 to 38.217, 47.349 to 47.445,
   49.050 to 49.146). A program's waits running at a fraction of the programmed time in one program of the batch is evidence the
   waits (`waitus`, `waitms`, via `clkfreq`) can be wrong on this chip state; BV-11 uses `waitus` between polls. The same
   anomaly is not shown for BV-11 here (it never reached `finish()`).
   This is a hypothesis only: it would make the polling loop run short or long, and the log has no timestamp inside the silent 28.9 s.
3. If `waitus` ran short, a wait of 10,000 polls would end in milliseconds, the engine would be declared not reporting, and the RIG FAIL
   line would print: it did not print. If `waitus` ran long (a corrupted `clkfreq`), the first poll alone could take longer than the runner's
   limit with nothing printed: this fits the log and is the only mechanism I found that fits it. I could not verify it.

I do not claim a cause. **Location: cog 0 inside `run_all()` (S:569-582), no row's engine had timed out; the likeliest wait is
`wait_done`'s `waitus(POLL_US)` (S:617).** A recompile with a progress print per 50 rows, or a read of `clkfreq` (hub long $14) at
the first row, would settle it; not mine to run.

## 2. Arm verdicts

None was produced. Arms B, Z, U and V have no raw value, no control and no leg in the log. NO VERDICT is the right reading and is
not printed by the program (it never reached the arms); it is **VOID** by absence.

| Arm | My verdict | Printed reproduced | VOID | Reference-frame concern |
|---|---|---|---|---|
| B VO-J-095 | no result (program did not complete) | n/a (nothing printed) | yes | n/a (no data); the header itself names E as issue-clock arithmetic, not pad time |
| Z g3 6 (printed sub-reading) | no result | n/a | yes | n/a |
| U g3 16 | no result | n/a | yes | n/a |
| V g3 17 | no result | n/a | yes | n/a |

VOID list: the whole run. Cause: the program stopped printing after the pre-registered outcomes and never reached its first control; the
wait it was in is inside `run_all()` (section 1).

Points I could not reproduce: the hang's exact wait and cause (section 1).

## NOT CHECKED

- The binary hash, the build, and whether the loaded image is the HEAD source.
- Any arm's design for the reference frames it would have used (B's E compares a DRVH issue frame with an RDPIN issue frame by
  construction, and says so, S:25-31).
- `clkfreq` in the chip during the run (not in the log).
