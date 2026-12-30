# Instructions: X

This section contains all PASM2 instructions beginning with the letter X. The X instructions include the XOR logic operation, the xoroshiro32++ PRNG instruction, and the streamer control family.



::: instrheader
## XCONT {#xcont}
Execute Continue

[Streamer](#streamer) - Buffers a streamer command continuing from current phase.
:::

**XCONT**  *{#}Dest, {#}Src*

**Result:** Buffers a new streamer command to execute when the current command completes its final NCO rollover, continuing from current phase.

- Dest is the streamer mode configuration.
- Src is mode-dependent data (immediate data, a LUT index or LUT base address, a color value, an ADC select or a configuration value), or is ignored; it is never a hub address.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1100110 | 0LI | DDDDDDDDD | SSSSSSSSS | --- | --- | --- | 2+ |


**Related:** [XINIT](#xinit), [XZERO](#xzero), [XSTOP](#xstop), [WAITXFI](#waitxfi)

**Explanation:**

XCONT buffers a new streamer command that executes when the current command completes its final NCO rollover. Unlike XINIT and XZERO, XCONT preserves the phase accumulator, allowing continuation of streamer operations without a phase discontinuity. XINIT resets the phase; XCONT continues it.

Use this instruction to chain multiple streamer operations together while maintaining phase coherence. The buffered command waits for the current command's NCO (numerically controlled oscillator) to complete its final rollover before activation. If the streamer count has already run down to 0, XCONT does not wait. If the prior command used `$FFFF` as its count (running perpetually without decrementing), XCONT waits only for the next NCO rollover, at which point the new command begins.

The mode word in Dest specifies the streamer configuration including pin assignments, data direction, and transfer format. The Src parameter provides mode-dependent data (immediate data, a LUT index or LUT base address, a color value, an ADC select or a configuration value), or is ignored, depending on the mode configuration; hub data reaches the streamer through the FIFO set up by RDFAST or WRFAST, never through Src.



::: instrheader
## XINIT {#xinit}
Execute Initialize

[Streamer](#streamer) - Issues a streamer command immediately with phase reset to zero.
:::

**XINIT**  *{#}Dest, {#}Src*

**Result:** Issues a streamer command immediately with the phase accumulator reset to zero.

- Dest is the streamer mode configuration.
- Src is mode-dependent data (immediate data, a LUT index or LUT base address, a color value, an ADC select or a configuration value), or is ignored; it is never a hub address.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1100101 | 0LI | DDDDDDDDD | SSSSSSSSS | --- | --- | --- | 2 |


**Related:** [XCONT](#xcont), [XZERO](#xzero), [XSTOP](#xstop), [WAITXFI](#waitxfi), [SETXFRQ](#setxfrq)

**Explanation:**

XINIT starts a streamer operation immediately, resetting the phase accumulator to zero. This provides a clean starting point for high-speed data transfers between hub memory and I/O pins.

The streamer operates as a hardware DMA engine, transferring data without cog intervention. The mode word in Dest configures critical parameters:

- Transfer direction (input from pins to hub, output from hub to pins, or output of immediate or LUT data supplied by the cog)
- Number of pins involved in the transfer
- Data formatting (bit order, byte packing, word sizes)

Dest[15:0] is the transfer count, in NCO rollovers. A count of zero stops the streamer immediately; a count of `$FFFF` runs the command perpetually without decrementing, so the largest terminating count is `$FFFE`.

The Src parameter provides mode-dependent data (immediate data, a LUT index or LUT base address, a color value, an ADC select or a configuration value), and is ignored by some modes. It is never a hub address: hub data moves through the FIFO set up by RDFAST or WRFAST.

XINIT commonly coordinates with smart pins to achieve maximum I/O throughput:

```pasm2
        XINIT   mode, data         ' Start data transfer
        WYPIN   count, #clk_pin    ' Start clock generation
        WAITXFI                    ' Wait for completion
```

The streamer runs on its own after XINIT, so the cog is free to start the smart pin while the streamer command runs.

For a command that drives pins, set DIR high on those pins (DIRH or DRVL) before the XINIT: the streamer supplies their output state, not their output enable.



::: instrheader
## XOR {#xor}
Exclusive Or

[Arithmetic Operations](#arithmetic-operations) - Performs bitwise exclusive OR of Dest and Src.
:::

**XOR**  *Dest, {#}Src*  **{WC/WZ/WCZ}**

**Operation:** `D = D ^ S`; `C = parity of result`

**Result:** Dest XOR Src is stored in Dest. Optionally sets C to parity of result and Z if result equals zero.

- Dest is the register containing the value to XOR with Src.
- Src is a register, 9-bit literal, or 32-bit augmented literal (##) whose value is XORed with Dest.
- WC sets C to the parity (odd number of 1 bits) of the result.
- WZ sets Z if the result equals zero.
- WCZ sets both C and Z.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0101011 | CZI | DDDDDDDDD | SSSSSSSSS | parity of result | result == 0 | D | 2 |


**Related:** [AND](#and), [OR](#or), [ANDN](#andn), [TEST](#test)

**Explanation:**

XOR performs a bitwise exclusive OR operation between Dest and Src, storing the result in Dest. Each bit position in the result is set to 1 if the corresponding bits in Dest and Src differ, or 0 if they match.

| Dest | Src | Result |
|:----:|:---:|:------:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

The exclusive OR operation has several important properties:

- XORing a value with itself produces zero (useful for clearing registers)
- XORing a value with all 1s produces the bitwise complement
- XORing twice with the same value returns the original (useful for simple encryption)
- XOR is commutative: A XOR B equals B XOR A

When the WC effect is specified, the C flag receives the parity of the result—set to 1 if the result contains an odd number of 1 bits, or cleared to 0 for an even number. This provides a fast parity calculation.

When the WZ effect is specified, the Z flag is set if the result equals zero (meaning Dest and Src were identical), or cleared if the result is non-zero (Dest and Src differ in at least one bit).



::: instrheader
## XORO32 {#xoro32}
Xoroshiro 32

[Arithmetic Operations](#arithmetic-operations) - Generates next pseudo-random number using xoroshiro32++ algorithm.
:::

**XORO32**  *Dest*

**Result:** Dest is updated with the next PRNG state. The generated random value is placed into the S field of the next instruction.

- Dest is the register containing the 32-bit PRNG state.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | 000 | DDDDDDDDD | 001101000 | --- | --- | D | 2 |


**Related:** [GETRND](#getrnd), [SETQ](#setq)

**Explanation:**

XORO32 runs two steps of the xoroshiro32++ pseudo-random number generator (constants [13,5,10,9]) on the 32-bit state in Dest, in 2 clocks. It updates the state and makes the 32-bit result available to the next instruction by injecting it into that instruction's S field. The instruction following XORO32 is shielded from interrupts.

```pasm2
        MOV     seed, initial_value  ' Initialize with non-zero seed

.loop   XORO32  seed                 ' Advance PRNG state
        MOV     random_val, 0        ' Next instruction receives random in S
        ' Process random_val...
```

The random value appears in the S field of the instruction immediately following XORO32. This means the next instruction must be one that reads from S, and the value specified for S in that instruction's encoding is ignored—it gets replaced by the random value. XORO32 also sets Q to the PRNG result, and Q keeps that value until an instruction that overwrites Q executes (SETQ, SETQ2, RDLUT, GETXACC, CRCNIB, or a COGINIT/QDIV/QFRAC/QROTATE without a preceding SETQ).

The seed value in Dest must be non-zero. A seed of zero will produce only zero values. For best results, initialize the seed with a value from GETRND or another entropy source.



::: instrheader
## XSTOP {#xstop}
Execute Stop

[Streamer](#streamer) - Immediately halts the active streamer operation.
:::

**XSTOP**

**Result:** The currently active streamer operation terminates immediately.

- Takes no operands.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1100101 | 011 | 000000000 | 000000000 | --- | --- | --- | 2 |


**Related:** [XINIT](#xinit), [XCONT](#xcont), [XZERO](#xzero), [WAITXFI](#waitxfi)

**Explanation:**

XSTOP immediately halts any active streamer operation. This provides programmatic control to abort streamer transfers before completion.

When XSTOP executes, the streamer hardware stops all data movement and pin activity.

XSTOP is useful when:

- Error conditions require aborting a transfer
- Dynamic control flow needs to terminate streaming based on data content
- Cleanup is required before reconfiguring the streamer

WAITXFI is not used after XSTOP: on an idle streamer, XSTOP does not necessarily set the streamer-finished flag (see [WAITXFI](#waitxfi)).

After XSTOP, the streamer remains idle until a new streamer command is issued. XSTOP is itself an alias for XINIT #0,#0, so it leaves the phase accumulator zeroed. To restart, issue XINIT, which begins a new command with phase reset to zero. XZERO and XCONT also start a command when the streamer count has already run down to 0, because they do not wait in that case; XZERO resets the phase, and XCONT continues it.



::: instrheader
## XZERO {#xzero}
Execute Zero

[Streamer](#streamer) - Buffers a streamer command with phase reset to zero.
:::

**XZERO**  *{#}Dest, {#}Src*

**Result:** Buffers a new streamer command to execute when the current command completes, resetting phase to zero.

- Dest is the streamer mode configuration.
- Src is mode-dependent data (immediate data, a LUT index or LUT base address, a color value, an ADC select or a configuration value), or is ignored; it is never a hub address.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1100101 | 1LI | DDDDDDDDD | SSSSSSSSS | --- | --- | --- | 2+ |


**Related:** [XINIT](#xinit), [XCONT](#xcont), [XSTOP](#xstop), [WAITXFI](#waitxfi)

**Explanation:**

XZERO buffers a new streamer command that executes when the current command completes its final NCO rollover, with the phase accumulator reset to zero. This combines the buffering behavior of XCONT with the phase-zeroing behavior of XINIT.

The buffered command waits for the current streamer operation's NCO (numerically controlled oscillator) to complete its final rollover before activation. When activation occurs, the phase accumulator resets to zero, providing a clean starting point for the new operation. If the prior command used `$FFFF` as its count (running perpetually without decrementing), XZERO waits only for the next NCO rollover, at which point the new command begins.

Use this instruction to chain multiple streamer operations where each operation should start from a known phase state. This applies when switching between different streamer modes or when phase coherence between operations is not required.

The mode word in Dest specifies the streamer configuration including pin assignments, data direction, and transfer format. The Src parameter provides mode-dependent data (immediate data, a LUT index or LUT base address, a color value, an ADC select or a configuration value), or is ignored, depending on the mode configuration; hub data reaches the streamer through the FIFO set up by RDFAST or WRFAST, never through Src.


