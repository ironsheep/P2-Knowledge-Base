# P2 Debug Window Manual: changes from v1.1.5 to v1.1.6

Page numbers are the updated PDF's. `.yaml` paths are under `deliverables/ai/P2/language/spin2/` unless they start with `hardware/`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.1.6, December 2026; the contents box lists Control & Status Panels | New version; Chapter 15 was missing from the box |
| 2 | 18 | Ch 2 | New: `_clkfreq` alone is enough on the P2 Edge and the P2 Eval Board, and when another board needs one more line. A DEBUG build with no clock set runs at 20 MHz. The programs' clock line is as released | `architecture/clock_system.yaml`; your review, 2026-12-29 |
| 3 | 11, 19, 21, 22, 31, 40, 55, 57, 59, 61, 66, 73, 83, 84, 85, 94, 104, 113, 120, 126, 128, 132, 133, 134, 138, 140, 141, 143, 145, 147, 148 | Every program | One-letter names became words, in the listing, the file and the text | Our Spin2 authoring standard |
| 4 | 12, 19, 20, 26, 27, 32 | Ch 1, 2, 3 | Inside single quotes a value is text; outside them it is a number, whichever formatter sends it | `statements/debug.yaml` |
| 5 | 12 | Ch 1 | The name `BOOL_` needs `{Spin2_v45}`; the short form does not | `statements/debug.yaml` |
| 6 | 13, 30, 56, 72, 113, 164 | `SAVE` | What may stand between `SAVE` and the filename | `debug-displays/term.yaml` |
| 7 | 14 | Ch 1 | The log file is written only when `DEBUG_LOG_SIZE` is set | `constants/debug-end-session.yaml`, `constants/special-configuration-symbols.yaml` |
| 8 | 17 | Ch 2 | Without `-d` the expressions inside `DEBUG()` are not run either | `statements/debug.yaml` |
| 9 | 20 | Ch 2 | `??` needs a non-zero starting value | `operators/op_rand.yaml` |
| 10 | 21 | Ch 2 | `DEBUG_BAUD` defaults to `DOWNLOAD_BAUD` | `constants/special-configuration-symbols.yaml` |
| 11 | 29 | Ch 3 color | Control codes go before a color; `BLACK` and `WHITE` take no brightness; the host must be v52 or later | `debug-displays/term.yaml` |
| 12 | 24, 31 | Ch 3 dashboard | Labels print in their own color pair; the caption says the figure uses `BACKCOLOR WHITE` | `debug-displays/term.yaml` |
| 13 | 34, 37, 39, 40 | Ch 4 `RATE` | A single pixel needs `RATE 1`; `TRACE` and `CLEAR` reset `RATE`; how to see a frozen picture again | `debug-displays/bitmap.yaml` |
| 14 | 34 | Ch 4 `SPARSE` | A numeric color is read through the color mode set so far | `debug-displays/bitmap.yaml` |
| 15 | 36, 38 | Ch 4 | Resend the pixels after a new palette; the one-bit example loads its palette | `debug-displays/bitmap.yaml` |
| 16 | 38 | Ch 4 `SET` | A pixel sent to an out-of-range position does not appear | `debug-displays/bitmap.yaml` |
| 17 | 38, 41, 42, 70, 76, 130, 135, 165, 166 | Ch 4, 6, 13, App. B | Values travel as text, so 32 samples per element is not 32 times fewer bytes | `statements/debug.yaml` |
| 18 | 46, 47 | Ch 5 polar | The cursor returns to the center before each spoke | `debug-displays/plot.yaml` |
| 19 | 51 | Ch 5 text | Hosts differ on alignment `%10` and `%11`; centered is the same in both | `debug-displays/plot.yaml` |
| 20 | 52 | Ch 5 `OPACITY` | `256` wraps to 0 for everything drawn after it | `debug-displays/plot.yaml` |
| 21 | 52, 146 | Ch 5, 15 | `LAYER` and `CROP` need a recent host, not a version line in the source | `debug-displays/plot.yaml` |
| 22 | 53, 54 | Ch 5 | `CROP` counts from the upper left; a sprite's upper-left corner lands on the cursor | `debug-displays/plot.yaml` |
| 23 | 61, 62 | Ch 5 strip chart | It is a PI loop and it does not overshoot | The program's own arithmetic |
| 24 | 65 | Ch 6 figure | Caption names the SPI bus it shows | The figure |
| 25 | 67, 68 | Ch 6 | Default text size 10; the window is wider than its plot area; only a numeric color needs a count | `debug-displays/logic.yaml` |
| 26 | 71, 72, 75 | Ch 6 trigger | The mask counts bits, not channels; the window is blank until the first trigger; holdoff and `RATE` with a trigger | `debug-displays/logic.yaml` |
| 27 | 73, 74 | Ch 6 SPI example | Triggers on `CS` falling and re-arms in time for the next frame | `debug-displays/logic.yaml` |
| 28 | 77, 78, 79, 159 | Ch 7, App. A | SCOPE channels go in a second message | `debug-displays/scope.yaml` |
| 29 | 81, 84, 88 | Ch 7 trigger | The window is blank until the first trigger, and has no single-shot mode | `debug-displays/scope.yaml` |
| 30 | 85, 86, 87 | Ch 7 glitch | Text and caption describe the neighboring spikes the frame shows | `debug-displays/scope.yaml`; the figure |
| 31 | 91, 96, 99 | Ch 8, 9 | Default text size 10; pairs go outside quotes, and `udec_` spoils a negative value | `debug-displays/scope_xy.yaml` |
| 32 | 101, 102 | Ch 9 | Without `LOGSCALE`, set full scale to the signal; the two-channel example does, with tones in bins 20 and 60 | `debug-displays/fft.yaml` |
| 33 | 97, 104, 105, 106 | Ch 9 tones | The three tones land in bins 32, 64 and 96; the window measures no distortion | `debug-displays/fft.yaml` |
| 34 | 109, 112 | Ch 10 `RANGE` | The default gives a nearly black picture; packing keywords belong on the creation line (page 110) | `debug-displays/spectro.yaml` |
| 35 | 107, 111, 115, 169 | Ch 10 `TRACE`, App. C | Which traces put frequency on which axis; the caption matches its figure | `debug-displays/spectro.yaml` |
| 36 | 119, 122 | Ch 11 | A quoted string ends the feed; a formatter outside quotes does not | `debug-displays/midi.yaml` |
| 37 | 127 | Ch 12 | What the mouse reports in each window, and the conversions for PLOT and BITMAP | `debug-commands/pc_mouse.yaml` |
| 38 | 132, 136 | Ch 13 | SCOPE range for 16-bit data, a one-channel `RANGE` declaration, and the formatter for each container | `debug-displays/scope.yaml`, `debug-displays/logic.yaml` |
| 39 | 139, 142 | Ch 14 | `DLY` needs its own backtick in a display message; `SAVE` can take a rectangle of the screen | `debug-commands/dly.yaml`, `debug-displays/term.yaml` |
| 40 | 148, 149, 150 | Ch 15 | The control panel subtracts 1 from the mouse's y; the flip for bitmap panels lands on the right row | `debug-commands/pc_mouse.yaml` |
| 41 | 155, 156, 160, 161, 163 | App. A | Rows added for packing, palettes and text style; MIDI colors | The window's own `.yaml` file |
| 42 | 151 | Ch 15 | A line of garbled code is repaired | It printed `XPROTECTINLINECODE2X` |
| 43 | 16, 110, 114, 123, 133, 151, 165 | throughout | "DEBUG statement" and "below 10 kHz" | The PDF printed "DEBUG CALL" and "SUB-10 kHz" |
| 44 | throughout | Page layout | Short listings stay in one piece; two figures are smaller. Four pages longer | Seen on the pages |
| 45 | 105 | Ch 9 | The "Extension (real hardware)" note appeared twice; the second copy is gone | Your review, 2026-12-28 |
| 46 | 13–16, 40, 56, 61, 66, 72, 83, 86, 121, 124, 134, 138 | throughout | Three headings now say what their sections are about (pages 13, 15, 138), and the text that points to them matches. Plainer wording in 12 other places: no "honest answer", "load-bearing", "trap" and the like where the plain fact is shorter. The facts are the same | Your review, 2026-12-28 |
| 47 | 17 | Ch 2 | `--debug` prints in lower case | The PDF printed `--DEBUG`, which pnut-ts rejects; v1.1.5 has it too. Found in the release check, 2026-12-30 |
| 48 | 51 | Ch 5 `OPACITY` | The syntax line reads `OPACITY level` | The PDF printed the placeholder "byte" as `BYTE`, like a keyword |
| 49 | 74, 126, 165 | Ch 6, 12, App. B | Three lists joined by slashes are now joined by hyphens, commas or "and" | They split badly at a line end: "ar-" / "m/trigger/freeze", "Up/-" / "Down", "longs/-" / "words/bytes" |
| 50 | 74, 75 | Ch 6 acquisition | The SPI example sends one sample for each step of the transfer, not each time a line changes; "not one per tick" replaces "not one per clock cycle"; the claim that state and timestamp pairs "pack tightly" is gone; "shows" is "show" | The program sends two equal idle samples and two samples per SPI clock; Chapter 13's formats hold at most 16 bits, less than a timestamp. Found in the reread, 2026-12-30 |
| 51 | 83 | Ch 7 three-channel program | The noise line uses `+//`, the unsigned remainder, so the trace stays between -1000 and 1000 | `GETRND()` is signed half the time; `//` then gives a negative remainder. Listed at the release check, 2026-12-30 |
| 52 | 41, 58 | Ch 4, 5 | The heatmap's comment says "a few frames a second"; `1 << 23` gives *nearly* the same step as the divide | The programs' own arithmetic. Listed at the release check, 2026-12-30 |
| 53 | 32, 63, 76, 88, 106, 115, 136 | "Try it", Ch 3, 5, 6, 7, 9, 10, 13 | The exercises can be done as written, starting from their examples | The settings each exercise gives were checked against its example. Listed at the release check, 2026-12-30 |

Found and not changed:

- The figures of Chapters 5 (sprite), 6, 8, 9 and 10 were captured from other programs than the listings beside them. Their captions now say what they show.
- Page 108 is short, because the table after it needs a page of its own; page 64 holds the last three lines of its chapter. Page 173 holds one index entry, as page 169 did in v1.1.5.
- `logic.yaml` does not say that `LINESIZE` counts half pixels. The manual does, from the bench; filed as F-847 for the next KB release.

All 34 programs compile with pnut-ts 1.55.13 and pass our coding standard. None of the new or changed code was run on
hardware. Two second readers checked the changed code and text against the `.yaml` files; every point they confirmed
is fixed.
