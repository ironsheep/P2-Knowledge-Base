# Bench runner

`run-bench.sh` takes a list of P2 test programs (Spin2 sources), builds each
one, then runs them one after another with no one at the keyboard. For each
program it flashes the board, waits for the end marker, reads the log, and
writes the result to `run-summary.md`. Only the sources are tracked in the
repository; the `.bin` files are built on the bench machine and never
committed.

## Where and how to run it

- Run it **inside this folder** (`bench/`). The manifests, the sources named
  in them and the build folder are found relative to where you stand.
- macOS, `bash` 3.2 or later (the stock `/bin/bash` is enough). Use `bash`
  explicitly, as below, so it does not matter that your shell is zsh.
- `pnut-term-ts` and `pnut-ts` must both be on `PATH`. Nothing else is
  needed, and no network.
- One command per group:

```
bash run-bench.sh manifest-pilot.txt
bash run-bench.sh manifest-group-a.txt
bash run-bench.sh manifest-group-b.txt
```

The reruns use `manifest-rerun-b.txt` and `manifest-rerun-a.txt` the same way.

Options:

- `-p <device>`: use this device. Leave it off when exactly one board is
  connected; `pnut-term-ts` picks it.
- `--from <n>`: start at line `<n>` of the manifest file (comment and wire
  lines count). Used to resume after a stop.

## What it does with each manifest line

A manifest line is `<source> <timeout-s> <expect>`. `<source>` is a `.spin2`
file, as a path relative to this folder (for example
`../tests/test-bv-01-getbrk-ct.spin2`). `<expect>` is `END` (the program must
print `=== END ===`) or `no-END` (a control that must not). Lines starting
with `#` are comments. The wire list is the header lines of the form
`# wire: P<a> - P<b>`; the runner prints exactly those lines first.
The whole manifest is checked before anything runs (field count, timeout is
whole seconds, expect is `END` or `no-END`, the source ends `.spin2` and
exists, no two different sources share a file name, `pnut-term-ts` and
`pnut-ts` are on `PATH`); a mistake there means nothing runs (exit 2).

**Build phase.** Next, before the first load, every program in the manifest
(from `--from` on, when resuming) is compiled with
`pnut-ts -d -o build/<name>.bin <source>`, where `<name>` is the source's file
name without `.spin2`. The `-o` option makes the compiler write that one file
and nothing else, so the source folder stays untouched; `build/` is created
beside the runner and its `.bin` files are git-ignored (`*.bin`). Each
build starts by deleting the old `.bin`, so a failed compile cannot leave a
stale one to load. All programs are compiled even when one fails. If any
fails, the runner writes each compiler output and its source to
`run-summary.md`, loads nothing, and exits 2 ("could not start"). A `--from`
resume rebuilds the lines it is about to run, so the `.bin` files always match
the sources on disk; the compile costs seconds.
`run-summary.md` lists the compiler version and each program's `.bin` size.

Each line then runs `pnut-term-ts --headless -r build/<name>.bin --end-marker "=== END ===" --timeout <s>`
(plus `-p <device>` if given). The runner prints each command as it runs it.
It then reads the newest file in `logs/` itself.

| exit | log | result | then |
|---|---|---|---|
| 0 or 124 | has END, expect END | PASS (124 noted as "timeout elapsed") | next line |
| 0 | no END, expect END | FAIL "terminal ended without END" | next line |
| 0 or 124 | no END and at least one line of output, expect no-END | PASS "control held" | next line |
| 0 or 124 | empty log (no output at all), expect no-END | FAIL "no output (dead link, control not shown)" | next line |
| 0 or 124 | has END, expect no-END | FAIL "control did not hold" | next line |
| any | empty log, expect END | no new row: an empty log has no END, so the END rows above apply (FAIL "terminal ended without END" or "hung") | next line |
| 125 | any | WARN "log may be truncated" | next line |
| 0, 124 or 125 | no new log file | FAIL "log file missing" | next line |
| 1 | not read | STOP: port or device error (not a chip result) | stops |
| 2 | not read | STOP: bad command line (not a chip result) | stops |
| 3 | not read | retried once; a second 3 runs the device check: answers means FAIL "download failed" and next line, no answer means wedge | next line or stops |
| 124 | no END, expect END | device check: answers means FAIL "hung" and next line; no answer, one more check; still none means wedge | next line or stops |
| anything else | not read | STOP: unknown exit code | stops |

A wedge writes `replug needed, stopped at line <n>` and stops. Replug the
board and run the same command with `--from <n>`; lines before `<n>` are
not run again.

When a manifest runs to the end:

- `manifest-group-a.txt` prints the Group B wire list (the `# wire:` lines of
  `manifest-group-b.txt`) and exits. It does not run any Group B line. Fit
  those wires, then start Group B with its own command.
- `manifest-group-b.txt` prints `leave the wires fitted until the Group B results are read`.

The last line the runner prints is what you do next.

## run-summary.md

Written in this folder, appended to on every run (nothing is overwritten, so a
resume adds a second section). Each run records the OS (`uname -a`), the
terminal version, the compiler version, the device, the wire list, one line
per build (manifest line number, source, `.bin` path and size in bytes, or the
compiler's output on failure), one line per program run (manifest line number,
`.bin`, expect, exit code, END found, log path, result), and the raw output of
every device check. The runner exits 0 when the manifest finished (failures
included; read the summary), 1 when it stopped, 2 when it could not start
(bad invocation, bad manifest, or a compile failure).

## Assumptions to check on the first run

These come from the `pnut-term-ts` documentation, not from a run on this
Mac. The pilot is the first real run, so they live in one place each at the
top of `run-bench.sh`:

- The log directory is `logs/` beside the runner (`LOG_DIR`), and the newest
  file there is the log of the run just finished. A run that produces no new
  file is recorded as "log file missing".
- "The device answers" means `pnut-term-ts -n` exits 0 and prints at least one
  line (`device_answers`). The raw output is copied into `run-summary.md` so
  this can be checked against what the Mac really prints.
- `pnut-term-ts --version` is tried for the terminal version; that flag is not
  documented. If it fails the summary says "not reported".
- The compiler version comes from `pnut-ts -V` (`COMPILER_VERSION_FLAG`), run
  here against pnut-ts 1.55.12, which prints one line, `PNut-TS: v1.55.12`,
  and exits 0 (`--version` is the same). If the Mac's `pnut-ts` rejects the
  flag, the summary says "not reported"; the compiler's own banner
  (`pnut-ts: * Version ...`) is then the place to read it.
- `pnut-ts -d -o build/<name>.bin <source>` writes exactly that file and
  nothing beside the source (observed with 1.55.12 here: with `-o` only the
  named file appears; without it the compiler writes `<source>.bin` next to
  the source). The runner treats a non-zero exit or a missing or empty `.bin`
  as a failed build.
- The build folder is `build/` beside the runner (`BUILD_DIR`); its `.bin`
  files are git-ignored and it is safe to delete.
- Exit codes are as documented: 0 end, 1 port, 2 bad command line, 3 download,
  124 timeout, 125 drain.
