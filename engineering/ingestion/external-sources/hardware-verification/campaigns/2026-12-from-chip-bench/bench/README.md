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
- One command per group, each naming the PropPlug by its full serial number:

```
bash run-bench.sh manifest-pilot.txt -p <serial>
bash run-bench.sh manifest-group-a.txt -p <serial>
bash run-bench.sh manifest-group-b.txt -p <serial>
```

The reruns use `manifest-rerun-b.txt` and `manifest-rerun-a.txt` the same way. The follow-on campaign's programs
run from here too, with `manifest-follow-on.txt`, after a power-cycle of the board; its run sheet is
`../../2026-12-from-chip-follow-on/RUN-SHEET.md`. Its re-run uses `manifest-follow-on-rerun.txt`, with no power-cycle;
its run sheet is `RUN-SHEET-RERUN.md` beside the first.

Options:

- `-p <serial>` (required): the PropPlug to run against, by its full serial
  number. `pnut-term-ts -n` lists the plugs, one line each,
  `USB #<i> [/dev/tty.usbserial-<serial>]`: the serial is the end of the path
  (for example `P9whu7bn`). Run without `-p` and the runner prints each plug's
  path and serial, and stops.
- `--from <n>`: start at line `<n>` of the manifest file (comment and wire
  lines count). Used to resume after a stop.

## Which PropPlug

Several PropPlugs may be connected, and a program loaded through the wrong one
overwrites whatever that board is running. `pnut-term-ts -p` takes the first
listed plug whose path or serial *contains* the text given, case ignored, and
with no `-p` it may use a saved default plug. So the runner does not leave the
choice to the terminal:

- `-p` is required, and must be letters, digits, `.`, `_` or `-`.
- Before anything is built, the runner lists the plugs (`pnut-term-ts -n`) and
  goes on only when **exactly one** listed plug has this serial (case ignored),
  **no other** listed plug's path or serial contains it, and every listed plug
  shows its serial. Only then can the
  terminal's `-p` select this plug and no other. Otherwise it says why (not
  connected; two plugs with this serial; another plug's name contains it; a
  listed plug shows no serial, so it cannot be ruled out; or the listing
  failed), prints the plugs it saw, builds and loads nothing, and exits 2. A partial serial is refused even when the terminal would accept it.
- The same check runs again before **every** load, a download retry included,
  because plugs can be connected or removed during a run. A failed check stops
  the run at that line (`STOP: PropPlug <serial> not selectable`), with
  nothing loaded for it, and prints the resume command.
- `run-summary.md` records the plug found (`- device: PropPlug serial
  <serial>, at <path>`) and the raw listing, and every command the runner
  prints (resume, the Group B command at the end of Group A, replug) carries
  the same `-p`.

## What it does with each manifest line

A manifest line is `<source> <timeout-s> <expect> [nodebug@<baud>]`. `<source>`
is a `.spin2` file, as a path relative to this folder (for example
`../tests/test-bv-01-getbrk-ct.spin2`). `<expect>` is `END` (the program must
print `=== END ===`) or `no-END` (a control that must not). The optional
fourth field `nodebug@<baud>` (digits, for example `nodebug@2000000`) is for a
program that only writes to the serial port, with no DEBUG: that line is built
with `pnut-ts` **without** `-d` and loaded with `-b <baud>` added to the
terminal call (`-p <serial>` stays). A line with three fields is built with `-d`
and loaded without `-b`. Any other fourth field, a baud that is not all digits
(or has a leading zero), or a fifth field is refused before anything is built
(exit 2). The runner reads a program's own lines in the log by their `Cog<n>`
prefix, the form DEBUG output takes; how the terminal logs plain serial text is
not yet measured. So a `nodebug@` line is judged on the terminal's own
end-marker detection only, and is refused (exit 2) if it expects `no-END`, if
the manifest has a wire list (the wire gate reads DEBUG lines), or if its
source is also listed without `nodebug@` (the two would share one `.bin`). Lines starting
with `#` are comments. The wire list is the header lines of the form
`# wire: P<a> - P<b>`; the runner prints exactly those lines first.
The whole manifest is checked before anything runs (field count, timeout is
whole seconds, expect is `END` or `no-END`, a fourth field is `nodebug@<baud>` as above, the source ends `.spin2` and
exists, no two different sources share a file name, `pnut-term-ts` and
`pnut-ts` are on `PATH`); a mistake there means nothing runs (exit 2).

**Build phase.** Next, before the first load, every program in the manifest
(from `--from` on, when resuming) is compiled with
`pnut-ts -d -o build/<name>.bin <source>` (without `-d` on a `nodebug@` line),
where `<name>` is the source's file name without `.spin2`. The `-o` option makes the compiler write that one file
and nothing else, so the source folder stays untouched; `build/` is created
beside the runner and its `.bin` files are git-ignored (`*.bin`). Each
build starts by deleting the old `.bin`, so a failed compile cannot leave a
stale one to load. All programs are compiled even when one fails. If any
fails, the runner writes each compiler output and its source to
`run-summary.md`, loads nothing, and exits 2 ("could not start"). A `--from`
resume rebuilds the lines it is about to run, so the `.bin` files always match
the sources on disk; the compile costs seconds.
`run-summary.md` lists the compiler version and each program's `.bin` size.

Each line then runs `pnut-term-ts --headless -r build/<name>.bin --end-marker "=== END ===" --timeout <s> -p <serial>`,
after the PropPlug check above. The runner prints each command as it runs it.
A `nodebug@<baud>` line adds `-b <baud>` after `-p <serial>`.
It then reads the newest file in `logs/` itself.

**Flash banner.** Every download runs the board's flash image first, which
prints a banner line before the terminal reports `Prop_Ver` and loads the
program. For each load whose log is read, the runner copies the first `Cog0`
line that is not an `INIT` line and comes before the first `Prop_Ver` line into
`run-summary.md` as `- line <n>: flash banner: <text>`. A log with no such line
records `- line <n>: no flash banner`, which is not an error.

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

"The device answers" means the plug with this serial is still listed by
`pnut-term-ts -n`; another plug in the list does not count.

A wedge writes `replug needed, stopped at line <n>` and stops. Replug that
board's PropPlug (only that one) and run the same command with `--from <n>`;
lines before `<n>` are not run again.

When a manifest runs to the end:

- `manifest-group-a.txt` prints the Group B wire list (the `# wire:` lines of
  `manifest-group-b.txt`) and exits. It does not run any Group B line. Fit
  those wires, then start Group B with its own command, which it prints with
  the same `-p <serial>`.
- `manifest-group-b.txt` prints `leave the wires fitted until the Group B results are read`.

The last line the runner prints is what you do next.

## run-summary.md

Written in this folder, appended to on every run (nothing is overwritten, so a
resume adds a second section). Each run records the OS (`uname -a`), the
terminal version, the compiler version, the PropPlug (serial and path), the
wire list, the plug listing taken before the run, one line
per build (manifest line number, source, `.bin` path and size in bytes, or the
compiler's output on failure), one line per program run (manifest line number,
`.bin`, expect, exit code, END found, log path, result), the flash banner of
each load (or `no flash banner`), and the raw output of
every device check and of any failed PropPlug check. The runner exits 0 when
the manifest finished (failures included; read the summary), 1 when it
stopped, 2 when it could not start (bad invocation, no `-p`, a PropPlug that
is not selectable, bad manifest, or a compile failure).

## Assumptions to check on the first run

These come from the `pnut-term-ts` documentation, not from a run on this
Mac. The pilot is the first real run, so they live in one place each at the
top of `run-bench.sh`:

- The log directory is `logs/` beside the runner (`LOG_DIR`), and the newest
  file there is the log of the run just finished. A run that produces no new
  file is recorded as "log file missing".
- `pnut-term-ts -n` prints one line per plug, `pnut-term-ts:  USB #<i>
  [<path>]`. That form is taken from v1.1.2's real output on the Mac in
  earlier sessions; `plug_list` has not yet read it on this bench. macOS ends
  an FTDI plug's path with its serial number (`/dev/tty.usbserial-P9whu7bn`),
  so the serial is read from there. The `<path>,<serial>` form that newer
  PNut-Term-TS source prints is read too. A plug whose serial shows in
  neither form cannot be ruled out as a `-p` match, so its presence stops the
  run before anything loads. "The device answers" means `-n` exits 0 and
  lists the plug with this serial (`device_answers`). The raw output is
  copied into `run-summary.md`. If the Mac prints the list in some other
  form, the check before the run finds no plug, so nothing is built or
  loaded, and the printed raw output shows the form to adapt `plug_list` to.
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
