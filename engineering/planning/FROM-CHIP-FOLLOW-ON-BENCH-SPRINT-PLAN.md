SKILL: sprint-plan

# From-Chip follow-on bench — sprint plan

**Goal (Stephen, 2026-12-16, "yes" to the order put to him):** after «#542» is closed and its record keeping done,
*"bench everything we know is outstanding, once we know it"*; then adjust «#542»'s results; then one blast-radius
pass over both result sets («#559»).
**What answers it soonest:** the logs and analyses of the From-Chip campaign already on disk. Every row below was
filed from a read of them, and each design task reads its row's origin sections again before designing (the
"why did the last run give no reading" step, D1), so that no arm is re-run that a held log already answers.

**Opened:** 2026-12-16 · **Head:** ingestion (`active_element` `ingestion:from-chip-fixes`) · **Task:** «#558» ·
**Status:** READY — Planning Gate met 2026-12-16; tasks come from `plan-to-tasks`.
**Companion of:** `engineering/planning/FROM-CHIP-BENCH-CAMPAIGN-SPRINT-PLAN.md` (SP below), whose standing rulings
and construction rules this campaign carries unchanged (§ Standing rulings).

Abbreviations: HV = `engineering/ingestion/external-sources/hardware-verification/`; VOP = HV
`VERIFICATION-OPPORTUNITIES.md`; EFL = HV `P2-EMPIRICAL-FINDINGS.md`; CB = HV `campaigns/2026-12-from-chip-bench/`;
CF = HV `campaigns/2026-12-from-chip-follow-on/` (new, §1); SP = the companion plan above.

## Open Questions

None.

**Resolved.**
- P62 for BV-26 and BV-26-0 — **allowed**, Stephen, 2026-12-16: *"P62 is available even on the edge modules with
  PSRAM … Check this out in P2KB … so yes, it's allowed."* P2KB `p2kbHwEdge32mbModule`: PSRAM on P40–P57; P62 is
  "Prop-Plug RX (P2 TX)", the programming line (`pin_mapping.alternative_functions`, `programming.interface`). The
  free-pin ruling's reason is the PSRAM, which P62 is not; the question should have been settled from the KB
  (doctrine overlay, *A question the KB or our tools answer is looked up, not asked*). VO-J-184 needs an image with no
  debugger (a `-d` build holds lock 15, EF-298); it reports on P62 as a `P_ASYNC_TX` smart pin, as SO109 did
  (`test-so109-conditional-brk-breaks.spin2:52-54`, run 2026-10-01).
- U17, the flash image before every download — **answered by Stephen's account of it**, 2026-12-16: a Spin2
  program that prints one DEBUG line ("hi" from flash) in a loop forever, with no pin I/O other than DEBUG, kept
  there on purpose: a crashed RAM program shows the flash boot, and its banner before a download shows the flash
  boot and the RAM download both working. It stays. Recorded in EF-382's Relation line and FILING-PLAN §5.1 U17;
  §3 keeps only the banner record.
- VO-J-175 — **struck** by Stephen, 2026-12-16 (*"yes, strike VO-J-175"*), on the agent's reading put to
him: the Silicon Doc states which flags a cog start clears and that a CT flag clears only on its `ADDCTn` or its
poll, wait or jump (`silicon-doc-text.txt:2126-2215`), so cog 0's flags at its first instruction are what the
software before `main` left (ROM booter, Spin2 start-up, debugger): a toolchain property, not a chip one (the
VO-J-027 reason). Landed at `ad5f60cf` with EF-287's Relation corrected to "consistent". The flash and SD legs and
BV-27 are gone; BV-26 keeps VO-J-184 only.

## Scope (from «#558»'s text, Stephen 2026-12-16; the row set measured from the register, not taken from the text)

- **In:** every OPEN VO-J row in VOP on the day «#542» closed. Measured 2026-12-16 at `6b9a3a7c` (a parse of VOP's
  Section 1 rows whose Status is not DONE, then each read in full): **25 rows** — VO-J-063 (its loaded half; the
  unloaded half is EF-319), -095, -107, -151, -175, -177 … -196. The task's list named 11 of them at `c305c9d3`; the
  other 14 (VO-J-183 … -196) were filed by «#542» and «#552» since, which the task anticipated ("a VO row added by
  «#542» missing from the plan" is its error case). VO-J-175 was struck at planning (Resolved, above), leaving
  **24 rows** to bench.
- **Results** are analysed and landed in this sprint, updating «#542»'s register entries in place; never by
  reopening «#542» (task text).
- **Out, with the reason:**
  - VO-X-001, VO-X-002 and VO-P-001, VO-P-002: not jumper-only rows (VOP's classification rule; memory
    `feedback_hardware_verification_jumper_vs_external_policy`: external = catalogue, partner = they run).
  - VO-J-005's 32-pin capture rate: the row is DONE (→ EF-267, EF-268); the 32-pin remainder needs every pin
    P0–P31, and P0–P3 carry the P0–P2 wire. Not an open row, so outside the stated scope; recorded here so it is
    not lost.
  - Any edit under `deliverables/ai/P2/` (YAML hold, 2026-11-10); results become F-entries in the held batch.
  - Wires, resistors and instruments: no row needs one (every Approach cell reads "bare board").

## Standing rulings (quoted in SP § Standing rulings, SP:92-138, and carried unchanged)

Free pins; hints are not evidence; ledger check by body and flip-with-acceptance; YAML hold; every run names its
PropPlug (`-p <serial>`); his execution context is not assumed; two-cog race rigs structural; controls at both
rails; sources tracked and self-explaining (the header contract); the end-of-run marker; `=== END ===` is the very
last output; a positive and a negative leg in every arm; one bench sitting after the whole set is certified. Also
SP's construction rules from the rig-review rounds (SP:260-296: no leg is the effect it measures, no outcome class
carries a hint's value, failure cleanup touches only what the rig recorded, ASCII-only sources ≤ 118 columns,
coverage tables, losses named only with proof, twin and release-twin on every dt that decides an equality or zero,
gate basis table, good-chip value table, borrowed measurements bring their controls, a read after a wait proves
landing only when it expects a changed level), and SP §6's disposition rules (SP:430-433).
**Updated since SP:** the free pins are **P4–P31** — the board breaks out P0–P31 only, no rig pin from P32 up
(its reason: a P2-EC32MB's PSRAM on P40–P57), and P0–P3 stay clear while the P0–P2 wire is fitted (Stephen,
2026-12-15; memory `reference_bench_free_pins`). SP:213's "P0–P15 and P32–P47" is superseded. P62, the PropPlug
line, may carry a non-DEBUG program's report (Stephen, 2026-12-16; Resolved).
**Arbiter ruling carried from «#542»** (FILING-PLAN, Arbiter rulings Q7, 2026-12-16): a narrower claim chosen after a
result never overrides the pre-registered rule.
**At the bench, the run is his and everything around it is ours** (`engineering/ingestion/AUTHORITATIVE-SOURCES.md:217-224`;
the doctrine overlay's principle at `.claude/doctrine-overlay.md:213`): his part is to load, let it finish and keep the
log; a command for his machine ships in one self-contained folder, says it runs inside it and its host needs, and
is run here first as he will run it; *"A re-run is first hardened against the defect that forced it and widened to
collect every observable the load can cheaply produce, each with a pre-registered reading."* Governs §1's re-run
rows and §2.

## Entry state (measured 2026-12-16 at `6b9a3a7c`)

- «#542» complete (todo-mcp); FILING-PLAN §5.1 decides U1–U25 (CB `analysis/FILING-PLAN.md:530-563`): 12 to VO
  rows, 1 operator precondition (U17, Question 2), the rest dropped or to program text, each with its reason.
- Counters: EFL:21 next `EF-383`; VOP:11 next `VO-J-197`.
- Register hygiene CLEAN on all four registers; guide conformance PASS (49 files).
- Every rig a row names exists on disk (survey 2026-12-16; spot-checked: `test-bv-05-multi-cog-hub.spin2:1767`
  `arm_a2`, `test-bv-04a-hub-fifo.spin2:1403` `arm_r`, `test-bv-03-cogs-locks-cordic.spin2:1478` `arm_d`,
  `test-bv-12-adc-internal.spin2:2574` `arm_c`).

## Sprint start (2026-12-16, at `79834a9f`)

- **Build number:** none — the ingestion head carries no version (`.claude/skill-conventions.md:112`); nothing
  releases in this sprint (YAML hold; v1.26.1 held).
- **Tree:** no tracked edits. One untracked file in the radius, CB `bench/run-summary.md`, untracked by design
  (CB `bench/README.md:6-8`, "Only the sources are tracked"), as are the git-ignored logs.
- **Tracking** (`tracking-readiness` entry check): 7 completed tasks archived after `project_dump` and `todo_export`
  (`tasks/archives/archive_20261216_201848.md`); in progress «#558» only; «#559» this sprint's; the other pending
  tasks keep Stephen's dispositions and none folds in («#553» and «#555» his rulings of 2026-12-15, separate fronts;
  «#431», «#432» suspended 2026-10-15; «#435», «#436», «#437» under the YAML hold). Context 27 keys, one breadcrumb
  («#558»'s own), none stranded.
- **Entry baseline** (ingestion head, the gate sweep as SP recorded it): digit-density CLEAN 76; row-artifacts
  CRIT 0 · WARN 10 · INFO 1; register hygiene CLEAN on all four registers; errata summary CLEAN, lines 8–145; gate
  arming CLEAN; kb-pending 0 uncommitted, **132** open naming the KB (SP's 100 plus «#542»'s and «#560»'s filings);
  guide conformance PASS, 49 files (re-run today: the radius's artifacts changed today). The runner's stub suite
  (CB `runner-proof/plug-stub/run-suite.sh`): 81 of 81 under `bash` and `bash --posix`. Clean, so no baseline task.
- **Punch list re-read:** nothing open beyond what aspect 3 dispositioned; PNut-TS item 20 was filed by that pass.
- **Dispatch:** `arbiter-serial` (the slot's default off the ingestion head's wave work): one P2 board, and every
  program task lands in one campaign folder.

## 1. The programs (goal)

**Why.** One program per rig family, as SP §2. The 24 rows group into twelve programs (a canary included) by pins,
mode family, and risk. Programs continue the campaign's numbering from BV-16; their sources go in a new campaign folder,
`CF/tests/`, because «#559» treats the follow-on's README, RESULTS, EFs and VO flips as artifacts of their own.
**Construction, beyond SP's rules:**
- **Pins are disjoint across programs.** No pin is used by two programs in the sitting. Three rows depend on what a
  pin carries from before (VO-J-177 survival, VO-J-179 and VO-J-192 first use after power-up), and disjoint pins
  keep one program's leftovers out of another's reading by construction. A row's Approach cell names pins as a
  lead; the program header records the pins as run, and §6 corrects the cell (the stale-cell class FILING-PLAN
  §3.4 had to fix: CB `analysis/FILING-PLAN.md:435-451`).
- **Runaway risk runs alone.** A program whose arm may leave the cog's control (an `OTHER` landing, a LUT-end run)
  is its own program with a short hang limit, as BV-02-b was (SP:238).
- **Re-run rows begin from the analysis that voided them.** Each design reads the row's origin sections and its
  second read first and states, in its header's WHY block, what the earlier rig could not do and what changed; the
  arm is hardened against that defect and widened to every observable the load can cheaply produce, each with a
  pre-registered reading (`AUTHORITATIVE-SOURCES.md:222-224`). The re-run rows are VO-J-063, -095, -107, -151 and
  -195 (BV-12 arm C's raw rows differed between runs, run 1 only usable: its VO row).
- **A program splits by arm when an engine stops fitting.** The binding limit is an engine's cog image, which split
  BV-14 into two images (SP:250); DEBUG data is held under SP's budget by keeping text in hub (SP:227-231), and the
  reused programs' `.bin` files are 28,443 to 38,379 bytes of 512 KB hub (CB `bench/run-summary.md:331-335`,
  `:402-406`), so hub size is not a limit. A split updates the table below in the same edit.
- The rigs named below are reused by copying the arm and its controls into the new source, never by editing a
  program whose log is filed (FILING-PLAN §6, CB `analysis/FILING-PLAN.md:569-574`).
- **A value no source states is printed, never gated on** (SP:281, made a construction rule by SP:282 after it
  recurred in BV-17 and BV-18). A leg, control or class decides only on a sourced (file:line) or measured (EF, held
  log) fact, such as which pad register alone was written. The unsourced value, a PC saved in hub execution for
  example, is printed on the run line as a sub-reading with its own pre-registered classes (`= expected | OTHER`,
  the value printed). Form: BV-18's `hub_leg()` and `hub_saved()`, and BV-17's `cls_hub()` (CF `tests/`).
- **An old-level reading carries a same-path proof that a change would be seen** (SP:296, made a construction rule
  by SP:282 after it recurred in BV-22 and BV-24). A gate or class that expects a hold, an absence or the level
  before an event needs, on the same row kind, pin, lane and window, rows in which the change does happen and is
  seen, with twin and release twin; a proof from another row kind does not count. Its name states the window.
  Form: BV-24's AH rows gating A HELD, and BV-22's AK reference gating NO-ACK (CF `tests/`).

| Program | Pins | Rows, and what the design must do | Reused rig |
|---|---|---|---|
| BV-16 cog-core-2 | none | VO-J-178 (does POLLCTn / GETBRK WC clear the CT flag: read twice after one event, and after a fresh event between); VO-J-183 (explicit COGINIT WC: the four occupancy cases, + leg COGINIT new all busy); VO-J-185 (ALTD, ALTS, ALTI before a SKIPF-skipped slot, patterns `%010`, `%0110`, ALTR as control); VO-J-187 (SE1 after a single WRLUT at `$1FF`, a block ending `$1FE`, a one-long block at `$1FF`) | BV-02 arm F `test-bv-02-cog-core.spin2:1259-1463`, arm B `:892-973`; BV-03 arm C `test-bv-03-cogs-locks-cordic.spin2:1329-1477`; BV-04a arm L `test-bv-04a-hub-fifo.spin2:1870-2012` |
| BV-17 ret-push-pop | none (alone, short hang limit) | VO-J-180 (`_RET_ PUSH #M` and `_RET_ POP D`: where execution lands, the stack after; + leg a plain PUSH/RET pair, − leg a plain RET); hub-execution form only if the design contains a wrong landing | EF-094's stack depth (EFL:1713) |
| BV-18 lut-end-2 | none (alone, 10 s) | VO-J-107: the redesign BV-02b's second read asks for — a positive leg for the TRAP path, and fills that separate the alternatives BV-02b.md:53-55 names (cog RAM past the image, LUT longs the fill left, hub at `$400`), and so that no pad is a long that executes as `_RET_` (EEEE = 0000 other than `$0000_0000`, which is `NOP`: SD:5435; corrected 2026-12-16 from "since a zero long executes as `_RET_`", BV-02b.md:54) | `test-bv-02b-lut-end.spin2` |
| BV-19 hub-loaded | none | VO-J-063 loaded half: a FIFO pulled continuously during the crossing access (BV-05-rerun3:88, :155), not the loaded variants that never stretched it; the unloaded reference kept as the control | BV-05 arms A, A2 `test-bv-05-multi-cog-hub.spin2:1404-2044`; BV-04a arm R `test-bv-04a-hub-fifo.spin2:1403-1647` (streamer pulls with no pin) |
| BV-20 async-2 | P4, P5 | VO-J-095 (busy clear against the stop bit **on the pad**: the RDPIN sample delay and the output stage, which EF-353 left out, RERUN-4-second-read:83; as built, they are not measured one by one but shown constant across bit periods 8, 12 and 16, so they cancel in the period sweep, and the classes read INCONCLUSIVE unless that is shown, CF `rig-review/BV-20.md` F2); VO-J-189 (RDPIN WC at k = 1..24 after the WYPIN, idle and mid-word; moved from P8 to the async pins; as built, k = 2, 4..24: one cog cannot issue a read 1 or 3 clocks after a WYPIN, CSV:243, :290, and k 1 and 3 stay open); VO-J-151 (receive overrun with the − leg comparing `Z >> 24`, RERUN-4-second-read:85; run first or after a pin scrub, since the low 24 bits carry earlier rows, RERUN-4:214) | BV-11 arms B, U, V `test-bv-11-async-serial.spin2:1656-1844`, `:1913-end` |
| BV-21 output-timing-2 | P6–P9 | VO-J-182 (WRPIN with DIR high, transition: grid origin against the DIRH start, three starts, repeated in fresh cogs and after a scrub); VO-J-186 (act on IN at once: DIRL, WRPIN #0, nothing; is the last edge cut); VO-J-188 (sawtooth and triangle, frame 0 and 8, Y = 0: when the highs fall); VO-J-194 (pulse/cycle Z before, during and after a train); VO-J-196 (PWM triangle and sawtooth at TT `%00` and `%01`, read through a neighbour's A input, plain-pin control first). The likeliest program to split (construction rules) | BV-08 arms K, W, I, S, P `test-bv-08-output-mode-timing.spin2:1583-1932`, `:2071-2374`, `:3104-3282`; EF-071's rig `campaigns/2026-09-p2-errata-predictions/tests/test-so9-dac-mode-adc-enable.spin2` (its `finish()` prints `DEBUG_END_SESSION`, which SP:217-219 drops) |
| BV-22 ack-and-survival | P10, P11 | VO-J-177 (result register across WRPIN #0, a cog stop and a new cog, and the repository-mode WXPIN value; DIRL in NCO is the control, since EF-337 and EF-368 already answer the DIRL leg for NCO and `%00010` — the row's ledger check, 2026-12-16; the predecessor's value read on every row, every run printed); VO-J-191 (WRPIN with D[0] = 0 as the acknowledge, TESTP at 2..6 clocks, in long repository, pulse/cycle and NCO) | BV-09 arms C, E `test-bv-09-smart-pin-writes.spin2:1936-2236`, `:2448-2718` |
| BV-23 sync-io | P12–P15 | VO-J-181 arms D, T, I (the output and input registers the documents draw for `P_SYNC_IO`: Silicon Doc v35 p. 78 figure; what each costs in clocks; a smart output with it), each read at 200 MHz and at a slow clock in the same load, since a register can add no whole clock at 200 MHz (EF-362; restated 2026-12-18, CF `rig-review/BV-23.md` F1, F2), twin and release-twin on every dt deciding a zero | BV-13 arms Y and own `test-bv-13-pad-and-dac-no-wire.spin2:1906-2079`; BV-08 arm K capture controls |
| BV-24 timeout | P16, P17 | VO-J-193 (`%10010` with timeout: period X or X + 1 at X = 8, 16, 32, 100; where an AKPIN restarts it) | BV-10 arm T `test-bv-10-counters.spin2:1676-1769` |
| BV-25 adc-fresh | P20–P23 | **First after the power-cycle.** VO-J-179 (are the integrators cleared by DIRL, WRPIN #0, a fresh cog: first use of the pin after power-up, then each clearing act); VO-J-192 (what the ADC modes hold in reset, fresh and after a run); then VO-J-190 (period wrap at 512 in SINC2 filtering and SINC3); VO-J-195 (raw mode C against Z[31] at GIO, VIO and a DAC mid-level, three loads) | BV-12 arms S, D, Y, C `test-bv-12-adc-internal.spin2:2282-2489`, `:2051-2281`, `:1550-1643`, `:2574-end` |
| BV-26 nodebug | no bench pin; **P62** (the PropPlug's receive line) driven as a `P_ASYNC_TX` smart pin to report (allowed, Resolved) | Built **without** `-d` (§2). VO-J-184 (LOCKNEW failure D with no debugger holding lock 15: all 16 taken, then a 17th WC with D preset `$5A5A_0B0B`; and 0..14 taken, 15 taken by another cog) | BV-03 arm D `:1478-1587`; plain-serial reporter `campaigns/2026-09-p2-errata-predictions/tests/test-so109-conditional-brk-breaks.spin2:259-262`, `:1092-` (P62, 2,000,000 baud, `P_ASYNC_TX`) |
| BV-26-0 nodebug-canary | P62 only, as BV-26 | Prints `=== END ===` by plain serial and nothing else: proves the headless log carries plain serial at `-b` before BV-26's arms depend on it (§4) | as BV-26 |
| BV-27 adc-reset-z (re-run sitting, added 2026-12-19) | P24–P26, P28–P30 | VO-J-192's open part: does reset clear an ADC pin's Z, hold it, or leave it updating (BV-25 arm R could not tell: constant input, stopped clock, or an input gated by the pin's own DIR). The input and the clock come from neighbour pins that stay driven in reset; two pin groups | BV-25's header contract, helpers and engine hand-off |

In the first sitting pins P18, P19 and P24–P31 stayed unused; the re-run sitting uses P4, P5, P7–P9 again and BV-27's
six. The one pin above P31 any program
touches is P62, in BV-26 and BV-26-0 only, as the report line every `-d` program's debugger already drives.
**Verify.** *Normal:* each of the 24 rows maps to an arm of exactly one program (VO-J-175 struck, Resolved);
every program compiles clean with its build mode, `.bin` and `DEBUG data` sizes recorded; each has its READY rig
review against SP's list plus this section's construction rules. *Edge:* a program whose engine stops fitting a cog splits along arm
boundaries and this table is updated in the same edit; a design that finds a row answerable from a held log
stops and reports, and the row closes on that log, not by a run. *Error:* a pin outside P4–P31 (other than P62 in BV-26 and BV-26-0), or a pin used by
two programs; an arm without both legs; a hint's number used as a prediction; a re-run row whose header does not
say what changed from the voided rig.

## 2. The runner: a non-DEBUG build mode (goal; serves Stephen's request of 2026-12-01, SP:84-86)

**Starting point.** CB `bench/run-bench.sh` builds every manifest line with `pnut-ts -d` (`:433`) and runs it with
`pnut-term-ts --headless -r <bin> --end-marker … --timeout … -p <serial>` (`:206`); a manifest line is exactly
`<source> <timeout-s> <expect>` (`:311-313`; the format is stated in the header comment `:24-27` and the usage
message `:313`). It cannot run BV-26. The terminal's `-b` / `--baud` sets the rate for "a program that just writes
to the serial port — no debug involved at all", where no image carries a rate
(`engineering/document-production/workspace/pnut-term-ts-user-guide/PNut-Term-TS-User-Guide.md:689-708`).
**Target.** An optional fourth manifest field, `nodebug@<baud>`: the line is built with `pnut-ts` without `-d`, and
the terminal is called with `-b <baud>` added. Three-field lines behave as now. Each load's flash banner line (the
first `Cog0` text line before `Prop_Ver`) is copied into `run-summary.md` (§3). The README's manifest section says
so. The runner stays the one runner (no copy in CF); the follow-on manifests live in CB `bench/` beside the others
and name CF sources by relative path, as `manifest-rerun-4.txt` names other campaigns' sources. The self-contained
folder (Standing rulings) is CB `bench/`, from which he runs every manifest; `manifest-rerun-4.txt` ran that way on
his Mac with sources in two other campaigns (`bench/run-summary.md:488-492`; all four lines passed, `:514-521`). The header
comment and the usage message change with the README.
**Prototype, here, before hand-off:** the stub terminal from SP §3 (CB `runner-proof/`) gains a check that `-b`
arrives on `nodebug@` lines only; the stub manifest gains one such line; the full branch set is re-run under
`bash` and `bash --posix`.
**As built (`c32f3706`, from its adversarial review).** The runner reads a program's own lines by their `Cog<n>`
prefix (the end-marker line, `WIRE GATE: PASSED`, a `no-END` control's "any output"), and the log form of plain
serial text is not measured until BV-26-0 runs. So a `nodebug@` line is judged on the terminal's end-marker detection
only, and the runner refuses (exit 2) a `nodebug@` line that expects `no-END`, a `nodebug@` line in a manifest with a
`# wire:` list, and one source listed both with and without `nodebug@`. For §4: `manifest-follow-on.txt` carries no
wire list if it has `nodebug@` lines.
**Verify.** *Normal:* the stub shows `-b 2000000` on the `nodebug@` line and on no other, and the build call has no
`-d` there only. *Edge:* a four-field line with any other fourth token is refused before anything is built (exit
2). *Error:* every earlier stub branch still gives the result it gave (the stub proof re-run in full).

## 3. The flash image's banner, recorded per load (goal)

**Why.** Every download runs the board's flash image first: the terminal opens the port (a reset), the ROM hears no
serial command within 100 ms and boots flash (SD:4799-4811), the image prints its banner and loops for about 200
ms, then the terminal resets again and loads (`headless_261215-213800.log`: port open `.587`, flash `INIT … jump`
`.751`, banner `.766`, `Prop_Ver G` `.958`). Stephen's account (Resolved, U17): the image only prints in a loop, with
no pin I/O other than DEBUG, and is there on purpose. So BV-25's "first use after power-up" stands as the first use
of its pins after power-up, and the banner is a positive sign that the flash boot and the RAM download both worked.
The image's text changed between sittings (`(mac-Win)` in the 2026-12-01/02 logs, plain in the 2026-12-15/16 logs),
because the board moves between his projects.
**Target.** No new file: the runner already records the rig facts of each run into `run-summary.md` (the OS, the
terminal and compiler versions; SP resolved question 1, SP:69-71, under his "Just pick whatever you think is
easiest so we can run it", SP:64), and the banner is one more such fact. The runner copies each load's banner line (the first `Cog0` text line before
`Prop_Ver`) into `run-summary.md`. Each analysis confirms its loads show a `Hi! from FLASH` banner; a load with any
other banner (the board's flash has been changed to an image whose behaviour nobody has stated) has its as-found
readings (BV-25) set NO VERDICT and is named to Stephen.
**Verify.** *Normal:* the stub proof shows the banner copied for a log that has one. *Edge:* a log with no banner
records "no flash banner", not an error. *Error:* a BV-25 reading accepted from a load whose banner is not a
`Hi! from FLASH` form.

## 4. The sitting (goal)

One sitting after every program has a READY rig review and the whole-set audit passed (SP standing ruling,
2026-12-02). Order:
1. **Power-cycle** (Stephen; the run sheet asks him to state it, and the analysis records his statement, as EF-382
   did). Nothing else is attended: the flash image stays (§3).
2. **Unattended**, `manifest-follow-on.txt`, `bash run-bench.sh manifest-follow-on.txt -p <serial>`:
   BV-25 first (its fresh readings need it); then BV-20 … BV-24; then BV-16, BV-19; then BV-26-0 and BV-26 (the
   `nodebug@` lines); then BV-17 and BV-18 last, the two runaway risks. BV-25's VO-J-195 leg takes three
   loads, as three manifest lines.
3. The P0–P2 wire may stay fitted: no program touches P0–P3.
4. **Re-runs**, only if §5 voids an arm: `manifest-follow-on-rerun.txt`, after a power-cycle if a BV-25 arm is in
   it.
A run sheet, `CF/RUN-SHEET.md`, in `RUN-SHEET-VISIT-2.md`'s form (pins, `.bin` sizes as compiled here with the same
`pnut-ts`, hang limits, end marker, build mode per line). If BV-26-0 shows no END, the runner records it and goes
on; BV-26 is then re-run in the headed terminal by Stephen, as SO109 was (`debug_261001-001006`).
**Verify.** *Normal:* `run-summary.md` lists every manifest line once with exit code, log path, END found, build
mode. *Edge:* a stop-and-resume lists each line once. *Error:* BV-25 not first after the power-cycle; a line run
before its rig review is READY.

## 5. Results analysed, second-read, and accepted (goal)

As SP §6, unchanged: per program an analysis against its pre-registered outcomes, then a fresh second reader;
accepted results become EF entries from `EF-383`, each citing its VO row; a rig defect voids its arm and it re-runs
(§4 step 4). Analyses go in `CF/analysis/`.
**Verify.** *Normal:* every arm has a verdict and a second-read file. *Edge:* a result matching no pre-registered
outcome is recorded as such. *Error:* an EF from a first read alone.

## 6. Registers landed (goal)

- VO: each row flipped to `DONE → EF-NNN` in the commit that accepts its EF (the hygiene gate's EF→VO check, SP §8,
  fails otherwise); a row partly answered stays open naming its EF; Approach cells corrected to the pins and
  design as run.
- «#542»'s entries updated **in place**: the F-entries whose evidence a result changes (F-742, F-744, F-748, F-749,
  F-750, F-751, F-752 among those the rows cite), G-053 and G-054, and any E-entry a result bears on; a new F for
  each served line a result contradicts, with its class search (CB `analysis/CLASS-SEARCH.md`'s form). All in the
  held batch v1.26.1.
- New bench needs a result raises are filed as VO rows from `VO-J-197`, with the ledger check by body.
**Verify.** *Normal:* `audit-register-hygiene.py --quiet` CLEAN on all four registers; `audit-errata-summary-lines.py`
CLEAN; `audit-kb-pending.py --session` changes by the F-entries filed. *Error:* an EF accepted in a commit that
leaves its VO row unflipped.

## 7. A hygiene-gate check: a VO-J row from VO-J-089 on with no ledger check fails (goal; Stephen, 2026-12-16: "yes, pull 7")

**Why.** VO-J-177, -178 and -179 were filed by «#542» with a search record and no ledger check by body, which the
sprint-plan overlay requires of every bench need; run at planning, the check reshaped VO-J-177's arm (EF-337,
EF-368; `254aa336`). The rule lives in a skill overlay that a results-landing task does not load, and §6 files new
rows from `VO-J-197`. Candidate entry: `.claude/skill-evolution-candidates.md`, "A filing step's new VO rows skipped
the ledger check by body" (2026-12-16).
**Starting point.** `engineering/tools/validation/audit-register-hygiene.py` (1,514 lines) reads VO rows by cells
(`cells`, `:542`) and already checks EF→VO back-references (`ledger_flip_violations`, `:699`); its negative-control
cases for that check are at `:1075-1107`. It reads no row's Verifies cell for content.
**Measured at planning (2026-12-16).** A parse of VOP's VO-J rows for the text "ledger check" (any case): the first
row carrying it is VO-J-089, the first filed under the rule (2026-12-01); every row from VO-J-089 on carries it
except **VO-J-097**, which has the check worded "ledger: EF-053, …"; no row before VO-J-089 carries it.
**Target.**
- First step: VO-J-097's clause reworded to "Ledger check:", its content unchanged.
- The check, run when the register is the VO register: every `VO-J` row numbered 089 or above whose Verifies cell
  has no "Ledger check" (any case) fails, naming the row. Rows below 089 predate the rule and are exempt; the
  boundary is one named constant with its date and reason in the docstring. VO-X and VO-P rows are catalogue and
  partner rows, not bench needs we run, and are not checked.
- Docstring, self-tests and `--negative-control` gain the case. The docstring says the check is lexical: it proves a
  ledger check was recorded, not that it was right; the check's content is read by the row's filer and by the
  second reader of the analysis that cites it.
**Verify.** *Normal:* CLEAN on the tree after the first step. *Edge:* VO-J-088 (no clause, before the boundary)
passes. *Error (control):* in a scratch copy, delete VO-J-177's "Ledger check" clause; the check fails naming
VO-J-177; the same case runs inside `--negative-control`. `audit-gate-arming.py` still reports the gate armed.

## Documentation Blast Radius

2026-12-16 — `python3 engineering/tools/validation/audit-guide-conformance.py --inventory`: **PASS — guide layer
conformant across 49 file(s).**
The reader documents for both result sets are «#559»'s, already scoped to "the follow-on bench campaign's own
artifacts (its campaign README and RESULTS, its EFs and VO flips, and the register entries its landing task
changed)". Shipped **with their own section**, never later:
- §2: CB `bench/README.md` (the manifest section), `run-bench.sh`'s header comment (`:24-27`) and usage message
  (`:313`), and CB `runner-proof/RESULT.md` (the stub proof, re-run and extended).
- §6: `EF-INDEX.md` (one row per accepted EF, in the commit that accepts it).
- §7: the hygiene tool's docstring and self-tests; VOP:15-17, whose header lists what the gate fails.

Added to «#559»'s list: memory `reference_debug_session_end_mechanisms` if BV-26-0 shows anything about plain
serial and `--end-marker`; `engineering/operations/README.md:21-22` and `YAML-HEAD-DASHBOARD.md` (they name the
hygiene gate, not its checks: confirm); `EXTERNAL-HARDWARE-FINDINGS.md:8` (names the gate: confirm);
`audit-gate-arming.py:103` (lists the hygiene tool: re-run to confirm the gate is still armed, §7 Verify).
Checked, nothing to change: the hardware-verification `README.md` has no list of campaigns (`:120-130` is a
directory template), so a new campaign adds no line there.
No served YAML (hold); no CHANGELOG (no release).

## Planning Gate

*Met 2026-12-16 — verdict at the end of this section.*

**Audit, round 1** (fresh read-only agent, 2026-12-16): **GATE NOT MET**, BLOCKS-GATE 2, SHOULD-FIX 4, MINOR 4. It
re-ran the row counts (25, 24), the counters, the VO parse, the runner lines, the banner counts, the §7 boundary and
the doc audit, all matching; ~40 citations sampled, no mismatch; 24 rows each in exactly one program; pins disjoint.
Resolved:
1. BV-26 drives P62, above the free-pin range, unconfirmed → put to Stephen, who allowed it and ruled the question
   one the KB answers (P2KB `p2kbHwEdge32mbModule`: PSRAM P40–P57, P62 the PropPlug line; Resolved); §1's BV-26 rows and
   the pin note now say what they drive.
2. `-b` asserted with no source → **disputed with evidence**: the repo's user guide documents `-b`/`--baud` for "a
   program that just writes to the serial port" (`PNut-Term-TS-User-Guide.md:689-708`); cited in §2 and aspect 4.
3. Plain serial in a headless log deferred → stated plainly as answered at the sitting, with why no held log answers
   it and what depends on it (aspect 6).
4. A governing ruling missing → quoted (§ Standing rulings: doctrine overlay :213, `AUTHORITATIVE-SOURCES.md`
   :215-224); the re-run hardening rule added to §1's construction rules; §2 says why CB `bench/` with relative
   source paths is the self-contained folder (the re-run 4 precedent on his Mac).
5. Reporting tooling without a cited request → **disputed with evidence**: no new file is built; the banner is a
   rig fact of the kind the runner already records under his runner ruling (SP:64, SP:69-71); `nodebug@` is how the
   runner he asked for runs a program his scope includes. §3 now says so.
6. Blast radius omissions → `run-bench.sh` header and usage, `runner-proof/RESULT.md`, `EF-INDEX.md`,
   `audit-gate-arming.py:103` and `EXTERNAL-HARDWARE-FINDINGS.md:8` added, each to its section or to «#559».
7. The campaign list does not exist → dropped, recorded as checked.
8. DEBUG budget overstated → the split trigger restated as an engine's cog fit (SP:250), with the reused `.bin`
   sizes measured (§1).
9. §7 is lexical → the docstring says so (§7).
10. "Newest release" had no command → the release-page fetch recorded (aspect 4).
Fixes 1, 4 (the re-run rule) and 8 change decisions; a confirm read of fixes 1, 4 and 8 follows.

**Confirm read** (fresh read-only agent, 2026-12-16, fixes 1, 4 and 8 only): **FAIL**, five findings, each checked
against the tree and fixed: §1 Verify's *Error* clause excepts P62 in BV-26/BV-26-0; VO-J-195 added to the re-run
rows (its arm's raw rows differed between runs); the bench-rule cite narrowed to `AUTHORITATIVE-SOURCES.md:217-224`,
whose wording the quote uses; the `.bin` range corrected to 28,443–38,379 bytes (run-summary :333, BV-10); §1 Verify's
*Edge* split trigger restated as an engine not fitting a cog. Also cited: re-run 4's four passes (run-summary
:514-521). P2KB's served key for the module is `p2kbHwEdge32mbModuleEdge32mbModule` (the hardware doubled-key form;
its `p2kb_key` is `p2kbHwEdge32mbModule`). The fixes correct the record only and change no decision, so no further
read is owed.

**1. Standing rulings** (searched: memory index, `.claude/doctrine-overlay.md`, the sprint-plan overlay, SP): SP's
rulings carried and named (§ Standing rulings, with SP:92-138 for their quotes and dates); the free-pin update of
2026-12-15 quoted from memory `reference_bench_free_pins`; the arbiter's Q7 ruling (FILING-PLAN, 2026-12-16); the
hardware-verification policy (memory `feedback_hardware_verification_jumper_vs_external_policy`), which puts VO-X and
VO-P out; the YAML hold (2026-11-10); VO-J-027's strike reason (2026-10-07), applied to VO-J-175 with his word.

**2. Intent** — his words: the order (2026-12-16, "yes": bench everything outstanding, adjust «#542»'s results, then
one blast-radius pass); VO-J-175 struck ("yes, strike VO-J-175"); the flash image's purpose and content (his
account, Resolved U17). How the sitting runs is carried from SP's ruling of 2026-12-02 (one sitting, after the whole
set is certified).

**3. Decisions and open items.**
- Decisions map to sections: programs, pins and grouping (§1); the runner's build mode and banner record (§2, §3);
  the sitting's order (§4); acceptance (§5); landing in place (§6); the ledger-check gate (§7).
- Process calls made by the agent and shown: disjoint pins; runaway programs alone and last; numbering from BV-16;
  a new campaign folder with the one runner; the plain-serial canary; the banner record; Approach-cell pins treated
  as leads and corrected at landing.
- §7 maps to the punch-list pass below (his "yes, pull 7").
- **Punch-list pass**, 2026-12-16, put as one group beside the written plan: (1) the corrections register, 144
  F-entries for the held batch; (2) the document-production punch list, 27 OPEN, postponed 2026-10-15; (3) the PNut-TS
  punch list, 19 open; (4) the host-stamp item FILING-PLAN routed to "punch list" with no home
  (`FILING-PLAN.md:527`); (5) the candidates buffer, 204 entries; (6) VO-X-001/002 and VO-P-001/002; (7) the new
  candidate, a hygiene check for VO rows filed without a ledger check. The agent recommended pulling 7 into the goal,
  filing 4 in the PNut-TS punch list, and declining the rest. His answer, in full: *"item 4 should be verified we are
  on new version of pnut-ts then file any remaining. yes, pull 7, decline the rest"*. Done: item 4 checked against
  the newest pnut-term-ts (v1.1.4, released 2026-12-04, the version the stamps were read on; its notes say nothing of
  stamps), so it stands and is filed as PNut-TS punch-list item 20. The same check showed item 19 (the end-marker
  cut) fixed in v1.1.4 (46 of 46 v1.1.4 logs that hit the marker carry the full END line); it moved to Shipped. Item 7
  is §7. Items 1, 2, 3 (other than 19 and 20), 5 and 6 are declined for this sprint and stay on their lists.
- No carry-over from SP (its open work is this plan and «#559»).

**4. Premises, measured 2026-12-16:**

| Premise | Command |
|---|---|
| 25 open VO-J rows at entry; 24 after the strike | a Python parse of VOP Section 1 rows whose Status cell does not begin with DONE, each then read in full (VO-J-005, -006, -028, -029 read DONE later in their cells) |
| Counters EF-383, VO-J-197 | `sed -n 21p P2-EMPIRICAL-FINDINGS.md`; `sed -n 11p VERIFICATION-OPPORTUNITIES.md` |
| U1–U25 decided | `sed -n 530,563p analysis/FILING-PLAN.md` |
| The runner builds `-d` only, three-field lines | `sed -n 206p;433p;311,313p bench/run-bench.sh` |
| Rigs exist at the cited arms | `sed -n 1767p test-bv-05…`, `1403p test-bv-04a…`, `1478p test-bv-03…`, `2574p test-bv-12…` (the `PRI arm_*` lines) |
| A non-DEBUG image can report by plain serial | `test-so109-conditional-brk-breaks.spin2:259-262` (P62, 2,000,000 baud); captured in a headed log (`campaigns/2026-09-p2-errata-predictions/README.md:210`). Headless capture is **not** measured: the canary (§4) measures it |
| The flash image's run before each download | `sed -n 1,24p bench/logs/headless_261215-213800.log`; banner variants by date: a loop over `bench/logs/headless_*.log` (11 `(mac-Win)` 2026-12-01/02, 52 plain 2026-12-15/16) |
| The documented flag-clearing rules | `sed -n 2126,2215p silicon-doc-text.txt` |
| §7's boundary: every VO-J row from 089 carries "ledger check" except VO-J-097; none before 089 does | a Python parse of VOP's `| **VO-J-NNN** |` rows for "ledger check", case ignored (196 rows read; output: from-089 lacking `[97]`, before-089 having `[]`) |
| The host stamps were read on the newest pnut-term-ts | `grep -h -m1 'PNut-Term-TS: v' bench/logs/*.log \| sort \| uniq -c` (13 v1.1.2, 52 v1.1.4); `https://github.com/ironsheep/PNut-Term-TS/releases` fetched 2026-12-16 (newest v1.1.4, 4 Dec; then v1.1.3, 24 Nov; v1.1.2, 12 Nov; no note since v1.1.4 on stamps); the 2026-12-15 logs the stamps cite are v1.1.4 |
| The end-marker cut is fixed in v1.1.4 | over the v1.1.4 logs that log "End marker", a full `Cog[0-7]  === END ===` line: 46 of 46 |
| Rig facts | pins P0–P31, the P0–P2 wire (Stephen, 2026-12-15, memory); the flash image's content (Stephen, 2026-12-16); P62 for BV-26 (Stephen, 2026-12-16, and P2KB `p2kbHwEdge32mbModule`); host macOS and the PropPlug rule carried from SP |
| `-b` sets the rate for a plain-serial program | `sed -n 689,708p PNut-Term-TS-User-Guide.md` (the repo's user guide) |

**5. Research.**
- Class searched: every open row was read in full, not taken from the task's list (which named 11 of 25); the
  ledger check by body was run for the three rows that lacked one (VO-J-177, -178, -179, committed `254aa336`), and
  it reshaped VO-J-177's arm (EF-337, EF-368 answer its DIRL leg).
- Prototyped: the runner's new field against SP's stub before hand-off (§2). The headless capture of plain serial
  cannot be prototyped here (no board in the container); the canary measures it at the bench, with the headed
  fallback named (§4).
- `sprint-start` preview (read-only): tracked tree clean apart from this plan (`git status`); the board holds
  «#558» in progress and 8 others, none of this sprint's except «#559» (`todo_list`); register hygiene CLEAN on all
  four registers; guide conformance PASS.

**6. Named unknowns.**
- **The results** — each arm pre-registers its outcomes; §5–§6 land whatever comes back.
- **Plain serial in a headless log** — not answered by any log we hold: the one plain-serial run, SO109, was headed
  (`debug_261001-001006`), and the user guide states it for the terminal display, not the headless log
  (`PNut-Term-TS-User-Guide.md:474-475`). It is answered at the sitting by BV-26-0, placed before BV-26; on no END,
  BV-26 is re-run headed by Stephen (§4). Nothing else in the sitting depends on it.
- **A program whose engines outgrow a cog** — split by arm (§1).
- **A design that finds its row answered by a held log** — stops and reports; the row closes on the log (§1).
- **A load whose flash banner is not `Hi! from FLASH`** — its BV-25 readings NO VERDICT, named to Stephen (§3).

**Verdict: GATE MET** (2026-12-16): six aspects answered; audit round 1 and its confirm read resolved.

No questions remain.

## Section ↔ task (plan-to-tasks, 2026-12-16; tag `fromchip-bench`; order by `seq`, medium priority)

| Plan § | Deliverable | Task | seq |
| ------ | ----------- | ---- | --- |
| §7 | Hygiene check: VO-J from 089 needs a ledger check | «#561» | 3 |
| §2, §3 | Runner `nodebug@` field and banner record | «#562» | 4 |
| §1 | BV-16 … BV-19 (no pins) | «#563» | 5 |
| §1 | BV-20, BV-22, BV-24 | «#564» | 6 |
| §1 | BV-21, BV-23 | «#565» | 7 |
| §1 | BV-25, BV-26, BV-26-0 | «#566» | 8 |
| §4 | Whole-set audit, manifest, run sheet; hand-off (ends at the sitting) | «#567» | 9 |
| §5 | Analysis: BV-16 … BV-19, BV-26-0, BV-26 | «#568» | 10 |
| §5 | Analysis: BV-20 … BV-24 | «#569» | 11 |
| §5, §3 | Analysis: BV-25 | «#570» | 12 |
| §4 step 4 | Re-run fixes staged (ends at the re-run sitting) | «#571» | 13 |
| §5 | Re-run analysis | «#572» | 14 |
| §6 | Registers landed | «#573» | 15 |
| Blast radius | Reader documents for both result sets | «#559» | 16 |

Ordering: §7 first (§6 files new VO rows the check must see); §2 before §1's BV-26 task; the §1 tasks end at READY
reviews, §4's at the hand-off, so every task closes at a protection point and no task waits inside itself for the
bench. All seven goal sections; no along-the-way section. Dispatch `arbiter-serial` (§ Sprint start); the four §1
tasks are `task-design`, the rest `task-standard`. «#559» is ordered by `seq` alone (its former dependency on
«#558» removed).
