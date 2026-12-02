# Closeout — From-Chip study findings, register sprint

Retrospective: `engineering/history/sprints/2026-12-01-FROM-CHIP-FINDINGS-REGISTER-Retrospective.md`

**Plan:** `engineering/history/sprints/FROM-CHIP-FINDINGS-REGISTER-SPRINT-PLAN.md` (archived with this closeout;
opened 2026-12-01, Planning Gate met after three audit rounds, started and tasked 2026-12-01).
**Sprint range:** `ebc73180..cf922b95` (5 commits, one per task), plus three follow-up commits Stephen asked for
after the tasks closed: `b5d91e03`, `69c0f679`, `90aae5b9` (the bench-ledger cross-check, §2 below).
**Build:** none; the ingestion head tags nothing (plan § Sprint start). **Closed:** 2026-12-01.

## 1. Cross-reference table reconciled

The plan's § Tasks table has 6 rows over §1–§7: §6 reading «#522»; §1, §2 and §6 filing «#523»; §3 no task (S9
withdrawn at planning, its study update riding «#526»); §4 «#524»; §5 «#525»; §7 and the Blast Radius «#526». Every
numbered section has a row and every task maps to a section. **No mismatch.** No re-cut, so no archive copies.

## 2. Commitments, section by section

All five tasks are completed on the board, each with its `CLOSED` line (§4 below).

| § | Commitment | Status | Evidence |
|---|---|---|---|
| §1 | E-096 (GETBRK CT flags) and E-097 (pulse order), kind (i), CONFIRMED, E-095's form, ending "Not established …" | SHIPPED | `SOURCE-ERRATA.md:2772`, `:2797` (`01fac634`) |
| §1 | G-050, G-051 in Part A, OPEN, closable by bench, naming their VO rows | SHIPPED | `KNOWLEDGE-GAPS.md:78`, `:79` |
| §1 | F-736, F-737 in batch v1.26.1, served lines, class searches | SHIPPED | `P2KB-CORRECTION-FINDINGS.md:92`, `:108` |
| §1 | Sweep T10 links E-096 | SHIPPED | `central-analysis/FORMAL-SET-CONFLICT-SWEEP.md:302` |
| §1 | Summary block regenerated once; counts (i) 35 + n, total 97 + n | SHIPPED | n = 4: (i) 39, total 101, `audit-errata-summary-lines.py` CLEAN |
| §2 | F-696 rewritten in place to name `smart_pins.yaml:27`, alias search recorded | SHIPPED | `P2KB-CORRECTION-FINDINGS.md:550`, `:555`, `:564` |
| §2 | F-738 (LOC unit served as behaviour), class search | SHIPPED | `P2KB-CORRECTION-FINDINGS.md:123` |
| §3 | S9 withdrawn, no F-entry, evidence in the study | SHIPPED | `analysis/2026-12-01-from-chip-study/STUDY.md` S9 row (untracked record) |
| §4 | VO-J-089 … VO-J-096 jumper-only, free pins, search record; counter | SHIPPED | `VERIFICATION-OPPORTUNITIES.md:142`–`:149` (`3e8d66fd`) |
| §5 | `from-Chip/README.md`, six inputs, hint rule, filed IDs | SHIPPED | `external-inputs/from-Chip/README.md` (`daf87198`, recounted `90aae5b9`) |
| §6 | The Silicon Doc read against itself; NEW list arbiter-verified; ≤ 15 | SHIPPED | `analysis/2026-12-01-from-chip-study/sd-self-check.md` (untracked): 4 NEW, 9 overlaps linked, controls 5 of 5 |
| §6 | NEW filed: E-098 … E-101, G-052, F-739 … F-741, VO-J-097 | SHIPPED | `SOURCE-ERRATA.md:2823`, `:2849`, `:2875`, `:2896`; `KNOWLEDGE-GAPS.md:80`; `P2KB-CORRECTION-FINDINGS.md:140`, `:153`, `:178`; `VERIFICATION-OPPORTUNITIES.md:150` |
| §7 | `AUTHORITATIVE-SOURCES.md:505` points at the kind-(i) group | SHIPPED | `:505` (`cf922b95`) |
| §7 | Dashboard gap line recounted by the status column | SHIPPED | `ingestion/README.md:12`: 52 rows, 19 OPEN (`cf922b95`) |
| §7 | Study S rows carry filed IDs; S9 withdrawn everywhere; §6 Q2, Q4 | SHIPPED | `STUDY.md` tally table and §6 (untracked) |

**Documentation task record.** «#526»'s two `Changed: cf922b95` rows name `AUTHORITATIVE-SOURCES.md` and
`ingestion/README.md`; `git show --name-only cf922b95` lists both. **No finding.**

**Conformance.** The sprint wrote registers and records only: no manual, app-note, guide or served YAML. Guide
conformance PASS, 49 files, at entry and exit. No `strength: gate` row covers a register. No surface was touched
without a row.

**Assertions.** Every new erratum quotes both passages with locators. Every F-entry cites its E-entry and its
served lines, and records its class search. Every VO row names its served lines and what is documented. Hints
are named as hints and cited as evidence nowhere. No assertion contradicts the domain authority.

### Defects found after the tasks closed (Stephen's review), fixed before this closeout

1. **The filings were never checked against the accepted bench ledger.** Stephen: *"F-740 re CORDIC - we should
   already have bench runs for this..."* EF-053, EF-117 and EF-178 time a `GETQX` after a `QMUL`; EF-174 ran the
   six-bit PTR index on silicon. E-099, G-052, F-740, VO-J-097, E-101 and F-741 now cite them, VO-J-097 starts
   with a step 0 that reads the three runs, and every new VO row records its ledger check (`b5d91e03`).
2. **The full cross-check** (Stephen: *"have you cross checked all bench runs against outstanding bench needs?"*),
   recorded in `analysis/2026-12-01-from-chip-study/bench-crosscheck.md`: of the study's 82 bench-owed hints, 1 is
   already answered (EF-123), 17 are partly answered, and 64 are not; **81 still owe a bench run**. All three readers'
   controls were found. Five older VO rows (VO-J-080, -081, -082, -084, -085) still read "PLANNED — Visit 2", though
   Visit 2's accepted entries answer each by id; they now read DONE, and VO-P-002 is clarified (`69c0f679`). The
   README's count follows (`90aae5b9`).

**Certification: every commitment SHIPPED.** No MISSING, PARTIAL or AMBIGUOUS item; no carryover.

## 3. Exit baseline (2026-12-01, tree at `90aae5b9`)

| Gate | Entry (`ea8202f6`) | Exit | |
|---|---|---|---|
| `audit-extraction-digit-density.py --all` | CLEAN 76 | CLEAN 76 | unchanged |
| `audit-ingestion-row-artifacts.py` | CRIT 0 · WARN 10 · INFO 1 | CRIT 0 · WARN 10 · INFO 1 | unchanged |
| `audit-register-hygiene.py --quiet` ×4 | CLEAN | CLEAN | unchanged |
| `audit-errata-summary-lines.py` | CLEAN, lines 8–139 | CLEAN, lines 8–145 | grew by the six (i) rows, as planned |
| `audit-gate-arming.py` | CLEAN | CLEAN | unchanged |
| `audit-kb-pending.py --session` | v1.26.0 · 0 uncommitted · 94 open | v1.26.0 · 0 uncommitted · 100 open | +6, F-736 … F-741 into the held batch, as planned |
| `audit-guide-conformance.py --inventory` | PASS 49 | PASS 49 | unchanged |

**Not worsened.** No deferred failure group existed at entry.

## 4. Tracking at close

- **Completed roster** (board, tag `from-chip-register`, captured before archiving): «#522» Silicon Doc read
  against itself (12 m), «#523» register batch (8 m), «#524» VO rows (1 m), «#525» from-Chip README (1 m), «#526»
  records (1 m). The actual times record board time between `todo_start` and `todo_complete`, not the work.
- **SUPERSEDED:** none. **Paused:** none (`todo_list status:"paused"` empty).
- **`CLOSED` lines:** 5 of 5 closes carry one.
- **Other pending tasks** (not this sprint's, each dispositioned by Stephen): «#431», «#432» suspended
  2026-10-15; «#435», «#436», «#437» held under the YAML hold.

## 5. Follow-ups (each owned elsewhere)

- **Plan 2, the bench-visit plan** (Stephen, 2026-12-01, "two plans"): 81 hints, VO-J-063, VO-J-089 … VO-J-097.
  VO-J-097's step 0 reads EF-053, EF-117 and EF-178 before any run. The 17 PARTLY hints are planned from their
  unmeasured part (`bench-crosscheck.md`).
- **Batch v1.26.1** (held, YAML hold of 2026-11-10): F-736 … F-741 and F-696's `:27` alias.
- **Process proposals** in `feedback_skill_evolution_candidates.md`: a positive control's selector must reach its
  line; a new VO/G or "no bench" claim carries a ledger check of EF/XF bodies; accepting an EF that cites a VO row
  flips that row in the same commit, gated.
