# P2KB contract-gaps sprint — retrospective

**Sprint:** contract-gaps («#442»–«#468»), 2026-11-07 → 2026-11-10. **Shipped:** KB v1.26.0.
**Closeout:** `2026-11-10-p2kb-contract-gaps-CLOSEOUT.md` (bookend commit 70f66cd9). **Plan:**
`P2KB-CONTRACT-GAPS-SPRINT-PLAN.md` (this directory).
**Context for every lesson below:** on 2026-11-10 Stephen held the YAML head: *"We're not making YAML
changes yet while we get some other things resolved and practices established before we go forward
again."* The practice themes in §5 are offered as input to that settling.

## 1. Floor

- **Plan revisions by cause:** 2. §17.10 — cause 4 (a known item left undispositioned; range-1 row 92
  recorded it and no package took it) → `sprint-plan` §5 aspect 3. §17.11 — recorded as cause 2, but its
  own text says *"a premise planning did not check"* (certification had dropped the `compiler_*` blocks
  as unsourced, and they contradicted certified fields): that is **cause 3** (a premise unmeasured) →
  aspect 4. Re-coded here; the plan's line is left as written (archived). **Code 6:** none, so no
  re-test owed.
- **`CLOSED:` lines:** 27 closes, 0 with no line, 0 with no value. Shape drift: 13 lines («#456» on)
  carry no `simplify` result; «#462» and «#463» carry no gate result. Each has a commit; the omission
  started when task closing moved to dated prose lines mid-sprint.
- **Buffer prune:** 5 entries deleted as terminal (ABSORBED, confirmed in central text: D3 *fix the
  source*; `sprint-retrospective` §5 lifecycle; the falsification bar's *checks sharing an input are one
  check* and *the instrument's scope comes from the task*; `task-handoff` *the gates cover what the
  change reaches*). Snapshot check: 42 lines removed, all inside those five entries; the only other
  changed line is the file's own timestamp. 96 entries remain.
- **Punch list (yaml head = the register):** added this sprint F-640 … F-650 (F-640, F-643 since closed);
  open now 20 findings plus 5 guardrails; oldest open F-332 (2026-08-24, 78 days, not KB). Document
  production punch list swept (5 resolved items archived; no RESOLVED heading left).

## 2. Discovered perspectives

- The KB's founding text had never been read as a whole: every gate fires on change, so content that
  merely existed was unaudited. Whole-file certification found defects in files the sprint touched for
  one line.
- A walk's MATCH verdict is a claim like any other. The sprint met this **twice**: «#456» found the
  range-5 walk had marked true hub facts in ways that led a fix pass to remove them, and the closeout's
  first sample of ranges 5–8 found FIT's limit stated wrongly (F-649).
- The pnut-ts `compiler_*` tables were served as fact for months and contradicted their own pages; a
  compiler table is a tool's view, not a Parallax statement.
- Bench rigs need a control on every premise: arm D failed its control because the expected constant was
  computed from an assumed assembler rule, not because silicon was wrong.

## 3. Process insights

- **Worked:** the pre-tag certification gate (504 rows, 0 missing at release); dispatching walk ranges
  and audits to fresh agents with the arbiter re-checking every non-SHIPPED return (it caught a
  non-existent path and a mis-flagged AMBIGUOUS at closeout); the bench run filling the window while YAML
  tasks proceeded.
- **Friction:** todo-mcp's 10,000-character task cap forced condensed bodies; audit briefs asked
  read-only agents to write files; fixers invented provenance keys; the change-set audit ran on the
  working tree before the content commit. All are recorded in the buffer with proposed homes.
- **Certification does not converge in one pass:** «#445» needed seven independent audits, «#453» and
  «#456» four each. Estimates that assume one read are wrong for founding text.

## 4. Quality and efficiency

- Slower than planned: whole-file certification (multi-round audits) and the encoding-key repoint
  (140 → 186 files as the class search widened).
- Faster: the Silicon Doc carriage ledger turned closeout checks into line lookups (SD line → YAML home).

## 5. Methodology lessons (the buffer's 36 entries from this sprint, grouped; none terminal)

All are kept: each is a `PROPOSAL` or `Deferred` with work attached. Grouped by the planning step that
would have caught them, which is where the fix belongs:

| Theme | Entries (buffer, 2026-11-07…10) | Planning step that catches it |
|---|---|---|
| A verdict is re-read before it is relied on (walk MATCH, register readings, fixer corrections, closeout returns) | MATCH taken at face value («#456»; closeout ranges 5–8), register reading carried into a finding, fixer correction wrong («#453»), closeout path claim | `plan-to-tasks`: every walk or audit task carries a seeded sample re-read as a deliverable; the range-file template has the section, and a closeout check looks for it — **recurred within the sprint: propose moving it to structure** (a gate that refuses a range file without a sample section) |
| Release-audit mechanics | change-set audit on the working tree; class search after a removal; invented `*_source` keys; validator-rejected shapes; briefs asking read-only agents to write | `release-yamls` §1.5 and the dispatch brief: name the audited commit, run the removal class grep, list allowed keys, return text |
| Inherited content is never audited | checks fire on change only; ingestion done = extraction, not carriage; per-instruction pages not linked to governing architecture pages | the separate process plan the sprint already named (carriage in ingestion's done; certification waves) |
| Plan facts go stale between gate and execution | tooling counts wrong on re-open; task file counts stale; estimates assume one certification pass | `sprint-start`: re-measure every count the plan states; `plan-to-tasks`: multi-round certification estimate |
| Bench rig construction | premise controls; expected constants by assumption; session-end form not acted on | the bench section of `sprint-plan`: compile and dry-run prototypes at the gate (already proven to catch three errors) |
| Doctrine (four entries) | naming by the tree; served surface earns each line; classify the population first; a turn must not end with no agent running | already written to `.claude/doctrine-overlay.md`; central's doctrine is Stephen's |

**Attention lines flagged and still broken:** the dispatch rules flagged quote-the-source; «#455» shows
the arbiter's own inline fixes skipped it. Candidate: move the rule from prose to the point of action
(the arbiter's fix step).

**Tracking audit recurrence:** context sat at 86 keys at sprint start and 84 at exit, both in the 75–100
audit band, with the same old parked pointers (Donna, IOSP campaign, the 2026-08 YAML-release park)
carried both times. Second observation: recorded in the buffer.

## 6. Downstream impact

- **Enables:** a certification record and gate any later YAML release must satisfy; a Silicon Doc
  carriage ledger with every heading's KB home; four canonical pages; a bench campaign pattern
  (supervisor plus worker, controls first) reusable for the next campaign.
- **Leaves open:** batch v1.26.1 (F-644 … F-650), held; the manual-reach list for a focused manual pass;
  the process plan for carriage-in-ingestion and certification waves, not yet written.

## 7. Verdict

Process learning worth acting on. The strongest single lesson is that **a verdict is a claim until
someone re-reads it**; it surfaced four separate times in one sprint, and its fix belongs in structure,
not prose. All proposals wait on Stephen, and they fit the practice-setting he has called before YAML
work resumes.
