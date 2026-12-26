# Campaign — 2026-12 from-Chip follow-on bench (VO-J-063, VO-J-095 … VO-J-215)

**Purpose:** run every bench question the from-Chip bench (`../2026-12-from-chip-bench/README.md`) and the December
from-Chip files left open, and the questions those answers raised.

**Outcome:** EF-383 … EF-430, accepted 2026-12-19 and 2026-12-22. Every question is answered but one: VO-J-107 (what a
cog runs after the end of LUT) was struck on 2026-12-21, because no code depends on it (G-055; EF-388 gives what a
programmer needs, that running on does not enter hub execution). No bench run is owed. The records are the ledger
entries (`../../P2-EMPIRICAL-FINDINGS.md`) and their rows in `../../EF-INDEX.md`.

**Rig:** the same board and runner as the from-Chip bench, with nothing attached to any pin a program uses, except BV-35's
bare wire from P0 to P2. Four run sheets: `RUN-SHEET.md` and `RUN-SHEET-RERUN.md` (2026-12-19), `RUN-SHEET-LAST.md` and
`RUN-SHEET-LAST-RERUN.md` (2026-12-22). No arm is left void.

## Programs (`tests/`)

| Program | Asks about | Pins | VO-J | EF |
|---|---|---|---|---|
| BV-16 | event flags, COGINIT's C, ALTx before a skipped instruction, LUT-write events | none | 178, 183, 185, 187 | 383–386 |
| BV-17 | `_RET_` on `PUSH` and `POP` | none | 180 | 387 |
| BV-18 | running off the end of LUT | none | 107 (struck) | 388 |
| BV-19 | accesses across a hub long boundary while the FIFO is drawn | none | 063 | 389 |
| BV-20 (`async-2`, `async-3`) | async serial: busy flag, receive overrun | P4, P5 | 095, 151, 189 | 391, 392, 408 |
| BV-21 (`output-timing-2`, `-3`) | pulse, transition and PWM outputs | P7–P9 | 182, 186, 188, 194, 196 | 393–397, 409 |
| BV-22 | acknowledge by `WRPIN`; what a result survives | P10, P11 | 177, 191 | 398, 399 |
| BV-23 | `P_SYNC_IO` registers | P12–P15 | 181 | 400, 401 |
| BV-24 | the `%10010` timeout period | P16, P17 | 193 | 402 |
| BV-25 | ADC integrators, reset state, periods, raw-mode C | P20–P23 | 179, 190, 192, 195 | 403–407 |
| BV-26 (`-0` is its canary) | a failing `LOCKNEW` with no debugger | P62 | 184 | 390 |
| BV-27 | an ADC pin's result in reset | P24–P26, P28–P30 | 192 | 410 |
| BV-28 | starting a named, stopped cog; `GETPTR` and a pending ALT across `COGINIT`; `WAITMS` past its bound | none | 197, 201–203, 213 | 411–414 |
| BV-29 | async serial: reusing the pin at busy clear; fewest clocks a bit | P4, P5 | 198, 210 | 419, 420 |
| BV-30 | `P_SYNC_IO` at six system clocks | P4–P7 | 199 | 421 |
| BV-31 (`-2` prints the values) | E7: what follows a released write | none | 200 | 415, 428 |
| BV-32 | the hub slice each cog faces; when each half of a crossing access lands | none | 063, 206 | 416, 417 |
| BV-33 | CORDIC accuracy | none | 204 | 418 |
| BV-34 | clocks from an event to the end of its wait | P4 | 205 | 422 |
| BV-35 | repeated lanes in the 1DAC modes; `XZERO` behind a command | P0 to P2 by wire | 207, 211 | 423, 424 |
| BV-36 | the highest counter input rate | P4, P5 | 209 | 425 |
| BV-37 | what `RDPIN`'s C is in five modes | P4–P7 | 212 | 426 |
| BV-38 | the 32-pin capture rate | P4–P7 | 208 | 427 |
| BV-39 | naming a running cog, and ids 8 to 15 | none | 214, 215 | 429, 430 |

EF-409 partly supersedes EF-395, and EF-428 limits one sentence of EF-415: read each pair together (`../../EF-INDEX.md`).

## What is where

| Place | Holds |
|---|---|
| `analysis/` | first and second reads; `CLASS-SEARCH.md` (every served line compared, and the entry each result went to); `LANDING.md` (register detail for EF-383 … EF-410) |
| `rig-review/` | the review of each program before its run |
| `../2026-12-from-chip-bench/bench/` | the runner, the manifests, and the untracked logs |

What the results change in the served KB is F-775 … F-791 and the older entries updated with them, all released in
KB v1.27.0 on 2026-12-25 (archive named in `engineering/operations/P2KB-CORRECTION-FINDINGS.md`). The gaps G-047, G-053 and G-054 are
answered. Three source errata (E-102 … E-104) were filed.

The records here and in `../2026-12-from-chip-bench/` cite three sprint plans under `engineering/planning/FROM-CHIP-*`.
Those plans closed on 2026-12-22 and are kept locally in `engineering/history/sprints/`; git history holds them up to that
date.
