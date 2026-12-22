SKILL: sprint-plan

# From-Chip final bench — sprint plan

**Goal (Stephen, 2026-12-21):** *"We can't have unknowns if we're going to release a new YAML set"*; *"The YAML is
guidance to agents writing code. Statements like 'not tested' are not useful for writing code."* Scope ruled the same
day ("yes"): VO-J-197, VO-J-198, VO-J-199, F-653's follower arms and VO-J-063's unloaded half go to one more bench
sitting; VO-J-107 goes to `KNOWLEDGE-GAPS.md`, not served.
**What answers it soonest:** the held logs and analyses of the From-Chip bench (CB) and its follow-on (CF). Each row
below was read against them first (§ Entry state); none is answered by a held log. Each design task reads its row's
origin analysis again before designing (D1), so that no arm re-runs what a log already holds.

**Opened:** 2026-12-21 · **Head:** ingestion (`active_element` `ingestion:from-chip-fixes`) · **Task:** «#574» ·
**Status:** ready (Planning Gate met 2026-12-21). The served-unknowns audit it was held for is done (`engineering/analysis/2026-12-21-served-unknowns-audit/STUDY.md`,
`REGISTER.md`; «#575» closed 2026-12-21), and its twelve bench questions are folded in (§ Scope, Stephen's "yes A").
The punch-list pass is done ("agreed leave out"); the Planning Gate's round 1 is resolved and the wire answered
(aspect 4); the confirm read is GATE MET. Next: plan-to-tasks.
**Companions:** `engineering/planning/FROM-CHIP-BENCH-CAMPAIGN-SPRINT-PLAN.md` (SP) and
`engineering/planning/FROM-CHIP-FOLLOW-ON-BENCH-SPRINT-PLAN.md` (FP), whose standing rulings and construction rules
this sitting carries unchanged (§ Standing rulings).

Abbreviations: HV = `engineering/ingestion/external-sources/hardware-verification/`; VOP = HV
`VERIFICATION-OPPORTUNITIES.md`; EFL = HV `P2-EMPIRICAL-FINDINGS.md`; CB = HV `campaigns/2026-12-from-chip-bench/`;
CF = HV `campaigns/2026-12-from-chip-follow-on/`; ET = HV `campaigns/2026-11-evidence-trust/`; FR = 
`engineering/operations/P2KB-CORRECTION-FINDINGS.md`.

## Open Questions

None open. Answered, kept as history:

1. **Answered 2026-12-21: (b), by the served-unknowns audit and Stephen's rulings on it.** The audit read all 646
   served lines and 87 batch sentences (`engineering/analysis/2026-12-21-served-unknowns-audit/STUDY.md` §4); twelve
   questions came out code-dependent and benchable, and Stephen ruled all twelve into this sitting ("yes A"). The
   audit's other dispositions (answer, form, reword, remove, keep, external) are register work for batch v1.26.1 and
   are out of this plan (§ Scope, Out). *The question as asked:* **Does this sitting also cover the code-dependent unknowns already in the served KB and in batch v1.26.1, not
   only the five rows?** *Criterion: whether v1.26.1 may ship with any served unknown.* Measured 2026-12-21: the
   served YAML carries 537 "Not documented" / "not documented" lines in 163 and 124 files, and 28 "not tested",
   "untested", "not established" or "not measured" lines (a `grep -rn --include=*.yaml` per phrase over
   `deliverables/ai/P2/`); 58 of the batch's proposed corrections carry such wording (a parse of FR's v1.26.1
   entries' `**Proposed correction:**` text). `AUTHORITATIVE-SOURCES.md` §1.10 already requires each to be classified
   (no code depends · benchable on our rig · partner rig · external hardware · out of scope) before anything is done
   with it, and §1.7.1 says what each class gets. Options:
   - (a) The five rows only, as ruled. Cheapest and soonest; but the classification still has to run before
     v1.26.1, and any benchable code-dependent unknown it finds needs a sitting after this one.
   - (b) Classify all of them first (the 58 batch proposals and the served lines), and fold every one that is
     code-dependent and benchable on our rig into this sitting. The sitting is then the last before v1.26.1; but the
     classification (a fan-out read, a study in shape) comes before any design, and the sitting grows by whatever it
     finds. Unknowns that need a partner's rig or external hardware still cannot be answered by us; §1.7.1 says what
     the KB serves for those, and that may need your ruling.
   - (c) Classify the 58 batch proposals only (what v1.26.1 newly serves) and fold their benchable ones in; the older
     served lines become their own front. Bounded, and v1.26.1 adds no new unknown; but the KB keeps its existing ones
     after the release.
   **Recommended: (b)**, because it is the only option under which this sitting is the last one before v1.26.1 and
   the release ships no unknown your rule forbids; the classification is the "what answers it soonest" read for
   every one of them, and most "Not documented" lines are expected to fall in "no code depends" (removed, to the gaps
   register) rather than on the bench.

## Scope (ruled 2026-12-21; the rows read in full from the registers, not from the task text)

- **In:**
  - **VO-J-197** — a Spin2 `COGINIT`/`COGSPIN` of a named, stopped cog used as an expression, every other cog
    running: is the result the cog number or a negative value. Served `language/spin2/methods/coginit.yaml:53`,
    `cogspin.yaml:53` ("0-7: Successfully started cog number"); F-750 lists them, unchanged.
  - **VO-J-198** — async transmit (`%11110`): a `DRVH`, `DIRL` or `WRPIN #0` at the first `RDPIN WC` busy clear,
    does it cut the stop bit on the pad. Served `smart-pin-11110-async-serial-transmit.yaml:44`.
  - **VO-J-199** — `P_SYNC_IO` on a reading pin at 20, 50, 100 and 150 MHz on the adjacent-pin route (EF-401 read 0
    at 200 MHz and 1 at 10 MHz). F-774.
  - **F-653's follower arms** — E7 (`silicon_errata.yaml:121`): "a write is lost if another hub instruction
    follows". EF-207 measured two followers (a read-back of the same long: lost; a `NOP`: landed or not separable);
    F-653 keeps NEEDS-VERIFICATION "until a follower other than a read is run after a released write". **Not yet a VO
    row:** filed in §2 as VO-J-200, with its ledger check by body.
  - **VO-J-063's unloaded half** — a crossing `WRLONG`/`WRWORD` whose two parts land 1 to 8 clocks apart: EF-319
    excludes 9 and more only. BV-05's limit was its design, not the bench: its reads took L0 and L1 on consecutive
    clocks, as the writer writes them (CB `tests/test-bv-05-multi-cog-hub.spin2:56-74`; its cog pairs and residues
    `:137-140`). F-760.
- **Added by the served-unknowns audit (Stephen, 2026-12-21, "yes A": all twelve).** Each is code-dependent (C2), no
  held source or log answers it, and no form replaces the measurement (the audit's searches are in its `returns/`
  rows, named here by register id). None has a VO row yet; each is filed in §2 (VO-J-202 to VO-J-213).
  1. **GETPTR across COGINIT** (S0219, `language/pasm2/getptr.yaml:19`): after `WRFAST #0,#B` and N `WFBYTE`s, a cog
     `COGINIT`s itself into a cog-exec image; does the new program's first `GETPTR` read B + N (the ROM serial loader
     and Parallax's flash loader rely on it: `ROM_Booter.lst:685`, `:659`; `flash_loader.spin2:50`). EF-374 is the
     before-COGINIT control.
  2. **A pending ALT across COGINIT** (S0393, S0394, `architecture/cog_state.yaml:114-115`): does an ALT pending in a
     running or `COGSTOP`ped cog alter the new program's first instruction, D[5] = 0 and 1. EF-214's rig could not hold
     one pending.
  3. **CORDIC accuracy** (S0431 `architecture/cordic.yaml:189`; S0003 P2AN002 `:95`): the largest error in LSBs of
     `QROTATE`, `QVECTOR`, `QLOG` and `QEXP` against exact values over a sweep. VO-J-067 (DONE) declared accuracy out
     of its scope; EF-104, EF-184 cover `QSQRT`, `QDIV`, `QFRAC` only, EF-185 gives examples.
  4. **Wait release** (S0439, `architecture/event_system.yaml:60`): clocks from the event to the next instruction
     for `WAITSEn` (a pin edge), `WAITATN`, `WAITPAT` and `WAITXFI`; `WAITCT` is EF-284's, the control.
  5. **Hub slice phase** (S0463, `architecture/hub.yaml:74`): which RAM slice each cog 0..7 faces at each CT phase.
     EF-144 is one cog; EF-300, EF-301 fit the lock slot, not the RAM slice.
  6. **Streamer DAC lane levels** (S0543, `architecture/streamer/modes-reference.yaml:133`): the 8-bit level a DAC
     channel outputs for each data value where the lane string repeats a letter (`1DAC2`, `1DAC4`, `1DAC1`).
  7. **32-pin capture rate** (S0544, `architecture/streamer/pin-capture.yaml:191`): does the 32-pin capture sustain
     one sample per clock; EF-095 and EF-267 cover 4, 8 and 16 pins.
  8. **Counter top input frequency** (S0009, P2AN004 `:92`): the highest input frequency, against `clkfreq`, the
     counter modes count without loss.
  9. **Async top rate** (B014, F-729; G-047): at 1, 2, 3 and 4 clocks a bit, does `%11110` send and `%11111` receive
     correct bytes, each direction separately. G-047's design used P32/P33, which our board lacks; P4/P5 with the
     receiver's A input reading the transmitter's pad needs no wire.
  10. **XZERO behind a running command** (B056, F-687): behind a running command with the command buffer empty, does
      `XZERO` return in 2 clocks as `XCONT` does (EF-197), and with it full does it wait as `XCONT` does. EF-197 ran
      `XZERO` on an idle streamer only (2 clocks).
  11. **RDPIN C against Z[31]** (S0522, S0625): C with Z[31] set in the count modes (`%01011`, `%01101`, `%01110`)
      at a negative count, and in sync and async receive (`%11101`, `%11111`) with the top data bit set. EF-352's long
      had bit 31 clear and read C = 0, which does not tell C = Z[31] from C = 0; the audit's S0522 proposal cites it as
      if it did (a landing correction). A C equal to Z[31] in a mode lets the Spin2 `RDPIN()` method be served there.
      *Narrowed 2026-12-21 at filing («#577», this plan's §2 Edge rule):* the long repository (T005) left the bench,
      because a held log answers it: CB BV-09 arm E's repository row read C 0 on `$1234_5678` and C 1 on
      `$9ABC_DEF0`, both runs (`bench/logs/headless_261215-160340.log:144`, `headless_261215-181210.log:148`;
      `analysis/BV-09-rerun2-second-read.md:163`, `:168`). It goes to «#576» as an ANSWER (§ Scope, Out). `%11001`
      (S0610) was never benched: the audit's disposition for it is FORM, landed by «#576».
  12. **`WAITMS` past its bound** (S0091, `language/spin2/methods/waitms.yaml:104`): `WAITMS(15_000)` at 200 MHz
      (past 2^31 clocks), timed with `GETCT()`. The audit's answer is derived from the interpreter source
      (`Spin2_interpreter.spin2`, the WAITMS poll) and EF-116; one run confirms it.
- **Widened to what the load cheaply produces** (`AUTHORITATIVE-SOURCES.md:222-224`; process, shown): VO-J-197's
  answer depends on which named cogs give C = 1, and EF-386 ran cogs 2 and 3 only (its *not tested*). Its program
  runs the PASM2 `COGINIT WC` for every named cog 1..7 with every other cog running beside the Spin2 call; filed in §2
  as VO-J-201.
- **Out, with the reason:**
  - VO-J-107 — no code depends on what a cog runs past LUT `$3FF` (Stephen, 2026-12-21); STRUCK in VOP, recorded as a
    G row (§5). EF-388 stays as filed.
  - VO-X-001, VO-X-002, VO-P-001, VO-P-002 — not our rig (VOP's classification; memory
    `feedback_hardware_verification_jumper_vs_external_policy`). Question 1's answer did not bring the external class
    in: the audit's six EXTERNAL lines get served wording with no unknown in it, in the landing plan.
  - Any edit under `deliverables/ai/P2/` (YAML hold, 2026-11-10); results land in the held batch v1.26.1.
  - The audit's other dispositions: new F-entries for its unfiled answers and forms, the rewording of 55 batch
    sentences, the F-716/F-780 and F-753/F-670 conflicts, the wrong content it found, the guard lines (Stephen's Q2,
    "yes A") and F-645's weak-low recipe restored from Parallax's #64006 schematic (Q3, "yes"), with that schematic's
    registration as a source. Also, from §2's filing («#577», 2026-12-21), an ANSWER for «#576»: the long
    repository's C equals Z[31] (T005), read in CB BV-09 arm E and never filed as an EF (§ Scope, row 11). These are
    register and ingestion work with no bench dependency; they get their own plan
    (task «#576»; a process call, shown: they can run while this sitting's programs are designed, and a shared plan would hold them
    behind the bench). This plan's §5 touches only the entries its own results bear on.

## Standing rulings (carried unchanged from SP § Standing rulings and FP § Standing rulings)

Free pins P0–P31; while the P0–P2 wire is fitted, P0–P3 are not configured or driven except by a program that uses
the wire (here BV-35's DAC arm alone, on P0 and P2) (Stephen, 2026-12-15 and 2026-12-21; memory
`reference_bench_free_pins`);
hints are not evidence; ledger check by body, and the VO flip ships with the acceptance; YAML hold; every run names its
PropPlug (`-p <serial>`); two-cog race rigs structural; controls at both rails; the header contract; `=== END ===` the
very last output; a positive and a negative leg in every arm; one sitting after the whole set is certified (SP,
2026-12-02); SP's construction rules (SP:260-296) and FP §1's (a value no source states is printed, never gated on; an
old-level reading carries a same-path proof that a change would be seen); the arbiter's Q7 ruling (a narrower claim
chosen after a result never overrides the pre-registered rule); accepted EFs are frozen
(`AUTHORITATIVE-SOURCES.md` §1.5.6); at the bench the run is his and everything around it is ours
(`AUTHORITATIVE-SOURCES.md:217-224`).
**New, 2026-12-21:** a served "not tested" or "not established" is not an answer for code; a code-dependent unknown is
settled on the bench or by a form correct under every reading (`.claude/doctrine-overlay.md`, *"Marked unknown" is
the interim*; `AUTHORITATIVE-SOURCES.md` §1.7.1). It governs §5's wording of every landed correction.

## Entry state (measured 2026-12-21)

- Counters: EFL:21 next `EF-411`; VOP:11 next `VO-J-200`.
- Register hygiene CLEAN on all four registers (`audit-register-hygiene.py --quiet`, exit 0 each); guide conformance
  PASS, 49 files.
- `audit-kb-pending.py --session`: 140 open entries naming the KB, 0 uncommitted under `deliverables/ai/P2/`, latest
  KB tag v1.26.0; F-653 the one NEEDS-VERIFICATION entry in the batch.
- No held log answers a scoped row: VO-J-197 (EF-386 ran the PASM2 instruction only), VO-J-198 (EF-408's *not tested*:
  "an act on the pin after the clear"; its `DRVH` figure is computed, not run), VO-J-199 (EF-401's *not tested*: the
  clocks between), F-653 (EF-207 and EF-211's *not tested*: other followers; "a follower after a released write"),
  VO-J-063 (EF-319's stated limit; EF-389 is the loaded half). The twelve audit rows: each return records its search
  of the ledger, VOP, the gaps register and the Parallax sources, none answering (§ Scope); counters re-read
  2026-12-21 after the audit, unchanged (`EF-411`, `VO-J-200`).

## Sprint start (2026-12-21, at `7d5ba73d`; Stephen's "yes" to execute)

- **Build number:** none. The ingestion head carries no version (`.claude/skill-conventions.md:112`), and nothing
  releases in this sprint (YAML hold; v1.26.1 held). Phase: *building*.
- **Tree:** no tracked edits. Untracked: the from-Chip inputs, the three analysis folders and CB `bench/run-summary.md`,
  all Stephen's working records, never staged. This plan was itself git-ignored: its first name,
  `FROM-CHIP-FINAL-BENCH-SPRINT-PLAN.md`, matched `.gitignore:157` (`*-FINAL-*.md`, the rule that keeps suffixed
  variants out, Sacred Rule 5), and so did the planned `CF/RUN-SHEET-FINAL.md` (`.gitignore:156`). Renamed before
  any reference was committed: the plan to `FROM-CHIP-LAST-BENCH-SPRINT-PLAN.md`, the run sheet to
  `CF/RUN-SHEET-LAST.md` (§3); `git check-ignore` on both new names exits 1. The plan is committed with this start.
- **Tracking** (`tracking-readiness` entry check): snapshot `tasks/backups/project_dump_20261221_220340.json`, export
  `tasks/exports/export_20261221_220340.md`; 16 completed tasks archived (`tasks/archives/archive_20261221_220341.md`).
  In progress «#574» only (this sprint). Pending, none folding in: «#576» (the audit's landing into batch v1.26.1, its
  own plan, YAML side), «#555» (Stephen's ruling of 2026-12-15, a separate front), «#431» and «#432» (suspended
  2026-10-15), «#435», «#436», «#437» (YAML hold), «#553» (deferred until the pending YAML is released). Task shape over
  the 9 live: gist ≤ 60 2/9, single tag 3/9, `attention:` 3/9, non-medium priority without a `priority:` line 8/9,
  dependencies 0 (all created before this sprint; a backlog observation). Context 27 keys, one breadcrumb («#574»'s
  own), none stranded; `active_element` and `resume_fromchip-bench` rewritten to this sprint.
- **Entry baseline** (ingestion head, the gate sweep as SP and FP recorded it): digit-density CLEAN 76 (total numeral
  loss only, not partial); row-artifacts CRITICAL 0 · WARN 10 · INFO 1; register hygiene CLEAN on all four registers;
  errata summary CLEAN, lines 8–148; gate arming CLEAN; kb-pending 0 uncommitted, 140 open naming the KB, tag v1.26.0;
  guide conformance PASS, 49 files (the radius's last commit, 2026-12-19, precedes the recorded run); the runner's stub
  suite (CB `runner-proof/plug-stub/run-suite.sh`) 183 of 183 under `bash` and `bash --posix`. Clean, so no baseline
  task. These gates show the registers parse and agree with themselves; no result about the chip is asserted by them.
- **Punch list re-read:** nothing filed since the pass of 2026-12-21 (aspect 3, "agreed leave out").
- **Dispatch:** `arbiter-serial`, as FP: one P2 board, and every program task lands in one campaign folder.

## 1. The programs (goal)

**Why.** One program per rig family, as SP §2 and FP §1. Numbering continues from BV-28. Sources go in CF `tests/`:
this is the same campaign's last sitting, so its README and RESULTS carry it as a third sitting rather than a new
campaign record (process call, shown). Reused arms are copied, never edited in a program whose log is filed.
**Construction:** SP's and FP §1's rules apply whole, except FP's disjoint pins. **Pins: the fewest,
from P4 up, reused by every program (Stephen, 2026-12-21: "get this down to the fewest number of pins as possible").**
FP made pins disjoint because three of its rows read what a pin carried from before (FP:124-125); no row here does,
and each program is loaded after a reset (the runner's `pnut-term-ts -r`, CB `bench/run-bench.sh:238`, "resets the
P2 into its loader", `PNut-Term-TS-User-Guide.md:593-595`; after a reset "all cogs disabled and I/O pins floating",
`silicon-doc-text.txt:240`), and every arm writes its own pin's mode before raising DIR, so no program inherits a pin
state from the one before. Every program uses at most P4–P7; BV-38's 32-pin capture uses them too, on EF-267's
design (one stimulus pin and monitors, `P2-EMPIRICAL-FINDINGS.md` EF-267 *Coverage*), with every other lane masked
out of the check. **The one wire is a bare P0–P2 wire, fitted by Stephen before the sitting** (it is not fitted now;
Stephen, 2026-12-21: "The bare wire is not fitted, but can be easily, so a single wire is a reasonable thing to
request"). **Only BV-35's DAC arm uses it** (P0 the DAC, P2 the ADC on the wire, the read-back path EF-252 to EF-254
measured on a P0–P2 wire; EF-063 proved the streamer-fed DAC on a wired path); nothing else is fitted. Every other pin-to-pin path is inside the chip: a smart pin's A or B input reads a
neighbouring pin's pad (relative −1, `silicon-doc-text.txt:204`). No other program configures or drives P0–P3; BV-38's
capture reads them as lanes of group `%000` and masks them. Every row pre-registers its
outcome classes before the run, including the class "matches no pre-registered outcome".

| Program | Pins | Rows, and what the design must do | Reused rig |
|---|---|---|---|
| BV-28 cog-start | none | VO-J-197: the Spin2 `COGINIT(n, …)` and `COGSPIN(n, …)` of a named, stopped cog, used as an expression, every other cog running; the result printed whole, pre-registered as the cog number, the cog number with bit 31 set (the reading of `Spin2_interpreter.spin2:1103-1105`, v55: `coginit x,y wc` then `_ret_ bitc x,#31`), or other. VO-J-201: the PASM2 `COGINIT WC` of each named cog 1..7 with every other cog running, C and D printed; − leg the same cog with some cog free; + leg `COGINIT` new with all busy (C 1, D `$F`, EF-386's control). The Spin2 and PASM2 calls run in the same cases so each Spin2 result is read against its own C. VO-J-202: a cog does `WRFAST #0,#B` and N `WFBYTE`s (N = 1, 4, 1000), then `COGINIT`s itself into a cog-exec image whose first instruction is `GETPTR`, written to hub; pre-registered B + N, the buffer start, 0, or other; − leg `GETPTR` before the `COGINIT` (B + N, EF-374), + leg a never-used cog's first `GETPTR`. VO-J-203: a target cog runs back-to-back `ALTD`s so an ALT is always pending; another cog restarts it, D[5] = 0 and 1, and after `COGSTOP`; the new program's first instruction is a `MOV` to a marker register, the ALT's would-be target read too; controls a never-used cog and a plain jump, as EF-214. VO-J-213: Spin2 `WAITMS(15_000)` at 200 MHz (3 × 10^9 clocks, past 2^31) bracketed by `GETCT()`; pre-registered "returns at once", "waits 15 s", or other; − leg `WAITMS(5_000)` (within the bound, waits). *As built (CF `tests/test-bv-28-cog-start.spin2`, arms C, G, A, W; READY 2026-12-21, CF `rig-review/BV-28.md`), where it differs from the above, each by FP §1 (a value no source states is printed, never gated on):* VO-J-201's − leg is the new-cog start with cogs 1..7 free (C 0, D the started cog); the named cogs with some cog free are printed, since no source states their C. VO-J-202's − leg is `GETPTR` − B = 0 right after `WRFAST #0,#B` (EF-374's "after WRFAST 0"); B + N is printed, not gated (no source states `GETPTR` per `WFBYTE`), and CARRIED is the first `GETPTR` equal to the one read before the `COGINIT`. VO-J-203's restart is swept across eight CT residues of T0 (EF-217: a start lands on one residue whatever the launcher's delay), the landing printed; the plain jump is replaced by the ALTD chain's own fall-through (+ leg) and a NOP chain (− leg), since a jump after an `ALTD` would take the ALT. VO-J-213's + leg is `WAITMS(0)`, and each wait is bracketed by `GETMS()` as well, so a wait past 2^32 clocks cannot read short | BV-16 arm E `CF/tests/test-bv-16-cog-core-2.spin2:1277-1505`; EF-214's rig (VO-J-059); EF-374's `GETPTR` rig |
| BV-29 async | P4, P5 (VO-J-210's 4-pin capture, base P4, also reads P6 and P7 as lanes; neither is configured or driven) | VO-J-198: P4 transmits one word; at the first `RDPIN WC` reading busy clear the cog does `DRVH`, `DIRL`, `WRPIN #0` with OUT low, `WRPIN #0` with OUT high, or nothing (control); P5 reads P4's pad with the capture control first. Pre-registered: the pad stays high to the stop bit's computed end (EF-408's frame) or changes before it, at 8, 12 and 16 clocks a bit. VO-J-210: P4 `%11110` and P5 `%11111` with A = relative −1 (P4's pad, no wire) at 1, 2, 3 and 4 clocks a bit (X = N << 16 + 7), 64 bytes a rate; transmit judged from a streamer capture of P4's pad (4-pin, one sample per clock, EF-267) and receive from P5's words, separately, each pre-registered correct or not; 1 and 2 clocks a bit are faster than the clock/3 Parallax states (G-047, `KNOWLEDGE-GAPS.md:53`), so a failure there is a pre-registered class, never read as a rig fault; 8 clocks a bit the + leg (EF-353's rate), a wrong-rate receiver the − leg. *As built (CF `tests/test-bv-29-async-4.spin2`, arms C, A, B; READY 2026-12-22, CF `rig-review/BV-29.md`):* arm C runs first and shows that the capture resolves one-clock bits: the streamer sends the same 64 words at 8, 4, 3, 2 and 1 clocks a bit, read through P5 as monitor and on P4's own lane. Arm A (VO-J-198) acts at the polled busy clear at 8 poll phases, and in fixed-clock rows; its + leg is a `WRPIN #0` with OUT low seen to cut the stop bit, one clock longer per clock later. Arm B (VO-J-210) sends each rate back to back (a word every 10N clocks) and spaced (10N + 8), and the receiver is also fed by the streamer, so each direction has its own legs; the classes are CORRECT, CORRECT-ONLY-SPACED, WRONG and WRONG-BACK-TO-BACK. The analysis reads the raw samples before accepting WRONG: a frame longer than 10N + 8 clocks would overrun the spaced feed too | BV-20 arm B `CF/tests/test-bv-20-async-3.spin2:2626-2902` (EF-408's rig) |
| BV-30 sync-io-clocks | P4–P7 | VO-J-199: BV-23 arm I moved down from P12–P15 to P4–P7 (the bit on P5, P4 read through the adjacent-pin input; the 200 and 10 MHz reproduction of EF-401 below re-proves the arm on the new pins) at 20, 50, 100 and 150 MHz, with 200 and 10 MHz in the same load as the reproduction of EF-401; arm D's output rows at each clock as the control that the register is in force. The clock control must tell each clock apart: BV-23's tells 10 MHz from 200 MHz only (`CF/tests/test-bv-23-sync-io.spin2:159-160`). *As built (CF `tests/test-bv-30-sync-io-clocks.spin2`, arms K, D, O, I at each clock; READY 2026-12-22, CF `rig-review/BV-30.md`):* the clock control is P4's rise through its own 150k drive, which nothing clocks, read as a ratio to the same rise at 200 MHz just before and after each clock; its windows (a tenth, and a clock a run) keep the six labels apart for a charge time of about 0.3 to 4.7 µs, and the one held figure, from P12, is 1.4 µs. Above that range no clock has a verdict; just below it 10 and 20 MHz have none. The analysis also compares the PC's time stamps on each clock's two HOST TIMER lines with the label (good to about 2 %) before it accepts a cost: the program cannot read them. Nothing is printed while a clock is under test. Arm O is kept: a cost of 0 is called only where O and D show the bit at work at that clock. MIXED 0/1 is a class of its own. If 200 or 10 MHz does not reproduce EF-401, the four new clocks are printed and not called good | BV-23 arms I, D `CF/tests/test-bv-23-sync-io.spin2:2007-2048`, `:1924-2006` |
| BV-31 e7-followers | none | VO-J-200 (F-653): after a no-wait `RDFAST`, a `WRLONG` at the gaps where EF-207 found it released, followed at once by each follower class: a read of the same long (W1, the + leg: lost), a `NOP` (W2, the − leg), a read of another long, a `WRLONG` to the same long and to another, a `RDBYTE` of the same long, an `RFLONG`, a `SETQ` block read; then the settled read-back. W2's "escaped or released then landed" ambiguity (ET `tests/test-evidence-trust-pc-e7-map.spin2:165-175`) is designed out or each class states it. *As built (CF `tests/test-bv-31-e7-followers.spin2`, arm F; READY 2026-12-22, CF `rig-review/BV-31.md`):* the gaps are k = 3, 0 and 7, 64 cells × 4 repetitions, a fresh cog per trial; the ET rig is compacted, not copied whole. The `NOP` ambiguity is designed out at k = 3, where the same load's same-long read loses the write in every cell, and stated per class at k = 0. Where a class cannot tell, it says NOT SEPARABLE: a `WRLONG` to the same long that leaves its own value cannot show whether the first write was lost; a `SETQ` block read that lands cannot be told from a one-instruction gap; and a follower that does not finish (its target read by cog 0 before and after the stop) cannot tell a lost write from one the stop dropped, since no source states what a `COGSTOP` does with a released write | ET `test-evidence-trust-pc-e7-map.spin2` arms W1, W2 (`build` `:961`, `trial` `:1159`, `cls_w1` `:1474`, `cls_w2` `:1490`) |
| BV-32 hub | none | VO-J-063 unloaded half: the landing clock of each part of a crossing `WRLONG` (X + 1, + 2, + 3) and `WRWORD` (X + 3), measured separately: a reader that samples L0 alone and L1 alone with aligned single-long reads, the write's start swept one clock at a time through 8 phases, so each part's landing is placed to one clock; the same for aligned `WRLONG`s to L0 and to L1 as the calibration. The split is the difference. The mirror for a crossing read: two writers change L0 and L1 at known clocks. EF-319's controls kept (bytes 16 clocks apart MIXED, aligned none). The design shows by arithmetic, in its header, that it tells a split of 1 clock from 2 and from 3..8. VO-J-206, run first in the load because the split arm's phase sweep rests on it: in each cog 0..7, a single `RDLONG` of each slice s (long base + 4s) issued at each CT phase p (`GETCT`, `WAITX`, `RDLONG`, `GETCT`), the wait printed per (n, s, p) and fitted to slice = (p + f(n)) mod 8; pre-registered: one f(n) fits every cell of a cog, or none does; EF-144's one-cog phase is the + leg reproduced. *As built (CF `tests/test-bv-32-hub.spin2`, arms F, S; READY 2026-12-22, CF `rig-review/BV-32.md`):* arm F also times `WRLONG` (arm S rests on it) and `RDLUT`, its − leg: 3 clocks everywhere and no f fits. In arm S the one-clock resolution comes from the cog pair, not the start sweep: a cog meets a slice only every 8 clocks, so the start sweep alone moves the wait and not the landing; 14 pairs give each difference 1..7 twice. The mirror writes L0 alone or L1 alone in separate runs, by one writer, not two in one trial. Extra + leg: a 9-long block's ladder reads 1..8; X runs in slices 0 and 7. A split of 1 is told from 3..8 by the reads alone, and from 0 and 2 only with SD:2999's single-port slice (9 and −7 likewise; the verdict line says so); splits of 2..8 print as a bracket. If arm F's fit fails, arm S says NO VERDICT | BV-05 arm A `CB/tests/test-bv-05-multi-cog-hub.spin2:1404-1766` (pairs and residues `:137-140`); EF-144's rig |
| BV-33 cordic-accuracy | none | VO-J-204: `QROTATE` and `QVECTOR` over a sweep of angles at several magnitudes, `QLOG` and `QEXP` over a log-spaced argument set; the exact values computed off-chip in double precision. The design chooses between printing raw results and comparing on-chip against a host-computed table compiled into the program, and shows the output fits the DEBUG data limit (memory `reference_debug_data_size_silent_load`, ≤ 5.8 KB proven) or reports through P62. Pre-registered: the largest error in LSBs per operation, printed, never gated on (FP §1); + leg EF-185's examples reproduced; − leg a deliberately wrong table entry seen as an error. *As built (CF `tests/test-bv-33-cordic-accuracy.spin2`, arm A; READY 2026-12-22, CF `rig-review/BV-33.md`):* both ways, a compiled-in table of 992 exact values compared on-chip, and 4,096 random points an operation printed raw, about 300 KB of log. The table was rebuilt by a second host program from the header's rules and matches. EF-185 has no `QLOG` or `QEXP` example, so their + leg shows only the documented unit (SD:3391, :3402). The angle error of `QVECTOR` is read by vector length, computed from the raw points: the printed lines group random points by drawing range, not by length | EF-104, EF-184, EF-185 rigs |
| BV-34 wait-release | P4 | VO-J-205: a sender cog stamps its action with `GETCT` and the waiter `GETCT`s after its wait: `WAITSEn` on a P4 edge driven by the sender (event set with `SETSEn`), `WAITATN` after a `COGATN`, `WAITPAT` on P4's pattern, `WAITXFI` on a streamer command's finish; pre-registered: a clock count per wait, the same in twin and release twin, or varying; + leg `WAITCT` reproduces EF-284's target + 4; − leg a wait whose event never comes, ended by its timeout. *As built (CF `tests/test-bv-34-wait-release.spin2`, arm R; READY 2026-12-22, CF `rig-review/BV-34.md`):* each wait's start is swept over 49 places at all 8 CT phases, from well before its event to well after it, plain and with a `SETQ` timeout; a `POLL` in the wait's place gives the clock at which the flag can first be read, so the wait's own clocks are told from the event's delivery. No source gives the clock at which a streamer command finishes, so the `WAITXFI` figure is relative. EF-176's control (`WAITATN`, 6 clocks stamp to stamp) and EF-323 (`WAITXFI`) hold one placement each; those arms stay for the sweep, the flag's clock and an event already set | EF-204's rulers; EF-284 |
| BV-35 streamer | P0, P2 on the P0–P2 wire fitted for the sitting (VO-J-207 only); VO-J-211 none | VO-J-207: a streamer DAC mode whose lane string repeats a letter (`1DAC2`, `1DAC4`, `1DAC1`) drives the cog DAC channel to P0 (`%TT = %01`, EF-063), each value held; P2's 1x ADC reads the node on the wire, as EF-252 to EF-254 did; the wire is certified digitally first, both legs, as EF-063's rig note requires; pre-registered: each value's bits repeated across the byte, or other; + leg `SETDACS` levels `$00`, `$55`, `$AA`, `$FF` read on the same path and ordered; − leg EF-063's `T0`: the same streamer program with P0 at `%TT = %00`, where the pin holds its own level field and ignores the streamer, so P2 reads one level across every value (EF-063: spread 1 against 5,330); an undriven node is not used, because a released pin holds its last state on pin capacitance (EF-063's rig note). P1 and P3 untouched. VO-J-211: `XZERO` behind a running 256-rollover `XINIT`, the command buffer empty and full, `GETCT` around it (EF-197 ran `XZERO` on an idle streamer only, `:3056`, and `XCONT` behind a running command); pre-registered 2 clocks or the prior command's end (SD:1407); + leg `XCONT` reproduces EF-197. *As built (CF `tests/test-bv-35-streamer.spin2`, arms D, X; READY 2026-12-22, CF `rig-review/BV-35.md`):* P2 meters the wire with its own smart ADC, as EF-063's reader did, not through P3 (EF-252 to EF-254's meter, not allowed here). The `SETDACS` ladder has 16 codes, not 4, so an unexpected level can be named, and a 4DAC8 step (EF-063's own case) joins the + leg. The wire is certified before and after arm D; a failure gives arm D NO VERDICT and arm X still runs. VO-J-211's − leg, which this row did not name: `XZERO` on an idle streamer (EF-197, 2 clocks) and a `NOP` with the buffer full. `XZERO` is issued at ten offsets, 0 to 201 clocks, behind the running command | EF-063's streamer-fed DAC; BV-15's P0–P2 analog rig (EF-252 to EF-254); EF-197's rig |
| BV-36 counter-rate | P4, P5 | VO-J-209: P4 in NCO frequency mode at `clkfreq`/2, /3, /4, /8; P5 in `P_COUNTER_PERIODS` and `P_COUNTER_TICKS` with A and B from P4 (relative −1, no wire), a fixed gate; counts compared with the NCO setting; pre-registered: the highest rate counted without loss; + leg /8 (EF-017, EF-229 rates); − leg a gate whose count is known short. *As built (CF `tests/test-bv-36-counter-rate.spin2`, arm T; READY 2026-12-22, CF `rig-review/BV-36.md`):* `clkfreq`/2.5 is added and /3 is run in both its duties, so a limit in seeing one-clock levels can be told from a limit on rate. Gates X = 1,000,001 and 20,000,000 (P2AN004's 100 ms). P4's pad is captured (1,024 samples) before and after the count in the same run. A second − leg per mode is a known loss. The first window of each run is printed and never judged, since no source gives the delay from `DIRH` to the first rise the pin sees. `P_COUNTER_TICKS` without loss says that no clock was lost, not that every rise was seen; `P_COUNTER_PERIODS` says that. Not covered: a signal not locked to `clkfreq`, a counter on its own pin, the input filters | EF-017, EF-229 rigs |
| BV-37 rdpin-c | P4 long repository (the + leg only); P5 sender (driven input, async or sync transmit); P6 receiver or counter, A from P5 (relative −1); P7 the sync clock, B from P7 to P6 (relative +1) | VO-J-212: C from `RDPIN WC` and `RQPIN WC`, and Spin2 `RDPIN()` bit 31, against Z[31]: `%01011`, `%01101`, `%01110` at a negative count; `%11101` and `%11111` with the top data bit set, sent from a neighbouring pin; pre-registered per mode: C = Z[31], C = 0, or other; + leg EF-352's span read reproduced (C 0 with bit 31 clear); − leg ADC raw mode (C 0 with Z[31] 1, EF-407). *As built (CF `tests/test-bv-37-rdpin-c.spin2`, arms P, M; READY 2026-12-22, CF `rig-review/BV-37.md`):* P5 and P7 are plain outputs driven by cog 0, not smart pins, so every edge has a known place and C is also read while a word arrives. Arm P runs first and shows on the same reading routine that C can read 1 with Z[31] 0 (ADC scope mode armed, EF-407's control, a third leg) and 0 with Z[31] 1; the span is in a register, where EF-352 used an immediate. Every mode is read with Z[31] 1 and 0, acknowledged and with `RQPIN` only; words of 32 and 8 bits. A stimulus that did not arrive as sent gives that mode alone NO VERDICT. The counts run from −7 to 7, so in the count modes a C that followed a bit from Z[3] to Z[30] would read as Z[31]; the program says so | EF-352's repository rig; BV-20's serial pair |
| BV-38 capture-32 | P4–P7 (the capture reads all 32 lanes of group `%000`; only P4–P7's are checked) | VO-J-208: 32-pin capture (`%1111 dddd wppp 0001`, `WFLONG`) of group `%000`, on EF-267's design moved to P4–P7: P4 a `TRANSITION` stimulus (one transition per 64 clocks), P5 and P6 monitors (A = relative −1, −2), P7 a null held low; 1,024-sample captures at NCO 1:16 down to 1:1, P4–P7's lanes checked in every long (edges at exact 64-sample spacing; a lost or repeated sample moves an edge), every other lane masked (P0–P3 floating or on the wire, P8–P31 undriven). Why four pins do: the rate is the FIFO's longs per clock, set by the mode's width, not by the lanes' values; a loss shows in the stimulus lanes' edge spacing. Pre-registered: the highest NCO rate with every edge in place; + leg 1:16, − leg a known one-sample slip inserted by the program and seen. EF-267's rig was group `%010`, base P16. *As built (CF `tests/test-bv-38-capture-32.spin2`, arm C; READY 2026-12-22, CF `rig-review/BV-38.md`):* each rate runs at 64 phases one clock apart, so an edge falls on every sample index. The slip (a drop and a repeat, 64 places each) is inserted in real 1:16 captures; at the faster rates the checker's sight of a slip rests on computed buffers. A lane row per rate shows each steady lane changing. LOSS-AT rests on longs missing, a wrong command length or a single lasting shift; an edge a sample off with nothing missing is MATCHES-NONE, and so are several slips in one capture with every long written, so §4 reads the detail lines before naming either | EF-267's 4/8/16-pin rig (`test-vo-j-005r-streamer-capture-ceiling-and-skew`) |

**Verify.** *Normal:* each of the eighteen rows (VO-J-063, VO-J-197 to VO-J-213) maps to an arm of exactly one
program, eleven programs BV-28 to BV-38; each compiles clean under `pnut-ts -d`, `.bin` and DEBUG data sizes recorded; each has a READY read-only rig
review (CF `rig-review/BV-NN.md`). *Edge:* an engine that stops fitting a cog splits by arm and this table is updated in
the same edit; a design that finds its row answered by a held log stops and reports. *Error:* a pin outside the
program's listed pins, or outside P4–P7 in any program but BV-35's DAC arm (P0, P2); a P1 or P3 configured or
driven by any program; any wire other than the fitted P0–P2; an arm without
both legs; a BV-32 design whose reader takes the two longs on consecutive clocks; a BV-30 clock control that cannot
tell the six clocks apart; a BV-33 whose output exceeds the proven DEBUG data size without a P62 report; a BV-35 DAC
arm whose wire certification fails (stop and confirm the measurement: the wire, then the rig); a BV-28 `WAITMS` arm run at a clock other than the one its bound is computed for.

## 2. Fourteen VO rows filed before design (goal)

VO-J-200 (E7 followers, F-653) and VO-J-201 (named `COGINIT WC` C for cogs 1..7 with every other cog running), and the
audit's twelve in § Scope order: VO-J-202 `GETPTR` across `COGINIT`; VO-J-203 a pending ALT across `COGINIT`; VO-J-204
CORDIC accuracy; VO-J-205 wait release; VO-J-206 hub slice phase; VO-J-207 streamer DAC lane levels; VO-J-208 32-pin
capture rate; VO-J-209 counter top input frequency; VO-J-210 async top rate (G-047 named, the gap row kept until the
result lands); VO-J-211 `XZERO` behind a running command; VO-J-212 `RDPIN` C against Z[31]; VO-J-213 `WAITMS` past
its bound. Each with its search record (the audit's `returns/` row is its start, re-run here, never copied as a
result) and its *Ledger check* by body (the hygiene gate fails a row from VO-J-089 on without one, FP §7). VO-J-201's
check names EF-297 and EF-386; VO-J-203's EF-214 and EF-145; VO-J-204's EF-104, EF-184, EF-185 and VO-J-067;
VO-J-206's EF-144, EF-300, EF-301; VO-J-208's EF-095, EF-267; VO-J-211's EF-197; VO-J-212's EF-352, EF-381, EF-407.
The counter moves to `VO-J-214` in the same edit.
**Verify.** *Normal:* `audit-register-hygiene.py --quiet` CLEAN on VOP; the counter reads `VO-J-214`. *Edge:* a
row whose re-run search finds an answer in a held log is not filed; its question leaves § Scope and its line goes to
«#576» as an ANSWER, this plan updated in the same edit. *Error:* a row without "Ledger check"; two rows for one
question.

## 3. The sitting (goal)

One sitting after every program has a READY review and a whole-set audit passed (SP ruling, 2026-12-02). No
power-cycle is needed: no row reads a first use after power-up (stated on the run sheet, not assumed by him). Manifest
CB `bench/manifest-final.txt`, run from CB `bench/` with `bash run-bench.sh manifest-final.txt -p <serial>` (the runner
loads each line with `pnut-term-ts --headless -r … -p "$DEVICE"`, `run-bench.sh:238`); order
BV-28, BV-31, BV-32, BV-33, BV-34, BV-35, BV-29, BV-36, BV-37, BV-38, BV-30: the no-pin programs first, then the pinned
ones (each starts from the reset its load gives, so their order on shared pins does not matter), and the
clock-switching program last, so a clock left wrong cannot
reach another program's load. BV-28's `WAITMS` arm waits by design, about a minute in all, 110 s at worst (its header, HOW TO RUN, gives the figure and the
hang limit that its manifest line takes as the timeout); the run sheet says so, so a pause there
is not taken for a hang. The run sheet's Rig section asks Stephen to fit the bare P0–P2 wire before the first load
and leave it for the whole sitting, naming it as the one wire, used by BV-35 only. Fitted from the start, it costs the
other programs nothing: none configures or drives P0–P3, and BV-38 masks those lanes. If it is missing or loose at
BV-35, the wire's digital certification fails first and the arm stops (§1 *Error*).
A `# wire:` line makes the runner stop at any END program that does not print `WIRE GATE: PASSED` (CB `bench/run-bench.sh:40-44`,
`:626-635`), and only BV-35 prints it: the line cannot go in the one manifest. Either BV-35 gets its own wired manifest (the
form of CB `bench/manifest-group-b.txt`; a missing wire then stops the run there, to be refitted and resumed) or the one manifest
carries no `# wire:` line; the first is recommended. *As built (2026-12-22):* the first, and BV-35 runs first of all,
from CB `bench/manifest-final-wired.txt`, so a bad wire shows while Stephen is still at the board; the other ten follow
from `manifest-final.txt` in the order above, both started by one command line joined with `&&`. The run sheet also says that BV-38 is silent for about 4 s after its
"running" line, by design. Run sheet `CF/RUN-SHEET-LAST.md` in `CF/RUN-SHEET.md`'s form (not `-FINAL`: `.gitignore:156-157` ignores `*-FINAL.md` and `*-FINAL-*.md`).
**Verify.** *Normal:* the runner against the stubs (CB `runner-proof/plug-stub/run-suite.sh`) lists every line once.
*Edge:* a stop and resume lists each line once. *Error:* a line whose review is not READY.

## 4. Results analysed, second-read, accepted (goal)

As FP §5: per program `CF/analysis/BV-NN.md` against its pre-registered outcomes, then a fresh second reader; accepted
results become EF entries from `EF-411`, with an `EF-INDEX.md` row and the VO flip in the accepting commit; a rig defect
voids its arm, which is fixed, hardened and re-run once (FP §4 step 4).
**Verify.** *Normal:* every arm has a verdict and an agreeing second-read file. *Edge:* a result in the "matches no
pre-registered outcome" class is analysed as FP §5 and accepted only with the second reader's agreement on what it
shows. *Error:* an EF from a first read alone.

## 5. Registers landed (goal)

- VO flips; VO-J-107 STRUCK with Stephen's 2026-12-21 reason and a G row from `KNOWLEDGE-GAPS.md`'s next id.
- FR entries updated in place in batch v1.26.1: F-750 (the four Spin2 lines get a corrected proposed correction from
  BV-28), F-653 (its status and correction from BV-31), F-760 (from BV-32), F-774 (from BV-30), and the async
  entries VO-J-198 bears on (F-748, F-775). Each proposed correction states the answer for code, never a bare "not
  tested" (§ Standing rulings, new).
- The audit's twelve: each result lands on the served lines § Scope names, through the entry that already covers the
  line (F-729 for VO-J-210, F-687 for VO-J-211, F-749 for VO-J-212, F-659 for VO-J-205) or a new F where none does
  (`getptr.yaml:19`, `cog_state.yaml:114-115`, `cordic.yaml:189` and P2AN002 `:95`, `hub.yaml:74`,
  `modes-reference.yaml:133`, `pin-capture.yaml:191`, P2AN004 `:92`). For VO-J-212 and VO-J-213, whose lines the
  landing plan gives a safe form first (S0522, S0625; S0091; T005 and S0610 are «#576»'s alone, § Scope row 11), the
  result updates that entry: where C
  equals Z[31] the Spin2 `RDPIN()` method is served for that mode, and S0091's derived answer is confirmed or
  replaced. S0522's proposal is corrected in either case: EF-352 does not show C = Z[31] (§ Scope, row 11).
- A new F for any served line a result contradicts, with its class search in CF `analysis/CLASS-SEARCH.md`'s form.
**Verify.** *Normal:* hygiene CLEAN on all four registers; `audit-errata-summary-lines.py` CLEAN; `audit-kb-pending.py
--session` changes by exactly the F-entries filed. *Error:* an EF accepted in a commit leaving its VO row unflipped.

## 6. Reader documents (goal)

The eight artifacts «#559» changed (commit 7d5ba73d: `engineering/ingestion/README.md`,
`engineering/ingestion/external-inputs/from-Chip/README.md`, HV `P2-EMPIRICAL-FINDINGS.md`, HV `README.md`, VOP, CB
`README.md`, CF `README.md`, `engineering/operations/README.md`) and HV `EF-INDEX.md`, brought to this sitting's
results; CF `README.md` carries the sitting as its third (CF has no RESULTS file; its README holds the results, `:41`).
Also `KNOWLEDGE-GAPS.md` G-047 (VO-J-210's result answers it) and the VO-J-107 G row. One row per artifact
(`Changed: <commit>` or `Checked, no change: <what was read>`).
**Verify.** *Normal:* every artifact named has its row, and every count in them agrees with VOP's and EFL's counters
after §4. *Edge:* an artifact that names no sitting (a count only) gets the count. *Error:* a README stating the
follow-on as the last sitting; an EF from this sitting missing from `EF-INDEX.md`.

## Documentation Blast Radius

2026-12-21 — `python3 engineering/tools/validation/audit-guide-conformance.py --inventory`: **PASS — guide layer
conformant across 49 file(s).**
Re-run 2026-12-21 after the revision: the same, PASS across 49 files.
The behaviours this sprint changes are the KB's answers to eighteen questions; no served file changes here (YAML
hold), so the radius is the records that describe the bench and its results, each named in §6: the eight «#559»
artifacts, `EF-INDEX.md`, `KNOWLEDGE-GAPS.md` (G-047, the VO-J-107 row), VOP and EFL counters (§2, §4), and the new
run sheet `CF/RUN-SHEET-LAST.md` (§3). CB `bench/README.md` is checked, not changed: the manifest gains no line form
(every line is a three-field `-d` line). Counts: VOP's open-row count and the ingestion dashboard's EF count move with
§2 and §4, recorded in §6's rows. The served YAML lines each result bears on are named in §5 and change only in the
held batch, through FR. Checked, not changed: `engineering/analysis/2026-12-01-from-chip-study/bench-crosscheck.md`
names EF-410 (`grep -rln EF-410`), but that folder is Stephen's untracked working record, never staged.

## Planning Gate

*Met, 2026-12-21: round 1 resolved, the rig fact answered (aspect 4), and the confirm read GATE MET with its two
findings fixed (below).*

**Audit, round 1** (fresh read-only agent, 2026-12-21): **GATE NOT MET**, BLOCKS-GATE 3, SHOULD-FIX 6, MINOR 2. It
re-ran the counters, the four hygiene runs, the doc audit, `audit-kb-pending.py --session` and `git status`, all
matching; sampled the § Scope YAML lines, SD:204, :240, :1407, FP:124-125 and the reused-rig anchors, all holding;
counts 18 rows, 11 programs, 14 VO rows, each row in exactly one program. Each finding checked here and resolved:
1. The plan said a P0→P2 **and P1→P3** wire; the memory (Stephen, 2026-12-15) says one wire, P0–P2, nothing else →
   corrected everywhere (§1 construction note, BV-38, aspect 4); the rig fact is put to him for this sitting.
2. BV-38 read P0–P3 as "predicted from the wire" → BV-38 rebuilt on EF-267's design on P4–P7, every other lane
   masked (§1).
3. BV-35's wireless DAC read-back unproven (EF-252 used the wire and did not test `%TT = %01`) → BV-35's DAC arm moved
   onto the fitted wire, the path EF-252 to EF-254 measured, with EF-063's streamer-fed drive (§1, aspects 4 and 5).
4. Research claims without results → aspect 5 now says why no bench prototype is possible (one sitting) and how each
   risky design is held.
5. Process calls carry no quote from Stephen → **disputed**: sprint-plan §1 makes process the author's, decided and
   shown, never asked; the rig-bearing pin decision is his ruling, quoted, and the wire use goes to him.
6. Citations → the BV-05 consecutive-clock cite narrowed to `:56-74`; scope item 10 narrowed to "behind a running
   command" (EF-197 ran `XZERO` idle only); BV-38 states EF-267's group `%010` differs. EF-144's description: its
   heading's phase dependence is (first-long slice − CT phase), as VO-J-206's + leg uses it; unchanged.
7. Pins loose → BV-38 on P4–P7 with why four pins suffice; BV-37's pins named one by one.
8. Section parts → edge cases added to §2 and §4; §3 cites `run-bench.sh:238`.
9. Hard stops → reworded to "stop and confirm the measurement" (§1 Verify, aspect 6).
10. Blast radius → `bench-crosscheck.md` recorded as checked, out of scope (his working record).
11. Async below clock/3 → BV-29 pre-registers failure at 1 and 2 clocks a bit as a class.
Fixes 1, 2, 3 and 7 change decisions. Stephen answered the wire on 2026-12-21: it is not fitted now, and he fits it
for the sitting (aspect 4). The confirm read of these four fixes follows.

**Confirm read** (fresh read-only agent, the fixes only, 2026-12-21): **GATE MET**, BLOCKS-GATE 0, SHOULD-FIX 1,
MINOR 1; round-1 findings 1–11 each RESOLVED. It checked: no P1–P3 wire or "already fitted" wording left; every
program's pins against §1 Verify's error list; BV-38 against EF-267 (EFL:4499-4515) and the 32-pin mode (SD:1383);
BV-35's path against EF-252 to EF-254 and EF-063; the 18/11/14 counts, VO-J-214 next; §3 against §1; aspect 4's
rows; every §-reference in the touched text. Its findings, each checked here and fixed:
1. BV-35's − leg read an undriven node, which is no defined null: EF-063's rig note says a released pin holds its
   last state on pin capacitance (EFL:903-906, read here) → the − leg is now EF-063's `T0`, the same streamer
   program at `%TT = %00`, where P2 reads one level across every value (EF-063: spread 1 against 5,330) (§1).
2. BV-29's pins named P4, P5 while its 4-pin capture also reads P6 and P7; and § Standing rulings' free-pin line was
   loose → BV-29's cell says the capture reads P6 and P7 as lanes, neither configured or driven; the free-pin line
   now reads "not configured or driven" with both dates.
Not checked by it: the hygiene runs and counters (round 1 re-ran them, matching), the reused rigs beyond BV-05,
SD:1407, §5's F-entry coverage, EF-252's 200 MHz line; none was touched by a fix. No plan section calls for a
procedure no current skill covers (the designs, rig reviews, sitting and landing follow FP's skills and campaign
form), so no skill-evolution entry.

**1. Standing rulings** (searched: memory index, `.claude/doctrine-overlay.md`, SP, FP, the evidence-trust plan, the
audit's STUDY.md): SP's and FP's rulings carried (§ Standing rulings); the free-pin rule (2026-12-15, memory
`reference_bench_free_pins`) and Stephen's pin ruling of 2026-12-21 (*"get this down to the fewest number of pins as
possible. If there are no jumpers on the pins, then I do not care. If there are jumpers, I need to know about
that."*), applied in §1's construction note and recorded in the doctrine overlay (*At the bench …*); *"The YAML is
guidance to agents writing code. Statements like 'not tested' are not useful for writing code"* (2026-12-21, the
overlay's *"Marked unknown" is the interim*); the YAML hold (2026-11-10); the hardware-verification policy (memory
`feedback_hardware_verification_jumper_vs_external_policy`), keeping VO-X and VO-P out; the evidence-trust plan's
Q6 = A (2026-11-10), reversed by Stephen on 2026-12-21 ("yes") on Parallax's schematic, which is «#576»'s, not this
plan's; accepted EFs frozen (`AUTHORITATIVE-SOURCES.md` §1.5.6).

**2. Intent** — his words: *"We can't have unknowns if we're going to release a new YAML set"* (2026-12-21); the five
original rows ("yes", 2026-12-21); the audit's twelve ("yes A", 2026-12-21); VO-J-107 to the gaps register ("yes",
2026-12-21). Done means every row has an accepted EF or a voided-and-rerun arm, and the held batch's entries that the
results bear on state an answer for code (§5). How the sitting runs: SP's one-sitting ruling (2026-12-02), with no
jumper (his pin ruling).

**3. Decisions and open items.**
- Decisions map to sections: the programs, their rows and pins (§1); the VO rows (§2); the order and run sheet (§3);
  acceptance (§4); landing (§5); reader documents (§6).
- Process calls made by the agent and shown: the third sitting in CF rather than a new campaign; BV-28 and BV-32
  widened to their families; FP's disjoint-pin rule dropped with its reason (§1); the audit's non-bench dispositions
  to their own plan «#576» (§ Scope, Out); `WAITMS` run at the 200 MHz its bound is computed for.
- **Punch-list pass**, 2026-12-21, put as one group beside the written plan: (1) the corrections register, 135
  entries in batch v1.26.1; (2) the document-production punch list, 27 OPEN; (3) the PNut-TS punch list, 17 open,
  item 17 the v1.26.1 compile-gate blocker and item 14 widened by the audit; (4) the p2kb-mcp punch list, 1 open; (5)
  the candidates buffer; (6) VO-X-001/002 and VO-P-001/002. The agent recommended leaving all six out, item 14's
  widening to «#576» and item 17 to the release path. His answer: *"agreed leave out"*. All six are declined for this
  sprint and stay on their lists.

**4. Premises, measured 2026-12-21:**

| Premise | Command or source |
|---|---|
| Counters `EF-411`, `VO-J-200` | `sed -n 21p` HV `P2-EMPIRICAL-FINDINGS.md`; `sed -n 11p` VOP |
| Registers clean | `audit-register-hygiene.py --quiet <register>` on FR, `KNOWLEDGE-GAPS.md`, `SOURCE-ERRATA.md`, VOP: exit 0 each |
| Guide layer conformant | `audit-guide-conformance.py --inventory`: PASS, 49 files |
| No tracked change in the tree | `git status --short` with untracked lines dropped: empty |
| Each load starts from a reset with every pin floating | `silicon-doc-text.txt:240` |
| A pin reads a neighbour's pad with no wire | `silicon-doc-text.txt:204` ("inputs from relative pins, -3 to +3"); EF-220 (P4 observed by P5, no wire) |
| The bench runs at 200 MHz from the 20 MHz crystal | EF-252's applicability line (HV `P2-EMPIRICAL-FINDINGS.md:4222` entry), as every CB and CF program |
| The twelve audit questions have no held answer | each `returns/` row's search record (STUDY.md §5, the returns verified against the inventory, 0 errors) |
| The F-entries §5 names cover their lines | `grep -n '^### F-749\|^### F-659\|^### F-729\|^### F-687'` FR |
| Rig: one bare P0–P2 wire for this sitting, nothing else on P0–P31 | Confirmed with him 2026-12-21, with BV-35's use of the wire: "The bare wire is not fitted, but can be easily, so a single wire is a reasonable thing to request." The memory `reference_bench_free_pins` (2026-12-15) said fitted; it is updated. He fits it before the sitting (§3) |
| Each load resets the P2 | `run-bench.sh:238` (`pnut-term-ts --headless -r`); `PNut-Term-TS-User-Guide.md:593-595` |
| A streamer-fed DAC reads back on the P0–P2 wire | EF-063 (streamer-fed DAC needs `%TT = %01`, read by an ADC over a wire); EF-252 to EF-254 (P0's DAC read by P2's 1x ADC on a P0–P2 wire) |

**5. Research.** The class searched: every served "not documented"-family line and every batch sentence (the audit,
646 and 87), not the five rows alone. The reused rigs' line ranges were read when the plan was drafted (§1's Reused
rig column), and the gate review re-read their function anchors (2026-12-21). **No bench prototype can run before
the sitting**: SP's ruling is one sitting after the whole set is certified (2026-12-02). So a risky design is held by
a proven path or an in-load control, and compiled and sized in its design task before its READY review:
- BV-35's DAC read-back: no longer a wireless path (the round-1 review found none proven). It uses the bare P0–P2
  wire Stephen fits for the sitting, the path EF-252 to EF-254 measured, with EF-063's streamer-fed `%TT = %01` drive and the wire certified first.
- BV-32's phase sweep: rests on VO-J-206's slice map, so VO-J-206 runs first in the load and the split arm reads its
  own phase fit.
- BV-28's pending ALT: the design's control shows the ALT pending at the `COGINIT` clock before the arm counts.
- BV-29's 1-clock-a-bit transmit: judged by a 4-pin capture, which EF-267 measured at one sample per clock.
- BV-33's output volume: fixed in its design, against the proven DEBUG data size (memory
  `reference_debug_data_size_silent_load`) or a P62 report.
Sprint-start preview (read-only): the tree is clean of tracked changes; `todo_list` shows «#574» in progress, «#576»
pending; no build baseline applies (bench programs are compiled per task).

**6. Named unknowns.**
- Whether a pending ALT can be held across a `COGINIT` by the back-to-back `ALTD` rig (EF-214's rig could not):
  BV-28's design shows the ALT pending at the `COGINIT` clock with a control; if the control does not show it, stop
  and confirm the measurement (the control first, then the rig), and only then bring the row back to Stephen with
  the KB form the audit proposed.
- Whether the streamer-fed DAC level on P0 reads on P2's ADC as EF-252's level-driven DAC did: BV-35's `SETDACS` +
  leg shows it in the same load; if the + leg fails, stop and confirm the measurement (the wire's digital
  certification, then the ADC path) before any result is read.
- Whether `%11110` at 1 clock a bit is captured cleanly: BV-29 uses a 4-pin capture, one sample per clock (EF-267),
  and judges transmit from the capture and receive from P5's words separately.
- Whether BV-33's sweep fits one load: the design sizes it; a sweep too large is split by operation, this table
  updated in the same edit.
- Any result that matches no pre-registered outcome: analysed as FP §5, and the row's landing says what code does
  meanwhile (§5, the standing ruling).

**Verdict: GATE MET** (2026-12-21; round 1 NOT MET 3/6/2, resolved; confirm read MET 0/1/1, fixed).

*No questions remain.*

## Section ↔ task (plan-to-tasks, 2026-12-21; tag `fromchip-bench`; order by `seq`, medium priority)

| Plan § | Deliverable | Task | seq |
| ------ | ----------- | ---- | --- |
| §2 | Fourteen VO rows VO-J-200 to VO-J-213 | «#577» | 2 |
| §1 | BV-28 cog-start, BV-31 e7-followers | «#578» | 3 |
| §1 | BV-35 streamer, BV-38 capture-32 | «#592» | 4 |
| §1 | BV-32 hub | «#579» | 5 |
| §1 | BV-33 cordic-accuracy, BV-34 wait-release | «#580» | 6 |
| §1 | BV-29 async, BV-36 counter-rate, BV-37 rdpin-c | «#582» | 7 |
| §1 | BV-30 sync-io-clocks | «#583» | 8 |
| §3 | Whole-set audit, manifest, run sheet; hand-off (ends at the sitting) | «#584» | 9 |
| §4 | Analysis: BV-28, BV-31, BV-32, BV-33 | «#585» | 10 |
| §4 | Analysis: BV-29, BV-30, BV-36, BV-37 | «#586» | 11 |
| §4 | Analysis: BV-34, BV-35, BV-38 | «#587» | 12 |
| §4 | Re-run of voided arms staged (ends at the re-run sitting) | «#588» | 13 |
| §4 | Re-run analysis | «#589» | 14 |
| §5 | Registers landed | «#590» | 15 |
| §6, Blast radius | Reader documents | «#591» | 16 |

Ordering: §2 first (discovery before design: a row a held log answers leaves scope before any program is designed
for it); the six §1 tasks in any order among themselves (none uses another's output; «#592» was recreated for a
gist over 60 characters and placed at seq 4); §3 after every READY review; the analyses after the sitting, then the
re-run pair, then §5 and §6. Every task closes at a protection point, and the two staging tasks end where the bench
wait begins. Seven goal sections, no along-the-way section. Dispatch `arbiter-serial` (§ Sprint start); the six §1
tasks are `task-design`, the rest `task-standard`; none is two-phase (no task's shape is another's input). Estimates:
54 h 50 m (3,290 minutes) of change across the fifteen tasks; process time (rig reviews, second readers, the whole-set audit, gates
and records) runs inside each task's dispatches and is not in the estimates. «#574» (this plan) closes with this table.
