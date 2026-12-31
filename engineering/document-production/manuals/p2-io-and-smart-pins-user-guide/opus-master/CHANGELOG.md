# P2 I/O & Smart Pins User Guide: Change Log

## v1.0.13 (2026-12-30)

**Examples that keep their pins running, readings with bit 31 handled, and serial, SPI and USB sequences in order from the first byte.**

### Added

- **Clock setup** (front matter): `_clkfreq` alone suits the P2 Edge and Eval Board; other boards may need `_xtlfreq` or `_xinfreq`
- **Pins for each board** (§1.1): LED pins and pins to avoid
- **Pins are held only while their cog runs** (Chapters 1, 2): a program that returns releases them
- **Spans of more than 8 pins** (§1.9) need `##`, a register or `SETQ`
- **What each TT value does** (§2.10), with a smart pin mode on and off, for digital and DAC pins
- **Which settings a pin mode accepts** (§2.11): in DAC and level modes, a drive or polarity constant alters the level
- **What the C flag means in each mode, and when to mask bit 31** (§4.12, §13.2, §14.1, §15.1, Appendix E)
- **Arming an edge wait** (§5.1): set it up before the pin starts; the bounded waits use the level event
- **What `PINSTART` loses** (§5.4): the long repository's X value; in the ADC filter modes, Y replaces the period
- **A known first delay from `P_TRANSITION`** (§7.3, §7.7): restart the base period just before the `WYPIN`
- **SPI mode table for the transmitter** (§11.4), with how long each setting holds the data
- **Pins and 5 V** (§12.3): no threshold setting makes a pin 5 V tolerant
- **Pull-ups take time to act** (§12.4): wait about 1 ms before the first read
- **Discarding the first report** (§13.2): on a running signal the first measurement can be partial
- **A wait with a time limit** (§13.2), for a signal that can stop
- **Restarting the synchronous receiver at each chip select** (§17.3): it has no select input of its own
- **A USB packet listing** (§19.4): the first write needs no wait, and each later byte waits for the upper pin

### Changed

- **All 15 example programs** keep running and name their constants; those using the board's LED give the 32MB Edge's pin
- **Button examples** (Chapters 1, 2) turn on the pin's own 15 kΩ pull-up
- **Drive-strength examples** (Chapters 2, 6) use an external LED; the LEDs on the Parallax boards are buffered
- **The half-bridge example** (§9.1) is complete, and keeps the gate driver disabled while DIR is low
- **The debounce examples** (§12.7) define every name they use, and the last two handle several buttons
- **A count extends to 64 bits** (§14.8) with a second long
- **RPM is measured by timing one whole turn** (§15.6, Appendix D)
- **ADC readings convert against ground and supply readings of the same pin** (Chapter 16, Appendix C)
- **The command loop** (§17.9) replies on a TX pin, and **the repository example** (§18.7) shows its shared reading
- **Frequency, duty and RPM calculations** (Chapters 13 to 15, Appendix F) use `MULDIV64` where a product passes 32 bits
- **Page layout**: headings stay with the text they introduce

### Fixed

- **`PINFLOAT` and `PINCLEAR` clear OUT as well as DIR** (Chapters 1, 2, 6): `PINFLOAT` is `FLTL`, not `DIRL`
- **DRV, OUT, DIR and FLT change the flags only with `WCZ`** (Chapter 1), not with `WC` or `WZ` alone
- **Pin ranges are written high to low** (Chapters 1, 4, 5): `7..0`
- **Comparators and `P_LOGIC_B_FB` use the odd/even partner pin as B** (§2.3, §5.3, §12.3); the input selectors do not choose it
- **`P_OUTBIT_A` and `P_OUTBIT_B`** (§2.4) read OUT only while the pin's DIR is high
- **An ADC pin without a smart pin mode** gives raw bits on IN (§2.5); threshold detection uses a level comparison mode (§2.7)
- **`P_SYNC_IO`** (§2.8) registers output and input on the system clock, not on an external clock
- **A static DAC level takes no `P_OE`** (Chapters 2, 10, Appendix B)
- **The long repository takes X after the enable** (§3.4, §4.8, §18.2)
- **The software UART** (§6.3) times every edge from one start
- **The step-pulse programs** (§6.5, §7.7) accept a count of zero, and §7.7 runs at 3,333 steps a second
- **`P_NCO_DUTY` is pulse density** (§8.3), not fixed-period PWM
- **`FRAC` drops the fraction** (Chapter 8): the Y values and frequency errors follow it
- **Dead time needs triangle PWM** (§9.1): sawtooth leaves one switching edge without it
- **Triangle PWM** (§5.2, §9.5, Appendix F) raises IN and takes a new duty every two frames
- **The SMPS example** (§9.4) sets the level of each sense pin
- **PWM frames fit 16 bits** (Appendices C, F)
- **Servo control uses 50 Hz sawtooth PWM** (Appendices A, D), with 1.5 ms as the center (§9.7, §13.3)
- **The 16-bit DAC modes accept values up to `$FF00`** (Chapters 10, 18, Appendices C, F); waveforms are scaled to fit
- **The two-level DAC** (§10.3) needs `P_BITDAC`
- **DAC loading** (§10.6) is read over a full, long sample period
- **Async transmit** (Chapter 11, §17.4): write first, then wait for the busy flag
- **SPI transmit** (Chapter 11): the clock pin is set up first, and a continuous stream's first word is written while DIR is low
- **The floating-pin test** (§12.5) drives the pin weakly both ways
- **The line monitor** (§13.7) tells a recovered line from a dead one
- **Quadrature** (§14.2) gives four counts per cycle; counts per detent depend on the encoder
- **Pins that measure one signal** (§15.2, §15.4, §15.6) are aimed at it and started together
- **Counting in a time window** (Chapter 15, Appendices C, F) is approximate: the window runs on to finish its last period
- **`P_ADC_GIO`, `P_ADC_VIO` and `P_ADC_FLOAT` do not read the pin** (Chapter 16, Appendices B, D, E, F)
- **ADC filter warm-up** (§16.3): SINC2 is accurate from the third sample, SINC3 from the fifth; differences are taken in 27 bits
- **SINC3's higher resolution** (§16.3, Appendix D) is for fast-changing signals; at DC it is slightly better than SINC2
- **The external ADC's period** (§16.4, Appendix F) counts its own clock
- **The ADC scope** (§16.5): any pin can be a channel, and a table shows how the trigger arms and fires
- **A microphone input** (§16.7) needs two bias resistors as well as the capacitor
- **The ADC input has a finite resistance** (§16.8), which loads a high-impedance source
- **Receive timeouts** (Chapter 17) compare elapsed time, so they survive a wrap of the millisecond count
- **Half duplex** (§17.4) holds its direction pin until the last stop bit is out
- **The receive buffer** (§17.5) drops a new byte when it is full
- **The stop-bit check** (§17.6) needs an idle bit between bytes
- **Break and overrun** (§17.6): read the line level on a neighboring pin; a second word replaces an unread first
- **RS-232 receive inverts with `P_INVERT_A`** (Appendices A, B, E, F), and only when the converter leaves the signal inverted (§17.7)
- **Cogs must not write or acknowledge one smart pin at the same time** (Chapter 18); RQPIN is free at any time
- **`WYPIN` goes to both pins of a USB pair** (Chapter 19), `WXPIN` to the lower one
- **USB status bit 3 is steady state**, and the P2 chip has the USB resistors built in (Chapter 19)
- **The baud fraction** (Appendices C, F) acts only for bit periods under 1024 clocks
- **Troubleshooting** (Appendix E): read a pin's state in the cog that set it; measurements repeat without waiting for a read
- **Figures redrawn**: pulse output, triangle PWM, the SMPS circuit, input path, state timing and ADC fields (Chapters 7, 9, 12, 13, 16)
- **Mode charts cover DAC noise and the external ADC**, and name `P_COUNT_HIGHS` for duty integration and differential timing (Appendix D)
- **Quick Mode Lookup** (Appendix A) names each of the four counting modes
- **Cross-references, chapter titles and index entries** lead to where each subject is explained (front matter, Appendices A, B, C, F, Index)

## v1.0.12 (2026-11-05)

**The 15 kΩ pull-up uses its documented form, and the ADC windows point to their measurements.**

### Fixed

- **15 kΩ pull-ups and pull-downs** (Chapter 2): each recipe uses `P_HIGH_15K` or `P_LOW_15K` with the pin driven; a pull is a driven pin, named that way in Chapters 2, 6 and 12
- **PASM2 high-speed serial** (Chapter 11): the message is read from its hub address, `##@message`, in a PASM-only file
- **ADC gain windows** (Chapter 16, Appendix D): converting a gain-mode reading uses the per-gain windows measured in §16.2
- **`WXPIN`, `PINHIGH` and other all-caps names** keep to one piece at a line end, so a name never reads as if it had a hyphen

## v1.0.11 (2026-10-05)

**Trigger modes take Y after the enable, and a Rev C note on DAC-mode ADC feedback.**

### Added

- **Trigger modes take Y after the enable** (§4.8, §5.4): pulse, transition and async transmit start on the WYPIN that follows DIR
- **Rev C notes on DAC-mode ADC feedback** (§10.6, §18.4): OUT runs the ADC only with TT bit 0 set (`P_OE`)

### Fixed

- **The pulse and transition quick examples enable before WYPIN** (Appendix F)
- **The serial loopback test** (Appendix E) sets the bit period, enables both pins and reads the byte LSB-justified
- **`WAITSE1 WC` writes only `C`** (§5.1); `WCZ` writes both
- **Index: `P_CHANNEL`** points to Chapter 2 and Appendix B

## v1.0.10 (2026-09-10)

**An input threshold is a fraction of the supply, and a pull-up is a driven pin.**

- **Input logic threshold (Chapter 12 §12.1)**: the datasheet states it against the I/O supply — `Vxxyy * 0.3` minimum, `* 0.5` typical, `* 0.7` maximum — so at 3.3V the band spans 0.99V to 2.31V and shifts with `Vxxyy`; 1.65V is the typical value, not the switching point
- **Level comparator (Chapter 12)**: the eight bits are a DAC level, so the threshold is a fraction of `Vxxyy`, and the voltage table names the 3.3V supply its rows assume
- **TTL crossing (Chapter 12)**: level 108 expresses 1.4V against a nominal 3.3V supply, and is recomputed for any other `Vxxyy`
- **Drive strength (Chapter 2, Appendix B)**: the resistive rungs are drive strengths rather than switchable resistors — each acts only while `DIR = 1`, and the pull-up rungs need `OUT = 1` to select the high side
- **Pull-up examples (Chapter 2, Appendix B)**: each carries the `PINHIGH`/`DRVH` step that makes the pull live
- **Weak-high / strong-low (Chapter 6)**: `P_HIGH_15K | P_LOW_FAST` is named as the open-drain substitute it is, since its high side drives through 15kΩ rather than floating; a genuine multi-master bus wants `P_HIGH_FLOAT` and an external pull-up
- **Clock tiers (Chapter 7 §7.5)**: the datasheet's 180 MHz typical and 320 MHz maximum, with 350 MHz attributed to the Silicon Documentation as the VCO/1 overclock ceiling
- **Duty-cycle rows name two measurements, not one expression** (Chapter 15, Appendix D): `P_PERIODS_HIGHS` and `P_PERIODS_TICKS` are mutually exclusive `%SSSSS` mode values (`%10100` and `%10011`), so the tables ask for both measurements on two pins rather than joining the constants with an operator
- **Smart-pin state (Chapter 3 §3.2)**: each smart pin holds 126 bits of state separate from its `WRPIN` word, and `WRPIN` multiplexes those bits onto the subcircuit the mode selects — which is why configuration happens with `DIR` low

## v1.0.9 (2026-08-18)

**Bus power is the board's job, not the P2's — and the oversampling rule now names what it depends on.**

- **USB bus power (Chapter 19 §19.5)**: a host port supplies 5V on VBUS; the P2 cannot source it, and its I/O operates at 3.3V
- **Edge board 5V (§19.8)**: the breakout headers pass the jack's 5V straight through, unregulated — the board is a conduit, not a source
- **No 5V on P24–P31 or P56–P63 (§19.8)**: a host built on a pin pair in either bank takes VBUS from elsewhere on the board
- **Oversampling (Chapter 16 §16.8)**: each 4× adds about 1 bit only if the input carries enough noise to dither across a code boundary
- **Wrong/right code pairs (Chapter 11, Chapter 17, Appendix E)**: the wrong half renders as an antipattern, visually distinct from the working code beside it
- **Worked-example comments (Chapters 7, 9–12)**: every code line fits inside the printed box, with longer explanations on their own lines above it
- **Exponent notation (Appendix C §C)**: powers of two set as true superscripts, matching the formulas elsewhere in the appendices
- **USB example pins (Chapter 19)**: the D–/D+ pair sits on P8/P9, in a 5V-bearing bank clear of the LED and button pins
- **Output-mode comparison (Appendix D)**: the at-a-glance chart carries mode, constant, frequency range, resolution, duty control, continuity and primary use

## v1.0.8 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this guide, including commercially, with attribution and under the same terms.


## v1.0.7 (2026-07-16)

A grounded note on complementary PWM for half-bridge drive.

- **Complementary outputs and dead-band (Chapter 9 §9.1)**: a half-bridge gate-drive pair is two Smart Pins, one per side, enabled together with the low side inverted; the dead-band that keeps the high and low sides from ever overlapping is produced in software by offsetting the two duty values. There is no single-pin complementary mode and no dead-band-width register.

## v1.0.6 (2026-07-15)

Three scope- and DAC-mode clarifications, each grounded in the Silicon Doc.

- **Scope-mode filter DC range (Chapter 16 §16.5, Appendix F)**: the `X[1:0]` filter select (68-/45-tap Tukey, 28-tap Hann) now carries its cost: scope samples normalize to 8 bits, but the real DC dynamic range is only ~5–6 bits depending on the filter length, so the low bits are filter residue rather than signal when you set trigger thresholds.
- **DAC dither cadence (Chapter 10 §10.4)**: the pseudo-random dither is applied to the 8-bit DAC on every system clock; the `X[15:0]` sample period is a separate timer that only gates when the output value is recaptured and `IN` is raised. An 8-bit dither does not imply a sysclk/256 output rate.
- **DAC-noise low-power setting (Chapter 18 §18.3)**: spells out why `X[15:0] = 0` is the low-power choice for free-running noise: it selects the longest sample window (65,536 clocks), maximizing the unused period and reducing switching power.

## v1.0.5 (2026-07-11)

A hardware-grounded accuracy pass across smart-pin behavior, pin configuration, and the worked examples.

- **Smart-pin & pin behavior verified against silicon (throughout)**: pin configuration, smart-pin modes, and I/O behavior are documented as measured on real P2 hardware.
- **Worked examples run as written (example library)**: every companion program compiles clean under the current compiler and matches its in-text listing line-for-line.
- **Quantitative values aligned to source**: instruction and pin timings, bit-field encodings, and value ranges read per the P2 datasheet and Silicon Doc.

## v1.0.4 (2026-07-07)

ADC input modes documented as measured on real silicon, a quantitative-table accuracy pass, and example titles that describe the code plainly.

- **ADC input modes (Chapter 16 §16.2 & §16.7, Appendices B, C & D)**: the ADC input modes are documented as measured on a real P2. `P_ADC_GIO`/`P_ADC_VIO` are the ADC's internal **calibration references** (ground and supply); the gain modes measure a window **centered on the ADC's mid-supply bias point (~VIO/2)**, narrowing ~3.16× per gain step. The per-gain windows are the values measured on P2 silicon (representative single-sample, exact endpoints vary part-to-part and with VIO/temperature, so calibrate for absolute work). Reported by a community reviewer; confirmed on P2 silicon.
- **Quantitative-table accuracy (Chapters 2 & 18)**: the fast push-pull driver's effective on-resistance reads **~17 Ω** at ~30 mA drive, and hub-RAM access time reads **9-16 clocks**, both per the P2 datasheet.
- **Example headings (throughout)**: the per-chapter example sections read "Worked Examples," and the Chapter 13 PWM example is titled "PWM Signal Analyzer." These names describe the teaching examples and building blocks plainly. No code changed.
- **Engineering guidance stated qualitatively (Chapters 7, 10, 12, 16)**: several figures without a primary source are given as qualitative guidance rather than spec: the ADC input impedance is high (§16.8); a single pin's ADC absolute error is a few millivolts (≤ ~9 mV measured on silicon), with pin-to-pin spread the larger effect; the DAC loading table's "Min Load" column is a ~10× output-Z guideline (§10.9); the digital-input propagation delay is stated as the grounded 3-clock total (§12.10); and the pulse-mode clock-frequency note attributes 180 MHz to the datasheet and 350 MHz to the Silicon Doc (§7.5). Grounded totals and behaviors are unchanged.

## v1.0.3 (2026-07-06)

ADC resolution, stated precisely.

- **ADC resolution (Chapter 16 & Appendix D)**: the SINC-filter tables read in nominal resolution bits, the width the decimation produces. ENOB (Effective Number of Bits) is presented as the measured effective resolution it is: on the P2 it sits below the nominal figure and is characterized on your own hardware. No effective-resolution figure is claimed.

## v1.0.2 (2026-07-05)

Sharper worked examples for reading smart-pin state timing.

- **State-timing examples (Chapter 13)**: the P_STATE_TICKS PWM-analysis examples read each transition with a single `RDPIN`, taking the state from bit 31 and the tick count from the low bits of that one result.

## v1.0.1 (2026-07-04)

Hardware-verified updates to the event-wait and concurrent-measurement guidance, proven on P2 silicon:

- **Event wait with a timeout (Chapter 5)**: documents the SETQ-armed wait, where pre-loading SETQ with a CT deadline arms a single WAIT instruction to stall on a smart-pin event or a timeout, giving a timed wait without a busy-poll loop.
- **Concurrent frequency measurement (Chapter 15)**: the concurrent multi-pin measurement example routes both the A and B inputs to each observed pin, the configuration period-aligned cells require to close their measurement window.

## v1.0.0 (2026-07-03)

**Initial release for community review.** The complete practical reference for the Propeller 2's pin I/O system, working up in three layers: direct pin control (drive, read, and the low-level pin-mode bits), the smart pin architecture and its universal configuration model (WRPIN / WXPIN / WYPIN with a single setup order), and chapters organized by function that together cover all 32 smart pin modes, digital and pulse/transition output, NCO and PWM waveform generation, DAC output, synchronous and asynchronous serial, digital input, timing / counting / period / frequency measurement, ADC (including high-resolution instrumentation techniques), the repository, and USB. Every mode chapter gives register-level configuration, worked Spin2 and PASM2 examples, and a "where you'd use this" framing, with hardware-grounded coverage of the details that bite: init ordering, IN-flag handshakes, data justification, and measurement math. Reference appendices provide a task-oriented intent index, the full P\_ constant tables, a formulas reference, mode-comparison charts, a troubleshooting guide, a complete 32-mode register reference, and FPGA board differences. Includes a downloadable library of 15 compile-clean Spin2 example programs that run on a bare P2 board.
