# From-Chip study findings — register sprint plan
Closed: 2026-12-01 - audit: engineering/history/sprints/2026-12-01-FROM-CHIP-FINDINGS-REGISTER-CLOSEOUT.md

**Opened:** 2026-12-01 · **Head:** ingestion (`active_element` `ingestion:from-chip-fixes`) · **Status:** Planning
Gate met 2026-12-01 (three audit rounds); STARTED 2026-12-01 (§ Sprint start); tasked 2026-12-01 («#522»–«#526»,
§ Tasks).
**Source:** `engineering/analysis/2026-12-01-from-chip-study/STUDY.md` (findings S1–S9; S1 and S2 done 2026-12-01).
**Companion:** a separate bench-visit plan for the 82 hints that owe a bench run (count: STUDY.md Part 4 tally,
PARTLY 54 + NEW 25 + disagreeing 3; Stephen, 2026-12-01: "yes #1 two plans"). This plan files the bench arms tied to its own findings and designs none.

## Scope (Stephen, 2026-12-01)

**In:** register work for S3–S9. The YAML hold stands.
- **S4:** the Silicon Doc's GETBRK CT-bit self-contradiction.
- **S5:** the `smart_pins.yaml:27` alias missing from F-696's list.
- **S6:** LOC's cog-relative unit, which rests on a compile proof only.
- **S7:** the Silicon Doc's pulse-mode self-contradiction.
- **S8:** five served lines a hint disputes.
- **S9:** withdrawn at the round-1 gate audit; §3 records why.
- **S3:** the `from-Chip/` folder note.
- **The Silicon Doc checked against itself** (§6): added at the final scope adjustment, 2026-12-01.

**Out:**
- Any edit under `deliverables/ai/P2/` (the YAML hold, 2026-11-10). Served defects are filed for batch v1.26.1.
- Designing or running bench programs. That is the companion plan.
- Any manual or app-note edit.
- Committing the untracked `from-Chip/` inputs (Stephen's standing instruction).

## Standing rulings (quoted, dated)

- **Trust**, 2026-11-25: *"Only document revisions of the Parallax official documentation carry the trust that we
  need"*; Chip's input is *"only hints that we would need to prove"*. Recorded at `AUTHORITATIVE-SOURCES.md:492`,
  `:500`.
- **Every from-Chip item is a hint**, 2026-12-01: *"remember this all are just hints that we need to chase to
  ingested sources or bench runs"*.
- **YAML hold**, 2026-11-10: no YAML changes; batch v1.26.1 is held (`P2KB-CORRECTION-FINDINGS.md:26`).
- **Bench pins:** our tests use only P0–P7 and P32–P47, or no pins (memory `reference_bench_free_pins`).
- **Erratum classes:** a document conflict goes to `SOURCE-ERRATA.md`. A served defect goes to
  `P2KB-CORRECTION-FINDINGS.md`. A planned bench test goes to `VERIFICATION-OPPORTUNITIES.md`.

## Entry state (measured 2026-12-01 at `62e1222a`)

- Counters:
  - `SOURCE-ERRATA.md:6` next `E-096`;
  - `P2KB-CORRECTION-FINDINGS.md:28` next `F-736`;
  - `VERIFICATION-OPPORTUNITIES.md:11` next `VO-J-089`.
- Gates (each run 2026-12-01 for the closeout's exit baseline, from `engineering/tools/validation/`):
  - digit-density CLEAN 76 (`audit-extraction-digit-density.py --all`);
  - row-artifacts CRIT 0 · WARN 10 · INFO 1 (`audit-ingestion-row-artifacts.py`);
  - hygiene CLEAN on all three registers (`audit-register-hygiene.py --quiet <register>`);
  - errata summary CLEAN, block lines 8–139 (`audit-errata-summary-lines.py`);
  - gate arming CLEAN (`audit-gate-arming.py`);
  - kb-pending: v1.26.0, 0 uncommitted, 94 open (`audit-kb-pending.py --session`).

## Sprint start — 2026-12-01

Stephen's go, 2026-12-01: *"yes as recommended"*, answering "start the register sprint now; write the bench plan
when it's done".
- **Build number:** none. `BUILD_VERSION_LOCATION` is N/A for the ingestion head (`.claude/skill-conventions.md:112`).
  This sprint tags nothing.
- **Working tree** at `ea8202f6`: no tracked edits. Untracked:
  - the by-design inputs (`external-inputs/fmAgent-NO-COMMIT/` and the three `from-Chip/` inputs; Stephen's
    standing instruction is that they stay uncommitted);
  - two working records (`engineering/analysis/2026-11-13-agent-findings-triage/`,
    `engineering/analysis/2026-12-01-from-chip-study/`).

  Nothing needs committing before the sprint.
- **Tracking:** 0 completed tasks on the board (archived at the last closeout); 74 context keys. 5 pending tasks,
  none of this sprint's, each already dispositioned by Stephen: «#432» and «#431» suspended 2026-10-15; «#435»,
  «#436» and «#437» held under the YAML hold. None folds in.
- **Entry baseline** (ingestion head: the gate sweep, per the sprint-start overlay), re-taken at `ea8202f6`:
  - digit-density CLEAN 76;
  - row-artifacts CRIT 0 · WARN 10 · INFO 1;
  - register hygiene CLEAN on all four registers (`SOURCE-ERRATA.md`, `KNOWLEDGE-GAPS.md`,
    `P2KB-CORRECTION-FINDINGS.md`, `VERIFICATION-OPPORTUNITIES.md`);
  - errata summary CLEAN, block lines 8–139;
  - gate arming CLEAN;
  - kb-pending v1.26.0 · 0 uncommitted · 94 open;
  - guide conformance PASS, 49 files.

  Clean, so no baseline task.
- **Punch list re-read:** nothing new since the Planning Gate's pass; no item added.

## 1. The two Silicon Doc self-contradictions as errata (S4, S7)

**Why.** Each is a kind-(i) conflict that no register carries. The served page copies one half of each.

**Starting point.**
- **S4 (GETBRK):** `silicon-doc-text.txt:2036-2044` (event 1 = CT1, …) against `:2581-2583` (D[03] = CT1, D[01] =
  CT3). The served copy is `getbrk.yaml:46-47`. The conflict sweep's T10 row is `FORMAL-SET-CONFLICT-SWEEP.md:302`.
- **S7 (pulse mode):** `:3972` (the counting rule gives 1-0-0 for X = $0002_0003) against `:3980` (the example
  says "0-0-1"). The Hardware Manual repeats the example: `p2-hardware-manual-text-2026-11-27.txt:1106`. Re-read
  that line before citing it; the reader cited it, the arbiter did not open it. The served copy is
  `smart-pin-00100-pulse-cycle-output.yaml:27`, `:84`, `:90`.

**Target.**
- **E-096 (GETBRK) and E-097 (pulse).** Each is in the register's entry form (`SOURCE-ERRATA.md:2741`, E-095, is
  the model): a sides table quoting each passage verbatim with locators, OUR FINDING, the "would it disappear"
  test, the evidence tier, and *Reached our KB?*. Kind (i). Each names the bench arm that would settle which half
  the chip follows (§4), and the hint that pointed at it, as a hint, not a side. E-096's hint is
  `p2kb-findings-2026-11/p2kb-findings-2026-11.yaml:17` (`getbrk_ct_event_bits`); E-097's is
  `p2kb-findings-2026-11-complete.yaml:754` (`pulse_mode_is_high_first`).
- **Status `CONFIRMED`, following the register's precedent for a document conflict only the bench can settle:
  E-081** (`SOURCE-ERRATA.md:2450`, its OUR FINDING at `:2458-2460`, with G-045 at `KNOWLEDGE-GAPS.md:73`).
  - **OUR FINDING** states the self-contradiction unhedged, and ends as E-081's does: *"Not established: which
    half the silicon follows (G-NNN)."*
  - **Each entry gets a Part A gap row in `KNOWLEDGE-GAPS.md`** (G-050 for E-096, G-051 for E-097; counter to
    G-052): status OPEN, "closable by bench, no jumper", naming its VO row (§4), in G-045's form.
  - No `SOURCE-ERRATA.md` Part B row: E-081 has none, and that Part B holds only a struck E-006 row.
- **F-736 (GETBRK) and F-737 (pulse)** in a new section, "Found by the from-Chip study (2026-12-01)". Each:
  - names the served lines and the E-entry;
  - gives as its proposed correction (for Phase 2) to mark the bit assignment, or the waveform order, unknown,
    citing both halves, until the bench settles it. This follows the KB-YAML carve-out (a wrong or disputed claim
    is removed or marked unknown meanwhile, `.claude/doctrine-overlay.md`). It supersedes the study's "the served
    page follows the document" (STUDY §6 Q2), which §7 updates;
  - carries `KB decision: in batch v1.26.1`.
- `FORMAL-SET-CONFLICT-SWEEP.md:302` (T10) gets one dated line linking E-096, so the sweep's record of that topic
  is not left reading "not filed".
- **Filing order and counts.** §1's two entries and §6's *n* new entries are filed together, after §6's reading,
  so the summary block is regenerated once. Totals: (i) 35 + *n*, all kinds 97 + *n*; head counter `E-098` + *n*.
  The insertion order in SOURCE-ERRATA:
  1. the entries, after E-095 and before `## Part B`;
  2. one row each under `### (i)`, with any line number;
  3. their Index rows;
  4. the Count line raised by hand;
  5. the head counter advanced;
  6. then `audit-errata-summary-lines.py --print-fixed` printed to the scratchpad, and the whole summary block
     replaced with that output in **one Edit**.

  *Measured 2026-12-01 on a scratch copy:* the tool returns the full block (its lines 8–139 today) and corrects a
  new row's line cell (a test row went from `1` to its heading's line). The Count line is flagged, not fixed,
  hence step 4.

**Verify.**
- *Normal:* `grep -c '^## E-'` = 97 + *n*; `audit-errata-summary-lines.py` CLEAN; `audit-register-hygiene.py`
  CLEAN on all three registers; G-050 and G-051 read OPEN.
- *Edge:* every Line cell above the new entries moved by the inserted rows and is right after the replacement.
  The tool's CLEAN proves this; a spot check of E-001's and E-095's cells confirms it.
- *Error:* filing a second side onto an existing erratum instead of a new one, or a duplicate F. Before filing,
  search `SOURCE-ERRATA.md` and `P2KB-CORRECTION-FINDINGS.md` for `GETBRK` and for `0-0-1`/`pulse`, and record
  the search in the entry. Measured 2026-12-01: SOURCE-ERRATA `:691`, `:696` (F-368, another subject) and
  `:2300`, `:2302` (reboot, not pulse mode). The F register's `GETBRK` hits (`:571`, `:644`, `:651`, `:1138`,
  `:1153`, `:1433`, `:1438`) are none of them about the CT bits.

## 2. Served lines that claim more than their proof (S5, S6)

**Why.** Each of these serves more than its proof covers. S5 is an alias that states a rule measured in three
modes as if it were general. S6 serves an assembler encoding as silicon behaviour.

**S5.** `smart_pins.yaml:27` ("DAC mode OUT does not start ADC") is missing from F-696's line list
(`P2KB-CORRECTION-FINDINGS.md:442`). F-696 is `CONFIRMED` with Stephen's E6 retitle ruling of 2026-11-13.
- **Target:** F-696 **rewritten in place**, per the register's rule "rewrite its entry in place; never append a
  correction below the entry it corrects" (`P2KB-CORRECTION-FINDINGS.md:12`). Its class-search line (`:442`)
  gains `smart_pins.yaml:27` and the reason the first search missed it: the search was keyed on the title's words.
  The entry states that the alias's rule was measured only in the DAC smart-pin modes (EF-219, EF-220), with the
  smart-pin-off case untested (F-697). The proposed correction: the alias follows the retitle. Not a new F.
- **Class search, run and recorded:** aliases on `smart_pins.yaml` and `silicon_errata.yaml` that state E6's rule
  in other words (`OUT.*ADC`, `ADC.*OUT`, `does not start`).

**S6.** LOC's relative unit in cog is served as behaviour (`loc.yaml:14-15`;
`concepts/branch_addressing.yaml:82-86`); `loc.yaml:19` is the page's source line, which names CP-031. It rests on
CP-031 (`COMPILE-PROOFS.md:1278`). The Silicon Doc groups LOC with JMP's `rel_imm20`
(`silicon-doc-text.txt:5559-5568`). Its cog JMP example encodes one long back as `$FD9FFFFC`, a field of −4
(`:731`), which is consistent with byte units (CP-031). That is an encoding read, not a stated unit. There is no
EF; `EF-INDEX.md` has LOC only in lock rows.
- **Target: F-738.** The served lines state an encoding fact as behaviour. Proposed correction: keep the encoding
  as the assembler's (CP-031), mark the silicon's use of the field unproven until the bench arm (§4) runs, and,
  if the bench disagrees, add a PNut-TS punch-list item.
- **Class search:** every served line stating a relative unit for LOC (`grep -rn "LOC" … | grep -i "long\|byte"`).

**Verify.**
- *Normal:* F-696 names `:27`; F-738 exists with its class search; hygiene CLEAN; kb-pending +1 (F-738).
- *Edge:* the S5 search finds a third alias → it joins F-696 in the same addition.
- *Error:* a second F for S5, or a correction appended below F-696 (it must be F-696 rewritten in place).

## 3. S9 withdrawn: all three rules are served

**Why this section exists.** The study's S9 said three documented rules were missing from the served KB. The
round-1 gate audit found the first served elsewhere, and the arbiter's class search found the other two. In every
case, the Part 4 reader had checked only the obvious page.

| Rule | Parallax passage | Where it is served |
|---|---|---|
| HUBSET's lock bit L at D[17] | `silicon-doc-text.txt:2747-2751` | `architecture/hub.yaml:46-49` (`lock_bit`), which `hubset.yaml:39` points at |
| REP with SKIPF | `:883-885` | `language/pasm2/concepts/instruction_skipping.yaml:110`, `:186` |
| An acknowledged async-TX pin's IN drops, and rises again only when the next word moves to the shifter | `:3845`, `:4696` | `smart-pin-11110-async-serial-transmit.yaml:19`, `:25` (IN rises on the move), `:41` (the acknowledge drops IN) |

**Target.** No F-entry. §7 marks S9 withdrawn in the study, with this table as the evidence. The F counter
therefore runs F-736..F-738, with §6's served copies after.

**Verify.**
- *Normal:* no F-entry names these rules; the study's S9 row reads withdrawn, with the evidence.
- *Edge:* `rep.yaml` itself does not mention SKIPF. That is a findability matter, not a missing fact, so it is
  not filed.
- *Error:* filing the async-TX "hazard" as a derived rule. The register forbids derivation
  (`P2KB-CORRECTION-FINDINGS.md:24`), and both halves are served.

## 4. Bench arms filed as verification opportunities (S4, S6, S7, S8)

**Why.** Each finding above that only the bench can settle needs a VO row, so the companion bench-visit plan
composes visits from rows, not from prose.

**Target: VO-J-089 … VO-J-096**, eight rows in the register's row form (`VERIFICATION-OPPORTUNITIES.md:139-141`,
VO-J-086..088, are the model), each with question, served lines, pins and what settles it. Every row is class
**Jumper-only** under the register's classification rule (`:19-33`): board only, with no wire for any of them.
All go in Section 1, the jumper-only queue (`:39`). Pins are free pins (P0–P7, P32–P47), and no rig fact beyond
the board is assumed.
- **Reading a neighbour, no jumper:** the reading pin's A input selects the pin under test by relative offset
  (`silicon-doc-text.txt:3731-3755`, offsets −3..+3). With no smart mode on the reading pin, its resultant A drives
  its IN (`:3767`). That IN is captured every clock by streamer pin capture into hub, the method of EF-095 and
  EF-225.
- **Row form:** the register's five-column row (ID, Verifies, Approach, Benefit, Status), as in the models at
  `:139-141`. The Verifies cell carries the question, the served lines, what is documented and the search
  record; Status is `OPEN`.
- **Existing rows, searched 2026-12-01** (subject words GETBRK, LOC, pulse, raw, sawtooth, GETPTR, busy, WYPIN,
  `%00100`, `%01001`, `11110` over the VO rows):
  - VO-J-093 **extends VO-J-033** (DONE → EF-100, a zero field acts as 65,536). EF-100 does not cover the output
    at Y = 0 with a zero frame.
  - VO-J-022 (GETBRK after a false BRK) is a different question from VO-J-089.
  - The rest share only a word: VO-J-005, -028, -029, -035, -041, -044, -058, -081, -083, -085, -087, -088.
  - No row covers LOC, GETPTR or the async-TX busy end.

| VO | Finding | Arm | Pins |
|---|---|---|---|
| VO-J-089 | GETBRK CT bits (S4) | one CT1 target, `GETBRK WC` after it passes, read which D bit set | none |
| VO-J-090 | LOC cog unit (S6) | `LOC PA,#lbl` relative in cog, read PA against the label | none |
| VO-J-091 | pulse order (S7) | X = $0002_0003, the pin sampled every clock by its neighbour through relative A-input selection | P4, P5 |
| VO-J-092 | raw-mode WYPIN period (S8; first, *breaks users* if the hint holds) | Y = 0, 32, 100, 600, IN flags timed by GETCT | P4 |
| VO-J-093 | sawtooth frame 0, Y 0 (S8); extends VO-J-033 | output read by the neighbour, as VO-J-091 | P4, P5 |
| VO-J-094 | GETPTR after a block wrap (S8) | RDFAST block count 1, read past 64 bytes, GETPTR | none |
| VO-J-095 | async-TX busy end (S8) | TX on P4, its line read by P5 through relative A-input selection, RDPIN WC polled each clock | P4, P5 |
| VO-J-096 | WYPIN near a base-period start (S8) | WYPIN swept across the base period, the output read by the neighbour | P4, P5 |

Counter to `VO-J-097`.

**Verify.**
- *Normal:* eight rows; hygiene CLEAN on the VO register (the gate reads its counters).
- *Edge:* an existing VO row already covers an arm. Then extend it instead. Search the register by subject words
  first (GETBRK, LOC, pulse, raw, sawtooth, GETPTR, busy, WYPIN) and record the search.
- *Error:* a VO row that cites the hint's bench output as evidence (it is a hint).

## 5. The `from-Chip/` folder note (S3)

**Why.** Every other `external-inputs/` folder touched on 2026-12-01 has a record of how to read it. This one, the
largest source of hints, has none.

**Starting point** (measured 2026-12-01):
- `ls -A engineering/ingestion/external-inputs/from-Chip` lists `.DS_Store`, `Editor_compiler_simulator.eml`,
  `math-pasm.txt`, `p2kb-findings-2026-11`, `p2kb-findings-2026-11-complete.yaml`, `p2kb-findings-2026-11.yaml`
  and `P2-KB-gaps-for-simulation.md`.
- `git ls-files` for the folder lists `P2-KB-gaps-for-simulation.md` and `math-pasm.txt` only.
- The cover note names the attachments at `Editor_compiler_simulator.eml:171-189`.

**Target:** a tracked `engineering/ingestion/external-inputs/from-Chip/README.md` that:
- lists all six items: the two tracked; the three untracked, with why they stay uncommitted; and the complete
  list of 24 Nov;
- states the reading rule (hints only, with the trust ruling's line);
- points at the two studies (`2026-11-13-agent-findings-triage/`, `2026-12-01-from-chip-study/`) and the
  contract-gaps analysis;
- records the two attachments the cover note names that were never saved here.

It is the folder's ingest record (rules: `external-inputs/` changes only through a record).

**Verify:**
- *Normal:* the file lists every item `ls -A` shows, `.DS_Store` aside.
- *Edge:* `git ls-files` after the commit shows README plus the two tracked files only.
- *Error:* staging the untracked inputs. Stage by explicit path.

## 6. The Silicon Doc checked against itself: worked examples, layouts and enumerations

*Revision 2026-12-01 (cause 6, not knowable at plan time: an owner-initiated addition, Stephen's reply at the final
scope adjustment, 2026-12-01: "let's take this: New from the retrospective..." — his words exactly, his ellipsis).*

**Why.** The ingestion sprint's conflict sweep compared documents with each other. It never compared a document's
worked examples, bit layouts and enumerations with its own rules. Two kind-(i) conflicts got through that way and
surfaced only because a hint pointed there: S4 (GETBRK) and S7 (pulse mode). This pass finds the rest of that
class in the Silicon Doc.

**Surface** (`silicon-doc-text.txt`, the v35 DOCX capture; 5,625 lines; measured 2026-12-01):

| Class | Count | How it was counted |
|---|---|---|
| (a) Marked worked examples | 22 lines | `grep -c -i "for example\|some examples\|example:"`, 13 of them in :4500–:4999 (smart-pin modes) |
| (b) Bit-field layouts | 29 lines | `^\s*[DSXYZ]\.?\[[0-9]+(\.\.[0-9]+)?\]\s*=`, 25 of them in :2500–:2749 (GETBRK and its neighbours) |
| (c) Enumerations | 37 lines | `^Event [0-9]+ =\|^[0-9]+ = ` |
| (d) Tables | 48 | `^=== TABLE` |
| (e) Code-listing comments that state a result | at most 377 lines | of 827 lines carrying `'`, the 377 whose comment holds `=`, `:`, a 2+-character number or `$`/`%` literal, or a result word (`grep -E "'" \| grep -cE "'[^']*([=:]\|[0-9\$%]{2,}\|result\|returns\|gives\|yields\|becomes)"`); the reader decides which of them state a checkable result |

**The check, per item.** Find every other statement in the same document of the same field, rule or behaviour:
- a worked example against the rule it illustrates;
- a layout or enumeration against every other place that numbers the same fields;
- a table cell against the prose.

The result is AGREES, DISAGREES (quote both, with lines), or NO SECOND STATEMENT.

**Excluded.**
- Other documents: the pass is the Silicon Doc only, as Stephen took it. The same pass over the Hardware Manual,
  PASM2 Manual and Spin2 v55 is a candidate for a later sprint.
- Judging which half is right: the bench decides that, and §4's VO route applies.
- The PDF rendering. E-035 already records that the v35 PDF and DOCX differ; this pass reads the DOCX capture only.

**Method.** Four read-only readers, each assigned the items in one region (:1–:1400, :1401–:2800, :2801–:4200,
:4201–:5625). A reader checks only its own items, but searches the **whole** document for their second
statements: the other half of a conflict may sit in another region. Each gets the classes above, the check, and
the rule that a hint is never a side. Each returns one row per item checked:
the item, the second statement or "none" with its search terms, the verdict, and the lines. The arbiter re-opens
every DISAGREES at both lines before anything is filed, and samples 10% of the AGREES rows.
- **Positive control, one per reader.** Each must re-find a known Silicon Doc self-contradiction in its region
  without being told about it:
  1. reader 1: E-026's R-bit legend, `:314`–`:315` against the branch text at `:711`;
  2. reader 2: GETBRK (S4), `:2036`–`:2044` against `:2581`–`:2583`;
  3. reader 3: pulse mode (S7), `:3972` against `:3980`;
  4. reader 4: E-054's USB example `WXPN`, `:4587` against the WXPIN paragraph at `:4581`.

  Reader 3 has a second, independent control: E-047's operand form, `:3333`–`:3381` against `:3321`.

  A miss means the reading method is wrong: the arbiter re-runs that region before trusting any of it.
- **Overlap control:** every DISAGREES is checked against the 33 rows of the kind-(i) table
  (`SOURCE-ERRATA.md:19-56`) and against E-096 and E-097. An existing conflict is linked, not re-filed.
- **Size response:** class (e) is capped at its 377 candidate lines.
  - The count that matters is **new** conflicts: DISAGREES after the overlap control, so not counting the four
    controls or any existing E-entry.
  - If it passes 15, the arbiter files none of them yet and reports the count to Stephen as a scope decision.
  - Basis: the busiest single filing of the last sprint was 20 errata (E-049..E-068, «#499»), and it took a
    task of its own. Fifteen keeps §6 inside one task and one summary regeneration alongside §1.

**Target.**
- Each new self-contradiction becomes an E-entry of kind (i), filed with §1's insertion order and one summary-block
  regeneration for the whole batch.
- Each served copy of a contradicted half becomes an F-entry for batch v1.26.1, with its class search.
- Each conflict only the bench can settle gets the same treatment as §1:
  - a Part A gap row, allocated from the counter (from G-052), with OUR FINDING ending "Not established: …";
  - a VO row, with VO-J ids after §4's, allocated from the counter.
- The pass's full report is kept beside the study: `engineering/analysis/2026-12-01-from-chip-study/sd-self-check.md`.

**Verify.**
- *Normal:* every item in classes (a)–(d) has a row; class (e) has its count and its rows. Both positive controls
  are re-found. Errata summary CLEAN; hygiene CLEAN on all three registers.
- *Edge:* an item with no second statement is recorded NO SECOND STATEMENT, with its searches, and nothing is filed.
  A difference in precision is AGREES with a note (the sweep's rule).
- *Error:* filing a reader's DISAGREES without the arbiter's re-read of both lines; filing a conflict already in
  the register; filing a disagreement between the DOCX and PDF renderings as kind (i). That belongs to E-035's
  line of work.

## 7. Records brought current (the documentation task)

**Why.** Filing changes counts and lists that other records state. A record left stating the old count is the
drift the retirement passes spent two days removing.

**Starting point:** the Documentation Blast Radius rows below, each with its file and line.

**Target:** each row carried out, after §1–§6 have filed. The order:
1. Every new ID is in its register before the study names it.
2. `AUTHORITATIVE-SOURCES.md:505` points at the kind-(i) group instead of naming three entries.
3. The study's S rows carry their filed IDs. S9 reads withdrawn (§3's table) everywhere the study names it, and
   the tally is restated. STUDY §6 Q2 is restated per F-736. STUDY §6 Q4's stale "S3 still owes" clause is replaced
   with the README's path.
4. The dashboard's KNOWLEDGE-GAPS count line (`engineering/ingestion/README.md`, the line stating "49 rows …") is
   re-counted by the status column after G-050 and G-051.

**Verify.**
- *Normal:* every Blast Radius row is done, and its re-check is recorded in the task's close line.
- *Edge:* a record states a count that is a dated history line (`FORMAL-SET-CONFLICT-SWEEP.md:430`, "CLEAN, 95
  entries", 2026-11-30). It stays, as history.
- *Error:* a study row marked with an ID that is not yet filed; a count re-stated from memory instead of `grep -c`.

## Documentation Blast Radius

2026-12-01 — `python3 engineering/tools/validation/audit-guide-conformance.py --inventory`: **PASS — guide layer
conformant across 49 file(s)** (no drift reported). This sprint changes no user-visible output: it writes only
registers and records.

| Artifact | What changes | Section |
|---|---|---|
| `SOURCE-ERRATA.md` | E-096, E-097 and §6's new entries; their (i) rows; Index; Count; counter; the summary block regenerated once | §1, §6 |
| `KNOWLEDGE-GAPS.md` | G-050, G-051 in Part A (OPEN, closable by bench), plus one per §6 conflict the bench must settle; counter | §1, §6 |
| `P2KB-CORRECTION-FINDINGS.md` | F-736 … F-738 and §6's served copies; F-696 rewritten in place; counter | §1, §2, §6 |
| `VERIFICATION-OPPORTUNITIES.md` | VO-J-089 … VO-J-096, §6's bench arms; counter | §4, §6 |
| `engineering/analysis/2026-12-01-from-chip-study/sd-self-check.md` | new: §6's full report (a working record, untracked) | §6 |
| `central-analysis/FORMAL-SET-CONFLICT-SWEEP.md:302` | T10 links E-096 | §1 |
| `AUTHORITATIVE-SOURCES.md:505` | the Silicon Doc qualification names "E-012, E-013 and E-014" as its self-contradictions; the register's (i) group now holds 33, 35 after §1, more after §6. Point at the (i) group instead of a list | §7 |
| `engineering/ingestion/README.md` (dashboard) | the open-errata or count lines, if they state a total (re-read; change only what states a count) | §7 |
| `external-inputs/from-Chip/README.md` | new | §5 |
| the study `STUDY.md` | each S row marked with its filed ID; S9 withdrawn (§3) at its row and wherever the study names it (`:148`, the tally `:175`, root-cause group E `:200`, the hand-off `:214`), with the tally restated; STUDY §6 Q2 restated per F-736; STUDY §6 Q4's stale "S3 still owes" clause | §7 |
| `central-analysis/FORMAL-SET-CONFLICT-SWEEP.md:430` | none: "CLEAN, 95 entries" is a dated 2026-11-30 record | — |
| CHANGELOG | none: no release; registers are not in a changelog | — |

## Planning Gate

**1. Standing rulings.** Searched: memory (`MEMORY.md` index, `reference_bench_free_pins`,
`project_p2kb_corrections_register`), `.claude/doctrine-overlay.md`, the archived ingestion-completion plan and
its rules file, and `AUTHORITATIVE-SOURCES.md` Part 1. Those that bear on this scope are quoted with their dates
under § Standing rulings: trust (2026-11-25), hints (2026-12-01), YAML hold (2026-11-10), bench pins. Also
applied: the KB-YAML carve-out (a served wrong claim is marked unknown meanwhile, in Phase 2) shapes each F's
proposed correction.

**2. Intent.** Asked, not assumed:
- Stephen chose this plan's shape, *"yes #1 two plans"* (2026-12-01).
- Its scope is S3–S9 as laid out in the question he answered, plus §6 taken at the final scope adjustment.
- **Done** means every finding filed in its register with gates CLEAN, the bench arms filed as VO rows for the
  companion plan, and §6's report kept.
- How the work is run: the project default (arbiter-serial; §6 fans out four read-only readers).

**3. Decisions and open items.**
- **Decisions made while planning**, each the author's design choice inside the scope Stephen set, and each
  following a register rule rather than his word:
  - errata route, status `CONFIRMED` with a Part A gap row, and summary regeneration → §1 (precedent E-081,
    `SOURCE-ERRATA.md:2450`, and G-045);
  - S5 by rewriting F-696 in place → §2 (`P2KB-CORRECTION-FINDINGS.md:12`);
  - S8 as VO rows only, with no F until a bench result → §4 (a hint is not evidence; no served line is shown
    wrong yet);
  - S9 withdrawn → §3 (the evidence table);
  - §6's readers, controls and size response → §6.

  None is presented as his ruling.
- **Punch-list pass**, 2026-12-01. Presented as one group, beside the written plan:
  - the corrections register (106 open, 94 naming the KB, oldest F-280 of 2026-08-25, nearly all held under the
    YAML hold);
  - the document-production punch list (manual work, postponed 2026-10-15);
  - the retrospective's new example-versus-rule item.

  His answer, in full: *"let's take this: New from the retrospective..."*. He took that item (§6) and named nothing
  else; the other items stay on their lists, declined for this sprint.
- No carry-over enters from the closed sprint (its closeout: 25 of 25, no carry-over).

**4. Premises, each measured 2026-12-01:**

| Premise | Command |
|---|---|
| The register counters | `sed -n 6p SOURCE-ERRATA.md` (E-096); `sed -n 28p P2KB-CORRECTION-FINDINGS.md` (F-736); `sed -n 11p VERIFICATION-OPPORTUNITIES.md` (VO-J-089) |
| The summary block can be regenerated | scratch-copy test of `audit-errata-summary-lines.py --print-fixed` (full block returned; a new row's line cell corrected; Count flagged) |
| Both S4 passages | `sed -n 2036,2044p` and `sed -n 2569,2586p silicon-doc-text.txt` |
| Both S7 passages | `sed -n 3966,3982p` |
| Served lines (S4, S5, S7, S8) | `sed -n` at each cited line |
| §6's surface counts, class (e) included | the greps in its table |
| §6's four positive controls | `sed -n` at `:314-315`, `:711`, `:2036-2044`, `:2581-2583`, `:3972`, `:3980`, `:4581`, `:4587`, `:3321`, `:3333` |
| S9's three rules are served | `sed -n 46,49p architecture/hub.yaml`; `grep -n -i skipf concepts/instruction_skipping.yaml`; `sed -n 19p;25p;41p smart-pin-11110-async-serial-transmit.yaml` |
| The §5 folder state | `ls -A` and `git ls-files` on the folder |
| The entry-state gates | the commands named in § Entry state |
| No existing E-entry for either S4 or S7 | `grep -n -i getbrk` and `grep -n '0-0-1'` over `SOURCE-ERRATA.md` |
| F-696's class search omits `:27` | `sed -n 438,445p P2KB-CORRECTION-FINDINGS.md` |

No rig or hardware fact is asserted beyond the board itself. The bench arms are filed, not run, and use no
jumper: a neighbour pin reads through relative A-input selection.

**5. Research.**
- *Class searched:* §6 exists because the defect class (self-contradiction inside one document) was searched for
  across the Silicon Doc rather than only the two instances. §2 and §3 each carry a class search.
- *Risky design prototyped:* the summary regeneration, on a scratch copy.
- *Order:* §6's reading runs before any filing. That way §1's two entries and §6's entries go through one
  summary regeneration, and the positive controls are read blind (the readers are not told S4 and S7). Then §1–§4
  and §6's filing, then §5, then §7.
- *Resources:* the Agent tool for §6.
- *`sprint-start` preview, read-only:* the tree is clean apart from the pre-existing untracked inputs and the study
  folder; 5 open tasks, none of this sprint's; gates as in § Entry state.

**6. Named unknowns.**
- **How many self-contradictions §6 finds.** If many, the filing is one summary regeneration per batch, and the
  sprint stays register-only. If the count would swamp the sprint, that is reported as a scope decision before
  filing, not decided here.
- **Class (e)'s size** is bounded at 377 candidate lines (measured). Which of them state a checkable result is the
  reader's call, row by row.
- **Which half of each conflict the chip follows:** unknowable here. The companion bench plan settles it.

**Round 1 audit** (fresh read-only agent, 2026-12-01): **GATE NOT MET**, 3 BLOCKS-GATE · 8 SHOULD-FIX · 4 MINOR.
Every finding the arbiter acted on was re-checked at its source first.

| # | Finding | Resolution |
|---|---|---|
| 1 | HUBSET L already served (`hub.yaml:46-49`) | True. The class search also found REP/SKIPF (`instruction_skipping.yaml:110`) and the async-TX IN rule (`smart-pin-11110…:19`, `:25`, `:41`) served. **S9 withdrawn** (§3) |
| 2 | The async-TX row breaks the register's no-derivation rule (`:24`) | Moot: the row is withdrawn, and §3's error case names the rule |
| 3 | E-096 and E-097 have no status; Part B rows missing | Status `CONFIRMED` (precedent E-012, E-013); OUR FINDING states the self-contradiction only; SOURCE-ERRATA Part B rows added; KNOWLEDGE-GAPS explained as not owed (§1, Blast Radius) |
| 4 | Aspect 3's decisions are the author's, not his | Restated as design choices under register rules, with his reply quoted in full |
| 5 | §2, §5 and §7 lack a why, starting point or verification | Added |
| 6 | Entry-state gates have no commands; "82" has no source | Commands named; 82 cited to the study's tally |
| 7 | `loc.yaml:19` and `silicon-doc-text.txt:731` mis-cited | `:19` is the source line; `:731` read as an encoding (−4), not a stated unit |
| 8 | F-736 contradicts the study's "served page follows the document" | F-736 follows the KB-YAML carve-out (`doctrine-overlay.md:458`); §7 restates the study |
| 9 | F-696 "dated addition" breaks rewrite-in-place (`:12`) | F-696 rewritten in place |
| 10 | Class (e) deferred into execution | Measured: at most 377 lines |
| 11 | Readers 1 and 4 have no positive control | One control per reader (E-026, S4, S7 + E-047, E-054), each line verified |
| 12 | VO-J-095 assumes a jumper | No jumper: relative A-input selection, P4/P5 |
| 13 | VO classification not cited | Jumper-only, Section 1 (`:19-33`, `:39`) |
| 14 | Hint file elided; "33" list loose | Full filename and item key; the (i) table's rows `:19-56` |
| 15 | Blast radius omits Part B, KNOWLEDGE-GAPS, sweep :430, study Q4 | Added |

**Round 2 audit** (fresh read-only agent, 2026-12-01): **GATE NOT MET**, 1 BLOCKS-GATE · 3 SHOULD-FIX · 4 MINOR.
Round-1 findings 1, 2 and 4–14 were RESOLVED; 3 and 15 were NOT RESOLVED.

| # | Finding | Resolution |
|---|---|---|
| 1 | The `CONFIRMED` precedent was misdescribed (E-012/E-013 have no open silicon side); the real precedent E-081 carries a Part A gap row (G-045); the SOURCE-ERRATA Part B rows have no precedent | Re-checked at `SOURCE-ERRATA.md:2458-2460` and `KNOWLEDGE-GAPS.md:73`. §1 now follows E-081: G-050 and G-051 in Part A, OUR FINDING ending "Not established: …", no Part B row; §6 the same; Blast Radius and §7 (dashboard count) updated |
| 2 | Withdrawing S9 leaves stale study lines `:148`, `:175`, `:200`, `:214` | Named in the Blast Radius study row and §7 |
| 3 | §1's fixed counts ignore §6's filings in the same regeneration | Counts stated as 97 + *n*; one filing for §1 and §6 together, after §6's reading |
| 4a | The hint locator paired the GETBRK key with `:754` | Each entry has its own locator (`…/p2kb-findings-2026-11.yaml:17`; `…-complete.yaml:754`) |
| 4b | "§6 Q2/Q4" reads as the plan's §6 | Written "STUDY §6" |
| 4c | The "15" threshold has no basis | Basis stated (the last sprint's largest single filing, 20 errata in «#499»); counted after the overlap control, controls excluded |
| 4d | The VO row form omits search record, benefit and status | Every model column carried |
| 4e | Run the existing-VO search now | Run; VO-J-093 extends VO-J-033 (→ EF-100); VO-J-022 is a different question; the rest share only a word |
| 4f | The neighbour read-out is unspecified | A relative A selector; a non-smart pin's A drives its IN (`:3767`); streamer pin capture every clock (EF-095, EF-225) |
| 4g | "134-line block" | Now "the full block (its lines 8–139 today)" |
| 4h | The quote is "in full" yet elided | It is his whole message, ellipsis his; §6 now uses his three dots |

**Round 3 audit** (fresh read-only agent, 2026-12-01): **GATE MET**, 0 BLOCKS-GATE · 1 SHOULD-FIX · 3 MINOR.
Round-2 findings 12 of 12 RESOLVED. All four fixed in place, line-level text only:
1. This gate's decision list cited E-012/E-013 → now E-081 and G-045.
2. §4's row form → the register's five columns, with the contents of the Verifies cell named.
3. §1's error-case search → now also over the F register, with its hits recorded.
4. "G-052 onward" → allocated from the counter.

These are line-level, so the brief's re-run condition is not met.

**Gate verdict, 2026-12-01: GATE MET.** All six aspects answered; three audit rounds; every finding resolved in the
text. The questions pass is empty on both sides.

*No questions remain.*

## Tasks (`plan-to-tasks`, 2026-12-01)

Sprint tag `from-chip-register`. Five tasks, one per working unit.
- **§1, §2 and §6's filing are one task.** The errata summary block is regenerated once for every new entry, and
  F-736..F-738 come from one counter run.
- **§6's reading is its own task, ahead of all filing.** It is read-only, and it produces the input the filing
  consumes (discovery before utilization).
- **§3 needs no task.** S9 was withdrawn at planning, and its study update rides §7's task.

**Order and rework pass.**
- The reading comes before every filing.
- The VO rows follow the gap rows that name their reserved ids. The IDs are allocated once, in the filing task,
  before anything is written.
- The README follows the filing, so it can name the filed IDs.
- The records task comes last, so it cites the commits it records.
- No task leaves a gate red, so there is no atomic pair.

**Dispatch.**
- The project default `arbiter-serial` holds, with one departure inside the first task: its four read-only
  readers run in parallel. Each reader writes nothing, and the arbiter alone writes the report and allocates every
  ID. That is `conductor-parallel` within the one task, because the readers share no writable resource.
- Every other task runs inline; the arbiter is the single writer to the four registers.
- No task is two-phase: no task's shape is what a later task builds on.

| Plan § | Deliverable | Task | seq |
| ------ | ----------- | ---- | --- |
| §6 (reading) | The Silicon Doc read against itself; NEW conflicts arbiter-verified; `sd-self-check.md` | «#522» | 1 |
| §1, §2, §6 (filing) | E-096, E-097 and §6's errata; G-050, G-051 and §6's gaps; F-736..F-738 and §6's served copies; F-696 rewritten; summary regenerated; sweep T10 line | «#523» | 2 |
| §3 | S9 withdrawn: no task; the study update rides «#526» | — | — |
| §4 (and §6's bench arms) | VO-J-089..VO-J-096 and §6's rows, jumper-only | «#524» | 3 |
| §5 | `from-Chip/README.md` | «#525» | 4 |
| §7 + Blast Radius | Records current (the documentation task) | «#526» | 5 |

**Set audit.**
- **Round 1** (fresh read-only agent, 2026-12-01): SET NOT READY. Checks 1–5 passed; 8 findings were narrowed
  verify items in «#522», «#523» and «#524», and 1 was this plan's §6 line lacking a cause code. All fixed in place:
  the full plan items were restored to the three bodies, and the §6 line is now a cause-6 revision.
- **Round 2**, on the stored result: **SET READY.** 9 of 9 resolved, 0 new findings, 18 of 18 spot-checked
  anchors correct.
