# Instructions: J

This section contains all PASM2 instructions beginning with the letter J.

**Conditional Jump Timing Convention:** Conditional jumps (including event-jumps and counter-jumps) show their `Clks` field as `cog/LUT target / hub target`, each side giving the not-taken count and then the taken count. The *taken* value is set by where the jump goes, not by where it executes:

| Branch target | Clocks when taken |
|:--------------|:----------------:|
| Cog or LUT RAM | 4 |
| Hub RAM | 13...20 |

So "2 or 4 / 2 or 13-20" reads as: for a cog or LUT target, 2 cycles when the jump is not taken or 4 when taken; for a hub target, 2 cycles when not taken or 13–20 when taken.

**Pitfall:** In cog or LUT code a backward `##Label` on these jumps misses its target and lands in hub RAM. A `#Label` reaches -256 to +255 instructions; for a farther target, the inverse jump steps over a `JMP`. This form replaces `JATN ##target`, and any `IF_` condition on the original jump goes on both lines:

```pasm2
        jnatn   #.past                  ' Inverse test
        jmp     #target                 ' Long-range backward jump
.past
```



::: instrheader
## JATN / JNATN {#jatn}
Jump If Attention Set / Clear

[Events and Timing](#events-and-timing) - Jumps based on ATN event flag state.
:::

\hypertarget{jnatn}{}

**JATN**  *{#}S*\
**JNATN**  *{#}S*

**Result:** JATN jumps if the ATN event flag is set; JNATN jumps if the ATN event flag is clear.

- S is a register, 9-bit literal, or `##` augmented literal that gives the jump target.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1011110 | 01I | 000001110 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000011110 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |

PC is written only when the condition is met (flag set for JATN, flag clear for JNATN).


**Related:** [COGATN](#cogatn), [POLLATN](#pollatn)

**Explanation:**

JATN checks the ATN (attention) event flag and conditionally jumps if the flag is set. JNATN performs the opposite test, jumping if the flag is clear. The ATN event flag is set when any cog, this one included, requests this cog's attention with the COGATN instruction.

`#Label` assembles a relative offset of -256 to +255 instructions, counted from the instruction after the jump. Without `#`, S is a register that holds the absolute address. If the condition is not met, execution continues with the next instruction.

The instruction executes in 2 clock cycles if the jump is not taken. A taken jump costs 4 clocks to a cog or LUT target and 13 to 20 to a hub target.

Whether or not the jump is taken, the event flag is cleared (unless the event sensor sets it again at the same time).

These instructions are useful for implementing inter-cog communication mechanisms where one cog needs to signal and get the attention of another cog for coordination or data exchange purposes.



::: instrheader
## JCT1 / JCT2 / JCT3 / JNCT1 / JNCT2 / JNCT3 {#jct1}
Jump If Counter Event Set / Clear

[Events and Timing](#events-and-timing) - Jumps based on counter event flag state.
:::

\hypertarget{jct2}{}\hypertarget{jct3}{}\hypertarget{jnct1}{}\hypertarget{jnct2}{}\hypertarget{jnct3}{}

**JCT1**  *{#}S*\
**JCT2**  *{#}S*\
**JCT3**  *{#}S*

**JNCT1**  *{#}S*\
**JNCT2**  *{#}S*\
**JNCT3**  *{#}S*

**Result:** JCTn jumps if the CTn event flag is set; JNCTn jumps if the CTn event flag is clear.

- S is a register, 9-bit literal, or `##` augmented literal that gives the jump target.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1011110 | 01I | 000000001 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000000010 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000000011 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000010001 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000010010 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000010011 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |

PC is written only when the condition is met (flag set for JCTn, flag clear for JNCTn).


**Related:** [ADDCT1/2/3](#addct1), [POLLCT1/2/3](#pollct1), [WAITCT1/2/3](#waitct1)

**Explanation:**

JCT1, JCT2, and JCT3 check their respective counter event flags and conditionally jump to the address specified by S if the flag is set. JNCT1, JNCT2, and JNCT3 perform the opposite test, jumping if the flag is clear. Each CTn event flag is set whenever the System Counter has passed the CTn target value configured by the corresponding ADDCTn instruction — that is, whenever the MSB of (CT - CTn) is 0.

`#Label` assembles a relative offset of -256 to +255 instructions, counted from the instruction after the jump. Without `#`, S is a register that holds the absolute address. If the condition is not met, execution continues with the next instruction.

The instruction executes in 2 clock cycles if the jump is not taken. A taken jump costs 4 clocks to a cog or LUT target and 13 to 20 to a hub target.

The jump clears the CTn event flag, but while CT is less than 2^31^ clocks past the target the flag is set again at once; only ADDCTn, by setting a new target, keeps it clear. A target is therefore set with one ADDCTn before the first test, and one ADDCTn follows for each period. The flag can read set at cog start.

Each cog has three independent CT event targets, allowing it to manage multiple simultaneous time-based events. JNCTn instructions enable polling loops that continue until a counter event occurs, and JCTn instructions branch once it has occurred.



::: instrheader
## JFBW / JNFBW {#jfbw}
Jump If FIFO Block Wrap Set / Clear

[Events and Timing](#events-and-timing) - Jumps based on FIFO block wrap event flag state.
:::

\hypertarget{jnfbw}{}

**JFBW**  *{#}S*\
**JNFBW**  *{#}S*

**Result:** JFBW jumps if the FIFO block wrap event flag is set; JNFBW jumps if the flag is clear.

- S is a register, 9-bit literal, or `##` augmented literal that gives the jump target.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1011110 | 01I | 000001001 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000011001 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |

PC is written only when the condition is met.


**Related:** [RFBYTE](#rfbyte), [WFBYTE](#wfbyte), [FBLOCK](#fblock)

**Explanation:**

JFBW checks the FIFO interface block wrap event flag and jumps if set. JNFBW performs the opposite test, jumping if clear. This event flag is set when the FIFO exhausts its block count and reloads its block count and start address, and is cleared by RDFAST, WRFAST, and FBLOCK. A COGINIT of a cog that has already run keeps the flag.

`#Label` assembles a relative offset of -256 to +255 instructions, counted from the instruction after the jump. Without `#`, S is a register that holds the absolute address. If the condition is not met, execution continues with the next instruction.

The instruction executes in 2 clock cycles if the jump is not taken. A taken jump costs 4 clocks to a cog or LUT target and 13 to 20 to a hub target.

Whether or not the jump is taken, the event flag is cleared (unless the event sensor sets it again at the same time).

These instructions are useful for implementing circular buffer operations and managing block-based data transfers through the FIFO interface.



::: instrheader
## JINT / JNINT {#jint}
Jump If Interrupt Set / Clear

[Events and Timing](#events-and-timing) - Jumps based on INT event flag state.
:::

\hypertarget{jnint}{}

**JINT**  *{#}S*\
**JNINT**  *{#}S*

**Result:** JINT jumps if the INT event flag is set; JNINT jumps if the flag is clear.

- S is a register, 9-bit literal, or `##` augmented literal that gives the jump target.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1011110 | 01I | 000000000 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000010000 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |

PC is written only when the condition is met.


**Related:** [POLLINT](#pollint), [SETINT1/2/3](#setint1)

**Explanation:**

JINT checks the INT (interrupt) event flag and jumps if set. JNINT performs the opposite test, jumping if clear. The INT event flag is set whenever interrupt 1, 2, or 3 occurs (debug interrupts are ignored), and is cleared on cog start.

`#Label` assembles a relative offset of -256 to +255 instructions, counted from the instruction after the jump. Without `#`, S is a register that holds the absolute address. If the condition is not met, execution continues with the next instruction.

The instruction executes in 2 clock cycles if the jump is not taken. A taken jump costs 4 clocks to a cog or LUT target and 13 to 20 to a hub target.

Whether or not the jump is taken, the event flag is cleared (unless the event sensor sets it again at the same time).

These instructions provide a polling-based mechanism for handling hardware interrupts, allowing code to check for interrupt conditions at convenient points in the program flow.



::: instrheader
## JMP {#jmp}
Jump

[Branching and Flow Control](#branching-and-flow-control) - Unconditionally jumps to a new address.
:::

**JMP**  *D*  **{WC/WZ/WCZ}**\
**JMP**  *#A*\
**JMP**  *#\A*

**Operation:** `PC = D[19:0]`; `C = D[31]`, `Z = D[30]` (register-D form)

**Result:** PC is set to the address specified by D or A.

- D is a register containing the absolute jump address, and optionally flag values in bits [31:30].
- A is a 20-bit absolute or PC-relative address. Use \ prefix to force absolute addressing when using #. A jump between cog and hub is always absolute.
- WC, WZ, or WCZ are optional effects to set C flag to D[31] and/or Z flag to D[30].


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | CZ0 | DDDDDDDDD | 000101100 | D[31] | D[30] | PC | 4 / 13-20 † |
| EEEE | 1101100 | RAA | AAAAAAAAA | AAAAAAAAA | --- | --- | PC | 4 / 13-20 † |

† **Timing is set by the branch target:**

| Branch target | Clocks |
|:--------------|:------:|
| Cog or LUT RAM | 4 |
| Hub RAM | 13...20 |


**Related:** [CALL](#call), [RET](#ret), [JMPREL](#jmprel), [CALLD](#calld)

**Explanation:**

JMP performs an unconditional jump to a new address, setting the PC to either the value in register D or the immediate address A.

The first syntax form (JMP D) reads the jump address from register D and sets PC to that value. When the WC or WCZ effect is specified, the C flag is set to bit 31 of D. When the WZ or WCZ effect is specified, the Z flag is set to bit 30 of D. This allows flags to be restored as part of a jump, which is useful for return-from-subroutine operations where both PC and flags need to be restored.

The second syntax form (JMP #A) jumps to an immediate address. The R bit in the encoding determines whether the address is PC-relative (R=1) or absolute (R=0). By default, the assembler uses PC-relative addressing for # jumps that stay within cog code or within hub code. The backslash prefix (`\`) forces absolute addressing: `JMP #\address`. A jump from cog code to a hub label, or from hub code to a cog label, is always assembled in the absolute form.

In a Spin2 object, hub code reaches a hub label with `JMP #label`; neither `JMP #\label` nor a `JMP #label` from cog code reaches a hub label.

For a PC-relative jump, the 20-bit field is a signed offset in bytes, in both cog and hub execution, counted from the instruction after the JMP.

A jump to a cog or LUT target takes 4 clock cycles, and a jump to a hub target takes 13 to 20, wherever the JMP executes.



::: instrheader
## JMPREL {#jmprel}
Jump Relative

[Branching and Flow Control](#branching-and-flow-control) - Jumps by adding a signed offset to the PC.
:::

**JMPREL**  *{#}D*

**Operation:** cogex: `PC += D[19:0]`; hubex: `PC += D[17:0] << 2`

**Result:** PC is incremented or decremented by the value in D.

- D is a register or 9-bit literal specifying the offset in instructions, counted from the instruction after the JMPREL. A register D can be negative to jump backward; `#D` is a positive 9-bit count and only jumps forward. For cog execution, `PC += D[19:0]`. For hub execution, `PC += D[17:0] << 2`.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | 00L | DDDDDDDDD | 000110000 | --- | --- | PC | 4 / 13-20 † |

† **Timing is set by the branch target:**

| Branch target | Clocks |
|:--------------|:------:|
| Cog or LUT RAM | 4 |
| Hub RAM | 13...20 |


**Related:** [JMP](#jmp), [CALL](#call), [DJNZ](#djnz), [IJMP1/2/3](#ijmp1)

**Explanation:**

JMPREL performs a relative jump by adding the value in D, in instructions, to the address of the instruction after the JMPREL: 0 continues with that instruction, 1 skips one, and -1 returns to the JMPREL itself. This allows position-independent code that can jump by a specified number of instructions without knowing the absolute address.

For cog execution mode, the lower 20 bits of D are added to PC. Positive values jump forward, negative values (in two's complement) jump backward. The offset is in units of instructions (longs).

For hub execution mode, the lower 18 bits of D are shifted left by 2 bits (multiplied by 4) before being added to PC. This accounts for the fact that hub addresses are byte addresses and each instruction occupies 4 bytes. The offset is still conceptually in units of instructions.

The instruction takes 4 clock cycles to a cog or LUT target and 13 to 20 to a hub target.

JMPREL is useful for implementing position-independent code, jump tables, and dynamic control flow where the jump offset is computed at runtime.






::: instrheader
## JSE1 / JSE2 / JSE3 / JSE4 / JNSE1 / JNSE2 / JNSE3 / JNSE4 {#jse1}
Jump If Selectable Event Set / Clear

[Events and Timing](#events-and-timing) - Jumps based on selectable event flag state.
:::

\hypertarget{jse2}{}\hypertarget{jse3}{}\hypertarget{jse4}{}\hypertarget{jnse1}{}\hypertarget{jnse2}{}\hypertarget{jnse3}{}\hypertarget{jnse4}{}

**JSE1**  *{#}S*\
**JSE2**  *{#}S*\
**JSE3**  *{#}S*\
**JSE4**  *{#}S*

**JNSE1**  *{#}S*\
**JNSE2**  *{#}S*\
**JNSE3**  *{#}S*\
**JNSE4**  *{#}S*

**Result:** JSEn jumps if the SEn event flag is set; JNSEn jumps if the SEn event flag is clear.

- S is a register, 9-bit literal, or `##` augmented literal that gives the jump target.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1011110 | 01I | 000000100 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000000101 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000000110 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000000111 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000010100 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000010101 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000010110 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000010111 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |

PC is written only when the condition is met (flag set for JSEn, flag clear for JNSEn).


**Related:** [SETSE1/2/3/4](#setse1), [POLLSE1/2/3/4](#pollse1), [WAITSE1/2/3/4](#waitse1)

**Explanation:**

JSE1, JSE2, JSE3, and JSE4 check their respective selectable event flags and conditionally jump to the address specified by S if the flag is set. JNSE1, JNSE2, JNSE3, and JNSE4 perform the opposite test, jumping if the flag is clear. Each selectable event can be configured to detect various hardware conditions using the corresponding SETSE instruction, which also clears the flag. A COGINIT of a cog that has already run keeps the flag, so SETSEn comes before the first test. For a LUT write event, a JSEn or JNSEn placed immediately after this cog's own WRLUT is not certain to see the event; a later test does.

`#Label` assembles a relative offset of -256 to +255 instructions, counted from the instruction after the jump. Without `#`, S is a register that holds the absolute address. If the condition is not met, execution continues with the next instruction.

The instruction executes in 2 clock cycles if the jump is not taken. A taken jump costs 4 clocks to a cog or LUT target and 13 to 20 to a hub target.

Whether or not the jump is taken, the SEn event flag is cleared (unless the event sensor sets it again at the same time).

The P2 provides four independent selectable event sources, enabling multiple concurrent hardware event detection mechanisms for event-driven code. JSEn instructions are commonly used for event-triggered actions, while JNSEn instructions enable polling loops that continue until an event occurs.



::: instrheader
## JPAT / JNPAT {#jpat}
Jump If Pattern Match Event Set / Clear

[Events and Timing](#events-and-timing) - Jumps based on PAT event flag state.
:::

\hypertarget{jnpat}{}

**JPAT**  *{#}S*\
**JNPAT**  *{#}S*

**Result:** PC is set to the address specified by S if the PAT event flag is set (JPAT) or clear (JNPAT).

- S is a register, 9-bit literal, or `##` augmented literal that gives the jump target.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:------:|:----:|
| EEEE | 1011110 | 01I | 000001000 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000011000 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |


**Related:** [SETPAT](#setpat), [POLLPAT](#pollpat)

**Explanation:**

JPAT and JNPAT check the PAT (pattern match) event flag and conditionally jump to the address specified by S. JPAT jumps if the flag is set; JNPAT jumps if it is clear. The PAT event flag is set when the pin pattern match or mismatch selected by SETPAT becomes true, and is cleared by SETPAT. A condition already true when SETPAT executes does not set it; the present state is read from INA or INB. A COGINIT of a cog that has already run keeps the flag.

`#Label` assembles a relative offset of -256 to +255 instructions, counted from the instruction after the jump. Without `#`, S is a register that holds the absolute address. If the flag is in the opposite state, execution continues with the next instruction and the jump is not taken.

The instruction executes in 2 clock cycles if the jump is not taken. A taken jump costs 4 clocks to a cog or LUT target and 13 to 20 to a hub target.

Whether or not the jump is taken, the event flag is cleared (unless the event sensor sets it again at the same time).

JPAT is useful for implementing hardware-triggered control flow where code execution branches based on specific pin state patterns. JNPAT is useful for polling loops that wait until the selected condition next becomes true.



::: instrheader
## JQMT / JNQMT {#jqmt}
Jump If CORDIC Empty Event Set / Clear

[Events and Timing](#events-and-timing) - Jumps based on CORDIC-read-but-empty event flag state.
:::

\hypertarget{jnqmt}{}

**JQMT**  *{#}S*\
**JNQMT**  *{#}S*

**Result:** PC is set to the address specified by S if the CORDIC-read-but-empty event flag is set (JQMT) or clear (JNQMT).

- S is a register, 9-bit literal, or `##` augmented literal that gives the jump target.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:------:|:----:|
| EEEE | 1011110 | 01I | 000001111 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000011111 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |


**Related:** [QMUL](#qmul), [QROTATE](#qrotate), [GETQX](#getqx), [GETQY](#getqy)

**Explanation:**

JQMT and JNQMT check the CORDIC-read-but-empty event flag and conditionally jump to the address specified by S. JQMT jumps if the flag is set; JNQMT jumps if it is clear. This event flag is set when GETQX or GETQY executes while no CORDIC result is available and none is in progress; it is cleared on cog start.

`#Label` assembles a relative offset of -256 to +255 instructions, counted from the instruction after the jump. Without `#`, S is a register that holds the absolute address. If the flag is in the opposite state, execution continues with the next instruction and the jump is not taken.

The instruction executes in 2 clock cycles if the jump is not taken. A taken jump costs 4 clocks to a cog or LUT target and 13 to 20 to a hub target.

Whether or not the jump is taken, the event flag is cleared (unless the event sensor sets it again at the same time).

JQMT is useful for detecting a GETQX or GETQY that was executed when no CORDIC result was available or in progress. JNQMT jumps when no such read has occurred since the flag was last cleared.




::: instrheader
## JXFI / JNXFI {#jxfi}
Jump If Streamer Finished Event Set / Clear

[Events and Timing](#events-and-timing) - Jumps based on XFI event flag state.
:::

\hypertarget{jnxfi}{}

**JXFI**  *{#}S*\
**JNXFI**  *{#}S*

**Result:** PC is set to the address specified by S if the XFI event flag is set (JXFI) or clear (JNXFI).

- S is a register, 9-bit literal, or `##` augmented literal that gives the jump target.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:------:|:----:|
| EEEE | 1011110 | 01I | 000001011 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000011011 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |


**Related:** [XINIT](#xinit), [XCONT](#xcont), [POLLXFI](#pollxfi)

**Explanation:**

JXFI and JNXFI check the XFI (streamer finished) event flag and conditionally jump to the address specified by S. JXFI jumps if the flag is set; JNXFI jumps if it is clear. The XFI event flag is set whenever the streamer runs out of commands, and is cleared by XINIT, XZERO, and XCONT. A perpetual ($FFFF) command with nothing buffered does not run out, and a wait for XFI is not used after XSTOP or after any other XINIT with a count of 0. A COGINIT of a cog that has already run keeps the flag.

`#Label` assembles a relative offset of -256 to +255 instructions, counted from the instruction after the jump. Without `#`, S is a register that holds the absolute address. If the flag is in the opposite state, execution continues with the next instruction and the jump is not taken.

The instruction executes in 2 clock cycles if the jump is not taken. A taken jump costs 4 clocks to a cog or LUT target and 13 to 20 to a hub target.

Whether or not the jump is taken, the event flag is cleared (unless the event sensor sets it again at the same time).

JXFI is useful for chaining streamer operations or triggering code execution immediately when a streaming operation completes. JNXFI is useful for polling loops that wait until the streamer completes its operation.



::: instrheader
## JXMT / JNXMT {#jxmt}
Jump If Streamer Empty Event Set / Clear

[Events and Timing](#events-and-timing) - Jumps based on XMT event flag state.
:::

\hypertarget{jnxmt}{}

**JXMT**  *{#}S*\
**JNXMT**  *{#}S*

**Result:** PC is set to the address specified by S if the XMT event flag is set (JXMT) or clear (JNXMT).

- S is a register, 9-bit literal, or `##` augmented literal that gives the jump target.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:------:|:----:|
| EEEE | 1011110 | 01I | 000001010 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000011010 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |


**Related:** [XINIT](#xinit), [XCONT](#xcont), [POLLXMT](#pollxmt)

**Explanation:**

JXMT and JNXMT check the XMT (streamer empty) event flag and conditionally jump to the address specified by S. JXMT jumps if the flag is set; JNXMT jumps if it is clear. The XMT event flag is set when the streamer takes an XCONT or XZERO command: a queued command when it takes over, or at once on an idle streamer. A lone XINIT, an idle streamer, or an empty command buffer is not a dependable source; an XCONT or XZERO is issued before the flag is relied upon. The flag is cleared by XINIT, XZERO, and XCONT, but after an XINIT given while a command is still buffered it reads set. A COGINIT of a cog that has already run keeps the flag.

`#Label` assembles a relative offset of -256 to +255 instructions, counted from the instruction after the jump. Without `#`, S is a register that holds the absolute address. If the flag is in the opposite state, execution continues with the next instruction and the jump is not taken.

The instruction executes in 2 clock cycles if the jump is not taken. A taken jump costs 4 clocks to a cog or LUT target and 13 to 20 to a hub target.

Whether or not the jump is taken, the event flag is cleared (unless the event sensor sets it again at the same time).

JXMT is useful for continuous streaming: it branches to code that queues the next command once the streamer has taken the previous XCONT or XZERO. JNXMT is useful for loops that run until the streamer has taken that command.



::: instrheader
## JXRL / JNXRL {#jxrl}
Jump If Streamer LUT Rollover Event Set / Clear

[Events and Timing](#events-and-timing) - Jumps based on XRL event flag state.
:::

\hypertarget{jnxrl}{}

**JXRL**  *{#}S*\
**JNXRL**  *{#}S*

**Result:** PC is set to the address specified by S if the XRL event flag is set (JXRL) or clear (JNXRL).

- S is a register, 9-bit literal, or `##` augmented literal that gives the jump target.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:------:|:----:|
| EEEE | 1011110 | 01I | 000001101 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000011101 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |


**Related:** [XINIT](#xinit), [XCONT](#xcont), [POLLXRL](#pollxrl)

**Explanation:**

JXRL and JNXRL check the XRL (streamer LUT RAM rollover) event flag and conditionally jump to the address specified by S. JXRL jumps if the flag is set; JNXRL jumps if it is clear. The XRL event flag is set whenever the streamer reads location $1FF of the lookup RAM, and is cleared on cog start.

`#Label` assembles a relative offset of -256 to +255 instructions, counted from the instruction after the jump. Without `#`, S is a register that holds the absolute address. If the flag is in the opposite state, execution continues with the next instruction and the jump is not taken.

The instruction executes in 2 clock cycles if the jump is not taken. A taken jump costs 4 clocks to a cog or LUT target and 13 to 20 to a hub target.

Whether or not the jump is taken, the event flag is cleared (unless the event sensor sets it again at the same time).

JXRL is useful for implementing circular buffer operations with the streamer using LUT RAM, detecting when a complete cycle through the buffer has occurred. JNXRL is useful for detecting when a buffer boundary has not yet been crossed.



::: instrheader
## JXRO / JNXRO {#jxro}
Jump If Streamer NCO Rollover Event Set / Clear

[Events and Timing](#events-and-timing) - Jumps based on XRO event flag state.
:::

\hypertarget{jnxro}{}

**JXRO**  *{#}S*\
**JNXRO**  *{#}S*

**Result:** PC is set to the address specified by S if the XRO event flag is set (JXRO) or clear (JNXRO).

- S is a register, 9-bit literal, or `##` augmented literal that gives the jump target.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:------:|:----:|
| EEEE | 1011110 | 01I | 000001100 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |
| EEEE | 1011110 | 01I | 000011100 | SSSSSSSSS | --- | --- | PC | 2 or 4 / 2 or 13-20 |


**Related:** [XINIT](#xinit), [XCONT](#xcont), [POLLXRO](#pollxro)

**Explanation:**

JXRO and JNXRO check the XRO (streamer NCO rollover) event flag and conditionally jump to the address specified by S. JXRO jumps if the flag is set; JNXRO jumps if it is clear. The XRO event flag is set when the streamer's numerically controlled oscillator (NCO) rolls over, which occurs at regular intervals determined by the NCO frequency setting. The NCO advances only while the streamer is active, so an idle streamer does not set the flag. XINIT, XZERO, and XCONT clear it. A COGINIT of a cog that has already run keeps the flag.

`#Label` assembles a relative offset of -256 to +255 instructions, counted from the instruction after the jump. Without `#`, S is a register that holds the absolute address. If the flag is in the opposite state, execution continues with the next instruction and the jump is not taken.

The instruction executes in 2 clock cycles if the jump is not taken. A taken jump costs 4 clocks to a cog or LUT target and 13 to 20 to a hub target.

Whether or not the jump is taken, the event flag is cleared (unless the event sensor sets it again at the same time).

JXRO is useful for timing-critical streamer applications where code needs to synchronize with the NCO rollovers. JNXRO is useful for detecting the absence of NCO rollovers in the streaming operation.



