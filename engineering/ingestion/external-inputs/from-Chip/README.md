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

`ls -A` lists eleven entries; `.DS_Store` is a Finder artifact and `README.md` is this file. The other nine:

| Item | Tracked? | What it is |
|---|---|---|
| `P2-KB-gaps-for-simulation.md` | tracked | The places where the KB lacked the detail to build the Spin2 editor's Virtual P2 simulator. Attachment 3 of the cover note below. |
| `math-pasm.txt` | tracked | A 2025 list of PASM2 math operations and patterns; the origin of the `sources/chip-gracey-clarifications/` records of 2025-09-02. |
| `Editor_compiler_simulator.eml` | **untracked** | The cover note (6 Nov 2026), *"PNut-TS running in a single HTML file (editor + download + virtual P2)"*. |
| `p2kb-findings-2026-11.yaml` | **untracked** | The first draft of the November findings, 14 items. The package below carries all of them. |
| `p2kb-findings-2026-11/` | **untracked** | The November findings package: `p2kb-findings-2026-11.yaml` (2 corrections and 25 findings, checked against KB v1.26.0), `bench/` (the bench programs each item names), `silicon/` (what the P2 Edge printed), `README.md`. |
| `p2kb-findings-2026-11-complete.yaml` | **untracked** | The complete findings file, 153 items (24 Nov 2026). |
| `p2kb-correction-2026-12-07-branch.yaml` | **untracked** | One correction (7 Dec 2026): the first instruction after a branch takes at least four clocks, not five. A forum reader quoted the KB's line (v1.26.0, as packed in Propeller Bench); the file carries Chip Gracey's reply and the 13 places it found. |
| `p2kb-findings-2026-12-11-psram.yaml` | **untracked** | Three findings (11 Dec 2026) from a PSRAM driver that ran on a P2 Edge but stalled in Propeller Bench's simulator: `_RET_` on `PUSH`/`POP`, `P_SYNC_IO` and a smart pin's output, and a `WRPIN` with DIR high in transition mode. Two carry Chip's own measurements (20 and 200 MHz); one rests on the Verilog and the driver. |
| `four-with-duplicates/` | **untracked** | The 21 Dec 2026 findings, with duplicate copies of the same files: LUT sharing and the streamer (a first and a corrected version), a `NIXINT` note with its proof program and output, and a second copy of the complete findings file. Nine distinct issues. |

Both December files say Propeller Bench packs this Knowledge Base and keeps its own corrections to its copy
(`tools/kb-corrections.js`), so a fix we serve reaches its users only when it repacks.

The seven untracked items stay untracked by Stephen's standing instruction: they are someone else's working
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

Filed by the from-Chip register sprint (`engineering/history/sprints/FROM-CHIP-FINDINGS-REGISTER-SPRINT-PLAN.md`,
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

**The bench outcome** (the From-Chip bench, 2026-12-15 .. 16, and its follow-on, 2026-12-19 and 22): each of the 81 hints
had one VO row. **80 are answered** by accepted entries (EF-252 … EF-430). **One was struck:** VO-J-107, what a cog runs
past LUT `$3FF`, since no code depends on it (G-055); EF-388 shows that it does not enter hub execution. The campaigns' READMEs list every program, question
and entry (`engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/README.md`
and `…/2026-12-from-chip-follow-on/README.md`).

The table per hint is in the study's `bench-crosscheck.md` ("Outcome per hint"). What the results change in the
served KB was filed as corrections F-742 … F-771 and F-775 … F-791, released in KB v1.27.0 on 2026-12-25
(archive named in `engineering/operations/P2KB-CORRECTION-FINDINGS.md`). The bench needs both campaigns raised (VO-J-176 … VO-J-179,
VO-J-183 … VO-J-195, VO-J-197 … VO-J-215) are answered, and no bench run is owed. A hint stays a hint:
each correction rests on the EF entry, not on the hint.

**The December files** («#557», 2026-12-16), each item chased to the documents, the ledger and every served line:

| Item | Where it went |
|---|---|
| branch: four, not five (`p2kb-correction-2026-12-07-branch.yaml:19`) | Already held: erratum E-035 (the documents disagree), bench EF-128 (a taken branch plus a NOP: 6 clocks, which a first instruction of at least five cannot give) and F-657 (15 served locations, the file's 13 among them; the reader's report added). No new entry. |
| `_RET_` on `PUSH`/`POP` (`p2kb-findings-2026-12-11-psram.yaml:16`) | G-053 and VO-J-180, answered by EF-387: the stack moves once, by the PUSH or the POP, and both return to the instruction after the CALL. The documents' rule read as written says otherwise (E-104); the served rule is corrected by F-778. |
| `P_SYNC_IO` and a smart pin's output (`:34`) | G-054 and VO-J-181: the Silicon Doc v35 (p. 78 figure) and the Hardware Manual's copy draw a flip-flop on the output and one on the input when the bit is set (F-774); answered by EF-400, EF-401 and EF-421. The output register costs 1 clock at 200 MHz and at 10 MHz, for a plain output and for a transition output. The input register, on an Adj input, costs 1 clock at 10, 20, 50, 100 and 150 MHz and shows nothing at 200 MHz, which is the case EF-362 had read. |
| `WRPIN` with DIR high, transition mode (`:55`) | VO-J-182, answered by EF-393: the start was not repeatable and depended on the mode the pin had run before, which agrees with the Silicon Doc's "unpredictable" (`silicon-doc-text.txt:3856`). The served pages already say so; no correction. |

**The 21 December files** («#594», 2026-12-26), the nine issues numbered as our study numbered them:

| Issue | Where it went |
|---|---|
| 1 to 4: `NIXINTx`, a CT interrupt and its event flag, an event during a wait | VO-J-216, VO-J-217 and VO-J-218, run on our bench: EF-433, EF-434, EF-436 and EF-437. Corrected by F-823. |
| 5: LUT sharing while the streamer reads the LUT | The documented half is F-821; what the streamer then outputs is VO-J-219, EF-438, corrected by F-827. |
| 6: lock-event examples on a fixed lock number | F-820, from the Silicon Doc's LOCKS section. |
| 7 to 9 | No change to the KB. |
