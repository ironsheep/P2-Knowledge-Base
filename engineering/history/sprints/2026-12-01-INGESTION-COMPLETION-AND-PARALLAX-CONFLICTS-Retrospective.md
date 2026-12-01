# Retrospective — Ingestion completion and Parallax-document conflicts

**Sprint:** ingestion-completion, 2026-11-25 → 2026-12-01 (tasks «#487»–«#520», follow-up «#521»).
**Closeout:** `2026-12-01-INGESTION-COMPLETION-AND-PARALLAX-CONFLICTS-CLOSEOUT.md` (25 of 25 shipped). **Build:** none
(a records sprint; no tag).

## Floor

- **Plan revisions by cause** (20 revision lines in the archived plan):
  - cause 2 (research incomplete): **10**
  - cause 3 (premise unmeasured): **8**
  - cause 4 (known item left undispositioned): **1** (§7.6; already re-coded from 6 during the sprint, plan :1428)
  - cause 6: **1**, **re-coded to cause 1** (owner ruling not applied). The "new information" was Stephen's
    2026-11-27 answer on scratch scripts (plan :1175). It answered a question planning should never have asked:
    D8 already said work that is the agent's own is not a permission. Fix: `sprint-plan` §3, which asks only
    questions measured as his (the candidate at buffer :1241).
  - **Routing.** cause 2 → `sprint-plan` §5 aspect 5 (research); cause 3 → aspect 4 (premises). Together they are
    18 of 20. The research fixes are in Methodology lessons A below.
- **`CLOSED:` lines:** 25 of 25 live tasks carry one. Two («#504», «#511») write `CLOSED 2026-11-30` without the
  colon; the value is present. No close is missing a value. The 9 `SUPERSEDED` tasks are exempt.
- **Punch-list read** (the YAML-set register, `P2KB-CORRECTION-FINDINGS.md`): 16 added this sprint (F-720..F-735),
  106 open in the register, 94 naming the KB. The oldest open entry is F-280 (2026-08-25, about 14 weeks), the
  `pnut_ts` command-name sweep, PARTIAL.
- **Buffer prune:** 0 deleted. The one fully-stamped candidate ("never inline obsolete information") turned out to
  carry a companion rule central does not hold, so it is applied in part and was re-tagged, not deleted. Snapshot
  check: `diff` against the pre-edit copy shows only the added re-tag line, and the frontmatter timestamp.

## Discovered perspectives

- The ledger had been overstating itself: 33 WARN rows, 11 cross-source ✅ with nothing behind them. Measuring a
  claim before trusting it was the sprint's whole yield, not a check on the side.
- Parallax's documents disagree with each other far more than the 2025 "NO CONFLICTS FOUND" record said: 56 new
  errata (E-040..E-095) from 1379 compared pairs.
- A document also disagrees with **itself**, and the pairwise sweep cannot see that. Two Silicon Doc
  self-contradictions (GETBRK CT bits; pulse mode's 0-0-1) surfaced only afterwards, through hints.
- The 2025 derived files were not just stale. Some were wrong, and an audit of record had rated three of them
  "agrees" with no method recorded.

## Process insights

- **Worked:** the single-writer arbiter with fan-out to staging. Sweeps of 113, 478 and 788 pairs merged with no
  ID collisions.
- **Worked:** re-checking every agent claim at its line. It overturned five "not proven" verdicts and caught wrong
  locators (E-092) and over-claimed PARTIALs.
- **Got in the way:** the task-set audit took **seven rounds** (9–15) before SET READY. From round 10 on, most
  findings were defects the previous fold had introduced (buffer :1229, :1247).
- **Got in the way:** register summaries that cite line numbers (the errata head block) break on every
  mid-file insert (buffer :1265, :1347).

## Quality and efficiency

- Execution ran far under estimate. The sweep tasks, estimated at 9 h, took minutes of tracked time because the
  agents did the reading. Planning and auditing were the long pole, about two days.
- Slower than needed: questions to Stephen that were not his (Q-A held six bodies for two days).

## Downstream impact

- **Enables:** a located Parallax passage for every served-KB fix with a document side, which makes batch v1.26.1
  and Phase 2 cheaper. It also enables a trustworthy formal-set capture (25 documents) and a conflict register
  that Phase 2 can cite instead of re-deriving.
- **Destabilizes:** the served KB still carries the pre-sprint lines that the new F-entries name, and stays wrong
  until the YAML hold lifts. Batch v1.26.1 has grown to 94 open entries.

## Methodology lessons (53 buffer entries from this sprint, grouped by the step that should have caught them)

- **A. `sprint-plan` §2 research and §5 premises** (the cause-2 and cause-3 class). Counts were taken by line
  grep, not by the status column (:1208), and the scope was counted from a folder the sprint was filling (:1311).
  Destructive scope was set without a restore-path inventory (:1211, :1329, :1356). Instruments had no negative
  control (:1214). A tool's role was taken from its docstring (:1250). "Cited" was read as "filed" (:1253).
  Instances were treated as the class (:1244). Unread inputs were invisible (:1259, :1284).
  **Proposed:** a `sprint-plan` §2 research checklist. Measure counts by a structured parse; inventory restore
  paths (tracked, ignored, never-committed) for every destructive section; give every instrument a failing
  control; measure a mechanism before planning against its instances. Verdict: **Proposal**, kept.
- **B. `plan-to-tasks` set audit** (:1226, :1229, :1247). The first round should check every class, including
  whether the body can run under its profile; folds are re-audited by class, not by finding. **Proposal**, kept.
- **C. Arbiter merge discipline** (:1262, :1278, :1287, :1290, :1293, :1296, :1317, :1320, :1332, :1362). Every
  merge re-runs the status parse, re-reads cited lines, and stages by explicit path; fan-out briefs are checked
  for unfilled slots. Most of this is already the arbiter's practice; it is not yet written into
  `task-execution`. **Adopted locally in practice**, certification pending.
- **D. Register design** (:1223, :1265, :1347). Summaries cite IDs, not lines; allocators live in the register's
  head only. **Proposal**, kept.
- **E. Tool defects** (:1269, :1272, :1299, :1302). These are tool punch items, not methodology. Kept.
- **F. Records and method** (:1194, :1220, :1232, :1305, :1323, :1326, :1341, :1344, :1350, :1353, :1359, :1365).
  :1232 is **Adopted**: `ingest-source` §5a, «#509». The worked-example-versus-rule pass (:1365) is the new research
  item this sprint's blind spot calls for.
- **Doctrine** (:1191, :1197, :1200, :1203, :1236): judgement, routed to the doctrine overlay. Kept.
- **`attention:` lines against the sprint's corrections: not walked in this retrospective.** The full task text is
  in `tasks/archives/archive_20261201_123547.md`. The walk is owed before any tier move is proposed.

## What this sprint made cheaper (cost change)

- Every open F-entry with a document side now has its passage located in a clean capture and, where documents
  disagree, an E-entry to cite. Fixing those entries no longer starts with a search.
- The from-Chip hint chase took one afternoon *because* the formal set was captured and swept. 35 of 136 hints
  were settled from what we hold.
- G-014, G-043 and Q-006 are answered. The YAML lines that waited on them (HD-Audio, SCAS) are now writable.

**Verdict:** a sprint rich in process learning. Its biggest lesson is upstream of execution: research and
premise checks at plan time (18 of 20 revisions) and the task-set audit's round count.
