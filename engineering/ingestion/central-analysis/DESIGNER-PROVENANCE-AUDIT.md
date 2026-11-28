# Designer provenance audit — where Chip Gracey's input landed in served YAML and in the manual and app-note masters

**Audit date:** 2026-11-27.
**Question:** which of the distinctive facts, figures and phrasings that came to us from Chip Gracey
(clarification files, forum threads, the three 2026-07-16 answers) appear in the served KB
(`deliverables/ai/P2/`) or in a manual or app-note master, and for each one, is it also stated by a
Parallax document or measured by an accepted bench result?
**Trust basis:** ruling of 2026-11-25 — Chip's clarifications, comments and forum posts are hints; a fact
the KB serves needs a Parallax document or an accepted bench result (`engineering/planning/INGESTION-COMPLETION-SPRINT-RULES.md` §2).
**Clean-room position (rules §2a):** served YAML and the masters are read here only to compare against the
ingestion tree. Nothing in them is cited as evidence for a fact; every "twin" below is a line in a Parallax
capture or an EF entry.
**Edits made:** none to the KB, a manual, an app note, a register or a punch list. This file is the only output.

## 1. Method

1. **Seed.** Distinctive atoms (a number, a phrasing, a rule) were read from the four files in
   `sources/chip-gracey-clarifications/`, the four forum `raw-capture.md` files under
   `external-inputs/forum-threads/` (cgracey posts), the three 2026-07-16 answers in
   `DRAFTS/QUESTIONS-FOR-CHIP-GRACEY.md`, and the three extra seeds handed over from the trust re-labelling.
   The earlier 9-of-11 prototype result was not used; every search below was run again.
2. **Search.** `grep -rnF` (or `-rniF`) with the atom, single-quoted, over `deliverables/ai/P2` and over
   `engineering/document-production/{manuals,app-notes}/*/opus-master`. Atoms whose served wording is
   unknown were also searched by their likely re-wording.
3. **Citation test per hit.** What does the entry cite?
4. **Document-coverage test per hit.** Does a Parallax capture state the same fact? The line is named. A
   bench twin (EF-NNN, `EF-INDEX.md` line) is recorded separately from a document twin.
5. **Reverse pass.** Every file mentioning `gracey|designer|cgracey|clarification` (case-insensitive) in
   `deliverables/ai/P2` and in the masters, plus a case-sensitive whole-word `Chip` pass over the YAML.
6. A hit that is only an authorship credit (`author:`, `code_author:`, "based on work by", "(Chip Gracey,
   Parallax Inc.)" as the author of a Parallax document, an acknowledgement) is classed **credit**, not a claim.

Parallax captures cited (current files only): Silicon Doc `sources/silicon-doc/silicon-doc-text.txt` (SD);
Spin2 v55 `sources/spin2-v55/spin2-v55-text-2026-11-27.txt` (S2); PASM2 Manual
`sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt` (PM); Datasheet `sources/p2-datasheet/p2-datasheet-text.txt` (DS);
instruction CSV `sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` (CSV, file line);
bench ledger `external-sources/hardware-verification/EF-INDEX.md` (EF, with its line) and
`P2-EMPIRICAL-FINDINGS.md`.

## 2. Counts

| Measure | Value | Produced by |
|---|---|---|
| Atoms seeded | **50** | §3 table (A 7, B 8, C 7, D 2, E 4, F 5, G 4, H 6, I 4, J 3) |
| Atoms with a document twin (a Parallax line states the served fact) | **22** | §3 |
| Atoms with a document twin that is partial (a designer-only residue remains) | **4** (A1b, E1, H3, H5) | §3 |
| Atoms with a bench twin (EF) | **9** (A1a, A2, C7, G1, G3, H4, H5, J2, J3); G3 has a bench twin only | §3 |
| Atoms designer-only where they landed | **5** (E4, H1, H2, I3, I4); plus the four partial atoms' residues | §3 |
| Atoms with no landing (no hit, or hit is a coincidence, or contradicted by a document) | **18** | §3 |
| YAML files matching the reverse-pass grep | **49** (61 matching lines) | `grep -rliE 'gracey\|designer\|cgracey\|clarification' deliverables/ai/P2` and `grep -rniE` of the same |
| Masters files matching the reverse-pass grep | **26** (64 matching lines) | same grep over the 22 `opus-master` directories |
| Extra YAML files from the whole-word `Chip` pass | **3** (OBEX 4271, 2850, 3804; credits) | `grep -rlw 'Chip' deliverables/ai/P2 --include=*.yaml` gave 21 files; 18 were already in the 49 or are silicon-chip uses |
| Designer-only served claims proposed for the corrections register | **3** | §6 |
| Manual or app-note hits proposed for a punch list | **13** | §7 |

The plan measured "53 gracey lines in 47 YAML files; 6 non-author lines". This run reproduces 53 lines in 47 files
(`gracey` only; the 49 files and 61 lines include the HUB75 designer lines, one `designer-reported` line and one
`verb_clarification` field name). It finds **7** non-author gracey lines, not 6 (§4.1); the plan's sixth-line
exclusion is not recorded, so the one-line difference is left unexplained.

## 3. Atom table

Columns: **Y** = YAML files with a hit; **M** = master files with a hit; **Citation** = what the entry cites;
**Twin** = Parallax line (D) or EF entry (B); **Verdict**.

### A. `chip-clarifications-2026-05-02.md` (7 atoms)

| ID | Atom | Y | M | Citation of the hit | Twin | Verdict |
|---|---|---|---|---|---|---|
| A1a | REP is allowed in hub exec; realised with branches that take a long time | 6 (`hubexec.yaml`, `loop-control.yaml`, `concepts/execution_modes.yaml`, `concepts/rep_instruction.yaml`, `concepts/cog_hub_execution.yaml`, `architecture/p2-architecture-mental-model.yaml`) | 1 (`p2-assembly-language-manual/.../part-ii/instructions-r.md:461`) | `cog_hub_execution.yaml:105` Silicon Doc HUB EXECUTION; `execution_modes.yaml:70` same | D: SD:773 "REP works in hub memory, as well, but executes a hidden jump to get back to the top of the repeated instructions". B: EF-151 (`EF-INDEX.md:192`, hub REP per extra iteration costs the same as a DJNZ loop, 16 and 24 clocks) | **Document twin + bench twin** |
| A1b | ALTI "or any other ALTx" is allowed in hub exec | 2 (`concepts/execution_modes.yaml:67-69`; `concepts/cog_hub_execution.yaml:37,104,151`) | 4 (assembly manual `part-i/chapter-06-address-modes.md:471`, `CHANGELOG.md:295`; DeSilva `COMPLETE-OPUS-MASTER.md:1614`, `CHANGELOG.md:213`) | YAML: Silicon Doc HUB EXECUTION; masters: none | D: SD:353-358 lists the instructions that cannot be used in hub exec (RDFAST/WRFAST/FBLOCK, RFx, WFx, XINIT/XZERO/XCONT); no ALTx is on it. No document states that an ALTx works in hub exec. B: none; `P2-EMPIRICAL-FINDINGS.md:2199` records "hub execution" as not tested for ALTx | **Partial.** YAML says "not in the forbidden list, so not excluded" (document-derived, true to SD:353-358) but files it under `works_in_hubexec_with_caveats` / `works_in_both_modes_with_caveats`. The masters go further: "operate identically in cog-exec and hub-exec", with a pipeline explanation. That extension is designer-only |
| A2 | SKIPF in hub exec reverts to SKIP, replacing instructions with NOPs | 3 (`pasm2/skipf.yaml:18,21`, `concepts/skipf_branching.yaml:37,102`, `concepts/instruction_skipping.yaml:41,184,187`) | 1 (`instructions-s.md:1056`, a best-practice line) | `skipf.yaml:21` Silicon Doc INSTRUCTION SKIPPING and EF-122 | D: SD:856 "If SKIPF is used in hub exec, it will revert to SKIP behavior, canceling instructions in the pipeline, instead of stepping over them". B: EF-122 (`EF-INDEX.md:163`) | **Document twin + bench twin** |
| A3 | Taskptr table at `$100..$11F` builds downward from `$11F`; unused portion is the lower one | 4 (`p2an005-...yaml:114,127`, `methods/taskspin.yaml:4,69-71`, `constructs/inline_pasm.yaml:61,63,69,74,135`, `concepts/inline_pasm2.yaml:9,31`) | 3 (P2AN005 `P2AN005.md:60`; assembly `part-ii/directives.md:1470-1472`, `CHANGELOG.md:285`) | YAML cites Spin2 v55 Document Status and IN-LINE PASM CODE; `inline_pasm2.yaml:9` cites it too. P2AN005 `:60` cites "Chip Gracey clarification" | D: S2:273 "Task pointers build downward in the last 32 free cog registers, from $11F..$100"; S2:2881 "Free cog registers range from $000 to $11F" | **Document twin.** The unused-portion-is-lower and the overlap with the inline area follow from those two lines. P2AN005 `:60` cites the hint as its source (punch item) |
| A4 | Inline area is `$000..$11F` without multitasking; first 16 params+results+locals buffered at `$1E0..$1EF`, restored on exit | 8 (`constructs/inline_pasm.yaml`, `concepts/inline_pasm2.yaml`, `assembly-directives/orgh.yaml`, `fundamentals/variable-scoping-best-practices.yaml`, `integration/spin2-pasm2-integration.yaml`, `special-symbols/hash.yaml`, `constructs/method_definition.yaml`, `architecture/patterns-analysis/asm_integration_analysis.yaml`) | 1 (assembly `directives.md:1463`) | Spin2 v55 IN-LINE PASM CODE | D: S2:2852, S2:2856, S2:2862-2864, S2:2881 | **Document twin** |
| A5 | `ORGH..END` inline: no code loaded, runs from hub; the 16-long buffer behaves as in `ORG..END` | 3 (`assembly-directives/orgh.yaml`, `constructs/inline_pasm.yaml:133-171`, `concepts/inline_pasm2.yaml:25-29`) | 1 (assembly `directives.md:1372-1379`) | Spin2 v55 IN-LINE PASM CODE | D: S2:376-380, S2:2829 | **Document twin** |
| A6 | Bytecode-optimisation roadmap (combine bitfield setup with read/write; LOOKUP/LOOKDOWN into hub) | 0 | 0 | — | — | **No hit.** Searched `'LOOKUP/LOOKDOWN'`, `'bitfield setup'`, `'combining bitfield'`. Two coincident hits (`struct-bitfields.yaml:206`, `keywords/STRUCT.yaml:371`: "variable-bitfield setup paths", a STRUCT implementation note) are unrelated. The source marks the item "NOT a correction" |

### B. `chip-instruction-clarifications-2025-08-18.md` (8 atoms)

| ID | Atom | Y | M | Verdict |
|---|---|---|---|---|
| B1 | `MODC D, S` tests an operand and sets/clears C | 0 | 0 | **Not landed.** Served `modc.yaml:2` has the syntax `MODC c {WC}` and cites PM pp.97-98 and SD. CSV:421 gives `MODCZ c,z` with "C = cccc[{C,Z}], Z = zzzz[{C,Z}]", which the clarification's description does not match |
| B2 | `MODZ D, S` likewise for Z | 0 | 0 | Not landed (same) |
| B3 | `MODCZ D, S` modifies both | 0 | 0 | Not landed; CSV:421 contradicts the clarification's syntax and function |
| B4 | `SUMC` = "sum with carry, modify C" | 0 | 0 | **Not landed.** Served `sumc.yaml:32` "Sum +/- source into destination based on C flag", cites PM p.132. CSV:54 "If C = 1 then D = D - S, else D = D + S" contradicts the clarification's description |
| B5 | `SUMNC` = "sum with no carry" | 0 | 0 | Not landed; CSV:55 contradicts |
| B6 | `SUMZ` = "sum with zero" | 0 | 0 | Not landed; CSV:56 contradicts |
| B7 | `SUMNZ` = "sum with no zero" | 0 | 0 | Not landed; CSV:57 contradicts |
| B8 | "microcode-level" flag control / "microcode-level processor control" | 0 | 0 | Not landed. Searched `'microcode'` and `'sum with carry'` (case-insensitive) over the YAML: no hit |

The B-group descriptions do not agree with the instruction CSV; the clarification file is an ingestion
record under `sources/` and is not edited here (see §8, observation O-2).

### C. `chip-instruction-clarifications-2025-09-02.md` (7 atoms)

| ID | Atom | Y | M | Citation | Twin | Verdict |
|---|---|---|---|---|---|---|
| C1 | `INCMOD`: D = S → D = 0, C = 1; else D+1, C = 0; Z if result 0 | 1 (`pasm2/incmod.yaml`) | 0 | `incmod.yaml:42` PM p.89 | D: PM:2615-2633; CSV:97 "If D = S then D = 0 and C = 1, else D = D + 1 and C = 0". Z: PM:2632 | **Document twin.** Chip's use-case "circular buffer indexing" also appears as an authored example (`incmod.yaml:56`); it states no new fact |
| C2 | `DECMOD`: D = 0 → D = S, C = 1; else D-1, C = 0; Z if result 0 | 1 (`pasm2/decmod.yaml`) | 0 | `decmod.yaml:24` PM p.69 | D: PM:2037-2054; CSV:98 | **Document twin** |
| C3 | `x FRAC y` = unsigned `(x << 32) / y` | 2 (`operators/op_FRAC.yaml:4`, `concepts/operators.yaml:53`) | 2 (IOSP `chapter-08-nco-frequency.md:92`, `chapter-04-smart-pin-configuration.md:420`) | `op_FRAC.yaml:14` Spin2 v55 Operators | D: S2:2193 "Unsigned fraction, (x << 32) / y" | **Document twin** |
| C4 | `ADDSX`: D = D+S+C; C = true sign; Z = Z AND (result == 0); caps a multi-long signed add | 1 (`pasm2/addsx.yaml`) | 0 | `addsx.yaml:32` PM p.34 | D: CSV:37; PM:56-57, PM:77-93, PM:4483 | **Document twin** |
| C5 | `SUBSX` likewise | 1 (`subsx.yaml`) | 0 | `subsx.yaml:42` PM pp.131-132 | D: CSV:41; PM:4810 | **Document twin** |
| C6 | `CMPSX` likewise | 1 (`cmpsx.yaml`) | 0 | `cmpsx.yaml:24` PM p.62 | D: CSV:45; PM:4540 | **Document twin** |
| C7 | the phrase "true sign" (and "bit above the MSB") | 6 (`adds`, `subs`, `cmps`, `addsx`, `subsx`, `cmpsx` `.yaml`, 12 lines) | 0 | `cmps.yaml:28` EF-018 | The Parallax captures say "correct sign" (CSV:37, :41, :45, PM:4480-4483, :4534, :4540); the phrase "true sign" is in no capture (`grep -F 'true sign'` on PM: no hit). B: EF-018 (`EF-INDEX.md:59`, signed C of ADDS/SUBS/CMPS is the sign at full precision) | **Document twin for the meaning, bench twin for ADDS/SUBS/CMPS.** The wording is ours. The X forms (ADDSX/SUBSX/CMPSX) rest on the documented rule alone; `subsx.yaml:50` already says no measurement covers SUBSX |

### D. `chip-gracey-programming-patterns-2025-09-02.md` (2 atoms)

| ID | Atom | Y | M | Verdict |
|---|---|---|---|---|
| D1 | 64-bit and 128-bit add/sub/compare instruction sequences (first plain, middle X, last SX for signed) | 0 for the 128-bit sequences (`grep -F '128-bit'` over `language/pasm2`, `grep -F 'A3, B3'` over the YAML: no hit) | 0 | The multi-long rule is served from the PASM2 Manual (`addx.yaml:25`, `cmpx.yaml:26-27`, `subx.yaml:39-45`). **Document twin** for what is served: PM:56-57 (64-bit, "one ADDX per extra 32 bits"), PM:77-93 (signed double and triple long) |
| D2 | Z accumulates with AND; C is carry/borrow until the final SX, then the true sign | included in C-group YAML | 0 | **Document twin:** PM:93 "the C flag indicates unsigned carries until the final instruction, ADDSX, in which it indicates the final result's sign"; CSV:37 "Z = Z AND (result == 0)" |

### E. The three 2026-07-16 answers (4 atoms; line numbers in `DRAFTS/QUESTIONS-FOR-CHIP-GRACEY.md` re-opened: Q1 answer :22, Q2 :43, Q3 :57; the task's :22, :41, :53 had moved)

| ID | Atom | Y | M | Citation | Twin | Verdict |
|---|---|---|---|---|---|---|
| E1 | Q1: no single Smart Pin dead-band; a complementary pair is always two Smart Pins, one per side, coordinated carefully; the dead-band is made in software | 2 (`architecture/smart_pin_patterns.yaml:61-87`; `concepts/streamer_smartpin_control.yaml:197-198`) | 2 (IOSP `part-2-output-modes/chapter-09-pwm-output.md:37-52`; IOSP `CHANGELOG.md:69`) | YAML: Silicon Doc SMART PIN MODES (the PWM mode list) and OBEX 2874 (community example). IOSP ch.9: nothing | D (absence only): SD:3818-3820 and SD:4034, :4053, :4070 list three PWM modes (triangle, sawtooth, switch-mode supply); none is complementary. No capture says a complementary pair is *always* two pins, that it must be "coordinated carefully", or that the dead-band is made in software. B: none (`grep -c -i 'dead.?band\|dead.?time' EF-INDEX.md` = 0) | **Partial.** "No pin mode is a complementary/dead-band mode" is document-derived by absence. "Always two Smart Pins" and the software-offset recipe rest on the designer hint and a community example. Filed as CP-1 |
| E2 | Q2: ENOB of the dithered DAC is not measured; print no number | 3 (`p2an003-...yaml:118,139`; `p2an001-...yaml:110`) | not searched beyond the grep | The hits say "no ENOB figure is stated by any source and none is asserted"; none states the hint as a fact | — | **No claim served.** The hits are absence statements, consistent with the hint but not drawn from it. `smart-pin-11000-...yaml:41-42,217-218` use "ENOB" for the Silicon Doc's own table column |
| E3 | Q3: mode-operand bit 1 selects the index form (0 low bits, 1 high bits) in the 128/64/32/16 modes | 1 (`architecture/xbyte_engine.yaml:116-143, 172-201`) | 1 (XBYTE guide `xbyte-body.md:987-994, 1047, 1062, 1110, 2389, 2562`) | `xbyte_engine.yaml:128` Silicon Doc BYTECODE EXECUTION (XBYTE); the guide cites the Silicon Doc in its front matter | D: SD:1004-1042, Table 9. Rows `%AAxx0010F` (I = b[6:0]) and `%AAxx0011F` (I = b[7:1]), likewise the 64, 32 and 16 rows, differ only in bit 1; the formulas are printed | **Document twin by derivation from the table.** The Silicon Doc never says "index-form selector" in words; the served statement is what the rows show. First-target lines re-opened: `xbyte_engine.yaml:123-143` and `:177-201` hold the text |
| E4 | Q3: in the 256-entry mode bit 1 is ignored — a genuine don't-care | `xbyte_engine.yaml:138-143, 151` say only "no low/high choice … bit 1 is shown as x" and "%x takes part in neither the LUT base address nor the index" (SD:988-991: no `x` in the base or EXECF address) | 1 (XBYTE guide `xbyte-body.md:992` "genuine don't-care", `:1062` and `:1110` "ignored", `:2389` "Ignored in 256 mode") | Guide: none at those lines | SD shows `x` at :988 and :994 and defines no meaning for `x`; `grep -n -i "don't care"` on SD: no hit. B: none found (`grep -n -E 'f223|F-223|index-form|index form'` on `EF-INDEX.md` matched only the unrelated EF-090/EF-223 smart-pin rows, and `grep -rn -E 'index-form|index form|0011F'` over `external-sources/hardware-verification/*.md` found no XBYTE entry that varies bit 1; the XBYTE entries seen, EF-058, EF-091, EF-092, EF-111, do not state it) | **YAML: document-derived (twin).** **Guide: designer-only** — "ignored/don't-care" asserts a behaviour no document or bench states. Punch item PL-6 |

### F. Reciprocal Counter Demo thread (5 atoms)

| ID | Atom | Y | M | Twin | Verdict |
|---|---|---|---|---|---|
| F1 | modes `%10101/%10110/%10111` named ticks / highs / periods | 13 files matched the broad search (`'highs'`, `'P_COUNTER_TICKS'`, `'density'` over `architecture/` and `application-notes/`): `architecture/smart_pins.yaml`, 11 `architecture/smart-pins/smart-pin-*` files (the three counter modes `smart-pin-10101-count-ticks-in-x-clocks.yaml`, `-10110-count-highs-in-x-clocks.yaml`, `-10111-count-periods-in-x-clocks.yaml` among them) and `p2an004-...yaml` | P2AN004, IOSP ch.14/15 | D: S2:5009-5017 `P_COUNTER_TICKS`, `P_COUNTER_HIGHS`, `P_COUNTER_PERIODS` with "count ticks / highs / periods"; PM:6396-6398; the Hardware Manual constants list (`p2-hardware-manual-text-2026-11-27.txt:1848`). The Silicon Doc says "count time / states / periods" (SD:3831-3833, :4229-4231) | **Document twin** (the names are Parallax's in the Spin2 manual) |
| F2 | 64-bit intermediate (QMUL → SETQ → QDIV) avoids overflow | 12 (`p2an001-...yaml`, `p2an002-...yaml`, `muldiv64.yaml`, `constructs/inline_pasm.yaml`, `concepts/cordic_solver.yaml`, `concepts/timing_operations.yaml`, `qfrac.yaml`, `qdiv.yaml`, `qmul.yaml`, `architecture/cordic.yaml`, `smart-pin-01111-...yaml`, `smart-pin-10010-...yaml`) | 6 (IOSP ch.15 `:44`, ch.8 `:92`, ch.4 `:420`; P2AN001 `:208`; P2AN002 `:205,225`; assembly `instructions-q.md:200`, `chapter-05-hardware.md:16,25`) (IOSP ch.15 `:44`; P2AN001 `:208`; P2AN002 `:205,225`; assembly `instructions-q.md:200`) | D: S2:2489 "Divide the 64-bit product of 'mult1' and 'mult2' by 'divisor'" | **Document twin** |
| F3 | crystal `%10` = 7.5 pF, `%11` = 15 pF (Chip) vs 15/30 pF (jmg) | 0 | 2 (assembly `instructions-h.md:51,71-82`, `chapter-05-hardware.md:728` say `%10` = 15 pF) | D: SD:2710 and SD:2715 "15pF per pin", "30pF per pin"; DS:820-822 same. SD:218 / DS:134 "7.5 pF/15 pF crystals" is the crystal's rating, not the mode's cap | **Not landed.** The served and master text follows the documents (15 pF for `%10`), which contradict the forum figure Chip gave |
| F4 | beat frequency / aperture shift between 250 MHz sample rate and the input | 0 | 0 | — | No hit (`'aperture'`, `'beat frequency'`, `'low beat'`) |
| F5 | counter pins are not consumed; only their smart-pin cells are used | 0 | 0 | — | No hit (`'not consumed'`, `'still usable'` over IOSP part 3 and P2AN004) |

### G. Goertzel SINC2 thread (4 atoms)

| ID | Atom | Y | M | Citation | Twin | Verdict |
|---|---|---|---|---|---|---|
| G1 | SINC2 needs a constant iteration count; power-of-two clocks (256 MHz for 1 MHz, not 250); off by one clock corrupts the current and next sample | 2 (`pasm2/getxacc.yaml:30,59,62,64`; `architecture/streamer/dds-goertzel.yaml:227-235`) | 2 (streamer guide `streamer-body.md:806-812, 2198`; errata `front-matter.md:122`) | `getxacc.yaml:33,59` Silicon Doc NOTE ABOUT GOERTZEL SINC2 MODE and EF-072/EF-056; `dds-goertzel.yaml:235` the same note | D: SD:1704-1705 (extra seed (c): the served entry attributes the constraint to the Silicon Doc and EF-072, not to Chip). B: EF-072 (`EF-INDEX.md:113`, reproduces the corruption "value for value"; classed documented behaviour) | **Document twin + bench twin** |
| G2 | noise "on the order of 30-60 ms per error" | 0 | 0 | — | No hit (`'30-60'`, `'30–60'`, `'30 to 60'`) |
| G3 | start each measurement with XZERO, not XCONT (and period under 20 ms) | 1 (`getxacc.yaml:64`: "or start each measurement with XZERO instead of XCONT") | 1 (streamer guide `streamer-body.md:812`) | `getxacc.yaml:59` EF-072 and EF-056 ("the XZERO start is clean at 10.24 us, 100 us and 25 ms windows, EF-072"); guide: "Measured on P2 silicon" | D: none (the Silicon Doc note names only the power-of-two fix; SD:1704-1705). B: EF-072 (`EF-INDEX.md:113`: "Chip's workarounds hold: a power-of-two iteration count, or XZERO") | **Bench twin only.** The "under 20 ms" figure is not served; the served bound is the measured 25 ms |
| G4 | `WAITX #1 WC` before GETXACC simulates one clock of jitter | 0 | 0 | — | No hit (`'WAITX #1'`) |

### H. 1024-point FFT thread (6 atoms)

| ID | Atom | Y | M | Citation | Twin | Verdict |
|---|---|---|---|---|---|---|
| H1 | 1024-point FFT in "a hair over 3 ms" at 250 MHz (79 longs) | 0 | 1 (P2AN002 `P2AN002.md:342, 383`) | P2AN002: "Chip Gracey's compact implementation (the Parallax forums, listed in Resources)"; no EF | D: none (no Parallax capture states an FFT timing: `FFT` occurs 0 times in SD and DS, only as a keyword in PM:6058 and the Hardware Manual's reserved-word list `:1811`, and in S2:3644-3948 as the DEBUG FFT and SPECTRO display, with no timing). B: none (P2AN002 carries no EF reference) | **Designer-only** (a hint figure printed as the note's own). Five `3 ms` YAML hits are unrelated (`edge-standard-module.yaml:207`, `p2-package-mechanical.yaml:82`, `edge-32mb-module.yaml:191`, `boot-rom/_index.yaml:27`, `clock_system.yaml:193` — reset delay and a WAITX duration). OBEX 5361's `butterfly run time` lines are that object's own description |
| H2 | hand-tuned variant "~700 µs at 250 MHz" | 0 | 1 (P2AN002 `:342`) | as H1 | none | **Designer-only** |
| H3 | one `SETQ`+`QROTATE` is a complete complex twiddle multiply, one FFT butterfly rotation | 0 | 1 (P2AN002 `:342`) | as H1 | D: SD:3365 "QROTATE D/#,S,# - Rotate (D,Q) by S" and SD:3438 (rotate sets of x,y); the operation is documented, the FFT application is not | **Partial.** The operation has a document twin; "the butterfly is exactly one QROTATE" is the designer's application, not stated by a document |
| H4 | `REP` blocks interrupts | 4 (`pasm2/rep.yaml:19-20,24`, `concepts/rep_instruction.yaml`, `idioms/loop-control.yaml`, `architecture/cog_state.yaml`) | 0 | `rep.yaml:24` Silicon Doc INSTRUCTION REPEATING, SETQ CONSIDERATIONS, INTERRUPTS | D: SD:775 "Interrupts will be ignored during REP looping"; SD:1189, SD:2352. B: EF-157 (`EF-INDEX.md:198`: an interrupt raised inside REP is held to the end of the block, not lost) | **Document twin + bench twin.** The served "ignored" wording is already filed as F-661 (`P2KB-CORRECTION-FINDINGS.md:509`); not re-filed |
| H5 | the ADC self-biases near VIO/2; a microphone needs no divider | 1 (`architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml:185,201,224`) | 2 (IOSP `part-3-input-modes/chapter-16-adc.md:493`; IOSP `CHANGELOG.md:91`) | YAML: Silicon Doc Design Status 2020_02_24 and EF-024; ch.16: nothing | D: SD:115 "floats the ADC input. This mode is now useful for determining the floating bias point of the ADC" (a bias point exists, no value). B: EF-024 (`EF-INDEX.md:65`: the gain-mode window is centred near 1.64 V, ~VIO/2, one part). Neither measures a floating pin's own level or a microphone coupling | **Partial.** YAML is covered (SD:115 + EF-024). IOSP ch.16 `:493` ("self-biases to roughly mid-supply … no bias-divider resistors") goes beyond both: designer-only for the microphone application |
| H6 | skip rotation when the angle is zero; run sizes 512 … 1 | 0 | 0 | — | No hit |

### I. Anti-aliased HDMI thread (4 atoms)

| ID | Atom | Y | M | Twin | Verdict |
|---|---|---|---|---|---|
| I1 | 8 sub-bits for X, Y and diameter; positions in 256ths of a pixel | 1 (`debug-displays/plot.yaml:51,130`) | 1 (debug window manual `ch05-plot.md:190`) | D: S2:4054-4055 "Toggle precise mode, where line size and (x,y) for DOT and LINE are expressed in 256ths of a pixel" | **Coincident atom, different mechanism.** The hits are the DEBUG PLOT `PRECISE` mode, documented by Parallax. Chip's anti-aliased line-draw routine is not served. Document twin for what is served |
| I2 | minimum diameter `$100` (one whole pixel) | 0 | 0 | — | No hit (`'whole pixel'`, `'minimum diameter'` over YAML and masters; `scope.yaml`, `scope_xy.yaml`, OBEX 4918 matched `anti-alias` only) |
| I3 | horizontal blanking can be 16 pixels, vertical 8 lines (one sync plus seven blank); other monitors need up to 68 | 0 | 1 (streamer guide `streamer-body.md:1653`) | D: none — `blanking` / `blank` does not occur in SD, DS, PM, S2 or the Hardware Manual (0 hits each). B: none (`P2-EMPIRICAL-FINDINGS.md`: 0) | **Designer-only (with a community figure).** The guide frames them as "observed display limits"; the 16 and 8 are Chip's own driver settings and 68 is another poster's |
| I4 | HDMI audio needs more horizontal blanking (~34 pixel periods; retracted) | 0 | 1 (`streamer-body.md:1657`, qualitative only; the figure was removed) | D: none — no capture mentions data islands or audio blanking (`silicon-doc-text.txt`: 0 hits for `data island` or `audio`). The remaining sentence rests on the HDMI data-island specification, which is not a captured Parallax source | **Designer/community-only, qualitative.** The sentence points the reader to the HDMI specification; no Parallax twin |

### J. Extra seeds (3 atoms)

| ID | Atom | Y | M | Citation | Twin | Verdict |
|---|---|---|---|---|---|---|
| J1 | RCFAST `practical_max: "~30 MHz (per silicon designer)"`, designer range 20–30 MHz (`Flash-Loader-P2KB-Update-Request-RCFAST.md:259`) | 5 (`architecture/clock_system.yaml:188,193,200-204,276`, `language/pasm2/hubset.yaml:130-131`, `architecture/boot-rom/spi-flash-boot.yaml:73,83`, `architecture/boot-rom/boot-pattern-selection.yaml:83`, `guides/pasm2-getting-started.yaml:595-596`) carry 20 MHz min / 24 typ / 30 max | 0 | `clock_system.yaml:188` Datasheet AC Characteristics p.48; `hubset.yaml:131` same | D: DS:2197 "RCFAST (internal) 20 24 30 MHz" (Min, Typ, Max). The `practical_max` field and "per silicon designer" are in no served file (`grep -F 'practical_max'`, `'per silicon designer'`: 0 hits) | **Document twin.** The served 30 MHz is the datasheet maximum; the designer's "practical" wording did not land |
| J2 | `setq` sets the permanent XBYTE mode, `setq2` the mode for the next bytecode only (`archive/P2KB-Gap-XBYTE-SETQ-SETQ2-Mode.md:203`) | 2 (`architecture/xbyte_engine.yaml:86-113`, `pasm2/setq2.yaml:53`) | 0 | the served entry cites Silicon Doc BYTECODE EXECUTION, the v55 interpreter and EF-111; it does not cite the gap file (`grep -F 'P2KB-Gap'`, `'Designer statement'`, `'pnut_ts_facts'` over YAML and masters: 0 hits) | D: SD:965-969 "Starting XBYTE and establishing its operating mode is done all at once by a '_RET_ SETQ {#}D' … Additional '_RET_ SETQ {#}D' instructions can be executed to alter the XBYTE mode for subsequent bytecodes … To alter the XBYTE mode for the next bytecode, only, a '_RET_ SETQ2 {#}D' instruction can be executed". B: EF-111 (`EF-INDEX.md:152`, Q left by a `_RET_ SETQ2`) | **Document twin + bench twin** |
| J3 | `getxacc.yaml` `sinc2_constraint` (the forum README once attributed it to "Chip's designer report") | 1 (`getxacc.yaml:64`) | — | cites the Silicon Doc note, EF-072 and EF-056, not the forum post | D: SD:1704-1705. B: EF-072 | **Document twin + bench twin** (same entry as G1) |

## 4. Reverse pass

### 4.1 Served YAML (`deliverables/ai/P2`)

`grep -rliE 'gracey|designer|cgracey|clarification' deliverables/ai/P2` → **49 files**. The file list read, with
the matching lines and class (61 lines in all):

| Files | Lines | Class |
|---|---|---|
| `hardware/hub75_adapter.yaml` | 15, 16, 19, 29, 64, 127 (6) | **Designer = Stephen** (his own board and dated statement, `AUTHORITATIVE-SOURCES.md`; ground truth; never touched). Not Chip |
| `application-notes/p2an001-single-pin-instrumentation-adc.yaml` | 75 | Credit / pointer: "8-pin bytecode-interpreter ADC (Chip Gracey, EightPinADC.spin2) — DESCRIBED/LINKED only" |
| same | 101 | **Designer report, disclaimed**: "the designer-reported ~15 mV pin-to-pin spread was not reproduced" (EF-024; the same entry says "do not quote" it). A retraction, not a claim |
| `application-notes/p2an004-...yaml` | 126 | Credit (Quick Bytes code authors) |
| `application-notes/p2an003-...yaml` | 152 | Credit (example code authors) |
| `language/spin2/conventions/johnny-mac-documentation-style.yaml` | 29 | Credit: `-- based on work by Chip Gracey` |
| `language/spin2/conventions/p2-source-file-organization-standard.yaml` | 27 | Credit: `-- based on work by Chip Gracey` |
| `language/spin2/preprocessor/preprocessor-overview.yaml` | 327 | Credit: "PNut (Chip Gracey's, the reference)" |
| `language/pasm2/rdfast.yaml` | 79 | Coincidence: field name `verb_clarification` |
| `community/obex/objects/4889.yaml` | 19 | Credit: description text |
| `community/obex/objects/5189.yaml`, `4858.yaml`, `4926.yaml` | 4 each (3) | Credit: OBEX `author: Chip Gracey` |
| `community/quick-bytes/` — 37 files (send-email-from-the-propeller-2-using-the-iot-gateway-on-raspberry-pi, p2-edge-16-mb-flash-reader-and-explorer-utility, multiple-servo-control-up-to-64-object, web-page-control-of-ws2811-leds-using-the-iot-gateway-on-raspberry-pi, simple-analog-input, colorful-terminal-output-with-ansi-escape-sequences, pcf8574-i2c-lcd-demo, xbee-rf-transparent-and-api-mode-demo, rotary-encoder, solar-panel-monitoring-demo-intro-to-using-video-3-of-3, ws2811-ws2812-ws2812b-ws2813-sk6812x-neopixel-object, p2-simple-video-driver-using-images-intro-to-using-video-2-of-3, arlo-conversion-to-p2-with-the-universal-motor-controller, five-buttons-on-one-pin, simple-sound-engine-demo, digital-sample-adc-to-dac-analog-frequency-to-dac, max7219-led-display-spi-demo, goertzel-operation-with-ultrasonic-transducers, starting-your-p2-project-with-a-spin2-template, 320x240-lcd-driver-for-ili9341-controller-and-xpt2046-touch-screen, e-ink-display-demo, wireless-programming, multiple-serial-port-16-object, i-o-test-utility-with-led-matrix, brushless-dc-motor-control-demo, tetris, ds3231-real-time-clock-i2c-demo, ping-ultrasonic-distance-sensor-with-graphical-debug-demo, dht11-dht22-cm2302-object, floating-point-math, 32-channel-adc-object, visual-studio, dvi-vga-text-driver-demo, video-hardware-character-map, smart-pins-tsl235r, leds-beyond-the-basics, i2c-device-bus-scanner) | `author: Ken Gracey` at :6 in all 37 (37 lines); `code_author:` at :7 in 6 (send-email: Stephen Moraco, Ken Gracey, Jon McPhalen; digital-sample: Chip Gracey, Michael Mulholland; five-buttons: Chip Gracey; goertzel: Chip Gracey; floating-point-math: Ken Gracey, Jon McPhalen; smart-pins-tsl235r: Francis Bauer, Jon McPhalen, Chip Gracey) (6 lines) | **Credit.** `author: Ken Gracey` is Ken Gracey, not the designer. The four `code_author:` lines naming Chip Gracey are authorship credits for example code |

Reconciliation: files 1 (hub75) + 3 (p2an001, p2an004, p2an003) + 3 (conventions ×2, preprocessor) + 1 (rdfast)
+ 4 (OBEX) + 37 (quick-bytes) = **49**. Lines 6 + 2 + 1 + 1 + 3 + 1 + 4 + 43 = **61**.

Counts by class: credit (author/code_author) **46** (43 quick-bytes + 3 OBEX); credit (non-author) **7**
(p2an004:126, p2an003:152, p2an001:75, johnny-mac:29, p2-source:27, preprocessor:327, 4889:19);
designer = Stephen **6**; disclaimed designer report **1**; field-name coincidence **1**. Total **61**.
`gracey`-only lines = 61 − 6 − 1 − 1 = **53**; `gracey`-only files = 49 − 2 = **47**. Both equal the plan's measure.
Non-author gracey lines = **7** (plan: 6).

**Whole-word `Chip` pass:** 21 files. 18 were already in the 49 or use "Chip" for the silicon or a chip select
(`click_module_integration.yaml:39`, `addon-hd-audio.yaml:83,93`, `hubset.yaml:21,167`, `addon-hyperram-hyperflash.yaml:59`). Three are
new, all credits: `community/obex/objects/4271.yaml:11` ("Chip made a StrToFloat method"), `2850.yaml:38` ("Chip's dithered 5x7 fonts"),
`3804.yaml:15` ("Based heavily on Chip's original Delphi code"). Variant searches (`Chip's`, `per Chip`, `by Chip`, `from Chip`, `Chip said`,
`silicon designer`, `designer report`) found nothing outside these files.

Result of the YAML reverse pass: **no designer-only claim attributed to Chip is in a served file.** The only YAML
hits that are not credits are the disclaimed 15 mV report (p2an001:101) and the atom hits in §3.

### 4.2 Masters (`engineering/document-production/{manuals,app-notes}/*/opus-master`)

`grep -rliE 'gracey|designer|cgracey|clarification'` over the 22 `opus-master` directories → **26 files, 64 lines**.
Counts per file: P2AN001 `CHANGELOG.md` 2, `P2AN001.md` 8; P2AN002 5; P2AN003 4; P2AN004 4; P2AN005 3; P2AN006 2; P2AN007 2;
architect-guide `front-matter.md` 2; DeSilva `CHANGELOG.md` 1, `COMPLETE-OPUS-MASTER.md` 3, `COMPLETE-OPUS-MASTER-backup-2025-12-06-pre-backport.md` 2,
`archived-2025/COMBINED-COMPLETE-MASTER.md` 2; errata `front-matter.md` 3; debug-window `front-matter.md` 1; XBYTE `front-matter.md` 2, `xbyte-body.md` 4;
streamer `front-matter.md` 2, `CHANGELOG.md` 2, `streamer-body.md` 1; assembly `front-matter.md` 1, `CHANGELOG.md` 2; getting-started `front-matter.md` 2;
IOSP `front-matter.md` 2, `CHANGELOG.md` 1; diagnostics `front-matter.md` 1. (Sum 64.)

Hits that are not plain credits (every other line is a credit, an acknowledgement, or "(Chip Gracey, Parallax Inc.)" as the author of a Parallax document):

| File:line | Text (short) | Class | Citation | Coverage |
|---|---|---|---|---|
| P2AN001 `CHANGELOG.md:19`, `:33` | "15 mV pin-to-pin figure is marked as a designer report the bench has not reproduced" | Record of a labelled hint | — | EF-024 does not support a ~15 mV single-pin floor (`P2-EMPIRICAL-FINDINGS.md:4315-4317`); pin-to-pin open |
| `P2AN001.md:245` | "(This is the P2 designer's bench technique; the amount of improvement is board- and source-dependent … treat '3×' as the mechanism)" — three pins on one node | Designer-only technique, labelled | the designer's forum thread (Reference 2, `:660`) | none (no Parallax line; no EF in the note). Served counterpart `p2an001-...yaml:66` is unlabelled: CP-2 |
| `P2AN001.md:606`, `:653`, `:660` | designer's eight-channel bytecode ADC and the forum thread | Pointer to the designer's published code and thread | the thread | Pointer only; no silicon fact |
| `P2AN001.md:629` | "The P2's designer separately reports having seen pins read as much as 15 mV apart pin-to-pin (Reference 2). Treat that as a designer report, not a specification" | Labelled hint | Reference 2 (forum) | none; labelled. No punch item (the text says what it is) |
| `P2AN002.md:342` | "Chip Gracey's compact implementation … transforms 1024 samples in about 3 ms at 250 MHz, and a hand-tuned variant in roughly 700 µs" | **Designer-only figures** (H1, H2, H3) | the forum thread by title | none (§3 H1-H3) |
| `P2AN002.md:383` | "a complete 1024-point transform in 79 longs (~3 ms at 250 MHz)" | **Designer-only figure** (H1) | the thread by title | none |
| `P2AN005.md:60` | "(Source: Chip Gracey clarification, recorded in the P2 Knowledge Base.)" | **Hint cited as the source of a fact** | the clarification file | Document twin exists: S2:273, S2:2881 (A3) |
| streamer `streamer-body.md:806` | "a silicon limitation reported by the P2's designer … (Chip Gracey, the P2's designer, reported this constraint on 2024-12-16; it is stated in the Parallax Propeller 2 Documentation, in its note of that date)" | Attribution plus Parallax twin | the Silicon Doc note | D: SD:1704-1705; B: EF-072 |
| streamer `CHANGELOG.md:92` | "is the P2 designer's, reported 2024-12-16 (§10.5), and is not in the released Parallax Propeller 2 Documentation" | Historical changelog line that disagrees with the body | — | SD:1704-1705 now carries the note; body `:806` says so |
| streamer `CHANGELOG.md:188` | "Designer-authoritative guidance additions to the DDS/Goertzel and video chapters" | **Trust label that the ruling retires** (v1.0.3 entry) | — | the DDS part has twins (G1); the video part is I3/I4 |
| assembly `chapter-06-address-modes.md:471` | "All ALTx … operate identically in cog-exec and hub-exec … acts on the next pipelined instruction regardless of its source" | **Designer-only extension** (A1b) | none | SD:353-358 covers "not forbidden" only |
| DeSilva `COMPLETE-OPUS-MASTER.md:1614` | "work identically in cog-exec and hub-exec … every ALTx trick you learn here still works" | **Designer-only extension** (A1b) | none | same |
| DeSilva `COMPLETE-OPUS-MASTER.md:211` (and the backup `:200`, archived `:207`) | `"The Propeller architecture is based on the simple idea that the best way to avoid the complexity of interrupts is to have enough processors that you don't need them." — Chip Gracey, creator of the Propeller` | Attributed quotation | none | Not a silicon fact; no Parallax capture holds it |
| DeSilva `COMPLETE-OPUS-MASTER.md:6077` | "Chip Gracey (P2's designer) participates actively [on the forums]" | Description of the community | — | not a silicon fact |
| XBYTE `xbyte-body.md:943`, `:1097` | "the reference XBYTE program, written by the silicon's designer" | Authorship statement about the Spin2 interpreter (a Parallax source) | the interpreter source | credit-like |
| XBYTE `xbyte-body.md:1900` | "points their own designers chose" | Coincidence (processor designers in general) | — | — |
| XBYTE `xbyte-body.md:2440` | "built by Coley, Baggers, Chip, and VonSzarvas … write-up by Ken Gracey" | Credit | — | — |
| errata `front-matter.md:122` | "the current online edition, which adds the 2024 note on Goertzel SINC2 mode" | Statement about a Parallax document | — | SD:1704-1705 |
| IOSP `front-matter.md:140` | "Titus is also the historical designer of the 1974 Mark-8" | Coincidence (Jon Titus) | — | — |
| assembly `CHANGELOG.md:518,519`, IOSP `CHANGELOG.md:73` | "clarification" | Coincidence (the word) | — | — |

### 4.3 Atom hits in the masters that carry no `designer`/`Chip` wording

Found only by the atom searches, so the reverse-pass grep does not reach them:

| File:line | What it says | Atom | Coverage |
|---|---|---|---|
| IOSP `chapter-09-pwm-output.md:37-52`; `CHANGELOG.md:69` | no single-pin complementary mode and no built-in dead-band; a complementary pair is "always two smart pins … coordinated carefully"; dead-band made in software; no dead-band-width register. Cites nothing | E1 | partial (SD:3818-3820, :4034-4070 by absence); the rest designer-only |
| IOSP `chapter-16-adc.md:493` | P_ADC_FLOAT "self-biases to roughly mid-supply … no external bias-divider resistors" for a microphone | H5 | SD:115, EF-024 for the bias point's existence and the gain window; the microphone application unmeasured |
| XBYTE `xbyte-body.md:987-994, 1047, 1062, 1110, 2389, 2562` | index-form bit; "genuine don't-care", "ignored" in 256 mode | E3, E4 | E3 twin SD:1004-1042; E4 designer-only |
| assembly `directives.md:1470-1472`; `CHANGELOG.md:285` | taskptr table in `$100..$11F`, lower portion free; moving large inline blocks to ORGH | A3, A5 | S2:273, S2:2881, S2:376-380 |
| assembly `instructions-r.md:461` | REP in hub memory works, per-iteration hub-branch cost | A1a | SD:773; EF-151 |
| P2AN004 `P2AN004.md:329, 333` | the reciprocal method reports a mean frequency and does not reveal jitter; "a crystal's tolerance and loading pull the clock a few ppm, which sets the floor on absolute accuracy" | forum README items A3/A5 (community and designer observations) | The ppm figure is not a Parallax number; the sentence's logic (a reading is computed against `clkfreq`) needs no source. Low severity (PL-12) |

## 5. Initial targets re-opened

| Target | Result |
|---|---|
| `architecture/xbyte_engine.yaml:123-143`, `:177-201` | Re-opened; the line numbers hold. The text states the index-form bit and `alt_pattern`/`alt_index_calc` rows (`:172-201`) and cites Silicon Doc BYTECODE EXECUTION (`:128`, `:170`). SD:1004-1042 prints the same rows. No source line of the YAML cites the Q3 answer. Verdict E3: document twin by derivation. The words "ignored" and "don't-care" are absent from the YAML (E4) |
| ALTx in hub exec | A1b: the YAML states only absence from the forbidden list (true to SD:353-358); two masters and one changelog state "identically" |
| INCMOD / DECMOD | C1, C2: document twins (PM:2615-2633, PM:2037-2054; CSV:97-98) |
| forum figures | H1/H2 designer-only in P2AN002; I3 designer-only in the streamer guide; G1/G3, F1, F2 twins |

## 6. Proposed corrections-register entries (the arbiter writes them; placeholder IDs)

None removes anything; each files a claim for the later fix under the YAML hold.

**Filed 2026-11-27:** F-NEW-1 is **F-724** (scoped to `architecture/smart_pin_patterns.yaml:61-67`; the
`streamer_smartpin_control.yaml` line states only the sourced mode-list fact); F-NEW-2 is **F-725**.
**F-NEW-3 is not filed:** the served ALTx lines already say only "not in the hub-execution forbidden list"
with the Silicon Doc as source, and no agent's code would differ (the need test). The §7 punch-list items
are written to the streamer guide's and the assembly manual's own lists and, for the seven documents with
none, to `engineering/document-production/PUNCH-LIST.md` (one section).

**F-NEW-1 — the PWM pages say "a complementary pair is ALWAYS two Smart Pins … coordinated carefully; the dead-band is produced in software, not by any pin mode", which no Parallax document or bench states — `CONFIRMED` as a designer-only claim (found 2026-11-27)**
- *Location:* `deliverables/ai/P2/architecture/smart_pin_patterns.yaml:61-87` (`pwm_patterns.motor_pwm_with_deadtime`, the description at `:62-67` and the `source` at `:87`); `deliverables/ai/P2/language/pasm2/concepts/streamer_smartpin_control.yaml:197-198` (`complementary_pair`).
- *What is served:* "the P2 has NO single-pin complementary-output or dead-band PWM mode. A complementary pair is ALWAYS two Smart Pins — one per side — enabled together and coordinated carefully; the dead-band is produced in software, not by any pin mode."
- *What cites it:* the Silicon Doc SMART PIN MODES (the three PWM modes) and the ISP BLDC Motor Control example (OBEX 2874). The designer's answer of 2026-07-16 is not cited, but the "always" and "coordinated carefully" wording follows it (`DRAFTS/QUESTIONS-FOR-CHIP-GRACEY.md:22-36`).
- *What a Parallax source says:* SD:3818-3820 and SD:4034, :4053, :4070 list `%01000` triangle, `%01001` sawtooth and `%01010` switch-mode supply as the PWM modes, none complementary. That supports "no pin mode is a complementary or dead-band mode" by absence. No capture says a pair is *always* two pins, that coordination is needed, or that a dead-band is made in software. No EF covers it.
- *Proposed correction:* keep "none of the three PWM modes is a complementary-output or dead-band mode (SD:4034-4070)"; label the two-pin arrangement and software duty offset as the pattern of OBEX 2874 (a community example), not as a statement of what the chip requires; drop "ALWAYS" and "coordinated carefully", or bench the claim (two pins versus any single-pin arrangement) to earn an EF.
- *Code-difference test:* the example code does not change (two `WRPIN`s with `P_INVERT_OUTPUT` on the low side, offset `high_duty`/`low_duty`); only the prose and the `source` change.

**F-NEW-2 — the P2AN001 companion lists the three-pin recipe as "constant impedance, ~3x data/time (lower noise)" with no source, and the note's master attributes the technique to the designer's bench and calls "3×" a mechanism, not a figure — `CONFIRMED` as a designer-only claim (found 2026-11-27)**
- *Location:* `deliverables/ai/P2/application-notes/p2an001-single-pin-instrumentation-adc.yaml:66` (`runnable_code.recipes[three-pin].note`).
- *What is served:* "Recipe 2 — three pins on one node, constant impedance, ~3x data/time (lower noise)".
- *What cites it:* nothing on that line; the file's `sources:` (`:114-116`) are the Silicon Doc SMART PINS and the Spin2 MULDIV64 entry. The master `P2AN001.md:245` attributes the technique to "the P2 designer's bench technique" and cites the designer's forum thread (Reference 2, `:660`).
- *What a Parallax source says:* none states a three-pin arrangement or its benefit; no EF measures it (the note carries no EF reference).
- *Proposed correction:* mark the line "technique from the designer's forum thread; improvement is board- and source-dependent and not measured here", as the master already does, or bench it.
- *Code-difference test:* `adc-three-pin.spin2` is compile-verified and unchanged; only the descriptive note changes.

**F-NEW-3 — the hub-exec pages file every ALTx instruction under `works_in_hubexec_with_caveats` / `works_in_both_modes_with_caveats`; the source states only that no ALTx is in the list of instructions that cannot be used in hub exec — `CONFIRMED` as a wording scope (found 2026-11-27; low)**
- *Location:* `deliverables/ai/P2/language/pasm2/concepts/execution_modes.yaml:67-69`; `deliverables/ai/P2/language/pasm2/concepts/cog_hub_execution.yaml:149-151` (and `:37`, `:104`).
- *What is served:* ALTx listed under "works in hubexec / works in both modes with caveats", the line itself saying "none … is in the hub-execution forbidden list, so they are not excluded".
- *What cites it:* Silicon Doc HUB EXECUTION. The designer's clarification of 2026-05-02 states "ALTI or any other ALTx instruction" is allowed.
- *What a Parallax source says:* SD:353-358 lists the instructions that cannot be used; no ALTx is on it. No document says an ALTx works in hub exec; `P2-EMPIRICAL-FINDINGS.md:2199` records hub execution as "not tested" for ALTx.
- *Proposed correction:* the heading says "not in the forbidden list (SD:353-358); not tested in hub execution"; the same wording in the assembly manual and the DeSilva master is PL-3 and PL-4.
- *Code-difference test:* no code example differs.

Not filed: the "true sign" wording (C7; meaning covered, the term is ours), F-661 (the REP "ignored" wording, already filed at `P2KB-CORRECTION-FINDINGS.md:509`).

## 7. Proposed punch-list items (nothing edited; the files exist or not as stated)

Documents with their own list: streamer guide `engineering/document-production/workspace/p2-streamer-programming-guide/PUNCH-LIST.md`;
assembly manual `.../workspace/p2-assembly-language-manual/PUNCH-LIST.md`. IOSP, XBYTE guide, DeSilva manual, P2AN001, P2AN002 and P2AN005 have
a workspace folder but no `PUNCH-LIST.md`; their items are proposed for the shared `engineering/document-production/PUNCH-LIST.md`.

| ID | Document | Where | Item |
|---|---|---|---|
| PL-1 | P2AN002 | `opus-master/P2AN002.md:342`, `:383` (shared `PUNCH-LIST.md`) | Remove or hold "about 3 ms at 250 MHz … roughly 700 µs" and "79 longs, ~3 ms": designer forum figures with no document and no bench. State the QROTATE-as-butterfly idea as an application of QROTATE (SD:3365), or bench the timings |
| PL-2 | P2AN005 | `opus-master/P2AN005.md:60` (shared) | Replace "(Source: Chip Gracey clarification, recorded in the P2 Knowledge Base)" with the Spin2 v55 lines S2:273 and S2:2881 |
| PL-3 | Assembly manual | `opus-master/part-i/chapter-06-address-modes.md:471`; `CHANGELOG.md:295` (assembly `PUNCH-LIST.md`) | "operate identically in cog-exec and hub-exec … acts on the next pipelined instruction regardless of its source": reduce to "no ALTx is in the instruction list that cannot be used in hub exec (SD:353-358)", or bench it |
| PL-4 | DeSilva manual | `opus-master/COMPLETE-OPUS-MASTER.md:1614`; `CHANGELOG.md:213` (shared) | same as PL-3 |
| PL-5 | IOSP | `opus-master/part-2-output-modes/chapter-09-pwm-output.md:37-52`; `CHANGELOG.md:69` (shared) | Same scope as F-NEW-1: "always two smart pins … coordinated carefully" has no source; cite the PWM mode list (SD:4034-4070) and label the software dead-band as a community pattern, or bench it |
| PL-6 | XBYTE guide | `opus-master/xbyte-body.md:992, 1062, 1110, 2389, 2562` (shared) | "genuine don't-care" and "ignored in 256 mode" are not in the Silicon Doc (SD:988 shows `x` with no definition) or in any EF: say "shown as x in Table 9; not documented" or bench bit 1 in the 256 mode. The bit-1-selects-the-index-half statement is covered by SD:1004-1042 and stays |
| PL-7 | IOSP | `opus-master/part-3-input-modes/chapter-16-adc.md:493` (shared) | The microphone-needs-no-bias-network claim: SD:115 and EF-024 cover only that a floating bias point exists and that the gain window is centred near 1.64 V. Add the limit or bench a floating pin and a microphone |
| PL-8 | Streamer guide | `opus-master/streamer-body.md:1653` (streamer `PUNCH-LIST.md`) | The 16 px, 68 px and 8-line blanking figures are forum observations (the 16 and 8 are the designer's own driver settings). Already framed as observed display limits; add that no Parallax capture states them, or drop the numbers |
| PL-9 | Streamer guide | `opus-master/streamer-body.md:1657` (streamer `PUNCH-LIST.md`) | The audio-needs-more-blanking sentence rests on the HDMI specification, which is not a captured source; either capture the specification or mark it a pointer only |
| PL-10 | Streamer guide | `opus-master/streamer-body.md:806`; `CHANGELOG.md:92`, `:188` (streamer `PUNCH-LIST.md`) | The §10.5 text is covered by SD:1704-1705 and EF-072; restate the attribution as the Silicon Doc note. `CHANGELOG.md:92` ("not in the released Documentation") disagrees with the body; `CHANGELOG.md:188` carries the retired label "Designer-authoritative" |
| PL-11 | P2AN001 | `opus-master/P2AN001.md:245` (shared) | The three-pin technique is labelled the designer's; add that no document or bench states it (pairs with F-NEW-2). The 15 mV report at `:629` is labelled and stays |
| PL-12 | P2AN004 | `opus-master/P2AN004.md:333` (shared) | "A crystal's tolerance and loading pull the clock a few ppm" carries a figure from the forum discussion with no Parallax number; remove "a few ppm" or source it |
| PL-13 | DeSilva manual | `opus-master/COMPLETE-OPUS-MASTER.md:210-211` (shared) | The epigraph attributed to Chip Gracey ("The Propeller architecture is based on the simple idea …") has no source in any capture; source it or drop the attribution |

## 8. Observations (not findings; no action taken)

- **O-1.** `EF-INDEX.md:113` (EF-072) cites the Silicon Doc note at `silicon-doc-text.txt:1703-1704`; in the current file it is at `:1704-1705` (title at :1704, body at :1705). A drift of one line.
- **O-2.** `sources/chip-gracey-clarifications/chip-instruction-clarifications-2025-08-18.md` describes MODC/MODZ/MODCZ and SUMC/SUMNC/SUMZ/SUMNZ in ways the instruction CSV (CSV:54-57, :421) and the PASM2 Manual do not support (for example "SUMC: sum with carry", "MODC D, S"). The served pages follow the PASM2 Manual, so nothing landed; the file is an ingestion record and is not edited here.
- **O-3.** The forum README (`external-inputs/forum-threads/README.md`) item S1 and Y1 attribute the SINC2 note to the Silicon Doc; the served `getxacc.yaml` does the same (extra seed (c) resolved: the served entry cites the Silicon Doc note and EF-072/EF-056, not the post).
- **O-4.** Seed (a): the served YAML carries no designer RCFAST figure; it carries the datasheet's 20/24/30 MHz (DS:2197). The proposal in `Flash-Loader-P2KB-Update-Request-RCFAST.md:259` was not applied.
- **O-5.** Seed (b): the gap file is not cited by any served YAML or master; its content is covered by SD:965-969 and EF-111.
- **O-6.** The 2026-07-16 answers: Q1, Q2 and Q3 moved from the task's `:22`, `:41`, `:53` to `:22`, `:43`, `:57` after the re-labelling.

## 9. Searches that returned no hit (named so a reader can re-run them)

`grep -rniF` over `deliverables/ai/P2 --include=*.yaml`: `'microcode'`, `'sum with carry'`, `'A3, B3'`, `'128-bit'` (over `language/pasm2`),
`'multi-word'`, `'VIO/2'`, `'VIO / 2'`, `'half VIO'`, `'self-bias'`, `'30-60'`, `'7.5 pF'`, `'aperture'`, `'beat frequency'`, `'hblank'`, `'blanking'`
(except `hdmi_base` "multiple of 8", a Silicon Doc Table 22 quote at `pin-selection.yaml:258`), `'stack pop control'`, `'practical_max'`,
`'per silicon designer'`, `'P2KB-Gap'`, `'Designer statement'`, `'LOOKUP/LOOKDOWN'`, `'combining bitfield'`.
