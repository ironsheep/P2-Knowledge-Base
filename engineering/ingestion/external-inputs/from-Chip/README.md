# from-Chip — inputs from Chip Gracey, and how they were read

This folder holds material Chip Gracey sent to the P2 Knowledge Base, and this file is its ingest record: what
is here, which of it is tracked, how it is to be read, and where each item went.

## The reading rule

**Every item in this folder is a hint.** A person's clarifications, measurements and comments, the chip
designer's included, are never cited as the source of a fact. A hint is chased to an ingested Parallax document
or to a bench run of our own, and only that proof carries weight (`engineering/ingestion/AUTHORITATIVE-SOURCES.md`
`:492`, the trust tiers, and `:500`, the authority order). Stephen, 2026-12-01: *"all are just hints that we need
to chase to ingested sources or bench runs."* A bench output in this folder is a hint too, however it was
measured.

## What is here

`ls -A` lists seven entries; `.DS_Store` is a Finder artifact and not an input. The other six:

| Item | Tracked? | What it is |
|---|---|---|
| `P2-KB-gaps-for-simulation.md` | tracked | The places where the KB lacked the detail to build the Spin2 editor's Virtual P2 simulator. Attachment 3 of the cover note below. |
| `math-pasm.txt` | tracked | A 2025 list of PASM2 math operations and patterns; the origin of the `sources/chip-gracey-clarifications/` records of 2025-09-02. |
| `Editor_compiler_simulator.eml` | **untracked** | The cover note (6 Nov 2026), *"PNut-TS running in a single HTML file (editor + download + virtual P2)"*. |
| `p2kb-findings-2026-11.yaml` | **untracked** | The first draft of the November findings, 14 items. The package below carries all of them. |
| `p2kb-findings-2026-11/` | **untracked** | The November findings package: `p2kb-findings-2026-11.yaml` (2 corrections and 25 findings, checked against KB v1.26.0), `bench/` (the bench programs each item names), `silicon/` (what the P2 Edge printed), `README.md`. |
| `p2kb-findings-2026-11-complete.yaml` | **untracked** | The complete findings file, 153 items (24 Nov 2026). |

The four untracked items stay untracked by Stephen's standing instruction: they are someone else's working
material, read here, not republished. Do not stage them.

**Not saved here.** The cover note names two more attachments that were never saved to this folder
(`Editor_compiler_simulator.eml:171-189`): `spin2-editor.min.html` (the editor, compiler, loader and simulator
in one file) and `pnut-ts-web.zip` (how PNut-TS was packaged for the browser). Neither is an input to the KB.

## How it was read

- `engineering/analysis/2026-11-07-chip-simulator-gaps-vs-kb-purpose.md` (tracked): the simulator-gaps note
  read against what the KB is for.
- `engineering/analysis/2026-11-13-agent-findings-triage/STUDY.md` (untracked working record): the first
  triage of the findings.
- `engineering/analysis/2026-12-01-from-chip-study/STUDY.md` (untracked working record), with its Part 4
  appendices `part4-group1.md` … `part4-group5.md` and the Silicon Doc self-check `sd-self-check.md`: the study
  of everything in this folder against the KB, the Parallax documents and our bench ledger.

## Where it went

Filed by the from-Chip register sprint (`engineering/planning/FROM-CHIP-FINDINGS-REGISTER-SPRINT-PLAN.md`,
2026-12-01). Each entry rests on a Parallax document, the assembler or our bench, and names the hint that
pointed at it only as a hint.

| Register | IDs |
|---|---|
| `engineering/ingestion/SOURCE-ERRATA.md` | E-096 (GETBRK CT flags), E-097 (pulse-mode order), and from the Silicon Doc self-check E-098 (WMLONG immediate D), E-099 (CORDIC result latency), E-100 (the CORDIC demo's ALTS comment), E-101 (PTR index width) |
| `engineering/ingestion/KNOWLEDGE-GAPS.md` | G-050, G-051, G-052 |
| `engineering/operations/P2KB-CORRECTION-FINDINGS.md` | F-736 … F-741; F-696 rewritten in place (the `smart_pins.yaml:27` alias) |
| `engineering/ingestion/external-sources/hardware-verification/VERIFICATION-OPPORTUNITIES.md` | VO-J-089 … VO-J-097 |

The complete file's other 136 items (the 2026-11-13 triage already rowed 17 of the 153) were chased in the
study's Part 4: 35 are already settled by what we hold, 19 fail the need test, and 82 need a bench run, or for a
document conflict a Parallax revision (`engineering/analysis/2026-12-01-from-chip-study/STUDY.md:48`, `:125`).
A cross-check of those 82 against the accepted bench ledger (2026-12-01,
`engineering/analysis/2026-12-01-from-chip-study/bench-crosscheck.md`) found one already answered (EF-123) and 17
partly answered, so **81** owe a bench run. They are the input to a bench-visit plan, written after this sprint.
