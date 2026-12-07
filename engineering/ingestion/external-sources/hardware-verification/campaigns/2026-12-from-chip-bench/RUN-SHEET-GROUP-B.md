# Run sheet — from-Chip bench campaign, Group B (one bare wire), December 2026

Group B is one program, BV-15, run once with one bare wire fitted. Run it after Group A (`RUN-SHEET-GROUP-A.md`)
has finished and printed the wire list. A fresh reviewer read the program to READY at round 7
(`rig-review/BV-15.md`). Its header states the program's purpose, register ids (VO-J-169 to VO-J-174), controls and
possible outcomes.

**The wire.** Fit **one bare wire from P0 to P2**. Use no resistor or other part, and put nothing else on P0–P15.
P1 and P3 have no wire.

```
# wire: P0 - P2
```

This is the only `# wire:` line in `bench/manifest-group-b.txt`, and it is identical to BV-15's WIRE LIST block.
Leave the wire fitted until the results have been read.

**For the run**
1. USB serial connected (DEBUG on P62/P63). The board runs on its 20 MHz crystal, and the program sets 200 MHz at
   load.
2. The runner builds BV-15 from `tests/` with `pnut-ts -d` before loading it. It records the compiler version and
   the `.bin` size in `run-summary.md`. Built here with pnut-ts 1.55.13, the `.bin` is **45,615 bytes**.
3. No power-cycle is needed after Group A.
4. The end marker is `=== END ===`, preceded by `--- end of report: N lines above ---`.
5. **The same PropPlug as Group A**, named by its full serial number with `-p <serial>`. The runner checks the plug
   listing before the build and before the load, as in Group A (`RUN-SHEET-GROUP-A.md`, For the run, item 6).

| Program (`tests/`) | `.bin` bytes (pnut-ts 1.55.13) | Pins in use | Wire | Hang limit | Ends with |
|---|---|---|---|---|---|
| `test-bv-15-pad-analog-jumpered.spin2` | 45,615 | **P0–P3** | P0 - P2 | 30 s | `=== END ===` |

**Time.** The run takes about 4 s plus the download. That figure is an estimate, from about 209 report lines. The
worst case is the 30 s hang limit.

**What it asks.** BV-15 runs a wire check before any arm (the suite gate), then six arms, each only while the wire
reads FOUND:
- **SN:** ADC offset nulls against gain.
- **DR/DF:** DAC source resistance and full scale.
- **DO:** what a DAC pin's own ADC samples.
- **AR:** the load an ADC input adds.
- **TH:** the Pin-input thresholds and the pin-to-pin comparator.
- **ST:** how an ADC at 10x and 100x returns from overdrive.

Every value is one of these:
- a fraction of the pin group's own GIO .. VIO span;
- a DAC code;
- ohms against a nominal on-chip drive;
- clocks.

No absolute volts or ohms are reported, because there is no calibrated reference on the bench.

**Reading it.**
- **Wire gate:** the wire is checked before any arm, then at the start and end of every arm. No arm runs after a
  check that does not read `FOUND`. The report then prints `WIRE GATE: FAILED`, naming the check that failed and
  the arms that did not run. The runner stops with `STOP: wire gate not passed` and prints the command to resume.
  `NOT FOUND` means the wire is missing or open. Refit the wire and run the manifest again. A complete run prints
  `WIRE GATE: PASSED`.
- **`NO VERDICT`:** a leg or control failed, so the rig, not the chip, is in question.
- **`INCONCLUSIVE`:** the runs disagreed, a value was below the resolution its class needs, or the wire was not found.
- **`LOG TAIL LOST`:** do not trust the report. Run the program again.

**The one command**, in a Terminal inside the campaign's `bench/` folder, after the wire is fitted (`<serial>` is
the PropPlug Group A ran on; the end of Group A prints this command with it filled in):

```
bash run-bench.sh manifest-group-b.txt -p <serial>
```

**Hand-off.** Run it from
`engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/`. The results
land in `bench/run-summary.md` and `bench/logs/`, which are shared, so nothing needs sending back.
