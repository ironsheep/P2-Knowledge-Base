# Run sheet — from-Chip bench campaign, Group A (bare board, USB only), December 2026

Seventeen programs, one command, one unattended run. **Bare board, nothing attached, no wires fitted.** Every
program keeps to P0–P15 and P32–P47 for anything it drives or configures (nothing is attached to P0–P15). The
pilot passed (`PILOT-RESULT.md`). Since then the runner has gained the wire gate (Group B only) and the PropPlug
check (item 6 below), both proven on stubs here (`runner-proof/RESULT.md`), not yet on the bench.

Every program was read by a fresh reviewer to READY before this sheet was written (`rig-review/BV-NN.md`). Each
source states its own purpose, register ids, controls and possible outcomes in its header.

**For the run**
1. USB serial connected (DEBUG on P62/P63). Board on its 20 MHz crystal; each program sets 200 MHz at load.
2. On the Mac: `pnut-term-ts` and `pnut-ts` on `PATH`. The runner builds all seventeen programs from `tests/` with
   `pnut-ts -d` before it loads anything, and records the compiler version and each `.bin` size in `run-summary.md`.
   If one fails to compile, nothing loads (exit 2). No `.bin` is kept in the repository. The `.bin` sizes below were
   compiled here with **pnut-ts 1.55.13** (the pilot ran 1.55.12; the three pilot programs gave the same sizes under
   both). Check the sizes in `run-summary.md` against this table; a different size means a different source or
   compiler.
3. **No power-cycle is needed** before or between loads. A program that hangs is timed out by the runner and the next
   program is loaded straight after it (measured in the pilot, `PILOT-RESULT.md`).
4. **No wires are fitted.** Fitting a Group B wire before this run would change what the pad-reading programs read.
5. End marker: `=== END ===`, the last line each program prints, preceded by `--- end of report: N lines above ---`.
6. **Name the PropPlug.** Several plugs may be connected, so every command names this board's plug by its full
   serial number: `-p <serial>`. `pnut-term-ts -n` lists the plugs as `USB #<i> [/dev/tty.usbserial-<serial>]`; the serial is the end of the
   path (for example `P9whu7bn`), or run the command without `-p` and the runner prints each plug's serial. Before the
   build, and again before every load, the runner lists the plugs and loads only if exactly one has that serial, no
   other plug's path or serial contains it, and every listed plug shows its serial. Otherwise it loads nothing and
   says why. The plug it found is
   recorded in `run-summary.md` as `- device: PropPlug serial <serial>, at <path>`.

| # | Program (`tests/`) | `.bin` bytes (pnut-ts 1.55.13) | Pins in use (keep clear) | Hang limit | Ends with |
|---|---|---|---|---|---|
| 1 | `test-bv-01-getbrk-ct.spin2` | 13,335 | none | 30 s | `=== END ===` |
| 2 | `test-bv-02-cog-core.spin2` | 29,323 | none | 120 s | `=== END ===` |
| 3 | `test-bv-03-cogs-locks-cordic.spin2` | 27,407 | none | 30 s | `=== END ===` |
| 4 | `test-bv-04a-hub-fifo.spin2` | 28,471 | none | 30 s | `=== END ===` |
| 5 | `test-bv-04b-hub-exec.spin2` | 20,631 | none | 30 s | `=== END ===` |
| 6 | `test-bv-04c-hub-fifo-ops.spin2` | 21,599 | none (hub-execution garbage could drive any pin; none is wired) | 30 s | `=== END ===` |
| 7 | `test-bv-05-multi-cog-hub.spin2` | 29,539 | none | 180 s | `=== END ===` |
| 8 | `test-bv-06-streamer-events.spin2` | 36,959 | none | 30 s | `=== END ===` |
| 9 | `test-bv-07-pulse-order.spin2` | 16,819 | **P4, P5** (P4 driven) | 30 s | `=== END ===` |
| 10 | `test-bv-08-output-mode-timing.spin2` | 35,891 | **P4–P7** (P4, P6 driven) | 60 s | `=== END ===` |
| 11 | `test-bv-09-smart-pin-writes.spin2` | 33,959 | **P8–P11** | 60 s | `=== END ===` |
| 12 | `test-bv-10-counters.spin2` | 27,399 | **P12, P13, P15, P32, P33** | 30 s | `=== END ===` |
| 13 | `test-bv-11-async-serial.spin2` | 28,423 | **P4, P5** | 30 s | `=== END ===` |
| 14 | `test-bv-12-adc-internal.spin2` | 32,787 | **P0–P15 and P32–P47** (the pin-spread arm; the other arms use P32–P39) | 30 s | `=== END ===` |
| 15 | `test-bv-13-pad-and-dac-no-wire.spin2` | 35,407 | **P40–P47** | 30 s | `=== END ===` |
| 16 | `test-bv-14-streamer-pins.spin2` | 34,691 | **P0–P7** (capture; P0 driven) | 30 s | `=== END ===` |
| 17 | `test-bv-02b-lut-end.spin2` | 12,959 | none | 10 s | `=== END ===` |

Pins are as each header's HOW TO RUN item 5 and its pin CON state them. Each program's compile-time DEBUG data is 3
bytes (one record; text is built in hub), against the 5.8 KB proven to load.

**Order.** Numeric, with BV-02-b last. Its engine may run on past LUT `$3FF` into hub execution, where garbage can
write hub RAM, start or stop cogs or take cog 0 with it; only its 10 s hang limit bounds that. The pilot measured
that a RAM load replaces a program hung in a clean loop, not one that ran wild, so BV-02-b goes last: a bad outcome
there costs only its own line. BV-01 and BV-07 ran in the pilot and run again here (lines 1 and 9) to confirm the pilot's
results inside the full run.

**Worst-case time.** The sum of the hang limits is **790 s (13 min 10 s)**: 12 programs at 30 s (360 s), BV-02 120 s,
BV-05 180 s, BV-08 and BV-09 60 s each, BV-02-b 10 s. Add the builds (seconds), the 1-3 s each RAM download is
included in each limit, and the device checks after any hang (each a few seconds). A program that ends at END ends
the run's wait at once (exit 0 on the terminal's end-marker detection, as in the pilot), so a run with no hang is far
shorter than the sum.

**What each program asks** (the plan's §2 table, `engineering/planning/FROM-CHIP-BENCH-CAMPAIGN-SPRINT-PLAN.md`,
and each program's own header, carry the register ids and the full arm lists)
- BV-01: GETBRK event-trap flags for CT1 and CT3 (VO-J-089). BV-02: cog core, interrupts, CT beyond 2^31, ptr wrap and
  more (VO-J-090 and the plan's hint rows). BV-02-b: what a cog executes after LUT `$3FF`. BV-03: cog start, locks, CORDIC
  in flight, and the CORDIC `GETQX` clock sweep (VO-J-097). BV-04a/b/c: the hub FIFO from cog code, hub execution, and
  the FIFO instructions barred in hub execution. BV-05: two cogs and one hub long (VO-J-063). BV-06: streamer
  events. BV-07: pulse output order (VO-J-091). BV-08: output-mode timing (VO-J-096, VO-J-093). BV-09: smart-pin
  writes. BV-10: counters. BV-11: async serial (VO-J-095). BV-12: internal ADC (VO-J-092). BV-13: pad and DAC readings
  with no wire. BV-14: streamer pin capture.

**Reading it.** `RIG FAIL` and `NO VERDICT` mean a control failed: the rig, not the chip, is in question.
`INCONCLUSIVE` means the runs disagreed or the condition never arose; the raw values are printed. `LOG TAIL LOST`
means the end-of-report line is missing, cut or miscounted: that program's report is not trusted and it is run
again. A `FAIL` or `STOP` line in `run-summary.md` is read there; either way, leave everything as it is.

**If the run stops** (`replug needed, stopped at line <n>`, or any STOP): the runner says what to do. Replug if told
to, then resume with `bash run-bench.sh manifest-group-a.txt -p <serial> --from <n>`; the manifest's program lines are numbered
24 (BV-01) to 40 (BV-02-b). A run that stops does not print the Group B wire list; it is below.

**The one command** (in a Terminal, inside the campaign's `bench/` folder; `<serial>` is this board's PropPlug):

```
bash run-bench.sh manifest-group-a.txt -p <serial>
```

**The run ends by printing the Group B wire list** (the `# wire:` lines of `manifest-group-b.txt`) and exits; it
does not run any Group B line. Group B is a separate run, started only after the wires are fitted, with its own
command.

**Hand-off.** Connect the board by USB only, no wires; run the command above from
`engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/`. The
folder is shared, so `bench/run-summary.md` and `bench/logs/` are read where they land; nothing is sent back.

---

## Group B wire list and BV-15

The full Group B sheet is `RUN-SHEET-GROUP-B.md`. In short:

- **Wire list:** one bare wire, **P0 to P2**, and nothing else on P0–P15. It comes from BV-15's header, and the runner prints it at the end of Group A as `# wire: P0 - P2`.
- **BV-15** (`test-bv-15-pad-analog-jumpered.spin2`):
  - .bin: 45,615 bytes (pnut-ts 1.55.13);
  - pins in use: P0–P3;
  - hang limit: 30 s.
- **Group B command:** `bash run-bench.sh manifest-group-b.txt -p <serial>`, the same plug (the end of Group A prints it with the serial filled in). Worst case is 30 s; the expected run is about 4 s plus the download.
