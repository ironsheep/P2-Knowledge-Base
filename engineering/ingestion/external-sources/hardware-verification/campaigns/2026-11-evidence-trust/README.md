# Campaign — 2026-11 evidence trust (VO-J-056 … VO-J-088)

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
P-K's own re-load ran later on 2026-11-12 (EF-214 … EF-218).

## Visit 2 — bare board, relative-pin routing; Visit 3 — jumpers P0→P2, P1→P3

Before any rig was built, the planned V2/V3 questions were screened against the need test (a user would set
out to do it, and getting it right is hard): 15 kept, 11 cut, Stephen accepting the cuts on 2026-11-12
(`engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/need-screen.md`). Designs and reviews are in
that folder; every program was reviewed by a fresh reader to READY, and built with `pnut-ts -d` 1.55.12.

| Program (`tests/`) | Questions | VO | Pins | Status |
|---|---|---|---|---|
| P-E DAC ADC enable | OUT-high ADC enable in %00010/%00011 against the %00001 erratum (EF-071); a second pin pair; read state and RQPIN accumulation | VO-J-080 | P2–P5 | RUN 2026-11-13; accepted EF-219 … EF-221, nothing held |
| P-F sync-serial first word | WYPIN gap, enable order and clock rate as the cause of a lost first word in %11100 continuous mode (EF-090) | VO-J-081 | P4–P6 | RUN 2026-11-13; accepted EF-222 … EF-224, nothing held |
| P-M smart-pin modes | %10101 Z < X after a late start; scope-mode Z and input mode; the level each ADC/USB/serial mode holds in reset; WXPIN phase in %00111 reset; sync serial with B = own pin; %00110 NCO frequency | VO-J-082 … VO-J-085 | P3–P6 | RUN 2026-11-13; accepted EF-229 … EF-235 (M3a, M3b, M5, M6, M9); **M4 out-mode arms held for re-run** (void: rig defect S571; the `%11011` "HELD" lines are false), with the M4R loading and DOC cells folded into that record; re-run in Visit 4, EF-241 … EF-243 |
| P-N streamer pin capture | input-filter capture lag (filt1–3, other taps); pin order in wrap groups %101..%111 | VO-J-086 | P0–P7, P32–P47 (reads others as inputs only) | RUN 2026-11-13; accepted EF-225 … EF-228; the model readings at taps 10, 14, 19, 22 have no verdict (pre-registered INCONSISTENT branch, a re-run needs a model with a tap-dependent phase); judged in Visit 4, EF-244 … EF-247 |
| P-G USB pair (Visit 2) | error bit [6] at EOP SE0; status bits [3]–[0] by duration; one vs two WRPIN; D[14] idle levels via routed pad monitors | VO-J-087, VO-J-088 | P0–P3 | RUN 2026-11-13; accepted EF-236 … EF-239 (with Visit 3); **bit time held for re-run** (rig defect: exact-equality repeat rule, five NO READING); read in Visit 4, EF-248 |
| P-G3 USB D[14] (Visit 3) | D[14] idle levels through the jumpers, continuity first | VO-J-088 | P0–P3, jumpers | RUN 2026-11-13; accepted EF-239, EF-240 (second observer; sniffer); **bit time held for re-run** with V2; read in Visit 4, EF-248 |

Run sheets: `RUN-SHEET-VISIT-2.md` (five loads, no jumpers) and `RUN-SHEET-VISIT-3.md` (one load, jumpers).
Visit 2 and Visit 3 ran on 2026-11-13. Their accepted results are EF-219 … EF-240; `RESULTS.md` lists them by program,
with the held items (P-M M4 out-mode arms; P-G bit time, V2 and V3), their causes and the fixes the re-runs need.

## Visit 4 — re-runs (three loads bare, one with jumpers P0→P2, P1→P3)

The held Visit-2/3 items, plus the long filter taps P-N left without a verdict (Stephen chose the re-run on
2026-11-13). Each program was edited in place: hardened against the defect that held it and widened to gather
everything the load cheaply can, every printed field with a pre-registered reading. Designs are the "§V4"
sections of `pm-design.md`, `pn-design.md` and `pg-design.md`; reviews `pm-review-v4-1.md`, `pn-review-v4-1.md`,
`pg-review-v4-1.md` (all READY). The Visit-2/3 results stay reproduced by their commits (65e67b23, 2f464885,
435ce3c1), not by the current files.

| Program (`tests/`) | Questions | VO | Pins | Status |
|---|---|---|---|---|
| P-M M4 out-mode | the level each ADC/USB/serial smart mode holds the pin at in reset, OUT and TT by cell, every cell's set-up checked in-run | VO-J-083 | P3–P6 | RUN 2026-11-13; accepted EF-241 … EF-243 (the M4R loading and DOC cells folded in), nothing held |
| P-N long taps | filter capture lag at taps 10/14/19/22, all filters, lengths and edges, against the pre-registered cross-tap model; taps 1–7 fix its constant in the same load | VO-J-086 | P0–P7, P32–P47 (reads others as inputs only) | RUN 2026-11-13; accepted EF-244 … EF-247; filt1 at its Table 30 setting and taps 23–31 not run |
| P-G USB (bare) | bit time with D[14] alone, every word; DP IN after the first J; SOP-first start | VO-J-087, VO-J-088 | P0–P3 | RUN 2026-11-13; accepted EF-248 … EF-250 (bit time, DP IN after DIRH, SOP-first start) |
| P-G3 USB (jumpers) | the same bit time through the jumpers (second observer) | VO-J-088 | P0–P3, jumpers | RUN 2026-11-13; accepted EF-248 (second observer), EF-251 (sniffer decode) |

Run sheet: `RUN-SHEET-VISIT-4.md` (four loads).
Visit 4 ran on 2026-11-13 (15:47–15:58). Its accepted results are EF-241 … EF-251; `RESULTS.md` lists them by program, with
the items not run and the unexplained observations. The held Visit-2/3 items are settled: the P-M M4-out arms (re-run after
the S571 fix), the P-G bit time, and the P-N readings at taps 10, 14, 19 and 22.

## Rig review: P-N pins moved for the re-run (2026-12-15) — pending independent review
EF-225, EF-226, EF-227 and EF-244 … EF-247 were taken with P32–P35 driven and CERT over P0–P7, P32–P47. The bench board breaks out
P0–P31 only, so those entries are void until re-run on cleared pins. `test-evidence-trust-pn-filter-lag-wrap-order.spin2` now uses:
- SRC/REF/FXP/NUL = P4/P5/P6/P7 (was P32–P35); the REF and FX relative selectors (-1, -2) are unchanged and still reach SRC;
- the 4-pin streamer word `CAP4`: `$E0C0_0000` → `$E088_0000` (base P4: D[19] = 1, group %000); `CAP4_X`, the CFG check `SRC <> 4` and the header's decoded words follow;
- inline PASM `DRVH #SRC` `$FD64_4059` → `$FD64_0859`, `DRVL #SRC` `$FD64_4058` → `$FD64_0858`, `WYPIN ycnt,#SRC` `$FC27_C420` → `$FC27_C404` (read back from the `.lst`);
- CERT and `PINCLEAR`: P0–P7 + P32–P47 (24 pins) → P4–P15 (12 pins); `PB_LO`/`PB_N` removed; the STOP mask is now bit 0 = P4; P0–P3 are never touched.
The claims (filter lag against the cross-tap model) name no pin group; the model, gates and readings are unchanged. The streamer reads P4–P7 at 4-pin base 4 instead of P32–P35: the lane map is checked by the run's own gates (CAR, NIB, CTLP).
No 32-pin wrap arm exists in this program (EF-228's capture belonged to the earlier N4 program), so none was removed; EF-228 is not re-run here.
End lines: a line counter was added to `lo()`; `main` now prints `--- end of report: N lines above ---`, waits 100 ms, then `=== END ===`.
Built `pnut-ts -d` 28,438 bytes, 2 DEBUG records, 8 bytes DEBUG data; text only. Run time about 150 s. See `2026-12-from-chip-bench/rig-review/RERUN-C.md`. Status: pending independent review.

## Rig review: P-J SETQ spans moved for the re-run of the void arms (2026-12-15) — pending independent review
EF-138's F02 arm read WRPIN (IN through INB), WYPIN, AKPIN (IN) and WXPIN (Z) on P32..P39, pins of unknown attachment on this bench (P0–P31 only, a bare P0–P2 wire); those 4 of 44 instructions are void. The other 40 and EF-139 … EF-144, EF-202, EF-203 stand from the earlier run and need no re-run. `test-evidence-trust-pj-setq-spans.spin2` now:
- **Moved:** the WRPIN/WXPIN/WYPIN/AKPIN window P32..P39 → P16..P23 (`PS_BASE` 32 → 16; its set-up DIR is DIRA bits 16..23, `PS_MASKA` `$00FF_0000`; IN is read from INA and shifted down by `PS_BASE`; `RQPIN` reads Z of P16..P23). The DIRx/OUTx/FLTx/DRVx span arm (base `#0`, set-up window P0..P7) → P8..P15 (`PA_BASE` 0 → 8, `PA_WIN` `$FF` → `$0000_FF00`; the worker's `AND` with it became `AND ##PA_WIN`). The BITx and RDLONG arms use no pin and are unchanged.
- **Encodings:** the span words are re-derived by `wcheck()` at run time (D field = 8 for DIRx..DRVx, with the FIELD form 8 + 3·64; S field = 16 for the four smart-pin spans, FIELD form 16 + 3·64); the compiler-assembled templates take `PA_BASE`/`PS_BASE` from CON. `SETQ #3` `$FD64_0628` and `SKIP #%10` `$FD64_0431` do not name a pin and are unchanged.
- **Disabled, not deleted ("NOT RUN: P32+ not available on this bench"):** the EF-202/EF-203 register block — the DIRB `$FF00` / OUTB `$5A00` drive, the `INB` read, and with them the whole eight-register comparison (`kreg`, `kregsay` kept, not called; the cog-write worker's lines kept as comments; a NOT RUN line is printed for x = 511, 512, 600). The count-limit arms (EF-140) stay: the cog-write count control now runs without driving a pin. The clean-up worker no longer writes WRPIN #0 on P32..P47; it covers P8..P23. The snapshot no longer reads DIRB, OUTB or INB (they print as 0) and the set-up/restore no longer write DIRB or OUTB.
- **Nothing drives P0–P3 or P32 and up.** `pins_ok()` now checks the windows against P8..P23, that they do not overlap, and that nothing is near P0..P7 or P24..P31.
- **End lines:** a line counter (`nLines`) counts every printed line; `main` prints `--- end of report: N lines above ---`, waits 100 ms, then `=== END ===`.
- Built `pnut-ts -d` 28,511 bytes (cog image checked from the listing: `f_cid` at long 322 < `F_SLOT` 464). Run time not measured. See `2026-12-from-chip-bench/rig-review/RERUN-C.md`. Status: pending independent review.
