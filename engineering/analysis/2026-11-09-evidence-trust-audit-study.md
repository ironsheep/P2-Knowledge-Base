# Evidence-trust audit — study (2026-11-09)

**Standard audited against:** `engineering/ingestion/AUTHORITATIVE-SOURCES.md` Part 1, adopted by
Stephen 2026-11-09 (commit `02d78b80`). **Report-only:** nothing in the tree is changed by this
study; every finding goes to one fix change set released through `release-yamls`, except a
"needs more work" run verdict, which becomes a bench question.

## 1. Scope (agreed 2026-11-09, option A)

**Question.** Where do our bench runs, our silicon-errata investigations and the served KB fall short
of Part 1, and what must change for each to meet it?

**Surface:**
1. **Run audit (§1.5–§1.6)** — every accepted entry in
   `hardware-verification/P2-EMPIRICAL-FINDINGS.md` (119 headings: EF-001…EF-123 with gaps, plus
   EF-H01), and the seven errata investigations E1–E7 (`architecture/silicon_errata.yaml`, the
   per-instruction `silicon_errata:` blocks, the errata campaign and `manuals/p2-errata/examples-library/`
   rigs). Produces the **EF index**.
2. **Conflict triage (§1.5.1)** — every conflict among Parallax's sources in
   `engineering/ingestion/SOURCE-ERRATA.md` (E-001…E-032).
3. **Unknowns classification (§1.10)** — every served "Not documented" / "Not established" in the
   163 YAML files listed by `grep -rlE "Not (documented|established)"` under `deliverables/ai/P2/`.
4. **Carry-forward audit (§1.7.1), both directions** — adding traps where believing a document would
   produce wrong code (candidates: pass-1 `contradicts` results, pass-2 settled conflicts); removing
   served lines that change no code (starting with the 97 YAML files carrying "Parallax's documents
   also give/state"); magnitudes framed as limits; over-reaching words on bounded runs; uneven
   erratum blocks.

**Excluded, with reasons:** OBEX and Quick Bytes catalogs (independent regions, ruling 2026-10-12);
manuals (documentation suspended 2026-10-15; whether a manual names documentary conflicts is open,
§1.10); XF partner results (settled, ruling 2026-11-05); compile proofs (legality, outside the three
sources); the HDL study (clean-room, indicators only, not citable); ingested documents (read as
sources only).

**Severity:** *breaks users* (served text an agent would write wrong code from) · *wrong but
contained* · *latent* · *hygiene*.

**Done means:** every item of passes 1–4 read; coverage stated per pass below.

## 2. Read order (ticked as completed)

- [x] 1a EF ledger lines 1–345 and 2091–2193 (32 entries)
- [x] 1b EF ledger lines 346–947 (30 entries)
- [x] 1c EF ledger lines 948–1454 (19 entries, EF-066–084)
- [x] 1d EF ledger lines 1455–1802 (15 entries, EF-085–099)
- [x] 1e EF ledger lines 1803–2090 (24 entries, EF-100–123)
- [x] 1f Errata investigations E1–E7 (investigation level, §1.6)
- [x] 2  SOURCE-ERRATA conflict triage (32 entries; 31 Parallax-vs-Parallax)
- [x] 3a Unknowns classification — `language/pasm2/` (81 files; 124 occurrences)
- [x] 3b Unknowns classification — all other paths (82 files; 277 occurrences)
- [x] 3c Unknowns classification — the 106 files only a case-insensitive search reaches (row 24; 107 claims, 2 meta lines)

**Pass 3 result (§1.10 classification of served unknowns), 269 files, ~508 claim lines:**

| Class | Lines (approx.) | Largest families |
|---|---|---|
| BENCH-OUR-RIG | ~325 | backward `##Label` on 46 S-branches; a SETQ separated from its pin/bit instruction (41 files); cog state after COGINIT with D[5]=1 or on a free cog (~30 lines, `cog_state.yaml`); event flags cleared on cog start (12, `event_system.yaml`); RDPIN's C flag per smart-pin mode (12); interrupt-branch clocks (~10 lines, 5 files); hub-execution clocks per sequential instruction (~9 lines, 8 files); LUT forms; CORDIC edge cases; REP/SKIP interactions |
| NO-CODE | ~79 | "no role" field rows in smart-pin mode files (~35); register names, mechanisms, headings |
| OUT-OF-SCOPE | ~85 | Spin2 method clock counts (57: interpreter timing, version-dependent); compiler limits (label length, ORG defaults); analog/parametric (slew, VIL/VIH, accuracy) |
| OTHER-RIG | ~12 | reset-time register values (RESn), 5 V on a pin, RC fallback, boot-pin ROM words |
| PARTNER-RIG | 2 | USB D[14] alone; J/SOP ordering after DIRH |
| ALREADY-ANSWERED | ~5, all partial | `lookup_ram.yaml:46` already serves EF-118's measured PTRA forms in the same block |

Under §1.7.1 the NO-CODE and OUT-OF-SCOPE lines (~164) are not served; the BENCH-OUR-RIG lines are bench questions whose families collapse many lines into one run each; OTHER-RIG and PARTNER-RIG are catalogued with their rig need. Two served lines advertise "markers for what is not documented" (`boot-rom/_index.yaml:108,121`) — a convention the boundary retires.
- [x] 4a Carry-forward — every served "Parallax's documents …" clause in the 97 files (two agents; ~140 clauses)
- [x] 4b Carry-forward — over-reach words, limits and served provenance in the 199 EF-citing files (all 199 read in full across five agents; row 42)
- [x] 4c Carry-forward — trap additions: candidates gathered from passes 1–2 (rows 2, 25, 26 and the slice returns; most contradicting results already carry their trap)

Working outputs (EF index rows, classification rows) are assembled from read-only agents' returns;
each returned finding is hand-checked at its cited lines before it enters the register.

## 3. Findings register

| # | Severity | Finding | Evidence | Mark | Root cause | Trivially safe? |
|---|---|---|---|---|---|---|
| 1 | wrong but contained | Backward `##Label` on the 46 other S-branches is served as "Not documented"; EF-107 shows the DJNZ form misses its label in cog execution. Code depends on it; one parametrised jumper-free run settles all 46 | `tjz.yaml:44-47` (and 45 siblings); EF ledger :1938-1947 | traced | RC-C | no (bench) |
| 2 | wrong but contained | SUBSX serves the PASM2 Manual's `Result[31]` C reading as a valid alternative ("Parallax's documents also describe C as…"); the CSV and TJV give the true sign. Believing it produces wrong TJV code: the trap is owed, stated as wrong, not "also" | `subsx.yaml:11-12` (ADDSX carries it only in its stripped `sources:`, `addsx.yaml:10`, so it is clean) | traced | RC-A | yes |
| 3 | ~~breaks users~~ **refuted 2026-11-10** | *Refuted by Stephen's reading:* the guide is self-consistent — "active-high push-button … 470 Ω series resistor to allow the I/O pin to be driven low while the button is asserted" (`p2-eval-add-on-boards-2020-edition-ocr-text.txt:45`) means the resistor lets the P2 drive the pin low without a short while the button is held, and the pin table says "active high" for all four (`:56-59`). "Pressed = high" is sourced and correct; SOURCE-ERRATA E-006 misread the sentence. What remains: the weak-low drive recipe is our advice, unproven (bench P-H). Original row text follows. Control add-on button polarity: SOURCE-ERRATA E-006 is `RESEARCHING` (the guide says both "active-high" and "driven low"), yet the KB serves "pressed = high" with a weak-low recipe as fact. An unsettled conflict that matters to code is served one-sided | `hardware/addon-control-board.yaml:16-20, 58-72`; `SOURCE-ERRATA.md:91` | traced | RC-B | no (needs the board or its schematic) |
| 4 | wrong but contained | COGATN pattern width: both documented widths served unresolved ("Dest[7:0] and Dest[15:0]"); E-017 says "no KB change owed". A jumper-free bench question (a bit set in D[15:8]) settles it | `language/pasm2/cogatn.yaml:6-9`; `architecture/cog_attention.yaml:24-27` | traced | RC-B | no (bench) |
| 5 | hygiene | Served text names a documentary conflict where no code differs (boundary, removal direction). Hand-checked: `locks.yaml:124` ("Parallax's documents also give LOCKREL's encoding as … 00L"). Reported, to confirm in pass 4: `p2-eval-board.yaml:88`, `pin-capture.yaml:129`, `c-z.yaml:108`, `pollqmt.yaml:13`, `event_system.yaml:158`, `locks.yaml:130,177`, `xzero.yaml:43` | as listed | traced (locks), inferred (rest) | RC-A | yes, per line after pass 4 |
| 6 | wrong but contained | EF-090's two arms differ in two ways (enable order **and** the gap between the two WYPINs), so "enable first loses the first word" cannot be told from "two back-to-back WYPINs overwrite the buffer". The served sync-TX rule rests on the unseparated reading | test `test-f526-sync-tx-prime-in-reset.spin2:358-376`; EF :1623, :1639; `smart-pin-11100-sync-serial-transmit.yaml:155`; `pinstart.yaml:18-20,134` | traced (arms), inferred (alternative) | RC-D | no (bench: DIRH, WYPIN W1, IN-gated wait, WYPIN W2) |
| 7 | wrong but contained | EF-048 tested the DOT inline opacity argument (`DOT 20 256`), not the `OPACITY` directive. The served text states the directive wraps (256 → 0, 300 → 44) and itself says the inline path parses differently, so the served claim has no run behind it | `conflict-testQ-doc-claims-battery.spin2:160-163`; `plot.yaml:50` | traced | RC-D | no (bench) |
| 8 | wrong but contained | EF-043's PNut half ("PNut opens every no-POS window at its display origin") rests on two byte-identical SAVE WINDOW scrapes, while EF-046 shows SAVE WINDOW captures the wrong rectangle; the entry was edited in place to "DIRECT EVIDENCE". Served as fact | EF :512-516, :586-606; `debug-displays/logic.yaml:37` | traced | RC-D, RC-F | no (re-run with a valid capture) |
| 9 | wrong but contained | EF-069 tested one non-Goertzel streamer command (`$4000_0400`); served text says GETXACC clears nothing in "any non-Goertzel mode" | EF :1032-1036; `getxacc.yaml:26` | traced | RC-E | no (bench: idle reads across each other mode) |
| 10 | wrong but contained | EF-071 ran DAC mode `%00001` only, reading INA state only; served text states the TT=%00 behaviour for `%00001` to `%00011` | EF :1080-1088; `wrpin.yaml:148` (and its alias at :9) | traced | RC-E | partly: narrowing to `%00001` is safe now; the other modes are a bench question |
| 11 | wrong but contained | EF-038's grounds line lists "re-check the sequence after copying" as a safe non-blocking alternative; the served P2AN007 YAML says re-reading the sequence does NOT make a non-blocking writer safe. Neither was measured | EF :393-396; `application-notes/p2an007-data-structures-new-facilities.yaml:130` | traced (contradiction), undetermined (which is right) | RC-D | no (bench, or remove the untested advice) |
| 12 | hygiene | **The standard itself:** §1.5.4's *Status* row lists lifecycle values only (`accepted / superseded / retracted`) and says "nothing else", but the ledger's verdict words (`CONFIRMED`, `CONFIRMED-FALSE`, `NOT-OBSERVED`, `HOST`) are outcome values the same table has no row for. Two agents read every `CONFIRMED` as an undeclared status | `AUTHORITATIVE-SOURCES.md` §1.5.4; slice 1c and 1d returns | traced | RC-G | yes (add an *Outcome* row; keep *Status* as lifecycle) |
| 13 | hygiene | No accepted entry records a binary hash; silicon revision, board and `pnut-ts` version are stated per section or not at all (EF-081–084 inherit a preamble dated before they ran) | slices 1b–1d; EF :1266-1280 | traced | RC-F | n/a (index fills; frozen entries untouched) |
| 14 | hygiene | Accepted entries were edited in place rather than superseded (reclassifications, corrected titles, "now has direct evidence") — before the standard, but §1.5.6 now forbids it | EF-042 :478-497, EF-043 :512, EF-072 :1097,1121-1130, EF-074 :1172, EF-084 :1449 | traced | RC-F | n/a |
| 15 | hygiene | DEBUG-display entries EF-041–052 are host-rendered (PNut / pnut-term-ts) but logged under "real P2"; their kind is `tool` | EF :426-686 | traced | RC-F | n/a (index kind) |
| 16 | hygiene | One unknown restated in several files (hub sequential clocks ×6; REP hidden-jump cost in hub ×3) — one fact, one owner | `hubexec.yaml:27`, `execution_modes.yaml:52,101`, `cog_hub_execution.yaml:30,72,290`; `hubexec.yaml:31`, `execution_modes.yaml:68`, `loop-control.yaml:59` | traced (grep) | RC-C | yes, once the fact is measured |

| 17 | wrong but contained | EF-026 measured bars of ~6 px at `LINESIZE −4` and ~12 px at `−16`, which is not "width scales with |n|"; the served text says "filled bars of width |n|" | EF :94-100; `debug-displays/fft.yaml:34` | traced | RC-D | yes (state what was measured, or drop the width rule) |
| 18 | wrong but contained | EF-020's no-SETQ "clears C and Z" was never shown: the rig does not preset C=Z=1 before `WAITSE1 WCZ`, so C=Z=0 after is also what a flag-preserving wait would show. Only WAITSE1 ran; the claim is served as fact on the whole wait family | `test74-waitse-setq-timeout.spin2:74-84` (manual workspace); EF :332-341; `waitatn.yaml:3`, `waitse1.yaml:3`, `waitct1.yaml:3` and the other family files | traced | RC-D, RC-E | no (bench: preset C=Z=1, then each served WAITxxx WCZ) |
| 19 | latent | EF-018's two ADDS cases cannot tell "true sign" from unsigned carry (both coincide in A and B); SUBS and CMPS do discriminate. Same family as row 2 and SOURCE-ERRATA E-016 (ADDSX) | `test71-signed-cflag-truesign.spin2:12-18`; `adds.yaml:6,15` | traced | RC-D | no (bench: ADDS `$FFFF_FFFF + 1`, ADDSX overflow cases) |
| 20 | wrong but contained | P2AN001 serves a one-pin, one-part ADC error as a ceiling ("≤9 mV") plus advice ("averaging does not remove it", "calibrate each pin") that the run behind it does not establish | `application-notes/p2an001-single-pin-instrumentation-adc.yaml:100-101`; EF-024 | traced (text), inferred (EF-024 lacks the averaging arm) | RC-E | partly (frame as a single-part value; the advice needs a source or goes) |
| 21 | latent | EF-015 cannot tell "the RDPIN acknowledge restarts the measurement" from "the measurement restarts itself"; the rig always reads between waits | slice 1a return, `test50-eventtiming-rdpin-restart.spin2:44-47` | inferred (not hand-opened) | RC-D | no (bench) |
| 22 | latent | EF-034's "~2 clk/long streaming" folds hub start-up into one block length; one length cannot separate start-up + 1 clk/long from 2 clk/long | slice 1a return, `conflict-testH-eggbeater-timing.spin2:80-92`; EF :208 | inferred (not hand-opened) | RC-D | no (bench: block lengths 8–64, read the slope) |
| 23 | latent | EF-097 reports all nine modes `ORDER-SAFE` while saying the %10101/%10110 observable "did not separate A from Z"; the deciding "Z observable" is not defined, and the served mode files say "order-safe" flatly | EF :1768-1777; `smart-pin-10101-count-ticks-in-x-clocks.yaml:121` | traced | RC-D | no (re-derive from the log, or bench) |
| 24 | hygiene | **The study's own instrument:** pass 3's file list came from a case-sensitive search ("Not documented"), which reaches 163 files; case-insensitive reaches 269. The 106 missed files are being classified as pass 3c | `scratchpad/evidence-audit/unknowns-extra.txt` | traced | — | n/a |

| 25 | breaks users | E1 trap not served where code meets it: a `##` operand on a block transfer makes the assembler place an AUGS between SETQ and the transfer (our compile, `e1-sources.md` §8), and Parallax's KNOWN BUGS says an intervening AUGS cancels the PTRx block step. `silicon_errata.yaml` names AUGS as a trigger but nothing tells an agent that `setq #n` + `rdlong buf, ptra++[##k]` is that case. The placement is recorded only in a manual working note, not as a CP | `architecture/silicon_errata.yaml:35`; `language/pasm2/concepts/setq_block_ops.yaml` (no such warning); `manuals/p2-errata/.../e1-sources.md:315-337` | traced (omission) | RC-A, RC-H | no (CP record first, then the trap) |
| 26 | wrong but contained | `cog_state.yaml` states the measured rule (a cog's OUT reaches the pin only through its own DIR, EF-114) and then "Parallax's documents also give: DIR and OUT bits from all cogs are OR'd" — read as permission to split DIR and OUT across cogs, which EF-114 refutes. A documentary clause that produces wrong code, served as an alternative | `architecture/cog_state.yaml:351` | traced | RC-A | yes (state the trap: not OR'd across cogs) |
| 27 | wrong but contained | E7 coverage reached past in served text: "a write is lost if another hub instruction follows" (tested with a RDLONG follower only); the 16-clock spacing "holds for every read and write width" (writes tested at `WAITX #12` only); block-read distances 5–15 and write windows k>0 unmapped | `silicon_errata.yaml:121`; `rdfast.yaml:66-67`; EF :1448, :1542, :1570 | traced | RC-E | partly (scope the wording now; mapping is bench) |
| 28 | latent | E4/E5 rest on SINC1 (and E4 on one non-Goertzel command); E5 is served unscoped, reaching SINC2 on the HDL study's reading | `silicon_errata.yaml:93-96`; EF-072 :1131 | traced | RC-E | no (bench: SINC2 held term and flush) |
| 29 | hygiene | Served erratum records have at least six shapes; the master `silicon_errata.yaml` uses `affects/effect/rule` with no `condition/not_affected/untested`, so what was ruled out and what is untested is visible only in some per-instruction files | `silicon_errata.yaml:33-134`; the 19 `silicon_errata:` files | traced | RC-H | no (one schema, then a pass) |
| 30 | hygiene | Served erratum text names Parallax's listing or documents (boundary: not served) | `augs.yaml:68,85`; `augd.yaml:58,60`; `alti.yaml:30`; `silicon_errata.yaml:105`; `smart_pins.yaml:413`; `smart-pin-00001-long-repository-or-dac-noise.yaml:34`; `getxacc.yaml:13-14` | traced (errata return), spot-checked `getxacc` | RC-A | per line, in pass 4 |
| 31 | hygiene | Over-reach and run data in served erratum text: "whatever the lag" over three tested lags; a single run's readings ("18,819 ms beside 190,617") served | `getct.yaml:27`; `getms.yaml:53` | traced (errata return) | RC-E | yes |
| 32 | wrong but contained | USB pair: "the next packet arrives intact" after WXPIN on a running pair omits EF-102's precondition (line driven to J and settled first); EF-093's empty packet was never explained | `smart-pin-11011-usb-host-device.yaml:36-39`; EF :1841-1842, :1863-1865, :1700-1702 | traced (ledger), inferred (served) | RC-E, RC-D | yes (add the precondition) |
| 33 | hygiene | Document relations recorded wrongly in entries: EF-112 headline says "unlike the instruction table" though its grounds read the table as agreeing; EF-122 records a Silicon Doc / CSV conflict as "agrees" | EF :1994, :1999, :2077 | traced (slice 1e return) | RC-F | n/a (index) |

| 34 | hygiene → wrong but contained | **Pass 4a, served "Parallax's documents …" clauses: ~140 in the 97 files.** By the §1.7.1 code-difference test: **~74 REMOVE** (about the documents, no code differs: encodings the assembler handles, cog-ID fields wider than 8 cogs, explanations, attributions, the 45-file "`##Label` 20-bit signed offset" note); **~50 REWORD-AS-TRAP** (believing the document produces wrong code: DIR/OUT "OR'd" across cogs ×7 files, hub PC range `$7FFFF` vs `$FFFFF` ×11, slice = `(addr>>2)&7`, ADDCTx "CT = Dest+Src" vs passed-target, Z during reset, SINC2/SINC3 samples to discard, USB IN on FIFO room, ORG `$100` limit, label length 30, crystal-wait `/100`, SETXFRQ ~1/3 value, TRGINT1 under STALLI, COGINIT −1 ×3 where the trap already exists, GETXACC idle); **~16 UNSETTLED** (rows 35–36) | the 97 files (`scratchpad/evidence-audit/dag-1.txt`, `dag-2.txt`); hand-checked `cog_state.yaml:351`, `basic-io.yaml:343`, `branch_addressing.yaml:101`, `spin2-pasm2-integration.yaml:414`, `locks.yaml:124` | traced (sample), inferred (rest) | RC-A | per line; each judgement re-checked by a second reader in the fix pass |
| 35 | wrong but contained | Unsettled conflicts that matter to code, served as open or one-sided (boundary: settle before serving, or serve only a form correct either way): **COGINIT S → PTRB width** (all 32 bits vs S[19:0]: `cog_state.yaml:295-296` serves one side, `cog.yaml:182`, `coginit.yaml:127` serve "differ"; no EF measures it); **first instruction after a branch, 4 vs 5 clocks** (served "at least 4" in ~7 files with no bench or CSV line found); **TRGINT2/TRGINT3 under STALLI** (only INT1 run, EF-112); **leaving the PLL** (two recipes, `clock_system.yaml:151,229,317,348`, `hubset.yaml:138`); **VCO 100–200 vs 100–350 MHz** (`clock_system.yaml:137,224`); **USB status bits [6],[3]–[0]** (`smart-pin-11011…yaml:84`); one WRPIN vs two for the USB pair (`:43`); CALLA/CALLB +1 clock alignment (`calla.yaml:22`, `callb.yaml:24`) | as listed | traced (PTRB, branch clocks), inferred (rest) | RC-B | no (bench or compile each; jumper-free except USB) |
| 36 | breaks users | ORG `$100` served limit `$200` (assembler default, E-031) lets 256 longs run into `$1F8–$1FF` (PTRA, PTRB, DIRA, DIRB, OUTA, OUTB, INA, INB); the Spin2 document's `$1F8` may be the deliberately safe figure. The compiler settles legality, not whether code placed over the special registers works | `pasm2-getting-started.yaml:133`; `org.yaml:43`; SOURCE-ERRATA E-031 | inferred | RC-B | no (compile + run a 257-long image) |
| 37 | latent | The pass-4a pattern misses served wording that names the documents another way ("The documents name LOCKRET…", "Parallax's instruction table", "documents differ"); the fix pass must sweep a wider pattern | `locks.yaml:64`; `hub.yaml:189`; `clock_system.yaml:316-317` | traced (set-1 return) | — | n/a |

| 38 | wrong but contained | Universals served over one tested case in the cross-cog patterns: the latest-wins mailbox says a reader doing "any work" between reads tears "every command" (EF-038 ran one worker with a 25 µs gap and itself says safety is "contingent on worker timing"); P2AN007 says "Always", "Every lock-free recipe" and "safely" over one ring and one mailbox | `spin2_latest_wins_mailbox.yaml:13-14,66`; `p2an007-data-structures-new-facilities.yaml:122,124,126`; EF :381-392 | traced (mailbox), inferred (P2AN007) | RC-E | yes (narrow to the tested case) |
| 39 | hygiene | Served run data and evidence-quality wording, which the boundary keeps out unless it is scope that changes code: torn-read counts (`multi_cog_synchronization.yaml:76`, the P2AN007 `hardware_status` block :148-156), streamer readings under the debugger (`debug_interrupt.yaml:396`), sample PRNG values (`op_rand.yaml:14`, `xoro32.yaml:23`), "Hardware-verified in this file" (`p2an002…:119-120`, `p2an001…:109-112`), a partner project named in served text (`pin-capture.yaml:74`, XF-003), "tested"/"measured" phrasing on scope lines in ~13 files, and the 46-file "only backward DJNZ has been run" wording | as listed (first over-reach pass) | inferred (not each hand-opened) | RC-I | yes, per line (keep scope, drop provenance) |
| 40 | latent | "every time" / "whatever they held before" served over a few tested values: CORDIC divide by zero (EF-089, three numerators), C and Z after COGINIT (only C=Z=1 tested) | `op_FRAC.yaml:13`, `qdiv.yaml:117`, `qfrac.yaml:97`; `special_registers.yaml:85`, `cog_state.yaml:60` | inferred | RC-E | yes (narrow) |

| 41 | breaks users | `cog_state.yaml` says "GETXACC clears X and Y" — the opposite of E4 (it clears only during a Goertzel burst) and of the sentence after it in the same field. An agent reading this file alone writes a read-to-clear that silently accumulates | `architecture/cog_state.yaml:397`; EF :1027-1043 | traced | RC-E | yes |
| 42 | wrong but contained | **Pass 4b, over-reach across the 199 EF-citing files (all read in full, four agents plus the first pass):** ~60 universals or scope over-reach beyond the tested domain, ~6 measured magnitudes served as limits or bounds, ~45 provenance or run-data lines served. Beyond rows 9, 10, 18, 27, 28, 38–41, the families are: the no-SETQ "clears the flags" claim also in the `description`/`flags_affected` keys of 11 wait files; E1/E2 errata wording reaching AUGS/AUGD/other ALTx (only ALTD/ALTR run); E5 unscoped to SINC1; DAC-mode "OUT=1 enables ADC" unqualified in the %00010/%00011 files; "only TT bit 0" reaching untested TT=%1x; COGSTOP "keeps lookup RAM" (one long); CT1-after-COGINIT "within 200 clocks (8 to 16)" (the rig tolerance served as a bound); SQRT/QSQRT "never rounded" over a sample; the DIR/OUT "only" over two cogs; COGATN self-strobe "exactly as" another cog (interrupt path untested); the "only write-around shown to land" (one distance); PINSTART "value modes" (two tested); "Tested configuration" / "measured" / "on silicon" / "In the tests" phrasing as provenance | the four chunk returns (`ef-rest-00…03`) and the first pass; hand-checked `cog_state.yaml:371-372,397`, `cog_attention.yaml:320`, `qsqrt.yaml:24-27` | traced (sample), inferred (rest) | RC-E, RC-I | mostly yes (narrow to scope, drop provenance) |
| 43 | latent | Served universals with no source and no run (design opinion or derivation): "All 8 COGs can signal simultaneously", "silent corruption the moment two cogs touch one bus", "every link is three relationships superimposed", "output always starts low during reset" | `cog_attention.yaml:320`; `resource-ownership.yaml:35-36,134`; `decomposition-glossary.yaml:178-191`; `smart-pin-01000…yaml:77`, `smart-pin-01001…yaml:76` | traced (`cog_attention`), inferred (rest) | — (derived content, outside this study's evidence rules) | no (full-tier search, then source or remove) |

*Refuted on hand-check:* `documentation_source:` lines flagged by two pass-4b agents as served provenance — that key is one of the ten the delivery filter strips (`generate-p2kb-index.py:45-53`), so it never reaches agents; column-0 YAML comments are stripped too.

*Agent disagreement resolved by hand:* the two pass-4a agents split on the 45-file "`##Label` form a 20-bit signed offset" note (one REMOVE, one REWORD-AS-TRAP). An 18-bit field counting longs and a 20-bit field counting bytes reach the same ±512 KB and the assembler encodes either way, so no code differs: **REMOVE**. The real trap in those files (a backward `##Label` misses in cog execution) is row 1.

**Erratum investigation verdicts (§1.6):** E1 NEEDS-MORE-WORK (only ALTD run; the `##`/AUGS form, AUGD, other ALTx, `--ptra` untested) · E2 RECORD-INCOMPLETE · E3 MEETS (latent edges: start near a wrap, other wait types, lags 3–7) · E4 NEEDS-MORE-WORK (one non-Goertzel mode; SINC2) · E5 NEEDS-MORE-WORK (SINC2) · E6 NEEDS-MORE-WORK (modes %00010/%00011, TT=%1x, a second pin) · E7 RECORD-INCOMPLETE (write window, block distances, phase, untested followers). No erratum records the four separate verdicts; no test carries the `regression` role.

*Refuted on hand-check (not findings):* SEUSSF/SEUSSR and XORO32 "not documented" lines next to text the PASM2 Manual supports — the served files already state the 32nd-iteration return and the xoroshiro32+ name (`seussf.yaml:13`, `xoro32.yaml:13-19`). ADDSX's alternative C reading — only in its stripped `sources:` line.

## 4. Root-cause groups

| Group | What went wrong | Why (the cause, not the symptom) | Rows |
|---|---|---|---|
| **RC-A** Documentary conflicts served as content | ~140 "Parallax's documents also give …" clauses; traps written as "also" alternatives (SUBSX, DIR/OUT OR'd) | A sprint dispatch rule *required* the clause for every two-document disagreement ("state both values, documents unnamed"), before any standard asked whether the clause changes code. The rule was replaced on 2026-11-09 | 2, 5, 26, 30, 34 |
| **RC-B** Unsettled conflicts served | One side served as fact (button polarity, PTRB width) or both served as open (COGATN width, PLL recipes, branch clocks) | When a conflict was found it was registered in SOURCE-ERRATA but no bench question was filed and the KB was not held back; "no KB change is owed" closed it on our side only | 3, 4, 35, 36 |
| **RC-C** Unknowns served instead of measured | ~508 served unknown lines; ~325 benchable; the same unknown repeated in up to 8 files | "Not documented: …" was the sanctioned honest form; nothing turned a served unknown into a bench question, and nothing gave one unknown one home | 1, 16, pass 3 |
| **RC-D** A test that cannot tell its answer from an alternative | Arms differing in two ways (EF-090), the wrong thing exercised (EF-048), no flag preset (EF-020), no positive control (EF-050), coincident cases (EF-018), a capture method later shown void (EF-043) | No written design checklist before a run asked "which plausible alternative would print the same thing?" — the rules in force covered pre-registration and controls, not discriminating power | 6, 7, 8, 11, 17, 18, 19, 21, 22, 23 |
| **RC-E** Served wording wider than the tested domain | One mode → "any mode"; three lags → "whatever the lag"; one Y pair → "order-safe"; one worker → "every command" | Certification asked "is it sourced?", not "does the wording stay inside what was tested?"; an EF's *Limits:* line had no reader on the served side | 9, 10, 20, 27, 28, 31, 32, 38, 40, 41, 42 |
| **RC-F** Records that cannot stand alone | No hash anywhere; applicability per section; entries edited in place; host-tool results under "real P2" | There was no record schema; the ledger legend had four words and grew undeclared variants | 13, 14, 15, 33 |
| **RC-G** The standard itself | §1.5.4 *Status* conflates lifecycle with outcome | Written in one pass without an outcome row | 12 |
| **RC-H** Erratum records with no single shape | Six shapes; master lacks `condition/not_affected/untested`; E1 `##` trap missing | No erratum schema; the master was written for the errata manual's needs first | 25, 29 |
| **RC-I** Provenance served in prose | Run counts, readings, "tested"/"measured", a partner project named | The delivery filter strips provenance *keys*; prose provenance has no filter and no gate | 39 |

**What the groups say together.** Before 2026-11-09 the KB's trust rules lived in sprint dispatch
notes and per-register conventions, and each was honest in its own terms: name the other
document, say "not documented", cite the EF. What no rule asked was the boundary question (does
the line change the code an agent writes?) or the coverage question (does the wording stay
inside the run?). Those two questions account for most of the register.

## 5. Not read, and why

- Test programs: the slice agents opened most programs behind entries they judged NEEDS-MORE-WORK or
  DOES-NOT-SUPPORT, and some others; programs for many MEETS/RI entries were judged from the ledger
  text. A RI verdict rests on fields, so this does not change it.
- XF, CP, OBEX, Quick Bytes, manuals, the HDL study: excluded by the agreed scope (§1).
- Pass 4b over-reach covered only served claims backed by an EF. Claims resting on Parallax
  documents alone were not re-verified, beyond universals that were visible (row 43).
- XF-003 (partner) was not opened; the two `pin-capture.yaml` lines naming it are judged by the
  boundary rule alone (a partner project named in served text).

## 6. Open questions (undetermined rows)

- Row 11: is "re-check the sequence after copying" a safe non-blocking alternative or not? EF-038's
  grounds and the served P2AN007 text disagree, and neither was measured.
- Row 36: does code placed at `$1F8–$1FF` by an `ORG $100` image work? The compiler allows it;
  the registers there are special.
- Row 35: which recipe for leaving the PLL holds, and is 100–350 MHz a working VCO range?
- Row 3: the control add-on's button polarity, from the board or its schematic.
