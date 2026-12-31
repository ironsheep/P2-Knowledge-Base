# P2AN005: changes from v1.0.2 to v1.0.3

Page numbers are the updated PDF's. The note grew from 12 pages to 14.

`.yaml` paths are under `deliverables/ai/P2/`; `companion` is `application-notes/p2an005-cooperative-multitasking-tasks.yaml`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.0.3, December 2026; R1 blinks LEDs, R2 to R4 report over DEBUG | New version; R1 has no `debug()` |
| 2 | 2, 3, 12 | Prerequisites, How It Works, Pitfalls | The version directive comes "before any code", no longer "as its first line"; the compiler's error in its real words | Companion |
| 3 | 2 | Prerequisites | Only R2, R3 and R4 need a DEBUG build | `language/spin2/debug-commands/debug.yaml` |
| 4 | 2 | The Idea | A task hands over the cog "usually by calling TASKNEXT"; TASKSPIN, a self-halt and a task's end also switch | `language/spin2/methods/taskspin.yaml`, `taskhalt.yaml`; found by the second reader |
| 5 | 3 | How It Works | The method table's columns fit their text, so it no longer runs long | Layout |
| 6 | 3 | How It Works | New: a new task runs at once, before the caller carries on | `language/spin2/methods/taskspin.yaml` |
| 7 | 4, 12 | How It Works, Pitfalls | New: a `waitms` in one task stops them all | `language/spin2/methods/tasknext.yaml` |
| 8 | 4 | How It Works | Inline PASM in a cog that runs tasks stays below `$100`; the source is the Spin2 documentation | Companion; punch list PL-2 |
| 9 | 5, 6 | Recipe R1 | LED pins by board. On the 32 MB Edge, 56 and 57 belong to the RAM and the LEDs are 38 and 39 | `hardware/hardware-compatibility-matrix.yaml`, `hardware/p2-eval-board.yaml` |
| 10 | 6 | Recipe R1 | A dark LED is no longer blamed on a missing DEBUG build | Same as 3 |
| 11 | 5–11 | All programs | Constants named, methods and locals documented, single-letter names replaced, file names under the listings; DEBUG shows each value once | Our Spin2 authoring standard; `debug.yaml` |
| 12 | 6, 7 | Recipe R2 | **The heartbeat prints about four times per pass.** The released program printed about once in 13 passes, so it did not show what the text promised. Known checksum given | Companion; counted by hand |
| 13 | 8, 9 | Recipe R3 | **The synchronized start works.** The producer halts itself on its first line. In the released program it had already run before `main` halted it | `language/spin2/methods/taskspin.yaml`; register F-816 |
| 14 | 8, 9 | Recipe R3 | **`EXTRA_YIELDS` slows the consumer so that you see state 2.** The released advice, a `waitms(5)`, stops both tasks and never shows it. Known values given | Companion; traced, not run |
| 15 | 10, 11, 12 | Recipe R4 | Known answers: ids 1, 2, 3, running=4, then 0; the text now quotes the line the program prints | Companion |
| 16 | 11 | Recipe R4 | A stopped task can leave its TASKHLT bit set, so use TASKCHK for one task | `language/spin2/registers/taskhlt.yaml` |
| 17 | 12, 13 | Going Further, References | The Knowledge Base pattern is a skeleton with a 50 Hz and a 100 Hz task, not a worked example "end to end" | `language/spin2/patterns/implementation/spin2_cooperative_tasking.yaml` |
| 18 | 13 | Pitfalls & Notes | What a task keeps for itself: stack, place in the code, and object context | Companion |
| 19 | 13, 14 | Resources, References, Revision History | File and method lists shortened; the history in short form, with a row for 1.0.3 | House form |
