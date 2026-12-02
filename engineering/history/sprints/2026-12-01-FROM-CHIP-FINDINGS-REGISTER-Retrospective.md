# Retrospective — From-Chip study findings, register sprint

**Closeout:** `engineering/history/sprints/2026-12-01-FROM-CHIP-FINDINGS-REGISTER-CLOSEOUT.md` · **Plan:**
`engineering/history/sprints/FROM-CHIP-FINDINGS-REGISTER-SPRINT-PLAN.md` · **Build:** none (ingestion head).

## Floor

- **Plan revisions by cause:** 1 revision line (plan §6, `:271`), **cause 6**, owner-initiated: Stephen took the
  worked-example pass in at the final scope adjustment. Re-tested: no planning step missed it. The pass was in the
  buffer at planning time, and the final scope adjustment is the step that offered it. **Stands as 6.**
- **`CLOSED:` lines:** 5 of 5 closes carry one; none is missing a value. No `SUPERSEDED` task.
- **Punch-list read** (the YAML-set register `P2KB-CORRECTION-FINDINGS.md`):
  - Added this sprint: 6 entries (F-736 … F-741), plus F-696 rewritten.
  - Open entries naming the KB: 100 (`audit-kb-pending.py`).
  - Oldest open: F-280 (2026-08-25, about 14 weeks), PARTIAL.
- **Buffer prune:** 0 deleted; no entry reached a terminal verdict (§ Methodology lessons). Snapshot check: `diff`
  against the pre-triage copy removes only the re-tagged entries' `local home` lines, one misplaced `source` line
  (restored to its own entry) and the timestamp. 179 entries before the edits, 179 after, then one added.

## Discovered perspectives

- The Silicon Doc contradicts itself in its own listings, not only in its prose. Four of the six new errata are
  worked examples, listing comments or summary lines against the rule they illustrate.
- The compiler and our bench settled three of the six on the spot (E-098, E-100, E-101). A self-contradiction often
  has a cheap tie-breaker in hand.
- **Our bench ledger already held answers we were about to ask for again:** CORDIC timing (EF-053, EF-117,
  EF-178), the PTR index on silicon (EF-174), an AUGS/AUGD hint (EF-123), and five VO rows done but marked
  PLANNED. Stephen caught the first; the full cross-check found the rest.
- A reader's "precision note" is where real conflicts hide. Reader 3 worked the pulse rule correctly, then
  reconciled the clash away as "rotated".

## Process insights

- **Worked:** controls placed in the reading pass, unannounced, including the widened selector given to all
  readers. One miss triggered the plan's re-run rule, and the re-run found two further conflicts besides its
  controls.
- **Worked:** overlap control against the kind-(i) table. 9 reader DISAGREES were existing entries (E-026, E-029,
  E-032, E-046, E-047, E-054, E-078, plus the planned E-096 and E-097), and none was re-filed.
- **Didn't:** the plan's search record covered the open VO rows only, so the filings repeated it.
  "Searched" meant "searched where the plan said".
- **Didn't, caught before commit:** I wrote two class-search results before running them, and one derived claim
  ("two clocks off"). Re-running the searches changed F-736's record. A result is written after the command runs,
  never as a prediction of it.

## Quality and efficiency

- **Faster:** filing. With the NEW list arbiter-verified and IDs allocated up front, «#523» filed six errata, three
  gaps and six corrections in one batch with one summary regeneration.
- **Slower:** the summary-block regeneration (a 138-line Edit, read twice), the third time this problem has
  recurred (buffer entry, severity raised). Later amendments kept line counts fixed to avoid it.
- **Rework:** one commit of corrections after Stephen's question, and one of VO status corrections. Both came
  from checks the plan had not asked for.

## Downstream impact

- **Enables:** plan 2 starts from a checked queue (81 hints, 17 of them narrowed). VO-J-097 may close on reading
  existing runs. F-739 (WMLONG) and F-741 (PTR index) are ready to apply without a bench run when the YAML hold
  lifts.
- **Destabilizes:** batch v1.26.1 grows to 100 open entries. F-740 touches 72 served lines and carries a proposal
  that awaits VO-J-097's step 0.

## Methodology lessons (7 buffer entries from this sprint and its study, 1 added at this retrospective)

| Entry | Verdict (promotion-source) | Where |
|---|---|---|
| Bench needs checked against the open VO rows, not the ledger | **Adopted** (ledger check in the `sprint-plan` overlay; flip-with-acceptance in the VO register's Lifecycle); gate half kept as PROPOSAL | `.claude/skills/sprint-plan/project-overlay.md`; `VERIFICATION-OPPORTUNITIES.md` § Lifecycle |
| Positive control not reachable by the item selector | **Adopted** | `sprint-plan` overlay |
| "Documented but not served" judged from one page | **Adopted** | `sprint-plan` overlay |
| Silicon Doc worked examples not checked | **Applied in part**: the pass ran (§6); re-tagged to the remaining half (add to `ingest-source` pass 6; other formal documents) | buffer |
| The precision-note threshold (new) | **Certified** in use (the re-run caught E-097, E-100, E-101); PROPOSAL to write it into the sweep's verdict rule | buffer |
| Errata summary block breaks on insert | **Deferred**, recurred, severity raised | buffer |
| A study's routings never carried out; fan-out brief placeholder | **Deferred** (study-skill proposals, not this sprint's scope) | buffer |

`attention:` lines flagged and broken: «#523» flagged "no inference or derivation". A derived phrase was drafted
in F-737 and removed before the commit; nothing broken reached a register. No promotion to central proposed yet:
each adopted rule is certified PENDING and has one project behind it.

## What this sprint made cheaper (cost change)

- **VO-J-097 (CORDIC latency):** may now close without a bench visit, on reading EF-053, EF-117 and EF-178.
- **F-739 and F-741:** settled by the assembler and EF-174, so both are bench-free fixes waiting only on the YAML
  hold.
- **The 17 PARTLY hints:** each arm shrinks to its unmeasured part, and plan 2 plans those, not the hint's whole
  claim.
- **The other formal documents' self-check** (Hardware Manual, PASM2 Manual, Spin2 v55): the method, its selector
  rule and its verdict rule now exist; running it is a copy of §6.

**Verdict:** clean execution of the plan, with real process learning from the review after it. Every bench need
is checked against our ledger bodies, and a run's acceptance closes its VO row. Both are now adopted locally.
