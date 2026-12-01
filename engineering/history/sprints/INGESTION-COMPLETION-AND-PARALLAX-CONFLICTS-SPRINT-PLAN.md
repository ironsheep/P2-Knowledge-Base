# Ingestion completion and Parallax-document conflicts — sprint plan
Closed: 2026-12-01 - audit: engineering/history/sprints/2026-12-01-INGESTION-COMPLETION-AND-PARALLAX-CONFLICTS-CLOSEOUT.md

**Opened:** 2026-11-25 · **Head:** ingestion (`active_element` at start: `yaml:p2kb`, held) ·
**Status:** STARTED 2026-11-25 (`sprint-start` record in § Sprint start, below §2); Planning Gate met
2026-11-25 (three audit rounds)

## Why now

Small pieces of ingestion work have been left unfinished, and the ledger that reports them overstates
what is done: `audit-ingestion-row-artifacts.py` reports **33 WARN** on dashboard rows, 25 of them
on formal rows (§12). Among them are 11 formal cross-source passes marked ✅ with no artifact behind
them (§10 lists them), and percentages marked "(stated)" that nobody measured. Before the November agent documents are studied, and before the YAML Phase 2 re-cut
draws on any of this, Stephen wants (1) the formal Parallax documents fully ingested, (2) the ledger
stating only what the files prove, and (3) **the exact list of places where the official Parallax
documents conflict**, in front of us, in one register.

## Scope (confirmed by Stephen, 2026-11-25)

**In.**
1. Finish ingestion of the **formal Parallax documents** (§3–§7).
2. File every known bench-versus-document conflict that has no source-errata row (§9).
3. A pairwise conflict sweep across the formal set, with every hit in `SOURCE-ERRATA.md` and a summary
   at the register's head grouped by kind (§10, §11).
4. Bring the ledger up to date: the dashboard, `AUTHORITATIVE-SOURCES.md`, `DOCUMENT-LINEAGE.md`,
   `KNOWLEDGE-GAPS.md`, including the 33 row-artifact warnings (§12).
5. Apply the 2026-11-25 designer-trust ruling across the records, and audit where designer content
   reached the KB or the manuals (§8).
6. The ingestion-affecting punch-list items: **F-332** (`CONFIRMED`,
   `engineering/operations/P2KB-CORRECTION-FINDINGS.md:1169`; footnote fusion in the Hardware
   Manual's capture) and **F-341** (`PENDING-VALIDATION`, `:1213`; the moves its entry lists) — §7.5. Punch-list scope is items that
   affect ingestion, nothing else (Stephen, 2026-11-25).
7. **Every open knowledge gap and expert question researched against the formal set, one by one**
   (§15). Stephen, 2026-11-25: *"yes B"*, to the option *"also research each gap against the formal
   set directly, gap by gap, beyond what the sweep happens to cover"*.
8. **Every related record is current at the sprint's end** — the closing condition, checked by §14
   (Stephen, 2026-11-25: *"the sprint should include making sure all of our related record keeping is
   up to date by the end of the sprint"*).

**Out, by ruling.** Each is recorded on the dashboard so it does not resurface (§12). Stephen's words,
2026-11-25:
- *"P2 Spin Manual Draft 20240607.docx to be ignored, fmJonnyMac/elte_spin_programming_standards.pdf to
  be ignored, and p2docs-github-io to be ignored... dbg-display-theory used for manual work, not
  ingestion. pnut-ts-pasm-ref not official doc so ignored, p2-debug-techniques ignored — i'm talking
  ingesion of formal parallax docs only."*
- `iron-sheep-compiler`: *"what is meant by iron-sheep-compiler? you have pnut-ts which is our
  compiler"*. The folder is one pnut-ts condition-code note, not a Parallax document, so it falls
  under "formal parallax docs only".
- `chip-gracey-clarifications`: *"chips clarifications are only hints that we would need to prove"*
  (§8).
- `flash-loader`: *"The flash loader changes potentially with each compiler release, so I wouldn't
  count it, and it's probably not useful to count it anyway."*
- `p2-qa-spreadsheet`: *"that's probably hints more than real information. Let's just leave it
  classified as it is."* It stays 🟢. It is not formal, so it gets no cross-source pass and is not in
  the sweep. Only its `AUTHORITATIVE-SOURCES` row is corrected: *"You're right to split those two out"*
  (§12).
- `smart-pins` (2022 PDF) and `smart-pins-titus` (rev 5): *"yes A"*, to the option *"Both stay outside
  the formal set and keep their current tiers; the sprint only settles which edition is which in
  DOCUMENT-LINEAGE and makes the two AUTHORITATIVE-SOURCES lines agree"* (§12).
- `ROM_Booter.lst`: the 2018 FPGA build. It is lineage only, by the ROM ruling, which covers the ROM
  in the silicon (§3).
- Any edit under `deliverables/ai/P2/` (Stephen's YAML hold, 2026-11-10). Anything this sprint finds
  wrong in served YAML goes to `P2KB-CORRECTION-FINDINGS.md`.
- Any manual or app-note edit (documentation work postponed, 2026-10-15). Findings are recorded
  (§8).
- The study of the agent documents in `external-inputs/from-Chip/`: a separate **study** after this
  sprint closes, covering whatever the folder holds on the day it starts (Stephen, 2026-11-25).

## Standing rulings (quoted, dated)

- **Trust.** *"Only document revisions of the Parallax official documentation carry the trust that we
  need"*; Chip's clarifications *"are only hints that we would need to prove"* — Stephen, 2026-11-25,
  applied in full (option A) after its scope was laid out. Recorded:
  `.claude/doctrine-overlay.md`, *Only a revision of a Parallax official document carries documentary
  trust*. It supersedes, for the designer, the 2026-10-01 "framed as approximate" outcome.
- **Stephen's boards.** *"info that i provide about my boards is ground truth quality"* — 2026-11-25,
  re-affirming admission route 2 (2026-10-10). "Designer" in `AUTHORITATIVE-SOURCES.md` :486, :515, :550–556 (and `README.md:74`)
  means Stephen and is **not** touched by §8.
- **Agent output.** Indicators only, never evidence — 2026-11-13 (overlay, *An input is ranked by who
  produced it*).
- **Empirical outranks documentary for what the chip does; only documents speak for what Parallax
  specifies** — 2026-11-09 (`AUTHORITATIVE-SOURCES.md` Part 1, adopted as current position).
- **Never edit an ingested document; an ingestion run owns the data it produces** — overlay, *The chain
  runs one way*. Every change to `sources/` here is made by an `ingest-source` pass with its full
  record, never by hand.
- **Figures.** *"You have better tools now … If you still can't read them, then we do it by eye … I
  want you to make your own pass first before I have to look at anything"* — 2026-11-25 (§7.3).
- **ROM.** *"The ROM listings are fixed in time, as the ROM is in the silicon"* — 2026-11-25 (§3).
- **CSV.** *"The instruction CSV is a trusted source"* — 2026-11-25 (§12, its own 🏆 row).
- **Row-artifact warnings.** Q1 = A: the sweep supplies the missing cross-source records; "(stated)"
  percentages become measured figures or pass lists — 2026-11-25 (§12).
- **Commits.** A commit holds one silo, enforced by the `pre-commit` hook; YAML is not touched here.
  `.claude/` is git-ignored, so the skill and overlay edits in §8/§13 are not commits.
- **Which files may be edited by hand.** Anything under `engineering/ingestion/sources/` or
  `engineering/ingestion/external-inputs/` is an ingested document or our extraction of one, whatever
  its name. That includes `SUPERSEDED-*.md` notes, `INGEST.md` records, folder READMEs and
  `external-inputs/p2/README.md`. Those change **only** through an `ingest-source` pass carrying its
  full record (overlay, *An ingestion run owns the data it produces*). The registers, the dashboard,
  `AUTHORITATIVE-SOURCES.md`, `DOCUMENT-LINEAGE.md`, `KNOWLEDGE-GAPS.md`, `SOURCE-ERRATA.md`,
  `central-analysis/`, the methodology and work-mode documents, `DRAFTS/` and the skills are
  maintained records, edited directly (overlay, *What is maintained, not frozen*).
- **Retiring a superseded document:** one decision per document (keep-live, merge, archive or
  delete), carry-across first, then archive. Our working scaffolding goes to a git-ignored
  `archive/`; anything with look-back value goes to a tracked `archived/` (memory
  `feedback_archive_retired_docs_locally`, 2026-11-04).

## The formal set (the sweep's universe)

Measured 2026-11-25 by survey of `sources/` (agent report, re-verified for the load-bearing rows):

| Source | Edition |
|---|---|
| silicon-doc | P2 Documentation v35 (Rev B/C), 2021-05-18 export |
| spin2-v55 | Spin2 Documentation v55 |
| p2-hardware-manual | Hardware Manual 2022-11-01 |
| p2-datasheet | P2X8C4M64P Datasheet 2022-11-01 |
| p2-spec-sheet | Spec Sheet 2021-10-13 |
| pasm2-manual | PASM2 Manual 2022-11-01 (preliminary; ⚠️ Draft/Partial) |
| p2-instructions-csv | P2 Instructions v35 Rev B/C sheet |
| rom-booter | `rom_booter_v33_01j.lst` (silicon ROM) |
| board and add-on guides | p2-eval-board #64000 · edge-standard-module · edge-32mb-module · edge-module-breadboard · edge-breakout-board · edge-mini-breakout · p2-eval-add-on-boards #64006 · hyperRam-n-hyperFlash #64004-ES · p2-click-adapter #64008 · p2-wx-adapter #64007 · parallax-wx-wifi #32420 · p2-universal-motor-driver #64010 · p2-microSD-addon #64009 · P2-RTC-Add-on #64013 · P2-HD-Audio-Add-on #64014 · propplug-rev-e #32201 |

Companion third-party datasheets (AK5704, PCF8523) are own-chip facts only (route 3) and join the
sweep only on their own chip's facts. `p2-hub75-adapter` is Stephen's board (route 2) and joins on the
same terms as a board guide.

---

## 1. Order and dispatch

Order: §2 → **§7.5** → §3–§7 (per-source completion, independent of each other) → §8 → §9 →
**§11 → §10 → §15** → §12 → §13 → §14. §7.5's F-332 repair (`CONFIRMED`,
`P2KB-CORRECTION-FINDINGS.md:1169`) runs first because §3's boot
cross-source reads the Hardware Manual's boot-pattern header (`p2-hardware-manual-text.txt:272`),
one of the fused instances §7.5 repairs. §7.3 follows it too, because it reads Table 18, and Table 18
carries the same footnote fusion on words: its header cells `Pin Output1` and `OE2`, and
`ADC, Pin 1x 3`, with footnotes 1–3 printed below the table (`complete-tables-reference.md:187-197`;
§7.5's fifth revision). Since §7.5's 2026-11-27 revision, its re-extraction also covers the PASM2
Manual. That capture is read by §5's CSV reconciliation and by §10's timing topic, so both also
follow §7.5. The order is unchanged.

*Revision 2026-11-25 (cause 2, research incomplete):* §7.5 moved ahead of §3. The sweep prototype had
already found the :272 fusion in the boot header (§7.5), but §1 ordered §7.5 ahead of §7.3 only. The
gap was found by the `plan-to-tasks` set audit, check 5. The fix moved the §7.5 task ahead of «#487»
(it was «#494» then; it has since been superseded four times for other reasons, and is now «#519»),
and added the reason to «#487»'s body. Both were changed in place, not superseded. «#487» is still
that original task, edited since. That is the route the skill's own audit
brief gives for a finding raised before the set is handed back. The brief is
`~/.claude/skills/plan-to-tasks/references/set-audit-brief.md`, the file §8 points at; it says the
finding is *"fixed (the `todo_update`, tag change or re-sequence)"*, followed by a re-audit.
Superseding under `plan-to-tasks` §6 applies when a set that is already live is re-tasked.

*Settled 2026-11-27 (record only; no task depends on it). Not a revision under `sprint-plan` §6: it
changes no deliverable, verify criterion, order or scope, so it carries no cause code.* The reading
holds. Until Stephen gives
the go, the set is not live. A set-audit finding is fixed in place with `todo_update`, and a
material change also gets a dated revision line in the plan section it changes. `plan-to-tasks` §6
supersede-and-regenerate applies once the set is live. The nine supersedes made on 2026-11-25 were
stricter than this and stand as recorded. The round-9 fold of 2026-11-27 fixes in place. This was
not put to Stephen. It is a reading of the skill's own text, and his instruction the same day was
*"ask me only questions where you really need my opinion"*.
- §15 runs after §10, so each gap is researched against finished captures, with the sweep's topic
  matrix in hand.
- §9 runs first so the register has no known gaps when the classification starts.
- §11 classifies every entry by kind **before** the sweep, because §10's negative control is §11's
  kind-(ii) list. It is then refreshed with the sweep's new entries.
- §10 needs every source in §3–§7 complete, because the sweep compares finished captures.
- §12 and §14 close last, over everything.

Dispatch: §3–§7 are independent per source and may be dispatched to fresh agents, one source each, in
stage-only form (`ingest-conductor` / `ingest-wrap-reduce` own a parallel wave and its single-writer
merge). The arbiter re-runs every gate the agent reports.

## 2. Entry state

The preview, measured 2026-11-25:
- `audit-extraction-digit-density.py --all` → `CLEAN 68 artifact(s)`, exit 0.
- `audit-ingestion-row-artifacts.py` → `CRITICAL 0 · WARN 33 · INFO 1`.
- `audit-register-hygiene.py --quiet` on `SOURCE-ERRATA.md` and `KNOWLEDGE-GAPS.md` → CLEAN, exit 0.
- `audit-kb-pending.py --session` → KB v1.26.0, 0 uncommitted under `deliverables/ai/P2/`, 81 open
  register entries naming the KB (the held v1.26.1 batch). No YAML work here, so nothing joins that
  batch, but §8–§10 may add entries to it.
- Tree: untracked by design — `engineering/analysis/2026-11-13-agent-findings-triage/`,
  `external-inputs/fmAgent-NO-COMMIT/`, the `from-Chip/` inputs. Not touched by this sprint.

`sprint-start` re-runs these on the tree the sprint starts from; that run is the recorded baseline.

## Sprint start — 2026-11-25

**Build number.** None. This is an ingestion sprint, and the ingestion head has no version and no
release notes (`skill-conventions.md` `BUILD_VERSION_LOCATION`: *N/A for ingestion*;
`HEAD-DISPATCH-DRAFT.md`, *INGESTION is the odd head*). The plan's progress is shown by the gates and
the dashboard, and §14 is the exit condition.

**Working tree.** Audited live with `git status --short`: no tracked file is modified. Six paths are
untracked:
- This plan is committed as the sprint's foundation, in a planning-silo commit of its own.
- The other five are by-design inputs that this sprint does not touch (§2):
  `engineering/analysis/2026-11-13-agent-findings-triage/`, `external-inputs/fmAgent-NO-COMMIT/`, and
  the three `external-inputs/from-Chip/` inputs (`Editor_compiler_simulator.eml`,
  `p2kb-findings-2026-11.yaml`, `p2kb-findings-2026-11/`).

They stay untracked for the post-sprint study.

**Tracking readiness (entry).**
- The snapshot is `tasks/backups/project_dump_20261125_162027.json`.
- 19 completed tasks were archived to `tasks/archives/archive_20261125_162034.md`.
- 3 stranded breadcrumbs for closed tasks were deleted (`task_#473_state`, `task_#477_state`,
  `task_#477_compiler_check`). Context now holds 75 keys. `MEMORY.md` is 94 lines.
- **Re-done in full the same day, after Stephen's correction** (*"please let's not shorten anything"*).
  The first pass had judged the memories by date and left the old context keys undecided.
  - All 13 feedback memories were read whole. None is a misfiled principle whose every line has
    another home: each carries facts or procedure that live nowhere else, so none is retired. Two
    contradicted later rulings and were corrected in place, after a preserved copy was saved:
    - `feedback_no_unsourced_claims` cited "named Chip Gracey clarification" as a source. It is now a
      hint, per the 2026-11-25 ruling.
    - `feedback_hardware_verification_…` prescribed "real P2 silicon". It now reads "run on the P2
      hardware", per the 2026-09-26 qualifier ruling.
  - The five context keys older than 50 days were read whole. Each is kept, because none has a newer
    snapshot of its own stream:
    - `checkpoint_donna_parked`: a parked element.
    - `resume_hdl_study_intake`: paused by Stephen, *"do not want to lose any of our reasoning"*.
    - `resume_ingestion_priorities_2026-09-10`: holds non-formal TAQOZ items, outside this sprint's
      scope.
    - `resume_gate_runner_program`: partly stale, since the row-artifact gate it calls unbuilt now
      exists.
    - `resume_p2_errata_v020`: partly stale, since the errata publication path has changed.
    The two stale ones are recorded here, not rewritten.
  - `audit-register-hygiene.py` on `P2KB-CORRECTION-FINDINGS.md` reads CLEAN. The first pass had not
    run it.
  - The allocator comments in `skill-conventions.md` read "at F-294" and "at EF-065". They now point
    at each register's own head line.
- Six tasks are left over from earlier work, and none of them belongs to this sprint:
  - «#441» is manual-release tooling, declined visibly in the Planning Gate.
  - «#432» and «#431» are suspended by Stephen (2026-10-15).
  - «#435», «#436» and «#437» are held under the YAML hold (2026-11-10).
  - Each stays as it is. That follows his rulings: punch-list scope is ingestion only, and YAML is held.
- Task shape, measured over the 6 live tasks:
  - first line 60 characters or fewer: 0/6
  - single tag: 0/3 of the tagged tasks
  - an `attention:` line: 3/6
  - priority set but no `priority:` line: 6/6
  - dependencies: 0
  - no `seq` collision within a priority.
  All six predate this sprint. The task set this sprint generates is shaped at creation (`plan-to-tasks` §2).
- Verdict: **ready**.

**Entry baseline (ingestion head; the measure is the plan's §2 gate set).** Re-run 2026-11-25 on the
tree this plan is committed to. It matches the §2 preview exactly:
- `audit-extraction-digit-density.py --all`: `CLEAN 68 artifact(s)`, exit 0. This is a total-loss
  floor only, not a completeness certificate (the instrument's own words).
- `audit-ingestion-row-artifacts.py`: `CRITICAL 0 · WARN 33 · INFO 1 · not checked 0`, exit 0
  (advisory). The 33 WARN are §12's subject. They are not an entry defect.
- `audit-register-hygiene.py --quiet`: CLEAN on `SOURCE-ERRATA.md` and on `KNOWLEDGE-GAPS.md`.
- `audit-kb-pending.py --session`: KB v1.26.0. Nothing under `deliverables/ai/P2/` is uncommitted,
  and no commit has touched it since the tag. There are 81 open register entries, all in the held
  v1.26.1 batch.
- YAML regression floor (not touched by this sprint):
  - `verify-yaml-format.py`: 1142 parsed, 0 failed, 0 warnings. That reconciles with
    `find deliverables/ai/P2 -name '*.yaml' | wc -l` = 1142.
  - `validate-crossref-keys.py`: 4890 checked, 100.0% resolved, 0 warnings.
- `audit-guide-conformance.py --inventory`: PASS over 49 files. This is a re-run. The newest commit
  is 2026-11-13, which is earlier than the plan's 2026-11-25 run, so no new findings were possible.

There are no failure groups, so no fix decision is owed. A green gate set proves capture and
register shape. It does not prove that any captured fact is correct: that is what §10 and §15
are for.

**Punch list.** `P2KB-CORRECTION-FINDINGS.md` and the ingestion registers were re-read. No commit has
landed since the Planning Gate's punch-list pass (newest commit 2026-11-13), so no item exists that
the gate's aspect-3 dispositions do not already cover. The YAML-side entries (the v1.26.1 batch, which
includes F-716, F-717 and F-718, each `CONFIRMED`, `P2KB-CORRECTION-FINDINGS.md:240`, `:247`,
`:254`) are outside scope by Stephen's ruling, *"we're only dealing with things that
affect … ingestion, nothing else"*, and by the YAML hold.

## 3. ROM booter — the silicon listing

**Why.** The ROM is fixed in the silicon, so its listing is a fixed formal record. The dashboard row
(`README.md:109`, "~40%, no audit / cross-source") predates the 2026-09-10 derived files.

**Starting point.** `sources/rom-booter/`: `rom_booter_v33_01j.lst` (silicon, `ver = "G"`),
`ROM_Booter.lst` (FPGA, `ver = "A"`; F-421, `RESOLVED`,
`correction-sweeps/2026-10-11-mcp-validation-P2KB-CORRECTION-FINDINGS-archive.md:818`), and the 2026-09-10 derived files (`rom-facility-map.md`,
`rom-monitor-command-grammar.md`, `taqoz-rom-dictionary.md`, `romdict-data.json`). They all cite
`v33_01j`; `ROM_Booter.lst` is named only as a warning (measured 2026-11-25 by grep). The listing
already serves as evidence in E-005 (`RESOLVED`, `SOURCE-ERRATA.md:215`), E-014 (`CONFIRMED`,
`:514`), E-029 (`CONFIRMED`, `:877`) and G-026 (`ANSWERED 2026-08-26`, `KNOWLEDGE-GAPS.md:54`).
`rom-booter-narrative.txt` lists facilities (math tables, character font, recovery mode), and F-403
(`RESOLVED`, `correction-sweeps/2026-10-05-register-reconciliation-P2KB-CORRECTION-FINDINGS-archive.md:1258`)
bears on them. Its verdict is read there, not restated here.

**Target.**
- `rom-booter-complete-extraction-audit.md`, the audit of record, scoped to `v33_01j`.
- The FPGA-versus-silicon comparison recorded in that audit and in `DOCUMENT-LINEAGE.md`. Measured
  2026-11-25 by `diff -w` over the source columns with CR stripped: 126 hunks, 188/248 lines. It covers
  the SD booter rework (pull-up test by drive/float/test, `_SDcard_Init0/1`, `_releaseDO`, the
  timeout fix, named fail exits), Monitor V1.0 → V1.3 (download `-` → `:`; list `addr - [addr] [L]`),
  the TAQOZ edits and the 20 MHz constants. The comparison is re-run in the task, not copied from here.
- The narrative is classed as a lead, not a record: each facility it names is either found in
  `v33_01j` (with a line) or listed as absent.
- A cross-source pass of the listing's boot behaviour against the boot sections of the Silicon Doc and
  the Hardware Manual. Conflicts go to §9/§10's register path.
- The digit-density gate run on the listing and recorded.

**Verify.** *Normal:* every boot-path claim in the audit carries a `v33_01j` line. *Edge:* a facility
the narrative names and the listing lacks is reported as absent, not silently dropped. *Error:* a claim
that can be sourced only to `ROM_Booter.lst` is a finding (FPGA ≠ silicon), never a fact.

## 4. Spin2 v55 — complete the remaining passes

**Starting point.** `sources/spin2-v55/` (survey 2026-11-25): text, audit, operator reference,
interpreter delta analysis, 169 code files, 24 images with a thin catalog. No digit-density result is
recorded. The DOCX run-join defect (`spin2-v55-complete-extraction-audit.md:68–95`) was found by
reading one value and was never swept. No per-example compile record exists. `comments.xml` was never
checked. Cross-source is ⏳ (`README.md:26`).

**Target.**
- The gate run and recorded.
- A run-join sweep over the whole extraction. Each hit is a finding against our extraction, fixed
  by an `ingest-source` re-extraction beside the old one, never by hand.
- A per-example compile record (169 blocks) by `pnut-ts`, with every non-compiling block classed
  (fragment / needs harness / defect).
- The image catalog repaired to the catalog standard (caption, consumer).
- The harvest of the DOCX review comments: `word/comments.xml` is present (30,074 B, `unzip -l`,
  2026-11-25). Each comment is routed as the Silicon Doc's 27 were. A comment by Chip Gracey is a
  hint (§8).
- The cross-source pass, which §10 supplies for the fact types `ingest-source` §4 assigns to Spin2.

*Revision 2026-11-25 (cause 2, research incomplete):* the run-join sweep gets a negative control.
It must rediscover the one run-join instance already recorded at
`spin2-v55-complete-extraction-audit.md:68-95`, or it is not trusted (D2: an instrument shown only
healthy input is not verified). Found while adding the register citations in the `sprint-start`
re-do. The run-join half of §4 («#488») is superseded and regenerated.

*Revision 2026-11-27 (cause 2, research incomplete):* the re-extraction driver and the sweep tool are
named. `spin2-v55-text.txt` was first produced 2026-06-10 (`86dfcdd2`; renamed in `b122530e`). Its walker put a separator at run
boundaries inside a cell (`spin2-v55-complete-extraction-audit.md:93-95`).
`engineering/tools/extraction/docx_walk.py` joins runs with no separator (`text_of`, :17-27). After
the §7.5 change it writes the plain-text capture form (`--text-out`) and marks superscripts. It is the driver for the
re-extraction, which lands beside the old capture under §7.5's naming and supersession note. The sweep
is a kept tool, `engineering/tools/validation/audit-docx-run-join.py`. It takes a DOCX and a capture.
For every run boundary inside a paragraph or cell where the capture shows a separator the DOCX does
not hold, it reports the token, its location and its before/after. It prints the runs and paragraphs
it examined. Its control is the old capture's `01_1 1` ×2. On the new capture it must find 0.
Folded from the round-9 set audit, under Stephen's 2026-11-27 ruling on scripts. «#513» is fixed in
place (§1).

*Revision 2026-11-27 (cause 2, research incomplete; round-12 set audit):* three additions to §4.
- **Parity, as in §7.5, adapted to a capture of a different form.** The old `spin2-v55-text.txt`
  carries HTML entities (184 lines with `&lt;` or `&amp;`) and tab-led table rows, so a plain `diff`
  against the new file would differ everywhere. The run-join tool therefore also writes a token
  stream (`--tokens <path>`): word tokens, with entities decoded and whitespace collapsed. The
  arbiter diffs the old file's stream against the new file's. The only differences allowed are the
  listed run-join repairs and superscript marks. Any other difference is read at the DOCX.
- **The gate on both captures.** The digit-density gate is run on the old v55 artifacts as well as
  the new one, because §4's starting point is that no result was ever recorded.
- **The broken pointer.** The audit's *"See F-378"* (`spin2-v55-complete-extraction-audit.md:90`)
  points at F-378 (`RESOLVED`,
  `correction-sweeps/2026-10-05-register-reconciliation-P2KB-CORRECTION-FINDINGS-archive.md:2045`),
  which is about the `_CLKFREQ` range. The entry that records the `%01_11` decision is found and
  cited, or recorded as absent. The new audit of record carries the corrected pointer.

«#513» is fixed in place (§1).

**Verify.** *Normal:* compile counts are derived from the record, not prose; every comment in
`comments.xml` has a routing line, with the count matching the file's `w:comment` count. *Edge:* a
fragment is classed, not counted as a failure. *Error:* a run-join hit that changes a value the KB
serves goes to the corrections register.

*Revision 2026-11-27 (cause 3, a premise unmeasured; round-13 set audit):* the compile record's
reconciliation basis. A text capture carries no code-block marks, so "the capture's block count"
cannot be derived from it. The 169 files are the blocks of three or more lines among the DOCX's 952
monospace blocks (`spin2-v55-complete-extraction-audit.md:16`). So the compile tool takes
`--from-docx <docx>`. It parses `word/document.xml` itself, every `w:p` including those inside table
cells (`w:tc`). It re-derives the runs of three or more consecutive monospace paragraphs, with the
monospace test that `docx_walk.py`'s `is_monospace` applies (:39), and compares each run with its
file. `walk()` alone is not enough, because it flags only body paragraphs; `walk_table` (:50-76)
yields cell text with no flag. Changing `walk()` would break §7.5's digest guard. Cell-hosted blocks
are expected: `assets/code-20260610/ex-126.spin2` is the text of a table row
(`spin2-v55-text.txt:1144`), and it is the named positive case. A block with no file, or a file that
differs from its block, is a finding. *(Method corrected by the round-14 set audit.)* «#489» is
fixed in place (§1).

## 5. Instruction CSV — row-level reconciliation

**Starting point.** `sources/p2-instructions-csv/` (515 lines). Its audit (2025-08-14) checked counts
and categories only. E-026 (`CONFIRMED`, `SOURCE-ERRATA.md:799`) and E-027 (`CONFIRMED`, `:827`)
already use it as a witness.

**Target.** A row-level reconciliation of encoding, operand forms and flag columns against the Silicon
Doc's line-addressable `EEEE` rows and the PASM2 Manual's instruction tables. The gate is run. Every
disagreement goes to the §10 register path.

**Verify.** *Normal:* every CSV row is matched or listed unmatched. *Edge:* an alias row (two
mnemonics, one encoding) is matched once, not reported as a conflict. *Error:* a CSV-only instruction
is listed, not dropped. *Control:* the reconciliation must reproduce E-026 (`CONFIRMED`,
`SOURCE-ERRATA.md:799`) and E-027 (`CONFIRMED`, `:827`) as disagreements.

*Revision 2026-11-25 (cause 2, research incomplete):* the control above is added. It is a negative
case drawn from real material, which D2 requires before the instrument's clean rows are trusted.
Found in the `sprint-start` re-do. «#490» is superseded and regenerated.

## 6. Spec sheet — capture and images

**Starting point.** `sources/p2-spec-sheet/` holds a narrative, an audit and a style analysis — no raw
text and no primary. The PDF (1 page, ©10/13/2021) is only at
`external-inputs/archive/P2X8C4M64P_Propeller-2-Spec-Sheet_20211013.pdf`. `pdfimages -list` shows 2
images. A 2025 joint cross-source file exists (`central-analysis/marketing-docs-cross-source-qa.md`).

**Target.** All of this is one `ingest-source` pass with its full record, because every file lands
in `sources/` (§ Standing rulings). Copy the primary into the source folder (copy, not move; like
every PDF here it is untracked under `.gitignore:117`). Produce the raw text (`pdftotext -layout`), catalog both images,
run the gate, and write the audit of record. Cross-source comes from §10.

**Verify.** *Normal:* every numeric claim in the text is checked against the datasheet. *Edge:* a
marketing rounding of a datasheet figure is recorded as such, not as a conflict. *Error:* a figure the
datasheet contradicts goes to §10.

## 7. Leftovers on finished documents

### 7.1 Silicon Doc legacy files
The reconciliation table (`silicon-doc-complete-extraction-audit.md:98–107`) covers 6 legacy files.
Not covered: `silicon-doc-v35-comparative-analysis.md`, `-critical-findings.md`, `-walkthrough-audit.md`
(128 KB), `SILICON-DOC-V35-INTEGRATION-SUMMARY.md`, `silicon-extraction-audit.md`. Each claim in them
is checked against `silicon-doc-text.txt`, and anything they hold that the new capture lacks is found or
refuted. The over-statement in `SUPERSEDED-BY-2026-08-26-DOCX.md:55–63` is corrected by the same pass.

### 7.2 Datasheet
Its audit §9 (`p2-datasheet-complete-extraction-audit.md:304–310`) records three items:
- **Code pass.** The four code items are classed: the p.19 clock-switch sequence is compiled inside the
  smallest wrapper and the result recorded as a wrapper result; the monitor transcripts and TAQOZ
  one-liners are classed as non-compilable.
- **pp.36–46 against `pasm2-complete-instruction-tables.md`.** The `camelot` clocks column is
  reconciled row by row, with no second instruction reference produced.
- **p.49 package drawing.** It is read with the image tools (as §7.3).

### 7.3 Hardware Manual figures (image tools first)
The figures are in `assets/images-p2-hardware-manual-20260824/` at their DOCX-native resolution
(fig-01 1648×1652). No PDF of this manual is held.

The image-tools pass runs on all three residual groups: fig-01 (rotated pin labels), fig-21..33
(mode-bit prefixes) and fig-03/05–08 (flow art).
- **Methods:** crop per side, rotate 90°/270°, OCR by region, upscale, colour cleanup.
- **Cross-checks:** fig-01's pin order against the Silicon Doc's TQFP-100 drawing (G-021,
  `ANSWERED 2026-08-26`, `KNOWLEDGE-GAPS.md:49`); fig-21..33
  against Table 18.
- **Result:** each figure is recorded READ (with the method) or NOT READ (with what was tried).

Only the NOT READ list, with its renders, goes to Stephen. Titus figure labels stay WON'T-DO (2026-06-22
decision). A reading is accepted only when it agrees with an independent document; a reading with no
second witness is recorded as unconfirmed.

### 7.4 Edge Mini Breakout
**What is on disk** (`ls`, 2026-11-25): the PDF (`pdfinfo` → 10 pages); a narrative;
`edge-mini-breakout-complete-extraction-audit.md`, which claims *"100% (Complete systematic
extraction)"* (:9, :172) with no raw text and no image catalog behind it; and a 2025
`edge-mini-breakout-cross-source-analysis.md`.

`pdfimages -list` shows 12 distinct image sizes, after excluding smask rows. The survey counted 13
distinct objects. The task re-counts by object and records the number.

**Work:**
- Produce the raw text and run the gate.
- Cut the ruled tables with `camelot lattice`.
- Catalog and read every image. The dimension and pin figures on pp.7–10 are the high-value ones.
- **Supersede the 2025 audit** with an audit of record that states what was measured. Its "100%" is
  retired, not edited. The cross-source file is decided in §12's retirement pass.

### 7.5 Punch-list items: F-332 and F-341
- **F-332** (`P2KB-CORRECTION-FINDINGS.md:1169`, CONFIRMED). As revised below, the repair is the
  one the entry proposes (:1197-1201). It is an `ingest-source` re-extraction beside the old capture
  that carries the datasheet artifact's R1/R2 reconciliation into the Hardware Manual's artifact
  beside Table 25, with the supersession recorded.
  - **It runs before §3 and §7.3**, which read captures it repairs: §3 reads the boot header, §7.3
    reads Table 18.
  - **It is a class, not one table.** The detector looks for a footnote digit fused onto a value, a
    pin number or a word. The known instances are its control: F-332's values (Table 25),
    `p2-hardware-manual-text.txt:272` (`P611 | P601 | P591`), Table 9's `INA`/`INB` (the datasheet's
    R8), and Table 18's `Output1`, `OE2` and `1x 3`. Every instance is repaired in the same
    re-extraction.
- **F-341** (`:1213`, PENDING-VALIDATION): validate the moves its entry lists, and that no live
  reference points at the old paths; then close it under the register's own lifecycle. This bullet
  is as revised below. The plan first said "the six files … no reference".

*Revision 2026-11-25 (cause 2, research incomplete):* §7.5's fusion search gets two verify cases. Both
have been in «#494» since it was generated, but this section never stated them; the fourth set
audit (check 7) found the gap.
- *Control:* the search must find both known instances, the F-332 table and `:272`. All ten values
  F-332 counts must be among the instances repaired.
- *Edge:* a value that really is six digits wide (its field is wider) is not "repaired", and its
  field width is cited.

*Revision 2026-11-25 (cause 3, a premise unmeasured):* F-341's close condition is "no **live**
reference points at the old paths". The entry itself (`P2KB-CORRECTION-FINDINGS.md:1221`) excludes
dated history files (sprint plans, the 2026-08-26 and 2026-10-08 analyses, the correction-sweep
archives, `P2KB-EVIDENCE-TRUST-SPRINT-PLAN.md`), which name the old paths and are not edited. So "no
reference" anywhere could never be met. The register writes for F-332 and F-341 are the arbiter's.
Found by the fifth set audit. «#494» is superseded and regenerated as «#516».

*Revision 2026-11-25 (cause 3, a premise unmeasured):* "six files moved by `ef00bc86` and
`0cf01e91`" is wrong as a list.
- `git show --name-status -M` shows that `ef00bc86` moved the six (`p2-addon-board-circuit-knowledge.md`,
  `p2-board-addon-compatibility-matrix.md`, `p2-board-pin-mapping-knowledge.md`,
  `p2-board-power-analysis-matrix.md`, `p2-complete-signal-flow-matrix.md`,
  `p2-hardware-validation-checklist.md`).
- `0cf01e91` moved three other files of ours (`FINAL-CLEANUP-COMPLETE.md`,
  `CROSS-SOURCE-CONNECTION-TEMPLATE.md`, `quick-bytes-discovery-manifest.md`) and amended the F-341
  entry.

What F-341 validates is what its own entry lists, read whole. The task names both commits'
renames, so nothing is guessed. F-332's located instances (`complete-tables-reference.md:287-314`;
`p2-hardware-manual-text.txt:1030-1036, 1053, 1054, 1056`, per the entry at :1172-1174) are named as
the control's known set. Found by the sixth set audit. «#516» is superseded and regenerated as
«#517».

*Revision 2026-11-25 (cause 3, a premise unmeasured):* "reconciled against Table 18" is wrong.
- Table 18 (`complete-tables-reference.md:187`) is the `M[12:0]` pin-mode table and holds no
  `%SSSSS` value. The fused values are in Table 25 (:275, rows :287-313).
- F-332 prescribes the repair itself (`P2KB-CORRECTION-FINDINGS.md:1197-1201`): add the datasheet
  artifact's R1/R2 reconciliation (`sources/p2-datasheet/complete-tables-reference.md:49-50`)
  beside Table 25, with footnote 1 *"OUT signal overridden"*.
- The datasheet's R8 adds a third known instance of the class: the Hardware Manual's Table 9
  `INA`/`INB` superscripts.

So the repair is reconciled against Table 25's own footnote and the datasheet's R1/R2/R8, and the
detector's control set is the F-332 values, `:272`, and Table 9. §7.3's cross-check of fig-21..33
against Table 18 is right as it stands. Found by the seventh set audit. «#517» is superseded and
regenerated as «#518».

*Revision 2026-11-25 (cause 2, research incomplete):* the fourth revision was itself incomplete.
- It said Table 18 "holds no `%SSSSS` value". That is true, but Table 18 does carry the same footnote
  fusion on words: the header cells `Pin Output1` and `OE2`, and `ADC, Pin 1x 3`, with footnotes 1–3
  printed below it (`complete-tables-reference.md:187-197`).
- So the detector covers a footnote digit fused onto a word as well as onto a value or a pin number,
  and Table 18's instances join the control set.
- §7.3 does read a repaired table, so its dependency on §7.5 is real (§1, as corrected).

Found by the eighth set audit. «#518» is superseded and regenerated as «#519».

*Revision 2026-11-27 (cause 2, research incomplete):* the fusion has one mechanism, and it is
measurable. Every footnote marker in the Hardware Manual DOCX is a Word run with
`w:vertAlign w:val="superscript"`. There are **49 such runs**: `1` ×29, `2` ×8, `3` ×5, a space ×5,
`1 ` ×1 and `2 ` ×1 (counted over `word/document.xml`, 5,637 runs in all, 2026-11-27). A walker that
concatenates `w:t` runs with no regard to `w:vertAlign` lands every marker fused onto the text
before it. So:
- **The walker is kept; the scripts that called it are not.** `engineering/tools/extraction/docx_walk.py`
  (first committed 2026-08-26, `22b06587`) is a library: `walk()` (:78) yields the document in
  order, and its command line (:88-101) only prints four counts. The PASM2 Manual and Silicon Doc
  audits name it as their tooling (`pasm2-manual-complete-extraction-audit.md:6`;
  `silicon-doc-complete-extraction-audit.md:8`, `:50`). The scripts that called it and wrote those
  captures were never committed. The Hardware Manual capture (`ece5c74a`, 2026-08-24) predates the
  file, and its walker is not recorded. Its `text_of` (:17-27) joins runs with no regard to
  `w:vertAlign`. *(Corrected twice by set audits: round 10 found the CLI is counts-only, and round 11
  found the library use. The fold's first text called it the driver, and round 10's fix said it
  never was.)*
- **The repair makes the driver a kept tool.** `docx_walk.py` gains `--mark-superscript`, which
  emits a superscript run as `^{…}`. The mark is neutral, because a superscript is not always a
  footnote: the Silicon Doc's only one is an exponent, `n`. It also gains three output modes, one
  for each capture form on disk:
  - `--text-out <path>`: plain ordered text, like `p2-hardware-manual-text.txt` and
    `pasm2-manual-text.txt`
  - `--md-out <path>`: Markdown with headings and inline pipe tables, like
    `complete-pasm2-manual-reference.md`
  - `--tables-out <path>`: tables only, each under `## Table N — R rows × C cols`, like
    `complete-tables-reference.md` (53 tables)
- **What it must not change.** With the new flags off, `walk()` must yield the same items, so the
  recorded callers' results stand. A `--digest` flag prints a sha256 over the `walk()` items. It is
  added **alone, first**, and run on all four formal DOCX sources (the Hardware Manual, PASM2
  Manual, Silicon Doc and Spin2 v55). Only then are the other flags added, and the digest is run
  again with them off. Each pair must match. *(Ordering corrected by the round-13 set audit: the
  digest is part of the change, so a "before" run needs it to exist first.)* Its control: with
  `--mark-superscript` on, the Hardware Manual's digest must differ, because 49 runs change.
  `docx_walk.py`'s docstring gains its question, inputs, modes and that control, as every kept tool's
  does.
- **The PASM2 Manual defect is filed first.** The arbiter files it as a new F-entry before the
  re-extraction (the rules file §3: a correction is filed before its fix).
- **Every file that carries a fused token is accounted for,** not only the two captures. Each token
  the tool lists is searched for across `sources/p2-hardware-manual/` and `sources/pasm2-manual/`,
  both literally and in its JSON-escaped form: `extracted-instruction-tables.json` stores the en dash
  as `–`, so a literal search misses it (round-13 audit). Besides the old captures themselves,
  `extracted-instruction-tables.json`, `pasm2-manual-narrative.txt` and `updated-yamls/callb.yaml`
  already carry `5–122 / 14–322` (round-12 audit). The supersession note lists each such file as
  superseded by a named new file, or as *"carries fused values; do not read"*. A consumer reads only
  the files the note names as current.
- **One new file per old capture file.** Each lands **beside** its old file as
  `<old-stem>-<run date>.<ext>`. For the Hardware Manual those are the text and the tables file; for
  the PASM2 Manual, the text and the Markdown reference. The supersession is recorded in
  `sources/<src>/SUPERSEDED-BY-<run date>-REEXTRACTION.md`, which maps each old file to its new
  path, on the model of `sources/silicon-doc/SUPERSEDED-BY-2026-08-26-DOCX.md`. Every later task
  reads the files that note names. An anchor read from an old file (`:272`, Table 18 at `:187`) is
  re-located in its new file before it is cited. The R1/R2 reconciliation F-332 prescribes is
  carried beside Table 25 in the new tables file.
- **Parity, so a fix does not hide a loss.** A cell-collapse defect once passed every gate
  (`silicon-doc-complete-extraction-audit.md:50`). So each new file is compared with its old one
  after each whole `^{…}` token, digit included, is removed from the new file. The diff then shows
  each repair as the fused digit present only in the old file. The comparison is a `diff`, run by the arbiter, with the
  output handed over. The only differences allowed are the listed repairs and the header. Any other
  difference is a finding, read at the DOCX before either file is trusted. The digit-density gate
  runs on each new file.
- **The class reaches a second formal source.** The PASM2 Manual DOCX has **230** superscript runs
  (`1` ×209, `2` ×16, `3` ×2, `4` ×2, `, 2` ×1, over 25,163 runs). Its capture carries them fused.
  For example, `complete-pasm2-manual-reference.md:3870-3872` reads `Hub1 and PC` and
  `5–122 / 14–322` for `Hub¹ and PC` and `5–12² / 14–32²`. That is a timing value with a footnote
  digit appended, in the capture that §5's CSV reconciliation and §10's timing topic read. It is
  re-extracted in the same pass, before either reads it. A `grep -rE` over `deliverables/ai/P2/` for
  the fused timing forms found 0 (the comparison step only, 2026-11-27). The task re-runs it over
  every fused token the tool lists.
- The other two formal DOCX-primary sources are measured with the tool, and each count is recorded:
  the Silicon Doc (1 superscript run, the exponent `n`, against `silicon-doc-text.txt`) and Spin2 v55
  (0 runs). The Spin2 v55 re-extraction is §4's. Non-formal captures are outside Scope 1 and are not
  measured.
- **The detector is exact, and kept.** `engineering/tools/validation/audit-docx-superscript-fusion.py`
  takes a DOCX and one or more capture files, enumerates the superscript runs, and checks that each
  appears marked in the captures. It lists every run it finds unmarked, with its surrounding text.
  Its control is the old Hardware Manual capture, both files (`p2-hardware-manual-text.txt` and
  `complete-tables-reference.md`). There it must FAIL, and its list must include every known
  instance: F-332's values, `:272`, Table 9 and Table 18. On the new captures it must pass, 49 of 49
  marked, and 230 of 230 on the PASM2 Manual's. It is reusable on any DOCX-primary source.
- The field-width and footnote-match heuristics of the earlier revisions remain as a second witness
  over the old capture, for any fusion that did not come from a superscript run. Expected: none. They
  run as a single-use scratchpad script, the footnote heuristics script (Planning Gate 5).
  Their earlier verify cases still bind. A value that really is six digits wide is not "repaired",
  and its field width is cited. Nothing is closed by a "(stated)" mark.

Both tools are built under Stephen's ruling of 2026-11-27: *"Prefer scripts that are usable over
throwaway"* (overlay, *A script the work needs is written, not asked about*). Found while folding
the round-9 set audit. «#519» is fixed in place (§1).

### 7.6 The #64014 Rev A schematic — visual ingestion

*Added 2026-11-27 (cause 4, a known item left undispositioned).* G-014 had read *"Closable now: the
Parallax 64014 Rev A schematic is held but image-only, so it needs a visual ingestion pass"* since
2026-10-10 (`KNOWLEDGE-GAPS.md:42`). The Planning Gate's punch-list pass did not dispose of it. It
surfaced as open question 2 and was settled by the plan's own aim. *(Re-coded from 6 by the
round-10 set audit.)*
The sprint's aim is to finish ingesting the formal Parallax documents (Scope 1). G-014
(`KNOWLEDGE-GAPS.md:42`, PARTIAL) and Q-006 (`:98`, open) both name this sheet as the route that
closes the board-level CAD strap question. G-039 (`:67`, OPEN) points at G-014 for it. CLAUDE.md:
*"Bundle scope when discovered."*

**What is on disk** (measured 2026-11-27):
`sources/P2-HD-Audio-Add-on/NO-COMMIT/P2-HD-Audio-Add-on-Set-Downloads-26001/64014-RevA-P2-HD-Audio-Add-on-Set-Schematic-20220822.pdf`
(`.gitignore:306`, `NO-COMMIT/`).
- `pdfinfo`: 3 pages, A4 landscape, produced by "Microsoft: Print To PDF".
- `pdfimages -list`: 0 images. `pdftotext -layout`: 1,273 characters, the three title blocks only
  (64014 set, 64014A ADC, 64014D DAC; Rev A; "Last Update: 22 Aug 2022").
- `grep -ciE 'CAD|AK5704|SDA'` on that text: 0. The sheet is vector art with its text as curves,
  the same nature as the #64008 sheet (dashboard row, `README.md:73`).
- Each title block reads *"Copyright 2022 Parallax Incorporated. All Rights Reserved."*

**Target.** One `ingest-source` pass, recorded in the HD-Audio audit of record
(`P2-HD-Audio-Add-on-complete-extraction-audit.md`):
- Render each page with `pdftoppm` at 200 and 600 dpi into the `NO-COMMIT/` folder. The sheet
  carries no open licence, so the renders are not committed. Unlike #64008's CC BY-SA sheet, the
  reading cites each fact by sheet and grid zone.
- Read the nets with the image tools: crop by zone, upscale, OCR by region (the arbiter's
  operations; § Tasks, Dispatch).
- The negative control, as for #64008: with the text layer empty of net names, every reading comes
  from the render. A reading is accepted only where a second witness agrees. Witnesses are the board
  guide (`P2-HD-Audio-Add-on-text.txt`), the AK5704 datasheet reading (`ak5704-datasheet-reading.md`)
  for chip pins, or two independent renders of the same zone.
- Record, at least: the AK5704 CAD pin's net and level (the board strap that settles the I2C address,
  `$10` or `$11`); how SDTO2/TDMIN is wired to the header; the I2C pull-ups, if any, on the ADC
  board; and the header pin map of both boards against the guide.

**Verify.** *Normal:* each of the three sheets has a zone-indexed reading table. Every fact in it is
READ (method, witness) or NOT READ (what was tried). *Edge:* a net the render shows but no witness
confirms is recorded as unconfirmed, never as fact. *Error:* a reading that contradicts the board
guide is a finding for §10 (topic 14), not a correction to either. A reading that contradicts served
YAML (`hardware/addon-hd-audio.yaml`, in the comparison step only) is proposed for
`P2KB-CORRECTION-FINDINGS.md`. *Consumers:* §15's outcome lines for G-014, G-039 (its codec half)
and Q-006 cite this reading.

**Verify (7.1–7.5).** *Normal:* each residual named in an audit closes, or is re-stated with the
measured reason it cannot. *Edge:* a figure read by the tools but contradicted by a document is a
finding for §10, not a reading. *Error:* nothing is closed by a "(stated)" mark.

## 8. The designer-trust ruling, applied

**The instrument is the list.** `grep -rliE "chip.?gracey|designer|cgracey" engineering/ingestion
--include=*.md`, re-run at the task's start, gives the files to check. On 2026-11-25, outside
`sources/` and `external-inputs/`, it returned 47. They include 24 of the 54 files in the 2025-era
`central-analysis/` tree, the methodology and work-mode documents (`work-modes/document-ingestion-focused.md`,
`INGESTION-UPDATE-WORKFLOW.md`, `methodology/pasm2-instruction-clarification-methodology.md`, …), and
the P1 trust records (`P1-AUTHORITATIVE-SOURCES.md`, `P1-KNOWLEDGE-GAPS.md`). The rule is general, so
the P1 records follow it too.

Each hit gets one disposition:
- **grants trust** → edit it to the ruling
- **historical mention** → no change
- **a superseded document** → §12's retirement pass

"Designer" meaning Stephen is never touched. The lines already known:
- `AUTHORITATIVE-SOURCES.md`:
  - :25 — drop "or the chip's designer".
  - :492 — the 🏆 definition loses "chip designer".
  - :499–500 — remove the tiebreaker.
  - :505 — the Silicon Doc row names the document revision as the authority, not the person.
  - :509 — `chip-gracey-clarifications` becomes a hint.
  - Not touched: :486 (the HUB75 alias row, "from the designer's schematic"), :515, :550–556
    (Stephen's boards).
- Under `external-inputs/forum-threads/`, which are ingestion records and change through an
  `ingest-source` record (§ Standing rulings): `FORUM-THREAD-INGESTION-POLICY.md` §1 and its rules at
  :62, :71–72, :97–101; each thread's `INGEST.md` participant table; `forum-threads/README.md` rows. Chip's posts
  become hints and the CG-N findings are re-labelled hint findings. The README :86 attribution is
  corrected, because the Silicon Doc carries the SINC2 note (`silicon-doc-text.txt:1705`).
- `sources/chip-gracey-clarifications/README.md` and `INGESTION-PROCESS.md`, through `ingest-source`'s
  ownership of that folder's records (its "ABSOLUTE AUTHORITY" lines).
- `engineering/ingestion/README.md` :13, :25 (the E-015 narrative) and :28 (the row).
- `KNOWLEDGE-GAPS.md` :88, :93–103: Part B questions stay. An answer from the designer is recorded as a
  hint and its proof route (bench or document revision) is named. Q-009 (open, `:101`) is re-worded
  to rest on EF-073 and EF-074 (each `CONFIRMED`, `EF-INDEX.md:114`, `:115`).
- `SOURCE-ERRATA.md` E-015 (`CONFIRMED`; index row :101, entry :539–577): the omission is argued from the document's own text; the
  comment is a hint.
- `engineering/operations/P2KB-CORRECTION-FINDINGS.md:1000`: "bench or Chip Gracey" becomes "bench, or
  a Parallax revision".
- `DRAFTS/QUESTIONS-FOR-CHIP-GRACEY.md`: the 2026-07-16 answers are marked as hints.
- Skills (git-ignored, process fixes shipped with the work): `ingest-source` :378–385 (the matrix drops
  the clarifications), `document-audit` :299 ("keep, framed as approximate" becomes "hint, not served"
  for the designer), `ingest-wrap-reduce` :186 (wording).

**The provenance audit.**
- *Method* (prototyped 2026-11-25 on 11 atoms; 9 hit the YAML, all with a Parallax document twin):
  1. Seed distinctive atoms from the four clarification files and each forum `raw-capture.md`.
  2. Search `deliverables/ai/P2/` and the manual and app-note masters with `grep -F` (single-quoted
     atoms).
  3. For each hit, apply the citation test and the document-coverage test.
  4. Run a reverse pass over files that mention Chip, designer, cgracey or clarification.
- *First targets:* the `xbyte_engine.yaml` 2026-07-16 answers (:123–143, :177–201), the unprobed
  clarification items (ALTx in hub exec, INCMOD/DECMOD), and the forum figures.
- *Output:*
  - a provenance record, `central-analysis/DESIGNER-PROVENANCE-AUDIT.md`
  - every designer-only served claim filed to `P2KB-CORRECTION-FINDINGS.md`
  - every manual or app-note hit filed to that document's punch list

  Nothing is edited.

**Verify.** *Normal:* every listed line re-reads consistent with the ruling. *Edge:* "designer" meaning
Stephen is left intact; the negative control is grep showing :486/:515/:550–556 unchanged, and the
dashboard's p2-hub75-adapter row (`README.md:74`) unchanged. *Error:* a designer-only claim found in
served YAML is filed, not removed (YAML hold).

*Revision 2026-11-27 (cause 3, a premise unmeasured):* the Edge's control set assumed that Stephen's
"designer" lines were only `AUTHORITATIVE-SOURCES.md` :515 and :550–556. Two more are added:
- the dashboard row `README.md:74`, which reads *"by the board's designer (Stephen, Iron Sheep
  Productions)"* (round-9 set audit, check 6)
- the HUB75 alias row `AUTHORITATIVE-SOURCES.md:486`, *"from the designer's schematic"* (round-15 set
  audit)

`:91` ("a designer's forum estimate") is not Stephen's and stays in scope. «#497» is fixed in place
(§1). *(The Error clause above was split off by this revision's first insertion and is restored to
the Verify paragraph.)*

## 9. File the known bench-versus-document conflicts

**Starting point.** `SOURCE-ERRATA.md` next ID is E-040 (:6). Of E-001..E-039, only E-039 (`CONFIRMED`, `:1140`) is
document-versus-bench (survey classification, 2026-11-25).

**Target.** One erratum per conflict, in the register's existing entry form. Each cites every side in
each document's own terms.
- *Named* (status and line from `EF-INDEX.md`): EF-193/194 (`CONFIRMED`, :234-235; PAT flag),
  EF-195/196 (`CONFIRMED`, :236-237; XMT flag), EF-202/203 (`CONFIRMED`, :243-244; `$1F8..$1FF`
  block write), EF-157 (`CONFIRMED`, :198; REP, the document against itself), EF-249/250
  (`CONFIRMED`, :290-291; USB IN after DIRH), EF-198 (`NOT-OBSERVED`, :239; the general "+1
  unaligned" rule, beyond the footnote of E-036, `CONFIRMED`, `SOURCE-ERRATA.md:1059`), and the
  `WXPN` slip (a pure document slip, no EF).
- *Found by the class search*, each `CONFIRMED` in `EF-INDEX.md`: EF-071 (:112), 093 (:134),
  112 (:153), 120 (:161), 136 (:177), 148 (:189), 168 (:209), 197 (:238), 215 (:256), 238 (:279),
  and the Spin2 v55 DEBUG-display text against the PNut tool group (EF-025 :66 … EF-052 :93;
  `DRAFTS/V55-DOC-ERRATA-debug-displays.md`).
- The class search is **re-run** in the task over every EF relation line, so the list is the
  instrument's output, not this paragraph's.

**Verify.** *Normal:* every EF whose relation is contradicts / documents-conflict names an E-row.
*Edge:* NOT-OBSERVED (EF-198) is filed as "not observed", never as "wrong". *Error:* an EF that
contradicts only our KB or manual is excluded; it goes to the corrections register.

*Revision 2026-11-27 (cause 3, a premise unmeasured):* "Of E-001..E-039, only E-039 is
document-versus-bench" came from the survey's classification and was not measured against the
register. Measured instead, by finding every E-row whose text names the EF (an `awk` over
`SOURCE-ERRATA.md`, 2026-11-27), three EFs on the lists above are named by an E-row:
- EF-071 in E-038 (`CONFIRMED`, `SOURCE-ERRATA.md:1110`), as its bench side
- EF-198 in E-036 (`CONFIRMED`, `:1059`), as its bench side
- EF-238 in E-037 (`CONFIRMED`, `:1085`), but **not** as its subject. E-037's entry (`:1107-1108`)
  says the same pages' one-WRPIN-or-two conflict "has its bench entry `EF-238` and no erratum here
  yet". So EF-238 is owed a new entry. *(Corrected by the round-10 set audit. The round-9 fold had
  counted it as already filed.)*

*(Added to this revision by the round-12 set audit; same date, same cause.)* A search by EF name is
not enough. EF-148 (`CONFIRMED`, `EF-INDEX.md:189`) and EF-215 (`CONFIRMED`, `:256`) are not named
in any E-row. Each contradicts `silicon-doc-text.txt:1604` (the accumulators "captured … and
cleared using the GETXACC instruction"; their relation lines label it "clear accumulators" and also
cite CSV:289). E-039 (`CONFIRMED`, `SOURCE-ERRATA.md:1140`) already records `:1604` through EF-069
(`CONFIRMED`, `EF-INDEX.md:110`). So the match is made **by the contradicted passage**. An EF whose
passage an E-row already records is linked to that E-row as an added bench side. That makes four
links (EF-071, EF-198, EF-148, EF-215) and one new filing (EF-238), before the rest of the list is
matched the same way.

EF-071 and EF-198 are **linked, never re-filed**: the task reads the E-row and records whether it
already carries the bench side. A new entry is drafted only for a document claim the E-row does not
cover. EF-198's "beyond E-036's footnote" is settled the same way, from E-036's own text. EF-112's
relation is itself in doubt: see record defect RD-6 (`EF-INDEX.md:316`, against EF-112 at `:153`).
EF-112 is filed only for the reading its Grounds support, and the entry points at RD-6. Every other
ID in the list is unchanged, and the class search is still re-run, so the list remains the
instrument's output. Found by the round-9 set audit. «#499» is fixed in place (§1).

## 10. The pairwise conflict sweep

**Why.** Every earlier cross-source pass compared one newly ingested document with the corpus.
Conflicts between two documents ingested earlier were never looked for. And 11 formal rows carry
cross-source ✅ with no artifact: `audit-ingestion-row-artifacts.py`, 2026-11-25, lists
hyperRam-n-hyperFlash, p2-click-adapter, p2-hardware-manual, P2-HD-Audio-Add-on, p2-hub75-adapter,
p2-microSD-addon, P2-RTC-Add-on, p2-universal-motor-driver, p2-wx-adapter, parallax-wx-wifi and
propplug-rev-e. It also lists taqoz, which is not formal.

**Topics** (from the `ingest-source` §4 fact-type matrix, `SKILL.md:381–392`, plus the hardware
topics that matrix lacks):
1. instruction encodings and flags
2. instruction timing
3. clock, HUBSET and PLL
4. assembler directives
5. Spin2 methods, operators and constants
6. smart-pin modes and their registers
7. ADC, DAC and analog figures
8. boot and loader behaviour
9. CORDIC
10. counters, events and interrupts
11. hub, cog RAM, LUT and FIFO
12. streamer
13. pin electrical (DC/AC, drive, pull)
14. board pin maps, headers and power

**Size, measured first.** The sweep's first step is the topic × document matrix: each formal capture
grepped for each topic's keywords, recorded with counts. The 2026-11-25 prototype on topic 8 found 2–6
passages per document. The pair count (Σ over topics of k(k−1)/2, for the k documents that speak to
each topic) is computed from that matrix and recorded before any comparison begins. A topic whose pair
count is large is split by sub-topic, never sampled.

**Method.**
- **Topic-indexed.** Use the `ingest-source` §4 fact-type matrix (encodings and flags, timing, clock and
  PLL, smart-pin modes, pins and electrical, boot, memory map, board pin maps). For each topic, every
  formal document that speaks to it is read at the passage and compared with every other.
- **Recorded.** Each topic-pair result is AGREE, CONFLICT (to an E-row) or SILENT, with the passages
  cited.
- **Output:** `central-analysis/FORMAL-SET-CONFLICT-SWEEP.md`. This is the cross-source artifact each
  formal row's ✅ points at (§12).
- **Retired:** the 2025 `cross-source-qa/conflicts-and-trust-zones.md` ("NO CONFLICTS FOUND") and
  `CROSS-SOURCE-CONNECTION-SUMMARY.md` are superseded by it and marked so.
- **Routing:** every conflict touching served YAML is routed to `P2KB-CORRECTION-FINDINGS.md`.

**Verify.**
- *Normal:* every formal document appears in at least one topic.
- *Edge:* two documents stating the same fact at different precision is AGREE with a note, not CONFLICT.
- *Error:* a conflict already in the register is linked to its E-row, not re-filed.
- *Negative control:* §11's kind-(ii) list, made before the sweep. The sweep must rediscover every
  entry on it. When it misses one, **doubt the instruments first**. Re-read the E-row's
  classification: was it really two documents, or one document and a misread? Then check the topic's
  keywords: did the grep reach that passage? Only when both hold is the sweep incomplete, and that
  topic is re-run. Each miss and its resolution is recorded.

## 11. SOURCE-ERRATA — the summary at the head (runs before §10, refreshed after)

**Why.** The register has 39 entries in one undifferentiated index (`SOURCE-ERRATA.md:86–124`).
Stephen asked for the exact list of documents conflicting with each other in front of us, and §10
needs that list as its control.

**Starting point.** No entry carries a kind. A first classification exists only in the 2026-11-25
survey report, so it is the author's, and §11 re-does it from each entry's own text.

A summary table at the register's head, grouped by kind: (i) a document against itself, (ii) one
document against another, (iii) a document against the compiler or tool, (iv) a document against our
bench, (v) other. One line per entry, pointing at the full entry; generated by hand from the entries
and checked by a count against the index. **The kind-(ii) group is the "exact list" Stephen asked for.**

**Verify.** *Normal:* the counts per kind sum to the index count, and `audit-register-hygiene.py`
stays CLEAN. *Edge:* an entry with two kinds (for example E-028, `CONFIRMED`, `SOURCE-ERRATA.md:853`, documents and the assembler) takes the
kind of its primary conflict and lists the secondary one. *Error:* an entry whose text does not
support any kind is flagged and read again, never forced into one.

## 12. The ledger

- **Dashboard (`engineering/ingestion/README.md`):**
  - Every formal row's cross-source cell points at §10's artifact or reads ⏳.
  - Every "(stated)" percentage is replaced by a measured figure or a pass list.
  - Each ruled-out source carries its ruling and date.
  - The flash-loader row reads "not counted" with the reason.
  - The Q&A row is unchanged in tier.
  - The "What is actually outstanding" table and the Tier-1 counts are re-derived.
- **`AUTHORITATIVE-SOURCES.md`:**
  - :521 is split: the CSV gets its own 🏆 row, and the Q&A row stays 🟢 with a correct description.
  - The two smart-pins lines (:523, :524) are made to agree.
  - The `rom-booter` row (:516) names `v33_01j` and records the FPGA listing as lineage.
- **`DOCUMENT-LINEAGE.md`:** the ROM FPGA → silicon lineage (§3), and which Titus document is which
  edition (the 2022 PDF against rev 5), established from the documents' own text.
- **`KNOWLEDGE-GAPS.md`:** new gaps from §3–§10, the §8 rewording, §15's outcome line on every
  researched row, and counts re-measured.
- **Stale facts:** `external-inputs/p2/README.md:22` (3,026 paragraphs; the audit of record says
  3,198). It is in `external-inputs/`, so it changes through an `ingest-source` record (§ Standing
  rulings).
- **Retirement pass, one decision per document:**
  - all 54 files of the `central-analysis/` tree (2025 era; `find … -type f`), including
    `cross-source-qa/` (four files)
  - `CROSS-SOURCE-CONNECTION-SUMMARY.md` (ingestion root)
  - the 13 per-source cross-source files named by
    `find engineering/ingestion/sources -name "*cross-source*"`. Those for formal sources are merged
    into §10's artifact or archived. Those for non-formal sources (`spin2-v51` lineage, `smart-pins`,
    `smart-pins-titus/cross-source-qa.md`) are kept-live, as records of a non-formal source, or
    archived, each decided explicitly.
  - any other document the §8 grep marks superseded

  Each is decided keep-live, merge into §10's artifact, archive or delete. References are redirected
  before anything moves. The ones in `sources/` move through an `ingest-source` record.

  *Revision 2026-11-25 (cause 2, research incomplete):* the restore-path check
  (`SOURCE-REPAIR-ORDER.md` §3) was not run at planning. Run now, over the whole scope:
  - Of the 54 `central-analysis/` files, 53 are tracked. All 13 per-source cross-source files,
    `CROSS-SOURCE-CONNECTION-SUMMARY.md`, `COMPLETE-PATTERN-AUDIT-730-FILES.md` and
    `SOURCE-CODE-COVERAGE-AUDIT.md` are tracked. Each of these can be restored from git history.
  - `central-analysis/INSTRUCTION-COVERAGE-FINAL-UPDATE.md` has never been in git
    (`git log --all` is empty). `.gitignore:152` (`*-FINAL-*.md`) ignores it, and that pattern would
    ignore it under any folder, `archived/` included. Archiving or deleting it would be permanent.
    It is kept where it is, or carried across in full, and never removed without Stephen's word.

  «#508» is superseded and regenerated.
- **The flash loader's other mentions:**
  - `README.md:88`, `:110`, `:137`, `:151`
  - `AUTHORITATIVE-SOURCES.md:516`, the row it shares with rom-booter, which is split
  - `ingest-source` `SKILL.md:389`, its fact-type row
  - `COMPLETE-PATTERN-AUDIT-730-FILES.md` and `SOURCE-CODE-COVERAGE-AUDIT.md`, each decided by the
    retirement pass

**The formal-row boundary for the row-artifact gate.** `audit-ingestion-row-artifacts.py` on
2026-11-25: 33 WARN in all. 8 are on rows outside the formal set (taqoz 3, pnut-ts-pasm-ref 2,
smart-pins 1, quick-bytes-code 1, flash-loader 1). They stay WARN and are listed with their ruling. The
other 25 are on formal rows (Stephen's HUB75 board counted as formal, route 2), and all 25 are
cleared. Among them is rom-booter's code-✅ WARN, which §3's audit of record clears.
Two of the 25 are "content artifact only N bytes" on the schematic-only boards (p2-click-adapter
1,190 B; p2-hub75-adapter 1,921 B), where a tiny text layer is the document's nature, not a lossy
capture. If the instrument has no way to record a verified exception, each of those two stays WARN with
its measured reason written in the row.

**Verify.** *Normal:* `audit-ingestion-row-artifacts.py` → CRITICAL 0. The 25 formal WARN are
cleared, or (for the two schematic rows only) stand with a measured reason. *Edge:* the 8 non-formal
WARN are listed with their rulings. *Error:* a WARN cleared by editing a mark, with no artifact behind
it, is a regression. The digit-density gate stays CLEAN, and both hygiene runs stay CLEAN.

## 13. Process fixes that ship with the work

- `ingest-source`: the corroboration matrix loses the clarifications (§8). Its pass-6 text names the
  topic-indexed method of §10 as the way a cross-source pass is evidenced. That gap is why 12 rows
  could carry ✅ with nothing on disk.
- `document-audit` :299 (§8).
- A planning-gap paragraph in `feedback_skill_evolution_candidates.md` for each unplanned discovery.

## 15. Gap-by-gap research against the formal set

**Why.** Stephen chose to have every open gap and expert question checked deliberately, not left to
whatever the sweep happens to touch (*"yes B"*, 2026-11-25).

**Starting point.** Measured 2026-11-25, with `K=engineering/ingestion/KNOWLEDGE-GAPS.md`:
- `grep -E "^\| G-[0-9]+" $K | grep -vE "ANSWERED|RESOLVED|RELOCATED"` → 16 gaps (G-002, 015, 019,
  020, 022, 029, 030, 031, 032 … 039).
- `grep -E "^\| Q-[0-9]+" $K | grep -vE "ANSWERED|RESOLVED|RELOCATED"` → 10 questions.
- **Q-004** (`KNOWLEDGE-GAPS.md:96`) is excluded by the filter only because its row reads "largely resolved". It is included,
  because "largely" leaves a part open. That makes 11 (Q-001 … Q-011, rows `:93-103`). Q-006 (open,
  `:98`) is among the 10. It was re-opened 2026-10-10 by F-568 (`RESOLVED`,
  `correction-sweeps/2026-10-11-mcp-validation-P2KB-CORRECTION-FINDINGS-archive.md:41`).

The task re-runs both greps; the list is theirs, not this paragraph's.

*Revision 2026-11-25 (cause 3, a premise unmeasured):* the gap grep matches `ANSWERED` anywhere on
the line, so it silently drops **G-014**. G-014's status cell reads `PARTIAL 2026-10-10 (was ANSWERED
2026-06-29 …)`. The premise "16 gaps" was never measured on the status column. Measured there
instead, with `awk -F'|' '$2 ~ /^ *G-[0-9]+/'` taking the first token of column 5 and excluding
`ANSWERED`/`RESOLVED`/`RELOCATED`: **17 rows**, the 16 above plus G-014 (`PARTIAL`,
`KNOWLEDGE-GAPS.md:42`). Those rows, with their status and line, are listed in «#511». **G-013**
(`:41`) is also included. Its status reads `ANSWERED 2026-06-29`, but its row ends "Still open, board-level: whether #64013
carries SDA/SCL pull-ups", so only that open half is researched (the same treatment as Q-004). That
makes 18 gap rows. The question list is unchanged: column 6 of every Q row gives Q-001 … Q-011 open
and Q-012 ANSWERED (`:104`). Found by reading the register whole in the `sprint-start` re-do. «#505» is
superseded and regenerated as «#511». The question task «#506» is also superseded and regenerated,
as «#515». Its list is the same 11 questions, but this revision moves its list instrument to
column 6, so that the gap and question lists are drawn the same way. That instrument sits in its
verify count, so the change is material. The same cause applies: the gap and question lists were
never measured on their status fields. The third set audit (check 7) caught that «#506» had first
been edited in place.

**Target.** For each gap and each question:
1. Name the fact it asks for and the topics (§10's list) it touches.
2. Search every formal capture for it: by the topic matrix, then by the gap's own terms and their
   synonyms. Read each hit at the passage.
3. Record the outcome in the ledger row:
   - **ANSWERED**, with the passage cited in the document's own terms
   - **PARTIAL**, saying what is answered and what is not
   - **STILL OPEN**, listing what was read and the proof route that remains (bench, a Parallax
     revision, or a standard we do not hold)
4. A passage that answers a gap against what the KB serves is routed to `P2KB-CORRECTION-FINDINGS.md`.
   A passage that answers it two different ways goes to §10's register path.

The eight "not on our rig" gaps are researched the same way: a document may state what the bench
could not reach. An answer from the designer stays a hint (§8). G-030 (OPEN, `KNOWLEDGE-GAPS.md:58`), which Stephen deferred on
2026-10-10, is researched without changing that deferral: the record says what the formal set holds.

**Verify.** *Normal:* every gap and question has an outcome line naming the documents read.
*Edge:* a document that states the fact for a different silicon revision or board edition is PARTIAL,
not ANSWERED. *Error:* no gap is closed by inference from a passage that does not state it, because
DERIVED does not ship (overlay, *"Certified as a derivation" is not certified*).

## 14. Record-keeping close — the sprint's exit condition

No task closes the sprint until each record below has been re-read against the work done and
states current fact. Each is checked by its instrument where one exists, otherwise by a recorded
read.

| Record | Current means | Check |
|---|---|---|
| Dashboard `engineering/ingestion/README.md` | every formal row backed; rulings recorded; Tier-1 counts re-derived | `audit-ingestion-row-artifacts.py`: CRITICAL 0; formal-row WARN 0, except the two schematic-board rows §12 allows to stand with a measured reason |
| `AUTHORITATIVE-SOURCES.md` | §8 and §12 edits; no line contradicting the 2026-11-25 ruling | grep for designer trust wording; route-2 lines unchanged |
| `DOCUMENT-LINEAGE.md` | ROM and Titus lineage; every edition touched this sprint | read |
| `KNOWLEDGE-GAPS.md` | every open gap and question carries its §15 outcome line; ANSWERED ones closed with the passage; counts in the dashboard match the ledger | `audit-register-hygiene.py` CLEAN; count match |
| `SOURCE-ERRATA.md` | E-040+ filed; head summary; next ID correct | hygiene CLEAN; per-kind counts sum to the index |
| `P2KB-CORRECTION-FINDINGS.md` (ingestion entries and routed findings) | F-332 (`CONFIRMED` at entry, :1169) and F-341 (`PENDING-VALIDATION` at entry, :1213) closed; the PASM2 capture entry §7.5 files, closed; §8/§10 findings filed | `audit-kb-pending.py --session` lists them decided |
| Hardware-verification records touched (`P2-EMPIRICAL-FINDINGS.md` relation lines, `EF-INDEX.md`, `VERIFICATION-OPPORTUNITIES.md`) | each EF filed in §9 names its E-row where the record carries that field | `audit-register-hygiene.py` on each; read |
| Per-source audits of record (§3–§7) | each names its gate results and residuals measured | `audit-extraction-digit-density.py --all` CLEAN |
| Forum-thread policy and index; `chip-gracey-clarifications` records | §8 | grep |
| todo-mcp resume key and `active_element` | point at this plan's closed state and its named next step: open the agent-document study under the `study` skill, over `external-inputs/from-Chip/` as it stands that day (Stephen, 2026-11-25) | read |

**Verify.** Every row's check passes, or the row records why it cannot and what it waits on.

---

## Documentation Blast Radius

`python3 engineering/tools/validation/audit-guide-conformance.py --inventory`, run 2026-11-25:

```
scanned   49 guide file(s), discovered by glob
retired set (from the roster): Smart Pins Tutorial
PASS  guide layer conformant across 49 file(s)
```

The guide layer is not touched by this sprint. The radius is the ingestion records and the process
documents, enumerated by hand:

| Artifact | Why it is in the radius | Section |
|---|---|---|
| `engineering/ingestion/README.md` (dashboard) | rows, counts, rulings, outstanding table | §12 |
| `AUTHORITATIVE-SOURCES.md` | trust lines, the split row, tier lines | §8, §12 |
| `DOCUMENT-LINEAGE.md` | ROM and Titus lineage | §12 |
| `KNOWLEDGE-GAPS.md` | Part B wording, new gaps, per-row research outcomes, counts | §8, §12, §15 |
| `SOURCE-ERRATA.md` | E-040+, E-015, head summary, next-ID | §8, §9, §11 |
| `P2KB-CORRECTION-FINDINGS.md` | :1000 wording; routed findings | §8, §10 |
| forum-thread policy, README, 4 × `INGEST.md` | trust model | §8 |
| `central-analysis/` (54 files incl. `cross-source-qa/`), `CROSS-SOURCE-CONNECTION-SUMMARY.md`, 13 per-source cross-source files | superseded by §10; designer-trust wording | §8, §10, §12 retirement pass |
| methodology and work-mode documents carrying designer trust (`work-modes/document-ingestion-focused.md`, `INGESTION-UPDATE-WORKFLOW.md`, `INGESTION-PERSPECTIVES-STUDY.md`, `methodology/*`, `P2-SOURCE-STUDY-COMPLETE-MAP.md`, `ingestion-metadata/README.md`, `work-modes/central-repository-build.md`, `work-modes/download-on-demand-api.md`) | trust model | §8 (the grep is the list) |
| P1 trust records (`P1-AUTHORITATIVE-SOURCES.md`, `P1-KNOWLEDGE-GAPS.md`, `plans/P1-KB-BOOTSTRAP-CHARTER.md`) | the ruling is general | §8 |
| hardware-verification records mentioning the designer (`EF-INDEX.md`, `P2-EMPIRICAL-FINDINGS.md`, `VERIFICATION-OPPORTUNITIES.md`, campaign READMEs) | checked; accepted results are frozen, so a hit there is a historical mention unless it grants trust in a maintained line | §8 |
| flash-loader mentions (`README.md:88/110/137/151`, `AUTHORITATIVE-SOURCES.md:516`, `ingest-source:389`, two root audits) | ruled out | §12 |
| `external-inputs/p2/README.md` | stale count (ingest-source record) | §12 |
| `DRAFTS/QUESTIONS-FOR-CHIP-GRACEY.md` | answers marked as hints | §8 |
| skills: `ingest-source`, `document-audit`, `ingest-wrap-reduce` | process | §8, §13 |
| per-source audits of record (rom-booter, spin2-v55, csv, spec sheet, datasheet, HM, edge-mini, silicon-doc) | the completion record | §3–§7 |

No changelog: the ingestion head has no version or release notes (`HEAD-DISPATCH-DRAFT.md`, *INGESTION
is the odd head*).

## Planning Gate

**Final scope adjustment (the punch-list pass), 2026-11-25.** The open ingestion-side items were
shown as one unfiltered group: F-332 (`CONFIRMED`, `P2KB-CORRECTION-FINDINGS.md:1169`), F-341
(`PENDING-VALIDATION`, `:1213`), G-002 … G-039 (16 open, `KNOWLEDGE-GAPS.md:30-67`), Q-001 … Q-011
(open, `:93-103`), «#441» and the
four parked dashboard ideas. Stephen: *"As for punchlist items, we're only dealing with things that
affect … ingestion, nothing else at this point."*
- **Taken:** F-332 and F-341 (§7.5).
- **Gaps and expert questions:** each is researched against the formal set, one by one (§15), and
  its record brought current (§14). Stephen: *"yes B"*. This supersedes the author's first reading,
  which was records only.
- **Declined visibly:** «#441» (manual-release tooling) and the four parked dashboard ideas (enrichment
  axis, completeness-% method, style/voice analysis, pipeline deliverables). None of them affects
  ingestion.

**1. Standing rulings.**
- *Searched:*
  - `.claude/doctrine-overlay.md` (trust: :182–275; the 2026-10-01 removal rule: :716–750)
  - memory index (`reference_jon_titus_attribution`, `reference_corrections_register_two_dialects`,
    `reference_pdf_extraction_false_missing`, `reference_pdftotext_rejoins_line_end_hyphens`,
    `feedback_no_unsourced_claims`, `project_p2kb_corrections_register`)
  - `engineering/planning/INGESTION-BACKLOG-SPRINT-PLAN.md`
  - `engineering/planning/P2KB-EVIDENCE-TRUST-SPRINT-PLAN.md` (the YAML hold of 2026-11-10)
- *Quoted with dates* in § Standing rulings. The Titus attribution memory ("Smart Pin Supplementary
  Doc, Parallax 2020") is an input to §12's lineage work, not a tier ruling.

**2. Intent.**
- *What it is for:* asked and answered (scope confirmation, option A, 2026-11-25).
- *What done means:* every formal document complete, the conflict list exact, every open gap and
  question researched (§15), and every related record current (§14). Stephen's words are quoted in
  Scope 7 and 8.
- *How it runs:* §1. The agent-document study is a separate study afterwards (Stephen, 2026-11-25).

**3. Decisions and open items.** Each 2026-11-25 ruling, in his words, maps to a section:
- *"i'm talking ingesion of formal parallax docs only"* → Scope, *Out* (each exclusion quoted there).
- *"A, apply it in full"* (the designer ruling, after its scope was laid out) → §8.
- *"Agree with your A"* (Group G of the triage study) → the triage study, not this plan.
- *"make your own pass first before I have to look at anything"* → §7.3.
- *"The ROM listings are fixed in time … The flash loader … I wouldn't count it"* → §3, §12.
- *"Let's just leave it classified as it is"* (Q&A) → §12.
- *"The instruction CSV is a trusted source"* → §12.
- *"please determine for me if there are any differences between the two bootloader listings"* →
  answered in conversation (2026-11-25) and recorded by §3.
- *"Q1 yes A"* — to the option *"Yes, and let the conflict sweep supply the cross-source records;
  each '(stated)' percentage is replaced with what was measured or a plain list of passes done"* →
  §10, §12.
- *"yes A"* (Titus; option text quoted in Scope) → §12.
- *"we're only dealing with things that affect … ingestion, nothing else"* → F-332, F-341 taken (§7.5);
  «#441» and the parked ideas declined.
- *"making sure all of our related record keeping is up to date by the end of the sprint"* → §14.

- The open gaps and expert questions: *"yes B"* — research each against the formal set, gap by gap
  → §15. (The recommendation was A; he chose B.)

**4. Premises** (each measured 2026-11-25, with the command):
- Gate baselines (§2): `audit-extraction-digit-density.py --all` → CLEAN 68;
  `audit-ingestion-row-artifacts.py` → CRITICAL 0 · WARN 33 · INFO 1; `audit-register-hygiene.py --quiet`
  on `SOURCE-ERRATA.md` and `KNOWLEDGE-GAPS.md` → CLEAN; `audit-kb-pending.py --session` → v1.26.0,
  0 uncommitted.
- `grep -c "^## E-" engineering/ingestion/SOURCE-ERRATA.md` → 39; next ID E-040 (`:6`).
- WARN by row: `audit-ingestion-row-artifacts.py | sed -n '/WARN (33)/,/INFO/p' | grep -E '^\s+(🏆|🟢|🟡)' | awk '{print $2}' | sort | uniq -c`
  gives 25 formal and 8 non-formal (§12). The 11 formal cross-source rows come from the same output,
  filtered by `grep 'cross-source — ✅'`.
- Designer-trust files: `grep -rliE "chip.?gracey|designer|cgracey" engineering/ingestion --include=*.md | grep -vE "/sources/|/external-inputs/|/archive"`
  → 47 files, 24 of them under `central-analysis/`. `find engineering/ingestion/central-analysis -type f | wc -l`
  → 54 files in that tree (30 at its top level, plus 5 subfolders).
- Per-source cross-source files: `find engineering/ingestion/sources -name "*cross-source*" | wc -l` → 13.
- Edge Mini: `ls` → PDF, narrative, 2025 audit, 2025 cross-source file; `pdfinfo` → 10 pages;
  `pdfimages -list | grep -v smask`, unique sizes → 12.
- Spec sheet: `pdfinfo` → 1 page; `pdfimages -list | grep -vc smask` → 2.
- Gaps and questions for §15: the two greps in §15's starting point → 16 and 10, plus Q-004.
- PDFs untracked by policy: `git check-ignore -v` on both archive PDFs → `.gitignore:197:archive/`
  (corrected 2026-11-25 by the eighth set audit; the copy §6 makes in `sources/` falls under
  `.gitignore:117:*.pdf`);
  `git ls-files engineering/ingestion/sources | grep -c '\.pdf$'` → 0.
- ROM listings (in `engineering/ingestion/sources/rom-booter/`): `file ROM_Booter.lst
  rom_booter_v33_01j.lst` → ASCII / ASCII with CRLF. For each file `f`,
  `tr -d '\r' < f | cut -c20- > f.src`; then `diff -w ROM_Booter.lst.src rom_booter_v33_01j.lst.src`
  → 126 hunks, 188 removed / 248 added. `ver = "A"` (FPGA) against `ver = "G"` ("Prop2 Silicon v2"),
  `rom-facility-map.md:7–11`. The derived files cite `v33_01j`, from
  `grep -c 'v33_01j'` / `grep -c 'ROM_Booter.lst'` per file.
- Q&A origin: `unzip -p "engineering/ingestion/external-inputs/p2/Propeller 2 Questions & Answers.xlsx" xl/sharedStrings.xml | grep -o 'scratchpad[^<]\{0,120\}'`
  → *"scratchpad" for a Propeller 2 Questions & Answers list*.
- Designer reliance in served YAML:
  - `grep -rli gracey deliverables/ai/P2/` → 47 files and 53 lines (`grep -rhi gracey … | wc -l`).
  - Excluding the indented `author:`/`code_author:` lines
    (`grep -rhi gracey deliverables/ai/P2/ | grep -viE '^\s*(- )?"?(author|code_author)'`) leaves
    6 lines. Every one is a code-authorship credit or attribution (a Quick Bytes credit, an example-code
    credit, an EightPinADC link, "based on work by", PNut naming, a flash-file-system credit). None is a
    claim resting on his word.
  - `grep -rliE "forums?\.parallax|forum thread|forum-threads" deliverables/ai/P2/` → 15 files, and
    `| grep -vc '^deliverables/ai/P2/community/obex/objects/'` → 0, so all 15 are OBEX catalog entries.
- Spin2 v55 DOCX carries `word/comments.xml` (30,074 B): `unzip -l`.
- The figure resolutions (§7.3), spec-sheet images and edge-mini images are from the survey's
  `file` / `pdfimages -list` runs. The fig-01 size and the spec-sheet page were re-read by the
  arbiter, the rest are to be re-run in their tasks.
- No rig or hardware fact is assumed: the sprint runs no bench. EF results are cited, never re-run.

**5. Research.**
- *Class searches:* the bench-versus-document conflicts (§9) were searched across every EF relation
  line, not only the named seven, and the search is re-run in the task. Designer reliance was searched
  across the ingestion records, the skills, the corrections register and the served YAML (§8).
- *Prototypes:*
  - the provenance method on 11 atoms (§8)
  - the sweep method on one topic, boot pins, across 5 formal captures; it surfaced the passages E-029
    cites (`CONFIRMED`, `SOURCE-ERRATA.md:877`; SD:4805, :4827 against HM:264–287) and found F-332's
    class at HM:272
- *Order and resources:* §1. *As planned:* no new tooling. *Revised 2026-11-27 (cause 6, new
  information: Stephen's ruling that day, "Prefer scripts that are usable over throwaway, but anytime
  you need to make a throwaway script, why would you need to ask my permissions?").* The tasks build
  five new kept tools, extend one existing tool, and use two single-use scripts. Each tool is committed with the work that first uses
  it, and each audit of record states the tool's method and output:
  - `extraction/docx_walk.py`: `--text-out`, `--md-out` and `--tables-out` write the three capture
    forms, and `--mark-superscript` marks superscript runs `^{…}` (§7.5)
  - `validation/audit-docx-superscript-fusion.py` (§7.5)
  - `validation/audit-docx-run-join.py` (§4)
  - `validation/compile-source-examples.py`: compiles a source's example files in a temporary
    directory and writes a record (§4)
  - `validation/reconcile-instruction-csv.py`: the CSV against the Silicon Doc's `EEEE` rows and the
    PASM2 Manual's tables (§5)
  - `validation/sweep-topic-matrix.py`, with its keyword data file: the topic × document matrix and
    the pair count, re-runnable for a periodic whole-set sweep (§10)

  There are two single-use scripts, both kept in the scratchpad: the §7.2 clock-switch wrapper, and
  the §7.5 footnote heuristics script. Every kept-tool path above is under `engineering/tools/`.
- *`sprint-start` preview* (read-only): the tree carries only by-design untracked inputs. todo-mcp has
  6 pending, 0 in progress, and 77 context keys. The gate baselines are above.

**6. Named unknowns**, each with its response:
- *Whether fig-01 (and the p.49 package drawing) can be read by the tools.* If not, the NOT READ list
  goes to Stephen with its renders (§7.3).
- *How many conflicts the sweep finds.* Each is filed as found. The sweep must rediscover every
  existing kind-(ii) entry, or it is not done (§10).
- *How many designer-only claims are served.* Each is filed to the corrections register under the YAML
  hold (§8).
- *Whether the 2022 smart-pins PDF is an edition of rev 5.* Settled from the documents' own text in
  §12. If they don't say, it is recorded as unknown, with what was read.
- *The yield of the v55 run-join sweep and of `comments.xml`.* Each hit goes to a re-extraction finding
  or a register (§4).
- *Footnote-fusion instances beyond the two known.* Every instance found is repaired in the same
  re-extraction (§7.5).

**Skill gap check.** §10's topic-indexed pairwise sweep is a procedure no current skill states.
`ingest-source` pass 6 compares a newly ingested source against the corpus, one source at a time. The
gap is recorded in `feedback_skill_evolution_candidates.md` (PLANNING GAP, 2026-11-25), and §13 ships
the `ingest-source` change.

**Gate audit — round 1 (fresh read-only agent, 2026-11-25): GATE NOT MET — 6 BLOCKS-GATE ·
6 SHOULD-FIX · 2 MINOR.** How each was resolved:
1. The audit had not been run → this record.
2. Paraphrased dispositions → quoted item by item (aspect 3, Scope *Out*). The one remaining reading
   goes to him as the open question.
3. Edge Mini "only a narrative" was false → §7.4 re-measured; the 2025 audit and cross-source file
   are named and superseded.
4. Premises without commands → every premise now carries its full command (aspect 4). Gracey was
   re-measured at 53 lines, of which 6 are non-author lines and all 6 are credits. The forum count was
   re-measured at 15, all OBEX.
5. The circular negative control → §11 runs before §10 and re-classifies from each entry's own text.
   §10 doubts the classification and the keywords before declaring a miss.
6. Blast radius omissions → greps re-run. The radius now names the central-analysis tree, the
   cross-source files, the methodology and work-mode documents, the P1 trust records, the
   hardware-verification mentions and every flash-loader mention. The §8 grep is itself the list.
7. The edit rule → § Standing rulings states which files change only through `ingest-source`.
8. Sweep size → §10 names 14 topics, measures the topic × document matrix and the pair count before
   comparing, and splits rather than samples.
9. The formal-row boundary → §12 lists the 25 formal and 8 non-formal WARN, and the two
   schematic-board exceptions.
10. The `comments.xml` conditional → removed; §4 verifies the count against `w:comment`.
11. The unlisted cross-source rows → listed in §10, from the instrument.
12. The resume key → §14 names the next step, the `study` skill, and its input.
13. Survey counts → §6 and §7.4 record them as measured on 2026-11-25 and re-counted in the task.
14. README :109–:110 → they are the rom-booter and flash-loader rows, changed by §3 and §12.

**Round 2 (fresh read-only agent, 2026-11-25): GATE MET (pending the one owner question) — 0
BLOCKS-GATE · 5 SHOULD-FIX · 3 MINOR.** All resolved, and the arbiter re-measured each count:
1. The Gracey command → fixed with `^\s*`; it reproduces 6.
2. The designer grep → 47 files, 24 under `central-analysis/`; that tree is 54 files.
3. Per-source cross-source files → 13. The non-formal ones are decided explicitly (§12).
4. §14 against §12 → §14 now carries the two schematic-row exceptions.
5. The edit route → named in §6 and §8.
6. The leftover conditional in §4 → deleted.
7. The header → updated on close.
8. rom-booter's code WARN → named in §12.

**Owner question answered**, 2026-11-25: *"yes B"*. §15 was added, and Scope 7, §1 and §14 were
updated for it. §15 is new text, so it went to a round-3 audit.

**Round 3 (fresh read-only agent, 2026-11-25): GATE MET — 0 BLOCKS-GATE · 2 SHOULD-FIX · 3 MINOR.**
All are resolved, and the arbiter re-ran the greps:
1. The punch-list bullet still read "records only" → rewritten to point at §15 and to record "yes B".
2. §15's commands were elided → both are given in full. They reproduce 16 and 10, and the Q-004
   inclusion is stated.
3. Aspect 4 and aspect 2 lacked §15 → both added.
4. The radius and §12 lacked §15 → both added.
5. §15 sits before §14 in the file, out of numeric order → accepted. §14 is the exit condition and
   is deliberately last. First person in the plan → removed.

**Verdict: GATE MET, 2026-11-25. No questions remain.** *(As of the gate. Questions raised later, by
the tasking and its set audits, are listed in § Tasks under "Open questions".)*

## Tasks (`plan-to-tasks`, 2026-11-25)

*Citation convention (stated 2026-11-27 for the set audits).* A register ID carries its status and
line at its first mention in each section, and in each task body. A repeat mention inside the same
section relies on that first citation. Records of what was shown on a past date, such as the Planning
Gate rounds and the superseded list, cite as they stood.

Sprint tag `ingestion-completion`. Every task points at the sprint rules file,
`engineering/planning/INGESTION-COMPLETION-SPRINT-RULES.md`. That file holds the edit routes, the trust
rulings, the three registers, the two halves of the gap ledger, and the standing sweep with its entry
values.

**Ordering** follows §1, including the 2026-11-25 revision that puts §7.5 first. One choice goes
beyond it:
- §10 is split. Its first task builds the topic matrix and measures the pair count. That is the
  instrument whose first run re-sizes the three topic tasks after it, so their estimates are
  provisional until it has run.

The rework pass found nothing more to fix:
- source repair (§4a, §7.5) comes before every consumer;
- §11 is written before the sweep that uses it as a control;
- §15 runs after §10;
- the ledger and the retirement pass come after everything they record;
- the §13 skill text comes after the method it describes has been run.

No task leaves the tree red, so there is no atomic pair.

**Dispatch.** The project default is `arbiter-serial`, with `conductor-parallel` on the ingestion head.
This sprint departs from the default only inside a single task:
- «#502»–«#504» (the topic sweeps) may fan out one agent per topic, and «#511» and «#515» one agent
  per batch of rows. Each agent writes to staging only.
- The arbiter is the single writer to `SOURCE-ERRATA.md`, `KNOWLEDGE-GAPS.md`,
  `P2KB-CORRECTION-FINDINGS.md` and the sweep file, and it allocates every E-, G-, Q- and F-ID.
- Every other task makes one dispatch at a time.
- «#509» is dispatched (`task-standard`). Its pass-6 text is drafted from the sweep as it was run,
  so it is not surgical (round-9 set audit). The memory-file appends are the arbiter's.
- «#510» is dispatched (`task-standard`). The agent drafts one row per record, and the arbiter
  re-runs every row's check before the row stands (eighth set audit; `task-execution` §1a).
- The arbiter's preparations: any piped or redirected command a body needs is run by the arbiter
  and handed to the agent, because a dispatched profile runs one plain command per call
  (`~/.claude/agents/task-*.md`). The same goes for the fan-out of «#502»–«#504».
- «#500» is dispatched (`task-design`, since round 12: its kind-(ii) list is the shape the sweep's
  negative control is built on). Classifying every entry from its own text is not surgical
  work (seventh set audit; `task-execution` §1a).
- **Image operations** (crop, rotate, OCR by region, upscale, colour cleanup) run with the arbiter's
  `image-tools-mcp`, by the same route as pipes. No dispatch profile carries that tool. A task with
  image steps (§4 «#489», §7.2 «#493», §7.3 «#495», §7.4 «#496», §7.6 «#520») is **two-phase**:
  1. The first dispatch does what the profile can do (Read to view, `tesseract`, `pdftoppm`). It
     returns, per image, the operations it needs: image, region, operation, purpose.
  2. The arbiter runs them and saves each output under
     `engineering/ingestion/_staging/image-ops/<task>/` (git-ignored, `.gitignore:65`), named
     `<image>-<op>-<region>.png`. The OCR text goes beside each output as `.txt`.
  3. A second dispatch reads the outputs and records the readings.

  *Revision 2026-11-27 (cause 3, a premise unmeasured):* open question 1 rested on "the choice is
  Stephen's", and that premise was never tested. The route the rules file already gives for pipes
  covers it, and no central file changes. It makes five tasks two-phase.
- **Fan-out staging.** A fanned-out task's agents write only under
  `engineering/ingestion/_staging/<task-slug>/<unit>/` (`ingest-conductor`'s staging convention,
  git-ignored): `conflict-sweep/topic-NN/` for «#502»–«#504», `gap-research/batch-N/` for «#511»,
  `question-research/batch-N/` for «#515». The arbiter merges from there.

*Revision 2026-11-27 (cause 2, research incomplete):* «#519» is two-phase. Found by the round-12 set
audit.

**Two-phase:** «#519». Its first dispatch returns the tools, the walker change and
the Hardware Manual re-extraction, with the parity and digest results. The arbiter reviews them
before a second dispatch re-extracts the PASM2 Manual, because every later task reads those output
forms. **Also two-phase:** «#501». The matrix is the shape the three sweep tasks build on, so the arbiter reviews
it before «#502» starts.

| Plan § | Deliverable | Task | seq |
| ------ | ----------- | ---- | --- |
| §7.5 | F-332 (`CONFIRMED`, `P2KB-CORRECTION-FINDINGS.md:1169`) footnote-fusion class, repaired at the walker for the Hardware Manual and PASM2 Manual (control: Table 25, :272, Table 9, Table 18) + F-341 (`PENDING-VALIDATION`, `:1213`; its entry's list; live references); two-phase | «#519» | 2 |
| §3 | ROM booter audit of record | «#487» | 7 |
| §4 (1/2) | v55 run-join sweep + re-extraction, with control (§4 Error) | «#513» | 8 |
| §4 (2/2) | v55 compile record, image catalog, `comments.xml` (§4 Normal, Edge; image steps two-phase) | «#489» | 9 |
| §5 | CSV row-level reconciliation, with control | «#514» | 11 |
| §6 | Spec sheet ingest | «#491» | 13 |
| §7.1 | Silicon Doc legacy files | «#492» | 14 |
| §7.2 | Datasheet residuals (p.49 image steps two-phase) | «#493» | 15 |
| §7.3 | Hardware Manual figures (image steps two-phase) | «#495» | 16 |
| §7.4 | Edge Mini Breakout (image steps two-phase) | «#496» | 17 |
| §7.6 | #64014 Rev A schematic, visual ingestion (§7.6 all; image steps two-phase) | «#520» | 18 |
| §8 (1/2) | Designer-trust wording (§8 Normal, Edge) | «#497» | 19 |
| §8 (2/2) | Designer provenance audit (§8 Error) | «#498» | 20 |
| §9 | Bench-vs-document errata (EF-071, EF-198, EF-148 and EF-215 linked; EF-238 filed new; statuses and lines in §9) | «#499» | 21 |
| §11 | Errata summary by kind (pre-sweep; refreshed in «#504») | «#500» | 22 |
| §10 (1/4) | Topic × document matrix + pair count (§10 Normal) | «#501» | 23 |
| §10 (2/4) | Topics 1–5 (§10 Edge, Error) | «#502» | 24 |
| §10 (3/4) | Topics 6–10 (§10 Edge, Error) | «#503» | 25 |
| §10 (4/4) | Topics 11–14 + negative control + supersede marks (§10 all) | «#504» | 26 |
| §15 (1/2) | Gaps, by the status column, 18 rows (§15 all, gap rows; G-014 `PARTIAL` `KNOWLEDGE-GAPS.md:42` and G-039 `OPEN` `:67` cite §7.6) | «#511» | 27 |
| §15 (2/2) | Expert questions, by the status column (§15 all, question rows) | «#515» | 29 |
| §12 (1/2) | Ledger rows (§12 all) | «#507» | 31 |
| §12 (2/2) | Retirement pass, restore path first (§12 Error CLEAN clause) | «#512» | 32 |
| §13 | Process fixes | «#509» | 34 |
| §14 + Blast Radius | Record-keeping close (the documentation task) | «#510» | 35 |

§7's verify note is carried by each of the five §7.1–§7.5 tasks («#519», «#492», «#493», «#495»,
«#496») for its own residuals; each body says so. §7.6 has its own verify, carried whole by «#520».

**Open questions: none, as of 2026-11-27.** *(A record of how each was resolved. The material
changes it led to carry their own revision lines in §1, §4, §7.5, §7.6, §9, Planning Gate 5 and
Dispatch.)* Four were raised by the tasking. Stephen answered the
first. The other three were settled once his answer showed they were not his to answer.
- **Q-A, scratch scripts** (posted 2026-11-25). Answered by Stephen, 2026-11-27: *"I'm not entirely
  sure why you're asking me if you can do something you need to do. Prefer scripts that are usable
  over throwaway, but anytime you need to make a throwaway script, why would you need to ask my
  permissions?"* → the kept tools and the two scratch scripts of § Planning Gate 5, and the rules
  file §5.
- **Q-B, the image steps** (open question 1) → the two-phase image route under Dispatch. No step is
  held.
- **Q-C, the #64014 schematic** (open question 2) → §7.6, task «#520».
- **Q-D, the §1 in-place move** (open question 3) → settled in §1.

Stephen, the same day: *"Please ask me only questions where you really need my opinion."* The
planning gap is recorded in `feedback_skill_evolution_candidates.md`. None of the three questions
the plan settled was tested for what made it his.

**Round 9 (fresh read-only agent, 2026-11-26): SET NOT READY, 17 findings**, each re-checked true.
Folded 2026-11-27, in place (§1), together with the answers above:
- *Check 2.1:* «#502»–«#504» cited "plan section 3c", which does not exist → `plan-to-tasks` §3c,
  and this section's Dispatch.
- *Check 4.1:* «#515»'s third attention flag had no reason → given.
- *Check 4.2:* «#509» marked inline, but its text is drafted from the sweep as run, so it is not
  surgical → `task-standard`.
- *Check 4.3:* «#512» is destructive across about 70 documents → `task-design`.
- *Check 5.1:* three `SUPERSEDED` first lines named superseded replacements → each now names its
  live replacement.
- *Check 6:* «#497»'s negative control lacked `README.md:74` (the HUB75 row, where "designer"
  means Stephen) → added.
- *Checks 7.1 and 7.2:* holds on Q1 and Q2 reached «#515» and stalled «#501»–«#510» → both
  questions settled, so no hold remains.
- *Check 8.1:* §9's premise → its 2026-11-27 revision.
- *Checks 8.2 and 8.3:* bare IDs and a restated verdict in the plan → §3 now cites with status and
  line, and points at F-403 rather than restating it.
- *Check 9.1:* the todo-mcp reads in «#510» → the arbiter's.
- *Check 9.2:* the re-extraction driver and the sweep script were unnamed → named (§4, §7.5).
- *Check 9.3:* the fan-out staging was unnamed → Dispatch.
- *Check 9.4:* «#496»'s output paths → named in its body.
- *Check 9.5:* scripts without a request → Q-A.
- *Check 9.6:* a minor finding whose detail was in the session scratchpad and was lost at the
  session break. It is not reconstructed. Round 10 re-audits every class, so it will surface again
  if it still stands.

**Round 10 (fresh read-only agent, 2026-11-27): SET NOT READY, 19 findings.** For the first time,
every class was checked in one pass: the brief's seven checks plus profile fit, register citations,
facts on disk, consistency and kept tools. Checks 1, 2, 3 and 5 passed. Each finding the arbiter
relied on was re-checked first. Fixed in place:
- *10.1 and 8.1, the largest:* `docx_walk.py` was never the capture driver. Its CLI prints counts
  only, it postdates the Hardware Manual capture, and no file imports it. → §7.5 corrected. The
  walker gains `--out`. Re-extractions land beside the old captures as `<old-name>-<run date>`, with
  a `SUPERSEDED-BY-<run date>-REEXTRACTION.md` note naming the new paths (covering 11.2 and 12.1).
- *9.3:* EF-238 is only *owed* an erratum by E-037 (`SOURCE-ERRATA.md:1107-1108`) → §9 and «#499»
  file it new.
- *9.1 and 9.2:* the bare IDs at the lines the audit named → now cited with status and line. RD-6's
  content is pointed at, not restated.
- *6.1 and 6.2:* «#519» lacked §7.5's six-digit Edge, the "(stated)" Error, the second-witness
  heuristics and the expected Silicon Doc and v55 counts → carried.
- *7.1:* §7.6 re-coded from cause 6 to 4.
- *7.2:* the three 2026-11-27 notes → Dispatch's is now a cause-3 revision; the other two are marked
  as not revisions.
- *8.2:* «#496» → `pdf2md --output`, and a pipe-free `pdfimages -list` count.
- *10.2:* «#519» lists the four formal DOCX by name.
- *10.3 and 11.1:* `[^N]` → `^{…}`.
- *11.3:* «#509»'s diff edge → pass-6 hunk only.
- *12.2:* the fusion tool runs on both old Hardware Manual files.
- *12.3:* «#489»'s control → a real `debug()` example plus a stated synthetic defect.
- *12.4:* «#501»'s negative control measured: `p2-eval-board-text.txt` has 0 CORDIC hits, while
  `edge-standard-module-text.txt` has 1.
- *4.1–4.4:* the missing attention reasons on «#500», «#507», «#509» and «#512» → given.

**Round 11 (fresh read-only agent, 2026-11-27): SET NOT READY, 16 findings.** Checks 1, 3 and 5
passed, and most round-10 fixes held. The arbiter re-checked 10.1 at its sources before acting.
Fixed in place:
- *10.1 and 12.1:* round 10 over-corrected. `docx_walk.py` *is* the walker the PASM2 and Silicon Doc
  audits name; only its callers are uncommitted. → §7.5 restated. Protection is now a digest of
  `walk()` output on four DOCX, not the counts.
- *11.1:* each manual has two capture files → three output forms, one new file per old file, and
  the note maps each old file to its new one. «#487» and «#495» re-locate old anchors in the new
  files.
- *6.1:* no old-versus-new check → a parity `diff` with the marks stripped, and digit-density on
  each new file.
- *4.1:* «#519» and «#501» → `task-design`; each is a shape later work depends on.
- *7.1:* «#520»'s cause → 4.
- *6.2 and 7.2:* §8 gets a revision line for the `README.md:74` control.
- *8.1 and 8.2:* output paths named in «#496» (folder created; CSVs at the root, as p2-wx-adapter
  keeps them), «#491», «#489» and «#514».
- *8.3:* the heuristics run as a named single-use script, now counted in Planning Gate 5.
- *8.4:* «#497»'s split of the grep hits → the arbiter's.
- *9.1:* the remaining first mentions are now cited. The citation convention is stated at the head
  of § Tasks.
- *2.1:* §9's table row.
- *11.2:* §1 names §5 and §10 as readers of the repaired PASM2 capture.
- *11.3:* «#500»'s "about 60" → counted with `grep`.

**Round 12 (fresh read-only agent, 2026-11-27): SET NOT READY, 19 findings.** Checks 1, 2, 3 and 5
passed. The arbiter re-checked 11.3 at `EF-INDEX.md:189` and `:256` before acting. Fixed in place:
- *11.3:* EF-148 and EF-215 contradict the passage E-039 already records → §9 and «#499» now match
  by passage, not by EF name, and link both. «#499» → `task-design`.
- *11.7:* three more PASM2 files carry the fused timing → §7.5 accounts for every file that carries
  a fused token, and «#514» reads only the files the note names as current.
- *11.2:* consumers of re-extracted captures → the rules file §6 now states the rule once for every
  task.
- *6.1:* «#519»'s control → all ten F-332 values.
- *6.2 and 6.3:* «#513» → gate on old and new captures, and token-stream parity, since the old v55
  form differs.
- *7.1:* the F-378 pointer and the PASM2 F-entry → now in §4 and §7.5.
- *8.1, 12.1 and 11.4:* the `walk()` digest → a `--digest` flag with a failing control, and a
  docstring duty.
- *8.2:* `pdftoppm` output paths in «#493» and «#496».
- *4.1:* «#500» → `task-design`. «#497» stays `task-standard`, because its negative control guards
  its risk.
- *4.2:* «#519» → two-phase, with the Hardware Manual half reviewed first.
- *9.1:* the §14 and §15 first mentions and the table row.
- *10.1:* «#497» adds `ingest-source` :383.
- *11.1:* «#513»'s `--out` → `--text-out`.
- *11.5:* the tool and script counts.
- *11.6:* the rules file's line-read dates.

**Round 13 (fresh read-only agent, 2026-11-27): SET NOT READY on 4 MATERIAL findings and 5 MINOR.**
Findings were classed MATERIAL or MINOR for the first time this round. Checks 1–6 passed, and 14 of
the 15 round-12 fixes held. All nine findings are fixed in place, the minor ones too:
- *12.1:* the `--digest` guard could not produce a "before" → the digest is added alone, first.
- *11.1:* «#489» cannot derive a block count from a text capture → it reconciles against the DOCX's
  monospace runs (§4 revision). Also: Dispatch's stale `task-standard` for «#500», and the §7.5
  table row now notes two-phase.
- *10.1:* the JSON file escapes the en dash → the search uses both forms.
- *8.1:* audit-of-record files are named in «#496», «#513», «#489» and «#519».
- *Minor:* §9's added paragraph and «#519»'s two-phase line carry their dates and causes. E-039's
  passage is attributed correctly (`:1604`, not CSV:289). EF-052 reads `CONFIRMED (PNut)`. Q-004
  cites `:96`. «#519» defines `<run date>`.

**Round 14 (fresh read-only agent, 2026-11-27): SET NOT READY on 2 MATERIAL findings and a citation
item; 5 MINOR.** Checks 1–5, 7, 10 and 12 passed. Fixed in place:
- *MATERIAL-1:* `walk()`'s monospace flag misses code blocks hosted in table cells → «#489»'s tool
  parses every `w:p`, including those in `w:tc`. `ex-126` is the named positive (§4 revision).
- *MATERIAL-2:* «#520»'s render and text outputs are now named.
- *Citation item:* EF-069 is cited in §9 and «#499», and the §7.5 and §15 table rows carry their
  statuses.
- *Minor:* `:1604` is quoted in its own words. The parity step removes each whole `^{…}` token.
  «#519»'s second phase amends the Hardware Manual note. Planning Gate 5's path sentence is
  corrected. «#495» names its audit of record.

**Round 15 (fresh read-only agent, 2026-11-27): 1 MATERIAL finding, 3 MINOR; every other check
passed, and every round-14 fix held.**
- *MATERIAL:* `AUTHORITATIVE-SOURCES.md:486` (the HUB75 alias row, "from the designer's schematic")
  is a Stephen line missing from the control. → Added in §8, in Standing rulings, in the rules
  file §2 and in «#497». The same edit restores §8's *Error* clause, which the round-9 fold's
  revision line had split off.
- *MINOR, all fixed:*
  - «#519» defines a superscript run as a `w:r` whose own `w:rPr` carries it.
  - «#513»'s tokens drop table pipes.
  - «#497» states each Q row as open in its State column.
- The arbiter re-measured the counts the auditor could not: 49 of 5,637 `w:r` and 230 of 25,163, by
  XML parse.
- **Not re-audited.** These fixes add two line numbers and two definitions. They re-cut, re-order and
  rewrite nothing, so the set-audit brief's re-run condition is not met.

**Set verdict, 2026-11-27: SET READY.** The open-question queue is empty, and every finding of
rounds 9–15 is fixed. 25 live tasks, seq 2–35.

**Entry baseline re-taken 2026-11-27** on the tree at `d70f5e1f`, which differs from the 2026-11-25
baseline only in planning files. Unchanged:
- `audit-extraction-digit-density.py --all`: CLEAN, 68 artifacts
- `audit-ingestion-row-artifacts.py`: CRITICAL 0 · WARN 33 · INFO 1
- `audit-register-hygiene.py --quiet`: CLEAN on `SOURCE-ERRATA.md`, `KNOWLEDGE-GAPS.md` and
  `P2KB-CORRECTION-FINDINGS.md`
- `audit-kb-pending.py --session`: KB v1.26.0, 0 uncommitted, 0 commits since the tag, 81 open

Superseded 2026-11-25, each by a dated revision line above, each `SUPERSEDED` first line naming its
replacement:
- «#488» (§4, cause 2), replaced by «#513»
- «#490» (§5, cause 2), replaced by «#514»
- «#505» (§15, cause 3), replaced by «#511»
- «#508» (§12, cause 2), replaced by «#512»
- «#506» (§15, cause 3), replaced by «#515»
- «#494» (§7.5, cause 3), replaced by «#516»
- «#516» (§7.5, cause 3), replaced by «#517»
- «#517» (§7.5, cause 3), replaced by «#518»
- «#518» (§7.5, cause 2), replaced by «#519»

The seq gaps are the superseded tasks' slots. Seq 1 is «#441», a medium-priority task
outside this sprint (declined in the Planning Gate). Select the sprint's next task with
`todo_next tags:["ingestion-completion"]`.
