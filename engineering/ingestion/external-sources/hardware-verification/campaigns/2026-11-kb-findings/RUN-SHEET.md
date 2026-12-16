# Run sheet — KB findings bench, November 2026

One program. **Bare board, nothing attached, no jumpers.**

**For the run**
1. USB serial connected (DEBUG on P62/P63). Board on its 20 MHz crystal.
2. Build `pnut-ts -d tests/test-f361-f564-subpin-cogstop.spin2`, load to RAM with DEBUG on.
3. **Save the whole console output** to `tests/logs/test-f361-f564-subpin-cogstop.log`.
4. If no `=== END ===` appears within the hang limit: power-cycle, note the last line seen, and send it. That is a hang, not a result.

| Program | Pins in use (keep clear) | Runs | Hang limit | Look for |
|---|---|---|---|---|
| `test-f361-f564-subpin-cogstop.spin2` | **P0–P2, P32–P47** (driven) | under 1 s | 20 s | `VERDICT` lines, `=== END ===` |

**Questions**
- **F-361, VO-J-005 arm B:** which pins a 2-pin and a 4-pin streamer capture read at each base.
- **F-564:** what COGSTOP leaves on a plain pin and on a smart pin the stopped cog configured.

**Reading it.** Each question has arms that must come out both ways. `INCONCLUSIVE` or `RIG FAIL` means a control missed, so the run is not a result: send the log as it is.

**Rig review: pins moved for the re-run (2026-12-15) — pending independent review.** EF-105 was taken on P0–P2 and P32–P47. The bench board breaks out
P0–P31 only, so the entry is void until re-run on cleared pins. `test-f361-f564-subpin-cogstop.spin2` now uses P16–P31 for question 1 (`GUARD_LO` 32 → 16: 4-pin bases 16, 20, 24, 28;
2-pin bases 16…30; the swapped-level tails read bases 20 and 18) and P4–P6 for question 2 (`PIN_D`/`PIN_S`/`PIN_M` 0/1/2 → 4/5/6; the monitor's A input stays relative -1).
The claim ("a 2-pin or 4-pin capture reads from the pin its base names; a stopped cog's OUT and DIR no longer reach a pin") names no group; the entry's limit "bases in P32..P47 only" becomes bases in P16..P31.
The program did not drive P0 and P2 against each other (P2 is an input monitor whose A input is P1), but it did drive P0 and P1, so question 2 was moved off P0–P2 too.
The `P0`/`P1`/`P2` labels in the printed question-2 line are arm names, not pins. Streamer words are built from `base << 17` at run time, so no constant changed.
End lines: a line counter (`nLines`, incremented at every `debug()`) feeds `--- end of report: N lines above ---`, then 100 ms, then the existing `=== END ===` and `DEBUG_END_SESSION`.
Built `pnut-ts -d` 13,415 bytes, 36 DEBUG records, 2,189 bytes DEBUG data; text only. Status: pending independent review.
