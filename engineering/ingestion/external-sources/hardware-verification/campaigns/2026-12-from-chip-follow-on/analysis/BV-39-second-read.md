# BV-39 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-164134.log` (L = log file line), program `CF/tests/test-bv-39-named-cog.spin2`
(S = program line). Register VO-J-214 (arm R), VO-J-215 (arm I). No pins, 200 MHz, one board, 2026-12-22.

**Order kept.** Sections 0 to 3 were derived, and the verdicts recorded in the reader's scratch, before `BV-39.md` was
opened; the comparison is section 4.
**Method.** `/tmp/claude-1000/s/339677076628/scratchpad/sr589/bv39.py` (`python3 -I`): every case line recomputed
(reporting cog, old beat, C against the search rule, D, Spin2 results).
**Build.** `bench/build/test-bv-39-named-cog.bin`, 12,919 bytes, md5 `0471c8b95b5b1b579c4e460b5e068b65`.

## 0. Log integrity and legs
153 report lines counted, 153 stated (L174); `=== END ===` L175. Legs held (L26-L28). No `SETUP-FAILED`,
`PROBE-DID-NOT-STOP` or `ANOTHER COG STOPPED`. The last `Cog0  INIT` line is L20, so id 8 did not restart cog 0.

## 1. Verdicts
| Arm | Case lines | Calls (3 runs) | Verdict | Mismatches |
|---|---|---|---|---|
| R, running cogs 1..7 | 63 | 189 | REPLACED; C SEARCH; Spin2 BIT31-IS-C (126 results) | 0 |
| I, ids 9..15 | 63 | 126 | NOTHING; C SEARCH | 0 |
| I, id 8 | 9 | 18 | NOTHING; C SEARCH | 0 |

C is the search rule in every case line. D went in as `$A5A5_5A0n` and came out as the id (`$0000_000n`), including ids
8 to 15, where nothing started and where C was 1: never the `$F` of a failed new-cog start (L28; SD:383-386).

## 2. Is a named start of a running cog proved to replace the program?
Yes, within the coverage. Each parker was seen beating before the call (S:152-154). After it the probe reported its own
`COGID` as n, and a cog runs one program. The stopped beat alone would not show it (the probe stops itself); the report
does.

## 3. Can "nothing started" for 8..15 miss a start?
- **All-running set: no.** Cogs 1..7 all went on beating and cog 0 went on, so no cog was restarted (ids 8..15, both
  forms, 3 runs).
- **Sets with free cogs: only in a narrow way.** A start on a free cog is seen through the probe's report, which needs
  the image at `@probe` and `PTRA = @prbId`, within 20 ms. A start that ran something else, or with another `PTRA`, and
  then stopped would be unseen. A cog left running would have failed `free_all` (S:167, S:213-226). The legs show the
  report path works for ids 2 and 3.

## 4. Comparison with `BV-39.md`
Table, counts, legs and integrity agree. Three statements are wrong:

1. "D was unchanged." D was overwritten. Replace with: "With `WC`, D held only the id afterwards (`$A5A5_5A0n` became
   n), for running cogs 1 to 7 and for ids 8 to 15 alike."
2. "**With free cogs, naming 8 to 15 started nothing and returned a non-negative number equal to the id**, so the result
   does not show the failure either." False: with cogs 1, 3, 5, 7 free and 2, 4, 6 running, ids 9, 11, 13 and 15
   returned `$8000_000n` (L104, L106, L108, L110). Replace with: "**Naming 8 to 15 started nothing in every set.** The
   Spin2 `COGINIT()` result was the id with the search's C in bit 31: non-negative for an even id while any cog was
   free and for an odd id while an even/odd pair was wholly free, negative otherwise. Neither C nor the result says
   whether anything started." `COGSPIN()` was not called with 8 to 15.
3. "Not shown: ... `D[5]` = 1 with a running cog." `COGSPIN()` sets D[5] and was run on every running case (EF-411).
   Replace with: "a PASM2 `COGINIT` with `D[5]` = 1".

"The sign says nothing about the named start" is right and stands.

Add to "Not shown": the limit of section 3 for sets with free cogs; the replaced program was a cog-exec PASM loop only
(not a Spin2 cog, a debug-enabled cog, or one holding locks or pins).

**Draft sentence.** "Naming a running cog 1 to 7 (PASM2 `COGINIT` with D[5] = 0, Spin2 `COGINIT()` and `COGSPIN()`)
replaced its program; naming id 8 to 15 (PASM2 `COGINIT`, Spin2 `COGINIT()`) started nothing. In both, C, and bit 31 of
the Spin2 result, matched the free-cog search that D[0] selects, not whether the named start happened, and with `WC` D
held the id afterwards."
