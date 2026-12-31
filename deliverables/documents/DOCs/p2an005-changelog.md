# P2AN005 Changelog: Cooperative Multitasking with Spin2 TASK Methods

## v1.0.3 (2026-12-27)

**The synchronized start holds its producer from the first line, and each DEBUG recipe tells you the values to expect.** No recipes added.

### Added

- **A new task runs at once** (How It Works): TASKSPIN switches to it before the caller carries on
- **A wait is not a yield** (How It Works, Pitfalls): `WAITMS` and its relatives stop every task in the cog
- **Onboard LED pins by board** (Recipe R1): P2 Edge, 32 MB P2 Edge, and P2 Eval
- **Known answers** (Recipes R2 to R4): the checksum, the consumed values, and the task ids

### Changed

- **Recipe R2** prints about four heartbeats per pass, so you can see the responsive task at work
- **Recipe R3** has a setting that slows the consumer until the producer halts
- **The version directive** must come before any code; comments may precede it
- **`TASKCHK` is the test for one task** (Recipe R4): a stopped task can leave its `TASKHLT` bit set
- **When a task hands over the cog**: at any TASK method you call, or where the task ends, not only at TASKNEXT
- **What each task keeps for itself**: its stack, its place in the code, and the object it was started in
- **Inline PASM** in a cog that runs tasks stays below register `$100`
- **Each printed program carries its filename from `P2AN005-src.zip`**, and each file in that ZIP names the note and the version it belongs to
- **The example programs** name their constants and document every method

### Fixed

- **Recipe R3**: the producer halts itself on its first line, because a `TASKHALT` after TASKSPIN comes too late
- **DEBUG output** shows each value once, without repeating the variable's name
- **Recipe R1** runs without a DEBUG build, so its troubleshooting does not list one; R2 to R4 need it

## v1.0.2 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this note, including commercially, with attribution and under the same terms.


## v1.0.1 (2026-07-11)

A wording refinement in Adapt It / Going Further. No recipes added.

- **One bus, many cadences**: keeping a shared bus inside its single owning cog lets cooperative tasks service devices at different rates while the bus stays coherent, sidestepping cross-cog lock coordination.

## v1.0.0 (2026-07-07)

Initial release for community review. A techniques-catalog application note for running several
cooperative jobs in one cog through Spin2's `{Spin2_v47}` TASK method family, the modern
replacement for the hand-coded PASM coroutine. One shared idea (a task runs until it voluntarily
yields with TASKNEXT, so several jobs take turns inside a single cog) applied through four runnable
recipes the reader selects among by need: a two-task round-robin (two independent blinkers from one
cog), a cooperative yield inside a long computation (keeping a second job responsive), halt/resume
flow control (a consumer that pauses and wakes its producer, plus a synchronized start), and a task
dashboard (a live TASKCHK/TASKHLT census with a clean TASKSTOP shutdown). Every worked program
compiles clean under `pnut-ts -d`; the `TASKWAIT` keyword documented in some older material was
compile-probed, found not to exist in Spin2, and excluded. Scheduling and runtime behaviors are
described from the Spin2 v47+ documentation; hardware confirmation of live scheduling defers to a
bench pass. Ships with a downloadable example library of all four programs.
