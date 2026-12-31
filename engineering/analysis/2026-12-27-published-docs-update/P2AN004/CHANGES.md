# P2AN004: changes from v1.0.4 to v1.0.5

Page numbers are the updated PDF's. The note grew from 16 pages to 18.

`.yaml` paths are under `deliverables/ai/P2/`; `companion` is `application-notes/p2an004-frequency-rotation-rc-timing-measurement.yaml`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.0.5, December 2026 | New version |
| 2 | 3, 10, 14 | How It Works, Recipe R3 | Four counts per full A/B cycle, no longer "per detent"; counts per detent come from the encoder's data sheet | `architecture/smart-pins/smart-pin-01011-quadrature-encoder.yaml` |
| 3 | 5 | Recipe R1 | The pin's OUT bit drives the charge, and `P_OE` keeps it connected. The released text gave that job to the smart pin | `architecture/smart_pins.yaml` |
| 4 | 5–9, 11–13 | All programs | Constants named, methods and locals documented, single-letter names replaced | Our Spin2 authoring standard |
| 5 | 5, 6, 7 | Recipe R1 | **The program no longer hangs with an open sensor.** After one second it prints that no reading came | Companion |
| 6 | 6 | Recipe R1 | The pin floats at `pinf`, and timing starts at `pinl`, one method call later | `language/spin2/methods/pinfloat.yaml` |
| 7 | 8, 9, 10 | Recipe R2 | **The program no longer hangs with no signal.** After two seconds it prints a message | Companion |
| 8 | 9 | Recipe R2 | **Both counters start together, afresh for each reading.** The released program started them separately, so periods and ticks could come from different windows | Companion; `architecture/smart-pins/smart-pin-10101-count-ticks-in-x-clocks.yaml` |
| 9 | 8 | Recipe R2 | Two decimal places: 4.05 no longer prints as 4.5 | Companion |
| 10 | 10 | Recipe R2 | Power the sensor from 3.3 V; a 5 V sensor's output is too high for a P2 pin | Companion |
| 11 | 10 | Recipe R2 | Dark frequency given as the datasheet has it; whole hertz only, so below 1 Hz reads as no signal; what a longer window does | Companion; found by the second reader |
| 12 | 10 | Figure 3 | Redrawn label and caption: one full cycle, not one detent, is four edges | Same as 2 |
| 13 | 11, 13, 14 | Recipe R3 | **The self-test turns the way it says.** A now rises first for forward, so it reads 5, then 3. The released program would have read 0, then 2 | `smart-pin-01011-quadrature-encoder.yaml`; traced, not run |
| 14 | 11, 14, 15 | Recipe R3 | Pins 24 to 29 instead of 32 to 34 and 40, 41. On the 32 MB Edge, pins 40 and 41 belong to the RAM | `hardware/edge-32mb-module.yaml` |
| 15 | 11 | Recipe R3 | The live knob starts at the preset after the self-test, and the program lets go of the self-test pins | Found by the second reader |
| 16 | 12, 13 | Recipe R3 | A pull-up for the button, so an open button reads as not pressed | `language/spin2/methods/pinread.yaml` |
| 17 | 14 | Recipe R3 | FILT1 rejects about 480 ns at 200 MHz, not 600 ns, which is far too short for contact bounce. How to set about 2 ms, and the pull-ups an encoder needs | `architecture/smart_pins.yaml` |
| 18 | 14, 16 | Recipe R3, Pitfalls | Fault-finding rewritten around the clamp: reversed wiring reads 0, then 2, never −5 | Follows from 13 |
| 19 | 15 | Going Further | A background routine must fit registers `$000` to `$11F`. The released text gave `$1B0`, which the interpreter occupies | `language/spin2/methods/regexec.yaml` |
| 20 | 10, 15 | Verify sections | No longer promise a later hardware pass or name our internal ledger | The reader cannot act on them |
| 21 | 16 | Pitfalls | The clock range the datasheet gives; the unsourced "a few ppm" is gone | Companion; punch list PL-12 |
| 22 | 17 | References, Revision History | WXPIN and WYPIN listed; the history in short form, with a row for 1.0.5 | House form |
| 23 | 15 | Pitfalls & Notes | The `P_LOW_FLOAT` pitfall is gone from this section; Recipe R1 gives it twice, on pages 6 and 7 | Your review, 2026-12-28 |

## Programs

All three conform to the authoring standard and compile with `pnut-ts` 1.55.13 (`-d`). They match their printed
listings. A second reader traced each program by hand; changes 3, 8, 11, 15 and 17 include what that found.
**None was run on hardware in this update.**

## In outbound

`P2AN004.md`, `request.json`, the cover image, and `p2kb-appnote-diagrams.sty` for the changed figure. All the app
notes share that file; only P2AN004 uses this figure.
