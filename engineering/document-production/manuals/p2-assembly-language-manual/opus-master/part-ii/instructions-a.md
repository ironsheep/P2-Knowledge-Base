# Instructions: A

This section contains all PASM2 instructions beginning with the letter A.



::: instrheader
## ABS {#abs}
Absolute Value

[Arithmetic Operations](#arithmetic-operations) - Returns the absolute (non-negative) value of a signed number.
:::

**ABS**  *Dest, {#}Src*  **{WC|WZ|WCZ}**\
**ABS**  *Dest*  **{WC|WZ|WCZ}**

**Operation:** `D = abs(S)`; `C = S[31]`

**Result:** Absolute Src (or Dest) value is stored in Dest.

- Dest is the register in which to write the absolute value of Dest or Src.
- Src is an optional register, 9-bit literal, or 32-bit augmented literal whose absolute value is written to Dest.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0110010 | CZI | DDDDDDDDD | SSSSSSSSS | S[31] | result == 0 | D | 2 |
| EEEE | 0110010 | CZ0 | DDDDDDDDD | DDDDDDDDD | D[31] | result == 0 | D | 2 |


**Related:** [NEG](#neg)

**Explanation:**

ABS determines the absolute value of Src or Dest and writes the result into Dest. The first syntax form computes the absolute value of Src, while the second syntax form (without Src) computes the absolute value of Dest itself.

If the WC or WCZ effect is specified, the C flag is set (1) if the original Src or Dest value was negative (the sign bit was 1), or is cleared (0) if it was positive. This preserves information about the original sign of the value.

If the WZ or WCZ effect is specified, the Z flag is set (1) if the result is zero, or is cleared (0) if it is non-zero.

Literal Src values are zero-extended, so ABS is best used with register Src (or augmented Src) values for meaningful signed operations.



::: instrheader
## ADD {#add}
Add Unsigned

[Arithmetic Operations](#arithmetic-operations) - Adds two unsigned 32-bit values.
:::

**ADD**  *Dest, {#}Src*  **{WC|WZ|WCZ}**

**Result:** Sum of unsigned Src and unsigned Dest is stored in Dest.

- Dest is a register containing the value to add Src to, and is where the result is written.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose value is added into Dest.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0001000 | CZI | DDDDDDDDD | SSSSSSSSS | carry of (D + S) | result == 0 | D | 2 |


**Related:** [ADDX](#addx), [ADDS](#adds), [ADDSX](#addsx), [SUB](#sub)

**Explanation:**

ADD sums the two unsigned values of Dest and Src together and stores the result into the Dest register.

If the WC or WCZ effect is specified, the C flag is set (1) if the summation results in a 32-bit overflow (unsigned carry), or is cleared (0) if no overflow. This indicates that the result exceeded the maximum unsigned 32-bit value of $FFFF_FFFF.

If the WZ or WCZ effect is specified, the Z flag is set (1) if the result of Dest + Src equals zero, or is cleared (0) if it is non-zero.

To add unsigned multi-long values (64-bit or larger), use ADD for the least significant long, then ADDX for each subsequent long. ADDX carries the overflow from the previous addition into the current one. For example, to add two 64-bit values:

```pasm2
        add     value_lo, addend_lo  wc    ' Add low longs, capture carry
        addx    value_hi, addend_hi        ' Add high longs with carry-in
```

ADD and ADDX are also used for adding signed multi-long values, with ADDSX as the final instruction so C reflects the signed result.



::: instrheader
## ADDCT1 / ADDCT2 / ADDCT3 {#addct1}
Add and Set Counter Event Trigger

[Events and Timing](#events-and-timing) - Sets counter event trigger to Dest + Src for time-based events.
:::

\hypertarget{addct2}{}\hypertarget{addct3}{}

**ADDCT1**  *Dest, {#}Src*\
**ADDCT2**  *Dest, {#}Src*\
**ADDCT3**  *Dest, {#}Src*

**Operation:** `D = D + S`; arms the CTn event to fire once CT has passed the new D

**Result:** The Src value is added into Dest and the result is also stored in the hidden CTn event trigger register.

- Dest is a register containing the value to add Src to, and is where the result is written.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose value is added into Dest.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1010011 | 00I | DDDDDDDDD | SSSSSSSSS | --- | --- | D | 2 |
| EEEE | 1010011 | 01I | DDDDDDDDD | SSSSSSSSS | --- | --- | D | 2 |
| EEEE | 1010011 | 10I | DDDDDDDDD | SSSSSSSSS | --- | --- | D | 2 |


**Related:** [POLLCT1/2/3](#pollct1), [WAITCT1/2/3](#waitct1), [JCT1/2/3](#jct1), [JNCT1/2/3](#jnct1)

**Explanation:**

ADDCT1, ADDCT2, and ADDCT3 set their respective hidden counter event trigger registers to the value of Dest + Src. The result is also written to Dest. These instructions are used to schedule time-based events. The event flag is set once the System Counter (CT) has passed the trigger value — specifically, whenever the MSB of (CT - CTn) is 0, so the comparison stays correct across counter wraparound, and not only on the single cycle where CT equals it. A target already in the recent past therefore fires at once rather than waiting for the counter to come round, and a target more than 2^31 clocks ahead reads as already passed and also fires at once.

While CT is less than 2^31^ clocks past the target, the flag is set again at once after POLLCTn, WAITCTn, JCTn or JNCTn clears it. ADDCTn clears the flag by setting a new target, so a periodic interval takes one ADDCTn per period, and one before the first test.

The P2 provides three independent counter event triggers (CT1, CT2, CT3), allowing a cog to manage multiple simultaneous time-based operations. Use the corresponding POLLCTn, WAITCTn, JCTn, and JNCTn instructions to process each counter's time-based events. This enables precise timing control for periodic operations, delays, and synchronized activities.



::: instrheader
## ADDPIX {#addpix}
Add Pixels

[Color Space and Pixel Operations](#color-space-and-pixel-operations) - Adds color channel bytes with saturation.
:::

**ADDPIX**  *Dest, {#}Src*

**Operation:** for each byte n: `D.BYTE[n] = min(D.BYTE[n] + S.BYTE[n], $FF)`

**Result:** Src color value bytes are added into Dest color value bytes with full saturation.

- Dest is a register containing the RGB color value to add Src to, and is where the result is written.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose RGB color value bytes are added into Dest.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1010010 | 00I | DDDDDDDDD | SSSSSSSSS | --- | --- | D | 7 |


**Related:** [MULPIX](#mulpix), [BLNPIX](#blnpix), [MIXPIX](#mixpix)

**Explanation:**

ADDPIX sums the individual byte fields of Src into those of Dest and stores the result in the Dest register. Each of the four bytes of the 32-bit register is treated as a separate field — for 8:8:8:8 pixel data these are the red, green, blue, and alpha/fourth bytes — and each is saturated independently to prevent wraparound.

Saturation means that if the sum of a color channel exceeds 255, the result is clamped to 255 rather than wrapping around to a low value. This prevents color distortion when combining bright colors and produces visually correct results for color blending operations.

The instruction processes all four byte fields (the three RGB color channels plus the alpha/fourth byte) in parallel, completing in 7 clock cycles.



::: instrheader
## ADDS {#adds}
Add Signed

[Arithmetic Operations](#arithmetic-operations) - Adds two signed 32-bit values.
:::

**ADDS**  *Dest, {#}Src*  **{WC|WZ|WCZ}**

**Operation:** `D = D + S`; `C = true sign of (D + S)`

**Result:** Sum of signed Src and signed Dest is stored in Dest.

- Dest is a register containing the value to add Src to, and is where the result is written.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose value is added into Dest.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0001010 | CZI | DDDDDDDDD | SSSSSSSSS | true sign of (D + S) | result == 0 | D | 2 |


**Related:** [ADD](#add), [ADDX](#addx), [ADDSX](#addsx), [SUBS](#subs)

**Explanation:**

ADDS sums the two signed values of Dest and Src together and stores the result into the Dest register.

If Src is a 9-bit literal, its value is interpreted as positive (0-511; it is not sign-extended). Use ##Value (or insert a prior AUGS instruction) for a 32-bit signed value, negative or positive.

If the WC or WCZ effect is specified, the C flag is set (1) if the signed sum is negative — the true sign of (Dest + Src) at full precision — or is cleared (0) if it is non-negative. C carries the true sign of the result; it is not a signed-overflow indicator, and it is not Result[31]. The two agree except when the signed sum overflows 32 bits, which is exactly the case where Result[31] misreports the sign.

If the WZ or WCZ effect is specified, the Z flag is set (1) if the result of Dest + Src is zero, or is cleared (0) if it is non-zero.

To add signed multi-long values, use ADD (not ADDS) followed possibly by ADDX, and finally ADDSX as the last operation so C reflects the signed result.



::: instrheader
## ADDSX {#addsx}
Add Signed Extended

[Arithmetic Operations](#arithmetic-operations) - Extended signed addition for multi-long values.
:::

**ADDSX**  *Dest, {#}Src*  **{WC|WZ|WCZ}**

**Operation:** `D = D + S + C`; `C = true sign of (D + S + C)`; `Z = Z AND (result==0)`

**Result:** Sum of signed Src plus C and signed Dest is stored in Dest.

- Dest is a register containing the value to add Src plus C to, and is where the result is written.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose value plus C is added into Dest. A 9-bit literal is 0 to 511 and is not sign-extended; `##Value` supplies a negative value.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0001011 | CZI | DDDDDDDDD | SSSSSSSSS | true sign of (D + S + C) | Z AND (result == 0) | D | 2 |


**Related:** [ADD](#add), [ADDX](#addx), [ADDS](#adds), [SUBSX](#subsx)

**Explanation:**

ADDSX sums the signed values of Dest and Src plus C together and stores the result into the Dest register. The ADDSX instruction is used to perform signed multi-long (extended) addition, such as 64-bit addition.

If the WC or WCZ effect is specified, the C flag is set (1) if the signed sum is negative — the true sign of (Dest + Src + C) at full precision — or is cleared (0) if it is non-negative. **C is not Result[31].** The two differ exactly when the signed sum overflows 32 bits, which is the condition [TJV](#tjv) exists to detect; taking C as the result's top bit is wrong in precisely the case that matters. Use WC or WCZ on preceding ADD and ADDX instructions for proper final C flag state.

If the WZ or WCZ effect is specified, the Z flag is set (1) if Z was previously set and the result of Dest + Src + C is zero, or it is cleared (0) if non-zero. Use WZ or WCZ on preceding ADD and ADDX instructions for proper final Z flag state. This allows detection of a zero result across the entire multi-long value.

To add signed multi-long values, use ADD (not ADDS) followed possibly by ADDX, and finally ADDSX as the last operation. ADDSX gives the signed-result C flag for the most significant portion of the multi-long value.



::: instrheader
## ADDX {#addx}
Add Unsigned Extended

[Arithmetic Operations](#arithmetic-operations) - Extended unsigned addition for multi-long values.
:::

**ADDX**  *Dest, {#}Src*  **{WC|WZ|WCZ}**

**Operation:** `D = D + S + C`; `Z = Z AND (result==0)`

**Result:** Sum of unsigned Src plus C and unsigned Dest is stored in Dest.

- Dest is a register containing the value to add Src plus C to, and is where the result is written.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose value plus C is added into Dest.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0001001 | CZI | DDDDDDDDD | SSSSSSSSS | carry of (D + S + C) | Z AND (result == 0) | D | 2 |


**Related:** [ADD](#add), [ADDS](#adds), [ADDSX](#addsx), [SUBX](#subx)

**Explanation:**

ADDX sums the unsigned values of Dest and Src plus C together and stores the result into the Dest register. The ADDX instruction is used to perform unsigned multi-long (extended) addition, such as 64-bit addition.

If the WC or WCZ effect is specified, the C flag is set (1) if the summation resulted in an unsigned carry, or is cleared (0) if no carry. Use WC or WCZ on preceding ADD and ADDX instructions for proper final C flag state. If C is set after the last ADDX in a multi-long addition, it indicates unsigned overflow.

If the WZ or WCZ effect is specified, the Z flag is set (1) if Z was previously set and the result of Dest + Src + C is zero, or it is cleared (0) if non-zero. Use WZ or WCZ on preceding ADD and ADDX instructions for proper final Z flag state. This allows detection of a zero result across the entire multi-long value.

To add unsigned multi-long values, use ADD followed by one or more ADDX instructions. Each ADDX carries the overflow from the previous addition into the current one.



::: instrheader
## AKPIN {#akpin}
Acknowledge smart pin

[Pin I/O and Smart Pins](#pin-io-and-smart-pins) - Acknowledges smart pin(s) to allow future events.
:::

**AKPIN**  *{#}Src*

**Result:** One or more smart pins is acknowledged; lowering their corresponding IN signal(s).

- Src is a register, 9-bit literal, or 11-bit augmented literal whose value identifies the smart pin(s) to acknowledge.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1100000 | 01I | 000000001 | SSSSSSSSS | --- | --- | Ack Bus | 2 |


**Related:** [WRPIN](#wrpin), [WXPIN](#wxpin), [WYPIN](#wypin), [RDPIN](#rdpin)

**Explanation:**

AKPIN acknowledges the smart pin(s) designated by Src. This lowers the corresponding IN signal(s) so that future smart pin events may raise them again later.

Src[5:0] indicates the pin number (0-63). For a range of smart pins, Src[5:0] indicates the first pin number (0-63) and Src[10:6] indicates how many contiguous pins beyond the first should be affected (1-31).

A 9-bit literal Src is enough to express the starting pin (Src[5:0]) and a range of up to 8 contiguous pins (Src[8:6]). If needed, use the augmented literal feature (##Src) to augment Src to the required 11-bit literal value, which automatically inserts an AUGS instruction prior.

When Src is a register, the register's value bits [10:0] are used as-is to form the 11-bit smart pin range, unless a SETQ instruction immediately precedes the AKPIN instruction (an ALTx, or the AUGS that `##` adds, may stand between); in that case, SETQ's Dest[4:0] substitutes for value bits[10:6] for AKPIN's use.

The range calculation (from Src[5:0] up to Src[5:0]+Src[10:6]) wraps within the same 32-pin group (DIRA or DIRB); it will not cross the port boundary.

After AKPIN executes, the smart pin takes two clocks to lower its IN signal, so wait before polling the IN flag again (insert one NOP, which takes 2 clocks, or more, before testing it).

Cogs that execute WRPIN, WXPIN, WYPIN, RDPIN or AKPIN on the same smart pin must do so at different times. The pin ORs the write-data and acknowledge buses of all cogs, so simultaneous use corrupts the bus data.



::: instrheader
## ALLOWI {#allowi}
Allow Interrupts

[Interrupts](#interrupts) - Allows any stalled and future interrupt branches to occur.
:::

**ALLOWI**

**Result:** Any stalled and future interrupts are allowed.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | 000 | 000100000 | 000100100 | --- | --- | --- | 2 |


**Related:** [STALLI](#stalli)

**Explanation:**

ALLOWI allows any stalled and future interrupt branches to occur; this is the default mode on cog start. ALLOWI is the complement of the STALLI instruction; a critical block of code is protected from interruption by beginning with STALLI and ending with ALLOWI.

A branch held off by a previous STALLI still waits for the other interrupt branch conditions to be met.



::: instrheader
## ALTB {#altb}
Alter Bit

[Instruction Modification](#instruction-modification) - Alters next BITxxx instruction's target bit address.
:::

**ALTB**  *Dest, {#}Src*\
**ALTB**  *Dest*

**Operation:** next D field = (D[13:5] + S) & $1FF; then `D += signext(S[17:9])`

**Result:** The next instruction's pipelined Dest value is altered to be (Src + Dest[13:5]) & $1FF, or just Dest[13:5] for syntax 2.

- Dest is the register whose 14-bit value is the index, or the full bit address, for the BITxxx instruction to operate on.
- Src is an optional register, 9-bit literal, or 18-bit augmented literal whose value contains a base long address (Src[8:0]; added to index (Dest[13:5]) for BITxxx) and also an optional auto-indexer value (Src[17:9]; added to Dest at the end of execution).


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001100 | 11I | DDDDDDDDD | SSSSSSSSS | --- | --- | D† | 2 |
| EEEE | 1001100 | 111 | DDDDDDDDD | 000000000 | --- | --- | D† | 2 |

```{=latex}
† Dest is post-adjusted by the auto-indexer value; the sign-extended Src[17:9]. In syntax 2, the auto-indexer value is 0.
```


**Related:** [ALTD](#altd), [ALTS](#alts), [ALTR](#altr), [ALTI](#alti)

**Explanation:**

ALTB should be followed by a BITxxx instruction. It modifies the BITxxx instruction's Dest value, enabling code to iterate through multiple bits of data across a range of register RAM.

BITxxx's Dest value is changed to (Src + Dest[13:5]) & $1FF (for syntax 1), or to Dest[13:5] (for syntax 2). Dest[13:5] corresponds to the target long register's 9-bit address and Dest[4:0] is the bit ID within it; values of 0-31 identify individual bits, by position, in least-significant bit order.

Iteratively executing ALTB followed by a BITxxx instruction, and each time incrementing ALTB's 14-bit Dest value by one, effectively writes a stream of bit values to register RAM as if it were all made of bit-sized registers.

Warning: BITxxx instructions optionally operate on a range of bits, encoded in the Src value. They don't limit themselves to only reading Src[4:0] for the bit number. For this reason, care must be taken when using ALTB with BITxxx or the index value (often used for the Src of the altered instruction) will be misinterpreted as multiple bits to affect. One way to solve this is to use a SETQ #0 followed by the ALTB then BITxxx instructions to force BITxxx's Src[9:5] bits to 0; that is, no extra bits beyond the single bit described by Src[4:0].

In syntax 1, Src consists of two 9-bit fields: a base address (Src[8:0]) and a signed auto-indexer (Src[17:9]). The base is the register RAM address where the series of bits begins. ALTB adds the long index (Dest[13:5]) to the base (Src[8:0]) to locate the register holding the target bit. The bit ID (Dest[4:0]) identifies the bit's position within that long register. At the end of ALTB execution, the optional auto-indexer value (usually 0, 1, or -1) is added to the 14-bit index (Dest) for a future ALTB+BITxxx iteration.

The next instruction reads the index register already stepped. When that instruction takes its bit number from the index register, as `BITC 0,idx` after `ALTB idx` does, the auto-indexer is left at zero and a separate ADD after the pair steps the index.

In syntax 2, Dest serves as the full bit address. It is the same format as in syntax 1, but represents the target long's absolute address and its bit index instead of the long's relative index (to add to a base) and bit index.

The instruction following ALTB is shielded from interrupt. Field value modification occurs in the instruction pipeline only; code is not altered, values do not persist. SETQ/SETQ2 does not affect ALTx instructions; the Q value passes through to the next instruction.

ALTB and its target are skipped together, never one alone, and carry the same `IF_` condition. ALTB is not placed before an instruction with a `##` operand (see [ALTD](#altd)). [Appendix J](#appendix-j) gives the silicon bugs that restrict an ALTx between SETQ/SETQ2 and a block transfer, or between AUGS and its target.



::: instrheader
## ALTD {#altd}
Alter Destination

[Instruction Modification](#instruction-modification) - Alters next instruction's Dest field.
:::

**ALTD**  *Dest, {#}Src*\
**ALTD**  *Dest*

**Operation:** next D field = (D + S) & $1FF; then `D += signext(S[17:9])`

**Result:** The next instruction's pipelined Dest value is altered to be (Src + Dest) & $1FF, or just Dest[8:0] in syntax 2.

- Dest is the register whose 9-bit value is the offset, or the full value, for the next instruction to operate on.
- Src is an optional register, 9-bit literal, or 18-bit augmented literal whose value contains a base (Src[8:0]; added to offset (Dest) for the next instruction) and also an optional auto-indexer value (Src[17:9]; added to Dest at the end of execution).


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001100 | 01I | DDDDDDDDD | SSSSSSSSS | --- | --- | D† | 2 |
| EEEE | 1001100 | 011 | DDDDDDDDD | 000000000 | --- | --- | D† | 2 |

```{=latex}
† Dest is post-adjusted by the auto-indexer value; the sign-extended Src[17:9]. In syntax 2, the auto-indexer value is 0.
```


**Related:** [ALTS](#alts), [ALTR](#altr), [ALTB](#altb), [ALTI](#alti)

**Explanation:**

ALTD modifies the next instruction's Dest value to be (Src + Dest) & $1FF (for syntax 1), or to Dest[8:0] (for syntax 2).

In syntax 1, Src consists of two 9-bit fields: a base value (Src[8:0]) and a signed auto-indexer (Src[17:9]). The base represents a starting point. ALTD adds the offset (Dest[8:0]) to the base (Src[8:0]) to determine the next instruction's Dest value. At the end of ALTD execution, the optional auto-indexer value (usually 0, 1, or -1) is added to the offset (Dest) for a future ALTD+instruction iteration. The next instruction reads the index register already stepped; when it needs the unstepped value, the auto-indexer is left at zero and a separate ADD after it steps the index.

In syntax 2, Dest serves as the full value. It is used as-is for the next instruction's substitute Dest value.

The instruction following ALTD is shielded from interrupt. ALTD alters the next instruction regardless of its kind. Field value modification occurs in the instruction pipeline only; code is not altered, values do not persist. SETQ/SETQ2 does not affect ALTx instructions; the Q value passes through to the next instruction.

If the next instruction is skipped, the alteration is lost under SKIP; under SKIPF in cog execution it passes to the next instruction that executes. ALTD and its target are skipped together and carry the same `IF_` condition.

ALTD is not placed before an instruction with a `##` operand. It then acts on the AUGS or AUGD that `##` adds, which changes the long value, and the instruction uses its own D field. The long value is taken from a register instead. Alternatively, a hand-written AUGS precedes ALTD, ALTD takes its S operand from a register, and the instruction takes the value's low 9 bits as `#S`.

[Rev C]{.silicon-note topic="SETQ block transfer: nothing between SETQ and the transfer"} ALTD placed between SETQ/SETQ2 and RDLONG/WRLONG/WMLONG cancels the block-size PTRx delta calculation. The block transfer completes correctly, but PTRx advances only by the plain expression's own step (+4 for `ptra++`, +12 for `ptra++[3]`), not by the block length. Keep the SETQ or SETQ2 and the transfer adjacent.

[Rev C]{.silicon-note topic="AUGS and an intervening immediate ALTx"} When ALTD uses an immediate #S operand (the one-operand form included) and an AUGS is active (targeting a later instruction), ALTD's #S operand also receives the augmented value without canceling it. ALTD's base, S[8:0], is unchanged, but its auto-indexer takes S[17:9] from the augmented value, so ALTD's Dest register moves by that amount. Use a register for ALTD's S operand when AUGS is active.

::: instrheader
## ALTGB {#altgb}
Alter Get Byte

[Instruction Modification](#instruction-modification) - Alters next GETBYTE/ROLBYTE instruction's target byte.
:::

**ALTGB**  *Dest, {#}Src*\
**ALTGB**  *Dest*

**Operation:** next GETBYTE/ROLBYTE: S field = (D[10:2] + S) & $1FF, N field = D[1:0]; then `D += signext(S[17:9])`

**Result:** The next instruction's pipelined Src and Num fields are altered to be (Src + Dest[10:2]) & $1FF, or just Dest[10:2] for syntax 2, and Dest[1:0], respectively.

- Dest is the register whose 11-bit value is the index, or the full byte address, for the GETBYTE / ROLBYTE instruction to read.
- Src is an optional register, 9-bit literal, or 18-bit augmented literal whose value contains a base long address (Src[8:0]; added to index (Dest[10:2]) for GETBYTE / ROLBYTE) and also an optional auto-indexer value (Src[17:9]; added to Dest at end of execution).


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001011 | 01I | DDDDDDDDD | SSSSSSSSS | --- | --- | D† | 2 |
| EEEE | 1001011 | 011 | DDDDDDDDD | 000000000 | --- | --- | D† | 2 |

```{=latex}
† Dest is post-adjusted by the auto-indexer value; the sign-extended Src[17:9]. In syntax 2, the auto-indexer value is 0.
```


**Related:** [ALTGN](#altgn), [ALTGW](#altgw), [ALTSB](#altsb), [GETBYTE](#getbyte), [ROLBYTE](#rolbyte)

**Explanation:**

ALTGB should be followed by GETBYTE or ROLBYTE. It modifies the GETBYTE / ROLBYTE instruction's Src and Num values, enabling code to iterate through multiple bytes of data across a range of register RAM.

GETBYTE / ROLBYTE's Src value is changed to (Src + Dest[10:2]) & $1FF (for syntax 1), or to Dest[10:2] (for syntax 2), and its Num value is changed to Dest[1:0]. Dest[10:2] corresponds to the target long register's 9-bit address and Dest[1:0] is the byte ID within it; values of 0-3 identify individual bytes, by position, in least-significant byte order.

Iteratively executing ALTGB followed by GETBYTE or ROLBYTE, and each time incrementing ALTGB's 11-bit Dest value by one, effectively reads a stream of byte values from register RAM as if it were all made of byte-sized registers.

In syntax 1, Src consists of two 9-bit fields: a base address (Src[8:0]) and a signed auto-indexer (Src[17:9]). The base is the register RAM address where the series of bytes begins. ALTGB adds the long index (Dest[10:2]) to the base (Src[8:0]) to locate the register holding the target byte. The byte ID (Dest[1:0]) identifies the byte's position within that long register. At the end of ALTGB execution, the optional auto-indexer value (usually 0, 1, or -1) is added to the 11-bit index (Dest) for a future ALTGB+GETBYTE or ROLBYTE iteration. The next instruction reads the index register already stepped; when it needs the unstepped value, the auto-indexer is left at zero and a separate ADD after it steps the index.

In syntax 2, Dest serves as the full byte address. It is the same format as in syntax 1, but represents the target long's absolute address and its byte index instead of the long's relative index (to add to a base) and byte index.

The instruction following ALTGB is shielded from interrupt. Field value modification occurs in the instruction pipeline only; code is not altered, values do not persist. SETQ/SETQ2 does not affect ALTx instructions; the Q value passes through to the next instruction.

ALTGB and its target are skipped together, never one alone, and carry the same `IF_` condition. ALTGB is not placed before an instruction with a `##` operand (see [ALTD](#altd)). [Appendix J](#appendix-j) gives the silicon bugs that restrict an ALTx between SETQ/SETQ2 and a block transfer, or between AUGS and its target.



::: instrheader
## ALTGN {#altgn}
Alter Get Nibble

[Instruction Modification](#instruction-modification) - Alters next GETNIB/ROLNIB instruction's target nibble.
:::

**ALTGN**  *Dest, {#}Src*\
**ALTGN**  *Dest*

**Operation:** next GETNIB/ROLNIB: S field = (D[11:3] + S) & $1FF, N field = D[2:0]; then `D += signext(S[17:9])`

**Result:** The next instruction's pipelined Src and Num values are altered to be (Src + Dest[11:3]) & $1FF, or just Dest[11:3] for syntax 2, and Dest[2:0], respectively.

- Dest is the register whose 12-bit value is the index, or the full nibble address, for the next GETNIB / ROLNIB instruction to read.
- Src is an optional register, 9-bit literal, or 18-bit augmented literal whose value contains a base long address (Src[8:0]; added to index (Dest[11:3]) for GETNIB / ROLNIB) and also an optional auto-indexer value (Src[17:9]; added to Dest at end of execution).


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001010 | 11I | DDDDDDDDD | SSSSSSSSS | --- | --- | D† | 2 |
| EEEE | 1001010 | 111 | DDDDDDDDD | 000000000 | --- | --- | D† | 2 |

```{=latex}
† Dest is post-adjusted by the auto-indexer value; the sign-extended Src[17:9]. In syntax 2, the auto-indexer value is 0.
```


**Related:** [ALTGB](#altgb), [ALTGW](#altgw), [ALTSN](#altsn), [GETNIB](#getnib), [ROLNIB](#rolnib)

**Explanation:**

ALTGN should be followed by GETNIB or ROLNIB. It modifies the GETNIB / ROLNIB instruction's Src and Num values, enabling code to iterate through multiple nibbles of data across a range of register RAM.

GETNIB / ROLNIB's Src value is changed to (Src + Dest[11:3]) & $1FF (for syntax 1), or to Dest[11:3] (for syntax 2), and its Num value is changed to Dest[2:0]. Dest[11:3] corresponds to the target long register's 9-bit address and Dest[2:0] is the nibble ID within it; values of 0-7 identify individual nibbles, by position, in least-significant nibble order.

Iteratively executing ALTGN followed by GETNIB or ROLNIB, and each time incrementing ALTGN's 12-bit Dest value by one, effectively reads a stream of nibble values from register RAM as if it were all made of nibble-sized registers.

In syntax 1, Src consists of two 9-bit fields: a base address (Src[8:0]) and a signed auto-indexer (Src[17:9]). The base is the register RAM address where the series of nibbles begins. ALTGN adds the long index (Dest[11:3]) to the base (Src[8:0]) to locate the register holding the target nibble. The nibble ID (Dest[2:0]) identifies the nibble's position within that long register. At the end of ALTGN execution, the optional auto-indexer value (usually 0, 1, or -1) is added to the 12-bit index (Dest) for a future ALTGN+GETNIB or ROLNIB iteration. The next instruction reads the index register already stepped; when it needs the unstepped value, the auto-indexer is left at zero and a separate ADD after it steps the index.

In syntax 2, Dest serves as the full nibble address. It is the same format as in syntax 1, but represents the target long's absolute address and its nibble index instead of the long's relative index (to add to a base) and nibble index.

The instruction following ALTGN is shielded from interrupt. Field value modification occurs in the instruction pipeline only; code is not altered, values do not persist. SETQ/SETQ2 does not affect ALTx instructions; the Q value passes through to the next instruction.

ALTGN and its target are skipped together, never one alone, and carry the same `IF_` condition. ALTGN is not placed before an instruction with a `##` operand (see [ALTD](#altd)). [Appendix J](#appendix-j) gives the silicon bugs that restrict an ALTx between SETQ/SETQ2 and a block transfer, or between AUGS and its target.



::: instrheader
## ALTGW {#altgw}
Alter Get Word

[Instruction Modification](#instruction-modification) - Alters next GETWORD/ROLWORD instruction's target word.
:::

**ALTGW**  *Dest, {#}Src*\
**ALTGW**  *Dest*

**Operation:** next GETWORD/ROLWORD: S field = (D[9:1] + S) & $1FF, N field = D[0]; then `D += signext(S[17:9])`

**Result:** The next instruction's pipelined Src and Num fields are altered to be (Src + Dest[9:1]) & $1FF, or just Dest[9:1] for syntax 2, and Dest[0], respectively.

- Dest is the register whose 10-bit value is the index, or the full word address for the GETWORD / ROLWORD instruction to read.
- Src is an optional register, 9-bit literal, or 18-bit augmented literal whose value contains a base long address (Src[8:0]; added to index (Dest[9:1]) for GETWORD / ROLWORD) and also an optional auto-indexer value (Src[17:9]; added to Dest at end of execution).


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001011 | 11I | DDDDDDDDD | SSSSSSSSS | --- | --- | D† | 2 |
| EEEE | 1001011 | 111 | DDDDDDDDD | 000000000 | --- | --- | D† | 2 |

```{=latex}
† Dest is post-adjusted by the auto-indexer value; the sign-extended Src[17:9]. In syntax 2, the auto-indexer value is 0.
```


**Related:** [ALTGB](#altgb), [ALTGN](#altgn), [ALTSW](#altsw), [GETWORD](#getword), [ROLWORD](#rolword)

**Explanation:**

ALTGW should be followed by GETWORD or ROLWORD. It modifies the GETWORD / ROLWORD instruction's Src and Num values, enabling code to iterate through multiple words of data across a range of register RAM.

GETWORD / ROLWORD's Src value is changed to (Src + Dest[9:1]) & $1FF (for syntax 1), or to Dest[9:1] (for syntax 2), and its Num value is changed to Dest[0]. Dest[9:1] corresponds to the target long register's 9-bit address and Dest[0] is the word ID within it; values of 0-1 identify individual words, by position, in least-significant word order.

Iteratively executing ALTGW followed by GETWORD or ROLWORD, and each time incrementing ALTGW's 10-bit Dest value by one, effectively reads a stream of word values from register RAM as if it were all made of word-sized registers.

In syntax 1, Src consists of two 9-bit fields: a base address (Src[8:0]) and a signed auto-indexer (Src[17:9]). The base is the register RAM address where the series of words begins. ALTGW adds the long index (Dest[9:1]) to the base (Src[8:0]) to locate the register holding the target word. The word ID (Dest[0]) identifies the word's position within that long register. At the end of ALTGW execution, the optional auto-indexer value (usually 0, 1, or -1) is added to the 10-bit index (Dest) for a future ALTGW+GETWORD or ROLWORD iteration. The next instruction reads the index register already stepped; when it needs the unstepped value, the auto-indexer is left at zero and a separate ADD after it steps the index.

In syntax 2, Dest serves as the full word address. It is the same format as in syntax 1, but represents the target long's absolute address and its word index instead of the long's relative index (to add to a base) and word index.

The instruction following ALTGW is shielded from interrupt. Field value modification occurs in the instruction pipeline only; code is not altered, values do not persist. SETQ/SETQ2 does not affect ALTx instructions; the Q value passes through to the next instruction.

ALTGW and its target are skipped together, never one alone, and carry the same `IF_` condition. ALTGW is not placed before an instruction with a `##` operand (see [ALTD](#altd)). [Appendix J](#appendix-j) gives the silicon bugs that restrict an ALTx between SETQ/SETQ2 and a block transfer, or between AUGS and its target.



::: instrheader
## ALTI {#alti}
Alter Instruction

[Instruction Modification](#instruction-modification) - Alters multiple fields of the next instruction.
:::

**ALTI**  *Dest, {#}Src*\
**ALTI**  *Dest*

**Result:** The next instruction's pipelined field values are substituted from the Dest template, and Dest is modified per Src configuration.

- Dest is the register whose value contains one or more of the next instruction's field substitutes or an entire 32-bit opcode for full substitution.
- Src is an optional register, 9-bit literal, or 18-bit augmented literal whose value describes the substitutions and Dest modifications to perform.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001101 | 00I | DDDDDDDDD | SSSSSSSSS | --- | --- | D | 2 |
| EEEE | 1001101 | 001 | DDDDDDDDD | 101100100 | --- | --- | --- | 2 |


**Related:** [SETD](#setd), [SETS](#sets), [SETR](#setr), [ALTD](#altd), [ALTS](#alts), [ALTR](#altr)

**Explanation:**

ALTI substitutes fields from Dest for one or more of the next instruction's pipelined Dest, Src, Result, Instr, FX, and/or Cond values, and ALTI's Dest is then modified per Src configuration (syntax 1), or the entire Dest opcode (instruction) is executed in place of the next instruction (syntax 2).

The Dest register contains the ALTI template; a 32-bit value with format similar to an opcode with Condition (31:28), Result (27:19), Indirect I (18), Dest D (17:9), and Source S (8:0) fields.

In syntax 1, Src consists of six 3-bit fields (%rrr_ddd_sss_RRR_DDD_SSS) that describe field substitution and Dest modification. The mask size fields (%rrr, %ddd, %sss) control increment/decrement masking from unlimited 9-bit (000) to 2-bit (111). The control fields (%RRR, %DDD, %SSS) control field substitution and adjustment.

| %rrr, %ddd, %sss | Bits that increment or decrement |
|:----:|:------------------------------|
| 000 | All 9 bits |
| 001 | 8 LSBs (256-register loop) |
| 010 | 7 LSBs (128-register loop) |
| 011 | 6 LSBs (64-register loop) |
| 100 | 5 LSBs (32-register loop) |
| 101 | 4 LSBs (16-register loop) |
| 110 | 3 LSBs (8-register loop) |
| 111 | 2 LSBs (4-register loop) |

| %RRR | Effect (R field is Dest[27:19]) |
|:----:|:----------------------------------------------|
| 000 | R unchanged; no result substitution |
| 001 | R unchanged; next result write is cancelled |
| 010 | R decrements per %rrr; no result substitution |
| 011 | R increments per %rrr; no result substitution |
| 100 | R sets the next result register; R unchanged |
| 101 | Dest[31:18] replaces the next instruction's [31:18] |
| 110 | R sets the next result register; R decrements |
| 111 | R sets the next result register; R increments |

| %DDD, %SSS | Effect (D is Dest[17:9], S is Dest[8:0]) |
|:----:|:----------------------------------------------|
| 0xx | No substitution into the next instruction |
| 1xx | Field replaces the next instruction's D or S field |
| x0x | Field unchanged |
| x10 | Field decrements per %ddd or %sss |
| x11 | Field increments per %ddd or %sss |

Dest[18] is the template's I (indirect) bit. Under %RRR = %101 it replaces the next instruction's I bit along with the rest of Dest[31:18]. Under any other %RRR value, Dest[18] is set equal to the next instruction's own I bit. To execute Dest in place of the next instruction, %RRR = %101 is used with %DDD = %1xx and %SSS = %1xx.

For example, the following substitutes both the D and S fields of the next instruction from the template and then increments both template fields:

```pasm2
        alti    ptrs, #%111_111      ' next D and S come from ptrs
        add     0-0, 0-0             ' ptrs[17:9] and [8:0] then step
```

In syntax 2, Dest serves as the full opcode value. It is executed as-is in place of the next instruction and Dest remains unaltered afterward. It is the same as `ALTI Dest,#%101_100_100`.

The instruction following ALTI is shielded from interrupt. Field value modification occurs in the instruction pipeline only; code is not altered, values do not persist. SETQ/SETQ2 does not affect ALTx instructions; the Q value passes through to the next instruction. The next instruction reads ALTI's Dest register already stepped; when it needs the unstepped value, a separate instruction after it steps the field instead.

If the next instruction is skipped, the alteration is lost under SKIP; under SKIPF in cog execution it passes to the next instruction that executes. ALTI and its target are skipped together and carry the same `IF_` condition. ALTI is not placed before an instruction with a `##` operand (see [ALTD](#altd)). [Appendix J](#appendix-j) gives the silicon bugs that restrict an ALTx between SETQ/SETQ2 and a block transfer, or between AUGS and its target.



::: instrheader
## ALTR {#altr}
Alter Result

[Instruction Modification](#instruction-modification) - Alters next instruction's result write address.
:::

**ALTR**  *Dest, {#}Src*\
**ALTR**  *Dest*

**Operation:** next result-reg field = (D + S) & $1FF; then `D += signext(S[17:9])`

**Result:** The next instruction's pipelined Result address (Dest address by default) is altered to be (Src + Dest) & $1FF, or just Dest[8:0] in syntax 2.

- Dest is the register whose 9-bit value is the offset, or the full value, for the next instruction to operate on.
- Src is an optional register, 9-bit literal, or 18-bit augmented literal whose value contains a base (Src[8:0]; added to offset (Dest) for the next instruction) and also an optional auto-indexer value (Src[17:9]; added to Dest at the end of execution).


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001100 | 00I | DDDDDDDDD | SSSSSSSSS | --- | --- | D† | 2 |
| EEEE | 1001100 | 001 | DDDDDDDDD | 000000000 | --- | --- | D† | 2 |

```{=latex}
† Dest is post-adjusted by the auto-indexer value; the sign-extended Src[17:9]. In syntax 2, the auto-indexer value is 0.
```


**Related:** [ALTD](#altd), [ALTS](#alts), [ALTB](#altb), [ALTI](#alti)

**Explanation:**

ALTR modifies the next instruction's Result address to be (Src + Dest) & $1FF (for syntax 1), or to Dest[8:0] (for syntax 2).

The Result address is the Dest address by default. It identifies where the result value from the instruction's execution is written at the end of execution. During execution, the pipeline holds an instruction's Dest address and the Result address as two separate entities, normally set to the same location. ALTR causes the next instruction's Result to redirect to a different address, changing an instruction from a destructive (operand overwriting) operation to a non-destructive (operand preserving) operation.

In syntax 1, Src consists of two 9-bit fields: a base value (Src[8:0]) and a signed auto-indexer (Src[17:9]). The base represents a starting point. ALTR adds the offset (Dest[8:0]) to the base (Src[8:0]) to determine the next instruction's Result address. At the end of ALTR execution, the optional auto-indexer value (usually 0, 1, or -1) is added to the offset (Dest) for a future ALTR+instruction iteration. The next instruction reads the index register already stepped; when it needs the unstepped value, the auto-indexer is left at zero and a separate ADD after it steps the index.

In syntax 2, Dest serves as the full value. It is used as-is for the next instruction's substitute Result address.

The instruction following ALTR is shielded from interrupt. ALTR alters the next instruction regardless of its kind. Field value modification occurs in the instruction pipeline only; code is not altered, values do not persist. SETQ/SETQ2 does not affect ALTx instructions; the Q value passes through to the next instruction.

If the next instruction is skipped, the alteration is lost under SKIP; under SKIPF in cog execution it passes to the next instruction that executes. ALTR and its target are skipped together and carry the same `IF_` condition.

ALTR is not placed before an instruction with a `##` operand. The AUGS or AUGD that `##` adds uses up the ALTR, and the instruction writes its own D register. The long value is taken from a register instead. Alternatively, a hand-written AUGS precedes ALTR, ALTR takes its S operand from a register, and the instruction takes the value's low 9 bits as `#S`. [Appendix J](#appendix-j) gives the silicon bugs that restrict an ALTx between SETQ/SETQ2 and a block transfer, or between AUGS and its target.



::: instrheader
## ALTS {#alts}
Alter Source

[Instruction Modification](#instruction-modification) - Alters next instruction's Src field.
:::

**ALTS**  *Dest, {#}Src*\
**ALTS**  *Dest*

**Operation:** next S field = (D + S) & $1FF; then `D += signext(S[17:9])`

**Result:** The next instruction's pipelined Src value is altered to be (Src + Dest) & $1FF, or just Dest[8:0] in syntax 2.

- Dest is the register whose 9-bit value is the offset, or the full value, for the next instruction to operate on.
- Src is an optional register, 9-bit literal, or 18-bit augmented literal whose value contains a base (Src[8:0]; added to offset (Dest) for the next instruction) and also an optional auto-indexer value (Src[17:9]; added to Dest at the end of execution).


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001100 | 10I | DDDDDDDDD | SSSSSSSSS | --- | --- | D† | 2 |
| EEEE | 1001100 | 101 | DDDDDDDDD | 000000000 | --- | --- | D† | 2 |

```{=latex}
† Dest is post-adjusted by the auto-indexer value; the sign-extended Src[17:9]. In syntax 2, the auto-indexer value is 0.
```


**Related:** [ALTD](#altd), [ALTR](#altr), [ALTB](#altb), [ALTI](#alti)

**Explanation:**

ALTS modifies the next instruction's Src value to be (Src + Dest) & $1FF (for syntax 1), or to Dest[8:0] (for syntax 2).

In syntax 1, Src consists of two 9-bit fields: a base value (Src[8:0]) and a signed auto-indexer (Src[17:9]). The base represents a starting point. ALTS adds the offset (Dest[8:0]) to the base (Src[8:0]) to determine the next instruction's Src value. At the end of ALTS execution, the optional auto-indexer value (usually 0, 1, or -1) is added to the offset (Dest) for a future ALTS+instruction iteration. The next instruction reads the index register already stepped; when it needs the unstepped value, the auto-indexer is left at zero and a separate ADD after it steps the index.

In syntax 2, Dest serves as the full value. It is used as-is for the next instruction's substitute Src value.

The instruction following ALTS is shielded from interrupt. ALTS alters the next instruction regardless of its kind. Field value modification occurs in the instruction pipeline only; code is not altered, values do not persist. SETQ/SETQ2 does not affect ALTx instructions; the Q value passes through to the next instruction.

If the next instruction is skipped, the alteration is lost under SKIP; under SKIPF in cog execution it passes to the next instruction that executes. ALTS and its target are skipped together and carry the same `IF_` condition.

ALTS is not placed before an instruction with a `##` operand. It then acts on the AUGS or AUGD that `##` adds, which changes the long value, and the instruction uses its own S field. The long value is taken from a register instead. For a long Dest value, a hand-written AUGD can instead precede ALTS, with the instruction taking the value's low 9 bits as `#D`. [Appendix J](#appendix-j) gives the silicon bugs that restrict an ALTx between SETQ/SETQ2 and a block transfer, or between AUGS and its target.



::: instrheader
## ALTSB {#altsb}
Alter Set Byte

[Instruction Modification](#instruction-modification) - Alters next SETBYTE instruction's target byte.
:::

**ALTSB**  *Dest, {#}Src*\
**ALTSB**  *Dest*

**Operation:** next SETBYTE: D field = (D[10:2] + S) & $1FF, N field = D[1:0]; then `D += signext(S[17:9])`

**Result:** The next instruction's pipelined Dest and Num values are altered to be (Src + Dest[10:2]) & $1FF (syntax 1), or just Dest[10:2] (syntax 2), and Num is set to Dest[1:0]. Dest is post-adjusted by auto-indexer.

- Dest is the register whose 11-bit value is the index (Dest[10:2] = long address, Dest[1:0] = byte ID) or the full byte address for SETBYTE to operate on.
- Src is an optional register, 9-bit literal, or 18-bit augmented literal containing base long address (Src[8:0]) and optional auto-indexer value (Src[17:9]).


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001011 | 00I | DDDDDDDDD | SSSSSSSSS | --- | --- | D† | 2 |
| EEEE | 1001011 | 001 | DDDDDDDDD | 000000000 | --- | --- | D† | 2 |

```{=latex}
† Dest is post-adjusted by the auto-indexer value; the sign-extended Src[17:9]. In syntax 2, the auto-indexer value is 0.
```


**Related:** [ALTGB](#altgb), [ALTSN](#altsn), [ALTSW](#altsw), [SETBYTE](#setbyte)

**Explanation:**

ALTSB should be followed by SETBYTE. It modifies the SETBYTE instruction's Dest and Num values, enabling code to iterate through multiple bytes across register RAM.

SETBYTE's Dest is changed to (Src + Dest[10:2]) & $1FF (syntax 1), or to Dest[10:2] (syntax 2), and its Num value is changed to Dest[1:0]. Dest[10:2] is the target long register's 9-bit address; Dest[1:0] is the byte ID (0-3) within it.

Iteratively executing ALTSB followed by SETBYTE while incrementing the 11-bit Dest value writes a stream of bytes to register RAM as if it were byte-sized registers.

In syntax 1, Src contains a base address (Src[8:0]) and signed auto-indexer (Src[17:9]). The next instruction reads the index register already stepped; when it needs the unstepped value, the auto-indexer is left at zero and a separate ADD after it steps the index. In syntax 2, Dest serves as the full byte address.

The instruction following ALTSB is shielded from interrupt. ALTSB alters the next instruction regardless of its kind (intended for SETBYTE). Field value modification occurs in the instruction pipeline only; code is not altered, values do not persist. SETQ/SETQ2 does not affect ALTx instructions; the Q value passes through to the next instruction.

ALTSB and its target are skipped together, never one alone, and carry the same `IF_` condition. ALTSB is not placed before an instruction with a `##` operand (see [ALTD](#altd)). [Appendix J](#appendix-j) gives the silicon bugs that restrict an ALTx between SETQ/SETQ2 and a block transfer, or between AUGS and its target.



::: instrheader
## ALTSN {#altsn}
Alter Set Nibble

[Instruction Modification](#instruction-modification) - Alters next SETNIB instruction's target nibble.
:::

**ALTSN**  *Dest, {#}Src*\
**ALTSN**  *Dest*

**Operation:** next SETNIB: D field = (D[11:3] + S) & $1FF, N field = D[2:0]; then `D += signext(S[17:9])`

**Result:** The next instruction's pipelined Dest and Num values are altered to be (Src + Dest[11:3]) & $1FF, or just Dest[11:3] for syntax 2, and Dest[2:0], respectively.

- Dest is the register whose 12-bit value is the index, or the full nibble address, for the SETNIB instruction to operate on.
- Src is an optional register, 9-bit literal, or 18-bit augmented literal whose value contains a base long address (Src[8:0]; added to index (Dest[11:3]) for SETNIB) and also an optional auto-indexer value (Src[17:9]; added to Dest at the end of execution).


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001010 | 10I | DDDDDDDDD | SSSSSSSSS | --- | --- | D† | 2 |
| EEEE | 1001010 | 101 | DDDDDDDDD | 000000000 | --- | --- | D† | 2 |

```{=latex}
† Dest is post-adjusted by the auto-indexer value; the sign-extended Src[17:9]. In syntax 2, the auto-indexer value is 0.
```


**Related:** [ALTGN](#altgn), [ALTSB](#altsb), [ALTSW](#altsw), [SETNIB](#setnib)

**Explanation:**

ALTSN should be followed by SETNIB. It modifies the SETNIB instruction's Dest and Num values, enabling code to iterate through multiple nibbles of data across a range of register RAM.

SETNIB's Dest value is changed to (Src + Dest[11:3]) & $1FF (for syntax 1), or to Dest[11:3] (for syntax 2), and its Num value is changed to Dest[2:0]. Dest[11:3] corresponds to the target long register's 9-bit address and Dest[2:0] is the nibble ID within it; values of 0-7 identify individual nibbles, by position, in least-significant nibble order.

Iteratively executing ALTSN followed by SETNIB, and each time incrementing ALTSN's 12-bit Dest value by one, effectively writes a stream of nibble values to register RAM as if it were all made of nibble-sized registers.

In syntax 1, Src consists of two 9-bit fields: a base address (Src[8:0]) and a signed auto-indexer (Src[17:9]). The base is the register RAM address where the series of nibbles begins. ALTSN adds the long index (Dest[11:3]) to the base (Src[8:0]) to locate the register holding the target nibble. The nibble ID (Dest[2:0]) identifies the nibble's position within that long register. At the end of ALTSN execution, the optional auto-indexer value (usually 0, 1, or -1) is added to the 12-bit index (Dest) for a future ALTSN+SETNIB iteration. The next instruction reads the index register already stepped; when it needs the unstepped value, the auto-indexer is left at zero and a separate ADD after it steps the index.

In syntax 2, Dest serves as the full nibble address. It is the same format as in syntax 1, but represents the target long's absolute address and its nibble index instead of the long's relative index (to add to a base) and nibble index.

The instruction following ALTSN is shielded from interrupt. ALTSN alters the next instruction regardless of its kind (intended for SETNIB). Field value modification occurs in the instruction pipeline only; code is not altered, values do not persist. SETQ/SETQ2 does not affect ALTx instructions; the Q value passes through to the next instruction.

ALTSN and its target are skipped together, never one alone, and carry the same `IF_` condition. ALTSN is not placed before an instruction with a `##` operand (see [ALTD](#altd)). [Appendix J](#appendix-j) gives the silicon bugs that restrict an ALTx between SETQ/SETQ2 and a block transfer, or between AUGS and its target.



::: instrheader
## ALTSW {#altsw}
Alter Set Word

[Instruction Modification](#instruction-modification) - Alters next SETWORD instruction's target word.
:::

**ALTSW**  *Dest, {#}Src*\
**ALTSW**  *Dest*

**Operation:** next SETWORD: D field = (D[9:1] + S) & $1FF, N field = D[0]; then `D += signext(S[17:9])`

**Result:** The next instruction's pipelined Dest and Num fields are altered to be (Src + Dest[9:1]) & $1FF, or just Dest[9:1] for syntax 2, and Dest[0], respectively.

- Dest is the register whose 10-bit value is the index, or the full word address, for the SETWORD instruction to operate on.
- Src is an optional register, 9-bit literal, or 18-bit augmented literal whose value contains a base long address (Src[8:0]; added to index (Dest[9:1]) for SETWORD) and also an optional auto-indexer value (Src[17:9]; added to Dest at end of execution).


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001011 | 10I | DDDDDDDDD | SSSSSSSSS | --- | --- | D† | 2 |
| EEEE | 1001011 | 101 | DDDDDDDDD | 000000000 | --- | --- | D† | 2 |

```{=latex}
† Dest is post-adjusted by the auto-indexer value; the sign-extended Src[17:9]. In syntax 2, the auto-indexer value is 0.
```


**Related:** [ALTGW](#altgw), [ALTSB](#altsb), [ALTSN](#altsn), [SETWORD](#setword)

**Explanation:**

ALTSW should be followed by SETWORD. It modifies the SETWORD instruction's Dest and Num values, enabling code to iterate through multiple words of data across a range of register RAM.

SETWORD's Dest value is changed to (Src + Dest[9:1]) & $1FF (for syntax 1), or to Dest[9:1] (for syntax 2), and its Num value is changed to Dest[0]. Dest[9:1] corresponds to the target long register's 9-bit address and Dest[0] is the word ID within it; values of 0-1 identify individual words, by position, in least-significant word order.

Iteratively executing ALTSW followed by SETWORD, and each time incrementing ALTSW's 10-bit Dest value by one, effectively writes a stream of word values to register RAM as if it were all made of word-sized registers.

In syntax 1, Src consists of two 9-bit fields: a base address (Src[8:0]) and a signed auto-indexer (Src[17:9]). The base is the register RAM address where the series of words begins. ALTSW adds the long index (Dest[9:1]) to the base (Src[8:0]) to locate the register holding the target word. The word ID (Dest[0]) identifies the word's position within that long register. At the end of ALTSW execution, the optional auto-indexer value (usually 0, 1, or -1) is added to the 10-bit index (Dest) for a future ALTSW+SETWORD iteration. The next instruction reads the index register already stepped; when it needs the unstepped value, the auto-indexer is left at zero and a separate ADD after it steps the index.

In syntax 2, Dest serves as the full word address. It is the same format as in syntax 1, but represents the target long's absolute address and its word index instead of the long's relative index (to add to a base) and word index.

The instruction following ALTSW is shielded from interrupt. ALTSW alters the next instruction regardless of its kind (intended for SETWORD). Field value modification occurs in the instruction pipeline only; code is not altered, values do not persist. SETQ/SETQ2 does not affect ALTx instructions; the Q value passes through to the next instruction.

ALTSW and its target are skipped together, never one alone, and carry the same `IF_` condition. ALTSW is not placed before an instruction with a `##` operand (see [ALTD](#altd)). [Appendix J](#appendix-j) gives the silicon bugs that restrict an ALTx between SETQ/SETQ2 and a block transfer, or between AUGS and its target.



::: instrheader
## AND {#and}
Bitwise And

[Arithmetic Operations](#arithmetic-operations) - Performs bitwise AND between two values.
:::

**AND**  *Dest, {#}Src*  **{WC|WZ|WCZ}**

**Operation:** `D = D & S`; `C = parity of result`

**Result:** Bitwise AND of Dest and Src is stored in Dest.

- Dest is the register containing the value to bitwise AND with Src and is the destination in which to write the result.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose value will be bitwise ANDed with Dest.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0101000 | CZI | DDDDDDDDD | SSSSSSSSS | parity of result | result == 0 | D | 2 |


**Related:** [ANDN](#andn), [OR](#or), [XOR](#xor), [TEST](#test)

**Explanation:**

AND performs a bitwise AND of the value in Src into that of Dest, storing the result in Dest. Each bit in the result is 1 only if the corresponding bits in both Dest and Src are 1.

| Dest | Src | Result |
|:----:|:---:|:------:|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

If the WC or WCZ effect is specified, the C flag is set (1) if the result contains an odd number of high (1) bits, or is cleared (0) if it contains an even number of high bits. This parity calculation is useful for error detection.

If the WZ or WCZ effect is specified, the Z flag is set (1) if the result equals zero, or is cleared (0) if it is non-zero.



::: instrheader
## ANDN {#andn}
And Not

[Arithmetic Operations](#arithmetic-operations) - Clears bits in Dest where Src bits are set.
:::

**ANDN**  *Dest, {#}Src*  **{WC|WZ|WCZ}**

**Operation:** `D = D & !S`; `C = parity of result`

**Result:** Bitwise AND of Dest with inverse of Src is stored in Dest.

- Dest is the register containing the value to bitwise AND with the inverse of Src and is the destination in which to write the result.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose inverse value will be bitwise ANDed with Dest.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0101001 | CZI | DDDDDDDDD | SSSSSSSSS | parity of result | result == 0 | D | 2 |


**Related:** [AND](#and), [OR](#or), [XOR](#xor), [TEST](#test)

**Explanation:**

ANDN performs a bitwise AND of Dest with the inverse of Src (!Src), storing the result in Dest. This effectively clears bits in Dest wherever the corresponding bits in Src are set.

| Dest | Src | Result |
|:----:|:---:|:------:|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

ANDN is particularly useful for clearing specific bits while leaving others unchanged. For example, to clear bits 7:4 of a register while preserving all other bits, use ANDN with a mask that has 1s in positions 7:4.

If the WC or WCZ effect is specified, the C flag is set (1) if the result contains an odd number of high (1) bits, or is cleared (0) if it contains an even number of high bits.

If the WZ or WCZ effect is specified, the Z flag is set (1) if the result equals zero, or is cleared (0) if it is non-zero.



::: instrheader
## ASMCLK {#asmclk}
Set Clock Mode

[Cog Control and Locks](#cog-control-and-locks) - Configures system clock from CON symbols.
:::

**ASMCLK**

**Result:** Configures the P2 system clock according to clock setup CON symbols.

- No operands. Clock configuration is read from CON symbols (`_clkfreq`, `_xtlfreq`, `_xinfreq`, `_rcslow`, `_rcfast`).
- Can be used with conditional prefix (IF_C, IF_NC, etc.).

::: {.note}
**Note:** ASMCLK is a pseudo-instruction (macro) that expands to one or six real PASM instructions depending on the clock mode. It is not a hardware instruction with a fixed encoding.
:::

**Expansion:**

| Clock Mode | Expands To | Instructions |
|:-----------|:-----------|:------------:|
| External crystal or clock input, with or without PLL | HUBSET, WAITX, HUBSET | 6 |
| RCSLOW (internal slow RC) | HUBSET #1 | 1 |
| RCFAST (internal fast RC) | HUBSET #0 | 1 |

For external clock modes, the expansion is three instructions, each carrying a `##` literal that inserts an AUGS, which makes six in all:

```pasm2
                hubset  ##clkmode_ & !%11       ' Start ext clock, RCFAST
                waitx   ##20_000_000/100        ' 10ms at 20 MHz RCFAST
                hubset  ##clkmode_              ' Switch to target mode
```

RCFAST runs at 20 to 30 MHz, so this wait lasts 10 ms at 20 MHz and 6.7 ms at 30 MHz. A hand-written switch to the PLL waits with `WAITX ##30_000_000/100`, which gives a crystal and PLL at least 10 ms to stabilize.

**Related:** [HUBSET](#hubset), [WAITX](#waitx)

**Explanation:**

ASMCLK is a pseudo-instruction for PASM-only programs that sets the system clock mode based on clock configuration symbols defined in a CON block. When assembled, ASMCLK expands to the appropriate HUBSET and WAITX instructions needed to configure the clock.

The clock configuration is determined by these CON symbols:

- `_clkfreq` — Target clock frequency in Hz
- `_xtlfreq` — External crystal frequency (for crystal modes)
- `_xinfreq` — External clock input frequency (for external oscillator modes)
- `_rcslow` — Use internal slow RC oscillator (~20 kHz)
- `_rcfast` — Use internal fast RC oscillator (20 to 30 MHz, default)

**Modern Usage (v35v and later):**

As of compiler version v35v (September 2022), ASMCLK is typically unnecessary. The compiler automatically prepends a 16-long clock-setter program to PASM-only programs that use non-RCFAST clock modes. This clock-setter configures the clock, relocates the program down by 16 longs, then executes it via `COGINIT #0,#0`.

To disable the automatic clock-setter and use ASMCLK manually, define:

```pasm2
CON
  _AUTOCLK = 0                  ' Disable automatic clock-setter
```

The program then starts in RCFAST mode.

**Pitfall:** ASMCLK must not execute while the chip runs from a PLL setting other than the compiled clock mode. Its first HUBSET would change the PLL settings while the chip runs on the PLL, which can hang it. From RCFAST, RCSLOW or the compiled mode it is safe.

**Example:**

```pasm2
CON
  _AUTOCLK = 0                      ' No automatic clock-setter
  _clkfreq = 200_000_000            ' 200 MHz target
  _xtlfreq = 20_000_000             ' 20 MHz crystal

DAT
                org     0
                asmclk              ' Set clock to 200 MHz
                ' ... program continues
```



::: instrheader
## AUGD {#augd}
Augment Destination

[Miscellaneous](#miscellaneous) - Extends next literal Dest to 32 bits.
:::

**AUGD**  *#Dest*

**Operation:** the next `#D` becomes the full 32-bit literal `{#n[22:0], #D[8:0]}`

**Result:** The 23-bit value formed from Dest is queued to prefix the next literal Dest occurrence (#Dest) to form a 32-bit literal for that instruction; interrupts are also temporarily disabled.

- Dest is a 32-bit literal whose upper 23 bits are prepended to the next literal Dest occurrence.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 11111DD | DDD | DDDDDDDDD | DDDDDDDDD | --- | --- | Hidden D queue | 2 |


**Related:** [AUGS](#augs)

**Explanation:**

AUGD is an assistant instruction to aid with literal values that exceed 9 bits. Most PASM2 instructions have 9 bits available for literal Dest values; enough for many uses, but not all. AUGD augments the next occurrence of a literal Dest value to be a full 32-bits.

When the instruction with the soon-to-be-augmented literal is later executed, the cog uses the lower 9 bits encoded in the instruction's Dest field and prepends AUGD's 23 bits to it.

All instructions following AUGD are shielded from interrupt until after the instruction with the newly-augmented literal Dest value is executed. Dest value augmentation occurs in the instruction pipeline only; code is not altered, value does not persist. SETQ/SETQ2 does not affect AUGD; the Q value passes through to the next instruction.

Though AUGD may be manually entered wherever needed, the Parallax P2 compiler supports a convenient way to use this feature. In the target instruction's Dest field, use "##" followed by the desired 32-bit literal (instead of "#" followed by a 9-bit literal); the compiler will automatically invoke AUGD immediately before. When counting clock cycles, make sure to account for 2 extra clock cycles for instructions containing ## augmented literals.

An instruction cancelled by a false condition or by SKIP leaves a pending AUGD in place for the next immediate Dest.

An ALTx is not placed before an instruction with a `##` operand: it acts on the AUGD that `##` adds, and the instruction uses its own fields. The long value goes in a register instead (see [ALTD](#altd)).

[Rev C]{.silicon-note topic="SETQ block transfer: nothing between SETQ and the transfer"} AUGD placed between SETQ/SETQ2 and RDLONG/WRLONG/WMLONG cancels the block-size PTRx delta calculation. The block transfer completes correctly, but PTRx advances only by the plain expression's own step (+4 for `ptra++`, +12 for `ptra++[3]`), not by the block length. Keep the SETQ or SETQ2 and the transfer adjacent.

A pending AUGD survives an intervening ALTx with an immediate #S operand: the target instruction still receives the full augmented value, and the ALTx's Dest register does not move. This was tested with ALTS.

::: instrheader
## AUGS {#augs}
Augment Source

[Miscellaneous](#miscellaneous) - Extends next literal Src to 32 bits.
:::

**AUGS**  *#Src*

**Operation:** the next `#S` becomes the full 32-bit literal `{#n[22:0], #S[8:0]}`

**Result:** The 23-bit value formed from Src is queued to prefix the next literal Src occurrence (#Src) to form a 32-bit literal for that instruction; interrupts are also temporarily disabled.

- Src is a 32-bit literal whose upper 23 bits are prepended to the next literal Src occurrence.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 11110SS | SSS | SSSSSSSSS | SSSSSSSSS | --- | --- | Hidden S queue | 2 |


**Related:** [AUGD](#augd)

**Explanation:**

AUGS is an assistant instruction to aid with literal values that exceed 9 bits. Most PASM2 instructions have 9 bits available for literal Src values; enough for many uses, but not all. AUGS augments the next occurrence of a literal Src value to be a full 32-bits.

When the instruction with the soon-to-be-augmented literal is later executed, the cog uses the lower 9 bits encoded in the instruction's Src field and prepends AUGS's 23 bits to it.

All instructions following AUGS are shielded from interrupt until after the instruction with the newly-augmented literal Src value is executed. Src value augmentation occurs in the instruction pipeline only; code is not altered, value does not persist. SETQ/SETQ2 does not affect AUGS; the Q value passes through to the next instruction.

Though AUGS may be manually entered wherever needed, the Parallax P2 compiler supports a convenient way to use this feature. In the target instruction's Src field, use "##" followed by the desired 32-bit literal (instead of "#" followed by a 9-bit literal); the compiler will automatically invoke AUGS immediately before. When counting clock cycles, make sure to account for 2 extra clock cycles for instructions containing ## augmented literals.

Under SKIP and SKIPF, the AUGS that a `##` operand adds takes its own skip-pattern bit. When the augmented instruction is skipped but its AUGS is not, the AUGS stays pending and augments the next instruction with an immediate Src. An instruction cancelled by a false condition likewise leaves the AUGS pending.

An ALTx is not placed before an instruction with a `##` operand: it acts on the AUGS that `##` adds, and the instruction uses its own fields. The long value goes in a register instead (see [ALTD](#altd)).

[Rev C]{.silicon-note topic="AUGS and an intervening immediate ALTx"} Intervening ALTx instructions with an immediate #S operand (the one-operand form included) between AUGS and its intended target instruction will also receive the augmented value—without canceling it. Both the ALTx and the target instruction use the AUGS value. The ALTx's base, S[8:0], is unchanged, and the target still receives the augmented literal; the damage lands in the ALTx's auto-indexer, which takes S[17:9] from the AUGS value, so the ALTx's Dest register moves by the sign-extended value of those bits. To avoid this, use a register for the ALTx instruction's S operand instead of an immediate.

[Rev C]{.silicon-note topic="SETQ block transfer: nothing between SETQ and the transfer"} AUGS placed between SETQ/SETQ2 and RDLONG/WRLONG/WMLONG cancels the block-size PTRx delta calculation. The block transfer completes correctly, but PTRx advances only by the plain expression's own step (+4 for `ptra++`, +12 for `ptra++[3]`), not by the block length. Keep the SETQ or SETQ2 and the transfer adjacent.

