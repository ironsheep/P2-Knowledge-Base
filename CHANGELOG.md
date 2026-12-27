# Changelog

All notable changes to the P2 Knowledge Base project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

**Scope note:** Semver version numbers below track the knowledge base itself — YAML data, derived JSON, download-on-demand artifacts, and ingestion tooling. PDF manuals are independently versioned and tracked separately. See the **Manual Releases** index below.

---

## Manual Releases

PDF manuals, guides, and application notes ship independently from the repo's semver. Each carries its own version and its own changelog.

**The current version of every published document is listed in
[`deliverables/documents/README.md`](deliverables/documents/README.md)**, alongside its
download and its changelog. That index is the single source of truth for what is
published; per-document release history lives in the changelogs it links.

---

## [1.27.2] - 2026-12-26

**The WAITMS ceiling formula, ready to use as Spin2 code.**

### Changed

- **WAITMS**: the longest delay in milliseconds is `MULDIV64($8000_0000, 1000, CLKFREQ)`, at any clock frequency

## [1.27.1] - 2026-12-26

**Interrupt control, shared LUT with the streamer, CORDIC limits and the ADC in DAC pin modes, settled on silicon.**

### Added

- **NIXINT1 to NIXINT3**: run them between STALLI and ALLOWI, never as the last instruction before the branch or the last in a REP block
- **Stopping a CT interrupt**: SETINTx #0, one other instruction, then NIXINTx
- **CT1 interrupts**: a target already passed at RETI1 interrupts again after one instruction; set the next target ahead of CT with ADDCT1
- **WAITX and interrupts**: when a CT1 event arrives during a WAITX, the instruction after the WAITX runs before the ISR
- **Shared LUT and the streamer**: keep SETLUTS #0 in the LUT modes; a paired cog's write, to any LUT address, can make the streamer repeat a sample
- **ALTx and `##`**: do not write an ALTx before an instruction with a `##` operand; the ALTD, ALTS and ALTR pages give forms that work
- **JMPREL**: the count starts at the instruction after it, so 0 goes on, 1 skips one and -1 is the JMPREL itself
- **CORDIC results**: a QROTATE coordinate too large for a signed long wraps and its sign flips; the QVECTOR length is unsigned
- **Large integer constants**: `/`, `//` and `<` are signed; above $7FFF_FFFF use `+/`, `+//` and `+<`
- **Quick Bytes**: a search for "quick bytes" finds every article

### Changed

- **STALLI**: holds TRGINT1, TRGINT2 and TRGINT3 until ALLOWI
- **CORDIC input limit**: do not use $8000_0000 for X or Y in QROTATE, QVECTOR, ROTXY or XYPOL; it is taken as 0
- **ADC in the DAC smart pin modes**: use TT = %01; at %00 and %10 the ADC does not run, and %11 suits odd pins only
- **SINC2 sampling**: discard the first two reports, three at a 32-clock period, and two after the input changes
- **USB smart pins**: write states and bytes with WYPIN to both pins; a write to the lower pin alone leaves the upper pin's IN high
- **DRVx and FLTx**: a pin instruction for another pin may follow directly; an instruction using DIRA or DIRB as a register waits two instructions
- **Lock events**: the SETSE1, SETSE3 and SETSE4 examples take their lock from LOCKNEW
- **X_ALT_ON**: join it with `|`, never `+`
- **X_WRITE_ON**: turns on the automatic WFBYTE, WFWORD or WFLONG writes; execute WRFAST beforehand
- **Float overflow**: at run time the result is infinity when it rounds to exactly 2^128 and a NaN otherwise
- **Board, guide and application note pages**: carry their own facts, with no web links or catalog pointers
- **OBEX one-liners**: Optimized JPEG Decoder, NeoYume and MegaYume each say that they include PSRAM drivers

## [1.27.0] - 2026-12-25

**Firm answers for shared hub data, CORDIC loops, cog starts, locks, smart pins and streamer pins.**

### Added

- **Shared hub values**: a word or long crossing a hub long boundary can be read half old, half new; put ALIGNL before a shared LONG
- **Hub access timing**: `hub` gives a formula for the clocks a RDLONG or WRLONG takes after GETCT, by cog and slice
- **CORDIC accuracy**: multiply, divide and square root are exact; the other operations can be off in the last bits, so compare within a tolerance
- **CORDIC input limit**: do not use X = $8000_0000 in QROTATE or QVECTOR
- **SEUSSF and SEUSSR**: each page gives the full map of where all 32 bits land
- **HD Audio add-on**: the ADC codec answers at I2C address $10, the board carries the I2C pull-ups, and the power-up sequence is given
- **HD Audio DAC board**: never fit it on P56-P63, where it shorts the boot and serial lines
- **USB smart pins**: a sniffer pair decodes packets only when its D[14] equals the driver's
- **Pattern index**: lists 14 more application patterns

### Changed

- **CORDIC pipelining**: issue up to 7 commands 8 clocks apart with REP, then read them with a second REP; do not loop with DJNZ
- **Starting a named cog**: bit 31 of the result is not a success test; use `result & $F`, and COGCHK beforehand to see whether it was busy
- **LOCKCHK**: called by the cog that holds the lock, it releases the lock; keep ownership in a variable
- **REP and interrupts**: an interrupt event inside a REP block is held until the block ends; several triggers of one interrupt give one branch
- **SETQ block moves**: put SETQ or SETQ2 directly before the transfer; with an unrelated instruction between, one long is read
- **Erratum E7** (no-wait RDFAST): covers SETQ2 block reads too, and lists the hub instructions that are not affected
- **Erratum E6** (DAC smart pins): covers all three DAC modes; with TT = %00, OUT does not switch the ADC on, so set P_OE
- **Asynchronous transmit**: a WYPIN while a word is still waiting replaces that word
- **ADC bitstream capture**: in mode %11000 the period is Y mod 512, so 0 and 512 both give 512
- **OUT as a smart pin input**: the selector reads the pin's OUT bit only while its DIR is high
- **32-pin streamer modes**: lane n is pin (8 x %ppp + n) mod 64
- **WAITMS and WAITUS**: past $8000_0000 clocks the call does not wait the time asked; loop over shorter calls
- **DAT variables**: shared by the instances that use the same object image
- **Escape strings**: an unrecognized escape is kept verbatim, `\x00` does not compile, and DEBUG prints a string through `zstr_()`
- **Example pins**: pin examples name the board to check, because P40-P57 are PSRAM pins on the P2-EC32MB

## [1.26.0] - 2026-11-09

**Cog, hub and instruction behaviour measured on silicon, with four new reference pages and a key to the PASM2 encoding fields.**

### Added

- **Cog state**: `cog_state` lists each piece of cog state with what sets it, consumes it and ends it, and what COGINIT leaves
- **Instruction encoding key**: `instruction_encoding_key` explains each letter in a `bits:` field; 186 PASM2 instruction pages point to it from their `encoding:` row
- **Pixel mixer**: `pixel_mixer` covers ADDPIX, MULPIX, BLNPIX, MIXPIX, SETPIV and SETPIX, with the DMIX and SMIX choice per instruction
- **Colorspace converter and DVI**: `colorspace-and-dvi` gives the `SETCMOD` bit map, the converter matrix and modulator, and DVI/HDMI output
- **COGINIT / COGSPIN**: with no cog free, `COGEXEC_NEW` and `NEWCOG` as expressions return `$8000_000F`; test with `< 0`, not `== -1`
- **COGINIT**: a loading COGINIT loads $000..$1F7, writes the SETQ value to PTRA and S to PTRB, sets IJMP0 to $1F8, and releases a held lock
- **Pin OUT and DIR**: on a pin with no smart pin mode, a cog's OUT reaches the pin only while that cog's own DIR is high
- **TRGINT1 and STALLI**: in cog execution a TRGINT1 under STALLI is held; the INT1 branch occurs when ALLOWI executes
- **Far CALLD PA**: in hub code the 20-bit field is a byte offset; a hand-encoded long that lands on the label is given
- **Backward ## branches**: DJNZ with ##label 303 longs back lands in hub execution and misses in cog execution; a near #label avoids it
- **SETQ**: the instruction directly after SETQ takes it even when SKIP or a false condition cancels that instruction
- **AUGS, AUGD, ALTx**: an instruction cancelled by SKIP or a false condition leaves AUGS and AUGD pending; ALTD, ALTS and ALTR do not apply past a SKIP-cancelled one
- **Skip patterns**: CALLA/RETA, CALLB/RETB and CALLD PA/JMP PA do not suspend a SKIP pattern; SKIPF in hub execution follows the pattern like SKIP
- **REP inside REP**: in cog RAM an inner REP replaces the running one; under `REP #5,#5`, `REP #2,#3` repeats its two instructions three times
- **CORDIC reads**: the order for reading two queued QMUL results, what an empty GETQX returns, and QDIV results when the quotient exceeds 32 bits
- **LUT pointers**: RDLUT and WRLUT with `PTRA[2]` or `PTRA++` index and step PTRA in LUT longs
- **CRCNIB**: takes Q[31:28] first, feeding bits Q[31] down to Q[28] as four CRCBITs would
- **Hub RAM**: words and longs need no alignment; in cog execution reads take 9...16 clocks and writes 3...10, one more across a long boundary
- **Hub execution**: a branch to a hub address takes at least 13 clocks, one more if the target is not long-aligned
- **FIFO wrap**: RDFAST and WRFAST take a block count in 64-byte units; the FIFO wraps to its start after that many blocks
- **HUBSET**: five operand modes selected by the top bits: clock, reset, write-protect and debug enables, digital filter, PRNG seed; 2...9 clocks
- **BRK and GETBRK**: the debug-ISR BRK Dest bits L to A and the GETBRK status and event-trap bits are each named
- **Events**: each event flag is cleared by its POLLxxx, WAITxxx, Jxxx or JNxxx instruction; the page lists the other clearing instructions
- **Smart pin reset**: `smart_pins` states each mode's output and registers while DIR is low, for modes %00001 to %10111
- **XBYTE**: a return to $1FF does not pop the stack; the compressed `%ABBBB00xF` mode, relative branches and single-stepping have worked examples
- **Serial loader**: the Prop_Txt alphabet, a 20-byte example program, `~` to run and `?` to verify; a chip not matching INA/INB waits
- **PTRx expressions**: `ptra[3]` assembles S = $103, `ptra[-20]` $12C and `ptrb[31]` $19F; the index scales by access size
- **Branch offsets**: 9-bit S branch offsets count whole instructions, times four in hub execution
- **Search terms**: `aliases` on `interrupts`, `io_pin_timing` and the four new pages answer questions such as "does COGINIT clear DIR and OUT"

### Changed

- **PASM2 instruction pages**: the `compiler_encoding` and `compiler_operand_format` tables leave all 358 instruction pages, and `compiler_syntax`, `compiler_effects` and `compiler_category` leave the 10 that carried them; each page's `encoding:` row points to `instruction_encoding_key`

### Fixed

- **Mixed execution modes** (F-640): the `spin2-pasm2-integration` example no longer jumps with `#\@sym` in a Spin2 object; it starts the cog with `COGINIT(COGEXEC_NEW, @fastCode, @slowCode)` and its cog code ends `JMP ptra`
- **GETRND**: the "true random" and cryptographic-use claims are gone; the page says the boot ROM seeds the xoroshiro128** generator with thermal noise

## [1.25.5] - 2026-11-06

**Hub addresses are stated for a Spin2 object and for a PASM-only file.**

### Fixed

- **Hub symbols in a Spin2 object**: DAT hub addresses are relative to the object; `##hubsymbol` assembles to $400 plus an offset and `##@hubsymbol` to the object offset, and the address goes in through PTRA
- **In-line PASM and async serial examples**: each cog receives its hub address from COGINIT in PTRA
- **Fragments with hub symbols**: pages using them point to the rule; `@label`, `LONG @label` and `WORD @label` each state their meaning in a Spin2 object
- **COGSTOP**: a stopped cog no longer drives a pin; an NCO smart pin it configured keeps its mode, X and Y, and its output stops toggling when no cog holds its DIR high
- **Spin2 CORDIC page**: states what each form provides

## [1.25.4] - 2026-11-06

**The CORDIC pages keep to what the sources state.**

### Fixed

- **CORDIC and interrupts**: the REP protection pattern is stated for PASM2 code with interrupts enabled, on the `QMUL` page and both CORDIC concept pages
- **Spin2 CORDIC page**: a method returns its results directly; the hardware is a 32-bit, pipelined CORDIC solver with scale-factor correction

### Added

- **In-line PASM**: in-line code may enable an interrupt that executes code in cog registers $000..$11F, and Spin2 accommodates interrupts and only stalls them briefly

## [1.25.3] - 2026-11-06

**The event and interrupt pages name each event source in the Silicon Doc's words.**

### Fixed

- **Interrupt event sources**: 5, 6 and 7 are the SE2, SE3 and SE4 selectable events; 1, 2 and 3 are CT passing CT1, CT2 and CT3; 9 is the Hub RAM FIFO interface wrapping and reloading
- **Selectable events**: SETSEn selects LUT read/write, hub lock and INA/INB pin-bit events, with `%001_PPPPPP` for a rising pin bit and `%010_PPPPPP` for a falling one; a pin-bit event involves no smart pin acknowledge
- **Event branches**: every event has a Jxxx/JNxxx branch, and every event but 15 has a WAITxxx

## [1.25.2] - 2026-11-06

**Interrupt pages in the Silicon Doc's words, and the size limit on bare struct pointers.**

### Fixed

- **STALLI and ALLOWI**: stall and allow INT1, INT2 and INT3 interrupt branches; debug interrupts are non-stallable, and a REP block shields against them
- **NIXINT and TRGINT**: NIXINT cancels a triggered interrupt that is waiting to branch; a TRGINT branch waits for the branch conditions
- **Interrupt timing**: interrupt entry, context switching and WAITxxx release carry no documented clock count, and the pages say so
- **Interrupt protection**: the Spin2 interpreter accommodates interrupts and only stalls them briefly; a branch such as `_ret_` cancels REP; locks are semaphore bits with atomic read-modify-write operations
- **Struct pointers**: `p := method()` compiles only for a structure of 4 bytes or fewer; `[p] := method()` is the form for a pointer receiver, in a child object or the same object
- **Structure limits**: copy and swap work at any size; passing by value and multi-long assignment stop at 15 longs
- **Clock setup**: the page separates the documented combinations from what a compile shows; `_xtlfreq` with `_xinfreq` is rejected
- **DAC smart pins**: configure with WRPIN and WXPIN while DIR is low; in the two 16-bit dither modes Y is captured during reset

## [1.25.1] - 2026-11-06

**`REP` and interrupts in the Silicon Doc's words, and the values `FVAR` and `FVARS` can size.**

### Fixed

- **REP and interrupts**: a REP block is shielded from interrupts, debug included; a pending interrupt branches once REP is no longer active and the other branch conditions are met
- **SETQ block moves**: SETQ/SETQ2 shields the next instruction from interruption
- **FVAR / FVARS**: a label defined later in the file stops the build with "Undefined symbol"; a constant, wherever it is defined, is accepted

## [1.25.0] - 2026-11-05

**The `RFVAR`/`RFVARS` byte format and a new `FVAR`/`FVARS` entry, with fuller DEBUG, lock, pin and boot pages.**

### Added

- **FVAR / FVARS**: new entry with valid ranges, per-item rules, worked bytes, Spin2 decoders and common traps
- **RFVAR / RFVARS**: byte layout, signed and unsigned ranges, preconditions, what the Spin2 interpreter reads with them, and examples
- **FIFO links**: `RDFAST`, `GETPTR`, `fifo`, `DAT`, `BYTE`, `WORD` and `LONG` link to these entries; the `RF*` and `WF*` instructions link their families
- **Boot pins**: what a device wired to P58-P61 sees from the boot ROM at reset, by pin and by path
- **Hub RAM**: `hub` lists what can write hub RAM, including streamer capture and the protected last 16KB
- **Neighbour pins**: an edge counter as a passive observer of a nearby pin; `edge-standard-module` states the three-pin reach around P62 and P63
- **Streamer capture**: capture a pin directly with its smart pin off, with no monitor pin
- **XINIT**: the count is not range-checked; bits above 15 land in D[31:16], with no error or warning
- **DEBUG output commands**: every underscore form is reachable by name, and `ZSTR_` and `LSTR_` are documented
- **DEBUG output and lock 15**: when another cog can take over the serial pin, including `DLY` as the release point
- **DEBUG clock rules**: `CLKSET` keeps the debugger's frequency current; `RCFAST` and `RCSLOW` cannot be used in a `-d` build
- **Inline PASM**: the error for a variable past the first 16 longs, and the line that reports it
- **Object instances**: `object-image-dedup` explains why an image count cannot show a split VAR ledger, and where to read it
- **Name collisions**: `case-sensitivity` gives the compile errors for a parameter or local named like a cog register
- **Comparison operators**: `precedence` states that `>=` and `<=` are the operators; `=>` and `=<` do not compile

### Changed

- **LOCKNEW**: allocates a lock number without taking the lock, and returns a negative value when none is available; check with `< 0`
- **Lock 15**: the debugger allocates it in a `-d` build, leaving one fewer lock for `LOCKNEW`
- **DEBUG_MASK and `debug[N]()`**: need no version directive; a parent can set a child's mask in `OBJ`; plain `debug()` compiles under any mask
- **`{Spin2_v46}`**: `spin2-getting-started` lists `DEBUG(C_Z)` as its feature
- **BOOL / BOOL_**: need `{Spin2_v45}` or later
- **DEBUG_DISABLE**: a non-0 value disables the DEBUG statements in that file or object
- **DEBUG_COGS**: enables the debug interrupt per cog, and is compiled into the program image
- **Debug serial pins**: the debug pages follow `DEBUG_PIN_TX` and `DEBUG_PIN_RX`, with P62 and P63 as their defaults
- **COGSTOP / COGSPIN**: a stopped cog stops driving its pins; a top-level return ends the task, and the last task's end frees the cog
- **REP**: interrupts, including the debug interrupt, are ignored during looping; S = 0 repeats the block indefinitely
- **WAITMS / WAITUS**: keep every call within the `$8000_0000`-clock bound; behaviour past it is not documented
- **`#PRAGMA EXPORTDEF`**: defines the symbol in child objects and their descendants, not in the file holding the pragma
- **Smart pin IN**: `TESTP`, `TESTPN` and `PINREAD` return a flag in a smart-pin mode; `%11101` states when IN rises
- **Instruction descriptions**: `RDLONG`, `RF*`, `RET*`, `SUM*` and their neighbours open with what the instruction does, with timing kept under `timing:`

## [1.24.7] - 2026-10-12

**Every application note's digest names the example archive that is actually published.**

### Changed

- **Application notes P2AN001–P2AN007**: `examples_zip` names the published archive (`P2AN00N-src.zip`), the file a download link reaches

## [1.24.6] - 2026-10-12

**The stack-sizing application note's digest describes the current stack-check utility.**

### Changed

- **P2AN006 companion**: the high-water mark scans down from the top of the stack; the utility holds no state, so several cogs can check their own stacks at once
- **P2AN006 companion**: `isStackGuardIntact` reports an overflow without halting; a byte guard watches the bytes after any buffer; two new pitfalls (a full-size reading is a floor; two guards never share an address)

## [1.24.5] - 2026-10-12

**Silicon notes name the revision each behaviour belongs to.**

### Changed

- **Silicon revisions**: the pages state which silicon a behaviour belongs to, as the P2 Documentation does. The 64-bit system counter (GETCT) is Rev B/C. SETQ pin spans are a Rev B enhancement. `P_ADC_FLOAT` floating the ADC input, GETXACC's clear and the Goertzel page are Rev C. Errata E1/E2 (AUGS, AUGD, SETQ block transfers) are active in Rev C. The errata page's title line and the serial loader's `Prop_Chk` reply also name the revision

## [1.24.4] - 2026-10-12

**Each OBEX object is a pure mirror of its OBEX catalog page.**

### Changed

- **OBEX objects**: each carries only what its OBEX page publishes (title, author, category, tags, description, content type, microcontroller, languages, licence, date, page and download) plus its one-line description; compatibility, version, file size, file format, GitHub repository, capability classification and the always-empty fields are gone
- **OBEX descriptions**: a link in an object's description now keeps its URL, written after the link's words (repositories, store pages, related OBEX objects)
- **OBEX downloads**: the 5 objects OBEX offers no download for (4442, 4571, 4581, 4616, 4617) no longer carry a download link; their descriptions say where the code is
- **One P2 silicon**: facts are stated for the P2 as it is, with no silicon-revision framing — SETQ pin spans (`basic-io`, now sourced), the status of errata E1/E2 (AUGS, AUGD, SETQ block transfers), GETXACC's clear and the Goertzel page, `P_ADC_FLOAT`, and the errata page's title line

## [1.24.3] - 2026-10-12

**OBEX objects carry only what the OBEX catalog publishes.**

### Changed

- **OBEX technical details**: an object's languages are the ones its OBEX page lists; file size is left empty, as OBEX publishes none

## [1.24.2] - 2026-10-12

**OBEX objects mirror the OBEX catalog, each with a one-line description of what it is.**

### Changed

- **OBEX catalog fields**: each object carries its title, author, description, categories, tags, languages, microcontroller, content type, licence and date as its OBEX page publishes them
- **OBEX one-line descriptions**: every object has a one-sentence summary of what it is, the description `p2kb_obex_get` and `p2kb_obex_find` show
- **OBEX categories**: objects use OBEX's own categories (Protocol, Sensor, Display, Data Storage and others); an object in several categories lists them all

## [1.24.1] - 2026-10-11

**Entries read as plain facts, and OBEX objects carry their catalog listing with the upload date.**

### Changed

- **Entries read as plain facts**: descriptions, notes and comments state the fact; citations, page numbers and document editions stay in the source fields consumers drop
- **OBEX upload dates**: each object gives the date it was published to OBEX as `metadata.created_date`, which `p2kb_obex_get` reports
- **OBEX objects mirror the catalog**: each object carries its OBEX listing as published
- **FIELD is reserved**: the FIELD page states that `field` cannot name a method local; use another name such as `fld`
- **Cog and hub execution**: links to the RET, DJNZ, ADD and MOV pages for their cog and hub clock counts

## [1.24.0] - 2026-10-11

**All seven silicon errata have a home page, every code example compiles, and the index names the provenance fields consumers drop.**

### Added

- **Silicon errata hub**: one page lists errata E1-E7, each with what it affects, its effect, and the rule code follows; findable as "E3" or "errata"
- **Erratum labels on affected pages**: SETQ, AUGS/AUGD, RDLONG/WRLONG/WMLONG, RDFAST, GETCT, GETXACC, GETMS, GETSEC and WRPIN name their erratum and link to the hub
- **Delivery filter**: the index carries a `delivery_filter` rule naming the provenance and bookkeeping fields consumers drop, so pages arrive as content only; index format 3.6.0
- **Six Spin2 operator pages**: `&`, `|`, `^`, `!`, the CON equate `=`, and post-assign `\` each give priority, forms and the blocks they work in
- **P1 to Spin2 operator differences**: compile-checked rows show P1 tokens that fail (`||`, `^^`, `>|`) or compile with a new meaning (`~>`, `<-`)
- **Floating-point operators**: float comparisons (`<.`, `<=.`, `==.`), CON-block float behavior, FLOAT/ROUND/TRUNC, and NaN comparison rules are on the operators pages
- **USB smart pin (`%11011`)**: a live WRPIN switches a running pair between drive and sniffer; a live WXPIN sets the baud for the next packet
- **Boot ROM TAQOZ**: the page lists the 432-word ROM dictionary, console control keys, hub memory layout, and BACKUP/RESTORE
- **Top-level Spin2 stack**: COGSPIN documents how the compiler places the first cog's stack, that it grows upward, and its 6-long frame header
- **AK5704 and PCF8523 chip facts**: HD Audio lists the codec's I2C addresses ($10/$11 by CAD pin) and SDTO2E; the RTC lists address $68 and its 20 registers
- **HUB75 adapter wiring**: two 74HCT244 buffers, 70 MHz ceiling, spare through-holes J4-J6, 5 V taken from the lower header, base pins 0, 16, 32 or 48
- **Eval Board P56-P63 warning**: the 15 add-on pages and the HUB75 adapter warn that a board on base pin 56, or a 16-pin board on 48, shares the boot flash, microSD, USB serial and LED pins
- **P2 Eval Board Rev C**: the page lists Rev C's changes from Rev B; the WX Adapter gives the P56-P63 placement for wireless programming
- **Package board-design guidance**: bypass capacitors, 1.8 V VDD, 3.3 V Vxxyy, TEST to GND, and a RESN pull-up (typically 10 K)
- **Quick Bytes links**: every Quick Bytes entry points to its article on obex.parallax.com, with download details refreshed

### Changed

- **Entries cite their authority**: a Parallax document by title, edition, section and page; a source listing at its edition; an OBEX object; or a silicon or compiler test
- **Code examples compile**: every code block compiles in the context it declares
- **Entries state facts**: verification notes, extraction metadata and unsourced guidance are not part of what you receive
- **Hardware comparison page**: keeps dimensions and flash/PSRAM sizes from Parallax's guides; pricing points to the Parallax store
- **Version gates**: BYTECOMP/WORDCOMP/LONGCOMP and BYTESWAP/WORDSWAP/LONGSWAP require `{Spin2_v45}`
- **Block compare and swap**: COMP methods return -1 on a match and 0 for a Count of 0; SWAP methods take `(AddrA, AddrB, Count)`
- **`:=:` swaps structures**: both operands are variables of one STRUCT type (v45); swap plain variables with `a, b := b, a`
- **SQRT and QSQRT truncate**: results are floor roots (SQRT 8 = 2, SQRT 99 = 9); round yourself for nearest
- **XORO32 and `??` zero state**: a zero state stays zero, so seed with a non-zero value
- **`<=>` is signed**: Spin2 has no unsigned three-way compare
- **Operator precedence**: seventeen levels; `!!`/NOT is its own level, so `NOT a == b` means `NOT (a == b)`
- **FIELD is reserved**: OBEX 2842's `jm_fullduplexserial.spin2` notes it needs its local named `field` renamed to compile
- **Inline PASM**: labels are local to the ORG..END block (plain or `.`-prefixed); the first 16 method longs are addressed by name, separate from PR0..PR7
- **ORGH, ORGF and WORD**: ORGH limits and the PASM-only debug-mirror failure are stated; ORGF fills with zeros to a cog address; WORD data needs ALIGNW
- **Branch addressing**: relative `#label` spans +/-512 KB; JMP/CALL/RET cost 4 clocks in cog, 13-20 in hub; a 9th hardware-stack push discards the oldest
- **Cog and hub jump boundary**: a jump to $000-$3FF stays in cog or LUT execution; $400 and above enters hub execution
- **ALTx and bit instructions**: ALTB/ALTR take their base as the S operand, ALTI steps S and D together, and BITx reads a span from Src[9:5]
- **RETIx and RESIx**: RETIx takes no WC/WZ/WCZ; RESIx returns and records its next address in IJMPx
- **Cog attention**: the attention event is 14 (`SETINT3 #14`), and a cog's COGATN on its own bit raises its own flag
- **Shared pins**: every cog's DIR and OUT bits are OR'd at each pin
- **Smart pin timing**: NCO duty and SMPS X[15:0] is the base period in clocks; SINC2 is accurate from the third sample, SINC3 from the fifth
- **PINSTART examples**: ADC with a 1,024-clock SINC2 period, triangle PWM, quadrature using `P_PLUS1_B`, and smart-pin SPI on the boot-flash pins
- **WRPIN pin ranges**: ranges are written Top..Bottom (`15..8` is pins 8 through 15)
- **COGSPIN stack sizing**: no Parallax document states a size; size the buffer by the high-water mark of the launched method, as P2AN006 measures
- **REGEXEC and GETCRC**: REGEXEC loads a chunk with a two-word header and passes data through PR0..PR7; GETCRC starts from all ones across the polynomial's width
- **Clock setup**: the 160 MHz (20 MHz x 8) and 250 MHz (/2 x 25) HUBSET examples both select VCO / 1 with %PPPP = 15
- **JonnyMac source conventions**: the page records item by item what OBEX 2842 and OBEX 2824 show
- **PNut-TS tool page**: options and defaults are read from `pnut-ts --help` and `pnut-term-ts --help`

### Removed

- **`+<=>` operator page**: Spin2 has no such operator
- **ALTS + `JMP #0-0` examples**: the computed-jump and switch-case idioms are dropped from the branch-addressing and register-indirection pages

---

## [1.23.3] - 2026-10-04

**The P2 Edge modules' boot-pin note arrives whole.**

### Fixed

- **P2 Edge modules, boot pins P58-P61**: the note on which pin carries which signal now includes the P60/P61 role swap between the flash and microSD boot sources

---

## [1.23.2] - 2026-10-04

**Synchronous serial transmit primes its first word in reset, and a `##` operand's skip-pattern cost is stated — both measured on silicon.**

### Fixed

- **Sync serial TX (`%11100`) sends the word written during reset**: write the first word with WYPIN while DIR is low, raise DIR, then write the second; `PINSTART`'s Yval is the first word sent in this mode
- **Sync serial TX examples**: the clock pin matches its `P_PLUS1_B` routing, negative-edge clocking inverts the B (clock) input, and the PASM example routes its clock

### Added

- **A `##` operand inside a skip sequence takes two pattern bits**: its AUGS consumes one of its own, and an AUGS whose instruction is skipped augments the next immediate

---

## [1.23.1] - 2026-10-03

**Every entry states its facts in plain text, with no pointers into files you cannot open.**

### Changed

- **Entries carry no repository file paths or line-number citations** in the text you receive; every fact reads as before, and its provenance stays with the knowledge base's sources

---

## [1.23.0] - 2026-10-03

**Every result proven on our P2 bench is in the KB, and PASM2 instruction details are checked line by line against Parallax's documentation.**

### Added

- **Timing with two `GETCT`s adds 2 clocks**: elapsed = end − start − 2
- **An NCO frequency pin with Y = 0 produces no output**; the pin stays static
- **`%10010` event timing restarts on the acknowledge**: reading the result with `RDPIN` starts the next measurement, with no new `WYPIN`
- **A streamer-fed DAC pin needs `TT` = `%01` (`P_CHANNEL`)**; at `TT` = `%00` the pin ignores the streamer and holds its own level
- **`DEBUG_TIMESTAMP` stamps come from the sending cog's own counter copy**, so a message from a cog in the `GETCT` stale window is stamped one wrap early
- **The write-side SPI alignment pad**: only half-period-many phases exist, exactly one silently corrupts whole sectors, and a safe pad at one SCK rate can be the losing one at another
- **PLOT `COLOR` takes a raw `$RRGGBB`** (read through the current color mode, RGB24 by default) and draws cyan by default; MIDI `COLOR` takes named or RGB24 colors; an out-of-range BITMAP `SET` is not clamped
- **Hub reads and writes that cross a hub long boundary take one more clock**, noted on the 13 instructions it applies to

### Changed

- **The streamer's DDS/Goertzel page reads `GETXACC` as the silicon behaves**: the clear acts only during a Goertzel burst, so read before and after a burst and subtract
- **The latest-wins command mailbox carries its load-bearing handshake**: the writer posts only when ack equals seq, the reader copies every argument before acknowledging, and a writer that never waits packs the command into one long
- **`PINSTART` states that its Yval is lost in the trigger and serial-transmit modes** (pass 0 and `WYPIN` after) and gives its own order, `WYPIN` before DIR goes high; the sync-serial example follows
- **Spin2 `WRPIN` takes the pin first**, as `PINSTART` does; the PASM2 instruction takes the value first
- **SCOPE_XY `DOTSIZE` and SCOPE `LINESIZE` are in half-pixels** (rendered size n/2); SCOPE `DOTSIZE` is in whole pixels
- **The DAC smart-pin mode pages state that `OUT` runs the ADC only while `TT` bit 0 is set**
- **A frozen BITMAP refresh resumes on `TRACE`, `CLEAR` or `UPDATE`**
- **Entries state their facts without internal reference codes**
- **`COGID` and `COGBRK` read the cog number from Dest[2:0]**; the `WAIT` entries name the flag each effect clears

- **Instruction skipping is described as the silicon does it**: only `EXECF` carries a jump target; `SKIP` cancels each skipped instruction as a 2-clock NOP, `SKIPF` steps over them in cog/LUT; skipping runs outside interrupt service routines and resumes after one; the `REP` and branch rules
- **`PUSHA`/`POPA` stacks ascend** (`WRLONG D,PTRA++` / `RDLONG D,--PTRA`), and every stack example follows
- **A block fill uses an immediate D**; a register D copies that many cog registers to hub
- **`REP`'s instruction count is D[8:0] in every form**; only the repeat count extends with `##` or a register
- **`HUBSET` examples encode `%CC_SS`**, and the 200 MHz PLL example keeps the VCO in range
- **Streamer**: `XCONT`/`XZERO` start at once on an idle streamer; S is data or a LUT index, never a hub address; `XSTOP` stops immediately
- **`WYPIN` gives each mode's role for Y**; smart pins are configured while DIR is low, and `WRPIN #0` resets a running pin
- **The pin instructions' WCZ flags receive the base pin's original state**
- **`WAITX` clears only the flag its effect names**; the `WAIT` entries give the effect's meaning with and without a `SETQ` timeout, and say which was run on silicon
- **`SETPAT` reads C and Z as inputs**; `COGATN` takes a 16-bit cog mask; `RESIx` stores the handler's resume address
- **`SAR` is for signed values**; one `NOP` covers a smart pin's IN-flag reset; `DRVC`/`DRVH`/`DRVZ` note that DIR is not data-forwarded
- **CORDIC examples assemble**: `##` literals, `QSQRT` with the low long first
- **Hub-exec `RDLONG`/`WRLONG` take 9…26 / 3…20 clocks**; a taken branch costs at least 4

### Removed

- **`IF_RET` as a spelling of `_RET_`** — it assembles as a label; a caution says so
- **`WAITQMT`**, which the silicon does not have, and two unsourced claims: an automatic RCFAST fallback and a wrapping hardware stack
- **A non-blocking mailbox variant that re-reads the sequence after copying**, which a writer that bumps the sequence last defeats

---

## [1.22.0] - 2026-10-01

**The silicon errata proven on Rev C hardware, each beside the instruction it affects, with the workaround that ran.**

### Added

- **`RDFAST` carries the no-wait erratum**: a hub instruction started under 16 clocks after a no-wait `RDFAST` can complete early; the rule is the waiting form or 16 clocks, e.g. `WAITX #12`
- **Every hub read and write states its share of it** — `RDBYTE`/`RDWORD`/`RDLONG` return the previous read's data and flags, `WRBYTE`/`WRWORD`/`WRLONG` can be lost — and now link their siblings and `RDFAST`
- **`GETCT` carries the stale upper long** a four-cog group reads after missing a counter wrap, with the keeper-cog workaround; `GETMS()` and `GETSEC()` carry it too, and `GETCT()` states it is unaffected
- **`GETXACC` carries both Goertzel errata** — its clear acts only during a Goertzel burst, and a burst's last term lands in the next — with the `burst_sums` routine that returns exact sums
- **The DAC smart-pin modes state that `OUT` runs the ADC only while `TT` bit 0 is set**
- **Symptom-phrase search terms** on `RDFAST`, `GETCT`, `GETXACC` and `BRK`
- **What a divide by zero returns, measured on Rev C hardware**: `QDIV` and `QFRAC` give NOT the numerator's upper long, remainder its lower long, every time and with no stall; Spin2 `/`, `//`, `+/`, `+//`, `FRAC` and `MULDIV64` state their results

### Changed

- **`BRK`'s conditional-breakpoint example uses the documented form** — the opposite condition on a `SKIP #1` before an unconditional `BRK` — and states that a condition on `BRK` gates only its code
- **A cancelled block `PTRx` delta is the plain expression's own step**: +4 for `ptra++`, +12 for `ptra++[3]`
- **The intervening-`ALTx` `AUGS` erratum names where it lands** — the `ALTx`'s D-register auto-increment — and settles `AUGD`
- **The SINC2 iteration-count constraint** cites Parallax's note, states its mechanism and both proven workarounds
- **Hub RAM slices are long-granular**: slice = address bits [4:2]
- **`MULDIV64` is unsigned**, operands and quotient
- **`FBLOCK` is described as what it does**: it sets the next start address and block count, and never waits
- **`QDIV` and `QFRAC` examples assemble and fit**: `QFRAC` returns a fraction of 2^32, so its numerator's upper long stays below the divisor
- **The Spin2 `/`, `//` and `+/` entries carry their own descriptions** — signed or unsigned, quotient or remainder

---

## [1.21.2] - 2026-09-28

**Every DAT mailbox example says which cog it serves.**

### Changed

- **The block-types and inline-PASM mailbox patterns** name their case: one DAT mailbox for the one worker cog every instance shares
- **A cog each instance starts takes its own mailbox in VAR**, its address passed to the cog in PTRA

---

## [1.21.1] - 2026-09-28

**DAT and VAR say which state each holds, and how to choose between them.**

### Changed

- **`DAT` is class state and `VAR` is instance state**, each entry stating the model and the choice between them
- **A DAT PASM block is an image each started cog copies**; a cog's register writes stay in that cog
- **A mailbox belongs in DAT only when one worker cog serves every instance**; otherwise it is instance state, in VAR
- **Searchable by the terms programmers use**: class, instance, singleton, static and per-instance state

---

## [1.21.0] - 2026-09-22

**Board revisions, stack budgets and transport classifications — the facts a build needs that no instruction page carries.**

### Added

- **The P2 Edge Standard Module carries its revision history.** VIN maximum is 16 V on Rev C and later and 5.5 V on Rev A and Rev B, stated on both the rating and the input-voltage entry, with the Rev B/C/D deltas: copper plating, the microSD socket, the TCXO, supply current, switching frequency and layer count
- **The RTC add-on's VIO3V3 supply trickle-charges its backup cell**, which is how the clock survives a power failure, with the 150 nA typical backup current
- **The RTC add-on carries its cell and shipping data** — Seiko MS421R, 1.5 mAh, board dimensions, −20 to +60 °C, and the UN 38.3 / Class 9 Dangerous Goods classification a product integrator needs
- **The HyperRAM & HyperFlash add-on states its jumper position**: it draws no power through the pass-through header's 5 V socket, so the Eval Board Rev B's ACC HDR jumper stays in its default off position — the opposite of the Serial Host board, and now said so
- **Inline PASM states its hardware-stack budget**: 5 of the cog's 8 levels for nested CALLs including CALLs to hub RAM, plus the CALL entry and appended-RET exit contract
- **The DEBUG cost list covers interrupt retriggering.** An interrupt requested during a DEBUG command runs after it completes, and the skew can be large enough that a cyclical smart-pin ISR misses its re-arm window and stops cycling; CT-based interrupts are unaffected
- **`LOCKNEW` points at the debug-build cost list**, since a DEBUG build holds one of the sixteen locks before a program runs

### Changed

- **`SUMC`, `SUMNC`, `SUMZ`, `SUMNZ`, `INCMOD` and `RCR` state their flag effects** as flag effects: C is the true sign of the sum, Z is the zero result, `INCMOD` reports the wrap, and `RCR` gives the shifted-out bit with its `S[4:0] = 0` case
- **`GETCT` describes its WC as the input selector it is** — it chooses `CT[63:32]` over `CT[31:0]`, and C is not written
- **`LOC` sits with the branch instructions**, alongside `CALLD`, `CALLPA`, `CALLPB` and `JMP`, which share its PA/PB/PTRA/PTRB target mechanism
- **The Spin2 operator table marks `||` as a P1 difference**: on P2 it is logical OR, where P1 used it for absolute value — `ABS` is the P2 spelling
- **`COGSPIN` stack figures read as the heuristics they are.** No Parallax document states a stack size, so the 32-long floor and 64-128 typical range are marked as working rules of thumb, with the high-water-mark measurement given as the way to settle a size for real code
- **The Spin2 built-in symbol summary states which counts describe the source document** rather than this file's own records, and points clock configuration at the clock-system and configuration-symbol pages
- **The lock ownership-versus-allocation rule cites the Silicon Doc** passages that establish it
- **The USB host/device smart pin names its documentation boundary**: the J/K/SE0/SE1 receiver thresholds are stated by no source we hold, and the programming interface above them is complete

## [1.20.0] - 2026-09-20

**Five things the knowledge base said that the silicon and the sources do not**

### Fixed

- `WAITMS` and `WAITUS` are not implemented as `WAITX`. The interpreter reads the system
  counter, computes the span, **adds the counter to make an absolute target**, and waits the way
  `WAITCT` does. That is why the `$8000_0000`-clock bound exists — and what happens past it:
  the call **returns immediately**, with no error, no clamp and no partial wait. A target more
  than 2³¹ clocks ahead reads as already passed on the first comparison. Code that asks for ten
  seconds gets no wait at all and looks exactly like code that works. The pattern for longer
  waits is given.
- `ADDCT1`, `ADDCT2` and `ADDCT3` said the event triggers *"on CT = D + S"*. It fires once the
  counter has **passed** the target, by the same MSB rule — so a target already in the recent
  past fires **at once** rather than waiting for the counter to come round. The two readings
  disagree about exactly one thing, which is what a missed deadline does.
- `>`, `>=`, `<` and `<=` each read *"Signed/unsigned compare"*, committing to neither. They are
  **signed**. Each now says so, names its unsigned form (`+>`, `+>=`, `+<`, `+<=`) and its
  floating-point form, and carries the rule that in a `CON` block the relational operators
  return `1.0`/`0.0` on floating-point constants rather than `-1`/`0`.
- **A negative pin field is not "no pin".** `-1` is all ones: base pin 63 with 31 additional
  pins, which wraps within the upper port and means **P32..P63**. `PINLOW(-1)` acts on half the
  chip. The `-1`-as-sentinel idiom is near-universal in driver code, so the warning is now on
  every pin method that takes a field and on `ADDPINS` where the encoding lives — along with the
  guard that catches it, and the note that the guard itself must be a signed compare.
- `DEBUG_COGS` was documented as an output filter. It is the per-cog debug **interrupt** enable,
  defaulting to all eight cogs, and an enabled cog takes the P2's highest-priority interrupt at
  every `COGINIT` whether or not it ever prints. `DEBUG_MASK = 0` in an object does not remove
  that object's cog from the debug mechanism — the compile-time code mask and the runtime
  interrupt enable are different questions.
- `COGSTOP` **frees a held lock and leaks its number.** The held state clears when the cog goes
  inactive, for any cause; the allocation does not, and only `LOCKRET` returns a number to the
  pool. Sixteen leaks and `LOCKNEW` returns nothing for the rest of the run, failing in code
  that never touched the lock that leaked. The advice to release before stopping was right and
  its stated reason was wrong.
- The locks page's own examples took hard-coded lock numbers that `LOCKNEW` never issued — which
  by that page's own `LOCKTRY` definition can never be taken, so they spin forever and the
  initialisation barrier never initialises. All now use an allocated lock, with the requirement
  stated once and lock 15 called out, since a DEBUG build holds it.
- `X_PINS_ON` and `X_WRITE_ON` are the **same bit** (D[23]), listed as two independent controls.
  The streamer symbols example composed the pin base with `+` while using `|` elsewhere; an
  unaligned base carries into the mode field when added, silently selecting a different mode at
  a different pin group.
- `X_ALT_ON` is scoped to the 1/2/4-bit modes and was recommended for SPI on the next line
  without that scope. An 8-bit SPI capture has no sub-byte grouping for it to reorder.
- `XINIT`'s *"byte/word/long-granularity modes may have different effective limits; verify
  against the Silicon Doc"* is replaced by what the Silicon Doc states: `D[15:0]` counts **NCO
  rollovers**, the same 16-bit field with the same `$FFFE` terminating maximum in every mode.
  Granularity changes how much data one rollover moves, not the count limit.
- `GETXACC` had fallen out of the streamer's instruction list — a block added in v1.19.1 closed
  the mapping above it. The file parsed and every reference resolved; it was simply wrong about
  what the streamer's instructions are.

### Added

- **What a debug build takes from your program**, in one place for the first time: the top 16 KB
  of hub (writes there are silently dropped), `LOCK[15]`, P62 and P63 — and P62 is
  **reconfigured by every `debug()`**, so a smart pin placed there is destroyed by the next
  print. Plus cog-start traffic on P62, a debug interrupt per enabled cog, the `HUBSET` enables
  locked until reset, and `RCFAST`/`RCSLOW` becoming illegal.
- The DEBUG byte cap now states that it fails **silently** — output dies partway through a
  report or never starts, with nothing in the build to say so — what it counts (the literal
  format strings inside `debug()`, not `DAT` strings), and how to measure it: build twice, with
  and without `-d`, and subtract. The record cap fails loudly; the byte cap does not, and which
  one you meet first depends on the shape of your output rather than the size of your project.
- Lock state versus lock allocation as its own section, with the rule that every `LOCKNEW` needs
  a `LOCKRET` on every path out, error and shutdown paths included.
- Aliases keyed to what a developer actually types — the compiler's own error strings
  (*"DEBUG data is too long"*, *"within first 16 longs"*) and the symptom (*"board prints
  nothing"*), which is usually all they have when they start looking.

## [1.19.2] - 2026-09-19

**A published index that pointed at content it could not verify**

### Fixed

- The v1.19.1 index carried the **pre-change** SHA-256 for the two files that release edited,
  so the MCP's cache-integrity check correctly refused to serve them: *"Content for
  'p2kbPasm2Xinit' is temporarily unavailable — verification failed."* The index is derived
  from the **committed** state, and it had been regenerated while those edits were still only
  in the working tree. Two entries affected — `p2kbPasm2Xinit` and `p2kbArchOverview` — both
  now verify. No content changed in this release; only the derived index and its gzip.

## [1.19.1] - 2026-09-19

**The streamer's perpetual count, which v1.19.0 said it had corrected and had not**

### Fixed

- A streamer count of `$FFFF` selects **perpetual** streaming: the command runs without
  decrementing its counter until a new command is issued or `XSTOP` stops it. `XINIT`'s
  documented bound read `longs * 32 < 65536`, which admits exactly that value — so a transfer
  sized to "the maximum count", or a chunk chain built to that ceiling, silently became one
  endless command instead of the largest possible transfer. The largest **terminating** count
  is `$FFFE`, and the bit-granularity bound is `longs * 32 <= 65534`. The streamer overview
  now carries the terminating/perpetual split as its own `count_field` entry.

### Note on 1.19.0

The 1.19.0 entry below claims this correction. **It was not in that release.** The finding was
confirmed against our own Silicon Doc and then written into the release notes from the analysis
rather than from the diff, so the note described work that had not been done. Every other claim
in that entry was checked against the tree afterwards and holds. Recorded as F-440, along with
the gate this argues for: nothing in the release path compares a CHANGELOG claim against the
release's own changes.

## [1.19.0] - 2026-09-19

**Code you copy out of the knowledge base now assembles, and the answers it gives about error handling are the ones the chip gives**

### Fixed

- `ABORT` and the `\` trap operator are described the way the Spin2 interpreter actually
  behaves. A trapped call yields the abort value, or **0** — never the called method's
  results, whatever its result count. The entries said the opposite, so `level := \read_level()`
  read 0 on every success with nothing to indicate it; five of the six worked patterns were
  built on that. Data leaves an abortable method by pointer or VAR, and abort codes must be
  non-zero, because a trap cannot tell `ABORT 0` from success.
- An untrapped `ABORT` stops the task — or the cog, when no other task runs in it — rather
  than "terminating the program". Other cogs keep running.
- A validation chain built from bare `\` calls reported success on every input, including the
  ones it existed to reject: an instruction-context trap catches the abort and falls through
  to the next line. The pattern now tests each trap, and says why.
- A streamer count of `$FFFF` selects **continuous** streaming. The documented bound read
  `longs * 32 < 65536`, which admits exactly that value, so a chunk chain sized at the
  documented ceiling silently became one perpetual transfer. The terminating maximum is `$FFFE`.
- The `.map` guidance for object-image deduplication no longer warns you away from labels that
  have been correct for four compiler releases, and it says how to read the file the current
  compiler writes.
- The preprocessor entry said `-D SYM=value` is accepted in silence. The current compiler
  rejects it, exits non-zero and writes no output; the durable half — there is no
  value-carrying command-line define — is unchanged.
- PASM2 labels written with a trailing colon, LUT examples that could not assemble, debug-ISR
  examples using `IJMP0`/`IRET0` as register names, and a Spin2/PASM2 integration page teaching
  Propeller 1 code: all corrected, and every example compiled before shipping.
- Five Spin2 clock constants that do not exist were removed from the symbol listing.
- 246 cross-references did not resolve once every string and every nesting depth was read.
  242 were repaired by pointing them at the entry that documents the concept; none was deleted.

### Changed

- Downloads no longer carry provenance. Fields recording *how we know* a claim is true —
  `source`, `sources`, `source_reference`, `verified_against`, and the same thing written as a
  comment — are stripped on the way out, as five metadata fields already were. They exist for
  this project's release gates and for whoever audits a claim later; a consuming agent can act
  on none of them, and many pointed into paths only this repository has.

### Removed

- Two PASM2 pages that were never knowledge: a planning to-do list and a coverage audit, both
  asserting gaps that closed months ago — one of them still reporting the knowledge base as
  "approximately 45%" complete. Nothing referenced either, and the one real fact either
  carried is documented where a reader looks for it.

## [1.18.2] - 2026-09-11

**Board and example entries answer with facts you can act on**

### Changed

- Board and carrier combinations describe what each one gives you: the free pin range, which
  pins reach headers and which must be picked up another way, and the use case the pairing
  serves.
- Add-on board entries state a complexity level and the concepts each board exercises —
  Charlieplexing and persistence-of-vision timing for the LED matrix, USB host enumeration
  and current limiting for the serial host, DAC audio and ADC microphone input for the AV
  breakout.
- The P2 Eval Board's audience notes say what the board offers each kind of user: one part
  rather than a module-and-carrier choice, teaching aids built in so no add-on is needed to
  demonstrate, all 64 pins at accessory headers, and the Edge modules as the deployable
  form factor.
- The system clock range is stated as the P2 Datasheet's AC Characteristics give it — 180 MHz
  typical, 320 MHz maximum.
- Each figure in the application-note companions names the source that states it.

## [1.18.1] - 2026-09-10

**The CORDIC solver's result formats, as the Silicon Doc states them**

### Fixed
- CORDIC operation results now carry the format each one actually produces: square root
  as 64-bit -> 32-bit, and logarithm and exponential in 5.27 fixed-point, each pointing at
  the instruction entry that details it (`qsqrt`, `qlog`, `qexp`).
- Trigonometric accuracy is described by its mechanism rather than a bit count: rotate,
  polar-to-cartesian and cartesian-to-polar are iterative, so a result's low bits are
  approximate and the magnitude scale factor is corrected in hardware. No Parallax source
  states a residual bit count, so none is asserted — measure it against your own tolerance.
- The `accuracy:` block cites its source: Propeller 2 Documentation v35 (Rev B/C), the
  CORDIC solver summary.

## [1.18.0] - 2026-09-09

**Every operator, symbol and formatter name resolves by the token you type — and every physical figure names its source.**

### Added

- **Every Spin2 operator and special symbol resolves by name** — `:=`, `+//`, `+/`, `<=>`, `+<=>`, `#>`, `<#`, `@@`, `^@`, `??` and 52 more, all 62 reachable through `p2kb_get` and `p2kb_find`
- **Every DEBUG formatter name resolves**, including the sized and register array forms — `UHEX_LONG_ARRAY`, `SDEC_BYTE_ARRAY`, `UDEC_REG_ARRAY` and the rest of the 54 the Spin2 v55 reference lists
- **55 additional Spin2 built-in constants** are documented from the Spin2 v55 specification, all 116 findable by name
- **Pin drive configuration has a single documented home** — the 13-bit `%M..M` WRPIN field, its sub-fields, the eight-rung drive ladder stated by encoding, and the DIR/OUT rule that governs when a drive setting is live
- **Holding a line weakly high or low** is documented with the constant, the required pin state, and working examples in both Spin2 and PASM2
- **I/O pin DC characteristics** — the input logic threshold, input leakage, and output low and high voltages at 1, 10 and 30 mA
- **Streamer pin capture** — which pins a streamer command reads, and the rule that `IN` is the event flag
- **The `#64008` Click adapter**, the **WX Wi-Fi module's two form factors**, and the **P2 package record**

### Changed

- **Quantitative specifications** across architecture, language, hardware, guide and application-note content trace to a cited source; figures that could not be verified are not carried
- **Every citation in the shipped set resolves to the line it names** — 721 locators across 83 files and 40 source documents, each one opened and read
- **Clock ranges say whose limit they are** — the compiler's accepted range, the datasheet's rating, and the documented overclock ceiling, given as three distinct numbers rather than one
- ⚠️ **Some entries changed shape.** 34 top-level fields across 24 files are now structured values where they were lists or plain strings, so each can carry its own source citation. Consumers that walk those fields by type should re-check their parsing before upgrading.

### Fixed

- **`P_HIGH_*` / `P_LOW_*`** select the smart pin's drive strength
- **`NEWCOG`** is the symbol for "start any available cog" in `COGINIT` and `COGSPIN`
- **`HUBSET`'s write-protect bit** is `D[16]`
- **Streamer NCO frequency values** follow the documented increment rule — truncate, then increment when the division leaves a remainder
- **ADC smart-pin `P_ADC_GIO` / `P_ADC_VIO` / `P_ADC_FLOAT`** select a calibration reference, not an input range — the gain settings (`P_ADC_1X`…`P_ADC_100X`) set the range
- **The `P_ADC_3X`–`P_ADC_100X` gain windows center near mid-supply** (~1.64 V on 3.3 V), not 0 V — measured on P2 silicon
- **Per-I/O-pin current** is documented at ±30 mA, the datasheet's absolute maximum rating
- **`WAITMS` / `WAITUS`** document their bound in clocks (`$8000_0000`, about 10.7 seconds at 200 MHz)
- **P2 Edge carriers** take a 5 VDC supply with a 5.5 VDC absolute maximum, and every carrier provides 2×6 accessory headers that accept the `#64006` add-on boards
- **The boot ROM** contains the bootloader, the P2 Monitor debug interface, and the TAQOZ Forth command interface
- **`#64006G`** (Goertzel/Touch Sensing Add-on Board) is documented as its own board; its LEDs and switches belong to the separate `#64006A` Control Add-on Board

---

## [1.17.0] - 2026-08-21

**Streamer encodings, object lifetime, and example code that compiles**

### Added
- DDS/Goertzel LUT window: all eight loop sizes with their NCO index bits and LUT ranges, plus the bounded-region and phase-offset controls that S[11:0] carries
- Object singleton guidance: when an object resolves to a single instance, both ways a program can end up with a count it did not intend, and the forwarding-constant completeness rule for multi-tier object trees
- A field-notation legend for the streamer mode table, defining the pin-select, fixed, alternate-bit-order and LUT-base symbols the D[19:16] column uses
- Streamer DAC-output pin setup, documented alongside the Goertzel detector pattern

### Changed
- RGBI8 is documented as a 3-bit colour select with 5-bit luminance, matching LUMA8's structure
- The streamer D[19:16] column carries the silicon's field encoding across the immediate, hub-read and hub-write mode families
- PASM2 examples read the system clock from hub long $14; Spin2 examples use `getct()`/`waitct()` deadlines and `QSIN` for waveform generation
- Colorspace-converter and smart-pin X-register instruction descriptions serve their parameter names as plain quoted text
- `singleton`, `override forwarding` and related terms reach the object-lifetime documentation

## [1.16.4] - 2026-08-16

**`_RET_` returns only if the instruction did not branch**

### Fixed
- `_RET_` (condition `%0000`) is documented with its qualifier: the instruction always executes, and the return happens **only if that instruction did not branch**, popping `stack[19:0]` into PC. On a branching instruction the branch stands and no return occurs
- `_RET_ CALL #target` is named as the trap it is — it assembles clean and is silently a plain `CALL`, so execution falls out of the routine into whatever follows it in cog RAM. Use `CALL` + `RET`
- `CALL`'s description now says a **non-branching** instruction carrying `_RET_` returns; the unqualified wording was true only for that case
- The PASM2 condition alignment check no longer certifies the condition category as a complete match — it compared condition *names*, not their semantics, and that is now stated

### Added
- `RET` gains the prefix form, aliases and cross-references; it previously made no mention of `_RET_` at all

## [1.16.3] - 2026-08-16

**Streamer, CORDIC and pin-mode behaviour as the silicon does it**

### Added
- DDS/Goertzel: ADC pins are raw delta-sigma inputs — a `P_ADC_*` constant at smart-pin mode `%00000`, and no DIR
- DDS/Goertzel: the four-pin input block model (`D[22:19]`), the mandatory `S[15:12]` sum-select, and a working setup sequence
- GETXACC reads a holding register: one read per streamer command, and read-before/read-after for a per-command measurement
- CORDIC: keep hub access out of both the fill and drain loops — register-only loops stay correct through a fill depth of 7
- Smart pins: pin-mode constants are bit fields, combined with `|`. `P_OE`, `P_CHANNEL` and `P_TT_01` are one bit under three context names
- Streamer: `DEBUG_COGS` covers all eight cogs by default, so `-d` places the debug interrupt inside a streaming cog. One `CON` line scopes it to the reporting cog
- Streamer command words: mode fields are positional and vary by mode
- Spin2 + PASM2: `##hubsymbol` in a `DAT` block inside a Spin2 object resolves against `$400` — pass addresses in with `@`, or use PTRA
- I/O pin power domains: the silicon's sixteen four-pin VIO/GIO domains and the P2 Edge boards' eight LDO groups are documented as the separate layers they are, with the ADC reference following the silicon one

### Fixed
- P2AN001 companion: the SINC2 sample period is a power of two only in SINC2 *sampling* mode. The note's builds run SINC2 *filtering*, where a `WYPIN` after the `WXPIN` sets any period up to 11,585 clocks — the companion now says so, matching the app note

### Changed
- WRPIN: `%TT` documented across all four of its contexts, with `P_OE` scoped to smart-pin output modes and the cog-DAC source-select behaviour named
- ADC entries reference the pin-power-domain page for group size rather than carrying their own copy of it

## [1.16.2] - 2026-08-11

**Smart-pin examples that drive their pins**

### Fixed
- Smart-pin output-mode examples enable the pin output (`P_OE`) in `wrpin`, `pinstart`, and the streamer/smart-pin concept page

### Added
- P2 Eval Board (#64000): eight buffered LEDs documented on P56-P63, with each pin's alternative function
- Edge modules: the LED DIP switch is labeled ON/OFF, and ON powers the LEDs
- `PINSTART` carries an output-enable note and links to the `WRPIN` mode-word reference

## [1.16.1] - 2026-08-09

**Preprocessor symbol and command-line semantics, verified against PNut-TS v1.55.3**

### Added
- `__VERSION__`: the PNut-TS version as a bare dotted string (e.g. `1.55.3`), available everywhere including includes and child objects. Use it inside a quoted string or with `#IFDEF` — the bare form is not a legal Spin2 expression.
- Predefined symbols are classified by kind: `__P2__`, `__propeller__`, `__propeller2__`, `__PNUT_TS__` and `__DEBUG__` answer `#IFDEF` and are never substituted, while `__DATE__`, `__TIME__`, `__FILE__` and `__VERSION__` substitute their text, with the format each one produces.
- `#DEFINE` value semantics under PNut-TS: the value is everything after the symbol name, interior spacing preserved and a trailing comment excluded, substituting wherever the symbol appears — including inside a quoted string. A symbol defined with no value substitutes `1`. Under PNut a symbol is presence-only, which is the portable subset.
- `#UNDEF` protection: a predefined `__*__` symbol stays defined and a warning names it, while a `-D` symbol is an ordinary symbol that `#UNDEF` removes.
- `#DEFINE` takes simple symbol definitions only; a function-like `#DEFINE NAME(args)` is a compile error.

### Changed
- Conditional compilation is presence-based throughout — `#IFDEF`/`#IFNDEF`/`#ELSEIFDEF`/`#ELSEIFNDEF` over one flag symbol per configuration, with an `#ELSE` → `#ERROR` fall-through to catch an unselected build.
- `#PRAGMA EXPORTDEF` exports a symbol's presence to child objects, so each object selects its own branch and defines its own constants.
- `-U` blocks a `#PRAGMA EXPORTDEF` of the named symbol, keeping it private to the file that defined it. `-U` and `-I` are PNut-TS options; PNut provides `-D`.
- `-D` defines a symbol's presence, in every file of the compilation. Build configuration reads it with `#IFNDEF RELEASE` to pick a default in source.
- Symbol names are up to 32 characters, and PNut's 16-symbol command-line maximum is the portable ceiling.

## [1.16.0] - 2026-08-08

**Spin2 preprocessor coverage, verified against the compiler**

### Added
- Diagnostic behavior for the conditional directives: `#UNDEF` of a symbol that was never defined is a warning (`#undef symbol [NAME] not found`) and the build continues; an `#IFDEF`/`#IFNDEF` left unclosed reports `Expected #ENDIF` against the line that opened the block.
- `#ERROR` and `#WARN` fire only from branches that are taken, which is what makes the `#ELSE` → `#ERROR` fall-through safe for catching an unselected configuration.
- Message parsing for `#ERROR`/`#WARN`: quotes are optional, with one surrounding pair stripped, so `#ERROR text` and `#ERROR "text"` read the same. Diagnostics arrive on stderr as `<file>:<line>:error|warning:<message>`, and every preprocessor diagnostic in a file is reported from a single build.
- Predefined preprocessor symbols with per-compiler attribution — `__P2__`, `__propeller__`, `__propeller2__`, `__PNUT_TS__`, `__DATE__`, `__TIME__`, `__FILE__`, and `__DEBUG__`. Guard PNut-TS-only source with `#IFDEF __PNUT_TS__` so the same file still builds under PNut.
- A compiler-portability section naming where PNut and PNut-TS differ and what the portable subset is, plus the diagnostic wording the two share so one search matches build logs from either.

### Changed
- Preprocessor symbol names are case-insensitive, matching Spin2 source generally: `DEBUG`, `Debug`, and `debug` are one symbol.
- The 8-level conditional-nesting maximum is documented as PNut's limit, with the guidance to stay within it for source that must build under both compilers.
- `#ERROR`, `#WARN`, `#INCLUDE`, and `#PRAGMA` are identified as PNut-TS extensions, so source targeting PNut can plan around them.
- The mutual-exclusion recipe uses an `#ELSEIFDEF` chain — already exclusive on its own — with an `#ERROR` fall-through that names the configuration mistake at build time.

## [1.15.0] - 2026-07-27

**DEBUG display window naming and host-input syntax, from the PNut v55 source**

### Added
- Window-name rules for `DEBUG()` displays: the legal character set, the 103 reserved display words (all enumerated), one name per open window, case-insensitive matching, and the 30-character limit — with the symptom to recognize, since an illegal name produces no compile error and no window.
- Spin2's own reserved words are available as window names; only the display vocabulary collides.

### Changed
- `PC_KEY` and `PC_MOUSE` carry their own backtick inside a display message — `` DEBUG(`Win `PC_KEY(@key)) `` — in the reference entries, the worked examples, and every window's directive list.

## [1.14.5] - 2026-07-16

**XBYTE mode-operand index forms; complementary-PWM dead-band**

### Added
- XBYTE table-size reference lists all ten mode forms, including the alternate high-bits index forms for the 128-, 64-, 32-, and 16-entry tables.

### Changed
- XBYTE mode operand: bit 1 is the index-form selector — 0 indexes the dispatch table from the bytecode's low bits, 1 from its high bits; the 256-entry mode ignores it.
- Complementary PWM for half-bridge drive is documented as a two-Smart-Pin technique: one pin per side, the low side inverted, with the dead-band produced in software so the high- and low-side active intervals never overlap.

## [1.14.4] - 2026-07-15

**Smart Pin scope filter range; XBYTE engine examples**

### Added
- Smart Pin scope mode (%11010): filter DC dynamic range documented (~5–6 bits, per selected Tukey/Hann filter)

### Changed
- XBYTE engine (`architecture/xbyte_engine.yaml`): the three programming examples are compile-verified — LUT entries carry the routine address in [9:0] with the SKIPF pattern in [31:10], and the interpreter arms XBYTE with `PUSH #$1FF` + `_RET_ SETQ #mode`; mode-operand bit 1 (`x`) is documented as undefined pending vendor confirmation

## [1.14.3] - 2026-07-14

**The DEBUG display windows, verified on silicon**

### Changed
- FFT `MAG`: a magnitude **gain** — it multiplies the plotted magnitude by 2^n, so a higher `MAG` draws a taller trace.
- FFT channel `grid`: a 4-bit field — bits 2 and 3 print the minimum and maximum as legend text.
- SPECTRO axes: at the default `TRACE $F`, time runs along X and frequency along Y; traces 0–3 are the ones that swap them.
- MIDI velocity: sets each key's fill **height**, with `COLOR` setting the hue. A velocity-0 Note-On releases the key.
- `PC_MOUSE`: LOGIC, SCOPE, SCOPE_XY, FFT and MIDI deliver **raw client pixels** to the P2 — the coordinate drawn beside the pointer is a display-side readout. Convert from pixels using the geometry you configured.
- SCOPE and SCOPE_XY packing: unpacked by default — each long you feed is one full 32-bit sample.
- PLOT `CARTESIAN`: the default origin is bottom-left, with y increasing **upward**.
- PLOT `OPACITY`: stored as a byte, so it wraps — `255` is the most opaque value.
- PLOT sprite orientation: three independent bits — flip-X, flip-Y, and transpose — so code 4 is a diagonal mirror and 5 and 6 are the 90° rotations.
- BITMAP `SPARSE`: draws each pixel as a round dot on a solid background fill, at `DOTSIZE` 4 or greater.
- BITMAP `RATE`: `-1` and `0` are creation-line shorthands (full frame / one scan line); at runtime, give `RATE` a positive count.
- BITMAP LUT: entries are black until `LUTCOLORS` loads the palette.
- TERM colors: the `GREEN` keyword resolves to `$09FF09`; the palette green is `$00FF00`. Control codes 0–10 and 13 act; 11, 12 and 14–31 do nothing.
- LOGIC `TRIGGER`: fires on `((sample XOR match) AND mask) == 0` — bits outside the mask are don't-cares.
- LOGIC channel definitions: the first number after a label is the channel **count**, so give a count before a color (`'CLK' 1 $00FF00`).
- `CLOSE`: a command in its own right — it takes several window names, runs after the rest of its message, and returns one of the 32 display slots.
- `SAVE`: the filename is required and comes last. In buffered mode, send `UPDATE` first so the frame you save is the frame you drew.
- `POS`: with no `POS`, the host places the window — supply it whenever the layout matters.
- `DLY`: comes last in a `DEBUG()` statement, and releases LOCK[15] while it waits.
- `DEBUG_MASK` and `debug[N]()`: available without a version directive.

## [1.14.2] - 2026-07-06

**Cooperative multitasking and ADC resolution, documented precisely**

### Changed
- Cooperative tasking: `TASKSPIN`'s expression return (the assigned task number, or -1 when no slot is free) and cog-local task IDs (each cog's top-level code runs as that cog's task 0, hardware-verified) are documented; the wait-with-yield idiom lives on `TASKNEXT`.
- Multitasking patterns use the real P2 idioms: the shared-memory pattern's `LOCKNEW`/`LOCKTRY`/`LOCKREL` locks, and the event-dispatcher's single-producer/single-consumer scope.
- ADC SINC-filter tables state resolution in nominal bits; ENOB is presented as the measured, hardware-characterized figure it is.

## [1.14.1] - 2026-07-05

**P_STATE_TICKS example demonstrates single-read state capture.**

### Changed
- P_STATE_TICKS (%10000): the high/low state-timing example reads each transition with one `RDPIN` call — bit 31 carries the state, bits [30:0] the tick count.

## [1.14.0] - 2026-07-04

**Application-note companion data now discoverable, plus hardware-verified smart-pin and event-wait accuracy.**

### Added
- Application-note companion data (P2AN001–004) discoverable in the knowledge base.
- Event-wait instructions (WAITSE, WAITCT, WAITPAT, WAITATN, and the rest): flag behavior documented for both the SETQ-armed timeout and the no-timeout free-clear.

### Changed
- Concurrent single-signal smart-pin measurement (frequency, period, duty) routes both A and B inputs.

## [1.13.3] - 2026-07-03

**ADC scope trigger register accuracy**

### Changed
- ADC Scope with Trigger (%11010): the trigger A/B values and filter select are documented in the X register (WXPIN), and RDPIN returns the 8-bit sample with the armed state in C.

## [1.13.2] - 2026-07-02

**Goertzel SINC2 usage constraint and overflow-safe unit conversions**

### Added
- GETXACC: the Goertzel SINC2 mode's constant-iteration requirement is documented — running at a power-of-two-relationship clock (or using SINC1) keeps the double-integration accumulators consistent, with the practical alternatives spelled out.

### Changed
- Microsecond-to-clocks conversions in the servo/PWM and timing examples use `MULDIV64`, so full-range inputs compute exactly through a 64-bit intermediate.

## [1.13.1] - 2026-07-01

**Complete, compiler-verified constant coverage across the smart-pin, streamer, and pin-configuration examples**

### Added
- Pin-configuration constants: the full set of WRPIN input/output configuration symbols — A/B input selection and combining, logic/Schmitt/level input modes, synchronous I/O, IN and output inversion, and drive-strength control — documented with values and bit patterns.

### Changed
- Every `P_*` and `X_*` constant across the smart-pin, streamer, and timing-measurement examples is a symbol the P2 compiler defines, so the examples compile exactly as shown.

## [1.13.0] - 2026-06-30

**Architecture decomposition layer gains a streaming domain, shared-bus patterns, and a sharper evaluation toolkit**

### Added
- A worked streaming/data-plane derivation (fast-ADC capture → buffered fan-out → dual display) — the data-plane counterpart to the robot-dog control-plane derivation
- A "shared-bus broker" pattern (one bus reached from many cogs via a resident arbiter cog + per-cog mailboxes) and an "N identical shared buses" replication guide
- A compiler object-image-deduplication reference (when a CON override forks an independent DAT region)
- A pin power-domain reference: I/O pins are powered in isolated groups of four (VIO/GIO), governing per-group ADC references
- An observability evaluation lens, a fan-out-publication data-flow contract, and heuristics for decimation placement, frame-pool sizing, and a forcing reason per cog; plus an as-built-audit practice

### Changed
- CORDIC Spin2 trig/coordinate methods document the compiler-verified multi-return call forms (QSIN/QCOS/ROTXY/POLXY/XYPOL)
- CORDIC per-cog ops-in-flight stated as a sourced derivation (54-stage pipeline ÷ 8-clock hub slot)
- Findability improvements (aliases + category registration) across the Spin2 object-model entries

## [1.12.0] - 2026-06-29

**P2 add-on board hardware coverage**

### Added
- Seven P2 hardware boards now documented, each with part number, accessory-header pin map, and electrical specifications: microSD Add-on (#64009), RTC Add-on (#64013), HD Audio Add-on Set (#64014), WX Wi-Fi Module (#32420), WX Adapter (#64007), Universal Motor Driver (#64010), and the Prop Plug Rev E programmer (#32201).
- RTC board (#64013) carries the NXP PCF8523 I2C address and complete register map covering timekeeping, alarm, CLKOUT, and clock-calibration work.
- HD Audio board (#64014) carries the AK5704 codec I2C address plus the P2 Smart-Pin DAC drive-strength scheme (four base impedance/voltage modes across one to four paralleled pins).
- WX Wi-Fi Module (#32420) carries its serial command protocol, baud-rate settings, and the P2 wireless-programming path through the WX Adapter.
- Add-on boards are findable by name and grouped under hardware categories for connectivity modules and programming tools.

## [1.11.2] - 2026-06-25

**CORDIC rotation, COGINIT, and LSTRING reference accuracy**

### Changed
- CORDIC vector rotation (QROTATE): the X coordinate comes from the D operand, the Y coordinate from the SETQ value, and the rotation angle from the S operand, with results retrieved via GETQX/GETQY.
- COGINIT loads 504 longs ($000–$1F7) from hub into the target cog's registers.
- LSTRING() documents its `{Spin2_v43}` version directive — the string composer is enabled once that directive (or later) leads the source file.

## [1.11.1] - 2026-06-25

**PASM2 reference accuracy: GETBRK, the program counter, and signed flag semantics**

### Changed
- GETBRK: complete per-flag-effect reference — cog internal status and the debug break code (WCZ), skip/XBYTE state and CALL depth (WC), and queued skip/XBYTE pattern detection (WZ), each with a worked example.
- Program counter: access documented as the return address saved by CALLD/CALL/CALLPA/CALLPB.
- Signed add and subtract: the C flag is documented as the true sign of the full-precision, overflow-corrected result.

## [1.11.0] - 2026-06-24

**Eval add-on board model and hub/LUT immediate-addressing contract**

### Added
- Eval add-on boards: a standardized, self-contained reference shape across the add-on board line, including a new HyperRAM/HyperFlash board.
- RDLUT/WRLUT: the plain-immediate address range (0–255) is documented, with full 512-long LUT access via register or PTRA/PTRB operands.
- Hub memory instructions (RDLONG/WRLONG, RDBYTE/WRBYTE, RDWORD/WRWORD, WMLONG): the shared plain-immediate addressing contract is documented.

## [1.10.1] - 2026-06-20

**Smart Pin reference depth and language accuracy, with new silicon-grounded detail**

### Added
- WRPIN: A/B input-selector encoding documented — relative-pin routing (±1..±3), own-OUT-bit select, and invert, the basis for clock-from-adjacent-pin wiring.
- USB host/device (%11011): full register layer documented — WXPIN config word, WYPIN line-state commands, the 16-bit receiver status word, and per-pin IN semantics.
- Smart-pin timing modes (%10000–%10011): the DIR=0 `Z` preload value is documented for each.
- DAC dither modes (%00010/%00011): the nominal, time-averaged nature of the 16-bit output is documented.
- Async serial transmit (%11110): the first-byte line-state behavior is documented with its pre-clear workaround.
- TASKCONT: task-continuation method documented.

### Changed
- Smart-pin usage patterns aligned with the per-mode register reference (repository, ADC, quadrature, initialization order).
- CORDIC, interrupt, and addressing-mode references aligned with the silicon documentation.
- Operator and precedence references aligned with Spin2 v55 (post-clear/post-set operators, ADDBITS/ADDPINS, P2 precedence ordering).
- Streamer pin-group and DEBUG SCOPE/PLOT references aligned with the silicon documentation.
- Edge module flash and PSRAM details aligned across the hardware comparison, selection, and compatibility references.

## [1.10.0] - 2026-06-18

**DEBUG display feed idioms and smart-pin example sequencing, hardware-verified**

### Added
- DEBUG display windows: window placement is optional — omit `POS` to let the display host auto-arrange windows without overlap; supply `POS` only for a fixed position.
- TERM: value display documented — substitute a value's decimal text into single-quoted window text with `` `(value) ``.
- LOGIC: `HOLDOFF` semantics documented — initial value, counter reset on a supplied count, and the bare-form no-op.
- MIDI: a velocity-0 Note-On does not release a key in this window; send an explicit Note-Off.
- Smart pin %00101 (transition output): a non-zero Y drives that many transitions; Y=0 holds the pin idle.

### Changed
- DEBUG display windows: channel and trigger setup (SCOPE, FFT) is a one-time configuration message sent after the window is created, separate from the create line.
- Smart-pin examples: unified initialization order across all modes — configure, enable, then operate (`WYPIN` follows enable).

## [1.9.1] - 2026-06-14

**DEBUG display directive accuracy across all nine windows**

### Added
- DEBUG display windows: per-window `CLOSE` directive documented for all nine windows (LOGIC, SCOPE, SCOPE_XY, FFT, SPECTRO, PLOT, TERM, BITMAP, MIDI) and the DEBUG statement reference — closes one named window, distinct from ending the whole DEBUG session.

### Changed
- DEBUG statement reference: formatter vocabulary documented as the working set (`UDEC`/`SDEC`, `UHEX`/`SHEX`, `UBIN`/`SBIN`, `FDEC`, `ZSTR`/`LSTR`, with size and value-only variants), cross-linked to the formatters overview; examples use the create-then-feed display syntax.
- DEBUG display directive parameters documented to the PNut v55 source: SCOPE_XY window size and POLAR `twopi` winding (0 vs −1), PLOT `SPRITEDEF`/`LUTCOLORS` palette sizing (supply the colors your pixels reference, up to 256).

## [1.9.0] - 2026-06-13

**Smart-pin and DEBUG accuracy, plus hardware findability**

### Added
- DEBUG string quoting: the single-quote rule for backtick display-command text (window `TITLE`, `SAVE`/layer filenames) versus the double-quote rule for data/formatter `debug()`, including the silent-failure case where a double-quoted display argument is dropped at runtime with no compile error.
- Hardware findability: natural-language `aliases:` on every hardware entry plus category browsing for development boards, Edge modules, carriers, add-on boards, and adapters, with the board/adapter compatibility matrix surfaced as the hub.

### Changed
- Smart-pin documentation aligned with the silicon: long-repository mode writes via WXPIN; ADC X[5:4] selects SINC2 sampling / SINC2 filtering / SINC3 filtering / bitstream capture; DAC-noise behavior and the mode-summary serial/counter labels.

## [1.8.0] - 2026-06-11

**DEBUG display windows: a complete PNut v55 directive reference for all nine visualizers**

### Added
- DEBUG display windows (`language/spin2/debug-displays/`): all nine visualizers — TERM, SCOPE, SCOPE_XY, FFT, SPECTRO, BITMAP, LOGIC, PLOT, MIDI — carry the PNut v55 directive surface: configuration and display directives with parameter ranges and defaults, the supported color and sample-packing modes, channel/geometry grammar, and a `not_supported:` block per window stating each window's real boundaries.
- SCOPE_XY window: XY / Lissajous / polar (rho-theta) display documented as its own window, including persistence-on-SAMPLES and the polar twopi/theta controls.
- Compile-verified examples for every window (all examples build under the pnut_ts v1.55.0 DEBUG compiler).

### Changed
- DEBUG display findability: natural-language `aliases:` on every window (e.g. "logic analyzer", "oscilloscope", "spectrogram", "piano keyboard"), a `spin2.debug_displays` category, and direct `related:` links from the DEBUG statement entry to all nine windows — so an agent querying by intent lands on the right window.

## [1.7.0] - 2026-06-11

**Decomposition reasoning layer: a generative method for cutting a P2 design across cogs, smart pins, and the parallel fabric**

### Added
- Decomposition reasoning layer (`architecture/decomposition/`): a generative method that derives a design's cog and resource boundaries from four forces — resource ownership, data-flow contracts, rate adaptation, and altitude layering — alongside the cross-cutting forces, a shared glossary, and an ordered first-contact procedure for approaching an unfamiliar build.
- Evaluation-vocabulary, resource-budget, and spatial-computing lenses for judging a decomposition (coupling, connascence, back-pressure, and pushing work to the autonomous pin edge).
- End-to-end worked derivation — a walking robot taken from first contact to a concrete cog map — showing the method applied in full.
- Four Spin2 implementation patterns, each compile-verified with pnut_ts: a latest-wins command mailbox with seq/ack handshake, a rate-domain decoupler, a slew/easing engine, and in-cog cooperative tasking.
- The layer is cross-linked with the existing Spin2 pattern library and the P2 architecture mental model, so an agent building a system reaches the method from where it already is.

## [1.6.3] - 2026-06-10

**Knowledge-base accuracy pass: PASM2 instructions, assembler directives, and clock/architecture entries aligned to compiler and silicon ground truth**

### Changed
- PASM2 instruction flags and timing aligned with the pnut-ts compiler and P2 Instructions CSV: signed add/subtract C is the sign of the result; conditional/event jumps and lock/hub-write instructions carry their variable timing; GETSCP, RDLONG, and the LOCK instructions carry their correct write and flag effects.
- NEXT/QUIT loop control documented as `NEXT level` / `QUIT level` (1-15, counting outward from the current loop).
- Assembler directives ORG, ORGF, ORGH, FIT, and BYTE/WORD/LONG/FILE documented to current compiler behavior: COG+LUT address ranges, auto-limits, hub-origin defaults and the $100000 ceiling, and filename rules.
- HUBSET clock-configuration operand map, crystal/cap and clock-source fields, and PLL examples aligned with the silicon documentation; XI direct-input limit is 200 MHz.
- GETCT documented as a 64-bit counter (WC selects the upper 32 bits); CORDIC QLOG/QEXP as base-2 log/antilog in 5:27 fixed-point.
- HUBEXEC value, XBYTE/EXECF LUT layout, chip-reset HUBSET mode, and smart-pin ADC gains (sqrt-10-spaced ladder) aligned with silicon.
- PASM2 encoding reference Flags column reflects each instruction's actual C/Z effects.

### Added
- DEBUG_END_SESSION behavior and AI-assisted-development purpose documented from the Spin2 v55 specification.
- Silicon errata for the SETQ-block / AUGS-AUGD interaction on PASM2 augment instructions.

## [1.6.2] - 2026-06-03

**Streamer NCO timing and mode-configuration coverage**

### Added
- Streamer mode table: immediate 4×8 / 2×16 / 1×32 and multi-DAC capture configurations now enumerated (`X_IMM_4X8_*`, `X_IMM_2X16_*`, `X_IMM_1X32_4DAC8`, `X_*P_*DAC*_WFBYTE`)

### Changed
- Streamer NCO frequency: SETXFRQ word, video pixel-rate tables, and DDS/Goertzel synthesis use the `$8000_0000` (2³¹) system-clock multiplier
- Goertzel analysis: SINC1/SINC2 mode selected at D[23]; SINC2 small-amplitude (±10) operation documented

## [1.6.1] - 2026-06-02

**Index integrity verification**

### Added
- Published index: each entry carries a SHA-256 content hash, letting consumers verify fetched content matches the index

## [1.6.0] - 2026-06-02

**XBYTE dispatch-mode control via SETQ and SETQ2**

### Added
- XBYTE engine: SETQ arms the persistent dispatch mode; SETQ2 sets a one-shot mode for the next bytecode, then reverts — the mechanism for two-table bytecode VMs
- SETQ / SETQ2: XBYTE mode-control role documented alongside their block-transfer use

## [1.5.1] - 2026-05-31

**CORDIC scale-factor and SETQ block-size accuracy**

### Changed
- CORDIC solver methods (ROTXY, POLXY, XYPOL): scale-factor correction documented — results are not scaled by the CORDIC gain
- SETQ/SETQ2 block moves: 512-long cog/LUT transfer limit and full-width 32-bit Q value documented

---

## [1.5.0] - 2026-05-31

**Source-grounded accuracy pass: pin protection, silicon errata, and DEBUG display windows**

### Added
- I/O pin electricals: absolute-maximum input voltage, internal protection diode, and series-resistor handling for reading 5 V signals (`architecture/io_pin_timing.yaml`)
- Silicon errata: SETQ/SETQ2 block-transfer and AUGS augmentation interactions with intervening ALTx/AUGS/AUGD instructions
- PASM2 idioms discovery index

### Changed
- DEBUG display windows documented: PLOT (vector/raster drawing), LOGIC (sample capture with mask/match trigger), MIDI (piano keyboard), and the PC_KEY/PC_MOUSE host-input commands
- QSIN/QCOS: three-argument `(length, step, stepsInCircle)` form, examples compile-verified
- Condition codes: complete `IF_` alias roster
- BIT/DIR/DRV/OUT/FLT: C and Z flag effects
- Streamer XZERO and REP-in-hub-execution behavior

---

## [1.4.4] - 2026-05-26

**RCFAST clock specification sourced to P2 Datasheet**

### Changed
- RCFAST clock entry: min/typical/max specification (20/24/30 MHz) sourced from P2 Datasheet electrical characteristics

---

## [1.4.3] - 2026-05-26

**Alias terms discoverable via `p2kb_find`**

### Changed
- Alias terms (RCFAST, RCSLOW, PLL, and ~120 others) are discoverable via `p2kb_find` — the index includes synthetic entries that map alias names to their canonical targets

---

## [1.4.2] - 2026-05-26

**RCFAST architectural contract + smart pin counter modes**

### Added
- RCFAST boot-time clock contract: documented on SPI Flash Boot (cog_clock state), Boot Pattern Selection (cross-cutting note for all ROM paths), and Flash Loader Case Study (RCFAST-locked, clock-mode-agnostic SPI rate technique)
- Clock System search aliases: RCFAST, RCSLOW, PLL, CLKFREQ, CLKMODE, XI, XO, HUBSET

### Changed
- RCFAST frequency: 20-30 MHz across process/voltage/temperature
- Smart Pin modes %10100, %10101, %10110, %10111: canonical Spin2 constant names (P_PERIODS_HIGHS, P_COUNTER_TICKS, P_COUNTER_HIGHS, P_COUNTER_PERIODS) and aligned semantic descriptions
- Smart Pin mode %10111 example: 3-pin canonical idiom for exact frequency and duty-cycle calculation

---

## [1.4.1] - 2026-05-24

**Boot ROM coverage + flash loader case study**

### Added
- Boot ROM subsystem (`architecture/boot-rom/`): three boot paths, P59-P61 pattern table with Edge module DIP-switch mapping, ROM contents inventory
- P2 Monitor and TAQOZ Forth: entry sequences and documented capabilities
- Flash loader case study: annotated reference to compiler-embedded `flash_loader.spin2`, cataloging 15 PASM2 techniques
- PASM2 idiom files: halt-and-fault-response, self-modifying-code, pin-control, scratch-storage
- Instruction enhancements: XINIT chunking, RDFAST/WRFAST pairing rules, ADDPINS encoding, streamer/SCK lockstep math
- P2 Knowledge Base MCP: recommended integration documented across all AI-facing guides (README, CLAUDE-QUICKSTART, AI-PROMPT-PATTERNS, ai-reference guides)

---

## [1.4.0] - 2025-09-26

**Debug formatter coverage + PASM2 constants + manifest expansion**

### Added
- Debug formatters: 52+ underscore-protocol formatters documented
- PASM2 constants: TRUE, FALSE, POSX, NEGX, PI
- Configuration symbols: 25+ entries (DEBUG_BAUD, _CLKFREQ, etc.)
- SDEC() and SDEC_() lookup paths documented
- Manifest coverage: 249 entries

---

## [1.0.0] - 2025-08-15 🎉

### Major Milestone: V2 Extraction Complete - 80% P2 Coverage Achieved

This release represents the first production-ready version of the P2 Knowledge Base, providing comprehensive documentation for AI-assisted Propeller 2 development.

### Added

#### 🤖 AI-Optimized Reference System
- **Complete AI reference structure** at `/ai-reference/v1.0/` with machine-readable JSON
- **PASM2 instruction reference** - All 491 instructions with encoding, timing, and semantics (64% complete semantics)
- **SPIN2 language specification** - Complete operators, precedence table, and core language constructs  
- **P2 hardware architecture model** - COGs, Smart Pins, memory model, and peripheral documentation
- **AI discovery manifest** (`.ai-manifest.json`) with usage hints and capability descriptions
- **JSON schema validation** for all reference files ensuring data integrity

#### 📚 User Documentation
- **Terminal Window User Manual** - Comprehensive guide for P2 terminal interface and debugging workflows
- **Single-Step Debugger Manual** - Complete debugging procedures and practical workflows
- **AI Privacy Guide** - Guidelines for responsible AI usage with P2 development
- **Training handout** - Condensed privacy guide for workshop distribution

#### 🔧 Development Infrastructure  
- **Source validation framework** with JECCS methodology (Conflicts, Questions, Consistency, Quality, Source documentation)
- **Comprehensive extraction pipeline** processing official Parallax documentation
- **Community source integration** including p2docs.github.io validation
- **Defensive archiving system** with backup and recovery procedures

#### 📦 Release Artifacts
- **Download archives** in `/releases/archives/`:
  - Complete repository archive
  - AI-only reference subset  
  - User manuals subset
- **Release documentation** with detailed feature descriptions
- **Project methodology documentation** for future development

### Source Processing Completed

#### ✅ Primary Sources (100% Processed)
- **P2 Silicon Documentation** - Complete hardware specification extraction
- **PASM2 Instruction Spreadsheet v35** - All 491 instructions cataloged and validated
- **PASM2 Official Manual Draft** - 9,174 lines extracted with style guide analysis
- **SPIN2 Language Documentation** - Complete operator and language construct processing
- **P2 Boot Process Documentation** - Complete startup sequence specification

#### ✅ Community Sources Validated
- **p2docs.github.io** (Ada's documentation site) - Hardware errata and architectural insights documented
- **Forum extractions** - Community knowledge integrated where appropriate

### Technical Achievements

#### Coverage Metrics
- **PASM2 Instructions**: 491 total identified, 315 with complete semantics (64%)
- **SPIN2 Language**: 100% operator coverage, complete precedence table
- **P2 Architecture**: Complete COG model, Smart Pin overview, memory architecture
- **Hardware Features**: Boot ROM, CORDIC, Streamer/FIFO, Debug system
- **Overall Completeness**: 80% (up from 55% in V0.1)

#### Quality Assurance
- **Zero contradictions** between processed sources
- **Comprehensive cross-referencing** between related documentation
- **Source lineage tracking** with page/section references
- **Community validation** against real-world P2 usage

### Process Improvements

#### Development Methodology
- **Question exhaustion planning** - Sprint planning complete when no questions remain
- **Defensive Todo-MCP procedures** - Task state protection with automatic backup
- **Sprint filtering protocols** - Focused execution with scope management
- **Session recovery procedures** - Robust handling of interruptions

#### Documentation Standards
- **AI-optimized formatting** for LLM consumption
- **Trust level categorization** (verified, community, unknown)
- **Structured JSON** with validation schemas
- **Educational progression** from beginner to advanced concepts

### Repository Structure

```
P2-Knowledge-Base/
├── ai-reference/v1.0/           # 🤖 Machine-readable P2 reference (NEW)
│   ├── instructions/            # Complete PASM2 instruction set
│   ├── language/               # SPIN2 language specification  
│   ├── architecture/           # P2 hardware model
│   └── schemas/                # JSON validation schemas
├── documentation/manuals/       # 📚 User manuals (NEW)
│   ├── terminal-window-manual.md
│   └── debugger-manual.md
├── documentation/guides/        # 📖 Development guides (NEW)
│   └── ai-privacy-guide-v1.0.md
├── engineering/ingestion/sources/extractions/  # 📄 Processed source documents
├── releases/archives/           # 📦 Distribution packages (NEW)
└── tools/                      # 🛠️ Development utilities
```

### Breaking Changes
- **Repository structure** reorganized for v1.0 - previous `/ai-reference/v0.1/` deprecated
- **JSON schema** format standardized - older formats may not validate
- **File naming** conventions standardized across all documentation

### Performance
- **Extraction efficiency** improved 300% through defensive procedures
- **Context management** optimized for LLM token usage
- **Archive processing** streamlined with batch operations

### Security
- **AI Privacy Guide** establishes responsible usage guidelines
- **Source validation** prevents malicious or incorrect information propagation
- **Backup procedures** protect against data loss during operations

### Community Impact
- **Open source** MIT license for maximum accessibility
- **Educational focus** supporting P2 learning at all levels
- **AI-ready format** enabling automated code generation assistance
- **Community contributions** pathway established

### Known Limitations
- **176 PASM2 instructions** still need complete semantic documentation
- **Smart Pin modes** require detailed configuration examples
- **Advanced CORDIC operations** need expanded coverage
- **Inter-COG communication** patterns need comprehensive examples

### Migration Guide
- **From v0.1**: Update references to `/ai-reference/v1.0/` directory structure
- **JSON consumers**: Validate against new schemas in `/ai-reference/schemas/`
- **Documentation users**: New manuals available in `/documentation/manuals/`

### Acknowledgments
- **Parallax Inc** and **Chip Gracey** for P2 architecture and documentation
- **P2 Community** for validation, feedback, and community knowledge
- **Ada** for maintaining p2docs.github.io community documentation
- **Contributors** to forums, OBEX, and community resources

---

## [0.1.0] - 2025-08-13

### Added
- Initial repository structure and foundational documents
- Basic extraction framework for P2 documentation
- Preliminary PASM2 instruction processing
- Project planning and methodology documentation

### Infrastructure
- Git repository initialization
- Directory structure establishment
- Basic documentation templates

---

## Release Download Links

- **[v1.0.0 Complete Archive](./releases/archives/p2-knowledge-base-complete-v1.0.0.tar.gz)** - Full repository
- **[v1.0.0 AI Reference](./releases/archives/p2-knowledge-base-ai-only-v1.0.0.tar.gz)** - AI-optimized subset
- **[v1.0.0 User Manuals](./releases/archives/p2-knowledge-base-manuals-only-v1.0.0.tar.gz)** - Documentation subset

## Version Support

| Version | Status | Support Level | End of Life |
|---------|--------|---------------|-------------|
| 1.0.x   | ✅ Active | Full support | TBD |
| 0.1.x   | ⚠️ Legacy | Security only | 2025-12-31 |

For more information, see [Releases](https://github.com/ironsheep/P2-Knowledge-Base/releases) and [Contributing Guidelines](./CONTRIBUTING.md).