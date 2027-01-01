# Published documents update: campaign

Started 2026-12-27. **Purpose (Stephen):** several KB change sets have been published; every published
manual and app note must now reflect the current state of the YAML, v1.27.2.

Each document is one todo-mcp task (tag `docs-update`), worked with the `update-document` skill from stage 1
to stage 8. This file holds what is common to all of them.

## Rules Stephen set

- Published documents only. Nothing in the works.
- Changes are written in each document's own voice.
- **Every `.spin2` file we distribute meets our standard and compiles,** whether or not this pass changed it.
- Examples are not bench-run. Nothing says a program was run on hardware unless it was.
- No findings list for approval. He reviews the finished pages, side by side with the released ones.
- Test renders must match production. He expects to build each document in production once, then release it.
- All documents are completed before the review. Nothing is released, committed as a release, tagged or
  pushed until he has reviewed that document and gives the word.

## Working while he is away

Do not wait on a question. Write it under *Questions for the review*, leave the document making no claim on
that point, and carry on. Stop only if the Forge daemon is down and no work remains that does without it:
finish every other stage of the next documents first.

## Findings to start from

`engineering/analysis/2026-12-26-published-docs-vs-kb-audit/`: `SUMMARY.md` (counts, shared facts in
section 3, KB questions in section 5) and `STUDY.md` (which report covers which document). The count is a
floor, so each document is still audited in full. Its bench-run column does not apply. The register entries
F-812 to F-817 and F-833 belong to the app notes.

**Section 5's KB questions** are not answered here. The document states only what the YAML states without
contradiction, and each question that affects one is listed below.

## Times we needed the bench results

**The YAML guides the changes** (Stephen, 2026-12-27). The bench ledger is recorded P2 behavior, but needing
it for a change suggests the YAML is incomplete. Every time a change draws on a bench entry for something the
`.yaml` files do not say, add a row here and tell Stephen. File the gap in the corrections register too.
Checking a `.yaml` statement against its own bench entry does not count.

| Document, section | What was needed | Bench entry | `.yaml` file that should say it | What the document now says |
|---|---|---|---|---|
| P2AN003, Recipe 4 | How far a raw 1x ADC reading is from 0 at GIO and from full scale at VIO | EF-359, EF-024, EF-231 | `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` (register F-838) | Only that the readings are raw, so the copy's level and size are not calibrated; no figures |

## Shared facts

The first document to correct one records its settled wording here; later documents reuse it, fitted to
their voice.

| Fact | Settled wording | KB file | Used in |
|---|---|---|---|
| An ADC ratio is a fraction of VIO | "VIO is nominally 3,300,000 µV, but the datasheet allows 3.15 V to 3.45 V … measure VIO once with a meter and enter what you read" | `application-notes/p2an001-single-pin-instrumentation-adc.yaml` | P2AN001 |
| ADC references differ from pin to pin | "Read each pin against its *own* GIO and VIO … never carry one pin's calibration to another" | `architecture/pin-power-domains.yaml` | P2AN001 |
| DAC limit, 16-bit dither modes | "`$FF00`, the largest value this mode accepts"; in code, `DAC_FULL = $FF00  ' largest valid DAC value: full scale` | `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml` | P2AN001 |
| ADC and DAC accuracy wording (Stephen's review, 2026-12-28) | "Absolute" means a result in volts, not an exact one; microvolts are the unit, not the accuracy. Shared drift "cancels out"; mains pickup is reduced, not nulled. The DAC "takes 16-bit samples"; dithering gives "fine", not "precise", levels. No resolution figure without a measurement | EF-024; `accuracy_caveat` in the two dither files | P2AN001, P2AN003, I/O guide |
| Pin above VIO | "the datasheet's absolute maximum for that current is 10 mA. Make the resistor at least the highest source voltage, less VIO, divided by 10 mA" | `architecture/io_pin_timing.yaml` | P2AN001 |
| CORDIC pace | "results are held, not queued … operations issued eight clocks apart must be *read* eight clocks apart, or a result is overwritten before you collect it. Issue up to seven, then read all seven at that pace" | `architecture/cordic.yaml` | P2AN002 |
| CORDIC accuracy | "Multiply, divide, and square root are exact integer operations; the root is rounded down … Errors of about one or two counts occur, and QEXP can be further out when its result is large. Compare those results within a tolerance, never for equality" | `architecture/cordic.yaml` | P2AN002 |
| Interrupts and a CORDIC batch | "put STALLI before the fill loop and ALLOWI after the drain … REP cannot be nested" | `architecture/cordic.yaml`, `language/pasm2/rep.yaml` | P2AN002 |
| Full-scale DAC waveforms | sine `$7F80 + QSIN($7F7E, …)`; a 0 to `$FFFF` ramp is multiplied by `$FF01` and shifted right 16; signed samples stay at or below `$7F00` before `$8000` is added | `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml` | P2AN003 |
| The two dither modes | PWM dither "uses at most two adjacent 8-bit levels in every 256 clocks, which gives it the better dynamic range, but it adds a small spectral component at sysclock/256 (about −48 dB)"; pseudo-random "needs no fixed period, and with its X period set to 1 a new value takes effect at once and IN simply stays high" | the two DAC dither files | P2AN003 |
| SINC2 start | "The filter becomes accurate on its third sample, so the cog reads the first two without sending them on" | `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` | P2AN003 |
| Streamer DAC width | "the streamer's DAC channels are 8 bits wide, so this path does not have the 16-bit dithering" | `architecture/streamer/dac-routing.yaml` | P2AN003 |
| A program that ends lets go of its pins | "a pin's output lasts only while the cog driving it runs"; end `main()` in `REPEAT` | `language/pasm2/cogstop.yaml` | P2AN003 |
| Loop time against the sample period | Count it for every paced loop. One CORDIC operation at a time costs about 55 clocks each; overlap them | `architecture/cordic.yaml` | P2AN003 |
| A wait on a smart pin's IN | every one has a time limit: `wait_in(pin, limit_ms)`, which returns TRUE if IN rose | `architecture/smart-pins/smart-pin-10101-count-ticks-in-x-clocks.yaml` | P2AN004 |
| Two counters over one window | configure both in reset, then raise both DIR bits with one `PINLOW(pin ADDPINS 1)`; restart both for each reading | the same file | P2AN004 |
| RDPIN and bit 31 | mask with `$7FFF_FFFF` in the time and count-in-window modes; never in quadrature, which uses all 32 bits | `language/spin2/methods/rdpin.yaml` | P2AN004 |
| Quadrature counts | "four counts per full A/B cycle", A rising first counts up; counts per detent come from the encoder's data sheet | `architecture/smart-pins/smart-pin-01011-quadrature-encoder.yaml` | P2AN004 |
| FILT1 at 200 MHz | reset setting about 480 ns; `hubset($4000_0080 + 1 << 5 + 17)` gives about 2 ms; one setting for every pin that uses it | `architecture/smart_pins.yaml` | P2AN004 |
| System clock range | "3.33 MHz minimum, 180 MHz typical, 320 MHz maximum" | P2AN004's companion | P2AN001, P2AN004 |
| Registers for a REGEXEC chunk | "within registers `$000`–`$11F`; the Spin2 interpreter occupies `$120`–`$1D7`" | `language/spin2/methods/regexec.yaml` | P2AN004 |
| Example pins | stay within P0 to P31: pins 40 to 57 belong to the RAM on the 32 MB Edge | `hardware/edge-32mb-module.yaml` | P2AN004 |
| Onboard LEDs | P2 Edge 56 and 57; 32 MB P2 Edge 38 and 39; P2 Eval 56 and 57 (58 to 63 have other jobs) | `hardware/hardware-compatibility-matrix.yaml`, `hardware/p2-eval-board.yaml` | P2AN005 |
| A new task runs at once | "TASKSPIN switches straight to the new task; the caller carries on only when that task first yields or halts"; to hold it, `TASKHALT(THISTASK)` is its first line | `language/spin2/methods/taskspin.yaml` | P2AN005 |
| A wait is not a yield | "`WAITMS`, `WAITUS`, `WAITCT`, and `WAITATN` hold the whole cog, so every task stops with them" | `language/spin2/methods/tasknext.yaml` | P2AN005 |
| The version directive | "before any code; only comments may come ahead of it" | P2AN005's companion | P2AN005 |
| DEBUG output with a label | use the underscore form (`udec_`); without it the variable's name prints as well | `language/spin2/debug-commands/debug.yaml` | P2AN004, P2AN005 |
| Stack size | "There is no standard stack size: the need is set by your deepest chain of calls"; 128 longs is a starting size. Layout: 6 longs, the started method's own, then 7 plus its own for each nested call | `language/spin2/methods/cogspin.yaml` | P2AN006 |
| A deliberate overflow | needs a spare buffer after the sentinel, or it runs over the program's own code | none; compiler memory layout | P2AN006 |
| Atomic hub access | "a single aligned long is read or written atomically"; put `ALIGNL` on the line before the longs that cogs share | `architecture/hub.yaml` | P2AN007 |
| Clock line for each board | **Ruling 2026-12-29:** `_clkfreq` alone on the P2 Edge modules and the Eval Board. `_xinfreq` only for an external clock signal that is not 20 MHz, `_xtlfreq` for a crystal that is not. The line was taken out of seven manuals (F-852). All examples are always built for the Edge modules (Stephen, 2026-12-29) | `hardware/edge-standard-module.yaml`, `hardware/edge-32mb-module.yaml`, `hardware/p2-eval-board.yaml` | Getting Started, deSilva; also due in Debug Window (R09-6) |
| Board LEDs | Edge P56/P57 and 32MB P38/P39 light on high, with the LED DIP switch ON; Eval Board P56 to P63 light on low | the same three files | Getting Started |
| Failed `cogspin` | "a negative number if all eight were busy. Test for that with `< 0`, not for −1: the value is `$8000_000F`" | `language/spin2/methods/cogspin.yaml` | Getting Started |
| Wait for a hub turn | at most 7 clocks. The figures in Assembly still say 8 (`p2kb-pasm2-diagrams.sty`) | `architecture/hub.yaml` | Getting Started |
| LUT sharing | an even/odd pair of cogs can let each other write into their LUTs; reads are always of the cog's own | `architecture/lookup_ram.yaml` | Getting Started |
| Name of the Spin2 manual | *Spin2 Language Documentation* (Parallax, v55); our own Spin2 Reference Manual is not published | `PUBLICATION-ROSTER.md` | Getting Started; also named in Architect's Guide, Assembly, Streamer |
| Single-stepping from a plain `DEBUG` | the window opens with DEBUG armed; click MAIN to step, and DEBUG again to get messages back | none yet (F-843); Spin2 Language Documentation v55 | Single-Step Debugger |
| Latest-wins mailbox | the writer never waits: it keeps the newest command and offers it again on its next pass; a posted command is never overwritten | `language/spin2/patterns/implementation/spin2_latest_wins_mailbox.yaml` | P2AN007 |

## Review packets

One folder each, beside this file: `<slug>/` with `<slug>-side-by-side.pdf`, the full updated PDF,
`CHANGES.md` and `changes.tsv`.

| Document | Released | New version | Changes | Packet | Ready |
|---|---|---|---|---|---|
| P2AN001 | v1.0.6, 20 pages | v1.0.7, 23 pages | 20 | `P2AN001/` | 2026-12-27; Question 1 researched, stands as is |
| P2AN002 | v1.0.5, 16 pages | v1.0.6, 17 pages | 18 | `P2AN002/` | 2026-12-27 |
| P2AN003 | v1.0.3, 20 pages | v1.0.4, 21 pages | 23 | `P2AN003/` | 2026-12-27 |
| P2AN004 | v1.0.4, 16 pages | v1.0.5, 18 pages | 23 | `P2AN004/` | 2026-12-27 |
| P2AN005 | v1.0.2, 12 pages | v1.0.3, 14 pages | 19 | `P2AN005/` | 2026-12-27 |
| P2AN006 | v1.0.2, 14 pages | v1.0.3, 16 pages | 24 | `P2AN006/` | 2026-12-28, with the updated utility |
| P2AN007 | v1.0.4, 16 pages | v1.0.5, 19 pages | 19 | `P2AN007/` | 2026-12-27 |
| Getting Started Guide | v1.0.4, 25 pages | v1.0.5, 25 pages | 20 | `p2-getting-started-guide/` | 2026-12-27 |
| Single-Step Debugger Manual | v1.0.2, 47 pages | v1.0.3, 47 pages | 18 | `p2-single-step-debugger-manual/` | 2026-12-27 |
| PNut-Term-TS User Guide | v1.0.1, 47 pages | v1.0.2, 46 pages | 20 | `pnut-term-ts-user-guide/` | 2026-12-28; Question 3 answered and done |
| P2 Architect's Guide | v1.1.1, 60 pages | v1.1.2, 59 pages | 17 | `p2-architect-guide/` | 2026-12-28, with the wording pass |
| Streamer Guide | v1.1.4, 92 pages | v1.1.5, 97 pages | 37 | `p2-streamer-programming-guide/` | 2026-12-28; Question 5 answered and done |
| XBYTE Guide | v1.1.2, 116 pages | v1.1.3, 117 pages | 26 | `p2-xbyte-programming-guide/` | 2026-12-28, with the wording pass |
| deSilva Tutorial | v3.0.10, 171 pages | v3.0.11, 176 pages | 42 | `p2-pasm-desilva-style/` | 2026-12-28, with 8 wording fixes |
| Debug Window Manual | v1.1.5, 169 pages | v1.1.6, 173 pages | 53 | `p2-debug-window-manual/` | 2026-12-28, with 12 wording fixes |
| I/O & Smart Pins User Guide | v1.0.12, 397 pages | v1.0.13, 417 pages | 78 | `p2-io-and-smart-pins-user-guide/` | 2026-12-27 |
| Assembly Language Reference Manual | v3.1.12, 524 pages | v3.1.13, 567 pages | 96 | `p2-assembly-language-manual/` | 2026-12-27 |
| AI Privacy Guide | v1.0, 12 pages | v2.0.0, 12 pages | rewritten | `ai-privacy-guide/` | 2026-12-28 |

## Approved in review

Stephen approves each document's content here. The release still waits for his production build and release word.

- P2AN005 v1.0.3: approved 2026-12-28, no corrections. **Released 2026-12-31.**
- P2AN004 v1.0.5: approved 2026-12-28, with one cut Stephen agreed to: the repeated `P_LOW_FLOAT` pitfall in
  Pitfalls & Notes. **Released 2026-12-31**, 18 pages.
- P2AN006 v1.0.3: approved 2026-12-28, no corrections. **Released 2026-12-31**, 16 pages, after a second build.
- P2AN002 v1.0.6: approved 2026-12-28, no corrections. Stephen checked the result spacing against EF-178 (reads 8 clocks
  apart, 4 queued). A timing run with 7 queued was offered; not answered yet. **Released 2026-12-31**, 17 pages.
- P2AN007 v1.0.5: approved 2026-12-28, with two additions he asked for: atomic access for bytes and words with
  `ALIGNW`, and the `LOCKNEW` failure value. **Released 2026-12-31**, 19 pages.
- P2AN003 v1.0.4: approved 2026-12-28, with the DAC outputs moved from pins 48 and 49 to 24 and 25. Then,
  on his yes, the cover and abstract say "takes 16-bit samples" and "takes 16-bit values".
  **Released 2026-12-31**, 21 pages.
- P2AN001 v1.0.7: approved 2026-12-28 "with all changes made": the accuracy wording, and "power-line" for "mains".
  The companion `.yaml` keeps "mains" (his ruling: agents read it correctly). **Released 2026-12-31**, 23 pages.
- AI Privacy Guide v2.0.0: approved 2026-12-28, no corrections. **Released 2026-12-30**, the first of the 18.
- Architect's Guide: approved 2026-12-28, out of order, with one addition he asked for: atomic access for bytes and
  words on page 21. From here he names the next document himself.
  **Reopened 2026-12-28** for the wording pass he asked for; second look approved 2026-12-29. **Released 2026-12-30.**
  Then v1.1.3, the corrections from two whole reads of the guide: **released 2026-12-30.**
- Getting Started Guide v1.0.5: approved 2026-12-28, no corrections. He asked for the source of the 24 MHz RCFAST
  figure: Parallax P2 datasheet 2022/11/01, p.48 (20 / 24 / 30 MHz) and p.18. **Released 2026-12-30.**
- Single-Step Debugger Manual v1.0.3: approved 2026-12-28, with the clock paragraph (page 9) reworded, because the
  compiler normally selects the clock, and the clock taken out of the "Debugger never appears" row (page 46).
  **Released 2026-12-31.**
- PNut-Term-TS User Guide v1.0.2: approved 2026-12-28, with both forms of `DEBUG_END_SESSION` (pages 35, 39, 42),
  "not shown" printed as the tool writes it (page 16), and the clock taken out of "No `debug()` output" (page 44).
  **Released 2026-12-31**, 46 pages. It is the last of the 18.
- Streamer Guide v1.1.5: approved 2026-12-28, no corrections. He asked whether its `_xinfreq` lines still hold: they do.
  The check led to two wording fixes elsewhere, made on his yes: DEBUG Window Manual page 18, I/O guide page 19.
  **Released 2026-12-31**, 98 pages.
- XBYTE guide (*P2 Interpreters & Emulators Guide*) v1.1.3: approved 2026-12-28 "after you fix those (mine and any others
  you found)": the 15.6 heading he reported and 28 other passages. **Released 2026-12-31**, 118 pages. Built and
  released a second time that day under the same number, on his word, with four page breaks repaired.
- deSilva Tutorial v3.0.11: approved 2026-12-28 once a final voicing audit was made and its findings fixed. The first
  audit rewrote 67 released passages that no `.yaml` change had touched. On his ruling 64 were put back and three plain
  mistakes stayed fixed (row 43); the check was then made on the changed passages only, and found nothing to smooth.
  Page 16's "the P2 Eval board I'm writing against" stays as released (Stephen, 2026-12-29: not changed for now).
  **Released 2026-12-30.**
- Debug Window Manual v1.1.6: approved 2026-12-29 "after all the edits": `_xinfreq` out of every program, page 18
  reworded. **Released 2026-12-30.**
- I/O & Smart Pins User Guide v1.0.13: approved 2026-12-29 ("smart pins good"). **Released 2026-12-30.**
- Assembly Language Reference Manual v3.1.13: approved 2026-12-29, with §1.4.1 and the `ALIGNL` notes giving the
  alignment rule by size (row 97). All 18 are approved. **Released 2026-12-30.**
- After approval, on his word (2026-12-29): the shared filter no longer prints ordinary words ("or", "debug", "call")
  in capitals. Eight documents changed, capitals only; the counts are in the roster's Freshness Ledger. The filter is
  staged in those eight outbound folders and in P2AN005 and P2AN006. Each of the eight needs a changelog line at release.
- Assembly, on his word (2026-12-29): `debug[N]()` put in code style at its two plain-text places (row 98), where it
  printed as "debugN". No other master has the fault. Test render `v9` ran out the daemon's 30 minutes on a busy
  machine (load 31, from outside the container) after setting all 567 pages. The retry, `v10`, is
  the approved render: 567 pages, only pages 123 and 504 differ from `vF`, margins clean, restaged.
- Release checks run on all 18 approved renders as if they were production (2026-12-29). Left at each release: rebuild
  the ZIP, advance the descriptor. Assembly had one more: `SETINTx` broke as "SET-" / "INTx" on p. 341.
  Fixed on Stephen's word (`part-ii/instructions-s.md:416`, sentence reordered; code style in `v11` stranded its full
  stop on the next line). Render `v12` is staged and is the current test render.
- **Stephen, 2026-12-29:** the release check compares his manual build with the previously released PDF, to be sure the
  manual has not changed substantially in style or content. The review renders are not a reference. Tool:
  `engineering/tools/compare-with-released.py`, `release-manual` Phase 1b.
- **Settled, not to be asked again (Stephen, 2026-12-30):** the plainer wording in the XBYTE and Architect's Guides stays.
  He asked for it because it was needed, and approved both. At their release it is an intended change: report it, do not question it.
- Outbound checked as a set (2026-12-30): `request.json` is the only filename with two versions, so the folders can be
  copied to the Forge in any order, one document at a time. The 8 folders without the updated mnemonic filter gave
  identical `.tex` before and after it.

## Questions for the review

**Stephen's answers, 2026-12-28:** Question 1, more research (done; result below). Question 2, yes (done). Question 3,
deferred to last. Question 4, rewrite it. Question 5, why is a change necessary? (answer below), then,
after reading it, "sure fix streamer guide" (done; change 37 in that packet).

**Question 1, result:** the programs and text stand; no bench run is needed. The warning's reason (Silicon Doc v35: state
bits re-multiplexed in the *newly selected* mode) does not apply when only the source changes. Chip Gracey's
`OnePinADC.spin2`, `ThreePinADC.spin2` and OBEX #4858 do the same with the pin running, and so did our bench run
EF-449. One sentence is owed in `smart_pins.yaml` (F-851).

**Question 5, why:** the VGA standard (VESA VSIS v1r1, March 2000) sets full white at 0.700 V, +0.07/−0.035 V, into 75 Ω. Our
program's setting works out to about 1.25 V, 78 % over it (derived, not measured), from a 124 Ω source where the line
expects 75 Ω. Bright colors may clip or look too bright; sync is not affected. The recommendation below was
incomplete: `P_DAC_75R_2V` at full scale is still about 1.0 V. The full change is `P_DAC_75R_2V` on the three color
pins **and** the color coefficients `$80` → `$5A`, about 0.703 V; the sync pin stays as it is.

1. **P2AN001, KB question 13: switching the ADC source with DIR high.** All three programs change the ADC's
   source with a `WRPIN` while the pin runs. The companion `.yaml` (`:48`) calls this live source switching;
   `architecture/smart_pins.yaml:36` says a `WRPIN` with DIR high is unpredictable. `wrpin.yaml` limits that to
   selecting a *new* mode, and these writes keep `P_ADC` and change only the source. The programs and text stay
   as released on this point. Wanted: one sentence in `smart_pins.yaml` allowing the same-mode case, or a
   ruling that it is not allowed.
2. **P2AN006, the shipped `isp_stack_check.spin2`.** It is your own object, and the note's descriptor says it
   ships unmodified, so it was left alone; your rule that every distributed `.spin2` file meets our standard
   says otherwise. Two points: `firstCorruptOffset()` returns from inside its loop (standard 5.2 and 5.3), and
   its messages use `udec()`, so they print its variable names (`STACK used nUsed = 77 of nStackLongCt = 128`).
   The note quotes the lines as they print. Wanted: keep the file as it is, or update your master copy and ship
   that. Recommended: update it, with `udec_()` in those two messages, because the output reads better; the
   note's quoted lines then change with it.
3. **Answered by Stephen, 2026-12-28:** the tool has been fixed and end markers work; `debug()` text does not appear in
   the terminal, it goes to the logs, and normal output appears in the terminal. Later the same day: `DEBUG_END_SESSION` ends the
   session with quotes (text) or without (the constant); both mean the same. The guide now says so throughout
   (changes 18 and 19 in its packet); its end-marker text already matched. The question was:
   **PNut-Term-TS User Guide: two points about the tool, not the P2.** (a) The guide says a bare `--end-marker`
   matches the text `DEBUG_END_SESSION`, as your v1.0.7 feed does. On the bench with v1.1.1 (2026-11-09),
   `debug("DEBUG_END_SESSION")` was logged as ordinary text and the session stayed open; a phrase given to
   `--end-marker` has worked on every run since. The guide keeps the feed's statement. (b) Chapter 1's table sends
   `debug()` output to the log and windows and everything else to the terminal, but the text of Chapters 1 and 4
   also puts `debug()` text in the terminal. Left as released. Wanted: which is right for the current version,
   and whether the guide should move from v1.0.7 to it. Recommended: a fresh feed, then one more small update.
4. **AI Privacy Guide: what should happen to it?** Nothing in it has been changed. It was published in September
   2025 and never put on the standard route: it has no `manuals/` folder, its workspace `request.json` builds two
   other documents, and its own source is `workspace/ai-privacy-guide/claude-code-privacy-guide-for-p2-developers.md`.
   The KB finding is small: the code on source lines 229-231 has its arguments reversed and names the wrong mode
   (R03-26). The larger problem is what it says about Claude Code, compared on 2026-12-27 with Anthropic's pages
   <https://code.claude.com/docs/en/data-usage> and <https://code.claude.com/docs/en/security>:
   - It says Claude Code cannot access your local files (line 185). It runs on your computer, and reads files and
     runs commands there.
   - It says "no usage tracking or analytics" (line 23). Usage metrics are sent by default on the Claude API, and
     some sign-ins also send error reports; both can be turned off.
   - It says training is off by default (line 40). The page describes a choice for Free, Pro and Max, and states no
     default. Commercial terms: no training unless the customer opts in.
   - It says there is no permanent record and conversations expire (lines 47-50). The page gives 30 days, or 5 years
     where training is allowed, 5 years for `/feedback`, and a plain-text copy on your own computer for 30 days.

   A reader who trusts these lines may expose code they meant to protect. Choices: **(a)** put it on the standard
   route and rewrite those sections from Anthropic's pages: right for the reader, but it has to be rechecked as the
   tool changes; **(b)** withdraw it, and link to Anthropic's pages: nothing to maintain, but the P2-specific advice
   goes; **(c)** fix the code only: quick, but the wrong statements stay in print. Recommended: (a), keeping
   the product facts to one short section that links to Anthropic's pages. Until then, consider taking the PDF down.
5. **Streamer Guide §15.1: the drive level of the VGA color pins.** The program sets all four DAC pins to
   `P_DAC_124R_3V`, as released. Into a monitor's 75-ohm input that works out to about 1.25 V at full scale,
   which is probably brighter than a monitor expects. The OBEX VGA driver the section recommends (#2847) uses
   that mode for sync only, and `P_DAC_75R_2V` (about 1.0 V) for red, green and blue. No `.yaml` file gives a
   VGA level (F-845), so the program is unchanged. Choices: **(a)** use the driver's mode for the three color
   pins: follows a working program, but nothing we hold states the level; **(b)** leave it: as released, and
   possibly too bright. Recommended: (a), with the level added to the KB at its next release.

## Forge facts

- Test requests come from `engineering/tools/make-forge-test-request.py`. Released P2AN004, Single-Step
  Debugger, Streamer, XBYTE and deSilva rendered pixel-identical to their published PDFs on 2026-12-27.
- Released Assembly renders within the daemon's 30-minute limit: 13½ minutes, 524 pages, `.tex` identical to
  production's (2026-12-27). Run nothing else meanwhile: requests are handled one at a time.
- Production is current for P2AN001, P2AN002, P2AN003 and Assembly. The app notes have no template or filter to
  stage. Assembly's update changes three of its own files, staged flat beside its `.md`: `p2kb-pasm2-diagrams.sty`,
  `p2kb-pasm2-local.sty` and `p2kb-pasm2-entry-format.lua`.
- A run is finished when its folder holds `summary.json`; the status file stays at "processing".
- The code-coloring filter prints a label named like an instruction or directive in capitals (`.fit`): pick
  another name. It does the same to words such as "and" and "or" inside a `debug()` string: reword the message.
- P2AN004's figure change is in `p2kb-appnote-diagrams.sty`, which all the app notes share. It is staged in
  `outbound/P2AN004/` only; every workspace and the test store hold the same copy.
- `outbound/` holds P2AN001 to P2AN005: the `.md`, `request.json` and the cover image for each.
- P2AN005 also stages its templates and filters, once: no production `.tex` was kept, so the state of the
  production store is unknown for it.
- The table filter treats a code span as one unbreakable word. Split a long one into several spans, or its column
  takes most of the table.
- The coloring filter also capitalizes "call" in prose before a code word: reword.
- Page layout: shortening one sentence can pull a heading back a page and split every listing after it. Look at
  all pages again after any wording fix. In a Revision History table, one long entry narrows the Date column until
  the dates break; shorten the entry.
