# Campaign — 2026-12 from-Chip bench (VO-J-089 … VO-J-176)

**Purpose:** answer on silicon the 81 hints from Chip Gracey's files that no Parallax document and no earlier bench
result settled, with the open rows of the verification register that fitted the same rigs. A hint is never evidence:
each result stands on its own run (`engineering/ingestion/external-inputs/from-Chip/README.md`).

**Outcome:** EF-252 … EF-382, accepted 2026-12-15 and 2026-12-16. 78 of the 81 hints were answered here and two more
by the follow-on campaign (`../2026-12-from-chip-follow-on/README.md`). One was struck, since no code depends on it:
VO-J-107, what a cog runs after the end of LUT (G-055). The records are the ledger entries (`../../P2-EMPIRICAL-FINDINGS.md`) and their rows in
`../../EF-INDEX.md`; this page only leads to them.

**Rig:** one P2 Edge board, Rev C, 200 MHz from its 20 MHz crystal, run unattended by `bench/run-bench.sh`
(`bench/README.md`). Bare board, except BV-15, which needs one bare wire from P0 to P2. This board breaks out
P0 to P31 only, so anything earlier campaigns drove on P32 and above was void and was taken again (last table).

## Programs (`tests/`)

| Program | Asks about | VO-J | EF |
|---|---|---|---|
| BV-00 | control: a program that never ends, to prove the runner's time-out | none | none |
| BV-01 | which `GETBRK` bit is which CT event | 089 | 280 |
| BV-02 | cog core: LOC, ALTR, SETQ time-outs, XBYTE and interrupts, start state, SETSE, PTRx wrap | 090, 098–106 | 281–292 |
| BV-02-b | running off the end of LUT | 107 (struck) | none |
| BV-03 | CORDIC latency, COGINIT, COGID, locks | 097, 108–114 | 293–301 |
| BV-04a | the hub FIFO driven from cog code | 094, 115, 119–122, 125 | 302–309 |
| BV-04b | the hub FIFO under hub execution | 116, 123, 124 | 310–314 |
| BV-04c | FIFO instructions executed from hub RAM | 116–118 | 315–318 |
| BV-05 | hub RAM seen by two cogs | 063 (undrawn FIFO), 126–128 | 319–322 |
| BV-06 | streamer start, NCO phase and rate, event flags | 129–132 | 323–329 |
| BV-07 | pulse/cycle waveform order | 091 | 330–332 |
| BV-08 | when the smart-pin output modes act | 093, 096, 133–138 | 333–339 |
| BV-09 | writes and acknowledges to a smart pin | 139–143 | 340–345 |
| BV-10 | counter and timer modes | 144–148 | 346–352 |
| BV-11 | async serial transmit | 149, 150; 095 and 151 went to the follow-on | 353, 354, 380 |
| BV-12 | the internally clocked ADC mode | 092, 152–156 | 355–359, 381 |
| BV-13 | pad inputs, read-back timing, OTHER outputs, DAC modes | 157–163 | 360–371 |
| BV-14 | the streamer and the pins | 164–168 | 372–379 |
| BV-15 | pad and analog behaviour over one wire | 169–174, 176 | 252–260, 276–279 |

VO-J-175 was struck by Stephen on 2026-12-16; its row says why.

## Earlier entries taken again on P0 to P31

EF-261 … EF-275 and EF-382 replace entries whose rigs used P32 and above. Their programs are the original campaigns'
(`bench/manifest-rerun-c.txt`, `bench/manifest-rerun-4.txt`), with `test72` and `test73` here. Each replaced entry's
row in `../../EF-INDEX.md` names its replacement.

## What is where

| Place | Holds |
|---|---|
| `RUN-SHEET-*.md`, `bench/manifest-*.txt` | what was run, in order |
| `PILOT-RESULT.md`, `runner-proof/` | the proof of the runner |
| `rig-review/` | the review of each program before its run |
| `analysis/` | first and second reads, `FILING-PLAN.md`, and `CLASS-SEARCH.md` (every served line compared) |
| `bench/logs/`, `bench/run-summary.md` | raw logs and the runner's record; not tracked |

What the results change in the served KB is F-742 … F-771 in `engineering/operations/P2KB-CORRECTION-FINDINGS.md`.
