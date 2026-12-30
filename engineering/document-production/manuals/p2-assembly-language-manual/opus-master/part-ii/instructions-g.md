# Instructions: G

This section contains all PASM2 instructions beginning with the letter G.



::: instrheader
## GETBRK {#getbrk}
Get Breakpoint Status

[Interrupts](#interrupts) - Retrieves breakpoint or cog status information.
:::

**GETBRK**  *Dest*  **WC|WZ|WCZ**

**Result:** Breakpoint or cog status information is retrieved into Dest based on the flag effect specified.

- Dest is a register where the status information is written.
- WC, WZ, or WCZ is **required** — note the absence of braces above. The flag effect is not an optional add-on that updates flags alongside a fixed result; it *selects which of three different results* GETBRK returns. GETBRK with no flag effect does not assemble.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | CZ0 | DDDDDDDDD | 000110101 | per effect† | per effect†† | D | 2 |

† WC: C = skip pattern LSB. WCZ: C = STALLI mode (in a debug ISR, COGINIT).\
†† WZ: Z = 1 if no skip pattern is queued. WCZ: Z = 1 if started in hubexec.


**Related:** [BRK](#brk), [COGBRK](#cogbrk)

**Explanation:**

GETBRK retrieves cog status or debug information into the Dest register. A flag effect is required — WC, WZ, or WCZ selects which information is returned; GETBRK without a flag effect does not assemble.

With the WCZ effect, GETBRK returns the cog's internal status. C = 1 if the cog is in STALLI mode and 0 in ALLOWI mode. Z = 1 if the cog started in hubexec and 0 if in cogexec. During a debug ISR, C instead is 1 if the debug interrupt came from a COGINIT. Dest holds the following:

| Dest bits | Contents (WCZ) |
|:----------|:---------------|
| 31:24 | Debug ISR: break code of the last BRK from normal execution; else 0 |
| 23 | Debug ISR: 1 if the interrupt came from a COGINIT; else 0 |
| 22 | 1 = colorspace converter active |
| 21 | 1 = streamer active |
| 20 | 1 = WRFAST mode, 0 = RDFAST mode |
| 19:16 | INT3 selector (SETINT3) |
| 15:12 | INT2 selector (SETINT2) |
| 11:8 | INT1 selector (SETINT1) |
| 7:6 | INT3 state |
| 5:4 | INT2 state |
| 3:2 | INT1 state |
| 1 | 1 = STALLI mode, 0 = ALLOWI mode |
| 0 | 1 = started in hubexec, 0 = cogexec |

Each interrupt state reads %00 or %01 when idle, %10 when an interrupt is pending, and %11 when the ISR is executing.

With the WC effect, GETBRK reports skip and execution state. C is the LSB of the current SKIP/SKIPF/EXECF/XBYTE pattern, and Dest holds the following:

| Dest bits | Contents (WC) |
|:----------|:--------------|
| 31:28 | CALL depth since the pattern began; skipping is suspended if not 0 |
| 27 | 1 = SKIP mode, 0 = SKIPF/EXECF/XBYTE mode |
| 26 | 1 = LUT sharing enabled (SETLUTS) |
| 25 | 1 = top of stack is $001FF: XBYTE runs on the next _RET_ or RET |
| 24:16 | XBYTE mode |
| 15:0 | Event-trap flags |

The event-trap flags in Dest[15:0] are:

| Bit | Event | Bit | Event |
|:---:|:------|:---:|:------|
| 15 | CORDIC read with nothing coming | 7 | SE4 |
| 14 | Attention requested | 6 | SE3 |
| 13 | Streamer read LUT location $1FF | 5 | SE2 |
| 12 | Streamer NCO rolled over | 4 | SE1 |
| 11 | Streamer finished | 3 | CT passed CT3 |
| 10 | Streamer ready for a command | 2 | CT passed CT2 |
| 9 | FIFO loaded block count and start | 1 | CT passed CT1 |
| 8 | Pin pattern match | 0 | INT1, INT2, or INT3 occurred |

With the WZ effect, GETBRK returns the queued skip pattern. Z = 1 if no SKIP/SKIPF/EXECF/XBYTE pattern is queued (Dest = 0) and 0 if one is queued. Dest holds the full 32-bit pattern, consumed LSB-first to skip subsequent instructions.

GETBRK is essential for implementing debug infrastructure. It works in conjunction with BRK, and with COGBRK to break another cog, to provide breakpoint support.



::: instrheader
## GETBYTE {#getbyte}
Get Byte

[Arithmetic Operations](#arithmetic-operations) - Extracts a specified byte from a 32-bit value.
:::

**GETBYTE**  *Dest, {#}Src, #Num*\
**GETBYTE**  *Dest*

**Operation:** `D = {24'b0, S.BYTE[N]}`

**Result:** Byte Num (0-3) of Src, or a byte from a source described by prior ALTGB instruction, is written to Dest.

- Dest is the register in which to store the byte.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose value contains the target byte to read.
- Num is a 2-bit literal identifying the byte ID (0-3) of Src to read.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1000111 | NNI | DDDDDDDDD | SSSSSSSSS | --- | --- | D | 2 |
| EEEE | 1000111 | 000 | DDDDDDDDD | 000000000 | --- | --- | D | 2 |


**Related:** [ALTGB](#altgb), [GETNIB](#getnib), [GETWORD](#getword), [SETBYTE](#setbyte), [ROLBYTE](#rolbyte)

**Explanation:**

GETBYTE reads the byte identified by Num (0-3) from Src and writes it to Dest. The Num parameter identifies which of the four bytes in the 32-bit value to extract, numbered in least-significant byte order.

Num 0 selects bits [7:0], Num 1 selects bits [15:8], Num 2 selects bits [23:16], and Num 3 selects bits [31:24]. The extracted byte is zero-extended to 32 bits when written to Dest.

The second syntax form (GETBYTE Dest) is intended for use after an ALTGB instruction. This form is useful in loops that iteratively read a series of byte values from contiguous long registers. The ALTGB instruction modifies the subsequent GETBYTE instruction's source register and byte index automatically, enabling efficient sequential byte extraction without explicitly specifying the source and index on each iteration.



::: instrheader
## GETCT {#getct}
Get System Counter

[Miscellaneous](#miscellaneous) - Retrieves the current value of the system counter.
:::

**GETCT**  *Dest*  **{WC}**

**Operation:** `D = CT[31:0]` (or `CT[63:32]` if WC)

**Result:** The current value of the system counter CT is written to Dest.

- Dest is a register where the system counter value is written.
- WC is an optional selector that retrieves the upper 32 bits of the 64-bit counter (Rev B/C silicon). It selects which half is read; the C flag is not written.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | C00 | DDDDDDDDD | 000011010 | --- | --- | D (CT[31:0], or CT[63:32] if WC) | 2 |


**Related:** [ADDCT1/2/3](#addct1), [WAITCT1/2/3](#waitct1)

**Explanation:**

GETCT retrieves the current value of the system counter CT into the Dest register. On Rev B/C silicon, the system counter is a 64-bit counter that is reset to zero on system reset and increments by one on every clock cycle. By default, the lower 32 bits (CT[31:0]) are returned in Dest.

The CT counter provides a continuous, monotonic time reference. The lower 32 bits wrap around from $FFFF_FFFF to $0000_0000 approximately every 21.5 seconds at 200 MHz. This counter is shared across all cogs and provides the foundation for timing operations and synchronization.

**64-bit Counter (Rev B/C):** If the WC effect is specified, the upper 32 bits of the 64-bit counter (CT[63:32]) are written to Dest instead of the lower 32 bits. To capture a full 64-bit timestamp, read the upper half first, with `GETCT WC`, and the lower half with a plain `GETCT` directly after it; this pair gets the full counter. `GETCT WC` holds off interrupts until the next instruction, so no INT1, INT2, or INT3 branch can come between the two reads.

```pasm2
        getct   high_word wc    ' Get upper 32 bits (CT[63:32])
        getct   low_word        ' Then the lower 32 bits (CT[31:0])
```

[Rev C]{.silicon-note topic="64-bit GETCT in an idle cog group"} In a cog whose group of four (cogs 0–3 or 4–7) had no running cog at a wrap of the lower half, `GETCT WC` returns an upper half behind by one for each wrap it missed, until that group's next wrap. Keep one cog of each group you use running from start-up (a cog waiting in `WAITATN`, `WAITX` or `WAITCT1` counts as running), or take no 64-bit time in that group until it has run through one wrap. A plain `GETCT` and every `WAITCT`/`ADDCT` timing are unaffected.

GETCT is commonly used with the ADDCT and WAITCT instruction families to implement precise timing, delays, and event scheduling. The retrieved counter value serves as a time reference for calculating future wait points or measuring elapsed time intervals.



::: instrheader
## GETNIB {#getnib}
Get Nibble

[Arithmetic Operations](#arithmetic-operations) - Extracts a specified nibble from a 32-bit value.
:::

**GETNIB**  *Dest, {#}Src, #Num*\
**GETNIB**  *Dest*

**Operation:** `D = {28'b0, S.NIBBLE[N]}`

**Result:** Nibble Num (0-7) of Src, or a nibble from a source described by prior ALTGN instruction, is written to Dest.

- Dest is the register in which to store the nibble.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose value contains the target nibble to read.
- Num is a 3-bit literal identifying the nibble ID (0-7) of Src to read.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 100001N | NNI | DDDDDDDDD | SSSSSSSSS | --- | --- | D | 2 |
| EEEE | 1000010 | 000 | DDDDDDDDD | 000000000 | --- | --- | D | 2 |


**Related:** [ALTGN](#altgn), [GETBYTE](#getbyte), [GETWORD](#getword), [SETNIB](#setnib), [ROLNIB](#rolnib)

**Explanation:**

GETNIB reads the nibble identified by Num (0-7) from Src and writes it to Dest. The Num parameter identifies which of the eight nibbles in the 32-bit value to extract, numbered in least-significant nibble order.

Num 0 selects bits [3:0], Num 1 selects bits [7:4], Num 2 selects bits [11:8], and so on up to Num 7 which selects bits [31:28]. The extracted nibble is zero-extended to 32 bits when written to Dest.

The second syntax form (GETNIB Dest) is intended for use after an ALTGN instruction. This form is useful in loops that iteratively read a series of nibble values from contiguous long registers. The ALTGN instruction modifies the subsequent GETNIB instruction's source register and nibble index automatically, enabling efficient sequential nibble extraction without explicitly specifying the source and index on each iteration.



::: instrheader
## GETPTR {#getptr}
Get FIFO Hub Pointer

[Hub Memory Access](#hub-memory-access) - Retrieves the current FIFO hub pointer position.
:::

**GETPTR**  *Dest*

**Result:** The current FIFO hub pointer is written to Dest.

- Dest is a register where the FIFO hub pointer is written.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | 000 | DDDDDDDDD | 000110100 | --- | --- | D | 2 |


**Related:** [RDFAST](#rdfast), [WRFAST](#wrfast), [RFBYTE](#rfbyte), [RFWORD](#rfword), [RFLONG](#rflong), [WFBYTE](#wfbyte), [WFWORD](#wfword), [WFLONG](#wflong)

**Explanation:**

GETPTR retrieves the current position of the hub FIFO pointer into the Dest register. This pointer tracks the current hub memory address for FIFO read and write operations initiated by RDFAST or WRFAST.

The hub FIFO pointer advances automatically as data is read from or written to the hub FIFO using the RFBYTE, RFWORD, RFLONG, WFBYTE, WFWORD, or WFLONG instructions. Each FIFO access increments the pointer by the size of the data transferred (1 byte, 2 bytes, or 4 bytes).

GETPTR is useful for monitoring FIFO transfer progress, calculating how much data has been transferred, or determining the current position within a buffer. Until a block wrap, the retrieved value is the hub memory address that the next FIFO read or write operation accesses. After a block wrap the value is not a reliable position: it can keep counting linearly past the end of the block.

GETPTR reads the FIFO position of a program running from cog or LUT RAM. In hub execution the FIFO is feeding instructions.



::: instrheader
## GETQX {#getqx}
Get CORDIC X Result

[CORDIC Coprocessor](#cordic-coprocessor) - Retrieves the X result from the CORDIC solver.
:::

**GETQX**  *Dest*  **{WC|WZ|WCZ}**

**Operation:** `D = CORDIC result X` (waits if not ready); `C = X[31]`

**Result:** The CORDIC X result is written to Dest after waiting if necessary for the computation to complete.

- Dest is a register where the CORDIC X result is written.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | CZ0 | DDDDDDDDD | 000011000 | X[31] | result == 0 | D | 2...58 |


**Related:** [GETQY](#getqy), [QROTATE](#qrotate), [QVECTOR](#qvector), [QMUL](#qmul), [QDIV](#qdiv), [QFRAC](#qfrac), [QSQRT](#qsqrt), [QLOG](#qlog), [QEXP](#qexp)

**Explanation:**

GETQX retrieves the X result from the CORDIC solver into the Dest register. If a CORDIC computation is in progress and its result has not arrived, the instruction waits for it. If no result is available or in progress, the instruction takes two clocks, sets the CORDIC-read-but-empty (QMT) event flag (see [JQMT](#jqmt)), and writes the last X result to Dest.

CORDIC results are not queued. The X result holds the latest to arrive, and one not read before the next arrives is overwritten.

The CORDIC solver performs various mathematical operations including rotation, vectoring, multiplication, division, square root, logarithm, and exponentiation. Its X results are retrieved with GETQX and its Y results with GETQY.

If the WC or WCZ effect is specified, the C flag is set to X[31], which is the sign bit of the result. This allows immediate determination of whether the result is negative (C = 1) or non-negative (C = 0) when interpreting the result as a signed value.

If the WZ or WCZ effect is specified, the Z flag is set (1) if the result equals zero, or is cleared (0) if the result is non-zero.

GETQX takes 2 to 58 clocks in total: 2 clocks if the result is already available, and longer when it must wait for the CORDIC computation to complete.



::: instrheader
## GETQY {#getqy}
Get CORDIC Y Result

[CORDIC Coprocessor](#cordic-coprocessor) - Retrieves the Y result from the CORDIC solver.
:::

**GETQY**  *Dest*  **{WC|WZ|WCZ}**

**Operation:** `D = CORDIC result Y` (waits if not ready); `C = Y[31]`

**Result:** The CORDIC Y result is written to Dest after waiting if necessary for the computation to complete.

- Dest is a register where the CORDIC Y result is written.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | CZ0 | DDDDDDDDD | 000011001 | Y[31] | result == 0 | D | 2...58 |


**Related:** [GETQX](#getqx), [QROTATE](#qrotate), [QVECTOR](#qvector), [QMUL](#qmul), [QDIV](#qdiv), [QFRAC](#qfrac), [QSQRT](#qsqrt), [QLOG](#qlog), [QEXP](#qexp)

**Explanation:**

GETQY retrieves the Y result from the CORDIC solver into the Dest register. If a CORDIC computation is in progress and its result has not arrived, the instruction waits for it. If no result is available or in progress, the instruction takes two clocks, sets the CORDIC-read-but-empty (QMT) event flag (see [JQMT](#jqmt)), and writes the last Y result to Dest.

CORDIC results are not queued. The Y result holds the latest to arrive, and one not read before the next arrives is overwritten.

The CORDIC solver performs various mathematical operations including rotation, vectoring, multiplication, division, square root, logarithm, and exponentiation. Its X results are retrieved with GETQX and its Y results with GETQY.

If the WC or WCZ effect is specified, the C flag is set to Y[31], which is the sign bit of the result. This allows immediate determination of whether the result is negative (C = 1) or non-negative (C = 0) when interpreting the result as a signed value.

If the WZ or WCZ effect is specified, the Z flag is set (1) if the result equals zero, or is cleared (0) if the result is non-zero.

GETQY takes 2 to 58 clocks in total: 2 clocks if the result is already available, and longer when it must wait for the CORDIC computation to complete.



::: instrheader
## GETRND {#getrnd}
Get Random Value

[Miscellaneous](#miscellaneous) - Retrieves a pseudo-random value from the chip's PRNG.
:::

**GETRND**  *Dest*  **{WC|WZ|WCZ}**\
**GETRND**  **WC|WZ|WCZ**

**Operation:** `D = RND[31:0]`; `C = RND[31]`; `Z = RND[30]`

**Result:** The current pseudo-random value is written to Dest, or the random bits are stored in the C and Z flags.

- Dest is a register where the full 32-bit random value is written (first syntax).
- WC, WZ, or WCZ are optional effects to retrieve random bits into flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | CZ0 | DDDDDDDDD | 000011011 | RND[31] | RND[30], unique per cog | D | 2 |
| EEEE | 1101011 | CZ1 | 000000000 | 000011011 | RND[31] | RND[30], unique per cog | --- | 2 |


**Related:** [XORO32](#xoro32), [HUBSET](#hubset)

**Explanation:**

GETRND retrieves the current value from the chip's pseudo-random number generator (PRNG). There is one PRNG, which iterates on every clock and generates 64 fresh bits that are spread among all cogs and smart pins. Each cog receives its own unique set of 32 different bits from that pool, in a scrambled arrangement with some bits inverted, and GETRND samples them.

The first syntax form (GETRND Dest) writes the full 32-bit random value to the Dest register. This provides a complete random word for applications requiring random data, random seeds, or probabilistic algorithms.

The second syntax form (GETRND without Dest) is used when only random flag bits are needed. This form requires at least one flag effect to be specified, otherwise the instruction has no visible effect.

If the WC or WCZ effect is specified, the C flag is set to RND[31], which is the most significant bit of the current random value.

If the WZ or WCZ effect is specified, the Z flag is set to RND[30]. Because each cog receives its own unique bits of the PRNG output, the value, and so this bit, differs from cog to cog.

The random value is produced by the P2's Xoroshiro128** pseudo-random number generator, which has 128 bits of state, advances every clock cycle, and has an extremely long period (2^128^ - 1).



::: instrheader
## GETSCP {#getscp}
Get Oscilloscope Samples

[Pin I/O and Smart Pins](#pin-io-and-smart-pins) - Retrieves four 8-bit oscilloscope samples.
:::

**GETSCP**  *Dest*

**Operation:** `D = {ch3[7:0], ch2[7:0], ch1[7:0], ch0[7:0]}`

**Result:** Four 8-bit oscilloscope samples are written to Dest as D = {ch3[7:0], ch2[7:0], ch1[7:0], ch0[7:0]}.

- Dest is a register where the four oscilloscope samples are written.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | 000 | DDDDDDDDD | 001110001 | --- | --- | D | 2 |


**Related:** [SETSCP](#setscp), [RDPIN](#rdpin), [WXPIN](#wxpin)

**Explanation:**

GETSCP retrieves the current samples from the four-channel digital oscilloscope into the Dest register. The four bytes are the low bytes of the RDPIN values of the four pins in one block, carried by the SCOPE data pipe.

The four samples are arranged in the Dest register with channel 0 in bits [7:0], channel 1 in bits [15:8], channel 2 in bits [23:16], and channel 3 in bits [31:24]. Each channel provides an 8-bit unsigned sample value ranging from 0 to 255.

[SETSCP](#setscp) enables the pipe with D[6] and selects the four-pin block that feeds it with D[5:2]; the pins are not selected individually. A GETSCP immediately after a SETSCP still reads the previous block, so one 2-clock instruction, such as NOP, goes between them. With the pipe disabled, GETSCP returns the last bytes it carried. To capture ADC samples, the pins of the block that are used as ADC inputs are placed in an ADC sample or ADC scope smart pin mode and enabled.

This instruction is useful for real-time signal monitoring, debugging, and creating oscilloscope-like functionality for analyzing digital signals or pin states within the P2 system.



::: instrheader
## GETWORD {#getword}
Get Word

[Arithmetic Operations](#arithmetic-operations) - Extracts a specified word from a 32-bit value.
:::

**GETWORD**  *Dest, {#}Src, #Num*\
**GETWORD**  *Dest*

**Operation:** `D = {16'b0, S.WORD[N]}`

**Result:** Word Num (0-1) of Src, or a word from a source described by prior ALTGW instruction, is written to Dest.

- Dest is the register in which to store the word.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose value contains the target word to read.
- Num is a 1-bit literal identifying the word ID (0-1) of Src to read.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001001 | 1NI | DDDDDDDDD | SSSSSSSSS | --- | --- | D | 2 |
| EEEE | 1001001 | 100 | DDDDDDDDD | 000000000 | --- | --- | D | 2 |


**Related:** [ALTGW](#altgw), [GETNIB](#getnib), [GETBYTE](#getbyte), [SETWORD](#setword), [ROLWORD](#rolword)

**Explanation:**

GETWORD reads the word identified by Num (0-1) from Src and writes it to Dest. The Num parameter identifies which of the two words in the 32-bit value to extract, numbered in least-significant word order.

Num 0 selects bits [15:0] (the lower word), and Num 1 selects bits [31:16] (the upper word). The extracted word is zero-extended to 32 bits when written to Dest.

The second syntax form (GETWORD Dest) is intended for use after an ALTGW instruction. This form is useful in loops that iteratively read a series of word values from contiguous long registers. The ALTGW instruction modifies the subsequent GETWORD instruction's source register and word index automatically, enabling efficient sequential word extraction without explicitly specifying the source and index on each iteration.



::: instrheader
## GETXACC {#getxacc}
Get Goertzel Accumulators

[Streamer](#streamer) - Retrieves Goertzel X and Y accumulators from the streamer.
:::

**GETXACC**  *Dest*

**Operation:** `D = Goertzel X accumulator`; the next instruction's S = Y accumulator; both accumulators are cleared while a Goertzel command is running

**Result:** The streamer's Goertzel X accumulator is written to Dest and the Y accumulator is written to the next instruction's S field. While a Goertzel command is running, both accumulators are cleared.

- Dest is a register where the Goertzel X accumulator value is written.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | 000 | DDDDDDDDD | 000011110 | --- | --- | D | 2 |


**Related:** [XCONT](#xcont), [XINIT](#xinit), [XZERO](#xzero)

**Explanation:**

GETXACC retrieves the two Goertzel accumulators from the streamer, which are used for frequency detection and digital signal processing applications. The Goertzel algorithm accumulates signal correlation data that can be used to detect specific frequencies in an input signal.

The X accumulator value is written directly to the Dest register. The Y accumulator value is written to the S field of the immediately following instruction, utilizing the P2's next-instruction operand modification capability. While a Goertzel command is running, the read also clears the X and Y accumulators to zero.

[Rev C]{.silicon-note topic="GETXACC clears only during a Goertzel burst"} The read clears the accumulators only while a Goertzel command is running. With the streamer idle, or in any other mode, it returns the running total and clears nothing, so a second idle read returns the same numbers and the totals keep growing from one burst to the next. To get one burst's sums, read before the burst and after it, and subtract.

[Rev C]{.silicon-note topic="Goertzel last term lands in the next burst"} A read after a Goertzel burst of N clocks holds N−1 terms: the last term is held back and added on the first clock of the next Goertzel burst, and waiting does not deliver it. For an exact SINC1 sum, deliver it before each idle read: run the same command with its count set to 4 and `S[15:12]` = 0, then `WAITXFI`. The zero-term burst does not flush a SINC2 sum.

This dual-retrieval mechanism allows both accumulator values to be captured in a compact instruction sequence. The following instruction must have an S field that can receive the Y accumulator value. Typically, this is a MOV or similar instruction where the S operand receives the Y accumulator data.

GETXACC is used in conjunction with the streamer's Goertzel mode, configured via XINIT and controlled via XCONT. The retrieved accumulator values represent the correlation between the input signal and the reference frequency configured in the Goertzel algorithm.



