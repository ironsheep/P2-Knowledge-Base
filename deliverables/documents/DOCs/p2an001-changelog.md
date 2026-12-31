# P2AN001 Changelog: Single-Pin Instrumentation ADC

## v1.0.7 (2026-12-27)

**Readings are scaled by the supply voltage you measure.** No recipes added.

### Changed

- **`FULLSCALE_UV` is your pin group's VIO**: measure it with a meter and enter it; 3.3 V is only the nominal value
- **Each pin is read against its own GIO and VIO**: on one P2 the references differed between pins by several percent
- **Recipe 2 pins stay in one power group** so that one measured VIO fits all three
- **Recipe 4 gives the protection-diode limit**: 10 mA, with the smallest safe series resistor worked out for a 60 V source
- **The absolute error floor** is the measured figure, at most 9 mV on one P2
- **"Absolute" is defined** as a result in volts, not an exact one: microvolts are the unit, not the accuracy
- **Noise, drift and power-line hum** are described without promising a resolution or a complete cancellation
- **Recipe 5 is called power-line averaging**, and its constant is `LINE_HZ`
- **Recipe 2 credits the three-pin technique** to the P2 designer's forum post, and promises no noise figure
- **Recipe 3 gives the fill time after start-up**: a little over 0.1 seconds for stage 12, a little over 2 seconds for stage 16
- **Recipe 4's capacitor** goes from the pin to GND, and calibration is done at the temperature you measure at
- **Troubleshooting covers a steady but wrong reading**: measure VIO again, or calibrate out the error floor
- **The References list the P2 datasheet**
- **The example programs** name their constants and document every method

### Fixed

- **Every stage of the filter cascade reads correctly**, down to stage 16 at full scale
- **A pin at ground reads 0** in the `muldiv64` builds when noise puts it just below GIO
- **The loopback DAC** is scaled to `$FF00`, its largest valid value, so half scale is 1.65 V
- **Three settling samples are discarded after every source switch**, including the first after the cog has waited
- **Recipe 5 at 50 Hz** sums 946 rotations
- **Recipe 2's wiring** is in the hardware list: four pins tied together take three jumper wires
- **Choosing a technique** asks about the signal's range and hum separately from sample rate
- **A reading stuck at full scale** (troubleshooting) means the pin and VIO readings came out equal

## v1.0.6 (2026-11-05)

**Names in capitals stay whole at a line end.**

### Fixed

- **`DEBUG` and other all-caps names** keep to one piece at a line end, so a name never reads as if it had a hyphen

## v1.0.5 (2026-09-10)

**Every figure the note quotes now names the source that states it.** No recipes added.

### Changed

- **The clock ceiling is the datasheet's**: the AC characteristics give the PLL system clock as 3.33 MHz minimum, 180 MHz typical and 320 MHz maximum, with the nominal 180 MHz rating specified up to 105 °C
- **The error floor leads with the measured figure**: hardware-verified on real P2 silicon, the single-pin ratiometric absolute error is ≤9 mV, reproducible, appearing as a small positive offset at low voltages and near zero at mid and high scale
- **The 15 mV pin-to-pin figure is marked as a designer report the bench has not reproduced**, with the instruction not to quote it as a specification
- **The pin's input resistance is stated as unpublished** — no Parallax source gives a figure — so Recipe 4's divider constants are a starting point for calibration rather than values to compute from
- **Each printed program carries its filename from `P2AN001-src.zip`**, and each file in that ZIP names the note and the version it belongs to — so a listing on the page and the file you downloaded identify each other

## v1.0.4 (2026-08-16)

**The pin power domain a measurement actually references.** No recipes added.

### Changed

- **I/O power domains are isolated groups of four** — P0–3, P4–7, … P60–63 — each sharing the one VIO/GIO pair its ADC references
- **A shared-node multi-pin measurement stays inside one group**; Recipe 2's pins 32–35 are exactly one
- **Why the boards suggest eight** (Pitfalls): one Edge 3.3 V regulator feeds *two* four-pin domains, which reach the die through separate VIO pins
- **The eight-pin figure is for current budgeting** on an Edge — 300 mA per header group — not for choosing which pins share a reference
- **The error floor names its source**: the ~15 mV pin-to-pin figure is the P2 designer's, marked as a designer-stated figure rather than a characterized specification
- **The §16.8 pointer** goes to what that section carries: the front-end limits and the calibration guidance
- **The three programs in `P2AN001-src.zip`** are byte-identical to the code blocks printed in the note, and compile clean under `pnut-ts -d`

## v1.0.3 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this note, including commercially, with attribution and under the same terms.


## v1.0.2 (2026-07-11)

A technical-precision pass on the ADC recipes. No recipes added.

- **Pin power domains**: I/O power-domain grouping and its effect on a multi-pin shared-node measurement, which stays within a single group.
- **SINC2 filtering period**: the SINC2 *filtering* mode the recipes use accepts any sample period, not only powers of two; a `WYPIN` after `WXPIN` sets any period up to about 11,585 clocks, trading sample rate for per-sample resolution.
- **Below-ground self-check**: the reading is build-dependent, so the CORDIC recipe carries the sign and reads negative below ground, while the unsigned `muldiv64` recipes peg off-scale high.

## v1.0.1 (2026-07-03)

Editorial correction to the compile-status wording. No technical content changed.

## v1.0.0 (2026-07-03)

Initial release for community review. A techniques-catalog application note for reading an
absolute voltage in microvolts on a single P2 pin using only the built-in smart-pin sigma-delta
ADC, no external converter. A shared ratiometric base build (measure the chip's own GIO/VIO
references alongside the pin and take a ratio, so supply and temperature drift divide out) plus
four recipes the reader selects among, three pins for lower noise, a filter cascade for every
rate at once, a series resistor for voltages above 3.3 V, and mains-cycle averaging, and an
eight-channel reference ceiling. Every worked program compiles clean under `pnut-ts`;
resolution figures are qualitative pending hardware characterization. Ships with a downloadable
example library of every worked program.
