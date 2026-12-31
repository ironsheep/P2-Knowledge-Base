# P2AN002: changes from v1.0.5 to v1.0.6

Page numbers are the updated PDF's. The note grew from 16 pages to 17.

`.yaml` paths are under `deliverables/ai/P2/`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.0.6, December 2026; the pipeline line says "up to seven in flight at once" | New version; `architecture/cordic.yaml` |
| 2 | 2, 4, 10, 11, 12, 14, 15 | Abstract, How It Works, Recipe 6, Pitfalls | Results are held, not queued, so each is read before the next arrives. Recipe 6 now works in batches of seven; the released loop took 16 clocks a pass while results came every 8 | `architecture/cordic.yaml` |
| 3 | 2, 5, 6, 8, 9, 14, 15 | Throughout | Expected answers carry a tolerance: multiply, divide and square root are exact, the rest land within a count or two | `architecture/cordic.yaml` |
| 4 | 3, 4 | The Idea, How It Works | Four sentences shortened so that listings do not split across pages | Page layout |
| 5 | 4 | How It Works | GETQX sets QMT when no result is waiting *and none is in progress* | `architecture/cordic.yaml` |
| 6 | 5–11 | All programs | Constants named, methods and locals documented, single-letter names replaced, each value printed once | Our Spin2 authoring standard |
| 7 | 5 | Recipe 1 | Where zero is, which way angles grow, and how to get a compass bearing | `language/pasm2/qvector.yaml` |
| 8 | 6, 7 | Recipe 3 | The angle step uses the unsigned divide `+/`; the signed one made the step negative | Corrections register F-833 |
| 9 | 7 | Recipe 3 | The program now draws: ORIGIN is its own message, and each point is sent with SET and DOT | `language/spin2/debug-displays/plot.yaml` |
| 10 | 9 | Recipe 5 | Calls the Spin2 methods `QLOG` and `QEXP` in place of inline assembly | `language/spin2/methods/qlog.yaml`, `qexp.yaml` |
| 11 | 9 | Recipe 5 | `MULDIV64` is unsigned too, and its answer must fit in 32 bits | `language/spin2/methods/muldiv64.yaml` |
| 12 | 12 | Recipe 6 | New tip: the four-instruction pass that gives one result every eight clocks | `architecture/cordic.yaml` |
| 13 | 12, 14 | Recipe 6, Pitfalls | STALLI and ALLOWI hold interrupts off for the whole batch; REP cannot be nested | `architecture/cordic.yaml`, `language/pasm2/rep.yaml` |
| 14 | 13, 15 | The Ceiling, Resources | OBEX #2811 is a code snippet to read, not a complete working program | `community/obex/objects/2811.yaml` |
| 15 | 13, 16 | Going Further, Resources | FFT timings that came only from a forum post are removed; the FFT objects are described as published | Punch list PL-1; `community/obex/objects/5361.yaml` |
| 16 | 13 | Going Further | MUL and MULS offered for 16-bit operands; the claim that the compass driver chose a polynomial for speed is removed | `language/pasm2/mul.yaml`; `community/obex/objects/5278.yaml` |
| 17 | 14 | Pitfalls | New pitfall on very large coordinates | `architecture/cordic.yaml` |
| 18 | 16 | Revision History | Row for 1.0.6; the 1.0.4 row shortened so the dates stay on one line | New version; page layout |

## Programs

All six conform to the authoring standard and compile with `pnut-ts` 1.55.13. They match their printed listings. A
second reader traced each changed program by hand. **None was run on hardware in this update.**

Page 12 cites one measurement on P2 silicon. It was made on test programs for the bench ledger, not on this program.
