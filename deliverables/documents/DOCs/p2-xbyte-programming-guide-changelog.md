# P2 Interpreters & Emulators Guide - Changelog

## v1.1.3 (2026-12-31)

**What the engine really saves, how a compressed table is laid out, and what interrupts may do beside it.**

### Added

- **Whole loops compared** (§3.2, §9.2): 13 clocks in software against 8 under XBYTE, 5 saved on every bytecode
- **Compression group entries** (§11.3): where each one sits in LUT, worked through for a threshold of `%1010`
- **Rules for an interrupt routine** beside the engine, and what a `REP` fence does not cover (§9.4)
- **Calls and jumps in a skipped body** (§4.5): which calls suspend the pattern, and where a jump picks it up
- **`RDFAST` block wrap** and how soon the first `RFBYTE` may follow (§5.1)
- **How much LUT the engine needs** (§3.5): 256 longs at full size, 16 in the smallest mode, in a PASM2 cog of its own
- **A column map** on the shared `LDA`/`LDX`/`LDY` body (§16.3)
- **Front matter**: the P2 instruction table joins the sources, and the **Rev C** tag is explained

### Changed

- **The debug loop's landing pad** is 21 `NOP`s, enough for any leftover pattern, and the text names the table modes the loop covers (§13.3)
- **Guest interrupts** are remembered when they arrive with interrupts off (§17.2, §17.4)
- **Plainer wording** throughout: shorter lead-ins and fewer figures of speech, with the same facts; thirteen section headings now name their subject
- **Ordinary words** such as "call", "push" and "debug" print in lower case in sentences; instruction names stay in capitals
- **Instruction tables** (Chapter 20) give the encoding and the effect in one column
- **Page layout**: tables, lists and short listings stay with the sentence that introduces them
- **Web addresses** in Appendix C break near the text edge

### Fixed

- **`PB`** (§5.4, §12.3, §17.4) is fixed at dispatch; after reading operands, use **GETPTR** for the stream position
- **The F bit** (§9.3, §11.4) writes C and Z from the table index, which is not always the bytecode's low bits
- **SKIPF** (§4.2) charges 2 clocks when it skips the first instruction after it, and acts as **SKIP** in hub code
- **Starting the engine** (§10.1, §10.3) takes `_RET_ SETQ`; **SETQ2** belongs in a handler
- **A leftover `$1FF`** (§12.4, §15.6) restarts the engine at an ordinary `RET`
- **Bit 10 of a dispatch entry** (§4.5) is spare only in a loop you write yourself
- **The Z80 `ADD` example** (§8.5) takes its carry from bit 8
- **The FIFO** (§12.1, §12.3) belongs to the bytecode stream; a handler that disturbs it re-points it before returning
- **The F-bit example** (§11.4) names its register `stride`, which is not a reserved word
- **An interrupt taken before a handler's work** (§7.4) must return to that same guest instruction, at `PB` − 1
- **The guest survey** (§8.2, Appendix C): the working 6502 is on rung 2, the 68000 on rung 1, and the 8086 on both
- **The two 8086 emulators** (§7.2) are by one author
- **The dispatch loop in Appendix C.5** is five instructions
- **Two-stage dispatch** (§16.4) is the 65816 core's method, not the 68000's
- **Figure 9.1** braces clocks 2 to 7 as the 6-clock overhead
- **`RFWORD` and `RFLONG`** are in the encoding summary (Appendix B)
- **The mode operand** (§10.2) carries four choices: base, size, index form and flags
- **Waiting `RDFAST`** (Chapter 20, Appendix B) takes 10 to 17 clocks, plus any time an earlier `WRFAST` needs
- **`SETQ` block moves** (§3.6) do not use the FIFO, so they still work beside the engine
- **`JATN`** (§17.2) costs two clocks when nothing is waiting
- **After a hub call** (Appendix D), step `PB` past any operand bytes before you restart the stream
- **MIDI System Exclusive** (§19.6) is a block of many bytes, so its table is held with `SETQ`
- **The dedicated engine cog** (§14.4) loads its own LUT; `COGINIT` does not

## v1.1.2 (2026-11-05)

**The variable-length operand format, and the directives that emit it.**

### Added

- **Variable-length operands** (§5.3): the byte layout and ranges of `RFVAR` and `RFVARS`, and the `FVAR` and `FVARS` overrides that emit them

### Fixed

- **Two-byte branch offsets** (§15.4): `FVARS` emits them from a value the assembler already knows, and takes no label defined later in the file
- **Hub addresses** (§5.1): `##hubsymbol` and `##@hubsymbol` are for a PASM-only file; in a Spin2 object, pass the address in with `@`, through PTRA
- **Instruction names** stay whole at a line end, so a name never reads as if it had a hyphen

## v1.1.1 (2026-10-04)

**Absolute calls in shared bodies, what a skip costs, and a Rev C note on RDFAST.**

### Added

- **The absolute-`CALL` rule for skip bodies** (§4.5): where the next line may be skipped, write `call #\label`
- **A Rev C note on no-wait `RDFAST`** (§5.1): start no hub instruction for 16 clocks after it
- **PDF properties** carry the title, subtitle, author, copyright and license

### Fixed

- **The shared ALU body opens with `call #\pop_two`** (§4.4, §15.2, §15.5) and in the example library
- **Each instruction SKIP cancels costs 2 clocks** (§4.1, §20.1)
- **An unbalanced stack overflows without faulting** (§12.4, §15.6)
- **"skip pattern" prints as written** throughout, not as the `SKIP` instruction
- **The Parallax repository link in Appendix C** stays inside the page margin

## v1.1.0 (2026-08-19)

**Find your rung before you build** — a Part devoted to the dispatch decision, a second worked program between the smallest build and the hardest, and figures for the ideas the book turns on.

### Added

- **Part III, Choosing Your Rung**: the three decisions that select a dispatch strategy, and what each classic guest CPU costs
- **Chapter 15, Growing the VM**: eleven bytecodes — an ALU family on one shared body, variables, and a branch that re-points the stream
- **The column-map notation for shared handler bodies** (§4.4, §4.6): read a skip pattern off the body by eye instead of decoding binary
- **Three figures**: the dispatch ladder (§7.2), the three decisions (§7.5), and the two kinds of prefix (§18.1)
- **A navigation layer in the front matter**: an Intent Index by project, three reading paths, and the engine in brief on one page
- **The Index carries the reader's own vocabulary**: seventy entries pointing at chapters, sections, and the quick-reference card
- **Three complete programs in the example ZIP**: the minimal VM, the grown VM, and the display-list engine
- **`set_nz` is written out** (§16.3): four instructions, with the contract that the caller leaves the 8-bit result in `val`
- **Why a shared helper is safe inside a skip-built handler** (§16.3): the P2 suspends skipping for the duration of a `CALL`
- **`_RET_ CALL` never returns** (§16.3, hardware callout): `_RET_` returns only if the instruction did not branch, and `CALL` branches
- **Measured on P2 silicon**: an adjacent handler ran whose bytecode was never in the stream, and the program still finished
- **A dispatch entry can carry metadata** (§4.5): a working emulator packs each opcode's cycle count into bits [31:28]
- **Three places for per-instruction work under XBYTE** (§7.4): a family's shared tail, a gated call-out the skip pattern selects, and the cog's own interrupts
- **The complete community 6502** (§C.5): decimal mode, undocumented opcodes, cycle counting and single-step, standing on rung 2

### Changed

- **The subtitle names skip patterns first**: *Skip Patterns, Bytecode Dispatch, and the XBYTE Engine on the Propeller 2*
- **Seven Parts, ordered by the reader's decision**: the machinery, then the choice, then the engine, then the builds
- **The facts that carry the argument sit in the running text**, with callout boxes reserved for genuine asides
- **Per-symbol work is priced, not forbidden**: two conditions rule the engine out, and Chapter 17 prices the rest (§3.5, §13.4, §19.7)
- **Handlers end with an explicit `RET` after the call**, throughout the guide's examples
- **The `_RET_ CALL` callout names its examples** (§16.3): `set_nz` ending `_ret_ muxc`, and the `JMP abs` handler ending `_ret_ rdfast`
- **§13.1's `CALL`-depth discussion** states what the skip-suspension does *not* license, and points at §16.3
- **The immediate-load family** (§16.3) shows the shared-body idiom collapsing `LDA`/`LDX`/`LDY`
- **`_RET_`'s semantics are cited to Parallax**: the instruction table in *P2 Instructions v35 – Rev B/C Silicon*, row 410
- **Every example carries a header** naming its manual, version, and where in the book its code appears
- **The VM examples name their operands `x` and `y`**, leaving the letters free for the column map
- **Guests too large for hub live in an external memory subsystem you fetch from** (§7.3): the Edge module is a starting point
- **Appendix C states its scope** (§C): it lists the implementations located and read, not a census, and invites additions
- **Example source is plain ASCII throughout**, so the shipped `.spin2` files open identically in any editor

## v1.0.1 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this guide, including commercially, with attribution and under the same terms.


## v1.0.0 (2026-07-20): Initial release for community review

The P2 Interpreters & Emulators Guide: a guide to the Propeller 2's XBYTE
hardware bytecode engine, the skip family (SKIP/SKIPF/EXECF), the FIFO bytecode
stream, and LUT dispatch. It takes a reader from what the engine is and how it
dispatches each bytecode through to building on it: custom virtual machines,
and, where the engine fits the guest, CPU emulation, illustrated end to end.

Written in two registers, a warm teaching layer for the concepts and a precise
reference layer for the tables, encodings, and configuration bits, it
consolidates the P2 documentation, the knowledge base, and worked community code
into one source for readers building interpreters, custom VMs, or CPU emulators
on the P2.
