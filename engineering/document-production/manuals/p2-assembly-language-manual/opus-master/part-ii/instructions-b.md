# Instructions: B

This section contains all PASM2 instructions beginning with the letter B.



::: instrheader
## BITC / BITNC / BITZ / BITNZ {#bitc}
Set Bit to Flag State

[Arithmetic Operations](#arithmetic-operations) - Sets bits to match flag state.
:::

\hypertarget{bitnc}{}\hypertarget{bitz}{}\hypertarget{bitnz}{}

**BITC**  *Dest, {#}Src*  **{WCZ}**\
**BITNC**  *Dest, {#}Src*  **{WCZ}**\
**BITZ**  *Dest, {#}Src*  **{WCZ}**\
**BITNZ**  *Dest, {#}Src*  **{WCZ}**

**Operation:** `D[S[9:5]+S[4:0] : S[4:0]] = src` where src = C (BITC) / !C (BITNC) / Z (BITZ) / !Z (BITNZ); `C,Z = original D[S[4:0]]`

**Result:** Dest bit(s) designated by Src are set to the corresponding flag state. Optionally updates C and Z to the original bit state.

- Dest is a register whose value will have bit(s) set to the flag state.
- Src identifies the bit(s) to modify: Src[4:0] = bit number, Src[9:5] = additional contiguous bits.
- WCZ is an optional effect to update C and Z flags to the original bit state.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0100010 | CZI | DDDDDDDDD | SSSSSSSSS | original D[S[4:0]] | original D[S[4:0]] | D | 2 |
| EEEE | 0100011 | CZI | DDDDDDDDD | SSSSSSSSS | original D[S[4:0]] | original D[S[4:0]] | D | 2 |
| EEEE | 0100100 | CZI | DDDDDDDDD | SSSSSSSSS | original D[S[4:0]] | original D[S[4:0]] | D | 2 |
| EEEE | 0100101 | CZI | DDDDDDDDD | SSSSSSSSS | original D[S[4:0]] | original D[S[4:0]] | D | 2 |


**Related:** [BITH](#bith), [BITL](#bitl), [BITNOT](#bitnot), [BITRND](#bitrnd)

**Explanation:**

These instructions set designated bit(s) in Dest to the specified flag value:

| Instruction | Sets bits to |
|-------------|--------------|
| BITC | C flag value |
| BITNC | !C (inverted C) |
| BITZ | Z flag value |
| BITNZ | !Z (inverted Z) |

BITC and BITZ copy the direct flag state; BITNC and BITNZ copy the inverted flag state.

Src[4:0] indicates the bit number (0-31). For a range, Src[9:5] specifies additional contiguous bits (1-31). A SETQ instruction immediately preceding these (an ALTx, or the AUGS that `##` adds, may stand between) substitutes its Dest[4:0] for Src[9:5].

If WCZ is specified, both C and Z flags are set to the original base bit value—set (1) if the original base bit was set, or cleared (0) if it was clear.



::: instrheader
## BITH {#bith}
Bit High

[Arithmetic Operations](#arithmetic-operations) - Sets specified bits to high (1).
:::

**BITH**  *Dest, {#}Src*  **{WCZ}**

**Operation:** `D[S[9:5]+S[4:0] : S[4:0]] = 1`; `C,Z = original D[S[4:0]]`

**Result:** Dest bit(s) designated by Src are set to high (1).

- Dest is a register whose value will have one or more bits set high.
- Src is a register, 9-bit literal, or 10-bit augmented literal whose value identifies the bit(s) to modify.
- WCZ is an optional effect to update the C and Z flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0100001 | CZI | DDDDDDDDD | SSSSSSSSS | original D[S[4:0]] | original D[S[4:0]] | D | 2 |


**Related:** [BITL](#bitl), [BITNOT](#bitnot), [BITC](#bitc), [BITNC](#bitnc), [BITZ](#bitz), [BITNZ](#bitnz)

**Explanation:**

BITH sets the Dest bit(s) designated by Src to high (1). All other bits are left unchanged.

Src[4:0] indicates the bit number (0-31). For a range of bits, Src[4:0] indicates the base bit number and Src[9:5] indicates how many contiguous bits beyond the base should be affected (1-31). A 9-bit literal Src is enough to express the base bit (Src[4:0]) and a range of up to 16 contiguous bits (Src[8:5]). If needed, use the augmented literal feature (##Src) to augment Src to a 10-bit literal value.

When Src is a register, the register's value bits [9:0] are used as-is, unless a SETQ instruction immediately precedes BITH (an ALTx, or the AUGS that `##` adds, may stand between), substituting SETQ's Dest[4:0] in place of value bits[9:5].

If the WCZ effect is specified, both the C and Z flags are set (1) if the original Dest base bit (before modification) was set, or are cleared (0) if it was clear. This preserves information about the original bit state before it was set high.



::: instrheader
## BITL {#bitl}
Bit Low

[Arithmetic Operations](#arithmetic-operations) - Sets specified bits to low (0).
:::

**BITL**  *Dest, {#}Src*  **{WCZ}**

**Operation:** `D[S[9:5]+S[4:0] : S[4:0]] = 0`; `C,Z = original D[S[4:0]]`

**Result:** Dest bit(s) designated by Src are set to low (0).

- Dest is a register whose value will have one or more bits set low.
- Src is a register, 9-bit literal, or 10-bit augmented literal whose value identifies the bit(s) to modify.
- WCZ is an optional effect to update the C and Z flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0100000 | CZI | DDDDDDDDD | SSSSSSSSS | original D[S[4:0]] | original D[S[4:0]] | D | 2 |


**Related:** [BITH](#bith), [BITNOT](#bitnot), [BITC](#bitc), [BITNC](#bitnc), [BITZ](#bitz), [BITNZ](#bitnz)

**Explanation:**

BITL sets the Dest bit(s) designated by Src to low (0). All other bits are left unchanged.

Src[4:0] indicates the bit number (0-31). For a range of bits, Src[4:0] indicates the base bit number and Src[9:5] indicates how many contiguous bits beyond the base should be affected (1-31). A 9-bit literal Src is enough to express the base bit (Src[4:0]) and a range of up to 16 contiguous bits (Src[8:5]). If needed, use the augmented literal feature (##Src) to augment Src to a 10-bit literal value.

When Src is a register, the register's value bits [9:0] are used as-is, unless a SETQ instruction immediately precedes BITL (an ALTx, or the AUGS that `##` adds, may stand between), substituting SETQ's Dest[4:0] in place of value bits[9:5].

If the WCZ effect is specified, both the C flag and the Z flag are set (1) if the original Dest base bit (before modification) was set, or are cleared (0) if it was clear. This preserves information about the original bit state before it was cleared to low.



::: instrheader
## BITNOT {#bitnot}
Bit Not

[Arithmetic Operations](#arithmetic-operations) - Toggles specified bits to opposite state.
:::

**BITNOT**  *Dest, {#}Src*  **{WCZ}**

**Operation:** toggle `D[S[9:5]+S[4:0] : S[4:0]]`; `C,Z = original D[S[4:0]]`

**Result:** Dest bit(s) designated by Src are toggled to their opposite state(s).

- Dest is a register whose value will have one or more bits toggled.
- Src is a register, 9-bit literal, or 10-bit augmented literal whose value identifies the bit(s) to modify.
- WCZ is an optional effect to update the C and Z flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0100111 | CZI | DDDDDDDDD | SSSSSSSSS | original D[S[4:0]] | original D[S[4:0]] | D | 2 |


**Related:** [BITH](#bith), [BITL](#bitl), [BITC](#bitc), [BITNC](#bitnc), [BITZ](#bitz), [BITNZ](#bitnz), [BITRND](#bitrnd)

**Explanation:**

BITNOT alters the Dest bit(s) designated by Src to their inverse state. All other bits are left unchanged.

Src[4:0] indicates the bit number (0-31). For a range of bits, Src[4:0] indicates the base bit number and Src[9:5] indicates how many contiguous bits beyond the base should be affected (1-31). A 9-bit literal Src is enough to express the base bit (Src[4:0]) and a range of up to 16 contiguous bits (Src[8:5]). If needed, use the augmented literal feature (##Src) to augment Src to a 10-bit literal value.

When Src is a register, the register's value bits [9:0] are used as-is, unless a SETQ instruction immediately precedes BITNOT (an ALTx, or the AUGS that `##` adds, may stand between), substituting SETQ's Dest[4:0] in place of value bits[9:5].

If the WCZ effect is specified, the C and Z flags are set (1) if the original Dest base bit (before modification) was set, or are cleared (0) if it was clear. This preserves information about the original bit state.



::: instrheader
## BITRND {#bitrnd}
Bit Random

[Arithmetic Operations](#arithmetic-operations) - Sets specified bits to random states.
:::

**BITRND**  *Dest, {#}Src*  **{WCZ}**

**Operation:** `D[S[9:5]+S[4:0] : S[4:0]] = RND`; `C,Z = original D[S[4:0]]`

**Result:** Dest bit(s) designated by Src are each set randomly to low or high.

- Dest is a register whose value will have one or more bits set randomly low or high.
- Src is a register, 9-bit literal, or 10-bit augmented literal whose value identifies the bit(s) to modify.
- WCZ is an optional effect to update the C and Z flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0100110 | CZI | DDDDDDDDD | SSSSSSSSS | original D[S[4:0]] | original D[S[4:0]] | D | 2 |


**Related:** [BITZ](#bitz), [BITNZ](#bitnz), [BITC](#bitc), [BITNC](#bitnc), [BITH](#bith), [BITL](#bitl), [BITNOT](#bitnot)

**Explanation:**

BITRND alters the Dest bit(s) designated by Src to each be an independent random low or high value, based on bit(s) from the Xoroshiro128** PRNG. All other bits are left unchanged.

Src[4:0] indicates the bit number (0-31). For a range of bits, Src[4:0] indicates the base bit number and Src[9:5] indicates how many contiguous bits beyond the base should be affected (1-31). A 9-bit literal Src is enough to express the base bit (Src[4:0]) and a range of up to 16 contiguous bits (Src[8:5]). If needed, use the augmented literal feature (##Src) to augment Src to a 10-bit literal value.

When Src is a register, the register's value bits [9:0] are used as-is, unless a SETQ instruction immediately precedes BITRND (an ALTx, or the AUGS that `##` adds, may stand between), substituting SETQ's Dest[4:0] in place of value bits[9:5].

If the WCZ effect is specified, the C and Z flags are set (1) if the original Dest base bit (before modification) was set, or are cleared (0) if it was clear. This preserves information about the original state of the base bit before randomization.

Each bit in the range is set independently from the Xoroshiro128** PRNG, producing pseudo-random values suitable for randomization, dithering, and simulation applications. The PRNG is not cryptographically secure and should not be used to generate cryptographic key material or IVs.



::: instrheader
## BLNPIX {#blnpix}
Blend Pixels

[Color Space and Pixel Operations](#color-space-and-pixel-operations) - Alpha-blends color values using SETPIV factor.
:::

**BLNPIX**  *Dest, {#}Src*

**Result:** Src color value bytes are alpha-blended into Dest color value bytes using the SETPIV blend factor.

- Dest is a register containing the RGB color value to blend Src into, and is where the result is written.
- Src is a register, 9-bit literal, or 32-bit augmented literal whose RGB color value bytes are blended into Dest.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1010010 | 10I | DDDDDDDDD | SSSSSSSSS | --- | --- | D | 7 |


**Related:** [ADDPIX](#addpix), [MULPIX](#mulpix), [MIXPIX](#mixpix), [SETPIV](#setpiv)

**Explanation:**

BLNPIX alpha-blends the individual RGB (red, green, blue) color values of Src into that of Dest and stores the result in the Dest register. The blend factor must first be established with SETPIV, whose entry documents the factor format.

The blend factor V is the 8-bit value set by SETPIV from D[7:0]. For each of the four bytes of Dest and Src, the result is `((Dest_byte * !V + Src_byte * V + $FF) >> 8) max $FF`, where `!V` is the inverse of V. All four bytes are processed in parallel, and the instruction takes 7 clock cycles.



::: instrheader
## BMASK {#bmask}
Bit Mask

[Arithmetic Operations](#arithmetic-operations) - Generates an LSB-justified bit mask.
:::

**BMASK**  *Dest, {#}Src*\
**BMASK**  *Dest*

**Operation:** `D = (2 << S[4:0]) - 1`

**Result:** Bit mask of size Src+1, or Dest+1 (1 to 32 bits) is stored into Dest.

- Dest is a register in which to store the generated bit mask and optionally contains the 5-bit mask size (second syntax).
- Src is a register or 5-bit literal whose value is the size of the bit mask to generate.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1001110 | 01I | DDDDDDDDD | SSSSSSSSS | --- | --- | D | 2 |
| EEEE | 1001110 | 010 | DDDDDDDDD | DDDDDDDDD | --- | --- | D | 2 |


**Related:** [ENCOD](#encod), [DECOD](#decod), [ONES](#ones), [ZEROX](#zerox)

**Explanation:**

BMASK generates an LSB-justified bit mask (all ones) of Src+1 or Dest+1 length and stores it in Dest. The size value, whether specified by Src or Dest, is in the range 0-31 to generate 1 to 32 bits of bit mask.

In effect, Dest becomes `(%10 << size) - 1` via the BMASK instruction. A size value of 0 generates a 1-bit mask (%1), a size value of 5 generates a 6-bit mask (%111111), and a size value of 15 generates a 16-bit mask (%1111_1111_1111_1111).

A bit mask is often useful in bitwise operations (AND, OR, XOR) to filter out or affect special groups of bits. For example:

```pasm2
        bmask   mask, #7               ' Create 8-bit mask ($FF)
        and     data, mask             ' Keep only lower 8 bits
```

The first syntax form uses Src to specify the size, while the second syntax form (without Src) uses the value already in Dest to determine the mask size. Both forms write the resulting mask back to Dest.



::: instrheader
## BRK {#brk}
Breakpoint

[Interrupts](#interrupts) - Triggers a debug breakpoint in the current cog.
:::

**BRK**  *{#}Dest*

**Result:** If debug interrupts are enabled, a debug interrupt is triggered in the current cog and Dest's value becomes the debug code or the next debug condition.

- Dest is a register, 9-bit literal, or 32-bit augmented literal whose value becomes the debug code or condition depending on the state of execution (outside or inside of a Debug ISR).


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | 00L | DDDDDDDDD | 000110110 | --- | --- | --- | 2 |


**Related:** [GETBRK](#getbrk), [COGBRK](#cogbrk), [SKIP](#skip)

**Explanation:**

BRK triggers a breakpoint in the current cog and either defines a breakpoint code or the next breakpoint condition(s). The cog must have debug interrupts enabled, and if BRK is to be executed within the normal program (outside the Debug ISR), the "BRK instruction" interrupt must first be enabled from within a prior Debug ISR.

During normal program execution, the BRK instruction is used to generate a debug interrupt with an 8-bit code (from Dest[7:0]) which can be read within the Debug ISR using a GETBRK instruction. This allows the program to communicate debug information or trigger specific breakpoint handlers.

During a Debug ISR, the BRK instruction is used instead to establish the next debug interrupt condition(s) and to select INA/INB, instead of the IJMP0/IRET0 registers exposed during the ISR, so that the pins' input states may be read.

The format of Dest for Debug ISR use is `%aaaaaaaaaaaaaaaaeeee_LKJIHGFEDCBA`, where the 20 `a` and `e` bits together are the breakpoint address, or the four `e` bits alone are the event code. Bit L selects what INA and INB map to, and bits K to A enable debug interrupt conditions.

| Bit | When 1 |
|:---:|:----------------------------------------------------|
| L | INA/INB map to the pins; 0 maps IJMP0/IRET0 (ISR default) |
| K | Interrupt on breakpoint address match |
| J | Interrupt on event `eeee` |
| I | Interrupt on asynchronous breakpoint (COGBRK) |
| H | Interrupt on INT3 ISR entry |
| G | Interrupt on INT2 ISR entry |
| F | Interrupt on INT1 ISR entry |
| E | Interrupt on BRK instruction |
| D | Interrupt on INT3 ISR code (single step) |
| C | Interrupt on INT2 ISR code (single step) |
| B | Interrupt on INT1 ISR code (single step) |
| A | Interrupt on non-ISR code (single step) |

On Debug ISR entry, bits L to A are cleared to 0. A BRK must therefore execute before the ISR exits if another debug interrupt is wanted. If the ISR sets L to 1, it sets it back to 0 before exiting, so that RETI0 can see IJMP0 and IRET0.

**Condition caveat:** Regardless of its execution condition, BRK triggers the debug interrupt, if enabled. The condition gates only the writing of the 8-bit code, so a BRK whose condition is false still enters the Debug ISR, and GETBRK there shows the code of the previous BRK whose condition was true. To make a break conditional in main code, place an opposite-condition SKIP #1 before an unconditional BRK. In an interrupt service routine, where skipping does not work, JMP around an unconditional BRK. Either form cancels both the break and its code.

```pasm2
        cmp     value, limit    wc     ' C = 1 if value is below limit
 if_c   skip    #1                     ' opposite condition: skip the BRK
        brk     #1                     ' breaks only when C == 0
```

Spin2's DEBUG statements use BRK: a plain DEBUG compiles to BRK #0, and DEBUG() commands compile to BRK #1 through #255, each code selecting the statement's record in the DEBUG database. A conditional DEBUG compiles to the same opposite-condition SKIP form shown above.

BRK is essential for interactive debugging, allowing program execution to be interrupted and program state inspected at chosen points.



