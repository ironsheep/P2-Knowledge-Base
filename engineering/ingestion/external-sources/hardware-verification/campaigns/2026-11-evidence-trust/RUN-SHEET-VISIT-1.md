# Run sheet — evidence-trust bench, Visit 1 (bare board), November 2026

Nine programs, ten loads (P-D has two builds). **Bare board, nothing attached, no jumpers.** Every
program keeps to P0–P7 and P32–P47; most drive no pin at all.

**For the run**
1. USB serial connected (DEBUG on P62/P63). Board on its 20 MHz crystal; each program sets 200 MHz at
   load and none changes the clock after that.
2. **Power-cycle once, at the start, then load P-K first.** P-K reads cogs 5 and 7 as never-used since
   power-up; any program loaded before it can start them (P-A starts cogs 1–7), and P-K cannot tell. No
   other program needs a power-cycle. If P-K has to be re-run, power-cycle again first.
3. Then load in the order below. **P-C goes last**: it is the only one that can lose a cog on purpose.
4. Build each with `pnut-ts -d` (1.55.10) and load it to RAM with DEBUG on, one download per load. Check
   that the `DOWNLOAD TO RAM` line names the binary with the size in the table.
5. **Save the whole console output** of each load into `tests/logs/` (create the folder if it is not
   there). The terminal's own file name is fine; keep the two P-D builds' logs separate.
6. If the end marker does not appear within the hang limit, power-cycle, save the log as it is, and go
   on to the next program. That is a hang, not a result. (After a hang, the next program needs no
   power-cycle unless it is P-K.)

| # | Program (`tests/`) | `.bin` bytes | Pins in use (keep clear) | Runs | Hang limit | Ends with |
|---|---|---|---|---|---|---|
| 1 | `test-evidence-trust-pk-cog-lifecycle.spin2` | 26,638 | **P0–P2, P32–P34** (driven) | about 5 s | 60 s | `=== END ===` |
| 2 | `test-evidence-trust-pd-goertzel-a.spin2` | 20,121 | **P3** (driven) | under 1 s | 30 s | `=== END ===` |
| 3 | `test-evidence-trust-pd-goertzel-b.spin2` | 20,121 | **P3** (driven) | under 1 s | 30 s | `=== END ===` |
| 4 | `test-evidence-trust-pa-instruction-flow.spin2` | 23,423 | none | not measured | 60 s | `=== END ===` |
| 5 | `test-evidence-trust-pb-e1-map.spin2` | 24,109 | none | not measured | 60 s | `=== END ===` |
| 6 | `test-evidence-trust-pi-sbranch-aug.spin2` | 84,425 | none | not measured | 60 s | `=== END ===` |
| 7 | `test-evidence-trust-pj-setq-spans.spin2` | 26,897 | **P0–P7** (driven), **P32–P47** (smart-pin modes, no output) | not measured | 60 s | `=== END ===` |
| 8 | `test-evidence-trust-pl-interrupt-timing.spin2` | 60,526 | none | a few seconds | 60 s | `=== END ===` |
| 9 | `test-evidence-trust-po-bitexact-lut-cordic.spin2` | 58,800 | none | about 5 s (estimate) | 60 s | `=== END ===` |
| 10 | `test-evidence-trust-pc-e7-map.spin2` | 37,222 | none | 10–30 s (estimate), a few hundred KB of output | 180 s | a line starting `END: canaries and image` |

Loads 4–9 may go in any order among themselves; P-J early among them confirms the free pins are clear.

**What each program asks**
- **P-K, cog lifecycle:** what a cog holds after COGINIT with `D[5]`=1, while running, stopped and free (C, Z, Q, stack, pending ALT/AUG, skip, REP, PA/PB, DIRB/OUTB, CT2/CT3, ALLOWI, INT defaults, accumulators); the 12 event flags at cog start; COGINIT-to-first-instruction clocks; COGSTOP/restart and the lock pool.
- **P-D a and b, streamer and Goertzel:** does the debugger perturb a Goertzel read, or is EF-057 residue (the debugger sits in cog 2 in build a, cog 1 in build b; a BRK is the control that it can); does GETXACC clear in each non-Goertzel streamer class; SINC2 idle, clear, held term and zero-burst flush.
- **P-A, instruction flow and cog:** COGATN `D[15:8]` and the self-strobe attention interrupt; COGINIT S → PTRB width (and SETQ → PTRA); the first instruction after a taken branch (4 vs 5 clocks); CALLA/CALLB +1 clock.
- **P-B, E1 map:** which of AUGS/AUGD, the ALTx set and the `##` form between SETQ and the transfer break it; the `ptra--`/`++ptra`/`--ptra`/PTRB/WMLONG/SETQ2 forms.
- **P-I, S-branch `##`:** where a backward `##Label` lands on the 46 other S-branches, cog and hub.
- **P-J, SETQ spans and block ops:** SETQ separated by 0/1/2/4 instructions (and a cancelled one) from the span instructions; block count limits, first LUT address out of range, FIFO-slice delay, SETQ2 rates, 3–10-long timing, slice phase.
- **P-L, interrupt and execution timing:** interrupt branch and event-to-ISR latency, deferral and hold-off, COGATN-to-flag latency, what the interrupt branch saves; hub-exec clocks, REP hidden-jump cost, hub→cog/LUT branch; nested REP, SKIP across REP, call forms under SKIPF/EXECF.
- **P-O, bit-exact, LUT and CORDIC:** RDLUT/WRLUT address bits and forms, SETLUTS timing, block sizes; CORDIC read orders, hold depth, hub ops in the loop, QDIV over 32 bits, empty reads, QVECTOR angle unit; XORO32 and `??`, SEUSSF/SEUSSR, RGBSQZ `D[31]`, ALTI `Dest[18]`, a second AUGS/AUGD; WAITXMT without SETQ; a word/long crossing a hub long. RETIn inside a debug ISR prints NOT MEASURED: DEBUG locks the debug ISR.
- **P-C, E7 map:** EF-084's map reproduced first, then the no-wait RDFAST release window at single-read gaps 4–16, a second start phase (3 clocks later), the write window k = 0..8, block reads at 2, 4–16 clocks, and the followers WRFAST, LOCK*, COGINIT, COGSTOP and SETQ2.

**Expected in the logs, not faults**
- P-D: the debug cog prints `CogN INIT` at each of its trials and `CogN  BRK` in its two BRK trials.
- P-K: CT1–CT3 at the second pass may read NO READING (the flags are level flags).
- P-I: JXMT/JNXMT may read HUNG in both executions (a known stall after a perpetual command), which prints RIG FAIL for those cases only.
- P-B: some ALTx cases may read NOT AS RDLONG; that is a reading.

**If a log stops or turns to noise** in P-D, a debug cog was stopped inside its ISR and left P62/P63 reprogrammed: power-cycle, reload that build, save both logs.

**Reading it.** Each question has controls that must come out both ways. These labels mean that arm is not a result: `RIG FAIL` (a control or a premise missed), `NO READING` (no reading the program expects, or a step hung), `NOT SEPARABLE` (the two alternatives give the same value here) and `HUNG`/`RUN HUNG` (a worker did not finish in its limit). `OTHER` and `MIXED` are readings outside the expected ones, and their raw values are printed. Either way, send the log as it is.
