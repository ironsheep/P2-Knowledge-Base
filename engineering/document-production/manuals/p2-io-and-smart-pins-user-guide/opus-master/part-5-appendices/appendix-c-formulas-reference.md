# Appendix C: Formulas Reference

This appendix collects the mathematical formulas from the P2 I/O & Smart Pins User Guide in a single quick-reference location.


## NCO Frequency Generation

### Output Frequency from Y Value

**Formula:**
```formula
frequency = (Y × sysclk) / (X[15:0] × 2^32)
```

For X[15:0] = 1 (maximum update rate):
```formula
frequency = (Y × sysclk) / 2^32
```

**Variables:**

- `frequency`: Output frequency in Hz
- `Y`: NCO frequency control word (32-bit)
- `sysclk`: System clock frequency in Hz
- `X[15:0]`: Base period (1 for maximum resolution)

**Worked Example (1 kHz at 200 MHz):**
```formula
frequency = 1000 Hz
sysclk = 200,000,000 Hz
Y = (1000 × 4,294,967,296) / 200,000,000
Y = 21,475 (nearest whole number; FRAC gives 21,474)
```

**Note:** Frequency resolution is sysclk / 2^32^ (~0.047 Hz at 200 MHz).


### Y Value from Desired Frequency

**Formula:**
```formula
Y = (frequency × 2^32) / sysclk
```

In Spin2:
```spin2
y_value := frequency FRAC _clkfreq
```

**Worked Example (10 kHz at 200 MHz):**
```formula
Y = (10,000 × 4,294,967,296) / 200,000,000
Y = 214,748
```


## PWM Output

### PWM Frequency (Triangle Mode)

**Formula:**
```formula
PWM_frequency = sysclk / (2 × X[31:16] × X[15:0])
```

**Variables:**

- `X[31:16]`: Frame period (counter range), 16 bits: 65,535 or less
- `X[15:0]`: Base period (clocks per counter update), also 16 bits

**Worked Example (1 kHz PWM at 200 MHz):** a base period of 1 would need a frame of 100,000, which does not fit 16 bits. A base period of 2 brings it to 50,000:
```formula
PWM_frequency = 200,000,000 / (2 × 50,000 × 2) = 1000 Hz
```


### PWM Frequency (Sawtooth Mode)

**Formula:**
```formula
PWM_frequency = sysclk / (X[31:16] × X[15:0])
```

**Worked Example (20 kHz PWM at 200 MHz):**
```formula
X[31:16] = 200,000,000 / 20,000 = 10,000
PWM_frequency = 200,000,000 / (10,000 × 1) = 20,000 Hz
```


### PWM Duty Cycle

**Formula:**
```formula
duty_percent = (Y[15:0] / X[31:16]) × 100%
```

**Worked Example (50% duty with frame=10,000):**
```formula
Y = 10,000 × 50 / 100 = 5,000
duty_percent = (5,000 / 10,000) × 100% = 50%
```


### PWM Resolution (Bits)

**Formula:**
```formula
resolution_bits = log2(X[31:16])
```

| Frame Period | Resolution |
|--------------|------------|
| 256 | 8 bits |
| 1024 | 10 bits |
| 4096 | 12 bits |
| 65535 | 16 bits |


## Serial Communication (UART)

### Baud Rate Timing

**Formula (Basic):**
```formula
X[31:16] = sysclk / baud_rate
```

**Formula (With Fractional Precision):**
```formula
X = ((sysclk × 65536 / baud_rate) & $FFFFFC00) | (data_bits - 1)
```

**Variables:**

- `X[31:16]`: Integer bit period in clocks
- `X[15:10]`: Fractional adjustment (1/64 clock), used only when X[31:26] = 0, that is, for bit periods under 1024 clocks
- `X[4:0]`: Data-bit count, encoded as N−1 (write 0–31 to select 1–32 bits; e.g. write 7 for an 8-bit word)
- `baud_rate`: Desired baud rate in bits/second

**Worked Example (115200 baud at 200 MHz):**
```formula
X[31:16] = 200,000,000 / 115,200 = 1736 clocks/bit
bit_period = 1736 × 65536 = 113,770,496
X = ($06C8_0000 | 7) = $06C8_0007  (8 data bits: field = N-1 = 7)
```


### Baud Rate Error

**Formula:**
```formula
actual_baud = sysclk / round(sysclk / target_baud)
error_percent = abs(actual_baud - target_baud) / target_baud × 100%
```

**Note:** UART typically tolerates ±2-3% baud rate error.


## ADC (Analog Input)

### ADC Sample Rate

**Formula:**
```formula
sample_rate = sysclk / 2^(X[3:0])
```

**Variables:**

- `X[3:0]`: Sample period exponent — 4-bit field, period = 2^X[3:0]^ clocks (useful range 1-13 for SINC2 Sampling; exponents 14-15 overflow)

**Worked Example (8-bit SINC2 at 200 MHz):**
```formula
X[3:0] = 7  (128 clocks)
sample_rate = 200,000,000 / 128 = 1,562,500 Hz
```

| Resolution | X[3:0] | Period | Sample Rate at 200 MHz |
|------------|--------|--------|------------------------|
| 8 bits | %0111 | 128 clocks | 1.56 MHz |
| 10 bits | %1001 | 512 clocks | 390 kHz |
| 12 bits | %1011 | 2048 clocks | 97.6 kHz |
| 14 bits | %1101 | 8192 clocks | 24.4 kHz |


### ADC Voltage Conversion

**Formula:**
```formula
voltage_mv = (sample - GIO) × VIO_mv / (VIO - GIO)
```

**Variables:**

- `sample`: Reading with P_ADC_1X
- `GIO`, `VIO`: Readings of the same pin with P_ADC_GIO and P_ADC_VIO, at the same mode and sample period
- `VIO_mv`: Actual voltage of the pin group's VIO supply, in millivolts

**Worked Example (8-bit readings: GIO 46, VIO 215, pin 130; VIO supply 3,300 mV):**
```formula
voltage_mv = (130 - 46) × 3300 / (215 - 46) = 1640 mV
```

**Rough estimate without calibration:** `(sample * 3300) / full_scale`, with full_scale = 2^bits^ − 1. Ground does not read 0 and VIO does not read full scale, so this can be off by hundreds of millivolts near either end. See Chapter 16, §16.3.


### ADC with Gain

Gain modes measure a window **centered on the ADC's mid-supply bias point (~VIO/2)**, narrowing ~3.16x per gain step — NOT a ground-referenced 0-to-max range. The windows below were **measured on P2 hardware** (representative single sample; vary part-to-part and with VIO/temperature — calibrate for absolute work). See Chapter 16, §16.2.

| Gain Mode | Gain Factor | Input window (measured, VIO ~3.3 V) |
|-----------|-------------|-------------------------------------|
| P_ADC_1X | 1 | 0-3.3 V (full rail) |
| P_ADC_3X | 3.16 | ~0.9-2.4 V |
| P_ADC_10X | 10 | ~1.4-1.9 V |
| P_ADC_30X | 31.6 | ~1.57-1.71 V |
| P_ADC_100X | 100 | ~1.61-1.66 V |


```{=latex}
\needspace{12\baselineskip}
```

## DAC (Analog Output)

### 8-bit DAC Voltage

**Formula:**
```formula
voltage = (DAC_value / 256) × V_full_scale
```

**Worked Example (DAC value 128, 3.3V range):**
```formula
voltage = (128 / 256) × 3.3V = 1.65V
```


### 16-bit DAC Voltage

**Formula:**
```formula
voltage = (DAC_value / 65536) × V_full_scale
```

The largest value the dithered modes accept is $FF00; anything above it is clipped to $FF00.

**Resolution:**

- 3.3V range: 3.3V / 65536 = 50.4 µV/LSB
- 2.0V range: 2.0V / 65536 = 30.5 µV/LSB

**Worked Example (DAC value 32768, 3.3V range):**
```formula
voltage = (32768 / 65536) × 3.3V = 1.65V
```

> **The 16-bit DAC is nominal — a temporal-averaging figure, not absolute accuracy.** The hardware DAC is 8-bit (256 levels ≈ 12.9 mV/step at 3.3 V); the dithered modes reach 16-bit *averaged over time*, so the µV/LSB values above are the ideal step size, not guaranteed accuracy. Real effective bits depend on output low-pass filtering and load (see §10.4).


### Voltage to DAC Value

**8-bit:**
```spin2
dac8 := (millivolts * 256 / 3300) <# 255
```

**16-bit:**
```spin2
dac16 := (millivolts * 65536 / 3300) <# $FF00
```


## Timing Measurement

### Frequency from Period

**Formula:**
```formula
frequency = sysclk / period_clocks
```

**Worked Example (period of 200,000 clocks at 200 MHz):**
```formula
frequency = 200,000,000 / 200,000 = 1000 Hz
```


### Period in Microseconds

**Formula:**
```formula
period_us = clocks / (sysclk / 1,000,000)
```

**Worked Example (1000 clocks at 200 MHz):**
```formula
period_us = 1000 / (200,000,000 / 1,000,000) = 1000 / 200 = 5 µs
```


### Duty Cycle

**Formula:**
```formula
duty_percent = (high_clocks × 100) / (high_clocks + low_clocks)
```

**Worked Example (high=3000, low=7000 clocks):**
```formula
duty_percent = (3000 × 100) / (3000 + 7000) = 30%
```


```{=latex}
\needspace{12\baselineskip}
```

## Period/Frequency Measurement

### Frequency from Period Ticks

**Formula (P_PERIODS_TICKS):**
```formula
frequency = (num_periods × sysclk) / rdpin_value
```

**Variables:**

- `num_periods`: X register value (periods measured)
- `rdpin_value`: Total clocks for all periods

**Worked Example (100 periods, 2,000,000 clocks at 200 MHz):**
```formula
frequency = (100 × 200,000,000) / 2,000,000 = 10,000 Hz
```


### Frequency from Period Count

**Formula (P_COUNTER_PERIODS with 1-second window):**
```formula
frequency ≈ rdpin_value
```

**General Formula:**
```formula
frequency ≈ (rdpin_value × sysclk) / window_clocks
```

Both are approximate, because the window runs on to finish the last period. Dividing by a concurrent P_COUNTER_TICKS result in place of `window_clocks` gives the exact ratio (Chapter 15, §15.4).


### Duty Cycle from Period Modes

**Using P_PERIODS_TICKS and P_PERIODS_HIGHS:**
```formula
duty_percent = (high_time × 100) / total_time
```

Where:

- `high_time` = RDPIN from P_PERIODS_HIGHS
- `total_time` = RDPIN from P_PERIODS_TICKS


```{=latex}
\needspace{12\baselineskip}
```

## Quadrature Encoder

### Position to Degrees

**Formula:**
```formula
degrees = (position × 360) / counts_per_revolution
```

**Variables:**

- `position`: Quadrature count from RDPIN
- `counts_per_revolution`: 4 × encoder lines per revolution

**Worked Example (1000 line encoder, position 1000):**
```formula
counts_per_revolution = 4 × 1000 = 4000
degrees = (1000 × 360) / 4000 = 90°
```


### Velocity (Steps per Period)

**Formula:**
```formula
rpm = (steps_per_period × 60 × (1000 / period_ms)) / counts_per_revolution
```

**Worked Example (500 steps in 100ms, 4000 counts/rev):**
```formula
rpm = (500 × 60 × 10) / 4000 = 75 RPM
```


## Common sysclk Values

The last column of each PWM table is the sawtooth frame length in clocks: base period times frame period. Each of the two is a 16-bit field, so a length above 65,535 is split between them. For example, 2,000,000 clocks is a base period of 40 with a frame period of 50,000.

### Pre-Calculated Values at 200 MHz

| Frequency | NCO Y Value | Sawtooth Base × Frame |
|-----------|-------------|---------------------|
| 100 Hz | 2,147 | 2,000,000 |
| 1 kHz | 21,475 | 200,000 |
| 10 kHz | 214,748 | 20,000 |
| 100 kHz | 2,147,484 | 2,000 |
| 1 MHz | 21,474,836 | 200 |

### Common Baud Rates at 200 MHz

| Baud Rate | X[31:16] | Error |
|-----------|----------|-------|
| 9600 | 20833 | 0.00% |
| 19200 | 10417 | 0.00% |
| 38400 | 5208 | 0.01% |
| 57600 | 3472 | 0.01% |
| 115200 | 1736 | 0.01% |
| 230400 | 868 | 0.01% |
| 460800 | 434 | 0.01% |
| 921600 | 217 | 0.01% |
| 1000000 | 200 | 0.00% |

### ADC Resolution vs Speed at 200 MHz

See the **ADC Sample Rate** table above (resolution, X[3:0], period, and rate
in one place).


### Pre-Calculated Values at 250 MHz

| Frequency | NCO Y Value | Sawtooth Base × Frame |
|-----------|-------------|---------------------|
| 100 Hz | 1,718 | 2,500,000 |
| 1 kHz | 17,180 | 250,000 |
| 10 kHz | 171,799 | 25,000 |
| 100 kHz | 1,717,987 | 2,500 |
| 1 MHz | 17,179,869 | 250 |

### Common Baud Rates at 250 MHz

| Baud Rate | X[31:16] | Error |
|-----------|----------|-------|
| 9600 | 26042 | 0.00% |
| 19200 | 13021 | 0.00% |
| 38400 | 6510 | 0.01% |
| 57600 | 4340 | 0.01% |
| 115200 | 2170 | 0.01% |
| 230400 | 1085 | 0.01% |
| 460800 | 543 | 0.09% |
| 921600 | 271 | 0.10% |
| 1000000 | 250 | 0.00% |


### Pre-Calculated Values at 300 MHz

| Frequency | NCO Y Value | Sawtooth Base × Frame |
|-----------|-------------|---------------------|
| 100 Hz | 1,432 | 3,000,000 |
| 1 kHz | 14,317 | 300,000 |
| 10 kHz | 143,166 | 30,000 |
| 100 kHz | 1,431,656 | 3,000 |
| 1 MHz | 14,316,558 | 300 |

### Common Baud Rates at 300 MHz

| Baud Rate | X[31:16] | Error |
|-----------|----------|-------|
| 9600 | 31250 | 0.00% |
| 19200 | 15625 | 0.00% |
| 38400 | 7813 | 0.01% |
| 57600 | 5208 | 0.01% |
| 115200 | 2604 | 0.01% |
| 230400 | 1302 | 0.01% |
| 460800 | 651 | 0.01% |
| 921600 | 326 | 0.15% |
| 1000000 | 300 | 0.00% |

### Pre-Calculated Values at 350 MHz

| Frequency | NCO Y Value | Sawtooth Base × Frame |
|-----------|-------------|---------------------|
| 100 Hz | 1,227 | 3,500,000 |
| 1 kHz | 12,271 | 350,000 |
| 10 kHz | 122,713 | 35,000 |
| 100 kHz | 1,227,134 | 3,500 |
| 1 MHz | 12,271,335 | 350 |

### Common Baud Rates at 350 MHz

| Baud Rate | X[31:16] | Error |
|-----------|----------|-------|
| 9600 | 36458 | 0.00% |
| 19200 | 18229 | 0.00% |
| 38400 | 9115 | 0.00% |
| 57600 | 6076 | 0.01% |
| 115200 | 3038 | 0.01% |
| 230400 | 1519 | 0.01% |
| 460800 | 760 | 0.06% |
| 921600 | 380 | 0.06% |
| 1000000 | 350 | 0.00% |


## Accuracy Notes

### NCO Frequency

- Resolution: sysclk / 2^32^
- At 200 MHz: ~0.047 Hz resolution
- Maximum frequency: sysclk / 2 (Nyquist limit)

### PWM

- Resolution determined by frame period
- Maximum useful resolution: 16 bits (frame = 65535)
- Duty cycle error: 1/frame × 100%

### UART Baud

- Error should be <3% for reliable communication
- Fractional timing (X[15:10]) provides <0.01% error, and acts only for bit periods under 1024 clocks
- Both transmitter and receiver errors accumulate

### ADC

- SINC2 sampling provides power-of-2 sample periods only
- SINC3 limited to 512 clocks maximum period
- Oversampling 4× provides ~1 additional bit resolution

### DAC

- 8-bit native resolution (256 levels)
- 16-bit dithered resolution requires low-pass filtering
- Output accuracy depends on power supply and loading


*This appendix provides formula reference. For P_ constants, see Appendix B. For mode comparisons, see Appendix D.*
