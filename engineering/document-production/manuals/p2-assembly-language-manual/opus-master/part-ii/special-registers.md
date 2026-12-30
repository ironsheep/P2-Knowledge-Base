# Special Registers

```{=latex}
\renewcommand{\thefigure}{R.\arabic{figure}}\setcounter{figure}{0}
```

The P2 provides a set of special-purpose registers that enable critical system functions including hub RAM access, I/O control, interrupt handling, and timing operations. These registers fall into three categories: dual-purpose registers that can also serve as general RAM, fixed special registers with dedicated hardware functions, and non-memory-mapped registers accessed through specific instructions.

## Register Architecture

The P2's special register architecture provides a balance between functionality and flexibility. Each cog has its own independent copy of all special registers, allowing parallel operation without interference.

### Memory Map ($1F0-$1FF) {#special-registers-map}

The top 16 locations of cog RAM are reserved for special registers:

```{=latex}
\SpecialRegistersMapDiagram
```

::: {.figurecaption #fig:special-registers-map-part2}
Special Registers Memory Map ($1F0–$1FF)
:::

### Dual-Purpose vs. Fixed Registers

**Dual-purpose registers** ($1F0-$1F7) can be used as general-purpose cog RAM when their special functions are not enabled. This provides eight additional general-purpose registers for programs that do not use interrupts or the PA/PB facilities.

**Fixed special registers** ($1F8-$1FF) always provide their special functions when accessed. These registers implement hardware behaviors that activate whenever the register is read or written.

## Dual-Purpose Registers

### IJMP3 {#ijmp3}

Address $1F0. Interrupt 3 call address. Stores the address where execution jumps when interrupt 3 is triggered.

**Access**: Read/Write

**Usage**: When the INT3 event is triggered, the cog saves the C/Z flags and return address in IRET3 and jumps to the address stored in IJMP3. This register can be used as general RAM when interrupt 3 is not enabled.

**Example**:
```pasm2
        mov     IJMP3, ##int3_handler   ' Set INT3 handler address
        setint3 #event_ct1              ' Enable INT3 for CT1 event
```

**Related**: [IRET3](#iret3), SETINT3, RETI3



### IRET3 {#iret3}

Address $1F1. Interrupt 3 return address. Stores the return address when interrupt 3 is triggered.

**Access**: Read/Write

**Usage**: When INT3 is triggered, the hardware automatically saves the C/Z flags and the return address (the interrupted PC) to this register. The RETI3 instruction uses this address to return from the interrupt handler. This register can be used as general RAM when interrupt 3 is not enabled.

**Example**:
```pasm2
int3_handler
        ' Handle interrupt...
        reti3                           ' Return to saved address in IRET3
```

**Related**: [IJMP3](#ijmp3), SETINT3, RETI3



### IJMP2 {#ijmp2}

Address $1F2. Interrupt 2 call address. Stores the address where execution jumps when interrupt 2 is triggered.

**Access**: Read/Write

**Usage**: When the INT2 event is triggered, the cog saves the C/Z flags and return address in IRET2 and jumps to the address stored in IJMP2. This register can be used as general RAM when interrupt 2 is not enabled.

**Example**:
```pasm2
        mov     IJMP2, ##int2_handler   ' Set INT2 handler address
        setint2 #event_ct2              ' Enable INT2 for CT2 event
```

**Related**: [IRET2](#iret2), SETINT2, RETI2



### IRET2 {#iret2}

Address $1F3. Interrupt 2 return address. Stores the return address when interrupt 2 is triggered.

**Access**: Read/Write

**Usage**: When INT2 is triggered, the hardware automatically saves the C/Z flags and the return address (the interrupted PC) to this register. The RETI2 instruction uses this address to return from the interrupt handler. This register can be used as general RAM when interrupt 2 is not enabled.

**Example**:
```pasm2
int2_handler
        ' Handle interrupt...
        reti2                           ' Return to saved address in IRET2
```

**Related**: [IJMP2](#ijmp2), SETINT2, RETI2



### IJMP1 {#ijmp1}

Address $1F4. Interrupt 1 call address. Stores the address where execution jumps when interrupt 1 is triggered.

**Access**: Read/Write

**Usage**: When the INT1 event is triggered, the cog saves the C/Z flags and return address in IRET1 and jumps to the address stored in IJMP1. This register can be used as general RAM when interrupt 1 is not enabled.

**Example**:
```pasm2
        mov     IJMP1, ##int1_handler   ' Set INT1 handler address
        setint1 #event_ct3              ' Enable INT1 for CT3 event
```

**Related**: [IRET1](#iret1), SETINT1, RETI1



### IRET1 {#iret1}

Address $1F5. Interrupt 1 return address. Stores the return address when interrupt 1 is triggered.

**Access**: Read/Write

**Usage**: When INT1 is triggered, the hardware automatically saves the C/Z flags and the return address (the interrupted PC) to this register. The RETI1 instruction uses this address to return from the interrupt handler. This register can be used as general RAM when interrupt 1 is not enabled.

**Example**:
```pasm2
int1_handler
        ' Handle interrupt...
        reti1                           ' Return to saved address in IRET1
```

**Related**: [IJMP1](#ijmp1), SETINT1, RETI1



### PA {#pa}

Address $1F6. Holds the CALLD-immediate return address, the parameter passed by CALLPA, or an address stored by LOC. Can be used as general RAM when none of those functions is needed.

**Access**: Read/Write

**Usage**: PA serves three primary special functions:

1. **CALLD immediate return address storage**: When using CALLD with PA as the destination, return information is stored here.
2. **CALLPA parameter passing**: The CALLPA instruction copies a value to PA before calling a routine.
3. **LOC address storage**: The LOC instruction can store an address in PA.

When these functions are not needed, PA can be used as general-purpose cog RAM.

**Example**:
```pasm2
        calld   PA, #subroutine         ' Return info in PA, call
        callpa  param, #handler         ' Copy param to PA, call
        loc     PA, #label              ' Store label address in PA

        ' Using PA as general RAM
        mov     PA, #42                 ' Regular register usage
```

**Related**: [PB](#pb), CALLD, CALLPA, LOC



### PB {#pb}

Address $1F7. Holds the CALLD-immediate return address, the parameter passed by CALLPB, or an address stored by LOC. Can be used as general RAM when none of those functions is needed.

**Access**: Read/Write

**Usage**: PB serves three primary special functions:

1. **CALLD immediate return address storage**: When using CALLD with PB as the destination, return information is stored here.
2. **CALLPB parameter passing**: The CALLPB instruction copies a value to PB before calling a routine.
3. **LOC address storage**: The LOC instruction can store an address in PB.

When these functions are not needed, PB can be used as general-purpose cog RAM.

**Example**:
```pasm2
        calld   PB, #subroutine         ' Return info in PB, call
        callpb  param, #handler         ' Copy param to PB, call
        loc     PB, #label              ' Store label address in PB

        ' Using PB as general RAM
        mov     PB, ##hub_addr          ' Regular register usage
```

**Related**: [PA](#pa), CALLD, CALLPB, LOC



## Communication Registers (PR0-PR7) {#pr0-pr7}

Addresses $1D8-$1DF. Eight general-purpose registers with predefined symbols.

**Access**: Read/Write

**Memory Map**:

| Address | Register |
|---------|----------|
| $1D8 | PR0 |
| $1D9 | PR1 |
| $1DA | PR2 |
| $1DB | PR3 |
| $1DC | PR4 |
| $1DD | PR5 |
| $1DE | PR6 |
| $1DF | PR7 |

**Usage**: For standalone PASM2 programs, these are ordinary general-purpose registers available for any purpose. The compiler reserves the symbols PR0-PR7 as aliases for these addresses.

**Note**: The PR0-PR7 symbols exist primarily for Spin2 inline assembly interoperability. See the *Spin2 Language Documentation* for Spin2/PASM2 communication patterns.



## Fixed Special Registers

### PTRA {#ptra}

Address $1F8. Pointer A to hub RAM. Primary pointer register for hub RAM access with automatic increment/decrement support.

**Access**: Read/Write

**Usage**: PTRA is the primary pointer for hub RAM operations. It supports indexed addressing modes with automatic pre- and post-increment/decrement, making it ideal for sequential memory access patterns. PTRA is a 32-bit register; its low 20 bits address the full 1 MB hub address space. On COGINIT, the target cog's PTRA receives the SETQ value (typically a parameter-block hub address) if a SETQ was executed immediately before the COGINIT; otherwise PTRA is cleared to 0. This is the standard P2 mechanism for passing a 32-bit parameter or data-structure pointer to a launched cog.

**Addressing Modes**:

The increment/decrement amount (SCALE) depends on the instruction:

| Instruction | SCALE | Increment/Decrement |
|-------------|-------|---------------------|
| RDBYTE, WRBYTE | 1 | 1 byte |
| RDWORD, WRWORD | 2 | 2 bytes |
| RDLONG, WRLONG, WMLONG | 4 | 4 bytes |

- `PTRA++` — Post-increment by SCALE bytes
- `PTRA--` — Post-decrement by SCALE bytes
- `++PTRA` — Pre-increment by SCALE bytes
- `--PTRA` — Pre-decrement by SCALE bytes
- `PTRA[index]` — Indexed access: address = PTRA + (index × SCALE)
- `PTRA++[index]` — Post-update indexed: use PTRA, then PTRA += index × SCALE
- `++PTRA[index]` — Pre-update indexed: PTRA += index × SCALE, then use PTRA

Index ranges: -32 to +31 for non-updating indexed; 1 to 16 for the updating (`++` and `--`) forms.

**Example**:
```pasm2
        mov     ptra, ##hub_buffer      ' Set PTRA to Hub address
        rdlong  data, ptra++            ' Read long, PTRA += 4 (SCALE=4)
        rdbyte  char, ptra++            ' Read byte, PTRA += 1 (SCALE=1)
        wrlong  data, ptra[4]           ' Address: PTRA + (4 × 4) = PTRA+16

        ' Block transfer using SETQ
        setq    #15                     ' Transfer 16 longs
        rdlong  cog_buffer, ptra++      ' Read 16 longs, auto-inc
```

**Related**: [PTRB](#ptrb), RDLONG, WRLONG, RDBYTE, RDWORD, SETQ



### PTRB {#ptrb}

Address $1F9. Pointer B to hub RAM. Secondary pointer register for hub RAM access with automatic increment/decrement support.

**Access**: Read/Write

**Usage**: PTRB is the secondary pointer for hub RAM operations, providing the same capabilities as PTRA. Having two independent pointers enables efficient dual-buffer operations and complex memory access patterns. COGINIT writes the code start address to the target cog's PTRB, enabling position-independent code.

**Addressing Modes**:

PTRB supports the same addressing modes as PTRA, with SCALE determined by instruction type (see PTRA for details):

- `PTRB++` — Post-increment by SCALE bytes
- `PTRB--` — Post-decrement by SCALE bytes
- `++PTRB` — Pre-increment by SCALE bytes
- `--PTRB` — Pre-decrement by SCALE bytes
- `PTRB[index]` — Indexed access: address = PTRB + (index × SCALE)
- `PTRB++[index]` — Post-update indexed: use PTRB, then PTRB += index × SCALE
- `++PTRB[index]` — Pre-update indexed: PTRB += index × SCALE, then use PTRB

**Example**:
```pasm2
        mov     ptrb, ##hub_source      ' Set PTRB to source address
        rdlong  data, ptrb++            ' Read long, PTRB += 4 (SCALE=4)
        rdword  wval, ptrb++            ' Read word, PTRB += 2 (SCALE=2)
        wrlong  data, ptrb[8]           ' Address: PTRB + (8 × 4) = PTRB+32

        ' COGINIT sets PTRB in launched cog
        coginit cognumber, ##code_addr  ' PTRB in target cog gets code_addr
```

**Related**: [PTRA](#ptra), RDLONG, WRLONG, COGINIT



### DIRA {#dira}

Address $1FA. Direction register A for pins 0-31. Controls which of these pins the cog drives.

**Access**: Read/Write

**Bit Field**:

| Bits | Name | Description |
|------|------|-------------|
| 31:0 | DIR | Per pin: 1 = this cog drives, 0 = it does not |

**Usage**: DIRA controls the direction of pins 0-31. Setting a bit to 1 makes this cog drive the corresponding pin with its OUTA bit. Clearing a bit to 0 releases this cog's drive only: the DIR bits of all cogs are OR'd at the pins, so another cog can still drive the pin. The pin starts to change three clocks after the instruction that writes the register. The pin state can be read from INA.

**Example**:
```pasm2
        mov     DIRA, ##$00FF_0000      ' Set pins 16-23 as outputs
        or      DIRA, #1                ' Set pin 0 as output
        andn    DIRA, ##$0000_00FF      ' Release pins 0-7 (this cog)

        ' Single-instruction update
        mov     DIRA, new_directions    ' Write all 32 direction bits
```

**Related**: [DIRB](#dirb), [OUTA](#outa), [INA](#ina), DIRC, DIRH, DIRL



### DIRB {#dirb}

Address $1FB. Direction register B for pins 32-63. Controls which of these pins the cog drives.

**Access**: Read/Write

**Bit Field**:

| Bits | Name | Description |
|------|------|-------------|
| 31:0 | DIR | Per pin: 1 = this cog drives, 0 = it does not |

**Usage**: DIRB controls the direction of pins 32-63 in the same way that DIRA controls pins 0-31. The bit positions map to pins 32-63, where bit 0 controls pin 32 and bit 31 controls pin 63. A write to the whole register also covers P58-P63, which serve the boot flash, SD card and host serial link (P62 is serial TX).

**Example**:
```pasm2
        mov     DIRB, #0                ' Release pins 32-63, P58-P63 too
        or      DIRB, #1                ' Set pin 32 as output
        andn    DIRB, ##$0000_FFFF      ' Release pins 32-47
```

**Related**: [DIRA](#dira), [OUTB](#outb), [INB](#inb)



### OUTA {#outa}

Address $1FC. Output register A for pins 0-31. Sets the output state for pins configured as outputs.

**Access**: Read/Write

**Bit Field**:

| Bits | Name | Description |
|------|------|-------------|
| 31:0 | OUT | Output state for each pin: 1 = high, 0 = low |

**Usage**: OUTA sets the output state for pins 0-31. Only affects pins configured as outputs via DIRA. To read the actual pin states, use INA. When multiple cogs drive the same pin, the outputs are OR'd together—if any cog outputs high, the pin goes high.

**Example**:
```pasm2
        mov     OUTA, #0                ' Clear all outputs 0-31
        or      OUTA, #1                ' Set pin 0 high
        xor     OUTA, ##$0000_00FF      ' Toggle pins 0-7
        andn    OUTA, pin_mask          ' Clear specific outputs

        ' Single-instruction update
        mov     OUTA, new_pattern       ' Write all 32 output state bits
```

**Related**: [OUTB](#outb), [DIRA](#dira), [INA](#ina), OUTC, OUTH, OUTL



### OUTB {#outb}

Address $1FD. Output register B for pins 32-63. Sets the output state for pins configured as outputs.

**Access**: Read/Write

**Bit Field**:

| Bits | Name | Description |
|------|------|-------------|
| 31:0 | OUT | Output state for each pin: 1 = high, 0 = low |

**Usage**: OUTB sets the output state for pins 32-63. Only affects pins configured as outputs via DIRB. The bit positions map to pins 32-63, where bit 0 controls pin 32 and bit 31 controls pin 63. When multiple cogs drive the same pin, the outputs are OR'd together.

**Example**:
```pasm2
        mov     OUTB, pattern           ' Set output pattern for pins 32-63
        andn    OUTB, mask              ' Clear specific outputs
        or      OUTB, #1                ' Set pin 32 high
        xor     OUTB, toggle_mask       ' Toggle specific pins
```

**Related**: [OUTA](#outa), [DIRB](#dirb), [INB](#inb)



### INA {#ina}

Address $1FE. Input register A for pins 0-31. Reads the current state of pins regardless of direction setting.

**Access**: Read-only for pin states (overlaid as IJMP0, R/W, during a debug ISR)

**Bit Field**:

| Bits | Name | Description |
|------|------|-------------|
| 31:0 | IN | Current state of each pin: 1 = high, 0 = low |

**Usage**: INA returns the read state of pins 0-31, regardless of whether they are configured as inputs or outputs, subject to the input conditions under Important Behaviors. This allows output pins to be read back to verify their state. A read of INA returns the state the pins had three clocks before the instruction started (TESTP and TESTPN: two clocks), so a read placed directly after an instruction that drives a pin returns the old level. During a debug ISR, $1FE is overlaid as IJMP0 — the debug-interrupt jump address — and becomes read/write (it is initialized to $1F8, the debug-ISR-entry routine, on COGINIT).

**Example**:
```pasm2
                mov     state, INA              ' Read all pins 0-31
                test    INA, #1             wz  ' Test if pin 0 is high
        if_nz   jmp     #pin_high

                and     inputs, INA             ' Mask input pins

                ' Wait for pin high
.wait           test    INA, pin_mask       wz
        if_z    jmp     #.wait
```

**Related**: [INB](#inb), [DIRA](#dira), [OUTA](#outa)



### INB {#inb}

Address $1FF. Input register B for pins 32-63. Reads the current state of pins regardless of direction setting.

**Access**: Read-only for pin states (overlaid as IRET0, R/W, during a debug ISR)

**Bit Field**:

| Bits | Name | Description |
|------|------|-------------|
| 31:0 | IN | Current state of each pin: 1 = high, 0 = low |

**Usage**: INB returns the read state of pins 32-63, regardless of whether they are configured as inputs or outputs, with the same conditions and read timing as [INA](#ina). The bit positions map to pins 32-63, where bit 0 represents pin 32 and bit 31 represents pin 63. During a debug ISR, $1FF is overlaid as IRET0 (the debug-interrupt return address) and becomes read/write.

**Example**:
```pasm2
                mov     state, INB              ' Read all pins 32-63
                test    INB, ##$8000_0000   wz  ' Test if pin 63 is high
        if_z    jmp     #pin_low

                ' Copy input pattern to output
                mov     OUTB, INB
```

**Related**: [INA](#ina), [DIRB](#dirb), [OUTB](#outb)



## Non-Memory-Mapped Registers

Several critical registers exist outside the cog RAM address space and are accessed only through specific instructions.

### Program Counter (PC)

The program counter is a 20-bit register holding the address of the currently executing instruction. Its value also selects the execution domain: $00000-$001FF fetches from cog register RAM, $00200-$003FF from lookup RAM, and $00400 and above from hub RAM.

**Access**: No dedicated read instruction; the PC value is captured implicitly as the return address a call saves (`CALLD`, `CALL`, `CALLPA`, `CALLPB`), and is modified by jumps and calls

**Range**: $00000-$FFFFF (full hub address space)

**Usage**: In cog-exec and LUT-exec the PC increments by 1 after each instruction, addressing the next register. In hub-exec it increments by 4, addressing the next instruction, four bytes on. Jump and call instructions modify the PC to change program flow. The PC wraps at the 20-bit boundary when incremented beyond $FFFFF.

**Example**:
```pasm2
        ' Cog or LUT code only: $ counts instructions here
        calld   current_addr, #$+1      ' Capture return address (= next PC)
        and     current_addr, ##$FFFFF  ' Isolate the 20-bit PC value

        ' PC modified by control flow
        jmp     #target                 ' Sets PC to target address
        call    #subroutine             ' Saves return addr (next instr)
```

**Related**: CALLD, CALL, JMP



### The Q Register and CORDIC Results

These are two separate mechanisms that are easily conflated, because SETQ supplies an operand to the CORDIC and GETQX/GETQY retrieve its results. They are not the same storage.

**The Q register** is a 32-bit value that SETQ and SETQ2 write as an extra operand for the instruction that follows them. Q keeps the value until XORO32, RDLUT, GETXACC or CRCNIB changes it, or until COGINIT, QDIV, QFRAC or QROTATE executes without a preceding SETQ and sets it to zero. No instruction reads Q directly; MUXQ into a zeroed register reads it back:

```pasm2
        mov     qval, #0
        muxq    qval, ##$FFFF_FFFF      ' qval = Q
```

Q supplies:

1. **Block transfer counts**: SETQ or SETQ2 before RDLONG/WRLONG/WMLONG converts the transfer into a multi-long block move. The value is the number of longs minus 1.
2. **An optional extra CORDIC operand**: the meaning of Q depends on the command. SETQ before QDIV supplies the upper long of the 64-bit dividend; before QFRAC it supplies the lower long of the dividend; before QROTATE it supplies the Y term. Without a SETQ, Q is zero for these commands.
3. **The PTRA value** passed to a cog started by the COGINIT that follows.
4. **The bit mask** for MUXQ.
5. **A CT target** that ends a WAITxxx instruction early.
6. **A new NCO frequency** for XINIT, XZERO and XCONT.
7. **The four input bits** of CRCNIB, taken from Q[31:28].
8. **A span override**: a SETQ immediately before a span instruction (an ALTx, or the AUGS or AUGD that `##` adds, may stand between) replaces its span field with the low five bits of the value. Span instructions are the BITx, DIRx, OUTx, FLTx, DRVx, WRPIN, WXPIN, WYPIN and AKPIN forms.

**CORDIC results** are held in the CORDIC solver's own result registers, not in Q. A CORDIC command's two 32-bit results become available 55 clocks after the command is issued, and are retrieved with GETQX (the X result) and GETQY (the Y result). Both instructions stall until the result arrives, so no explicit wait is needed. Results are not queued: a result not read in time is overwritten by the next to arrive. QDIV places its quotient in the X result and its remainder in the Y result.

Reading a result when none is available and none is in progress completes in two clocks and raises the QMT event flag — which is how a premature read is detected, since the instruction does not fault.

**Example**:
```pasm2
        setq    y                       ' Y term of QROTATE via Q
        qrotate x, angle                ' Rotate (X, Y) by angle
        getqx   result_x                ' Get the X result from the CORDIC
        getqy   result_y                ' Get the Y result from the CORDIC

        ' Block transfer setup
        setq    #15                     ' Setup for 16-long transfer
        rdlong  buffer, ptra++          ' Read 16 longs using Q count

        ' Division
        qdiv    dividend, divisor       ' Quotient becomes the X result
        getqx   quotient                ' Read quotient (X result)
        getqy   remainder               ' Read remainder (Y result)
```

**Related**: GETQX, GETQY, SETQ, SETQ2, QROTATE, QVECTOR, QDIV



### System Counter (CT)

The system counter is a free-running 64-bit counter (Rev B/C silicon) that increments on every system clock cycle. It is global across all cogs—all cogs reading the lower 32 bits simultaneously receive the same value. GETCT returns the lower 32 bits by default, or the upper 32 bits with WC.

**Hardware:** In a cog whose group of four (cogs 0-3 or 4-7) had no running cog at a wrap of the lower long, `GETCT WC` returns an upper long that is behind by one for each missed wrap, until the group runs through its next wrap. Keeping one cog of each group in use running from start-up prevents this; `GETCT` without WC is not affected (see [GETCT](#getct)).

**Access**: Read via GETCT, used by ADDCT1/ADDCT2/ADDCT3 and WAITCT1/WAITCT2/WAITCT3

**Resolution**: One system clock cycle (5 ns at 200 MHz)

**Usage**: CT provides precise timing for delays, timeouts, and event synchronization. The lower 32 bits wrap approximately every 21.5 seconds at 200 MHz. For precise waits, read the current CT value, add the desired delay to compute a target time, and wait until CT has passed that target. This approach compensates for instruction execution time between reading CT and initiating the wait.

**Example**:
```pasm2
                getct   target                  ' Get current time
                addct1  target, ##delay_cycles  ' target = now + delay
                waitct1                         ' Wait til CT passes it

                ' Timeout pattern: max_cycles below 2^31
                getct   timeout
                add     timeout, ##max_cycles
.loop           ' ... do work ...
                getct   now
                cmpm    now, timeout        wc  ' C = 1 until timeout
        if_nc   jmp     #timed_out
                jmp     #.loop
```

**Related**: GETCT, ADDCT1, ADDCT2, ADDCT3, WAITCT1, WAITCT2, WAITCT3



### Hardware Random Number Generator (RANDOM)

The random number generator is a high-quality pseudo-random generator (Xoroshiro128**) implemented in hardware. It is true-random seeded at startup (the boot ROM seeds it from thermal noise) and iterates every clock, so a fresh value is available on each read.

**Access**: Read via GETRND

**Features**: High-quality pseudo-random generation (Xoroshiro128**), true-random seeded at startup, iterates every clock

**Usage**: Each execution of GETRND returns a new 32-bit value. The generator iterates every clock in hardware, so consecutive reads produce different values.

**Example**:
```pasm2
        getrnd  random_value            ' Get 32-bit random number

        ' Generate random in range 0-99
        getrnd  temp
        qmul    temp, #100              ' Multiply by 100
        getqy   random_0_99             ' High 32 bits = value*100/2^32

        ' Random bit
        getrnd  temp
        shr     temp, #31               ' Get bit 31 (random 0 or 1)
```

**Related**: GETRND, QMUL (for scaling random values)



### C and Z Flags

The carry (C) and zero (Z) flags are 1-bit condition flags that store the results of tests and arithmetic operations.

**Access**: Set by instructions with WC, WZ, or WCZ effects; tested by conditional instruction execution

**Persistence**: Flags maintain their values until explicitly modified by another instruction with WC/WZ/WCZ

**Usage**: The C and Z flags enable conditional execution and branching. Most ALU instructions can update these flags based on their results. Conditional prefixes (IF_Z, IF_NZ, IF_C, IF_NC, etc.) determine whether an instruction executes based on flag states.

**Flag Setting**:

- **WZ**: Sets Z flag based on result (Z=1 if result is zero)
- **WC**: Sets C flag based on operation (carry out, bit shifted out, etc.)
- **WCZ**: Sets both flags

**Example**:
```pasm2
                cmp     value, #100         wz  ' Compare, set Z if equal
        if_z    jmp     #equal

                test    flags, ##$8000_0000 wc  ' Test bit 31, put in C
        if_c    jmp     #bit_set

                add     sum, addend         wc  ' Add, set C if overflow
        if_c    jmp     #overflow

                shr     data, #1            wc  ' Shift right, C = bit out
```

**Related**: All conditional execution (IF_xx), CMP, TEST, and ALU instructions with WC/WZ/WCZ



## Common Usage Patterns

### Pin Control

Toggle a pin:
```pasm2
        xor     OUTA, pin_mask          ' Toggle pin
```

Wait for pin high:
```pasm2
.wait           test    INA, pin_mask       wz
        if_z    jmp     #.wait
```

Copy inputs to outputs:
```pasm2
        mov     OUTA, INA               ' Mirror inputs to outputs
```

Write all 32 output state bits:
```pasm2
        mov     OUTA, new_pattern       ' Only pins this cog drives change
```



### Hub RAM Access

Block read with pointer:
```pasm2
        mov     ptra, ##hub_buffer
        setq    #count-1                ' Transfer 'count' longs
        rdlong  cog_buffer, ptra++      ' Read block, auto-increment PTRA
```

Dual buffer operation:
```pasm2
        mov     ptra, ##source_buffer
        mov     ptrb, ##dest_buffer
        setq    #15                     ' Transfer 16 longs
        rdlong  temp, ptra++            ' Read from PTRA
        setq    #15
        wrlong  temp, ptrb++            ' Write to PTRB
```



### Interrupt Setup

Configure a periodic interrupt on CT1:
```pasm2
        mov     IJMP1, ##handler_addr   ' Set handler address first
        getct   deadline
        addct1  deadline, ##period      ' Set the first target
        setint1 #event_ct1              ' Enable INT1 for CT1 event

main    ' ... main program; it must not run on into the handler ...
        jmp     #main

handler_addr
        ' ... handle interrupt ...
        addct1  deadline, ##period      ' Next target; clears the CT1 flag
        reti1                           ' Return to interrupted code

deadline res    1
```



### Timing Operations

Precise delay:
```pasm2
        getct   target                  ' Get current time
        addct1  target, ##delay_cycles  ' Add delay
        waitct1                         ' Wait until target time
```

Timeout detection:
```pasm2
                getct   deadline                ' max_time below 2^31
                add     deadline, ##max_time
.loop           ' ... do work ...
                getct   now
                cmpm    now, deadline       wc  ' C = 1 until deadline
        if_nc   jmp     #timeout
                ' ... continue if not timed out ...
                jmp     #.loop
```



## Important Behaviors

**Multi-Cog Pin Control**: When multiple cogs drive the same pin as an output, the pin outputs are OR'd together. If any cog outputs high, the pin goes high. This enables cooperative control but requires coordination to avoid conflicts.

**Smart Pin Interaction**: When a pin has a smart pin mode selected, DIR no longer controls the pin's output enable — it becomes an active-low **reset** for the smart pin circuitry. A smart pin is configured with WRPIN/WXPIN/WYPIN while its DIR bit is low, then started by raising DIR, and can be reset at any time by lowering and re-raising DIR. The output enable is then governed by a WRPIN configuration field, the smart pin may drive the output state directly, and IN becomes a completion or event flag rather than the pin's input level.

**Output Delay**: When an instruction changes a DIR or OUT bit, the pin starts to change three clocks after that instruction.

**Input Reading**: For a pin with no smart pin mode selected, INA and INB return the pin's read state regardless of direction settings, which allows an output to be read back for verification. The pin's input selector, filter and pin mode (WRPIN fields %AAAA, %FFF and %M) can change what the bit carries. When a smart pin mode is selected, that pin's IN bit instead serves as a completion or event flag raised by the smart pin.

**Pointer Auto-Modification**: When using PTRA++ or PTRB++ addressing modes, the pointer update occurs after the memory access completes. The modification affects subsequent operations using that pointer.

**PC Wrap Behavior**: The program counter wraps at the 20-bit boundary ($FFFFF → $00000). On the 512 KB silicon, hub RAM ends at $7FFFF, which is not the wrap point: code that runs past it continues into addresses that read $00. The top 16 KB of hub RAM is also addressable at $FC000-$FFFFF.

**Per-Cog Independence**: Each cog has its own independent copy of all special registers. Changes in one cog do not affect other cogs' registers, enabling parallel independent operation.
