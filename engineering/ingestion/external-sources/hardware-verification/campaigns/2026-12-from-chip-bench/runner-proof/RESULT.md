# Runner proof: run-bench.sh against a stub pnut-term-ts

The stub is a shell script that stands in for `pnut-term-ts`. Per program it
returns a chosen exit code and writes a log with or without `=== END ===` (or
no log at all); per `-n` call it answers or refuses. It lives outside the
repo (scratchpad `runner-stub/`), with its suite `run-suite.sh`. The suite
copies `bench/run-bench.sh` into a fresh folder per scenario, puts the stub
first on `PATH`, and runs `bash run-bench.sh ...`. Whole suite run twice,
under `bash` and under `bash --posix`; the outputs differ only in the
echoed command line and timestamps.

Not run against the real `pnut-term-ts` or on macOS: the container has
neither. Tool facts (flags, exit codes, log directory, `-n`) are as
documented, not measured.

## Branch table

Line numbers are manifest file line numbers. Scenario S1 has two header
`# wire:` lines, so its first program is line 3.

| Branch | Scenario / line | Expected line in run-summary.md | Observed line in run-summary.md |
|---|---|---|---|
| exit 0, END found | S1 line 3 | PASS: END found (exit 0) | `- line 3: a_end.bin, expect END, exit 0, END found yes, log logs/run-1.log => PASS: END found (exit 0)` |
| exit 124, END in log | S1 line 4 | PASS, noted as timeout elapsed | `- line 4: b_t124.bin, expect END, exit 124, END found yes, log logs/run-2.log => PASS: END found (timeout elapsed, exit 124)` |
| exit 0, no END | S1 line 5 | FAIL: terminal ended without END | `- line 5: c_noend0.bin, expect END, exit 0, END found no, log logs/run-3.log => FAIL: terminal ended without END` |
| no-END control, no END | S1 line 6 | PASS: control held | `- line 6: d_ctrl.bin, expect no-END, exit 0, END found no, log logs/run-4.log => PASS: control held (no END)` |
| no-END control, END found | S1 line 7 | FAIL: control did not hold | `- line 7: e_ctrlbad.bin, expect no-END, exit 0, END found yes, log logs/run-5.log => FAIL: control did not hold (END found)` |
| exit 125 | S1 line 8 | WARN: log may be truncated | `- line 8: f_trunc.bin, expect END, exit 125, END found yes, log logs/run-6.log => WARN: log may be truncated` |
| missing log (exit 0, no new file; older logs exist) | S1 line 9 | FAIL: log file missing | `- line 9: g_missing.bin, expect END, exit 0, END found -, log - => FAIL: log file missing` |
| exit 3 once, retry succeeds | S1 line 10 | retry note, then PASS | `line 10: exit 3 (download failed), retrying once` then `- line 10: h_retry.bin, ... exit 0, END found yes, log logs/run-9.log => PASS: END found (exit 0)` |
| exit 3 twice, `-n` answers | S1 line 11 | raw `-n` output, FAIL: download failed, next | `Device check ... exit 0, raw output: Found 1 device: /dev/cu.usbserial-STUB` then `- line 11: i_dlfail.bin, ... exit 3 ... => FAIL: download failed`; line 12 ran next |
| exit 124 no END, `-n` answers | S1 line 12 | FAIL: hung, next | `- line 12: j_hung.bin, ... exit 124, END found no, ... => FAIL: hung` |
| exit 124 no END, `-n` refuses once then answers | S1 line 13 | two `-n` outputs, FAIL: hung, next | `Device check ... exit 1 ... No devices found`, `Device check ... exit 0 ...`, `- line 13: k_hung2.bin ... => FAIL: hung`; line 14 ran next |
| last line runs after all branches | S1 line 14 | PASS | `- line 14: m_last.bin ... => PASS: END found (exit 0)`; summary `Finished manifest-pilot.txt: 6 line(s) failed.` |
| exit 1 | S2 line 2 | STOP: port/device error, stops | `- line 2: q.bin, expect END, exit 1, END found -, log - => STOP: port/device error`; `STOPPED at line 2`; runner exit 1; line 3 not run |
| exit 2 | S3 line 1 | STOP: bad command line, stops | `- line 1: p.bin, ... exit 2 ... => STOP: bad command line`; runner exit 1; line 2 not run |
| exit 3 twice, `-n` refuses (wedge) | S4 line 4 | replug needed, stopped at line 4 | `- line 4: r.bin, ... exit 3 ... => STOP: download failed, device does not answer` then `replug needed, stopped at line 4`; runner exit 1; line 5 not run |
| exit 124 no END, `-n` refuses twice (wedge) | S5 line 1 | replug needed, stopped at line 1 | two `Device check ... exit 1` blocks, `- line 1: p.bin, ... exit 124, END found no, ... => STOP: timeout, device does not answer`, `replug needed, stopped at line 1`; runner exit 1; line 2 not run |
| unknown exit code (7) | S6 line 1 | STOP | `- line 1: p.bin, ... exit 7 ... => STOP: unexpected exit code`; runner exit 1 |

Printed to the terminal for each command: `+ pnut-term-ts --headless -r <bin> --end-marker '=== END ===' --timeout <s>` (plus `-p <device>` when given), and `+ pnut-term-ts -n` for each device check.

## Edge: stop and resume (S2, S4)

- S2: manifest p, q, r. q exits 1 and stops at line 2. `--from 2` runs q then r.
  Stub call log: `p`, `q`, `q`, `r`. p ran once, q twice (the stopped attempt and the resume), r once.
- S4: header line, then p, q, r, s. r wedges at line 4. `--from 4` runs r then s.
  Stub call log: `p`, `q`, `r`, `r` (the retry), then after the resume `r`, `s`.
  p and q (completed) ran once each; nothing ran twice except the stopped line and its retry.
- The resumed run appends a second section to `run-summary.md`; the first
  section is kept.

## Edge: end of Group A (S7)

`manifest-group-a.txt` (2 programs) ran both, then printed the stub
`manifest-group-b.txt` header lines `# wire: P4 - P5` and `# wire: P6 - P7`, and
exited 0. Stub call log after Group A: `--version`, `a1`, `a2` only; no `b1`
or `b2`. Last line printed: `Fit the Group B wires, then run: bash run-bench.sh manifest-group-b.txt`.
Started separately, `manifest-group-b.txt` ran `b1`, `b2` and printed
`leave the wires fitted until the Group B results are read`.

## Error cases

- Missing log recorded as failure: S1 line 9 (above). Older logs were in
  `logs/`, so the runner compared against the newest log before the run, not
  just "any log exists".
- A stub `-n` that refuses twice stops the run: S5 (above), runner exit 1.
- Bad manifest (S9): timeout `10s`, missing `nope.bin`, expect `MAYBE` all
  reported; nothing ran; runner exit 2; stub call log unchanged.
- Usage (S10): no manifest, `--from x`, manifest not found: each prints a
  message, exit 2.
- Terminal version (S8): stub answering `--version` is recorded
  (`pnut-term-ts 9.9.9-stub`); a stub refusing it records `not reported`.

## Portability checks

- `bash -n run-bench.sh` clean; both suite runs under `bash` and `bash --posix` agree.
- `shellcheck` is not installed in the container; not run.
- The grep for `declare -A`, `local -A`, `mapfile`, `readarray`, `stat -c`,
  `date -d`, `${x,,}`, `${x^^}`, `|&`, `&>>`, `coproc`, `declare -n`,
  `readlink -f`, `sed -i`, `grep -P`, `%N`, `-printf`, `printf -v`, `[[ =~ ]]`
  finds nothing in `run-bench.sh`. The container runs bash 5, so the grep, not the
  run, is the check for bash-4 constructs.
