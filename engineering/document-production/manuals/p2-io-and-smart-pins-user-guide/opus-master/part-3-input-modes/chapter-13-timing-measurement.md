# Chapter 13: Timing Measurement {#ch13}

This chapter covers smart pin modes for measuring time intervals: **P_STATE_TICKS** (%10000) for timing both high and low states, **P_HIGH_TICKS** (%10001) for timing high states only, and **P_EVENTS_TICKS** (%10010) for event timing and timeout detection.


## 13.1 Timing Measurement Overview

### P2 Timing Capabilities

The P2 smart pin timing modes provide hardware-based time measurement with clock-cycle resolution. All measurements are in system clock cycles.

| Mode | Function | Trigger |
|------|----------|---------|
| P_STATE_TICKS | Both high and low durations | Every transition |
| P_HIGH_TICKS | High state duration only | High-to-low transition |
| P_EVENTS_TICKS | Time N events or timeout | Event count or timeout |

### Resolution and Range

At 200 MHz sysclk:

- Resolution: 5 ns (1 clock cycle)
- Maximum measurement: $80000000 clocks = 10.74 seconds
- Overflow behavior: Z saturates at $80000000 (the masked Spin2 result is then 0, see §13.2)

### Divide-by-Zero-Safe Preload

On reset (DIR=0), **all three timing modes preload Z to $0000_0001, not 0.** Software that reads Z before the first measurement completes therefore gets 1, never zero — which keeps a naive `period / Z` calculation from dividing by zero on the first window. A count that reaches its limit is the exception: in Spin2 it reads as 0 (see §13.2).

### Common Applications

- PWM duty cycle analysis
- Pulse width measurement
- Frequency measurement
- Protocol timing verification
- Timeout/watchdog monitoring


## 13.2 P_STATE_TICKS Mode (%10000)

### Function

P_STATE_TICKS continuously measures the duration of each logic state (both high and low). On every transition, the previous state's duration is captured in Z and the state type is stored in the C flag.

### Operation

```{=latex}
\DiagPulseWidthMeas
```

### Configuration

| Register | Purpose |
|----------|---------|
| X | Not used |
| Y | Not used |
| Z | Duration of previous state (clocks) |
| C flag | Previous state (1=was high, 0=was low) |
| IN flag | Raised on every transition |

On reset (DIR=0), IN is low and Z preloads to 1 — see §13.1.

**Bit 31 depends on how Z is read.** This applies to all three modes:

- **In Spin2,** RDPIN() and RQPIN() put the C flag in bit 31, and `& $7FFF_FFFF` clears it. In P_STATE_TICKS that flag is the timed state (1 = high). A count at the $8000_0000 limit reads as **0** after the mask, so test for 0 before dividing by a count.
- **In PASM2,** RDPIN returns all 32 bits of Z. Bit 31 set means the count reached its limit, and the timed state of P_STATE_TICKS is in the C flag, read with WC.

### Waiting for a Report

**The first report can be partial.** On a signal that is already running, the first report covers only the time since the smart pin was enabled. The listings in this chapter discard it. When the program waits for a single pulse, the first report is the one to keep.

**A wait on IN has no end of its own.** If the signal stops, or a PWM signal goes to 0 % or 100 %, IN never rises. Where that can happen, replace the bare wait with a timed one:

```spin2
PUB wait_in(pin, wait_ms) : ready | started
  ' Returns FALSE if IN has not risen within wait_ms
  started := GETMS()
  repeat until PINREAD(pin)
    if GETMS() - started >= wait_ms
      return FALSE
  ready := TRUE
```

### Reading Measurements

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  INPUT_PIN = 20

PUB measure_states() | duration, was_high
  PINFLOAT(INPUT_PIN)
  WRPIN(INPUT_PIN, P_STATE_TICKS)
  PINLOW(INPUT_PIN)                        ' Enable

  repeat until PINREAD(INPUT_PIN)          ' Discard the first report
  AKPIN(INPUT_PIN)

  repeat
    repeat until PINREAD(INPUT_PIN)        ' Wait for transition
    duration := RDPIN(INPUT_PIN)

    ' Check C flag (bit 31 of RDPIN result indicates C)
    was_high := (duration >> 31) & 1
    duration &= $7FFFFFFF                  ' Mask off C flag

    if was_high
      DEBUG("High time: ", UDEC_(duration), " clocks")
    else
      DEBUG("Low time: ", UDEC_(duration), " clocks")
```

```{=latex}
\pagebreak[2]
```

**Enabling the smart pin.** The line marked *Enable* just sets DIR = 1 — PINLOW, PINHIGH, and DIRH all do this, and the OUT level is irrelevant in input modes (see Ch3 §3.4).

**PINREAD here means the IN flag.** In the wait loop, `PINREAD(INPUT_PIN)` returns the smart pin's IN flag (measurement-ready), *not* the pin's logic level as it did in Ch12 §12.2 — the same method carries two meanings depending on whether the pin is in smart-pin mode (see Ch3 §3.3 and Ch5 §5.1).

**PASM2:**
```pasm2
              dirl      #INPUT_PIN
              wrpin     ##P_STATE_TICKS, #INPUT_PIN
              dirh      #INPUT_PIN

.first        testp     #INPUT_PIN wc       ' Discard the first report
        if_nc jmp       #.first
              akpin     #INPUT_PIN
              nop                           ' 2 clocks for IN to drop

.loop         testp     #INPUT_PIN wc       ' Wait for IN flag
        if_nc jmp       #.loop

              rdpin     duration, #INPUT_PIN wc  ' Read duration, C=state
        if_c  mov       high_time, duration
        if_nc mov       low_time, duration

              jmp       #.loop
```

### PWM Analysis Example

```spin2
CON
  _clkfreq = 200_000_000
  PWM_PIN = 20

VAR
  long high_time, low_time

PUB analyze_pwm() : frequency, duty_percent | duration
  PINFLOAT(PWM_PIN)
  WRPIN(PWM_PIN, P_STATE_TICKS | P_SCHMITT_A)
  PINLOW(PWM_PIN)

  repeat until PINREAD(PWM_PIN)            ' Discard the first report
  AKPIN(PWM_PIN)

  ' Get one complete cycle
  repeat 2
    repeat until PINREAD(PWM_PIN)
    ' Read once: bit 31 = C (state), bits[30:0] = ticks
    duration := RDPIN(PWM_PIN)
    if duration & $8000_0000               ' C flag = was high
      high_time := duration & $7FFF_FFFF
    else
      low_time := duration & $7FFF_FFFF

  ' Calculate results
  frequency := _clkfreq / (high_time + low_time)
  duty_percent := MULDIV64(high_time, 100, high_time + low_time)
```


## 13.3 P_HIGH_TICKS Mode (%10001)

### Function

P_HIGH_TICKS measures only the duration of high states. On each high-to-low transition, the high time is captured in Z and IN is raised. Low periods are ignored.

### Operation

```{=latex}
\DiagHighTicksMeas
```

### Configuration

| Register | Purpose |
|----------|---------|
| X | Not used |
| Y | Not used |
| Z | Duration of previous high state (clocks) |
| IN flag | Raised on high-to-low transition |

On reset (DIR=0), IN is low and Z preloads to 1 (see §13.1). Z saturates at $8000_0000; §13.2 describes how that reads in Spin2 and in PASM2.

### Pulse Width Measurement

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  PULSE_PIN = 20

PUB measure_pulse_width() : width_us | clocks
  PINFLOAT(PULSE_PIN)
  WRPIN(PULSE_PIN, P_HIGH_TICKS)
  PINLOW(PULSE_PIN)

  ' Wait for one pulse to complete. On a repeating signal,
  ' discard the first report
  repeat until PINREAD(PULSE_PIN)

  clocks := RDPIN(PULSE_PIN) & $7FFF_FFFF
  width_us := clocks / (_clkfreq / 1_000_000)
```

**PASM2:**
```pasm2
              dirl      #PULSE_PIN
              wrpin     ##P_HIGH_TICKS, #PULSE_PIN
              dirh      #PULSE_PIN

.wait         testp     #PULSE_PIN wc
        if_nc jmp       #.wait

              rdpin     pulse_width, #PULSE_PIN  ' $8000_0000 = limit
```

### Servo Pulse Measurement

A hobby servo takes one pulse every 20 ms. A 1.5 ms pulse is the center; the range on either side depends on the servo (see Ch9, Example 2). This listing measures the pulse a receiver or controller sends:

```spin2
CON
  _clkfreq = 200_000_000
  SERVO_PIN = 20

PUB read_servo_pulse() : position_us | clocks
  PINFLOAT(SERVO_PIN)
  WRPIN(SERVO_PIN, P_HIGH_TICKS | P_SCHMITT_A)
  PINLOW(SERVO_PIN)

  repeat until PINREAD(SERVO_PIN)          ' Discard the first report
  AKPIN(SERVO_PIN)
  repeat until PINREAD(SERVO_PIN)

  clocks := RDPIN(SERVO_PIN) & $7FFF_FFFF
  position_us := clocks / (_clkfreq / 1_000_000)

  ' 1500 µs = center. Nominal range for 180° of travel: 500-2500 µs
```

### Measuring Low Periods

Use P_INVERT_A to measure low periods instead:

```spin2
' Measure low time by inverting input
WRPIN(pin, P_HIGH_TICKS | P_INVERT_A)
```


## 13.4 P_EVENTS_TICKS Mode (%10010)

### Function

P_EVENTS_TICKS operates in two modes controlled by Y[2]:

- **Event timing (Y[2]=0)**: Measures time for X events to occur
- **Timeout detection (Y[2]=1)**: Detects when no event occurs within X clocks

On reset (DIR=0), IN is low and Z preloads to 1 in both sub-modes (see §13.1).

### Event Type Selection

Y[1:0] selects what constitutes an event:

| Y[1:0] | Event Type |
|--------|------------|
| %00 | A-input high (level) |
| %01 | A-input rising edge |
| %1x | A-input any edge |

### Event Timing Mode (Y[2]=0)

Measures time until X events occur:

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  FREQ_PIN = 20

PUB measure_frequency() : freq_hz | events, clocks
  events := 100                            ' Time 100 edges
  clocks := measure_clocks(events)
  if clocks                                ' 0 = count hit its limit
    freq_hz := MULDIV64(_clkfreq, events, clocks)

PUB measure_clocks(events) : clocks
  PINFLOAT(FREQ_PIN)
  WRPIN(FREQ_PIN, P_EVENTS_TICKS)
  WXPIN(FREQ_PIN, events)                  ' X = event count
  WYPIN(FREQ_PIN, %01)                     ' Y[1:0] = rising edge, Y[2]=0
  PINLOW(FREQ_PIN)

  repeat until PINREAD(FREQ_PIN)           ' The first result is timed
  clocks := RDPIN(FREQ_PIN)                ' from the start: discard it

  repeat until PINREAD(FREQ_PIN)           ' Wait for N events
  clocks := RDPIN(FREQ_PIN) & $7FFF_FFFF
```

MULDIV64 keeps the product in 64 bits; `_clkfreq * events` does not fit in 32.

**PASM2:**
```pasm2
              dirl      #FREQ_PIN
              wrpin     ##P_EVENTS_TICKS, #FREQ_PIN
              wxpin     #100, #FREQ_PIN     ' 100 events
              wypin     #%01, #FREQ_PIN     ' Rising edges
              dirh      #FREQ_PIN

.first        testp     #FREQ_PIN wc        ' Discard the first result
        if_nc jmp       #.first
              rdpin     period, #FREQ_PIN
              nop                           ' 2 clocks for IN to drop

.wait         testp     #FREQ_PIN wc
        if_nc jmp       #.wait

              rdpin     period, #FREQ_PIN   ' $8000_0000 = limit

              ' frequency = MULDIV64(sysclk, 100, period)
```

### Timeout Detection Mode (Y[2]=1)

Detects missing events (communication watchdog):

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  COMM_PIN = 20
  TIMEOUT_MS = 100                         ' 100ms timeout

PUB comm_watchdog() | timeout_clocks, elapsed
  timeout_clocks := (_clkfreq / 1000) * TIMEOUT_MS

  PINFLOAT(COMM_PIN)
  WRPIN(COMM_PIN, P_EVENTS_TICKS)
  WXPIN(COMM_PIN, timeout_clocks)          ' X = timeout clocks
  WYPIN(COMM_PIN, %101)              ' Y[2]=1 (timeout), Y[1:0]=01 (rise)
  PINLOW(COMM_PIN)

  repeat
    if PINREAD(COMM_PIN)                   ' IN flag = timeout occurred
      elapsed := RDPIN(COMM_PIN) & $7FFF_FFFF
      DEBUG("Comm timeout! ", UDEC_(elapsed), " clocks since last")
      handle_timeout()

    WAITMS(10)                             ' Check periodically

PUB handle_timeout()
  ' Application-specific timeout response —
  ' flash an LED, reset peripheral, etc.
```

**PASM2:**
```pasm2
              dirl      #COMM_PIN
              wrpin     ##P_EVENTS_TICKS, #COMM_PIN
              wxpin     ##20_000_000, #COMM_PIN   ' 100ms at 200MHz
              wypin     #%101, #COMM_PIN    ' Timeout on missing edge
              dirh      #COMM_PIN

.monitor      testp     #COMM_PIN wc        ' Check for timeout
        if_c  call      #timeout_handler
              jmp       #.monitor

timeout_handler
              rdpin     elapsed, #COMM_PIN  ' Clocks since last edge
              ret
```

### Continuous vs Retriggering

In timeout mode:

- Event resets timer and Z to 1
- Timeout raises IN and restarts timer; with no events, IN rises again every X + 1 clocks
- Z always contains clocks since last event

In event-timing mode (Y[2]=0), reading the result with **RDPIN** acknowledges the measurement, and the next one follows with no new WXPIN or WYPIN: the next result covers the next X events. **RQPIN** is only a quiet peek: it returns the current value *without* acknowledging, so it does not clear IN (see Ch15 §15.3).


## 13.5 Input Signal Routing

### Using Adjacent Pin Inputs

For signals on adjacent pins, use input routing constants:

| Constant | Source |
|----------|--------|
| P_PLUS1_A | Pin + 1 |
| P_MINUS1_A | Pin - 1 |
| P_PLUS2_A | Pin + 2 |
| P_MINUS2_A | Pin - 2 |
| P_PLUS3_A | Pin + 3 |
| P_MINUS3_A | Pin - 3 |

**Example:**
```spin2
' Measure signal on pin 21 using smart pin on pin 20
WRPIN(20, P_HIGH_TICKS | P_PLUS1_A)
```

### Input Conditioning for Timing

Always use input conditioning for reliable timing:

```spin2
' Add Schmitt trigger for clean edges
WRPIN(pin, P_STATE_TICKS | P_SCHMITT_A)

' Add filtering for noisy signals
WRPIN(pin, P_HIGH_TICKS | P_FILT1_AB)
```


## 13.6 Accuracy Analysis

### Measurement Resolution

| sysclk | Resolution | Max Measurable |
|--------|------------|----------------|
| 100 MHz | 10 ns | 21.47 s |
| 180 MHz | 5.56 ns | 11.93 s |
| 250 MHz | 4 ns | 8.59 s |
| 350 MHz | 2.86 ns | 6.14 s |

### Error Sources

**Quantization error:**

- ±1 clock cycle inherent uncertainty
- Relative error decreases with longer measurements

**For frequency measurement:**
```formula
error = 1 / (events × measured_period)

Example: 100 edges, 10 kHz signal, 200 MHz sysclk
period = 20,000 clocks per edge
total = 2,000,000 clocks
error = 1 / 2,000,000 = 0.00005% = 0.5 ppm
```

### Averaging for Accuracy

Measure multiple periods and average, using `measure_clocks()` from §13.4:

```spin2
PUB measure_frequency_averaged(events, samples) : freq | total
  total := 0                               ' Must stay below 2^32
  repeat samples
    total += measure_clocks(events)

  if total
    freq := MULDIV64(_clkfreq, events * samples, total)
```


## 13.7 Worked Examples

### Example 1: PWM Signal Analyzer

```spin2
CON
  _clkfreq = 200_000_000
  PWM_PIN = 20

VAR
  long frequency
  long duty_percent
  long high_us
  long low_us

PUB pwm_analyzer() | h_clocks, l_clocks, got_high, got_low, duration
  PINFLOAT(PWM_PIN)
  WRPIN(PWM_PIN, P_STATE_TICKS | P_SCHMITT_A)
  PINLOW(PWM_PIN)

  repeat until PINREAD(PWM_PIN)            ' Discard the first report
  AKPIN(PWM_PIN)

  got_high := false
  got_low := false

  ' Capture one complete cycle
  repeat until got_high AND got_low
    repeat until PINREAD(PWM_PIN)

    ' Read once: bit 31 = C (state), bits[30:0] = ticks
    duration := RDPIN(PWM_PIN)
    if duration & $8000_0000
      h_clocks := duration & $7FFF_FFFF
      got_high := true
    else
      l_clocks := duration & $7FFF_FFFF
      got_low := true

  ' Calculate results
  frequency := _clkfreq / (h_clocks + l_clocks)
  duty_percent := MULDIV64(h_clocks, 100, h_clocks + l_clocks)
  high_us := h_clocks / (_clkfreq / 1_000_000)
  low_us := l_clocks / (_clkfreq / 1_000_000)

  DEBUG("Frequency: ", UDEC_(frequency), " Hz")
  DEBUG("Duty: ", UDEC_(duty_percent), "%")
  DEBUG("High: ", UDEC_(high_us), " us")
  DEBUG("Low: ", UDEC_(low_us), " us")
```

### Example 2: Ultrasonic Distance Measurement

```{.spin2 caption="ch13-ultrasonic-distance.spin2"}
CON
  _clkfreq = 200_000_000
  TRIG_PIN = 20                       ' To the sensor's trigger input
  ECHO_PIN = 21                       ' From its echo output, at 3.3 V

  TRIGGER_US = 10                     ' Length of the trigger pulse
  US_PER_CM = 58                      ' Sound: 29 us per cm, each way
  ECHO_LIMIT_MS = 50                  ' Stop waiting after this long
  REPEAT_MS = 100                     ' Pause between measurements
  NO_ECHO = -1                        ' Result when no pulse arrived

  CLKS_PER_US = _clkfreq / 1_000_000
  COUNT_MASK = $7FFF_FFFF             ' RDPIN() puts C in bit 31

PUB main() | distance
  PINLOW(TRIG_PIN)
  repeat
    distance := measure_distance_cm()
    if distance == NO_ECHO
      DEBUG("No echo")
    else
      DEBUG("Distance: ", UDEC_(distance), " cm")
    WAITMS(REPEAT_MS)

PRI measure_distance_cm() : distance | started, echo_clks
' Trigger the sensor, and return the distance in cm or NO_ECHO.
  PINFLOAT(ECHO_PIN)
  WRPIN(ECHO_PIN, P_HIGH_TICKS | P_SCHMITT_A)
  PINLOW(ECHO_PIN)

  PINHIGH(TRIG_PIN)
  WAITUS(TRIGGER_US)
  PINLOW(TRIG_PIN)

  distance := NO_ECHO
  started := GETMS()
  repeat while GETMS() - started < ECHO_LIMIT_MS
    if PINREAD(ECHO_PIN)              ' IN rises when the pulse ends
      echo_clks := RDPIN(ECHO_PIN) & COUNT_MASK
      distance := echo_clks / CLKS_PER_US / US_PER_CM
      quit
```

### Example 3: PASM2 High-Speed Frequency Counter

```pasm2
CON
  _clkfreq = 200_000_000
  FREQ_PIN = 20

DAT           org

' Initialize frequency measurement
              dirl      #FREQ_PIN
              wrpin     ##P_EVENTS_TICKS, #FREQ_PIN
              wxpin     ##1000, #FREQ_PIN   ' 1000 edges
              wypin     #%11, #FREQ_PIN     ' Any edge
              dirh      #FREQ_PIN

.first        testp     #FREQ_PIN wc        ' Discard the first result
        if_nc jmp       #.first
              rdpin     period, #FREQ_PIN
              nop                           ' 2 clocks for IN to drop

' Measure loop
freq_loop
.wait         testp     #FREQ_PIN wc
        if_nc jmp       #.wait

              rdpin     period, #FREQ_PIN   ' $8000_0000 = limit

              ' 1000 any-edges span 500 signal periods:
              ' frequency = MULDIV64(sysclk, 500, period)
              ' Store to hub buffer (address passed in PTRA at coginit)
              wrlong    period, ptra

              ' The next measurement follows by itself
              jmp       #freq_loop

period        long      0
```

### Example 4: Communication Watchdog

```spin2
CON
  _clkfreq = 200_000_000
  RX_PIN = 63                              ' The programming port's RX
  TIMEOUT_MS = 500

VAR
  long comm_ok
  long last_timeout

PUB comm_monitor() | timeout_clocks, quiet
  timeout_clocks := (_clkfreq / 1000) * TIMEOUT_MS

  PINFLOAT(RX_PIN)
  WRPIN(RX_PIN, P_EVENTS_TICKS | P_SCHMITT_A)
  WXPIN(RX_PIN, timeout_clocks)
  WYPIN(RX_PIN, %111)                      ' Timeout on any edge
  PINLOW(RX_PIN)

  comm_ok := true

  repeat
    if PINREAD(RX_PIN)                     ' Timeout occurred
      AKPIN(RX_PIN)                        ' Acknowledge: lowers IN
      if comm_ok
        comm_ok := false
        last_timeout := GETMS()
        DEBUG("Communication lost!")
    elseif NOT comm_ok
      ' Clocks since the last edge; 0 means the count hit its limit
      quiet := RQPIN(RX_PIN) & $7FFF_FFFF
      if quiet > 0 AND quiet < timeout_clocks
        comm_ok := true
        DEBUG("Communication restored")

    WAITMS(50)
```

IN low does not mean the line has recovered: after an acknowledge, IN stays low until the next timeout even on a dead line. The count in Z tells the two apart, because only an event sets it back to 1.


## 13.8 Quick Reference

### Timing Mode Summary

| Mode | Constant | Measures | Trigger |
|------|----------|----------|---------|
| %10000 | P_STATE_TICKS | High and low times | Every edge |
| %10001 | P_HIGH_TICKS | High time only | High→low |
| %10010 | P_EVENTS_TICKS | N events or timeout | Configurable |

### P_EVENTS_TICKS Y Register

| Y[2:0] | Mode | Event Type |
|---------|------|------------|
| %000 | Time events | High level |
| %001 | Time events | Rising edge |
| %01x | Time events | Any edge |
| %100 | Timeout | High level |
| %101 | Timeout | Rising edge |
| %11x | Timeout | Any edge |

### Time Calculations

```formula
frequency = sysclk / period_clocks
period_us = clocks / (sysclk / 1,000,000)
period_ms = clocks / (sysclk / 1,000)
duty_percent = high_clocks * 100 / (high_clocks + low_clocks)
```

### Common Input Modifiers

| Constant | Effect |
|----------|--------|
| P_SCHMITT_A | Schmitt trigger input |
| P_INVERT_A | Invert input polarity |
| P_FILT1_AB | Add input filtering |
| P_PLUS1_A | Input from pin+1 |

### Limits

- Maximum measurement: $80000000 clocks
- At 200 MHz: 10.74 seconds
- Overflow behavior: Saturates at max value; a masked Spin2 read then returns 0


*This chapter covered timing measurement modes. For counting modes, see Chapter 14. For period measurement with more options, see Chapter 15.*
