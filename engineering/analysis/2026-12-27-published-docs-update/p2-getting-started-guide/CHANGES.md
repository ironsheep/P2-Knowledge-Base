# Getting Started Guide: changes from v1.0.4 to v1.0.5

Page numbers are the updated PDF's. `.yaml` paths are under `deliverables/ai/P2/`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.0.5, December 2026 | New version |
| 2 | 4, 16, 23, 25 | Sources, Chapters 2 and 3, Where to Next | *Spin2 Language Documentation* replaces *Spin2 Reference Manual*. Conventions shortened, so its last line no longer sits alone on a page | Our Spin2 Reference Manual is not published |
| 3 | 6, 8 | Figures 2 and 3 | The wait for a hub turn is at most 7 clocks, not 8. Cog RAM and LUT take 2 to 3 clocks | `architecture/hub.yaml`, `architecture/lookup_ram.yaml` |
| 4 | 8 | P1 note, Memory | LUT sharing: an even/odd pair of cogs, by writes; the released text said "adjacent cogs" | `architecture/lookup_ram.yaml` |
| 5 | 8 | The egg beater | The wait depends on the rotation, not on what other cogs do | `architecture/cog.yaml`, `architecture/hub.yaml` |
| 6 | 10 | Events | "The CORDIC finished" removed: there is no such event | `architecture/event_system.yaml` |
| 7 | 11 | The clock | Fast internal oscillator: typically 24 MHz, from 20 to 30 | `architecture/clock_system.yaml` |
| 8 | 11, 12 | Booting | "The first few milliseconds" replaced: the ROM can listen for a tenth of a second or up to a minute | `architecture/boot-rom/boot-pattern-selection.yaml` |
| 9 | 14, 17 | Six kinds of blocks, PASM2 | A program that is all PASM2 has no `PUB` | `language/spin2/constructs/blocks.yaml` |
| 10 | 15 | Values and names | New: the comments under a method header, and `@param` | The programs now have them |
| 11 | 16, 23 | Objects | `serial.start` gets its missing mode argument | `guides/spin2-getting-started.yaml` |
| 12 | 18–22 | All programs | Timings and stack sizes named; methods documented | Our Spin2 authoring standard |
| 13 | 19 | Your first program | **The board check is a table**: LED pins, and which level lights the LED, for three boards. New: the LED DIP switch, usually off on a new module; P57 on the 32MB Module; the Eval Board's reversed LEDs | `hardware/edge-standard-module.yaml`, `hardware/edge-32mb-module.yaml`, `hardware/p2-eval-board.yaml` |
| 14 | 20 | Adding a second cog | A failed `cogspin` is tested with `< 0`; a test for −1 never succeeds | `language/spin2/methods/cogspin.yaml` |
| 15 | 21 | Sharing data | A long is read whole only when it is aligned; `ALIGNL` | `architecture/hub.yaml` |
| 16 | 22 | Spin2 or PASM2? | Two bullets and a P1 note shortened; no fact changed | Keeps the listing on one page |
| 17 | 4, 7, 9, 11, 17, 21, 23, 25 | References | *P2 Assembly Language Reference Manual* and *P2 Assembly Programming* called by their published titles | Read-through, 2026-12-30 |
| 18 | 16, 23 | The two serial examples | Pins, mode and baud rate are named constants | Read-through: the Conventions promise them |
| 19 | 13, 20, 21 | Kinds of block, `PUB`/`PRI`, locks | "Six kinds of block"; the `PUB`/`PRI` split is no longer called the run-time model; locks work "much as" on the P1 | Read-through |
| 20 | 9, 10, 14, 23 | Ordinary words | "call" in lower case; "self-contained" and "hand-code" without a stray space | Shared filter, and two source line breaks |

Also in this version: three wording edits made after v1.0.4 and not released until now ("a real P2 program" and
similar, pages 12, 16 and 23).

Nothing was run on hardware.
