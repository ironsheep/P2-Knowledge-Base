# Silicon Doc: known conflicts, for the update

**For:** Chip Gracey · **From:** Stephen M Moraco, Iron Sheep Productions (P2 Knowledge Base) ·
**Date:** 2026-11-13

**Document covered:** *Parallax Propeller 2 Documentation, v35 (Rev B/C silicon)*. We read it from the
Google Docs export captured on 2026-08-26, whose title page carries the date 2021-05-18. Below it is
called "the Silicon Doc".

## How to read this

These are all the places we know of where the Silicon Doc's text conflicts with one of three things:

- what the chip does on the bench,
- another passage of the Silicon Doc itself,
- another Parallax document or Parallax's own code (the ROM booter, the assembler).

Each item gives:

- **Where:** the Silicon Doc section, plus a phrase you can search for in your copy.
- **The text:** quoted exactly.
- **It conflicts with:** the competing text, also quoted exactly, or the bench result.
- **What we know:** the evidence and how strong it is.
- **What would remove it:** the smallest change that resolves the conflict. The wording of any
  change is yours. Where we do not know which side is right, the item asks.

Bench results come from a Rev C P2 Edge board running at 200 MHz. Each one is an accepted entry in
our bench ledger, with its program, its log and the conditions it did not test. The IDs in brackets are our own record numbers (`EF-` for a
bench result, `E-` for a document conflict); quote them back to us and we can produce the program,
the log and the analysis.

Parts 1 to 4 ask for a change or an answer. Part 5 lists places where the Silicon Doc is **right** and
other Parallax documents differ, so that the update does not move toward them. Part 6 lists claims in
your agent's findings package that touch Silicon Doc text and that we have **not** proven. Part 7 is
about two copies of the document that differ from each other.

## Summary

| # | Section | In one line | Kind |
|---|---|---|---|
| 1 | STREAMER | GETXACC "captured … and cleared": it clears only while the streamer runs a Goertzel command | Bench |
| 2 | SMART PINS, `%TT` | DAC-mode rows "0x = OUT enables ADC": at `TT = %00`, OUT does not enable the ADC | Bench (E6) |
| 3 | %11011 USB | Status bit [6] "EOP SE0 > 2 bit periods": an SE0 of 3 does not set it | Bench |
| 4 | %11011 USB | "wait for the upper pin's IN to be high" before the first write: after DIRH it never rises until something is written | Bench |
| 5 | EVENTS | PAT flag "Set whenever …": it is set on entry to the condition, not while it holds | Bench |
| 6 | EVENTS | XMT flag "Set whenever the streamer is ready for a new command": an idle streamer never sets it | Bench |
| 7 | FAST BLOCK MOVES | "$1F8..$1FF … cannot be transferred to hub RAM via SETQ+WRLONG": all eight hub longs are written | Bench |
| 8 | INSTRUCTION REPEATING / INTERRUPTS | "Interrupts will be ignored during REP looping" against "any pending interrupt is allowed to branch" | Self + bench |
| 9 | DEBUG INTERRUPT, GETBRK | The three CT rows are numbered in reverse of every other row and of the event list | Self (asks) |
| 10 | DEBUG INTERRUPT, BRK | The errata file lists E8 as a silicon bug; this section describes the same behaviour as designed | Classification (asks) |
| 11 | HUB EXECUTION | "not long-aligned, one additional clock cycle": not seen on the bench | Bench (asks) |
| 12 | Encoding key table | R bit: "0 = relative, 1 = absolute" is the reverse of the branch section | Self |
| 13 | Instruction encoding list | LOCKREL printed `00L`; it is `C0L` | Self |
| 14 | EVENTS | The QMT clearing list names WAITQMT; the same section says there is none | Self |
| 15 | STREAMER, XZERO | ~1/3 given as `%5555_5555`; the SETXFRQ table gives `$2AAA_AAAA+1` | Self |
| 16 | STREAMER | "In every mode, the three %ppp bits": the four-pin block uses %pppp in D[22:19] | Self |
| 17 | RANDOM ACCESS INTERFACE | The `S/#/PTRx` list omits RDLUT and WRLUT, which take the same operand | Self |
| 18 | BOOT PROCESS | Fast boot on a P60 pull-up: Table 36, the Hardware Manual and the booter say P59 pull-down | Self + booter |
| 19 | BOOT PROCESS | microSD boot is not described | Other documents |
| 20 | Assembler directives | ORG "Defaults to $000,$200": a bare ORG gives a limit of $1F8 | Assembler |
| 21 | HUB RAM, PRNG seeding | Example uses `SETB`, which is not an instruction | Assembler |
| 22 | %11011 USB | `'WXPN ##$C000 \| $2666,lowerpin'`: WXPN is not an instruction | Slip |
| 23 | KNOWN SILICON BUGS | Your 2024-12-11 comment agrees the RDFAST bug belongs there; the section does not list it | Omission |

---

## Part 1: the chip does something different from what the Silicon Doc says

### 1. GETXACC does not always clear the accumulators

**Where:** STREAMER, the DDS/Goertzel paragraph. Search: *"captured into holding registers"*.

**The text:**
> "After some number of complete NCO cycles, both accumulators can be simultaneously captured into
> holding registers and cleared using the GETXACC instruction. … Subsequent GETXACC instructions will
> return the same values until a new streamer command executes."

The same claim appears twice more in STREAMER:
- the instruction list: "GETXACC D - Get Goertzel X into D and Y into next S, clear X and Y";
- the mode-table header: "(SIN_ACC/COS_ACC are read and cleared by GETXACC)".

**It conflicts with the bench:**
- GETXACC clears the accumulators only while the streamer is running a Goertzel command (EF-069).
- In each of the seven non-Goertzel streamer command classes, GETXACC cleared nothing. The test read it while idle, in the instruction right after XINIT, about 100 clocks into the command, and after the command (EF-190).
- The accumulators kept their running totals across COGINIT of the cog, whether the cog was loaded or started (EF-148, EF-215).
- Read in the middle of a burst, GETXACC neither dropped a term nor counted one twice (EF-069).

**What would remove it:** say that the clear depends on the streamer running a Goertzel command. (E-039)

### 2. The `%TT` table's DAC-mode rows: OUT does not enable the ADC at `TT = %00`

**Where:** SMART PINS, the WRPIN `%TT` (pin DIR/OUT control) table. Search: *"OUT enables ADC in DAC_MODE"*.

**The text:**
> "for DAC smart pin modes (%SSSSS = %00001..%00011): 0x = OUT enables ADC in DAC_MODE, M.[7..0]
> overridden; 1x = OTHER enables ADC in DAC_MODE, M.[7..0] overridden"

**It conflicts with:**
- **The Hardware Manual** (Pin Modes, the *Pin DIR/OUT Control* table), which reads "OUT enables **DAC** in DAC_MODE" and "OTHER enables **DAC** in DAC_MODE".
- **The Silicon Doc's own mode sections** for %00010 and %00011: "If OUT is high, the ADC will be enabled and RDPIN/RQPIN can be used to retrieve the 16-bit ADC accumulation from the last sample period." These name no `TT` setting.
- **The bench**, for all three DAC modes (%00001, %00010, %00011) on two pin groups:
  - At `TT = %00`, raising OUT runs no ADC. The pin's read state is 0 in every sample and RQPIN returns 0 for each completed period, exactly as with OUT low. The same pin left undriven reads about half scale.
  - At `TT = %01`, raising OUT runs the ADC (EF-071, EF-219, EF-220, EF-221).

**What we know:**
- This is E6 in the errata file you have. This table and the two mode sentences are its text side.
- We measured the ADC half only. Whether OUT enables the DAC at either `TT` setting is not measured.

**What would remove it:** one word, ADC or DAC, the same in both documents, and the `TT` condition stated
in the mode sections. (E-038)

### 3. USB status bit [6]: an EOP SE0 of 3 bit periods does not set it

**Where:** SMART PIN MODES, %11011 USB, the receiver's status-word list. Search: *"[6] error - cleared on SOP"*.

**The text:**
> "[6] error - cleared on SOP, set on bit-unstuff error or EOP SE0 > 2 bit periods or SE1"

**It conflicts with:**
- **The Hardware Manual** (USB Host/Device (%11011)): "[6] error - cleared on SOP, set on bit-unstuff error, EOP SE0 > 3 bits, or SE1".
- **The bench** (EF-236), on a host pair's own receiver, at 12 Mbit/s and at 1.5 Mbit/s: after an SOP and the byte `$A5`, an end-of-packet SE0 of 1, 2 or 3 bit periods followed by J left [6] clear. An SE0 of 4, 5 or 8 bit periods set it.

**What would remove it:** "> 3", as in the Hardware Manual.

**Note:** for bits [3] to [0] it is the other way round. The Silicon Doc is right and the Hardware Manual
differs (Part 5, item P5). (E-037)

### 4. USB: the upper pin's IN does not rise after DIRH until something is written

**Where:** SMART PIN MODES, %11011 USB, the upper (DP) pin paragraph and the "To affect the line states" paragraph. Search: *"wait for the upper pin's IN to be high"*.

**The text:**
> "This pin's IN goes high whenever the two-level FIFO output buffer in the USB smart pin has room for
> another byte, signaling that a new output byte can be written via WYPIN to the lower (even) pin."

> "To affect the line states or send a packet, wait for the upper pin's IN to be high, indicating that
> the two-level FIFO buffer has room for another byte. Then, use WYPIN 'bytevalue,bothpins' …"

**It conflicts with:**
- **The Hardware Manual** (USB Host/Device (%11011)), which has the upper pin's IN "raised whenever the output buffer empties" and gives the procedure "To send a packet, first do a 'WYPIN #$80,lowerpin'. Then, after each IN rise on the upper pin, do a 'WYPIN byte,lowerpin' …".
- **The bench**, on a host pair:
  - The upper pin's IN was low 20,000 clocks after DIRH, with the buffer empty. With nothing written it did not rise in the next 4,000 clocks (24 of 24 runs; EF-249).
  - The first J written after DIRH, written without waiting for IN, was output. It raised IN 12 to 18 clocks later at 12 Mbit/s and 22 to 106 clocks later at 1.5 Mbit/s (18 of 18; EF-249).
  - A SOP written first, with no J before it, was output with its bytes and the automatic EOP (6 of 6; EF-250).

**What we know:**
- Followed literally, the Silicon Doc's procedure waits for an IN that never rises, at least within the 24,000 clocks we tested.
- The Hardware Manual's procedure works.

**What would remove it:**
- Say that IN rises after a write, not on an empty buffer after DIRH.
- Say that the first write after DIRH does not wait for IN.

### 5. The PAT flag is set on entry to the condition, not whenever the condition holds

**Where:** EVENTS, "POLLPAT/WAITPAT event flag". Search: *"after 'SETPAT D/#,S/#' with C=0 and Z=0"*.

**The text:**
> "Cleared on SETPAT
> Set whenever (INA & D) != S after 'SETPAT D/#,S/#' with C=0 and Z=0.
> Set whenever (INA & D) == S after 'SETPAT D/#,S/#' with C=0 and Z=1.
> Set whenever (INB & D) != S after 'SETPAT D/#,S/#' with C=1 and Z=0.
> Set whenever (INB & D) == S after 'SETPAT D/#,S/#' with C=1 and Z=1.
> Also cleared on POLLPAT/WAITPAT/JPAT/JNPAT."

**It conflicts with the bench:**
- The flag was set when the condition went from false to true. This held from either pin direction, for `==` and `!=`, on INA and on INB (EF-193).
- A condition already true when SETPAT executed set nothing. In four arms the condition stayed true for 64 or more clocks and the flag stayed clear. A later false-then-true entry still set it (EF-193).
- After POLLPAT consumed the flag, a condition that stayed true did not set it again within 32 clocks. A change on a masked input while the condition held set nothing (EF-194).

**What we know:** "Set whenever" reads as a level. The chip behaves as an event, a transition into the
condition. The two clear lines agree with the bench.

**What would remove it:** say that the flag is set when the condition becomes true.

### 6. The XMT flag is not set by an idle streamer

**Where:** EVENTS, "POLLXMT/WAITXMT event flag". Search: *"Set whenever the streamer is ready for a new command"*.

**The text:**
> "Cleared on XINIT/XZERO/XCONT.
> Set whenever the streamer is ready for a new command.
> Also cleared on POLLXMT/WAITXMT/JXMT/JNXMT."

The same idea is in the event list ("Event 10 = Streamer command buffer is empty - it's ready to accept
a new command") and in the GETBRK list ("D[10] = streamer ready to accept new command").

**It conflicts with the bench:**
- **Not set (EF-195):**
  - Nothing set it in 2,000 clocks after `XINIT #0,#0`.
  - Nothing set it during or after a lone XINIT of 4 or 1,024 NCO rollovers.
  - Nothing set it again after a POLLXMT while the streamer was idle.
  - A lone XINIT never set it.
- **Set (EF-196):**
  - After a queued XCONT took over behind a 256-rollover XINIT. It was first seen at 270 clocks, not at about 1,280, where the queued command ends.
  - Within 10 clocks of the NCO starting, behind a perpetual XINIT given at a stopped NCO.
  - At the first read after a lone XCONT or XZERO on an idle streamer.
- Once set, it stayed set until POLLXMT, JXMT or WAITXMT consumed it.

**What we know:**
- Read as a level ("whenever … ready"), the sentence is contradicted: the streamer sat idle with an empty buffer and the flag stayed clear.
- The bench shows the flag set after certain commands, never by idleness. We have not established the exact rule that sets it.

**What would remove it:** a statement of what sets the flag. We would welcome the rule from the design, and
we would bench it.

### 7. `$1F8..$1FF` are written to the hub by a SETQ+WRLONG block

**Where:** FAST BLOCK MOVES. Search: *"cannot be transferred to hub RAM via SETQ+WRLONG/WMLONG"*.

**The text:**
> "RAM registers $1F8..$1FF are special-purpose registers which cannot be transferred to hub RAM via
> SETQ+WRLONG/WMLONG."

**It conflicts with the bench:**
- `SETQ #511` then `WRLONG 0,hub`, from cog `$000`, wrote all eight hub longs for `$1F8..$1FF` (EF-202, EF-203). A sentinel fill beforehand was overwritten in all eight.
- The longs for `$1F8..$1FD` equalled the values the program had set in PTRA, PTRB, DIRA, DIRB, OUTA and OUTB.
- The longs for `$1FE` and `$1FF` held `$0000_01F8` and `$4000_0200` in all nine runs. Neither is the INA or INB value read before and after.
- The same results held for x = 511, 512 and 600, with 3 repeats each.

**What we know:**
- The registers did not change during the run, so the log cannot separate the register from the RAM behind it.
- WMLONG was not run, and nor was a block that starts inside `$1F8..$1FF`.

**What would remove it:** say what a block write does put in the hub for these eight addresses.

### 8. REP and interrupts: "ignored" or held until the block ends

**Where:**
- INSTRUCTION REPEATING. Search: *"Interrupts will be ignored during REP looping"*.
- INTERRUPTS. Search: *"REP must not be executing or active"*.

**The text (INSTRUCTION REPEATING):**
> "Any branch within the repeating instruction block will cancel REP activity. Interrupts will be
> ignored during REP looping."

**It conflicts with the same document (INTERRUPTS):**
> "When an interrupt event occurs, certain conditions must be met during execution before the
> interrupt branch can happen: … REP must not be executing or active … Once these conditions are all
> met, any pending interrupt is allowed to branch …"

**And with the bench (EF-157):**
- An interrupt raised by 20 TRGINT1s inside a `REP #2,#20` block, in cog and in hub, was held to the end of the block and not lost. One ISR started 4 clocks after the block's end, with IRET1 at the first instruction after the block.
- A CT1 target inside a cog `REP #1,#60` gave no ISR inside the block and one ISR 4 clocks after it.

**What would remove it:** say that an interrupt is held off during REP looping and taken after the block,
as the INTERRUPTS section already implies.

---

## Part 2: answers we need from you

### 9. GETBRK: the CT rows are numbered in reverse

**Where:** DEBUG INTERRUPT, the `GETBRK D WC` listing, "D[15:00] = 16 event-trap flags". Search: *"D[03] = CT-passed-CT1"*.

**The text:**
> "D[03] = CT-passed-CT1
> D[02] = CT-passed-CT2
> D[01] = CT-passed-CT3"

**It conflicts with the same document:**
- **EVENTS**, the event list: "Event 1 = CT passed CT1 …", "Event 2 = CT passed CT2", "Event 3 = CT passed CT3".
- **INTERRUPTS**, the interrupt-source table: "1 CT-passed-CT1, established by ADDCT1", "2 CT-passed-CT2 …", "3 CT-passed-CT3 …".
- **Every other row of the same GETBRK list** has bit n = event n:

  | Row | Event |
  |---|---|
  | D[00] = INT1, INT2 or INT3 occurred | 0 |
  | D[04] = SE1 | 4 |
  | D[08] = pin pattern match | 8 |
  | D[10] = streamer ready | 10 |
  | D[14] = attention | 14 |
  | D[15] = GETQX/GETQY without command | 15 |

  Only the three CT rows run the other way.

**What we know:**
- The document is inconsistent with itself.
- We have not yet benched which order the chip uses. The test needs no pins and is planned: one CT target passed, `GETBRK WC`, see which bit sets.
- Our knowledge base serves the GETBRK list as printed until one of two things happens: you tell us, or the bench settles it.

**The question:** is it D[01] = CT1, D[02] = CT2, D[03] = CT3, in line with the event numbers, or the
order printed?

### 10. E8, "A False-Condition BRK Still Breaks": erratum or designed behaviour?

**Where:** DEBUG INTERRUPT, the `BRK D/#` paragraph. Search: *"Regardless of the execution condition, the BRK instruction will trigger a debug interrupt"*.

**The text:**
> "During normal program execution, the BRK instruction is used to generate a debug interrupt with an
> 8-bit code which can be read within the debug ISR. The BRK instruction interrupt must be enabled from
> within a prior debug ISR for this to work. Regardless of the execution condition, the BRK
> instruction will trigger a debug interrupt, if enabled. The execution condition only gates the
> writing of the 8-bit code"

The Spin2 Documentation (v55, version history) says the same:
> "Because the BRK instruction used for DEBUG is handled early in the pipeline, a condition has no
> effect, though an _RET_ will execute normally. In order to make the BRK instruction conditional, an
> opposite-condition SKIP instruction is placed before it …"

**It conflicts with:** the errata file E1 to E8 that I sent you. Its E8 lists this same behaviour as a
silicon bug:
> "When break-on-BRK is armed, a conditional BRK whose condition is false still enters the debug
> interrupt, but does not latch its code."

**What we know:**
- The behaviour is real and matches the paragraph above. With break-on-BRK armed, a BRK whose condition is false still enters the debug interrupt, and GETBRK shows the code of the last condition-true BRK, not its own. A SKIP before it, or a taken JMP before it, cancels both (EF-085).
- E1 to E7 each describe behaviour that contradicts a Parallax document. E8 does not: both Parallax documents describe it as designed.
- Our errata standard counts as a silicon erratum only behaviour contrary to Parallax's written intent. The E8 file gives no written intent that it contradicts.
- E8 also says that inside an interrupt service routine "SKIP cancels nothing". We have not tested that clause.

**The question:** if you regard the false-condition BRK as a bug, this paragraph and the Spin2 note need
to change with it, and E8 goes into KNOWN SILICON BUGS. If it is the design, the paragraph stands and
E8 should not be listed as a bug. Listing it while keeping the paragraph would leave the document
contradicting itself.

### 11. The extra clock for a branch to a hub target that is not long-aligned was not seen

**Where:** HUB EXECUTION. Search: *"If the instruction being branched to is not long-aligned"*.

**The text:**
> "Branching to a hub address takes a minimum of 13 clock cycles. If the instruction being branched
> to is not long-aligned, one additional clock cycle is required."

The Hardware Manual and the Datasheet carry the same sentence.

**It conflicts with:**
- **The bench** (EF-198): in hub execution, `JMP D`, `CALLA D` and `CALLB D` to a target at byte offset +1, +2 or +3 past a long, at two hub-slot phases, cost the same clocks, pass for pass, as to a long-aligned target.
- **The instruction table's footnote** on CALLA and CALLB: "+1 if crosses hub long". It gives a different condition and does not say which long it means, the target or the return-address write.

**What we know:** we record this as *not observed*, not as wrong. Our cases may not have hit the condition
that costs the clock.

**The question:** under what condition does the extra clock occur?

---

## Part 3: the Silicon Doc disagrees with itself

### 12. The encoding key's R bit is reversed

**Where:** COGS, the key table after *"When reading the "Encoding" column, the following table may help"*, row R. Search: *"20-bit Address field is relative to current PC"*.

**The text:**
> "0: 20-bit Address field is relative to current PC." / "1: 20-bit Address field is absolute."

**It conflicts with:**
- **BRANCH ADDRESSING** in the same document: "Their addresses can be either relative to the program counter (R=1) or absolute (R=0)".
- **The instruction spreadsheet**: "If R = 1 then PC += A, else PC = A".
- **The assembler**: `call #sub1` encodes R = 1, and `call #\sub1` encodes R = 0.

**What would remove it:** swap the two legend lines. (E-026)

### 13. LOCKREL is printed `00L`

**Where:** the instruction encoding list near the end of the document. Search: *"LOCKREL D/#"*.

**The text:** `EEEE 1101011 00L DDDDDDDDD 000000111 LOCKREL D/# {WC}`

**It conflicts with:**
- LOCKS in the same document: the syntax "LOCKREL {#}D {WC}" and the sentence "When LOCKREL is executed with WC, the C flag will indicate whether the lock is currently taken."
- The sibling row in the same list: `EEEE 1101011 C0L … LOCKTRY D/# {WC}`.
- The instruction spreadsheet, whose LOCKREL row reads `C0L`.

`00L` is the pattern of LOCKRET, which takes no WC.

**What would remove it:** `C0L`. (E-027)

### 14. WAITQMT is in a clearing list, and the same section says it does not exist

**Where:** EVENTS. Search: *"Also cleared on POLLQMT/WAITQMT/JQMT/JNQMT"*.

**The text:** "Also cleared on POLLQMT/WAITQMT/JQMT/JNQMT."

**It conflicts with the same section:** "There's no 'WAITQMT' because the event could not happen while
waiting."

**What would remove it:** drop WAITQMT from the clearing list. (E-024)

### 15. XZERO's ~1/3 example uses the wrong scale

**Where:** STREAMER, the XZERO paragraph. Search: *"imperfect fractions like"*.

**The text:** "due to imperfect fractions like %5555_5555 = ~1/3"

**It conflicts with the same section** (SETXFRQ):
- "D/# expresses a fractional 0-to-1 multiplier for the system clock, which value must be multiplied by $8000_0000".
- The table row "1 / 3 $2AAA_AAAA+1".

On that scale `$5555_5555` is about 2/3. Also, the `%` prefix marks a binary literal, which `5555_5555`
cannot be.

**What would remove it:** `$2AAA_AAAA+1`. (E-032)

### 16. "In every mode, the three %ppp bits"

**Where:** STREAMER, pin-group selection. Search: *"In every mode, the three %ppp bits"*.

**The text:**
> "In every mode, the three %ppp bits in D[22:20] select the pin group, in 8-pin increments, which will
> be used as outputs or inputs, for up to 32-pin transfers. The selection wraps around"

**It conflicts with the same section** (the four-pin input block): "The four-pin input block is selected
by the %pppp bits in D/#[22:19], where %pppp*4 is the base pin."

The document's own reviewer comment [15] (2022-10-28) makes the same point.

**What would remove it:** limit "every mode" to the modes that use %ppp. (E-013)

### 17. The `S/#/PTRx` list omits RDLUT and WRLUT

**Where:** RANDOM ACCESS INTERFACE. Search: *"there are five ways to express a hub address"*.

**The text:**
> "In the case of the 'S/#/PTRx' operand used by RDBYTE, RDWORD, RDLONG, WRBYTE, WRWORD, WRLONG, and
> WMLONG, there are five ways to express a hub address"

**It conflicts with the same document's encoding list:**
- `… RDLUT D,S/#/PTRx {WC/WZ/WCZ}`
- `… WRLUT D/#,S/#/PTRx`

The document's reviewer comments [21] and [22] (2024-10-01) propose the repair: "(or LUT address for
RDLUT/WRLUT)".

**What would remove it:** add the two instructions, with that note. (E-012)

### 18. Fast boot on a P60 pull-up

**Where:** BOOT PROCESS *(needs more editing)*, the booter steps. Search: *"If an external pull-up resistor is sensed on P60"*. The same defect appears in SERIAL LOADING PROTOCOL; search: *"with a pull-up resistor on P60"*.

**The text:**
- > "If an external pull-up resistor is sensed on P60 (SPI_CK):" … "Execute 'JMP #$000' to run the SPI program. Done."
- > "Unless preempted by a program in a SPI memory chip with a pull-up resistor on P60 (SPI_CK), the serial loader becomes active within 15ms of reset being released."

**It conflicts with:**
- **The same document's Table 36** (*Boot Pattern Set By Resistors*): "SPI flash only (fast boot), no serial window" is P61 pull-up, P60 ignored, P59 pull-down.
- **The Hardware Manual's Boot Pattern table**, which says the same, and its version of the loader sentence, which has no P60 clause.
- **The ROM booter (v33_01j)**:
  - Fast boot is decided by a pull-down on P59 (`spi_di`).
  - The P60 pull-up is read only to start an SD-card boot.

**What would remove it:** rewrite the steps and the sentence to match Table 36. (E-029)

---

## Part 4: the Silicon Doc against other Parallax documents or tools

### 19. microSD boot is not described

**Where:** BOOT PROCESS, the booter steps.

**The text:** the steps describe the SPI path and the serial path only.

**It conflicts with:**
- **The Hardware Manual's boot-source table**, which includes the outcome "no flash or microSD card boot".
- **The ROM booter**, which lists "SD card boot (FAT32 support)".
- **The document's reviewer comment [25]** (2021-08-04), which asks for it.

**What we know:** the omission is established. The exact pin condition for microSD boot we leave to you.
(E-014)

### 20. ORG's default limit

**Where:** the list of assembler directives near the end of the document. Search: *"Defaults to $000,$200"*.

**The text:** "Set cog mode with optional cog address and limit. Defaults to $000,$200."

**It conflicts with:**
- **The Spin2 Documentation v55**: "ORG 'set cog-exec mode, cog address = $000, cog limit = $1F8 (reg, both defaults)".
- **The assembler**: after a bare ORG, 504 longs assemble and the 505th is refused ("Cog address exceeds limit").

**What we know:**
- For `ORG $100` with no limit, the assembler's limit is `$200`: 256 longs assemble and the 257th is refused.
- So `$200` is right when an address is given and wrong for the bare form. We proved this for `$100` only.

**What would remove it:** "$000,$1F8" for the bare ORG. (E-028)

### 21. The PRNG-seeding example uses SETB

**Where:** HUB, the "Seeding the Xoroshiro128** PRNG" example. Search: *"set the MSB of x to make a PRNG seed command"*.

**The text:** `SETB x,#31 'set the MSB of x to make a PRNG seed command`

**It conflicts with:**
- **The instruction spreadsheet**, which has no SETB. The bit-set instruction is BITH.
- **The assembler**, which refuses `setb x,#31` and accepts `bith x,#31`.

**What would remove it:** `BITH x,#31`. (E-025)

### 22. `WXPN` in the USB baud example

**Where:** SMART PIN MODES, %11011 USB, the D.[13..0] paragraph. Search: *"you could do 'WXPN"*.

**The text:** "To use this baud rate and select 'host' mode and 'full-speed', you could do 'WXPN ##$C000 |
$2666,lowerpin'."

**It conflicts with:** WXPN is not an instruction, so the example will not assemble. The older text we
hold, and the Hardware Manual, read `'WXPIN ##$E666,lowerpin'`.

**What would remove it:** `WXPIN`.

### 23. KNOWN SILICON BUGS does not list the RDFAST bug

**Where:** KNOWN SILICON BUGS.

**The text:** no RDFAST or FIFO entry.

**It conflicts with:** the document's own comment thread on that heading. Your comment of 2024-12-11
answers "Should add the RDFAST corruption bug here" with "Yes, but I can't explain it well…". Your
comment of 2025-01-02 adds "Or just allow enough clock cycles before using the FIFO, like the
instruction mode requires."

**What we know:**
- E7 in the errata file is a no-wait RDFAST bug that we reproduced and bounded on the bench. After a no-wait RDFAST, the next hub instruction can complete early; starting it at least 16 clocks later avoids it.
- Whether E7 is the bug the thread means is your call. Your mitigation is consistent with it. (E-015)

---

## Part 5: where the Silicon Doc is right; please do not change these

Here other Parallax documents differ from the Silicon Doc, and the evidence supports the Silicon Doc.
We list them so that harmonising the documents does not move the Silicon Doc toward the wrong side.

| # | Silicon Doc says | Other documents say | Evidence |
|---|---|---|---|
| P1 | COGINIT: "This 32-bit value will be written into the target cog's PTRB register" (STARTING AND STOPPING COGS) | Datasheet and PASM2 Manual: "S[19:0] sets hub startup address and PTRB of cog" | Bench: PTRB = all 32 bits of S, 6 of 6, load form and hub-exec form (EF-126; E-034) |
| P2 | "the first instruction following the branch will take at least four clock cycles" (COGS) | Hardware Manual and Datasheet: "at least five" | Bench: a taken branch plus the next 2-clock instruction totals 6 clocks in five branch forms; 7, 8 and 9 were never seen (EF-128; E-035) |
| P3 | The serial loader takes "8-N-1 asynchronous serial into P63, where START=low and STOP=high" | Hardware Manual: "The signal should be inverted; … data bits are high for 0 and low for 1" | The ROM booter configures a non-inverted receive pin and its autobaud pattern has data high for 1 (E-030) |
| P4 | COGATN: "a 16-bit value in which bits 0..15 represent cogs 0..15" | Datasheet prose: "lower 8 bits", "8 strobes"; its own table says D[15:0] | Consistent with the Datasheet's table. Bench, 8-cog part: any of bits 8..15 raises no cog's attention flag, and bits 0..7 reach exactly cogs 0..7 (EF-124; E-017). No document says what bits 8..15 do on this part |
| P5 | USB status bits [3] to [0]: steady state, SE0, K, J as level flags | Hardware Manual: [3] = SE1, and [2] to [0] set after 1+, 7+ and 7+ bits | Bench: [2], [1] and [0] follow the line within 2 bit periods for holds of 1 to 12; [3] sets 7.4 to 7.9 bit periods after the last change, on J, K and SE0 alike (EF-237; E-037). The SE1 clause is untested |
| P6 | USB pair: "configured via a single WRPIN with D data of %1_11011_0" | Hardware Manual: "configure them each via WRPIN" | Bench: both procedures give the same start in all 15 compared fields (EF-238). Both are right |
| P7 | XORO32: "XORO32 improved" (no algorithm named) | Instruction spreadsheet, PASM2 Manual, Datasheet: "xoroshiro32+" | Bench: 128 of 128 values fit xoroshiro32++ [13,5,10,9]; the "+" [14,2,7] form fits none (EF-168). If the update names the algorithm, it is ++ |

---

## Part 6: claims from your agent's findings package that touch Silicon Doc text, not yet proven

Your agent's package (2026-11) includes claims that would change Silicon Doc text. We treat an agent's
output as a lead, not as evidence, and we have not yet proven these. We list them so that the update
does not take them up on the package's word alone, and so that you can tell us if the design already
answers them.

| Claim | Silicon Doc text it would change | Our status |
|---|---|---|
| The GETBRK CT bits are reversed | DEBUG INTERRUPT, the GETBRK CT rows (item 9) | The document is inconsistent with itself either way; bench planned |
| The scope filter tap counts are 70 / 47 / 30 | SMART PIN MODES, scope mode: "%00 = 68-tap Tukey filter", "%01 = 45-tap Tukey filter", "%1x = 28-tap Hann filter" | Not tested. The Hardware Manual agrees with the Silicon Doc's 68 / 45 / 28 |

The package's other 25 items describe behaviour the Silicon Doc does not state, or agree with it. We
are working through them on our own bench, and any that lead to Silicon Doc text will reach you the
same way.

---

## Part 7: two copies of the Silicon Doc differ

We hold two Google Docs exports of v35 under the same file name, of different sizes. Their text differs
at four places:

| Place | One copy | The other copy |
|---|---|---|
| `GETBRK D WZ` | "Z = 1 if no SKIP/SKIPF/EXECF/XBYTE pattern queued (D = 0) or **0** if pattern queued (D <> 0)" | "… or **1** if pattern queued (D <> 0)" |
| Smart-pin reset | carries the paragraph "Once a smart pin is configured via WRPIN and then started by making its DIR bit high, it can be reset at any time by making its DIR bit low. It does not lose its configuration…" | the paragraph is absent |
| PWM dither | "a maximum of only two adjacent 8-bit DAC levels are set for every 2…" | "a maximum of only two transitions occur for every 256 clocks" |
| Typo | "cog regis+ters:" | "cog registers:" |

The first copy's GETBRK WZ line is the meaningful one: in the other, Z = 1 in both cases. Please check
which text your master holds at these four places before the update is published.
