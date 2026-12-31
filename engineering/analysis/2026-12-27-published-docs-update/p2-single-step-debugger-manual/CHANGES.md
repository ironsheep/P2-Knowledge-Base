# Single-Step Debugger Manual: changes from v1.0.2 to v1.0.3

Page numbers are the updated PDF's. `.yaml` paths are under `deliverables/ai/P2/`. *v55* is Parallax's Spin2
Language Documentation.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.0.3, December 2026 | New version |
| 2 | 6 | What you can observe | The heat map note points to Chapter 3 | It pointed to Chapter 4, which does not cover it |
| 3 | 9 | Step 1 | New: the debugger needs at least 10 MHz from the crystal or oscillator. With no clock set, a DEBUG build runs at 20 MHz; `_rcfast` and `_rcslow` do not compile | `language/spin2/debug-commands/debug.yaml`, `language/spin2/constants/special-configuration-symbols.yaml`; reworded in your review, 2026-12-28; compiled with `pnut-ts` |
| 4 | 11 | Opening automatically | New: after `DEBUG_MAIN`, `DEBUG` statements do nothing until **D** is pressed | `language/spin2/constants/special-configuration-symbols.yaml` |
| 5 | 11, 12 | What it costs | New section: the top 16 KB of hub RAM, P62 and P63, lock 15, an interrupt at each cog start | `language/spin2/debug-commands/debug-strategy-guide.yaml`, `language/spin2/constants/special-configuration-symbols.yaml` |
| 6 | 20 | Status strip | C and Z stand as they are before the highlighted instruction | They were described as its result; `architecture/debug_interrupt.yaml` |
| 7 | 23, 41 | Call stack | It follows PASM `call` and `ret`; Spin2 method calls use hub RAM | `language/spin2/methods/cogspin.yaml` |
| 8 | 27 | Your First Session | **New program, in PASM.** The Spin2 one could not show what the chapter promised: a step there is one instruction of the interpreter | Same source as 7 |
| 9 | 28 | Your First Session | **Click MAIN before stepping, and DEBUG before resuming.** The released text said MAIN is armed from the start, so its first press of Space would have run on instead of stepping. Expected values given; new paragraph on Spin2 | v55; not in the `.yaml` files (F-843) |
| 10 | 35 | The kinds of breakpoint | New: which condition is armed when the window opens | v55 (F-843) |
| 11 | 36 | The kinds of breakpoint | DEBUG combines only with INIT; the released text told the reader how to arm it with others | v55 (F-843) |
| 12 | 38 | Memory | LUT: the other cog of the pair can write into it after `SETLUTS #1` | `architecture/lookup_ram.yaml` |
| 13 | 40 | Special registers | PA and PB: `CALLD` return, `CALLPA`/`CALLPB` parameter, `LOC` address | `architecture/cog.yaml`; Figure 7.1 already said so |
| 14 | 42 | PASM-level debugging | The example ends in a loop, `b` has a value, and MAIN is clicked before stepping | Execution ran on into the data; `guides/spin2-getting-started.yaml` |
| 15 | 42 | Multi-cog debugging | The example sets the clock; the LED pin for a 32MB Module is given | `hardware/edge-standard-module.yaml`, `hardware/edge-32mb-module.yaml` |
| 16 | 44 | Debugging interrupts | New caution: a `DEBUG` can stop a repeating smart-pin interrupt for good | `language/spin2/debug-commands/debug-strategy-guide.yaml` |
| 17 | 45 | Display windows | The spectrogram is listed; output starts with the cog number | `language/spin2/statements/debug.yaml`, `language/spin2/debug-commands/debug.yaml` |
| 18 | 46 | Troubleshooting | Two new rows | 4 and 5 |

Nothing was run on hardware. The manual ships no program files; `firststep.spin2` is typed in by the reader.
