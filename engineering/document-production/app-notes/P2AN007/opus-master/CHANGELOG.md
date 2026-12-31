# P2AN007 Changelog: Data Structures with the New Language Facilities

## v1.0.5 (2026-12-27)

**The latest-wins mailbox never makes its writer wait, and every cross-cog program aligns its shared longs.**

### Added

- **Alignment** (How It Works, Pitfalls): a byte is always atomic, a word or a long when aligned; `ALIGNL` or `ALIGNW` guarantees it
- **Swap** (How It Works): for the nameless form of a record, write `a, b := b, a`
- **Ring capacity** (Recipe R2): one slot always stays empty, so 16 slots hold 15 records
- **Clean runs** (Recipes R2 and R5): a wrong publish can go unseen, so check the code as well
- **No ack** (Recipe R5): a new command may safely replace one the worker has not read
- **`LOCKNEW` failure value** (Pitfalls): `$8000_000F`, so test with `< 0`, never against −1; used unchecked, it names lock 15

### Changed

- **Recipe R3** keeps the newest command and offers it again on the next pass, so a stopped worker cannot hang the writer
- **Recipe R3 demonstration**: the writer issues 20 commands and the worker runs about seven, ending with the newest
- **Recipe R4** offers a job again when the queue is full, so no job is lost
- **Version gate** (Prerequisites): Recipes R1 to R4 carry `{Spin2_v45}` before any code
- **Bitfields** (Newer STRUCT Facilities): `pnut-ts` accepts them under a version directive that is too low
- **Record pointers without brackets** (Recipe R6, Pitfalls): assigning to a record of 4 bytes or fewer compiles and overwrites it
- **Deque** (Going Further): needs a lock once two cogs can add or remove at the same time
- **Example programs**: constants are named and every method is documented
- **DEBUG output** prints each value once, without the variable's name, and every Verify says what to expect
- **Recipe R1** says where its log is: in hub RAM, used by one cog
- **Resources** names the structures this note gives code for: ring buffer, mailbox, and multi-writer queue
- **Revision History** is a table with one line for each version
- **Page layout**: names in code stay on one line, and Recipe R1's listing fits on one page

## v1.0.4 (2026-11-06)

**A record pointer from a method takes brackets, in a child object or the same object.**

### Fixed

- **Record pointers from methods** (Pitfalls): `[pRec] := child.method()` receives the pointer; without the brackets, a record of 5 bytes or more fails to compile
- **Copy and swap** work at any record size

## v1.0.3 (2026-11-05)

**`LOCKNEW`'s failure value is stated as the Spin2 documentation states it.**

### Fixed

- **`LOCKNEW`** (R4 and the Hardware note): returns a negative value when no lock is free; check it with `< 0`

## v1.0.2 (2026-10-03)

**The latest-wins mailbox states its hand-back rule and its one safe non-blocking form.**

### Fixed

- **R3 Latest-Wins Mailbox**: a writer that must never wait packs the command into one long (R5); re-checking the sequence after copying does not make it safe
- **Publish-last**: the writer rewrites a record only after the reader hands it back, through R2's tail or R3's acknowledgement

### Added

- **Example library**: each example file opens with a header naming its purpose and this note's version
- **Cover and PDF properties** carry the version, date and license

## v1.0.1 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this note, including commercially, with attribution and under the same terms.


## v1.0.0 (2026-07-13)

Initial release for community review. A techniques-catalog application note for the Spin2 `STRUCT`
facility, packed, named, typed records, and the worked code for sharing them safely across cogs.
One shared idea (a single hub long is atomic but a multi-field record is not, so a record is
published by writing its fields first and flipping one long last) applied through six runnable
recipes: an in-cog record and array, a lock-free single-producer/single-consumer ring buffer, a
latest-wins command mailbox published with a sequence counter, a lock-guarded multi-writer queue on
the real P2 hardware locks (`LOCKNEW`/`LOCKTRY`/`LOCKREL`), a whole command record packed into a
single atomically-published long with `{Spin2_v54}` member bitfields, and compiler-computed member
offsets with `{Spin2_v53}` `OFFSETOF` for the places raw addressing is unavoidable. Recipes R1–R4
need only `{Spin2_v45}`, so a compiler predating the newer facilities still builds them.

The note carries the counter-intuitive fact at the heart of packed records: fitting a record into
one long does not make it atomic, because each bitfield write is a read-modify-write of the backing
long, atomicity comes from staging the record privately and publishing it in a single store. Every
cross-cog claim here is confirmed on real P2 silicon with two cogs actually contending: each
discipline was measured against a deliberately-broken version of itself, and the broken version was
required to fail before the result was accepted.

Implementation-only by design: the note teaches the worked code and defers the *contract decision*
(which structure to use and why, copy vs. reference) to the P2 Architect's Guide. Every recipe
compiles clean under `pnut-ts -d`. Ships with a downloadable example library of all six programs.
