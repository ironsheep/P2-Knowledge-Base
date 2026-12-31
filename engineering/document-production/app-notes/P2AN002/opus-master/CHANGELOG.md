# P2AN002 Changelog: CORDIC for Real Work

## v1.0.6 (2026-12-27)

**Recipe 6 computes in batches of seven, so every result is read before the next one arrives.** No recipes added.

### Added

- **Pitfall on very large coordinates**: when a rotated coordinate wraps, how to compare an unsigned length, and the one value never to pass
- **Tip on a continuous stream** (Recipe 6): the four-instruction pass that keeps up with one result every eight clocks

### Changed

- **Recipe 6's pitfalls give the rule behind them**: read each result within eight clocks of the last, with interrupts held off by `STALLI` and `ALLOWI`
- **Expected answers carry their tolerance**: multiply, divide and square root are exact; rotations, angles and logarithms land within a count or two
- **Recipe 1 says where a heading starts**: zero is along +X and angles grow counter-clockwise; swapping the inputs gives a compass bearing
- **Recipe 5 calls `QLOG` and `QEXP`**, the Spin2 methods
- **Recipe 5 gives the limits of `MULDIV64`**: its operands are unsigned, and its answer must fit in 32 bits
- **The QMT event** is set by a read with no result waiting and none in progress
- **`MUL` and `MULS`** are offered for 16-bit operands, where they take two clocks
- **OBEX #2811 is described as a code snippet**, to be read rather than compiled as it stands
- **The FFT, floating-point and compass-driver pointers** describe what each published object contains
- **The example programs** name their constants, document every method, and print each value once
- **The listings of Recipes 1 and 5** each print in one piece, on a single page

### Fixed

- **Recipe 6 returns every square correctly**, with no result overwritten in the solver
- **Recipe 3 draws its circle**: 64 dots, counter-clockwise, centered in the `PLOT` window
- **The limit of seven operations** is stated for batches; a continuous stream starts with eight
- **The sources** have their own References section

## v1.0.5 (2026-11-06)

**The interrupt pitfall is stated for the code it applies to.**

### Fixed

- **Interrupts and pipelined sequences** (Pitfalls): the `REP` pattern is stated for PASM2 code with interrupts enabled

## v1.0.4 (2026-09-10)

**Each timing and precision figure is stated to the scope its source supports.** No recipes added.

### Changed

- **The eight-clock turn is named to the part**: the issue interval equals the part's cog count, and the P2X8C4M64P has eight, so neither the turn nor the 55-clock latency shrinks when fewer cogs are running
- **Trigonometric precision is described rather than counted**: the integer operations are exact, the iterative ones leave the low bits approximate, and no Parallax source states a bit figure for that residual — so the note asks the reader to measure it against their own tolerance
- **The hub-access pitfall states what its measurement establishes**: it locates *where* results are lost, not *why*, and reads as the tested shape rather than a general law about hub access near the CORDIC
- **Each printed program carries its filename from `P2AN002-src.zip`**, and each file in that ZIP names the note and the version it belongs to — so a listing on the page and the file you downloaded identify each other

## v1.0.3 (2026-08-16)

**The pipelining recipe keeps hub access out of both CORDIC loops** — the shape that was measured clean on silicon.

### Changed

- **Recipe 6 (pipelining)** and its example-library program are rewritten together: register-only fill and drain, hub reads and writes batched outside the loops
- **A pitfall carries the measured rule**: hub access inside either CORDIC loop loses results, and the failure is silent — wrong numbers, not missing ones
- **OBEX #2812 is named by its catalog title**, *Binary Floating Point Routines (IEEE-32 subset)*, and credited to ersmith in both Resources and the Acknowledgments
- **Every OBEX number, title and author** in the note is checked against the live catalog

## v1.0.2 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this note, including commercially, with attribution and under the same terms.


## v1.0.1 (2026-07-11)

A derivation and attribution refinement. No recipes added.

- **Step-size derivation**: the circle-layout recipe explains why the direct `$1_0000_0000 / STEPS` form won't compile (a 33-bit dividend literal) and how the halved `$8000_0000 / (STEPS / 2)` form reaches the same quotient within 32 bits.
- **OBEX attributions**: the Resources list matches the catalog: #2812 Binary Floating-Point (ersmith) and #5361 FFT/IFFT (James Smith).

## v1.0.0 (2026-07-03)

Initial release for community review. An application note for putting the Propeller 2's shared
hardware CORDIC solver to real work, the engine that turns a rotation, a sine, a square root, or
a full 64-bit multiply into a single queued operation with a fixed 55-clock latency. Six runnable
recipes the reader selects among, distance and heading, point rotation, circle layout, sine/cosine
waves, 64-bit-safe fixed-point scaling, and pipelining to retire one result every eight clocks,
plus a field-oriented motor-control reference ceiling. Every recipe verifies against a closed-form
answer you can derive by hand, with no bench instruments. All worked programs compile clean
under `pnut-ts`. Ships with a downloadable example library of every recipe.
