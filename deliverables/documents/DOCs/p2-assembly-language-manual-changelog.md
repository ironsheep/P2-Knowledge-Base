# P2 Assembly Language Reference Manual - Changelog

## v3.1.13 (2026-12-30)

**Branch timing goes by the target, overlapped CORDIC results are read before the next arrives, and event, pin and lock behavior is stated in full.**

### Added

- **`BRK` and `GETBRK` bit tables**, and **`ALTI`** field, step and mask tables
- **`SETSEn` event tables** and the operator precedence levels (§2.9.2)
- **Out-of-range branches** (`DJZ`, the J entries, `TJF`): `#Label` reaches -256 to +255 instructions, with a form for farther targets
- **Backward `##Label` branches** from cog or LUT code miss their target; the same entries say so
- **Label scope** (§2.10): global labels are visible throughout the file, and a DAT block's end does not close a local scope
- **Serial send and receive example** (§2.10.2), with local labels reused in two routines
- **Data shared between cogs** (§1.4.1, `ALIGNL`): a byte needs no alignment, a word needs `ALIGNW`, a long needs `ALIGNL`
- **Hub accesses that cross a long** are not atomic: another cog can read the value half old and half new
- **`IF_0000` to `IF_1111`** in Appendix B
- **`SETXFRQ`** frequency formula, range and example
- **`SETLUTS`** limits: when it takes effect, what `COGINIT` resets, and use beside a Spin2 cog
- **`X_ALT_ON`** (Appendix G): the streamer modes it belongs with
- **CORDIC batches** (§5.1.4, §5.1.6): a fill, steady and drain routine, and a rotation in batches of seven
- **Smart pins in DIRx, DRVx and FLTx**: DIR low holds a smart pin in reset, and the output enable is in `WRPIN`
- **Shared smart pins**: cogs that write or acknowledge one smart pin do so at different times
- **Rev C notes** on hub stack instructions after a no-wait `RDFAST`, and on ADC switching in the DAC smart pin modes (Appendix F)
- **21 Spin2 names in Appendix H**, with the language version that reserves each

### Changed

- **Taken-branch timing** goes by the target throughout: 4 clocks to cog or LUT, 13 to 20 to hub; Appendix A carries both figures
- **CORDIC results are not queued** (Chapters 4 and 5, `GETQX`, `GETQY`): a result not read before the next arrives is overwritten
- **Interrupt protection for CORDIC** (§5.1.8) is for overlapped commands, or an interrupt routine that uses the CORDIC
- **The boot sequence** (§5.7) follows the ROM: P59 first, then flash, SD card and the serial window
- **`ORG` limits**: a bare `ORG` stops at `$1F8` and `ORG 0` at `$200`; give a limit to protect the special registers
- **Hub access waits** are up to seven clocks with the FIFO idle; the hub timing figures show the same
- **A hub-reading loop** settles at 17 clocks a pass (§4.6.1)
- **CORDIC operands and results**: limits for X and Y, angle direction, and a tolerance for the last bits
- **`REP` and `SKIP`** count an instruction with a `##` operand as two; `SKIPF` inside `REP` has its own count rule
- **The Q register** (Special Registers): what changes it, and each instruction that uses it
- **Clock setup** (`HUBSET`, `ASMCLK`, §5.8): requirements for each source; a DEBUG build needs a crystal or external clock
- **Timeout examples** (Special Registers) compare the count with `CMPM`
- **Flag-effect table** (Appendix C) counts every instruction

### Fixed

- **Counter events** (POLLx, WAITx, Jx) read as set until `ADDCTn` gives a new target
- **Pattern and streamer events**: a pattern event needs the condition to *become* true; XMT is set when an `XCONT` or `XZERO` is taken
- **Conditions**: every instruction except `NOP` takes one, and `_RET_` returns only when its instruction does not branch
- **`TRGINTn` and `NIXINTn`**: `STALLI` holds a triggered branch, and where `NIXINTn` does not stop one
- **`SETQ` before a pin instruction** must be immediately before it; only an `ALTx`, `AUGS` or `AUGD` may come between
- **`ALTx`** is not placed before an instruction with a `##` operand
- **`CALLD`, `RETIn`, `RESIn`, `RCR`, `LOCKREL`, `POLLx` and `WAITx` flags** (Appendix A)
- **`LOCKNEW` failure** shows only in C; **`LOCKREL`** by the holder always returns C = 0
- **`LOCKRET`** by any cog returns an allocated lock to the pool
- **`FBLOCK`, `RDFAST` and `WRFAST`**: a block count of 0 means no wrapping, and a wrapping block starts long-aligned
- **`CRCBIT` and `CRCNIB`** take the bit-reversed polynomial
- **`FGES` and `FLES`**: a negative limit needs `##`
- **`XORO32`** runs two steps of xoroshiro32++
- **`INCMOD`** ring-buffer example checks for a full buffer
- **Cog pairs** (Appendix E): `COGEXEC_NEW_PAIR` starts both cogs with the same code and parameters
- **`JMPREL`** counts from the next instruction; **`COGID`** and **`COGINIT`** flag and register behavior
- **`RDPIN` and `RQPIN`**: wait for IN; the value does not show that a reading arrived
- **`GETSCP`** reads one four-pin block, selected with `SETSCP`
- **DIR and OUT are combined across cogs**, and a pin changes three clocks after the instruction
- **`ORGF`** places data at a cog address; `ORG` alone loads nothing
- **Size words in data lines**: a size word inside a line applies to one value
- **`PI`** is a floating-point constant, not a CORDIC angle; the `NEGX`, `POSX`, `TRUE` and `FALSE` examples assemble as meant
- **PWM, audio and ADC setups** (Appendices F and G), with example pins that are free on the 32 MB P2 Edge
- **Hub memory figure** (Chapter 1): the clock settings are at `$40` and `$44`, and a Spin2 program starts at about `$1890`
- **`WAITX` delays of 511 clocks or less** use `#`, not `##`, which adds two clocks (§4.5.1 and the WS2812 example)
- **`CALL`** in Appendix A shows the register form, with its flags
- **`RDLUT`** also reaches all 512 LUT longs with a `##` address
- **Instruction categories**: each entry, the category page and Appendix C agree; `ASMCLK` is listed in both
- **Pointers to other sections**, table column names and descriptions of Part II match the manual's contents
- **Condition aliases** (Chapters 2 and 3, Appendices B and H): `CMPS` or `CMP` decides signed or unsigned, not the alias
- **Step and item lists** (Chapters 4 to 6, `CRCBIT`, `HUBSET`, `SKIPF`, `WRPIN`, directives) print one item to a line
- **Ordinary words** such as "call", "push", "skip" and "debug" print in lower case in sentences; instruction names stay in capitals
- **`debug[N]()`** prints in full (§5.8.6, `DEBUG_MASK`)
- **`<<`, `--PTRA`, `--PTRB` and the `\` prefix** print as typed in running text
- **Figure captions** give each figure's number once
- **Page layout**: a label stays with the text or listing it introduces, and the Appendix F columns stand apart

### Removed

- **Interrupt-enabled timing rows** for hub reads, `RDFAST`, `RETA` and `RETB`

## v3.1.12 (2026-11-05)

**`FVAR` and `FVARS` are documented, with the full byte format of `RFVAR` and `RFVARS`.**

### Added

- **`FVAR` and `FVARS`**: a new directive section with valid ranges, the byte layout, worked bytes and pitfalls; `RFVAR` and `RFVARS` link to it

### Fixed

- **Variable-length values** (Chapter 4): a 4-byte value holds 29 bits, because the fourth byte carries all 8 of its bits
- **`DEBUG_DISABLE`** (Appendix E): disables the DEBUG statements in the file or object that defines it
- **`BYTEFIT` and `WORDFIT`** (Appendix H): declare data with compile-time range validation
- **`REP` and interrupts** (Chapters 1 and 5, `REP`): a `REP` block is shielded from interrupts, including non-stallable debug interrupts, and a pending interrupt branches once `REP` is no longer active and the other branch conditions are met
- **Hub addresses** (§2.7.1, §2.10, directives, Appendix E): `##hubsymbol` and `##@hubsymbol` are for a PASM-only file; in a Spin2 object, pass the address in with `@`, through PTRA; `@@x` is a Spin2-method operator
- **`STALLI` and `ALLOWI`** (Chapter 5, both entries): stall and allow INT1, INT2 and INT3 interrupt branches; interrupt branches are allowed by default
- **Selectable events** (Chapter 5): `SETSEn` selects a LUT read or write, a hub lock change or an INA/INB pin bit
- **Event branches** (Chapter 5): every event has a Jxxx/JNxxx branch, and every event except 15 has a WAITxxx
- **Protecting a CORDIC sequence** (Chapter 5, `REP`, the CORDIC pages): the `REP` pattern is stated for PASM2 code with interrupts enabled
- **Instruction names** stay whole at a line end, so a name never reads as if it had a hyphen

## v3.1.11 (2026-10-05)

**Every explanation, register, directive and appendix is checked against Parallax's documentation, and Rev C silicon notes mark each silicon trap where you meet it.**

### Added

- **Rev C silicon notes** state how the current silicon behaves, at the instruction concerned; Appendix J's Silicon Notes section lists them all
- **`GETCT WC`'s upper half lags** in a cog whose group of four ran no cog at a counter wrap; keep one cog per group running
- **`DEBUG_TIMESTAMP` stamps early** from a cog in such a group, so its messages print out of time order
- **`GETXACC` clears only during a Goertzel burst**, and a burst's last term lands in the next: read before and after, and subtract
- **After a no-wait `RDFAST`, start no hub instruction for 16 clocks** — stated at `RDFAST`, `SETQ` and every hub read and write
- **`BRK` explains that its condition gates only the code**, with the opposite-condition `SKIP #1` form that makes a break conditional
- **`QDIV` and `QFRAC` state what a divide by zero returns**, and `QFRAC` that its quotient is a fraction of 2^32^
- **`HUBSET` documents all five of its modes**, and the clock-switching procedure that avoids a PLL glitch
- **Every `J` event branch states that the event flag is cleared whether or not it jumps**

### Changed

- **The 64-bit `GETCT` example reads the upper half first**, with `GETCT WC`, then the lower half, the pairing that gets the full counter
- **Chapter 4 allows 5 ms for a crystal and 10 ms for crystal plus PLL**, as `HUBSET` does
- **`HUBSET` with D[31] set seeds the random-number generator**; `HUBSET ##$1000_0000` is a hard reset; the PLL example keeps the VCO at 100–200 MHz
- **The hardware stack is eight levels deep**: `PUSH` adds a new top entry, and `PUSH`/`POP` must balance before `RET`
- **`REP` counts 0–511 instructions in every form**; only the repeat count extends with `##` or a register, and `@label` counts the body exactly
- **`ORG` with an address below `$200` defaults its limit to `$1F8`**
- **`JQMT`, `JXMT`, `JXRL`, `JXFI` and `JINT` give each event's exact trigger**; `SETSE` covers pin, LUT and lock events; `SETPAT` reads C and Z
- **A block transfer whose `SETQ` is separated from it steps the pointer by its own expression** (+4 for `ptra++`); keep the two adjacent
- **An immediate `ALTx` that takes a pending `AUGS` moves its own D register** by the augment's bits 17:9, while its base is kept
- **These explanations now read as Parallax documents them**:
  - `RESIx`, `RET` pairing, `RFVAR` length, `RDPIN`'s one-`NOP` settle
  - `SAR` for signed values, `SKIPF` cancel cases, `WRFAST` waiting, `XCONT` from idle
  - the streamer's S operand, `WXPIN`/`WYPIN` roles, `WAITX` flags
  - `COGATN`'s 16-bit mask, `GETRND`'s shared generator, `LOCKREL`, `NIXINT`, `MUXQ`
  - `MIXPIX`'s formula, `QMUL` unsigned, `EXECF` as a jump, `IRETn` holding C and Z
- **Directives** state the `ORGH` range for PASM-only programs, `DITTO`'s no-labels rule, the `FIT` limit labels and a working inline-PASM toggle
- **Appendix H counts 864 reserved words**, adding `FIELD`, `SIZEOF`, `GRAY` and the cooperative-tasking symbols
- **Appendix H describes `PI`, `HUBEXEC` and `DITTO`**, and that a program uses a `DEBUG_*` configuration name by declaring it in `CON`
- **The Appendix E `DEBUG_COGS`, `DEBUG_TIMESTAMP`, `DEBUG_MAIN` and `DEBUG_COGINIT` examples are complete Spin2 programs**, and the Chapter 2 and 3 examples assemble
- **Appendix A gives the original base bit as the C and Z result** in every `DIRx`, `DRVx`, `FLTx` and `OUTx` row
- **Hub accesses that cross a hub long take one more clock** — stated for `RDLONG`, `RDWORD`, `WRLONG`, `WRWORD`, `WMLONG`, `PUSHx`, `POPx`, `CALLA`/`CALLB` and `RETA`/`RETB`
- **`COGSTOP` selects its cog by `D[3:0]`**; `COGID` with `WC` and `COGBRK` read the cog number from `Dest[2:0]`
- **Condition tests are written with `==`** throughout, distinct from `=` for a value received

### Removed

- **`IF_RET`** as a spelling of `_RET_` in Appendix B — it assembles as a label
- **References to the `SETRAND` and `WAITQMT` instructions**, which the silicon does not have

## v3.1.10 (2026-09-22)

**A counter event fires once the counter has passed its target, the interrupt levels run in the silicon's order, and the Q register is told apart from the CORDIC results.**

### Added

- **The streamer pin base is aligned to the mode's pin width**: the base and the group select share `D[22:17]`, overlapping the mode template, so a misaligned base composed with `+` carries into the mode field and composed with `|` vanishes. Measured on P2 silicon
- **A streamer count of `$FFFF` runs perpetually** without decrementing, making `$FFFE` the largest terminating count — in Appendix G and in the `XINIT` entry, which carries the count field
- **Inline PASM under the Spin2 interpreter may use five of the eight hardware stack levels**, stated with the stack's depth in the glossary
- **Appendix A carries the C Effect on the `BIT`, `DIR`, `DRV`, `FLT` and `OUT` families**, where both flags receive the same value, and names the write target on the `DIR`, `DRV` and `FLT` rows
- **Appendix A names what `CALL`, `CALLA`, `CALLB`, `CALLD`, `LOC`, `AUGS`, `AUGD` and `AKPIN` write**, and gives `CALLA`, `CALLB` and the four `TJ` forms their hub-exec timing beside their cog-exec timing
- **The condition table carries `IF_RET`** as the second spelling of `_RET_`
- The addressing-modes chapter reads the `SETQ2` block form the way the LUT page does, naming the first LUT long as `0`

### Changed

- **A CT event fires once the System Counter has *passed* its target**, not on the cycle where the two are equal: the flag is set whenever the MSB of (CT − CTn) is 0. A deadline in the recent past fires at once, and one more than 2^31 clocks ahead reads as already passed — at `ADDCT1/2/3`, at `JCT/JNCT`, in the categorical index, in the timing chapter and on the CT register page
- **`INT1` is the highest of the three program-visible interrupts and `INT3` the lowest**, with the debug interrupt a hidden fourth, `INT0`, taking priority over all three
- **The Q register and the CORDIC results are separate mechanisms.** Q is written by `SETQ`/`SETQ2` to modify the instruction that follows and is write-only from the cog; the CORDIC's results live in the solver's own pipeline, arrive 55 clocks after the command, and are read by `GETQX`/`GETQY`, which stall until they do. A read with no result available and none in progress returns in two clocks and raises `QMT`
- **A selected smart pin mode makes DIR an active-low reset** rather than an output enable: the pin is configured with `WRPIN`/`WXPIN`/`WYPIN` while DIR is low and started by raising it, and that pin's `IN` bit becomes a completion or event flag. `INA`/`INB` read the actual pin state on pins with no mode selected
- **`PA` and `PB` receive an address** from `CALLD`'s return form, from `CALLPA`/`CALLPB` and from `LOC` — in the register-layout figure as well as the prose beneath it
- **The PC's value selects the execution domain** — `$00000`–`$001FF` fetches from cog register RAM, `$00200`–`$003FF` from lookup RAM, `$00400` and above from hub RAM — and it increments by 1 in cog-exec and LUT-exec, by 4 in hub-exec
- **`LOC` is a branch instruction**, in the categories chapter and the categorical index
- **`XZERO` buffers a new streamer command and clears the NCO phase accumulator**, which is what holds line-to-line timing identical when the NCO fraction is inexact
- **`RF` in the streamer constant names is *Read FIFO***, and the streamer mode table is built on the eight mode families the silicon documentation defines
- **`WYPIN` sets a PWM mode's output value — the duty**; the period and frame count come from `WXPIN`
- **`AUGS`/`AUGD` attach to the next instruction supplying a matching immediate operand** and survive the instructions between; the hazard the silicon documentation records is an intervening `ALTx` with an immediate `#S`, which uses the augment without cancelling it
- **A taken branch costs at least four clocks**, cog RAM access two, and hub execution runs to `$FFFFF`
- **A smart pin holds one mode at a time**, so asynchronous serial transmit and receive are separate modes and a UART takes two pins
- **`LOCKTRY` fails on an unallocated lock as well as a held one**, so a spin-wait on a number `LOCKNEW` never issued loops forever; only the holding cog can `LOCKREL`, any cog may `LOCKRET`, and lock 15 is held by a DEBUG build
- **Stopping a cog releases its lock and leaves the number allocated** — ownership ends when the cog goes inactive, allocation only at `LOCKRET` — at `COGSTOP`, in the execution model and in the lock section
- **`DEBUG_COGS` is the per-cog debug interrupt enable**: a cog outside the mask does not take the interrupt
- **The FIFO cannot be outrun by reads** — the silicon guarantees no underflow — and a `SETQ` block moves one long per clock while the hub FIFO is not contending for the same slice
- **Elapsed-time subtraction is correct below 2^32 cycles**
- **The cog RAM map separates `$1F0`–`$1F7`**, the dual-purpose registers (`IJMP`/`IRET` 1–3, `PA`, `PB`), from `$1F8`–`$1FF`, the special-purpose ones, and `ORG` takes an address of `$000`–`$3FF`
- **Appendix H counts 859 reserved words** across PASM2 and Spin2, 1,053 including the `P_*`/`X_*` hardware constants, and lists `POLLCT` with the Spin2 System and I/O methods
- **Appendix A prints the data bits of `AUGD`, `AUGS`, `LOC`, `GETNIB`, `ROLNIB` and `SETNIB`**, allows WZ on `MUL`, `MULS`, `SCA` and `SCAS`, and carries clean `SUMC`/`SUMNC`/`SUMNZ`/`SUMZ`, `INCMOD`, `RCR`, `GETCT` and `POLLXRL` cells
- **The WC-only list agrees with the table beneath it**, and names `GETCT` as the exception, since its WC selects which half of the counter is returned rather than reporting a result
- **The examples assemble**: the smart-pin ADC example starts its pin with `DIRH`, the `DAT` examples take their labels from names the compiler does not reserve, and the XBYTE `SETQ`/`SETQ2` example uses LUT bases inside the LUT's address range
- The About-this-manual paragraph states what was verified against which source

## v3.1.8 (2026-09-10)

**Every clock figure, flag effect and special-register role names what it actually is**, and the smart-pin section says how a pull is really made.

### Added

- **A drive-strength passage opens the smart-pin architecture section**: the high side and the low side each select one rung of the same eight-rung ladder, from a fast digital drive down to float
- **`P_HIGH_15K` with `DIR=1` and `OUT=1` is a 15 kΩ path to VIO** — a pull-up in every sense that matters to the circuit
- **A drive selection is a property of driving**: with DIR low the pin is a high-impedance input and the selection does nothing
- **The sixteen event sources carry their numbers**, 0 through 15, which are the codes `SETINT1/2/3` take
- **`SETINTx` code 0 means `<off>`**, the default on cog start, and is distinguished from event 0 ("an interrupt occurred"), which is pollable but not selectable as an interrupt source
- **`COGINIT` names `-1` as `NEWTASK`**, not a cog target: it arrives as `%11_1111` and starts an even/odd cog **pair**, so `COGEXEC_NEW` or `HUBEXEC_NEW` is what starts one free cog

### Changed

- **The P1/P2 comparison gives the PLL system clock as 180 MHz typical and 320 MHz maximum**, from the datasheet's AC Characteristics, and its footnote attributes 350 MHz to the Silicon Documentation as the VCO/1 overclock ceiling, where stability is application-dependent
- **External-clock mode keeps its two limits apart**: DC–200 MHz direct drive into XI, and the 320 MHz system clock the PLL produces from that input
- **`ADDS` and `ADDSX` state C as the true sign of the sum at full precision**, not `Result[31]`; the two diverge exactly on overflow, which is the condition `TJV` exists to detect
- **`GETBRK` requires a flag effect**, and the flag selects which of three different results is returned — the syntax line carries no braces
- **`PA` and `PB` name their roles** — CALLD-immediate return, `CALLPA`/`CALLPB` parameter, or `LOC` address — across the register reference and both appendices
- **The Appendix F open-drain example names the side each constant drives**: `P_HIGH_FLOAT | P_LOW_1K5` floats when OUT=1 and sinks through 1.5 kΩ when OUT=0, with the bus pull-up external, and it sets DIR so the drive selection acts

## v3.1.7 (2026-08-22)

**Every streamer constant reads the way its name is built**, and the examples carry the setup that makes them run.

### Added

- **The mode-constant decode rule opens Appendix G**: `_nP` is a pin count, `_kDACb` is k DAC channels of b bits each
- **`D[22:20]` selects the pin group**, in 8-pin increments, for transfers of up to 32 pins
- **`D[15:0]` holds the transfer count**, and `SETXFRQ` holds the data rate
- **The ADC sampling modes name their prerequisites**: `SETSCP` for the four-pin block, an ADC smart pin mode per pin
- **The DDS/Goertzel modes carry their block field**, `D[22:19]`, with the base pin at four times the block number
- **The streamer DAC example configures its pin**: `WRPIN` with a DAC mode and this cog's ID, then `DIRH`
- **Every Appendix G example enables its pins** with `DIRH` before streaming to them

### Changed

- **The mode tables state pins, DAC channels, and bits per channel** across the immediate, RDFAST and WRFAST families
- **`X_RFBYTE_RGBI8`**: a color in `P[7:5]` and an intensity in `P[4:0]`, giving eight colors at 32 levels each
- **`X_RFBYTE_LUMA8`**: luminance in the pixel byte, with the color selected by `S[2:0]`
- **The video modes** share one 32-bit output word carrying 24 bits of color
- **`X_PINS_ON` and `X_WRITE_ON`** are the two names of `D[23]`, read according to the mode's direction
- **`X_PINS_ON`** enables the streamer's contribution to a pin's output state; `DIRH` enables the pin to drive
- **The LUT modes**: the width figure is the lookup index size, and the LUT entry reaches the pins
- **§5.3.4** groups the streamer constant families as the hardware does, and points to Appendix G by name
- **The front matter names each appendix** as that appendix titles itself
- **The PDF carries its title, subject and author**, fed from a single source
- **The PDF carries machine-readable rights**: joint copyright and the CC BY-SA 4.0 grant
- **Cross-references render as links** throughout the manual

## v3.1.6 (2026-08-18)

**Keep hub access out of both CORDIC loops** — the shape measured clean on silicon.

### Added

- **The CORDIC interrupt fence opens the Q instruction section** and the CORDIC Coprocessor category, both pointing at `REP` for the pattern
- **A CORDIC command and its `GETQX`/`GETQY` 55 clocks later must not be split by an interrupt**; `REP` is the fence, and Spin2 needs none

### Changed

- **§5.1.6 CORDIC pipelining** issues and retrieves at the eight-clock slot cadence, hub traffic batched outside
- **The loop is register-only** (§5.1.6): block `RDLONG` in, a `REP` fill/steady/drain over a cog buffer with `ALTS`/`ALTD`, block `WRLONG` out
- **A hardware callout** (§5.1.6) carries the measured depths, the reason — throughput, not buffer depth — and the silent failure: wrong numbers
- **Powers of two are set as superscripts** (§5.1 CORDIC table, GETRND, RDLONG/`##count`, XORO32): `2^32^`, `2^128^` and `2^x^` read as exponents on the page

### Fixed

- **The bit-test syntax lines print one form per line** (TESTB, TESTBN, TESTP, TESTPN), each with its effect flags
- **Appendix G's ADC sampling constants print clear of their values**, every mode field readable beside its name
- **Long identifiers stay inside the text column** (GETBRK, Appendix H)

## v3.1.5 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this manual, including commercially, with attribution and under the same terms.


## v3.1.4 (2026-07-14)

**Hyphenated names print exactly as written**: compound terms and cross-references keep their authored spelling.

### Fixed
- Hyphenated compound terms read as written: `not-taken` branch timing, `1..4-byte` FIFO values.
- The cross-reference to the **P2 I/O & Smart Pins User Guide** carries that guide's exact name, so it resolves.

## v3.1.3 (2026-07-11)

**A silicon- and hardware-grounded accuracy pass**: instruction semantics, flag effects, and timing across the reference verified against the P2 documentation and real-hardware measurement.

### Changed
- Instruction behavior and flag effects read as the silicon defines them, including the AUGS/AUGD augment surviving intervening instructions before its `#` immediate, and the TEST, interrupt-priority, COGINIT, and QEXP semantics.
- Timing reflects measured behavior: bracketing code with two GETCT reads carries a fixed 2-clock overhead, hardware-confirmed on real P2 silicon.

## v3.1.2 (2026-07-04)

**Event-wait timeout documentation**: the event-waiting instructions document how a preceding SETQ arms a hardware timeout, hardware-verified on P2 silicon.

### Changed
- The event-wait instructions (WAITSE1–WAITSE4, WAITCT1–WAITCT3, WAITPAT, WAITATN, and the WAITxxx event family) document the SETQ-armed timeout: a System-Counter target loaded into SETQ immediately before the wait bounds it, so a single instruction stalls on its event or the deadline, whichever comes first, with C/Z reporting which. With no preceding SETQ the wait carries no timeout, and its WC/WZ/WCZ form clears both flags as a one-instruction flag-clear.
- The affected `Operation:` lines carry the timeout condition (`C/Z = timeout`, with the prior SETQ supplying the System-Counter deadline).

## v3.1.1 (2026-06-29)

**Execution-model and instruction-reference refinements**: a clearer cog/LUT/hub model and the streamer's role in Chapter 1, better guidance on reading an instruction entry, and an uppercase style for mnemonics in prose.

### Added
- §1.4.4 "Moving Hub Data: the Cog and the Streamer", cog-driven hub access (RDLONG/WRLONG, with SETQ for fast bursts) alongside each cog's own streamer, a close cousin of a DMA channel that moves data on its own at a set rate. A REP block of transfers is interrupt-atomic.
- REP reference (Part II): a REP block is interrupt-atomic, uninterruptible for its duration, including debug interrupts, the blocking counterpart to the streamer's autonomous transfer.
- §2.8.3 (reading an entry): explains the conditional `Operation:` line, exact pseudocode carried when an instruction's behavior is not obvious from its description, illustrated with ADDX.
- CMP carries an `Operation:` line (`C = borrow of (D - S); Z = (D == S)`), matching its CMPS / CMPX / CMPSX / CMPR / CMPM compare-family siblings.

### Changed
- §1.6 Execution Modes presents cog and LUT execution as one contiguous 1024-long fast space, identical two-clock timing, the program counter rolling from cog RAM into LUT RAM ($1FF to $200) at no cost, in a single "Cog and LUT Execution" section, with hub execution as the performance boundary where instructions stream through the FIFO and a branch to hub costs at least 13 clocks. REP repeats a cog/LUT block with no per-iteration branch.
- Instruction mnemonics in prose are set in uppercase, marking them as code tokens.

## v3.1.0 (2026-06-25)

**Instruction-reference accuracy and presentation pass**: a content re-audit against the Knowledge Base alongside a voicing, layout, and typography refresh.

### Changed
- Refreshed typography for a cleaner, more consistent look across the manual.
- Each instruction entry reads as a single unit, its syntax flowing directly into Operation and Result.
- 206 instruction entries carry a concise `Operation:` line summarizing the instruction's effect.
- Faster-instruction and related-instruction cross-references (e.g. SCA/SCAS, FLE/FGE) make lower-cycle alternatives discoverable from each entry.
- Smart-pin setup (WRPIN): the sequence enables the pin (DIRH) before writing the Y parameter (WYPIN), the ordering correct for every mode and required by the trigger and serial modes.
- Appendix F: configuration-word field labels follow the Silicon Doc, `M` for bits 20–8, `S` for the 5-bit operating-mode selector.

### Fixed
- Signed add/subtract flag semantics: ADDS, ADDSX, SUBS, SUBSX, and the SUM family document C as carrying the correct sign of the result.
- GETBRK: WC/WZ/WCZ return cog status, skip-and-execution state, and the queued 32-bit skip pattern respectively; a flag effect is required.
- Program Counter: reading the return address uses the supported CALLD idiom.
- Random number generator documented as a hardware pseudo-random generator (Xoroshiro128\*\*), true-random seeded at startup.
- PTRx updating-index range is -16 to +16; RDFAST maximum block size, CRCBIT bit order, the SCAS and RDLONG flag-effect cells, and the ANDZ bit-test example are all documented accurately.
- Operation-line notation uses ASCII throughout for reliable rendering.

## v3.0.0 (2026-06-10)

**Full content re-audit on the shared presentation platform**: every checkable claim re-verified against the current P2 Knowledge Base, with figures, tables, and code rendered on the common manual platform.

### Part I: Architectural Foundation

- Timing, flag effects, and addressing across Chapters 2–6 verified against the Knowledge Base
- §4.2.3: the Clocks-column notation covers the cog / hub-exec split and the taken-branch refill cost
- §4.6.1: the hub-aligned loop example documents its steady-state period of 24 cycles (3× the 8-cycle hub window)

### Part II: Instruction Reference

- Encodings, semantics, flag effects, and timing ranges verified against the Knowledge Base across every instruction chapter
- Hub-access and branch instructions carry both cog and hub-exec timing ranges

### Part III: Appendices

- Appendix G: X_DACS streamer constants document per-channel DAC routing
- Appendix H: reserved-word listings and category counts are internally consistent
- Encoding and reference tables size columns to content and repeat their headers across page breaks; long code blocks carry continuation markers
- Figures and tables are numbered with captions, with Lists of Figures and Tables

### Throughout

- Code examples fit within the code box
- Licensed under CC BY-NC-ND 4.0

---

## v2.3.0 (2026-05-22)

**Periodic release**: Hub-exec timing accuracy across timing tables and prose, ALTx cross-mode compatibility documented, inline-PASM-with-multitasking gap closed, and seven code-example fixes.

### Critical Fix

- END (Inline PASM) section: multitasking taskptr table ($100..$11F) overlap with the inline-PASM code area documented
- END section: variable limits (16 longs at $1E0..$1EF) and code limits (288 longs from ORG) distinguished

### Enhanced Accuracy

- WRLONG, WRBYTE, WRWORD: timing rows show both cog/LUT and hub-exec ranges
- RET, JMP, JMPREL: timing rows show both cog and hub-exec ranges
- All conditional branches (J*, DJ*, TJ*, IJ*): timing rows show `2 or 4 / 2 or 13-20`
- Conditional Jump Timing Convention subsection opens each instruction chapter that contains branches
- REP: hub-exec section explains the 13+ clock per-iteration cost from the hidden return-jump
- §6.6 ALTx Modified Addressing: Hub-Exec Compatibility note confirms all 11 ALTx variants operate identically in cog-exec and hub-exec

### Code Examples

- MUXQ comparison uses the canonical `mov temp, source` then `and temp, mask` two-instruction pattern
- Special-registers PTRB example uses `wval` as the register name (avoids WORD directive collision)
- Appendix E constants: POSX, NEGX, PI references use `##` augmented-immediate prefix
- Appendix E constants: P2 native mnemonics `fles` and `fges` replace the P1-only `mins` and `maxs`

### Cross-Reference Integrity

- Per-variant anchors for seven four-variant grouped instructions (BITC, FLTC, MUXC, NEGC, OUTC, SUMC, WRC) resolve in PDF output

### Documentation

- Front-matter P1-vs-P2 table shows ~380 documented instructions
- README and creation-guide reflect actual structure (6 chapters Part I, 15 directives, 10 appendices A–J)

---

## v2.2.0 (2026-01-30)

**Code Example Accuracy Release** - Compiler-verified code examples throughout.

### Enhanced Accuracy

- AUGS/AUGD examples: Values correctly demonstrate 9-bit S-field limits
- Constant definitions: Valid CON block syntax throughout
- Operator tables: Corrected character rendering

### Code Verification

- 348 code examples audited with pnut-ts v1.51.7
- Inline PASM examples: Correctly tagged as Spin2

---

## v2.1.0 (2026-01-27)

**Community Feedback Release** - Corrections and expansions based on user review.

### New Content

- "For P1 Developers": P1 vs P2 instruction format comparison table
- "New in P2" features: Digital Video (HDMI/DVI), FIFO hardware, Debug Interrupt
- Section 1.6: Three execution modes documented (COG, LUT, Hub) with PC ranges
- ALT instructions: Pipeline modification coverage (ALTS, ALTD, ALTR, ALTB, ALTI)
- SETQ2: LUT burst transfer documentation added
- HUBSET: Spin2 CON block context note

### Enhanced Accuracy

- Clock specification: 180 MHz nominal; 320 MHz max (per P2 Datasheet)
- LUT timing: RDLUT 3 cycles, WRLUT 2 cycles
- Hub access: Rewritten for P2 slice architecture

### Cross-References

- Part II encoding tables: Added Chapter 2 reference note
- Condition codes: Clarified alias terminology with section reference

---

## v2.0.0 (2026-01-23)

**P1 Migration & Technical Depth Release**

### New Content

- "For P1 Developers" section with P1-to-P2 specification comparison
- CORDIC interrupt protection patterns (Chapter 5, Section 5.1.8)
- REP instruction: extended counts (## prefix), interrupt shielding, memory constraints
- Paletted VGA example in LUT documentation
- Low hub address pitfall warning

### Enhanced Accuracy

- Timing values verified against silicon documentation
- REP and CORDIC hardware constraints documented

### Diagrams

- All diagrams now numbered for cross-referencing
- Hub Memory diagram updated
- Special Registers diagram relocated to Part II

---

## v1.4.0 (2025-12-22)

**Code Example & Effect Reference** - Corrected code examples; added effect support reference.

### Part I: Architectural Foundation

**Chapter 4 - Timing and Determinism:**
- Section 4.7.3: Corrected SUB syntax in profiling examples

### Part II: Instruction Reference

**Code Example Corrections:**
- Effect syntax: Corrected `wc wz` to `wcz` in multiple examples
- Addressing modes: Corrected `#` to `##` for 32-bit immediate values
- QROTATE example: Corrected to use SETQ for Y coordinate

### Part III: Appendices

**Appendix C - Categorical Instruction Index:**
- Added Effect Support Reference section
- Documents WCZ-only, WC-only, WZ-only, and extended effect instructions


## v1.3.0 (2025-12-21)

**Directives, Flags & Compiler Integration Release** - Expanded directive documentation, new Condition Code Reference appendix, flag effect corrections, Chapter 5 scope refinement.

### Part I: Architectural Foundation

**Chapter 1 - The P2 Execution Model:**
- Section 1.2.1: Condensed PR0-PR7 documentation to cross-reference (detailed documentation in Part II)
- Section 1.2.2: Removed duplicate diagram and table; added cross-references to Part II and Appendix C
- Section 1.2: Reduced redundancy
- Section 1.3.1: Added hub memory flexibility note (organization is application-defined)
- Section 1.4.1: Added LUT code execution note (executes code at same speed as COG RAM)
- Section 1.5: Added FIFO explanation for hub execution (distinct from egg-beater for data)
- Section 1.6.2: Corrected hub execution mechanism to FIFO hardware prefetch
- Section 1.6.2: Added FIFO limitation pitfall warning (RDFAST, WRFAST, streamer unavailable during Hub execution)
- Key Concepts: Added LUT execution mode; added FIFO limitation bullet

**Chapter 4 - Timing and Determinism:**
- Section 4.7: Corrected cycle counter description to 64-bit (Rev B/C silicon)
- Section 4.8.2: Corrected hub execution mechanism terminology

**Chapter 5 - Special Hardware Overview:**
- Section 5.6 XBYTE: Documentation condensed
- Section 5.7.3: Corrected boot pin post-boot statement (hardware remains attached; pins under user control)
- Section 5.8 DEBUG: Documentation condensed; detailed coverage expected in P2 Debug Window Manual
- Key Concepts: Condensed XBYTE and DEBUG bullets

**Chapter 2 - The Instruction Format:**
- Section 2.2.1: Simplified condition code table; IF_ALWAYS clarified; moved to Appendix B
- Section 2.2.2: Condensed _RET_ documentation with cross-reference to Appendix B
- Section 2.2.3: Renamed to "Comparison Condition Aliases"; clarified alias choice is stylistic

**Chapter 3 - Flags and Conditional Execution:**
- Section 3.3.3: Replaced condition table with summary; IF_ALWAYS clarified; cross-reference to Appendix B
- Section 3.3.4: Unified comparison alias documentation (Magnitude/Arithmetic terminology)
- Section 3.7.6: Corrected alias terminology in multi-long pattern summary
- Added Section 3.2.6 "Effect Availability" documenting effect permission categories and WCZ validation rules
- Added Section 3.4.4 "Move and Data Instructions" with flag behavior table for MOV, NEG, ABS, NOT, ENCOD, DECOD

### Part II: Directives

**New Documentation:**

- END: Added inline assembly termination directive (syntax, examples, restrictions)

**Enhanced Documentation:**
- ORG: Added `$` symbol explanation, COG/LUT memory regions table, auto-limit behavior, restrictions table
- ORGH: Added behavior by context, address constraints (Spin2 vs PASM-only), mode switching example, restrictions table
- ORGF: Added COG-mode-only restriction, restrictions table
- RES: Added RES 0 alias technique, key characteristics, RES vs LONG comparison table, restrictions table
- FIT: Added behavior by mode (COG vs Hub), common limit values table, additional examples

**Structural:**
- Directive count updated from 14 to 15
- Added "Inline Assembly Directives" category

### Part II: Instruction Reference

#### Encoding Table Corrections

**Signed Arithmetic C Flag:**
- ADDS, ADDSX, SUBS, SUBSX, CMPS: C flag wording clarified for signed operations

**Z Flag Notation Standardization:**
- Standardized comparison operators across all encoding tables: `Result = 0` → `result == 0`
- CMP family: `D = S` → `(D == S)` for clarity
- Extended results: `Z AND (Result = 0)` → `Z AND (result == 0)`

**Column Alignment Fixes:**
- CALL: Removed erroneous "K and PC" from C column; corrected table structure
- CALLD: Removed erroneous "Pxxx and PC" and "D and PC"; C flag corrected to `S[31]`

**Z Flag Structure Fixes:**
- MUL, MULS: Fixed table corruption from pipe character; now `(S == 0) OR (D == 0)`
- TEST, TESTN: Z flag standardized to `(D == 0)`, `((D & S) == 0)`, `((D & !S) == 0)`

#### Narrative Documentation Corrections

**C Flag WCZ Effect Documentation:**

DIR family:
- DIRH, DIRL: Added C flag behavior to WCZ explanation

DRV family:
- DRVC/DRVNC, DRVH, DRVL, DRVZ/DRVNZ: Added C flag behavior to WCZ explanation

OUT family:
- OUTH, OUTL, OUTNOT: Corrected WCZ explanation; C and Z both set to original output state

#### Terminology Standardization

**C Flag Terminology:**
- NEG, NEGC, NEGNC, NEGZ, NEGNZ: Standardized to "MSB of result"
- MUXC, MUXNC, MUXNZ, MUXZ, XOR: Standardized to "parity of result"

**Shift/Rotate Instructions:**
- RCL, RCR, ROL, ROR, SAL, SAR, SHL, SHR: Added footnote for S[4:0] = 0 edge case

**Limit Instructions:**
- FGE, FGES, FLE, FLES: Added footnote for "limit enforced" semantics

**Pin I/O Flag Descriptions:**
- OUT, FLT, DIR, DRV families: Standardized flag terminology with footnotes

**Miscellaneous:**
- XOR: Z flag standardized to "result == 0"
- ZEROX: C and Z flags standardized

#### Documentation Additions

- COGINIT: Added execution mode constants reference table (COGEXEC, HUBEXEC, and _NEW variants)
- MODCZ: Added modifier constants table (complements Appendix G)
- WAITATN: Added event flag re-trigger clarification
- WAITCT1/WAITCT2/WAITCT3: Added re-trigger clarification and counter comparison formula
- SCA, SCAS: Added interrupt shielding note
- FLT family: Added pipeline data-forwarding caveat (DIRx not forwarded; only OUTx forwarded)
- PTRA/PTRB: Code example comments trimmed
- GETCT: Corrected encoding table, code example, and WC effect description

### Part III: Appendices

**Appendix Restructuring:**
- Added new Appendix B: Condition Code Reference
- Renumbered subsequent appendices (B→C through I→J)
- Updated cross-references

**Appendix B - Condition Code Reference (NEW):**
- Complete 16-condition table with EEEE encodings and aliases
- IF_ALWAYS clarified (encoding used when no condition specified)
- Comparison aliases (Magnitude/Arithmetic terminology)
- Flag state aliases, logical aliases, commutative forms
- Complete _RET_ documentation with XBYTE patterns

**Appendix D - Predefined Constants (formerly Appendix C):**
- COGEXEC_NEW, COGEXEC_NEW_PAIR, HUBEXEC_NEW, HUBEXEC_NEW_PAIR: Expanded with encoding, usage examples

**Appendix E - Debug Configuration:**
- DEBUG_MAIN, DEBUG_COGINIT: Examples corrected

**Appendix H - Reserved Words (formerly Appendix G):**
- Comparison alias headers updated to Magnitude/Arithmetic terminology
- IF_ALWAYS clarified

---

## v1.2.0 (2025-12-13)

**Community Feedback Release** - Additional corrections from user review of v1.0.0.

### Part I: Architectural Foundation

- LUT Sharing: Corrected shared capacity from 1024 to 512 longs per cog
- DIRZ/DIRNZ example table: Fixed C, Result, and CZI column values
- ADD example table: Fixed column alignment
- IF_ prefix timing: Corrected from 1 cycle to 2 cycles (without WC/WZ/WCZ)
- MODC/MODZ/MODCZ: Clarified WC/WZ/WCZ requirement; register-only D operand

### Part II: Instruction Reference

**Encoding Table Corrections:**
- Systematic fix across 26 files (~380 rows): C, Z, Result columns realigned
- ALT instructions (11 total): C/Z/Result columns corrected; CZI bits are sub-opcode selectors, not flag controls
- ALTI syntax 2: Result column corrected (D, not ---)
- AUGD/AUGS: C column cleared (no flag effects)
- MODC/MODZ/MODCZ: Syntax corrected to show WC/WZ/WCZ as required

**Flag Effect Fixes:**
- FLT* instructions: C/Z flags corrected to "Original OUTx base bit"
- DIR* instructions (DIRH, DIRL, DIRNOT): Z flag added (C,Z = DIRx)
- DRV* instructions (DRVH, DRVL, DRVNOT): Z flag added (C,Z = DIRx* + OUTx)
- OUT* instructions (OUTH, OUTL, OUTNOT): C flag added (C,Z = Original OUTx base bit)
- LOCKREL: C flag added (LOCK status)
- WAITX: Timing corrected to 2 + Dest; added randomized delay documentation

### Directives

**Corrections:**
- BYTE, WORD, LONG, ALIGNL, ALIGNW: Removed incorrect auto-alignment statements
- BYTEFIT: Syntax corrected; range fixed to -$80 to $FF
- WORDFIT: Syntax corrected; range fixed to -$8000 to $FFFF
- FILE: Added filename requirements and search order documentation

**Rewrites:**
- DITTO: Complete rewrite (block-based replication with `$$` index, PNut v50+)

### Presentation

- Timing tables (RDBYTE, RDFAST, RDLONG, RDWORD): Fixed table rendering
- Cross-reference anchors: Fixed literal hypertarget commands in PDF output

---

## v1.1.0 (2025-12-12)

**Audit-Verified Release** - Comprehensive audit by Claude Opus 4.5 with 8 parallel agents verified ~19,600 lines across 41 files against authoritative sources (P2 Instructions v35 CSV, Silicon Documentation v35).

### Part II: Instruction Reference

#### Encoding Table Corrections

**Flag Effect Fixes:**
- ABS: Z flag corrected
- ADDCT1/ADDCT2/ADDCT3: C flag documentation added
- DECMOD: C flag wording aligned with CSV
- MUL/MULS: Z flag corrected to `(D = 0) OR (S = 0)`
- TEST: C/Z flags corrected to `Parity of (D & S)` and `(D & S) = 0`
- LOCKNEW: C flag column alignment corrected
- LOCKTRY: Verified correct (C flag for lock acquisition)

**Column Alignment Fixes:**
- BITC, BITNC, BITZ, BITNZ, BITH, BITL, BITNOT, BITRND: Encoding table columns realigned
- CMPM, CMPSUB, COGID, COGINIT: Encoding table columns realigned with footnotes
- OUTRND: Encoding table columns realigned

**Timing Documentation:**
- RDBYTE, RDWORD, RDLONG, RDFAST: Added 4-context timing tables (COG, Hub, COG+interrupts, Hub+interrupts)
- RETA, RETB: Added 4-context timing tables (COG: 11...18, Hub: 20...40, COG+int: 11...26, Hub+int: 20...70)

**Other Fixes:**
- AKPIN: Encoding corrected
- COGATN: Timing cycles added

### Part I: Architectural Foundation

- `_RET_` prefix: Clarified behavior and interaction with conditional execution
- Flag aliases: Documented C/NC, Z/NZ flag test aliases
- Conditional aliases: Complete IF_x condition code reference verified

### Part III: Appendices

#### Appendix A - Encoding Master Table
- **Instruction Encodings table**: Fixed multi-page rendering (was truncated to first page only). Table now spans all pages with repeating headers.
- CALLD: Opcode added (`1011001` with CZI effects) - was marked as `---`

#### Appendix B - Categorical Index
- **Arithmetic Operations table** (112 rows): Fixed multi-page rendering
- **Events and Timing table** (34 rows): Fixed multi-page rendering
- MUL: Z flag fixed (markdown table parsing issue with `|` character)
- MULS: Z flag fixed (same issue)
- TEST: C and Z flag effects corrected
- Instruction count clarified: "357 executable + 2 compiler directives"

#### Appendix G - Reserved Words
- Added missing DEBUG configuration symbols:
  - DEBUG_COGINIT, DEBUG_MAIN, DEBUG_MASK, DEBUG_DISABLE
  - DEBUG_PIN_TX, DEBUG_PIN_RX

#### Appendix H - Glossary
- Cross-reference verified correct (Appendix A for encoding tables)

### Verification Notes

**Sections Verified Excellent (Zero Issues Found):**
- Instructions E-J (74 instruction variants)
- Instructions P-Q (23 instructions)
- Instructions S-Z (105 instruction names, 121 variants)
- Appendices D-F (Constants)
- PR0-PR7 registers confirmed correct (software convention for Spin2/PASM2 interop)

**Sources Used for Verification:**
- P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv
- Silicon Documentation v35 (p2-documentation.txt)
- Parallax PASM2 Manual Draft (2022-11-01)
- Spin2 Language Manual v51a
- P2-Knowledge-Base YAML instruction definitions

### Presentation

- Code block colors aligned with IDE conventions (Propeller Tool, Spin Tools IDE):
  - PASM2 blocks: Green color family
  - Spin2 blocks: Blue color family
- Key Concepts boxes: Changed from blue to deep purple to distinguish from Spin2 code blocks
- Large tables (30+ rows): Now span multiple pages with repeating headers
- PDF navigation pane enabled (bookmarks sidebar opens automatically)

---

## v1.0.0 (2025-12-11)

Initial community review release.

- Complete instruction reference (380+ instruction variants)
- Full encoding tables with opcode patterns
- Comprehensive appendices (A-I)
- Categorical instruction index
- Reserved words reference (1,236+ identifiers)
