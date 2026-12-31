# P2 Generated Documents

> PDF documents generated from the P2 Knowledge Base.


[![License: CC BY-SA 4.0](https://img.shields.io/badge/license-CC%20BY--SA%204.0-brightgreen.svg)](https://creativecommons.org/licenses/by-sa/4.0/)

These documents are licensed **CC BY-SA 4.0**: share and adapt them, including
commercially, with attribution and under the same terms.

## About These Documents

This documentation is produced differently than traditional technical manuals. These are built with **AI assistance under human direction**. The AI work is structural: drafting, organizing, and carrying facts across from the documentation we've ingested. What goes into a manual, how it's organized, and what's worth saying are human calls, as are the source curation and the review.

**Our process emphasizes source fidelity:**
- Source material is rigorously gathered from official Parallax documentation, datasheets, and authoritative community references
- Code examples are compiled and validated using `pnut_ts` wherever possible
- Content is cross-referenced against the project's structured YAML knowledge base

**What this means for community review:**

Because these documents are AI-assisted, the issues you may encounter differ from traditionally authored manuals. Watch for:

- **Plausible but incorrect details.** Specifications that sound right but aren't (wrong clock cycles, flag behaviors, register addresses)
- **Overgeneralization.** Statements presented as universal that have exceptions or edge cases
- **Missing practitioner context.** Technically accurate but lacking the practical insight experienced users know
- **Logic errors in examples.** Code that compiles but doesn't behave as described
- **Terminology drift.** Nearly-correct terms that could mislead

**Your expertise is essential.** This review process depends on practitioners who know the Propeller 2 to catch what automated validation cannot. If something looks wrong, seems incomplete, or contradicts your experience, **[report it via the Issues page](https://github.com/ironsheep/P2-Knowledge-Base/issues)**.

## How These Documents Are Built, and Why You Can Trust Them

Two short companion reads go deeper on the questions every reviewer asks:

**[Why You Can Trust What's in These Manuals](WHY-YOU-CAN-TRUST-THESE-MANUALS.md)**: how a fact gets *into* a manual and how we check it. Jump to: [checked against the silicon](WHY-YOU-CAN-TRUST-THESE-MANUALS.md#checked-against-the-silicon) · [we audit our own work](WHY-YOU-CAN-TRUST-THESE-MANUALS.md#we-audit-our-own-work) · [when you report a problem, it ships](WHY-YOU-CAN-TRUST-THESE-MANUALS.md#when-you-report-a-problem-it-ships).

**[How These Manuals Are Made, and How They Stack Up](HOW-THESE-MANUALS-ARE-MADE.md)**: the craft, measured honestly against how the best reference manuals in the world are produced. Jump to: [the bar we measured against](HOW-THESE-MANUALS-ARE-MADE.md#the-bar-how-the-best-reference-manuals-get-made) · [where we go past a printed book](HOW-THESE-MANUALS-ARE-MADE.md#where-we-go-past-what-a-printed-book-can-do) · [where we don't match them yet](HOW-THESE-MANUALS-ARE-MADE.md#where-we-dont-match-them-yet).

## Documents in Community Review

Nine documents are available now for community technical review, along with seven application notes. We welcome feedback on accuracy, completeness, and clarity. (PDF links download the file directly.)

### [Getting Started with the Propeller 2](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2-Getting-Started-Guide.pdf)
**Meet the Chip, Read Its Code, Put It to Work** · *Version 1.0.5*

The friendly on-ramp to the Propeller 2, the orientation layer that sits below the reference manuals. It builds a mental model of the chip (eight cogs, smart pins, the CORDIC solver, the streamer, the memory tiers, and boot), teaches you to read P2 code (Spin2 and PASM2 structure), and puts it to work with hands-on, compile-clean examples, then points you to the reference manuals for depth and to the *P2 Architect's Guide* for whole-system design. Migration sidebars throughout call out what's the same, changed, or new coming from the Propeller 1.

*December 2026 - Community Review Edition* | [Changelog](DOCs/p2-getting-started-guide-changelog.md) | [Example Library (ZIP)](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/p2-getting-started-guide-src.zip)

### [P2 Assembly Language Reference Manual](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2-Assembly-Language-Manual.pdf)
**Complete PASM2 Instruction Set Documentation** · *Version 3.1.13*

The definitive reference for P2 assembly language programming. Documents all PASM2 instructions with accurate syntax, encoding tables, behavior descriptions, and practical examples. Organized alphabetically for quick lookup, with comprehensive coverage of directives, special registers, and predefined constants. Includes architectural foundation chapters on execution models, instruction formats, flags, timing, and hardware integration.

*December 2026 - Community Review Edition* | [Changelog](DOCs/p2-assembly-language-manual-changelog.md)

### [P2 Assembly Programming](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2-PASM-deSilva-Style.pdf)
**A Human-Centered Approach to Parallel Processing** · *Version 3.0.11*

This tutorial follows in the footsteps of deSilva's legendary P1 Assembly Tutorial, bringing the same approachable, hands-on teaching style to the Propeller 2. Starting with a blinking LED and progressing through cog architecture, hub memory, CORDIC math, Smart Pins, and multi-cog coordination, this manual makes PASM2 genuinely enjoyable to learn. Written with the philosophy: "Learn by doing, celebrate progress, have fun!"

*December 2026 - Community Review Edition* | [Changelog](DOCs/p2-pasm-desilva-style-changelog.md) | [Example Library (ZIP)](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/p2-pasm-desilva-style-src.zip)

### [P2 Streamer Programming Guide](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2-Streamer-Programming-Guide.pdf)
**Comprehensive Reference for Propeller 2 Streamer Hardware** · *Version 1.1.5*

An introduction to the P2 streamer, the DMA-like engine that moves data between hub RAM, pins, and DACs, built to make a genuinely tricky part of the chip make sense. Covers every streamer mode (immediate, RDFAST/WRFAST, RGB video, ADC sampling, DDS/Goertzel), NCO timing and frequency calculation, DAC channel routing and pin control, and application patterns for video output, high-speed serial, and signal processing. Includes a complete mode encoding table and a clickable index.

*December 2026 - Community Review Edition* | [Changelog](DOCs/p2-streamer-programming-guide-changelog.md)

### [P2 Debug Window Manual](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2-Debug-Window-Manual.pdf)
**See What Your Program Is Doing: Nine Display Windows for the Propeller 2** · *Version 1.1.6*

The complete guide to the P2's nine DEBUG display windows: TERM, BITMAP, PLOT, LOGIC, SCOPE, SCOPE_XY, FFT, SPECTRO, and MIDI. Documents every window's directives, parameters, ranges, and defaults, with a worked, software-only example in each chapter (thermal heatmap, PI control-loop strip chart, glitch capture, motor run-up, and more) that runs on a bare P2 board with no wiring. Integration chapters cover packed-data high-rate transfer, multiple windows and PASM debugging, host keyboard and mouse input, and live control and status panels. Results confirmed on real P2 hardware are marked where they appear. Includes a downloadable example library of 34 compile-clean Spin2 programs.

*December 2026 - Community Review Edition* | [Changelog](DOCs/p2-debug-window-manual-changelog.md) | [Example Library (ZIP)](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/p2-debug-window-manual-src.zip)

### [P2 I/O & Smart Pins User Guide](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2-IO-and-Smart-Pins-User-Guide.pdf)
**Complete P2 Pin I/O and Smart Pin Reference** · *Version 1.0.13*

The complete reference for the Propeller 2's pin I/O and Smart Pins, working up from direct pin control through the smart pin architecture to all 32 smart pin modes. Chapters organized by function (digital, pulse/transition, NCO, PWM, DAC, serial, timing, counting, period/frequency, ADC, repository, USB) give register-level configuration, worked Spin2 and PASM2 examples, and a "where you'd use this" framing, with hardware-grounded coverage of the details that bite: init ordering, IN-flag handshakes, data justification, and measurement math. Reference appendices provide a task-oriented intent index, the full P\_ constant tables, a formulas reference, mode-comparison charts, a troubleshooting guide, a complete 32-mode register reference, and FPGA board differences. Includes a downloadable library of 15 compile-clean Spin2 example programs.

*December 2026 - Community Review Edition* | [Changelog](DOCs/p2-io-and-smart-pins-user-guide-changelog.md) | [Example Library (ZIP)](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/p2-io-and-smart-pins-user-guide-src.zip)

### [The P2 Architect's Guide](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2-Architect-Guide.pdf)
**Thinking in Cogs, Pins, and Forces** · *Version 1.1.3*

The design-and-realization companion to the reference manuals, picking up where *Getting Started with the Propeller 2* leaves off. It follows a project in the order it runs: getting it off the ground (choosing hardware and buses, spending the pin budget, getting the parts to talk), then **deriving** the software architecture from physical forces rather than guessing it (which cog owns what, how the pieces talk across the gaps, how mismatched rates are matched), then building and shipping the pieces that cut names, and finally walking the whole process again with an AI agent at your side. It teaches a method, not a catalogue. Its two worked derivations are demonstrations on deliberately different hardware, never templates, and it's grounded throughout in the P2 Knowledge Base and in real, hardware-verified projects.

*December 2026 - Community Review Edition* | [Changelog](DOCs/p2-architect-guide-changelog.md)

### [P2 Interpreters & Emulators Guide](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2-XBYTE-Programming-Guide.pdf)
**Skip Patterns, Bytecode Dispatch, and the XBYTE Engine on the Propeller 2** · *Version 1.1.3*

The complete guide to the Propeller 2's XBYTE hardware bytecode engine: the skip family (SKIP/SKIPF/EXECF), the FIFO bytecode stream, and LUT dispatch that together let one indexed jump select and run a handler with no software in the loop. It works up from what the engine is, through the three decisions that settle whether your project can actually take it — most P2 emulators land one rung short of the full engine, and the guide says plainly why — to building on it: a minimal custom virtual machine, that same machine grown until its dispatch table has to work for a living, and a compact, illustrative CPU emulator, with chapters on servicing guest interrupts, prefix bytes and alternate tables, and using the engine beyond interpreters to parse protocols and drive displays. Written in two registers, a warm teaching layer for the concepts and a precise reference layer for the tables, encodings, and configuration bits, and grounded throughout in the P2 documentation, the knowledge base, and worked community code. Includes a downloadable library of three compile-clean Spin2 example programs.

*December 2026 - Community Review Edition* | [Changelog](DOCs/p2-xbyte-programming-guide-changelog.md) | [Example Library (ZIP)](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/p2-xbyte-programming-guide-src.zip)

### [P2 Single-Step Debugger Manual](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2-Single-Step-Debugger-Manual.pdf)
**Observe and Control Your Running P2 Code** · *Version 1.0.3*

A complete working guide to the Propeller 2's built-in single-step debugger — the on-chip debugger that halts your program at an exact instruction and shows you every register, flag, and byte of memory as it stands at that moment. Written for anyone building with `pnut-ts -d` and running in PNut-Term-TS, from a first breakpoint through multi-cog and interrupt work. It teaches the debugger window twice over, deliberately: a guided tour walks the display region by region so the wall of numbers becomes a set of places you know, then a command reference gathers the whole interaction set in one place to look up — every key and Ctrl combination, every left- and right-click by region, and every wheel step in both cog and hub modes. That interaction set is stated from the debugger's own code and confirmed on real P2 silicon, down to the details that cost an afternoon when they are missing: which four regions actually read the mouse button, why `Ctrl+D` is not the DEBUG toggle, and why some hover hints are deliberately blank.

*December 2026 - Community Review Edition* | [Changelog](DOCs/p2-single-step-debugger-manual-changelog.md)

### Application Notes

Worked, task-specific companions to the reference manuals. Each pairs a focused technique with compile-clean, runnable code.

#### [Measure an Absolute Voltage in Microvolts on a P2 Pin](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN001.pdf)
**Application Note P2AN001 · Single-Pin Instrumentation ADC** · *Version 1.0.7*

Read an absolute voltage in microvolts on a single P2 pin using only the built-in smart-pin sigma-delta ADC, no external converter. It measures the chip's own internal references alongside the pin and takes a ratio, so the drift those readings share cancels out, then scales it by the supply voltage you measure to give a result in volts. One clean base measurement comes first, then a small catalog of techniques to choose among: three pins for lower noise, a filter cascade that hands you every rate at once, a series resistor to read above 3.3 V, and power-line averaging to reduce 50/60 Hz hum, plus a reference eight-channel design. Every worked program compiles clean and runs on a bare P2 board with one to three jumper wires.

*December 2026 - Community Review Edition* | [Changelog](DOCs/p2an001-changelog.md) | [Example Library (ZIP)](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN001-src.zip)

#### [CORDIC for Real Work](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN002.pdf)
**Application Note P2AN002 · Hardware Math on the P2** · *Version 1.0.6*

Put the Propeller 2's shared hardware CORDIC solver to real work, the engine that turns a rotation, a sine, a square root, or a full 64-bit multiply into a single queued operation with a fixed latency. Six runnable recipes to choose among: distance and heading, point rotation, circle layout, sine and cosine waves, 64-bit-safe fixed-point scaling, and pipelining in batches of up to seven operations, plus a field-oriented motor-control reference design. Every recipe checks against a closed-form answer you can derive by hand, with no bench instruments: multiply, divide and square root match it exactly, the rest within a stated tolerance.

*December 2026 - Community Review Edition* | [Changelog](DOCs/p2an002-changelog.md) | [Example Library (ZIP)](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN002-src.zip)

#### [Generate Analog Waveforms and Audio on a P2 Pin](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN003.pdf)
**Application Note P2AN003 · DAC & Analog Signal Generation** · *Version 1.0.3*

Turn a single P2 pin into a 16-bit audio-quality analog output using only the built-in smart-pin DAC, no external converter. It dithers the pin's 8-bit DAC to an effective 16 bits and paces it from the smart pin's own sample clock, so a continuous signal is just the right sequence of numbers delivered on time. One shared output stage comes first, then five recipes to choose among: sample playback and waveform synthesis from a DDS phase accumulator, deliberate dither-mode and RC-filter choice for effective resolution, a real-time ADC-to-DAC passthrough, and multi-voice mixing with stereo panning, plus a 32-stream reference ceiling. Every worked program compiles clean and runs on a bare P2 board, with a one-jumper known-answer check that proves the whole signal path with no bench gear.

*November 2026 - Community Review Edition* | [Changelog](DOCs/p2an003-changelog.md) | [Example Library (ZIP)](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN003-src.zip)

#### [Read Real-World Sensors by Frequency, Rotation, and RC Timing on a P2 Pin](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN004.pdf)
**Application Note P2AN004 · Frequency / Rotation / RC-Timing Measurement** · *Version 1.0.4*

Read a resistive, capacitive, light, or rotary sensor directly on a single P2 pin. The smart pin times, counts, or decodes the signal in hardware and the cog just reads the answer, with no external counter or ADC. One shared idea comes first, then three runnable instruments to choose among by what you're reading: an RC-decay reader that times a capacitor's discharge through a photocell, thermistor, or pot; a light-to-frequency reader that turns a TSL235R's output frequency into an irradiance with a reciprocal frequency counter; and a drop-in quadrature-knob instrument with detent normalization, preset, a range clamp, and a debounced button. Every worked program compiles clean and runs on a bare P2 board. The encoder self-verifies with two jumper wires and a known-answer detent count, while the analog recipes carry no invented readings and defer their absolute calibration to a hardware pass.

*November 2026 - Community Review Edition* | [Changelog](DOCs/p2an004-changelog.md) | [Example Library (ZIP)](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN004-src.zip)

#### [Run Several Cooperative Jobs in One P2 Cog](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN005.pdf)
**Application Note P2AN005 · Cooperative Multitasking with Spin2 TASK Methods** · *Version 1.0.3*

Run several cooperative jobs in one cog with Spin2's TASK methods. Each job runs until it voluntarily yields, so they take turns with no preemption and no locks. One shared idea comes first, then four runnable recipes to choose among by need: a two-task round-robin that blinks two LEDs at independent rates from a single cog, a cooperative yield that keeps a second job responsive inside a long computation, halt/resume flow control where a consumer pauses and wakes its producer, and a live task dashboard with a clean shutdown. Every worked program compiles clean under the P2 toolchain and runs on a bare board; live scheduling behavior is described from the language documentation and defers its bench confirmation to a hardware pass. The modern replacement for the hand-coded PASM coroutine.

*December 2026 - Community Review Edition* | [Changelog](DOCs/p2an005-changelog.md) | [Example Library (ZIP)](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN005-src.zip)

#### [Size Cog and Task Stacks, and Catch Overflow Before It Corrupts Memory](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN006.pdf)
**Application Note P2AN006 · Sizing Cog & Task Stacks** · *Version 1.0.2*

Size the stack buffers that new cogs and cooperative tasks need, where an undersized stack silently overwrites hub memory with no hardware trap. One shared idea comes first (fill the stack with a known pattern and watch a sentinel just past its end), then four runnable recipes: instrument a new-cog stack against overflow, find the high-water mark and right-size, pinpoint which routine overran the stack, and size a cooperative task's stack. Built around a small MIT-licensed stack-check utility that ships in the example library; every recipe compiles clean under the P2 toolchain. The companion to the cooperative-multitasking note.

*October 2026 - Community Review Edition* | [Changelog](DOCs/p2an006-changelog.md) | [Example Library (ZIP)](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN006-src.zip)

#### [Share Data Between Cogs Without Ever Reading It Half-Written](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN007.pdf)
**Application Note P2AN007 · Data Structures with the New Language Facilities** · *Version 1.0.4*

Spin2's STRUCT facility gives the P2 real records: named, typed, packed fields you reach by name instead of juggling parallel arrays. Within one cog that's a convenience; across cogs it's a design question, because a single hub long is written atomically but a multi-field record is not. One shared idea comes first (write the record's fields, then flip one long that publishes them), then six runnable recipes: an in-cog record and array, a lock-free ring buffer, a latest-wins mailbox, a lock-guarded multi-writer queue, a whole record packed into one atomically-published long using the newer member bitfields, and computed member offsets with OFFSETOF for the places raw addressing is unavoidable. Every cross-cog claim is confirmed on real P2 silicon with two cogs actually contending, each discipline measured against a deliberately-broken version of itself. The first document to cover the STRUCT facilities Spin2 has added since records arrived.

*November 2026 - Community Review Edition* | [Changelog](DOCs/p2an007-changelog.md) | [Example Library (ZIP)](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/P2AN007-src.zip)

## Iron Sheep Tool Guides

**These are not community-review documents.** The manuals above are P2 references built
from the knowledge base and put in front of practitioners to be checked. What follows is
different in kind: a guide to a tool **Iron Sheep Productions builds**, written by the
people who build it, describing the tool as it currently ships.

The practical differences are worth stating, because they change what you should do with
the document:

- It **tracks the tool's releases**, not a review cycle. Its version moves when the tool
  moves, and it is written against a stated build.
- It is about **software we own**, not about P2 silicon, so there is no Parallax source to
  check it against — and none of the AI-assistance caveats above apply the same way. Its
  authority is the tool's own code.
- **Report problems to the tool's own repository**, not to the document issue tracker
  above. A wrong keystroke in the guide and a wrong keystroke in the program are usually
  the same bug, and it belongs where the fix goes.

It ships here because it is a P2 document — the tool exists to download to a P2 and watch
one run — and that is the shelf a P2 developer looks on.

### [PNut-Term-TS User Guide](https://raw.githubusercontent.com/ironsheep/P2-Knowledge-Base/main/deliverables/documents/DOCs/PNut-Term-TS-User-Guide.pdf)
**The Cross-Platform Downloader, Terminal, and Debug Display for the Propeller 2** · *Version 1.0.1*

The operating guide for PNut-Term-TS — the downloader, serial terminal, and `debug()` display
in one program that runs the same way on Windows, macOS, and Linux. It replaces Parallax Serial
Terminal, hosts the debug display windows and the single-step debugger, and does all three
without requiring a particular operating system. The guide forks by intent after a shared
orientation: one opening places the tool in your workflow, then the reading splits into the GUI
path and the headless command-line path, so you follow only the half you work in. Downloading is
the P2's own boot protocol, so a binary from any toolchain runs here — PNut and `pnut-ts` images
carry their own serial rate and are detected automatically. Three subjects get extra room because
each one costs real time when guessed at: the exit codes as a contract a script can branch on,
the Debug Logger as a window onto the log rather than the log itself, and the naming rule that
decides whether a display window ever appears.

*November 2026* · Tracks **PNut-Term-TS v1.0.7** | [Changelog](DOCs/pnut-term-ts-user-guide-changelog.md) | [Report a tool or guide issue](https://github.com/ironsheep/PNut-Term-TS/issues)


## The Full Documentation Set

Beyond the documents in review above, here is the complete planned set, so you can see where the whole library is headed. Titles and scope of the not-yet-released items may still evolve.

### In Development & Planned

The rest of the set, in production or on the drawing board:

#### Application Notes in Planning

Further worked companions under consideration:

- **Extended-Precision Integer Math.** 64/96/128-bit integer math built from the carry-chain instructions
- **Fixed-Point Math on the P2.** Fractional math without a floating-point unit
- **Data Structures with the New Language Facilities.** In-cog and cross-cog queues, lists, and FIFOs
- **USB Device/Host with Smart Pins.** Building a working USB device or host on the smart pins


## Reporting Issues

Found an error or have feedback? We appreciate your help improving these documents!

**[Report a Document Defect](https://github.com/ironsheep/P2-Knowledge-Base/issues/new?template=document_defect.yml)**: use this when you found an error and know (or can reference) the correct information. Include page number, nearest heading, and source reference.

**[Provide Document Feedback](https://github.com/ironsheep/P2-Knowledge-Base/issues/new?template=document_feedback.yml)**: use this for suggestions, unclear content, missing information, or when something seems wrong but you're not sure of the fix.

For issues with AI-generated code or the underlying YAML/JSON knowledge base, see:
- [AI Defect Report](https://github.com/ironsheep/P2-Knowledge-Base/issues/new?template=ai_defect_report.yml) : when AI generates incorrect P2 code
- [AI Content Defect](https://github.com/ironsheep/P2-Knowledge-Base/issues/new?template=ai_content_defect.yml) : errors in YAML/JSON knowledge base files


## Generation

Documents are generated using PDF Forge from markdown sources we've authored.

---

*Built with intention for the P2 community*
