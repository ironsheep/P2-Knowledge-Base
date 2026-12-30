# Chapter 5: Special Hardware Overview

The P2 includes specialized hardware subsystems that extend beyond basic instruction execution. Understanding these subsystems enables advanced applications: the CORDIC coprocessor accelerates mathematical operations, smart pins provide programmable I/O peripherals, the streamer enables high-speed data movement, events support responsive programming, hardware locks coordinate multi-cog applications, and debug hardware assists development. This chapter provides an overview of each subsystem; detailed instruction usage is covered in Part II, and complete subsystem documentation is available in specialized manuals.


## 5.1 CORDIC Coprocessor {#cordic-overview}

The CORDIC (Coordinate Rotation Digital Computer) coprocessor provides hardware-accelerated mathematical operations. While the P2's instruction set includes basic arithmetic, the CORDIC handles operations that would otherwise require hundreds of instructions: 32×32-bit multiplication producing 64-bit results, division with quotient and remainder, square root extraction, trigonometric computations, and logarithmic functions. The CORDIC operates as a pipelined coprocessor—code initiates an operation, performs other useful work for 55 clock cycles while the CORDIC computes, then retrieves the results.

### 5.1.1 CORDIC Capabilities

The CORDIC provides eight categories of operations, each accessed through dedicated instructions:

| Operation | Instruction | Output |
|-----------|-------------|--------|
| Multiply | [QMUL](#qmul) | 64-bit product (low 32 bits in X, high 32 bits in Y) |
| Divide | [QDIV](#qdiv) | Quotient in X, remainder in Y |
| Fractional divide | [QFRAC](#qfrac) | Fractional quotient in X, remainder in Y |
| Square root | [QSQRT](#qsqrt) | Integer square root in X |
| Rotate | [QROTATE](#qrotate) | Rotated X coordinate, rotated Y coordinate |
| Vector | [QVECTOR](#qvector) | Magnitude in X, angle in Y (Cartesian to polar) |
| Logarithm | [QLOG](#qlog) | Base-2 logarithm (5:27 fixed-point) in X |
| Exponential | [QEXP](#qexp) | Base-2 exponential 2^x^ (inverse of QLOG) in X |

Each operation produces one or two 32-bit results, retrieved through [GETQX](#getqx) and [GETQY](#getqy) instructions. QMUL returns the full 64-bit product, which fixed-point arithmetic uses directly.

### 5.1.2 CORDIC Operation Flow

CORDIC operations follow a three-step pattern: issue the operation, wait for computation, retrieve results. The critical timing constraint is the 55-clock computation period—if GETQX or GETQY executes before the result is ready, the cog stalls until it becomes available (see §5.1.5). An empty/undefined return occurs only when no operation is in progress at all.

```pasm2
        qmul    multiplicand, multiplier    ' Start 32x32 multiply
        ' ... 55 clocks of other useful work ...
        getqx   product_lo                  ' Get low 32 bits
        getqy   product_hi                  ' Get high 32 bits
```

Efficient code interleaves CORDIC computations with other processing, keeping the cog productive while the coprocessor works.

### 5.1.3 CORDIC Pipelining

The CORDIC is a fully pipelined, shared resource accessed through hub rotation—the same arbitration mechanism used for hub RAM. Each cog receives a CORDIC access slot every 8 clocks. The pipeline is 54 stages deep; results are available 55 clocks after the command (1 clock to enter the pipeline, 54 clocks to process). A cog can therefore have several operations in flight: with commands 8 clocks apart, up to 7 in a batch that is filled and then read out, and 8 in a continuous stream. This deep pipelining enables sustained high throughput when processing multiple values.

Results are not queued. Each of the X and Y results holds the latest to arrive, and one not read before the next arrives is overwritten, with no flag.

### 5.1.4 The Pipeline Phases

Effective CORDIC usage follows a three-phase pattern: fill, steady-state, and drain.

The three listings below form one routine that multiplies each long in a cog-register array by `gain` and totals the low 32 bits of the products. `index` starts at 0, `total` starts at 0, `value_step` holds `(1 << 9) + values`, and `count` holds the array length minus 6, which is at least 1.

**Fill Phase:** Submit multiple operations before expecting any results:

```pasm2
        ' Fill phase - issue the first 6 operations
        rep     @.fill_end, #6
        alts    index, value_step           ' Next S = values[index++]
        qmul    gain, 0-0
.fill_end
```

**Steady-State Phase:** Retrieve one result and submit one new operation on each pass. This phase achieves maximum throughput—one result per 8 clocks:

```pasm2
        ' Steady state - retrieve oldest, submit next
        rep     @.steady_end, count
        getqx   result_lo
        add     total, result_lo
        alts    index, value_step
        qmul    gain, 0-0
.steady_end
```

**Drain Phase:** After submitting the final operation, retrieve the remaining results without submitting new operations:

```pasm2
        ' Drain phase - retrieve the last 6 results
        rep     @.drain_end, #6
        getqx   result_lo
        add     total, result_lo
.drain_end
```

A steady-state pass must use no more than 8 instruction clocks, counting the command as 2. A pass of 10 or more clocks takes 16, and results of commands given 8 clocks apart are then lost. REP adds no clocks per pass in cog or LUT execution, whereas DJNZ takes 4 clocks when it jumps. When reading a result and issuing the next command takes more than 8 clocks, work in batches (§5.1.6). With interrupts enabled, the whole routine is shielded (§5.1.8).

### 5.1.5 Result Retrieval Timing

If a result has not arrived when GETQX or GETQY executes, the cog stalls for 2 to 58 clocks until it does. Results arrive in the order the commands were issued, but each is held only until the next one arrives. With several commands in flight, each command's results are read before the next command's results arrive, so the clocks between the reads are counted.

POLLQMT reads and clears the QMT event flag. QMT is set only *after* a GETQX or GETQY has already executed with no result available and none in progress—it records an erroneous early read rather than forecasting whether a pending result is ready, so it cannot be polled before a read to avoid stalling. To keep the cog from stalling, structure the pipeline explicitly using the fill/steady/drain pattern shown above.

The CORDIC generates event 15 when GETQX or GETQY executes with no results available. This event can trigger an interrupt or be polled, useful for detecting programming errors where retrieval occurs before any operations were issued.

### 5.1.6 Practical Pipelining Example

This example rotates an array of coordinate pairs by a fixed angle. A rotation takes a pair of operands and returns a pair of results, too much work to read one result and issue the next command within 8 clocks, so the pipeline works in batches of up to seven:

```pasm2
' Rotate 16 coordinate pairs by a fixed angle (cog or LUT execution).
' Input:  point_array (16 pairs of X,Y longs), angle
' Output: rotated coordinates written back to the same array
'
' THE RULE: no hub access inside either CORDIC loop. Block-read the
' inputs into cog registers, keep fill and read register-only, then
' block-write the results back.
rotate_points
        setq    #32-1                       ' 16 pairs = 32 longs
        rdlong  pts, ##point_array          ' one burst: hub -> cog

        mov     src, #0                     ' input cursor (cog)
        mov     dst, #0                     ' output cursor (cog)
        mov     left, #16                   ' pairs still to rotate
.batch
        mov     n, left
        fle     n, #7                       ' at most 7 per batch
        stalli                              ' no interrupts in a batch

        ' Fill - one rotation every 8 clocks. Register-only.
        rep     @.fill_end, n
        altd    src, ystep                  ' D = this pair's Y
        setq    0-0                         ' Y to the Q register
        altd    src, xstep                  ' D = this pair's X, src += 2
        qrotate 0-0, angle
.fill_end
        ' Read - one result pair every 8 clocks. Register-only.
        rep     @.read_end, n
        altd    dst, rstep
        getqx   0-0                         ' rotated X, dst += 1
        altd    dst, rstep
        getqy   0-0                         ' rotated Y, dst += 1
.read_end
        allowi
        sub     left, n         wz
  if_nz jmp     #.batch

        setq    #32-1                       ' one burst: cog -> hub
        wrlong  pts, ##point_array
        ret

ystep   long    pts + 1                     ' base = pts+1, no step
xstep   long    (2 << 9) + pts              ' base = pts, step 2
rstep   long    (1 << 9) + pts              ' base = pts, step 1
```

The routine is called from cog or LUT code, and `pts` reserves 32 longs. The `##point_array` hub address assumes a PASM-only program. Results overwrite the input buffer in place, which is safe because each batch reads all its inputs before writing its results.

::: hardware
**Keep hub access out of both CORDIC loops.** This is the difference between a pipeline that works and one that silently returns wrong numbers. Measured on P2 silicon at 200 MHz: a `RDLONG` inside the fill loop began losing results at a fill depth of **2**; a register-only fill with a `WRLONG` in the drain began losing them at **3**; register-only REP loops of at most 8 instruction clocks per pass, with hub I/O batched outside, stayed correct through a depth of **7**.

The failure is silent and it is not a missing result — it is a *wrong* one. The result is a full array of plausible-looking coordinates, some fraction of which are stale. Nothing faults, no flag is set, and `QMT` does not help: it records an erroneous early read after the fact rather than warning of it in advance.

The cause is timing: each result must be read before the next one arrives. A fill or read loop that cannot keep that pace loses results, so both loops stay within 8 instruction clocks per pass and the hub work stays outside them.
:::

The payoff is that the CORDIC's 55-clock latency is paid once per batch rather than once per point: while one rotation is being retrieved, others are already in flight. The hub traffic costs two burst transfers for all 16 points instead of a read and a write per point.

### 5.1.7 CORDIC Instructions Reference

**Command Instructions:** [QMUL](#qmul), [QDIV](#qdiv), [QFRAC](#qfrac), [QSQRT](#qsqrt), [QROTATE](#qrotate), [QVECTOR](#qvector), [QLOG](#qlog), [QEXP](#qexp)

**Result Retrieval:** [GETQX](#getqx), [GETQY](#getqy)

Full instruction details, including operand formats and result interpretations, appear in Part II under each instruction's entry.

### 5.1.8 Protecting Critical CORDIC Sequences

**Note:** This section applies to PASM2 code with interrupts enabled.

With interrupts enabled, an interrupt routine can take enough clocks that an overlapped result is overwritten before it is read, or can issue CORDIC commands whose results replace a pending one.

The P2 provides a simple protection mechanism using REP with a single iteration:

```pasm2
' Protect CORDIC operation from interrupts
        rep     @.protect, #1         ' Block is shielded from interrupts
        qmul    multiplicand, multiplier
        ' ... other work (up to 55 clocks) ...
        getqx   result_lo
        getqy   result_hi
.protect
```

This idiom works because a REP block is automatically shielded from interrupts, including non-stallable debug interrupts—even with just one iteration. The entire sequence from QMUL through GETQY executes without interruption. A pending interrupt is allowed to branch once REP is no longer active and the other branch conditions are met.

**When protection is necessary** (interrupts enabled):

- **Overlapped commands:** Several commands in flight, including batches and fill-steady-drain sequences
- **CORDIC use in an interrupt routine:** Any operation in that cog, because one result pair serves both the routine and the interrupted code

**When protection is unnecessary:**

- **No interrupts enabled:** SETINTx not used
- **Single operations:** One command whose results are read before the next, in a cog whose interrupt routines do not use the CORDIC

For longer critical sequences, use a large REP block count with one iteration:

```pasm2
' Extended interrupt-shielded block
        rep     #99, #1               ' Up to 99 instructions, 1 iteration
        qsqrt   value, #0             ' Each result is read before the
        getqx   root                  '  next command
        qlog    value
        getqx   log_value
        qexp    value
        getqx   exp_value
_ret_   mov     output, root          ' REP ends at _ret_
```

The count of 99 exceeds the instructions present, and the block, with its interrupt shield, ends at the first `ret`, `_ret_`, or branch instruction. A REP inside a REP block replaces the outer block, so a sequence built from REP loops is shielded with STALLI and ALLOWI instead, as in §5.1.6.


## 5.2 Smart Pins

The P2 provides 64 smart pins, one per I/O pin, each containing a complete programmable peripheral. A single smart pin holds one mode at a time: it can implement a UART transmitter or a UART receiver — asynchronous serial transmit and asynchronous serial receive are separate modes, so a full UART takes two pins — generate PWM signals, measure pulse widths, read quadrature encoders, or convert analog signals. Each smart pin contains local state machines, DAC and ADC hardware, timing circuits, and configuration registers, all controlled through PASM2 instructions. The smart pin architecture offloads I/O processing from the cog, allowing precise timing and continuous operation without software intervention.

### 5.2.1 Smart Pin Architecture

Each smart pin integrates multiple hardware components that work together to implement various I/O functions:

- **Configurable I/O circuitry:** Independently selectable drive strength for the high and low side of the output driver, plus high-impedance (floating) mode
- **Mode selection logic:** 32 distinct operating modes covering digital, analog, serial, and timing applications
- **Local state machine:** Autonomous operation once configured, generating events when data is ready
- **DAC hardware:** 8-bit digital-to-analog converter for analog output and sigma-delta modulation
- **ADC hardware:** Analog-to-digital conversion using sigma-delta and comparator techniques
- **Timing hardware:** Counters and comparators for precise edge detection and pulse generation

Drive strength deserves a closer look, because the P2 has no separate programmable pull-up or pull-down resistors. The high side and the low side of each pin's driver each select one rung of the same eight-rung ladder, running from a fast digital drive down to float, and the two sides are selected independently—a pin can drive hard one way and weakly the other. A resistive rung *is* the pull: `P_HIGH_15K` with `DIR=1` and `OUT=1` presents a 15 kΩ path to VIO, which is a pull-up in every sense that matters to the circuit. One caveat governs all of it—a drive selection is a property of *driving*. With DIR low, the pin is simply a high-impedance input and the selection does nothing.

Once configured, a smart pin operates independently of the cog—a UART smart pin transmits and receives bytes, a PWM smart pin generates continuous waveforms, an encoder smart pin tracks position changes, all without ongoing cog attention. The cog interacts with smart pins only when new data arrives or new output is needed.

### 5.2.2 Smart Pin Modes

Smart pins support 32 distinct modes organized into functional categories. Each mode transforms the pin into a specialized peripheral:

| Category | Example Modes | Typical Applications |
|----------|---------------|----------------------|
| Digital I/O | Long repository, pulse/cycle output, A-input edge counting | Holding values, pulse bursts, event counting |
| Serial | Asynchronous and synchronous serial transmit/receive, USB | Communication with peripherals and other systems |
| PWM | PWM triangle, PWM sawtooth, PWM SMPS | Motor control, LED dimming, audio generation |
| Analog | DAC noise and dither, ADC sample/filter, ADC scope | Sensor interfacing, analog signal generation |
| Timing | Period measurement, pulse width measurement, timeout | Frequency measurement, event timing, watchdog |
| Quadrature | Quadrature encoder input | Rotary encoder reading, motor position feedback |

Mode selection determines the pin's complete behavior: input vs. output, edge sensitivity, data format, timing parameters, and event generation. The mode value, written through WRPIN, configures all aspects of the smart pin's operation.

### 5.2.3 Smart Pin Instructions

Smart pin operation involves three phases: configuration, communication, and direction/output control. PASM2 provides dedicated instructions for each phase.

**Configuration Instructions:**

Configuration establishes the smart pin's operating mode and parameters:

- **WRPIN** - Write pin mode (selects one of 32 operating modes)
- **WXPIN** - Write X parameter (mode-specific configuration value)
- **WYPIN** - Write Y parameter (mode-specific configuration value or output data)

The three-register configuration pattern (mode, X, Y) provides each mode with sufficient parameters. For example, UART mode uses X for bit timing and Y for transmit data; PWM mode uses X for period and Y for duty cycle.

A smart pin is configured while its DIR bit is low, which holds it in reset: DIRL, then WRPIN, WXPIN and WYPIN, then DIRH. A WRPIN while DIR is high gives unpredictable behavior. Some modes take WXPIN or WYPIN only after DIRH.

**Communication Instructions:**

Communication instructions transfer data between the cog and smart pin:

- **RDPIN** - Read smart pin data and acknowledge (clears ready flag)
- **RQPIN** - Read smart pin data without acknowledge (preserves ready flag)
- **AKPIN** - Acknowledge only (clears ready flag without reading)

The read-and-acknowledge pattern prevents missing data. A smart pin sets its ready flag when new data arrives; RDPIN retrieves the data and clears the flag in one atomic operation. RQPIN allows checking values without consuming data, useful for monitoring inputs.

**Direction and Output Control Instructions:**

Direction and output control manage the physical pin state. The P2 provides four instruction families (DIR, OUT, FLT, DRV), each with eight suffix variants (L, H, C, NC, Z, NZ, NOT, RND):

- **DIR** family - Set pin direction (input vs. output); on a smart pin, DIR low holds it in reset and DIR high enables it
- **OUT** family - Set output value (when pin is output)
- **FLT** family - Float pin to high-impedance (tri-state)
- **DRV** family - Drive pin (opposite of float)

Each family includes suffix variants: `L` (DIR/OUT bit := 0), `H` (:= 1), `C` (:= C flag), `NC` (:= !C flag), `Z` (:= Z flag), `NZ` (:= !Z flag), `NOT` (toggle the bit), `RND` (:= a random bit). This provides fine-grained control: `DIRL` forces the pin to input (DIR=0), while `DIRZ` sets the pin's direction to the current Z flag value (Z == 1 → output, Z == 0 → input).

The BIT family (BITL, BITH, BITC, BITNC, BITZ, BITNZ, BITNOT, BITRND) applies the same eight suffix variants to a bit of a destination register rather than a pin—the register-bit counterpart of these pin-control families.

### 5.2.4 Smart Pin Documentation

Smart pin modes vary significantly in configuration and operation. The mode value, X parameter, and Y parameter have different meanings for each mode—UART mode parameters differ completely from PWM mode parameters. Complete smart pin mode documentation, including configuration values, timing diagrams, and usage examples, appears in the **P2 I/O & Smart Pins User Guide** (`p2-io-and-smart-pins-user-guide`). That guide provides essential reference material for smart pin programming.


## 5.3 Streamer {#streamer-overview}

The streamer provides DMA-like high-speed data movement between hub memory and I/O pins. While smart pins handle byte-level serial I/O, the streamer moves bulk data between hub memory and pins at the system clock rate. The streamer operates autonomously once configured, fetching data from hub memory and delivering it to output pins (or capturing from input pins) without cog intervention. This frees the cog to perform computations while data flows continuously.

### 5.3.1 Streamer Capabilities

Typical uses:

- **RGB/pixel streaming:** Driving LED panels, VGA displays, or other parallel pixel interfaces requiring continuous refresh
- **ADC/DAC streaming:** Audio applications where sample streams flow continuously between hub memory and audio hardware
- **Waveform generation:** Creating analog waveforms through DAC output, including modulated signals
- **High-speed data acquisition:** Capturing parallel data from external ADCs or digital sensors

Once initialized with a hub memory address and transfer parameters, the streamer fetches and outputs data without further cog involvement. The cog can prepare the next buffer, perform signal processing on captured data, or execute unrelated tasks while the streamer handles data movement.

### 5.3.2 Streamer Instructions

Streamer operation involves configuration, initiation, and control. The instruction set provides precise control over transfer timing and data flow.

**Configuration and Control:**

- **SETXFRQ** - Set streamer frequency as a fraction of the system clock (controls output sample rate; see [SETXFRQ](#setxfrq))
- **XINIT** - Initialize streamer transfer (configures mode and starts first transfer)
- **XCONT** - Buffer a new streamer command to issue on the current command's final NCO rollover, continuing the phase accumulator
- **XZERO** - Buffer a new streamer command to issue on the current command's final NCO rollover, zeroing the phase accumulator
- **XSTOP** - Stop streamer (halts transfer operation)

The typical pattern initializes the streamer with XINIT for the first buffer, then uses XCONT to chain subsequent buffers. SETXFRQ establishes the output timing, critical for audio sample rates or display refresh timing. XZERO resets the NCO phase at a command boundary, which keeps line-to-line timing identical when the NCO fraction is inexact — at 1/3 of the system clock the SETXFRQ value `$2AAA_AAAB` is not exact, and clearing the phase each line prevents the one-clock glitch that would otherwise appear as the error accumulates. XCONT is used for segments within a line.

### 5.3.3 Streamer Modes

The streamer supports multiple operating modes, each optimized for specific data transfer patterns:

| Mode family | Data path | Typical Application |
|------|---------|---------------------|
| Immediate to LUT to pins/DACs | The command's own long is unpacked, each field indexes the LUT | Small repeating patterns through a palette |
| Immediate to pins/DACs | The command's own long is unpacked straight across pins and DAC channels | Fixed test patterns, static drive |
| RDFAST to LUT to pins/DACs | Hub data via the FIFO, each field indexing the LUT | Paletted video, gamma correction |
| RDFAST to pins/DACs | Hub data via the FIFO, split straight across pins and DAC channels | Parallel data output, audio to DACs |
| RDFAST to RGB to pins/DACs | Hub pixels expanded to red/green/blue bytes | Component and digital video output |
| Pins to DACs/WRFAST | Pin states captured to hub via the FIFO | Logic capture, parallel data input |
| ADCs/pins to DACs/WRFAST | ADC samples captured to hub via the FIFO | Analog acquisition, scope capture |
| DDS/Goertzel | LUT-driven synthesis with SINC1 or SINC2 filtering on the ADC input | Frequency detection, tone decoding |

Mode selection appears in the XINIT instruction's mode parameter, along with configuration bits controlling data width, pin selection, and transfer direction. Each mode interprets its data differently: the LUT modes use each field as a lookup index, the RGB modes expand each pixel into red, green and blue bytes, and the plain pin/DAC modes split the data straight across pins and DAC channels.

### 5.3.4 Streamer Configuration

Streamer commands are built by combining mode constants using OR operations. The constants follow a naming convention that encodes the data flow:

- **X_IMM_** - Immediate data modes (data passed directly)
- **X_RFBYTE/RFWORD/RFLONG_** - Read from FIFO (hub RAM) with specified data width
- **X_..._WFBYTE/WFWORD/WFLONG** - Write to FIFO (hub RAM) for capture operations
- **X_DACS_** - DAC channel selection and configuration
- **X_PINS_ON/OFF** - Streamer drives, or does not drive, the pin group's output state. It is not the pin's output enable — `DIRH` is still what lets a pin drive.
- **X_WRITE_ON/OFF** - Captured data is, or is not, written to hub RAM. This is the same bit as X_PINS_ON, read according to the mode's direction.

The naming pattern `X_[source][size]_[pins]P_[dacs]DAC[bits]` describes the complete data path. In `X_RFBYTE_8P_2DAC4`, for instance, `RFBYTE` reads bytes from hub RAM, `8P` drives eight pins, and `2DAC4` feeds two DAC channels of four bits each — the last field is a channel count followed by a bit width, not two counts.

**Every X_* mode constant, with its value and description, appears in Appendix G (Streamer Mode Constants).** That appendix provides the detailed reference needed to configure the streamer for specific applications, including usage examples for video streaming, audio DAC output, and ADC capture.


## 5.4 Events and Interrupts

The P2 supports event-driven programming through a comprehensive event system. Events notify code when specific conditions occur: the System Counter passes target values, I/O pins match patterns, the streamer completes transfers, a CORDIC result is read when none is pending, or other cogs request attention. The P2 provides two response mechanisms: polling (checking event flags in code) and interrupts (automatic vectoring to handler code). The architecture favors polling—with 8 cogs available, dedicating one cog to event monitoring often provides better response than interrupt overhead. Interrupts remain available when needed, offering three priority levels for nested interrupt handling.

### 5.4.1 Event Sources

A cog monitors sixteen background events, numbered 0 through 15. The numbers matter: for events 1-15 they are also the codes SETINT1/2/3 take to select an interrupt source (§5.4.2), so this table doubles as that code list. Event 0 is the one exception, noted below the table.

| Event | Source | Typical Use |
|-------|--------|-------------|
| 0 — INT | An interrupt occurred (any of the three levels INT1/INT2/INT3) | Interrupt handling; each level's source is selected via SETINTx |
| 1-3 — CT1, CT2, CT3 | CT passed CT1, CT2 or CT3 | Periodic timing, scheduled events |
| 4-7 — SE1, SE2, SE3, SE4 | Selectable events | INA/INB pin bits, hub locks, LUT reads and writes |
| 8 — PAT | Pattern match on pins | Multi-pin state detection, port monitoring |
| 9 — FBW | FIFO block wrap | Set up next FIFO block at circular-buffer boundary (via FBLOCK) |
| 10 — XMT | Streamer took an XCONT or XZERO | Queue the next streamer command |
| 11 — XFI | Streamer finished (out of commands) | Wait for streamer completion |
| 12 — XRO | Streamer NCO rollover | Waveform/DDS timing (phase-accumulator overflow) |
| 13 — XRL | Streamer read LUT $1FF | LUT-wrap timing event |
| 14 — ATN | Attention requested with COGATN | Inter-cog communication |
| 15 — QMT | CORDIC read with no result available (pipeline-empty) | Detecting a premature/erroneous GETQX/GETQY read |

Only events 4-7 are programmable—those are the selectable events, configured by SETSE1-SETSE4. Events 0-3 and 8-15 have fixed meanings; the CT events 1-3 are set up with ADDCT1-ADDCT3 and the pattern event with SETPAT.

The XMT event is set when the streamer takes an XCONT or XZERO command. A lone XINIT, an idle streamer or an empty command buffer is not a dependable source: issue an XCONT or XZERO before relying on it. A perpetual ($FFFF) command with nothing buffered does not run out, so a program does not wait for XFI after XSTOP or after any other XINIT with a count of 0.

**Pitfall:** Event 0 and interrupt-source code 0 are not the same thing. As an *event*, 0 means "an interrupt occurred" and is pollable with POLLINT. As a *SETINTx source code*, 0 means `<off>`—the default on cog start for all three levels. Codes 1-15 map to events 1-15 exactly; only code 0 diverges.

Each event source sets a corresponding flag when its condition occurs. Code responds to events through wait instructions (blocking until event occurs), poll instructions (testing event flag without blocking), or interrupt configuration (automatic handler invocation). Every event has a Jxxx/JNxxx branch, and every event except 15 has a matching WAITxxx; there is no WAITQMT, because that event cannot occur while waiting.

### 5.4.2 Event Configuration

Event configuration establishes which conditions trigger events and how events invoke responses.

**Selectable Event Configuration:**

The four selectable events (SE1-SE4) can monitor various conditions:

- **SETSE1, SETSE2, SETSE3, SETSE4** - Configure selectable event sources

Each SETSE instruction selects one condition: a LUT read or write, a hub lock rising, falling or changing, or the INA/INB bit of a pin rising, falling, changing, low or high.

**Interrupt Configuration:**

Interrupt setup selects the event source and sets the handler address. Interrupt branches are allowed by default; STALLI and ALLOWI stall and allow them:

- **SETINT1, SETINT2, SETINT3** - Select the interrupt event source (4-bit code in Dest[3:0]). Codes 1-15 are the event numbers from the table in §5.4.1—`SETINT1 #4` makes SE1 trigger INT1, and `SETINT2 #14` makes an attention request from another cog trigger INT2. Code 0 means `<off>`, which is the default on cog start, so `SETINT1 #0` turns INT1 off again. The handler address is set separately by writing the IJMP1/2/3 registers ($1F4/$1F2/$1F0).
- **STALLI** - Stall interrupt branches indefinitely until ALLOWI executes
- **ALLOWI** - Allow any stalled and future interrupt branches to occur (default on cog start)

Each interrupt level (1, 2, 3) has independent configuration. Level 1 (INT1) has the highest priority and can interrupt levels 2 and 3; level 2 can interrupt level 3; level 3 (INT3), the lowest priority, can only interrupt normal (non-interrupt) execution. This provides priority-based interrupt handling when multiple urgent events require service. While an interrupt is waiting to branch and while its handler runs, further events at the same level are ignored, not held.

### 5.4.3 Event Waiting

Wait instructions block execution until the specified event occurs. The cog halts, consuming minimal power, until the event flag sets:

- **WAITSE1, WAITSE2, WAITSE3, WAITSE4** - Wait for selectable event
- **WAITINT** - Wait for any interrupt to occur
- **WAITCT1, WAITCT2, WAITCT3** - Wait for counter event
- **WAITATN** - Wait for attention (COGATN)
- **WAITPAT** - Wait for the pin pattern condition to become true (§4.5.3)
- **WAITFBW** - Wait for FIFO block wrap
- **WAITXMT, WAITXFI, WAITXRO, WAITXRL** - Wait for streamer event

Wait instructions provide deterministic event response—the next instruction executes immediately after the event occurs. This pattern works well for cogs dedicated to event handling, where blocking behavior is acceptable.

### 5.4.4 Event Polling

Poll instructions test event flags without blocking. If the event has occurred, the instruction sets condition flags; if not, execution continues immediately:

- **POLLSE1, POLLSE2, POLLSE3, POLLSE4** - Poll selectable event status
- **POLLINT** - Poll interrupt status
- **POLLCT1, POLLCT2, POLLCT3** - Poll counter event status
- **POLLATN** - Poll attention status
- **POLLPAT** - Poll pattern match status
- **POLLFBW** - Poll FIFO block wrap status
- **POLLXMT, POLLXFI, POLLXRO, POLLXRL** - Poll streamer event status
- **POLLQMT** - Poll CORDIC read-with-no-result status

Polling enables responsive event handling within loops. Code can check multiple events in sequence, responding to whichever occurred, without blocking on any single event:

```pasm2
                pollse1         wc          ' Test event SE1, C if occurred
        if_c    jmp     #handler                ' Branch to handler only if
                                                '  event fired
```

This pattern branches to handler code only when the event occurred. The event-branch family folds this poll-and-branch into a single instruction: JSE1–JSE4 jump when the selected event has fired, and their JNSE1–JNSE4 inverses jump when it has not—no separate flag test required.

### 5.4.5 Interrupt Philosophy

The P2's 8-cog architecture fundamentally changes interrupt philosophy. Traditional single-processor systems use interrupts because no other mechanism provides responsive event handling—the single processor must interrupt current work to handle urgent events. The P2 offers an alternative: dedicate a cog to event monitoring. A cog waiting for events responds immediately when events occur and needs no context save/restore. The cog dedicated to event handling becomes the "interrupt handler," continuously available.

Interrupts remain valuable in specific scenarios:

- **Emergency response:** Hardware failure detection requiring immediate response across all cogs
- **Resource constraints:** When 8 cogs are fully utilized and event handling must share a cog
- **Legacy patterns:** When porting code from single-processor architectures

When interrupts are necessary, the P2's three priority levels enable nested interrupt handling. A high-priority interrupt can preempt a low-priority handler, ensuring critical events receive immediate attention even during other interrupt processing.


## 5.5 Locks and Synchronization

The P2 provides 16 hardware locks for inter-cog synchronization. When multiple cogs access shared resources—hub memory data structures, smart pin configurations, or hardware peripherals—locks ensure mutual exclusion, preventing race conditions and data corruption. Hardware locks offer atomic test-and-set operations that software alone cannot provide. A cog attempting to acquire a held lock receives immediate notification rather than unknowingly accessing contested resources. The 16 locks let multiple cogs coordinate access to several shared resources.

### 5.5.1 Lock Operations

Four instructions manage the complete lock lifecycle: allocation, acquisition, release, and deallocation.

| Instruction | Purpose | Condition Flag Behavior |
|-------------|---------|------------------------|
| LOCKNEW | Allocate a new lock from the pool | C=0 if lock allocated, C=1 if pool empty |
| LOCKRET | Return a lock to the pool | Lock becomes available for reallocation |
| LOCKTRY | Try to acquire a lock | C=0 if already held/failed, C=1 if now acquired |
| LOCKREL | Release a held lock | Lock becomes available for other cogs |

The allocation model prevents lock ID conflicts. LOCKNEW returns a lock ID from the pool of available locks; LOCKRET returns the lock for reuse. This ensures lock IDs remain valid—if cog A allocates lock 5, no cog receives lock 5 from LOCKNEW until LOCKRET returns it.

A lock's *held* state and its *allocation* are separate, and different things clear them. The held state ends when the owner executes LOCKREL, when the owner cog is stopped or restarted (COGSTOP, COGINIT), or when any cog executes LOCKRET for the lock. The allocation ends only at LOCKRET, which any cog can execute. A cog that allocates a lock and then stops without LOCKRET therefore leaves the lock free to take but still allocated: the number stays unavailable to LOCKNEW until some cog returns it. Sixteen such leaks and LOCKNEW has nothing left to hand out. Every LOCKNEW needs a matching LOCKRET on every path out of the cog, error and shutdown paths included.

### 5.5.2 Lock Usage Pattern

Typical lock usage follows a three-phase pattern: allocate, acquire-use-release loop, deallocate:

```pasm2
                locknew lock_id         wc      ' Allocate lock from pool
        if_c    jmp     #no_locks               ' Handle pool exhaustion

critical_section
                locktry lock_id         wc      ' Try to acquire lock
        if_nc   jmp     #critical_section       ' Retry if lock held

                ' ... exclusive access to shared resource ...
                wrlong  data, hub_addr          ' Safe: lock is held

                lockrel lock_id                 ' Release for other cogs

                ' ... additional work ...
                djnz    passes, #critical_section  ' Repeat access cycle

                lockret lock_id                 ' Return lock to pool
```

The LOCKTRY/LOCKREL pair forms the critical section boundary. Between LOCKTRY success and LOCKREL, this cog has exclusive access—all other cogs executing LOCKTRY on the same lock will fail (C=0) until LOCKREL executes. The retry loop (`if_nc jmp #critical_section`) implements busy-waiting, appropriate when lock hold times are short.

### 5.5.3 Lock Synchronization Use Cases

Locks solve multiple classes of multi-cog coordination problems:

**Shared Data Structures:**

When multiple cogs read and modify hub memory data structures (queues, buffers, linked lists), locks prevent partial updates:

```pasm2
                locktry queue_lock      wc
        if_nc   jmp     #retry
                rdlong  head, queue_head        ' Read
                add     head, #1                ' Modify
                wrlong  head, queue_head        ' Write back
                lockrel queue_lock              ' Complete atomic update
```

Without the lock, two cogs might simultaneously read the same `head` value, increment independently, and write back the same result—losing one increment.

**Hardware Resource Arbitration:**

When multiple cogs share hardware resources (specific smart pin, display controller, audio output), locks coordinate exclusive access:

```pasm2
                locktry display_lock    wc      ' Acquire display
        if_nc   jmp     #retry
                ' ... draw graphics, write text ...
                lockrel display_lock            ' Release for other cogs
```

**Producer/Consumer Synchronization:**

Lock status serves as a signaling mechanism. A producer holds a lock while data is invalid; releasing the lock signals data ready. A consumer waits via LOCKTRY, acquiring the lock when data becomes valid.

The 16-lock limit rarely constrains applications—complex systems typically need fewer than 16 distinct critical sections. Applications requiring more synchronization points often combine locks with other mechanisms (event flags, shared memory flags) for fine-grained coordination.


## 5.6 XBYTE Bytecode Engine

XBYTE is a hardware bytecode dispatch mechanism. When a RET or _RET_ instruction returns to address $1FF, the hardware automatically fetches a bytecode from the FIFO, looks up a dispatch entry in LUT RAM, and branches to the handler routine. Total dispatch overhead is 6 clock cycles.

### 5.6.1 Dispatch Cycle

XBYTE executes as a phantom instruction triggered by returning to $1FF. The return does not pop the hardware stack, so repeated RET/_RET_ instructions fetch successive bytecodes.

| Clock | Phase | Activity |
|-------|-------|----------|
| 1 | go | RFBYTE bytecode, SKIPF #0 (last clock of the triggering RET/_RET_, not counted in overhead) |
| 2 | get | MOV PA,bytecode, RDLUT |
| 3 | go | RDLUT complete |
| 4 | get | EXECF begin |
| 5 | go | MOV PB,(GETPTR), MODCZ, branch |
| 6-7 | | Pipeline flush/reload |
| 8 | get | First instruction of handler |

A handler ending with `_RET_` adds 2 clocks, making the minimum cycle 8 clocks total.

### 5.6.2 LUT Entry Format

Each 32-bit LUT entry contains:

| Bits | Content |
|------|---------|
| [9:0] | Handler address in cog/LUT RAM |
| [31:10] | SKIPF pattern (22 bits) |

EXECF simultaneously branches and applies the skip pattern.

### 5.6.3 Configuration Summary

XBYTE is configured via `_RET_ SETQ {#}D` with $1FF on the stack:

| Mode | LUT Entries | Index Source |
|------|-------------|--------------|
| Full 8-bit | 256 | bytecode[7:0] |
| 7-bit | 128 | bytecode[6:0] or [7:1] |
| 6-bit | 64 | bytecode[5:0] or [7:2] |
| 5-bit | 32 | bytecode[4:0] or [7:3] |
| 4-bit | 16 | bytecode[3:0] or [7:4] |

Smaller modes conserve LUT space. A compressed mode allows mixing individual and shared handlers.

### 5.6.4 Handler Requirements

- **Location:** Cog RAM ($000-$1FF) or LUT RAM ($200-$3FF)
- **Exit:** Must end with RET or _RET_
- **Registers:** PA contains bytecode value; PB contains FIFO pointer
- **FIFO:** The bytecodes arrive through the FIFO, which hub execution and any other FIFO use take over. A handler that does either, or that changes the stream, restarts it with `RDFAST #0` at the next bytecode address.

**See:** SETQ, SETQ2 for configuration; EXECF, SKIPF for dispatch mechanism; RFBYTE, RDFAST for FIFO operations; GETBRK for debugging state


## 5.7 Boot Process

When the P2 powers on or receives a hardware reset, it begins a deterministic boot sequence that loads and executes user code. Understanding this sequence is essential for embedded applications—it explains why programs must configure the clock, how the chip finds the user code, and what state the hardware is in when the program starts executing.

### 5.7.1 Initial Chip State

At reset, the P2 initializes to a known state before any user code executes:

| Resource | Initial State |
|----------|---------------|
| Clock source | RCFAST (internal RC oscillator, 20 to 30 MHz, nominally ~24 MHz) |
| All cogs | Stopped (except cog 0) |
| Hub RAM | Undefined contents |
| I/O pins | High-impedance (floating) |
| 64-bit counter | Cleared to zero |
| PRNG | Seeded with thermal noise |

The internal RC oscillator (RCFAST) provides the initial clock. This oscillator is guaranteed to run at least 20 MHz under all conditions, ensuring reliable serial communication during boot. The exact frequency varies with temperature and manufacturing, typically ~24 MHz. Programs requiring precise timing must configure an external crystal or the PLL after boot.

The boot ROM seeds the Xoroshiro128** pseudo-random number generator. The ROM reads thermal noise from pin 63 (configured in ADC calibration mode) fifty times, using each 31-bit sample to seed the PRNG through HUBSET. The generator is therefore seeded before user code starts, and a program need not seed it again.

### 5.7.2 Boot Source Selection

The P2 determines its boot source from external resistors on pins P59-P61. The resistors alone set the choice; no program configuration is involved.

| P61 | P60 | P59 | Boot Behavior |
|-----|-----|-----|---------------|
| none | none | none | Serial only (60s window), then shutdown |
| none | none | pull-down | Shutdown at once: no serial, no boot memory |
| pull-up | any | none | Serial 100 ms window or SPI flash; if flash fails, SD card (P60 pull-up) or serial 60s |
| pull-up | any | pull-down | SPI flash (fast boot), no serial; if flash fails, SD card (P60 pull-up) or shutdown |
| none | pull-up | none | SD card; serial 60s on failure |
| none | pull-up | pull-down | SD card; shutdown on failure |
| any | any | pull-up | Serial only (60s window); no flash or SD boot |

In the P61 and P60 columns only a pull-up matters; "none" includes a pull-down. After a flash failure, a failed SD card boot is followed by the same outcome as no card.

The boot ROM tests the resistors in software. At every reset it drives P59 low for more than 1 µs, floats it, and samples it more than 5 µs later; without a pull-up there, it tests P61 the same way, and P60 when P61 has no pull-up or the flash holds no program. A device wired to P59 therefore sees a low pulse at every reset, and a pull-up on P61 also causes the ROM to probe the flash on P58-P61. Development boards typically include jumpers or switches to select boot mode; production designs hard-wire the appropriate resistor configuration.

### 5.7.3 Boot Pin Assignments

The boot process uses pins P58-P63 for communication with external boot sources:

**Serial Boot (P62-P63):**

| Pin | Function | Direction |
|-----|----------|-----------|
| P63 | Serial RX | Input |
| P62 | Serial TX | Output |

**SPI Flash Boot (P58-P61):**

| Pin | Function | Direction |
|-----|----------|-----------|
| P61 | Chip Select (active low) | Output |
| P60 | Clock | Output |
| P59 | Data Out (MOSI) | Output |
| P58 | Data In (MISO) | Input |

**SD Card Boot (P58-P61):**

| Pin | Function | Direction |
|-----|----------|-----------|
| P61 | Clock | Output |
| P60 | Chip Select (active low) | Output |
| P59 | Data Out (MOSI) | Output |
| P58 | Data In (MISO) | Input |

After boot completes, ROM control of these pins ends and user code takes over. However, the boot source hardware typically remains physically connected:

- **SPI Flash (P58-P61):** The flash chip remains attached. User programs commonly continue using these pins to access flash storage for code snippets, lookup tables, audio files, or data logging.
- **SD Card (P58-P61):** The SD card socket remains attached. User programs commonly continue using these pins for file system access.
- **Serial (P62-P63):** On development boards, these pins typically remain connected to the USB-serial interface for debugging and host communication.

The pins are available for user code to configure and use—but practical usage depends on what external hardware is connected to them.

### 5.7.4 The Boot Sequence

After reset, cog 0 loads and executes the boot ROM program (ROM_Booter.spin2). The boot sequence proceeds as follows:

**Step 1: Check P59**

A pull-up on P59 selects the serial loader (Step 4); flash and SD card are skipped.

**Step 2: Check for SPI Flash**

If an external pull-up is detected on P61, the booter attempts SPI flash boot:

1. Load the first 1024 bytes (256 longs) from SPI flash into hub RAM at $00000
2. Compute the 32-bit sum of these 256 longs
3. If the sum equals "Prop" ($706F7250), the data is valid:
   - Copy the 256 longs from hub to cog 0 registers $000-$0FF
   - If P59 is pulled down: execute immediately (`JMP #$000`)
   - Otherwise: wait for serial commands (100ms timeout), then execute

**Step 3: SD Card**

If no program loads from flash and P60 is pulled up, the booter attempts SD card boot.

**Step 4: Serial Loader Window**

If nothing has loaded and P59 is not pulled down, or P59 is pulled up, the booter enters serial loader mode; with P59 pulled down it shuts down instead:

1. Wait for serial commands on P63 (RX pin)
2. Auto-detect baud rate from incoming data (9600 to 2,000,000 baud)
3. Accept commands for up to 60 seconds
4. If a program loads: execute via `COGINIT #0,#0`
5. If timeout expires with no program: switch to RCSLOW (~20 kHz) and halt cog 0

**Step 5: Program Execution**

Once code is loaded, the booter launches it:

- For SPI/SD boot: `JMP #$000` executes code now in cog 0's registers
- For serial boot: `COGINIT #0,#0` relaunches cog 0 from hub address $00000

User code begins executing with the clock still in RCFAST mode, except code the serial loader starts after a `Prop_Clk` command, which starts at the clock that command set. The program must configure the desired clock source if different timing is required.

### 5.7.5 Serial Loading Protocol

The serial loader provides a text-based protocol for loading code during development. The protocol auto-detects baud rate by measuring bit timing from received characters, supporting rates from 9,600 to 2,000,000 baud.

**Auto-Baud Detection:**

The loader calibrates timing from ">" characters ($3E) in the data stream. Send "> " (greater-than followed by space) before the first command and periodically throughout data to maintain accurate baud detection against the drifting internal RC oscillator.

**Commands:**

| Command | Purpose |
|---------|---------|
| `Prop_Chk` | Verify communication, returns chip version |
| `Prop_Clk` | Configure clock source before loading |
| `Prop_Hex` | Load program data in hexadecimal format |
| `Prop_Txt` | Load program data in Base64 format |

Each command includes mask fields for selecting specific chips when multiple P2s share a serial bus. For single-chip loading, use zero masks: `Prop_Chk 0 0 0 0`.

**Data Validation:**

A `Prop_Hex` or `Prop_Txt` command ends with `~`, which runs the loaded data without verification, or with `?`, which first verifies a checksum: the loader replies `.` and runs the code, or replies `!` and waits for another command. The checksum is optional for a `~` load. It is one long, equal to "Prop" ($706F7250) minus the sum of all the data longs, placed anywhere in the data on a long boundary.

### 5.7.6 Clock Configuration After Boot

Except after a `Prop_Clk` command (§5.7.4), user code starts executing with the RCFAST clock source—an internal RC oscillator running at 20 MHz or more (nominally ~24 MHz). For applications requiring precise timing, configure an external crystal or the PLL early in the program. The following sequence assumes the chip is running on RCFAST:

```pasm2
' Configure 20 MHz crystal + PLL for 160 MHz operation
' Config word %1_DDDDDD_MMMMMMMMMM_PPPP_CC_SS:
'   enable=1, DDDDDD=div-1 (/1), MMMMMMMMMM=mult-1 (×8),
'   PPPP=%1111 (VCO/1), CC=%10 (15pF caps), SS=source (%00=RCFAST / %11=PLL)
                ' Enable crystal + PLL, stay in RCFAST while they stabilize
                hubset  ##%1_000000_0000000111_1111_10_00
                ' Wait at least 10ms for crystal + PLL to stabilize
                waitx   ##30_000_000/100
                ' Switch clock source to PLL output (now 160 MHz)
                hubset  ##%1_000000_0000000111_1111_10_11
```

The ASMCLK pseudo-instruction provides a convenient shorthand when using standard crystal configurations. It generates the appropriate HUBSET sequence based on the clock setup symbols the program defines (`_clkfreq`, `_xtlfreq`, `_xinfreq`, `_rcslow`, `_rcfast`).

**Why Clock Setup Is Required:**

The boot ROM cannot know what clock source the hardware provides. Some boards use 20 MHz crystals, others use 25 MHz, and some applications run directly from the internal oscillator. By starting in RCFAST mode, the P2 boots reliably on any hardware. The program then configures the actual clock source appropriate for the design.

### 5.7.7 Rebooting from Software

The HUBSET instruction can trigger a hardware reset, returning the chip to the boot sequence:

```pasm2
                hubset  ##$1000_0000                ' Generate reset pulse,
                                                    '  reboot chip
```

This performs a full hardware reset—all cogs stop, all I/O returns to high-impedance, the clock reverts to RCFAST, and the boot ROM executes from the beginning. Use this for implementing watchdog recovery, firmware updates, or returning to the boot loader.


## 5.8 DEBUG Output

DEBUG is a compile-time directive that generates serial output code. When enabled, DEBUG statements transmit formatted data over the serial connection to the development host, where the debug window displays values, text, and graphical visualizations. A DEBUG build needs a clock of at least 10 MHz from a crystal or external input; it cannot run from RCFAST or RCSLOW.

### 5.8.1 Basic Usage

DEBUG statements output text strings and formatted values:

```pasm2
                debug("Starting motor control")     ' Text message
                debug("Speed: ", udec(speed))       ' Decimal value
                debug("Status: ", uhex_(status))    ' Hex without name
```

The serial connection typically runs at 2 Mbaud. When DEBUG is disabled via compiler option, statements generate no code.

### 5.8.2 Value Formatters

DEBUG provides formatters for numeric display. Each has unsigned (U prefix) and signed (S prefix) variants:

| Base | Formatters | Output Example |
|------|------------|----------------|
| Decimal | UDEC, SDEC | `counter = 42` |
| Hexadecimal | UHEX, SHEX | `addr = $400` |
| Binary | UBIN, SBIN | `flags = %10110` |

Underscore suffix (UDEC_, UHEX_, etc.) outputs only the value, omitting the variable name.

Size suffixes (_BYTE, _WORD, _LONG) control display width. Array variants (_BYTE_ARRAY, etc.) display multiple consecutive values.

### 5.8.3 Visual Debug Displays

DEBUG supports graphical display windows including:

- **SCOPE** — Oscilloscope waveform display
- **PLOT** — Data plotting and charts
- **LOGIC** — Logic analyzer view
- **TERM** — Dedicated terminal window
- **BITMAP** — Pixel display

Visual displays use a two-phase pattern: creation statement (with display type) establishes the window, update statements (backtick + name) send data points.

### 5.8.4 Multi-Cog Programs

When multiple cogs execute DEBUG statements, the system automatically prefixes each message with the cog number—the word `Cog`, the cog number, then spaces (`Cog0 ` through `Cog7 `), with no colon. This applies to text output only; visual displays are typically dedicated to specific cogs.

### 5.8.5 Performance Considerations

**Pitfall:** DEBUG transmits data serially—each statement can consume hundreds of microseconds. Never place DEBUG inside performance-critical loops. Use DEBUG before or after loops, or sample infrequently with conditional statements.

For production builds, disable DEBUG via compiler option. Statements compile to nothing—zero runtime impact.

**See:** P2 Debug Window Manual for visual display configuration, advanced formatters, and professional debugging techniques.


### 5.8.6 Debug Configuration

The debug system operates at three distinct levels, each controlled by CON constants:

- **Code Instrumentation (Compile-Time):** DEBUG_DISABLE and DEBUG_MASK control whether debug statements generate code
- **Output Infrastructure (Runtime):** DEBUG_COGS, DEBUG_BAUD, and related constants configure the debug serial system
- **Breakpoint Configuration:** DEBUG_MAIN and DEBUG_COGINIT configure automatic breaks for single-step debugging

**Selective Debug with `debug[N]()`:**

The `debug[N]()` form categorizes debug statements into channels (0-31) that compile selectively based on DEBUG_MASK:

```pasm2
CON
  DBG_INIT  = 0
  DBG_ERROR = 3
  DEBUG_MASK = (1 << DBG_INIT) | (1 << DBG_ERROR)

DAT
        org
entry   debug[DBG_INIT]("Starting")   ' COMPILED - bit 0 set
        debug[1]("Motor status")       ' NOT compiled - bit 1 clear
        debug[DBG_ERROR]("Fault!")     ' COMPILED - bit 3 set
```

Disabled channels produce zero code—no runtime overhead exists. Standard `debug()` statements without channel numbers are unaffected by DEBUG_MASK and compile whenever debug is enabled.

**Compile-Time vs Runtime Filtering:**

DEBUG_MASK and DEBUG_COGS operate at different levels:

| Constant | Level | Controls |
|----------|-------|----------|
| DEBUG_MASK | Compile-time | Whether `debug[N]()` generates code |
| DEBUG_COGS | Runtime | Whether a cog takes the debug interrupt, and so whether it can produce output |

For a debug statement to produce output, both conditions must be met: the statement must compile (DEBUG_MASK permits it), and the executing cog must have its bit set in DEBUG_COGS.

**See:** Appendix E (Predefined Constants) for complete constant documentation including DEBUG_DELAY, DEBUG_TIMESTAMP, DEBUG_BAUD, and breakpoint configuration.


```{=latex}
\begin{keyconcepts}
\item The CORDIC coprocessor provides 55-clock hardware math (multiply, divide, sqrt, trig)
\item Smart Pins are 64 programmable I/O peripherals with local state machines
\item The Streamer enables DMA-like high-speed data movement
\item Events provide non-interrupt notification; interrupts are available when needed
\item 16 hardware locks enable safe inter-cog synchronization
\item XBYTE provides 6-cycle bytecode dispatch for interpreters and VMs
\item The P2 boots from RCFAST (nominally \textasciitilde24 MHz, at least 20 MHz) and detects boot source via pin pull-ups
\item User code must configure the desired clock source after boot
\item DEBUG provides serial output with formatters; can be disabled for production
\item The 8-cog architecture often removes the need for interrupts (see Chapter 4: each cog runs deterministically; dedicate a cog to a task instead of interrupting one)
\item Each subsystem is controlled through dedicated PASM2 instructions
\end{keyconcepts}
```
