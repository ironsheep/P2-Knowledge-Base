# Instructions: N

This section contains all PASM2 instructions beginning with the letter N.



::: instrheader
## NEG {#neg}
Negate

[Arithmetic Operations](#arithmetic-operations) - Negates a value, flipping its sign.
:::

**NEG**  *Dest, {#}Src*  **{WC|WZ|WCZ}**\
**NEG**  *Dest*  **{WC|WZ|WCZ}**

**Operation:** `D = -S`; `C = result[31]`

**Result:** The Src or Dest value is negated and stored into Dest.

- Dest is a register to receive the -Src value (syntax 1), or contains the value to negate (syntax 2).
- Src is an optional register, 9-bit literal, or 32-bit augmented literal whose negated value is stored into Dest.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0110011 | CZI | DDDDDDDDD | SSSSSSSSS | MSB of result | result == 0 | D | 2 |
| EEEE | 0110011 | CZ0 | DDDDDDDDD | DDDDDDDDD | MSB of result | result == 0 | D | 2 |


**Related:** [ABS](#abs), [NEGC](#negc), [NEGNC](#negnc), [NEGZ](#negz), [NEGNZ](#negnz)

**Explanation:**

NEG negates the value in Src (syntax 1) or Dest (syntax 2) and stores the result in the Dest register. The negation flips the value's sign; for example, 78 becomes -78, or -306 becomes 306.

When using syntax 1, NEG negates the Src operand and stores the result into Dest. When using syntax 2 (where Src is omitted), NEG negates the value already in Dest and stores the result back into Dest.

If the WC or WCZ effect is specified, the C flag is set (1) if the result is negative, or is cleared (0) if positive.

If the WZ or WCZ effect is specified, the Z flag is set (1) if the result equals zero, or is cleared (0) if it is non-zero.



::: instrheader
## NEGC / NEGNC / NEGZ / NEGNZ {#negc}
Conditional Negate

[Arithmetic Operations](#arithmetic-operations) - Conditionally negates a value based on flag state.
:::

\hypertarget{negnc}{}\hypertarget{negz}{}\hypertarget{negnz}{}

**NEGC**  *Dest, {#}Src*  **{WC|WZ|WCZ}**\
**NEGC**  *Dest*  **{WC|WZ|WCZ}**

**NEGNC**  *Dest, {#}Src*  **{WC|WZ|WCZ}**\
**NEGNC**  *Dest*  **{WC|WZ|WCZ}**

**NEGZ**  *Dest, {#}Src*  **{WC|WZ|WCZ}**\
**NEGZ**  *Dest*  **{WC|WZ|WCZ}**

**NEGNZ**  *Dest, {#}Src*  **{WC|WZ|WCZ}**\
**NEGNZ**  *Dest*  **{WC|WZ|WCZ}**

**Operation:** if cond then `D = -S`, else `D = S`; `C = result[31]` — cond: C (NEGC) / !C (NEGNC) / Z (NEGZ) / !Z (NEGNZ)

**Result:** The Src or Dest value, conditionally negated based on flag state, is stored into Dest. Optionally sets C to sign and Z if result is zero.

- Dest is a register to receive the result.
- Src is an optional register, 9-bit literal, or 32-bit augmented literal.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0110100 | CZI | DDDDDDDDD | SSSSSSSSS | MSB of result | result == 0 | D | 2 |
| EEEE | 0110100 | CZ0 | DDDDDDDDD | DDDDDDDDD | MSB of result | result == 0 | D | 2 |
| EEEE | 0110101 | CZI | DDDDDDDDD | SSSSSSSSS | MSB of result | result == 0 | D | 2 |
| EEEE | 0110101 | CZ0 | DDDDDDDDD | DDDDDDDDD | MSB of result | result == 0 | D | 2 |
| EEEE | 0110110 | CZI | DDDDDDDDD | SSSSSSSSS | MSB of result | result == 0 | D | 2 |
| EEEE | 0110110 | CZ0 | DDDDDDDDD | DDDDDDDDD | MSB of result | result == 0 | D | 2 |
| EEEE | 0110111 | CZI | DDDDDDDDD | SSSSSSSSS | MSB of result | result == 0 | D | 2 |
| EEEE | 0110111 | CZ0 | DDDDDDDDD | DDDDDDDDD | MSB of result | result == 0 | D | 2 |


**Related:** [NEG](#neg)

**Explanation:**

These instructions conditionally negate the value in Src (two-operand form) or Dest (single-operand form) based on the specified flag condition:

| Instruction | Negates when |
|-------------|--------------|
| NEGC | C == 1 |
| NEGNC | C == 0 |
| NEGZ | Z == 1 |
| NEGNZ | Z == 0 |

If the condition is true, the value is negated (sign flipped) before being stored in Dest. If the condition is false, the value is stored unchanged.

NEGC and NEGZ negate when their flag is set (1). NEGNC and NEGNZ negate when their flag is clear (0), providing complementary behavior. For absolute value directly, see ABS; Chapter 3 shows a conditional NEG that restores the sign afterward.

If the WC or WCZ effect is specified, the C flag is set (1) if the result is negative, or cleared (0) if positive.

If the WZ or WCZ effect is specified, the Z flag is set (1) if the result is zero, or cleared (0) if non-zero.



::: instrheader
## NIXINT1 / NIXINT2 / NIXINT3 {#nixint1}
Cancel Interrupt

[Interrupts](#interrupts) - Cancels a triggered interrupt of the specified level that is waiting to branch.
:::

\hypertarget{nixint2}{}\hypertarget{nixint3}{}

**NIXINT1**\
**NIXINT2**\
**NIXINT3**

**Result:** The triggered interrupt (INT1, INT2, or INT3) waiting to branch is cancelled.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | 000 | 000100101 | 000100100 | --- | --- | --- | 2 |
| EEEE | 1101011 | 000 | 000100110 | 000100100 | --- | --- | --- | 2 |
| EEEE | 1101011 | 000 | 000100111 | 000100100 | --- | --- | --- | 2 |


**Related:** [SETINT1/2/3](#setint1), [TRGINT1/2/3](#trgint1), [RETI0/1/2/3](#reti0), [RESI0/1/2/3](#resi0)

**Explanation:**

NIXINT1, NIXINT2, and NIXINT3 cancel an interrupt of their respective level that has already been triggered and is waiting to branch. Each NIXINT instruction cancels only its corresponding level.

These instructions are useful only in main code after STALLI executes, or in an interrupt service routine that needs to stop a lower-level interrupt from executing after the current routine exits. In main code, NIXINTx belongs between STALLI and ALLOWI.

**Pitfall:** NIXINTx must not be the last instruction to run before the interrupt branch: not directly after TRGINTx or ALLOWI, and not as the last instruction of a REP block. In those places the branch still happens, and the interrupt service routine runs with its level marked idle. Another interrupt of that level can then interrupt the routine and overwrite IRETx, losing the way back to the interrupted code.

A CT event stays asserted while CT is past its target, so NIXINTx alone does not stop a CT interrupt: the interrupt is raised again. The source is turned off first with `SETINTx #0`, followed by one other instruction (a NOP suffices), then NIXINTx.



::: instrheader
## NOP {#nop}
No Operation

[Miscellaneous](#miscellaneous) - Consumes two clock cycles without any operation.
:::

**NOP**

**Result:** Two clock cycles are consumed.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| 0000 | 0000000 | 000 | 000000000 | 000000000 | --- | --- | --- | 2 |


**Related:** [WAITX](#waitx), [WAITCT1/2/3](#waitct1)

**Explanation:**

NOP consumes two clock cycles without performing any operation. No registers are modified, no flags are affected, and no memory is accessed. NOP takes neither an `IF_x` condition nor the `_RET_` prefix; the assembler rejects both.

NOP is used for timing adjustments, creating precise delays, or as a placeholder.



::: instrheader
## NOT {#not}
Bitwise Not

[Arithmetic Operations](#arithmetic-operations) - Inverts all bits in a value.
:::

**NOT**  *Dest, {#}Src*  **{WC|WZ|WCZ}**\
**NOT**  *Dest*  **{WC|WZ|WCZ}**

**Operation:** `D = !S`; `C = !S[31]`

**Result:** The bitwise NOT of Src or Dest is stored in Dest.

- Dest is the register containing the value to bitwise NOT (syntax 2) or to be replaced by the bitwise NOT of Src (syntax 1).
- Src is an optional register, 9-bit literal, or 32-bit augmented literal whose value will be bitwise NOTed and stored into Dest.
- WC, WZ, or WCZ are optional effects to update flags.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 0110001 | CZI | DDDDDDDDD | SSSSSSSSS | !S[31] | result == 0 | D | 2 |
| EEEE | 0110001 | CZ0 | DDDDDDDDD | DDDDDDDDD | !D[31] | result == 0 | D | 2 |


**Related:** [AND](#and), [OR](#or), [XOR](#xor), [ANDN](#andn)

**Explanation:**

NOT performs a bitwise NOT operation, inverting all bits of the value in Src (syntax 1) or Dest (syntax 2), and stores the result into Dest. Each 0 bit becomes 1, and each 1 bit becomes 0.

| Input | Result |
|:-----:|:------:|
| 0 | 1 |
| 1 | 0 |

When using syntax 1, NOT inverts the Src operand and stores the result into Dest. When using syntax 2 (where Src is omitted), NOT inverts the value already in Dest and stores the result back into Dest.

If the WC or WCZ effect is specified, the C flag is set to the inverse of bit 31 of the source operand. For syntax 1, this is the inverse of S[31]; for syntax 2, this is the inverse of D[31].

If the WZ or WCZ effect is specified, the Z flag is set (1) if the result equals zero, or is cleared (0) if it is non-zero.



