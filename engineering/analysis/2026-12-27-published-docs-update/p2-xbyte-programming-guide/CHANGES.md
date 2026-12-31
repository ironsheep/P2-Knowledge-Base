# P2 Interpreters & Emulators Guide: changes from v1.1.2 to v1.1.3

Page numbers are the updated PDF's. `.yaml` paths are under `deliverables/ai/P2/`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.1.3, December 2026 | New version |
| 2 | 10, 20, 43, 54, 69, 87, 100 | 3.2, 9.2 and every place that repeats the figure | XBYTE saves 5 clocks on every bytecode: 13 clocks in software against 8, comparing whole loops. The old text compared 9 with 6, which leaves out the software loop's return | `architecture/xbyte_engine.yaml` |
| 3 | 11, 58 | In brief, 10.2 | The mode operand carries four choices, not three | `architecture/xbyte_engine.yaml` |
| 4 | 21, 57–59 | 3.4, 10.1, 10.3 | `_RET_ SETQ` starts the engine; `SETQ2` belongs in a handler. In a block move, `SETQ2` moves LUT and `SETQ` moves cog registers | `architecture/xbyte_engine.yaml`, `language/pasm2/setq2.yaml` |
| 5 | 22 | 3.4 | A cog running Spin2 has only LUT `$000`–`$00F` free, so the engine needs a PASM2 cog | `language/pasm2/wrlut.yaml` |
| 6 | 23 | FIFO row | `SETQ` block moves do not use the FIFO | `language/pasm2/setq2.yaml` (a block moves beside the FIFO, giving way when both need the same hub slice) |
| 7 | 24–26, 42, 102 | 4.1–4.3, 20.1 | `SKIPF` charges 2 clocks when it skips the first instruction after it, and for every 8th in a row; in hub code it acts as `SKIP` | `language/pasm2/skipf.yaml` |
| 8 | 27 | 4.5 | Which calls suspend the pattern (`CALL`, `CALLPA`, `CALLPB`) and which do not. Where a jump picks the pattern up | `language/pasm2/skipf.yaml` |
| 9 | 28, 29 | 4.5 | Bit 10 of a table entry is spare only in a loop you write yourself. An eight-instruction body uses pattern bits [17:10] | `architecture/xbyte_engine.yaml`, `language/pasm2/execf.yaml` |
| 10 | 31, 103 | 5.1, 20.3 | A block count makes `RDFAST` wrap, from a long-aligned start. The 16-clock wait also covers the first `RFBYTE` | `language/pasm2/rdfast.yaml` |
| 11 | 33, 65, 88, 104 | 5.4, 12.3, 17.4, 21 | `PB` is fixed at dispatch; `GETPTR` gives the position after operands are read | `architecture/xbyte_engine.yaml`, `language/pasm2/getptr.yaml` |
| 12 | 42, 86, 87, 89 | 7.4, 17.2, 17.3, 17.6 | `JATN` costs two clocks when nothing is waiting | `language/pasm2/jatn.yaml` |
| 13 | 43, 55, 56, 100 | 7.4, 9.4, 19.7 | Interrupts work beside the engine. What the interrupt routine must leave alone, what it must save, and what a `REP` fence does not cover | `architecture/xbyte_engine.yaml`, `language/pasm2/rep.yaml`, `architecture/interrupts.yaml` |
| 14 | 49, 50 | 8.5 | The Z80 `ADD` takes its carry from bit 8, and the text says what the example leaves out | `language/pasm2/add.yaml` |
| 15 | 50, 54, 62, 63 | 8.5, 9.3, 11.4, 11.5 | The F bit writes C and Z from the table index, which is not always the bytecode's low bits. The example no longer uses a reserved word as a register name | `architecture/xbyte_engine.yaml` |
| 16 | 61, 62, 104, 107 | 11.2, 11.3, 21, App. A | Where each compressed group's entry sits in LUT, with a worked table | `architecture/xbyte_engine.yaml` |
| 17 | 64 | 12.1 | New rule: leave the FIFO to the stream, or re-point it before returning | `architecture/xbyte_engine.yaml` |
| 18 | 66, 81, 115 | 12.4, 15.6, App. D | A leftover `$1FF` restarts the engine at an ordinary `RET` | `architecture/xbyte_engine.yaml` |
| 19 | 69 | 13.3 | The landing pad is 21 `NOP`s, and the text names the table modes the loop covers | `architecture/xbyte_engine.yaml` (the 21-NOP landing strip) |
| 20 | – | Three programs | Withdrawn: the programs' clock line is as released | Your review, 2026-12-29 |
| 21 | 79, 80 | 15.5 listing | Comments that read "x variable", "x branch" and "x counted loop" say "a" again | Typing fault in the released program |
| 22 | 86–89 | 17.1–17.5 | A guest interrupt that arrives while interrupts are off is remembered, and `EI` checks for it. Where to put the poll | `language/pasm2/jatn.yaml` (testing the flag clears it) |
| 23 | 102, 108 | 20, App. B | Waiting `RDFAST` takes 10 to 17 clocks plus any `WRFAST` finish; `EXECF` takes 4 | `language/pasm2/rdfast.yaml`, `language/pasm2/execf.yaml` |
| 24 | 115 | App. D | The `PB` remedy steps past any operand bytes first | `architecture/xbyte_engine.yaml` |
| 25 | 25, 69, 74, 92, 96 | Page layout | Lead-ins and short listings stay together | Seen on the pages |
| 26 | throughout | Wording | Plainer wording: about 235 passages lose lead-ins that only announce a point, denials of things nobody claimed, and figures of speech. The facts are the same. Two code comments and two table cells are reworded. Eleven headings change: 2.5, 4.5, 8.5, 9.4, 13.3, 13.4, 15.6, 17.2, 17.3, 18.4 and C.8. The front matter has two small rewordings. Every passage is in `WORDING.md`, before and after | Your review, 2026-12-28 |

Found and not changed:

- `architecture/xbyte_engine.yaml` says a handler must not call hub code, then gives the restart that makes it work.
  The guide already teaches the restart (12.3). The `.yaml` wording is F-846 in the register.

The three programs shipped with the guide compile with pnut-ts 1.55.13 and pass our coding standard. None of the new
or changed code was run on hardware. A second reader checked the changed code and text against the `.yaml` files; the
points confirmed are fixed.
