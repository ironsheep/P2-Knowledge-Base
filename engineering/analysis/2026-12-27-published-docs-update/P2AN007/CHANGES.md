# P2AN007: changes from v1.0.4 to v1.0.5

Page numbers are the updated PDF's. The note grew from 16 pages to 19.

`.yaml` paths are under `deliverables/ai/P2/`; `companion` is
`application-notes/p2an007-data-structures-new-facilities.yaml`; `STRUCT` is `language/spin2/keywords/STRUCT.yaml`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.0.5, December 2026 | New version |
| 2 | 2 | Prerequisites | R1 to R4 carry their version directive "before any code", no longer as the first line | Companion |
| 3 | 2, 3, 4, 17, 18 | The Idea, How It Works, Pitfalls, Conclusion | **A long is atomic only when it is aligned.** Every cross-cog program now has `ALIGNL` before its shared longs. The released programs happened to be aligned | `architecture/hub.yaml`; companion |
| 4 | 4 | How It Works | Swap does not compile on the nameless form of a record; use `a, b := b, a` | `STRUCT`; register F-817; confirmed with the compiler |
| 5 | 5–16 | All programs | Constants named, methods and locals documented, single-letter names replaced | Our Spin2 authoring standard |
| 6 | 5 | Recipe R1 | The comment said the array is "in this cog's memory"; it is in hub RAM | `language/spin2/methods/cogspin.yaml` |
| 7 | 5–16 | All recipes | DEBUG prints each value once, without the variable's name; every Verify quotes what appears | `language/spin2/debug-commands/debug.yaml` |
| 8 | 7 | Recipe R2 | One slot always stays empty, so 16 slots hold 15 records | The program's own test |
| 9 | 7, 15 | Recipes R2 and R5 | What a clean run does not prove. In both programs a wrong publish could go unseen, so the reader is told to check the code | Found by the second reader |
| 10 | 8–10 | Recipe R3 | **Rebuilt so that the latest command really wins.** The released writer waited for every acknowledgement: nothing was ever replaced, and a stopped worker hung the writer. Now the writer keeps the newest command and offers it again on its next pass | `language/spin2/patterns/implementation/spin2_latest_wins_mailbox.yaml` |
| 11 | 10 | Recipe R3 | Expected result: commands 1, 2, 6, 10, 15, 19 and 20 run, 7 posted of 20 | Worked out from the timing constants, by me and by the second reader; not run |
| 12 | 10–12 | Recipe R4 | A job is offered again when the queue is full. The released writer dropped it and counted on | The recipe's promise of no gaps |
| 13 | 12 | Recipe R4 | "The knowledge base lock model spells this out" removed; it does not. The advice stays | `architecture/locks.yaml` |
| 14 | 12 | Newer Facilities | `pnut-ts` accepts bitfields under a directive that is too low. The released text blamed an old compiler | `language/spin2/concepts/struct-bitfields.yaml`; confirmed with the compiler |
| 15 | 16, 18 | Recipe R6, Pitfalls | Without the brackets, a record of 4 bytes or fewer compiles and is overwritten; only larger ones are rejected | Companion; confirmed with the compiler |
| 16 | 16 | Going Further | A deque needs a lock once two cogs can use it at the same time, not only when they share an end | Both ends can reach the last record together; the `.yaml` files are silent |
| 17 | 18, 19 | Resources, Revision History | File list shortened; the history in short form, with a row for 1.0.5. The v1.0.0 entry's hardware claim is gone with the long form | House form; the programs have changed since that run |
| 18 | 4 | How It Works | Atomic access for all three sizes: a byte always, a word or a long when aligned, one value at a time; `ALIGNW` for shared words | Your review, 2026-12-28; `architecture/hub.yaml`, `language/pasm2/alignw.yaml` |
| 19 | 18 | Pitfalls | `LOCKNEW`'s failure value is `$8000_000F`, not -1; used unchecked, it names lock 15, the debugger's lock in a DEBUG build | Your review, 2026-12-28; `language/spin2/methods/locknew.yaml` |

Nothing was run on hardware.
