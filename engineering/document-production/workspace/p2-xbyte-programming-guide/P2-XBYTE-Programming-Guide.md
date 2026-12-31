```{=latex}
% Banner image at top (full width) with drop shadow for visual balance
\begin{tcolorbox}[
  enhanced,
  boxrule=1.5pt,
  colframe=gray!60,
  colback=white,
  drop shadow southeast,
  shadow={3pt}{-3pt}{1mm}{black!15},
  left=0pt, right=0pt, top=0pt, bottom=0pt,
  width=\textwidth,
  arc=0pt,
  outer arc=0pt
]
\includegraphics[width=\linewidth]{inbox/assets/book-artwork.png}
\end{tcolorbox}

\begin{center}
\vspace{0.35cm}
{\fontsize{36}{42}\selectfont\bfseries \DocTitle\par}
\vspace{0.3cm}
{\Large\itshape \DocSubtitle\par}
\vspace{0.35cm}
{\large \DocDate\par}
\vspace{0.2cm}
{\large\color{blue}Version \DocVersion\par}

\vspace{0.1cm}
\begin{tcolorbox}[
  colback=gray!5,
  colframe=gray!40,
  boxrule=1pt,
  width=0.85\textwidth,
  center,
  title={\bfseries\color{black} Guide Organization},
  colbacktitle=gray!15,
  coltitle=black
]
\textbf{The P2's Hardware Bytecode-Execution Engine}

\vspace{0.08cm}
{\footnotesize
\begin{minipage}[t]{0.45\textwidth}
\textbf{Part I: The Landscape}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item Why Emulate on the P2
\item What This Kind of Emulation Asks of You
\end{itemize}
\vspace{0.03cm}
\textbf{Part II: Dispatch on the P2}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item Understanding XBYTE
\item The Skip Family
\item The Bytecode Stream
\item LUT Dispatch
\end{itemize}
\vspace{0.03cm}
\textbf{Part III: Choosing Your Rung}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item The Three Decisions
\item What Will Hurt — A Guest-CPU Survey
\end{itemize}
\vspace{0.03cm}
\textbf{Part IV: The XBYTE Engine}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item The Dispatch Cycle
\item Arming XBYTE
\item Table-Size \& Compression Modes
\item Bytecode Routines
\item Debugging XBYTE
\end{itemize}
\end{minipage}%
\hfill%
\begin{minipage}[t]{0.50\textwidth}
\textbf{Part V: Building Interpreters and Emulators}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item A Minimal Custom VM
\item Growing the VM
\item A Tiny CPU Emulator (6502)
\item Servicing Guest Interrupts
\item Prefixes and Alternate Tables
\item XBYTE Beyond Interpreters
\end{itemize}
\vspace{0.03cm}
\textbf{Part VI: Reference}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item Instruction Reference
\item Configuration Constants \& Patterns
\end{itemize}
\vspace{0.03cm}
\textbf{Part VII: Appendices}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item A: XBYTE Quick Reference
\item B: Instruction Encoding Summary
\item C: Further Implementations
\item D: Troubleshooting
\item Index
\end{itemize}
\end{minipage}
}
\end{tcolorbox}
\vspace{0.05cm}

{\small Iron Sheep Productions, LLC\par}
{\small P2 Knowledge Base Project\par}
\end{center}

\clearpage
\pagestyle{fancy}

\tableofcontents
\clearpage
\listoffigures
\clearpage
```

# Copyright and License

```{=latex}
\markboth{}{}
```

Copyright © 2026 Iron Sheep Productions, LLC and Parallax Inc.

This work is licensed under the Creative Commons Attribution–ShareAlike 4.0 International License (CC BY-SA 4.0).

You are free to:

- **Share** — copy and redistribute the material in any medium or format
- **Adapt** — remix, transform, and build upon the material for any purpose, even commercially

Under the following terms:

- **Attribution** — You must give appropriate credit, provide a link to the license, and indicate if changes were made.
- **ShareAlike** — If you remix, transform, or build upon the material, you must distribute your contributions under the same license as the original.

To view the full license, visit: https://creativecommons.org/licenses/by-sa/4.0/

### Trademarks

Parallax, Propeller, Spin, and the Parallax logo are trademarks of Parallax Inc. This license grants permissions under copyright only; it does not grant rights to use these trademarks, and adapted or redistributed copies must not imply endorsement by, or official status with, Iron Sheep Productions, LLC or Parallax Inc.

## Acknowledgments

This guide would not exist without the contributions of many individuals and organizations:

**Parallax Inc.** for creating the Propeller 2 microcontroller and providing the comprehensive reference documentation that forms the foundation of this work.

**Chip Gracey** for the design of XBYTE, the skip family, and the LUT/FIFO hardware, and for maintaining the detailed silicon documentation that defines their behavior.

**The P2 Community** for the interpreters, virtual machines, and CPU emulators whose real-world use proves what the engine makes possible.

## Sources

This guide draws on the following primary sources:

- **Parallax Propeller 2 Documentation v35 - Rev B/C** (Chip Gracey, Parallax Inc.) — the XBYTE dispatch cycle, overhead figures, table-size and compression modes, and the F bit
- **P2 Instructions v35 - Rev B/C Silicon** (Parallax Inc.) — the instruction table, for `_RET_` and branching instructions
- **P2 Knowledge Base YAML** (Iron Sheep Productions / P2 Knowledge Base Project) — the XBYTE engine reference and the per-instruction encodings for the skip family, the FIFO read instructions, and SETQ/SETQ2

## How to Use This Guide

This guide serves developers building interpreters, virtual machines, and CPU emulators on the Propeller 2. It assumes familiarity with P2 cog/hub/LUT architecture, basic PASM2, and the hub FIFO (`RDFAST` and the `RFxxxx` reads).

**Structure:**

- **Part I (The Landscape)** builds the picture before any mechanism — what this kind of emulation is, why the P2 is unusually good at it, and what it will ask of you. It names no P2 machinery. Read it first; skim it if you have built emulators before.
- **Part II (Dispatch on the P2)** teaches the machinery that *both* dispatch approaches share — XBYTE in outline, the skip family (SKIP/SKIPF/EXECF), the bytecode stream, and LUT dispatch. It is named for the machinery rather than the engine on purpose.
- **Part III (Choosing Your Rung)** is the decision. With the machinery understood, it walks the three-rung dispatch ladder and surveys what each classic guest CPU will cost you. **Most P2 emulator authors land on rung 2 — hand-rolled dispatch — and this Part is where you find out whether you are one of them.**
- **Part IV (The XBYTE Engine)** is the engine reference for a reader whose decision landed on rung 3: the dispatch cycle, arming, the table-size and compression modes, the rules a bytecode routine follows, and how to debug a hardware dispatch loop.
- **Part V (Building Interpreters and Emulators)** builds, in order of difficulty: a minimal VM, that same VM grown with a shared body, variables and a branch, a tiny 6502, guest interrupts, prefix bytes, and then the same engine used well outside interpreters.
- **Part VI (Reference)** is quick lookup for the instructions and the configuration bits.
- **Part VII (Appendices)** holds the quick-reference cards, the encoding summary, pointers to community implementations, and troubleshooting.

The 6502 emulator in Part V is deliberately **tiny and illustrative** — enough to show the technique end to end, not a faithful or complete emulator. Three programs in this guide are complete and compile: the minimal VM of Chapter 14, the grown VM of Chapter 15, and the display-list engine of Chapter 19.

### Three ways in

**Path 1 — you are new to dispatch on the P2.** Read Part I, then Part II, then Part III, in order. That is the shortest route to knowing what XBYTE is and whether you want it. Part IV becomes reference material you return to; Part V is where you build.

**Path 2 — you have a project in mind.** Go to the **Intent Index** below, find the thing you are building, and start where it points. Come back to Part III before you commit to an approach — it is the Part that will tell you to *not* use the full engine, which is the answer for more projects than not.

**Path 3 — you have a specific question.** Part IV is the engine reference and Part VI is the instruction and configuration lookup. **Appendix A** is the quick-reference card: the dispatch cycle, every table-size operand, and the arming checklist. If you know the mechanism and want the numbers, start there and ignore the rest of the book.

## The engine in brief

This page gives the whole mechanism in one place, before the detail.

**XBYTE is a hardware bytecode dispatch loop.** Once armed, the cog repeats a cycle you never write: fetch the next byte from the hub FIFO, use it to index a table in LUT RAM, and jump to the handler that entry names — carrying a skip pattern that tailors the handler as it runs. Your handler ends in `RET`, and that return is what triggers the next fetch. There is **no loop body**, because the loop is hardware.

The shortest cycle costs **8 clocks, 6 of them overhead** (Chapter 9), against 13 for the tightest equivalent written by hand. That margin — 5 clocks on every bytecode — is the reason to use the engine, and Chapter 7 is where you decide whether it applies to you.

Arming takes four steps, and the shape rarely varies (written for a PASM-only file; §5.1 gives the rule for a Spin2 object):

```pasm2
                setq2   #256-1              ' load the dispatch table
                rdlong  $100, ##disp_table  '   into LUT $100..$1FF
                rdfast  #0, ##program       ' FIFO -> the bytecode stream
                push    #$1ff               ' the return target every
                                            '   handler comes back to
        _ret_   setq    #$100               ' arm - XBYTE runs from here
' Execution never returns here; a handler leaves the loop by not returning.

h_example                                   ' a handler is ordinary PASM2
                rfvar   value               ' read an inline operand
        _ret_   add     total, value        ' _RET_ = back to dispatch
```

The `PUSH #$1FF` is not optional and a `CALL` will not substitute for it (§10.1). The value handed to `SETQ` is the **mode operand**, which says where the table sits in LUT, how big it is, which of the bytecode's bits index it, and whether dispatch writes the flags (Chapter 11).

**Appendix A** carries the same material as a lookup card — the cycle clock by clock, every table-size operand, and the arming checklist — and Chapters 9 through 12 are the full reference.

## Intent Index

Find what you are building. The chapters named are the ones to read closely first; everything else can wait.

> **I want to build a bytecode VM or scripting language**
> → **Chapter 14: A Minimal Custom VM**, then **Chapter 15: Growing the VM**
> → Specifically: the whole engine, which is what it was designed for
> → Also consider: Chapter 12 for the rules a handler follows

> **I want to emulate a CPU**
> → **Chapter 7: The Three Decisions**, then **Chapter 8: What Will Hurt**
> → Specifically: read these *before* writing a line — for many guests you can take only one of the engine's two assets
> → Also consider: Chapter 16 for the worked 6502, Chapter 17 for guest interrupts

> **I want to parse a terminal or ANSI escape stream**
> → **§19.3** — the table as state
> → Specifically: `ESC` borrows an alternate table for the next byte
> → Also consider: Chapter 18, which is what alternate tables are for

> **I want to decode MIDI or a protocol**
> → **§19.4** — the byte as data
> → Specifically: the channel or message type rides in `PA`
> → Also consider: §11.3, compression, when a family of codes shares one handler

> **I want to drive a graphics display list**
> → **§19.5** — the stream as a movable cursor
> → Specifically: a "jump" command is an `RDFAST` to a new address
> → Also consider: Chapter 5, for reading inline parameters out of the stream

> **I want to decode a binary format or TLV structure**
> → **§19.2** — the byte as a type tag
> → Also consider: §19.7, for when this is the wrong tool

> **I want to sequence events or animation**
> → **§19.2** — seek, so the read cursor loops and branches for free
> → Also consider: §12.3, re-pointing the stream from inside a handler

> **I want to do something else that walks a byte stream**
> → **§3.5** for the general test, then **§19.7** for where it stops paying
> → Also consider: Appendix C, for what working projects chose *not* to use the engine for

## Document Conventions

| Element | Format | Example |
|---------|--------|---------|
| Instructions | Uppercase, bold or monospace | **EXECF**, `SETQ` |
| Registers / symbols | Monospace | `PA`, `PB`, `_RET_` |
| Bit fields | Brackets | D[31:10], D[9:0], b[7:4] |
| Binary | Percent + underscores | `%A000000xF` |
| Hexadecimal | Dollar prefix | `$1F6`, `$1FF` |

## Enhancement Markers

Three colored callout boxes set "things to know" apart from the running text:

- **CAUTION** (amber) — common mistakes with non-obvious consequences
- **TIP** (teal) — non-obvious techniques or optimizations
- **HARDWARE** (graphite) — silicon-level details affecting usage

A small **Rev C** tag inside a paragraph marks a rule about how the current silicon, Rev C, behaves.

```{=latex}
\clearpage
```


# Part I: The Landscape

This Part says what emulation is, why the Propeller 2 is unusually good at it, and the handful of things any emulator of the kind we build must reckon with — all before a single P2 instruction is named. If you have built emulators before, skim it; if you have not, read it closely, because the rest of the book assumes it.

# Chapter 1: Why Emulate on the P2 {#ch-1}

## 1.1 What draws people to the P2 {#sec-1-1}

Three things draw people to the Propeller 2 for this work — and raw speed is not the first of them.

**The P2 is built for interpreters.** Underneath every interpreter is one small loop: fetch the next instruction, look up what it means, carry it out, repeat. The P2 has hardware made for exactly that loop, so writing an interpreter — for a wide range of instruction sets — is unusually direct, with the machine carrying the busywork. This flexibility is the largest part of the draw: you can turn a stream of *someone else's* instructions into running code, and the P2 was designed to help you do it. (The P2 doing the emulating is the **host**; the processor it reproduces — an 8080, a 6502, a Z80 — is the **guest**. Those two words run through the whole book. You meet the hardware itself in Part II.)

**A whole machine on one chip.** The P2 has eight processors, called *cogs*. One cog can run the emulator; the seven beside it can generate the video and sound the original needed separate hardware to produce — a whole late-1970s arcade machine, processor and display and audio, on one inexpensive chip. Speed matters here too: the host runs its own instructions far faster than the one-to-a-few-megahertz classics, so for many **low-end** guests — simple 8-bit micros, only a few steps to reproduce each instruction — it keeps up with room to spare, sometimes beating the original outright. That is a bonus simple guests hand you, not a promise for all of them. The more complex a guest's instructions get — several bytes each, many addressing modes, several pieces of state touched at once — the more host steps every one costs, and the smaller that margin grows, until simply *keeping* real time is the goal. (Chapter 2 returns to this: how many steps a guest instruction takes is one of the first things that decide what it will cost you.)

**More than one at a time.** Those eight cogs are independent, so a single chip can run several emulators side by side — different guests, or many copies of the same one — each on its own cog, all at once. On most platforms an emulator is the whole machine's job; on the P2 it is often a single cog's job, and the rest of the chip stays free.

> **If you have done this before:** the surprising part is usually not the CPU — it is how much the chip does *around* it: hardware that carries the dispatch, sibling cogs that drive the screen and sound, room for more than one guest at once. On the P2, the emulator is often not the hard part of the project.

## 1.2 The range of emulation — and where this book sits {#sec-1-2}

*Emulation* is a broad word, and it helps to see the whole field before we narrow to our corner of it. Here is the range, from the most exacting to the most practical — with a plain note on each, and on why we do or do not build it.

- **Cycle-accurate (hardware) simulation.** Reproduces not only *what* the machine computes but *when* — clock tick by clock tick — so timing-dependent tricks, and even glitches, behave exactly as on the original. It is the standard for faithful preservation and the most expensive kind to build. **This book does not do this**, and later — in the guest-CPU survey (Chapter 8) — you will see *why* the P2's fastest way of running an emulator and exact-timing accuracy pull in opposite directions.

- **Full-system emulation.** The guest's processor *together with* its peripherals, timers, and buses, modeled as one whole machine. **We stay at the processor.** Its peripherals you build yourself, out of the P2's own I/O — which on this chip is a strength, not a shortfall.

- **Dynamic binary translation (JIT).** Rather than read and carry out each guest instruction every time it runs, translate whole blocks of guest code into host code *once*, then run the translation. Fast on hot loops; considerably more complex to build. **We interpret; we do not translate.** It is named here so you know it exists — Chapter 19 notes where it would branch off.

- **Static recompilation.** Translate the entire guest program to host code *ahead of time*, offline. **Out of scope** — that is a compiler project, not a runtime, and a different book.

- **Instruction-at-a-time interpretation — reproducing behavior, not timing.** ← **This is the book.** You reproduce what the guest *computes*: the contents of its registers, its status flags, its memory, and the path its control flow takes — one guest instruction at a time. You do **not** reproduce exact timing. For the very large range of things people actually want to run, that is precisely enough — and it is the kind the P2's hardware was built to make cheap.

## 1.3 How to read this book {#sec-1-3}

This guide is written for two readers.

**If emulation is new to you:** read this Part straight through, then continue in order. It builds the picture — what emulation is, why the P2 suits it, and what any emulator must handle — that every later chapter assumes. You will reach the P2's dispatch engine already understanding what it is *for*.

**If you have built emulators before:** skim the field above, note that we work **at the instruction level** and reproduce **behavior rather than timing**, and go to the decisions chapter (Chapter 7), where the P2-specific judgment lives: *which* of the engine's assets your particular guest can actually use. It sits deliberately early, ahead of the engine reference in Part IV, because for many guests the answer is only one of the two assets rather than both — and that answer decides how much of Part IV you need.

The next chapter lays out, in plain terms, the handful of concerns every emulator of our kind must answer. It ends with the vocabulary the rest of the book uses.

# Chapter 2: What This Kind of Emulation Asks of You {#ch-2}

The kind of emulation in this book reproduces the guest's *behavior*, one instruction at a time, and lets exact timing go. That single choice commits you to a short list of questions — the same questions every emulator of this kind must answer, whatever the guest. Meet them here, in plain language and without any P2 machinery, and carry each one forward as a question about *your* guest. The rest of the book is where each is answered in full.

## 2.1 Where the guest lives — and where it comes from {#sec-2-1}

This choice decides more than any other.

**Where the guest runs from.** Some guests are small enough that their entire memory — program and data together — fits in the P2's fast on-chip memory. Others are too large and must live in slower, larger external memory. Which world you are in sets how fast your emulator can run *and* how big a machine you can attempt at all. It is worth settling before you write a line, because it shapes everything after it.

**Where the guest comes from.** A guest's program — and the data it needs, its ROMs, its media, its disk or cartridge images — has to be *loaded* from somewhere into that run-from memory before anything executes. On the P2 that somewhere can be on-board flash, a host connection, or a microSD card; on the boards with a card slot, a single card can hold a whole *library* of programs and assets to load on demand. Where things come from and where they run are two separate decisions, and they interact: a card feeds a small guest into fast memory or a large guest into external memory just the same.

One thing we deliberately do *not* do: page a too-large guest's code in and out of fast memory *as it runs*. When a guest is too big for on-chip memory, the P2's answer is to hold it, whole, in external memory — the decisions chapter (Chapter 7) explains why holding it whole beats shuffling it in and out.

*Carry the question: does my guest fit in fast memory, or must it live in external memory — and how does it, and its assets, get loaded there?*

## 2.2 State, not timing {#sec-2-2}

You reproduce what the guest *computes* — the values in its registers, its status flags, its memory, the branches it takes — but not the exact number of clock-ticks each step consumed. This is the right choice for almost everything, because matching *state* is what makes programs run correctly, while matching *timing* exactly is a separate and far costlier project. A few guests carry software that leans on precise timing; most do not.

*Carry the question: does my guest have anything that depends on exact timing — and if it does, how much of it must I honor?*

## 2.3 One guest instruction is often several steps {#sec-2-3}

A single instruction on the guest is rarely a single step to reproduce. It may be followed in the stream by operand bytes it needs. It may belong to a family whose members share most of their work. On some guests an instruction is introduced by an extra byte ahead of it that changes what it means. So "carry out one guest instruction" can unfold into: fetch it, fetch what follows, decide what it really is, then act. How much this costs you depends entirely on how *regular* your guest's instructions are.

*Carry the question: how regular is my guest's instruction shape — and how many of its instructions are variations on a common pattern?*

## 2.4 Guest interrupts are yours to service {#sec-2-4}

Real machines get interrupted — a key is pressed, a timer expires, a scan line finishes — and the guest's own software expects those interruptions, and expects them to arrive the way its hardware delivered them. Nothing about faithfully running the guest's *ordinary* instructions handles this; you arrange it yourself, deliberately, as a thing the emulator does between the guest's instructions.

*Carry the question: does my guest depend on interrupts — and how faithfully must I reproduce when and how they arrive?*

## 2.5 Work between instructions needs a place to run {#sec-2-5}

The P2 has a hardware feature — you meet it in the next Part — that runs the fetch-and-dispatch loop of an interpreter *for you, in hardware*, at a small fixed cost per instruction. It runs the loop so completely that it leaves **no gap** between one guest instruction and the next. And that gap is exactly where a real emulator often needs to slip in small recurring jobs — pacing itself to real speed, checking whether an interrupt has arrived, ticking a counter the guest can read back, leaving a hook for a debugger.

This trade runs through the whole book: take the free loop and you give up the one place that in-between work naturally lives; keep a place for that work and you run the loop yourself, at a small cost. Which is the better choice depends on how much your guest needs done between its instructions, and you decide that for each project.

*Carry the question: how much work does my guest need done* between *its instructions?*

## 2.6 The P2's memory is a shared budget {#sec-2-6}

The fast memory and the large memory your emulator wants are wanted by the rest of your system too — most often by the very display that shows the emulated machine's screen. On the P2 board built for the biggest jobs, the same external memory that could hold a large guest is also where a high-resolution display keeps its picture, and both reach it through one shared pipe. Memory on this chip is not a single pool you draw from freely; it is a budget that competing jobs share.

*Carry the question: what else on my P2 wants the memory my emulator needs — and can they share it?*

## 2.7 The words for all this {#sec-2-7}

The ideas are now in place, so here are the names the field puts on them — the vocabulary the rest of the book speaks, gathered as one page to turn back to. You already met **host** and **guest** in Chapter 1; they lead the list, and the rest join them here.

- **Host** — the P2 itself: its hardware and its native instruction set, the machine doing the emulating.
- **Guest** — the processor you are emulating, together with its programs. A guest's compiled program is its **object code** (or **guest binary**) — the machine code you load and carry out.
- **Emulator** — a program that makes the host behave as the guest, so that guest object code runs on it. **Interpreter** — an emulator that works by reading and carrying out the guest's instructions one at a time, as opposed to *translating* them ahead of time. This book builds instruction-interpreting emulators, which is why the two words travel together here.
- **Behavior-accurate** (also called *architectural* accuracy) — reproducing the guest's architectural state: its registers, its flags, its memory, and its control flow. **Cycle-accurate** — reproducing, in addition, the exact timing, clock for clock. This book is behavior-accurate by choice; it is not cycle-accurate.
- **Emulator core** (or **CPU core**) — the host code that does the fetching, decoding, and carrying-out of guest instructions: the heart of the emulator, and the thing the rest of this book teaches you to build well.

The next Part covers the hardware that runs the interpreter's loop. Part III then helps you decide how much of that hardware your particular guest should use.

# Part II: Dispatch on the P2

This Part teaches the machinery. It opens on the one idea XBYTE exists to serve — the loop at the center of every interpreter — then teaches the **skip family** (SKIP, SKIPF, EXECF) the engine is built from, the **FIFO** that feeds it bytecodes, and the **LUT dispatch table** it reads. None of it belongs to XBYTE alone: these are the parts you use whether you write your dispatch loop by hand or hand it to the engine, which is why they come before the choice between the two. By the end of Part II you can write that loop yourself — and the engine, when Part IV specifies it, is hardware running a dispatch you already understand, once per bytecode, at a fixed six-clock cost (§9.2).

# Chapter 3: Understanding XBYTE {#ch-3}

## 3.1 The loop at the center of every interpreter {#sec-3-1}

Every interpreter ever written runs the same loop. Fetch the next instruction — a small number, a *bytecode* — from a stream. Look up what that number means. Jump to the code that does it. Run that code. Repeat.

A *bytecode* is just one small number that stands for one operation the interpreter knows how to perform: "push a constant," "add the top two stack items," "jump if zero." A program, in this style, is a stream of those numbers. The interpreter's whole job is to walk the stream and, for each number, run the matching *routine* (also called a *handler*).

Written by hand on the P2, that loop costs something on every single bytecode: read the byte, use it to index a table, branch to the handler. Those few instructions run *between* every pair of useful operations, so their cost is multiplied by the length of the program. An interpreter pays for its dispatch loop on everything it runs.

## 3.2 What XBYTE is {#sec-3-2}

**XBYTE is hardware that runs that loop for you.** Once armed, the P2's bytecode-execution engine fetches the next bytecode from the hub FIFO, writes it where your handler can see it, indexes a 256-entry dispatch table in LUT RAM, and jumps to the handler — and when the handler ends, it does it all again, automatically, until you stop it. You write the handlers; the engine runs the loop between them.

```{=latex}
\DiagXbyteLoop
```

The payoff is the cost of that loop. The *Parallax Propeller 2 Documentation v35* states the overhead of XBYTE dispatch is **6 clocks per bytecode**, *"including `_RET_` at the end of each bytecode routine"* — against the **9 clocks** the same fetch-look-up-execute sequence costs in software (*"2+3+4, or 9, clocks to get the next bytecode, look it up, then execute that bytecode's routine"*). A bytecode routine *"could be as short as a single 2-clock instruction with a `_RET_` prefix, making the total XBYTE loop take only 8 clocks."*

The 6 and the 9 do not cover the same ground: the 6 includes the routine's return, and the 9 does not. Compare whole loops instead. With that same one-instruction routine, the software loop takes **13 clocks** and XBYTE takes **8**, so the engine saves you **5 clocks on every bytecode**.

::: hardware
**XBYTE is built out of ordinary instructions you can use yourself.** The engine's dispatch is an **EXECF** — a jump plus a skip pattern — fed from a **RDLUT**, fed from an **RFBYTE** off the FIFO. None of these are special to XBYTE. Chapters 4 to 6 teach them as the everyday instructions they are; Chapter 9 shows the engine running exactly that sequence, in hardware, in six clocks.
:::

## 3.3 Why the P2 has it {#sec-3-3}

The P2 is fast at running native PASM2, but native code is large: a big program does not fit in a cog's 512 longs, and even hub-executed code trades speed for space. Interpreted bytecode is the classic answer — compact programs, a small interpreter — and it is how Spin2 itself runs on the P2. The cost of interpretation is the dispatch loop, and XBYTE exists to make that cost small enough that an interpreted language, or an emulated CPU, stays practical.

That second case is the one this guide builds toward. Emulating another processor *is* interpretation: each of the guest's instructions is a "bytecode," and the handler is the PASM2 that reproduces it. When dispatch is cheap, a single cog can emulate a whole small CPU and still have clocks left to drive video and sound — which is what the 8080 arcade emulators in Appendix C achieve.

::: caution
**Emulating a CPU is where using XBYTE becomes conditional.** Several of the P2's console emulators (Appendix C) do **not** use the engine at all, for reasons that have nothing to do with their guests' instruction sets. Chapters 7 and 8 set out those reasons; read them before you commit to an architecture.
:::

## 3.4 The pieces, and where they live {#sec-3-4}

XBYTE coordinates six pieces of the P2 you already have. This guide covers each in the chapter shown; here is the map.

| Piece | What it does for XBYTE | Where it is | Chapter |
|-------|------------------------|-------------|---------|
| The **hub FIFO** | delivers the bytecode stream, one byte at a time | hub → cog, primed by **RDFAST** | 5 |
| The **dispatch table** | maps each bytecode to a handler + a skip pattern | 256 longs in LUT RAM | 6 |
| **EXECF** | the jump-plus-skip that *is* dispatch | a cog instruction | 4 |
| **PA** (`$1F6`) | holds the current bytecode for the handler to use | a cog register | 6 |
| **PB** (`$1F7`) | holds the FIFO pointer (for inline operands) | a cog register | 5 |
| The **hardware stack** | holds `$1FF`, the address each routine returns *to* | the cog's call stack | 10 |

The handlers themselves live in cog or LUT RAM and end in **RET** or **`_RET_`**. The engine is armed with one instruction — **SETQ** with a `_RET_` prefix — and a `$1FF` on the stack. (**SETQ2** has its own job, once the engine is running.) Those are Chapters 10 and 12.

## 3.5 When to reach for XBYTE {#sec-3-5}

XBYTE pays off when dispatch cost dominates — any time your "program" is a stream of byte-sized operations **read from hub memory**, and each one selects a small piece of work. The famous case is an interpreter or VM with many small operations, or a CPU emulator, but it is not the only one: a protocol parser, a data-format decoder, a graphics display list, an event sequencer — anything shaped like *walk a byte stream, dispatch on each byte* is a candidate. Chapter 19 widens the lens well beyond interpreters.

It is the **wrong** tool when there is no stream to walk, or when the "dispatch" is really just a lookup with no per-symbol work to do — a plain `RDLUT` is cheaper than arming the engine. And there are two conditions that rule it out entirely, no matter how well your problem fits in every other respect — plus a third that prices it rather than forbidding it. All three are architectural:

- **Your stream must live in hub RAM.** The FIFO reads hub, and nothing else. Data in external PSRAM cannot be auto-fetched — at all.
- **The table's part of LUT must be free.** The engine reads its table from LUT: 256 longs at full size, down to 16 in the smallest mode (Chapter 11). If a palette or a buffer has claimed that space, the engine is unavailable. A cog running Spin2 is such a case: its interpreter runs on XBYTE itself and leaves only LUT `$000`–`$00F` free, so give the engine a PASM2 cog of its own.

The first two are absolute. The third is a cost:

- **Per-symbol work has no free home.** The engine's loop is *hardware* — there is no loop body, so pacing, tracing, interrupt polling and progress checks have nowhere to *naturally* live. This does not mean they are impossible. It means they cost: you put them inside handlers and pay for them there, from about 2 clocks on every symbol down to nearly nothing if you can confine them to the handlers that matter. Chapter 17 works this out in full for guest interrupts, with the cost of each choice.

So: two disqualifiers and one budget. Chapter 7 is where all three come from and §19.7 is the full list; if either of the first two is not met, you dispatch by hand, with §6.4's loop as §19.7 adapts it, which is what most working P2 emulators actually ship.

::: tip
If you have written an interpreter before: XBYTE replaces your `next:` dispatch label — the `fetch / index / jump` you wrote by hand — with hardware. Your handlers stay yours; you delete the loop between them — including anything else you were keeping there.
:::

## 3.6 What XBYTE costs you {#sec-3-6}

The engine's price is paid in cog resources rather than clocks:

| Resource | What arming XBYTE takes |
|----------|-------------------------|
| **LUT RAM** | **256 longs** for the dispatch table — half of LUT. Smaller table modes cost less (Chapter 11) |
| **Cog / LUT space** | your handlers, which must live in cog or LUT — they cannot run from hub |
| **The hardware stack** | one of its eight levels, holding `$1FF`, for as long as the engine runs (§10.1) |
| **`PA`** (`$1F6`) | overwritten with the current bytecode on **every** dispatch |
| **`PB`** (`$1F7`) | overwritten with the FIFO read pointer on **every** dispatch |
| **The cog's FIFO** | held by `RDFAST` for the bytecode stream — so it cannot also stream video. `SETQ` block moves do not use the FIFO and still work |
| **The dispatch loop** | **there isn't one.** Per-bytecode work must go inside your handlers and be paid for there (§7.4, Ch. 17) |

The first six are ordinary budgeting. The last one is the subject of §7.4: you have to choose where per-bytecode work goes.

## 3.7 If you're building… {#sec-3-7}

You have probably arrived with an application already in mind, and the front matter's **Intent Index** is where to find it — one entry per kind of project, naming the chapters to read closely first and the alternatives worth a look. It is at the front of the book rather than here because a reader hunting for their own project should not have to reach Chapter 3 to find it.

If your project is a **CPU emulator**, read Chapters 7 and 8 before you write a line. They will tell you which of the engine's two assets you can actually take — and for a good number of guests, the answer is *one of them*. Finding that out early saves rewriting an interpreter around an engine that was never going to fit.

To see what the engine makes possible on silicon — and, just as usefully, where working emulators have chosen *not* to use it — see **Appendix C: Further Implementations**.

# Chapter 4: The Skip Family {#ch-4}

XBYTE is built out of three related instructions: **SKIP**, **SKIPF**, and **EXECF**. They are useful on their own, and they are the key to understanding the engine: XBYTE's dispatch *is* an EXECF, and its compact handlers are built with SKIPF. This chapter teaches the family first, as ordinary instructions. The engine, when Part IV specifies it, then needs almost no new ideas.

All three take a pattern of bits and use it to *not execute* selected instructions. The difference is in *how* they skip and *what else* they do.

## 4.1 SKIP — cancel instructions in place {#sec-4-1}

**SKIP** takes a 32-bit pattern in D and, as the next up-to-32 instructions come down the pipeline, **cancels** each one whose corresponding bit is set. Bit 0 governs the first instruction after SKIP, bit 1 the second, and so on. A cancelled instruction still passes through the pipeline — it simply has no effect, becoming a 2-clock `NOP`.

```pasm2
                skip    #%0000_0110         ' cancel the 2nd and 3rd
                                            ' following instructions
                add     x, #1               ' bit 0 = 0 -> runs
                add     x, #2               ' bit 1 = 1 -> cancelled
                add     x, #4               ' bit 2 = 1 -> cancelled
                add     x, #8               ' bit 3 = 0 -> runs
```

`x` ends up holding `%1001` — read it as a bitmap of which instructions survived.

Because each cancelled instruction still costs 2 clocks, SKIP is never free: every instruction it skips over costs 2 clocks. Its value is that one straight-line block of code can be made to behave like many different sequences, chosen by the pattern — the basis of a *shared handler*.

::: hardware
**SKIP works even in hub-executed code.** It is the general-purpose member of the family — it stays in the normal execution flow and cancels, rather than jumping. In hubexec SKIPF has no leap to offer: there it cancels too, at the same 2 clocks each.
:::

## 4.2 SKIPF — leap the PC over instructions {#sec-4-2}

**SKIPF** is the *fast* skip. Instead of cancelling instructions one by one as they arrive, it makes the program counter **leap past** the skipped instructions entirely, in cog or LUT RAM. Where SKIP pays for what it skips, SKIPF skips for free — a run of skipped instructions costs essentially nothing, because the PC simply does not visit them.

```pasm2
                skipf   #%0000_0110         ' leap over the 2nd and 3rd
                add     x, #1               ' runs
                add     x, #2               ' leapt over (no cost)
                add     x, #4               ' leapt over (no cost)
                add     x, #8               ' runs
```

That speed is there in **cog and LUT RAM only** (the PC-leap needs the cog/LUT addressing). In hub-executed code **SKIPF** still works, but it behaves as **SKIP**: each skipped instruction is cancelled and costs its 2 clocks. Its pattern is the full **32 bits** of the operand `D`, applied LSB-first — so a standalone SKIPF governs the next 32 instructions. (Inside XBYTE the pattern comes from **EXECF**, which spends its low 10 bits on a jump address and so carries only a **22-bit** pattern — §4.3. That 22 is the width XBYTE stores in each dispatch-table entry: not because SKIPF is 22-bit, but because EXECF reserves ten bits for *where to jump*.)

::: hardware
"Free" has two exceptions, and each costs one 2-clock `NOP`:

- **the first instruction after the SKIPF**, when the pattern skips it;
- **every 8th skipped instruction in a row.** SKIPF steps the PC forward 1 to 8 instructions at a time, so at most 7 are leapt at once.

A pattern that keeps the first instruction and skips fewer than eight in an unbroken run — the usual case — really does skip for free.
:::

## 4.3 EXECF — jump and skip {#sec-4-3}

**EXECF** is **SKIPF** with a jump bolted on. Its single operand D carries both:

- **D[9:0]** — a 10-bit cog/LUT address to **jump to**
- **D[31:10]** — a 22-bit **SKIPF pattern**, whose bit 0 governs the first instruction there

Both take effect at once, so EXECF means: *go to this routine, and skip these instructions inside it.* One instruction, one operand, and you have selected both *which* code to run and *which variant* of it.

That is the entire mechanism of dispatch. If a table entry holds an EXECF operand — a handler address in the low 10 bits, a skip pattern in the high 22 — then "execute the operand" is exactly "run handler N in variant M." XBYTE's dispatch table is precisely a table of EXECF operands (Chapter 6), and the engine's core step is precisely an EXECF (Chapter 9).

```{=latex}
\needspace{9\baselineskip}
```

That operand is just one long — an address ORed with a pattern shifted up by ten. Nothing more constructs it:

```pasm2
' Handler at cog address $120; pattern %1110 keeps instruction 0
' and skips the next three (a set bit skips; see 4.2).
entry           long    $120 | (%1110 << 10)    ' "run one line of four"
```

| Instruction | Skips by | Also does | Pattern width | Works in |
|-------------|----------|-----------|---------------|----------|
| **SKIP**  | cancelling in place | — | 32 bits | cog, LUT, hub |
| **SKIPF** | leaping the PC | — | 32 bits | cog, LUT (in hub it acts as SKIP) |
| **EXECF** | leaping the PC | jumps to D[9:0] | 22 bits (D[31:10]) | cog, LUT |

## 4.4 One body, many bytecodes — the shared-handler idiom {#sec-4-4}

The reason the skip family matters to an interpreter is *code sharing*. Many bytecodes differ only slightly — "add," "subtract," "and," "or" might be one routine that loads two operands, performs one ALU operation, and stores the result, where only the middle instruction changes. Rather than write four routines, write one body containing all four ALU operations and give each bytecode a skip pattern that leaves *its* operation and skips the other three.

```pasm2
' One shared body for four two-operand ALU bytecodes. Each bytecode's
' entry supplies a SKIPF pattern leaving one ALU line and skipping the rest.
'   a: ADD   b: SUB   c: AND   d: OR    "|" = its pattern skips the line
alu_body
                call    #\pop_two   'a b c d   operands -> x, y
                add     x, y        'a | | |
                sub     x, y        '| b | |
                and     x, y        '| | c |
                or      x, y        '| | | d
                call    #push_x     'a b c d   result -> stack
                ret                 'a b c d   back to XBYTE dispatch
```

**Reading the column map.** The comment field carries one column per bytecode, keyed to the legend above the body. A **letter** means that bytecode runs the line; **`|`** means its pattern skips it; a **blank** means it is not in play there — it has not entered the body yet, or has already returned. Read *across* a row to see who runs that instruction; read *down* a column to trace one bytecode's whole path.

A column **is** that bytecode's skip pattern written out — first line at the bottom bit, `|` for a 1 and a letter for a 0 — so you can check a pattern against its body by eye instead of decoding binary. This is the notation the P2's own Spin2 interpreter uses throughout, and §4.6 turns it into the way you *derive* a pattern rather than merely document one.

The bytecode that means "subtract" points at `alu_body` with a skip pattern that leaps the `add`, `and`, and `or` lines; "add" skips the other three; and so on. Four bytecodes, one body. This is the most common XBYTE handler pattern, and it is pure SKIPF — the engine just supplies the pattern for you, from the table, on every bytecode.

::: tip
Design handler bodies so the *common* path has the fewest skips. Every kept instruction runs; a skipped one costs almost nothing (§4.2). A well-factored shared body can serve a dozen related bytecodes with one copy of the code.
:::

## 4.5 Three rules for a skip pattern {#sec-4-5}

The shared body above depends on the first of these. The other two cause errors if you forget them.

**Skipping is suspended inside a `CALL`.**

Look at `alu_body` again. It opens with `call #\pop_two` and ends with `call #push_x` followed by `ret`. Those helpers contain instructions of their own — and the bytecode's skip pattern is **not** applied to them. The P2 suspends skipping for the duration of a call and resumes it on return.

**`CALL`, `CALLPA` and `CALLPB` do this. `CALLA`, `CALLB` and `CALLD PA` do not:** under those three, the helper's own instructions use up the caller's pattern bits. Inside a skipped body, use the first three only.

There is also a rule about how you write the call. Where the instruction after a `CALL` might be skipped, the call's immediate address must be **absolute**: write `call #\pop_two`, not the default relative `call #pop_two`. The *Parallax Propeller 2 Documentation v35* states it in its SKIPF branching rules. In `alu_body` the line after the first call is `add`, which three of the four patterns skip, so that call takes the `#\` form; on P2 silicon the relative form there corrupted the interpreter's results, and the absolute form ran them right. The closing `call #push_x` is followed by `ret`, which no pattern skips, so the relative form is fine there. `CALLPA` and `CALLPB` have no absolute immediate form; give them a register address instead.

**Jumps inside a skipped body have a rule of their own**, because a jump does not suspend anything: the pattern carries on at the target.

- After an **absolute** jump (`JMP #\label`, or a jump through a register), the pattern must keep the first instruction at the target.
- After a **relative** jump (`JMP #label`, the default), execution goes on at the first instruction the pattern keeps, at the label or beyond it.

The hardware tracks this. The **`CALL` depth since the pattern began** is one of the fields `GETBRK` reports (§13.1), and **skipping is suspended whenever that depth is non-zero**.

This is what makes shared bodies *practical*. Without it, every skip pattern would have to account for every instruction inside every helper the body calls — and factoring common work into subroutines would be impractical. You have been relying on it since `alu_body` above.

**A pattern longer than its body runs past the end of it.**

The pattern is consumed as instructions execute. If it carries more bits than the body has instructions, the leftovers fall on **whatever runs next**.

Under XBYTE this is harmless — the engine cancels any leftover pattern at clock 1 of the next dispatch (§9.1). When you dispatch by hand (§6.4, Chapter 13), nothing cancels it. To prevent the problem, **size each pattern to the body it belongs to.**

**A pattern counts *instructions*, not source lines — and `##` makes one line into two.**

A large immediate does not fit in an instruction's 9-bit operand field, so the assembler quietly emits an **`AUGS`** ahead of it to supply the missing bits. One line of source, **two longs of code**:

```pasm2
                add     x, #100             ' 1 instruction
                add     x, ##1000           ' 2 instructions: AUGS, then ADD
```

Count what that does to a hand-written pattern. If a skipped body contains a `##` operand — a large constant, a hub address, a `##`-form jump target — then **every bit of your pattern from that line onwards is off by one**, and the symptom is that the wrong instructions run for reasons the source code does not show. §4.6 returns to this, and it is why the patterns in this book's own shared bodies are written against bodies with no `##` in them.

::: caution
**Two defences against the `##` miscount. Use both.**

**Keep large constants out of skipped bodies** — load them into a register before the pattern begins, where the count cannot be disturbed. And when a pattern misbehaves, **count the longs, not the lines**: the debugger's strikethrough view (§13.2) shows you the instructions the hardware actually sees, which is exactly the view you need.
:::

::: hardware
If you dispatch by hand (§6.4), each table entry has a spare bit.

A dispatch-table entry is `handler | pattern << 10` (§6.1). So **bit 10 is the pattern's lowest bit — the bit that would cancel the handler's *first* instruction.** But you jumped there in order to run that instruction. A normal dispatch entry therefore leaves bit 10 clear.

So bit 10 can store **one free boolean per bytecode.** Your loop reads it and clears it in a single instruction on the way in, and `EXECF` still sees a clean pattern:

```pasm2
                bitl    entry, #10      wcz ' C,Z = old bit; bit cleared
        if_c    jmp     #special_case       ' pattern clean for EXECF
```

This carries a per-opcode flag that would otherwise have cost a second table.

**It needs a loop you wrote.** XBYTE runs the entry itself, straight from the table, so nothing can clear the bit first: under the engine, a set bit 10 skips the handler's first instruction.

**And bit 10 need not be the only one you borrow.** How many high bits a pattern actually uses depends on how long its handler is — a body of eight instructions uses pattern bits [17:10] and leaves [31:18] permanently clear. A working 6502 emulator (§C.5) exploits exactly that, packing each opcode's **cycle count** into bits [31:28] of its dispatch entry and stripping it with `GETNIB`/`SETNIB` before the `EXECF` ever sees the operand. Read generally: in a hand-written loop, a dispatch entry can carry per-opcode **metadata**, not just an address and a pattern — as many spare bits as your longest pattern leaves free.
:::

## 4.6 Designing skip patterns — a process {#sec-4-6}

The shared-handler idiom is powerful, but a body serving a dozen bytecodes is only as good as the patterns that carve it up. Here is a repeatable way to design them — and, at the end, the two ways a pattern misbehaves for reasons the source does not show.

**The process.**

1. **Find the family.** Group the bytecodes that do *almost* the same work — same operands fetched, same result stored, differing only in the operation between. An ALU group, a load/store group, a "push small constant" group. The wider and more regular the family, the more code one body saves.
2. **Write the superset body.** Lay every instruction *any* member needs into one straight-line body, in a fixed order. Each member is then a *subset* of that body — its pattern leaves that member's instructions and skips the rest (§4.4).
3. **Factor shared work into `CALL`s.** Common setup and teardown — pop the operands, push the result — go in subroutines. Skipping is *suspended inside a call* (§4.5), so a helper's instructions never consume pattern bits; the body stays short and every pattern stays simple. This is what makes wide families practical at all.
4. **Draw the column map, then read the patterns off it.** Do not write the patterns and document them afterwards — build the grid first: **one row per long of the body**, one column per family member, each cell carrying the member's letter where it runs that long and `|` where it skips (§4.4). A column read from the bottom up *is* that member's pattern, `|` for a 1 and a letter for a 0. Order the body so the *most common* members skip the least — under SKIPF every kept instruction runs and every skipped one is free (§4.2). Build the table entry with the handler address in the low 10 bits and the pattern in the high 22 (§6.2).
   The grid is also the check, which is why it is worth drawing before the patterns exist. **One row per long, not per line**: a `##` immediate occupies two rows, so the off-by-one below stops being something you must remember and becomes something you can see. Leave the map in the source as a comment and it keeps paying — every shared body in this book carries one, and so does every shared body in the Spin2 interpreter.
5. **When a pattern can't say it, use the flag.** A skip pattern chooses *which instructions* run; it cannot make a kept instruction *behave two ways*. When members differ in behaviour rather than in instruction-selection — a conditional, a loop count, two variants of one operation — carry two selector bits in the bytecode and let the **F bit** deliver them as flags (§11.4). Pattern and flag are complementary selectors; reach for the flag only when the pattern runs out.

**Two ways a pattern misleads you** (both from §4.5): a `##` immediate is *two* longs, so one `##` inside a skipped region throws every bit after it off by one; and a pattern with more bits than its body has instructions spills onto whatever runs next. Count longs, not lines, and size each pattern to its body.

**Avoid.**

- Transposing the fields — address is the **low** 10 bits, pattern the **high** 22 (§6.2).
- Letting a family outgrow the **22-bit window**: the dispatch pattern is 22 bits, so a body can be skipped across at most 22 instructions. A wider family splits into two bodies, or pushes more work into calls.
- Accounting for a helper's internals in a pattern — you never need to (§4.5), and it breaks the moment the helper changes.

Get the family and the body right and each pattern is just *keep these, skip those*, counted in longs.

# Chapter 5: The Bytecode Stream {#ch-5}

XBYTE reads its bytecodes from the **hub FIFO** — the same fast, sequential hub-reading hardware every cog has. This chapter covers how the stream is primed and read, because a bytecode program is just bytes in hub memory, and the FIFO is how they reach the engine.

## 5.1 Priming the FIFO with RDFAST {#sec-5-1}

Before any bytecode can be fetched, the cog's FIFO must be pointed at the bytecode stream in hub memory. **RDFAST** does that: it begins a fast, sequential hub read starting at a given address.

```pasm2
                rdfast  #0, ##program       ' FIFO now streams bytes
                                            ' from 'program' onward
```

> **`##program` is correct in a PASM-only file,** where hub addresses are absolute. In a Spin2 object's DAT block, hub addresses are relative to the object: `##hubsymbol` assembles to $400 plus an offset, and `##@hubsymbol` to the offset from the start of the object, so the FIFO would read other memory. In a Spin2 object, pass the address in from Spin2 with `@`, through PTRA. The hub-symbol fragments in this guide are written for a PASM-only file.

- **S** holds the hub start address (S[19:0]).
- **D** holds the block size in 64-byte units (D[13:0]); **0 means "no limit"** — the FIFO streams continuously, which is what an interpreter usually wants. With any other count the stream **wraps**: after that many blocks it starts again at S, which must then be long-aligned. D[31] is a no-wait flag. [Rev C]{.silicon-note topic="No-wait RDFAST and the next hub instruction"} After a no-wait `RDFAST`, start no hub instruction for 16 clocks (a `WAITX #12` straight after it does it), or use the waiting form; a hub instruction started sooner can complete before its own hub access. The same 16 clocks cover the first **RFBYTE** as well: a FIFO read that comes too soon returns zero, with no error.

After RDFAST, the FIFO delivers bytes in order, refilling from hub memory on its own.

::: caution
**Arm the FIFO before arming the engine.** XBYTE's very first action is an **RFBYTE** off the FIFO (Chapter 9). If RDFAST has not pointed the FIFO at your bytecode stream, that first fetch reads undefined data and the interpreter dispatches garbage. RDFAST first, then start XBYTE.
:::

## 5.2 Fetching bytecodes — RFBYTE {#sec-5-2}

**RFBYTE** reads the next byte from the FIFO, zero-extended, into D. It is the instruction XBYTE issues to fetch each bytecode.

```pasm2
                rfbyte  bytecode            ' next stream byte -> bytecode
```

RFBYTE is a 2-clock instruction. It optionally sets flags (C = the byte's MSB, Z if the byte is zero), though in XBYTE dispatch the engine manages flags itself (Chapter 11). Its companions **RFWORD** and **RFLONG** read a word or a long from the stream the same way — useful inside a handler that needs a fixed-size *inline operand* following the bytecode.

## 5.3 Variable-length operands — RFVAR and RFVARS {#sec-5-3}

Many bytecode formats follow an operation with an operand whose size varies — a small value takes one byte, a larger one takes more. The FIFO reads these directly:

- **RFVAR** reads a **zero-extended** 1-to-4-byte variable-length value into D (C is cleared).
- **RFVARS** reads a **sign-extended** 1-to-4-byte variable-length value into D (C = the value's MSB).

The bytes say how long the value is. In each of the first three bytes, bit 7 set means another byte follows and bit 7 clear ends the value, while bits 6..0 carry the value, least-significant group first. A fourth byte is always the last and carries all 8 of its bits:

| Bytes | Layout | RFVAR range | RFVARS range |
|:-----:|:------:|:-----------:|:------------:|
| 1 | `0vvvvvvv` | 0 to 127 | -64 to 63 |
| 2 | `1vvvvvvv 0vvvvvvv` | 0 to 16,383 | -8,192 to 8,191 |
| 3 | `1vvvvvvv 1vvvvvvv 0vvvvvvv` | 0 to 2,097,151 | -1,048,576 to 1,048,575 |
| 4 | `1vvvvvvv 1vvvvvvv 1vvvvvvv vvvvvvvv` | 0 to $1FFF_FFFF | -$1000_0000 to $0FFF_FFFF |

In `DAT` data, the **FVAR** and **FVARS** overrides emit this format, in the shortest form that holds the value. Each follows a `BYTE`, `WORD` or `LONG` and applies only to the one value after it:

```pasm2
' Inline operands in a bytecode program.
program         byte    $00, FVAR 300       ' opcode, operand 300: 00 AC 02
                byte    $00, FVAR 7         ' opcode, operand 7:   00 07
```

Nothing in the stream marks a value as signed or unsigned, so **FVAR** pairs with **RFVAR** and **FVARS** with **RFVARS**. A mismatch gives no error: `$40` reads as 64 through **RFVAR** and -64 through **RFVARS**.

```pasm2
' Inside a "push constant" handler: the constant follows the
' bytecode in the stream as a variable-length value.
push_const
                rfvar   value               ' pull the inline constant
                call    #push_value         ' onto the VM stack
                ret                         ' back to XBYTE dispatch
```

Because the FIFO advances as it is read, a handler can pull as many inline operand bytes as the operation needs and the next RFBYTE — the next dispatch — naturally lands on the following bytecode. The stream stays self-describing: operations and their operands interleave, and the read position takes care of itself.

::: tip
Use **RFVAR** for unsigned operands (addresses, indices) and **RFVARS** for signed ones (relative branches, signed immediates). Choosing the right one means the value arrives already correctly extended — no masking or sign-fixing in the handler.
:::

## 5.4 The read pointer — GETPTR and PB {#sec-5-4}

Sometimes a handler needs to know *where* in hub memory the stream currently sits — to take a relative branch, or to compute a target address. **GETPTR** returns the FIFO's current hub pointer into D.

```pasm2
                getptr  ptr                 ' stream address -> ptr
```

XBYTE does part of this for you: on every dispatch it writes the FIFO pointer into **PB** (`$1F7`). That is the address of the byte **after the bytecode**, and it is written once, before your handler runs. Reading inline operands moves the stream on and leaves `PB` where it was. So a handler that has read its operands uses **GETPTR** for the current position, and `PB` for the place its operands began. (With a wrapping **RDFAST** (§5.1), trust neither after the stream has wrapped: **GETPTR** can go on counting past the end of the block.) Between `PA` (the current bytecode, §6.3) and `PB`, a handler has both halves of its context handed to it automatically.

# Chapter 6: LUT Dispatch {#ch-6}

The last piece of the shared machinery is the **dispatch table**: how a bytecode becomes a handler address. XBYTE keeps this table in LUT RAM, and its design is the reason dispatch costs only a few clocks — but the table is yours either way, read by the engine or by a loop you write, which is why it comes before the choice between them.

## 6.1 The table is 256 EXECF operands in LUT {#sec-6-1}

A cog's LUT is 512 longs. XBYTE uses a block of it — up to 256 longs — as the dispatch table, indexed by the bytecode. Bytecode `N` selects entry `N`. (Smaller tables are possible; Chapter 11 covers the size and compression options. The full-size case is 256 entries.)

Each entry is **one long**, and that long is an **EXECF operand** — exactly the operand Chapter 4 described:

- **bits [9:0]** — the handler's address in cog/LUT RAM
- **bits [31:10]** — the 22-bit SKIPF pattern applied on entry to the handler

The *Parallax Propeller 2 Documentation v35* states it directly: the table *"must consist of long data which EXECF would use, where the 10 LSBs are an address to jump to in cog/LUT RAM and the 22 MSBs are a SKIPF pattern to be applied."*

```{=latex}
\DiagLutEntry
```

::: caution
**Do not transpose the two fields.** The address is the **low** 10 bits; the skip pattern is the **high** 22 bits. A handler that lives at LUT address `$200` with no skipping has the entry `$0000_0200`, not the address shifted left. Build entries with the address in the low bits and the pattern shifted up by 10.
:::

**The table is *this* cog's LUT, and 256 entries is the ceiling.** A bytecode is one byte, so it indexes at most **256** entries, and the engine reads them from the LUT of the cog running it. You cannot raise that number, because one byte cannot index any more.

It is also why Chapter 18 exists. When a guest needs **more than 256 distinct opcodes**, the answer is not a bigger table but a **prefix bytecode that borrows an alternate table** for the next dispatch, with one-shot `SETQ2` (§10.3, Chapter 18) — exactly how a real CPU's extended-opcode pages work. **Compression** (§11.3) is the complementary tool, for the opposite case: many bytecodes that *share* one handler rather than needing new ones.

::: hardware
**You cannot enlarge the table by sharing LUT across two cogs.** **`SETLUTS`** mirrors a companion cog's LUT *writes* into this cog's LUT; it does **not** merge the two into one address space, and each cog still has its own 512-long LUT. The ceiling is a property of the bytecode's width, not of how much LUT you can reach.
:::

## 6.2 Building a table entry {#sec-6-2}

Because an entry packs an address and a pattern, build it by OR-ing the two fields. Assemblers let you compute this at assembly time:

```pasm2
' A dispatch entry: jump to 'push_const', no skipping.
                long    push_const                  ' addr in [9:0],
                                                    ' pattern [31:10] = 0

' A shared-body entry: jump to 'alu_body', skip pattern selects SUB.
                long    alu_body | (sub_skip << 10) ' addr | (pattern<<10)
```

The handler address comes from the label; the skip pattern is whatever leaves the instructions that bytecode needs and skips the rest (the shared-handler idiom of §4.4). The table is just 256 such longs, loaded into LUT before the engine starts.

## 6.3 The bytecode is handed to you in PA {#sec-6-3}

When XBYTE dispatches bytecode `N`, it writes `N` into **PA** (`$1F6`) before the handler runs. The handler can therefore use the bytecode value itself as data — a register operand holding a small constant or an index — without re-reading it.

This matters for **compression** (Chapter 11), where a group of bytecodes shares one table entry and the handler tells them apart by reading `PA`. It is also simply convenient: a "push small constant" family can encode the constant *in the bytecode* and read it straight from `PA`:

```pasm2
                mov     value, pa           ' the bytecode is the datum
                and     value, #$0f         ' low nibble = constant 0..15
```

## 6.4 Dispatch, by hand {#sec-6-4}

Putting Chapters 4–6 together, here is the dispatch loop XBYTE automates — written by hand, so the engine in Chapter 9 holds no surprises:

```pasm2
nextbc                                      ' the hand-written loop
                rfbyte  index               ' fetch bytecode
                add     index, #tbl_base    ' index into the LUT table
                rdlut   entry, index        ' read the EXECF operand
                execf   entry               ' jump + skip = dispatch
' ... each handler ends with a jmp back to #nextbc ...
```

Read a byte, use it to index the table, read the entry, execute it. That is fetch-look-up-execute — the loop from §3.1, in four instructions. **XBYTE is this loop in hardware**, with the return folded in so handlers end in `_RET_` and the engine re-enters the loop on its own — it also writes the bytecode to `PA` and the stream pointer to `PB` along the way, which the hand-written version above does not. Chapter 9 walks the hardware version clock by clock.

::: tip
**You will come back to this loop.** It is:

- **your debug mode.** The engine's loop is hardware and has no body, so a `debug()` has no place in the dispatch itself. To trace which bytecode ran and where in the stream it came from, you take the engine out and run *this* instead (Chapter 13).
- **what most working P2 emulators actually ship.** The engine's auto-fetch requires the guest's code to live in hub — and a console's ROM does not — so they keep the `EXECF` dispatch and write the fetch themselves. That is this loop with your own fetch in place of `RFBYTE` (Chapter 7).

The engine is a specialisation; this hand-written loop is the general case.
:::

# Part III: Choosing Your Rung

You now know the machinery: the skip family, the bytecode stream, the LUT dispatch table. This Part helps you decide how much of it your project needs. Chapter 7 lays out the three questions every emulator author on this chip has to answer, and the ladder of dispatch strategies those answers select between. Chapter 8 then surveys the classic guest processors and says what each will cost you. Read both before you commit to the engine.

# Chapter 7: The Three Decisions {#ch-7}

You have the machinery — the skip family, the bytecode stream, the LUT table — and §6.4 built a dispatch loop out of it by hand. Chapter 3 told you what the engine is; Part IV is where it is specified. This chapter covers which of the engine's assets your guest can actually take, and whether you want them.

One test is to ask: *does my guest's instruction shape fit the engine?* A byte-stream, opcode-first guest fits; one with word opcodes or fixed-width words does not. That test does not predict what real emulators do. There are working P2 emulators for guests that are *perfectly* byte-stream and opcode-first, and they do not use XBYTE at all. There are others whose instruction shape is a poor fit, and they use half of it.

**Three decisions** predict it better, and this chapter is about them.

## 7.1 Two assets, three decisions {#sec-7-1}

XBYTE gives you two separable things:

1. **Auto-fetch** — the FIFO pulls the next byte and the engine dispatches it with **no software in the loop**.
2. **Table/EXECF dispatch** — one indexed jump-plus-skip selects the handler.

You can take the second without the first. *When* you can take each one depends on the three mechanisms that make up an interpreter:

| Decision | The question | What answers it |
|----------|--------------|-----------------|
| **The fetch** | Where do the guest's *instructions* come from? | the FIFO — **or** code you write |
| **The dispatch** | How do you get from opcode to handler? | a jump table · `EXECF` · XBYTE |
| **The memory model** | How does the guest read and write its *data*? | hub · external RAM · memory-mapped I/O |

The dispatch is **independent of the other two**, and one emulator lets you see it directly. Marco Maccaferri's P2 8086 PC-XT emulator was published in two variants that differ only in where the guest's memory lives: one keeps it in hub, the other in external PSRAM. Diff the two and **about a hundred lines change out of more than eight thousand — and not one of them is in the dispatch.** The opcode table, the decode and the handler jump are the same in both. (Both variants, and a second 8086 emulator that takes a different dispatch rung, are in Appendix C.)

## 7.2 The dispatch ladder {#sec-7-2}

Dispatch is a **ladder with three rungs**, and you may stop on any of them.

```{=latex}
\DiagDispatchLadder
```

| Rung | What you write | What the P2 does for you |
|------|----------------|--------------------------|
| **1 — jump table** | fetch the opcode · index a table · `JMP` through it | nothing special — this works on any processor |
| **2 — `EXECF` dispatch** | fetch the opcode · index a table · `EXECF` through it | the **skip pattern** rides along, so one handler body serves many opcodes (§4.4) |
| **3 — XBYTE** | *nothing* — arm it once | fetch **and** dispatch, in hardware, for six clocks |

The **same guest processor** — the 8086 — has been emulated on the P2 at rung 1 *and* at rung 2, in two programs by one author (Appendix C). One reads its opcode, indexes a table in hub, and jumps:

```pasm2
' rung 1 - a plain jump table
                call    #read_opcode        ' fetch it yourself
                push    #next_op            ' your own return address
                jmp     opimpl              ' ...and a plain jump
```

The other builds `EXECF` entries and lets the skip pattern collapse whole families of opcodes onto shared bodies:

```pasm2
' rung 2 - EXECF dispatch, skip pattern along for the ride
                call    #read_opcode        ' still fetch it yourself
                push    #next_op            ' still your own return address
                execf   opimpl              ' ...but now jump AND skip
```

Both hand-roll the **fetch**. Both push their **own** return address. The only difference is the last instruction — and that difference buys the whole shared-body idiom.

::: tip
**You can take the dispatch asset without taking the engine.** `EXECF` plus a LUT table is available to any program, any time, with no arming, no `$1FF`, and no constraint on where the guest's code lives. Most working P2 emulators live exactly here, on rung 2; §7.3 explains why.
:::

## 7.3 The coupling decision {#sec-7-3}

They stop at rung 2 because of the fetch. Taking auto-fetch ties the guest's code to hub, so it is a decision to make on the first day.

The FIFO reads only **hub memory**, so:

> **XBYTE's auto-fetch requires the guest's code to live in hub RAM.**

If the guest's program fits in hub, auto-fetch is free speed and you should take it. A bytecode language, a small stack machine, an 8-bit micro's ROM — these fit.

But a console's ROM is *megabytes*. It lives in external PSRAM or HyperRAM, and the FIFO **cannot reach it at all**. So the emulator must supply its own fetch: a routine that pulls bytes from external memory, usually through a prefetch queue. And the moment you write that routine, XBYTE's auto-fetch has nothing left to do.

Now recall §7.1's measurement — the emulator published in a hub variant and a PSRAM variant, a hundred lines apart, dispatch untouched. That was possible because they had hand-rolled the fetch: their fetch went through the memory path like every other access, so when the memory backend changed, the fetch followed with it.

Had they taken auto-fetch, that port would have forced a far larger rewrite — auto-fetch ties the guest's code to hub, and undoing that means replacing the fetch throughout.

::: caution
**Decide this on the first day, not the first port.** If there is any chance your guest will outgrow hub, do not take the auto-fetch. It is the one decision in this chapter that is expensive to reverse — every other rung-3 choice can be walked back by editing a table.
:::

There is a second cost. XBYTE reads its dispatch table from **LUT**, and LUT is a cog resource that the rest of your system also wants — for a prefetch queue, a palette, a line buffer, a sine table. An emulator that needs LUT for one of those must move its dispatch table off LUT, and XBYTE goes with it. The FIFO is contended the same way: a cog streaming a video framebuffer through the FIFO cannot also use it to fetch instructions, even if the guest's code lives in hub. Chapter 3's resource budget (§3.6) is the second half of this decision.

**Where the guest — and its assets — come from.** All of that is about where the guest's code *runs*; a separate question is where it *comes from*. A guest's program, its ROMs, and its media are loaded into hub or PSRAM before anything executes, and on a P2 Edge module they load from one of two places on the module itself: the **16 MB SPI flash** or the **microSD socket** — which, on the Edge modules, **share the same four pins (P58–P61)**, so you reach one or the other, not both at once. Flash suits a single fixed guest that boots on power-up; a microSD card is the natural home for the bulky, swappable things — a shelf of ROMs, a library of disk images — read on demand through a community SD/FAT driver. Either way the shape is *load, then run*: nothing is fetched from the card at instruction speed.

**Which is why you do not page the guest from storage.** When a guest outgrows hub, the answer is to hold its image **whole in an external memory subsystem** and fetch from there. The **P2-EC32MB** Edge module is a good starting point; guests that need more are served by larger boards from other vendors and from builders in the P2 community, and a banked driver presents whichever one you have as a single address space — so the guest's image is addressed the same way whatever sits underneath it. What the board decides is how much you can hold and how fast you can reach it. What it never changes is that **the fetch is yours to write**. Swapping pieces of code in and out from microSD as the guest runs — an overlay or demand-paging scheme — does not suit this machine: a card read is orders of magnitude slower than a PSRAM access, and a guest branches wherever it likes, so there are no quiet boundaries to confine the swapping to. Load the image into PSRAM once, and run it from there.

**External memory is shared.** The subsystem reaches its chips over a single external bus, and that one bus carries everything external: the emulator's guest-memory traffic *and*, on most projects, the **framebuffer the display streams to show the guest's screen**. **Bandwidth is usually the contest**, and the display's share is continuous and unforgiving (starve the framebuffer and the picture tears). Capacity binds less often, but it does bind — and not in proportion to the ROMs: a guest whose memory map is full of holes can need far more address space than its images add up to. So you budget the bus: size the display mode so its stream leaves headroom for the emulation, or keep a small guest in hub and give the external memory wholly to the picture, or lean on a driver that arbitrates between cogs — the shared community PSRAM driver the console emulators use does exactly this, giving each cog its own mailbox and serving them by strict priority or round-robin — so a video cog and an emulation cog can share the bus without the picture breaking.

## 7.4 There is no loop body {#sec-7-4}

The third decision is why some emulators decline XBYTE for reasons that have nothing to do with memory.

**XBYTE's loop is hardware. There is no loop body.**

In a software interpreter, the dispatch loop is a *place* — a few instructions that run once per guest instruction, where cross-cutting work naturally lives. Between one guest instruction and the next, the dispatch loop of a real Z80 core may:

- **arbitrate the bus** it shares with another guest processor;
- reserve a **hook slot** — a `NOP` that can be patched into a jump — for breakpoints and tracing;
- **pace the emulation**: compute elapsed time against the guest's cycle budget and `WAITX` to throttle the P2 *down* to real Z80 speed;
- set up per-instruction register state;
- clear the **prefix state** left by the previous instruction;
- tick the Z80's **refresh register**, which the guest's own software can read.

All of that is in one place, once per instruction. (MegaYume's Z80 core does the bus-arbitration, pacing, and refresh among them — §C.4.)

Under XBYTE, **none of that has a place of its own.** The engine goes from your handler's `_RET_` straight to the next handler's first instruction, in hardware, in six clocks. There is no gap. Every one of those six concerns has to move *inside the handlers*.

**The work is still possible, but you have to place it yourself.** There is more than one worked answer, and rung-3 emulators have shipped using them.

**The cheapest answer is to stop thinking per-instruction and start thinking per-family.** A shipped 8080 emulator polls for guest interrupts in the shared tail that ends its **control-flow** handlers: a dozen jump, call and return bytecodes route through those same few instructions, so a single `JATN` covers all of them. It costs two clocks when one of those bytecodes runs, and nothing at all when any other does. A guest that is about to branch is also a guest whose program counter is unambiguous, which is what makes that placement defensible and not merely cheap. What it buys is *bounded* latency rather than *immediate* latency — the interrupt waits until the guest next branches. Chapter 17 lays the choices out and prices them (§17.3).

**The skip pattern can also switch this work on and off.** Every dispatch-table entry carries its own 22-bit skip pattern, and `SKIPF` *leaps* rather than cancels, so instructions a pattern skips cost essentially nothing (§4.2). A handler can therefore carry a **gated call-out** — a line present in the code and leapt by the patterns that do not want it. Give a second table the same handler addresses with patterns that *include* that line, and changing tables changes whether the cross-cutting work runs: persistent `SETQ` for a mode you enter and leave, one-shot `SETQ2` for exactly one bytecode (§10.3). Two tables at once is established practice — Parallax's Spin2 interpreter and the community's ZPU interpreter both do it (§18.4, §C.7) — though both use the second table to redirect dispatch rather than to instrument it.

**Where the call-out sits decides when its work happens.** A pattern bit governs each line independently, so the gated line can go anywhere in the body — and what you choose is whether the work happens *before* the guest instruction's work or *after* it:

- **Before** the body's work, the call-out sees the *previous* guest instruction's completed state. The boundary is clean, but this instruction has already been fetched: an interrupt taken here must return to it, at `PB` − 1, or the guest loses it. §17.4's code polls after the work instead. One caution: do not make it the body's *first* instruction — that line is the one you branched to in order to run, and skipping it costs 2 clocks (§4.2). Put it after the instruction every member runs.
- **After** the work and before the return, the call-out sees *this* instruction's result — which is what cycle accounting, flag and refresh bookkeeping, and tracing an outcome all need. This is where the shipped 8080 emulator puts its `JATN`, in the shared tail immediately before the closing `_RET_`, and §17.3's consistent-state rule points the same way: a handler that has finished its work and is about to return is a safe boundary, while the middle of a multi-step address computation is not.
- **Between steps**, for work that has to interleave with a multi-step operation.

And nothing limits you to one. Each gated line has its own bit, so a body can carry several call-outs, independently switched, as long as the bits and the cog space last.

**The prologue only needs to be one instruction**. Skipping is **suspended for the duration of a `CALL`** (§13.1), so a single `CALL` in the prologue reaches a routine of any length, and that routine's instructions are immune to the pattern that selected it. Beyond the clocks it spends, nothing limits what the call-out does, so it can carry three or four separate jobs.

Count the costs before building on it. The prologue occupies cog space in every handler that carries it, a second full-size table is another 256 longs out of a 512-long LUT, and everything the call-out does is paid on every dispatch that runs it. **Whether this works at your handler sizes and your table size is yours to prove** on your own guest.

**The cog's own interrupts still work** — one that arrives during a dispatch waits for it to finish, and the bytecode stream carries on afterwards (§9.4). Work that is *periodic* rather than *per-instruction* — pacing against a clock, a watchdog, servicing a device — can live in an interrupt handler and cost the dispatch path nothing at all. An interrupt can arrive at any point in a handler, which is why §9.4 also tells you where to fence. For anything driven by elapsed time rather than by instruction count, use an interrupt.

::: hardware
**XBYTE gives you hardware dispatch and takes away the one place where per-instruction work naturally lives.**

A software loop costs you about five extra clocks per instruction (§9.2) and gives you **a place for that work**. XBYTE hands those clocks back and takes the place away. Whether that suits you turns on how much cross-cutting work your guest demands **and how much of it can attach to a family rather than to every instruction**. Work that must genuinely happen on *every* instruction — cycle-accurate timing above all — is the kind that cannot be confined to a family, and it is where the missing loop body costs the most.
:::

The missing loop body also affects debugging. An emulator that *does* use XBYTE, when its author needed to trace guest execution, took the direct route: **comment the engine out** and substitute the software dispatch loop of §6.4, with a `debug()` in the middle. An emulator that never armed XBYTE simply leaves a `NOP` in its loop and patches it when needed. Chapter 13 takes the whole subject up once you have the engine; count it here as part of what rung 3 costs.

## 7.5 Choosing, in order {#sec-7-5}

The three decisions have a natural order, because each one constrains the next.

1. **Where will the guest's code live?** If it fits in hub, auto-fetch is available. If it must live in external memory, auto-fetch is off the table — **and so is XBYTE**, because the engine is fetch-and-dispatch together. Stop at rung 2.
2. **How much per-instruction cross-cutting work does the guest demand?** Cycle-accurate timing, interrupt polling, bus sharing, refresh registers, tracing. If the answer is "a lot," you want a loop body, and XBYTE takes it away. Stop at rung 2.
3. **Is LUT free?** XBYTE needs 256 longs of it. If your palette, prefetch queue, or line buffer has already claimed LUT, the table goes to hub — and XBYTE cannot read a table in hub. Stop at rung 2.

Any of the three can stop you at rung 2. Only one combination — **code in hub, little cross-cutting work, LUT free** — arrives at rung 3.

```{=latex}
\DiagThreeDecisions
```

That combination describes what XBYTE was built for: **an interpreted language.** A bytecode VM keeps its program in hub, does no cycle-accurate anything, and wants its LUT for exactly one thing. The P2's own Spin2 interpreter is one.

Chapter 8 turns these three decisions into a per-processor survey: what each classic guest will actually cost you.

## 7.6 Why the 6502 {#sec-7-6}

The capstone in Chapter 16 is the **6502**, and this chapter's framework makes the choice concrete:

- **Its code fits in hub.** A 6502's entire address space is 64 KB — it fits in hub with room to spare, so auto-fetch is genuinely available. This is decision one, and the 6502 passes it where a console does not.
- **Byte-stream, opcode-first.** Every instruction begins with a one-byte opcode followed by 0–2 operand bytes. `RFBYTE` fetches the opcode; `RFBYTE`/`RFWORD` pull its fixed-width operand bytes — **not** `RFVAR`/`RFVARS`, which decode variable-length (self-sizing) values and would misread any operand byte ≥ `$80`. (`RFVAR` belongs to a bytecode VM's operands — §14.2 — not a fixed-width guest CPU.)
- **A table that fits.** The 6502 defines about 151 of 256 opcodes — a 256-entry table maps them directly, one bytecode per opcode.
- **Regular families.** Its addressing modes and ALU operations are regular enough that the shared-handler idiom (§4.4) collapses many opcodes onto a few bodies — a natural showcase for skip patterns.

The **8080** and **8051** fit equally well and would make fine alternates. The 6502 is chosen for familiarity.

::: caution
Our 6502 is a **teaching artifact** — it takes rung 3 because rung 3 is what this book is about. A 6502 emulator that had to be **cycle-accurate**, or whose ROM lived in external memory, would land on rung 2 like most of the CPU emulators in Appendix C. The technique is what transfers; the rung is a decision you make for *your* guest, not one this book makes for you.
:::

# Chapter 8: What Will Hurt — A Guest-CPU Survey {#ch-8}

Chapter 7 gave you three decisions. This chapter answers them for the processors people actually emulate, so you can see what each one will cost.

It uses two tables, one for each of two questions: *"can I use the engine at all?"* and *"what is going to hurt me regardless?"*

## 8.1 How to read this survey {#sec-8-1}

A guest processor is hard or easy **relative to the three decisions**, and the survey is organised that way. Some rows carry a mark:

> A **•** in the **Real?** column means a working P2 implementation of this guest exists, and the row reports **what it actually does**. Appendix C will point you at it.
>
> An unmarked row applies Chapter 7's model to the guest's *documented* behaviour. That model has been checked against every marked row in this table — but a row **without** the mark is **reasoning, not observation**, and you should trust it a little less than a marked one.

## 8.2 Can you take the engine? {#sec-8-2}

The first decision dominates: **where does the guest's code live?** The FIFO reads hub, so a guest whose program fits in hub can be auto-fetched, and one whose program cannot, cannot.

| Guest | Real? | Guest address space | Instruction shape | Realistic rung |
|-------|---|---------------------|-------------------|----------------|
| **6502 / 65C02** | • | 64 KB — **fits hub** | byte, opcode-first | **2** with cycle pacing (§C.5) · **3** without |
| **8080** | • | 64 KB — fits hub | byte, opcode-first | **3 — XBYTE** |
| **Z80** | • | 64 KB — fits hub | byte, opcode-first | **2** — needs cycle pacing |
| **6809** | | 64 KB — fits hub | byte, opcode-first | **3 — XBYTE** |
| **8051** | | 64 KB code — fits hub | byte, opcode-first | **3 — XBYTE** |
| **CHIP-8** | | 4 KB — fits hub | 2-byte, nibble-decoded | 3 — via compression (§11.3) |
| **65816** | • | 16 MB — **off-chip** | byte, opcode-first | **2** — the ROM cannot be streamed |
| **68000** | • | 16 MB — off-chip | 16-bit word opcodes | **1** — a jump table on the top nibble |
| **x86 (8086)** | • | 1 MB, **segmented** | byte, but `CS:IP` | **2**, and **1** (§C.6) |
| **ARM / MIPS** | | — | 32-bit fixed words | **2**, or **JIT** |

::: caution
**The 65816 shows why the address space comes first.** It is byte-stream and opcode-first — by instruction shape *identical* to the 6502, which can take rung 3. And the working P2 implementation of it uses **neither** XBYTE nor auto-fetch, because a 65816 machine's ROM is megabytes and lives off-chip.

The address space decided it, not the instruction shape.
:::

## 8.3 What will hurt anyway? {#sec-8-3}

The rung you land on says nothing about how hard the *guest* is. These costs are yours no matter which rung you stand on.

| Guest | Prefixes | Flags | Decimal | Guest interrupts | Cycle accuracy |
|-------|----------|-------|---------|------------------|----------------|
| **6502 / 65C02** | none | N,V,Z,C — cheap | **`D` flag** on `ADC`/`SBC` | IRQ + NMI vectors | needed for games |
| **65816** | none | + `M`/`X` width bits | `D` flag | IRQ, NMI, ABORT | **required** |
| **8080** | none | + auxiliary carry | **`DAA`** | `RST` vectors | modest |
| **Z80** | **`CB`/`ED` map · `DD`/`FD` modifier** | full `F`, incl. `H` and `N` | **`DAA`** | modes 0/1/2 + NMI | **required** |
| **6809** | **`$10`/`$11` — map** | `CC` register | `DAA` | IRQ, FIRQ, NMI | modest |
| **8051** | none | `PSW` | `DA A` | 5 sources, 2 levels | modest |
| **68000** | none | `CCR` + the `X` bit | `ABCD`/`SBCD` | 7 levels, vectored | **required** |
| **x86 (8086)** | **`$0F` map (286+) · segment/`REP`/`LOCK` modifier** | the lazy-flags problem | `AAA`/`DAA` family | `INT` + the `IF` flag | modest |
| **ARM / MIPS** | — | `NZCV` (ARM) | none | exception vectors | rarely |
| **CHIP-8** | none | `VF` only | none | none — timers only | timers only |

The rest of this chapter takes each column in turn and says what it costs you on the P2.

## 8.4 Prefixes are two different things {#sec-8-4}

Two kinds of prefix look identical in a hex dump and need opposite treatment. A **map prefix** — 6809 `$10`/`$11`, Z80 `CB`/`ED`, x86 `$0F` (286+) — selects a *different opcode map*, changing *which* handler runs; one-shot `SETQ2` hands you the alternate table. A **modifier prefix** — x86 segment/`REP`/`LOCK`, Z80 `DD`/`FD` — changes *how* a handler behaves, not which one runs, and wants a **state register**, not a table. Confuse the two and you either build a table you never needed or decode the wrong instruction — and the **Z80 carries both**. Chapter 18 builds both mechanisms in full; at survey level the cost is simply *knowing which kind each of your guest's prefixes is.*

## 8.5 Flags — an easily missed cost {#sec-8-5}

The P2 has two flags: `C` and `Z`. Your guest almost certainly has more, and every one of them must be *computed*, *stored*, and *read back* — on every instruction that touches them.

For many guests this is the largest hidden cost, and it scales with how faithful you must be.

- **6502** is kind: `N` and `Z` fall out of the result almost free, and `C`/`V` are cheap. A single shared `set_nz` helper serves most of the instruction set.
- **Z80 and 8080** are not kind. The Z80's `F` register carries **`H` (half-carry)** and **`N` (subtract)** bits that exist for one reason: to make `DAA` work afterwards. They are pure bookkeeping — no program reads them directly — and you must maintain them anyway, on every arithmetic instruction, or `DAA` produces the wrong answer.
- **x86** is where emulators traditionally cheat, and the cheat has a name: **lazy flags.** Rather than compute all six status flags on every ALU operation, you store the operands and the operation, and only *derive* the flags if something actually reads them. In practice many instructions' flags are never read. It is a large win and a large complication.

Both fragments below serve a guest addition. The first is the 6502's whole `N` and `Z` work, shared by most of its opcodes. The second is a Z80 add with its `H`, `N` and `C`; the Z80's other flags would come on top.

```pasm2
' 6502: N and Z fall out of the result, and one helper serves most opcodes
set_nz          testb   val, #7      wc      ' C = bit 7 of the result
                bitc    pf, #7               '   -> guest N
                test    val, #$ff    wz      ' Z = (result == 0)
        _ret_   bitz    pf, #1               '   -> guest Z
```

```pasm2
' Z80: an 8-bit add, plus two bits no program will ever read
                mov     lo, a                ' rebuild the low nibbles,
                and     lo, #$0f             '   because H is a carry
                mov     t, b                 '   out of bit 3 and the P2
                and     t, #$0f              '   has no such flag
                add     lo, t
                testb   lo, #4       wc      ' C = carry out of bit 3
                bitc    zf, #4               '   -> H, for DAA's benefit
                bitl    zf, #1               ' N = 0: this was an add
                add     a, b                 ' ...then the real addition
                testb   a, #8        wc      ' C = carry out of bit 7
                bitc    zf, #0               '   -> guest C
                and     a, #$ff              ' back to 8 bits
```

(The last three lines are the ordinary price of an 8-bit register held in a 32-bit one: the P2's own carry comes from bit 31, so the guest's is read from bit 8.) Nothing in the second fragment is optional. `H` and `N` exist so that a later `DAA` produces the right answer (§8.6), no guest program reads them directly, and omitting them is a bug that appears only in decimal arithmetic, long after the code that caused it. The cost is eight extra instructions, for `H` and `N` alone, on every arithmetic opcode in the set.

::: tip
The F bit (§11.4) can help here, but not as a guest flag register. It does not carry your *guest's* flags — it writes the **low two bits of the table index** into `C` and `Z` at dispatch. That is a way to let one handler body branch four ways on which opcode selected it. Your guest's flags live in a cog register you maintain yourself.
:::

## 8.6 Decimal mode {#sec-8-6}

Decimal mode is easy to under-test: almost every 8-bit guest has one, and a test program rarely exercises it until real software trips over it.

The 6502's `D` flag silently changes what `ADC` and `SBC` *mean*. The 8080, Z80 and 6809 instead provide `DAA`, which corrects a binary result to a packed-BCD one **after the fact** — and to do that, `DAA` must know the half-carry and (on the Z80) whether the last operation was an add or a subtract. That is why those bookkeeping flags in §8.5 exist, and why you cannot skip them.

**Decimal mode is small, fiddly, well-specified, and testable.** Write it early and test it against a known-good table. Deferred, it tends to resurface later as a puzzling bug — a miscomputed score, a wrong address — that is slow to trace back to decimal mode.

## 8.7 Guest interrupts {#sec-8-7}

Every guest but CHIP-8 has them, and servicing them under a *hardware* dispatch loop is the problem Chapter 17 exists to solve. At survey level:

- **The guest's interrupt-enable flag is just a cog register you own.** `DI` and `EI` become one instruction each.
- **Where you poll matters more than how.** With a software loop you poll once, in the loop. Under XBYTE **there is no loop** (§7.4) — so the poll must live inside handlers, at points where interrupting is safe. You choose those points when you design the handlers.
- **The guest decides *when* it accepts, not just whether.** Enable-delays (the Z80/8080 `EI` waits one instruction), prefix and atomic sequences that hold interrupts off, and interruptible-and-resumable instructions are all part of the guest's architecture — a faithfulness dial most emulators leave off, and one §17.3 shows how to honour when a guest's own code depends on it.

The Z80's three interrupt modes and the 68000's seven vectored levels are more *bookkeeping* than the 6502's single IRQ line, but the mechanism is the same in all of them.

## 8.8 Cycle accuracy {#sec-8-8}

Ask this question early, because the answer changes your architecture.

**If the guest drives hardware whose timing is visible** — a video signal, an audio channel, a raster interrupt — then instruction-level timing is not enough. You must count the guest's cycles and *pace* the emulation to them. Real implementations do this by computing elapsed time against the guest's cycle budget and using `WAITX` to throttle the P2 **down** to the guest's speed, once per instruction.

**That per-instruction pacing has no cheap home under XBYTE** (§7.4). It is the one kind of cross-cutting work that cannot be confined to a family of handlers — by definition it runs on every instruction — so it is paid on every dispatch, which is most of what the software loop was charging for in the first place. This is why cycle accuracy and rung 3 pull against each other, and why the Z80 row in §8.2 carries the caveat it does.

If your guest is a language runtime, a scripting VM, or a self-contained program with no externally visible timing, you need none of this — and rung 3 is yours.

## 8.9 Edge cases {#sec-8-9}

Three more costs depend on your particular guest, and none of them are P2-specific:

**Undocumented opcodes.** The 6502's illegal opcodes and the Z80's `IX`/`IY` half-register instructions are used by real software — demos and copy-protection especially. They cost you table entries, not architecture. Decide up front whether you are emulating the *specification* or the *silicon*; they are different machines.

**Self-modifying guest code.** Harmless when your handlers read the guest's memory on every fetch — which, if you hand-rolled the fetch, they do. But if you have taken **auto-fetch**, the FIFO may have already read ahead past code the guest just rewrote. That is one more reason a self-modifying guest wants rung 2, though not an absolute one. You *can* keep auto-fetch and still honour a rewrite by re-priming the FIFO with `RDFAST` before the affected fetch: `RDFAST` re-initialises the FIFO, discarding the bytes it prefetched past the change, so the next read comes fresh from hub. The catch is that re-priming makes the FIFO refill from hub every time — erasing the very prefetch that made auto-fetch worth taking — so doing it on every instruction pays rung 2's price while still on rung 3. (A guest that rewrites code only occasionally can be smarter: flush *only* when a store lands in the code region, not blindly per instruction.) The technique works, but the usual answer stays rung 2.

**Memory-mapped I/O and banking.** The guest's address space is rarely flat. A clean way through: make the memory-access routine a **register holding an address**, so the routine itself can be swapped per region — ROM, RAM, I/O, banked window. `CALL` through it, and the map becomes data instead of a chain of comparisons.

## 8.10 Reading the survey for your own guest {#sec-8-10}

The method also works for a guest that is not listed. Ask, in this order:

1. **Does the guest's code fit in hub?** No → rung 2. Stop.
2. **Does anything about it need cycle-accurate pacing?** Yes → rung 2, most likely. Stop.
3. **Is LUT free?** No → rung 2. Stop.
4. **Is the first byte an opcode that can index a table?** Yes → rung 3 is genuinely available to you.

Then, whichever rung you land on, the columns of §8.3 are your work list — flags, decimal, prefixes, interrupts — and those you owe your guest regardless of what the P2 does for you.

# Part IV: The XBYTE Engine

Part II built the pieces: the skip family, the FIFO stream, the LUT dispatch table. Part III weighed them, and if you are reading on, your answers pointed at the engine. This Part covers the engine itself: the cycle that runs those pieces in hardware, the single instruction that arms it, the table-size and compression options that shape it, the rules the handlers must follow, and how to see inside a loop that has no body. It is the reference for how XBYTE behaves.

# Chapter 9: The Dispatch Cycle {#ch-9}

XBYTE's dispatch is the hand-written loop of §6.4, executed by hardware as a fixed sequence. The *Parallax Propeller 2 Documentation v35* specifies it as an **8-clock** sequence with a **6-clock overhead** per bytecode. This chapter walks it clock by clock. Knowing exactly what the engine touches, and when, lets you reason about `PA`, `PB`, the flags, and timing inside a handler.

## 9.1 The eight clocks {#sec-9-1}

Each bytecode dispatch runs this sequence. Clock 1 overlaps the `_RET_` that ended the previous handler, which is why the per-bytecode overhead is 6 clocks, not 8.

| Clock | XBYTE activity | What it means |
|-------|----------------|---------------|
| 1 | `RFBYTE` bytecode · `SKIPF #0` | fetch the next bytecode from the FIFO; cancel any leftover skip pattern from the previous bytecode |
| 2 | `MOV PA,`bytecode · `RDLUT` | write the bytecode to `PA` ($1F6); begin the table read indexed by it |
| 3 | `RDLUT` (data → D) | the table's EXECF operand arrives |
| 4 | `EXECF D` (begin) | start the dispatch jump-plus-skip |
| 5 | `MOV PB,`(GETPTR) · `MODCZ` · `EXECF D` (branch) | write the FIFO pointer to `PB` ($1F7); set C,Z from the index if enabled; take the branch |
| 6 | flush pipeline | the branch flushes the pipeline |
| 7 | reload pipeline | the pipeline reloads at the handler |
| 8 | first handler instruction | the handler's first instruction executes; on its closing `_RET_`/`RET`, loop to clock 1 |

The engine fetches, writes `PA`, looks up, writes `PB`, optionally sets flags, and branches — the entire fetch-look-up-execute loop — and hands control to your handler at clock 8.

```{=latex}
\DiagDispatchCycle
```

## 9.2 The overhead, exactly {#sec-9-2}

The figures from the silicon documentation are:

- **6 clocks** — the dispatch **overhead** per bytecode, *"including `_RET_` at the end of each bytecode routine."* The handler's own work is on top of it.
- **9 clocks** — the overhead of the **software** equivalent (*"2+3+4, or 9, clocks to get the next bytecode, look it up, then execute that bytecode's routine"*). It does **not** include the return at the end of the routine, so do not subtract it from the 6.
- **8 clocks** — the **minimum total loop**: a routine *"as short as a single 2-clock instruction with a `_RET_` prefix"* gives 6 overhead + 2 body. The software loop with the same routine takes **13**: the 9, plus 4 for the routine and its return. **13 against 8 is the fair comparison: 5 clocks saved on every bytecode.**

::: hardware
These are **hardware dispatch** clocks — a property of the engine, measured against the P2's sysclk. They are not the run time of any particular interpreted language's methods, which depend on the handlers a given interpreter ships. The figure to cite for XBYTE is the 6-clock overhead.
:::

## 9.3 Flags {#sec-9-3}

At clock 5 the engine can write **C** and **Z** from bits 1 and 0 of the table index, when the **F bit** is set in the mode operand (Chapter 11). When F is clear, dispatch leaves the flags alone, so a handler can carry flag state across bytecodes deliberately.

## 9.4 Interrupts, and protecting a handler from them {#sec-9-4}

XBYTE leaves a cog's interrupts working. One that arrives **during a dispatch waits** until the dispatch is done; it is then taken in your handler, and the bytecode stream carries on afterwards.

The interrupt routine shares the cog with the engine, so:

- **It must not use the FIFO.** The FIFO is carrying the bytecodes.
- **It must leave `$1FF` on top of the hardware stack**, where the next `RET` or `_RET_` will look for it. Anything it pushes, it pops.

The usual duty of any interrupt routine applies as well: the P2 saves only the return address, `C` and `Z`. The routine must save and restore anything else it changes that your handlers use. `PA` and `PB` head that list, because the engine writes them once per dispatch and your handler may still need them.

**An interrupt can also land in the middle of your handler.** The bytecode stream is safe, but work your handler had half done is not protected.

::: caution
**If a handler performs a multi-instruction sequence that must not be interrupted, you must fence it yourself.**

The cases are:

- a **CORDIC** operation, when the interrupt routine uses the CORDIC too, or when you have several commands overlapping in the pipeline — an interrupt between a command and its result can leave you with somebody else's answer, or none;
- a **read-modify-write** of a variable this cog's own interrupt routine also uses;
- any sequence where a scratch register holds a half-finished value that a second entry to the same code would clobber.

The fence is **`REP`**. A `REP` block cannot be interrupted, so wrapping the critical sequence in a one-iteration `REP` shields it:

```pasm2
                rep     @.done, #1          ' shield: no interrupt inside
                qmul    x, y                '   CORDIC command...
                getqx   lo                  '   ...and its result
.done
```

```{=latex}
\tcbbreak
```

**Finish the skip pattern before the `REP`.** Every remaining bit of the handler's pattern must be 0 by the time the `REP` executes, so put the fence below the last line any bytecode skips.

**`REP` holds off this cog's interrupts, and nothing else.** Another cog can still read or write the same hub variable while the block runs. Data shared between cogs needs a **lock**.

The P2's own Spin2 interpreter — the reference XBYTE program, written by the silicon's designer — uses exactly this fence **repeatedly** (well over a dozen times in its source), guarding CORDIC operations and shared-variable updates.
:::

**XBYTE leaves interrupts working, and you decide where they may not go.** A cog with no interrupts enabled needs no fence at all, and neither does a handler that shares nothing with the interrupt routine. A handler that shares a register, a variable or the CORDIC with it needs one every time.

# Chapter 10: Arming XBYTE {#ch-10}

Starting the engine is a single instruction. It does two things at once and relies on a value already sitting on the hardware stack. This chapter covers the arming sequence, the `$1FF` convention, and the persistent-vs-one-shot choice.

## 10.1 One instruction, with $1FF on the stack {#sec-10-1}

From the *Parallax Propeller 2 Documentation v35*: *"Starting XBYTE and establishing its operating mode is done all at once by a `_RET_ SETQ {#}D` instruction, with the top of the hardware stack holding `$1FF`."*

So arming XBYTE takes two things in place:

1. **`$1FF` on top of the hardware stack** — this is the address every bytecode routine "returns to." When a handler ends in `RET`/`_RET_`, the return target `$1FF` is what triggers the engine to fetch and dispatch the next bytecode.
2. **A `_RET_ SETQ {#}D`** — the `_RET_` prefix performs the return to `$1FF`, which stays on the stack, and, in the same step, **SETQ** loads the **mode operand** D that configures the engine.

```pasm2
                rdfast  #0, ##program       ' 1. point the FIFO at the
                                            '    bytecode stream
                push    #$1ff               ' 2. return target for every
                                            '    bytecode routine
        _ret_   setq    #$100               ' 3. arm: 256-entry EXECF
                                            '    table at LUT $100 - XBYTE
                                            '    starts now
```

After that `_ret_ setq`, the engine is running: it fetches the first bytecode and dispatches it, and keeps going until stopped. The `$1FF` is **not consumed** as it goes — the *Parallax Propeller 2 Documentation v35* is explicit that the triggering return *"does not pop the stack,"* so the single `PUSH` you did at arm time serves *every* dispatch that follows, sitting on the hardware stack for as long as the engine runs. (That it is never popped has a consequence when you eventually leave the engine — §12.4.)

::: caution
**The `$1FF` must be on the stack before the arming `_RET_`, and you put it there with `PUSH #$1FF`.**

Without it, the `_RET_` simply returns wherever the stack happens to point and **the engine never engages** — silently. Nothing faults; your program just runs on as if you had never armed it, so the cause can be slow to find.

In particular, **a `CALL` will not do the job for you.** A `CALL` pushes *its own* return address, which is not `$1FF`. Every working implementation — the documentation's own demo included — writes the explicit `PUSH`.
:::

## 10.2 The mode operand {#sec-10-2}

The D value handed to SETQ is the **mode operand**. It packs four choices, all detailed in Chapter 11:

- the **table base address** in LUT (the high bits),
- the **table size / compression** selection (which bit pattern),
- the **index form** (bit 1) — for every size below 256, whether the table is indexed from the bytecode's *low* bits or its *high* bits, and
- the **F bit** (bit 0) — whether dispatch writes the flags.

For a full 256-entry table at LUT base `$100` with flags untouched, the operand is `$100` — table base in the high bits, the size/F bits clear. Chapter 11 is the full map.

**Bit 1 changes what a bytecode means, and nothing reports a wrong setting.** With bit 1 clear the table is indexed from the bytecode's low bits (the *primary* form); with it set, from the high bits — which frees the low bits to travel into `PA` as an operand. The §11.2 patterns show it directly: `%AAxx0010F` and `%AAxx0011F` are the *same* 128-entry mode, differing only in this bit. **In 256-entry mode the bytecode already fills all eight index bits, so bit 1 has nothing to choose there.** Leave it **0** unless you specifically want a smaller table's high-bits form.

Every arming idiom in this book leaves bit 1 at 0, which selects the low-bits form. The 256-entry mode has no such choice to make. If you copy an arming sequence from these pages into a smaller-table design and want the high-bits form, that is the one bit to go back and set deliberately.

## 10.3 Persistent vs one-shot — SETQ and SETQ2 {#sec-10-3}

Two instructions set the mode. **SETQ** starts the engine; **SETQ2** is used only from a handler, once it is running. The choice between them is **orthogonal** to the operand value. The operand says *how* to dispatch; SETQ-vs-SETQ2 says *for how long*:

- **SETQ** arms the **persistent** mode. The configuration is retained and applies to **every** subsequent bytecode. This is how you start the engine and how it stays running.
- **SETQ2** arms a **one-shot** mode that applies to **exactly the next bytecode**, after which the engine automatically reverts to the mode last set by SETQ — *"without having to restore the original XBYTE mode afterwards."*

The one-shot form lets a VM keep a default dispatch table and *borrow* an alternate table for a single bytecode at a time. The classic use is a **prefix bytecode**: a bytecode whose handler issues `_ret_ setq2` to select an alternate table, so the *following* bytecode dispatches through that alternate table and then control returns to the default. This is exactly how a guest CPU's "extended opcode" pages are handled — the subject of the 6809 vignette in Chapter 18.

| | SETQ | SETQ2 |
|---|------|-------|
| Persistence | persistent — every bytecode | one-shot — the next bytecode only |
| After it fires | stays in effect | reverts to the last SETQ mode |
| Typical use | arm and run the engine | a prefix/alternate-table bytecode |

::: tip
For setting an XBYTE mode, remember "SETQ2 = the temporary one," and you will reach for the right one when building a prefix bytecode. (In a block move the "2" means something else: `SETQ2` moves LUT, `SETQ` moves cog registers.)
:::

::: caution
**`SETQ2` does two entirely different jobs, and only its surroundings tell them apart.**

This book uses it both ways:

```pasm2
                setq2   #256-1              ' (a) BLOCK MOVE:
                rdlong  $100, ##table       '     load 256 longs into LUT

        _ret_   setq2   #alt_mode           ' (b) ONE-SHOT XBYTE MODE:
                                            '     next bytecode only
```

Same mnemonic. In **(a)** it is a block-transfer count, consumed by the `RDLONG` that follows. In **(b)** it is an XBYTE mode operand, and the sign is the **`_RET_` prefix** in front of it.

The two never collide in practice, because a block move is followed by a memory instruction and a mode change carries its own return. But a misplaced one fails in a way that will not look like the mistake you made. When you read someone else's XBYTE code — or your own, six months on — **look for the `_RET_` first, then at the next line.**
:::

# Chapter 11: Table-Size & Compression Modes {#ch-11}

A bytecode set rarely needs all 256 codes, and LUT RAM is shared with everything else a cog does. XBYTE therefore supports smaller dispatch tables and a compression scheme, all selected by the **mode operand** handed to SETQ/SETQ2. This chapter is the reference for those modes and for the **F bit**.

## 11.1 Reading the mode operand {#sec-11-1}

The mode operand is written `%A...F` — a high field **A** that sets the LUT base address, a middle pattern that selects the table size, and the low **F** bit for flag writing. The same value chooses table base, size/compression, and flags at once. The table below is the full set from the *Parallax Propeller 2 Documentation v35*.

```{=latex}
\DiagModeOperand
```

## 11.2 Table sizes {#sec-11-2}

Every table size except 256 comes in **two index forms**, selected by **bit 1** of the operand (§10.2): the **primary** form (bit 1 = 0) indexes from the bytecode's *low* bits; the **alternate** form (bit 1 = 1) indexes from its *high* bits, leaving the low bits free as an operand in `PA`.

Here is the full set — every form the silicon accepts:

| LUT size | Index bits | Operand pattern | LUT base | Index from bytecode |
|----------|-----------|-----------------|----------|---------------------|
| **256** | 8 | `%A000000`*x*`F` | `%A00000000` | I = b[7:0] |
| **256** + compression | 8 | `%ABBBB00`*x*`F` (BBBB > 0) | `%A00000000` | b[7:4] < BBBB → I = b[7:0]; else one entry per group (§11.3) |
| **128** primary | 7 | `%AAxx0010F` | `%AA0000000` | I = b[6:0] |
| **128** alternate | 7 | `%AAxx0011F` | `%AA0000000` | I = b[7:1] |
| **64** primary | 6 | `%AAAx1010F` | `%AAA000000` | I = b[5:0] |
| **64** alternate | 6 | `%AAAx1011F` | `%AAA000000` | I = b[7:2] |
| **32** primary | 5 | `%AAAAx100F` | `%AAAA00000` | I = b[4:0] |
| **32** alternate | 5 | `%AAAAx101F` | `%AAAA00000` | I = b[7:3] |
| **16** primary | 4 | `%AAAAA110F` | `%AAAAA0000` | I = b[3:0] |
| **16** alternate | 4 | `%AAAAA111F` | `%AAAAA0000` | I = b[7:4] |

The more **A** bits the operand carries, the higher the LUT base can sit and the smaller the table — a 16-entry table needs only 4 index bits, so the other bits position it. The **256-entry mode is the exception to the bit-1 rule**: the bytecode already fills all eight index bits, so there is no low/high choice to make, and the mode table shows bit 1 as `x` there (§10.2). In its place, the 256 mode offers **compression** (§11.3) rather than an alternate index form.

## 11.3 Compression — sixteen bytecodes, one entry {#sec-11-3}

The 256-entry mode has a compression option, written `%ABBBB00xF` with the 4-bit threshold **BBBB** greater than zero. It lets *"sets of 16 bytecodes, which would use identical LUT values, … be represented by a single LUT value, effectively compressing blocks of 16 LUT values into single LUT values."*

The rule is on the bytecode's high nibble:

- if **b[7:4] < BBBB**, the bytecode indexes the table normally (I = b[7:0]) — these are the **primary** bytecodes, each with its own entry;
- if **b[7:4] ≥ BBBB**, the whole group of 16 that shares that high nibble maps to a **single** entry — these are the **extended** bytecodes.

The group entries sit directly after the primary ones, one long per group. Count the groups from the threshold, **I = b[7:4] − BBBB**, and the entry's LUT address is `%A_BBBB_IIII`: the base bit, the threshold, then the group number. With the table at `$100` and a threshold of `%1010`:

| Bytecodes | Group I | LUT entry |
|-----------|---------|-----------|
| `$00`–`$9F` | — | `$100`–`$19F`, one each |
| `$A0`–`$AF` | 0 | `$1A0` |
| `$B0`–`$BF` | 1 | `$1A1` |
| … | … | … |
| `$F0`–`$FF` | 5 | `$1A5` |

So this table is 166 longs, and LUT from `$1A6` up is yours.

This is most useful *"when the bytecode, which is always written to PA, is used as an operand within the bytecode routine."* A family like "push constant 0..15" can be 16 bytecodes that share one handler — the handler reads the actual value from `PA`. Sixteen bytecodes, one table entry, one routine.

## 11.4 The F bit — flags from the bytecode {#sec-11-4}

Bit 0 of the mode operand is the **F bit**:

- **F = 0** — dispatch does not affect C or Z; flag state carries across bytecodes.
- **F = 1** — at clock 5, dispatch writes **C = table index bit 1** and **Z = table index bit 0**.

In the 256-entry mode and the low-bits forms, those are the bytecode's own two lowest bits. In two cases they are not: a high-bits form takes them from higher up the bytecode, and a compressed group takes them from its group number (§11.3).

Setting F lets a routine *"differentiate behavior within a bytecode routine, especially in cases of conditional looping, where a SKIPF pattern would have been insufficient, on its own."*

In other words, when one handler must behave four slightly different ways and a skip pattern cannot express the difference, encode two selector bits in the bytecode's low bits and let the flags carry them in:

```pasm2
' Armed with F=1: each dispatch has set Z = index bit 0, C = index bit 1.
' One shared handler reads those two bits straight from the flags:
        if_z    jmp     #odd_variant        ' index bit 0 was 1
        if_c    add     stride, #1          ' next bit selects a behaviour
```

::: hardware
The F bit and the SKIPF pattern are complementary selectors. The skip pattern chooses *which instructions* a handler runs; the flags (via F) let those instructions *branch* on two bits of the table index. Compression, the SKIPF pattern, and the F bit together are how a small table serves a large, regular bytecode set.
:::

## 11.5 A real mode operand, decoded {#sec-11-5}

Here is the mode operand the **P2's own Spin2 interpreter** arms with — the reference XBYTE program, written by the silicon's designer:

```pasm2
        _ret_   setq    #$1A1               ' Spin2 interpreter's operand
```

`$1A1` is nine bits: `%1_1010_0001`. Lay it against the compression pattern `%ABBBB00xF` from §11.3:

| Field | Bits | Value | Meaning |
|-------|------|-------|---------|
| **A** | 1 | `%1` | table base = `%A00000000` = **LUT `$100`** |
| **BBBB** | 4 | `%1010` | compression threshold = **`$A`** |
| `00` | 2 | `%00` | the 256-entry-with-compression selector |
| **x** (bit 1) | 1 | `%0` | index-form select — no choice to make in 256 mode (§10.2), so `0` here |
| **F** | 1 | `%1` | **flags written** from the table index |

Read it back out in words: *a 256-entry dispatch table at LUT `$100`; bytecodes `$00`–`$9F` get individual entries; bytecodes `$A0`–`$FF` compress — each group of sixteen sharing one entry and one handler, which reads the actual bytecode from `PA`; and dispatch writes C and Z from the low two bits of the table index.* Those bits are the bytecode's own for `$00`–`$9F`, and the group number's for `$A0`–`$FF`: bytecode `$F3` is in group 5, so it arrives with C = 0 and Z = 1.

This single operand exercises §11.2, §11.3 and §11.4 at once.

::: tip
Work the other way when you design your own: decide the **base** (where in LUT can you afford 256 longs?), decide the **threshold** (how many bytecodes genuinely need their own handler, and where does the regular, operand-carrying tail begin?), then decide the **F bit** (do any handlers want two selector bits in the flags?). Concatenate, and you have your operand. The three choices are independent.
:::

# Chapter 12: Bytecode Routines {#ch-12}

The handlers are the code you write. XBYTE runs the loop between them, but the routines themselves must follow a few rules so the engine can re-enter cleanly. This chapter collects those rules and the idioms that come from them.

## 12.1 The rules a routine follows {#sec-12-1}

| Rule | Why |
|------|-----|
| Live in **cog or LUT RAM** | dispatch is an EXECF jump to a 10-bit cog/LUT address; hub-resident routines cannot be the EXECF target |
| End in **RET** or **`_RET_`** | the return to `$1FF` is what tells the engine to fetch the next bytecode |
| Respect the **hardware stack** (8 levels) | nested `CALL`s inside a handler share the cog's 8-level stack; overflowing it corrupts returns |
| Leave the **FIFO** to the stream | the FIFO is delivering the bytecodes; a handler that disturbs it must re-point it with **RDFAST** before returning (§12.3) |

Within those rules a handler is ordinary PASM2. It can call subroutines, read and write hub, drive pins, as long as it returns to `$1FF` when done.

::: caution
**Watch the stack depth.** XBYTE's re-entry rides on the hardware stack, and the stack is only 8 levels deep. A handler that calls a subroutine that calls another is fine; one that recurses deeply, or leaves calls unbalanced, will exhaust the stack and break dispatch. Keep handler call chains shallow.
:::

## 12.2 The bytecode as an operand — PA {#sec-12-2}

Because the engine writes the bytecode to **PA** (`$1F6`) before the handler runs, the handler can use the bytecode itself as data. This is what makes compression (§11.3) and the small-constant idiom work:

```pasm2
' "push small constant 0..15" - 16 bytecodes, one entry, one routine.
' The value lives in the low nibble of the bytecode, read from PA.
push_small
                mov     value, pa
                and     value, #$0f         ' the constant is in PA[3:0]
                call    #push_value         ' onto the VM stack
                ret                         ' back to XBYTE dispatch
```

## 12.3 Inline operands — the FIFO and PB {#sec-12-3}

A handler that needs a larger operand pulls it from the **FIFO**, which is sitting on the byte right after the bytecode (§5.3). Reading it with RFVAR/RFVARS/RFLONG advances the stream so the next dispatch lands correctly:

```pasm2
' "jump relative" - a signed offset follows the bytecode in the stream.
jmp_rel
                rfvars  offset              ' signed inline operand
                getptr  ptr                 ' position after the operand
                add     ptr, offset
        _ret_   rdfast  #0, ptr             ' re-point the FIFO -> branch
```

Re-pointing the FIFO with RDFAST is how a guest "branch" works under XBYTE: change where the stream reads from, and the next bytecode comes from the new location. Here the offset is measured from the next bytecode, which is where `GETPTR` points once the operand is read. `PB` is the other choice of base: it still points at the offset byte itself (§5.4), so an offset added to `PB` must be measured from there. Pick one, and assemble the offsets to match.

::: hardware
**`PB` is also how you get the stream back after you have left it.**

A handler may have to call out to hub code for a device, or run a routine that itself uses `RDFAST`. Either one leaves the FIFO pointing somewhere else, and when your handler returns, the engine will fetch the next "bytecode" from wherever the FIFO now happens to be.

The standard fix is two instructions:

```pasm2
' Handler that calls out to hub code, then resumes the stream cleanly.
op_port_write
                rfbyte  port                ' the port number, inline
                call    #hub_write_port     ' ...may disturb the FIFO
                add     pb, #1              ' step past the operand
        _ret_   rdfast  #0, pb              ' re-point the FIFO and carry on
```

`PB` held the read position from the moment the engine dispatched this bytecode (clock 5, §9.1), so it is still a valid anchor even after the FIFO has been used for something else. Adjust it for whatever operand bytes you consumed, `RDFAST` back to it, and the next dispatch lands exactly where it should.
:::

## 12.4 Stopping the engine {#sec-12-4}

XBYTE runs until a handler chooses **not** to return to `$1FF`. A "halt" bytecode's handler simply does not end in the dispatch-continuing return — it branches to ordinary code instead, leaving the engine. That is the clean way to exit: one bytecode whose handler jumps out of the loop rather than back into it.

**If the cog will arm more than once, pop the `$1FF` on the way out.** The arming `PUSH` was never consumed — the return that triggers each dispatch does not pop the stack (§10.1) — so the moment a handler jumps *out* of the loop instead of returning to it, that `$1FF` is still sitting on the hardware stack. A run-once VM that halts and parks never notices. A cog that finishes a job, waits, and arms again for the next one leaves another `$1FF` behind with every job. Chapter 15 builds exactly that shape and pops (§15.6):

```pasm2
h_halt          pop     tmp                 ' reclaim the arming $1FF
                jmp     #idle               ' back to the between-jobs wait
```

```{=latex}
\needspace{15\baselineskip}
```

::: caution
**A stale `$1FF` restarts the engine from code that never meant to.**

Nothing reports the leftover. Suppose the code that armed the engine was itself reached by a `CALL`. When it finishes and executes its `RET`, the top of the stack is not the caller's address but the old `$1FF`, and a return to `$1FF` fetches a bytecode. The engine starts again, on whatever the FIFO now holds. The bug surfaces far from the missing `POP`, in a `RET` that has nothing wrong with it.

A `CALL` and its own `RET` still pair up correctly above the leftovers, which is why the missing `POP` can go unnoticed for so long. The stack is eight levels deep, and when it is full, each new entry pushes the oldest one out.

(Appendix C's minimal community example, §C.9, is a reusable cog doing this correctly in the wild.)
:::

# Chapter 13: Debugging XBYTE {#ch-13}

When a handler or the stream goes wrong, you will want to look inside the engine, and XBYTE makes that awkward.

**The engine's loop is hardware. There is no loop body.** In a software interpreter you would drop a `debug()` into the dispatch loop and watch every instruction go by. XBYTE offers no such place in the dispatch itself: it goes from your handler's `_RET_` to the next handler's first instruction in six clocks, with nothing of yours in between. What you want to watch has to be placed inside the handlers, or the engine taken out of the way. (§7.4 weighed how far that reaches while you were still deciding; this chapter is about living with it.)

The silicon gives you a way to read the engine's state.

## 13.1 What the hardware will tell you {#sec-13-1}

**`GETBRK`** reads the engine's live state. It requires a flag effect, and the flag you choose selects *which* information you get.

**`GETBRK D WC`** — the engine's configuration:

| Field | Meaning |
|-------|---------|
| `C` | the LSB of the active skip pattern |
| `D[31:28]` | **`CALL` depth** since the pattern began — **skipping is *suspended* when this is not zero** |
| `D[27]` | 1 = plain `SKIP` · 0 = `SKIPF` / `EXECF` / XBYTE |
| `D[26]` | LUT sharing enabled |
| `D[25]` | XBYTE **pending** on the next `_RET_`/`RET` |
| `D[24:16]` | the **9-bit XBYTE mode operand** — the very value you armed with |
| `D[15:0]` | event-trap flags |

**`GETBRK D WZ`** — the pattern itself:

| Field | Meaning |
|-------|---------|
| `Z` | set when **no** skip pattern is queued (and `D` = 0) |
| `D` | the full **32-bit** `SKIP`/`SKIPF`/`EXECF`/XBYTE pattern, used LSB-first |

Between them, these answer *what the engine is doing right now*: whether it is armed, in which mode, and what pattern is currently queued. They do **not** tell you how many instructions remain in the current bytecode routine. The queued pattern bits are visible, but a routine ends at its `_RET_`, which is a property of your code, not a length the engine tracks.

::: hardware
Notice `D[31:28]` — the `CALL` depth — and the sentence attached to it: **skipping is suspended while it is non-zero.** This is the reason a handler can `CALL` a shared helper at all. The helper's instructions are **not** eaten by the caller's skip pattern, because the pattern is suspended for the duration of the call. Chapter 16's shared `set_nz` helper depends entirely on this. (What it does *not* license is folding the return into the call. `_RET_` returns only if the instruction did not branch, and `CALL` branches — so `_RET_ CALL` never returns, however much it looks like it should. §16.3 has the detail.)
:::

## 13.2 The debugger shows you the engine's state {#sec-13-2}

You rarely need to call `GETBRK` yourself, because the P2's single-step debugger does it for you. Its display carries **the live 32-bit skip pattern** and **the 9-bit XBYTE mode**, side by side with the registers and the program counter.

In the disassembly view, **an instruction that the current skip pattern will cancel is drawn struck through.** You can *see* the pattern working — which instructions of a shared body are live for this bytecode and which have been skipped away. For a SKIPF pattern that is off by one bit, this view is the quickest way to spot the error.

XBYTE survives being debugged because the debug interrupt enters and exits through its dedicated debug-interrupt vectors (`IJMP0`/`IRET0`, via `RETI0`) rather than the 8-level call stack. Because it never touches that stack, the `$1FF` the engine depends on (§10.1) is left undisturbed across every breakpoint. You can stop, look around, and let it run on. (A debugger that itself makes calls still has to budget the 8-level stack — the ROM does not manage it for you.)

## 13.3 Tracing bytecodes with the software loop {#sec-13-3}

The debugger steps **P2 instructions**. That is exactly right when your handler is misbehaving — and exactly wrong when your question is *"which bytecode ran, and where in the stream was it?"* No amount of stepping through hardware dispatch will show you a **guest-level** trace, because the dispatch is not made of instructions you can stop on.

For that, **take the engine out and put the loop back.**

Recall §6.4, where you dispatched by hand before meeting XBYTE. That loop is also the **debug mode**. It does what the engine does, with one difference: **it has a body you can write in.**

```{=latex}
\needspace{14\baselineskip}
```

Comment out the two arming instructions, and substitute this:

```pasm2
' Debug mode: the software equivalent of the engine, with a loop body.
' For a 256-entry table at LUT $000, with F = 0.
landing         long    0[21]               ' pad: 21 NOPs, to absorb a
                                            '   leftover skip pattern
                                            '   from the previous handler
dispatch        rfbyte  pa                  ' fetch the bytecode  (clock 1)
                getptr  pb                  ' stream position     (clock 5)
                debug(uhex_byte(pa), uhex_long(pb))
                rdlut   entry, pa           ' table entry    (clock 2-3)
                push    #landing            ' handlers _RET_ back to here
                execf   entry               ' jump + skip    (clock 4-5)
```

Each step of the hardware cycle (Chapter 9) now has a line you can see. `PA` and `PB` now pass through code you own, so a `debug()` can print **which bytecode** and **where in the stream** on every single dispatch. That is a guest-level trace, and the hardware cannot give it to you.

**The loop covers the simplest mode:** 256 entries at LUT `$000`, with the F bit clear. For a table at `$100`, add the base to the index before the `RDLUT`, in a register of its own so that `PA` keeps the bytecode. Compression, the smaller tables, the F bit and one-shot `SETQ2` each need code of their own here.

**It is a debugging tool, not a fast one.** The pad and the `debug()` cost far more than the 5 clocks per bytecode that separate a tight software loop from the engine (§9.2).

::: caution
**The landing pad absorbs leftover skip bits.**

A skip pattern is consumed as instructions execute. If a handler's pattern is *longer than the handler* — more bits than there are instructions to cancel — the leftover bits fall on **whatever executes next**.

Under XBYTE this is harmless: the engine issues a `SKIPF #0` at clock 1 of every dispatch (Appendix A), cancelling any leftover pattern before the next bytecode runs. **Your software loop does no such thing.** The leftovers land on the first instructions of *your loop*.

And you cannot simply cancel it at the top of the loop, because **a leftover pattern would cancel your cancel** — a skipped `SKIPF #0` never executes, and so never clears anything. Hence the pad, before the real loop begins. An `EXECF` pattern is 22 bits long and the handler's own return uses at least one of them, so **21 `NOP`s absorb any leftover there can be**. (`NOP` assembles to a long of zero, which is why one `LONG` line writes all 21.)

Fix the cause as well: **do not emit a pattern longer than the handler it belongs to.** Size each pattern to its body and the problem never arises. Keep the pad as well, in case one slips through.
:::

## 13.4 Keeping both loops in your program {#sec-13-4}

Both modes are short, so build your program to hold them both from the start:

```pasm2
' Arm the engine - the fast path.
                push    #$1FF               ' XBYTE fires on RET to $1FF
        _ret_   setq    #mode               ' ...the engine starts

' Debug path: comment out the two above; use the software loop.
```

Keeping the software loop costs about thirty longs of cog space, most of them the pad, and it is there when you need a trace.

::: tip
If a **handler** is wrong — the wrong variant ran, the flags came out strange — use the debugger and read the skip pattern; the strikethrough will usually show you the bug directly. If the **stream** is wrong — the wrong bytecode ran, or you branched somewhere unintended — take the engine out and trace the loop.
:::

# Part V: Building Interpreters and Emulators

Part IV specified the engine and Chapter 13 showed you how to see it running. This Part builds with it, one step at a time. Chapter 14 is a complete, working bytecode VM, the smallest thing that exercises the whole engine. Chapter 15 grows that same machine with a family of operations on one shared body, variables, and a branch. Chapter 16 then turns the machinery on a processor somebody else designed, with an illustrative slice of a 6502; Chapter 17 services that guest's interrupts, which is the problem the missing loop body makes hard; and Chapter 18 handles prefix bytes with alternate tables. Chapter 19 closes the Part by widening the frame off interpreters entirely: the same engine parsing protocols, decoding formats, and driving displays.

Everything in this Part is **tiny and illustrative** — sized to show a technique end to end, not to be a faithful or complete implementation. Three programs here are complete and compile: the Chapter 14 VM, the Chapter 15 machine it grows into, and the Chapter 19 display list. They can be complete because each is a machine of our own design. The 6502 of Chapter 16 is a partial implementation of a real processor, and its opener says so; the shorter handlers elsewhere are representative fragments.

# Chapter 14: A Minimal Custom VM {#ch-14}

The smallest useful XBYTE program is a stack machine with a handful of bytecodes. Building it touches every part of the engine once: load a dispatch table into LUT, point the FIFO at a bytecode program, arm the engine, and write a few handlers. This chapter is that build, complete.

## 14.1 The instruction set {#sec-14-1}

Four bytecodes are enough to be a real VM:

| Bytecode | Name | Action |
|----------|------|--------|
| `$00` | `PUSHC` | read a variable-length constant from the stream, push it |
| `$01` | `ADD` | pop two, push their sum |
| `$02` | `SUB` | pop two, push their difference |
| `$03` | `HALT` | leave the engine |

The VM stack is a few longs of cog memory with a pointer. `PUSHC` uses an inline operand (§5.3); `ADD` and `SUB` are a shared body candidate (§4.4), but are written separately here for clarity.

## 14.2 The complete program {#sec-14-2}

```{.spin2 caption="xbyte-minimal-vm.spin2"}
CON
  _clkfreq = 200_000_000

DAT
                org

' ---- start the VM -------------------------------------------------
start
                setq2   #4-1                ' load 4 longs into LUT $000..
                rdlong  $000, ##disp_table  ' the dispatch table
                rdfast  #0, ##program       ' FIFO -> bytecode stream
                push    #$1ff               ' return target per bytecode
        _ret_   setq    #0                  ' arm: 256-entry table @ LUT
                                            ' $000, F=0 - XBYTE starts now
' XBYTE now runs the stream; control reaches 'done' only via HALT.
done
                jmp     #done               ' park the cog

' ---- bytecode handlers (cog-resident) -----------------------------
h_pushc                                     ' $00: push inline constant
                rfvar   v
                wrlong  v, sp
        _ret_   add     sp, #4

h_add                                       ' $01: pop y, x; push x+y
                sub     sp, #4
                rdlong  y, sp
                sub     sp, #4
                rdlong  x, sp
                add     x, y
                wrlong  x, sp
        _ret_   add     sp, #4

h_sub                                       ' $02: pop y, x; push x-y
                sub     sp, #4
                rdlong  y, sp
                sub     sp, #4
                rdlong  x, sp
                sub     x, y
                wrlong  x, sp
        _ret_   add     sp, #4

h_halt          jmp     #done               ' $03: exit XBYTE

' ---- cog variables ------------------------------------------------
sp              long    stack               ' VM stack pointer (hub)
v               res     1
x               res     1
y               res     1

' ---- hub data: dispatch table, program, stack ---------------------
                orgh
disp_table      long    h_pushc             ' entry $00 -> PUSHC
                long    h_add               ' entry $01 -> ADD
                long    h_sub               ' entry $02 -> SUB
                long    h_halt              ' entry $03 -> HALT

program         byte    $00, 7              ' PUSHC 7
                byte    $00, 5              ' PUSHC 5
                byte    $01                 ' ADD      -> 12
                byte    $00, 3              ' PUSHC 3
                byte    $02                 ' SUB      -> 9
                byte    $03                 ' HALT

stack           long    0[16]               ' VM stack lives in hub
```

That is a working XBYTE VM. The dispatch table is four longs in hub, loaded into LUT `$000` with `setq2`+`rdlong`; each entry is a handler's cog address with a zero skip pattern, so no SKIPF is needed here. The program is a byte stream in hub; `rdfast` points the FIFO at it. The `_ret_ setq #0` arms the simplest mode — a 256-entry table at LUT base `$000`, flags off; only the first four entries are populated because the program uses only bytecodes `$00`–`$03`. The engine runs until `HALT`'s handler jumps to `done`.

::: hardware
**Why the table entries are just handler addresses.** With no skipping, an entry's SKIPF pattern (bits [31:10]) is zero, so the long is simply the handler's cog address in bits [9:0]. The moment you adopt the shared-handler idiom (§4.4), those high bits fill with per-bytecode skip patterns — see §14.3.
:::

```{=latex}
\needspace{20\baselineskip}
```

## 14.3 Folding ADD and SUB into a shared body {#sec-14-3}

`ADD` and `SUB` differ by one instruction. Per §4.4 they can share a body, with each bytecode's table entry carrying the skip pattern that selects its operation:

```pasm2
'   a: ADD   b: SUB        "|" = its pattern skips the line
alu                                 'a b   shared ADD/SUB body
                sub     sp, #4      'a b
                rdlong  y, sp       'a b
                sub     sp, #4      'a b
                rdlong  x, sp       'a b
                add     x, y        'a |
                sub     x, y        '| b
                wrlong  x, sp       'a b
        _ret_   add     sp, #4      'a b
```

`ADD`'s entry skips the `sub x,y` line; `SUB`'s entry skips the `add x,y` line. The table changes from two handler addresses to two `alu`-with-pattern entries; the body exists once. For two bytecodes the saving is small, but for a dozen ALU operations it is the difference between one routine and a dozen.

## 14.4 In practice: the engine usually runs in its own cog {#sec-14-4}

The VM above arms XBYTE in the same cog that set it up, then parks — ideal for seeing the whole thing at once. A real interpreter is almost always different in one structural way: **the engine gets a cog to itself.** The Spin2 interpreter does this, and so does the community XBYTE VM in §C.9.

The shape is always the same. A launching cog starts a second cog with **`COGINIT`**, on code that loads the dispatch table into its own LUT, and shares a small **mailbox** in hub — a few longs the two cogs use to say *"here is the program," "here is where to put the result,"* and *"go."* The interpreter cog's *first act* is the arming sequence of Chapter 10; from then on the exit rules of §12.4 — including the re-arm `POP` if it will serve more than one job — are what keep it re-usable.

This guide stops at the engine and leaves cog orchestration (`COGINIT`, mailbox protocols) to the general P2 references. The pattern is named here only because it is where most projects go the moment their first bytecodes run. Chapter 15 takes the first step in that direction: the same VM, grown, running two jobs from one cog and reclaiming its `$1FF` between them (§15.6). For a complete, minimal, community-written instance of the full shape — a dedicated XBYTE cog fed by a hub mailbox, popping its `$1FF` between jobs — see **Appendix C, §C.9**.

# Chapter 15: Growing the VM {#ch-15}

Chapter 14 used four bytecodes and a dispatch table small enough to read at a glance. A machine you would actually run also has variables, a branch so that it can loop, and families of similar operations, where the dispatch table's skip patterns do much of the work.

This chapter grows that same machine to eleven bytecodes. It is still small enough to read in one sitting, and it is still a machine of our own design rather than an emulation of a real one — so, unlike the 6502 in Chapter 16, it can be *complete*. Three of the techniques it uses have been recommended earlier and shown only in fragments: the shared body with skip patterns from §4.4, the branch-as-`RDFAST` from §12.3, and the exit-and-re-arm rule from §12.4. Here they are in one complete program.

## 15.1 The instruction set {#sec-15-1}

Eleven bytecodes, `$00` through `$0A`:

| Bytecode | Name | Operand | Action |
|----------|------|---------|--------|
| `$00` | `PUSHC` | constant, 1–4 bytes | push it |
| `$01` | `LOADV` | index, 1 byte | push variable *n* |
| `$02` | `STOREV` | index, 1 byte | pop into variable *n* |
| `$03` | `ADD` | — | pop two, push their sum |
| `$04` | `SUB` | — | pop two, push their difference |
| `$05` | `AND` | — | pop two, push their bitwise AND |
| `$06` | `OR` | — | pop two, push their bitwise OR |
| `$07` | `CMPLT` | — | pop two, push 1 if the first is less |
| `$08` | `JMP` | offset, signed | branch |
| `$09` | `JZ` | offset, signed | pop; branch if it was zero |
| `$0A` | `HALT` | — | leave the engine |

The four ALU codes `$03`–`$06` are a **family** — same operands in, same result out, one instruction different in the middle — and `JMP` and `JZ` are a smaller one. Families are what dispatch tables are for.

## 15.2 The ALU family: one body, four bytecodes {#sec-15-2}

Section 4.4 introduced the shared-handler idiom and left it as a sketch. This is the same body, running:

```pasm2
' One column per bytecode; read DOWN a column for that bytecode's path.
'   a: ADD   b: SUB   c: AND   d: OR    "|" = its pattern skips the line
alu             call    #\pop_two   'a b c d
                add     x, y        'a | | |
                sub     x, y        '| b | |
                and     x, y        '| | c |
                or      x, y        '| | | d
                call    #push_x     'a b c d
                ret                 'a b c d
```

Four bytecodes point at `alu`. Each carries a skip pattern that leaves its own operation and skips the other three, and the engine applies that pattern for you on every dispatch — you never write a `SKIPF` (§9.1). The entries are built the way §6.2 specifies, handler address in the low ten bits and pattern in the high twenty-two:

```pasm2
' A pattern's bit 0 is the body's FIRST line, bit 1 the second, and so on;
' a 1 skips that line. Read each pattern right-to-left against `alu`.
                long    alu + (%0011100 << 10)  ' $03 ADD - keeps `add`
                long    alu + (%0011010 << 10)  ' $04 SUB - keeps `sub`
                long    alu + (%0010110 << 10)  ' $05 AND - keeps `and`
                long    alu + (%0001110 << 10)  ' $06 OR  - keeps `or`
```

Write the patterns in binary rather than hex and each one becomes a picture of the body: one bit per line, a `1` where that line is skipped. `%0011100` is *keep line 0, keep line 1, skip lines 2, 3 and 4* — and lines 5 and 6, the trailing `call` and `ret`, are kept by the zeros above the pattern's used width.

Both `call`s inside the body are free of the pattern. Skipping is suspended for the duration of a call (§4.5), so `pop_two` and `push_x` can be any length and no pattern has to account for them. That is what keeps a shared body short enough for a 22-bit pattern to cover.

**Order the body so bit 0 is never the bit you need.** Bit 0 of the pattern would cancel the body's *first* instruction — the one you branched to in order to run (§4.5). Put an instruction every member of the family needs at the top and the question never arises. Here it is `call #\pop_two`; in the branch family below it is the operand read.

`CMPLT` is deliberately not in the family. It needs the same two operands but a different tail — a flag turned into a value — and forcing it into the body would cost more lines than the sharing saves. When a family stops being regular, split it rather than stretch it.

## 15.3 Variables: a second kind of inline operand {#sec-15-3}

`PUSHC` reads its constant with `RFVAR`, which consumes one to four bytes depending on what was assembled (§5.3). `LOADV` and `STOREV` want something different — a small index into a block of variables — and one plain byte says it:

```pasm2
var_addr        rfbyte  n                   ' the variable's index, inline
                shl     n, #2               ' longs
        _ret_   add     n, vbase
```

Use `RFVAR` when the value's range is open, a fixed-width read when it is bounded. Both advance the stream, so the next dispatch lands correctly either way.

## 15.4 Branching: the stream is the program counter {#sec-15-4}

A branch under XBYTE re-points the FIFO, because the FIFO's read position *is* where the next bytecode comes from (§12.3). `JMP` and `JZ` differ only in whether anything is tested first, so they share a body the same way the ALU codes do:

```pasm2
'   a: JMP   b: JZ        "|" = its pattern skips the line
br              rfvars  off         'a b   operand consumed either way
                call    #pop_x      '| b   the value to test
                cmp     x, #0   wz  '| b
        if_nz   ret                 '| b   not taken, carry on
                getptr  ptr         'a b   stream position after operand
                add     ptr, off    'a b
        _ret_   rdfast  #0, ptr     'a b   taken: re-point the stream
```

`JZ` keeps every line, so its table entry carries no pattern at all. `JMP` skips the three test lines with `%0001110`.

**The operand is read on both paths, taken and not taken.** A conditional branch that skipped its own offset when the condition failed would leave that byte sitting in the stream, and the engine would dispatch it as the next bytecode — a program that runs correctly until the first branch is not taken, then executes its own operand. Putting `rfvars` above the test prevents that mistake.

`GETPTR` is read *after* the operand, so it reports the position of the next bytecode, and the offset is relative to that. A not-taken `JZ` returns before `GETPTR` runs and the stream simply carries on from where the read left it.

```{=latex}
\needspace{14\baselineskip}
```

::: caution
**A one-byte signed offset reaches -64 to +63, not -128 to +127.**

`RFVARS` reads a variable-length value whose first byte is `%0SAAAAAA`: bit 7 says whether another byte follows, bit 6 is the sign, and only the low six bits are magnitude. So a single byte spans -64..+63, and a loop whose body exceeds 64 bytes needs a two-byte offset. **FVARS** emits one from a value the assembler already knows: `FVARS -200` assembles to `$B8 $7E`. It cannot use a label defined later in the file (the build stops with `Undefined symbol`), so an offset measured from the label after its own operand, as `(p1_loop-p1_b)` is in the program below, cannot be written with **FVARS**.

The program below stays inside one byte: its backward branch is -20, assembled as `$6C`, which sign-extends to -20 exactly because bit 6 is set.
:::

## 15.5 The complete program {#sec-15-5}

```{.spin2 caption="xbyte-growing-vm.spin2"}
CON
  _clkfreq = 200_000_000

DAT
                org

' ---- run one job, then arm again for the next ---------------------
start
                setq2   #11-1               ' load 11 longs into LUT $000..
                rdlong  $000, ##disp_table  ' the dispatch table
                mov     job, ##prog1        ' first job

run             rdfast  #0, job             ' FIFO -> this job's bytecodes
                push    #$1ff               ' return target per handler
        _ret_   setq    #0                  ' arm: 256-entry table @ LUT
                                            ' $000, F=0 - XBYTE starts now
' A HALT bytecode lands here, with the arming $1FF still on the stack.
halted          pop     tmp                 ' reclaim it before re-arming
                cmp     job, ##prog2   wz
        if_z    jmp     #done               ' second job done - stop
                mov     job, ##prog2
                jmp     #run                ' arm again for job two

done            jmp     #done               ' park the cog

' ---- $00 PUSHC: push an inline constant ---------------------------
h_pushc         rfvar   x                   ' 1..4 bytes, zero-extended
                call    #push_x
                ret

' ---- $01 LOADV / $02 STOREV: a variable, by inline index ----------
h_loadv         call    #var_addr
                rdlong  x, n
                call    #push_x
                ret

h_storev        call    #var_addr
                call    #pop_x
        _ret_   wrlong  x, n

' ---- $03..$06: ONE body, four skip patterns from the table --------
' One column per bytecode; read DOWN a column for that bytecode's path.
'   a: ADD   b: SUB   c: AND   d: OR    "|" = its pattern skips the line
alu             call    #\pop_two   'a b c d
                add     x, y        'a | | |
                sub     x, y        '| b | |
                and     x, y        '| | c |
                or      x, y        '| | | d
                call    #push_x     'a b c d
                ret                 'a b c d

' ---- $07 CMPLT: the family stops where the shape stops ------------
h_cmplt         call    #pop_two
                cmps    x, y        wc      ' C = x < y, signed
                mov     x, #0
        if_c    mov     x, #1
                call    #push_x
                ret

' ---- $08 JMP / $09 JZ: one body, two patterns ---------------------
'   a: JMP   b: JZ        "|" = its pattern skips the line
br              rfvars  off         'a b   operand consumed either way
                call    #pop_x      '| b   the value to test
                cmp     x, #0   wz  '| b
        if_nz   ret                 '| b   not taken, carry on
                getptr  ptr         'a b   stream position after operand
                add     ptr, off    'a b
        _ret_   rdfast  #0, ptr     'a b   taken: re-point the stream

' ---- $0A HALT -----------------------------------------------------
h_halt          jmp     #halted             ' leave the engine

' ---- helpers: skipping is suspended inside a CALL -----------------
var_addr        rfbyte  n                   ' the variable's index, inline
                shl     n, #2               ' longs
        _ret_   add     n, vbase

pop_two         sub     sp, #4
                rdlong  y, sp
                sub     sp, #4
        _ret_   rdlong  x, sp

pop_x           sub     sp, #4
        _ret_   rdlong  x, sp

push_x          wrlong  x, sp
        _ret_   add     sp, #4

' ---- cog variables ------------------------------------------------
sp              long    stack               ' VM stack pointer (hub)
vbase           long    vars                ' variable block base (hub)
job             res     1                   ' hub address of this job
tmp             res     1                   ' the reclaimed arming $1FF
x               res     1                   ' first operand / result
y               res     1                   ' second operand
n               res     1                   ' a variable's index, then its
                                            ' hub address
off             res     1                   ' signed branch offset
ptr             res     1                   ' stream position, for a branch

' ---- hub data: table, programs, variables, stack ------------------
                orgh
disp_table      long    h_pushc                 ' $00 PUSHC
                long    h_loadv                 ' $01 LOADV
                long    h_storev                ' $02 STOREV
' A pattern's bit 0 is the body's FIRST line, bit 1 the second, and so on;
' a 1 skips that line. Read each pattern right-to-left against `alu`.
                long    alu + (%0011100 << 10)  ' $03 ADD - keeps `add`
                long    alu + (%0011010 << 10)  ' $04 SUB - keeps `sub`
                long    alu + (%0010110 << 10)  ' $05 AND - keeps `and`
                long    alu + (%0001110 << 10)  ' $06 OR  - keeps `or`
                long    h_cmplt                 ' $07 CMPLT
                long    br  + (%0001110 << 10)  ' $08 JMP - skips the test
                long    br                      ' $09 JZ  - keeps it all
                long    h_halt                  ' $0A HALT

' job one: sum 1..5 with a counted loop -> vars[1] = 15
prog1           byte    $00, 5              ' PUSHC 5
                byte    $02, 0              ' STOREV 0   n := 5
                byte    $00, 0              ' PUSHC 0
                byte    $02, 1              ' STOREV 1   sum := 0
p1_loop         byte    $01, 1              ' LOADV 1
                byte    $01, 0              ' LOADV 0
                byte    $03                 ' ADD
                byte    $02, 1              ' STOREV 1   sum += n
                byte    $01, 0              ' LOADV 0
                byte    $00, 1              ' PUSHC 1
                byte    $04                 ' SUB
                byte    $02, 0              ' STOREV 0   n -= 1
                byte    $01, 0              ' LOADV 0
                byte    $09, (p1_done-p1_a) & $7f       ' JZ done
p1_a            byte    $08, (p1_loop-p1_b) & $7f       ' JMP loop
p1_b
p1_done         byte    $0a                 ' HALT

' job two: the rest of the family -> vars[2]=8, vars[3]=15, vars[4]=1
prog2           byte    $00, 12             ' PUSHC 12
                byte    $00, 10             ' PUSHC 10
                byte    $05                 ' AND        -> 8
                byte    $02, 2              ' STOREV 2
                byte    $00, 12             ' PUSHC 12
                byte    $00, 3              ' PUSHC 3
                byte    $06                 ' OR         -> 15
                byte    $02, 3              ' STOREV 3
                byte    $00, 3              ' PUSHC 3
                byte    $00, 9              ' PUSHC 9
                byte    $07                 ' CMPLT 3<9  -> 1
                byte    $02, 4              ' STOREV 4
                byte    $0a                 ' HALT

                alignl                      ' both blocks are read with
                                            ' RDLONG/WRLONG - keep them
                                            ' on long boundaries
vars            long    0[8]                ' the VM's variables
stack           long    0[16]               ' the VM stack lives in hub
```

## 15.6 Running twice: pop the $1FF first {#sec-15-6}

The program above runs two jobs, to show §12.4's rule at work.

The arming `$1FF` is pushed once and never popped — the return that triggers each dispatch does not pop the stack (§10.1). So when `HALT`'s handler jumps out of the loop instead of returning to it, that `$1FF` is still sitting there:

```pasm2
halted          pop     tmp                 ' reclaim it before re-arming
```

Delete that `pop` and the first job still runs perfectly. So does the second. This program never executes a `RET` outside the engine, so nothing ever meets the `$1FF` left behind. Turn the same code into a routine that something else `CALL`s, and its closing `RET` returns to the stale `$1FF` instead of to the caller: the engine starts again by itself (§12.4). A run-once VM like Chapter 14's never notices; the moment a cog arms twice, the rule applies.

Chapter 16 takes the same machinery to a processor somebody else designed, where the instruction set is already fixed.

# Chapter 16: A Tiny CPU Emulator (6502) {#ch-16}

This chapter builds an illustrative slice of a 6502 on XBYTE — enough opcodes to show how a real CPU's instructions become bytecode handlers, and how the engine's pieces (PA, the FIFO, the shared body, the skip pattern) carry the emulation. It is **not** a complete or cycle-accurate 6502; it shows the technique end to end on a representative handful of instructions.

## 16.1 The mapping {#sec-16-1}

In a 6502 emulator the correspondence is direct:

| 6502 concept | XBYTE realization |
|--------------|-------------------|
| the opcode byte | the **bytecode** — fetched by the engine, handed to the handler in `PA` |
| operand bytes (immediate, address) | **inline operands** — `RFBYTE`/`RFWORD` off the FIFO (fixed-width) |
| the opcode → microcode decode | the **dispatch table** — one entry per opcode |
| the program counter | the **FIFO read position** — advanced by reads, re-pointed by `RDFAST` on a branch |
| A, X, Y, S, P registers | cog registers |

The guest's program counter *is* the FIFO position: incrementing the PC is automatic (the FIFO advances as it reads), and a branch is a `RDFAST` to the new address.

## 16.2 Register file and dispatch {#sec-16-2}

The 6502 register set is a few cog longs, and arming is the same sequence as Chapter 14 — a 256-entry table for the full opcode space:

```pasm2
                setq2   ##256-1             ' load 256 longs into LUT
                rdlong  $100, ##op_table    ' the opcode dispatch table,
                                            ' LUT $100..$1FF
                rdfast  #0, ##guest_start   ' FIFO -> 6502 code in hub
                push    #$1ff
        _ret_   setq    #$100               ' 256-entry table @ LUT $100,
                                            ' F=0 (see 10.2)
```

Each opcode that the slice implements gets a table entry pointing at its handler; unimplemented opcodes point at a shared `op_undef` that flags the gap. (A real build fills all 256; this slice fills the few below and routes the rest to `op_undef`.)

## 16.3 Representative handlers {#sec-16-3}

**`LDA #imm` ($A9)** — load the accumulator with an immediate. The operand byte follows the opcode in the stream; N and Z flags are set from the result.

```pasm2
op_lda_imm                                  ' $A9: LDA #immediate
                rfbyte  val                 ' inline operand -> val
                mov     a, val              ' ...and into the accumulator
                call    #set_nz             ' flags from val
                ret                         ' back to XBYTE dispatch
```

**`INX` ($E8)** — increment X, a single-byte instruction with no operand, flags from the result. The mask keeps the guest register 8-bit.

```pasm2
op_inx                                      ' $E8: INX
                add     x, #1
                and     x, #$ff             ' 6502 X is 8-bit
                mov     val, x              ' hand the result to the helper
                call    #set_nz             ' flags from val
                ret                         ' back to XBYTE dispatch
```

**The shared flag helper.** Both handlers end the same way, so they share a helper. A shared routine needs a stated calling convention, because the two callers compute their results in *different* registers. The convention is one shared register: **the caller leaves the 8-bit result in `val` immediately before the call**, and `set_nz` reads only `val`.

```pasm2
' CONTRACT: caller leaves the 8-bit result in `val`. Nothing else is read.
set_nz          cmp     val, #0     wz      ' Z: result is zero
                test    val, #$80   wc      ' C: bit 7 -> the guest's N
                muxz    p, #%0000_0010      ' guest status register: Z
        _ret_   muxc    p, #%1000_0000      ' guest status register: N
```

`p` is the guest's status register; `muxz`/`muxc` write one flag bit each without disturbing the others. The helper is four instructions and is called by every load, ALU, and increment opcode in the guest — which is what makes defining it once worthwhile.

The helper's own instructions are safe from the caller's skip pattern, because the P2 suspends skipping for the duration of a `CALL` and resumes it on return (§13.1). That is what makes a shared helper possible at all inside a skip-built handler.

::: hardware
**Do not fold the return into the call.** The fold is everywhere in this chapter — `set_nz` above ends `_ret_ muxc`, the `JMP abs` handler below ends `_ret_ rdfast` — but it does not work with `CALL`. `_RET_ CALL #set_nz` **assembles without complaint**, and never returns.

Parallax's instruction table (*P2 Instructions v35 – Rev B/C Silicon*, row 410) defines `_RET_` as *"execute `<inst>` always and return **if no branch**."* `CALL` branches. The return is therefore suppressed, and the line is silently a plain `CALL`: the helper returns to the instruction *after* the call, and execution runs on out of the handler into whatever the assembler happened to place next.

Nothing faults and no flag is set. On P2 silicon this was measured running an **entire adjacent handler** — code whose bytecode was never in the stream — after which *that* handler's own `RET` returned to `$1FF` and dispatch carried on as if nothing had happened. Because what executes is simply whatever sits next in cog memory, the symptom turns up nowhere near the cause.

**End the handler with an explicit `RET` after the call.**
:::

**`JMP abs` ($4C)** — an absolute jump: read the 16-bit target from the stream, then re-point the FIFO at it. The re-point is the whole branch, because the PC is the FIFO position.

```pasm2
op_jmp_abs                                  ' $4C: JMP $hhll
                rfword  target              ' 16-bit absolute address
        _ret_   rdfast  #0, target          ' FIFO -> target = the branch
```

The three handlers above are written one-per-opcode to keep them readable. A real 6502 does not stop there: the shared-body idiom collapses its many load, ALU, and store opcodes the way §14.3 collapsed ADD/SUB. The immediate loads are the clearest case — `LDA`, `LDX` and `LDY` differ only in *which* guest register receives the byte:

```pasm2
'   a: LDA $A9   b: LDX $A2   c: LDY $A0   "|" = its pattern skips the line
ld_imm
                rfbyte  val         'a b c   inline operand -> val
                mov     a, val      'a | |
                mov     x, val      '| b |
                mov     y, val      '| | c
                call    #set_nz     'a b c   flags from val
                ret                 'a b c   back to XBYTE dispatch
```

One body, three opcodes. Each opcode's dispatch-table entry points at `ld_imm` and carries the SKIPF pattern that deletes the two moves it does not want — applied LSB-first from the entry point, a `1` bit meaning *skip*:

| Opcode | Skip pattern | Survives |
|--------|--------------|----------|
| `LDA #imm` ($A9) | `%0_1100` | `rfbyte` · `mov a` · call+ret |
| `LDX #imm` ($A2) | `%0_1010` | `rfbyte` · `mov x` · call+ret |
| `LDY #imm` ($A0) | `%0_0110` | `rfbyte` · `mov y` · call+ret |

The `rfbyte` and the closing call/return are never skipped, so every path reads its operand and sets its flags; only the destination changes. Extend the same body with the addressing-mode fetch and it absorbs the zero-page and absolute loads too. Where four-way behavior is needed, the F bit (§11.4) carries two opcode bits into the flags.

## 16.4 What this slice shows, and what it omits {#sec-16-4}

The slice demonstrates the full technique: opcode-as-bytecode, operands from the FIFO, PC-as-FIFO-position, branches as `RDFAST`, and shared bodies for regular families. A faithful 6502 adds the rest of the opcode table, the full addressing-mode matrix, decimal mode (§8.6), correct flag semantics on every operation (§8.5), and interrupt servicing (Chapter 17) — none of which change the XBYTE technique, all of which are deliberately out of scope here. Accurate timing (§8.8) is out of scope too, and it would move the design to rung 2. One more of those omissions would change the design of a real build:

::: tip
**The addressing-mode matrix wants a second dispatch, not a bigger table.**

The 6502 has 56 operations and 13 addressing modes. The brute-force route gives each combination its own table entry — hundreds of nearly identical handlers.

Working emulators, the 65816 core in Appendix C (§C.4) among them, **dispatch twice.** The opcode's table entry carries not only its handler but a small field naming its **addressing mode**. A first, shared block — indexed by that field — computes the effective address (read the operand, apply the index register, handle page wrap, add the cycle penalty). *Then* the opcode's own handler runs, and finds its operand already waiting.

Opcode → addressing mode → operation. One shared addressing block instead of a mode's worth of duplication in every handler.

It extends the shared-body idiom of §4.4, and it keeps a full instruction set manageable.
:::

# Chapter 17: Servicing Guest Interrupts {#ch-17}

Almost every guest has an interrupt line. Chapter 16's 6502 has two, `IRQ` and `NMI`, with their vectors at the top of memory.

In a software interpreter you check the interrupt line once per pass, at the top of the dispatch loop, and if one is pending you push the guest's program counter and vector to its handler.

**XBYTE has no dispatch loop.** The engine goes from `_RET_` to the next handler in hardware, so the check has no default home and you place it deliberately (§7.4). This chapter is where real emulators put it.

## 17.1 The guest's interrupt state is just cog registers {#sec-17-1}

Everything the guest knows about its own interrupts — the enable flag, the pending state, the mode — is **yours to keep in cog registers**. No P2 mechanism is involved.

The guest's interrupt-enable flag is one bit that you own, so the guest's `DI` and `EI` instructions become one instruction each:

```pasm2
op_di   _ret_   bitl    inte, #0            ' guest DI - disable interrupts
op_ei   _ret_   bith    inte, #0            ' guest EI - enable them
```

That is nearly the whole of it (`EI` gains one more job in §17.4). A guest instruction that manipulates the guest's interrupt state is just a handler that manipulates your register.

## 17.2 Signalling an interrupt from another cog {#sec-17-2}

The interrupt itself comes from *outside* your emulation cog — a timer cog, a video cog reaching a raster line, an I/O cog with a byte to deliver. So you need a way for another cog to say *"something happened"* that costs you nothing while nothing is happening.

The P2 provides that with its **attention** mechanism. Another cog raises it; your cog tests it with **`JATN`**, a jump-if-attention that costs two clocks when there is nothing waiting, and never blocks:

```pasm2
                jatn    #int_pending        ' anything waiting? (2 clocks)
```

**`JATN` also clears the attention flag, and so does `JNATN`, whether or not the jump is taken.** Each request can be seen only once. If the guest has its interrupts off at that moment, the request must be written down or it is lost, so keep a *pending* bit of your own in a cog register: set it when an attention arrives, and clear it when the guest takes the interrupt (§17.4).

## 17.3 Where to poll {#sec-17-3}

Under a software loop, you poll once, at the top, and every guest instruction is an interrupt boundary.

Under XBYTE there is no loop to put it in. The poll has to live **inside handlers** — and you must choose *which* handlers, because putting it in all of them costs two clocks on every guest instruction, out of the five the engine saves you (§9.2).

The choice sets how long a guest interrupt waits, and what the check costs:

| Poll in… | Interrupt latency | Cost |
|----------|-------------------|------|
| every handler | one guest instruction — ideal | 2 clocks × every instruction |
| a shared body that many opcodes route through | bounded by that body's reach | 2 clocks, paid once per family |
| only control-flow handlers (branches, calls, returns) | until the guest next branches | nearly free |

A shipped 8080 emulator takes the third choice: it polls in the shared body that ends its **control-flow** instructions, on the reasoning that a guest's program counter is unambiguous at a branch and that real 8080 code branches constantly. That suits 8080 code, but a guest running a long unrolled loop would see its interrupts arrive late.

::: caution
**Choose the safe points deliberately.** An interrupt must only be taken where the guest's state is *consistent* — the previous instruction fully retired, no half-computed address in a scratch register. Handlers that have already finished their work and are about to return are safe; the middle of a multi-step addressing-mode computation is not.

This follows from taking rung 3 (§7.4). The engine gave you hardware dispatch and left the check without a place of its own, so **you** now decide where interrupt boundaries live. Decide it once, write it down, and be consistent.
:::

**"Consistent state" is only half the rule — the guest's architecture fixes the other half.** *Where* you may safely inject is a property of *your* handlers; *when the guest will accept* an interrupt is a property of the *guest*, and the two are not the same. Real processors defer, block, or allow interrupts at points their own designers chose, and a faithful emulator honours those rules rather than taking an interrupt wherever a poll happens to fall:

- **Enable-delay.** On the Z80 and 8080, `EI` does not take effect until *after the next instruction* — so `EI` followed by `RET` cannot be interrupted between the two, and interrupt-return code depends on that to finish cleanly. (The 6502 has its own one-instruction quirk around `CLI`/`SEI`.) Model it by making the enable *pending*: a flag that the *following* instruction promotes to "enabled," not the `EI` handler itself. Poll where you like — but gate *acceptance* on the delayed flag.
- **Atomic sequences that block acceptance.** The Z80 holds interrupts off *across a prefix* — a `DD`/`FD`/`CB`/`ED` byte and the opcode it modifies are indivisible, and no interrupt may land between them. If your prefix handling spans two dispatches (Chapter 18), the poll must not fire on the first.
- **Interruptible-and-resumable instructions.** The opposite case: the Z80's block moves (`LDIR`) and the x86 string repeats (`REP MOVS`) can be interrupted *partway* and *resumed* — the guest keeps its progress in its own registers and re-enters where it left off. Implement such an instruction as a P2 loop and the interrupt boundary lives *inside* it, at each iteration, not only at its end.

None of this is mandatory. Most P2 emulators poll at convenient points and never reproduce the enable-delay, because the guest software they run does not lean on it. It matters only when the guest's own code does — an interrupt-return that assumes one more instruction runs, a driver that toggles the enable in a tight sequence. Decide by what your guest actually needs, as with decimal mode (§8.6) or cycle accuracy (§8.8). If your guest does need it, remember that the "consistent state" rule above, on its own, lets an interrupt through a full instruction too early.

## 17.4 Injecting the interrupt {#sec-17-4}

A dispatch-table entry is **just a long** — a handler address in the low ten bits, a skip pattern above (§6.1). The engine reads one from LUT and hands it to `EXECF`. An `EXECF` operand does not have to come from the table. **You can build one yourself and execute it.**

So servicing a guest interrupt is dispatching a **bytecode that never came from the stream**:

```pasm2
int_pending
                bith    pending, #0         ' JATN cleared it: write it down
                testb   inte, #0        wc  ' are guest interrupts enabled?
        if_nc   jmp     #int_ignore         ' no - resume the stream
                bitl    inte, #0            ' yes - guest clears IE
                bitl    pending, #0         ' ...and the request is taken
                getptr  guest_pc            ' where the guest resumes
                execf   int_vector_entry    ' ...and "dispatch" it
```

**`GETPTR`, not `PB`, is the guest's return address.** `PB` still points at the byte after the opcode, and a control-flow handler has read operands since then, and may have re-pointed the stream. Poll after that work is done, and `GETPTR` gives the address of the next guest instruction. The guest's `EI` handler then has one more job: after it sets the enable bit, it tests `pending` and comes here if a request is waiting. And put the poll after the last line a handler's skip pattern can skip: pattern bits still unused when `JATN` jumps would skip the first lines here.

`int_vector_entry` is a table entry you constructed — the address of your interrupt-sequence handler, OR'd with whatever skip pattern that handler needs:

```pasm2
int_vector_entry  long  int_go | (%0 << 10)  ' a hand-built dispatch entry
```

`EXECF` jumps and skips exactly as it would for a real one.

::: tip
**`EXECF` is the dispatch primitive; the table is the usual place to keep its operands.** The same method lets you synthesise a dispatch, chain one handler into another, or build an entry from parts at run time.
:::

## 17.5 Halt, and waiting for an interrupt {#sec-17-5}

Most guests have an instruction that stops the processor until an interrupt arrives — the 8080's `HLT`, the 6502's various idle idioms. The FIFO handles it without special support.

`JNATN` is the mirror of `JATN`: jump if there is **no** attention. So a halt handler spins on it. And when no interrupt has arrived, the handler must arrange for the guest to **execute the same instruction again** — which, because the guest's program counter *is* the FIFO position (§12.3), means backing the stream up by one byte:

```pasm2
op_halt         jnatn   #.still_halted      ' no interrupt yet?
                jmp     #int_pending        ' one arrived - go service it

.still_halted   sub     pb, #1              ' back the stream up one byte...
        _ret_   rdfast  #0, pb              ' ...and re-run this same HLT
```

Four instructions: the handler re-executes `HLT` until an attention arrives. Then `int_pending` services the interrupt if the guest has them enabled, or resumes the stream if it does not. (A guest that must halt *forever* with interrupts disabled — the true 8080 semantics — would gate that exit on the enable flag; this illustrative version wakes on any attention.)

## 17.6 What this costs you {#sec-17-6}

The clock cost is small. `JATN` is two, the injection is one `EXECF`, and the guest's interrupt-enable flag is a single bit you were keeping anyway.

What it does cost is **a decision you would not have had to make** on a software loop: *where are my interrupt boundaries?* A language interpreter has no interrupts to service, so for it the question does not arise. For a CPU emulator it is one more cost to weigh in Chapter 7's decisions.

# Chapter 18: Prefixes and Alternate Tables {#ch-18}

Almost every guest processor eventually runs out of opcodes and solves it with a **prefix byte** — a byte that changes the meaning of the byte after it. XBYTE's one-shot **SETQ2** (§10.3) borrows an alternate dispatch table for one bytecode and then reverts on its own. It is the answer for one of the two kinds of prefix, but not the other.

## 18.1 Prefixes are two different things {#sec-18-1}

Look at what a prefix actually *does* to the byte that follows it, and they fall into two groups that want opposite treatment:

| | **Map prefix** (escape) | **Modifier prefix** |
|---|---|---|
| Examples | 6809 `$10`/`$11` · Z80 `CB`/`ED` · x86 `$0F` (286+) | x86 segment override, `REP`, `LOCK` · Z80 `DD`/`FD` |
| What it changes | **which handler runs** — a *different opcode map* | **how the handler behaves** — same instruction, different memory or register |
| The tool | **one-shot `SETQ2`** — an alternate table | **a state register**, then re-fetch |

A **map** prefix genuinely redirects dispatch. After the 6809's `$10`, the byte `$83` names a different instruction than `$83` alone does. You want a different table, and one-shot `SETQ2` hands you one — and reverts on its own.

A **modifier** prefix does *not* want dispatch redirected. An x86 segment override does not change *which* instruction runs — it changes *which memory* that instruction touches. Pointing it at an alternate table would mean duplicating every handler once per segment register. Use a register instead (§18.3).

```{=latex}
\DiagPrefixKinds
```

::: caution
**The Z80 carries both kinds.** Its `CB` and `ED` prefixes are **map** prefixes — different opcode tables. Its `DD` and `FD` prefixes are **modifier** prefixes — they retarget `HL` to `IX` or `IY` and leave the opcode map alone.

Treat `DD` like `CB` and you will build a duplicate table you never needed. Treat `CB` like `DD` and you will decode the wrong instruction entirely.
:::

## 18.2 Map prefixes — the 6809's pages {#sec-18-2}

The Motorola 6809 is a clean small demonstration, so it carries the worked example.

It extends its opcode space with two **prefix bytes**, `$10` and `$11`. An opcode introduced by `$10` belongs to "page 2"; one introduced by `$11` belongs to "page 3". The same second byte means different things depending on which prefix — if any — preceded it. A flat 256-entry table cannot express that: byte `$83` is one instruction on page 1 and another on page 2.

```{=latex}
\needspace{14\baselineskip}
```

This is exactly what one-shot SETQ2 is for. Keep the page-1 table as the persistent mode (armed once with SETQ). Make `$10` and `$11` *prefix bytecodes* whose handlers do nothing but select the matching alternate table **for the next bytecode only**:

```pasm2
op_page2                                    ' $10: select page-2 table
        _ret_   setq2   #page2_mode         ' next bytecode dispatches
                                            ' through page 2, then reverts

op_page3                                    ' $11: select page-3 table
        _ret_   setq2   #page3_mode         ' next bytecode dispatches
                                            ' through page 3, then reverts
```

When the 6809 stream contains `$10 $83`, the `$10` handler arms the page-2 table one-shot; the `$83` that follows dispatches through page 2; and the engine then reverts to page 1 on its own — *"without having to restore the original XBYTE mode afterwards."* No flag to clear, no mode to put back. The prefix byte costs one dispatch, and the alternate page is in effect for exactly the one opcode that needs it.

Written by hand, a prefix means keeping an "am I in a prefix?" flag and testing it before every single opcode. Here there is no flag and no test: the prefix shifts the machine for exactly one dispatch, and normal decoding resumes with no code to put it back.

::: tip
This is the general pattern for **any map prefix** — the 6809's pages, the Z80's `CB`/`ED`, the x86 `$0F` escape. Each becomes a one-shot-`SETQ2` handler pointing at the alternate table for that page, and `SETQ2`'s automatic revert does the bookkeeping for you.
:::

## 18.3 Modifier prefixes — state, not dispatch {#sec-18-3}

An x86 segment-override prefix says *"the next instruction's memory access goes through this segment."* It does not change which handler runs. So its handler simply records the fact and goes back for the real opcode:

```pasm2
' A modifier prefix: remember it, then fetch the instruction it modifies.
op_seg_es       mov     override, seg_es    ' remember which segment...
                jmp     #next_op            ' ...and fetch the opcode
```

Every memory-touching handler then consults `override`, and clears it once the instruction retires. The Z80's `DD`/`FD` work the same way: they change which register `HL` means for one instruction, and do not select a table.

::: hardware
Under XBYTE, setting state and returning works well: the engine dispatches the next bytecode, and the modified handler consults the register.

The awkward case is a modifier that must **re-execute** the following instruction rather than change how it behaves. x86's `REP` is the best-known example: it runs the *next* instruction over and over until a counter expires. XBYTE fetches a **new** bytecode on every `_RET_`, so a `REP` handler cannot express *"run that one again"* as a plain return. It must fetch and dispatch the repeated instruction **itself**, in a loop — which is to say it hand-rolls exactly the loop the engine was supposed to save it (§6.4).

The engine still dispatches everything else.
:::

## 18.4 Other uses for `SETQ2` {#sec-18-4}

The P2's own Spin2 interpreter runs **two dispatch tables at once** — its main bytecode table, and a second table of *variable operators* at a different LUT base. Handlers that need the second one end like this:

```pasm2
        _ret_   setq2   #var_op_mode        ' the next bytecode is a
                                            ' variable operator
```

The second table does not hold an *extended page* of the same kind of thing — it holds a *different kind of thing*, a variable operator decoded through its own table. The bytecode stream has a small *grammar* — some bytecodes are operations, others are operands-with-behaviour that must be decoded through their own table — and one-shot `SETQ2` is what expresses it.

Prefixes are one instance of a more general idea:

> **The table *is* state.** Change the table and you change what the machine *is* — for one bytecode with `SETQ2`, or for good with `SETQ`.

That allows other designs: a two-stage bytecode grammar, a parser whose states *are* tables, a decoder that switches interpretation mid-stream. Chapter 19 takes that idea well outside emulation, into some of XBYTE's less obvious uses.

# Chapter 19: XBYTE Beyond Interpreters {#ch-19}

Everything so far has taught XBYTE as the engine under a language or a CPU, because that is what it was built for. The machine is more general: **XBYTE is hardware table-driven dispatch over a byte stream.** It reads the next byte, indexes a table, jumps to a handler, and loops — and nothing in that sentence requires the stream to be a *program*. Any problem shaped like *walk a stream of bytes, and for each one do one of a small set of things* can ride the same six-clock loop. The engine that runs a VM will also parse a protocol, decode a format, drive a display, or sequence a show.

## 19.1 Two assets, three widening features {#sec-19-1}

Chapter 7 named XBYTE's **two separable assets** for a CPU emulator; they are just as useful outside emulation:

- **Auto-fetch** — the FIFO pulls the next byte and dispatch happens with no software in the loop. Any *ordered byte stream* gets this.
- **Table/EXECF dispatch** — one indexed jump-plus-skip selects the handler. Any *first-byte selector* gets this.

An application draws on whatever mix of the two its data calls for. Three features you have already met turn that mix into a wide range of uses:

| Feature | Taught in | What it unlocks |
|---------|-----------|-----------------|
| **The byte *is* data** — it lands in `PA`, and compression lets a group share one handler | §6.3, §11.3, §12.2 | the symbol doubles as an operand or index: a channel number, a small constant, a packed length |
| **The table *is* state** — `SETQ2` borrows an alternate table for one byte; `SETQ` swaps it for good | §10.3 | escape and prefix bytes, mode shifts, whole state machines: change the table, change what the machine *is* |
| **The stream can *seek*** — `PB` gives the position, `RDFAST` re-points it | §5.4, §12.3 | loops, jumps, replays, back-references: the read cursor is a free, movable "program counter" |

The rest of the chapter applies these to problems that are not interpreters — and grades how well each one fits, because the engine helps some of them far more than others.

## 19.2 The application map {#sec-19-2}

This table surveys uses for XBYTE beyond languages and CPUs. Fit is graded **strong** (both assets plus a widening feature), **partial** (leans on one asset), or **marginal** (the dispatch is really just a lookup).

| Application | The stream is… | Main lever | Fit |
|-------------|----------------|------------|-----|
| **Terminal / ANSI (VT100) reader** | characters + escape sequences | table-as-state (`ESC` → one-shot table) | strong |
| **MIDI stream engine** | status + data bytes | byte-as-data (channel in `PA`) | strong |
| **Graphics display list** | draw commands + inline coordinates | seek + auto-fetch | strong |
| **Binary format / TLV decoder** (MessagePack, CBOR) | type-tagged records | byte-as-data (the type tag) | strong |
| **Event / timeline sequencer** (LED art, tracker, animatronics) | time-ordered events | seek (loop / branch) | strong |
| **Stream decompression** (multi-code RLE, packed sprites) | control tokens + payload | auto-fetch — dispatch pays only with *many* codes | partial |
| **Inter-cog command coprocessor** | a live command ring | dispatch — the stream is live, not stored | partial |
| **Lexer / protocol state machine** | input symbols | table-as-state, one table per DFA state (advanced) | partial |
| **Forth inner interpreter** | a byte-token-threaded stream | both — but interpreter-adjacent | partial |
| **Charset map / Morse / template expand** | symbols → output | dispatch only — a plain `RDLUT` wins unless there is real per-symbol work | marginal |

The three sketches that follow take one **strong** case for each widening feature. Each is **tiny and illustrative** — a handful of handlers to show the shape, not a finished driver.

## 19.3 A terminal reader — the table as state {#sec-19-3}

A serial terminal receives a stream of output bytes. Most are printable characters to place on screen; a few are controls, and one — `$1B`, `ESC` — announces that *the next byte begins an escape sequence* that must be read from a different set of rules. That is exactly one-shot `SETQ2` (§10.3): the `ESC` handler borrows an escape table for the single byte that follows, and the engine reverts to the text table on its own.

```{=latex}
\needspace{9\baselineskip}
```

```pasm2
h_print                                     ' most bytes: emit the char
                wrbyte  pa, scrnptr         ' PA holds the current byte
        _ret_   add     scrnptr, #1

h_esc                                       ' $1B: arm the escape table
        _ret_   setq2   #esc_mode           ' next byte only, then reverts
```

A hand-written terminal keeps an "am I in an escape?" flag and branches on it for every byte; here there is no flag and no branch. `ESC` shifts the machine for exactly one dispatch, and normal text resumes with no code to put the state back. A multi-byte sequence (`ESC [ 3 1 m`) chains the same trick — each state's handler arms the table for the next byte — so the parser *is* its table set.

::: tip
If a sequence needs to hold an alternate table across several bytes, arm it with persistent `SETQ` on the way in and re-arm the base table on the way out — `SETQ2` for a one-byte shift, `SETQ` for a mode you stay in.
:::

## 19.4 A MIDI dispatcher — the byte as data {#sec-19-4}

MIDI is a byte stream whose **status byte** packs two fields: the high nibble is the command (`$9`*n* = Note On, `$8`*n* = Note Off, `$B`*n* = Control Change, …) and the low nibble is the channel. XBYTE hands the whole status byte to the handler in `PA`, so the command *selects* the handler while the channel *rides along* as data in the same byte:

```pasm2
h_note_on                                   ' $9n: Note On, channel n
                mov     chan, pa
                and     chan, #$0f          ' channel is PA[3:0]
                rfbyte  note                ' data byte 1: note number
                rfbyte  vel                 ' data byte 2: velocity
                call    #voice_on           ' start the voice
                ret                         ' back to XBYTE dispatch
```

Here the byte is both the selector and an operand. Because the seven channel-voice commands live in the *high* nibble, the alternate high-bit index of a 16-entry table (§11.2) dispatches straight on the command with the channel falling out in `PA[3:0]` — sixteen entries cover every voice message, and the channel never costs a fetch. Running status (a data byte arriving with no fresh status byte, meaning "same command as last time") needs a little more: the handler remembers the current command and routes a data-valued byte back into it. That cost is small, and the FIFO's self-advancing read keeps the note/velocity pairs aligned.

## 19.5 A display list — the stream as a movable cursor {#sec-19-5}

A **display list** is a stream of drawing commands — set a color, move the pen, draw a run — that a renderer walks once per frame. Each command byte selects a primitive; its parameters follow inline in the stream, pulled with the FIFO reads of Chapter 5. And because the FIFO position *is* the list cursor (§12.3), a "repeat" or "jump" command is nothing but an `RDFAST` to a new address — the very mechanism a guest CPU's branch used in Chapter 16, here doing ordinary graphics:

Here is a complete **non-interpreter** build, the counterpart to the VM of Chapter 14. It compiles, and it uses both of the engine's assets:

```{.spin2 caption="xbyte-display-list.spin2"}
CON
  _clkfreq = 200_000_000

  FB_W    = 64                              ' framebuffer width, pixels
  FB_H    = 32                              ' framebuffer height, pixels

DAT
                org

' ---- start the display-list engine --------------------------------
start
                setq2   #5-1                ' load 5 longs into LUT $000..
                rdlong  $000, ##cmd_table   ' the command dispatch table
                rdfast  #0, ##displaylist   ' FIFO -> the display list
                push    #$1ff               ' return target per command
        _ret_   setq    #0                  ' arm: table @ LUT $000, F=0

' XBYTE now walks the list. Control reaches 'done' only via END.
done
                jmp     #done               ' park the cog

' ---- command handlers (cog-resident) ------------------------------
h_end           jmp     #done               ' $00: leave the engine

h_color _ret_   rfvar   pencol              ' $01: inline colour

h_moveto                                    ' $02: inline X, then Y
                rfword  penx
        _ret_   rfword  peny

h_hline                                     ' $03: paint a horizontal run
                rfvar   len                 ' inline run length
                mov     addr, peny          ' addr = fb + y*FB_W + x
                mul     addr, #FB_W
                add     addr, penx
                add     addr, fbase
                add     penx, len           ' pen ends past the run
                tjz     len, #.empty        ' zero-length run: nothing to do
.px             wrbyte  pencol, addr        ' paint one pixel
                add     addr, #1
                djnz    len, #.px
.empty          ret                         ' run complete

h_repeat                                    ' $04: walk the list again
                djnz    reps, #.rewind      ' any passes left?
                ret                         ' no - fall through to END
.rewind _ret_   rdfast  #0, ##displaylist   ' yes - rewind the cursor

' ---- cog variables ------------------------------------------------
fbase           long    fb                  ' framebuffer base (hub)
reps            long    3                   ' draw the whole list 3 times
pencol          res     1
penx            res     1
peny            res     1
len             res     1
addr            res     1

' ---- hub data: table, display list, framebuffer -------------------
                orgh
cmd_table       long    h_end               ' $00 -> END
                long    h_color             ' $01 -> COLOR
                long    h_moveto            ' $02 -> MOVETO
                long    h_hline             ' $03 -> HLINE
                long    h_repeat            ' $04 -> REPEAT

displaylist     byte    $01, $0F            ' COLOR 15
                byte    $02, 4,0, 2,0       ' MOVETO 4,2
                byte    $03, 20             ' HLINE 20
                byte    $02, 4,0, 3,0       ' MOVETO 4,3
                byte    $03, 20             ' HLINE 20
                byte    $04                 ' REPEAT (3 passes)
                byte    $00                 ' END

fb              byte    0[FB_W * FB_H]      ' the framebuffer
```

Five commands, five handlers, and the engine walks a stream of *drawing instructions* with exactly the machinery a language gets. What each handler uses:

- **`h_color`** and **`h_moveto`** pull their parameters straight out of the stream with the FIFO reads of Chapter 5 — `RFVAR` for a small value, `RFWORD` for a coordinate. The read cursor advances itself, so the next dispatch lands correctly with no bookkeeping.
- **`h_hline`** does real work, and shows that a handler is just PASM2 — nothing about it is XBYTE-specific.
- **`h_repeat`** re-points the FIFO at the top of the list, and that single `RDFAST` *is* the loop. The read cursor is a free, movable program counter (§12.3) — the very same mechanism a guest CPU's branch used in Chapter 16, here doing ordinary graphics.
- **`h_end`** leaves the engine by simply not returning to `$1FF` (§12.4).

The command stream is *data you emit*, not a program you compile — a scene, a sprite list, a UI layout — yet the engine walks it with the same auto-fetch and dispatch a language gets. A display list is bytecode whose "instructions" draw.

::: hardware
The FIFO reads (`RFWORD`, `RFVAR`) that pull a command's parameters advance the same read cursor the next dispatch fetches from, so operations and their operands interleave in one stream and the read position takes care of itself — exactly as it did for inline VM operands (§5.3) and guest-CPU operand bytes (§16.1).
:::

## 19.6 SETQ2 is a general mode switch {#sec-19-6}

Chapter 18 introduced one-shot `SETQ2` through the 6809's prefix pages, but it is not limited to CPUs. `SETQ2` is the general operation *"dispatch the next byte through a different table, then restore mine"* — and every escape or mode shift in a byte stream is an instance of it:

- the **6809** `$10` / `$11` prefix pages (Chapter 18),
- an **ANSI terminal**'s `ESC` (§19.3),
- **MIDI** System Exclusive, where `$F0` opens a manufacturer data block a different table consumes (a block is many bytes, so hold its table with persistent `SETQ`, §19.3),
- the **Z80** `CB` / `ED` and **x86** `$0F` (286+) escape prefixes (§18.1).

It is also how Parallax's own **Spin2 interpreter** works internally: the interpreter uses one-shot `SETQ2` to reach a whole family of *variable-operator* bytecodes through an alternate table, then reverts — the persistent table never has to hold room for them. When you meet a stream where "the next thing means something different," `SETQ2` is the answer, and its automatic revert (§10.3) is what makes the shift free.

```{=latex}
\needspace{16\baselineskip}
```

## 19.7 When XBYTE is the wrong tool {#sec-19-7}

Some problems are stream-shaped and still do not suit the engine.

**Two conditions are disqualifying.** If either holds, the engine is unavailable to you:

| The disqualifier | Why | What you do instead |
|------------------|-----|---------------------|
| **The stream is not in hub RAM** | The FIFO reads **hub, and only hub**. If your data lives in external PSRAM or HyperRAM, or arrives live from a pin, **auto-fetch cannot reach it** (§7.3) | write the fetch yourself, keep `EXECF` dispatch — rung 2 |
| **LUT is not free** | XBYTE reads its table from **LUT**. If a palette, a line buffer, or a prefetch queue has already claimed it, the table must live in hub — and the engine cannot read a table in hub | keep the table in hub, dispatch with `RDLONG` + `EXECF` |

**A third is a cost you can budget for:**

| The cost | Why | What it takes |
|----------|-----|---------------|
| **Cross-cutting work per symbol** | XBYTE's loop is **hardware**; there is no loop body (§7.4), so cycle pacing, progress counters, timeout checks and tracing have nowhere to live *by default* | put the work **inside handlers** and pay for it there — from ~2 clocks on every symbol, down to nearly free if it can be confined to the handlers that matter. **Chapter 17** works this out in full for guest interrupts. Work that is *periodic* rather than per-symbol — a timeout, a pacing tick — can go in a cog interrupt instead and cost the dispatch path nothing (§9.4). If the work is heavy or must run on *every* symbol, take the software loop (§6.4): at least five clocks more per symbol (§9.2), and you get a loop body to hold the work |

**The rest are matters of degree too** — the engine will work, but it will not be worth its cost:

| The situation | Why XBYTE does not pay | Use instead |
|---------------|------------------------|-------------|
| There is no ordered stream to walk | auto-fetch has nothing to fetch | a plain loop over the data |
| The stream has one fixed record format | the many-way table sits idle; you are using auto-fetch only | `RDFAST` + the `RF` reads directly, no engine |
| Each symbol maps straight to output, no logic | dispatch is just a lookup | one `RDLUT` per byte is cheaper than arming the engine |
| The state changes on nearly every symbol | constant re-arming outweighs the saved dispatch | a conventional `RDLUT`-plus-branch state loop |
| The unit is a fixed-width **word**, not a byte | byte auto-fetch does not apply — the RISC case (§8.2) | read the word, dispatch on an extracted **field** — or see below |

::: hardware
**One more option: do not interpret at all.**

For a fixed-width RISC guest — ARM, MIPS, RISC-V — there is a strategy that beats every rung of the ladder: **translate the guest's instructions into native PASM2 once, and then just run them.** A just-in-time translator does the decode a single time per instruction *ever*, instead of once per *execution*, and a hot loop then runs at native P2 speed with no dispatch at all.

The P2's RISC-V implementation does this. It is a substantially bigger undertaking than an interpreter, and it is the right answer when the guest's instructions are regular enough to translate and hot enough to be worth translating.
:::

Chapter 7's three decisions apply beyond CPUs: **XBYTE pays when your data is in hub, your LUT has room for the table, your per-symbol cross-cutting work is light enough to fold into the handlers, and the byte genuinely selects one of many behaviours.** Weaken any of those and a simpler loop will match it — without spending 256 longs of LUT on a table.

::: tip
A quick decision rule: if you can describe the job as *"read a byte from hub, pick one of many things to do, repeat"* — and the pick is not a trivial lookup, and whatever you need to do *between* the picks is light enough to fold into the handlers — XBYTE fits. The more the byte doubles as data, the table doubles as state, or the read cursor moves, the better it fits.
:::

# Part VI: Reference

This Part is for lookup. Chapter 20 is the per-instruction reference for the skip family, the arming instructions and the FIFO reads; Chapter 21 collects the configuration values — the mode-operand layout, the registers, and the memory ranges — in one place. The appendices that follow add quick-reference cards, the encoding summary, pointers to community implementations, and troubleshooting.

# Chapter 20: Instruction Reference {#ch-20}

The instructions XBYTE uses, grouped by role. Encodings are given in the P2's `EEEE` form (the leading `EEEE` is the condition field). All are 2-clock instructions except **EXECF** (4 clocks) and the waiting form of **RDFAST** (10 to 17 clocks, plus the time any earlier **WRFAST** needs to finish).

## 20.1 The skip family {#sec-20-1}

| Instruction | Encoding and effect |
|-------------|--------|
| `SKIP {#}D` | `EEEE 1101011 00L DDDDDDDDD 000110001`. Cancel each of the next up-to-32 instructions whose bit in D is set; each cancelled instruction costs 2 clocks, as a `NOP`. Works in cog, LUT, and hub. No flag effect. |
| `SKIPF {#}D` | `EEEE 1101011 00L DDDDDDDDD 000110010`. Fast skip: the PC leaps over each of the next up-to-32 instructions whose bit in D is set; skipped instructions cost nothing, except the first one after the SKIPF and every 8th in a row, which cost 2 clocks each. (Under XBYTE the pattern comes from EXECF and is 22 bits — §4.3.) Leaps in cog and LUT; in hub it behaves as SKIP. No flag effect. |
| `EXECF {#}D` | `EEEE 1101011 00L DDDDDDDDD 000110011`. Jump to D[9:0] in cog/LUT and, at the same time, apply D[31:10] as a SKIPF pattern. PC = {10'b0, D[9:0]}. The dispatch vehicle. No flag effect. 4 clocks. |

## 20.2 Arming {#sec-20-2}

| Instruction | Encoding and effect |
|-------------|--------|
| `SETQ {#}D` | `EEEE 1101011 00L DDDDDDDDD 000101000`. Load D as the **persistent** XBYTE mode operand (with `_RET_` and `$1FF` on the stack, starts/continues the engine). Outside XBYTE, sets Q for block transfers. |
| `SETQ2 {#}D` | `EEEE 1101011 00L DDDDDDDDD 000101001`. Load D as a **one-shot** XBYTE mode operand — applies to the next bytecode only, then reverts to the last SETQ mode. Outside XBYTE, sets Q for LUT block transfers. |

## 20.3 The FIFO bytecode stream {#sec-20-3}

| Instruction | Encoding and effect |
|-------------|--------|
| `RDFAST {#}D,{#}S` | `EEEE 1100011 1LI DDDDDDDDD SSSSSSSSS`. Begin a fast sequential hub FIFO read at S[19:0]; D[13:0] = block size in 64-byte units (0 = unlimited; any other count wraps to S, which must be long-aligned), D[31] = no-wait. Precedes all RFxxxx reads. |
| `RFBYTE D {WC/WZ/WCZ}` | `EEEE 1101011 CZ0 DDDDDDDDD 000010000`. Read a zero-extended byte from the FIFO into D. C = byte MSB, Z if zero. Fetches the bytecode. |
| `RFWORD D {WC/WZ/WCZ}` | `EEEE 1101011 CZ0 DDDDDDDDD 000010001`. Read a zero-extended word from the FIFO — a fixed 16-bit inline operand. |
| `RFLONG D {WC/WZ/WCZ}` | `EEEE 1101011 CZ0 DDDDDDDDD 000010010`. Read a long from the FIFO — a fixed 32-bit inline operand. |
| `RFVAR D {WC/WZ/WCZ}` | `EEEE 1101011 CZ0 DDDDDDDDD 000010011`. Read a **zero-extended** 1–4-byte variable-length value into D. C = 0. |
| `RFVARS D {WC/WZ/WCZ}` | `EEEE 1101011 CZ0 DDDDDDDDD 000010100`. Read a **sign-extended** 1–4-byte variable-length value into D. C = value MSB. |
| `GETPTR D` | `EEEE 1101011 000 DDDDDDDDD 000110100`. Get the current FIFO hub pointer into D. XBYTE writes this to `PB` each dispatch. |

# Chapter 21: Configuration Constants & Patterns {#ch-21}

## 21.1 The mode operand {#sec-21-1}

The value handed to SETQ/SETQ2, written `%A...F`:

- **A** (high bits) — the LUT base address of the dispatch table; the number of A bits grows as the table shrinks (§11.2).
- **middle pattern** — selects table size (256/128/64/32/16) and, in the 256 case, compression (§11.2–11.3).
- **F** (bit 0) — flag write: F=1 writes C ← index bit 1, Z ← index bit 0 each dispatch; F=0 leaves flags alone (§11.4).

| Goal | Operand |
|------|---------|
| 256-entry table at LUT `$100`, flags off | `$100` |
| 256-entry table at LUT `$000`, flags off | `$0` |
| 256-entry table, flags **on** | base, with bit 0 = 1 |
| 256 with compression: 16 × BBBB single entries, then one per group of 16 | `%ABBBB00xF` (§11.3) |
| smaller tables | per the §11.2 patterns |

## 21.2 Registers and ranges {#sec-21-2}

| Item | Value |
|------|-------|
| `PA` | `$1F6` — current bytecode (written clock 2); usable as a register operand in the handler |
| `PB` | `$1F7` — address of the byte after the bytecode (written clock 5; reading operands does not move it) |
| Return target on stack | `$1FF` — what each bytecode routine returns to, triggering the next dispatch |
| Handler address range | cog `$000`–`$1FF`, LUT `$200`–`$3FF` (EXECF jumps to a 10-bit cog/LUT address) |
| LUT entry format | [9:0] = handler address, [31:10] = 22-bit SKIPF pattern |
| Hardware stack depth | 8 levels |
| Dispatch overhead | 6 clocks/bytecode; minimum loop 8 clocks |

## 21.3 The arming pattern {#sec-21-3}

```pasm2
                setq2   #N-1                ' load N-long table into LUT
                rdlong  $000, ##table       '   (or the chosen LUT base)
                rdfast  #0, ##program       ' FIFO -> bytecode stream
                push    #$1ff               ' return target per bytecode
        _ret_   setq    #mode               ' arm persistent mode = start
```

# Part VII: Appendices

The appendices are lookup material and pointers: the quick-reference cards, the encoding summary, community implementations to study, and a troubleshooting guide.

# Appendix A: XBYTE Quick Reference {#app-a}

**The dispatch cycle (8 clocks, 6 overhead):**

| Clk | Activity |
|-----|----------|
| 1 | `RFBYTE` bytecode · `SKIPF #0` (overlaps prior `_RET_`) |
| 2 | `MOV PA,`bytecode · `RDLUT` |
| 3 | `RDLUT` → D |
| 4 | `EXECF D` begin |
| 5 | `MOV PB,`GETPTR · `MODCZ` (if F) · `EXECF` branch |
| 6–7 | pipeline flush + reload |
| 8 | first handler instruction; `_RET_` → loop to clock 1 |

**Table sizes (mode operand `%A...F`):**

| Size | Operand | Base | Index | Alt index |
|------|---------|------|-------|-----------|
| 256 | `%A000000xF` | `%A00000000` | b[7:0] | — |
| 256+compress | `%ABBBB00xF` | `%A00000000` | b[7:4]<BBBB → b[7:0]; else entry `%ABBBBIIII`, I = b[7:4]−BBBB | — |
| 128 | `%AAxx0010F` | `%AA0000000` | b[6:0] | `%AAxx0011F` → b[7:1] |
| 64 | `%AAAx1010F` | `%AAA000000` | b[5:0] | `%AAAx1011F` → b[7:2] |
| 32 | `%AAAAx100F` | `%AAAA00000` | b[4:0] | `%AAAAx101F` → b[7:3] |
| 16 | `%AAAAA110F` | `%AAAAA0000` | b[3:0] | `%AAAAA111F` → b[7:4] |

**F bit:** 0 = flags untouched; 1 = C ← index bit 1, Z ← index bit 0.

**Bit 1** selects the index form: `0` = low-bits index (primary), `1` = high-bits index (the *Alt index* column). The 256 mode has no such choice. Leave **0** unless you want the alternate form (§10.2).

**Arming checklist:** load table → LUT · `RDFAST` the stream · `PUSH #$1FF` · `_RET_ SETQ #mode`.
(A `CALL` will *not* substitute for the `PUSH` — it pushes its own return address, not `$1FF`.)

# Appendix B: Instruction Encoding Summary {#app-b}

| Instruction | Encoding | Clocks | Flags |
|-------------|----------|--------|-------|
| `SKIP {#}D` | `EEEE 1101011 00L DDDDDDDDD 000110001` | 2 | — |
| `SKIPF {#}D` | `EEEE 1101011 00L DDDDDDDDD 000110010` | 2 | — |
| `EXECF {#}D` | `EEEE 1101011 00L DDDDDDDDD 000110011` | 4 | — |
| `SETQ {#}D` | `EEEE 1101011 00L DDDDDDDDD 000101000` | 2 | — |
| `SETQ2 {#}D` | `EEEE 1101011 00L DDDDDDDDD 000101001` | 2 | — |
| `RDFAST {#}D,{#}S` | `EEEE 1100011 1LI DDDDDDDDD SSSSSSSSS` | 2 no-wait; 10–17 waiting, plus any **WRFAST** finish | — |
| `RFBYTE D {WC/WZ/WCZ}` | `EEEE 1101011 CZ0 DDDDDDDDD 000010000` | 2 | C=MSB, Z |
| `RFWORD D {WC/WZ/WCZ}` | `EEEE 1101011 CZ0 DDDDDDDDD 000010001` | 2 | C=MSB, Z |
| `RFLONG D {WC/WZ/WCZ}` | `EEEE 1101011 CZ0 DDDDDDDDD 000010010` | 2 | C=MSB, Z |
| `RFVAR D {WC/WZ/WCZ}` | `EEEE 1101011 CZ0 DDDDDDDDD 000010011` | 2 | C=0, Z |
| `RFVARS D {WC/WZ/WCZ}` | `EEEE 1101011 CZ0 DDDDDDDDD 000010100` | 2 | C=MSB, Z |
| `GETPTR D` | `EEEE 1101011 000 DDDDDDDDD 000110100` | 2 | — |

# Appendix C: Further Implementations {#app-c}

The P2 community has built real interpreters and CPU emulators that run on physical silicon. These are pointers for further study, and the implementations the rung assignments in Chapters 7 and 8 are drawn from. (Where those chapters cite a specific behaviour, it comes from one of these; where a project's dispatch is not publicly documented, the entry says so.) This is the set we located and read, not a census — the P2 community builds faster than any appendix tracks, and a guest listed at one rung here may well have an implementation at another that we have not seen. Corrections and additions are welcome.

The table shows **which rung of the dispatch ladder (§7.2) each one stands on**:

| Guest | Rung | Fetch | Dispatch |
|-------|------|-------|----------|
| Spin2 bytecode *(the reference)* | **3 — XBYTE** | auto-fetch | XBYTE |
| ZPU | **3 — XBYTE** | auto-fetch | XBYTE |
| Intel 8080 | **3 — XBYTE** | auto-fetch | XBYTE |
| MOS 6502 | 2 | hand-rolled | LUT + `EXECF` |
| Zilog Z80 | 2 | hand-rolled | LUT + `EXECF` |
| 65816 | 2 | hand-rolled (PSRAM queue) | hub table + `EXECF` |
| Motorola 68000 | 1 | hand-rolled | nibble table + patched `JMP` |
| Intel 8086 | 2 and 1 | hand-rolled | `EXECF` — *and*, in a second implementation, a plain `JMP` |
| RISC-V | — | — | **JIT to native PASM2** |

The pattern in that table: most of these emulators keep the dispatch asset (`EXECF` plus a table), while only the small, hub-resident guests also keep auto-fetch — and a fixed-width RISC guest skips interpretation altogether (§C.8).

## C.1 The reference: Parallax's own XBYTE {#sec-c-1}

Two pieces of first-party code are the best primary sources here.

- **The XBYTE demo** — in Parallax's `propeller` repository on GitHub (<https://github.com/parallaxinc/propeller>), at `resources/FPGA Examples/xbyte.spin2`. About sixty lines: it loads a table, primes the FIFO, arms the engine, and runs five bytecodes. It also carries Parallax's own clock-by-clock account of the dispatch cycle, which is the source for Chapter 9.
- **The Spin2 interpreter** — the language's own bytecode engine, and the most complete XBYTE program available to study. It is where the compression mode, the F bit, and one-shot `SETQ2`-as-grammar (§18.4) are all put to full use.

## C.2 P2 Arc8de — eight 8080 arcade machines on one P2 {#sec-c-2}

A single P2-EC module emulating the **Intel 8080** on **all eight cogs at once** — one cog per cabinet, each running an 8080 emulator that executes original arcade ROM code while also generating video (one pin), audio (one pin), and reading five buttons (one pin). Eight independent mini arcade cabinets driven in parallel from one chip — "eight instances of Space Invaders, at once."

A P2 Forum community project (begun 2020), built by **Coley, Baggers, Chip, and VonSzarvas** with support from Parallax; write-up by **Ken Gracey**. Its dispatch mechanism is not documented in the public materials, so it appears here only to show that it has been done.

- **Link:** Parallax project page — `https://www.parallax.com/p2arc8de-one-p2-ec-module-provides-audio-video-and-buttons-for-eight-8-concurrent-games/`

## C.3 8080 games emulators — XBYTE in production {#sec-c-3}

The P2 Space Invaders / "Spacies" emulators run 8080 arcade ROMs, and they are the clearest example of **rung 3** outside the Spin2 interpreter. The 8080's 64 KB address space fits in hub, so the guest's code can be streamed — and it is.

Three techniques in this book come from them: the **guest-interrupt injection** of §17.4, the **halt-and-back-the-stream-up** idiom of §17.5, and the **de-arm-and-substitute** debug technique of §13.3, which appears in the source as a commented-out arming pair beside a hand-rolled loop carrying a `debug()`.

## C.4 The "Yume" emulator suite — console emulators on P2 + PSRAM {#sec-c-4}

A family of console emulators by **wuerfel_21** (GitHub organization **IRQsome**; also mirrored on SourceHut as `~wuerfel_21`). Each runs console ROM images on a P2 with an external memory subsystem, and each ships that configuration as a documented set of known-good setups rather than assuming one board — bus width and bank count are settings, and the Edge module is one entry among several. The PSRAM driver they use is not their own: it is **Roger Loh's** shared P2 PSRAM driver, carried unmodified, which serves several cogs from one bus through a per-cog mailbox with selectable strict-priority or round-robin polling.

| Project | Console | Guest CPU(s) | Repository | Status |
|---------|---------|--------------|------------|--------|
| **MegaYume** | Sega Mega Drive / Genesis | Motorola 68000 + Z80 | `https://github.com/IRQsome/MegaYume` | released |
| **NeoYume** | SNK Neo Geo AES | Motorola 68000 + Z80 | `https://github.com/IRQsome/NeoYume` | released |
| **MisoYume** | Super Nintendo (SNES) | 65(C)816 | `https://github.com/IRQsome/MisoYume` | beta |

**These use no XBYTE at all**. The Z80 and 65816 cores keep `EXECF` dispatch, the 68000 cores jump through a table, and all of them write their own fetch, for the reasons Chapter 7 sets out: a console ROM is megabytes and lives in PSRAM, which the FIFO cannot reach; LUT is wanted for other things; and cycle-accurate emulation needs a loop body to pace in.

MisoYume shows that instruction shape does not decide the rung: the 65816 is byte-stream and opcode-first — by instruction shape the *ideal* XBYTE guest — and it takes rung 2 anyway. Read **MegaYume's Z80 core** for the dispatch loop that does bus arbitration, cycle pacing, and a refresh register between every guest instruction (§7.4), and for the two-level nibble dispatch its 68000 uses. MisoYume's 65816 core is the one that dispatches twice, first on the addressing mode and then on the operation (§16.4).

## C.5 MOS 6502 — the complete emulator behind Chapter 16's slice {#sec-c-5}

Chapter 16 builds an illustrative 6502 slice at rung 3. **Marco Maccaferri's `M6502`** is the
complete one — the whole instruction set in a single file, and the natural next thing to read after
Chapter 16: `https://github.com/maccasoft/P2/blob/master/M6502/m6502.spin2`.

It carries everything Chapter 16 leaves out: all 256 opcodes including the
undocumented ones, decimal mode on `ADC`/`SBC` (§8.6), per-instruction cycle counting, and a
single-step mode driven through a hub mailbox.

```{=latex}
\needspace{11\baselineskip}
```

**And it stands on rung 2, for the reason Chapter 7 gives.** Its dispatch loop is five
instructions:

```pasm2
.loop           rdbyte  t1, ptrb++          ' fetch: hand-rolled
                rdlut   t1, t1              ' decode: 256-entry LUT
                getnib  _I, t1, #7          ' this opcode's cycle count
                setnib  t1, #0, #7          '   ...cleared before dispatch
                execf   t1                  ' jump + skip
```

The table is a LUT table of `EXECF` operands loaded with the `SETQ2`+`RDLONG` idiom of §14.2, and
the fetch is a plain `RDBYTE`. Why not rung 3? Look at what surrounds the `EXECF`: the loop
accumulates elapsed guest cycles, waits on a clock-enable from the host, and checks a single-step
flag. **It needs a loop body** — §7.4 seen from the other side, on the very guest §7.6 picks as
the one that *could* take rung 3. §7.6's caution said exactly this would happen: a 6502 that has
to be cycle-accurate lands on rung 2 like most of the emulators here.

Two of its details are techniques this book also teaches:

- **It carries four spare bits in each table entry, not one.** §4.5 shows that bit 10 of a
  dispatch entry is normally free. `M6502` goes further — its skip patterns never need all 22
  bits, so it packs each opcode's **cycle count** into bits [31:28] and strips it with
  `GETNIB`/`SETNIB` before the `EXECF` sees the operand. A table entry can carry per-opcode
  *metadata*, not just an address and a pattern.
- **It keeps a landing pad.** Two `NOP`s sit immediately after the `EXECF`, absorbing the first
  leftover bits of a skip pattern that outran its handler. §13.3's 21 absorb any leftover there can be.

## C.6 Intel 8086 — the same guest, more than one way {#sec-c-6}

The P2 has more than one 8086 emulator, and together they are the clearest demonstration that **dispatch is a ladder, not a switch** (§7.2). **Marco Maccaferri** wrote two. His **`simple_i8086`** reads each opcode and `EXECF`s through a table with skip patterns — rung 2 with the dispatch asset. His **`i8086_xt`** — a complete IBM PC XT with BIOS, CGA, and BASIC — instead reads the opcode and takes a plain `JMP` through a table of bare addresses. Same guest processor, two rungs, one author.

`i8086_xt` also ships in **two variants — guest memory in hub, and guest memory in PSRAM** — and diffing that pair is the demonstration behind §7.1: the memory backend changes completely (about a hundred lines out of more than eight thousand) and **the dispatch does not move at all.**

Both are presented in the *Intel 8086 CPU Emulator* thread on the Parallax forums (`https://forums.parallax.com/discussion/174634/intel-8086-cpu-emulator`).

## C.7 Zog — the ZPU {#sec-c-7}

A **ZPU** (zero-operand stack machine) interpreter — originally by *heater*, with a P2 port maintained by **totalspectrum** (Eric Smith): `https://github.com/totalspectrum/zog`. The ZPU is a byte-opcode stack machine whose memory image fits comfortably in hub, which puts it squarely at **rung 3** — and it arms XBYTE exactly as Chapter 10 describes. It also runs a second dispatch table at a different LUT base, reached by one-shot `SETQ2` through a pair of named macros, which is the two-table idiom of §18.4 in a community interpreter rather than in Parallax's own.

## C.8 riscvemu — translating instead of interpreting {#sec-c-8}

A **RISC-V** emulator for the Propeller by **totalspectrum**: `https://github.com/totalspectrum/riscvemu`. Rather than interpret 32-bit fixed-width instructions, it **translates them to native PASM2** and runs the translation (§19.7). For a regular, fixed-width guest, a JIT beats every rung of the ladder, and riscvemu is the P2 example.

## C.9 A minimal community example — the "essential XBYTE" VM {#sec-c-9}

Most of the above are production interpreters or emulators. This last pointer is the **smallest complete XBYTE VM** a community member could reduce it to — four bytecodes (`PUSH`, `ADD`, `SUB`, `HALT`) that compute a value and blink it on an LED. It is worth reading for two things this book otherwise only describes:

- it runs the engine in a **dedicated cog**, launched with `COGINIT` and driven by a three-long hub **mailbox** (the §14.4 pattern), and
- its halt handler **pops the arming `$1FF`** before returning the cog to idle, so the cog can be armed again for the next job (the §12.4 re-arm rule, made concrete).

It appears in the Parallax forum thread **"basic XBYTE questions"** — `https://forums.parallax.com/discussion/176253/basic-xbyte-questions` — posted by **refaQtor**, where **Eric Smith (ersmith)** and **Christof Eb.** work through the same table-in-LUT, arming, and hub-versus-LUT points this book makes. Read it as a compact worked example, not a specification: it is community code, and the authority for everything it does is the *Parallax Propeller 2 Documentation v35* and the chapters here.

# Appendix D: Troubleshooting {#app-d}

When the engine misbehaves, the cause is almost always one of a handful of arming, table, or timing mistakes. Match the symptom below to its likely cause, the fix, and the section that explains it.

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| Engine never dispatches | no `$1FF` on the stack before the arming `_RET_` | `PUSH #$1FF` immediately before `_RET_ SETQ` (§10.1) |
| First bytecode is garbage | FIFO not primed | run `RDFAST` on the bytecode stream before arming (§5.1) |
| Wrong handler runs | address/skip fields transposed in a table entry | address in [9:0], SKIPF pattern in [31:10] (§6.1) |
| Handler runs the wrong variant | wrong SKIPF pattern in the table entry | recompute the pattern; remember every set bit *skips* (§4.4) |
| Dispatch corrupts after a few bytecodes | hardware stack overflow | shorten handler call chains; the stack is 8 levels (§12.1) |
| The engine **starts again by itself** after a job, at a `RET` in ordinary code | the arming `$1FF` was still on top of the stack — the exit never popped it | `POP` the `$1FF` as the halt handler exits, before re-arming (§10.1, §12.4) |
| Flags behave unexpectedly across bytecodes | F bit set when not intended (or vice-versa) | set/clear bit 0 of the mode operand deliberately (§11.4) |
| A prefixed/extended opcode decodes as the base opcode | no alternate-table handling | make the prefix a one-shot `SETQ2` handler (§10.3, §18.2) |
| A prefix corrupts the *next* instruction rather than redirecting it | it is a **modifier** prefix, not a map prefix — `SETQ2` is the wrong tool | set a state register and re-fetch (§18.3) |
| Branch goes nowhere | guest PC changed without re-pointing the FIFO | a branch is a `RDFAST` to the new address (§12.3) |
| Stream resumes at the wrong place after a hub call | the called code left the FIFO elsewhere | step `PB` past any operand bytes the handler read, then `RDFAST #0, PB` on the way out (§12.3) |
| **A handler is corrupted intermittently, under load** | an **interrupt split an atomic sequence** — CORDIC work the interrupt routine also does, or a read-modify-write of a variable it shares | fence it with a one-iteration `REP` (§9.4). *This one is hard to find, because it depends on timing and may not reproduce* |
| Instructions **after** a handler get skipped | the handler's SKIPF pattern was **longer than the handler** and ran on past it | size each pattern to its body; in a hand-rolled loop, add a `NOP` landing pad (§4.5, §13.3) |
| `SETQ2` did something you did not intend | it does **two** jobs — block-move count, or, with a `_RET_` prefix, one-shot mode | look for the `_RET_`, then at the instruction after it (§10.3) |
| Engine works, but you cannot see what it is doing | the dispatch itself has no body to instrument | read the state with `GETBRK`, or de-arm and substitute the software loop (Chapter 13) |

# Index {#index}

- **6502 emulator** — Ch. 16; the complete community one (rung 2) — §C.5
- **6809 / prefix pages** — §18.2
- **8086 / x86** — §8.2, §18.1, §18.3
- **65816** (byte-stream, but off-chip → rung 2) — §8.2
- **68000** — §8.2, §C.4
- **Addressing-mode matrix** (two-stage dispatch) — §16.4, §C.4
- **Application map** (other uses) — Ch. 19, §19.2
- **Arming** — Ch. 10; quick card, App. A
- **Auto-fetch** (the asset, and its cost) — §7.1, §7.3
- **Beyond interpreters** (applications) — Ch. 19
- **Bit 1** (index-form select; no choice in 256 mode) — §10.2, §11.2, App. A
- **Bit 10** (spare flag in a table entry) — §4.5; wider metadata fields — §4.5, §C.5
- **Branch (guest)** — the FIFO position *is* the program counter — §12.3, §15.4, §16.1
- **Budget** (what XBYTE costs you) — §3.6
- **Bytecode** (definition) — Ch. 3; in `PA` — Ch. 6, §12.2
- **CALL depth** (skipping suspended) — §4.5, §13.1
- **Complete emulators** (community implementations to study) — App. C
- **Compression mode** (`%ABBBB`) — §11.3; decoded — §11.5
- **Cycle accuracy** (guest) — §8.8, §7.4
- **Debugging XBYTE** — Ch. 13; `GETBRK` — §13.1; de-arm and substitute — §13.3
- **Decimal mode** (guest BCD) — §8.6
- **Dispatch by hand** (the software loop) — §6.4, §13.3
- **Dispatch cycle** (8 clocks) — Ch. 9; App. A
- **Dispatch ladder** (jump table · `EXECF` · XBYTE) — §7.2
- **Dispatch table** (LUT) — Ch. 6; building entries — §6.2; patterns in binary — §15.2
- **Display list** (application) — §19.5
- **EXECF** — §4.3; synthesised operand — §17.4; Ch. 20
- **F bit** (flags from bytecode) — §11.4, §11.5, §21.1
- **FIFO** — Ch. 5; `RDFAST` — §5.1; resuming after a hub call — §12.3
- **Flags** (guest) — §8.5
- **`GETBRK`** — §13.1
- **GETPTR / PB** — §5.4, §12.3, §21.2
- **Guest CPU survey** — Ch. 8
- **Hardware stack / `$1FF`** — §10.1, §12.1; reclaiming it to re-arm — §12.4, §15.6
- **Hub RAM** (auto-fetch reads hub and nothing else) — §3.5, §5.1, §7.3
- **Inline operands** — §5.3, §12.3; two widths in one machine — §15.3
- **Intent Index** (find the chapter for the thing you are building) — front matter
- **Interrupts (guest)** — Ch. 17; injecting one — §17.4; halt — §17.5
- **Interrupts (P2)** — §9.4; the `REP` fence — §9.4
- **JIT** (translate, don't interpret) — §19.7
- **Landing pad** (trailing skip pattern) — §4.5, §13.3; in shipped code — §C.5
- **Loop body** (there isn't one — what it costs, and where the work goes instead) — §7.4, §3.5, §3.6, §17.3, §19.7
- **LUT entry format** — §6.1, §21.2
- **LUT RAM** (home of the dispatch table) — Ch. 6, §6.1, §21.2
- **Memory model** (where the guest's code lives) — §7.1, §7.3, §8.2
- **MIDI dispatcher** (application) — §19.4
- **Mode operand** — §10.2, Ch. 11; a real one, decoded — §11.5; App. A
- **Overhead** (6 clocks) — §3.2, §9.2
- **PA** (current bytecode) — §6.3, §21.2
- **Placing cross-cutting work** (a family's shared tail · an optional prologue · the cog's own interrupts) — §7.4, §17.3, §9.4
- **Prefixes** — the two kinds — §18.1; map — §18.2; modifier — §18.3
- **PSRAM** (guests too large for hub; the shared bus) — §7.3, §C.4
- **Re-arming a cog** (pop the `$1FF` first) — §12.4, §15.6
- **`REP`** (as an interrupt fence) — §9.4
- **RFBYTE / RFWORD / RFLONG** — §5.2, Ch. 20
- **RFVAR / RFVARS** — §5.3, Ch. 20; **one signed byte reaches only -64..+63** — §15.4
- **Rung 2** (`EXECF` dispatch, fetch by hand) — §7.2, §7.5; who lands there — Ch. 8, App. C
- **Rung 3** (the full engine) — §7.2, §7.5; the price — §7.4
- **SETQ / SETQ2** — §10.3, §19.6, Ch. 20; its **two jobs** — §10.3; as grammar — §18.4
- **Shared-handler idiom** — §4.4, §14.3; a family running — §15.2; industrial form — §16.4
- **SKIP** — §4.1, Ch. 20
- **Skip pattern as a table entry** — §4.4, §6.2; four of them, working — §15.2
- **SKIPF** — §4.2, Ch. 20; suspended in a `CALL` — §4.5
- **State machine** (table-as-state) — §19.3, §19.6, §18.4
- **Table sizes** — §11.2; App. A
- **Terminal / ANSI reader** (application) — §19.3
- **Three decisions** (fetch · dispatch · memory) — §7.1
- **Variables** (a VM's, addressed by an inline byte) — §15.3
- **When to reach for XBYTE** — §3.5, §3.7, Intent Index; **the decision framework** — Ch. 7, Ch. 8; the full list — §19.7
- **Where to poll** (interrupt checks with no loop body) — §8.7, §17.3
- **Z80** (both kinds of prefix) — §18.1, §8.3


