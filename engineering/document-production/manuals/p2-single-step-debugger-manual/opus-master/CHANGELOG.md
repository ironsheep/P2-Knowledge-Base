# P2 Single-Step Debugger Manual Changelog

## v1.0.3 (2026-12-31)

**The first session steps through PASM, where every line you wrote is one step.**

### Added

- **What changes in Spin2** (Your First Session): stepping moves through the interpreter, and a method's variables are in hub RAM
- **What debugging takes from your program**: the top 16 KB of hub RAM, P62 and P63, one lock, and an interrupt at every cog start
- **The clock the debugger needs**: a crystal or oscillator, at least 10 MHz; a DEBUG build selects it unless you ask for `_rcfast` or `_rcslow`
- **`DEBUG_MAIN` holds back your `DEBUG` statements** until you press **D**
- **A caution for interrupts**: a `DEBUG` can stop a repeating smart-pin interrupt for good
- **Two troubleshooting rows**: silent `DEBUG` statements, and programs that fail only with `-d`

### Changed

- **First session**: a new program with a `call` and a `ret`, and the values to expect at each step
- **Ordinary words** such as "call" and "skip" print in lower case in sentences; instruction names stay in capitals
- **Page layout**: tables and lists stay with the sentence that introduces them

### Fixed

- **Which condition is armed when the window opens**: DEBUG, not MAIN. Click **MAIN** before you single-step, and **DEBUG** to get your messages back
- **DEBUG and the other conditions**: DEBUG combines only with INIT
- **The C and Z flags** are shown as they stand before the highlighted instruction, not after it
- **The call stack** follows PASM `call` and `ret`, not Spin2 method calls
- **LUT memory** belongs to one cog; its pair partner can only write into it, with permission
- **PA and PB** have their real uses in the register table
- **PASM example** (Working Sessions): it ends in a loop and gives `b` a value
- **Two-cog example**: it sets the clock, stops `main` at its first `DEBUG`, and says which pin to use on a 32MB Module
- **`DEBUG` output** starts with the cog number
- **Display windows**: the spectrogram joins the list
- **Heat maps** show what has just changed; a read does not show
- **The smart-pin pane** shows `RQPIN` results, not how a pin is configured
- **Marker 17** in the third pass sits on the hub heat map
- **Interrupt breakpoints**: right-click the button, so that MAIN stays armed
- **The B key** selects BREAK; only I, D and M are toggles
- **Ctrl with a letter**: five combinations reach other commands, and the rest do nothing
- **Left and right clicks** differ in four regions, once **Go** is set aside, and only while the cog is halted
- **The wheel in the hub-data column** takes its biggest step with no key held
- **The hint bar** starts with the clock frequency, and describes most regions, not all
- **Feature Availability by Version** agrees with Parallax's release notes: the debugger arrived in v35t, auto-triggering in v44

## v1.0.2 (2026-11-05)

**Names in capitals stay whole at a line end.**

### Fixed

- **`DEBUG` and other all-caps names** keep to one piece at a line end, so a name never reads as if it had a hyphen

## v1.0.1 (2026-09-22)

**The cog register map names the instructions that write PA and PB.**

### Changed

- **`PA` and `PB` receive an address** from `CALLD`'s return form, from `CALLPA`/`CALLPB` and from `LOC`, in the special-registers map diagram

## v1.0.0 (2026-09-10): Initial public release

**Initial release.** A complete working guide to the Propeller 2's built-in
single-step debugger — the on-chip debugger that stops your program at an exact
instruction and shows you every register, flag, and byte of memory as it stands
at that moment. It is written for anyone building with `pnut-ts -d` and running
in `pnut-term-ts`, from a first breakpoint through multi-cog and interrupt work.

The manual teaches the debugger window twice over, deliberately. A guided tour
walks the display region by region, so the wall of numbers becomes a set of
places you know. A command reference then gathers the whole interaction set in
one place to look up: every key and Ctrl combination, every left- and right-click
by region, and every wheel step in both cog and hub modes. That interaction set
is documented from the debugger's own implementation and confirmed on real P2
silicon.

**The interaction set is stated from the debugger's own code**, and the parts that
surprise people are stated outright rather than left to be discovered:

- **Right-click is not ignored.** Only four regions read which button you pressed —
  the break buttons, the disassembly, the event names, and the smart-pin watch box.
  Everywhere else a right-click does exactly what a left-click does.
- **Right-clicking a break condition also clears DEBUG**, and four buttons — INIT,
  DEBUG, EVENT, ADDR — depart from the general grammar in ways worth knowing. The
  trap is called out where a reader meets it: toggle DEBUG last, or use `D`.
- **`R` clears the register-delta watch list.** There is no LUT watch list.
- **Go is a three-state machine that reads its state before your button.** While the
  cog runs free it requests an asynchronous COGBRK rather than stopping anything, and
  the display dims after 250 ms to say the view is stale.
- **Some hints are deliberately empty.** Hovering a value clears the hint bar rather
  than describing it; moving off the window shows the P2's clock frequency.

The reference is complete down to the details that cost an afternoon when they are
missing: the keys that are captured and do nothing, `Alt` and `Cmd` being ignored
outright, `Ctrl+D` and `Ctrl+M` reaching hub navigation rather than their letter
commands, macOS right-click delivery and its whole-gesture latch, macOS `Shift`+wheel
arriving on the horizontal axis, hub scrolling wrapping where cog scrolling clamps,
and the wheel having no effect outside the disassembly and hub panels.

Carries machine-readable copyright and licence in its PDF metadata.
