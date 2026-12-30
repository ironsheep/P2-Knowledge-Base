# Appendix E: Predefined Constants

PASM2 provides a set of predefined constants that the assembler substitutes at compile time. These constants do not generate code themselves but provide standardized values for common operations including boolean logic, numeric bounds, mathematical calculations, and execution mode control.

## Boolean Constants

::: constheader
### TRUE {#true}
Logical True Constant

All bits set ($FFFFFFFF / -1).
:::

Logical true constant with all bits set.

#### Value
| Representation | Value |
|----------------|-------|
| Hexadecimal | $FFFFFFFF |
| Decimal | -1 |
| Binary | %11111111_11111111_11111111_11111111 |

#### Description
The TRUE constant represents a boolean true condition with all 32 bits set to 1. In two's complement signed representation, this equals -1. The all-bits-set pattern makes TRUE particularly useful for bitwise masking operations where a true condition must affect all bits.

#### Usage
```pasm2
' Using TRUE in conditional logic
                cmp     x, #0       wz      ' Compare x with 0
                mov     result, ##TRUE      ' Default to TRUE
        if_z    mov     result, #FALSE      ' Set to FALSE if x was 0
```

#### Notes
- Standard boolean true value in PASM2
- TRUE (-1) does not fit a 9-bit immediate: write `##TRUE`, which adds an AUGS
- Compatible with bitwise operations due to all-bits-set pattern
- Commonly used with conditional execution prefixes

#### Related Constants
- [FALSE](#false) — Logical false constant



::: constheader
### FALSE {#false}
Logical False Constant

All bits cleared ($00000000 / 0).
:::

Logical false constant with all bits cleared.

#### Value
| Representation | Value |
|----------------|-------|
| Hexadecimal | $00000000 |
| Decimal | 0 |
| Binary | %00000000_00000000_00000000_00000000 |

#### Description
The FALSE constant represents a boolean false condition with all 32 bits cleared to 0. This zero value serves as the standard false representation in PASM2 and provides a clean starting state for flag initialization.

#### Usage
```pasm2
' Using FALSE for initialization
        mov     flag, #FALSE    ' Initialize flag to FALSE
        ' ... some operations ...
        cmp     x, y        wz  ' Compare x and y
        if_e mov  flag, ##TRUE  ' Set flag to TRUE if equal
```

#### Notes
- Standard boolean false value in PASM2
- Used for clearing flags and initialization
- All bits cleared makes it safe for bitwise operations

#### Related Constants
- [TRUE](#true) — Logical true constant



## Numeric Limit Constants

::: constheader
### NEGX {#negx}
Maximum Negative Integer

Most negative 32-bit signed value ($80000000).
:::

Most negative value in 32-bit signed integer representation.

#### Value
| Representation | Value |
|----------------|-------|
| Hexadecimal | $80000000 |
| Decimal | -2,147,483,648 |
| Binary | %10000000_00000000_00000000_00000000 |

#### Description
NEGX represents the maximum negative integer value in 32-bit two's complement representation (-2³¹). This constant marks the lower boundary of the signed integer range: no signed long is below it. It serves as the starting value of a running signed maximum and as the one value that cannot be negated.

#### Usage
```pasm2
' Detecting the one value that cannot be negated
        cmps    value, ##NEGX   wz      ' Most negative number?
 if_z   jmp     #at_minimum             ' NEG and ABS give NEGX again

' Starting a running signed maximum
        mov     highest, ##NEGX         ' Most negative value
        fges    highest, sample         ' Larger of highest and sample
```

#### Notes
- Represents -2³¹ in decimal notation
- Bit 31 set, bits 30-0 clear
- Write `##NEGX`: the value does not fit a 9-bit immediate
- Special case: `abs(NEGX) = NEGX` due to two's complement representation (no positive equivalent exists)

#### Related Constants
- [POSX](#posx) — Maximum positive integer constant



::: constheader
### POSX {#posx}
Maximum Positive Integer

Most positive 32-bit signed value ($7FFFFFFF).
:::

Most positive value in 32-bit signed integer representation.

#### Value
| Representation | Value |
|----------------|-------|
| Hexadecimal | $7FFFFFFF |
| Decimal | +2,147,483,647 |
| Binary | %01111111_11111111_11111111_11111111 |

#### Description
POSX represents the maximum positive integer value in 32-bit two's complement representation (2³¹ - 1). This constant marks the upper boundary of the signed integer range: no signed long is above it. An unsigned compare against POSX detects a value with bit 31 set, and POSX is the starting value of a running signed minimum.

#### Usage
```pasm2
' Detecting a value above POSX (unsigned compare)
        cmp     value, ##POSX   wcz     ' Unsigned compare
 if_a   jmp     #overflow               ' Bit 31 is set

' Starting a running signed minimum
        mov     lowest, ##POSX          ' Largest signed value
        fles    lowest, sample          ' Smaller of lowest and sample
```

#### Notes
- Represents 2³¹ - 1 in decimal notation
- Bit 31 clear, bits 30-0 set
- Write `##POSX`: the value does not fit a 9-bit immediate
- One less than 2³¹ due to zero occupying one value in the range

#### Related Constants
- [NEGX](#negx) — Maximum negative integer constant



## Mathematical Constants

::: constheader
### PI {#pi}
Mathematical Pi Constant

IEEE 754 single-precision π ($40490FDB).
:::

IEEE 754 single-precision floating-point representation of π.

#### Value
| Representation | Value |
|----------------|-------|
| Hexadecimal | $40490FDB |
| Decimal | 3.141593 |
| Actual Value | ≈ 3.141592653589793 |

#### Description
The PI constant provides the mathematical constant π encoded in IEEE 754 single-precision floating-point format, for floating-point math only. It is not a CORDIC angle: CORDIC rotation takes 32-bit binary angles, in which a full circle is 2³² (the value wraps to 0), π (180 degrees) is $8000_0000 and π/2 (90 degrees) is $4000_0000.

#### Usage
```pasm2
' Loading the floating-point PI constant
        mov     fnum, ##PI              ' fnum = 3.141593 ($40490FDB)

' CORDIC rotation by 90 degrees uses a binary angle, not PI
        setq    y_coord                 ' Y coordinate from SETQ
        qrotate x_coord, ##$4000_0000   ' X from D, angle from S
        getqx   new_x                   ' Rotated X
        getqy   new_y                   ' Rotated Y
```

#### Notes
- IEEE 754 single-precision format provides approximately 7 decimal digits of precision
- Used for floating-point calculations
- The constant stores the floating-point encoding, not a fixed-point representation

#### Related Constants
None (unique mathematical constant)



## Execution Mode Constants

The examples in this section that use `##label` or an absolute hub address are for PASM-only files. In a Spin2 object, a DAT hub address is relative to the object.

::: constheader
### COGEXEC {#cogexec}
Cog Execution Mode

Load code from hub to cog RAM and execute.
:::

Execution mode constant for loading code from hub RAM to cog RAM.

#### Value
| Representation | Value |
|----------------|-------|
| Binary | %0_0_0000 |
| Hexadecimal | $00 |

#### Description
COGEXEC specifies cog execution mode for the COGINIT instruction. When used, COGINIT loads 504 longs from hub RAM into cog RAM registers $000-$1F7 and begins execution at cog address $000. In cog execution a taken branch to cog or LUT code takes 4 clocks, and the FIFO and streamer instructions remain available.

#### Usage
```pasm2
' Start specific cog with code load
        COGINIT #COGEXEC+1, #$100   ' Load and start cog 1 from hub RAM $100

' Start cog 5 with code at label
        COGINIT #COGEXEC+5, ##@code ' Load and start cog 5 from @code
```

#### Syntax
```
COGINIT #COGEXEC+id, #address
```
Where `id` specifies the target cog (0-7) and `address` points to the code in hub RAM.

#### Notes
- Loads cog RAM registers $000-$1F7 (504 longs) from hub RAM
- Begins execution at cog register address $000
- Must specify target cog ID (0-7)
- Branches and hub accesses cost less than in hub execution
- Code size limited to 504 longs (2KB minus the 8 special-purpose registers at $1F8-$1FF)

#### Related Constants
- [HUBEXEC](#hubexec) — hub execution mode constant
- [COGEXEC_NEW](#cogexec_new) — Auto-select available cog variant
- [COGEXEC_NEW_PAIR](#cogexec_new_pair) — Auto-select adjacent cog pair variant



::: constheader
### HUBEXEC {#hubexec}
Hub Execution Mode

Execute code directly from hub RAM.
:::

Execution mode constant for executing code directly from hub RAM.

#### Value
| Representation | Value |
|----------------|-------|
| Binary | %1_0_0000 |
| Hexadecimal | $20 |

#### Description
HUBEXEC specifies hub execution mode for the COGINIT instruction. When used, COGINIT starts the target cog executing instructions directly from hub RAM without loading code to cog RAM. Code size is then not limited by cog RAM. Most instructions take their cog-execution figure; branches to hub addresses and hub reads and writes cost more, and the FIFO instructions are not available.

#### Usage
```pasm2
' Start specific cog with hub execution
        COGINIT #HUBEXEC+1, ##$400   ' Cog 1 from hub RAM $400

' Start cog 5 with hub execution at label
        COGINIT #HUBEXEC+5, ##@code ' Cog 5 from @code in hub
```

#### Syntax
```
COGINIT #HUBEXEC+id, #address
```
Where `id` specifies the target cog (0-7) and `address` points to the code in hub RAM.

#### Notes
- Executes instructions directly from hub RAM (no cog RAM load required)
- Code size is not limited to 504 longs
- A taken branch to a hub address takes 13 to 20 clocks
- Instructions are fetched through the hub FIFO, so RDFAST, WRFAST, FBLOCK, RFxxxx, WFxxxx, GETPTR and XINIT, XZERO or XCONT in a FIFO streamer mode are not available; such code runs from cog or LUT RAM
- Must specify target cog ID (0-7)
- Each cog maintains its own program counter for hub execution

#### Related Constants
- [COGEXEC](#cogexec) — cog execution mode constant
- [HUBEXEC_NEW](#hubexec_new) — Auto-select available cog variant
- [HUBEXEC_NEW_PAIR](#hubexec_new_pair) — Auto-select adjacent cog pair variant



## Execution Mode Variants

The execution mode constants include additional variants for automatic cog selection. These variants combine the base execution mode (COGEXEC or HUBEXEC) with automatic resource selection flags, eliminating the need to manually specify cog IDs.

::: constheader
### COGEXEC_NEW {#cogexec_new}
Auto-Select Cog For Cog Execution

Auto-selects available cog for COGEXEC mode.
:::

Execution mode constant for automatically selecting an available cog with cog RAM execution.

#### Encoding
Combines COGEXEC base mode with the N (new cog) flag set. The assembler resolves this to the appropriate bit pattern for COGINIT's Dest operand.

#### Description
COGEXEC_NEW instructs COGINIT to find the next available (stopped) cog, load 504 longs from hub RAM into that cog's RAM, and begin execution at cog address $000.

#### Usage
```pasm2
' Start any available cog with code load
                coginit #COGEXEC_NEW, ##@cog_code  wc
        if_c    jmp     #no_cog_available
```

#### Notes
- Use WC to detect if no cog was available (C=1 on failure)
- With WC and register Dest, the launched cog's ID is returned
- Equivalent to COGEXEC with N=1 in the %E_N_xVVV encoding

#### Related Constants
- [COGEXEC](#cogexec) — Base cog execution mode (specific cog)
- [COGEXEC_NEW_PAIR](#cogexec_new_pair) — Auto-select adjacent cog pair variant


::: constheader
### COGEXEC_NEW_PAIR {#cogexec_new_pair}
Auto-Select Cog Pair For Cog Execution

Auto-selects adjacent cog pair for COGEXEC mode.
:::

Execution mode constant for automatically selecting an adjacent pair of available cogs with cog RAM execution.

#### Encoding
Combines COGEXEC base mode with both the N (new cog) and pair selection flags set.

#### Description
COGEXEC_NEW_PAIR instructs COGINIT to find an adjacent pair of available cogs (0-1, 2-3, 4-5, or 6-7), load the same code into both, and start both with the same PTRA and PTRB. Each cog reads COGID to take its role (even is the lower, odd the upper). Adjacent cog pairs can share their LUT memory via SETLUTS, enabling efficient inter-cog communication and data sharing.

#### Usage
```pasm2
' Start a cog pair for LUT sharing
                coginit #COGEXEC_NEW_PAIR, ##@pair_code  wc
        if_c    jmp     #no_pair_available
```

#### Notes
- Requires two adjacent, stopped cogs to succeed
- With WC and a register Dest, the returned cog ID is the lower of the pair (0, 2, 4, or 6)
- Adjacent pairs can share LUT memory for fast inter-cog communication
- Use SETLUTS to configure LUT sharing after both cogs are running

#### Related Constants
- [COGEXEC](#cogexec) — Base cog execution mode
- [COGEXEC_NEW](#cogexec_new) — Single cog auto-select variant


::: constheader
### HUBEXEC_NEW {#hubexec_new}
Auto-Select Cog For Hub Execution

Auto-selects available cog for HUBEXEC mode.
:::

Execution mode constant for automatically selecting an available cog with hub RAM execution.

#### Encoding
Combines HUBEXEC base mode with the N (new cog) flag set.

#### Description
HUBEXEC_NEW instructs COGINIT to find the next available (stopped) cog and start it executing instructions directly from hub RAM without loading code to cog RAM. This mode removes the 504-long code size limitation. Branches and hub accesses cost more than in cog execution, and the FIFO instructions are not available (see [HUBEXEC](#hubexec)).

#### Usage
```pasm2
' Start any available cog in hub execution mode
                coginit #HUBEXEC_NEW, ##@hub_code  wc
        if_c    jmp     #no_cog_available
```

#### Notes
- Code size is not limited to 504 longs
- Instructions are fetched through the hub FIFO
- Use WC to detect failure; with a register Dest, it also returns the launched cog's ID

#### Related Constants
- [HUBEXEC](#hubexec) — Base hub execution mode (specific cog)
- [HUBEXEC_NEW_PAIR](#hubexec_new_pair) — Auto-select adjacent cog pair variant


::: constheader
### HUBEXEC_NEW_PAIR {#hubexec_new_pair}
Auto-Select Cog Pair For Hub Execution

Auto-selects adjacent cog pair for HUBEXEC mode.
:::

Execution mode constant for automatically selecting an adjacent pair of available cogs with hub RAM execution.

#### Encoding
Combines HUBEXEC base mode with both the N (new cog) and pair selection flags set.

#### Description
HUBEXEC_NEW_PAIR instructs COGINIT to find an adjacent pair of available cogs and start both executing the same code from hub RAM, with the same PTRA and PTRB; each reads COGID to take its role. This combines the larger code space of hub execution with the LUT sharing capability of cog pairs.

#### Usage
```pasm2
' Start a cog pair for hub execution with LUT sharing
                coginit #HUBEXEC_NEW_PAIR, ##@hub_pair_code  wc
        if_c    jmp     #no_pair_available
```

#### Notes
- Combines hub execution's code space with LUT sharing capability
- Requires two adjacent, stopped cogs to succeed
- With WC and a register Dest, the returned cog ID is the lower of the pair
- Use SETLUTS to configure LUT sharing after both cogs are running

#### Related Constants
- [HUBEXEC](#hubexec) — Base hub execution mode
- [HUBEXEC_NEW](#hubexec_new) — Single cog auto-select variant


These variants simplify cog management by allowing the system to automatically assign available cogs rather than requiring explicit cog ID specification. Always use WC with COGINIT when using these variants to detect allocation failures.



## Debug Configuration Constants

The P2's debug system operates at three distinct levels, each controlled by CON constants defined in the program. Code instrumentation constants control whether DEBUG statements compile into the program. Output infrastructure constants configure the debug serial communication system. Breakpoint constants configure automatic breaks for single-step debugging.

### Code Instrumentation Constants

These constants control compile-time behavior: a DEBUG statement they disable is not compiled.

::: constheader
### DEBUG_DISABLE {#debug-disable}
Disable All Debug Statements

Prevents the DEBUG statements in a file or object from compiling (0 = enabled, non-zero = disabled).
:::

Compile-time constant that disables all DEBUG statements in the file or object that defines it.

#### Value

| Value | Effect |
|-------|--------|
| 0 or undefined | DEBUG statements compile normally |
| Non-zero | All DEBUG statements in the file or object are omitted from compilation |

#### Description

DEBUG_DISABLE is a switch for the debug output of one file or object. When defined as any non-zero value, the DEBUG statements in that file or object are not compiled. This keeps debug instrumentation in source code while the build omits it.

#### Usage

```spin2
CON
  DEBUG_DISABLE = 1       ' Set to 1 for release, 0 for development

DAT
        org
entry   debug("Not compiled when DEBUG_DISABLE = 1")
        ' ... program code ...
```

#### Notes

- Must be defined as an integer constant in a CON block; a float value is rejected
- Affects both standard `debug()` and selective `debug[N]()` statements
- The check occurs at compile time

#### Related Constants

- [DEBUG_MASK](#debug-mask) — Selective channel control



::: constheader
### DEBUG_MASK {#debug-mask}
Selective Debug Channel Mask

32-bit mask controlling which `debug[N]()` channels compile (bit N = channel N).
:::

Compile-time constant enabling selective debug channel compilation.

#### Value

| Bit | Channel | Binary Mask |
|-----|---------|-------------|
| 0 | debug[0] | %00000000_00000000_00000000_00000001 |
| 1 | debug[1] | %00000000_00000000_00000000_00000010 |
| 2 | debug[2] | %00000000_00000000_00000000_00000100 |
| ... | ... | ... |
| 31 | debug[31] | %10000000_00000000_00000000_00000000 |

#### Description

DEBUG_MASK provides fine-grained control over debug output by channel. Each bit in the 32-bit mask corresponds to a debug channel numbered 0 through 31. The `debug[N]()` statement compiles only if bit N is set in DEBUG_MASK. Standard `debug()` statements without a channel number are unaffected by DEBUG_MASK.

This mechanism enables categorizing debug output by subsystem, verbosity level, or development phase. Changing a single constant recompiles only the desired debug channels.

#### Usage

```spin2
CON
  ' Channel assignments
  DBG_INIT   = 0              ' Initialization messages
  DBG_MOTOR  = 1              ' Motor control
  DBG_SENSOR = 2              ' Sensor readings
  DBG_ERROR  = 3              ' Error conditions

  ' Enable only initialization and errors
  DEBUG_MASK = (1 << DBG_INIT) | (1 << DBG_ERROR)

DAT
        org
entry   debug[DBG_INIT]("Starting")     ' COMPILED - bit 0 set
        debug[DBG_MOTOR]("Motor on")    ' NOT compiled - bit 1 clear
        debug[DBG_SENSOR]("Reading")    ' NOT compiled - bit 2 clear
        debug[DBG_ERROR]("Fault!")      ' COMPILED - bit 3 set
```

#### Notes

- Must be defined as an integer constant for `debug[N]()` to compile
- If DEBUG_MASK is undefined, using `debug[N]()` causes a compile error
- A mask of 0 disables all numbered channels; standard `debug()` still works
- A mask of $FFFF_FFFF (-1) enables all 32 channels
- Channel numbers outside 0-31 cause a compile error

#### Related Constants

- [DEBUG_DISABLE](#debug-disable) — Disable debug statements in a file or object
- [DEBUG_COGS](#debug-cogs) — Runtime cog filtering



### Output Infrastructure Constants

These constants configure the debug output system that handles all DEBUG statement output. They are patched into the debugger binary and affect serial communication parameters and output formatting.

::: constheader
### DEBUG_COGS {#debug-cogs}
Debug-Enabled Cog Mask

8-bit mask specifying which cogs can produce debug output (bit N = Cog N).
:::

Runtime constant controlling which cogs can trigger debug output.

#### Value

| Bit | Cog | Binary Mask |
|-----|-----|-------------|
| 0 | Cog 0 | %00000001 |
| 1 | Cog 1 | %00000010 |
| 2 | Cog 2 | %00000100 |
| 3 | Cog 3 | %00001000 |
| 4 | Cog 4 | %00010000 |
| 5 | Cog 5 | %00100000 |
| 6 | Cog 6 | %01000000 |
| 7 | Cog 7 | %10000000 |

#### Description

DEBUG_COGS is the per-cog debug interrupt enable; each bit enables the debug interrupt in the corresponding cog, and the default enables all eight. A cog whose bit is clear does not take a debug interrupt at a DEBUG statement at all — the statement still pops its DEBUG-intended values from the stack, which is harmless, but no output is produced, and a PASM `BRK #code` in such a cog does nothing and costs two clocks. This operates independently from DEBUG_MASK: DEBUG_MASK controls compile-time code generation, while DEBUG_COGS is the runtime interrupt enable.

For a DEBUG statement to produce output, both conditions must be met: the statement must compile (DEBUG_MASK allows it or it's a standard `debug()`), and the executing cog must have its bit set in DEBUG_COGS.

#### Usage

```spin2
CON
  DEBUG_COGS = %00000011      ' Only cogs 0 and 1 produce output

VAR
  long  stack[64]

PUB main()
  debug("From cog 0")                   ' Output appears
  cogspin(NEWCOG, worker(), @stack)     ' The worker starts on cog 1

PRI worker()
  debug("From worker")                  ' Output appears: cog 1 is enabled
```

#### Notes

- Default behavior (undefined): all cogs can produce debug output
- Must be defined as an integer constant
- An enabled cog takes the highest-priority interrupt at every COGINIT exercised upon it, even if it never executes a DEBUG statement; clear the bit of a timing-critical cog
- Reduces debug overhead in multi-cog applications
- Useful for isolating debug output from specific cogs during development

#### Related Constants

- [DEBUG_MASK](#debug-mask) — Compile-time channel filtering



::: constheader
### DEBUG_DELAY {#debug-delay}
Debug Startup Delay

Milliseconds to wait before debug system begins operation.
:::

Startup delay before any debug output occurs.

#### Value

| Type | Range |
|------|-------|
| Integer | 0 to practical limit (milliseconds) |

#### Description

DEBUG_DELAY specifies a delay in milliseconds before the debug system begins operation. This delay occurs before the application launches, providing time for serial terminals to connect. The delay is calculated as `(CLKFREQ / 1000) * DEBUG_DELAY` and executed during debugger initialization.

#### Usage

```spin2
CON
  DEBUG_DELAY = 2000          ' Wait 2 seconds for terminal connection

DAT
        org
entry   debug("This appears after 2 seconds")
```

#### Notes

- Must be defined as an integer constant
- Value is in milliseconds
- The delay occurs before any application code executes
- Useful when the host serial terminal needs connection time

#### Related Constants

- [DEBUG_BAUD](#debug-baud) — Communication baud rate



::: constheader
### DEBUG_TIMESTAMP {#debug-timestamp}
Enable Debug Timestamps

Adds timing information to all debug output.
:::

Enables timestamps in debug messages.

#### Value

| Definition | Effect |
|------------|--------|
| Defined (any value) | Timestamps enabled |
| Undefined | No timestamps |

#### Description

DEBUG_TIMESTAMP enables timing information in all debug output. When defined, each debug message is time-stamped with the 64-bit system counter (CT) value. This aids timing analysis and performance profiling by showing when events occur.

[Rev C]{.silicon-note topic="DEBUG_TIMESTAMP stamp order"} The stamp is read from the sending cog's own copy of the counter. A cog whose group of four (cogs 0–3 or 4–7) had no cog running when the counter's lower half wrapped holds a copy a whole number of wraps (21.47 s each at 200 MHz) behind, so its messages are stamped early and print out of time order. The cure is the one for `GETCT WC` (see [GETCT](#getct)).

#### Usage

```spin2
CON
  DEBUG_TIMESTAMP = TRUE

PUB main()
  debug("Started")                      ' Output includes timestamp
  waitms(100)
  debug("After delay")                  ' Timestamp is ~100 ms later
```

#### Notes

- The value is irrelevant; defining the symbol enables timestamps
- Timestamps appear on all debug output, not selectively
- Useful for profiling and timing-sensitive debugging

#### Related Constants

- [DEBUG_DELAY](#debug-delay) — Startup delay



::: constheader
### DEBUG_PIN_TX {#debug-pin-tx}
Debug Transmit Pin

P2 pin number for debug serial transmit.
:::

Configures the debug serial transmit pin.

#### Value

| Type | Default | Range |
|------|---------|-------|
| Integer | 62 | 0-63 |

#### Description

DEBUG_PIN_TX specifies which P2 pin transmits debug serial data to the host. The default pin 62 matches standard development board configurations where pins 62-63 connect to the USB-serial interface.

#### Usage

```spin2
CON
  DEBUG_PIN_TX = 62           ' Use default transmit pin
```

#### Notes

- Must be defined as an integer constant
- DEBUG_PIN is an alias for DEBUG_PIN_TX
- DEBUG windows open only when the pin is 62
- Default matches Parallax development board pinout

#### Related Constants

- [DEBUG_PIN_RX](#debug-pin-rx) — Receive pin
- [DEBUG_BAUD](#debug-baud) — Baud rate



::: constheader
### DEBUG_PIN_RX {#debug-pin-rx}
Debug Receive Pin

P2 pin number for debug serial receive.
:::

Configures the debug serial receive pin.

#### Value

| Type | Default | Range |
|------|---------|-------|
| Integer | 63 | 0-63 |

#### Description

DEBUG_PIN_RX specifies which P2 pin receives debug serial data from the host. The default pin 63 matches standard development board configurations.

#### Usage

```spin2
CON
  DEBUG_PIN_RX = 63           ' Use default receive pin
```

#### Notes

- Must be defined as an integer constant
- Used for bidirectional debug communication with host
- Default matches Parallax development board pinout

#### Related Constants

- [DEBUG_PIN_TX](#debug-pin-tx) — Transmit pin
- [DEBUG_BAUD](#debug-baud) — Baud rate



::: constheader
### DEBUG_BAUD {#debug-baud}
Debug Baud Rate

Serial communication speed for debug output.
:::

Configures the debug serial baud rate.

#### Value

| Type | Default | Typical Values |
|------|---------|----------------|
| Integer | DOWNLOAD_BAUD | 115200, 230400, 921600, 2000000 |

#### Description

DEBUG_BAUD sets the serial communication speed for all debug output. Higher baud rates reduce debug overhead but require host terminal support. The default uses the same baud rate as the download connection.

#### Usage

```spin2
CON
  DEBUG_BAUD = 2_000_000      ' 2 Mbaud for fast debug output
```

#### Notes

- Must be defined as an integer constant
- Higher rates reduce per-statement timing impact
- Host terminal must support the configured rate
- 2 Mbaud is common for development; lower rates for compatibility

#### Related Constants

- [DEBUG_PIN_TX](#debug-pin-tx) — Transmit pin
- [DEBUG_PIN_RX](#debug-pin-rx) — Receive pin



### Breakpoint Configuration Constants

These constants configure automatic breakpoints for single-step debugging. They instruct the debugger to halt execution at specific points, enabling interactive debugging.

::: constheader
### DEBUG_MAIN {#debug-main}
Break at Program Start

Triggers a breakpoint when the main program begins.
:::

Configures the debugger to break at program entry.

#### Value

| Definition | Effect |
|------------|--------|
| Defined (any value) | Break at main entry |
| Undefined | No automatic break |

#### Description

DEBUG_MAIN instructs the debugger to enter the PASM-level debugger at the start of the program, ready to single-step the main code. This is essential for debugging initialization issues or understanding program flow from the beginning.

#### Usage

```spin2
CON
  DEBUG_MAIN                  ' Break at program start

PUB main()
  ' The debugger opens at program start
  initialize()

PRI initialize()
  waitms(1)
```

#### Notes

- The value is irrelevant; defining the symbol enables the break
- DEBUG() statements are ignored until "DEBUG" sensitivity is selected in the debugger
- Takes precedence over DEBUG_COGINIT if both are defined
- Enables single-stepping from program entry
- Used for debugging startup and initialization code

#### Related Constants

- [DEBUG_COGINIT](#debug-coginit) — Break on cog initialization



::: constheader
### DEBUG_COGINIT {#debug-coginit}
Break on Cog Initialization

Triggers a breakpoint when any cog is initialized.
:::

Configures the debugger to break on cog startup.

#### Value

| Definition | Effect |
|------------|--------|
| Defined (any value) | Each cog started by COGINIT or COGSPIN breaks |
| Undefined | No automatic break |

#### Description

DEBUG_COGINIT instructs the debugger to open its PASM-level debugger in every cog that a COGINIT or COGSPIN starts. The break is taken in the started cog, which enters its first debug interrupt at once, not at the launching statement. This enables debugging multi-cog applications from each new cog's first instructions.

#### Usage

```spin2
CON
  DEBUG_COGINIT               ' Break on every cog initialization

VAR
  long  stack[64]

PUB main()
  cogspin(NEWCOG, worker(), @stack)   ' Starts the new cog

PRI worker()                          ' The debugger opens in this cog
  repeat
```

#### Notes

- The value is irrelevant; defining the symbol enables the break
- DEBUG_MAIN takes precedence if both are defined
- Useful for debugging cog startup and inter-cog coordination
- Each COGINIT or COGSPIN triggers a separate break

#### Related Constants

- [DEBUG_MAIN](#debug-main) — Break at program start
- [DEBUG_COGS](#debug-cogs) — Runtime cog filtering



## Hardware Configuration Constants

The P2 provides extensive predefined constants for configuring its hardware subsystems. These constants are documented in dedicated reference sections:

### SmartPin Constants

The P2's 64 smart pins each function as independent hardware peripherals. A set of 116 predefined constants configure input selection, filtering, output control, and the 32 operating modes including DAC, ADC, PWM, serial communication, and counters.

**See:** Appendix F: Smart Pin Mode Constants

### Streamer Constants

The streamer is the P2's DMA-like engine for high-bandwidth data transfer between hub RAM, LUT, pins, and DAC outputs. A set of 78 predefined constants configure data sources, destinations, formats, color modes, and control flags.

**See:** Appendix G: Streamer Mode Constants



## Constants Summary

| Category | Count | Purpose |
|----------|-------|---------|
| Boolean | 2 | TRUE, FALSE for logical operations |
| Numeric Limits | 2 | NEGX, POSX for bounds checking |
| Mathematical | 1 | PI for floating-point math |
| Execution Mode | 6 | COGEXEC, HUBEXEC and variants |
| Debug Configuration | 10 | DEBUG_DISABLE, DEBUG_MASK, infrastructure |
| SmartPin | 116 | Pin configuration and modes |
| Streamer | 78 | Data streaming and video |
| **Total** | **215** | Core predefined constants |

