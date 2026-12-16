# Run sheet — from-Chip bench campaign, re-runs, December 2026

## Re-run B: BV-15 with the wire still fitted

One program, BV-15, run again with the **same bare wire from P0 to P2** that Group B ran with. Keep it fitted;
put nothing else on P0–P15. P1 and P3 have no wire.

```
# wire: P0 - P2
```

**Why it runs again.** In the Group B run, arm TH's threshold readings (PS, PD and PC) gave no verdict, because the
check that proves the threshold finder works read 0 at every step (`bench/logs/headless_261215-160516.log`, lines
141–142 and 153–154). That check now uses P1, which has no wire. The old check is still printed, with three new
rows, to show why it read 0. Every other arm runs again unchanged. Two readers analysed the program
(`analysis/BV-15.md`) and a fresh reviewer read the fix to READY (`rig-review/BV-15.md`, round 8).

**For the run**
1. USB serial connected (DEBUG on P62/P63). The board runs on its 20 MHz crystal, and the program sets 200 MHz at
   load.
2. The runner builds BV-15 from `tests/` with `pnut-ts -d` before loading it. It records the compiler version and
   the `.bin` size in `run-summary.md`. Built here with pnut-ts 1.55.13, the `.bin` is **48,103 bytes**. A different
   size means a different source or compiler.
3. No power-cycle is needed.
4. The end marker is `=== END ===`, preceded by `--- end of report: N lines above ---`.
5. **The same PropPlug as Groups A and B**, named by its full serial number: `-p P6yh4spg`. The runner checks the
   plug listing before the build and before the load.

| Program (`tests/`) | `.bin` bytes (pnut-ts 1.55.13) | Pins in use | Wire | Hang limit | Ends with |
|---|---|---|---|---|---|
| `test-bv-15-pad-analog-jumpered.spin2` | 48,103 | **P0–P3** | P0 - P2 | 30 s | `=== END ===` |

**Time.** About 4 s plus the download; the worst case is the 30 s hang limit.

**Reading it.** The same as Group B (`RUN-SHEET-GROUP-B.md`, *Reading it*). A complete run prints
`WIRE GATE: PASSED`.

**The one command**, in a Terminal inside the campaign's `bench/` folder, with the wire still fitted:

```
bash run-bench.sh manifest-rerun-b.txt -p P6yh4spg
```

**Afterwards.** Leave the wire fitted until the results have been read. The results land in `bench/run-summary.md`
and `bench/logs/`, so nothing needs sending back.

*Ran 2026-12-15 16:38 (`bench/logs/headless_261215-163856.log`); analysed in `analysis/BV-15-rerun.md`.*

## Re-run 2: eleven fixed programs, two commands (2026-12-15)

Every result from Group A, Group B and re-run B was read by two independent readers. The arms they voided, and
the defects they found, are fixed in these eleven programs, and each fix was reviewed to READY in
`rig-review/<BV>.md`. **Pins: the board breaks out P0–P31 only.** No program touches P32 or above; BV-12 and BV-13
moved there from P32–P47, and BV-10's arm R from P32/P33. Keep the **P0–P2 wire fitted** for both commands:
B2 needs it, and none of the A programs touches P0–P3.

**For the run.** The same as re-run B above: USB serial, the same PropPlug `-p P6yh4spg`, no power-cycle, the
runner builds each program from `tests/` with `pnut-ts -d` (1.55.13) and records each `.bin` size; a different size
means a different source or compiler.

**Command 1 — re-run B2, BV-15 (wired).** It must print `WIRE GATE: PASSED`.

| Program (`tests/`) | `.bin` bytes | Pins | Hang limit | Why |
|---|---|---|---|---|
| `test-bv-15-pad-analog-jumpered.spin2` | 55,603 | P0–P3 | 30 s | SN null to the calibrated midpoint; new arm OB (VO-J-176) |

```
bash run-bench.sh manifest-rerun-b.txt -p P6yh4spg
```

**Command 2 — re-run A, ten programs (no wire list).**

| Program (`tests/`) | `.bin` bytes | Pins | Hang limit | Why |
|---|---|---|---|---|
| `test-bv-02-cog-core.spin2` | 30,951 | none | 120 s | arm G: flag lag measured |
| `test-bv-03-cogs-locks-cordic.spin2` | 29,619 | none | 30 s | arm A: cog ids, roles swapped |
| `test-bv-04a-hub-fifo.spin2` | 28,695 | none (streamer pins off) | 30 s | arm R: FIFO kept busy |
| `test-bv-05-multi-cog-hub.spin2` | 30,439 | none | 180 s | arm A2 RF: more printed |
| `test-bv-08-output-mode-timing.spin2` | 37,835 | P4–P7 | 60 s | diagnostic: engines never reported |
| `test-bv-09-smart-pin-writes.spin2` | 35,303 | P8–P11 | 60 s | arms B and E |
| `test-bv-10-counters.spin2` | 28,443 | P8, P9, P12, P13, P15 | 30 s | arms C1/C2 sweep; arm R pins |
| `test-bv-11-async-serial.spin2` | 30,639 | P4, P5 | 120 s | diagnostic: hung silently |
| `test-bv-12-adc-internal.spin2` | 34,595 | P4–P15 | 30 s | every engine failed; flush added; pins |
| `test-bv-13-pad-and-dac-no-wire.spin2` | 35,439 | P4–P11, P15 read | 30 s | arms TS/TD finder; pins |

```
bash run-bench.sh manifest-rerun-a.txt -p P6yh4spg
```

**Time.** Command 1 about 6 s. Command 2 about 2–5 minutes: BV-02 about 45 s, BV-05 up to 75 s, BV-11 30–90 s
(it prints progress lines with elapsed ms, and its own 90 s budget ends it with a printed RIG FAIL before the 120 s
limit). A program that stops early is a reading, not a reason to re-run: BV-08 and BV-11 are built to print where
they stop.

**Afterwards.** Results land in `bench/run-summary.md` and `bench/logs/`. The wire can come off once both readers
have read B2.
