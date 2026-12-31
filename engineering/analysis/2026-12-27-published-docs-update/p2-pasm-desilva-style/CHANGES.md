# P2 Assembly Programming (deSilva Tutorial): changes from v3.0.10 to v3.0.11

Page numbers are those of the second v3.0.11 build (175 pages). The third build differs by a page or two after Chapter 6. `.yaml` paths are under `deliverables/ai/P2/`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 3.0.11, December 2026 | New version |
| 2 | 12, 78, 86, 129, 139 | Preface, Ch 7, 8, 13, 14 | Companion manuals go by their published names, and smart pins are promised for Chapter 14 | `PUBLICATION-ROSTER.md` |
| 3 | 28, 34 | Ch 2 | The two multi-cog programs set their clock. Chapter 1's clock text is as released | Your review, 2026-12-29 |
| 4 | 16, 17, 21 | Ch 1 | The Eval Board's LEDs light when the pin is low | `hardware/p2-eval-board.yaml` |
| 5 | 17, 20, 26 | Ch 1, 2 | The 512 longs a program loads into are registers; the LUT is a separate 512 | `architecture/cog.yaml` |
| 6 | 22 | Ch 1 | A restarted cog still holds old LUT contents, hardware stack and some event flags | `architecture/cog_state.yaml` |
| 7 | 23 | Ch 1 | With no cog free, Spin2's `COGINIT()` returns `$8000_000F`: test for `< 0` | `language/spin2/methods/coginit.yaml` |
| 8 | 27 | Hub figure (redrawn) | The longest wait for a hub turn is 7 clocks, not 8 | `architecture/hub.yaml` |
| 9 | 28, 29 | Ch 2 multi-cog blinker | One cog for each LED on the board, each with its own delay; how to use more LEDs, and which pins to keep away from | `hardware/hardware-compatibility-matrix.yaml` |
| 10 | 34 | Ch 2 counter exercise | The counters have hub longs of their own, and seven cogs are free, not eight | `language/spin2/methods/coginit.yaml` |
| 11 | 42 | Ch 3 `send_byte` | Waits on the transmitter's busy flag, which `RDPIN` returns in C | `architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml` |
| 12 | 44 | Ch 3 | A symbol may be 30 characters long | `language/fundamentals/identifier-rules.yaml` |
| 13 | 47, 48 | Ch 3 | The register is declared `long 0`, and `RES` goes at the very end | `language/pasm2/res.yaml` |
| 14 | 49 | Ch 3 | `FILE` takes a bare name from the source file's folder | `language/spin2/assembly-directives/file.yaml` |
| 15 | 50 | Ch 3 | The `STRING` and `LSTRING` example shows what each one stores | `language/spin2/methods/string.yaml`, `language/spin2/methods/lstring.yaml` |
| 16 | 52, 58 | Ch 3, 4 | The fast copy ends in `ret`; a plain `#` count reaches 511, so 512 longs move at a time | `language/pasm2/concepts/setq_block_ops.yaml` |
| 17 | 63, 74, 76 | Ch 5, 7 | CORDIC results are held, not queued: read them at the pace you issued them | `architecture/cordic.yaml` |
| 18 | 67 | Ch 6 | The logarithm is base 2; C after a compare is worded as a borrow | `language/pasm2/qlog.yaml` |
| 19 | 75, 76 | Ch 7 tone generator | Centers its output for the DAC, scales the volume in two steps and keeps to 48 kHz | `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml` |
| 20 | 80 | Ch 8 | `DRVNOT … WCZ` returns the old OUT bit | `language/pasm2/drvnot.yaml` |
| 21 | 88, 124 | Ch 9, 13 | In a cog running Spin2 only the first 16 LUT longs are free | `language/pasm2/wrlut.yaml` |
| 22 | 90 | Ch 9 streamer | `SETXFRQ` takes a fraction of the clock, and the pins must be outputs | `language/pasm2/setxfrq.yaml` |
| 23 | 91 | Ch 9 FIFO | A block is 64 bytes, and a wrapping buffer starts on a long boundary | `language/pasm2/rdfast.yaml` |
| 24 | 94, 96, 97, 119, 122, 166 | Ch 9, 10, 12, 13, App. A | Hub reads take 9–16 clocks and writes 3–10; from hub code, 9–26 and 3–20 | `architecture/hub.yaml` |
| 25 | 100 | Ch 10 | A plain `jmp` reaches anywhere in hub | `language/pasm2/concepts/branch_addressing.yaml` |
| 26 | 107, 144 | Ch 11, 15 | `IJMPx` is set before its interrupt is enabled | `architecture/interrupts.yaml` |
| 27 | 110 | Ch 11 | The button watcher runs in its own cog, so it has its own `org 0` | `language/pasm2/concepts/cog_hub_execution.yaml` |
| 28 | 115–117 | Ch 12 | Clocks per long for each copy loop, and the block copy must fit its buffer | `architecture/hub.yaml` |
| 29 | 120 | Ch 12 | Subtracting two counts works for intervals shorter than one wrap | `language/pasm2/getct.yaml` |
| 30 | 124, 127 | Ch 13 | The reader clears the ready flag first, because the LUT keeps old values | `architecture/cog_state.yaml` |
| 31 | 131, 138 | Ch 14 | Continuous synchronous transmit wants its first word while DIR is low | `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml` |
| 32 | 133, 141, 144, 147 | Ch 14, 15 | Waits on a smart pin ask whether IN is high (`%110`), so a byte that came early is not missed | `language/pasm2/setse1.yaml` |
| 33 | 135 | Ch 14 ADC | Waits for each sample and discards the first two | `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` |
| 34 | 136, 138 | Ch 14 PWM | Examples set both the frame length and the clocks per step; the output is on or off, not a sawtooth or triangle | `architecture/smart-pins/smart-pin-01001-pwm-sawtooth.yaml` |
| 35 | 142 | Event-mode figure (redrawn) | `%000` is a LUT or lock event, `%10x` is IN low, `%11x` is IN high, as in the table beside it | `language/pasm2/setse1.yaml` |
| 36 | 144 | Ch 15 | `EVENT_XMT` means the streamer took an `XCONT` or `XZERO` | `architecture/event_system.yaml` |
| 37 | 146, 148, 149, 151 | Ch 15 | When to arm an edge event, and when clearing an old one loses a byte | `architecture/event_system.yaml` |
| 38 | 154, 155 | Ch 16 ring buffer | Waits when full or empty, and needs no lock for one writer and one reader | `architecture/hub.yaml` |
| 39 | 171 | App. A | The Serial Host and Serial Device boards are USB boards | `hardware/addon-serial-host.yaml`, `hardware/addon-serial-device.yaml` |
| 40 | 72, 73, 83, 92, 93, 99, 110, 118, 160 | Your Turn boxes | Goal, Hint and Success Check each have a line of their own | They ran together on the page |
| 41 | throughout | Page layout | Lead-ins stay with their listings, and short listings stay in one piece. Four pages longer | Seen on the pages |
| 42 | 12, 16, 33, 35, 55, 78, 131 | throughout | Plainer wording in 8 places: denials of things nobody claimed ("This isn't accident - it's philosophy") are gone. The spoken lead-ins and playful images stay | Your review, 2026-12-28 |
| 43 | 67, 78, 126 | Ch 6, 7, 13 | Three mistakes in the released text: rotating a point takes four instructions, not three; CORDIC hardware is not unique to the P2; the streamer setup is in the *P2 Streamer Programming Guide* | Your ruling, 2026-12-28 |
| 44 | 23, 36, 43, 68, 70, 128, 136, 143, 150, 159, 164 | Page layout | Faults older editions had too: the `WRPIN` and instruction figures no longer overlap, tables stand clear of the label above, no gaps inside lists, Table 15.1 has a title, no line runs over or starts with a stray space | Seen on the pages |
| 45 | throughout | Page layout | Found by looking at every page, all in older editions too: comments in about thirty listings line up, long headings break between words, the contents page no longer leaves one entry alone, list items stay whole at the foot of a page | Seen on the pages |
| 46 | throughout | Page layout, third build | Medicine Cabinet and Your Turn boxes start where they fall and split between patterns, so no page is left half empty; every split listing says that it continues; no one or two lines stand alone on a page | Seen on the pages |
| 47 | Ch 15 | Smart Pin Events, Pin Edge Events | The two sections come right after Event Modes, ahead of the interrupt constants. One phrase names the Event Modes table | A page held one short table |

The three programs shipped with the tutorial compile with pnut-ts 1.55.13 and pass our coding standard. Ten rewritten
listings were compiled as fragments. None of the new or changed code was run on hardware. A second reader checked the
changed code and text against the `.yaml` files; its seven points are fixed.
