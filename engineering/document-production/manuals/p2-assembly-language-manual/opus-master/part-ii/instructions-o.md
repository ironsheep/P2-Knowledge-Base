# Instructions: O

This section contains all PASM2 instructions beginning with the letter O.



::: instrheader
## ONES {#ones}
Ones

[Arithmetic Operations](#arithmetic-operations) - Counts the number of high bits (1s) in a value.
:::

**ONES**  *Dest, {#}Src*  **{WC|WZ|WCZ}**\
**ONES**  *Dest*  **{WC|WZ|WCZ}**

**Operation:** `D = number of '1' bits in S (0..32)`; `C = result[0]`

**Result:** The number of high bits (1s) in Src, or Dest, is stored in Dest.

- Dest is a register where the count of high bits is stored, and optionally contains the value to check (second syntax form).
- Src is a register, 9-bit literal, or 32-bit augmented literal whose value is checked for ones.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0111101 | CZI | DDDDDDDDD | SSSSSSSSS | Result is odd | result == 0 | D | 2 |
| EEEE | 0111101 | CZ0 | DDDDDDDDD | DDDDDDDDD | Result is odd | result == 0 | D | 2 |


**Related:** [TEST](#test), [TESTB](#testb), [TESTBN](#testbn), [BITNOT](#bitnot)

**Explanation:**

ONES tallies the number of high bits (1s) in the specified value and stores the count in Dest. This is a population count (popcount) operation commonly used for bit manipulation and analysis.

When Src is provided in the first syntax form, ONES counts the high bits in Src and stores the result (0 to 32) in Dest. When Src is omitted in the second syntax form, ONES counts the high bits in Dest itself and replaces Dest with the count.

If the WC or WCZ effect is specified, the C flag is set (1) if the count is odd, or is cleared (0) if the count is even. This provides a parity check on the number of high bits.

If the WZ or WCZ effect is specified, the Z flag is set (1) if the result equals zero (no high bits were found), or is cleared (0) if the result is non-zero (at least one high bit exists).

ONES is useful for analyzing bit patterns, counting enabled flags, and implementing parity checks in data transmission protocols.



::: instrheader
## OR {#or}
Bitwise Or

[Arithmetic Operations](#arithmetic-operations) - Performs bitwise OR between two values.
:::

**OR**  *Dest, {#}Src*  **{WC|WZ|WCZ}**

**Operation:** `D = D | S`; `C = parity of result`

**Result:** Dest OR Src is stored in Dest.

- Dest is a register containing the value to bitwise OR with Src, and is where the result is written.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose value is bitwise ORed into Dest.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0101010 | CZI | DDDDDDDDD | SSSSSSSSS | Parity of Result | result == 0 | D | 2 |


**Related:** [AND](#and), [XOR](#xor), [ANDN](#andn), [NOT](#not)

**Explanation:**

OR performs a bitwise OR operation between the values in Dest and Src, storing the result in Dest. Each bit position in the result is set (1) if the corresponding bit in either Dest or Src (or both) is set, and is cleared (0) only if both corresponding bits are cleared.

The bitwise OR operation follows this truth table for each bit position:

| Dest | Src | Result |
|:----:|:---:|:------:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

If the WC or WCZ effect is specified, the C flag is set (1) if the result contains an odd number of high bits, or is cleared (0) if it contains an even number of high bits. This provides a parity indication of the result.

If the WZ or WCZ effect is specified, the Z flag is set (1) if the result equals zero, or is cleared (0) if the result is non-zero. Note that the result can only be zero if both Dest and Src were zero.

OR is commonly used for setting specific bits in a value, combining bit masks, and implementing logical operations in algorithms.



::: instrheader
## OUTC / OUTNC / OUTZ / OUTNZ {#outc}
Output By Flag State

[Pin I/O and Smart Pins](#pin-io-and-smart-pins) - Sets pin output level based on flag state.
:::

\hypertarget{outnc}{}\hypertarget{outz}{}\hypertarget{outnz}{}

**OUTC**  *{#}Dest*  **{WCZ}**\
**OUTNC**  *{#}Dest*  **{WCZ}**\
**OUTZ**  *{#}Dest*  **{WCZ}**\
**OUTNZ**  *{#}Dest*  **{WCZ}**

**Operation:** `OUT[pin range] = src` (src = C/!C/Z/!Z); `C,Z = OUT bit`

**Result:** The I/O pin output level bit(s) described by Dest are set according to the flag state. Optionally sets C and Z to the original output state.

- Dest identifies the I/O pin(s): Dest[5:0] = base pin (0-63), Dest[10:6] = additional contiguous pins.
- WCZ is an optional effect to set C and Z to the original output state.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | CZL | DDDDDDDDD | 001001010 | OUT bit† | OUT bit† | OUTx | 2 |
| EEEE | 1101011 | CZL | DDDDDDDDD | 001001011 | OUT bit† | OUT bit† | OUTx | 2 |
| EEEE | 1101011 | CZL | DDDDDDDDD | 001001100 | OUT bit† | OUT bit† | OUTx | 2 |
| EEEE | 1101011 | CZL | DDDDDDDDD | 001001101 | OUT bit† | OUT bit† | OUTx | 2 |

† Original output state of the base pin (D[5:0]) before instruction executes.

**Related:** [OUTH](#outh), [OUTL](#outl), [OUTNOT](#outnot), [OUTRND](#outrnd)

**Explanation:**

These instructions set pin output level(s) based on flag state:

| Instruction | Sets high when |
|-------------|------------------|
| OUTC | C == 1 |
| OUTNC | C == 0 |
| OUTZ | Z == 1 |
| OUTNZ | Z == 0 |

OUTC and OUTZ set the output level bits high when their flag is set; OUTNC and OUTNZ set them high when their flag is clear. None of these instructions sets DIR: on a pin with no smart pin mode, the OUT bit reaches the pin only while this cog's DIR bit for that pin is high.

When Dest is a register, its bits [10:0] form the pin range specification. A SETQ immediately before the instruction overrides D[10:6] with SETQ's Dest[4:0], allowing dynamic control of the pin range; an ALTx, or the AUGD that `##Dest` adds, may stand between. The range wraps within the same 32-pin group (OUTA or OUTB); it does not cross the port boundary.

If WCZ is specified, both the C flag and the Z flag are set to the original output state of the base pin before modification.



::: instrheader
## OUTH {#outh}
Output High

[Pin I/O and Smart Pins](#pin-io-and-smart-pins) - Sets pin output level to high (1).
:::

**OUTH**  *{#}Dest*  **{WCZ}**

**Operation:** `OUT[pin range] = 1`; `C,Z = OUT bit`

**Result:** The I/O pin output level bit(s) described by Dest are set high (1).

- Dest is a register, 9-bit literal, or 11-bit augmented literal whose value identifies the I/O pin(s) to set high.
- WCZ is an optional effect to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | CZL | DDDDDDDDD | 001001001 | OUT bit† | OUT bit† | OUTx | 2 |

† Original output state of the base pin (D[5:0]) before instruction executes.

**Related:** [OUTL](#outl), [OUTNOT](#outnot), [OUTC](#outc), [OUTNC](#outnc), [DIRH](#dirh)

**Explanation:**

OUTH sets the output level bit(s) of the pin(s) specified by Dest to high (1). All other output level bits remain unchanged.

Dest[5:0] specifies the base pin number (0-63). For controlling a single pin, only these lower 6 bits matter. For controlling a range of contiguous pins, Dest[10:6] specifies how many additional pins beyond the base should be affected (0-31, where 0 means just the base pin, 1 means base plus one additional pin, etc.).

A 9-bit literal Dest can express the base pin (bits [5:0]) and up to 7 additional pins (bits [8:6]). To specify a wider range, use the augmented literal prefix (##Dest) to provide an 11-bit value, which allows controlling up to 32 contiguous pins.

A SETQ immediately before the instruction overrides D[10:6] with SETQ's Dest[4:0]; an ALTx, or the AUGD that `##Dest` adds, may stand between. The range wraps within the same 32-pin group (OUTA or OUTB); it does not cross the port boundary.

If the WCZ effect is specified, the C flag is set to the original state of the output level bit for the base pin, and Z is set to the same value, before the instruction executes.

OUTH is commonly used to turn on LEDs, assert control signals, or drive pins high for any digital output purpose. OUTH does not set DIR: on a pin with no smart pin mode, the OUT bit reaches the pin only while this cog's DIR bit for that pin is high.



::: instrheader
## OUTL {#outl}
Output Low

[Pin I/O and Smart Pins](#pin-io-and-smart-pins) - Sets pin output level to low (0).
:::

**OUTL**  *{#}Dest*  **{WCZ}**

**Operation:** `OUT[pin range] = 0`; `C,Z = OUT bit`

**Result:** The I/O pin output level bit(s) described by Dest are set low (0).

- Dest is a register, 9-bit literal, or 11-bit augmented literal whose value identifies the I/O pin(s) to set low.
- WCZ is an optional effect to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | CZL | DDDDDDDDD | 001001000 | OUT bit† | OUT bit† | OUTx | 2 |

† Original output state of the base pin (D[5:0]) before instruction executes.

**Related:** [OUTH](#outh), [OUTNOT](#outnot), [OUTC](#outc), [OUTNC](#outnc), [DIRL](#dirl)

**Explanation:**

OUTL sets the output level bit(s) of the pin(s) specified by Dest to low (0). All other output level bits remain unchanged.

Dest[5:0] specifies the base pin number (0-63). For controlling a single pin, only these lower 6 bits matter. For controlling a range of contiguous pins, Dest[10:6] specifies how many additional pins beyond the base should be affected (0-31, where 0 means just the base pin, 1 means base plus one additional pin, etc.).

A 9-bit literal Dest can express the base pin (bits [5:0]) and up to 7 additional pins (bits [8:6]). To specify a wider range, use the augmented literal prefix (##Dest) to provide an 11-bit value, which allows controlling up to 32 contiguous pins.

A SETQ immediately before the instruction overrides D[10:6] with SETQ's Dest[4:0]; an ALTx, or the AUGD that `##Dest` adds, may stand between. The range wraps within the same 32-pin group (OUTA or OUTB); it does not cross the port boundary.

If the WCZ effect is specified, the C flag is set to the original state of the output level bit for the base pin, and Z is set to the same value, before the instruction executes.

OUTL is commonly used to turn off LEDs, de-assert control signals, or drive pins low for any digital output purpose. OUTL does not set DIR: on a pin with no smart pin mode, the OUT bit reaches the pin only while this cog's DIR bit for that pin is high.



::: instrheader
## OUTNOT {#outnot}
Output Not (Toggle)

[Pin I/O and Smart Pins](#pin-io-and-smart-pins) - Toggles pin output level to opposite state.
:::

**OUTNOT**  *{#}Dest*  **{WCZ}**

**Operation:** toggle `OUT[pin range]`; `C,Z = OUT bit`

**Result:** The I/O pin output level bit(s) described by Dest are toggled to their opposite state(s).

- Dest is a register, 9-bit literal, or 11-bit augmented literal whose value identifies the I/O pin(s) to toggle.
- WCZ is an optional effect to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | CZL | DDDDDDDDD | 001001111 | OUT bit† | OUT bit† | OUTx | 2 |

† Original output state of the base pin (D[5:0]) before instruction executes.

**Related:** [OUTH](#outh), [OUTL](#outl), [OUTRND](#outrnd), [NOT](#not), [DRVNOT](#drvnot)

**Explanation:**

OUTNOT toggles the output level bit(s) of the pin(s) specified by Dest. Bits that were high (1) become low (0), and bits that were low become high. All other output level bits remain unchanged. OUTNOT does not set DIR: on a pin with no smart pin mode, the OUT bit reaches the pin only while this cog's DIR bit for that pin is high.

Dest[5:0] specifies the base pin number (0-63). For controlling a single pin, only these lower 6 bits matter. For controlling a range of contiguous pins, Dest[10:6] specifies how many additional pins beyond the base should be affected (0-31, where 0 means just the base pin, 1 means base plus one additional pin, etc.).

A 9-bit literal Dest can express the base pin (bits [5:0]) and up to 7 additional pins (bits [8:6]). To specify a wider range, use the augmented literal prefix (##Dest) to provide an 11-bit value, which allows controlling up to 32 contiguous pins.

A SETQ immediately before the instruction overrides D[10:6] with SETQ's Dest[4:0]; an ALTx, or the AUGD that `##Dest` adds, may stand between. The range wraps within the same 32-pin group (OUTA or OUTB); it does not cross the port boundary.

If the WCZ effect is specified, the C flag is set to the original state of the output level bit for the base pin, and Z is set to the same value, before the instruction executes.

OUTNOT is commonly used for blinking LEDs, generating clock signals, or toggling any output that needs to alternate states. It is particularly efficient for creating square waves or implementing state machines that alternate between two states.



::: instrheader
## OUTRND {#outrnd}
Output Random

[Pin I/O and Smart Pins](#pin-io-and-smart-pins) - Sets pin output level to random state from PRNG.
:::

**OUTRND**  *{#}Dest*  **{WCZ}**

**Operation:** `OUT[pin range] = RND`; `C,Z = OUT bit`

**Result:** The I/O pin output level bit(s) described by Dest are each set randomly to low or high.

- Dest is a register, 9-bit literal, or 11-bit augmented literal whose value identifies the I/O pin(s) to set to random output levels.
- WCZ is an optional effect to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | CZL | DDDDDDDDD | 001001110 | OUT bit† | OUT bit† | OUTx | 2 |

† Original output state of the base pin (D[5:0]) before instruction executes.

**Related:** [OUTC](#outc), [OUTNC](#outnc), [OUTZ](#outz), [OUTNZ](#outnz), [OUTH](#outh), [OUTL](#outl), [OUTNOT](#outnot)

**Explanation:**

OUTRND sets the output level of the pin(s) specified by Dest to random low and high states, using bits from the hardware Xoroshiro128** pseudo-random number generator (PRNG). Each affected output level bit is set to either low (0) or high (1) based on bits from the PRNG. All other output level bits remain unchanged. OUTRND does not set DIR: on a pin with no smart pin mode, the OUT bit reaches the pin only while this cog's DIR bit for that pin is high.

Dest[5:0] specifies the base pin number (0-63). For controlling a single pin, only this lower 6-bit value matters. For controlling a range of contiguous pins, Dest[10:6] specifies how many additional pins beyond the base should be affected (0-31, where 0 means just the base pin, 1 means base plus one additional pin, etc.).

A 9-bit literal Dest can express the base pin (bits [5:0]) and up to 7 additional pins (bits [8:6], allowing control of 1 to 8 contiguous pins). To specify a wider range, use the augmented literal prefix (##Dest) to provide an 11-bit value, which allows controlling up to 32 contiguous pins.

When Dest is a register, the register's bits [10:0] are used directly to form the 11-bit pin range specification. However, a SETQ immediately before OUTRND substitutes SETQ's Dest[4:0] for D[10:6], allowing dynamic control of the pin range; an ALTx, or the AUGD that `##Dest` adds, may stand between. The range wraps within the same 32-pin group (OUTA or OUTB); it does not cross the port boundary.

If the WCZ effect is specified, both the C and Z flags are set to the original state of the output level bit for the base pin, before the instruction executes.

OUTRND is useful for generating random visual patterns on LEDs, creating noise signals for testing or audio applications, or implementing randomized control sequences. The PRNG is seeded by the boot ROM at reset; HUBSET with D[31] set can seed it again.




