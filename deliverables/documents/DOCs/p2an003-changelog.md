# P2AN003 Changelog: DAC & Analog Signal Generation

## v1.0.4 (2026-12-27)

**Every recipe stays within the DAC's largest valid value, `$FF00`, and the mixer plays its chord in tune.** No recipes added.

### Added

- **The `$FF00` limit** (How It Works, Pitfalls, troubleshooting): what the DAC does with larger values, and how each recipe keeps within it
- **Reading the known-answer level back with the P2** (Verify): how to combine that program with P2AN001's ADC cog

### Changed

- **The two dither modes** are compared by what the P2 documentation says: dynamic range against a fixed tone at sysclock/256
- **Recipe 4** says its readings are raw, gives a meter check that suits them, and points to P2AN001 for calibrated voltage
- **Recipe 5's tip** says what a fourth voice takes, and when to raise `PERIOD`
- **Going Further** says the streamer's DAC channels are 8 bits wide, and offers EZ Sound for ready-made beeps and simple notes
- **The cover and abstract** describe an output that takes 16-bit values, since the converter itself is 8 bits wide
- **The example programs** name their constants and document every method
- **Every DAC output** is on pin 24 or 25; pins 48 and 49 belong to the RAM on the 32 MB P2 Edge

### Fixed

- **Recipe 2**: the sine, sawtooth and triangle stay between 0 and `$FF00`, without clipping
- **Recipe 2's check** gives rounded corners on a sawtooth or triangle as the sign of a filter that cuts too low
- **Recipe 3** steps by a quarter of an 8-bit level, so the dithered levels appear on the scope
- **Recipe 4** sends its first sample once the ADC filter is accurate, on the third reading
- **Recipe 5** plays its chord in tune: the three sines overlap in the CORDIC solver, so each mix is ready within its sample period
- **Recipe 5** clamps the mix at the DAC's own limit
- **The known-answer program** keeps running, so its level stays on the pin; troubleshooting covers a level that vanishes
- **Choosing a technique** names the recipes that use the phase accumulator: 1, 2 and 5
- **Recipe 4's pitfall** says that a different sample period also needs each sample rescaled

## v1.0.3 (2026-11-06)

**The output-stage order is stated with what the P2 documentation says about Y.**

### Fixed

- **DAC pin setup** (Pitfalls): configure with WRPIN and WXPIN while DIR is low; in the two 16-bit dither modes, Y is captured during reset (DIR=0)

### Added

- **Example library**: each example file opens with a header naming its purpose and this note's version
- **Cover and PDF properties** carry the version, date and license

## v1.0.2 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this note, including commercially, with attribution and under the same terms.


## v1.0.1 (2026-07-11)

A DAC precision refinement. No recipes added.

- **PWM dither tone**: the PWM-dither spectral component sits at a fixed sysclock/256, independent of the sample period, so raising the period lowers the sample rate without moving the dither tone.

## v1.0.0 (2026-07-03)

Initial release for community review. A techniques-catalog application note for generating analog
waveforms and audio on a single P2 pin using only the built-in smart-pin DAC, no external
converter. A shared output stage (a dithered 16-bit DAC paced by the pin's own sample clock) built
once as a clean, reusable base, then five recipes the reader selects among, sample playback and
waveform synthesis from a DDS phase accumulator, deliberate dither-mode and filter choice for
effective resolution, a real-time ADC-to-DAC passthrough, and multi-voice mixing with stereo
panning, plus a 32-stream reference ceiling. Every worked program compiles clean under `pnut-ts`;
audio-quality figures (signal-to-noise, distortion, effective bits) are qualitative pending hardware
characterization, with a Tier-0 known-answer DC check that proves the signal path with one jumper.
Ships with a downloadable example library of every worked program.
