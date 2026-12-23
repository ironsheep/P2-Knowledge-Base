# P2KB Correction Findings — Consolidated Register

**Purpose:** the register of everything we find that is **wrong or needs correction** — primarily in the P2 Knowledge Base YAML (`deliverables/ai/P2/`), but also any other source/content correctness issue worth tracking. This is the hand-off document for the agent that corrects the P2KB (via `yaml-knowledge-base-maintenance`).

**This file carries OPEN work only.** Closed findings are archived, not kept here. Ask "what is
outstanding?" of this file alone — never re-derive completion state from an archive.

**How to use it:**
- When any work (manual production, audits, example compilation, ingestion, bench) surfaces something incorrect, **add it here** — do not leave it only in a per-manual note.
- **Every new entry takes the short form (Stephen, 2026-12-22, «#555»), about 600 characters in all:**
  1. the heading: ID, the wrong claim, status;
  2. the `> **KB decision:**` line, where the KB is concerned;
  3. **Where:** `file:line`, with the YAML file named in the entry (`audit-kb-pending.py` skips an entry that names none);
  4. **Evidence:** record IDs and source `file:line` only;
  5. **Fix:** what the line will say.

  Longer reasoning, line lists and class searches go in `correction-details/F-NNN.md` (or one dated file for a group), tracked, and named in the entry. Entries filed before 2026-12-23 keep their form until the v1.26.1 release has closed; what is still open then is converted.
- **Annotate as you fix, in the same pass** — flip the status, add an applied-note and source trace, and log newly-surfaced defects as new findings. A register whose statuses lag the YAML lies and invites re-chasing.
- **One finding lives in exactly one place.** When a finding is revised, **rewrite its entry in place**; never append a correction below the entry it corrects. The prior text is in git and in the archives.
- Consultation protocol (status-before-content, duplicate IDs are a STOP): the project's
  `REGISTER-CONSULTATION` protocol (agent-side; not shipped with this repo).

**Status legend:** `CONFIRMED` (verified against an authority; ready to fix) · `NEEDS-VERIFICATION` (suspected; must be checked before acting) · `PARTIAL` (some of it applied; the rest still owed) · `PENDING-VALIDATION` (the fix is fully applied; only its validation — a render, a release, a re-test — is owed. Added 2026-08-21: the rule below already described this state and there was no token for it, so nine findings sat as `CONFIRMED` with "render owed" prose and tripped the hygiene gate on every run) · `DONE` (corrected + verified) · `WONTFIX` (investigated, not a defect) · `RESOLVED-INVALID` (the reported defect does not exist) · `TRACKED → ingestion` (real, but the resolution lives in the ingestion head) · **`RESOLVED`** (the defect is gone AND its validation has landed — the render/release/re-test was RUN and the artifact READ; a fix applied but unvalidated is `PENDING-VALIDATION`, never this. **Added to this legend 2026-08-25 («#302»): it was already the file's MOST-USED token — 31 of 82 entries — and the legend had never defined it, so a third of the register could not be classified by the very vocabulary this line exists to declare**) · `PARTIALLY CONFIRMED` (a ONE-OFF variant used only by F-202, where part of the claim is grounded in a source and part awaits silicon; it classifies as **`CONFIRMED` — open** — do not spread it).

⚠️ **`RESOLVED` entries are CLOSED and are awaiting the next archive sweep, not awaiting work.** Since 2026-10-05 the hygiene gate treats a live `RESOLVED` exactly like a live `DONE` — closed-but-live, a violation — so this file can only read CLEAN while it carries open work alone. Before that the gate let `RESOLVED` through, and closed findings piled up behind a CLEAN verdict: 119 of 179 live entries, with "what is outstanding?" overstated by two-thirds, until the «#386» reconciliation verified every entry against the tree and the release tags and swept the 130 closed ones (`correction-sweeps/2026-10-05-register-reconciliation-…`). **Close a finding by sweeping it, in the same pass that closes it.**

**A fix applied but not yet validated is NOT done** — it stays here until its validation lands (the `[~]` rule from `punch-list-maintenance`). That covers a YAML edit awaiting its EF entry, and a manual fix awaiting its re-test.

**Authority order for P2 facts:** empirical / hardware-verified results in `engineering/ingestion/external-sources/hardware-verification/` (strongest — they have overturned every other tier) → the `pnut-ts` compiler, for legality only → Parallax documentary sources under `engineering/ingestion/sources/` → the published P2KB YAML. Community/forum material is an upstream lead, never a citable authority.

**No inference or derivation.** Every correction must trace to an authoritative source. Aligning a file to an authority it contradicts is fine; **inventing a value or claim that no source states — by computation, reasoning, or "it must logically be" — is not.** If a change can only be justified by inference, log it as a finding that needs a source. Match the source's wording, not an interpretive paraphrase.

**Batch v1.26.1 is HELD — no YAML changes (Stephen, 2026-11-10).** Its entries are filed and decided, but the batch is not worked until he lifts the hold: a major audit and further external documents on what the download-on-demand system lacks are coming, and practices are being settled before YAML work resumes.

**Next finding ID: `F-812`** · gap IDs are **not allocated here** — `engineering/ingestion/KNOWLEDGE-GAPS.md` owns the `G-` allocator and declares its own counter. (This line previously carried `Next gap ID: G-008`, stale by fourteen against that register's actual G-022; two registers claiming one allocator is the collision `audit-register-hygiene.py` exists to catch. Retired 2026-08-26 — see F-352 for the earlier, smaller instance of the same drift.)

**Archives** — search them before re-filing; a finding that reappears is usually a regression:
- F-001…F-124 → `correction-sweeps/2026-06-13-P2KB-CORRECTION-FINDINGS-archive.md`
- F-125…F-266 (closed) → `correction-sweeps/2026-08-15-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-08-19 (18 findings: F-227, F-228, F-254, F-255, F-257, F-258, F-259, F-260, F-261, F-262, F-263, F-264, F-265, F-266, F-267, F-269, F-270, F-273) → `correction-sweeps/2026-08-19-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-09-10 (1 finding: F-415, `RESOLVED-INVALID`) → `correction-sweeps/2026-09-10-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-01 (24 findings: F-449, F-450, F-451, F-452, F-462, F-463, F-464, F-465, F-466, F-467, F-468, F-469, F-470, F-471, F-472, F-473, F-474, F-475, F-476, F-477, F-478, F-480, F-481, F-482) → `correction-sweeps/2026-10-01-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-03 (45 findings: F-440, F-445, F-446, F-447, F-448, F-483…F-505, F-506…F-520, F-522) → `correction-sweeps/2026-10-03-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-04 (4 findings: F-400, F-523, F-526, F-540) → `correction-sweeps/2026-10-04-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-04 after the manual releases (2 findings: F-521, F-524) → `correction-sweeps/2026-10-04-manual-releases-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-04 after the Debug Window v1.1.4 release (1 finding: F-531) → `correction-sweeps/2026-10-04-debug-window-release-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-04 after the Streamer Guide v1.1.3 release (2 findings: F-539, F-479) → `correction-sweeps/2026-10-04-streamer-release-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-05 after the XBYTE Guide v1.1.1 release (2 findings: F-537, F-538) → `correction-sweeps/2026-10-05-xbyte-release-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-05 after the I/O & Smart Pins v1.0.11 release (4 findings: F-533, F-534, F-535, F-536) → `correction-sweeps/2026-10-05-iosp-release-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-05 after the Assembly Reference v3.1.11 release (4 findings: F-527 `RESOLVED-INVALID`, F-528, F-530, F-541) → `correction-sweeps/2026-10-05-assembly-release-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-05 after the deSilva v3.0.9 release (3 findings: F-529, F-532, F-276) → `correction-sweeps/2026-10-05-desilva-release-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-05 by the register reconciliation «#386» (130 findings verified closed against the tree and the release tags; 63 emptied section headings moved with them) → `correction-sweeps/2026-10-05-register-reconciliation-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-10 by the close-out sprint «#423» (5 findings with nothing left to validate or ship: F-218, F-336, F-364, F-405, F-441) → `correction-sweeps/2026-10-10-close-out-sprint-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-11 by the close-out release MCP validation «#398» (34 findings: F-381, F-383, F-386, F-387, F-389, F-392, F-393, F-398, F-421, F-436, F-439, F-454, F-525, F-542, F-543, F-544, F-546, F-547, F-548, F-549, F-550, F-551, F-552, F-553, F-554, F-555, F-556, F-557, F-558, F-559, F-560, F-563, F-568, F-570) → `correction-sweeps/2026-10-11-mcp-validation-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-11 at the v1.24.1 release «#398» (1 finding: F-572) → `correction-sweeps/2026-10-11-v1.24.1-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-12 at the v1.24.3 release «#425» (1 finding: F-573) → `correction-sweeps/2026-10-12-v1.24.3-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-12 at the v1.24.5 release (1 finding: F-574) → `correction-sweeps/2026-10-12-v1.24.5-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-05 at the v1.25.0 release (49 findings: F-576 … F-615, F-617 … F-624, F-629; F-588 and F-589 withdrawn) → `correction-sweeps/2026-11-05-v1.25.0-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-07 at the Assembly Reference v3.1.12 release (F-625, F-626, F-631, F-634, F-635, F-639, F-268) → `correction-sweeps/2026-11-07-assembly-v3.1.12-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-07, KB findings served (F-637, F-636, F-569, F-567, F-564, F-545, F-377, F-375, F-372, F-361, F-359, F-352, F-347, F-337, F-320) → `correction-sweeps/2026-11-07-kb-closure-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-07 at the I/O & Smart Pins v1.0.12 release (F-356, F-202) → `correction-sweeps/2026-11-07-iosp-v1.0.12-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-10 by the #64006A Control add-on re-extraction (F-344) → `correction-sweeps/2026-11-10-control-addon-reextraction-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-10 after the v1.26.0 live read (F-643, F-640) → `correction-sweeps/2026-11-10-v1.26.0-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-27 by the Hardware Manual and PASM2 Manual superscript re-extraction (F-332, F-341, F-719) → `correction-sweeps/2026-11-27-superscript-reextraction-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-06 at the XBYTE Guide v1.1.2 release (F-627, F-628) → `correction-sweeps/2026-11-06-xbyte-v1.1.2-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-06 at the P2AN003 v1.0.3 release (F-561) → `correction-sweeps/2026-11-06-p2an003-v1.0.3-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-06 at the P2AN007 v1.0.4 release (F-565) → `correction-sweeps/2026-11-06-p2an007-v1.0.4-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-06 at the P2AN004 v1.0.4 release (F-638) → `correction-sweeps/2026-11-06-p2an004-v1.0.4-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-06 at the P2AN007 v1.0.3 release (F-630) → `correction-sweeps/2026-11-06-p2an007-v1.0.3-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-06 at the v1.25.1 release (F-632, F-633) → `correction-sweeps/2026-11-06-v1.25.1-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-15 by «#434» (1 ID never used: F-616, `RESOLVED-INVALID`) → `correction-sweeps/2026-10-15-unused-id-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-12 at the P2AN006 v1.0.2 / v1.24.6 release (1 finding: F-575) → `correction-sweeps/2026-10-12-p2an006-v1.0.2-P2KB-CORRECTION-FINDINGS-archive.md`

> **Swept 2026-08-19** per `punch-list-maintenance`, as **rename-then-trim** (the archive is a
> git-tracked rename of the original; both files are subtractions from a preserved copy — see the
> skill's project overlay for why building the output loses content). 18 findings archived, 3,559 →
> 2,478 lines. **Classified by STATUS TOKEN only.** Sixteen findings whose headline reads "source
> fixed"/"tool fixed" **stayed open**, because their status is still `CONFIRMED` and most say
> "render owed" — this file's own rule is that a fix applied but not yet validated is NOT done. A
> first pass that trusted the prose would have archived all sixteen. Verified with
> `audit-register-hygiene.py --sweep-check`, which reads the pre-sweep revision out of git.
>
> **Swept 2026-08-15** per `punch-list-maintenance`: 129 closed findings archived, 3,161 lines → this
> file. The previous sweep was deferred on 2026-06-20 pending G-004 and G-005; G-005 closed
> 2026-07-04, and G-004's remainder was found to be out of KB scope entirely (see its entry), so the
> deferral's condition is discharged.

---

## Found by the from-Chip study (2026-12-01) — F-736 … F-741

Source: the from-Chip study (`engineering/analysis/2026-12-01-from-chip-study/STUDY.md`, S4, S6, S7) and its
Silicon Doc self-check (`…/sd-self-check.md`, NEW-1, NEW-2, NEW-4), filed under the register sprint plan
`engineering/history/sprints/FROM-CHIP-FINDINGS-REGISTER-SPRINT-PLAN.md` §1, §2, §6. The from-Chip inputs are hints and
ground nothing here; each finding rests on the Parallax document, the assembler, or a bench entry it names. Every
served line below was opened by the register's writer. The YAML is held (header), so each is decided into the
held batch.

### F-736 — the GETBRK page serves the Silicon Doc's CT-flag bits, one half of the document's own self-contradiction (E-096) — `CONFIRMED` (found 2026-12-01, E-096)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`language/pasm2/getbrk.yaml:46-47` serves "D[03] CT passed CT1, D[02] CT passed CT2, D[01] CT passed CT3". That is
the Silicon Doc's GETBRK layout (`silicon-doc-text.txt:2581`-`:2583`). The same document numbers CT1 as event 1 and
CT3 as event 3 (`:2040`, `:2042`), and no source settles which order the register follows (G-050).
Code-difference test: met. A program testing D[01] for CT1 reads CT3 if the served half is wrong.
Class search `grep -rnE "event-trap|D\[0?[13]\][^,;]{0,25}CT|bit ?[13][^,;]{0,15}CT.?passed" deliverables/ai/P2
--include=*.yaml`: `getbrk.yaml:40`, `:46-47`, `:94`, `debug_interrupt.yaml:218`; only `getbrk.yaml:46-47` state a CT
flag's bit. Not counted: the event-number lines (`event_system.yaml:30`, `:32`; `interrupts.yaml:89`;
`event_interrupt_config.yaml:89`, `:91`; and the other "CT-passed-CT1/CT3" names), which serve the event list both
halves share.
**Bench answer (2026-12-16, EF-280):** `GETBRK D WC` puts CT-passed-CT1 in D[01], CT2 in D[02] and CT3 in D[03] (the event-number order), 10 of 10 fresh-cog runs; the bench answers G-050 for the event-number half.
**Proposed correction:** `getbrk.yaml:46-47` serves D[01] = CT1, D[02] = CT2, D[03] = CT3 (EF-280), keeping the Silicon Doc's table attributed as its other half; the other fourteen flags stand. The earlier "mark unknown until VO-J-089" is superseded by the measurement.

### F-737 — the pulse-mode page serves the Silicon Doc's "0-0-1" example, one half of the document's own self-contradiction (E-097) — `CONFIRMED` (found 2026-12-01, E-097)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`architecture/smart-pins/smart-pin-00100-pulse-cycle-output.yaml:27` serves "X=$0002_0003: 3-clock period, high for 1
clock (pattern: 0-0-1)", and the example code's comments `:84` ("Generate 0-0-1 pattern") and `:90` ("0-0-1
repeating") repeat it. The Silicon Doc's rule (`:3972`, `:3974`) gives 1-0-0 for the same X; its example gives
0-0-1 (`:3980`); the Hardware Manual carries both (`:1103`, `:1106`). Which the pin does is G-051.
Code-difference test: met. A program that aligns work to the pulse's high clock aligns to the wrong clock if the
served half is wrong.
Class search `grep -rnE "0-0-1|1-0-0|high first|starts high" deliverables/ai/P2 --include=*.yaml`: the three lines
above only. Adjacent, not counted: `:46` ("Starts at next base period after Y written") states the start, not the
order.
**Bench answer (2026-12-16, EF-330):** with X = `$0002_0003` each three-clock base period is high on its first clock (1-0-0), 10 of 10 runs (Y = 8 and 10 fresh-cog runs with a flag anchor, not Y = 1,000). The rule (SD:3972, SD:3974) holds; the example (SD:3980) does not, for this X.
**Proposed correction:** `:27` states the period, the high time (one clock) and the order "1-0-0" at X = `$0002_0003` (EF-330), keeping the Silicon Doc's example attributed; `:84` and `:90` ("0-0-1") change to "1-0-0". The earlier "mark the order unknown until VO-J-091" is superseded by the measurement.

### F-738 — the LOC pages serve the relative field's unit in cog as silicon behaviour; it is the assembler's encoding (CP-031), and no bench has run it — `CONFIRMED` (found 2026-12-01, from-Chip study S6)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`language/pasm2/loc.yaml:14-15` ("address = PC + A, where A counts longs in cog and bytes in hub") and
`language/pasm2/concepts/branch_addressing.yaml:82-86` (`loc_relative`, `unit_in_cog: "longs"`, `unit_in_hub:
"bytes"`) state what the silicon does with the field. The only ground is CP-031 (`COMPILE-PROOFS.md:1278`), a
layout proof: it shows what the assembler writes, and says itself that it does not show what silicon does. `loc.yaml:19`
names it as the unit's source. The Silicon Doc groups LOC with JMP's 20-bit form (`silicon-doc-text.txt:5559-5568`)
and states no unit for LOC. No EF measures LOC (`EF-INDEX.md` has LOC only in lock rows).
Code-difference test: met. A cog program that computes an address from a relative LOC relies on the unit.
Class search `grep -rn 'LOC' deliverables/ai/P2 --include=*.yaml | grep -i 'long\|byte'`, lock/block/local/clock
hits set aside, plus `grep -rn 'unit_in_cog\|longs in cog'`: `loc.yaml:14`, `branch_addressing.yaml:85` (with `:86`).
Not counted: `concepts/instruction_encoding_key.yaml:163` (the CSV's "If R = 1 then PC += A", no unit),
`branch_addressing.yaml:114` (the JMP and S-branch source), `architecture/cog_state.yaml:306` (no unit).
**Bench answer (2026-12-16, EF-281):** in cog execution `LOC PA,#label` applies its relative 20-bit field as longs (PC + 1 + field), 6 of 6 cases over 3 fresh-cog runs × 2 loads; the served unit is confirmed on silicon and agrees with CP-031 (PA only; hub execution and other destinations not run).
**Proposed correction:** no wording change to the unit; cite EF-281 beside CP-031 at `loc.yaml:14-15` and `branch_addressing.yaml:82-86`. No PNut-TS punch-list item arises.

### F-739 — the block-move page serves WMLONG with an immediate D; WMLONG has no immediate-D form (E-098) — `CONFIRMED` (found 2026-12-01, E-098)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`language/pasm2/concepts/setq_block_ops.yaml:188` ("SETQ + WRLONG/WMLONG with an immediate D") and `:198`
("WRLONG/WMLONG, which write register longs, lookup RAM longs or an immediate value into hub RAM") follow the
Silicon Doc's fast-block-move prose (`:3269`). WMLONG's encoding has no L bit (`:3145`, `:5136`), and pnut-ts
v1.55.12 refuses `wmlong #5, ptra` (E-098). `wmlong.yaml:2` already serves the register-D form.
Code-difference test: met. A generator following `:188` emits a WMLONG fill that does not assemble.
Class search `grep -rn -i 'wmlong' deliverables/ai/P2 --include=*.yaml | grep -i 'immediate\|#D\|D/#\|filler\|fill'`:
`setq_block_ops.yaml:188`, `:198`, and `:199` (the source line, which quotes the prose).
**Proposed correction:** `:188` and `:198` name WRLONG alone for the immediate fill; `:199` keeps the quote and adds
that WMLONG's encoding (SD:3145) has no immediate D (E-098).

### F-740 — "results 55 clocks later" is served on 72 lines as the CORDIC latency; the Silicon Doc's own overlap demo counts 52 (E-099) — `CONFIRMED` (found 2026-12-01, E-099)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
The served figure follows the prose (SD:184, :3315). The same document's demo, on its own legend, has command 00
handed off at clock 2 and its result ready at 54 (SD:3441-3442, :3445, :3466). Three bench runs time a `GETQX`
after one `QMUL`, none from the hand-off: EF-053 (58-clock stall, the documented `GETQX` maximum), EF-117 (52 clocks
after a `CALL` and a `GETCT`), EF-178 (50 clocks). Whether they settle the count is G-052's first step.
Code-difference test: met. Overlapped code reads results with no wait at a count fixed by this figure.
Class search `grep -rnE -i '55 clocks|55-clock|fifty-five|latency_clocks: 55|55 cycles|55-cycle'
deliverables/ai/P2 --include=*.yaml`: 72 lines in 17 files: `architecture/cordic.yaml:22`, `:27`, `:208`, `:210`;
`architecture/cog.yaml:162`, `:224`; `architecture/p2-architecture-mental-model.yaml:98`;
`application-notes/p2an002-cordic-for-real-work.yaml:36`, `:44`, `:82`, `:103`, `:114`;
`guides/pasm2-getting-started.yaml:591`; `language/pasm2/concepts/cordic_solver.yaml:15`, `:74`, `:122`, `:161`;
`language/pasm2/qdiv.yaml:14`, `:25`, `:64`, `:80`, `:90`, `:112`; `qexp.yaml:14`, `:21`, `:31`, `:41`, `:56`;
`qfrac.yaml:14`, `:27`, `:58`, `:68`, `:91`; `qlog.yaml:15`, `:22`, `:30`, `:36`, `:42`, `:55`; `qmul.yaml:13`,
`:18`, `:32`, `:44`, `:60`, `:102`; `qrotate.yaml:15`, `:31`, `:47`, `:61`, `:75`, `:98`; `qsqrt.yaml:13`, `:19`,
`:35`, `:47`, `:61`, `:69`, `:85`, `:95`, `:116`; `qvector.yaml:14`, `:20`, `:30`, `:42`, `:62`;
`language/spin2/concepts/cordic_solver.yaml:113`, `:125`; `language/spin2/concepts/floating_point.yaml:115`, `:116`,
`:117`, `:210`; `language/spin2/constructs/inline_pasm.yaml:145`. The `54-stage`/`54 clocks long` lines state the
pipeline, which E-099 does not dispute.
**Bench update (2026-12-16, EF-293):** a GETQX started 56 or more clocks after a register-operand QMUL's end takes 2 clocks, one started 55 or fewer stalls and ends 58 clocks after the QMUL's end (= EF-053), 10 of 10 runs at each of 31 points over three loads. The hand-off is not observable from software, so 52 against 55 is not separated: this finding is not resolved and the entry stays held. VO-J-097 is DONE → EF-293 on that basis.
**Proposed correction:** the canonical `architecture/cordic.yaml:22` (`result_latency`) keeps the attributed 55 and
adds that the same document's overlap demo counts 52 (E-099), the figure not separable from 55 by software (EF-293 measures 58 clocks after the QMUL's end); the other 70
lines keep the attributed Parallax figure and, where they state it as a fact of their own, point at
`cordic.yaml` for the open question. When the bench speaks, every line follows it.

### F-741 — five instruction pages serve the PTR index as "5-bit"; a non-updating PTR offset is six bits, -32..+31 (E-101) — `CONFIRMED` (found 2026-12-01, E-101)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`language/pasm2/rdlong.yaml:39`, `wrlong.yaml:40`, `wrword.yaml:32`, `wrbyte.yaml:30`, `wmlong.yaml:39` ("a PTR
expression with a 5-bit scaled index (PTRx {[index5]})") and `concepts/addressing_modes.yaml:110` follow the Silicon
Doc's summary (SD:3158, :3164). The same section gives non-updating offsets INDEX6, -32..+31 (SD:3171, :3178), and
pnut-ts v1.55.12 accepts `ptra[-32]` and `ptra[31]` and refuses `[-33]` and `[32]` ("must range from -32 to 31");
the 5-bit field is the `++`/`--` step, 1..16 (SD:3172, :3179). On silicon, EF-174 read `RDLUT` with `PTRA[31]`,
`PTRA[-32]` and `PTRA++[16]` (the same index field, LUT scale 1). `addressing_modes.yaml:46` and `:119` already serve
-32..+31.
Code-difference test: met. A generator holding to five bits refuses offsets -32..-17 and 16..31 that assemble.
Class search `grep -rn -i '5-bit scaled\|index5\|5-bit.*index\|index.*5-bit\|five-bit' deliverables/ai/P2
--include=*.yaml`: the six lines above.
**Proposed correction:** the six lines read "a PTR expression with a scaled index (-32..+31, or 1..16 with `++`/`--`)".

---

## Found by the from-Chip bench (2026-12-16) — F-742 … F-749

Source: the accepted entries EF-261 … EF-382 in `engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md` (section "2026-12 from-Chip bench"), filed under `campaigns/2026-12-from-chip-bench/analysis/FILING-PLAN.md` §4 as ruled by the arbiter on 2026-12-16. The served lines below were read by the plan's writer on 2026-12-16; the plan records no class-search command for them. The «#542» class search (next section, F-750 … F-771) then searched every campaign entry, and its additions to F-742, F-743, F-745, F-747 and F-749 are marked in place. The YAML is held (header), so each is decided into the held batch. Existing findings the bench bears on were rewritten in place: F-664, F-685, F-689, F-701, F-702, F-703 (the pin-void re-runs and narrowings) and F-736, F-737, F-738, F-740 (the VO-driven entries).

### F-742 — the ADC pages serve the raw-mode WYPIN period as "the value in Y[13:0]"; EF-355 measures Y mod 512 — `CONFIRMED` (found 2026-12-16, EF-355)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-355: in ADC raw-bitstream mode (X %11_0101) the WYPIN period equals Y mod 512, with Y = 0 and Y = 512 both giving 512 (600 gave 88, 2000 gave 464, 16383 gave 511); SINC3 at 320 gave 320; SINC2 sampling ignored WYPIN. The Silicon Doc (SD:4387) and the served pages say WYPIN replaces the period with the value in Y[13:0]. Served lines: `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml:21-22`, `:62` ("replaces it with the value in Y[13:0]"); `architecture/smart_pins.yaml:561`, `:645`; `language/pasm2/wypin.yaml:44-45`. Not measured (list as inference): `smart-pin-11001-adc-external-clock.yaml:17`, `:31`, `:168`. Attributed quote, stays: `application-notes/p2an001-single-pin-instrumentation-adc.yaml:105`. Filtering modes (EF-355 left SINC2 filtering and SINC3 above 512 untested; run 2026-12-19 by EF-406, VO-J-190, `P2-EMPIRICAL-FINDINGS.md:6395`): a WYPIN period was used in full in SINC2 filtering at 600, 2,000, 11,585 and 16,383 clocks and in SINC3 at 600 (raw mode at 600 on the same path read 88); the wrap at 512 is raw mode's alone, and above 11,585 (SINC2) and 512 (SINC3) clocks the sample itself wraps modulo 2^27. Y = 512 cannot tell a wrap from none; SINC3 above 600, `%11001` and a WYPIN with DIR high were not run. So `application-notes/p2an003-dac-analog-signal-generation.yaml:131` ("In filtering mode WYPIN … can replace that period with any value in Y[13:0] up to 11,585 clocks") and `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml:214` (the 512 / 11,585 accumulator-width limits) are supported for the cases run: no entry for them. The lines that apply "Y[13:0]" to every mode but SINC2 sampling include raw mode and are the contradicted ones (`:21-22`, `:62`). Class search for EF-406 in `CLASS-SEARCH.md` of the follow-on campaign (term `Y[13:0]`, `WYPIN`, `512`, `11,585`).
**Proposed correction:** add: "in raw bitstream mode (X[5:4] = %11) the period is Y mod 512 (Y = 0 and 512 both give 512), measured at 8 values to 16,383; SINC3 at 320 as stated; in SINC2 filtering (600 to 16,383) and SINC3 (600) the period was used in full (EF-406)".

### F-743 — the NCO duty and NCO frequency pages serve Z as set to zero during reset; EF-337 measures that DIRL on a running pin keeps Z[31:16] in both modes — `CONFIRMED` (found 2026-12-16, EF-337)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-337: DIRL on a running NCO frequency or duty pin (X 16, Y `$8000_0000`, phase 0) kept Z[31:16]: 16 DIRL clocks read E = 300 and 16 read 316, in both modes; a fresh pin reads 316, a preset `$8000` reads 300. One X, Y and phase. Both modes were run (EF-337's frequency and duty rows read the same E = 316 / 300 shape), so the result bears on both pages. Parallax's documents say Z is set to zero for duty (SD:4031); for frequency SD:4014 says Z[15:0] is set to zero and is silent on Z[31:16]. Served lines: `architecture/smart-pins/smart-pin-00111-nco-duty.yaml:26` ("During reset (DIR=0), Z is set to zero"); `architecture/smart_pins.yaml:476` ("Z set to zero"); `architecture/smart_pins.yaml:475` (NCO frequency: its clause "Parallax's documents also give Z (all of it) as set to zero during reset" is read against by EF-337 for Z[31:16]; the same line's "Z[15:0] set to zero" is not tested, since EF-337 reads Z[31:16] only); `language/spin2/methods/wxpin.yaml:147` ("In NCO duty mode … Z is set to zero during reset"; added 2026-12-16 by the «#542» class search, `grep -rniE "Z (is )?set to zero"`). EF-399 (2026-12-19, `P2-EMPIRICAL-FINDINGS.md:6300`, VO-J-177) adds for NCO frequency: `RQPIN` read the value the writer left after `WRPIN #0`, and after a cog stop and another cog's start, about 10,000 clocks after the last write (3 runs per case); an NCO overflow and a `WXPIN` with DIR high do change it. It bears on the same four lines, as a second act that does not zero the result; not tested: a stop with DIR high, `PINCLEAR`, a chip reset. The result register's survival in the other modes is F-781.
**Proposed correction:** add at the four lines: "DIRL on a running pin kept Z[31:16] (one X, Y, phase); Parallax's documents say Z is set to zero". Add after it for NCO frequency: "RQPIN also read the last value after WRPIN #0 and after a cog stop and a new cog (EF-399; NCO frequency)". At `:475` the addition goes after the "Parallax's documents also give Z (all of it)" clause, and the `Z[15:0]` wording stands. Cross-ref F-707. Also raise a SOURCE-ERRATA candidate for SD:4031.

### F-744 — the sawtooth and triangle pages serve "Y=0 produces constant low output"; EF-339 and EF-396 measure highs with a frame count of 0 — `CONFIRMED` (found 2026-12-16, EF-339; triangle added 2026-12-19, EF-396)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-339: a sawtooth pin with frame count 0, Y = 0, base period 1 produced 3 highs (counted by a neighbouring totalizer) over 204,800 clocks, which span 3 frame ends; with frame 8 and Y = 0 it produced none. Start-up bursts are not excluded. Parallax's document says Y = 0 gives constant low (SD:4065). EF-396 (2026-12-19, `P2-EMPIRICAL-FINDINGS.md:6261`, VO-J-188) places them and runs the triangle: with a frame count of 0 (65,536) and Y = 0 at base period 1, the sawtooth put a 1-clock high on the pad at the end of each 65,536-clock frame (edges at 65,607 and 65,608, then 131,143 and 131,144, then 196,679 and 196,680; the `DIRH` pad sample is 71) and the triangle a 1-clock high at the start (72, 73) and then a 2-clock high every 131,072 clocks (131,143 and 131,145; 262,215 and 262,217); with frame 8 neither showed a high in 1,016 clocks (3 runs identical, one board). Not tested: other base periods, frame counts other than 0 and 8, Y = 0 written while the pin runs. Source erratum: E-102 (SD:4048 and SD:4065, "a zero will always output a low", repeated at HM:1141 and HM:1150). Served lines: `architecture/smart-pins/smart-pin-01001-pwm-sawtooth.yaml:77` and `architecture/smart-pins/smart-pin-01000-pwm-triangle.yaml:78` (both "Y=0 produces constant low output"). The triangle's `:79` ("Y=frame period value produces constant high") was not tested and stays. Class search (follow-on `CLASS-SEARCH.md`, EF-396): no other served line states the Y = 0 rule.
**Proposed correction:** scope note at both lines: "with a frame count of 0 (65,536), Y = 0 still put highs on the pad: one 1-clock high per frame for the sawtooth, and for the triangle one at the start and then a 2-clock high every 131,072 clocks (EF-396; base period 1); with frame 8 none".

### F-745 — the GETPTR and RFVAR pages serve "next unread byte"; EF-304 and EF-305 measure a linear count past a block wrap — `CONFIRMED` (found 2026-12-16, EF-304, EF-305)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-304: after an RDFAST block-count-1 wrap GETPTR keeps B + 4k (68 at k = 17) while the data wraps to long 0 (5 of 5 runs × 3 loads). EF-305: a block count 1 at B + u (u = 1..3) reads to the end of the 64-byte block, then wraps to B; GETPTR − B = 80 + u after 80 reads. Related: EF-160, XF-019. Served lines: `language/pasm2/getptr.yaml:20`, `language/pasm2/rfvar.yaml:37`, `language/pasm2/rfvars.yaml:35` ("next unread byte"); and, found by the «#542» class search (2026-12-16), the same "next address" claim for XBYTE at `architecture/xbyte_engine.yaml:326` ("PB the hub address of the next bytecode") and `:335` ("GETPTR PB: get the next bytecode address into PB"), as a scope note only: XBYTE with a block count was not run.
**Proposed correction:** add: "after a block wrap GETPTR keeps counting linearly (B + bytes read), not the wrapped address".

### F-746 — the OUT-bit selector pages serve no DIR condition; EF-277 and EF-278 measure the selector reading DIR AND OUT — `CONFIRMED` (found 2026-12-16, EF-277, EF-278)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-277: on P1 and P3 the own-OUT A selector (`%0100`) read DIR AND OUT through an 11-step sequence in Pin Logic (float and fast drive), Pin Schmitt and through the B selector; with P2 on float drive and P0 driving the pad opposite to OUT it followed OUT, not the pad (3 of 3 runs). EF-278 (post hoc, lower confidence): with cog 0 and an engine cog each setting their own DIR and OUT it read "each cog's DIR AND OUT, ORed over the cogs". Scope: on this board. Served lines: `language/spin2/symbols/spin2-builtin-symbols-complete.yaml:200-211` (`P_OUTBIT_A`, "Select OUT bit for A input") and `:920-931` (`P_OUTBIT_B`); `language/pasm2/wrpin.yaml:58-60`, `:68`; `architecture/smart_pins.yaml:197`, `:277`, `:329`; `architecture/io_pin_timing.yaml:118-119`, `:126`; `architecture/streamer/pin-capture.yaml:82`; `application-notes/p2an004…yaml:108`. Lines `:277`, `pin-capture.yaml:82` and `p2an004:108` come from VO-J-176's list and were not reopened.
**Proposed correction:** add the DIR condition: "the selector reads this pin's OUT AND DIR (per cog, ORed over cogs; P1–P3, Pin Logic and Pin Schmitt, one board), not OUT alone".

### F-747 — the P2AN001 page says "the pin-to-pin spread is unknown"; EF-359 measures the on-chip GIO and VIO references differing pin to pin — `CONFIRMED` (a scope note) (found 2026-12-16, EF-359)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-359: in each pin's own frame (Z0/Z1 = 0/8,192; own GIO and VIO) P4–P15 differ in GIO by up to 6.0 % and in VIO by up to 4.7 % of the VIO − GIO span, more within a four-pin group than between groups (GIO pooled 1,250..1,577, as the ledger records it; corrected 2026-12-16 from "1,586", a figure not in the log; all 66 GIO pin pairs and 64 of 66 VIO pairs disjoint; widest within-group VIO range 196). Counts only; the external-voltage spread stays open (VO-X-002). Served line: `application-notes/p2an001-single-pin-instrumentation-adc.yaml:100`.
**Proposed correction:** scope: "the on-chip GIO and VIO references differ pin to pin by up to 6.0 % and 4.7 % of span (counts). Calibrate each ADC pin against its own GIO and VIO readings and never carry one pin's calibration to another." The absolute-voltage spread is VO-X-002's (external reference) and is not served.

### F-748 — the async-transmit page says "Not documented: the Z register in this mode"; EF-380 reads Z as the shifter — `CONFIRMED` (found 2026-12-16, EF-380; a post-hoc reading of printed values, no pre-registered class)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-380: RDPIN Z on an async-TX pin holds the written word, then rotates right one place every 8 clocks (the LSB re-entering at bit 31) for 8 changes, and a 1 enters at the ninth change, first read at the clock busy first reads clear; shown for `$55` and `$AA`, run 1 printed, 3 runs alike, one bit period and one word set. Served lines: `architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml:36-37` ("Not documented: the Z register in this mode"). `:44` ("C = 0 means the transmission has completed") is consistent with EF-353 (an issue-frame statement) and, from 2026-12-19, with EF-408 (VO-J-095; the first `RDPIN WC` to read busy clear issued 10 bit periods + 5 clocks after the `WYPIN` at 8, 12 and 16 clocks a bit, agreeing with SD:4704-4705): no change to that clause. What code may do at that clear (EF-419, VO-J-198) is carried by F-775, which owns `:44`. The same line's "can be polled starting three clocks after the WYPIN" is a different subject and is F-775.
**Proposed correction:** fill `:36-37`: "Z is the shifter" (one bit period, 8-bit word), stated as a printed reading.

### F-749 — the smart-pin pages say "Not documented" for what `RDPIN`'s C is in most modes; EF-381 and EF-407 read it as 0 in the ADC modes, and EF-426 as Z[31] in five count and receive modes — `CONFIRMED` (a scope note) (found 2026-12-16, EF-381; raw mode added 2026-12-19, EF-407; five modes added 2026-12-22, EF-426)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-381: C read 0 in 16 of 16 RDPIN and RQPIN reads in SINC2 sampling, SINC2 filtering and SINC3, at GIO and VIO. Z[31] was also 0 in those reads, so they cannot separate "C as a mode flag" from "C as the MSB of Z". Raw mode was not claimed by EF-381 (its rows differ between runs, recorded as unexplained in the filing plan §5); EF-407 claims C for it below. Served line: `architecture/smart_pins.yaml:463`; and, found by the «#542» class search (2026-12-16), the mode's own page, `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml:212` ("Not documented: the C flag of RDPIN in this mode"). The external-clock page's same sentence (`smart-pin-11001-adc-external-clock.yaml:171`) was not run and stays. Two more readings bear on `:463`: EF-338 (transition output read C = 0; what C means not tested) and EF-352 (a long repository read C = 0 with bit 31 of its long clear, which does not tell C = Z[31] from C = 0; it is not evidence that C is the MSB of Z there). Raw mode, run 2026-12-19 by EF-407 (VO-J-195, `P2-EMPIRICAL-FINDINGS.md:6408`): in `%11000` with X `%11_0101` C of `RDPIN` and `RQPIN` read 0 in every one of 2,016 reads while Z[31] was 1 in 1,008 of them (16 reads × 7 inputs × 3 runs × 2 instructions × 3 loads; the pin held high and low, GIO, VIO and a mid-level DAC input), so in raw mode C is not the MSB of Z; the scope mode `%11010` read C 1 in 16 of 16 with its trigger armed on the same code. "Read 0" does not tell a flag that can be 1 under other conditions from a constant; other X, `%11001` and other pins were not run. The external-clock page's same sentence (`smart-pin-11001-adc-external-clock.yaml:171`) was not run and stays.
EF-426 (2026-12-22, "2026-12 from-Chip last bench", VO-J-212): in `%01011`, `%01101`, `%01110`, `%11101` and `%11111`, C of `RDPIN` and `RQPIN` equalled Z[31] in every counted read, and Spin2 `RDPIN()` and `RQPIN()` returned the whole 32-bit value (both values of Z[31] in each mode; in the three count modes the counts were −7 to 7, so bit 31 is not told from the other sign bits there). It is a result for these five modes, not a rule for all: raw ADC read C = 0 with Z[31] set (EF-407). EF-431 (filed 2026-12-22 from the BV-09 log) adds the long repository: C read bit 31 of the long at both values; in the same run NCO frequency and pulse/cycle pins holding a value with bit 31 set read C = 1, so EF-395's pulse/cycle C = 0 was the C of a zero result. The Spin2 methods run `rdpin x,x wc` (`rqpin x,x wc`) then `bitc x,#31` (interpreter v55 `:1129-1131`), so where C is bit 31 they return the whole value. Further served lines it answers: `smart-pin-01011-quadrature-encoder.yaml:97`, `smart-pin-01101-a-rise-inc-dec-by-b.yaml:105`, `smart-pin-01110-count-a-edges-optional-b-dec.yaml:127`, `smart-pin-11101-sync-serial-receive.yaml:195`, `smart-pin-11111-async-serial-receive.yaml:249`, `spi-implementation-guide.yaml:43-45`. Class search: follow-on `CLASS-SEARCH.md`, EF-426.
**Proposed correction:** the answer for code. At the six mode lines above: "C is Z[31] in this mode, so the Spin2 `RDPIN()` and `RQPIN()` methods return the whole 32-bit value (EF-426)"; `%01110` was run with Y[0] = 1 and `%11101` with X[5] = 0, so those two pages name that setting and send the other one to inline PASM2 `RDPIN`, right whatever C is. At `:463`: C = Z[31] in those five modes and in long repository mode (EF-431), where the Spin2 methods are whole; C reads 0 in the ADC modes of `%11000` (EF-381, EF-407: in raw mode Z[31] can be 1, so read snapshots with inline PASM2 `RDPIN`); keep the documented flags (`%10000`, `%11010`, `%11011`, `%11110`); in every other mode read all 32 bits with inline PASM2 `RDPIN` or `RQPIN`, which is right whatever C is. `smart-pin-00001…:138-140` (and `:78`): "C is bit 31 of the long in this mode, so the Spin2 `RDPIN()` and `RQPIN()` methods return the whole long (EF-431)"; its source line `:152` cites EF-431. `smart-pin-11000…:212` states that C read 0 and keeps the inline `RDPIN`.

## Found by the from-Chip bench class search (2026-12-16) — F-750 … F-771

Source: the served-line class search of every accepted campaign entry, EF-252 … EF-382, recorded with each ruling in `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/analysis/CLASS-SEARCH.md` («#542»): four forward batches (entry → served files → mnemonic and subject greps), a blind second-reader sample, and a reverse sweep of all 537 served "Not documented" lines against the 131 entries. Each entry below names the command that reproduces its served-line list (run from `deliverables/ai/P2/`, `--include=*.yaml`). The YAML is held (header), so each is decided into the held batch. Bench-owed remainders are VO rows in `VERIFICATION-OPPORTUNITIES.md`, named in each entry.

### F-750 — the COGINIT and COGSPIN pages serve C = 1 as failure and a 0..7 result as success; for a named cog neither holds, in PASM2 or Spin2 — `CONFIRMED` (found 2026-12-16, EF-297; the Spin2, running-cog and id 8..15 cases added 2026-12-22, EF-411, EF-429, EF-430)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
The Silicon Doc reads C = 1 as "not started" for the new-cog forms (SD:383-392) and states nothing for a named cog. EF-411 (`P2-EMPIRICAL-FINDINGS.md`, section "2026-12 from-Chip last bench"): with every other cog running, a named start of stopped cog 1, 3, 5 or 7 started it while PASM2 `COGINIT WC` read C = 1 and Spin2 `COGINIT()` and `COGSPIN()` returned `$8000_000n`; for cogs 2, 4 and 6, and for every cog with only cog 0 running, C was 0 and the result n (extends EF-297 and EF-386). EF-429: naming a running cog (1..7) replaced its program every time, by all three forms; C and bit 31 followed the free-cog search that D[0] selects, so with all eight running each of these starts returned its cog id with bit 31 set. EF-430: ids 8..15 (PASM2 `COGINIT` and Spin2 `COGINIT()`) started nothing and disturbed no cog, and C and the result did not show it (with only cog 0 running, 9 returned 9). A failed new-cog start returned `$8000_000F` (EF-120, EF-411); the pair forms were not run with none free, and their `$8000_000F` rests on D = `$F` on failure (`coginit.yaml:5`) and the interpreter's `BITC x,#31`. Cog 0 as a named cog and a cog naming itself were not run.
Served lines: `language/pasm2/coginit.yaml:5` ("C is set on failure or cleared on success"; the format `%E_N_xVVV`, which reads as bit 3 ignored for a named cog, against EF-430), `:14`, `:17`, `:28`; `language/spin2/methods/coginit.yaml:12`, `:53` ("0-7: Successfully started cog number"), `:54` (the `< 0` test, right for the new-cog form it names); `language/spin2/methods/cogspin.yaml:11`, `:53`, `:54`, `:199`; `language/spin2/methods/cogstop.yaml:58-61` (the restart example returns a named start's result to its caller); `guides/quick-queries.yaml:199` ("Check COGINIT return value"). No served example tests a named start with `< 0` or with `IF_C`: the `< 0` and `>= 0` tests found follow a new-cog start (`spin2/methods/coginit.yaml:86`, `cogspin.yaml:124`, the Spin2 pattern, concept, construct and idiom pages). Class search: follow-on `CLASS-SEARCH.md`, EF-411, EF-429, EF-430.
**Proposed correction:** the answer for code. Describe the Spin2 result as two fields, not as a signed number: bit 31 is the instruction's C, and the low four bits are the cog id (`$F` when a free-cog start failed). For a named cog, bit 31 (C in PASM2) is not a success test: keep the number in 0..7 and the start takes place, and naming a running cog replaces its program; an id of 8..15 starts nothing, and neither field shows it. What bit 31 does report, in every case run (EF-411, EF-429, EF-430; no document states it), is the free-cog search at the moment of the call, a stopped named cog counting as free: for an even id, set means no cog was free, so for ids 2, 4 and 6 the named cog was itself running and has been replaced; for an odd id, set means only that no even/odd pair was wholly free, which does not say whether the named cog was running. Clear never shows that the named cog was idle. To use the id from a named start, mask it (`result & $F`). To know whether the cog was busy, call `COGCHK` before the start. "C = 1" or bit 31 set means not started only when any free cog is asked for (`NEWCOG`, `COGEXEC_NEW`, `HUBEXEC_NEW` and the pair forms), where a failed start is D = `$F` in PASM2 and `$8000_000F` from the Spin2 expression. There `< 0` is a valid test, because it reads bit 31. At `coginit.yaml:5`, `:14`, `:17`, `:28` scope C and `$F` to the free-cog forms, and write the named form as `%E_0_0VVV`; at the Spin2 `returns` lines add "a named start can return `$8000_000n` although cog n started"; `cogstop.yaml:58-61` says its result is not a success test; `quick-queries.yaml:199` says "of a `COGEXEC_NEW` or `NEWCOG` start".

### F-751 — the COGID page leaves its WC field width to two documents; EF-298 measures no alias at n = 8..15, and the LOCKNEW pages do not say what D holds on failure — `CONFIRMED` (found 2026-12-16, EF-298)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-298: `COGID n WC` for n = 8..15 read C = 0 with cogs 0 and 1 running (mask for n = 15..0 `%0000000000000011`), so n − 8 is not aliased; a `LOCKNEW` failing with 15 of 16 locks taken set C = 1 and wrote D = `$0000_000F` (the preset `$5A5A_0B0B` overwritten). `$F` is also the held lock 15's number (the debugger's) and COGINIT's failure value; these are not separated. Served lines: `language/pasm2/cogid.yaml:5`, `:9`, `:10` (Dest[3:0] in two documents, Dest[2:0] in the PASM2 Manual); `language/pasm2/locknew.yaml:13-15` and `architecture/locks.yaml:148-152` (D on failure unstated). Class search: `grep -rnE "Dest\[2:0\]|D\[2:0\]" language/pasm2/cogid.yaml language/spin2`; `grep -rniE "no lock is available|all locks are already allocated|no LOCK is available"` (the Spin2 `locknew.yaml:11`, `:102`, `:111` give the Spin2 method's result, which is F-790). `cogstop.yaml:8`, `:15` and `cogbrk.yaml:31` carry the same two-width wording and were not tested: they stay. EF-390 (2026-12-19, `P2-EMPIRICAL-FINDINGS.md:6179`, VO-J-184, from this entry) runs the owed case in an image with no debugger: `LOCKNEW` with all 16 locks allocated wrote D = `$0000_000F`, with or without `WC`, and with `WC` set C = 1, whichever cog held or was given lock 15 (six lock states, two cogs, two presets of D: 36 rows, all `$F`; build without `-d`, plain serial on P62; 3 runs identical). So `$F` is not the debugger's lock number. `$F` is also what a successful `LOCKNEW` of lock 15 writes, so only C (with `WC`) tells the two apart; a fixed failure value `$F` is not separable from "the highest lock number" because `LOCKNEW` fails only when all 16 are allocated. Served lines that are incomplete for a failing LOCKNEW: `language/pasm2/locknew.yaml:13-15` ("D will be written with the LOCK number (0 to 15)") and `architecture/locks.yaml:148-152` ("If an unallocated lock is available, its number is written into D"). Class search (follow-on `CLASS-SEARCH.md`, EF-390): `language/pasm2/locknew.yaml` and `architecture/locks.yaml` read; the Spin2 `language/spin2/methods/locknew.yaml:11` and `:17` return a negative value on failure by the interpreter's `bitc x,#31` and are unaffected.
**Proposed correction:** at `cogid.yaml`: "with WC, n = 8..15 read C = 0 with cogs 0 and 1 running (EF-298): the Dest[3:0] reading". At the LOCKNEW lines: "with all 16 locks allocated LOCKNEW wrote D = `$F`, with or without WC, and with WC set C = 1 (EF-298, EF-390; no debugger lock in the second); `$F` is also lock 15's number when it succeeds, so test C".

### F-752 — the cog-state page says the ALT instructions do not apply past a SKIP-cancelled instruction; EF-283 measures ALTR carrying on under SKIPF — `CONFIRMED` (an omission) (found 2026-12-16, EF-283)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-283: an `ALTR` before a SKIPF-skipped instruction in cog execution applied to the next executed instruction (CARRIES-ON), while the SKIP form used it up (3 runs × 2 loads, pattern `%010`). The contrast is recorded with no mechanism. Served line: `architecture/cog_state.yaml:112` (`across_skipped_instruction`, SKIP only; its key reads as covering skipped instructions generally). Class search: `grep -rniE "across_skipped|SKIPF.{0,60}ALT|ALT.{0,60}SKIPF"` (1 line). EF-384 (2026-12-19, `P2-EMPIRICAL-FINDINGS.md:6101`, VO-J-185, from this entry) runs the other forms: `ALTR`, `ALTD`, `ALTS` and `ALTI` placed directly before a skipped instruction, in cog execution: under `SKIPF` the alteration applied to the next instruction that executes; under `SKIP` it was used up and the next instruction that executes was unaltered; the same for one and for two skipped instructions (four forms × SKIPF and SKIP × patterns `%010` and `%0110`, 16 cells, 3 runs identical, `MOV` as the skipped instruction). So the served `ALTD, ALTS and ALTR do not apply past an instruction SKIP cancels` stands for `SKIP` and is incomplete for `SKIPF`, and `ALTI` is not named. Not tested: hub execution (where SKIPF acts as SKIP), ALTs with a register base, `ALTI` fields other than D, skipped instructions other than `MOV`; "used up" does not tell an ALT consumed by the cancelled instruction from one dropped. Class search (follow-on `CLASS-SEARCH.md`, EF-384): the same grep widened to `skip.{0,80}ALT` and `ALT[RDSI].{0,80}(skip|cancel)` over the KB found 8 lines: `cog_state.yaml:112` and `:121` (its source line, EF-110); `setq_block_ops.yaml:29` (an `ALTD` cancelling a block-size PTRx delta, not skipping); and `instruction_skipping.yaml:38`, `:41`, `:179` and `skipf_branching.yaml:36`, which describe stepping over and cancelling skipped instructions and do not mention an ALT.
**Proposed correction:** add: "under SKIPF an ALTR, ALTD, ALTS or ALTI applied to the next executed instruction instead; under SKIP it was used up (EF-283, EF-384; cog execution, `MOV` skipped, patterns `%010` and `%0110`)".

### F-753 — the event and cog-state pages say the CT and SE flags' state at cog start is not documented; EF-287 reads a never-used cog's — `CONFIRMED` (found 2026-12-16, EF-287)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-287: at its first instruction a never-used cog read CT1, CT2 and CT3 set and SE1..SE4 clear (the entry's control). Cog 0's reading after a serial RAM load of a `-d` image (CT2, CT3, SE1 set; CT1, SE2..4 clear) is not cog-start state: the entry cannot tell a boot-ROM, Spin2 start-up or debugger residue from the program's own first instructions, so it is not served. Served lines: `architecture/event_system.yaml:77-78`, and `cleared_on_cog_start: "Not documented"` at `:89`, `:94`, `:99` (CT1..CT3), `:104`, `:109`, `:114`, `:119` (SE1..SE4); `architecture/cog_state.yaml:198` (`free_cog`, "the state of the other twelve flags"). Class search: `grep -rnE "cleared_on_cog_start: \"Not documented"` (12 lines; `:124`…`:144` are events 8..12, not read) and `grep -rniE "other twelve flags|state of the flag at cog start"`. `cog_state.yaml:197` (a running cog) stays.
**Proposed correction:** at the seven rows and `:198`: "a never-used cog read CT1..CT3 set and SE1..SE4 clear at its first instruction (EF-287)". A re-started cog is F-670's (EF-149, EF-216). For events 8..12 in a never-used cog serve the form that is right in any start state: "before waiting on or testing an event, clear it with an instruction its `cleared_by` list names (`SETPAT`, `RDFAST`/`WRFAST`/`FBLOCK`, `XINIT`/`XZERO`/`XCONT`, or its `POLLxxx`)."

### F-754 — the cog-state page lists what a cog start clears and says nothing of a SETSEn setting; EF-288 measures SETSE1's setting surviving a restart — `CONFIRMED` (an omission) (found 2026-12-16, EF-288)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-288: a cog's `SETSE1` setting survived that cog stopping itself and cog 0 restarting it with an explicit `COGINIT`: the restarted program, with no `SETSE1`, saw SE1 fire on the configured LUT accesses, and the flag was clear on entry (3 of 3 runs, one cog, SETSE1 only). Where the setting is stored stays not documented (`event_system.yaml:163`, `:167`, `:171`, `:175`). Served lines: `architecture/cog_state.yaml:196-198` (`coginit:` block). Class search: `grep -rniE "SETSE.{0,80}(survive|COGINIT|restart|cog start)"` (no line states it).
**Proposed correction:** add to the `coginit:` block: "a SETSE1 setting survived the cog stopping itself and an explicit COGINIT restart; SE1 was clear on entry (EF-288). A program that uses an SE event, or relies on one being off, writes its own `SETSEn` at start (`SETSEn #0` to disable) and does not rely on a cog start to reset it."

### F-755 — the capture pages serve base reads at P32..P46 from EF-105; that clause was taken on pins this board does not break out, and EF-268 re-files it at P16..P31 — `CONFIRMED` (found 2026-12-16, EF-268)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-268: every 4-pin capture base (P16, P20, P24, P28) and every 2-pin base (P16..P30) read the group or pair the base names; with the first groups' levels swapped, base P20 decoded group 0 and base P18 pair 0. It replaces EF-105's capture clause ("Bases P32..P47 only" becomes bases P16..P31); EF-105's plain-pin and smart-pin clauses stand. Served lines: `architecture/streamer/pin-capture.yaml:147` (`base_reads`, P32..P46 and P32/P36/P40/P44); citations of EF-105 for the capture clause at `pin-capture.yaml:151`, `:188` and `architecture/streamer/pin-selection.yaml:114`, `:212`. Class search: `grep -rnE "P32\.\.P4[67]|P32, P36"` (`pin-capture.yaml:172` is F-702's scope line) and `grep -rn "EF-105" architecture/streamer`. Separate from F-703 (lane order).
**Proposed correction:** `:147` states the bases measured, P16..P31 (4-pin P16/P20/P24/P28; 2-pin P16..P30), and the four citations name EF-268 for the capture clause.

### F-756 — the LOCKREL pages serve C as "the lock is currently taken"; EF-299 reads the holder's own LOCKREL WC as C = 0 — `CONFIRMED` (a scope note) (found 2026-12-16, EF-299)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-299: the holder's own `LOCKREL D WC` read C = 0 and D = its own id; another cog's `LOCKREL` while the lock was held read C = 1 and D = the holder's id. The entry notes "C = 1 only when held by another cog" reads the same; the mechanism is not isolated. Served lines: `architecture/locks.yaml:134`, `:184`, `:193`, `:321`; `language/pasm2/lockrel.yaml:6`, `:27`; `language/pasm2/concepts/multi_cog_synchronization.yaml:39`. Class search: `grep -rn "currently taken"` (8 lines; `locks.yaml:54` describes the query, unaffected).
**Proposed correction:** add the two measured cases: "the holder's own LOCKREL WC read C = 0 (D = its id); another cog's, while held, read C = 1 (D = the holder's id) (EF-299)".

### F-757 — served lines cite EF-011, EF-013 and EF-015 for results EF-261, EF-263 and EF-265 re-filed on the bench — `CONFIRMED` (a citation re-grounding) (found 2026-12-16, EF-261, EF-263, EF-265)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-263 replaces EF-013 (NCO Y = 0 gives no IN events); EF-265 replaces EF-015 (a timer's RDPIN acknowledge restarts the measurement); EF-261 replaces EF-011's test60..test63 part (init order for pulse, NCO, async TX and DAC-noise), while EF-011's `test4` (transition) clause stands (arbiter ruling, 2026-12-16). The served wording agrees with each re-filed result; only the citation moves. Served lines: `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml:32`, `:171` (EF-013); `architecture/smart-pins/smart-pin-10010-time-x-a-events.yaml:101` (EF-015); `language/pasm2/wypin.yaml:73`, `architecture/smart_pins.yaml:105`, `architecture/smart-pins/smart-pin-00100-pulse-cycle-output.yaml:170`, `smart-pin-00110-nco-frequency.yaml:172`, `language/pasm2/concepts/basic-io.yaml:284`, `language/spin2/concepts/basic-io.yaml:235`, `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml:173` (EF-011). Class search: `grep -rnE "EF-0?1[135]\b"` (11 lines); `smart-pin-00101-transition-output.yaml:175` cites EF-011 for transition, the clause that stands: unchanged. The two `basic-io` lines and `:173` were found by this command, not by the survey.
**Proposed correction:** cite EF-263 for EF-013 and EF-265 for EF-015; at the EF-011 lines cite EF-261 for pulse, NCO, async TX and DAC-noise and keep EF-011 for transition.

### F-758 — the transition page says the time from a WYPIN to the first base-period boundary is not documented; EF-333 measures it — `CONFIRMED` (found 2026-12-16, EF-333)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-333: a pulse/cycle or transition pin (X = 3, 4, 5, 7, 12; Y = 1) started by DIRH runs its base periods on a grid from one clock after DIRH, and a WYPIN starts the train at the first grid point after it, 1 to X clocks later (10 of 10 rows, 3 of 3 runs each). The WYPIN's frame against DRVH's is not calibrated. Served line: `architecture/smart-pins/smart-pin-00101-transition-output.yaml:46` ("the time from the write to that first base period boundary is not documented"). Class search: `grep -rniE "first base period boundary"` (1 line); the pulse page states no lead.
**Proposed correction:** "a WYPIN started the train at the first base-period boundary after it, 1 to X clocks later (EF-333; X = 3..12, Y = 1)".

### F-759 — the transition page says its Z result is not documented; EF-338 reads it — `CONFIRMED` (found 2026-12-16, EF-338)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-338: RQPIN and RDPIN of a transition pin (X = 4) returned `$0000_0001` with C = 0 after a Y = 3 train, after a Y = 4 train and with no train; RQPIN left IN set and RDPIN cleared it. Z during a train, other counts and what C means were not tested. Served line: `architecture/smart-pins/smart-pin-00101-transition-output.yaml:35` (`z_register: "Not documented: …"`). Class search: `grep -rn "z_register" architecture/smart-pins/smart-pin-00101-transition-output.yaml`. The pulse page's Z line (`smart-pin-00100…:36`) was not tested and stays.
**Proposed correction:** "after a train, and with none, RDPIN/RQPIN read `$0000_0001`, C = 0 (EF-338; X = 4). IN, not Z, signals that the train is complete." Nothing is served about Z during a train: no document gives it a meaning and no code reads it.

### F-760 — the mental-model page says whether a crossing word or long is one atomic operation is not documented; EF-319 bounds it — `CONFIRMED` (a scope note) (found 2026-12-16, EF-319)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-319: crossing writes (WRLONG at X + 1..3, WRWORD at X + 3) by an unloaded writer were never read mixed by crossing reads on 7 cog pairs, all CT phases, 3 loads, while two WRLONGs 9 clocks apart read mixed in every pair: a split whose parts land 9 or more clocks apart is excluded; 1 to 8 clocks is not, so atomicity is not established. Served line: `architecture/p2-architecture-mental-model.yaml:111`. Class search: `grep -rniE "crosses a hub long boundary is one atomic"` (1 line); `hub.yaml:102` limits atomicity to one operation on one resource and stands. EF-389 (2026-12-19, `P2-EMPIRICAL-FINDINGS.md:6166`, VO-J-063) runs the loaded half: while a cog's FIFO was being drawn by the streamer (an `RFLONG` command, one long per 2 clocks), its `WRLONG` or `WRWORD` across a hub long boundary was seen by another cog half written (first split read `$C396_E100 $0000_0000` where the whole write is `$C396_E100 $0000_00A5`), and its `RDLONG` or `RDWORD` across one returned one part from before and one from after another cog's write; the same accesses with the FIFO not drawn were never seen split, nor was an aligned access (`WRLONG`/`RDLONG` at X + 1..3, `WRWORD`/`RDWORD` at X + 3, 7 cog pairs, 8 CT phases; split in 16 of 904 trials per pair in each of the eight cases, one FIFO start phase and lead time, so not a rate). Not tested: other start phases and lead times, hub execution as the load, `WRFAST`, block moves; EF-319's limit for an undrawn FIFO (a split of 1 to 8 clocks is not excluded) stands. So the "Not documented" clause at `architecture/p2-architecture-mental-model.yaml:111` is now answered for a drawn FIFO. Served lines the result bears on (class search, follow-on `CLASS-SEARCH.md`, EF-389): the cost-only notes `language/pasm2/rdlong.yaml:13`, `wrlong.yaml:13`, `rdword.yaml:13`, `wrword.yaml:13` ("+1 clock if the long crosses a hub long", "the word" on the word pages; silent on atomicity); `language/pasm2/alignl.yaml:27` and `alignw.yaml:25` ("Hub RAM has no special alignment rules for words and longs", which a reader may take as no hazard); `architecture/hub.yaml:102` ("makes a single operation on one such resource atomic": a crossing access is not one operation here when the FIFO is drawn). Supported, no change: the "a single hub long is atomic" lines of `application-notes/p2an007-data-structures-new-facilities.yaml:53`, `:110`, `:118`, `:122` and `language/pasm2/concepts/multi_cog_synchronization.yaml:76` concern an aligned long, which EF-389 never saw split.
EF-417 (2026-12-22, `P2-EMPIRICAL-FINDINGS.md`, "2026-12 from-Chip last bench", VO-J-063) closes the case with no FIFO running: a crossing `WRLONG` or `WRWORD` became visible to other cogs in two parts, the lower long first, and a crossing `RDLONG` or `RDWORD` sampled the lower long first; the reads bound the gap to 0 to 2 clocks and SD:2999 makes it 1. So a crossing access is two accesses with or without a FIFO load, and `architecture/hub.yaml:102` ("makes a single operation on one such resource atomic") needs the same scope. Cases: X in slices 0 and 7, cogs 1..7, cog execution, one writer.
**Proposed correction:** the answer for code: a word or long that crosses a hub long boundary is not atomic. Another cog can read it half old and half new: the lower long is written and sampled first, one clock ahead of the upper (EF-417; EF-389 with the FIFO drawn). Keep any value shared between cogs long-aligned (an aligned long was never seen split), or guard it with a lock. Serve this at `p2-architecture-mental-model.yaml:111` in place of the "Not documented" clause, scope `hub.yaml:102` to an access within one long, and point to it from the four read and write pages, `alignl.yaml:27` and `alignw.yaml:25`.

### F-761 — the NCO frequency page serves its Z as "32-bit phase accumulator"; EF-345 reads RQPIN as a held value, not the running accumulator — `CONFIRMED` (found 2026-12-16, EF-345)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-345: on NCO frequency (X 1, Y `$0100_1234`) RQPIN returned 256·Y twice, 16 clocks apart, then 512·Y after the next IN rise, and the same value after DIRL: held between IN rises, not the running accumulator. One X and Y. Served line: `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml:35` (`z_register: function: "32-bit phase accumulator"`). The reset clause (`:45`, `smart_pins.yaml:475`, "Z[15:0] set to zero") concerns the accumulator, which the entry did not read: unaffected. `smart_pins.yaml:460` ("Result/accumulator") is the generic Z row for all modes and stays. Class search: `grep -rniE "phase accumulator"` (the streamer lines concern the streamer's NCO).
**Proposed correction:** add at `:35`: "RDPIN/RQPIN read a value held between IN rises (256·Y, then 512·Y, at X 1), not the running accumulator (EF-345)".

### F-762 — the RDPIN and RQPIN pages describe one pin; EF-352 measures RDPIN over a pin span acknowledging every pin — `CONFIRMED` (an omission) (found 2026-12-16, EF-352)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-352: an RDPIN with ADDPINS 1 (P8, two long repositories, IN high) lowered both INs and returned P8's long with C = P8's bit 31; RDPIN on P8 alone lowered P8's IN only; RQPIN over the span lowered neither and read P8's long. Served lines: `language/pasm2/rdpin.yaml:21` ("Read smart pin S[5:0] result"), `language/pasm2/rqpin.yaml:12`; `language/pasm2/concepts/basic-io.yaml:221` lists the span instructions as WRPIN/WXPIN/WYPIN/AKPIN. Class search: `grep -niE "ADDPINS|span" language/pasm2/rdpin.yaml language/pasm2/rqpin.yaml language/spin2/methods/rdpin.yaml language/spin2/methods/rqpin.yaml` (no line).
**Proposed correction:** add to both pages: "with a pin span (ADDPINS), RDPIN acknowledged every pin of the span and returned the first pin's result; RQPIN acknowledged none (EF-352; two long repositories)".

### F-763 — the async-transmit page describes a single-stage buffer and says nothing of a write into a full one; EF-354 measures the waiting word replaced — `CONFIRMED` (an omission) (found 2026-12-16, EF-354)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-354: with `$55`, `$33` and `$0F` written in turn, the third while the second waited, `$55` then `$0F` were sent one bit period apart and `$33` never. One bit period, one word set. Served lines: `architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml:19`, `:23` ("a single-stage buffer ahead of the shifter"), `:25` (IN rises "meaning a new word can be loaded"). Class search: `grep -rniE "single-stage buffer"` (`spin2/methods/wypin.yaml:153`, `streamer_smartpin_control.yaml:173` agree).
**Proposed correction:** add: "a WYPIN while a word is still waiting in the buffer replaced it; the waiting word was never sent (EF-354)".

### F-764 — the pin-timing page says hysteresis is not documented; EF-258 and EF-360 measure 75 DAC codes on two Schmitt routes — `CONFIRMED` (found 2026-12-16, EF-258, EF-360)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-258: P2's own pad in Pin Schmitt (`P_SCHMITT_A`, DIR low), read against P0's 990 ohm DAC swept 0..255..0, tripped at DAC code 163 rising and 88 falling: 75 codes, about 0.29 of the pin group's VIO nominal. EF-360: P5's Adj Schmitt (`P_SCHMITT_B_FB`) reading P4's DAC pad tripped at 161 and 86, 75 codes (3 of 3 runs). Codes of the DAC ladder, not volts; one board, two pin pairs. Served line: `architecture/io_pin_timing.yaml:207-212` ("Not documented: separate VIL / VIH figures, Schmitt-trigger switching thresholds, and hysteresis in millivolts … the hysteresis they produce is not documented"). Class search: `grep -rniE "hysteresis|schmitt"` (the only hysteresis lines are `:209`, `:211`).
**Proposed correction:** replace the last clause with "measured as 75 codes of a 990 ohm DAC on the pin's own Schmitt and on the Adj Schmitt route, about 0.29 of VIO nominal (EF-258, EF-360; one board)". Millivolts and separate VIL/VIH figures are not served (G-035); the datasheet's threshold band, already at `:205-206`, and this fraction of VIO are what a design uses.

### F-765 — the smart-pin page serves OTHER as "the even pin's NOT output state"; EF-365 and EF-366 measure what "output" means — `CONFIRMED` (an ambiguity) (found 2026-12-16, EF-365, EF-366)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-365: with P10 a plain pin (DIR high) and `P_INVERT_OUTPUT` set, the odd pin P11 in TT `%10` read NOT of P10's OUT bit, not NOT of P10's inverted pad. EF-366: with P10 in transition mode, P11 followed P10's smart output (or its pad), not its OUT bit. TT `%11` not tested. Served lines: `architecture/smart_pins.yaml:370`, `:422`, `:424`, `:569`; `language/spin2/symbols/spin2-builtin-symbols-complete.yaml:333`. Class search: `grep -rniE "NOT output state|auto-complement of even"` (5 lines).
**Proposed correction:** "for a plain even pin, OTHER is NOT of its OUT bit, before P_INVERT_OUTPUT (EF-365); for an even pin in a smart mode it follows the smart output (EF-366, transition mode)".

### F-766 — the GETPTR page serves the pointer for the read stream only; EF-374 reads it in a write-mode capture — `CONFIRMED` (an omission) (found 2026-12-16, EF-374)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-374: in an 8-pin capture of 12 samples at one per 128 clocks (WRFAST #0 first), GETPTR less the buffer address read m + 1 at read m (m = 1..12), each byte in hub RAM 64 clocks after its sample. Served line: `language/pasm2/getptr.yaml:20` (`pointer_note`, "the next unread byte of the FIFO read stream"; F-745 adds the read-side wrap). Class search: `grep -rn "pointer_note\|next unread" language/pasm2`.
**Proposed correction:** add: "in write mode GETPTR advanced one byte per captured byte (EF-374; 8-pin capture, WRFAST #0)".

### F-767 — the XFI pages say the flag is set "whenever the streamer runs out of commands"; EF-375 measures no XFI from a count-0 XINIT on an idle streamer — `CONFIRMED` (an omission) (found 2026-12-16, EF-375)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-375: on an idle streamer `XINIT #0,#0` and `XINIT $4000_0000` raised no XFI at about 200 and about 2,000 clocks (3 of 3 runs, row, twin and release twin), while the count-1 forms raised it by the first read. XINIT clears XFI, so a `WAITXFI` after `XSTOP` on an idle streamer would not return within that window. Behind a running command not tested. The rule's wording is Parallax's (`pollxfi.yaml:10-13`) and does not say whether a count-0 stop raises XFI. Served lines: `language/pasm2/xinit.yaml:74`, `language/pasm2/xcont.yaml:45`, `language/pasm2/waitxfi.yaml:20`, `language/pasm2/pollxfi.yaml:11`; `xinit.yaml:78` ("'XINIT #0,#0' always stops the streamer immediately; XSTOP … is an alias"). Class search: `grep -rniE "runs out of commands"`. F-686 is the XMT twin.
**Proposed correction:** add at `xinit.yaml:78` and the XFI lines: "a count-0 XINIT (XSTOP) on an idle streamer raised no XFI (EF-375)".

### F-768 — the SETSCP and GETSCP pages give no switch latency and no D[6] = 0 behaviour; EF-377 and EF-378 measure both — `CONFIRMED` (an omission) (found 2026-12-16, EF-377, EF-378)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-377: after `SETSCP #$44` from block 0, a GETSCP started 4 clocks after SETSCP's start read block 1 and one started 2 clocks after read block 0; the switch lies in (2, 4] (offset 3 cannot be built). EF-378: with D[6] = 0 (`SETSCP #$00`, `#$04`) GETSCP kept returning the previous block's bytes, not zero, even after the source changed; the block field changed nothing. Served lines: `language/pasm2/setscp.yaml:12-14`, `language/pasm2/getscp.yaml:12`. Class search: `grep -rniE "SETSCP|GETSCP" language/pasm2` (the two pages).
**Proposed correction:** add: "a block switch reached GETSCP within 4 clocks of SETSCP (EF-377); with D[6] = 0 GETSCP kept returning the last bytes the pipe carried (EF-378)".

### F-769 — the block-transfer page says how the RDLONG ranges apply to a block transfer is not documented; EF-307 measures the crossing +1 taken once per block — `CONFIRMED` (a scope note) (found 2026-12-16, EF-307; a second-reader find)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-307: a 12-long SETQ block RDLONG at K + u (u = 1..3, K 32-byte aligned) took exactly 1 clock more than at K at all 8 hub phases (3 runs × 3 loads), returning the longs as addressed; the block takes the crossing clock once, not once per long. The absolute clocks are program-measured and rotate with hub phase: the first-long clocks stay not documented. Served line: `language/pasm2/concepts/setq_block_ops.yaml:208` ("Not documented: how those ranges apply to a block transfer, and the clocks a block transfer spends before its first long moves"). Class search: `grep -rniE "block.{0,80}(cross|misaligned|aligned)"` (no served line states a block's crossing cost; `rdlong.yaml:13` gives +1 for a single access).
**Proposed correction:** add: "a misaligned block read takes the crossing clock once (EF-307; 12 longs)"; the first-long clause stays.

### F-770 — the event page says the detection-to-flag clock count is not documented; EF-289 measures SE1's lag on LUT accesses in instructions — `CONFIRMED` (a scope note) (found 2026-12-16, EF-289; a reverse-sweep find)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-289: POLLSE1 first saw the SE1 flag of a RDLUT on the next instruction and of a WRLUT one instruction later (3 runs). Instructions, not clocks; SE2..SE4 and other event sources not tested. Served line: `architecture/event_system.yaml:527` ("Detection-to-flag clock count: Not documented."). Class search: `grep -rniE "Detection-to-flag"` (1 line). EF-385 (2026-12-19, `P2-EMPIRICAL-FINDINGS.md:6114`, VO-J-187; answers the question EF-308 left open) adds for the write side: a `SETSE1` LUT-write event was first seen by the second instruction after the write when the watched long was the last or only long written (a single `WRLUT` at `$1FC`, `$1FE`, `$1FF`; `SETQ2 #7` block ending at `$1FE` and at `$1FF`; `SETQ2 #0` at `$1FF`), and by the first when three more longs of the same block followed it (the 8-long block `$1F8..$1FF` watched at `$1FC`); the address does not change this. Lag counted in 2-clock instructions after the writing instruction, 3 runs × 4 poll offsets identical. Not tested: one or two longs after the watched one, blocks of other lengths, `SE2`..`SE4`, a companion cog's LUT. Served lines it bears on: `language/pasm2/setse1.yaml:20-27` (the LUT event encodings and "SE1 is set whenever the configured event occurs", silent on lag), `language/pasm2/pollse1.yaml:17`, `architecture/lookup_ram.yaml:95` ("SETSE1..SETSE4 can raise an event" for handshaking): omission only. Class search (follow-on `CLASS-SEARCH.md`, EF-385): `SE1` read in `setse1.yaml`, `pollse1.yaml` and `lookup_ram.yaml`; none states a lag for a block write.
**Proposed correction:** add: "for SE1 on a LUT access, POLLSE1 first saw a RDLUT's event on the next instruction and a WRLUT's one instruction later (EF-289); for a write the lag depends on the watched long's place in the write: the second instruction after it when it is the last or only long written, the first when three more longs of its block follow it, at `$1FC`, `$1FE` and `$1FF` alike (EF-385)". The lag is served in instructions; no clock figure is mentioned.

### F-771 — the `%00010` reset rows give IN and Y and say nothing of Z; EF-368 reads the ADC count kept after DIRL — `CONFIRMED` (an omission) (found 2026-12-16, EF-368)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-368: in `%00010` with TT `%01`, OUT high, X 256 and Y `$8080` (P4), RQPIN and RDPIN read about 206 clocks after DIRL, with IN low, equalled the value read before DIRL (127, 126, 128 of 256 in 3 runs); with OUT low the counts read 0. Other X, the other DAC modes and Z in the first clocks after DIRL not tested. The Silicon Doc says DIRL resets the pin (SD:3946). Served lines: `architecture/smart_pins.yaml:471` ("IN low. Y[15:0] is captured."), `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml:56` (`reset_state: "IN=0, Y[15:0] captured during reset"`). Class search: `grep -n '"%0001\|"%0000' architecture/smart_pins.yaml` and `grep -n "reset_state" architecture/smart-pins/smart-pin-0001*.yaml`. F-697 (OUT and TT) is a different question.
**Proposed correction:** add at both: "the ADC count read by RDPIN was kept after DIRL (EF-368; TT %01, X 256)".

---

## Found by reviewing the parked streamer-capture lead (2026-12-16) — F-772, F-773

Source: five internal-consistency observations about our own files, made 2026-08-26 while reading
two update-request docs from the uSD driver work (`external-inputs/p2kb-update-requests/P2KB-GAPS-RUNNING-LOG.md`,
`P2KB-FINDINGS-STREAMER-PIN-SELECTION.md`). Stephen parked them that day because the docs' own
instrument was not yet trusted, and on 2026-12-16 asked for all five to be researched, sourced and
filed. Each was re-checked against the served tree, not taken from the 2026-08 note:
- `X_PINS_ON` / `X_WRITE_ON` listed as two controls at one value: **fixed** 2026-09-19 (`26a6c5bc7`);
  `language/spin2/symbols/streamer-symbols.yaml:417,429` now say "SAME BIT". Not filed.
- `X_ALT_ON` given as general bit order: **open**, F-772.
- `||` without its P1 difference on the page agents get for it: **open**, F-773.
- One universal smart-pin init order against `%01110`'s example: **fixed** 2026-10-07 (`5d9f8a3d7`, F-386);
  `architecture/smart_pins.yaml:112-128` now gives the order per mode on bench evidence. Class search over the
  trigger and async-transmit pages (`smart-pin-00100`, `-00101`, `-11110`): every example writes Y after
  DIRH or passes Y = 0 to `pinstart`. Not filed.
- TESTP's smart-pin flag stated only per mode: **fixed**; `architecture/smart_pins.yaml:238-286`
  (`in_signal_semantics`) states it once and names TESTP among the readers, and
  `language/pasm2/testp.yaml:78` points there. Not filed.

The docs' main claim, that the streamer reads the pad and not IN (their GAP-1), is not borne out:
EF-095 arms C/D (the smart pin's own lane carries one edge while a routed neighbour carries the
waveform) and EF-335 (a transition pin's IN flag rises 5 clocks before the pad edge P5 reads). The
instruction-to-pin latency table they rely on is intact (`architecture/io_pin_timing.yaml:73-134`).
Neither open finding needs a bench run.

### F-772 — `X_ALT_ON` is served as "MSB first", for every mode; it reorders bits within each byte, only in modes that have the `%a` bit, and in the others it changes the mode — `CONFIRMED` (found 2026-12-16)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
Served: `language/spin2/symbols/streamer-symbols.yaml:438-441` (`X_ALT_ON`, `$0001_0000`, "MSB first") and `:433-436` (`X_ALT_OFF`, "LSB first (default)"), with no scope. The Silicon Doc: "Modes which shift data use bits bottom-first, by default. Some of these modes have the %a bit in D[16] to reorder the data sequence within the individual bytes to top-first when %a = 1" (`sources/silicon-doc/p2-documentation.txt:3654-3655`). The Spin2 v55 symbol table gives `X_ALT_ON` as bit 16 with no scope (`sources/spin2-v55/spin2-v55-text-2026-11-27.txt:5336-5342`), and its mode templates put a fixed bit at D[16] in the 8-pin and wider modes: `X_RFBYTE_8P_4DAC2` `%…_0110`, `X_RFBYTE_8P_2DAC4` `%…_0111`, `X_RFBYTE_8P_1DAC8` `%…_1110`, `X_RFWORD_16P_4DAC4` `%…_1111`, all `%1010` in D[31:28] (`:5158-5172`). So `X_RFBYTE_8P_1DAC8 | X_ALT_ON` is `X_RFWORD_16P_4DAC4` and `X_RFBYTE_8P_4DAC2 | X_ALT_ON` is `X_RFBYTE_8P_2DAC4`. `architecture/streamer/pin-selection.yaml:184-203` (`alt_bit_order`) already scopes it correctly; `architecture/streamer/modes-reference.yaml:34-37` states the rule; the symbols page, which is what a symbol lookup returns, does not. Class search: `grep -rn -i "X_ALT_ON\|X_ALT_OFF" deliverables/ai/P2` (5 lines, all `streamer-symbols.yaml`) and `grep -rn -i "msb.first\|top-first\|bottom-first\|bit.order"` filtered to the streamer (the `xinit.yaml:33,52,68` comments are the flash loader's 1-pin "bytes-msb-first" modes, which carry `%a`, and are correct).
**Proposed correction:** at `streamer-symbols.yaml:441`: "Top-first bit order within each byte (D[16], the %a bit), in the modes whose D[19:16] template ends in a (architecture/streamer/modes-reference.yaml d_19_16). In the other modes D[16] is a fixed template bit: OR-ing X_ALT_ON there selects a different mode (X_RFBYTE_8P_1DAC8 becomes X_RFWORD_16P_4DAC4)."; at `:436`: "Bottom-first bit order within each byte (default)"; add `related: architecture/streamer/pin-selection.yaml`.

### F-773 — the `||` page does not say that P1's `||` was absolute value; the P1 note lives only on the concepts page — `CONFIRMED` (an omission; found 2026-12-16)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
Served: `language/spin2/operators/op_oror.yaml` gives `||` as binary logical OR with no P1 note, and `language/spin2/operators/op_ABS.yaml` gives `ABS` with no mention of P1's `||`. The difference is served only at `language/spin2/concepts/operators.yaml:118` ("In P1 '||' was the Absolute Value operator. For absolute value on P2 use ABS.") and `:398` (the P1 migration table), which a lookup of `||` or of absolute value does not return. Spin2 v55: `||, OR` "Logical OR (x <> 0 OR y <> 0, returns 0 or -1)", priority 15 (`sources/spin2-v55/spin2-v55-text-2026-11-27.txt:2337-2342`); `ABS x` "Absolute value", priority 2 (`:1991-1996`). P1 Manual v1.2: "Absolute Value '||'" (`sources/p1-propeller-manual-v1.2/p1-propeller-manual-v1.2-layout-text.txt:5417`). Compiled 2026-12-16 with pnut-ts 1.55.13: `a := ||b` fails with `error:Expected an expression term (m172)`; the control `a := ABS b` compiles. So P1 habit fails at compile time, not silently; the cost is a code generator that does not know why. Class search: `grep -rn -F '"||"' deliverables/ai/P2` (`op_oror.yaml`, `precedence.yaml:62`, `concepts/operators.yaml:116`; `taqoz-forth.yaml:395,534` are Forth words, not Spin2).
**Proposed correction:** `op_oror.yaml`: add "In P1 Spin, `||x` was unary absolute value; in Spin2 `||` is binary logical OR and absolute value is `ABS x`. A P1-style `||x` does not compile." and `related: language/spin2/operators/op_ABS.yaml`. `op_ABS.yaml`: add "P1 Spin wrote absolute value as `||x`; in Spin2 that is a compile error" and the alias "P1 ||".

---

## Found by the BV-23 rig review (2026-12-18) — F-774

### F-774 — the Clocked bit (`P_SYNC_IO`, M[8]) is served without saying that the documents draw a register on the output and on the input — `CONFIRMED` (an omission; found 2026-12-18)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
Served: `architecture/pin-drive-configuration.yaml:116-125` (`in_out_sampling`) gives "Live" and "Clocked" with the Datasheet's footnotes; `language/spin2/symbols/spin2-builtin-symbols-complete.yaml:647-658` gives "Select synchronous I/O". Neither says which paths are registered. Evidence: Silicon Doc v35 p. 78, "Logic, Clocked" (`sources/silicon-doc/assets/images-20260706/P2-Silicon-Doc-v35-Part4_page07_render.png`), and the Hardware Manual's copy (`sources/p2-hardware-manual/assets/images-p2-hardware-manual-20260824/fig-11.png`) draw one D flip-flop on CLK between OUT (after the M6 inverter) and DRIVE, and one between the receiver (after the M7 inverter) and IN; p. 79 draws the same for adjacent-pin input and Schmitt. DIR's path has none. Both figures read 2026-12-18. The published I/O and Smart Pins User Guide names the input side only (`part-1-fundamentals/chapter-02-enhanced-direct-io.md:344-347`).
Bench, 2026-12-19 (VO-J-181, G-054 ANSWERED; BV-23, one board, 3 runs per row): EF-400 (`P2-EMPIRICAL-FINDINGS.md:6313`) the output register costs 1 clock, at 200 MHz and at 10 MHz, for a plain output and for a transition smart output (`%00101`, X 8), and the smart pin's IN did not move; EF-401 (`:6326`) the input register costs 1 clock at 10 MHz and shows nothing at 200 MHz on the adjacent-pin route ("not seen at 200 MHz", never "absent"); a pin that drives and reads itself shows 1 and 2 (EF-364 reads +1 on its own read-back). EF-421 (2026-12-22, "2026-12 from-Chip last bench", VO-J-199, BV-30) adds the clocks between: with the bit on a pin reading its neighbour's pad (P5 reading P4, Adj route) it added 1 clock at 10, 20, 50, 100 and 150 MHz and none at 200 MHz, so the latency with it was 7 clocks at all six and without it 6 up to 150 MHz and 7 at 200. On the other routes: with the bit on the driver, the driver's own read and another pin's read came 1 clock later at 200 MHz and 2 later at the other five; on a pin reading its own pad, 1 and 2 likewise. The clock between 150 and 200 MHz at which the figures change is not placed. Not tested: other smart modes and X, DAC modes, Schmitt and comparator inputs, a part of a clock. Class search (follow-on `CLASS-SEARCH.md`, EF-400, EF-401): `grep -rniE "P_SYNC_IO|P_ASYNC_IO|clocked"` over the KB lists 13 YAML files; the symbol rows are `pin-drive-configuration.yaml:117` (`M[8]`) and `spin2-builtin-symbols-complete.yaml:25`, `:114`, `:635-657`; the hits in the other 11 files were read and use `clocked` in other senses (ADC modes, sync serial, overclocking, the DVI clock, cog time domains). No served page cites EF-362 or EF-364 (`grep -rn "EF-362\|EF-364"`).
**Proposed correction:** both YAML files: "With the bit set, the output is registered on the system clock before the driver and the input is registered before IN; DIR is not registered." Add the measured cost: "on the output side the bit delayed every pad edge by 1 clock, at 200 MHz and at 10 MHz, for a plain output and a transition smart output (EF-400); on the input side, for a pin reading its neighbour's pad, it added 1 clock at 10, 20, 50, 100 and 150 MHz and none at 200 MHz (EF-401, EF-421); one board". For code: with the bit on the reading pin, a neighbour-routed read took 7 clocks from the driving instruction at all six clocks; set it where one figure must hold across system clocks (EF-421). The guide takes the same wording at its next release.

---

## Found by the from-Chip follow-on bench (2026-12-19) — F-775 … F-781

Source: the accepted entries EF-383 … EF-410 in `engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md` (the "2026-12 from-Chip follow-on bench" sections), landed under «#573». Each served line below was read on 2026-12-19; the searches behind them (terms, hits read, verdict per hit) are in `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-follow-on/analysis/CLASS-SEARCH.md`, and each entry names the command that reproduces its list (run from `deliverables/ai/P2/`, `--include=*.yaml`). Existing entries these results change were rewritten in place: F-742, F-743, F-744, F-748, F-749, F-750, F-751, F-752, F-760, F-770, F-774. The YAML is held (header), so each is decided into the held batch.

### F-775 — the async-transmit and async-receive pages serve the busy flag as pollable "starting three clocks after the WYPIN"; EF-392 reads busy clear 2 and 4 clocks after the first word's WYPIN — `CONFIRMED` (found 2026-12-19, EF-392)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-392 (`P2-EMPIRICAL-FINDINGS.md:6209`, VO-J-189): after a WYPIN to a `%11110` pin that had sent nothing since its DIRH, `RDPIN WC` issued 2 and 4 clocks later read busy 0, and from 5 clocks on read busy 1 (k = 2 and 4..24; word `$55`, 8 clocks a bit; 3 runs identical); after a word whose busy had been polled clear, it read busy 1 from 2 clocks on; with a word already shifting, busy 1 at every k. EF-392 notes that SD:4707-4712's example (WYPIN, WAITX #1, RDPIN WC) polls 5 clocks after the WYPIN and reads busy. Not run: k = 1 and 3 (this engine cannot issue them), other rates and words, `RQPIN`; why the first word and a later word differ at k 2 and 4 is not explained. EF-408 (VO-J-095, `:6425`) supports the same line's "C = 0 means the transmission has completed" (the first clear read issued 10 bit periods + 5 clocks after the `WYPIN` at 8, 12 and 16 clocks a bit): no change to that clause. Served lines: `architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml:44` ("It can be polled starting three clocks after the WYPIN") and `architecture/smart-pins/smart-pin-11111-async-serial-receive.yaml:244` ("polls the busy flag with RDPIN WC starting three clocks later"). Supported, no change: the examples' `WAITX #1` polls (`smart-pin-11110…:77`, `:108`, `:141`, `:168`, `:182`; `smart-pin-11111…:193`, `:203`), which EF-392 reads as busy. Class search: `grep -rniE "three clocks (after|later)|3 clocks (after|later)|starting three|poll.{0,40}(three|3) clocks"` (9 lines; the seven other hits, five `+3 clocks` lines in `language/spin2/methods/pin*.yaml` and `io_pin_timing.yaml:82`, `:148`, are pin-output latency, a different subject).
EF-419 (2026-12-22, "2026-12 from-Chip last bench", VO-J-198) adds the other end of the same flag, at `:44`: `DRVH`, `DIRL` or `WRPIN #0` (OUT low or high), issued 2 clocks after the first `RDPIN WC` that read busy clear, left the stop bit whole on the pad (`$55` at 8, 12 and 16 clocks a bit, 24 of 24 rows each); the same acts at fixed earlier clocks cut the frame.
**Proposed correction:** at both lines replace "starting three clocks after the WYPIN" with: "poll from 5 clocks after the WYPIN on, as the documented example does (`WAITX #1` before the first `RDPIN WC`): a poll 2 or 4 clocks after the first word's WYPIN since DIRH read busy clear (EF-392)". At `smart-pin-11110…:44` add: "once RDPIN WC reads busy clear the stop bit is out: the pin can be released or reused at once (DRVH, DIRL, WRPIN #0; EF-419)".

### F-776 — the async-receive page says nothing of a word that arrives before the last was read; EF-391 measures the second word replacing the first — `CONFIRMED` (an omission) (found 2026-12-19, EF-391)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-391 (`P2-EMPIRICAL-FINDINGS.md:6196`, VO-J-151): a second 8-bit word that arrived before the first was acknowledged replaced it: `RDPIN` after both returned the second word in Z[31:24] (`$55` then `$33`, gapless, 8 clocks a bit, P4 sending, P5 receiving; a quiet `RQPIN` between the words returned `$55`, the read after both `$33`; an acknowledging read or an `AKPIN` between the words gave the same last value; 3 runs, top byte identical). Z[23:0] differs between runs and is not claimed. Not tested: other rates, gaps and word sizes, three words, a row with no read of any kind between the two, whether any flag shows the loss. SD:4725-4740 says the shifter is captured into Z and IN raised, and nothing of a word not yet read. Served lines: `architecture/smart-pins/smart-pin-11111-async-serial-receive.yaml:44` (`bits_31_0`, the received word), `:48` (`in_flag`: "Raised when the data bits have been received, data ready to read"), `:15` and `:33`; none states an overrun. Class search: `grep -rniE "overrun|overwrit|unread|replace|lost"` over `architecture/smart-pins` and `language/pasm2/rdpin.yaml`: the overwrite statements are the time-A-states mode's (`smart-pin-10000-time-a-states.yaml:96`) and the sync-serial transmit buffer's (`smart-pin-11100-sync-serial-transmit.yaml:155`), both different modes; none is about async receive.
**Proposed correction:** add to the receive page after `:44`: "a second word that arrived before the first was acknowledged replaced it: RDPIN after both returned the second word (EF-391; two 8-bit words, 8 clocks a bit; Z[31:24] only)".

### F-777 — the pulse/cycle page says its Z result is not documented; EF-395 and EF-409 read it — `CONFIRMED` (found 2026-12-19, EF-395, EF-409)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-395 (`P2-EMPIRICAL-FINDINGS.md:6248`, VO-J-194): `RQPIN` and `RDPIN` of a pulse/cycle pin returned Z = 0 and C = 0 at every point read from 6 to 48 clocks and at 400 clocks after the `WYPIN`, during and after the train (X[15:0]/X[31:16]/Y: 3/2/3, 8/0/1, 8/0/3; 3 runs identical; a fourth shape, 3/2/1, is void because the rig left a value in Z). EF-409 (`:6438`) partly supersedes its heading clause "during and after the train": with `$5A5A_A5A5` written in long repository mode before every reading, the pin went on returning that value after `DIRH`, after the `WYPIN` and while pulses were still to come, read 0 once a one-pulse train was over and in every shape 400 clocks after the `WYPIN`; `DIRH` alone did not clear it. With Y = 1 the value changed between 4 and 6 clocks (X `$0002_0003`) or 1 and 5 clocks (X `$0000_0008`) after the last fall on the pad; with Y = 3 the same early reads still returned the old value, so the change follows the length of the train. Not shown: whether the event is Y reaching 0 or IN rising. Not tested: other X and Y, a second train, `RDPIN` on a seeded pin. Served line: `architecture/smart-pins/smart-pin-00100-pulse-cycle-output.yaml:36` (`z_register: "Not documented: a Z (RDPIN/RQPIN) result for this mode"`). Class search: `grep -rn "z_register" architecture/smart-pins/smart-pin-0010*.yaml` (`:36` here; the transition page's `:35` is F-759); `smart_pins.yaml:473` (the `%00100` reset row, "Y set to zero", no Z) is silent and stays.
**Proposed correction:** fill `:36`: "with 0 in the pin before, RDPIN and RQPIN read Z = 0 and C = 0 at every point during and after the train, so no pulse count shows; a value left in the pin by an earlier mode was returned until late in the train or after it, then 0 (EF-395, EF-409; X `$0002_0003` and `$0000_0008`, Y 1 and 3; one board)".

### F-778 — the `_RET_` rule is served as "execute, then return by popping the stack"; EF-387 measures the stack moving once under `_RET_ PUSH` and `_RET_ POP` — `CONFIRMED` (found 2026-12-19, EF-387, G-053, E-104)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-387 (`P2-EMPIRICAL-FINDINGS.md:6140`, VO-J-180): `_RET_ PUSH #M` and `_RET_ POP D` both returned to the instruction after the CALL, and the stack moved once, by the PUSH or the POP alone: after the PUSH the stack held M, the return address, then the older entries (cog PUSH `stack $0000_016C $8000_0042 $0000_0160 …`); the POP wrote the return address to D and left the stack one level lower. Read as written, the rule would land `_RET_ PUSH #M` at M and `_RET_ POP D` at the entry below the return address, and neither happened. Coverage: `_RET_ PUSH #M` in cog and in long-aligned hub execution, `_RET_ POP D` in cog execution, a full 8-entry stack of known values, C = 1 and Z = 0 at the CALL, 3 runs identical. Not tested: `POP` in hub execution, hub code not long-aligned, `PUSH D`, `PUSHA`/`POPA`, other values and depths; whether the hardware reads the top without popping, or merges the two moves, is not shown. Source erratum E-104; gap G-053 ANSWERED. Served lines (rule stated for every instruction): `language/pasm2/concepts/conditional_execution.yaml:49-50`, `:194-200` (`full_semantics`, "the return pops stack[19:0] into PC"), `:268`; `language/pasm2/ret.yaml:30-34`; `language/pasm2/concepts/instruction_encoding_key.yaml:93`; `architecture/cog_state.yaml:93` ("RET and _RET_ pop the top entry to return"). `language/pasm2/push.yaml` and `language/pasm2/pop.yaml` are silent on `_RET_`. Supported, no change: `language/pasm2/call.yaml:75-85` and `conditional_execution.yaml:220` for `_RET_ CALL` (EF-058); `conditional_execution.yaml:218-219` quote the documents' rule and stay as quotations. Class search: `grep -rniE "did not branch|if no branch|pops stack\[|return if no branch|returns if"` (12 lines in 4 files, read; the 2 in `call.yaml` and the `_RET_ CALL` clauses are EF-058's case) and `grep -rniE "_RET_ *(PUSH|POP)|PUSH.{0,40}_RET_|POP.{0,40}_RET_"` (`cog_state.yaml:93`, `:103`; the `xbyte_engine.yaml` hits are `PUSH $1FF` then `_RET_ SETQ`, a non-stack instruction, unaffected).
**Proposed correction:** at the rule lines add: "for `_RET_ PUSH #M` and `_RET_ POP D` the stack moved once, not twice: both returned to the instruction after the CALL; after the PUSH the stack held M, the return address, then the older entries; the POP wrote the return address to D and left the stack one level lower (EF-387; cog execution, the PUSH also in long-aligned hub execution)"; add a pointer to the same sentence at `push.yaml` and `pop.yaml`.

### F-779 — the `%10010` timeout page serves a new timeout period "of X clocks"; EF-402 measures X + 1 from the last timeout — `CONFIRMED` (found 2026-12-19, EF-402, E-103)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-402 (`P2-EMPIRICAL-FINDINGS.md:6339`, VO-J-193): with Y[2] = 1 IN was raised every X + 1 clocks, not X, at X = 8, 16, 32 and 100 (periods 9, 17, 33 and 101, two in a row), counted from the last timeout: an `AKPIN` at six points in the interval (the nearest 5 to 11 clocks before the next rise) and a second one 1 to 24 clocks after a rise moved no rise. The first rise came X + 4 clocks after the `DIRH` target and is not a period. P16 with its A input P17 held low, 3 runs per row, twin +1 and release 0 at every edge. Not tested: an acknowledge on the timeout's own clock, `RDPIN` and the other acknowledges, A events arriving, other X and Y[1:0], a timeout left unacknowledged. The documents do not say whether X counts the clock that raises IN; the reading "a new timeout period of X clocks" as a rise-to-rise period is what is contradicted (E-103). Served lines: `architecture/smart-pins/smart-pin-10010-time-x-a-events.yaml:34` ("when the timeout elapses, IN is raised and a new timeout period of X clocks begins; when an event occurs, a new timeout period of X clocks begins"), `:11` and `:16` ("Triggers after X clocks without event"). The event clause of `:34` was not run (no A events) and stays. Not changed: `smart_pins.yaml:84`, `:488` and `language/pasm2/wypin.yaml:35`, which give the mode's name ("timeout on X clocks of missing A-input high/rise/edge"). Class search: `grep -rniE "new timeout|timeout period|timeout.{0,60}X clocks|X clocks.{0,40}timeout"` (6 lines, 3 files, read).
**Proposed correction:** add at `:34`: "measured, IN rose every X + 1 clocks (9, 17, 33 and 101 at X = 8, 16, 32 and 100), counted from the last timeout; an AKPIN did not restart the period; the first rise came X + 4 clocks after DIRH (EF-402; A held low, one Y[1:0] value)"; at `:11` and `:16` the same figure for "after X clocks".

### F-780 — the smart-pin page serves the ADC modes' reset state as "Not documented", and the ADC example comments serve DIRL as a reset; EF-405, EF-410 and EF-403 measure both — `CONFIRMED` (found 2026-12-19, EF-403, EF-404, EF-405, EF-410)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-405 (`P2-EMPIRICAL-FINDINGS.md:6382`, VO-J-192, BV-25 arm R): in reset (DIR low after a run) an ADC pin read IN 0 in `%11000`, `%11001` and `%11010` (9 of 9 runs per mode, IN 1 just before `DIRL`), and with `TT` = `%00` its pad was left undriven (the level it was charged to held over 256 reads, as for a pin with no mode); Z in reset is not claimed there. EF-410 (`:6451`, BV-27): with DIR low after a run, `RQPIN` of an ADC pin in `%11000` (SINC2 sampling, SINC2 filtering, SINC3 filtering) or `%11001` (SINC2 sampling) went on returning the last report, whatever its input did, at about 24 and 1,000 clocks after `DIRL` and after the input was changed and changed back (4,096 to 163,840 clocks each); in scope mode `%11010` it returned 0 from the first of those reads, with its input high; the same sequence with DIR kept high followed the input both ways (3 runs × 2 pins, identical). Not tested: a real analog input (the input was a digital neighbour), raw mode, `%11001` filtering, `RDPIN`, a reset before any report; "returns" does not tell a register that stands still from a read gated by DIR. EF-403 (`:6356`, BV-25 arm I): the filters' integrators (`%11000`, SINC2 filtering and SINC3) were not cleared by `DIRL`, by `WRPIN #0`, or by a cog stop and a new cog's `DIRH`: the next start went on from the count the last one left (first integrator equal before and after in 72 of 72 starts per load, counts 1,000 to 38,012; second integrator, SINC3, 3 of 3; the last SINC2 accumulator went on summing while DIR was low, less a fixed 99, 341 or 429 clocks per act, not explained). EF-404 (`:6369`): the integrators did not outlast the next program load (a terminal reset, the flash image and a RAM load): P20's first reports were all 0 although the program before had left 1,193,046; the state a power-up leaves is not shown. Not tested for EF-403: an input high while DIR is low, SINC3's third accumulator, periods other than 33 and 34 clocks, `%11001`, `%11010`, `PINCLEAR`, other pins. Served lines: `architecture/smart_pins.yaml:492-493` (`"%11000, %11001 (ADC sample/filter/capture)"` and `"%11010 (ADC scope with trigger)"`: "Not documented: the state during reset."); `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml:125` (`dirl #adc_pin ' Reset ADC` in the SINC2-filtering example, whose difference loop takes `sample - diff` from the accumulator), which EF-403 contradicts as a reset of the integrators. Not changed: `:100` (`' Reset ADC pin`, SINC2 sampling, which has no integrator and was not run by EF-403). Listed, scope note only: `smart-pin-11001-adc-external-clock.yaml:110-114` (the SINC3 difference code) and `application-notes/p2an003-dac-analog-signal-generation.yaml:107`, `:130` (the SINC2 differential), whose first-sample rules (G-045, still OPEN) are read against a start from zero. Class search: `grep -rnE "dirl.{0,40}(Reset|reset) ?(the )?ADC|Reset ADC"` (2 lines, one page); `grep -n "state during reset" architecture/smart_pins.yaml` (the ADC rows are `:492-493`; `%11011` at `:494` and `%11101` at `:496` are USB and sync-serial receive, not run); `grep -rniE "accumulator|integrator"` over the ADC pages and the three P2AN pages.
**Proposed correction:** (one edit with F-716, whose pad sentence comes first) at `smart_pins.yaml:492-493` replace "Not documented: the state during reset" with: "IN low in all three modes, and with TT = %00 the pad is left undriven (EF-405); with DIR low after a run Z went on returning the last report in %11000 (SINC2 sampling, SINC2 filtering, SINC3) and %11001 (SINC2 sampling) whatever the input did, and read 0 in the scope mode %11010 (EF-410; a digital input, one board); the filter integrators are not cleared by DIRL, WRPIN #0 or a cog stop and a new cog, and did not outlast the next program load (EF-403, EF-404)". At `smart-pin-11000…:125` change the comment to say DIRL does not clear the filter integrators and the first report after a restart goes on from the count the last start left (EF-403).

### F-781 — the reset rows and the RQPIN and RDPIN pages say nothing of the result a smart pin keeps; EF-399 measures it kept across DIRL, WRPIN #0 and a cog stop — `CONFIRMED` (an omission) (found 2026-12-19, EF-399)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-399 (`P2-EMPIRICAL-FINDINGS.md:6300`, VO-J-177, BV-22 arm S, P10): a smart pin's result, as `RQPIN` reads it, outlived the code that made it: for a long repository it was still there after `DIRL`, after 2 ms with DIR low, after `WRPIN #0`, and after the cog stopped and the same or another cog started (the new cog's first act on the pin was the `RQPIN`, about 10,000 clocks after the last write); for NCO frequency after `WRPIN #0` and after a cog stop then another cog; from a long repository to NCO and to pulse/cycle, read in the same cog, the old value stayed until the first overflow or the train's end (the pulse/cycle case is EF-409). Every one of 150 cog-to-cog transitions with a non-zero value kept it; each written value differed per run and case; a `WXPIN` with DIR low did not change the stored long (SD:3918), and a `WXPIN` with DIR high and an NCO overflow do. Not tested: a stop with DIR high, other modes as the source, longer than 2 ms, a chip reset or power cycle, `PINCLEAR`, other pins, pulse/cycle across a cog stop (its value was 0, which shows nothing). SD:3856 says some state is reset while DIR is low and does not name the result. Served lines: `architecture/smart_pins.yaml:466-470` (the `during_reset_dir_low` rows for `%00001..%00011`: "IN low. WXPIN instructions are ignored."), `architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml:26` and `:37`, `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml:45` (F-743 carries the NCO clause); `language/pasm2/rqpin.yaml` and `language/pasm2/rdpin.yaml` say nothing of the result after a reset or a restart. A reader who takes a DIRL, a `WRPIN #0` or a new cog as clearing the result reads the old value. Not changed: `smart-pin-01011-quadrature-encoder.yaml:17` ("zero count anytime by pulsing DIR low"), a counting mode EF-399 did not run. Class search: `grep -rniE "(Z|result|register).{0,60}(DIRL|DIR low|DIR=0|reset)"` over `architecture/smart-pins`, `smart_pins.yaml`, `rqpin.yaml`, `rdpin.yaml`, `wxpin.yaml`, `dirl.yaml` (read; the `Z set to` rows are per-mode reset values, not survival).
**Proposed correction:** add at `smart_pins.yaml:466-470` and `smart-pin-00001…:26`, `:37`: "a long repository's value, as RQPIN reads it, was still there after DIRL, WRPIN #0, a cog stop and a new cog's start (EF-399; one value per run, about 10,000 clocks later; WXPIN with DIR low does not change it)"; at `rqpin.yaml` and `rdpin.yaml` a pointer to that line: "a pin's result is not cleared by DIRL, WRPIN #0 or a cog stop (EF-399; long repository and NCO frequency), so read a result only after IN has risen in the new mode".

---

## Found by the from-Chip last bench (2026-12-22) — F-782 … F-791

Source: the accepted entries EF-411 … EF-430 in `engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md` (the "2026-12 from-Chip last bench" sections). Each served line below was read on 2026-12-22; the searches behind them are in `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-follow-on/analysis/CLASS-SEARCH.md` (the last-bench section). Existing entries these results change were rewritten in place: F-653, F-659, F-687, F-729, F-748, F-749, F-750, F-760, F-774, F-775. The YAML is held (header), so each is decided into the held batch.

### F-782 — the GETPTR page says how the FIFO pointer comes to hold a download size is not documented; EF-412 reads it carried across a cog's restart of itself — `CONFIRMED` (found 2026-12-22, EF-412)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-412: after `WRFAST #0` and N `WFBYTE`s (N = 1, 4, 1000) in cog 1, the cog's `COGINIT` of itself with a load from hub left `GETPTR` reading, as the new program's first instruction, the value read just before: the buffer start plus N (3 runs × 6 cases). Run: a restart by the same cog, D[5] = 0, bytes. Served line: `language/pasm2/getptr.yaml:19` ("Not documented: how the FIFO pointer comes to hold the download size at that point").
**Proposed correction:** replace `:19` with: "The FIFO pointer is carried across a cog's `COGINIT` of itself: after `WRFAST #0, #start` and N `WFBYTE`s, the new program's first `GETPTR` reads start + N (EF-412). Read it before any `RDFAST` or `WRFAST` in the new program. To hand a count to a program started any other way, pass it in PTRA with `SETQ` and `COGINIT`."

### F-783 — the cog-state page says a pending ALT across COGINIT is not documented; EF-413 sees no alteration from a pending ALTD — `CONFIRMED` (found 2026-12-22, EF-413)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-413: 96 restarts of a cog running back-to-back `ALTD`s (`COGINIT` of it while running, and after `COGSTOP`, D[5] = 0 and 1) showed no alteration of the new program's first or second instruction; that an `ALTD` was pending rests on the unbroken chain. `ALTS`, `ALTR`, `ALTI`, `ALTB` and a self-restart were not run. Served lines: `architecture/cog_state.yaml:114` (`running_cog: "Not documented."`), `:115` (`free_cog`), with `:117` (their source line).
**Proposed correction:** both rows: "A pending `ALTD` did not alter the new program's first or second instruction (restarted while running, or after `COGSTOP`; D[5] = 0 and 1)." The rows name `ALTD` only and carry no "Not documented". For code that uses the other ALT forms, add: "Restart a cog at a point where it is outside an ALT sequence, such as waiting on a mailbox: an ALT is consumed by the instruction after it, so none is then pending."

### F-784 — the CORDIC pages say the accuracy of rotate, vector, log and exp is not documented or give no figure, and ROTXY and POLXY claim "Full 32-bit precision"; EF-418 measures errors of 0.6 to 2.4 LSB — `CONFIRMED` (found 2026-12-22, EF-418)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-418: largest error seen against exact values, over a table of chosen arguments and 4,096 random ones for each instruction: `QROTATE` 1.03 LSB, `QVECTOR` length 0.64 and angle 1.15, `QLOG` 0.68, `QEXP` 2.38 (under 1 LSB where the exact result is below 2^30). These are the largest seen, not bounds. Served lines: `architecture/cordic.yaml:189` ("Not documented: the accuracy of the rotate, polar-to-cartesian and cartesian-to-polar results"); `application-notes/p2an002-cordic-for-real-work.yaml:95` ("low bits approximate, no sourced bit count"); and contradicted as worded: `language/spin2/methods/rotxy.yaml:42`, `language/spin2/methods/polxy.yaml:41` ("Full 32-bit precision maintained"). **Observation, no registered class (EF-418):** with x = `$8000_0000`, `QROTATE` and `QVECTOR` returned 0 for both results in the cases printed; how near `$8000_0000` this starts is not known. It is recorded here and is not part of the correction.
**Proposed correction:** the answer for code: "CORDIC results are not exact in the last bits: the largest errors seen were `QROTATE` 1.03 LSB, `QVECTOR` length 0.64 and angle 1.15 (angle unit 2^-32 turn), `QLOG` 0.68, `QEXP` 2.38 (under 1 LSB below 2^30) (EF-418). Compare results within a tolerance, never for equality with a computed value." `rotxy.yaml:42` and `polxy.yaml:41` lose "Full 32-bit precision maintained" for "32-bit results; the last bit or so is not exact (see architecture/cordic.yaml)".

### F-785 — the hub page says which RAM slice a cog faces on a given clock is not documented; EF-416 measures it for all eight cogs — `CONFIRMED` (found 2026-12-22, EF-416)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-416: in each of cogs 0..7, a `RDLONG` of hub slice s issued right after a `GETCT` that read p took 9 + ((s − p − cog − 4) mod 8) clocks, and a `WRLONG` 3 + the same term (cog execution, FIFO idle). The constant includes the instruction's own clocks, so it gives an instruction's cost, not the slice on an absolute clock. Served line: `architecture/hub.yaml:74` (`phase: "Not documented: …"`).
**Proposed correction:** `:74`: "A `RDLONG` of slice s issued directly after a `GETCT` that read p takes 9 + ((s − p − cog − 4) mod 8) clocks, a `WRLONG` 3 + the same term, with p the low bits of the count; each next cog meets a given slice one clock sooner (cog execution, FIFO idle) (EF-416)."

### F-786 — the streamer mode page says a repeated lane letter has no stated reading; EF-423 reads the value's bits repeated to fill the byte — `CONFIRMED` (found 2026-12-22, EF-423)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-423: in the immediate `1DAC1`, `1DAC2` and `1DAC4` modes channel 0 output the value's bits repeated to fill 8 bits: 0 and 255; 0 to 255 in steps of 85; 0 to 255 in steps of 17. Each command held one value in every data position; the 2- and 4-channel modes and the `RDFAST`- and pin-fed forms were not run. Served line: `architecture/streamer/modes-reference.yaml:133-134` ("Not documented: a stated reading of the letters in the lane strings, their bit order, or a letter that repeats"). The order of values within a long is the page's own `alternate_bit_order` statement (`:35-37`).
**Proposed correction:** `:133-134`: "Each letter is one bit of a data value. In the immediate `1DAC1`, `1DAC2` and `1DAC4` modes a repeated letter repeats the value's bits to fill the channel's 8 bits: 1-bit data gives 0 or 255, 2-bit 0, 85, 170, 255, 4-bit steps of 17 (EF-423). Where exact DAC levels matter and more than one DAC channel is driven with repeated letters, use an 8-bit-per-channel mode (lane string `hgfedcba`, no repeat). For the order of values in a long see alternate_bit_order."

### F-787 — the capture page says a sustained rate for the 32-pin mode is not documented; EF-427 loses no sample to one a clock — `CONFIRMED` (found 2026-12-22, EF-427)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-427: a 32-pin capture to hub of 1,024 samples lost and repeated none at 1:16, 1:8, 1:4, 1:2 and 1:1, over 64 start phases and 3 runs, with the capturing cog making no hub access of its own during the capture (four lanes checked, group `%000`; another cog polled hub). Served line: `architecture/streamer/pin-capture.yaml:191` (`sustained_sample_rate_32_pin: "Not documented: …"`).
**Proposed correction:** move the statement from `not_documented` to `capture_behaviour`: "The 32-pin mode sustains one sample per clock for 1024-sample captures, with the capturing cog making no hub access of its own until the capture ends (wait with `WAITXFI`) (EF-427)."

### F-788 — P2AN004 says a limit on the measured frequency against clkfreq, and the accuracy of a reading, are not documented; EF-425 counts without loss to clkfreq/2 — `CONFIRMED` (found 2026-12-22, EF-425)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-425: `P_COUNTER_PERIODS` counted every rise expected, and `P_COUNTER_TICKS` windows closed within one input period of the gate, at `clkfreq`/8, /4, /3, /2.5 and /2 (100 MHz, the fastest run), for a source locked to `clkfreq`. Only `PERIODS` shows that no rise was lost. Served line: `application-notes/p2an004-frequency-rotation-rc-timing-measurement.yaml:92` (`measurement_ceiling`).
**Proposed correction:** `:92`: replace the "Not documented" sentence with: "For a source locked to clkfreq (one the P2 generates) the counters kept count to clkfreq/2: `P_COUNTER_PERIODS` counted every rise, and a `P_COUNTER_TICKS` window closed within one input period of the gate (EF-425). A free-running external signal is not locked: do not rely on a count near clkfreq/2 without checking it against the source's known rate."

### F-789 — the WAITMS and WAITUS pages say what a call past the `$8000_0000`-clock bound does is not documented; EF-414 sees `WAITMS` return at once — `CONFIRMED` (found 2026-12-22, EF-414)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-414: `WAITMS(15_000)` at 200 MHz (3 × 10^9 clocks, past 2^31) returned in 328 clocks, the same as `WAITMS(0)`. One request past the bound was run; `WAITUS`, requests past 2^32 clocks and the place where the change comes were not. The pages state that both methods compute one absolute target and share the interpreter's wait loop. Served lines: `language/spin2/methods/waitms.yaml:101-104`, `language/spin2/methods/waitus.yaml:101-104`. The served-unknowns audit lists the same two lines as S0091 and S0093; «#576» updates this entry and files no second one.
**Proposed correction:** the answer for code, at both: "Past the bound the call does not wait the time asked: `WAITMS(15_000)` at 200 MHz returned at once (EF-414). `WAITUS` uses the same wait. For a longer delay, loop over shorter calls, each within the bound, such as `REPEAT 15` around `WAITMS(1_000)`."

### F-790 — the Spin2 cog-start and LOCKNEW lines call a failed result "a negative value"; it is two fields, the C flag in bit 31 and an id in the low four bits — `CONFIRMED` (unspecific wording) (found 2026-12-22, Stephen: "Our goal for this YAML database is specific. We can't afford inspecificities.")
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
The interpreter builds both results the same way: the instruction with `WC`, then `BITC x,#31` (`coginit x,y wc`, Spin2 interpreter v55 `Spin2_interpreter.spin2:1103-1105`; `locknew x wc`, `:1124`, `:1131`). A failed `COGINIT(COGEXEC_NEW, …)` or `COGSPIN(NEWCOG, …)` returned `$8000_000F` (EF-120, EF-411). A failed `LOCKNEW` writes D = `$0000_000F` with C = 1 (EF-298, EF-390), so `LOCKNEW()` returns `$8000_000F`; that value is derived from those two facts, the Spin2 method itself was not run on failure. "Negative" names a side effect of where the flag sits, gives no value, and reads as an error code where a named cog start worked (F-750). Parallax's document gives `< 0` for a failed `LOCKNEW()`, which is the same test. Class search: `grep -rnE "[Nn]egative" deliverables/ai/P2 --include=*.yaml | grep -iE "lock|cog"`, every hit read: 15 lines in 7 files. `language/spin2/methods/coginit.yaml:54`; `cogspin.yaml:54`; `locknew.yaml:11`, `:17`, `:94`, `:95`, `:102`, `:111`; `language/spin2/patterns/implementation/spin2_cog_management.yaml:215`, `:295`; `spin2_shared_memory.yaml:11`; `language/spin2/concepts/object_archetypes.yaml:559`; `application-notes/p2an007-data-structures-new-facilities.yaml:79`, `:112`, `:142`. The P2AN007 document carries the same wording and takes the correction at its next release.
**Proposed correction:** name the fields at every line; keep the `< 0` code, which is right in all of them. `locknew.yaml:11`: "0..15: the lock number, bit 31 clear. `$8000_000F`: no lock available; bit 31 is the LOCKNEW instruction's C flag, set on failure, and the low four bits are `$F`. Test bit 31 first (`< 0` does): `$F` alone is also lock 15's number." `:94`, `:95`, `:102`, `:111` and the pattern, archetype and P2AN007 lines: "bit 31 set (`$8000_000F`): no lock available", or "no cog free" for a cog start. `coginit.yaml:54` and `cogspin.yaml:54`: "`$8000_000F`: no cog free. Bit 31 is COGINIT's C flag and the low four bits are `$F`. `< 0` tests bit 31; `== -1` is false", with F-750's text for a named cog.
`rdpin.yaml` and `rqpin.yaml` already describe their results by field and are the model for the wording. `lockchk.yaml` does too, but its content is wrong for the holder: F-791.

### F-791 — the LOCKCHK page says the check does not affect the lock; the method runs `LOCKREL … WC`, which releases a lock the calling cog holds — `CONFIRMED` (found 2026-12-22, the F-790 class search; Silicon Doc and interpreter source)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`LOCKCHK(lock)` is `lockrel x wc` then `bitc x,#31` (Spin2 interpreter v55 `Spin2_interpreter.spin2:1128`, `:1131`). The Silicon Doc on `LOCKREL` with `WC`: "If the cog executing LOCKREL is also the cog that is holding the lock, the normal LOCKREL behavior will still be performed (i.e. the lock will be released)" (`sources/silicon-doc/silicon-doc-text.txt:3700`). EF-299 agrees at the instruction: the holder's own `LOCKREL D WC` read C = 0 and D = its own id; another cog's, while the lock was held, read C = 1 and D = the holder's id. The Spin2 method itself was not run from the holder. Served lines, all in `language/spin2/methods/lockchk.yaml`: `:4` ("without affecting it"); `:22-27` (the "Verify lock ownership" example: run by the holder it releases the lock, then reports "We own this lock"; run by the last owner after a release it reports the same, since bits 3:0 then hold the last owner); `:37` ("Non-destructive read of lock state"); `:39` (owner "if captured"; the last owner otherwise, Spin2 v55 `:2440`); `:40` ("Does not affect lock state"); `:42` ("Can check any lock without owning it", true, and the only safe use). Class search: `grep -rniE "lockchk" deliverables/ai/P2`: no other page describes or calls it; four pages link to it.
**Proposed correction:** `:4` and the notes: "Reads a lock's state from a cog that does not hold it. Called by the cog that holds the lock, it releases the lock. Result: bit 31 = 1 while another cog holds the lock; bits 3:0 = the cog holding it, or the last one that did when bit 31 is 0." Remove the ownership example and replace it with: "A cog tracks its own locks in a variable, set when `LOCKTRY` returns TRUE and cleared at `LOCKREL`; no call reports ownership without releasing the lock." The two other examples keep their code with the note that the caller must not hold the lock.

---

## Found by the served-unknowns audit (2026-12-22) — F-792 … F-807

The audit read every served "not documented", "not tested" or "unknown" sentence. A line of that kind is no answer
for code, so each gets one of four things: the answer, a form that is right under every reading, a stated absence
that cites its source, or removal, with the question kept in `engineering/ingestion/KNOWLEDGE-GAPS.md`. Entries
F-792 … F-805 each hold one theme. **The replacement text for every line, with its source, is in
`engineering/operations/correction-details/2026-12-22-served-unknowns-lines.md`, grouped by these ids.**

### F-792 — `escape-strings.yaml` and `string_constants.yaml` teach that an unknown escape does not compile and that `\x00` does; pnut-ts v1.55.13 and Spin2 v55 say the reverse — `CONFIRMED` (found 2026-12-22, CP-003 re-run, E-022)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
CP-003 re-run under v1.55.13: `@\"a\db"` compiles to `61 5C 64 62 00`; `\x00` is refused with `STRING characters must range from 1 to 255 (m513)`. Spin2 v55 lists `\x01` to `\xFF` and "Unknown sequences are just passed verbatim" (`spin2-v55-text-2026-11-27.txt:394`). The served lines follow v1.55.8, which behaved otherwise. Also wrong and not in the audit's list: `escape-strings.yaml:48` ("`\x00` also compiles") and `:135` ("`\x00` compiles").
**Proposed correction:** at `escape-strings.yaml:48`, `:108-110`, `:126-127`, `:134-135` and `string_constants.yaml:117`: an unknown escape is kept as written (`\d` gives the two bytes `\` and `d`, and `\0` gives `\` and `0`, not a zero byte); `\x00` does not compile (m513); the error entry becomes m513 with cause `\x00`.

### F-793 — 16 lines say hub-execution instruction clocks are "not documented"; the instruction table's Hub Exec column gives them and EF-150 measures straight-line code — `CONFIRMED` (found 2026-12-22, EF-150)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
The instruction table gives hub-execution clocks per instruction ("same" as cog execution for most rows; branches, hub reads and hub writes have their own ranges; FIFO instructions are "FIFO IN USE"). EF-150: a straight run of `NOP` or `ADD` costs 2 clocks per instruction in all eight hub phases.
**Proposed correction:** the 16 lines state that rule, the table's ranges and the EF-150 figure, one wording on every page (worklist; 10 files under `deliverables/ai/P2/`, led by `cog_hub_execution.yaml`).

### F-794 — 67 Spin2 lines, one per method or construct page, say "Clock count: not documented"; no fixed count exists, and the pages give no form for timed code — `CONFIRMED` (found 2026-12-22)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
The interpreter fetches bytecodes and variables from hub RAM, and each access waits for its hub slice, so a call's duration is not one figure.
**Proposed correction:** each line says that and gives the form: schedule against `GETCT()` with `WAITCT()`, or put the timed part in inline PASM2. `waitct.yaml:48` states how the interpreter's poll returns (worklist).

### F-795 — `calld.yaml` and `branch_addressing.yaml` leave the far relative `CALLD` in cog code "not documented"; pnut-ts emits an instruction count for all four registers, and in hub execution the hardware reads `CALLD PA`'s field as bytes — `CONFIRMED` (found 2026-12-22, CP-064, EF-106)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
**Proposed correction:** the 5 lines state what the assembler emits and give the forms that land under every reading: `#\label` (absolute), the near `#label` (9-bit), or the hand-encoded byte offset in hub code. Do not use the far relative form the assembler emits (worklist).

### F-796 — `labels.yaml` (7 lines) and `org.yaml` (2 lines) leave assembler rules "not documented" that the assembler answers — `CONFIRMED` (found 2026-12-22, CP-060 to CP-063)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
**Proposed correction:** the lines state the measured rules: label characters and length, the local scope across `DAT` blocks, the `REP @.label` scope, the symbol limit, the limits `ORG` takes, and the mode of a `DAT` block before its first `ORG` (worklist).

### F-797 — the `COGINIT`, `COGSPIN` and `COGSTOP` pages leave the failure result, the stack buffer, its size and its overflow "not established"; the interpreter source and EF-120, EF-145 and EF-147 answer them — `CONFIRMED` (found 2026-12-22)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
**Proposed correction:** the 9 lines state the failure result by its fields (F-750's wording), that a failed `COGSPIN` has already written its stack buffer, the interpreter's stack layout and how to size from it, that there is no overflow check, and what a second `COGSTOP` leaves (worklist; `cogspin.yaml`, `cogstop.yaml`, `coginit.yaml`, `guides/quick-queries.yaml`).

### F-798 — 49 smart-pin lines serve "not documented" for registers a mode does not use, for Z where the mode has no result, and for start-up reads that have a safe order — `CONFIRMED` (found 2026-12-22)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
**Proposed correction:** where the mode text names no X or Y, or only some bits, the line says so as a stated absence; Z lines on output modes are removed; ADC and asynchronous-receive lines give the order "wait for IN, then read"; the streamer and output-enable lines state what the Silicon Doc and the bench give (worklist; `architecture/smart_pins.yaml`, the mode pages under `deliverables/ai/P2/architecture/smart-pins/`, `streamer_smartpin_control.yaml`, `wypin.yaml`, `rdpin.yaml`).

### F-799 — 16 pin lines leave slew rate, bias resistors, a bus keeper, pin arbitration and the order of OUT and DIR "not documented"; the mode field and the instructions answer them — `CONFIRMED` (found 2026-12-22)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
The pin-mode field holds only the mode select, C, I, O, HHH and LLL, so it has no slew-rate, bias or keeper setting.
**Proposed correction:** the lines state those absences, the resistive-drive form for a pull, that cogs' outputs are ORed with no arbiter, and the instruction order of the Spin2 pin methods; edge times in nanoseconds are removed (worklist; `io_pin_timing.yaml`, `pin-drive-configuration.yaml`, both `basic-io.yaml` pages, `resource-ownership.yaml`, `decomposition-glossary.yaml`).

### F-800 — 8 `clock_system.yaml` lines leave PLL exit, RC fallback, a clock output pin and PLL lock "not documented" where a form right under every reading exists — `CONFIRMED` (found 2026-12-22)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
**Proposed correction:** give the exit order Parallax's own `CLKSET` uses, the fixed 10 ms wait on RCFAST counted at 30 MHz (never on RCSLOW, where that count lasts 10 s or more), a smart pin as the clock output, and the RCFAST limits; remove the fallback and coefficient unknowns (worklist; G-033 keeps the questions).

### F-801 — 10 interrupt, event and attention lines leave nesting depth, the requester of an attention and detection clocks "not documented"; the Silicon Doc and EF-154, EF-187, EF-188, EF-204, EF-289 and EF-385 answer them — `CONFIRMED` (found 2026-12-22)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
**Proposed correction:** state the fixed priorities and the nesting they allow, that ATN does not name the asking cog, the measured detection figures, and that Spin2 `WAITATN()` polls; remove the debug-ROM encodings line (worklist). Also `event_system.yaml:531` ("no clock count is documented" for WAITxxx): the EF-422 figures, as F-658 gives them for `:60`.

### F-802 — 22 cog, FIFO, LUT, streamer and XBYTE lines serve unknowns that are internal, or that a stated fact or form already covers — `CONFIRMED` (found 2026-12-22)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
**Proposed correction:** internal details no program can observe are removed; the rest state the fact or the form: LUT sharing is by writes only, `XBYTE` has no single-step mode, `HUBSET` has five selections, and the wait after a no-wait `WRFAST` (worklist; 12 files under `deliverables/ai/P2/`, led by `cog_state.yaml` and `xbyte_engine.yaml`).

### F-803 — `sd-card-boot.yaml` says the boot file's name, place, size and order are "not documented", and says the ROM verifies a checksum and starts the program with `COGINIT`; the ROM listing answers the first and contradicts the second — `CONFIRMED` (found 2026-12-22, ROM listing v33_01j)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`sources/rom-booter/rom_booter_v33_01j.lst`: names `:922-925`, tried in the order `_BOOT_P2.BIX`, `_BOOT_P2.BIY` (`:1360-1371`); 8.3 match with attribute bits 7, 6, 4 and 3 clear (`:1412-1420`), in one cluster of the root directory (`:1389`), which the ROM takes to be the first of the data area, from two FATs and the sectors per FAT, without reading the root-cluster field (`:1282-1293`), stopping at the first empty entry; size limited to (512-16) x 1024 = 507,904 bytes (`:933`, `:1482`); sectors read consecutively from the first cluster (`:1488-1490`); boot code tagged "Prop" or "ProP" at `$17C` of the MBR or volume sector runs before any file (`:1203`, `:1253`, `:1452-1465`). After loading, the same cog copies 496 longs into its registers and jumps to `$000` (`:1496-1503`): no `COGINIT`, and no checksum of the file. The data blocks' CRC16 is not checked (`:1558`).
**Proposed correction:** `:41` and the `knowledge_gaps` block (`:64-70`) as the worklist gives; `:43` (step 6, "Verifies application checksum") and `:61` ("Boot file content checksum failure") are removed; `:44` (step 7) becomes "Copies the first 496 longs into the booting cog's registers and jumps to `$000`". The Monitor and TAQOZ `knowledge_gaps` blocks go, with their index bullets.

### F-804 — 9 application-note and add-on-board lines serve unknowns that a source answers or that no program needs — `CONFIRMED` (found 2026-12-22)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
**Proposed correction:** P2AN001 gives the Silicon Doc's ENOB table; P2AN003 gives the clamp before the `WYPIN` and drops the filter corner; P2AN004, the video board and the WX module lose lines that no code depends on (worklist; the three `p2an00*` companion files, `addon-digital-video-out.yaml`, `addon-wx-wifi.yaml`).

### F-805 — 9 Spin2 lines misdescribe or leave unknown `VARBASE`, `C_Z`, inline PASM2's flags and stack budget, and the time-span arithmetic — `CONFIRMED` (found 2026-12-22)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
**Proposed correction:** `VARBASE` is a long that holds the object base pointer, and `@VARBASE` is the VAR base address; `C_Z` in a Spin2 statement shows the interpreter's flags, because the interpreter rewrites C and Z at every bytecode it dispatches, so save flags inside the inline block; the three examples at `debug-commands/c-z.yaml:40-70` print `C_Z` after an `ORG` … `END` block as if it held the block's flags, and are rewritten to save them with `WRC` and `WRZ` into locals and print the locals; set C and Z in the block before using them; the span figures are arithmetic on the 32-bit counter and need no "no source states them" (worklist).

### F-806 — the Control board page's LED PWM example gives a frame period of 0, so the LED is almost off at every brightness — `CONFIRMED` (found 2026-12-22, EF-339, EF-396)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`hardware/addon-control-board.yaml:117`: `PINSTART(base_pin + led_num, P_PWM_SAWTOOTH | P_OE, 255, brightness)`. In sawtooth PWM X[15:0] is the base period and X[31:16] the frame period in base periods (Silicon Doc, %01001), so X = 255 sets a base period of 255 clocks and a frame field of 0, which acts as 65,536 base periods; brightness 0..255 is then at most 0.4 percent on. Class search over `P_PWM_*` `PINSTART` and `WXPIN` lines: this is the only one with a literal X that omits the frame; `basic-io.yaml:357`, `:361` pass a variable `period` that must hold both fields.
**Proposed correction:** `PINSTART(base_pin + led_num, P_PWM_SAWTOOTH | P_OE, 255 << 16 | 100, brightness)` (frame of 255 base periods, so 0 is off and 255 fully on; base period 100 clocks); it compiles under v1.55.13. At `basic-io.yaml:357` and `:361` name the fields: `frame << 16 | base`.

### F-807 — `elseifndef.yaml`'s configuration check relies on a bare undefined name stopping the build; the compiler accepts it as a `CON` constant, so the build passes — `CONFIRMED` (found 2026-12-22, pnut-ts v1.55.13)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`language/spin2/preprocessor/elseifndef.yaml:50` (`examples[1].code`): a file starts in a `CON` section, so `CONFIG_ERROR_CHECK_SETTINGS` alone defines a constant of value 0 and compilation goes on. This is the compile gate's one remaining failure, and it blocks the release.
**Proposed correction:** replace the bare name and its comment with `#ERROR "Network enabled without IP_ADDRESS, or no serial configured"` (`error.yaml`; it stops the build at that line under v1.55.13). Update the manifest entry's reason with it; `fails_at: 15` stays if the line does not move.

## Found by the lock-instruction review (2026-12-22) — F-808 … F-811

Every served file that names a lock instruction or method was searched, and its lock code read. The evidence is Parallax's documents, the interpreter source and accepted bench entries.

### F-808 — PASM2 lock examples run `LOCKREL D WC` on the register that holds the lock number, or use it to prove ownership; it overwrites the number with a cog id and releases the caller's own lock — `CONFIRMED` (found 2026-12-22, EF-299, EF-218)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
With `WC` and a register D, `LOCKREL` writes the current or last owner's cog id into D, and still releases the lock if the caller holds it (`silicon-doc-text.txt:3700`; EF-299). The PASM2 twin of F-791:
1. `language/pasm2/lockrel.yaml:54-63`, "Lock Ownership Verification": run by the holder, it drops the lock in the middle of the guarded work. Run by the last owner after a release, it passes the check, because D names the last owner of a free lock too (EF-218: C = 0 with the stopped worker's id). It then returns after a `LOCKTRY` whose C nothing tests.
2. `architecture/locks.yaml:192` and `:321`: `LOCKREL lock_num WC` replaces the lock number, so the next `LOCKTRY lock_num` acts on the lock whose number is that cog id.
3. `language/pasm2/lockrel.yaml:5`: `write: —`, though D is written in this form.
**Proposed correction:** (1) remove the example; in its place: "a cog tracks its own locks in a flag, set when `LOCKTRY` returns C = 1 and cleared at `LOCKREL`" (the "Scoped Lock Release" example shows it). (2) Copy first, in both places: `MOV owner, lock_num` then `LOCKREL owner WC`, with "D is overwritten with a cog id; run it only from a cog that does not hold the lock". Add: "C = 0 does not show that this `LOCKREL` released anything: a lock that was already free reads the same". (3) `write: "D, only with WC and a register D"`.

### F-809 — PASM2 lock examples take a literal lock number that nothing allocates; `LOCKTRY` never takes an unallocated lock, so the spinning ones hang — `CONFIRMED` (found 2026-12-22, Silicon Doc)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`LOCKTRY` gives C = 0 when the lock is held by another cog or is not allocated (`silicon-doc-text.txt:3688`); a lock is allocated by `LOCKNEW` (`:3674`). `architecture/locks.yaml`, `pattern_prerequisite`, already says not to use a literal number. These do, with no `LOCKNEW` shown: `language/pasm2/concepts/multi_cog_synchronization.yaml:29`, `:33`, `:102-115` (`SPI_LOCK = 5`, spins), `:123`, `:135-144` (spins), `:317-327` (`barrier_lock = 3`, spins), `:355-368` (spins); `language/pasm2/locktry.yaml:32-39`, `:53-74`; `language/pasm2/lockrel.yaml:32-39`, `:64-72`. `multi_cog_synchronization.yaml:26` gives C = 0 as "busy" only. The debugger's own `#15` examples (`locktry.yaml:40-44`, `lockrel.yaml:40-46`) are Parallax's code on a lock the debugger allocated, and stay. Class search: `grep -rnEi "lock(try|rel|ret) +#" deliverables/ai/P2`.
**Proposed correction:** each example holds the number in a register that `LOCKNEW lock_num WC` filled, tests C, and passes the number to the other cogs through hub RAM. `:26` reads "C = 0 if another cog holds it or it is not allocated; waiting on a lock nobody allocates never ends".

### F-810 — no page says what a failed `LOCKNEW` does next: its result names lock 15 to every other lock instruction, so an unchecked failure shares, and can free, another program's lock 15 — `CONFIRMED` (found 2026-12-22, EF-390, Silicon Doc)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
A failed `LOCKNEW` writes `$0000_000F` (EF-390), and `LOCKNEW()` therefore gives `$8000_000F` (F-790). `LOCKTRY`, `LOCKREL` and `LOCKRET` act on D[3:0] (instruction CSV rows 245-247), so either value names lock 15. Any cog may `LOCKRET` any lock, and that also releases it from its holder (`silicon-doc-text.txt:3686`, `:3698`). In a `-d` build lock 15 is the debugger's. Served lines:
1. `language/spin2/patterns/implementation/spin2_shared_memory.yaml:10-11`: `start()` neither tests nor returns the result, and `write_shared()` then takes lock 15.
2. `language/spin2/methods/locknew.yaml:57-61`: `init_all_locks()` returns FALSE on a partial failure and leaves the locks it did get allocated.
3. `locknew.yaml:94-95` (`unchecked_allocation`): "not a lock this code allocated", without naming which lock it is.
**Proposed correction:** (1) `start() : ok` with `ok := lock_id >= 0`. (2) On failure, `LOCKRET` each number that is `>= 0`, and no other. (3) Name the consequence: "the low four bits are `$F`, so `LOCKTRY` works on lock 15 and `LOCKRET` frees it, whoever holds it; in a DEBUG build that is the debugger's lock". The same sentence goes in `language/pasm2/locknew.yaml` with F-751's text, with "`WC` is the only way to see the failure". The Assembly manual's LOCKNEW entry (`part-ii/instructions-l.md:56`) gives D on success only, and takes the line at its next release.

### F-811 — the Spin2 `LOCKTRY` timeout example calls `LOCKTRY` again after its loop has taken the lock, and depends on a second take by the holder succeeding, which no document states — `CONFIRMED` (found 2026-12-22)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`language/spin2/methods/locktry.yaml:36-43`: `REPEAT UNTIL LOCKTRY(lock_id) OR …`, then `if NOT LOCKTRY(lock_id)` / `ABORT`. If a holder's second `LOCKTRY` returned 0, the example would abort holding the lock. The Silicon Doc's failure cases are another cog holding it and not allocated (`silicon-doc-text.txt:3688`); it does not describe a second take.
**Proposed correction:** keep the first result, which is right whatever a second take returns (compiles under pnut-ts v1.55.13): `repeat` / `got := LOCKTRY(lock_id)` / `until got or (GETCT() - deadline) > 0`, then `if not got` / `ABORT`. Add to the notes: "take a lock once and release it once; do not count on nested takes".

## Found by the second retirement pass (2026-12-01) — F-735

Source: the 2026-12-01 retirement of the 2025 pattern-analysis family
(`engineering/ingestion/archived/RETIREMENT-PASS-2026-12-01.md`, *Second pass*). Served YAML was read only to find
where that family's numbers landed.

### F-735 — corpus statistics are served whose only record is a 2025 agent-produced pattern analysis that nobody measured — `CONFIRMED` (found 2026-12-01)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
Sixteen pattern pages serve a `usage_frequency` percentage. Two of them also serve a `prevalence` count:
- `language/spin2/patterns/structural/no_objects.yaml:4`, `:78-79` (`"372 of 730 files"`, `51.0%`);
- `architecture/patterns-analysis/asm_integration_analysis.yaml:3`, `:80-81` (`"210 of 730 files"`, `28.8%`);
- the fourteen `language/spin2/patterns/applications/*.yaml` pages, e.g. `robotics.yaml:3` (`"12.3%"`).

Nine idiom pages also serve `usage_count` figures. One is `language/spin2/idioms/memory-access.yaml:10` (`16845`); the
others are `timing-delays`, `loop-patterns`, `pin-operations` and `bit-manipulation` under `spin2/idioms/`, and
`conditional-execution`, `hub-memory`, `timing-control` and `register-operations` under `pasm2/idioms/`.

The only record behind these numbers:
- `engineering/ingestion/archived/pattern-analysis-2025/` (`COMPLETE-PATTERN-AUDIT-730-FILES.md`,
  `p2-complete-pattern-catalog.yaml`, `idiom-extraction-report.md`). Its own index says the work is Claude (Opus 4.1)
  output. The family disagrees with itself on the corpus size: 688 files in `OBJECT-PATTERN-ANALYSIS-INDEX.md`, 730
  elsewhere.
- The idiom counts came from `engineering/tools/extract-idioms.py`. It has hard-coded paths to a 2025 workstation, no
  caller, and no record of the corpus it ran over.
- No accepted tool reproduces any of these figures. A percentage nobody measured is not a fact (trust ruling
  2026-11-25; agent output is an indicator only, 2026-11-13).

Code-difference test: met. A generator weighing patterns by "usage frequency" ranks them on numbers nobody can check.

Class search: `grep -rlE 'of 730 files|usage_frequency:|sample_size: 730|730 files' deliverables/ai/P2` returns the 16
pattern pages. `grep -rl 'usage_count:' deliverables/ai/P2` returns the 9 idiom pages.

**Proposed correction:** remove the corpus statistics (`usage_frequency`, `prevalence`, `percentage`, `usage_count`).
Alternatively, re-measure them with a committed tool over a named corpus and cite that tool's output. The pattern and
idiom content itself is not in question here.

---

## Found by the gap research against the formal set (2026-11-30) — F-731 … F-734

Source: `engineering/ingestion/KNOWLEDGE-GAPS.md`, the 2026-11-30 outcome lines of G-032, G-034, G-035 and G-043,
which searched every formal capture for each open gap; served YAML read only to compare. Each served line below
says a fact is undocumented, or names it differently, where a formal document states it.

### F-731 — SCAS serves its Z rule as `Result == 0`; its cited PASM2 Manual row and its twin SCA page say `Product == 0` — `CONFIRMED` (found 2026-11-30, G-043)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`language/pasm2/scas.yaml:7` (`z: Result == 0`) against its own `documentation_source`, the PASM2 Manual's SCAS row
`Product = 0` and *"the Z flag is set (1) if the product (before scaling down) is zero"*
(`engineering/ingestion/sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:3718`, `:3722`); the same page's
`flags_affected` (*"Set if the product (before scaling down) is zero"*) and `sca.yaml:31` (`z: Product == 0`) already
serve the product. Code-difference test: met — with D = S = 1 the product is 1 and the scaled value 0, so a reader
taking "Result" as the scaled value expects Z = 1 where the manual says Z = 0. Class search: `grep -rln 'z: Result == 0'
deliverables/ai/P2/language/pasm2` filtered to pages that also say "product": `scas.yaml` only. **Proposed
correction:** `scas.yaml:7` reads `z: Product == 0`, as `sca.yaml:31` does. Silicon untested (G-043's bench arm).

### F-732 — the DIR registers are served as undocumented after reset, though the Hardware Manual states they are low while RESn is held low — `CONFIRMED` (found 2026-11-30, G-032)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`architecture/system-registers/dira-dirb-registers.yaml:107` (*"While RESn is low, all cogs are disabled and the I/O
pins are floating. Not documented: the state of the DIR bits after reset"*), `complete-system-registers-index.yaml:136`
and `:149` (*"Not documented: the value after reset …"*). The Hardware Manual's Shutdown section lists "the RESn pin
goes low" as the first powered-shutdown case, in which "no cogs are running and all I/O pins become high-impedance
inputs", and says "with all the cogs terminated, all I/O pin DIR bits are naturally low (i.e. set to input)"
(`engineering/ingestion/sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:299-301`, `:307`); the
served page carries that last sentence at `:108` without joining it to RESn. Not stated by any document: the DIR
value during the restart and at cog 0's first instruction. Class search: `grep -rn -i 'not documented[^"]*after
reset' deliverables/ai/P2 --include=*.yaml` (the three lines above only). **Proposed correction:** while RESn is held
low the DIR bits are low (Hardware Manual, Shutdown); the serial loader starts the loaded program with
`COGINIT #0,#$00000` (`sources/rom-booter/rom_booter_v33_01j.lst:667`), and a `COGINIT` leaves DIRA, DIRB, OUTA and OUTB
at 0 (EF-145), so the program's first instruction in cog 0 finds all its own DIR and OUT bits low.

### F-733 — 5 V on an I/O pin is served as "Not documented" though the documents state the limit and that the pins are not 5 V tolerant — `CONFIRMED` (found 2026-11-30, G-034)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`architecture/io_pin_timing.yaml:258` (`five_volt_inputs: "Not documented: 5 V signals on an I/O pin."`) and
`architecture/smart_pins.yaml:667` (*"… Not documented: 5 V signals on an I/O pin."*). Stated: *"DO NOT CONNECT 5V
DIRECTLY TO ANY OF THE P2 SMART I/O PINS! ALL I/O PINS OPERATE AT 3.3V LOGIC LEVEL AND ARE NOT 5V TOLERANT !"*
(`engineering/ingestion/sources/edge-breakout-board/edge-breakout-board-narrative.txt:227-229`), and the Datasheet's
absolute maximum of Vxxyy + 0.3 V with the ±10 mA protection-diode allowance (`p2-datasheet-text.txt:2130`, `:2140`,
`:2147-2149`), which `io_pin_timing.yaml` already serves elsewhere. Not stated: what the pin does at 5 V. Class search:
`grep -rn -i -E 'not documented: 5 ?V|5 ?V tolerant|5V signals' deliverables/ai/P2 --include=*.yaml` (the two lines
above; `programming-prop-plug.yaml:56` is the plug's own input and stands). **Proposed correction:** the I/O pins are
not 5 V tolerant and must not be connected to 5 V directly (Edge Breakout guide; Datasheet absolute maximum: Vxxyy + 0.3 V,
which may be exceeded only while the protection-diode current stays within ±10 mA, footnote 1).

### F-734 — the pin-drive page serves "Not documented: an open-drain composition" though both manuals state P62's open-drain mode and the ROM gives its mode word — `CONFIRMED` (found 2026-11-30, G-035)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`architecture/pin-drive-configuration.yaml:266` (`open_drain: "Not documented: an open-drain composition of the
pin-mode field"`), on a page whose aliases include "open drain" (`:24`). The Silicon Doc and the Hardware Manual say
P62 "will go into open-drain mode when either the INA or INB mask of a command is non-0"
(`engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt:4825`; `p2-hardware-manual-text-2026-11-27.txt:1595`),
and the ROM sets it with the async-transmit word `%111<<11+%01_11110_0`, *"asynchronous serial transmit, float on
high"* (`sources/rom-booter/rom_booter_v33_01j.lst:437`, `:679`): high drive %111 (float) with the fast low drive.
`architecture/serial_loader.yaml:25` already serves the P62 sentence. Class search: `grep -rn -i 'open-drain\|open drain'
deliverables/ai/P2 --include=*.yaml` (every hit opened: the add-on and Spin2-convention hits describe other parts or
comment text and stand). **Proposed correction:** one open-drain composition is documented — the ROM loader's P62
word, HHH = %111 (float) with LLL = %000 — cited to the ROM listing and the two manuals. HHH and LLL are chosen
independently from the same eight settings, so open-source is the reverse, HHH = %000 with LLL = %111
(`P_HIGH_FAST | P_LOW_FLOAT`). The pin-mode table has no keeper or bus-hold setting.

---

## Found by the formal-set conflict sweep, topics 11-14 (2026-11-30) — F-730

Source: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` (topics 11-14 results); served YAML
read only to compare.

### F-730 — the RTC and HD Audio add-on pages serve the guides' "dual 2x6-pin" headers for boards that plug into one accessory socket — `CONFIRMED` (found 2026-11-30, E-094)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`hardware/addon-rtc.yaml:170` (`headers: "dual 2x6-pin female passthrough …"`) and `hardware/addon-hd-audio.yaml:145`
(`form_factor: "dual 2x6-pin female pass-through headers …"`), `:153` (`connector: "dual 2x6-pin female passthrough
headers … (each board)"`) follow the guides' key-specification line (E-094). The same pages serve the single socket:
`addon-rtc.yaml:25` (*"It fits any standard single …"*); `addon-hd-audio.yaml:28-29`, `:39` and `:104` (*"single 8-pin
accessory-header group"*). Each board plugs into one 2x6 socket and uses offsets +0..+7 (the guides' pin tables; the
#64014 schematic's J101 and J201). Class search: `grep -rn -i "dual 2x6" deliverables/ai/P2 --include=*.yaml` (every
hit opened; `addon-hyperram-hyperflash.yaml`, `addon-motor-driver.yaml` and `hub75_adapter.yaml` span two headers and
stand). **Proposed correction:** each board has one 2x6-pin female pass-through header; the HD Audio set's two boards
fit side by side at a dual port; the guides' "dual" line is recorded as E-094.

## Found by the formal-set conflict sweep, topics 6-10 (2026-11-27) — F-728, F-729

Source: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` (topics 6-10 results), which
compared every pair of formal documents per topic and read the served YAML only to compare. A further served site
for E-040 is added to F-721 below.

### F-728 — the serial-loader page serves a 9,600-baud floor with no clock condition and tells the sender to re-autobaud after `Prop_Clk`; at a PLL clock the ROM's autobaud limit puts the floor near 45,700 baud — `CONFIRMED` (found 2026-11-27, E-086)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`architecture/serial_loader.yaml:7-8` (*"auto-baud detection supporting 9600 to 2 Mbaud"*), `:27` (`line_format`,
*"9,600 to 2,000,000 baud"*), `:43-45` (`supported_rates`, minimum *"9600 baud"*) and `:64` (`prop_clk.response`,
*"…then send '> ' to adjust the baud rate to the new clock configuration"*) follow the Silicon Doc and the Hardware
Manual. The ROM's autobaud ISR rejects a `>` whose seven-bit fall-to-fall time exceeds `$58E4` = 22,756 clocks
(`sources/rom-booter/rom_booter_v33_01j.lst:381-388`, `:426`), and `Prop_Clk` restarts the loader on that ISR at the
new clock (`:595-597`, `:525`): the floor is 7 × f / 22,756 baud, 9,228 at the RC clock's `rc_max` but about 45,680
at 148.5 MHz. Class search: `grep -rn -i -E "9,?600" deliverables/ai/P2 --include=*.yaml` (every hit opened; the
loader's lines are the four above, `boot-rom/p2-monitor.yaml:22` is at the RC clock and stands, the rest are
application baud constants). **Proposed correction:** `supported_rates` states 9,600 as the floor at the RC clock;
`prop_clk` adds that the next "> " must be sent at no less than about 7 × f / 22,756 baud at the new clock f, citing
E-086. Code-difference test: met — a host loader that sends `Prop_Clk` and stays at 9,600-38,400 baud gets no answer
at a PLL clock; it must raise its rate first, or skip `Prop_Clk`.

### F-729 — the async serial top rate is served as "up to clock/3" on three pages and as a sysclock/1 transmit example on another, with nothing joining them — `CONFIRMED` (found 2026-11-27, E-082)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`architecture/smart_pins.yaml:52` (`serial_max_baud_rate`), `architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml:215`
and `smart-pin-11111-async-serial-receive.yaml:237` serve *"…up to clock/3 baud rate"* (the Silicon Doc and the
Datasheet); `architecture/streamer/pin-capture.yaml:118-125` (`serial_333mbaud_capture`, *"…sets baud = sysclock/1"*)
serves Spin2 v55's LOGIC example, and `language/spin2/debug-displays/logic.yaml:26` points to it. Class search:
`grep -rn -i -E "clock/3|sysclock/1|333 ?Mbaud" deliverables/ai/P2 --include=*.yaml` (every hit opened; the sync
"clock/2" lines are not in the conflict). Code-difference test: met — an agent sizing an async transmitter's bit
period below 3 clocks is told on one page it is outside the limit and shown it working on another.
**Bench answer (2026-12-22, EF-420, VO-J-210; 8-bit, 200 MHz, sender and receiver on one clock):** `%11110` sent all
64 words right back to back at 4, 3, 2 and 1 clocks a bit; `%11111` took them back to back at 4 and 3, at 2 only with
8 idle clocks between words, and at 1 none. SD:213 promises "up to clock/3 baud rate", which receive meets.
**Proposed correction:** the three clock/3 lines serve the rule code follows: keep a bit period of 3 clocks or more
(X[31:16] >= 3) in both directions, the documented clock/3; and add that the transmit pin alone also sent right at 2
and 1 clocks a bit, for a streamer or other sampling receiver, as in Spin2 v55's LOGIC example, not for a `%11111`
receiver (EF-420; the documents promise no more than clock/3). `pin-capture.yaml:118-125` says its 333 Mbaud is the
transmit side, captured by the streamer, and that a smart-pin receiver takes clock/3 (E-082).

---

## Found by the formal-set conflict sweep, topics 1-5 (2026-11-27) — F-726, F-727

Source: `engineering/ingestion/central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` (topics 1-5 results), which
compared every pair of formal documents per topic and read the served YAML only to compare.

### F-726 — the CLKFREQ page tells the reader to update CLKFREQ after CLKSET, which updates it, and says CLKFREQ "always reflects" the clock, which a raw HUBSET does not change — `CONFIRMED` (found 2026-11-27, E-076)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`language/spin2/system-variables/clkfreq.yaml:14-15` (*"When changing clock configuration at runtime via
HUBSET or CLKSET, update CLKFREQ to match the new frequency."*) and `:68` (*"Always reflects current
operating frequency in Hz"*) contradict the same page's `:71-72` (*"Must be updated manually if clock changed
via raw HUBSET"*, *"CLKSET method updates CLKFREQ automatically"*), Spin2 v55 (`spin2-v55-text-2026-11-27.txt:2430`,
`:5660-5677`) and the v55 interpreter's CLKSET (`Spin2_interpreter.spin2:1946-1973`, which writes both
variables; its HUBSET handler `:1940-1943` does not). `language/spin2/methods/clkset.yaml:35` and
`methods/hubset.yaml:33` already agree with v55. Same class: `clkmode.yaml:13` (*"Reading CLKMODE shows the
current clock configuration"*) has the same gap after a raw HUBSET. **Proposed correction:** `:14-15` → after a
raw HUBSET, write CLKFREQ and CLKMODE to match, or use CLKSET, which updates both; `:68` → holds the frequency
set at start, by CLKSET or by a direct write; `clkmode.yaml:13` the same qualifier. Code-difference test: met —
an agent following `:14-15` after CLKSET writes the variable twice harmlessly, but following `:68` after a raw
HUBSET it trusts a stale CLKFREQ for timing. The Hardware Manual's opposite sentence (E-076) never reached the
KB. Class search: `grep -rn -i -E "always reflects|update CLKFREQ" deliverables/ai/P2` (2026-11-27).

### F-727 — three board pages serve the guides' "9 pF, internal to the P2's on-chip crystal oscillator"; the chip's loading caps are off, 15 pF or 30 pF per pin, and the Edge modules drive XI from a TCXO — `CONFIRMED` (found 2026-11-27, E-071, E-072)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`hardware/p2-eval-board.yaml:55` (`crystal`), `hardware/edge-standard-module.yaml:53` and
`hardware/edge-32mb-module.yaml:68` (`crystal_load_capacitance`). The guides say it (E-071); the chip documents
give `%CC` = off / 15 pF / 30 pF per pin (`silicon-doc-text.txt:2706-2715`, `p2-hardware-manual-text-2026-11-27.txt:585-586`,
`p2-datasheet-text.txt:820-822`, `spin2-v55-text-2026-11-27.txt:5629`). On the Edge pages the line sits beside
the TCXO (`edge-standard-module.yaml:52`, `edge-32mb-module.yaml:67`), whose output drives XI
(`p2-hardware-manual-text-2026-11-27.txt:1883`; E-072), so no crystal load applies there. Class search:
`grep -rn -E "9 ?pF" deliverables/ai/P2 --include=*.yaml` — these three hits only (2026-11-27).
**Proposed correction:** the Eval Board page keeps the guide's sentence as a quotation, states the `%CC`
settings and cites E-071; the Edge pages replace the load-capacitance key with the TCXO-drives-XI statement
and cite E-071 and E-072. Code-difference test: met — an agent clocking an Edge module picks the external-clock
XI mode, not a crystal mode with loading caps.

## Found by the designer-provenance audit (2026-11-27) — F-724, F-725

Source: `engineering/ingestion/central-analysis/DESIGNER-PROVENANCE-AUDIT.md` (§6), which traced the
designer's clarifications and forum posts into served YAML; Chip Gracey's input is a hint, not a source
(ruling 2026-11-25). Every other served landing had a Parallax document or an accepted bench result
behind it.

### F-724 — the motor-PWM pattern serves "a complementary pair is ALWAYS two Smart Pins … coordinated carefully; the dead-band is produced in software" with no Parallax line behind the "always" — `CONFIRMED` (found 2026-11-27)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`architecture/smart_pin_patterns.yaml:61-67` (`motor_pwm_with_deadtime.description`).
(`language/pasm2/concepts/streamer_smartpin_control.yaml:197-198` states only the mode-list fact, with its
source, and is right as it stands.) The Silicon Doc's PWM
mode list (`silicon-doc-text.txt:3818-3820`, `:4034-4070`) has no complementary or dead-band mode, which
supports "the P2 has no single-pin complementary-output or dead-band PWM mode" by absence; nothing in a
Parallax document or an accepted bench result states "ALWAYS two Smart Pins … coordinated carefully" —
the wording follows the designer's answer. **Proposed correction:** keep the mode-list statement with its
source; state the two-pin software dead-time as the pattern this entry shows, not as the only way, and
drop "ALWAYS" and "coordinated carefully" (the served-content boundary: a claim no source states is not
served). Code-difference test: not met for the example code (unchanged); the correction removes an
unsourced absolute, which is why it is filed.

### F-725 — P2AN001's companion serves "three pins on one node … ~3x data/time (lower noise)" with no source — `CONFIRMED` (found 2026-11-27)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`application-notes/p2an001-single-pin-instrumentation-adc.yaml:66` (*"Recipe 2 — three pins on one node,
constant impedance, ~3x data/time (lower noise)"*) cites nothing on that line; the master
(`P2AN001.md:245`) attributes it to the designer's forum thread. No Parallax document or accepted bench
result states the three-pin technique or its "~3x". **Proposed correction:** label the line as the
designer's forum technique and drop the unsourced "~3x data/time (lower noise)". Code-difference test: not met (`adc-three-pin.spin2` is unchanged); filed because the figure is
served without a source.

---

## Found by the #64014 schematic reading (2026-11-27) — F-723

### F-723 — the HD-Audio page serves the ADC board's CAD strap and I2C pull-ups as unknown; the Rev A schematic shows CAD tied low (address $10) and 2.2 kΩ pull-ups on SCL and SDA — `CONFIRMED` (found 2026-11-27)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`hardware/addon-hd-audio.yaml:60-63` (`unknown_on_this_board`: *"UNKNOWN today: which level the #64014
ADC board ties the codec's CAD pin to … and whether the board carries I2C pull-ups. The board guide
states neither."*) and `:159` (*"Which I2C address the board answers at ($10 or $11) is unknown - the
board guide does not state the CAD strap level"*).
**What the schematic shows** (#64014 Rev A, 22 Aug 2022, sheet 2 *64014A ADC*; recorded with its method
and witnesses in `sources/P2-HD-Audio-Add-on/P2-HD-Audio-Add-on-complete-extraction-audit.md`, the
2026-11-27 schematic section): U101 (AK5704EN) CAD is wired to its VSS2 pin and the VSS2 ground node —
tied low — so by the chip's rule (`sources/P2-HD-Audio-Add-on/ak5704-datasheet-reading.md:24`, datasheet
pp.75-76) the codec answers at **$10**; the *Pullups/Downs* block carries **R111 and R113, 2.2K**, from
TVDD to SCL (IO+6) and SDA (IO+7), with the sheet-1 BOM agreeing; R105 100K pulls PDN (IO+0) low. Each
reading was made on two crops of the same zone and, for values, the BOM.
**Proposed correction:** `unknown_on_this_board` and `:159` are replaced by the readings, cited to the
schematic by sheet and block: the codec answers at $10 (CAD tied to VSS2); the ADC board carries 2.2 kΩ
pull-ups from TVDD on SCL and SDA; PDN is pulled low by 100 kΩ, so the codec stays powered down until the
P2 drives IO+0 high. Nothing is served about where TVDD comes from: no driver code depends on it (G-014). The open gap rows G-014 and G-039 take the same evidence (they are moved in their own register).
Code-difference test: met. An agent writing the codec driver can address $10 without probing both
addresses, need not add external I2C pull-ups, and knows to drive PDN high before talking to the codec.

---

## Found by the Datasheet residual pass (2026-11-27) — F-722

### F-722 — the Datasheet's derived instruction tables carry three wrong clocks cells (CALLD ×2, EXECF) and drop the per-row "+1 if crosses hub long" footnote — `CONFIRMED` (found 2026-11-27)
> **KB decision:** not KB: the derived table artifact in the ingestion tree; the served pages are right
**Location:** `engineering/ingestion/sources/p2-datasheet/pasm2-complete-instruction-tables.md:237`
(`CALLD D,{#}S` — `4 / 4`), `:238` (`CALLD PA/PB/PTRA/PTRB,#{\}A` — `4 / 4`), `:245` (`EXECF {#}D` —
`4 / ILLEGAL`).
**What the page prints:** Datasheet p.40 (rendered at 110 dpi and read): `4 / 13...20` for both CALLD
rows and `4 / 4` for EXECF. `camelot lattice -p 36-46` reads the same, and the instruction CSV agrees
(`…Sheet1.csv:181`, `:430`: `4` / `13...20`; `:351`: `4` / `same`). The artifact is the outlier, so this
is our capture, not the document. The same reconciliation (407 camelot rows = 407 artifact rows,
387 matched, 17 resolved by the render, these 3) found that the artifact drops the page's per-row footnote
marker "+1 if crosses hub long": none on the Branch table, and on Hub RAM a table-wide note that would
cover RDBYTE and WRBYTE, which the page does not mark. Recorded in the Datasheet audit of record, §11.2.
**KB impact: none.** `language/pasm2/calld.yaml:81`, `:87` serve `4 / 13-20`; `execf.yaml:8`, `:14`
serve `4` and `4/4` (grepped 2026-11-27).
**Proposed correction (ingestion head, not a YAML edit):** re-derive the table artifact through an
ingest-source pass from the page (camelot plus the render), beside the old file with a SUPERSEDED-BY
note; or mark the three rows and the footnote loss "do not read" in the folder's audit. The old file is
not edited by hand. Unexplained, not investigated: the artifact's description column omits trailing
clauses that camelot reads whole (MUXNIBS, MUXNITS, RGBEXP, RGBSQZ, ROL, ROR, SAL, SAR, CRCNIB); the
description column was not compared row by row.

---

## Found by the ROM booter audit of record (2026-11-27) — F-721

### F-721 — the boot-pattern page serves both flash rows with `p60: any` and a flash-failure outcome of serial or shutdown; its own prose, and the ROM, put a microSD boot first when P60 is pulled up — `CONFIRMED` (found 2026-11-27, E-040)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`architecture/boot-rom/boot-pattern-selection.yaml:41-45` (`p61: up`, `p60: any`, `p59: float`,
fallback "If flash fails: serial 60 s") and `:47-51` (`p61: up`, `p60: any`, `p59: down`, fallback "If
flash fails: shutdown") follow the two documents' tables. The same page's `without_a_p59_pullup`
(`:69`) says *"If the probe finds no program, the ROM then checks P60. A pull-up found on P60 starts
the microSD card boot."*, which is what the ROM does: after a failed SPI load it tests P60 and jumps to
`_start_sdcard` on a pull-up before `try_serial` (`sources/rom-booter/rom_booter_v33_01j.lst:286-291`,
`:318-334`). The document side is E-040 (`CONFIRMED`, `engineering/ingestion/SOURCE-ERRATA.md`).
Class search `grep -rn -i 'flash fails\|p60: any' deliverables/ai/P2 --include=*.yaml` (every hit
opened): the two rows above and `:35-39` (`p61: any`, `p60: any`, `p59: up`, "Serial only", which goes to
serial before any P61 or P60 test, `lst:220-221`; not wrong); `hardware/edge-standard-module.yaml:234-235`
and `hardware/edge-32mb-module.yaml:218-219` quote the Edge guide's switch table ("If SPI flash fails
then serial window of 60 seconds" / "then shutdown"), the board guide's own wording, against the same
listing fact.
**Proposed correction:** on the two flash rows, the fallback becomes: if flash fails and P60 is pulled
up, the ROM tries the microSD card first; otherwise serial 60 s (row 3) or shutdown (row 4) — with
`lst:286-291` cited; `p60: any` stays for how the row is *selected*. The two Edge module pages keep
the guide's text and gain a note, citing `lst:286-291`, that after a failed flash load a pull-up on
P60 starts the microSD boot first (whether that board pulls P60 up is the guide's to state, not ours).
Code-difference test: met. An agent writing a fast-boot product with a microSD socket on P58-P61 expects
a failed flash to shut the chip down; with the correction it knows the ROM will try the card first.
**Further sites (formal-set conflict sweep, topic 8a, 2026-11-27).** Two lines the class search above could not
reach, because they write `P60=any` and "If fails": `architecture/serial_loader.yaml:21` (*"As the 60 s fallback
window after a failed flash boot (P61=pull-up, P59=float)…"*) and `architecture/boot-rom/_index.yaml:166`
(`triggered_when`, *"P61=up P60=any P59=f -- … If fails, program from serial within 60 s window. And P61=up P60=any
P59=down -- … If it fails, shutdown."*); and `architecture/boot-rom/spi-flash-boot.yaml:27-30`
(`flash_priority_patterns`, the Hardware Manual's two flash rows quoted, *"If fails, program from serial within 60 s
window."* / *"If it fails, shutdown."*), whose own `:50` and `:112` already state the P60 path — it keeps the quotation
and gains the note, as the Edge pages do. The same correction applies. Widened class search:
`grep -rn -i "flash fails\|if spi flash\|If flash fails\|further serial window\|If fails" deliverables/ai/P2 --include=*.yaml`.

---

## Found by the superscript fusion audit (2026-11-27) — F-720

### F-720 — the Silicon Doc's captures write the exponent of *"automatic 2ⁿ SINC2"* as `2n`, joined onto the base — `CONFIRMED` (found 2026-11-27)
> **KB decision:** not KB: the captures are in the ingestion tree; no served page carries `2n SINC2`

**Location:** `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt:201` (*"Several ADC
sampling modes: automatic 2n SINC2, …"*); the same string is in `complete-silicon-doc-reference.md`
and `p2-documentation.txt` in that folder (`grep -rlF '2n SINC2'`, 2026-11-27).

**Mechanism:** the Silicon Doc DOCX (`Parallax Propeller 2 Documentation v35 - Rev B_C
Silicon.docx`) has exactly one superscript run, the `n` of 2ⁿ, and the captures join it onto the
`2`. `audit-docx-superscript-fusion.py` on the DOCX and `silicon-doc-text.txt`: 1 run, 0 marked,
1 fused, exit 1; a marked render (`docx_walk.py --mark-superscript`) writes `2^{n}`. Same mechanism
as F-332 and F-719 (both archived 2026-11-27), here an exponent rather than a footnote mark.

**Not measured:** the same phrase appears in captures of other documents (the datasheet's
`p2-datasheet-text.txt` and `-narrative.txt`, the TAQOZ guide's two captures,
`smart-pins-catalog/ingestionSources/basic-io/silicon-doc-extract.md`); whether each source prints a
superscript there was not read.

**Proposed correction (ingestion head, not a YAML edit):** a Silicon Doc re-extraction with the
superscript marked, beside the current capture and recorded in a SUPERSEDED-BY note; or, since it
is one run, a reading note in the source's audit of record naming the line and the printed form.
Closes when the fusion audit reports 1 of 1 marked on the current Silicon Doc capture, or the note
is in place and the capture is listed as carrying it.

---

## Found by the evidence-trust Visit 2 and 3 loads (2026-11-13) — F-696 … F-715

Source: the accepted entries EF-219 … EF-240 in `engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md` (the Visit-2 and Visit-3 section; EF-219 … EF-221 P-E, EF-222 … EF-224 P-F, EF-225 … EF-228 P-N, EF-229 … EF-235 P-M, EF-236 … EF-240 P-G), read with the first-reader analyses and the second reads in `engineering/analysis/2026-11-13-evidence-trust-v2-results/` (`pe-analysis.md` + `pe-second-read.md`, `pf-analysis.md` + `pf-second-read.md`, `pn-analysis.md` + `pn-second-read.md`, `pm-analysis.md` + `pm-second-read.md`, `pg-analysis.md` + `pg-second-read.md`). Same form as F-694 … F-695 and F-685 … F-692: one finding per claim class, each with its CLASS SEARCH (every served line opened by the register's writer, not taken from the analyses; paths under `deliverables/ai/P2/`). The second readers' corrections are binding and are applied in the proposed corrections below. Only accepted entries ground a finding. The YAML is held (header), so every entry below is decided into the held batch.

Candidates became findings as follows. **P-E:** candidate 1 is F-696 (needs Stephen's ruling), 2 and 3 (the "not tested / not documented" half) are F-697, 3 (the unconditional "OUT=1 enables ADC" half) is F-698, 4 and the second reader's six-places widening are F-699. **P-F:** candidates 1, 2, 4 are F-700 (narrowed), 3 and the missed `WRPIN #0` scope candidate are F-701. **P-N:** candidates 1, 2 (and 6 as a wording caution) are F-702, 3 and 4 (with `pin-capture.yaml:176`) are F-703. **P-M:** candidate 1 is F-704, 2 is F-705 and F-706, 3 is F-707, 4 is F-708, 5 is F-709, 6 is F-710. **P-G:** candidate 1 is F-711, 2 is F-712, 4 is F-713, 5 is F-714, and the second reader's new finding about `:45` and `:13` is F-715.

Not filed, and why. (1) Citation-only candidates where no served wording changes and no agent's code would differ: P-E candidate 5 (`smart-pin-00001-long-repository-or-dac-noise.yaml:34,:150` add EF-220; those two lines are in F-699 for another reason); P-F candidate 5 (`pinstart.yaml:18-20`, supported for continuous mode, source `:23` may cite EF-222) and candidate 6 (`smart-pin-11100-sync-serial-transmit.yaml:157` and `:147-150`, start-stop, EF-224; `:62-64` is a reset-time `Y = 0` write that EF-224 did not do, so it is not cited); P-N candidate 5 (`smart_pins.yaml:211-214`, `:221-224`, `:228-233` may cite EF-226 and EF-227); P-G candidate 3 (`smart-pin-11011-usb-host-device.yaml:80-83` agree with EF-237), candidate 7 (`:13` "D[14] not observable on the rig" stays true for EF-102's rig) and `:195` (supported by EF-239). (2) Not results: the P-M M4-out mode arms (void, rig defect at S571), the `%11011` "HELD WITH TT=%00" lines (false), the P-M (h) M4R loading and (i) DOC `%11100`/`%11110` cells (held to fold into the M4-out record after a fixed re-run, so P-M candidate 7 files nothing: no `smart_pins.yaml:492-498` change; and candidate 8 is dropped: no "held = drive or pull" citation beside `:495`, `:497`); P-G bit time (f) (held: five BIT TIME NO READING, rig defect; no EF, so the `D_14` rate clause at `:55` waits for the re-run); P-G candidate 6 (the record-B DP IN count, printed not judged, grounds no served text; F-715 is the consequence of that rule for `:45` and `:13`); the P-N post-hoc phase formula (a fit after the run, not a result). (3) The VO rows and RESULTS.md are not served YAML.

### F-696 — the E6 erratum says the other DAC smart-pin modes "were not tested" and its title and effect name the DAC-noise mode only; EF-219 and EF-220 measure the effect in all three DAC modes on two pin pairs, and EF-221 adds the `RQPIN` and IN behaviour — `CONFIRMED` (the stale `:105` is a fact; the erratum's scope, title and classification need Stephen's ruling)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it. **Stephen's ruling is needed on the wording of the erratum** (`engineering/ingestion/AUTHORITATIVE-SOURCES.md` §1.6): whether E6 widens to the three DAC smart-pin modes under one title, or is split. The second reader's note, a fit and not a ruling: across the three modes the data show one trigger (TT bit 0 clear, OUT high, a DAC smart mode) and one workaround (TT bit 0 set), which is the test for one erratum, not three.
EF-219: `%00010` and `%00011`, TT = `%00`, OUT high, on P4 (P4..P7 group) and P2 (P0..P3 group), 4 of 4 runs: the pin's read state read 0 in 20 of 20 samples and `RQPIN` 0 for each of 20 completed periods, exactly as with OUT low, while the same pin left undriven under a running ADC read about half scale (2,051..2,219 of 4,096); TT = `%01` OUT high read 2,062..2,216 and `RQPIN` 129..133 of 256. EF-220: the same for `%00001` on P2/P3 (EF-071's result on a second pair, read state and `RQPIN`). EF-221: in the ADC-off conditions (OUT low at TT `%00` or `%01`, OUT high at TT `%00`) IN still rose (two rises after an `AKPIN`, each within the 200,000-clock wait, 90 of 90 accumulations) and `RQPIN` returned 0; the observation is "reads as OUT low", not "the ADC is not running" (the pin's own voltage was not measured, and U covers a floating pin only). Tested region: TT `%00` against `%01` only (`%1x` not tested), `P_DAC_990R_3V` only, X = 256 and Y = `$8080` for the dither modes, X = 0 and Y = 0 for noise, one board, 200 MHz, no load on the pin. The EF-071 workaround's ADC half (TT bit 0 set, OUT high runs the ADC) is shown in all three modes on both observables; its second half, "the DAC then drives the pin while the ADC runs", is **not shown by any run** (F-699).
Class search `grep -rnE "OUT Needs TT|out_needs_tt|dac_smart_pin_mode_out|\bE6\b" deliverables/ai/P2 --include=*.yaml`: 7 hit lines in 3 files, all opened: `architecture/silicon_errata.yaml:21`, `:28` (alias lists), `:103-104` (the key and the title "In the DAC-Noise Smart-Pin Mode, OUT Needs TT Bit 0 to Run the ADC"); `architecture/smart_pins.yaml:26` (the title mirrored) and `:415` (the key `out_needs_tt_bit0_to_run_adc`); `language/spin2/methods/wrpin.yaml:147` (the key). The search was keyed on the title's words, so it missed a second
alias in other words: `architecture/smart_pins.yaml:27` ("DAC mode OUT does not start ADC", found 2026-12-01 by the
from-Chip study S5). It states the erratum as a general rule of "DAC mode", but the rule was measured only in the
three DAC smart-pin modes (EF-071, EF-219, EF-220); the DAC with the smart pin off (`smart_pins.yaml:400-401`) was not
tested (F-697). Alias search for E6's rule in other words, `grep -nE -i "OUT.*ADC|ADC.*OUT|does not start"` on
`architecture/smart_pins.yaml` and `architecture/silicon_errata.yaml` (2026-12-01): `smart_pins.yaml:26`, `:27`, and
`silicon_errata.yaml:104`-`:106` are E6's title, alias and text; `smart_pins.yaml:400`, `:401`, `:413`, `:415`,
`:416` and `silicon_errata.yaml:116` state the documents' `%TT` rule or its key and source, not an alias; no third
alias. Served text: `silicon_errata.yaml:105` "The other DAC smart-pin modes (%00010 and %00011) were not tested: Parallax's documents give them the same OUT-enables-ADC rule, and whether they behave as %00001 does is not documented." (stale: tested); `:106` "Raising OUT does not start the ADC; the pin reads exactly as with OUT low. Of the TT settings, only %00 and %01 were tested; %1x was not." (the `%1x` half stands); `:107` "The DAC then drives the pin while the ADC runs." (F-699); `:115-116` sources EF-071 and the SD `%TT` table. The Parallax documents also conflict with each other here: SD:3800 "0x = OUT enables ADC in DAC_MODE" against HM:905 "0x | OUT enables DAC in DAC_MODE"; the runs read the ADC half only.
**Proposed correction (for Stephen's ruling):** `:105` loses "were not tested" and "is not documented" and states the measured modes, pins and region above (EF-219, EF-220); `:106` can add that `RQPIN` (PASM2 `RQPIN`/`RDPIN`) returns 0 for each completed period while IN still rises (EF-221), and keeps "%1x was not [tested]"; the title at `:104` and `smart_pins.yaml:26` and the key names follow his ruling on scope; the alias
`smart_pins.yaml:27` follows the same retitle and names the DAC smart-pin modes, not "DAC mode"; sources add EF-219 .. EF-221. Nothing here states the DAC drives the pin (F-699).
**Stephen's ruling (2026-11-13): one erratum across all three DAC smart-pin modes, retitled** (option A of: one widened erratum / a separate entry per mode / delete the stale line only). E6 keeps its number; its title at `:104` and the mirror at `smart_pins.yaml:26` name the DAC smart-pin modes `%00001`–`%00011`, not DAC-noise only; the key names follow the title; `:105` states the measured modes, pins and region; "the DAC then drives the pin" is grounded on the `%TT` table (SD:3797), not on EF-071, in the same edit (F-699).

### F-697 — the DAC-mode pages and `smart_pins.yaml` say the behaviour of `%00010` and `%00011` at TT = `%00` is "not documented" or "not tested"; EF-219 measures it, and `wrpin.yaml` already serves the three-mode claim on a one-mode source — `CONFIRMED` (found 2026-11-13, EF-219, EF-220)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-219 and EF-220, as in F-696: in `%00010` and `%00011` at TT = `%00`, OUT high reads as OUT low on both observables (read state and `RQPIN`), at TT = `%01` OUT high runs the ADC on both, on P4 and on P2; `%00001` the same on P2/P3.
Class search `grep -rnE "OUT[ =]*(=|is)? ?(1|high).{0,40}(enable|ADC)|OUT enables|enables (the )?ADC|OUT=1|requires OUT|(%00010|%00011).{0,80}not (tested|documented)|other DAC smart|OUT runs the ADC|OUT needs TT|runs the ADC|OUT high runs" deliverables/ai/P2 --include=*.yaml`, widened by the F-696 and F-699 searches (every hit opened): the statements that these two modes are untested or undocumented, 6 locations in 3 files: `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml:47` ("Not documented: the behavior of this mode with TT = %00.") and `:185` ("the other DAC smart pin modes are not documented"); `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml:50` (the same sentence) and `:200`; `architecture/smart_pins.yaml:377` ("the other DAC smart pin modes are not documented") and `:415` ("Not documented: the behavior in modes %00010 and %00011, and for the other forms (TT = %1x)"; only the `%00010`/`%00011` half is filled, the `%1x` half stays, the need screen cut it). Already stating the three-mode claim, on EF-071's one-mode source: `language/spin2/methods/wrpin.yaml:61-66` ("ON SILICON, OUT runs the ADC only while TT bit 0 is set (TT = %00: OUT high runs nothing)") and `:148-149` (`condition` "%SSSSS = %00001 to %00011", `effect`), source `:151` "EF-071": the claim is now supported at TT `%00`/`%01`, and it contradicted `silicon_errata.yaml:105` ("not tested") inside the served tree until now. Not in this class: `wrpin.yaml:56-57` and `smart_pins.yaml:400-401` (the smart-pin-OFF DAC context, not tested here), `smart_pins.yaml:413` (`adc_control`, Parallax's text), and the `DIR=1, OUT=1` lines of `pinhigh.yaml`, `basic-io.yaml`, `smart-pin-00000-normal-mode.yaml` (another subject).
**Proposed correction:** the six locations replace "not documented" with the measured statement (TT = `%00`: OUT high reads as OUT low, read state and `RQPIN`; TT = `%01`: OUT high runs the ADC; `P_DAC_990R_3V`, X = 256, Y = `$8080`, pins P2 and P4; EF-219); `wrpin.yaml:151` and the sources of `smart-pin-00001-long-repository-or-dac-noise.yaml:34,:150` add EF-219 and EF-220 (citation only for `00001`, whose wording does not change); `smart_pins.yaml:415` loses its "Not documented: ... TT = %1x": `:413` already serves Parallax's rule for the DAC modes (`1x` = OTHER enables the ADC, SD:3801).

### F-698 — the `%00010` and `%00011` pages say OUT high enables the ADC, unconditionally, in six places; EF-219 measures that at TT = `%00` it does not — `CONFIRMED` (found 2026-11-13, EF-219)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-219 as in F-696: at TT = `%00` an agent that raises OUT and reads `RDPIN`/`RQPIN` to measure loading gets 0 each period, with IN still rising (EF-221); with TT bit 0 set (`P_OE`) it gets the accumulation. The served examples already set `P_OE` (`smart-pin-00010-...:78`, `:91`, `:112`; `smart-pin-00011-...:83`, `:101`, `:121`), so they are on the working side; what misleads is the unconditional prose, which leads an agent to write a TT = `%00` load-measurement set-up that reads 0.
Class search: the F-697 search, hits of the form "OUT=1 enables" / "requires OUT=1" / "if OUT=1" (every one opened): 7 locations in 2 files. `smart-pin-00010-dac-16bit-pseudo-random-dither.yaml:45` ("ADC accumulation (if OUT=1)"), `:58` ("OUT=1 enables ADC for load measurement"), `:101` ("(requires OUT=1)"), `:175` ("OUT=1 enables ADC; the accumulation can be used to measure loading on the DAC pin"); `smart-pin-00011-dac-16bit-pwm-dither.yaml:48` ("ADC accumulation (if OUT=1)"), `:61` (Parallax's sentence, quoted and sourced: "If OUT is high, the ADC will be enabled and RDPIN/RQPIN can be used to retrieve the 16-bit ADC accumulation ..."), `:109` ("(requires OUT=1)"). Not in this class: the example comments `smart-pin-00010-...:96` and `smart-pin-00011-...:110` ("OUT=1 enables the ADC; PINWRITE also raises DIR"), which sit in code whose mode word carries `P_OE`; the `enable:` lines `:47` and `:50` (F-697).
**Proposed correction:** each line says OUT high **with TT bit 0 set (`P_OE`)** enables the ADC, and at TT = `%00` OUT high reads as OUT low (EF-219); `00011:61` keeps Parallax's quotation and adds the silicon qualification beside it, sourced to EF-219.

### F-699 — seven served lines say "the DAC drives the pin while the ADC runs" and source it to EF-071; no run shows it — `CONFIRMED` (a missing source; the statement stands on Parallax's table or is marked not measured) (found 2026-11-13, EF-219 .. EF-221 read by the second reader)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
In EF-219's TT = `%01` condition the ADC read 2,062..2,216 of 4,096 and the same pin left undriven read 2,051..2,219; with Y at `$8080` (near mid-scale) a driven pin and a floating pin read alike, so drive is not separable (CU sep C2 NO in 6 of 6 runs). EF-071's C2 was likewise about 50 % and had no floating-pin control; EF-054 measured drive only in the smart-pin-off cog-DAC mode. So "the DAC drives the pin while the ADC runs" is Parallax's table (SD:3797 "x1 = output enabled, regardless of DIR"; HM:903 and :905), not a bench result, and EF-071 is not its source.
Class search `grep -rnE "DAC (then )?drives the pin|fast DAC drives|drives the pin while" deliverables/ai/P2 --include=*.yaml`: 7 hit lines in 6 files, all opened: `architecture/silicon_errata.yaml:107` (`rule`: "The DAC then drives the pin while the ADC runs."); `language/spin2/methods/wrpin.yaml:150` (`workaround`, same sentence; source `:151` EF-071); `architecture/smart_pins.yaml:415` ("OUT high runs the ADC and the fast DAC drives the pin while it runs"; source `:416` EF-071); `architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml:34` ("the DAC then drives the pin while the ADC runs") and `:150` (the source line, EF-071); `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml:47` and `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml:50` ("with TT bit 0 set (P_OE / P_TT_01) the DAC drives the pin while the ADC runs").
**Proposed correction:** each line states the clause as Parallax's `%TT` table says it (SD:3797; HM:903, :905), sourced to those and not to EF-071; EF-071 stays the source of the ADC half only. The clause is not changed to say the DAC does not drive.

### F-700 — the `%11100` page says a first word written after DIR rises "is lost and the second is sent twice"; EF-222 and EF-223 measure that the word written while DIR is low is sent first, a post-DIRH first word was in neither of two slots at any tested delay or rate, and "sent twice" is not general — `CONFIRMED` (a scope finding: the "lost" is measured and wider than served, the "sent twice" is narrowed) (found 2026-11-13, EF-222, EF-223)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-222: in `%11100` continuous mode with the clock started only after the writes, a first word written while DIR was low was sent first (also with 4,000 clocks between it and DIRH, or between DIRH and the second write); a first word written after DIRH was in neither of the two word slots, at W1-to-W2 intervals of 2, 4, 34, 4,004 and 100,004 clocks, with 4,004 clocks from DIRH to the first write, and at 10, 30, 100, 300 and 1,000 clocks per clock transition; 5 of 5 rounds per arm, all identical. EF-223: a pin given `$C6` while DIR was low, then `WRPIN #0`, a new `WRPIN` and `WXPIN` of the mode, DIR staying low throughout, then DIRH, W1 (`$A5`), W2 (`$3C`), sent `$C6, $3C`; with nothing written after DIRH it sent `$C6, $C6`; of two words written while DIR is low the later is sent first and again (`$3C, $3C`). EF-090's `$3C, $3C` is reproduced; in EF-090's arrangement the pin's previous word equals W2, so whether the first `$3C` is the held word or W2 is **not separated** there. EF-223 partly supersedes EF-090's "sends the second twice" as a general statement. Not tested: a word left from an earlier run (a DIR high-to-low after the pin ran, with a held word other than W2), PINCLEAR on a running transmitter, a single write after DIRH with no second write, a starting state whose last word is not W2, start-stop with a reset-time write, other word lengths, a third word slot.
Class search `grep -rniE "sent twice|first of two words|loses that first|first word|prime[sd]? (the|its) shifter|primes the shifter|flows (straight|right) through" deliverables/ai/P2 --include=*.yaml` (every hit opened): the continuous-mode first-word statements, 5 locations in 4 files. Contradicted as a general statement, `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml:155` ("Written after DIR rises, the first of two words is lost and the second is sent twice."; source `:156` EF-090). Narrowing only (true in the tested domain; a word written earlier in the same reset goes out first): `language/pasm2/wypin.yaml:72` ("enabling first and then writing loses that first word", source `:73`) and `architecture/smart_pins.yaml:123-125` ("enabling first loses the word") and `:495` ("a first word written with WYPIN during reset primes the shifter; during reset the buffer flows straight into the shifter"). Agree and stay (EF-222 may be cited): `language/spin2/methods/pinstart.yaml:18-20` (supported for continuous mode; start-stop with a reset-time write is untested, so the line is not widened). Not in this class: the other hits, which are other subjects (`rqpin.yaml:36`, `rdpin.yaml:34`, `pasm2/rdpin.yaml:34`, `smart-pin-11111-async-serial-receive.yaml:45`, `wordswap.yaml:15`, `smart-pin-11110-async-serial-transmit.yaml:43`); the example comment `smart-pin-11100-...:77` ("First word, written while DIR is low") is on the working side.
**Proposed correction:** `smart-pin-11100-...:155` replaces "the first of two words is lost and the second is sent twice" with the measured statement: a first word written after DIR rises was in neither of the two word slots at any tested delay (2 to 100,004 clocks between the writes, 4,004 from DIRH) or rate (10 to 1,000 clocks per transition), so no wait fixes it; the first word sent is the word written while DIR was low, and a word written earlier in the same reset goes out first (`$C6` then `$3C`; `$C6` twice when nothing follows DIRH), with the form that is right whatever the pin held before: each time the pin is started, write the first word (or an idle word) with `WYPIN` while DIR is low, then `DIRH`; `:156` adds EF-222 and EF-223 beside EF-090. `wypin.yaml:72` adds "and a word written earlier while DIR was low, if any, goes out first". `smart_pins.yaml:495` (and `:123-125`) add only: "a word written with WYPIN during reset is kept through `WRPIN #0` and a re-configuration of the mode while DIR stays low (EF-223)"; the second reader strikes "kept through DIRL" and "re-enabled with no word written in reset, the pin sends the word it last held" as not shown. The code advice (write the first word, or an idle word, while DIR is low) is right under every reading and stays.

### F-701 — pages say `WRPIN #0` and `PINCLEAR` "reset" the pin and "clear all smart pin configuration", sourced to EF-012's activity reading; EF-223 shows a `%11100` transmit word written in the same reset survives `WRPIN #0` — `CONFIRMED` (a scope candidate, not a contradiction) (found 2026-11-13, EF-223)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-223 (as in F-700): the word written while DIR was low survived `WRPIN #0`, a new `WRPIN` and `WXPIN`, with TX's DIR low from before the write to the DIRH (the second `DIRL` acted on a pin already low, so it was not a reset edge on TX). EF-012 measured that a running pin's activity stops (`running = 200, after = 0`), not the data word; the served lines say "resets" and do not say what state is kept. Shown only for a pin already in reset; **not shown**: a `WRPIN #0`/`PINCLEAR` on a running transmitter, which is the case `pinclear.yaml:18` "default state" invites, and Spin2 `PINCLEAR` itself (the worker's PASM did the same two operations).
Class search `grep -rnE "WRPIN #0|WRPIN\(.{1,20}, ?0\)|resets a running smart pin|returns a pin to normal mode" deliverables/ai/P2 --include=*.yaml` plus the `default state|simple input state|Clears all smart pin` lines of `pinclear.yaml` (every hit opened): the "resets"/"clears" statements, 12 locations in 4 files. `language/spin2/methods/pinclear.yaml:18` ("Reset pin 16 to default state") and `:31` ("Resets pin to simple input state") over-read only for the narrow case; `:32` ("Clears all smart pin configuration") is **not contradicted** (the Y data word is not the WRPIN configuration); `architecture/smart_pins.yaml:37-38`, `:110-111`, `:594` (source) and `:105` (source) ("WRPIN #0 ... resets a running smart pin without a DIR cycle", EF-012); `language/pasm2/wrpin.yaml:25-26`, `:35` (source), `:74` and `:82` ("resets a running smart pin even with DIR high"); `language/pasm2/concepts/basic-io.yaml:275` ("resets a running smart pin with DIR high"). Not in this class: `wrpin.yaml:102` (Spin2 example `WRPIN(pin, 0)`), `pinclear.yaml:37` (the operations list), `p2-architecture-mental-model.yaml:152` (Parallax's "returns a pin to normal mode").
**Proposed correction:** a one-line scope note at `pinclear.yaml:18`, `:31` and at the "resets a running smart pin" lines (first at `smart_pins.yaml:37-38`): "`WRPIN #0` leaves a `%11100` transmit word written in the same reset in place (EF-223). After `WRPIN #0` or `PINCLEAR`, and before `DIRH`, write every X and Y value the new mode uses; do not rely on them being cleared". No line is changed to say `WRPIN #0` does not reset.
**Re-run update (2026-12-16):** EF-012's rig ran on P32; EF-262 (P4) repeats it (a running NCO counted 200 IN events in 100 ms, 0 after `WRPIN #0` with no DIR cycle) and supersedes it. Re-cite EF-262 where the proposed correction names EF-012; no wording change.
**Class-search update (2026-12-16, «#542», EF-351):** a second datum, and it reaches `:32`. In `%01110` a Y[0] = 1 written once in reset still selected the up/down count after DIRL then DIRH, and after `WRPIN #0` with the mode and `WXPIN #0` written again; it was cleared only when another mode (a long repository) ran in between. Y[0] is that mode's counting-variant select (`smart_pins.yaml:78`, `:455`), so `pinclear.yaml:32` ("Clears all smart pin configuration") over-reads for it, where EF-223's data word did not. The same rule covers it (write X and Y for the new mode while DIR is low). The scope note gains: "a `%01110` Y[0] written in reset survived `WRPIN #0` and a mode rewrite (EF-351)", and it goes at `:32` too.

### F-702 — the pin-capture filter-delay lines serve "lags by 37 clocks" at tap 3 as the lag and say filt1..3 and other taps are not documented; EF-225 .. EF-227 measure the tap-3 lag as 34..41 by CT phase, filt1..3 equal to filt0 at taps 0 and 3, and the as-found filters equal to Table 30 — `CONFIRMED` (found 2026-11-13, EF-225, EF-226, EF-227)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-225: filt0 at timing tap T = 1..7 with N = 2, 3, 5 or 8 flip-flops delays its lane against an unfiltered lane by (N − 1)·2^T + 2 + D clocks, D in 0..2^T − 1 set by the CT phase at which the edge arrives, the same for the four lengths and for rising and falling edges; the delay filled the range (N − 1)·2^T + 2 .. N·2^T + 1 exactly at taps 1..4 (every phase) and stayed inside it at taps 5..7 (11 phases); the phase offset is **not one constant across taps** (`INCONSISTENT ACROSS TAPS`, so the per-tap offsets are rig-frame values and are not served). EF-095's 37 at tap 3 with 5 flip-flops is one of the eight values 34..41 (this run's construction T read 41). EF-226: filt1, filt2 and filt3 delay exactly as filt0 at tap 0 (N + 1 clocks, 8 of 8 cells each) and at tap 3 (cell for cell, 32 of 32 each); `WRPIN` `%FFF = %1rr` reads filter r; the HUBSET words `$4000_0080/_0100/_0180 + Length<<5 + Tap` set filt1..3. EF-227: at program start after a RAM load the four filters delayed a captured lane exactly as the Table 30 settings set explicitly (19 of 19 cells, equal edge for edge). Not tested or no verdict: taps above 7 (raw lags at taps 10, 14, 19, 22 have no model verdict and are not served), filt1..3 at taps other than 0 and 3, phases other than 11 at taps 5..7, the B input, pulse rejection, whether the loader or a reset set the defaults.
Class search `grep -rnE "37 clocks|lag(s)? (by )?(3|37)|filter_delay|low-pass time|filt[0-3]" deliverables/ai/P2 --include=*.yaml` (every hit opened; the `P_FILT1_AB` modifier lists and the `%FFF`/HUBSET tables are other subjects): the delay statements, 2 locations in 2 files. `architecture/smart_pins.yaml:235` ("filt0 with 5 flipflops at tap 3 (every 8th clock) lags by 37 clocks. Not documented: the lag for filt1, filt2 and filt3, for any other tap, and as a general rule."; source `:236` EF-095 "filt0 only"); `architecture/streamer/pin-capture.yaml:187` ("With 5 flipflops at tap 3 (every 8th clock) the delay is 37 clocks."; the block `:183-188`, source EF-095, and the scope `:172` "one stimulus pin with one transition every 64 clocks ... monitor pins routed with A = relative -1 and A = relative -2", which describes EF-095's construction only). Wording caution, not a defect: `smart_pins.yaml:229-233` serves Table 30's low-pass times (N·2^T clocks, e.g. filt1 600 ns = 96 clocks), a different quantity from the measured capture delay band (filt1 at its default: 66..97 clocks, 69..96 seen over 11 phases); a served delay line must not read the low-pass time as the delay.
**Proposed correction:** both lines replace "lags by 37 clocks" with: at tap 3 with 5 flip-flops the lag is 34..41 clocks depending on the CT phase of the edge (EF-225; EF-095's 37 is one of them); add that filt1, filt2 and filt3 lag as filt0 does at tap 0 and at tap 3 (EF-226), that at taps 1..7 the lag is (N − 1)·2^T + 2 up to N·2^T + 1 clocks, the value set by the edge's CT phase, rising and falling alike, and that the filters found at program start after a RAM load behave as the Table 30 words set explicitly (EF-227) (superseded by the revised correction below); widen `pin-capture.yaml:172` for the new constructions; sources add EF-225 .. EF-227. The post-hoc phase formula and the e values are not served.
**Visit-4 update (2026-11-13):** EF-244 .. EF-247 (P-N, Visit 4, `debug_261113-154722`) settle what this finding held. EF-244: filt0 at taps 1..7 delays a captured lane by (N − 1)·2^T + ((2^(T−1) − c − ψ) mod 2^T) + 2 clocks with one c = 4 for all seven taps, where ψ = g mod 2^T and g is the value a GETCT executed in cog RAM returns directly after the DRVH or DRVL that makes the edge; the band (N − 1)·2^T + 2 .. N·2^T + 1 was filled at lengths 2 and 8 at every phase. EF-245: the same model, with c not refitted, fits filt0 at taps 8..22 to within one sample (taps 8, 9, 11, 12, 13, 15..18, 20, 21 at 2 flip-flops; 10, 14, 19, 22 at 2, 3, 5, 8). EF-246: filt1, filt2 and filt3 equal filt0 at taps 1, 2, 4..7 and 10, 14, 19, 22. EF-247: the rig's frame (the GETCT reads the WAITCT1 target + 6, after DRVL as after DRVH). EF-225 and EF-226 are extended, not superseded, and stay frozen. **Revised proposed correction:** both lines replace "lags by 37 clocks" with the measured band: at timing tap T (1..7 exactly, 8..22 to within one sample) N flip-flops delay a captured lane by (N − 1)·2^T + 2 up to N·2^T + 1 clocks, the value set by the edge's phase (34..41 at tap 3 with 5 flip-flops; EF-095's 37 is one of them), rising and falling edges alike, and filt1, filt2 and filt3 delay as filt0 does at the taps tested (1, 2, 4..7, 10, 14, 19, 22, and 0 and 3 from EF-226). A served formula must carry ψ's definition (g mod 2^T, a cog-RAM GETCT directly after the DRVH / DRVL; c = 4, which is 10 in the frame of the WAITCT1 target) or the lines serve only the band, because the phase of an edge the cog did not time is not known. No "Not documented" list is kept; the Silicon Doc's mechanism covers the rest: "N flip-flops sample the pin at the chosen tap, any of CT bits 0..31, and all must agree before the output changes, so a level must persist for N samples to pass" (SD:2780); both A and B are filtered (SD:3762); filt1 at its Table 30 setting behaves as set explicitly (EF-382). For an edge the cog did not time, serve the band, labelled as measured on edges a cog made. The Table 30 low-pass time is a different quantity and is not served as the delay. The mechanism of the P/2 term is not claimed. The sentence above that the per-tap offsets "are rig-frame values and are not served" no longer holds as written: the cross-tap rule is measured, but only in the frame stated. Sources add EF-244 .. EF-247. Code-difference test: met. An agent aligning a filtered lane to an unfiltered one would use "37 clocks" now; with the correction it uses the band, and for edges it times itself the formula.
**Re-run update (2026-12-16):** the rigs behind EF-225 .. EF-227 and EF-244 .. EF-247 and EF-095 ran on pins this board does not break out (P32 and above), so those entries are superseded (EF-247 in part: its clause 2 only; its clause 1, δ = 6, stands) and this finding rests on the re-runs on P4–P7: EF-270 (filt0 at taps 1..7, the model at c = 4, including N = 3 and 5 at taps 5 to 7), EF-271 (filt1..3 at tap 0 and tap 3), EF-272 (the model reproduced), EF-273 (taps 8..22), EF-274 (filt1..3 equal filt0 at taps 1, 2, 4..7 and 10, 14, 19, 22), EF-275 (rig frames), EF-382 (the as-found filters equal the Table 30 words after a power-cycle, Form A), and EF-267 (restating EF-095 for INA, base P16, group `%010`). The proposed correction keeps its content on the new ids. `pin-capture.yaml:172` (scope) widens to "also base P16, group `%010`". The CTLT3 control read 41, 35, 37 and 35 across EF-225, EF-244, re-run C and re-run 4: add the re-run values 35 and 37 to the 34..41 band (all four lie in it).

### F-703 — the streamer pin-selection page says the offset order in the wrap-around groups is "not documented" and gives offsets "from the lowest pin"; the capture page says lane N is pin base + N only in the 4-, 8- and 16-pin modes; EF-228 measures the 32-pin wrap groups and the 1-pin offsets — `CONFIRMED` (found 2026-11-13, EF-228)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-228: in a 32-pin streamer capture at 1:16, lane n reads pin (8·%ppp + n) mod 64 at every lane that holds a driven pin: `%101` puts P40..P47 in lanes 0..7 and P0..P7 in lanes 24..31, `%110` puts P0..P7 in lanes 16..23, `%111` puts P0..P7 in lanes 8..15, and the low-pin-first order (lane 0 upward) is refuted. A 1-pin `%pppa` capture at `%101` read P(40 + offset), equal to 32-pin lane k at 8 offsets (these offsets reach P40..P47, below 64, so they do not exercise the wrap: the wrap is measured in the 32-pin captures); at `%110` and `%111` the 1-pin offsets 0..7 do not read P0..P7. Not tested: which pin a lane holds that is none of the 24 driven ones (P8..P31, P48..P63), including base + offset for `%110` and `%111` (P48 + k, P56 + k): any undriven pin reads the same; 2-, 4-, 8-, 16-pin modes at the wrap groups; the `%a` bit; rates other than 1:16.
Class search `grep -rnE "lane N is pin base|lowest pin of the groups|offset order within the wrap|Wrap-around" deliverables/ai/P2 --include=*.yaml` plus the second reader's `:176` (every hit opened): 5 locations in 2 files. `architecture/streamer/pin-selection.yaml:96-98` ("Offsets are from the lowest pin of the groups %000..%100 in pin_groups.groups. Not documented: the offset order within the wrap-around groups %101..%111."); `:54-64` (the wrap-around rows `%101` "7..0, 63..40", `%110`, `%111`, each described "Wrap-around (32 pins)"); `architecture/streamer/pin-capture.yaml:101` (`lane_order`: "In the 4-, 8- and 16-pin modes, lane N is pin base + N.") and `:176` (`streamer_capture_into_hub_ram`, the same "(lane N is pin base + N" in the same three modes). Line `pin-capture.yaml:191` (`sustained_sample_rate_32_pin`, "Not documented") is unaffected: N4 ran at 1:16.
**Proposed correction:** `pin-selection.yaml:96-98` says an offset k in the 1-pin form reads pin **8·%ppp + k** (measured for `%000`, `%100`, `%101`) — **not** "from the lowest pin", which for `%101` (whose listed pins "7..0, 63..40" have P0 as the lowest) would serve a wrong statement; that a 1-pin `%101` offset does not reach the wrap; that `%110` and `%111` offsets 0..7 are not P0..P7 (EF-228) but, by the Silicon Doc's rule (`%ppp` selects the group in 8-pin steps and the lower `%p` bits resolve the pin, SD:1443, :1454), P48 + k and P56 + k, served as Parallax's rule. `:54-64` can carry the measured lane order (the three rows above, lane n = P((8·%ppp + n) mod 64) wherever a driven pin was). `pin-capture.yaml:101` and `:176` add the 32-pin mode at 1:16 (the driven-pin lanes; mod 64 in the wrap groups); sources add EF-228.
**Narrowing update (2026-12-16, EF-228 narrowed, no re-run):** EF-228 stands for the P0..P7 lanes only (`%101` lanes 24..31, `%110` lanes 16..23, `%111` lanes 8..15, and the `%110` / `%111` 1-pin negatives at offsets 0..7). Not bench-verified: `%101` P40..P47 in lanes 0..7 and the 1-pin `%101` offset k = P(40 + k) clause (the upper port is trusted hardware). The proposed correction keeps the P0..P7 lanes only; the `%101` lanes 0..7 and the 1-pin `%101` P(40 + offset) clause are dropped or marked "not bench-verified (upper port)". EF-267 and EF-268 re-establish the 2-, 4- and 16-pin capture bases on P16..P31 only.

### F-704 — the `%10101` page says "Not documented: whether Z can be less than X when the first period starts after the measurement begins"; EF-229 measures that it can — `CONFIRMED` (found 2026-11-13, EF-229)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-229: in `%10101` with Y = %00 (A and B on one pin), X counts clocks from the start of the measurement and Z holds only the time inside periods, so a first measurement whose first period starts late is shorter than X: with X = 1100 and a 256-clock source whose first rise came about 130, 738 and 3138 clocks after DIRH, Z read 1024, 512 and 256 (the pre-registered ceil((X − s)/T)·T for s < X; one whole period for s > X, the 3138 case: X had elapsed with no period begun and the measurement completed after exactly one period); the measurements after the first read 1280 = ceil(X/T)·T. With Y = %01 Z was below X in every measurement (the early-source arm read 640); with `%10` and `%11` only in the late-start first measurement (characterization, no model pre-registered). Not tested: a first rise before s = 76 (here Z would read at least X; not run), other X or T, a source with a duty other than 50 %, X near T, a restart on the RDPIN acknowledge (measurements 2 to 4 are consistent with SD:4244's new measurement beginning at completion; not pre-registered).
Class search `grep -rniE "Z can be less|Z (is|are) (always )?(at least|>=) X|window length is at least|minimum number of clock cycles|first period starts after|time accumulated within" deliverables/ai/P2 --include=*.yaml` (every hit opened): `architecture/smart-pins/smart-pin-10101-count-ticks-in-x-clocks.yaml:41` ("Not documented: whether Z can be less than X when the first period starts after the measurement begins") and `:45` ("Raised when the measurement completes (X clocks elapsed and the period in progress completed)"); scope wording that is not contradicted: `:6`, `:10-13`, `:24` ("Window length is at least X clock cycles, extending to complete the in-progress period"), `:32`. Not in this class: the same sentences in `smart-pin-10110-count-highs-in-x-clocks.yaml:10,:24,:33,:117` and `smart-pin-10111-count-periods-in-x-clocks.yaml:10,:32` (other modes, not measured).
**Proposed correction:** `:41` replaces "Not documented" with the measured statement above (Y = %00, X = 1100, T = 256: Z = ceil((X − s)/T)·T for a first rise s after DIRH with s < X; one period when s > X; later measurements back to back; Y = %01 below X in every measurement); `:45` adds that when X elapses with no period in progress the measurement ends with the next complete period (the 3138 case). It changes code: a ratio or frequency computed from Z and X must not assume Z ≥ X, and the first measurement after DIRH can be discarded.

### F-705 — the `%11010` page says "Not documented: the contents of Z bits above the 8-bit sample"; EF-230 measures them zero for PASM2 `RQPIN`/`RDPIN` — `CONFIRMED` (found 2026-11-13, EF-230)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-230: in `%11010` (ADC scope), PASM2 `RQPIN` and `RDPIN` returned Z with bits 31..8 zero in every read of ten configurations (digital, GIO, VIO, 1x at both rails, no input mode, undriven; samples 0..255 with means 0, 45, 46, 214, 215, 255), 3 repeats, one `RQPIN`, 64 further `RQPIN WC` and one `RDPIN WC` per run: only the 8-bit sample. The Spin2 methods return C in bit 31 (served `:134`), so "bits 31..8 zero" is false for a Spin2 reader and the served `& $FF` mask stays right. Not tested: a triggered state (no arm triggered, constant inputs), the 45- and 28-tap filters, GETSCP and the scope pipe, other trigger values, Z read while the sample changes quickly.
Class search `grep -rnE "above the 8-bit sample|bits above" deliverables/ai/P2 --include=*.yaml`: 1 location, opened: `architecture/smart-pins/smart-pin-11010-adc-scope-trigger.yaml:134` ("Not documented: the contents of Z bits above the 8-bit sample"). Not in this class: `op_BMASK.yaml:50`, `signx.yaml:39` (other subjects).
**Proposed correction:** `:134` replaces "Not documented" with: in PASM2, `RQPIN`/`RDPIN` returned only the 8-bit sample in Z[7:0] with bits 31..8 zero in every read tested (EF-230); the Spin2 methods put C in bit 31 and the `$FF` mask stays.

### F-706 — the `%11010` page says "Not documented: whether the scope mode needs the ADC input mode set separately"; EF-231 measures that without one the samples follow the pin's logic level — `CONFIRMED` (found 2026-11-13, EF-231)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-231: with no ADC input mode in the WRPIN word (M[12:10] = %000) the scope samples follow the pin's logic level, not the ADC: a pad held high or low by the pin's own output read 255 and 0, as the digital references did; with `P_ADC_1X` the same pad levels read 215 and 46, within 1 of the VIO and GIO references (214 and 45); an undriven pad read its pre-charge level (255 or 0) within about 44 µs of release. Only two M settings were compared (none and 1x, with GIO and VIO as references), so the finding does not say that 1x is the only working mode. Not tested: ADC input modes other than 1x, GIO and VIO (3x..100x, FB modes), an analogue level between the rails, other filters, other pins or groups.
Class search (the F-705 search plus `grep -rnE "scope mode needs|needs the ADC input mode|required_pin_config" deliverables/ai/P2 --include=*.yaml`): `architecture/smart-pins/smart-pin-11010-adc-scope-trigger.yaml:135` ("Not documented: whether the scope mode needs the ADC input mode set separately.") and `:127` (`required_pin_config`: "P_ADC_1X (M[12:10] = %100); mode word %100011_0000000_00_11010_0", which the measurement supports for 1x), `:54` (the Spin2 example comment on `P_ADC_1X`).
**Proposed correction:** `:135` replaces "Not documented" with: an ADC input mode is needed for the ADC to be sampled; without one the mode filters the pin's logic level (tested: none against `P_ADC_1X`; EF-231); `:127` can cite EF-231 for 1x.

### F-707 — the `%00111` pages say "Not documented: whether a phase written with WXPIN during reset is kept"; EF-232 measures that it is — `CONFIRMED` (found 2026-11-13, EF-232)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-232: in NCO duty `%00111`, as in NCO frequency `%00110`, a phase written with WXPIN in X[31:16] while DIR is low is in force after DIRH: with base period 100, Y = 2^28 and phase `$C000`, the first IN came 416 clocks after the Y write whether the phase was written in reset (50 clocks into reset, 50 before DIRH) or after DIRH, against 1,616 with no phase, and the pad agreed (3 repeats, identical). For `%00110` it agrees with SD:4006 ("even during reset"). The run does not separate SD:4014 ("Z[15:0] set to zero") from the hardware manual's "Z set to zero" during reset, and it does not show Z's value while DIR is low. Not tested: other phases, base periods or Y, WXPIN before reset is entered, a write other than 50 clocks into reset and 50 before DIRH, a WRPIN while DIR is high.
Class search `grep -rniE "phase written (with|by) WXPIN|phase.{0,40}(during|in) reset|WXPIN during reset|even during reset" deliverables/ai/P2 --include=*.yaml` (every hit opened): the statements about `%00111`, 3 locations in 3 files: `architecture/smart-pins/smart-pin-00111-nco-duty.yaml:26`, `architecture/smart_pins.yaml:476` and `language/spin2/methods/wxpin.yaml:147` ("Not documented: whether a phase written during reset is kept"). The `%00110` statements `wxpin.yaml:146`, `smart_pins.yaml:475`, `smart-pin-00110-nco-frequency.yaml:26,:45,:167` agree and stay (the documents' Z-in-reset conflict at `smart_pins.yaml:475` and `00110:45` is not separated by this run).
**Proposed correction:** the three lines replace "Not documented" with: a phase written with WXPIN in X[31:16] while DIR is low is in force after DIRH in `%00111`, as in `%00110` (EF-232; base period 100, Y = 2^28, phase `$C000`).

### F-708 — the `%11100` page and the SPI guide say "Not documented: transmit behavior when the B input is this pin's own read state" and serve a selector-less example; EF-233 measures one shift and a stop — `CONFIRMED` (found 2026-11-13, EF-233)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-233: synchronous serial transmit `%11100 | P_OE` with no B selector (B = the pin's own read state), primed in reset with the 8-bit word `$A5` (continuous mode, W2 `$3C` written after DIRH), shifted once and then stopped: the pad went to bit 0 (1) at release, that rise on its own pad shifted out bit 1 (0), and nothing moved in the next ~37k clocks (2,048 samples about 18 clocks apart); no IN; 3 of 3 repeats. Controls: with `P_PLUS1_B` and 16 clock edges the same pin sent 9 pad transitions (`$A5` then `$3C`), and with the clock pin selected but no clock the pad held W1's LSB with 0 transitions, so neither the release nor the W2 write shifts by itself. Not tested: a 1-bit word (X[4:0] = 0, which completes on one shift), words with bit 0 = 0 or bit 1 = 1, start-stop, `P_INVERT_B`, a window beyond ~37k clocks. The narrower wording is the second reader's: "it does not transmit a word" is not claimed.
Class search `grep -rniE "own read state|P_LOCAL_B|pin's own read state" deliverables/ai/P2 --include=*.yaml` (every hit opened): the transmit statements, 4 locations in 2 files: `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml:26` ("Not documented: transmit behavior when the B input is this pin's own read state."); `architecture/smart-pins/spi-implementation-guide.yaml:23-24` (`b_input_selection`, the same), `:30-34` (`default_example`: `mode := P_SYNC_TX | P_OE` under "B input is the pin's own read state", no X set) and `:42-43` (`explanation`, "Not documented: the behavior of the synchronous serial modes in that case"). Not in this class: `smart-pin-11100-...:172` (a source line), `smart-pin-10011-...:80` (`P_LOCAL_B` for A and B in a timing mode), the symbol-table entries.
**Proposed correction:** `11100:26`, `spi-implementation-guide.yaml:23-24` and `:42-43` replace "Not documented" with: primed with an 8-bit word in continuous mode, the configuration shifted one bit on its own release rise and stopped (EF-233), and a clock on another pin does not reach its B input; `:30-34` keeps the snippet as the contrast, annotated that this configuration does not take the clock and sent no further bit in the tested case, with `selector_example` (`P_PLUS1_B`) the working form. It changes code: an agent copying the selector-less example would send one bit and stop.

### F-709 — the `%11101` page says "Not documented: receive behavior when the B input is this pin's own read state"; EF-234 measures it for a pin whose own output moves its pad — `CONFIRMED` (a narrow fill: the undriven own pad, the case the SPI guide's selector-less MISO would reach, is not observable and grounds nothing) (found 2026-11-13, EF-234)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-234: synchronous serial receive `%11101` with no B selector is clocked by the pin's own read state when the pin's own output moves its pad: with `P_OE` and OUT pulsed 8 times (20 clocks per phase) it received the 8 bits on its A input (`$A5` from P5) with IN; with A also its own pad it received `$00` sampling before the edge (X[5] = 0) and `$FF` at the edge (X[5] = 1), as SD:4671 and :4673 say. With the own pad undriven (no `P_OE`) no B edge reached the pin and IN stayed 0 (`NOT OBSERVABLE`, pre-registered): **no claim is made for that case**. IN does not carry over between runs while Z does (EF-234 controls). Not tested: other word lengths or patterns, `P_INVERT_B`, faster own-pad clocking.
Class search: the F-708 search, receive hits: `architecture/smart-pins/smart-pin-11101-sync-serial-receive.yaml:26` ("Not documented: receive behavior when the B input is this pin's own read state.") and `:18` (the default B input), and the shared `spi-implementation-guide.yaml:23-24`, `:42-43`. The guide's MISO examples (`:91`, `:180`) carry `P_MINUS1_B` and are not selector-less.
**Proposed correction:** `11101:26` replaces "Not documented" with the measured case only: with the pin driven (`P_OE`) and its own OUT pulsed, the own read state clocks the receiver (EF-234), with the usual form beside it: "name the clock pin with a B selector (`P_MINUS1_B`, `P_PLUS1_B`, …)". Nothing is served for an undriven own pad. This is the least code-relevant finding of the batch (no agent sets out to clock a receiver from its own output); it is filed because the second reader ruled the record accepted and the served line is a "Not documented" a measurement answers for the driven case.

### F-710 — the `%00110` page says "Not documented: a stated output-frequency formula"; EF-235 measures the mean period X·2^32/Y clocks — `CONFIRMED` (found 2026-11-13, EF-235)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-235: the NCO frequency `%00110` mean output period is X·2^32/Y clocks: over N rise-to-rise periods, measured by `%10011` on the neighbouring pin, the time equalled floor(N·X·2^32/Y) clocks exactly in 31 of 31 cells (X = 1, 2, 3, 10, 100, 1000; Y from `$0001_0000` to `$7FFF_FFFF`; periods 8 to 655,360 clocks; 3 repeats); the X + 1 and doubled-Y models fit no cell with X ≥ 2. Only totals over N periods were measured, not single periods. Every Y run has 2^32/Y within 2.8·10^-8 (relative) of an integer (`$0123_4567`; the others within 10^-9), so a Y whose single periods alternate between two lengths was not exercised. Not tested: Y above `$7FFF_FFFF`, periods below 8 clocks, X = 0 or X above 1000, a nonzero phase. The header's grid rule would keep 36 cells; the 31 in the arm table were run.
Class search `grep -rniE "output-frequency formula|output frequency formula|frequency formula|FRAC _clkfreq" deliverables/ai/P2 --include=*.yaml`: 3 hit lines in 1 file, opened: `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml:20` and `:164` ("Not documented: a stated output-frequency formula") and `:70-72` (the `calc_nco_value` example, `y_value := (freq_hz * x_div) FRAC _clkfreq`, which is the same relation and is correct).
**Proposed correction:** `:20` and `:164` replace "Not documented" with: the mean output period is X·2^32/Y clocks, so the frequency is clkfreq·Y/(X·2^32) (EF-235, within the coverage above: integer-ratio Y values, totals over N periods), and say Parallax's documents state no formula; the `calc_nco_value` example is unchanged and can cite the measurement.

### F-711 — the USB page serves SD:4623's "EOP SE0 > 2 bit periods" as the threshold of error bit [6]; EF-236 measures that 4 bit periods set it and 3 do not, as the hardware manual says — `CONFIRMED` (found 2026-11-13, EF-236)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-236: on a USB host pair's own receiver, error bit [6] was set by an end-of-packet SE0 of 4, 5 or 8 bit periods and not by one of 1, 2 or 3, after a state-written SOP and byte `$A5`, at baud 3932 (WXPIN `$CF5C`) and at baud 491 (`$81EB`), 3 repeats per cell, 36 runs; the unstuff control (K×8) set [6] 3 of 3 per speed; the hardware packet `$A5 $5A $3C $C3` with its automatic ~2-bit EOP left [6] clear. The documents conflict: `silicon-doc-text.txt:4623` "EOP SE0 > 2 bit periods", `p2-hardware-manual-text.txt:1507` "EOP SE0 > 3 bits"; the chip matched the hardware manual. Not tested: an SE0 between 3 and 4 bit periods (states are whole bits), device mode, other bauds, a line driven by another device, the SE1 cause, what clears [6], the pad-to-status latency. The time at which [6] was first seen (about 3.3 to 4.0 bit periods after the SE0 began on the pads; once at the first J sample) and its persistence are printed, not judged, and are not served.
Class search `grep -rnE "EOP SE0|7\+ bits|SE1|steady state|bit-unstuff|bit periods of (no change|J or K)|\[6\] error" deliverables/ai/P2 --include=*.yaml` (the SETSE1..4, `EVENT_SE` and `JSE`/`WAITSE` event-flag hits are another subject and were set aside; the page's own hits opened): 2 locations in 1 file: `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:77` ("[6] error — cleared on SOP, set on bit-unstuff error or EOP SE0 > 2 bit periods or SE1", SD's threshold, contradicted) and `:84` (`status_word_variant`, whose "[6] error set on ... EOP SE0 > 3 bits" agrees; the whole line is dealt with in F-712).
**Proposed correction:** `:77` serves the measured rule: [6] is set by an EOP SE0 of more than 3 bit periods (4 set it, 3 do not), as the hardware manual says; scope: host, own receiver, both bauds tested; the conflict between the two documents stays in the repository and is not served (§1.7.1). It changes code: it decides whether a host treats a 3-bit SE0 as an error.

### F-712 — the USB page serves [3] "SE1 in" and "set on 7+ bits of K / J" for the status bits; EF-237 measures [2], [1] and [0] following the line within 2 bit periods and [3] as a steady-state bit — `CONFIRMED` (found 2026-11-13, EF-237)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-237: on a USB host pair's own receiver, [2], [1] and [0] (SE0, K, J) were each set within 2 bit periods of their state reaching the pads, for holds of 1, 2, 6, 7, 8 and 12 bit periods (FS 6..12 clocks, LS 52..78 clocks), 108 runs; [3] was set again 7.4 to 7.9 bit periods after the last line change on J, K and SE0 alike (inside holds of 8 and 12 bit periods, not inside 1..7) with no SE1 driven. It agrees with SD:4626-4629 and HM:1511 ([2]); it contradicts HM:1512-1513 ("set on 7+ bits of K / J") and HM:1510 as a description of what sets [3] on a J, K or SE0 line. Not tested: SE1 (cut by the need screen), holds of 3..5 and 9..11 bits, device mode, whether a bit sets "at once" or "after 1 bit" (the class is "within 2 bits"), the pad-to-status latency. The clear times are printed, not judged.
Class search (the F-711 search plus the `7 bit periods`, `7+ bits`, `steady state`, `SE1 in` lines; every hit opened): `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:80-83` (SD's [3]..[0]: agree with EF-237, no change needed) and `:84` (`status_word_variant`: "[3] SE1 in (illegal), cleared on !SE1, set on 1+ bits of SE1; ... [1] K in (RESUME), cleared on !K, set on 7+ bits of K; [0] J in (IDLE), cleared on !J, set on 7+ bits of J", with the agreeing [6] and [2] clauses); `:70` (`packet_complete`: "wait for bit 2 (SE0 in)", consistent). Nothing else in `deliverables/ai/P2` states these bits.
**Proposed correction:** "mark contradicted by EF-237" is not a served form (the conflict stays in the repository, §1.7.1). The settled facts are served in `:77-:83`, where [3] reads "set on 7 bit periods of no change on J, K or SE0" so that code does not use [3] as an SE1 detector, and `status_word_variant` (`:84`) is removed whole: its agreeing clauses duplicate `:78-81` and its contradicted ones are wrong. That [3] also flags SE1 is not tested and is not served.

### F-713 — the USB page serves two start procedures as unreconciled ("Parallax's documents also give the configuration as a WRPIN on each pin"); EF-238 measures the same start from both — `CONFIRMED` (found 2026-11-13, EF-238; the remedy is the second reader's, the arbiter's call)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-238: starting a full-speed USB host pair with one `WRPIN #%1_11011_0` whose pin operand covers both pins, or with one `WRPIN` per pin in either order, gave the same start in all 15 compared fields, 3 of 3 repeats per arm; with the upper pin's `WRPIN` left at 0 the upper pin's IN never rose, the rig's SYNC failed in 3 of 3 and no packet was written or received (the rig sends nothing after a SYNC FAIL, so this describes the rig, not the pair). The documents conflict: SD:4579, :4593 (one WRPIN) against HM:1488, :1493 (WRPIN per pin); both procedures hold. Not tested: low speed, other pairs, device mode, per-pin WRPINs with different D data, the WRPIN after the WXPIN, a WRPIN on a running pair, any gap or other instruction between the two per-pin WRPINs (they were consecutive), the pair's first start since power-up.
Class search `grep -rnE "WRPIN #%1_11011_0|bothpins|configure them both|on each pin|WRPIN on each" deliverables/ai/P2 --include=*.yaml` (7 hit lines in 1 file, every one opened): the configuration statements, 2 locations: `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:43` (`start_sequence`: "configure them both using WRPIN #%1_11011_0,bothpins (one WRPIN covering both pins) ... Parallax's documents also give the configuration as a WRPIN on each pin.") and `:193` ("Both pins are configured with one WRPIN #%1_11011_0,bothpins"). Not in this class: `:44`, `:68`, `:88`, `:194` (the WYPIN `bothpins` byte writes); the examples `:112`, `:137` (found by a `P_USB_PAIR` search: one `wrpin ##P_USB_PAIR | P_OE` on both pins) agree.
**Proposed correction (the second reader's, by the code-difference test; the arbiter's call):** remove the sentence "Parallax's documents also give the configuration as a WRPIN on each pin" from `:43`, since the code is right either way, rather than serve a new "both work" sentence; `:193` already states the one-WRPIN form and needs no change.
**Arbiter's ruling (2026-11-13):** remove. Both forms produce the same start (EF-238), so the clause changes no code an agent writes, and the doctrine serves only what does; a "both work" sentence is not added.

### F-714 — the USB page says "Not documented: the effect of D[14] alone" and leaves D[14]'s effect on the line to inference; EF-239 and EF-240 measure D[14] alone exchanging the driven J and K levels — `CONFIRMED` (found 2026-11-13, EF-239, EF-240; the rate clause at `:55` waits for the re-run)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-239: with the baud field fixed, WXPIN D[14] alone exchanges the DP and DM levels of a driven J and K on a USB host pair: at baud 3932 and at 491 a driven J read DP high, DM low (`%10`) with D[14] = 1 and DP low, DM high (`%01`) with D[14] = 0, a driven K the opposite, SE0 `%00` in both; the host IDLE after the automatic EOP read `%00` with either D[14]; a second observer (the pads through jumpers, Visit 3) and the routed monitors (Visit 2) agreed on every transmit, IDLE and known-word line. The pair's own receiver calls its own driven J "J" whatever D[14], so D[14] is not visible in a self-sensing pair's status (EF-102). EF-240: a USB sniffer pair (`WRPIN %0_11011_0`, TT `%00`, host, the driver's baud) classifies J and K by its own WXPIN D[14]: D[14] = 1 reads the DP-high code as J, D[14] = 0 the DM-high code, for every driver word, both bauds, SE0 `%100`; the line's pad code in those runs is the PAD arm's for the same driver word (separate runs of the same feeder code). Not tested: device mode, a device's view, other bauds, D[14] changed on a running pair, analogue levels, the bit time, how the host IDLE level is produced (the 15k pull-downs are not measured). The bit time with D[14] alone (record (f)) is **held** (rig defect, five NO READING; D[14] = 0 at baud 3932 was read in neither program), so no rate clause is served from this run. That a sniffer decoded the packet only with the driver's D[14] is printed per cell, not a verdict, and is not served.
Class search `grep -rnE "D\[14\]|D_14|full-speed \(12|low-speed \(1\.5|WXPIN D\[14\]|P_USB_PAIR" deliverables/ai/P2 --include=*.yaml` (the `getbrk.yaml:41` and `mergew.yaml:12` D[14] bits and the symbol table are other subjects): `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:40-41` ("Not documented: the effect of D[14] alone. Tested in host mode, one pair, nothing attached; the words changed D[14] and the baud together."), `:55` (`D_14`: "1 = full-speed (12 Mbps), 0 = low-speed (1.5 Mbps)"), `:32` (`speed_idle_levels`: "the IDLE state is DM low and DP high" at D[14] = 1, the exact opposite at 0), `:30` (`wxpin_data`, Parallax's text), `:19` (`caveat`), `:195` ("Full-speed and low-speed signalling are selected by WXPIN D[14]", supported, no change).
**Proposed correction:** `:40-41` is filled from EF-239 and EF-240: D[14] alone exchanges the driven J and K levels at both bauds, the host IDLE read `%00` for either, and a receiver's J/K classification follows its own D[14] (the sniffer decode is not served). `:55` can say "1 = full-speed signalling (J = DP high, DM low), 0 = low-speed signalling (J = DM high, DP low)"; the rate clause ("the rate is D[13:0]") waits for the fixed bit-time re-run. `:32` is wording only: it calls the J level the "IDLE state", and the host IDLE with nothing attached read `%00` (the J level it states agrees); `:13` is unchanged (F-715).
**Visit-4 update (2026-11-13):** EF-248 (Visit 4, loads 3 and 4, two observers) measures the bit time with D[14] alone: the hardware SOP + `$A5 $5A` ran at the baud field's bit time (165..167 tenths of a clock at baud 3932, 1332..1343 at 491, within 3 %; BAUD FIELD in 8 of 8 word-observer cells) for D[14] = 1 and 0. EF-251 judges the decode that EF-240 printed: a sniffer decoded the driver's packet only with its own D[14] equal to the driver's (single observer, load 4). **Revised proposed correction:** `:55` (the rate clause that waited for this re-run) says D[14] selects full-speed or low-speed signalling (which pad is high at J, EF-239) and that the rate is D[13:0] only (EF-248; `silicon-doc-text.txt:4587`); the "(12 Mbps)" and "(1.5 Mbps)" name the two modes with their USB speeds and can be misread as a rate D[14] sets. The served line is a naming that can be misread, not a contradicted claim (the second reader's ruling). Code-difference test: met. Code that sets D[14] for a speed and the baud field for a different one is wrong in polarity only, not in rate, and an agent reading `:55` alone cannot tell. `:40-41` ("Not documented: the effect of D[14] alone ... the words changed D[14] and the baud together") can now be filled from EF-239, EF-240 and EF-248, and the sniffer-decode sentence from EF-251 (scope: single observer, jumpers P0→P2 and P1→P3, matched D[14] decoded 3 of 3 and mismatched 0 of 3 for four words at two bauds). The sentence above that the sniffer decode "is not served" no longer holds for EF-251's scope. Sources add EF-248 and EF-251.

### F-715 — the USB page serves EF-102's printed-not-judged observation of the upper pin's IN as served fact; no pre-registered verdict stands behind it, and EF-239's new record-B count cannot ground it either — `CONFIRMED` (found 2026-11-13, the P-G second read; the remedy is the arbiter's call, §1.8 B)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
The P-G second read rules that a printed-not-judged count grounds no served text (§1.5.2 rules 3 and 6, §1.5.3, §1.7.1): the Visit-2 record-B count (the DP IN high 4,000 clocks after the first J written after DIRH in 177 of 177 runs, low in the 3 LOWER runs; record A, DP IN low 20,000 clocks after DIRH, 180 of 180) was added as a PACING diagnostic with no pre-registered reading, so it is not an accepted result and no served line may rest on it. The same rule reaches the served words that already rest on EF-102's *Observed, printed, not judged* clause.
Class search `grep -rnE "upper_pin_in_after_dirh|IN was not high|not risen within|within 8 clocks|10,000 clocks" deliverables/ai/P2/architecture/smart-pins/smart-pin-11011-usb-host-device.yaml`, (4 hit lines in 1 file, every one opened, and `grep -rnE "not risen within|upper pin.s IN" deliverables/ai/P2` finds nothing outside the page): `:45` (`upper_pin_in_after_dirh`: "In every fresh start tried, the upper pin's IN was not high in the 10,000 clocks that began 20,000 clocks after DIRH; after a packet it was high within 8 clocks. ... Not documented: whether the upper pin's IN rises after a J written first after DIRH ...") and `:13` (the EF-102 source note, whose parenthesis serves "the upper pin's IN after a fresh DIRH: not risen within 10,000 clocks in 70 of 75 arms, risen in 8 clocks in the 5 arms after a packet"); `:44` and `:68` point to it and state the Parallax rule and the rig's fixed deadlines; they are not affected.
**Proposed correction (the arbiter's call, §1.8 B):** the first sentence of `:45` and the corresponding parenthesis at `:13` are removed, or marked as an observation without a verdict, until a pre-registered "DP IN after the first J written after DIRH: RISES / DOES NOT RISE" reading exists (the V2 rig has record A as its negative control; the second reader suggests adding one timing point and a SOP-first alternative at no extra run cost). The "Not documented: whether the upper pin's IN rises after a J written first after DIRH" stays.
**Arbiter's ruling (2026-11-13):** remove, not mark. Served text rests only on accepted, pre-registered results (§1.7.1); an observation without a verdict is not one, and serving it marked would still put it in front of an agent as guidance. The pre-registered reading is part of the Visit-4 P-G re-run («#483»).
**Visit-4 update (2026-11-13):** the pre-registered reading the ruling waited for now exists. EF-249 (Visit 4, load 3, `debug_261113-155646`): the upper pin's IN was low 20,000 clocks after DIRH and did not rise in the next 4,000 clocks with nothing written (24 of 24); the first J written after DIRH, without waiting for IN, was output and raised IN 12..18 clocks (baud 3932) or 22..106 clocks (491) later, still high 4,064 clocks after the write (18 of 18). EF-250: a SOP written first did the same (IN within 4 bits, 6 of 6). In the tested window `SD:4589` read as a level is contradicted and `SD:4595`'s wait for IN before the first write would not have ended within the tested 24,000 clocks; `HM:1490` and `HM:1501` agree. **Revised proposed correction:** `:45` can now be rewritten from EF-249 instead of only trimmed: with DIR just raised the upper pin's IN is low until the first write (tested: low 20,000 clocks after DIRH and no rise in the next 4,000 with nothing written); write the first state (a J, or the SOP) without waiting for IN and wait for IN between the later bytes; in the tested window the first write raised IN within one bit period. The ruled removals stand (the 10,000-clock sentence and the 8-clock-after-a-packet clause at `:45`, the parenthesis at `:13`); "Not documented: whether the upper pin's IN rises after a J written first after DIRH" is now answered for the tested window. Class search over the page, every hit opened (`grep -nE "wait for the upper|IN goes high whenever|IN is raised whenever|IN signals room|upper_pin_in_after_dirh"` on the page): `:44` (`send_sequence`: "wait for the upper pin's IN to be high" before affecting the line states or sending a packet) and `:68` (`packet_send`: "Wait for the upper pin's IN to be high before doing each WYPIN") serve Parallax's wait rule with no first-write exception, which EF-249 shows would not end before the first write after DIRH; `:17` (`upper_odd_pin`) and `:88` (`in_flag_odd_dp`) serve "IN goes high whenever the ... buffer has room", which the tested window contradicts when read as a level; `:194` ("The upper pin's IN signals room in the two-level output FIFO") is consistent as an event. These four lines are widened into this finding's proposed correction: `:44` and `:68` add that the wait applies between bytes and not before the first write after DIRH; `:17` and `:88` stop serving the level reading and say what was measured: IN was low from DIRH until the first write and rose after it (tested window); the Parallax wording stays in the repository and is not served as the rule (§1.7.1). These two additions are the register writer's widening of the class (the arbiter's brief named `:45` and `:13` only), for the arbiter to confirm. Scope for every served sentence: host mode, one pair, bauds 3932 and 491, "in the tested window"; nothing about a rise later than 24,000 clocks, device mode, a J written while IN is already high, or the first start since power-up; the cause of the pair's own receiver decoding nothing after a SOP-first start is unexplained and not served (EF-250). Code-difference test: met. An agent that follows `:44` / `:68` literally waits for IN before its first write, and in the tested window that wait would not have ended. Sources add EF-249 and EF-250.

## Found by the evidence-trust Visit 4 loads (2026-11-13) — F-716 … F-718

Source: the accepted entries EF-241 … EF-243 (P-M M4-out, `debug_261113-154709`) in `engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md`, read with `pm-analysis.md` and `pm-second-read.md` in `engineering/analysis/2026-11-13-evidence-trust-v4-results/`. Same form as F-696 … F-715: one finding per claim class, each with its CLASS SEARCH (every served line opened by the register's writer; paths under `deliverables/ai/P2/`). The second reader's Part B wording rulings are binding and are the served-wording limits below. The P-N and P-G Visit-4 results (EF-244 … EF-251) file nothing new: they carry as dated Visit-4 updates on F-702, F-714 and F-715 above. Searched before filing: this register (`grep -n "state during reset\|VO-J-083"`: no hit) and the archives under `correction-sweeps/` (no hit); the held Visit-2 M4-out readings never became findings (RESULTS.md, void rig defect). Only accepted entries ground a finding; the YAML is held (header), so every entry is decided into the held batch.

### F-716 — the reset-state table says "Not documented: the state during reset" for `%11000`, `%11001` and `%11010`; EF-241 measures P4's pad with DIR low: floating at TT `%00` and read low at TT `%01` — `CONFIRMED` (found 2026-11-13, EF-241)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-241: with `P_ADC_1X` in the mode word and DIR low, P4 in `%11000`, `%11001` and `%11010` (P3 reading its ADC bits, P5 its pad, P6 a plain float control), over a high and a low pre-charge and OUT 0 and 1, 3 repeats per arm, a read window of about 62 µs: at TT `%00` a pad pre-charged high read high in 1024 of 1024 reads and one pre-charged low read high in 530–531 of 1024, the counts P4 gave in normal mode with `P_ADC_1X` and DIR low (the attribution to the ADC input is inferred from equal class and count, not measured); at TT `%01` both pre-charges read 0 of 1024 at both OUT levels, with the ADC converting in every cell (P3 strictly inside 0..1024). Not tested: TT `%10`/`%11`, other ADC input modes and none, windows other than about 62 µs, IN or Z in reset, an odd pin, the state after DIRH, whether the TT `%01` low is a drive, a pull or the smart pin's own output at 0 (not separated), the strength, arm-order carry-over (not excluded, not seen).
Class search `grep -rnE "state during reset|during reset|in reset" deliverables/ai/P2 --include=*.yaml` plus `grep -n "reset"` on the three ADC mode pages and `grep -nE "TT|P_OE|output enabled|SMART/OUT"` on `smart_pins.yaml:370-425` (every hit opened): `architecture/smart_pins.yaml:492` ("%11000, %11001 (ADC sample/filter/capture)": "Not documented: the state during reset.") and `:493` ("%11010 (ADC scope with trigger)": the same); the `source` line `:467` ("the ADC, USB, synchronous serial receive and asynchronous serial receive mode texts state no reset condition") stays true of the documents. The three pages `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml`, `smart-pin-11001-adc-external-clock.yaml` and `smart-pin-11010-adc-scope-trigger.yaml` carry no reset line (no hit), so nothing on them is contradicted. The TT table (`smart_pins.yaml:377-391`, "x1 = output enabled regardless of DIR, SMART/OUT drives") is not contradicted and is not changed.
**Proposed correction:** `:492` and `:493` replace "Not documented: the state during reset." with the measured case: with DIR low and `P_ADC_1X` in the word, TT `%01` (`P_OE`): the pad reads low whatever OUT is; TT `%00`: the pad is left floating (a pad pre-charged low rose as it does in normal mode with `P_ADC_1X`; the ADC input's load is the inferred cause); scope: P4 only, a read window of about 62 µs. Served-wording limits (pm-analysis §5 as corrected by pm-second-read Part B): "the pad reads low", never "drives" and never "pulls" (drive, pull and output at 0 are not separated); no strength; no "live bus" (nothing was attached); the loading reading of Visit 2 is the premise and is not served alone. No "Not documented" list is kept: IN and Z in reset, and the filter integrators, are F-780's text for the same two lines (EF-403, EF-404, EF-405, EF-410), and TT `%10`/`%11` enable the output exactly as `%00`/`%01` do (SD:3796-3797). **One edit serves both entries:** at `:492-493` write this entry's pad sentence followed by F-780's text, with F-780's clause "with TT = %00 the pad is left undriven" said once. Code-difference test: met. An agent configuring such a pin with `P_OE` while DIR is low on a line that something else drives has, today, no basis for what the pad does; with the correction it knows the pad reads low whatever OUT it set, and that a floating TT `%00` pad can still be moved by the ADC's load.

### F-717 — the reset-state table says "Not documented: the state during reset" for the USB pair `%11011`; EF-242 measures that with DIR low neither pad was moved by a drive or a pull within about 62 µs — `CONFIRMED` (found 2026-11-13, EF-242)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-242: with DIR low, P4 (DM, read on P3) and P5 (DP, read on P6) in the USB pair with WXPIN `$CF5C`, `$81EB`, `$4F5C` and `$01EB` (host and device, full- and low-speed), TT `%00` and `%01`, OUT 0 and 1, pads pre-charged high and low, 3 repeats: each pad read its pre-charge (1024 of 1024 after a high one, 0 after a low one) in every cell, so neither pad was moved by a drive or a pull within about 62 µs. The Silicon Doc's IDLE drive states (`silicon-doc-text.txt:4583`, `:4585`: host, both pins pulled low via 15k; device, one pulled high via 1.5k) describe an enabled pair after DIRH; they are not the reset state and the run neither tests nor contradicts them (the program's printed "SD:4581-4583" is two lines off and must not be copied). Not tested: a single WRPIN on both pins, TT `%10`/`%11`, the pair after DIRH, other pairs, windows other than about 62 µs, any strength or resistance (a weak pull slower than the window would not show), arm-order carry-over (not excluded, not seen). Unexplained, not served: the pair floats at TT `%01` while the other modes read low.
Class search `grep -rnE "state during reset|during reset|in reset|15k|1\.5k|pull-down" deliverables/ai/P2 --include=*.yaml` (every hit opened): `architecture/smart_pins.yaml:494` ("%11011 (USB)": "Not documented: the state during reset."); on `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` the IDLE statements `:31` (`host_device_idle`), `:32` (`speed_idle_levels`) and `:61` (WYPIN value 0, "default state: two 15k pull-downs for 'host' or a 1.5k pull-up and a float for 'device'") describe IDLE of an enabled pair and are not contradicted, but a reader can take them as the state in reset; `:47` (`fpga_note`) is another subject; `language/spin2/concepts/basic-io.yaml:171-178` and `language/pasm2/concepts/basic-io.yaml:232-238` quote the datasheet's ladder-rung description of USB mode, the same IDLE description, not contradicted. The page has no reset line of its own (the `%11100` and `%11110` pages carry `reset_state`).
**Proposed correction:** `smart_pins.yaml:494` replaces "Not documented" with: with DIR low neither pad of the pair was moved by a drive or a pull within about 62 µs, at TT `%00` and `%01`, OUT 0 and 1, for the four host/device and full/low-speed words (tested: the pair P4/P5, bare pins); the IDLE pulls (two 15k pull-downs for host; a 1.5k pull-up and a float for device) are those of the enabled pair after DIRH (SD:4583, :4599). The USB page gets a `reset_state` line to the same effect. Served-wording limits (Part B): "neither pad was moved by a drive or a pull within about 62 µs", never "not driven", no statement on the resistors in reset, the window and the pair named; no "Not documented" list is kept (any even/odd pair forms a USB pair, SD:4579; no code depends on the strength in reset). Code-difference test: met. An agent starting a USB pair on pins that share a line with something else knows the pair put no drive or pull on them while DIR was low in the tested pair and window, where today it must guard against an undocumented state.

### F-718 — the reset-state table says "Not documented: the state during reset" for `%11101` and `%11111`; EF-243 measures TT `%00` leaving P4's pad floating and TT `%01` reading it low whatever OUT is — `CONFIRMED` (found 2026-11-13, EF-243)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-243: with DIR low, P4 in `%11101` (WXPIN `%0_00111`) and `%11111` (WXPIN `(1736 << 16) | 7`), P5 and P6 plain Hi-Z float controls, over a high and a low pre-charge and OUT 0 and 1, 3 repeats identical in both modes: TT `%00` left the pad floating (1024 after a high pre-charge, 0 after a low one); TT `%01` read the pad 0 of 1024 after either pre-charge at both OUT levels (the OUT bits read back 1 in the OUT 1 cells). The documents are silent for reset: `silicon-doc-text.txt:3804` ("0x = SMART/OUT drives output") names the smart pin's own output (SMART), not OUT, as the driver, and does not say what SMART outputs in reset; the pad read low, which is consistent with it, so the result is not a contradiction of the TT table. Not tested: the state after DIRH, TT `%10`/`%11`, IN or Z in reset, other pins, windows other than about 62 µs, the strength, whether the low is a drive, a pull or the smart pin's output at 0 (not separated), arm-order carry-over (not excluded, not seen).
Class search `grep -rnE "state during reset|during reset|in reset" deliverables/ai/P2 --include=*.yaml` plus `grep -nE "reset|SMART/OUT|OUT drives"` on the two receive pages and `smart_pins.yaml:370-425` (every hit opened): `architecture/smart_pins.yaml:496` ("%11101 (synchronous serial receive)": "Not documented: the state during reset.") and `:498` ("%11111 (asynchronous serial receive)": the same); `architecture/smart-pins/smart-pin-11101-sync-serial-receive.yaml:197` (`initialization`: "Configure while DIR is low (held in reset)", not contradicted); `architecture/smart-pins/smart-pin-11111-async-serial-receive.yaml` has no reset line (no hit). The TT table lines `smart_pins.yaml:377-391`, `:397`, `:408`, `:423` ("SMART/OUT drives the output") already say SMART/OUT and are not wrong; they are not changed.
**Proposed correction:** `:496` and `:498` replace "Not documented: the state during reset." with: with DIR low, TT `%00` leaves the pad floating; TT `%01` (`P_OE`): the pad reads low whatever OUT is (tested: P4, about 62 µs; drive, pull and the smart pin's output at 0 are not separated; no strength). Served-wording limits (Part B): the measurement only, "reads low whatever OUT is"; no "OUT does not drive" and no contradiction framing of the TT table; nothing else claimed and no "Not documented" list kept: in every smart mode TT bit 0 alone enables the output, regardless of DIR (`x0` disabled, `x1` enabled, SD:3796-3797), and code waits for IN after DIRH, never in reset. Code-difference test: met. An agent that reads the TT table ("SMART/OUT drives the output") and sets OUT high with `P_OE` on a receive-mode pin to preset its pad would, in reset, find it low whatever OUT is; with the correction its code does not rely on OUT for the pad's level in reset.

## Found by the need test (2026-11-12) — F-693

### F-693 — the RETI1, RETI2 and RETI3 pages serve "the effect of RETIn executed [in a debug ISR] is not documented", a state only misuse reaches — `CONFIRMED` (found 2026-11-12, Stephen's ruling on VO-J-062)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
A debug ISR returns with `RETI0`; `RETI1`..`RETI3` inside one is a coding error that its author meets on the first run, and with DEBUG built in no user code runs in the debug ISR at all (DEBUG's `HUBSET $2003_00xx` write-protects it, SD:2747-2761). No user sets out to reach this state, so it fails the need test (`.claude/doctrine-overlay.md`, *The KB serves only what changes the code an agent writes*, sharpened 2026-11-12). The clause entered at v1.26.0 (488a70fc, the Silicon Doc carriage walk) and became the VO-J-062 `RETIn` line, now struck.
Class search `grep -rn -i "debug ISR" deliverables/ai/P2 --include=*.yaml | grep -iE "not documented|undocumented"`: 3 locations in 3 files: `language/pasm2/reti1.yaml:9`, `language/pasm2/reti2.yaml:9`, `language/pasm2/reti3.yaml:9`. Not in this class: `reti0.yaml` and `resi0.yaml` describe the correct debug-ISR return and resume, which a debugger author does on purpose, and stay.
**Proposed correction:** each `notes:` line ends after "(Parallax's documents also give D in the write column)"; the sentence "During a debug ISR INB is the writable register IRET0; the effect of RETIn executed there is not documented" is removed. The same need test is applied, with discretion, to the served "not documented" lines in Phase 2's sweep; it is not run here as a bulk pass.

## Found by the evidence-trust P-K load (2026-11-12) — F-694 … F-695

Source: the accepted entries EF-214 … EF-218 in `engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md` (section "2026-11 evidence-trust campaign — Visit 1B", the P-K re-run, log `debug_261112-213740`), read with `engineering/analysis/2026-11-12-evidence-trust-v1-results/pk-1b-analysis.md` and `pk-1b-second-read.md`. Same form as F-685 … F-692: one finding per claim class, each with its CLASS SEARCH (every hit opened by the register's writer; paths under `deliverables/ai/P2/`). Of the first reader's seven candidates: 1 to 3 (the pending AUGS/AUGD, event-flag and Goertzel "not documented" cells) are the class of F-670 and F-671 and are rewritten there in place (EF-214, EF-215, EF-216); 4 is F-694; 5 is F-695, which also decides the lock lines the campaign had held pending F22; 6 (`coginit.yaml:5`, a COGINIT without a SETQ also sets Q to zero) is still not exercised, no EF bears on it, and no finding is filed; 7 (rig defects) are not KB corrections and are kept in `campaigns/2026-11-evidence-trust/RESULTS.md`, "Unexplained observations" (the F21 cog `$000` foreign-code observation, UNEXPLAINED, and the AUGD-self labelling defect). The YAML is held (header), so every entry below is decided into the held batch.

### F-694 — `coginit.yaml` (PASM2) and `methods/coginit.yaml` (Spin2) say the clock count from COGINIT to the target cog's first instruction is "not documented"; EF-217 measures the target's first GETCT for a 504-long load and for a hub start — `CONFIRMED` (found 2026-11-12, EF-217)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-217: the target cog's first `GETCT` (cog 6, launched by the lowest free cog, probably cog 1, not printed) read, after the launcher's `GETCT` before its `SETQ` + `COGINIT` less the 4-clock GETCT-SETQ-GETCT ruler, 537 + ((4 - k) mod 8) clocks (537 to 544) for a load of the full image `$000..$1F7` (504 longs) and 30 + ((4 - k) mod 8) clocks (30 to 37) for a start at a hub address with D[5] = 1, k the launcher's `WAITX k` count before the `COGINIT` (k = 0..7); four equal launches per phase; the load form is 507 clocks longer than the hub form at every k. No cause is stated. The no-load start at cog `$000` has no figure: in the same run that form executed foreign code (the lock worker's `l_ent`) and is a NO READING, excluded from the entry with the reasons the load and hub forms stand. The documents give the issuing cog's cost only (CSV:258, "2...9, +2 if result"; PM:1883-1911; SD:366-418 silent on the target's start). Not tested: other launcher or target cogs (hub-slot distance), other S alignments of the images, S in LUT, a pair start, WC, a load other than 504 longs, other clocks.
Class search `grep -rnEi "clock count for the time from COGINIT|COGINIT to the (target )?cog'?s? first|time from COGINIT|cog start(-up| up)? (time|latency|delay)|start(-up)? latency|(COGINIT|cog start).{0,60}(clocks? (before|until|to)|latency)" deliverables/ai/P2 --include=*.yaml`, widened by a second search for `first instruction` near clock/cycle wording (every hit opened): 2 locations in 2 files state the gap, both settled for the cases measured: `language/pasm2/coginit.yaml:24` (`target_start_time`) and `language/spin2/methods/coginit.yaml:131`. Not in this class: the "first instruction after a branch" lines (`cog.yaml:15,18,167,219`, `cog_hub_execution.yaml:62`, `skipf_branching.yaml:92,114`, `p2-architecture-mental-model.yaml:52`, `spin2-pasm2-integration.yaml:414`, `pasm2-getting-started.yaml:588`) are the pipeline-flush cost of a branch, another claim; `asmclk.yaml:14` and `pasm2-getting-started.yaml:101` are the clock mode at the start of a program; `xbyte_engine.yaml:59` is the XBYTE sequence.
**Proposed correction:** both lines replace "not documented" with the measured figures, scoped to one launcher/target pair, the images at the hub phases tested and the quantity measured (the target's first `GETCT` after the launcher's `COGINIT` start, less the ruler): 537 to 544 clocks for a 504-long load, 30 to 37 for a hub start with D[5] = 1, with the dependence on `WAITX k` as measured and no stated cause; EF-217 is cited. Beside them, the form that is right for any start: "a launcher that must know when the new cog runs waits for a signal from it (a hub flag, `COGATN`/`WAITATN`, or a lock) and does not count clocks."

### F-695 — the lock-allocation lines say a stopped or restarted cog's lock number is "permanently" allocated, with "sixteen leaks" and "gone until reset", or that this is "not documented"; EF-218 measures the number still allocated at the census taken at once after the step, in 6 of 6 runs, and nothing later — `CONFIRMED` (a scope finding: part measured, part beyond the test) (found 2026-11-12, EF-218)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-218: a worker cog took lock 0 (`LOCKNEW`) and held it (`LOCKTRY`); after `COGSTOP` by cog 0, after `COGINIT` of the running worker by cog 0 with an idle image, and when the worker stopped itself (each twice), the pool census taken at once after the step stayed one short (14 free, lock 0 absent, mask `$7FFE`) while the `LOCKREL` query read not taken and cog 0's `LOCKTRY` on lock 0 succeeded: allocation KEPT, hold RELEASED, 6 of 6 runs; the returned-lock control (the worker `LOCKRET`s before stopping) read the number back in the census, 2 of 2. The hold agrees with SD:3688 and :3698; the documents name only LOCKRET as returning a number (SD:3674, :3686) and are silent on COGSTOP and COGINIT doing so. Not tested: a return of the number later (after milliseconds, after other cogs' activity); a `LOCKNEW` after the step; a lock allocated but not held at the stop; several locks (so "sixteen leaks" and the `-d` build's lock 15 are not measured); a cog that did not allocate the lock; reset. The census after F21 (`$9 / $7FC0`: locks 0..5 allocated) against `$F / $7FFF` before and between the F22 runs places the six-lock leak of Visit 1 in F21, not in F22; that is a rig matter (RESULTS.md) and not a claim about silicon.
Class search `grep -rnEi "stays? allocated|permanently allocated|ALLOCATION does not go free|will not hand it out|gone until reset|sixteen leaks|returns? a lock to the pool|(COGSTOP|COGINIT|stop(ping|ped)? a cog|restart).{0,120}lock|lock.{0,120}(COGSTOP|COGINIT|stopping a cog|restart)" deliverables/ai/P2 --include=*.yaml` (37 hit lines, the proximity clauses being broad; each opened): the statements about a stopped or restarted cog's lock number, 5 locations in 2 files. Supported only for the moment of the census: `language/spin2/methods/cogstop.yaml:75` ("The number stays issued"; "LOCKNEW will not hand it out again" and "Only LOCKRET returns a lock number" go past it) and `architecture/locks.yaml:64` ("Not documented", settled for a held lock at the census). Beyond the test, with no source stating them: `cogstop.yaml:76` ("sixteen leaks (one fewer in a -d build ...) and LOCKNEW returns nothing, ever"), `:102` ("the number is gone until reset") and `:107` ("its number stays permanently allocated"; the first half, "a held lock reads free afterwards", is EF-218's RELEASED). Agree with EF-218 and stay (EF-218 may be cited): the hold statements `language/pasm2/lockrel.yaml:81`, `language/pasm2/locktry.yaml:84`, `architecture/locks.yaml:33,57,58`, `architecture/cog_state.yaml:236,239` (`held_lock`), `language/spin2/methods/coginit.yaml:128`, and the comment `cogstop.yaml:40`, `:74`. Not in this class: the remaining hits are other subjects (`cog_state.yaml:183-186,371-374` REP and CT1, `setq2.yaml:52`, `special_registers.yaml:103`, `object_archetypes.yaml:502,558`, `boot-pattern-selection.yaml:87`, `pasm2-getting-started.yaml:100`, `p2-architecture-mental-model.yaml:49`, `spin2-pasm2-integration.yaml:112`, `p2an007-...:82`, `spin2_cog_management.yaml:348`, `cogstop.yaml:6`, `pasm2/cogstop.yaml:11`), and `locks.yaml:49` (a source line) and `:72` (LOCKRET as the documented way to return a lock), `architecture/locks.yaml:66-70` (`the_leak`, running out of locks when none is returned: a general statement about unreturned locks), `language/spin2/methods/locknew.yaml:64`, `language/spin2/patterns/implementation/spin2_cog_management.yaml:303` (`lock_leak` anti-patterns: not returning a lock the program itself allocated), `application-notes/p2an007-data-structures-new-facilities.yaml:138`.
**Proposed correction:** `locks.yaml:64` states the measured case (a lock held by a cog that is stopped, restarted by another cog, or stops itself is released, and its number is still allocated when the pool is counted at once after the step; EF-218), with the rule for code: "a cog `LOCKRET`s every lock it allocated before it stops or is stopped; any cog may return a lock (SD:3674, :3686)"; `cogstop.yaml:75` is limited the same way and drops "LOCKNEW will not hand it out again"; `:76`, `:102` and `:107` lose "sixteen leaks ... LOCKNEW returns nothing, ever", "gone until reset" and "permanently", keeping "LOCKRET before stopping" as the documented practice (SD:3674, :3686) and "a held lock reads free afterwards" (EF-218).

## Found by the evidence-trust Visit-1B bench results (2026-11-12) — F-685 … F-692

Source: the accepted entries EF-193 … EF-213 in `engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md` (section "2026-11 evidence-trust campaign — Visit 1B"), read with the first-reader analyses and the second reads in `engineering/analysis/2026-11-12-evidence-trust-v1-results/` (`pp-analysis.md` + `pp-second-read.md`, `pa-pb-1b-analysis.md` + `1b-pa-pb-pj-pl-second-read.md`, `pi-po-1b-analysis.md` + `1b-pi-po-second-read.md`, `pj-pl-1b-analysis.md`, `pc-1b-analysis.md` + `pc-1b-second-read.md`). Same form as F-654 … F-684: one finding per claim class, each with its CLASS SEARCH (every served line opened by the register's writer, not taken from the analyses; paths under `deliverables/ai/P2/`). Only accepted entries ground a finding. Where a first reader listed a line that is only a Parallax quotation, an event name, or consistent with the result, it is named below as not counted. Existing findings the Visit-1B entries bear on are rewritten in place: F-653 (EF-207, EF-211), F-659 (EF-204), F-664 (EF-212), F-665 (EF-199), F-669 (EF-200, EF-201), F-682 (EF-206). EF-206 files no new finding: no served line quotes EF-182's numbers (`grep -rn "EF-182" deliverables/ai/P2` is empty), and its effect on F-682's proposed wording is noted there. The YAML is held (header), so every entry below is decided into the held batch.

### F-685 — the PAT pages say the flag is "set whenever the selected condition holds"; EF-193 and EF-194 measure it set when the condition goes from false to true, and a condition that is already true sets nothing — `CONFIRMED` (found 2026-11-12, EF-193, EF-194)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-193: after `SETPAT` the PAT flag was set when the selected condition went from false to true, for `==` and `!=`, on INA and INB, from either pin direction (PA3, PA5, PA7, PA10, PA11 on the false-to-true step; PA4, PA6, PA8 on the second entry into the condition), and stayed clear for 64 or more clocks while the condition was already true when `SETPAT` executed (PA1; r1 and r2 of PA4, PA6, PA8). EF-194: after a `POLLPAT` or `JPAT` consumed the flag, a condition that stayed true did not set it again within 32 clocks (`WAITPAT`, 4 clocks against a 200-clock timeout, reads the same flag), and a change of a masked input while the condition held set nothing (PA9). Read as a level, SD:2158-2161 ("Set whenever (INA & D) != S after 'SETPAT D/#,S/#' with C=0 and Z=0." and the three other C/Z lines) is contradicted; the same words can be read as an event, which the document does not state, so the finding is against the served "whenever ... holds" as a level, not against the Silicon Doc. Not tested: pins other than P0, P1 (as a masked bit) and P32; INB `!=` high-low-high; a transition in the first clocks after `SETPAT`; a pulse shorter than 32 clocks; a transition into a condition of two or more mask bits; a hold longer than 32 clocks after a consume; `WAITPAT` or `JNPAT` with the condition already true; how soon after the transition the flag is set.
Class search `grep -rnE "\(IN[AB] & D\) (!=|==) S|pin-pattern-detected event flag is set whenever|selected condition holds|masked input pins match" deliverables/ai/P2 --include=*.yaml`: 15 hit lines; the set-condition statements, 5 locations in 5 files, all settled: `language/pasm2/setpat.yaml:16-17`; `language/pasm2/pollpat.yaml:10-13`; `language/pasm2/waitpat.yaml:26-30`; `architecture/event_system.yaml:283-286`; `language/pasm2/concepts/event_interrupt_config.yaml:127`. Not counted: `pollpat.yaml:37` quotes the PASM2 manual and stays as a citation; `event_system.yaml:122` (`set_by`) lists the four conditions without "whenever" and is consistent with the event reading; `jpat.yaml:6-8`, `jnpat.yaml:7-9` ("set according to the pin pattern match or mismatch configured by SETPAT") and `getbrk.yaml:45` are neutral. Inference only, not measured: the example `event_system.yaml:332-340` (`SETPAT` then `WAITPAT`, "Wait for (INA & mask) == pattern") is wrong if INA already equals the pattern at `SETPAT`, which follows from PA1 and PA4 and from `WAITPAT` reading the same flag; a `WAITPAT` started with the condition already true was not run, so the example is not changed until it is.
**Proposed correction:** the 5 locations say the flag is raised when the selected condition goes from false to true after `SETPAT` (INA and INB, `==` and `!=`), that a condition already true at `SETPAT` sets nothing, that a condition that stays true does not set the flag again after a consume, and that a masked-input change under a true condition sets nothing, citing EF-193 and EF-194 with the pins and the 32-clock limits above; the Silicon Doc's wording stays attributed.
**Narrowing update (2026-12-16, EF-193 narrowed, no re-run):** EF-193 stands for the INA arms on P0 / P1; the INB arms (PA7, PA8, PA10 on P32) are not bench-verified, the upper port being trusted hardware. The proposed correction says "INA" (measured); INB rests on the Silicon Doc, not on the bench.

### F-686 — the XMT pages say the streamer-empty flag is "set whenever the streamer is ready for a new command"; EF-195 and EF-196 measure no flag from an idle streamer or a lone `XINIT`, and a flag after a taken `XCONT`/`XZERO` — `CONFIRMED` (found 2026-11-12, EF-195, EF-196)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-195: the XMT flag stayed clear for 2,000 clocks on an idle streamer with an empty buffer after `XINIT #0,#0` (XN), after a lone `XINIT` of 4 rollovers (XA, 2,000 clocks) and of 1,024 rollovers (XB, 3,000 clocks, the buffer empty while it ran) and for 1,500 clocks after a lone `XINIT $4000_0100` (XG); a `POLLXMT` on the idle streamer was not followed by a new set (cP2 0 in five arms). EF-196: the flag was set after a queued `XCONT` took over behind a 256-rollover `XINIT` (first seen at 270 clocks, last clear sample at 242, not at about 1,280 where the queued 1,024-rollover command ends), within 10 clocks of the NCO start behind a perpetual `XINIT` at a stopped NCO, and at the first read after a lone `XCONT` or `XZERO` on an idle streamer; a lone `XINIT` never set it, and once set it stayed set until `POLLXMT`, `JXMT` or `WAITXMT` consumed it. XD (a third command waiting for the buffer) showed no flag at 271 and the first at 1,307: observed and unexplained. Read as a level, SD:2175 ("Set whenever the streamer is ready for a new command.") is contradicted; SD:2049 names a buffer-empty condition and does not say whether it is a level or an event, and SD:2172-2176 do not say what raises the flag, so no mechanism is stated here. Not tested: the end of a buffered command after its flag was consumed (a second rise there is not excluded); `XZERO` behind a running command; modes other than `$4000_xxxx`; counts other than 4, 256, 1,024 and `$FFFF`; NCO rates other than `$8000_0000` and stopped.
Class search `grep -rnE "streamer is ready|ready for a new command|ready for another command|ready to accept a new command|streamer command buffer empty|Streamer command-empty|streamer-empty" deliverables/ai/P2 --include=*.yaml`: the set-condition statements, 7 locations in 7 files, settled as level wording: `language/pasm2/pollxmt.yaml:9-10`; `language/pasm2/waitxmt.yaml:26-27`; `language/pasm2/jxmt.yaml:6-7`; `language/pasm2/jnxmt.yaml:8-9`; `language/pasm2/xcont.yaml:46`; `architecture/event_system.yaml:132` (`set_by`); `language/pasm2/concepts/event_interrupt_config.yaml:98` (settled for "established by XINIT" only: a lone `XINIT` raised nothing; as a clearer, XINIT agrees with SD:2174). Not counted: the citations `pollxmt.yaml:35-36`, `waitxmt.yaml:45`, `jxmt.yaml:59`, `jnxmt.yaml:59` quote Parallax and stay; the event names and glosses `event_system.yaml:39,131`, `architecture/interrupts.yaml:108,339`, `architecture/streamer/overview.yaml:200`, `language/pasm2/getbrk.yaml:43-44`, `language/spin2/symbols/spin2-builtin-symbols-complete.yaml:1806` are not set-condition claims and are not contradicted (candidates for a qualifying note at most).
**Proposed correction:** the 7 locations stop saying the flag is set whenever the streamer is ready, and state the measured cases (not set by an idle streamer, an empty buffer or a lone `XINIT`; set after a taken `XCONT` or `XZERO` from the buffer, including on an idle streamer; sticky until consumed), cite EF-195 and EF-196, and keep the third-command case as unexplained; no mechanism is stated.

### F-687 — the XCONT and XZERO pages say the instruction "waits for the prior command's last clock cycle"; EF-197 measures 2 clocks into an empty command buffer and 249 with the buffer occupied — `CONFIRMED` (found 2026-11-12, EF-197)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-197: an `XCONT` returned in 2 clocks (the GETCT pair's own 2) when it went into an empty command buffer behind a running 256-rollover `XINIT` with about 250 clocks of the first command still to run (XC), behind a perpetual `XINIT` at a stopped NCO (XE) and on an idle streamer (XF), and an `XZERO` on an idle streamer did too (XF2); a third command with the buffer occupied waited 249 clocks, about the length of the first command (XD; no marker shows the first command's end). SD:1311 (single-level buffer, two initial commands) agrees; read as the instruction waiting, SD:1407 ("XZERO and XCONT ... wait for the prior command's last clock cycle") and SD:1283-1284 ("Issue command on final NCO rollover (waits)") are contradicted. Not tested by EF-197: `XZERO` behind a running command (run since, EF-424, below); the stall of an `XINIT`; other counts, modes or NCO rates; a third command behind a perpetual first command.
Class search `grep -rnE "[Ww]aits for the prior|waits only for the next|NCO rollover \(waits\)|XZERO waits|wait only for the next" deliverables/ai/P2 --include=*.yaml`: contradicted as the instruction's own wait, 2 locations in 2 files: `language/pasm2/xcont.yaml:36`; `language/pasm2/xzero.yaml:33-37` (listed through the shared wording; measured behind a running command by EF-424). Wording candidates, not contradicted (the command is issued on the final rollover; "(waits)" is ambiguous): `architecture/streamer/overview.yaml:100,105`; `:129-133` describes the command waiting in the buffer and agrees with XE. Not counted: citations `xcont.yaml:39` and `overview.yaml:211` quote Parallax; `xcont.yaml:12,44`, `xinit.yaml:72-73`, `xzero.yaml:12,47` ("Buffer new streamer command to be issued on final NCO rollover") describe the buffered command and stay.
EF-424 (2026-12-22, "2026-12 from-Chip last bench", VO-J-211) runs `XZERO` behind a running command: it returned in 2 clocks with the command buffer empty and waited for that command's end with one `XCONT` already buffered, clock for clock as `XCONT` did, and the queued command then ran whole behind the first (issue offsets 0 to 201 clocks; a 256-rollover command at one rollover a clock).
**Proposed correction:** `xcont.yaml:36` and `xzero.yaml:33-37` say the same thing of both instructions: the command is issued at the prior command's last clock; the instruction itself returns in 2 clocks when the one-command buffer is empty, so the cog has its clock back at once, and waits for the running command's end when a command is already buffered (EF-197, EF-424; SD:1311); `overview.yaml:100,105` lose "(waits)" or say what waits.

### F-688 — pages say a branch to a hub address takes one more clock "if the target is not long-aligned"; EF-198 did not observe it for `JMP D`, `CALLA D` and `CALLB D` at +1, +2 and +3 — `CONFIRMED` (a missing qualifier; the +1 itself is neither confirmed nor refuted) (found 2026-11-12, EF-198)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-198 (`NOT-OBSERVED`): in hub execution, `JMP D`, `CALLA D` and `CALLB D` to a target at byte offset +1, +2 or +3 past a long, at two target slices (5 and 6 mod 8), cost the same clocks as to a long-aligned target in each of eight start phases x 3 repeats (18 cases, none differing from its +0 control; the marker proves the instruction at the target's own byte ran first). The documents state the extra clock as a rule (SD:351, `p2-hardware-manual-text.txt:458`, `p2-datasheet-text.txt:657`, PM:1671), so this is a qualifier on a Parallax statement, not a correction of a false served line: no occurrence in the tested configurations, and no positive control for a fetch-alignment cost exists in the run (the PTRx write straddle of EF-130 is another mechanism). The instruction table does not state it: its "* +1 if crosses hub long" footnote (CSV:14, CSV:20) speaks of crossing a hub long and sits on CALLA and CALLB's counts. Not tested: the six other target slices; relative `JMP #`; a cog-to-hub branch; hub `RET`, `RETA`, `RETB`, `CALL`, `DJNZ`, `TJZ`; a first instruction other than `mov #imm,reg`; PTRx at other offsets; a branch with a pending interrupt or `REP`.
Class search `grep -rnEi "(not|isn.t|aren.t|non).{0,6}long.aligned|one (additional|more|extra) clock|\+ ?1 (clock|if)" deliverables/ai/P2 --include=*.yaml`, narrowed by reading to the hub-branch statements: 33 locations in 13 files state the rule without a qualifier. `language/pasm2/concepts/cog_hub_execution.yaml:33`, `:73`, `:78`, `:155`, `:156`, `:157`, `:159`, `:277`, `:296`, `:328`, `:350`; `language/pasm2/concepts/execution_modes.yaml:53`, `:102`, `:107`, `:114`, `:142`, `:176`; `language/pasm2/concepts/branch_addressing.yaml:189`; `language/pasm2/concepts/skipf_branching.yaml:93`; `language/pasm2/hubexec.yaml:28`; `language/pasm2/alignl.yaml:13-15`, `:27`; `architecture/cog.yaml:117`, `:223`; `architecture/hub.yaml:189`, `:212`; `architecture/fifo.yaml:38`, `:279`; `language/spin2/methods/coginit.yaml:71`; `language/spin2/constructs/inline_pasm.yaml:108`, `:133`; `language/spin2/integration/spin2-pasm2-integration.yaml:415`; `guides/pasm2-getting-started.yaml:590`. The tested forms are only `JMP D`, `CALLA D` and `CALLB D` to a hub target from hub; `cog_hub_execution.yaml:156` (CALL), `:157` (RET), `:159` (DJNZ taken) name forms that were not run and belong to the not-measured group (as does any relative or cog-executed branch). Attributions that quote Parallax and stay: `cog_hub_execution.yaml:8`, `:298`, `:377`; `architecture/hub.yaml:190`; `inline_pasm.yaml:109`; `spin2-pasm2-integration.yaml:416`; `language/pasm2/calla.yaml:22`, `:37`; `language/pasm2/callb.yaml:24`, `:44`. The `*+1 if crosses hub long*` footnote lines (`calla.yaml:35`, `callb.yaml:42`) are another claim and are not in this class.
**Proposed correction:** each of the 33 locations adds that the extra clock was not observed for `JMP D`, `CALLA D` and `CALLB D` to +1, +2 or +3 in hub execution at two target slices (EF-198), keeps the attributed statement as Parallax's, and gives the form that is right either way: "where hub-execution timing matters, put `ALIGNL` before each hub branch target"; no served line is changed to say there is no extra clock.

### F-689 — pages say the cog registers `$1F8..$1FF` "cannot be transferred to hub RAM via SETQ+WRLONG/WMLONG"; EF-202 measures six of the eight written to hub, and EF-203 two constant values for `$1FE` and `$1FF` that are not INA and INB — `CONFIRMED` (found 2026-11-12, EF-202, EF-203)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-202: a `SETQ #511` then `WRLONG 0,hub` from cog `$000` wrote, for cog addresses `$1F8..$1FD`, hub longs equal to the values the program had set in PTRA (`$0001_2345`), PTRB (`$0006_789A`), DIRA, DIRB, OUTA and OUTB, in 9 of 9 runs (x = 511, 512, 600; 3 fresh-cog repeats); the registers did not change during the run, so the log cannot tell whether the hub got the register or the RAM behind it. EF-203: the hub longs for `$1FE` and `$1FF` held `$0000_01F8` and `$4000_0200` in all nine runs and neither is the INA or INB value read before and after (`$FFFF_FFA5`, `$3FFF_5AFF`), in this pin state; what the two values are is not shown, and both longs were overwritten (the sentinel fill was gone). Read against SD:3276 ("RAM registers $1F8..$1FF are special-purpose registers which cannot be transferred to hub RAM via SETQ+WRLONG/WMLONG"), `WRLONG` is contradicted for the six registers; `WMLONG` was not run. Not tested: `WMLONG`; a block that starts inside `$1F8..$1FF`; a block `RDLONG` into them; other register values or pin states; a second cog or board; a build without `-d`.
Class search `grep -rnE "1F8.{0,10}1FF" deliverables/ai/P2 --include=*.yaml`, narrowed to the transfer statement (`cannot be transferred`, `cannot be block-written`, "does not include them"): 6 locations in 5 files. Contradicted for the six registers via `SETQ`+`WRLONG`: `language/pasm2/wrlong.yaml:20`; `language/pasm2/concepts/setq_block_ops.yaml:16-17`; `language/pasm2/idioms/hub-memory.yaml:92-93`; `architecture/debug_interrupt.yaml:350` (the sentence is the Parallax statement in the served voice; the ROM routine's save of `$000..$00F` beside it is not affected). `setq_block_ops.yaml:229` ("a save of the full register range does not include them") is contradicted for the first six only; for `$1FE`/`$1FF` what the hub got is the two values above, not a statement that they are "included". `language/pasm2/wmlong.yaml:20` names `WMLONG`, which was not run: it belongs to the not-measured group. Not counted: the attributions `wrlong.yaml:28`, `wmlong.yaml:26` and `setq_block_ops.yaml:230` quote Parallax and stay; the COGINIT "not loaded" lines (`coginit.yaml:122,137`, `cog_hub_execution.yaml:59-60`) are load statements that no result here bears on.
**Proposed correction:** the 5 locations other than `wmlong.yaml:20` add that a `SETQ #511` + `WRLONG` from cog `$000` wrote hub longs equal to the values set in PTRA, PTRB, DIRA, DIRB, OUTA and OUTB (EF-202), and for `$1FE`/`$1FF` the two constant values `$0000_01F8` and `$4000_0200`, not INA (EF-203), with the form for code: "to save INA or INB, copy the named register with its own `MOV` or `WRLONG`, not with a `SETQ` block"; `wmlong.yaml:20` keeps the Parallax statement; the Silicon Doc's sentence stays attributed.
**Narrowing update (2026-12-16):** EF-203 is narrowed (no re-run): the two constants `$0000_01F8` and `$4000_0200` and "not INA" stand; "not the INB value" is not bench-verified (the INB state came from undriven or driven P32+ pins). EF-202 stands (it reads registers and hub, not pins); only its INB control clause (INB bits 15:8 `$5A`, read on P40–P47, whose attachment is unknown) is not bench-verified, and the before / after register control carries the claim alone; the DIRB / OUTB pair stays in the "six registers". This entry already covers `wrlong.yaml` and `setq_block_ops.yaml` against EF-202, so no new F is filed. The proposed correction names INA only in the EF-203 clause.

### F-690 — `cog_attention.yaml` says the clocks from a COGATN to the receiving cog's flag, and the attention-interrupt entry latency, are "not documented"; EF-204 measures 2 and 8 to 9 — `CONFIRMED` (found 2026-11-12, EF-204)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-204: a `POLLATN` starting 2 clocks after a `COGATN`'s start saw the attention flag and one starting 1 clock after did not (both bounds meet at 2 over 24 passes); the ISR's first `GETCT` on the attention event (INT1 on event 14, over `ADD`s) read 8 to 9 clocks after the `COGATN`'s start, 8 or 9 alternating by pass, with the attention flag set in 24 of 24 passes. Two cogs, one sender offset, cog-resident ISR. The documents are silent on both clocks. Not tested: more than two cogs; a strobe to several cogs; a self strobe; other sender offsets; an ISR in hub; INT2/INT3; a cog in a WAIT instruction.
Class search `grep -rnEi "(attention|COGATN|ATN).{0,100}(latency|clocks (from|between|after)|not documented)|(latency|clocks).{0,60}(COGATN|attention)" deliverables/ai/P2 --include=*.yaml`, narrowed to the latency statements: 3 locations in 1 file, all settled: `architecture/cog_attention.yaml:64` ("no clock-count latency is given"), `:310` ("Not documented: the clocks from a COGATN to the receiving cog's flag being set"), `:315` ("Clock-count latency for ATN-triggered interrupt entry: not documented"). Not in this class: `language/pasm2/cogatn.yaml:26`, `architecture/cog_attention.yaml:49` and `language/pasm2/concepts/event_interrupt_config.yaml:102` are the self-strobe interrupt clause (F-655), though EF-204 lists `cogatn.yaml:26`; `event_system.yaml:60` is the wait-release latency, which EF-204 does not measure.
**Proposed correction:** the 3 locations state the measured latencies (a POLLATN starting 2 clocks after the COGATN's start sees the flag; the ISR's first GETCT reads 8 to 9 clocks after it, INT1 on event 14, cog ISR, two cogs) with EF-204; that a cog's own strobe reaches it is F-655's (EF-125). The form for code: "synchronize on the flag (`WAITATN`, `POLLATN` or the ATN interrupt), not on a clock count."

### F-691 — `waitxmt.yaml` says what WC, WZ or WCZ write to C and Z when no SETQ precedes the instruction is "not documented"; EF-205 measures that they write 0 — `CONFIRMED` (found 2026-11-12, EF-205)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-205: `WAITXMT WC`, `WZ` and `WCZ` with no preceding `SETQ` wrote 0 to the flag or flags they name and left the other flag at its preset, from presets %11 and %00 of C and Z (6 of 6 cells), whether the XMT flag was already set before the wait (2 clocks) or came up during the wait while the second command was queued behind the first (234 clocks; what ended the wait is not shown). Parallax's documents state the result only for the SETQ timeout case. Extends EF-020, which names a 14-instruction wait family that does not include `WAITXMT`; the sibling pages (`waitxfi.yaml`, `waitxro.yaml`, `waitatn.yaml` and others) already carry `no_setq_behavior` citing EF-020. Not tested: presets %01 and %10; other streamer commands, modes or NCO rates; the XMT flag read after the wait; hub-executed `WAITXMT`.
Class search `grep -rnE "no_setq_behavior|no SETQ|without a (prior )?SETQ|what the effect writes" deliverables/ai/P2 --include=*.yaml`, narrowed to the "not documented" statements: 4 locations in 1 file, all settled: `language/pasm2/waitxmt.yaml:3` (`no_setq_behavior`), `:23-24` ("Without a SETQ, what the effect writes is not documented"), `:30` and `:31` (the C and Z `flags_affected` clauses). The other `no_setq_behavior` hits are the sibling pages above and are not in this class.
**Proposed correction:** the 4 locations take the sibling pages' form, limited to the measured scope: with no preceding SETQ the effect writes 0 to the flag it names (WC: C, WZ: Z, WCZ: both) and leaves the other flag, presets %11 and %00, XMT set before or coming up during the wait, citing EF-205 and EF-020 for the family.

### F-692 — `setq.yaml` says distances of 4 to 16 clocks after a no-wait RDFAST are "not documented", and `rdfast.yaml` lists SETQ2 block reads as untested; EF-208, EF-210 and EF-213 map them — `CONFIRMED` (found 2026-11-12, EF-208, EF-209, EF-210, EF-213)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-208: a `RDLONG` started g clocks after a no-wait `RDFAST` was released (read the previous hub read's long) in 43, 54, 58, 61, 63, 64, 56, 48, 40, 32, 24, 16, 8, 0 of 64 alignments at g = 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16: the released sets nest and shrink two alignment rows per two clocks from g = 8, and none was released at 16 or 18; this agrees with the served 16-clock rule. EF-209: starting the `RDFAST` 3 or 2 clocks later against the primer rotates the release map by 3 or 2. EF-210: a `SETQ #7` block `RDLONG` started d = 4, 6, 7, 8 clocks after a no-wait `RDFAST` read the right block in none of 64 alignments, and from d = 9 read it exactly where the single read escapes (all 64 at d = 16); every other alignment completed with long 0 the primer, longs 1 to 7 not written and cog registers changed, or did not finish within 1 ms (three d = 4 cells read X: the one printed record has longs 0-2 right, long 3 a repeat of long 2, longs 4-7 unwritten). EF-213: a `SETQ2 #7` block `RDLONG` to LUT `$100` was classified as the right block with intact guards in no cell where the single read is released (every such cell read X; X also covers a right destination with a moved guard, and the destination and guards are not printed); at d = 16 and with the waiting form it was clean. Not tested: d = 3 and 18 or more; SETQ block writes; `WMLONG`; hub execution; a second start phase for blocks; the destination's contents for SETQ2.
Class search `grep -rnE "between 4 and 16|untested:|SETQ2 block|a SETQ block read" deliverables/ai/P2/language/pasm2/setq.yaml deliverables/ai/P2/language/pasm2/rdfast.yaml deliverables/ai/P2/architecture/silicon_errata.yaml`: 3 locations in 3 files: `language/pasm2/setq.yaml:22` ("Distances between 4 and 16 clocks are not documented", settled for the single read and the `SETQ #7` block by EF-208 and EF-210); `language/pasm2/rdfast.yaml:69` (`untested:` lists "SETQ2 block reads", settled by EF-213; "WMLONG", "SETQ block writes", "RETA", an interrupt inside the window and the streamer stay untested); `architecture/silicon_errata.yaml:120` (E7 `affects` lists a SETQ block read and not the SETQ2 block read). `silicon_errata.yaml:121` (`effect`, "writes one wrong long and can overwrite cog registers, or the cog does not finish") agrees with EF-210; its write-follower clause is F-653. Not counted: `rdfast.yaml:66` and `rdlong.yaml:25` ("writes one wrong long, leaves the rest unwritten") agree with EF-210 for the cells that completed.
**Proposed correction:** `setq.yaml:22` replaces "not documented" with the measured maps for the single read (counts per g) and the `SETQ #7` block read (right block only where the single read escapes from d = 9; none at d = 4, 6, 7, 8) with the start-phase rotation (EF-209); `rdfast.yaml:69` and `silicon_errata.yaml:120` add the `SETQ2` block read as affected (no right block with intact guards in any cell where the single read is released, EF-213) and lose their untested lists for the workaround F-653 gives, which covers every follower: no hub instruction for 16 clocks after a no-wait `RDFAST`, or the waiting `RDFAST`.

## Found by the evidence-trust Visit-1 bench results (2026-11-12) — F-654 … F-684

Source: the accepted entries EF-124 … EF-192 in `engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md` (section "2026-11 evidence-trust campaign — Visit 1"), read with the first-reader analyses and the second reads in `engineering/analysis/2026-11-12-evidence-trust-v1-results/`. One finding per claim class; each carries its CLASS SEARCH (the command over the served tree, every hit as file:line, and which hits the EF settles). Paths are under `deliverables/ai/P2/`. Only accepted entries ground a finding. Held when this section was written (`campaigns/2026-11-evidence-trust/RESULTS.md`) and filed after the Visit-1B re-run: hub alignment +1 (F-688), the `xcont.yaml:36` stalling line (F-687), PAT and XMT flag semantics (F-685, F-686), the COGATN-to-flag and COGATN-to-ISR latencies (F-690), the `SETQ #511` writes at `$1F8..$1FF` (F-689), the lone hand-written `AUGD` (F-665). Filed after the P-K re-run: the lock-allocation lines (`cogstop.yaml:75-76,102,107`, `locks.yaml:64`), F-695. Still not filed, because the campaign holds it: the torn-access line (`p2-architecture-mental-model.yaml:111`). The YAML is held (header), so every entry below is decided into the held batch.

### F-654 — the COGATN pages say bit N selects cog N for bits 0..15; on the 8-cog part a single bit 8..15 raises no cog's attention flag — `CONFIRMED` (found 2026-11-12, EF-124)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-124: masks `1<<8` … `1<<15` and `$0000_FF00` each reached no cog (9 of 9); `1<<0` … `1<<7` reached exactly cogs 0..7 (controls in both directions). Not tested: bits 16..31, the `#` form, an upper bit combined with lower bits.
Class search `grep -rnEi "bit N selects|bits? 0\.\.15|cogs? 0\.\.15|D\[15:0\]|bit n = cog n|bit n represents cog n" deliverables/ai/P2 --include=*.yaml`, narrowed to COGATN: 8 locations in 6 files, all settled by EF-124: `language/pasm2/cogatn.yaml:6-9`, `:21`; `language/spin2/methods/cogatn.yaml:18`; `architecture/cog_attention.yaml:24-27`, `:72-73`; `architecture/cog.yaml:203`; `architecture/hub.yaml:169`; `architecture/p2-architecture-mental-model.yaml:122`. Not settled: `architecture/hub.yaml:50` (HUBSET debug enables, "what D[15:8] does is not documented") is another instruction.
**Proposed correction:** the 8 locations say bits 0..7 select cogs 0..7 and bits 8..15 select no cog on the 8-cog part, cite EF-124, and keep the two documents' 16-bit and 8-bit wordings attributed to them.

### F-655 — the COGATN pages say it is "not documented" whether a self strobe triggers the attention interrupt; EF-125 measures that it does — `CONFIRMED` (found 2026-11-12, EF-125)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-125: a cog that strobes itself with COGATN while INT1 is armed on event 14 takes the interrupt (ISR count 1, 3 of 3 workers), as for another cog's strobe, and the attention flag still reads 1 after the interrupt. Not tested: INT2/INT3, the Spin2 `COGATN()` self strobe, a strobe while the cog sits in a WAIT instruction.
Class search `grep -rnEi "self strobe|self-strobe|own attention|self_attention|attention interrupt path" deliverables/ai/P2 --include=*.yaml`: 10 locations in 6 files, all settled (for INT1, PASM): `language/pasm2/cogatn.yaml:26`, `:42`; `language/spin2/methods/cogatn.yaml:81`; `language/pasm2/concepts/event_interrupt_config.yaml:102`, `:303`; `architecture/event_system.yaml:592`; `architecture/cog_attention.yaml:49`; `architecture/interrupts.yaml:118-119`, `:357-358`, `:562`.
**Proposed correction:** the "not documented" clauses become the measured behaviour (INT1 on event 14, PASM self strobe, flag still set after the interrupt) with EF-125, and the EF-099 "interrupt path not tested" clauses cite it. The event-source table is the same for INT1, INT2 and INT3 (SD:2262-2293), and Spin2 `COGATN()` executes the `COGATN` instruction (Spin2 interpreter v55, `cogatn_`); no untested list is served.

### F-656 — the COGINIT pages say Parallax's documents differ on whether all 32 bits or S[19:0] go to PTRB; EF-126 measures all 32 bits, and EF-127 the 32-bit SETQ value in PTRA — `CONFIRMED` (found 2026-11-12, EF-126, EF-127)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-126: PTRB = S in 6 of 6 cases (S bits 31..20 `$A5A`, `$5A5`, bit 20, bit 31; load form and hub-exec form). The Silicon Doc (`silicon-doc-text.txt:395-398`) agrees; the datasheet/CSV "S[19:0] sets hub startup address and PTRB" is right for the start address and wrong for PTRB if read as PTRB = S[19:0]. That the start address takes S[19:0] is an inference of the entry, not a verdict. EF-127: PTRA = the SETQ value in 5 of 5 cases (all 32 bits), 0 in the 3 no-SETQ cases.
Class search `grep -rnE "documents differ on whether|all 32 bits|S\[19:0\]" deliverables/ai/P2 --include=*.yaml`, narrowed to COGINIT/PTRB: 6 locations in 5 files, all settled for the width: `language/pasm2/coginit.yaml:5`, `:12-13`; `language/spin2/methods/coginit.yaml:127`; `architecture/cog.yaml:182`; `architecture/cog_state.yaml:295-296`; `architecture/system-registers/complete-system-registers-index.yaml:253`. The citations `coginit.yaml:31`, `spin2/methods/coginit.yaml:134`, `cog.yaml:183`, `complete-system-registers-index.yaml:254`, `cog_state.yaml:298-299` quote the documents and stay. (`architecture/clock_system.yaml:317` is another "documents differ" and is not in this class.)
**Proposed correction:** the 6 locations state PTRB = all 32 bits of S and PTRA = all 32 bits of the SETQ value (EF-126, EF-127); the datasheet's wording stays attributed, including S[19:0] as the hub start address.

### F-657 — six pages say the first instruction after a taken branch takes "at least five" clocks; EF-128 measures 6 for the branch and the next instruction together — `CONFIRMED` (found 2026-11-12, EF-128)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-128: a taken branch plus the instruction after it takes 6 clocks together for `JMP #rel`, `JMP #\abs`, `JMP D`, a taken `TJZ` and a `JMP` into a cancelled instruction (8 hub phases x 3 repeats, flat); the not-taken `TJZ` plus NOP reads 4. A first instruction of at least 5 after a branch of at least 2 would total at least 7; 7, 8 and 9 were not seen. The 6 does not show whether the split is 4 + 2 or 2 + 4, so "at least four" is neither confirmed nor refuted. Not tested: branches in LUT or hub-to-cog, a first instruction other than NOP or a cancelled one, DJNZ and other conditional branches.
Class search `grep -rnoiE "at least (five|5)( clock)?" deliverables/ai/P2 --include=*.yaml` (three unrelated hits in `hardware/` dropped): 15 locations in 6 files, all settled for the five-clock reading: `architecture/cog.yaml:15`, `:18`, `:167`, `:168`, `:219`; `language/pasm2/concepts/cog_hub_execution.yaml:62`, `:378`; `language/pasm2/concepts/skipf_branching.yaml:92`, `:114`; `architecture/p2-architecture-mental-model.yaml:8`, `:52`; `guides/pasm2-getting-started.yaml:583`, `:588`; `language/spin2/integration/spin2-pasm2-integration.yaml:414`, `:416`. Re-run 2026-12-16: the same 15.
Reader harm, reported (forum, 2026-12-07; filed here 2026-12-16, «#557»): a forum reader of KB v1.26.0, as packed in Propeller Bench, quoted the `after_branch` line and read *"Parallax's documents also give at least five"* as a second valid figure (`engineering/ingestion/external-inputs/from-Chip/p2kb-correction-2026-12-07-branch.yaml:3-6`). That file is a hint: it carries Chip Gracey's reply that the five is wrong, and names 13 of these 15 locations (not `cog.yaml:219` or `spin2-pasm2-integration.yaml:414`). The grounds stay EF-128 and E-035; the hint is not cited as agreement.
**Proposed correction:** the 15 locations state the measured total (a taken branch plus a 2-clock instruction after it: 6 clocks, EF-128) and no longer give "at least five" as a per-instruction cost; the Silicon Doc's "at least four" stays attributed.

### F-658 — pages give 13...20 clocks for a branch or CALLD executed from hub with no target qualifier, and say the hub-to-cog/LUT figure is "not documented"; EF-152 and EF-153 measure 4 — `CONFIRMED` (found 2026-11-12, EF-152, EF-153)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-152: `JMP #\` executed from hub to a cog or LUT target takes 4 clocks in every hub phase, hub to hub 13..20. EF-153: an explicit `CALLD reg,reg WCZ` from hub to a cog target takes 4 (log 181-198); 13..20 applies to a hub target. Not tested: `CALL`, `RET`, conditional jumps and `DJNZ` from hub to cog.
Class search `grep -rnE "13\.\.\.20|13-20" deliverables/ai/P2 --include=*.yaml` (more than 200 hits, mostly the per-instruction CSV hub column of the J/T/DJ/RESI/RETI pages, which quote the hub column of the instruction table and name no target): the statements that give the figure for a hub-executed branch or CALLD without a target qualifier, 16 locations in 9 files: `language/pasm2/concepts/execution_modes.yaml:53`, `:61`, `:110` (the "not documented" line), `:114`; `language/pasm2/concepts/cog_hub_execution.yaml:297`, `:300`, `:325`; `architecture/interrupts.yaml:476`; `language/pasm2/concepts/event_interrupt_config.yaml:269`; `architecture/cog.yaml:139`; `language/spin2/constructs/inline_pasm.yaml:78`; `language/pasm2/jmp.yaml:17`; `language/pasm2/jmprel.yaml:12`; `language/pasm2/calld.yaml:75`, `:81`, `:87`. EF-152 and EF-153 settle these for `JMP #\` and an explicit `CALLD`; the other instructions' pages (`call.yaml`, `ret.yaml`, the conditional jumps, `calla.yaml`) are not settled.
**Proposed correction:** the 16 locations add that a branch executed from hub to a cog or LUT target takes 4 clocks (`JMP #\`, `CALLD`), 13...20 to a hub target, with EF-152 and EF-153; `execution_modes.yaml:110`'s "not documented" clause is replaced by the figure.

### F-659 — pages say a clock count for the interrupt branch is "not documented"; EF-153 and EF-154 measure 4 to a cog ISR and 13..20 to a hub ISR — `CONFIRMED` (found 2026-11-12, EF-153, EF-154)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-153: a `TRGINT1` interrupt branch taken one instruction after the trigger costs 4 clocks to a cog ISR and 13..20 to a hub ISR, the same figures as an explicit `CALLD` to the same place, whether the main code runs from cog or hub. EF-154: a `CT1` event reaches a cog ISR 8 or 9 clocks after its target, with the branch costing 4. The return (`RETIx`) was not measured (RETIn is not measured by design).
Class search `grep -rnE "clock count for the interrupt branch|entry_overhead|no clock count|Not documented as a clock count" deliverables/ai/P2 --include=*.yaml`: 12 locations in 4 files, settled for the branch (not the return): `architecture/interrupts.yaml:75`, `:475`, `:476`, `:485`, `:486`, `:497`; `language/pasm2/concepts/event_interrupt_config.yaml:268`, `:269`; `architecture/event_system.yaml:54`, `:55`, `:532`; `architecture/cog.yaml:139`. `:476`, `:269` and `:139` are also in F-658. `architecture/cog_attention.yaml:315` (the attention interrupt's entry latency) is settled for a cog ISR by F-690 (EF-204: the ISR's first GETCT reads 8 to 9 clocks after the COGATN's start). `event_system.yaml:60` (the wait-release latency, "Not documented as a clock count") is settled by EF-422, below; EF-153, EF-154 and EF-204 do not measure it.
EF-422 (2026-12-22, "2026-12 from-Chip last bench", VO-J-205) settles `event_system.yaml:60`: from the start of the instruction that makes the event to the start of the instruction after the wait, `WAITSE1` on a pin edge took 14 clocks, `WAITPAT` on a pin 13, `WAITATN` 4, `WAITXFI` the streamer command's clocks + 6, the same at every wait start tried before the event, with and without a `SETQ` timeout; a wait entered with its flag already set took 2 (pin driven by another cog, pad delay included in the 14 and 13; `WAITCT2` ends at target + 4, EF-284). Class search: follow-on `CLASS-SEARCH.md`, EF-422.
**Proposed correction:** the 12 locations state the measured branch cost (4 to a cog ISR, 13..20 to a hub ISR, EF-153) and the CT1 event figure (8 or 9, EF-154, ADD-aligned targets, cog ISR); the return time stays as the CALLD/RETIx table figure. `event_system.yaml:60` states the four figures, the 2 clocks for a flag already set and `WAITCT`'s target + 4, and says that code needing an exact count for another source or selector reads `GETCT` after its wait and times from that.

### F-660 — pages say "any other automatic save" and "whether an interrupt branch clears its source's event flag" are not documented; EF-155, EF-159 and EF-160 measure both for INT1 — `CONFIRMED` (found 2026-11-12, EF-155, EF-159, EF-160)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-159: an INT1 branch starts the ISR with C and Z from IJMP1 bits 31 and 30 and stores the main code's C, Z and next-instruction address in IRET1 as `{C, Z, 10'b0, PC[19:0]}`; `RETI1` restores C and Z. EF-160: over the items tested (Q, PA, PB, PTRA, PTRB, one cog register, the 8-level stack, a QMUL started before the branch, the INT flag, the FIFO read position in cog main) the branch and `RETI1` save and restore only C, Z and PC. EF-155: in an INT1 ISR entered on event 14 the attention flag still reads 1; the CT1 flag is a level, so whether the branch clears it cannot be separated. Not tested: INT2/INT3, hub-main FIFO, the debug interrupt.
Class search `grep -rnE "any other automatic save|automatic save of|branch clears its source|interrupt branch clears" deliverables/ai/P2 --include=*.yaml`: 6 locations in 2 files settled for INT1 and the items listed: `architecture/interrupts.yaml:68-69`, `:450-451`, `:457`, `:458`; `language/pasm2/concepts/event_interrupt_config.yaml:188`, `:279`. Not settled: `architecture/debug_interrupt.yaml:75` (the debug interrupt's save).
**Proposed correction:** the 6 locations state the INT1 branch saves C, Z and the return address only, over the tested items, and does not clear the attention flag (CT1 not separable), citing EF-155, EF-159, EF-160; the debug interrupt line is untouched.

### F-661 — pages say "interrupts are ignored during REP looping"; EF-157 shows an interrupt raised inside a REP block is held to the end of the block, not lost — `CONFIRMED` (found 2026-11-12, EF-157)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-157: 20 `TRGINT1`s inside a `REP #2,#20` block, in cog and in hub, gave one ISR starting 4 clocks after the block's end with IRET1 at the first instruction after it; a `CT1` target inside a cog `REP #1,#60` gave no ISR inside and one 4 clocks after (the CT1 level flag cannot separate held from raised again). The literal reading of SD:775 ("Interrupts will be ignored during REP looping", lost) is contradicted; `rep.yaml:20` and `rep_instruction.yaml:67` ("any pending interrupt is allowed to branch") agree. The debug-interrupt clause was not measured.
Class search `grep -rnoiE "ignored during REP|interrupts? (are )?ignored|shielded from interrupts" deliverables/ai/P2 --include=*.yaml`, narrowed to REP: 8 locations in 4 files make the "ignored" statement: `language/pasm2/rep.yaml:19`; `language/pasm2/concepts/rep_instruction.yaml:11`, `:58`, `:66`, `:86`, `:199`; `architecture/cog_state.yaml:180`; `language/pasm2/idioms/loop-control.yaml:77`; the citations `rep_instruction.yaml:209`, `:213` and `loop-control.yaml:79` quote the Silicon Doc and stay. EF-157 settles the 8 (for non-debug interrupts). The "shielded from interrupts" lines (`rep.yaml:19`, `rep_instruction.yaml:66,88,134,144`, `special_registers.yaml:65`, `cordic_solver.yaml:124,131`, `register_indirection.yaml:104,152`, `interrupts.yaml:563`, `crcnib.yaml:18`, `stalli.yaml:37`) are consistent with "held" and are not settled for debug interrupts.
**Proposed correction:** the 8 locations say a pending interrupt is held until the REP block ends and then branches (EF-157), and stop saying "ignored"; the non-stallable debug-interrupt clause is attributed to the Silicon Doc (SD:1189).

### F-662 — pages say the cost of REP's hidden jump in hub execution, and a REP loop's total cycles, are "not documented"; EF-151 measures them for 1- and 4-NOP bodies — `CONFIRMED` (found 2026-11-12, EF-151)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-151: a `REP` over one or four `NOP`s executed from hub costs per extra iteration the same as the same body as a `DJNZ` loop: 16 clocks (1 NOP) and 24 (4 NOPs), so the hidden jump costs 14 and 16 clocks; cog REP adds no jump (2 clocks per NOP). Not tested: other bodies, lengths and counts, the first iteration, register counts.
Class search `grep -rnE "hidden jump|cost of the hidden|total cycles for a REP|timing of REP" deliverables/ai/P2 --include=*.yaml`: 20 lines name the hidden jump and two more (`rep_instruction.yaml:78`, `:164`) ask for a REP timing; 4 of the 22 state a cost as "not documented", settled for the measured bodies: `language/pasm2/hubexec.yaml:31`; `language/pasm2/concepts/execution_modes.yaml:68`; `language/pasm2/concepts/rep_instruction.yaml:78`, `:164`. The other 18 (`cog_hub_execution.yaml:8,34,82,103,150,183,334,339,377`, `rep_instruction.yaml:9,55,73,77`, `loop-control.yaml:13,79`, `execution_modes.yaml:177`, `p2-architecture-mental-model.yaml:51`, `hubexec.yaml:48` and the sources) describe the jump without a cost and are not wrong; they may cite the figure.
Two more lines (audit S0314, S0315; the search above missed them because the phrase breaks across lines): `language/pasm2/idioms/loop-control.yaml:58-59` ("Not documented: the cost of that jump") and `:77-78` ("Not documented: the timing of REP against DJNZ").
**Proposed correction:** the 6 "not documented" lines state the hub per-iteration cost for the measured bodies (EF-151) and that cog REP adds none; nothing is stated for other bodies. `loop-control.yaml:77-78`: "In cog or LUT code REP adds no clocks per pass; in hub code a 1-`NOP` and a 4-`NOP` body cost the same per pass under REP as under `DJNZ` (EF-151)."

### F-663 — pages say nested REP in hub/LUT, SKIPF and EXECF under call forms, SKIP across a REP, and SKIPF in hub under other patterns are "not documented"; EF-162, EF-164, EF-165 and EF-166 measure them — `CONFIRMED` (found 2026-11-12, EF-162, EF-164, EF-165, EF-166)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-162: a REP block containing a second REP runs the inner and drops the outer, in cog, hub and LUT, also when the inner ends on the outer's last instruction and when it is one instruction (not tested: deeper nesting, count 0 inside, the inner REP as the outer's first instruction). EF-164: a SKIP pattern started before `REP #2,#4` is consumed one bit per instruction encountered, in cog and hub, and `SKIP #1` inside applies on every pass (SKIPF across REP read a count matching no model: unexplained, not an entry). EF-165: under SKIP, SKIPF and EXECF with pattern `%1001`, a not-skipped `CALL`, `CALLPA` or `CALLPB` suspends the pattern for its subroutine and `CALLA`, `CALLB`, `CALLD PA` do not (cog, absolute forms, one call per pattern). EF-166: SKIPF in hub follows its pattern exactly like hub SKIP, 26 clocks for five 12-slot patterns; cog SKIPF costs 26, 14, 20, 12, 14.
Class search `grep -rnE "Not documented" deliverables/ai/P2/language/pasm2/concepts/{rep_instruction,instruction_skipping,skipf_branching}.yaml deliverables/ai/P2/language/pasm2/{skip,skipf,execf,rep}.yaml deliverables/ai/P2/architecture/cog_state.yaml`, read for REP/SKIP content: 6 locations in 5 files, settled as stated: `language/pasm2/concepts/rep_instruction.yaml:64` (hub/LUT nested, ends on last, single instruction; its "count of 0" clause not settled); `language/pasm2/concepts/instruction_skipping.yaml:85` (SKIPF and EXECF settled; hub, relative call forms and a second call not); `:112` (SKIP settled, SKIPF across REP not); `language/pasm2/concepts/skipf_branching.yaml:74` (SKIPF and EXECF settled); `language/pasm2/skipf.yaml:20` (settled for the five patterns of EF-166); `architecture/cog_state.yaml:165` (SKIPF and EXECF settled). Not settled: `instruction_skipping.yaml:118` (what a plain JMP does to the pattern).
**Proposed correction:** each location states the measured behaviour with its EF id, and in place of the untested remainder the forms that are right under every reading: "in a `SKIPF` sequence use an absolute `CALL #\address` where the instruction after the `CALL` might be skipped, and do not skip the first instruction after an absolute branch (SD:889-891); do not combine `SKIP` or `SKIPF` with `REP`, or nest `REP`; end a skip pattern before a `JMP`."

### F-664 — 44 span-instruction pages say a SETQ separated from the instruction by other instructions is "not documented"; EF-138 measures that it is not applied — `CONFIRMED` (found 2026-11-12, EF-138, EF-139)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-138: a `SETQ #3` followed by one, two or four executed `ADD`s, by a cancelled `ADD` or by a `SKIP`-skipped `ADD`, then a `DIRx`/`OUTx`/`FLTx`/`DRVx`/`BITx`/`WRPIN`/`WXPIN`/`WYPIN`/`AKPIN` with an immediate operand, is not applied: the span covers one pin or bit (44 of 44 instructions), and Q still reads 3 afterwards. EF-139: `RDLONG` after a separated `SETQ #3` transfers one long, Q still 3. Cog execution, one Q value, `ADD f_n,#1` as the separating instruction. Not measured: an ALTx between SETQ and a span (the pages say it keeps the override, sourced to the PASM2 manual pp.38-39; EF-067 shows ALTD passes Q to a block RDLONG), register operands, other separating instructions. EF-212 (Visit 1B) extends EF-139 to the block read: a `SETQ #7` placed before a `NOP`, before `NOP` + `WAITX #1`, or before a no-wait `RDFAST` + `WAITX #12` did not make the following `RDLONG` a block read (one long read, 128 of 128 trials each); it tested neither ALTx, AUGS nor AUGD between, nor `SETQ2`, and measured the block use, not Q's value.
Class search `grep -rnE "SETQ separated|separated from [A-Z]+ by other instructions|a SETQ$" deliverables/ai/P2/language/pasm2 --include=*.yaml`: 44 pages, 88 lines (the description clause, then the source/note clause; `page description-line/note-line`), all settled for the `ADD`/cancelled/skipped separators with an immediate operand: `dirl` 4/27, `dirh` 28/42, `dirc` 29/43, `dirnc` 20/52, `dirz` 28/48, `dirnz` 20/53, `dirrnd` 22/58, `dirnot` 20/53; `outl` 20/51, `outh` 28/41, `outc` 28/41, `outnc` 20/51, `outz` 28/41, `outnz` 20/51, `outrnd` 24/53, `outnot` 21/54; `fltl` 20/56, `flth` 28/49, `fltc` 29/50, `fltnc` 21/57, `fltz` 29/50, `fltnz` 21/57, `fltrnd` 25/61, `fltnot` 23/59; `drvl` 25/58, `drvh` 32/56, `drvc` 27/51, `drvnc` 20/55, `drvz` 28/50, `drvnz` 28/52, `drvrnd` 25/61, `drvnot` 22/57; `bitl` 18/34, `bith` 18/29, `bitc` 12/21, `bitnc` 4/31, `bitz` 12/21, `bitnz` 4/31, `bitrnd` 22/55, `bitnot` 5/35; `wrpin` 22/32, `wxpin` 19/31, `wypin` 20/57, `akpin` 5/33. Related, not a "not documented" line: `language/pasm2/concepts/special_registers.yaml:56-58` (`span_override`, `persistence`) does not say the override reaches only the instruction immediately after the SETQ although Q persists; `setq.yaml:25` and `setq2.yaml:52` carry the persistence list.
**Proposed correction:** the 88 lines replace "a SETQ separated from X by other instructions is not documented" with the measured statement (not applied for executed, cancelled and skipped separators, immediate operand, Q unchanged), cite EF-138 beside the PASM2 Manual's own condition, which 26 of these pages' manual sections state ("unless a SETQ instruction immediately precedes the … instruction", `pasm2-manual-text-2026-11-27.txt:952` to `:3272`), drop the source-line clause "a SETQ separated by other instructions is in no source", which that sentence makes wrong, and keep the ALTx clause and the register form as they stand; `special_registers.yaml:56-58` gains the same sentence. Any served "SETQ immediately before the transfer" wording that follows EF-212 must carve out ALTx, AUGS and AUGD, which keep the block transfer (`rdlong.yaml:22`, `wrlong.yaml:23`, `wmlong.yaml:23`, `concepts/setq_block_ops.yaml:19-26`, EF-067); `muxq.yaml:92` and the Q-persistence lines (`setq.yaml:25`, `setq2.yaml:52`) concern Q's value, which EF-212 did not test, and are adjacent only.
**Re-run update (2026-12-16):** the WRPIN / WXPIN / WYPIN / AKPIN arms of EF-138 ran on P32–P39, so they are partly superseded by EF-269 (P16–P23: 20 of 20 NOT TAKEN, Q still 3); the `DIRx` .. `BITx` arms of EF-138 stand (P0–P7). Re-ground the WRPIN / WXPIN / WYPIN / AKPIN part on EF-269; no wording change. Read EF-269's class, not its mask (the program's header says masks are relative, the DIRx..DRVx family prints absolute bits).

### F-665 — pages say only ALTD was tested between SETQ and a block transfer, and that AUGS and AUGD are "not tested"; EF-131, EF-134, EF-135 and EF-199 test ten more ALTx, WMLONG and LUT kinds, and AUGS/AUGD forms — `CONFIRMED` (found 2026-11-12, EF-131, EF-132, EF-134, EF-135, EF-199)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-131: with `SETQ #3` before any of `ALTR`, `ALTB`, `ALTSN`, `ALTSB`, `ALTSW`, `ALTI`, `ALTS`, `ALTGN`, `ALTGB`, `ALTGW` and `RDLONG …,ptra++`, all four longs transfer and the pointer steps +4, not +16 (D-side ALTx aim the block, S-side substitute `ptrb++` and PTRB steps +4). EF-132: the N = 0 forms redirect D or replace S. EF-134: ALTD with `WRLONG`, `WMLONG` (cog), and `RDLONG`/`WRLONG`/`WMLONG` (LUT, `SETQ2`) at `ptra++`: four longs at the ALTD target, +4. EF-135: an AUGS (`ptra++[##24]`, `##H_ABS`) or an assembler-inserted AUGD (`wrlong ##FILL_V, ptra++`) between SETQ and the transfer leaves the four-long count intact, +24 and +4. EF-199 (Visit 1B) runs the hand-written `AUGD`: after `SETQ #3`, `AUGD #n`, `RDLONG …, ptra++` (the RDLONG has no `#D`, so the AUGD stays pending) and a `WRLONG #imm` probe, the four target longs landed at the intended region and PTRA stepped +4 (3 fresh cogs of 3), and the three longs after the probe long also hold the probe's value (record slots 9..11, each `$1357_9AAA`); no other region changed. The entry gives where, not how: the three extra longs are recorded and unexplained, and no served page mentions them (`augd.yaml:22` says only that the Q value passes through to the next instruction). Not tested: other ALTx with other pointer forms, other instructions between the RDLONG and the probe, how long after the AUGD the effect lasts, an AUGD with a transfer that has an immediate `#D` (EF-135 covers the fill: no spill), two AUGD in a row, `SETQ2`, blocks other than 4, hub execution, two instructions between, N fields other than 0.
Class search `grep -rnE "only ALTD|not tested|no test covers AUGD|ALTI itself|measured for RDLONG/WRLONG" deliverables/ai/P2/language/pasm2 --include=*.yaml`, narrowed to the block-step errata: 9 locations in 5 files: `language/pasm2/augd.yaml:58`, `:61`; `language/pasm2/augs.yaml:69`; `language/pasm2/concepts/setq_block_ops.yaml:33`, `:139`; `language/pasm2/alti.yaml:27`, `:30`, `:31`; `language/pasm2/wmlong.yaml:24`. Settled: `augs.yaml:69`, `alti.yaml:27,30,31`, `wmlong.yaml:24`, `setq_block_ops.yaml:33,139`; `augd.yaml:58,61` settled for the assembler-inserted AUGD (EF-135) and now for one hand-written sequence (EF-199: `SETQ #3`, `AUGD`, `RDLONG …, ptra++`, step +4, four longs transferred); the `augd.yaml:58` clause "no test covers AUGD" is stale.
**Proposed correction:** the 9 locations name the ten ALTx, the five transfer kinds and the AUGS/AUGD cases as tested (EF-131, EF-134, EF-135, EF-199); `augd.yaml:58` replaces "no test covers AUGD" with the EF-199 sequence and gives the form for code: "between `SETQ` and a block transfer put the `##` immediate on the transfer itself (EF-135), never a hand-written `AUGD`: one wrote three extra longs (EF-199)."

### F-666 — the errata text says an intervening ALTx/AUGS/AUGD changes the pointer step only; EF-133 and EF-135 show the transfer address also reverts for the pre-modify forms and the `[##n]` index override is cancelled — `CONFIRMED` (found 2026-11-12, EF-133, EF-135)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-133: with `SETQ #3` then `ALTD` and a block `RDLONG` at `ptra--`, `++ptra`, `--ptra`, `ptrb++`, `ptrb--`, `++ptrb`, `--ptrb`: four longs transfer and the pointer takes the plain step; the post-modify forms read from the pointer, the pre-modify forms from the plain pre-modified address (long 17 and 15), not the block form's (20 and 12). The sources speak of the step only (SD:197-200; searched SD:197-216). EF-135: `rdlong …, ptra++[##24]` after `setq #3` steps +24 (the plain index), where `setq_block_ops.yaml:129` says the index is overridden by the number of longs.
Class search `grep -rnE "plain expression's own step|cancels the block-size|block-size PTRx delta|index is overridden" deliverables/ai/P2 --include=*.yaml`: 9 locations in 7 files state the step and say nothing of the address, or state the index override without the AUGS exception: `architecture/silicon_errata.yaml:36`; `language/pasm2/concepts/setq_block_ops.yaml:23-26`, `:129`, `:138`; `language/pasm2/setq.yaml:19`; `language/pasm2/rdlong.yaml:22`; `language/pasm2/wrlong.yaml:23`; `language/pasm2/wmlong.yaml:23`; `architecture/cog_state.yaml:73`. EF-133 settles the address omission for ALTD and the seven forms; EF-135 settles the `[##n]` exception at `:129`.
**Proposed correction:** the 9 locations add that the block address also reverts to the plain expression (pre-modify forms start at long +1 and -1, not the block's +N and -N), and `:129` adds that an AUGS between SETQ and the transfer cancels the index override (EF-133, EF-135), with the form for code: "with an ALTx between `SETQ` and a PTRx block transfer, use a post-modify PTRx form or set the pointer beforehand."

### F-667 — pages say the maximum block count and a LUT start outside `$000..$1FF` are "not documented"; EF-140, EF-141 and EF-142 measure the wrap — `CONFIRMED` (found 2026-11-12, EF-140, EF-141, EF-142)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-140: a block count above 511 neither stops nor masks: `SETQ2`/`SETQ` with x = 512 and x = 600 before a LUT read, a LUT write and a cog write move x+1 longs, the LUT or cog address wrapping from `$1FF` to `$000`. EF-141: a `SETQ2 #7` block starting at LUT `$1FC` wraps to `$000..$003`. EF-142: `ALTD` with a register holding `$204` before a `SETQ2 #3` block puts it at LUT `$004..$007` (D[8:0]). Not tested: x > 600, a cog `RDLONG` (it would write `$1F8..`), WMLONG, a hub range near the top of hub RAM.
Class search `grep -rnE "Not documented: (the )?maximum|maximum block|first_lut address" deliverables/ai/P2 --include=*.yaml`: 8 hits, 6 locations in 2 files settled: `language/pasm2/concepts/setq_block_ops.yaml:39`, `:49`, `:184`, `:207`, `:210`; `architecture/hub.yaml:131`. The hits at `architecture/cordic.yaml:13`, `:21` are another "maximum count" (CORDIC operations in flight), not in this class.
**Proposed correction:** the 6 locations state that the count is not limited at 511 (x+1 longs move for x = 512 and 600, the address wrapping at `$1FF`), that a LUT block wraps, and that an ALTD register supplies D[8:0], citing EF-140, EF-141, EF-142, with the form for code: "keep a block's count within the room left in cog or LUT RAM; one past it wraps at `$1FF`."

### F-668 — pages say whether a FIFO access delays a block write, the rate of SETQ2 + WRLONG, and a block's start-up clocks are "not documented"; EF-143 and EF-144 measure them — `CONFIRMED` (found 2026-11-12, EF-143, EF-144)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-143: with the streamer pulling the FIFO (`RDFAST #0` + `RFLONG` at one long per 2 clocks), a 64-long `SETQ RDLONG`, `SETQ WRLONG` and `SETQ2 WRLONG` block takes 48..72 clocks longer than idle at every FIFO start phase. EF-144: blocks of N = 1, 3..10, 16, 64 longs take N + c clocks (GETCT pair removed, SETQ included), c in 10..17 (hub-to-cog and hub-to-LUT read), 4..11 (cog-to-hub write), 5..12 (LUT-to-hub write): one clock per long, c depending only on (first-long slice - CT phase) mod 8. EF-144 reproduces EF-034's `setq8` = 2 clk/long as an average, not a rate; no served page carries that figure.
Class search `grep -rnE "FIFO access to the same|clocks a block transfer spends|rate of SETQ2" deliverables/ai/P2 --include=*.yaml`: 5 locations in 3 files settled: `language/pasm2/concepts/setq_block_ops.yaml:84`, `:202`, `:208`; `architecture/hub.yaml:129`; `architecture/lookup_ram.yaml:243`.
**Proposed correction:** the 5 locations state that the FIFO delays block writes as it does reads (EF-143) and the N + c figures and ranges of EF-144.

### F-669 — 46 S-branch pages say a backward `##Label` is not documented and that only backward DJNZ has been run; EF-136, EF-137, EF-200 and EF-201 run all 46 — `CONFIRMED` (found 2026-11-12, EF-136, EF-137, EF-200, EF-201)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-136: in cog execution a backward `<instr> …,##label` (AUGS plus the instruction, 18-bit count, label 303 longs back) misses its label on 42 S-branch instructions other than `DJNZ` and lands in hub at PC plus the field taken positive, as `DJNZ` does (EF-107): the manual's "signed offset added to PC as-is" does not hold for the cog case. EF-137: in hub execution the same 42 land on their label. EF-200 and EF-201 (Visit 1B) run the last four, `JPAT`, `JNPAT`, `JXMT` and `JNXMT`, under set-ups that make each condition true (PAT: `SETPAT #1,#1` with P0 driven low then high then low; XMT: `XINIT` and a queued `XCONT` at a running NCO): in cog execution each misses its label and lands in hub at PC plus the field taken positive (`$0004_00C0` = `$1EF + $3FED1`), 46 of 46 with the other 42 and `DJNZ`; in hub execution each lands on its label (46 of 46). The near-form controls landed on their labels under the taken set-up and fell through under the not-taken one, 3 of 3 each; the XFI half of the XMT-set flag gate passed on a leftover, so only bit 10 has the clear-before, set-after proof. Not run: odd-byte landings, distances other than 303 longs back, forward `##`, a register S, LUT execution, the far form with a false condition.
Class search `grep -rnoE "only backward DJNZ has been run|have not been run" deliverables/ai/P2 --include=*.yaml`: 47 lines in 47 files (re-counted 2026-11-12; the earlier "48" was a miscount). `language/pasm2/concepts/branch_addressing.yaml:100` (`other_s_branches`) and the 42 pages' reason line, `language/pasm2/<page>.yaml:<line>`: line 45 `tjnz` `tjns`; 46 `jnqmt` `jint` `jnxro` `jnint` `jxro` `jqmt` `ijnz` `jxfi` `jxrl` `jatn` `jnxrl` `jnxfi`; 47 `jse3` `jnse4` `jnct1` `jnse3` `djnf` `jse2` `ijz` `jct1` `jse4` `jnse2` `jnse1` `jnatn` `jct2` `jct3` `jse1` `jnfbw` `jnct2`; 48 `tjf` `tjs` `djf` `tjv` `tjnf` `jnct3` `djz` `tjz`; 49 `jfbw`; 50 `callpb` `callpa` — all settled (43 lines by EF-136 and EF-137; line 46 of `jpat` `jnpat` `jxmt` `jnxmt` by EF-200 and EF-201, which makes the 47 lines of the 46 pages and `branch_addressing.yaml:100`). Not settled: `branch_addressing.yaml:98` (the register-S form "assembled only, not run", which no entry tested). `branch_addressing.yaml:97` (DJNZ) is reproduced as the control and stays.
**Proposed correction:** `branch_addressing.yaml:100` and the 46 reason lines state the measured result (cog: lands in hub at PC plus the 18-bit field taken positive; hub: lands on the label), cite EF-136, EF-137, EF-200, EF-201 and EF-107, and give the form for code in place of the untested remainder: "in cog and LUT code give an S-branch a `#label` within its 9-bit range; for a farther target branch around a `JMP`"; the manual's 20-bit statement stays attributed.

### F-670 — `cog_state.yaml` and `event_system.yaml` say the state after COGINIT with D[5] = 1, and several flags after a restart, are "not documented"; EF-145 to EF-149 and EF-214 to EF-216 measure them — `CONFIRMED` (found 2026-11-12, EF-145, EF-146, EF-147, EF-148, EF-149; extended 2026-11-12 by the P-K re-run, EF-214, EF-215, EF-216)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-145: after COGINIT with D[5] = 0 and 1 of a running cog, a stopped cog, a cog stopped twice, the cog itself and a running cog with no SETQ, DIRA, OUTA, DIRB, OUTB, C, Z, the STALLI mode and the INT1..3 selectors read as in a never-used cog; a pending skip pattern and a REP count likewise (running, stopped, self). EF-146: D[5] = 1 keeps PA, PB, Q, a LUT long and the CT1..3 targets; D[5] = 0 keeps the CT targets and the LUT long; the SETQ value goes to PTRA, not Q. EF-147: the hardware stack is not cleared by COGSTOP or COGINIT; one COGINIT of a running cog or itself adds one entry, COGSTOP then COGINIT two, two COGSTOPs then COGINIT three (the first holds C, Z and an address 0 to 2 longs from the site). EF-148: the Goertzel accumulators keep their totals across a D[5] = 1 restart (24 of 24 rows, control rows included). EF-149: after COGINIT INT, XRL, ATN, QMT read cleared and SE1..SE4, FBW, XFI, XRO read as before. EF-214 (P-K re-run): a pending AUGS and a pending AUGD queued in a running cog or a stopped cog are not seen by the new program after a COGINIT with D[5] = 0 or 1 (CLEARED in 8 of 8 cells; the constants Visit 1 got wrong are corrected); after a cog's own COGINIT neither was seen, AUGS and AUGD alike, and the cause is not separable (the SETQ is documented transparent, PM:1446, :1473; whether the start clears it or the COGINIT instruction takes it is not shown). EF-215: with D[5] = 0 the Goertzel accumulators keep their totals (20 of 20 restart rows). EF-216: the PAT flag (pin low-high-low into a SETPAT match) and the XMT flag (queued XCONT behind XINIT 256) read still set after a COGINIT of a running cog, a stopped cog and the cog itself, D[5] = 0 and 1 (12 of 12 restart rows each); XFI and XRO read kept again by a new route (a second observation of EF-149). Not tested: a start other than `$000`, other cogs, the CT1..3 flags (no reading by design: the flag is set again by its sensor before the first poll), pending ALT (the rig cannot measure it), STOP2 and NSQ for the event variants, AUGS/AUGD pending in hub execution, Goertzel in another cog.
Class search `grep -nE "Not documented|not documented" deliverables/ai/P2/architecture/cog_state.yaml deliverables/ai/P2/architecture/event_system.yaml` (re-run 2026-11-12 for this rewrite; every hit opened): in `architecture/cog_state.yaml`, 25 lines settled: `:59`, `:60` (C, Z), `:79`, `:80` (Q), `:96`, `:97` (stack: the counts 1, 2, 3 and the first entry's content; which of COGSTOP and COGINIT pushes a given entry is not separated), `:131`, `:132` (pending AUGS, EF-214), `:150`, `:151` (pending AUGD, EF-214), `:167`, `:168` (skip), `:183`, `:184` (REP), `:197`, `:198` (event flags: INT, XRL, ATN, QMT cleared; SE1..SE4, FBW, XFI, XRO, PAT and XMT kept; CT1..3 no reading, EF-149, EF-216), `:210` (selectors), `:224` (ALLOWI), `:310`, `:311` (PA, PB), `:354`, `:355` (DIR, OUT), `:371`, `:372` (CT targets), `:399` (Goertzel, D[5] = 1 and 0: EF-148, EF-215). In `architecture/event_system.yaml` 9 lines settled: `:104`, `:109`, `:114`, `:119` (SE1..SE4), `:124` (PAT, EF-216), `:129` (FBW), `:134` (XMT, EF-216), `:139` (XFI), `:144` (XRO); the cog-start note at `:77-78` ("Cleared" for events 0, 13, 14, 15; the other events' state "not documented") is in the same class and takes the same edit. Not settled: `event_system.yaml:89,94,99` (CT1..3: EF-216's rig cannot read them); `cog_state.yaml:114,115` (pending ALT: not measurable by the rig), `:325,326` (any COGINIT clearing a register), `:385`. Hits outside this class, not counted: `cog_state.yaml:49` (the legend of the cell), `:253,254` (IRET0), `:267` (SETLUTS enable in a stopped cog), `event_system.yaml:54,55,60,163-175,527,532`.
**Proposed correction:** the 34 lines (25 in `cog_state.yaml`, 9 in `event_system.yaml`) and the `:77-78` note state the measured values with their EF ids, scoped to cog 6, Rev C, the cases measured; the unsettled lines take the form that is right whatever a start leaves: "a started program sets every state it relies on: it clears the CT flags with `POLLCTn` or `ADDCTn` and writes a register before reading it." For `cog_state.yaml:131,132,150,151` the self-restart cell says "none seen, cause not separable", not "cleared"; the served `ended_by` already says SETQ does not affect a pending AUGS / AUGD (PM:1446, :1473), so the open item is the COGINIT instruction itself.

### F-671 — `cog_state.yaml:397` says GETXACC clears X and Y without condition; EF-190, EF-148 and EF-215 show it clears nothing outside a Goertzel burst — `CONFIRMED` (found 2026-11-12, EF-190, EF-148, EF-215; extends EF-069)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`deliverables/ai/P2/architecture/cog_state.yaml:397` `ended_by`: *"GETXACC clears X and Y. With a discrete XINIT, WAITXFI, GETXACC sequence the reads are running totals …"*. EF-190: `GETXACC` clears nothing in any of the seven non-Goertzel streamer command classes (read idle, one instruction after `XINIT`, about 100 clocks in, after the command; unchanged, with the baseline falling 8 C per class so the accumulator was carried through each command). EF-148: the accumulators keep their totals across a D[5] = 1 restart; EF-215 (P-K re-run, 2026-11-12): across a D[5] = 0 restart as well (20 of 20 restart rows), the idle read between the bursts clearing nothing. The sentence repeats the Silicon Doc (SD:1604, CSV:289 "clear accumulators"), which EF-069 already contradicts for the idle streamer.
Class search `grep -rnoEi "(clears?|cleared) (X and Y|the accumulators)|clear accumulators|captured? into holding registers" deliverables/ai/P2 --include=*.yaml`: the unconditional hit is `architecture/cog_state.yaml:397`; the others already carry the condition (`language/pasm2/getxacc.yaml:14-17`, `:26`, `:82`; `architecture/silicon_errata.yaml:82`; `architecture/streamer/overview.yaml:115`; `architecture/streamer/dds-goertzel.yaml:178`). `language/pasm2/xzero.yaml:30` is another statement.
**Proposed correction:** `cog_state.yaml:397` reads as `getxacc.yaml:26` does: cleared only while a Goertzel burst runs, an idle read keeps the total (EF-069, EF-148, EF-190, EF-215); `getxacc.yaml` and `silicon_errata.yaml` E4 may extend "non-Goertzel" to the seven classes (EF-190).

### F-672 — `getxacc.yaml` and the E5 erratum say a zero-term burst delivers the held last term and the reading then holds all N terms; EF-191 shows this is false for SINC2 — `CONFIRMED` (found 2026-11-12, EF-191, EF-192)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`deliverables/ai/P2/language/pasm2/getxacc.yaml:29` `last_term_lands_in_next_burst.effect`: *"A reading after a Goertzel burst of N clocks holds N-1 terms … A short zero-term burst (same mode, input enables S[15:12] clear) after the burst delivers it: the reading then holds all N terms and nothing spills into the next burst."* EF-191: after a SINC2 burst of N clocks the second stage holds C N(N-1)/2, an idle read keeps it, and a SINC2-mode zero-term burst adds the first stage N C on every clock (two 4-clock zero bursts after N = 64 added -4,864 each); only the next SINC1-mode zero burst adds it once and zeroes it. So for SINC2 the reading does not hold "N-1 terms" and a same-mode zero burst is not a delivery. EF-192: a `GETXACC` inside a running SINC2 burst zeroes the second stage and leaves the first running (agrees with `getxacc.yaml:64`). The statement stands for SINC1 (EF-070, EF-076).
Class search `grep -rnE "zero-term|all N terms|nothing spills|N-1 terms|last term" deliverables/ai/P2/language/pasm2/getxacc.yaml deliverables/ai/P2/architecture/silicon_errata.yaml deliverables/ai/P2/architecture/streamer`: 5 locations in 2 files state the delivery without a mode: `language/pasm2/getxacc.yaml:29`, `:77`, `:83`; `architecture/silicon_errata.yaml:94`, `:95` (`:95` names SINC1 only in its last sentence). `getxacc.yaml:30` (SINC2 corruption is separate) and `:32` (the helper is for SINC1) are correct as written.
**Proposed correction:** the 5 locations scope the N-1-term reading and the zero-term delivery to SINC1 and state that for SINC2 a same-mode zero burst adds the first stage on every clock (EF-191); EF-192 is cited at `:64`.

### F-673 — five debugger pages state the EF-057 effect as the debug interrupt live in the measuring cog; EF-187 and EF-188 do not reproduce it for an INIT-only debug interrupt and show a BRK in the read window moves the read — `CONFIRMED` (found 2026-11-12, EF-187, EF-188; EF-057's observation stands unreproduced)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-187: in two builds (debugger in cog 2, then cog 1) a measuring cog with the debugger enabled whose only debug interrupt was the INIT one at COGINIT, and that executed no BRK in a measurement, read the same Goertzel values as a cog without it: 518 of 518 compared values per build. EF-188: a `BRK` inside a Goertzel read window in a debug-enabled cog delays the read past the end of the burst (13,331 and 13,323 clocks at 2,000,000 baud) without changing the accumulator; the same `BRK` in a cog without the debugger is a 2-clock no-op. EF-057's 1,000,000-7,000,000 is neither reproduced nor disproved and its cause is not established (the original probe "crashed into the single-step debugger's memory dump", program unrecorded). Not tested: message traffic during a read, DEBUG()/BRK statements in the measuring cog beyond the control, other cogs and rates.
Class search `grep -rnE "1,000,000|DEBUG_COGS" deliverables/ai/P2 --include=*.yaml`, narrowed to the streamer-measurement claim: 5 locations in 5 files, each of which presents the live debug interrupt as the setting of the effect or advises restricting the mask: `language/spin2/debug-commands/debug-strategy-guide.yaml:130`; `language/spin2/constants/special-configuration-symbols.yaml:402-406`; `architecture/streamer/overview.yaml:185-192`; `architecture/streamer/pin-capture.yaml:160-162`; `architecture/debug_interrupt.yaml:396-397`. None is contradicted (each reports EF-057's observation, and `debug_interrupt.yaml:396` already says the mechanism is not documented); EF-187 and EF-188 are missing from all five.
**Proposed correction:** the 5 locations keep the EF-057 observation and the advice and add EF-187 and EF-188 beside it: an INIT-only debug interrupt read clean in two builds; a BRK in the read window moves the read. The pages stop short of naming debug-enable alone as the cause.

### F-674 — `op_rand.yaml` says the width of the `??` result is "not documented"; EF-169 measures a 32-bit result and the byte/word behaviour — `CONFIRMED` (found 2026-11-12, EF-169)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-169: Spin2 `??` on a long local returns XORO32's 32-bit result and leaves its new state; on a DAT byte and a DAT word it uses the zero-extended variable and the variable keeps the new state's low byte or low word (6 of 6 cases, neighbouring longs intact); the `??` and PASM results agree on 128 of 128. EF-101 had run a method local and an object VAR for three seeds.
Class search `grep -rnoE "width of the \?\? result" deliverables/ai/P2 --include=*.yaml`: 1 hit, settled: `language/spin2/operators/op_rand.yaml:14`.
**Proposed correction:** `:14` states the result is 32 bits wide, and that on a byte or word variable the zero-extended value is iterated and the low byte or word of the new state is stored back (EF-169).

### F-675 — `seussf.yaml` and `seussr.yaml` say the bit permutation is "not documented"; EF-170 measures both maps — `CONFIRMED` (found 2026-11-12, EF-170)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-170: `SEUSSF` and `SEUSSR` are affine permutations of the 32 bits, inverse to each other (`R(F(x)) = x` on 50 of 50 inputs), each returning `$1234_5678` to itself on the 32nd iteration; the maps and constants (c_F `$354D_AE51`, c_R `$EB55_032D`) were rebuilt from the printed single-bit outputs and predicted 17 of 17 check inputs each. The permutation tables are in the entry.
Class search `grep -rnE "bit permutation|SEUSS" deliverables/ai/P2 --include=*.yaml -l`: 2 files, both settled: `language/pasm2/seussf.yaml:15`; `language/pasm2/seussr.yaml:15`.
**Proposed correction:** both lines give the measured permutation and constant from EF-170 and the period of 32 from `$1234_5678`; "which bits are inverted on which iteration" is answered by the affine map.

### F-676 — `rgbsqz.yaml` says the value written to D[31] is "not documented"; EF-171 measures 0 — `CONFIRMED` (found 2026-11-12, EF-171)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-171: `RGBSQZ` writes D = `{15'b0, D[31:27], D[23:18], D[15:11]}` and the result's bit 31 is 0 (40 of 40 inputs, six of them with D[31] set).
Class search `grep -rnE "value written to D\[31\]|15'b0" deliverables/ai/P2 --include=*.yaml`: 1 "not documented" hit, settled: `language/pasm2/rgbsqz.yaml:14-16`.
**Proposed correction:** the clause states D[31] is written 0 (EF-171).

### F-677 — `alti.yaml` says what Dest[18] does outside %RRR = %101 is "not documented"; EF-172 measures that it is not used in four configurations — `CONFIRMED` (found 2026-11-12, EF-172)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-172: `ALTI` does not use the template's Dest[18] (I) outside %RRR = %101 in the four configurations tested ((a) %RRR = 000 with I = 1 before a register-S `MOV`; (b) I = 0 before an immediate-S `MOV`; (c) %RRR = 100 with I = 1; (d) %DDD alone with I = 1), the next instruction keeping its own I in all four; both controls (%RRR = %101 with I set and clear) held. Not tested: %RRR values 001..011, 110, 111, the Src mask-size fields.
Class search `grep -rnE "what Dest\[18\]|Dest\[18\] does" deliverables/ai/P2 --include=*.yaml`: 1 hit, settled for the four configurations: `language/pasm2/alti.yaml:43`.
**Proposed correction:** the clause states Dest[18] is not substituted outside %RRR = %101 in the four configurations tested (EF-172), with the form that is right for every %RRR: "when %RRR is not %101, set the template's Dest[18] equal to the next instruction's own I bit."

### F-678 — `augs.yaml` and `augd.yaml` say a second AUGS (AUGD) before the first is used is "not documented"; EF-173 measures that it replaces the first — `CONFIRMED` (found 2026-11-12, EF-173)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-173: a second `AUGS` (or `AUGD`) before the first is used replaces it (`AUGS A, AUGS B, MOV #5, MOV #7` gives `$5A5A_4005` and 7; `AUGD A, AUGD B` writes LUT `$10` `$5A5A_4005` and `$11` 7); an `AUGD` then an `AUGS` are independent.
Class search `grep -rnE "second AUG[SD] executes" deliverables/ai/P2 --include=*.yaml`: 2 hits, settled: `language/pasm2/augs.yaml:46-47`; `language/pasm2/augd.yaml:36-37`.
**Proposed correction:** both clauses state the replacement rule and the AUGD/AUGS independence from EF-173.

### F-679 — `rdlut`, `wrlut` and `lookup_ram` say the RDLUT/WRLUT register-S bits, PTRB/pre-increment/`--` forms and augmented S are "not documented"; EF-174 and EF-175 measure them — `CONFIRMED` (found 2026-11-12, EF-174, EF-175)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-174: `RDLUT`/`WRLUT` with PTRA, PTRB, an augmented index or a PTRx value outside 0..511 count lookup-RAM longs (scale 1) and use the low 9 bits of the address (38 cases + 5 controls; PTRA `$205`, `++` at `$1FF`, `[5]` at `$1FE`, `[-5]` at 2). EF-175: with a register S the address is S[8:0], the bits above ignored; an augmented `##` address uses its low 9 bits (`##$105`, `##$2105`). Not tested: other bit patterns than those listed.
Class search `grep -rnE "Not documented: (which bits of the register form|the PTRB|what (RDLUT|WRLUT) does with an augmented)|augmented S value" deliverables/ai/P2 --include=*.yaml`: 11 locations in 3 files, all settled: `language/pasm2/rdlut.yaml:34`, `:39`, `:45`; `language/pasm2/wrlut.yaml:34`, `:38`, `:41`; `architecture/lookup_ram.yaml:46`, `:130`, `:133`, `:155`, `:158`.
**Proposed correction:** the 11 locations state the scale-1 PTRx forms, the S[8:0] register form and the low-9-bit `##` form from EF-174 and EF-175, within the bit patterns measured.

### F-680 — `setluts` and `lookup_ram` say the timing of a write against a concurrent enable and other block sizes are "not documented"; EF-176 and EF-177 measure them — `CONFIRMED` (found 2026-11-12, EF-176, EF-177)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-176: a partner's `WRLUT` arrives in an enabled lookup RAM exactly when it starts 2 or more clocks after `SETLUTS #1` starts, and exactly when it starts fewer than 2 clocks after `SETLUTS #0` starts (+-1 clock; 3 of 3 repeats, one deterministic sweep). EF-177: `SETQ2` + `RDLONG` block loads of 1, 2, 3, 255, 256 and 512 longs at starts 0, 5, `$100`, `$1F0`, `$1FF` arrive whole in an enabled partner's LUT and change nothing else; a disabled receiver gets none.
Class search `grep -rnE "timing of a write against a concurrent enable|other block sizes" deliverables/ai/P2 --include=*.yaml`: 3 hits, settled: `language/pasm2/setluts.yaml:29`; `architecture/lookup_ram.yaml:85`, `:91`.
**Proposed correction:** the 3 locations state the 2-clock boundary (+-1) for enable and disable, and the block sizes measured, with EF-176 and EF-177.

### F-681 — `getqx`, `getqy` and `cordic.yaml` say the value of an empty CORDIC read after a different command, by GETQY, or before any result is "not documented"; EF-179, EF-180 and EF-181 measure it — `CONFIRMED` (found 2026-11-12, EF-179, EF-180, EF-181)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-179: an empty `GETQY` after a `QMUL` result was read, an empty `GETQX` after `QDIV` and an empty `GETQX` after `QSQRT` each return the last value read, in 2 clocks, with QMT set (one case each for QDIV and QSQRT). EF-180: after `QMUL`, `QSQRT 144` and a `GETQX` that read the root, `GETQY` returns 0 in 2 clocks with QMT clear (n = 1; 144 is a perfect square, so 0 cannot be told from a remainder). EF-181: the first `GETQX` and `GETQY` in a cog restarted by `COGSTOP`/`COGINIT` of the same cog are empty reads returning the previous program's last X and Y (one marker). Not tested: GETQY after QDIV or QVECTOR, GETQX after QVECTOR/QROTATE/QLOG/QEXP, a power-up baseline.
Class search `grep -rnE "value of an empty read|Not documented: the value of an empty" deliverables/ai/P2 --include=*.yaml`: 2 locations, settled for the cases listed: `language/pasm2/getqx.yaml:31-32`; `architecture/cordic.yaml:111`. `architecture/cordic.yaml:69` and `language/pasm2/getqy.yaml:30` are silent on GETQY after QSQRT (an omission, not a wrong line).
**Proposed correction:** the two clauses give the measured values for the cases listed, with the form for code: "read `GETQX`/`GETQY` only for results this cog's own command produced; do not use the value an empty read returns." `cordic.yaml:69` or `qsqrt.yaml` records the GETQY-after-QSQRT reading (0, one reading).

### F-682 — `cordic.yaml` and P2AN002 say why results are lost with hub operations in the fill/drain loops is "not established"; EF-182 matches the losses to a WAITX of equal period — `CONFIRMED` (found 2026-11-12, EF-182)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-182: in a CORDIC drain or fill, the results lost with a hub operation in the loop match those lost with a `WAITX` of the same mean period (7 of 9 operations; the two period-15 DRAIN operations have no rung); in the wait position none of six hub operations (intervals up to 17 clocks) lost a result, while `WAITX #40` (44 clocks) did. The equality is of mean period only; no clock model was derived. Not tested: other hub operations, other counts, hub-exec code. EF-206 (Visit 1B) re-ran the same program rebuilt (a 60,875-byte `.bin` against EF-182's 58,800; op-name strings and the INIT line at other hub addresses; the loop code and the operand address are not printed) and read other hub-operation costs: the wait-position intervals 4, 12, 6, 12, 6, 6, 15 against 4, 14, 8, 14, 8, 6, 17, the `WRLONG` and `WRBYTE` drain periods 14 against 15, and the DRAIN/FILL verdicts 9 of 9 AS THE WAITX against 7 of 9. A mismatch is a regression to investigate, not evidence the silicon changed, and no cause is established; the headline agrees in both builds (the wait position lost nothing in 6 of 6; `WAITX #40` lost results). So the per-operation intervals and periods are build-dependent and are not served as constants.
Class search `grep -rnE "why the results are lost|not why|results are lost" deliverables/ai/P2 --include=*.yaml`: 2 locations, settled to the extent of the equality: `architecture/cordic.yaml:37-38`; `application-notes/p2an002-cordic-for-real-work.yaml:110`.
**Proposed correction:** the two locations add EF-182's equality (a hub operation in the loop loses the results a `WAITX` of the same mean period loses; 7 of 9 operations in the EF-182 build, 9 of 9 in the EF-206 build) without stating a mechanism or a per-operation interval, and keep the rule "keep hub access out of both loops". No served line quotes EF-182's numbers, so EF-206 files no separate finding.

### F-683 — `qdiv.yaml` and `cordic.yaml` say the result for any other dividend whose quotient exceeds 32 bits is "not documented"; EF-183 and EF-184 measure 13 more cases and find no single rule — `CONFIRMED` (found 2026-11-12, EF-183, EF-184)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-183: `QDIV` with a numerator high long at or above the divisor follows none of WRAP (low 32 bits of the true quotient), SATURATE (`$FFFF_FFFF`) or the EF-116 pattern across 13 cases; five of the 13 return Q = `$FFFF_FFFF` with R = lo + S, two the EF-116 shape, six something else; in all 24 divides measured Q*S + R = the numerator's low long (mod 2^32). EF-184: in-range extremes (`{1,7}/2`, `{$FFFF_FFFE,$FFFF_FFFF}/$FFFF_FFFF`) and `QFRAC {0,1000}/3` are exact; `QFRAC` over 32 bits returns the same Q and R as `QDIV` in three cases. A post-hoc formula that fits 10 of 13 is not an EF claim and is not to be served.
Class search `grep -rnE "quotient over 32|quotient_over_32|exceeds 32 bits|Neither quotient" deliverables/ai/P2 --include=*.yaml`: 2 locations, settled: `language/pasm2/qdiv.yaml:118`; `architecture/cordic.yaml:56`. The statement "neither is `$FFFF_FFFF`" holds for those two cases and does not generalise (five more cases returned it). `qdiv.yaml:117` (divide by zero, EF-089) is consistent.
**Proposed correction:** both locations list the measured cases from EF-183, state that no single rule was found and that Q*S + R equals the numerator's low long, and no longer imply the two cases are the general shape.

### F-684 — `qvector.yaml` says the QVECTOR angle unit is "not documented"; EF-185 measures QROTATE's unit — `CONFIRMED` (found 2026-11-12, EF-185)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
EF-185: `QVECTOR`'s angle uses `QROTATE`'s unit (`$0000_0000..$FFFF_FFFF` = 0..360 degrees, counter-clockwise from +X): six points gave `$0`, `$4000_0000`, `$8000_0000`, `$C000_0000`, `$2000_0000`, `$A000_0000`; a (300,400) round trip was exact.
Class search `grep -rnE "angle unit" deliverables/ai/P2/language/pasm2 --include=*.yaml`: `language/pasm2/qvector.yaml:60`, `:67` are the "not stated" lines, both settled; `qrotate.yaml:27,93,103` give the QROTATE unit; the Spin2 `polxy.yaml:13`, `qsin.yaml:17`, `qcos.yaml:17`, `rotxy.yaml:16`, `concepts/cordic_solver.yaml:34,39` give units for other calls and are untouched.
**Proposed correction:** `:60` states the GETQY angle uses the QROTATE unit (EF-185); `:67` records that the unit is measured, not documented.

## Found designing the evidence-trust Visit-1 rigs (2026-11-11) — F-651 … F-653

F-651 and F-652 surfaced while building the bit-exact/CORDIC rig `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` (design: `engineering/analysis/2026-11-10-evidence-trust-v1-rig-design/po-design.md`); F-653 while building the E7-map rig `.../tests/test-evidence-trust-pc-e7-map.spin2` (design: `pc-design.md` in the same folder). The Visit-1 run of 2026-11-12 settled F-651 (EF-168) and F-652 (EF-178); the Visit-1B run of the same day measured F-653's followers (EF-207, EF-211) and did not settle it; the last from-Chip bench of 2026-12-22 settled it (EF-415, EF-428). The batch is held (header), so none is acted on yet.

### F-653 — `silicon_errata.yaml` E7 says a released write "is lost if another hub instruction follows", and the write pages say "if a hub read follows"; a write follower loses it too, and a second write to the same long leaves neither value — `CONFIRMED` (found 2026-11-11, the evidence-trust P-C rig design; followers measured 2026-11-12, EF-207, EF-211, and 2026-12-22, EF-415, EF-428)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`deliverables/ai/P2/architecture/silicon_errata.yaml:121` (E7 `effect`): *"a write is lost if another hub instruction follows"*. EF-086 (`engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md:1505-1507`): *"with a read-back following, 43 cells kept the target's old long unchanged — the write lost — and 21 released the read-back; with nothing following, all 64 landed"*. Before Visit 1B no measured case had a hub instruction other than a read following the released write.
EF-207 (Visit 1B): after a no-wait `RDFAST`, a `WRLONG` started 2 + 2k clocks later and followed at once by a `RDLONG` of the same long was lost in exactly the alignments where a `RDLONG` at that distance is released (43, 54, 61, 64, 48, 32, 16 of 64 for k = 0..6) and landed in all 64 from k = 7; with a `NOP` following instead of the read-back the write landed in all 64 at every k = 0..8 (that arm cannot separate "escaped" from "released, then landed"). EF-211: a waiting `WRFAST` + `WFLONG`, `LOCKNEW`, `LOCKRET`, `LOCKTRY`, `LOCKREL`, `COGINIT` and `COGSTOP`, issued 2 or 4..16 clocks after a no-wait `RDFAST`, showed no release in 224 trials per variant (11 of the 13 variants; for the `NOP`-follower form of `LOCKRET` and of `COGSTOP` a clean map cannot separate "escaped" from "released and done later"), and the waiting `RDFAST` form showed none; EF-211 states a follower after a released write was not tested. So the measured followers of a released write are a read-back of the same long (write lost) and a `NOP` (write not lost, or not separable); no other hub instruction was run after a released write, and E7's "another hub instruction follows" still generalises past the evidence. EF-211 also bears on which instructions E7 releases: none of the instructions above was released, which is a separate question from the followers (`rdfast.yaml:57` lists RDxxxx, WRxxxx, SETQ block and another RDFAST, and is not wider than that).
Class search `grep -rnE "another hub instruction follows|lost if (another|a) hub" deliverables/ai/P2 --include=*.yaml`: 2 locations: `architecture/silicon_errata.yaml:121` (the wide wording, this finding) and `language/pasm2/rdfast.yaml:66` ("lost if a hub read follows at once", which EF-207 settles as stated; the same narrow wording stands in `wrlong.yaml:26`, `wrword.yaml:19`, `wrbyte.yaml:17`).
**Followers after a released write (2026-12-22, "2026-12 from-Chip last bench", VO-J-200):** EF-415: at gap k = 3 a released `WRLONG` was lost in all 64 cells when followed at once by an `RDLONG` of another long, a `WRLONG` to another long, an `RDBYTE` of the same long, or `SETQ #7` and a block `RDLONG`; it landed in all 64 before `RFLONG`, as before `NOP`. EF-428: a second `WRLONG` to the same long, right behind the released one, left that long holding neither written value nor its old one: it held the value of the cog's last `WRLONG` before the two, which had gone to another long (256 of 256 at k = 3, 172 of 256 at k = 0). EF-428 also limits EF-415's printed sentence about the other long keeping its old value: that old value was the same one, so it does not show that the second write did not happen. So "lost if another hub instruction follows" holds for the hub reads and writes run, and "lost if a hub read follows" (`rdfast.yaml:66`, `wrlong.yaml:26`, `wrword.yaml:19`, `wrbyte.yaml:17`) is too narrow: a following write loses it too.
**Proposed correction:** the answer for code is the page's own workaround: after a no-wait `RDFAST`, start no hub instruction for 16 clocks (`WAITX #12` directly after it), or use the waiting `RDFAST` (D[31] = 0) (EF-088, EF-207). `silicon_errata.yaml:121` says a released write is lost if a hub read or write follows it (a read of the same or another long, a byte read, a `SETQ` block read, a write to another long), and that a second write to the same long leaves a value neither instruction wrote; the four instruction lines say "if a hub read or write follows". The E7 `rule` and `rdfast.yaml` lines add that a waiting `WRFAST`, `LOCK*`, `COGINIT` and `COGSTOP` showed no release in the tested configurations (EF-211).

### F-651 — the Spin2 and PASM2 pages name XORO32's algorithm "xoroshiro32+" and say its constants are not documented; EF-168 measures xoroshiro32++ [13,5,10,9] — `CONFIRMED` (found 2026-11-11, the evidence-trust P-O rig design; settled by the bench 2026-11-12, EF-168)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
Served name, 7 lines in 3 files (`grep -rniE "xoroshiro32" deliverables/ai/P2 --include=*.yaml`; each line read): `language/spin2/operators/op_rand.yaml:5`; `language/spin2/concepts/random_generation.yaml:11` and `:35`; `language/pasm2/xoro32.yaml:13`, `:17` (`name: "XORO32 (xoroshiro32+)"`), `:19`, `:90` (oneliner). It is the instruction CSV's wording (`engineering/ingestion/sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:413`, *"Iterate D with xoroshiro32+"*); the PASM2 manual (`:681`, `:4875`) and the datasheet (`:1557`) carry it; the Silicon Doc says only *"XORO32 improved"* (SD:69). Three further lines say the constants and the result/state computation are not documented, and EF-168 answers them: `language/pasm2/xoro32.yaml:25`, `language/spin2/operators/op_rand.yaml:130`, `language/spin2/concepts/random_generation.yaml:39`.
EF-168: XORO32 performs two xoroshiro32++ [13,5,10,9] steps on 16-bit words (state {s1,s0} = D[31:16],D[15:0]; result {second step, first step}); 128 of 128 values, 80 of 80 on five seeds out of sample, EF-101's 48 as control; the "xoroshiro32+" [14,2,7] form reproduces 0 of 128. The other seven models tried score 64, 8 or 0 of 128. The upstream documents stay as ingested (a source disagreement, not a served fact).
**Proposed correction:** the 7 name lines state xoroshiro32++ (constants [13,5,10,9], two steps per XORO32, the half order above), cite EF-168, and no longer take the CSV's name; the 3 "not documented" lines state the constants and the computation from EF-168.

### F-652 — `cordic.yaml` concludes the X and Y reads "advance independently"; EF-178 shows one held result per channel, with no queue — `CONFIRMED` (found 2026-11-11, the evidence-trust P-O rig design; settled by the bench 2026-11-12, EF-178)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`deliverables/ai/P2/architecture/cordic.yaml:105` `result_retrieval.read_order` ends *"In these orders the X reads and the Y reads advance independently."* (the only hit of `grep -rnE "advance independently" deliverables/ai/P2`). EF-115's four orders over two queued QMUL results do not separate independent queues from the documented model, hidden X and Y registers *"overwritten by the following result, if any"* (`engineering/ingestion/sources/p2-hardware-manual/p2-hardware-manual-text.txt:655`; `engineering/ingestion/sources/p2-datasheet/p2-datasheet-text.txt:925`). EF-178 ran the orders that separate them (X X Y Y, Y Y X X at N = 2; X X X Y Y Y, Y Y Y X X X at N = 3): in all four the channel read last returned only the latest arrival, repeated (0 independent, 4 one-held), and after `WAITX #400` N = 2..8 returned only the last result of the channel (hold depth 1). The word "queued" in the same context is not wrong but suggests queues: `architecture/cordic.yaml:104-105`, `language/pasm2/getqx.yaml:34`, `:36`, `language/pasm2/getqy.yaml:31`, `:33`. `cordic.yaml:130` and `:138` (a result not retrieved on time is overwritten) agree with EF-178. EF-178 also measures the fill sweep past 7: N = 8..12 lose the first N-7 results.
**Proposed correction:** the `:105` sentence is replaced by the accepted model (each channel keeps only the latest arrival; an unread result is overwritten by the next, QMUL, cog execution), cites EF-178, and the four "queued" lines say results are held, not queued; EF-053's fill limit gains the N >= 8 loss.

---

## Found by the contract-gaps sprint closeout (2026-11-10) — F-647 … F-650

Record: `engineering/history/sprints/2026-11-10-p2kb-contract-gaps-CLOSEOUT.md` §2.2. Stephen carried all four into the batch on 2026-11-10, with the batch held (header line above).

### F-650 — two served blocks carry no source line: `hub.yaml` `memory_map` and `special_registers.yaml` `random_generator` — `CONFIRMED` (found 2026-11-10, the contract-gaps closeout audit)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
1. `deliverables/ai/P2/architecture/hub.yaml:239-251` `memory_map` (boot-time and run-time ranges; $80000..$FBFFF empty on a 512KB part, reads $00; the debug save area $FFC00..$FFFFF) has no source in the block or above it. `language/pasm2/concepts/execution_modes.yaml:50` carries the Silicon Doc memory-map citation for the same facts.
2. `deliverables/ai/P2/language/pasm2/concepts/special_registers.yaml:68-72` `random_generator` says *"xoroshiro128** pseudo-random generator, true-random seeded at start-up, updated every clock"*. That is SD:187's wording (`engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt:187`), but the entry cites nothing; the seeding detail is SD:2854.
**Proposed correction:** cite the Silicon Doc sections on each block (memory map; OVERVIEW and HUBSET "Seeding the Xoroshiro128** PRNG"), checking every range in `memory_map` against the source as it is cited; a range no source states is removed.

### F-649 — `fit.yaml` says FIT errors when the address reaches the limit, as compiler-verified; pnut-ts errors only above it, and the hub-address form is not stated — `CONFIRMED` (found 2026-11-10, the closeout's MATCH-sample re-read, range-8:117)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`deliverables/ai/P2/language/pasm2/fit.yaml:35` *"Generates an assembly error if the current address reaches/exceeds the limit"* (in a notes list whose `:33` says compiler-verified); `:4` says *"Generates error if current address exceeds specified limit"*. Measured 2026-11-10 with pnut-ts: `ORG` + four longs + `FIT 4` assembles, `FIT 3` errors *"Cog address exceeds FIT limit"*; `ORGH $400` + four longs + `FIT $410` assembles, `FIT $40F` errors *"Hub address exceeds FIT limit"*. SD:5602-5604: *"FIT cog_or_hub_address / Make sure cog code fits within cog or hub address."* The page's examples and common limits are cog and LUT only. A thinner second page, `language/spin2/assembly-directives/fit.yaml` ("FIT limit", one example), also serves FIT.
**Proposed correction:** `:35` says the error is raised when the address exceeds the limit, and FIT at exactly the limit assembles; the page states FIT takes a cog or hub address (SD:5602-5604) with a hub example. Record the two probe programs as a CP in `COMPILE-PROOFS.md`. Decide the second page's role by the one-canonical-home rule (point it at `pasm2/fit.yaml`, or fold it). Then mark range-8:117 in the walk, and write the "Sample MATCH rows re-read" section into range-5..8 from the closeout record.

### F-648 — `spi-flash-boot.yaml` says the ROM reads flash into cog 0's registers; the Silicon Doc loads it into hub $00000 first, sums it there, then copies it to the cog — `CONFIRMED` (found 2026-11-10, the contract-gaps closeout; walk row range-7.md:111 left PARTIAL)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
`deliverables/ai/P2/architecture/boot-rom/spi-flash-boot.yaml:45-47` `phase_1_rom_booter.read_operation`: `flash_address_range: "$000000..$0003FF (first 1KB = 256 longs)"`, `destination: "Cog 0 register space $000..$0FF"`. SD:4800-4803 (`engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`): *"Load the first 1024 bytes (256 longs) from SPI into the hub starting at $00000. Compute the 32-bit sum of the 256 longs. If the sum is "Prop" ($706F7250): Copy the first 256 longs from hub into cog registers $000..$0FF."* The hub copy at $00000..$003FF is not stated.
**Proposed correction:** the read lands in hub $00000..$003FF; the "Prop" sum is computed there; on a match the 256 longs are copied into cog 0 registers $000..$0FF. Check `on_success` against SD:4804-4812 (the P60 pull-up and 100 ms serial-window branches) in the same pass. Then close walk row range-7.md:111.

### F-647 — `setq_block_ops.yaml`'s `ptrx_with_block_transfers` was to be linked from the errata entries; nothing links it — `CONFIRMED` (found 2026-11-10, the contract-gaps closeout; plan §3 commitment, «#448»)
> **KB decision:** in batch v1.26.1
The batch is held (header); rewrite the version here when Stephen picks it.
The block exists at `deliverables/ai/P2/language/pasm2/concepts/setq_block_ops.yaml:128` (SD:3283-3298; EF-067). The plan (`engineering/history/sprints/P2KB-CONTRACT-GAPS-SPRINT-PLAN.md` §3) says it is *"linked from the errata entries"*. The key name occurs in no other file; the errata block at `setq_block_ops.yaml:19-30` does not name it; `architecture/silicon_errata.yaml:39` (`intervening_altx_augs_augd_cancels_ptrx_block_delta`) relates only the file. «#448»'s CLOSED line does not record dropping the link.
**Proposed correction:** the errata entries in `setq_block_ops.yaml` and `silicon_errata.yaml` name `ptrx_with_block_transfers` as the normal behaviour the erratum cancels (the related link stays a full path, Sacred Rule #7).

---

## Found by the v1.26.0 impact survey (2026-11-10) — F-646

### F-646 — v1.26.0 removed the lock-ordering advice as unsourced from two files; six other places still serve it — `CONFIRMED` (found 2026-11-10, the v1.26.0 impact survey, P2AN007 check)
> **KB decision:** in batch v1.26.1
The batch is the evidence-trust sprint's KB release (plan §5, traps); rewrite the version here when Stephen picks it.
v1.26.0 deleted `spin2_cog_management.yaml`'s anti-pattern `deadlock_wrong_order` (*"Always acquire locks in the SAME ORDER (e.g., ascending)"*) and `architecture/locks.yaml`'s `ordered_acquisition` practice and *"Always acquire locks in ascending order"* comment (`git diff v1.25.5 v1.26.0` over both; manual-reach row "Lock deadlock claim removed as unsourced"). The same class is still served at:
- `language/spin2/methods/locktry.yaml:61-79` — anti-pattern `deadlock_lock_ordering`, *"ALWAYS acquire locks in the SAME ORDER (e.g., ascending by lock ID)"* (the twin of the one removed);
- `language/spin2/methods/locktry.yaml:148`, `:150` — *"Acquire multiple locks in consistent order to prevent deadlock"*, *"Consider timeout to detect deadlocks"*;
- `language/spin2/methods/lockrel.yaml:39` — *"Critical to release locks to prevent deadlock"*;
- `language/pasm2/locktry.yaml:56` — comment *"Acquire multiple locks in order (prevent deadlock)"*;
- `language/pasm2/concepts/multi_cog_synchronization.yaml:350-358` — a `deadlock` mechanism block (A takes 1 then 2, B takes 2 then 1); `architecture/locks.yaml` kept a comparable take-A-then-B, release-and-retry example in v1.26.0, so this one may be a mechanism and not advice;
- `application-notes/p2an007-data-structures-new-facilities.yaml:168` — names *"deadlock ordering"* as content of `architecture/locks.yaml`, which no longer carries it.
**Proposed correction:** apply v1.26.0's decision to the whole class in one pass: the advice and the anti-pattern twin go, a mechanism block is kept only if it states what the hardware does without advice, and the P2AN007 companion's line stops naming content that is gone. **Affects:** P2AN007 master `P2AN007.md:281` (*"The knowledge base lock model spells this out"*) and the Assembly and deSilva rows already in `P2KB-CONTRACT-GAPS-MANUAL-REACH.md` — manual-side, at each document's next pass.

---

## Found by the Control add-on re-extraction (2026-11-10) — F-644, F-645

### F-645 — `addon-control-board.yaml` gives the button resistor a purpose the guide does not, and serves an unsourced weak-low recipe — `CONFIRMED` (found 2026-11-10, the evidence-trust plan's gate audit round 2)
> **KB decision:** in batch v1.26.1
The batch is the evidence-trust sprint's KB release; rewrite the version here when Stephen picks it.
1. `deliverables/ai/P2/hardware/addon-control-board.yaml:18-19` `description`: *"each active-high tactile push switch has a 470 ohm series resistor **so the I/O pin reads high** while the button is pressed."* The guide gives the resistor's purpose as *"to allow the I/O pin to be driven low while the button is asserted"* (v2.0 p.2, `engineering/ingestion/sources/p2-eval-add-on-boards/p2-eval-add-on-boards-text.txt:60-64`). "Reads high while pressed" is right, and comes from "active-high", not from the resistor. Same paraphrase class as the extract defect F-344 closed.
2. The weak-low drive recipe at `:60`, `:64`, `:68`, `:72` (offset notes) and `code_patterns.spin2.initialization` `:108-110` is right, and carries no source. Parallax's Rev A schematic of the #64006-ES Accessory Set, sheet 6 "Control", gives it one (read 2026-12-22): each switch joins VIO_3V3 to its pin through one 470 ohm element of RN602, and nothing else is on the pin, so a released button leaves the pin undriven. (An earlier plan removed the recipe because no held source stated the released state; Stephen reversed that on 2026-12-21, the audit's Q3.)
**Proposed correction:** (1) the description says the buttons are active high and that each has a 470 ohm series resistor so the pin may be driven low while the button is held, as the guide says. (2) The recipe stays in all five places, with its reason and source: "a released button leaves the pin undriven: the switch joins the pin to VIO_3V3 through 470 ohm and the board has no pull-down (Parallax #64006-ES Accessory Set schematic Rev A, sheet 6), so give the pin a weak low drive (`P_LOW_15K`, OUT low, DIR high); a pressed button overrides it."

### F-644 — `addon-goertzel-touch.yaml` says the earlier Goertzel board differed only in its probe posts; the earlier guide's pin map differs at I/O 4, 5 and 6 — `CONFIRMED` (found 2026-11-10, the #64006 boards paraphrase sweep)
> **KB decision:** in batch v1.26.1
The batch is the evidence-trust sprint's KB release; rewrite the version here when Stephen picks it (the release gate's stale-decision check refuses it otherwise).
`deliverables/ai/P2/hardware/addon-goertzel-touch.yaml:43-46` `board_revision_note` says *"Pin map and function are otherwise consistent across editions"*, and `:51-53` `board_revisions.earlier_revision.difference` says *"Probe posts instead of touch switch pads. The guide states no other difference."* The older #64006-ES edition's Goertzel pin map gives I/O 4 *"Scope Turret - Signal X"*, I/O 5 *"Scope Turret - Signal Y"*, I/O 6 *"Green LED with 1 kΩ series resistor. Assert high to light."* and describes *"a green activity LED"* (`engineering/ingestion/sources/p2-eval-add-on-boards/p2-eval-add-on-boards-2020-edition-ocr-text.txt:163, 171-173`); v2.0 gives I/O 4 *"Switch pad (Left)"*, I/O 5 *"Switch pad (Right)"*, I/O 6 *"Switch pad common reference"* (`…-text.txt:310-314`). The v2.0 Revision History names only the pads (`…-text.txt:409-410`), which is what the YAML's "the guide states" leaned on. I/O 0–3 and 7 match.
**Proposed correction:** `earlier_revision.difference` states the probe posts **and** the three offsets that differ (4 and 5 = scope probe posts X and Y; 6 = a green LED, assert high to light); `board_revision_note` drops "otherwise consistent". Both name the earlier edition as the #64006-ES set guide, without the "2020" label (that label rests on the PDF's export date; see the add-on boards extraction audit). The extract `boards/addon-goertzel-64006g.md` is already corrected.

---

## Found by the RFVAR/RFVARS change «#440» (2026-11-05) — F-641, F-642 (F-625 … F-640 archived)

### F-642 — Assembly Chapter 5 keeps "interrupt-free zone" where the REP entry says "shielded block" — `CONFIRMED` (found 2026-11-07, the Assembly v3.1.12 verification)
> **KB decision:** not KB: Assembly master, fixed at its next release
Accurate, and it fails no gate; the two passages only differ in wording. `chapter-05-hardware.md:209` and `:219` (p101) say "interrupt-free zone", and F-635's pass changed the same sentence in `instructions-r.md` to "shielded block" (p296). Fix: use the Silicon Doc's "shielded" at both.

### F-641 — two layout blemishes seen reading released pages — `CONFIRMED` (found 2026-11-06, the Debug Window and deSilva verification)
> **KB decision:** not KB: document masters, fixed at each document's next release
Neither misstates anything, and neither fails a gate. Debug Window v1.1.5 p109: the first line of the note at `ch10-spectro.md:222` ends 19.3pt past the right margin at `RGB8/16/24,` (45.29pt overfull in the log), inside the margin gate's 20pt tolerance and the same line as in v1.1.4. Fix: reword so the list breaks earlier. deSilva v3.0.10 p43: the code span `long @` splits across a line, printing `LONG` at the end of one line and an indented ` @` at the start of the next. Fix: reword so the span does not fall at a line end, or write it as `long @label`.

---




## Found during the 2026-10 manual releases, the register reconciliation and the pre-release audit (2026-10-04/07) — F-546 … F-562 (+ F-563, found 2026-10-09 by the VO-J-035 rework; + F-564, found 2026-10-09 by «#414»; + F-565, found 2026-10-09 by «#415»; + F-566, found 2026-10-10 by «#422»; + F-567, found 2026-10-10 by «#422»/«#423»; + F-568, F-569, found 2026-10-10 by «#422»; + F-570, reported 2026-10-10 by Stephen; + F-571, F-572, F-573, found 2026-10-11 by «#398» and the MCP agent's 1.5.1 review; + F-574, reported 2026-10-12 by Stephen; + F-575, found 2026-10-12 by the debug-techniques study; + F-576 … F-583, found 2026-10-13 by «#430» from the debug-techniques claim ledger; + F-584, found 2026-10-13 by «#430»'s independent check; + F-585 … F-600, found 2026-10-13 by «#430» batch 2 (Spin2 / debug pages, phase W part 1); + F-601 … F-613, found 2026-10-13 by «#430» batch 2 (hardware / smart-pin / streamer pages and the arbiter's part-1 follow-ups, phase W part 2); + F-614 … F-615, found 2026-10-13 by «#430»'s Phase S sourcing audit (pre-existing claims no golden source states); + F-617 … F-624, found 2026-10-15 by the debug toolbox's «#434» B0 (served defects and their whole class). F-616 was never filed: the arbiter read the `Next finding ID: F-616` line as the last ID used and allocated from F-617.) (F-564, F-567, F-569 archived)
### F-571 — `p2kb_obex_get` shows a zero quality score and an empty created date for every OBEX object — `PARTIAL` (found 2026-10-11 by the close-out release MCP test, step 5, «#398»; the date moved KB-side 2026-10-11 for v1.24.1; the KB is a pure mirror from v1.24.4; the server half, including dead download links, is requested for p2kb-mcp 1.5.1)
> **KB decision:** not KB: the p2kb-mcp server half
**Updated 2026-10-12 (KB v1.24.4, "pure mirror"):**
- Every object is now the catalog's fields only. `version`, `file_size`, `author_username` and the
  other fields the server's struct reads are gone. The change request (§2, §3.2, §3.3) now asks the
  server to drop them too.
- All 130 objects carry a date: 2816's came back with the v1.24.2 mirror.
- **New for 1.5.1 (§3.6):** 5 objects (4442, 4571, 4581, 4616, 4617) have no download on OBEX, and
  their YAML now has no `download_direct`. A server that builds the URL from the id hands agents a
  link that answers `invalid!`. The request asks the server to take `download_url` from
  `urls.download_direct` and omit it when absent. Probe O3 now tests this (4581), replacing the
  2816 no-date probe.
- `scrape-obex-repos.py` is retired; `obex-catalog-mirror.py` writes the date.

**Applied 2026-10-11 (Stephen: "yes a now"):** the upload date moved from
`version_tracking.obex_upload_date` to `object_metadata.metadata.created_date` in all 129 objects that
had one then. Proved against HEAD: all 131 files (130 objects and the template) parse equal to before apart from that move (and 2842's
`known_issues` clearing). **Requested for p2kb-mcp 1.5.1** (Stephen, 2026-10-11):
`engineering/tools/p2kb-mcp/MCP-OBEX-SUMMARY-CHANGE-REQUEST.md` — remove `quality`, omit empty fields,
drop dead struct fields, add `full_metadata` (the whole filtered object, ending field-name coupling);
acceptance probes O1-O7 there. `OBEX-IMPLEMENTATION-SPEC.md` and `P2KB-MCP-SPECIFICATION.md` updated
to the same contract. **Date half validated live 2026-10-11** on p2kb-mcp 1.5.0 against v1.24.1:
`p2kb_obex_get 2842` → `metadata.created_date: "2022-01-04"`; 2816 → `""` (no date). `quality: 0`
remains until 1.5.1. **Release-day note:** the first refreshes after the push ran inside GitHub raw's
5-minute CDN window — a normal refresh reported 0 stale keys and kept pre-release bodies, and a flush
inside the window made every OBEX object fail verification (old bodies vs new index: "not found",
"verification failed"). A flush after the window cleared both. Probe a release only after ~5 minutes.
Probed on p2kb-mcp **1.5.0** against KB v1.24.0, after `p2kb_refresh include_obex` (0 stale entries).
`p2kb_obex_get 2842` returns a curated summary, not the object. **What the server reads** — the YAML
tags compiled into the v1.5.0 linux-amd64 binary: `object_metadata` → `title`, `author`,
`author_username`, `urls.*`, `technical_details.*`, `functionality.*`, and a block `metadata` →
`created_date`, `quality_score`, `discovery_date`, `last_verified`, `extraction_status`. It parses no
`compatibility` and no `version_tracking`. (`engineering/tools/p2kb-mcp/OBEX-IMPLEMENTATION-SPEC.md`
specifies a `full_metadata` field — the whole object — which the server does not return.)
- `metadata.quality: 0` — the KB removed `quality_score` («#422»; we do not rate OBEX objects), so the
  server shows Go's zero value, which reads as a rating of zero. **Server-side only:** no KB value can
  remove it short of inventing a score.
- `metadata.created_date: ""` — `object_metadata.metadata` was renamed `scrape_tracking` (filtered at
  delivery; F-545), so the server finds nothing. The real upload date is served as
  `version_tracking.obex_upload_date` (`'2022-01-04'` for 2842; 129 of the 130 objects carry one).
  **KB-side option:** move it to `object_metadata.metadata.created_date` (a fact about the object, not
  scraper bookkeeping) and have `scrape-obex-repos.py` write it there — the server then shows it with no
  change. Stephen's call, asked 2026-10-11.

**`known_issues` is withdrawn from this finding (Stephen, 2026-10-11):** "It's not up to us to be rating
OBEX content." The CP-010 compile verdict was removed from object 2842 and from the four pages that
repeated it (three JonnyMac convention pages, the Spin2 getting-started guide); the language fact it
rests on — `field` cannot name a method local — now lives on `language/spin2/operators/FIELD.yaml`, and
CP-010's KB home moved there. Doctrine overlay: *An OBEX entry carries what the catalog says, never our
verdict on it.*

**The KB body is correct:** `p2kb_get p2kbCommunity2842` serves the filtered object (no
`scrape_tracking`). v1.4.0 showed the same summary mapping (test record step 3,
`correction-sweeps/2026-10-11-close-out-release-mcp-test.md`, git-ignored).
**Owed:** the date per Stephen's call; in the MCP server, drop `quality` (or return the whole filtered
object as the OBEX spec says, which ends field-name coupling for good). Re-probe 2842 on the release
that carries each.

### F-566 — Parallax moved www.parallax.com to Shopify; every Quick Bytes article now lives on the OBEX docs site, so all 42 catalog entries cited a dead root — `PENDING-VALIDATION` (applied 2026-10-10, «#422»; closes when the next KB release serves it)
> **KB decision:** held (Stephen): whether to probe the other www.parallax.com links, left unprobed at his request to keep traffic to Parallax light
Found 2026-10-10 by «#422» checking S-390: `community/quick-bytes/simple-analog-input.yaml` cited
`https://www.parallax.com/simple-analog-input/`, which returned HTTP 404. Stephen's reading: the site moved, so
"quick bytes urls may have changed ... all should be rerooted the same way". **Applied:** all 42 entries in
`community/quick-bytes/` now cite `https://obex.parallax.com/docs/quick-bytes/propeller-2/<slug>/` in `url:`,
`modalities.article` and `modalities.source_code.get_from` (the arbiter fetched each: HTTP 200). 30 slugs were
unchanged; 12 moved and `slug:` is updated (the filenames keep the old slugs — they are KB keys):
`breakout-board-options-for-p2`, `dht11-dht22-cm2302-object`, `floating-point-math`, `i2c-device-bus-scanner`,
`i-o-test-utility-with-led-matrix`, `multiple-serial-port-16-object`, `p2-simple-video-driver-using-images-intro-to-using-video-2-of-3`,
`rotary-encoder`, `smart-pins-tsl235r`, `video-hardware-character-map`, `visual-studio`, `wireless-programming`.
The six hardware pages that linked a Quick Bytes article (`addon-goertzel-touch`, `addon-control-board`,
`addon-av-breakout` x3, `addon-led-matrix`) were re-rooted the same way. **Downloads:** the old
`download_mechanism: parallax-download-manager` is gone; each article page now lists its code as plain
`/qbi/downloads/<file>` links on `obex.parallax.com` with no login wording on the page, so the field reads
`direct-link`. `download_count` / `has_code` were corrected to what each page lists (flash reader 4→6, neopixel
1→3, rotary 3→4, 32-channel ADC 1→2, DHT 2→1, DS3231 2→1, LED-matrix test 3→1; multi-servo, floating-point and
serial-16 `has_code` false→true; wireless programming true→false, its page offers only a Google Drive
firmware link, already in `reference_links`). `addon-av-breakout`'s character-map `source_package` now names
the file the page lists. **`code_author` of `simple-analog-input.yaml`:** the new page's Document Author and
Source Code Author blocks read "John Doe" and "Jane Doe" — template placeholders, not authors — so `code_author`
stays `''` and `author: Ken Gracey` stands (the page carries no published date). The claim-sourcing gate
(`audit-yaml-claim-sourcing.py` `CATALOG_URL_RE`) now accepts the `obex.parallax.com/docs/quick-bytes/` root
beside `parallax.com/`; a non-Parallax host is still refused. **Owed:** other `www.parallax.com` links in the
hardware pages that are not Quick Bytes articles (`/usbdrivers`, `/product/p2-to-mikrobus-click-adapter`, the
bare home page) were not probed under the request to keep traffic to Parallax light; and the download links
themselves were read from the pages, not fetched, so `auth_gated: false` rests on the page showing no gate.

### F-562 — `hub75_adapter.yaml` names the OBEX driver and URL differently from OBEX 2850's own metadata — `NEEDS-VERIFICATION`
> **KB decision:** held (Stephen): the entry waits for him to open the live OBEX listing
Found 2026-10-07 by the independent check of F-556. `hardware/hub75_adapter.yaml:156,158` gives
"P2-HUB75 LED Matrix Driver" and `https://obex.parallax.com/obex/p2-hub75-led-matrix-driver/`;
`engineering/ingestion/external-inputs/source-code/obex-projects/2850-ISP_Hub75_Matrix_Driver/2850_metadata.yaml:51,57`
gives "ISP Hub75 Matrix Driver" and `.../isp-hub75-matrix-driver/`. Which is current is unverified
(no network probe here). **Fix:** confirm against the OBEX listing the user can open; use that.

> **Applied 2026-10-10 («#420»); the entry stays NEEDS-VERIFICATION until Stephen opens the live
> listing.** `hub75_adapter.yaml` `resources.obex` now reads "ISP Hub75 Matrix Driver" and
> `https://obex.parallax.com/obex/isp-hub75-matrix-driver/` — the form in `2850_metadata.yaml:51,57`
> (downloaded 2025-09-13) and in the KB's own OBEX object page (`community/obex/objects/2850.yaml:50,56`),
> which already agreed with each other; the old name was the GitHub repository's. **Not verifiable
> here:** whether the live OBEX listing still carries that title and path (no network). Stephen:
> open `https://obex.parallax.com/obex/isp-hub75-matrix-driver/` and say if it resolves.

## Impact survey — v1.26.0 (`release-yamls` §8, run 2026-11-10)

The v1.26.0 delta (504 YAMLs, `git diff --name-only v1.25.5 v1.26.0 -- deliverables/ai/P2`) reaches the
declared sources of every live document with KB sources. The sites were recorded as the YAML changes were
made, in `engineering/history/sprints/P2KB-CONTRACT-GAPS-MANUAL-REACH.md` (one row per master file:line). The seven
documents that file did not name were surveyed on 2026-11-10 by a read-only agent: descriptor sources
intersected with the delta, then the masters grepped. Every hit below was hand-checked at its lines. Each
row is a **re-audit-against-HEAD** signal for that document's next pass. Documentation work is suspended
(2026-10-15), so all of these wait for it to resume.

| Document | What changed in the KB | Located in the manual |
|---|---|---|
| Assembly Reference | ~130 sites (BRK/GETBRK, RCR, TRGINT, MUXQ, ADDCT/ADDPIX/ADDSX, CALLA/B, COGATN/COGID/COGSTOP, AUGS, CALLD, FLTxx, DJNF/DJNZ/IJNZ, S-branch `##`, JNxxx, branch timing, ONES, SAR, REP, FIFO, CORDIC, interrupts, events, cog state) | reach-file rows; flag in `workspace/p2-assembly-language-manual/PUNCH-LIST.md` |
| Streamer Guide | NCO video rates, pin-base alignment, `pin<<17` / `X_ALT_ON`, `%a` order, `$FFFE`, GETXACC, Goertzel input pins | reach-file rows; flag in `workspace/p2-streamer-programming-guide/PUNCH-LIST.md` |
| Architect's Guide | cog OUT gated by own DIR (EF-114), GALS/Transputer glosses, register count | reach-file rows; flag in `workspace/p2-architect-guide/PUNCH-LIST.md` |
| Debug Window | LOGIC plot-area width and no-POS overlap; "no protocol decoding" removed | reach-file rows; flag in `workspace/p2-debug-window-manual/PUNCH-LIST.md` |
| I/O & Smart Pins | ~32 sites (counting and period/frequency `RDPIN` reads, serial-receive `GETMS` timeouts, `P_COUNTER_TICKS` duration, and others) | reach-file rows (no punch list) |
| DeSilva Tutorial | ~13 sites (REP, I/O 5 V, FIFO depth, hub-exec clocks, COGINIT load range, COGATN, DIR/OUT after reset, CORDIC, lock deadlock claim, OUT gated by DIR) | reach-file rows (no punch list) |
| Interpreters & Emulators (XBYTE) | ~13 sites (flags from the index, compressed-index formula, EXECF order, mode bit 1, single-step, RFVAR ranges, skip inside CALL, debug ISR and the call stack) | reach-file rows (no punch list) |
| Getting Started | `cogspin` no-cog-free value is `$8000_000F` (EF-120), not −1 | `getting-started-body.md:632-634` — "or −1 if all eight were busy" / "That −1 travels in one direction only" |
| P2AN001 | `pin-power-domains.yaml` `adc_reference` | reach-file row |
| P2AN002 | CORDIC in-flight count, accuracy residual, 120/240° constants, OBEX description | reach-file row |
| P2AN003 | DAC dither Y limit `$FF00` | reach-file row |
| P2AN004 | run claims, quadrature counts per detent, series-resistor value, frequency ceiling, clock accuracy | reach-file rows |
| P2AN005 | `taskspin.yaml`, `inline_pasm.yaml` | intersects; no contradicted statement found (`P2AN005.md:42` matches "−1 if all 32 slots are full", `:60` matches `$11F-n`) |
| P2AN006 | `cogspin.yaml` now says no stack size is documented and no overflow check is documented | `P2AN006.md:83` and `:333` cite "the P2 Knowledge Base `cogspin` guidance" for a 32-long floor and 64–128 typical — the KB states no size (the figures were already absent at v1.25.5; v1.26.0 says so); `:333` "stack overflow is not detected in hardware" is stronger than the KB's "not documented" |
| P2AN007 | `locks.yaml` lost its lock-ordering advice (unsourced) | `P2AN007.md:281` — "The knowledge base lock model spells this out"; the KB side is **F-646** |
| Single-Step Debugger | `cogbrk`, `getbrk`, `debug_interrupt`, system registers | intersects; no contradicted statement found (`:1022` "PA … scratch / call argument" is loose against the index's CALLD/CALLPA/LOC roles, not contradicted) |
| PNut-Term-TS User Guide | `debug-displays/logic.yaml` | intersects; no contradicted statement found (`:745` names LOGIC only as "Logic-analyzer timing") |
| AI Privacy Guide | — | no intersection: no P2 technical content, no KB paths |

P2 Errata (in progress, not live) has one reach-file row; it rides that document's own build.

## Impact survey — v1.25.0 (`release-yamls` §8, run 2026-11-05)

The v1.25.0 delta (80 YAMLs) was intersected against every live document's declared sources, then each
intersecting master was grepped for the statements the delta contradicts. Each row is a
**re-audit-against-HEAD** signal for that document's next pass.

| Document | What changed in the KB | Located in the manual |
|---|---|---|
| Assembly Reference | RFVAR/RFVARS format, FVAR/FVARS; DEBUG_DISABLE scope; REP and interrupts; TESTP in a smart-pin mode | F-625, F-626, **F-631** |
| Interpreters & Emulators (XBYTE) | RFVAR/RFVARS format, FVAR/FVARS | F-627, F-628 |
| P2AN007 | LOCKNEW's failure value is negative, not `-1` | `P2AN007.md:277`, `:424` — **F-630**; its companion already says it |
| DeSilva Tutorial | PASM2 descriptions, REP and interrupts, TESTP | no contradicted statement found by the grep; to the audit |
| I/O & Smart Pins | `%11101` IN and clocking, `%01110` as observer, smart-pin IN as a flag, Edge neighbour reach | no contradicted statement found by the grep; to the audit |
| Streamer Guide | capture with the smart pin off; XINIT count not range-checked | no contradicted statement found by the grep; to the audit |
| Getting Started | `hub`, boot pins, `spin2-getting-started` | no contradicted statement found by the grep; to the audit |
| Architect's Guide | `resource-ownership`, `locks`, `hub` | no contradicted statement found by the grep; to the audit |
| P2 Errata | `language/pasm2` is an authoring aid there | no contradicted statement found by the grep |
| P2AN006 | `cogspin` stack wording | no contradicted statement found by the grep; to the audit |

No declared source of the DEBUG Window Manual, Single-Step Debugger, PNut-Term-TS guide or P2AN001-P2AN005
reaches a changed fact (the P2AN004 companion's change is a `source:` field; P2AN001's `rdpin` change is a
description's table residue).

## Impact survey — v1.24.6 (`release-yamls` §8, run 2026-10-12)

v1.24.6 changed one file, P2AN006's own YAML companion, which was released with the note (P2AN006
v1.0.2). No other manual or app note declares it as a source, and the note it mirrors shipped in the
same push. **No document is flagged.**

## Impact survey — v1.24.5 (`release-yamls` §8, run 2026-10-12)

v1.24.5 reverses v1.24.4's silicon sweep (F-574). The 12 YAMLs are back to their pre-sweep served
text. `basic-io`'s one addition is a `source:` line, which the delivery filter strips. So every
manual's declared sources match what the manual was written against. **The v1.24.4 survey's
Assembly-manual re-audit flag below is withdrawn**: the KB again states the "(Rev B/C silicon)" and
"Rev C" framing the manual uses. **No document is flagged.**

## Impact survey — v1.24.4 (`release-yamls` §8, run 2026-10-12)

**What v1.24.4 changed:**
- The 130 OBEX objects became a pure catalog mirror. No document quotes the removed fields.
- 12 content YAMLs dropped their silicon-revision framing: GETCT ×2, `special_registers`,
  `serial_loader`, the errata status on AUGS/AUGD/SETQ blocks, GETXACC, the Goertzel page,
  `P_ADC_FLOAT`, `silicon_errata` and `basic-io`. Stephen, 2026-10-12: Rev C is the only P2 silicon.

**By manual:**
- **Declared sources:** P2AN001 and P2AN003 declare the ADC smart-pin page. Its only change is the
  `P_ADC_FLOAT` parenthetical, which neither note uses, so neither is affected.
- **Flagged: re-audit against HEAD, the P2 Assembly Language Manual.** Its opus-master states the
  same framing the KB dropped:
  - `special-registers.md:534`, `instructions-g.md:94,106` and `chapter-04-timing.md:545`: "64-bit
    counter (Rev B/C silicon)";
  - `appendix-j-known-bugs.md:86`: "affect all P2X8C4M64P Rev B/C silicon";
  - its `[Rev C]{.silicon-note}` markers, e.g. `appendix-e-constants.md:687`, a deliberate device of
    the manual (its CHANGELOG: "Rev C silicon notes").

  Whether that device stays is decided at the manual's re-audit; the KB side is done.
- **Not affected:** the P2 Errata's "confirmed on Rev C silicon by a test program" is a true record
  of what was run. The other "Rev B/C" hits are citations of the P2 Documentation's own title.

## Impact survey — v1.24.2 and v1.24.3 (`release-yamls` §8, run 2026-10-12)

Both releases changed the 130 OBEX objects only (catalog re-mirror, one-liners, `file_size` emptied,
`languages_confirmed` and `obex_version` removed; F-573). The one live document that names OBEX
objects is P2AN002 (#2811, #2812, #5278, #5361 in its text and Resources): its credits and claims
still hold against the mirrored data — "ersmith" is Eric R. Smith's handle (OBEX now lists the name),
and its titles differ from OBEX's only in punctuation and case ("FFT/IFFT" vs "FFT IFFT"). No manual
quotes an OBEX description, category or size. **No document is flagged.** Published state verified
live on p2kb-mcp 1.5.0.

## Impact survey — v1.24.1 (`release-yamls` §8, run 2026-10-11)

v1.24.1 changed one fact: `field` cannot name a method local (FIELD.yaml, CP-010). Every other hunk
moves provenance into stripped fields, removes pointers to material the KB does not have, or relocates
the OBEX upload date — no served fact changes. No live manual declares a local named `field` (grep of
every `opus-master/` for a PUB/PRI local list containing it: none). The Getting Started guide names
`jm_fullduplexserial` (OBEX 2842) in three `OBJ` shape examples (getting-started-body.md:342, 470, 746)
that illustrate block structure; none is in its compiled examples library, and the guide makes no claim
about the object, so the KB's removal of the compile verdict leaves it unaffected. **No document is
flagged.** Published state verified live on p2kb-mcp 1.5.0 (F-572 probes).

## Impact survey — v1.23.2 (`release-yamls` §8, run 2026-10-04)

v1.23.2 changed two facts, both decided on the bench (EF-090, EF-091). Sync serial TX primes its first
word in reset: the I/O & Smart Pins guide already teaches this (ch11:292-296), and F-533's fix text
carries it; no other live document teaches `%11100` ordering (the «#378» audit's per-document reads).
A `##` operand's AUGS takes a skip-pattern bit: the XBYTE guide already teaches it (xbyte-body.md:321-328);
the Assembly Reference states no skip-pattern AUGS rule («#378» G1: NOT-TAUGHT). **No document is
flagged.** Published state verified from raw.githubusercontent.com (both new sentences served); the
running p2kb-mcp needs a restart before F-526/F-540 can flip to `DONE`.

## Impact survey — v1.23.1 (`release-yamls` §8, run 2026-10-03)

v1.23.1 changed no fact: every edit moved a citation or a provenance key out of the shipped text
(F-523, F-400). No live document teaches a fact this release changed, so **no document is flagged.**
Published state verified from outside (raw.githubusercontent.com): `guides/pasm2-getting-started.yaml`
served = HEAD blob, sha256 = the published index entry, `v55:` shorthand absent. The running p2kb-mcp
refused it ("verification failed") — its boot-time index snapshot predates the release; F-523 and F-400
flip to `DONE` on the first served probe after an MCP restart.

## Impact survey — v1.23.0 (`release-yamls` §8, run 2026-10-03)

v1.23.0 changed facts (not only wording) in areas these live documents teach. Each flag is a
**re-audit-against-HEAD** signal for that document's next pass; the grep that located each
concrete site is the evidence, and the audit decides the fix.

| Document | What changed in the KB | Located in the manual |
|---|---|---|
| Architect's Guide | latest-wins mailbox handshake is load-bearing (F-507) | `architect-guide-body.md:919` states the disproven claim — **F-524** |
| P2AN007 | the re-check-the-sequence option is unsafe (F-521) | `P2AN007.md:214` (and the Tip below it) — owed under F-521 |
| Streamer Guide | GETXACC clears only during a Goertzel burst (F-506); streamer-DAC pin needs `P_CHANNEL` (F-513) | GETXACC: already open as F-479 |
| DEBUG Window Manual | SCOPE_XY DOTSIZE / SCOPE LINESIZE half-pixels (F-508); PLOT/MIDI COLOR, BITMAP SET, RATE un-freeze (F-516, F-518); DEBUG_TIMESTAMP stale-window caveat (F-514) | 6 files mention DOTSIZE/LINESIZE units — check each |
| I/O & Smart Pins | PINSTART Yval lost in trigger/serial modes (F-509); NCO Y = 0 (F-510); %10010 restart (F-511); DAC TT bit 0 (F-512); WRPIN pin-first (F-522) | no PINSTART-with-trigger-Yval site found (grep); the rest to the audit |
| P2AN003 | DAC smart-pin modes: OUT runs the ADC only with TT bit 0 (F-512) | to the audit |
| Assembly Reference | DEBUG_TIMESTAMP stale-window caveat (F-514); GETCT pair overhead (F-515, already stated as 2 in ch. 4) | 4 DEBUG_TIMESTAMP sites — check against the caveat |

No other live document's subject intersects the v1.23.0 fact changes; the F-519 id strip changes
no fact.

F-524 (the Architect's Guide mailbox claim) is DONE and archived — `correction-sweeps/2026-10-04-manual-releases-P2KB-CORRECTION-FINDINGS-archive.md`.

## Impact survey — v1.22.0 (`release-yamls` §8, run 2026-10-01)

The v1.22.0 delta (21 YAMLs: the P2 Errata silicon findings — `rdfast` + hub read/write family,
`setq`/`wmlong`/`setq_block_ops`, `augs`, `getct` + Spin2 `getct`/`getms`/`getsec`, `getxacc`,
`brk`, `muldiv64`, `wrpin`, `architecture/hub` and `smart_pins`) was intersected against every live
manual's declared sources, then each intersecting master was grepped for the statements the delta
contradicts (capture-and-clear GETXACC, conditional BRK, signed MULDIV64, `address & 7` slicing,
no-wait RDFAST use, GETSEC "long-duration").

- **Streamer Guide — DEFECT FOUND → F-479** (GETXACC capture-and-clear, §10.6 and §17.1).
- **Assembly Reference and deSilva — carried by «#352»** (its body names every entry: GETCT, GETXACC,
  RDFAST and the hub read/write family, SETQ, AUGS, BRK, Appendix J).
- **Architect Guide, Getting Started, I/O & Smart Pins, Single-Step Debugger, XBYTE — intersect, no
  contradicted statement found** by the targeted grep; re-audit against HEAD at each one's next pass
  (IOSP: the DAC-mode `TT` rule and §16.3's MULDIV64 ratio; Single-Step: its BRK material). XBYTE checked: every `RDFAST` it
  shows is `rdfast #0, …` — the waiting form — so E7 does not reach it.
- **No impact:** Debug Window, PNut-TS Terminal Guide. P2 Errata grounds on the silicon itself.

## Impact survey — v1.21.0 (`release-yamls` §8, run 2026-09-22)

The v1.21.0 delta (38 files: `hardware/`, `architecture/smart-pins|streamer|locks`,
`language/pasm2`, `language/spin2`, one app note) was intersected against every live manual's
`MANUAL-DESCRIPTOR.md` declared sources. **Two manuals intersect; eight do not.**

- **Assembly Reference — intersects `language/pasm2/`, `language/spin2/`, and is ALREADY ALIGNED.**
  Every flag-field correction this release shipped (`SUMC`/`SUMNC`/`SUMZ`/`SUMNZ` true-sign,
  `INCMOD`'s wrap, `RCR`'s shifted-out bit, `GETCT`'s WC-as-selector) was applied to the manual in
  «#348» *before* the YAML caught up, so the two trees now agree — verified in `appendix-a`
  (4 / 1 / 8 occurrences). **One row lags and is already recorded:** `LOC` moved to `category: Branch`
  here, and the manual still groups it under Arithmetic. That is on
  `workspace/p2-assembly-language-manual/PUNCH-LIST.md` with an expiry of the next Assembly release,
  including the note that Appendix C's per-category counts must be recomputed when the row moves.
  **No new flag needed.**
- **deSilva Tutorial — intersects `language/pasm2/`, `language/spin2/`; flag recorded here** because
  that manual has no punch list of its own. **Re-audit against HEAD at its next pass**, specifically
  for: the `SUM*`/`INCMOD`/`RCR` flag effects, `GETCT`'s WC (a selector, not a flag write), `LOC`'s
  category, and — most likely to bite a tutorial — the Spin2 `||` operator, which on P1 meant
  absolute value and on P2 means logical OR. A tutorial aimed at P1 refugees is exactly where that
  one does damage.
- **No impact:** Architect Guide, Debug Window, Getting Started, I/O & Smart Pins, Single-Step
  Debugger, Streamer Guide, XBYTE Guide, PNut-TS Terminal Guide. Recorded so the survey is visibly
  done rather than skipped.

## ✅ YAML-HEAD DRAIN GATE — evaluated 2026-09-22 («#351»): **GREEN**

The gate (`document-audit` §2) asks one question: are there **actionable** pending YAML corrections —
information not reaching the agents that consume this KB live? It had never been evaluated. All 61
open findings were classified, each **verified against the tree rather than read off its status**,
because the register lags reality and a stale `CONFIRMED` is indistinguishable from a live defect.

**Result: no actionable YAML correction remains open. The gate is GREEN.**

| Classification | n | Meaning |
|---|--:|---|
| **Landed this pass** | 13 | F-449, F-450, F-451, F-452, F-453, F-387, F-392(part), F-393, F-394, plus F-454…F-459 from «#350» |
| **Already done, status was lagging** | 8 | F-382, F-383, F-386(part), F-388, F-329, F-348, F-374, F-352 |
| **Blocked on external — parked, does NOT gate** | 7 | F-372, F-354, F-400, F-336, F-337, F-202, F-208 |
| **Not YAML — outside this gate's scope** | 15+ | tooling (F-405, F-439, F-376, F-389, F-381), ingestion (F-421, F-367, F-332, F-344, F-341), manuals (F-356, F-274, F-276, F-278, F-280, F-424, F-207, F-203, F-218), platform/PDF (F-316, F-317, F-300, F-301, F-299, F-319) |

**Why the parked set does not gate, individually:**
- **F-372** (`%11011` says a new WRPIN needs no reset, against the same document's general rule) —
  settles only on a bench: configure a USB pair, WRPIN with DIR high, observe. Jumper-only, so it is
  a *runnable* test, not an out-of-scope one. Class B periphery.
- **F-354** — six of eight items need an acquisition this repo does not hold (a level-shifter
  datasheet, ISP HUB75 driver docs, the #64013 and #64006 schematics, OBEX `psram.spin2` docs). Two
  of the eight have since resolved themselves via the HUB75 official-specs ingestion.
- **F-400** — a definition call on citation shorthand, Stephen's ruling. Worth knowing: expanding
  every shorthand is now **15 sites in 2 files**, not the 55 the entry was written against.
- **F-336, F-337, F-202, F-208** — bench, or a Parallax revision. These are the hardware periphery.

⚠️ **Three things this pass proved about the register itself, which matter more than any single row:**
1. **Eight findings were already fixed and still read `CONFIRMED`.** A register whose statuses lag
   the tree invites re-chasing work that is done. Every row touched here was re-verified and flipped
   in the same pass.
2. **One finding's sub-claim was REFUTED** (F-394's C/Z entry condition, which is absent from the
   source it cites). A register entry is a claim like any other.
3. **`p2an006` cited `cogspin.yaml` for figures `cogspin.yaml` had no source for** (F-392). Two
   files agreeing is not provenance; it is a loop.

## The manuals were audited against the v1.18.0 delta at the FACT level, not the path level, and eight corrections were located that the path intersection could not see (2026-09-09, post-release manual sweep, applied 2026-09-10) — F-408…F-419

**How this surfaced.** `release-yamls` Step 8 recorded a **path intersection** — each document's
`MANUAL-DESCRIPTOR.md` declared sources against the release's changed files — and returned
*"INTERSECTS"* for 17 of 20 documents. Stephen asked for the list we would actually work from. A
path intersection cannot produce one: it says a document touches changed ground, never that it
restates a changed fact. Re-run at the fact level — 31 probes over all **126 live master files**,
every hit read in context — the answer is **9 documents with work and 7 with none**.

**Range extended to F-416 on 2026-09-10** as the sweep was applied: F-416 is a KB defect
(`cordic.yaml`) that this sweep *surfaced* rather than a manual correction, and it is kept under this
header because that is where its provenance is legible. **F-415 was rejected on the evidence** — see
its entry — so the header's "eight corrections" is seven applied plus one that was not a defect.

**Full located list, with the negatives that keep the sweep from re-deriving them:**
`engineering/analysis/2026-09-09-v1.18.0-manual-update-list.md`.

**Verified clean, so nothing below is a sweep target:** the `150 mA` per-pin scalar never reached
any manual (every drive figure reads 30 mA); no document carries TTL `VIL`/`VIH`/`VOL`/`VOH`
figures; ALM's interrupt vector map is correct (`$1F0=IJMP3` … `$1F5=IRET1`); `WRLUT` operand order
and LUT-sharing direction are both correct in ALM; `LOCKTRY` acquires everywhere; no fabricated
mnemonics (`RDCOGID`, `RDLUTS`, `NIXINT0`, `TRGINT0`) appear anywhere; no boot-ROM font or math-table
claim survives; no document states a `WAITMS` ceiling; and **of 95 shipped `examples-library/*.spin2`
files, none carries a pull idiom or a `-1` cog launch.**

### F-418 — the layout torture test is built on 44 constant names that exist in no Parallax source — `CONFIRMED` (scope decision owed)

`p2-layout-torture-test/opus-master/P2-Layout-Torture-Test.md`. Measured 2026-09-10 against **every**
ingested source under `engineering/ingestion/sources/` plus the published KB: of **63** `P_*`/`X_*`/
`EVENT_*` symbols the document uses, **19 are real and 44 appear nowhere**.

**Fixed in this pass (6 sites), because these claimed to be a symbol reference:**
- §6.2 *"Long Unbreakable Tokens"* — all three rows were invented at 30-32 characters. **The longest
  constant that actually exists in the P2 symbol set is 24 characters** (`X_2ADC8_16P_4DAC8_WFLONG`),
  so the section was calibrating the width allocator against an input no real document can produce,
  leaving the true worst case untested. That is a **validity** defect in the instrument, not a
  cosmetic one. Now the three longest real symbols (24 / 23 / 23), and `X_2ADC8_16P_4DAC8_WFLONG` is
  the right target for a second reason: it is the symbol that printed ON TOP of its own value in the
  released Assembly manual, the defect behind the tables filter's token-fit branch.
- §6.1 and two mode-table rows — `X_RFBYTE_1P_1ADC` / `X_RFBYTE_1P_1ADCb` → real analogues.
- Two **PASM2 code** sites — `xinit ##X_RFLONG_32P` → `X_RFLONG_32P_4DAC8`. A constant that does not
  exist inside a code listing is the least defensible instance of the class.

**Still open — 44 names, and it is a scope decision, not a defect to fix silently.** The rest sit in
the instrument's wide synthetic mode tables, whose cells are layout fodder ("HDMI and VGA framebuffer
scan-out"). The document is an **instrument**, never published to readers, and it is *"engineered to
reproduce every known layout defect"*. Against that, changing 44 symbols shifts column widths and
would invalidate the `VerifiedBox` claims throughout — each of which was verified against a specific
numbered render. **The question for the register's owner:** does the no-fabricated-names rule reach
an instrument's test fixtures, or stop at documents a reader can obtain? Answer that once and it
settles the whole table set; do not re-derive it per row.

**And F-356's own repair changed shape.** §1.24 settled that calling `P_HIGH_15K` a "15 kΩ pull-up"
is *acceptable vocabulary*; the KB stopped policing a word its own authority uses. What F-356 owes
is **the `DIR` caveat plus a source for the `P_HIGH_15K | P_LOW_FLOAT` composition**, not deletion of
the word. Anyone scoping F-356 off its original wording will do the wrong repair.

---


## Two same-named Silicon Doc DOCX copies disagree, and the KB garbled a flag semantic from that passage (2026-08-26, «#314» pre-flight) — F-367 · F-368 · F-369

### F-367 — `external-inputs/p2/` and `sources/silicon-doc/` hold DIFFERENT documents under the same filename — `CONFIRMED`

**How this surfaced.** «#314» went looking for a PASM2 DOCX and found `external-inputs/p2/` holds
DOCX originals for several sources — **including a second copy of the Silicon Doc**, same filename,
different size (4,919,444 vs 4,814,991 bytes).

**Measured, not assumed.** Both carry 48 tables and 34 media, so a structural check calls them
identical. Extracting text from each and diffing says otherwise: **972 characters differ across 4
sites.**

| Site | `sources/` (the copy used for the 2026-08-26 re-extraction) | `external-inputs/` |
|---|---|---|
| GETBRK WZ | `Z = 1 if no … pattern queued (D = 0) or **0** if pattern queued (D <> 0)` | `… or **1** if pattern queued (D <> 0)` |
| smart-pin reset | **carries a full paragraph**: *"Once a smart pin is configured via WRPIN and then started by making its DIR bit high, it can be reset at any time by making its DIR bit low. It does not lose its configuration…"* | **paragraph absent** |
| PWM dither rationale | *"a maximum of only two adjacent 8-bit DAC levels are set for every 2…"* | *"a maximum of only two transitions occur for every 256 clocks"* |
| typo | `cog regis+ters:` | `cog registers:` |

**Which is right, and why it is decidable without a third source.** The `external-inputs/` GETBRK
line sets **Z = 1 in both branches**, which makes `WZ` useless and cannot be what the silicon does;
`sources/` gives `Z = 1 / Z = 0`, which is also the conventional Z semantic (`D = 0 → Z = 1`).
**The copy used for the re-extraction is the correct one**, and it additionally carries a paragraph
the other lacks. No prior work is invalidated.

**Why it still matters.** Two files with one name, differing on a flag semantic, is a silent
corruption waiting for whoever opens the wrong one. `external-inputs/p2/` is not a source folder and
carries no dashboard row, no audit and no trust tier — it is a staging area that has quietly become
a second, unlabelled copy of the corpus. **Disposition is Stephen's:** label `external-inputs/p2/`
as staging-only with a pointer to the canonical `sources/` copies, or reconcile the copies. Recorded
as **needs Stephen's accept-or-fix**.

**Also found there and NOT blocked as previously reported:** `Propeller 2 Questions & Answers.xlsx`
— the `p2-qa-spreadsheet` row sits at 80% and was listed in this sprint's plan as having *no primary
document staged*. It has one. That plan line is wrong and is corrected in «#318».

---
## Carry-forward guardrails — investigated and settled; do NOT re-file (full detail in the archive)

- **F-002 (`WONTFIX`):** `?` / `||` operator-form failures were an agent usage error — the KB is correct (`??var` = XORO32 random; `ABS()` not `||`; `?` is the ternary operator).
- **F-036 (`WONTFIX`):** `calld.yaml` — LOC loading a 20-bit address into PA/PB/PTRA/PTRB is not a defect.
- **F-093 (`WONTFIX`):** `lockrel.yaml` C-flag polarity — the appendix's "inverted" claim is the error; the YAML is correct (C = lock-was-held).
- **F-114b (`RESOLVED-INVALID`):** the MIDI display modes KEYBOARD / GRID / ROLL / MONITOR do **not** exist in PNut v55 — do **not** add them to `midi.yaml` (it carries an explicit `not_supported:` claim).
- **Verified-resolved (don't re-chase):** the Jan-2026 streamer KB audit's issues were all reconciled in the 2026-05/06 passes (DAC routing, 32-pin groups, mode encoding, xcont/xzero phase wording, setxfrq 2³¹ formula, streamer symbols). Only the XZERO concept text was open and is fixed (F-003).

---

## `hardware/` repopulated from the board guides — the return record, and the wrong scalars the source-first read exposed (2026-08-25, «#307» Plan §8 part 2) — F-353 · F-354

> **Origin.** «#294» removed 59 quantitative blocks from `deliverables/ai/P2/hardware/` (F-334, two
> records: 48/16 files and 11/6 files). «#298» dispositioned every one. «#307» worked the **board
> guides**, not the removal list, and wrote back what each guide states. One of the 11 —
> `language/spin2/methods/getct.yaml description` — is outside this tree and belongs to «#299», so
> **58** were in scope here. Every line number below was read off disk 2026-08-25.

### F-354 — eight content-level holes in the repopulated `hardware/` blocks: seven are closed or applied (the five driver-shaped ones by removal 2026-10-07; the PCB dimensions and the `addon-serial-device` supply 2026-10-10, «#420»), and one is BLOCKED on a document this repo does not hold (the #64013 schematic) — `PARTIAL`
> **KB decision:** held (document): the #64013 RTC schematic; `addon-rtc.yaml` carries a gap note meanwhile

> **Why these are not "gaps" in the three-number sense.** Every ACTIONABLE block returned. What did
> not return is *material inside* those blocks — figures the KB shipped that no ingested source
> states. Each open one is recorded in the YAML itself, at the point of use, with what would settle
> it, so a reader meets the hole where the fact would have been.
>
> **Re-scoped 2026-10-07 by Stephen's ruling** (he designed the HUB75 adapter): *"it is best that
> we do not get too specific about the driver so we don't have to update every thing the driver
> changes.. the api matters to code, the pinout matters to code."* A hardware entry carries the board
> — pinout, pin budget, voltages, level shifting, the board's published ceiling — and names its
> driver; the driver's timings, chain counts, cog use and chipset table are the driver's, and the
> v4 HUB75 driver is coming. So a driver-shaped hole is closed by **removing the hole**, not by
> sourcing the number (`.claude/doctrine-overlay.md`, *A hardware entry carries the board, not the
> driver that runs it*). The entry previously said six of the eight needed documents this repo does
> not hold; that was also wrong for the HUB75 rows — Stephen's driver repository is in
> `engineering/ingestion/external-inputs/source-code/external-projects/p2-HUB75-LED-Matrix-Driver/`
> (`THEOPS.md:149` states 1–3 adapters; nothing under `driver/` uses the streamer).
>
> | Hole | Disposition |
> |---|---|
> | HUB75 max clock **40/35 MHz**, **13 ns** | **CLOSED 2026-10-07.** Board fact, already sourced: the designer's spec says 70 MHz, limited by the 2x 74HCT244 (`p2-hub75-adapter-official-specs.md:22`). `gap_max_clock` deleted; `specifications.electrical.panel_clock_note` added from the designer's own note (HUB75Adapter.md "Specifications" note: the panel's chipset sets the clock, far below the adapter's ceiling). No datasheet needed. |
> | HUB75 **pulse-width minimums**, 3/8-bit refresh table | **CLOSED 2026-10-07 — driver facts, out of scope.** `gap_pulse_widths` deleted with the rest of the driver restatement in `software_features` (feature list incl. a wrong "automatic panel detection" — the driver is configured per panel chipset — refresh rates, bandwidth model); replaced by a pointer to OBEX 2850. |
> | HUB75 **"maximum 3 chains"**, **"no streamer"** | **CLOSED 2026-10-07 — driver facts, out of scope.** `notes.gap_chain_limit` deleted. The `led_driver_chips` table (the driver's per-chipset configuration) removed for the same reason. |
> | HUB75 **board current 35 mA**, per-panel currents | **CLOSED (verified 2026-10-07).** The board's own draw ships sourced (`specifications.electrical.board_consumption`, "under 50 mA", `official-specs.md:126`); the held `power_requirements` block is gone from the tree; panel currents are the panel's. |
> | **"One cog consumed by the PSRAM driver"** (32 MB module) | **CLOSED 2026-10-07 — driver fact, out of scope.** The `(uses 1 cog)` comment removed from `code_patterns.spin2.obex_driver_usage`. The rest of that file's driver restatement (`code_patterns`, `protocol_constraints` driver settings) is the class sweep **F-548**. |
> | Whether the **#64013 RTC board carries its own SDA/SCL pull-ups** | **OPEN** — `addon-rtc.yaml` `pin_mode_tip.scl_pull_up_caveat`. A board fact that changes how it is connected. Needs the #64013 schematic (referenced by the guide, not ingested). **BLOCKED — missing document, re-checked 2026-10-10 («#420»):** `sources/P2-RTC-Add-on/` holds the guide, the PCF8523 datasheet and the example archive, no schematic. The page asserts nothing about pull-ups (it says in so many words that neither the guide nor any ingested source states it), so there is no claim to remove. **Stephen / ingestion:** obtain and ingest the #64013 schematic from the 64013 product page (www.parallax.com, search 64013). |
> | Numeric **PCB dimensions for the #64006 add-on boards** | **CLOSED 2026-10-10 («#420»).** Read off the guide's PCB Dimensions drawings (pp.11-12, rendered): A/V 3.2 x 1.3 in, Goertzel 3.2 x 1.2 in, small modules 1.6 x 0.8 in (drawn for the LED Matrix). `addon-goertzel-touch.yaml` `specifications.pcb_size_class` replaced by `pcb_size` (3.2 x 1.2 in, 81.3 x 30.5 mm) and the contradicting `size_class: small_addon` → `medium_addon`. The other small boards inherit the guide's "small modules" grouping; no per-board dimensions are stated for them and none were set. |
> | `addon-serial-device.yaml` **"3.3 V supply"** | **APPLIED 2026-10-09/10 («#413», «#420»)** — the unsourced voltage and `power_sharing` lines are removed and the page states no supply, per Stephen's Q7 (study decisions, 2026-10-09): the Rev B ACC HDR/5V shunt jumper is an Eval-board fact that matters for any add-on using header 5 V, already modelled on `p2-hardware-feature-comparison.yaml` and `addon-serial-host.yaml`; no erratum. (A `power_note` added in «#420» restating the guide's Serial Host vs Revision History wording was removed by the arbiter as contrary to Q7.) |
>
> Status: `PARTIAL` — seven closed or applied (they ship in the next KB release, `PENDING-VALIDATION`);
> one blocked: the #64013 schematic is not ingested (Stephen / ingestion: obtain it from the 64013 product page).

---


## An ADC comparator example still states the input threshold in fixed volts, in the manual F-412 just repaired (2026-09-11) — F-424

### F-424 — IOSP §2.5's ADC comparator example quotes `~1.65V` as an input threshold without the supply-fraction caveat the same manual now carries everywhere else — `CONFIRMED`

Found 2026-09-11 while **validating F-412 on the released PDF** — which is the point worth
recording: the validation pass for one finding is where the residual sites of its class surface,
because it is the only pass that reads the whole artifact looking for that exact shape.

`P2-IO-and-Smart-Pins-User-Guide.pdf` **page 59** (§2.5 ADC modes), in the worked example:

```
' Detect when analog input exceeds ~1.65V (mid-scale)
WRPIN(adc_pin, P_ADC_1X)
PINFLOAT(adc_pin)
```

**Why this is the F-412 class and not a duplicate of it.** F-412 named
`chapter-12-digital-input.md:25` and `:95` and was repaired there — p184 now states the threshold
as a fraction of `Vxxyy` (0.3 / 0.5 / 0.7), calls it a band rather than a point, and ends
*"Quote 1.65 V as the typical value at 3.3 V, never as the switching point."* This site is a
**different chapter** and states a comparator trip point as a fixed voltage with no supply
reference at all. `(mid-scale)` carries the fraction implicitly for a reader who already knows
the rule; the reader who meets this page first does not.

**It is genuinely wrong off-nominal, which is what makes it a finding rather than a style note.**
`Vxxyy` is specified 3.15 V - 3.45 V, so mid-scale spans roughly 1.58 V - 1.73 V, and pin groups
on different supplies do not share a threshold. The manual states this itself at p184 and again at
p187 (*"the fraction is what the level fixes"*) and p195 (*"Levels below assume Vxxyy = 3.3V;
scale them to your I/O supply"*) — three sites carry the caveat and this one does not.

**Fix.** One line, in
`engineering/document-production/workspace/p2-io-and-smart-pins-user-guide/opus-master/` §2.5:
state the trip point as mid-supply and give 1.65 V as the value at a nominal 3.3 V, matching the
vocabulary p184 already established. Do not delete the number — the reader needs a figure to
aim at; it needs the supply attached to it.

**Class sweep owed with the fix** (`feedback_classwide_sweep_on_every_finding`): re-read every
site in the IOSP that names an input threshold or comparator trip point in volts and confirm each
carries the supply. This entry records only the site the F-412 validation pass happened to cross.

---

## YAML→Manual impact survey — KB v1.16.3 (2026-08-16, `release-yamls` §8)

Delta: `spin2/methods/wrpin.yaml` · `architecture/smart_pins.yaml` ·
`architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` · `architecture/cordic.yaml` ·
`architecture/streamer/overview.yaml` · `architecture/streamer/dds-goertzel.yaml` ·
`pasm2/getxacc.yaml` · `spin2/integration/spin2-pasm2-integration.yaml` ·
`spin2/special-symbols/at.yaml`.

Intersected against every live manual's `MANUAL-DESCRIPTOR.md` declared sources. **Survey done, not
skipped.** Most intersections are already owned by an in-flight Sprint 2 task, so no duplicate flag
is raised for them; the ones that are **not** covered are flagged below.

| Element | Intersects on | Disposition |
|---|---|---|
| Streamer Guide | streamer, dds-goertzel, getxacc, DEBUG_COGS | **covered** — «#220» «#221» |
| IOSP | `architecture/smart-pins/`, smart_pins | **covered** — «#219» (and the F-264 %TT material rides its v1.0.9 pass) |
| Assembly Reference | cordic, streamer | **covered** — «#228» |
| P2AN002 | cordic | **covered** — «#236» |
| XBYTE Guide | streamer | **covered** — «#227» (§15.3 restructure); see the F-268 flag below |
| **P2AN001 / P2AN003** | wrpin | **⚑ FLAG — re-audit against v1.16.3.** These two were read site-by-site and taken OUT of the release wave, but that read answered **F-259's** question (does every executable example carry `\| P_OE`?). **F-264 is a different fact** — that `%TT` is context-dependent and that adding `P_OE`/`P_CHANNEL` to a **non-smart-pin cog DAC** kills it. Any cog-DAC or `P_DAC_*` configuration in these app notes was never checked against that. Do not treat the wave exclusion as covering it. |
| **P2AN004** | wrpin | **⚑ FLAG — same class as above**, and it was never in the wave at all. |
| **Architect's Guide** | CORDIC, streamer | **⚑ FLAG — re-audit against v1.16.3.** Not in the release wave. Declares both sources; the CORDIC hub-in-loop rule (F-263) and the `DEBUG_COGS` streamer caveat (F-266) are new since its last pass. |
| **DeSilva Tutorial** | CORDIC | **⚑ FLAG — re-audit against v1.16.3.** It *is* in the wave, but for §1/§2 (Acknowledgments, Appendix A) only — its CORDIC material is untouched by «#222»/«#223» and unexamined against F-263. |
| All elements showing PASM fragments | `spin2-pasm2-integration.yaml` | **⚑ FLAG — F-268 class sweep**, filed below and deliberately not folded into a correction task. |

These flags are the drift signal `document-audit` drains on each element's next pass. They are
**not** Sprint 2 scope and must not be pulled into it silently — surface them to Stephen as a scope
decision.

---

## Stephen's review of the Sprint 2 gate release (2026-08-16, «#234») — F-276…F-283

> **Full dispositions and reasoning:** `engineering/planning/SPRINT2-VISUAL-REVIEW-NOTES-2026-08-16.md`.
> Eight observations (V-1…V-8) worked one at a time against the gate commit `fea28f1c`. Four became
> findings; the rest were scope and structure decisions recorded in that file.
>
> **All four are tasked into the voice-conformance family «#240»–«#248» and are absorbed into the
> per-manual pass rather than applied as point fixes** — applying them first and conformance-checking
> after would write the same prose twice and have the second pass judge what the first just wrote.
>
> **Two of these were found by the review, not by the sprint's own sweeps**, and that is the useful
> part: F-277's site sits in body text no Sprint 2 task touched. A findings-driven sweep sees the
> diff; it does not see the document.

### F-280 — `pnut_ts` survives in 16 masters as a command that does not run. `PARTIAL — the whole declared sweep APPLIED in opus-master 2026-08-25 («#301»); publication owed, per document`

**Found:** 2026-08-17 during the P2AN001/P2AN002 voice pass («#247»), by checking the compiler name
the two notes hand the reader against the name of the binary that exists.

**This was already adjudicated and only half-swept.** Commit `c203fa52` (2026-08-11) established the
finding on its merits: `command -v pnut_ts` finds nothing, the installed binary is `pnut-ts`, and the
tool's own usage banner reads *"PNut-TS: Usage: pnut-ts [optons] filename"*. SSDB and the PNut-Term-TS
guide were corrected then — 21 sites — and both voice guides were amended so it could not come back.
**The rest of the set was never swept.** Thirty-three occurrences remain across eighteen files, against
thirty-nine correct ones — a near-even split, so the set currently teaches both.

**Fixed in this pass (2 sites, the two notes being touched):** `P2AN001/opus-master/CHANGELOG.md:37`
and `P2AN002/opus-master/CHANGELOG.md:35`. Both are reader-facing — an app-note CHANGELOG is promoted
to the published `p2anNNN-changelog.md` beside its PDF.

**Remaining (31 sites, 16 files) — the class-wide sweep this finding owns:**

| Element | Sites |
|---|---|
| Getting Started Guide | `getting-started-body.md` ×1 — **highest reader risk**: a beginner's first compile |
| Architect's Guide | `architect-guide-body.md` ×1, `CHANGELOG.md` ×2 |
| ~~Assembly Language Manual~~ | ~~`CHANGELOG.md` ×1~~ — **CLEAR, verified 2026-08-22**: `pnut_ts` appears nowhere in `opus-master/`. (Its three *process* docs carried 10 tool-invocation uses; corrected the same day. The remaining hits in `audit/`, `archive/` and `code-validation/` are frozen records, and `external-inputs/pnut_ts_facts/` is a real path — all correctly left alone.) |
| PNut-Term-TS Guide | `CHANGELOG.md` ×1 (the body was swept at `c203fa52`; its CHANGELOG was missed) |
| deSilva | `archived-2025/README-COMBINED-MASTER.md` ×3 — **archived scaffolding, not shipped; excluded** |
| P2AN003 – P2AN007 | body ×17, `CHANGELOG.md` ×5 |

**Not swept here on purpose.** Conform-on-touch: these elements are not being touched by Sprint 2, and
pulling sixteen masters into a voice pass is the big-bang sweep the rule exists to avoid. Each takes it
at its next visit — this row is what makes sure the visit knows.

**The correction is one substitution** — `pnut_ts` → `pnut-ts` — with no prose consequence. Check each
site is the *command*; the project name in running text is properly **PNut-TS**.

> **SWEEP APPLIED 2026-08-25 («#301»). The conform-on-touch deferral above is discharged: the visit
> came.** All 27 reader-facing occurrences substituted across **14 files**, line counts unchanged
> (4,907 before and after), diff is exactly 27 insertions / 27 deletions.
>
> **⚠️ The row header's own arithmetic was wrong, and re-measuring it is how the extra defect turned
> up.** It reads *"Remaining (31 sites, 16 files)"*; the table under it sums to **30 sites / 15
> files**, because the `~~Assembly Language Manual~~ CHANGELOG ×1` row was struck through as CLEAR on
> 2026-08-22 and the header was never re-totalled. Measured on disk today: **30** occurrences across
> **15** files under `opus-master/`, of which **3** in **1** file are the excluded deSilva
> `archived-2025/README-COMBINED-MASTER.md` — leaving **27 in 14**, which is what was fixed. The
> table's per-element counts were all correct: Getting Started ×1, Architect body ×1 + CHANGELOG ×2,
> PNut-Term-TS CHANGELOG ×1, P2AN003–007 body ×17 + CHANGELOG ×5.
>
> **A second wrong name rode along on one of the lines, and is fixed with it.**
> `pnut-term-ts-user-guide/opus-master/CHANGELOG.md:106` carried *"`pnut_ts` + `pnut_term_ts`"* —
> **both** underscore forms, in the guide whose own `MANUAL-DESCRIPTOR.md:28` and `voice-guide.md:83`
> declare *"the underscore forms `pnut_ts` / `pnut_term_ts` are wrong and no such executable is
> installed."* `command -v pnut-term-ts` finds nothing under that spelling either; the installed
> binary is `/usr/local/bin/pnut-ts`. Corrected to `pnut-term-ts` in the same pass — leaving it would
> have fixed half a sentence.
>
> **Every site was checked for sense, not just substituted** — this finding requires it ("check each
> site is the *command*"). Counted off the pre-edit backups: **23 of the 27 are inside backticks**
> (13 as `` `pnut_ts -d` ``, 10 as bare `` `pnut_ts` ``), unambiguously the command. The **other 4**
> are the compound adjective *"pnut_ts-verified"* — `architect-guide/CHANGELOG.md:102` and `:114`,
> `architect-guide-body.md:19`, `getting-started-body.md:17`. Those are the one shape where this
> finding says **PNut-TS** might be proper instead; they were still taken to `pnut-ts` because
> "verified by running it" names the *binary*, and that is the form already shipping in running text
> at `p2-assembly-language-manual/opus-master/CHANGELOG.md:196` ("348 code examples audited with
> pnut-ts v1.51.7"). Two of the four (`architect-guide-body.md:19`,
> `getting-started-body.md:17`) sit inside the masters' `<!-- CONVENTIONS -->` authoring comments and
> reach no reader — corrected anyway, because a convention block that names a non-existent binary is
> how the next author reintroduces it. The result matches the form P2AN001/P2AN002 already ship
> (`P2AN001/opus-master/P2AN001.md:622`, `P2AN002/opus-master/P2AN002.md:357`), so the set no longer
> teaches both spellings. `grep -c pnut_ts` over `manuals/*/opus-master/` + `app-notes/*/opus-master/`
> is now **0** outside `archived-2025/`.
>
> **Deliberately NOT swept, and why:** the 3 sites in
> `p2-pasm-desilva-style/opus-master/archived-2025/README-COMBINED-MASTER.md` — archived scaffolding
> that ships to nobody, excluded by this finding's own table. Frozen records under `audit/`,
> `archive/` and `code-validation/`, and the real path `external-inputs/pnut_ts_facts/`, are likewise
> untouched.
>
> **Gates:** `audit-code-line-length.py --budget 76` and `audit-inline-code-ascii.py` exit 0 on all
> 14 files. **No occurrence was inside a code fence** — verified by mapping every changed line number
> against the files' fence ranges — so no example file changed, byte-identity is untouched, and
> `pnut-ts` compilation does not apply to this finding.
>
> **What remains is publication, not authorship.** Nine reader-facing documents now carry the
> correction in source and none of them has been re-released: Getting Started, Architect's Guide,
> PNut-Term-TS Guide, and P2AN003–P2AN007. Each ships it at its next release. **This is not a render
> gate** — a token substitution has no layout consequence — so «#302» need not look at it; it is a
> release-wave item.

## Published PDFs carry no machine-readable rights (2026-08-21) — F-316

### F-316 — every published PDF states CC BY-SA 4.0 and a joint copyright on its own page, and carries neither in its metadata. `PARTIAL — mechanism DONE and PROVEN 2026-08-22; adoption is per document`

**How it surfaced.** Stephen, reading the Streamer v1.1.0 metadata at the «#287» gate, asked whether
the PDF's rights should name both companies. The `Author` field is correct as written — Iron Sheep
Productions is the author, and authorship is not copyright — but the question exposed that the
copyright and licence are **absent from the metadata entirely**.

**Measured on the returned v1.1.0 PDF:**

```
Title:            P2 Streamer Programming Guide
Subject:          Comprehensive Reference for Propeller 2 Streamer Hardware
Author:           Iron Sheep Productions, LLC
Custom Metadata:  no
Metadata Stream:  no          <- no XMP at all
```

while `front-matter.md:112` reads *"Copyright © 2026 Iron Sheep Productions, LLC and Parallax Inc."*
and the page below it grants **CC BY-SA 4.0**. Nothing in
`platform/templates/p2kb-platform-foundation.sty` sets `pdfkeywords`, and `hyperxmp` is not loaded,
so no `dc:rights` is emitted.

**Why it matters more than its size suggests.** CC BY-SA exists to be machine-readable. An
aggregator, a search index or a model crawler reading these files sees a document with no licence —
so a deliberately-open set reads as unlicensed, which is the opposite of the intent.

**The split is real, and the fix must respect it.** Surveyed 2026-08-21 across every manuscript:

| Population | Count | Copyright line |
|---|---|---|
| Manuals, guides and all 7 app notes | 17 | Iron Sheep Productions, LLC **and Parallax Inc.** |
| `pnut-term-ts-user-guide` | 1 | Iron Sheep Productions, LLC **only** |
| `Donna-Manuscript` | 1 | private, separate author — out of scope |
| `p2-layout-torture-test` | 1 | instrument, no copyright page — out of scope |

So the string **must be single-sourced per document from `request.json`**, never hardcoded in the
platform. A platform constant would silently attribute Parallax to the one document they have no
part in — precisely the class of defect the metadata single-sourcing work («#283») was built to end.

**Proposed correction.** Two new `request.json` metadata keys (`copyright`, `license`), consumed the
way `\DocTitle` / `\DocAuthor` already are. Emit through `\hypersetup{pdfkeywords=…}`, which needs no
new package; add XMP `dc:rights` via `hyperxmp` **only if** the Forge's TeX Live carries it — that is
unverifiable from the container and must be probed on the interactive daemon rather than discovered
in a production build.

**Sequencing — IN THIS WAVE. Stephen's call, 2026-08-21, overriding a first recommendation to
defer it.** The initial reasoning was that a platform change invalidates the built Streamer PDF and
everything queued behind it. That is true and it is the wrong trade: **this wave is the metadata wave
by design** — «#283» converted identity strings to platform single-sourcing and this release is the
first time the full metadata set reaches the documents. Deferring rights to a later adoption round
means a SECOND metadata round-trip for every document, and an interval in which every published PDF
carries half its metadata. One round-trip, complete, is cheaper and correct. Get it right the first
time it ships.

**Not a manuscript defect.** Every copyright page is already correct and states both parties where
both apply. Nothing in any master needs editing.

**Status:** `PARTIAL — the mechanism is DONE and PROVEN on a returned PDF; the other 17 documents adopt at their next render.`

> **PROVEN 2026-08-22 on the returned Streamer v1.1.0 PDF — read from the artifact, not the log.**
> `Keywords` now reads *"Copyright 2026 Iron Sheep Productions, LLC and Parallax Inc.; licensed
> under CC BY-SA 4.0"*. `\DocCopyright`/`\DocLicense` join the `\Doc*` family, fed per document
> from its own `request.json`.
>
> **The build is byte-stable**: 91 pages, 24,737 words, and **ZERO pages whose text differs**
> from the pre-rights build — which is what a guarded metadata-only platform change should
> produce, and is now measured rather than assumed.
>
> **Two defects were caught by arming the gate against the returned build**, both mine, and both
> would have shipped: the first emitted string read *"Parallax Inc.. Licensed under"* because the
> template appended a full stop to a value that already ended in one (now a semicolon, fixed in
> the platform so none of the 17 documents still to adopt inherits it); and the gate itself was
> checking only that SOMETHING rights-shaped was present, never that the declared values actually
> arrived. It now verifies each one round-tripped. That is the second time in one day this gate
> passed on intent rather than artifact — worth remembering as a shape, not an incident.
>
> **Owed:** the other 17 documents, tracked in `PLATFORM-FEATURE-ADOPTION.md`'s new Rights column;
> and XMP `dc:rights`, which needs `hyperxmp` and stays gated on confirming that package exists in
> the Forge's TeX Live rather than assuming it. `Keywords` is the carrier today.

> **ADOPTION MEASURED ON THE ARTIFACTS, 2026-08-25 («#302»).** `pdfinfo` over all 15 files in
> `deliverables/documents/DOCs/`: **2 carry a rights `Keywords` string, 13 carry none.**
>
> - **Assembly Reference** — *"Copyright 2025-2026 Iron Sheep Productions, LLC and Parallax Inc.;
>   licensed under CC BY-SA 4.0"*
> - **Streamer Guide** — *"Copyright 2026 Iron Sheep Productions, LLC and Parallax Inc.; licensed
>   under CC BY-SA 4.0"*
> - **EMPTY:** Getting Started · I/O & Smart Pins · DeSilva · Debug Window · Architect's Guide ·
>   XBYTE · P2AN001…P2AN007
>
> Both adopted strings use the **semicolon** form, so the *"Parallax Inc.. Licensed under"*
> double-stop defect is confirmed absent from everything that has shipped — the platform fix held,
> and none of the 13 still to adopt can inherit it.
>
> **The `pnut-term-ts-user-guide` split is intact and is the reason this must never become a
> platform constant:** its row is ✅ in the adoption table with the ISP-only string, distinct from
> the 17 joint-copyright documents.
>
> **Two things remain owed, and NEITHER can be discharged in this container:**
> 1. **13 published documents adopt at their next render** on `EXEC_ENV_CANONICAL`.
> 2. **XMP `dc:rights` stays gated on whether `hyperxmp` exists in the Forge's TeX Live** — a probe
>    on the interactive daemon, Stephen's side. Until then `Keywords` is the carrier and
>    `Metadata Stream: no` is expected, not a defect. **Do not "fix" this by loading `hyperxmp`
>    speculatively in a production build.**

---

## Nine documents carry a request.json subtitle their own cover contradicts (2026-08-22) — F-317

### F-317 — the subtitle in `request.json` disagrees with the printed cover in 9 of 15 published documents, and adopting metadata single-sourcing is what makes that visible. `PARTIAL` (re-verified 2026-10-05 «#386»: deSilva and Debug Window now agree; seven app-note subtitles still contradict their covers) — **all 9 re-measured 2026-08-25 («#302»): unchanged, still drifting, none adopted**

**How it surfaced.** Stephen: *"fix README if needed, always."* Sweeping the public index's
subtitle lines against the PDFs found 10 apparent mismatches — but checking them against
`request.json` was the wrong comparison, because **`request.json` only reaches the PDF for a
document that has ADOPTED metadata single-sourcing**, and only three have. Re-run against the
**printed cover**, the picture inverted: the README was right in almost every case, and it is
`request.json` that is out of step.

**The real defect, and it is latent rather than shipped.** For an unadopted document
`request.json`'s subtitle reaches nothing, so the disagreement is invisible. The moment that
document adopts — `\DocSubtitle` → `pdfsubject` — that string **becomes the PDF's Subject** and
contradicts the subtitle printed on its own cover. **This already happened once**: «#283» hit it
on the Streamer Guide, and the rule recorded then is **the cover wins**.

| Document | `request.json` subtitle | printed cover says |
|---|---|---|
| `p2-pasm-desilva-style` | Build, Experiment, and Master the Propeller 2 | A Human-Centered Approach to Parallel Processing |
| `p2-debug-window-manual` | See What Your Program Is Doing — Nine Display Windows for the Propeller 2 | See What Your Program Is Doing |
| P2AN001 | Application Note P2AN001 — No External ADC | Measure an Absolute Voltage in Microvolts on a P2 Pin |
| P2AN002 | Application Note P2AN002 — Hardware Math on the P2 | CORDIC for Real Work |
| P2AN003 | Application Note P2AN003 — No External DAC | Generate Analog Waveforms and Audio on a P2 Pin |
| P2AN004 | Application Note P2AN004 — No External Counter or ADC | Read Real-World Sensors by Frequency, Rotation, and RC Timing on a P2 Pin |
| P2AN005 | Application Note P2AN005 — Run Several Jobs in One Cog | Cooperative Multitasking with Spin2 TASK Methods |
| P2AN006 | Application Note P2AN006 — Size Every Stack, Catch Every Overflow | Sizing Cog & Task Stacks |
| P2AN007 | Application Note P2AN007 — STRUCT Records, Shared Safely Across Cogs | Data Structures with the New Language Facilities |

**Correction.** Before each document adopts metadata single-sourcing, bring its `request.json`
subtitle to the string its cover prints — **the cover wins**, per «#283». Doing it at adoption
time is the natural moment: that is the render where the value first matters, and
`audit-pdf-metadata.py` will compare the Subject against `request.json` on the returned PDF, so a
wrong value fails the gate rather than shipping. For the seven app notes, note their cover puts a
*descriptive line* under the title — decide per document whether that line or the catalog tagline
is the subtitle, rather than sweeping one reading across all seven.

**Also fixed here (2026-08-22):** the public index's bold line for the Streamer Guide read *"A
Guide to the Propeller 2 Streamer, Its Modes and Function"* while the document it links to prints
*"Comprehensive Reference for Propeller 2 Streamer Hardware"*. That one WAS shipped drift — the
catalog misdescribing the download — and is corrected. Every other index line was verified against
its cover and is correct; the app notes deliberately use `Application Note P2ANxxx · <topic>` as an
index label while their **heading** carries the cover's title, which is a consistent scheme, not
drift.

> **RE-MEASURED 2026-08-25 («#302») — all nine `request.json` subtitles read off disk: every one is
> UNCHANGED from the table above. The drift is intact, and none of the nine has adopted.** So the
> defect is still latent rather than shipped, exactly as recorded — but see the sharpening below,
> which changes when it stops being latent.
>
> ⚠️ **`pdfsubject` IS wired, so "latent until adoption" now means "fires at the very next
> adoption".** This entry was written while F-300 step 4 said *"Do NOT wire `pdfsubject`"*. The two
> adopted PDFs measured today both carry a populated `Subject` (Assembly: *"Complete PASM2
> Instruction Set Documentation"*; Streamer: *"Comprehensive Reference for Propeller 2 Streamer
> Hardware"* — the **cover** string, i.e. «#283»'s cover-wins rule already applied). Neither is in
> the drift table, which is why nothing has shipped wrong yet. **That is luck of ordering, not a
> guard.** The next of the nine to render will publish its `request.json` subtitle as the PDF
> Subject and contradict its own cover.
>
> **So the correction is now a PRE-RENDER step, not a same-render one:** bring the `request.json`
> subtitle to the cover string **before** staging that document, and let `audit-pdf-metadata.py`
> confirm it on the returned PDF. The seven app-note rows still need the per-document decision this
> entry calls for (cover descriptive line vs catalog tagline) — **do not sweep one reading across
> all seven.**

**Status:** `PARTIAL — resolve each document's subtitle to its printed cover BEFORE the render that adopts metadata single-sourcing; 2 of 9 resolved (deSilva, Debug Window), the seven app notes still drifting (re-verified 2026-10-05 «#386»).`

## Open — enhancement proposals (new content, not corrections)

- **ENH-03 — a gating compile step for every code block in `deliverables/ai/P2/`.**
  > **DECIDED by Stephen 2026-10-08: build it now, as the first item of the close-out. From here
  > on it is a permanent part of the release gate** ("let's get this built and from here forward be
  > part of our actual gate!"). It is a hard gate in `release-yamls` and an edit-time check in
  > `yaml-knowledge-base-maintenance` on the files touched. Order: (1) the per-block markers
  > (`compile: program` / `fragment` / `never` + reason, with `never` asserted to fail); (2) fix
  > the prototype's auto-declare collision ("Symbol is already defined") before trusting any pass
  > rate; (3) wire the gate into both skills; (4) all close-out corrections are made under it.
  > F-381's "the example is correct" depends on it.

  > **PROGRESS 2026-10-08 — B1+B2 built («#400»); B3 classification «#403» and B4 wiring «#404»
  > open.** Design: `engineering/analysis/2026-10-08-enh-03-compile-gate-design.md` (approved).
  > Gate: `engineering/tools/validation/audit-kb-code-compiles.py`; manifest root
  > `engineering/tools/validation/kb-compile-manifest/` (sidecars, never shipped). Points (1) and (2)
  > above are delivered: classes live in the sidecar manifest, not in the YAML, and the proposer
  > attributes each collision to the one name that caused it. `--negative-control`: 17 controls
  > (the 11 designed plus 6 opposite-case companions) all hold, and each fires when its guard is
  > removed (arbiter re-run: PASS, 2.1 s). **Re-measured census** (supersedes the 1913/438 figure
  > above): 1130 files, 0 parse errors; **2963 candidates in 581 files** (2476 under a code-named
  > key, 897 of those single-line; 487 found by compiler-recognised shape only); 2066 multi-line
  > in 498 files, 155 with `debug(`. Proposer over all 2963: 438 program, 1687 fragment,
  > **836 FAIL (B3's triage input)**, 2 HARNESS. Speed (24 cores): a populated full sweep 26 s; the
  > proposer 2 m 13 s — the "~25 min" estimate above does not hold. PNut-TS hang on a file with no
  > final newline is worked around (the gate adds one) and filed as punch-list item 5.

  > **PROGRESS 2026-10-09 — B4 done («#404»): the gate is a permanent release gate.**
  > `validate-dod-release.py` runs `validate_kb_code_compiles()` (negative control, then the full
  > sweep with its own 900 s timeout — measured 27 s wall / ~520 s CPU on 24 cores; the inherited
  > 300 s would not cover a single-core machine). `audit-gate-arming.py --show-tiers` lists it
  > ARMED by the runner. `release-yamls` names it as a BLOCKING §1 precondition, a §1.5 standing
  > check (`--since "$PREV"` plus an audit of the manifest diff — moves into `never`/`not-code`,
  > new `assumes` names and deleted entries are the hunks auditors read), in §5.5's command list
  > and in *What a green gate does NOT certify*. `yaml-knowledge-base-maintenance` gained §2.6
  > *Compile the code you touched* and a hand-back line. A DoD run now includes it and is RED on
  > the 352 registered blocks: no release until the close-out fixes them, as decided. Full sweep
  > time on Stephen's machine is not yet measured. The ENH-03 build is complete; this entry closes
  > when the close-out release ships green.

  > **PROGRESS 2026-10-09 — B3 done («#403»).** Every candidate is
  > classified: **3077 blocks — 501 program, 1932 fragment, 17 never (asserted to fail), 627
  > not-code (each with its reason)**, in sidecars under `kb-compile-manifest/`. A full sweep takes
  > 27 s and fails on **352 blocks, every one REGISTERED** against a close-out study row (105
  > distinct rows) — none unclassified, none unregistered, no tooling gap left. Ten review groups,
  > each a fresh reviewer, verified by the arbiter in a fresh scratch root before writing the real
  > manifest; evidence in `engineering/analysis/2026-10-08-p2kb-close-out-evidence/`. The review
  > also produced **266 study rows** (S-001..S-266) — compile defects and the prose defects the
  > reviewers read on the way — in `engineering/analysis/2026-10-08-p2kb-close-out-study.md` §3.
  > Five tooling passes widened the harness honestly (version-gated built-ins, flow statements in
  > the net, result/VAR wraps, valued constants, STRUCT types, PASM labels, end-of-file `never`);
  > 37 negative controls, each shown to fire when its guard is removed. The census grew 2963 →
  > 3077 when the net learned flow statements (S-109). Two compiler questions went to the PNut-TS
  > punch list (items 6, 7), each to be checked against PNut first. Still outside the net by design:
  > single-line strings (S-256 asks whether tutorial one-liners should come in) and text YAML has
  > already cut (S-183/S-200: 47 served strings truncated at ` #`; needs its own gate).

  > **Drained for `language/pasm2` 2026-10-10 («#418»).** Every pasm2 finding in the manifest is
  > gone (86 entries in 29 files → 0 `finding:` under `kb-compile-manifest/language/pasm2`; the
  > 18 `S-137` quick_example entries were already compiling). The ` #` plain-scalar gate
  > (`audit-yaml-plain-scalar-comment.py`) reads 47 flagged in 15 files → 0; the D3 bare-constant
  > sites (`false`/`true`/`negx`/`posx`/`multi_cog_synchronization`) → 0. Stack: EF-094 — a 9th
  > push discards the oldest entry and entries are 32 bits (the "22 bits" claim is gone from
  > `stack_operations.yaml` and `architecture/cog.yaml`, whose push/pop lists also named CALLA/CALLB/
  > CALLD/RETA/RETB, which use no hardware stack); EF-101 — a zero XORO32 state is absorbing.
  > Wider findings fixed in the same pass: the ALTS+`JMP #0-0` computed-jump idiom (the immediate
  > branch assembles as a relative offset, so the substituted S field gives a wrong target) is now a
  > table of `JMP #case` entries entered with `JMP reg`; `architecture/cordic.yaml` `pollqmt` was
  > "check if CORDIC pipeline empty" (the QMT flag is set by a GETQX/GETQY with nothing queued);
  > the WAIT-family `timing.cycles: 2` is now `2+` as each page's encoding says (15 pages); the
  > Spin2 `spin2-pasm2-integration` `JMP @slowCode` register-indirect form is `JMP #\@slowCode`.

  *Filed 2026-08-21;
  Stephen's call, and he asked for it in these words: "we must, for all code in YAML files, compile
  that code and assure ourselves that it compiles correctly. We do not publish a release unless all
  the code publishes correctly."* Nothing in this project compiles KB code examples, which is how
  F-311…F-313 and F-315 shipped. **Census: 1913 code-shaped blocks across 438 files; only 118 are
  complete programs, so 1795 need a synthesized context.** Design points already settled:
  - **The blocker is not the compiler, it is that the KB never declares which strings are code.** A
    heuristic sweep pulled 166 of 541 PASM2-shaped blocks out of *prose* fields. So the first
    deliverable is a per-block marker — `compile: program` / `compile: fragment` /
    `compile: never` + reason — not a runner. A guessing gate cries wolf, and a gate that cries wolf
    gets ignored.
  - **`compile: never` must be ASSERTED TO FAIL**, not skipped. The KB teaches anti-patterns; a
    wrong-code example that quietly starts compiling means the wrongness was edited away.
  - **It proves LEGALITY, not correctness**, and must never be cited otherwise. F-312 is the proof:
    fixing `qvector y_val` so it assembles would have left X and Y still swapped.
  - **No build stamps** (PL-004). The gate runs against whatever compiler is installed; a bump that
    breaks something turns the release red, which is the gate working. That is also what makes the
    surviving `re-verify on a compiler version bump` notes deletable.
  - Prototype validated 2026-08-21: it asks the compiler which identifiers are declarable rather than
    carrying a keyword list that would rot. 4/4 known-bad caught, 4/4 known-good passed. Its known
    weakness is auto-declaration colliding with symbols a block defines itself, which produced
    `Symbol is already defined` on blocks that compile correctly by hand — fix that before trusting
    any pass-rate number from it.
  - Hooks: `release-yamls` as a hard gate (~0.8 s/block, ~25 min full sweep), and
    `yaml-knowledge-base-maintenance` on touched files so it fails at edit time, not release time.

- **ENH-02 — make the platform fail loudly on a code line that cannot fit.** *Filed 2026-08-21 when F-281 closed.* F-281's three over-wide lines were fixed and v1.1.3 shipped margin-clean, but **nothing stops the class recurring**: `p2kb-platform-code-coloring.lua` emits `\begin{Verbatim}[xleftmargin=-10pt]` with no break options at all ten sites, and the `breaklines=true` at `p2kb-platform-foundation.sty:317` is a pre-existing `\lstset` that the Verbatim path never consults. So an over-long line silently runs off the page and the compile log stays clean — the exact shape of every render defect this project has shipped. The source-side `audit-code-line-length.py` gate catches most of it, and `audit-pdf-margin-overflow.py` catches it after the fact; what is missing is the platform refusing to typeset it. Not a defect in any document — an absent guard.

- **ENH-01 — Harvest the Architect's Guide *project front-end* into a new KB node set.** *Scheduled
  2026-07-08 (deferred from the Architect's Guide v1.0.0 release); Stephen go/no-go before authoring.*
  Source: *The P2 Architect's Guide* v1.0.0, **Part I (Act I)**. The decomposition-reasoning layer
  (`architecture/decomposition/`) begins *at* "which cog owns what"; nothing in the KB captures the
  **pre-decomposition** front-of-project work Part I lays out. Candidate new node set — reusable P2
  **design-process** patterns that sit *above* the decomposition layer: feasibility-before-design ·
  **narrow-vs-broad comms selection** (I²C/SPI vs host-style ribbon) · **offload-vs-port /
  companion-device partitioning** · pin-budget → adapter-board · "characterization becomes the spec" ·
  firmware-loaded-device → loader. Also a small KB touch worth doing: **performance → P2-resource
  mapping** (which performance need → LUT RAM / PSRAM / CORDIC / streamer — Architect's Guide Act III
  P-7). **Do NOT harvest the Act III agentic principles** (about *using agents*, not the P2 — low KB
  value). Fuller rationale table lives in the manual's `PLANNING.md` (KB-harvest proposals).

---

## Open — TRACKED in the ingestion head (resolution lives there, not in a YAML edit)

- **F-123 — TAQOZ-Forth / ROM-Monitor capability detail rests partly on preliminary web research.** `TRACKED → ingestion` Grounding plan in `engineering/ingestion/sources/taqoz/taqoz-content-gaps-and-grounding-plan.md` (mine `ROM_Booter.lst`; verify vs Peter Jakacki's `TAQOZ.spin2`).
  > **Routing re-verified 2026-08-25 («#300») — still live, and one of its two inputs is missing.** The
  > routing target resolves: the grounding plan exists at the path above, and the first input is in hand —
  > `engineering/ingestion/sources/rom-booter/ROM_Booter.lst` **and** `rom_booter_v33_01j.lst` are both
  > present (the `v33_01j` copy is the one E-005 cites, so it is the mined edition). **The second input is
  > NOT in hand:** no `TAQOZ*.spin2` exists anywhere in the repo, so the *"verify vs Peter Jakacki's
  > `TAQOZ.spin2`"* half cannot run today. **What would settle it:** obtain Jakacki's `TAQOZ.spin2` source;
  > until then the ROM-monitor half is groundable from `ROM_Booter.lst` alone and the Forth-vocabulary half
  > is not. Stays `TRACKED → ingestion` — the preliminary web-research material
  > (`taqoz-web-research-preliminary.md`) remains community-tier and is still not citable.
  >
  > 🔴 **CORRECTED 2026-09-10 by F-421 — this plan names the WRONG listing.** *"mine
  > `ROM_Booter.lst`"* points at the **FPGA** build (`ver = "A"`, Prop123-A9/BeMicro-A9).
  > The chip's ROM is `rom_booter_v33_01j.lst` (`ver = "G"`, Prop2 Silicon v2) — same source
  > version v141, different build target. Mine THAT one; the FPGA listing carries FPGA clock
  > constants, a different SD call structure, and a reserved long that silicon uses for MBR
  > validation. Keep `ROM_Booter.lst` only as the labelled FPGA comparison point.

---

## Render-verification wave — defects found by READING the generated PDFs (2026-08-17/19) — F-284…F-294, F-299…F-301

**Origin.** Verifying the six generated wave PDFs page by page rather than reading their compile
logs. Every finding below was invisible to a clean log: LaTeX ate an operator, a filter split a
line, a glyph printed nothing, a gate skipped the blocks it was built to check. F-295…F-298 closed
at the XBYTE sprint closeout and are archived.

> **These sat under the wrong header until 2026-08-21.** The 2026-08-19 sweep archived
> F-259…F-263 but left their `## Community bench review — refaQtor` header in place, so all
> fourteen read as part of a third party's bench review. That header is now in the archive with
> the findings it introduced. Detected by `audit-register-hygiene.py` check 9.

### F-301 — the cross-ref filter's adopt-at-next-release rule was passed over about a dozen times, because nothing read the tracker. `PARTIAL` (re-verified 2026-10-05 «#386»: the structural fix landed; only P2AN003, P2AN005 and P2AN006 still lack the cross-ref filter) — **detected 2026-08-19 by comparing the tracker against every `request.json`**

**The rule, written into `CROSSREF-FILTER-ADOPTION.md` when the filter shipped 2026-06-26:**
*"The next time each manual is released (for any reason), its release MUST add
`p2kb-platform-crossref` to that manual's `request.json` `lua_filters` and visually audit the
rendered PDF."* The tracker even names its own consumer — *"`release-manual` Phase 1/Phase 4
**should** consult this tracker."*

**Measured, not assumed.** Every workspace `request.json` read directly against the tracker's rows:

| Document | Tracker | In `request.json`? | Releases since the rule |
|---|---|---|---|
| Assembly | ⏳ pending, at v3.1.0 | **no** | v3.1.1 → v3.1.6 |
| DeSilva | ⏳ pending, at v3.0.1 | **no** | v3.0.2 → v3.0.6 |
| Debug Window | ⏳ pending, at v1.0.1 | **no** | v1.0.2 → v1.1.3 |
| Getting Started | ⏳ pending, at v1.0.0 | **no** | v1.0.1 → v1.0.3 |
| Architect | ⏳ "in development" | **no** | released v1.0.3 |
| XBYTE | **absent from the table** | **no** | v1.0.0, v1.1.0 |
| 7 app notes | **absent from the table** | **no** | 20+ |
| IOSP | 🔧 adopting (pilot) | yes, ordering correct | audit never recorded |
| Streamer | ✅ adopted + audited | yes, ordering correct | — |

**Only two of fifteen ever adopted.** IOSP's row still reads "awaiting Stephen's regen + visual
audit" although it has released three times since, so its filter has certainly rendered — the
**audit** is what is unrecorded, and that half is the half that matters (a mis-fired auto-link is
exactly what the audit exists to catch).

**The statuses are not wrong. Nothing read them.** Every row above is an accurate record of a
decision that was then never consulted at the moment a release happened. This is the same failure
as [[F-281]]'s «#250» in a different costume — a correct record that is not where the decision gets
made — and it is why adoption state moved into `PLATFORM-FEATURE-ADOPTION.md`, which
`prepare-manual` consults on every prepare rather than "should" consult on release.

**FIX — structural, landed 2026-08-19:** one per-document × per-feature matrix
(`PLATFORM-FEATURE-ADOPTION.md`), seeded from **detected** state rather than from what each tracker
claimed, plus a `prepare-manual` check that surfaces a document's outstanding ⏳ features as work
owed **this** release. `CROSSREF-FILTER-ADOPTION.md` keeps the mechanism (including the mandatory
crossref-before-tables ordering) and its status table is frozen as history.

**Still owed per document:** the adopt + visual audit itself, at each document's next release —
that has not been shortcut, only made visible. **ssdb and pnut-term-ts release next and both sit at
⏳**, so they are the first two chances to stop the count growing.

> **RE-MEASURED 2026-08-25 («#302») — read out of every workspace `request.json`, not off the
> tracker, and the two agree row for row.** `p2kb-platform-crossref` present in the `lua_filters`
> list:
>
> | | Documents |
> |---|---|
> | **ADOPTED (4)** | Assembly Reference · I/O & Smart Pins · Streamer Guide · **PNut-Term-TS User Guide** |
> | **⏳ still owed (11 P2 documents)** | Architect's Guide · Debug Window · Getting Started · DeSilva · XBYTE · Single-Step Debugger · P2AN001…P2AN007 |
> | out of scope | `ai-privacy-guide`, `Donna-Manuscript` (private, non-P2), `p2-layout-torture-test` (instrument) |
>
> **The count stopped growing, which is the first evidence the structural fix works.**
> `pnut-term-ts-user-guide` was one of the two "first chances" this entry named, and it **took**
> the feature — adopted **and audited 27 of 27 on the returned PDF** (2026-08-23), the audit half
> that IOSP's pilot row never recorded. The other named chance, **Single-Step Debugger, is still
> ⏳** and is the next test of it.
>
> **This stays `CONFIRMED` because the per-document work is genuinely outstanding, not because
> anything is unknown.** Two things ride every future adoption and must not be dropped:
> **`p2kb-platform-crossref` MUST sit between `figures` and `tables`** (`tables` flattens each cell
> to a string and would leave table-borne refs dead — verified ordering in all four adopted
> `request.json`s), and **the visual audit on the returned PDF is the half that matters**, because
> a mis-fired auto-link is exactly what it exists to catch.

### F-300 — every published PDF in the set ships with empty Title and Author properties. `PARTIAL` — **MECHANISM LANDED + PROVEN 2026-08-19; 10 of the 17 published PDFs have adopted, 7 owed at their next render (re-measured 2026-09-21, «#344»)**

> **RE-MEASURED ON THE RELEASED ARTIFACTS 2026-09-21** («#344») — `pdfinfo` over every PDF in
> `deliverables/documents/DOCs/`, read from the shipped files themselves, not from a render log and
> not from this register. **10 of 17 now carry both Title and Author** (all `Iron Sheep Productions,
> LLC`), against 2 of 15 at the 2026-08-25 measurement. The set grew by two documents in the
> interval, so the denominator moved as well as the numerator.
>
> **Still empty, and each resolves at that document's next render — this is the expected shape of
> this finding, not debt:** `P2AN003` · `P2AN005` · `P2AN006` · `P2AN007` ·
> `P2-Architect-Guide` · `P2-Debug-Window-Manual` · `P2-XBYTE-Programming-Guide`.
>
> Status stays open deliberately: it is manual-head and per-document, so it cannot close until the
> last of those seven re-renders. It is `PARTIAL` rather than `PENDING-VALIDATION` because the
> mechanism is proven and adopting is now routine — what remains is render scheduling, not
> validation.

> **ADOPTION MEASURED ON THE ARTIFACTS, 2026-08-25 («#302») — `pdfinfo` over every file in
> `deliverables/documents/DOCs/`, not read off the tracker.**
>
> | State | Count | Which |
> |---|---|---|
> | **Title + Author + Subject + Keywords populated** | **2** | Assembly Reference (`P2 Assembly Language Reference Manual` / `Iron Sheep Productions, LLC`), Streamer Guide (`P2 Streamer Programming Guide` / same) |
> | **all four fields still EMPTY** | **13** | Getting Started · I/O & Smart Pins · DeSilva · Debug Window · Architect's Guide · XBYTE · P2AN001…P2AN007 |
>
> The mechanism is also proven on two documents that are **not yet published to `DOCs/`**
> (Single-Step Debugger, PNut-Term-TS User Guide), so four conversions exist in total.
>
> **This stays `PENDING-VALIDATION`, and it closes per document, on a render — never on an edit
> here.** Each of the 13 adopts by rendering on `EXEC_ENV_CANONICAL`; there is no container-side
> action that can advance it. Per-document state is `PLATFORM-FEATURE-ADOPTION.md`, which
> `prepare-manual` consults, and the measurement above agrees with it row for row.
>
> ⚠️ **`pdfsubject` IS being populated**, contrary to this entry's step 4 (*"Do NOT wire
> `pdfsubject`"*): both adopted PDFs carry a `Subject`. That does not misreport either of them —
> neither appears in **F-317**'s drift table — but it means F-317 is **live at every adoption**, not
> deferred, and each of the 13 must have its `request.json` subtitle reconciled to its printed cover
> **before** it renders.

> **RESOLUTION (2026-08-19).** The fix is **not** the one-line `pdfusetitle` this entry proposed —
> that would have populated the info dictionary and left the cover as a second hand-maintained copy
> of the same five strings, and would have shipped *wrong* titles on 9 of 15 (see the template table
> below). What landed instead: **every identity string lives once, in the document's `request.json`
> metadata, and reaches both the PDF info dictionary and the cover page from there**, via
> `\DocTitle`/`\DocSubtitle`/`\DocVersion`/`\DocDate`/`\DocAuthor` defined in
> `p2kb-platform-foundation.sty` (§ DOCUMENT METADATA). The macros carry the *value*; the cover keeps
> its *presentation*.
>
> **Proven on the interactive daemon, four round-trips, by reading the rendered PDF** — not the
> success flag. Both first converts (Single-Step Debugger, PNut-Term-TS User Guide) came back with
> compile logs clean on every serious signature and Title/Author/Subject populated for the first
> time, covers rendered and looked at. Commit `09958b0a`.
>
> **Unconverted documents are safe:** the foundation `\providecommand`s all five macros empty, so a
> template that has not opted in writes exactly what it wrote before. **Per-document adoption state
> is `PLATFORM-FEATURE-ADOPTION.md`**, and `prepare-manual` now reads it. The analysis below stands
> as the record of how the fix was found; only the proposed one-liner is superseded.

**Surfaced by** the Streamer v1.0.9 release verification — reading the delivered PDF's metadata
dictionary, then checking whether it was a Streamer regression. It is not: **all 15 PDFs in
`deliverables/documents/DOCs/` report `(empty)` for both `title` and `author`** — eight manuals and
seven app notes. Only `creator` (`LaTeX with hyperref`) and `producer` (`xdvipdfmx`) are set.

**What a reader sees.** A PDF viewer's title bar and Document Properties fall back to the *filename*
instead of the document's name, and anything indexing the file — a search tool, a library, a
citation manager — finds no title or author to key on.

**The mechanism, traced end to end.** The `.latex` template sets `\title{P2 Streamer Programming
Guide}` (generated `.tex` line 31), and `p2kb-platform-foundation.sty:259` sets a `\hypersetup`
block — but that block configures **only** link colors and bookmarks. It never sets `pdftitle` or
`pdfauthor`, and **hyperref does not derive them from `\title{}` on its own**; that requires either
`pdfusetitle` or explicit keys. So the title exists in the document body and never reaches the PDF
info dictionary.

**FIX (one line, in the shared platform):** add `pdfusetitle` — or explicit
`pdftitle={...}, pdfauthor={...}` — to the `\hypersetup` block at
`p2kb-platform-foundation.sty:259`. **Zero layout risk**: it writes the PDF info dictionary only and
cannot reflow a page. This is what distinguishes it from [[F-299]], which is parked because it
*does* move type.

**Corrects a claim in our own process doc.** The `prepare-manual` skill states that a `request.json`
metadata change "feeds PDF properties, not just the build." For this manual-production path that is
**not true** — the template hardcodes `\title{}`, and nothing carries `request.json`'s
`metadata.{title,author,version}` into the PDF info dictionary. Re-staging `request.json` on a
document switch is still mandatory for a different and real reason (input/template/filters), so the
rule stands; only its stated justification about PDF properties is wrong. Fix that sentence when the
platform fix lands.

**Sequencing.** No manual should re-render just for this. Let it ride with the next render each
document takes anyway, and take it in the same set-wide sweep as [[F-299]] — one `forge-test` pass,
two set-wide render changes.

> **Stale reference removed 2026-08-19.** This sentence named the fancyvrb `breaklines` work «#250»
> as a third member of the sweep. That work was **REJECTED 2026-08-17** on the round-trip evidence
> (see [[F-281]]); the reference was written after the rejection and never checked against it. The
> sweep is F-300 + F-299, and F-299 is polish. There is no breaklines work to schedule.

⚠️ **TRAP FOR WHOEVER TAKES THIS FIX — the two title sources already disagree.** Because nothing
consumes `request.json`'s metadata today, nobody has had to keep it in step with the cover, and it
has drifted. On the Streamer: the **cover** reads *"Comprehensive Reference for Propeller 2 Streamer
Hardware"* while `request.json` reads *"Comprehensive Reference for the Propeller 2 Streamer"*. The
moment `pdftitle`/`pdfsubject` start being populated, whichever source the fix wires up becomes
reader-visible, and a stale one ships silently. **Before adopting: audit cover-vs-`request.json`
across all 15 documents and reconcile, then decide which source is authoritative** (the cover is
what a reader actually sees, so it should win). Do not wire the metadata through without that pass.

**THAT AUDIT IS NOW MEASURED (2026-08-19), and the drift is systemic, not a Streamer typo.** Comparing
each master's cover block (`\fontsize{36}…\bfseries` title + `{\Large\itshape …}` subtitle) against
its `request.json` `metadata.subtitle`, over the 15 published documents:

| Verdict | Count | Which |
|---|---|---|
| **SAME** | 3 | Architect, Assembly, Getting Started |
| **DRIFT** | 8 | Debug Window, Streamer, P2AN001, P2AN002, P2AN003, P2AN004, P2AN005, P2AN007 |
| **cover block not matched by this scan** | 4 | IOSP, deSilva, XBYTE, P2AN006 — a different cover shape, **unresolved, not clean** |

**Two of the drifts are kinds of drift, not typos, and they change what the fix has to decide:**
1. **The app notes disagree structurally.** `request.json` carries a *catalog label* — "Application
   Note P2AN001 — No External ADC" — while the cover carries a *reader subtitle*: "No external ADC —
   a single-pin instrumentation ADC…". Neither is a stale copy of the other. Wiring the cover through
   verbatim drops the P2AN00N designator from the PDF's Title; wiring `request.json` through gives
   every app note a title that is not what its cover says. **Decide this before touching the
   platform** — likely `pdftitle` = title + designator, `pdfsubject` = the reader subtitle.
2. **Cover strings contain LaTeX.** PNut-Term-TS's cover subtitle carries a literal `\\` line break.
   PDF info-dictionary fields are plain text, so any such markup must be stripped, not passed through
   — one more reason `pdfusetitle` (which takes `\title{}` as-is) is not automatically the right
   mechanism for the subtitle half.

Truncation was not checked: two of these subtitles run past 50 characters and the register scan
compared full strings, so the counts above are exact for equality but say nothing about length limits.

---

**⚠️ THE SUBTITLE DRIFT IS NOT THE GATE. The gate is the templates, and nobody had looked at them
(traced 2026-08-19).** `pdfusetitle` populates `pdftitle` from `\title{}` and `pdfauthor` from
`\author{}` — it never touches the subtitle. So the drift table above gates only a `pdfsubject` we do
not have to wire. What actually decides whether this fix can be turned on and left to ride is what
each template declares, and **9 of the 15 declare something wrong:**

| Template `\title{}` | Documents | Verdict |
|---|---|---|
| `P2 Application Note` (hardcoded, SHARED) | **all 7 app notes** | **BROKEN** — `pdfusetitle` gives seven distinct documents one identical title. Worse than empty in a library or index. |
| `P2 XBYTE Programming Guide` | XBYTE | **STALE** — the released v1.1.0 cover reads *"P2 Interpreters & Emulators Guide"*. The template kept the pre-retitle name. |
| *(no `\title` and no `\author` at all)* | deSilva | **EMPTY** — would stay broken after the fix. |
| correct, matches cover | Architect, Assembly, Debug Window, Getting Started, IOSP, Streamer | ready |

`\author{Iron Sheep Productions, LLC}` is correct in every live template **except deSilva's**, which
has none.

**The one fact that makes all of this safe: `\title{}` is never rendered.** Every cover in the set is
hand-built in the master's `front-matter.md` (`\fontsize{36}{42}\selectfont\bfseries …`). There is no
`\maketitle` anywhere in the published set — the only one in the tree is in `ai-privacy-guide`, which
is not a published document. **So `\title{}` is metadata-only, and changing it cannot move a single
point of type on any page.** That is what turns this from a render-risk change into a ride-along.

**REVISED PLAN — prep in one commit, no renders, then ride:**
1. **Switch every live template from a hardcoded `\title{…}` to `\title{$title$}` / `\author{$author$}`.**
   `request.json` becomes the single source and a template can never go stale against its document
   again — this is what fixes the seven app notes and XBYTE at once, and it is durable rather than a
   catalog of literals to maintain. Verified safe: **`request.json` `metadata.title` equals the cover
   title for 14 of 15**, including all seven app notes (the cover carries the designator on its own
   eyebrow line — *"Propeller 2 • Application Note P2AN006"* — above the title, so nothing is lost).
2. **deSilva is the one real conflict, and it is BOTH fields.** Released cover: *"P2 Assembly
   Programming"* / *"A Human-Centered Approach to Parallel Processing"*. `request.json`:
   *"Discovering P2 Assembly"* / *"Build, Experiment, and Master the Propeller 2"*. The cover wins →
   update `request.json`, then give `p2kb-desilva.latex` the same `$title$`/`$author$` pair.
3. **Add `pdfusetitle`** to the `\hypersetup` at `p2kb-platform-foundation.sty:259`.
4. **Do NOT wire `pdfsubject`.** Leaving it out defers the whole subtitle question above at zero cost;
   revisit it as its own item whenever someone wants Subject populated.
5. **Add a `PLATFORM` ledger line and let each document absorb it at its next natural render.**
   Precedent for the standing: the 2026-07-13 mnemonic-bold line — *live-but-benign, not outstanding
   debt*. No manual re-renders for this.

**One `forge-test` still confirms three things before adoption**, none of them layout: that `$title$`
substitution actually reaches `\title{}` on this path, that `&` survives into the info dictionary
(IOSP *"P2 I/O & Smart Pins User Guide"*, P2AN006 *"Sizing Cog & Task Stacks"*), and that `pdfauthor`
lands. Read the output PDF's metadata dictionary, not the compile log.

### F-299 — wide `tblr` tables overhang the right text edge by ~5–6pt, in the platform, not the manual. `CONFIRMED` — **POLISH, NOT A GATE FAILURE: it is inside the project's own 20pt tolerance (re-graded 2026-08-19, same day, see the correction at the end)**

**Surfaced by** the Streamer v1.0.9 daemon pre-verify — a whole-document margin measurement of the
rendered PDF (every text span's `x1` against the 540pt text edge), not by the compile log, which was
clean on every serious signature in both the v1 and v2 renders.

**The defect.** Two of the Streamer's wide mode-reference tables push their rightmost column past
the text block: §6.2 *RDFAST → Pins/DACs* by **6.1pt** (`DAC Bits` header) and §8.x *Pins/DACs →
Hub* by **5.3pt** (`Hub Write` header). Visible as the table's horizontal rules extending past the
running-header rule directly above them. The compile log reports these as `Overfull \hbox
(26.6406pt too wide)` — the larger number is the whole `tblr` box including padding; the visible
overhang is the 5–6pt the measurement above reports.

**Why it is the platform's, not the manual's.** The column widths are computed by
`p2kb-platform-tables.lua`, which every manual in the set loads. Nothing in the Streamer's markdown
sets a width. A manual-side "fix" would mean hand-tuning a table the filter is supposed to own.

**NOT the two tables an earlier note predicted.** The Streamer release note expected the
`p2kb-platform-tables.lua` column fix to absorb "2 over-wide `Constant | Value | Description`
tables". These two are **6-column** `Mode | Symbol | Type | Pins | DAC Channels | DAC Bits` tables —
a different shape the fix does not reach. The prediction was not wrong about its own targets; it
was applied to the wrong pair. **A status note naming a fix is not evidence the fix covers what you
are looking at** — measure the artifact ([[feedback_status_line_is_not_evidence]]).

**Deliberately not fixed in this release.** A column-width change in
`p2kb-platform-tables.lua` reflows tables in **every** manual, so adopting it while Streamer is
mid-render means re-verifying the whole set against a changed table model for 6pt of rule overhang.
Schedule it when no manual is mid-render, and expect the absorbing manual's next render to shift
table layout. **Pair it with [[F-300]]** — both are set-wide render changes whose failure mode is a
page that looks fine in the log, and both want one `forge-test` sweep across the set rather than two.

> **Stale reference removed 2026-08-19.** This paragraph cited the fancyvrb `breaklines` work «#250»
> as the precedent it followed and the partner to pair with. That work was **REJECTED 2026-08-17**
> ([[F-281]]) — before this entry was written. The scheduling rule it borrowed is sound and stands on
> its own; the partner is F-300.

**Scope when taken:** measure every manual, not just the Streamer — the filter is shared, so any
manual with a 6-column table is a candidate.

---

⚠️ **CORRECTION, same day, before this entry could mislead anyone — I RE-GRADED MY OWN FINDING.**

I measured this with a hand-rolled PyMuPDF scan at a **4pt** threshold. **The project already has a
sanctioned instrument for exactly this** — `engineering/tools/validation/audit-pdf-margin-overflow.py`
— and I did not use it. Run against the shipped v1.0.9 PDF it reports:

```
text-block right edge: prose 540.0pt, code 540.0pt   (tolerance 20pt)
CLEAN  nothing crosses the margin (76 pages measured)
```

**The gate's tolerance is 20pt by design. These tables are 6.1pt and 5.3pt — comfortably inside it.**
So both statements are true and the second is the one that sets priority: the overhang is real and
visible if you look for it (the table rule extends a hair past the running-header rule), and it is
**not** something the project's own margin gate would ever block on.

There is direct precedent for accepting far more: the IOSP v1.0.9 PUBLISH line accepts a chart
bleeding **~24pt** past the text block on evidence — zero overlapping spans measured, every cell
readable — with the explicit note that *magnitude is never the verdict*. A 6pt rule overhang with no
overlap is a smaller version of the same accepted case.

**Re-grade: this is POLISH, not a defect owed.** Still worth taking in the set-wide sweep with
[[F-300]] because the fix is cheap once the platform is open anyway — but it must not be
described as a defect blocking anything, and no manual should re-render for it.

**The transferable lesson — the one worth more than the finding.** Reach for the project's own
instrument before hand-rolling a measurement. Mine was not wrong, but it carried **no calibrated
threshold**, so it reported a number without the judgement that makes the number mean something, and
I very nearly filed a tolerance-conformant table as a defect owed. A raw measurement is not a
verdict; the tolerance IS the verdict ([[feedback_validation_tool_verdict_is_a_claim]] — the inverse
case, where the tool PASSES and the hand-rolled scan is the one overstating).

> ### DISPOSITION CONFIRMED 2026-08-25 («#300») — the re-grade stands; nothing re-measured, nothing re-argued
>
> Carried on «#300»'s roster and **closed here as POLISH, per the same-day correction above.** The 6.1pt and
> 5.3pt overhangs sit inside this project's **20pt** margin tolerance, so
> `audit-pdf-margin-overflow.py` — the sanctioned instrument — reports the shipped v1.0.9 PDF **CLEAN across
> all 76 pages**. **The tolerance IS the verdict.**
>
> **Deliberately NOT re-measured.** A disposition already made on evidence does not get re-litigated by a
> later agent hoping for a different number; re-running the hand-rolled 4pt scan would only reproduce the
> mistake the correction above documents. **No PDF was re-graded and no manual re-rendered for this.**
>
> **Not a gap and not a defect owed** — it is scheduled work with no blocker: take it in the set-wide
> `p2kb-platform-tables.lua` sweep, paired with **F-300**, when no manual is mid-render. Nothing in this
> sprint is waiting on it, and **no document may cite it as blocking**.
