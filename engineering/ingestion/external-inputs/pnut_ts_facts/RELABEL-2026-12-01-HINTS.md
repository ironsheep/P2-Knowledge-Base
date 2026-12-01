# Trust note (2026-12-01): received requests, no edit

The PNut-TS update requests in this folder are received documents, and their text is not edited. Two of them frame
Chip Gracey's review comments as confirmation. Under the trust ruling of 2026-11-25, such comments are hints
(`engineering/planning/INGESTION-COMPLETION-SPRINT-RULES.md` §2). Read the requests this way:

| Request | Its framing | What actually carries the fact |
|---|---|---|
| `Flash-Loader-P2KB-Update-Request-RCFAST.md` (`:19-22`, `:37`, `:102`, `:166`, `:235-236`, `:259`, `:267`, `:349`, `:353`, `:389`) | "confirmed" by Chip; "~30 MHz (per silicon designer)" | The P2 datasheet gives RCFAST as 20 MHz min, 24 MHz typical, 30 MHz max (`sources/p2-datasheet/p2-datasheet-text.txt:2197`, AC Characteristics). The Silicon Doc guarantees 20 MHz+ (`sources/silicon-doc/silicon-doc-text.txt:2613`, `:2724`). The designer figure is a hint. Where the served KB stands is `central-analysis/DESIGNER-PROVENANCE-AUDIT.md` row J1 and finding O-4 (served text carries the datasheet figures, not the designer's). |
| `archive/P2KB-Gap-XBYTE-SETQ-SETQ2-Mode.md` (`:5-9`, `:203`; git-ignored archive) | "stated directly by Chip Gracey" / "Designer statement (authoritative)" | Next-bytecode-only SETQ2: Silicon Doc `silicon-doc-text.txt:969`. Q after `_RET_ SETQ2`: EF-111 (`CONFIRMED`). Audit row J2. |

The quoted review passages are Chip's own words and stay as received.
