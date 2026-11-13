# Campaign — 2026-11 evidence trust (VO-J-056 … VO-J-079)

**Purpose:** measure, on real silicon, the unknowns that code depends on and that the ingested sources
leave unsettled, so the served KB can state them as measured facts or drop them. Every question here
passed the source search first (`engineering/analysis/2026-11-10-bench-catalogue.md` §4). Rigs follow
`engineering/ingestion/AUTHORITATIVE-SOURCES.md` §1.5.2: a discriminator naming the alternatives, every
reading pre-registered and reachable, controls that can fail, `RIG FAIL` gating every verdict, raw
values printed. Results are recorded to the template in `../../README.md` (*Record template*) and
indexed in `../../EF-INDEX.md`.

**Rig rules for every program:** Rev C board on its 20 MHz crystal, no clock changes; free pins only
(P0–P7, P32–P47); a supervisor cog and a worker cog with a step limit; controls before measurements;
DEBUG output within the proven size; built with `pnut-ts -d`.

## Visit 1 — bare board

| Program (`tests/`) | Questions | VO | Pins | Status |
|---|---|---|---|---|
| P-A instruction flow and cog | COGATN `D[15:8]` and the self-strobe attention interrupt; COGINIT S → PTRB width (and SETQ → PTRA); first instruction after a taken branch (4 vs 5); CALLA/CALLB +1 clock | VO-J-071 … VO-J-074 | none | RUN 2026-11-12; held items re-run in 1B |
| P-B E1 map | AUGS/AUGD and the full ALTx set between SETQ and the transfer; the `##` form; `ptra--`/`++ptra`/`--ptra`/PTRB/WMLONG/SETQ2 forms | VO-J-075 | none | RUN 2026-11-12; held items re-run in 1B |
| P-I S-branch `##` | backward `##Label` on the 46 other S-branches, cog and hub | VO-J-057 | none | RUN 2026-11-12; held items re-run in 1B |
| P-J SETQ spans and block ops | SETQ separated by 0/1/2/4 instructions (and a cancelled one) for the span instructions; block count limits, first LUT address out of range, FIFO-slice delay, SETQ2 rates, 3–10-long timing, slice phase | VO-J-058, VO-J-066 | P0–P7, P32–P47 | RUN 2026-11-12; held items re-run in 1B |
| P-K cog lifecycle | state after COGINIT `D[5]`=1 / running / stopped / free; the 12 event flags at cog start; COGINIT-to-first-instruction clocks; COGSTOP/restart and the lock pool | VO-J-059, VO-J-060, VO-J-070, VO-J-056 | P0–P2, P32–P34 | RUN 2026-11-12; held items re-run in 1B |
| P-L interrupt and execution timing | interrupt branch and event-to-ISR latency, deferral, debug-interrupt entry, COGATN-to-flag latency, flag clear, what the branch saves; hub-exec clocks, REP hidden jump, hub→cog/LUT branch; nested REP, skip across REP, call forms under SKIPF/EXECF | VO-J-061, VO-J-064, VO-J-068 | none | RUN 2026-11-12; held items re-run in 1B |
| P-O bit-exact, LUT and CORDIC | RDLUT/WRLUT address bits and forms, SETLUTS; CORDIC queue depth, hub ops in the loop, QDIV >32-bit, read orders, empty read, QVECTOR angle unit; XORO32 and `??` width, SEUSSF/SEUSSR, RGBSQZ `D[31]`, ALTI `Dest[18]`, a second AUGS/AUGD, RETIn in a debug ISR; WAITXMT flags without SETQ; a word or long crossing a hub long | VO-J-062, VO-J-063, VO-J-065, VO-J-067, VO-J-069 | none | RUN 2026-11-12; held items re-run in 1B |
| P-D streamer and Goertzel | EF-057 debugger perturbation (two `DEBUG_COGS` builds and a BRK control); GETXACC across every non-Goertzel class; SINC2 idle/clear, held term and zero-burst flush | VO-J-077 … VO-J-079 | P3 | RUN 2026-11-12; complete |
| P-C E7 map (run last) | write window k = 0..8; block-read distances 4–16 incl. odd; second start phase; followers WRFAST, LOCK*, COGINIT, COGSTOP, SETQ2; a fresh cog per trial | VO-J-076 | none | RUN 2026-11-12; held items re-run in 1B |

The Visit 1 run sheet is `RUN-SHEET-VISIT-1.md`: the file for each program, the load order (P-K first after
a power-cycle, P-C last), pins, run times and end markers. Every program compiled with `pnut-ts -d` and
was reviewed by a fresh reader before the sheet was written. P-D is two builds (`-a`, `-b`) that differ
only in `DEBUG_COGS`. RETIn inside a debug ISR (VO-J-062) is not measured: DEBUG locks the debug ISR, and on 2026-11-12
the question was struck as one only misuse reaches (F-693).
Visit 1 ran on 2026-11-12. Its accepted results are EF-124 … EF-192; `RESULTS.md` lists them by
program, with the held, RIG FAIL and no-reading items and their causes. Those items are fixed and
re-run as Visit 1B (`RUN-SHEET-VISIT-1B.md`), with one new program, P-P (`tests/test-evidence-trust-pp-event-premises.spin2`):
what sets the PAT and XMT event flags, which Visit 1's set-ups never raised in three programs.
Visits 2 and 3 (relative-pin routing; jumpers P0→P2, P1→P3) are added to this README by their own
programs.
