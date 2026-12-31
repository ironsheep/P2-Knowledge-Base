```{=latex}
% Banner image at top (full width) with drop shadow for visual balance
\begin{tcolorbox}[
  enhanced,
  boxrule=1.5pt,
  colframe=gray!60,
  colback=white,
  drop shadow southeast,
  shadow={3pt}{-3pt}{1mm}{black!15},
  left=0pt, right=0pt, top=0pt, bottom=0pt,
  width=\textwidth,
  arc=0pt,
  outer arc=0pt
]
\includegraphics[width=\linewidth]{inbox/assets/book-artwork.png}
\end{tcolorbox}

\begin{center}
\vspace{0.6cm}
{\fontsize{36}{42}\selectfont\bfseries P2 I/O \& Smart Pins User Guide\par}
\vspace{0.3cm}
{\Large\itshape Complete P2 Pin I/O and Smart Pin Reference\par}
\vspace{0.6cm}
{\large \DocDate\par}
\vspace{0.2cm}
{\large\color{blue}Version \DocVersion\par}

\vfill
\begin{tcolorbox}[
  colback=gray!5,
  colframe=gray!40,
  boxrule=1pt,
  width=0.85\textwidth,
  center,
  title={\bfseries\color{black} User Guide Organization},
  colbacktitle=gray!15,
  coltitle=black
]
\textbf{Complete P2 Smart Pin Documentation}

\vspace{0.3cm}
\begin{minipage}[t]{0.45\textwidth}
\textbf{Part I: Fundamentals}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item Direct I/O Basics
\item Enhanced Direct I/O
\item Smart Pin Architecture
\item Configuration Instructions
\item Working with Smart Pins
\end{itemize}
\vspace{0.3cm}
\textbf{Part II: Output Modes}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item Digital Output
\item Pulse \& Transition
\item NCO Frequency/Duty
\item PWM Triangle/Sawtooth/SMPS
\item DAC Output
\item Serial Transmit
\end{itemize}
\end{minipage}%
\hfill%
\begin{minipage}[t]{0.50\textwidth}
\textbf{Part III: Input Modes}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item Digital Input
\item Timing Measurement
\item Counting Modes
\item Period/Frequency
\item ADC Input
\item Serial Receive
\end{itemize}
\vspace{0.3cm}
\textbf{Part IV: Special Modes}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item Repository Mode
\item USB Support
\end{itemize}
\vspace{0.3cm}
\textbf{Part V: Appendices}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item Intent Index
\item P\_ Constants Reference
\item Formulas \& Reference Tables
\item Mode Comparison Charts
\item Troubleshooting Guide
\item Complete Mode Reference
\item FPGA Board Differences
\end{itemize}
\end{minipage}
\end{tcolorbox}
\vspace{0.5cm}

{\small Iron Sheep Productions, LLC\par}
{\small P2 Knowledge Base Project\par}
\end{center}

\clearpage
\pagestyle{fancy}

\tableofcontents
\clearpage
\listoffigures
\clearpage
```

# Copyright and License

Copyright © 2026 Iron Sheep Productions, LLC and Parallax Inc.

This work is licensed under the Creative Commons Attribution–ShareAlike 4.0 International License (CC BY-SA 4.0).

You are free to:

- **Share** — copy and redistribute the material in any medium or format
- **Adapt** — remix, transform, and build upon the material for any purpose, even commercially

Under the following terms:

- **Attribution** — You must give appropriate credit, provide a link to the license, and indicate if changes were made.
- **ShareAlike** — If you remix, transform, or build upon the material, you must distribute your contributions under the same license as the original.

To view the full license, visit: https://creativecommons.org/licenses/by-sa/4.0/

## Trademarks

Parallax, Propeller, Spin, and the Parallax logo are trademarks of Parallax Inc. This license grants permissions under copyright only; it does not grant rights to use these trademarks, and adapted or redistributed copies must not imply endorsement by, or official status with, Iron Sheep Productions, LLC or Parallax Inc.


# Acknowledgments

This guide would not exist without the contributions of many individuals and organizations:

**Parallax Inc.** for creating the Propeller 2 microcontroller and providing comprehensive reference documentation that forms the foundation of this work.

**Chip Gracey** for the brilliant design of the P2 smart pin system and for maintaining detailed technical specifications.

**The P2 Community** for extensive testing, feedback, and real-world usage that has refined our understanding of the smart pin modes and identified critical details worth documenting.

**Jon Titus** for the *Propeller 2 Smart Pin Supplementary Documentation* — a commenting-enabled Google Doc that supplements the *Parallax Propeller 2 Documentation v35 - Rev B/C* with examples and further explanation — whose detailed smart pin mode descriptions informed and enriched much of this guide. Titus is also the historical designer of the 1974 Mark-8, one of the world's earliest personal hobbyist microcomputers.

This guide is a community-developed resource, created to make the P2's smart pin system more accessible to developers at all skill levels.


# How to Use This Guide

The P2 I/O & Smart Pins User Guide supports three distinct reading paths, each designed for different needs:

## Path 1: Learning Path (New to P2 I/O)

Readers unfamiliar with the P2 pin system should progress through Part I sequentially:

1. **Chapter 1: Direct I/O** - Fundamental pin control via DIR, OUT, and IN registers
2. **Chapter 2: Enhanced Direct I/O** - P_ constants for drive strength, input conditioning, and basic analog
3. **Chapter 3: Smart Pin Architecture** - The autonomous I/O concept and state machine
4. **Chapter 4: Smart Pin Configuration** - Configuration instructions and patterns
5. **Chapter 5: Working with Smart Pins** - Common patterns and debugging

After completing Part I, proceed to specific mode chapters in Parts II-IV as needed, using the appendices for reference.

## Path 2: Task-Oriented Path (Know What to Accomplish)

Readers who know what they want to accomplish but not which mode to use should start with **Appendix A: Intent Index**. The Intent Index is a set of tables with these columns:

- **I want to...** the task
- **Go to** the chapter
- **Primary mode** the mode or technique to use
- **Also consider** the alternatives

The Intent Index covers common tasks including:

- Generating signals (clocks, PWM, analog, serial)
- Measuring signals (timing, counting, analog, serial)
- Controlling outputs (digital, DAC)
- Reading inputs (digital, ADC)
- Communication protocols (SPI, I²C, UART, USB)

```{=latex}
\needspace{9\baselineskip}
```

## Path 3: Reference Path (Know the Mode)

Readers who know which mode or feature they need can navigate directly:

- **Quick Mode Selection Matrix** (below) - Visual overview of all 32 smart pin modes
- **Appendix F: Complete Mode Reference** - Condensed reference for all modes
- **Chapter index** - Direct chapter access by topic

Each mode chapter stands alone with complete configuration details, all applicable P_ constants, examples in Spin2, PASM2, or both, and decision guidance.


# Document Conventions

## Typography

| Element | Convention | Example |
|---------|------------|---------|
| PASM2 instructions | Bold uppercase | **DRVH**, **WRPIN**, **RDPIN** |
| Spin2 methods | Bold uppercase | **PINHIGH**, **PINREAD**, **WRPIN** |
| P_ constants | Monospace | `P_NCO_FREQ`, `P_HIGH_15K`, `P_OE` |
| Register references | Name with bit range | X[15:0], Z[31] |
| Mode values | Binary with percent prefix | %00110, %11110 |
| Numeric values | Underscores for readability | 200_000_000, 4_294_967_296 |

## Register Notation

The P2 smart pin system uses three internal registers:

| Register | Notation | Description |
|----------|----------|-------------|
| X register | X[31:0] or X[range] | Configuration and parameters |
| Y register | Y[31:0] or Y[range] | Input data or secondary configuration |
| Z register | Z[31:0] or Z[range] | Accumulator / working register |

Bit ranges use the notation X[high:low], where X[31:0] indicates all 32 bits and X[15:0] indicates the lower 16 bits.

## Code Examples

Many code examples appear in both Spin2 and PASM2:

**Spin2 Example:**
```spin2
' Example description
WRPIN(PIN, mode_value)    ' Configuration step
WXPIN(PIN, x_value)       ' Parameter setting
PINL(PIN)                 ' Enable Smart Pin
```

**PASM2 Example:**
```pasm2
' Example description
              wrpin     ##mode_value, pin   ' Configuration step
              wxpin     ##x_value, pin      ' Parameter setting
              drvl      pin                 ' Enable Smart Pin
```

**Clock setup:** Complete programs set the clock with `_clkfreq` alone. The compiler then assumes a 20 MHz clock source, which is what the P2 Edge modules and the P2 Eval Board carry. For a crystal of another frequency, add `_xtlfreq`; for an external clock signal of another frequency, add `_xinfreq`.

**Pin numbers:** Every pin number is an example. §1.1 lists the LED pins of each Parallax board and the pins to avoid.

## Terminology

| Term | Definition |
|------|------------|
| Direct I/O | Fundamental pin control via DIR, OUT, and IN registers |
| Smart Pin | Autonomous pin mode providing hardware-based I/O functions |
| DIR bit | Direction control (0 = input/disabled, 1 = output/enabled) |
| OUT bit | Output state when DIR = 1 |
| IN bit | Input state or Smart Pin status flag |
| sysclk | System clock frequency (typically 200 MHz) |
| mode bits | The %SSSSS field, bits [5:1] of the WRPIN D value, selecting Smart Pin mode (bit [0] is a separate trailing bit) |

## Cross-References

Cross-references use the format:

- "Chapter N" for chapter references
- "§N.N" for section references
- "Appendix X" for appendix references


# Quick Mode Selection Matrix

The following matrix provides a one-page overview of all 32 smart pin modes organized by function. Use this for quick navigation to the appropriate chapter.

## Output Modes

| Mode | P_ Constant | Mode Bits | Chapter | Description |
|------|-------------|-----------|---------|-------------|
| Normal | `P_NORMAL` | %00000 | Ch 2 | Direct I/O, no Smart Pin (Enhanced Direct I/O) |
| Repository/DAC Noise | `P_REPOSITORY` / `P_DAC_NOISE` | %00001 | Ch 18 | Long repository or DAC noise output |
| DAC Dither RND | `P_DAC_DITHER_RND` | %00010 | Ch 10 | DAC 16-bit random dither |
| DAC Dither PWM | `P_DAC_DITHER_PWM` | %00011 | Ch 10 | DAC 16-bit PWM dither |
| Pulse/Cycle | `P_PULSE` | %00100 | Ch 7 | Pulse or cycle output |
| Transition | `P_TRANSITION` | %00101 | Ch 7 | Timed transition output |
| NCO Frequency | `P_NCO_FREQ` | %00110 | Ch 8 | NCO frequency output (square wave) |
| NCO Duty | `P_NCO_DUTY` | %00111 | Ch 8 | NCO duty cycle output |
| PWM Triangle | `P_PWM_TRIANGLE` | %01000 | Ch 9 | PWM triangle wave output |
| PWM Sawtooth | `P_PWM_SAWTOOTH` | %01001 | Ch 9 | PWM sawtooth wave output |
| PWM SMPS | `P_PWM_SMPS` | %01010 | Ch 9 | Switch-mode power supply PWM |
| Sync Serial TX | `P_SYNC_TX` | %11100 | Ch 11 | Synchronous serial transmit |
| Async Serial TX | `P_ASYNC_TX` | %11110 | Ch 11 | Asynchronous serial transmit |

## Input Modes

| Mode | P_ Constant | Mode Bits | Chapter | Description |
|------|-------------|-----------|---------|-------------|
| Quadrature | `P_QUADRATURE` | %01011 | Ch 14 | A-B quadrature encoder input (within Counting chapter) |
| Reg Up | `P_REG_UP` | %01100 | Ch 14 | Increment on A-rise when B-high |
| Reg Up/Down | `P_REG_UP_DOWN` | %01101 | Ch 14 | Increment/decrement accumulator |
| Count Rises | `P_COUNT_RISES` | %01110 | Ch 14 | Count A-rises, optionally subtract B-rises |
| Count Highs | `P_COUNT_HIGHS` | %01111 | Ch 14 | Count A-high ticks, optionally subtract B-high |
| State Ticks | `P_STATE_TICKS` | %10000 | Ch 13 | Measure A-low and A-high durations |
| High Ticks | `P_HIGH_TICKS` | %10001 | Ch 13 | Measure A-high duration |
| Events/Timeout | `P_EVENTS_TICKS` | %10010 | Ch 13 | Time X events, or detect a timeout |
| Periods Ticks | `P_PERIODS_TICKS` | %10011 | Ch 15 | For X periods, count ticks |
| Periods Highs | `P_PERIODS_HIGHS` | %10100 | Ch 15 | For X periods, count highs |
| Counter Ticks | `P_COUNTER_TICKS` | %10101 | Ch 15 | For periods in X+ ticks, count ticks |
| Counter Highs | `P_COUNTER_HIGHS` | %10110 | Ch 15 | For periods in X+ ticks, count highs |
| Counter Periods | `P_COUNTER_PERIODS` | %10111 | Ch 15 | For periods in X+ ticks, count periods |
| ADC Internal | `P_ADC` | %11000 | Ch 16 | ADC sample/filter, internal clock |
| ADC External | `P_ADC_EXT` | %11001 | Ch 16 | ADC sample/filter, external clock |
| ADC Scope | `P_ADC_SCOPE` | %11010 | Ch 16 | ADC oscilloscope with trigger |
| Sync Serial RX | `P_SYNC_RX` | %11101 | Ch 17 | Synchronous serial receive |
| Async Serial RX | `P_ASYNC_RX` | %11111 | Ch 17 | Asynchronous serial receive |

## Special Modes

| Mode | P_ Constant | Mode Bits | Chapter | Description |
|------|-------------|-----------|---------|-------------|
| USB Pair | `P_USB_PAIR` | %11011 | Ch 19 | USB host/device pin pair |

## Mode Categories Quick Reference

| Category | Modes | Chapters |
|----------|-------|----------|
| **Digital Output** | Pulse, Transition | Ch 7 |
| **Frequency Generation** | NCO Freq, NCO Duty | Ch 8 |
| **PWM Output** | Triangle, Sawtooth, SMPS | Ch 9 |
| **DAC Output** | Dither RND, Dither PWM; DAC Noise | Ch 10; Ch 18 |
| **Serial Transmit** | Sync TX, Async TX | Ch 11 |
| **Timing Measurement** | State Ticks, High Ticks, Events/Timeout | Ch 13 |
| **Counting** | Reg Up, Reg Up/Down, Count Rises, Count Highs | Ch 14 |
| **Quadrature Encoder** | Quadrature | Ch 14 |
| **Period/Frequency Measurement** | Periods Ticks/Highs, Counter Ticks/Highs/Periods | Ch 15 |
| **ADC Input** | ADC, ADC Ext, ADC Scope | Ch 16 |
| **Serial Receive** | Sync RX, Async RX | Ch 17 |
| **Inter-Cog Sharing** | Repository | Ch 18 |
| **USB** | USB Pair | Ch 19 |


*This front matter provides navigation tools for all readers. Proceed to Part I for foundational knowledge, or use the Intent Index (Appendix A) for task-oriented guidance.*


# Part I: P2 Pin System Fundamentals

# Chapter 1: Direct I/O — The Foundation {#ch1}

Direct I/O is the fundamental layer of P2 pin control. Every pin operation—from simple LED blinking to complex smart pin configurations—ultimately depends on three core concepts: **direction**, **output state**, and **input sensing**. This chapter documents the hardware model and all Direct I/O instructions.


## 1.1 The Hardware Model

### Pin Control Registers

Each cog maintains its own set of pin control registers:

| Register | Cog Address | Function |
|----------|-------------|----------|
| DIRA | $1FA | Output enable bits for P0..P31 (active high) |
| DIRB | $1FB | Output enable bits for P32..P63 (active high) |
| OUTA | $1FC | Output state bits for P0..P31 |
| OUTB | $1FD | Output state bits for P32..P63 |
| INA | $1FE | Input state bits for P0..P31 |
| INB | $1FF | Input state bits for P32..P63 |

### The Three-State Model

Every pin operates according to three independent states:

1. **Direction (DIR)**: Controls whether the pin is an output (DIR=1) or input/floating (DIR=0)
2. **Output State (OUT)**: The logic level driven when the pin is an output
3. **Input State (IN)**: The current logic level present on the pin

**Critical relationship:** The OUT register value only affects the physical pin when DIR=1. When DIR=0, the pin floats (high impedance) and the OUT register has no effect on the pin, though the OUT value is preserved for when the pin later becomes an output.

### Multiple Cog Arbitration

Multiple cogs can control the same pin. The P2 uses OR logic to combine control signals:

- **DIR**: If any cog sets DIR=1 for a pin, the pin becomes an output
- **OUT**: Each cog's OUT bit counts only while that same cog's DIR bit is high. The pin is driven high if any cog has both DIR=1 and OUT=1

This means:

- Any cog can "claim" a pin by setting its DIR bit
- When multiple cogs drive the same pin, the output is high if any cog drives high
- A cog with OUT=1 and DIR=0 has no effect on a pin that another cog drives low

### Pin Output Driver

When DIR=1, the pin's output driver connects to the pad. The driver strength is configurable via WRPIN (see Chapter 2). The default is "fast" drive providing approximately 30mA source/sink capability.

With no smart pin mode set, a pin is driven only while a cog holds its DIR bit high. When a cog stops, its DIR and OUT bits are released, so a Spin2 program that must keep a pin driven ends its first method in a `REPEAT` loop.

### Pin Numbers in the Examples {#example-pins}

Pin numbers in this guide are examples; each is set for the board in use. Three boards differ where it matters most:

| Board | LED pins | LED lights when the pin is | Pins to avoid |
|-------|----------|----------------------------|---------------|
| P2 Edge (P2-EC) | P56, P57 | High | P58–P63 (boot memory, serial) |
| P2 Edge 32MB (P2-EC32MB) | P38, P39 | High | P40–P57 (PSRAM), P58–P63 |
| P2 Eval Board | P56–P63 | Low | P58–P63 (boot memory, serial) |

The on-board LED examples use P56 and are written for the P2 Edge, where a high pin lights the LED. The LED DIP switch on the module must be ON. On the P2 Eval Board, "on" and "off" are reversed.


## 1.2 Timing

### Output Timing: 3-Clock Delay

When a DIR or OUT bit is changed by any instruction, **three additional clock cycles pass** after the instruction completes before the pin begins transitioning to the new state.

```{=latex}
\DiagOutputTiming
```

**Total latency from instruction start to pin transition:** 5 clock cycles (2 for instruction execution + 3 clocks of pin-output registration/propagation delay).

### Input Timing via INx Registers: 3 Clocks Old

When an INx register is read by an instruction, it reflects the state of the pins registered **three clocks before** the start of the instruction.

```{=latex}
\DiagInputTimingINA
```

### Input Timing via TESTP/TESTPN: 2 Clocks Old

The TESTP and TESTPN instructions provide "fresher" input data—the value read reflects the state of the pin registered **two clocks before** the start of the instruction.

```{=latex}
\DiagInputTimingTESTP
```

**Recommendation:** Use TESTP/TESTPN for time-critical input sensing. The one-clock fresher data can matter in tight timing loops.

### Timing Summary

| Operation | Latency | Notes |
|-----------|---------|-------|
| Output change (any DRV/OUT/DIR instruction) | 3 clocks after instruction | Before pin transitions |
| Input via INx register (MOV, TESTB, etc.) | 3 clocks before instruction | Older data |
| Input via TESTP/TESTPN | 2 clocks before instruction | Fresher data |


## 1.3 Drive Instructions (DRVx)

Drive instructions set both the DIR bit (set to 1) and the OUT bit in a single atomic operation. These are the most common pin control instructions.

### Common Properties

- **Execution time:** 2 clock cycles
- **Output latency:** 3 additional clock cycles after instruction
- **Flags:** With the optional WCZ effect, C and Z are **both** set to the pin's prior OUT-bit state (its output level before the instruction executes); without WCZ, neither flag changes
- **Pin range:** D[5:0] specifies base pin (0-63); D[10:6] specifies span (0-31 additional pins)


### DRVH - Drive High

Drives pin high by setting DIR=1 and OUT=1.

```pasm-syntax
        DRVH    {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 1 (output mode)
2. Set OUT bit for pin D to 1 (high state)
3. With WCZ, set C and Z to the pin's prior OUT bit (otherwise leave flags unchanged)

**Timing:** 2 clock cycles; pin begins driving 3 clocks after instruction completes

**Spin2 Equivalent:** `PINHIGH(pin)`

**Example - Spin2:**
```spin2
CON
  LED_PIN = 56                    ' P2 Edge LED, on when high

PUB main()
  PINHIGH(LED_PIN)                ' Drive LED pin high (LED on)
  repeat                          ' Keep the cog, and the pin, running
```

**Example - PASM2:**
```pasm2
              drvh      #56       ' Drive pin 56 high
```

**Related:** DRVL, DRVNOT, OUTH, DIRH


### DRVL - Drive Low

Drives pin low by setting DIR=1 and OUT=0.

```pasm-syntax
        DRVL    {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 1 (output mode)
2. Set OUT bit for pin D to 0 (low state)
3. With WCZ, set C and Z to the pin's prior OUT bit (otherwise leave flags unchanged)

**Timing:** 2 clock cycles; pin begins driving 3 clocks after instruction completes

**Spin2 Equivalent:** `PINLOW(pin)`

**Example - Spin2:**
```spin2
CON
  LED_PIN = 56

PUB main()
  PINLOW(LED_PIN)                 ' Drive LED pin low (LED off)
  repeat                          ' Keep the cog, and the pin, running
```

**Example - PASM2:**
```pasm2
              drvl      #56       ' Drive pin 56 low
```

**Related:** DRVH, DRVNOT, OUTL, DIRL


### DRVNOT - Drive Toggle

Toggles the output state while keeping the pin as an output.

```pasm-syntax
        DRVNOT  {#}Dest        {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 1 (output mode)
2. Toggle OUT bit for pin D (0→1 or 1→0)
3. With WCZ, set C and Z to the pin's prior OUT bit (otherwise leave flags unchanged)

**Timing:** 2 clock cycles

**Spin2 Equivalent:** `PINTOGGLE(pin)`

**Example - Spin2:**
```spin2
CON
  LED_PIN = 56

PUB main()
  PINHIGH(LED_PIN)                ' Start with LED on
  repeat
    WAITMS(500)                   ' Wait 500ms
    PINTOGGLE(LED_PIN)            ' Toggle LED state
```

**Example - PASM2:**
```pasm2
              drvh      #56       ' Start high
.loop
              waitx     delay     ' Wait
              drvnot    #56       ' Toggle pin 56
              jmp       #.loop
delay         long      100_000_000  ' 0.5 sec at 200 MHz
```

**Related:** DRVH, DRVL, OUTNOT


### DRVC - Drive to C

Drives pin to the current state of the C flag.

```pasm-syntax
        DRVC    {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 1 (output mode)
2. Set OUT bit for pin D to C flag value
3. With WCZ, set C and Z flags to the prior OUT bit state

**Timing:** 2 clock cycles

**Spin2 Equivalent:** None (use conditional logic with PINHIGH/PINLOW)

**Example - PASM2:**
```pasm2
              testp     #10 wc    ' Read pin 10 into C
              drvc      #11       ' Drive pin 11 to same state as pin 10
```

**Related:** DRVNC, OUTC


### DRVNC - Drive to Not C

Drives pin to the inverse of the C flag.

```pasm-syntax
        DRVNC   {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 1 (output mode)
2. Set OUT bit for pin D to !C (inverted C flag)
3. With WCZ, set C and Z flags to the prior OUT bit state

**Timing:** 2 clock cycles

**Spin2 Equivalent:** None (use conditional logic)

**Example - PASM2:**
```pasm2
              testp     #10 wc    ' Read pin 10 into C
              drvnc     #11       ' Drive pin 11 to opposite state
```

**Related:** DRVC, OUTNC


### DRVZ - Drive to Z

Drives pin to the current state of the Z flag.

```pasm-syntax
        DRVZ    {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 1 (output mode)
2. Set OUT bit for pin D to Z flag value
3. With WCZ, set C and Z flags to the prior OUT bit state

**Timing:** 2 clock cycles

**Spin2 Equivalent:** None (use conditional logic)

**Example - PASM2:**
```pasm2
              cmp       value, #0 wz    ' Z=1 if value is zero
              drvz      #led            ' Drive LED based on Z
```

**Related:** DRVNZ, OUTZ


### DRVNZ - Drive to Not Z

Drives pin to the inverse of the Z flag.

```pasm-syntax
        DRVNZ   {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 1 (output mode)
2. Set OUT bit for pin D to !Z (inverted Z flag)
3. With WCZ, set C and Z flags to the prior OUT bit state

**Timing:** 2 clock cycles

**Spin2 Equivalent:** None (use conditional logic)

**Example - PASM2:**
```pasm2
              cmp       value, #0 wz    ' Z=1 if value is zero
              drvnz     #led            ' Drive high if value != 0
```

**Related:** DRVZ, OUTNZ


### DRVRND - Drive Random

Drives pin to a random state.

```pasm-syntax
        DRVRND  {#}Dest        {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 1 (output mode)
2. Set OUT bit for pin D to a random value (0 or 1)
3. With WCZ, set C and Z to the pin's prior OUT bit (otherwise leave flags unchanged)

**Timing:** 2 clock cycles

**Spin2 Equivalent:** None (use GETRND() with conditional logic)

**Example - PASM2:**
```pasm2
              drvrnd    #led      ' Drive LED to random state
```

**Related:** OUTRND, DIRRND


## 1.4 Output Instructions (OUTx)

Output instructions modify only the output state register bit. The direction register is unchanged. The output state only affects the physical pin when DIR=1.

### Common Properties

- **Execution time:** 2 clock cycles
- **Flags:** With the optional WCZ effect, C and Z are **both** set to the pin's prior OUT-bit state (its output level before the instruction executes); without WCZ, neither flag changes
- **Note:** If DIR=0, the instruction changes the OUT register but has no immediate effect on the pin


### OUTH - Output High

Sets the output state to high without changing direction.

```pasm-syntax
        OUTH    {#}D           {WCZ}
```

**Operation:**

1. Set OUT bit for pin D to 1
2. With WCZ, set C and Z to the pin's prior OUT bit (otherwise leave flags unchanged)
3. DIR is unchanged

**Timing:** 2 clock cycles

**Spin2 Equivalent:** None (PINHIGH also sets direction; for OUT-only, use register access)

**Example - PASM2:**
```pasm2
              dirh      #led      ' Make pin output (once)
              ' ...later...
              outh      #led      ' Set high without touching DIR
              outl      #led      ' Set low without touching DIR
```

**Related:** OUTL, OUTNOT, DRVH


### OUTL - Output Low

Sets the output state to low without changing direction.

```pasm-syntax
        OUTL    {#}D           {WCZ}
```

**Operation:**

1. Set OUT bit for pin D to 0
2. With WCZ, set C and Z to the pin's prior OUT bit (otherwise leave flags unchanged)
3. DIR is unchanged

**Timing:** 2 clock cycles

**Spin2 Equivalent:** None (PINLOW also sets direction)

**Example - PASM2:**
```pasm2
              outl      #led      ' Set output register low
```

**Related:** OUTH, OUTNOT, DRVL


### OUTNOT - Output Toggle

Toggles the output state without changing direction.

```pasm-syntax
        OUTNOT  {#}Dest        {WCZ}
```

**Operation:**

1. Toggle OUT bit for pin D
2. With WCZ, set C and Z to the pin's prior OUT bit (otherwise leave flags unchanged)
3. DIR is unchanged

**Timing:** 2 clock cycles

**Spin2 Equivalent:** None (PINTOGGLE also sets direction)

**Example - PASM2:**
```pasm2
              outnot    #led      ' Toggle output state only
```

**Related:** OUTH, OUTL, DRVNOT


### OUTC - Output to C

Sets output state to the C flag value without changing direction.

```pasm-syntax
        OUTC    {#}D           {WCZ}
```

**Operation:**

1. Set OUT bit for pin D to C flag value
2. With WCZ, set C and Z flags to the prior OUT bit state
3. DIR is unchanged

**Timing:** 2 clock cycles

**Related:** OUTNC, DRVC


### OUTNC - Output to Not C

Sets output state to the inverse of C flag without changing direction.

```pasm-syntax
        OUTNC   {#}D           {WCZ}
```

**Operation:**

1. Set OUT bit for pin D to !C
2. With WCZ, set C and Z flags to the prior OUT bit state
3. DIR is unchanged

**Timing:** 2 clock cycles

**Related:** OUTC, DRVNC


### OUTZ - Output to Z

Sets output state to the Z flag value without changing direction.

```pasm-syntax
        OUTZ    {#}D           {WCZ}
```

**Operation:**

1. Set OUT bit for pin D to Z flag value
2. With WCZ, set C and Z flags to the prior OUT bit state
3. DIR is unchanged

**Timing:** 2 clock cycles

**Related:** OUTNZ, DRVZ


### OUTNZ - Output to Not Z

Sets output state to the inverse of Z flag without changing direction.

```pasm-syntax
        OUTNZ   {#}D           {WCZ}
```

**Operation:**

1. Set OUT bit for pin D to !Z
2. With WCZ, set C and Z flags to the prior OUT bit state
3. DIR is unchanged

**Timing:** 2 clock cycles

**Related:** OUTZ, DRVNZ


### OUTRND - Output Random

Sets output state to a random value without changing direction.

```pasm-syntax
        OUTRND  {#}Dest        {WCZ}
```

**Operation:**

1. Set OUT bit for pin D to a random value
2. With WCZ, set C and Z to the pin's prior OUT bit (otherwise leave flags unchanged)
3. DIR is unchanged

**Timing:** 2 clock cycles

**Related:** DRVRND


## 1.5 Direction Instructions (DIRx)

Direction instructions modify only the direction register bit. The output state register is unchanged.

### Common Properties

- **Execution time:** 2 clock cycles
- **Flags:** With the optional WCZ effect, C and Z are **both** set to the pin's prior DIR-bit state (its direction before the instruction executes); without WCZ, neither flag changes


### DIRH - Direction High (Output)

Sets the pin to output mode.

```pasm-syntax
        DIRH    {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 1 (output mode)
2. With WCZ, set C and Z to the pin's prior DIR bit (otherwise leave flags unchanged)
3. OUT is unchanged; pin drives current OUT value

**Timing:** 2 clock cycles

**Spin2 Equivalent:** None directly. PINHIGH / PINLOW set DIR=1 and OUT in a single call (direction control is part of the operation, not a side effect).

**Example - PASM2:**
```pasm2
              outh      #led      ' Pre-set output high
              dirh      #led      ' Now enable output (no glitch)
```

**Related:** DIRL, DIRNOT, DRVH


### DIRL - Direction Low (Input/Float)

Sets the pin to input mode (floating).

```pasm-syntax
        DIRL    {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 0 (input mode, pin floats)
2. With WCZ, set C and Z to the pin's prior DIR bit (otherwise leave flags unchanged)
3. OUT is unchanged

**Timing:** 2 clock cycles

**Spin2 Equivalent:** None directly. `PINFLOAT(pin)` floats the pin but also clears its OUT bit; it is the equivalent of FLTL (§1.6).

**Example - PASM2:**
```pasm2
              dirl      #10       ' Float pin 10
```

**Related:** DIRH, DIRNOT, FLTL


### DIRNOT - Direction Toggle

Toggles the direction between input and output.

```pasm-syntax
        DIRNOT  {#}Dest        {WCZ}
```

**Operation:**

1. Toggle DIR bit for pin D
2. With WCZ, set C and Z to the pin's prior DIR bit (otherwise leave flags unchanged)

**Timing:** 2 clock cycles

**Example - PASM2:**
```pasm2
              dirnot    #10       ' Toggle pin 10 direction
```

**Related:** DIRH, DIRL


### DIRC - Direction to C

Sets direction based on C flag.

```pasm-syntax
        DIRC    {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to C flag value
2. With WCZ, set C and Z flags to the prior DIR bit state

**Timing:** 2 clock cycles

**Related:** DIRNC, DRVC


### DIRNC - Direction to Not C

Sets direction based on inverse of C flag.

```pasm-syntax
        DIRNC   {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to !C
2. With WCZ, set C and Z flags to the prior DIR bit state

**Timing:** 2 clock cycles

**Related:** DIRC, DRVNC


### DIRZ - Direction to Z

Sets direction based on Z flag.

```pasm-syntax
        DIRZ    {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to Z flag value
2. With WCZ, set C and Z flags to the prior DIR bit state

**Timing:** 2 clock cycles

**Related:** DIRNZ, DRVZ


### DIRNZ - Direction to Not Z

Sets direction based on inverse of Z flag.

```pasm-syntax
        DIRNZ   {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to !Z
2. With WCZ, set C and Z flags to the prior DIR bit state

**Timing:** 2 clock cycles

**Related:** DIRZ, DRVNZ


### DIRRND - Direction Random

Sets direction to a random value.

```pasm-syntax
        DIRRND  {#}Dest        {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to a random value
2. With WCZ, set C and Z to the pin's prior DIR bit (otherwise leave flags unchanged)

**Timing:** 2 clock cycles

**Related:** DRVRND, OUTRND


## 1.6 Float Instructions (FLTx)

Float instructions set the pin to input mode (DIR=0) AND pre-set the output state. This is useful for preparing the output level before switching to output mode, avoiding glitches.

### Common Properties

- **Execution time:** 2 clock cycles
- **Flags:** With the optional WCZ effect, C and Z are **both** set to the pin's prior OUT-bit state (its output level before the instruction executes); without WCZ, neither flag changes
- **Effect:** DIR=0 (floating) AND OUT=specified value


### FLTH - Float with Output High

Floats pin and pre-sets output register high.

```pasm-syntax
        FLTH    {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 0 (float)
2. Set OUT bit for pin D to 1 (high)
3. With WCZ, set C and Z to the pin's prior OUT bit (otherwise leave flags unchanged)

**Timing:** 2 clock cycles

**Use Case:** Pre-set output high so that when DIRH is later executed, the pin immediately drives high without a glitch.

**Example - PASM2:**
```pasm2
              flth      #led      ' Float pin, prepare to drive high
              ' ...later...
              dirh      #led      ' Enable output - immediately high
```

**Related:** FLTL, DRVH


### FLTL - Float with Output Low

Floats pin and pre-sets output register low.

```pasm-syntax
        FLTL    {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 0 (float)
2. Set OUT bit for pin D to 0 (low)
3. With WCZ, set C and Z to the pin's prior OUT bit (otherwise leave flags unchanged)

**Timing:** 2 clock cycles

**Spin2 Equivalent:** `PINFLOAT(pin)`

**Example - PASM2:**
```pasm2
              fltl      #led      ' Float pin, prepare to drive low
```

**Related:** FLTH, DRVL, DIRL


### FLTNOT - Float with Output Toggle

Floats pin and toggles the output register.

```pasm-syntax
        FLTNOT  {#}Dest        {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 0 (float)
2. Toggle OUT bit for pin D
3. With WCZ, set C and Z to the pin's prior OUT bit (otherwise leave flags unchanged)

**Timing:** 2 clock cycles

**Related:** FLTH, FLTL


### FLTC - Float with Output to C

Floats pin and sets output register to C flag.

```pasm-syntax
        FLTC    {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 0 (float)
2. Set OUT bit for pin D to C flag value
3. With WCZ, set C and Z flags to the prior OUT bit state

**Timing:** 2 clock cycles

**Related:** FLTNC


### FLTNC - Float with Output to Not C

Floats pin and sets output register to inverse of C flag.

```pasm-syntax
        FLTNC   {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 0 (float)
2. Set OUT bit for pin D to !C
3. With WCZ, set C and Z flags to the prior OUT bit state

**Timing:** 2 clock cycles

**Related:** FLTC


### FLTZ - Float with Output to Z

Floats pin and sets output register to Z flag.

```pasm-syntax
        FLTZ    {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 0 (float)
2. Set OUT bit for pin D to Z flag value
3. With WCZ, set C and Z flags to the prior OUT bit state

**Timing:** 2 clock cycles

**Related:** FLTNZ


### FLTNZ - Float with Output to Not Z

Floats pin and sets output register to inverse of Z flag.

```pasm-syntax
        FLTNZ   {#}D           {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 0 (float)
2. Set OUT bit for pin D to !Z
3. With WCZ, set C and Z flags to the prior OUT bit state

**Timing:** 2 clock cycles

**Related:** FLTZ


### FLTRND - Float with Output Random

Floats pin and sets output register to random value.

```pasm-syntax
        FLTRND  {#}Dest        {WCZ}
```

**Operation:**

1. Set DIR bit for pin D to 0 (float)
2. Set OUT bit for pin D to random value
3. With WCZ, set C and Z to the pin's prior OUT bit (otherwise leave flags unchanged)

**Timing:** 2 clock cycles

**Related:** DRVRND, OUTRND


## 1.7 Test Pin Instructions

Test instructions read the physical pin state and affect the C and/or Z flags. These instructions do NOT change pin direction or output state.


### TESTP - Test Pin

Reads the physical pin state and affects C or Z flags.

```pasm-syntax
        TESTP   {#}D           WC/WZ
```

**Operation:**

1. Read the physical state of pin D
2. Apply the specified operation to C or Z flag

**Flag Operations:**

| Modifier | Effect |
|----------|--------|
| WC | C = pin state |
| WZ | Z = pin state |
| ANDC | C = C AND pin state |
| ANDZ | Z = Z AND pin state |
| ORC | C = C OR pin state |
| ORZ | Z = Z OR pin state |
| XORC | C = C XOR pin state |
| XORZ | Z = Z XOR pin state |

**Timing:** 2 clock cycles

**Input Latency:** Reads pin state from 2 clock cycles before instruction start (fresher than INx registers)

**Spin2 Equivalent:** `PINREAD(pin)`

**Example - Spin2:**
```spin2
CON
  BUTTON_PIN = 10                 ' Button from this pin to ground
  LED_PIN = 56                    ' P2 Edge LED, on when high

PUB main() | state
  WRPIN(BUTTON_PIN, P_HIGH_15K)   ' 15k drive high, as a pull-up
  PINHIGH(BUTTON_PIN)             ' DIR=1, OUT=1: pull-up live
  WAITMS(1)                       ' Let the pin rise
  repeat
    state := PINREAD(BUTTON_PIN)  ' Read button state
    if state == 0                 ' Button pressed (active low)
      PINHIGH(LED_PIN)            ' Turn on LED
    else
      PINLOW(LED_PIN)             ' Turn off LED
```

A button to ground needs a pull-up, or the pin floats while the button is open. Here the pin itself supplies it through its 15 kΩ drive setting (§2.2).

**Example - PASM2:**
```pasm2
              testp     #10 wc    ' Read pin 10 into C flag
        if_c  drvh      #56       ' If pin high, drive LED high
        if_nc drvl      #56       ' If pin low, drive LED low
```

**Related:** TESTPN


### TESTPN - Test Pin Negated

Reads the physical pin state inverted and affects C or Z flags.

```pasm-syntax
        TESTPN  {#}D           WC/WZ
```

**Operation:**

1. Read the physical state of pin D
2. Invert the value
3. Apply the specified operation to C or Z flag

**Timing:** 2 clock cycles

**Use Case:** Useful for active-low inputs (buttons, sensors) where high means "not pressed" and low means "pressed".

**Example - PASM2:**
```pasm2
              testpn    #button wc  ' C=1 if button pressed (active-low)
        if_c  call      #handle_button
```

**Related:** TESTP


## 1.8 Spin2 Pin Methods

Spin2 provides high-level methods for common pin operations. These methods execute from hub RAM and have additional overhead compared to inline PASM2.

Spin2 also accepts short-form aliases for six of these methods: `PINW` for `PINWRITE`, `PINL` for `PINLOW`, `PINH` for `PINHIGH`, `PINT` for `PINTOGGLE`, `PINF` for `PINFLOAT`, and `PINR` for `PINREAD`. The two forms are interchangeable; this guide uses both.


### PINHIGH(PinField)

Drives pin(s) high.

**Function:** Sets DIR=1 and OUT=1 for specified pins

**Equivalent PASM2:** DRVH instruction

**Parameter:** PinField - Single pin number (0-63), range written high to low (Top..Bottom), or ADDPINS expression

**Example:**
```spin2
PINHIGH(56)                       ' Drive pin 56 high
PINHIGH(7..0)                     ' Drive pins 0-7 all high
PINHIGH(16 ADDPINS 3)             ' Drive pins 16-19 high
```

**Range order:** The higher pin number comes first. Written the other way round, a range wraps through the rest of its 32-pin port: `0..7` starts at P7 and covers P7 through P31 and then P0, which is 26 pins.


### PINLOW(PinField)

Drives pin(s) low.

**Function:** Sets DIR=1 and OUT=0 for specified pins

**Equivalent PASM2:** DRVL instruction

**Example:**
```spin2
PINLOW(56)                        ' Drive pin 56 low
```


### PINTOGGLE(PinField)

Toggles pin output state.

**Function:** Toggles OUT bit and sets DIR=1

**Equivalent PASM2:** DRVNOT instruction

**Example:**
```spin2
PINTOGGLE(56)                     ' Toggle pin 56
```


### PINFLOAT(PinField)

Floats pin(s) (sets to input mode).

**Function:** Sets DIR=0 and OUT=0 for specified pins

**Equivalent PASM2:** FLTL instruction

**Example:**
```spin2
PINFLOAT(10)                      ' Float pin 10 (high impedance)
```


### PINWRITE(PinField, Value)

Writes value to pin(s).

**Function:** Sets OUT to Value and DIR=1

**Parameters:**

- PinField: Pin specification
- Value: 0 or 1 (or multi-bit value for pin ranges)

**Equivalent PASM2:** DRVL (value=0) or DRVH (value=1)

**Example:**
```spin2
PINWRITE(56, 1)                   ' Same as PINHIGH(56)
PINWRITE(56, 0)                   ' Same as PINLOW(56)
PINWRITE(7..0, %1010_1010)        ' Write pattern to pins 0-7
```


### PINREAD(PinField)

Reads pin input state.

**Function:** Returns current state of pin(s)

**Returns:** 0 or 1 for single pin; multi-bit value for pin ranges

**Equivalent PASM2:** TESTP (approximately)

**Example:**
```spin2
PUB main() | button_state, port_byte
  button_state := PINREAD(10)     ' Read single pin

  ' For pin range, returns value with LSB = lowest pin
  port_byte := PINREAD(7..0)      ' Read 8 pins as byte
```


### PINCLEAR(PinField)

Clears smart pin configuration.

**Function:** Resets pin to normal mode (P_NORMAL)

**Equivalent PASM2:** `FLTL pin` followed by `WRPIN #0, pin` (PINCLEAR sets DIR=0 and OUT=0, then clears the smart-pin mode register)

**Example:**
```spin2
PINCLEAR(10)                      ' Reset pin 10 to normal mode
```

**Note:** Use this to disable smart pin modes and return to basic Direct I/O.


## 1.9 Pin Span Operations

All DRV/OUT/DIR/FLT instructions support operating on multiple pins simultaneously using the span encoding in the D operand or via SETQ.

### Span Encoding

- D[5:0]: Base pin number (0-63)
- D[10:6]: Number of additional pins (0-31)

Bit 5 of the base-pin field is what selects the target port: a base pin in 0–31 lands the operation on Port A (the DIRA/OUTA registers), and 32–63 lands it on Port B (DIRB/OUTB). That is also why a span never crosses the 32-pin boundary — see *Wrap Behavior* below.

### Using SETQ for Span

```pasm2
              setq      #7        ' Set span to 8 pins (0 + 7 additional)
              drvh      #0        ' Drive pins 0-7 high
```

### Using ADDPINS for Span

`ADDPINS` sets the additional-pins field (D[10:6]) inline, without a preceding SETQ — convenient when the span is known at assembly time:

```pasm2
              drvh      #10 ADDPINS 7   ' P10..P17 high (base 10 + 7)
```

A `#` literal is nine bits wide, which leaves room for at most 7 additional pins. A wider span takes `##`, a register, or SETQ:

```pasm2
              drvh      ##0 ADDPINS 15  ' P0..P15 high: needs ##
```

As with every span operation, an `ADDPINS` range cannot cross a 32-pin port boundary.

### Wrap Behavior

Span operations wrap within the same 32-pin port. Pins 0-31 (Port A) and 32-63 (Port B) are independent. A span starting at pin 28 with span 7 affects pins 28-31, then wraps to 0-3.


## 1.10 Instruction Quick Reference

| Instruction | Effect | DIR | OUT | Flags |
|-------------|--------|-----|-----|-------|
| **DRVH** | Drive high | 1 | 1 | C/Z=OUT |
| **DRVL** | Drive low | 1 | 0 | C/Z=OUT |
| **DRVNOT** | Drive toggle | 1 | toggle | C/Z=OUT |
| **DRVC** | Drive to C | 1 | C | C/Z=OUT |
| **DRVNC** | Drive to !C | 1 | !C | C/Z=OUT |
| **DRVZ** | Drive to Z | 1 | Z | C/Z=OUT |
| **DRVNZ** | Drive to !Z | 1 | !Z | C/Z=OUT |
| **DRVRND** | Drive random | 1 | rnd | C/Z=OUT |
| **OUTH** | Output high | - | 1 | C/Z=OUT |
| **OUTL** | Output low | - | 0 | C/Z=OUT |
| **OUTNOT** | Output toggle | - | toggle | C/Z=OUT |
| **OUTC** | Output to C | - | C | C/Z=OUT |
| **OUTNC** | Output to !C | - | !C | C/Z=OUT |
| **OUTZ** | Output to Z | - | Z | C/Z=OUT |
| **OUTNZ** | Output to !Z | - | !Z | C/Z=OUT |
| **OUTRND** | Output random | - | rnd | C/Z=OUT |
| **DIRH** | Direction output | 1 | - | C/Z=DIR |
| **DIRL** | Direction input | 0 | - | C/Z=DIR |
| **DIRNOT** | Direction toggle | toggle | - | C/Z=DIR |
| **DIRC** | Direction to C | C | - | C/Z=DIR |
| **DIRNC** | Direction to !C | !C | - | C/Z=DIR |
| **DIRZ** | Direction to Z | Z | - | C/Z=DIR |
| **DIRNZ** | Direction to !Z | !Z | - | C/Z=DIR |
| **DIRRND** | Direction random | rnd | - | C/Z=DIR |
| **FLTH** | Float, out high | 0 | 1 | C/Z=OUT |
| **FLTL** | Float, out low | 0 | 0 | C/Z=OUT |
| **FLTNOT** | Float, toggle out | 0 | toggle | C/Z=OUT |
| **FLTC** | Float, out to C | 0 | C | C/Z=OUT |
| **FLTNC** | Float, out to !C | 0 | !C | C/Z=OUT |
| **FLTZ** | Float, out to Z | 0 | Z | C/Z=OUT |
| **FLTNZ** | Float, out to !Z | 0 | !Z | C/Z=OUT |
| **FLTRND** | Float, out random | 0 | rnd | C/Z=OUT |
| **TESTP** | Test pin | - | - | C/Z=pin |
| **TESTPN** | Test pin negated | - | - | C/Z=!pin |

**Legend:** "-" = unchanged, "toggle" = inverts current value, "rnd" = random. **Flag effects (with the optional WCZ effect):** DRV/OUT/FLT set **both C and Z** to the pin's prior OUT-bit state, and DIR sets **both C and Z** to the pin's prior DIR-bit state — i.e. the output/direction level *before* the instruction executes. TESTP writes the pin's input state, and TESTPN its inverse, to C (with WC) or Z (with WZ) — one flag per instruction (WC/WZ are mutually exclusive; there is no WCZ form). DRV/OUT/DIR/FLT without WCZ write no flag. The single value shown in the Flags column above is the value delivered to whichever flag(s) that instruction writes. (Source: *P2 Assembly Language Reference Manual*.)


## 1.11 Common Patterns

### LED Blink (Spin2)

```spin2
CON
  _clkfreq = 200_000_000
  LED_PIN = 56

PUB main()
  repeat
    PINTOGGLE(LED_PIN)
    WAITMS(500)
```

### LED Blink (PASM2)

```pasm2
CON
  _clkfreq = 200_000_000

DAT           org

              drvh      #56             ' Start with LED on

.loop         waitx     delay           ' Wait
              drvnot    #56             ' Toggle LED
              jmp       #.loop          ' Repeat

delay         long      100_000_000     ' 0.5 seconds at 200 MHz
```

### Button-Controlled LED (Spin2)

The button connects `BUTTON_PIN` to ground. The pin's own 15 kΩ drive holds it high while the button is open.

```{.spin2 caption="ch01-button-led.spin2"}
CON
  _clkfreq = 200_000_000
  BUTTON_PIN = 10                     ' Button from here to ground
  LED_PIN = 56                        ' P2 Edge LED; use 38 on the 32MB Edge

PUB main()
  WRPIN(BUTTON_PIN, P_HIGH_15K)       ' 15k drive high: a pull-up
  PINHIGH(BUTTON_PIN)                 ' DIR=1, OUT=1: pull-up live
  WAITMS(1)                           ' Let the pin rise
  repeat
    if PINREAD(BUTTON_PIN) == 0       ' Active-low button
      PINHIGH(LED_PIN)
    else
      PINLOW(LED_PIN)
```

### Button-Controlled LED (PASM2)

```pasm2
CON
  _clkfreq = 200_000_000

DAT           org

              fltl      #10             ' Mode is set with DIR low
              wrpin     ##P_HIGH_15K, #10   ' 15k drive high: a pull-up
              drvh      #10             ' DIR=1, OUT=1: pull-up live
              waitx     ##200_000       ' 1 ms: let the pin rise

.loop         testp     #10 wc          ' Read button into C
        if_nc drvh      #56             ' Button pressed: LED on
        if_c  drvl      #56             ' Button released: LED off
              jmp       #.loop
```

### Glitch-Free Output Start

```pasm2
              flth      #motor          ' Prepare output high, but float
              ' ... other setup ...
              dirh      #motor          ' Enable output - immediately high
```


*This chapter establishes the foundational concepts of P2 pin control. All smart pin modes (Chapters 6-19) build upon these Direct I/O principles. See Chapter 2 for enhanced pin configuration via P_ constants.*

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

# Chapter 3: Smart Pin Architecture — Autonomous I/O {#ch3}

Smart pins transform P2 I/O pins from simple input/output points into autonomous peripheral engines. Once configured, a smart pin operates independently of the cog—generating waveforms, measuring signals, counting events, or performing analog conversions without consuming cog cycles. This chapter establishes the mental model for understanding all smart pin modes documented in Parts II through IV.


## 3.1 The Autonomous Operation Concept

### What Makes Smart Pins "Smart"

A traditional microcontroller pin requires continuous software attention. To generate a PWM signal, for example, software must toggle the pin at precise intervals. To measure an input pulse width, software must sample the pin and track timing. These operations consume CPU cycles and require precise interrupt handling.

Smart pins invert this model. Once configured:

- **The hardware generates signals autonomously** - PWM, serial data, NCO waveforms run without cog intervention
- **The hardware measures signals autonomously** - Pulse widths, frequencies, quadrature positions accumulate in registers
- **The cog interacts only when needed** - To read results, update parameters, or reconfigure

This autonomous operation enables:

- **Precise timing** - Hardware-level timing accuracy, independent of software execution
- **Multi-channel operation** - Every pin can run its own smart pin mode simultaneously
- **Reduced cog load** - cogs spend time on computation rather than I/O bit-banging
- **Deterministic behavior** - Hardware timing is unaffected by software complexity

### The Relationship Between Cog and Smart Pin

Each smart pin operates as an independent state machine. The cog's role is:

1. **Configure** the smart pin (mode, parameters)
2. **Enable** the smart pin (set DIR=1)
3. **Monitor** the IN flag for events
4. **Read** results when ready
5. **Update** parameters as needed
6. **Disable** when finished

Between these interactions, the smart pin runs autonomously.


## 3.2 The X / Y / Z Registers (plus the mode word)

Every smart pin has four 32-bit registers: a mode-configuration register written by WRPIN (the mode-control word, see §3.5), plus the three parameter/result registers—X, Y, and Z—described here. The mode register establishes *what* the pin does; X, Y, and Z carry the data it works with:

### X Register - Configuration and Parameters

The X register holds configuration parameters that define **how** the smart pin operates. Its meaning varies by mode:

| Mode Category | Typical X Usage |
|---------------|-----------------|
| Timing modes | Base period in clock cycles |
| Counter modes | Measurement window duration |
| Serial modes | Bit timing / baud rate parameters |
| ADC modes | Sample period and filter settings |

X is written via the **WXPIN** instruction. Some modes use only X[15:0]; others use the full 32 bits. Many modes also use X[31:16] for secondary parameters (frame period, initial phase, etc.).

### Y Register - Input Data or Secondary Configuration

The Y register holds:

- **Output data** for transmit modes (serial data to send)
- **Target values** for output modes (PWM duty cycle, DAC level)
- **Mode modifiers** for some input modes (sensitivity selection)

Y is written via the **WYPIN** instruction. For many modes, Y is updated repeatedly during operation to provide new output data or adjust behavior.

### Z Register - Accumulator and Results

The Z register is the smart pin's working register:

- **Accumulators** - Counting events, timing measurements
- **Phase accumulators** - NCO modes track phase in Z
- **Output buffers** - Results for cog to read

Z is read via **RDPIN** or **RQPIN**. Software cannot write Z directly—it is managed by the smart pin hardware.

### Register Initialization

When a smart pin is reset (DIR transitions from 1 to 0), the registers are initialized according to the mode. Specific initialization behavior is documented in each mode's chapter.

### Why Configuration Requires DIR Low

Each smart pin holds **126 bits of state**, and that state is separate from the `WRPIN` configuration word. This separation is the reason behind the configure-while-`DIR`-is-low rule that runs through the rest of this book.

`WRPIN` does not simply select a mode. It **multiplexes those 126 state bits** onto the subcircuit named by the five `%SSSSS` mode bits — a counter mode and a serial mode read the same physical bits as entirely different things. Issue `WRPIN` while `DIR` is high and that mapping changes underneath live state, which the Propeller 2 Documentation describes as producing "unpredictable and quite certainly useless behavior in the newly-selected smart pin mode."

So the sequence is not a convention to be tidy about; it is a consequence of how the hardware is built. Lower `DIR`, write the configuration, then raise `DIR` to start the mode running on state that was initialized for it.


## 3.3 The IN Bit - Event Signaling

### Purpose of the IN Bit

Each smart pin has an **IN bit** that signals events to cogs. This is the same IN bit readable via TESTP/TESTPN, but its meaning changes when a smart pin mode is active.

In P_NORMAL mode (no smart pin):

- IN reflects the physical pin state

In smart pin modes:

- IN signals mode-specific events (data ready, measurement complete, overflow, etc.)

### When IN is Raised

Each mode defines when it raises IN:

| Mode Category | IN is raised when... |
|---------------|----------------------|
| Output modes | Cycle completes, buffer ready for new data |
| Measurement modes | Measurement period completes |
| Serial TX | A word has moved from the buffer to the shifter, so the next can be written |
| Serial RX | Data word received |
| Counter modes | Measurement window expires |

### Acknowledging IN

When a cog interacts with a smart pin, the IN bit is **acknowledged** (lowered). This prepares the smart pin to signal the next event.

**Instructions that acknowledge:**

- WRPIN - Configure (also acknowledges)
- WXPIN - Write X (also acknowledges)
- WYPIN - Write Y (also acknowledges)
- RDPIN - Read Z and acknowledge
- AKPIN - Acknowledge without reading

**Instructions that do NOT acknowledge:**

- RQPIN - Read Z quietly (no acknowledge)

### Polling and the 2-Clock Delay

After an acknowledge, it takes **two clock cycles** before the IN bit can be polled again:

1. Cog executes RDPIN/AKPIN/etc. (acknowledges smart pin)
2. One clock elapses
3. Second clock elapses
4. IN can now be polled via TESTP

This timing matters in tight polling loops.

### RQPIN for Multi-Cog Access

The **RQPIN** (read quiet) instruction reads the Z register without acknowledging. This allows multiple cogs to read the same smart pin's result without interfering with each other. Only one cog should acknowledge; others can use RQPIN to observe.

::: caution
**Multi-cog bus collisions.** Every cog reaches each smart pin over a shared 34-bit bus for write data and acknowledgment, and the smart pin **OR**s the incoming buses from all cogs together — the same way DIR and OUT bits are OR'd before reaching a pin. So if two or more cogs issue **WRPIN, WXPIN, WYPIN, RDPIN, or AKPIN** to the *same* smart pin simultaneously, their bus data collides and corrupts. **RQPIN is the lone exception** — it does not use the acknowledge bus, so any number of cogs may RQPIN the same smart pin at once. Design multi-cog access so that only one cog configures and acknowledges a given smart pin; the others observe with RQPIN.
:::


## 3.4 The Smart Pin State Machine

Every smart pin follows a consistent state progression:

```{=latex}
\DiagPinStates
```

### State 1: Disabled (DIR=0)

When DIR=0, the smart pin is held in reset:

- The smart pin state machine is stopped
- IN is forced low
- Registers are initialized to mode-specific values
- Configuration instructions (WRPIN/WXPIN/WYPIN) are accepted, with two exceptions: a WYPIN is lost in the pulse, transition, and asynchronous transmit modes, and a WXPIN is lost in the long repository (§4.8)

**Important:** Always issue WRPIN (mode/routing configuration) while DIR=0 — changing the mode word while the pin is running (DIR=1) can cause unpredictable behavior. WXPIN and WYPIN are different: they are the normal runtime update path and work freely while the smart pin is running (DIR=1).

### State 2: Configured

Configuration consists of up to three instructions:

1. **WRPIN** - Sets the mode and low-level pin configuration
2. **WXPIN** - Sets X register parameters
3. **WYPIN** - Sets Y register parameters (if mode uses Y)

Not all modes require all three. Some modes only need WRPIN; others need WRPIN + WXPIN; complex modes use all three.

### State 3: Enabled (DIR=1)

When DIR transitions from 0 to 1:

- The smart pin begins autonomous operation
- The state machine starts running
- Mode-specific behavior commences

The direction can be set via:

- DIRH - Set direction high (output mode)
- DRVH/DRVL - Set direction high with specific output state
- Note: For smart pins with P_OE set, output is enabled regardless of DIR

### State 4: Running

The smart pin operates autonomously:

- Generates outputs according to mode
- Measures inputs according to mode
- Updates Z register with results
- Raises IN when events occur

Cog interaction during running:

- Read results via RDPIN/RQPIN
- Update parameters via WXPIN/WYPIN
- Monitor events via TESTP

### Reset

To reset a smart pin without reconfiguring:

1. Clear DIR (DIRL or FLTL)
2. Set DIR (DIRH or DRVH/DRVL)

This restarts the smart pin with its current WRPIN configuration. The pulse, transition, and asynchronous transmit modes stay idle after the restart until Y is written again. A restart does not always clear the result in Z: in a mode that reports by IN, read a result only after IN has risen.

To completely disable and return to normal mode:

- Execute WRPIN with value 0 (or use PINCLEAR in Spin2)


## 3.5 Mode Bits and the 32 Modes

### Mode Selection via WRPIN

The smart pin mode is selected by bits [5:1] of the WRPIN D operand (bit 0 is always 0). With 5 bits, there are 32 possible modes (0-31, or %00000 through %11111).

| Mode Bits | Category |
|-----------|----------|
| %00000 | P_NORMAL - No Smart Pin mode |
| %00001-%00011 | Repository / DAC modes |
| %00100-%00101 | Pulse and Transition output |
| %00110-%00111 | NCO frequency and duty |
| %01000-%01010 | PWM modes |
| %01011 | Quadrature encoder |
| %01100-%01111 | Counter modes |
| %10000-%10010 | Timing measurement modes |
| %10011-%10111 | Period/frequency measurement |
| %11000-%11010 | ADC modes |
| %11011 | USB |
| %11100-%11111 | Serial TX/RX modes |

### Mode Constants

Spin2 and PASM2 provide named constants for each mode (P_NCO_FREQ, P_PWM_TRIANGLE, etc.). These constants have the mode bits properly positioned within the 32-bit WRPIN value.

### Mode Categories

**Output Modes (Chapters 6-11):**
Generate signals on the pin—pulses, waveforms, serial data.

**Input Modes (Chapters 12-17):**
Measure signals on the pin—timing, counting, frequency, analog levels.

**Special Modes (Chapters 18-19):**
Inter-cog data sharing (Repository) and USB.


## 3.6 The Layered Configuration Model

Smart pin configuration is layered. Multiple aspects combine to define complete behavior:

### Layer 1: Smart Pin Mode (bits [5:1])

Selects which of the 32 modes is active. Each mode defines fundamental behavior (PWM, ADC, serial, etc.).

### Layer 2: Low-Level Pin Configuration (bits [20:8])

Controls the analog characteristics of the pin:

- Input mode (logic, Schmitt, comparator, ADC)
- Drive strength (resistive or current source options)
- DAC configuration (when applicable)

These are the same settings documented in Chapter 2 (Enhanced Direct I/O).

### Layer 3: Input Routing (bits [31:21])

Selects input sources:

- A input source: local pin, adjacent pins (-3 to +3), or OUT bit while DIR is high (bits [31:28])
- B input source: local pin, adjacent pins (-3 to +3), or OUT bit while DIR is high (bits [27:24])
- Input polarity: true or inverted (high bit of each source selector)
- Input logic: pass, AND, OR, XOR, or filter (bits [23:21])

### Layer 4: DIR/OUT Control (bits [7:6])

The TT bits control output behavior:

- P_OE (%01): Output enabled regardless of DIR
- Without P_OE: a smart pin's output stays disabled, regardless of DIR

For smart pin output modes, P_OE is required. DIR enables the output driver only when no smart pin mode is active. §2.10 lists every TT value.

### Combining Layers

Configuration constants from different layers are combined with OR:

```spin2
mode := P_NCO_FREQ | P_OE | P_HIGH_FAST | P_LOW_FAST
```

This combines:

- Smart pin mode (P_NCO_FREQ)
- Output enable (P_OE)
- Drive strength (P_HIGH_FAST, P_LOW_FAST)


## 3.7 When to Use Smart Pins

### Smart Pins Excel At

**Precise timing requirements:**

- Clock generation with exact frequencies
- PWM with consistent timing unaffected by software
- Pulse measurement with clock-cycle accuracy

**Continuous autonomous operation:**

- Free-running oscillators
- Ongoing signal measurement
- Serial communication without polling

**High-frequency signals:**

- MHz-range waveforms (limited only by sysclk)
- High baud-rate serial
- Fast ADC sampling

**Multi-channel parallel operation:**

- Every pin can run independently
- 64 simultaneous smart pin operations possible

### Direct I/O May Be Better For

**Simple on/off control:**

- LEDs, relays, simple outputs
- Occasional pin reads

**One-time or irregular operations:**

- Configuration signals
- Status reads

**Complex conditional logic:**

- Where software decision-making determines output
- Irregular patterns that don't fit smart pin modes

**Low pin count applications:**

- When cog cycles are abundant
- When flexibility outweighs hardware efficiency

### Hybrid Approaches

Many applications combine smart pins with Direct I/O:

- Smart pin for timing-critical signals (PWM, serial)
- Direct I/O for control signals (enable, reset, status)


## 3.8 Architectural Constraints

### One Mode Per Pin

Each pin can run exactly one smart pin mode at a time. To change modes:

1. Disable the smart pin (DIR=0)
2. Reconfigure with WRPIN
3. Re-enable (DIR=1)

### Z Register is Read-Only to Software

Software cannot directly write the Z register. Z is managed entirely by smart pin hardware. To "preset" a counter or phase, use the mode-specific mechanisms (often via X or Y registers, or by reset timing).

### Acknowledge Timing

The 2-clock delay after acknowledge means polling loops must account for this latency. A loop that polls IN immediately after RDPIN still reads IN high and counts the same event twice.

### Mode-Specific Behaviors

Each mode has unique characteristics:

- Which registers are used
- When IN is raised
- What Z contains
- How reset behaves

These details are documented in each mode's chapter.


## 3.9 Chapter Summary

Smart pins provide autonomous I/O operations through:

1. **Three registers** (X, Y, Z) for configuration, input, and results
2. **The IN bit** for event signaling
3. **A state machine** progressing from disabled through configured to running
4. **32 modes** selected by bits [5:1] of WRPIN
5. **Layered configuration** combining mode, pin settings, input routing, and output control

The key insight: once configured and enabled, smart pins operate independently. The cog is free to perform other work, interacting with the smart pin only to read results or update parameters.


*This conceptual foundation applies to all smart pin modes. Proceed to Chapter 4 for the practical configuration process, or to Part II (Chapters 6-11) for specific output modes.*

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

# Chapter 5: Working with Smart Pins {#ch5}

This chapter covers practical patterns for smart pin operation, debugging techniques, and common troubleshooting scenarios. The concepts here apply across all smart pin modes documented in Parts II through IV.


## 5.1 The Read/Acknowledge Cycle

### How IN and Acknowledge Work

When a smart pin event occurs (measurement complete, data ready, etc.), the smart pin raises its IN flag. This signals to cogs that attention is needed.

**Acknowledging instructions** (WRPIN, WXPIN, WYPIN, RDPIN, AKPIN) lower the IN flag, signaling to the smart pin that the event was handled. This allows IN to be raised again for the next event.

**Non-acknowledging read** (RQPIN) reads the result without lowering IN.

### Polling Patterns

**Check-then-read (recommended):**
```spin2
repeat
  if PINREAD(pin) == 1                    ' IN high?
    result := RDPIN(pin)                  ' Read and acknowledge
    ' Process result
```

```pasm2
.loop         testp     #pin wc           ' Check IN
        if_nc jmp       #.loop            ' Wait if low
              rdpin     result, #pin      ' Read and acknowledge
              ' Process result
              jmp       #.loop
```

**Blocking wait (PASM2):**
```pasm2
              testp     #pin wc           ' Check IN
        if_nc jmp       #$-1              ' Tight loop until high
              rdpin     result, #pin      ' Read result
```

**Time-limited wait:**
```spin2
start := GETCT()
repeat until PINREAD(pin) == 1 or (GETCT() - start) > timeout
if PINREAD(pin) == 1
  result := RDPIN(pin)
else
  ' Handle timeout
```

### Waiting Strategies

Every pattern above keeps the cog **executing** — the poll-spin loops on `TESTP`/`PINREAD`, and the time-limited wait re-reads `GETCT()` on each pass. That burns instruction cycles (and power) for the whole wait. When a cog has nothing to do until the smart pin is ready, the P2's event system offers a true **stall**: the cog halts and resumes the instant the pin acts. These are PASM2 patterns; Spin2 code reaches them through inline PASM.

**Blocking wait via the event system (the true stall).** A selectable event (SE1–SE4, four per cog) can watch a pin's IN flag. `SETSE1` arms it for the rising edge of IN; `WAITSE1` then halts the cog — no instructions execute — until that edge occurs:

```pasm2
              ' Smart pin configured, DIR still low
              setse1    #%001<<6 + pin    ' Arm SE1 on IN rising edge
              dirh      #pin              ' Start the smart pin
.wait
              waitse1                     ' Cog halts until IN rises
              rdpin     result, #pin      ' Read + ack (lowers IN)
              jmp       #.wait
```

`WAITSE1` auto-clears the SE1 flag as it releases, so the next `WAITSE1` waits for the next edge. An acknowledging read (`RDPIN`) is still required to retrieve the result and lower IN. The four slots are independent, letting one cog track up to four sources — but each `WAITSE` waits on exactly one.

**Arm the edge before the pin starts.** The rising-edge event needs a new edge after `SETSE1`. If IN is already high and not yet acknowledged when the event is set up, no edge follows and `WAITSE1` never returns. For a single wait on a pin that is already running, use the level form `#%110<<6 + pin`, which is true whenever IN is high. The two bounded waits below use it.

```{=latex}
\needspace{10\baselineskip}
```

**Wait with a timeout (never hang).** `WAITSE1` stalls *indefinitely* — if the smart pin never completes, the cog never wakes. To bound the wait, arm a system-counter deadline for the wait *itself*: a `SETQ` holding a future CT target, placed immediately before `WAITSE1`, makes that one stalling instruction release on **whichever comes first** — the pin event or the deadline — and report which in a flag. The cog still truly stalls; no cycles or power are spent waiting:

```pasm2
              getct     deadline          ' Now
              add       deadline, ##timeout   ' Deadline = now + wait
              setse1    #%110<<6 + pin    ' SE1 whenever IN is high
              setq      deadline          ' Arm CT timeout (next instr)
              waitse1   wc                ' Stall for event OR timeout
        if_c  jmp       #.timedout        ' C=1 timeout, C=0 event
              rdpin     result, #pin      ' Event won: read + ack
              jmp       #.done
.timedout
              ' Handle the timeout
.done
```

The `SETQ` arms the timeout for the single instruction that follows it; `WAITSE1 WC` then sets `C` if the deadline arrived first, or clears it if the pin event did. (`WCZ` writes the timeout result to both `C` and `Z`; with `WC` only `C` is written.) This keeps the zero-cost stall of a plain `WAITSE1` while guaranteeing the cog can never hang. The same `SETQ`-then-wait timeout works for every event wait — `WAITSE1`–`WAITSE4`, `WAITCT1`–`WAITCT3`, `WAITPAT`, `WAITATN`, and the rest.

**Where the cog must do other work while waiting**, poll the event against the counter in a loop instead of stalling, branching on whichever fires first:

```pasm2
              getct     deadline          ' Read current time
              addct1    deadline, ##timeout   ' Deadline = now + wait
              setse1    #%110<<6 + pin    ' SE1 whenever IN is high
.race
              pollse1   wc                ' Pin ready?
        if_c  jmp       #.ready           ' Yes - go read it
              pollct1   wc                ' Timeout reached?
        if_nc jmp       #.race            ' Neither yet - keep polling
              jmp       #.timedout        ' Timed out
.ready
              rdpin     result, #pin      ' Pin won the race
              jmp       #.done
.timedout
              ' Handle the timeout
.done
```

`ADDCT1` sets counter-comparator 1 to a deadline; `POLLCT1 WC` reports (and clears) whether that deadline has passed, exactly as `POLLSE1 WC` does for the pin event. This costs a few instructions per pass and keeps the cog running — use it where the cog has real work to do between checks; otherwise prefer the `SETQ`-armed stall above. For background servicing, that same SE1 event can instead drive an interrupt (via `SETINT1`), freeing the cog to run other code between events.

**Let the smart pin time itself out.** Several input modes carry a timeout in hardware, removing the software race entirely. `P_EVENTS_TICKS` (mode `%10010`) with Y[2] = 1 is a pure timeout watchdog: it raises IN only when X clocks pass with *no* A-input event (Chapter 13); an arriving event simply restarts the X-clock window and resets Z, without raising IN. A `WAITSE1` armed on this pin therefore fires on the *timeout* — use it to detect a stalled input, not to catch the event itself. The windowed measurement modes (`%10101`–`%10111`, Chapter 15) treat X as a *minimum* window: they accumulate across whole periods until X clocks have elapsed and then let the period in progress finish, so IN is raised after *at least* X clocks — a "wait roughly this long, then read" cadence. When one of these fits, prefer it: the work is done in silicon at zero cog cost.

### Checking Without Clearing

To inspect the IN state without affecting it:
```spin2
state := PINREAD(pin)                  ' Just checks, doesn't acknowledge
```

```pasm2
              testp     #pin wc           ' Checks IN, no acknowledge
```

To read the Z value without acknowledging:
```spin2
value := RQPIN(pin)                       ' Read quietly
```

### The 2-Clock Delay

After acknowledging, wait 2 clocks before polling IN again:
```pasm2
              rdpin     result, #pin      ' Acknowledge
              nop                         ' Wait 2 clocks (NOP = 2 clocks)
              testp     #pin wc           ' Safe to poll
```

Processing between reads provides sufficient delay.


## 5.2 Continuous vs One-Shot Modes

### Continuous Modes

These modes run indefinitely once enabled, producing periodic output or ongoing measurements:

| Mode | Behavior |
|------|----------|
| NCO Frequency/Duty | Runs continuously, IN raised on overflow |
| PWM Sawtooth | Runs continuously, IN raised each frame |
| PWM Triangle | Runs continuously, IN raised every two frames (once per up-and-down cycle) |
| Quadrature Encoder | Runs continuously (or periodically with X>0) |
| Counter modes (X=0) | Totalizer mode, counts indefinitely |
| ADC modes | Samples continuously at configured rate |

**Using continuous modes:**

- Configure once
- Read results as needed (RDPIN/RQPIN)
- Update parameters anytime (WYPIN for new values)
- Mode runs until DIR cleared or reconfigured

### Periodic Modes

These modes repeat automatically but generate periodic events:

| Mode | Period Control |
|------|----------------|
| Counter modes (X>0) | X defines measurement window |
| Period measurement | X defines number of periods |
| Serial TX/RX | Operates per data word |

**Using periodic modes:**

- Each period, IN is raised
- RDPIN retrieves the last completed period's result and lowers IN; the next period is already running
- Missing reads can cause data loss (results overwritten)

### One-Shot Modes

These modes complete a defined action then stop:

| Mode | Behavior |
|------|----------|
| Pulse/Cycle Output | Outputs Y pulses, then stops |
| Transition Output | Outputs Y transitions, then stops |

```{=latex}
\enlargethispage{2\baselineskip}
```

**Using one-shot modes:**

- Configure and enable
- Wait for IN (operation complete)
- Write new Y value to restart
- Or reconfigure for new parameters

**Restarting one-shot:**
```spin2
' Wait for completion
repeat until PINREAD(pin) == 1
result := RDPIN(pin)                      ' Acknowledge

' Start new operation
WYPIN(pin, new_count)                     ' New Y value triggers restart
```


## 5.3 Multi-Pin Patterns

### Configuring Pin Groups

Use pin ranges for identical configuration:
```spin2
' Configure pins 0-7 for PWM
PINFLOAT(7..0)                            ' DIR=0: hold in reset
WRPIN(7..0, P_PWM_TRIANGLE | P_OE)
WXPIN(7..0, base_period | (frame << 16))
PINLOW(7..0)                              ' Enable all 8

' Set individual duty cycles
WYPIN(0, duty_0)
WYPIN(1, duty_1)
' ...
```

```{=latex}
\needspace{9\baselineskip}
```

```pasm2
' Pins 0-7 in one operand: base 0 and 7 more
              fltl      #0 ADDPINS 7      ' DIR=0: hold in reset
              wrpin     ##(P_PWM_TRIANGLE | P_OE), #0 ADDPINS 7
              wxpin     x_value, #0 ADDPINS 7
              drvl      #0 ADDPINS 7      ' Enable all 8
```

### Relative Pin Addressing

Smart pins can use adjacent pins for input:

**Quadrature encoder (A on pin N, B on pin N+1):**
```spin2
WRPIN(encoder_pin, P_QUADRATURE | P_PLUS1_B)
```

**Synchronous serial (data on pin N, clock on pin N+1):**
```spin2
WRPIN(data_pin, P_SYNC_RX | P_PLUS1_B)
```

The comparator is different. It always compares the pin with its odd/even partner, with no routing constant (§2.3):

```spin2
WRPIN(comp_pin, P_COMPARE_AB)             ' P10 with P11, P12 with P13
```

### Synchronized Multi-Pin Output

For phase-synchronized outputs (audio, motor control):

1. Configure all pins with same base period
2. Use NCO mode with appropriate phase offsets in X[31:16]
3. Enable all simultaneously

```spin2
' Three phase outputs on consecutive pins, phase_a the lowest
PINFLOAT(phase_c..phase_a)                ' DIR=0: hold in reset
WRPIN(phase_a, P_NCO_FREQ | P_OE)
WRPIN(phase_b, P_NCO_FREQ | P_OE)
WRPIN(phase_c, P_NCO_FREQ | P_OE)

' Same frequency, different phases (0°, 120°, 240°)
WXPIN(phase_a, 1 | (0 << 16))             ' Phase = 0
WXPIN(phase_b, 1 | (21845 << 16))         ' Phase ≈ 120°
WXPIN(phase_c, 1 | (43690 << 16))         ' Phase ≈ 240°

' Same frequency value
WYPIN(phase_a, freq_value)
WYPIN(phase_b, freq_value)
WYPIN(phase_c, freq_value)

' Enable all three at once for a coordinated start
PINLOW(phase_c..phase_a)
```

### Multi-Cog Access

When multiple cogs need the same smart pin data:

**Pattern: One owner, multiple observers**
```pasm2
' Cog 0 - Owner (uses RDPIN)
              testp     #sensor wc
        if_c  rdpin     result, #sensor   ' Read and acknowledge

' Cog 1..N - Observers (use RQPIN)
              rqpin     result, #sensor   ' Read without acknowledge
```

The owner controls the timing; observers passively read.


## 5.4 PINSTART and PINCLEAR

### PINSTART - One-Call Configuration

PINSTART combines WRPIN, WXPIN, WYPIN, and enable into one call. It writes Y before it raises DIR, which matters in three kinds of mode (§4.8; for the ADC, Chapter 16):

- **`P_PULSE`, `P_TRANSITION`, `P_ASYNC_TX`:** Yval is lost. Pass 0 and issue the starting WYPIN after PINSTART.
- **`P_REPOSITORY`:** Xval is lost, because WXPIN is ignored while DIR is low. Pass 0 and issue WXPIN after PINSTART.
- **ADC filter and bitstream modes (X[5:4] above %00):** Yval replaces the period set by X[3:0]. Pass the period as Yval: in clocks for `P_ADC`, in B-input rises for `P_ADC_EXT`, and at most 512 for bitstream capture.

```spin-syntax
PINSTART(Pin, Mode, Xval, Yval)
```

**Example:**
```spin2
' Instead of:
PINFLOAT(pin)
WRPIN(pin, P_NCO_FREQ | P_OE)
WXPIN(pin, 1)
WYPIN(pin, freq)
PINLOW(pin)

' Use:
PINSTART(pin, P_NCO_FREQ | P_OE, 1, freq)
```

### When PINSTART Helps

- Quick setup of known configurations
- Reducing code size
- Prototyping

### When to Use Raw Configuration

- Mode doesn't need all three registers
- Partial reconfiguration (WYPIN alone, for example)
- Precise control over enable timing
- PASM2 code (PINSTART is Spin2 only)

### PINCLEAR - Reset to Normal

`PINCLEAR(pin)` disables smart pin mode and returns the pin to Direct I/O — equivalent to `PINFLOAT(pin)` followed by `WRPIN(pin, 0)`. See §4.14 for the complete reset-to-normal reference.


```{=latex}
\needspace{16\baselineskip}
```

## 5.5 Debugging Smart Pins

### Verifying Configuration

**Check that mode is active:**
```spin2
' After configuration, wait up to 100 ms for the first IN
start := GETMS()
repeat until PINREAD(pin) == 1 or (GETMS() - start) > 100
if PINREAD(pin) == 1
  result := RDPIN(pin)
  DEBUG("Smart Pin active, first result: ", UHEX_(result))
else
  DEBUG("Smart Pin not responding")
```

The time limit must be longer than one full period of the mode under test.

**Inspect Z register:**
```spin2
value := RQPIN(pin)                       ' Read without disturbing
DEBUG("Z register: ", UHEX_(value))
```

### Common Configuration Errors

**No output (output modes):**

- Missing P_OE in WRPIN
- DIR still low (not enabled)
- WRPIN value has wrong mode bits

**No events (IN never goes high):**

- Mode not enabled (DIR=0)
- X register has invalid period (0 when period required)
- Mode waiting for input that isn't present

**Wrong timing:**

- X register calculation error
- Using wrong clock frequency assumption
- Frame period vs base period confusion

**Erratic behavior:**

- Configured while DIR=1 (should configure while DIR=0)
- Multiple cogs acknowledging same pin
- X or Y values out of valid range

### Debugging Checklist

1. **Is DIR=1?** - Smart pin must be enabled
2. **Is P_OE included?** - Required for output modes
3. **Is mode correct?** - Verify mode bits in WRPIN value
4. **Is X valid?** - Check period/parameter calculations
5. **Was configured while reset?** - DIR should be 0 during WRPIN
6. **Is input present?** - For input modes, verify signal at pin

### Using Scope/Logic Analyzer

For timing issues:

1. Capture the pin output
2. Verify frequency/period matches expectations
3. Check for glitches during configuration
4. Verify phase relationships in multi-pin setups


## 5.6 Performance Considerations

### Instruction Timing

| Instruction | Cycles |
|-------------|--------|
| WRPIN/WXPIN/WYPIN | 2 |
| RDPIN/RQPIN | 2 |
| AKPIN | 2 |
| TESTP/TESTPN | 2 |

### Configuration Overhead

Full configuration (DIRL + WRPIN + WXPIN + WYPIN + DRVL) = 10 cycles.

For frequently-reconfigured modes, consider:

- Just updating Y (WYPIN) when only output value changes
- Using reset (DIRL + DRVL = 4 cycles) instead of full reconfig; the pulse, transition, and asynchronous transmit modes then need Y written again

### Read Overhead

RDPIN every event: 2 cycles + polling overhead.

For high-frequency events:

- Use larger measurement windows (X register)
- Read less frequently
- Some events are lost when results are overwritten before they are read

### When Overhead Matters

- Events faster than ~10 MHz at 200 MHz sysclk
- Tight timing loops
- Multiple smart pins requiring attention

### When Overhead is Negligible

- Events slower than 1 MHz
- Occasional configuration changes
- Asynchronous operation (smart pin runs independently)


## 5.7 Troubleshooting Quick Reference

### "Pin Not Responding"

| Check | Action |
|-------|--------|
| DIR state | Ensure DRVL/DRVH/PINLOW was executed after configuration |
| WRPIN value | Verify mode bits are correct (%SSSSS field) |
| Pin number | Confirm correct pin in all instructions |
| Cog conflict | Check if another Cog is controlling the pin |

### "No Output"

| Check | Action |
|-------|--------|
| P_OE | Add P_OE to WRPIN value for output modes |
| Drive strength | Ensure not set to P_HIGH_FLOAT / P_LOW_FLOAT |
| Mode requires Y | Some modes need WYPIN before output starts |
| Reset during config | Configure with DIR=0, then enable |

### "Wrong Frequency/Timing"

| Check | Action |
|-------|--------|
| X register | Verify base period calculation |
| Y register | For NCO, verify frequency calculation |
| Clock frequency | Confirm _clkfreq matches actual clock |
| Frame vs base | X[31:16] is frame, X[15:0] is base |

### "Events Too Fast/Slow"

| Check | Action |
|-------|--------|
| Measurement window | X register sets window for counter modes |
| Sample period | Check ADC sample rate setting |
| Base period | NCO/PWM timing derived from base period |
| Same event counted twice | Wait 2 clocks after acknowledge before polling |

### "IN Never Goes High"

| Check | Action |
|-------|--------|
| Mode enabled | DIR must be 1 |
| Input present | For input modes, verify signal at pin |
| X = 0 issue | Some modes need X > 0 to generate events |
| Missed edge | Arm a rising-edge event before the pin starts (§5.1) |

### "Data Corrupted/Wrong"

| Check | Action |
|-------|--------|
| Read timing | Read before next event overwrites result |
| Bit width | Ensure Z interpretation matches mode |
| C flag | Some modes put extra data in C flag |
| Multi-Cog | Only one Cog should RDPIN; others use RQPIN |

### "Works Then Stops"

| Check | Action |
|-------|--------|
| One-shot mode | May need WYPIN to restart |
| Y exhausted | Pulse/Transition modes count down Y |
| Buffer overflow | Reading too slowly loses data |


## 5.8 Best Practices Summary

### Configuration

1. Always configure while DIR=0 (reset state)
2. Include P_OE for output modes
3. Verify calculations for X and Y values
4. Enable after WRPIN/WXPIN (DRVL/DRVH); WYPIN before or after, except in trigger modes, where it comes after, as does WXPIN in the long repository (§4.8)

### Operation

1. Poll IN before reading (avoid unnecessary reads)
2. Use RQPIN for observers, RDPIN for owner
3. Update Y for new output values (don't reconfigure)
4. Reset (DIRL + DRVL) is faster than reconfigure; trigger modes then need a new Y

### Multi-Pin

1. Use pin ranges for identical configurations
2. Enable simultaneously for synchronization
3. Use relative addressing for related pins
4. Designate one cog as owner for shared pins

### Debugging

1. Start simple - verify basic operation first
2. Check DIR and P_OE before investigating further
3. Use RQPIN to inspect without disturbing
4. Verify calculations independently


*This chapter completes Part I: Fundamentals. For specific smart pin mode documentation, proceed to Part II (Output Modes), Part III (Input Modes), or Part IV (Special Modes).*


# Part II: Output Modes

# Chapter 6: Digital Output {#ch6}

This chapter covers digital output configurations using P_NORMAL mode (%00000) with enhanced pin settings. While not technically a "smart pin mode," these configurations use WRPIN to set drive characteristics, polarity, and output topology—extending basic Direct I/O with hardware-configurable behavior.

## 6.1 Overview

### P_NORMAL Mode

When WRPIN bits [5:1] = %00000, the pin operates in P_NORMAL mode—basic Direct I/O with enhanced characteristics. The pin is controlled by DIR and OUT bits (via DRVH, DRVL, etc.) but with configurable:

- Drive strength (high and low independently)
- Output polarity (inverted or normal)
- Input conditioning (Schmitt trigger, comparator)

### When to Use P_NORMAL Output

**Use P_NORMAL output for:**

- Simple on/off control (LEDs, relays, enables)
- Software-timed signals (bit-banging)
- Irregular patterns not suited to smart pin automation
- Open-drain/open-collector interfaces
- When cog control is preferred over autonomy

**Consider smart pin modes (Chapters 7-11) for:**

- Precise timing requirements
- Free-running oscillators
- PWM at high frequencies
- Serial communication
- Autonomous operation

## 6.2 Output Configurations

### Push-Pull Output (Standard)

The default configuration: both high and low are actively driven.

**Configuration:**
```spin2
WRPIN(pin, P_HIGH_FAST | P_LOW_FAST)      ' Default drive strength
```

Or use Direct I/O without WRPIN (defaults apply):
```spin2
PINHIGH(pin)                              ' Drives high
PINLOW(pin)                               ' Drives low
```

**Drive Strength Options:**

| High Drive | Low Drive | Use Case |
|------------|-----------|----------|
| P_HIGH_FAST | P_LOW_FAST | Standard digital (30mA) |
| P_HIGH_1K5 | P_LOW_1K5 | Current-limited (~2mA) |
| P_HIGH_1MA | P_LOW_1MA | Current-source LED drive |

```{=latex}
\needspace{22\baselineskip}
```

**Example - External LED with current limiting:**

The LED is wired from the pin to ground. Drive strength does not affect the LEDs on the Parallax boards, which sit behind a buffer.

```spin2
CON
  LED_PIN = 16                            ' External LED to ground

PUB setup()
  ' 1.5kΩ series resistance limits current
  WRPIN(LED_PIN, P_HIGH_1K5 | P_LOW_FAST)

PUB led_on()
  PINHIGH(LED_PIN)

PUB led_off()
  PINLOW(LED_PIN)
```

```pasm2
              wrpin     ##(P_HIGH_1K5 | P_LOW_FAST), #LED_PIN
              drvh      #LED_PIN          ' LED on
              drvl      #LED_PIN          ' LED off
```

### Open-Drain Output

Drives low actively; floats when logically high. Requires external pull-up resistor. Used for I²C, 1-Wire, and multi-master buses.

**Configuration:**
```spin2
WRPIN(pin, P_HIGH_FLOAT | P_LOW_FAST)
```

**Behavior:**

- PINHIGH/DRVH → Pin floats (external pull-up pulls high)
- PINLOW/DRVL → Pin drives low

**Example - I²C-style bus:**

```spin2
CON
  SDA_PIN = 0
  SCL_PIN = 1

PUB setup_i2c()
  ' Open-drain with fast low drive
  WRPIN(SDA_PIN, P_HIGH_FLOAT | P_LOW_FAST | P_SCHMITT_A)
  WRPIN(SCL_PIN, P_HIGH_FLOAT | P_LOW_FAST | P_SCHMITT_A)
  
  ' Release lines (high via external pull-ups)
  PINHIGH(SDA_PIN)
  PINHIGH(SCL_PIN)

PUB sda_low()
  PINLOW(SDA_PIN)                         ' Drive low

PUB sda_release()
  PINHIGH(SDA_PIN)                        ' Float (pull-up makes high)

PUB sda_read() : state
  state := PINREAD(SDA_PIN)               ' Read current state
```

```pasm2
' Open-drain configuration
              wrpin ##(P_HIGH_FLOAT | P_LOW_FAST | P_SCHMITT_A), #SDA_PIN
              
' Drive low
              drvl      #SDA_PIN
              
' Release (float high)
              drvh      #SDA_PIN

' Read
              testp     #SDA_PIN wc       ' C = SDA state
```

`TESTP` is used for the read-back (rather than reading the INA register) deliberately: it sees the pin two clocks old versus three for INA — one clock fresher, which matters on a fast bus where a line is driven and immediately sampled (see §1.2).

**With a 15kΩ Pull-Up:**

If external pull-up isn't available, use the pin's resistive drive:
```spin2
WRPIN(pin, P_HIGH_15K | P_LOW_FAST)       ' 15kΩ pull-up when high
```

Note that this is a substitute for open-drain, not open-drain itself: with `P_HIGH_15K` the high side actively drives through 15 kΩ rather than floating. That is fine when the P2 is the only device that can pull the line up, and it is weaker than a typical external pull-up, so it may not meet bus specifications at higher speeds. On a genuine multi-master bus, where another device must be able to hold the line low against everything else on it, use `P_HIGH_FLOAT` with an external pull-up.

### Open-Source Output

Drives high actively; floats when logically low. Less common than open-drain.

**Configuration:**
```spin2
WRPIN(pin, P_HIGH_FAST | P_LOW_FLOAT)
```

**Behavior:**

- PINHIGH/DRVH → Pin drives high
- PINLOW/DRVL → Pin floats (external pull-down pulls low)

### Inverted Output

Output logic is inverted from the OUT bit.

**Configuration:**
```spin2
WRPIN(pin, P_INVERT_OUTPUT)
```

```{=latex}
\needspace{6\baselineskip}
```

**Behavior:**

- PINHIGH/DRVH (OUT=1) → Pin drives LOW
- PINLOW/DRVL (OUT=0) → Pin drives HIGH

**Use Case:** Active-low devices where software logic is more natural as active-high.

**Example - Active-low LED:**

```spin2
CON
  LED_PIN = 16                            ' External LED and resistor
                                          ' to 3.3 V: lights on low

PUB setup()
  WRPIN(LED_PIN, P_INVERT_OUTPUT)

PUB led_on()
  PINHIGH(LED_PIN)                        ' Drives LOW, LED on

PUB led_off()
  PINLOW(LED_PIN)                         ' Drives HIGH, LED off
```

### Tri-State Output

Explicit control of output enable separate from output value.

**Pattern 1: Using DIR for enable**

```spin2
' Output disabled (floating)
PINFLOAT(pin)

' Output enabled, driving high (or low)
PINHIGH(pin)                              ' or PINLOW(pin)
```

`PINFLOAT` clears OUT, and `PINHIGH` and `PINLOW` write it, so the value and the enable change together. To enable a pin with its OUT bit unchanged, use DIRH in PASM2.

**Pattern 2: Pre-setting value before enable**

The FLT instructions set OUT while keeping DIR=0, so the level is ready before the pin drives:

```pasm2
' Pre-set output high, pin floating
              flth      #pin              ' DIR=0, OUT=1

' Later, enable output (immediately high, no glitch)
              dirh      #pin              ' DIR=1, drives high
```

## 6.3 Software-Timed Output Patterns

### Bit-Banging Serial

For non-standard protocols or when smart pin serial modes don't fit:

```spin2
CON
  _clkfreq = 200_000_000
  TX_PIN = 20
  BIT_TIME = _clkfreq / 9_600             ' Clocks per bit

PUB main()
  PINHIGH(TX_PIN)                         ' Line idles high
  WAITMS(2)                               ' Longer than one frame
  send_byte("P")
  send_byte("2")
  repeat                                  ' Keep the line driven

PRI send_byte(char) | edge_time
  edge_time := GETCT()
  PINLOW(TX_PIN)                          ' Start bit (low)

  repeat 8                                ' Data bits, LSB first
    WAITCT(edge_time += BIT_TIME)
    PINWRITE(TX_PIN, char & 1)
    char >>= 1

  WAITCT(edge_time += BIT_TIME)
  PINHIGH(TX_PIN)                         ' Stop bit (high)
  WAITCT(edge_time += BIT_TIME)
```

Every edge is timed from the one start time, so the time the loop itself takes does not add up from bit to bit. The bit time must stay longer than one pass of the loop.

### Pulse Generation

```spin2
PUB pulse(pin, width_us)
  PINHIGH(pin)
  WAITUS(width_us)
  PINLOW(pin)
```

```pasm2
pulse         drvh      pin
              waitx     width             ' High for width + 4 clocks
              drvl      pin
              ret
```

### Fast Toggle

A fast software toggle loop:

```pasm2
.fast_toggle
              drvh      #pin              ' 2 cycles
              drvl      #pin              ' 2 cycles
              jmp       #.fast_toggle     ' 4 cycles
              
' Total: 8 cycles per complete cycle = 25 MHz at 200 MHz sysclk
  ' (The 3-clock output latency is a one-time pipeline offset,
  ' not a per-edge cost)
```

The 3-clock output latency is a fixed pipeline delay — it sets *when* each edge reaches the pad (3 clocks after the instruction completes), not *how often* edges can be produced. It does not lower the toggle frequency; throughput is set by the instruction count in the loop.

## 6.4 Timing Analysis

### Instruction Timing

| Quantity | Cycles | At 200 MHz |
|----------|--------|------------|
| DRVH/DRVL execution — cost **per transition** (throughput) | 2 | 10 ns |
| Output pipeline delay — fixed **latency** (instruction completes → pin edge) | 3 | 15 ns |
| Latency, instruction *start* → pin edge (2 + 3) | 5 | 25 ns |

**How to read this table:** the per-transition *cost* is the **2-clock** instruction time — that is what limits how fast edges can be emitted, and because back-to-back instructions pipeline, edges follow at the instruction rate. The **3-clock pipeline delay is latency, not throughput**: it shifts *when* an edge reaches the pad (5 clocks total from instruction start) but is a one-time offset, *not* added to every transition. Do **not** sum 2 + 3 to compute a per-edge rate.

### Maximum Toggle Rate

The fastest software toggle uses `REP` to remove branch overhead. `REP` repeats an instruction block without any per-iteration branch, so each `DRVNOT` costs only its own 2 clocks:

```pasm2
              rep       #1,#0       ' Repeat next instruction indefinitely
              drvnot    #pin        ' 2 cycles per toggle
```
Period: 2 cycles per toggle = 10 ns → 100M toggles/s at 200 MHz sysclk — i.e. a 50 MHz square wave.

**Branch-based tight loop** (pays the 4-clock taken branch on every edge):
```pasm2
              drvnot    #pin              ' 2 cycles
              jmp       #$-1              ' 4 cycles (taken branch)
```
Period: 6 cycles = 30 ns → ~33 MHz toggle (edge) rate at 200 MHz sysclk — i.e. a ~16.7 MHz square wave — 3× slower than the `REP` form because of the branch overhead.

The 3-clock output latency shifts *when* edges reach the pad but does not reduce the edge rate; the actual rate is set by the loop's instruction count (the per-transition cost), not by the latency.

### When Direct I/O is Faster

Direct I/O is faster than smart pins for:

- Infrequent, irregular pulses
- One-shot signals
- Quick on/off without setup overhead

Smart pins are faster when:

- Continuous waveforms are needed
- Cog should be free for other work
- Precise timing independent of software

### Smart Pin Overhead

Smart pin configuration takes ~10 cycles (DIRL + WRPIN + WXPIN + WYPIN + DRVL). For a single pulse, Direct I/O is more efficient. For continuous operation, smart pin overhead is negligible.

## 6.5 Worked Examples

### Example 1: Status LED with Blink

An external LED, wired from the pin to ground, takes its current from the pin's 1 mA source and needs no resistor.

```{.spin2 caption="ch06-current-drive-blink.spin2"}
CON
  _clkfreq = 200_000_000
  LED_PIN = 16                        ' External LED, pin to ground
  BLINK_MS = 500

PUB main()
  ' Current source: brightness set by the pin, not by a resistor
  WRPIN(LED_PIN, P_HIGH_1MA | P_LOW_FAST)

  repeat
    PINHIGH(LED_PIN)
    WAITMS(BLINK_MS)
    PINLOW(LED_PIN)
    WAITMS(BLINK_MS)
```

```pasm2
CON
  _clkfreq = 200_000_000

DAT           org

              wrpin     ##(P_HIGH_1MA | P_LOW_FAST), #16

.loop         drvh      #16
              waitx     half_sec
              drvl      #16
              waitx     half_sec
              jmp       #.loop

half_sec      long      100_000_000       ' 0.5 sec at 200 MHz
```

### Example 2: I²C Bit-Bang (Open-Drain)

```spin2
CON
  SDA = 0
  SCL = 1

PUB i2c_init()
  WRPIN(SDA, P_HIGH_FLOAT | P_LOW_FAST | P_SCHMITT_A)
  WRPIN(SCL, P_HIGH_FLOAT | P_LOW_FAST | P_SCHMITT_A)
  PINHIGH(SDA)                            ' Release both
  PINHIGH(SCL)

PUB i2c_start()
  PINHIGH(SDA)
  PINHIGH(SCL)
  WAITUS(5)
  PINLOW(SDA)                             ' SDA low while SCL high
  WAITUS(5)
  PINLOW(SCL)

PUB i2c_stop()
  PINLOW(SDA)
  PINHIGH(SCL)
  WAITUS(5)
  PINHIGH(SDA)                            ' SDA high while SCL high
```

### Example 3: Stepper Motor Pulses

```spin2
CON
  STEP_PIN = 10
  DIR_PIN = 11
  STEPS_PER_REV = 200

PUB main()
  step_forward(STEPS_PER_REV)             ' One turn forward
  WAITMS(500)
  step_reverse(STEPS_PER_REV)             ' One turn back

PUB step_forward(steps)
  PINHIGH(DIR_PIN)                        ' Direction: forward
  make_steps(steps)

PUB step_reverse(steps)
  PINLOW(DIR_PIN)                         ' Direction: reverse
  make_steps(steps)

PRI make_steps(steps)
  if steps > 0
    repeat steps
      PINHIGH(STEP_PIN)
      WAITUS(10)                          ' Pulse width
      PINLOW(STEP_PIN)
      WAITUS(1000)                        ' Step delay
```

```{=latex}
\enlargethispage{3\baselineskip}
```

## 6.6 Configuration Quick Reference

| Topology | WRPIN Value |
|----------|-------------|
| Push-pull (standard) | `P_HIGH_FAST` \| `P_LOW_FAST` |
| Push-pull (current limit) | `P_HIGH_1K5` \| `P_LOW_1K5` |
| Open-drain | `P_HIGH_FLOAT` \| `P_LOW_FAST` |
| Weak-high / strong-low (open-drain substitute) | `P_HIGH_15K` \| `P_LOW_FAST` |
| Open-source | `P_HIGH_FAST` \| `P_LOW_FLOAT` |
| Inverted | `P_INVERT_OUTPUT` |
| LED current source | `P_HIGH_1MA` \| `P_LOW_FAST` |


*This chapter covered software-controlled digital output. For hardware-timed pulses, see Chapter 7. For continuous waveforms, see Chapters 8 (NCO) and 9 (PWM).*

# Chapter 7: Pulse & Transition — Signal Generation {#ch7}

This chapter covers hardware-generated pulses and transitions using two smart pin modes: **P_PULSE** (%00100) for generating counted pulse cycles, and **P_TRANSITION** (%00101) for generating counted signal transitions.


## 7.1 Overview

### Pulse vs Transition

**P_PULSE (Pulse/Cycle Output):**

- Generates a programmable number of pulse cycles
- Each cycle has configurable high-time and low-time
- Output returns to low when complete
- Y register controls the number of cycles

**P_TRANSITION (Transition Output):**

- Generates a programmable number of signal transitions (edges)
- Each transition occurs at a fixed base period
- Output remains at final state when complete
- Y register controls the number of transitions

### When to Use These Modes

**Use P_PULSE for:**

- Stepper motor step pulses
- Trigger pulses with specific counts
- Timed burst generation
- PWM with controlled duration

**Use P_TRANSITION for:**

- Precise edge generation
- RS-485 direction control timing
- Delayed signal change, with the base period restarted first (§7.7, Example 2)
- Clock bursts with known edge count


## 7.2 P_PULSE Mode (%00100)

### Function

P_PULSE generates a specified number of pulse cycles. Each cycle consists of a programmable high-time followed by a programmable low-time. When the cycle count reaches zero, the output remains low and IN is raised.

### Configuration

| Register | Field | Purpose |
|----------|-------|---------|
| X[15:0] | Base period | Total cycle length in clock cycles |
| X[31:16] | Compare value | Output HIGH while counter > this; numerically the LOW-time clocks |
| Y[31:0] | Cycle count | Number of cycles to generate |

### Output Behavior

On each clock, the base period counter counts from X[15:0] down to 1, then restarts. The output is:

- **HIGH** when counter > X[31:16] AND Y > 0
- **LOW** otherwise

After each complete base period (counter reaches 1), Y is decremented. When Y reaches 0, the output stays low and IN is raised.

### Timing Diagram

For X[15:0] = 4, X[31:16] = 2, Y = 3:

```{=latex}
\DiagPulseOutput
```

### Duty Cycle Calculation

The duty cycle is determined by the compare value relative to the base period:

```formula
High time = X[15:0] - X[31:16] clocks
Low time  = X[31:16] clocks
Duty cycle = (X[15:0] - X[31:16]) / X[15:0]
```

**Special cases:**

- X[31:16] = 0: Output stays high for the entire period (100% duty), so the Y cycles merge into one long high of Y × X[15:0] clocks
- X[31:16] = X[15:0]: Output stays low (0% duty)

### Configuration Sequence

**Spin2:**
```spin2
CON
  PULSE_PIN = 10
  BASE_PERIOD = 1000                      ' 1000 clocks per cycle
  LOW_TIME = 500                          ' X[31:16]: 500 lo, 500 hi (50%)
  CYCLE_COUNT = 10                        ' Generate 10 pulses

PUB generate_pulses() | ack
  PINFLOAT(PULSE_PIN)                     ' Reset
  WRPIN(PULSE_PIN, P_PULSE | P_OE)        ' Configure mode
  WXPIN(PULSE_PIN, BASE_PERIOD | (LOW_TIME << 16))  ' Set timing
  PINLOW(PULSE_PIN)                       ' Enable
  
  WYPIN(PULSE_PIN, CYCLE_COUNT)           ' Trigger: generate 10 pulses
  
  ' Wait for completion
  repeat until PINREAD(PULSE_PIN) == 1
  ack := RDPIN(PULSE_PIN)        ' Acknowledge completion (discard value)
```

**PASM2:**
```pasm2
              dirl      #PULSE_PIN
              wrpin     ##(P_PULSE | P_OE), #PULSE_PIN
              wxpin     ##(BASE_PERIOD | (LOW_TIME << 16)), #PULSE_PIN
              drvl      #PULSE_PIN
              
              wypin     #CYCLE_COUNT, #PULSE_PIN     ' Trigger
              
.wait         testp     #PULSE_PIN wc
        if_nc jmp       #.wait
              rdpin     result, #PULSE_PIN           ' Acknowledge
```

### Retriggering

Writing a non-zero Y value — whether the pin is idle (Y already 0) or a sequence is still running (Y > 0) — begins pulse output at the next base period boundary. There is no immediate-start fast path; every non-zero Y write is honored at the next base period.

This allows continuous pulse generation or mid-stream adjustment.


## 7.3 P_TRANSITION Mode (%00101)

### Function

P_TRANSITION generates a specified number of signal transitions (edges). Each transition occurs at the base period boundary. The output toggles on each boundary until the transition count reaches zero.

### Configuration

| Register | Field | Purpose |
|----------|-------|---------|
| X[15:0] | Base period | Clocks between transitions |
| Y[31:0] | Transition count | Number of edges to generate |

### Output Behavior

When Y is written with a non-zero value:

1. At each base period, the output toggles
2. Y is decremented after each toggle
3. When Y reaches 0, toggling stops
4. IN is raised
5. Output remains at its final state

The base period counter runs freely from the moment DIR rises. The first toggle comes at the next boundary, which is 1 to X[15:0] clocks after the WYPIN; the toggles after it are X[15:0] clocks apart. Where the first delay must be known, restart the counter by taking DIR low and high just before the WYPIN.

### Timing Diagram

For X[15:0] = 100, Y = 4, starting from low:

```{=latex}
\DiagTransitionOutput
```

### Configuration Sequence

**Spin2:**
```spin2
CON
  TRANS_PIN = 11
  EDGE_PERIOD = 200                       ' 200 clocks between edges
  EDGE_COUNT = 8                          ' Generate 8 edges (4 cycles)

PUB generate_transitions() | ack
  PINFLOAT(TRANS_PIN)
  WRPIN(TRANS_PIN, P_TRANSITION | P_OE)
  WXPIN(TRANS_PIN, EDGE_PERIOD)
  PINLOW(TRANS_PIN)
  
  WYPIN(TRANS_PIN, EDGE_COUNT)            ' Trigger
  
  repeat until PINREAD(TRANS_PIN) == 1
  ack := RDPIN(TRANS_PIN)                 ' Acknowledge (discard value)
```

**PASM2:**
```pasm2
              dirl      #TRANS_PIN
              wrpin     ##(P_TRANSITION | P_OE), #TRANS_PIN
              wxpin     #EDGE_PERIOD, #TRANS_PIN
              drvl      #TRANS_PIN
              
              wypin     #EDGE_COUNT, #TRANS_PIN
              
.wait         testp     #TRANS_PIN wc
        if_nc jmp       #.wait
              rdpin     result, #TRANS_PIN
```

### Transition Count and Final State

The final output state depends on:

- Initial state (low after reset)
- Number of transitions (odd = opposite state, even = same state)

| Initial | Transitions | Final |
|---------|-------------|-------|
| Low | 1 | High |
| Low | 2 | Low |
| Low | 3 | High |
| Low | 4 | Low |


## 7.4 Applicable P_ Constants

Both modes support these configuration options:

| Constant | Purpose |
|----------|---------|
| `P_OE` | **Required** - Enable output |
| `P_INVERT_OUTPUT` | Invert output polarity |
| `P_HIGH_FAST` | Fast high drive (default) |
| `P_LOW_FAST` | Fast low drive (default) |
| `P_HIGH_1K5` / `P_LOW_1K5` | Current-limited drive |

**Example - Inverted output:**
```spin2
WRPIN(pin, P_PULSE | P_OE | P_INVERT_OUTPUT)
```


## 7.5 Timing Calculations

### Pulse Width Calculation

For P_PULSE:
```formula
Pulse period = X[15:0] × (1 / sysclk)
High time = (X[15:0] - X[31:16]) × (1 / sysclk)
```

**Example at 200 MHz:**
```formula
X[15:0] = 2000, X[31:16] = 500
Period    = 2000 / 200MHz = 10 µs
High time = (2000 - 500) / 200MHz = 7.5 µs
Low time  = 500 / 200MHz = 2.5 µs
Duty cycle = 1500 / 2000 = 75%
```

### Transition Period Calculation

For P_TRANSITION:
```formula
Time between edges = X[15:0] × (1 / sysclk)
```

**Example at 200 MHz:**
```formula
X[15:0] = 1000
Edge period = 1000 / 200MHz = 5 µs
```

### Timing at Different Clock Frequencies

| sysclk | X value for 1 µs | X value for 10 µs |
|--------|------------------|-------------------|
| 100 MHz | 100 | 1000 |
| 180 MHz | 180 | 1800 |
| 250 MHz | 250 | 2500 |
| 350 MHz | 350 | 3500 |

*Three different limits sit behind that table, and each has a different owner. The P2 Datasheet's AC Characteristics rate the PLL system clock at **180 MHz typical** and **320 MHz maximum**, with the 180 MHz figure specified up to 105 °C. The Silicon Documentation separately notes that the PLL can be pushed to **350 MHz** in VCO/1 mode (%PPPP = 15) for fastest overclocking — an overclock ceiling, not a rating. So 250 MHz is inside the datasheet maximum but above the typical rating, and 350 MHz is outside the datasheet entirely. Operation above 180 MHz depends on cooling and duty cycle; sustained high-throughput work generates heat that limits the usable maximum. (180 MHz and 320 MHz: P2 Datasheet, AC Characteristics; 350 MHz VCO/1 ceiling: Parallax Propeller 2 Documentation.)*


## 7.6 Comparison: When to Use Each Mode

| Requirement | Use |
|-------------|-----|
| Fixed number of pulses | P_PULSE |
| Specific duty cycle | P_PULSE |
| Single delayed edge | P_TRANSITION with Y=1, base period restarted first |
| Clock burst with edge count | P_TRANSITION |
| Asymmetric high/low times | P_PULSE |
| Equal high/low times | Either (P_TRANSITION simpler) |
| Stay high after pulse train | P_TRANSITION (odd count) |
| Return to low after | P_PULSE |

### Pulse vs Transition vs Software

| Approach | Best For |
|----------|----------|
| P_PULSE | Precise pulse trains, stepper motors |
| P_TRANSITION | Edge counting, clock bursts |
| Software (DRVH/DRVL) | Irregular patterns, conditional logic |


## 7.7 Worked Examples

### Example 1: Stepper Motor Step Pulse

```{.spin2 caption="ch07-step-motor-pulses.spin2"}
CON
  _clkfreq = 200_000_000
  STEP_PIN = 10                       ' STEP input of the motor driver
  STEPS = 200                         ' Pulses to send
  STEP_PERIOD = 60_000                ' 300 us: 3,333 steps a second
  STEP_HIGH = 2_000                   ' 10 us high time
  STEP_LOW = STEP_PERIOD - STEP_HIGH  ' X[31:16] is the low time
  STEP_X = STEP_LOW << 16 | STEP_PERIOD

PUB main()
  step_motor(STEPS)
  repeat                              ' Keep the pin driven low

PRI step_motor(count)
' Send count step pulses and return when the last one is complete.
  if count > 0                        ' A count of 0 raises no IN
    PINFLOAT(STEP_PIN)
    WRPIN(STEP_PIN, P_PULSE | P_OE)
    WXPIN(STEP_PIN, STEP_X)
    PINLOW(STEP_PIN)

    WYPIN(STEP_PIN, count)            ' Start the pulses

    repeat until PINREAD(STEP_PIN)    ' IN rises when all are sent
    AKPIN(STEP_PIN)                   ' Lower IN again
```

The longest base period is 65,535 clocks, 328 µs at 200 MHz. A motor that needs slower steps, or a ramp up to speed, takes its pulses one at a time from the program.

### Example 2: RS-485 Transmit Disable Delay

After transmitting, delay before releasing the line. Taking DIR low and high restarts the base period, so the delay is measured from that moment. DE does not glitch: the smart pin's reset output is low, which the inversion turns into high.

```spin2
CON
  _clkfreq = 200_000_000
  DE_PIN = 20                             ' Driver Enable
  DISABLE_DELAY = 2000                    ' 10 µs delay

PUB setup_de()
  PINFLOAT(DE_PIN)
  WRPIN(DE_PIN, P_TRANSITION | P_OE | P_INVERT_OUTPUT)
  WXPIN(DE_PIN, DISABLE_DELAY)
  tx_begin()

PUB tx_begin()
  ' Reset output is low, inverted to high: driver enabled
  PINFLOAT(DE_PIN)
  PINLOW(DE_PIN)

PUB tx_complete()
  tx_begin()                              ' Restart the base period
  WYPIN(DE_PIN, 1)                        ' One transition: high → low
  ' DE goes low DISABLE_DELAY clocks after the restart
```

`tx_begin()` also enables the driver before each new transmission.

### Example 3: Trigger Pulse Burst

```spin2
CON
  TRIG_PIN = 15
  PULSE_WIDTH = 100                       ' 500 ns at 200 MHz
  PULSE_COUNT = 5

PUB trigger_burst() | ack
  PINFLOAT(TRIG_PIN)
  WRPIN(TRIG_PIN, P_PULSE | P_OE)
  WXPIN(TRIG_PIN, (PULSE_WIDTH * 2) | (PULSE_WIDTH << 16))  ' 50% duty
  PINLOW(TRIG_PIN)
  
  WYPIN(TRIG_PIN, PULSE_COUNT)
  
  repeat until PINREAD(TRIG_PIN) == 1
  ack := RDPIN(TRIG_PIN)                  ' Acknowledge (discard value)
```

### Example 4: PASM2 Step Burst

```pasm2
CON
  _clkfreq = 200_000_000
  STEP_PIN = 10
  STEP_PERIOD = 60_000                 ' 300 us
  STEP_LOW = 58_000                    ' X[31:16] compare = low-time clocks

DAT           org

' Setup
              dirl      #STEP_PIN
              wrpin     ##(P_PULSE | P_OE), #STEP_PIN
              wxpin     ##(STEP_PERIOD | (STEP_LOW << 16)), #STEP_PIN
              drvl      #STEP_PIN

' Send one burst of steps
              wypin     #200, #STEP_PIN

.wait         testp     #STEP_PIN wc      ' IN rises after the last pulse
        if_nc jmp       #.wait
              akpin     #STEP_PIN         ' Another WYPIN sends more

              jmp       #$                ' Done
```


## 7.8 Quick Reference

### P_PULSE Configuration

| Parameter | Register | Range | Notes |
|-----------|----------|-------|-------|
| Base period | X[15:0] | 1-65535 | Clocks per cycle |
| Compare value | X[31:16] | 0-65535 | Output HIGH when counter > this (low-time clocks); 0 merges the cycles into one high |
| Cycle count | Y[31:0] | 1 to 2³²-1 | Pulses to generate (0 = idle) |

### P_TRANSITION Configuration

| Parameter | Register | Range | Notes |
|-----------|----------|-------|-------|
| Edge period | X[15:0] | 1-65535 | Clocks between edges |
| Edge count | Y[31:0] | 1 to 2³²-1 | Transitions to make (0 = idle) |

### Reset State

Both modes when DIR=0:

- IN = low
- Output = low
- Y = 0


*This chapter covered hardware-timed pulse and transition generation. For continuous waveform generation, see Chapter 8 (NCO) and Chapter 9 (PWM).*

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

# Chapter 9: PWM Output {#ch9}

This chapter covers the three Pulse Width Modulation (PWM) modes: **P_PWM_TRIANGLE** (%01000) for symmetric triangle-wave PWM, **P_PWM_SAWTOOTH** (%01001) for asymmetric sawtooth-wave PWM, and **P_PWM_SMPS** (%01010) for switch-mode power supply control with feedback.


## 9.1 PWM Fundamentals

### What is PWM?

Pulse Width Modulation controls the average power delivered to a load by varying the duty cycle of a digital signal. The duty cycle is the percentage of time the signal is high during each period.

### P2 PWM Architecture

All three PWM modes share a common architecture:

```{=latex}
\DiagPwmArch
```

### Key Terminology

| Term | Definition |
|------|------------|
| **Base period** | X[15:0] clock cycles between counter updates |
| **Frame period** | X[31:16] base periods forming one counter cycle |
| **PWM period** | Time for complete PWM cycle (depends on mode) |
| **Duty value** | Y[15:0] comparison threshold |

### Mode Comparison

| Mode | Counter Pattern | PWM Period | Best For |
|------|-----------------|------------|----------|
| P_PWM_TRIANGLE | Up-down | 2 × frame period | Smooth transitions |
| P_PWM_SAWTOOTH | Up only | 1 × frame period | Fast switching |
| P_PWM_SMPS | Up with feedback | Variable | Power supply |

### Complementary Outputs and Dead-Band

Each smart pin drives **one** physical pin, so a single PWM smart pin produces **one** output. There is no single-pin "complementary output" mode and no built-in dead-band. A complementary pair — for example the high-side and low-side gates of a half-bridge — is **always two smart pins**, one per side, enabled together and coordinated carefully.

The two pins share one frame period; the low-side pin inverts its output (`P_INVERT_OUTPUT`) so the pair switches complementarily. The **dead-band** — the brief interval where *both* outputs are off, which prevents shoot-through in a half-bridge — is produced in **software**, by offsetting the two duty values so their active intervals never overlap. This needs triangle PWM. With sawtooth PWM, the frame wrap leaves one of the two switching edges without a dead-band:

```spin2
CON
  PWM_H = 16                          ' High-side gate
  PWM_L = 17                          ' Low-side gate, the next pin
  BOTH = PWM_H ADDPINS 1
  FRAME = 2_000                       ' Counted down and back up
  DEAD_GAP = 25                       ' 2 x 25 clocks = 250 ns at 200 MHz

PUB half_bridge_init()
  PINFLOAT(BOTH)
  WRPIN(PWM_H, P_PWM_TRIANGLE | P_OE)
  WRPIN(PWM_L, P_PWM_TRIANGLE | P_OE | P_INVERT_OUTPUT)
  WXPIN(BOTH, FRAME << 16 | 1)        ' Same frame on both pins
  WYPIN(PWM_H, 0)                     ' These two values hold
  WYPIN(PWM_L, FRAME)                 ' both sides off
  PINLOW(BOTH)                        ' One write starts both together

PUB set_half_bridge(duty) | high_duty, low_duty
  high_duty := (duty - DEAD_GAP) #> 0 <# (FRAME - 2 * DEAD_GAP)
  low_duty := (duty + DEAD_GAP) <# FRAME
  AKPIN(PWM_H)
  repeat until PINREAD(PWM_H)         ' Wait for a new PWM period, so
  WYPIN(PWM_H, high_duty)             ' both values take effect at the
  WYPIN(PWM_L, low_duty)              ' start of the next one
```

The high side conducts while the counter is at or below its duty value, the low side while the counter is above its own. The upper limit on `high_duty` keeps the dead-band where one PWM period meets the next.

There is no dead-band-width register: the width is whatever timing offset the two pins are given, and the right value depends on the switches and the load.

**Keep the gate driver disabled while DIR is low.** The low-side pin is inverted and has `P_OE`, so in reset it drives **high**: from its WRPIN until DIR rises, and again after DIR falls or the cog stops. A half-bridge needs a gate driver with an enable input that a pull-down on the board holds off, and the program raises that enable only once both pins are running.

## 9.2 P_PWM_TRIANGLE Mode (%01000)

### Function

P_PWM_TRIANGLE generates a symmetric PWM waveform using an up-down counter. The counter counts from the frame period value down to 1, then from 1 back up to the frame period value, creating a triangle wave pattern.

### Counter Behavior

```layout
Frame = 4

Counter:  4 → 3 → 2 → 1     (count down)
          1 → 2 → 3 → 4     (count up)
          → repeat

PWM Period = 2 × Frame Period × Base Period
```

### Output Logic

At each base period:

- If Y[15:0] >= counter → output HIGH
- If Y[15:0] < counter → output LOW

### Configuration

| Register | Field | Purpose |
|----------|-------|---------|
| X[15:0] | Base period | Clock cycles per counter update (1-65536; 0 selects 65536) |
| X[31:16] | Frame period | Counter range (1-65536; a field value of 0 selects 65536) |
| Y[15:0] | Duty value | 0 (always low) to frame period (always high) |

The two ends of the duty range need a frame period of 65,535 or less. With a frame field of 0 (65,536), Y = 0 still gives short pulses, and no 16-bit Y reaches always high.

### Timing Formulas

```formula
PWM frequency = sysclk / (2 × X[31:16] × X[15:0])

PWM period = 2 × X[31:16] × X[15:0] / sysclk

Duty cycle = Y[15:0] / X[31:16] × 100%
```

### Worked Example

**1 kHz triangle PWM at 50% duty with 200 MHz sysclk:**

```formula
Target: 1 kHz PWM, 50% duty
PWM period = 1/1000 = 1 ms = 200,000 clocks

Frame goes in the 16-bit X[31:16] field (max 65,535). The
period needs frame × base = 100,000, so split it across the two:

Choose: Base period = 2, Frame period = 50,000
  → PWM period = 2 × 50,000 × 2 = 200,000 clocks ✓

Duty = 50% = 25,000 / 50,000
  → Y = 25,000
```

### Configuration Sequence

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  PWM_PIN = 20

PUB triangle_pwm(freq_hz, duty_percent) | base, frame, y_val
  ' PWM period (clocks) = 2 * frame * base; frame must fit the 16-bit field
  frame := _clkfreq / (2 * freq_hz)    ' = frame * base (base starts at 1)
  base  := 1
  repeat while frame > $FFFF           ' grow base until frame fits 16 bits
    base += 1
    frame := _clkfreq / (2 * freq_hz * base)
  y_val := frame * duty_percent / 100

  PINFLOAT(PWM_PIN)
  WRPIN(PWM_PIN, P_PWM_TRIANGLE | P_OE)
  WXPIN(PWM_PIN, base | (frame << 16)) ' Base period, frame period
  WYPIN(PWM_PIN, y_val)
  PINLOW(PWM_PIN)
```

**PASM2:**
```pasm2
              dirl      #PWM_PIN
              wrpin     ##(P_PWM_TRIANGLE | P_OE), #PWM_PIN
              wxpin     x_val, #PWM_PIN
              dirh      #PWM_PIN
              wypin     y_val, #PWM_PIN
```

### Duty Cycle Waveform

For frame period = 8, duty value = 6:

```{=latex}
\DiagPwmTriangle
```

The symmetric counting centers the high pulse in the PWM period.


## 9.3 P_PWM_SAWTOOTH Mode (%01001)

### Function

P_PWM_SAWTOOTH generates an asymmetric PWM waveform using an up-only counter. The counter counts from 1 up to the frame period value, then resets to 1.

### Counter Behavior

```layout
Frame = 4

Counter:  1 → 2 → 3 → 4     (count up)
          1 → 2 → 3 → 4     (count up, repeat)

PWM Period = Frame Period × Base Period
```

### Key Difference from Triangle

| Aspect | P_PWM_TRIANGLE | P_PWM_SAWTOOTH |
|--------|----------------|----------------|
| Counter pattern | Up-down | Up only |
| PWM period | 2 × frame × base | 1 × frame × base |
| Frequency at same X | Half | Full |
| Edges per cycle | 2 symmetric | 2 asymmetric |

### Configuration

| Register | Field | Purpose |
|----------|-------|---------|
| X[15:0] | Base period | Clock cycles per counter update |
| X[31:16] | Frame period | Counter range (1-65536; a field value of 0 selects 65536) |
| Y[15:0] | Duty value | 0 (always low) to frame period (always high), for a frame period of 65,535 or less |

### Timing Formulas

```formula
PWM frequency = sysclk / (X[31:16] × X[15:0])

PWM period = X[31:16] × X[15:0] / sysclk

Duty cycle = Y[15:0] / X[31:16] × 100%
```

### Worked Example

**10 kHz sawtooth PWM at 25% duty with 200 MHz sysclk:**

```formula
Target: 10 kHz PWM, 25% duty
PWM period = 1/10,000 = 100 µs = 20,000 clocks

Choose: Base period = 1, Frame period = 20,000
  → PWM period = 20,000 × 1 = 20,000 clocks ✓

Duty = 25% = 5,000 / 20,000
  → Y = 5,000
```

### Configuration Sequence

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  PWM_PIN = 20

PUB sawtooth_pwm(freq_hz, duty_percent) | base, frame, y_val
  ' PWM period (clocks) = frame * base; frame must fit the 16-bit field
  frame := _clkfreq / freq_hz          ' = frame * base (base starts at 1)
  base  := 1
  repeat while frame > $FFFF           ' grow base until frame fits 16 bits
    base += 1
    frame := _clkfreq / (freq_hz * base)
  y_val := frame * duty_percent / 100

  PINFLOAT(PWM_PIN)
  WRPIN(PWM_PIN, P_PWM_SAWTOOTH | P_OE)
  WXPIN(PWM_PIN, base | (frame << 16))
  WYPIN(PWM_PIN, y_val)
  PINLOW(PWM_PIN)
```

**PASM2:**
```pasm2
              dirl      #PWM_PIN
              wrpin     ##(P_PWM_SAWTOOTH | P_OE), #PWM_PIN
              wxpin     x_val, #PWM_PIN
              dirh      #PWM_PIN
              wypin     y_val, #PWM_PIN
```

### Duty Cycle Waveform

For frame period = 8, duty value = 3:

```{=latex}
\DiagPwmSawtooth
```

The pin output is a rectangular PWM pulse with sharp digital edges in both directions. The "sawtooth" name refers to the internal counter, which ramps slowly from 1 up to the frame period and then resets quickly to 1.


## 9.4 P_PWM_SMPS Mode (%01010)

### Function

P_PWM_SMPS generates PWM output for switch-mode power supply control with voltage and current feedback. This mode extends sawtooth PWM with two feedback inputs that control cycle initiation and output cutoff.

### Feedback Inputs

| Input | Function | Source |
|-------|----------|--------|
| A-input | Voltage feedback | Low = start new cycle |
| B-input | Current limit | High = immediate output low |

### Operation Sequence

1. Counter runs sawtooth pattern (1 to frame period)
2. At frame end, wait for A-input to go low (voltage sag)
3. When A goes low, start new cycle, capture Y, raise IN
4. During cycle, if B-input goes high, force output low for remainder

The **IN flag rising marks the cycle boundary** — the instant a fresh Y is captured for the new cycle. That makes IN the synchronization cue for software: wait on (or poll) IN before writing the next duty value with WYPIN, and the update lands cleanly on the upcoming cycle instead of mid-pulse.

### Block Diagram

```{=latex}
\DiagSmpsBlock
```

### Configuration

| Register | Field | Purpose |
|----------|-------|---------|
| X[15:0] | Base period | Clock cycles per counter update |
| X[31:16] | Frame period | Maximum PWM pulse width |
| Y[15:0] | Duty value | PWM threshold (can be set once) |

### Input Selection

Use mode field bits to select A and B input sources:

| Constant | Effect |
|----------|--------|
| P_PLUS1_A | A-input from pin+1 |
| P_MINUS1_A | A-input from pin-1 |
| P_PLUS1_B | B-input from pin+1 |
| P_MINUS1_B | B-input from pin-1 |

### Typical SMPS Circuit

The PWM pin drives the gate of the switching FET. When the FET turns off, the inductor on its drain shoots high, and the diode passes that pulse into the capacitor that holds the output voltage.

```{=latex}
\DiagSmpsCircuit
```

### Configuration Sequence

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  SMPS_PIN = 20                             ' FET gate
  V_SENSE = 21                              ' Voltage feedback (A-input)
  I_SENSE = 19                              ' Current sense (B-input)

PUB smps_controller(duty_percent, volt_level, current_level) ...
    | mode, frame, y_val
  ' Each sense pin reads high while its input is above its level.
  ' The levels are 8-bit: 0 to 255 across the pin's 3.3 V supply.
  PINFLOAT(V_SENSE)
  WRPIN(V_SENSE, P_LEVEL_A | volt_level << 8)
  PINFLOAT(I_SENSE)
  WRPIN(I_SENSE, P_LEVEL_A | current_level << 8)

  ' Configure SMPS controller
  frame := 256                              ' 256 steps
  y_val := frame * duty_percent / 100
  mode := P_PWM_SMPS | P_OE | P_PLUS1_A | P_MINUS1_B

  PINFLOAT(SMPS_PIN)
  WRPIN(SMPS_PIN, mode)
  WXPIN(SMPS_PIN, 25 | (frame << 16))       ' 25 clocks base
  WYPIN(SMPS_PIN, y_val)
  PINLOW(SMPS_PIN)
```

**PASM2:**
```pasm2
              dirl      #SMPS_PIN
              mov       smps_cfg, ##(P_PWM_SMPS | P_OE)
              or        smps_cfg, ##(P_PLUS1_A | P_MINUS1_B)
              wrpin     smps_cfg, #SMPS_PIN
              wxpin     x_val, #SMPS_PIN
              dirh      #SMPS_PIN
              wypin     y_val, #SMPS_PIN    ' Set once, runs autonomously
```

### Set-and-Forget Operation

P_PWM_SMPS is designed for autonomous operation. After initial configuration with WYPIN, the smart pin:

- Monitors voltage via A-input
- Initiates pulses when voltage sags
- Limits current via B-input
- Requires no software intervention


## 9.5 Dynamic Duty Cycle Updates

### Updating Y Register

Triangle and sawtooth PWM modes capture Y[15:0] at the start of each PWM period: every frame period in sawtooth mode, every two frame periods in triangle mode. (SMPS mode is event-driven: it captures Y[15:0] after the frame period completes *and* the A-input goes low — not at a fixed clock boundary.)

```{=latex}
\needspace{8\baselineskip}
```

To change duty cycle:

**Spin2:**
```spin2
WYPIN(PWM_PIN, new_duty_value)
```

**PASM2:**
```pasm2
              wypin     new_duty, #PWM_PIN
```

The new value takes effect at the start of the next PWM period, preventing glitches.

### Glitch-Free Updates

The Y capture mechanism ensures:

- Mid-cycle writes do not affect current cycle
- New duty applies at the start of the next PWM period
- No partial pulses or timing artifacts

### Update Timing

For smooth transitions, update rate should be much slower than PWM frequency:

| Application | PWM Frequency | Update Rate |
|-------------|---------------|-------------|
| LED dimming | 500 Hz | 50-100 Hz |
| Motor control | 20 kHz | 1-5 kHz |
| Audio | 100 kHz | 44.1 kHz |


## 9.6 PWM Resolution and Frequency Tradeoffs

### Resolution vs Frequency

PWM resolution depends on frame period (X[31:16]):

| Frame Period | Resolution | Max Frequency, triangle (200 MHz) |
|--------------|------------|------------------------|
| 256 | 8-bit | 390.6 kHz |
| 512 | 9-bit | 195.3 kHz |
| 1024 | 10-bit | 97.7 kHz |
| 4096 | 12-bit | 24.4 kHz |
| 65535 | 16-bit | 1.5 kHz |

These are triangle-mode maxima (`sysclk / (2 * frame)`). Sawtooth uses the full frame as one period, so its maximum frequency is double each value.

### Choosing Parameters

**For motor control (20 kHz, triangle mode):**
```formula
Frame period = 200_000_000 / (2 × 20_000) = 5,000
  (triangle: period = 2 × frame × base)
Actual resolution = log2(5,000) ≈ 12.3 bits
Y range: 0 to 5,000
```

**For LED dimming (500 Hz, sawtooth mode):**
```formula
PWM period = 200_000_000 / 500 = 400,000 clocks
Must limit to 65535 max, use base period
Base = 7, Frame = 57,143
Actual resolution = log2(57,143) ≈ 15.8 bits
Y range: 0 to 57,143
```


## 9.7 Worked Examples

### Example 1: LED Brightness Control

```{.spin2 caption="ch09-pwm-led-fade.spin2"}
CON
  _clkfreq = 200_000_000
  LED_PIN = 56                        ' P2 Edge LED; use 38 on the 32MB Edge
  PWM_FREQ = 500                      ' 500 Hz (no flicker)

  ' One PWM period is 200 MHz / 500 = 400,000 clocks. That is too big
  ' for the 16-bit frame field, so it is split: base x frame = period.
  FRAME_PERIOD = 50_000
  BASE_PERIOD = _clkfreq / PWM_FREQ / FRAME_PERIOD
  PWM_X = FRAME_PERIOD << 16 | BASE_PERIOD

  FADE_STEP = FRAME_PERIOD / 100      ' 1% of full brightness
  STEP_MS = 20                        ' 2 seconds for each fade

PUB main() | brightness
  PINFLOAT(LED_PIN)
  WRPIN(LED_PIN, P_PWM_SAWTOOTH | P_OE)
  WXPIN(LED_PIN, PWM_X)
  WYPIN(LED_PIN, 0)                   ' Start at 0%
  PINLOW(LED_PIN)

  repeat
    repeat brightness from 0 to FRAME_PERIOD step FADE_STEP
      WYPIN(LED_PIN, brightness)      ' Fade up
      WAITMS(STEP_MS)
    repeat brightness from FRAME_PERIOD to 0 step FADE_STEP
      WYPIN(LED_PIN, brightness)      ' Fade down
      WAITMS(STEP_MS)
```

### Example 2: Servo Motor Control

A standard hobby servo takes one pulse every 20 ms (50 Hz), and the pulse width sets its position. A 1.5 ms pulse is the center. For a servo with 180° of travel, the nominal range is 0.5 to 2.5 ms; 0.7 to 2.2 ms is safer on Parallax standard servos. This example uses 1 to 2 ms, which turns such a servo over the middle part of its travel. With a base period of 1 µs, Y is the pulse width in microseconds:

```spin2
CON
  _clkfreq = 200_000_000
  SERVO_PIN = 20
  BASE_PERIOD = _clkfreq / 1_000_000        ' 1 µs
  FRAME_PERIOD = 20_000                     ' 20,000 µs = 50 Hz
  SERVO_MIN = 1_000                         ' Shortest pulse, in µs
  SERVO_MAX = 2_000                         ' Longest pulse, in µs

PUB main()
  servo_init()
  repeat                                    ' From end to end and back
    set_servo_position(0)
    WAITMS(1_000)
    set_servo_position(100)
    WAITMS(1_000)

PUB servo_init()
  PINFLOAT(SERVO_PIN)
  WRPIN(SERVO_PIN, P_PWM_SAWTOOTH | P_OE)
  WXPIN(SERVO_PIN, BASE_PERIOD | (FRAME_PERIOD << 16))
  WYPIN(SERVO_PIN, (SERVO_MIN + SERVO_MAX) / 2)  ' Center
  PINLOW(SERVO_PIN)

PUB set_servo_position(percent) | span
  ' 0 to 100% of the range SERVO_MIN to SERVO_MAX
  percent := 0 #> percent <# 100
  span := SERVO_MAX - SERVO_MIN
  WYPIN(SERVO_PIN, SERVO_MIN + span * percent / 100)
```

### Example 3: Motor Speed Control with Acceleration

```spin2
CON
  _clkfreq = 200_000_000
  MOTOR_PIN = 16
  PWM_FREQ = 20_000                         ' 20 kHz (inaudible)

VAR
  long current_speed
  long target_speed
  long frame_period

PUB main()
  motor_init()
  set_motor_speed(50)                       ' Run up to 50%
  repeat
    motor_update()                          ' One step every 10 ms
    WAITMS(10)

PUB motor_init()
  frame_period := _clkfreq / (2 * PWM_FREQ) ' triangle period = 2 x frame

  PINFLOAT(MOTOR_PIN)
  WRPIN(MOTOR_PIN, P_PWM_TRIANGLE | P_OE)   ' Triangle for smooth drive
  WXPIN(MOTOR_PIN, 1 | (frame_period << 16))
  WYPIN(MOTOR_PIN, 0)
  PINLOW(MOTOR_PIN)

  current_speed := 0
  target_speed := 0

PUB set_motor_speed(percent)
  target_speed := frame_period * percent / 100

PUB motor_update() | delta
  ' Call periodically for acceleration control
  if current_speed < target_speed
    delta := (target_speed - current_speed) / 10 + 1
    current_speed += delta
  elseif current_speed > target_speed
    delta := (current_speed - target_speed) / 10 + 1
    current_speed -= delta

  WYPIN(MOTOR_PIN, current_speed)
```

### Example 4: PASM2 High-Frequency PWM

This code runs in a cog of its own. Spin2 starts it with `COGINIT(COGEXEC_NEW, @entry, @duty)`, which puts the hub address of the long `duty` in PTRA. Any cog can then change the duty by writing that long.

```pasm2
CON
  _clkfreq = 200_000_000
  PWM_PIN  = 20                    ' CON symbol → #PWM_PIN is the value 20

DAT           org
entry
' 100 kHz PWM with ~11-bit resolution (log2(2000) ≈ 11)
              dirl      #PWM_PIN
              wrpin     ##(P_PWM_SAWTOOTH | P_OE), #PWM_PIN
              wxpin     ##$07D0_0001, #PWM_PIN      ' Frame=2000, Base=1
              dirh      #PWM_PIN
              wypin     ##1000, #PWM_PIN  ' 50% duty (1000 of 2000)

' Update duty in real-time
pwm_loop
              rdlong    new_duty, ptra    ' 0 to 2000
              wypin     new_duty, #PWM_PIN
              waitx     delay
              jmp       #pwm_loop

new_duty      long      0
delay         long      20_000                      ' Update rate
```


## 9.8 Quick Reference

### P_PWM_TRIANGLE Configuration

| Parameter | Register | Formula |
|-----------|----------|---------|
| Base period | X[15:0] | Clock cycles per update |
| Frame period | X[31:16] | Counter range |
| Duty value | Y[15:0] | 0 to frame period |
| PWM frequency | - | sysclk / (2 × frame × base) |
| Duty cycle | - | Y / frame × 100% |

### P_PWM_SAWTOOTH Configuration

| Parameter | Register | Formula |
|-----------|----------|---------|
| Base period | X[15:0] | Clock cycles per update |
| Frame period | X[31:16] | Counter range |
| Duty value | Y[15:0] | 0 to frame period |
| PWM frequency | - | sysclk / (frame × base) |
| Duty cycle | - | Y / frame × 100% |

### P_PWM_SMPS Configuration

| Parameter | Register | Purpose |
|-----------|----------|---------|
| Base period | X[15:0] | Clock cycles per update |
| Frame period | X[31:16] | Maximum pulse width |
| Duty value | Y[15:0] | PWM threshold |
| A-input | Mode bits | Voltage feedback |
| B-input | Mode bits | Current limit |

### Mode Constants

| Constant | Value | Purpose |
|----------|-------|---------|
| P_PWM_TRIANGLE | %01000 | Symmetric PWM |
| P_PWM_SAWTOOTH | %01001 | Asymmetric PWM |
| P_PWM_SMPS | %01010 | SMPS with feedback |
| P_OE | - | Enable output |
| P_INVERT_OUTPUT | - | Invert PWM signal |
| P_PLUS1_A | - | A from pin+1 |
| P_MINUS1_A | - | A from pin-1 |
| P_PLUS1_B | - | B from pin+1 |
| P_MINUS1_B | - | B from pin-1 |

```{=latex}
\needspace{9\baselineskip}
```

### Reset State (DIR=0)

All PWM modes:

- IN = low
- Output = low; with `P_INVERT_OUTPUT` and `P_OE`, the pin is driven high
- Y[15:0] = captured (ready for DIR=1)


*This chapter covered PWM output modes. For DAC-based analog output, see Chapter 10. For serial transmission modes, see Chapter 11.*

# Chapter 10: DAC Output {#ch10}

This chapter covers digital-to-analog conversion using the P2's built-in DAC capabilities. Topics include the resistor DAC output options, 8-bit direct DAC control, and 16-bit dithered DAC modes: **P_DAC_DITHER_RND** (%00010) and **P_DAC_DITHER_PWM** (%00011).

## 10.1 DAC Architecture Overview

### P2 DAC Structure

Each P2 I/O pin includes analog output capability through a resistive DAC network. The DAC operates at 8-bit resolution natively, with dithering modes available to achieve effective 16-bit resolution.

```{=latex}
\DiagDacStructure
```

### DAC Mode Enable

The DAC output requires M[12:10] = %101 in the pin configuration. This is automatically set by the P_DAC_* constants:

| Constant | Resistance | Voltage Range | Current Capability |
|----------|------------|---------------|-------------------|
| P_DAC_990R_3V | 990Ω | 0 to 3.3V | ~3.3 mA max |
| P_DAC_600R_2V | 600Ω | 0 to 2.0V | ~3.3 mA max |
| P_DAC_124R_3V | 124Ω | 0 to 3.3V | ~27 mA max |
| P_DAC_75R_2V | 75Ω | 0 to 2.0V | ~27 mA max |

### Resolution Options

| Mode | Resolution | Update Rate | Best For |
|------|------------|-------------|----------|
| Direct (M[7:0]) | 8-bit | One WRPIN per value | Static levels |
| Dithered PRNG | 16-bit | Sample period | Control signals |
| Dithered PWM | 16-bit | Sample period | Audio |

## 10.2 Resistor DAC Options

### Understanding the DAC Network

The P2 uses a resistor-weighted DAC that switches between voltage rails. The resistance values determine both the output impedance and the voltage swing.

### P_DAC_990R_3V

High impedance, full voltage range.

**Specifications:**

- Output impedance: 990Ω
- Voltage range: 0V to 3.3V
- Bit weight: 3.3V / 256 = 12.9 mV/LSB
- Drive current: Limited (~3.3 mA at full scale)

**Best for:**

- High-impedance loads
- Voltage references
- Signals to op-amp inputs
- Low-power applications

**Spin2:**
```spin2
WRPIN(pin, P_DAC_990R_3V | level << 8)    ' level is 0 to 255
PINLOW(pin)                               ' DIR=1 enables the DAC
```

Leave `P_OE` out of a static level. With no smart pin mode active, that bit hands the DAC to one of the cog's DAC channels, and the level in the mode word is not used. OUT stays low because OUT=1 also turns on the pin's ADC.

### P_DAC_600R_2V

Lower impedance, reduced voltage range.

**Specifications:**

- Output impedance: 600Ω
- Voltage range: 0V to 2.0V
- Bit weight: 2.0V / 256 = 7.8 mV/LSB
- Drive current: Moderate (~3.3 mA at full scale)

**Best for:**

- Interface to 2V systems
- Better load driving than 990Ω
- Moderate current requirements

### P_DAC_124R_3V

Low impedance, full voltage range.

**Specifications:**

- Output impedance: 124Ω
- Voltage range: 0V to 3.3V
- Bit weight: 3.3V / 256 = 12.9 mV/LSB
- Drive current: High (~27 mA at full scale)

**Best for:**

- Driving cables
- Direct speaker drive
- LED brightness control
- Low-impedance loads

### P_DAC_75R_2V

Lowest impedance, reduced voltage range.

**Specifications:**

- Output impedance: 75Ω
- Voltage range: 0V to 2.0V
- Bit weight: 2.0V / 256 = 7.8 mV/LSB
- Drive current: Highest (~27 mA at full scale)

```{=latex}
\needspace{6\baselineskip}
```

**Best for:**

- 75Ω cable termination
- Video signals (though limited to 2V)
- Maximum current drive

### Selection Guide

| Application | Recommended | Reason |
|-------------|-------------|--------|
| Op-amp input | P_DAC_990R_3V | High impedance acceptable |
| Audio to amp | P_DAC_600R_2V | Balance of drive and range |
| Direct speaker | P_DAC_124R_3V | Current drive needed |
| LED control | P_DAC_124R_3V | Current source capability |
| Coax cable | P_DAC_75R_2V | Impedance matching |

## 10.3 Direct 8-bit DAC Control

### Using WRPIN for Static DAC

For simple DAC output without smart pin modes, write the value directly:

**Spin2:**
```spin2
CON
  DAC_PIN = 20

PUB set_voltage_8bit(value) | mode
  ' Configure for 8-bit DAC output
  ' Value in M[7:0] of WRPIN D operand
  mode := (value << 8) | P_DAC_124R_3V
  WRPIN(DAC_PIN, mode)
  PINLOW(DAC_PIN)                         ' DIR=1 enables the DAC

PUB voltage_to_dac(millivolts) : dac_value
  ' Convert millivolts to 8-bit DAC value (3.3V range)
  dac_value := millivolts * 256 / 3300
  dac_value := 0 #> dac_value <# 255
```

**PASM2:**
```pasm2
              ' Set DAC to mid-scale (128)
              mov       dac_mode, ##($80 << 8) | P_DAC_990R_3V
              wrpin     dac_mode, #DAC_PIN
              dirh      #DAC_PIN
```

### Updating DAC Value

To change the DAC output, issue a new WRPIN with the updated M[7:0] field:

**Spin2:**
```spin2
PUB update_dac(pin, range, value)
  ' range is the P_DAC_* constant the pin was set up with
  WRPIN(pin, range | (value & $FF) << 8)
```

WRPIN replaces the whole mode word, so each update names the DAC range again.

### BIT_DAC Mode

With `P_BITDAC` in the mode word and no smart pin mode active, OUT selects between two DAC levels held in M[7:4] and M[3:0]:

- OUT=1: M[7:4] duplicated as {M[7:4], M[7:4]}
- OUT=0: M[3:0] duplicated as {M[3:0], M[3:0]}

This creates a simple 2-level DAC controlled by the OUT bit. Without `P_BITDAC`, OUT does not switch the level.

```spin2
' OUT=1 gives level $FF, OUT=0 gives level $44
WRPIN(pin, P_DAC_990R_3V | P_BITDAC | $F4 << 8)
PINHIGH(pin)                              ' $FF
PINLOW(pin)                               ' $44
```

## 10.4 16-bit Dithered DAC Modes

**The largest valid value is $FF00.** Both dithered modes take a 16-bit value in Y[15:0], and anything above $FF00 is clipped down to $FF00, the highest level these modes give.

### Dithering Concept

The P2 achieves 16-bit DAC resolution using 8-bit hardware plus temporal dithering. By rapidly switching between adjacent 8-bit values in a precise pattern, the time-averaged output achieves 16-bit resolution.

```formula
Target: $8040 (16-bit)
Upper 8 bits: $80 (128)
Lower 8 bits: $40 (64 of 256)

Output pattern: 75% at $80, 25% at $81
Average = 0.75 × 128 + 0.25 × 129 = 128.25 ≈ $80.40
```

> **"16-bit" here is nominal — a *temporal-averaging* resolution, not absolute accuracy.** The hardware DAC is 8-bit (256 levels); dithering trades time for amplitude resolution, so the effective bits realized depend on the low-pass filtering and settling of whatever the pin drives. Treat 16-bit as the averaged-over-time ceiling, not a guaranteed per-sample precision. (For pseudo-random *noise* output — mode %00001 — see §18.3.)

> **Two independent rates — the dither runs far faster than the sample updates.** The pseudo-random dither is applied to the 8-bit DAC **on every system clock**; it is *not* gated by the sample period. `X[15:0]` is a separate timer that decides only when `Y` is re-captured as the next output value and `IN` is raised (set it to `1` for immediate updates). So an 8-bit dither does **not** imply a sysclk/256 output rate — the 16-bit result comes from time-averaging the per-clock dither, with no fixed frame.

### P_DAC_DITHER_RND (%00010)

Uses pseudo-random dithering for smooth 16-bit output.

**Characteristics:**

- Random switching between adjacent levels
- Uniform spectral distribution of dither noise
- No periodic artifacts
- Suitable for control signals

**Configuration:**

| Register | Purpose |
|----------|---------|
| X[15:0] | Sample period in clocks (1 = immediate update) |
| Y[15:0] | 16-bit DAC value, $0000 to $FF00 |
| Z | ADC accumulation (if OUT=1, TT bit 0 set) |

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  DAC_PIN = 20

PUB dithered_dac_prng(value16) | mode
  ' Setup 16-bit PRNG dithered DAC
  mode := P_DAC_DITHER_RND | P_DAC_124R_3V | P_OE

  PINFLOAT(DAC_PIN)
  WRPIN(DAC_PIN, mode)
  WXPIN(DAC_PIN, 1)                       ' Immediate updates
  WYPIN(DAC_PIN, value16)
  PINLOW(DAC_PIN)

PUB update_value(value16)
  WYPIN(DAC_PIN, value16)                 ' Takes effect immediately
```

**PASM2:**
```pasm2
              dirl      #DAC_PIN
              wrpin ##(P_DAC_DITHER_RND | P_DAC_124R_3V | P_OE), #DAC_PIN
              wxpin     #1, #DAC_PIN       ' Immediate mode
              dirh      #DAC_PIN
              wypin     value16, #DAC_PIN
```

### P_DAC_DITHER_PWM (%00011)

Uses PWM dithering for better dynamic range.

**Characteristics:**

- Maximum 2 transitions per 256 clocks
- Lower switching noise than PRNG
- Fclock/256 component at -48 dB
- Suitable for audio applications

**Configuration:**

| Register | Purpose |
|----------|---------|
| X[15:0] | Sample period (must be multiple of 256) |
| Y[15:0] | 16-bit DAC value, $0000 to $FF00 |
| Z | ADC accumulation (if OUT=1, TT bit 0 set) |

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  DAC_PIN = 20
  SAMPLE_PERIOD = 256                     ' Minimum (256 clocks)

PUB dithered_dac_pwm(value16) | mode
  ' Setup 16-bit PWM dithered DAC
  mode := P_DAC_DITHER_PWM | P_DAC_600R_2V | P_OE

  PINFLOAT(DAC_PIN)
  WRPIN(DAC_PIN, mode)
  WXPIN(DAC_PIN, SAMPLE_PERIOD)           ' Must be multiple of 256
  WYPIN(DAC_PIN, value16)
  PINLOW(DAC_PIN)

PUB update_value_sync(value16)
  ' Wait for sample complete before update
  repeat until PINREAD(DAC_PIN)
  WYPIN(DAC_PIN, value16)
```

**PASM2:**
```pasm2
              dirl      #DAC_PIN
              wrpin ##(P_DAC_DITHER_PWM | P_DAC_600R_2V | P_OE), #DAC_PIN
              wxpin     ##256, #DAC_PIN    ' Sample period
              dirh      #DAC_PIN
              wypin     value16, #DAC_PIN

.wait         testp     #DAC_PIN wc        ' Wait for IN flag
        if_nc jmp       #.wait
              wypin     new_value, #DAC_PIN
```

### Comparing Dithering Methods

| Aspect | PRNG Dither | PWM Dither |
|--------|-------------|------------|
| Transitions | Random (many) | Max 2 per 256 clocks |
| Spectrum | White noise floor | Fclock/256 tone at -48 dB |
| Dynamic range | Good | Better |
| Best for | Control signals | Audio |
| Sample period | Any value ≥1 | Multiple of 256 |

## 10.5 DAC with Other Modes

### NCO + DAC for Waveform Generation

Combine NCO frequency generation with DAC output:

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  WAVE_PIN = 20

PUB nco_dac_wave(freq_hz) | mode, y_val
  ' NCO toggles BIT_DAC between two 4-bit DAC levels
  ' M[7:4]=$F sets the 'high' level, M[3:0]=$0 sets the 'low' level
  mode := P_NCO_FREQ | P_DAC_990R_3V | P_OE | ($F0 << 8)
  y_val := freq_hz FRAC _clkfreq

  PINFLOAT(WAVE_PIN)
  WRPIN(WAVE_PIN, mode)
  WXPIN(WAVE_PIN, 1)
  WYPIN(WAVE_PIN, y_val)
  PINLOW(WAVE_PIN)
```

In DAC_MODE a non-DAC smart mode like NCO does not feed the 8-bit DAC directly; its 1-bit output drives BIT_DAC, toggling the pin between the two 4-bit levels held in M[7:4] and M[3:0]. Setting M[7:4]=$F and M[3:0]=$0 produces a full-swing square wave; with external RC filtering it approximates a sine wave. (Leaving M[7:0]=0 makes both levels 0V, so the pin never swings.)

### PWM + DAC Integration

PWM modes can combine with DAC. Like NCO, a PWM smart mode in DAC_MODE drives BIT_DAC with its 1-bit output, toggling between the two 4-bit levels in M[7:4] and M[3:0] — those nibbles must be populated or the pin stays at 0V. RC-filter the pin to recover the analog average:

```spin2
' PWM triangle toggles BIT_DAC between two 4-bit levels;
' M[7:4]=$F 'high', M[3:0]=$0 'low' — RC-filter the pin for analog output
mode := P_PWM_TRIANGLE | P_DAC_600R_2V | P_OE | ($F0 << 8)
```

## 10.6 ADC Feedback

### Monitoring DAC Loading

Dithered DAC modes support ADC feedback to measure pin loading. [Rev C]{.silicon-note topic="DAC-mode ADC feedback needs TT bit 0"} OUT runs the ADC only while TT bit 0 is set in the WRPIN word (`P_OE` sets it); with TT = %00, raising OUT runs nothing.

**Spin2:**
```spin2
PUB read_dac_loading(pin) : loading
  ' Enable ADC feedback: OUT=1 (pin set up with P_OE)
  PINWRITE(pin, 1)

  ' Let the period now running end, then wait for one full period
  repeat 2
    AKPIN(pin)
    repeat until PINREAD(pin)

  ' 16-bit result; the mask drops the C flag in bit 31
  loading := RDPIN(pin) & $FFFF
```

The ADC accumulates samples during the sample period set in X, so the measurement needs a long period: with X = 1, each result covers a single clock and means nothing. The result indicates how the DAC output is being loaded by external circuitry.

### Load Detection Applications

- Verify expected load impedance
- Detect open/short conditions
- Implement current limiting
- Calibrate DAC output

## 10.7 Voltage Calculation

### 8-bit DAC Voltage

```formula
Voltage = (DAC_value / 256) × Full_Scale_Voltage

For P_DAC_990R_3V, P_DAC_124R_3V:
  Voltage = (DAC_value / 256) × 3.3V

For P_DAC_600R_2V, P_DAC_75R_2V:
  Voltage = (DAC_value / 256) × 2.0V
```

### 16-bit DAC Voltage

These formulas hold for values up to $FF00, the largest valid one.

```formula
Voltage = (DAC_value / 65536) × Full_Scale_Voltage

For 3.3V range:
  Voltage = (DAC_value / 65536) × 3.3V
  Resolution = 3.3V / 65536 = 50.4 µV/LSB

For 2.0V range:
  Voltage = (DAC_value / 65536) × 2.0V
  Resolution = 2.0V / 65536 = 30.5 µV/LSB
```

### Voltage to DAC Value

**Spin2:**
```spin2
PUB millivolts_to_dac16(mv, full_scale_mv) : dac16
  ' Convert millivolts to 16-bit DAC value
  dac16 := (mv * 65536) / full_scale_mv
  dac16 := 0 #> dac16 <# $FF00            ' $FF00 is full scale

PUB set_voltage_mv(pin, mv)
  ' Set DAC to specific voltage (3.3V full scale)
  wypin(pin, millivolts_to_dac16(mv, 3300))
```

## 10.8 Worked Examples

### Example 1: Simple Voltage Reference

```spin2
CON
  _clkfreq = 200_000_000
  REF_PIN = 20
  DAC_FULL = $FF00                        ' Largest valid DAC value

PUB main()
  set_2v5_reference()
  repeat                                  ' Keep the pin enabled

PUB voltage_reference(millivolts) | mode, dac_val
  ' Create stable voltage reference
  ' Using 16-bit PWM dithered DAC for precision

  mode := P_DAC_DITHER_PWM | P_DAC_990R_3V | P_OE
  dac_val := (millivolts * 65536) / 3300 <# DAC_FULL

  PINFLOAT(REF_PIN)
  WRPIN(REF_PIN, mode)
  WXPIN(REF_PIN, 256)                     ' Minimum sample period
  WYPIN(REF_PIN, dac_val)
  PINLOW(REF_PIN)

PUB set_2v5_reference()
  voltage_reference(2500)                 ' 2.5V output
```

### Example 2: Audio Waveform Generator

```{.spin2 caption="ch10-audio-dac.spin2"}
CON
  _clkfreq = 200_000_000
  AUDIO_PIN = 20                      ' To an amplifier input
  TONE_HZ = 440

  ' PWM dither needs a period that is a multiple of 256 clocks, so
  ' 44.1 kHz is rounded to the nearest rate above it: 4352 clocks
  ' at 200 MHz, about 46 kHz. The tone is figured from that real rate.
  WANTED_RATE = 44_100
  DITHER_CLKS = 256
  SAMPLE_CLKS = _clkfreq / WANTED_RATE / DITHER_CLKS * DITHER_CLKS
  SAMPLE_RATE = _clkfreq / SAMPLE_CLKS

  DAC_MID = $7F80                     ' Middle of $0000 to $FF00
  SINE_PEAK = $7F7E                   ' Largest swing that fits
  FULL_CIRCLE = 0                     ' QSIN: 2^32 steps in a circle

PUB main() | phase, phase_step, sample
  PINFLOAT(AUDIO_PIN)
  WRPIN(AUDIO_PIN, P_DAC_DITHER_PWM | P_DAC_600R_2V | P_OE)
  WXPIN(AUDIO_PIN, SAMPLE_CLKS)
  WYPIN(AUDIO_PIN, DAC_MID)
  PINLOW(AUDIO_PIN)

  phase := 0
  phase_step := TONE_HZ FRAC SAMPLE_RATE
  repeat
    phase += phase_step               ' Wraps after one full circle
    sample := DAC_MID + QSIN(SINE_PEAK, phase, FULL_CIRCLE)
    repeat until PINREAD(AUDIO_PIN)   ' Last sample has been taken
    WYPIN(AUDIO_PIN, sample)
```

```{=latex}
\needspace{14\baselineskip}
```

### Example 3: DC Motor Speed Control

The DAC pin supplies the control voltage of a motor drive that takes an analog speed input. A pin cannot power a motor by itself.

```spin2
CON
  _clkfreq = 200_000_000
  MOTOR_PIN = 16                          ' Speed input of the drive
  DAC_FULL = $FF00                        ' Largest valid DAC value

VAR
  long current_speed
  long target_speed

PUB main()
  motor_init()
  set_motor_speed(50)                     ' Run up to 50%
  repeat
    motor_ramp_update()                   ' One step every 10 ms
    WAITMS(10)

PUB motor_init()
  ' Initialize motor control DAC
  PINFLOAT(MOTOR_PIN)
  WRPIN(MOTOR_PIN, P_DAC_DITHER_RND | P_DAC_124R_3V | P_OE)
  WXPIN(MOTOR_PIN, 1)                     ' Fast updates
  WYPIN(MOTOR_PIN, 0)                     ' Start stopped
  PINLOW(MOTOR_PIN)

  current_speed := 0
  target_speed := 0

PUB set_motor_speed(percent)
  ' Set target speed (0-100%)
  target_speed := (percent * DAC_FULL) / 100

PUB motor_ramp_update()
  ' Smooth acceleration/deceleration
  if current_speed < target_speed
    current_speed += (target_speed - current_speed) / 10 + 1
  elseif current_speed > target_speed
    current_speed -= (current_speed - target_speed) / 10 + 1

  WYPIN(MOTOR_PIN, current_speed)
```

### Example 4: PASM2 Function Generator

```pasm2
CON
  _clkfreq = 200_000_000
  DAC_PIN = 20

DAT           org

' Initialize 16-bit dithered DAC
              dirl      #DAC_PIN
              wrpin ##(P_DAC_DITHER_PWM | P_DAC_990R_3V | P_OE), #DAC_PIN
              wxpin     ##512, #DAC_PIN    ' 512 clock sample period
              dirh      #DAC_PIN

              jmp       #tri_loop          ' Or #saw_loop for a sawtooth

' Generate sawtooth wave (wraps from $FF00 to 0)
saw_loop
              wypin     value16, #DAC_PIN
              add       value16, step_size
              waitx     delay
              jmp       #saw_loop

' Generate triangle wave
tri_loop
              wypin     value16, #DAC_PIN
              add       value16, direction
              ' top: a 256-step multiple the ramp lands on
              cmp       value16, ##$FF00 wz
        if_z  neg       direction
              cmp       value16, #0 wz
        if_z  neg       direction
              waitx     delay
              jmp       #tri_loop

value16       long      0
step_size     long      256                ' Increment per sample
direction     long      256
delay         long      2000               ' Sample interval
```

## 10.9 Design Considerations

### Output Impedance and Loading

The DAC output impedance determines load driving capability:

| DAC Type | Output Z | Min Load (guideline) | Voltage Drop at 1mA |
|----------|----------|----------|-------------------|
| P_DAC_990R_3V | 990Ω | >10kΩ | 0.99V |
| P_DAC_600R_2V | 600Ω | >6kΩ | 0.60V |
| P_DAC_124R_3V | 124Ω | >1.2kΩ | 0.12V |
| P_DAC_75R_2V | 75Ω | >750Ω | 0.08V |

The "Min Load" column is a **rule-of-thumb guideline** (roughly 10× the output impedance), not a hard specification — keeping the load well above the output impedance holds the voltage drop small. Size the actual load to the voltage-drop budget the application can tolerate.

### External Buffering

For driving low-impedance loads or cables, add an external buffer:

```{=latex}
\DiagDacBuffer
```

### Filtering Dither Noise

For clean analog output, add an RC low-pass filter:

```{=latex}
\DiagDacFilter
```

Cutoff frequency: fc = 1 / (2π × R × C)

### Power Supply Considerations

- DAC output is relative to pin ground
- Ensure clean power supply for best performance
- Consider decoupling near the pin
- Load current affects power dissipation

## 10.10 Quick Reference

### Resistor DAC Constants

| Constant | Resistance | Voltage | Mode Bits |
|----------|------------|---------|-----------|
| P_DAC_990R_3V | 990Ω | 3.3V | M[12:10]=%101 |
| P_DAC_600R_2V | 600Ω | 2.0V | M[12:10]=%101 |
| P_DAC_124R_3V | 124Ω | 3.3V | M[12:10]=%101 |
| P_DAC_75R_2V | 75Ω | 2.0V | M[12:10]=%101 |

### Dithered DAC Modes

| Mode | Constant | Resolution | Sample Period |
|------|----------|------------|---------------|
| PRNG Dither | P_DAC_DITHER_RND (%00010) | 16-bit | Any ≥1 |
| PWM Dither | P_DAC_DITHER_PWM (%00011) | 16-bit | Multiple of 256 |

### Voltage Formulas

```formula
8-bit:  V = (DAC_value / 256) × V_full_scale
16-bit: V = (DAC_value / 65536) × V_full_scale, DAC_value up to $FF00

DAC_value = (V_target / V_full_scale) × resolution
```

```{=latex}
\enlargethispage{3\baselineskip}
```

### Reset State (DIR=0)

Dithered DAC modes (%00010, %00011):

- IN = low
- Y[15:0] = captured (ready for DIR=1)


*This chapter covered DAC analog output. For serial transmission, see Chapter 11.*

# Chapter 11: Serial Transmission {#ch11}

This chapter covers the serial transmission modes: **P_ASYNC_TX** (%11110) for asynchronous UART-style transmission and **P_SYNC_TX** (%11100) for synchronous SPI-style transmission.


## 11.1 Serial Transmission Overview

### Asynchronous vs Synchronous

| Aspect | Asynchronous (UART) | Synchronous (SPI) |
|--------|---------------------|-------------------|
| Clock | Implicit (baud rate) | Explicit (clock line) |
| Framing | Start/stop bits | None |
| Pins | 1 (TX) | 2 (Data + Clock) |
| Timing | Self-synchronizing | Clock-synchronized |
| Use case | Point-to-point | Bus communication |

### P2 Smart Pin Serial Features

- Hardware-generated timing and framing
- 1 to 32 bits per frame
- Fractional baud rate for precise timing
- Double-buffered transmission
- IN rises each time a word moves from the buffer to the shifter, when the next word can be written


## 11.2 P_ASYNC_TX Mode (%11110)

### Function

P_ASYNC_TX transmits asynchronous serial data with automatic start and stop bit generation. The output idles high, transitions low for the start bit, transmits data bits LSB first, then returns high for the stop bit.

### Frame Format

```{=latex}
\DiagUartTxFrame
```

### Configuration

| Register | Field | Purpose |
|----------|-------|---------|
| X[31:16] | Bit period | System clocks per bit (integer part), up to 65,535: at 200 MHz, 3,052 baud and up |
| X[15:10] | Fractional | Base-2 fractional clocks (1/64 increments), honored only when X[31:26]=0 (integer bit period < 1024 clocks) |
| X[4:0] | Bit count | Word size minus 1 (write 7 for 8-bit; supports 1-32 bits) |
| Y[31:0] | Data | Transmit data (LSB first) |

### Baud Rate Calculation

**Basic formula (integer only):**
```formula
X[31:16] = sysclk / baud_rate

Example: 200 MHz, 115200 baud
X[31:16] = 200,000,000 / 115,200 = 1736
```

**With fractional precision:**
```formula
bit_period = (sysclk / baud_rate) × 65536
X[31:10] = bit_period & $FFFFFC00

Example: 200 MHz, 115200 baud
bit_period = (200,000,000 / 115,200) × 65536 = 113,777,778
X[31:10] = 113,777,778 & $FFFFFC00 = $06C8_1C00
```

### Common Baud Rates at 200 MHz

| Baud Rate | X[31:16] (integer) | X (with fractional) | Error |
|-----------|-------------------|---------------------|-------|
| 9600 | 20833 | $5161_5400 | 0.00% |
| 19200 | 10416 | $28B0_A800 | 0.01% |
| 38400 | 5208 | $1458_5400 | 0.01% |
| 57600 | 3472 | $0D90_3800 | 0.01% |
| 115200 | 1736 | $06C8_1C00 | 0.01% |
| 230400 | 868 | $0364_0C00 | 0.01% |
| 460800 | 434 | $01B2_0400 | 0.01% |
| 921600 | 217 | $00D9_0000 | 0.01% |
| 1000000 | 200 | $00C8_0000 | 0.00% |

### Configuration Sequence

IN is not a "ready" level. No word has moved to the shifter before the first write, so IN is still low, and a program that waits for it first waits forever. Write the first word at once. After that there are two choices: wait for IN, when the next word can be written, or read the busy flag, which clears when the stop bit is out. RDPIN and RQPIN return the busy flag in C, and the Spin2 methods put C in bit 31, so the result is negative while the pin is busy.

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  TX_PIN = 20
  BAUD = 115200

PUB main()
  uart_tx_init()
  repeat
    tx_byte("U")
    WAITMS(100)

PUB uart_tx_init() | bit_period
  ' Calculate integer bit period (X[31:16] = clocks per bit)
  bit_period := (_clkfreq / BAUD) << 16

  PINFLOAT(TX_PIN)
  WRPIN(TX_PIN, P_ASYNC_TX | P_OE)
  WXPIN(TX_PIN, bit_period | 7)            ' 8 data bits (X[4:0] = N - 1)
  PINLOW(TX_PIN)

PUB tx_byte(value)
  WYPIN(TX_PIN, value)                     ' Send
  repeat while RDPIN(TX_PIN) < 0           ' Wait until it is all out
```

**PASM2:**
```pasm2
              mov       bit_period, ##(200_000_000 / 115200) << 16
              or        bit_period, #7     ' 8 data bits (X[4:0] = N - 1)

              dirl      #TX_PIN
              wrpin     ##(P_ASYNC_TX | P_OE), #TX_PIN
              wxpin     bit_period, #TX_PIN
              dirh      #TX_PIN

              wypin     data, #TX_PIN         ' Transmit byte
              waitx     #1                    ' Needed before first poll
.busy         rdpin     scratch, #TX_PIN wc   ' C = busy
        if_c  jmp       #.busy
```

### RS-232 Polarity

Standard RS-232 uses inverted logic. Use P_INVERT_OUTPUT to match:

```spin2
mode := P_ASYNC_TX | P_OE | P_INVERT_OUTPUT
```

### Parity Implementation

P2 does not generate parity in hardware. Calculate and include parity as an extra bit, with the pin configured once for 9-bit words:

```spin2
PUB uart_tx_init_9bit()
  PINFLOAT(TX_PIN)
  WRPIN(TX_PIN, P_ASYNC_TX | P_OE)
  WXPIN(TX_PIN, (_clkfreq / BAUD) << 16 | 8)  ' 9 bits (N - 1 = 8)
  PINLOW(TX_PIN)

PUB tx_byte_with_parity(value) | parity
  ' Calculate even parity
  value &= $FF
  parity := value
  parity ^= parity >> 4
  parity ^= parity >> 2
  parity ^= parity >> 1
  parity &= 1

  ' Send 8 data bits + parity
  WYPIN(TX_PIN, value | parity << 8)
  repeat while RDPIN(TX_PIN) < 0           ' Wait until it is all out
```

To change X between words instead, first wait for the busy flag to clear.


## 11.3 P_SYNC_TX Mode (%11100)

### Function

P_SYNC_TX transmits synchronous serial data clocked by an external or companion clock signal. Data shifts out on clock edges, with no start or stop bits. This mode is suitable for SPI master transmission, shift register control, and other synchronous protocols.

### Critical: Clock Routing

By default, the B-input reads from the local pin, which is useless for synchronous transmission where the clock is on a different pin.

**Required:** Add a pin-selection constant to route the clock:

| Constant | Clock Source |
|----------|--------------|
| P_PLUS1_B | Pin + 1 |
| P_MINUS1_B | Pin - 1 |
| P_PLUS2_B | Pin + 2 |
| P_MINUS2_B | Pin - 2 |
| P_PLUS3_B | Pin + 3 |
| P_MINUS3_B | Pin - 3 |

**Wrong:**
```antipattern
mode := P_SYNC_TX | P_OE                    ' NO CLOCK ROUTING!
```

**Correct:**
```spin2
mode := P_SYNC_TX | P_OE | P_PLUS1_B        ' Clock from pin+1
```

### Configuration

| Register | Field | Purpose |
|----------|-------|---------|
| X[5] | Mode | 0 = Continuous, 1 = Start-stop |
| X[4:0] | Bit count | Number of bits minus 1 (0-31 for 1-32 bits) |
| Y[31:0] | Data | Transmit data (LSB first) |

### Transmission Modes

**Continuous Mode (X[5] = 0):**

- Double-buffered for gapless transmission
- Prime shifter with the first word: write it with WYPIN while DIR is low
- Write the second word after DIR rises; it waits in the buffer
- Buffer automatically loads to shifter after transmission
- IN rises as the buffer moves into the shifter; the next word can then be written

**Start-Stop Mode (X[5] = 1):**

- Data can be modified before clock starts
- Suitable for non-continuous transmissions
- More control over timing

### Clock Edge Selection

| Clock Edge | Configuration |
|------------|---------------|
| Positive (rising) | Default (no modifier) |
| Negative (falling) | Add P_INVERT_B (inverts the B/clock input) |

### Configuration Sequence

The clock pin is set up first, so the data pin's clock input is already low when the data pin starts. A stray edge there would shift the first word.

**Spin2 (SPI Master TX, Positive Edge):**
```spin2
CON
  CLK_PIN = 16
  TX_PIN = 17

PUB spi_master_init() | tx_mode, clk_mode
  ' Configure clock using transition mode
  clk_mode := P_TRANSITION | P_OE

  PINFLOAT(CLK_PIN)
  WRPIN(CLK_PIN, clk_mode)
  WXPIN(CLK_PIN, $1000)                     ' clocks between transitions
  PINLOW(CLK_PIN)

  ' Configure data pin
  tx_mode := P_SYNC_TX | P_OE | P_MINUS1_B  ' Clock from CLK_PIN

  PINFLOAT(TX_PIN)
  WRPIN(TX_PIN, tx_mode)
  WXPIN(TX_PIN, %1_00111)                   ' Start-stop, 8 bits
  PINLOW(TX_PIN)

PUB spi_tx_byte(value)
  WYPIN(TX_PIN, value)                      ' Load data
  WYPIN(CLK_PIN, 16)                        ' 16 transitions = 8 clocks
  repeat until PINREAD(CLK_PIN)             ' Wait for the last one
```

**PASM2:**
```pasm2
              ' Setup clock generator
              dirl      #CLK_PIN
              wrpin     ##(P_TRANSITION | P_OE), #CLK_PIN
              wxpin     ##$1000, #CLK_PIN     ' clocks between transitions
              dirh      #CLK_PIN

              ' Setup sync serial TX (positive edge)
              dirl      #TX_PIN
              wrpin     ##(P_SYNC_TX | P_OE | P_MINUS1_B), #TX_PIN
              wxpin     #%1_00111, #TX_PIN    ' Start-stop, 8 bits
              dirh      #TX_PIN

              ' Transmit byte
              wypin     data, #TX_PIN         ' Load data
              wypin     #16, #CLK_PIN         ' Generate 8 clock cycles
              nop                             ' 2 clocks for IN to drop
.wait         testp     #CLK_PIN wc           ' IN rises after the last
        if_nc jmp       #.wait
```

### MSB-First Transmission

P_SYNC_TX transmits LSB first. For MSB-first protocols (like most SPI):

**Spin2:**
```spin2
PUB spi_tx_msb_first(value) | reversed
  ' reverse the data bits for MSB-first
  ' REV 7 reverses the low 8 bits (REV n covers bits 0..n)
  reversed := value REV 7

  WYPIN(TX_PIN, reversed)
  WYPIN(CLK_PIN, 16)
  repeat until PINREAD(CLK_PIN)             ' Wait for the last one
```

**PASM2:**
```pasm2
              shl       data, #32-8     ' left-justify byte into high bits
              rev       data            ' reverse to low 8 bits, MSB-first
              wypin     data, #TX_PIN
              wypin     #16, #CLK_PIN
```

### Continuous Streaming

For continuous data streams without gaps, the first word goes in while DIR is low and the second after DIR rises. The clock pin is already set up, as above:

```spin2
PUB continuous_stream(ptr, count)
  ' Send count bytes (2 or more) with no gap between them
  PINFLOAT(TX_PIN)
  WRPIN(TX_PIN, P_SYNC_TX | P_OE | P_MINUS1_B)
  WXPIN(TX_PIN, %0_00111)                   ' Continuous, 8 bits
  WYPIN(TX_PIN, byte[ptr++])                ' First byte: DIR low
  PINLOW(TX_PIN)
  WYPIN(TX_PIN, byte[ptr++])                ' Second byte: buffered

  WYPIN(CLK_PIN, count * 16)                ' Clocks for every byte

  repeat count - 2
    repeat until PINREAD(TX_PIN)            ' Buffer has moved on
    WYPIN(TX_PIN, byte[ptr++])              ' Load next

  repeat until PINREAD(CLK_PIN)             ' Wait for the last clock
```

Each byte must be written before the one now being sent is complete, or the stream repeats old data.


## 11.4 Clock Generation

### Using P_TRANSITION for SPI Clock

The P_TRANSITION mode generates clock signals for synchronous transmission:

```spin2
CON
  CLK_PIN = 16

PUB clock_setup(period)
  PINFLOAT(CLK_PIN)
  WRPIN(CLK_PIN, P_TRANSITION | P_OE)
  WXPIN(CLK_PIN, period)                    ' Clocks per half-period
  PINLOW(CLK_PIN)

PUB send_clocks(count)
  WYPIN(CLK_PIN, count * 2)                 ' 2 transitions per clock
```

### Clock Polarity (CPOL)

| CPOL | Idle State | Configuration |
|------|------------|---------------|
| 0 | Low | Default |
| 1 | High | Add P_INVERT_OUTPUT on clock pin |

### Clock Phase (CPHA)

| CPHA | Data Sample Edge | Data Change Edge |
|------|------------------|------------------|
| 0 | Leading (first) | Trailing (second) |
| 1 | Trailing (second) | Leading (first) |

In start-stop mode the first bit is on the pin before the first clock edge. Each later bit appears two system clocks after the data pin registers a rising edge on its B input, or a falling edge with `P_INVERT_B`. The B input reads the clock pin itself, so CPOL counts as well as CPHA:

| SPI Mode | CPOL, CPHA | Device Samples On | Add to the Data Pin | Data Held After That Edge |
|----------|------------|-------------------|---------------------|---------------------------|
| 0 | 0, 0 | Rising | `P_INVERT_B` | At least half a clock period |
| 0 | 0, 0 | Rising | Nothing | About two system clocks |
| 1 | 0, 1 | Falling | `P_INVERT_B` | About two system clocks |
| 2 | 1, 0 | Falling | Nothing | At least half a clock period |
| 3 | 1, 1 | Rising | Nothing | About two system clocks |

Mode 0 has two settings. The plain one works with a device whose hold time is shorter than about two system clocks; `P_INVERT_B` gives a longer hold for one that needs it.


## 11.5 Worked Examples

### Example 1: UART Debug Console

```spin2
CON
  _clkfreq = 200_000_000
  TX_PIN = 62                              ' The programming port's TX
  BAUD = 115200

PUB main() | count
  start()
  repeat count from 0 to 9
    str(string("Count "))
    dec(count)
    newline()
    WAITMS(500)

PUB start() | bit_period
  bit_period := (_clkfreq / BAUD) << 16

  PINFLOAT(TX_PIN)
  WRPIN(TX_PIN, P_ASYNC_TX | P_OE)
  WXPIN(TX_PIN, bit_period | 7)            ' 8 data bits (X[4:0] = N - 1)
  PINLOW(TX_PIN)

PUB tx(char)
  WYPIN(TX_PIN, char)
  repeat while RDPIN(TX_PIN) < 0           ' Wait until it is all out

PUB str(text_ptr) | char
  repeat while char := byte[text_ptr++]
    tx(char)

PUB dec(value) | digits[12], count
  count := 0
  if value < 0
    tx("-")
    value := -value
  repeat
    digits[count++] := value +// 10 + "0"  ' Unsigned: right even for
    value +/= 10                           ' the most negative value
  until value == 0
  repeat count
    tx(digits[--count])

PUB hex(value, digits)
  repeat digits
    digits--
    tx(lookupz((value >> (digits * 4)) & $F : "0".."9", "A".."F"))

PUB newline()
  tx(13)
  tx(10)
```

### Example 2: SPI Master (Mode 0)

```{.spin2 caption="ch11-spi-master.spin2"}
CON
  _clkfreq = 200_000_000
  CS_PIN = 15                         ' Device select, active low
  CLK_PIN = 16
  MOSI_PIN = 17                       ' CLK_PIN + 1: see P_MINUS1_B
  HALF_CLOCK = 50                     ' 2 MHz SPI clock at 200 MHz

  SYNC_8_BITS = %1_00111              ' Start-stop, 8 bits (N - 1)
  EDGES_8_BITS = 16                   ' Two transitions per bit
  TOP_BIT = 7                         ' REV 7 reverses bits 7..0

  TEST_REG = $0A                      ' Register to write; set both
  TEST_VALUE = $55                    ' values for the device in use
  WRITE_MS = 100

PUB main()
  spi_init()
  repeat
    spi_write_register(TEST_REG, TEST_VALUE)
    WAITMS(WRITE_MS)

PUB spi_init()
' Set up the three pins: device deselected, clock low.
  PINHIGH(CS_PIN)

  ' Clock first, so the data pin's clock input is already low
  PINFLOAT(CLK_PIN)
  WRPIN(CLK_PIN, P_TRANSITION | P_OE)
  WXPIN(CLK_PIN, HALF_CLOCK)
  PINLOW(CLK_PIN)

  PINFLOAT(MOSI_PIN)
  WRPIN(MOSI_PIN, P_SYNC_TX | P_OE | P_MINUS1_B)
  WXPIN(MOSI_PIN, SYNC_8_BITS)
  PINLOW(MOSI_PIN)

PUB spi_write_register(address, value)
' Send a register address and its new value in one selection.
  PINLOW(CS_PIN)
  spi_send_byte(address)
  spi_send_byte(value)
  PINHIGH(CS_PIN)

PRI spi_send_byte(value)
' Send the low 8 bits of value, most significant bit first.
  WYPIN(MOSI_PIN, value REV TOP_BIT)
  WYPIN(CLK_PIN, EDGES_8_BITS)
  repeat until PINREAD(CLK_PIN)       ' The clock pin's IN rises after
                                      ' its last transition
```

### Example 3: Multi-Byte UART Transmission

```spin2
CON
  _clkfreq = 200_000_000
  TX_PIN = 20
  BAUD = 1_000_000                         ' 1 Mbps

PUB main() | text_ptr
  fast_uart_init()
  text_ptr := string("Fast UART", 13, 10)
  repeat
    tx_buffer(text_ptr, strsize(text_ptr))
    WAITMS(500)

PUB fast_uart_init() | bit_period
  bit_period := (_clkfreq / BAUD) << 16

  PINFLOAT(TX_PIN)
  WRPIN(TX_PIN, P_ASYNC_TX | P_OE)
  WXPIN(TX_PIN, bit_period | 7)            ' 8 data bits (X[4:0] = N - 1)
  PINLOW(TX_PIN)

PUB tx_buffer(ptr, count)
  ' Transmit count bytes as fast as possible
  if count > 0
    WYPIN(TX_PIN, byte[ptr++])             ' First byte: no wait
    repeat count - 1
      repeat until PINREAD(TX_PIN)         ' Buffer is free again
      WYPIN(TX_PIN, byte[ptr++])
    repeat while RDPIN(TX_PIN) < 0         ' Wait for the last stop bit
```

### Example 4: PASM2 High-Speed Serial

This is a PASM-only file, where `##@message` is the hub address of the string. In a Spin2 object, hub addresses in a DAT block are relative to the object: take `@message` in Spin2 and pass it in through PTRA.

```pasm2
CON
  _clkfreq = 200_000_000
  TX_PIN   = 20

DAT           org

' Initialize async TX
              mov       x_val, ##(200_000_000 / 115200) << 16
              or        x_val, #7            ' 8 data bits (X[4:0] = N - 1)

              dirl      #TX_PIN
              wrpin     ##(P_ASYNC_TX | P_OE), #TX_PIN
              wxpin     x_val, #TX_PIN
              dirh      #TX_PIN

' Transmit message
              mov       ptra, ##@message
tx_loop
              rdbyte    data, ptra++
              cmp       data, #0 wz
        if_z  jmp       #done

              wypin     data, #TX_PIN
              waitx     #1                   ' Needed before first poll
.busy         rdpin     scratch, #TX_PIN wc  ' C = busy
        if_c  jmp       #.busy
              jmp       #tx_loop

done          jmp       #$

x_val         long      0
data          long      0
scratch       long      0
message       byte      "Hello, PASM2!", 13, 10, 0
              alignl
```


## 11.6 Baud Rate Error Analysis

### Error Calculation

```formula
actual_baud = sysclk / round(sysclk / target_baud)
error = abs(actual_baud - target_baud) / target_baud × 100%
```

### Maximum Allowable Error

UART receivers typically tolerate ±2-3% baud rate error. At 10 bits per frame (start + 8 data + stop), cumulative error must not exceed half a bit period.

### Fractional Timing Benefits

The X[15:10] fractional field is honored by the hardware only when X[31:26]=0 — that is, when the integer bit period is below 1024 clocks. At 200 MHz that condition is met only above ~195 kHz baud (230400 and up); for 9600-115200 baud the fractional bits are ignored and the integer-only error applies.

| Method | Precision | Error at 115200 baud (200 MHz) |
|--------|-----------|---------------------|
| Integer only | 1 clock | ~0.01% |
| With X[15:10] | 1/64 clock | ignored at this baud (period = 1736 clocks > 1024) |


## 11.7 Quick Reference

### P_ASYNC_TX Configuration

| Parameter | Register | Notes |
|-----------|----------|-------|
| Bit period | X[31:16] | sysclk / baud, 65,535 at most |
| Fractional | X[15:10] | 1/64 clock precision (honored only when X[31:26]=0, i.e. bit period < 1024 clocks) |
| Data bits | X[4:0] | Word size minus 1 (write 7 for 8-bit; supports 1-32 bits) |
| Data | Y | LSB first |
| Buffer flag | IN | Rises when a word moves to the shifter; not before the first word |
| Busy flag | C from RDPIN/RQPIN | Clears when the stop bit is out |

### P_SYNC_TX Configuration

| Parameter | Register | Notes |
|-----------|----------|-------|
| Mode | X[5] | 0=continuous, 1=start-stop |
| Bit count | X[4:0] | N-1 for N bits |
| Data | Y | LSB first |
| Buffer flag | IN | Rises when the buffer moves into the shifter |
| Clock source | Mode | Must add P_PLUS1_B etc. |

### Mode Constants

| Constant | Value | Purpose |
|----------|-------|---------|
| P_ASYNC_TX | %11110 | Async serial transmit |
| P_SYNC_TX | %11100 | Sync serial transmit |
| P_OE | - | Enable output |
| P_INVERT_OUTPUT | - | Invert signal (RS-232) |
| P_PLUS1_B | - | Clock from pin+1 |
| P_MINUS1_B | - | Clock from pin-1 |

### Baud Rate Formula

```formula
X = (sysclk / baud) << 16 | (data_bits - 1)

With fractional:
X = ((sysclk * 65536 / baud) & $FFFFFC00) | (data_bits - 1)
```

The product `sysclk * 65536` needs 64 bits. In Spin2, `MULDIV64(_clkfreq, $1_0000, BAUD) & $FFFF_FC00 | 7` gives X for 8-bit words.

### Reset State (DIR=0)

- P_ASYNC_TX: Output high (idle state)
- P_SYNC_TX: Output low, data can be primed


*This chapter covered serial transmission modes. For serial reception modes, see Chapter 17. For other input modes, see Part III.*


# Part III: Input Modes

# Chapter 12: Digital Input {#ch12}

This chapter covers reading digital signals, from basic direct I/O through enhanced input conditioning. Topics include INA/INB registers, TESTP instruction, Schmitt trigger inputs, level comparison, and pull-ups and pull-downs.


## 12.1 Input Architecture

### P2 Input Path

Every P2 I/O pin includes a complete input path with multiple conditioning options:

```{=latex}
\DiagInputPath
```

### Input Timing

| Path | Latency | Data Freshness |
|------|---------|----------------|
| INA/INB register | 3 clocks | Older |
| TESTP/TESTPN | 2 clocks | Fresher |

### Default Input Mode

With no configuration (WRPIN = 0 or P_NORMAL), pins operate as standard CMOS inputs. The datasheet states the input logic threshold not as a voltage but as a fraction of the I/O supply `Vxxyy`: minimum `Vxxyy * 0.3`, typical `Vxxyy * 0.5`, maximum `Vxxyy * 0.7`. Two consequences follow, and both matter when a design leaves the nominal case:

- **The threshold is a band, not a point.** At a 3.3 V supply it spans 0.99 V to 2.31 V, with 1.65 V as the typical value. A signal that lands inside that band is not guaranteed to read either way.
- **The threshold moves with the supply.** `Vxxyy` is itself specified 3.15 V to 3.45 V, and pin groups running on different supplies do not share a threshold.

Quote 1.65 V as the typical value at 3.3 V, never as the switching point.


## 12.2 Reading Input State

### Spin2 Methods

**PINREAD(pin)** - Read single pin state:
```spin2
value := PINREAD(pin)                      ' Returns 0 or 1
```

**PINR(pin)** - Alias for PINREAD:
```spin2
value := PINR(pin)
```

**Reading via INA/INB:**
```spin2
value := INA                               ' All 32 bits of P0-P31
value := INB                               ' All 32 bits of P32-P63
bit := (INA >> pin) & 1                    ' One bit, P0-P31 only
```

### PASM2 Instructions

**TESTP** - Read pin to C or Z flag:
```pasm2
              testp     #pin wc             ' Pin state → C flag
              testp     #pin wz             ' Pin state → Z flag
        if_c  jmp       #pin_high           ' Branch if high (C = IN[pin])
        if_nz jmp       #pin_low            ' Branch if Z=0 → pin low
```

**TESTPN** - Read inverted pin state:
```pasm2
              testpn    #pin wc             ' Inverted state → C
        if_c  jmp       #pin_low            ' C=1 means pin was low
```

**TESTP Flag Operations:**
```pasm2
              testp     #pin andc           ' C = C AND pin_state
              testp     #pin orc            ' C = C OR pin_state
              testp     #pin xorc           ' C = C XOR pin_state
              testp     #pin andz           ' Z = Z AND pin_state
              testp     #pin orz            ' Z = Z OR pin_state
              testp     #pin xorz           ' Z = Z XOR pin_state
```

**Reading INA/INB directly:**
```pasm2
              mov       value, ina          ' Read P0-P31
              mov       value, inb          ' Read P32-P63
              test      ina, mask wz        ' Test specific bits
```

### TESTP vs INA Timing

TESTP reaches the pin a clock sooner than the INA/INB register path (the latencies are tabulated in §12.1; see also Ch1, Input Timing). For time-critical input sampling, prefer TESTP.

```{=latex}
\DiagTestpVsIna
```


## 12.3 Input Conditioning Options

### P_LOGIC_A, P_LOGIC_A_FB, and P_LOGIC_B_FB

All three present the pin as a standard CMOS logic input, at the supply-referenced threshold of §12.1. They are not interchangeable spellings of one mode — they differ in **two ways**:

- **Which pin reaches IN.** The pin circuit connects to two pins: **A** is this pin, and **B** is its odd/even partner (P10 and P11 are partners; see §2.3). `P_LOGIC_A` sends **A** to IN; `P_LOGIC_B_FB` sends **B** instead. The input selectors of §2.4 do not choose this B.
- **What drives the pin's output.** Either the cog's **OUT** bit (the normal path) or the logic level being read, **fed back** to the output. The `_FB` suffix selects that feedback path.

| Constant | Input → IN | Output driven by |
|----------|:----------:|:----------------:|
| `P_LOGIC_A` (default) | A | OUT |
| `P_LOGIC_A_FB` | A | feedback |
| `P_LOGIC_B_FB` | B | feedback |

```spin2
WRPIN(pin, P_LOGIC_A)         ' A → IN; pin output = cog OUT bit (default)
WRPIN(pin, P_LOGIC_A_FB)      ' A → IN; output = level of A (feedback)
WRPIN(pin, P_LOGIC_B_FB)      ' B → IN; feedback out (pin AND path differ)
```

`P_LOGIC_B_FB` therefore differs from the `P_LOGIC_A` default in *both* ways — it is not "the same input, routed differently."

### P_SCHMITT_A

Schmitt trigger input — its hysteresis (separate rising and falling thresholds) adds noise immunity and produces clean edges on slow or noisy signals. For how a Schmitt trigger works, see Ch2 §2.3.

```spin2
WRPIN(pin, P_SCHMITT_A)
```

**Use when:**

- Input signal has slow edges
- Signal travels through noisy environment
- Preventing oscillation on threshold crossing

### TTL Threshold (via P_LEVEL_A)

There is no dedicated TTL-threshold constant. To detect a ~1.4V TTL crossing, use the programmable level comparator with a level value of 108, which is 1.4V expressed as a fraction of the nominal 3.3 V I/O supply (1.4 ÷ 3.3 × 256 ≈ 108). Recompute the level if `Vxxyy` is not 3.3 V — the level sets a fraction of the supply, not a voltage:

```spin2
WRPIN(pin, P_LEVEL_A | (108 << 8))         ' ~1.4V at Vxxyy = 3.3V
PINFLOAT(pin)
```

**Use when:**

- Interfacing with TTL logic
- Legacy 5V logic with reduced swing
- Signals that don't reach full CMOS levels

**No threshold setting makes a pin 5 V tolerant.** The absolute maximum on an I/O pin is `Vxxyy + 0.3 V`. A signal that goes higher needs a level shifter, or a series resistor that keeps the current through the pin's protection diode within ±10 mA.

### P_LEVEL_A

Programmable level comparator input:

```spin2
' Compare against 8-bit level value
' Level in M[7:0] (shifted into WRPIN value)
level := 128                               ' Mid-scale (Vxxyy / 2)
WRPIN(pin, P_LEVEL_A | (level << 8))
```

**Level calculation:** the eight bits are a DAC level, so the threshold is a fraction of the I/O supply, not a fixed voltage:

```formula
threshold_voltage = (level / 256) × Vxxyy
```

The voltages below assume the nominal `Vxxyy` of 3.3 V. On a board running the I/O supply at either end of its 3.15–3.45 V range, every row shifts with it — the *fraction* is what the level fixes.

| Level | Voltage (at Vxxyy = 3.3 V) |
|-------|---------|
| 0 | 0.0V |
| 64 | 0.83V |
| 128 | 1.65V |
| 192 | 2.48V |
| 255 | 3.29V |

**Use when:**

- Custom threshold required
- Detecting specific voltage levels
- Analog signal digitization


## 12.4 Pull-Ups and Pull-Downs

Pull-ups and pull-downs and when to use them are covered in Ch2 §2.2; this section gives the smart-pin constants and how to apply them to inputs.

### Available Options

| Constant | Resistance | Current at 3.3V |
|----------|------------|-----------------|
| P_HIGH_15K | 15kΩ | 220 µA |
| P_HIGH_150K | 150kΩ | 22 µA |
| P_LOW_15K | 15kΩ | 220 µA |
| P_LOW_150K | 150kΩ | 22 µA |

### Configuration

**Pull-up (for active-low buttons):**
```spin2
' 15kΩ weak drive-high acts as a pull-up
WRPIN(pin, P_HIGH_15K)
PINHIGH(pin)                               ' DIR=1, OUT=1 → 15kΩ drive high
```

**Pull-down (for active-high buttons):**
```spin2
' 15kΩ weak drive-low acts as a pull-down
WRPIN(pin, P_LOW_15K)
PINLOW(pin)                                ' DIR=1, OUT=0 → 15kΩ drive low
```

**Combined with input conditioning:**
```spin2
' Schmitt trigger input with 15kΩ drive-high pull-up
WRPIN(pin, P_SCHMITT_A | P_HIGH_15K)
PINHIGH(pin)                               ' DIR=1, OUT=1 → 15kΩ drive high
```

**Give the pull time to act.** A weak drive takes a moment to move the pin and its wiring, so wait about 1 ms after turning it on before the first read. A pin read too early can show a button press that never happened.

### Choosing Resistance

| Resistance | Advantages | Disadvantages |
|------------|------------|---------------|
| 15kΩ | Stronger pull, faster rise | Higher current draw |
| 150kΩ | Lower power | Slower rise, more noise susceptible |

**15kΩ recommended for:**

- Mechanical switches and buttons
- Long wire runs
- Noisy environments

**150kΩ suitable for:**

- Battery-powered systems
- Short PCB traces
- Low-speed signals


## 12.5 Floating Input Behavior

### Why Inputs Float

When an input pin has no connection and nothing pulling it:

- Input buffer amplifies internal noise
- State oscillates unpredictably
- High-speed transitions increase power consumption
- Can cause false triggering

### Detecting Floating Inputs

A floating input follows even a weak drive. Drive the pin weakly high, then weakly low: if it follows both, nothing stronger than the 150 kΩ drive is connected to it:

```spin2
PUB detect_float(pin) : is_floating | high_read, low_read
  WRPIN(pin, P_HIGH_150K | P_LOW_150K)
  PINHIGH(pin)                             ' Weak drive high
  WAITMS(1)
  high_read := PINREAD(pin)
  PINLOW(pin)                              ' Weak drive low
  WAITMS(1)
  low_read := PINREAD(pin)

  PINFLOAT(pin)                            ' Back to a plain input
  WRPIN(pin, 0)
  is_floating := high_read == 1 AND low_read == 0
```

### Preventing Float

**Always configure unused pins:**
```spin2
' Option 1: Drive low
PINLOW(unused_pin)

' Option 2: Weak drive-low (holds pin low)
WRPIN(unused_pin, P_LOW_150K)
PINLOW(unused_pin)                         ' DIR=1, OUT=0 → 150kΩ drive low

' Option 3: Weak drive-high (holds pin high)
WRPIN(unused_pin, P_HIGH_150K)
PINHIGH(unused_pin)                        ' DIR=1, OUT=1 → 150kΩ drive high
```


```{=latex}
\needspace{14\baselineskip}
```

## 12.6 Multi-Pin Input Patterns

### Reading Pin Groups

**Spin2:**
```spin2
' Read 8 pins starting at base_pin
pins_value := PINREAD(base_pin ADDPINS 7)

' Read specific pin range (all within P0-P31)
value := INA.[base_pin + 7..base_pin]
```

**PASM2:**
```pasm2
              ' Read bits from INA (all within P0-P31)
              mov       value, ina
              shr       value, #base_pin
              and       value, #$FF         ' Mask to 8 bits
```

### Atomic Multi-Pin Read

Each of INA and INB is an atomic snapshot of its 32 pins. The two are read one after the other, so P0-P31 and P32-P63 are not sampled at the same instant:

```spin2
snapshot_a := INA                          ' P0-P31, one instant
snapshot_b := INB                          ' P32-P63, a little later

' Extract fields
lower_byte := snapshot_a & $FF
upper_nibble := (snapshot_a >> 28) & $F
```

### Pin Field Extraction

**Spin2 pin field syntax:**
```spin2
' pins 8-11 (4 bits)
value := PINREAD(8 ADDPINS 3)

' Or using INA range
value := INA.[11..8]
```


## 12.7 Software Debouncing

### Why Debounce?

Mechanical switches and buttons bounce for 1-50ms after contact, causing multiple false transitions.

### Simple Delay Debounce

```spin2
PUB read_button_debounced(pin) : state | previous
  ' Read until two readings 20 ms apart agree
  state := PINREAD(pin)
  repeat
    previous := state
    WAITMS(20)
    state := PINREAD(pin)
  until state == previous
```

### Integration Debounce

Each button has a counter that rises while its pin reads low and falls while it reads high. Run `update_buttons()` at a steady rate, every few milliseconds:

```spin2
CON
  BUTTONS = 4

VAR
  long button_acc[BUTTONS]                 ' Accumulator per button

DAT
  button_pins   byte  20, 21, 22, 23       ' Active-low, with pull-ups

PUB update_buttons() | i
  repeat i from 0 to BUTTONS - 1
    if PINREAD(button_pins[i]) == 0        ' Low = pressed
      button_acc[i] := (button_acc[i] + 1) <# 10  ' Saturate at 10
    else
      button_acc[i] := (button_acc[i] - 1) #> 0   ' Floor at 0

PUB is_button_pressed(idx) : pressed
  pressed := (button_acc[idx] >= 8)        ' Threshold
```

### State Machine Debounce

```spin2
CON
  DEBOUNCE_MS = 50
  BUTTON_BASE = 20                         ' First of the button pins
  BUTTONS = 4

VAR
  long steady[BUTTONS]                     ' Accepted level
  long latest[BUTTONS]                     ' Level last seen
  long since_ms[BUTTONS]                   ' When that level began

PUB debounce_init()
  LONGFILL(@steady, 1, BUTTONS)            ' Released = high
  LONGFILL(@latest, 1, BUTTONS)

PUB debounced_read(index) : state | sample
  ' Call often. A level is accepted once it has held for DEBOUNCE_MS
  sample := PINREAD(BUTTON_BASE + index)
  if sample <> latest[index]
    latest[index] := sample
    since_ms[index] := GETMS()
  elseif GETMS() - since_ms[index] >= DEBOUNCE_MS
    steady[index] := sample
  state := steady[index]
```


## 12.8 Active-Low Signals

### Understanding Active-Low

Many buttons and sensors use active-low signaling:

- Idle/released: Logic high (VDD through pull-up)
- Active/pressed: Logic low (grounded)

### Configuration

```spin2
CON
  BUTTON_PIN = 20

PUB button_init()
  WRPIN(BUTTON_PIN, P_HIGH_15K)            ' 15kΩ drive-high pull-up
  PINHIGH(BUTTON_PIN)                      ' DIR=1, OUT=1 → pull-up active

PUB is_pressed() : pressed
  pressed := NOT PINREAD(BUTTON_PIN)       ' Invert for natural sense
```

### Using TESTPN

PASM2 TESTPN provides inverted read:

```pasm2
              testpn    #BUTTON_PIN wc      ' C=1 when pin is LOW
        if_c  jmp       #button_pressed
```


## 12.9 Worked Examples

### Example 1: Button with LED

The Schmitt trigger gives clean edges, but it does not remove contact bounce: the contacts really open and close. The program waits out the bounce in software.

```{.spin2 caption="ch12-button-schmitt-led.spin2"}
CON
  _clkfreq = 200_000_000
  LED_PIN = 56                        ' P2 Edge LED; use 38 on the 32MB Edge
  BUTTON_PIN = 10                     ' Button from this pin to ground
  RELEASED = 1                        ' The pull-up holds the pin high
  SETTLE_MS = 1                       ' Time for the pull-up to act
  BOUNCE_MS = 20                      ' Readings this far apart must
                                      ' agree

PUB main() | level
  PINLOW(LED_PIN)                     ' LED off

  ' DIR=1 and OUT=1 make the 15 kohm drive a pull-up
  WRPIN(BUTTON_PIN, P_SCHMITT_A | P_HIGH_15K)
  PINHIGH(BUTTON_PIN)
  WAITMS(SETTLE_MS)

  repeat
    level := read_steady_level()
    PINWRITE(LED_PIN, level ^ RELEASED)  ' Pressed (low) lights the LED

PRI read_steady_level() : level | previous
' Read the button until two readings BOUNCE_MS apart agree.
  level := PINREAD(BUTTON_PIN)
  repeat
    previous := level
    WAITMS(BOUNCE_MS)
    level := PINREAD(BUTTON_PIN)
  until level == previous
```

### Example 2: Multiple Button Input

```spin2
CON
  _clkfreq = 200_000_000
  BUTTON_BASE = 20                         ' Buttons on pins 20-23

PUB main() | buttons, last_buttons, i
  ' Configure 4 buttons with pull-ups
  repeat i from 0 to 3
    WRPIN(BUTTON_BASE + i, P_SCHMITT_A | P_HIGH_15K)
    PINHIGH(BUTTON_BASE + i)      ' DIR=1, OUT=1 → 15kΩ drive-high pull-up
  WAITMS(1)                                ' Let the pull-ups act

  last_buttons := 0

  repeat
    buttons := PINREAD(BUTTON_BASE ADDPINS 3)
    buttons := buttons ^ $F                ' Invert for active-low

    if buttons <> last_buttons
      process_buttons(buttons, last_buttons)
      last_buttons := buttons

    WAITMS(10)                             ' Debounce delay

PUB process_buttons(current, previous) | i, pressed, released
  repeat i from 0 to 3
    pressed := (current.[i]) AND NOT (previous.[i])
    released := NOT (current.[i]) AND (previous.[i])

    if pressed
      DEBUG("Button ", UDEC_(i), " pressed")
    if released
      DEBUG("Button ", UDEC_(i), " released")
```

### Example 3: PASM2 Pin Polling

```pasm2
CON
  _clkfreq = 200_000_000
  CLKS_PER_MS = _clkfreq / 1_000

DAT           org

' Configure input pin
              mov       pin, BUTTON_PIN     ' Load pin 20 (DAT long value)
              wrpin     ##P_SCHMITT_A | P_HIGH_15K, pin
              drvh      pin                 ' DIR=1, OUT=1 → 15kΩ pull-up
              waitx     ##CLKS_PER_MS       ' Let the pull-up act

' Wait for button press
wait_press
              testpn    pin wc              ' C=1 if pin low (pressed)
        if_nc jmp       #wait_press
              waitx     ##CLKS_PER_MS * 20  ' Wait out the bounce

' Wait for release
wait_release
              testp     pin wc              ' C=1 if pin high (released)
        if_nc jmp       #wait_release
              waitx     ##CLKS_PER_MS * 20  ' Wait out the bounce

              jmp       #wait_press         ' Wait for next press

BUTTON_PIN    long      20
pin           res       1
```

### Example 4: Voltage Level Detection

```spin2
CON
  _clkfreq = 200_000_000
  ANALOG_PIN = 10

PUB main()
  repeat
    DEBUG("Range: ", UDEC_(detect_voltage_ranges()))
    WAITMS(500)

PUB detect_voltage_ranges() : range | threshold
  ' Configure level comparator
  ' Test against multiple thresholds
  ' Levels below assume Vxxyy = 3.3V; scale them to your I/O supply

  ' Test for >2.5V
  threshold := (250 * 256) / 330           ' 193
  PINFLOAT(ANALOG_PIN)
  WRPIN(ANALOG_PIN, P_LEVEL_A | (threshold << 8))
  WAITUS(10)
  if PINREAD(ANALOG_PIN)
    return 3                               ' Above 2.5V

  ' Test for >1.65V
  threshold := 128                         ' Mid-scale
  WRPIN(ANALOG_PIN, P_LEVEL_A | (threshold << 8))
  WAITUS(10)
  if PINREAD(ANALOG_PIN)
    return 2                               ' 1.65V to 2.5V

  ' Test for >0.83V
  threshold := 64
  WRPIN(ANALOG_PIN, P_LEVEL_A | (threshold << 8))
  WAITUS(10)
  if PINREAD(ANALOG_PIN)
    return 1                               ' 0.83V to 1.65V

  return 0                                 ' Below 0.83V
```


## 12.10 Input Timing Analysis

### Propagation Delay

From external signal to INA/INB register:

- Input buffer: small (analog settling ahead of the synchronizer)
- Synchronizer: ~1-2 clock cycles
- Register: 1 clock cycle
- Total: 3 clock cycles typical

At 200 MHz (5ns clock):

- 3 clocks = 15ns minimum
- Add external filter/conditioning time

### Sampling Considerations

For high-speed sampling:

- Use TESTP for 2-clock path (10ns at 200 MHz) — the fastest input path; the input synchronizer latency is inherent and cannot be bypassed
- Account for metastability in async signals

### Maximum Input Frequency

The limit is how often the program samples. A level shorter than the time between two samples can be missed. For signals faster than a polling loop, use a smart pin timing or counting mode (Chapters 13 and 14): the smart pin watches its input continuously.


## 12.11 Quick Reference

### Input Reading

| Method | Spin2 | PASM2 | Latency |
|--------|-------|-------|---------|
| Single pin | PINREAD(pin) | TESTP #pin wc | 2 clocks |
| Multi-pin | PINREAD(base ADDPINS n) | mov val,ina | 3 clocks |
| Register | INA, INB | ina, inb | 3 clocks |

### Input Conditioning

| Constant | Function |
|----------|----------|
| P_NORMAL | Default CMOS input |
| P_LOGIC_A | Logic input, output driven by OUT |
| P_SCHMITT_A | Schmitt trigger (adds input hysteresis) |
| P_LEVEL_A | Programmable level comparator (use level=108 for ~1.4V TTL threshold) |

### Pull-Ups and Pull-Downs

| Constant | Value | Use |
|----------|-------|-----|
| P_HIGH_15K | 15kΩ pull-up | Buttons, noisy signals |
| P_HIGH_150K | 150kΩ pull-up | Low power, short traces |
| P_LOW_15K | 15kΩ pull-down | Active-high inputs |
| P_LOW_150K | 150kΩ pull-down | Low power |

### Timing Summary

For input/output path latencies (INA/INB vs TESTP), see §12.1 and Ch1, Input Timing.


*This chapter covered basic digital input. For signal measurement modes (timing, counting), see Chapter 13. For serial reception, see Chapter 17.*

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

# Chapter 14: Counting Modes {#ch14}

This chapter covers smart pin counting modes: **P_REG_UP** (%01100) for gated edge counting, **P_REG_UP_DOWN** (%01101) for accumulator up/down, **P_COUNT_RISES** (%01110) for edge counting with direction, **P_COUNT_HIGHS** (%01111) for high-time counting, and **P_QUADRATURE** (%01011) for quadrature encoder decoding.


## 14.1 Counting Mode Overview

### Available Counting Modes

| Mode | Constant | Function |
|------|----------|----------|
| %01011 | P_QUADRATURE | Quadrature encoder decoding |
| %01100 | P_REG_UP | Count A edges when B high (gated) |
| %01101 | P_REG_UP_DOWN | Accumulate A edges, B controls direction |
| %01110 | P_COUNT_RISES | Count edges with optional up/down |
| %01111 | P_COUNT_HIGHS | Count clocks while input high |

### Common Features

All counting modes share these characteristics:

- 32-bit counter range
- Continuous or periodic measurement
- X register controls measurement period
- Z register holds count value
- IN flag indicates period completion

### Continuous vs Periodic Mode

**Continuous (X=0):**

- Counter runs indefinitely
- Read current value anytime with RDPIN/RQPIN
- No IN flag generation
- Suitable for position tracking

**Periodic (X>0):**

- Counts for X clock cycles
- Result placed in Z at period end
- IN flag raised at each period
- A new count starts at once; an event on the boundary is counted in the new period
- Suitable for rate/velocity measurement

### Reading the Count in Spin2

The Spin2 RDPIN() and RQPIN() methods return the C flag in bit 31, not bit 31 of the count. What that means depends on the mode:

- **P_QUADRATURE, P_REG_UP_DOWN, and P_COUNT_RISES with Y[0]=1:** C is the sign bit of the count, so the result is the whole signed count. Do not mask it.
- **P_REG_UP, P_COUNT_HIGHS, and P_COUNT_RISES with Y[0]=0:** a periodic count shorter than $8000_0000 clocks never reaches bit 31, so mask the result with `& $7FFF_FFFF`. A continuous total, or the signed result of P_COUNT_HIGHS with Y[0]=1, needs all 32 bits. Read it with inline PASM2:

```spin2
PUB read_all_32_bits(pin) : count
  org
              rdpin     count, pin
  end
```


## 14.2 P_QUADRATURE Mode (%01011)

### Function

P_QUADRATURE decodes standard quadrature encoder signals (A/B phase with 90° offset). The counter increments or decrements based on rotation direction, providing position tracking with 4× resolution.

### Quadrature Signal Pattern

```{=latex}
\DiagQuadrature
```

### Configuration

| Register | Purpose |
|----------|---------|
| X | Period (0=continuous, >0=periodic) |
| Y | Not used |
| Z | Quadrature step count (signed 32-bit) |

### Position Tracking (Continuous Mode)

**Spin2:**
```spin2
CON
  _clkfreq = 200_000_000
  ENC_A = 20                               ' Encoder A signal
  ENC_B = 21                             ' Encoder B signal (must be A+1)

PUB encoder_init()
  ' Configure quadrature decoder (uses A and B inputs)
  PINFLOAT(ENC_A)
  WRPIN(ENC_A, P_QUADRATURE | P_PLUS1_B)   ' B from adjacent pin
  WXPIN(ENC_A, 0)                          ' Continuous mode
  PINLOW(ENC_A)

PUB read_position() : position
  position := RDPIN(ENC_A)                 ' Signed 32-bit position

PUB zero_position()
  PINFLOAT(ENC_A)                          ' Pulse DIR low
  PINLOW(ENC_A)                            ' Re-enable
```

**PASM2:**
```pasm2
              dirl      #ENC_A
              wrpin     ##P_QUADRATURE | P_PLUS1_B, #ENC_A
              wxpin     #0, #ENC_A          ' Continuous
              dirh      #ENC_A

.read         rdpin     position, #ENC_A    ' Get position
```

> **One A/B cycle is four counts.** Each full cycle of the A and B signals has four transitions (two on A, two on B), and this mode counts all of them. Reading Z directly (as `read_position()` does) gives the full 4×-resolution count, which is what fine positioning requires. How many counts make one *detent* is a property of the encoder: take it from the encoder's data sheet. For an encoder with one cycle per detent, divide by four while preserving the sign with an arithmetic shift right by 2 — `RDPIN(ENC_A) SAR 2` in Spin2, or `sar position, #2` in PASM2 — not a plain unsigned shift, which would corrupt negative (reverse) counts.

### Velocity Measurement (Periodic Mode)

```spin2
CON
  _clkfreq = 200_000_000
  ENC_A = 20
  PERIOD_MS = 100                          ' 100ms measurement

PUB encoder_velocity_init() | period_clocks
  period_clocks := (_clkfreq / 1000) * PERIOD_MS

  PINFLOAT(ENC_A)
  WRPIN(ENC_A, P_QUADRATURE | P_PLUS1_B)
  WXPIN(ENC_A, period_clocks)              ' Periodic mode
  PINLOW(ENC_A)

PUB read_velocity() : steps_per_period
  repeat until PINREAD(ENC_A)              ' Wait for period
  steps_per_period := RDPIN(ENC_A)         ' Signed value
```

### Dual Encoder Setup

Use two smart pins for position and velocity simultaneously:

```spin2
CON
  _clkfreq = 200_000_000
  POS_PIN = 20                             ' Position tracking
  VEL_PIN = 22                             ' Velocity measurement

PUB dual_encoder_init()
  ' Position on pin 20 (continuous)
  PINFLOAT(POS_PIN)
  WRPIN(POS_PIN, P_QUADRATURE | P_PLUS1_B)
  WXPIN(POS_PIN, 0)
  PINLOW(POS_PIN)

  ' Velocity on pin 22 (periodic, same encoder signals)
  ' A routed from pin 20 (P_MINUS2_A), B from pin 21 (P_MINUS1_B)
  PINFLOAT(VEL_PIN)
  WRPIN(VEL_PIN, P_QUADRATURE | P_MINUS2_A | P_MINUS1_B)
  WXPIN(VEL_PIN, _clkfreq / 10)            ' 100ms period
  PINLOW(VEL_PIN)
```


## 14.3 P_REG_UP Mode (%01100)

### Function

P_REG_UP counts positive edges on A-input, but only when B-input is high. This provides gated counting for frequency measurement and event counting with enable control.

### Operation

```{=latex}
\DiagGatedCount
```

### Configuration

| Register | Purpose |
|----------|---------|
| X | Period (0=continuous, >0=periodic) |
| Y | Not used |
| Z | Edge count |

### Gated Frequency Counter

```spin2
CON
  _clkfreq = 200_000_000
  SIGNAL_PIN = 20
  GATE_PIN = 21
  GATE_TIME_MS = 1000                      ' 1 second gate

PUB frequency_counter() : freq_hz | period_clocks
  period_clocks := (_clkfreq / 1000) * GATE_TIME_MS

  ' Software gate: drive pin 21 high before the period starts.
  ' For a hardware gate, leave this line out and connect the
  ' gate signal to pin 21.
  PINHIGH(GATE_PIN)

  ' Configure gated counter
  PINFLOAT(SIGNAL_PIN)
  WRPIN(SIGNAL_PIN, P_REG_UP | P_PLUS1_B)
  WXPIN(SIGNAL_PIN, period_clocks)
  PINLOW(SIGNAL_PIN)

  repeat until PINREAD(SIGNAL_PIN)         ' Wait for period
  freq_hz := RDPIN(SIGNAL_PIN) & $7FFF_FFFF  ' Edges in gate period
```

### Software-Controlled Gate

```spin2
PUB gated_count(signal_pin) : count | gate_pin
  ' Count events for 1 second, with the next pin as the gate
  gate_pin := signal_pin + 1
  PINLOW(gate_pin)                         ' Gate closed

  PINFLOAT(signal_pin)
  WRPIN(signal_pin, P_REG_UP | P_PLUS1_B)
  WXPIN(signal_pin, 0)                     ' Continuous
  PINLOW(signal_pin)

  PINHIGH(gate_pin)                        ' Start counting
  WAITMS(1000)                             ' Count for 1 second
  PINLOW(gate_pin)                         ' Stop counting

  count := read_all_32_bits(signal_pin)    ' See section 14.1
```


## 14.4 P_REG_UP_DOWN Mode (%01101)

### Function

P_REG_UP_DOWN accumulates A-input positive edges with direction controlled by B-input. When B is high, edges increment the counter. When B is low, edges decrement the counter.

### Operation

```{=latex}
\DiagUpDownCount
```

### Configuration

| Register | Purpose |
|----------|---------|
| X | Period (0=continuous, >0=periodic) |
| Y | Not used |
| Z | Signed count (increments/decrements) |

### Up/Down Counter

```spin2
CON
  COUNT_PIN = 20
  DIR_PIN = 21                             ' High=up, Low=down

PUB updown_counter_init()
  PINFLOAT(COUNT_PIN)
  WRPIN(COUNT_PIN, P_REG_UP_DOWN | P_PLUS1_B)
  WXPIN(COUNT_PIN, 0)                      ' Continuous
  PINLOW(COUNT_PIN)

PUB read_count() : value
  value := RDPIN(COUNT_PIN)                ' Signed result

PUB count_up()
  PINHIGH(DIR_PIN)                         ' Next edges increment

PUB count_down()
  PINLOW(DIR_PIN)                          ' Next edges decrement
```


## 14.5 P_COUNT_RISES Mode (%01110)

### Function

P_COUNT_RISES has two sub-modes controlled by Y[0]:

- Y[0]=0: Count A-input positive edges only
- Y[0]=1: Increment on A-input edge, decrement on B-input edge

```{=latex}
\needspace{16\baselineskip}
```

### Single-Input Mode (Y[0]=0)

Simple edge counter on A-input:

```spin2
CON
  PULSE_PIN = 20

PUB edge_counter_init()
  PINFLOAT(PULSE_PIN)
  WRPIN(PULSE_PIN, P_COUNT_RISES)
  WXPIN(PULSE_PIN, 0)                      ' Continuous
  WYPIN(PULSE_PIN, 0)                      ' Y[0]=0: A edges only
  PINLOW(PULSE_PIN)

PUB read_edge_count() : count
  count := read_all_32_bits(PULSE_PIN)     ' See section 14.1
```

### Dual-Input Mode (Y[0]=1)

Independent up/down on two signals:

```spin2
CON
  UP_PIN = 20                              ' A-input
  DOWN_PIN = 21                            ' B-input

PUB dual_counter_init()
  PINFLOAT(UP_PIN)
  WRPIN(UP_PIN, P_COUNT_RISES | P_PLUS1_B)
  WXPIN(UP_PIN, 0)                         ' Continuous
  WYPIN(UP_PIN, 1)                         ' Y[0]=1: A up, B down
  PINLOW(UP_PIN)

PUB read_net_count() : value
  value := RDPIN(UP_PIN)                   ' Net difference
```

### Periodic Rate Measurement

```spin2
CON
  _clkfreq = 200_000_000
  EVENT_PIN = 20
  PERIOD_MS = 100

PUB event_rate() : events_per_period | period
  period := (_clkfreq / 1000) * PERIOD_MS

  PINFLOAT(EVENT_PIN)
  WRPIN(EVENT_PIN, P_COUNT_RISES)
  WXPIN(EVENT_PIN, period)
  WYPIN(EVENT_PIN, 0)
  PINLOW(EVENT_PIN)

  repeat until PINREAD(EVENT_PIN)
  events_per_period := RDPIN(EVENT_PIN) & $7FFF_FFFF
```


## 14.6 P_COUNT_HIGHS Mode (%01111)

### Function

P_COUNT_HIGHS counts system clock cycles while input is in a particular state. Two sub-modes controlled by Y[0]:

- Y[0]=0: Count clocks while A-input high
- Y[0]=1: Increment clocks while A high, decrement while B high

### Duty Cycle Integration

```spin2
CON
  _clkfreq = 200_000_000
  PWM_PIN = 20
  PERIOD_MS = 100

PUB measure_duty_cycle() : duty_percent | high_clocks, period_clocks
  period_clocks := (_clkfreq / 1000) * PERIOD_MS

  PINFLOAT(PWM_PIN)
  WRPIN(PWM_PIN, P_COUNT_HIGHS)
  WXPIN(PWM_PIN, period_clocks)
  WYPIN(PWM_PIN, 0)                        ' Count A-high clocks
  PINLOW(PWM_PIN)

  repeat until PINREAD(PWM_PIN)
  high_clocks := RDPIN(PWM_PIN) & $7FFF_FFFF

  duty_percent := MULDIV64(high_clocks, 100, period_clocks)
```

### Differential High-Time

Using Y[0]=1 for differential measurement:

```spin2
CON
  _clkfreq = 200_000_000
  SIGNAL_A = 20
  SIGNAL_B = 21

PUB differential_high_time() : net_clocks | period
  period := _clkfreq / 10                  ' 100ms

  PINFLOAT(SIGNAL_A)
  WRPIN(SIGNAL_A, P_COUNT_HIGHS | P_PLUS1_B)
  WXPIN(SIGNAL_A, period)
  WYPIN(SIGNAL_A, 1)                       ' A increments, B decrements
  PINLOW(SIGNAL_A)

  repeat until PINREAD(SIGNAL_A)
  net_clocks := read_all_32_bits(SIGNAL_A) ' Signed difference
```


## 14.7 Input Signal Routing

### Adjacent Pin Selection

For modes using two inputs (A and B):

| Constant | B-Input Source |
|----------|---------------|
| P_LOCAL_B | Same pin (default) |
| P_PLUS1_B | Pin + 1 |
| P_MINUS1_B | Pin - 1 |
| P_PLUS2_B | Pin + 2 |
| P_MINUS2_B | Pin - 2 |
| P_PLUS3_B | Pin + 3 |
| P_MINUS3_B | Pin - 3 |
| P_OUTBIT_B | This pin's own OUT bit (software-driven) |

`P_OUTBIT_B` (and the matching `P_OUTBIT_A`) routes the input from the pin's **OUT register bit** rather than a physical pin — so a cog can gate or step the counter purely in software, by writing OUT, with no external signal and no adjacent pin tied up. Useful for a software-controlled gate (e.g. enabling P_REG_UP counting for a measured interval) or for self-test.

```{=latex}
\needspace{15\baselineskip}
```

### Input Conditioning

Add conditioning for reliable counting:

```spin2
' Schmitt trigger for noisy signals
WRPIN(pin, P_COUNT_RISES | P_SCHMITT_A)

' Filter to reduce glitches
WRPIN(pin, P_QUADRATURE | P_FILT1_AB | P_PLUS1_B)

' Invert input polarity: count falls while the next pin is high
WRPIN(pin, P_REG_UP | P_INVERT_A | P_PLUS1_B)
```


## 14.8 Counter Overflow and Range

### 32-Bit Counter Range

All counting modes use 32-bit counters:

- Unsigned modes: 0 to 4,294,967,295
- Signed modes: -2,147,483,648 to +2,147,483,647

### Overflow Behavior

Counters wrap on overflow:

```formula
Unsigned: $FFFFFFFF + 1 → $00000000
Signed:   $7FFFFFFF + 1 → $80000000
```

### Detecting Overflow

For high-count applications, a second long extends the count to 64 bits. A new reading below the last one means the counter has wrapped, so call this method at least once per wrap:

```spin2
VAR
  long total_low                           ' The last reading
  long total_high                          ' Number of wraps

PUB update_extended_count() | current
  current := read_all_32_bits(COUNT_PIN)   ' See section 14.1
  if current +< total_low                  ' Unsigned compare
    total_high++
  total_low := current
```


## 14.9 Mode Selection Guide

### Choosing the Right Mode

| Application | Mode | Configuration |
|-------------|------|---------------|
| Rotary encoder | P_QUADRATURE | X=0 for position |
| Frequency counter | P_COUNT_RISES | X=period |
| Event counter | P_COUNT_RISES | X=0, Y=0 |
| Up/down buttons | P_COUNT_RISES | X=0, Y=1 |
| Step/direction motor | P_REG_UP_DOWN | X=0 |
| PWM duty cycle | P_COUNT_HIGHS | X=period, Y=0 |
| Differential time | P_COUNT_HIGHS | X=period, Y=1 |


## 14.10 Worked Examples

### Example 1: Frequency Counter

```spin2
CON
  _clkfreq = 200_000_000
  FREQ_PIN = 20
  GATE_MS = 1000

PUB frequency_counter() : freq | period, count
  period := (_clkfreq / 1000) * GATE_MS

  PINFLOAT(FREQ_PIN)
  WRPIN(FREQ_PIN, P_COUNT_RISES | P_SCHMITT_A)
  WXPIN(FREQ_PIN, period)
  WYPIN(FREQ_PIN, 0)
  PINLOW(FREQ_PIN)

  repeat
    repeat until PINREAD(FREQ_PIN)
    count := RDPIN(FREQ_PIN) & $7FFF_FFFF
    freq := MULDIV64(count, 1000, GATE_MS) ' Scale to Hz

    DEBUG("Frequency: ", UDEC_(freq), " Hz")
```

### Example 2: Motor Position Control

The control loop never returns, so it runs in a cog of its own. The motor driver has an enable input and a direction input:

```spin2
CON
  _clkfreq = 200_000_000
  ENC_A = 20
  ENC_B = 21
  MOTOR_ON = 30                            ' High = motor runs
  MOTOR_DIR = 31                           ' High = forward

VAR
  long target_position
  long current_position
  long stack[64]

PUB main()
  COGSPIN(NEWCOG, motor_control(), @stack)
  repeat                                   ' Move there and back
    goto_position(1_000)
    WAITMS(5_000)
    goto_position(0)
    WAITMS(5_000)

PUB motor_control()
  ' Initialize encoder
  PINFLOAT(ENC_A)
  WRPIN(ENC_A, P_QUADRATURE | P_PLUS1_B | P_SCHMITT_A)
  WXPIN(ENC_A, 0)
  PINLOW(ENC_A)

  repeat
    current_position := RDPIN(ENC_A)
    adjust_motor(target_position - current_position)
    WAITMS(10)

PUB goto_position(pos)
  target_position := pos

PRI adjust_motor(error)
  ' On/off control: full drive until within 10 counts
  if error > 10
    motor_forward()
  elseif error < -10
    motor_reverse()
  else
    motor_stop()

PRI motor_forward()
  PINHIGH(MOTOR_DIR)
  PINHIGH(MOTOR_ON)

PRI motor_reverse()
  PINLOW(MOTOR_DIR)
  PINHIGH(MOTOR_ON)

PRI motor_stop()
  PINLOW(MOTOR_ON)
```

### Example 3: PASM2 Event Counter

This code runs in its own cog. Spin2 starts it with `COGINIT(COGEXEC_NEW, @entry, @event_count)`, which puts the hub address of the long `event_count` in PTRA. The other cogs read the count from that long.

```pasm2
CON
  _clkfreq = 200_000_000
  EVENT_PIN = 20

DAT           org
entry
' Initialize edge counter
              dirl      #EVENT_PIN
              wrpin     ##P_COUNT_RISES, #EVENT_PIN
              wxpin     #0, #EVENT_PIN      ' Continuous
              wypin     #0, #EVENT_PIN      ' A edges only
              dirh      #EVENT_PIN

' Count loop
count_loop
              rdpin     count, #EVENT_PIN   ' Read current count
              wrlong    count, ptra         ' Store for main cog

              waitx     ##200_000           ' 1ms update rate
              jmp       #count_loop

count         long      0
```

### Example 4: RPM Measurement

```{.spin2 caption="ch14-tachometer-rpm.spin2"}
CON
  _clkfreq = 200_000_000
  TACH_PIN = 20                       ' Sensor output, at 3.3 V
  PULSES_PER_REV = 1                  ' One magnet, one Hall sensor
  SAMPLE_MS = 1_000                   ' 1 pulse counted = 60 RPM

  MS_PER_MIN = 60_000
  SAMPLE_CLKS = _clkfreq / 1_000 * SAMPLE_MS
  COUNT_A_ONLY = 0                    ' Y: count rises on this pin
  COUNT_MASK = $7FFF_FFFF             ' RDPIN() puts C in bit 31

PUB main() | pulses, rpm
  PINFLOAT(TACH_PIN)
  WRPIN(TACH_PIN, P_COUNT_RISES | P_SCHMITT_A)
  WXPIN(TACH_PIN, SAMPLE_CLKS)
  WYPIN(TACH_PIN, COUNT_A_ONLY)
  PINLOW(TACH_PIN)

  repeat
    repeat until PINREAD(TACH_PIN)    ' IN rises after each sample time
    pulses := RDPIN(TACH_PIN) & COUNT_MASK
    rpm := MULDIV64(pulses, MS_PER_MIN, PULSES_PER_REV * SAMPLE_MS)
    DEBUG("RPM: ", UDEC_(rpm))
```


## 14.11 Quick Reference

### Mode Summary

| Mode | Binary | A-Input | B-Input | Output |
|------|--------|---------|---------|--------|
| P_QUADRATURE | %01011 | Phase A | Phase B | Position |
| P_REG_UP | %01100 | Events | Gate | Gated count |
| P_REG_UP_DOWN | %01101 | Events | Direction | Up/down count |
| P_COUNT_RISES | %01110 | Up events | Down events* | Net count |
| P_COUNT_HIGHS | %01111 | Time high | Time high* | Clock count |

*When Y[0]=1

### Common Configurations

```spin2
' Continuous position tracking
WXPIN(pin, 0)                              ' X=0 for continuous

' 100ms periodic measurement at 200 MHz
WXPIN(pin, 20_000_000)                     ' X = sysclk/10

' 1 second gate at 200 MHz
WXPIN(pin, 200_000_000)                    ' X = sysclk
```

### B-Input Routing

| Need | Configuration |
|------|---------------|
| B on pin+1 | `mode` \| `P_PLUS1_B` |
| B on pin-1 | `mode` \| `P_MINUS1_B` |
| Invert B | `mode` \| `P_INVERT_B` |

### Reset Behavior

All counting modes when DIR=0:

- IN = low
- Z = initial adder value: 0 or +1 for gated P_REG_UP; the other counting modes — quadrature, up/down, P_COUNT_RISES, and P_COUNT_HIGHS — can also load -1, accounting for any edge coincident with reset
- Counter ready to start on DIR=1


*This chapter covered counting modes. For period measurement modes, see Chapter 15. For quadrature encoder details, see the P_QUADRATURE section above.*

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

# Chapter 17: Serial Receive {#ch17}

This chapter covers receiving serial data using smart pin modes P_SYNC_RX (%11101) for synchronous (SPI-style) reception and P_ASYNC_RX (%11111) for asynchronous (UART-style) reception. Topics include baud rate configuration, clock routing, data formatting, and error handling.


## 17.1 Serial Receive Modes Overview

### Available Modes

| Mode | Constant | Description |
|------|----------|-------------|
| %11101 | P_SYNC_RX | Synchronous serial receive (data + external clock) |
| %11111 | P_ASYNC_RX | Asynchronous serial receive (UART/RS-232 style) |

### Mode Selection

**Choose P_SYNC_RX when:**

- External clock signal available (SPI slave, shift register)
- Clock provided by transmitting device
- Precise bit timing controlled externally

**Choose P_ASYNC_RX when:**

- No external clock (UART, RS-232)
- Both ends agree on baud rate
- Standard serial communication


## 17.2 Mode %11111: P_ASYNC_RX (Asynchronous Receive)

### Operation

Receives serial data asynchronously with automatic start bit detection. The smart pin monitors for a high-to-low transition (start bit), samples each data bit at mid-bit timing, then captures the word into Z and raises IN. The smart pin does **not** validate the stop bit; framing (stop-bit) errors must be detected in software (see §17.6).

```{=latex}
\DiagUartRxFrame
```

### X Register Configuration

```layout
X[31:16]: System clock periods per bit (integer part)
X[15:10]: Fractional clock periods (1/64th) — honored only when X[31:26]==0
X[9:5]:   Reserved
X[4:0]:   Number of data bits minus 1 (0-31 for 1-32 bits)
```

### Baud Rate Calculation

**Basic formula:**
```formula
bit_period = sysclk / baud
X_value = (bit_period << 16) | (data_bits - 1)
```

**With fractional precision:**
```spin2
bit_period_frac := MULDIV64(_clkfreq, 65536, baud)
X_value := (bit_period_frac & $FFFFFC00) | (data_bits - 1)
```

The smart pin applies the X[15:10] fractional field **only when X[31:26]==0** — that is, when the integer bit period is under 1024 sysclk cycles. For slower baud rates on a fast clock (where the integer bit period exceeds 1023 cycles), the fractional bits are ignored and the integer clock count alone sets the baud rate.

**Common baud rates at 200 MHz:**

| Baud | Clocks/bit | X[31:16] Value |
|------|------------|----------------|
| 9600 | 20833 | $5161 |
| 19200 | 10416 | $28B0 |
| 38400 | 5208 | $1458 |
| 57600 | 3472 | $0D90 |
| 115200 | 1736 | $06C8 |
| 230400 | 868 | $0364 |
| 460800 | 434 | $01B2 |
| 921600 | 217 | $00D9 |

### Data Justification

RDPIN and RQPIN return the received word **MSB-justified** at Z[31]. For an N-bit word, the data occupies Z[31:32-N]; right-shift by **32 - N** to LSB-justify. Failing to shift produces incorrect values (a received 8-bit byte sits in the upper 8 bits of a 32-bit value).

| Data bits (N) | Z occupancy | Right shift |
|---------------|-------------|-------------|
| 8 | Z[31:24] | `>> 24` (Spin2) / `SHR D,#24` (PASM2) |
| 9 | Z[31:23] | `>> 23` |
| 16 | Z[31:16] | `>> 16` |
| 32 | Z[31:0] | none |

This applies equally to async and sync RX modes. In both, the Spin2 RDPIN() method returns all 32 bits of the word, with one exception: in P_SYNC_RX with X[5] = 1, bit 31 of its result is not guaranteed to be data, so that word is read with an inline PASM2 `rdpin`.

### Basic UART Reception

```spin2
CON
  _clkfreq = 200_000_000
  RX_PIN = 21
  BAUD = 115_200

PUB uart_init() | bit_period
  bit_period := _clkfreq / BAUD
  PINSTART(RX_PIN, P_ASYNC_RX, (bit_period << 16) | 7, 0)  ' 8 data bits

PUB receive_byte() : value
  REPEAT UNTIL PINREAD(RX_PIN)                  ' Wait for data
  value := RDPIN(RX_PIN) >> 24            ' LSB-justify 8-bit byte (32-8)
```

### Reception with Timeout

```spin2
PUB receive_with_timeout(timeout_ms) : value | started
  started := GETMS()

  REPEAT
    IF PINREAD(RX_PIN)
      RETURN RDPIN(RX_PIN) >> 24      ' Data received (LSB-justify 8-bit)

    IF GETMS() - started >= timeout_ms
      RETURN -1                                 ' Timeout

PUB has_data() : available
  available := PINREAD(RX_PIN) <> 0
```

The test compares *elapsed* time with the limit. Comparing GETMS() with a precomputed deadline fails when the millisecond count wraps or passes $7FFF_FFFF, where Spin2 comparisons turn negative.

### PASM2 UART Reception

```pasm2
CON
  _clkfreq = 200_000_000
  RX_PIN = 21
  BAUD = 115_200

DAT           org

              ' Calculate bit period
              mov       bit_period, ##_clkfreq / BAUD
              shl       bit_period, #16
              or        bit_period, #7            ' 8 data bits

              ' Configure UART receive
              dirl      #RX_PIN
              wrpin     ##P_ASYNC_RX, #RX_PIN
              wxpin     bit_period, #RX_PIN
              dirh      #RX_PIN

.receive_loop
              testp     #RX_PIN wc                ' Check IN flag
        if_nc jmp       #.receive_loop            ' Wait for data

              rdpin     rx_data, #RX_PIN        ' Read MSB-justified word
              shr       rx_data, #24      ' LSB-justify 8-bit byte (32-8)
              ' Process rx_data...

              jmp       #.receive_loop

bit_period    res       1
rx_data       res       1
```


## 17.3 Mode %11101: P_SYNC_RX (Synchronous Receive)

### Operation

Receives serial data synchronized to an external clock signal. Data is sampled on clock edges, with the A-input carrying data and B-input carrying the clock.

### Critical: Clock Routing

**The B-input defaults to the local pin, which is useless for SPI.** A pin-selection constant MUST be added:

```antipattern
' WRONG - no clock routing:
mode := P_SYNC_RX                               ' Will not work!
```

```spin2
' CORRECT - clock from adjacent pin:
mode := P_SYNC_RX | P_PLUS1_B                   ' Clock on pin+1
```

### Pin Selection Constants

| Constant | Clock Source |
|----------|--------------|
| P_PLUS1_B | Next pin (pin+1) |
| P_MINUS1_B | Previous pin (pin-1) |
| P_PLUS2_B | Pin+2 |
| P_PLUS3_B | Pin+3 |
| P_MINUS2_B | Pin-2 |
| P_MINUS3_B | Pin-3 |

### X Register Configuration

```layout
X[5]:   Sample timing (0=before edge, 1=on edge)
X[4:0]: Number of bits minus 1
```

**Sample Timing:**

- X[5]=0 (before edge): More tolerant, works with any transmitter
- X[5]=1 (on edge): Fast P2-to-P2 transfers, for data held briefly after the clock edge; a P2 sync transmitter holds it two clocks

### Data Justification

Data justification is identical to async receive: the word arrives MSB-justified at Z[31], so right-shift by 32 − N to align an N-bit value. See §17.2 for the full table.

### Basic SPI Slave Receive

```spin2
CON
  _clkfreq = 200_000_000
  CS_PIN = 29                                   ' Select, active low
  MOSI_PIN = 30                                 ' Data from the master
  SCK_PIN = 31                                  ' Clock (MOSI_PIN + 1)

PUB spi_slave_init()
  ' 8-bit receive, clock on next pin, sample before edge
  PINSTART(MOSI_PIN, P_SYNC_RX | P_PLUS1_B, %0_00111, 0)

PUB wait_for_select()
  REPEAT UNTIL PINREAD(CS_PIN)                  ' Last transfer over
  PINFLOAT(MOSI_PIN)                            ' Reset: ignore clocks
  REPEAT WHILE PINREAD(CS_PIN)                  ' Master selects
  PINLOW(MOSI_PIN)                              ' Count from bit 0

PUB receive_byte() : value
  REPEAT UNTIL PINREAD(MOSI_PIN)                ' Wait for 8 bits
  value := RDPIN(MOSI_PIN) >> 24                ' Read and right-justify
```

**The receiver has no chip-select input.** It counts clock edges from the moment DIR goes high, so one stray or missed clock shifts every later byte. It also counts clocks meant for other devices on the same bus. `wait_for_select()` therefore holds DIR low while the select line is high and raises it when the master selects this slave. The master has to leave time between lowering the select line and its first clock for the slave to do this; the same steps in PASM2 need less of it.

### MSB-First Reception

Standard sync receive is LSB-first. For MSB-first protocols, reverse the bits:

```spin2
PUB receive_msb_first() : value
  REPEAT UNTIL PINREAD(MOSI_PIN)
  value := RDPIN(MOSI_PIN)
  value := value REV 31                         ' Reverse all 32 bits
  value := value & $FF                          ' Mask to 8 bits
```

**PASM2:**
```pasm2
              rdpin     data, #MOSI_PIN
              rev       data                    ' Reverse all 32 bits
              zerox     data, #7                ' Keep only bits 0-7
```

### Clock Polarity

For inverted clock (sample on falling edge):

```spin2
PINSTART(DATA_PIN, P_SYNC_RX | P_PLUS1_B | P_INVERT_B, %0_00111, 0)
```

### PASM2 SPI Slave

```pasm2
CON
  _clkfreq = 200_000_000
  DATA_PIN = 30
  CLK_PIN = 31

DAT           org
              ' Configure sync receive, clock from pin+1
              dirl      #DATA_PIN
              wrpin     ##P_SYNC_RX | P_PLUS1_B, #DATA_PIN
              wxpin     #%0_00111, #DATA_PIN    ' Pre-edge, 8 bits
              dirh      #DATA_PIN

.receive_loop
              testp     #DATA_PIN wc            ' Check IN flag
        if_nc jmp       #.receive_loop
              rdpin     rx_byte, #DATA_PIN      ' Read data
              shr       rx_byte, #24            ' Right-justify
              ' Process rx_byte...
              jmp       #.receive_loop

rx_byte       res       1
```


## 17.4 Full-Duplex UART

### Transmit and Receive Configuration

```spin2
CON
  _clkfreq = 200_000_000
  TX_PIN = 20
  RX_PIN = 21
  BAUD = 115_200

PUB serial_init() | bit_period
  bit_period := _clkfreq / BAUD

  ' Configure TX
  PINSTART(TX_PIN, P_ASYNC_TX | P_OE, (bit_period << 16) | 7, 0)

  ' Configure RX
  PINSTART(RX_PIN, P_ASYNC_RX, (bit_period << 16) | 7, 0)

PUB send_byte(value)
  WYPIN(TX_PIN, value)
  REPEAT WHILE RDPIN(TX_PIN) < 0                ' Wait until it is all out

PUB receive_byte() : value
  REPEAT UNTIL PINREAD(RX_PIN)
  value := RDPIN(RX_PIN) >> 24                  ' LSB-justify 8-bit byte

PUB echo_test()
  ' Echo received bytes back to sender
  REPEAT
    IF PINREAD(RX_PIN)
      send_byte(RDPIN(RX_PIN) >> 24)       ' LSB-justify before resending
```

`send_byte()` writes first and then waits for the busy flag, which RDPIN() returns in bit 31, to clear (Chapter 11, §11.2). IN does not rise until a first word has been written, so waiting for IN before the first byte would never end.

```{=latex}
\needspace{14\baselineskip}
```

### Half-Duplex Coordination

In a half-duplex link such as RS-485, one transceiver is switched between sending and receiving. This adds a direction pin to `serial_init()` and `send_byte()` above:

```spin2
CON
  DIR_PIN = 22                                  ' High to transmit

PUB half_duplex_init()
  PINLOW(DIR_PIN)                               ' Start by receiving
  serial_init()

PUB send_message(ptr, len) | i
  PINHIGH(DIR_PIN)                              ' Enable transmitter
  WAITUS(10)                                    ' Allow turnaround

  REPEAT i FROM 0 TO len-1
    send_byte(BYTE[ptr][i])

  ' send_byte() returned with the last stop bit out
  PINLOW(DIR_PIN)                               ' Enable receiver

PUB receive_message(ptr, max_len, timeout_ms) : count | started, b
  count := 0
  started := GETMS()

  REPEAT WHILE count < max_len
    IF PINREAD(RX_PIN)
      b := RDPIN(RX_PIN) >> 24                  ' LSB-justify 8-bit byte
      BYTE[ptr][count++] := b
      started := GETMS()                        ' Restart the timeout
    ELSEIF GETMS() - started >= timeout_ms
      QUIT                                      ' Quiet: end of message
```

The direction pin drops only after the busy flag has cleared. Dropping it when the transmit buffer empties would cut off the byte still being sent.


## 17.5 Buffered Reception

### Circular Buffer

```spin2
CON
  _clkfreq = 200_000_000
  RX_PIN = 63
  BAUD = 115_200
  BUFFER_SIZE = 256                             ' Must be power of 2
  BUFFER_MASK = BUFFER_SIZE - 1

VAR
  byte rx_buffer[BUFFER_SIZE]
  long head, tail

PUB buffer_init()
  head := 0
  tail := 0
  PINSTART(RX_PIN, P_ASYNC_RX, (_clkfreq / BAUD) << 16 | 7, 0)

PUB poll_rx() | value, next_head
  ' Call frequently to move data from pin to buffer
  IF PINREAD(RX_PIN)
    value := RDPIN(RX_PIN) >> 24                ' LSB-justify 8-bit byte
    next_head := (head + 1) & BUFFER_MASK
    IF next_head <> tail                        ' Full: drop the new byte
      rx_buffer[head] := value
      head := next_head

PUB available() : count
  count := (head - tail) & BUFFER_MASK

PUB read_byte() : value
  IF head == tail
    RETURN -1                                   ' Buffer empty

  value := rx_buffer[tail]
  tail := (tail + 1) & BUFFER_MASK
```

The buffer holds up to 255 bytes, because `head == tail` has to mean empty. Letting `head` run past `tail` instead would make a full buffer look empty and lose all 256 bytes.

### Cog-Based Receiver

For continuous high-speed reception, use a dedicated cog:

```spin2
VAR
  long rx_cog
  long rx_stack[64]
  byte rx_buffer[1024]
  long rx_head

PUB start_receiver() : started_ok
  rx_head := 0
  rx_cog := COGSPIN(NEWCOG, receiver_loop(), @rx_stack)
  started_ok := rx_cog >= 0                     ' FALSE: no free cog

PRI receiver_loop()
  uart_init()

  REPEAT
    IF PINREAD(RX_PIN)
      rx_buffer[rx_head] := RDPIN(RX_PIN) >> 24  ' LSB-justify byte
      rx_head := (rx_head + 1) & 1023           ' Wrap around

PUB get_rx_head() : pos
  pos := rx_head
```

The receiving cog calls `uart_init()` from §17.2 itself, so it is the cog that holds the pin's DIR bit high.


## 17.6 Error Detection

### Framing Error

A framing error occurs when the stop bit is not high. The P2 does not automatically flag this; framing errors are detected by examining received data:

```spin2
PUB receive_with_check() : value, error | raw
  ' Requires PINSTART configured for 9 data bits (X[4:0] = 8) to
  ' capture the stop bit, and a sender that leaves an idle bit
  ' between bytes
  REPEAT UNTIL PINREAD(RX_PIN)
  raw := RDPIN(RX_PIN) >> 23                    ' 9 bits, shift by 32-9

  ' After the shift: bits 7:0 are the data byte,
  ' bit 8 is the captured stop bit
  value := raw & $FF
  IF (raw & $100) == 0
    error := TRUE                               ' Missing stop bit
  ELSE
    error := FALSE
```

The extra data bit has a cost. The receiver spends one more bit period on every byte before it looks for the next start bit, so with bytes sent back to back it misses that start bit. The sender must leave at least one idle bit between bytes, which a two-stop-bit setting does.

### Overrun Detection

Overrun occurs when new data arrives before previous data is read. A second word that arrives before the first is acknowledged replaces it, and nothing in the smart pin records the loss. Overrun is therefore prevented rather than detected: each word has to be read within one frame time, which is 87 µs for 10 bits at 115,200 baud. Where the main program cannot promise that, the dedicated receiving cog of §17.5 can. A length or checksum in the protocol catches what still goes missing.

```{=latex}
\needspace{16\baselineskip}
```

### Break Detection

A break is a prolonged low condition (longer than one frame). While the receiver is running, PINREAD of its pin returns the data-ready flag, not the level of the line. The level is read on a neighboring pin whose input is routed to the receive pin, up to three pins away on either side:

```spin2
CON
  RX_PIN = 21
  LEVEL_PIN = RX_PIN + 1                        ' Otherwise unused pin

PUB break_init()
  PINFLOAT(LEVEL_PIN)
  WRPIN(LEVEL_PIN, P_MINUS1_A)                  ' IN = level of RX_PIN

PUB detect_break() : is_break | start_time
  IF PINREAD(LEVEL_PIN) == 0                    ' Line is low
    start_time := GETMS()
    REPEAT WHILE PINREAD(LEVEL_PIN) == 0
      IF (GETMS() - start_time) > 20            ' > frame time
        is_break := TRUE
        RETURN
  is_break := FALSE
```


## 17.7 RS-232 Signal Inversion

RS-232 uses inverted logic (mark=-3V to -15V, space=+3V to +15V), at voltages a P2 pin must never see directly. Whether the signal is still inverted after conversion to 3.3V logic depends on the converter. Many RS-232 transceiver chips invert as they convert and deliver ordinary UART polarity, which needs nothing more. A converter that only limits the level leaves the signal inverted, and the pin can invert it back. The converter's data sheet, or an idle line that reads low, tells which.

### Using P_INVERT_A

The async receiver samples the **A input**, so `P_INVERT_A` is the constant that inverts the received serial data. (`P_INVERT_IN` inverts the IN bit — the data-ready flag in this mode — and does not affect the sampled data polarity.)

```spin2
' For a level shifter that leaves the RS-232 signal inverted
PINSTART(RX_PIN, P_ASYNC_RX | P_INVERT_A, (bit_period << 16) | 7, 0)
```


## 17.8 Multi-Drop Networks

### RS-485 Reception

```spin2
CON
  _clkfreq = 200_000_000
  RX_PIN = 20
  TX_PIN = 21
  DE_PIN = 22                                   ' Driver Enable
  BAUD = 9600
  MY_ADDRESS = $05

PUB rs485_init() | bp
  bp := _clkfreq / BAUD
  PINSTART(RX_PIN, P_ASYNC_RX, (bp << 16) | 7, 0)
  PINSTART(TX_PIN, P_ASYNC_TX | P_OE, (bp << 16) | 7, 0)
  PINLOW(DE_PIN)                                ' Receiver enabled

PUB listen_for_address() : addressed | addr
  REPEAT
    IF PINREAD(RX_PIN)
      addr := RDPIN(RX_PIN) >> 24               ' LSB-justify 8-bit byte
      IF addr == MY_ADDRESS
        RETURN TRUE
      IF addr == $FF                            ' Broadcast
        RETURN TRUE
  RETURN FALSE
```


## 17.9 Application Examples

### Example 1: GPS NMEA Receiver

```spin2
CON
  _clkfreq = 200_000_000
  GPS_PIN = 20
  GPS_BAUD = 9600

VAR
  byte nmea_buffer[100]
  long buffer_idx

PUB gps_receiver() | ch
  ' Initialize 8N1 at 9600 baud
  PINSTART(GPS_PIN, P_ASYNC_RX, ((_clkfreq / GPS_BAUD) << 16) | 7, 0)

  buffer_idx := 0

  REPEAT
    IF PINREAD(GPS_PIN)
      ch := RDPIN(GPS_PIN) >> 24                ' LSB-justify 8-bit byte

      IF ch == "$"                              ' Start of sentence
        buffer_idx := 0

      nmea_buffer[buffer_idx++] := ch

      IF ch == 10                               ' End of line
        nmea_buffer[buffer_idx] := 0
        process_nmea(@nmea_buffer)
        buffer_idx := 0

      IF buffer_idx >= 99
        buffer_idx := 0                         ' Overflow protection

PRI process_nmea(ptr)
  ' Application-specific: parse NMEA sentence starting at ptr
```

### Example 2: SPI Sensor Read

```spin2
CON
  _clkfreq = 200_000_000
  CS_PIN = 15
  SCK_PIN = 16
  MOSI_PIN = 17                                 ' Clock is one pin below
  MISO_PIN = 18                                 ' Clock is two pins below
  HALF_CLOCK = 50                               ' 2 MHz at 200 MHz
  READ_FLAG = $80                               ' Set for the device used

PUB spi_init()
  PINHIGH(CS_PIN)
  PINSTART(SCK_PIN, P_TRANSITION | P_OE, HALF_CLOCK, 0)
  PINSTART(MOSI_PIN, P_SYNC_TX | P_OE | P_MINUS1_B, %1_00111, 0)

PUB read_sensor_register(reg_addr) : value
  ' Restart the receiver, so it counts from this transfer's first bit
  PINSTART(MISO_PIN, P_SYNC_RX | P_MINUS2_B, %0_00111, 0)

  PINLOW(CS_PIN)                                ' Select device
  value := spi_transfer(reg_addr | READ_FLAG)   ' Reply not ready yet
  value := spi_transfer(0)                      ' Clock the reply in
  PINHIGH(CS_PIN)                               ' Deselect

PRI spi_transfer(out_byte) : in_byte
  WYPIN(MOSI_PIN, out_byte REV 7)               ' MSB first
  WYPIN(SCK_PIN, 16)                            ' 8 clocks
  REPEAT UNTIL PINREAD(SCK_PIN)                 ' All 16 edges are out
  REPEAT UNTIL PINREAD(MISO_PIN)
  in_byte := (RDPIN(MISO_PIN) REV 31) & $FF     ' MSB first
```

SPI moves data both ways at once. The word that arrives while the address goes out is not the reply, so it is read and replaced. The reply needs eight more clocks, which the second transfer supplies.

### Example 3: Command Parser

```{.spin2 caption="ch17-uart-command-loop.spin2"}
CON
  _clkfreq = 200_000_000
  TX_PIN = 20
  RX_PIN = 21
  BAUD = 115_200

  ' X for both pins: bit period in clocks, then 8 data bits (N - 1)
  UART_8_BITS = (_clkfreq / BAUD) << 16 | 7
  BYTE_SHIFT = 24                     ' A byte arrives in bits 31..24

  CMD_SIZE = 64
  CMD_MAX = CMD_SIZE - 1              ' Leaves room for the ending 0
  KEY_BACKSPACE = 8
  KEY_LINEFEED = 10
  KEY_ENTER = 13
  KEY_DELETE = 127

VAR
  long cmd_len
  byte cmd_buffer[CMD_SIZE]

PUB main() | char
  PINSTART(TX_PIN, P_ASYNC_TX | P_OE, UART_8_BITS, 0)
  PINSTART(RX_PIN, P_ASYNC_RX, UART_8_BITS, 0)
  cmd_len := 0

  repeat
    char := receive_char()
    case char
      KEY_ENTER:
        cmd_buffer[cmd_len] := 0
        execute_command(@cmd_buffer)
        cmd_len := 0

      KEY_BACKSPACE, KEY_DELETE:
        if cmd_len > 0
          cmd_len--

      " ".."~":                       ' Printable
        if cmd_len < CMD_MAX
          cmd_buffer[cmd_len++] := char

PRI execute_command(text_ptr)
  if STRCOMP(text_ptr, STRING("help"))
    send_line(STRING("Commands: help, status"))
  elseif STRCOMP(text_ptr, STRING("status"))
    send_line(STRING("System OK"))
  else
    send_line(STRING("Unknown command; try help"))

PRI receive_char() : char
  repeat until PINREAD(RX_PIN)
  char := RDPIN(RX_PIN) >> BYTE_SHIFT

PRI send_line(text_ptr) | char
  repeat while char := byte[text_ptr++]
    send_char(char)
  send_char(KEY_ENTER)
  send_char(KEY_LINEFEED)

PRI send_char(char)
  WYPIN(TX_PIN, char)
  repeat while RDPIN(TX_PIN) < 0      ' Bit 31 is the busy flag
```

One cog both receives and replies, so characters that arrive while a reply is going out can be lost. That suits a person typing at a terminal. A program that sends commands without waiting for the reply needs the buffered reception of §17.5.


## 17.10 Quick Reference

### Mode Constants

| Constant | Mode | Description |
|----------|------|-------------|
| P_ASYNC_RX | %11111 | Asynchronous serial receive |
| P_SYNC_RX | %11101 | Synchronous serial receive |

### P_ASYNC_RX Configuration

**X Register:**

```layout
X[31:16]: Clocks per bit (sysclk / baud)
X[15:10]: Fractional clocks (precision) — honored only when X[31:26]==0
X[4:0]:   Data bits - 1 (7 for 8-bit)
```

**Baud calculation:**
```spin2
X_value := ((sysclk / baud) << 16) | (bits - 1)
```

### P_SYNC_RX Configuration

**X Register:**
```layout
X[5]:   0=sample before edge, 1=sample on edge
X[4:0]: Data bits - 1
```

**Required modifier:** P_PLUS1_B (or similar) for clock routing

**Data justification:** MSB-justified, SHR #(32-bits) to right-justify

### Related Modifiers

| Modifier | Function |
|----------|----------|
| P_INVERT_A | Invert received serial data (A input) — e.g. RS-232 that is still inverted |
| P_INVERT_B | Invert B-input clock |
| P_PLUS1_B | Clock on pin+1 |
| P_MINUS1_B | Clock on pin-1 |

```{=latex}
\enlargethispage{2\baselineskip}
```

### Common Patterns

**Blocking receive (8-bit example; shift by 32 - N for other widths):**
```spin2
REPEAT UNTIL PINREAD(pin)
value := RDPIN(pin) >> 24                       ' LSB-justify 8-bit byte
```

**Polled receive:**
```spin2
IF PINREAD(pin)
  value := RDPIN(pin) >> 24                     ' LSB-justify 8-bit byte
```

**With timeout:**
```spin2
started := GETMS()
REPEAT UNTIL PINREAD(pin) OR (GETMS() - started >= timeout_ms)
```


*This chapter covered serial reception. For inter-cog data sharing, see Chapter 18.*


# Part IV: Special Modes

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

# Chapter 19: USB Host/Device {#ch19}

This chapter covers the USB smart pin mode P_USB_PAIR (%11011). The P2 provides hardware-assisted USB through smart pins, handling the differential signaling and timing while software manages the USB protocol stack.


## 19.1 USB Overview

### What the Smart Pin Provides

The USB mode handles the physical layer:

- Differential signaling (D+/D-)
- USB line state detection (J, K, SE0), with SE1 reported as an error
- The 1.5 kΩ and 15 kΩ resistors that USB signaling requires
- Bit-level timing for USB 1.1 speeds
- Output driver control

### What Software Must Provide

The USB protocol stack:

- Packet formatting and parsing
- Endpoint management
- Device enumeration
- Class-specific protocols (HID, CDC, Mass Storage, etc.)

### Complexity Warning

USB is a complex protocol. Building a complete USB stack from scratch requires:

- Deep understanding of USB specification
- Significant development time
- Extensive testing with various devices

**Recommendation:** Use existing USB libraries from Parallax or the P2 community rather than implementing from scratch.


## 19.2 Pin Configuration

### Pin Pair Requirement

USB requires an even/odd consecutive pin pair:

| Pin | Function |
|-----|----------|
| Even (e.g., 8) | DM (D-) |
| Odd (e.g., 9) | DP (D+) |

Valid pairs: 0/1, 2/3, 4/5, ..., 56/57, 58/59, 60/61, 62/63

### Basic Configuration

```spin2
CON
  USB_DM = 8                                    ' D- on even pin
  USB_DP = 9                                    ' D+ on odd pin (DM+1)
  USB_BOTH = USB_DM ADDPINS 1

PUB configure_usb_pins() | baud
  ' Configure BOTH pins of the pair with identical WRPIN D data
  PINFLOAT(USB_BOTH)
  WRPIN(USB_BOTH, P_USB_PAIR | P_OE)
  ' WXPIN on the LOWER pin sets USB mode + baud:
  '   D[15]=1 host / 0 device, D[14]=1 full-speed / 0 low-speed
  '   D[13:0]=baud fraction
  baud := (12_000_000 FRAC clkfreq) >> 16       ' full-speed 12 Mbps
  WXPIN(USB_DM, $4000 | baud)                   ' device, full-speed
  PINHIGH(USB_BOTH)
```

### Output Control

| WRPIN D Bit | Function |
|-------------|----------|
| D = %1_11011_0 | Output drive enabled (normal operation) |
| D = %0_11011_0 | Output drive disabled (sniffer mode) |

**Sniffer Mode:** Disables output drive to passively monitor USB traffic without affecting the bus.


## 19.3 USB Signaling

### Line States

USB uses differential signaling with specific line states:

| State | D+ | D- | Meaning |
|-------|----|----|---------|
| J | High | Low | Idle level (Full Speed) |
| K | Low | High | Opposite of J (Full Speed) |
| SE0 | Low | Low | End of Packet, Reset, Disconnect |
| SE1 | High | High | Invalid (error condition) |

J and K do not stand for 1 and 0. USB carries data as changes between them (NRZI coding), and the smart pin does the coding in both directions.

**Note:** J and K meanings swap for Low Speed vs Full Speed, because USB uses complementary (mirrored) line signaling. (This is a signaling-polarity difference tied to the speed setting, not a way to reassign the physical DP/DM pins.)

### USB Speeds

| Speed | Bit Rate | Supported |
|-------|----------|-----------|
| Low Speed (LS) | 1.5 Mbps | Yes |
| Full Speed (FS) | 12 Mbps | Yes |
| High Speed (HS) | 480 Mbps | No |

The P2 USB mode supports USB 1.1 speeds only.


## 19.4 Register Usage

### Overview

The USB mode uses the smart pin registers for configuration and data:

| Register | Function |
|----------|----------|
| X | USB configuration, set via WXPIN on the lower (even) pin: D[15]=1 host / 0 device, D[14]=1 full-speed / 0 low-speed, D[13:0]=baud rate as a 16-bit fraction of sysclk (target_Hz / clkfreq × $10000) |
| Y | Line-state and packet output, set via WYPIN to both pins (see table below) |
| Z | Receiver data + 16-bit status word, read via RDPIN/RQPIN on the lower pin (see bit layout below) |

**The lower (even/DM) pin does the work** — it takes the WXPIN and WYPIN values and returns the status word to RDPIN/RQPIN. The upper (odd/DP) pin contributes its IN flag, which paces transmission. It ignores the value of a WYPIN but is acknowledged by it, so **each WYPIN goes to both pins at once**: the lower pin takes the byte and the upper pin's IN is lowered. WXPIN **must** be issued on the lower pin to establish host/device, speed, and baud rate *before* raising DIR. (Source: *Parallax Propeller 2 Documentation v35 - Rev B/C*, USB host/device mode.)

#### Baud Rate — Worked Example

The baud field is a 16-bit fraction of the system clock whose top two bits must be zero, so **the bit rate must stay below ¼ of `clkfreq`**. That is a hardware constraint, not a convention — it falls straight out of the field's width. (Source: *P2 Hardware Manual*, 2022/11/01, §*USB Host/Device (%11011)*.)

For 12 Mbps (full-speed) at this chapter's 200 MHz clock:

```formula
baud_fraction = 12,000,000 / 200,000,000 × $10000 = $0F5C
```

Selecting host + full-speed (D[15]=1, D[14]=1, i.e. $C000) gives a WXPIN value of **$CF5C** (`$C000 | $0F5C`).

The arithmetic is the same at any clock: divide the target bit rate by `clkfreq`, multiply by $10000, and confirm the result still fits in 14 bits.

::: caution
**Clearing the ÷4 rule is not the same as having enough clock.** The ¼-`clkfreq` ceiling is the only sysclk dependency any Parallax source states for this mode, and full speed clears it on every clock above 48 MHz. But that is a bound on the *baud generator* — it says nothing about how reliably the line itself signals at that rate, and no published source settles what full-speed work needs in practice. So treat a low clock as untested rather than as supported: run with real margin (this chapter uses 200 MHz throughout), and if a design must go slower, prove the link on hardware before depending on it.
:::

#### Y Register — Line States and Packet Output (WYPIN)

Write these with WYPIN to both pins to drive a line state or start a packet:

| WYPIN D | Action |
|---------|--------|
| 0 | Output IDLE (host: a 15 kΩ pull-down on each pin; device: a 1.5 kΩ pull-up on one pin, the other floating) |
| 1 | Output SE0 (drive both DP and DM low) |
| 2 | Output K (drive the K state) |
| 3 | Output J (J state — like IDLE, but actively driven) |
| 4 | Output EOP (end-of-packet: SE0, SE0, J, then IDLE) |
| $80 | SOP — start-of-packet, then bytes, with automatic EOP when the buffer empties |

#### Z Register — Receiver Status Word

RDPIN/RQPIN on the lower pin returns a 16-bit status word (with `RDPIN ... WC`, the error flag also lands in C):

| Bit(s) | Meaning |
|--------|---------|
| [15:8] | Last byte received |
| [7] | Byte toggle — cleared on SOP, toggles on each byte received (use it to detect a *new* byte) |
| [6] | Error — cleared on SOP; set on bit-unstuff error, EOP with SE0 > 3 bits, or SE1 |
| [5] | EOP received — cleared on SOP, or after 7 bit periods of J or K |
| [4] | SOP received — cleared on EOP, or after 7 bit periods of J or K |
| [3] | Steady state — set after 7 bit periods of no change on J, K or SE0; cleared on any change. Normal on an idle bus, not an error |
| [2] | SE0 in (RESET) |
| [1] | K in (RESUME) |
| [0] | J in (IDLE) |

### IN Flag — Per-Pin Semantics

The two pins carry **different** IN meanings:

- **Upper (odd / DP) pin** — IN is low from the enable until the first write. After that it rises whenever the **two-level output buffer has room for another byte**. Read it with TESTP or PINREAD; a WYPIN to both pins lowers it again.
- **Lower (even / DM) pin** — IN rises on any **change in receiver status**; read the 16-bit status word with RDPIN/RQPIN.

After a lower-pin status change, IN will not rise again until acknowledged with one of WRPIN/WXPIN/WYPIN/RDPIN/AKPIN — so always acknowledge before waiting for the next event, or the event is missed.

### Sending a Packet

1. `WYPIN #$80` to both pins to emit SOP. Issue it without waiting for IN: IN is still low if this is the first write after the enable, and after an earlier packet has ended the buffer is empty.
2. Wait for the **upper pin's IN to be high**, then `WYPIN byte` to both pins to buffer the next byte. Repeat for each byte.
3. Stop sending bytes and the transmitter appends EOP automatically.
4. The packet is over when bit 2 (SE0 in) of the lower pin's status word goes high. The next WYPIN after that starts a new packet.

```spin2
PUB send_packet(data_ptr, count)
  ' SOP needs no wait: nothing written yet, or last packet over
  WYPIN(USB_BOTH, $80)                          ' SOP
  REPEAT count
    usb_write(BYTE[data_ptr++])
  ORG                                           ' EOP has begun when
.wait         rqpin     pr0, #USB_DM            ' status bit 2, SE0 in,
              testb     pr0, #2         wc      ' goes high
        if_nc jmp       #.wait
  END

PRI usb_write(value)
  REPEAT UNTIL PINREAD(USB_DP)                  ' Buffer has room
  WYPIN(USB_BOTH, value)                        ' Lower pin takes it,
                                                ' upper pin's IN drops
```

Writing only the lower pin breaks this pacing. The upper pin's IN would stay high from the first byte on, and every later wait would pass at once whether or not there was room.

After the first write, the wait applies to state changes as well as bytes, because all output is paced by the baud generator and a new state takes effect at the next bit period. The listing shows the order of operations. At full speed a byte lasts 8 bit periods, 133 clocks at 200 MHz, so a working driver does all of this in PASM2. The last wait is already in PASM2 because SE0 lasts only two bit periods, 33 clocks, and a slower loop could miss it and never end.

### Transmitter and Receiver Are Independent

TX and RX have separate state machines; only the baud generator is shared. Note that the **receiver also sees all local transmit output** — the pin's own transmitted bytes appear in the RX status stream, so software must account for that loopback.

::: caution
**The P2 chip has the USB signaling resistors built in; an FPGA-emulated P2 does not.** Only on an FPGA board are they fitted externally. See Appendix G (FPGA Board Differences) for the specifics.
:::

::: caution
**Transmit pacing tightens as the system clock rises.** Beyond the basic IN-flag handshake above, community USB drivers report that at higher `clkfreq` the transmit buffer must not be re-fed too soon, or bit-stuffed bits can be dropped — the safe inter-byte spacing scales with the system clock. Both the host driver (OBEX #4198) and the device driver (OBEX #4727) insert sysclk-proportional delays between output bytes to stay reliable. This is a community-observed behaviour; the exact mechanism is not described in the current silicon documentation, so tune the per-clock delay against the actual clock rather than treating any single value as a published figure.
:::


## 19.5 Host vs Device Mode

### Device Mode

As a USB device, the P2:

- Waits for host to initiate communication
- Responds to USB requests
- Provides endpoints for data transfer
- Simpler to implement than host mode

**Common device classes:**

- CDC (Virtual COM Port)
- HID (Keyboard, Mouse, Gamepad)
- Mass Storage

### Host Mode

As a USB host, the P2:

- Initiates all communication
- Enumerates and configures devices
- Must handle all connected device types

Bus power is a board responsibility, not a P2 one. A host port supplies 5V on VBUS, which the P2 cannot source — its I/O operates at 3.3V. The external supply and its current limiting are covered in §19.8.

**Host implementation is significantly more complex than device mode.**


## 19.6 Using USB Libraries

### Recommended Approach

Rather than implementing USB from scratch, use existing libraries:

**Parallax OBEX (Object Exchange)** — two community drivers are the natural starting points, one for each role:

- **USBnew** (OBEX #4198, by Wuerfel_21) — a USB **host** / HID-input driver: with the P2 acting as host, it reads keyboards, mice, and gamepads.
- **USB Human-Interface-Device Driver** (OBEX #4727, by Chris Gadd) — a USB **device** driver: the P2 presents itself as a HID peripheral to a host.

These are the community implementations to study and build from; review each against the application's requirements and test it before relying on it.

**P2 Forums:**

- Community-developed USB stacks
- Example implementations
- Troubleshooting support

### Example: Using a USB Library

```spin2
' This is pseudocode showing typical USB library usage
' Actual syntax depends on the specific library

OBJ
  usb : "usb_cdc"                               ' USB CDC library

PUB main()
  usb.start(USB_DM, USB_DP)                     ' Initialize USB

  REPEAT
    IF usb.rx_check()                           ' Data available?
      process_data(usb.rx())                    ' Read and process

    IF have_data_to_send()
      usb.tx(output_data)                       ' Send data
```


## 19.7 Basic USB Configuration Example

### Pin Setup

```{.spin2 caption="ch19-usb-device-config.spin2"}
CON
  _clkfreq = 200_000_000
  USB_DM = 8                          ' D-: an even pin
  USB_BOTH = USB_DM ADDPINS 1         ' D- and D+, the next pin up

  FULL_SPEED_HZ = 12_000_000
  FULL_SPEED_DEVICE = $4000           ' X: bit 15 = 0, device;
                                      ' bit 14 = 1, full speed
  STATUS_MASK = $FFFF                 ' The status word is 16 bits

PUB main()
  configure_usb()
  repeat
    if PINREAD(USB_DM)                ' The status has changed
      DEBUG("USB status: ", UHEX_(RDPIN(USB_DM) & STATUS_MASK))

PUB configure_usb() | baud
  PINFLOAT(USB_BOTH)                  ' Reset both pins
  WRPIN(USB_BOTH, P_USB_PAIR | P_OE)

  ' Mode and baud go to the lower pin only. The baud is a 16-bit
  ' fraction of the system clock.
  baud := (FULL_SPEED_HZ FRAC clkfreq) >> 16
  WXPIN(USB_DM, FULL_SPEED_DEVICE | baud)
  PINHIGH(USB_BOTH)                   ' Enable the pair
```

Once the pair is enabled in device mode, its built-in 1.5 kΩ pull-up tells a host that a device is attached, and the status words show the host's activity. The program answers nothing, so the host will not enumerate it. DEBUG output is far slower than the bus, and many status changes pass unseen between two reports.

### PASM2 Configuration

```pasm2
DAT           org

              ' Reset USB pins
              dirl      #USB_DM
              dirl      #USB_DP

              ' Configure USB mode on both pins (identical D data)
              wrpin     usb_mode, #USB_DM
              wrpin     usb_mode, #USB_DP
              ' Set USB mode + baud on lower pin only
              wxpin     usb_cfg, #USB_DM

              ' Enable USB pair
              dirh      #USB_DM
              dirh      #USB_DP

              ' Monitor for USB events
.loop
              testp     #USB_DM wc              ' Check IN flag
        if_c  call      #handle_usb_event

              jmp       #.loop

handle_usb_event
              rdpin     usb_data, #USB_DM       ' Read USB data/status
              ' Process USB event...
              ret

usb_mode      long      P_USB_PAIR | P_OE
usb_cfg       long      $4000 | ($10000 * 12 / 200)  ' device FS @ 200MHz
usb_data      res       1
```


## 19.8 Hardware Considerations

### External Components

USB host mode requires:

- 5V power supply for VBUS
- Current limiting for protection

The 15 kΩ pull-downs a host needs on D+ and D- are built into the smart pins and act in host IDLE. No external ones are fitted.

**Where the 5V comes from on a P2 Edge board.** The Edge breakout boards do carry 5V to the I/O headers, which is worth being precise about because it is easy to read as the P2 supplying it. It is not: each 8-pin accessory header provides two grounds, a Vxx pin carrying 3.3V from that group's LDO regulator, and *optionally* 5V passed **straight through from the board's power jack**. Two consequences for a host design:

- **Two headers have no 5V routed at all — P24–P31 and P56–P63.** A host built on a pin pair in either of those banks must take VBUS from elsewhere on the board.
- **The header 5V is the input supply, not a port rail.** It arrives unregulated by the board and with no current limit, so the current limiting listed above remains the design's responsibility.

*(P2 Edge Mini Breakout Board #64019, P2 Edge Breakout Board #64029, and P2 Edge Module Breadboard #64020 product guides. On the Breadboard the header 5V is additionally gated by the ACC ON/OFF shunt.)*

USB device mode requires neither resistors nor level shifting on D+/D-:

- The 1.5 kΩ pull-up on D+ (Full Speed) or D- (Low Speed) is built in, and D[14] of the WXPIN value selects which pin gets it
- The P2's I/O is 3.3V, which matches USB low/full-speed signaling (only VBUS is 5V)

### Pin Selection

Choose USB pins based on:

- Physical proximity to USB connector
- Trace length matching for differential pair
- Isolation from noisy digital signals


## 19.9 Limitations

### What P2 USB Cannot Do

- USB 2.0 High Speed (480 Mbps)
- USB 3.x SuperSpeed
- Isochronous transfers with guaranteed timing (challenging)

### Clock Requirements

The baud field is a 16-bit fraction of `clkfreq` with its top two bits forced to zero, so the bit rate must stay below `clkfreq`/4 — full speed (12 Mbps) therefore needs a clock above 48 MHz. That ceiling is the only sysclk dependency the P2 documentation states; how much *more* clock reliable full-speed signaling wants is not published. See §19.4.

### Software Requirements

Implementing USB requires:

- Precise timing for packet handling
- State machine for USB protocol
- Buffer management for endpoints
- Error handling and recovery

**Development time:** Expect weeks to months for a robust USB implementation.


## 19.10 Quick Reference

### Mode Constant

| Constant | Value | Description |
|----------|-------|-------------|
| P_USB_PAIR | %11011 | USB differential pair mode |

### Pin Requirements

- Even/odd consecutive pins
- Even pin = DM (D-)
- Odd pin = DP (D+)
- Both pins must be enabled (DIRH)

### Configuration Pattern

```spin2
both := even_pin ADDPINS 1                ' DM and DP
PINFLOAT(both)
WRPIN(both, P_USB_PAIR | P_OE)            ' Identical D data
' Device, full-speed: lower pin only
WXPIN(even_pin, $4000 | ((12_000_000 FRAC clkfreq) >> 16))
PINHIGH(both)                             ' Enable DM and DP
```

### Key Points

- Smart pin handles physical layer signaling
- Software must implement full USB protocol stack
- Use existing libraries when possible
- WXPIN goes to the lower pin, WYPIN to both pins
- The USB signaling resistors are built in
- Supports USB 1.1 Full Speed and Low Speed only
- Bit rate must stay below `clkfreq`/4 — full speed needs a clock above 48 MHz (§19.4)
- OUT signals are overridden by USB mode
- Limited official documentation - community resources essential

```{=latex}
\enlargethispage{3\baselineskip}
```

### Resources

- Parallax P2 Forums: forums.parallax.com
- Parallax OBEX: obex.parallax.com
- USB Specification: usb.org
- P2 USB implementation examples from community members


*This chapter covered the USB smart pin mode. For a complete mode reference, see Appendix F.*


# Part V: Appendices

# Appendix A: Intent Index

This appendix provides task-oriented navigation. Find the task to accomplish, then follow the reference to the appropriate chapter and mode.

## Generate Signals

*Producing output — clocks, frequencies, PWM, analog, and serial.*

| I want to… | Go to | Primary mode | Also consider |
|------------|-------|--------------|---------------|
| Generate a clock signal | [Ch 7](#ch7) | `P_TRANSITION` (%00101) | `P_NCO_FREQ` |
| Generate a fixed frequency | [Ch 8](#ch8) | `P_NCO_FREQ` (%00110) | `P_TRANSITION` |
| Generate PWM (motor control) | [Ch 9](#ch9) | `P_PWM_SAWTOOTH` (%01001) | `P_PWM_SMPS` |
| Generate PWM (LED dimming) | [Ch 9](#ch9) | `P_PWM_TRIANGLE` (%01000) | `P_NCO_DUTY` |
| Generate audio tones | [Ch 8](#ch8) | `P_NCO_FREQ` (%00110) | DAC modes |
| Generate arbitrary waveforms | [Ch 10](#ch10) | `P_DAC_DITHER_RND` / `P_DAC_DITHER_PWM` | NCO + lookup table |
| Output analog voltage | [Ch 10](#ch10) | `P_DAC_990R_3V` (8-bit) | `P_DAC_DITHER_RND` (16-bit) |
| Transmit serial — UART | [Ch 11](#ch11) | `P_ASYNC_TX` (%11110) | `P_INVERT_OUT` (RS-232) |
| Transmit serial — SPI | [Ch 11](#ch11) | `P_SYNC_TX` (%11100) | clock polarity/phase |
| Generate precise pulses | [Ch 7](#ch7) | `P_PULSE` (%00100) | NCO modes |

## Measure Signals

*Reading signal characteristics — width, frequency, period, counts, analog.*

| I want to… | Go to | Primary mode | Also consider |
|---|---|---|---|
| Measure pulse width | [Ch 13](#ch13) | `P_HIGH_TICKS` (%10001) | `P_STATE_TICKS` (%10000) for both states |
| Measure signal frequency | [Ch 15](#ch15) | `P_COUNTER_PERIODS` (%10111), 1-s gate | `P_PERIODS_TICKS` |
| Measure signal period | [Ch 15](#ch15) | `P_PERIODS_TICKS` (%10011) | `P_COUNTER_TICKS` |
| Measure duty cycle | [Ch 15](#ch15) | `P_PERIODS_TICKS` + `P_PERIODS_HIGHS` | `P_COUNTER_TICKS` + `P_COUNTER_HIGHS` |
| Measure time between events | [Ch 13](#ch13) | `P_EVENTS_TICKS` (%10010) | timeout detection |
| Count events | [Ch 14](#ch14) | `P_COUNT_RISES` / `P_COUNT_HIGHS` | `P_QUADRATURE` (bidirectional) |
| Measure analog voltage (ADC) | [Ch 16](#ch16) | `P_ADC` (%11000), SINC2 | gain `P_ADC_1X`…`P_ADC_100X` |
| Receive serial — UART | [Ch 17](#ch17) | `P_ASYNC_RX` (%11111) | `P_INVERT_A` (RS-232 still inverted) |
| Receive serial — SPI | [Ch 17](#ch17) | `P_SYNC_RX` (%11101) | clock routing `P_PLUS1_B` |

## Control Outputs

*Driving actuators and indicators.*

| I want to… | Go to | Primary mode | Also consider |
|---|---|---|---|
| Turn a pin on or off | [Ch 6](#ch6) | `PINHIGH` / `PINLOW` / `PINTOGGLE` | `PINWRITE` (value-based) |
| Control LED brightness | [Ch 9](#ch9) | `P_PWM_TRIANGLE` | `P_NCO_DUTY` |
| Control motor speed | [Ch 9](#ch9) | `P_PWM_SAWTOOTH` | `P_PWM_SMPS` (H-bridge) |
| Control servo position | [Ch 9](#ch9) | `P_PWM_SAWTOOTH` at 50 Hz | pulses timed by a cog |
| Output fine analog levels | [Ch 10](#ch10) | `P_DAC_DITHER_PWM` | external DAC |

## Read Inputs

*Sensing the outside world.*

| I want to… | Go to | Primary mode | Also consider |
|---|---|---|---|
| Read a button or switch | [Ch 12](#ch12) | `PINREAD` + pull-up (`P_HIGH_15K`) | `P_SCHMITT_A` for noisy signals |
| Read a digital sensor | [Ch 12](#ch12) | `TESTP` (fast flag read) | input conditioning options |
| Read a rotary encoder | [Ch 14](#ch14) | `P_QUADRATURE` (%01011) | velocity from position deltas |
| Read an analog sensor | [Ch 16](#ch16) | `P_ADC` + gain | averaging for noise |
| Read multiple pins at once | [Ch 12](#ch12) | `INA` / `INB` registers | `PINREAD` with `ADDPINS` |

## Communicate

*Talking to other devices — UART, SPI, I²C, USB.*

| I want to… | Go to | Primary mode | Also consider |
|---|---|---|---|
| UART / RS-232 | [Ch 11](#ch11) & [Ch 17](#ch17) | `P_ASYNC_TX` + `P_ASYNC_RX` | `P_INVERT_A` / `P_INVERT_OUT` |
| Be an SPI master | [Ch 11](#ch11) & [Ch 17](#ch17) | `P_SYNC_TX` + separate clock pin | NCO for clock generation |
| Be an SPI slave | [Ch 17](#ch17) | `P_SYNC_RX` (%11101) + clock routing | receiver restart at each chip select |
| Implement I²C | [Ch 6](#ch6) | open-drain | existing I²C library |
| Use USB | [Ch 19](#ch19) | `P_USB_PAIR` (%11011), even/odd pair | existing USB library (recommended) |

## Coordinate and Synchronize

*Timing, events, and inter-cog coordination.*

| I want to… | Go to | Primary mode | Also consider |
|---|---|---|---|
| Synchronize multiple pin outputs | [Ch 5](#ch5) | multi-pin patterns (§5.3) | `SETSE1` / `WAITSE1` events (§5.1) |
| Share data between Cogs | [Ch 18](#ch18) | `P_REPOSITORY` (%00001, non-DAC) | `RQPIN` for non-blocking reads |
| Precise timing control | [Ch 1](#ch1) | 3-clock output/input latency (§1.2) | `TESTP` for 2-clock input path |
| Generate synchronized waveforms | [Ch 8](#ch8) | multiple NCO pins, related freqs | common base period for phase |

## Quick Mode Lookup

| Mode | Constant | Primary Use |
|------|----------|-------------|
| %00001 | P_REPOSITORY / P_DAC_NOISE | Inter-Cog data / Noise |
| %00010 | P_DAC_DITHER_RND | 16-bit DAC (random dither) |
| %00011 | P_DAC_DITHER_PWM | 16-bit DAC (PWM dither) |
| %00100 | P_PULSE | Pulse generation |
| %00101 | P_TRANSITION | Clock/transition output |
| %00110 | P_NCO_FREQ | Frequency synthesis |
| %00111 | P_NCO_DUTY | Duty cycle control |
| %01000 | P_PWM_TRIANGLE | Triangle PWM |
| %01001 | P_PWM_SAWTOOTH | Sawtooth PWM |
| %01010 | P_PWM_SMPS | SMPS PWM |
| %01011 | P_QUADRATURE | Quadrature encoder |
| %01100 | P_REG_UP | Count A-rises while B is high |
| %01101 | P_REG_UP_DOWN | Count A-rises up or down by B |
| %01110 | P_COUNT_RISES | Count A-rises |
| %01111 | P_COUNT_HIGHS | Count A-high clocks |
| %10000 | P_STATE_TICKS | Measure both states |
| %10001 | P_HIGH_TICKS | Measure high time |
| %10010 | P_EVENTS_TICKS | Event timing/timeout |
| %10011 | P_PERIODS_TICKS | Measure X periods |
| %10100 | P_PERIODS_HIGHS | Sum highs in X periods |
| %10101 | P_COUNTER_TICKS | Time in X-clock window |
| %10110 | P_COUNTER_HIGHS | Highs in X-clock window |
| %10111 | P_COUNTER_PERIODS | Count periods in X clocks |
| %11000 | P_ADC | Internal clock ADC |
| %11001 | P_ADC_EXT | External clock ADC |
| %11010 | P_ADC_SCOPE | Triggered scope ADC |
| %11011 | P_USB_PAIR | USB differential pair |
| %11100 | P_SYNC_TX | Synchronous serial TX |
| %11101 | P_SYNC_RX | Synchronous serial RX |
| %11110 | P_ASYNC_TX | Asynchronous serial TX |
| %11111 | P_ASYNC_RX | Asynchronous serial RX |


*For detailed mode descriptions, see the relevant chapter. For P_ constant values, see Appendix B.*

# Appendix B: P_ Constants Quick Reference

This appendix provides a complete reference for all P_ constants used in smart pin configuration.


## How to Use P_ Constants

Constants are combined using the OR operator to build a complete WRPIN configuration:

```spin2
mode := P_ASYNC_TX | P_OE | P_INVERT_OUT
WRPIN(pin, mode)
```

**Structure of a P_ constant value:**

```{=latex}
\DiagPConstFields
```


## Smart Pin Modes (pick one)

| Constant | Value | Mode | Description | Chapter |
|----------|-------|------|-------------|---------|
| P_NORMAL | %00000 | Default | Normal mode (not smart pin) | 2 |
| P_REPOSITORY | %00001 | Non-DAC | Long repository | 18 |
| P_DAC_NOISE | %00001 | DAC | DAC noise output | 18 |
| P_DAC_DITHER_RND | %00010 | DAC | 16-bit random dither DAC | 10 |
| P_DAC_DITHER_PWM | %00011 | DAC | 16-bit PWM dither DAC | 10 |
| P_PULSE | %00100 | - | Pulse/cycle output | 7 |
| P_TRANSITION | %00101 | - | Transition output | 7 |
| P_NCO_FREQ | %00110 | - | NCO frequency output | 8 |
| P_NCO_DUTY | %00111 | - | NCO duty output | 8 |
| P_PWM_TRIANGLE | %01000 | - | PWM triangle | 9 |
| P_PWM_SAWTOOTH | %01001 | - | PWM sawtooth | 9 |
| P_PWM_SMPS | %01010 | - | PWM SMPS I/O | 9 |
| P_QUADRATURE | %01011 | - | Quadrature encoder | 14 |
| P_REG_UP | %01100 | - | Inc on A-rise when B-high | 14 |
| P_REG_UP_DOWN | %01101 | - | Inc/dec counter | 14 |
| P_COUNT_RISES | %01110 | - | Count A-rises | 14 |
| P_COUNT_HIGHS | %01111 | - | Count A-highs | 14 |
| P_STATE_TICKS | %10000 | - | Time A-low and A-high | 13 |
| P_HIGH_TICKS | %10001 | - | Time A-high states | 13 |
| P_EVENTS_TICKS | %10010 | - | Time X events / timeout | 13 |
| P_PERIODS_TICKS | %10011 | - | Measure X periods | 15 |
| P_PERIODS_HIGHS | %10100 | - | Sum highs in X periods | 15 |
| P_COUNTER_TICKS | %10101 | - | Time in X-clock window | 15 |
| P_COUNTER_HIGHS | %10110 | - | Highs in X-clock window | 15 |
| P_COUNTER_PERIODS | %10111 | - | Count periods in X clocks | 15 |
| P_ADC | %11000 | - | ADC internal clock | 16 |
| P_ADC_EXT | %11001 | - | ADC external clock | 16 |
| P_ADC_SCOPE | %11010 | - | ADC scope with trigger | 16 |
| P_USB_PAIR | %11011 | - | USB differential pair | 19 |
| P_SYNC_TX | %11100 | - | Synchronous serial TX | 11 |
| P_SYNC_RX | %11101 | - | Synchronous serial RX | 17 |
| P_ASYNC_TX | %11110 | - | Asynchronous serial TX | 11 |
| P_ASYNC_RX | %11111 | - | Asynchronous serial RX | 17 |


## A Input Polarity & Selection (pick one each)

Two independent fields in bits [31:28]: the polarity bit (bit 31) combines with any selection (bits [30:28]) — e.g. `P_INVERT_A | P_PLUS1_A`.

### A Input Polarity (pick one)

| Constant | Bit 31 | Description |
|----------|--------|-------------|
| P_TRUE_A | %0 | True A input (default) |
| P_INVERT_A | %1 | Invert A input |

### A Input Selection (pick one)

| Constant | Bits [30:28] | Description |
|----------|--------------|-------------|
| P_LOCAL_A | %000 | Select local pin for A (default) |
| P_PLUS1_A | %001 | Select pin+1 for A |
| P_PLUS2_A | %010 | Select pin+2 for A |
| P_PLUS3_A | %011 | Select pin+3 for A |
| P_OUTBIT_A | %100 | Select OUT bit for A |
| P_MINUS3_A | %101 | Select pin-3 for A |
| P_MINUS2_A | %110 | Select pin-2 for A |
| P_MINUS1_A | %111 | Select pin-1 for A |


## B Input Polarity & Selection (pick one each)

Two independent fields in bits [27:24]: the polarity bit (bit 27) combines with any selection (bits [26:24]) — e.g. `P_INVERT_B | P_PLUS1_B`.

### B Input Polarity (pick one)

| Constant | Bit 27 | Description |
|----------|--------|-------------|
| P_TRUE_B | %0 | True B input (default) |
| P_INVERT_B | %1 | Invert B input |

### B Input Selection (pick one)

| Constant | Bits [26:24] | Description |
|----------|--------------|-------------|
| P_LOCAL_B | %000 | Select local pin for B (default) |
| P_PLUS1_B | %001 | Select pin+1 for B |
| P_PLUS2_B | %010 | Select pin+2 for B |
| P_PLUS3_B | %011 | Select pin+3 for B |
| P_OUTBIT_B | %100 | Select OUT bit for B |
| P_MINUS3_B | %101 | Select pin-3 for B |
| P_MINUS2_B | %110 | Select pin-2 for B |
| P_MINUS1_B | %111 | Select pin-1 for B |


## A/B Input Logic (pick one)

| Constant | Bits [23:21] | Description |
|----------|--------------|-------------|
| P_PASS_AB | %000 | Pass A, B unchanged (default) |
| P_AND_AB | %001 | A AND B, B |
| P_OR_AB | %010 | A OR B, B |
| P_XOR_AB | %011 | A XOR B, B |
| P_FILT0_AB | %100 | FILT0 settings for A, B |
| P_FILT1_AB | %101 | FILT1 settings for A, B |
| P_FILT2_AB | %110 | FILT2 settings for A, B |
| P_FILT3_AB | %111 | FILT3 settings for A, B |


## Input Conditioning Modes (pick one)

### Logic/Schmitt/Comparator Modes

| Constant | Description | Chapter |
|----------|-------------|---------|
| P_LOGIC_A | Logic level A to IN, output OUT (default) | 12 |
| P_LOGIC_A_FB | Logic level A to IN, output feedback | 12 |
| P_LOGIC_B_FB | Logic level B to IN, output feedback | 12 |
| P_SCHMITT_A | Schmitt trigger A to IN, output OUT | 12 |
| P_SCHMITT_A_FB | Schmitt trigger A to IN, output feedback | 2 |
| P_SCHMITT_B_FB | Schmitt trigger B to IN, output feedback | 2 |
| P_COMPARE_AB | A > B to IN, output OUT | 2 |
| P_COMPARE_AB_FB | A > B to IN, output feedback | 2 |

### Level Comparison Modes

| Constant | Description | Chapter |
|----------|-------------|---------|
| P_LEVEL_A | A > Level to IN, output OUT | 12 |
| P_LEVEL_A_FBN | A > Level to IN, negative feedback | 2 |
| P_LEVEL_B_FBP | B > Level to IN, positive feedback | 2 |
| P_LEVEL_B_FBN | B > Level to IN, negative feedback | 2 |


## ADC Input Modes (pick one)

| Constant | Gain | Input Range | Description |
|----------|------|-------------|-------------|
| P_ADC_GIO | - | - | Internal ground reference (calibration source) |
| P_ADC_VIO | - | - | Internal supply reference (calibration source) |
| P_ADC_FLOAT | - | - | ADC input floating: reads the ADC's bias point, not the pin |
| P_ADC_1X | 1x | 0-3.3V | Unity gain, full rail |
| P_ADC_3X | 3.16x | ~0.9-2.4V | Gain, centered on ~VIO/2 (measured) |
| P_ADC_10X | 10x | ~1.4-1.9V | Gain, centered on ~VIO/2 (measured) |
| P_ADC_30X | 31.6x | ~1.57-1.71V | Gain, centered on ~VIO/2 (measured) |
| P_ADC_100X | 100x | ~1.61-1.66V | Gain, centered on ~VIO/2 (measured) |

> Gain-mode windows are **centered on ~VIO/2 (mid-supply)** — measured on P2 hardware (representative single sample; vary part-to-part and with VIO/temperature). GIO/VIO are calibration references and FLOAT is a bias-point reading; none of the three is a signal input. See Chapter 16, §16.2.


## DAC Output Modes (pick one)

| Constant | Resistance | Voltage | Description |
|----------|------------|---------|-------------|
| P_DAC_990R_3V | 990 Ω | 3.3V peak | Standard DAC |
| P_DAC_600R_2V | 600 Ω | 2.0V peak | Lower impedance |
| P_DAC_124R_3V | 124 Ω | 3.3V peak | Low impedance |
| P_DAC_75R_2V | 75 Ω | 2.0V peak | Lowest impedance |


## Sync/Async I/O (pick one)

| Constant | Description |
|----------|-------------|
| P_ASYNC_IO | Asynchronous I/O (default) |
| P_SYNC_IO | Synchronous I/O |


## IN/OUT Polarity (pick one each)

### IN Polarity

| Constant | Description |
|----------|-------------|
| P_TRUE_IN | True IN bit (default) |
| P_INVERT_IN | Invert IN bit |

### Output Polarity

| Constant | Description |
|----------|-------------|
| P_TRUE_OUTPUT | True output (default) |
| P_TRUE_OUT | Alias for P_TRUE_OUTPUT |
| P_INVERT_OUTPUT | Inverted output |
| P_INVERT_OUT | Alias for P_INVERT_OUTPUT |


## Drive Strength - High (pick one)

These are drive strengths, not switchable resistors: each acts only while `DIR = 1`, and the pull-up rungs additionally need `OUT = 1` to select the high side. See Chapter 2, *Drive Strength*.

| Constant | Drive | Description |
|----------|-------|-------------|
| P_HIGH_FAST | 30mA | Fast drive high (default) |
| P_HIGH_1K5 | 1.5k Ω | Resistive pull-up |
| P_HIGH_15K | 15k Ω | Weak pull-up |
| P_HIGH_150K | 150k Ω | Very weak pull-up |
| P_HIGH_1MA | 1mA | Current source |
| P_HIGH_100UA | 100uA | Weak current source |
| P_HIGH_10UA | 10uA | Very weak current source |
| P_HIGH_FLOAT | - | Float high (tri-state) |


## Drive Strength - Low (pick one)

| Constant | Drive | Description |
|----------|-------|-------------|
| P_LOW_FAST | 30mA | Fast drive low (default) |
| P_LOW_1K5 | 1.5k Ω | Resistive pull-down |
| P_LOW_15K | 15k Ω | Weak pull-down |
| P_LOW_150K | 150k Ω | Very weak pull-down |
| P_LOW_1MA | 1mA | Current sink |
| P_LOW_100UA | 100uA | Weak current sink |
| P_LOW_10UA | 10uA | Very weak current sink |
| P_LOW_FLOAT | - | Float low (tri-state) |


## TT Bits / DIR-OUT Control (pick one)

| Constant | TT Value | Description |
|----------|----------|-------------|
| P_TT_00 | %00 | Default TT setting |
| P_TT_01 | %01 | TT = 01 |
| P_TT_10 | %10 | TT = 10 |
| P_TT_11 | %11 | TT = 11 |
| P_OE | %01 | Enable output in smart pin mode |
| P_CHANNEL | %01 | Enable DAC channel (non-smart pin) |
| P_BITDAC | %10 | Enable BITDAC (non-smart pin) |


## Common Combinations

### UART Transmit
```spin2
P_ASYNC_TX | P_OE                              ' Basic UART TX
P_ASYNC_TX | P_OE | P_INVERT_OUT               ' RS-232 TX (inverted)
```

### UART Receive
```spin2
P_ASYNC_RX                                     ' Basic UART RX
P_ASYNC_RX | P_INVERT_A                        ' RS-232 RX (inverted)
```

### SPI Master TX
```spin2
P_SYNC_TX | P_OE | P_PLUS1_B           ' SPI data out, clock on next pin
```

### SPI Slave RX
```spin2
P_SYNC_RX | P_PLUS1_B                  ' SPI data in, clock from next pin
```

### PWM Output
```spin2
P_PWM_SAWTOOTH | P_OE                          ' Standard PWM
P_PWM_TRIANGLE | P_OE                          ' Triangle PWM
```

### DAC Output
```spin2
P_DAC_DITHER_RND | P_DAC_124R_3V | P_OE        ' 16-bit dithered DAC
P_DAC_990R_3V | level << 8                     ' Basic 8-bit DAC, 0 to 255
' then PINLOW(pin): DIR=1 enables the output. No P_OE here: with the
' smart pin off, that bit selects a cog DAC channel instead of the level
```

### ADC Input
```spin2
P_ADC_1X | P_ADC                               ' Pin voltage, 0 V to VIO
P_ADC_10X | P_ADC                              ' 10x gain ADC
P_ADC_GIO | P_ADC                              ' Ground calibration reading
```

### Button Input with Pull-up
```spin2
P_SCHMITT_A | P_HIGH_15K                  ' Schmitt trigger + 15k pull-up
' then PINHIGH(pin): DIR=1, OUT=1 makes the pull live
```

### Open-Drain Output
```spin2
P_HIGH_FLOAT | P_LOW_FAST                    ' Open-drain (for I2C, etc.)
```


*For mode-specific usage, see the relevant chapter. For task-based lookup, see Appendix A.*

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

# Appendix D: Mode Comparison Charts

This appendix provides comparison matrices to help select the appropriate smart pin mode for the application.

## Output Mode Comparison

### All Output Modes at a Glance

| Mode | Constant | Freq Range | Resolution | Duty Control | Continuous | Primary Use |
|------|----------|------------|------------|--------------|------------|-------------|
| Digital | - | DC only | 1-bit | N/A | Yes | On/off control |
| Pulse | P_PULSE | DC to MHz | 16-bit timing | Fixed per pulse | One-shot | Single pulses, triggers |
| Transition | P_TRANSITION | DC to 100 MHz | 16-bit period | 50% fixed | Counted | Clock generation |
| NCO Freq | P_NCO_FREQ | 0.05 Hz to 100 MHz | 32-bit | 50% fixed | Yes | Frequency synthesis |
| NCO Duty | P_NCO_DUTY | 0.05 Hz to 100 MHz | 32-bit | Variable | Yes | Variable duty waves |
| PWM Triangle | P_PWM_TRIANGLE | 1 Hz to 390 kHz | 16-bit | Full range | Yes | Motor, LED dimming |
| PWM Sawtooth | P_PWM_SAWTOOTH | 1 Hz to 780 kHz | 16-bit | Full range | Yes | Motor, audio |
| PWM SMPS | P_PWM_SMPS | Variable | 16-bit | Feedback | Auto | Power supply |
| DAC 8-bit | P_DAC_xxx | DC | 8-bit | N/A | Yes | Voltage reference |
| DAC 16-bit | P_DAC_DITHER_* | DC to audio | 16-bit | N/A | Yes | Audio, fine levels |
| DAC noise | P_DAC_NOISE | N/A | 8-bit | N/A | Yes | Noise source |
| Sync TX | P_SYNC_TX | Clock rate | 1-32 bits | N/A | Clocked | SPI master |
| Async TX | P_ASYNC_TX | 3,052 baud (at 200 MHz) to 1M+ baud | 1-32 bits | N/A | Per-byte | UART |

## Input Mode Comparison

### All Input Modes at a Glance

| Mode | Constant | Measurement | Resolution | Speed | Runs Alone | Complexity | Primary Use |
|------|----------|-------------|------------|-------|------------|------------|-------------|
| Digital | - | Logic state | 1-bit | Instant | No | Low | Button, sensor |
| State Ticks | P_STATE_TICKS | High/low time | 1 clock | Every edge | Yes | Low | PWM analysis |
| High Ticks | P_HIGH_TICKS | Pulse width | 1 clock | Per pulse | Yes | Low | Servo, pulse |
| Events Ticks | P_EVENTS_TICKS | N events / timeout | 1 clock | Configurable | Yes | Medium | Frequency, watchdog |
| Quadrature | P_QUADRATURE | Position/velocity | 4x encoder | Every edge | Yes | Low | Encoder |
| Count Gated | P_REG_UP | Gated A-rise edges | 32-bit | Configurable | Yes | Low | Freq counter |
| Count Up/Down | P_REG_UP_DOWN | Up/down by B direction | 32-bit | Configurable | Yes | Low | Step/direction |
| Count Edges | P_COUNT_RISES | Edge/rise count | 32-bit | Configurable | Yes | Low | Event counter |
| High Clocks | P_COUNT_HIGHS | High time sum | 32-bit | Configurable | Yes | Low | Duty cycle |
| Periods Ticks | P_PERIODS_TICKS | N period time | 1 clock | N periods | Yes | Medium | Precision freq |
| Periods Highs | P_PERIODS_HIGHS | N period high | 1 clock | N periods | Yes | Medium | Duty cycle |
| Counter Ticks | P_COUNTER_TICKS | Time in window | 1 clock | Time window | Yes | Medium | Freq measurement |
| Counter Highs | P_COUNTER_HIGHS | High time in window | 1 clock | Time window | Yes | Medium | Duty in window |
| Counter Periods | P_COUNTER_PERIODS | Periods in window | 1 period | Time window | Yes | Low | Freq counter |
| ADC | P_ADC | Voltage | 8-14 bits | kHz to MHz | Yes | Medium | Analog sensor |
| ADC External | P_ADC_EXT | External bitstream | As P_ADC | External clock | Yes | Medium | External delta-sigma ADC |
| ADC Scope | P_ADC_SCOPE | Voltage with trigger | 8 bits | Every clock | Yes | High | Oscilloscope |
| Sync RX | P_SYNC_RX | Serial data | 1-32 bits | Clock rate | Yes | Medium | SPI slave |
| Async RX | P_ASYNC_RX | Serial data | 1-32 bits | Baud rate | Yes | Low | UART |

## Frequency Generation Comparison

### When to Use Each Mode

| Application | Best Mode | Why |
|-------------|-----------|-----|
| Fixed frequency clock | P_TRANSITION or P_NCO_FREQ | Clean 50% duty, precise frequency |
| Variable frequency | P_NCO_FREQ | 32-bit resolution, instant updates |
| Audio tone | P_NCO_FREQ | Sub-Hz resolution for musical notes |
| Motor PWM | P_PWM_SAWTOOTH | Fast switching, full duty range |
| LED dimming | P_PWM_TRIANGLE | Smooth transitions, no flicker |
| Servo control | P_PWM_SAWTOOTH | 1 µs base and 20,000-count frame give 50 Hz |
| Analog waveform | P_DAC_DITHER_PWM | True analog output, 16-bit |
| SMPS control | P_PWM_SMPS | Built-in voltage/current feedback |

### Frequency Range by Mode

| Mode | Minimum | Maximum | Resolution |
|------|---------|---------|------------|
| P_NCO_FREQ | 0.05 Hz | 100 MHz | 0.05 Hz (32-bit) |
| P_TRANSITION | DC | 100 MHz | 1 clock |
| P_PWM_TRIANGLE | ~1 Hz | 390 kHz | 1/frame |
| P_PWM_SAWTOOTH | ~1 Hz | 780 kHz | 1/frame |
| P_PULSE | Single | MHz | 1 clock |

### Duty Cycle Capability

| Mode | Duty Range | Control Method |
|------|------------|----------------|
| P_NCO_FREQ | 50% fixed | None |
| P_NCO_DUTY | 0-100% | Y value |
| P_PWM_TRIANGLE | 0-100% | Y / frame |
| P_PWM_SAWTOOTH | 0-100% | Y / frame |
| P_TRANSITION | 50% fixed | None |
| P_PULSE | Pulse width | Explicit clocks |

## Counting Mode Comparison

### Choosing the Right Counter

| Scenario | Best Mode | Configuration |
|----------|-----------|---------------|
| Simple event count | P_COUNT_RISES | X=0, Y=0 |
| Gated frequency counter | P_REG_UP | X=gate_period |
| Step/direction motor | P_REG_UP_DOWN | X=0 |
| Up/down buttons | P_COUNT_RISES | X=0, Y=1 |
| Rotary encoder | P_QUADRATURE | X=0 (position) |
| Encoder velocity | P_QUADRATURE | X=period |
| PWM duty integration | P_COUNT_HIGHS | X=period, Y=0 |
| Differential timing | P_COUNT_HIGHS | X=period, Y=1 |

### Counter Features Matrix

| Mode | A-Input | B-Input | Direction | Gating | Signed |
|------|---------|---------|-----------|--------|--------|
| P_COUNT_RISES | Count | Down (Y=1) | Y[0] | No | Yes |
| P_REG_UP | Count | Gate | No | Yes | No |
| P_REG_UP_DOWN | Count | Direction | B level | No | Yes |
| P_COUNT_HIGHS | Time | Time (Y=1) | Y[0] | Level | Yes |
| P_QUADRATURE | Phase A | Phase B | Automatic | No | Yes |

## Period/Frequency Measurement Comparison

### Mode Selection Guide

| Need | Best Mode | Why |
|------|-----------|-----|
| Simple frequency count | P_COUNTER_PERIODS | Reads about Hz with 1s gate |
| Precise period | P_PERIODS_TICKS | Clock-accurate over N periods |
| Unknown frequency | P_COUNTER_PERIODS | Time-windowed, consistent rate |
| Duty cycle | P_PERIODS_HIGHS *and* P_PERIODS_TICKS, on two pins | Two separate measurements — the modes are mutually exclusive |
| RPM measurement | P_PERIODS_TICKS | Times whole turns; a 100 ms count moves in steps of 600 RPM ÷ pulses per turn |
| Oscillator calibration | P_PERIODS_TICKS | Many periods for ppm accuracy |

### Measurement Resolution

| Mode | What's Measured | Resolution | Precision Improves With |
|------|-----------------|------------|------------------------|
| P_PERIODS_TICKS | Time for X periods | ±1 clock | More periods |
| P_PERIODS_HIGHS | High time for X periods | ±1 clock | More periods |
| P_COUNTER_TICKS | Period time in window | ±1 clock | Longer window |
| P_COUNTER_HIGHS | High time in window | ±1 clock | Longer window |
| P_COUNTER_PERIODS | Periods in window | ±1 period | Longer window |

## Serial Mode Comparison

### Transmit Modes

| Aspect | P_ASYNC_TX (UART) | P_SYNC_TX (SPI) |
|--------|-------------------|-----------------|
| Clock | Implicit (baud) | Explicit (B-input) |
| Framing | Start/stop bits | None |
| Pins | 1 (TX) | 2 (Data + Clock) |
| Bits per frame | 1-32 + start/stop | 1-32 |
| Update rate | Baud / (bits + 2) | Clock / bits |
| Double buffered | Yes | Yes |
| Best for | Point-to-point | Bus, shift registers |

### Receive Modes

| Aspect | P_ASYNC_RX (UART) | P_SYNC_RX (SPI) |
|--------|-------------------|-----------------|
| Clock | Implicit (baud) | External (B-input) |
| Framing | Auto-detects start | None |
| Pins | 1 (RX) | 1 (Data), clock from adjacent |
| Bits per frame | 1-32 | 1-32 |
| Clock routing | N/A | P_PLUS1_B etc. required |
| Data justification | Left (MSB at Z[31]) | Left (MSB at Z[31]) |
| Best for | RS-232, debug | SPI slave, shift in |

### Serial Speed Comparison

| Protocol | Max Speed | Typical Use |
|----------|-----------|-------------|
| UART 115200 | 115 kbps | Debug, GPS |
| UART 1 Mbps | 1 Mbps | Fast serial |
| SPI 1 MHz | 1 Mbps | Sensors |
| SPI 10 MHz | 10 Mbps | Flash, display |
| SPI 25 MHz | 25 Mbps | High-speed ADC |

## ADC Mode Comparison

### ADC Modes

| Mode | Clock | Triggering | Channels | Best For |
|------|-------|------------|----------|----------|
| P_ADC | Internal | Continuous | 1 | General sensors |
| P_ADC_EXT | External | B-input edge | 1 | External ADC chips |
| P_ADC_SCOPE | Internal | Hysteretic | 1 (4 through the SCOPE pipe) | Signal capture |

### Filter Modes (X[5:4])

| X[5:4] | Mode | Post-Processing | Resolution | Speed |
|--------|------|-----------------|------------|-------|
| %00 | SINC2 Sampling | None | 2-14 bits | Fast |
| %01 | SINC2 Filtering | Software diff | 4-14 bits* | Medium |
| %10 | SINC3 Filtering | Software 2x diff | 10-18 bits*† | Slow |
| %11 | Bitstream | Custom | 1 bit/clock | Fastest |

*Nominal resolution (the decimation word width), **not** measured ENOB — the effective resolution is lower and must be characterized on hardware (see Chapter 16). † The SINC3 figures apply to fast-changing signals; at DC, SINC3 is only slightly better than SINC2 at the same sample period.

### Gain Selection Guide

Gain modes increase ADC sensitivity *around the mid-supply bias point (~VIO/2)*, not up from ground — so they suit small signals already centered near mid-supply (for example, an AC signal coupled in through a capacitor to a pin biased there). A ground-referenced small signal (a thermocouple or strain gauge sitting near 0 V) must be level-shifted to mid-supply first, or measured with `P_ADC_1X` and the ratiometric reference method (Chapter 16, §16.3). Higher gain narrows the measurable window about mid-supply; the per-gain input windows measured on P2 hardware are in Chapter 16, §16.2. For a full-rail signal (a pot or a sensor that swings across the supply), use `P_ADC_1X`.

## DAC Mode Comparison

### Resistor Options

| Mode | Resistance | Voltage | Current | Best For |
|------|------------|---------|---------|----------|
| P_DAC_990R_3V | 990 Ω | 0-3.3V | ~3.3 mA | Op-amp input |
| P_DAC_600R_2V | 600 Ω | 0-2.0V | ~3.3 mA | Medium load |
| P_DAC_124R_3V | 124 Ω | 0-3.3V | ~27 mA | LED, speaker |
| P_DAC_75R_2V | 75 Ω | 0-2.0V | ~27 mA | Coax cable |

### Dithering Comparison

| Aspect | P_DAC_DITHER_RND | P_DAC_DITHER_PWM |
|--------|------------------|------------------|
| Pattern | Random | Deterministic |
| Transitions | Many | Max 2 per 256 clk |
| Spectrum | White noise floor | Fclock/256 at -48dB |
| Dynamic range | Good | Better |
| Sample period | Any >= 1 | Multiple of 256 |
| Best for | Control signals | Audio |

## Quick Selection Trees

### "I need to generate a signal"

```{=latex}
\DiagSelectOutput
```

### "I need to measure a signal"

```{=latex}
\DiagSelectInput
```


*For P_ constant values, see Appendix B. For formulas, see Appendix C. For troubleshooting, see Appendix E.*

# Appendix E: Troubleshooting

This appendix provides problem/solution guidance for common smart pin issues organized by symptom.

## Pin Not Responding

### Symptom
Pin appears completely inactive. No output changes, no IN flag, no measurements.

### Likely Causes

1. **DIR not set** - Smart pin not enabled
2. **WRPIN not executed** - Mode not configured
3. **Wrong pin number** - Configuration applied to different pin
4. **Pin used by another cog** - Conflicting configurations

### Diagnostic Steps

1. Read pin state, in the cog that set the pin up (each cog has its own DIR and OUT registers):
```spin2
' P0 to P31
DEBUG("DIR: ", UDEC_((DIRA >> pin) & 1))
DEBUG("OUT: ", UDEC_((OUTA >> pin) & 1))

' P32 to P63
DEBUG("DIR: ", UDEC_((DIRB >> (pin - 32)) & 1))
DEBUG("OUT: ", UDEC_((OUTB >> (pin - 32)) & 1))
```

2. Verify mode was written:
```spin2
' Reset (DIR low) and reconfigure
PINFLOAT(pin)
WRPIN(pin, your_mode)
PINH(pin)
DEBUG("Mode applied")
```

### Solutions

**Enable the pin:**
```spin2
' After WRPIN, MUST set DIR
WRPIN(pin, P_NCO_FREQ | P_OE)
PINH(pin)                                ' THIS IS REQUIRED
```

**For output modes, also set output:**
```spin2
PINLOW(pin)                              ' Sets DIR=1, starts smart pin
' or
PINH(pin)                                ' Alternative
```

**Check for typos in pin number:**
```spin2
CON
  MY_PIN = 20                            ' Define constant

PUB setup(mode)
  ' Use constant, not magic numbers
  WRPIN(MY_PIN, mode)                    ' Correct
  PINH(MY_PIN)
```

## No Output Visible

### Symptom
Smart pin configured for output, but oscilloscope shows no signal or wrong level.

### Likely Causes

1. **P_OE not set** - Output enable missing
2. **Wrong drive strength** - Signal too weak
3. **Output routing mismatch** - Signal going elsewhere
4. **Hardware issue** - Shorted pin, wrong connection

### Diagnostic Steps

1. Check mode includes P_OE:
```spin2
mode := P_NCO_FREQ | P_OE                ' P_OE is REQUIRED for output
```

2. Test with maximum drive:
```spin2
mode := P_NCO_FREQ | P_OE | P_HIGH_FAST | P_LOW_FAST
```

3. Verify basic output works:
```spin2
' Test pin with simple on/off
PINHIGH(pin)
WAITMS(1000)
PINLOW(pin)
WAITMS(1000)
```

### Solutions

**Add P_OE to mode:**
```antipattern
' WRONG - no output
WRPIN(pin, P_PWM_SAWTOOTH)
```

```spin2
' CORRECT - output enabled
WRPIN(pin, P_PWM_SAWTOOTH | P_OE)
```

**Check inverted output:**
```spin2
' If signal appears inverted
mode := P_NCO_FREQ | P_OE | P_INVERT_OUTPUT
```

**For weak signals, increase drive:**
```spin2
' Default is P_HIGH_FAST | P_LOW_FAST
' For high-impedance loads, this should work
' For capacitive loads, ensure adequate drive
```

## Wrong Frequency or Timing

### Symptom
Output frequency or timing does not match expected value.

### Likely Causes

1. **sysclk assumption wrong** - Using wrong clock frequency
2. **Formula error** - Incorrect calculation
3. **Integer overflow** - Calculation exceeds 32 bits
4. **X register not set** - Default value being used

### Diagnostic Steps

1. Verify sysclk:
```spin2
DEBUG("sysclk: ", UDEC_(_clkfreq))
```

2. Check calculated values:
```spin2
y_val := frequency FRAC _clkfreq
DEBUG("Y value: ", UHEX_(y_val))
```

3. Verify X register was written:
```spin2
WXPIN(pin, x_value)
DEBUG("X written: ", UHEX_(x_value))
```

### Solutions

**Use correct sysclk:**
```spin2
CON
  _clkfreq = 200_000_000               ' Verify this matches actual clock

PUB calc_frequency(hz) : y_val
  y_val := hz FRAC _clkfreq
```

**Use the FRAC operator for NCO Y calculation:**
```spin2
' CORRECT - FRAC = (frequency * 2^32) / _clkfreq (32-bit)
' without manual 33-bit constant arithmetic.
y_val := frequency FRAC _clkfreq
```

Use `FRAC`, not a hand-rolled `frequency * $1_0000_0000 / _clkfreq` (the
`$1_0000_0000` literal exceeds the 32-bit constant range). See Chapter 8 for
how `FRAC` derives the NCO Y value.

**For NCO, remember X[15:0] affects frequency:**
```formula
' With X[15:0] = 1
frequency = Y * sysclk / 2^32

' With X[15:0] = 10
frequency = Y * sysclk / (10 * 2^32)
```

## Noisy or Unstable Signal

### Symptom
Input measurements fluctuate, outputs have jitter, counts are erratic.

### Likely Causes

1. **No input conditioning** - Raw input picking up noise
2. **Poor grounding** - Ground loops or high impedance
3. **Inadequate filtering** - High-frequency noise passing through
4. **Edge detection on slow signals** - Multiple triggers per transition

### Diagnostic Steps

1. Check input waveform on oscilloscope
2. Verify ground connections
3. Test with Schmitt trigger enabled

### Solutions

**Add Schmitt trigger:**
```antipattern
' WRONG - raw input
mode := P_COUNT_RISES
```

```spin2
' CORRECT - Schmitt trigger for clean edges
mode := P_COUNT_RISES | P_SCHMITT_A
```

**Add input filtering:**
```spin2
' For noisy signals, add filter
mode := P_HIGH_TICKS | P_SCHMITT_A | P_FILT1_AB
```

**Use higher sample count for averaging:**
```spin2
' Measure over more periods to average noise
WXPIN(pin, 1000)                         ' 1000 periods instead of 10
```

**For ADC, increase sample period:**
```spin2
' More samples = more filtering
WXPIN(adc_pin, %00_1001)                 ' 512 clocks instead of 128
```

## Serial Not Working

### Symptom
UART or SPI communication fails. No data received or garbled data.

### Likely Causes

1. **Baud rate mismatch** - TX and RX at different speeds
2. **Wrong polarity** - Signal inverted (RS-232 vs TTL)
3. **Bit count mismatch** - Wrong number of data bits
4. **Missing clock routing** - For sync modes

### Diagnostic Steps

1. Verify baud calculation:
```spin2
bit_period := _clkfreq / BAUD
DEBUG("Bit period: ", UDEC_(bit_period))
```

2. Check with loopback:
```spin2
' Connect TX to RX and verify echo
```

3. Use oscilloscope to measure actual baud rate

### Solutions

**Match TX and RX configuration:**
```spin2
' TRANSMIT
tx_x := (_clkfreq / BAUD) << 16 | 7      ' 8 data bits
WRPIN(TX_PIN, P_ASYNC_TX | P_OE)
WXPIN(TX_PIN, tx_x)

' RECEIVE - must match exactly
rx_x := (_clkfreq / BAUD) << 16 | 7      ' Same baud and bits
WRPIN(RX_PIN, P_ASYNC_RX)
WXPIN(RX_PIN, rx_x)
```

**For RS-232, add inversion:**
```spin2
' RS-232 uses inverted logic
WRPIN(TX_PIN, P_ASYNC_TX | P_OE | P_INVERT_OUTPUT)
WRPIN(RX_PIN, P_ASYNC_RX | P_INVERT_A)
```
This is for a signal that reaches the pins still inverted. Many RS-232 transceiver chips invert as they convert, and then neither constant is needed (Chapter 17, §17.7).

**For P_SYNC_TX/RX, add clock routing:**
```antipattern
' WRONG - no clock source specified
mode := P_SYNC_TX | P_OE
```

```spin2
' CORRECT - clock from adjacent pin
mode := P_SYNC_TX | P_OE | P_PLUS1_B     ' Clock from pin+1
```

## ADC Readings Wrong

### Symptom
ADC returns unexpected values, zero, or maximum.

### Likely Causes

1. **Wrong gain setting** - Signal outside input range
2. **Missing reference** - Floating input
3. **Wrong filter mode** - Post-processing not applied
4. **Sample period too short** - Not enough resolution

### Diagnostic Steps

1. Read raw ADC value:
```spin2
raw := RDPIN(adc_pin)
DEBUG("Raw ADC: ", UHEX_(raw))
```

2. Verify input is within range

3. Check for saturation (stuck at 0 or max)

### Solutions

**Match gain to signal level:**
```spin2
' For 0-3.3V signal
mode := P_ADC_1X | P_ADC

' For a 100 mV signal centered on mid-supply (about 1.64 V)
mode := P_ADC_30X | P_ADC
```
The gain modes read a window around mid-supply. A small signal near ground falls outside it, so it is biased to mid-supply first (Chapter 16, §16.2).

**Read the internal ground reference for calibration:**
```spin2
mode := P_ADC_GIO | P_ADC  ' Internal GIO ground node, for calibration
```
P_ADC_GIO routes the internal GIO ground node to the ADC, not the pin's
signal. It returns the number this pin gives for ground, which is not 0:
the low end of the calibration, as P_ADC_VIO gives the high end. To read an external single-ended
signal, select a gain range (P_ADC_1X | P_ADC, etc.) as shown above.

**For SINC2 filtering, compute difference:**
```spin2
' SINC2 filter mode requires difference, trimmed to 27 bits
REPEAT UNTIL PINREAD(adc_pin)
acc := RDPIN(adc_pin)
sample := (acc - last_acc) & $7FF_FFFF   ' THIS IS REQUIRED
last_acc := acc                          ' Keep between calls (VAR)
```
The first two samples after the start are not accurate; discard them. A right shift then leaves the sample bits (Chapter 16, §16.3).

**Increase sample period for more bits:**
```spin2
' 8-bit resolution
WXPIN(adc_pin, %00_0111)                 ' 128 clocks

' 12-bit resolution
WXPIN(adc_pin, %00_1011)                 ' 2048 clocks
```

## Encoder Counts Incorrect

### Symptom
Quadrature encoder reports wrong position or skips counts.

### Likely Causes

1. **A/B wiring swapped** - Direction reversed
2. **Noise causing false edges** - Missing conditioning
3. **B-input not routed** - Using wrong pin
4. **Speed too fast** - Missing transitions

### Diagnostic Steps

1. Verify count direction:
```spin2
' Rotate slowly, check count increases/decreases correctly
pos := RDPIN(enc_pin)
DEBUG("Position: ", SDEC_(pos))
```

2. Check for noise by holding still:
```spin2
' Stationary encoder should give stable count
```

### Solutions

**Route B-input correctly:**
```spin2
' Encoder A on pin 20, B on pin 21
mode := P_QUADRATURE | P_PLUS1_B         ' B from pin+1
WRPIN(20, mode)
```

**Add Schmitt trigger for noisy signals:**
```spin2
mode := P_QUADRATURE | P_PLUS1_B | P_SCHMITT_A
```

**If direction reversed, swap wiring or invert:**
```spin2
mode := P_QUADRATURE | P_PLUS1_B | P_INVERT_A
```

**For high-speed encoders, verify no missed edges:**
```spin2
' Maximum encoder speed depends on edge separation
' At 200 MHz, minimum detectable pulse is ~5ns
' For 1000 line encoder at 10,000 RPM:
' edges/sec = 1000 * 4 * 10000/60 = 666,667
' Period = 1.5 µs - well within capability
```

## Mode Stops Working

### Symptom
Smart pin works initially then stops. No more IN flags or output changes.

### Likely Causes

1. **IN flag not acknowledged** - IN stays high until RDPIN/AKPIN lowers it
2. **Output count used up** - P_PULSE and P_TRANSITION stop when Y reaches 0, until the next WYPIN
3. **Input stopped** - A measurement that waits for an edge never completes
4. **Count limit reached** - Time measurements stop at $8000_0000

### Diagnostic Steps

1. Check if IN flag is being cleared:
```spin2
' RDPIN clears IN, RQPIN does not
value := RDPIN(pin)                      ' Clears IN
' vs
value := RQPIN(pin)                      ' Does NOT clear IN
```

2. Check that the input is still changing: measurements repeat by themselves, but each needs its edges

### Solutions

**Read with RDPIN to acknowledge:**
```spin2
REPEAT
  REPEAT UNTIL PINREAD(pin)              ' Wait for IN
  value := RDPIN(pin)                    ' READ AND CLEAR IN
```
The measurement itself does not wait for the read. A new one begins as soon as the last completes, and a result that was not read in time is replaced by the next.

**For continuous measurement, verify X value:**
```spin2
' For counting modes: X=0 means continuous, no periodic IN flag
WXPIN(pin, 0)                            ' Continuous - read anytime

' X>0 means periodic, IN raised each period
WXPIN(pin, period)                       ' Periodic - repeats by itself
```
The meaning of X=0 is mode-specific. For ADC and DAC modes X sets the sample
period, so X=0 is a finite period (a 1-clock ADC sample; 65,536 clocks for
DAC), not continuous.

**Pulse DIR to reset if stuck:**
```spin2
PINFLOAT(pin)                            ' DIR low: reset
PINH(pin)                                ' DIR high: start again
```

## Interference Between Pins

### Symptom
Configuring one pin affects behavior of another.

### Likely Causes

1. **Input routing overlap** - Same signal feeding multiple pins
2. **Shared resources** - Adjacent pin interactions
3. **Ground bounce** - High-current switching affecting nearby signals

### Diagnostic Steps

1. Test pins in isolation
2. Check for input routing to adjacent pins
3. Monitor with oscilloscope for crosstalk

### Solutions

**Verify no accidental routing:**
```spin2
' Check A or B is not routed from affected pin
' P_PLUS1_A, P_MINUS1_A, etc. share inputs

' If pin 20 has issues when pin 21 is used:
' Check if pin 21 mode includes P_MINUS1_A
```

**Isolate pin configurations:**
```spin2
' Configure pins one at a time, test each
WRPIN(pin1, mode1)
PINH(pin1)
' Test pin1 works

WRPIN(pin2, mode2)
PINH(pin2)
' Test pin2 works AND pin1 still works
```

**For high-current outputs, add slew limiting:**
```spin2
' Reduce switching speed to minimize ground bounce
' Use slower drive if timing permits
```

## Debugging Techniques

### Using RDPIN to Inspect State

```spin2
' Read the result: bits 30..0 are Z, bit 31 is the RDPIN C flag
z_value := RDPIN(pin)
DEBUG("Z: ", UHEX_(z_value & $7FFF_FFFF), "  C: ", UDEC_(z_value >> 31))

' Read without clearing IN
z_value := RQPIN(pin)
DEBUG("Z (no clear): ", UHEX_(z_value & $7FFF_FFFF))

' Check IN flag
in_flag := PINREAD(pin)
DEBUG("IN: ", UDEC_(in_flag))
```

In some modes C is itself bit 31 of Z. There the whole 32-bit value is the result, and masking bit 31 would damage it:

- P_REPOSITORY
- P_QUADRATURE and P_REG_UP_DOWN
- P_COUNT_RISES with Y[0] = 1
- P_ASYNC_RX, and P_SYNC_RX with X[5] = 0

### Incremental Configuration Testing

```spin2
' Step 1: Verify pin can output
PINHIGH(pin)
WAITMS(100)
PINLOW(pin)
' Confirm on scope

' Step 2: Add smart pin mode
PINFLOAT(pin)                            ' DIR low while configuring
WRPIN(pin, P_NCO_FREQ | P_OE)
WXPIN(pin, 1)
WYPIN(pin, 21475)                        ' 1 kHz
PINH(pin)
' Check for 1 kHz

' Step 3: Add full configuration
' ...continue adding complexity
```

### Logic Analyzer Protocol Decoding

For serial protocols:

1. Capture raw waveform
2. Verify timing matches expected baud/clock
3. Decode data and compare to expected
4. Check for framing errors

### Oscilloscope Measurements

**For PWM:**

- Measure frequency
- Measure duty cycle
- Check for glitches at transitions

```{=latex}
\needspace{6\baselineskip}
```

**For ADC:**

- Measure input voltage
- Verify within expected range
- Check for noise on input

**For Serial:**

- Measure bit period
- Verify logic levels
- Check start/stop bits (async)

### Common Debug Patterns

**Blink test:**
```spin2
' Simplest test - does the pin toggle?
REPEAT
  PINTOGGLE(pin)
  WAITMS(500)
```

**Counter verification:**
```spin2
' Verify counter is incrementing
REPEAT 10
  DEBUG("Count: ", UDEC_(RDPIN(pin) & $7FFF_FFFF))
  WAITMS(100)
```

**Mode echo test:**
```spin2
' Loopback test for serial - wire TX_PIN to RX_PIN
bit_period := (_clkfreq / 115_200) << 16
PINSTART(RX_PIN, P_ASYNC_RX, bit_period | 7, 0)        ' 8 data bits
PINSTART(TX_PIN, P_ASYNC_TX | P_OE, bit_period | 7, 0) ' enabled first
WYPIN(TX_PIN, $55)                       ' Y after the enable starts TX
WAITMS(1)
received := RDPIN(RX_PIN) >> 24          ' LSB-justify the 8-bit byte
DEBUG("Sent: $55, Received: ", UHEX_(received))
```

## Quick Diagnostic Checklist

### Output Not Working

- [ ] WRPIN executed with correct mode?
- [ ] Mode includes P_OE?
- [ ] DIRH or PINLOW called?
- [ ] X and Y registers set correctly?
- [ ] Pin number correct?

### Input Not Working

- [ ] WRPIN executed?
- [ ] DIRH called?
- [ ] Waiting for IN flag when required?
- [ ] Using RDPIN (not RQPIN) to clear IN?
- [ ] Input conditioning appropriate?

### Serial Not Working

- [ ] Baud rate calculation correct?
- [ ] TX and RX configured identically?
- [ ] Polarity matches (P_INVERT_*)?
- [ ] Bit count matches?
- [ ] For sync, clock routing added?

### ADC Not Working

- [ ] Input mode reads the pin (P_ADC_1X or a gain mode, not GIO, VIO or FLOAT)?
- [ ] Gain matches input level?
- [ ] Filter mode understood?
- [ ] Sample period set?
- [ ] For SINC2/3, difference computed?


*For mode details, see relevant chapter. For P_ constants, see Appendix B. For formulas, see Appendix C.*

# Appendix F: Complete Mode Reference

Quick reference for all 32 smart pin modes, organized by mode number.


## Mode Number Cross-Reference

| Mode | Constant | Description |
|------|----------|-------------|
| %00000 | P_NORMAL | Normal I/O (not smart pin) |
| %00001 | P_REPOSITORY / P_DAC_NOISE | Repository or DAC noise |
| %00010 | P_DAC_DITHER_RND | 16-bit PRNG dithered DAC |
| %00011 | P_DAC_DITHER_PWM | 16-bit PWM dithered DAC |
| %00100 | P_PULSE | Pulse/cycle output |
| %00101 | P_TRANSITION | Transition output |
| %00110 | P_NCO_FREQ | NCO frequency (50% duty) |
| %00111 | P_NCO_DUTY | NCO with variable duty |
| %01000 | P_PWM_TRIANGLE | Triangle-wave PWM |
| %01001 | P_PWM_SAWTOOTH | Sawtooth-wave PWM |
| %01010 | P_PWM_SMPS | SMPS PWM with feedback |
| %01011 | P_QUADRATURE | Quadrature encoder |
| %01100 | P_REG_UP | Gated increment counter |
| %01101 | P_REG_UP_DOWN | Up/down counter |
| %01110 | P_COUNT_RISES | Count A-input rises |
| %01111 | P_COUNT_HIGHS | Count A-input high states |
| %10000 | P_STATE_TICKS | Time high and low states |
| %10001 | P_HIGH_TICKS | Time high states only |
| %10010 | P_EVENTS_TICKS | Time N events or timeout |
| %10011 | P_PERIODS_TICKS | Time X periods |
| %10100 | P_PERIODS_HIGHS | High time for X periods |
| %10101 | P_COUNTER_TICKS | Period time in X clocks |
| %10110 | P_COUNTER_HIGHS | High time in X clocks |
| %10111 | P_COUNTER_PERIODS | Count periods in X clocks |
| %11000 | P_ADC | ADC internal clock |
| %11001 | P_ADC_EXT | ADC external clock |
| %11010 | P_ADC_SCOPE | ADC triggered scope |
| %11011 | P_USB_PAIR | USB differential pair |
| %11100 | P_SYNC_TX | Synchronous serial TX |
| %11101 | P_SYNC_RX | Synchronous serial RX |
| %11110 | P_ASYNC_TX | Asynchronous serial TX |
| %11111 | P_ASYNC_RX | Asynchronous serial RX |


::: modecard
## Mode %00000: P_NORMAL

**Normal I/O (not a smart pin mode)**

Default mode. Pin operates as standard digital I/O without smart pin functionality.
:::

### Register Usage

| Register | Function |
|----------|----------|
| DIR | Output enable |
| OUT | Output value |
| IN | Input value |

### Key Constants
None required for normal I/O.

### Quick Example
```spin2
PINHIGH(pin)                             ' Set output high
PINLOW(pin)                              ' Set output low
state := PINREAD(pin)                    ' Read input
```

### Reference
[Chapter 6: Digital Output](#ch6), [Chapter 12: Digital Input](#ch12)


::: modecard
## Mode %00001: P_REPOSITORY / P_DAC_NOISE

**Inter-cog data sharing or DAC noise generator**

Dual-purpose mode. Without DAC enable: 32-bit repository for data sharing between cogs. With DAC enable: pseudo-random noise output.
:::

### Register Usage

| Register | Repository | DAC Noise |
|----------|-----------|-----------|
| X via WXPIN | 32-bit value stored | Sample period (X[15:0]) |
| Z via RDPIN | Stored value | 16-bit ADC accumulation |
| IN | New data written | Period complete |

### Key Constants
```spin2
P_REPOSITORY                             ' Mode constant
P_DAC_990R_3V | P_OE                     ' For DAC noise output
```

### Quick Example
```spin2
' Repository mode
WRPIN(pin, P_REPOSITORY)
PINH(pin)
WXPIN(pin, value)                        ' Write value
data := RQPIN(pin)                       ' Read value

' DAC noise mode
WRPIN(pin, P_DAC_NOISE | P_DAC_124R_3V | P_OE)
PINH(pin)
```

### Reference
[Chapter 18: Repository — Inter-Cog Data Sharing](#ch18), [Chapter 10: DAC Output](#ch10)


::: modecard
## Mode %00010: P_DAC_DITHER_RND

**16-bit PRNG dithered DAC**

Provides nominal 16-bit DAC resolution (averaged over time) using pseudo-random dithering between adjacent 8-bit levels. The hardware DAC is 8-bit; real precision depends on output filtering — see §10.4.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[15:0] | Sample period (1 = immediate) |
| Y[15:0] | 16-bit DAC value, 0 to $FF00 |
| Z | ADC accumulation (if OUT=1, TT bit 0 set) |
| IN | Sample period complete |

### Key Constants
```spin2
P_DAC_DITHER_RND | P_DAC_124R_3V | P_OE
```

### Quick Example
```spin2
WRPIN(pin, P_DAC_DITHER_RND | P_DAC_124R_3V | P_OE)
WXPIN(pin, 1)                            ' Immediate updates
WYPIN(pin, $8000)                        ' Mid-scale output
PINH(pin)
```

### Reference
[Chapter 10: DAC Output](#ch10)


::: modecard
## Mode %00011: P_DAC_DITHER_PWM

**16-bit PWM dithered DAC**

Provides 16-bit DAC resolution using PWM dithering. Better dynamic range than PRNG dithering.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[15:0] | Sample period (must be multiple of 256) |
| Y[15:0] | 16-bit DAC value, 0 to $FF00 |
| Z | ADC accumulation (if OUT=1, TT bit 0 set) |
| IN | Sample period complete |

### Key Constants
```spin2
P_DAC_DITHER_PWM | P_DAC_600R_2V | P_OE
```

### Quick Example
```spin2
WRPIN(pin, P_DAC_DITHER_PWM | P_DAC_600R_2V | P_OE)
WXPIN(pin, 256)                          ' Period must be 256×N
WYPIN(pin, $8000)
PINH(pin)
```

### Reference
[Chapter 10: DAC Output](#ch10)


::: modecard
## Mode %00100: P_PULSE

**Pulse/cycle output**

Generates precise timed pulses. Output a specified number of pulses (or cycles), counted down in Y, with configurable timing.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[15:0] | Base period (clocks per pulse) |
| X[31:16] | Compare value (output high while the base-period counter > this) |
| Y[31:0] | Pulse/cycle count (decrements to 0) |
| IN | Pulses complete |

### Key Constants
```spin2
P_PULSE | P_OE
```

### Quick Example
```spin2
WRPIN(pin, P_PULSE | P_OE)
WXPIN(pin, 16 | (8 << 16))               ' period 16, high above 8 (50%)
PINH(pin)                                ' enable first: Y starts the output
WYPIN(pin, 5)                            ' 5 pulses
```

### Reference
[Chapter 7: Pulse & Transition — Signal Generation](#ch7)


::: modecard
## Mode %00101: P_TRANSITION

**Transition output**

Generates a specified number of output transitions with precise timing. Creates square waves or counted pulses.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[15:0] | Base period (clocks per transition) |
| Y[31:0] | Transition count (0 = idle; use NCO %00110/%00111 for continuous) |
| IN | Transitions complete |

### Key Constants
```spin2
P_TRANSITION | P_OE
```

### Quick Example
```spin2
WRPIN(pin, P_TRANSITION | P_OE)
WXPIN(pin, 100)                          ' 100 clocks per transition
PINH(pin)                                ' enable first: Y starts the output
WYPIN(pin, 20)                           ' 20 transitions (10 cycles)
```

### Reference
[Chapter 7: Pulse & Transition — Signal Generation](#ch7)


::: modecard
## Mode %00110: P_NCO_FREQ

**NCO frequency generator (50% duty)**

Numerically Controlled Oscillator for precise frequency synthesis. Output is Z[31], creating 50% duty cycle square wave.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[15:0] | Base period (1 for maximum resolution) |
| X[31:16] | Initial phase |
| Y[31:0] | Frequency control word |
| Z[31:0] | Phase accumulator |
| IN | Z overflow |

### Key Constants
```spin2
P_NCO_FREQ | P_OE
```

### Quick Example
```spin2
' 1 kHz at 200 MHz sysclk
y_val := 1000 FRAC 200_000_000
WRPIN(pin, P_NCO_FREQ | P_OE)
WXPIN(pin, 1)
WYPIN(pin, y_val)
PINLOW(pin)
```

### Reference
[Chapter 8: Frequency Generation (NCO)](#ch8)


::: modecard
## Mode %00111: P_NCO_DUTY

**NCO with variable duty cycle**

NCO frequency generator with duty cycle control. Output reflects Z overflow state.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[15:0] | Base period (1 for maximum resolution) |
| X[31:16] | Initial phase |
| Y[31:0] | Value added to Z each base period (sets both frequency and duty) |
| Z[31:0] | Phase accumulator |
| IN | Z overflow |

### Key Constants
```spin2
P_NCO_DUTY | P_OE
```

### Quick Example
```spin2
WRPIN(pin, P_NCO_DUTY | P_OE)
WXPIN(pin, 1)
WYPIN(pin, $8000_0000)                   ' 50% duty
PINLOW(pin)
```

### Reference
[Chapter 8: Frequency Generation (NCO)](#ch8)


::: modecard
## Mode %01000: P_PWM_TRIANGLE

**Triangle-wave PWM**

PWM with up-down counter for symmetric output. Creates smooth PWM transitions.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[15:0] | Base period (clocks per count) |
| X[31:16] | Frame period (counter range) |
| Y[15:0] | Duty value (0 to frame) |
| IN | PWM period complete (two frames: up and down) |

### Key Constants
```spin2
P_PWM_TRIANGLE | P_OE
```

### Quick Example
```spin2
' 1 kHz PWM at 50% duty, 200 MHz sysclk
WRPIN(pin, P_PWM_TRIANGLE | P_OE)
WXPIN(pin, 2 | (50_000 << 16))           ' Base=2, frame=50000
WYPIN(pin, 25_000)                       ' 50% duty
PINLOW(pin)
```

### Reference
[Chapter 9: PWM Output](#ch9)


::: modecard
## Mode %01001: P_PWM_SAWTOOTH

**Sawtooth-wave PWM**

PWM with up-only counter. Twice the frequency of triangle mode for same X values.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[15:0] | Base period (clocks per count) |
| X[31:16] | Frame period (counter range) |
| Y[15:0] | Duty value (0 to frame) |
| IN | Frame complete |

### Key Constants
```spin2
P_PWM_SAWTOOTH | P_OE
```

### Quick Example
```spin2
' 20 kHz motor PWM, 200 MHz sysclk
WRPIN(pin, P_PWM_SAWTOOTH | P_OE)
WXPIN(pin, 1 | (10_000 << 16))           ' Frame=10000
WYPIN(pin, 2500)                         ' 25% duty
PINLOW(pin)
```

### Reference
[Chapter 9: PWM Output](#ch9)


::: modecard
## Mode %01010: P_PWM_SMPS

**SMPS PWM with feedback**

Switch-mode power supply controller with voltage and current feedback inputs.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[15:0] | Base period |
| X[31:16] | Frame period (max pulse) |
| Y[15:0] | Duty value |
| A-input | Voltage feedback (low = new cycle) |
| B-input | Current limit (high = cut off) |
| IN | Cycle start |

### Key Constants
```spin2
P_PWM_SMPS | P_OE | P_PLUS1_A | P_MINUS1_B
```

### Quick Example
```spin2
mode := P_PWM_SMPS | P_OE | P_PLUS1_A | P_MINUS1_B
WRPIN(pin, mode)
WXPIN(pin, 25 | (256 << 16))
WYPIN(pin, 128)                          ' Set once, runs autonomous
PINLOW(pin)
```

### Reference
[Chapter 9: PWM Output](#ch9)


::: modecard
## Mode %01011: P_QUADRATURE

**Quadrature encoder decoder**

Decodes A/B quadrature signals for position tracking with 4× resolution.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Period (0=continuous, >0=periodic) |
| Y | Not used |
| Z | Signed position/velocity count |
| A-input | Encoder phase A |
| B-input | Encoder phase B |
| IN | Period complete (if X>0) |

### Key Constants
```spin2
P_QUADRATURE | P_PLUS1_B | P_SCHMITT_A
```

### Quick Example
```spin2
' Encoder A on pin 20, B on pin 21
WRPIN(20, P_QUADRATURE | P_PLUS1_B | P_SCHMITT_A)
WXPIN(20, 0)                             ' Continuous mode
PINLOW(20)
position := RDPIN(20)                    ' Read position
```

### Reference
[Chapter 14: Counting Modes](#ch14)


::: modecard
## Mode %01100: P_REG_UP

**Gated increment counter**

Counts A-input rising edges, but only when B-input is high.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Period (0=continuous, >0=periodic) |
| Y | Not used |
| Z | Edge count |
| A-input | Count signal |
| B-input | Gate enable |
| IN | Period complete |

### Key Constants
```spin2
P_REG_UP | P_PLUS1_B
```

### Quick Example
```spin2
WRPIN(pin, P_REG_UP | P_PLUS1_B)
WXPIN(pin, 0)                            ' Continuous
PINH(pin)
count := RDPIN(pin) & $7FFF_FFFF         ' Beyond 31 bits: §14.1
```

### Reference
[Chapter 14: Counting Modes](#ch14)


::: modecard
## Mode %01101: P_REG_UP_DOWN

**Up/down counter**

Counts A-input positive (rising) edges. B-input controls direction: high=increment, low=decrement.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Period (0=continuous, >0=periodic) |
| Y | Not used |
| Z | Signed count |
| A-input | Count signal |
| B-input | Direction (high=up) |
| IN | Period complete |

### Key Constants
```spin2
P_REG_UP_DOWN | P_PLUS1_B
```

### Quick Example
```spin2
WRPIN(pin, P_REG_UP_DOWN | P_PLUS1_B)
WXPIN(pin, 0)
PINH(pin)
count := RDPIN(pin)                      ' Signed result
```

### Reference
[Chapter 14: Counting Modes](#ch14)


::: modecard
## Mode %01110: P_COUNT_RISES

**Count A-input rising edges**

Simple edge counter. Y[0] controls mode: 0=A edges only, 1=A up/B down.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Period (0=continuous, >0=periodic) |
| Y[0] | Mode: 0=A only, 1=A up/B down |
| Z | Edge count |
| IN | Period complete |

### Key Constants
```spin2
P_COUNT_RISES | P_SCHMITT_A
```

### Quick Example
```spin2
WRPIN(pin, P_COUNT_RISES | P_SCHMITT_A)
WXPIN(pin, 0)                            ' Continuous
WYPIN(pin, 0)                            ' A edges only
PINH(pin)
count := RDPIN(pin) & $7FFF_FFFF         ' Beyond 31 bits: §14.1
```

### Reference
[Chapter 14: Counting Modes](#ch14)


::: modecard
## Mode %01111: P_COUNT_HIGHS

**Count A-input high clocks**

Counts system clocks while A-input is high. Y[0] controls mode.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Period (0=continuous, >0=periodic) |
| Y[0] | Mode: 0=A high, 1=A high minus B high |
| Z | Clock count |
| IN | Period complete |

### Key Constants
```spin2
P_COUNT_HIGHS
```

### Quick Example
```spin2
WRPIN(pin, P_COUNT_HIGHS)
WXPIN(pin, _clkfreq)                     ' 1 second period
WYPIN(pin, 0)
PINH(pin)
REPEAT UNTIL PINREAD(pin)
high_clocks := RDPIN(pin) & $7FFF_FFFF
```

### Reference
[Chapter 14: Counting Modes](#ch14)


::: modecard
## Mode %10000: P_STATE_TICKS

**Time high and low states**

Measures duration of each state. IN raised on every transition with previous state duration.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Not used |
| Y | Not used |
| Z | Duration of previous state (clocks) |
| C flag | Previous state (1=was high) |
| IN | Every transition |

On reset (DIR=0), Z starts at **$0000_0001** (not 0), and Z saturates at **$8000_0000**.

### Key Constants
```spin2
P_STATE_TICKS | P_SCHMITT_A
```

### Quick Example
```spin2
WRPIN(pin, P_STATE_TICKS | P_SCHMITT_A)
PINH(pin)
REPEAT 2                                 ' The first may be partial
  REPEAT UNTIL PINREAD(pin)
  raw := RDPIN(pin)
was_high := raw < 0                      ' C flag, in bit 31
duration := raw & $7FFF_FFFF
```

### Reference
[Chapter 13: Timing Measurement](#ch13)


::: modecard
## Mode %10001: P_HIGH_TICKS

**Time high states only**

Measures duration of high pulses. IN raised on high-to-low transition.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Not used |
| Y | Not used |
| Z | Duration of previous high (clocks) |
| IN | High-to-low transition |

On reset (DIR=0), Z starts at **$0000_0001** (not 0). Z saturates at $8000_0000. The Spin2 RDPIN() method returns the C flag in bit 31, which is why the example masks the result with `$7FFF_FFFF`; a saturated result then reads as 0.

### Key Constants
```spin2
P_HIGH_TICKS | P_SCHMITT_A
P_HIGH_TICKS | P_INVERT_A               ' To measure low pulses
```

### Quick Example
```spin2
WRPIN(pin, P_HIGH_TICKS | P_SCHMITT_A)
PINH(pin)
REPEAT 2                                 ' The first may be partial
  REPEAT UNTIL PINREAD(pin)
  pulse_width := RDPIN(pin) & $7FFF_FFFF
```

### Reference
[Chapter 13: Timing Measurement](#ch13)


::: modecard
## Mode %10010: P_EVENTS_TICKS

**Time N events or detect timeout**

Two modes: measure time for X events (Y[2]=0), or detect timeout without events (Y[2]=1).
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Event count (Y[2]=0) or timeout clocks (Y[2]=1) |
| Y[1:0] | Event type: %00=high, %01=rise, %1x=edge |
| Y[2] | Mode: 0=events, 1=timeout |
| Z | Elapsed clocks |
| IN | Events complete or timeout |

### Key Constants
```spin2
P_EVENTS_TICKS
```

### Quick Example
```spin2
' Measure time for 100 rising edges
WRPIN(pin, P_EVENTS_TICKS)
WXPIN(pin, 100)
WYPIN(pin, %01)                          ' Rising edges, event mode
PINH(pin)
REPEAT 2                                 ' The first is timed from PINH
  REPEAT UNTIL PINREAD(pin)
  clocks := RDPIN(pin) & $7FFF_FFFF
```

### Reference
[Chapter 13: Timing Measurement](#ch13)


::: modecard
## Mode %10011: P_PERIODS_TICKS

**Time X complete periods**

Measures total clock cycles for X signal periods.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Number of periods to measure |
| Y[1:0] | A→B event pair: %00 = A-rise→B-rise, %01 = A-rise→B-edge, %10 = A-edge→B-rise, %11 = A-edge→B-edge |
| Z | Total clocks for all periods |
| IN | Measurement complete |

This is a **two-input** mode — each period is measured from an A-input event to a B-input event. B reads the same pin as A by default, so measuring one pin needs no routing; route B only to end the period on another pin. On reset (DIR=0), Z starts at **$0000_0000** — note that the period-counting modes reset Z to 0, unlike the state/timing modes (%10000–%10010), which reset to $0000_0001. Z saturates at $8000_0000.

### Key Constants
```spin2
P_PERIODS_TICKS
```

### Quick Example
```spin2
WRPIN(pin, P_PERIODS_TICKS)
WXPIN(pin, 100)                          ' Measure 100 periods
WYPIN(pin, %00)                          ' Rise to rise
PINH(pin)
REPEAT UNTIL PINREAD(pin)
total_clocks := RDPIN(pin) & $7FFF_FFFF
freq := MULDIV64(100, _clkfreq, total_clocks)
```

### Reference
[Chapter 15: Frequency Measurement — Periods, Duty & Reciprocal Counting](#ch15)


::: modecard
## Mode %10100: P_PERIODS_HIGHS

**High time for X periods**

Accumulates high-state time across X periods for duty cycle measurement.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Number of periods |
| Y[1:0] | Trigger type |
| Z | Total high clocks across periods |
| IN | Measurement complete |

### Key Constants
```spin2
P_PERIODS_HIGHS
```

### Quick Example
```spin2
WRPIN(pin, P_PERIODS_HIGHS)
WXPIN(pin, 100)
WYPIN(pin, %00)
PINH(pin)
REPEAT UNTIL PINREAD(pin)
high_clocks := RDPIN(pin) & $7FFF_FFFF
```

### Reference
[Chapter 15: Frequency Measurement — Periods, Duty & Reciprocal Counting](#ch15)


::: modecard
## Mode %10101: P_COUNTER_TICKS

**Period time in X clock window**

Measures total period time within a minimum X-clock window.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Minimum window (clocks) |
| Y[1:0] | Trigger type |
| Z | Clocks inside the measured periods (close to X; can be less or more) |
| IN | Window complete |

### Key Constants
```spin2
P_COUNTER_TICKS
```

### Quick Example
```spin2
WRPIN(pin, P_COUNTER_TICKS)
WXPIN(pin, _clkfreq)                     ' 1 second window
WYPIN(pin, %00)
PINH(pin)
REPEAT UNTIL PINREAD(pin)
actual_time := RDPIN(pin) & $7FFF_FFFF
```

### Reference
[Chapter 15: Frequency Measurement — Periods, Duty & Reciprocal Counting](#ch15)


::: modecard
## Mode %10110: P_COUNTER_HIGHS

**High time in X clock window**

Accumulates high-state time within a minimum X-clock window.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Minimum window (clocks) |
| Y[1:0] | Trigger type |
| Z | Total high clocks in window |
| IN | Window complete |

### Key Constants
```spin2
P_COUNTER_HIGHS
```

### Quick Example
```spin2
WRPIN(pin, P_COUNTER_HIGHS)
WXPIN(pin, _clkfreq / 10)                ' 100ms window
WYPIN(pin, %00)
PINH(pin)
REPEAT UNTIL PINREAD(pin)
high_time := RDPIN(pin) & $7FFF_FFFF
```

### Reference
[Chapter 15: Frequency Measurement — Periods, Duty & Reciprocal Counting](#ch15)


::: modecard
## Mode %10111: P_COUNTER_PERIODS

**Count periods in X clock window**

Counts complete periods within a minimum X-clock window. Simple frequency counter.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Minimum window (clocks) |
| Y[1:0] | Trigger type |
| Z | Period count |
| IN | Window complete |

### Key Constants
```spin2
P_COUNTER_PERIODS
```

### Quick Example
```spin2
' About Hz with a 1-second gate, which runs on to the period's end
WRPIN(pin, P_COUNTER_PERIODS)
WXPIN(pin, _clkfreq)                     ' 1 second
WYPIN(pin, %00)
PINH(pin)
REPEAT UNTIL PINREAD(pin)
frequency_hz := RDPIN(pin) & $7FFF_FFFF
```

### Reference
[Chapter 15: Frequency Measurement — Periods, Duty & Reciprocal Counting](#ch15)


::: modecard
## Mode %11000: P_ADC

**ADC with internal clock**

Sigma-delta ADC with SINC filtering. 8-14 bit resolution depending on sample period.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[5:4] | Filter mode |
| X[3:0] | Sample period = 2^X^ clocks |
| Y | Period override (optional) |
| Z | ADC sample/accumulator |
| IN | Sample complete |

### Key Constants
```spin2
P_ADC_1X | P_ADC                         ' Pin voltage, 0 V to VIO
P_ADC_10X | P_ADC                        ' 10x gain, about mid-supply
```

### Quick Example
```spin2
WRPIN(pin, P_ADC_1X | P_ADC)
WXPIN(pin, %00_0111)                     ' SINC2 sampling, 128 clocks
PINH(pin)
REPEAT 3                                 ' The first two are not settled
  REPEAT UNTIL PINREAD(pin)
  sample := RDPIN(pin)
```

### Reference
[Chapter 16: ADC (Analog Input)](#ch16)


::: modecard
## Mode %11001: P_ADC_EXT

**ADC with external clock**

Samples A-input data on each B-input rising edge. For external delta-sigma ADCs.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[5:4] | Filter mode |
| X[3:0] | Sample period = 2^X^ B-input clocks |
| Y | Period override (not in SINC2 sampling), in B-input clocks |
| Z | ADC sample/accumulator |
| A-input | External ADC data |
| B-input | External clock |
| IN | Sample complete |

### Key Constants
```spin2
P_ADC_EXT | P_PLUS1_B
```

### Quick Example
```spin2
WRPIN(pin, P_ADC_EXT | P_PLUS1_B)
WXPIN(pin, %00_0111)
PINH(pin)
```

### Reference
[Chapter 16: ADC (Analog Input)](#ch16)


::: modecard
## Mode %11010: P_ADC_SCOPE

**ADC triggered scope capture**

Single-channel oscilloscope-style ADC with hysteretic triggering. Up to four such pins can be aggregated into a cog's SCOPE data pipe (SETSCP/GETSCP).
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[15:10] | B trigger value (6-bit) |
| X[7:2] | A trigger value (6-bit) |
| X[1:0] | Filter select (%00/%01 Tukey, %1x Hann); samples normalize to 8 bits but DC dynamic range is only ~5–6 bits per filter |
| Z | 8-bit sample (RDPIN; C = armed) |
| IN | Trigger fired |

### Key Constants
```spin2
P_ADC_1X | P_ADC_SCOPE
```

### Quick Example
```spin2
' any pin; 4-pin alignment only for the SCOPE data pipe
WRPIN(28, P_ADC_1X | P_ADC_SCOPE)
WXPIN(28, (48 << 10) | (16 << 2))        ' B=48, A=16, 68-tap filter
PINH(28)
```

### Reference
[Chapter 16: ADC (Analog Input)](#ch16)


::: modecard
## Mode %11011: P_USB_PAIR

**USB differential pair**

USB 1.1 physical layer for even/odd pin pair. Handles differential signaling.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X | Configuration |
| Y | Protocol control |
| Z | Data/status |
| Even pin | D- (DM) |
| Odd pin | D+ (DP) |
| IN | USB event |

### Key Constants
```spin2
P_USB_PAIR | P_OE
```

### Quick Example
```spin2
' Pins must be consecutive even/odd pair
both := 8 ADDPINS 1                      ' 8=D-, 9=D+
WRPIN(both, P_USB_PAIR | P_OE)
' Device, full speed; mode and baud go to the lower pin
WXPIN(8, $4000 | ((12_000_000 FRAC clkfreq) >> 16))
PINH(both)
```

### Reference
[Chapter 19: USB Host/Device](#ch19)


::: modecard
## Mode %11100: P_SYNC_TX

**Synchronous serial transmit**

Clocked serial transmission for SPI master and similar protocols.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[5] | Mode: 0=continuous, 1=start-stop |
| X[4:0] | Bits minus 1 |
| Y | Transmit data (LSB first) |
| B-input | Clock source |
| IN | Buffer empty |

### Key Constants
```spin2
P_SYNC_TX | P_OE | P_PLUS1_B             ' Clock from next pin
P_SYNC_TX | P_OE | P_MINUS1_B            ' Clock from prev pin
```

### Quick Example
```spin2
' Data on pin 25, clock on pin 24
WRPIN(25, P_SYNC_TX | P_OE | P_MINUS1_B)
WXPIN(25, %1_00111)                      ' Start-stop, 8 bits
PINH(25)
WYPIN(25, data)
```

### Reference
[Chapter 11: Serial Transmission](#ch11)


::: modecard
## Mode %11101: P_SYNC_RX

**Synchronous serial receive**

Clocked serial reception for SPI slave and similar protocols.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[5] | Sample position: 0 = just before B-input edge, 1 = coincident with B-input edge |
| X[4:0] | Bits minus 1 |
| Y | Not used |
| Z | Received data (left-justified) |
| B-input | Clock source |
| IN | Data ready |

### Key Constants
```spin2
P_SYNC_RX | P_PLUS1_B                    ' Clock from next pin
```

### Quick Example
```spin2
WRPIN(pin, P_SYNC_RX | P_PLUS1_B)
WXPIN(pin, %0_00111)                     ' Sample before edge, 8 bits
PINH(pin)
REPEAT UNTIL PINREAD(pin)
data := RDPIN(pin) >> 24                 ' Left-justified, shift down
```

### Reference
[Chapter 17: Serial Receive](#ch17)


::: modecard
## Mode %11110: P_ASYNC_TX

**Asynchronous serial transmit**

UART-style transmission with automatic start/stop bit generation.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[31:16] | Bit period (clocks) |
| X[15:10] | Fractional (1/64 clock), for bit periods under 1024 clocks |
| X[4:0] | Data bits minus 1 |
| Y | Transmit data (LSB first) |
| IN | Ready for next byte |

### Key Constants
```spin2
P_ASYNC_TX | P_OE
P_ASYNC_TX | P_OE | P_INVERT_OUTPUT      ' RS-232
```

### Quick Example
```spin2
bit_period := (_clkfreq / 115200) << 16
WRPIN(pin, P_ASYNC_TX | P_OE)
WXPIN(pin, bit_period | 7)               ' 8 data bits
PINLOW(pin)
WYPIN(pin, byte_value)                   ' Load first byte (begins TX)
REPEAT UNTIL PINREAD(pin)                ' IN rises when ready for next byte
```

### Reference
[Chapter 11: Serial Transmission](#ch11)


::: modecard
## Mode %11111: P_ASYNC_RX

**Asynchronous serial receive**

UART-style reception with automatic start bit detection. The stop bit is not checked.
:::

### Register Usage

| Register | Function |
|----------|----------|
| X[31:16] | Bit period (clocks) |
| X[15:10] | Fractional (1/64 clock), for bit periods under 1024 clocks |
| X[4:0] | Data bits minus 1 |
| Z | Received data (MSB-justified, MSB at Z[31]) |
| IN | Byte received |

### Key Constants
```spin2
P_ASYNC_RX
P_ASYNC_RX | P_INVERT_A                  ' RS-232 still inverted
```

### Quick Example
```spin2
bit_period := (_clkfreq / 115200) << 16
WRPIN(pin, P_ASYNC_RX)
WXPIN(pin, bit_period | 7)
PINH(pin)
REPEAT UNTIL PINREAD(pin)
data := RDPIN(pin) >> 24                  ' MSB-justified: shift right 32-8
```

### Reference
[Chapter 17: Serial Receive](#ch17)


*For full mode details, see the referenced chapters. For P_ constant values, see Appendix B.*

# Appendix G: FPGA Board Differences

The target for this guide is the **Propeller 2 ASIC** — the production silicon. Before the ASIC existed, the P2 design was emulated on FPGA development boards, and those boards remain in limited use. An FPGA emulation reproduces the P2's digital logic faithfully, but it cannot reproduce the analog and mixed-signal hardware built into the ASIC's pins, and it runs from a fixed development clock rather than the ASIC's configurable clock generator.

Everywhere else in this guide, behavior is described for the ASIC. Where a smart pin or I/O behavior depends on hardware the FPGA does not have, this appendix records the difference. When running on an FPGA board, read this appendix first.

## USB — No Built-In Resistors

The ASIC's USB smart pins (mode `%11011`, Chapter 19) include the 1.5 kΩ and 15 kΩ resistors that USB signaling requires, built directly into the pin hardware. An FPGA emulation has no such resistors — they must be fitted externally on the DP and DM lines.

## Clock — Fixed 20 MHz or 80 MHz

The ASIC derives its system clock from an on-chip oscillator and PLL, configurable across a wide frequency range. On an FPGA, the clock generator is not emulated: the only supported system-clock settings are **20 MHz** and **80 MHz**.

The timing relationships throughout this guide still hold — baud rates, NCO frequencies, and measurement windows are all expressed relative to the system clock. Substitute the FPGA's actual clock frequency (20 MHz or 80 MHz) wherever a calculation uses the system clock.

## Other Board-Level Differences

FPGA boards also differ from the ASIC in ways that are not specific to the pins — most notably the amount of hub RAM (an FPGA image provides only a portion of the ASIC's 512 KB, as little as 32 KB on small boards) and, on the smallest boards, the number of emulated cogs. These vary from board to board and from image to image; consult the board's documentation for its exact configuration before sizing buffers or assuming eight cogs are available.

# Index

Alphabetical index of terms, constants, and concepts in this guide.


### A

- **A-input** - Smart pin primary input, Ch. 3, 5
- **A-input routing** - P_PLUS1_A, P_MINUS1_A, etc., Ch. 3, App. B
- **Accumulator, phase** - NCO Z register, Ch. 8
- **ADC** - see Analog-to-Digital Conversion
- **ADC external clock** - P_ADC_EXT (%11001), Ch. 16
- **ADC gain** - P_ADC_1X through P_ADC_100X, Ch. 16
- **ADC internal clock** - P_ADC (%11000), Ch. 16
- **ADC scope** - P_ADC_SCOPE (%11010), Ch. 16
- **AKPIN** - Acknowledge pin (PASM2), Ch. 4
- **Analog input** - see ADC, Ch. 16
- **Analog output** - see DAC, Ch. 10
- **Asynchronous serial** - UART modes, Ch. 11, 17
- **Audio** - NCO tones Ch. 8, DAC waveforms Ch. 10, 18

### B

- **B-input** - Smart pin secondary input, Ch. 3, 5
- **B-input routing** - P_PLUS1_B, P_MINUS1_B, etc., Ch. 3, App. B
- **Base period** - X[15:0] in PWM and other modes, Ch. 9
- **Baud rate** - Serial timing calculation, Ch. 11, App. C
- **Baud rate error** - Calculation and tolerance, Ch. 11, App. C
- **Bit period** - Serial bit timing, Ch. 11, 17
- **BITDAC** - Single-bit DAC mode, Ch. 10
- **Bitstream** - Raw ADC output (X[5:4]=%11), Ch. 16
- **Buffer, double** - Serial TX modes, Ch. 11

### C

- **C flag** - State indicator in timing modes, Ch. 13
- **Clock generation** - P_TRANSITION, P_NCO_FREQ, Ch. 7, 8
- **Clock routing** - B-input for sync serial, Ch. 11, 17
- **Cog** - Processor core, inter-cog sharing Ch. 18
- **Comparator input** - P_COMPARE_AB, Ch. 2
- **Continuous mode** - X=0 for counting, Ch. 14
- **Counter modes** - %01100-%01111, Ch. 14
- **Counting** - Event and period counting, Ch. 14
- **CPOL/CPHA** - SPI clock polarity/phase, Ch. 11

### D

- **DAC** - see Digital-to-Analog Conversion
- **DAC dithering** - 16-bit resolution modes, Ch. 10, 18
- **DAC noise** - P_DAC_NOISE (%00001), Ch. 18
- **DAC resistor modes** - P_DAC_990R_3V, etc., Ch. 10
- **Data bits** - Serial frame size, Ch. 11, 17
- **DIR** - Pin direction control, Ch. 1, 3, 6
- **DIRH** - Set pin as output (PASM2), Ch. 1, 4, 6
- **DIRL** - Set pin as input (PASM2), Ch. 1, 4, 6
- **Dithering** - DAC resolution enhancement, Ch. 10, 18
- **Drive strength** - P_HIGH_FAST, P_LOW_FAST, etc., Ch. 6, App. B
- **DRVH** - Drive pin high (PASM2), Ch. 1, 4, 6
- **DRVL** - Drive pin low (PASM2), Ch. 1, 4, 6
- **Duty cycle** - PWM ratio, Ch. 9; measurement Ch. 13, 15

### E

- **Edge counting** - P_COUNT_RISES, Ch. 14
- **Encoder** - see Quadrature encoder
- **ENOB** - Effective number of bits (ADC), Ch. 16
- **Event timing** - P_EVENTS_TICKS, Ch. 13

### F

- **Filtering, input** - P_FILT0_AB through P_FILT3_AB, Ch. 2, 4
- **Float** - see PINFLOAT
- **FPGA board differences** - USB resistors, clock, hub RAM, App. G
- **Fractional baud** - X[15:10] precision, Ch. 11
- **Frame period** - X[31:16] in PWM, Ch. 9
- **Frequency counter** - P_COUNTER_PERIODS, Ch. 15
- **Frequency generation** - NCO modes, Ch. 8
- **Frequency measurement** - Period modes, Ch. 15
- **Full Speed USB** - 12 Mbps, Ch. 19

### G

- **Gain, ADC** - P_ADC_1X through P_ADC_100X, Ch. 16
- **Gate time** - Frequency counter window, Ch. 15
- **Gated counting** - P_REG_UP, Ch. 14

### H

- **High-state counting** - P_COUNT_HIGHS, Ch. 14
- **High-state timing** - P_HIGH_TICKS, Ch. 13
- **Hub RAM** - vs. Repository, Ch. 18

### I

- **I2C** - Open-drain configuration, Ch. 2, 6
- **IN flag** - Smart pin status, Ch. 3, 4
- **INA/INB** - Input registers, Ch. 1, 12
- **Input conditioning** - Schmitt, filter, compare, Ch. 2, 12
- **Input routing** - A/B input selection, Ch. 3
- **Inter-cog** - Data sharing via Repository, Ch. 18
- **Inversion** - P_INVERT_A, P_INVERT_B, P_INVERT_OUTPUT, Ch. 2, App. B

### L

- **Latency** - Pin I/O timing, Ch. 5
- **LED dimming** - PWM application, Ch. 9
- **Level comparison** - P_LEVEL_A modes, Ch. 2, 12
- **LOCK bits** - vs. Repository, Ch. 18
- **Logic input** - P_LOGIC_A, Ch. 2, 12
- **Low Speed USB** - 1.5 Mbps, Ch. 19
- **LSB first** - Serial bit order, Ch. 11, 17

### M

- **Mode number** - Smart pin mode (%XXXXX), Ch. 3, App. F
- **Motor control** - PWM application, Ch. 9
- **MSB first** - Bit reversal for SPI, Ch. 11

### N

- **NCO** - Numerically Controlled Oscillator, Ch. 8
- **NCO duty** - P_NCO_DUTY (%00111), Ch. 8
- **NCO frequency** - P_NCO_FREQ (%00110), Ch. 8
- **Noise, DAC** - P_DAC_NOISE, Ch. 18

### O

- **Open-drain** - P_HIGH_FLOAT configuration, Ch. 6
- **OUT** - Pin output state, Ch. 1, 3, 6
- **OUTA/OUTB** - Output registers, Ch. 1, 6
- **Output enable** - P_OE (TT bits), Ch. 2, 3, App. B

### P

- **P_ADC** - ADC internal clock (%11000), Ch. 16, App. F
- **P_ADC_100X** - 100x gain ADC, Ch. 16
- **P_ADC_10X** - 10x gain ADC, Ch. 16
- **P_ADC_1X** - Unity gain ADC, Ch. 16
- **P_ADC_30X** - 31.6x gain ADC, Ch. 16
- **P_ADC_3X** - 3.16x gain ADC, Ch. 16
- **P_ADC_EXT** - ADC external clock (%11001), Ch. 16, App. F
- **P_ADC_FLOAT** - ADC bias-point reading, Ch. 16
- **P_ADC_GIO** - Internal ground reference (calibration), Ch. 16
- **P_ADC_SCOPE** - Triggered scope (%11010), Ch. 16, App. F
- **P_ADC_VIO** - Internal supply reference (calibration), Ch. 16
- **P_ASYNC_RX** - Async serial receive (%11111), Ch. 17, App. F
- **P_ASYNC_TX** - Async serial transmit (%11110), Ch. 11, App. F
- **P_BITDAC** - Bit DAC enable, Ch. 10
- **P_CHANNEL** - DAC channel enable, Ch. 2, App. B
- **P_COMPARE_AB** - A>B comparator, Ch. 2
- **P_COUNT_HIGHS** - Count high states (%01111), Ch. 14, App. F
- **P_COUNT_RISES** - Count rising edges (%01110), Ch. 14, App. F
- **P_COUNTER_HIGHS** - High time in window (%10110), Ch. 15, App. F
- **P_COUNTER_PERIODS** - Period count in window (%10111), Ch. 15, App. F
- **P_COUNTER_TICKS** - Period time in window (%10101), Ch. 15, App. F
- **P_DAC_124R_3V** - 124 Ω, 3.3V DAC, Ch. 10
- **P_DAC_600R_2V** - 600 Ω, 2.0V DAC, Ch. 10
- **P_DAC_75R_2V** - 75 Ω, 2.0V DAC, Ch. 10
- **P_DAC_990R_3V** - 990 Ω, 3.3V DAC, Ch. 10
- **P_DAC_DITHER_PWM** - PWM dithered DAC (%00011), Ch. 10, 18, App. F
- **P_DAC_DITHER_RND** - PRNG dithered DAC (%00010), Ch. 10, 18, App. F
- **P_DAC_NOISE** - DAC noise output (%00001), Ch. 18, App. F
- **P_EVENTS_TICKS** - Event timing (%10010), Ch. 13, App. F
- **P_FILT0_AB** through **P_FILT3_AB** - Input filtering, Ch. 2, 4
- **P_HIGH_FAST** - Fast high drive, Ch. 6
- **P_HIGH_FLOAT** - Float high (open-drain), Ch. 6
- **P_HIGH_TICKS** - Measure high time (%10001), Ch. 13, App. F
- **P_INVERT_A** - Invert A-input, Ch. 2, App. B
- **P_INVERT_B** - Invert B-input, Ch. 2, App. B
- **P_INVERT_IN** - Invert IN bit, Ch. 2, App. B
- **P_INVERT_OUTPUT** - Invert output, Ch. 2, App. B
- **P_LEVEL_A** - Level comparison modes, Ch. 2, 12
- **P_LOCAL_A** - Select local pin for A, App. B
- **P_LOCAL_B** - Select local pin for B, App. B
- **P_LOGIC_A** - Logic level input, Ch. 2, 12
- **P_LOW_FAST** - Fast low drive, Ch. 6
- **P_LOW_FLOAT** - Float low (high-Z), Ch. 6
- **P_MINUS1_A** through **P_MINUS3_A** - A-input from pin-N, App. B
- **P_MINUS1_B** through **P_MINUS3_B** - B-input from pin-N, App. B
- **P_NCO_DUTY** - NCO variable duty (%00111), Ch. 8, App. F
- **P_NCO_FREQ** - NCO 50% duty (%00110), Ch. 8, App. F
- **P_NORMAL** - Normal I/O mode (%00000), Ch. 2, 6, App. F
- **P_OE** - Output enable (TT=%01), Ch. 2, 3, App. B
- **P_OUTBIT_A** - OUT bit to A-input, App. B
- **P_OUTBIT_B** - OUT bit to B-input, App. B
- **P_PERIODS_HIGHS** - High time for periods (%10100), Ch. 15, App. F
- **P_PERIODS_TICKS** - Time for periods (%10011), Ch. 15, App. F
- **P_PLUS1_A** through **P_PLUS3_A** - A-input from pin+N, App. B
- **P_PLUS1_B** through **P_PLUS3_B** - B-input from pin+N, App. B
- **P_PULSE** - Pulse output (%00100), Ch. 7, App. F
- **P_PWM_SAWTOOTH** - Sawtooth PWM (%01001), Ch. 9, App. F
- **P_PWM_SMPS** - SMPS PWM (%01010), Ch. 9, App. F
- **P_PWM_TRIANGLE** - Triangle PWM (%01000), Ch. 9, App. F
- **P_QUADRATURE** - Quadrature encoder (%01011), Ch. 14, App. F
- **P_REG_UP** - Gated increment (%01100), Ch. 14, App. F
- **P_REG_UP_DOWN** - Up/down counter (%01101), Ch. 14, App. F
- **P_REPOSITORY** - Inter-cog data (%00001), Ch. 18, App. F
- **P_SCHMITT_A** - Schmitt trigger A, Ch. 2, 12
- **P_STATE_TICKS** - Time both states (%10000), Ch. 13, App. F
- **P_SYNC_IO** - Synchronous I/O, Ch. 2, App. B
- **P_SYNC_RX** - Sync serial receive (%11101), Ch. 17, App. F
- **P_SYNC_TX** - Sync serial transmit (%11100), Ch. 11, App. F
- **P_TRANSITION** - Transition output (%00101), Ch. 7, App. F
- **P_TRUE_A** - Non-inverted A, App. B
- **P_TRUE_B** - Non-inverted B, App. B
- **P_TT_00** through **P_TT_11** - TT bit values, App. B
- **P_USB_PAIR** - USB differential (%11011), Ch. 19, App. F
- **Parity** - Software implementation, Ch. 11
- **Period measurement** - Modes %10011-%10111, Ch. 15
- **Periodic mode** - X>0 for counting, Ch. 14
- **Phase accumulator** - NCO Z register, Ch. 8
- **Phase synchronization** - NCO X[31:16], Ch. 8
- **PINFLOAT** - Float pin (Spin2), Ch. 1, 4, 6
- **PINHIGH** - Drive pin high (Spin2), Ch. 1, 4, 6
- **PINLOW** - Drive pin low (Spin2), Ch. 1, 4, 6
- **PINTOGGLE** - Toggle pin (Spin2), Ch. 1
- **PINREAD** - Read pin or IN flag (Spin2), Ch. 1, 4, 5, 12
- **PINSTART** - Configure and start (Spin2), Ch. 5
- **PINWRITE** - Write pin value (Spin2), Ch. 1, 6
- **PRNG dithering** - Random DAC dither, Ch. 10, 18
- **Pull-up/pull-down** - drive-strength rungs, not resistors: P_HIGH_15K, P_LOW_15K, etc., Ch. 2, 6
- **Pulse measurement** - P_HIGH_TICKS, Ch. 13
- **Pulse output** - P_PULSE mode, Ch. 7
- **PWM** - Pulse Width Modulation, Ch. 9
- **PWM dithering** - Deterministic DAC dither, Ch. 10, 18

### Q

- **Quadrature encoder** - P_QUADRATURE (%01011), Ch. 14
- **Quantization error** - Measurement accuracy, Ch. 13

### R

- **RDPIN** - Read Z, clear IN (PASM2), Ch. 4
- **Repository** - P_REPOSITORY (%00001), Ch. 18
- **Resolution** - ADC bits Ch. 16, PWM bits Ch. 9
- **RPM measurement** - Pulse counting Ch. 14, period timing Ch. 15
- **RQPIN** - Read Z, keep IN (PASM2), Ch. 4
- **RS-232** - Inverted serial, Ch. 11, 17

### S

- **Sample period** - ADC X register, Ch. 16
- **Sample rate** - ADC calculation, Ch. 16, App. C
- **Sawtooth PWM** - P_PWM_SAWTOOTH, Ch. 9
- **Schmitt trigger** - P_SCHMITT_A, Ch. 2, 12
- **Servo control** - PWM at 50 Hz, Ch. 9
- **SINC2 filter** - ADC filter mode, Ch. 16
- **SINC3 filter** - ADC filter mode, Ch. 16
- **Smart pin** - Hardware-autonomous I/O, Ch. 1, 3
- **SMPS** - Switch-mode power supply, Ch. 9
- **SPI** - Synchronous serial, Ch. 11, 17
- **Square wave** - NCO 50% duty, Ch. 8
- **Start bit** - Async serial framing, Ch. 11, 17
- **State timing** - P_STATE_TICKS, Ch. 13
- **Stop bit** - Async serial framing, Ch. 11, 17
- **Synchronous serial** - SPI modes, Ch. 11, 17
- **sysclk** - System clock frequency, Ch. 1

### T

- **TESTP** - Test pin or IN flag (PASM2), Ch. 1, 4, 12
- **Three-phase** - NCO phase synchronization, Ch. 8
- **Timeout detection** - P_EVENTS_TICKS, Ch. 13
- **Timing measurement** - Modes %10000-%10010, Ch. 13
- **Transition output** - P_TRANSITION, Ch. 7
- **Triangle PWM** - P_PWM_TRIANGLE, Ch. 9
- **Trigger, hysteretic** - ADC scope, Ch. 16
- **TT bits** - DIR/OUT control, Ch. 2, 3, App. B

### U

- **UART** - Async serial, Ch. 11, 17
- **Up/down counter** - P_REG_UP_DOWN, Ch. 14
- **USB** - P_USB_PAIR (%11011), Ch. 19

### V

- **Velocity measurement** - Quadrature periodic mode, Ch. 14
- **Voltage, DAC** - Output calculation, Ch. 10, App. C

### W

- **Watchdog** - Timeout detection, Ch. 13
- **WRPIN** - Write mode (PASM2), Ch. 4
- **WXPIN** - Write X (PASM2), Ch. 4
- **WYPIN** - Write Y (PASM2), Ch. 4

### X

- **X register** - Smart pin configuration, Ch. 3, 4

### Y

- **Y register** - Smart pin parameter, Ch. 3, 4

### Z

- **Z register** - Smart pin accumulator/result, Ch. 3, 4


*References are to chapter numbers and appendices.*

