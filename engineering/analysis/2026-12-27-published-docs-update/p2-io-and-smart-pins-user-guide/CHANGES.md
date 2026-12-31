# P2 I/O & Smart Pins User Guide: changes from v1.0.12 to v1.0.13

Page numbers are the updated PDF's. `.yaml` paths are under `deliverables/ai/P2/`; `sp/` stands for `architecture/smart-pins/`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.0.13, December 2026 | New version |
| 2 | 19 | Conventions | New: `_clkfreq` alone is enough on the P2 Edge and the P2 Eval Board, and when another board needs one more line. The programs' clock line is as released | `architecture/clock_system.yaml`; your review, 2026-12-29 |
| 3 | 24, 27, 67, 91, 130, 171 | Ch 1, 2 and the programs | A pin is held only while its cog runs, so programs end in a `repeat` | `language/spin2/methods/cogstop.yaml` |
| 4 | 25 | Ch 1 | New table: LED pins and pins to avoid on each board | `hardware/edge-standard-module.yaml`, `hardware/edge-32mb-module.yaml`, `hardware/p2-eval-board.yaml` |
| 5 | 27, 28, 31, 32, 33, 35, 36, 37, 39, 40, 41, 43 | Ch 1 instructions | `WCZ` returns the pin's earlier OUT or DIR bit | `language/pasm2/drvh.yaml` and the other DRV, DIR, FLT and OUT files |
| 6 | 37, 47, 48, 69, 116 | Ch 1, 2, 6 | `PINFLOAT` also clears OUT; it is FLTL, not DIRL | `language/spin2/methods/pinfloat.yaml` |
| 7 | 46, 47, 48, 93, 102 | Ch 1, 4, 5 | Pin ranges are written high to low, `7..0`; the other way round covers other pins | `language/spin2/methods/pinwrite.yaml` |
| 8 | 49 | Ch 1 | A span of more than 8 pins needs `##` | `language/spin2/operators/op_ADDPINS.yaml` |
| 9 | 44, 52, 59, 204 | Ch 1, 2, 12 | Button examples turn on the 15 kΩ pull-up and give it 1 ms | `architecture/pin-drive-configuration.yaml` |
| 10 | 59, 67, 103 | Ch 2, 5 | A comparator's second pin is always the odd/even partner | `architecture/smart_pins.yaml` |
| 11 | 60, 77 | Ch 2, 3 | The OUT-bit input source reads high only while DIR is high | `architecture/smart_pins.yaml` |
| 12 | 61, 62 | Ch 2 ADC | Without a smart pin mode the ADC gives raw bits, not a reading | `architecture/smart_pins.yaml` |
| 13 | 62, 63, 68, 162, 164, 336 | Ch 2, 10, App. B | A static DAC level needs DIR high and no `P_OE` | `architecture/smart_pins.yaml` |
| 14 | 65, 66, 165 | Ch 2, 10 | What each TT value does in each kind of mode, and which settings each pin mode accepts | `architecture/smart_pins.yaml` |
| 15 | 74, 76, 82, 90, 95, 104 | Ch 3, 4, 5 | Pulse, transition and async transmit take Y after the enable; the repository takes X after it. `PINSTART` loses those values | `sp/smart-pin-00100-pulse-cycle-output.yaml`, `sp/smart-pin-00001-long-repository-or-dac-noise.yaml` |
| 16 | 94, 210, 227, 243, 372, 373 | Ch 4, 13, 14, 15, App. E | What C means in each mode; in Spin2 it arrives in bit 31, so most readings are masked | `language/spin2/methods/rdpin.yaml` |
| 17 | 98, 99, 106 | Ch 5 waits | Arm the edge before the pin starts; the bounded waits use the level event | `architecture/event_system.yaml` |
| 18 | 101 | Ch 5 | A triangle PWM raises IN every two frames | `sp/smart-pin-01000-pwm-triangle.yaml` |
| 19 | 58, 68, 113, 119 | Ch 2, 6 | Drive-strength examples use an external LED; the board LEDs are buffered | `hardware/edge-standard-module.yaml` |
| 20 | 116, 117 | Ch 6 | The bit-banged UART times every edge from one start | `language/spin2/methods/waitct.yaml` |
| 21 | 121, 130, 132 | Ch 6, 7 | Stepper programs run as printed; X[31:16] is the low time | `sp/smart-pin-00100-pulse-cycle-output.yaml` |
| 22 | 123 | Figure 7.1 | Redrawn: each cycle goes high first, then low | `sp/smart-pin-00100-pulse-cycle-output.yaml` |
| 23 | 126, 129, 131 | Ch 7 | A transition's first delay is known only after a restart; the RS-485 example restarts it | `sp/smart-pin-00101-transition-output.yaml` |
| 24 | 133, 136, 137 | Ch 8 | `P_NCO_DUTY` is pulse density, not fixed-period PWM | `sp/smart-pin-00111-nco-duty.yaml` |
| 25 | 138 | Ch 8 | New three-phase program with all pins started together | `sp/smart-pin-00110-nco-frequency.yaml` |
| 26 | 134, 140, 337, 346 | Ch 8, App. C | `FRAC` drops the fraction, so 1 kHz gives 21,474 | `language/spin2/operators/op_FRAC.yaml` |
| 27 | 145 | Ch 9 | New half-bridge example with dead time | `sp/smart-pin-01000-pwm-triangle.yaml` |
| 28 | 152, 153 | Ch 9 SMPS | Figure 9.5 shows a boost circuit driven by the pin; the listing sets its two sense levels | `sp/smart-pin-01010-pwm-smps.yaml` |
| 29 | 156 | Ch 9 | The LED fade splits its period so the frame fits 16 bits | `sp/smart-pin-01001-pwm-sawtooth.yaml` |
| 30 | 156, 215, 324, 353 | Ch 9, 13, App. A, D | Servos run at 50 Hz with 1.5 ms as the center | `language/spin2/patterns/applications/motor_controller.yaml` |
| 31 | 166, 167, 171, 300, 302, 308, 309, 342, 379, 380 | Ch 10, 18, App. C, F | The largest 16-bit DAC value is `$FF00`; waveforms are scaled to fit | `sp/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml`, `sp/smart-pin-00011-dac-16bit-pwm-dither.yaml` |
| 32 | 170 | Ch 10 | Reading a DAC's loading needs a full period | `sp/smart-pin-00011-dac-16bit-pwm-dither.yaml` |
| 33 | 172 | Ch 10 audio | The tone is figured from the real sample rate | `sp/smart-pin-00011-dac-16bit-pwm-dither.yaml` |
| 34 | 179, 180, 187, 189, 286 | Ch 11, 17 | Async transmit writes first, then waits for the busy flag | `sp/smart-pin-11110-async-serial-transmit.yaml` |
| 35 | 180, 181 | Ch 11 | Parity is sent as a ninth data bit | `sp/smart-pin-11110-async-serial-transmit.yaml` |
| 36 | 182, 183, 184 | Ch 11 SPI | The clock pin is set up first; the first word is written while DIR is low | `sp/smart-pin-11100-sync-serial-transmit.yaml` |
| 37 | 186 | Ch 11 SPI | Table of the four SPI modes and how long the data is held | `sp/smart-pin-11100-sync-serial-transmit.yaml` |
| 38 | 188 | Ch 11 | SPI master program rewritten as a register write | `sp/spi-implementation-guide.yaml` |
| 39 | 193 | Figure 12.1 | Redrawn: input path with both read delays | `architecture/io_pin_timing.yaml` |
| 40 | 197 | Ch 12 | No threshold makes a pin 5 V tolerant | `architecture/io_pin_timing.yaml` |
| 41 | 199, 200 | Ch 12 | Pull-ups need time; the floating-pin test drives weakly both ways | `architecture/pin-drive-configuration.yaml` |
| 42 | 202, 203, 204 | Ch 12 | Debounce examples complete, for any number of buttons | `language/spin2/methods/pinread.yaml` |
| 43 | 210 | Figure 13.1 | Redrawn: one report per state | `sp/smart-pin-10000-time-a-states.yaml` |
| 44 | 211, 212, 213, 215, 217, 221, 393, 394, 395 | Ch 13, App. F | The first report can be partial and is discarded; a wait with a time limit | `sp/smart-pin-10000-time-a-states.yaml` |
| 45 | 216, 220 | Ch 13 | Frequency by timing 100 edges, in 64-bit arithmetic | `language/spin2/methods/muldiv64.yaml` |
| 46 | 222 | Ch 13 | Ultrasonic program reports a missing echo | `sp/smart-pin-10001-time-a-highs.yaml` |
| 47 | 224 | Ch 13 | The line monitor tells a recovered line from a dead one | `sp/smart-pin-10010-time-x-a-events.yaml` |
| 48 | 228, 230, 231 | Ch 14 | Four counts per encoder cycle; the gated count includes its gate pin | `sp/smart-pin-01011-quadrature-encoder.yaml`, `sp/smart-pin-01100-count-a-rise-b-high.yaml` |
| 49 | 236 | Ch 14 | A count extended to 64 bits | `language/spin2/methods/rdpin.yaml` |
| 50 | 238, 239 | Ch 14 | Motor loop runs in its own cog; tachometer program rewritten | `language/spin2/methods/cogspin.yaml` |
| 51 | 246, 249, 250, 254 | Ch 15 | Pins that measure one signal are aimed at it and started together | `sp/smart-pin-10011-count-time-x-periods.yaml`, `sp/smart-pin-10100-count-highs-x-periods.yaml` |
| 52 | 247, 252, 253, 258, 398, 400 | Ch 15, App. F | A window runs on to finish its last period, so the count alone is approximate | `sp/smart-pin-10101-count-ticks-in-x-clocks.yaml`, `sp/smart-pin-10111-count-periods-in-x-clocks.yaml` |
| 53 | 253, 355 | Ch 15, App. D | RPM times one whole turn | `sp/smart-pin-10011-count-time-x-periods.yaml` |
| 54 | 255 | Ch 15 | Calibration program reports the error in ppm | `language/spin2/methods/muldiv64.yaml` |
| 55 | 260, 261, 266, 277, 332, 357, 368 | Ch 16, App. B, D, E | GIO, VIO and FLOAT do not read the pin | `sp/smart-pin-11000-adc-internal-clock.yaml` |
| 56 | 263, 264, 265, 401 | Ch 16 filters | Early samples are discarded; differences are taken in 27 bits | `sp/smart-pin-11000-adc-internal-clock.yaml` |
| 57 | 266, 267, 274, 276, 341 | Ch 16, App. C | Volts come from ground and supply readings of the same pin | `application-notes/p2an001-single-pin-instrumentation-adc.yaml` |
| 58 | 268, 402 | Ch 16 | The external ADC's period counts its own clock | `sp/smart-pin-11001-adc-external-clock.yaml` |
| 59 | 269, 270, 403 | Ch 16 scope | Any pin can be a scope channel; how the trigger arms and fires | `sp/smart-pin-11010-adc-scope-trigger.yaml` |
| 60 | 272, 273 | Ch 16 | Audio capture program reports its level | `sp/smart-pin-11000-adc-internal-clock.yaml` |
| 61 | 282, 287, 295 | Ch 17 | Timeouts compare elapsed time | `language/spin2/methods/getms.yaml` |
| 62 | 284, 292 | Ch 17 SPI | The receiver restarts at each chip select | `sp/smart-pin-11101-sync-serial-receive.yaml` |
| 63 | 287, 288 | Ch 17 | Half duplex waits for the last stop bit; the receive buffer drops a byte when full | `sp/smart-pin-11110-async-serial-transmit.yaml` |
| 64 | 289, 290 | Ch 17 errors | Framing, overrun and break checks rewritten; the line level is read on a neighboring pin | `sp/smart-pin-11111-async-serial-receive.yaml` |
| 65 | 290, 324, 335, 367, 408 | Ch 17, App. A, B, E, F | RS-232 receive inverts with `P_INVERT_A`, and only if the converter did not | `sp/smart-pin-11111-async-serial-receive.yaml` |
| 66 | 293, 294 | Ch 17 | The command loop replies on a TX pin | `sp/smart-pin-11111-async-serial-receive.yaml` |
| 67 | 296, 297, 298, 299, 307 | Ch 18 | Cogs must not write or acknowledge one pin at the same time; enable before the first write | `sp/smart-pin-00001-long-repository-or-dac-noise.yaml` |
| 68 | 305, 306 | Ch 18 | Repository program shows its shared reading | `sp/smart-pin-00001-long-repository-or-dac-noise.yaml` |
| 69 | 310, 314, 319, 320 | Ch 19 | The USB resistors are built in; status bit 3 is steady state | `sp/smart-pin-11011-usb-host-device.yaml` |
| 70 | 311, 313, 315, 321, 404 | Ch 19, App. F | WXPIN to the lower pin, WYPIN to both; a packet in order | `sp/smart-pin-11011-usb-host-device.yaml` |
| 71 | 318 | Ch 19 | USB program reports each status change | `sp/smart-pin-11011-usb-host-device.yaml` |
| 72 | 338, 345, 351, 385 | App. C, D, F | PWM examples and ranges fit the 16-bit frame field | `sp/smart-pin-01000-pwm-triangle.yaml`, `sp/smart-pin-01001-pwm-sawtooth.yaml` |
| 73 | 339, 349, 407, 408 | App. C, F | The baud fraction acts only for bit periods under 1024 clocks | `sp/smart-pin-11110-async-serial-transmit.yaml` |
| 74 | 361, 370, 371 | App. E | Pin state is read in the cog that set it; measurements repeat by themselves | `architecture/smart_pins.yaml` |
| 75 | 413, 415 | Index | Entries for the ADC references, RPM and servo | The chapters |
| 76 | throughout | Page layout | Headings stay with their text. 417 pages, from 397 | Seen on the pages |
| 77 | 52, 155, 204, 405 | Ch 1, 9, 12, App. F | The LED examples name the 32MB Edge's LED pin, 38; the serial example uses pins 24 and 25, not 40 and 41, which belong to the PSRAM there | Your review, 2026-12-28; `hardware/edge-32mb-module.yaml` |
| 78 | 262, 267, 324, 351 | Ch 16, App. A, D | "16-17-bit / microvolt territory" is gone; the drift the three readings share cancels out; DAC levels are "fine", not "precise" | Your review, 2026-12-28: no accuracy promised without a measurement |

Found and not changed:

- The DAC voltage formulas divide by 256 and 65,536. One bench reading at `$FF` fits 255 slightly better, but the KB has no measurement across the range.
- The KB disagrees with itself on whether a DAC smart pin mode drives with DIR low (`architecture/smart_pins.yaml`, two places). The guide makes no claim on it.
- Changing the ADC source while the pin runs is Question 1 in `CAMPAIGN.md`; the text stays as released.
- Some ultrasonic sensors end an echo that found nothing at about 38 ms. That has no source in the KB, so the guide does not say it.
- P56, the LED on the standard Edge, stays in the examples; page 25 lists the LED pins and the pins to avoid on each board.

All 15 programs compile with pnut-ts 1.55.13 and pass our coding standard, and every complete listing compiles. None of the new
or changed code was run on hardware. Three second readers checked the changed code and text against the `.yaml` files;
every point they confirmed is fixed.
