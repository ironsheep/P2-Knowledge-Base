# Campaign — 2026-12 interrupts and open gaps (VO-J-216 … VO-J-232)

**Purpose:** answer in one bench visit the seventeen questions filed on 2026-12-25: five on interrupts and LUT sharing
(four raised by the latest from-Chip findings, which are indicators only, and the open half of EF-112), and twelve from
`engineering/ingestion/KNOWLEDGE-GAPS.md`.

**Status:** complete. Run 2026-12-26, seven of seven to their end lines, every leg and control held. Each log was read
twice, separately (`analysis/`), and the results are accepted as EF-433 to EF-452; VO-J-216 to VO-J-232 are DONE.
G-067 (the Edge module's revision) is still open: it needs what is printed on the module.

**Rig:** one P2 Edge board (Rev C), bare: no wire, nothing attached to P4 to P7. Pins are the fewest, from P4 up, and shared:
every load starts with a reset, and each program sets its own pins. The runner is `../2026-12-from-chip-bench/bench/`.

## Programs (`tests/`)

Each filed row belongs to exactly one program. The row in `../../VERIFICATION-OPPORTUNITIES.md` holds the question, the
outcomes fixed in advance and both control legs; a program implements its row and does not restate it differently.

| Program | Asks about | Pins | VO-J | Gap |
|---|---|---|---|---|
| BV-40 nixint | `NIXINTx` beside the branch, in `STALLI`..`ALLOWI`, last in a `REP`, after `SETINTx #0`; `STALLI` against `TRGINT2` and `TRGINT3` | none | 216, 220 | |
| BV-41 interrupt-return | a source still asserted at `RETIx`; a target already passed; an event during `WAITX` | none | 217, 218 | G-069 |
| BV-42 lut-share-streamer | a partner's LUT write against the streamer's read | P4–P7 | 219 | |
| BV-43 operand-rules | two DIR changes in a row; ALTx index step; `JMPREL` origin; ALTx before a `##` operand | P4–P7 | 221, 224, 225, 226 | G-057, G-060, G-061, G-062, G-068 |
| BV-44 rep-and-branches | `SKIPF` into `REP`; `CALL`, `RET` and `DJNZ` in `REP`; hub branch targets off a long boundary | none | 222, 223 | G-058, G-059 |
| BV-45 math | float overflow; `GETCRC`; CORDIC lengths near `$7FFF_FFFF` | none | 227, 228, 231 | G-064, G-065, G-072 |
| BV-46 smart-pins | DAC modes at TT `%10`; first settled SINC2 sampling report; USB lower-pin write | P4–P7 | 229, 230, 232 | G-044, G-066, G-070 |

VO-J-219's row names P8 to P15; BV-42 uses P4 to P7 instead, under the fewest-pins rule. Four lanes carry the table's
values as well as eight do.

G-067 needs no program: the run sheet asks for the revision printed on the Edge module.

## Construction rules

Carried unchanged from the two earlier from-Chip campaigns:

1. A program is compiled with `pnut-ts -d`, runs at `_clkfreq = 200_000_000`, sets `DEBUG_COGS = %0000_0001`, and prints
   through one `debug(zstr_(@lineBuf))` record with lines formatted in hub RAM. DEBUG data stays far below 5.8 KB.
2. The header states: why, registers, possible outcomes, legs, arms, gate basis, coverage, arm table with line numbers, rig,
   debugger, how to run with the hang limit. ASCII only, 118 columns at most.
3. Every arm has a + leg and a − leg. No leg is the effect its arm measures.
4. A value no source states is printed and never gated on. Every gate names its basis: a source line, an EF entry, or a row of
   the same program on the same path.
5. The value each gate expects on a chip that behaves as its sources say is worked out before review.
6. Every arm has an outcome for "matches none of the above", and that outcome prints the raw values.
7. A reading that expects the old level or no event carries a proof, on the same path, that a change would have been seen.
8. A count or flag covers every run it is claimed for; a verdict never rests on the first run alone.
9. A clock count that decides an equality carries a twin (one clock longer steps exactly 1) and a release twin (steps 0).
10. Engines start by `COGINIT` and write their done flag last; cog 0 waits with a timeout and stops only cogs it started.
    Two-cog rigs are structural, and a control that does not fire makes the arm inconclusive.
11. An engine that can loop forever has its own way out, and cog 0 reports the hang as an outcome.
12. Loops guard a count of 0: `repeat i from 0 to n-1` counts down when n is 0.
13. The last two lines are `--- end of report: N lines above ---` and `=== END ===`, on every path.
14. No outcome's name carries the value a designer finding predicts. No designer code is copied.
15. Source comments describe the code: no task ids, no test results.

A narrower claim chosen after a result never overrides the outcome fixed in advance.

## Order of work

1. Rows filed and committed (2026-12-25).
2. Programs written and compiled.
3. Each program reviewed to READY by a reader who did not write it: `rig-review/BV-NN.md`.
4. The whole set audited: `rig-review/WHOLE-SET-AUDIT.md`.
5. Manifest and `RUN-SHEET.md`; one unattended run.
6. Each log read twice, separately, against the outcomes fixed in advance: `analysis/`.
7. Accepted results become EF entries with their EF-INDEX rows, and the VO-J rows close in the same commit. Corrections to the
   served files are written only after that.
