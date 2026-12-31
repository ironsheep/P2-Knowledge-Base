# P2AN003: changes from v1.0.3 to v1.0.4

Page numbers are the updated PDF's. The note grew from 20 pages to 21.

`.yaml` paths are under `deliverables/ai/P2/`; `dither files` are `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml`
and `smart-pin-00011-dac-16bit-pwm-dither.yaml`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.0.4, December 2026; the dithering line no longer promises "clean 16-bit resolution" | New version; dither files |
| 2 | 2 | Abstract, The Idea | "16-bit audio-quality" is now "16-bit"; the pin accepts 16-bit values and dithers to the levels in between | No measured figure supports "audio-quality" |
| 3 | 3, 11, 20 | How It Works, Recipe 3, Conclusion | The two dither modes compared by what the P2 documentation says: better dynamic range against a fixed tone | Dither files |
| 4 | 4, 7, 9, 13, 16, 19 | Throughout | The largest valid DAC value is `$FF00`; larger ones are clipped. Every recipe now stays below it | Dither files |
| 5 | 5, 17 | Choosing a Technique, Going Further | The streamer's DAC channels are 8 bits wide, so that path has no 16-bit dithering | `architecture/streamer/dac-routing.yaml` |
| 6 | 6–15, 17, 18 | All programs | Constants named, methods and locals documented, single-letter names replaced | Our Spin2 authoring standard |
| 7 | 6 | Recipe 1 | The harmonic's angle stays within one circle, as `QSIN` asks | `language/spin2/methods/qsin.yaml` |
| 8 | 8, 9 | Recipe 2 | The sine is centered on `$7F80`; the sawtooth and triangle are scaled to end at `$FF00` | Dither files |
| 9 | 10 | Recipe 2 | Verify: rounded corners on a sawtooth or triangle show a filter that cuts too low. A filter cannot turn a sine into a triangle, as the released text said | Found by the second reader |
| 10 | 10, 11 | Recipe 3 | Steps by a quarter of an 8-bit level. The released step was four whole levels, so it never showed dithering | Dither files |
| 11 | 12, 13 | Recipe 4 | The first two ADC readings are not sent on; the filter is accurate from the third | `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` |
| 12 | 13 | Recipe 4 | The readings are raw, so the copy's level and size are not calibrated; the check no longer expects the same voltage back | Same file; register F-838 |
| 13 | 14, 15, 16 | Recipe 5 | **The three sines overlap in the CORDIC solver.** Taken one at a time they needed about 285 clocks of a 256-clock period, so the released chord played about two semitones flat | `architecture/cordic.yaml`; calculated, not measured |
| 14 | 16 | Recipe 5 | What a fourth voice takes, and when to raise `PERIOD` | Same calculation |
| 15 | 17 | Going Further | EZ Sound is offered for beeps and notes, without saying how it makes them | `community/obex/objects/2860.yaml` |
| 16 | 17, 18 | Verify | The known-answer program holds its level. The released one ended, which released the pin | `language/pasm2/cogstop.yaml` |
| 17 | 18 | Verify | How to read the level back with P2AN001's ADC cog, on pin 25 so that both pins share a supply | `architecture/pin-power-domains.yaml` |
| 18 | 18, 19 | Verify | Two new troubleshooting points: a level that vanishes, and flattened peaks | Follow from 4 and 16 |
| 19 | 19 | Pitfalls | New pitfall on `$FF00`; the reason PWM dither needs a multiple of 256 | Dither files |
| 20 | 16, 19, 21 | Mixer tip, Pitfalls, References | Sentences shortened so that no page is left nearly empty | Page layout |
| 21 | 21 | Revision History | Short form, as in P2AN001 and P2AN002, with a row for 1.0.4 | House form |
| 23 | 1, 2 | Cover, Abstract | "Takes 16-bit samples" and "takes 16-bit values": the converter itself is 8 bits wide | Your review, 2026-12-28; `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml` |
| 22 | 6, 8, 10, 12, 13, 14, 17, 18 | All programs | Outputs move from pins 48 and 49 to 24 and 25. On the 32 MB Edge, pins 40 to 57 belong to the RAM | Your review, 2026-12-28; `hardware/edge-32mb-module.yaml` |

## Programs

All five conform to the authoring standard and compile with `pnut-ts` 1.55.13. They match their printed listings. The
known-answer listing on pages 17 and 18 compiles too. A second reader traced each program by hand before change 13 was
made; the corrected mixer loop comes to about 200 clocks by the same count. **None was run on hardware in this update.**
