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

## Re-run 3: six From-Chip programs and twelve older rigs, two commands (2026-12-15)

Both readers read every re-run 2 log. BV-15, BV-02, BV-09, BV-10 and BV-13 are accepted and not re-run. The six
programs below were void, inconclusive by design, or diagnostic, and each change was reviewed to READY in
`rig-review/<BV>.md`. The twelve older rigs are the ledger entries whose result was read on P32 or above, which this
board does not break out: their pins are moved to P4–P31 (P16–P31 cleared by the operator 2026-12-15), and the moves
were reviewed to READY in `rig-review/RERUN-C.md`. **No program touches P32 or above, and none drives P0–P3**: the
P0–P2 wire may stay fitted or come off.

**For the run.** USB serial, the same PropPlug `-p P6yh4spg`, no power-cycle; the runner builds each program with
`pnut-ts -d` (1.55.13) and records each `.bin` size; a different size means a different source or compiler.

**Command 1 — re-run 3, six From-Chip programs.**

| Program (`tests/`) | `.bin` bytes | Pins | Hang limit | Why |
|---|---|---|---|---|
| `test-bv-03-cogs-locks-cordic.spin2` | 31,851 | none | 30 s | arm A: five named cog pairs |
| `test-bv-04a-hub-fifo.spin2` | 31,871 | none (streamer pins off) | 30 s | arm R: k to 127; control streamer |
| `test-bv-05-multi-cog-hub.spin2` | 34,491 | none | 180 s | arm A2: variants outside the RDFAST erratum window |
| `test-bv-08-output-mode-timing.spin2` | 38,379 | P4–P7 | 60 s | diagnostic: the block read form |
| `test-bv-11-async-serial.spin2` | 31,139 | P4, P5 | 120 s | diagnostic: no hub write before WRFAST |
| `test-bv-12-adc-internal.spin2` | 37,839 | P4–P15 | 30 s | diagnostic: pin probe, fresh streamer, fresh targets |

```
bash run-bench.sh manifest-rerun-3.txt -p P6yh4spg
```

**Command 2 — re-run C, twelve older rigs.** Paths are relative to `bench/`; the rigs live in their own campaigns.

| Rig | `.bin` bytes | Pins | Hang limit | Entries |
|---|---|---|---|---|
| `test60`–`test63` (2026-06) | 9,815 / 9,812 / 9,824 / 9,828 | P4 | 20 s each | EF-011 |
| `iosp-titus-verification-batch1` (2026-06) | 10,382 | P4 | 30 s | EF-012–014 |
| `test50-eventtiming-rdpin-restart` (2026-06) | 9,830 | P4, P5 | 300 s | EF-015 |
| `test72-nco-phaselock` (`tests/`) | 10,083 | P4–P7 | 30 s | EF-019 |
| `test73-syncserial-gapless` (`tests/`) | 10,238 | P4, P5 | 30 s | EF-019 |
| `test-vo-j-005r-streamer-capture-ceiling-and-skew` (2026-10) | 22,982 | P16–P31 | 60 s | EF-095 |
| `test-f361-f564-subpin-cogstop` (2026-11-kb-findings) | 13,415 | P4–P6, P16–P31 | 60 s | EF-105 |
| `test-evidence-trust-pn-filter-lag-wrap-order` (2026-11) | 28,438 | P4–P15 | 240 s | EF-225–227, 244–247 |
| `test-evidence-trust-pj-setq-spans` (2026-11) | 28,623 | P8–P23 | 60 s | EF-138 |

```
bash run-bench.sh manifest-rerun-c.txt -p P6yh4spg
```

**Time.** Command 1 about 2–4 minutes (BV-05 about 45 s, BV-11 up to 120 s). Command 2 about 4–8 minutes (pn about
150 s; test50 about 1 s on its expected path, up to 300 s if it times out). A runner PASS means only that a program
reached its end line: several rigs also end on their abort paths. The verdict is read from the log.

## Re-run 4: four programs, one command, after a power-cycle (2026-12-15)

Both readers read every re-run 3 and re-run C log. Four gaps remain, each fixed and reviewed to READY:

- **BV-11 and BV-12.** Every engine read its parameter block with `SETQ` + `RDLONG reg, PTRA[index]`; under SETQ the
  index is ignored (Silicon Doc :3283; KB `setq_block_ops.yaml`), so every register took the long one place early.
  That wrote the capture to hub $00 (BV-11) or $04 (BV-12) and gave BV-12 pin 0 for every arm. BV-08 had the same
  defect and was cured in re-run 3. The P0-P2 wire never saw P0 and P2 driven to opposite levels (BV-12 round 8).
- **The P-N filter-lag rig.** EF-225 (N=3, 5 at taps 5..7), EF-226 (tap 0, four lengths; tap 3 for filt1..3) and
  EF-227 (as-found = Table 30) came from the 2026-11 Visit-2 version on P32-P35; those arms are restored on P4-P15.
- **vo-j-005r.** Gate O shifted the WYPIN against the smart pin's free-running 64-clock grid (SD:3991), which never
  changes edge parity; the shift now moves the sampler, and each try prints its first edge.

**Power-cycle the board first.** The P-N rig's as-found cells (EF-227) read the filter state the previous program
left; they are valid only as the first program after power-up. The rig prints that it cannot check this itself.

| Program | `.bin` bytes | Pins | Hang limit | Entries / why |
|---|---|---|---|---|
| `test-evidence-trust-pn-filter-lag-wrap-order` (2026-11) | 32,118 | P4–P15 | 300 s | EF-225, 226, 227; runs first |
| `test-vo-j-005r-streamer-capture-ceiling-and-skew` (2026-10) | 23,666 | P16–P31 | 60 s | EF-095 4-pin and skew |
| `test-bv-11-async-serial.spin2` (`tests/`) | 30,819 | P4, P5 | 120 s | block-read fix |
| `test-bv-12-adc-internal.spin2` (`tests/`) | 37,415 | P4–P15 | 30 s | block-read fix in five engines |

```
bash run-bench.sh manifest-rerun-4.txt -p P6yh4spg
```

**Time.** About 4–6 minutes (the P-N rig about 175 s). The P0–P2 wire may stay fitted.
