# Runner proof: run-bench.sh against stub pnut-term-ts and pnut-ts

Two shell scripts stand in for the real tools. The stub `pnut-term-ts`
returns, per program, a chosen exit code and writes a log with or without
`=== END ===`, an empty log, or no log at all; per `-n` call it answers or
refuses. The stub `pnut-ts` prints a version line for `-V`, writes the file
named by `-o` (a fixed size), or fails on demand with a compiler error line.
They live outside the repo (scratchpad `runner-stub/`), with the suite
`run-suite.sh`. The suite copies `bench/run-bench.sh` into a fresh folder per
scenario, puts the stubs first on `PATH`, and runs `bash run-bench.sh ...`.
The suite asserts: each expected line is searched for in the terminal output
and `run-summary.md`, a missing line is reported `MISSING`, and the suite exits
1 if any is missing. Whole suite run under `bash` and under `bash --posix`:
107 assertions pass under each (`assertions: 107 passed, 0 failed`).

Not run against the real `pnut-term-ts` or on macOS: the container has neither
the terminal nor a Mac. Terminal facts (flags, exit codes, log directory, `-n`)
are as documented, not measured. The real `pnut-ts` (1.55.12, Linux) was run
by hand to learn its version flag (`-V` prints `PNut-TS: v1.55.12`, exit 0) and
what it writes (`pnut-ts -d -o build/x.bin x.spin2` writes only `build/x.bin`;
without `-o` it writes `x.bin` beside the source); the suite itself uses the stub.

## Branch table

Line numbers are manifest file line numbers. Scenario S1 has two header
`# wire:` lines, so its first program is line 3. Sources are `.spin2`, and the
runner loads `build/<name>.bin`; the run rows name the built bin.

| Branch | Scenario / line | Expected line in run-summary.md | Observed line in run-summary.md |
|---|---|---|---|
| exit 0, END found | S1 line 3 | PASS: END found (exit 0) | `- line 3: build/a_end.bin, expect END, exit 0, END found yes, log logs/run-1.log => PASS: END found (exit 0)` |
| exit 124, END in log | S1 line 4 | PASS, noted as timeout elapsed | `- line 4: build/b_t124.bin, expect END, exit 124, END found yes, log logs/run-2.log => PASS: END found (timeout elapsed, exit 124)` |
| exit 0, no END | S1 line 5 | FAIL: terminal ended without END | `- line 5: build/c_noend0.bin, expect END, exit 0, END found no, log logs/run-3.log => FAIL: terminal ended without END` |
| no-END control, output but no END | S1 line 6 | PASS: control held | `- line 6: build/d_ctrl.bin, expect no-END, exit 0, END found no, log logs/run-4.log => PASS: control held (no END)` |
| no-END control, END found | S1 line 7 | FAIL: control did not hold | `- line 7: build/e_ctrlbad.bin, expect no-END, exit 0, END found yes, log logs/run-5.log => FAIL: control did not hold (END found)` |
| exit 125 | S1 line 8 | WARN: log may be truncated | `- line 8: build/f_trunc.bin, expect END, exit 125, END found yes, log logs/run-6.log => WARN: log may be truncated` |
| missing log (exit 0, no new file; older logs exist) | S1 line 9 | FAIL: log file missing | `- line 9: build/g_missing.bin, expect END, exit 0, END found -, log - => FAIL: log file missing` |
| exit 3 once, retry succeeds | S1 line 10 | retry note, then PASS | `line 10: exit 3 (download failed), retrying once` then `- line 10: build/h_retry.bin, ... exit 0, END found yes, log logs/run-9.log => PASS: END found (exit 0)` |
| exit 3 twice, `-n` answers | S1 line 11 | raw `-n` output, FAIL: download failed, next | `Device check ... exit 0, raw output: Found 1 device: /dev/cu.usbserial-STUB` then `- line 11: build/i_dlfail.bin, expect END, exit 3, END found -, log - => FAIL: download failed`; line 12 ran next |
| exit 124 no END, `-n` answers | S1 line 12 | FAIL: hung, next | `- line 12: build/j_hung.bin, ... exit 124, END found no, ... => FAIL: hung` |
| exit 124 no END, `-n` refuses once then answers | S1 line 13 | two `-n` outputs, FAIL: hung, next | `Device check ... exit 1 ... No devices found`, `Device check ... exit 0 ...`, `- line 13: build/k_hung2.bin ... => FAIL: hung`; line 14 ran next |
| last line runs after all branches | S1 line 14 | PASS | `- line 14: build/m_last.bin, expect END, exit 0, END found yes, log logs/run-14.log => PASS: END found (exit 0)`; summary `Finished manifest-pilot.txt: 6 line(s) failed.` |
| exit 1 | S2 line 2 | STOP: port/device error, stops | `- line 2: build/q.bin, expect END, exit 1, END found -, log - => STOP: port/device error`; `STOPPED at line 2`; runner exit 1; line 3 not run |
| exit 2 | S3 line 1 | STOP: bad command line, stops | `- line 1: build/p.bin, expect END, exit 2, END found -, log - => STOP: bad command line`; runner exit 1; line 2 not run |
| exit 3 twice, `-n` refuses (wedge) | S4 line 4 | replug needed, stopped at line 4 | `=> STOP: download failed, device does not answer` then `replug needed, stopped at line 4`; runner exit 1; line 5 not run |
| exit 124 no END, `-n` refuses twice (wedge) | S5 line 1 | replug needed, stopped at line 1 | two `Device check ... exit 1` blocks, `- line 1: build/p.bin, expect END, exit 124, END found no, log logs/run-1.log => STOP: timeout, device does not answer`, `replug needed, stopped at line 1`; runner exit 1; line 2 not run |
| unknown exit code (7) | S6 line 1 | STOP | `- line 1: build/p.bin, expect END, exit 7, END found -, log - => STOP: unexpected exit code`; runner exit 1 |
| **no-END control, empty log** | S13 line 1 (stub exit 124, empty log) | FAIL: no output (dead link, control not shown) | `- line 1: build/ctl_empty.bin, expect no-END, exit 124, END found no, log logs/run-1.log => FAIL: no output (dead link, control not shown)` |
| **no-END control with output** | S13 line 2 (stub exit 124, one header line) | PASS: control held | `- line 2: build/ctl_out.bin, expect no-END, exit 124, END found no, log logs/run-2.log => PASS: control held (no END)` |
| **expect END, empty log** | S13 line 3 (stub exit 0, empty log) | no new rule: FAIL, no END | `- line 3: build/end_empty.bin, expect END, exit 0, END found no, log logs/run-3.log => FAIL: terminal ended without END`; `Finished ...: 2 line(s) failed.` |
| **compile failure, second of three** | S11 line 2 | nothing loaded, exit 2, compiler output in summary | `- line 2: q.spin2 => BUILD FAILED (pnut-ts exit 1), compiler output:` then ``` `q.spin2:2:error:stub syntax error` ```; line 1 and 3 `=> build/p.bin, 1234 bytes` / `build/r.bin, 1234 bytes`; `Nothing was loaded: 1 program(s) did not compile.`; runner exit 2; no `-r` in the terminal stub's call log; no `Results` section |
| **missing source** | S9 line 2 | named, nothing ran, exit 2 | `manifest line 2: source not found: nope.spin2`; runner exit 2; terminal stub call count unchanged |
| **source not `.spin2`** | S9 line 4 | named, exit 2 | `manifest line 4: source must be a .spin2 file, got: notes.txt` |
| **two sources, one file name** | S15 | named, exit 2 | `manifest line 2: another source is already named t.spin2; build file names must be unique: two/t.spin2`; the same source twice is accepted and runs |
| **`pnut-ts` absent** | S12 | message, exit 2, nothing loaded | `pnut-ts is not on PATH.`; runner exit 2 |
| **compiler version recorded** | S1, S8 | version line | `- compiler version (pnut-ts -V): PNut-TS: v9.9.9-stub`; with the stub refusing `-V`: `- compiler version (pnut-ts -V): not reported` (S8b) |
| **build size recorded** | S1 line 3 | size per program | `- line 3: a_end.spin2 => build/a_end.bin, 1234 bytes` |
| **resume rebuilds** | S14 | lines from `--from` rebuilt | stub compile log after run + `--from 2`: `p` once, `q` twice, `r` twice; `build/q.bin`, `build/r.bin` deleted between runs and present after |
| **pilot manifest** | S16 (real `manifest-pilot.txt`, repo layout `bench/` + `tests/`) | all three lines pass | `- line 22: build/test-bv-00-control-hang.bin, expect no-END, exit 124, END found no, ... => PASS: control held (no END)`; line 23 BV-01 `exit 0, END found yes ... PASS: END found (exit 0)`; line 24 BV-07 the same; `Finished manifest-pilot.txt: 0 line(s) failed.`; compile commands read `pnut-ts -d -o build/test-bv-01-getbrk-ct.bin ../tests/test-bv-01-getbrk-ct.spin2`; `tests/` still holds only its 3 sources |

Printed to the terminal for each build: `+ pnut-ts -d -o build/<name>.bin <source>`; for each load: `+ pnut-term-ts --headless -r build/<name>.bin --end-marker '=== END ===' --timeout <s>` (plus `-p <device>` when given), and `+ pnut-term-ts -n` for each device check.

## Edge: stop and resume (S2, S4, S14)

- S2: manifest p, q, r. q exits 1 and stops at line 2. `--from 2` runs q then r.
  Terminal stub load count: `p` 1, `q` 2 (the stopped attempt and the resume), `r` 1.
- S4: header line, then p, q, r, s. r wedges at line 4. `--from 4` runs r then s.
  Load count: `p` 1, `q` 1, `r` 3 (two attempts before the wedge and the resumed one), `s` 1.
- The resumed run appends a second section to `run-summary.md`; the first
  section is kept (two `## Run` headings in S2).
- A resume builds only the lines it is about to run (S14: `p` built once, `q`
  and `r` twice), so a `.bin` always matches the source on disk.

## Edge: end of Group A (S7)

`manifest-group-a.txt` (2 programs) built and ran both, then printed the stub
`manifest-group-b.txt` header lines `# wire: P4 - P5` and `# wire: P6 - P7`, and
exited 0. No `b1` or `b2` was built or loaded. Last line printed: `Fit the Group B wires, then run: bash run-bench.sh manifest-group-b.txt`.
Started separately, `manifest-group-b.txt` ran `b1`, `b2` and printed
`leave the wires fitted until the Group B results are read`.

## Error cases

- Missing log recorded as failure: S1 line 9. Older logs were in `logs/`, so
  the runner compared against the newest log before the run, not just "any log
  exists".
- A stub `-n` that refuses twice stops the run: S5, runner exit 1.
- Bad manifest (S9): timeout `10s`, missing `nope.spin2`, expect `MAYBE`, and a
  `.txt` source all reported; nothing ran; runner exit 2.
- Usage (S10): no manifest, `--from x`, manifest not found: each prints a
  message, exit 2.
- Terminal version (S8): stub answering `--version` is recorded
  (`pnut-term-ts 9.9.9-stub`); a stub refusing it records `not reported`.
- Compile failure (S11): all three programs were tried, the failure and its
  compiler output are in the summary, nothing was loaded.

## The suite can fail (mutation)

A copy of the runner with the empty-log rule disabled (`elif [ -z "$(tr -d ...` changed to
`elif false && [ -z "$(tr -d ...`), run through the same suite:

```
MISSING: S13 no-END empty log fails  [- line 1: build/ctl_empty.bin, expect no-END, exit 124, ... => FAIL: no output (dead link, control not shown)]
MISSING: S13 two failures  [Finished manifest-pilot.txt: 2 line(s) failed.]
assertions: 105 passed, 2 failed        (suite exit 1)
```

The unmutated runner passes all 107. The mutation was made on a copy in the
scratchpad; `bench/run-bench.sh` was never altered by it.

## Portability checks

- `bash -n run-bench.sh` clean; both suite runs under `bash` and `bash --posix` agree.
- `shellcheck` is not installed in the container; not run.
- The grep for `declare -A`, `local -A`, `mapfile`, `readarray`, `stat -c`,
  `date -d`, `${x,,}`, `${x^^}`, `|&`, `&>>`, `coproc`, `declare -n`,
  `readlink -f`, `sed -i`, `grep -P`, `%N`, `-printf`, `printf -v`, `[[ =~ ]]`
  finds nothing in `run-bench.sh`. The container runs bash 5, so the grep, not the
  run, is the check for bash-4 constructs. The new code uses `awk -F`, `wc -c`,
  `tr -d`, `basename`, `rm -f` and `mkdir -p`, all in BSD userland.

## Pilot attempt 1 (bench Mac, 2026-12-01 23:37): every build failed, nothing loaded

`run-summary.md` (Darwin 25.6.0 arm64, pnut-term-ts v1.1.2, PNut-TS v1.55.12): all three
lines `BUILD FAILED (pnut-ts exit 1)`, each with `error:ENOENT: no such file or directory,
open '../tests/build/<name>.bin'`; the runner stopped before any load, as designed.

- **Cause, measured.** pnut-ts 1.55.12 resolves a relative `-o` path against the
  *source file's* folder, not the current one. Reproduced in the container: from a
  `bench/` folder, `pnut-ts -d -o build/a.bin ../tests/test-bv-01-getbrk-ct.spin2` exits 1;
  the same with `-o "$PWD/build/a.bin"` exits 0 and writes 13,267 bytes into `bench/build/`.
- **Why the stub proof missed it.** The stub `pnut-ts` wrote `-o` relative to the
  current folder, an assumption about the real compiler that was never measured. The
  real compiler was never run on the `bench/` + `../tests/` layout before the pilot.
- **Fix.** `run-bench.sh` passes `-o "$PWD/$_bin"` (the build loop; `$_bin` stays
  relative for the load step, which runs in `bench/`). The stub now resolves a relative
  `-o` against the source's folder and fails with ENOENT when that folder is missing, as
  the real compiler does.
- **Re-proof.** Suite against the fixed runner: 108/108 under bash and `bash --posix`
  (one assertion added: the `.bin` lands in `bench/build/`, and no `tests/build/` is
  created). Control: the unfixed runner against the corrected stub fails 10 assertions,
  exit 1, among them S16, the pilot manifest. The fixed runner with the **real** pnut-ts
  1.55.12 and only the terminal stubbed, on a copy of the `bench/` + `tests/` layout: all
  three build (9,539 / 13,267 / 16,751 bytes, equal to `RUN-SHEET-PILOT.md`), exit 0,
  sources folder unchanged.

## Pilot attempts 2 and 3 (bench Mac, 2026-12-01 23:41): builds good, END detection wrong

Builds: 9,539 / 13,267 / 16,751 bytes, equal to `RUN-SHEET-PILOT.md`. Attempt 2 ran with the
board unpowered: exit 3 "No Propeller v2 device found", the retry was stopped with Ctrl+C,
and the runner went on to lines 24 and 25. Attempt 3: BV-00 exit 124 after 30 s with its two
header lines logged and nothing after them, recorded **FAIL: control did not hold (END
found)**; BV-01 and BV-07 exit 0, PASS.

Measured on pnut-term-ts v1.1.2 (logs `bench/logs/headless_261201-2341*.log`):

- **Every log's header names the marker:** line 4 is `End Markers: "=== END ==="`. The
  runner's `grep -F "=== END ==="` over the whole log therefore found END in every log,
  including BV-00's and the two with no device. BV-00's control itself held.
- **`--end-marker` is honoured:** on the marker the terminal logs `[SYSTEM] End marker
  "=== END ===" detected - initiating shutdown` and exits 0.
- **The log loses its tail on end-marker shutdown:** BV-07's marker line is logged as
  `Cog0  === `; BV-01's verdict line is cut mid-sentence and its marker line is absent.
  Open with Stephen (fix the terminal, or work around in the programs).
- **A hung program is replaced by the next RAM load:** BV-01 loaded straight after BV-00's
  timeout and ran to its end (the pilot's RAM-load question).
- **Ctrl+C reaches the terminal, which exits 0;** bash then went on to the next line.
- Program output lines are `[<timestamp>] Cog<n>  <text>` (two spaces after the cog).

Fixes in `run-bench.sh`: END is found only from the terminal's `[SYSTEM] End marker "…"
detected` line or a program line that is exactly the marker; the no-END control's
"no output" test asks for a program line, not a non-empty file (the header makes every
log non-empty); a trapped Ctrl+C stops the run with a `STOP: interrupted (Ctrl+C)` row and
a resume hint. The stub terminal now writes the measured log shape (header, `[SYSTEM]`
lines, `Cog0` lines, a cut-short marker line plus the detection line) and models Ctrl+C by
signalling its parent. Suite: 114/114 under bash and `bash --posix` (S17: a whole marker
line is END, the header alone is not; S18: Ctrl+C stops at line 1 and line 2 is never
loaded). Control: the runner before this fix fails 20 assertions, among them S16's BV-00.
The new END and program-output tests applied to the seven real logs give BV-00 END no /
output yes, BV-01 and BV-07 END yes, the two no-device logs END no / output no.

## Pilot attempt 4 (bench Mac, 2026-12-02 00:13): runner proven on hardware

`run-summary.md`, run 2026-12-02 00:13:26 (runner at 775c84fd): builds 9,539 / 13,267 / 16,751
bytes; BV-00 exit 124, END found no, **PASS: control held (no END)**, its two header lines in
`logs/headless_261202-001327.log`; BV-01 (loaded straight after the hung BV-00) and BV-07 exit 0,
END found yes, PASS. `Finished manifest-pilot.txt: 0 line(s) failed.`

The log-tail loss repeated exactly: BV-01's verdict line cut at the same character
(`… silicon-doc-text.txt:20`), its marker line absent; BV-07's marker line logged as `Cog0  === `.
Deterministic, so a terminal behaviour, not chance. Filed as `DRAFTS/PNUT-TS-PUNCH-LIST.md` item 19;
worked around in the programs (next section).

## Pilot attempt 5 (bench Mac, 2026-12-02 00:28): the end-of-report line keeps the log whole

Programs at 73385f37: `finish()` prints `--- end of report: N lines above ---`, waits 100 ms, then
`=== END ===`. `run-summary.md`, run 2026-12-02 00:28:31: builds 9,539 / 13,335 / 16,819 bytes (equal to
`RUN-SHEET-PILOT.md`); BV-00 PASS control held (exit 124, no END); BV-01 and BV-07 exit 0, END found, PASS;
0 lines failed.

- BV-01 (`logs/headless_261202-002902.log`): the verdict line is logged whole for the first time
  (`… silicon-doc-text.txt:2040, :2042)`), then `--- end of report: 82 lines above ---`; the log holds 82
  report lines from the title line up to it. Readings unchanged: READING-EVENT-NUMBERS, 10 of 10.
- BV-07 (`logs/headless_261202-002903.log`): `--- end of report: 160 lines above ---`, 160 report lines
  logged. Reading unchanged: READING-RULE, 10 of 10.
- The marker line itself is still not logged; the terminal's `[SYSTEM] End marker … detected` line follows
  the fixed line by 97 ms in both logs, which is what the runner reads.

Before (attempts 3 and 4, old ending) the last verdict line was cut and the count could not be checked;
after, every report line is present and the counts match. The workaround holds on this terminal.

## Still not measured

- The real `pnut-term-ts`: its exit codes, the log directory and file naming,
  `-n`, whether `--end-marker` is honoured, and a hung BV-00 replaced by the next load.
- That the `.bin` pnut-ts builds on macOS is the size the run sheets expect (pilot
  attempt 2 records it). `-V` measured on the Mac: `PNut-TS: v1.55.12`.
- The `wc -c`, `awk` and `tr` output formats on BSD (the code strips `wc`'s padding
  and does not rely on a particular awk beyond `-F` and `-v`).

## Staged manifests through the stubs (2026-12-06)

The earlier stub suite lived in a scratchpad that has since been cleared. Two minimal stubs were rebuilt for this
check, in the scratchpad `stubB/bin/`:
- `pnut-ts` prints a version for `-V` and otherwise writes a 100-byte file to `-o`.
- `pnut-term-ts` answers `--version` and `-n`. On a headless run it writes a log holding the terminal's END
  detection line, then exits 0.

Setup: a copy of `bench/run-bench.sh`, the staged `manifest-group-a.txt` and `manifest-group-b.txt`, and every
`tests/*.spin2` went into a fresh folder. The stubs were put first on `PATH`.

`bash run-bench.sh manifest-group-a.txt` (exit 0):
- built all 17 sources, and ran lines 24-40 in order, ending with BV-02-b;
- recorded 17 `PASS: END found` rows;
- printed `Group A is done. Group B wire list:`, then `# wire: P0 - P2`, then `Fit the Group B wires, then run:
  bash run-bench.sh manifest-group-b.txt`.

It never built or loaded BV-15; `run-summary.md` has no BV-15 line.

`bash run-bench.sh manifest-group-b.txt` (exit 0):
- printed the wire list;
- built and ran only line 20 (BV-15), with a PASS row;
- printed `leave the wires fitted until the Group B results are read`.

So Group B can start only on its own restart, after Group A has printed the wire list. This exercises the runner's
branching on the staged files only. The terminal and the compiler were stubs.

## The wire gate through the stubs (2026-12-06)

The runner now gates a manifest that has a wire list. Any END program whose log has no `WIRE GATE: PASSED` program
line stops the run. For this check, the stub terminal writes that line as `WIRE GATE: $STUB_GATE` when the
`STUB_GATE` variable is set, and writes no gate line when it is unset. Each case ran in a fresh copy of the
folder:

| Case | Exit | Result |
|---|---|---|
| Group A, no gate line (no wire list) | 0 | 17 `PASS: END found`; prints the Group B wire list, as before |
| Group B, `STUB_GATE=PASSED` | 0 | line 20 `PASS: END found (exit 0)`; prints `leave the wires fitted ...` |
| Group B, `STUB_GATE=FAILED` | 1 | line 20 `STOP: wire gate not passed`; prints `bash run-bench.sh manifest-group-b.txt --from 20` |
| Group B, no gate line | 1 | the same stop as `FAILED` |

So a manifest without a wire list is unaffected. A wired manifest goes past a program only when that program prints
the passed gate.

*Line number, corrected 2026-12-07:* the table's "line 20" is BV-15's line in `manifest-group-b.txt` before
`9b8c24a1` lengthened its header. In the manifest as committed in `9b8c24a1`, BV-15 is line 22. The stop was
re-proven there in the PropPlug suite below (P10b: `STOP: wire gate not passed`, resume
`bash run-bench.sh manifest-group-b.txt -p P9cektn7 --from 22`).

## PropPlug selection (2026-12-07)

Stephen, 2026-12-07: the bench now has several PropPlugs, and a load sent to the wrong one corrupts other testing.
The runner now requires `-p <serial>`. Before the build, and again before every load (a retry included), it lists
the plugs with `pnut-term-ts -n`. It goes on only when exactly one listed plug has that serial (case ignored), no
other listed plug's path or serial contains it, and every listed plug shows its serial.

**What the rule rests on.**
- **How `-p` selects.** The PNut-Term-TS source (`UsbSerial.getDeviceInfoList` and the `options.plug` lookup, read
  from the PNut-Term-TS project's session records) picks the **first** plug whose path or serial number contains the
  text, case ignored. It searches the same VID 0403 / PID 6015 list that `-n` prints.
- **What `-n` prints.** v1.1.2's real `-n` output on the Mac, in earlier sessions (116 occurrences, as well as
  v1.0.x, v1.1.1 and v1.1.4), is `pnut-term-ts:  USB #1 [/dev/tty.usbserial-P9whu7bn]`: the path alone, with no
  separate serial.
- **Where the serial comes from.** macOS ends an FTDI device's path with its serial number, so the runner reads the
  serial from the `usbserial-` tail. It also reads `<path>,<serial>`, the form the newer source pushes.
- **No-serial plugs.** A plug whose serial shows in neither form might match `-p` unseen, so any such plug in the
  list refuses the load.
- **First draft corrected before any run.** The first draft read only the comma form. Against the measured form it
  would have refused every plug (M4 below).

**Stub.** In the repository, `runner-proof/plug-stub/`: `bin/pnut-term-ts`, `bin/pnut-ts` and `run-suite.sh`.
- The stub terminal's listing files hold each plug's true `<path>,<serial>`. It prints the v1.1.2 path-only form, or
  `<path>,<serial>` with `STUB_FMT=comma`, with the real `pnut-term-ts:  ` prefix and CRLF line ends.
- On a load it picks a plug the way the real `-p` does (first path-or-serial match on the true data) and logs
  `LOAD <bin> -p <text> => <path picked>`.
- A listing can change between `-n` calls (`plugs.<k>` for the k-th call).
- Run: `bash run-suite.sh` from that folder. Work folders go under `$TMPDIR`.

**Result.** 81 of 81 assertions pass under `bash` and under `bash --posix` (`assertions: 81 passed, 0 failed`, run
from the repository folder).

| Case | Listing | Command | Observed |
|---|---|---|---|
| P1 | two plugs | no `-p` | exit 2, `-p <serial> is required`, both plugs printed with serials; no compile, no load |
| P2 | one | `-p 'P9 cek'` | exit 2, `-p must be a PropPlug serial number`; no compile |
| P3 | two | `-p Z0000000` | exit 2, `PropPlug Z0000000 is not connected`, summary `NOT SELECTABLE`, `Nothing was built or loaded` |
| P4 | `…P9cektn7`, `…Q1zzzz99` | `-p P9ce` (partial) | exit 2, not connected; no load (the terminal alone would have taken it) |
| P5 | `XAB12Y` listed before `AB12` | `-p AB12` | exit 2, `Another listed plug's path or serial contains AB12`; no load |
| P6 | two plugs, one serial (comma form) | `-p SAME1234` | exit 2, `2 listed plugs have the serial SAME1234`; no load |
| P7 | `-n` exits 1 | `-p P9cektn7` | exit 2, `pnut-term-ts -n failed (exit 1)`; no load |
| P8 | `no PropPlug Serial Devices Found!` | `-p P9cektn7` | exit 2, not connected; no load |
| P9 | staged `manifest-group-a.txt`, our plug listed **second** | `-p q1ZZZZ99` (case differs) | exit 0; `- device: PropPlug serial q1ZZZZ99, at /dev/tty.usbserial-Q1zzzz99`; **17 loads, all 17 to `…Q1zzzz99`**, none to the other plug; 17 PASS rows; `Fit the Group B wires, then run: bash run-bench.sh manifest-group-b.txt -p q1ZZZZ99` |
| P10 / P10b | staged `manifest-group-b.txt` | `-p P9cektn7`, gate PASSED / FAILED | exit 0, `leave the wires fitted`, load to `…P9cektn7` / exit 1, `STOP: wire gate not passed`, resume `… -p P9cektn7 --from 22` |
| P11 | our plug gone from the 3rd listing | `-p Q1zzzz99` | exit 1, line 2 loaded; at line 3 `STOP: PropPlug Q1zzzz99 not selectable`, `Nothing was loaded for this line`, raw listing `PropPlug check before line 3` in the summary, resume `bash run-bench.sh m.txt -p Q1zzzz99 --from 3`; lines 3 and 4 never loaded |
| P12 | `XP9cektn7` appears before line 4 | `-p P9cektn7` | exit 1, stopped at line 4, no load of line 4, nothing sent to `…XP9cektn7` |
| P13 | two plugs, line 3 hangs | `-p P9cektn7` | `FAIL: hung`, run goes on, line 4 loaded to `…P9cektn7` |
| P14 | line 3 hangs, then our plug gone while the **other** plug stays | `-p P9cektn7` | exit 1, `STOP: timeout, device does not answer`, `replug needed, stopped at line 3`, `Unplug and replug the P2 on PropPlug P9cektn7 (only that one), then run: … -p P9cektn7 --from 3`: the other plug answering is not taken as ours |
| P15 | one | `-p P9cektn7` | printed load `+ pnut-term-ts --headless -r build/p.bin --end-marker '=== END ===' --timeout 30 -p P9cektn7` |
| P16 | comma form | `-p Q1zzzz99` | exit 0, device line with path, 3 loads to `…Q1zzzz99` |
| P17 | `/dev/ttyUSB0` (serial `XP9cektn7` hidden) listed first | `-p P9cektn7` | exit 2, `A listed plug shows no serial`, printed `/dev/ttyUSB0 serial (not shown)`; no load |
| P18 | the measured serials `P9whu7bn`, `P6yh4spg`, v1.1.2 form | `-p P6yh4spg` | exit 0, `- device: PropPlug serial P6yh4spg, at /dev/tty.usbserial-P6yh4spg`, raw `USB #2 [/dev/tty.usbserial-P6yh4spg]` in the summary; nothing to `…P9whu7bn` |

**The suite can fail.** Each mutation is a copy in the scratchpad; `bench/run-bench.sh` was not altered by any.

| Mutation | Result | What it shows |
|---|---|---|
| M1: the check before each load removed | 63 passed, 18 failed (P11, P12, P14 among them) | a plug removed or added mid-run is caught only by the per-load check |
| M2: the device check accepts any listed plug | 78 passed, 3 failed (P14) | another plug answering would have hidden a wedge |
| M3: the no-serial rule removed | 77 passed, 4 failed (P17); the stub log shows `LOAD build/p.bin -p P9cektn7 => /dev/ttyUSB0` | without it, every load would have gone to the other board |
| M4: serial read only from the comma form | 44 passed, 37 failed | the first draft would have refused every plug on v1.1.2 |
| The runner at `9b8c24a1` (before this change) | 23 passed, 58 failed | |

**Portability.** `bash -n` is clean. The bash-4/GNU construct grep (the list in § Portability checks) finds nothing.
The new code uses `awk` with `tolower`, `index`, `match`/`RSTART`, `substr` and user functions, `sed -n` with a BRE
group, `tr -d` and `${x%% *}` / `${x#* }`: all POSIX and in BSD userland.

**Not measured.** The real `pnut-term-ts -n` and `-p` on this bench with two plugs connected. The first real run
records the raw listing in `run-summary.md` (`PropPlug check before the run`). If the listing is in a form the runner
does not read, it finds no plug and nothing is built or loaded.

## Non-DEBUG lines and the flash banner (2026-12-16)

A manifest line may carry a fourth field, `nodebug@<baud>`: that line is built
without `-d` and loaded with `-b <baud>` added (`-p <serial>` stays). The runner
also copies each load's flash banner (the first `Cog0` line that is not an
`INIT` line, before the first `Prop_Ver`) into `run-summary.md`, or records
`no flash banner`.

**Stub.** The suite is the PropPlug-selection suite above, extended. `bin/pnut-ts`
logs `FLAGS <bin> debug=yes|no` per build; `bin/pnut-term-ts` logs
`ARGS <bin> baud=<-b value or none>` per load and, with `STUB_BANNER=<text>`,
writes the flash image's lines in the captured log form (two `INIT` lines, the
banner, `Prop_Ver G`) before the program's lines; `STUB_BANNER=none` writes them
without a banner; unset writes none of them.

| Case | Manifest | Observed |
|---|---|---|
| N1 | three lines, the second `nodebug@2000000` | exit 0; `-b 2000000` on that load only; `pnut-ts` without `-d` on that build only (two builds with `-d`); the banner copied for all three loads, the program's own first line never taken as the banner |
| N2 | a fourth field of `debug`, `nodebug`, `nodebug@`, `nodebug@20x0`, `nodebug@-1`, `NODEBUG@2000000`; a fifth field | exit 2, `Nothing ran.`, nothing built, nothing loaded |
| N3 | log with the `INIT` lines and `Prop_Ver` but no banner; log with no flash lines | exit 0, `no flash banner`, no FAIL or STOP |
| N4 | three-field manifest | no `-b` on any load, `-d` on every build |
| N2e | `nodebug@0`, `nodebug@02000000` | exit 2, "no leading zero", nothing built |
| N5 | a `nodebug@` line expecting `no-END` | exit 2, nothing built or loaded |
| N6 | a `nodebug@` line in a manifest with a wire list | exit 2, nothing built or loaded |
| N7 | one source listed with and without `nodebug@` | exit 2, nothing built; control N7b: the same source twice, both `nodebug@`, runs both loads |
| N8 | a blank `Cog0` line before `Prop_Ver` | exit 0, `no flash banner` (the blank line is not taken as the banner) |

N5 to N7 follow from how the runner reads a log: the end-marker line, `WIRE GATE: PASSED` and a `no-END`
control's "any output" are read from `Cog<n>` lines, the form DEBUG output takes. How the terminal logs plain serial
text is not measured, so a `nodebug@` line is judged on the terminal's own end-marker detection only, and the
combinations that would need the other checks are refused before anything runs.

Full suite, `bash` and `bash --posix`: 183 assertions pass under each (the 81 earlier ones unchanged, 102 added).
Control: the runner before N2e and N5 to N8 were handled fails 19 of the 183, every one in those cases.

**The suite can fail.** Each mutation is a copy in the scratchpad.

| Mutation | Result |
|---|---|
| `-b` passed on every line | 175 passed, 8 failed (N1, N4) |
| `-d` kept on the `nodebug@` build | 180 passed, 3 failed (N1) |
| any fourth token accepted | 166 passed, 17 failed (N2, N2c) |
| banner never recorded | 180 passed, 3 failed (N1) |

**The banner reader on real logs.** The runner's `flash_banner` run over all 65 logs in `bench/logs/` agrees on
every one with an independent search (the first `Cog0  * Hi!` line before the first `Prop_Ver`): 52 give
`* Hi! from FLASH *`, 11 give `* Hi! from FLASH (mac-Win) *`, and 2 (`headless_261201-234103.log`,
`headless_261201-234107.log`) give none.

**Not measured.** The real `pnut-term-ts -b` on a non-DEBUG program, and the runner under macOS `/bin/bash` 3.2 (the
container has bash 5; the new code uses no bash-4 construct and passes under `bash --posix`). The first non-DEBUG
line run on the bench records both.
