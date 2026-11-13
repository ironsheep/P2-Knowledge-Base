# Run sheet — evidence-trust bench, Visit 3 (two jumpers), November 2026

One program, one load. **Two jumpers: P0→P2 and P1→P3. Nothing else attached.** The program keeps to P0–P3:
P0 and P1 drive, P2 and P3 only read.

It asks one question, which passed the need screen
(`engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/need-screen.md`): what USB smart-pin mode's
WXPIN D[14] does to the line's idle levels when the baud is fixed (full-speed vs low-speed idle, SD 4581-4587).
Visit 2's P-G program reads the same levels a second way, without wiring; the two are compared in the analysis.
The SE1 arms planned for this visit were cut by the screen.

**For the run**
1. Fit the two jumpers: **P0 to P2, P1 to P3**. Check nothing else is attached to P0–P7.
2. USB serial connected (DEBUG on P62/P63). Board on its 20 MHz crystal; the program sets 200 MHz at load and
   does not change the clock after that.
3. No power-cycle is needed. Load it after the Visit-2 programs or on its own.
4. Build with `pnut-ts -d` (**1.55.12**) and load it to RAM with DEBUG on. Check that the `DOWNLOAD TO RAM`
   line names the binary with the size in the table.
5. **Save the whole console output** into `tests/logs/`, as before.
6. If `=== END ===` does not appear within the hang limit, power-cycle, save the log as it is. That is a hang,
   not a result.
7. **Remove the jumpers afterwards.** Visit 2's programs must not run with them fitted.

| # | Program (`tests/`) | `.bin` bytes | Pins in use | Runs | Hang limit | Ends with |
|---|---|---|---|---|---|---|
| 1 | `test-evidence-trust-pg3-usb-d14.spin2` | 22,746 | **P0–P3** (P0/P1 driven, P2/P3 read; jumpers P0→P2, P1→P3) | under 5 s | 60 s | `=== END ===` |

**The first thing it does** is check the jumpers: P2 must follow P0 and P3 must follow P1 in all 8 test
patterns. If either jumper is missing or loose, the log says `RIG FAIL` and nothing else runs. Refit the jumper
and load again; no power-cycle needed.

**Reading it.** `RIG FAIL`, `NO READING`, `NOT SEPARABLE` and `HUNG` mean that arm is not a result. `OTHER` is
a reading outside the expected ones, with its raw values printed. Either way, send the log as it is.
