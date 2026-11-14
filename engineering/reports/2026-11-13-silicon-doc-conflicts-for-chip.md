# Silicon Doc: where the document contradicts itself

**For:** Chip Gracey · **From:** Stephen M Moraco, Iron Sheep Productions (P2 Knowledge Base) ·
**Date:** 2026-11-13

**Document covered:** *Parallax Propeller 2 Documentation, v35 (Rev B/C silicon)*. We read it from the
Google Docs export captured on 2026-08-26, whose title page carries the date 2021-05-18. Below it is
called "the Silicon Doc".

## How to read this

Each item is a place where one passage of the Silicon Doc contradicts another passage of the Silicon
Doc. Both sides of every item are in the document. You can check each one against your copy without
anything from us.

Each item gives:

- **Where:** the Silicon Doc section, plus a phrase you can search for in your copy.
- **The text:** quoted exactly.
- **It contradicts:** the other passage, also quoted exactly, with its section.
- **What would remove it:** the smallest change that resolves the contradiction. The wording of any
  change is yours. Where we do not know which side is right, the item asks.

The IDs in brackets (`E-`, `EF-`) are our own record numbers. Quote them back to us and we can produce
what we hold on the item.

A short note at the end covers E8, because your update could create a contradiction there.

## Summary

| # | Section | The two passages that disagree |
|---|---|---|
| 1 | Encoding key table | R bit "0 = relative, 1 = absolute" against BRANCH ADDRESSING "relative (R=1) or absolute (R=0)" |
| 2 | Instruction encoding list | LOCKREL printed `00L` against the LOCKS section's `LOCKREL {#}D {WC}` |
| 3 | EVENTS | "Also cleared on POLLQMT/WAITQMT/…" against "There's no 'WAITQMT'" |
| 4 | STREAMER, XZERO | ~1/3 given as `%5555_5555` against the SETXFRQ table's `$2AAA_AAAA+1` |
| 5 | STREAMER | "In every mode, the three %ppp bits in D[22:20]" against the four-pin block's %pppp in D[22:19] |
| 6 | RANDOM ACCESS INTERFACE | The `S/#/PTRx` list omits RDLUT and WRLUT, which the encoding list gives that operand |
| 7 | BOOT PROCESS | Fast boot on a P60 pull-up against Table 36, which uses a P59 pull-down |
| 8 | INSTRUCTION REPEATING / INTERRUPTS | "Interrupts will be ignored during REP looping" against "any pending interrupt is allowed to branch" |
| 9 | DEBUG INTERRUPT, GETBRK | The three CT rows are numbered in reverse of every other row and of the event list (asks) |
| 10 | HUB, PRNG seeding | Example uses `SETB`; the document's instruction list has BITH and no SETB |
| 11 | %11011 USB | Example uses `WXPN`; the document's instruction list has WXPIN |
| 12 | KNOWN SILICON BUGS | Your comment on this heading says the RDFAST bug belongs there; the section does not list it |

---

### 1. The encoding key's R bit is reversed

**Where:** COGS, the key table after *"When reading the "Encoding" column, the following table may help"*, row R. Search: *"20-bit Address field is relative to current PC"*.

**The text:**
> "0: 20-bit Address field is relative to current PC." / "1: 20-bit Address field is absolute."

**It contradicts BRANCH ADDRESSING:**
> "Their addresses can be either relative to the program counter (R=1) or absolute (R=0)"

The instruction spreadsheet and the assembler agree with BRANCH ADDRESSING.

**What would remove it:** swap the two legend lines. (E-026)

### 2. LOCKREL is printed `00L`

**Where:** the instruction encoding list near the end of the document. Search: *"LOCKREL D/#"*.

**The text:** `EEEE 1101011 00L DDDDDDDDD 000000111 LOCKREL D/# {WC}`

**It contradicts:**
- **LOCKS:** the syntax "LOCKREL {#}D {WC}" and the sentence "When LOCKREL is executed with WC, the C flag will indicate whether the lock is currently taken." A `00L` encoding has no C bit, so it cannot take WC.
- **The row's sibling in the same list:** `EEEE 1101011 C0L … LOCKTRY D/# {WC}`.

`00L` is the pattern of LOCKRET, which takes no WC. The instruction spreadsheet's LOCKREL row reads `C0L`.

**What would remove it:** `C0L`. (E-027)

### 3. WAITQMT is in a clearing list, and the same section says it does not exist

**Where:** EVENTS. Search: *"Also cleared on POLLQMT/WAITQMT/JQMT/JNQMT"*.

**The text:** "Also cleared on POLLQMT/WAITQMT/JQMT/JNQMT."

**It contradicts the same section:**
> "There's no 'WAITQMT' because the event could not happen while waiting."

**What would remove it:** drop WAITQMT from the clearing list. (E-024)

### 4. XZERO's ~1/3 example uses the wrong scale

**Where:** STREAMER, the XZERO paragraph. Search: *"imperfect fractions like"*.

**The text:** "due to imperfect fractions like %5555_5555 = ~1/3"

**It contradicts the same section** (SETXFRQ):
- "D/# expresses a fractional 0-to-1 multiplier for the system clock, which value must be multiplied by $8000_0000".
- The table row "1 / 3 $2AAA_AAAA+1".

On that scale `$5555_5555` is about 2/3. Also, the `%` prefix marks a binary literal, which `5555_5555`
cannot be.

**What would remove it:** `$2AAA_AAAA+1`. (E-032)

### 5. "In every mode, the three %ppp bits"

**Where:** STREAMER, pin-group selection. Search: *"In every mode, the three %ppp bits"*.

**The text:**
> "In every mode, the three %ppp bits in D[22:20] select the pin group, in 8-pin increments, which will
> be used as outputs or inputs, for up to 32-pin transfers. The selection wraps around"

**It contradicts the same section** (the four-pin input block):
> "The four-pin input block is selected by the %pppp bits in D/#[22:19], where %pppp*4 is the base pin."

The document's own reviewer comment [15] (2022-10-28) makes the same point.

**What would remove it:** limit "every mode" to the modes that use %ppp. (E-013)

### 6. The `S/#/PTRx` list omits RDLUT and WRLUT

**Where:** RANDOM ACCESS INTERFACE. Search: *"there are five ways to express a hub address"*.

**The text:**
> "In the case of the 'S/#/PTRx' operand used by RDBYTE, RDWORD, RDLONG, WRBYTE, WRWORD, WRLONG, and
> WMLONG, there are five ways to express a hub address"

**It contradicts the same document's encoding list,** which gives two more instructions that operand:
- `… RDLUT D,S/#/PTRx {WC/WZ/WCZ}`
- `… WRLUT D/#,S/#/PTRx`

The document's reviewer comments [21] and [22] (2024-10-01) propose the repair: "(or LUT address for
RDLUT/WRLUT)".

**What would remove it:** add the two instructions, with that note. (E-012)

### 7. Fast boot on a P60 pull-up

**Where:** BOOT PROCESS *(needs more editing)*, the booter steps. Search: *"If an external pull-up resistor is sensed on P60"*. The same wording appears in SERIAL LOADING PROTOCOL; search: *"with a pull-up resistor on P60"*.

**The text:**
- > "If an external pull-up resistor is sensed on P60 (SPI_CK):" … "Execute 'JMP #$000' to run the SPI program. Done."
- > "Unless preempted by a program in a SPI memory chip with a pull-up resistor on P60 (SPI_CK), the serial loader becomes active within 15ms of reset being released."

**It contradicts the same document's Table 36** (*Boot Pattern Set By Resistors*):
> "SPI flash only (fast boot), no serial window": P61 pull-up, P60 ignored, P59 pull-down.

The Hardware Manual's Boot Pattern table and the ROM booter (v33_01j) agree with Table 36. In the
booter, fast boot is decided by a pull-down on P59, and the P60 pull-up is read only to start an SD-card
boot.

**What would remove it:** rewrite the steps and the sentence to match Table 36. (E-029)

### 8. REP and interrupts: "ignored" or held until the block ends

**Where:**
- INSTRUCTION REPEATING. Search: *"Interrupts will be ignored during REP looping"*.
- INTERRUPTS. Search: *"REP must not be executing or active"*.

**The text (INSTRUCTION REPEATING):**
> "Any branch within the repeating instruction block will cancel REP activity. Interrupts will be
> ignored during REP looping."

**It contradicts INTERRUPTS:**
> "When an interrupt event occurs, certain conditions must be met during execution before the
> interrupt branch can happen: … REP must not be executing or active … Once these conditions are all
> met, any pending interrupt is allowed to branch …"

"Ignored" reads as lost. INTERRUPTS says the interrupt stays pending and branches once REP is done. On
our board the chip follows INTERRUPTS: an interrupt raised inside a REP block was taken just after the
block ended, not lost. (EF-157)

**What would remove it:** say in INSTRUCTION REPEATING that an interrupt is held off during REP looping
and taken after the block.

### 9. GETBRK: the CT rows are numbered in reverse

**Where:** DEBUG INTERRUPT, the `GETBRK D WC` listing, "D[15:00] = 16 event-trap flags". Search: *"D[03] = CT-passed-CT1"*.

**The text:**
> "D[03] = CT-passed-CT1
> D[02] = CT-passed-CT2
> D[01] = CT-passed-CT3"

**It contradicts:**
- **EVENTS,** the event list: "Event 1 = CT passed CT1 …", "Event 2 = CT passed CT2", "Event 3 = CT passed CT3".
- **INTERRUPTS,** the interrupt-source table: "1 CT-passed-CT1, established by ADDCT1", "2 CT-passed-CT2 …", "3 CT-passed-CT3 …".
- **Every other row of the same GETBRK list,** where bit n = event n:

  | Row | Event |
  |---|---|
  | D[00] = INT1, INT2 or INT3 occurred | 0 |
  | D[04] = SE1 | 4 |
  | D[08] = pin pattern match | 8 |
  | D[10] = streamer ready | 10 |
  | D[14] = attention | 14 |
  | D[15] = GETQX/GETQY without command | 15 |

  Only the three CT rows run the other way.

**What we know:** we have not yet tested which order the chip uses.

**The question:** is it D[01] = CT1, D[02] = CT2, D[03] = CT3, in line with the event numbers, or the
order printed?

### 10. The PRNG-seeding example uses SETB

**Where:** HUB, the "Seeding the Xoroshiro128** PRNG" example. Search: *"set the MSB of x to make a PRNG seed command"*.

**The text:** `SETB x,#31 'set the MSB of x to make a PRNG seed command`

**It contradicts the same document's instruction encoding list,** which has no SETB. Its bit-set
instruction is `EEEE 0100001 CZI DDDDDDDDD SSSSSSSSS BITH D,S/# {WCZ}`.

The assembler refuses `setb x,#31` and accepts `bith x,#31`.

**What would remove it:** `BITH x,#31`. (E-025)

### 11. `WXPN` in the USB baud example

**Where:** SMART PIN MODES, %11011 USB, the D.[13..0] paragraph. Search: *"you could do 'WXPN"*.

**The text:** "To use this baud rate and select 'host' mode and 'full-speed', you could do 'WXPN ##$C000 |
$2666,lowerpin'."

**It contradicts the same document's SMART PINS instruction list,** which has no WXPN. The instruction
is:
> "WXPIN D/#,S/# - Set smart pin S/# parameter X to D/#, ack pin"

An older copy of the document that we hold, and the Hardware Manual, read `'WXPIN ##$E666,lowerpin'`
here.

**What would remove it:** `WXPIN`.

### 12. KNOWN SILICON BUGS does not list the RDFAST bug

**Where:** KNOWN SILICON BUGS.

**The text:** the section has no RDFAST or FIFO entry.

**It contradicts the document's own comment thread on that heading:**
- Your comment of 2024-12-11 answers "Should add the RDFAST corruption bug here" with "Yes, but I can't explain it well…".
- Your comment of 2025-01-02 adds "Or just allow enough clock cycles before using the FIFO, like the instruction mode requires."

**What we know:** E7 in the errata file I sent you is a no-wait RDFAST bug. After a no-wait RDFAST, the
next hub instruction can complete early. Starting it at least 16 clocks later avoids it. Your mitigation
is consistent with E7. Whether E7 is the bug the thread means is your call. (E-015)

---

## A note on E8

This is not a contradiction in the document today. Your update could create one.

The DEBUG INTERRUPT section's BRK paragraph (search: *"Regardless of the execution condition, the BRK
instruction will trigger a debug interrupt"*) describes the false-condition BRK as designed:

> "Regardless of the execution condition, the BRK instruction will trigger a debug interrupt, if
> enabled. The execution condition only gates the writing of the 8-bit code"

E8 in the errata file I sent you describes the same behaviour as a silicon bug. If E8 goes into KNOWN
SILICON BUGS and this paragraph stays as it is, the document will call the same behaviour both designed
and a bug. One of the two should change with the other.
