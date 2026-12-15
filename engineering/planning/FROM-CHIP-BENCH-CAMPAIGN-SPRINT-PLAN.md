# From-Chip bench campaign — sprint plan

**Opened:** 2026-12-01 · **Head:** ingestion (`active_element` `ingestion:from-chip-fixes`) · **Status:** Planning
Gate met 2026-12-01 (two audit rounds); started 2026-12-01 (§ Sprint start).
**Companion of:** `engineering/history/sprints/FROM-CHIP-FINDINGS-REGISTER-SPRINT-PLAN.md` (closed 2026-12-01;
Stephen, 2026-12-01: "yes #1 two plans").
**Inputs:** `engineering/analysis/2026-12-01-from-chip-study/bench-crosscheck.md` (which items still owe a run),
`part4-group1.md` … `part4-group5.md` (each hint's claim and proof route), the VO rows named below.

**Revision 2026-12-01 (cause 3 — a premise unmeasured: the bench folder was planned to hold `.bin` files, but
`hardware-verification/.gitignore:3` ignores `*.bin`, which the plan did not measure).** The bench folder holds no
`.bin`. The repository tracks the program sources only (resolved question 3), and the runner builds every
program named in a manifest from its source with `pnut-ts -d` on the bench Mac before it runs anything, recording
the compiler's version and each `.bin` size in `run-summary.md` (§3). Staging a program means its manifest line,
not a copied `.bin` (§3, §4). Reaches «#530», «#536», «#537» and «#541».

**Revision 2026-12-01 (cause 6 — an owner-initiated addition: the source header contract, Standing rulings).**
Every bench program's source carries the project's MIT licence block and a header an external reviewer can verify
from: its purpose with the internal register ids it answers or bears on (VO, E, G and F ids, each with its
versioned file), the instructions and modes under test, why the test was needed, what it looks for, and every
possible outcome with what each would mean. The rig review checks it (§2). Reaches every task that writes or
fixes a program: «#530» (applied to BV-00, BV-01 and BV-07 the same day), «#531» … «#535», «#537», «#541».

**Revision 2026-12-02 (cause 6 — an owner-initiated addition: the end sentinel is the very last output, Standing
rulings).** `=== END ===` is the very last thing any `debug()` in a program puts out, from any cog. Checked in the
pilot programs (one `debug()` record in `ln_out()`, `DEBUG_COGS = %0000_0001`, every engine cog stops itself before
`finish()`, which idles in an empty `repeat`): they already comply. Reaches «#544»–«#551» except the analyses
(written into each task and its rig-review list, and into «#549»'s staging check).

**Revision 2026-12-02 (cause 6 — an owner-initiated addition: both positive and negative legs in every arm,
Standing rulings).** "A control per arm" is replaced by a positive and a negative leg per arm
(`AUTHORITATIVE-SOURCES.md:171-173` already required both; the plan's wording did not). Checked in the pilot
programs: BV-01 (K4, K5 positive; K2, K3 negative) and BV-07 (K1, K3, K7 positive; K6 negative) comply, noted in
their rig reviews. Reaches «#544»–«#551» except the analyses (task text, rig-review lists, «#549»'s staging check);
the «#544» design agent was told while working.

**Revision 2026-12-07 (cause 6 — an owner-initiated addition: the bench now has several PropPlugs, Standing
rulings).** The runner no longer lets `pnut-term-ts` choose the device. `-p <serial>` is required. Before anything
is built, and again before every load, the runner lists the plugs with `pnut-term-ts -n`. It goes on only when
exactly one listed plug has that serial, no other plug's path or serial contains it, and every listed plug shows
its serial. Otherwise nothing is loaded. The terminal's own `-p` takes the first listed plug whose path or serial contains the text, case ignored
(PNut-Term-TS source, `UsbSerial.getDeviceInfoList` and the `options.plug` lookup), so a short or shared serial
could otherwise reach another board. Proven on a stub that lists several plugs (`runner-proof/RESULT.md`
§ PropPlug selection). Reaches «#549»'s hand-off (both groups' commands now carry `-p <serial>`), and «#550» and
«#551» (the re-run commands they hand back).

## Resolved questions

3. **How the programs reach the bench** — resolved 2026-12-01. Stephen: "Tracking anything, we track the source.
   It's the source that explains to reviewers who want to understand what we checked. The bins don't do anything,
   and the bins could produce different code with later releases of the compilers, so I'd say only the source."
   Decision: no `.bin` is tracked or staged. The runner compiles each manifest program from `tests/` with
   `pnut-ts -d` on the bench Mac (where the evidence-trust visits already compiled, `RUN-SHEET-VISIT-2.md:15`),
   all programs before the first run so a compile error costs no board time, and records `pnut-ts`'s version
   beside the terminal's, since a later compiler can produce different code from the same source.

2. **The bench host's OS** — resolved 2026-12-01. Stephen: "macOS". Decision: the runner is a `bash` script
   written for **bash 3.2 and BSD userland** (what macOS ships): no associative arrays, `mapfile` or other bash-4
   features; no GNU-only flags (`stat -c`, `date -d`, GNU `timeout`); the newest log found with `ls -t`; run as
   `bash run-bench.sh …` so the login shell (zsh) does not matter. The stub prototype (§3) runs it under
   `bash --posix` here as well as plain `bash`. The README states: macOS, bash 3.2 or later, `pnut-term-ts` on
   `PATH`, no network.

1. **The runner's form** — resolved 2026-12-01. Stephen: "Just pick whatever you think is easiest so we can run
   it." Decision: a script run from inside one self-contained campaign folder on his machine (the P2 and
   `pnut-term-ts` are not in the container, memory `reference_no_gui_in_container`), needing nothing beyond
   `pnut-term-ts`. The PropPlug is named on every run with `-p <serial>`, which the runner checks against the
   plug listing before the run and before every load (revised 2026-12-07; it first let the terminal auto-select
   the one connected device). Its language follows question 2 (bash 3.2, macOS). The rig facts the container cannot measure are recorded by
   the runner at the start of every run (the OS, and the terminal's version if it reports one) into
   `run-summary.md`. The exit codes it branches on are those `~/.claude/skills/p2-dev-cycle/SKILL.md` §4 documents
   (0, 124, 125, 3, 1, 2) and the `-n` liveness check. Its branch logic is proven here against a stub terminal (§3);
   the pilot (§4) proves the real board and terminal.

## Scope (Stephen, 2026-12-01)

- **In:** every bench-owed item: the 81 hints the cross-check left open, and the open VO rows VO-J-063 and
  VO-J-089 … VO-J-097 (answer **A**, "yes A"). Results are landed in this sprint, not a follow-on (answer **A**,
  "yes A").
- **Setup:** two groups. **Group A**, every test that needs no wire, runs unattended. Then Stephen fits bare-wire
  jumpers ("if it's just bare wires without resistors, we can do bare wires … make them a separate group … you've
  done everything unattended, then you make me switch the platform, and then we continue unattended till
  everything's done"). **Group B**, the jumper tests, runs unattended.
- **Unattended runner:** Stephen, 2026-12-01: "you should be able to script the bench running headless so that
  the script can sequence all of the tests without me having to do anything … We probably run a 3-test bench run
  just to prove it's working correctly, then we run the full group." This is the request §3 cites.
- **Out:** any edit under `deliverables/ai/P2/` (the YAML hold, 2026-11-10; results become F-entries for the held
  batch); resistors or parts beyond bare wire ("if it's just bare wires without resistors, we can do bare wires");
  pins outside the free set (his free-pin rulings below). External instruments are out by derivation, not by a
  ruling of his: no item needs one (Entry state), and his setup answer named only bare wires.

## Standing rulings (quoted, dated)

- **Free pins**, 2026-12-01: "pins 0 to 15 have nothing attached, so they are available for nearest neighbor use
  if needed"; with P32–P47 (2026-09-26). Memory `reference_bench_free_pins`.
- **Hints are not evidence**, 2026-11-25 and 2026-12-01 (`AUTHORITATIVE-SOURCES.md:492`, `:500`): a hint's
  numbers are never a prediction to confirm; each test states its own pre-registered outcomes.
- **Every bench need carries a ledger check by body** (`.claude/skills/sprint-plan/project-overlay.md`,
  2026-12-01); **accepting an EF flips its VO row in the same commit** (`VERIFICATION-OPPORTUNITIES.md` §
  Lifecycle, 2026-12-01).
- **YAML hold**, 2026-11-10.
- **Every run names its PropPlug**, Stephen 2026-12-07: "please ensure the scripts can accept a specific prop plug
  serial to run against. we are now in a multi-propplug environment and running against the wrong device will
  corrupt other testing in progress." The runner requires `-p <serial>` and loads only when the listing shows the
  serial selects that one plug. Governs §3, §4 and every hand-off command.
- **His execution context is not assumed** (`.claude/doctrine-overlay.md`, *At the bench, the run is his and everything around it is mine*; widened 2026-10-07): "package
  everything it needs into one self-contained folder; state where it runs … state the host requirements … and run
  it here the way he will run it, so the first error is mine and not his." Governs §3.
- **Two-cog race rigs must be structural**, 2026-07-13 (memory `reference_two_cog_race_rigs_structural`;
  `engineering/operations/lessons-learned/two-cog-race-rigs-must-be-structural.md`): hold the contended window
  open longer than the other cog's whole loop, identically in every arm; "a dual-tail rig MUST fail loudly when its
  negative control doesn't fail" (INCONCLUSIVE, never a pass). Governs BV-03 (g5 1) and BV-05.
- **Bracket every test with controls at both rails** (memory `feedback_hardware_verification_jumper_vs_external_policy`,
  facet 2): read known internal references and verify the rig at both rails before the real reading. Governs
  BV-12, BV-13 and BV-15.
- **Sources are tracked, and each explains itself**, Stephen 2026-12-01: "we carefully mark the source as carrying
  the same license we do for a Spin2 source, and we mark the purpose of the test it's certifying, including the
  internal numbers if the internal tracking document is versioned … which instructions we're testing, why, what
  elements we're looking for in the tests … What was our concern that we needed the test? What is it trying to
  show us? What are the possible outcomes? I think all of that needs to be kept with the source code so we
  understand what we're doing and that it can be verified by an external reviewer." Governs §2 and every program.
- **End-of-run marker**, Stephen 2026-11-09 (memory `reference_debug_session_end_mechanisms`): on terminal v1.1.1
  neither `debug("DEBUG_END_SESSION")` nor `debug(DEBUG_END_SESSION)` ended the session. Governs §3.
- **The end sentinel is the very last output**, Stephen 2026-12-02: "make sure the end sentinel is the very last
  anything put out in debug()". `=== END ===` is sent by the one reporting cog after every other cog has stopped or
  is kept silent by `DEBUG_COGS`, and nothing follows it from any cog (`finish()` idles in an empty `repeat`).
  Governs §2 and every program; the rig review checks it.
- **Every arm has a positive and a negative leg**, Stephen 2026-12-02: "you have to have both positive and negative
  legs in your tests (anytime we do a bench run test) so that you know the test is actually working and not giving
  you false results." The positive leg is a case where the effect is known present and the rig must see it; the
  negative leg, a case where it is known absent and the rig must report it absent. Either leg failing makes the arm
  `RIG FAIL` or `NO VERDICT`, never a reading (`AUTHORITATIVE-SOURCES.md:171-173`). Governs §2 and every program.
- **One bench sitting, after the whole set is certified**, Stephen 2026-12-02: "Once all the tests are written, then
  we can run on the bench, but I'm not going to run small batches. We're going to get them all written first and
  certified and audited, and then I'll run them on the hardware." No program goes to the bench before every
  program (BV-01 … BV-15) has its READY rig review and «#549»'s whole-set audit has passed; Groups A and B are
  one hand-off. The only later bench work is §4's re-run group, and only if §6 voids an arm. Governs §4 and
  «#544»–«#549».

## Entry state (measured 2026-12-01 at `811ea7bc`)

- Counters: `P2-EMPIRICAL-FINDINGS.md:21` next `EF-252`; `VERIFICATION-OPPORTUNITIES.md:11` next `VO-J-098`;
  `KNOWLEDGE-GAPS.md` next `G-053`; `P2KB-CORRECTION-FINDINGS.md` next `F-742`; `SOURCE-ERRATA.md` next `E-102`.
- Item classes (setup), from a read-only classification of the items' claims and proof routes, checked by the
  arbiter. **Unique items: 85** (81 hints + VO-J-063, -089, -090, -097): **C0 no pins 40** (36 hints + VO-J-063,
  -089, -090, -097), **C1 pins, no wires 41** (hints), **C2 bare-wire jumper 4** (hints), external 0, not
  answerable 0. Counting the six VO rows that duplicate a hint as well gives 91 (C0 41, C1 46). Six are unsure
  (§5).
- Duplicates: VO-J-091 = `pulse_mode_is_high_first`; -092 = `sinc_raw_mode_counter_9_bits`; -093 = the sawtooth
  row (g5 5); -094 = `getptr_with_a_block_wrap…`; -095 = `async_tx_busy_ends_three_clocks_early`; -096 =
  `pulse_transition_wypin_timing`.

## Sprint start — 2026-12-01

Stephen's go, 2026-12-01: *"Do a resume, and then go ahead and do the sprint start."*
- **Build number:** none. `BUILD_VERSION_LOCATION` is N/A for the ingestion head (`.claude/skill-conventions.md`,
  *Build version — PER-HEAD*; `HEAD-DISPATCH-DRAFT.md`, *INGESTION is the odd head*). This sprint tags nothing; its
  F-entries go to the held YAML batch v1.26.1 (§7), which is released under its own number.
- **Working tree** at `8559de89`: no tracked edits. Untracked:
  - the by-design inputs (`external-inputs/fmAgent-NO-COMMIT/` and the four `from-Chip/` items; Stephen's standing
    instruction is that they stay uncommitted, `external-inputs/from-Chip/README.md:28-29`);
  - two working records (`engineering/analysis/2026-11-13-agent-findings-triage/`,
    `engineering/analysis/2026-12-01-from-chip-study/`). The second holds this plan's inputs
    (`bench-crosscheck.md`, `part4-group1.md` … `part4-group5.md`); it is untracked by design as a working
    record (the from-Chip README, *How it was read*), not source the sprint builds on.

  Nothing needs committing before the sprint.
- **Tracking** (`tracking-readiness` entry check): **ready**. 0 completed tasks on the board, so nothing to archive;
  0 in progress, 0 paused. 5 pending tasks, none of this sprint's, each already dispositioned by Stephen: «#432» and
  «#431» suspended 2026-10-15; «#435», «#436» and «#437» held under the YAML hold. None folds in. Task shape over the
  5 (all created before the creation-time checks): gist ≤ 60 0/5, single tag 0/5, `attention:` 3/5, non-medium
  priority without a `priority:` line 5/5, dependencies 0, a backlog observation unchanged since the companion's
  start. Context 74 keys (quick-scan band, below the 75 audit line; no key obsolete by a §2 supersession rule, so
  nothing pruned). `MEMORY.md` 94 lines. Nothing swept, so no snapshot was owed.
- **Entry baseline** (ingestion head: the gate sweep, per the sprint-start overlay), taken at `8559de89` and
  re-taken at `7071bafa` (sprint-start's commit, `baseline-health` §5) with identical values:
  - digit-density CLEAN 76 (catches total numeral loss only, not partial);
  - row-artifacts CRIT 0 · WARN 10 · INFO 1;
  - register hygiene CLEAN on all four registers (`SOURCE-ERRATA.md`, `KNOWLEDGE-GAPS.md`,
    `P2KB-CORRECTION-FINDINGS.md`, `VERIFICATION-OPPORTUNITIES.md`);
  - errata summary CLEAN, block lines 8–145;
  - gate arming CLEAN;
  - kb-pending · 0 uncommitted under `deliverables/ai/P2/` · 100 open naming the KB (the companion's 94 plus its
    F-736 … F-741);
  - guide conformance PASS, 49 files (re-run: the blast-radius artifacts' last commit, `811ea7bc`, is the same
    date as the recorded run; no new findings).

  Clean, so no baseline task. These gates prove the registers parse and agree with themselves; no result about
  the chip is asserted by any of them. That is the bench's job (§4), on Stephen's macOS host.
- **Punch list re-read:** nothing committed to the corrections register, the document-production punch list or
  the PNut-TS punch list since the Planning Gate's pass (aspect 3), and the candidates buffer is unchanged since
  then; no item added.

## 1. VO-J-097 step 0 — read the CORDIC runs we hold

**Why.** VO-J-097 asks how many clocks after a CORDIC hand-off the result is available (E-099, G-052, F-740). EF-053
(`P2-EMPIRICAL-FINDINGS.md:704`), EF-117 (`:2045`) and EF-178 (`:2805`) (entry headings) time a `GETQX` after one `QMUL`.
**Target.** A written reading, in the campaign folder, of each run's instruction sequence (the test sources) and
the clocks the documents give for each instruction between the `QMUL` and the `GETQX` (instruction table
timings, cited). The two figures in question (E-099, `SOURCE-ERRATA.md:2849`): the prose's 55 clocks after the
hand-off (`silicon-doc-text.txt:184`, `:3315`) and the overlap demo's 52 (`:3445`, `:3466`). Verdict: SETTLES (one
figure follows from cited timings and the measured stalls alone), or DOES NOT SETTLE (name the unknown, e.g. where
inside `QMUL` the hand-off falls). The reading gets a fresh second read (§6's rule) before its verdict counts. On
SETTLES, VO-J-097's Status becomes `DONE → EF-053, EF-117, EF-178 (reading: <path>)`, which names the entries as
§8 requires and creates no new EF, and BV-03 drops its CORDIC arm; on DOES NOT, BV-03 carries the arm.
**Verify.** *Normal:* every clock in the sum carries a citation, and the second read agrees. *Edge:* the runs
bound the latency without pinning it (e.g. 52–56): DOES NOT SETTLE, and the arm is designed to close the
remaining range. *Error:* a timing assumed rather than cited is an inference and makes the verdict DOES NOT SETTLE.

## 2. The bench programs

**Why.** One program per rig family, each with lettered arms, as the evidence-trust campaign ran (Visit 1: ten
programs). Every program: pins only from P0–P15 and P32–P47, named in a CON; a known-good clock line (the
campaign's `_clkfreq`); every program except the BV-00 control sends every terminal path through one `finish()`
that prints the program's verdict lines and then `=== END ===` as its last line, the very last debug output from
any cog (Standing rulings, 2026-12-02). This reuses the `finish()` shape
of `campaigns/2026-10-p2kb-close-out/tests/test-vo-s304-pwm-x-zero-fields.spin2:265-272` **without its
`debug("DEBUG_END_SESSION")` line and comment**: the runner keys on the `=== END ===` text, since no
`DEBUG_END_SESSION` form ended a session on terminal v1.1.1 (Standing rulings);
pre-registered outcomes and a positive and a negative leg per arm (Standing rulings, 2026-12-02) written into the
source before the run; compiled clean with
`pnut-ts -d`. **The source explains itself** (Standing rulings, 2026-12-01): the project's MIT licence block, and a
header with a WHY THIS TEST EXISTS block (the instructions and modes under test, and the concern that needed the
test), a REGISTERS block (each VO, E, G and F id it answers or bears on, with its versioned file), the elements it
looks for, and a POSSIBLE OUTCOMES block (every verdict, INCONCLUSIVE and NO VERDICT included, with what each would
mean, and any fault combination no control excludes). BV-01 and BV-07 are the reference form.
**DEBUG budget.** Each program's compile-time `DEBUG data` stays at or under the size proven to load
(memory `reference_debug_data_size_silent_load`, ≤ 5.8 KB), with text held in hub and printed through one
`debug()` record (that memory's method, as `test-vo-s304`'s `ln_*` helpers do). A program over budget splits into
`-a`/`-b` programs along arm boundaries, each a manifest line of its own; the split updates §2's table in the same
edit.

| Program | Group | Pins | Arms (hint row, or VO row) |
|---|---|---|---|
| BV-00 control | pilot | none | never prints its end marker; must return 124 |
| BV-01 getbrk-ct | A, pilot | none | VO-J-089 |
| BV-02 cog-core | A | none | VO-J-090; g4 2 altr; g3 12 waitxxx-setq; g3 13 waitint; g2 11 interrupt-xbyte; g3 11 cog-0 residue (C0, serial `-d` RAM load only, §5); g4 21 setse-restart; g4 12 ptr-wrap; g4 13 setq2-rdbyte; g4 8 ct-beyond-2^31. Hang limit 120 s (arm K waits two low-CT wraps; an engine fault in the second wrap runs to about 90 s, rig review round 1) |
| BV-02-b lut-end | A | none (hang limit 10 s) | g4 9 lut-end — **split from BV-02** (2026-12-02): running past LUT $3FF may enter hub execution and disturb hub RAM or cog 0; a lost end-of-report line voids every line of its run (LOG TAIL LOST), so alone it can cost only this arm |
| BV-03 cogs-locks-cordic | A | none (hang limit 30 s) | g5 1 locktry-race; g5 13 coginit-picks; g5 14 coginit-D-WC; g5 15 cogid-n/locknew-full; g5 16 lockrel-WC; g2 5 cordic-in-flight-restart; g2 6 hubexec-start; VO-J-097 — **carried**: §1 DOES NOT SETTLE (2026-12-01, `CF/cordic-step0-reading.md` + `-second-read.md`); the arm sweeps the `GETQX` start N clocks after the `QMUL`'s end, N covering at least 50..60, and finds the smallest N at which `GETQX` takes 2 (the reading's open range is 56..58 in that frame) |
| BV-04 hub-fifo | A | none | VO-J-094 (= g4 3); g4 4 rdfast-unaligned; g4 15 getptr-hub-code; g2 10 rfxxxx-hub; g2 18 wfxxxx-hub; g5 18 rfbyte-after-wrfast; g3 24 hubset-timing; g1 hub_fifo single-RDLONG; g2 2 unaligned-block-read; g2 1 ret-slow-into-hub; g4 23 self-modifying-hub; g4 25 setq2-wrlong-lut-events — **split into three programs** (2026-12-02), each with its own hang limit and review: **BV-04a** `test-bv-04a-hub-fifo.spin2`, the FIFO from cog execution (VO-J-094, g4 4, g3 24 remainder, g1 hub_fifo, g2 2, g4 25, g5 18; hang limit 30 s); **BV-04b** `test-bv-04b-hub-exec.spin2`, hub execution with no barred instruction run from hub RAM (g4 15 GETPTR part, g2 1, g4 23; hang limit 30 s); **BV-04c** `test-bv-04c-hub-fifo-ops.spin2`, the instructions SD:353-358 bar in hub execution, run from hub RAM inside a containment design and ordered by risk (g2 10, the RDFAST part of g4 15, g2 18; hang limit 30 s), so a runaway there costs only that program |
| BV-05 multi-cog-hub | A | none | VO-J-063; g4 17 block-write-visibility; g4 18 two-cogs-one-long; g4 19 block-read-mid-write — one program, `test-bv-05-multi-cog-hub.spin2` (hang limit 180 s). The two cogs are locked to one CT target and swept clock by clock over every phase and seven cog pairs. VO-J-063 has two arms: A, unloaded, with a two-WRLONG reference whose spacing is measured (a split landing on adjacent clocks is unobservable by any read form, stated before the run), and A2 (added 2026-12-02), with the writer's or the reader's own FIFO loaded so the two parts can be pushed a turn apart |
| BV-06 streamer-events | A | none | g1 streamer_idle_xzero_xcont_start; g1 setxfrq_takes_effect_mid_command; g1 pollxmt_keeps_next_clock_event; g3 21 streamer_xstop_of_a_running_command_raises — one program, `test-bv-06-streamer-events.spin2` (hang limit 30 s). Its arms are S (idle start), P (idle phase), F (SETXFRQ mid-command), X (POLLXMT, JXMT and POLLXRO across the event), and Z1-Z3 (XSTOP, XINIT over a buffered command, rates above $8000_0000). Every reading that decides from dt that two times are equal or a difference is zero carries a twin, which must step exactly 1, and a release twin, which must step exactly 0, on its own row (added 2026-12-02, rig review rounds 5-6). A loss is named only across a KEPT-to-CONSUMED straddle |
| BV-07 pulse-order | A, pilot | P4, P5 | VO-J-091 (= g2 19) |
| BV-08 output-mode-timing | A | P4–P7 | VO-J-096 (= g1 pulse_transition); VO-J-093 (= g5 5); g2 20 nco-registered; g2 21 in-leads-pin; g5 6 nco-wxpin-running; g5 11 wxpin-new-period; g3 19 nco-z-kept; g5 20 p_transition-rdpin — one program, `test-bv-08-output-mode-timing.spin2` (hang limit 60 s), with arms K (capture controls), W, N, I, G (T, P and N), Z, P and S. G P's pulse length is printed only, because no source gives its clock count (rig review round 2). Ready after rig review round 3 (2026-12-05) |
| BV-09 smart-pin-writes | A | P8–P11 | g2 22 rdpin-output-modes; g5 3 wrpin-same-mode; g5 25 wrpin-D0; g3 18 off-pin-drops-x/y; g3 25 ack-3-clocks — one program, `test-bv-09-smart-pin-writes.spin2` (hang limit 60 s), with arms K, A, B, C, D and E. g2 22 is decided for NCO only: its + leg is a ruled instrument leg in repository mode, on the same read sequence. PWM sawtooth and pulse are printed sub-readings, because no source states Z in those modes. g3 18's not-in-force readings need WRPIN A's own condition rows. Ready after rig review round 3 (2026-12-05) |
| BV-10 counters | A | P12–P15 | g2 4 level-counter-first-clock; g2 14 timeout-x0; g2 24 counter-start-report; g5 4 counters-keep-y; g4 14 rdpin-addpins (P32, P33) — one program, `test-bv-10-counters.spin2` (hang limit 30 s), with arms CAP, L, C1-C3, T, K and R. Ready after rig review round 3 (2026-12-05) |
| BV-11 async-serial | A | P4, P5 | VO-J-095 (= g3 3); g3 6 rdpin-shifter; g3 16 one-word-buffer; g3 17 rx-overrun (RX reads the TX pad by relative selection) — one program, `test-bv-11-async-serial.spin2` (hang limit 30 s), with arms B, U and V. g3 6 is arm Z, a printed sub-reading with no verdict, because no source states Z in async-TX mode. V reads only when the U rows show P4's pad high before the first start bit and after the last stop, with their capture controls tested first. Ready after rig review round 4 (2026-12-05) |
| BV-12 adc-internal | A | P32–P39; the spread arm P0–P15 and P32–P47 | VO-J-092 (= g1 sinc_raw); g1 adc_per_pin_spread (P0–P15, P32–P47); g1 counter_starts_at_dir; g1 sinc3_integrators; g5 9 sinc-first-window; g5 26 rdpin-wc-sinc — one program, `test-bv-12-adc-internal.spin2` (hang limit 30 s), with arms Y, CAP-T, F, L, CAP-S, D, S, SP and C. counter_starts_at_dir is decided in SINC2 filtering at 64 clocks only. g5 26 is arm C, a printed sub-reading with no verdict, because no source states C in these modes. SP brackets every pin at its own group's GIO and VIO. VO-X-002 (pin spread against an external reference) cannot be answered on this rig: it needs a calibrated reference independent of the supply groups, which no wire supplies; Stephen is told before staging (§5). The spread hint's offset-versus-gain nulls need a DAC jumper and move to BV-15. Ready after rig review round 2 (2026-12-05) |
| BV-13 pad-and-dac-no-wire | A | P40–P47 | g1 pad_input_thresholds; g1 pad_input_delays; g5 8 p_sync_io; g2 23 own-pin-readback; g1 other_output; g3 20 dac-mode-in; g3 23 streamer-dac-handover — one program, `test-bv-13-pad-and-dac-no-wire.spin2` (hang limit 30 s), with arms CAP, T (TS, TD), Y, R, S, O (O1, O2), D (D1, D2) and H (H1-H3). pad_input_thresholds is answered for the Adj input family only: the partner pin's ADJ input reads a pin's DAC-driven pad (HM:745). The Pin-input thresholds and the pin-to-pin comparator need a wire and move to BV-15 (§5). The noise bit against GETRND cannot be answered: no source maps GETRND bits to pins. Ready after rig review round 4 (2026-12-05) |
| BV-14 streamer-pins | A | P0–P7 capture | g2 25 first-sample-after-xinit; g3 22 capture-latency/getptr; g1 scope_capture_modes; g4 22 count-0-xfi/wrong-mode; g2 16 goertzel-first-term — one program, `test-bv-14-streamer-pins.spin2` (hang limit 30 s), with arms K (capture control), F (F-IN, F-OUT), L, W (W-Z, W1, W2), S (S-L, S-H) and G, in two engine images (A: K, F, L, W; B: S, G) because one image does not fit a cog. Every settle wait is measured on its own path, read where the expected level has changed, or bounded with its window named in the outcome (W-Z's NO-XFI is "within about 2,000 clocks"). GETPTR and the wrong-mode commands' XFI are printed sub-readings. scope_capture_modes and goertzel_sinc2_integrates_from_first_term are C1 with no wire (§5). Ready after rig review round 3 (2026-12-05) |
| BV-15 pad-analog-jumpered | B | one bare wire P0–P2; pins P0–P3 | g1 adc_step_response_and_overdrive; g1 dac_modes_resistance_and_full_scale; g1 dac_pin_own_adc; g1 adc_input_resistance. Loads are on-chip pulls and drive modes at the far end of a bare wire, stated as nominal. adc_input_resistance replaces the hint's "two known series resistances" (excluded: no resistors) with on-chip loads. *Revised 2026-12-06 («#548»):* the known loads are P0's own 150 kΩ and 15 kΩ drives (nominal), because the DAC modes' 990 / 600 / 124 / 75 Ω could not resolve an ADC input of hundreds of kΩ, so its result is stated against those nominal values. The wire list is fixed in the program's header and printed by the runner (§3). *Added 2026-12-05 («#547»):* g1 pad_input_thresholds' Pin-input family and the pin-to-pin comparator, moved from BV-13 because a pin's Pin input reads its own pad at a swept voltage, which only another pin's DAC through a wire can supply; g1 adc_per_pin_spread's offset-versus-gain nulls, moved from BV-12 because they need a DAC driving the ADC pin through a jumper. One program, `test-bv-15-pad-analog-jumpered.spin2` (hang limit 30 s), with a wire check (through rows and pull-only rows, at both ends of every arm; a missing wire makes the arm INCONCLUSIVE). *Ruled 2026-12-06:* the check also runs before any arm as the suite gate. No arm runs after a check that does not read FOUND, and the program prints "WIRE GATE: PASSED" or "WIRE GATE: FAILED" (§3, wire gate). The arms are SN (nulls against gain), DR/DF (DAC source resistance and full scale), DO (what a DAC pin's own ADC samples), AR (the load an ADC input adds), TH (PS Pin Schmitt, PD Pin > D, PC the pin-to-pin comparator) and ST (overdrive return at 10x and 100x, classed on density windows against a named window W = 512 clocks + 28, with visibility rows for each step direction). Every value is a fraction of the group's own GIO .. VIO span, a DAC code, or ohms against a nominal on-chip drive. Both §5 items are C2 (§5). Absolute volts and ohms are not answerable on this rig (no calibrated reference or resistor); VO-X-002 stays open. Ready after rig review round 6 (2026-12-06); the suite gate was added and reviewed READY at round 7 (2026-12-06) |

Group A totals: 36 C0 hints + 41 C1 hints + 10 VO rows (6 of them duplicates of hints). Group B: 6 (the 4 planned and the 2 moved in on 2026-12-05).
**Pad observations use a neighbour.** A pin in a smart mode drives its IN with its smart-pin flag; only in
non-smart-pin modes does *"the resultant 'A' … drive the IN signal"* (`silicon-doc-text.txt:3767`). So the pad of a
pin under test is read by a neighbour pin in no smart mode, selecting it by relative offset (`:3731-3755`), and
captured by the streamer where clock timing matters (the EF-095, EF-225 method). An "own-pin INA" read stands only
for a pin in no smart mode.
**Partly-answered items** (17, `bench-crosscheck.md`) test only their unmeasured remainder.
**Rig review.** Each program is read by a fresh read-only reader to READY before staging (the campaign
convention, `RUN-SHEET-VISIT-2.md:9`): pins inside the free set, outcomes pre-registered, a positive and a negative leg per arm, one
end path, no shared state with another program, DEBUG data within budget; two-cog arms (BV-03 g5 1, BV-05)
structural, with a negative control that makes the arm INCONCLUSIVE when it does not fire; analog arms (BV-12,
BV-13, BV-15) bracketed by internal references at both rails (Standing rulings); the header contract above
present, each part with its line. Added from the BV-02 and BV-03 rounds (2026-12-02), and written into every
design and review brief for «#545»–«#548»: **no leg or control may be the effect its arm measures** or make a
pre-registered outcome unreachable (a disputed behaviour is a measured sub-reading, never a gate; BV-02 case 5,
BV-03 C mode 4); **no outcome class may carry a hint's value, even as its name** (BV-03 D `WRITTEN-15`);
**failure-path cleanup touches only what the rig recorded** (no blanket LOCKRET or COGSTOP: no document says
LOCKRET of an unallocated lock is harmless, and a `-d` build holds lock 15 for the debugger, EF-218); **every
claim in a brief or header about what a document does not say is checked against the silicon doc and the CSV
before it is written**; sources are **ASCII-only** with header lines of at most 118 columns.
Added from the BV-05 and BV-06 rounds (2026-12-02):
- **Every count or flag covers every run it is claimed for.** A value from run 1, or from part of a sweep, never stands for all of them. Each design report carries a multi-run coverage table.
- **A loss or absence is named only with its proof.** That means a D2 showing the condition arose, or a straddle across the event.
- **Every dt reading that decides an equality or a zero carries two controls on its own row** (same command, rate, prior, gap and path):
  - a *twin*, with the WAITX before the command one clock longer, which must step exactly 1;
  - a *release twin*, with WAITX #1 between the command and the wait's entry, which must step exactly 0.

  Otherwise the reading is INCONCLUSIVE. Equalities known by construction are exempt, each with its source. A resolution measured on another command, rate, path or gap never stands in.
- **The arbiter classes each finding by its effect, not the reviewer's severity.** A gate resting on a behaviour no source states is MAJOR, and "state the assumption" is never its fix.
- **When a defect class recurs after a sweep, its fix becomes a construction rule like the twins above,** not a further search.

Added from the BV-08 to BV-11 rounds (2026-12-05). Two defect classes recurred in all four programs.

The first class was a gate resting on smart-pin behaviour that no source states:
- a smart output's idle level (BV-11 M1);
- the effect frame of WRPIN, WXPIN or WYPIN against DRVH (BV-08 M6);
- a pad lag taken as the clock of an add (BV-08 M4);
- whether Z advances in reset, single and paired DRVH delay, and what WRPIN #0 leaves (BV-09 M2, M4, M5).

The second was a control that fails by construction on a good chip (BV-10 M1). Two construction rules follow, and each design report carries both:
- **A gate basis table.** Every + leg, - leg, control and D2 gate is listed with what it rests on: a source line (SD, CSV, HM or EF), or a row of this program that measures it on its own path, with twin and release steps where it is a dt. A gate with no entry is a printed sub-reading, never a gate. No timing, level or latency of a smart pin is borrowed from a plain pin, from another mode, or from another instruction.
- **A good-chip value table.** For every gate, the value it expects on a chip that behaves as its sources say is worked out row by row, so a gate that cannot pass by construction is found before review.
- **A borrowed measurement brings its controls.** A gate or leg may read another row's result only if that row measures the same path, and then that row's capture controls join the arm's control. They are tested before the gate, so a failed capture reads NO VERDICT, never INCONCLUSIVE. The gate basis table names them in the same row as the gate (BV-11 round 3, M1).
- **A read after a wait proves the event landed only when it expects a changed level.** A gate expecting a level different from the one before the event shows, by passing, that the event had landed by that wait, and fails closed otherwise. A gate expecting the old level (a hold, an absence, a level after the event ends) proves nothing about lag, however many waits agree; it needs a same-path proof that the event can be seen within the window, and its name says the window ("no XFI within N clocks", never "never"). No accepted entry bounds a lag outside its own mode, rate and count (BV-14 round 2, M1).

**Verify.** *Normal:* every hint and VO row above maps to an arm of exactly one program (except VO-J-097 when §1
SETTLES: it then closes on existing EFs and is in no program); each program compiles
clean and its `.bin` size and `DEBUG data` size are recorded. *Edge:* an unsure item (§5) whose design needs a wire moves to BV-15 and is
reported to Stephen before staging. *Error:* a pin outside the free set; an arm without a control; a hint's number
used as a prediction.

## 3. The headless runner (Stephen's request, 2026-12-01)

**Starting point.** `pnut-term-ts --headless -r <bin> --end-marker <text> --timeout <s>` and its exit codes
(`~/.claude/skills/p2-dev-cycle/SKILL.md` §3–§4: 0 end marker hit, 124 timed out, 125 finished but drain timed out,
3 download failed, 1 port or device error, 2 bad command line, the table at :278-285; `-n` the liveness check;
the log is the newest-mtime file in the log directory, :128-131). No runner exists; the evidence-trust visits were run by hand from run sheets.
**Target.** One self-contained folder, `campaigns/2026-12-from-chip-bench/bench/` (under
`engineering/ingestion/external-sources/hardware-verification/`), holding the manifests
(`manifest-pilot.txt`, `manifest-group-a.txt`, `manifest-group-b.txt`, `manifest-rerun-b.txt`,
`manifest-rerun-a.txt`: one line per program, `<source> <timeout-s> <expect>`, the source a `.spin2` in the
campaign's `tests/`), no `.bin` (resolved question 3: the runner builds each with `pnut-ts -d` into a git-ignored
build folder before the first run, stops before any load if one fails to compile, and records the compiler's
version and each `.bin` size in `run-summary.md`), the runner (`run-bench.sh`, bash 3.2 and BSD tools, resolved question
2), and a `README` stating
where to run it (inside that folder), what it needs (`pnut-term-ts` and `pnut-ts` on `PATH`, no network), and the one command per
group. For each line the runner calls the terminal with `--end-marker "=== END ==="` and the line's timeout, then
**reads the log itself** for `=== END ===` (so a terminal that does not honour the marker costs time, not
results), records exit code, log path and END-found in `run-summary.md`, and:
- END found (exit 0, or 124 with END in the log): next line, noting which;
- exit 0 with no END in the log: record "terminal ended without END" as a failure, next line;
- expected no-END (BV-00): next line; BV-00 printing END is recorded as a failure (the control did not hold);
- 125: record "log may be truncated", next line;
- 1 (port or device error) or 2 (bad command line, nothing ran): record which, stop; neither is a chip result;
- 3: retry once; a second 3 runs `-n`: answers → record "download failed", next line; no answer → wedge (below);
- 124 without END: run `-n`; answers → record "hung", next line; no answer → run `-n` once more; still none →
  wedge: stop, write "replug needed, stopped at line <n>", and resume from line <n> on the next start (`--from`).
At its start it records the OS and, if the terminal reports one, its version. At the end of Group A it prints the
Group B wire list (from BV-15's header, copied into `manifest-group-b.txt`'s header) and exits. At the end of Group
B it prints "leave the wires fitted until the Group B results are read" and exits; the wires come off only when
§6 has no Group B re-run left (§4). *Wire gate (Stephen, 2026-12-06: "once the wire is placed, the entire suite
should be gated on whether or not the wire continuity checks out"):* in a manifest with a wire list, an END program
whose log has no "WIRE GATE: PASSED" line stops the run there ("STOP: wire gate not passed", resume with `--from`),
so nothing more runs on a missing or open wire.
*PropPlug (Stephen, 2026-12-07, Standing rulings):* every run names its plug, `-p <serial>`, and the runner refuses
to start without it. Before the build and again before every load (a retry included) it lists the plugs with
`pnut-term-ts -n` and goes on only when exactly one listed plug has that serial (case ignored), no other listed
plug's path or serial contains it, and every listed plug shows its serial. That is the condition under which the
terminal's first-match `-p` can select only this plug. Terminal v1.1.2 lists each plug as its path alone
(`USB #1 [/dev/tty.usbserial-P9whu7bn]`, its real output in earlier sessions), and macOS ends an FTDI plug's path
with its serial, so the serial is read from there; the `<path>,<serial>` form of newer PNut-Term-TS source is read
too. A failed check before the build loads nothing (exit 2); a failed check before a load stops the run
at that line with a resume hint. The `-n` liveness check after a failed or hung load asks whether *this* plug is
still listed: another plug answering does not count. Every printed command (resume, the Group B command at the
end of Group A, replug) carries the same `-p`.
**If the pilot shows a hung program is not replaced by the next load** (BV-01 fails to load after BV-00): the
"hung, next line" branch is replaced by the wedge path for every timeout without END (the run stops for a replug
and resumes from the next line), and the full-run manifests carry no intentional-hang line.
**Prototype, here, before hand-off** (the execution-context ruling): a stub `pnut-term-ts` in the scratchpad that
returns each code on demand, writes a log with or without `=== END ===`, and answers or refuses `-n`; the runner
is run against a stub manifest that exercises every branch above and a stop-and-resume.
**Verify.** *Normal:* every branch is exercised against the stub, and `run-summary.md` is right for each. *Edge:*
resume after a stop runs each remaining line once and no completed line twice. *Error:* a missing log file is
recorded as a failure, never a pass; a stub `-n` that refuses twice stops the run.

## 4. Pilot, then Group A, then Group B

- **Pilot:** BV-00, then BV-01, then BV-07, through the runner. Pass: BV-00 times out without END and the runner
  moves on; BV-01, loaded straight after the hung BV-00, completes with END (this is the measurement that a RAM
  load recovers a running program); BV-07 completes with END; `run-summary.md` lists all three, and records
  whether the terminal honoured `--end-marker` (exit 0) or the runner found END after a timeout (124). The second
  case is not a failure, but it sets every later timeout to the hang limit, so the full run's length is restated
  before Group A. A pilot failure is fixed and the pilot re-run before Group A.
- **Group A:** BV-01 … BV-14 in one unattended run (BV-01 and BV-07 again, so the pilot's results are confirmed
  in the full run).
- **Switch:** Stephen fits the bare wires the runner printed.
- **Group B:** BV-15, unattended.
- **Re-runs** (only if §6 voids an arm): with the wires still fitted, `manifest-rerun-b.txt` re-runs any fixed
  Group B program. Then Stephen removes the wires (the analysis hand-back says so), and `manifest-rerun-a.txt`
  re-runs any fixed Group A program.
Run sheet per group in the campaign folder, in `RUN-SHEET-VISIT-2.md`'s form (pins in use, `.bin` sizes as compiled here with the same `pnut-ts` version, hang
limits, end marker).
**Verify.** *Normal:* each group's `run-summary.md` lists every manifest line with its exit code, log path, END
found, and the run's OS and terminal-version lines. *Edge:* a stop-and-resume run lists each line once. *Error:* a group
started with a pilot failure unfixed; Group B started before the wires are fitted (the runner prints the wiring
and waits for its own restart with the Group B manifest); Group B run with the wire missing or open (the program
prints "WIRE GATE: FAILED" and runs no further arm, and the runner stops at that line).

## 5. Unsure items, settled in design

Six items are unsure (the classification, 2026-12-01): pad_input_thresholds (C1 or C2: whether a pin's own DAC
can drive its own pad while a neighbour reads it), adc_step_response_and_overdrive and
dac_modes_resistance_and_full_scale (C2, possibly C1), streamer_scope_capture_modes (pin-fed or not),
goertzel_sinc2_integrates_from_first_term (C0 or C1, by its input source), cog_0_does_not_start_clean (C0; the
residue may depend on the load path). adc_input_resistance was settled at planning (BV-15, on-chip DAC sources,
nominal). Each is
designed in its program; one that turns out to need a wire moves to BV-15, and one that cannot be answered on this
rig is reported to Stephen with the reason before staging.
*Settled 2026-12-02 («#544»):* **cog_0_does_not_start_clean — C0, in BV-02 arm F, for one load path only:** a
serial RAM load of a `pnut-ts -d` image, read at main's first instruction (BV-02 header, arm F). The reading
cannot separate the boot ROM's, the interpreter's and the debugger's start-up, and does not speak for a flash
boot or a non-DEBUG image; the runner loads `-d` images to RAM only, so those paths are not answerable in this
campaign. «#549» files them as one VO row (with the others, from VO-J-098, ledger check by body) so the gap is
held in the register, not in a hand-off note.
*Settled 2026-12-05 («#547»):* **pad_input_thresholds — C1 for the Adj input family, in BV-13 arm T:** the partner
pin's ADJ input reads a pin's DAC-driven pad (HM:745; DS:1102, :1105, :1122; DIR enables the DAC, HM:897), while
relative A selection cannot see a threshold (it routes the neighbour's read state, SD:3737, and a DAC pin reads
its ADC, EF-071). The Pin-input family and the pin-to-pin comparator need a wire and move to BV-15 (§2 updated in
this edit). **streamer_scope_capture_modes — C1, no wire, in BV-14 arm S:** the scope pipe takes the low bytes of
RDPIN values from a four-pin block (SD:4553, :4561) and "is generic in function" (SD:4574), so long repositories
(SD:3914) with outputs disabled (SD:3796) feed it chosen bytes; the ADC-pin requirement of the scope capture modes
(SD:1541) is the documented part and is not run. **goertzel_sinc2_integrates_from_first_term — C1, one driven plain
pin, in BV-14 arm G:** P3's IN is its pad (SD:3767, SD:1563); C0 cannot separate the models, since with no pin
every term is 0. Not answerable on this rig, reported to Stephen with the reason before staging: VO-X-002 (BV-12;
needs a calibrated reference independent of the supply groups). adc_step_response_and_overdrive and
dac_modes_resistance_and_full_scale stay in BV-15 («#548»).
*Settled 2026-12-06 («#548»):* **adc_step_response_and_overdrive — C2, in BV-15 arm ST:** an ADC pin at 10x or 100x
cannot hold an in-range level on its own pad (its own DAC mode takes its ADC to 1x, DS:1116-1119), so another pin's
DAC through the wire supplies the overdrive and the return. **dac_modes_resistance_and_full_scale — C2, in BV-15 arm
DR/DF:** a source resistance is read from the change a known load on the DAC's pad makes, and reading full scale with
the DAC pin's own ADC would rest on dac_pin_own_adc (arm DO); P2's drive and ADC through the wire give both. Not
answerable on this rig, reported to Stephen before staging: absolute volts and ohms (every BV-15 value is a fraction
of the group's GIO .. VIO span, a DAC code, or ohms against a nominal on-chip drive).
**Verify.** *Normal:* each of the six has a final class written into its program's header comment and the rig
review. *Edge:* a move to BV-15 updates §2's table in the same edit. *Error:* an unsure item staged with its class
still unsure.

## 6. Results analysed, second-read, and accepted

Per program: an analysis of its log against its pre-registered outcomes, then a fresh second reader (the
evidence-trust convention, `analysis/2026-11-13-evidence-trust-v2-results/*-second-read.md`). Accepted results
become EF entries from `EF-252`, in the ledger's form, each citing its VO row and hint. A rig defect voids its arm
(no EF) and the arm is re-run in a re-run group.
**Verify.** *Normal:* every arm has a verdict against its pre-registered outcomes and a second-read file. *Edge:*
a result matching no pre-registered outcome is recorded as such, not fitted. *Error:* an EF written from a first
read alone; a hint's number cited as agreement.

**Disposition rules** (the arbiter's, learned in the BV-15 review rounds, «#548», `d697748f`). Every number a
disposition prescribes carries its derivation. A sentinel or pre-fill is never a legitimate value of the signal it
guards. A disposition that moves an outcome from NO VERDICT to INCONCLUSIVE names the same-path leg that keeps rig
faults out. A disposition that adds a leg checks it against every class it gates: would a chip with the effect pass it?

## 7. Registers landed

- VO: each new program row from `VO-J-098`, filed before its run with the ledger check (overlay rule); each row
  flipped to `DONE → EF-NNN` in the commit that accepts its EF.
- G-050, G-051, G-052 answered or narrowed; E-096, E-097, E-099 get their bench secondary.
- F-entries: F-736, F-737, F-738, F-740 updated with the proven half; a new F for each served line a result
  contradicts or settles, each with its class search; all in batch v1.26.1.
- `bench-crosscheck.md`, the from-Chip README and the study tally record the outcome.
**Verify.** *Normal:* `audit-register-hygiene.py --quiet` CLEAN on all four registers, including §8's check;
`audit-errata-summary-lines.py` CLEAN; `audit-kb-pending.py --session` open count changes by the F-entries filed.
*Edge:* a partly-answered row stays open and names its EF. *Error:* an EF accepted in a commit that leaves its VO
row unflipped (§8 fails it).

## 8. A hygiene-gate check: an EF or XF that names a VO row the row does not name back fails (Stephen, 2026-12-01: "agreed")

**Why.** §7 flips many VO rows, and the flip is a written rule (`VERIFICATION-OPPORTUNITIES.md` § Lifecycle).
VO-J-080 … -085 drifted for 18 days under the same written rule.
**Starting point.** `engineering/tools/validation/audit-register-hygiene.py` reads the VO register's counters and
ids (`VERIFICATION-OPPORTUNITIES.md:14-17`); it does not read the EF or XF ledger. It is invoked as `--quiet
<register>`.
**Target.** A new check in that tool, run when the register given is the VO register: it reads
`P2-EMPIRICAL-FINDINGS.md` and `EXTERNAL-HARDWARE-FINDINGS.md` from the register's own folder, and for every `###
EF-NNN` or `### XF-NNN` entry that names a `VO-J-`, `VO-X-` or `VO-P-` id **anywhere in its body**, the named row's
Status must **name that entry** (as `DONE → EF-NNN`, or, for a partial or context-only citation, by naming it).
"Contains DONE" alone is not enough: a row with one arm DONE would mask a later unflipped entry (round-1 audit,
finding 3). Fails otherwise, naming the entry and the row. The tool's self-tests, docstring and
`--negative-control` gain the case.
**Design measured at planning (2026-12-01).**
- Counting only VO ids in an entry's `*How proven:*` line: 21 citations, 0 failures. But it **misses the very
  drift this exists for**: EF-219 … EF-235 name VO-J-080 … -085 outside `How proven` (e.g.
  `P2-EMPIRICAL-FINDINGS.md:3356`, a search record).
- Any mention, "contains DONE or names the entry": 40 cited rows; one fails, VO-P-001 (XF-001, XF-016).
- Any mention, "names the entry" (the rule chosen): 61 entry-row pairs; 11 fail, over 8 rows: EF-065 → VO-J-007;
  EF-070 → VO-J-012, VO-J-014; EF-077 → VO-J-015; EF-102 → VO-J-032; EF-123 → VO-J-056; XF-002, XF-003, XF-014 →
  VO-J-005; XF-001, XF-016 → VO-P-001.
**First step: triage those 11 pairs, before the check is armed.** Each is read: an entry that answers the row is
added to the row's `DONE →` list; an entry that only mentions the row is named in the row's Status as context
(e.g. `context: XF-002`). Each decision is recorded in the commit message. Then the check is armed.
**Verify.** *Normal:* CLEAN on the tree after the triage. *Edge:* VO-P-002 (open, names EF-095, EF-105) passes.
*Error (control):* in a scratch copy, revert VO-J-085's Status to PLANNED; the check must fail naming EF-235 and
VO-J-085. The same control is run through `--negative-control`.

## Documentation Blast Radius

2026-12-01 — `python3 engineering/tools/validation/audit-guide-conformance.py --inventory`: **PASS — guide layer
conformant across 49 file(s).** Artifacts:
- the results: the ledger, `EF-INDEX.md`, the campaign's `README.md` and `RESULTS.md`, the hardware-verification
  `README.md` (its campaign list) and `test-specs/` (if a spec is filed there);
- the registers: the VO register (rows and § Lifecycle), `KNOWLEDGE-GAPS.md`, `SOURCE-ERRATA.md`,
  `P2KB-CORRECTION-FINDINGS.md`, the dashboard count lines (`engineering/ingestion/README.md`), the from-Chip
  README, `bench-crosscheck.md` and the study tally;
- §8: `audit-register-hygiene.py`'s docstring and self-tests; `audit-gate-arming.py` (it lists the gates, re-run
  to confirm the new check is still invoked); `engineering/operations/README.md` and `YAML-HEAD-DASHBOARD.md`
  where they describe the hygiene gate;
- memory `reference_debug_session_end_mechanisms`: updated with what the pilot shows about `--end-marker` on his
  terminal.
No served YAML (hold). No CHANGELOG (no release).

## Planning Gate

**1. Standing rulings** (searched: memory index, `.claude/doctrine-overlay.md`, the sprint-plan overlay, the closed
companion plan): quoted in § Standing rulings with dates: free pins (2026-12-01, 2026-09-26), hints not evidence
(2026-11-25, 2026-12-01), ledger check and flip-with-acceptance (2026-12-01), YAML hold (2026-11-10), his execution
context not assumed (2026-10-07), two-cog race rigs structural (2026-07-13), controls at both rails, the end-marker
finding (2026-11-09). Also the hardware-verification policy, jumper = run, external = catalogue (memory
`feedback_hardware_verification_jumper_vs_external_policy`), which his 2026-12-01 bare-wire answer applies. Round 1
of the audit found four of these missing; added.

**2. Intent** — asked, his words in § Scope: all bench-owed items ("yes A"); results landed here ("yes A"); two
unattended groups around one jumper switch; a 3-test proof run first; the runner left to the agent ("Just pick
whatever you think is easiest so we can run it").

**3. Decisions and open items.**
- Each decision maps to a section: step 0 (§1), programs and pins (§2), runner (§3), pilot and groups (§4),
  unsure items (§5), acceptance (§6), registers (§7), gate check (§8).
- **Punch-list pass**, 2026-12-01, presented as one group beside the written plan: the corrections register (112
  entries, 100 naming the KB, held); the document-production punch list (postponed 2026-10-15); the PNut-TS punch
  list (18 items); four open entries of the candidates buffer named in the companion retrospective
  (`engineering/history/sprints/2026-12-01-FROM-CHIP-FINDINGS-REGISTER-Retrospective.md`, Methodology lessons),
  labelled 4a–4d in the question put to him: 4a the self-check of the other formal documents (the worked-examples
  entry's remaining half), 4b an errata-summary `--fix` (the summary-block entry), 4c an EF→VO gate check (the
  bench-ledger entry's PROPOSAL half), 4d the "what is not precision" list in the sweep's verdict rule (the
  precision-note entry); and VO-X-001/002 and VO-P-001/002 (setup the campaign does not use). The agent recommended
  4c only, and declining the rest for this sprint. His answer, in full: *"agreed"*. 4c is §8; every other item
  stays on its list.
- No carry-over from the companion sprint (its closeout: no carry-over).

**4. Premises, measured 2026-12-01:**

| Premise | Command |
|---|---|
| Counters EF-252, VO-J-098 | `sed -n 21p P2-EMPIRICAL-FINDINGS.md`; `sed -n 11p VERIFICATION-OPPORTUNITIES.md` |
| 81 hints owe a run; 17 partly answered | `bench-crosscheck.md` § The 82 hints (1 + 17 + 64, counted from the readers' tables) |
| Setup classes: unique 85 = 40 / 41 / 4 / 0 / 0 (91 with the six duplicate VO rows) | the read-only classification (2026-12-01) of the items' claims and proof routes; re-checked after the pin widening, no change; the arbiter's spot checks: the four C2 reasons (analog load), and the RX-reads-TX substitution against `silicon-doc-text.txt:3731-3755`; round-1 audit recount: hint arms 36 + 41 + 4 = 81, per group 17, 17, 15, 16, 16 |
| A smart-mode pin's IN is its flag, not its pad | `sed -n 3767p silicon-doc-text.txt` |
| No `DEBUG_END_SESSION` form ended a session on terminal v1.1.1, so the runner keys on `=== END ===` in the log | memory `reference_debug_session_end_mechanisms` (Stephen, 2026-11-09); `test-vo-s304-pwm-x-zero-fields.spin2:265-272` (the `finish()` shape) |
| `pnut-term-ts` flags, exit codes, log location | `~/.claude/skills/p2-dev-cycle/SKILL.md` :128-131, :251, :278-285; the branch logic is proven against a stub here (§3); the real terminal and board on his machine are measured by the pilot (§4) |
| Visit sizes run before | `grep -oE 'test-evidence-trust-[a-z0-9-]+\.spin2' RUN-SHEET-VISIT-*.md \| sort -u \| wc -l` per sheet: 10, 9, 5, 1, 4 |
| §8's design | three `awk` passes over both ledgers, each listing the VO ids an entry names and comparing the row's Status: How-proven only, 21 pairs, 0 fail; any mention with "DONE or names it", 40 rows, 1 fail; any mention with "names it", 61 pairs, 11 fail (listed in §8) |
| Rig facts | free pins and bare wires confirmed by Stephen (2026-12-01); the host is macOS (Stephen, 2026-12-01); the terminal version is recorded by the runner at each run |

**5. Research.**
- Class searched: every bench need was checked against the EF/XF bodies (`bench-crosscheck.md`), not only the
  ones the hint pointed at.
- Prototyped: §8's check, three rule variants, against the live ledgers (aspect 4). The runner's branch logic is
  prototyped against a stub terminal as §3's first step, before anything reaches his bench, in bash 3.2-compatible
  form (his host is macOS).
- `sprint-start` preview (read-only): working tree has no tracked edits (`git status`); the board holds 5 pending
  tasks, none of this sprint's (`todo_list`); baseline gates as the companion's exit (closeout §3, same day).

**6. Named unknowns.**
- **The results.** Each arm pre-registers its outcomes; §6–§7 file what comes back, whichever outcome it is.
- **A wedge or rig defect mid-run.** The runner stops and resumes (§3); a voided arm re-runs in a re-run group
  (§6).
- **Step 0's verdict.** BV-03 carries the CORDIC arm or drops it (§1).
- **An unsure item needing a wire, or not answerable here** (§5): moved to BV-15, or reported to Stephen before
  staging.
- **The runner on his machine.** The pilot proves it; a pilot failure is fixed and re-run before Group A (§4).

**Audit, round 1** (fresh read-only agent, 2026-12-01): **GATE NOT MET**, BLOCKS-GATE 5, SHOULD-FIX 6, MINOR 4.
Resolved:
1. Runner unprototyped and host assumed → the execution-context ruling quoted; §3 prototypes against a stub and
   ships a self-contained folder with a README; the host OS is put to him (Open Question 2).
2. The pilot cannot prove every runner path → the stub proves the branches (§3 Verify); the pilot proves the
   board and terminal (§4).
3. §8's count did not reproduce → re-measured, three variants; the strict "names the entry" rule chosen; 11 pairs
   triaged first (§8).
4. The end-marker premise contradicted memory → tests print `=== END ===` and the runner reads the log for it
   (§2, §3); premise row rewritten.
5. Missing rulings → four added (Standing rulings) and wired into the rig review (§2).
6. adc_input_resistance unsure and in conflict with "no resistors" → settled: on-chip DAC sources, nominal (§2
   BV-15, §5).
7. Runner gaps → exit 1 and 2, the second-3 path, the log location, the version wording, the Group B wiring
   source, a doubled `-n` before a wedge stop, and the re-run group with wires removed (§3, §4).
8. DEBUG size → a per-program budget, a split rule and `DEBUG data` recorded (§2).
9. Blast radius → widened (§ Documentation Blast Radius).
10. §1 → the two figures defined with citations; second read; how VO-J-097 closes without a new EF; an edge case.
11. Counts → unique 85 stated beside 91.
12. BV-12 pins → the spread arm's pins added.
13. Scope "Out" → each bullet quoted or marked as derived; aspect 3's "agreed" attribution made exact.
14. 4a–4d → traced to the retrospective's entries.
15. BV-00 recovery → measured by the pilot's order (§4).
**Audit, round 2** (fresh read-only agent, 2026-12-01): **GATE MET** (Open Question 2 set aside), BLOCKS-GATE 0,
SHOULD-FIX 2, MINOR 5; all 15 round-1 findings resolved (finding 7 partly, completed by round 2's 1–3). It re-ran
§8's three passes (21/0; 61 pairs over 40 rows, 1 fail; 61/11, the same 11 pairs) and the added citations.
Resolved:
1. Group B re-runs would have found the wires removed → the runner holds the wires until Group B's results are
   read; `manifest-rerun-b` runs wired, then `manifest-rerun-a` unwired (§3, §4).
2. Two unbranched outcomes → exit 0 without END, and BV-00 printing END, are failures (§3).
3. BV-00 recovery assumed in the runner → the fallback if the pilot shows a hung program is not replaced (§3).
4. "Every program prints END" against BV-00 → "every program except BV-00" (§2).
5. The cited `finish()` shape calls `DEBUG_END_SESSION` → reused without that line (§2).
6. VO-J-097 in no program when §1 SETTLES → stated as the exception (§2 Verify).
7. Traceability → the campaign path is anchored to the hardware-verification folder (§3); the 4a–4d entries are
   the retrospective's Methodology-lessons table rows (aspect 3); the memory index line was already current
   (`MEMORY.md:91`, "P0-15, P32-47").
These are line-level fixes; no round 3.

**Verdict: GATE MET**, 2026-12-01. Open Question 2 answered by Stephen ("macOS"), recorded as resolved question 2;
round 2's verdict set it aside and nothing in it depends on the language beyond §3's bash-3.2 rule.

*No questions remain.*

## Tasks (plan-to-tasks, 2026-12-01)

Sprint tag `fromchip-bench`. Order: foundational first: the §1 reading before BV-03, which it decides; the §8 check
before any EF is accepted; the runner before the pilot. Program writing (limited environment) runs in the wait for
the pilot (`plan-to-tasks` §3a-ii). Group B is analysed first among the analyses, because the wires stay fitted
until its results are read (§3, §4).

**Dispatch shape** (`plan-to-tasks` §3c): `arbiter-serial`, the project default. The P2 board is a physical
exclusive resource, and the EF, VO and F counters are single-writer. Two-phase: «#530» (the pilot programs set the
program shape every later program copies) and «#537», now «#550» (the first EF analysis sets the shape of every
later analysis). Second readers are separate read-only agents inside the task they serve, run one at a time.

**Set audit** (`plan-to-tasks` §8, fresh read-only agents, 2026-12-01): five rounds. Rounds 1–4 NOT READY, each on
cross-task gaps (a verify case not carried, a file a later task produced, two requirements the plan did not
authorise, removed); all fixed in the task text. Round 5: **SET READY**, 0 blocking, 9 minor. Six fixed (the `<expect>`
tokens, the runner named, partly-answered edge in «#537», re-run staging and EF-shape fallback in «#538»–«#540», the
§1 EF anchors). Three answered, not changed: `CF/runner-proof/RESULT.md` and `CF/PILOT-RESULT.md` are the records §3's
and §4's verify cases need; the wires stay fitted through the Group B re-run because §4 orders it so; «#532»'s
VO-J-063 edge instantiates D1 (understand why Visit 1 gave no reading before redesigning).

| Plan § | Deliverable | Task | seq |
| ------ | ----------- | ---- | --- |
| §1 | CORDIC step-0 reading + second read | «#527» | 1 |
| §8 | EF→VO hygiene check (11-pair triage, then armed) | «#528» | 2 |
| §3 | Headless runner + stub proof | «#529» | 3 |
| §2, §4 | Pilot programs BV-00, BV-01, BV-07 + pilot bundle | «#530» | 4 |
| §2, §5 | BV-02, BV-03 (+ cog_0_does_not_start_clean) | «#544» (was «#531») | 12 |
| §2 | BV-04, BV-05, BV-06 | «#545» (was «#532») | 13 |
| §2 | BV-08 … BV-11 | «#546» (was «#533») | 14 |
| §2, §5 | BV-12 … BV-14 (+ three unsure items) | «#547» (was «#534») | 15 |
| §2, §5 | BV-15 Group B (+ two unsure items) | «#548» (was «#535») | 16 |
| §4, §7 | Pilot read; Groups A and B staged; VO rows filed | «#549» (was «#536») | 17 |
| §6, §4 | Group B analysis (BV-15); stages any Group B re-run so the wires come off early | «#550» (was «#537») | 18 |
| §6 | Analysis BV-01 … BV-06 | «#538» | 19 |
| §6 | Analysis BV-07 … BV-11 | «#539» | 20 |
| §6 | Analysis BV-12 … BV-14 | «#540» | 21 |
| §4, §6 | Re-runs (wired, then unwired), if any arm was voided | «#551» (was «#541») | 22 |
| §7 | Registers landed (G, E, F, cross-check, README) | «#542» | 23 |
| Blast Radius | Documentation | «#543» | 24 |

**Re-tasked 2026-12-01** (`plan-to-tasks` §6, after the two revision lines at the top): «#531»–«#537» and «#541»
superseded (first line `SUPERSEDED 2026-12-01 — …`, bodies kept) and regenerated as «#544»–«#551» with the header
contract and source-only staging written in; bodies otherwise unchanged; order restored by resequence (no `seq`
collision, no dependency). Set audit of the re-tasked set (fresh read-only agent, 2026-12-01): **SET READY**, 0
blocking, 4 minor, all fixed in the task text: «#544» carries the VO-J-097 arm as settled (step-0 DOES NOT SETTLE),
its wording held for the open framing question (withdrawn 2026-12-02: both frames are timestamped with GETCT
and recorded, an engineering choice that was never his; overlay "What a test measures is ours"); «#538» drops the stale "if BV-03 carried a CORDIC arm"; «#544»–«#548»
gain a "`.bin` committed or staged" error case; «#551» creates `CF/RUN-SHEET-RERUN.md` if «#550» did not. An empty
re-run manifest was checked on the stub runner: it loads nothing and exits 0.
