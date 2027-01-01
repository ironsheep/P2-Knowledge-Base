# PNut-Term-TS User Guide: changes from v1.0.1 to v1.0.2

Page numbers are the updated PDF's. `.yaml` paths are under `deliverables/ai/P2/`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.0.2, December 2026 | New version |
| 2 | 8 | A downloader | A flashed program runs at power-up when the board is set to boot from flash | `architecture/boot-rom/boot-pattern-selection.yaml` |
| 3 | 10, 16, 33, 34, 38, 41 | Example commands | File name `check.bin`; a few comments reworded. The released pages print `TEST.bin`, "AND run" and "SKIP ahead" (page 12), because the code coloring puts words that are also instructions in capitals. On Linux a file name in the wrong case fails | Seen on the pages |
| 4 | 13 | The toolbar | New: a reset ends a program that was loaded into RAM | `architecture/boot-rom/_index.yaml` |
| 5 | 16 | RAM or flash | A RAM program is lost at a reset too; the FLASH switch on a P2 Edge Module | `architecture/boot-rom/_index.yaml`, `boot-pattern-selection.yaml` |
| 6 | 17 | Resetting the P2 | Turn off the startup reset whenever the running program was loaded into RAM | Same as 4 |
| 7 | 18 | Two baud rates | The boot ROM measures the character `>`, before the first command and through the download | `architecture/serial_loader.yaml` |
| 8 | 18 | The serial baud rate | New: `DEBUG_DELAY = 500` when a slower `DEBUG_BAUD` loses the first messages | `language/spin2/constants/special-configuration-symbols.yaml` |
| 9 | 22 | The Serial Terminal | 8N1 is the framing of `debug()` and the boot loader; a program's own serial code can use another | `architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml` |
| 10 | 23 | Window types | PLOT is a drawing canvas | `language/spin2/debug-displays/plot.yaml` |
| 11 | 26 | SAVE | `SAVE` needs a file name; without one nothing is written | `language/spin2/statements/debug.yaml` |
| 12 | 27 | The Single-Step Debugger | It opens at a `DEBUG` with nothing in parentheses | `language/spin2/debug-commands/debug.yaml` |
| 13 | 34, 38, 41 | End marker | `DEBUG_END_SESSION` ends the session in quotes, as text, or without them, as Spin2's constant. Your own phrase is sent as text | Your review, 2026-12-28; `language/spin2/constants/debug-end-session.yaml` |
| 14 | 39, 46 | The Architect's Guide | Agents are its Part IV; the released text says Part 3 | That guide was reordered in its v1.1.0 |
| 15 | 43 | Troubleshooting | Two new entries: a flashed program that does not start, and no `debug()` output at all | `architecture/boot-rom/boot-pattern-selection.yaml`, `language/spin2/debug-commands/debug-new-user-guide.yaml` |
| 16 | 43 | Troubleshooting | Framing can also come from a P2 program's own serial code | Same as 9 |
| 17 | 44 | Troubleshooting | "A the" is now "The" | Typing error |
| 18 | 7, 8, 12, 13, 14, 22, 43 | Where output appears | `debug()` text goes to the Debug Logger and the log file, never to the terminal, which shows plain serial text. The released pages say both | Your answer of 2026-12-28; the tool's logging feed says the same |
| 20 | 15 | When output arrives faster | The tool's message prints "not shown", as the tool writes it, not "NOT shown" | Same cause as 3; your review, 2026-12-28 |
| 19 | 13, 22 | Show Cog Prefixes | The sentence saying it tags terminal lines with their cog is gone, because lines with a cog number go to the Debug Logger. The setting stays in the tables | Follows from 18; the feed does not say what the setting affects |

Found and not changed:

- None.

Nothing was run on hardware, and no command was run with the tool. The guide ships no program files.
