# Run sheet — evidence-trust bench, Visit 1B (bare board, re-run), November 2026

The second pass over Visit 1. Eight of the Visit-1 programs come back with their held or RIG FAIL arms
fixed, and one program is new (P-P). P-D is not re-run. **Bare board, nothing attached, no jumpers.**
Every program keeps to P0–P7 and P32–P47.

What came out of Visit 1, and why each program is back, is in `RESULTS.md` (the held table). The
accepted Visit-1 results are ledger entries EF-124 to EF-192 and do not depend on this run.

**For the run**
1. USB serial connected (DEBUG on P62/P63). Board on its 20 MHz crystal; each program sets 200 MHz at
   load and none changes the clock after that.
2. **Power-cycle once, at the start, then load P-K first.** As in Visit 1, P-K reads cogs as
   never-used since power-up. If P-K has to be re-run, power-cycle again first.
3. Then P-P, then loads 3–8 in any order, and **P-C last**.
4. Build each with `pnut-ts -d` (1.55.10) and load it to RAM with DEBUG on, one download per load. Check
   that the `DOWNLOAD TO RAM` line names the binary with the size in the table — the sizes changed
   from Visit 1.
5. **Save the whole console output** of each load into `tests/logs/`, as before.
6. If the end marker does not appear within the hang limit, power-cycle, save the log as it is, and go
   on to the next program. That is a hang, not a result.

| # | Program (`tests/`) | `.bin` bytes | Pins in use (keep clear) | Runs | Hang limit | Ends with |
|---|---|---|---|---|---|---|
| 1 | `test-evidence-trust-pk-cog-lifecycle.spin2` (see *P-K again* below) | 27,917 | **P0–P2, P32–P34** (driven) | about 5 s | 60 s | `=== END ===` |
| 2 | `test-evidence-trust-pp-event-premises.spin2` (new) | 19,322 | **P0, P1, P32** (driven) | under 2 s | 30 s | `=== END ===` |
| 3 | `test-evidence-trust-pa-instruction-flow.spin2` | 26,468 | none | under 1 s | 60 s | `=== END ===` |
| 4 | `test-evidence-trust-pb-e1-map.spin2` | 25,024 | none | under 1 s | 60 s | `=== END ===` |
| 5 | `test-evidence-trust-pi-sbranch-aug.spin2` | 84,996 | **P0** (driven) | about 2 s | 60 s | `=== END ===` |
| 6 | `test-evidence-trust-pj-setq-spans.spin2` | 28,137 | **P0–P7, P40–P47** (driven), **P32–P47** (smart-pin modes, no output) | about 2 s | 60 s | `=== END ===` |
| 7 | `test-evidence-trust-pl-interrupt-timing.spin2` | 62,120 | none | a few seconds | 60 s | `=== END ===` |
| 8 | `test-evidence-trust-po-bitexact-lut-cordic.spin2` | 60,875 | none | about 15 s (estimate) | 90 s | `=== END ===` |
| 9 | `test-evidence-trust-pc-e7-map.spin2` | 37,230 | none | about 35 s | 180 s | `DEBUG_END_SESSION` after a line starting `END: canaries and image` |

**What each program settles this time**
- **P-K:** the pending AUGS/AUGD state after COGINIT (the expected values are corrected); the Goertzel
  accumulators after COGINIT with `D[5]`=0 (a priming burst first); the PAT and XMT flags at cog
  start (new set-ups, each checked before use); the lock pool across COGSTOP (F22, now run before F21,
  with a lock census before, between and after); COGINIT-to-first-instruction clocks (F21).
- **P-P, event premises (new):** what sets the PAT flag after SETPAT (the condition holding, or the
  condition becoming true), and what sets the XMT flag (a lone XINIT, or a queued command taking over).
  Visit 1's set-ups for both flags never raised them, in three programs.
- **P-A:** whether a hub `JMP D`, `CALLA D` or `CALLB D` to a target at byte offset +1, +2 or +3 costs
  one clock more than at +0, at two hub slot phases.
- **P-B:** where the three extra longs of the lone-AUGD case land.
- **P-I:** JPAT, JNPAT, JXMT and JNXMT with `##Label`, now that their set-ups raise the flag.
- **P-J:** what `SETQ #511` + `WRLONG` from cog `$000` writes for cog registers `$1F8..$1FF` (the
  live PTRA, PTRB, DIRA, DIRB, OUTA, OUTB, INA, INB, or not).
- **P-L:** the COGATN-to-flag and COGATN-to-ISR latencies, with the sender's timing now printed.
- **P-O:** WAITXMT and POLLXMT flags without SETQ (arm W, new set-up); a word or long crossing a hub
  long, swept over the relative hub phase of the two cogs.
- **P-C:** the whole E7 map — Visit 1's run was gated by a flag the program never set.

**Expected in the logs, not faults**
- P-K: CT1–CT3 at the second pass may read NO READING (level flags), as before.
- P-O: the crossing-access sweep reads NO READING if no torn value is seen — the program cannot prove
  a one-clock tear would be caught, so a clean sweep is not recorded as an absence.
- P-P: some arms are characterisation only and print raw values without a verdict.

**P-K again (after the 1B run of 2026-11-12, 15:31).** That load stopped at
`RIG FAIL: an image is not laid out as the rig computes it; nothing runs`, before any arm ran. The
check compared the absolute hub address of the F21 images (which includes where the object sits in
hub RAM) against offsets taken from the listing, so it could not pass on the board. It now compares
offsets within the image. To run: **power-cycle, then load P-K alone**:
`test-evidence-trust-pk-cog-lifecycle.spin2`, **27,917 bytes**, pins P0–P2 and P32–P34, about 5 s,
ends with `=== END ===`. Nothing else needs to run again.

**Reading it.** As in Visit 1: `RIG FAIL`, `NO READING`, `NOT SEPARABLE` and `HUNG`/`RUN HUNG` mean
that arm is not a result; `OTHER` and `MIXED` are readings outside the expected ones, with their raw
values printed. Send every log as it is.
