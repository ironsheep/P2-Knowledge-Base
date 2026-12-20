# Campaign — 2026-12 from-Chip follow-on bench (VO-J-063, VO-J-095 … VO-J-196)

**Purpose:** run every bench question the from-Chip bench (`../2026-12-from-chip-bench/README.md`) and the December
from-Chip files left open.

**Outcome:** EF-383 … EF-410, accepted 2026-12-19. 23 of the 24 questions are answered. VO-J-107 (what a cog runs after
the end of LUT) stays open on purpose: EF-388 gives what a programmer needs, that running on does not enter hub
execution. The records are the ledger entries (`../../P2-EMPIRICAL-FINDINGS.md`) and their rows in `../../EF-INDEX.md`.

**Rig:** the same board and runner as the from-Chip bench, with nothing attached to any pin a program uses. Run
2026-12-19: twelve programs in fourteen loads after a power-cycle (`RUN-SHEET.md`), then three programs the same day
(`RUN-SHEET-RERUN.md`). No arm of the second run is void.

## Programs (`tests/`)

| Program | Asks about | Pins | VO-J | EF |
|---|---|---|---|---|
| BV-16 | event flags, COGINIT's C, ALTx before a skipped instruction, LUT-write events | none | 178, 183, 185, 187 | 383–386 |
| BV-17 | `_RET_` on `PUSH` and `POP` | none | 180 | 387 |
| BV-18 | running off the end of LUT | none | 107 (open) | 388 |
| BV-19 | accesses across a hub long boundary while the FIFO is drawn | none | 063 | 389 |
| BV-20 (`async-2`, `async-3`) | async serial: busy flag, receive overrun | P4, P5 | 095, 151, 189 | 391, 392, 408 |
| BV-21 (`output-timing-2`, `-3`) | pulse, transition and PWM outputs | P7–P9 | 182, 186, 188, 194, 196 | 393–397, 409 |
| BV-22 | acknowledge by `WRPIN`; what a result survives | P10, P11 | 177, 191 | 398, 399 |
| BV-23 | `P_SYNC_IO` registers | P12–P15 | 181 | 400, 401 |
| BV-24 | the `%10010` timeout period | P16, P17 | 193 | 402 |
| BV-25 | ADC integrators, reset state, periods, raw-mode C | P20–P23 | 179, 190, 192, 195 | 403–407 |
| BV-26 (`-0` is its canary) | a failing `LOCKNEW` with no debugger | P62 | 184 | 390 |
| BV-27 | an ADC pin's result in reset | P24–P26, P28–P30 | 192 | 410 |

EF-409 partly supersedes EF-395: read the two together (`../../EF-INDEX.md`, RD-8).

## What is where

| Place | Holds |
|---|---|
| `analysis/` | first and second reads; `LANDING.md` (where each result went); `CLASS-SEARCH.md` (every served line compared) |
| `rig-review/` | the review of each program before its run |
| `../2026-12-from-chip-bench/bench/` | the runner, both manifests, and the untracked logs |

What the results change in the served KB is F-775 … F-781 and eleven updated entries in
`engineering/operations/P2KB-CORRECTION-FINDINGS.md`. The gaps G-053 and G-054 are answered. Three source errata
(E-102 … E-104) and three new bench questions (VO-J-197 … VO-J-199) were filed.
