# P2AN006: changes from v1.0.2 to v1.0.3

Page numbers are the updated PDF's. The note grew from 14 pages to 16.

`.yaml` paths are under `deliverables/ai/P2/`; `companion` is `application-notes/p2an006-sizing-cog-task-stacks.yaml`;
`cogspin` is `language/spin2/methods/cogspin.yaml`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.0.3, December 2026 | New version |
| 2 | 2 | Prerequisites | R4 carries its version directive "before any code", no longer as its opening line | Companion |
| 3 | 4 | How It Works | The method table lists names only; the shared arguments are stated once above it | Layout |
| 4 | 4, 7, 9, 11, 13 | How It Works, every Verify | The utility prints plain figures, `STACK used N of 128`, and the note quotes that. The released utility also printed its variable names, which the released note left out | `language/spin2/debug-commands/debug.yaml`; your answer of 2026-12-28 |
| 5 | 4, and all programs | How It Works | New: a spare buffer, `overflowRoom`, after the sentinel. Without it, a deliberate overflow runs over the program's own code, which may be the code that reports it | Compiler memory layout |
| 6 | 5 | How to size a stack | **128 longs is a starting size, not a guarantee.** The released text said you "can't overflow while measuring". New step: confirm the guard held before reading the mark | Companion; `cogspin`; register F-817 |
| 7 | 5 | How to size a stack | New: a table of what each call costs, to estimate a stack before measuring it | `cogspin` |
| 8 | 6–12 | All programs | Constants named, methods and locals documented, single-letter names replaced, file names under the listings | Our Spin2 authoring standard |
| 9 | 7 | Recipe R1 | **The worker is stopped as well.** `checkStack` holds only the cog that calls it; in the released program the overflowing worker ran on | The utility's source |
| 10 | 7 | Recipe R1 | The setting that makes the guard fire, and why: the worker needs at least 15 longs | `cogspin` |
| 11 | 8, 9 | Recipe R2 | The program checks the guard before it reports a depth | Companion |
| 12 | 9 | Recipe R2 | Predicted depths. The released advice, a depth of 12, overflows the 128-long buffer, so it could not give the reading promised | `cogspin`; counted by hand |
| 13 | 9–11 | Recipe R3 | **Each step prints its name, and `LINK_DEPTH` makes one overflow.** The released program printed nothing that named the step | The recipe's own purpose |
| 14 | 11 | Recipe R3 | New pitfall: the check runs on the stack it checks and needs more than 25 longs there | `cogspin`; the utility's source |
| 15 | 12, 13 | Recipe R4 | The supervisor polls a deadline. The released `waitms(50)` stopped the task being measured | `language/spin2/methods/tasknext.yaml` |
| 16 | 13 | Recipe R4 | A task stack is no longer said to need less than a cog's; it needs 8 longs more where the code yields | `cogspin` |
| 17 | 13 | Going Further | Use `isStackGuardIntact` in a build without DEBUG, where `checkStack` would stop in silence. Compiling the guard out includes the sentinel | The utility's source |
| 18 | 7, 14 | Recipe R1, Pitfalls | Why the sentinel must abut the buffer: the utility always uses the long just past it, so any other variable there is overwritten | The utility's source; found by the second reader |
| 19 | 14 | Pitfalls & Notes | 128 can be exceeded: enlarge the buffer and measure again | Same as 6 |
| 20 | 15, 16 | References, Revision History | The stack layout is cited to the Spin2 Interpreter v55; the history in short form, with a row for 1.0.3 | `cogspin`; house form |
| 21 | 1 | Cover | The subtitle ends "catch an overflow soon after it happens". The released one said "before it corrupts memory", but the guard is read from time to time, so memory past it can be overwritten first. "Exactly the stack it needs" is now "the stack it needs", because the note adds headroom. Recipe R1's "Use it when" (page 6) follows | The utility's source; the note's own Recipe R1; found at the release check, 2026-12-31 |
| 22 | 13 | Going Further | **Compiling the guard out covers the utility's line in the `OBJ` block too.** With only the calls and the sentinel left out, 336 bytes of the utility stay in the program | pnut-ts: with all three left out, the binary equals one that never used the utility; found at the release check, 2026-12-31 |
| 23 | 5 | How to size a stack | The layout table has a row for `CASE` and counted or ranged `REPEAT`: 1 to 4 longs held while you are inside one | Spin2 Interpreter v55: `djnz`, `repvarl`, `casev`, `casefdh`; found by a third reader, 2026-12-31 |
| 24 | 14 | Pitfalls & Notes | A reading equal to the buffer size has a third cause: the stack filled the buffer exactly. The utility's comment says so too | The utility's source; found by a third reader, 2026-12-31 |

The stack figures are worked out from the documented layout. Nothing was run on hardware.

**`isp_stack_check.spin2`** is brought to our Spin2 standard, as you answered on 2026-12-28. Its methods, constants and
results are the same. What changed: the two depth messages print figures only; `firstCorruptOffset` leaves its loop with
`QUIT` and has one exit; the dump's row size and the bytes in a long are named constants; every method documents its
parameters and locals; one commented-out call is gone. The copy in this repo is not your master, so take the updated file
from `app-notes/P2AN006/examples-library/` into your own source.
