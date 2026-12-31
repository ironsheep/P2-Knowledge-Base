# Chapter 8: Frequency Generation (NCO) {#ch8}

This chapter covers the two Numerically Controlled Oscillator (NCO) modes: **P_NCO_FREQ** (%00110) for precise frequency generation with a 50% average duty cycle, and **P_NCO_DUTY** (%00111) for output whose density of high time is set by one number.


## 8.1 NCO Concept

### What is an NCO?

A Numerically Controlled Oscillator generates precise frequencies by accumulating a phase value. On each clock (or base period), a frequency control word is added to a phase accumulator. When the accumulator overflows (or crosses a threshold), the output changes.

### P2 NCO Architecture

```{=latex}
\DiagNcoArch
```

### Key Properties

- **Frequency resolution**: the 32-bit phase accumulator gives a resolution of `sysclk / 2^32` — about 0.047 Hz at 200 MHz. Because it scales with the system clock, the resolution is finer at a lower sysclk and coarser at a higher one (e.g. ~0.023 Hz at 100 MHz, ~0.075 Hz at 320 MHz)
- **Phase coherence**: Multiple NCOs can be phase-locked via initial phase setting
- **Deterministic timing**: Hardware-based, independent of software execution


## 8.2 P_NCO_FREQ Mode (%00110)

### Function

P_NCO_FREQ generates a square wave at a precise frequency. The output reflects the MSB of the phase accumulator (Z[31]), which is high for half of the time on average. Edges fall only on base-period boundaries, so a single cycle can be one base period longer high than low, or the reverse.

### Configuration

| Register | Field | Purpose |
|----------|-------|---------|
| X[15:0] | Base period | Clock cycles between phase updates |
| X[31:16] | Initial phase | Written to Z[31:16] on WXPIN |
| Y[31:0] | Frequency control | Added to Z each base period |
| Z[31:0] | Phase accumulator | Z[31] drives output |

### Output Behavior

On each base period (every X[15:0] clocks):

1. Y is added to Z
2. Output = Z[31]
3. If Z overflows, IN is raised

The output toggles when Z[31] changes, creating a square wave.

Writing **Y = 0** produces no output: with nothing added to Z each period, Z[31] never changes and the pin holds static. A free-running waveform requires a non-zero Y.

### Frequency Formula

```formula
frequency = (Y × sysclk) / (X[15:0] × 2³²)
```

The formula holds for Y up to $7FFF_FFFF.

For X[15:0] = 1 (maximum update rate):
```formula
frequency = (Y × sysclk) / 2³²
```

Solving for Y:
```formula
Y = (frequency × 2³²) / sysclk
```

### Worked Examples

**Example 1: 1 kHz at 200 MHz sysclk**
```formula
Y = (1000 × 4,294,967,296) / 200,000,000
Y = 4,294,967,296,000 / 200,000,000
Y = 21,474 (21,474.8, fraction dropped)
```

**Example 2: 44.1 kHz (audio sample rate) at 200 MHz**
```formula
Y = (44100 × 4,294,967,296) / 200,000,000
Y = 189,408,057,753,600 / 200,000,000
Y = 947,040
```

**Example 3: 1 MHz at 200 MHz**
```formula
Y = (1,000,000 × 4,294,967,296) / 200,000,000
Y = 21,474,836
```

### Configuration Sequence

`FRAC` computes `(operand1 * 2^32) / operand2` using a 64-bit intermediate and drops the fraction — here it scales the desired frequency into the NCO's Y word. The Y values in this chapter are the ones `FRAC` gives.

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  NCO_PIN = 10

PUB main()
  nco_frequency(1_000)                    ' 1 kHz
  repeat                                  ' Keep the pin enabled

PUB nco_frequency(freq_hz) | y_value
  ' Calculate Y for desired frequency
  y_value := freq_hz FRAC _clkfreq

  PINFLOAT(NCO_PIN)
  WRPIN(NCO_PIN, P_NCO_FREQ | P_OE)
  WXPIN(NCO_PIN, 1)                       ' Base period = 1 clock
  WYPIN(NCO_PIN, y_value)
  PINLOW(NCO_PIN)
```

**PASM2:**
```pasm2
              dirl      #NCO_PIN
              wrpin     ##(P_NCO_FREQ | P_OE), #NCO_PIN
              wxpin     #1, #NCO_PIN              ' Base period = 1
              wypin     freq_y, #NCO_PIN          ' Frequency value
              drvl      #NCO_PIN
```

### Resolution vs Update Rate Tradeoff

The output edge can only move on a base-period boundary, and the frequency step is `sysclk / (X[15:0] * 2^32)`. So raising X[15:0] above 1 lowers the update rate and the maximum output frequency, and increases output-edge jitter (edges snap to a coarser grid) — but it makes the frequency step finer:

| X[15:0] | Updates/sec at 200 MHz | Effect |
|---------|------------------------|--------|
| 1 | 200,000,000 | Widest range & highest update rate; least jitter |
| 10 | 20,000,000 | Finer frequency step; more edge jitter |
| 100 | 2,000,000 | Finest frequency step; lowest max frequency |

For most applications, X[15:0] = 1 is the right choice — it gives the widest output-frequency range, the highest update rate, and the least edge jitter. Use X[15:0] > 1 only where a finer frequency step at low output frequencies is required.


## 8.3 P_NCO_DUTY Mode (%00111)

### Function

P_NCO_DUTY sets the density of an output's high time. The output reflects the phase accumulator overflow state: one base period high for each overflow. This is pulse density, not fixed-period PWM. Y sets the duty and the pulse rate together, and neither can be chosen without the other. For a fixed period with adjustable duty, use the PWM modes (Chapter 9).

### Key Difference from P_NCO_FREQ

| Mode | Output Based On | Duty Cycle |
|------|-----------------|------------|
| P_NCO_FREQ | Z[31] | 50% on average |
| P_NCO_DUTY | Z overflow | Y / 2³², as pulse density |

### Duty Cycle Control

In P_NCO_DUTY, Y sets the duty cycle directly — the accumulator (Z) is incremented by Y each base period, and the output is high for one base period on every overflow, so the fraction of high time is Y / 2³²:

- Larger Y values → Higher duty cycle
- Smaller Y values → Lower duty cycle

**Example:**
```formula
Y = $8000_0000 → 50% duty cycle
Y = $4000_0000 → 25% duty cycle
Y = $C000_0000 → 75% duty cycle
```

### Configuration

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  NCO_PIN = 10

PUB main()
  nco_duty(25)                            ' High 25% of the time
  repeat                                  ' Keep the pin enabled

PUB nco_duty(duty_percent) | y_value
  ' duty_percent is 0 to 99: 100 FRAC 100 does not fit in 32 bits.
  ' In NCO_DUTY, Y sets the duty cycle directly: duty = Y / 2^32.
  ' (Base period is 1 clock, so Z accumulates Y every clock.)
  y_value := duty_percent FRAC 100        ' 50->$8000_0000, 25->$4000_0000

  PINFLOAT(NCO_PIN)
  WRPIN(NCO_PIN, P_NCO_DUTY | P_OE)
  WXPIN(NCO_PIN, 1)
  WYPIN(NCO_PIN, y_value)
  PINLOW(NCO_PIN)
```

### Worked Example: Fixed Pulse Width, Variable Period

Because the output is high for exactly one base period on each overflow, P_NCO_DUTY is also a clean way to produce a **fixed-width pulse at an adjustable period** — X sets the pulse width, Y sets the period.

Suppose Fclk = 25 MHz and the goal is a 1 µs pulse repeating every 18 µs:

- Base period X = 25 clocks (= 1 µs at 25 MHz) — the high time is one base period, so 1 µs.
- The pin overflows (emits a pulse) once every 18 base periods (18 µs), so Y = 2³² / 18.

```formula
X = Fclk × t_pulse           = 25 MHz × 1 µs  = 25
Y = 2³² × t_pulse / t_period = 2³² × 1 / 18   = 238,609,294 ($0E38_E38E)
```


```{=latex}
\needspace{13\baselineskip}
```

## 8.4 Phase Synchronization

### Setting Initial Phase

X[31:16] sets the initial phase when WXPIN is executed:

```spin2
' Phase offset in 16-bit units (0 = 0°, 32768 = 180°, 65535 = ~360°)
phase_offset := 32768                     ' 180° offset
WXPIN(pin, 1 | (phase_offset << 16))
```

### Multi-Pin Phase Lock

For phase-locked outputs, such as three square waves a third of a cycle apart:

```{.spin2 caption="ch08-three-phase-nco.spin2"}
CON
  _clkfreq = 200_000_000
  PHASE_A = 10                        ' Three pins in a row
  PHASE_B = 11
  PHASE_C = 12
  ALL_PHASES = PHASE_A ADDPINS 2      ' PHASE_A and the next two
  FREQ_HZ = 1000

  BASE_PERIOD = 1                     ' X[15:0]: add Y every clock
  FULL_CYCLE = 65_536                 ' X[31:16] units in 360 deg
  X_0_DEG = BASE_PERIOD
  X_120_DEG = (FULL_CYCLE / 3) << 16 | BASE_PERIOD
  X_240_DEG = (FULL_CYCLE * 2 / 3) << 16 | BASE_PERIOD

PUB main() | y_val
  y_val := FREQ_HZ FRAC _clkfreq

  PINFLOAT(ALL_PHASES)                ' Hold all three in reset
  WRPIN(ALL_PHASES, P_NCO_FREQ | P_OE)

  WXPIN(PHASE_A, X_0_DEG)
  WXPIN(PHASE_B, X_120_DEG)
  WXPIN(PHASE_C, X_240_DEG)

  WYPIN(ALL_PHASES, y_val)            ' Same frequency for all
  PINLOW(ALL_PHASES)                  ' Enable all three at once
  repeat                              ' Keep the pins enabled
```

### Phase Coherence

When multiple NCOs use the same Y value and are enabled simultaneously:

- They maintain constant phase relationship
- Phase offset is set by X[31:16] at configuration
- No drift between channels


## 8.5 Analog Output with DAC

### NCO + DAC for Sine Wave Approximation

An NCO can switch the resistor DAC between two levels (with an external RC filter) for filtered-sine output — see §10.5.

### Direct DAC Control

For true analog waveform generation, use the DAC modes with software updates (see Chapter 10) rather than NCO modes.


## 8.6 Frequency Accuracy Analysis

### Maximum Frequency

Output frequency approaches sysclk / 2 (the Nyquist limit) as Y nears $7FFF_FFFF, with X[15:0] = 1:
```formula
At 200 MHz: max frequency ≈ 100 MHz
```

### Minimum Frequency

Minimum frequency with X[15:0] = 1:
```formula
min_freq = sysclk / 2³²
At 200 MHz: min_freq ≈ 0.047 Hz
```

### Frequency Error

Frequency error depends on the fractional part of Y:

```formula
Actual frequency = (whole part of Y) × sysclk / 2³²
Error = |target - actual| / target × 100%
```

**Example: 1 kHz target at 200 MHz**
```formula
Y_exact = 21474.83648
Y from FRAC = 21474
Actual freq = 21474 × 200,000,000 / 4,294,967,296 = 999.961 Hz
Error = 0.0039%
```

The nearest whole Y, 21,475, would give 1000.0076 Hz, an error of 0.00076%.

::: caution
**The average frequency is exact for the Y in use; individual periods are not.** Dropping the fraction of Y affects only the long-term *average* — the integer accumulator still quantizes each cycle to a whole number of base periods, and the leftover fraction accumulates and occasionally lengthens (or shortens) one period by a single base period. For the fixed-pulse example in §8.3 (Y = 2³²/18, true value 238,609,294.222), the average period is 18 µs, but the dropped .222 surfaces as a rare ~19 µs period roughly every 1,073 s. Invisible for most timing; for jitter-sensitive work (precise pulse trains, sampling clocks) budget for it, or choose X/Y so the fraction is zero.
:::

### Frequency Resolution Table

| sysclk | Resolution (X=1) |
|--------|------------------|
| 100 MHz | 0.0233 Hz |
| 180 MHz | 0.0419 Hz |
| 250 MHz | 0.0582 Hz |
| 350 MHz | 0.0815 Hz |


## 8.7 Worked Examples

### Example 1: Audio Tone Generator

```spin2
CON
  _clkfreq = 200_000_000
  SPEAKER_PIN = 18                        ' To an amplifier input

PUB main()
  play_scale()

PUB play_tone(frequency, duration_ms) | y_val
  y_val := frequency FRAC _clkfreq

  PINFLOAT(SPEAKER_PIN)
  WRPIN(SPEAKER_PIN, P_NCO_FREQ | P_OE)
  WXPIN(SPEAKER_PIN, 1)
  WYPIN(SPEAKER_PIN, y_val)
  PINLOW(SPEAKER_PIN)

  WAITMS(duration_ms)

  PINFLOAT(SPEAKER_PIN)                   ' Stop tone

PUB play_scale()
  play_tone(262, 500)                     ' C4
  play_tone(294, 500)                     ' D4
  play_tone(330, 500)                     ' E4
  play_tone(349, 500)                     ' F4
  play_tone(392, 500)                     ' G4
  play_tone(440, 500)                     ' A4
  play_tone(494, 500)                     ' B4
  play_tone(523, 500)                     ' C5
```

### Example 2: Variable Frequency Clock

```spin2
CON
  _clkfreq = 200_000_000
  CLK_PIN = 20

PUB main()
  setup_clock(1_000_000)                  ' Start at 1 MHz
  WAITMS(1_000)
  set_frequency(2_000_000)                ' Change to 2 MHz
  repeat                                  ' Keep the pin enabled

PUB setup_clock(initial_freq)
  PINFLOAT(CLK_PIN)
  WRPIN(CLK_PIN, P_NCO_FREQ | P_OE)
  WXPIN(CLK_PIN, 1)
  set_frequency(initial_freq)
  PINLOW(CLK_PIN)

PUB set_frequency(new_freq)
  WYPIN(CLK_PIN, new_freq FRAC _clkfreq)  ' Works on the fly
```

### Example 3: PASM2 Frequency Sweep

```pasm2
CON
  _clkfreq = 200_000_000
  NCO_PIN = 10

DAT           org

' Setup NCO at 1 kHz
              dirl      #NCO_PIN
              wrpin     ##(P_NCO_FREQ | P_OE), #NCO_PIN
              wxpin     #1, #NCO_PIN
              wypin     y_start, #NCO_PIN
              drvl      #NCO_PIN

' Sweep frequency upward
              mov       y_current, y_start       ' Begin sweep at 1 kHz
sweep_loop
              add       y_current, y_step
              wypin     y_current, #NCO_PIN
              waitx     sweep_delay
              cmp       y_current, y_end wc
        if_c  jmp       #sweep_loop
              
              jmp       #$

y_start       long      21474             ' 1 kHz
y_end         long      214748            ' 10 kHz
y_step        long      215               ' ~10 Hz step
y_current     long      0
sweep_delay   long      2_000_000         ' 10 ms between steps
```


## 8.8 Quick Reference

### P_NCO_FREQ Configuration

| Parameter | Register | Formula |
|-----------|----------|---------|
| Base period | X[15:0] | 1 for widest range & update rate |
| Initial phase | X[31:16] | 0-65535 (0°-360°) |
| Frequency | Y | (freq × 2³²) / sysclk |

### P_NCO_DUTY Configuration

| Parameter | Register | Formula |
|-----------|----------|---------|
| Base period | X[15:0] | 1 for widest range & update rate |
| Initial phase | X[31:16] | 0-65535 (0°-360°) |
| Duty (pulse density) | Y | duty × 2³² |

### Common Y Values at 200 MHz

| Frequency | Y Value |
|-----------|---------|
| 100 Hz | 2,147 |
| 1 kHz | 21,474 |
| 10 kHz | 214,748 |
| 100 kHz | 2,147,483 |
| 1 MHz | 21,474,836 |
| 10 MHz | 214,748,364 |

### Reset State

Both modes when DIR=0:

- IN = low
- Output = low
- Z[15:0] = 0; Z[31:16] keeps its value

To restart at a known phase, write X[31:16] with WXPIN before raising DIR.


*This chapter covered NCO-based frequency generation. For PWM output with variable duty cycle, see Chapter 9. For DAC analog output, see Chapter 10.*
