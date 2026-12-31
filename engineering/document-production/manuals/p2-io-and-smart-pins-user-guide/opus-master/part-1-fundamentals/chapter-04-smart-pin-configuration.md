# Chapter 4: Smart Pin Configuration {#ch4}

This chapter documents the instructions and methods for configuring and interacting with smart pins. The configuration instructions—WRPIN, WXPIN, WYPIN—establish smart pin behavior. The read instructions—RDPIN, RQPIN—retrieve results. The acknowledge instruction—AKPIN—signals the smart pin without reading.


## 4.1 Configuration Instructions Overview

| Instruction | Purpose | Effect on IN |
|-------------|---------|--------------|
| **WRPIN** | Set mode and pin configuration | Acknowledges (lowers IN) |
| **WXPIN** | Set X register parameters | Acknowledges (lowers IN) |
| **WYPIN** | Set Y register parameters | Acknowledges (lowers IN) |
| **RDPIN** | Read Z register | Acknowledges (lowers IN) |
| **RQPIN** | Read Z register quietly | Does NOT acknowledge |
| **AKPIN** | Acknowledge only | Acknowledges (lowers IN) |

All configuration and acknowledge instructions execute in 2 clock cycles.


## 4.2 WRPIN - Write Pin Configuration

### Function

WRPIN establishes the complete pin configuration including:

- Smart pin mode selection
- Low-level pin configuration (drive strength, input mode)
- Input routing and polarity
- DIR/OUT control options

```pasm-syntax
        WRPIN   {#}D,{#}S
```

- **D**: 32-bit configuration value
- **S**: Pin number (0-63) or pin field with span

```spin-syntax
WRPIN(PinField, Mode)
```

- **PinField**: Single pin, range, or ADDPINS expression
- **Mode**: 32-bit configuration value (P_ constants OR'd together)

### Configuration Value Format

The D operand is a 32-bit value divided into the fields below. Each field selects one aspect of pin behavior; a configuration is built by OR-ing the P_ constants for the needed fields.

```{=latex}
\DiagPConstRuler
```

### Timing

- Execution: 2 clock cycles
- After WRPIN, 2 additional clocks must elapse before IN can be polled

### Effect

1. Pin is configured according to the D value
2. IN bit is acknowledged (lowered)
3. If DIR=0, smart pin remains in reset state
4. If DIR=1 and mode changes, behavior is unpredictable (always configure while DIR=0)

### Critical Requirements

**Configure while DIR=0:** Smart pins must be configured while held in reset (DIR=0). The proper sequence is:

1. DIRL to reset smart pin
2. WRPIN to configure
3. WXPIN/WYPIN as needed (four modes take one of these after step 4; see §4.8)
4. DRVL/DRVH to enable

**Reset to normal mode:** To return a pin to Direct I/O mode:
```pasm2
              wrpin     #0, pin         ' Reset to P_NORMAL
```

### Examples

**Spin2 - Configure NCO frequency mode:**
```spin2
WRPIN(pin, P_NCO_FREQ | P_OE)           ' NCO mode with output enable
```

**PASM2 - Configure NCO frequency mode:**
```pasm2
              wrpin     ##(P_NCO_FREQ | P_OE), pin
```

**Spin2 - Configure with drive strength:**
```spin2
WRPIN(pin, P_PWM_TRIANGLE | P_OE | P_HIGH_FAST | P_LOW_FAST)
```


## 4.3 WXPIN - Write X Register

### Function

WXPIN writes the X register, which holds configuration parameters. The meaning of X varies by mode.

```pasm-syntax
        WXPIN   {#}D,{#}S
```

- **D**: Value to write to X register
- **S**: Pin number (0-63) or pin field with span

```spin-syntax
WXPIN(PinField, Xvalue)
```

### Common X Register Uses

| Mode Category | X[15:0] | X[31:16] |
|---------------|---------|----------|
| Timing output modes | Base period (clocks) | Frame period or phase |
| Counter modes | Measurement window, low half | Measurement window, high half |
| Async serial TX/RX | X[4:0] = bits minus 1; X[15:10] = bit period fraction | Bit period (clocks) |
| Sync serial TX/RX | X[4:0] = bits minus 1; X[5] = option | - |
| ADC modes | X[5:4] = sample mode; X[3:0] = period | - |

### Timing

- Execution: 2 clock cycles
- Acknowledges IN (2-clock delay before polling)

### Special Behavior

Some modes capture X[31:16] to Z[31:16] upon WXPIN, allowing phase initialization (NCO modes, for example).

### Examples

**Spin2 - Set base period:**
```spin2
WXPIN(pin, base_period)                  ' X = base_period
```

**PASM2 - Set base period with frame count:**
```pasm2
              wxpin     x_value, pin   ' X[15:0] = base, X[31:16] = frame
```


## 4.4 WYPIN - Write Y Register

### Function

WYPIN writes the Y register, which holds input data or secondary parameters.

```pasm-syntax
        WYPIN   {#}D,{#}S
```

- **D**: Value to write to Y register
- **S**: Pin number (0-63) or pin field with span

```spin-syntax
WYPIN(PinField, Yvalue)
```

### Common Y Register Uses

| Mode Category | Y Usage |
|---------------|---------|
| PWM modes | Duty cycle value |
| NCO modes | Frequency/phase increment |
| DAC modes | Output level |
| Serial TX | Data to transmit |
| Transition output | Number of transitions |
| Counter modes | Mode modifier (Y[0]) |

### Timing

- Execution: 2 clock cycles
- Acknowledges IN (2-clock delay before polling)

### Capture Behavior

Many modes capture Y on specific events (frame start, period end). Writing Y immediately before the capture point ensures the new value is used.

### Examples

**Spin2 - Set PWM duty:**
```spin2
WYPIN(pin, duty_value)                   ' Y = duty cycle
```

**PASM2 - Send serial data:**
```pasm2
              wypin     data, tx_pin      ' Y = data to transmit
```


## 4.5 RDPIN - Read Z Register with Acknowledge

### Function

RDPIN reads the Z register and acknowledges the smart pin (lowers IN).

```pasm-syntax
        RDPIN   D,{#}S          {WC}
```

- **D**: Destination register for Z value
- **S**: Pin number (0-63)

```spin-syntax
result := RDPIN(Pin)
```

### Effect

1. Z register value is read to D
2. C flag receives mode-specific flag (often Z[31] or event indicator)
3. IN bit is acknowledged (lowered)

### Timing

- Execution: 2 clock cycles
- After RDPIN, 2 additional clocks before IN can be polled again

### Z Register Content by Mode

| Mode Category | Z Contains |
|---------------|------------|
| Measurement modes | Accumulated count or time |
| Counter modes | Event count |
| ADC modes | Conversion result |
| Serial RX | Received data |
| NCO modes | Phase value held at the last IN rise, not the running accumulator |

### When to Use RDPIN

Use RDPIN when:

- The cog needs the result AND
- The smart pin should be signaled that the result was consumed

This is the normal read operation for single-cog access.

### Examples

**Spin2 - Read measurement:**
```spin2
measurement := RDPIN(pin)                ' Read Z, acknowledge
```

**PASM2 - Read and check flag:**
```pasm2
              rdpin     result, #pin wc  ' Read Z, C = flag
        if_c  jmp       #handle_event    ' Act on flag
```


## 4.6 RQPIN - Read Z Register Quietly

### Function

RQPIN reads the Z register WITHOUT acknowledging the smart pin. IN remains in its current state.

```pasm-syntax
        RQPIN   D,{#}S          {WC}
```

```spin-syntax
result := RQPIN(Pin)
```

### Effect

1. Z register value is read to D
2. C flag receives mode-specific flag
3. IN bit is NOT affected (no acknowledge)

### When to Use RQPIN

**Multi-cog observation:** When multiple cogs need to read the same smart pin's result, only one should use RDPIN; others use RQPIN to avoid acknowledging multiple times. This matters because WRPIN/WXPIN/WYPIN/RDPIN/AKPIN all share the OR'd 34-bit smart pin bus and collide if two cogs issue them to the same pin at once — RQPIN is the one access that does not use that bus (see the multi-cog caution in §3.3).

**Non-destructive peek:** When checking results without signaling consumption.

**Continuous modes:** RDPIN and RQPIN return the same Z value; they differ only in that RDPIN acknowledges (lowers IN) while RQPIN does not. Neither resets the accumulator. A totalizer (period X=0) is continuous — its count can be read repeatedly via RDPIN/RQPIN with no "next period." Periodic modes re-arm automatically at period end (or are zeroed by pulsing DIR low), not because RDPIN was used. Use RQPIN for observation reads that must not clear IN.

### Example - Multi-Cog Access

```pasm2
' Cog 0 (primary) uses RDPIN
              rdpin     result, #sensor  ' Read and acknowledge

' Cog 1 (observer) uses RQPIN
              rqpin     result, #sensor  ' Read without acknowledge
```


## 4.7 AKPIN - Acknowledge Only

### Function

AKPIN acknowledges the smart pin without reading the Z register.

```pasm-syntax
        AKPIN   {#}Src
```

- **S**: Pin number (0-63) or pin field

### Spin2 Equivalent

Spin2 provides `AKPIN(PinField)`, the direct equivalent of the PASM2 AKPIN instruction — it acknowledges the smart pin without reading Z:
```spin2
AKPIN(pin)                         ' Acknowledge without reading
```

A discarded `RDPIN` also acknowledges, when the value is not needed:
```spin2
ack := RDPIN(pin)                  ' Read (discard result) to acknowledge
```

### When to Use AKPIN

- Resetting the IN flag without needing the data
- Synchronizing smart pin timing without data consumption
- Discarding an unwanted result

### Example

```pasm2
              akpin     #pin              ' Acknowledge without reading
```


## 4.8 The Standard Configuration Sequence

All smart pin modes follow a common configuration pattern:

### Step 1: Reset the Smart Pin

```spin2
PINFLOAT(pin)                            ' DIR=0, hold in reset
' or
PINF(pin)                            ' Same effect (short form of PINFLOAT)
```

```pasm2
              dirl      #pin              ' Reset Smart Pin
```

### Step 2: Configure Mode (WRPIN)

```spin2
WRPIN(pin, mode | P_OE | ...)          ' Set mode and options
```

```pasm2
              wrpin     ##(mode | P_OE), #pin
```

### Step 3: Set Parameters (WXPIN)

```spin2
WXPIN(pin, x_value)                      ' Set X register
```

```pasm2
              wxpin     x_value, #pin
```

### Step 4: Set Data/Secondary Parameters (WYPIN) - If Needed

```spin2
WYPIN(pin, y_value)                      ' Set Y register
```

```pasm2
              wypin     y_value, #pin
```

### Step 5: Enable Smart Pin

```spin2
PINLOW(pin)                              ' DIR=1, start Smart Pin
' or
PINHIGH(pin)                             ' DIR=1, start Smart Pin
```

```pasm2
              drvl      #pin              ' Enable Smart Pin
' or
              drvh      #pin              ' Enable Smart Pin
```

**Note:** For output modes, DRVL vs DRVH doesn't affect the smart pin output (which is controlled by the mode). Use whichever is appropriate for the pre-enabled output state.

**Trigger modes take Y after the enable.** In `P_PULSE`, `P_TRANSITION` and `P_ASYNC_TX` the WYPIN is what starts the output, and one issued while DIR is still low is lost: do Step 5 before Step 4. Value modes keep a Y written in reset, and `P_SYNC_TX` sends it as its first word.

**The long repository takes X after the enable.** `P_REPOSITORY` ignores a WXPIN while DIR is low, so its stored value is written after Step 5 (Chapter 18).

### Worked Example - NCO Frequency

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  OUT_PIN = 10
  TARGET_FREQ = 1000                      ' 1 kHz output

PUB main() | y_value
  ' Calculate Y for target frequency
  ' frequency = (Y × sysclk) / 2^32
  ' Y = (frequency × 2^32) / sysclk
  y_value := TARGET_FREQ FRAC _clkfreq

  ' Configuration sequence
  PINFLOAT(OUT_PIN)                       ' Step 1: Reset
  WRPIN(OUT_PIN, P_NCO_FREQ | P_OE)       ' Step 2: Mode
  WXPIN(OUT_PIN, 1)                       ' Step 3: Base period = 1 clock
  WYPIN(OUT_PIN, y_value)                 ' Step 4: Frequency value
  PINLOW(OUT_PIN)                         ' Step 5: Enable
  repeat                                  ' Keep the pin enabled
```

The `FRAC` operator computes `(operand1 * 2^32) / operand2` with a 64-bit intermediate (no overflow) and drops the fraction — here it scales `TARGET_FREQ` into the NCO frequency word. The first operand must be smaller than the second.

**PASM2:**
```pasm2
              dirl      #OUT_PIN          ' Step 1: Reset
              wrpin     ##(P_NCO_FREQ | P_OE), #OUT_PIN   ' Step 2: Mode
              wxpin     #1, #OUT_PIN      ' Step 3: Base period = 1
              wypin     y_val, #OUT_PIN   ' Step 4: Frequency
              drvl      #OUT_PIN          ' Step 5: Enable
```


## 4.9 P_OE - Output Enable

### Purpose

The `P_OE` constant (TT bits = %01) enables smart pin output regardless of the DIR bit state.

### When P_OE is Required

**Output modes:** All smart pin modes that produce output require P_OE:

- NCO frequency/duty (%00110, %00111)
- PWM modes (%01000, %01001, %01010)
- Pulse/Transition (%00100, %00101)
- Serial TX (%11100, %11110)
- DAC modes (%00001, %00010, %00011 in DAC mode)
- USB (%11011)

**Without P_OE:** The smart pin calculates output but doesn't drive the pin. This can be useful for:

- Preparing output before enabling
- Running the mode for internal timing without external output

### When P_OE is Not Needed

**Input-only modes:** Modes that only measure input don't need P_OE:

- All timing measurement modes (%10000-%10010)
- Quadrature and counter modes (%01011-%01111) unless driving output
- Period/frequency modes (%10011-%10111)
- ADC modes (%11000-%11010)
- Serial RX (%11101, %11111)

### Including P_OE

```spin2
WRPIN(pin, P_NCO_FREQ | P_OE)             ' Output enabled
WRPIN(pin, P_NCO_FREQ)               ' Output NOT enabled (internal only)
```


## 4.10 Input Routing

Smart pins draw their A and B inputs using the same input-routing constants introduced for Enhanced Direct I/O in §2.4. The `P_LOCAL_A` through `P_MINUS1_A` constants (and their `_B` equivalents) select the source pin; `P_TRUE_A` and `P_INVERT_A` set the polarity; and `P_PASS_AB`, `P_AND_AB`, `P_OR_AB`, `P_XOR_AB`, and `P_FILT0_AB` through `P_FILT3_AB` combine the A and B inputs before use. The A input is the primary input for most modes; the B input carries secondary signals (clock, quadrature channel B, etc.). See §2.4 for the full constant tables.

When a pin is **not** in a smart pin mode, the A result produced here (after this logic and any filtering) is what drives the pin's IN signal. So these combinations — and the `P_FILTx_AB` options — also shape the value an ordinary `TESTP`/IN read sees on a plain direct-I/O pin, not just the input to a smart pin.

```{=latex}
\needspace{14\baselineskip}
```

### Example - Quadrature Encoder

Quadrature encoder uses two input channels (A and B):

```spin2
' Pin 10 = A input (local)
' Pin 11 = B input (pin + 1)
WRPIN(10, P_QUADRATURE | P_PLUS1_B)       ' A = pin 10, B = pin 11
WXPIN(10, 0)                              ' Continuous measurement
PINLOW(10)                                ' Enable
```

### Example - External Clock

Synchronous serial RX with external clock on adjacent pin:

```spin2
' Pin 20 = data (A input, local)
' Pin 21 = clock (B input, pin + 1)
WRPIN(20, P_SYNC_RX | P_PLUS1_B)          ' A = data, B = clock
WXPIN(20, bit_config)                     ' Configure bit format
PINLOW(20)                                ' Enable
```


## 4.11 Span Operations

The write/acknowledge smart pin instructions — WRPIN, WXPIN, WYPIN, and AKPIN — operate on a span of pins much as the Direct I/O instructions do (§1.9), with one difference: the span travels in the **S** operand (the pin-number operand) rather than the D operand. (The read instructions RDPIN and RQPIN act on a single pin only, since each returns one pin's Z result into one D register.) `S[5:0]` is the base pin and `S[10:6]` the additional-pin count, set inline or via a preceding `SETQ`; as always, a span wraps within its 32-pin port. See §1.9 for the full span model.

### Spin2 Pin Ranges

```spin2
WRPIN(7..0, P_NCO_FREQ | P_OE)            ' Configure pins 0-7
WXPIN(7..0, period)                       ' Set X for pins 0-7
```

The higher pin number is written first (§1.8).


## 4.12 Reading the C Flag

RDPIN and RQPIN set the C flag based on mode-specific information:

| Mode | C Flag Meaning |
|------|----------------|
| Long repository | Z[31] |
| Quadrature (%01011), Reg Up/Down (%01101) | Z[31], the sign of the count |
| Count Rises (%01110) with Y[0]=1 | Z[31], the sign of the count |
| State Ticks (%10000) | The state just measured: 1 = high, 0 = low |
| ADC Scope (%11010) | Trigger armed |
| USB (%11011) | Receiver error |
| Sync serial RX (%11101) with X[5]=0 | Z[31] |
| Async serial TX (%11110) | Transmitter busy |
| Async serial RX (%11111) | Z[31] |

In PASM2, RDPIN and RQPIN return all 32 bits of Z in D, whatever C is. In Spin2, `RDPIN()` and `RQPIN()` return C in bit 31 of their result. In the modes where C is Z[31], that is the whole 32-bit value. In the other modes C has taken the place of Z[31], so the method gives only bits 30 to 0 of the result: mask bit 31 off with `& $7FFF_FFFF`. A result that can use bit 31, such as a continuous total, a signed `P_COUNT_HIGHS` count, or an ADC bitstream, is read with an inline PASM2 `rdpin` or `rqpin` instead (§14.1).

### Checking C After Read

```pasm2
              rdpin     result, #pin wc   ' Read Z, C = flag
        if_c  jmp       #handle_flag
```

```spin2
result := RDPIN(pin)
if result & $8000_0000                    ' Check bit 31 (mode-dependent)
  ' Handle condition
```


```{=latex}
\needspace{14\baselineskip}
```

## 4.13 The 2-Clock Acknowledge Delay

After any instruction that acknowledges the smart pin (WRPIN, WXPIN, WYPIN, RDPIN, AKPIN), two clock cycles must elapse before IN can be polled:

```pasm2
              rdpin     result, #pin      ' Acknowledge Smart Pin
              nop                         ' Wait 2 clocks (NOP = 2 clocks)
              testp     #pin wc           ' Now safe to poll IN
```

In practice, other instructions between the acknowledge and the poll often provide sufficient delay.


## 4.14 Configuration Quick Reference

### Minimum Configuration (Mode Only)

```spin2
PINFLOAT(pin)
WRPIN(pin, mode | P_OE)
PINLOW(pin)
```

### Standard Configuration (Mode + X)

```spin2
PINFLOAT(pin)
WRPIN(pin, mode | P_OE)
WXPIN(pin, x_value)
PINLOW(pin)
```

### Full Configuration (Mode + X + Y)

```spin2
PINFLOAT(pin)
WRPIN(pin, mode | P_OE)
WXPIN(pin, x_value)
WYPIN(pin, y_value)
PINLOW(pin)
```

In `P_PULSE`, `P_TRANSITION`, and `P_ASYNC_TX`, the last two lines change places, here and in the next listing: PINLOW first, then WYPIN.

### Reconfiguration (Change Mode)

```spin2
PINFLOAT(pin)                             ' Reset first
WRPIN(pin, NEW_MODE | P_OE)               ' New mode
WXPIN(pin, new_x)                         ' New parameters
WYPIN(pin, new_y)
PINLOW(pin)                               ' Re-enable
```

### Reset Without Reconfiguration

```spin2
PINFLOAT(pin)                             ' Reset
PINLOW(pin)                               ' Re-enable (same config)
' P_PULSE, P_TRANSITION, P_ASYNC_TX: WYPIN again to start
```

### Return to Direct I/O

```spin2
PINCLEAR(pin)                             ' Reset to P_NORMAL
' or
PINFLOAT(pin)
WRPIN(pin, 0)
```

`WRPIN(pin, 0)` clears a smart pin to `P_NORMAL` **at any time, including while it is running** — no `DIRL`/`DIRH` cycle is required. The reset-before-configure rule (§4.2) applies when *changing* to another active mode; returning to direct I/O with `#0` takes effect immediately.


*This chapter covers the mechanics of smart pin configuration. For specific mode behaviors, see the mode chapters in Parts II-IV. For common usage patterns and debugging, see Chapter 5.*
