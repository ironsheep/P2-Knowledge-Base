# P2KB contract-gaps sprint — closeout

Retrospective: `engineering/history/sprints/2026-11-10-p2kb-contract-gaps-Retrospective.md` ·
bookend commit: 70f66cd9

**Plan:** `P2KB-CONTRACT-GAPS-SPRINT-PLAN.md` (archived beside this file at §8; written 2026-11-07, started
2026-11-07). Companions: `engineering/planning/P2KB-CONTRACT-GAPS-MANUAL-REACH.md`,
`P2KB-CONTRACT-GAPS-DISPATCH-RULES.md`. **Head:** `yaml:p2kb`. **Shipped as:** KB v1.26.0 (content
488a70fc, index dd936722, tag v1.26.0, pushed 2026-11-10 00:31 UTC). **Closeout:** 2026-11-10, on
Stephen's word ("/clear then we'll resume and do the closeout").

**Certification: CERTIFIED 2026-11-10, with four carry-overs accepted by Stephen** (F-647 … F-650 in
the held batch v1.26.1; §2.2, §3). Every other commitment is shipped or closed here.

Per-row evidence: `2026-11-10-p2kb-contract-gaps-CLOSEOUT-audit-A.md` (plan §1–§9, 106 rows) and
`…-audit-B.md` (§10–§17, Blast Radius, Planning Gate, 103 rows). Two fresh read-only `task-survey`
agents built them against the current tree; the arbiter re-checked every non-SHIPPED row. **Where
this document and an appendix disagree, this document is the verdict** (the corrections are listed in
§2.3).

---

## 1. Section ↔ task table, reconciled

The plan's `## Tasks (2026-11-07)` table maps §1–§14, §16 (via «#442»), §17.1–§17.10 and the Blast
Radius to «#442»–«#467». Reconciled both ways:

- Every numbered plan section has a row except **§15**, which the plan itself says has no task (the
  walk ran before the gate; its output is §17). Not a gap.
- **§17.11** (the `compiler_*` cut and its certification) has no row. It was executed as **«#468»**,
  added during the sprint; its CLOSED line is on the board. The table went stale by one task — a
  finding, recorded here; the plan text was not edited (archives keep their text).
- Every task in the table maps to a real section. 27 sprint tasks («#442»–«#468»), all completed,
  each with a `CLOSED:` line.

## 2. Commitments against the tree

### 2.1 Counts (after the arbiter's re-check)

| Scope | Rows | SHIPPED | SHIPPED with recorded deviation | PARTIAL | MISSING |
|---|--:|--:|--:|--:|--:|
| §1–§9 (audit A) | 106 | 94 | 11 | 1 | 0 |
| §10–§17, BR, Gate (audit B) | 103 | 99 | 3 | 1 | 0 |

Counts are after the closeout's own work: all 12 AMBIGUOUS rows were resolved (§2.3); audit B's six
record PARTIALs were fixed or run here (§2.4, and the MATCH sample in §2.2.3), leaving one walk row
PARTIAL (§2.2.2). Audit A's PARTIAL is §2.2.1.

### 2.2 What is not fully shipped

1. **§3 — `ptrx_with_block_transfers` "linked from the errata entries" (PARTIAL).** The block exists
   (`deliverables/ai/P2/language/pasm2/concepts/setq_block_ops.yaml:128`); no file links it.
   `architecture/silicon_errata.yaml:39` points at the file only; the errata block at
   `setq_block_ops.yaml:19-30` does not name it. «#448»'s CLOSED line does not record dropping it.
2. **§15/§17 — walk row range-7.md:111 (SD:4799-4804) left PARTIAL.**
   `deliverables/ai/P2/architecture/boot-rom/spi-flash-boot.yaml:47` gives the read destination as
   "Cog 0 register space $000..$0FF". SD:4800-4803: the booter loads the first 1024 bytes **into hub
   starting at $00000**, sums the 256 longs, and on "Prop" copies them from hub into cog $000..$0FF.
   The hub stage is not stated.
3. **§15/§17 Error check — the MATCH-sample re-read was not recorded for ranges 5–8** (ranges 1–4
   carry a "Sample MATCH rows re-read" section; the v1.26.0 change-set audit has none). **Run at
   closeout** (16 rows, 4 per range, seeded random: `shuf --random-source=<(yes 20261110)`), by a
   fresh agent, then re-checked by the arbiter:
   - 15 MATCH: range-5 :65, :78, :79, :83; range-6 :39, :48, :49, :61; range-7 :73, :84, :86, :91;
     range-8 :61, :81, :105.
   - **range-8:117 FIT — not MATCH.** `deliverables/ai/P2/language/pasm2/fit.yaml`: SD:5602-5604 gives
     `FIT cog_or_hub_address`; the page never states the hub form. And `fit.yaml:35` says FIT errors
     when the address "reaches/exceeds the limit", marked compiler-verified, while `:4` says
     "exceeds". **Measured at closeout with pnut-ts**: four longs from cog $000 then `FIT 4` assembles,
     `FIT 3` errors ("Cog address exceeds FIT limit"); four longs from `ORGH $400` then `FIT $410`
     assembles, `FIT $40F` errors ("Hub address exceeds FIT limit"). So `:35` is **wrong**, `:4` is
     right, and the hub form works. (Probe sources:
     scratchpad `fitprobe/`, one-line programs; to be recorded as a CP with the fix.) A thin second
     FIT page also exists, `language/spin2/assembly-directives/fit.yaml` ("FIT limit", one example).
   - The sample's range-5..8 sections are not written into the range files: the result is recorded
     here, and the range files gain the section with the fix pass that closes item 3's FIT row.
4. **Served text without a source line, found by audit A:** `architecture/hub.yaml:239-251`
   (`memory_map`) has no source in or above the block; `language/pasm2/concepts/special_registers.yaml:72`
   ("true-random seeded at start-up") is SD:187's wording verbatim but cites nothing.

**Disposition (Stephen, 2026-11-10): carried into batch v1.26.1, and the batch is held.** *"put them
in the batch, and we will not act on this batch. We're not making YAML changes yet while we get some
other things resolved and practices established before we go forward again"* — a major audit and more
external documents on what the download-on-demand system lacks are coming. Filed as register entries
(`engineering/operations/P2KB-CORRECTION-FINDINGS.md`): **F-647** (item 1), **F-648** (item 2),
**F-649** (item 3, with the range-5..8 MATCH-sample sections and the FIT CP owed), **F-650** (item 4);
the register header carries the hold. `audit-register-hygiene.py` CLEAN (25 entries);
`audit-kb-pending.py --session` lists all four as in batch v1.26.1.

### 2.3 Arbiter corrections to the appendices

- Audit A §9 AMBIGUOUS "supervisor timeout" → **SHIPPED**:
  `…/campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p4-rep-skipf.spin2:17, :201-205`
  (the supervisor stops a worker on a step limit, "STEP HUNG"). The search for "timeout" missed it.
- Audit A "special_registers true-random is the GETRND defect's sibling" → **not a defect of
  substance**: SD:187 says exactly "true-random seeded at start-up"; only the citation is missing (§2.2
  item 4).
- Audit B's 11 AMBIGUOUS rows → **closed by re-running the gates at closeout** (§4): compiles PASS
  3190 blocks (§12 F-640 example, §17 changed examples); crossref 4890 resolve (§17.10);
  `audit-guide-conformance.py --inventory` PASS 49 files (Blast Radius); live probes 2026-11-10 —
  `p2kb_find "cog state"` → `p2kbArchCogState`, `p2kb_get p2kbSpin2Coginit` serves `$8000_000F` and the
  `cog_state` pointer (§14); §17.11's cut measured from the tag diff (`compiler_encoding` and
  `compiler_operand_format` removed from 358 files, `compiler_syntax/effects/category` from 10,
  `compiler_note` from 1; nothing else of that family removed). §10/§11/§16 "no inference" and
  "certified whole" are review claims: their evidence is the full-read audit rounds recorded in each
  task's CLOSED line and the certification record (504 rows = the 504-file release diff, 0 missing,
  0 extra, gate `audit-yaml-certification-record.py --range v1.25.5..v1.26.0` PASS with its negative
  control). Gate 3 F-344: closed 2026-11-10 by the #64006A re-extraction (register :53); the register
  :442 table is the dated 2026-09-22 drain-gate snapshot, not current state.
- The MATCH-sample agent said `language/pasm2/fit.yaml` does not exist; it does, and it is the page
  it quoted.

### 2.4 Records fixed at closeout (all tracked)

| File | Fix |
|---|---|
| `CHANGELOG.md` v1.26.0 | "183" → **186** pages point to the encoding key (measured at the tag); added `### Changed` (the `compiler_*` tables leave 358 / 10 pages) and `### Fixed` (F-640 example; GETRND "true random"/cryptographic claims removed) — each line checked against the tag diff |
| `engineering/operations/YAML-HEAD-DASHBOARD.md` v1.26.0 row | "477 modified files" → 504 (500 modified, 4 added) |
| `engineering/operations/correction-sweeps/2026-11-09-v1.26.0-change-set-audit.md` header | "about 505" → 504 (500 modified, four new) |
| `…/carriage-walk-2026-11-07/range-1.md` rows SD:161, SD:222 | re-marked CARRIED: `colorspace-and-dvi.yaml:89`, `clock_system.yaml:297` |
| `…/range-8.md` SUMMARY row SD:4964 | re-marked: both parts FIXED under «#459» (rows 4966, 4968) |
| `engineering/planning/P2KB-CONTRACT-GAPS-MANUAL-REACH.md` | five "waits on … YAML wording" rows → "served in v1.26.0"; seven closing rows put in the header's column order (201 rows, all four columns) |

### 2.5 Stale plan text (recorded, not edited — the plan archives whole)

Tasks table says errata E-025..E-029 (actual: E-025 from «#452»; E-026..E-031 from «#460»). §17.10 says
140 pointer files (186 at the tag). §17.11 says 182 certified («#468» certified 84). §16 says 175 files
(release diff 504). Header "Status: READY" (shipped as v1.26.0). §12 says F-640 held (RESOLVED).
"30 → 31 checks" (32 pre-commit, 33 post-commit). Planning Gate "19 open entries" (17 at close). The
campaign path is under `engineering/ingestion/external-sources/hardware-verification/campaigns/`.

## 3. Certification

**Certified, 2026-11-10.** No MISSING row. Carried over by Stephen's decision: one plan commitment
PARTIAL (§2.2.1 → F-647), one walk row PARTIAL (§2.2.2 → F-648), one wrong served claim found by the
closeout sample (§2.2.3 → F-649), two citation gaps (§2.2.4 → F-650). They live in the YAML head's
punch list (the corrections register), in batch v1.26.1, which is **held: no YAML changes** until he
lifts it. The served FIT boundary line stays wrong until then; it fails safe (code with room to spare
assembles either way).

**Tagging:** the plan's build (v1.26.0) is already tagged and pushed; no further tag is owed by this
closeout.

## 4. Exit baseline (yaml head, 2026-11-10, HEAD 6b316865 + records only)

| Gate | Entry (2026-11-07) | Exit |
|---|---|---|
| `verify-yaml-format.py` | all parse, 1137 | all parse, 1141 |
| `validate-crossref-keys.py` | 4326 resolve | **4890** resolve |
| `validate-dod-release.py` | all pass | all pass |
| `audit-constant-fidelity.py` | 0 / 0 over 120 | 0 / 0 over 120 |
| `audit-yaml-claim-sourcing.py` | 0 / 0 over 1007 | 0 / 0 over 1011 |
| `audit-kb-code-compiles.py` | PASS 3175 (497 program, 2005 fragment) | PASS **3190** (497 program, 1982 fragment, 31 never-asserted-to-fail, 680 not-code) |
| `audit-yaml-duplicate-keys.py` | clean, 1137 | clean, 1141 |
| `audit-yaml-plain-scalar-comment.py` | 0 flagged | 0 flagged |
| `audit-adc-encoding.py`, `audit-hardware-revision-scope.py`, `audit-index-findability.py`, `audit-index-integrity.py` | pass | pass |
| `audit-register-hygiene.py` (register) | clean, 20 entries | clean, 21 entries (25 after F-647 … F-650 were filed) |
| `audit-kb-pending.py --session` | 8, all decided | 9 open: F-644..F-646 in batch v1.26.1, the rest held or not KB (13 after F-647 … F-650, all decided) |
| `audit-gate-arming.py --head yaml` | clean | clean |
| `audit-guide-conformance.py --inventory` | 49 pass | 49 pass |

**Verdict: improved** — no gate worse, cross-references +564, compiled blocks +15, 4 new files.

## 5. Board, tracking and sweeps

- **Roster:** «#442»–«#468», 27 tasks, all completed, 27 `CLOSED:` lines (28 on the board, the extra
  being «#430», closed at sprint start). **SUPERSEDED:** none. **Paused:** none. Durable export:
  `todo_export` markdown, 2026-11-10 12:31 (35 tasks, completed included).
- **Punch-list sweep:** `engineering/document-production/PUNCH-LIST.md` — five RESOLVED items (197
  lines) to `2026-11-10-DOCUMENT-PRODUCTION-PUNCH-LIST-archive.md` in this directory. **Method
  deviation, recorded:** central's copy-then-trim would need ~950 lines of shell or Edit deletions from
  the archive copy; the global rule forbids shell edits, so the five sections were written verbatim
  and proven: `comm` of the pre-sweep snapshot against live ∪ archive prints nothing, the archive's
  every line is in the snapshot, and the live file gained no line (`diff` adds = 0). The archive
  pattern slot `PUNCH_LIST_ARCHIVE_PATTERN` was undefined; it is now in `.claude/skill-conventions.md`.
- **Corrections register:** no RESOLVED entry left to sweep (F-640/F-643 were swept 2026-11-10);
  hygiene gate clean.
- **Tracking-readiness exit (2026-11-10):** snapshot `tasks/backups/project_dump_20261110_125428.json`;
  28 completed tasks archived (`tasks/archives/archive_20261110_125446.md`: the 27 sprint tasks and
  «#430»); 3 context keys deleted (`resume_contract-gaps`, `release_hold_contract-gaps`,
  `task_#461_progress`), 84 remain; `active_element` repointed; `MEMORY.md` 93 lines; sprint story in
  the sprint-history memory. Board: 7 pending, 0 in progress, 0 paused. Verdict **ready**, with one
  flag: «#435»–«#437» (debug toolbox) are YAML work and fall under the hold.
- **Plan archived** to this directory under its own name; diff against the pre-stamp snapshot shows only
  the added `Closed:` line. Nine references to the old path were moved to the archive path (one line
  cite, SOURCE-ERRATA, shifted 336 → 337 by the marker).
