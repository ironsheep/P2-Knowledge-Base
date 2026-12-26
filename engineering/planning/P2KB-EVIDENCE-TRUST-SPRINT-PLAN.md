# P2KB evidence-trust sprint — plan

**Head:** yaml:p2kb. **Status (2026-12-25):** SPLIT (revision 2026-11-10, below). **Phase 1's work landed 2026-11-11
to 11-13** (bench EF-124 … EF-251, records, gates). **The YAML hold was lifted 2026-12-22**, and Phase 2's register
batch, bench results and served-prose gate were **released in KB v1.27.0 on 2026-12-25** («#593»), without the re-cut
this plan called for. **Not done:** the toolbox work «#435»–«#437», and a closeout audit of this plan. (Planning Gate
met on audit round 3, 2026-11-10, for the plan before the split; the split had its own gate audit — see the
end of the Planning Gate. Phase 2 is re-gated when it is re-cut.)

**Revision 2026-11-10 (cause 6 — an owner-initiated change: the YAML hold).** Stephen held the YAML head
on 2026-11-10: *"We're not making YAML changes yet while we get some other things resolved and practices
established before we go forward again"* — a major audit and further external documents on what the
download-on-demand system lacks are coming. Asked whether to split this plan, he answered *"yes option A"*
(2026-11-10). The plan is now two phases (*Phases*, below): **Phase 1** runs now and changes nothing under
`deliverables/ai/P2/`; **Phase 2** (the YAML change set and its release) waits for the hold to lift and for
the incoming audit to be folded in by a re-cut of this plan, so served files are edited once. Two scope
changes ride the revision: Phase 2's batch gains **F-647 … F-650** (filed at the contract-gaps closeout,
2026-11-10; each register entry carries its target and proposed correction), and Phase 1 gains §11(c) and
«#438». Both were in the Phase 1 list offered with the split, which named *"a gate that refuses a walk
range file with no re-read sample"* and *"Option A: split now … start Phase 1 with «#438» as its first
step"*; Stephen answered *"and yes option A"* (2026-11-10). They were the author's offer, accepted with the
option, so the retrospective reads them as scope an agent proposed (cause 5 if it re-codes them).
**Bench catalogue:** `engineering/analysis/2026-11-10-bench-catalogue.md` (families F01–F23, programs,
desk answers, search record, not-on-our-rig list) — the line lists §4–§9 act on.
**Standard:** `engineering/ingestion/AUTHORITATIVE-SOURCES.md` Part 1 (adopted 2026-11-09, commits
`02d78b80`, `a626a7fb`). **Seeded by:** the study `engineering/analysis/2026-11-09-evidence-trust-audit-study.md`
(register rows cited here as *S-n*) and the index draft `engineering/analysis/2026-11-09-ef-index-draft.md`.
Per the project overlay, this plan **points at** the study and registers; it does not restate their verdicts.

## Open questions (asked one at a time; each carries a recommendation)

1. ~~Control add-on board (#64006A): bench it, or fetch its schematic?~~ **Answered 2026-11-10:** Stephen
   holds the board, and the ingested guide already states the pin assignment, so no schematic is needed.
   On that answer the author re-read the guide and found it self-consistent (the author's reading, not
   Stephen's words) (`p2-eval-add-on-boards-2020-edition-ocr-text.txt:45,56-59`:
   active-high buttons; the 470 Ω lets the pin be driven low while a button is held). S-3 is refuted,
   "pressed = high" stays served, and E-006 is resolved as a misreading (§10). Only the weak-low drive
   recipe is unproven advice; by Q6 (answered A, 2026-11-10) it is removed, not benched.
2. **Answered 2026-11-10, "yes A":** `silicon_errata:` stays its own key with the standard's one shape;
   it is added to the toolbox key map as a recognised key; non-erratum traps go under `anti_patterns:`.
   *(The question as asked:)* **Erratum record shape vs the toolbox trap shape.** The debug-toolbox plan (TOOLBOX-PLAN.md §2) gives
   traps the `anti_patterns:` item shape (`anti_pattern / when / effect / instead / wrong / correct`);
   served errata use `silicon_errata:` blocks in six shapes. *Recommended:* keep `silicon_errata:` as its
   own key (an erratum is a different kind of thing, standard §1.1) with the one shape the standard
   names (`condition / effect / workaround / not_affected / untested`), already used in `getct.yaml`,
   `rdfast.yaml`, `wrpin.yaml`; add `silicon_errata` to the toolbox key map as a recognised key; and place
   every *non-erratum* trap this sprint writes under `anti_patterns:` in the toolbox item shape.
3. **Answered 2026-11-10, "yes both":** §11 builds (a) the served-prose check and (b) the certification
   coverage column. *(The question as asked:)* **New gates so the causes do not recur (tooling is scope).** The study's two dominant causes (RC-A/RC-I:
   documentary clauses and provenance prose served; RC-E: wording wider than the tested domain) have no
   instrument. Candidates: (a) a check that fails on served "Parallax's documents …"-type prose and served
   provenance phrases ("hardware-verified", "measured", "in N of N", "tested") outside a scope statement;
   (b) a *coverage* column in the YAML certification record (each changed bench-backed claim names its EF
   and states it is inside that EF's tested scope), checked for presence by `audit-yaml-certification-record.py`.
   *Recommended:* both — (a) is mechanical and catches the class at the commit; (b) couples the coverage
   question to the step that already reads every changed file.
4. **The standard's Outcome row (§2, S-12).** Part 1 "changes only on Stephen's rulings"
   (`AUTHORITATIVE-SOURCES.md:9`), so the §1.5.4 correction needs his word. *Recommended:* yes — it fixes
   a drafting defect without changing any rule. **Answered 2026-11-10, "yes A".**
5. **The bench rig for visits V2–V3 (§9).** Facts about the rig need his confirmation: jumpers P0→P2 and
   P1→P3 for V3; relative-pin pairs P4/P5 and P32–P47 free for V2 with no wiring. *Recommended:* confirm as
   listed. *Asked 2026-11-10; V4 left the question when Q6 dropped it.* **Answered 2026-11-10:** "yes bench
   can be wired that way for the runs."

6. **Answered 2026-11-10, "yes A": visit 4 (P-H) is dropped and the weak-low recipe is removed** from
   `hardware/addon-control-board.yaml` in this sprint's change set (offset notes 4–7 and the init code
   example; §4); the notes keep "470 ohm series resistor; active high (pressed = high)" and the debounce
   advice. The released-state level is a
   removed unknown and is recorded in `KNOWLEDGE-GAPS.md` with the others (§10). *(The question's history:)*
   **Visit 4 (P-H) — HELD for the re-extraction (Stephen, 2026-11-10: "put the re-extraction first before
   we decide this").** Our extraction `engineering/ingestion/sources/p2-eval-add-on-boards/boards/addon-control-64006a.md`
   ("Function") paraphrases the guide's "to allow the I/O pin to be driven low while the button is asserted"
   as "so the I/O pin **is driven low** while the button is asserted" — reversing its sense and likely the
   origin of E-006. **First step, before Q5/Q6 are decided:** re-extract the Control add-on section through
   `ingest-source` (never a hand edit of the ingested file): read the v2.0 product guide PDF
   (`64006-P2-Eval-Add-on-Boards-Product-Guide.pdf`) and the 2020 edition at the page, including the board
   photo/silk (`assets/…/img-004.png`), for the exact button wording and anything on the released state
   (pull-down, float, schematic detail); record the supersession in `DOCUMENT-LINEAGE.md`; check the other
   seven board extractions in `boards/` for the same paraphrase class. Then put the visit-4 question again:
   (A) drop V4 and remove the weak-low recipe line, or (B) keep V4 to prove it — recommendation A unless the
   re-extraction finds a source for the released state.
   **Re-extraction done 2026-11-10:** the guide's sentence is the same word for word in both editions, and the
   paraphrase was ours (F-344, closed and swept). **No source states the released-state level**: neither
   edition says pull-down, pull-up or float, there is no schematic, and the photo shows only the series-resistor
   networks. Recommendation A stands. The sweep's other results are in their registers (F-644 in
   `P2KB-CORRECTION-FINDINGS.md`; E-033 and G-031; the add-on boards extraction audit). Visit-4 question
   re-asked 2026-11-10.

**Open after the split revision (2026-11-10)** — design decisions the revision made that the project
overlay requires be put to Stephen (*flag design decisions*), each with its recommendation. Asked one at a
time; the plan's Phase 1 tasks stay unstarted until all are answered.

7. **Answered 2026-11-10, "yes A": Gate (b)'s shape (§11(b)).** *Recommended (accepted):* the coverage cell is an optional fifth cell, checked only
   for rows of files in the release diff, with no backfill of the 504 existing rows. The alternative is
   to backfill every existing EF-citing row now (a large records task, and coverage judged after the fact).
8. **Answered 2026-11-10, "yes A": Gate (a) is report-only in Phase 1 (§11(a), *Phases*).** *Recommended (accepted):* build and prove it now, run
   it report-only, and wire it into the release runner in Phase 2, when the tree can pass. The
   alternative is to wire it now, which leaves the release runner red until Phase 2's sweeps land.
9. **Answered 2026-11-10, "yes A": Gate (c)'s row rule and the range-file normalization (§11(c)).** *Recommended (accepted):* a qualifying row
   names a ledger row and starts with `MATCH`, `MISMATCH`, `PARTIAL` or `NOT CARRIED`; range-1 and range-2's
   existing re-reads are reformatted to it, content unchanged, and range-4 gets two new re-reads. The
   alternative is a gate that accepts the older wording as is, which leaves two dialects for the gate to
   read.

Sprint-start (`sprint-start` §1, §3) also owes him two decisions, recorded in *Sprint start — Phase 1*:
the build number (**answered 2026-11-10, "yes A, nothing's being released":** none for Phase 1; the
version is agreed at Phase 2's start) and the leftover tasks
(**answered 2026-11-10, "yes A":** «#441» stays outside the sprint at `seq` 14; «#435»–«#437» go to
backlog for the YAML hold and return to medium when Phase 2 starts. Stephen asked that every answer be
recorded before any is acted on, so the priority move waits until all six questions are recorded). And
the final scope adjustment
(`sprint-plan` §1) for the revision: the open register entries, shown to him as one group
(**answered 2026-11-10, "yes A":** the 13 open entries were shown; F-341 — our own derived analysis
files at the root of `engineering/ingestion/sources/`, inside the Parallax documentary truth root — joins
Phase 1, its disposition (correct and relabel, relocate, or retire) put to him as a further question;
F-644 … F-650 stay in Phase 2's held batch v1.26.1; F-571, F-566, F-562 and F-354 stay where they are;
F-332 stays with the next Hardware Manual ingestion pass). **F-341's disposition, answered 2026-11-10,
"yes A":** retire the six files (`p2-addon-board-circuit-knowledge.md`,
`p2-board-addon-compatibility-matrix.md`, `p2-board-pin-mapping-knowledge.md`,
`p2-board-power-analysis-matrix.md`, `p2-complete-signal-flow-matrix.md`,
`p2-hardware-validation-checklist.md`) to the tracked `engineering/analysis/archived/`, each headed as our
derived analysis with no Parallax source, unverified, not for citation, superseded by the `hardware/`
YAMLs; redirect the live pointers (`DOCUMENT-LINEAGE.md:35`, `:50`; `KNOWLEDGE-GAPS.md` G-019, G-020;
a dated note in `INGESTION-PERSPECTIVES-STUDY.md`) and the path comments in `audit-constant-fidelity.py`;
close F-341 (*Phases* order 9).

*Note on labels:* Stephen's "Q1 yes, A" (2026-11-10) answered the earlier scope question "does the bench
work for the unknown families belong in this sprint?", not this list's Q1.

## Phases (revision 2026-11-10)

**Phase 1 — now. Practices, records, instruments and the bench; no served file changes.**

| Order | Work | Plan § | Why it comes here |
|---|---|---|---|
| 1 | «#438»: `audit-register-hygiene.py` reads the `CP-` counter (`COMPILE-PROOFS.md:21`, `**Next record ID: `CP-058`**`). The tool models single-letter roots on purpose (`_SERIES`, `:313`, so the corrections register's `ENH-` series stays reported as unmodelled, not checked); the change admits the declared two-letter `CP` root only, admits the `·` separator CP and EF headings use (`### CP-001 · … — \`LEGALITY\``; `_ENTRY_HEAD`, `:322`, accepts only `—`/`-` today, so a CP counter would otherwise find zero entries and print CLEAN over nothing, the F-362 shape), and adds `record` to `VOCAB_BY_LABEL` (`:219`) with a vocabulary for CP's class tokens (`LEGALITY`, `BEHAVIOUR`, …, read from the file). Must-not-change input: the corrections register, `SOURCE-ERRATA.md` and gap-ledger results identical before and after, `ENH-` still unmodelled; the negative-control fixtures (`:568` on) gain a CP counter behind its entries (must FAIL) and one ahead (must be CLEAN). EF and XF declare no counter today: order 4 adds an EF counter line to the ledger header. *Corrected at «#438»'s close (2026-11-10, commit 2a9f10c4):* the gate admits `CP` by name, so it does not read an EF counter with no further change; admitting `EF` with its own vocabulary (and deciding `EF-H01`) moved into order 4's task «#471» | — | §3, §9 and §10 write EF and CP records; the hygiene gate must be able to see their counters first |
| 2 | `TOOLBOX-PLAN.md` §2 records `silicon_errata` as a recognised key (Q2) | §1 order (0), §8 | a planning document only; B1 later reads it |
| 3 | The standard's Outcome row; the EF ledger header legend points at it | §2 | the record shape every later entry uses |
| 4 | EF index and the record template; an EF counter line (`**Next EF ID: …**`) added to the ledger header, and `audit-register-hygiene.py` taught to read it (`EF` admitted with an EF vocabulary, `EF-H01` decided; added at «#438»'s close). Extra check: `audit-yaml-claim-sourcing.py` gives the same result before and after the index marks entries `superseded → EF-NNN` (served YAML still cites the superseded ids until Phase 2) | §3 | the bench entries of order 6 are written to it |
| 5 | Prevention gates (a), (b) and (c), each with its negative control; the range files brought to (c)'s standard (§11(c)) | §11 | instruments before the work they guard (they guard Phase 2's YAML and the records, not the bench rigs, so orders 5 and 6 interleave: the rigs are built first so Stephen's visits overlap the gate work; *Tasks — Phase 1* gives the `seq`); (a) is run on today's tree and its failing lines become Phase 2's measured line list (U1); its allow-list is started here and finished in Phase 2, after §4–§6 |
| 6 | Bench campaign: `VERIFICATION-OPPORTUNITIES.md` rows, rigs written and compiled, run sheets, Stephen's visits V1–V3, results analysed and recorded as EF entries and campaign RESULTS | §9 (up to *Results*) | proof is gathered now; writing measured facts into served lines is Phase 2 |
| 7 | Registers that need no served change, per the §10 split below, except the VO rows (order 6); plus the FIT compile proof (F-649's two probes, measured 2026-11-10) as a CP record | §10 (Phase 1 rows) | records only |
| 8 | Process text: `.claude/skills/task-execution/project-overlay.md:23` changed to the boundary rule (an unknown code depends on goes to the bench register, not into served text); `release-yamls` gate list names gates (b) and (c) as wired and (a) as built, wired in Phase 2 | Blast Radius, §11 | a practice, in force before any YAML is written again |
| 9 | F-341: the six derived analysis files at the root of `engineering/ingestion/sources/` retired to the tracked `engineering/analysis/archived/` with a provenance header (our analysis, no Parallax source, unverified, not for citation, superseded by the `hardware/` YAMLs); live pointers redirected (`DOCUMENT-LINEAGE.md:50` to the board-guide sources and `:35` to the new path, `KNOWLEDGE-GAPS.md` G-019/G-020, a dated note in `INGESTION-PERSPECTIVES-STUDY.md`, `audit-constant-fidelity.py` path comments); the fidelity tool's F-341 structural control, which cannot fail today, given a real subject; F-341 closed. Dated history files are not edited. Stephen, 2026-11-10, "yes A" (final scope adjustment, then disposition) | Open Questions (scope note) | the documentary truth root holds only captured sources, so a file's location no longer stands in for its provenance; no served file changes |

**§10 split by phase.**

| §10 bullet | Phase |
|---|---|
| `SOURCE-ERRATA.md` new conflict entries; E-006 resolved as a misreading; E-015's "never carried" corrected | 1 |
| E-017 and E-031 updated "with what the KB now serves" | 2 (the serving changes there) |
| `COMPILE-PROOFS.md`: the `##`-after-SETQ AUGS record, and the FIT record | 1 |
| `KNOWLEDGE-GAPS.md`: not-on-our-rig lines, recorded as gaps with their rig need (still served until Phase 2 removes them; the gap rows say so) | 1 |
| `KNOWLEDGE-GAPS.md`: unknowns removed from served text by §4 | 2 |
| `VERIFICATION-OPPORTUNITIES.md` rows | 1, inside order 6, before the rigs |
| `P2KB-CORRECTION-FINDINGS.md` F-entries per root-cause batch | 2 |

**Phase 1 done** = orders 1–9 carried out and verified as their sections say, with
`audit-kb-pending.py --session` reading *Uncommitted under deliverables/ai/P2/: 0* and *Commits touching it
since the tag: 0*. Gate (a) is built and proven but **wired into `validate-dod-release.py` in Phase 2**, where
the tree it checks can pass; gates (b) and (c) are wired in Phase 1. Phase 1 commits are shared ground, by
the commit-silo rule.

**Phase 2 — held until Stephen lifts the YAML hold.** Before its tasks are generated, this plan is re-cut
(`sprint-plan` §7) with the incoming audit and external documents folded in. Then: «#435» (toolbox B1, §1
order 1); §4–§8 desk sweeps; §9's results written into served lines; §10's F-entries and removed-unknown gap
rows; the batch **F-644 … F-650** (F-647 … F-650 targets and proposed corrections: their register entries;
F-649's CP record, its range-8 re-mark and the sample sections are Phase 1 work, so Phase 2 owes only the
`fit.yaml` fix); gate (a) wired;
§12 release.

## Sprint start — Phase 1 (2026-11-10)

**Entry checks recorded; the start is complete except for Stephen's go** (his answers to §1, §3 and the
scope adjustment landed 2026-11-10, recorded in Open Questions and below). `sprint-start` ran on Stephen's "yes option A"
(2026-11-10) for Phase 1 only, and the task set was generated from it, but §1 (the build number) and §3
(the leftover tasks) need his answers (Open Questions, note after 9), and the split's re-gate is not met.
The task set is provisional until both land; no task starts before them and his go. Head/element:
`yaml:p2kb`.

- **Build number:** none (*answered 2026-11-10, "yes A, nothing's being released"*). Phase 1 changes no served file and ships no KB release; the version is agreed
  when Phase 2 is re-cut and started. Phase 1's records and tools are committed as shared ground.
- **Working tree:** clean (`git status --short`) except the untracked
  `engineering/ingestion/external-inputs/fmAgent-NO-COMMIT/`, which no Phase 1 order touches and which is
  never staged.
- **Tracking readiness:** the contract-gaps exit check ran the same day (snapshot
  `tasks/backups/project_dump_20261110_125428.json`; board archived; verdict ready). Leftover tasks:
  «#438» is folded in as Phase 1 order 1 (in the split Stephen accepted); «#435»–«#437» are Phase 2,
  held; «#431» and «#432» stay suspended by Stephen; «#441» stays outside the sprint. *Answered
  2026-11-10, "yes A":* «#441» outside at `seq` 14; «#435»–«#437» to backlog during the YAML hold, back
  to medium at Phase 2's start (applied once all six questions are recorded).
- **Entry baseline (yaml head, 2026-11-10, HEAD 32b5b28a):** `verify-yaml-format.py`,
  `validate-crossref-keys.py` (4890 resolve), `validate-dod-release.py`, `audit-yaml-claim-sourcing.py`,
  `audit-register-hygiene.py` (register CLEAN, 25 entries) all exit 0; `audit-kb-code-compiles.py` PASS
  3190 blocks; `audit-kb-pending.py --session`: uncommitted under the KB 0, commits since v1.26.0 0, 13
  open entries all decided. Clean, so no warnings task. Phase 1's exit baseline asserts the same, plus
  *uncommitted under the KB 0 and commits since the tag 0* (Phase 1 done).
- **Doc audit:** `audit-guide-conformance.py --inventory` re-run: PASS over 49 files, as the Blast Radius
  run.
- **Entry checks re-run through their skills (2026-11-10, after the split's re-gate began):**
  - *baseline-health* (yaml head; the validators are the substitute gate, §2a; container, not
    provisional for this gate, and silent on behaviour): `verify-yaml-format.py` 1142 files scanned, 1142
    parsed, 0 warnings in the captured log; `validate-crossref-keys.py` 4890 references, all resolve;
    `validate-dod-release.py` 90 checks passed, 0 failed; `audit-yaml-claim-sourcing.py` PASS over 1011
    files; `audit-register-hygiene.py --negative-control` and `audit-yaml-certification-record.py
    --negative-control` both pass (the controls of the two gates «#438» and «#474» change). 1142 YAML
    files under `deliverables/ai/P2/` (`find … -name '*.yaml' | wc -l`), matching the scan. Clean: no
    warnings task.
  - *tracking-readiness* (entry): snapshot `tasks/backups/project_dump_20261110_134552.json`. No completed
    task on the board. Context 84 → 73 keys: 11 deleted by supersession (three resume keys for finished
    work, three parked keys that point at a newer key, the 11-06 session summary, two v1.0.9 Streamer
    notes, the 08-08 render-wave record) and one deprecated `lesson_` key whose class is the open
    punch-list item at `PUNCH-LIST.md:765`; keys not provably dead were kept. `MEMORY.md` 93 lines. Task
    shape over live tasks: the 13 sprint tasks pass every test; outside the set, «#441», «#431», «#432»
    carry two tags and no `attention:` line, and «#435»–«#437» no tag (older tasks, a backlog
    observation). Verdict: ready, subject to the open questions.
- **Register:** every open entry is dispositioned (F-644 … F-650 in Phase 2's batch; the rest as
  Planning Gate aspect 3 records), so nothing new is presented.

## 1. Scope, intent, order

**Intent (Stephen 2026-11-09/10):** bring the served KB and its evidence into line with Part 1 — the
served-content boundary, the bench and erratum standards, and "an unknown code depends on is ours to
measure" — in **one change set and one KB release** (Phase 2; *Phases*, above), with the trivially-safe study rows folded in
("yes recommendation", 2026-11-10) and **all** bench work for benchable unknown families in this sprint
("Q1 yes, A", 2026-11-10). *Done* = every study row and every catalogued bench question has a disposition
carried out, the release gates pass, and the live read shows the fixes.

**Excluded:** manuals (documentation suspended; manuals follow the YAML, ruling 2026-11-10); XF partner
results; OBEX and Quick Bytes; compile proofs except the new one in §10.

**Order (mine, D10; items (1)–(3) are Phase 2):** (0) before B1 starts, `TOOLBOX-PLAN.md` §2 records `silicon_errata` as a
recognised key (Q2) so B1 does not convert erratum blocks; (1) the debug-toolbox key convergence B1a–B1c (tasks «#435») runs **before** this
sprint's YAML edits — it rewrites the same trap blocks into canonical keys, and running it second would
edit those blocks twice; (2) this sprint; (3) toolbox B4–B8 («#436», «#437»), which then write their traps
under the boundary. The contract-gaps release's post-push steps («#467») are separate and do not touch
these files. Inside this sprint the desk sections (§2–§8, §10) are written and audited before the bench
results arrive; §9's results then land as a second desk pass on the lines they settle, inside the same
change set.

## 2. The standard's record table: an Outcome row (S-12)

**Why:** §1.5.4 lists only lifecycle values under *Status* and says "nothing else", so the ledger's
outcome words have no row; two audit agents misread every `CONFIRMED`. **Start:**
`AUTHORITATIVE-SOURCES.md` §1.5.4 table. **Target:** add an *Outcome* row (`CONFIRMED` the claim held ·
`CONFIRMED-FALSE` it did not · `NOT-OBSERVED` · `HOST`/tool), keep *Status* as lifecycle, and state that
the closed legend is the two rows together. Update the EF ledger header legend (`P2-EMPIRICAL-FINDINGS.md:13-20`)
to point at it. Approved by Stephen (Q4, "yes A", 2026-11-10); his dated answer goes in §1.9.
**Verify:** normal — the table has both rows; edge — an existing heading like `CONFIRMED (characterisation)`
maps to Outcome `CONFIRMED` + Kind `characterization` in the index; error — any heading variant the index
cannot map is listed in the index as a record defect, not silently accepted.

## 3. The EF index lands, and the record template

**Why:** the run audit's index is the home for the §1.5.4 fields the frozen entries lack (standard
§1.5.6, §1.10). **Start:** `engineering/analysis/2026-11-09-ef-index-draft.md` (119 rows; built from audit
returns, rows not each re-opened). **Target:**
`hardware-verification/EF-INDEX.md`, one row per accepted entry with Kind, Outcome, Relation to the
documents, Applicability, Coverage-not-tested, Controls, Support, Status, Feeds, and the run verdict;
every row re-checked against its entry by a reader who did not build it. No `### EF-NNN` headings in it
(the sourcing gate parses those, `audit-yaml-claim-sourcing.py:660-673`). Kind `tool` is taken from
the index draft's rows (30 rows carry it, 22 with a TOOL verdict) after their re-check, not from a list
written here; entries edited in place
(S-14) get an index note. Add a short **record template** section to `hardware-verification/README.md`
that every new entry and campaign RESULTS follows (§1.5.4 fields, binary hash, separate verdicts).
**Verify:** normal — 119 rows, every heading present; edge — renumbered/merged entries (EF-020/061, the
missing EF-005–009) recorded as such; error — the claim-sourcing gate still finds exactly the same EF ids
before and after.

## 4. Desk sweep A — the served-content boundary, removal direction

**Why:** RC-A, RC-C, RC-I. **Lines (from the study and the research):**
- ~74 "Parallax's documents also give…" clauses that change no code (S-34), including the 45-file
  "`##Label` 20-bit signed offset" note (resolved REMOVE, study note under row 37), and the wider phrasing
  set S-37 names (sweep a wider pattern than the study's).
- Served unknowns that change no code or are out of scope: ~79 NO-CODE and ~85 OUT-OF-SCOPE lines
  (study §3 pass-3 table), including the ~57–60 Spin2 method clock counts (interpreter timing changes with
  each interpreter release — ruling 2026-10-07, *a tool's limits are not KB facts*), compiler limits, and
  analog/parametric items; the `not_stated_by_any_source:` block at `io_pin_timing.yaml:207`; the
  "markers for what is not documented" lines at `boot-rom/_index.yaml:108,121`.
- Served provenance and run data (S-39, S-42): counts, readings, "hardware-verified", "measured",
  "tested", "in the tests", a partner project named (`pin-capture.yaml:74,115`). Where the tested scope
  changes code it stays, **rephrased as scope** ("in cog execution"), never as provenance.
- F-354's served half (taken into scope 2026-11-10): the "GAP / UNKNOWN" lines in
  `hardware/addon-rtc.yaml:100-101,109,154` are removed (line 90, the "do not copy 150 k-ohm" text, stays); the board's own pull-up question goes to
  `KNOWLEDGE-GAPS.md`; F-354 stays held for the #64013 schematic.
- HUBSET reserved `D[31:28]` values (`hubset.yaml:49`): NO-CODE, removed; not benched (a reserved mode
  can change clock or reset state).
- **#64006 board pages (Q6 = A, 2026-11-10; F-644, F-645).** `hardware/addon-control-board.yaml`: the
  weak-low recipe goes from all five places (offset notes `:60,64,68,72`; `code_patterns.spin2.initialization`
  `:108-110`), and `description` `:18-19` stops crediting the resistor with "reads high" (F-645); the
  released-state unknown goes to `KNOWLEDGE-GAPS.md`. The init block's compile-manifest entry
  (`engineering/tools/validation/kb-compile-manifest/hardware/addon-control-board.yaml`, `at:
  code_patterns.spin2.initialization`) gets its `fp` refreshed in the same change. `hardware/addon-goertzel-touch.yaml`
  `board_revision_note` `:43-46` and `board_revisions.earlier_revision.difference` `:51-53` state the
  earlier edition's I/O 4–6 differences (F-644). **Verify:** normal — the two files say what F-644 and
  F-645 propose, and a grep of `addon-control-board.yaml` for `P_LOW_15K` and `weak` returns nothing;
  edge — `addon-goertzel-touch.yaml` does not call the earlier guide "2020" (its edition date is
  unconfirmed, add-on boards extraction audit); error — the init code block still compiles with its
  refreshed manifest fingerprint (`audit-kb-code-compiles.py` reports no MOVED or stale entry), and a grep
  for "otherwise consistent" in `addon-goertzel-touch.yaml` returns nothing.
Every removed unknown is recorded in `KNOWLEDGE-GAPS.md` (§10). **Method:** by hand or by script with the
doctrine's audits (*a scripted change is done only when an audit proves it changed nothing else*): per-file
diff shape, parsed-data before/after differing by exactly the intended keys, every other file byte-identical.
**Verify:** normal — a grep of the served tree for the clause and phrase patterns returns only kept scope
lines; edge — lines inside stripped keys (`source:`, `sources:`, `documentation_source:`) are untouched;
error — no related link or alias is lost (crossref validator count unchanged except where a file is removed).

## 5. Desk sweep B — traps

**Why:** RC-A, RC-B; the four breaks-users rows. **Lines:**
- **F-646** (filed 2026-11-10, after this plan's gate): the lock-ordering advice v1.26.0 removed as unsourced
  from `spin2_cog_management.yaml` and `locks.yaml` is still served in six places (the register entry lists
  them). Target: the class is made consistent with v1.26.0. **Verify:** normal — a grep of the served tree for
  `same order`, `ascending by lock` and `prevent deadlock` returns nothing; edge — a kept mechanism block states
  hardware behaviour only; error — the `locktry.yaml` and `multi_cog_synchronization.yaml` code blocks still
  compile, with any manifest fingerprint refreshed.
- **S-41** `cog_state.yaml:397` — GETXACC "clears X and Y" corrected to E4's behaviour.
- **S-25** E1 `##` trap: after a SETQ, a `##` operand on the block transfer inserts an AUGS (new CP record,
  §10), and an AUGS there cancels the PTRx block step (grounds: Parallax's KNOWN BUGS, kept in `source:`;
  the served trap states the effect and the fix, with no attribution); served where code meets it
  (`setq_block_ops.yaml`, `rdlong.yaml`/`wrlong.yaml`/`wmlong.yaml`, `silicon_errata.yaml` E1). Bench P-B
  (§9) then grounds the effect.
- **S-36** ORG `$100`: COGINIT loads only `$000..$1F7` (`silicon-doc-text.txt:376`), so code placed at
  `$1F8`+ is never loaded; serve the `$1F8` image limit as the trap (`guides/pasm2-getting-started.yaml:133`,
  `language/pasm2/org.yaml:42,48`). SOURCE-ERRATA E-031 stays `CONFIRMED` on legality (the assembler's
  `$200` default, CP-045); its KB-side line changes from "follows the assembler" to the load-range trap.
- **S-3** (refuted): button polarity stays as served. The weak-low recipe in
  `hardware/addon-control-board.yaml` is removed in this change set (Q6 = A; target and verification in §4,
  *#64006 board pages*); no source states the released-state level, and that unknown goes to
  `KNOWLEDGE-GAPS.md` (§10).
- ~50 REWORD-AS-TRAP clauses (S-34): DIR/OUT not OR'd across cogs (7 files, incl. S-26), hub PC range
  `$7FFFF` on the 512 KB part (11), slice `(addr>>2)&7`, ADDCTx passed-target, Z during reset, SINC2/SINC3
  samples to discard, USB IN on FIFO room, label length 30, crystal wait `/100`, SETXFRQ ~1/3, TRGINT1
  under STALLI, COGINIT −1 (trap already present; clause deleted), GETXACC idle; SUBSX's `Result[31]`
  stated as wrong (S-2).
- Trap placement: under `anti_patterns:` in the toolbox item shape (Q2), each `wrong`/`correct` pair
  compiled where it is code.
**Verify:** normal — each trap states "not X; do Y" with no mention of Parallax; edge — a trap whose "not X"
exists only because of a document is marked in the corrections register for re-check at that document's
next ingestion (standard §1.7.3 step 4); error — every new code fragment passes `audit-kb-code-compiles.py`.

## 6. Desk sweep C — narrowing

**Why:** RC-E. **Lines:** the ~60 universals and ~6 limits in S-42, plus S-9, S-10, S-20, S-27, S-28, S-31,
S-32, S-38, S-40 and the wait-family `description`/`flags_affected` keys (S-18 widening). Each is narrowed
to its EF's tested scope (the scope stated, not the provenance), or reframed as a single-part value.
S-43 (derived universals with no source): full-tier search first (*"Unsourced" is a finding about our
search*); sourced → cite, otherwise remove. **Verify:** normal — each narrowed line names a scope the EF's
*Limits:* line supports; edge — a universal a Parallax document states is kept (and its cite checked);
error — no measured magnitude is left reading as a min/max.

## 7. Desk answers from sources (no bench)

From bench catalogue B and the source-search pass (both 2026-11-10):
- SD boot: `architecture/boot-rom/sd-card-boot.yaml:66-70` — boot file `_BOOT_P2.BIX` then `.BIY`, root
  directory only, first match wins, FAT32 (`$0B`/`$0C`) only, 512-byte sectors, image up to 512 KB.
  Cited as the ROM booter listing at its gated edition **v33_01j** by routine (`_readDIR`, `_searchDIR`,
  `_validateMBR`), and the datasheet by title, edition and page — never by line
  (`audit-yaml-claim-sourcing.py:573,598,628`).
- Spin2 interpreter v55: a failed COGSPIN still writes its stack (`build_stack` before COGINIT); the
  HUBEXEC and pair forms return `$8000_000F` by the same path (cite by routine). EF-120's "Not
  established" lines updated.
- Interrupt branch saves: **not** a desk answer — reading "nothing else is saved" off the documented
  `CALLD IRETx,IJMPx WCZ` insertion (`silicon-doc-text.txt:2359`) is a derivation, and derived content
  does not ship (2026-10-13). The seven lines move to bench family F05 (P-L).
- EF-018 (ADDS true sign, CSV rows), EF-020 (WAITxxx "C/Z = timeout", CSV rows 311-325), EF-034 (block
  rate, `silicon-doc-text.txt:3001,3257`), TRGINT2/3 under STALLI (`:2272`): desk fixes; the optional
  bench arms in §9 add controls, not proof.
- Leaving the PLL: serve only the Silicon Doc recipe (keep PPPP and CC), correct under both readings; VCO:
  serve only the ≤200 MHz statement. Neither is benched (hang and overclock risk; a magnitude can never be
  served as a limit).
- S-11: the untested "re-check the sequence" advice in EF-038's grounds is not served; the P2AN007
  statement is narrowed to what was measured.
- Tool-kind entries EF-042, 043, 048, 050: settled from the PNut source study (`REF/theory-of-operations/`
  BITMAP and PLOT), not the bench; EF-043's served PNut placement removed unless the REF states it.
- NCO `%00110` frequency formula: no source states it (the served "Not documented" holds); classed with
  the §9 smart-pin family so a run can state the measured relation.
**Verify:** normal — each answer cites a Parallax artifact at its edition and `audit-yaml-claim-sourcing.py`
accepts every new citation; edge — a listing citation names the currently ingested edition (a stale one
fails `STALE_EDITION` and is fixed, not waived); error — a second reader checks each answer against the
quoted source text and refuses any sentence the source does not state (derived → removed or benched).

## 8. One erratum record shape

**Why:** RC-H (S-29, S-30). **Start:** `architecture/silicon_errata.yaml:32-128` (E1–E7:
`affects/effect/rule/related/sources`) and the 18 files with `silicon_errata:` blocks (six shapes).
**Target:** `condition / effect / workaround / not_affected / untested` (Q2, "yes A"), in the master and
every block; `TOOLBOX-PLAN.md` §2 (*PITFALL KEY*, line 465) gains `silicon_errata` as a recognised key, so
B1's conversion leaves those blocks alone; `not_affected` and `untested` present
where code using an untested form would differ; Parallax-listed status recorded on our side only. The
master's `title` and `related` keys stay on every erratum (Sacred Rule 7: a `related:` reference is never
removed); `rule` becomes `workaround`, `affects` becomes `condition`. **Integration:** the compile manifest
addresses three blocks by key path (`engineering/tools/validation/kb-compile-manifest/language/pasm2/augs.yaml:5,9,13`,
`…/augd.yaml:5,9`, `…/concepts/setq_block_ops.yaml:9,13`) — updated in the same change; prose
cross-references by key name (`language/pasm2/rdfast.yaml:57`, `language/pasm2/getxacc.yaml:77`,
`language/spin2/methods/getms.yaml:54`, `language/pasm2/rdlong.yaml:25`) updated; no Python tool reads the
key names (research 2026-11-10); `engineering/tools/p2kb-categories.json:116` names the file, not keys; the
p2kb-mcp cert-bundle fixtures are regenerated (§12).
**Verify:** normal — every erratum file parses to the one shape; edge — `audit-kb-code-compiles.py`
reports no orphaned or MOVED entry; error — a negative control (one block in the old shape) is caught by
the check the sprint uses to verify the shape.

## 9. Bench campaign

**Why:** Stephen's ruling that an unknown code depends on is ours to measure; the ten NMW and two DNS index
rows; E1, E4, E5, E6 (NEEDS-MORE-WORK) and E7 (record gaps); unsettled conflicts. Every question below
passed the exhaustive source search (terms, files and a control hit recorded in the research returns,
2026-11-10). **Rigs are written to standard §1.5.2** (discriminator naming the alternatives, oracle
reviewed, every reading pre-registered and reachable, controls that can fail, `RIG FAIL` gating, raw values
printed, analysis hand-traced) and results are recorded to §1.5.4 (hash included). Free pins only
(P0–P7, P32–P47), no clock changes.

| Program | Questions | Rig |
|---|---|---|
| P-A instruction flow & cog | COGATN D[15:8] and the self-strobe attention *interrupt*; COGINIT S→PTRB width (and SETQ→PTRA); first instruction after a taken branch (4 vs 5); CALLA/CALLB +1 clock; optional controls for EF-018/020 and TRGINT2/3 | bare |
| P-B E1 map | AUGS/AUGD and the full ALTx set between SETQ and the transfer; the `##` form; `ptra--`/`++ptra`/`--ptra`/PTRB/WMLONG/SETQ2 forms | bare |
| P-C E7 map | write window k = 0..8; block-read distances 4–16 incl. odd; second start phase; followers WRFAST, LOCK*, COGINIT, COGSTOP, SETQ2 | bare, fresh cog per trial; run last in its visit |
| P-D streamer / Goertzel | EF-057 debugger perturbation (two `DEBUG_COGS` builds + BRK control); GETXACC across every non-Goertzel class; SINC2 idle/clear; SINC2 held term and zero-burst flush | P3 |
| P-E DAC TT | modes %00010/%00011 at TT %00/%01; TT %10/%11 on even and odd pins; a second pin pair | P0–P7 relative |
| P-F events & sync serial | EF-015 restart vs acknowledge; EF-090 separated arms (gap, enable order, clock rate) | P4–P6 relative |
| P-G USB pair | status bits [6],[3]–[0] by J/K/SE0 duration and SE1; D[14] alone; one vs two WRPIN | P0/P1 + jumpers P0→P2, P1→P3 |
| ~~P-H control add-on~~ | **dropped (Q6 = A, 2026-11-10)** — the recipe it would have proven is removed instead | — |
| P-I S-branch `##` (F01) | backward `##Label` on the 46 other S-branches, cog and hub, with sleds | bare |
| P-J SETQ spans & block ops (F02, F14) | SETQ separated by 0/1/2/4 instructions (and a cancelled one) for DIR/OUT/FLT/DRV/BITx/WRPIN/WXPIN/WYPIN/AKPIN; block count limits, first-LUT out of range, FIFO-slice delay, SETQ2 rates, 3–10-long timing, slice phase | P0–P7, P32–P47 |
| P-K cog lifecycle (F03, F04, F21, F22) | state after COGINIT D[5]=1 / running / stopped / free (C, Z, Q, stack, pending ALT/AUG, skip, REP, PA/PB, DIRB/OUTB, CT2/CT3, ALLOWI, INT defaults, accumulators) and the extra-stack cause; the 12 event flags at cog start; COGINIT-to-first-instruction clocks; COGSTOP/restart and the lock pool (VO-J-056) | P0–P2, P32–P34 |
| P-L interrupt & execution timing (F05, F06, F16) | interrupt branch and event-to-ISR latency (cog/hub), deferral hold-off, debug-interrupt entry, COGATN-to-flag latency, flag clear by the branch; sustained hub-exec clocks per instruction, REP hidden-jump cost in hub, hub→cog/LUT branch; nested REP in hub/LUT and edge cases, skip-pattern across REP, plain JMP, call forms under SKIPF/EXECF, SKIPF in hub under other patterns | bare |
| P-M smart-pin modes (F07, F08, F09, F10, F11, F20, NCO) | RDPIN C per mode (15 lines); first-result values and the F08 set; reset-state IN/output/Z for %11000–%11011, %11101, %11111, async TX, WXPIN phase in %00111; sync serial with B = own pin and WXPIN mid-transfer; two cogs DIR-high different OUT at other drives (digital level only); the NCO measured relation | P32–P47 pairs, P4/P5 |
| P-N streamer pins & filters (F12) | filter lag filt1–3 / other taps; LUT-read vs NCO-advance order; streamer + active smart-pin output on one pin; wrap-around group order (P0–P7 segment only) | P0–P7, P32–P47 |
| P-O bit-exact & LUT/CORDIC (F13, F15, F17, F18, F23) | RDLUT/WRLUT address bits, PTRB/pre-inc/`--`/augmented forms, SETLUTS write vs enable, other block sizes; CORDIC queue depth, other loop hub ops, QDIV >32-bit cases, read orders, empty read, QVECTOR angle unit; XORO32 constants and `??` width, SEUSSF/SEUSSR permutation, RGBSQZ D[31], ALTI Dest[18], a second AUGS/AUGD, RETIn in a debug ISR; WAITXMT WC/WZ/WCZ without SETQ; word/long crossing a hub long | bare |

**Visits:** **V1** bare board — P-A, P-B, P-I, P-J (pin arms on free pins), P-K, P-L, P-O, P-D, then P-C last.
**V2** relative-pin routing, no wiring — P-E, P-F, P-M, P-N, and P-G's own-receiver arms. **V3** jumpers
P0→P2, P1→P3 — P-G's SE1 and D[14] arms, gated on a continuity check. ~~**V4** — P-H~~ dropped (Q6 = A). The run sheet for
each visit follows the doctrine (*at the bench, the run is his*): programs, run times, what "done" looks
like; analysis is ours. Each question gets a `VERIFICATION-OPPORTUNITIES.md` row before its rig is written
(new rows for F01–F05, F07, F08, F12, F17, F23 and the F10 extension; existing rows cited where they exist).
**Results:** each accepted run becomes an EF entry in the §1.5.4 record; a run that supersedes an older
entry (EF-020, EF-043, EF-048, EF-071, EF-090 and others) marks it `superseded → EF-NNN` in the index.
The measured facts are then written into the served lines the catalogue lists (bench catalogue A's
file:line lists), replacing each unknown. **Verify:** normal — every catalogued line is either replaced by
a measured fact or by a scope statement the run supports; edge — a `RIG FAIL` or an OTHER reading is
re-run after the rig is fixed, never interpreted; error — a result that contradicts a served claim
triggers the class search and fix in the same change set.

**Not on our rig (catalogued with their need, not benched this sprint):** RESn reset values; RC-fallback and
clock-recipe differences needing an external reference; 5 V on a pin; analog/parametric items; USB D[14]
alone and J/SOP order needing a USB partner device (P-G covers what jumpers can); wrap-around pins
P40–P63; the HD-audio CAD strap and the RTC board pull-ups (board facts). These lines are removed from
served text (§4) and recorded in `KNOWLEDGE-GAPS.md` with their rig need.

## 10. Registers and records

- `SOURCE-ERRATA.md`: new entries for conflicts the study found without one (COGINIT S→PTRB width, branch
  4 vs 5 clocks, CALLA/CALLB alignment, USB status-bit variants, DAC-mode TT table, GETXACC
  capture-and-clear) and updated entries (E-006 resolved as a misreading — the guide is self-consistent; E-017 and E-031 with what the KB now
  serves; E-015's "never carried" corrected, S-4 of the triage). Each carries the proof, ready for Stephen
  to feed back to Parallax (§1.7.3).
- `COMPILE-PROOFS.md`: a CP record for the `##`-operand AUGS placement after SETQ (currently only in a
  manual working note, `p2-errata/verification/e1-sources.md` §8).
- `KNOWLEDGE-GAPS.md`: every unknown removed from served text in §4 and every not-on-our-rig line, with
  its rig need.
- `VERIFICATION-OPPORTUNITIES.md`: the §9 rows.
- `P2KB-CORRECTION-FINDINGS.md`: one `F-NNN` per root-cause batch the release drains (next id F-647 — read the register's counter, not this line), each
  with its decision line, so `audit-kb-pending.py` sees the batch.
**Verify:** normal — `audit-kb-pending.py --session` lists every new entry with a decision; edge — an entry
that changes an existing one (E-006, E-015, E-017, E-031) keeps its history in the register's own
convention, not overwritten; error — no register restates another's verdict (a grep of the new F-entries
for EF verdict words finds pointers only), and the CP record reproduces (command, `pnut-ts` version,
verbatim output).

## 11. Prevention — three new gates (Stephen, 2026-11-10: "yes both" for (a) and (b); (c) added by the 2026-11-10 revision, "yes option A")

**(a) Served-prose check** — new `engineering/tools/validation/audit-yaml-served-prose.py`. Reads served
text only (the delivery filter's rule: skip the ten stripped keys and column-0 comments, reusing the
filter definition from `generate-p2kb-index.py:45-53`, not a copy). Fails on documentary attribution
("Parallax's documents/documentation …", "the documents give/state/name/differ", "Parallax's instruction
table") and on provenance phrases ("hardware-verified", "on silicon", "in N of N", "measured", "tested",
"in the tests", "not run on the board") unless the line is an allow-listed scope statement. The
allow-list is one reviewed file, each entry with its reason; the erratum record keys `untested` and
`not_affected` are content by the standard and their values are exempt from the provenance patterns.
Negative control: a planted line from this sprint's removals fails; mutation shows the verdict flips.
Wired into `validate-dod-release.py`.
**Prototype (2026-11-10, scratch, filter rule applied):** `python3 -I engineering/analysis/2026-11-10-gate-a-prototype.py
deliverables/ai/P2` on today's tree → attribution 161 lines / 116 files; "tested" 69 / 55; "not run" 48 / 48;
"measured" 24 / 15; "in N of N" 15 / 12; "on silicon" 6 / 6; "hardware-verified" 1 / 1 (25 raw, so the
filter rule is applied); "in the tests" 1. Most of these are this sprint's removals; the remaining scope
statements set the allow-list size, measured after §4–§6 land. "in N of N" needs the allow-list for
legitimate counts ("4 of the 8 cogs").

**(b) Certification coverage column** — `YAML-CERTIFICATION-RECORD.md` gains a *coverage* column: for a
changed file with bench-backed claims, the EF ids and "inside tested scope" (or "no bench-backed claim");
`audit-yaml-certification-record.py` fails a row whose file cites an EF in `source:` and whose coverage
cell is empty. The gate checks presence; the judgement is the change-set auditor's (§12). Negative
control: a row with the cell blanked fails. **Shape (part of the 2026-11-10 split revision, cause 6 — settled by that revision's own gate audit, not a
separate revision):** the coverage cell is an
optional fifth cell, so the 504 existing four-cell rows stay valid (the parser at `:149` refuses anything
but four cells today and is changed to accept four or five), and the presence check applies only to rows
for files in the changed-file set the tool already computes (the default latest-tag-to-tree diff, as
`validate-dod-release.py:1737` calls it with no arguments, or `--range A..B`; the set is computed by
`changed_files`, `audit-yaml-certification-record.py:111`, called at `:331`). On
today's tree, with no YAML changed since v1.26.0, the gate passes; it bites from Phase 2's first certified
row. No backfill of existing rows.

**(c) Walk MATCH-sample check** *(added by the 2026-11-10 split revision, cause 6, above; the contract-gaps
retrospective's strongest lesson, offered in the split Stephen accepted)* — new
`engineering/tools/validation/audit-walk-match-sample.py`. For every carriage-walk range file
(`engineering/ingestion/sources/*/carriage-walk-*/range-*.md`) that carries `| MATCH |` rows, it requires a
`### Sample MATCH rows re-read` section with at least min(4, MATCH count) rows, each naming its ledger row and
a verdict, and fails otherwise. **Why:** in the contract-gaps sprint the walk's MATCH verdicts were relied on
unread twice («#456»; the closeout's first sample of ranges 5–8 found F-649), and no instrument looked for
the sample the plan required. **Phase 1 brings the eight Silicon Doc range files to this standard** (they
are records, not served files):
- `range-1.md:202` and `range-2.md:129` carry their re-reads under other wording (range-2 as prose): the
  heading is normalized and range-2's prose items become rows, their content unchanged.
- `range-3.md:312` passes as it stands; `range-4.md:233` has 2 rows of the 4 needed, so two more MATCH rows
  are re-read by hand and added.
- `range-5.md` … `range-8.md` have none: each gets the closeout's seeded sample
  (`engineering/history/sprints/2026-11-10-p2kb-contract-gaps-CLOSEOUT.md` §2.2 item 3 lists the
  range-file line of each sampled row and the verdict; the per-row SD and YAML citations are taken by
  re-reading each row as it is written, not from memory). `range-8.md:117` (FIT) is re-marked
  PARTIAL → F-649 in the same pass.
The section may hold any table whose rows name a ledger row and a verdict; the gate reads the heading and
counts rows. **A row qualifies** when its first cell names a ledger row (an SD line or range, as the range
table's first column gives it) and its result cell begins with a verdict token: `MATCH`, `MISMATCH`,
`PARTIAL` or `NOT CARRIED`. Range-1's "holds" and range-2's blanket "No disagreement found" are rewritten
to `MATCH` per row in the normalization (content otherwise unchanged). Range-8's sample keeps the FIT row (`:117`) with
its re-read verdict `PARTIAL → F-649`: a sample records what the re-read found, and that row is why the
check exists. Wired into `engineering/tools/validate-dod-release.py`.
**Verify:** normal — the eight Silicon Doc range files pass; edge — a range file with fewer than four MATCH
rows needs only that many; error — a negative control (one range file with its section removed, in a scratch
copy) fails, and the 2026-11-09 state of range-5 (from git) fails.

All three are named in the standard's §1.8 as the instruments for audit B, and in `release-yamls`' gate list.
**Verify:** normal — at Phase 1's end the tree passes (b) and (c), and (a) is proven by its controls and
run report-only; at Phase 2's end the tree passes all three; edge — a scope statement such as "in cog execution"
passes (a); error — each negative control fails as designed, and a pre-sprint file (from the v1.26.0 tag)
fails (a), proving it would have caught the class.

## 12. Release

One change set through `release-yamls`: content commit with `P2KB_KB_RELEASE`, the change-set audit by
fresh read-only agents (every hunk, four questions, files read whole), a certification row for every
changed YAML file (expected ~150–250), pre-flight, the two-commit flow, Stephen's version and push, live
probes (one trap, one narrowed line, one measured fact), `audit-kb-pending.py --final`, and the manual
impact survey (manuals follow the YAML; reach recorded for the next manual releases). The filter
certification bundle is rebuilt after the content commit (`build-filter-cert-bundle.py` refuses an
uncommitted tree). **Verify:** normal — `validate-dod-release.py` passes pre- and post-commit with the two
new gates counted; edge — the live probes run more than five minutes after the push (CDN window); error —
a defect seen in the live read is the next release now, per `release-yamls`.

## File table (overlay requirement)

| File(s) | Scope |
|---|---|
| `engineering/ingestion/AUTHORITATIVE-SOURCES.md` | §2 Outcome row |
| `hardware-verification/EF-INDEX.md` (new), `README.md`, `P2-EMPIRICAL-FINDINGS.md` (header legend; new entries only) | §2, §3, §9 |
| `deliverables/ai/P2/**` — ~97 clause files, ~269 unknown-bearing files, ~199 EF-citing files, 19 erratum files (overlapping sets) | §4–§9 |
| `hardware/addon-control-board.yaml` `description`, offset notes 4–7, `code_patterns.spin2.initialization` (weak-low recipe removed, Q6 = A; F-645) and its `kb-compile-manifest/hardware/addon-control-board.yaml` entry (`fp` refreshed); `hardware/addon-goertzel-touch.yaml` `board_revision_note`, `board_revisions.earlier_revision` (F-644) | §4 |
| `language/spin2/methods/{locktry,lockrel}.yaml`, `language/pasm2/locktry.yaml`, `language/pasm2/concepts/multi_cog_synchronization.yaml`, `application-notes/p2an007-data-structures-new-facilities.yaml` (F-646) | §5 |
| `architecture/silicon_errata.yaml` | §5, §8 |
| `kb-compile-manifest/language/pasm2/{augs,augd}.yaml`, `concepts/setq_block_ops.yaml` | §8 |
| `SOURCE-ERRATA.md`, `KNOWLEDGE-GAPS.md`, `VERIFICATION-OPPORTUNITIES.md`, `COMPILE-PROOFS.md`, `P2KB-CORRECTION-FINDINGS.md` | §10 |
| `campaigns/2026-11-evidence-trust/` (new: README, tests, RESULTS, run sheets) | §9 |
| `engineering/tools/validation/audit-yaml-served-prose.py` (new) + its allow-list; `audit-yaml-certification-record.py`; `audit-walk-match-sample.py` (new) and the Silicon Doc walk's `range-1.md` … `range-8.md` sample sections; `engineering/tools/validate-dod-release.py`; `.claude/skills/release-yamls/` gate list | §11 |
| `engineering/tools/validation/audit-register-hygiene.py` (series pattern, «#438») | Phases, order 1 |
| `engineering/ingestion/sources/p2-debug-techniques/TOOLBOX-PLAN.md` §2 (`silicon_errata` recognised, Q2) | Phases, order 2; §8 |
| `hardware-verification/P2-EMPIRICAL-FINDINGS.md` header (Outcome legend pointer; the `Next EF ID` counter line) | Phases, orders 3–4 |
| `.claude/skills/task-execution/project-overlay.md:23`, `.claude/skills/release-yamls/SKILL.md` §5.5 gate table (git-ignored) | Phases, order 8 |
| `CHANGELOG.md`, `README.md` badge, `YAML-HEAD-DASHBOARD.md`, `engineering/README.md`, `YAML-CERTIFICATION-RECORD.md` | §12 |

## Design decisions to flag (overlay requirement)

- Erratum shape vs `anti_patterns:` — Q2, answered A.
- New gates — Q3, answered both.
- Spin2 method clock counts removed, not benched — decided by the 2026-10-07 ruling (*a tool's limits are
  not KB facts*); interpreter timing changes with each interpreter release.
- PLL recipe and VCO range served in the form correct under both readings, not benched — standard §1.7.1
  and the risk to the board.
- HUBSET reserved values removed, not benched — NO-CODE; benching risks a clock/reset change.
- Toolbox B1 before this sprint's YAML edits — sequencing (mine, D10).
- *(Split revision)* Gate (b)'s optional fifth cell with no backfill — Open Question 7.
- *(Split revision)* Gate (a) report-only until Phase 2 — Open Question 8.
- *(Split revision)* Gate (c)'s row rule and the range-file normalization — Open Question 9.

## Documentation Blast Radius

`audit-guide-conformance.py --inventory` (the project's DOC_AUDIT_COMMAND) — run 2026-11-10:

```
2026-11-10
PASS  guide layer conformant across 49 file(s)
```

(exit 0; the instrument covers the manual guide layer, which this sprint does not touch.) By hand, for the
behaviours this sprint changes: the served YAML itself (§4–§9); the EF ledger header legend and README
citing section (§2, §3); `AUTHORITATIVE-SOURCES.md` §1.5.4 (§2); `CHANGELOG.md` and the README version badge
(§12); `YAML-HEAD-DASHBOARD.md` and `engineering/README.md` YAML row (§12); `.claude/skills/task-execution/project-overlay.md:23` (tells fix agents to write "Not documented: …"
— changed to the boundary rule: an unknown code depends on goes to the bench register, not into served
text); `deliverables/ai/P2/guides/quick-queries.yaml` and its compile-manifest copy (served answers that
carry the changed lines); the p2kb-mcp cert-bundle fixtures under `engineering/tools/p2kb-mcp/cert-bundle/`
(regenerated after the content commit, §12); `deliverables/ai/P2/README.md` counts; the regenerated
`p2kb-index.json(.gz)` and `p2-reference.json` with their hashes (the two-commit flow, §12); counts in the standing sweep
(YAML file count unchanged unless a file is removed; code-block count changes with the new traps — re-measured
in §12). Manuals: none edited this sprint; the impact survey (§12) records reach. Duplication: the
"Not documented" unknowns repeated across up to 8 files (S-16) get one home with links once measured.

## Planning Gate

**1. Standing rulings** (searched: `.claude/doctrine-overlay.md`, `AUTHORITATIVE-SOURCES.md` §1.9, memory
index, `TOOLBOX-PLAN.md`, the contract-gaps plan and dispatch rules):
- 2026-11-09 — Part 1 adopted "as our new current position"; served-content boundary ("yes A"); an
  unknown is ours to turn into a known ("we can do that on their behalf").
- 2026-11-10 — fold the trivially-safe set into this plan ("yes recommendation"); bench work for the
  unknown families in this sprint ("Q1 yes, A"); manuals follow the YAML, documentary differences fed back
  to Parallax; Q1 board held, guide sufficient; Q2 "yes A"; Q3 "yes both"; Q4 "yes A"; F-354's served half
  in scope ("yes your recommendation"); "put the re-extraction first before we decide this" (visit 4),
  then Q6 "yes A" — visit 4 dropped, the weak-low recipe removed.
- 2026-10-13 — derived content does not ship; 2026-10-09 — tests we publish from must prove beyond
  doubt, our reasoning is not a source, the compiler decides legality; 2026-10-08 — bench only where
  sources are silent; 2026-10-07 — a tool's limits are not KB facts (applied to the Spin2 clock counts);
  2026-10-04 — E1–E7 approved; 2026-11-04 — J-1 `anti_patterns` (toolbox); 2026-11-06 — commit silos,
  pending decided at both ends; 2026-11-07 — commits are ours, pushes his; "Scope is his" (2026-10-12).

**2. Intent** — asked and answered: §1 *Intent* quotes the 2026-11-09/10 answers; *done* and the one
release are his ("one change set, one release", folded set).

**3. Decisions and open items** — Q1–Q6 answered by Stephen (quoted above); every design decision maps to
a section (Q2 → §8, Q3 → §11, Spin2 clocks/PLL/VCO/HUBSET → §4 and §7, order → §1). Register items
(`audit-kb-pending.py --session`, 2026-11-10): F-354 served half **taken** (§4); F-643, F-640 close with
«#467»; F-566, F-562 held for Stephen; F-571, F-344, F-332, F-341 not KB — all **declined for this sprint
by Stephen** ("yes your recommendation", 2026-11-10). Since then: F-344 closed by the Q6 re-extraction
(2026-11-10, swept), and that re-extraction filed **F-644** (`addon-goertzel-touch.yaml` edition claim);
gate audit round 2 filed **F-645** (`addon-control-board.yaml` resistor purpose + the recipe's five
places). Both join this sprint's change set in §4 (*#64006 board pages*). After the gate, the v1.26.0
impact survey filed **F-646** (lock-ordering advice still served in six places), added to §5 as one
line-level item with its own verification.

**4. Premises** (commands recorded):
- Tree clean under the KB, latest tag v1.26.0: `python3 engineering/tools/validation/audit-kb-pending.py --session` → "Uncommitted under deliverables/ai/P2/: 0 … Commits touching it since the tag: 0".
- Baseline green: `verify-yaml-format.py` (0 parse failures), `validate-crossref-keys.py` (4890 resolve), `audit-yaml-claim-sourcing.py` (exit 0) — run 2026-11-10.
- File sets: `grep -rlE "Parallax's documents (also )?(give|state)" --include=*.yaml deliverables/ai/P2 | wc -l` → 97; `grep -rliE "not (documented|established)" --include=*.yaml deliverables/ai/P2 | grep -v community | wc -l` → 269; `grep -rlE "EF-[0-9]{3}" --include=*.yaml deliverables/ai/P2 | grep -v community | wc -l` → 199.
- COGINIT load range: `grep -n "loads its own registers" engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt` → `376: … loads its own registers $000..$1F7`.
- Gate (a) prototype: the command and counts in §11.
- Bench line lists: `engineering/analysis/2026-11-10-bench-catalogue.md` §1 (from `grep -rniE 'not (documented|established)' --include=*.yaml deliverables/ai/P2`, 542 raw hits, 2026-11-10).
- No tool reads erratum key names: `grep -rn "silicon_errata\|\"affects\"\|'rule'" engineering/tools --include=*.py` → no hit (research 2026-11-10); manifest coupling at `kb-compile-manifest/language/pasm2/augs.yaml:5`.
- `documentation_source` is stripped: `sed -n 45,53p engineering/tools/generate-p2kb-index.py | grep -c documentation_source` → 1.
- Hardware: every rig stays on free pins P0–P7, P32–P47 (memory *bench free pins*, 2026-09-26); no clock changes. The V2–V3 rig details are confirmed by Stephen (Q5, 2026-11-10: "yes bench can be wired that way for the runs"): V2 no wiring, P4/P5 and P32–P47 free; V3 jumpers P0→P2, P1→P3. The #64006A is no longer needed (Q6 = A).
- *Counts marked "~" (clauses, unknown lines, universals) are from audit returns, not instruments;* the
  executing task derives each exact line list from the grep and the catalogue before editing (named
  unknown U1).

**5. Research** — the defect *class* was searched across the served tree, not the reported instances
(passes 3–4 covered all 269 / 97 / 199 files; the phrasing-variant sweep added the rest). Consumers of the
changed keys and text were inventoried (no tool depends on the phrases; three manifest files on erratum
key paths). Order checked against the toolbox plan. Bench questions each passed the exhaustive source
search, which moved 13+17 items to the desk (§7). `sprint-start` checks previewed read-only: tree clean
(above); tracking — 8 tasks outstanding, none touching these files mid-edit; baseline green (above). Risky
designs: the two gates (§11) carry negative controls and a pre-sprint-tree mutation test as their proof;
no rig changes the clock; P-C contains its hang risk with a fresh cog per trial.

**6. Named unknowns**
- **U1** exact line lists for §4–§6 → built per task from the greps and catalogues, each list re-checked
  by a second reader before editing.
- **U2** a bench result that contradicts a served claim → class search and fix in the same change set (§9).
- **U3** a rig that returns `RIG FAIL` or an unregistered reading → fixed and re-run, never interpreted (§9).
- **U4** the toolbox B1 conversion changes the line numbers this plan cites → tasks cite by key path and
  re-derive line numbers after B1 lands.
- **U5** the certification row count (~150–250) → measured at release by the gate itself.

**Gate audit, round 1 (fresh read-only agent, 2026-11-10): GATE NOT MET — 3 BLOCKS-GATE, 10 SHOULD-FIX,
4 MINOR.** Resolutions:
1. Research not durable → `engineering/analysis/2026-11-10-bench-catalogue.md` written and cited (header, §4 premises).
2. Part 1 edited without a ruling → §2 made subject to Q4 (answered "yes A", 2026-11-10).
3. Gate (a) not prototyped → prototype run, counts in §11; `untested`/`not_affected` values exempt.
4. S-3 attribution → Q1 text says the re-reading is the author's.
5. Unproven recipe served → §5: never ships unproven — removed (Q6 = A, 2026-11-10).
6. "No mention of Parallax" vs KNOWN BUGS → §5 S-25: grounds stay in `source:`, served trap unattributed.
7. Derived interrupt-save lines → moved from §7 to bench family F05.
8. Listing edition and line locators → §7: v33_01j by routine, datasheet by page.
9. `related:` in the erratum shape → §8 keeps `title` and `related`.
10. Tool-kind list → §3 takes it from the index.
11. Blast radius → task-execution overlay line, quick-queries, cert-bundle fixtures, README counts, index regeneration added.
12. Rig facts → Q5 (answered 2026-11-10: "yes bench can be wired that way for the runs").
13. Verification cases → added to §7, §10, §12.
14. Citations → `silicon-doc-text.txt:376`; `addon-rtc.yaml:100-101,109,154`; `language/pasm2/org.yaml:42,48`; `language/spin2/methods/getms.yaml:54`; manifest paths with prefix.
15. Status line → updated.
16. Label ambiguity → note under the questions.
17. E-031 → §5 states it stays CONFIRMED on legality and its KB-side line changes.

**Gate audit, round 2 (fresh read-only agent, 2026-11-10): GATE NOT MET — 2 BLOCKS-GATE, 2 SHOULD-FIX,
2 MINOR.** Round-1 findings: 16 RESOLVED, #3 not re-verified (prototype counts not re-run). Each finding
was hand-checked at its lines before acting. Resolutions:
1. F-644 had no section with a target → §4 *#64006 board pages* (target, normal/edge/error).
2. §10 "next id F-644" collided → §10 now reads the register's counter (F-646).
3. The recipe also lives in the init code example (`addon-control-board.yaml:108-110`) → §4 names all five
   places; the code block's compile is the error case. The same read found the `description` at `:18-19`
   crediting the resistor with "reads high" → **F-645**, in §4.
4. The recipe removal had no verification and no gap → §4 verification (grep `P_LOW_15K`/`weak` empty); the
   released-state unknown is a §4 removed unknown, so §10 records it.
5. Stale wording → resolutions 2 and 12 updated; the header updated with this verdict.
6. Count of 97 not confirmed by the auditor → round 3 re-runs it.

**Gate audit, round 3 (fresh read-only agent, 2026-11-10): GATE MET — 0 BLOCKS-GATE, 1 SHOULD-FIX,
2 MINOR.** All round-2 findings RESOLVED; round-1 #3 RESOLVED (the §11 prototype re-run printed the
plan's counts exactly; the clause-file grep counts 97). Hand-checked, then fixed:
1. The init block's compile-manifest entry (`kb-compile-manifest/hardware/addon-control-board.yaml`, `fp`
   `29621392c25ab514`) would go stale → §4 bullet, its error case and the File table name it.
2. The "2020" edge case named a file that never carried it → narrowed to `addon-goertzel-touch.yaml`.
3. Gate §3 said "Q1–Q3 answered" → Q1–Q6.
These are line-level fixes (a named file and two wordings), so no round 4 (gate-audit brief, *When*).
Not checked by any round: the ~269 / ~199 counts (U1 re-derives every list per task) and the sources
behind §5–§8 beyond the sampled citations.

*No questions remain* (for the plan before the split).

### Planning Gate — the 2026-11-10 split revision (re-gated through `sprint-plan` §5)

The split was first written without this skill; this block re-gates it. The two audit rounds below it
used briefs written by the author, not `sprint-plan`'s `gate-audit-brief.md`, so they count as review,
and the sanctioned audit is recorded after them.

1. **Standing rulings.** Searched `.claude/doctrine-overlay.md`, the memory index, the contract-gaps
   closeout and retrospective, and this plan. Bearing on the split: the YAML hold (Stephen, 2026-11-10:
   *"We're not making YAML changes yet while we get some other things resolved and practices established
   before we go forward again"*); the split itself (*"yes option A"*, 2026-11-10); batch v1.26.1 carries
   F-647 … F-650 and is not acted on (*"put them in the batch, and we will not act on this batch"*,
   2026-11-10); push is never mentioned (doctrine overlay, sharpened 2026-11-10); commits are ours
   (2026-11-07); commit silos (2026-11-06). The pre-split rulings in aspect 1 above stand.
2. **Intent.** Asked and answered: Phase 1 sets practices, records, instruments and the bench with no
   served change; Phase 2 is the YAML change set, re-cut after the incoming audit (*Phases*).
3. **Decisions and open items.** The revision's design decisions are Open Questions 7–9.
   Sprint-start's build number and leftover tasks, and the final scope adjustment for the revision, are
   owed to Stephen (Open Questions, note after 9). F-647 … F-650: dispositioned by him (batch v1.26.1,
   held). *Answered 2026-11-10:* all of them, each "yes A" — Open Questions 7–9 as recommended, no build
   number for Phase 1, the leftover tasks as recommended, and the scope adjustment adds F-341 (retired,
   *Phases* order 9). **Met.**
4. **Premises (measured 2026-11-10, HEAD bbb8608b):**
   - `sed -n 149p engineering/tools/validation/audit-yaml-certification-record.py` → `if len(cells) != 4:`.
   - `grep -c '^| \`' engineering/operations/YAML-CERTIFICATION-RECORD.md` → `504`.
   - `sed -n 313p engineering/tools/validation/audit-register-hygiene.py` → `_SERIES = r"([A-Z](?:-[A-Z][A-Z0-9]*)*)"`;
     `sed -n 322p` → `_ENTRY_HEAD` with `[—-]` after the id.
   - `grep -c '^### CP-' engineering/ingestion/external-sources/compiler-verification/COMPILE-PROOFS.md` → `57`;
     its counter at `:21` reads `CP-058`.
   - `grep -rlE 'Next (EF|XF) ID' engineering/ingestion/external-sources | wc -l` → `0`.
   - `grep -c '^### EF-' engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md` → `119`.
   - `grep -ln 'Sample MATCH rows re-read' engineering/ingestion/sources/silicon-doc/carriage-walk-2026-11-07/range-*.md`
     → range-3, range-4 only; `grep -c '| MATCH |'` per range: 1 → 68, 2 → 43, 3 → 47, 4 → 54, 5 → 37,
     6 → 41, 7 → 38, 8 → 54.
   - FIT boundary (§10 Phase 1 CP): the pnut-ts probes recorded in the contract-gaps closeout §2.2 item 3;
     re-run by «#479» before the CP is written.
   - `python3 engineering/tools/validation/audit-kb-pending.py --session` → uncommitted under the KB `0`,
     commits since the tag `0`.
   - No rig or hardware fact is new in the split; Q5's confirmation covers V2–V3.
5. **Research.** The defect class behind gate (c) was searched across every walk range file (above), not
   only ranges 5–8, which is how ranges 1, 2 and 4 were found. Gate (b)'s change was checked against the
   parser and the release runner's call (`validate-dod-release.py:1737`). Gate (a) was prototyped
   (§11(a)). `sprint-start`'s checks were run, not only previewed (*Sprint start — Phase 1*), and are
   re-run through their own skills before Task 1.
6. **Named unknowns.** **U6** — the incoming audit and external documents: their contents decide Phase 2's
   scope; response: Phase 2 is re-cut through this skill when they arrive, before any Phase 2 task.
   **U7** — when Stephen's bench visits happen: response: «#477»/«#478» wait for the logs, and the gate
   tasks fill the window. U1–U5 stand, with U1's line list now measured by gate (a) in Phase 1.

**Re-cut check (`sprint-plan` §7).** Not due, judged against a Phase 1 reader (gate audit finding 5).
Content no reader acts on: the pre-split gate-audit rounds and the "question as asked" history in Q1–Q6,
about 150 of 840 lines (round-2 audit measure). Live for a Phase 1 reader: the header and revision, *Phases*, *Sprint start*,
the Q answers (rulings the tasks cite), §2, §3, §9–§11, the tables, Blast Radius and the split gate.
Phase 2's sections (§4–§8, §12) are held, not finished: they still govern, because Phase 2's re-cut starts
from them, so the act-differently test keeps them. Dead content is under a fifth (about 35% even if the held Phase 2 sections were counted), under the
trigger. The
re-cut is due at Phase 2's start, when the incoming audit lands: that is when the pre-split rounds, the
Phase 1 records and the superseded Phase 2 text are moved out to the archive. Revision lines stay until
the retrospective reads them.

*Questions remain:* none — Open Questions 7–9, sprint-start's two, the final scope adjustment and
F-341's disposition were answered by Stephen on 2026-11-10 (each "yes A") and recorded above.

**Sanctioned gate audit, round 1 (`gate-audit-brief.md`, fresh read-only agent, 2026-11-10): GATE NOT MET
— 0 BLOCKS-GATE, 4 SHOULD-FIX, 4 MINOR.** Premises re-run, all matched; 25+ citations opened, one loose.
Resolutions (each hand-checked at its lines):
1. "NOT READY" and "Started" at once → *Sprint start — Phase 1* now says the entry checks are recorded and
   the start is not complete; the task set is provisional.
2. Decisions acted on before his answer → «#435»–«#437» restored to medium after the set (`seq` 15–17,
   `held:` line, not started); the rig-before-gate interleave reconciled in *Phases* order 5 (an ordering
   in the author's lane, D10, recorded there); the §11(c)/«#438» acceptance quoted in the revision line.
3. Q7–9 may be the author's lane → kept as questions, because the project overlay requires flagged design
   decisions be put to Stephen; tasks not depending on them stay unstarted only until his go.
4. File table missed TOOLBOX-PLAN.md, the ledger header lines and the two skill files → added.
   (DOCUMENT-LINEAGE.md's supersession was done by the 2026-11-10 re-extraction, before the split.)
5. Re-cut verdict → restated against the Phase 1 reader, above.
6. Scope traceability in the revision line → the offer text is quoted; the retrospective can re-code it.
7. Q6 restated register state → replaced with pointers (overlay: delete the restatement).
8. Loose `validate-dod-release.py:1737` cite → `changed_files` at `audit-yaml-certification-record.py:111`
   and `:331` added.
Fixes include reworded rules and new rows, so round 2 audits them.

**Sanctioned gate audit, round 2 (fresh read-only agent, 2026-11-10): GATE MET, subject to the declared
open questions 7–9 — 0 BLOCKS-GATE, 1 SHOULD-FIX, 2 MINOR.** All eight round-1 findings RESOLVED. Fixed:
the Tasks note said `priority:` where the tasks carry `held:` (S-1); the re-cut line counts restated to
the measure (M-2); the leftover-task recommendation now states the current state (M-3). Line-level, so
no round 3. **The split's gate is met once Stephen answers the queued questions.**

**Split-revision gate audit, round 1 (fresh read-only agent, 2026-11-10): GATE NOT MET — 1 BLOCKS,
6 SHOULD-FIX, 3 MINOR.** Each was hand-checked at its lines before acting (range-file headings and row
counts; the record parser's four-cell rule at `audit-yaml-certification-record.py:149`; no EF/XF counter
line in the tree; `_SERIES` at `audit-register-hygiene.py:313` and its ENH- rationale). Resolutions:
1. Gate (c) would fail ranges 1, 2 and 4 too → §11(c): Phase 1 normalizes range-1 and range-2, adds two
   re-read rows to range-4, writes range-5 … range-8.
2. Gate (b)'s fifth cell would break 504 rows and fail EF-citing files → §11(b) *Shape*: optional fifth
   cell, presence checked only for rows in the checked diff; passes today.
3. range-8:117 would contradict its new sample row → re-marked in Phase 1 (§11(c)); the FIT CP moved to
   order 7.
4. Order 7 needed Phase 2 output (E-017/E-031 wording; "removed from served text") → the §10 split table.
5. The §10 split was implicit → the §10 split table under *Phases*.
6. «#438» overstated (no EF/XF counters; single-letter roots on purpose) → order 1 rewritten: `CP` only,
   ENH- kept unmodelled, an EF counter added by order 4.
7. Stale text → §11 heading, Verify line, Status line, File-table path, order 8's (a) qualifier, the
   allow-list's Phase 2 finish.
8. Two owners for the VO rows → order 6 only.
9. §1 Order and Done read as one release → marked Phase 2.
10. Sample source thin → §11(c): per-row citations are taken by re-reading each row as it is written.
Not-checked item adopted: order 4 checks `audit-yaml-claim-sourcing.py` is unchanged once the index marks
entries superseded.

**Split-revision gate audit, round 2 (fresh read-only agent, 2026-11-10): GATE MET — 0 BLOCKS,
3 SHOULD-FIX, 4 MINOR.** All ten round-1 resolutions RESOLVED. Hand-checked (`_ENTRY_HEAD` at
`audit-register-hygiene.py:322`; `VOCAB_BY_LABEL` at `:219`; the four-cell test at
`audit-yaml-certification-record.py:149`), then fixed: order 1 admits the `·` heading separator and gives
`record` a vocabulary, with behind/ahead fixtures (S-1, M-1); §11(b) says the parser changes and the check
keys off the tool's changed-file set in either mode (S-2, M-3); §11(c) defines a qualifying row and its
verdict tokens (S-3); order 7 excludes the VO rows (M-2); range-8's sample keeps the FIT row as `PARTIAL`
(M-4, decided the other way: the sample records what was found). Line-level, so no round 3.

---

## Tasks — Phase 1 (2026-11-10)

Sprint tag `evidence-trust`. All medium, no dependencies, ordered by `seq` 1–15 within medium («#441»,
outside the sprint, sits at 15). Phase 2's YAML tasks «#435»–«#437» are at **backlog** for the YAML hold
(Stephen, 2026-11-10, "yes A"; applied after all seven answers were recorded), each with a `held:` line,
and return to medium when Phase 2 starts. Phase 2's own tasks are generated after its re-cut.

**Re-task after Stephen's answers (`plan-to-tasks` §6, 2026-11-10).** All seven answers accepted the
recommendation each task had already been written to, so «#474» (gate (b), Q7), «#475» (gate (c), Q9) and
«#476» (gate (a) report-only, Q8) stand as written. One task is new: «#481» (*Phases* order 9, F-341), at
`seq` 13 ahead of «#480» because the documentation record runs last; «#480»'s artifact list gained
F-341's files.

*Set audit of the re-task (fresh `task-survey` agents, 2026-11-10).* Round 1: **SET NOT READY** — 1
blocking (live pointers missed: `DOCUMENT-LINEAGE.md:35`, `KNOWLEDGE-GAPS.md` G-019/G-020,
`INGESTION-PERSPECTIVES-STUDY.md`; the edge grep needed a history allow-list), 4 minor (the fidelity
control confirmed a tautology, with a mutation named; F-341's counts four/six/twelve against 9 loose files
measured; the before/after run is not a falsifier; the board guides for the lineage redirect named). All
fixed in «#481» and «#480». Round 2: **SET READY** — every round-1 item checked against the tree, 0
blocking, 3 minor (this plan and `tasks/backups/` added to the grep's allow-list and exclusions; the F-321
blockquotes inside F-341 left as history), fixed.

| Plan § | Deliverable | Task | seq |
|---|---|---|---|
| Phases order 1 | Register-hygiene gate reads the CP counter | «#438» | 1 |
| Phases order 2; §1 Order (0); §8 key note | Toolbox key map recognises `silicon_errata` | «#469» | 2 |
| Phases order 3; §2 | The standard's Outcome row; ledger legend pointer | «#470» | 3 |
| Phases order 4; §3 | EF index, record template, EF counter | «#471» | 4 |
| Phases order 6; §9 (V1) | Visit-1 rigs, VO rows, run sheet | «#472» | 5 |
| Phases order 6; §9 (V2, V3) | Visit-2/3 rigs, VO rows, run sheets | «#473» | 6 |
| Phases order 5; §11(b) | Certification coverage cell and check | «#474» | 7 |
| Phases order 5; §11(c) | Walk MATCH-sample gate; eight range files to standard | «#475» | 8 |
| Phases order 5; §11(a) | Served-prose gate, built and run report-only | «#476» | 9 |
| Phases order 6; §9 *Results* (V1) | Visit-1 results as EF entries | «#477» | 10 |
| Phases order 6; §9 *Results* (V2, V3) | Visit-2/3 results as EF entries | «#478» | 11 |
| Phases order 7; §10 Phase 1 rows | SOURCE-ERRATA, CP records (incl. FIT), gap rows | «#479» | 12 |
| Phases order 9; Open Questions scope note | F-341 files leave the documentary truth root | «#481» | 13 |
| Phases order 8; Blast Radius (Phase 1 artifacts) | Practice text and the documentation record | «#480» | 14 |

Phase 2 sections (§4–§8, §9's served-line writing, §10's Phase 2 rows, §12) get no task now.

**Ordering, against the *Phases* table.** The rigs (order 6) run before the gates (order 5) so Stephen's
bench visits fill the window in which the gates are built (`plan-to-tasks` §3a-ii; nothing in order 5 feeds
order 6). The register entries (order 7) run after the bench results so a source-erratum entry a bench arm
settles carries that proof. The record template («#471») precedes the rigs and results that file against
it; the hygiene gate («#438») precedes every task that writes a CP or EF counter. The documentation record
(«#480») runs last because it cites every earlier task's commit.

**Dispatch shape.** `arbiter-serial`, this head's default, so the resume key carries no override.
«#471» is two-phase (the index's column design returns with ten rows filled before the rest is built).
Environment: every task's own work runs in the container (`env: limited`, a line in each body). «#472» and
«#473» end in a hand-over to the canonical side (Stephen's visits V1–V3 on his host, which are his and
not tasks); «#477» and «#478» start only when his logs return. The gates «#474»–«#476» fill the V1
window.

**Set audit (`plan-to-tasks` §8, fresh `task-survey` agent, 2026-11-10), round 1: SET NOT READY — 9
findings** (checks 1, 2, 3, 5 PASS; 22 anchors opened, all correct). Fixed: every body gained its `env:`
line (4.1); «#472» and «#473» now copy each program's full question list from §9 (P-D's zero-burst
flush, P-G's status-bit and WRPIN arms, P-K's state list and pins, RDPIN C's 15 lines, P-L, P-O, P-N's
other taps, P-C's followers) and split the VO rows by visit (6.1–6.6); «#479» copies the not-on-our-rig
list (6.7); «#480» gains the README citing section and `audit-register-hygiene.py` rows; the two §11
revision markers are tied to the cause-6 split revision (7.1). Round 2 runs on the rewritten set.

*Round 2* (fresh agent, on the stored rewritten set): **SET READY** — all round-1 findings RESOLVED, 0
blocking, 2 minor. N-1, «#435»–«#437» carry no sprint tag: intended — they are held Phase 2 work, not this
set, and are tagged when Phase 2 is re-cut. N-2, «#480»'s record lacked files Phase 1 writes outside the
Blast Radius text: fixed (the registers, VO rows, campaign folder and baseline report added, plus a diff
check against the split commit).
