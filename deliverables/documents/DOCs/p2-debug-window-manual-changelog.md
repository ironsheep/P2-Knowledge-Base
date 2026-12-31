# P2 Debug Window Manual: Change Log

## v1.1.6 (2026-12-30)

**The clock your program needs, when a value is text and when it is a number, and mouse positions you can draw at.**

### Added

- **The clock your program needs** (Chapter 2): when `_clkfreq` alone is enough, and what a DEBUG build selects when you give none
- **Quotes decide how a value arrives** (Chapters 1, 2, 3, 11): inside single quotes it is text, outside them it is a number
- **When the log file is written** (Chapter 1): PNut writes it only when `DEBUG_LOG_SIZE` is set
- **When a BITMAP pixel appears** (Chapter 4): a single pixel needs `RATE 1`, and `TRACE` and `CLEAR` reset `RATE`
- **Where `CROP` and sprites land** (Chapter 5): `CROP` counts from the upper left, and a sprite's upper-left corner sits on the cursor
- **Why a triggered window can be blank** (Chapters 6, 7): it draws nothing until the first trigger
- **Full-scale settings that show your signal** (Chapters 9, 10): the defaults leave ordinary samples flat or black
- **Mouse positions for drawing** (Chapter 12): what each window sends, with the conversions for PLOT and BITMAP
- **What a packed value costs on the wire** (Chapter 13): elements travel as text, so count bytes and elements separately
- **`TEXTSTYLE`, `TEXTANGLE` and packing rows** in the command reference (Appendix A)
- **Saving a rectangle of the host's screen** with `SAVE` (Chapter 14, Appendix A)

### Changed

- **The programs** use full names in place of one-letter ones
- **`LAYER`, `CROP` and TERM's named colors** (Chapters 3, 5, 15) need a recent host program, not a version line in your source
- **Short listings** stay in one piece on the page

### Fixed

- **The `--debug` option** (Chapter 2) prints in lower case, the only form `pnut-ts` accepts
- **Ordinary words** such as "below" and "statement" print in lower case in sentences
- **Running several panels at once** (Chapter 15) shows its `PLOT` and `TERM` forms in full
- **The LOGIC trigger on the SPI example** (Chapter 6) finds the start of each frame
- **What the SPI example samples** (Chapter 6): one sample for each step of the transfer
- **The LOGIC trigger mask** (Chapter 6) counts bits, so a `RANGE` channel takes several
- **The TERM dashboard** (Chapter 3) prints its labels in their own color pair
- **A new BITMAP palette** (Chapter 4) colors the pixels you send after it
- **Polar spokes** (Chapter 5) all start at the center
- **The control-loop strip chart** (Chapter 5) is described as the PI loop it runs
- **The noise trace** (Chapter 7) stays between -1000 and 1000
- **The signed 16-bit SCOPE example** (Chapter 13) declares the full range of its samples
- **`DLY` at the end of a display message** (Chapter 14) has its own backtick
- **Default text size** for LOGIC, SCOPE_XY and FFT (Chapters 6, 8, 9) is `10`
- **Figure captions** (Chapters 3, 5, 6, 7, 9, 10) say what each figure shows
- **The FFT tones** (Chapter 9) fall in separate, countable bins
- **SPECTRO `TRACE` patterns** (Chapter 10, Appendix C): `0`–`3` and `8`–`11` put frequency on the horizontal
- **SCOPE channels** (Chapter 7, Appendix A) go in a second message, after the one that creates the window
- **Hit-testing a panel drawn from bitmaps** (Chapter 15) lands on the row you clicked
- **Buffered mode** (Chapter 1): TERM, BITMAP and PLOT support it
- **The two `SAVE` failures that are hard to notice** (Chapter 1): the previous frame, and a covered window
- **The exercises** (Chapters 3, 5, 6, 7, 9, 10, 13) can be done as written, starting from their examples
- **The three `CROP` forms** (Chapter 15) carry the letters the text and program use
- **The command reference** (Appendix A) lists TERM's runtime colors, BITMAP's runtime color mode and SPECTRO's bin range
- **The index** points to the chapters that explain each keyword

## v1.1.5 (2026-11-05)

**Names in capitals stay whole at a line end.**

### Fixed

- **`SPECTRO` and other all-caps names** keep to one piece at a line end, so a name never reads as if it had a hyphen

## v1.1.4 (2026-10-04)

**How a frozen BITMAP comes back, how PLOT text aligns, and when a DEBUG timestamp runs early.**

### Added

- **PLOT text alignment reads as where the ink lands** (Chapter 5): horizontal `2` sets
  text right of its anchor
- **A Rev C note on `DEBUG_TIMESTAMP`** (Chapter 14): a cog whose group of four idled
  across a counter wrap stamps early
- **PDF properties** carry the title, subtitle, author, copyright and license

### Fixed

- **A frozen BITMAP refreshes again after `TRACE`, `CLEAR` or `UPDATE`** (Chapter 4); a
  runtime `RATE 0` freezes it just as `RATE -1` does
- **TERM's `TEXTSIZE` default is `10`** (Chapter 3), the editor's own text-size default

## v1.1.3 (2026-08-18)

**What an omitted FFT channel argument does.**

### Added

- **FFT channel declarations carry an "If omitted" column** (Chapter 9): every position in
  `'label' MAG high tall base grid color` states its default
- **Those defaults** (Chapter 9): magnitude gain `0`, full scale `$7FFF_FFFF`, full plot height,
  baseline `0`, no grid, next palette color
- **Omission stops the scan** (Chapter 9): the arguments are positional, so the first one omitted
  ends the scan and everything after keeps its default
- **Reaching a later argument means supplying the earlier ones** (Chapter 9), even where you are
  only restating their defaults

### Changed

- **Wrong-code examples are red anti-pattern blocks** (Chapters 8, 12), each set against the
  correct form beside it

### Fixed

- **The tools are named `pnut-ts` and `pnut-term-ts`**, hyphenated, throughout — including the
  command lines you type
- **The LOGIC, SCOPE and multi-window examples print complete** (Chapters 6, 7, 14): every
  channel declaration and comment appears on the page
- **The SPECTRO `MAG` shift reads as a power of two** (Chapter 10): `2^shift^` is set as a
  superscript wherever it appears
- **Chapter 7's "Try it" paragraph reads as prose throughout** — the trigger walkthrough is
  set in the body face from first word to last
- **Long keyword lists and constant names stay inside the text column** (Chapters 10, 14)

## v1.1.2 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this manual, including commercially, with attribution and under the same terms.


## v1.1.1 (2026-07-27)

**Every program in the example library runs on hardware.** All 34 programs verified on real P2
silicon under PNut v55, the interactive ones included. **Download the current example ZIP.**

### Fixed

- The keyboard and mouse examples (Chapter 12) and the control panel (Chapter 15) read host input
  and respond to it.
- Chapter 14's coordinated scope-and-status example opens both of its windows, and Chapter 5's
  `LINE` snippet opens its plot.
- Ordinary English words that share a P2 mnemonic's spelling, "fit", "test", read as prose.

### Added

- **Both input commands carry their own backtick** (Chapter 12, Appendix A): working and
  non-working forms side by side, with the runtime symptom.
- **Naming a display window** (Chapter 2): the complete five-part rule, including the 103 reserved
  display words (Spin2's own reserved words stay available).
- **Mouse coordinates against panel artwork** (Chapter 15): drawn panels need no conversion;
  bitmap-authored panels need a Y flip.

## v1.1.0 (2026-07-14)

**Verified against P2 silicon.** Every load-bearing claim in this manual was re-tested on real
hardware, and the example library is updated to match, **download the current example ZIP** to
pick up the latest programs.

### Fixed

- The PLOT worked example draws a full cycle of a CORDIC sine wave, taking its full-circle angle
  step with Spin2's unsigned divide (`+/`).
- The Chapter 13 packed-data examples place each sample in the low bits first, the order the host
  unpacks them in.
- The LOGIC channel-declaration example gives each channel an explicit count (`'CLK' 1 $00FF00`)
  and ships as a compile-and-run program in the library.
- PLOT `PRECISE` starts off, the first `PRECISE` selects sub-pixel positioning.
- PLOT text renders in the color you set: a `COLOR` reaches `TEXT` when `TEXT` is the next key.
- SPECTRO axes: at the default `TRACE $F` the horizontal axis is time and the vertical is
  frequency, in both Chapter 10 and Appendix C.
- SCOPE channel definitions belong in a message sent after the create line.
- FFT: `MAG` is a gain, the channel `grid` field is four bits, and `LOGSCALE` is described by what
  it draws.
- `LINESIZE` is stated in half-pixels for the LOGIC, SCOPE and FFT windows.
- Worked `SAVE` examples name the file they write.

### Added

- **What `PC_MOUSE` delivers to your program** (Chapter 12): in the LOGIC, SCOPE, SCOPE_XY, FFT
  and MIDI windows you receive raw client pixels; the coordinate shown beside the pointer is drawn
  host-side. A table gives the basis for all nine windows.
- **The four `SAVE` traps** (Chapter 1): the filename is required and comes last, buffered mode
  captures the frame you are showing, and `SAVE WINDOW` captures the screen.
- **Window lifecycle** (Chapter 1): `CLOSE` runs after the rest of its message and returns one of
  the 32 display slots; `DEBUG_END_SESSION` ends the whole session.
- **The named-color keyword system** (Appendix C): ten keywords, a 0–15 brightness, and the values
  they resolve to.
- **Create-line rules**: every value on a SCOPE_XY create line belongs to a keyword; a LOGIC
  channel color follows an explicit count.
- **Window placement**: with no `POS`, your tool places the window; give `POS` when the layout
  matters.
- **Runtime behavior worth knowing**: `OPACITY` wraps above 255, a runtime `RATE -1` stops a
  BITMAP refreshing, and a PLOT sprite's orientation is three composable bits (flip-X, flip-Y,
  transpose).
- **The unsigned operators** (Chapter 5): when a value spans the full 32-bit range, `+/` and `+//`
  are the ones you want.
- A new LOGIC example brings the downloadable library to 34 compile-clean Spin2 programs.

## v1.0.2 (2026-07-07)

**Text- and link-detail encodings aligned with Spin2 v55.** No windows, examples, or code changed.

- **PLOT text style (Chapter 5)**: the `TEXTSTYLE` bit table gives horizontal alignment as `2`=right, `3`=left, and vertical alignment as `2`=top, `3`=bottom; `$20` right-aligns. Weight values are labeled light / normal / bold / heavy.
- **TERM text size default (Chapter 3)**: `TEXTSIZE` defaults to the editor text size.
- **Multi-window debug link (Chapter 14)**: the shared debug lock is described as a hardware lock, and output-pacing guidance advises tuning combined traffic against your own serial baud rate and message sizes.

## v1.0.1 (2026-06-26)

**Accuracy and typography refresh.** Every `DEBUG()` display example uses the single-quoted text and `` `(value) `` value-substitution form the windows actually render, so the code you copy behaves exactly as the manual shows it, and the worked FFT spectrum and motor run-up programs produce the multi-tone spectrum and rising waterfall they describe. Per-window details are tightened across the book: trigger-offset behavior in LOGIC and SCOPE, parameter defaults and ranges, the PLOT polar origin, the packed-data ALT field-swap, and MIDI note-off handling. The type design moves to the current platform look, IBM Plex with cleaner, unnumbered code blocks. The downloadable library of 32 example programs is updated to match.

## v1.0.0 (2026-06-16)

**Initial release for community review.** The complete guide to the Propeller 2's nine DEBUG display windows, TERM, BITMAP, PLOT, LOGIC, SCOPE, SCOPE_XY, FFT, SPECTRO, and MIDI, documenting every window's directives, parameters, ranges, and defaults. It teaches the create-by-name / feed-by-name model and a no-hardware setup, gives a worked, software-only example in every window (thermal heatmap, PID strip-chart, glitch capture, motor run-up, and more, each with a "where you'd use this"), and works through integration topics from packed-data high-rate transfer to multi-window PASM debugging, host keyboard and mouse input, and live control panels. Includes command-reference appendices and a downloadable library of 32 compile-clean Spin2 programs that run on a bare P2 board.
