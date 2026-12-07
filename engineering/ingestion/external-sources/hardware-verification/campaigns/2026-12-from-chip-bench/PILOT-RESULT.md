# Pilot result — from-Chip bench campaign, December 2026

**Verdict: PASS.** The pilot (`bench/manifest-pilot.txt`: BV-00, BV-01, BV-07) met every pass criterion in plan §4
(`engineering/planning/FROM-CHIP-BENCH-CAMPAIGN-SPRINT-PLAN.md`) on the run of 2026-12-02 00:28:31, the fourth run
of the pilot. **The wedge (replug) fallback is not needed**: BV-01 loaded and completed with END straight after the
hung BV-00. Group A may be staged on the unchanged runner.

Line references: `RS` = `bench/run-summary.md`; logs are in `bench/logs/` (git-ignored, written on the bench Mac);
`run-summary.md` is itself untracked, so these line numbers are of the file as it stands in the working tree.

## Pass criteria

| # | Criterion | Result | Evidence |
|---|---|---|---|
| 1 | BV-00 times out without END and the runner moves on (exit 124, no END) | **PASS** | `RS:133`: exit 124, END found no, `logs/headless_261202-002832.log` => PASS: control held (no END). Log `:23` `[SYSTEM] Timeout expired`, `:24` `Shutdown initiated: Timeout`; no `End marker ... detected` line anywhere in it. The runner went on to BV-01 at once (next log starts 00:29:02.796, 0.29 s after the timeout, `headless_261202-002902.log:1`). |
| 2 | BV-01, loaded straight after the hung BV-00, completes with END (a RAM load replaces a running program) | **PASS** | `RS:134`: exit 0, END found yes, `logs/headless_261202-002902.log`. Log `:12` download starts, `:18` `Download completed successfully`, `:102` `VERDICT VO-J-089 ...`, `:103` `--- end of report: 82 lines above ---`, `:104` `[SYSTEM] End marker "=== END ===" detected`. The report lines run `:21` to `:102`, which is 82, so the counted line agrees. The same order held in the 00:13 run (`headless_261202-001327.log` hung, `headless_261202-001357.log:103` END) and in the 23:41:25 run (`headless_261201-234156.log:103`). |
| 3 | BV-07 completes with END | **PASS** | `RS:135`: exit 0, END found yes, `logs/headless_261202-002903.log`. Log `:180` `VERDICT VO-J-091 ...`, `:181` `--- end of report: 160 lines above ---` (report `:21` to `:180` is 160 lines), `:182` End marker detected. |
| 4 | `run-summary.md` lists all three with the OS, terminal-version and pnut-ts-version lines, and each build's .bin size | **PASS** | `RS:118` OS (`Darwin ev3studio 25.6.0 ... arm64`), `RS:119` terminal version `v1.1.2`, `RS:120` compiler `PNut-TS: v1.55.12`; builds `RS:127-129` (9539, 13335, 16819 bytes); results `RS:133-135`; `RS:137` `Finished ... 0 line(s) failed.` |
| 5 | Sizes equal `RUN-SHEET-PILOT.md`'s, or the difference is explained | **PASS** | Run sheet (`RUN-SHEET-PILOT.md:21-23`): 9,539 / 13,335 / 16,819. The 00:28 run: 9539 / 13335 / 16819. Equal. The same three sources compiled here with pnut-ts 1.55.13 give 9539 / 13335 / 16819 again (so 1.55.12 and 1.55.13 agree on them). The 68-byte growth between the 00:13 run and the 00:28 run is explained below. |
| 6 | BV-00's log holds its two header lines | **PASS** | `logs/headless_261202-002832.log:21` `BV-00 control: runner hang path; this program never ends and never prints the end marker`, `:22` `expected runner record: exit 124, end marker not found, PASS control held (no END); no pins; running forever in cog 0`. |
| 7 | The record shows whether the terminal honoured `--end-marker` (exit 0) or the runner found END only after a timeout (124) | **Honoured** | BV-01 and BV-07 both ended with exit 0 (`RS:134-135`), 0.1 s after their last report line, on the terminal's own `End marker "=== END ===" detected - initiating shutdown` line (BV-01 log `:104`, BV-07 log `:182`). No END-expected line needed the timeout. The full-run timeouts therefore stay at each program's hang limit, and the run's length is not restated. |

**The 68-byte growth (BV-01 13,267 to 13,335; BV-07 16,751 to 16,819).** Commit `73385f37` (2026-12-02 00:26:49,
between the 00:13:26 and 00:28:31 runs) changed exactly these two sources in `tests/` (BV-00 is unchanged, 9,539 in
both). Its message: pnut-term-ts v1.1.2 loses text received just before the end marker, so `finish()` now prints
`--- end of report: N lines above ---`, waits 100 ms, then prints `=== END ===`. The diff adds, in each program, a
`lineCount` VAR long, `lineCount := 0` in `main`, `lineCount++` in `ln_out()`, and in `finish()` the `ln_s`, `ln_u` and `say`
calls that print the closing line, then a `waitms(100)`; the header gains a LOG TAIL LOST outcome (text only). Both programs
grew by the same 68 bytes. The RUN-SHEET-PILOT sizes were updated in the same commit.

## The early runs (the pilot ran four times; three runs failed, by two runner defects)

| Run | Result | Cause | Fix |
|---|---|---|---|
| 2026-12-01 23:37:11 (`RS:2-39`) | Every build failed (`RS:14`, `:22`, `:30`); nothing loaded. | pnut-ts resolves a relative `-o` against the source file's folder, so `build/<name>.bin` from `../tests/` became `../tests/build/<name>.bin`, which does not exist (ENOENT, `RS:20`). | `f203c995` (23:39:15): the runner passes `$PWD/build/<name>.bin`, an absolute path. |
| 2026-12-01 23:41:02 (`RS:41-65`) | BV-00 recorded FAIL "control did not hold (END found)" (`RS:61`). BV-01 and BV-07 PASS. | Two things. The first BV-00 load failed (`RS:60`, exit 3; `headless_261201-234103.log:13` "No Propeller v2 device found"; the record gives no cause); during the retry's download a Ctrl+C (SIGINT) reached the terminal (`headless_261201-234107.log:13`), which exited 0, and the runner read that log as a result. It then found "END" because every pnut-term-ts v1.1.2 log header carries the line `End Markers: "=== END ==="`, so a whole-log search always matches (`headless_261201-234107.log:4`). | `775c84fd` (23:44:21): END is taken only from the terminal's `[SYSTEM] End marker ... detected` line or a program line that is exactly the marker, and the no-output test needs a program line; a trapped Ctrl+C now stops the run with a resume hint instead of going on. |
| 2026-12-01 23:41:25 (`RS:67-89`) | BV-00 recorded FAIL again (`RS:85`): exit 124, END found yes. BV-01, BV-07 PASS. | The same header-line false match. The log (`headless_261201-234126.log`) has no END anywhere but the header (`:4`); the program lines are `:21-22` and the timeout `:23`. | Same fix, `775c84fd`. |
| 2026-12-02 00:13:26 (`RS:91-113`) | All three PASS (`RS:109-111`). | With both fixes in. | none needed; this run predates `73385f37`, hence the old sizes (`RS:104-105`). |
| 2026-12-02 00:28:31 (`RS:115-137`) | All three PASS (`RS:133-135`). | With `73385f37`'s sources. | The result above. |

Both fixes are in the runner (at `19258cef`, `bench/run-bench.sh:299-302` absolute `-o`; `:399-409` END detection;
later changes moved those lines, not the code). A stub-proof of each is in `runner-proof/RESULT.md`.

Note on criterion 2: BV-01 also loaded and finished after a hung BV-00 in the 23:41:25 run
(`headless_261201-234156.log:103`) and the 00:13 run (`headless_261202-001357.log:103`), so the observation was made
three times, not once; the 23:41:02 run does not count (its BV-00 download was aborted, so BV-00 never ran).

## What the pilot does not show

- A program that crashes by executing garbage (BV-02-b is designed to risk this) was not in the pilot. BV-00 hangs in a
  clean loop in cog 0. That a RAM load replaces such a hung cog 0 is measured; that it replaces a cog 0 or hub disturbed
  by wild hub execution is not. The Group A manifest therefore runs BV-02-b last.
- The one `exit 3` (download failed, "No Propeller v2 device found", 23:41:03) was not reproduced and its cause is not
  recorded. The runner's retry-once path ran the retry; the retry's download was cut off by the Ctrl+C, so the retry itself
  is not a result either.
