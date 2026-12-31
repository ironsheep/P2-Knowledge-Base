# Chapter 2: Enhanced Direct I/O — Low-Level Pin Modes {#ch2}

Enhanced Direct I/O extends basic pin control with configurable drive strength, input conditioning, and basic analog capabilities—all without entering smart pin modes. These features are configured via WRPIN using P_ constants with mode bits [5:1] = %00000 (`P_NORMAL`).

## 2.1 Overview

### What Enhanced Direct I/O Provides

While Chapter 1 covered the fundamental DIR/OUT/IN operations, Enhanced Direct I/O adds:

- **Drive Strength Selection**: 8 options for high-side drive, 8 options for low-side drive
- **Input Conditioning**: Logic level, Schmitt trigger, and comparator modes
- **Input Routing**: Select from local pin or adjacent pins (-3 to +3)
- **Basic Analog**: DAC output and ADC input without smart pin modes
- **Polarity Control**: Invert input or output signals

### Configuration Method

All Enhanced Direct I/O features are configured via WRPIN:

**Spin2:**
```spin2
WRPIN(pin, P_constant1 | P_constant2 | ...)
```

**PASM2:**
```pasm2
              wrpin     ##(P_constant1 | P_constant2), pin
```

### The P_ Constant Architecture

P_ constants are 32-bit values where specific bit fields control different aspects of pin behavior. The three fields most relevant to this section are lit below; the A/B input-routing fields in bits [31:21] and the always-0 bit 0 are shown muted only to keep the focus here. The A/B input-routing fields are themselves low-level Enhanced Direct I/O settings—they select which pins' states become the A and B inputs and how the two are combined (§2.4), and the resultant A drives the IN signal in non-smart-pin modes. The full field map appears in §4.2.

```{=latex}
\DiagPConstRulerEDIO
```

When mode bits [5:1] = %00000, the pin operates in P_NORMAL mode with enhanced characteristics from other bit fields.

## 2.2 Drive Strength

The P2 provides configurable drive strength for both high-side (driving to VIO) and low-side (driving to ground) independently. This enables open-drain configurations, current limiting, and power optimization.

Note what these constants are *not*: the P2 has no separate programmable pull-up or pull-down resistors. The resistive rungs below are drive strengths, and a drive strength is a property of driving — every one of them requires `DIR = 1` to do anything. The "pull-up" use cases in the tables are real, and they are how a pull is made on this chip, but each is a driven pin rather than a resistor switched onto a floating input.

### Drive-High Options

Select one drive-high constant. These control the high-side output driver.

| Constant | Bits[13:11] | Drive | Current/Impedance | Use Case |
|----------|-------------|-------|-------------------|----------|
| `P_HIGH_FAST` (default) | %000 | Fast CMOS | ~30mA / ~17Ω | Standard digital, LEDs |
| `P_HIGH_1K5` | %001 | Resistive | ~2mA / 1.5kΩ | Current limiting, protection |
| `P_HIGH_15K` | %010 | Resistive | ~200µA / 15kΩ | Pull-up (driven high) |
| `P_HIGH_150K` | %011 | Resistive | ~20µA / 150kΩ | Weak pull-up |
| `P_HIGH_1MA` | %100 | Current source | 1mA | Constant current |
| `P_HIGH_100UA` | %101 | Current source | 100µA | Low-power pull-up |
| `P_HIGH_10UA` | %110 | Current source | 10µA | Very low power |
| `P_HIGH_FLOAT` | %111 | Float | High-Z | Open-drain output |

### Drive-Low Options

Select one drive-low constant. These control the low-side output driver.

| Constant | Bits[10:8] | Drive | Current/Impedance | Use Case |
|----------|-------------|-------|-------------------|----------|
| `P_LOW_FAST` (default) | %000 | Fast CMOS | ~30mA / ~17Ω | Standard digital, LEDs |
| `P_LOW_1K5` | %001 | Resistive | ~2mA / 1.5kΩ | Current limiting |
| `P_LOW_15K` | %010 | Resistive | ~200µA / 15kΩ | Pull-down (driven low) |
| `P_LOW_150K` | %011 | Resistive | ~20µA / 150kΩ | Weak pull-down |
| `P_LOW_1MA` | %100 | Current sink | 1mA | Constant current |
| `P_LOW_100UA` | %101 | Current sink | 100µA | Low-power pull-down |
| `P_LOW_10UA` | %110 | Current sink | 10µA | Very low power |
| `P_LOW_FLOAT` | %111 | Float | High-Z | Totem-pole disable |

### Common Drive Configurations

Each line below is the **mode word** only — what `WRPIN` writes. A drive selection is a property of *driving*, so none of these does anything until `DIR` goes high; with `DIR` low the pin is a high-impedance input whatever the mode word says. For the pull-up case that means both bits: `DIR = 1` to enable the driver and `OUT = 1` to select the high side, which is what `PINHIGH()` (Spin2) and `DRVH` (PASM2) do in one step.

**Standard Digital (Default):**
```spin2
WRPIN(pin, P_HIGH_FAST | P_LOW_FAST)     ' Maximum drive both directions
```

**Open-Drain (I²C style):**
```spin2
WRPIN(pin, P_HIGH_FLOAT | P_LOW_FAST)  ' OUT=1 floats, OUT=0 drives low
```

**Open-Source:**
```spin2
WRPIN(pin, P_HIGH_FAST | P_LOW_FLOAT)  ' OUT=1 drives high, OUT=0 floats
```

**15kΩ Pull-Up:**
```spin2
WRPIN(pin, P_HIGH_15K)                   ' 15kΩ pull-up
PINHIGH(pin)                             ' DIR=1, OUT=1: pull now live
```

**Current-Limited Output:**
```spin2
WRPIN(pin, P_HIGH_1K5 | P_LOW_1K5)       ' ~2mA max in either direction
```

### Resistive vs Current Source

**Resistive modes** (1K5, 15K, 150K):

- Voltage-dependent current
- Current decreases as pin approaches target voltage
- Suitable for bus pull-ups/pull-downs
- Rise/fall time depends on load capacitance

**Current source modes** (1MA, 100UA, 10UA):

- Constant current regardless of voltage
- Useful for driving LEDs without external resistor
- Linear charging of capacitive loads
- More predictable timing

**Example - External LED without a resistor:**
```spin2
' 1mA current source - suitable for an LED wired pin to ground
WRPIN(led_pin, P_HIGH_1MA | P_LOW_FAST)
PINHIGH(led_pin)                          ' LED on at 1mA
```

## 2.3 Input Conditioning

Input conditioning selects how the pin's analog signal is converted to the digital IN bit.

### Logic-Level Modes

Standard digital input with selectable input source.

| Constant | Description |
|----------|-------------|
| `P_LOGIC_A` (default) | Logic level A → IN, output from OUT bit |
| `P_LOGIC_A_FB` | Logic level A → IN, output from feedback |
| `P_LOGIC_B_FB` | Logic level B → IN, output from feedback |

**Note:** "Feedback" routes the actual pin state (after driver) back to the output stage, useful for tri-state bus sensing.

### Schmitt Trigger Modes

Schmitt trigger input provides hysteresis, making the input more resistant to noise on slowly-changing signals.

| Constant | Description |
|----------|-------------|
| `P_SCHMITT_A` | Schmitt trigger A → IN, output from OUT |
| `P_SCHMITT_A_FB` | Schmitt trigger A → IN, output from feedback |
| `P_SCHMITT_B_FB` | Schmitt trigger B → IN, output from feedback |

**When to use Schmitt trigger:**

- Slow edge rates on input signals
- Noisy environments
- Mechanical switch debouncing (combined with software)
- Signals with long wiring

**Example - Schmitt trigger for button:**
```spin2
' Button from the pin to ground
WRPIN(button_pin, P_SCHMITT_A | P_HIGH_15K)
PINHIGH(button_pin)                       ' 15kΩ pull-up now live
```

### Comparator Modes

Pin-to-pin comparison for analog signal detection.

| Constant | Description |
|----------|-------------|
| `P_COMPARE_AB` | A > B → IN, output from OUT |
| `P_COMPARE_AB_FB` | A > B → IN, output from feedback |

**Use case:** Compare two analog voltages without ADC.

**Which pin is B:** In the modes above that name B, and in the B forms of the level comparison modes (§2.7), B is the pin's odd/even partner. The pin circuit connects to its own pin and to that one neighbor: P10 and P11 are partners, as are P12 and P13. The input selectors of §2.4 do not choose it, so P11 cannot be compared with P12 this way.

**Example - Voltage comparator:**
```spin2
' Compare pin 10 (A) to its partner, pin 11 (B)
' IN=1 when pin 10 > pin 11
WRPIN(10, P_COMPARE_AB)
PINFLOAT(11..10)                          ' Neither pin is driven
```

## 2.4 Input Source Selection

The A and B inputs can be sourced from the local pin or from a pin up to three away. The selectors pass on the other pin's digital read state.

### A Input Selection

| Constant | Source |
|----------|--------|
| `P_LOCAL_A` (default) | Local pin |
| `P_PLUS1_A` | Pin + 1 |
| `P_PLUS2_A` | Pin + 2 |
| `P_PLUS3_A` | Pin + 3 |
| `P_OUTBIT_A` | OUT bit (internal), read only while the pin's DIR is high |
| `P_MINUS3_A` | Pin - 3 |
| `P_MINUS2_A` | Pin - 2 |
| `P_MINUS1_A` | Pin - 1 |

### B Input Selection

| Constant | Source |
|----------|--------|
| `P_LOCAL_B` (default) | Local pin |
| `P_PLUS1_B` | Pin + 1 |
| `P_PLUS2_B` | Pin + 2 |
| `P_PLUS3_B` | Pin + 3 |
| `P_OUTBIT_B` | OUT bit (internal), read only while the pin's DIR is high |
| `P_MINUS3_B` | Pin - 3 |
| `P_MINUS2_B` | Pin - 2 |
| `P_MINUS1_B` | Pin - 1 |

For `P_OUTBIT_A` and `P_OUTBIT_B`, the same cog sets both DIR and OUT.

### Input Polarity

| Constant | Effect |
|----------|--------|
| `P_TRUE_A` (default) | Non-inverted A input |
| `P_INVERT_A` | Inverted A input |
| `P_TRUE_B` (default) | Non-inverted B input |
| `P_INVERT_B` | Inverted B input |

### A,B Input Logic

Combine A and B inputs logically before use.

| Constant | Result |
|----------|--------|
| `P_PASS_AB` (default) | Pass A, B unchanged |
| `P_AND_AB` | A AND B, B |
| `P_OR_AB` | A OR B, B |
| `P_XOR_AB` | A XOR B, B |
| `P_FILT0_AB` | A and B, both through global filter 0 |
| `P_FILT1_AB` | A and B, both through global filter 1 |
| `P_FILT2_AB` | A and B, both through global filter 2 |
| `P_FILT3_AB` | A and B, both through global filter 3 |

## 2.5 ADC Input Modes (Basic)

Basic ADC modes run the pin's delta-sigma converter without a smart pin mode. IN carries the converter's raw output: a stream of single bits whose proportion of ones follows the input voltage.

| Constant | Gain | Description |
|----------|------|-------------|
| `P_ADC_GIO` | - | ADC GIO → IN |
| `P_ADC_VIO` | - | ADC VIO → IN |
| `P_ADC_FLOAT` | - | ADC float → IN |
| `P_ADC_1X` | 1× | Standard gain |
| `P_ADC_3X` | 3.16× | Moderate amplification |
| `P_ADC_10X` | 10× | High gain |
| `P_ADC_30X` | 31.6× | Higher gain |
| `P_ADC_100X` | 100× | Maximum gain |

**Note:** One read of IN is one bit of that stream, not a measurement and not a threshold result. For multi-bit conversion, use the smart pin ADC modes (Chapter 16). To detect a voltage crossing a threshold, use a level comparison mode (§2.7).

**Example - Raw bitstream on IN:**
```spin2
WRPIN(adc_pin, P_ADC_1X)                  ' Bits for the streamer or
PINFLOAT(adc_pin)                         ' for code that counts ones
```

## 2.6 DAC Output Modes (Basic)

Basic DAC modes provide digital-to-analog conversion without smart pin modes. The DAC value is encoded in the WRPIN configuration word.

| Constant | Impedance | Peak Voltage | Description |
|----------|-----------|--------------|-------------|
| `P_DAC_990R_3V` | 990Ω | 3.3V | High impedance, full swing |
| `P_DAC_600R_2V` | 600Ω | 2.0V | Medium impedance, reduced swing |
| `P_DAC_124R_3V` | 124Ω | 3.3V | Low impedance, full swing |
| `P_DAC_75R_2V` | 75Ω | 2.0V | Lowest impedance, reduced swing |

**DAC Value Encoding:**

The 8-bit DAC value is encoded in bits [15:8] of the WRPIN configuration:

```spin2
' Set pin to output DAC level
' dac_value: 0-255 (0V to peak voltage)
dac_config := P_DAC_990R_3V | (dac_value << 8)
WRPIN(pin, dac_config)
PINL(pin)                                 ' DIR=1 enables the DAC
```

In a DAC mode, DIR enables the DAC output and OUT enables the pin's ADC. `PINL` turns the DAC on and leaves the ADC off; `PINH` turns both on.

**Selecting DAC Mode:**

| Need | Use |
|------|-----|
| Maximum voltage swing | `P_DAC_990R_3V` or `P_DAC_124R_3V` |
| Driving low impedance loads | `P_DAC_124R_3V` or `P_DAC_75R_2V` |
| Lower power | `P_DAC_990R_3V` or `P_DAC_600R_2V` |
| Audio output | `P_DAC_75R_2V` (low impedance for headphones) |

**Example - Static analog voltage:**
```spin2
CON
  DAC_PIN = 20
  DAC_MIDPOINT = 128                      ' Half of 256

PUB main()
  ' Output ~1.65V (half of 3.3V)
  WRPIN(DAC_PIN, P_DAC_990R_3V | (DAC_MIDPOINT << 8))
  PINL(DAC_PIN)                           ' DIR=1 enables the DAC
  repeat                                  ' Keep the pin driven
```

**Note:** For dynamic DAC output with waveform generation, use smart pin DAC modes (Chapter 10).

## 2.7 Level Comparison Modes

Level comparison modes compare the input voltage to a programmable 8-bit threshold level.

| Constant | Description |
|----------|-------------|
| `P_LEVEL_A` | A > Level → IN, output from OUT |
| `P_LEVEL_A_FBN` | A > Level → IN, output negative feedback |
| `P_LEVEL_B_FBP` | B > Level → IN, output positive feedback |
| `P_LEVEL_B_FBN` | B > Level → IN, output negative feedback |

**Level Encoding:**

The 8-bit comparison level is encoded in bits [15:8]:

```spin2
' Compare pin A input to threshold level
' level: 0-255 (0V to VIO)
level_config := P_LEVEL_A | (level << 8)
WRPIN(pin, level_config)
```

**Example - Simple threshold detection:**
```spin2
' IN=1 when the input exceeds about 1.65V (half of VIO)
WRPIN(sense_pin, P_LEVEL_A | (128 << 8))
PINFLOAT(sense_pin)
```

**Note:** When DIR=1, output drive is 1.5kΩ.

**Feedback Modes:**

- **FBN (Negative Feedback):** Output opposes input (stabilizing)
- **FBP (Positive Feedback):** Output reinforces input (hysteresis/latching)

## 2.8 Synchronous I/O Mode

| Constant | Effect |
|----------|--------|
| `P_ASYNC_IO` (default) | Live I/O, not registered in the pin circuit |
| `P_SYNC_IO` | I/O registered on the system clock |

With `P_SYNC_IO`, the output is registered on the system clock before the driver and the input is registered before IN. Every output edge comes one clock later; DIR is not registered. The clock is always the system clock, not a clock signal on another pin. For data clocked by an external signal, use the synchronous serial modes (Chapters 11 and 17).

## 2.9 Polarity Control

### IN Bit Polarity

| Constant | Effect |
|----------|--------|
| `P_TRUE_IN` (default) | IN bit reflects actual input |
| `P_INVERT_IN` | IN bit is inverted from input |

### Output Polarity

| Constant | Effect |
|----------|--------|
| `P_TRUE_OUTPUT` / `P_TRUE_OUT` (default) | Output matches OUT bit |
| `P_INVERT_OUTPUT` / `P_INVERT_OUT` | Output is inverted from OUT bit |

**Example - Active-low LED:**
```spin2
' LED connected to VCC, turns on when pin is low
WRPIN(led_pin, P_INVERT_OUT)
PINHIGH(led_pin)                          ' Actually drives low, LED on
```

## 2.10 DIR/OUT Control

The TT bits mean different things in different modes. With the smart pin off, DIR enables the output:

| Constant | TT Bits | Digital pin modes | DAC pin modes |
|----------|---------|-------------------|---------------|
| `P_TT_00` (default) | %00 | OUT drives the pin | Bits [15:8] set the level; OUT enables the ADC |
| `P_CHANNEL` | %01 | OUT drives the pin | Bits [11:8] select a cog DAC channel; OUT enables the ADC |
| `P_TT_10` / `P_BITDAC` | %10 | OTHER drives the pin | OUT switches the DAC between two levels |
| `P_TT_11` | %11 | OTHER drives the pin | OTHER switches the DAC between two levels |

With a smart pin mode active, the low TT bit enables the output, whatever DIR is:

| Constant | TT Bits | Non-DAC smart pin modes | DAC smart pin modes |
|----------|---------|-------------------------|---------------------|
| `P_TT_00` (default) | %00 | Output off | Output off, ADC off |
| `P_TT_01` / `P_OE` | %01 | Output on, smart pin drives | Output on, OUT enables the ADC |
| `P_TT_10` | %10 | Output off | Output off, ADC off |
| `P_TT_11` | %11 | Output on; OTHER takes the place of OUT | Output on, OTHER enables the ADC |

**OTHER** is, on an odd pin, the inverse of its even partner's output; on an even pin it is a pseudo-random bit. The first gives a differential pair, the second a noise source. `P_OE`, `P_CHANNEL`, and `P_TT_01` are the same value.

**P_OE** is required when using smart pin modes that produce output. In P_NORMAL mode it is left out, since DIR controls the output directly. On a level-driven DAC it does harm: `P_OE` is also `P_CHANNEL`, so the pin follows a cog DAC channel and ignores the level in the mode word.

## 2.11 Combining Constants

P_ constants are combined using the OR operator. Constants from the same category (marked "pick one") are mutually exclusive. The pin mode decides which other categories apply, because some modes use the same bits for something else:

| Pin mode | Drive strength | Output polarity | IN polarity | `P_SYNC_IO` |
|----------|----------------|-----------------|-------------|-------------|
| Logic, Schmitt, comparator | Yes | Yes | Yes | Yes |
| ADC | Yes | Yes | No | No |
| Level comparison | No | No | No | Yes |
| DAC | No | No | No | No |

A constant marked No changes the mode or the level and gives no error. In the DAC and level modes, bits [15:8] hold the 8-bit level, and a drive or polarity constant alters it. In the ADC and DAC modes the sync bit is part of the mode number: `P_DAC_600R_2V` is the same value as `P_DAC_990R_3V | P_SYNC_IO`, and `P_ADC_VIO` the same as `P_ADC_GIO | P_INVERT_IN`. The A/B input selectors and the TT constants have bits of their own in every mode.

### Combination Rules

1. **Pick one from each category** - Only one drive-high, one drive-low, one input mode, etc.
2. **OR them together** - Use `|` operator in Spin2 or PASM2
3. **Order doesn't matter** - Constants can be combined in any order
4. **Check the table above** - Drive, polarity, and sync constants belong only with the modes marked Yes
5. **Defaults apply if omitted** - P_HIGH_FAST, P_LOW_FAST, P_LOGIC_A, etc. are defaults

### Examples

**Open-drain with Schmitt input:**
```spin2
WRPIN(pin, P_HIGH_FLOAT | P_LOW_FAST | P_SCHMITT_A)
```

**Weak pull-up with inverted input:**
```spin2
WRPIN(pin, P_HIGH_15K | P_INVERT_IN)
PINHIGH(pin)                             ' DIR=1, OUT=1: pull now live
```

**Current-limited output with inverted polarity:**
```spin2
WRPIN(pin, P_HIGH_1K5 | P_LOW_1K5 | P_INVERT_OUT)
```

**Comparator against the odd/even partner pin:**
```spin2
WRPIN(pin, P_COMPARE_AB | P_INVERT_IN)   ' IN=1 when pin <= partner
```

## 2.12 Worked Configuration Examples

The Spin2 listings here are methods for a program to call. The pins keep their state for as long as the calling cog runs.

### I²C Open-Drain Configuration

```spin2
CON
  SDA_PIN = 0
  SCL_PIN = 1

PUB setup_i2c()
  ' Open-drain; the bus needs external pull-ups
  WRPIN(SDA_PIN, P_HIGH_FLOAT | P_LOW_FAST | P_SCHMITT_A)
  WRPIN(SCL_PIN, P_HIGH_FLOAT | P_LOW_FAST | P_SCHMITT_A)
  
  ' Start with lines released (high via external pull-ups)
  PINHIGH(SDA_PIN)                        ' Float (open-drain high)
  PINHIGH(SCL_PIN)                        ' Float (open-drain high)
```

### Button Input with a 15kΩ Pull-Up

```spin2
CON
  BUTTON_PIN = 10

PUB setup_button()
  ' 15kΩ pull-up, Schmitt trigger for noise immunity
  WRPIN(BUTTON_PIN, P_HIGH_15K | P_SCHMITT_A)
  PINHIGH(BUTTON_PIN)                     ' DIR=1, OUT=1: pull now live
  
  ' Now PINREAD returns 1 when released, 0 when pressed
```

### LED Current Source

This drives an external LED wired from the pin to ground. The LEDs on the Parallax boards sit behind a buffer, so drive strength does not change their brightness.

```spin2
CON
  LED_PIN = 16                            ' External LED to ground

PUB setup_led()
  ' 1mA current source - no external resistor needed
  WRPIN(LED_PIN, P_HIGH_1MA | P_LOW_FAST)
  
  ' PINHIGH turns LED on at 1mA
  ' PINLOW turns LED off
```

### Static DAC Output

```spin2
CON
  DAC_PIN = 20

PUB set_voltage(level) | config
  ' Output analog voltage proportional to level (0-255)
  config := P_DAC_990R_3V | (level << 8)
  WRPIN(DAC_PIN, config)
  PINL(DAC_PIN)                           ' DIR=1 enables the DAC
```

### PASM2 Configuration Examples

```pasm2
' Open-drain configuration
              wrpin ##(P_HIGH_FLOAT | P_LOW_FAST | P_SCHMITT_A), sda_pin
              drvh      sda_pin              ' Release line (floats high)

' 15kΩ pull-up button
              wrpin ##(P_HIGH_15K | P_SCHMITT_A), btn_pin
              drvh      btn_pin                ' DIR=1, OUT=1: pull live

' Current-source LED
              wrpin     ##(P_HIGH_1MA | P_LOW_FAST), led_pin
              drvh      led_pin                ' LED on at 1mA

' DAC output (level 128 is about 1.65V at a 3.3V supply)
              wrpin     ##(P_DAC_990R_3V | (128 << 8)), dac_pin
              drvl      dac_pin                ' DIR=1 enables the DAC
```

## 2.13 Resetting to Default

`PINCLEAR(pin)` sets `DIR=0` and `OUT=0` and then writes `WRPIN=0`, clearing all enhanced configuration and smart pin modes *and* lowering the pin's DIR and OUT bits, returning the pin to basic Direct I/O operation. `WRPIN(pin, 0)` clears only the mode word and leaves `DIR` unchanged—so the two are not fully equivalent: a pin left with `DIR=1` keeps driving after `WRPIN(pin, 0)`, whereas `PINCLEAR` also releases it. See §4.14 for the full reset-to-normal reference, including the fact that `WRPIN #0` takes effect even while a smart pin is running.

## 2.14 Quick Reference

### Drive Strength Summary

| High-Side | Low-Side | Configuration |
|-----------|----------|---------------|
| Fast | Fast | Default digital (30mA) |
| Float | Fast | Open-drain |
| Fast | Float | Open-source |
| 15K | Fast | 15kΩ pull-up (DIR=1, OUT=1) |
| Fast | 15K | 15kΩ pull-down (DIR=1, OUT=0) |
| 1K5 | 1K5 | Current-limited |
| 1MA | Fast | LED current source |

### Input Mode Summary

| Mode | Hysteresis | Use Case |
|------|------------|----------|
| P_LOGIC_A | None | Fast digital signals |
| P_SCHMITT_A | Yes | Slow/noisy signals, buttons |
| P_COMPARE_AB | None | Analog comparison with the partner pin |
| P_ADC_* | None | Raw delta-sigma bitstream |
| P_LEVEL_* | Optional | Programmable threshold |


*This chapter covers pin configuration without smart pin modes. For autonomous pin operations (PWM, serial, ADC, etc.), see Chapters 6-19. For the smart pin configuration process, see Chapter 4.*
