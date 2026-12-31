# Chapter 15: Frequency Measurement — Periods, Duty & Reciprocal Counting {#ch15}

This chapter covers smart pin modes for measuring signal periods and calculating frequency. Two approaches are available: measuring over a fixed number of periods, or measuring over a fixed time window. Used together, these modes enable precise frequency and duty cycle determination.


## 15.1 Measurement Philosophy

### Which Chapter and Mode?

Several smart-pin modes across Chapters 13–15 measure time-domain signal properties. Use this map to pick the right starting point:

| To measure… | Recommended mode(s) | Where |
|----------------------|---------------------|-------|
| Pulse width / high or low duration | P_HIGH_TICKS, P_STATE_TICKS | Ch13 |
| Time between events / timeout | P_EVENTS_TICKS | Ch13 |
| Edge or event count | P_COUNT_RISES (and other counting modes) | Ch14 |
| Period (precise, frequency range known) | P_PERIODS_TICKS | Ch15 §15.2 |
| Frequency (unknown or variable) | P_COUNTER_PERIODS | Ch15 §15.3 |
| Duty cycle | P_PERIODS_HIGHS *and* P_PERIODS_TICKS, on two pins (or the time-window pair) | Ch15 §15.2/§15.4 |

### Two Approaches to Period Measurement

| Approach | Modes | Method | Best For |
|----------|-------|--------|----------|
| Period-based | %10011, %10100 | Count time or states over X periods | Known frequency range, precise period measurement |
| Time-based | %10101-%10111 | Count time, states, or periods in X clock window | Unknown frequency, consistent update rate |

### Why Multiple Concurrent Measurements?

The silicon documentation states: "At least two of these measurements must be made concurrently to get useful results."

For frequency calculation:
```formula
frequency = periods / time
```

For duty cycle calculation:
```formula
duty_cycle = high_time / total_time
```

A single measurement provides either a count or a time, but calculating frequency or duty requires both.

> **Compute these ratios with `MULDIV64`, not `*` and `/`.** Frequency and duty combine large values: `periods * sysclk` overflows a 32-bit long for any real signal — 100 periods times 200 MHz is already 20 billion, past the 4.29-billion limit — so a plain `(periods * sysclk) / time` silently returns a wrong number. Spin2's `MULDIV64(a, b, divisor)` forms the `a * b` product in a 64-bit intermediate, then divides, so the result stays exact. Reach for it wherever an `a * b` product could exceed 32 bits; the small-value calculations in this chapter that stay within range, such as an average period, correctly use plain `/`.

### Reading a Result in Spin2

All five modes report a time or a count of up to $8000_0000. RDPIN() and RQPIN() put the C flag in bit 31 of the value they return, so each Spin2 read in this chapter clears that bit with `& $7FFF_FFFF`. A result at the $8000_0000 limit then reads as **0**, which at 200 MHz means the measurement ran for more than 10.7 seconds. Test for 0 before dividing by a result where the signal can be that slow.

### Trigger Sensitivity

All period measurement modes use Y[1:0] to select A/B input trigger combinations:

| Y[1:0] | Trigger | Description |
|--------|---------|-------------|
| %00 | A-rise to B-rise | Standard period: rising edge to rising edge |
| %01 | A-rise to B-edge | A rising to any B transition |
| %10 | A-edge to B-rise | Any A transition to B rising |
| %11 | A-edge to B-edge | Any transition to any transition (maximum sensitivity) |

**Note:** The B-input reads the same pin as the A-input *by default* (when no `P_PLUSn_B` / `P_MINUSn_B` routing modifier is applied) — exactly what single-pin cycle measurement needs. No special constant is required.


## 15.2 Period-Based Modes (Measure X Periods)

### Mode %10011: P_PERIODS_TICKS

**Purpose:** Measure total time for X complete signal periods.

**Operation:**

1. Configure X register with number of periods to measure
2. Smart pin counts clock cycles from first trigger to completion of X periods
3. IN flag raised when measurement complete
4. RDPIN returns total clock cycles

**Registers:**

| Register | Function |
|----------|----------|
| X | Number of periods to measure |
| Y[1:0] | Trigger sensitivity |
| Z | Total clock cycles for X periods (max $80000000) |

**Configuration:**
```spin2
' Measure time for 100 periods
PINSTART(pin, P_PERIODS_TICKS, 100, %00)
```

**Period Calculation:**
```formula
period_clocks = RDPIN(pin) & $7FFF_FFFF       ' Total for X periods
single_period = period_clocks / X             ' Average period
frequency = X × sysclk / period_clocks        ' In Hz
```

### Mode %10100: P_PERIODS_HIGHS

**Purpose:** Measure total high-state time across X periods.

**Operation:**

1. Configure X register with number of periods to measure
2. Smart pin accumulates clock cycles when A-input is HIGH
3. IN flag raised when X periods complete
4. RDPIN returns total high-time clock cycles

**Registers:**

| Register | Function |
|----------|----------|
| X | Number of periods to measure |
| Y[1:0] | Trigger sensitivity |
| Z | Total clock cycles A was HIGH across X periods (max $80000000) |

**Configuration:**
```spin2
' Measure high time across 100 periods
PINSTART(pin, P_PERIODS_HIGHS, 100, %00)
```

**Duty Cycle with Both Modes:**
```spin2
CON
  _clkfreq = 200_000_000
  SIG_PIN = 20
  PERIODS = 100

PUB measure_duty() | both, total_time, high_time, duty_percent
  ' SIG_PIN reads its own pin; SIG_PIN+1 is aimed at SIG_PIN
  ' with both-input routing.
  both := SIG_PIN ADDPINS 1
  PINFLOAT(both)                              ' Hold both in reset
  WRPIN(SIG_PIN, P_PERIODS_TICKS)
  WRPIN(SIG_PIN+1, P_PERIODS_HIGHS | P_MINUS1_A | P_MINUS1_B)
  WXPIN(both, PERIODS)
  WYPIN(both, %00)                            ' Rise to rise
  PINLOW(both)                                ' Start both together

  ' Wait for BOTH cells to complete
  REPEAT UNTIL PINREAD(SIG_PIN) AND PINREAD(SIG_PIN+1)

  total_time := RDPIN(SIG_PIN) & $7FFF_FFFF   ' Total period time
  high_time := RDPIN(SIG_PIN+1) & $7FFF_FFFF  ' Total high time

  duty_percent := MULDIV64(high_time, 100, total_time)
  DEBUG("Duty cycle: ", UDEC_(duty_percent), "%")
```

Both smart pins have to watch the *same* signal for the duty math to line up. `SIG_PIN` reads its own pin, and `SIG_PIN+1` is aimed one pin below it with `P_MINUS1_A | P_MINUS1_B` — the both-input routing pattern §15.4 describes — so the signal only needs to reach `SIG_PIN`. Both cells are configured while DIR is low, then a single PINLOW over the two-pin span raises both DIR bits at once, so the two cells measure the same periods. Two PINSTART calls would raise the DIR bits one after the other, and a signal edge arriving between them would leave the cells one period apart. The loop waits on *both* IN flags, so neither result is read before it has latched.


## 15.3 Time-Based Modes (Measure in X Clocks)

### Mode %10101: P_COUNTER_TICKS

**Purpose:** Measure total period time within a minimum X-clock window.

**Operation:**

1. Configure X register with minimum measurement window (clock cycles)
2. Smart pin measures until X clocks elapse AND current period completes
3. Accumulates total period time (clock cycles)
4. IN flag raised when measurement complete

**Registers:**

| Register | Function |
|----------|----------|
| X | Minimum measurement window (clock cycles) |
| Y[1:0] | Trigger sensitivity |
| Z | Total clock cycles for all periods within window (max $80000000) |

**Key Difference from %10011:**

- %10011: "Measure time for exactly X periods"
- %10101: "Measure time for all periods within X clocks"

X counts clocks from the start of the measurement, and the window then stretches to the end of the period in progress. **Z counts only the clocks inside periods, so it is usually close to X but can be greater or less.** It is less when the first period starts late, as it can in the first measurement after DIR goes high, and when there are gaps between periods, as with A-rise to B-edge on one pin. Use Z, not the nominal X, as the time term in the math. That is also what keeps concurrent measurements consistent: with %10101, %10110, and %10111 running on the same signal, with the same X and started together, all three close on the same period-aligned window, so frequency (`periods / Z`) and duty (`high / Z`) agree with each other (see §15.4).

**Configuration:**
```spin2
' Measure periods within 100ms window
window_clocks := _clkfreq / 10                ' 100ms
PINSTART(pin, P_COUNTER_TICKS, window_clocks, %00)
```

### Mode %10110: P_COUNTER_HIGHS

**Purpose:** Measure total high-state time within a minimum X-clock window.

**Operation:**

1. Configure X register with minimum measurement window
2. Smart pin accumulates clock cycles when A-input is HIGH
3. Measurement continues until X clocks AND period completion
4. IN flag raised, RDPIN returns accumulated high time

**Registers:**

| Register | Function |
|----------|----------|
| X | Minimum measurement window (clock cycles) |
| Y[1:0] | Trigger sensitivity |
| Z | Total clock cycles A was HIGH within window (max $80000000) |

**Configuration:**
```spin2
' Measure high time within 1-second window
PINSTART(pin, P_COUNTER_HIGHS, _clkfreq, %00)
```

### Mode %10111: P_COUNTER_PERIODS

**Purpose:** Count complete periods within a minimum X-clock window.

**Operation:**

1. Configure X register with minimum measurement window
2. Smart pin counts complete periods
3. Measurement continues until X clocks AND period completion
4. IN flag raised, RDPIN returns period count

**Registers:**

| Register | Function |
|----------|----------|
| X | Minimum measurement window (clock cycles) |
| Y[1:0] | Trigger sensitivity |
| Z | Number of complete periods (max $80000000) |

**Configuration:**
```spin2
' Count periods in 1-second window
PINSTART(pin, P_COUNTER_PERIODS, _clkfreq, %00)
```

**Frequency Calculation:**
```spin2
REPEAT UNTIL PINREAD(pin)
period_count := RDPIN(pin) & $7FFF_FFFF
' For a ~1-second window, period_count ≈ frequency in Hz
'   (window runs slightly past 1 s to finish the last period; ±1 period)
frequency := period_count
```

### Restart and Acknowledge

These modes restart automatically: a new measurement begins on the next trigger after the window completes, so they are not re-armed by hand. How the result is *read* decides whether the IN flag is cleared:

- **RDPIN** reads Z **and acknowledges** — it clears IN, so the next completed window can raise it again. Use RDPIN as the once-per-window read.
- **RQPIN** reads Z **quietly** — it does *not* clear IN. Use it to peek mid-stream without disturbing the IN-driven cadence; the matching RDPIN still does the acknowledge.

Reading with RDPIN each time IN rises gives exactly one fresh result per window, in lock-step with the hardware.


## 15.4 Combined Measurements

### Frequency and Duty Cycle Measurement

Using three pins simultaneously for complete signal characterization:

```spin2
CON
  _clkfreq = 200_000_000
  PIN_TIME = 20                               ' The signal; total time
  PIN_HIGH = 21                               ' Measures high time
  PIN_PERIODS = 22                            ' Counts periods
  ALL_THREE = PIN_TIME ADDPINS 2
  WINDOW_MS = 100                             ' 100ms measurement window
  WINDOW = _clkfreq / 1000 * WINDOW_MS

PUB measure_signal() | time_clks, high_clks, periods, freq, duty
  ' Configure all three in reset, two of them aimed at PIN_TIME
  PINFLOAT(ALL_THREE)
  WRPIN(PIN_TIME, P_COUNTER_TICKS)
  WRPIN(PIN_HIGH, P_COUNTER_HIGHS | P_MINUS1_A | P_MINUS1_B)
  WRPIN(PIN_PERIODS, P_COUNTER_PERIODS | P_MINUS2_A | P_MINUS2_B)
  WXPIN(ALL_THREE, WINDOW)
  WYPIN(ALL_THREE, %00)                       ' Rise to rise
  PINLOW(ALL_THREE)                           ' Start all three together

  REPEAT
    ' Wait for all measurements to complete
    REPEAT UNTIL PINREAD(PIN_TIME) AND PINREAD(PIN_HIGH) ...
                 AND PINREAD(PIN_PERIODS)

    ' Time inside periods, high time, and period count
    time_clks := RDPIN(PIN_TIME) & $7FFF_FFFF
    high_clks := RDPIN(PIN_HIGH) & $7FFF_FFFF
    periods := RDPIN(PIN_PERIODS) & $7FFF_FFFF

    ' Calculate frequency: periods / time
    freq := MULDIV64(periods, _clkfreq, time_clks)

    ' Calculate duty: high_time / total_time
    duty := MULDIV64(high_clks, 100, time_clks)

    DEBUG("Frequency: ", UDEC_(freq), " Hz")
    DEBUG("Duty cycle: ", UDEC_(duty), "%")
    DEBUG("Periods: ", UDEC_(periods))
    DEBUG("---")
```

> **All three cells must watch the same signal.** The signal is wired to `PIN_TIME` only, and the other two cells are aimed at that pin with input routing. These period-aligned modes measure from an A-input rise to a B-input rise (`Y = %00`), so **both** inputs are routed to the observed pin: `P_MINUS1_A | P_MINUS1_B` and `P_MINUS2_A | P_MINUS2_B` make a cell take its A *and* B input from the pin one or two below it. A cell watching a neighbor does not consume that pin; the observed pin stays free for its own use. (Route **both** inputs — verified on P2 silicon: with only A routed, each neighbor's B-input stays on its own idle pin, which never rises, so the period-aligned window never closes, the cell's IN flag stays low, and the `REPEAT UNTIL` never exits.)

### Why Three Measurements?

The measurement runs beyond X clocks to complete the final period, and it need not begin with one. `P_COUNTER_TICKS` reports the **actual** time inside the periods, so the calculations stay exact:

```formula
actual_frequency = MULDIV64(periods, sysclk, time_clks)
actual_duty = MULDIV64(high_clks, 100, time_clks)   ' percent
```

Dividing by the nominal X instead would leave an error of up to a period or more in each result.


## 15.5 PASM2 Implementation

### Period Measurement

```pasm2
CON
  _clkfreq = 200_000_000
  SIG_PIN = 20
  PERIODS_TO_MEASURE = 1000

DAT           org

              ' Configure period measurement
              dirl      #SIG_PIN                ' Reset smart pin
              wrpin     ##P_PERIODS_TICKS, #SIG_PIN
              wxpin     ##PERIODS_TO_MEASURE, #SIG_PIN
              wypin     #%00, #SIG_PIN          ' Rise to rise
              dirh      #SIG_PIN                ' Start measurement

.wait_done
              testp     #SIG_PIN wc             ' Check IN flag
        if_nc jmp       #.wait_done             ' Wait for completion

              rdpin     total_time, #SIG_PIN    ' Get total clock cycles

              ' Calculate single period time
              qdiv      total_time, ##PERIODS_TO_MEASURE
              getqx     period_time             ' Average period in clocks

              ' Calculate frequency: periods * sysclk / total time,
              ' with a 64-bit product so nothing is rounded early
              qmul      ##PERIODS_TO_MEASURE, ##_clkfreq
              getqx     product_lo
              getqy     product_hi
              setq      product_hi
              qdiv      product_lo, total_time
              getqx     freq                    ' Frequency in Hz

              jmp       #.wait_done             ' Continuous measurement

total_time    res       1
period_time   res       1
product_lo    res       1
product_hi    res       1
freq          res       1
```

### Time-Window Frequency Counter

```pasm2
CON
  _clkfreq = 200_000_000
  SIG_PIN = 20

DAT           org

              ' Configure 1-second window period counter
              dirl      #SIG_PIN
              wrpin     ##P_COUNTER_PERIODS, #SIG_PIN
              wxpin     ##_clkfreq, #SIG_PIN    ' 1-second window
              wypin     #%00, #SIG_PIN
              dirh      #SIG_PIN

.measure_loop
              testp     #SIG_PIN wc
        if_nc jmp       #.measure_loop

              rdpin     frequency, #SIG_PIN     ' Periods in about 1 second

              ' frequency now holds Hz, to within a period or so: the
              ' window runs on to finish the last period
              ' Process or display...

              jmp       #.measure_loop

frequency     res       1
```


## 15.6 Application Examples

### Example 1: Simple Frequency Counter

```spin2
CON
  _clkfreq = 200_000_000
  INPUT_PIN = 20
  GATE_TIME_MS = 1000                         ' 1 second gate
  GATE_CLKS = _clkfreq / 1000 * GATE_TIME_MS

PUB frequency_counter() | periods, freq
  ' Count periods in a window of at least GATE_TIME_MS
  PINSTART(INPUT_PIN, P_COUNTER_PERIODS, GATE_CLKS, %00)

  DEBUG("Frequency Counter - gate ", UDEC_(GATE_TIME_MS), " ms")

  REPEAT
    REPEAT UNTIL PINREAD(INPUT_PIN)
    periods := RDPIN(INPUT_PIN) & $7FFF_FFFF
    freq := MULDIV64(periods, 1000, GATE_TIME_MS)
    DEBUG("Frequency: about ", UDEC_(freq), " Hz")
```

The reading is approximate, because the gate runs on past GATE_TIME_MS to finish the last period. Where that matters, §15.4 measures the actual time as well.

### Example 2: RPM Measurement

```spin2
CON
  _clkfreq = 200_000_000
  TACH_PIN = 20
  PULSES_PER_REV = 2                          ' 2 magnets on wheel

PUB measure_rpm() | rev_clks, rpm
  ' Time one whole turn: PULSES_PER_REV periods
  PINSTART(TACH_PIN, P_PERIODS_TICKS, PULSES_PER_REV, %00)

  REPEAT
    REPEAT UNTIL PINREAD(TACH_PIN)
    rev_clks := RDPIN(TACH_PIN) & $7FFF_FFFF

    IF rev_clks == 0                          ' Over 10.7 s for one turn
      rpm := 0
    ELSE
      rpm := MULDIV64(60, _clkfreq, rev_clks)

    DEBUG("RPM: ", UDEC_(rpm))
```

Timing a whole turn gives a fine reading at any speed, and uneven spacing between the magnets cancels out. Counting pulses in a 100 ms window would instead move in steps of 300 RPM with two magnets, since one more pulse in 100 ms is ten more per second. A wheel that stops produces no more periods, so IN does not rise again and the loop waits; a program that must report a stop needs a time limit on the wait (Chapter 13, §13.2).

### Example 3: PWM Analyzer

```spin2
CON
  _clkfreq = 200_000_000
  PWM_PIN = 20
  NUM_PERIODS = 50                            ' Average over 50 periods

PUB pwm_analyzer() | both, total_time, high_time, freq, duty, period_ns
  ' Use period-based measurement for PWM analysis.
  ' PWM_PIN reads its own pin; PWM_PIN+1 is aimed at PWM_PIN
  ' with both-input routing so both watch the same signal.
  both := PWM_PIN ADDPINS 1
  PINFLOAT(both)                              ' Hold both in reset
  WRPIN(PWM_PIN, P_PERIODS_TICKS)
  WRPIN(PWM_PIN+1, P_PERIODS_HIGHS | P_MINUS1_A | P_MINUS1_B)
  WXPIN(both, NUM_PERIODS)
  WYPIN(both, %00)                            ' Rise to rise
  PINLOW(both)                                ' Start both together

  DEBUG("PWM Analyzer - averaging ", UDEC_(NUM_PERIODS), " periods")

  REPEAT
    REPEAT UNTIL PINREAD(PWM_PIN) AND PINREAD(PWM_PIN+1)

    total_time := RDPIN(PWM_PIN) & $7FFF_FFFF
    high_time := RDPIN(PWM_PIN+1) & $7FFF_FFFF

    ' Calculate frequency
    freq := MULDIV64(NUM_PERIODS, _clkfreq, total_time)

    ' Calculate duty cycle
    duty := MULDIV64(high_time, 1000, total_time) ' 0.1% resolution

    ' Calculate period in nanoseconds
    period_ns := MULDIV64(total_time, 1000, ...
                 NUM_PERIODS * (_clkfreq / 1_000_000))

    DEBUG("Frequency: ", UDEC_(freq), " Hz")
    DEBUG("Duty cycle: ", UDEC_(duty/10), ".", UDEC_(duty//10), "%")
    DEBUG("Period: ", UDEC_(period_ns), " ns")
    DEBUG("---")
```

### Example 4: Precision Oscillator Calibration

```{.spin2 caption="ch15-oscillator-calibration.spin2"}
CON
  _clkfreq = 200_000_000
  REF_PIN = 20                        ' Reference signal, at 3.3 V
  TARGET_HZ = 10_000_000              ' What the reference should be
  NUM_PERIODS = 1_000_000             ' 0.1 s at 10 MHz

  RISE_TO_RISE = %00                  ' Y: how one period is marked
  TIME_MASK = $7FFF_FFFF              ' RDPIN() puts C in bit 31
  PPM_SCALE = 1_000_000

PUB main() | clocks, measured_hz, error_hz, error_ppm
  PINSTART(REF_PIN, P_PERIODS_TICKS, NUM_PERIODS, RISE_TO_RISE)

  DEBUG("Oscillator Calibration")
  DEBUG("Target: ", UDEC_(TARGET_HZ), " Hz")

  repeat
    repeat until PINREAD(REF_PIN)     ' Waits while no signal arrives
    clocks := RDPIN(REF_PIN) & TIME_MASK

    if clocks == 0                    ' Reached the counter's limit
      DEBUG("Reference too slow to measure")
      next

    measured_hz := MULDIV64(NUM_PERIODS, _clkfreq, clocks)
    error_hz := ABS(measured_hz - TARGET_HZ)
    error_ppm := MULDIV64(error_hz, PPM_SCALE, TARGET_HZ)
    if measured_hz < TARGET_HZ
      error_ppm := -error_ppm

    DEBUG("Measured: ", UDEC_(measured_hz), " Hz")
    DEBUG("Error: ", SDEC_(error_ppm), " ppm")
```

A million periods of 10 MHz last 20 million clocks at 200 MHz, so one clock of uncertainty is 0.05 ppm. Ten thousand periods would make it 5 ppm. The error reported is the difference between the reference and the P2's own oscillator, so a trusted reference shows how far off the P2's clock is.


## 15.7 Precision Considerations

### Measurement Resolution

| Mode | Resolution | Accuracy |
|------|------------|----------|
| P_PERIODS_TICKS | 1 clock cycle | ±1 clock per measurement, so ±1/X clock in the average period |
| P_COUNTER_PERIODS | 1 period | ±1 period per window |

**Improving Precision:**

- Increase measurement periods (X) for period-based modes
- Increase time window for time-based modes
- Use higher sysclk frequency

### Error Sources

| Source | Effect | Mitigation |
|--------|--------|------------|
| Quantization | ±1 clock cycle | Measure more periods |
| Trigger jitter | Random error | Use Schmitt trigger input |
| Clock accuracy | Systematic error | Use calibrated crystal |
| Period variation | Averaged out | Measure multiple periods |

### Gate Time vs Resolution

A period-counting frequency measurement (P_COUNTER_PERIODS) resolves to ±1 period per gate, so its *absolute* resolution is `1 / gate_time` — the same number of hertz at every input frequency. The *relative* resolution then scales with frequency: the same 100 Hz step is 10 % of a 1 kHz reading but only 0.01 % of a 1 MHz reading.

| Gate Time | Absolute resolution | Relative at 1 kHz | Relative at 1 MHz |
|-----------|---------------------|-------------------|-------------------|
| 10 ms | 100 Hz | 10% | 0.01% |
| 100 ms | 10 Hz | 1% | 0.001% |
| 1 second | 1 Hz | 0.1% | 0.0001% |


## 15.8 Mode Selection Guide

### Choose P_PERIODS_TICKS (%10011) When:

- Signal frequency is approximately known
- Precise period measurement needed
- Consistent number of samples required
- Measuring periodic signals (clocks, PWM)

### Choose P_PERIODS_HIGHS (%10100) When:

- Duty cycle measurement needed
- Averaging duty over multiple periods
- Signal quality analysis required

### Choose P_COUNTER_PERIODS (%10111) When:

- Frequency is unknown or variable
- Need consistent update rate
- Simple frequency counting application
- Event rate measurement

### Choose P_COUNTER_TICKS (%10101) When:

- Need actual measurement duration
- Combining with P_COUNTER_PERIODS for precision
- Time-windowed period analysis

### Choose P_COUNTER_HIGHS (%10110) When:

- Duty cycle in time window needed
- Combining with other time-window modes
- Variable frequency duty analysis


## 15.9 Quick Reference

### Mode Constants

| Mode | Constant | Description |
|------|----------|-------------|
| %10011 | P_PERIODS_TICKS | For X periods, count clock cycles |
| %10100 | P_PERIODS_HIGHS | For X periods, count A-high cycles |
| %10101 | P_COUNTER_TICKS | In X clocks, count period time |
| %10110 | P_COUNTER_HIGHS | In X clocks, count A-high time |
| %10111 | P_COUNTER_PERIODS | In X clocks, count periods |

### Trigger Sensitivity (Y[1:0])

| Value | Trigger |
|-------|---------|
| %00 | A-rise to B-rise |
| %01 | A-rise to B-edge |
| %10 | A-edge to B-rise |
| %11 | A-edge to B-edge |

### Common Modifiers

| Modifier | Function |
|----------|----------|
| (default) | B reads the same pin as A — single-pin measurement |
| P_PLUS1_B | Use next pin as B-input |
| P_MINUS1_B | Use previous pin as B-input |
| P_FILT1_AB | Add input filtering |

### Frequency Formulas

**From period measurement (P_PERIODS_TICKS):**
```formula
frequency = MULDIV64(num_periods, sysclk, rdpin_value)
```

**From period count and actual time (P_COUNTER_PERIODS with P_COUNTER_TICKS):**
```formula
frequency = MULDIV64(periods, sysclk, counter_ticks)
```

**From period count alone (approximate: the window runs slightly long, ±1 period):**
```formula
frequency ≈ MULDIV64(rdpin_value, sysclk, window_clocks)
frequency ≈ rdpin_value            ' For a 1-second window
```

Each `rdpin_value` above is the RDPIN() result with bit 31 cleared (§15.1).

### Duty Cycle Formulas

**From period-based modes:**
```formula
duty_percent = MULDIV64(high_time, 100, total_time)
```
Where:

- high_time = RDPIN from P_PERIODS_HIGHS
- total_time = RDPIN from P_PERIODS_TICKS


*This chapter covered period and frequency measurement modes. For ADC input, see Chapter 16. For serial reception, see Chapter 17.*
