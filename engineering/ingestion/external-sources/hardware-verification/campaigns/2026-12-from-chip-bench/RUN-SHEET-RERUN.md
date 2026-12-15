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
