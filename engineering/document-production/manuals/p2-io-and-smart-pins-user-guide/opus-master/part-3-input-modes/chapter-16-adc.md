# Chapter 16: ADC (Analog Input) {#ch16}

This chapter covers the P2's analog-to-digital conversion capabilities using smart pin modes P_ADC (%11000), P_ADC_EXT (%11001), and P_ADC_SCOPE (%11010). Topics include internal/external clocking, SINC filtering, gain settings, and triggered acquisition.


## 16.1 ADC Architecture

### Overview

The P2 includes a sigma-delta ADC on every I/O pin. Unlike traditional SAR or flash ADCs, sigma-delta ADCs oversample a single bit and use digital filtering to achieve multi-bit resolution. The smart pin modes provide hardware filtering with optional software post-processing.

```{=latex}
\DiagAdcChain
```

### ADC Modes

| Mode | Constant | Description |
|------|----------|-------------|
| %11000 | P_ADC | Internal clock ADC with filtering |
| %11001 | P_ADC_EXT | External clock ADC for delta-sigma integration |
| %11010 | P_ADC_SCOPE | Triggered oscilloscope-style capture |

### Pin Configuration

ADC operation requires specific pin mode bits. Set P[12:10] = %100 in the WRPIN value:

```{=latex}
\DiagAdcEnableField
```


## 16.2 ADC Input Modes

### Input Configuration Options

| Constant | P[9:7] | Role / Behavior |
|----------|----------|-------------|
| P_ADC_GIO | %000 | Internal **ground reference** — a calibration source, not a signal input |
| P_ADC_VIO | %001 | Internal **supply reference** — a calibration source, not a signal input |
| P_ADC_FLOAT | %010 | ADC input left floating — reads the ADC's own bias point; not a signal input |
| P_ADC_1X | %011 | Pin, unity gain — covers the whole supply rail (0 V to VIO) |
| P_ADC_3X | %100 | Pin, 3.16x gain (window below) |
| P_ADC_10X | %101 | Pin, 10x gain (window below) |
| P_ADC_30X | %110 | Pin, 31.6x gain (window below) |
| P_ADC_100X | %111 | Pin, 100x gain (window below) |

> **Gain modes measure *around* the ADC's mid-supply bias point (~VIO/2) — not up from ground.** A higher gain narrows the measurable window *symmetrically about mid-supply*; it does not rescale a 0 V-referenced range. A ground-referenced small signal (a 0-100 mV sensor sitting near 0 V) cannot be read directly by a gain mode — bias it to mid-supply first, or read it with P_ADC_1X and the ratiometric reference method in §16.3.

The per-gain input windows below were **measured on P2 hardware** (one sample; the on-chip DAC driven through a pin-to-pin loopback into the ADC). Every gain centers on ~VIO/2, and the windows narrow ~3.16x per gain step. Treat them as **representative** — the exact endpoints vary part-to-part and with VIO and temperature, so calibrate for absolute work.

| Mode | Gain | Input window (measured, VIO ~3.3 V) |
|------|------|-------------------------------------|
| P_ADC_1X | 1x | 0-3.3 V (full rail) |
| P_ADC_3X | 3.16x | ~0.9-2.4 V |
| P_ADC_10X | 10x | ~1.4-1.9 V |
| P_ADC_30X | 31.6x | ~1.57-1.71 V |
| P_ADC_100X | 100x | ~1.61-1.66 V |

### Choosing an Input Mode

**P_ADC_1X (unity-gain pin read):**

- The general-purpose mode for reading a voltage on a pin
- Covers the whole supply rail (0 V to VIO)
- Ground does not read as 0, nor VIO as full scale: both fall inside the numeric range, by an amount that differs from pin to pin (§16.3)
- Best for pots and sensors that swing across the rail

**P_ADC_GIO / P_ADC_VIO (calibration references):**

- Not signal inputs — they read the chip's own internal ground and supply references
- Used to calibrate a pin reading against known endpoints (ratiometric method, §16.3)

**P_ADC_FLOAT (bias-point reading):**

- Not a signal input — it disconnects the ADC from the pin and reads where the ADC settles by itself
- Useful for finding the ADC's bias point

**P_ADC_3X through P_ADC_100X (gain modes):**

- Increase sensitivity to small signals *centered on the ADC's mid-supply bias point*
- Higher gain = a narrower measurable window about mid-supply (not a smaller 0-referenced range)
- A ground-referenced small signal must be biased to mid-supply first (or read with P_ADC_1X ratiometrically, §16.3)

**Example: Gain Selection**
```spin2
' Gain modes measure about mid-supply (~VIO/2), not up from 0V.
' A ground-referenced 0-100mV sensor must be biased to mid-supply first,
' or read with P_ADC_1X ratiometrically (Section 16.3).
WRPIN(pin, P_ADC_30X | P_ADC)   ' 31.6x sensitivity about mid-supply
```


## 16.3 Mode %11000: P_ADC (Internal Clock)

### Operation

Samples the analog input at the system clock rate and applies SINC filtering to produce multi-bit samples. The filter type and sample period determine resolution and update rate.

### X Register Configuration

```layout
X[5:4]: Filter mode
X[3:0]: Sample period = 2^(X[3:0]) clocks
```

**Filter Modes:**

| X[5:4] | Mode | Description |
|--------|------|-------------|
| %00 | SINC2 Sampling | Complete conversion in hardware |
| %01 | SINC2 Filtering | Requires software difference computation |
| %10 | SINC3 Filtering | Requires software multi-stage difference |
| %11 | Bitstream Capture | Raw bits (LSB = oldest) |

### Resolution and Sample Rate

| X[3:0] | Sample Period | SINC2 Sample | SINC2 Filter | SINC3 Filter† | Bitstream |
|--------|---------------|--------------|--------------|---------------|-----------|
| %0001 | 2 clocks | 2 bits | - | - | 2 new bits |
| %0011 | 8 clocks | 4 bits | 4 bits | - | 8 new bits |
| %0101 | 32 clocks | 6 bits | 6 bits | 10 bits | 32 new bits |
| %0111 | 128 clocks | 8 bits | 8 bits | 14 bits | overflow |
| %1001 | 512 clocks | 10 bits | 10 bits | 18 bits | overflow |
| %1011 | 2048 clocks | 12 bits | 12 bits | overflow | overflow |
| %1101 | 8192 clocks | 14 bits | 14 bits | overflow | overflow |

*The bit figures above are **nominal resolution** — the width the decimation math produces — **not ENOB.** ENOB (Effective Number of Bits) is the effective resolution that is measured, after noise and distortion; on the P2 it is lower than these nominal figures and must be characterized on the target hardware (see §16.8 Accuracy Considerations).*

† **SINC3 Filter:** the higher SINC3 figures apply to fast-changing signals, where SINC3 doubles the resolution of simple bit-summing. At DC, SINC3 is only slightly better than SINC2 at the same sample period.

> **Beyond 14 bits — the instrumentation ceiling.** The SINC2 columns stop at 14 bits because that is the single-conversion SINC2 limit. Reaching further is possible by running SINC2 *filtering* mode fast and **summing many per-period differentials** over a long integration window (optionally with input gain ahead of it): each doubling of the accumulated sample count buys roughly another half-bit. This is a *mechanism*, not a guaranteed specification — and these are *nominal* resolutions, the bit-width the accumulation produces. The *effective* number of bits (ENOB) actually measured is lower still, because it accounts for noise and distortion; it depends on the board, the source impedance, the VIO supply, and temperature (see §16.8 Accuracy Considerations, and the ratiometric method later in this section). Any specific ENOB figure is a bench result for a *particular* rig, never a datasheet value.

### Sample Rate Calculation

```formula
sample_rate = sysclk / 2^(X[3:0])
```

At 200 MHz with X[3:0] = %0111 (128 clocks):
```formula
sample_rate = 200_000_000 / 128 = 1,562,500 samples/sec
```

### SINC2 Sampling Mode (%00)

**Advantages:**

- Complete conversion in hardware
- Just read RDPIN for latest sample

**Limit:** power-of-2 sample periods only

**Configuration:**
```spin2
CON
  _clkfreq = 200_000_000
  ADC_PIN = 24

PUB adc_init() | unsettled
  ' Configure ADC with 8-bit SINC2 sampling
  PINFLOAT(ADC_PIN)                           ' Reset smart pin
  WRPIN(ADC_PIN, P_ADC_1X | P_ADC)
  WXPIN(ADC_PIN, %00_0111)                    ' SINC2 sampling, 128 clocks
  PINH(ADC_PIN)                               ' Enable smart pin

  ' The first two samples after a start are not settled: discard them
  REPEAT 2
    REPEAT UNTIL PINREAD(ADC_PIN)
    unsettled := RDPIN(ADC_PIN)

PUB read_adc() : value
  value := RDPIN(ADC_PIN)                     ' Get latest sample
```

```{=latex}
\pagebreak[2]
```

IN rises as each sample completes. `read_adc()` returns the latest sample at once; a program that needs every sample once waits for IN before each RDPIN.

### SINC2 Filtering Mode (%01)

Requires software post-processing to compute the difference between consecutive accumulator readings.

**Configuration:**
```spin2
CON
  ACC_MASK = $7FF_FFFF                        ' Accumulators are 27 bits

VAR
  long last_acc

PUB sinc2_init() | unsettled
  PINFLOAT(ADC_PIN)
  WRPIN(ADC_PIN, P_ADC_1X | P_ADC)
  WXPIN(ADC_PIN, %01_0111)                    ' SINC2 filtering, 128 clocks
  PINH(ADC_PIN)
  REPEAT 2                                    ' Accurate from the third
    unsettled := sinc2_read()

PUB sinc2_read() : sample | acc
  REPEAT UNTIL PINREAD(ADC_PIN)               ' Wait for new sample
  acc := RDPIN(ADC_PIN)                       ' Get accumulator
  sample := ((acc - last_acc) & ACC_MASK) >> 6  ' Difference, 8 bits
  last_acc := acc                             ' Save for next time
```

The mask matters: the accumulators are 27 bits wide and roll over, and a 32-bit subtraction across a rollover gives a wrong value until the result is trimmed to 27 bits. The shift is LOG2(clocks per period) − 1, which is 6 for 128 clocks.

**PASM2 Implementation:**
```pasm2
              rdpin     x, #ADC_PIN           ' Get SINC2 accumulator
              shl       x, #5                 ' Prescale 27-bit to 32-bit
              sub       x, diff               ' Compute sample
              add       diff, x               ' Update diff value
              shr       x, #5+6               ' Undo prescale, then
                                              ' LOG2(128)-1 to 8 bits
              ' x now contains the sample
```

### SINC3 Filtering Mode (%10)

SINC3 provides better dynamic response than SINC2, doubling the nominal bit-count over simple bit-summing for fast-changing signals (at DC it is only slightly better than SINC2). Limited to 512 samples per period due to 27-bit accumulator.

**Post-processing:**
```pasm2
              rdpin     x, #ADC_PIN           ' Get SINC3 accumulator
              shl       x, #5                 ' Prescale to 32-bit
              sub       x, diff1              ' First difference
              add       diff1, x
              sub       x, diff2              ' Second difference
              add       diff2, x
              shr       x, #5+7               ' Undo prescale, then
                                              ' LOG2(128)
              ' x now contains the sample
```

> **Two things the post-processing must get right.**
>
> - **Warm-up.** The difference math depends on valid prior accumulator states, so the filter is only accurate **from the third sample for SINC2, and from the fifth sample for SINC3.** Discard the first two samples (SINC2) or the first four (SINC3) after starting.
> - **Normalization.** To right-justify the differenced result, apply a final right-shift sized to the sample period: `LOG2(clocks) - 1` bits for SINC2, `LOG2(clocks)` bits for SINC3 (128 clocks → 6 for SINC2, 7 for SINC3), plus 5 more when the value was prescaled with `SHL x,#5`. The shift tracks the sample period, so it changes whenever X changes.

> **Startup warm-up and source-switch flush are two different discards.** The warm-up above is a *one-time* settling of the differencing filter when the smart pin first starts. A **separate** discard applies every time the input source **changes** (for example GIO → VIO → pin in the instrumentation method below): switching the ADC's reference contaminates the **first 3 samples** — two for the SINC filter to decimate the step through, plus one for the analog front end to settle — so the **4th sample after a source switch is the first clean one.** A steady single-source reading pays only the startup warm-up, once; a method that rotates among sources pays the 3-sample flush on every switch.

### Bitstream Capture Mode (%11)

Captures raw ADC bitstream for custom processing algorithms.

```spin2
PUB bitstream_init()
  PINFLOAT(ADC_PIN)
  WRPIN(ADC_PIN, P_ADC_1X | P_ADC)
  WXPIN(ADC_PIN, %11_0101)                    ' Bitstream, 32 bits
  PINH(ADC_PIN)

PUB read_bitstream() : bits
  REPEAT UNTIL PINREAD(ADC_PIN)
  org
        rdpin   bits, #ADC_PIN                ' 32 bits, LSB = oldest
  end
```

The read uses inline PASM2 because the Spin2 RDPIN() method puts the C flag in bit 31, and C reads 0 in this mode: the newest of the 32 bits would be lost.

### Ratiometric Absolute-Voltage Instrumentation

The gain and filter modes above turn the pin reading into a *number*, but that number is relative to the ADC's own internal references — which themselves drift with supply and temperature. To recover an **absolute** voltage in microvolts, measure the pin against the chip's two internal references and scale ratiometrically. This is the foundation of single-pin instrumentation measurement on the P2; the complete, runnable builds live in the P2AN001 application note, so the sketch here stays minimal.

**Read all three sources.** The ADC input can be switched among the internal ground reference (`P_ADC_GIO`), the internal supply reference (`P_ADC_VIO`), and the external pin. Absolute voltage needs **all three**; `P_ADC_FLOAT` is no substitute for the two references, because the float point only *approximately* sits mid-supply. Read each reference from the same pin in turn, then place the pin between them:

```formula
uV = (pin − GIO) / (VIO − GIO) × VIO_in_uV
```

The last factor is the actual voltage of the pin group's VIO supply. The result can be no more accurate than that figure, so measure VIO with a meter and enter it in place of the nominal 3,300,000 µV.

```spin2
CON
  VIO_UV = 3_300_000                           ' Measured VIO, in uV

PUB read_microvolts() : uv | gio, vio, pin
  ' Read each reference from the same pin, in turn.
  gio := read_source(P_ADC_GIO)                ' internal ground reference
  vio := read_source(P_ADC_VIO)                ' internal supply reference
  pin := read_source(P_ADC_1X)                 ' the external pin
  ' Ratiometric: where does the pin sit between GIO and VIO?
  ' MULDIV64 keeps the (pin - gio) x VIO_UV product at 64 bits. It is
  ' unsigned, so a pin just below ground is held at 0.
  uv := MULDIV64((pin - gio) #> 0, VIO_UV, vio - gio)

PRI read_source(input_mode) : sample | acc, last
  PINFLOAT(ADC_PIN)                            ' Change source in reset
  WRPIN(ADC_PIN, input_mode | P_ADC)
  WXPIN(ADC_PIN, %01_1101)                     ' SINC2 filter, 8192 clocks
  PINH(ADC_PIN)
  ' Switching the source contaminates the first 3 samples; the 4th is
  ' the first clean one (see the source-switch flush note above).
  last := 0
  REPEAT 4
    REPEAT UNTIL PINREAD(ADC_PIN)
    acc    := RDPIN(ADC_PIN)
    sample := (acc - last) & $7FF_FFFF         ' 27-bit difference
    last   := acc
```

The samples are left unshifted. All three carry the same scale, so it cancels in the ratio.

**The references are local to the pin's power group.** The P2 powers its I/O pins in **isolated groups of four** — pins 0–3, 4–7, 8–11, …, 60–63 — and each group shares a single VIO/GIO supply pair (P2 datasheet, pin descriptions). When a pin's ADC selects `P_ADC_GIO` or `P_ADC_VIO`, it measures *its own group's* ground and supply rails. This is what makes the single-pin ratiometric reading work: pin, GIO, and VIO are all referenced to the same local domain and read by the same ADC, so the gain and offset drift the three readings share cancels out. The group shares its supply pins, not its calibration: each pin has its own ADC, so each pin is calibrated against its **own** GIO and VIO readings, never against a neighbor's. The grouping also carries a layout rule for multi-pin work (§16.6): pins tied together for one measurement should sit **within a single group**, so they share one supply domain — straddling a group boundary mixes supply domains and degrades the result.

**Handle the out-of-band cases.** Both edges of the formula are legitimate readings, not errors:

- **Below ground** (`pin < GIO`): `pin - GIO` is negative — the signal sits below the ground reference, or noise has put a reading near 0 V just under it. MULDIV64 takes unsigned values, so the code holds the difference at 0 first; a program that needs the negative value takes the sign off before the multiply and puts it back after.
- **Over-range** (`pin > VIO`): `pin - GIO` exceeds `VIO - GIO`, so `uv` exceeds `VIO_UV` — the signal is above the supply reference. Clamp or flag these as the application requires.

How close the absolute number lands depends on the front-end limits in §16.8 — most importantly the absolute-error floor, which no amount of averaging removes.


## 16.4 Mode %11001: P_ADC_EXT (External Clock)

### Purpose

For interfacing with external delta-sigma ADC chips. Samples A-input data on B-input rising edges, allowing the P2 to apply SINC filtering to external ADC bitstreams.

### Configuration

```spin2
CON
  DATA_PIN = 20                               ' A-input: ADC data
  CLOCK_PIN = 21                              ' B-input: ADC clock

PUB external_adc_init()
  ' External ADC with SINC2 sampling
  WRPIN(DATA_PIN, P_ADC_EXT | P_PLUS1_B)      ' Use next pin as clock
  WXPIN(DATA_PIN, %00_0111)                   ' SINC2, 8-bit
  PINH(DATA_PIN)
```

### Custom Sample Periods

Use WYPIN to override the power-of-2 period from X[3:0] with an arbitrary value in **Y[13:0]**:

> The WYPIN override only applies when **X[5:4] > %00** — i.e. in SINC2 Filtering, SINC3 Filtering, or Bitstream modes. In **SINC2 Sampling (X[5:4] = %00)** the period is fixed by X[3:0] and WYPIN has no effect, so a non-power-of-2 rate there requires one of the filtering modes instead.


```spin2
WRPIN(DATA_PIN, P_ADC_EXT | P_PLUS1_B)
WXPIN(DATA_PIN, %10_0111)                     ' SINC3 base
WYPIN(DATA_PIN, 320)                          ' Override: 320-clock period
PINH(DATA_PIN)
```

In P_ADC_EXT the period is counted in **B-input clocks**, so this example reports every 320 clocks of the external ADC, not every 320 system clocks. The same override works in P_ADC, where the period is in system clocks.

### Accumulator Limits

| Filter | Max Period | Why |
|--------|------------|-----|
| SINC2 | 11,585 clocks | 27-bit accumulator: 2^(27/2)^ |
| SINC3 | 512 clocks | 27-bit accumulator: 2^(27/3)^ |


## 16.5 Mode %11010: P_ADC_SCOPE (Triggered Capture)

### Purpose

Oscilloscope-style triggered acquisition for capturing signal events. Each scope pin is one channel: it computes a new 8-bit sample on every clock and checks its own hysteretic trigger.

### Up to Four Channels at Once

Any pin can run in scope mode by itself. The samples of up to four pins can also be read together, as one 32-bit value, through the SCOPE data pipe. The pipe carries a 4-pin block, so that block starts at a multiple of 4 (0, 4, 8, ..., 60).

```layout
Pin block starting at 28:
  Pin 28: Channel 0
  Pin 29: Channel 1
  Pin 30: Channel 2
  Pin 31: Channel 3
  (each channel has its own independent hysteretic trigger)
```

### Configuration

```spin2
CON
  SCOPE_BASE = 28                             ' Multiple of 4, for SETSCP
  SCOPE_PINS = SCOPE_BASE ADDPINS 3

PUB scope_init(trigger_config)
  ' Configure all 4 pins of the block for scope mode
  PINFLOAT(SCOPE_PINS)
  WRPIN(SCOPE_PINS, P_ADC_1X | P_ADC_SCOPE)
  WXPIN(SCOPE_PINS, trigger_config)
  PINH(SCOPE_PINS)
```

### X Register: Trigger Configuration

```layout
X[15:10]: B (trigger) value, compared with sample[7:2]
X[7:2]:   A (arm) value, compared with sample[7:2]
X[1:0]:   Filter: %00 = 68-tap Tukey, %01 = 45-tap Tukey, %1x = 28-tap Hann
```

> **What the filter buys — and its DC-range cost.** The `X[1:0]` selection applies a *windowed FIR* to the scope-mode bitstream — a 68- or 45-tap Tukey window, or a 28-tap Hann. A longer window rejects more noise but responds more slowly to a real edge. Note the ceiling: each captured sample is normalized to 8 bits, but the **actual DC dynamic range is only ~5–6 bits, depending on the filter length** — so treat the low bits as filter residue, not signal, when choosing the `A`/`B` trigger thresholds.

The trigger first arms, then fires, and the relation between A and B sets the direction:

| Relation | Arms when | Fires when | Triggers on |
|----------|-----------|------------|-------------|
| A > B | sample[7:2] ≥ A | sample[7:2] < B | Falling signal |
| A ≤ B | sample[7:2] < A | sample[7:2] ≥ B | Rising signal |

Firing raises IN, and the pin then waits to be armed again. Sampling does not start or stop with the trigger: a new sample is ready on every clock throughout. RDPIN returns the sample, with the armed state in C.

A and B are in units of 4 sample steps, and both must lie inside the range the pin actually reads. With P_ADC_1X a pin at ground reads near 46 and a pin at VIO near 215, not 0 and 255, so useful trigger values run from about 12 to 53. Outside that range the trigger may never fire.

### Reading Scope Data

```pasm2
              ' Enable the SCOPE data pipe (D[6]=1) and point it at the
              ' 4-pin block (D[5:2] = base pin) before reading it:
              setscp    #%0100_0000 | SCOPE_BASE
              getscp    combined           ' Read all 4 channels (32-bit)
              ' combined = [ch3][ch2][ch1][ch0], 8 bits each

              ' Or read individual pins:
              rdpin     ch0, #SCOPE_BASE
              rdpin     ch1, #SCOPE_BASE+1
              rdpin     ch2, #SCOPE_BASE+2
              rdpin     ch3, #SCOPE_BASE+3
```


## 16.6 Multi-Channel ADC

> **Power-domain layout.** The P2 powers its pins in isolated groups of four (§16.3) — pins 0–3, 4–7, …, 60–63, each group on its own VIO/GIO pair. This shapes multi-channel layout two ways: each pin's `P_ADC_GIO`/`P_ADC_VIO` references *its own* group, so an independent channel calibrated against its own references is self-consistent wherever it sits; but any pins tied to a *shared* node (as in a constant-impedance multi-pin instrument) must sit within one group to share a supply domain. The example below spans pins 16–23 — two full groups (16–19, 20–23) — which is fine because the channels are independent.

### Configuring Multiple Pins

Configure each pin individually:

```spin2
CON
  ADC_BASE = 16
  NUM_CHANNELS = 8

PUB multi_adc_init() | ch
  REPEAT ch FROM 0 TO NUM_CHANNELS-1
    PINFLOAT(ADC_BASE + ch)
    WRPIN(ADC_BASE + ch, P_ADC_1X | P_ADC)
    WXPIN(ADC_BASE + ch, %00_0111)            ' 8-bit SINC2
    PINH(ADC_BASE + ch)
  WAITMS(1)                                   ' First samples settle

PUB read_all_channels(ptr) | ch
  REPEAT ch FROM 0 TO NUM_CHANNELS-1
    LONG[ptr][ch] := RDPIN(ADC_BASE + ch)
```

### Simultaneous Configuration

Configure multiple pins with a single WRPIN using pin group encoding:

```pasm2
              ' Configure pins 16-23 simultaneously
              ' Pin group: bits [10:6] = additional pins (7)
              ' Base pin: bits [5:0] = starting pin (16)
              mov       pinaddr, #%00111_010000   ' 8 pins starting at 16
              dirl      pinaddr
              wrpin     adc_mode, pinaddr
              wxpin     #%00_0111, pinaddr
              dirh      pinaddr
```


## 16.7 Practical Examples

### Example 1: Simple Potentiometer Reading

```spin2
CON
  _clkfreq = 200_000_000
  POT_PIN = 24
  LED_BASE = 0                                ' 8 external LEDs, P0-P7

PUB main() | adc_value, i
  ' Initialize ADC - 8-bit, ~1.5 MHz sample rate
  WRPIN(POT_PIN, P_ADC_1X | P_ADC)
  WXPIN(POT_PIN, %00_0111)
  PINH(POT_PIN)
  WAITMS(1)                                   ' First samples settle

  ' Initialize LED outputs
  REPEAT i FROM 0 TO 7
    PINLOW(LED_BASE + i)

  REPEAT
    adc_value := RDPIN(POT_PIN)

    ' Display value on 8 LEDs
    REPEAT i FROM 0 TO 7
      IF adc_value.[i]
        PINHIGH(LED_BASE + i)
      ELSE
        PINLOW(LED_BASE + i)

    WAITMS(50)
```

### Example 2: Audio Sampling

```{.spin2 caption="ch16-adc-audio-capture.spin2"}
CON
  _clkfreq = 200_000_000
  AUDIO_PIN = 24                      ' Audio, biased to mid-supply
  SAMPLE_RATE = 44_100
  BUFFER_SIZE = 1_024

  SAMPLE_CLKS = _clkfreq / SAMPLE_RATE
  SINC2_FILTER = %01_1100             ' X: SINC2 filtering; Y then
                                      ' replaces the sample period
  ACC_MASK = $7FF_FFFF                ' Accumulators are 27 bits
  UNSETTLED = 2                       ' Accurate from the third one

VAR
  long audio_buffer[BUFFER_SIZE]

PUB main()
  start_adc()
  repeat
    capture_buffer()
    report_level()

PRI start_adc() | discard
  PINFLOAT(AUDIO_PIN)
  WRPIN(AUDIO_PIN, P_ADC_1X | P_ADC)
  WXPIN(AUDIO_PIN, SINC2_FILTER)
  WYPIN(AUDIO_PIN, SAMPLE_CLKS)
  PINHIGH(AUDIO_PIN)

  repeat UNSETTLED
    repeat until PINREAD(AUDIO_PIN)
    discard := RDPIN(AUDIO_PIN)

PRI capture_buffer() | index, last_acc, acc
  last_acc := RDPIN(AUDIO_PIN)

  repeat index from 0 to BUFFER_SIZE - 1
    repeat until PINREAD(AUDIO_PIN)
    acc := RDPIN(AUDIO_PIN)
    ' The difference runs up to SAMPLE_CLKS squared, so dividing by
    ' SAMPLE_CLKS leaves a sample of 0 to SAMPLE_CLKS
    audio_buffer[index] := ((acc - last_acc) & ACC_MASK) / SAMPLE_CLKS
    last_acc := acc

PRI report_level() | index, lowest, highest
  lowest := audio_buffer[0]
  highest := lowest
  repeat index from 1 to BUFFER_SIZE - 1
    lowest := lowest <# audio_buffer[index]
    highest := highest #> audio_buffer[index]
  DEBUG("Peak to peak: ", UDEC_(highest - lowest))
```

The program captures a buffer, reports its level, and starts the next buffer, so samples that arrive during the report are lost. Continuous capture needs a second buffer and another cog.

> **Feeding a microphone: bias the pin to mid-supply.** P_ADC_1X measures from ground to VIO, while an AC source such as an electret microphone swings both ways around its own zero. Couple it through a series capacitor to a pin that two equal resistors, one to VIO and one to ground, hold at mid-supply. `P_ADC_FLOAT` does not replace the resistors: it is a reading of the ADC's own bias point, not a pin input. For audio (AC, where only the changes matter) an approximate midpoint is enough; for absolute-voltage work use the ratiometric three-reference method in §16.3.

### Example 3: High-Resolution DC Measurement

```spin2
CON
  _clkfreq = 200_000_000
  SENSOR_PIN = 24

PUB measure_voltage() : millivolts | sample, last_acc, acc
  ' 14-bit resolution with SINC2 (8192 clocks)
  PINFLOAT(SENSOR_PIN)
  WRPIN(SENSOR_PIN, P_ADC_1X | P_ADC)
  WXPIN(SENSOR_PIN, %01_1101)                 ' SINC2 filter, 14-bit
  PINH(SENSOR_PIN)

  ' SINC2 filtering is accurate from the third sample, which is
  ' the difference between the second and third readings
  REPEAT 2
    REPEAT UNTIL PINREAD(SENSOR_PIN)
    last_acc := RDPIN(SENSOR_PIN)
  REPEAT UNTIL PINREAD(SENSOR_PIN)
  acc := RDPIN(SENSOR_PIN)

  ' 27-bit difference, then LOG2(8192) - 1 = 12 to leave 14 bits
  sample := ((acc - last_acc) & $7FF_FFFF) >> 12

  ' Rough estimate: treats 0 V as 0 and 3.3 V as 16384
  millivolts := (sample * 3300) / 16384
```

The millivolt figure is a rough estimate only, since a grounded pin does not read 0 and a pin at VIO does not read full scale. For a real voltage, use the same sample period with `read_microvolts()` from §16.3, which measures both ends of the range on the pin itself.

### Example 4: Small Signal with Gain

Gain modes raise sensitivity *around the ADC's mid-supply bias point* (~VIO/2), so
the small signal must sit near mid-supply — not at ground. A raw thermocouple (tens
of millivolts referenced to ground) needs a bias network to lift it to mid-supply,
or P_ADC_1X with the ratiometric reference method (§16.3); it cannot be read
directly by a gain mode. This example configures a gain mode for a signal already biased to mid-supply
and reads the filtered result. Converting that reading to volts needs the per-gain
input window, measured on P2 hardware in §16.2.

```spin2
CON
  _clkfreq = 200_000_000
  SIGNAL_PIN = 24                 ' small signal, biased to mid-supply

PUB read_small_signal() : sample
  WRPIN(SIGNAL_PIN, P_ADC_100X | P_ADC)       ' 100x about mid-supply
  WXPIN(SIGNAL_PIN, %00_1001)                 ' SINC2 sampling, 10-bit
  PINH(SIGNAL_PIN)

  WAITMS(1)                                   ' let filter stabilize

  sample := RDPIN(SIGNAL_PIN)                 ' filtered result
```

### Example 5: PASM2 ADC with Event Detection

```pasm2
CON
  _clkfreq = 200_000_000
  ADC_PIN = 24

DAT           org

              ' Initialize ADC
              dirl      #ADC_PIN
              wrpin     ##P_ADC_1X | P_ADC, #ADC_PIN
              wxpin     #%00_0111, #ADC_PIN   ' 8-bit SINC2
              dirh      #ADC_PIN

              ' Set up event detection for IN flag
              setse1    #%001<<6 + ADC_PIN    ' Event on IN rising edge

.loop
              waitse1                         ' Wait for sample ready
              rdpin     sample, #ADC_PIN      ' Read sample

              ' Process sample...
              cmp       sample, threshold wc   ' Compare to threshold
        if_c  call      #below_threshold
        if_nc call      #above_threshold

              jmp       #.loop

below_threshold
              ' Application-specific response
              ret

above_threshold
              ' Application-specific response
              ret

threshold     long      128                   ' Mid-scale threshold
sample        res       1
```


## 16.8 Accuracy Considerations

### Noise Sources

| Source | Effect | Mitigation |
|--------|--------|------------|
| Supply noise | Adds to conversion | Clean power supply, decoupling |
| Digital crosstalk | Couples into analog | Separate analog from digital |
| Input impedance | Source loading | Low-impedance source |
| Temperature | Offset drift | Periodic calibration |

### Hardware Limits

Some bounds come from the analog front end itself and **cannot be averaged away** — know them before promising absolute accuracy:

- **Finite input resistance.** Parallax does not specify the input resistance. A low-impedance source is affected little. A high-impedance source — or a large external series resistor — forms a divider with it that shifts the reading, and the gain ranges load the source more than 1× does. Buffer high-Z sources, or account for the divider.
- **Absolute-error floor.** A single pin's absolute error is small — a few millivolts (≤ ~9 mV measured on P2 silicon with the ratiometric method; representative, not a guaranteed spec). The internal references themselves differ from pin to pin, so each pin is calibrated against its own GIO and VIO readings, never another pin's. More averaging does not remove an offset. Where absolute accuracy matters, self-calibrate by driving the pin to each rail and measuring the result, or characterize the per-pin offset once.
- **Supply and temperature sensitivity.** The internal references track the VIO supply, so a noisy switch-mode VIO degrades precision — feed VIO from a clean LDO for instrumentation work. The GIO and VIO readings also drift with temperature; periodic re-referencing handles the slow drift.
- **Power-of-2 sample period.** In SINC2 sampling mode the period must be a power of two (`2^X[3:0]`) and cannot be freely dithered (§16.3, Resolution and Sample Rate).

### Improving Accuracy

**Averaging:**
```spin2
PUB averaged_reading(num_samples) : average | sum, i
  sum := 0
  REPEAT num_samples
    REPEAT UNTIL PINREAD(ADC_PIN)
    sum += RDPIN(ADC_PIN)
  average := sum / num_samples
```

**Oversampling for Extra Bits:**
Each 4× oversampling adds approximately 1 bit of resolution, provided the input carries enough noise to dither the reading across a code boundary — averaging a perfectly quiet input returns the same code every time and adds nothing. What this buys is resolution against *noise*; it does not move the absolute-error floor described above.

**Calibration:** where a known voltage is at hand, two readings on the pin itself fix both ends of the scale. The input has to be changed between them, so each is its own method.

```spin2
CON
  KNOWN_MV = 2_500                            ' The known voltage

VAR
  long zero_reading                           ' With the pin at ground
  long known_reading                          ' With KNOWN_MV applied

PUB calibrate_zero()
  ' Call with the input connected to ground
  zero_reading := averaged_reading(100)

PUB calibrate_known()
  ' Call with the input connected to KNOWN_MV
  known_reading := averaged_reading(100)

PUB calibrated_millivolts() : mv | above_zero
  above_zero := (averaged_reading(100) - zero_reading) #> 0
  mv := above_zero * KNOWN_MV / (known_reading - zero_reading)
```

### Resolution vs Speed Trade-off

| Resolution | Sample Period | Sample Rate at 200 MHz |
|------------|---------------|------------------------|
| 8 bits | 128 clocks | 1.56 MHz |
| 10 bits | 512 clocks | 390 kHz |
| 12 bits | 2048 clocks | 97.6 kHz |
| 14 bits | 8192 clocks | 24.4 kHz |


## 16.9 Quick Reference

### Mode Constants

| Constant | Mode | Description |
|----------|------|-------------|
| P_ADC | %11000 | Internal clock ADC |
| P_ADC_EXT | %11001 | External clock ADC |
| P_ADC_SCOPE | %11010 | Triggered scope capture |

### Input Mode Constants

| Constant | Function |
|----------|----------|
| P_ADC_GIO | Internal ground reference (calibration) |
| P_ADC_VIO | Internal supply reference (calibration) |
| P_ADC_FLOAT | ADC input floating: reads the ADC's bias point, not the pin |
| P_ADC_1X | Pin, unity gain — 0-3.3 V (full rail) |
| P_ADC_3X | Pin, 3.16x gain — window ~0.9-2.4 V (measured, about mid-supply) |
| P_ADC_10X | Pin, 10x gain — window ~1.4-1.9 V |
| P_ADC_30X | Pin, 31.6x gain — window ~1.57-1.71 V |
| P_ADC_100X | Pin, 100x gain — window ~1.61-1.66 V |

### Filter Mode Summary

| X[5:4] | Mode | Post-Processing |
|--------|------|-----------------|
| %00 | SINC2 Sampling | None (hardware complete) |
| %01 | SINC2 Filtering | Software difference |
| %10 | SINC3 Filtering | Software double difference |
| %11 | Bitstream | Custom processing |

### Sample Rate Formula

```formula
sample_rate = sysclk / 2^(X[3:0])
```

Or with WYPIN override:
```formula
sample_rate = sysclk / WYPIN_value
```

These hold for P_ADC. In P_ADC_EXT, replace `sysclk` with the rate of the external clock on the B input.

### Voltage Conversion

For P_ADC_1X, with the pin's own GIO and VIO readings (§16.3):
```formula
voltage = (sample − GIO) / (VIO − GIO) × VIO_voltage
```

`sample * 3300 / full_scale` gives a rough estimate only, because ground does not read 0 and VIO does not read full scale.


*This chapter covered analog-to-digital conversion. For serial reception, see Chapter 17. For USB, see Chapter 19.*
