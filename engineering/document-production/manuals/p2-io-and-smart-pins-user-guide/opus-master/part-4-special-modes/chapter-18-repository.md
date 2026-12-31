# Chapter 18: Repository — Inter-Cog Data Sharing {#ch18}

This chapter covers the repository modes (%00001-%00011) that serve dual purposes: inter-cog data sharing via the long repository function, and DAC output — pseudo-random noise (%00001) or 16-bit dithered output (%00010/%00011). Any number of cogs may read the repository with RQPIN at the same moment. Instructions that write to or acknowledge the pin have no hardware arbitration, so cogs must not issue them on one pin at the same time.


## 18.1 Repository Concept

### Dual-Purpose Modes

Modes %00001-%00011 behave differently based on pin configuration:

| Condition | Function |
|-----------|----------|
| NOT DAC_MODE | 32-bit long repository |
| DAC_MODE (M[12:10]=%101) | DAC output: noise (%00001) or 16-bit dithered (%00010/%00011) |

### Repository Function

When not configured for DAC output, these modes create a shared data register:

- **WXPIN** writes a 32-bit long to the repository
- **RDPIN/RQPIN** reads the stored long
- **IN flag** indicates when new data has been written

This enables lock-free data sharing between cogs through dedicated pin hardware.

### Mode Variants

| Mode | Constant | Repository | DAC Function |
|------|----------|------------|--------------|
| %00001 | P_REPOSITORY | Yes | Noise output |
| %00010 | P_DAC_DITHER_RND | Yes | PRNG-dithered 16-bit |
| %00011 | P_DAC_DITHER_PWM | Yes | PWM-dithered 16-bit |


## 18.2 Long Repository (Non-DAC Mode)

### Purpose

The repository provides a shared 32-bit communication register between cogs. Each repository read and write is an atomic 32-bit operation, as a read or write of a single aligned long in hub RAM also is. What the repository adds is the IN flag, raised on every write.

Concurrent reads with RQPIN never conflict. WRPIN, WXPIN, WYPIN, RDPIN and AKPIN are different: cogs that execute any of these on the same smart pin must do so at different times, because their bus data would otherwise be combined. The simplest arrangement is one cog that writes, and readers that use only RQPIN.

### Operation

```{=latex}
\DiagRepository
```

### Configuration

```spin2
CON
  REPO_PIN = 24

PUB setup_repository()
  PINFLOAT(REPO_PIN)                            ' Reset
  WRPIN(REPO_PIN, P_REPOSITORY)                 ' Mode %00001
  PINH(REPO_PIN)                                ' Enable

PUB write_value(value)
  WXPIN(REPO_PIN, value)                        ' Store 32-bit value

PUB read_value() : value
  value := RQPIN(REPO_PIN)                      ' Read without clearing IN
```

The pin has to be enabled before the first write: while DIR is low, WXPIN is ignored. The repository then holds whatever was last stored, and disabling the pin does not reliably clear it. A reader that must not act on an old value waits for IN to rise once after the enable.

### PASM2 Repository Access

```pasm2
DAT           org

              ' Configure repository
              dirl      #REPO_PIN
              wrpin     ##P_REPOSITORY, #REPO_PIN
              dirh      #REPO_PIN

              ' Write value
              wxpin     ##$DEADBEEF, #REPO_PIN  ' Store value

              ' Read value
              rqpin     data, #REPO_PIN         ' Get stored value

data          res       1
```

### Multi-Cog Sharing

**Writer cog:**
```spin2
PUB sensor_cog() | reading
  setup_repository()

  REPEAT
    reading := read_sensor()
    WXPIN(REPO_PIN, reading)                    ' Share with other Cogs
    WAITMS(10)
```

**Reader cogs:**
```spin2
PUB display_cog()
  REPEAT
    ' RQPIN never acknowledges, so it never clears IN — PINREAD would
    ' stay high after the first write and cannot flag "new" data here.
    ' Just read the latest value each pass. RDPIN would clear IN for
    ' every reader, and could clash with the writer's WXPIN.
    display_value(RQPIN(REPO_PIN))
    WAITMS(100)

PUB logger_cog()
  REPEAT
    log_value(RQPIN(REPO_PIN))                  ' Read current value
    WAITMS(1000)
```


## 18.3 Mode %00001: DAC Noise

### Purpose

When configured for DAC output, mode %00001 generates pseudo-random noise on the 8-bit DAC. Each pin produces a unique random pattern.

`P_REPOSITORY` and `P_DAC_NOISE` name the same %00001 mode. The DAC_MODE bits — `M[12:10]` = `%101` — decide whether the pin acts as a long repository or a noise DAC.

### Configuration

```spin2
CON
  NOISE_PIN = 20

PUB setup_noise_dac()
  ' M[12:10] = %101 enables DAC output
  WRPIN(NOISE_PIN, P_DAC_NOISE | P_DAC_124R_3V | P_OE)
  WXPIN(NOISE_PIN, 0)        ' Max sample period (65,536 clocks; low power)
  PINH(NOISE_PIN)
```

### X Register: Sample Period

| X[15:0] | Behavior |
|---------|----------|
| 0 | 65,536 clocks (longest sample period) |
| N | IN raised every N clocks |

**Note:** The DAC outputs noise continuously regardless of sample period. The sample period only affects when IN is raised.

> **Why `X[15:0] = 0` is the low-power setting.** Where no sample period is needed at all, `0` selects the longest possible window (65,536 clocks). Maximizing this *unused* sample period **reduces switching power** — so `0` is the right choice for a free-running noise source whose `IN` cadence is never read, as the examples here use.

### Voltage Range

The noise spans the full scale of the selected DAC range. See Chapter 10 §10.2 for the resistor-DAC voltage options.

### Example: White Noise Generator

```spin2
CON
  _clkfreq = 200_000_000
  AUDIO_PIN = 20

PUB white_noise()
  ' Configure for 3.3V peak noise output
  WRPIN(AUDIO_PIN, P_DAC_NOISE | P_DAC_124R_3V | P_OE)
  WXPIN(AUDIO_PIN, 0)                           ' Max period (low power)
  PINH(AUDIO_PIN)

  ' Noise runs continuously - just wait
  REPEAT
    WAITMS(1000)
```


## 18.4 Mode %00010: DAC PRNG Dither

### Purpose

Provides 16-bit DAC resolution using pseudo-random dithering of the 8-bit DAC. The dithering randomly toggles between adjacent DAC levels to achieve higher effective resolution when averaged over time.

### Operation

- Y[15:0] sets the desired 16-bit output value, from 0 to $FF00; larger values are clipped to $FF00
- Hardware randomly dithers between adjacent 8-bit levels
- Averaging over time yields 16-bit effective resolution

> **The "16-bit" figure is nominal — a temporal-averaging ceiling, not sample-by-sample accuracy** (the hardware DAC is 8-bit). See Chapter 10 §10.4 for the full dithering-resolution treatment.

### Configuration

```spin2
CON
  DAC_PIN = 20

PUB setup_dither_dac() | mode
  mode := P_DAC_DITHER_RND | P_DAC_124R_3V | P_OE
  WRPIN(DAC_PIN, mode)
  WXPIN(DAC_PIN, 1)                             ' Update immediately
  PINH(DAC_PIN)

PUB set_voltage(value_16bit)
  WYPIN(DAC_PIN, value_16bit)                   ' 0 to $FF00
```

### X Register: Sample Period

| X[15:0] | Behavior |
|---------|----------|
| 1 | Update immediately (IN stays high) |
| N | Y captured every N clocks, IN raised |

For audio waveforms, set sample period to match sample rate:
```spin2
sample_period := _clkfreq / sample_rate
WXPIN(DAC_PIN, sample_period)
```

### Voltage Calculation

```formula
voltage = (Y[15:0] / 65536) × DAC_max_voltage
```

For P_DAC_124R_3V:
```formula
voltage = (Y[15:0] / 65536) × 3.3V
```

Y[15:0] stops at $FF00, the largest value the mode accepts.

### Example: 16-bit Audio DAC

```spin2
CON
  _clkfreq = 200_000_000
  DAC_PIN = 20
  SAMPLE_RATE = 44100

PUB audio_dac() | sample_period
  sample_period := _clkfreq / SAMPLE_RATE       ' ~4535 clocks

  ' Configure 16-bit dithered DAC
  WRPIN(DAC_PIN, P_DAC_DITHER_RND | P_DAC_124R_3V | P_OE)
  WXPIN(DAC_PIN, sample_period)
  PINH(DAC_PIN)

  ' Output audio samples
  REPEAT
    REPEAT UNTIL PINREAD(DAC_PIN)               ' Wait for sample period
    WYPIN(DAC_PIN, get_next_sample())

PRI get_next_sample() : sample
  ' Application-specific: return next 16-bit audio sample
  sample := $8000
```

### ADC Readback

[Rev C]{.silicon-note topic="DAC-dither ADC readback needs TT bit 0"} When OUT is high and TT bit 0 is set (`P_OE` sets it), the pin's ADC is enabled and RDPIN returns the 16-bit ADC accumulation (useful for measuring DAC loading). See Chapter 10 §10.6 for the ADC-feedback pattern.


## 18.5 Mode %00011: DAC PWM Dither

### Purpose

Provides 16-bit DAC resolution using PWM dithering. PWM dithering is more deterministic than PRNG dithering and provides better dynamic range, but introduces a fixed-frequency component.

### Operation

- Y[15:0] sets the desired 16-bit output value, from 0 to $FF00; larger values are clipped to $FF00
- Hardware PWM-dithers between adjacent 8-bit levels
- Sample period must be multiple of 256 for proper operation

### Key Difference from PRNG Dither

| Aspect | PRNG Dither (%00010) | PWM Dither (%00011) |
|--------|---------------------|---------------------|
| Transition pattern | Random | Deterministic |
| Transitions per 256 clocks | Up to one per clock | At most two |
| Noise floor | Higher | Lower |
| Spurious tones | None | One at Fclock/256 |
| Dynamic range | Good | Better (-48dB spur) |

The "at most two transitions per 256 clocks" is what gives PWM dither its lower noise floor and lower switching activity: where the PRNG mode can flip the DAC on any clock, the PWM mode confines all of a period's switching to two edges.

### Configuration

```spin2
CON
  DAC_PIN = 20

PUB setup_pwm_dither_dac() | mode, period
  mode := P_DAC_DITHER_PWM | P_DAC_124R_3V | P_OE

  ' Period MUST be multiple of 256
  period := 256 * 16                            ' 4096 clocks

  WRPIN(DAC_PIN, mode)
  WXPIN(DAC_PIN, period)
  PINH(DAC_PIN)
```

### Sample Period Constraint

**X[15:0] must have X[7:0] = 0** (multiple of 256):

| Period | Valid? | Notes |
|--------|--------|-------|
| 256 | Yes | Minimum (fast update) |
| 512 | Yes | |
| 4096 | Yes | 256 × 16 |
| 1000 | No | X[7:0] ≠ 0 |

### Example: High-Quality Audio

```spin2
CON
  _clkfreq = 200_000_000
  DAC_PIN = 20

PUB hq_audio_dac() | period
  ' Calculate period as multiple of 256
  ' At 48 kHz: period = 200_000_000 / 48000 = 4166.67
  ' Nearest 256 multiple: 4096 = 256 × 16
  period := 4096

  WRPIN(DAC_PIN, P_DAC_DITHER_PWM | P_DAC_124R_3V | P_OE)
  WXPIN(DAC_PIN, period)
  PINH(DAC_PIN)

  ' Actual sample rate: 200 MHz / 4096 = 48,828 Hz
  ' Close enough for most applications

  REPEAT
    REPEAT UNTIL PINREAD(DAC_PIN)
    WYPIN(DAC_PIN, get_next_sample())

PRI get_next_sample() : sample
  ' Application-specific: return next 16-bit audio sample
  sample := $8000
```


## 18.6 Comparison with Other Inter-Cog Mechanisms

### Hub RAM

| Aspect | Hub RAM | Repository |
|--------|---------|------------|
| Capacity | 512 KB | 32 bits per pin |
| Access | One aligned long is atomic; larger data needs a LOCK | Atomic |
| Speed | 9-16 clocks to read a long, 3-10 to write one | 1 instruction |
| Flexibility | High | Limited |
| Best for | Large data | Flags, status |

### LOCK Bits

| Aspect | LOCK Bits | Repository |
|--------|-----------|------------|
| Capacity | 16 locks total | 32 bits per pin |
| Function | Mutex only | Data + flag |
| Complexity | TRY/REL pattern | Read/Write |
| Best for | Critical sections | Data sharing |

### Repository Advantages

1. **Conflict-free reads**: Any number of cogs may RQPIN concurrently, no lock waits
2. **Atomic updates**: Each write replaces all 32 bits at once
3. **Flag included**: IN indicates new data
4. **Non-blocking reads**: RQPIN doesn't clear IN

### When to Use Repository

- Sharing single sensor reading across multiple cogs
- Status flags and state indicators
- Real-time data where latest value is sufficient
- Simple producer-consumer patterns


## 18.7 Application Examples

### Example 1: Shared Sensor Reading

```{.spin2 caption="ch18-repository-multicog.spin2"}
CON
  _clkfreq = 200_000_000
  REPO_PIN = 24                       ' Any unused pin
  READ_MS = 100                       ' Sensor cog's interval
  SHOW_MS = 500                       ' This cog's interval
  STACK_LONGS = 64

  BASE_TENTHS = 200                   ' Made-up readings, 20.0 to
  SPAN_TENTHS = 100                   ' 29.9 degrees, in tenths

VAR
  long sensor_stack[STACK_LONGS]

PUB main()
  ' Enable the repository first: until then a write is ignored
  PINFLOAT(REPO_PIN)
  WRPIN(REPO_PIN, P_REPOSITORY)
  PINHIGH(REPO_PIN)

  if COGSPIN(NEWCOG, sensor_cog(), @sensor_stack) < 0
    DEBUG("No free cog for the sensor")
  else
    show_readings()

PRI show_readings()
  repeat until PINREAD(REPO_PIN)      ' First reading has been stored
  repeat
    DEBUG("Tenths of a degree: ", SDEC_(RQPIN(REPO_PIN)))
    WAITMS(SHOW_MS)

PRI sensor_cog()
  repeat
    WXPIN(REPO_PIN, read_sensor())    ' Share the reading
    WAITMS(READ_MS)

PRI read_sensor() : tenths
  ' Stands in for a real sensor: replace with the code that reads it
  tenths := BASE_TENTHS + GETRND() +// SPAN_TENTHS
```

The main cog enables the pin before it starts the sensor cog, and waits for IN once so that it never shows a value from before the first reading. After that it uses only RQPIN, and the sensor cog is the only one that writes, so the two never access the pin's write bus at the same time.

### Example 2: Multi-Cog Status Flags

```spin2
CON
  STATUS_PIN = 24
  FLAG_RUNNING = $0001
  FLAG_ERROR = $0002
  FLAG_COMPLETE = $0004

PUB set_flag(flag)
  WXPIN(STATUS_PIN, RQPIN(STATUS_PIN) | flag)

PUB clear_flag(flag)
  WXPIN(STATUS_PIN, RQPIN(STATUS_PIN) & !flag)

PUB test_flag(flag) : set
  set := (RQPIN(STATUS_PIN) & flag) <> 0
```

> **Caution — set/clear-flag is a read-modify-write, not an atomic update.** `WXPIN(STATUS_PIN, RQPIN(STATUS_PIN) | flag)` reads, modifies, then writes back. The 32-bit *store* is atomic (§18.6), but the read-modify-write spanning those three steps is not: if two cogs each set a different flag at the same time, one update can be lost, and two WXPINs in the same moment can combine into a value neither cog wrote. This pattern is safe only when a **single cog owns all writes** to the repository. For multiple writers, guard the update with a lock or give each writer its own repository pin.

### Example 3: Stereo Audio with Dithered DAC

```spin2
CON
  _clkfreq = 200_000_000
  LEFT_PIN = 20
  RIGHT_PIN = 21
  SAMPLE_RATE = 44100

PUB stereo_audio() | period
  period := _clkfreq / SAMPLE_RATE

  ' Configure both channels for PRNG dithering
  WRPIN(LEFT_PIN, P_DAC_DITHER_RND | P_DAC_124R_3V | P_OE)
  WRPIN(RIGHT_PIN, P_DAC_DITHER_RND | P_DAC_124R_3V | P_OE)
  WXPIN(LEFT_PIN, period)
  WXPIN(RIGHT_PIN, period)
  PINH(LEFT_PIN)
  PINH(RIGHT_PIN)

  REPEAT
    REPEAT UNTIL PINREAD(LEFT_PIN)              ' Wait for sample time
    WYPIN(LEFT_PIN, get_left_sample())
    WYPIN(RIGHT_PIN, get_right_sample())

PRI get_left_sample() : sample
  ' Application-specific: return next 16-bit left-channel sample
  sample := $8000

PRI get_right_sample() : sample
  ' Application-specific: return next 16-bit right-channel sample
  sample := $8000
```

### Example 4: Function Generator with PWM DAC

```spin2
CON
  _clkfreq = 200_000_000
  DAC_PIN = 20

VAR
  word sine_table[256]

PUB function_generator(frequency) | period, phase, increment
  ' Build sine table ($0002 to $FEFE, inside the DAC's $FF00 limit)
  build_sine_table()

  ' Calculate DDS parameters: a full circle is 2^32 phase steps
  period := 4096                                ' Must be 256 x N
  increment := frequency FRAC (_clkfreq / period)

  WRPIN(DAC_PIN, P_DAC_DITHER_PWM | P_DAC_124R_3V | P_OE)
  WXPIN(DAC_PIN, period)
  PINH(DAC_PIN)

  phase := 0
  REPEAT
    REPEAT UNTIL PINREAD(DAC_PIN)
    WYPIN(DAC_PIN, sine_table[phase >> 24])     ' Top 8 bits index it
    phase += increment                          ' Wraps each cycle

PRI build_sine_table() | i
  ' One full sine cycle around $7F80, the middle of 0 to $FF00
  REPEAT i FROM 0 TO 255
    sine_table[i] := $7F80 + QSIN($7F7E, i << 24, 0)
```


## 18.8 Quick Reference

### Mode Constants

| Constant | Mode | Function (Non-DAC) | Function (DAC) |
|----------|------|-------------------|----------------|
| P_REPOSITORY | %00001 | 32-bit repository | Noise output |
| P_DAC_DITHER_RND | %00010 | 32-bit repository | PRNG-dithered 16-bit |
| P_DAC_DITHER_PWM | %00011 | 32-bit repository | PWM-dithered 16-bit |

### DAC Mode Enable

Add to WRPIN value: `P_DAC_xxxR_yV | P_OE`

- M[12:10] = %101 for DAC output
- `P_OE` sets the output-enable flag (drives the pin)

### Register Usage

**Repository Mode:**

| Register | Write | Read |
|----------|-------|------|
| X via WXPIN | Store value | - |
| Y | Not used | - |
| Z via RQPIN (or RDPIN to acknowledge) | - | Retrieve value |

**DAC Dither Modes:**

| Register | Function |
|----------|----------|
| X[15:0] | Sample period (PWM must be ×256) |
| Y[15:0] | 16-bit DAC value, 0 to $FF00 |
| Z | ADC readback (if OUT=1, TT bit 0 set) |

### Key Points

- **Repository**: WXPIN writes, RQPIN reads without clearing IN
- **Sharing**: any number of cogs may RQPIN at once; writes and acknowledges on one pin must come at different times
- **DAC Noise**: Random 8-bit values every clock
- **PRNG Dither**: Random toggle between adjacent levels
- **PWM Dither**: Deterministic dither, period must be ×256
- **DAC modes**: IN raised when sample period completes
- **Repository**: IN raised on each WXPIN write (no sample period)


*This chapter covered repository and dithered DAC modes. For USB host/device, see Chapter 19. For a complete mode reference, see Appendix F.*
