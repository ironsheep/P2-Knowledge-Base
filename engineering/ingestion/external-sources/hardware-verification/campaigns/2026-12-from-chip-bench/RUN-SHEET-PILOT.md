# Run sheet — from-Chip bench campaign, pilot (bare board), December 2026

Three programs, one command. **Bare board, nothing attached, no wires.** Only BV-07 touches pins (P4 and P5,
both free: nothing is attached to P0–P15). The pilot proves the unattended runner on the real board and terminal
before the full groups run (plan §4, `engineering/planning/FROM-CHIP-BENCH-CAMPAIGN-SPRINT-PLAN.md`).

Every program was read by a fresh reviewer to READY before this sheet was written (`rig-review/BV-00.md`,
`BV-01.md`, `BV-07.md`). Each source states its own purpose, register ids, controls and possible outcomes in its
header.

**For the run**
1. USB serial connected (DEBUG on P62/P63). Board on its 20 MHz crystal; each program sets 200 MHz at load.
2. On the Mac: `pnut-term-ts` and `pnut-ts` on `PATH`. The runner builds each program from `tests/` with
   `pnut-ts -d` before it loads anything, and records the compiler version and each `.bin` size in
   `run-summary.md`. No `.bin` is kept in the repository.
3. **No power-cycle is needed** before the run. BV-00 hangs on purpose; the runner times it out and loads
   BV-01 straight after it. Whether that load works is one of the things the pilot measures.

| # | Program (`tests/`) | `.bin` bytes (pnut-ts 1.55.12) | Pins in use (keep clear) | Runs | Hang limit | Ends with |
|---|---|---|---|---|---|---|
| 1 | `test-bv-00-control-hang.spin2` | 9,539 | none | never ends (by design) | 30 s | **no** `=== END ===` (expect no-END) |
| 2 | `test-bv-01-getbrk-ct.spin2` | 13,335 | none | under 1 s | 30 s | `--- end of report: N lines above ---`, then `=== END ===` |
| 3 | `test-bv-07-pulse-order.spin2` | 16,819 | **P4, P5** (P4 driven) | under 1 s | 30 s | `--- end of report: N lines above ---`, then `=== END ===` |

Each program's compile-time DEBUG data is 3 bytes (one record; text is built in hub), against the 5.8 KB proven to
load.

**What each program asks**
- **BV-00, runner control:** does the runner record a hang as a hang (exit 124, no END, two header lines in the
  log), and does the next load replace a running program?
- **BV-01, GETBRK CT flags (VO-J-089):** which GETBRK event-trap bit is CT-passed-CT1 and which is CT-passed-CT3?
  The Silicon Doc's GETBRK table and its event list disagree (E-096).
- **BV-07, pulse output order (VO-J-091):** in pulse/cycle output with X = `$0002_0003`, is each 3-clock base
  period 1-0-0 or 0-0-1? The Silicon Doc's rule and its example disagree (E-097).

**Reading it.** `RIG FAIL` and `NO VERDICT` mean a control failed: the rig, not the chip, is in question.
`INCONCLUSIVE` means the runs disagreed; the raw values are printed. A `FAIL` line in `run-summary.md` for BV-00
means the runner cannot yet be trusted with a full group. Either way, leave everything as it is.

**The one command** (in a Terminal, inside the campaign's `bench/` folder):

```
bash run-bench.sh manifest-pilot.txt
```

**Hand-off.** Connect the board by USB only, no wires; run the command above from
`engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/`. The
folder is shared, so `bench/run-summary.md` and `bench/logs/` are read where they land; nothing is sent back.
