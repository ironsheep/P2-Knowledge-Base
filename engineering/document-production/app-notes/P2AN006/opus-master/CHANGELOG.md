# P2AN006 Changelog: Sizing Cog & Task Stacks

## v1.0.3 (2026-12-28)

**Estimate a stack from its layout before you measure it, and know what each recipe should print.**

### Added

- **Stack layout table** (How to Size a Stack): the longs each call costs, so you can estimate from your deepest chain
- **Room for a deliberate overflow** (all recipes): a spare buffer, so a test overflow harms nothing
- **Confirm that the guard held** (How to Size a Stack): a new step before you read the high-water mark
- **Predicted results** (every Verify): what to expect, and the setting that makes the guard fire
- **A check needs stack too** (Recipe R3): how much, and what goes wrong without it

### Changed

- **128 longs is a starting size**, not a safe one: enlarge the buffer and measure again if the guard is broken
- **Recipe R1** stops the overflowing worker before it reports, because `checkStack` holds only the cog that calls it
- **Recipe R2** checks the guard before it reports a depth
- **Recipe R3** names each step, and one setting makes a step overflow
- **Recipe R4** polls a deadline between reports, so the measured task keeps running
- **A task stack** needs what a cog's stack needs for the same code, plus 8 longs where the code yields
- **Sentinel placement** (Pitfalls & Notes): the utility overwrites whatever variable sits just past the buffer
- **Shipping the guard**: use `isStackGuardIntact` in a build without DEBUG, where `checkStack` would stop in silence
- **Compiling the guard out** covers the sentinel and the utility's `OBJ` line, so none of it stays in the binary
- **A reading equal to the buffer size** (Pitfalls & Notes) has a third cause: the stack filled the buffer exactly
- **The subtitle** promises the stack each cog needs, and an overflow caught soon after it happens
- **The stack-check utility** prints plain figures (`STACK used 77 of 128`), without its own variable names
- **The example programs and the utility** name their constants and document every method
- **Reference 2** cites the Spin2 Interpreter, v55, for the stack layout

## v1.0.2 (2026-10-12)

**The stack-check utility at its current version: several cogs can check at once, with two new pitfalls.**

### Changed

- **High-water mark**: `getStackDepth` scans down from the top of the buffer to the deepest long the cog used
- **Several cogs at once**: the utility holds no state between calls, so each cog can check its own stack concurrently

### Added

- **Check without halting**: `isStackGuardIntact` reports an overflow and lets a test carry on
- **Byte guards**: `initByteGuard`, `isByteGuardIntact` and `firstCorruptOffset` watch the bytes after any buffer
- **Pitfalls**: a reading equal to the buffer size is a floor, not a measurement; two guards must never share an address
- **Example library**: each example file opens with a header naming its purpose and this note's version

## v1.0.1 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this note, including commercially, with attribution and under the same terms.


## v1.0.0 (2026-07-07)

Initial release for community review. A techniques-catalog application note for sizing the stack
buffers that `cogspin` (new-cog) and `TASKSPIN` (intra-cog task) require on the P2, where an
undersized stack silently overwrites hub memory with no hardware trap. One shared idea (fill the
stack with a known pattern and watch a sentinel just past its end) applied through four runnable
recipes: instrument a new-cog stack against overflow, find the high-water mark and right-size,
pinpoint which routine overran the stack, and size a cooperative task's stack (the companion to
P2AN005). Built around the MIT-licensed `isp_stack_check` utility (Stephen M. Moraco), which ships
in the example library. Every recipe compiles clean under `pnut-ts -d`; the overflow-detection and
halt behavior is described from the utility's design, with observing it fire noted as a bench step.
Ships with a downloadable example library of the utility plus all four programs.
