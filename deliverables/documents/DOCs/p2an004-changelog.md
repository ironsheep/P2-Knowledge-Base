# P2AN004 Changelog: Frequency / Rotation / RC-Timing Measurement

## v1.0.5 (2026-12-27)

**The sensor programs say when no signal comes, and the encoder self-test counts up when it turns forward.** No instruments added.

### Added

- **Encoder wiring** (Recipe R3): the pull-ups that A and B need, and a FILT1 setting of about 2 ms for contact bounce
- **Sensor supply** (Recipe R2): power the TSL235R from 3.3 V, because a 5 V sensor's output is too high for a P2 pin

### Changed

- **Recipe R3** runs on pins 24 to 29, which are free on every P2 Edge module
- **Encoder counts** (text and Figure 3) are given as four per full A/B cycle; counts per detent come from the encoder's data sheet
- **Fault-finding for Recipe R3** allows for the range clamp: a reversed A/B pair reads 0, then 2
- **Recipe R1** says the capacitor starts discharging at `pinf` and the timing starts at `pinl`, one method call later
- **Recipe R2** gives the dark frequency as 0.4 Hz typical, 10 Hz maximum, and treats a signal below 1 Hz as no signal
- **The system clock range** is the datasheet's: 3.33 MHz minimum, 180 MHz typical, 320 MHz maximum
- **Going Further** says which cog registers a background interrupt routine can use
- **The example programs** name their constants and document every method; R1 and R2 mask the C flag that `RDPIN` returns in bit 31

### Fixed

- **Recipes R1 and R2** stop waiting after a set time and print that there is no reading or no signal
- **Recipe R1**: the pin's OUT bit drives the charge; `P_OE` keeps it connected while the smart pin does the timing
- **Recipe R2** starts both counters together for every reading, so periods and ticks come from the same window
- **Recipe R2** prints both decimal places of the irradiance, as in 4.05
- **Recipe R3**: the self-test reads 5, then 3, with the jumpers as described
- **Recipe R3** releases the self-test pins after the self-test and starts the live knob at the preset position
- **Recipe R3** turns on a pull-up for the button, so an open button reads as not pressed
- **FILT1's reset setting** (Recipe R3) rejects pulses shorter than about 480 ns at 200 MHz
- **Going Further** says what each recipe needs changed for another sensor
- **References to the User Guide** for reciprocal counting include §15.4, which works it through

## v1.0.4 (2026-11-06)

**The light-to-frequency reader sets only what the counter needs.** No instruments added.

### Fixed

- **Recipe R2**: the ticks pin is plain `P_COUNTER_TICKS`, with its output disabled as a smart pin's is by default
- **Erratic readings** (Verify): check the wiring and the supply capacitor; an external pull-down gives a line that can be left disconnected a defined level

## v1.0.3 (2026-09-10)

**Each half of the RC-timing pin configuration names the job it does.** No instruments added.

### Changed

- **`P_OE | P_LOW_FLOAT` is explained by its parts**: `P_LOW_FLOAT` selects *float* as the low-side drive strength, leaving the high side at its default fast drive, and `P_OE` is documented as *"enable output in smart pin mode, regardless of DIR"* — which is what lets the smart pin work the output without the DIR handling a plain drive-strength configuration would need
- **Every build instruction names the compiler `pnut-ts`**, the name that runs
- **Each printed program carries its filename from `P2AN004-src.zip`**, and each file in that ZIP names the note and the version it belongs to — so a listing on the page and the file you downloaded identify each other

## v1.0.2 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this note, including commercially, with attribution and under the same terms.


## v1.0.1 (2026-07-11)

A specification-accuracy and titling refinement. No instruments added.

- **Clock headroom**: the programs run at 200 MHz, the top of the P2 PLL VCO's designed 100–200 MHz range.
- **Encoder input filtering**: `P_FILT1_AB` routes the A/B inputs through the global FILT1 digital filter (reset default ≈600 ns low-pass).
- **Title**: the note is *Frequency / Rotation / RC-Timing Measurement*, naming its three instruments (light-to-frequency, quadrature-rotation, RC-decay); the cover reads "Frequency, Rotation, and RC Timing."

## v1.0.0 (2026-07-03)

Initial release for community review. A techniques-catalog application note for reading real-world
sensors by timing, counting, and decoding directly on a single P2 pin, no external counter or ADC.
One shared idea (let a smart pin time or count the signal so the cog never watches an edge) applied
through three runnable instruments the reader selects among by transducer: an RC-decay reader that
times a capacitor's discharge for any resistive or capacitive sensor, a light-to-frequency reader
that turns a TSL235R's output frequency into an irradiance with a reciprocal frequency counter, and
a drop-in quadrature-knob instrument with detent normalization, preset, range clamp, and a debounced
button. Every worked program compiles clean under `pnut-ts`; the encoder recipe self-verifies on a
bare board with two jumper wires and a known-answer detent count, while the analog recipes' absolute
calibration defers to a hardware pass and carries no invented readings. Circuit schematics (RC-decay
network, TSL235R hookup) and a quadrature timing diagram are rendered inline. Ships with a
downloadable example library of every worked program.
