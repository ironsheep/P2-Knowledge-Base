# DeSilva PASM2 Tutorial Manual - Changelog

## v3.0.11 (2026-12-31)

**Hub and CORDIC timing, smart-pin waits, and the multi-cog examples.**

### Added

- **Eval Board LED reminders** (Chapter 1): the first blinker and the fading experiment say what LEDs that light on a low pin will show
- **What a restarted cog still holds** (Chapter 1): old LUT contents, its hardware stack and some event flags
- **LUT RAM in a cog running Spin2** (Chapters 9, 13): only the first 16 longs are free
- **Circular FIFO buffers** (Chapter 9): a block is 64 bytes, and the buffer starts on a long boundary
- **Hub data from hub code** (Chapter 10): reads take 9–26 clocks and writes 3–20
- **Two limits to respect** (Chapter 12): a block copy must fit its cog buffer, and timed intervals must be shorter than one counter wrap
- **Continuous synchronous transmit** (Chapter 14): its first word goes in while DIR is low
- **Smart-pin events** (Chapter 15): when to wait on a level, when to arm an edge, and when not to clear an old event

### Changed

- **The multi-cog blinker** (Chapter 2) runs one cog for each LED, and says how to use more LEDs and which pins to avoid
- **The counter exercise** (Chapter 2) gives each of its seven cogs a long in hub memory reserved for it
- **Both multi-cog programs** (Chapter 2) set their clock to 200 MHz
- **The light chaser** (Chapter 8) runs on a row of LEDs that you wire up yourself
- **Waiting on a smart pin** (Chapters 14, 15) asks whether IN is high, so a byte that came early is not missed
- **Smart-pin and pin-edge events** (Chapter 15) come right after the event modes, ahead of the interrupt constants
- **The ring buffer** (Chapter 16) waits when it is full, and needs no lock for one writer and one reader
- **Page layout**: short listings stay in one piece, comments line up, and Goal, Hint and Success Check each start a line

### Fixed

- **The `##` gotcha** (Chapter 1) gives 50 million clocks for a 0.25-second `WAITX` at 200 MHz
- **`COGINIT()`** (Chapter 1) returns a negative number when no cog is free, so test the result with `< 0`
- **The hub figure** (Chapter 2) shows a wait of at most 7 clocks for a hub turn
- **Hub timing** (Chapters 9, 10, 12, 13, Appendix A): reads take 9–16 clocks and writes 3–10
- **`send_byte`** (Chapter 3) waits on the transmitter's busy flag, which `RDPIN` returns in C
- **The instruction figure** (Chapter 3) says that a label names a place, and keeps its captions apart
- **DAT block rules** (Chapter 3): symbols have up to 30 characters, `RES` goes last, and `FILE` takes a bare name from the source folder
- **`STRING()` and `LSTRING()`** (Chapter 3): the example shows what each one stores and prints the string
- **The fast copy** (Chapter 3) ends with `RET`, and the complete DAT example declares its counter
- **Condition prefixes** (Chapter 6) govern the instruction they are written on
- **CORDIC results** (Chapters 5, 7) are held, not queued: read them at the pace you issued them
- **CORDIC facts** (Chapters 6, 7): four instructions rotate a point, logarithms are base 2, and other microcontrollers can have CORDIC hardware
- **The tone generator** (Chapter 7) centers its output, keeps to 48 kHz, and expects its pin to be running as a smart-pin DAC
- **`DRVNOT` with `WCZ`** (Chapter 8) puts the old OUT bit in C
- **The streamer setup** (Chapter 9) gives `SETXFRQ` a fraction of the clock and makes the pins outputs
- **A plain `JMP`** (Chapter 10) reaches anywhere in hub
- **Interrupt setup** (Chapters 11, 15) loads `IJMPx` before it enables the interrupt
- **The button watcher** (Chapter 11) starts at `ORG 0`, because it runs in its own cog
- **Loop timing** (Chapter 12): the `REP` loop takes half the time of the traditional loop, and each copy loop states its clocks per long
- **LUT sharing** (Chapter 13): the reader clears the ready flag first, because the LUT keeps old values
- **The PWM reset examples** (Chapter 14) set both the frame length and the clocks per step
- **PWM modes** (Chapter 14) drive the pin on and off; sawtooth and triangle describe the counter inside
- **The `WRPIN` figure** (Chapter 14) shows every field whole and at its true width
- **The ADC example** (Chapter 14) waits for each sample and discards the first two
- **The event-mode figure** (Chapter 15) agrees with the table beside it: `%10x` is IN low, `%11x` is IN high
- **Table 15.1** (Chapter 15), the `EVENT_*` constants, has a title
- **`EVENT_XMT`** (Chapter 15) means the streamer took an `XCONT` or `XZERO` command
- **Cogs sharing a pin** (Chapter 16): a cog's OUT bit counts only where that cog's own DIR bit is set
- **The Serial Host and Serial Device boards** (Appendix A) are USB boards
- **Pointers to other chapters and manuals** lead to the right place, and the index lists more of the chapters that teach each instruction
- **The cover's color key** lists only the colors the book uses

## v3.0.10 (2026-11-06)

**Hub-symbol fragments say where they apply.**

### Fixed

- **Hub addresses** (Chapters 2 and 3): `##hubsymbol` and `##@hubsymbol` are for a PASM-only file; in a Spin2 object, pass the address in with `@`, through PTRA

## v3.0.9 (2026-10-05)

**Every example does what its comments say, and every number matches the 200 MHz clock the book assumes.**

### Added

- **A Rev C note on the 64-bit `GETCT`** (Chapter 12): keep one cog of each group you use running from start-up
- **Mailboxes say what they can and cannot carry** (Chapters 2, 16): one writer, one reader, one message; the reader's clear can race the next write
- **The CORDIC pipeline rule**: keep hub reads and writes out of the fill and the drain, or results come back wrong with no warning
- **A `SETSE` edge can be missed**: a byte that arrived before `SETSE` ran has already raised IN — check it with `TESTP` first

### Changed

- **The fast screen clear fills with an immediate value** (Chapter 4) and fits the hub; a register there copies cog registers
- **A conditional instruction whose condition is false costs two clocks**, whatever it would have cost to run
- **The CORDIC batch and spiral examples run as described**: register-only fill and drain, and a spiral that stays on screen
- **The servo, streamer and audio-filter examples run as described**: servo pulses timed from the frame start, `RDFAST` feeding the streamer, `SAR` for signed samples
- **A 2 KB block move goes through the LUT** with `SETQ2`
- **Timing constants are given at 200 MHz** throughout Chapters 14 and 15
- **`QDIV` is unsigned**; `MUL` gives the full 32-bit product of two 16-bit values; `RFLONG`, `QROTATE` and `QDIV` timings match the silicon
- **The Edge modules carry 16 MB of flash** (and 32 MB of PSRAM on the P2-EC32MB); the mini breakout brings out 40 pins
- **Power saving comes from `WAITINT`**, and hub-exec code space is bounded by the 512 KB hub
- **A labelled data definition is a global label**, so it starts a new local-label scope; unlabelled data does not
- **The `GETCT` timing examples agree**: the difference of two back-to-back `GETCT`s includes 2 clocks of measurement overhead
- **An unaligned long that crosses a hub long boundary costs one extra clock** (Chapter 4)
- **`P_OE` goes on every smart-pin output mode** — but not on a plain cog DAC pin, where that bit picks the DAC channel instead
- **The UART examples' baud word**: `WXPIN` takes the clock divisor in the upper half, bits-minus-one in the lower; the transmitter waits two clocks after `WYPIN`
- **Smart pins are configured while DIR is low**, and a `WRPIN` with DIR high gives unpredictable behavior
- **`QFRAC` states its range**: D less than S; use `QDIV` for a quotient of 1 or more
- **A `QROTATE` with no `SETQ`** is a polar-to-cartesian conversion with Y = 0 (the spiral example)
- **The lock example's `lock_id` comment says to claim the lock with `LOCKNEW` first**
- **Hub addresses in PASM use `##label`** where a 9-bit immediate cannot reach
- **What `_clkfreq` alone assumes**: a 20 MHz crystal with the PLL worked out; with no clock declaration, a non-DEBUG program runs on RCFAST
- **Reading eight pins is one `INA` read and a mask**, not a pin-by-pin `TESTB` loop
- **A literal `#` LUT address reaches only 0-255**; 256-511 go through a register
- **The serial receiver's start-bit test is `if_nc`**: the line idles high and the start bit is low
- **`main_app` waits on an empty mailbox** and clears the slot with `WRLONG #0` once the message is collected
- **The interrupt example sets `IJMP1`** to its handler before the main code carries on
- **The block-fill exercise hints at the right tool**: a block `WRLONG` with an immediate first operand fills, while a register first operand copies cog registers
- **Small wording matches the instruction set**: nine everyday instructions, `RET` as a 4-clock branch, and `MERGEB` merging the bits of bytes
- **Smart-pin mode counts read "any of the other smart pin modes"**, and the reset step reads "configure only while DIR is low"
- **The index points at the chapters that teach each topic**
- **A hub-exec branch costs 13+ clocks** in the Chapter 12 loop timing; the summary credits `REP` with zero-overhead loops, `SKIP` with shared code paths

## v3.0.8 (2026-09-22)

**A lock nobody claimed spins forever, a counter target fires once the counter has passed it, and the Eval board lights its LED the other way round.**

### Added

- **Claiming a lock comes before using one** (Chapter 16): one cog calls `LOCKNEW`, checks C for an empty pool, and publishes the number it got through a mailbox, and every cog — including that one — works from the number it was given
- **`LOCKTRY` clears C for two different reasons** — somebody else holds the lock, *or* the lock was never allocated — and the code cannot tell them apart, so a retry loop on an invented lock number spins quietly forever. Only the holding cog may `LOCKREL`; any cog may `LOCKRET` it to the pool; and a DEBUG build has already taken lock 15
- **The Edge modules and the Eval board light their LEDs the opposite way round** (Chapter 1): driving the pin high lights an Edge module's LED, while the Eval board's buffer inverts, so a low drives it on. The blinker works either way, and every `drvh #56  ' LED on` in the book reads as "LED off" on an Eval board
- **`coginit(-1, ...)` also asks for hub-exec** — bit 5 is set along with the pair request — so the two cogs it spends begin executing the address handed to them as though it were a hub program, which a cog-exec DAT blob is not

### Changed

- **`WAITCT1`/`WAITCT2`/`WAITCT3` wait until CT has *passed* the target**, the hardware asking whether CT minus CT1 has gone positive: a target set in the past fires the instant it is waited on, and one more than 2³¹ clocks away reads as already gone by. Build targets with `ADDCT1` from a fresh `GETCT` and keep them modest
- **A symbol may be up to 32 characters**, demonstrated on a name that is exactly 32 and squeaks through
- **A taken branch costs at least four clocks**, the pipeline having to refill, in the cog-execution comparison
- **The fade example's `WAITX` comment states the per-step delay** — 5 ms, and about 1.3 s across all 256 steps — and the async-serial `bit_time` divides the 200 MHz clock the chapter runs at
- **Each example's labels are unique within it**, so the `_RET_`, PTR-expression and FIFO listings assemble as printed

## v3.0.7 (2026-09-10)

**How you actually pull a line high on this chip, and the cog-launch idiom that costs you a second cog.**

### Changed

- **Pin Basics — and Chapter 1's first-blink aside, which had promised pull-ups the chip does not have** — now say the P2 has no separate pullup/pulldown resistors and shows what to do instead: give the pin a resistive drive strength (`P_HIGH_15K`) and *drive* it high (`DIR=1, OUT=1`) for a 15 kΩ path to VIO — with the warning that leaving DIR low makes the pin a floating input and the pull do nothing

### Added

- **`-1` is not "any free cog"** (Starting Cogs): the P1 idiom reaches COGINIT as `$FFFF_FFFF`, whose low six bits read `%111111` and start an even/odd **pair**, returning the even one — `COGEXEC_NEW` is the symbol that means "any free cog", and `-1` is what comes *back* when a launch fails

## v3.0.6 (2026-08-16)

**An honest platform comparison, and the multi-cog hazard that costs a debugging session.**

### Added

- **"Two cogs touching the same pin"** (Chapter 16): DIR and OUT are OR'd across cogs, so two drivers produce a result resembling neither, unreported
- **`RQPIN`** named as the safe multi-cog pin read
- **The RP2350 (Pico 2)** joins Appendix A's platform table, with PIO compared: a state machine is a restricted resource, a cog a full processor
- **The software axis** (Appendix A): two languages to learn, a library situation not comparable to an ESP32's, a smaller ecosystem, a higher cost of entry
- **The P2 Architect's Guide** in Further Reading: this manual teaches how to write PASM2, that one what belongs in which cog

### Changed

- **Appendix A argues from growth**: the eighth job on one processor changes the timing of the seven already there; per-cog, it does not
- **The library discussion** states the cost plainly — you write more code yourself, and what changes is the *kind* of hours
- **Smart pins** end the scramble for a pin that supports your function; the pinmux conflict goes, the resource conflict stays, and Chapter 16 teaches it
- **The interrupt comparison** (Chapter 11): a dedicated timer and a careful scheme reach the same precision; the argument is what that scheme costs
- **Timing claims are the ones silicon supports**: a cog's timing does not shift because another cog got busy, and today's measurement holds next week
- **The parallel-processing pitch** (Preface) names what goes away — deciding which task gets the processor — and points at Appendix A for the cost
- **Acknowledgments** credit deSilva, Chip Gracey and the P2 community; the production note describes AI-assisted authorship in deSilva's style, every example compiled

## v3.0.5 (2026-08-11)

**Worked examples that run as written** — the smart-pin and serial examples assemble and behave as their text describes, and Chapter 1 tells you which pin your board's LED is on.

### Fixed
- Chapter 1 "Experiment 3: Fading": the LED fades, ramping over about 1.3 seconds
- Smart-pin examples drive their pins (`P_OE`), including PWM and the configuration-order example
- Async serial transmit and receive examples assemble as printed
- Quadrature example reads its B phase from the next pin up (`P_PLUS1_B`)

### Added
- **"Which Pin Is *Your* LED?"** (Chapter 1): LED pins differ by board — P56/P57 on the P2 Edge Module, **P38/P39** on the 32MB PSRAM Module
- **"Why Your LEDs Glow When You Touch Them"** (Chapter 1): the onboard LEDs are buffered, so a floating buffer input switches them on
- `P_OE` introduced in Chapter 1 where the first smart pin appears
- Smart Pin Quick Reference (Chapter 14): `P_OE` in the recipe, the Golden Rule, and marked on every output mode
- Chapter 1 states what the fading experiment looks like: a ramp to full, then a snap back to dark
- LED pin table covers the P2 Eval Board (#64000) too, and names the LED switch position (ON)


## v3.0.4 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this manual, including commercially, with attribution and under the same terms.


## v3.0.3 (2026-07-11)

**A technical-accuracy pass**: instruction semantics, timing, and the worked examples verified against the P2 silicon documentation and the current compiler.

### Changed
- PASM2 behavior and timing read as the silicon defines them, the CORDIC is one solver the cogs share through hub slots, `MUL` is a 16×16→32 multiply, and the RCFAST oscillator runs at a nominal ~24 MHz.

### Fixed
- The `TESTP` WZ result reflects the pin state as the silicon reports it, and the async-serial transmit recipe drives its output pin (`P_OE`): so these worked examples behave as the text describes.

## v3.0.2 (2026-07-07)

**A naming refinement and three event-encoding corrections**: an example titled for what it teaches, and event-table entries that match the silicon.

### Changed
- The dedicated-cog servo example is titled "Real-World Example: Dedicated-Cog Servo Control," and its lead-in describes the timing as rock-steady. Accurate framing for a focused teaching example; no code changed.

### Fixed
- Event-table encodings match the silicon: `SETSE` selector `%000` is the LUT read/write & hub-lock event, `EVENT_INT %0000` reads "an interrupt occurred," and `EVENT_QMT %1111` reads "read with no CORDIC result available."

## v3.0.1 (2026-06-25)

**Accuracy re-audit, typography refresh, and a companion example library**: every code example compile-checked against the current compiler, with a presentation pass on the shared manual platform.

### Changed
- Refreshed typography for a cleaner, more consistent look across the manual.
- A companion example library collects ready-to-run versions of the manual's early programs (first blink, multi-cog blink, hub counters).
- The smart-pin recipe (Ch 14) enables the pin (DIRH) before writing the Y parameter (WYPIN): the one ordering correct for every mode, and the ordering the trigger and serial modes require.
- Every PASM2 and Spin2 example compiles against the current compiler, using P2 instructions and current Spin2 syntax: in-range immediates, absolute (`#\`) long jumps, DAT-label string addresses (`##@label`), the `{Spin2_v43}` directive for the `BYTE()`/`LONG()`/`LSTRING()` composers, long-aligned DAT data, and labels clear of instruction and keyword names.

### Fixed
- Quantitative values match silicon: smart pins offer 32 modes, CORDIC results (including QDIV) arrive 55 clocks later, the cog uses a 5-stage pipeline, and random hub access takes 9–16 clocks.
- CORDIC sine/cosine results are full-scale-signed, with $7FFF_FFFF representing 1.0.
- The cog reads one shared 64-bit system counter via GETCT, with its own CT1/CT2/CT3 compare targets for timed events.
- The servo clamp uses FGE for the lower limit and FLE for the upper limit.
- Reading a pin works regardless of its direction.
- The cover's code-color legend reads: green = PASM2, blue = Spin2, teal = multi-cog, purple = CORDIC, red = antipattern.
- Cross-references resolve to the right chapters: the smart-pin pointer to Chapter 14, and the Chapter 12 preview to the LUT memory, smart pins, and event-driven topics of Chapters 13–15.

## v3.0.0 (2026-06-10)

**Content re-audit on the shared presentation platform**: every technical claim re-verified against the current P2 Knowledge Base, delivered on the common P2 manual presentation platform.

### Instruction Semantics

- MUL/MULS: 16×16→32 multiply; QMUL is unsigned
- MERGEB: bit-merge, the inverse of SPLITB
- QLOG/QEXP: base-2 logarithm and 2^x
- OUTH/OUTL: set the OUT bit only, leaving pin direction unchanged

### Timings and Values

- QDIV result latency is 55 clocks; CORDIC angle resolution and spiral rotation angles match the silicon
- Random hub-access timing is 9–16 clocks; the FIFO is 19 stages deep
- COG load size is 504 longs ($000–$1F7), with a 496-instruction code ceiling

### Code Examples

- LOCKTRY spin-locks retry on failure with the correct carry polarity
- QVECTOR examples pass Y as the S operand; a COGINIT-passed value is read from PTRA with MOV
- The SKIP example uses LSB-first bit order, and the servo-frame loop terminates
- SETSE edge/level modes, the EVENT_XRL description, the ADC sample period, and the PWM/streamer setup examples verified against the silicon

### Presentation

- Figures and tables are numbered with captions and collected in Lists of Figures and Tables; long tables and code blocks carry continuation markers across page breaks

---

## v2.2.0 (2026-05-23)

**Periodic release**: Hub-exec timing accuracy, expanded pedagogical structure across Chapters 4-6 and 13-15, and consistent Your Turn block rendering throughout.

### New Content

- Chapter 4 (Hub Connection): Your Turn experiments, Common Gotchas, What We've Learned, Coming Up Next, Have Fun! closer
- Chapter 5 (Mathematics): Medicine Cabinet quick-reference plus the four closing sections
- Chapter 6 (Flags and Decisions): Medicine Cabinet plus the four closing sections
- Chapters 13-15 (LUT Memory, Smart Pins Orientation, Event-Driven Programming): closing trio added (What We've Learned, Coming Up Next, Have Fun!)
- Chapter 3: ALTx hub-exec compatibility sidetrack confirming all 11 ALTx instructions work identically in cog-exec and hub-exec
- Chapter 12: GETCT overflow Pitfall callout covering the ~21.5-second 32-bit CT wrap at 200 MHz, with 64-bit-capture and work-with-deltas strategies

### Enhanced Accuracy

- Chapter 10 (Hub Execution): sequential hub-exec code runs at 2 clocks/instruction; only branches pay the 13+ clock refill cost
- Chapter 12 (Optimization): RDLONG, WRLONG, DJNZ timing tables show both cog-exec and hub-exec ranges
- Chapter 12: REP-in-hub-exec note explains the 13+ clock per-iteration cost from the hidden return-jump
- Chapter 7 (CORDIC) sprite rotation example uses PTRA post-increment idiom
- Chapter 13 (LUT Memory) SETQ2 example uses correct destination operand syntax
- Chapter 12 (Optimization) REP and loop unrolling examples use canonical hub-access patterns
- Chapter 12: WRLUT 32-bit constant uses `##` augmented immediate
- Code-block comments use native PASM2/Spin2 syntax throughout

### Throughout

- Your Turn exercise boxes render with consistent styling across all chapters
- Tutorial voice tightened in Chapters 7-16 to match the conversational register established in Chapters 1-6

---

## v2.1.0 (2026-01-30)

**Code Example Accuracy** - Relative jump offsets corrected for augmented instructions.

### Chapter 1 - Your First Spin

- LED blinker example: JMP offset corrected to account for hidden AUGS instructions generated by `##` immediates

---

## v2.0.0 (2026-01-23)

**Code-Verified Release** - All code examples verified against YAML Knowledge Base instruction definitions. Address space documentation hardened through systematic claim verification.

### Part II: Core Skills (Chapters 5-8)

#### Chapter 5 - Mathematics
- CORDIC timing: All code comments verified at 55 clocks (hardware-exact)

### Part III: Advanced Topics (Chapters 9-12)

#### Chapter 9 - Streaming
- FIFO examples: Audio processing and filter pipeline examples demonstrate correct single-direction pattern (FIFO for read, PTRA for write)

#### Chapter 10 - Hub Execution
- Address thresholds: Hub execution boundary documented as ≥$400
- Memory map: Complete address space summary ($000-$1FF COG, $200-$3FF LUT, ≥$400 Hub)

#### Chapter 12 - Optimization
- CORDIC overlap examples: Timing comments verified at 55 clocks throughout

### Part IV: System Integration (Chapters 13-16)

#### Chapter 11 - The Propeller Way
- COGINIT: Reaction timer example uses correct SETQ + 2-operand pattern

#### Chapter 16 - Multi-COG
- COGINIT: Medicine Cabinet example uses correct SETQ + 2-operand pattern

### Verification Notes

**Verification Sources:**
- YAML Knowledge Base: `deliverables/ai/P2/language/pasm2/*.yaml`
- QROTATE, QMUL, MUL, SETQ, COGINIT, REP instruction definitions
- Silicon Documentation v35

**Methodology:**
- Systematic claim extraction from document text
- Cross-reference against YAML instruction definitions
- Red-flag phrase scanning ("automatically", "eliminates") for hallucination detection

---

## v1.1.0 (2025-12-12)

**Audit-Verified Release** - Comprehensive audit with user feedback review (14 items) and mnemonic validation against PNut_TS compiler database and YAML Knowledge Base.

### Part I: Foundations (Chapters 1-4)

#### Chapter 1 - First Blink
- Clock configuration: Clarified P2 boots at ~20MHz RC, examples assume 200MHz

#### Chapter 2 - Understanding COGs
- Register classification: Documented dual-purpose (496-503) vs special-purpose (504-511) registers
- COG launch: Clarified COGEXEC_NEW behavior with 8-COG system

#### Chapter 3 - Instructions
- Relative jumps: Clarified `$-4` addresses longs (not instruction count)
- REP instruction: Corrected byte count in block copy example (256 longs = 1024 bytes)
- **NEW**: `_RET_` prefix documentation - conditional return prefix for any instruction
- **NEW**: `FILE` directive - importing external binary data files into DAT blocks
- **NEW**: String and data generation methods - `@"text"`, `STRING()`, `LSTRING()`

#### Chapter 4 - Memory
- Hub access timing: Documented 2-9 clock range for random access
- Screen buffer example: Updated to 320x240 resolution (fits 512KB hub)

### Part II: Core Skills (Chapters 5-8)

#### Chapter 5 - Mathematics
- MUL instruction: Documented as 16x16→32 unsigned multiply
- 64-bit multiplication: Documented QMUL+GETQX/GETQY CORDIC pattern
- Fixed-point math: Updated example to use CORDIC for full precision

#### Chapter 7 - CORDIC
- QROTATE syntax: Verified D=X coordinate, S=angle parameter order throughout
- Angle constants: Corrected $0100_0000 = ~1.4° (1/256 rotation)

### Part III: Advanced Topics (Chapters 9-12)

#### Chapter 9 - Streaming
- FIFO throughput: Documented up to 1 long per clock sustained rate
- FIFO pipeline: Clarified single-direction operation (read OR write, not both)

#### Chapter 10 - Hub Execution
- Timing characteristics: Clarified branch vs linear code performance

#### Chapter 11 - The Propeller Way
- Pin waiting: Updated to P2 TESTP+loop and SETSE/WAITSE patterns
- Low-power waiting: Documented WAITSE/WAITCT for COG sleep

#### Chapter 12 - Optimization
- Hub access timing: Corrected RDLONG (9-16 clocks) and WRLONG (3-10 clocks)
- DJNZ timing: Documented branch penalty (2 or 4 clocks)
- PTR expressions: Corrected addressing mode examples

### Part IV: System Integration (Chapters 13-16)

#### Chapter 13 - LUT Memory
- LUT sharing mechanism: Documented SETLUTS write-copying from neighbor COG
- Memory comparison table: Corrected hub RAM timing to 2-9 clocks

#### Chapter 15 - Events
- Interrupt setup: Documented SETSE+EVENT_SE pattern for pin-triggered interrupts
- SETINT syntax: Verified single-operand form with EVENT_* constants
- **NEW**: Complete EVENT_* constants reference table (16 event sources with values and descriptions)

#### Chapter 16 - Multi-COG
- COGINIT syntax: Documented 2-parameter form with SETQ for PTRA

### Presentation

- Code block colors aligned with IDE conventions (Propeller Tool, Spin Tools IDE):
  - PASM2 blocks: Green color family
  - Spin2 blocks: Blue color family
  - Multi-COG blocks: Teal color family (distinct from Spin2)

- Pedagogical environment colors with semantic associations:
  - Medicine Cabinet: Tan/beige theme (band-aid association for "remedy/help")
  - Your Turn: Amber theme (attention, action)
  - Sidetrack: Rose-red theme (distinct warm color)
  - Interlude: Orange theme (warmth, storytelling)

- Antipattern code blocks: Clear red theme (`#FFEBEE` / `#E53935`) for unmistakable "warning/wrong" semantic

- Antipattern div structure fixed (Chapters 13, 15): WRONG code renders in red, RIGHT code renders in green PASM2 blocks

- Base font size changed from 12pt to 11pt (matches P2 Assembly Language Manual)

- PDF navigation: Table of Contents entries fully clickable (both title and page number navigate to chapter)

- Page break improvements:
  - Medicine Cabinet and Interlude boxes request 40% page height before starting
  - Section/subsection headings stay with following content (no orphaned headings)

- Markdown formatting fixes:
  - 52 lists now have required blank line after lead-in text
  - 2 LaTeX diagram commands (WRPIN, SETSE bit fields) properly wrapped for Pandoc
  - Code block line length standardized to 75 characters max

### Verification Notes

**Sections Verified Correct:**
- All P_* Smart Pin mode constants
- SETSE mode bit patterns
- OUTA/DIRA register usage
- Bulk LUT load SETQ2 pattern

**Sources Used for Verification:**
- PNut_TS Instruction Database
- P2KB YAML Knowledge Base
- P2 Instructions v35 - Rev B_C Silicon CSV
- Silicon Documentation v35
- Spin2 Language Manual v51a

---

## v1.0.0 (2025-12-11)

Initial community review release.

- 16 chapters covering P2 PASM2 fundamentals
- DeSilva pedagogical style environments (Medicine Cabinet, Your Turn, Sidetrack, etc.)
- 5-color code block system for different code types
- Comprehensive index and cross-references
