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
\textbf{High-Speed I/O, Video, and Signal Processing with the P2 Streamer}

\vspace{0.08cm}
{\footnotesize
\begin{minipage}[t]{0.45\textwidth}
\textbf{Part I: Streamer Fundamentals}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item Understanding the Streamer
\item Architecture
\item NCO and Timing
\item Command Structure
\end{itemize}
\vspace{0.03cm}
\textbf{Part II: Mode Reference}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item Immediate Modes
\item RDFAST Modes
\item RGB Video Modes
\item WRFAST Input Modes
\item ADC Sampling Modes
\item DDS/Goertzel Mode
\end{itemize}
\vspace{0.03cm}
\textbf{Part III: Configuration Reference}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item DAC Channel Configuration
\item Pin Selection and Control
\item Programming Constants
\item Events and Synchronization
\end{itemize}
\end{minipage}%
\hfill%
\begin{minipage}[t]{0.50\textwidth}
\textbf{Part IV: Applications}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item Video Output (VGA, HDMI, Composite)
\item High-Speed Serial (SPI)
\item Signal Processing
\item Integration Patterns
\end{itemize}
\vspace{0.03cm}
\textbf{Part V: Appendices}
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item Complete Mode Encoding Table
\item Symbol Quick Reference
\item Frequency Calculation Tables
\item Troubleshooting Guide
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

**Chip Gracey** for the design of the P2 streamer, NCO, and colorspace converter, and for maintaining the detailed silicon documentation that defines their behavior.

**The P2 Community** for the video, audio, and signal-processing drivers whose real-world usage informed the examples and patterns in this guide.

## Sources

This guide draws on the following primary and community sources:

- **Parallax Propeller 2 Documentation v35 - Rev B/C** (Chip Gracey, Parallax Inc.) — streamer architecture, mode encodings, NCO and DDS/Goertzel behavior
- **Spin2 Language Documentation v55** (Parallax Inc.) — built-in streamer symbols and language integration
- **Community video and Goertzel drivers** (Parallax OBEX) — application patterns

## How to Use This Guide

This reference serves developers implementing high-speed I/O on the Propeller 2. It assumes familiarity with P2 cog/hub architecture, basic PASM2 instructions, and RDFAST/WRFAST FIFO operations.

**Structure:**

- **Part I (Fundamentals)** establishes the mental model — read this first to understand how the streamer operates
- **Part II (Mode Reference)** documents all streamer modes — use for specific mode lookup
- **Part III (Configuration)** covers cross-cutting concerns — DAC routing, pin selection, symbols
- **Part IV (Applications)** provides implementation patterns — video, SPI, signal processing
- **Appendices** contain quick-reference tables and troubleshooting guidance

## Document Conventions

| Element | Format | Example |
|---------|--------|---------|
| Instructions | Uppercase, bold or monospace | **XINIT**, `WRPIN` |
| Symbols | Monospace | `X_RFWORD_RGB16` |
| Bit fields | Brackets | D[31:28], S[19:16] |
| Binary | Percent + underscores | `%1011_0000` |
| Hexadecimal | Dollar prefix | `$B085_0000` |

## Enhancement Markers

Three colored callout boxes set "things to know" apart from the running text:

- **CAUTION** (amber) — common mistakes with non-obvious consequences
- **TIP** (teal) — non-obvious techniques or optimizations
- **HARDWARE** (graphite) — silicon-level details affecting usage

A small **Rev C** tag inside a paragraph marks a rule about how the current silicon, Rev C, behaves.

## Code Blocks

Every PASM2 and Spin2 block in this guide is one of three things, and you can tell which without running it:

- **No label** — a worked example, and the absence of a label is the promise. Every symbol it uses is defined in the block or cross-referenced to the section that defines it; the storage it writes is declared; and where it drives pins or DACs, the configuration that makes them emit is shown or cross-referenced. Nothing is left for you to fill in.
- **A bolded Pattern or Fragment lead-in on the line above** — a shape rather than a program. The lead-in names exactly what you supply.
- **ANTIPATTERN** (red) — code shown in order to be rejected, placed beside the form that works.

```{=latex}
\clearpage
```


# Part I: Streamer Fundamentals

The streamer rewards a little grounding before the encodings. This Part builds the mental model — what the streamer is, how its NCO sets the pace, and the command vocabulary you will use everywhere else — so the mode tables in Part II read as deliberate choices rather than magic.

# Chapter 1: Understanding the Streamer

Before the mode tables and bit fields, it helps to know what the streamer *is*, why the P2 has one, and how to think about it when you sit down to build something. This chapter builds that picture. The rest of the guide is the detailed reference; this chapter is the map.

## 1.1 What the streamer is

Every cog on the P2 has its own **streamer**: a small, tireless engine that moves data between hub memory and the outside world — the pins, the DAC channels, the ADC inputs — entirely on its own, at a rate you choose. Once you start it, it runs without the cog's help. Your code can compute, make decisions, or sleep while the streamer keeps feeding pixels to a display or pulling samples off a wire.

The detail that makes the streamer special is that it carries **its own clock — and you set its rate**. A piece of hardware called the NCO (Numerically-Controlled Oscillator) is the streamer's adjustable metronome: it ticks at whatever rate your application needs, and the streamer moves one piece of data on each tick. You dial that rate in directly — a ~25 MHz pixel rate for VGA, a 48 kHz sample rate for audio, or anything else — and at pixel rates its average holds to better than a part in ten million. (How evenly the individual ticks fall is a separate matter, and §3.4 shows how to make them identical.) That precise, self-kept timing is what lets a single cog produce a clean video picture or an unwavering audio stream without ever having to babysit the timing in software.

And because the streamer lives *inside* the cog, **each cog has its own streamer and its own NCO** — so the eight streamers are clocked independently. They do not share a rate. One cog can push video pixels at 25 MHz while another streams audio at 48 kHz and a third samples an ADC at some other rate entirely, all at the same moment, each running at exactly the rate its job requires.

> **If you've used DMA before:** the streamer is a close cousin of a DMA channel, with two important additions. First, it has that built-in metronome, so it does *paced* transfers at an exact sample rate rather than "as fast as the bus allows." Second, it reshapes data as it moves — packing bits, expanding through a palette, converting color formats — instead of copying bytes verbatim. If you have never met DMA, don't worry: everything below stands on its own.

## 1.2 Why the streamer exists

Generating precise, fast, repetitive signals in software is brutally expensive. Imagine driving a video display by hand: your code would have to write a new color to the pins every forty nanoseconds, forever, without ever slipping. A single loop like that would consume an entire cog and still stutter the moment anything interrupted it. The streamer exists so that this relentless, timed, repetitive work happens in hardware, leaving the cog free for the *interesting* part — drawing the next frame, decoding the next packet, running the game.

So why is it so complicated? Because one engine has to serve very different jobs: pushing video to a screen, playing audio through a DAC, capturing pins like a logic analyzer, sampling an analog input like an oscilloscope, generating tones, even detecting a specific frequency in an incoming signal. Rather than give each cog six narrow peripherals, the P2 gives it **one highly configurable engine**. The configurability is the complexity — and it is also the payoff. Learn the handful of knobs once, and the same engine does all of those jobs.

## 1.3 A mental model: a paced, configurable pipe

Picture a pipe running from hub memory to the pins, with an adjustable shaper in the middle and a metronome setting the pace. Every streamer command you issue is just a way of answering four questions about that pipe:

1. **Where does the data come from?** An immediate value you supply, or a stream pulled from hub memory through the FIFO.
2. **Where does it go?** Out to the pins, out to the DAC channels — or, when capturing, back into hub memory.
3. **How is it shaped along the way?** Sliced into 1-, 2-, 4-, 8-, 16-, or 32-bit pieces; expanded through a lookup table (a palette); or converted into a video color format.
4. **How fast?** The NCO's beat.

That is the whole idea. The long list of modes in Part II is nothing more than the *useful combinations* of those four answers. Once you read a mode as "hub data, to the pins, one byte at a time, at the pixel rate," the names stop looking like alphabet soup.

## 1.4 Two directions: output and input

The streamer works in two directions, and they are different enough that it helps to think about them separately.

**Output modes drive the world** — pixels to a screen, samples to a speaker, bits down a serial line. Here the interesting questions are *where the data comes from* (a buffer in memory, or a small repeating table) and *how it is shaped* (raw bytes, palette lookup, RGB color) before it reaches the pins.

**Input modes capture the world** — pin states recorded into memory (a logic analyzer); ADC readings recorded into memory (an oscilloscope). Here the interesting question is *how the captured data is packed* as it is written back to hub.

Knowing which direction you are working in immediately cuts the mode list roughly in half. The split is a guide rather than a rule: DDS/Goertzel generates a waveform on the DAC channels while it measures an input (Chapter 10).

## 1.5 Why there are so many modes — and why they differ

The mode tables are not a random pile of similar-looking options: they vary along just a few axes, and each combination earns its place by doing a *distinct* job. Two quick contrasts make the point:

- **Playing a recording vs. synthesizing a tone.** Both end at the DAC. But playing a recorded sound streams a long buffer out of hub memory, while synthesizing a tone loops a *tiny* table — one cycle of a sine wave — over and over, with the NCO setting the pitch. Same destination, completely different source strategy. That difference is exactly what separates the two modes.
- **One channel vs. multichannel audio.** These are not different engines at all — they are one routing knob (the DAC-routing field) deciding how many of the four DAC channels get fed. "Stereo" is a setting, not a separate mode.

So when two mode names sound alike, the question to ask is: *which of the four pipe-questions do they answer differently?* That is always where the real distinction lives.

## 1.6 The special capabilities, in plain words

A few streamer features have intimidating names. Here is what they actually mean.

**Video (RGB and colorspace conversion).** The streamer can pull pixels from a framebuffer in memory and push them out as an analog VGA signal or a digital HDMI signal, translating color formats as it goes. You provide the picture; the streamer handles the relentless pixel timing. *(Chapters 7 and 15.)*

**DDS — Direct Digital Synthesis.** A grand name for a simple trick: generate a repeating waveform — a sine, a tone, any shape you like — by stepping through a small table at a precise rate. The NCO sets the frequency, so the same table produces any pitch. This is how you build a function generator, an audio tone, or a modulated carrier. *(Chapters 10 and 17.)*

**Goertzel frequency analysis.** This one is never obvious from its name, so plainly: it is a way to ask, in hardware, *"how much of one specific frequency is present in this incoming signal?"* You tell it the frequency you care about, and it reports how strongly that tone is there. The textbook use is decoding telephone touch-tones — the beeps of a phone keypad, known as DTMF — but the same trick detects whistles and alarm tones, measures distance with ultrasound (send a ping, listen for its echo), and builds simple receivers. It is cheap precisely because it checks only the *one* frequency you ask about, instead of computing a whole spectrum. *(Chapters 10 and 17.)*

## 1.7 If you're building...

You usually arrive at the streamer with an application already in mind. Find it below; the chapters on the right are the ones worth reading closely first. The rest of the reference is there for when you need the exact bits.

| If you're thinking about... | The streamer gives you... | Start at |
|------------------------------|----------------------------|----------|
| Video (VGA, HDMI, composite) | color pixels from a framebuffer | Ch. 7, Ch. 15 |
| Audio / sound output | DAC samples from a buffer | Ch. 5–6, Ch. 11 |
| Generating tones or waveforms | DDS from a small table | Ch. 10, Ch. 17 |
| A logic analyzer (capturing pins) | pin states written to memory | Ch. 8 |
| Sampling an analog signal | ADC readings written to memory | Ch. 9 |
| Detecting a specific tone or frequency | Goertzel analysis | Ch. 10, Ch. 17 |
| High-speed serial (fast SPI) | timed bit output, clocked by a smart pin | Ch. 16 |

## 1.8 What each cog actually has

For all that capability, the hardware budget is modest. Each cog contains exactly one streamer, with:

- one 32-bit NCO (the metronome / phase accumulator);
- one command buffer (it holds one queued command, so commands can hand off without a gap);
- four 8-bit DAC channels (X0, X1, X2, X3);
- one Goertzel analyzer;
- access to the cog's LUT RAM (used as a palette or a waveform table).

```{=latex}
\needspace{14\baselineskip}
```

And it leans on a few neighboring P2 subsystems:

| Subsystem | What it provides |
|-----------|------------------|
| Hub FIFO | the data source / sink, via RDFAST / WRFAST |
| LUT RAM | palette lookups, sine/cosine tables |
| DAC channels | analog output for video and audio |
| Colorspace converter | composite video, and color matrixing on the DAC channels |
| Smart pins | clock generation and timing |

With that picture in place, Chapter 2 opens up the engine itself — the data paths inside the streamer and how the pieces connect.

# Chapter 2: Architecture {#ch-2}

Chapter 1 described the streamer as a paced pipe from memory to the pins. This chapter opens that pipe up — the pieces inside, how data flows through them, and how the NCO drives the whole thing. You do not need this depth to *use* the streamer, but it makes the mode choices in Part II feel inevitable rather than arbitrary.

## 2.1 Block Diagram {#sec-2-1}

```{=latex}
\DiagStreamerOutput
```

```{=latex}
\DiagStreamerInput
```

What the diagrams do not show is *which physical pins* DAC0–DAC3 — and the 32 output pins — actually land on, and you will care about that the moment you wire something up. The mapping is not arbitrary: each DAC channel can only drive pins whose number ends in its own two bits — DAC0 drives pins ending in `%00` (pins 0, 4, 8, …), DAC1 those ending in `%01`, and so on. The complete channel-to-pin mapping is in Chapter 11, and choosing which 32-pin group a command targets is Chapter 12. (Setting a pin up to *act* as an analog/DAC output is a pin-configuration topic in its own right — see the *P2 I/O & Smart Pins User Guide*.) For now, just note that the output diagram's "DAC Channels X0–X3" and "Pins" become specific pin numbers once you choose them.

## 2.2 Data Flow Paths

The streamer supports multiple data flow configurations:

```{=latex}
\DiagDataFlow
```

**Output Paths (→ Pins/DACs):**

1. **Immediate → LUT → Pins/DACs**: S operand indexes LUT; LUT data drives output
2. **Immediate → Pins/DACs**: S operand drives output directly
3. **RDFAST → LUT → Pins/DACs**: Hub data indexes LUT; LUT data drives output
4. **RDFAST → Pins/DACs**: Hub data drives output directly
5. **RDFAST → RGB → Pins/DACs**: Hub data is unpacked into red, green and blue

**Input Paths (Pins → hub):**

1. **Pins → DACs/WRFAST**: Pin states written to hub
2. **ADC → DACs/WRFAST**: ADC readings written to hub

**Special Path:**

1. **DDS/Goertzel**: LUT-based synthesis with simultaneous frequency analysis

## 2.3 Component Functions

**NCO (Numerically-Controlled Oscillator):**
Times all streamer operations. On each clock, adds frequency value to phase accumulator. Rollover (MSB set) triggers data advancement.

**Command Buffer:**
Holds one pending command. Enables seamless transitions between streamer operations without gaps.

**Data Shifter:**
Handles data widths from 1-bit to 32-bit. Extracts and formats data according to mode.

**LUT Interface:**
Reads cog LUT RAM for palette expansion or waveform generation. 512 entries × 32 bits.

**DAC Channels:**
The streamer's four 8-bit channels, X0-X3, are routed onto the cog's DAC channels, DAC0-DAC3, and each DAC channel reaches the pins whose low two bits match its number (§11.2). Configurable routing allows stereo, differential, or independent operation.

**Goertzel Analyzer:**
Hardware frequency detection using Goertzel algorithm. Accumulates sine and cosine products for magnitude/phase extraction.

# Chapter 3: NCO and Timing {#ch-3}

The NCO is the streamer's metronome, and setting its rate correctly is the difference between a steady picture and a rolling one. This chapter shows how the NCO produces that beat and how to compute the value you need for a given rate.

## 3.1 NCO Operation

The NCO operates on every system clock:

```formula
phase = (phase & $7FFF_FFFF) + frequency
```

1. The MSB is masked (cleared) before addition
2. The frequency value adds to the phase accumulator
3. If the new MSB is set, a "rollover" occurs
4. On rollover, the streamer advances to the next data element

**DDS/Goertzel does not wait for rollover.** That mode advances on every system clock, using the NCO's phase as a running index into the LUT rather than as a step trigger (Chapter 10). Step 4 describes every other mode.

::: hardware
**The phase accumulator is a 32-bit register.** Its most-significant bit is masked off before each addition and used as the rollover flag, so 31 bits accumulate the phase. Frequency resolution is therefore `clock_frequency / 2^31`.
:::

```{=latex}
\DiagNcoRollover
```

## 3.2 Frequency Calculation {#sec-3-2}

**Formula:**

```formula
frequency = $8000_0000 × (desired_rate / clock_frequency)
```

**Common Values:**

| Rate Ratio | Frequency Word | Exact? |
|------------|----------------|--------|
| 1:1 | `$8000_0000` | exact |
| 1:2 | `$4000_0000` | exact |
| 1:4 | `$2000_0000` | exact |
| 1:8 | `$1000_0000` | exact |
| 1:3 | `$2AAA_AAAB` | rounded (+1) |
| 1:10 | `$0CCC_CCCD` | rounded (+1) |

A **power-of-two ratio** divides `$8000_0000` evenly, so its word is exact; every other ratio must be rounded up (the +1 convention below). A power-of-two ratio also makes the sysclk an exact integer multiple of the pixel rate, and that integer ratio — not the word's exactness — is what removes per-pixel jitter (see [§3.4](#sec-3-4) for choosing a rate around it). [Appendix C](#app-c) lists the full set of ratio and pixel-rate values.

::: caution
**Round up, and never let the value reach zero.** Truncating `$8000_0000 * rate/clock` leaves the frequency word a hair short of a clean rollover, so the streamer's *first* rollover lands one clock late and the timing is skewed from there. Round the result up instead — or add 1 to a truncated value. This is the **+1 convention** from the *Parallax Propeller 2 Documentation v35 - Rev B/C*: its HDMI example sets the 1/10 rate as `$0CCC_CCCC + 1`, because *"the +1 forces initial NCO rollover on the 10th clock."* The same habit guards against a second, nastier failure — a frequency word of **zero never rolls over at all, so the streamer stalls forever**. When a calculation could land low (or on zero), round up. The common-values table above already includes the +1 where a ratio is not exact.
:::

## 3.3 Setting NCO Frequency {#sec-3-3}

**Method 1: SETXFRQ instruction**

```pasm2
        ' 1/10 clock = 25 MHz; the +1 forces the first rollover
        setxfrq ##$0CCC_CCCC+1
```

The `+1` is the rounding-up habit from the pitfall above: `$0CCC_CCCC` is the truncated 1/10 value, and adding 1 makes the streamer roll over on the 10th clock instead of the 11th (and keeps the word off zero). You will see this `+1` throughout the examples.

**Method 2: SETQ before streamer command.** **Pattern** — supply `mode` and `data`.

```pasm2
        setq    ##$0CCC_CCCC+1        ' Frequency in Q
        xinit   mode, data            ' Uses Q as frequency
```

The **SETQ** method allows changing frequency atomically with a new command.

## 3.4 Choosing a Pixel Rate {#sec-3-4}

Two facts decide this, and the first is counter-intuitive:

1. **The average pixel clock is essentially exact at any sysclk.** The frequency word is 32-bit, but because the phase accumulator masks its MSB each clock, only 31 bits accumulate — so the resolution is `sysclk / 2^31` ≈ 0.12 Hz at 250 MHz. The error in the *average* output rate is under ~0.01 ppm — far below any monitor's tolerance. Frequency accuracy is **not** what you tune.
2. **Per-pixel jitter is what varies.** Each pixel lasts a whole number of sysclk cycles. When `sysclk / pixel_clock` is an integer, every pixel is identical — **no jitter**. When it is not, pixel widths swing by ±1 sysclk cycle around the ideal (the average still comes out exact). So the rule is: **pick a sysclk that is an integer multiple of the pixel clock.**

The jitter-free sysclks below are the integer multiples the P2 PLL can actually produce from a 20 MHz crystal. The last column is the penalty for ignoring the rule and just running 250 MHz.

| Mode | Pixel clock | Jitter-free sysclks (× pixel clock) | At 250 MHz |
|------|-------------|-------------------------------------|------------|
| VGA 640×480 | 25.175 MHz | none on a 20 MHz crystal — see note | use 25.0 MHz pixel → 10.000 cyc/px, no jitter |
| 480p 720×480 | 27.0 MHz | 270 (×10), 297 (×11), 324 (×12) | 9.26 cyc/px → ~11% jitter |
| SVGA 800×600 | 40.0 MHz | 160 / 200 / 240 / 280 / 320 (×4–×8) | 6.25 cyc/px → ~16% jitter |
| XGA 1024×768 | 65.0 MHz | 130 / 195 / 260 / 325 (×2–×5) | 3.85 cyc/px → ~26% jitter |
| 720p 1280×720 | 74.25 MHz | 148.5 (×2), 297 (×4) | 3.37 cyc/px → ~30% jitter |

> **VGA note:** 25.175 MHz's exact multiples (201.4, 251.75 MHz) cannot be produced by the P2 PLL from a 20 MHz crystal. Standard practice is a **25.0 MHz pixel clock at 250 MHz sysclk** — exactly 10 cycles per pixel (jitter-free), with the clock 0.7% slow, which monitors absorb. The streamer's DVI output needs a sysclk of ten times the pixel rate (§15.2), which caps it near the low tens of MHz of pixel clock; 1080p would need a 1.485 GHz serial clock and is out of reach.

The **SETXFRQ** word for any combination is `$8000_0000 * pixel_clock / sysclk`, truncated, and then incremented by 1 if that division left a remainder — the lookup tables in [Appendix C](#app-c) list common values. Worked both ways:

```formula
Example 1 — integer ratio: SVGA 800×600, 40 MHz pixel @ 320 MHz
  word     = $8000_0000 × 40 / 320 = $8000_0000/8 = $1000_0000
             divides exactly, so no increment
  achieved = 320 × $1000_0000 / $8000_0000 = 40.000 MHz   (exact)
  cyc/px   = 320 / 40 = 8.000   -> no jitter

Example 2 — non-integer ratio: VGA 640×480, 25.175 MHz @ 250 MHz
  word     = $8000_0000 × 25.175 / 250 = $0CE3_BCD3 remainder
             remainder is non-zero, so increment  -> $0CE3_BCD4
  achieved = 250 × $0CE3_BCD4 / $8000_0000 = 25.175 MHz   (<0.01 ppm)
  cyc/px   = 250 / 25.175 = 9.93   -> ±1-cycle jitter (~10% of pixel)
  remedy   = 25.0 MHz @ 250 = 10.000 cyc/px   -> no jitter
```

::: tip
The achieved pixel clock is essentially exact at **any** sysclk — what you manage is per-pixel jitter, not frequency error. Make `sysclk / pixel_clock` a whole number and every pixel is the same width.
:::

## 3.5 Clock Accuracy and Jitter {#sec-3-5}

Accuracy and jitter are independent. The jitter in §3.4 comes from the sysclk-to-pixel *ratio* and is the same no matter how precise your oscillator is. **Absolute accuracy** — how close the pixel clock sits to its exact nominal frequency, and how steadily it holds — is set entirely by the reference crystal: the PLL only multiplies it (`sysclk = crystal * M / (D*P)`) and the NCO adds under 0.01 ppm at pixel rates, so your pixel clock is **no more accurate than your crystal**. At low rates the NCO's own step counts for more: 0.12 Hz at 250 MHz is up to 2.4 ppm of a 48 kHz sample rate.

If you build on a current Parallax **P2 Edge module**, this is already handled for you.

::: hardware
**The P2 Edge modules carry a 20 MHz TCXO rated ±0.5 ppm** (temperature-compensated): the standard module from its Rev C on, and the module with 32 MB RAM. The standard module's Rev A and Rev B have a low-precision crystal instead. Every clock the P2 derives is referenced to it, so your pixel clocks, sample rates, and color subcarriers come out accurate to ~0.5 ppm and hold that across temperature — with no effort on your part. The Parallax module guides specify it as a high-precision oscillator, which makes the Edge a safe default for accurate-timing work as well as general projects.
:::

On an **externally designed board** the P2 runs from whatever crystal you fit, and the PLL can only multiply that reference — it cannot make the clock more accurate than its source. A general-purpose crystal is typically tens of ppm, with additional drift over temperature, and that error flows straight through to every streamer rate.

For most video this is a non-issue: monitors absorb thousands of ppm of pixel-clock error — the same tolerance that makes §3.4's 25.0-for-25.175 substitution invisible. It bites only when the *absolute* frequency is the deliverable: NTSC/PAL composite **colorburst** (a few ppm before the hue drifts), precise audio sample rates, or long-running timing. **So if you are designing a custom board for video — composite especially — choose the crystal with this in mind, or fit a TCXO; an Edge module that carries one gives you that precision out of the box.**

# Chapter 4: Command Structure {#ch-4}

A streamer command is a single value — the D operand — that packs together the choices for one transfer: what mode, where the data goes, which pins, and how long to run. This chapter lays that packed word out field by field, then introduces the small set of instructions (XINIT, XCONT, XZERO) that start and chain commands.

## 4.1 Command Word Format

The D operand to **XINIT**, **XCONT**, and **XZERO** contains:

```{=latex}
\DiagCommandWord
```

## 4.2 Mode Field D[31:28] {#sec-4-2}

| D[31:28] | Category | Data Source | Data Destination |
|----------|----------|-------------|------------------|
| `%0000`-`%0011` | IMM→LUT | S operand | LUT → Pins/DACs |
| `%0100`-`%0111` | IMM→Direct | S operand | Pins/DACs |
| `%0111` | RF→LUT | RDFAST | LUT → Pins/DACs |
| `%1000`-`%1011` | RF→Direct | RDFAST | Pins/DACs |
| `%1011` | RF→RGB | RDFAST | RGB unpack → Pins/DACs |
| `%1100`-`%1111` | Capture | Pins | DACs/WRFAST |
| `%1111` | ADC | ADC | DACs/WRFAST |
| `%1111_p111` | DDS/Goertzel | LUT | DACs + Analysis |

> **Note:** Rows show the 4-bit **mode nibble** D[31:28]. Several nibbles serve more than one family and are separated by the config field D[19:16] — `%0111` and `%1011` each appear twice above, and `%1111` three times. DDS/Goertzel is written `%1111_p111` to show both fields at once; [Appendix A](#app-a) gives every mode's full template. Separately — outside that config field — bit D[23] selects SINC1 (`0`) or SINC2 (`1`).

## 4.3 DAC Routing Field D[27:24]

The %dddd field controls DAC channel assignment. See Chapter 11 for the complete routing table.

## 4.4 Enable/Write Field D[23]

| Mode Type | D[23] = 0 | D[23] = 1 |
|-----------|-----------|-----------|
| Output modes | Pins disabled | Pins enabled |
| Input modes | Hub writes off | Hub writes on (after **WRFAST**) |

## 4.5 Pin Group Field D[22:20]

Selects which 32-pin block the streamer addresses:

| %ppp | Pin Range |
|------|-----------|
| `%000` | Pins 31..0 |
| `%001` | Pins 39..8 |
| `%010` | Pins 47..16 |
| `%011` | Pins 55..24 |
| `%100` | Pins 63..32 |
| `%101` | Pins 7..0, 63..40 (wrap) |
| `%110` | Pins 15..0, 63..48 (wrap) |
| `%111` | Pins 23..0, 63..56 (wrap) |

## 4.6 Count Field D[15:0] {#sec-4-6}

Specifies the number of NCO rollovers before the command completes.

- A count of 1 to 65,534 transfers that many data elements, then the command completes
- A count of `$FFFF` (65,535) streams **perpetually** — the command runs until a new command is issued or **XSTOP** stops it
- A count of 0 stops the streamer (this is exactly what **XSTOP** / `XINIT #0,#0` does)

The field is 16 bits wide, and nothing checks what is put in it. A larger count spills into D[31:16] and changes the pin or the mode, with no error. Split a longer transfer into several commands and chain them with **XCONT**.

## 4.7 Streamer Instructions {#sec-4-7}

| Instruction | Syntax | Effect |
|-------------|--------|--------|
| **SETXFRQ** | `SETXFRQ {#}D` | Set NCO frequency |
| **XINIT** | `XINIT {#}D,{#}S` | Start immediately, zero phase |
| **XCONT** | `XCONT {#}D,{#}S` | Buffer command, continue phase |
| **XZERO** | `XZERO {#}D,{#}S` | Buffer command, zero phase |
| **XSTOP** | `XSTOP` | Stop immediately (alias: `XINIT #0,#0`) |
| **GETXACC** | `GETXACC D` | Get Goertzel accumulators |

**XINIT** starts the streamer immediately, interrupting any current operation and zeroing the NCO phase.

**XCONT** and **XZERO** buffer a command that executes on the final rollover of the current command. **XCONT** preserves NCO phase; **XZERO** resets it.

::: tip
Use **XZERO** at video line boundaries to prevent phase drift accumulation across lines.
:::

::: caution
**XCONT and XZERO are for seamless command-to-command continuity, not for starting the streamer.** The command they queue takes over at the current command's final NCO rollover. The instruction itself returns in 2 clocks when the one-command buffer is empty, and makes the cog wait only when a command is already queued. If the streamer is already idle (count = 0) the command runs immediately — and XCONT begins with whatever phase remains in the accumulator rather than a known zero. Use **XINIT** to start the streamer from a clean, phase-zeroed state.

**A perpetual command is the third case.** A command issued with the maximal count `$FFFF` (§4.6) runs without decrementing its counter, so it never reaches a final rollover to wait for. A buffered XZERO/XCONT behind one waits only for the **next** NCO rollover and then takes over — one rollover, not the remainder of a transfer.
:::

# Part II: Mode Reference

The streamer's modes are the heart of this reference. This Part documents each family in turn — immediate, hub-streamed, video, pin-capture, ADC, and the special DDS/Goertzel mode. Each chapter opens with what its modes are *for* before giving the exact encodings.

# Chapter 5: Immediate Modes {#ch-5}

Immediate modes are the simplest place to start. Instead of streaming from memory, the data you want to output is a value you hand the streamer directly, in the S operand. Reach for them when you have a small, fixed pattern to emit — a handful of pixels, a test pattern, a short bit sequence — and do not want to set up a hub buffer. The data can go straight to the pins and DACs, or pass through the LUT for palette expansion.

::: hardware
**When the count outruns the packed values, the last value repeats.** An immediate mode's S operand holds a fixed number of sub-values — 32 one-bit, 4 eight-bit, 1 thirty-two-bit — but `D[15:0]` can ask for any count. Past the last packed value, that value is re-emitted on every remaining rollover rather than wrapping back to the first. That is what lets a single immediate value hold a steady level for an arbitrary interval: §15.1's blanking and sync intervals use `X_IMM_1X32_4DAC8`, whose S operand is one 32-bit value, and stream it for up to 640 pixels.

The RDFAST families of Chapter 6 behave differently — there the last value triggers the next hub fetch, so they never run out of data to send.
:::

## 5.1 Immediate → LUT → Pins/DACs {#sec-5-1}

The S operand provides index values into the LUT. LUT data drives pins and DACs.

The pin half needs no **WRPIN**, only DIR high and `OUT` low on each pin it drives. The DAC half needs more: a DAC channel these modes feed only becomes a voltage on a pin configured per §11.0.

| Mode | Symbol | Elements | Bits/Element |
|------|--------|----------|--------------|
| `%0000` | `X_IMM_32X1_LUT` | 32 | 1 |
| `%0001` | `X_IMM_16X2_LUT` | 16 | 2 |
| `%0010` | `X_IMM_8X4_LUT` | 8 | 4 |
| `%0011` | `X_IMM_4X8_LUT` | 4 | 8 |

**D[19:16] Field:** LUT base address bits [8:5] (`%bbbb` → LUT address `%bbbb_00000`)

**S Operand:** 32-bit immediate data containing packed index values

**Operation:** On each NCO rollover, the next index value selects a LUT entry. The LUT long drives all 32 pins and/or DAC channels.

::: caution
**Two things can overwrite a LUT the streamer is reading.** They apply to every LUT mode, in this chapter and in Chapters 6 and 10.

- **The Spin2 interpreter lives in the LUT**, at `$010`–`$1FF`. In a cog running Spin2 only `$000`–`$00F` is free, which is enough for a 16-color palette. A larger table needs a cog of its own, started with **COGINIT**.
- **LUT sharing lets the paired cog write here.** With `SETLUTS #1`, a write from that cog on the same clock as a streamer read takes priority, and the previous sample can go out again. Keep `SETLUTS #0`, the default, while a LUT mode runs.
:::

**Example.** **Pattern** — supply the LUT palette; §10.4 shows a table being built in the LUT.

```pasm2
' Output 32 1-bit pixels using 2-entry palette at LUT $000
        drvl    ##31<<6                   ' enable P31..P0 (11.0)
        xinit   ##X_IMM_32X1_LUT | X_PINS_ON + 32, ##$AAAA_5555
```

## 5.2 Immediate → Pins/DACs

The S operand drives pins and DACs directly without LUT lookup. The DAC-channel columns below reach a pin only through the full setup in §11.0. The pin columns need none of that mode configuration — but they still need the pin **enabled**, because the streamer supplies a pin's output *state*, never its output *enable*. §11.0 draws the line.

| Mode | Symbol | Pins | DAC Channels | DAC Bits |
|------|--------|------|--------------|----------|
| `%0100` | `X_IMM_32X1_1DAC1` | 1 | 1 | 1 |
| `%0101` | `X_IMM_16X2_2DAC1` | 2 | 2 | 1 |
| `%0101` | `X_IMM_16X2_1DAC2` | 2 | 1 | 2 |
| `%0110` | `X_IMM_8X4_4DAC1` | 4 | 4 | 1 |
| `%0110` | `X_IMM_8X4_2DAC2` | 4 | 2 | 2 |
| `%0110` | `X_IMM_8X4_1DAC4` | 4 | 1 | 4 |
| `%0110` | `X_IMM_4X8_4DAC2` | 8 | 4 | 2 |
| `%0110` | `X_IMM_4X8_2DAC4` | 8 | 2 | 4 |
| `%0110` | `X_IMM_4X8_1DAC8` | 8 | 1 | 8 |
| `%0110` | `X_IMM_2X16_4DAC4` | 16 | 4 | 4 |
| `%0111` | `X_IMM_2X16_2DAC8` | 16 | 2 | 8 |
| `%0111` | `X_IMM_1X32_4DAC8` | 32 | 4 | 8 |

**D[19:16] Field:** Mode variant selector

**S Operand:** Packed data values

**Example.** **Pattern** — supply `pin`, a multiple of 8 for an 8-pin transfer (§12.0).

```pasm2
' Output 4 bytes to an 8-pin group, 8 bits each
        drvl    #7<<6 + pin               ' enable those 8 pins (11.0)
        xinit   ##X_IMM_4X8_1DAC8 | X_PINS_ON | (pin<<17) | 4, ##$12345678
```

# Chapter 6: RDFAST Modes {#ch-6}

RDFAST modes are the workhorse of the streamer. Where immediate modes carry a single fixed value, these stream a continuous flow of data out of hub memory — a framebuffer, an audio clip, a bitmap — onto the pins or DACs. This is what you use for anything longer than a few elements. The data arrives through the FIFO, which must be primed with **RDFAST** before the streamer command runs.

::: caution
**Run RDFAST before any RDFAST streamer command.** It primes the cog's hub FIFO to *deliver* data (hub → streamer); until it does, the FIFO is not pointed at your buffer and the streamer pulls undefined data. The same FIFO handles the opposite direction via WRFAST (Chapter 8), so a cog streams one way at a time.

Run **RDFAST** and the streamer command from cog or LUT RAM. In hub execution the FIFO is busy fetching instructions, and these modes cannot use it.
:::

## 6.1 RDFAST → LUT → Pins/DACs {#sec-6-1}

Hub data serves as LUT index values. As in Chapter 5, the DAC side of these modes needs the pin setup of §11.0 and the pin side needs only DIR high and `OUT` low. §5.1's caution about what can overwrite the LUT applies here too.

> **Reading the `%MMMM_CCCC` shorthand:** the two underscored nibbles are the **mode** field D[31:28] and the **config** field D[19:16] — *not* a single contiguous byte. D[27:20] sit between them in the command word (they carry DAC routing, enable, and pin-group fields; see [§4.2](#sec-4-2)). The shorthand pairs the two nibbles that pick the mode so a row reads at a glance; [Appendix A](#app-a) lists every field in its own column.

| Mode | Symbol | Hub Read | Elements | Bits/Element |
|------|--------|----------|----------|--------------|
| `%0111_001a` | `X_RFLONG_32X1_LUT` | RFLONG | 32 | 1 |
| `%0111_010a` | `X_RFLONG_16X2_LUT` | RFLONG | 16 | 2 |
| `%0111_011a` | `X_RFLONG_8X4_LUT` | RFLONG | 8 | 4 |
| `%0111_1000` | `X_RFLONG_4X8_LUT` | RFLONG | 4 | 8 |

**S[3:0]:** LUT base address bits [8:5]

**%a bit:** the order in which the values *within each byte* go out — 0 = bottom-first, 1 = top-first. It changes the sequence of the 1-, 2- or 4-bit values. The 4×8 row sends whole bytes, so it has no `%a` bit (§12.4).

::: caution
**Hub symbols in a Spin2 object.** The hub-symbol patterns in this guide are written for a PASM-only file, where hub addresses are absolute. In a Spin2 object's DAT block, hub addresses are relative to the object: `##hubsymbol` assembles to $400 plus an offset, and `##@hubsymbol` to the offset from the start of the object, so the streamer would read other memory. In a Spin2 object, pass hub addresses in from Spin2 with `@`, through PTRA.
:::

**Example.** **Pattern** — supply `bitmap_addr`, `base` — 0 or 32 — and the LUT palette. **DRVL** enables a run of pins within one port, P0–P31 or P32–P63, and wraps inside it. A window that spans both ports, such as P39–P8, needs one **DRVL** for each. The window at 32 includes P58–P63, which carry booting and the serial link.

```pasm2
' Setup FIFO
        rdfast  #0, ##bitmap_addr

' Stream 640 pixels through 256-color palette at LUT $000
        drvl    ##31<<6 + base            ' enable the 32-pin window (11.0)
        xinit   ##X_RFLONG_4X8_LUT | X_PINS_ON | (base<<17) | 640, #0
```

## 6.2 RDFAST → Pins/DACs

Hub data drives pins and DACs directly. The DAC-channel columns below reach a pin only through the setup in §11.0.

| Mode | Symbol | Hub Read | Pins | DAC Channels | DAC Bits |
|------|--------|----------|------|--------------|----------|
| `%1000` | `X_RFBYTE_1P_1DAC1` | RFBYTE | 1 | 1 | 1 |
| `%1001` | `X_RFBYTE_2P_2DAC1` | RFBYTE | 2 | 2 | 1 |
| `%1001` | `X_RFBYTE_2P_1DAC2` | RFBYTE | 2 | 1 | 2 |
| `%1010` | `X_RFBYTE_4P_4DAC1` | RFBYTE | 4 | 4 | 1 |
| `%1010` | `X_RFBYTE_4P_2DAC2` | RFBYTE | 4 | 2 | 2 |
| `%1010` | `X_RFBYTE_4P_1DAC4` | RFBYTE | 4 | 1 | 4 |
| `%1010` | `X_RFBYTE_8P_4DAC2` | RFBYTE | 8 | 4 | 2 |
| `%1010` | `X_RFBYTE_8P_2DAC4` | RFBYTE | 8 | 2 | 4 |
| `%1010` | `X_RFBYTE_8P_1DAC8` | RFBYTE | 8 | 1 | 8 |
| `%1010` | `X_RFWORD_16P_4DAC4` | RFWORD | 16 | 4 | 4 |
| `%1011` | `X_RFWORD_16P_2DAC8` | RFWORD | 16 | 2 | 8 |
| `%1011` | `X_RFLONG_32P_4DAC8` | RFLONG | 32 | 4 | 8 |

**Example.** **Pattern** — supply `buffer` and `base`, a multiple of 8 for an 8-pin transfer (§12.0).

```pasm2
' Stream bytes to 8 pins
        rdfast  #0, ##buffer
        drvl    #7<<6 + base              ' enable those 8 pins (11.0)
        xinit   ##X_RFBYTE_8P_1DAC8 | X_PINS_ON | (base<<17) | 256, #0
```

# Chapter 7: RGB Video Modes {#ch-7}

Video earns its own family of modes because pixels are not just bytes. A color pixel must be unpacked into red, green, and blue and pushed out in a form a monitor understands. These RGB modes pull pixel data from a framebuffer and unpack each pixel into full-width red, green and blue on the way to the pins — so your code stores a picture and the streamer turns it into a signal. That unpacking is the streamer's own; the cog's colorspace converter is a separate stage further downstream, and §15.0 covers it. The modes differ mainly in how many bits each pixel uses, trading color depth against memory.

## 7.1 RGB Format Modes

| Mode | Symbol | Hub Read | Format | Bytes/px |
|------|--------|----------|--------|----------|
| `%1011_0010` | `X_RFBYTE_LUMA8` | RFBYTE | Luminance 8 | 1 |
| `%1011_0011` | `X_RFBYTE_RGBI8` | RFBYTE | Color 3 + luma 5 | 1 |
| `%1011_0100` | `X_RFBYTE_RGB8` | RFBYTE | RGB 3:3:2 | 1 |
| `%1011_0101` | `X_RFWORD_RGB16` | RFWORD | RGB 5:6:5 | 2 |
| `%1011_0110` | `X_RFLONG_RGB24` | RFLONG | RGB 8:8:8 | 4 |

**Memory is usually the deciding factor.** A framebuffer is `width * height * bytes/px`, and it shares the P2's **512 KB hub RAM** with your code. A full 640×480 frame is **300 KB** at 1 byte/px (fits), **600 KB** at 2 bytes/px, and **1.2 MB** at 4 bytes/px (neither fits). So full-screen video on a 512 KB P2 generally uses a **1-byte format** (RGB8, RGBI8, or LUMA8); RGB16 and RGB24 suit smaller regions, sprites, or boards with external PSRAM.

## 7.2 Color Format Details

```{=latex}
\DiagRgbFormats
```

**LUMA8:** 8-bit luminance. The `S[2:0]` field selects one of eight output colors; the pixel byte sets that color's intensity. The color set is fixed:

| `S[2:0]` | Color | | `S[2:0]` | Color |
|----------|--------|---|----------|--------|
| `%000` | Orange | | `%100` | Red |
| `%001` | Blue | | `%101` | Magenta |
| `%010` | Green | | `%110` | Yellow |
| `%011` | Cyan | | `%111` | White |

**RGBI8 (color 3 + luminance 5):** The top three bits of each pixel, `P[7:5]`, select one of eight output colors — **the same eight LUMA8 offers** — and the bottom five bits, `P[4:0]`, set that color's intensity. This is LUMA8's mechanism with the color select moved out of `S` and into the pixel: that is what buys per-pixel color, and it costs three of the eight luminance bits. There are no separate red, green and blue fields. The five luminance bits are replicated up to fill each driven channel (`P[4,3,2,1,0,4,3,2]`), so a full-scale pixel still reaches full scale.

**RGB8 (3:3:2):** Three bits red, three bits green, two bits blue. Compact format for 256-color graphics.

**RGB16 (5:6:5):** Five bits red, six bits green, five bits blue. Standard 65,536-color format.

**RGB24 (8:8:8):** Eight bits each for R, G, B, in the top three bytes of the long: `$RR_GG_BB_xx`. The low byte is not used.

## 7.3 RGB Mode Example

This one routes all four DAC channels (`X_DACS_3_2_1_0`), so the pins carrying red, green and blue must each be configured for DAC output per §11.0 before any of it appears as a voltage. `X_PINS_ON` is left out on purpose: with it, the same pixel data would also go to the 32 pins of the command's window. **Pattern** — supply `framebuffer`; §15.1 works the same arrangement through as a complete program.

```pasm2
' One RGB16 line on the DACs (assumes 250 MHz sysclk)
        rdfast  ##640*350*2/64, ##framebuffer
        setxfrq ##$0CCC_CCCC+1                    ' 25 MHz pixel rate

        ' XINIT starts from a zeroed phase
        xinit   ##X_RFWORD_RGB16 | X_DACS_3_2_1_0 | 640, #0
```

::: tip
RGB16 (`X_RFWORD_RGB16`) costs 2 bytes per pixel, so a full 640×480 frame is 600 KB and does not fit in hub RAM (§7.1). Use it for regions, sprites, or a reduced height; use a 1-byte format for full-screen video on a 512 KB P2.
:::

# Chapter 8: WRFAST Input Modes {#ch-8}

Here the pipe runs the other way. Instead of driving the pins, these modes *watch* them: on every NCO beat the streamer samples a group of pins and writes the result into hub memory. That turns a cog into a logic analyzer, capturing fast digital activity that software could never sample quickly enough — provided you aim it at pins whose IN carries a logic level, which is what §8.0 is about. The captured data flows out through the write FIFO, which — like its read counterpart — must be primed first.

::: caution
**Run WRFAST before any capture command.** It primes that same hub FIFO to *receive* data (streamer → hub); until it does, captured data has no valid destination. This is the exact mirror of RDFAST (Chapter 6) — one FIFO, opposite direction. The same limit applies: run **WRFAST** and the capture command from cog or LUT RAM, not from hub execution.
:::

## 8.0 What the Capture Path Actually Reads {#sec-8-0}

Read this before designing a capture. The mechanism is simple and the trap in it is not.

**The streamer reads `{INB, INA}` — the cog's input registers — not the pads.** For a plain input pin those are the same thing, and everything below is unnecessary. For a pin that is running a smart pin they are not: when a smart pin has a mode-related event it raises its IN signal to tell the cog that data is ready, data can be loaded, or a process has finished. On such a pin, **IN is the smart pin's handshake, not the wire's logic level**, and it is lowered by a `WRPIN`, `WXPIN`, `WYPIN`, `RDPIN` or `AKPIN` on that pin — not by anything the wire does.

::: caution
**Pointing a capture straight at a working SPI, serial or I²C bus records the wrong thing.** You get one bit per bus pin that sits low while a transfer is in flight and pulses high at each byte boundary — a transaction-completion trace. It is real data about the smart pin, and it is not the bus.

Nothing errors. The command assembles, the streamer runs, and the hub buffer fills with plausible-looking bytes at exactly the expected rate. The only tell is that the data does not look like the protocol — which, without this rule, reads as a clocking or alignment mistake and costs a long afternoon.
:::

### Capturing a pin that is busy being a smart pin

The fix is the mechanism, not a workaround. The `%AAAA` input selector exists so that a pin's logic can take its 'A' input from a neighbour — that is how P2 SPI is wired in the first place, with a data pin taking its clock from the pin next door. Capture uses the same routing in the same direction. The monitor pin is not a substitute for the bus pin; it is the only pin whose IN can carry the bus pin's level while the bus pin is busy.

1. **Pick a monitor pin within ±3 of the bus pin.** That is the whole reach of the input selector; there is no way to route further.
2. **Configure the monitor with its smart-pin mode off** — `%SSSSS` = `%00000` — and its A-input selector pointing back at the bus pin. Mode off is the condition under which the resultant 'A' drives IN at all.
3. **Leave the monitor's `DIR` low.** It is an input and must not drive the net it is watching.
4. **`WRFAST` from cog RAM to aim the FIFO at your buffer**, then start a Pins→WRFAST mode with `%w` set and the base pin at the monitor (or at the aligned base of the block containing it).
5. **Wait for the streamer, then for the FIFO.** `WAITXFI` says the streamer is done; the last data can still be in the FIFO. A `WRFAST #0,#0` after it returns once that data is in hub RAM. Do this before telling another cog the buffer is ready. A cog that is about to stop itself executes `WAITX #20` before its **COGSTOP** instead.
6. **Read the buffer.** Each captured bit is the bus pin's level as the monitor's IN saw it.

The selector constant names the offset **from the monitor to the bus pin**: a monitor at `bus_pin+1` selects relative −1 (`P_MINUS1_A`), a monitor at `bus_pin-2` selects relative +2 (`P_PLUS2_A`). The set runs `P_MINUS3_A`…`P_PLUS3_A`. `%BBBB` is untouched, so the monitor can still take a second signal on 'B' if something else needs it.

::: hardware
**`DIR` high is the output rule, not the capture rule.** §11.0 and §16.1 require DIR high because they *drive* pins — that is the streamer's output path. Capture is the input path: the monitor pin's `DIR` stays **low**. Raising it makes your monitor drive the net it is supposed to be watching.
:::

**Laying out more than one channel.** A four-wire bus needs four monitors, and the streamer captures one contiguous, aligned block. Place the monitors so they form a single aligned block of the width the capture mode needs — four monitors on an address that is a multiple of 4 for a 4-pin mode. Interleaving bus and monitor pins one-for-one wastes half the capture width on pins whose IN carries flags. The alignment is not advisory: §12.0's rule applies here, and an unaligned base neither rounds nor errors.

`%FFF` applies input logic and any global filtering **after** the A/B selectors, and the resultant 'A' is what drives IN. Left at its default `%000` the path is unfiltered; any filter setting inserts flipflops in the sampled path.

::: hardware
**How fast, and how late.** The 4-, 8-, 16- and 32-pin modes sustain one sample per clock. In the 32-pin mode at that rate, the capturing cog must make no hub access of its own until the capture ends; wait with `WAITXFI`.

A filter delays its channel against an unfiltered one, rising and falling edges alike. With N flipflops at timing tap 0, which samples every clock, the delay is N + 1 clocks. Give all the channels of one capture the same filter, or none.
:::

::: tip
**Displaying a capture** — the DEBUG `LOGIC` window, `LONGS_2BIT` unpacking, mask/match triggers — belongs to the *P2 Debug Window Manual*; note only that it offers **no protocol decoders**, so an I²C, SPI, UART or CAN trace is yours to interpret.
:::

## 8.1 Pin Capture Modes

| Mode | Symbol | Pins | DAC Channels | DAC Bits | Hub Write |
|------|--------|------|--------------|----------|-----------|
| `%1100` | `X_1P_1DAC1_WFBYTE` | 1 | 1 | 1 | WFBYTE |
| `%1101` | `X_2P_2DAC1_WFBYTE` | 2 | 2 | 1 | WFBYTE |
| `%1101` | `X_2P_1DAC2_WFBYTE` | 2 | 1 | 2 | WFBYTE |
| `%1110` | `X_4P_4DAC1_WFBYTE` | 4 | 4 | 1 | WFBYTE |
| `%1110` | `X_4P_2DAC2_WFBYTE` | 4 | 2 | 2 | WFBYTE |
| `%1110` | `X_4P_1DAC4_WFBYTE` | 4 | 1 | 4 | WFBYTE |
| `%1110` | `X_8P_4DAC2_WFBYTE` | 8 | 4 | 2 | WFBYTE |
| `%1110` | `X_8P_2DAC4_WFBYTE` | 8 | 2 | 4 | WFBYTE |
| `%1110` | `X_8P_1DAC8_WFBYTE` | 8 | 1 | 8 | WFBYTE |
| `%1110` | `X_16P_4DAC4_WFWORD` | 16 | 4 | 4 | WFWORD |
| `%1111` | `X_16P_2DAC8_WFWORD` | 16 | 2 | 8 | WFWORD |
| `%1111` | `X_32P_4DAC8_WFLONG` | 32 | 4 | 8 | WFLONG |

**D[23] = %w:** Must be 1 for the streamer to write its samples to hub RAM. It does not run **WRFAST**, which must come first.

::: hardware
**Samples pack before they are written.** In the 1-, 2- and 4-pin modes a WFBYTE is done each time **8 bits of pin data accrue** — so a 1-pin mode writes one byte per 8 NCO rollovers, a 2-pin mode one per 4, a 4-pin mode one per 2. Size the buffer from that packed rate, not from the count field, or a 1-pin capture will over-allocate eightfold.
:::

**Example.** **Pattern** — supply `capture_buffer` and `base`, a multiple of 8 (§12.0), and size the buffer for 1000 longs.

```pasm2
' Capture 32 pins to Hub at 1/10 of the system clock
        wrfast  #0, ##capture_buffer
        setxfrq ##$0CCC_CCCC+1                    ' 25 MHz at 250 MHz

        xinit   ##X_32P_4DAC8_WFLONG | X_WRITE_ON | (base<<17) | 1000, #0
        waitxfi                                   ' streamer finished
        wrfast  #0, #0                            ' last data is in hub
```

# Chapter 9: ADC Sampling Modes {#ch-9}

ADC modes are the analog cousin of the pin-capture modes in the previous chapter. Instead of recording whether a pin is high or low, they record *how much* — the digitized voltage on an ADC-capable pin. Streaming those readings into memory at a steady rate turns a cog into an oscilloscope or a data logger. Reach for these when you need to capture a waveform, not just a bit.

## 9.1 ADC Capture Modes {#sec-9-1}

| Mode | Symbol | ADCs | Pins | Hub Write |
|------|--------|------|------|-----------|
| `%1111_0010` | `X_1ADC8_0P_1DAC8_WFBYTE` | 1 | 0 | WFBYTE |
| `%1111_0011` | `X_1ADC8_8P_2DAC8_WFWORD` | 1 | 8 | WFWORD |
| `%1111_0100` | `X_2ADC8_0P_2DAC8_WFWORD` | 2 | 0 | WFWORD |
| `%1111_0101` | `X_2ADC8_16P_4DAC8_WFLONG` | 2 | 16 | WFLONG |
| `%1111_0110` | `X_4ADC8_0P_4DAC8_WFLONG` | 4 | 0 | WFLONG |

**ADC Pin Requirements:** ADC-capable pins must be configured for ADC mode using **WRPIN** before sampling, and the pin must be **enabled** (`DIRH`) — these modes read a smart pin's ADC result, not a raw bitstream. (The DDS/Goertzel mode of Chapter 10 is the opposite case and takes raw pins; see §17.1.)

These modes take their input from the cog's **four-channel scope**, so the pins are routed with `SETSCP` rather than named in the streamer command. `SETSCP` takes the enable in `D[6]` and a **four-pin block** in `D[5:2]`. Which of those four channels the command samples then depends on how many it captures: the **1-ADC8** modes take the channel number from `S[1:0]`; the **2-ADC8** modes take `S[1]` alone, selecting the upper or the lower pair; and the **4-ADC8** mode captures all four and ignores `S`.

**In the combined modes, pin data occupies the low half of each element and ADC data the high half.** `X_1ADC8_8P_2DAC8_WFWORD` puts the low 8 pins of the `%ppp` group in the low byte of each word and the one scope channel in the high byte; `X_2ADC8_16P_4DAC8_WFLONG` puts the low 16 pins in the low half of each long and the two scope channels in the high half. A buffer cannot be decoded without knowing which half is which.

## 9.2 ADC Configuration Example

**Pattern** — supply `adc_pin`, a constant from 0 to 63, `adc_buffer` sized for 1024 bytes, and a `cmd` register. The four-pin block and the channel within it both come from `adc_pin`, so changing that one constant moves the whole capture.

```pasm2
' Route adc_pin's block of four into the scope channels; enable the scope
        setscp  #$40 | (adc_pin & $3C)      ' D[6] enable, D[5:2] block

' Configure the ADC pin and ENABLE it
        wrpin   ##P_ADC_1X | P_ADC_SCOPE, #adc_pin  ' gain + ADC scope mode
        dirh    #adc_pin
        waitx   #100                        ' let its 68-clock filter fill

' Capture 1024 ADC samples, one per clock, from adc_pin's scope channel
        setxfrq ##$8000_0000                ' NCO: 1 sample per clock
        wrfast  #0, ##adc_buffer
        mov     cmd, ##X_1ADC8_0P_1DAC8_WFBYTE | X_WRITE_ON
        add     cmd, ##1024                 ' count only
        xinit   cmd, #adc_pin & 3           ' S[1:0] = scope channel
        waitxfi                             ' streamer finished
        wrfast  #0, #0                      ' last data is in hub
```

::: hardware
**This mode has no pin field — do not add one.** `X_1ADC8_0P_1DAC8_WFBYTE` encodes as the pattern `%1111_DDDD_W000_0010`, in which `D[22:20]` are **fixed zeros**. Writing a pin number into the command (`adc_pin<<17`, the idiom that is correct in the pin-output modes) puts its low bits in `D[19:17]` and the rest in those zeros, and the addition changes the mode bits — **selecting a different streamer mode entirely**, with no error. The effect is measurable in the transfer size alone: with that term added, `adc_pin` = 0 still writes 1,024 bytes; 1 writes 2,048; 2 writes 4,096. It appears to work for `adc_pin` = 0 — and even then it never selected the channel, because the channel comes from `S`.

This is the general rule biting in one place: streamer command fields are positional and mode-specific. §12.0 states it; Appendix A gives the per-mode templates.
:::

::: hardware
**ADC readings are 8-bit values, but they do not span 0 to 255.** Under `P_ADC_1X` a pin at ground reads near 46 and a pin at 3.3 V near 215, and the DC resolution is about 5 to 6 bits. Calibrate against known levels before converting to volts. For higher resolution, use smart pin ADC modes with post-processing.
:::

::: tip
**Capture-to-spectrum.** Streaming ADC samples to hub at up to megasamples per second is the front end of on-chip spectral analysis: capture a block here, then hand it to a CORDIC FFT to turn the samples into a spectrum. The *CORDIC for Real Work* application note (P2AN002) introduces the FFT side and names ready-made code for it; this chapter is how you feed it.
:::

# Chapter 10: DDS/Goertzel Mode {#ch-10}

This mode does two things at once (Chapter 1 introduced both in plain terms). **DDS** *generates* a signal — it steps through a waveform table to synthesize a precise tone or arbitrary shape. **Goertzel** *measures* one — it reports how much of a single chosen frequency is present in an incoming signal, the trick behind touch-tone decoding and ultrasonic ranging. Uniquely, this mode advances on **every clock cycle**, not just on NCO rollovers, which is what gives it the resolution to do real signal processing.

## 10.1 Mode Variants

| D[31:16] | Symbol | Filter |
|----------|--------|--------|
| `%1111_dddd_0ppp_p111` | `X_DDS_GOERTZEL_SINC1` | SINC1 |
| `%1111_dddd_1ppp_p111` | `X_DDS_GOERTZEL_SINC2` | SINC2 |

That is the whole upper half of the command word, nibble by nibble: mode `%1111`, the DAC routing field `%dddd` (Chapter 11), then D[23] — which alone selects the filter, `0` = SINC1 and `1` = SINC2 — and then the four-pin input block.

**The block selector straddles a nibble boundary, and that is worth seeing.** It is `%pppp` in D[22:19]: three of its bits sit beside D[23], and its low bit lands in D[19], immediately above the fixed `%111`. Appendix A prints only D[19:16] and so shows this row as `%p111` — the same field, seen through a narrower window. §13.4 works through why a selector spanning D[22:19] is what makes `base<<17` require a multiple of four.

## 10.2 Operation

On each system clock:

1. NCO phase selects a LUT entry — `LUT[NCO[30:22]]` at the default window size of 512. The size is selectable, and the index bits move with it (§10.3).
2. NCO phase advances: `NCO += frequency`
3. LUT bytes output to DACs (XOR `$80` for unsigned)
4. ADC input multiplied by sine/cosine from LUT
5. Products accumulated in sine/cosine registers

```formula
X3 := LUT.byte[3] ^ $80
X2 := LUT.byte[2] ^ $80
X1 := LUT.byte[1] ^ $80
X0 := LUT.byte[0] ^ $80

sin := LUT.byte[3] (sign-extended)
cos := LUT.byte[2] (sign-extended)
m := bitstream sum, -3 to +3 (±1 per selected ADC pin,
                              halved for 2/4 pins)

sin_acc += sin × m
cos_acc += cos × m
```

The accumulation shown is SINC1's; SINC2 integrates twice (§10.5). The `%dddd` field decides which DAC channels X3–X0 reach (§11.1).

```{=latex}
\DiagDdsGoertzel
```

## 10.3 The LUT Window {#sec-10-3}

§10.2 gave the index as `LUT[NCO[30:22]]`. That is one case of eight. `S` carries three things: `S[19:16]` selects which block pins are **inverted**, `S[15:12]` selects which are **summed** — leave it zero and the analyzer accumulates zero, which §17.1 works through — and `S[11:0]`, the subject of this section, selects **how much** of the lookup RAM the NCO walks, **which part** of it, and **where in that part playback starts** — and the last of those is the field that performs the modulation §17.2 lists among its applications.

The top three bits pick the loop size. The nine bits below them split into region bits `%A` and offset bits `%T`, and the split moves as the loop size changes:

| `S[11:0]` | Loop size | NCO bits | LUT range |
|-----------|-----------|----------|-----------|
| `%000_TTTTTTTTT` | 512 | 30..22 | `%000000000..%111111111` |
| `%001_ATTTTTTTT` | 256 | 30..23 | `%A00000000..%A11111111` |
| `%010_AATTTTTTT` | 128 | 30..24 | `%AA0000000..%AA1111111` |
| `%011_AAATTTTTT` | 64 | 30..25 | `%AAA000000..%AAA111111` |
| `%100_AAAATTTTT` | 32 | 30..26 | `%AAAA00000..%AAAA11111` |
| `%101_AAAAATTTT` | 16 | 30..27 | `%AAAAA0000..%AAAAA1111` |
| `%110_AAAAAATTT` | 8 | 30..28 | `%AAAAAA000..%AAAAAA111` |
| `%111_AAAAAAATT` | 4 | 30..29 | `%AAAAAAA00..%AAAAAAA11` |

Read a row downward and one pattern runs through all eight: each step halves the loop, drops one NCO bit out of the index, and hands the bit it freed to `%A`. The bits are conserved — the LUT address is always nine bits wide, because the lookup RAM is always 512 longs. What changes is how many of those nine the NCO supplies and how many you supply.

**`%A` — which region.** The `%A` bits are the high bits of the address, and they hold still. A loop size of 64 walks 64 consecutive longs, and `%AAA` says which of the eight 64-long regions. So the LUT can hold eight different 64-entry waveforms at once and a command selects one, with no reloading.

**`%T` — where playback starts, and how it moves.** On each clock the lookup RAM is read at the nine-bit location bound by the `%A` bits, with the lower bits being the sum of the `%T` bits and the topmost NCO bits. `%T` is therefore an offset added to the NCO's position within the window: one step of `%T` shifts playback by one entry, and the `%A` bits bound the result, so the offset moves within the window rather than out of it.

Because `S` is a command operand, each streamer command carries its own `%T`. Two commands over the same waveform with different `%T` values play it from different phases — which is what "shift or modulate the phase of playback" means in practice, and why RF modulation needs this field and not just the default.

::: caution
**512 is the default, not a requirement.** A loop size of 512 (`S[11:9] = %000`) leaves all nine index bits to the NCO and no `%A` bits at all, so the window is the whole LUT and there is nothing to position. Every smaller size trades NCO index bits for placement. Code written as though 512 were mandatory still works — it is simply using one of the eight settings.
:::

## 10.4 LUT Setup {#sec-10-4}

A full-window table holds 512 entries of signed sine/cosine values. A smaller loop size needs only as many entries as its window (§10.3), placed in the region its `%A` bits select.

This loop builds the full table in the LUT of the cog that runs it. That must be a cog of its own: the table fills the whole LUT, and in a cog running Spin2 it would overwrite the interpreter (§5.1).

**Pattern** — supply the `AMPL` constant, 127 for SINC1 or 10 for SINC2, and the `angle`, `sine`, `cosine` and `entry` registers.

```pasm2
' Build a 512-entry sine/cosine table directly in the LUT
                mov     angle, #$1FF         ' count 511 down to 0
build           shl     angle, #32-9         ' index -> top nine bits
                qrotate #AMPL, angle         ' rotate (AMPL, 0) by angle
                shr     angle, #32-9         ' back to an index
                getqy   sine
                getqx   cosine
                mov     entry, sine
                and     entry, #$FF          ' byte 0: optional DAC output
                                             ' byte 1: unused, zero
                setbyte entry, cosine, #2    ' byte 2: cosine for Goertzel
                setbyte entry, sine, #3      ' byte 3: sine for Goertzel
                wrlut   entry, angle
                djnf    angle, #build
```

## 10.5 SINC1 vs SINC2 {#sec-10-5}

| Characteristic | SINC1 | SINC2 |
|---------------|-------|-------|
| Accumulation | Direct | Double integration |
| Q factor | Lower | Higher |
| Selectivity | Broader | Sharper |
| Max amplitude | ±127 (full signed byte) | ±10 (prevents overflow) |

::: caution
**SINC2 double-integrates, so its accumulators grow far faster than SINC1's.** Scale the LUT waveform amplitude to about ±10 (the value the Goertzel example in the *Parallax Propeller 2 Documentation v35 - Rev B/C* uses for SINC2) to prevent accumulator overflow.

**A SINC2 result is the difference between two successive readings.** `GETXACC` clears only the second of the two integrators, so one reading alone still carries what came before it. Subtract the previous cosine and sine readings from the new ones, then convert the differences to a magnitude.
:::

::: caution
**SINC2 requires a *constant* iteration count per Goertzel cycle — a silicon limitation reported by the P2's designer.** SINC2's double integration is only correct when every Goertzel cycle integrates the same number of streamer iterations. If the NCO frequency word (`SETXFRQ`'s D) makes one NCO cycle span a non-power-of-two number of system clocks, the iteration count varies by ±1 clock from cycle to cycle; GETXACC then captures an accumulator that is off by one integration, corrupting the current sample **and the following one** before it self-corrects. The symptom is periodic noise in the output. (Chip Gracey, the P2's designer, reported this constraint on 2024-12-16; it is stated in the *Parallax Propeller 2 Documentation*, in its note of that date on Goertzel SINC2 mode.)

Three ways to avoid it, most robust first:

1. **Run at a system clock that makes the iteration count a power of two.** To listen at 1 MHz, run the sysclock at 256 MHz rather than 250 MHz, so every Goertzel cycle is exactly 256 clocks — constant by construction. (A *constant* count is the true requirement; a power of two is simply the practical way to guarantee it.)
2. **Use SINC1 instead.** With single integration, a cycle one clock longer or shorter changes its own sample by one term and leaves the samples on either side alone.
3. **If you must use SINC2 with a non-power-of-two rate, start each measurement with XZERO (not XCONT).** Measured on P2 silicon, a corrupted pair occurs at every change of window length and never otherwise; started with XZERO, each measurement held one window length and gave clean samples at 10.24 µs, 100 µs and 25 ms windows.
:::

## 10.6 Reading Results {#sec-10-6}

`GETXACC` returns the cosine accumulator in `D`, and the sine half arrives in the **next instruction's `S` operand** — which is what the `0-0` placeholder below receives. [Rev C]{.silicon-note topic="GETXACC clears only during a Goertzel burst"} The read clears the accumulators only while a Goertzel command is running; with the streamer idle it returns the running total and clears nothing, so a second idle read returns the same numbers. §17.1 works the consequence through.

**Pattern** — supply the `cos_result`, `sin_result`, `magnitude` and `phase` registers.

```pasm2
        getxacc cos_result          ' Cosine accumulator → D
        mov     sin_result, 0-0     ' Sine accumulator → next S

        qvector cos_result, sin_result
        getqx   magnitude
        getqy   phase
```

## 10.7 Frequency Calculation

To detect frequency F at clock rate CLK:

```formula
frequency = $8000_0000 × F / CLK
```

::: hardware
**The Goertzel NCO uses the same SETXFRQ scaling as every streamer mode** — the multiplier is `$8000_0000` (2³¹), because the NCO masks its MSB each clock. Resolution is `clock_frequency / 2^31`, about 0.12 Hz at 250 MHz.
:::

# Part III: Configuration Reference

These chapters cover the choices that apply across modes — where data goes among the DAC channels, which pins are driven, how commands are named, and how your code stays in step with the streamer.

# Chapter 11: DAC Channel Configuration {#ch-11}

Many modes send data to the DAC channels, but none of them say *which* channels, or *how*. That is this chapter's job. The %dddd routing field is the knob from Chapter 1's stereo example: it decides how the streamer's data spreads across the four 8-bit DAC channels — one channel, a stereo pair, a differential pair, or all four independently. The same data becomes mono, stereo, or four-channel purely by changing this field.

## 11.0 Getting a DAC Channel Onto a Pin {#sec-11-0}

The routing field decides which of the four cog DAC channels the streamer's data lands on. It does not put any of them on a pin. That is a separate step, taken on the pin rather than in the command, and every DAC example in this book assumes it has been done.

The requirement is stated plainly by the hardware documentation: to bring the data out as a voltage on a pin, that pin must be set to DAC mode with the COGID embedded, via `WRPIN`, and `DIR` must be set high. Three things, and all three are needed:

- **DAC mode** — `WRPIN` with a DAC pin-mode constant, which also fixes the drive impedance and full-scale voltage. Four are available: `P_DAC_990R_3V` (990 Ω, 3.3 V peak), `P_DAC_600R_2V` (600 Ω, 2.0 V), `P_DAC_124R_3V` (123.75 Ω, 3.3 V), and `P_DAC_75R_2V` (75 Ω, 2.0 V). Pick for the load being driven.
- **The COGID**, in `M[3:0]` — which cog's DAC channels this pin listens to. Cogs each have their own set of four.
- **`DIRH`** on the pin. Until DIR is high, the pin does not drive.

**Which of the four channels a pin takes is decided by the pin, not by the command.** A pin's low two bits select its channel — pin %xxxx00 takes DAC0, %xxxx01 takes DAC1, and so on. §11.2 gives the mapping. This is why `M[3:0]` has room for a cog number: the channel is already chosen by the time the mode word is read.

**Two arrangements, and the same constant inverts between them.** The `%TT` field in the pin's mode word decides where the DAC's value comes from, and DAC mode gives it two meanings that are opposites:

| `%TT` | Source of the DAC value | Constant |
|-------|-------------------------|----------|
| `%00` | the pin's **own level field**, `M[7:0]`, written by `WRPIN` | *(none — this is the default)* |
| `%01` | a **cog DAC channel**, which is what `SETDACS` and the streamer write | `P_CHANNEL` |

A streamer-driven DAC is always the second case: the streamer writes cog DAC channels, so the pin must be listening to one. A level-driven DAC is the first case, and adding `P_CHANNEL` to it **kills its output** — it points the pin at a channel instead of at the level you just wrote. Same constant, opposite effect, decided by who supplies the value. (`P_CHANNEL`, `P_OE` and `P_TT_01` are one bit-field value under three names; §13.4 explains why they must be combined with `|` and never `+`.)

```pasm2
CON   DAC_PIN = 8            ' low bits %00, so this pin takes DAC0

DAT             org
                cogid   cogn                      ' this cog, 0..7
                setnib  dacmode, cogn, #2         ' COGID -> M[3:0]
                wrpin   dacmode, #DAC_PIN         ' DAC mode + cog source
                dirh    #DAC_PIN                  ' the pin now drives
                jmp     #$                        ' your program goes here

dacmode         long    P_DAC_124R_3V | P_CHANNEL
cogn            res     1
```

`SETNIB` writes nibble 2 of the mode word, which is `M[3:0]` — the `WRPIN` operand is laid out as `%AAAA_BBBB_FFF_MMMMMMMMMMMMM_TT_SSSSS_0`, so the M field's low nibble sits at bits 11..8.

**What the channel holds when the streamer is not driving it.** `SETDACS` sets the background value of all four channels at once — it writes bytes 3, 2, 1 and 0 of its operand to DAC3, DAC2, DAC1 and DAC0. Those values are output continuously, *except* while the streamer or the colorspace converter overrides them. That is exactly what the `--` entries in §11.1's routing table mean: a channel the streamer does not override keeps emitting its `SETDACS` value. A routing choice such as `X_DACS_X_X_1_0`, which drives only DAC1 and DAC0, leaves DAC3 and DAC2 sitting at whatever `SETDACS` last put there — silence if you set it, and whatever was left over if you did not.

```pasm2
                setdacs ##$80_80_80_80            ' all four channels to
                                                  ' mid-scale: the rest
                                                  ' level for a signed
                                                  ' waveform (see 10.2)
```

::: hardware
**Digital pin output needs less of this — not none of it.** Ordinary pin output through `X_PINS_ON` requires no `WRPIN`: no DAC mode, no COGID, no channel. The mode configuration above is for **DAC** output only, and adding it to a digital-output example is a different mistake, not a safer one.

**What digital output still needs is DIR high and `OUT` low.** `DRVL` sets both. `X_PINS_ON` enables the streamer's contribution to the pin's output *state* — the same signal `OUT` supplies — and `DIR` remains what enables the pin to drive at all. Until DIR is high, the pin does not drive, exactly as in the list above. A streamer command aimed at a pin whose DIR is low runs to completion and changes nothing: the count decrements, `WAITXFI` returns, and the pin never moves. On the bench that reads as a pin holding whatever charge it had, which looks like noise rather than like a missing step. `OUT` matters because the streamer's data is OR'd with it: a pin whose `OUT` is high stays high whatever the streamer sends.
:::

## 11.1 DAC Routing Table {#sec-11-1}

| %dddd | DAC3 | DAC2 | DAC1 | DAC0 | Symbol |
|-------|------|------|------|------|--------|
| `%0000` | -- | -- | -- | -- | `X_DACS_OFF` |
| `%0001` | X0 | X0 | X0 | X0 | `X_DACS_0_0_0_0` |
| `%0010` | -- | -- | X0 | X0 | `X_DACS_X_X_0_0` |
| `%0011` | X0 | X0 | -- | -- | `X_DACS_0_0_X_X` |
| `%0100` | -- | -- | -- | X0 | `X_DACS_X_X_X_0` |
| `%0101` | -- | -- | X0 | -- | `X_DACS_X_X_0_X` |
| `%0110` | -- | X0 | -- | -- | `X_DACS_X_0_X_X` |
| `%0111` | X0 | -- | -- | -- | `X_DACS_0_X_X_X` |
| `%1000` | !X0 | X0 | !X0 | X0 | `X_DACS_0N0_0N0` |
| `%1001` | -- | -- | !X0 | X0 | `X_DACS_X_X_0N0` |
| `%1010` | !X0 | X0 | -- | -- | `X_DACS_0N0_X_X` |
| `%1011` | X1 | X0 | X1 | X0 | `X_DACS_1_0_1_0` |
| `%1100` | -- | -- | X1 | X0 | `X_DACS_X_X_1_0` |
| `%1101` | X1 | X0 | -- | -- | `X_DACS_1_0_X_X` |
| `%1110` | !X1 | X1 | !X0 | X0 | `X_DACS_1N1_0N0` |
| `%1111` | X3 | X2 | X1 | X0 | `X_DACS_3_2_1_0` |

**Legend:**

- `--` = No override — the channel keeps emitting its `SETDACS` background value (§11.0)
- `!` = One's complement (inverted)
- `X0`-`X3` = streamer data channels

Every routing choice here still needs the pin-side setup of §11.0 before any of it reaches a voltage.

## 11.2 DAC Pin Mapping {#sec-11-2}

DAC channels drive pins based on the pin's two LSBs:

| DAC Channel | Pin Pattern | Example Pins |
|-------------|-------------|--------------|
| DAC0 | `%xxxx00` | 0, 4, 8, 12, 16... |
| DAC1 | `%xxxx01` | 1, 5, 9, 13, 17... |
| DAC2 | `%xxxx10` | 2, 6, 10, 14, 18... |
| DAC3 | `%xxxx11` | 3, 7, 11, 15, 19... |

::: hardware
**Each DAC channel can only drive pins matching its channel number in the two LSBs.** This is a silicon constraint, not a configuration option.
:::

## 11.3 Common DAC Configurations

These are mode words, not programs: each shows the routing choice for one arrangement. The pins they drive must be configured per §11.0 first, and `SETDACS` decides what any channel the routing leaves at `--` emits.

None of them names a pin, because a DAC pin picks its channel by its own number (§11.2). All of them use `X_PINS_OFF`: with `X_PINS_ON` the same data would also go out as digital levels on the command's pins.

**Mono Audio (single channel).** **Pattern** — supply `count`.
```spin2
mode := X_RFBYTE_8P_1DAC8 | X_DACS_0_0_0_0 | X_PINS_OFF | count
```

```{=latex}
\needspace{7\baselineskip}
```

**Stereo Audio (two channels).** **Pattern** — supply `count`. DAC3 and DAC2 are left at their `SETDACS` values.
```spin2
mode := X_RFWORD_16P_2DAC8 | X_DACS_X_X_1_0 | X_PINS_OFF | count
```

**Differential Output (noise rejection).** **Pattern** — supply `count`. Both pins of the pair need §11.0 setup, and their low two bits must select DAC1 and DAC0.
```spin2
mode := X_RFBYTE_8P_1DAC8 | X_DACS_X_X_0N0 | X_PINS_OFF | count
```

**Four Independent Channels.** **Pattern** — supply `count`. All four pins need §11.0 setup.
```spin2
mode := X_RFLONG_32P_4DAC8 | X_DACS_3_2_1_0 | X_PINS_OFF | count
```

# Chapter 12: Pin Selection and Control {#ch-12}

A streamer command also has to say *which* pins it drives or samples, and that is less obvious than it sounds: the P2 has 64 pins, but a command addresses them 32 at a time, through a window you choose. This chapter covers how to aim the streamer at the right pins, how to enable output, and a few smaller controls such as bit ordering.

## 12.0 Reading a Pin Field {#sec-12-0}

Two rules govern every pin field in this chapter. Both are easier to state here, once, than to rediscover per mode.

**Streamer command fields are positional and mode-specific.** A field that exists in one mode is fixed or absent in another, so an idiom carried across modes is not portable — it does not fail loudly, it selects something else. Chapter 4 gives the layout; Appendix A gives the per-mode templates. §9.2 works through a case where writing a pin number into a mode that has no pin field silently changed the transfer size.

**The `pin<<17` idiom, and why it works.** The pin-group field sits at `D[22:20]` and selects the window in 8-pin increments; the bits below it, `D[19:17]`, resolve the pin within that window for transfers of fewer than eight pins. A single shift therefore splits a pin number across both fields: `pin<<17` puts `pin>>3` into the group field and `pin&7` into the sub-pin field, which is exactly the decomposition the two fields expect. That is why the idiom appears throughout this book with a plain pin number.

::: caution
**The shift is arithmetic, not a pin-field operator.** `pin<<17` is correct only when the low bits it lands in are pin bits *for that mode*. In the 2-pin and 4-pin modes some of `D[19:17]` are DAC-configuration bits rather than pin bits (§12.2 gives the split per pin count), and in DDS/Goertzel the field is `D[22:19]` holding a four-pin block number — where `base<<17` sets that field correctly only when `base` is a multiple of four (§13.4). Check the field before reusing the shift.

**At eight pins and wider, `D[19:17]` holds no pin bits at all**, so the operand must be a **multiple of 8** — a window base, not an arbitrary pin. An unaligned value there does not merely land on the wrong pins. Its low three bits fall into the mode's own `D[19:16]` template, and because the idiom composes with `+`, they *carry*: a 640-pixel `X_IMM_4X8_1DAC8` written with `pin = 20` assembles to a **different mode** (`X_IMM_4X8_4DAC2`) driving a **different window** (pins 31..24, not 23..16). Nothing warns you — both forms are legal arithmetic and both compile.

**The alignment rule, in full.** The base must be a multiple of the mode's pin width: **any pin** for the 1-pin modes, an **even** pin for 2-pin, a multiple of **4** for 4-pin, and a multiple of **8** for 8-pin and wider. DDS/Goertzel is the separate case above — a four-pin block number in `D[22:19]`, so a multiple of four.

**Compose with `|`, and only after checking the alignment.** The two operators fail differently, and neither one rescues a base that is misaligned:

| | What an unaligned base does |
|---|---|
| `+` | **adds** into `D[19:16]` and can **carry** into `D[22:20]` — a different mode, sometimes at a different pin group |
| \| | cannot carry out of the field, but **sets** the stray bits in D[19:17]. Where the template already has them set, the base silently vanishes and the transfer runs at the aligned address. Where it does not, the mode changes: an odd base turns `X_RFBYTE_2P_2DAC1` into `X_RFBYTE_2P_1DAC2` |

So `|` is the *safer* operator and not a safe one: it keeps the damage out of the pin group and still allows a wrong mode. Check the alignment first; then compose with `|`.
:::

## 12.1 Pin Group Selection {#sec-12-1}

The %ppp field in D[22:20] selects the 32-pin window the streamer drives or samples. The window's **base pin is `%ppp * 8`**, and it always spans **32 consecutive pins** from there — wrapping past pin 63 back to pin 0 once the base climbs high enough.

| %ppp | Base | Pin Range (always 32 pins) | Window |
|------|------|----------------------------|--------|
| `%000` | 0 | 31..0 | low pins |
| `%001` | 8 | 39..8 | shifted up 8 |
| `%010` | 16 | 47..16 | middle |
| `%011` | 24 | 55..24 | shifted up 24 |
| `%100` | 32 | 63..32 | high pins |
| `%101` | 40 | 63..40, 7..0 | wrap (24 + 8) |
| `%110` | 48 | 63..48, 15..0 | wrap (16 + 16) |
| `%111` | 56 | 63..56, 23..0 | wrap (8 + 24) |

The **wrap-around groups (%101–%111)** place a 32-pin window that straddles the top and bottom of the pin field — useful when the pins for one function sit at both ends of the chip (for example a peripheral wired across 63..40 and 7..0).

::: caution
**A wrap-around range is still 32 pins, not fewer.** "`63..40, 7..0`" reads as two fragments but means pins 63 down to 40 (24 pins) *plus* 7 down to 0 (8 pins) = **32 total**. Don't mistake the split notation for a smaller window.
:::

## 12.2 Sub-Pin Selection {#sec-12-2}

Within the 32-pin window chosen by the group field (§12.1), the D[19:17] region refines *which* pins a fewer-than-8-pin transfer uses. It is **not** a uniform 3-bit selector across all pin counts: as the pin count rises, fewer of these bits are pin-select bits and the freed low bits become **DAC-configuration** bits (which DACs the block feeds). The pin offset is relative to the window base.

**1-Pin modes** — all three bits (D[19:17]) select the pin offset (0–7):

| D[19:17] | Pin offset |
|----------|-----------|
| `%000` | Pin 0 |
| `%001` | Pin 1 |
| `%010` | Pin 2 |
| `%011` | Pin 3 |
| `%100` | Pin 4 |
| `%101` | Pin 5 |
| `%110` | Pin 6 |
| `%111` | Pin 7 |

**2-Pin modes** — only D[19:18] select the pin pair; **D[17] is part of the mode template**, not a pin bit — it is what distinguishes `X_RFBYTE_2P_2DAC1` from `X_RFBYTE_2P_1DAC2`, so writing into it selects a different mode:

| D[19:18] | Pin pair |
|----------|----------|
| `%00` | Pins 1..0 |
| `%01` | Pins 3..2 |
| `%10` | Pins 5..4 |
| `%11` | Pins 7..6 |

```{=latex}
\needspace{9\baselineskip}
```

**4-Pin modes** — only D[19] selects the pin group; **D[18:17] are mode-template bits** (4DAC1 / 2DAC2 / 1DAC4), not pin bits — writing into them selects a different mode:

| D[19] | Pin group |
|-------|-----------|
| `%0` | Pins 3..0 |
| `%1` | Pins 7..4 |

::: hardware
**Reach higher pins with the group field, not the sub-pin field.** Sub-pin selection only refines within the low pins of the window — it does not scan across all 32. To place a transfer on higher pins, move the 32-pin window with the group field `%ppp` in D[22:20] (§12.1).
:::

## 12.3 Enable Control {#sec-12-3}

**Output Modes.** D[23] must be 1 to drive pins. **Pattern** — supply `pin` and `count`.

```spin2
' Pin output enabled
mode := X_RFBYTE_8P_1DAC8 | X_PINS_ON | (pin<<17) | count

' Pin output disabled (DACs only)
mode := X_RFBYTE_8P_1DAC8 | X_PINS_OFF | (pin<<17) | count
```

**Input Modes.** D[23] must be 1 to write to hub. **Pattern** — supply `pin` and `count`.

```spin2
' Samples are written to hub (after WRFAST)
mode := X_32P_4DAC8_WFLONG | X_WRITE_ON | (pin<<17) | count

' No hub writes (DACs only)
mode := X_32P_4DAC8_WFLONG | X_WRITE_OFF | (pin<<17) | count
```

## 12.4 Alternate Bit Order {#sec-12-4}

The %a bit in D[16] sets the order in which the 1-, 2- or 4-bit values within each byte are taken:

| D[16] | Order within each byte | Symbol |
|-------|------------------------|--------|
| 0 | bottom first (default) | `X_ALT_OFF` |
| 1 | top first | `X_ALT_ON` |

The bytes themselves stay in order.

::: tip
Use `X_ALT_ON` in the 1-bit modes for SPI protocols that transmit MSB first.
:::

::: caution
**`X_ALT_ON` belongs only in a mode whose template has an `a` bit** ([Appendix A](#app-a)): the 1-, 2- and 4-pin modes, and the 1-, 2- and 4-bit RFLONG → LUT modes. It sets D[16] whatever that bit means elsewhere. In the immediate → LUT modes it moves the LUT base. In a wider mode it can select another mode: `X_8P_1DAC8_WFBYTE | X_ALT_ON` is `X_16P_4DAC4_WFWORD`, which writes twice the data and can overrun the buffer.

Join it with `|`, never `+`. To reorder a wider capture, use `REV` or `MOVBYTS` on the data afterwards.
:::

# Chapter 13: Programming Constants

You rarely build a command word bit by bit. Instead you OR together named constants, such as `X_RFWORD_RGB16`, `X_PINS_ON` and `X_DACS_3_2_1_0`, and the compiler assembles the value for you. This chapter covers the most-used symbols and shows how they compose; [Appendix A](#app-a) and [Appendix B](#app-b) carry the complete set. Skim it once to learn the naming pattern; after that the names read almost like sentences.

## 13.1 Mode Symbols {#sec-13-1}

**Immediate → LUT → Pins/DACs:**

| Symbol | Value | Description |
|--------|-------|-------------|
| `X_IMM_32X1_LUT` | `%0000 << 28` | 32×1-bit → LUT |
| `X_IMM_16X2_LUT` | `%0001 << 28` | 16×2-bit → LUT |
| `X_IMM_8X4_LUT` | `%0010 << 28` | 8×4-bit → LUT |
| `X_IMM_4X8_LUT` | `%0011 << 28` | 4×8-bit → LUT |

**Immediate → Pins/DACs:**

| Symbol | Value | Description |
|--------|-------|-------------|
| `X_IMM_32X1_1DAC1` | `%0100 << 28` | 32×1-bit → 1 pin, 1 DAC ch × 1 bit |
| `X_IMM_16X2_2DAC1` | `%0101 << 28` | 16×2-bit → 2 pins, 2 DAC ch × 1 bit |
| `X_IMM_16X2_1DAC2` | `%0101 << 28 + 2<<16` | 16×2-bit → 2 pins, 1 DAC ch × 2 bits |
| `X_IMM_8X4_4DAC1` | `%0110 << 28` | 8×4-bit → 4 pins, 4 DAC ch × 1 bit |
| `X_IMM_8X4_2DAC2` | `%0110 << 28 + 2<<16` | 8×4-bit → 4 pins, 2 DAC ch × 2 bits |
| `X_IMM_8X4_1DAC4` | `%0110 << 28 + 4<<16` | 8×4-bit → 4 pins, 1 DAC ch × 4 bits |

**RDFAST → Pins/DACs:**

| Symbol | Value | Description |
|--------|-------|-------------|
| `X_RFBYTE_1P_1DAC1` | `%1000 << 28` | RFBYTE, 1-pin |
| `X_RFBYTE_2P_2DAC1` | `%1001 << 28` | RFBYTE, 2-pin |
| `X_RFBYTE_4P_4DAC1` | `%1010 << 28` | RFBYTE, 4-pin |
| `X_RFBYTE_8P_1DAC8` | `%1010 << 28 + $E<<16` | RFBYTE, 8-pin |
| `X_RFWORD_16P_4DAC4` | `%1010 << 28 + $F<<16` | RFWORD, 16-pin |
| `X_RFWORD_16P_2DAC8` | `%1011 << 28` | RFWORD, 16-pin |
| `X_RFLONG_32P_4DAC8` | `%1011 << 28 + 1<<16` | RFLONG, 32-pin |

**RDFAST → RGB:**

| Symbol | Value | Description |
|--------|-------|-------------|
| `X_RFBYTE_LUMA8` | `%1011 << 28 + 2<<16` | Color from S, luma 8 |
| `X_RFBYTE_RGBI8` | `%1011 << 28 + 3<<16` | Color 3 + luma 5 |
| `X_RFBYTE_RGB8` | `%1011 << 28 + 4<<16` | RGB 3:3:2 |
| `X_RFWORD_RGB16` | `%1011 << 28 + 5<<16` | RGB 5:6:5 |
| `X_RFLONG_RGB24` | `%1011 << 28 + 6<<16` | RGB 8:8:8 |

**DDS/Goertzel:**

| Symbol | Value | Description |
|--------|-------|-------------|
| `X_DDS_GOERTZEL_SINC1` | `$F007_0000` | SINC1 filter |
| `X_DDS_GOERTZEL_SINC2` | `$F087_0000` | SINC2 (D[23]=1) |

## 13.2 Control Symbols

| Symbol | Value | Effect |
|--------|-------|--------|
| `X_PINS_OFF` | `%0 << 23` | Disable pin output |
| `X_PINS_ON` | `%1 << 23` | Enable pin output |
| `X_WRITE_OFF` | `%0 << 23` | No hub writes |
| `X_WRITE_ON` | `%1 << 23` | Write samples to hub, after **WRFAST** |
| `X_ALT_OFF` | `%0 << 16` | Bottom-first within each byte |
| `X_ALT_ON` | `%1 << 16` | Top-first within each byte (§12.4) |

`X_PINS_ON` and `X_WRITE_ON` are the **same bit**. D[23] is one enable whose meaning follows the mode — pin output in the output modes, hub writes in the capture modes — so they are not two independent controls, and setting "both" sets one bit once.

## 13.3 DAC Symbols {#sec-13-3}

| Symbol | Value | Configuration |
|--------|-------|---------------|
| `X_DACS_OFF` | `%0000 << 24` | No DAC output |
| `X_DACS_0_0_0_0` | `%0001 << 24` | X0 on all channels |
| `X_DACS_X_X_0_0` | `%0010 << 24` | X0 on channels 0,1 |
| `X_DACS_0_0_X_X` | `%0011 << 24` | X0 on channels 2,3 |
| `X_DACS_X_X_X_0` | `%0100 << 24` | X0 on channel 0 |
| `X_DACS_X_X_0_X` | `%0101 << 24` | X0 on channel 1 |
| `X_DACS_X_0_X_X` | `%0110 << 24` | X0 on channel 2 |
| `X_DACS_0_X_X_X` | `%0111 << 24` | X0 on channel 3 |
| `X_DACS_0N0_0N0` | `%1000 << 24` | Differential pairs |
| `X_DACS_X_X_0N0` | `%1001 << 24` | Diff on 0,1 |
| `X_DACS_0N0_X_X` | `%1010 << 24` | Diff on 2,3 |
| `X_DACS_1_0_1_0` | `%1011 << 24` | Stereo pairs |
| `X_DACS_X_X_1_0` | `%1100 << 24` | Stereo on 0,1 |
| `X_DACS_1_0_X_X` | `%1101 << 24` | Stereo on 2,3 |
| `X_DACS_1N1_0N0` | `%1110 << 24` | Differential stereo |
| `X_DACS_3_2_1_0` | `%1111 << 24` | All 4 independent |

## 13.4 Symbol Composition {#sec-13-4}

Build complete commands by combining symbols. **Pattern** — supply `spi_pin`, `adc_base` and `cycles`.

```spin2
' VGA 640-pixel visible line, on the DAC channels only
mode := X_RFWORD_RGB16 | X_DACS_3_2_1_0 | 640

' SPI byte output (MSB first)
mode := X_IMM_32X1_1DAC1 | X_PINS_ON | X_ALT_ON | spi_pin<<17 | 8

' Goertzel — adc_base is a FOUR-PIN BLOCK, must be a multiple of 4
mode := X_DDS_GOERTZEL_SINC1 | X_DACS_0N0_0N0 + adc_base<<17 + cycles
```

In that last line `adc_base<<17` is shorthand for the block field `D[22:19]`, and it is only correct because `(adc_base>>2)<<19` equals `adc_base<<17` **exactly when `adc_base` is a multiple of four**. The field names a block of four pins, not a pin — §17.1 works through what that means for the input. This is the DDS/Goertzel case of the shift rule in §12.0: the same `<<17` reaches a different field here, so the alignment it needs is different too.

### Combine pin-mode constants with `|`, never `+`

The `P_*` constants that configure a pin through `WRPIN` are **bit fields positioned inside the mode word**, not additive flags. Constants drawn from the same "pick one" group occupy the **same bits**, so `+` carries out of the field and lands in a neighbouring mode, while `|` sets the field and is idempotent. There is no assembler error and no warning — the pin simply does something else.

The clearest case is the `%TT` field at bits 7:6, because three of its names look like three separate features:

**Fragment** — the composition alone; supply the `mode` variable that receives the word.

```spin2
' Correct — the field is set to %01 and stays there
mode := P_CHANNEL | P_OE          ' %01 = P_TT_01
```

```antipattern
' Wrong — the carry lands in the next mode up
mode := P_CHANNEL + P_OE          ' %10 = P_BITDAC
```

`P_TT_01`, `P_OE` and `P_CHANNEL` are **one bit-field value** (`$40`, `%01`) under three context names — not three features, and not additive. Each name reads correctly in its own context: `P_OE` where a smart pin's output is being enabled, `P_CHANNEL` where a non-smart-pin DAC's source is being selected, `P_TT_01` for the raw field value. A reader who meets all three in the symbol list will assume three independent capabilities; there is one bit.

The failure is silent and total. Measured on P2 silicon, the `|` form drove a cog DAC at 6,737 ADC counts while the `+` form read 1,407 — indistinguishable from no drive at all.

Numeric fields are a separate matter. `adc_base<<17` and `cycles` above are values shifted into their own positions in the streamer command word, so `+` and `|` agree — provided the field exists in the mode being built and the value fits it. Chapter 4 gives the command word's field layout, which varies by mode.

# Chapter 14: Events and Synchronization {#ch-14}

Because the streamer runs on its own, your code needs a way to ask *where it is up to* — has it taken the queued command, has it finished, did the NCO just roll over? The streamer raises events for exactly these moments, and this chapter shows how to poll them, wait on them, or branch on them. Getting this right is how you chain commands seamlessly and keep video and audio free of glitches.

## 14.1 Streamer Events

| Event # | Symbol | Trigger Condition |
|---------|--------|-------------------|
| 10 | `EVENT_XMT` | Streamer took an **XCONT** or **XZERO** command |
| 11 | `EVENT_XFI` | Streamer finished (no pending command) |
| 12 | `EVENT_XRO` | NCO rollover occurred |
| 13 | `EVENT_XRL` | LUT address $1FF read |

## 14.2 Event Instructions {#sec-14-2}

**Polling (non-blocking):**

| Instruction | Effect |
|-------------|--------|
| `POLLXMT WC` | C = 1 if a queued command was taken |
| `POLLXFI WC` | C = 1 if finished |
| `POLLXRO WC` | C = 1 if NCO rolled over |
| `POLLXRL WC` | C = 1 if LUT $1FF read |

**Waiting (blocking):**

| Instruction | Effect |
|-------------|--------|
| `WAITXMT` | Wait until a queued command is taken |
| `WAITXFI` | Wait until finished |
| `WAITXRO` | Wait until NCO rollover |
| `WAITXRL` | Wait until LUT $1FF read |

::: caution
**A wait for an event that never comes stops the cog.** Four cases never bring the event, or cannot be relied on to:

- `WAITXMT` after a lone **XINIT**, or on an idle streamer. Give an **XCONT** or **XZERO** first: its being taken is what sets this event.
- `WAITXFI` behind a perpetual command (count `$FFFF`) with nothing queued. That command does not finish.
- `WAITXFI` after **XSTOP**, or after any **XINIT** with a count of 0.
- `WAITXRO` on an idle streamer. The NCO advances only while a command runs.

For a timeout, put **SETQ** right before the wait, holding the CT value at which to give up. With `WC`, C = 1 then means the time ran out first.
:::

**Conditional Jumps:**

| Instruction | Condition |
|-------------|-----------|
| `JXMT label` | Jump if a queued command was taken |
| `JNXMT label` | Jump if not taken |
| `JXFI label` | Jump if finished |
| `JNXFI label` | Jump if not finished |
| `JXRO label` | Jump if rollover |
| `JNXRO label` | Jump if no rollover |
| `JXRL label` | Jump if LUT $1FF |
| `JNXRL label` | Jump if not LUT $1FF |

## 14.3 Event Clearing

The three streamer-command events — **EVENT_XMT** (10), **EVENT_XFI** (11), and **EVENT_XRO** (12) — clear automatically on:

- **XINIT**, **XCONT**, **XZERO** execution (these instructions re-arm the events)
- **POLL**, **WAIT**, or **J** instruction execution for that event

**EVENT_XRL** (13, LUT address $1FF read) is the exception: it is **not** re-armed by **XINIT**, **XCONT**, or **XZERO**. It clears only on cog start or on its own poll/wait/jump (POLLXRL/WAITXRL/JXRL/JNXRL).

## 14.4 Synchronization Patterns

**Wait for completion.** **Pattern** — supply `mode` and `data`.
```pasm2
        xinit   mode, data
        waitxfi                     ' Block until done
```

**Chain commands without gaps.** **Pattern** — supply the three `mode` and `data` pairs.
```pasm2
        xinit   mode1, data1        ' Start first command
        xcont   mode2, data2        ' Queue second command
        xcont   mode3, data3        ' Queue third command
        waitxfi                     ' Wait for all to finish
```

**Video line timing.** **Pattern** — supply the four interval mode words and `sync_data`; §15.1 works this loop through completely.
```pasm2
line    xzero   m_sync, sync_data   ' Sync pulse (phase zeroed)
        xcont   m_back, #0          ' Back porch
        xcont   m_visible, #0       ' Visible pixels
        xcont   m_front, #0         ' Front porch
        jmp     #line
```

::: tip
Use **XZERO** at line start to prevent phase accumulation errors over many lines.
:::

## 14.5 Debugging Streamer Code {#sec-14-5}

Compiling with `-d` puts the P2's **highest-priority interrupt** inside your streaming cog, and by
default it does so in *every* cog: `DEBUG_COGS` defaults to `%1111_1111`. The streamer itself keeps
running through that interrupt. The code beside it does not. A `DEBUG` statement holds its cog while
the message goes out, so a `GETXACC` meant for the end of a burst runs long after it.

The symptom is wrong numbers, not a stopped program. In our own Goertzel measurements the
accumulators read between 1,000,000 and 7,000,000, where the true values were in the hundreds —
numbers large enough, stable enough, and plausible enough to be believed.

The fix has two parts. Execute no `DEBUG` between starting a measurement and reading its result: store
the result, and report it afterwards. And leave the measuring cog out of the mask, with one `CON` line
that enables debug only in the cog that reports.

```spin2
CON
  DEBUG_COGS = %0000_0001    ' debug in cog 0 only; stream in another
```

Digital and DAC output is safer: it comes out the same in a debug-enabled cog, as long as no `DEBUG`
runs while it does. The general rule reaches past the streamer: **measure in a cog the debugger is not
interrupting.** If adding DEBUG changes your numbers, the DEBUG is part of the measurement.

# Part IV: Applications

Here the modes come together into the things people actually build: video, high-speed serial, signal processing, and the patterns that combine them.

# Chapter 15: Video Output {#ch-15}

Part IV puts the pieces together into real applications, beginning with the streamer's signature use: video. This chapter walks through generating VGA, HDMI, and composite signals — combining the RGB modes of Chapter 7, the NCO timing of Chapter 3, and the sync discipline that keeps a picture stable. The encoding differs by standard, but the shape is always the same: stream a framebuffer, on the beat, line after line. Composite video also depends on a piece of hardware no earlier chapter has needed — the cog's colorspace converter — and HDMI is switched on through the same mode register, so §15.0 covers both first.

## 15.0 The Colorspace Converter {#sec-15-0}

Composite video is produced by hardware the earlier chapters have not described. Each cog has a **colorspace converter**: a pipeline between that cog's four DAC channels and its pins, performing a matrix transformation and a modulation on every clock. Composite uses both. VGA as §15.1 streams it uses the converter for two things: to make a full-swing horizontal sync, and to bring red, green and blue down to the level a monitor expects. HDMI reaches this same mode register for an unrelated purpose (§15.2). The *Parallax Propeller 2 Documentation* describes the converter as intended for baseband video modulation, and usable as a general-purpose RF modulator.

The converter transforms **DAC channels**, not the streamer's pin data. Whatever arrives at DAC3, DAC2 and DAC1 is what it works on — those three are intended to serve as **R, G and B** — while DAC0 is the fourth input and carries control rather than color. Whenever the converter is in use there is a **group delay of five clocks** from DAC-channel input to output.

Five instructions configure it, each writing one parameter register:

| Instruction | Parameter | Operand | What it holds |
|-------------|-----------|---------|---------------|
| **SETCY** | `CY` | `D[31:0]` | the Y row of the matrix, and a Y offset |
| **SETCI** | `CI` | `D[31:0]` | the I row, and an I offset |
| **SETCQ** | `CQ` | `D[31:0]` | the Q row, and a Q offset |
| **SETCFRQ** | `CFRQ` | `D[31:0]` | the modulation frequency |
| **SETCMOD** | `CMOD` | `D[8:0]` | every mode selection below, and the digital-video field of §15.2 |

### The matrix

CY, CI and CQ each pack **three coefficients and an offset** into 32 bits: the top three bytes are the coefficients applied to DAC3, DAC2 and DAC1, and the low byte is an offset applied later. The three products are summed and divided by 128.

```formula
Y[7:0] = (DAC3 × CY[31:24] + DAC2 × CY[23:16] + DAC1 × CY[15:8]) / 128
I[7:0] = (DAC3 × CI[31:24] + DAC2 × CI[23:16] + DAC1 × CI[15:8]) / 128
Q[7:0] = (DAC3 × CQ[31:24] + DAC2 × CQ[23:16] + DAC1 × CQ[15:8]) / 128
```

The divide by 128 is what makes a coefficient readable as 128ths — and **`CMOD[4]` decides how those coefficient bytes are read.** Set, they are **sign-extended**, which is the range a color matrix needs, since Y/I/Q rows carry negative terms. Clear, they are **zero-extended**, and the *Parallax Propeller 2 Documentation* states the consequence directly: with zero-extension, using 128 for a term results in no attenuation of the related DAC term. The same byte `$80` is +128 under one setting and −128 under the other, so a coefficient set is only meaningful alongside the `CMOD[4]` it was computed for.

### The modulator

The modulator is what turns the I and Q terms into a color subcarrier. It runs off a phase accumulator named `PHS`, advanced by `CFRQ` rather than by the streamer's NCO frequency word.

```formula
PHS[31:0] := PHS[31:0] - CFRQ[31:0]
IQ[7:0]   = the Q of (I,Q) after rotation by PHS[31:24], scaled by 1.646
```

Subtracting CFRQ each clock is what produces a **clockwise** angle rotation in the upper bits of PHS; `PHS[31:24]` is then the angle by which the coordinate pair (I, Q) is rotated, and the rotated Q coordinate becomes IQ.

**The 1.646 is a rotator artifact you have to budget for.** The rotation is performed by a five-stage CORDIC, which scales its result by 1.646. That gain lands on IQ, so the CI and CQ terms must be computed small enough to absorb it — otherwise IQ overflows, and nothing reports that it did.

::: caution
**CFRQ is scaled by 2³²; the streamer's NCO is scaled by 2³¹.** The two frequency words look alike and are computed differently, so a value carried from one to the other is wrong by a factor of two.

```formula
CFRQ      = $1_0000_0000 × modulation_frequency / clock_frequency
NCO §3.2  = $8000_0000   × desired_rate         / clock_frequency
```

For the NTSC color subcarrier of 3.579545 MHz at an 80 MHz clock, the *Parallax Propeller 2 Documentation* works this through to `$0B74_5CFE`. §15.3's `$03AA_5B33` is the same subcarrier at 250 MHz.
:::

### Output selection — `CMOD[6:5]`

Four selections decide which computed term reaches each DAC pin:

| `CMOD[6:5]` | Mode | DAC3 | DAC2 | DAC1 | DAC0 |
|-------------|------|------|------|------|------|
| `%00` | off (bypass) | DAC3 | DAC2 | DAC1 | DAC0 |
| `%01` | VGA (R-G-B) / HDTV (Y-Pb-Pr) | FY (R / Y) | FI (G / Pb) | FQ (B / Pr) | FS (H-Sync) |
| `%10` | NTSC/PAL Composite + S-Video | FYC (Composite) | FYC (Composite) | FIQ (Chroma) | FYS (Luma) |
| `%11` | NTSC/PAL Composite | FYC | FYC | FYC | FYC |

**`%00` is the pass-through selection**, and it is the one every DAC example in Chapters 10, 11 and 17 is written for: each channel reaches its pin unmodified.

**`%01` is the analog RGB selection.** It passes DAC3, DAC2 and DAC1 through the matrix, which can scale each one on its own, as §15.1's VGA program does, or turn them into component Y-Pb-Pr. It also puts the converter's own H-sync term on DAC0. That term takes only bit 0 of DAC0, XORs it with `CMOD[0]`, and drives all eight bits of the output with the result. One bit in the stream becomes a full-swing sync level.

**`%10` is S-Video, and it is the only selection that separates luma from chroma:** DAC1 carries chroma and DAC0 carries luma, while DAC3 and DAC2 still carry the combined composite signal. One four-channel group therefore feeds an S-Video connector and a composite output at the same time. `%11` is composite alone, on all four channels.

### What the low bits of CMOD do

`CMOD[3:0]` control how DAC0 and the offsets enter the output terms:

| Bit | Effect |
|-----|--------|
| `CMOD[3]` | adds DAC0 into FY — the R / Y term |
| `CMOD[2]` | adds DAC0 into FI — the G / Pb term |
| `CMOD[1]` | adds DAC0 into FQ — the B / Pr term |
| `CMOD[0]` | selects the polarity of FS, the H-sync term |

Each output term also takes the **low byte of its own parameter as an offset** — FY adds `CY[7:0]`, FI adds `CI[7:0]`, FQ adds `CQ[7:0]`. That is what the fourth byte of a 32-bit CY/CI/CQ value is for, and it is how a pedestal or black level is set.

In the composite selections the luma term is not a single expression. **`DAC0[1:0]` selects between three luma levels** — sync, blank/burst, and visible — which is how composite sync and the color burst are generated without a separate signal path:

| `DAC0[1:0]` | Luma term FYS |
|-------------|---------------|
| `%1x` | sync level (zero) |
| `%01` | blank / burst level — taken from `CI[7:0]` |
| `%00` | visible — `CY[7:0]` plus the matrix Y |

The composite output is then that luma term plus the modulated chroma: FYC = FYS + IQ.

::: hardware
**What this guide does not carry.** The exact expressions for the seven output terms — FY, FI, FQ, FS, FIQ, FYS and FYC — are stated bit by bit in the COLORSPACE CONVERTER section of the *Parallax Propeller 2 Documentation v35 - Rev B/C*, and this guide does not reproduce them. Everything above is what a streamer program has to choose: which parameter holds what, which selection routes which term to which pin, and which bits gate DAC0 in.

**Nor does any source here carry a worked NTSC or PAL coefficient set.** The *Parallax Propeller 2 Documentation* gives the mechanism and no coefficients; deriving a set is a video-encoding problem rather than a streamer one, and it depends on the `CMOD[4]` extension mode, the 1.646 rotator gain, and the pedestal the target standard expects.
:::

`CMOD[8:7]` is not part of any of this — it selects digital-video serialization, which §15.2 covers.

## 15.1 VGA Output {#sec-15-1}

VGA uses analog RGB on DAC channels, with **separate** horizontal and vertical sync. The streamer drives the analog levels: the horizontal-sync level rides the streamer's immediate operand, while vertical sync is a plain pin toggle.

**Hardware Requirements:**

- Three DAC pins for R, G, B, plus one DAC pin for the horizontal-sync level — each configured per §11.0, with its low two bits selecting the channel it is to carry (§11.2)
- One additional digital pin for vertical sync (toggled directly, not streamed) — a digital pin, so it needs none of that setup
- A direct connection from the color pins to the VGA connector

**Timing Structure (640×480 @ 60 Hz):**

| Element | Pixels | Duration @ 25.0 MHz |
|---------|--------|---------------------|
| Visible | 640 | 25.60 µs |
| Front porch | 16 | 0.64 µs |
| Sync pulse | 96 | 3.84 µs |
| Back porch | 48 | 1.92 µs |
| **Total line** | **800** | **32.00 µs** |

**The pixel counts are the VESA standard; the pixel clock is not.** VESA specifies 640×480 at 25.175 MHz, which has no jitter-free sysclk a 20 MHz crystal can reach — so this program runs the 25.0 MHz substitute §3.4 works through, exactly ten sysclk cycles per pixel at 250 MHz. That stretches the line from 31.78 µs to 32.00 and the frame from 59.94 Hz to 59.5, inside the tolerance §3.4 quantifies. Its frequency word is the same `$0CCC_CCCD` §15.2's HDMI program uses, and for the same reason: one pixel every ten clocks.

```{=latex}
\DiagVgaTiming
```

**Example:**

The non-visible intervals — front porch, sync, back porch, and the rest of each blank line — stream a **fixed value** through an *immediate* mode, `X_IMM_1X32_4DAC8 | X_DACS_3_2_1_0` (`$7F01_0000`). Its S operand is the 32-bit value held across the four DAC channels for `D[15:0]` pixels: `#0` is black, and `#1` is black with bit 0 of DAC0 set.

**That one bit is the horizontal sync.** `SETCMOD` selects the converter's VGA mode (§15.0), which turns bit 0 of DAC0 into a full-swing level on the DAC0 pin. With `CMOD[0]` set the level is inverted, so the pin idles high and pulses low, the polarity VESA gives this mode. The visible pixels leave DAC0 at zero, so the pin stays high through the picture.

**Red, green and blue need their own level.** A monitor terminates each color line in 75 Ω, and VESA's Video Signal Standard puts full white at 0.700 V across it. `P_DAC_75R_2V` drives 2.0 V through 75 Ω, which the monitor's 75 Ω halves to 1.0 V. The converter takes off the rest: `SETCY`, `SETCI` and `SETCQ` each carry a single `$5A`, which is 90/128, for 0.70 V at full white (calculated, not measured). Horizontal sync is a logic level, so its pin uses `P_DAC_124R_3V`, which swings the full 3.3 V.

**Vertical sync is not streamed** — it is a separate pin, also idle high, toggled with `DRVNOT` around the vsync lines.

**The line and the 525-line field are the full VESA 640×480; the painted height is not.** A 640×480 framebuffer at 16 bits per pixel is 600 KB and hub RAM holds 512 KB (§7.1), so the program paints 350 lines and blanks the rest of the field — the same trade §15.2's HDMI program makes, for the same reason. The field length is unchanged, so a monitor still sees standard VGA; it sees black where the framebuffer ran out. The four DAC pins are set up per §11.0 before anything streams: DAC mode carrying this cog's ID, `DIRH`, and a base that is a multiple of 4 so each pin's low two bits land on its own channel.

```pasm2
CON   _clkfreq = 250_000_000            ' ten clocks per pixel
      VGA_BASE = 16                     ' four DAC pins, 19..16; a
                                        '  multiple of 4, so their low
                                        '  two bits pick DAC0..DAC3 (11.2)

DAT             org
                ' Four DAC pins, one per streamer DAC channel (11.0)
                cogid   cogn                      ' this cog, 0..7
                setnib  dacmode, cogn, #2         ' COGID -> M[3:0]
                setnib  rgbmode, cogn, #2
                wrpin   dacmode, #VGA_BASE        ' HSYNC, pin 16
                wrpin   rgbmode, #2<<6 + VGA_BASE + 1   ' RGB, 19..17
                dirh    #3<<6 + VGA_BASE          ' pins 19..16 drive

                ' Converter: RGB x 90/128, DAC0 bit 0 -> HSYNC (15.0)
                setcy   ##$5A_00_00_00            ' FY from DAC3, red
                setci   ##$00_5A_00_00            ' FI from DAC2, green
                setcq   ##$00_00_5A_00            ' FQ from DAC1, blue
                setcmod #%01_0_000_1              ' VGA mode, HSYNC low
                                                  '  when DAC0 bit 0 = 1

                setxfrq pixfreq                   ' pixel NCO, 2^31-scaled
                mov     vsync_pin, #VGA_BASE + 4  ' VSYNC: a digital pin
                drvh    vsync_pin                 ' VSYNC idles high

vfield          mov     y, #90                    ' top blanking lines
                call    #blank
                rdfast  ##640*350*2/64, ##framebuffer
                mov     y, #350                   ' visible lines
line            call    #hsync
                xcont   m_visible, #0             ' 640 RGB pixels (Ch. 7)
                djnz    y, #line
                mov     y, #83                    ' bottom blanking lines
                call    #blank
                drvnot  vsync_pin                 ' VSYNC low: active
                mov     y, #2                     ' vertical sync (lines)
                call    #blank
                drvnot  vsync_pin                 ' VSYNC high again
                jmp     #vfield

' One non-visible line: horizontal sync, then 640 black pixels
blank           call    #hsync
                xcont   m_blank, #0
          _ret_ djnz    y, #blank

' Horizontal sync rides bit 0 of the immediate S operand:
' #0 = black, HSYNC high; #1 = black, HSYNC low
hsync           xcont   m_front, #0               ' 16px front porch
                xzero   m_sync,  #1               ' 96px hsync, phase zero
          _ret_ xcont   m_back,  #0               ' 48px back porch

' Immediate level mode X_IMM_1X32_4DAC8 ($7001_0000) | X_DACS_3_2_1_0
' ($0F00_0000) = $7F01_0000; D[15:0] = pixel count for the interval.
m_front         long    $7F01_0000 + 16
m_sync          long    $7F01_0000 + 96
m_back          long    $7F01_0000 + 48
' the 640 pixels a blank line has in place of picture
m_blank         long    $7F01_0000 + 640
' X_RFWORD_RGB16 | X_DACS_3_2_1_0 (RGB to the DACs). No X_PINS_ON: it
' would also put pixel data on pins 31..0, the VSYNC pin among them
m_visible       long    $BF05_0000 + 640

pixfreq         long    $0CCC_CCCD                ' 25.0 MHz @ 250 MHz
dacmode         long    P_DAC_124R_3V | P_CHANNEL ' HSYNC: 3.3 V
rgbmode         long    P_DAC_75R_2V | P_CHANNEL  ' colors: 75 ohms
cogn            res     1
vsync_pin       res     1
y               res     1

                orgh    $1000
' 640 x 350 pixels, 16bpp 5:6:5. At 2 bytes/px a full 640 x 480
' frame would be 600 KB and would not fit in hub RAM (7.1)
framebuffer     long    0[640*350/2]
```

> For a worked reference using this general approach, see Eric R. Smith's *VGA Text routines* (Parallax OBEX #2847).

## 15.2 HDMI/DVI Output {#sec-15-2}

Digital video is a **streamer** facility rather than a colorspace-converter one, even though it is switched on through the same `CMOD` register. In DVI mode the streamer serializes its internal 32-bit pin output `P[31:0]` into an eight-pin, ten-bit digital-video format: the 32-pin output becomes `$0000_00xx`, and those eight low bits leave as four differential pairs — red, green, blue, and clock.

**Hardware Requirements:**

- Eight pins in sequence for the four differential pairs
- 1 mA pin drive strength
- System clock = 10 × pixel clock

**`CMOD[8:7]` selects the format, and the pair order is reversible.** Offsets below are from the eight-pin group's base pin; `P[31:8]` passes through in Normal mode and is forced to `$00_0000` in both DVI modes.

| Pin offset | Normal (`%0x`) | DVI fwd (`%10`) | DVI rev (`%11`) |
|------------|----------------|-----------------|-----------------|
| +7 | `P[7]` | RED+ | CLK- |
| +6 | `P[6]` | RED- | CLK+ |
| +5 | `P[5]` | GRN+ | BLU- |
| +4 | `P[4]` | GRN- | BLU+ |
| +3 | `P[3]` | BLU+ | GRN- |
| +2 | `P[2]` | BLU- | GRN+ |
| +1 | `P[1]` | CLK+ | RED- |
| +0 | `P[0]` | CLK- | RED+ |

The two DVI selections put the same eight signals out in opposite order; the block below selects the forward one.

**Sync rides inside the stream, and `P[1]` is what carries it.** Eight-bit red, green and blue pixel data are encoded into 10-bit TMDS patterns for transmission, while control data — the horizontal and vertical syncs — is transmitted literally. `P[1]` of the internal pin-output data selects between the two:

| `P[31:0]` | What the three serial channels carry |
|-----------|--------------------------------------|
| `%RRRRRRRR_GGGGGGGG_BBBBBBBB_xxxxxx0x` | each 8-bit channel **gets TMDS-encoded** |
| `%rrrrrrrrrr_gggggggggg_bbbbbbbbbb_1x` | each 10-bit channel **is sent literally** |

With `P[1]` clear the word holds three 8-bit color channels and the hardware encodes them. With `P[1]` set it holds three ready-made 10-bit patterns and the hardware passes them straight out — which is how a sync interval is expressed as streamed pixel data rather than as levels on pins of their own, the way §15.1's VGA program has to do it.

**The system clock is fixed at ten times the pixel rate**, because every pixel becomes ten serial bits: 640×480 digital video has a 25 MHz pixel rate, so the P2 runs at 250 MHz. The streamer's NCO is then set to one tenth of the system clock with `$0CCC_CCCC+1`, where the `+1` forces the initial NCO rollover on the tenth clock.

### A 640x350 image in a 480-line field

The program below has the shape of §15.1's: the same 800-pixel line, the same 525-line field, the same sync-then-stream loop. What changes is the output stage — eight digital pins rather than four DACs. The visible height is the same 350 lines, because a 640x480 framebuffer at 16 bits per pixel is 600 KB and hub RAM is 512 KB (§7.1). The lines left over are blanked, which is what the top and bottom counts do.

```pasm2
CON   _clkfreq  = 250_000_000           ' ten times the pixel rate
      HDMI_BASE = 16                    ' must be a multiple of 8

DAT             org

                ' Eight pins in sequence, 1 mA drive
                drvl    #7<<6 + HDMI_BASE         ' pins 16..23
                wrpin   ##P_HIGH_1MA | P_LOW_1MA, #7<<6 + HDMI_BASE

                setcmod #$100                     ' CMOD[8:7] = %10, DVI fwd
                setxfrq ##$0CCC_CCCC+1            ' 1/10 sysclk = 25 MHz px
                rdfast  ##640*350*2/64, ##picture ' wrap on the image

vfield          mov     hsync0, sync_000          ' VSYNC inactive
                mov     hsync1, sync_001
                callpa  #90, #blank               ' top blanking lines
                mov     x, #350                   ' visible lines
line            call    #hsync
                xcont   m_visible, #0             ' 640 pixels from the FIFO
                djnz    x, #line
                callpa  #83, #blank               ' bottom blanking lines
                mov     hsync0, sync_222          ' VSYNC active
                mov     hsync1, sync_223
                callpa  #2, #blank                ' vertical sync lines
                jmp     #vfield

' One non-visible line: sync, then 640 blanked pixels
blank           call    #hsync
                xcont   m_blank, hsync0
      _ret_     djnz    pa, #blank

' Horizontal sync: 16 before, 96 of sync, 48 after
hsync           xcont   m_front, hsync0
                xzero   m_sync,  hsync1
      _ret_     xcont   m_back,  hsync0

' X_IMM_1X32_4DAC8 | X_PINS_ON ($7081_0000); D[15:0] = pixel count
m_front         long    $7081_0000 + HDMI_BASE<<17 + 16
m_sync          long    $7081_0000 + HDMI_BASE<<17 + 96
m_back          long    $7081_0000 + HDMI_BASE<<17 + 48
m_blank         long    $7081_0000 + HDMI_BASE<<17 + 640
' X_RFWORD_RGB16 | X_PINS_ON -- pins only, no DAC routing
m_visible       long    $B085_0000 + HDMI_BASE<<17 + 640

' Blanking patterns: red, green and blue as ready-made 10-bit
' codes, sent literally because P[1] = 1
sync_000        long    %1101010100_1101010100_1101010100_10
sync_001        long    %1101010100_1101010100_0010101011_10
sync_222        long    %0101010100_0101010100_0101010100_10
sync_223        long    %0101010100_0101010100_1010101011_10

x               res     1
hsync0          res     1
hsync1          res     1

                orgh    $1000
' 640 x 350 pixels, 16bpp 5:6:5. At 2 bytes/px a full 640 x 480
' frame would be 600 KB and would not fit in hub RAM (7.1)
picture         long    0[640*350/2]
```

**The four sync patterns are the `P[1]` mechanism in use.** Each is three 10-bit fields — red, green and blue, in the order the table above gives — with `P[1]` set, so the streamer sends them out literally instead of TMDS-encoding them. `hsync0` carries the pattern for the rest of the line and `hsync1` the one for the sync pulse, and the field loop swaps both when vertical sync begins. The codes themselves are the ones the *Parallax Propeller 2 Documentation*'s HDMI program uses; what a given code means is an HDMI/DVI encoding matter this guide does not cover.

**XZERO** appears once per line, on the sync pulse, which is §4.7's line-boundary practice: the phase is reset where a glitch would be invisible.

::: hardware
**One register, two facilities.** `CMOD[8:7]` serializes the streamer's **pin** output; `CMOD[6:5]` and the bits below it transform the cog's **DAC channels** (§15.0). That is why **SETCMOD** appears in an HDMI program that never uses the converter — and it is worth decoding the constant above: `#$100` is `%1_0000_0000`, so `CMOD[8:7]` = `%10` and `CMOD[6:5]` = `%00`, converter off. The *Parallax Propeller 2 Documentation* documents digital video inside its streamer section and the colorspace converter in a section of its own.
:::

## 15.3 Composite Video {#sec-15-3}

Composite video uses the colorspace converter to generate NTSC or PAL signals. It is the one output in this chapter that needs the whole of §15.0: the matrix to produce Y, I and Q, the modulator to put I and Q on a color subcarrier, and `DAC0[1:0]` to switch the luma term between sync, burst and visible.

`CMOD[6:5] = %11` puts the combined composite signal on all four DAC channels. **`%10` is the alternative worth knowing about:** it keeps composite on DAC3 and DAC2 while splitting luma and chroma onto DAC0 and DAC1, so the same four channels also drive an S-Video connector.

**Pattern** — supply `cy_ntsc`, `ci_ntsc` and `cq_ntsc`.

```pasm2
                ' Composite mode (NTSC/PAL) — CMOD[6:5] = %11
                setcmod #%11 << 5

                ' NTSC chroma carrier 3.579545 MHz at 250 MHz clock
                ' CFRQ = $1_0000_0000 × carrier / clkfreq
                setcfrq ##$03AA_5B33

                ' Color matrix coefficients
                setcy   ##cy_ntsc
                setci   ##ci_ntsc
                setcq   ##cq_ntsc
```

**Why the coefficients are left to you.** §15.0 gives the shape they have to take — three signed coefficients and an offset in each of CY, CI and CQ, read according to `CMOD[4]`, with the rotator's 1.646 gain budgeted into CI and CQ so IQ cannot overflow. It does not give a worked NTSC or PAL set, and neither does any other source this guide draws on. Deriving one is a video-encoding exercise rather than a streamer one, and a set lifted from a driver built for a different extension mode, pedestal or DAC loading goes wrong in ways that look like a tint error rather than a fault. So this block shows where each parameter goes, not what to put in it.

It also stops short of a picture. Composite still needs a framebuffer, a streamer command and a line loop around this configuration; §15.1 and §15.2 both work that structure through, and only the output stage differs.

::: caution
**Composite is where §3.5's crystal-accuracy warning binds.** `CFRQ` is computed from `clkfreq`, so the color subcarrier inherits whatever error the crystal has — and the colorburst is the one video case with only a few ppm of headroom before the hue drifts.
:::

# Chapter 16: High-Speed Serial (SPI) {#ch-16}

Not every streamer job is video or audio. This chapter shows the streamer as a fast, precise bit pump for serial protocols such as SPI — emitting a stream of bits from memory while a smart pin generates the matching clock. The pairing is the point: the streamer handles the data, the smart pin handles the clock, and both run from the same system clock, so their rates match for transfers far faster than a software bit-bang. Their starting phase is a separate matter, set by your code; §16.1 shows where.

## 16.1 SPI Output with Streamer

The streamer outputs SPI data while a smart pin generates the clock.

**Configuration.** **Pattern** — supply `spi_clk` and `spi_do`.

```pasm2
                ' Configure clock pin as transition counter
                wrpin   ##P_TRANSITION | P_OE, #spi_clk
                wxpin   ##1, #spi_clk           ' base period in clocks
                                                ' (2 sysclks/clock cycle =
                                                ' one NCO-÷2 data bit)
                drvl    #spi_clk

                ' Enable the DATA pin too. The streamer supplies this pin's
                ' output state; DIR is still what lets it drive (11.0).
                drvl    #spi_do

                ' NCO at half clock rate
                setxfrq ##$4000_0000
```

**Single Byte Transfer.** **Pattern** — supply `spi_do`, `spi_clk` and a `bmode` register; the byte arrives in `pa`.

```pasm2
spi_byte        mov     bmode, ##X_IMM_32X1_1DAC1 | X_PINS_ON | X_ALT_ON
                add     bmode, ##spi_do<<17 + 8
                xinit   bmode, pa               ' Output 8 bits
                wypin   #16, #spi_clk           ' 16 clock transitions
          _ret_ waitxfi
```

**Bulk Transfer.** **Pattern** — supply `spi_do`, `spi_clk` and an `rmode` register; `ptra` points at the 256 bytes.

```pasm2
spi_block       rdfast  #0, ptra                ' Point to data
                mov     rmode, ##X_RFBYTE_1P_1DAC1 | X_PINS_ON | X_ALT_ON
                add     rmode, ##spi_do<<17 + 256*8
                xinit   rmode, #0               ' Stream 256 bytes
                wypin   ##256*8*2, #spi_clk     ' Clock transitions
          _ret_ waitxfi
```

The count here is in **bits**, so one command carries at most 8,191 bytes (§4.6). Send a longer block as several commands chained with **XCONT**.

::: caution
**The spacing between `XINIT` and `WYPIN` sets where each data bit lands against the clock.** The clock starts on its next base-period boundary after `WYPIN`, while the streamer starts as soon as `XINIT` engages. A wrong spacing fails silently: the transfer completes, nothing reports an error, and the receiver latches the wrong bits. A spacing that is right at one clock rate can be wrong at another. Find it for each SCK rate you use: write known data and read it back, or look at the two pins with a logic analyzer.
:::

## 16.2 Coordinating with WAITXFI

The **WAITXFI** instruction blocks only until the streamer finishes — it has no knowledge of the smart-pin clock. Check the clock's completion separately (e.g. `TESTP` on the clock pin):

**Pattern** — supply `mode`, `data`, `transitions` and `clk_pin`.

```pasm2
                xinit   mode, data
                wypin   transitions, #clk_pin
                waitxfi                         ' Wait for data
                testp   #clk_pin wc             ' Verify clock done
```

::: caution
**The smart pin clock and streamer operate independently.** Verify both complete before starting the next transfer.
:::

# Chapter 17: Signal Processing {#ch-17}

This chapter returns to the DDS and Goertzel capabilities of Chapter 10 and puts them to work — generating waveforms with a function generator's precision, and detecting specific frequencies for tone decoding, distance sensing, and measurement. Where Chapter 10 explained the mechanism, this chapter shows the applications.

## 17.1 Goertzel Frequency Detection {#sec-17-1}

Goertzel analysis reports how much of one chosen frequency is present in an incoming signal. It is the narrowest measurement the streamer offers, and it is sharp: a 1 MHz detector run against a 1 MHz tone on silicon returned a magnitude of **1,059,000**, while the same detector against the same signal path returned **2,575** at twice the frequency, **286** at half, and **430** with no tone at all — selectivity of roughly **411:1**, **3,700:1**, and a **2,460:1** null.

**Application:** Ultrasonic distance measurement, DTMF decoding, tone detection

### The input is a four-pin block, not a pin

The command's `D[22:19]` field selects a **block of four pins**; the block's base pin is `%pppp` × 4 (documented behaviour — the *Parallax Propeller 2 Documentation v35 - Rev B/C* states the block arithmetic). The block is only half the selection. The **`S` operand chooses what happens to those four pins**:

| `S` field | Purpose |
|-----------|---------|
| `S[15:12]` | which of the four pins are **summed** — **mandatory** |
| `S[19:16]` | which of the four are **inverted** (lets a channel be subtracted) |
| `S[11:0]` | loop size and LUT window |

**`S[15:12]` = 0 sums nothing, and the analyzer accumulates zero.** It is an easy detector to build and a hard one to diagnose: everything else is correct, the command issues, the loop runs, and every magnitude is noise. Supplying `S` is not optional.

Each selected pin contributes ±1 per clock — an input `0` counts as −1 and a `1` as +1. Where two or four channels are summed, the total is always even and is shifted right one bit.

### Setup

The ADC pins feeding Goertzel are **raw delta-sigma bitstreams**. Configure them for ADC mode with the smart-pin mode field at `%00000`, and leave DIR low. A pin running a smart-pin mode puts its flag on IN, not the bitstream, and there is nothing to accumulate. (This is the reverse of the scope-fed ADC modes in §9.2, which require an enabled smart pin. The *Parallax Propeller 2 Documentation*'s own worked program follows the raw form: only the DAC pin gets `DIRH`.)

Gain is a property of the **coupling**, not of this mode. A high-gain constant such as `P_ADC_100X` saturates on a directly-wired signal and reads a constant; it suits a capacitively-coupled touch pad, which is what the demo shipped with the *Parallax Propeller 2 Documentation* uses. A directly-coupled signal wants low gain.

**Pattern** — supply `adc_pin`, a constant from 0 to 63. §10.4's loop runs first and leaves the sine/cosine table in this cog's LUT.

```pasm2
                ' ADC pin: RAW — ADC mode, smart-pin field %00000, NO DIR
                wrpin   ##P_ADC_1X, #adc_pin
```

This section builds a **detector** — the streamer's DAC routing stays off, and the only pin configured is the input. The same mode also *generates*, driving a synthesized waveform out of the DACs while it measures; that side is §17.2, and the DAC routing field is what turns it on.

### Reading the result: take the difference

`GETXACC` returns the cosine accumulator in `D` and places the sine into the **next instruction's `S` operand** — which is what the `0-0` placeholder below receives.

[Rev C]{.silicon-note topic="GETXACC clears only during a Goertzel burst"} A read clears the accumulators only while a Goertzel command is running. With the streamer idle it returns the running total and clears nothing: a second idle read returns *the same numbers*, and an absolute read after a discrete burst includes every burst before it. That fails invisibly, because the number returned is large, stable and entirely plausible.

So with a discrete `XINIT` / `WAITXFI` / `GETXACC` sequence, read before the command and after it and take the **difference**. [Rev C]{.silicon-note topic="Goertzel last term lands in the next burst"} Each burst's last term is held back and added on the first clock of the next Goertzel burst, so for an exact SINC1 sum, deliver it first: run the same command with its count set to 4 and `S[15:12]` = 0, then `WAITXFI`, before each idle read. The `XCONT` loop below reads inside the running command, where the read does clear, so it reads once per command.

That loop has a start of its own to allow for. The first two **XCONT**s return at once, because the streamer is idle and then its buffer is empty (§4.7). The first three readings therefore do not cover a whole command, and the loop throws them away.

### Detection loop

**Pattern** — supply `adc_pin`, `cycles`, `target_freq`, `threshold`, a `#detected` routine, and the `xfrq`, `discard`, `cos_acc`, `sin_acc` and `magnitude` registers. `##clkfreq_` is the clock a PASM-only file sets with `_clkfreq`. In a cog started from Spin2, read the clock from hub `$44` into a register and use that instead. §17.2 works the same mode through as a complete program.

```pasm2
' Calculate NCO frequency for target (2^31-scaled for the NCO)
                qfrac   target_freq, ##clkfreq_ ' 2^32 × target/clk
                getqx   xfrq
                shr     xfrq, #1                ' halve to the NCO's
                                                ' 2^31 scaling
                setxfrq xfrq

' The first three readings do not cover a whole command
                mov     discard, #3
start           xcont   dds_cmd, dds_s
                getxacc cos_acc
                mov     sin_acc, 0-0
                djnz    discard, #start

detect
                ' Run Goertzel analysis
                xcont   dds_cmd, dds_s

                ' One read per command; cos in D, sin into the next S
                getxacc cos_acc
                mov     sin_acc, 0-0

                ' Convert to magnitude
                qvector cos_acc, sin_acc
                getqx   magnitude

                ' Check threshold
                cmp     magnitude, threshold wcz
        if_a    call    #detected

                jmp     #detect

' Goertzel, adc_pin's four-pin block in D[22:19], DAC routing off,
' D[15:0] = NCO cycles per command
dds_cmd         long    X_DDS_GOERTZEL_SINC1 | (adc_pin>>2)<<19 | cycles
' S[15:12]: sum adc_pin alone, invert none
' S[11:9] = %000 selects the full 512-long window, %T = 0 (see 10.3)
dds_s           long    (1<<(adc_pin&3))<<12
```

Both words come from `adc_pin`, so changing that constant moves the detector to another pin.

::: hardware
**SINC2 needs a smaller table.** SINC1 accumulates directly and takes the full ±127 waveform amplitude. SINC2 double-integrates for sharper selectivity and overflows on a full-scale table — build it at ±10. In the loop above, SINC2 also needs the difference between successive readings (§10.5), which costs one more discarded reading at the start. Either way the DAC bytes are emitted with the MSB inverted — §10.2's `LUT.byte[n] ^ $80` — which puts the waveform's **zero crossing** at `$80` and `$7F`, not its extremes: a ±127 table spans `$01` to `$FF`, and a ±10 table only `$76` to `$8A`.
:::

## 17.2 DDS Waveform Generation {#sec-17-2}

DDS synthesizes arbitrary waveforms at precise frequencies. It is the other half of the mode §17.1 uses: the same command word, with the DAC routing field turned on and no input pin summed. Where the detector measures one frequency in a signal, the generator emits one — from a table you write, at a rate the NCO sets.

**Applications:** Function generator, audio synthesis, RF modulation

### The output path

The output is a DAC channel, so the pin that carries it needs the setup in §11.0 — DAC mode with this cog's ID, `DIRH`, and low two bits selecting the channel — and the command's `%dddd` field has to route a streamer channel onto it. §17.1's detector sets that field to `X_DACS_OFF`; a generator is what turns it on.

Which channel to route follows from the LUT layout. §10.2 sends LUT byte 0 to X0, byte 1 to X1, and so on, so a single-channel generator routes **X0 to DAC0** with `X_DACS_X_X_X_0` (§11.1) and drives a pin whose low two bits are `%00` (§11.2).

### The table

§10.4's build loop already produces the table this needs: its byte 0, the optional DAC output, is the sample DAC0 emits. The program below writes only that byte, since it measures nothing. A full-window generator uses all 512 longs; §10.3's smaller loop sizes let several waveforms sit in the LUT at once, each picked by the `%A` bits of its own command.

A generator can use the full ±127. The smaller ±10 table of §10.5 protects the SINC2 accumulators from overflow, and this program never reads them.

### A one-channel function generator

```pasm2
CON   _clkfreq = 250_000_000
      DDS_PIN  = 8                      ' low bits %00 -> DAC0
      AMPL     = 127                    ' full scale

DAT             org

                ' Output pin: DAC mode, this cog's channels, driving
                cogid   cogn
                setnib  dacmode, cogn, #2         ' COGID -> M[3:0]
                wrpin   dacmode, #DDS_PIN
                dirh    #DDS_PIN

                ' One sine cycle -> LUT, 512 longs, sample in byte 0
                mov     angle, #$1FF              ' count 511 down to 0
build           shl     angle, #32-9              ' index -> top 9 bits
                qrotate #AMPL, angle
                shr     angle, #32-9              ' back to an index
                getqy   sample                    ' AMPL x sine
                and     sample, #$FF              ' byte 0 only
                wrlut   sample, angle
                djnf    angle, #build

                ' Output frequency, 2^31-scaled for the NCO
                qfrac   out_freq, ##clkfreq_      ' 2^32 x f/clk
                getqx   xfrq
                shr     xfrq, #1                  ' halve to the NCO's
                                                  ' 2^31 scaling
                setxfrq xfrq

                ' Run until stopped; DAC0 follows the table
                xinit   dds_cmd, dds_s
stay            jmp     #stay

' SINC1, nothing summed, X0 -> DAC0 only, perpetual count
dds_cmd         long    X_DDS_GOERTZEL_SINC1 | X_DACS_X_X_X_0 + $FFFF
' S[15:12] = 0 sums no pin: this command generates, it does not measure
' S[11:0] = %000_000000000 selects the full 512-long window (10.3)
dds_s           long    %0000_0000_000_000000000

out_freq        long    1_000                     ' 1 kHz
dacmode         long    P_DAC_124R_3V | P_CHANNEL

cogn            res     1
xfrq            res     1
angle           res     1
sample          res     1
```

**`S` is zero here on purpose.** §17.1 makes `S[15:12] = 0` the first thing to check when a detector reads noise, and that is right — for a detector. This command only generates and never reads the accumulators, so summing no pin is the correct setting rather than the classic mistake. A command that does both jobs at once supplies an input block in `S[15:12]` *and* a routing field in `%dddd`.

**The count is `$FFFF`,** which runs the command perpetually (§4.6) — a function generator that stops after a fixed number of steps is not one. `XSTOP`, or the next command, ends it.

::: tip
The table is not restricted to a sine. Square, triangle, or a recorded sample all work the same way: the NCO steps through the window and the routed DAC emits the byte it lands on.
:::

# Chapter 18: Integration Patterns

The final chapter collects patterns that cut across everything above: double-buffering so display and rendering never collide, splitting work across multiple cogs, and coordinating the streamer with smart pins. These are the techniques that turn a working streamer demo into a robust system.

## 18.1 Double Buffering {#sec-18-1}

Use two buffers to allow simultaneous rendering and display. The swap must wait for the end of a frame, or the picture changes halfway down the screen. **FBLOCK** does that: it names the buffer the FIFO moves to when the current one is fully read, in place of wrapping back to its start.

**Pattern** — supply `buffer_a` and `buffer_b`, both long-aligned, `frame_size`, a multiple of 64 bytes, `m_show`, a streamer command that reads the FIFO and has a count of `$FFFF`, so that it runs perpetually (§4.6), a `#render_frame` routine that draws into `render_buf` without using the FIFO, and the `display_buf`, `render_buf` and `temp` registers.

```pasm2
                ' Show buffer_a, over and over, until told otherwise
                mov     display_buf, ##buffer_a
                mov     render_buf, ##buffer_b
                rdfast  ##frame_size/64, display_buf
                xinit   m_show, #0              ' runs perpetually

frame_loop      ' Render to the other buffer while displaying
                call    #render_frame

                ' Show it from the start of the next frame
                fblock  ##frame_size/64, render_buf
                waitfbw                         ' FIFO has moved over

                ' Swap buffers
                mov     temp, display_buf
                mov     display_buf, render_buf
                mov     render_buf, temp

                jmp     #frame_loop
```

**FBLOCK** also clears the block-wrap event, so the **WAITFBW** after it waits for a wrap that is still to come.

::: caution
**This loop suits a display made by one perpetual command.** **WAITFBW** stops the cog until the wrap, and the wrap comes only while the streamer keeps reading. A display built from many commands, such as the VGA program of §15.1, needs its cog to supply them: a cog waiting here cannot, so the streamer runs out and the wait never ends.

Such a program needs no **FBLOCK**. It already gives **RDFAST** at the top of every field, so change the address given there, and do the rendering in another cog.
:::

## 18.2 Multi-Cog Video {#sec-18-2}

Complex video systems span multiple cogs:

| Cog | Function |
|-----|----------|
| 0 | Main application |
| 1 | Horizontal timing, pixel streaming |
| 2 | Vertical timing, frame sync |
| 3 | Sprite rendering |

**Synchronization via hub flags.** **Pattern** — supply the `line_done_flag` hub long and a `temp` register; the two halves run in different cogs.

```pasm2
' Cog 1: Signal line complete
                wrlong  #1, ##line_done_flag

' Cog 2: Wait for line complete, then clear the flag (handshake)
wait_line       rdlong  temp, ##line_done_flag wz
        if_z    jmp     #wait_line
                wrlong  #0, ##line_done_flag    ' clear for next line
```

## 18.3 Streamer + Smart Pin Coordination {#sec-18-3}

Many applications combine streamer I/O with smart pin timing:

**Streamer data with smart pin clock.** **Pattern** — supply `data_mode`, `clocks` and `clk_pin`; §16.1 configures both pins.

```pasm2
                xinit   data_mode, #0           ' Start data output
                wypin   clocks, #clk_pin        ' Start clock generation
                waitxfi                         ' Wait for data complete
```

```{=latex}
\needspace{9\baselineskip}
```

**Smart pin trigger for streamer.** **Pattern** — supply `trigger_pin` and `capture_mode`.

```pasm2
wait_trigger    testp   #trigger_pin wc         ' wait for the event
        if_nc   jmp     #wait_trigger
                akpin   #trigger_pin            ' acknowledge it
                xinit   capture_mode, #0        ' Start capture
```

# Part V: Appendices

The appendices are lookup material: the complete mode-encoding table, the symbol quick reference, the frequency-calculation tables, and a troubleshooting guide. Reach for them once you know which mode you need and want the exact bits.

# Appendix A: Complete Mode Encoding Table {#app-a}

**Reading the D[19:16] column.** It is a template, not a value. Lower-case letters are fields you fill; digits are fixed and must be written as shown:

| Letter | Meaning |
|--------|---------|
| `p` | pin-select bit. How many there are depends on the pin count — as the count rises, fewer of these bits select a pin and the freed ones become DAC-configuration bits (§12.2) |
| `a` | alternate bit order, D[16] — `0` = bottom-first (default), `1` = top-first (§12.4) |
| `b` | LUT base address bits [8:5], in the immediate → LUT modes. The RFLONG → LUT modes take theirs from `S[3:0]` (§6.1) |

A row with no letters has no field in D[19:16]: those bits are fixed for that mode and writing anything else into them selects a different mode, silently (§12.0). The DDS/Goertzel rows show a single `p` because their four-pin block selector is `D[22:19]`, so its low bit lands here (§13.4).

| D[31:28] | D[19:16] | Mode | Symbol |
|----------|----------|------|--------|
| `%0000` | `%bbbb` | IMM 32×1 → LUT | `X_IMM_32X1_LUT` |
| `%0001` | `%bbbb` | IMM 16×2 → LUT | `X_IMM_16X2_LUT` |
| `%0010` | `%bbbb` | IMM 8×4 → LUT | `X_IMM_8X4_LUT` |
| `%0011` | `%bbbb` | IMM 4×8 → LUT | `X_IMM_4X8_LUT` |
| `%0100` | `%pppa` | IMM 32×1 → 1-pin + 1-DAC1 | `X_IMM_32X1_1DAC1` |
| `%0101` | `%pp0a` | IMM 16×2 → 2-pin + 2-DAC1 | `X_IMM_16X2_2DAC1` |
| `%0101` | `%pp1a` | IMM 16×2 → 2-pin + 1-DAC2 | `X_IMM_16X2_1DAC2` |
| `%0110` | `%p00a` | IMM 8×4 → 4-pin + 4-DAC1 | `X_IMM_8X4_4DAC1` |
| `%0110` | `%p01a` | IMM 8×4 → 4-pin + 2-DAC2 | `X_IMM_8X4_2DAC2` |
| `%0110` | `%p10a` | IMM 8×4 → 4-pin + 1-DAC4 | `X_IMM_8X4_1DAC4` |
| `%0110` | `%0110` | IMM 4×8 → 8-pin + 4-DAC2 | `X_IMM_4X8_4DAC2` |
| `%0110` | `%0111` | IMM 4×8 → 8-pin + 2-DAC4 | `X_IMM_4X8_2DAC4` |
| `%0110` | `%1110` | IMM 4×8 → 8-pin + 1-DAC8 | `X_IMM_4X8_1DAC8` |
| `%0110` | `%1111` | IMM 2×16 → 16-pin + 4-DAC4 | `X_IMM_2X16_4DAC4` |
| `%0111` | `%0000` | IMM 2×16 → 16-pin + 2-DAC8 | `X_IMM_2X16_2DAC8` |
| `%0111` | `%0001` | IMM 1×32 → 32-pin + 4-DAC8 | `X_IMM_1X32_4DAC8` |
| `%0111` | `%001a` | RFLONG 32×1 → LUT | `X_RFLONG_32X1_LUT` |
| `%0111` | `%010a` | RFLONG 16×2 → LUT | `X_RFLONG_16X2_LUT` |
| `%0111` | `%011a` | RFLONG 8×4 → LUT | `X_RFLONG_8X4_LUT` |
| `%0111` | `%1000` | RFLONG 4×8 → LUT | `X_RFLONG_4X8_LUT` |
| `%1000` | `%pppa` | RFBYTE → 1-pin + 1-DAC1 | `X_RFBYTE_1P_1DAC1` |
| `%1001` | `%pp0a` | RFBYTE → 2-pin + 2-DAC1 | `X_RFBYTE_2P_2DAC1` |
| `%1001` | `%pp1a` | RFBYTE → 2-pin + 1-DAC2 | `X_RFBYTE_2P_1DAC2` |
| `%1010` | `%p00a` | RFBYTE → 4-pin + 4-DAC1 | `X_RFBYTE_4P_4DAC1` |
| `%1010` | `%p01a` | RFBYTE → 4-pin + 2-DAC2 | `X_RFBYTE_4P_2DAC2` |
| `%1010` | `%p10a` | RFBYTE → 4-pin + 1-DAC4 | `X_RFBYTE_4P_1DAC4` |
| `%1010` | `%0110` | RFBYTE → 8-pin + 4-DAC2 | `X_RFBYTE_8P_4DAC2` |
| `%1010` | `%0111` | RFBYTE → 8-pin + 2-DAC4 | `X_RFBYTE_8P_2DAC4` |
| `%1010` | `%1110` | RFBYTE → 8-pin + 1-DAC8 | `X_RFBYTE_8P_1DAC8` |
| `%1010` | `%1111` | RFWORD → 16-pin + 4-DAC4 | `X_RFWORD_16P_4DAC4` |
| `%1011` | `%0000` | RFWORD → 16-pin + 2-DAC8 | `X_RFWORD_16P_2DAC8` |
| `%1011` | `%0001` | RFLONG → 32-pin + 4-DAC8 | `X_RFLONG_32P_4DAC8` |
| `%1011` | `%0010` | RFBYTE LUMA8 | `X_RFBYTE_LUMA8` |
| `%1011` | `%0011` | RFBYTE RGBI8 | `X_RFBYTE_RGBI8` |
| `%1011` | `%0100` | RFBYTE RGB8 | `X_RFBYTE_RGB8` |
| `%1011` | `%0101` | RFWORD RGB16 | `X_RFWORD_RGB16` |
| `%1011` | `%0110` | RFLONG RGB24 | `X_RFLONG_RGB24` |
| `%1100` | `%pppa` | 1-pin + 1-DAC1 → WFBYTE | `X_1P_1DAC1_WFBYTE` |
| `%1101` | `%pp0a` | 2-pin + 2-DAC1 → WFBYTE | `X_2P_2DAC1_WFBYTE` |
| `%1101` | `%pp1a` | 2-pin + 1-DAC2 → WFBYTE | `X_2P_1DAC2_WFBYTE` |
| `%1110` | `%p00a` | 4-pin + 4-DAC1 → WFBYTE | `X_4P_4DAC1_WFBYTE` |
| `%1110` | `%p01a` | 4-pin + 2-DAC2 → WFBYTE | `X_4P_2DAC2_WFBYTE` |
| `%1110` | `%p10a` | 4-pin + 1-DAC4 → WFBYTE | `X_4P_1DAC4_WFBYTE` |
| `%1110` | `%0110` | 8-pin + 4-DAC2 → WFBYTE | `X_8P_4DAC2_WFBYTE` |
| `%1110` | `%0111` | 8-pin + 2-DAC4 → WFBYTE | `X_8P_2DAC4_WFBYTE` |
| `%1110` | `%1110` | 8-pin + 1-DAC8 → WFBYTE | `X_8P_1DAC8_WFBYTE` |
| `%1110` | `%1111` | 16-pin + 4-DAC4 → WFWORD | `X_16P_4DAC4_WFWORD` |
| `%1111` | `%0000` | 16-pin + 2-DAC8 → WFWORD | `X_16P_2DAC8_WFWORD` |
| `%1111` | `%0001` | 32-pin + 4-DAC8 → WFLONG | `X_32P_4DAC8_WFLONG` |
| `%1111` | `%0010` | 1 ADC → WFBYTE | `X_1ADC8_0P_1DAC8_WFBYTE` |
| `%1111` | `%0011` | 1 ADC + 8-pin → WFWORD | `X_1ADC8_8P_2DAC8_WFWORD` |
| `%1111` | `%0100` | 2 ADC → WFWORD | `X_2ADC8_0P_2DAC8_WFWORD` |
| `%1111` | `%0101` | 2 ADC + 16-pin → WFLONG | `X_2ADC8_16P_4DAC8_WFLONG` |
| `%1111` | `%0110` | 4 ADC → WFLONG | `X_4ADC8_0P_4DAC8_WFLONG` |
| `%1111` | `%p111` | DDS/Goertzel SINC1 | `X_DDS_GOERTZEL_SINC1` |
| `%1111` | `%p111` (D[23]=1) | DDS/Goertzel SINC2 | `X_DDS_GOERTZEL_SINC2` |

# Appendix B: Symbol Quick Reference {#app-b}

## Mode Symbols

```
X_IMM_32X1_LUT            X_IMM_16X2_LUT            X_IMM_8X4_LUT
X_IMM_4X8_LUT             X_IMM_32X1_1DAC1          X_IMM_16X2_2DAC1
X_IMM_16X2_1DAC2          X_IMM_8X4_4DAC1           X_IMM_8X4_2DAC2
X_IMM_8X4_1DAC4           X_IMM_4X8_4DAC2           X_IMM_4X8_2DAC4
X_IMM_4X8_1DAC8           X_IMM_2X16_4DAC4          X_IMM_2X16_2DAC8
X_IMM_1X32_4DAC8          X_RFLONG_32X1_LUT         X_RFLONG_16X2_LUT
X_RFLONG_8X4_LUT          X_RFLONG_4X8_LUT          X_RFBYTE_1P_1DAC1
X_RFBYTE_2P_2DAC1         X_RFBYTE_2P_1DAC2         X_RFBYTE_4P_4DAC1
X_RFBYTE_4P_2DAC2         X_RFBYTE_4P_1DAC4         X_RFBYTE_8P_4DAC2
X_RFBYTE_8P_2DAC4         X_RFBYTE_8P_1DAC8         X_RFWORD_16P_4DAC4
X_RFWORD_16P_2DAC8        X_RFLONG_32P_4DAC8        X_RFBYTE_LUMA8
X_RFBYTE_RGBI8            X_RFBYTE_RGB8             X_RFWORD_RGB16
X_RFLONG_RGB24            X_1P_1DAC1_WFBYTE         X_2P_2DAC1_WFBYTE
X_2P_1DAC2_WFBYTE         X_4P_4DAC1_WFBYTE         X_4P_2DAC2_WFBYTE
X_4P_1DAC4_WFBYTE         X_8P_4DAC2_WFBYTE         X_8P_2DAC4_WFBYTE
X_8P_1DAC8_WFBYTE         X_16P_4DAC4_WFWORD        X_16P_2DAC8_WFWORD
X_32P_4DAC8_WFLONG        X_1ADC8_0P_1DAC8_WFBYTE   X_1ADC8_8P_2DAC8_WFWORD
X_2ADC8_0P_2DAC8_WFWORD   X_2ADC8_16P_4DAC8_WFLONG  X_4ADC8_0P_4DAC8_WFLONG
X_DDS_GOERTZEL_SINC1      X_DDS_GOERTZEL_SINC2
```

## Control Symbols

```
X_PINS_OFF    X_PINS_ON     X_WRITE_OFF   X_WRITE_ON
X_ALT_OFF     X_ALT_ON
```

## DAC Symbols

```
X_DACS_OFF      X_DACS_0_0_0_0    X_DACS_X_X_0_0    X_DACS_0_0_X_X
X_DACS_X_X_X_0  X_DACS_X_X_0_X    X_DACS_X_0_X_X    X_DACS_0_X_X_X
X_DACS_0N0_0N0  X_DACS_X_X_0N0    X_DACS_0N0_X_X    X_DACS_1_0_1_0
X_DACS_X_X_1_0  X_DACS_1_0_X_X    X_DACS_1N1_0N0    X_DACS_3_2_1_0
```

# Appendix C: Frequency Calculation Tables {#app-c}

## NCO Frequency Values

**Formula:** `frequency = $8000_0000 * (rate / clock)`

| Rate Ratio | Value | Notes |
|------------|-------|-------|
| 1:1 | `$8000_0000` | Every clock |
| 1:2 | `$4000_0000` | Half clock |
| 1:3 | `$2AAA_AAAB` | Add 1 for fractional |
| 1:4 | `$2000_0000` | Quarter clock |
| 1:5 | `$1999_999A` | Add 1 |
| 1:8 | `$1000_0000` | Eighth clock |
| 1:10 | `$0CCC_CCCD` | Tenth clock |
| 1:16 | `$0800_0000` | Sixteenth clock |

## Common Video Pixel Rates

| Resolution | Pixel Rate | At 250 MHz | At 300 MHz | At 320 MHz |
|------------|------------|------------|------------|------------|
| 640×480 | 25.175 MHz | `$0CE3_BCD4` | `$0ABD_C806` | `$0A11_EB86` |
| 640×480 | 25.000 MHz | `$0CCC_CCCD` | `$0AAA_AAAB` | `$0A00_0000` |
| 720×480 | 27.000 MHz | `$0DD2_F1AA` | `$0B85_1EB9` | `$0ACC_CCCD` |
| 800×600 | 40.000 MHz | `$147A_E148` | `$1111_1112` | `$1000_0000` |
| 1024×768 | 65.000 MHz | `$2147_AE15` | `$1BBB_BBBC` | `$1A00_0000` |
| 1280×720 | 74.250 MHz | `$2604_1894` | `$1FAE_147B` | `$1DB3_3334` |

Values are `$8000_0000 * pixel_rate / clock_frequency`, **truncated, then incremented by 1 whenever that division leaves a remainder** — the increment is required, not a refinement, and it is not the same as rounding to nearest: a remainder well below half still increments. Only three entries in this table divide exactly and take no increment — 25.000, 40.000 and 65.000 MHz, each at 320 MHz. Every other value here carries the +1. Two rates are listed for 640×480: 25.175 MHz is the VESA figure, and 25.000 MHz is the substitute §3.4 recommends on a 20 MHz crystal — ten cycles per pixel at 250 MHz, and what §15.1 runs.

# Appendix D: Troubleshooting Guide {#app-d}

## Symptom: No Output on Pins

**Check:**

1. D[23] = 1 (`X_PINS_ON` included in mode)
2. Pin group %ppp selects correct pins
3. Sub-pin selection matches target pins
4. DIR high and `OUT` low on every driven pin; **DRVL** does both (§11.0)

## Symptom: Corrupted Data from RDFAST

**Check:**

1. **RDFAST** executed before streamer command
2. Buffer start address long-aligned (4-byte, ends in `%00`) for wrap mode
3. Buffer size matches FIFO configuration
4. No other code reading from FIFO simultaneously

## Symptom: Streamer Stops Unexpectedly

**Check:**

1. Count field D[15:0] not zero
2. Command buffer has pending command (**XCONT**/**XZERO** issued)
3. No **XINIT #0,#0** executed

## Symptom: Phase Drift in Video

**Check:**

1. Use **XZERO** at line boundaries
2. NCO frequency matches pixel rate exactly
3. Total pixels per line equals timing specification

```{=latex}
\needspace{10\baselineskip}
```

## Symptom: DAC Output Incorrect

**Check:**

1. %dddd field selects correct routing
2. DAC channel matches pin LSBs
3. Pin configured for DAC mode

## Symptom: Goertzel Results Invalid

**Check:**

1. **`S[15:12]`, the summed-pins field, is not zero.** Zero sums nothing, so the accumulators never move and every magnitude reads as noise, with everything else correct and the loop running (§17.1)
2. **The input pin is RAW — do not enable it.** Goertzel reads a raw delta-sigma bitstream: **WRPIN** an ADC gain constant with the smart-pin mode field at `%00000`, and **leave DIR low**. A pin running a smart-pin mode puts its flag on IN, not the bitstream. That is the reverse of §9.2's scope-fed ADC modes, which read a smart pin's result and *do* require `DIRH` — so a pin configured the §9.2 way produces exactly this symptom (§17.1)
3. **Gain matches the coupling.** A high-gain constant such as `P_ADC_100X` saturates on a directly-wired signal and reads a constant; it suits a capacitively-coupled touch pad. A directly-coupled signal wants low gain (§17.1)
4. LUT contains signed sine/cosine values
5. Sample count adequate for frequency resolution
6. SINC2 amplitude reduced to ±10 to prevent overflow
7. **SINC2 only:** iteration count per Goertzel cycle is constant — periodic glitches mean a non-power-of-two rate; run at a power-of-two-relationship clock (e.g. 256 MHz for a 1 MHz target) or switch to SINC1 (§10.5)
8. **SINC2 only:** each result is the difference between two successive readings (§10.5)
9. **You compiled with `-d`.** Accumulators reading in the millions where you expect hundreds can be a `DEBUG` inside the measurement, not your signal — see §14.5

## Symptom: Measurements Change When You Add DEBUG

**Check:**

1. `DEBUG_COGS` is limiting debug to the cogs you actually watch, not the default all-eight (§14.5)
2. The streaming cog is excluded from that mask
3. No `DEBUG` runs between starting a measurement and reading its result
4. The measurement was re-taken *after* narrowing the mask — a run made under the default mask is not a baseline

# Index

```{=latex}
\indexletter{A}
```

- ADC sampling modes: [Chapter 9](#ch-9)
- Alignment (8-pin window base): [12.0](#sec-12-0), [12.2](#sec-12-2)
- Alternate bit order: [12.4](#sec-12-4)
- Architecture: [Chapter 2](#ch-2)

```{=latex}
\indexletter{B}
```

- Block diagram: [2.1](#sec-2-1)

```{=latex}
\indexletter{C}
```

- CFRQ parameter: [15.0](#sec-15-0)
- Clock accuracy: [3.5](#sec-3-5)
- CMOD register: [15.0](#sec-15-0), [15.2](#sec-15-2)
- COGID (in a pin's mode word): [11.0](#sec-11-0)
- Color matrix (Y/I/Q): [15.0](#sec-15-0)
- Colorspace converter: [15.0](#sec-15-0), [15.3](#sec-15-3)
- Command structure: [Chapter 4](#ch-4)
- Composite video: [15.0](#sec-15-0), [15.3](#sec-15-3)
- Count field: [4.6](#sec-4-6)

```{=latex}
\indexletter{D}
```

- DAC channels: [Chapter 11](#ch-11)
- DAC mode configuration: [11.0](#sec-11-0)
- DAC pin mapping: [11.2](#sec-11-2)
- DAC routing table: [11.1](#sec-11-1)
- DAC symbols: [13.3](#sec-13-3)
- DDS mode: [Chapter 10](#ch-10)
- DDS waveform generation: [17.2](#sec-17-2)
- Debug interrupt: [14.5](#sec-14-5)
- DEBUG_COGS: [14.5](#sec-14-5)
- Debugging streamer code: [14.5](#sec-14-5)
- DIRH (pin drive enable): [11.0](#sec-11-0)
- Double buffering: [18.1](#sec-18-1)
- DVI forward/reverse: [15.2](#sec-15-2)

```{=latex}
\needspace{5\baselineskip}
\indexletter{E}
```

- Enable control: [12.3](#sec-12-3)
- Events: [Chapter 14](#ch-14)

```{=latex}
\indexletter{F}
```

- Frequency calculation: [3.2](#sec-3-2), [3.4](#sec-3-4), [Appendix C](#app-c)
- Function generator: [17.2](#sec-17-2)

```{=latex}
\indexletter{G}
```

- GETXACC: [4.7](#sec-4-7), [10.6](#sec-10-6)
- Goertzel frequency detection: [17.1](#sec-17-1)
- Goertzel mode: [Chapter 10](#ch-10)

```{=latex}
\indexletter{H}
```

- HDMI output: [15.2](#sec-15-2)
- Hub FIFO: [Chapter 6](#ch-6)

```{=latex}
\indexletter{I}
```

- Immediate modes: [Chapter 5](#ch-5)

```{=latex}
\indexletter{J}
```

- Jitter (per-pixel): [3.4](#sec-3-4), [3.5](#sec-3-5)

```{=latex}
\indexletter{L}
```

- Loop size (DDS/Goertzel): [10.3](#sec-10-3)
- Luma/chroma separation: [15.0](#sec-15-0), [15.3](#sec-15-3)
- LUT setup: [5.1](#sec-5-1), [10.4](#sec-10-4)
- LUT window: [10.3](#sec-10-3)

```{=latex}
\indexletter{M}
```

- Mode encoding table: [Appendix A](#app-a)
- Mode field: [4.2](#sec-4-2)
- Mode symbols: [13.1](#sec-13-1)
- Modulation (phase offset): [10.3](#sec-10-3)
- Modulator (colorspace): [15.0](#sec-15-0)
- Multi-cog: [18.2](#sec-18-2)

```{=latex}
\needspace{5\baselineskip}
\indexletter{N}
```

- NCO: [Chapter 3](#ch-3)

```{=latex}
\indexletter{O}
```

- Oscillator (TCXO): [3.5](#sec-3-5)

```{=latex}
\indexletter{P}
```

- `P[1]` (literal-transmit bit): [15.2](#sec-15-2)
- `P_CHANNEL`: [11.0](#sec-11-0), [13.4](#sec-13-4)
- Phase offset (`%T`): [10.3](#sec-10-3)
- Pin field (positional, mode-specific): [12.0](#sec-12-0)
- Pin group selection: [12.1](#sec-12-1)
- Pin selection: [Chapter 12](#ch-12)
- `pin<<17` idiom: [12.0](#sec-12-0), [13.4](#sec-13-4)
- Pixel rate: [3.4](#sec-3-4)

```{=latex}
\indexletter{R}
```

- RDFAST modes: [Chapter 6](#ch-6)
- RGB modes: [Chapter 7](#ch-7)

```{=latex}
\indexletter{S}
```

- S-Video: [15.0](#sec-15-0), [15.3](#sec-15-3)
- `S[11:0]` (loop size and LUT window): [10.3](#sec-10-3)
- SETCMOD: [15.0](#sec-15-0), [15.2](#sec-15-2)
- SETCY / SETCI / SETCQ / SETCFRQ: [15.0](#sec-15-0)
- SETDACS: [11.0](#sec-11-0), [11.1](#sec-11-1)
- SETSCP: [9.1](#sec-9-1)
- SETXFRQ: [3.3](#sec-3-3), [4.7](#sec-4-7)
- Signal processing: [Chapter 17](#ch-17)
- SINC1/SINC2: [10.5](#sec-10-5)
- Smart pin coordination: [18.3](#sec-18-3)
- SPI: [Chapter 16](#ch-16)
- Sub-pin selection: [12.2](#sec-12-2)
- Symbol composition: [13.4](#sec-13-4)
- Symbols quick reference: [Appendix B](#app-b)

```{=latex}
\indexletter{T}
```

- TCXO: [3.5](#sec-3-5)
- TMDS encoding: [15.2](#sec-15-2)
- Troubleshooting: [Appendix D](#app-d)

```{=latex}
\indexletter{V}
```

- VGA output: [15.1](#sec-15-1)
- Video output: [Chapter 15](#ch-15)

```{=latex}
\indexletter{W}
```

- WAITXFI: [14.2](#sec-14-2)
- WRFAST modes: [Chapter 8](#ch-8)
- WRPIN (pin mode configuration): [11.0](#sec-11-0)

```{=latex}
\indexletter{X}
```

- XCONT: [4.7](#sec-4-7)
- XINIT: [4.7](#sec-4-7)
- XSTOP: [4.7](#sec-4-7)
- XZERO: [4.7](#sec-4-7)


