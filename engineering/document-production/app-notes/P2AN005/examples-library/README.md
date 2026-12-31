# P2AN005 — Example Library

The complete, runnable source for the worked recipes in **Application Note
P2AN005, "Cooperative Multitasking with Spin2 TASK Methods."** Each file is
extracted verbatim from the opus-master so the download and the document never
drift.

| File | Recipe | Demonstrates |
|---|---|---|
| `two-task-round-robin.spin2` | R1 (round-robin) | two independent blinkers from one cog via `TASKSPIN` + `TASKNEXT` |
| `cooperative-yield.spin2` | R2 (cooperative yield) | a long computation that stays responsive by yielding on a cadence |
| `halt-resume-flow.spin2` | R3 (halt / resume) | producer/consumer flow control + synchronized start (`TASKHALT`/`TASKCONT`/`TASKCHK`/`THISTASK`) |
| `task-dashboard.spin2` | R4 (task dashboard) | live `TASKCHK`/`TASKHLT` census + `TASKID` self-ID + clean `TASKSTOP` shutdown |

**Version gate.** Every file has `{Spin2_v47}` ahead of its code — the TASK
methods are a Spin2 v47 language feature and will not compile without it.

**Verification.** Every file compiles clean under `pnut-ts -d` (v1.55, `_clkfreq =
200_000_000`). Build R2, R3 and R4 with DEBUG enabled (`-d`) so the `debug()`
output appears. The note's Verify sections give the values to expect on your
board.

- **R1** blinks two onboard LEDs. Set `LED_A` and `LED_B` for your board: 56 and
  57 on the P2 Edge and P2 Eval, 38 and 39 on the 32 MB P2 Edge.
- **R2/R3/R4** are pure DEBUG — no external parts. R2's `YIELD_EVERY` and R3's
  `EXTRA_YIELDS` are the knobs to experiment with.

**Packaging.** At release these files are published as `P2AN005-src.zip`
beside the PDF in `deliverables/documents/DOCs/`, with a download link in the
publication roster (per the app-note production convention — see
`../../APP-NOTE-CREATION-GUIDE.md` §6).
